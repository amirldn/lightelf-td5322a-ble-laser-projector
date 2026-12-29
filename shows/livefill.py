"""Looks for music that has no show: beams that follow what the room sounds like (lightelf/ears.py).

`LivePlan` is a set list for lightelf.live.LiveRunner like shows/night.py's, with nothing fixed in it: every look is
chosen as it is needed, from how loud and how fast the music is right then. It can't know what comes next, so:

  the beat     each look is fitted to the measured tempo, and is sent early enough to land on a beat
  loudness     quiet: one calm beam for four bars; loud: the busiest patterns, a new one every bar or two
  a drop       answered, not foreseen: a drawn burst that takes about a tenth of a second to send, then the busy ones
  silence      one slow look until the music is back
  each song    its own colours, and its title once if Spotify gives one
  its words    if its lyrics are known with a time for every line (tools/autopilot.py looks them up): each line's
               picture and key word, sent early enough to land as it is sung; the looks above fill in between

Strobes are left out: nobody has checked these moments in advance, and they come as they come.
"""

from __future__ import annotations

import math
import random
import re
import zlib
from dataclasses import dataclass

from lightelf import overhead, show
from lightelf.ears import Heard

from . import library, motion
from .lite import PALETTES, card_title, key_word, pool

SKIP = {"strobe", "reserved", "brand", "cherry", "multi-step", "festive", "vendor", "needs-text", "pulse-120"}
KINDS = {"haze": ("beam", "haze"), "shapes": ("geo",), None: ("beam", "haze", "geo", "reel")}
BARS = {1: 4, 2: 4, 3: 2, 4: 2, 5: 1}          # how long a look stays, by energy
IDLE_BPM = 120.0
IDLE_HOLD = 20.0
LEAST = 0.6                                     # seconds a look is on the wall at least
BURST_SECONDS = 0.3                             # a drop's look must reach the wall this fast
GAP = show.COMMAND_GAP_SECONDS + 0.02
TITLE_HOLD = 3.5
WORD_HOLD = 2.5                                 # a sung word stays up about this long...
LINE_GAP = 3.0                                  # ...and lines closer than this are thinned out
WORD_AFTER = 1.2                                # a line's word comes this long after its picture (a long one takes
                                                # longer to send, so later)
ON_TIME = 0.25                                  # later (or earlier) than this and a word is left out


def energy_of(heard: Heard) -> int:
    """1 (quiet) .. 5 (as loud as this music gets)."""
    return next((e for e, top in ((1, .2), (2, .45), (3, .7), (4, .9)) if heard.level < top), 5)


@dataclass
class Sung:
    at: float           # seconds into the song
    cue: show.Cue
    hold: float


