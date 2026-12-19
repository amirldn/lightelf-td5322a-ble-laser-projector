"""Bombalaya (camoufly Remix) by DNMO, Wolfy Lights and camoufly: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/bombalaya-camoufly-remix.mp3, which git ignores), and neither are
its words (a pasted lyrics page at music/bombalaya-camoufly-remix-lyrics.txt, also ignored: see shows/lyrics.py).
What is here is the show.

THE GRID. 132.001 BPM, the first downbeat at 0.932 s, so bar n starts at 0.932 + 1.81817 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts the first beat at 0.023 s and the kicks sit on it from start to end
(the low band's onsets peak at an offset of 0.00 s in every window from 25 s to 120 s); the sub bass comes in on the
bar line at 24.57 s (bar 13, with a half-beat pickup before it), cuts out on beat 4 of bars 44 and 68, and comes back
for the last drop on bar 53 (97.29 s: silent from 95.5 s, a pickup half a beat before, the kick back from beat 2).
So bar one is two beats into the kick grid: 0.932. The playlist analysis agrees here (132.0, 0.932).

THE SONG, as whole bars (a melodic house remix: a sung verse over pads, a drop, the sung chant over the drop, a
break with the verse again, the last drop, and a short tail):

    bars   0-4    intro: pads and the first sung line, held a long time
    bars   5-12   the rest of the verse over a soft beat, a line every two bars; the sub drops out on bar 12
    bars  13-28   DROP 1: no words, the lead riff on beat 1 of every bar and a rise every four bars
    bars  29-44   the drop goes on with the sung chant over it: the title word on beat 2 of bars 29, 33, 37, 41
                  and its answer on bars 31, 35, 39, 43 (a line every two bars); the sub cuts out on beat 4 of bar 44
    bars  45-52   the break: pads, the verse's first two lines again (bars 47 and 51), a build from 49; the gap on 52
    bars  53-68   DROP 2, the peak (drop 1 again, note for note); the sub cuts out on beat 4 of bar 68
    bars  69-71   the tail: one held vocal, then nothing (the file runs on to 133.95 s)

THE STORY the pictures tell: a night by the sea that turns into a dance round a fire.
  * The intro is the sea at night, blue and white: lines of swell drifting (geo:waves_flow), two people swaying hand
    in hand, a heart for the word about love, a swell of light rolling through the haze, the line's word riding a
    swell; the A-Knot drawing itself in over the water (brand.knot_partial), then sitting over the far-off swell in
    the motif's ring of rays. Visions for the lines about the mushroom of the old stories (an eye opening, a spiral,
    a galaxy, a mandala: the feeling, never the thing); the couple twirling; a spiral seen double; a strobe.
  * Drop 1 is the blue water: the motif inside thirty beams, a storm of waves (geo:waves_storm), a hand drum struck,
    a tunnel flight, a WHALE surfacing (the projector's own animation), the wave crashing in spray, the A-Knot where
    two beams cross the wall, FISH leaping (the projector's own), the A-Knot at the end of a tunnel of rings; then
    the wave catches fire (bar 28).
  * The chant is a fire on the beach: the title is chanted alone on every other line, so the word goes up on its
    onset and the line's picture follows (the fire low, taller, the drum, the crowd round it); the answer about the
    spirit gets a SPIRIT rising out of the fire, higher each time; the answer about dancing gets a dancer, the
    projector's own dancer throwing sparks, then a whole dance floor; the A-Knot radiating rays as the bass goes.
  * The break is THE HAZE SECTION (bars 45-52): no picture on the wall, only beams in the air, violet and green. A
    sheet of light overhead swelling like water, a ceiling and a floor of light; the line about swaying gets beams
    that sway (a fan, then searchlights rocking), the line about a vision a cone of light opening like an eye; a
    strobe climbs into the gap.
  * Drop 2 is the rainbow: everything again in every colour (the fire, the title word, a storm of helixes, the dance
    floor, a spirograph, the A-Knot in a diamond) and the end of the story: the two of them hand in hand as the sun
    comes up over the sea.
  * The motif: THE BREAKER (the sea's wave, our own picture). A low swell far off in the intro under the A-Knot;
    curling over inside thirty beams on drop 1; crashing in spray on bar 21; red and gold when it catches fire (bar
    28); curling in every colour inside thirty beams at the peak (bar 53); a low swell again under the title at the
    end, answering the start.
  * The title word (our own word: the title) comes back six times, never the same way and always in the plain font,
    whole, so it reads (`the_word`): over a low fire; between a ceiling and a floor of red light; in a ring of gold
    rays; under the drum; a colour a letter at the peak; over the night sea.
  * The line's last word about the sea comes back twice, two ways (`sea_word`).

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is the sea and the fire (blue, cyan and
white, then red and gold) with violet and green for the break; the words are all in the plain font Futural (one
Script word), never serif; the signature effects are WATER AND HAZE: the library's wave lines (waves_flow,
waves_storm, rolling_swell, liquid_sky) and a whole eight-bar section of beams in the air, plus the projector's own
sea creatures (a whale, leaping fish) and its dancer. Library looks are placed with `Score.lib`, which tags each cue
with its id (`look`). A haze sweep in a drop is a 1-in-3 draw per drop from a fixed seed (HAZE_SWEEPS).

COLOUR, a plan per section: blue and white for the sea at night (intro, with violet for the visions); cyan, blue and
white for drop 1; red, gold and white for the fire (bar 28 to 44); violet, green and white for the haze of the
break; THE WHOLE RAINBOW only from bar 53 (PEAK); gold and white for the sunrise, then the credits in every colour.

CREDITS: DNMO, WOLFY LIGHTS, CAMOUFLY, two bars each over the end of the drop and the tail, then the title over the
night sea; dark before the file ends.

Where the words go was measured on the song: the onsets of the harmonic part of the centre channel in the voice band
(350-2500 Hz), on the grid, a quarter of a beat at a time. The intro and the break are sparse, so their lines are good
to about a sixteenth; the chant is under the drop, but its lines repeat every two bars exactly the same way (the
title word on beat 2, the spirit line from the bar line, the dance line on beat 2), so its onsets are good to about a
quarter of a beat. The rises on beat 4 of every fourth bar are the lead riff, not a voice, and get no line. The page's
second chant and its last verse are not sung as lines in this remix and stay off the wall.
`.venv/bin/python -m shows.tracks.bombalaya_camoufly_remix --slots --no-words` prints where each line lands without
printing it.
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, library, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import bombalaya_camoufly_remix as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Bombalaya - camoufly Remix"
ARTIST = "DNMO, Wolfy Lights, camoufly"
CREDITS = ("DNMO", "WOLFY LIGHTS", "CAMOUFLY")
AUDIO = "music/bombalaya-camoufly-remix.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "bombalaya-camoufly-remix-lyrics.txt"
DURATION = 133.953

BPM = 132.001
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.932                     # the first downbeat: two beats into the kick grid (which starts at 0.023 s)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: the sea at night"), (5, "intro: visions"), (13, "DROP 1: the blue water"), (28, "the wave catches fire"),
    (29, "the chant: the fire"), (45, "the break: spirits over the sea"), (50, "the riser"), (53, "DROP 2: RAINBOW"),
    (63, "sunrise"), (65, "credits"), (71, "the title")]
DROPS = (13, 53)                             # bars whose downbeat lands out of a blackout cue
PEAK = 53                                    # the rainbow waits for this bar
MOTIF = (4, 13, 21, 28, 53, 71)              # where THE BREAKER comes back
BLACKOUT = 0.72
WORD = TITLE.split()[0].upper()              # the title word
OWN_WORDS = (WORD,)                          # plus CREDITS
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((0, 13, 150), (13, 45, 190), (53, 65, 190))   # bars where every still picture turns like a coin, and how fast (see `steady`)
HAZE_SWEEPS = {n: random.Random(f"bombalaya-camoufly-remix:{n}").random() < 1 / 3 for n in DROPS}   # a haze sweep in a drop: 1 in 3
WARP_FLOOR = 170                             # the least sway a frame has anywhere else
WORD_SWAY = 200                              # how hard a word sways in the drops
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.7           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 110                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
# This page is clean; the list is the house guard against swearing and slurs.
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
ONSETS = {
    "intro": [(0, 2.25, 10.0), (5, 1.0, 4.5), (7, 0.75, 6.0), (9, 1.0, 6.5), (11, 0.75, 4.5)],
    "chant": [(29, 1.0, 2.5), (31, 0.0, 3.5), (33, 1.0, 2.5), (35, 1.0, 3.0), (37, 1.0, 2.5), (39, 0.0, 3.5), (41, 1.0, 2.5),
              (43, 1.0, 3.0)],
    "break": [(47, 0.5, 10.0), (51, 1.0, 3.0)],
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  the chant: the fire' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line of the remix, in the order of the lyrics page (which has no section headers: its lines are
    dealt out in order). The remix sings the first verse, the first chant and the first two lines of the second
    verse; the page's later lines have no phrase and stay off the wall."""
    S, part = Slot, ("song", 0)
    line = lambda n, beat, beats, role: S(n + beat / 4, beats, "line", part, role=role)
    out = [line(n, b, d, f"i{k}") for k, (n, b, d) in enumerate(ONSETS["intro"])]
    out += [line(n, b, d, f"c{k}") for k, (n, b, d) in enumerate(ONSETS["chant"])]
    out += [line(n, b, d, f"b{k}") for k, (n, b, d) in enumerate(ONSETS["break"])]
    return out


