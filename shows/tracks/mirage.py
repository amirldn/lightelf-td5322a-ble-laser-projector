"""Mirage by MPH and Skrillex: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/mirage.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/mirage-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 142.001 BPM, the first downbeat at 0.446 s, so bar n starts at 0.446 + 1.6901 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts the first beat at 0.023 s, and the sub bass comes back in exactly
one beat after that grid's bar lines at every drop (beats 97, 193, 417 and 497 of it), so bar one is the second
beat: 0.446. The playlist analysis agrees here (142.0, 0.446); the drops are bars 24, 48, 104 and 124, and the bass
cuts out for three beats just before bar 140 and comes back on it.

THE SONG, as whole bars (a bass track: a Jamaican vocal sample, an MC, and drops):

    bars   0-7    intro: a low pad, nothing else
    bars   8-11   the chant riff (a one-bar vocal chop, the page's bracketed grunts)
    bars  12-15   the sample's couplet twice: a line about falling ill, and its answer about a pastry
    bars  16-19   the chant riff again
    bars  20-23   the couplet twice more, the bass gone (the build); bar 23 stutters and rewinds
    bars  24-39   DROP 1; the chant riff under it at 32-35, the couplet twice at 36-39
    bars  40-47   build 2: the chant riff, then the couplet twice, the last line stuttering on the word "buy"
    bars  48-63   DROP 2, thinning from 60
    bars  64-71   the MC, five lines, the beat nearly gone
    bars  72-79   the mirage: pads, the couplet twice at half time (a line every two bars)
    bars  80-95   the climb: rising pads; from 88 the pastry chanted over and over, the stutter at 95
    bars  96-103  breakdown: the MC again, three lines, then the stutter into the drop
    bars 104-123  DROP 3, then four bars of risers and the stutter
    bars 124-139  THE LAST DROP (the peak); the stutter at 139, three beats without bass
    bars 140-155  the drop carries on, steadier: the second sample, eight lines about a girl, a line every two bars
    bars 156-163  the fade: the stutter and the last word, then nothing; the credits

THE STORY the pictures tell (the lyrics, scored literally, and the title):
  * The fever. Every time the first line comes round, a thermometer: cool, warm, hot, boiling over; seen double
    in the mirage; a dizzy face when the fever is worst; in the last drop it is green again (the cure worked).
  * The cure. Every time the pastry line comes round: a coin on "buy", then the pastry, and the line's last word
    from the page in a new way every time (`the_word`): steaming under a pastry, seen double, in fire with rays, a
    row of pastries, ... The chant at 88-95 multiplies them: one, two, three, four, a ring of them.
  * The motif: THE MIRAGE SUN, a sun on a desert horizon with heat shimmering under it. A sliver at the start; on
    every drop it is higher and blazes harder (half up in gold, doubled in red and white, clear of the horizon in
    green, gold and red with thirty rays, the whole rainbow at the peak); at the end it sets, answering the start.
  * The MC: a megaphone when he calls for attention, a stopwatch for the wait he gives them, a note and a dancer for the
    vibes, a question mark and an arrow for whether they come up, and a crowd that a rope pulls up.
  * The girl of the last sample: a figure, a handbag, a dancer, strangers that multiply; her name and the jibe
    never go on the wall (a named person: pictures only), nor does the swear word of the first sample.
  * The rewind (bar 23) is an arrow thrown backwards; every stutter on "buy" is coins spinning.

COLOUR, a plan per section: cyan and white for the dawn (intro); gold and cyan for the couplets; gold and red for
drop 1 (the heat); violet and cyan for the fever dream of build 2; red and white for drop 2 (the fever spikes);
green and white for the MC; violet and blue for the mirage; gold creeping in through the climb; white and violet
for the breakdown; green, gold and red for drop 3 (the pastry shop's colours); THE WHOLE RAINBOW only from bar 124
(PEAK); then sunset colours (red, gold, violet) for the girl and the credits.

CREDITS: MPH, then SKRILLEX, two bars each over the fade, then the title seen double as the sun sets.

Where the words go was measured on the song: the couplet's position by matching the clear pass at bars 12-13
against the rest of the track (it recurs at 14, 20, 22, 36, 38, 44 and 46, a line starting on beat 3 and its
answer just after the next bar line); the chant riff likewise (8-11, 16-19, 32-34, 40-43, 124-127, 132-135); the
MC and the half-time lines from onsets of the harmonic part in the voice band (good to about half a beat); the
last sample's lines from the same (good to about a beat: the drop is dense). `.venv/bin/python -m
shows.tracks.mirage --slots --no-words` prints where each line lands without printing it.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Mirage"
ARTIST = "MPH, Skrillex"
CREDITS = ("MPH", "SKRILLEX")
AUDIO = "music/mirage.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "mirage-lyrics.txt"
DURATION = 291.97

BPM = 142.001
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.446                     # the first downbeat (the kick grid's first beat, 0.023 s, is the bar's upbeat)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (8, "the chant"), (12, "the couplet"), (16, "the chant"), (20, "the couplet: build"), (24, "DROP 1"),
    (40, "build 2: fever dream"), (48, "DROP 2"), (60, "drop 2 thins"), (64, "the MC"), (72, "the mirage"),
    (80, "the climb"), (88, "the climb: the chant"), (96, "breakdown: the MC"), (104, "DROP 3"), (120, "risers"),
    (124, "THE LAST DROP: RAINBOW"), (140, "the girl"), (156, "the fade: credits")]
PEAK = 124                                   # the rainbow waits for this bar
BLACKOUT = 0.72
WORD = TITLE.upper()
OWN_WORDS = (WORD,)                          # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: not spelt out here): the swear
# word of the first sample, and the name of the girl in the second.
BLOCKED = {"5b83a5f9", "de7de37a", "7e0d7f8a"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
FIRST, ANSWER = 2.0, 0.25                      # a couplet: the first line on beat 3 of its bar, the answer just after the next bar line
COUPLETS = {"a": (12, 14, 20, 22), "b": (36, 38), "c": (44, 46)}
ONSETS = {
    "mc": [(64, 1.75, 1.5), (65, 2.0, 4.5), (67, 1.3, 4.5), (68, 2.5, 4.0), (70, 1.0, 3.0)],
    "e": [(73, 3.5, 7.0), (75, 3.5, 7.0), (77, 3.5, 7.0), (79, 3.5, 7.0)],
    "tp": [(88, 0.0, 8.0), (90, 0.0, 8.0), (92, 0.0, 8.0), (94, 0.0, 6.0)],
    "buy": [(95, 2.0, 2.0)],
    "mc2": [(96, 0.5, 6.0), (98, 0.0, 6.0), (100, 0.0, 6.0)],
    "g": [(141, 1.25, 4.0), (143, 1.25, 4.0), (145, 1.3, 4.0), (147, 1.25, 4.0), (149, 3.25, 4.0), (151, 3.25, 4.0),
          (153, 3.25, 4.0), (155, 3.25, 2.5)],
    "end": [(156, 2.0, 2.0), (157, 2.0, 1.5)],
}
# The asides (bracketed on the page), in its order: (bar, beat, the show's name for it)
ASIDES = [(23, 2.0, "rewind"), (32, 0.0, "chant 0"), (34, 0.0, "chant 1"), (42, 0.0, "chant 2"), (103, 2.0, "stutter")]


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  build 2' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the order of the lyrics page (it has no section headers: its sung lines are dealt out
    in order to these line slots, its bracketed asides to the ad-lib slots)."""
    S, part = Slot, ("song", 0)
    line = lambda n, beat, beats, role: S(n + beat / 4, beats, "line", part, role=role)
    out = []
    for key, firsts in COUPLETS.items():
        for i, x in enumerate(firsts):
            out += [line(x, FIRST, 2.0, f"{key}{2 * i}"), line(x + 1, ANSWER, 3.5, f"{key}{2 * i + 1}")]
    out[7] = line(23, 0.0, 1.5, "a7")              # the first sample's last line is short, on the bar line
    out += [line(n, b, d, f"mc{i}") for i, (n, b, d) in enumerate(ONSETS["mc"])]
    out += [line(n, b, d, f"e{i}") for i, (n, b, d) in enumerate(ONSETS["e"])]
    out += [line(n, b, d, f"tp{i}") for i, (n, b, d) in enumerate(ONSETS["tp"])]
    out += [line(n, b, d, "buy0") for n, b, d in ONSETS["buy"]]
    out += [line(n, b, d, f"mc{5 + i}") for i, (n, b, d) in enumerate(ONSETS["mc2"])]
    out += [line(n, b, d, f"g{i}") for i, (n, b, d) in enumerate(ONSETS["g"])]
    out += [line(n, b, d, role) for (n, b, d), role in zip(ONSETS["end"], ("buy1", "last"))]
    out += [S(n + b / 4, 1, "adlib", part, role=role) for n, b, role in ASIDES]
    return out