class LivePlan:
    """hear: called for the latest Heard. seed: the same seed and the same music give the same looks.
    overhead_only: the room has a cut-off, so draw beams (lightelf/overhead.py) in place of the built-in graphics, and
    change them every bar: a drawing can't step through a list of looks by itself."""

    def __init__(self, hear, *, seed: int = 0, overhead_only: bool = False) -> None:
        self.overhead_only = overhead_only
        self.family, self.run = "", None      # the beams on the wall: their family, and (look, energy, bars left)
        self.hear = hear
        self.rng = random.Random(seed)
        self.palette = PALETTES["ice"]
        self.focus = self.level = None
        self.burst = False
        self.title = self.track = ""
        self.playing_energy = 1
        self.turn = 0
        self.words: list[Sung] = []           # this song's words, if they are known...
        self.song_start = lambda: None        # ...and when it started, in show time (None: not playing, or no idea)
        self.last_word: Sung | None = None
        self.ready: tuple[show.Cue, int, float] | None = None     # the next look, its energy and its tempo
        self._pools: dict = {}
        self._bursts = [e for e in library.find(kind=("haze", "geo", "reel"), tags={"frame"}, exclude=SKIP, energy=(4, 5))
                        if self._make(e, IDLE_BPM, 4, ("white", "cyan")).seconds <= BURST_SECONDS]

    # -- what LiveRunner asks of a set list ---------------------------------------------------------------------

    def hard_cues(self) -> list:
        return []

    def lock_windows(self) -> list:
        return []

    def phase_at(self, t: float) -> str:
        return "live"

    def next_soft(self, now: float, ctx) -> show.Cue:
        heard = self.hear()
        energy = self.level or min(5, energy_of(heard) + ctx.energy_bias)
        cue, bpm = None, heard.bpm if heard.sure else 0.0
        if (word := self._word_due(now)) is not None:
            self.last_word, self.playing_energy, word.cue.hold = word, energy, word.hold
            return word.cue
        self.last_word = None
        if self.burst:
            self.burst = False
            energy, cue = 5, self._make(self._pick(self._bursts, ctx.recent), bpm or IDLE_BPM, 4, ("white", self._colours(5)[0]))
        elif self.title:
            cue, self.title = self._card(self.title), ""
        elif self.ready is not None:
            made, at_energy, at_bpm = self.ready
            if abs(at_energy - energy) <= 1 and abs(at_bpm - (bpm or IDLE_BPM)) < 0.03 * at_bpm:
                cue = made
        if cue is None:
            cue = self._look(energy, bpm, ctx.recent)
        self.ready, self.playing_energy = None, energy
        cue.hold = self._bars(cue, energy) * 240 / (bpm or IDLE_BPM)     # about; landed() says exactly
        return cue

    def landed(self, now: float, cue: show.Cue, recent) -> float:
        """`cue` is on the wall: get the next look ready while there is time, and say when to start sending it, so
        that it lands on a beat; or on a sung word, if one comes before that look would have had its time."""
        start = self._next_look(now, cue, recent)
        if (word := self._word_after(now)) is not None:
            word_start = self.song_start() + word.at - word.cue.seconds
            if start + self.ready[0].seconds + GAP + LEAST > word_start:
                return word_start
        return start

    def _next_look(self, now: float, cue: show.Cue, recent) -> float:
        heard, energy = self.hear(), self.playing_energy
        bpm = heard.bpm if heard.sure else 0.0
        following = self._look(energy, bpm, [*recent, cue.key])
        self.ready = (following, energy, bpm or IDLE_BPM)
        if not heard.playing and self.level is None and heard.at > -math.inf:
            return now + IDLE_HOLD
        beat = 60 / (bpm or IDLE_BPM)
        card, bars = cue.id == "live:title", self._bars(cue, energy)
        stay = TITLE_HOLD if card else self.last_word.hold if self.last_word else bars * 4 * beat - beat / 2
        first = now + max(stay, following.seconds + GAP, LEAST)
        return (heard.next_beat(first, 4) if bpm else first) - following.seconds

    def _word_due(self, now: float) -> Sung | None:
        """The word that lands on time if it is sent now."""
        if not self.words or (start := self.song_start()) is None:
            return None
        near = [w for w in self.words if w is not self.last_word and abs(now + w.cue.seconds - start - w.at) <= ON_TIME]
        return min(near, key=lambda w: abs(now + w.cue.seconds - start - w.at), default=None)

    def _word_after(self, now: float) -> Sung | None:
        """The next word there is still time to send."""
        if not self.words or (start := self.song_start()) is None:
            return None
        return next((w for w in self.words if w is not self.last_word and start + w.at - w.cue.seconds >= now + GAP), None)

    def inject(self, piece: str, now: float) -> None:
        self.burst = True

    def message_cue(self, text: str) -> show.Cue:
        cue = self._card(text.upper())
        if cue is None:
            raise ValueError("that is too long to draw")
        cue.hold = 15.0
        return cue

    def set_energy(self, level: int | None) -> None:
        if level is not None and not 1 <= level <= 5:
            raise ValueError("energy is 1-5 or auto")
        self.level, self.ready = level, None

    def set_focus(self, focus: str | None) -> None:
        if focus not in KINDS:
            raise ValueError("focus is auto, haze or shapes")
        self.focus, self.ready, self.run = focus, None, None

    # -- the music -----------------------------------------------------------------------------------------------

    def new_song(self, track: str, title: str = "") -> None:
        """Another song is playing: its own colours from now on, and its title once."""
        if track == self.track:                             # looked up again because another show was made
            return
        self.track, self.words, self.last_word, self.run = track, [], None, None
        self.palette = list(PALETTES.values())[zlib.crc32(track.encode()) % len(PALETTES)]
        self.title, self.ready = card_title(re.split(r"\s+-\s+", title)[0]) if title else "", None

    def dropped(self) -> None:
        """The music just dropped: the next look is the burst (the caller wakes the runner)."""
        self.burst = True

    def sung(self, lines: list[tuple[float, str]]) -> list[Sung]:
        """The looks for a song's timed lines: each line's picture, if its key word has one, then the word. Slow (a
        second or so for a song), so tools/autopilot.py calls it off the loop."""
        out: list[Sung] = []
        seen: dict[str, int] = {}
        texts = [e for e in pool("text") if e.id not in ("text:echo", "text:beams")]        # those take too long to send
        last, icon_before = -math.inf, None
        for at, line in lines:
            if at - last < LINE_GAP:
                continue
            key = " ".join(line.lower().split())
            word, icon = key_word(line, seen.get(key, 0))
            seen[key] = seen.get(key, 0) + 1
            if icon == icon_before and word:
                icon = None
            i, made = len(seen) + len(out), []
            try:
                if icon:
                    pair = self.palette["drops"][i % len(self.palette["drops"])]
                    made.append(Sung(at, self._drawn(library.get(icon), f"picture ({at:.1f} s)", colors=pair, size=220),
                                     WORD_AFTER if word else WORD_HOLD))
                if word:
                    cue = self._drawn(
                        texts[i % len(texts)], f"word ({at:.1f} s)", text=word, single=True, colors=self.palette["text"][i % len(self.palette["text"])],
                        font=motion.FONTS[(i * 5 + 1) % len(motion.FONTS)] if len(word) <= 8 else "Futural")
                    after = max(WORD_AFTER, cue.seconds + GAP + 0.3) if icon else 0.0
                    if made:
                        made[0].hold = after
                    made.append(Sung(at + after, cue, WORD_HOLD))
            except (show.ShowError, ValueError, KeyError):         # a letter the font hasn't got, or far too long
                pass
            if made:
                out += made
                last, icon_before = at, icon
        return out

    @staticmethod
    def _drawn(entry, label: str, **how) -> show.Cue:
        cue = entry.cues(0.0, grid=motion.Grid(IDLE_BPM), beats=4, label=label, **how)[0]
        show.split_slot_one(cue)
        return show.encode(cue)

    # -- looks --------------------------------------------------------------------------------------------------

    def _colours(self, energy: int) -> tuple:
        if energy <= 2:
            return self.palette["calm"]
        return self.palette["drops"][self.turn // 4 % len(self.palette["drops"])]

    def _pool(self, energy: int) -> list:
        key = (self.focus, energy)
        if key not in self._pools:
            low = max(1, energy - 1) if energy > 2 else 1
            self._pools[key] = library.find(kind=KINDS[self.focus], exclude=SKIP, energy=(low, max(2, energy)))
        return self._pools[key]

    def _pick(self, pool: list, recent) -> library.Entry:
        fresh = [e for e in pool if e.id not in set(recent[-8:])] or pool
        return self.rng.choice(fresh)

    def _bars(self, cue: show.Cue, energy: int) -> int:
        """How long a look stays."""
        return min(BARS[energy], 1 if energy >= 3 else 2) if cue.drawn_beams else BARS[energy]

    def _beams(self, cue: show.Cue, energy: int) -> show.Cue:
        """A built-in look as beams: the first of a run that opens, shifts and changes colour bar by bar."""
        self.family = overhead.family_for(cue.label, avoid=self.family)
        self.run = (cue, energy, max(1, BARS[energy] - 1))
        return overhead.redraw(cue, self.family, self.turn, 60)

    def _look(self, energy: int, bpm: float, recent) -> show.Cue:
        self.turn += 1
        if self.run is not None:
            cue, at_energy, left = self.run
            self.run = (cue, at_energy, left - 1) if left > 1 else None
            if at_energy == energy:
                return overhead.redraw(cue, self.family, self.turn, 60)
        beats = 4 * min(2, BARS[energy])                    # a list longer than two bars drifts off the tempo's tenths
        for _ in range(6):
            entry = self._pick(self._pool(energy), recent)
            try:
                cue = self._make(entry, bpm or IDLE_BPM, beats, self._colours(energy), self.turn)
                return self._beams(cue, energy) if self.overhead_only and show.is_program(cue) else cue
            except (show.ShowError, ValueError):            # one look that can't be sent at this tempo: another
                continue
        return self._make(library.get("haze:liquid_sky"), IDLE_BPM, 4, self._colours(1))

    @staticmethod
    def _make(entry, bpm: float, beats: float, colours: tuple, k: int = 0) -> show.Cue:
        cue = entry.cues(0.0, grid=motion.Grid(bpm), beats=beats, colors=colours, k=k)[0]
        show.split_slot_one(cue)                            # as LiveRunner will send it, so its length is known
        return show.encode(cue)

    @staticmethod
    def _card(text: str) -> show.Cue | None:
        """Words on the wall, on two lines if they are long; None if they can't be drawn."""
        words = text.split()
        try:
            points = motion.stacked([" ".join(words[:(len(words) + 1) // 2]), " ".join(words[(len(words) + 1) // 2:])]
                                    if len(text) > 11 and len(words) > 1 else [text], "Futural", "white", 145)
            return show.encode(show.frame(0.0, f"title: {text}", points, {11: 40}, id="live:title", energy=2)) if points else None
        except Exception:                                   # a letter the font hasn't got, or far too long
            return None