LINES = tuple(s.role for s in _slots())


def lyrics_source() -> str:
    """The pasted lyrics page at music/bombalaya-camoufly-remix-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':10} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:10} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    unplaced = [n for n in notes if "no vocal phrase left" in n]
    notes = [n for n in notes if "no vocal phrase left" not in n]
    if unplaced:
        notes.append(f"{len(unplaced)} later line(s) of the page are not sung as lines in this remix (not shown)")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation, accents gone; None if there is none or it is BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default; a hyphenated word counts as two), clean, or None."""
    words = [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def breaker(k: int = 0) -> list:
    """An ocean wave over the sea line: 0 a swell rising, 1 curling over, 2 crashing down in spray."""
    sea = (1, [[-100, -72], [100, -72]])
    if k % 3 == 0:
        return [sea, (0, [[100, -72], [60, -50], [20, -8], [-6, 22], [-26, 30], [-46, 18], [-62, -18], [-100, -64]])]
    if k % 3 == 1:
        curl = [[100, -72], [62, -46], [36, 6], [14, 54], [-10, 82], [-42, 86], [-68, 66], [-78, 36], [-66, 16], [-46, 20],
                [-44, 38], [-56, 42]]
        face = [[-26, 70], [-12, 40], [-12, 2], [-30, -40], [-64, -64], [-100, -70]]
        return [sea, (0, curl), (0, face)]
    curl = [[100, -72], [64, -44], [36, 0], [10, 36], [-22, 46], [-50, 30], [-62, 0], [-66, -40], [-58, -70]]
    spray = [(1, [[-62 + 16 * math.cos(math.radians(a)), -40 + 16 * math.sin(math.radians(a))],
                  [-62 + 38 * math.cos(math.radians(a)), -40 + 38 * math.sin(math.radians(a))]]) for a in (100, 140, 180, 220)]
    return [sea, (0, curl)] + spray


def bonfire(k: int = 0) -> list:
    """A fire on two crossed logs, a flame inside the flame: 0 low; 1 tall, leaning one way; 2 the other way, sparks."""
    logs = [(1, [[-84, -92], [84, -62]]), (1, [[-84, -62], [84, -92]])]
    tall, lean = ((0.6, 0), (1.0, -22), (1.0, 22))[k % 3]
    tongue = lambda s, dy, tip: [[x * s, -50 + (y + 50) * s * tall + dy] for x, y in
                                  ((-48, -46), (-58, -10), (-50, 26), (-30, 56), (tip * 0.6, 84), (tip, 104), (12, 74), (34, 44),
                                   (52, 10), (54, -22), (42, -46), (0, -58), (-48, -46))]
    out = logs + [(0, tongue(1.0, 0, lean)), (1, tongue(0.5, -22, -lean))]
    if k % 3 == 2:
        out += [(1, [[x, y], [x + 4, y + 8]]) for x, y in ((-50, 72), (4, 98), (60, 84))]
    return out


def spirit(k: int = 0) -> list:
    """A spirit rising, a wisp for a body: 0 low, arms by its sides; 1 higher, arms out; 2 highest, arms up."""
    lift = (-10, 2, 10)[k % 3]
    head = (0, _arc(0, 56 + lift, 15, 15, 90, 450, 8))
    body = [[-14, 38], [-26, 8], [-22, -26], [-6, -52], [12, -70], [28, -88], [14, -60], [24, -30], [26, 8], [14, 38]]
    arms = (([[-24, 20], [-40, -14]], [[24, 20], [40, -14]]), ([[-24, 22], [-66, 34]], [[24, 22], [66, 34]]),
            ([[-22, 26], [-46, 76]], [[22, 26], [46, 76]]))
    return [head, (0, [[x, y + lift] for x, y in body])] + [(1, [[x, y + lift] for x, y in a]) for a in arms[k % 3]]


def hand_drum(k: int = 0) -> list:
    """A hand drum (a goblet drum, ropes round it) and a hand: 0 raised over the skin, 1 striking it, the skin ringing."""
    skin = (0, _arc(0, 34, 50, 12, 0, 360, 10))
    body = (0, [[-50, 34], [-36, -6], [-14, -32], [-14, -52], [-36, -96], [36, -96], [14, -52], [14, -32], [36, -6], [50, 34]])
    ropes = (1, [[-40, 6], [-24, -24], [-8, 2], [8, -24], [24, 2], [40, -24]])
    y = (74, 44)[k % 2]
    hand = (1, [[-40, y], [-44, y + 16], [-30, y + 24], [30, y + 26], [48, y + 18], [52, y + 8], [36, y + 4], [30, y - 8],
                [18, y - 6], [-40, y]])
    out = [skin, body, ropes, hand]
    if k % 2:
        out += [(1, [[sx * 62, 40 + dy], [sx * 86, 48 + dy * 2]]) for sx in (-1, 1) for dy in (-10, 14)]
    return out


PICTURES = {
    "breaker": icons.Icon(breaker, 3, {11: 120}, "an ocean wave: a swell rising, curling over, crashing in spray; ride it on a warp"),
    "bonfire": icons.Icon(bonfire, 3, {11: 90}, "a fire on crossed logs: low, tall and leaning, the other way with sparks"),
    "spirit": icons.Icon(spirit, 3, {10: 140, 11: 60}, "a spirit rising, a wisp for a body: arms down, out, up; drift it up the wall"),
    "hand_drum": icons.Icon(hand_drum, 2, {11: 150}, "a hand drum and a hand: raised, then striking the skin, which rings"),
}
icons.add(PICTURES, {"breaker": (3, {"water", "story", "nature"}), "bonfire": (3, {"party", "fire", "story"}),
                     "spirit": (2, {"story", "calm", "spirit"}), "hand_drum": (4, {"party", "music", "beat"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(text: str, room: int, colors=("yellow", "red"), gap: float = 20, height: float = 170) -> list[list[int]]:
    """A word seen double: a sharp copy and a rougher ghost of it in another colour, out of register."""
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=290 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 2.2, back=motion.hard_fit(front, room - len(front)))


def sea(color: str = "blue") -> list[list[int]]:
    """The horizon: one sheet of light low across the wall."""
    return motion.sheets((-290,), color)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 12                                   # points kept back from the room a frame has: about a tenth of a second


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing here is timed by blanked waits inside a frame, which the projector does not show on
    cue. A frame is thinned to the room the wire has since the cue before; one with no room at all is left out
    and noted in `missed`."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        """Word n of the line sung at `role`, clean, or None (no lyrics page, or a word that stays off the wall)."""
        return key_word(self.said(role), n)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = max(0, self.room(at) - SLACK)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not."""
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def lib(self, n: float, beat: float, look_id: str, label: str, beats: float = 4, names: tuple = (), recolor: tuple = (),
            least: float = 0.7, role: str | None = None, **how) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat, as one cue: a drawn frame thinned to the
        room it has, or a Program list (the projector's own animations included) with its steps merged in pairs
        until it can be sent in time. recolor: Program colours to cycle through instead of the look's own (a
        built-in animation is tinted by the first). Noted in `missed` if it cannot be sent at all."""
        at = bar(n, beat)
        cue = library.get(look_id).cues(at, grid=G, beats=beats, label=label, **how)[0]
        tags = dict(names=names, look=look_id, role=role, lands=[])
        if cue.kind == "frame":
            room = max(0, self.room(at) - SLACK)
            if len(cue.points) > room:
                if room < max(6, least * len(cue.points)):
                    self.missed.append(f"{where(at)}: {label} ({len(cue.points)} points, room for {room})")
                    return None
                cue.points = art.fit_point_budget(cue.points, room)
            return self._add(cue, text=None, **tags)
        scenes = [dataclasses.replace(sc, channels={**sc.channels, "color": recolor[i % len(recolor)]}) if recolor else sc
                  for i, sc in enumerate(cue.scenes)]
        last = self.last(at)
        while True:
            made = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(made.commands[:1] if chained else made.commands) - last.at >= SEND_GAP:
                return self._add(made, scenes=scenes, **tags)
            if len(scenes) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            scenes = [dataclasses.replace(x, seconds=min(25.5, round(x.seconds + y.seconds, 1))) for x, y in zip(scenes[::2], scenes[1::2])] + \
                     (scenes[-1:] if len(scenes) % 2 else [])

    def between(self, n: float, label: str, specs: list[tuple], label2: str | None = None, specs2: list[tuple] | None = None) -> None:
        """The five beats between two pictures two bars apart (on bars n and n + 2): one list from beat 4 of bar n,
        and the configuration changing again on beat 2.5 of bar n + 1 (the second pattern, or the first one
        mirrored and turned round), which still leaves the next picture two and a half beats to arrive."""
        self.lit(n, label, specs, 2.5, beat=3)
        if specs2 is None:
            half = len(specs) // 2
            label2, specs2 = f"{label}, mirrored", motion.also(specs[half:] + specs[:half], vflip=150)
        self.lit(n + 1, label2, specs2, 2.5, beat=1.5)

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        """The look on a downbeat that the music drops into: a blackout cue and then the frame where there is time
        for both, else one frame that is dark first (a dark lead before a single shape is fine on the projector)."""
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:
            cue = self.slam(n, label, points, motion_)
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def say(self, n: float, beat: float, role: str, index: int, what: str, scheme: str, fallback, motion_=None,
            beside=None, font: str = "Futural", height: float = 190, beside_names: tuple = (), fans: tuple = ()) -> show.Cue | None:
        """Word `index` of the line sung at `role`, big, with `beside` (points) above it if there is room, or with
        `fans` (two colours) of beams from the bottom corners crossing under it; or, with no lyrics page (or a word
        that stays off the wall), the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        room = min(150, self.room(bar(n, beat)) - SLACK)
        extra = beside or (motion.corner_fans(2, fans, 0.45) if fans else [])
        if fans and said and room - len(extra) < motion.floor_cost(said, font) + 8:
            extra, fans = [], ()                         # no room for the beams: the word alone, whole
        if said and room - len(extra) >= max(24, motion.floor_cost(said, font) + 8):
            y = -90 if beside else 110 if fans else 0
            points = word(said, scheme, min(motion.cost(said, font), room - len(extra)), height, 300, y=y, font=font) + extra
            return self.pic(n, beat, f"{what}: the line's word ({font}, {scheme})" + (f" under {', '.join(beside_names)}" if beside else
                                                                         " over beams crossing from the corners" if fans else ""),
                            points, motion_ or {11: 80}, role=role, text=said, names=beside_names if beside else ())
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


def word_room(text: str, room: int, font: str = "Futural") -> int:
    """Points for a word: all it needs to read whole, or what there is room for (never under its floor)."""
    return max(motion.floor_cost(text, font) + 8, min(motion.cost(text, font), room))


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title word, a different way each time it comes back: (points, motion, how, pictures). Always in the plain
    font, whole, with only a few lines round it, so it reads."""
    m = motion
    room = min(room, 150)
    if k == 0:
        fire = P("bonfire", 0, ("red", "yellow"), 80, y=215)
        return (fire + word(WORD, "fire", word_room(WORD, room - len(fire)), 140, 320, y=-70), {11: 90},
                "over a low fire (Futural, fire)", ("bonfire",))
    if k == 1:
        fans = m.corner_fans(3, ("red", "white"), 0.45)
        return (word(WORD, "alarm", word_room(WORD, room - len(fans)), 150, 320, y=110) + fans, {11: 200},
                "over beams crossing from the corners (Futural, red and white)", ())
    if k == 2:
        rays = m.rays_round(8, "yellow", 270, 335, 0.7)
        return (word(WORD, "gold", word_room(WORD, room - len(rays)), 150, 310) + rays, {11: 110},
                "in a ring of gold rays (Futural, gold)", ())
    if k == 3:
        drum = P("hand_drum", 1, ("red", "white"), 80, y=220)
        return (drum + word(WORD, "champagne", word_room(WORD, room - len(drum)), 140, 320, y=-60), {11: 150},
                "under the drum as it is struck (Futural, champagne)", ("hand_drum",))
    if k == 4:
        return (m.lettering(WORD, "Futural", "rainbow", 170, budget=word_room(WORD, room), width=320), {11: 160},
                "a colour a letter, big (Futural, rainbow)", ())
    swell = P("breaker", 0, ("blue", "purple"), 80, y=220)
    return (swell + word(WORD, "frost", word_room(WORD, room - len(swell)), 150, 320, y=-50), {11: 140, 5: 110},
            "over the night sea, a swell rising behind it (Futural, frost)", ("breaker",))


def sea_word(k: int, said: str | None, room: int) -> tuple[list[list[int]], dict, str, tuple] | None:
    """The line's last word about the sea, a different way each time it is sung on the wall; None without it."""
    if not said:
        return None
    room = min(room, 130)
    if k == 0:
        swell = P("wave", 1, ("blue", "cyan"), 300, y=-210, steps=2)
        return (swell + word(said, "ice", word_room(said, room - len(swell)), 170, 300, y=70), {11: 160},
                "riding a swell (Futural, ice)", ("wave",))
    line = sea("cyan")
    return (word(said, "aqua", word_room(said, room - len(line)), 170, 300, y=40) + line, {11: 160},
            "rocking on the water line (Futural, aqua)", ())


def sweep(s: Score, drop: int, n: float, beat: float, look_id: str, label: str, colors: tuple, specs: list[tuple],
          beats: float) -> None:
    """One slot between pictures in a drop: a haze sweep (a frame of long beams moving through the air) if this drop
    drew one (HAZE_SWEEPS), else the beam list `specs`."""
    if HAZE_SWEEPS[drop]:
        s.lib(n, beat, look_id, f"{label}, haze sweep", colors=colors)
    else:
        s.lit(n, label, specs, beats, beat=beat)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-12: the sea at night, blue and white; violet for the visions. The A-Knot draws itself in over the
    sea and sits inside the motif's ring of rays."""
    m = motion
    bw = ("blue", "white")
    at = lambda i, beats=0.0: (ONSETS["intro"][i][0], ONSETS["intro"][i][1] + beats)
    s.dark(-0.5, "dark")
    s.lib(0, 0, "geo:waves_flow", "Intro: the sea at night, lines of swell drifting, blue", colors=bw)
    s.pic(*at(0), "Intro, line 1: two people hand in hand, swaying, over the sea", P("couple", 0, bw, 230, y=30) + sea(), {8: 150, 11: 60},
          role="i0", names=("couple",))
    s.pic(1, 2.25, "Intro, line 1: a heart, beating, over the sea", P("heart", 1, ("purple", "white"), 200, y=40) + sea(), {11: 90},
          role="i0", names=("heart",))
    s.lib(2, 0.5, "haze:rolling_swell", "Intro: a swell of light rolling across the room, blue", colors=bw)
    got = sea_word(0, s.key("i0"), s.room(bar(2, 3)) - SLACK)
    if got:
        points, motion_, how, names = got
        s.pic(2, 3, f"Intro, line 1: the line's word {how}", points, motion_, role="i0", names=names, text=s.key("i0"))
    else:
        s.pic(2, 3, "Intro, line 1: two lines of swell rolling", P("wave", 1, bw, 300), {11: 160}, role="i0", names=("wave",))
    s.pic(3, 1.5, "Intro: the A-Knot draws itself in over the sea, white", art.fit_point_budget(brand.knot_partial(0.6), 60) + sea(),
          {11: 120}, names=("knot",))
    s.pic(4, 0, "Intro: THE MOTIF far off: a low swell, the A-Knot over it, in a ring of blue rays",
          P("breaker", 0, bw, 110, y=-170) + brand.knot("white", size=300, y=70, budget=46) + m.rays_round(10, "blue", 260, 335),
          {11: 120}, names=("breaker", "knot"))
    s.lit(4, "Intro: a fan of beams sweeping slowly, blue", m.fan_scan(BLUE, WHITE, 0), 2, beat=3)
    # bars 5-12: the visions (violet)
    v = ("purple", "white")
    s.pic(*at(1), "Intro, line 2: an eye opens: a vision", P("eye", 0, v, 240), {11: 150}, role="i1", names=("eye",))
    s.lit(5, "Intro: petals opening, violet", m.bloom(VIOLET, WHITE, 0), 2, beat=3.25)
    s.say(6, 1.25, "i1", -1, "Intro, line 2", "royal", ("Intro, line 2: the eye looks about in a ring of violet rays",
          P("eye", 1, v, 180) + m.rays_round(8, "purple", 240, 320), {11: 150}, ("eye",)), {11: 120}, height=170)
    s.pic(*at(2), "Intro, line 3: a spiral, spinning", P("spiral", 1, v, 240), {6: 190}, role="i2", names=("spiral",))
    s.lib(7, 3.0, "seq:galaxy", "Intro: a galaxy draws itself and spins away, violet and white", beats=2.25, recolor=(VIOLET, WHITE))
    s.say(8, 1.0, "i2", -1, "Intro, line 3", "violet", ("Intro, line 3: three sparkles, turning", P("sparkles", 0, ("white", "purple"), 250),
          {6: 150}, ("sparkles",)), {11: 120}, height=150)
    s.lit(8, "Intro: rings falling slowly inwards, blue and violet", m.tunnel(BLUE, VIOLET, 0), 1.75, beat=3.25)
    s.pic(*at(3), "Intro, line 4: the two of them twirl", P("couple", 1, bw, 240, y=30) + sea(), {8: 160, 11: 60}, role="i3", names=("couple",))
    s.lib(9, 3.25, "seq:kaleidoscope", "Intro: a mandala stepping round, violet and blue", beats=2, recolor=(VIOLET, BLUE, WHITE))
    got = sea_word(1, s.key("i3"), s.room(bar(10, 1.25)) - SLACK)
    if got:
        points, motion_, how, names = got
        s.pic(10, 1.25, f"Intro, line 4: the line's word {how}", points, motion_, role="i3", names=names, text=s.key("i3"))
    else:
        s.pic(10, 1.25, "Intro, line 4: the swell rises higher", P("breaker", 0, bw, 230), {11: 150}, role="i3", names=("breaker",))
    s.pic(*at(4), "Intro, line 5: the spiral seen double, violet and blue, spinning",
          icons.double_vision(P("spiral", 2, ("purple",), 200), 22, ("purple", "blue"), rise=26), {6: 210}, role="i4", names=("spiral",))
    s.rise(11, "Riser: twelve beams strobing faster and faster, white and blue", lambda i: spec(m.STAR12, color=(WHITE, BLUE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 1.5, 0.25, 0.1, beat=3.0)


def _drop1(s: Score) -> None:
    """Bars 13-28: drop 1, the blue water (cyan, blue, white): a picture every two bars, beams between: the motif,
    a storm of waves, a hand drum struck, a whale and then fish leaping (the projector's own animations), the
    wave crashing, the A-Knot printed twice and at the end of a tunnel; then the wave catches fire."""
    m = motion
    cw, cb = ("cyan", "white"), ("blue", "cyan")
    s.hit(13, "DROP 1: THE MOTIF: the wave curling over inside thirty beams, white, cyan and blue",
          m.radial(30, ("white", "cyan", "white", "blue")) + P("breaker", 1, ("white",), 120), {6: 215}, names=("breaker",))
    s.between(13, "Drop 1: the lattice chase, cyan and white", busy(m.lattice(CYAN, WHITE, 1))[:12],
              "Drop 1: the star strobes, white and cyan", m.strobe(m.star_strobe(WHITE, CYAN, 0))[:12])
    s.lib(15, 0, "geo:waves_storm", "Drop 1: the sea rises in a storm of waves, cyan", colors=cw, names=("waves",))
    s.lit(15, "Drop 1: gates rushing past, cyan and white", busy(m.gate_rush(CYAN, WHITE, 1), "twist")[:12], 2.5, beat=3)
    sweep(s, 13, 16, 1.5, "haze:beam_sweep", "Drop 1: a beam sweeping the room, cyan", cw, m.weave(CYAN, WHITE, 1)[:8], 2.5)
    s.pic(17, 0, "Drop 1: a hand drum, struck on the beat", P("hand_drum", 1, cw, 240), {11: 150}, names=("hand_drum",))
    s.lit(17, "Drop 1: curtains of beams scanning, blue and white", busy(m.curtain(BLUE, WHITE, 0), "flip")[:12], 2.5, beat=3)
    s.lib(18, 1.5, "seq:tunnel_run", "Drop 1: rings rushing past, a tunnel flight, cyan and blue", beats=2.5, recolor=(CYAN, BLUE, WHITE))
    s.lib(19, 0, "prog:animation_a:32", "Drop 1: a whale surfaces and dives (the projector's own animation), blue", beats=5,
          recolor=(BLUE,), names=("whale",))
    s.lit(20, "Drop 1: rings rushing out, cyan and white", busy(m.tunnel(CYAN, WHITE, 1))[:12], 3, beat=1)
    s.pic(21, 0, "Drop 1: the wave crashes down in spray", P("breaker", 2, cw, 250) + m.rays_round(8, "white", 270, 335),
          {11: 160}, names=("breaker",))
    s.between(21, "Drop 1: four stars chasing, white and cyan", busy(m.star_chase(WHITE, CYAN, 0))[:12],
              "Drop 1: a fan thrown side to side, blue and white", m.fan_scan(BLUE, WHITE, 1)[:8])
    s.lib(23, 0, "logo:wall_cross", "Drop 1: the A-Knot where two beams cross the wall, cyan and blue", colors=cb, names=("knot",))
    s.between(23, "Drop 1: the scissor, blue and cyan", busy(m.scissor(BLUE, CYAN, 0), "twist")[:12])
    s.lib(25, 0, "prog:animation_a:21", "Drop 1: fish leaping out of the water (the projector's own animation), cyan", beats=5,
          recolor=(CYAN,), names=("fish",))
    s.lit(26, "Drop 1: pinwheels, blue and white", busy(m.pinwheel(BLUE, WHITE, 0))[:12], 3, beat=1)
    s.lib(27, 0, "logo:knot_target", "Drop 1: the A-Knot at the end of a tunnel of rings, cyan", colors=cw, names=("knot",))
    s.lit(27, "Drop 1: the cross clicking round, cyan and white", busy(m.cross_click(CYAN, WHITE, 1))[:12], 1.75, beat=2.25)
    s.pic(28, 0, "THE MOTIF catches fire: the wave curling over, red and gold, in a ring of rays",
          P("breaker", 1, ("yellow", "red"), 210) + m.rays_round(10, "red", 270, 335), {11: 150}, names=("breaker",))
    s.lit(28, "The fire takes: steps and zigzags running, red and gold", m.ladder(RED, GOLD, 0)[:8], 2.75, beat=2.25)


def _chant(s: Score) -> None:
    """Bars 29-44: the chant, the fire on the beach (red, gold, white). Each pair of bars: the line's picture on its
    onset, the title word or the answer's word on beat 3 or 4, beams until the next line: lists, a starburst, the
    projector's own dancer throwing sparks, a corkscrew of beams; the A-Knot in a halo as the bass goes."""
    m = motion
    fy = ("red", "yellow")
    at = lambda i: ONSETS["chant"][i][:2]

    def beams(n: int, label: str, specs: list[tuple], label2: str, specs2: list[tuple]) -> None:
        """Two lists between the picture on bar n and the next line on beat 2 of bar n + 2."""
        s.lit(n + 1, label, specs, 1.25, beat=1.25)
        s.lit(n + 1, label2, specs2, 2.5, beat=2.5)

    def title(n: int, k: int, picture: tuple | None = None) -> None:
        """Every other line is the title alone, chanted across the bar: the word on its onset, then the line's
        picture (what, points, motion, names) or, when the word brought its own picture, beams."""
        role = f"c{(n - 29) // 2}"
        word_, wmotion, how, wnames = the_word(k, s.room(bar(n, 1.0)) - SLACK)
        s.pic(n, 1.0, f"The chant, {role}: '{WORD}' {how}", word_, wmotion, role=role, names=wnames, text=WORD)
        if picture:
            what, points, motion_, names = picture
            s.pic(n, 3.0, f"The chant, {role}: {what}", points, motion_, role=role, names=names, least=0.5)
        else:
            s.lit(n, f"Chant: the star strobes after the word, red and gold", m.strobe(m.star_strobe(RED, GOLD, n % 2))[:8], 2, beat=3.25)

    title(29, 0)
    s.lit(30, "Chant: the lattice chase, red and gold", busy(m.lattice(RED, GOLD, 0))[:12], 2.75, beat=1.25)
    s.pic(*at(1), "The chant, line 2: a spirit rises out of the fire", P("spirit", 0, ("white", "yellow"), 170, y=60) +
          P("bonfire", 0, fy, 90, y=-210), {11: 60}, role="c1", names=("spirit", "bonfire"))
    s.say(31, 2.0, "c1", -1, "The chant, line 2", "champagne", ("The chant, line 2: the spirit higher, arms out", P("spirit", 1, ("white", "yellow"), 250),
          {11: 60}, ("spirit",)), {11: 160}, height=160, fans=("yellow", "white"))
    s.lit(32, "Chant: gates rushing past, red and gold", busy(m.gate_rush(RED, GOLD, 0), "twist")[:8], 1.75, beat=0.25)
    s.lit(32, "Chant: orbits, gold and white", busy(m.orbit(GOLD, WHITE, 0))[:12], 3, beat=2.0)
    title(33, 3, ("the fire, taller, leaning in the wind", P("bonfire", 1, fy, 260), {11: 120}, ("bonfire",)))
    beams(33, "Chant: curtains of beams scanning, red and white", busy(m.curtain(RED, WHITE, 0), "flip")[:8],
          "Chant: the scissor opens and closes, red and gold", m.strobe(m.scissor(RED, GOLD, 0))[:8])
    s.pic(*at(3), "The chant, line 4: a dancer throws an arm up", P("dancer", 0, ("yellow", "white"), 250), {11: 60}, role="c3", names=("dancer",))
    s.say(35, 3.0, "c3", 2, "The chant, line 4", "fire", ("The chant, line 4: the dancer jumps", P("dancer", 3, ("red", "yellow"), 280),
          {11: 150}, ("dancer",)), {11: 150}, height=170, fans=("red", "yellow"))
    s.lit(36, "Chant: the star strobes, gold and white", m.strobe(m.star_strobe(GOLD, WHITE, 0))[:12], 3.75, beat=1.25)
    title(37, 1, ("the hand drum, struck", P("hand_drum", 1, ("yellow", "red"), 250), {11: 170}, ("hand_drum",)))
    s.lit(38, "Chant: gates rushing past, gold and red", busy(m.gate_rush(GOLD, RED, 1), "twist")[:12], 2.75, beat=1.25)
    s.pic(*at(5), "The chant, line 6: the spirit, arms up, in a ring of rays", P("spirit", 2, ("white", "yellow"), 230) +
          m.rays_round(10, "red", 260, 335), {11: 60}, role="c5", names=("spirit",))
    s.say(39, 2.0, "c5", -1, "The chant, line 6", "alarm", ("The chant, line 6: the spirit highest, red and gold",
          P("spirit", 2, ("yellow", "red"), 260), {11: 60}, ("spirit",)), {11: 170}, height=160, fans=("red", "white"))
    s.lit(40, "Chant: the cross clicking round, gold and red", busy(m.cross_click(GOLD, RED, 0))[:8], 1.75, beat=0.25)
    s.lit(40, "Chant: orbits, red and white", busy(m.orbit(RED, WHITE, 1))[:8], 2.0, beat=2.0)
    title(41, 2, ("a crowd round the fire, arms up", P("people", 1, ("white", "yellow"), 260), {11: 120}, ("people",)))
    beams(41, "Chant: the woven lattice, red and gold", m.weave(RED, GOLD, 0)[:8], "Chant: the star strobes, red and white",
          m.strobe(m.star_strobe(RED, WHITE, 1))[:8])
    s.pic(*at(7), "The chant, line 8: a whole dance floor", P("dancefloor", 1, ("yellow", "red"), 290), {11: 90}, role="c7", names=("dancefloor",))
    s.say(43, 3.0, "c7", 2, "The chant, line 8", "gold", ("The chant, line 8: the dance floor jumps", P("dancefloor", 2, ("red", "yellow"), 300),
          {11: 150}, ("dancefloor",)), {11: 150}, height=170, font="Script", fans=("yellow", "red"))
    s.lib(44, 1.25, "logo:knot_halo", "Chant: the bass goes: the A-Knot radiating rays, red and gold", colors=fy, names=("knot",))


def _break(s: Score) -> None:
    """Bars 45-52: THE HAZE SECTION. No picture on the wall: beams in the air, violet and green, few points and long
    lines. The sea calms (a sheet overhead swelling like water, a ceiling and a floor of light); the line about
    swaying gets beams that sway (a fan swinging on its first word, searchlights rocking on the next); the line
    about a vision gets a cone of light opening like an eye; a strobe climbs into the gap between."""
    m = motion
    vg = ("purple", "green")
    at = lambda i, beats=0.0: (ONSETS["break"][i][0], ONSETS["break"][i][1] + beats)
    s.lib(45, 0, "haze:liquid_sky", "Break, haze: a sheet of light overhead, swelling like water, violet", colors=vg)
    s.lit(45, "Break, haze: one sheet of light turning slowly, green", m.beam(GREEN, 1), 2.5, beat=3)
    s.lib(46, 1.5, "haze:ceiling_and_floor", "Break, haze: a ceiling and a floor of light, swelling, violet and green", colors=vg)
    s.lib(*at(0), "haze:fan_swing", "Break, line 1, haze: a fan of beams swaying, violet and white", colors=("purple", "white"),
          names=("swaying beams",), role="b0")
    s.lib(*at(0, 2.5), "haze:searchlights", "Break, line 1, haze: searchlights rocking side to side, green", colors=("green", "white"),
          names=("swaying beams",), role="b0")
    s.lit(48, "Break, haze: two sheets scissoring, violet and green", m.twin(VIOLET, GREEN, 0), 2.5, beat=1.5)
    s.rise(49, "Riser: twelve beams strobing faster and faster, violet, white and green",
           lambda i: spec(m.STAR12, color=(VIOLET, WHITE, GREEN)[i % 3], rotate=(64 - 7 * i) % 65, zoom=230), 6.5, 0.3, 0.1, beat=2.5)
    s.lib(*at(1), "haze:portal", "Break, line 2, haze: a cone of light opening like an eye, violet", colors=("purple", "white"),
          names=("cone of light",), role="b1")


def _drop2(s: Score) -> None:
    """Bars 53-64: drop 2, the peak, in every colour; the A-Knot in every colour; the end of the story at 63:
    sunrise over the sea."""
    m, r = motion, motion.rainbow
    s.hit(53, "DROP 2, THE RAINBOW AT LAST: THE MOTIF curling over inside thirty beams in every colour",
          m.radial(30, SIX) + R("breaker", 1, 120), {6: 230}, names=("breaker",))
    s.between(53, "Rainbow: the lattice in every colour", busy(r(m.lattice, 0))[:12], "Rainbow: starbursts and rings, a colour an eighth",
              m.burst(RAINBOW, 0)[:8])
    s.pic(55, 0, "Rainbow: the fire roaring, every flame a colour", R("bonfire", 2, 270), {11: 150}, names=("bonfire",))
    s.lit(55, "Rainbow: curtains of beams in every colour", busy(r(m.curtain, 0), "flip")[:12], 2.5, beat=3)
    s.lib(56, 1.25, "haze:helix_storm", "Rainbow: a storm of helixes, every colour", colors=SIX)
    points, motion_, how, names = the_word(4, s.room(bar(57)) - SLACK)
    s.pic(57, 0, f"Rainbow: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.lit(57, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1), "twist")[:12], 2.5, beat=3)
    sweep(s, 53, 58, 1.5, "haze:light_sheet_sweep", "Rainbow: a sheet of light sweeping the room, every colour", SIX,
          m.burst(RAINBOW, 1)[:8], 2.5)
    s.pic(59, 0, "Rainbow: the dance floor, every dancer a colour", R("dancefloor", 1, 300), {11: 90}, names=("dancefloor",))
    s.lit(59, "Rainbow: gates rushing past in every colour", busy(r(m.gate_rush, 0), "twist")[:12], 2.5, beat=3)
    s.lib(60, 1.5, "geo:spirograph_7_2", "Rainbow: a spirograph tumbling, every colour", colors=SIX)
    s.lib(61, 0, "logo:knot_diamond", "Rainbow: the A-Knot in a diamond, every colour", colors=SIX, names=("knot",))
    s.between(61, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12], "Rainbow: four stars chasing in every colour",
              r(m.star_chase, 0)[:8])
    s.pic(63, 0, "Sunrise, the end of the story: the two of them, hand in hand, as the sun comes up over the sea",
          P("sun", 1, ("yellow", "red"), 110, y=190) + P("couple", 0, ("white", "yellow"), 150, y=-60) + sea("yellow"), {11: 120},
          names=("sun", "couple"))
    s.lit(63, "Sunrise: the woven lattice in every colour", r(m.weave, 1)[:8], 2, beat=3)
    s.lit(64, "Sunrise: starbursts strobing, a colour a flash", m.strobe(m.burst(RAINBOW, 2))[:8], 3, beat=1.0)


def credit_fans(colors: tuple, top: bool = False) -> list[list[int]]:
    """The beams round a credit: fans from the two corners crossing under (or over) the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=not top)


def _credits(s: Score) -> None:
    """Bars 65-72: the artists, two bars each, breathing and swaying in fans of beams from the corners (over the end
    of the drop and the tail), then the title over the night sea; dark before the file ends."""
    m = motion
    s.pic(65, 0, f"Credit: '{CREDITS[0]}', a colour a letter, in fans of beams (Futural, rainbow)",
          m.lettering(CREDITS[0], "Futural", "rainbow", 110, y=225, budget=CREDIT_BUDGET, width=300) + credit_fans(("red", "green")),
          CREDIT_MOTION, text=CREDITS[0], names=(), least=0.5)
    s.pic(67, 0, f"Credit: '{CREDITS[1]}', on two lines, in fans of beams (Futural, sunset)",
          art.shift(m.stacked(CREDITS[1].split(), "Futural", "sunset", CREDIT_BUDGET, scale=0.5), dy=235) + credit_fans(("cyan", "purple")),
          CREDIT_MOTION, text=CREDITS[1], names=(), least=0.5)
    s.pic(69, 0, f"Credit: '{CREDITS[2]}', gold and white, in fans of beams (Futural, champagne)",
          m.lettering(CREDITS[2], "Futural", "champagne", 120, y=200, budget=CREDIT_BUDGET, width=330) + credit_fans(("yellow", "white")),
          CREDIT_MOTION, text=CREDITS[2], names=(), least=0.5)
    points, motion_, how, names = the_word(5, s.room(bar(71)) - SLACK)
    s.pic(71, 0, f"The title: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.dark(bar(72, 3), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: in the drops it
       turns like a coin (sideways and over the top in turn; gently in the intro) so the wall never stops between beam lists; elsewhere
       it sways (a warp of at least WARP_FLOOR). Words never turn (they must stay readable): they sway harder in
       the drops instead."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == "frame" and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
    turn = 0
    for cue in built:
        if cue.kind != "frame":
            continue
        c = list(cue.cnf or [0] * 13)
        coin = next((speed for first, last, speed in LIVELY if first <= (cue.at - BAR0) / BAR < last), 0)
        drop = coin and (cue.at - BAR0) / BAR >= DROPS[0]
        if not any(v >= 128 for v in c[6:11]):
            if coin and not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = coin
                turn += 1
            c[11] = max(c[11], WORD_SWAY if drop else WARP_FLOOR)
        cue.cnf = c


SCORE = (_intro, _drop1, _chant, _break, _drop2, _credits)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':10} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:10} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.bombalaya_camoufly_remix [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/bombalaya-icons.png"))
        return
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in argv else None)
    if "--pictures" in argv:
        print(picture_report(pasted))
    elif "--slots" in argv:
        print(slot_report(pasted, words="--no-words" not in argv))
    elif "--missed" in argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