def lyrics_source() -> str:
    """The pasted lyrics page at music/mirage-lyrics.txt if it is there, else nothing."""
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
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def thermometer(k: int = 0) -> list:
    """A thermometer, its mercury a step higher each step: 0 cool, 1 warm, 2 hot, 3 boiling over (steam at the top)."""
    tube = [[-14, -50], [-14, 72]] + _arc(0, 72, 14, 14, 180, 0, 4)[1:] + [[14, -50]]
    bulb = _arc(0, -74, 28, 28, 63, 63 + 334, 10)
    level = (-16, 16, 48, 74)[k % 4]
    out = [(0, tube), (0, bulb), (1, [[0, -74], [0, level]])]
    out += [(1, [[-34, y], [-22, y]]) for y in (-10, 30)]                       # the scale
    if k % 4 == 3:
        out += [(1, [[x, 96], [x + 9, 108], [x - 3, 120]]) for x in (-30, 0, 30)]
    return out


def pastry(k: int = 0) -> list:
    """A half-moon pastry with a crimped edge: 0 as it is, 1 hot, steam rising off it."""
    dome = _arc(0, -40, 92, 80, 180, 0, 10)
    crimp = [[-80 + 16 * i, -40 + (12 if i % 2 else 0)] for i in range(11)]
    out = [(0, dome + [[-92, -40]]), (1, crimp)]
    if k % 2:
        out += [(1, [[x, 52], [x + 12, 72], [x - 6, 94], [x + 6, 112]]) for x in (-34, 0, 34)]
    return out


def mirage(k: int = 0) -> list:
    """The sun on a desert horizon, heat shimmering under it: 0 a sliver rising (or setting), 1 half up, 2 clear of
    the horizon, 3 clear with rays. The shimmer lines move on a quarter wave every step."""
    horizon = -24
    h = (-46, 0, 36, 36)[k % 4]                       # the sun's centre above the horizon
    r = 40
    if h - r < horizon:                               # cut by the horizon: draw only what is above it
        a = math.degrees(math.asin(max(-1.0, min(1.0, (horizon - h) / r))))
        sun = _arc(0, h, r, r, a, 180 - a, 9)
    else:
        sun = _arc(0, h, r, r, 90, 450, 12)
    out = [(0, [[-100, horizon], [100, horizon]]), (0, sun)]
    if k % 4 == 3:
        out += [(1, [[54 * math.cos(math.radians(a)), h + 54 * math.sin(math.radians(a))],
                     [76 * math.cos(math.radians(a)), h + 76 * math.sin(math.radians(a))]]) for a in range(0, 360, 45)
                if h + 54 * math.sin(math.radians(a)) > horizon]
    phase = k * math.pi / 2
    for y, w in ((-52, 70), (-80, 50)):
        out.append((1, [[-w + 2 * w * i / 8, y + 7 * math.sin(phase + i * 1.6)] for i in range(9)]))
    return out


def coin(k: int = 0) -> list:
    """A coin: 0 face on, a bar across it; 1 edge-on as it spins."""
    if k % 2:
        return [(0, _arc(0, 0, 26, 90, 90, 450, 10)), (1, [[0, -90], [0, 90]])]
    return [(0, _arc(0, 0, 88, 88, 90, 450, 12)), (1, _arc(0, 0, 62, 62, 90, 450, 8)), (1, [[0, -40], [0, 40]])]


def palm(k: int = 0) -> list:
    """A palm tree, its fronds swaying one way and then the other."""
    sway = (-10, 10)[k % 2]
    trunk = [[-12, -96], [-8, -40], [4, 10], [18, 52]]
    top = [18, 52]
    fronds = []
    for side, length, lift in ((-1, 88, 30), (-1, 62, 44), (1, 62, 44), (1, 88, 30)):
        bend = sway * side * 0.6
        fronds.append((1, [top, [top[0] + side * length * 0.45, top[1] + lift + bend],
                           [top[0] + side * length * 0.8, top[1] + lift * 0.6 + bend], [top[0] + side * length, top[1] - 16 + bend]]))
    return [(0, trunk)] + fronds


def megaphone(k: int = 0) -> list:
    """A megaphone, mouth to the right: 0 quiet, 1 with its sound going out in arcs."""
    out = [(0, [[-80, -18], [-80, 18], [-40, 18], [52, 62], [52, -62], [-40, -18], [-80, -18]]), (0, [[-50, -18], [-58, -58], [-38, -58], [-30, -18]])]
    if k % 2:
        out += [(1, _arc(52, 0, r, r * 1.1, -40, 40, 4)) for r in (26, 48)]
    return out


def handbag(k: int = 0) -> list:
    """A handbag: 0 still, 1 swung."""
    bag = [(0, [[-70, -80], [-84, 20], [84, 20], [70, -80], [-70, -80]]), (1, _arc(0, 20, 40, 52, 180, 0, 6)), (1, [[-14, -10], [14, -10]])]
    return _all(bag, turn=(0, 14)[k % 2])


PICTURES = {
    "thermometer": icons.Icon(thermometer, 4, {11: 60, 5: 110}, "the mercury climbs a step at a time and boils over"),
    "pastry": icons.Icon(pastry, 2, {8: 160}, "a half-moon pastry with a crimped edge; then hot, steaming; turns like a coin"),
    "mirage": icons.Icon(mirage, 4, {11: 110}, "the sun on a desert horizon, rising a step at a time, heat shimmering under it on a warp"),
    "coin": icons.Icon(coin, 2, {8: 200}, "a coin face on, then edge-on: it spins"),
    "palm": icons.Icon(palm, 2, {11: 90}, "a palm tree, fronds swaying one way then the other"),
    "megaphone": icons.Icon(megaphone, 2, {11: 60, 5: 110}, "a megaphone; then its sound going out in arcs"),
    "handbag": icons.Icon(handbag, 2, {11: 80}, "a handbag, still, then swung"),
}
icons.add(PICTURES, {"thermometer": (2, {"weather", "story"}), "pastry": (2, {"food", "party"}), "mirage": (2, {"desert", "sun", "calm"}),
                     "coin": (3, {"money", "party"}), "palm": (1, {"desert", "calm"}), "megaphone": (4, {"party", "hype"}),
                     "handbag": (2, {"fashion"})})


SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit (this song's own are registered in it above) as points."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (the peak only)."""
    return icons.icon(name, k, SIX, size, each=True, **how)


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(points: list[list[int]], gap: float, colors: tuple, rise: float = 0) -> list[list[int]]:
    """Any frame seen double, the way a mirage shimmers: two copies out of register (the ghost rougher)."""
    return icons.double_vision(points, gap, colors, rise=rise, back=motion.hard_fit(points, max(6, int(len(points) * 0.7))))


def shimmer(text: str, room: int, colors=("yellow", "red"), gap: float = 22, height: float = 180) -> list[list[int]]:
    """A word seen double: two whole copies out of register. The ghost only comes where there is room for the word
    to read twice; without it the word swims alone (a thinned ghost loses whole letters)."""
    front = motion.lettering(text, "Futural", "white", height, budget=room // 2, width=285 - gap)
    if not motion.readable(text, "Futural", room // 2):
        return icons.double_vision(motion.lettering(text, "Futural", "white", height, budget=room, width=285), 0, colors)
    return icons.double_vision(front, gap * 0.5, colors, rise=gap * 1.5)


def sun(k: int, colors: tuple, size: float = 230, y: float = 40, **how) -> list[list[int]]:
    """The motif: the mirage sun, step k (0 a sliver, 1 half up, 2 clear, 3 clear with rays)."""
    return P("mirage", k, colors, size, y=y, **how)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP


class Score(motion.Score):
    """The cue list being written (motion.Score), plus Famous's four moves: every picture is ONE frame, whole on its
    moment (`pic`), thinned to the room the wire has since the cue before; beams (`lit`) and risers (`rise`) only
    if they can be sent in time; a drop's downbeat (`hit`) out of a blackout cue, or a frame dark first when there
    is no room for one. Anything left out for want of time is noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[float, float]:
        """(bar, beat) of a phrase's measured onset, plus `beats`."""
        b = self.slots[role].bar
        n = math.floor(b + 1e-9)
        return n, (b - n) * 4 + beats

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        at = bar(n, beat)
        room = max(0, self.room(at) - 5)          # a little slack on every send (a tenth of a second)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:                                       # dark lead inside the frame, keeping a tenth of a second spare
            points = motion.hard_fit(points, self.room(at) - 5)
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (self.room(at) - 5 - len(points)) / motion.WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def after(self, n: float, label: str, specs: list[tuple]) -> show.Cue | None:
        """The bar after a picture bar: its pattern from beat 1 (a list needs time after a frame)."""
        return self.lit(n, label, specs[len(specs) // 4:], 3, beat=1)


# --- the two rotators: a line that comes back never looks the same twice -------------------------------------------

def fever(k: int, said: str | None, room: int, hue: tuple) -> tuple[list, dict, str, tuple, str | None]:
    """The first line, the k-th time round: (points, motion, how, pictures, word shown). The fever climbs; in the
    mirage it is seen double."""
    a, b = hue
    if k == 0:
        return P("thermometer", 0, (b, a), 240), {11: 60}, "a thermometer, cool", ("thermometer",), None
    if k == 1:
        if said:
            pts = P("thermometer", 1, (b, a), 200, x=-150) + word(said, "gold", min(60, room - 26), 160, 190, x=95)
            return pts, {11: 90}, "a thermometer, warmer, and the line's last word beside it (Futural, gold)", ("thermometer",), said
        return P("thermometer", 1, (b, a), 250), {11: 90}, "a thermometer, warmer", ("thermometer",), None
    if k == 2:
        return P("thermometer", 2, ("red", b), 270), {11: 160}, "the thermometer hot, shaking", ("thermometer",), None
    if k == 3:
        return P("dizzy", 0, (a, "red"), 250), {6: 150}, "a dizzy face: the fever", ("dizzy",), None
    if k == 4:
        return P("thermometer", 3, ("red", "yellow"), 260), {11: 120}, "the thermometer boiling over", ("thermometer",), None
    if k == 5:
        burst = motion.rays_round(8, "yellow", 250, 320)
        return P("thermometer", 3, ("white", "red"), 210) + burst, {11: 170}, "the thermometer boiling, sparks flying off it", ("thermometer",), None
    if k == 6:
        return P("dizzy", 1, ("purple", "cyan"), 260), {6: 200}, "the dizzy face spinning: a fever dream", ("dizzy",), None
    if k == 7:
        return (seen_double(P("thermometer", 2, ("purple",), 240), 30, ("purple", "cyan"), 10), {11: 150},
                "the thermometer seen double, out of register", ("thermometer", "double vision"), None)
    if k == 8:
        return (seen_double(P("thermometer", 3, ("blue",), 230), 44, ("blue", "purple"), 14), {11: 190},
                "the thermometer boiling, seen double and swimming in the heat", ("thermometer", "double vision"), None)
    return (seen_double(P("dizzy", 2, ("purple",), 220), 40, ("purple", "blue"), 12), {6: 140},
            "the dizzy face seen double, tipping", ("dizzy", "double vision"), None)


def the_word(k: int, said: str | None, room: int, hue: tuple) -> tuple[list, dict, str, tuple, str | None]:
    """The answer line's last word (the pastry), a different way every time it comes round; a picture where there
    is no page or the word is not one to show."""
    a, b = hue
    fits = lambda budget: bool(said) and motion.readable(said, "Futural", budget)
    extra = (35, 0, 12, 23, 13, 0)[k % 6]                           # what each treatment adds round the word
    if said and not fits(room - extra):                             # no room for this treatment round the word:
        if not fits(room):                                          # not even the word whole: the picture instead
            said = None
        else:                                                       # the word alone, swimming, so no letter is cut
            plain = {"yellow": "champagne", "red": "fire", "cyan": "aqua", "violet": "dusk"}.get(a, "frost")
            return word(said, plain, room, 190), {11: 120}, f"the line's last word alone, swimming ({plain})", (), said
    if not said:
        options = [
            (P("pastry", 1, (a, b), 250), {8: 160}, "a pastry, steaming, turning like a coin", ("pastry",)),
            (P("pastry", 0, (a, b), 160, x=-150) + P("pastry", 1, (b, a), 160, x=150), {11: 70}, "two pastries", ("pastry", "pastry")),
            (seen_double(P("pastry", 0, (a,), 240), 30, (a, b), 12), {11: 120}, "a pastry seen double", ("pastry", "double vision")),
            (P("pastry", 1, (a, b), 190) + motion.rays_round(8, b, 250, 320), {11: 90}, "a pastry, steaming, in a ring of rays", ("pastry",)),
        ]
        pts, m, how, names = options[k % len(options)]
        return pts, m, how, names, None
    if k % 6 == 0:
        return (P("pastry", 1, (a, b), 110, y=175) + word(said, "champagne" if a == "yellow" else "gold", min(80, room - 35), 170, 300, y=-110),
                {11: 60}, "a pastry steaming over the line's last word (Futural)", ("pastry",), said)
    if k % 6 == 1:
        return shimmer(said, min(130, room), (a, "red"), 22, 175), {11: 50}, "the line's last word seen double: a mirage", ("double vision",), said
    if k % 6 == 2:
        rays = motion.rays_round(6, "red", 262, motion.E, 0.85)
        return word(said, "fire", max(40, min(78, room) - len(rays)), 190) + rays, {11: 90}, "the word in fire, rays bursting round it", (), said
    if k % 6 == 3:
        return (P("pastry", 0, (a, b), 120, y=180) + word(said, "gold", min(80, room - 23), 170, 300, y=-90),
                {11: 110}, "the word under a pastry, swaying (Futural, gold)", ("pastry",), said)
    if k % 6 == 4:
        return (P("coin", 1, (b, a), 100, x=-240) + word(said, "lime", min(80, room - 14), 170, 220, x=70), {11: 140},
                "a spinning coin and the word, riding a wave (Futural, lime)", ("coin",), said)
    font = "Script" if motion.readable(said, "Script", min(90, room - 4)) else "Futural"
    return word(said, "sunset", min(90, room - 4), 190, font=font), {11: 70}, f"the word, a colour a letter ({font}, sunset)", (), said


def couplet(s: Score, key: str, i: int, x: int, k_first: int, k_word: int, hue: tuple, name: str, coin_hue: tuple | None = None) -> None:
    """One pass of the couplet: the first line on beat 3 of bar x (`fever`), the answer just after the next bar line:
    a coin on the word for buying, then the pastry and its word (`the_word`)."""
    first, ans = f"{key}{2 * i}", f"{key}{2 * i + 1}"
    pts, m, how, names, text = fever(k_first, s.key(first), s.room(bar(*s.on(first))), hue)
    s.pic(*s.on(first), f"{name}, the first line: {how}", pts, m, role=first, names=names, text=text)
    c = coin_hue or (hue[1], hue[0])
    s.pic(*s.on(ans), f"{name}, the answer: a coin for buying, spinning", P("coin", k_word % 2, c, 200 + 10 * (k_word % 3)), {8: 200},
          role=ans, names=("coin",))
    pts, m, how, names, text = the_word(k_word, s.key(ans), s.room(bar(*s.on(ans, 2.25))) - 5, hue)
    s.pic(*s.on(ans, 2.25), f"{name}, the answer: {how}", pts, m, role=ans, names=names, text=text)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-11: dawn in the desert, cyan and white. The motif rising out of the horizon a step at a time, a palm
    tree in the shimmer, one sheet of light, two; then the chant riff: a loudspeaker throws its rings."""
    m = motion
    cw = ("cyan", "white")
    s.dark(-1.0, "dark")
    s.pic(0, 0, "Intro: THE MIRAGE SUN, a sliver on the horizon, the heat shimmering under it", sun(0, ("white", "cyan"), 250), {11: 110},
          names=("mirage sun",))
    s.lit(1, "Intro: ONE cyan sheet of light, turning", m.beam(CYAN, 0))
    s.pic(2, 0, "Intro: the sun half up", sun(1, ("white", "cyan"), 260), {11: 120}, names=("mirage sun",))
    s.lit(3, "Intro: two beams, an X opening to a cross", m.twin(CYAN, WHITE, 0))
    s.pic(4, 0, "Intro: a palm tree in the haze", P("palm", 0, cw, 240), {11: 90}, names=("palm",))
    s.pic(4, 2, "Intro: its fronds sway the other way", P("palm", 1, cw, 250), {11: 110}, names=("palm",))
    s.after(5, "Intro: a rippling sheet: heat", m.liquid(CYAN, 0) * 2)
    s.pic(6, 0, "Intro: the palm seen double: is it there?", seen_double(P("palm", 0, ("cyan",), 240), 34, ("cyan", "blue"), 8), {11: 150},
          names=("palm", "double vision"))
    s.lit(7, "Intro: a fan thrown side to side", m.fan_scan(CYAN, BLUE, 0))
    s.pic(8, 0, "The chant: a loudspeaker, one ring", P("speaker", 1, cw, 230), {11: 60}, names=("speaker",))
    s.pic(8, 2, "The chant: three rings", P("speaker", 3, ("white", "cyan"), 260), {11: 150}, names=("speaker",))
    s.after(9, "The chant: a rotor blade on the sixteenths", m.sweep(CYAN, WHITE, 0))
    s.lit(10, "The chant: four beams clicking round", busy(m.cross_click(CYAN, WHITE, 0)))
    s.lit(11, "The chant: the star strobes at a third of a beat", m.star_strobe(WHITE, CYAN, 0)[:8], 2)


def _sample(s: Score) -> None:
    """Bars 12-23: the couplet four times round the chant riff, gold and cyan, the fever climbing; then the bass
    goes, the last pass ends short and the record rewinds into the drop."""
    m = motion
    couplet(s, "a", 0, 12, 0, 0, ("cyan", "white"), "The couplet (1)", ("yellow", "white"))
    s.fill(14, "The couplet: one sheet, gold", m.beam(GOLD, 1), 2)
    couplet(s, "a", 1, 14, 1, 1, ("yellow", "white"), "The couplet (2)")
    s.pic(16, 0, "The chant again: a loudspeaker, two rings, gold", P("speaker", 2, ("yellow", "white"), 240), {11: 90}, names=("speaker",))
    s.pic(16, 2, "The chant: three rings", P("speaker", 3, ("white", "yellow"), 270), {11: 170}, names=("speaker",))
    s.after(17, "The chant: strides running sideways, gold", busy(m.ladder(GOLD, WHITE, 0)))
    s.lit(18, "The chant: the lattice chase, gold and cyan", m.lattice(GOLD, CYAN, 0))
    s.lit(19, "The chant: rings rushing out", busy(m.tunnel(CYAN, GOLD, 0), "twist")[:8], 2)
    couplet(s, "a", 2, 20, 2, 2, ("yellow", "red"), "The couplet (3), the bass gone")
    s.fill(22, "Build: the star strobes, red creeping in", m.star_strobe(GOLD, RED, 0)[:6], 2)
    first = "a6"
    pts, mo, how, names, text = fever(3, s.key(first), s.room(bar(*s.on(first))), ("yellow", "red"))
    s.pic(*s.on(first), f"The couplet (4), the first line: {how}", pts, mo, role=first, names=names, text=text)
    s.pic(*s.on("a7"), "The last line, short, and the record rewinds: an arrow thrown backwards, spinning",
          P("arrow", 0, ("white", "red"), 250, mirror=True), {6: 230}, role="a7", names=("rewind arrow",))


def _drop1(s: Score) -> None:
    """Bars 24-39: drop 1, gold and red: the heat. The sun half up and blazing; pastries, the thermometer, the chant
    as a loudspeaker and a dancer; then the couplet twice, the fever boiling."""
    m = motion
    gr = ("yellow", "red")
    s.hit(24, "DROP 1: THE MIRAGE SUN half up in a ring of gold and red rays, turning",
          sun(1, ("yellow", "red"), 190, y=20) + m.radial(16, ("yellow", "red"), 330, 210), {6: 150}, names=("mirage sun",))
    s.lit(25, "Drop 1: the lattice chase, gold and red", m.lattice(GOLD, RED, 0)[:4] + busy(m.gate_rush(GOLD, RED, 0), "twist")[4:])
    s.pic(26, 0, "Drop 1: a pastry, steaming, turning", P("pastry", 1, gr, 250), {8: 170}, names=("pastry",))
    s.pic(26, 2, "Drop 1: two pastries, one each side", P("pastry", 0, gr, 170, x=-160) + P("pastry", 1, ("red", "yellow"), 170, x=160), {11: 120},
          names=("pastry", "pastry"))
    s.after(27, "Drop 1: a fan thrown side to side, gold", busy(m.fan_scan(GOLD, RED, 1)))
    s.lit(28, "Drop 1: the star strobes, gold and white", m.star_strobe(GOLD, WHITE, 1))
    s.lit(29, "Drop 1: curtains of beams scanning, red and gold", busy(m.curtain(RED, GOLD, 0), "flip"))
    s.pic(30, 0, "Drop 1: the thermometer climbing", P("thermometer", 2, ("white", "red"), 260), {11: 90}, names=("thermometer",))
    s.pic(30, 2, "Drop 1: the thermometer boiling over", P("thermometer", 3, ("yellow", "red"), 280), {11: 180}, names=("thermometer",))
    s.after(31, "Drop 1: a scissor opening and closing", busy(m.scissor(RED, GOLD, 0)))
    s.pic(*s.on("chant 0"), "Drop 1, the chant riff: a loudspeaker throws its rings", P("speaker", 2, gr, 250), {11: 120}, role="chant 0",
          names=("speaker",))
    s.pic(*s.on("chant 0", 2), "Drop 1, the chant: all three rings", P("speaker", 3, ("red", "yellow"), 280), {11: 200}, role="chant 0",
          names=("speaker",))
    s.after(33, "Drop 1: pinwheels, gold and red", busy(m.pinwheel(GOLD, RED, 0)))
    for k, what in enumerate(("an arm thrown up", "the other arm")):
        s.pic(*s.on("chant 1", 2 * k), f"Drop 1, the chant: a dancer, {what}", P("dancer", k, (gr, ("red", "yellow"))[k], 260), {11: 60 + 60 * k},
              role="chant 1", names=("dancer",))
    s.after(35, "Drop 1: four stars on the sixteenths", m.star_chase(GOLD, RED, 0))
    s.fill(36, "Drop 1: one sheet of red, pumping", busy(m.beam(RED, 2))[:4], 2)
    couplet(s, "b", 0, 36, 4, 3, ("yellow", "red"), "Drop 1, the couplet (5)")
    s.fill(38, "Drop 1: the star strobes, red", m.star_strobe(RED, GOLD, 0)[:6], 2)
    couplet(s, "b", 1, 38, 5, 4, ("red", "yellow"), "Drop 1, the couplet (6)")


def _build2(s: Score) -> None:
    """Bars 40-47: build 2, violet and cyan: the fever dream. A spiral, rings falling inwards, a dizzy face on the
    chant, a riser; then the couplet twice, the last line stuttering on the coin."""
    m = motion
    vc = ("purple", "cyan")
    s.pic(40, 0, "Build 2: a spiral, spinning", P("spiral", 0, vc, 260), {6: 200}, names=("spiral",))
    s.after(41, "Build 2: rings falling inwards, violet", busy(m.tunnel(VIOLET, CYAN, 1), "twist"))
    s.pic(*s.on("chant 2"), "Build 2, the chant: a dizzy face, spinning", P("dizzy", 1, vc, 250), {6: 170}, role="chant 2", names=("dizzy",))
    s.pic(*s.on("chant 2", 2), "Build 2, the chant: the face tips over", P("dizzy", 2, ("cyan", "purple"), 270), {6: 220, 11: 40},
          role="chant 2", names=("dizzy",))
    s.rise(43, "Riser: violet rings collapsing, on and off, faster", lambda i: spec(m.RING, "arcs", color=(VIOLET, CYAN)[i % 2],
                                                                                size=(0, 60, 120, 180)[i % 4], rotate=200), 3, 0.3, 0.1, beat=1)
    couplet(s, "c", 0, 44, 6, 5, ("purple", "cyan"), "Build 2, the couplet (7)")
    s.fill(46, "Build 2: the star strobes, violet", m.star_strobe(VIOLET, WHITE, 0)[:6], 2)
    first = "c2"
    pts, mo, how, names, text = fever(7, s.key(first), s.room(bar(*s.on(first))), vc)
    s.pic(*s.on(first), f"Build 2, the couplet (8), the first line: {how}", pts, mo, role=first, names=names, text=text)
    coins = P("coin", 0, ("yellow", "white"), 110, x=-210) + P("coin", 1, ("white", "yellow"), 110) + P("coin", 0, ("yellow", "white"), 110, x=210)
    s.pic(*s.on("c3"), "Build 2, the answer stutters on the word for buying: three coins spinning", coins, {8: 230}, role="c3",
          names=("coin", "coin", "coin"))


def _drop2(s: Score) -> None:
    """Bars 48-63: drop 2, red and white: the fever spikes. The sun seen double, the thermometer bursting, a row of
    pastries; then it thins and a megaphone warns that the MC is coming."""
    m = motion
    rw = ("red", "white")
    s.hit(48, "DROP 2: THE MIRAGE SUN clear of the horizon, seen double, red and white, in a ring of twelve beams",
          seen_double(motion.hard_fit(sun(2, ("white",), 170, y=10), 24), 26, ("white", "red"), 8) + m.radial(12, rw, 330, 240), {6: 170}, names=("mirage sun", "double vision"))
    s.lit(49, "Drop 2: the star strobes, then the scissor flat out", m.star_strobe(RED, WHITE, 1)[:4] + busy(m.scissor(RED, WHITE, 1))[4:])
    s.pic(50, 0, "Drop 2: the thermometer boiling over", P("thermometer", 3, rw, 270), {11: 160}, names=("thermometer",))
    s.pic(50, 2, "Drop 2: it bursts: a comic-book burst", P("shock", 1, ("red", "yellow"), 290), {6: 200}, names=("shock",))
    s.after(51, "Drop 2: the lattice chase, red and white", m.lattice(RED, WHITE, 1))
    s.lit(52, "Drop 2: red curtains scanning", busy(m.curtain(RED, WHITE, 1), "flip"))
    s.lit(53, "Drop 2: four stars on the sixteenths", m.star_chase(WHITE, RED, 1))
    row = lambda c: P("pastry", 0, c, 105, x=-220) + P("pastry", 1, c, 105) + P("pastry", 0, c, 105, x=220)
    s.pic(54, 0, "Drop 2: a row of three pastries", row(rw), {11: 90}, names=("pastry", "pastry", "pastry"))
    s.pic(54, 2, "Drop 2: the row seen double, swimming", seen_double(art.fit_point_budget(row(("red",)), 32), 24, ("red", "white"), 10), {11: 180},
          names=("pastry", "double vision"))
    s.after(55, "Drop 2: gates rush past, red", busy(m.gate_rush(RED, WHITE, 1), "twist"))
    s.lit(56, "Drop 2: the star strobes", m.star_strobe(WHITE, RED, 0))
    s.lit(57, "Drop 2: steps and zigzags running", busy(m.ladder(RED, WHITE, 1)))
    s.pic(58, 0, "Drop 2: a coin, spinning", P("coin", 0, ("white", "red"), 250), {8: 200}, names=("coin",))
    s.pic(58, 2, "Drop 2: the coin edge-on", P("coin", 1, ("red", "white"), 270), {8: 230}, names=("coin",))
    s.after(59, "Drop 2: pinwheels, red and white", busy(m.pinwheel(RED, WHITE, 1)))
    s.lit(60, "It thins: the woven lattice, white and red", m.weave(WHITE, RED, 0))
    s.lit(61, "It thins: an iris opening and closing", m.iris(WHITE, GREEN, 0))
    s.pic(62, 0, "It thins: a megaphone", P("megaphone", 0, ("white", "green"), 250), {11: 60}, names=("megaphone",))
    s.after(63, "It thins: one green sheet, turning", m.beam(GREEN, 1) * 2)


def _mc(s: Score) -> None:
    """Bars 64-71: the MC, green and white. A megaphone calling out; a stopwatch for the while he gives them; notes
    and a dancer for the vibes; a question mark and an arrow for whether they come up; a crowd, and a rope that
    pulls them up."""
    m = motion
    gw = ("green", "white")
    s.pic(*s.on("mc0"), "The MC calls out: the megaphone, its sound going out", P("megaphone", 1, gw, 260), {11: 120}, role="mc0",
          names=("megaphone",))
    s.pic(*s.on("mc1"), "The MC, line 2: a stopwatch, a while", P("stopwatch", 0, gw, 240), {11: 60}, role="mc1", names=("stopwatch",))
    s.pic(*s.on("mc1", 2.5), "The MC, line 2: the hand a quarter round", P("stopwatch", 1, ("white", "green"), 250), {11: 90}, role="mc1",
          names=("stopwatch",))
    s.pic(*s.on("mc2"), "The MC, line 3: notes, tipping", P("note", 0, gw, 250), {11: 130}, role="mc2", names=("note",))
    s.pic(*s.on("mc2", 2.5), "The MC, line 3: a dancer getting into it", P("dancer", 0, ("white", "green"), 260), {11: 80}, role="mc2", names=("dancer",))
    s.pic(*s.on("mc3"), "The MC, line 4: a question mark, turning like a coin", P("question", 0, gw, 250), {8: 170}, role="mc3", names=("question",))
    s.pic(*s.on("mc3", 2.5), "The MC, line 4: an arrow pointing up", P("arrow", 0, ("white", "green"), 240, turn=90), {11: 60}, role="mc3",
          names=("arrow up",))
    s.pic(*s.on("mc4"), "The MC, line 5: a crowd of friends, waving", P("people", 1, gw, 260), {11: 60}, role="mc4", names=("people",))
    s.pic(*s.on("mc4", 3.0), "The MC, line 5: a rope comes down to pull them up", P("rescue", 1, ("white", "green"), 260), {11: 50}, role="mc4",
          names=("rescue",))
    s.pic(71, 2, "The MC: up they come", P("rescue", 3, ("green", "white"), 270), {11: 70}, names=("rescue",))


def _mirage(s: Score) -> None:
    """Bars 72-95: the mirage, violet and blue. The couplet at half time, every picture seen double and swimming,
    the sun shimmering on the horizon between the lines; then the climb (gold creeping in), and the chant that
    multiplies the pastries: one, two, three, four, a ring of them; coins on the stutter."""
    m = motion
    vb = ("purple", "blue")
    s.lit(72, "The mirage: a rippling sheet, violet", m.liquid(VIOLET, 1), 3, beat=1)
    s.lit(73, "The mirage: two beams crossing, blue and violet", m.twin(BLUE, VIOLET, 1)[:6], 3)
    for i, role in enumerate(("e0", "e1", "e2", "e3")):
        n, beat = s.on(role)
        if i % 2 == 0:
            pts, mo, how, names, text = fever(8 + i // 2, s.key(role), s.room(bar(n, beat)), vb)
            s.pic(n, beat, f"The mirage, line {i + 1}: {how}", pts, mo, role=role, names=names, text=text)
        else:
            said = s.key(role)
            if said:
                s.pic(n, beat, f"The mirage, line {i + 1}: the line's last word seen double, blue and violet", shimmer(said, min(130, s.room(bar(n, beat))),
                      (("cyan", "purple"), ("blue", "white"))[i // 2], (30, 44)[i // 2], 170), {11: (120, 170)[i // 2]}, role=role, names=("double vision",), text=said)
            else:
                s.pic(n, beat, f"The mirage, line {i + 1}: a pastry seen double, swimming", seen_double(P("pastry", 1, ("cyan",), 240), 36, ("cyan", "purple"), 12),
                      {11: 160}, role=role, names=("pastry", "double vision"))
        s.pic(n, beat + 2.0, f"The mirage, line {i + 1}: the sun {('on the horizon', 'half up', 'clear', 'with its rays')[i]}, the heat shimmering",
              sun(i, ("purple", "cyan") if i % 2 else ("cyan", "purple"), 250), {11: 130 + 20 * i}, role=role, names=("mirage sun",))
        if n + 2 < 80:
            s.lit(n + 2.125, f"The mirage: {('petals opening', 'a slow spiral', 'one sheet turning')[i % 3]}",
                  (m.bloom(VIOLET, BLUE, 1), m.spiral(BLUE, 0), m.beam(VIOLET, 0))[i % 3][:6], 3)
    # the climb, 80-87: build by addition, gold creeping in
    s.after(81, "The climb: two beams, an X opening", m.twin(BLUE, GOLD, 1))
    s.lit(82, "The climb: a fan thrown side to side", m.fan_scan(BLUE, VIOLET, 1))
    s.pic(83, 0, "The climb: a palm tree in the shimmer", P("palm", 0, ("blue", "yellow"), 250), {11: 140}, names=("palm",))
    s.pic(83, 2, "The climb: the palm seen double", seen_double(P("palm", 1, ("yellow",), 250), 34, ("yellow", "blue"), 10), {11: 170},
          names=("palm", "double vision"))
    s.after(84, "The climb: the lattice chase, blue and gold", m.lattice(BLUE, GOLD, 1))
    s.lit(85, "The climb: the woven lattice", m.weave(VIOLET, GOLD, 1))
    s.lit(86, "The climb: curtains scanning", busy(m.curtain(BLUE, GOLD, 1), "flip"))
    s.rise(87, "Riser: gold gates on and off", lambda i: spec(m.OCTAGON, color=(GOLD, BLUE)[i % 2], size=(0, 60, 120, 180)[i % 4],
                                                               rotate=(64 - 6 * i) % 65), 4, 0.3, 0.15)
    # the chant, 88-95: the pastries multiply, a line every two bars
    gold = ("yellow", "blue")
    many = [
        (P("pastry", 1, gold, 240), "one pastry"),
        (P("pastry", 0, gold, 150, x=-160) + P("pastry", 1, gold, 150, x=160), "two"),
        (P("pastry", 0, gold, 110, x=-220) + P("pastry", 1, gold, 110) + P("pastry", 0, gold, 110, x=220), "three"),
        (sum((P("pastry", i % 2, gold, 100, x=x, y=y) for i, (x, y) in enumerate(((-150, 110), (150, 110), (-150, -110), (150, -110)))), []), "four"),
    ]
    for i in range(4):
        role = f"tp{i}"
        n, beat = s.on(role)
        pts, what = many[i]
        s.pic(n, beat, f"The chant, line {i + 1}: {what}, steaming", pts, {11: (60, 80, 90, 70)[i]}, role=role, names=("pastry",) * (i + 1))
        said = s.key(role)
        if i == 1 and said:
            s.pic(n + 1, 0, "The chant: the line's word between them (Futural, gold)", P("pastry", 1, gold, 100, x=-240, y=140) + P("pastry", 1, gold, 100, x=240, y=140)
                  + word(said, "gold", 70, 170, 300, y=-110), {11: 90}, role=role, names=("pastry", "pastry"), text=said)
        elif i == 3:
            ring = sum((P("pastry", 1, ("yellow",), 70, x=230 * math.cos(math.radians(a)), y=230 * math.sin(math.radians(a))) for a in range(90, 450, 60)), [])
            s.pic(n + 1, 0, "The chant: a ring of six pastries, turning", art.fit_point_budget(ring, min(150, s.room(bar(n + 1)))), {6: 190},
                  role=role, names=("pastry",) * 6)
        else:
            s.lit(n + 1, f"The chant: {('the star strobes, gold', 'rings rushing out', 'pinwheels, gold')[i % 3]}",
                  (m.star_strobe(GOLD, BLUE, 1), busy(m.tunnel(GOLD, BLUE, 1), "twist"), busy(m.pinwheel(GOLD, VIOLET, 1)))[i % 3], 4)
    coins = P("coin", 1, ("yellow", "white"), 120, x=-200) + P("coin", 0, ("white", "yellow"), 120) + P("coin", 1, ("yellow", "white"), 120, x=200)
    s.pic(*s.on("buy0"), "The stutter on the word for buying: three coins spinning", coins, {8: 230}, role="buy0", names=("coin", "coin", "coin"))


def _breakdown(s: Score) -> None:
    """Bars 96-103: the breakdown, white and violet: the MC again. The megaphone; the stopwatch (in the meantime);
    a rocket on the launch pad (just getting started); a riser; coins on the stutter, then the drop."""
    m = motion
    wv = ("white", "purple")
    s.pic(*s.on("mc5"), "Breakdown, the MC calls out: the megaphone", P("megaphone", 1, wv, 270), {11: 140}, role="mc5", names=("megaphone",))
    s.lit(97, "Breakdown: one white sheet, turning slowly", m.beam(WHITE, 0))
    s.pic(*s.on("mc6"), "Breakdown, the MC, line 2: a stopwatch, ticking", P("stopwatch", 2, wv, 250), {11: 60}, role="mc6", names=("stopwatch",))
    s.pic(*s.on("mc6", 2), "Breakdown: the hand a quarter further", P("stopwatch", 3, ("purple", "white"), 260), {11: 90}, role="mc6", names=("stopwatch",))
    s.after(99, "Breakdown: petals opening and closing", m.bloom(VIOLET, WHITE, 1))
    s.pic(*s.on("mc7"), "Breakdown, the MC, line 3: a rocket on the launch pad", P("rocket", 0, wv, 240), {11: 40}, role="mc7", names=("rocket",))
    s.pic(*s.on("mc7", 2), "Breakdown: the rocket fires, tumbling", P("rocket", 1, ("purple", "white"), 260), {7: 160, 8: 230}, role="mc7",
          names=("rocket",))
    s.rise(101, "Riser: violet stars, faster", lambda i: spec(m.STAR12, color=(VIOLET, WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230),
           3, 0.3, 0.15, beat=1)
    s.rise(102, "Riser: faster, white: the stutter", lambda i: spec(m.STAR8, color=(WHITE, VIOLET)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230), 6, 0.2, 0.1)
    # the stutter into the drop (bar 103, beat 3) is left to the dark: the blackout before the drop starts as it does


def _drop3(s: Score) -> None:
    """Bars 104-123: drop 3, green, gold and red: the pastry shop. The sun clear of the horizon in thirty rays; the
    pastries, the coin, the thermometer coming down (green: the cure works), a dancer; then four bars of risers and
    the stutter into the peak."""
    m = motion
    gy, rg = ("green", "yellow"), ("red", "green")
    s.hit(104, "DROP 3: THE MIRAGE SUN clear of the horizon, with its rays, in thirty beams of green, gold and red",
          sun(3, ("yellow", "green"), 170, y=10) + m.radial(30, ("green", "yellow", "red"), 335, 250), {6: 190}, names=("mirage sun",))
    s.lit(105, "Drop 3: the lattice chase, then gates rush past, green and red", m.lattice(GREEN, GOLD, 0)[:4] + busy(m.gate_rush(GREEN, RED, 0), "twist")[4:])
    s.pic(106, 0, "Drop 3: a pastry, steaming, turning", P("pastry", 1, gy, 250), {8: 180}, names=("pastry",))
    s.pic(106, 2, "Drop 3: three pastries in a row, swaying", P("pastry", 0, rg, 105, x=-220) + P("pastry", 0, gy, 105) + P("pastry", 0, rg, 105, x=220),
          {11: 140}, names=("pastry", "pastry", "pastry"))
    s.after(107, "Drop 3: a fan thrown side to side", busy(m.fan_scan(GREEN, GOLD, 0)))
    s.lit(108, "Drop 3: the star strobes, gold and green", m.star_strobe(GOLD, GREEN, 1))
    s.lit(109, "Drop 3: red and gold curtains", busy(m.curtain(RED, GOLD, 1), "flip"))
    s.pic(110, 0, "Drop 3: a coin, spinning", P("coin", 0, ("yellow", "green"), 250), {8: 200}, names=("coin",))
    s.pic(110, 2, "Drop 3: the coin edge-on", P("coin", 1, ("green", "yellow"), 270), {8: 240}, names=("coin",))
    s.after(111, "Drop 3: pinwheels, green and gold", busy(m.pinwheel(GREEN, GOLD, 0)))
    s.halves(112, "Drop 3: rings rushing out / four stars on the sixteenths", m.tunnel(GREEN, GOLD, 1), m.star_chase(RED, GOLD, 0))
    s.lit(113, "Drop 3: the woven lattice", busy(m.weave(GREEN, RED, 0)))
    s.pic(114, 0, "Drop 3: the thermometer coming down, green: the cure works", P("thermometer", 1, ("green", "yellow"), 260), {11: 80},
          names=("thermometer",))
    s.pic(114, 2, "Drop 3: a heart, beating, in a ring of green rays", P("heart", 1, ("red", "yellow"), 230) + motion.rays_round(10, "green", 250, 330),
          {11: 60}, names=("heart",))
    s.after(115, "Drop 3: a scissor, green and gold", busy(m.scissor(GREEN, GOLD, 1)))
    s.lit(116, "Drop 3: the star strobes, red", m.star_strobe(RED, GOLD, 0))
    s.lit(117, "Drop 3: steps and zigzags running", busy(m.ladder(GREEN, GOLD, 1)))
    for k in range(2):
        s.pic(118, 2 * k, f"Drop 3: a dancer, {('an arm up', 'the jump')[k]}", P("dancer", (0, 3)[k], (gy, rg)[k], 260), {11: (60, 150)[k]},
              names=("dancer",))
    s.after(119, "Drop 3: four beams clicking round", busy(m.cross_click(GREEN, RED, 1)))
    s.rise(120, "Riser: gates on and off, green and gold", lambda i: spec(m.OCTAGON, color=(GREEN, GOLD)[i % 2], size=(0, 60, 120, 180)[i % 4],
                                                                         rotate=(64 - 6 * i) % 65), 4, 0.3, 0.2)
    s.rise(121, "Riser: a red star, faster", lambda i: spec(m.STAR12, color=(RED, GOLD)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230), 4, 0.2, 0.15)
    s.rise(122, "Riser: faster still, every colour held back, into the stutter", lambda i: spec(m.STAR8, color=(GOLD, RED, GREEN)[i % 3],
                                                                            rotate=(64 - 7 * i) % 65, zoom=230), 6, 0.15, 0.1)


def _peak(s: Score) -> None:
    """Bars 124-139: THE LAST DROP and the whole rainbow at last: the sun blazing in every colour, a pastry, the
    thermometer whole and green, sparkles, the crowd, a dancer; risers into the three beats without bass."""
    m, r = motion, motion.rainbow
    s.hit(124, "THE LAST DROP: THE MIRAGE SUN blazing in every colour, in thirty beams of the whole rainbow",
          R("mirage", 3, 160, y=10) + m.radial(30, SIX, 335, 240), {6: 210}, names=("mirage sun",))
    s.lit(125, "The peak: starbursts and rings, then rainbow curtains", m.burst(RAINBOW, 0)[:4] + busy(r(m.curtain, 0), "flip")[4:])
    s.pic(126, 0, "The peak: a pastry in every colour, steaming", R("pastry", 1, 260), {8: 190}, names=("pastry",))
    s.pic(126, 2, "The peak: the thermometer, every colour, boiling over", R("thermometer", 3, 280), {11: 170}, names=("thermometer",))
    s.after(127, "The peak: strides running in every colour", busy(r(m.ladder, 0), "twist"))
    s.lit(128, "The peak: the rainbow lattice", r(m.lattice, 1))
    s.lit(129, "The peak: rainbow rings rushing out", busy(r(m.tunnel, 0), "twist"))
    s.pic(130, 0, "The peak: sparkles in every colour, spinning", R("sparkles", 0, 280), {6: 200}, names=("sparkles",))
    s.pic(130, 2, "The peak: a crowd of friends in every colour", R("people", 2, 280), {11: 90}, names=("people",))
    s.after(131, "The peak: pinwheels in every colour", busy(r(m.pinwheel, 0)))
    s.lit(132, "The peak: colour cuts", m.burst(RAINBOW, 2))
    s.lit(133, "The peak: rainbow gates rush past", busy(r(m.gate_rush, 0), "twist"))
    for k in range(2):
        s.pic(134, 2 * k, f"The peak: a dancer in every colour, {('both arms up', 'the jump')[k]}", R("dancer", (1, 3)[k], 270), {11: (90, 170)[k]},
              names=("dancer",))
    s.after(135, "The peak: the woven lattice, rainbow", r(m.weave, 1))
    s.lit(136, "The peak: double fans of every colour", busy(r(m.fan_scan, 1)))
    s.pic(137, 0, "The peak: the sun again, every colour, the heat shimmering", R("mirage", 2, 260), {11: 200}, names=("mirage sun",))
    s.rise(138, "Riser: the rainbow star strobes, faster", lambda i: spec(m.STAR12, color=OWN, flow=230, rotate=(64 - 7 * i) % 65, zoom=230),
           4, 0.3, 0.1)
    # the stutter and the three beats without bass (bar 139) are the blackout before the drop comes back


def _girl(s: Score) -> None:
    """Bars 140-155: the drop carries on, steadier, and the second sample tells of a girl: a figure, her handbag, a
    dancer, strangers who multiply; in sunset colours, winding down. Her name and the jibe stay off the wall:
    pictures only."""
    m = motion
    s.hit(140, "THE DROP CARRIES ON: fans from both corners, red, gold and violet, tumbling",
          art.combine(m.corner_fans(2, ("red", "yellow")), m.corner_fans(2, ("purple", "yellow"), 0.5, bottom=False)), {7: 190})
    s.lit(140, "The girl: the lattice chase, red and gold", m.lattice(RED, GOLD, 0)[:6], 2, beat=3)
    looks = [
        (lambda c: P("person", 1, c, 250), {11: 60}, "a figure, waving", ("person",)),
        (lambda c: P("handbag", 1, c, 160, x=-150) + P("person", 0, c, 200, x=130), {11: 80}, "the figure and her handbag", ("handbag", "person")),
        (lambda c: P("dancer", 1, c, 260), {11: 90}, "a dancer, strutting", ("dancer",)),
        (lambda c: P("stranger", 2, c, 260), {11: 60}, "three strangers", ("strangers",)),
        (lambda c: P("person", 2, c, 260), {11: 120}, "the figure, both arms up", ("person",)),
        (lambda c: P("handbag", 0, c, 200) + motion.rays_round(6, c[0], 240, 310), {11: 70}, "the handbag, in a ring of rays", ("handbag",)),
        (lambda c: P("dancer", 3, c, 250) + motion.rays_round(8, c[1], 260, 330), {11: 70}, "the dancer jumps, in a ring of rays", ("dancer",)),
        (lambda c: seen_double(P("person", 1, (c[0],), 240), 40, c, 12), {11: 190}, "the figure seen double: a mirage after all", ("person", "double vision")),
    ]
    hues = (("purple", "yellow"), ("yellow", "red"), ("red", "purple"), ("yellow", "purple"))
    fills = (m.lattice(RED, GOLD, 1), busy(m.curtain(VIOLET, GOLD, 0), "flip"), busy(m.pinwheel(RED, VIOLET, 1)), m.weave(GOLD, VIOLET, 1),
             busy(m.gate_rush(RED, GOLD, 1), "twist"), m.star_strobe(GOLD, VIOLET, 1), busy(m.fan_scan(RED, VIOLET, 1)), m.bloom(RED, GOLD, 1))
    for i in range(8):
        role = f"g{i}"
        n, beat = s.on(role)
        draw, mo, what, names = looks[i]
        s.pic(n, beat, f"The girl, line {i + 1}: {what}", draw(hues[i % 4]), mo, role=role, names=names)
        if i < 7:                                   # beams between the lines, two and a half beats after each
            gap = (s.slots[f"g{i + 1}"].bar - s.slots[role].bar) * 4          # beats to the next line
            steps = [(2.7 + 2.5 * j, 2.5 if 2.7 + 2.5 * (j + 1) < gap - 1.5 else round(gap - 2.7 - 2.5 * j, 1)) for j in range(int((gap - 4.2) // 2.5) + 1)]
            for j, (later, beats) in enumerate(steps):
                later += beat
                pattern = fills[(i + 3 * j) % len(fills)]
                s.lit(n + later // 4, f"The girl: {('the lattice chase', 'curtains scanning', 'pinwheels', 'the woven lattice', 'gates rushing', 'the star strobes', 'fans scanning', 'petals')[(i + 3 * j) % 8]}",
                      pattern[:len(pattern) // 2] if j == 0 else pattern, beats, beat=round(later % 4, 1))


def _fade(s: Score) -> None:
    """Bars 156-164: the fade. Coins on the last stutter; the sun setting, answering the start; then the thanks:
    MPH, SKRILLEX, and the title seen double, shimmering, as the sun goes down."""
    m = motion
    s.pic(*s.on("buy1"), "The last stutter: a coin, spinning", P("coin", 0, ("yellow", "red"), 240), {8: 220}, role="buy1", names=("coin",))
    s.pic(*s.on("last"), "The last word: the sun setting, half down, red", sun(1, ("red", "yellow"), 260), {11: 120}, role="last", names=("mirage sun",))
    s.pic(158, 3, f"Credit: '{CREDITS[0]}', a colour a letter, riding a wave (Roman Duplex, sunset)",
          motion.lettering(CREDITS[0], "Roman Duplex", "sunset", 230, budget=90), {11: 120, 5: 110}, text=CREDITS[0], names=(), least=0.5)
    s.pic(160, 3, f"Credit: '{CREDITS[1]}', rippling (Futural, dusk)", motion.lettering(CREDITS[1], "Futural", "dusk", 170, budget=110, width=330),
          {11: 150, 5: 110}, text=CREDITS[1], names=(), least=0.5)
    title = shimmer(WORD, 96, ("yellow", "red"), 18, 150)
    s.pic(162, 3, f"The title: '{WORD}' seen double, shimmering over the sun as it sets (Futural, gold and red)",
          art.shift(title, dy=-70) + motion.hard_fit(sun(0, ("red",), 130, y=220), 14), {11: 90}, text=WORD, names=("mirage sun",), least=0.5)
    s.dark(bar(164, 3), "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
    short-lived frame is caught mid-pulse, as a dot. If that leaves it still, it gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


SCORE = (_intro, _sample, _drop1, _build2, _drop2, _mc, _mirage, _breakdown, _drop3, _peak, _girl, _fade)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda c: c.at)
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


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(icons.sheet(arg or "previews/mirage-icons.png", names=list(PICTURES)))
        raise SystemExit
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--pictures" in sys.argv:
        print(picture_report(pasted))
    elif "--slots" in sys.argv:
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
