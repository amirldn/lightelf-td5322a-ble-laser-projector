"""Talk To Me, Champion with Four Tet, Skrillex and Naisha: two tin cans, one string, and somebody not picking up.

    .venv/bin/python -m shows.tracks.talk_to_me             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.talk_to_me --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.talk_to_me --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.talk_to_me --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/talk-to-me.mp3, 232.985 s decoded; the row says 233.012)
  Tempo    Combs over the kick, the clap band and the hats each peak at 127.00 BPM, and nothing drifts: the pickup kick in bars 11, 43, 59, 81 and
           105 is at the same place in its bar to a tenth of a millisecond.
  Bar one  0.470 s, so bar n starts at 0.470 + 1.88976 n. That pickup kick is on beat 3, out of silence, and the bass and hats come in on the
           next line. The bass also stops dead on a bar line: 28, 68, 96 and 120.
  Drums    A kick on every beat. Over it a two-bar bass stutter, read with the sub alone: beats .5, 2.5, 3.75 in even bars, .5, 1.5, 2.5, 3.75 in
           odd ones. That is GROOVE, and the lists here change on those hits.
  Holes    Before 12, 44, 60, 80 and 106 the music stops for about a beat, then the voice says the title alone on beat 2, then one kick, then
           everything. The show does the same: dark, the title, the drop. Bars 80-81 have only bass and voice: the drums are back on 82.
  Voice    The lyric file's times run 0.2-0.6 s early here. The whole title is said on beat 2.0 of bars 11, 43, 59,
           79 and 105, alone, and again over the riff in 27, 95, 113 and 117; its last two words are also a sample on beat 2.6 of every odd bar with the
           riff, and in 19, 115 and 119 (where the page has the whole title) and in 51 and 67 that sample is all that could be told apart. The call:
           beat 2.6-3 of every fourth bar from 27, 59 and 95; its question about beat 1.7 two bars later; the Hindi verse a line every two bars on
           the bar line (a bar less from 48 and 84).
           Read off spectrograms with the loop taken away. Not certain: single words inside the Hindi lines (a quarter to half a beat).

  bars      what is heard                        what is seen
  0-11      the riff, soft; hats from 4          A string. A nail through a can, a spool, a second can, the knot. RISER
  12-27     DROP 1                               The line works. Red calls, cyan answers; sine, square and saw on the string
  28-43     no drums; the call and the question  HAZE ONLY to 35: a red beam calls, cyan beams look elsewhere. Then the window at night, one can alone. RISER
  44-59     DROP 2, the Hindi verse              CYAN: a lit street, a maze and its thread, thoughts, footsteps, palms, the moon on a string; a word is cut
                                                 off in bar 57, and so is the string
  60-67     DROP 3, call and question            RED: ringing; a map, a lens, a door left open; the ends knotted
  68-79     the long build                       lightning (built-in); HAZE: a web across the room, a thread more each time. RISER
  80-95     DROP 4, the verse again              WHITE: a lantern made from a can, a boat, a head full of string, marigold, the moon for a swing; the ends tied for good
  96-105    no drums, then only bass             HAZE: two beams find each other. She gives her name, and the cans shake hands
  106-113   DROP 5                               PEAK, THE ONLY RAINBOW: everybody is on the line
  114-121   the riff runs out                    the credits, one can each; a string that makes a heart; dark

THE LEADS are two tin cans: the red one calls, the cyan one is out. THE MOTIF is the string between them: slack, tight, singing, tangled, cut, knotted,
tied, a web, a heart. Its beams are the wave shapes of an oscilloscope.
A LINE THAT KEEPS COMING BACK: `the_title(k)` prints the title a new way every time; `to_me(k)` does its echo.
COLOUR: red is the caller, cyan the other one, white the string. Three at most, but for PEAK to CALM.
TYPE: Futural, upright. Its frames only ever bend: a word that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets three plain English words through by digest. The Hindi lines get pictures only.
LISTS go out alone, without the mode switch, as in shows/nye_countdown.py: filmed, a list sent alone starts within a tenth of its moment.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "Talk To Me"
ARTIST = "Champion, Four Tet, Skrillex, Naisha"
AUDIO = "music/talk-to-me.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "talk-to-me-lyrics.txt"
DURATION = 232.985

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.470
END = 121.8                                   # the last hats stop here
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
SAID = 1.85                                   # the title is said on beat 2: its frame is whole a breath before
HUSH = 0.42                                   # at least this long in the dark before the title that opens a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "making it"), (12, "drop 1: the line works"), (28, "the call: haze"), (36, "night window"), (44, "drop 2: verse"), (60, "drop 3: where"),
            (68, "the web: build"), (80, "drop 4: verse"), (96, "two beams: haze"), (103, "her name"), (106, "drop 5: RAINBOW"), (114, "credits"))
DROPS = (12, 44, 60, 80, 106)
PEAK, CALM = 106, 114                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("talk-to-me")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(69, 2.0): ("prog:animation_a:15", 5), (110, 0.0): ("prog:animation_b:2", 5)}      # (bar, beat): (lightning / a dancer, how many beats)
TALK, ECHO = "TALK TO ME", "TO ME"
CREDITS = ("CHAMPION", "FOUR TET", "SKRILLEX", "NAISHA")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
LINE_UP, COOL, HOT, PALE = ("red", "cyan", "white"), ("cyan", "white", "red"), ("red", "white", "cyan"), ("white", "red", "cyan")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  night window' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((11, 2.0), (13, 2.6), (15, 2.6), (17, 2.6), (19, 2.0), (21, 2.6), (23, 2.6), (25, 2.6), (27, 2.0),
          (27, 2.6), (29, 1.7), (31, 2.6), (33, 1.7), (35, 2.8), (37, 1.7), (39, 2.8), (41, 1.7), (43, 2.0),
          (44, 0.0), (46, 0.0), (48, 0.0), (49, 3.05), (50, 3.05), (52, 0.0), (54, 0.0), (56, 0.0), (57, 3.05),
          (59, 3.0), (61, 1.7), (63, 2.8), (65, 1.7), (67, 2.8), (69, 1.7), (71, 2.8), (73, 1.7), (79, 2.0),
          (80, 0.0), (82, 0.0), (84, 0.0), (85, 3.05), (86, 3.05), (88, 0.0), (90, 0.0), (92, 0.0), (93, 3.05),
          (95, 2.8), (97, 1.7), (99, 2.8), (101, 1.7), (103, 2.5),
          (107, 2.6), (109, 2.6), (111, 2.6), (113, 2.0), (115, 2.0), (117, 2.0), (119, 2.0))
SAYS = (11, 19, 27, 43, 51, 59, 67, 79, 95, 105, 113, 115, 117, 119)      # the bars the title is printed in, on beat 2: said whole, or its echo

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {27: (1, "7edb360f06ac"), 28: (0, "b48111c10c65"), 29: (-1, "176473d73133")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the caller, 1 the other one, 2 the string --------------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _sine(a: float, b: float, y: float, high: float, waves: float, n: int) -> list:
    return [[a + (b - a) * i / n, y + high * math.sin(2 * math.pi * waves * i / n)] for i in range(n + 1)]


def _moon(x: float, y: float, r: float, turn: float = 0) -> list:
    """A crescent."""
    pts = _arc(0, 0, r, r, 60, 300, 9) + _arc(r * 0.42, 0, r * 0.88, r * 0.88, 282, 78, 6)[1:-1]
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    out = [[x + px * c - py * s, y + px * s + py * c] for px, py in pts]
    return out + [out[0]]


def _can(x: float, y: float, s: float, side: int, role: int, turn: float = 0, face: int = 2, mood: str = "glad", n: int = 8) -> list:
    """A can on its side, its string end towards `side`, its open end away from it: eighty long, sixty high at s = 1."""
    out = [(role, _arc(-34, 0, 10, 29, 0, 360, n)), (role, [[-34, 29], [32, 29], [40, 18], [40, -18], [32, -29], [-34, -29]])]
    if mood:
        out += [(face, [[0, 13], [0, 2]]), (face, [[19, 13], [19, 2]]), (face, {"glad": [[-2, -9], [9, -16], [21, -9]], "sad": [[-1, -16], [9, -9], [20, -16]], "oh": [[4, -14], [15, -14]]}[mood])]
    out = [(r, [[p[0] * side, p[1]] for p in st]) for r, st in out]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


ARMS = {"down": ((-30, 4), (-46, -12), (-42, -28)), "up": ((-30, 6), (-52, 22), (-48, 52)), "out": ((-30, 4), (-52, 6), (-74, 12)), "hip": ((-30, 6), (-54, -6), (-31, -20))}
LEGS = {"stand": ((-13, -40), (-15, -72), (-30, -72)), "step": ((-13, -40), (-32, -56), (-46, -48)), "bent": ((-13, -40), (-36, -52), (-26, -74), (-40, -74)), "sit": ((-13, -38), (-20, -50), (-22, -72))}


def _tin(x: float, y: float, s: float, role: int, left: str = "down", right: str = "down", legs: tuple | None = ("stand", "stand"), turn: float = 0, face: int = 2, mood: str = "glad", plain_: bool = False) -> list:
    """A can on its feet, with a face and arms: a hundred and twenty high at s = 1. `plain_` saves points when there are two."""
    out = [(role, _arc(0, 40, 30, 9, 0, 360, 6 if plain_ else 8)), (role, [[-30, 40], [-30, -38], [30, -38], [30, 40]] if plain_ else [[-30, 40], [-30, -34], [-14, -42], [14, -42], [30, -34], [30, 40]]), (face, [[-11, 16], [-11, 4]]), (face, [[11, 16], [11, 4]]),
           (face, {"glad": [[-11, -10], [0, -18], [11, -10]], "sad": [[-10, -18], [0, -11], [10, -18]], "oh": _arc(0, -13, 6, 7, 0, 360, 5)}[mood])]
    for side, arm, leg in ((1, left, legs and legs[0]), (-1, right, legs and legs[1])):
        out += [(role, [[side * a, b] for a, b in ARMS[arm]])] if arm else []
        out += [(role, [[side * a, b] for a, b in LEGS[leg]])] if leg else []
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _hand(x: float, y: float, s: float, side: int = 1, turn: float = 0) -> list:
    """An open palm, all its fingers up."""
    return icons.arrange([(0, icons.ICONS["hand"].draw(0)[0][1])], scale=s, turn=turn, dx=x, dy=y, sx=side)


def _string(k: int, a: float, b: float, y: float = 0, high: float = 30) -> list:
    """The string between two cans: 0 slack, 1 tight, 2 a sine, 3 a square wave, 4 a saw, 5 in a tangle."""
    w = b - a
    if k == 0:
        return _arc((a + b) / 2, y, w / 2, high * 1.5, 180, 360, 8)
    if k == 1:
        return [[a, y], [b, y]]
    if k == 2:
        return _sine(a, b, y, high, 2, 16)
    if k == 3:
        xs = [a + w * i / 6 for i in range(7)]
        out = [[a, y]]
        for i, (p, q) in enumerate(zip(xs, xs[1:])):
            h = y + (high if i % 2 == 0 else -high)
            out += [[p, h], [q, h]]
        return out + [[b, y]]
    if k == 4:
        return [[a, y]] + [[a + w * (i + j) / 4, y + (high if j else -high)] for i in range(4) for j in (0, 1)] + [[b, y]]
    loops = [[a + w * (0.1 + 0.8 * i / 21) - 0.2 * w * math.sin(2 * math.pi * i / 7), y - high * (1 + 0.5 * (7 < i <= 14)) * math.cos(2 * math.pi * i / 7)] for i in range(22)]
    return [[a, y], *loops, [b, y]]


def _telephone(k: int = 0) -> list:
    """Two cans and their string: slack, tight, a sine on it, a square wave, a saw, a tangle."""
    k %= 6
    mood = ("sad", "oh", "glad", "glad", "glad", "sad")[k]
    out = _can(-72, 0, 0.72, 1, 0, 0, 2, mood, 6) + _can(72, 0, 0.72, -1, 1, 0, 2, mood, 6) + [(2, _string(k, -43, 43, 0, 52))]
    return out + ([(0, _arc(-98, 0, 12, 34, 130, 230, 2)), (1, _arc(98, 0, 12, 34, 50, -50, 2))] if 2 <= k <= 4 else [])


def _alone(k: int = 0) -> list:
    """The red can by itself, its string going nowhere: 0 sitting, 1 looking up at a star."""
    k %= 2
    out = _tin(-30, 4, 0.98, 0, "down", "down", ("sit", "sit"), (0, 8)[k], 2, "sad")
    return out + [(2, [[2, -40], [30, -62], [52, -56], [48, -74], [70, -80], [98, -70]] if k else [[2, -40], [24, -72], [48, -78], [58, -62], [44, -58], [46, -82], [98, -84]])] + \
        ([(1, _ray(66, 66, d, -16, 16)) for d in (0, 60, 120)] if k else [(1, [[-90, -84], [-20, -84]])])


def _walker(k: int = 0) -> list:
    """The red can on its way, paying the string out behind it: two strides."""
    k %= 2
    out = _tin((-4, 22)[k], (6, 12)[k], 1.0, 0, ("up", "out")[k], ("down", "hip")[k], (("step", "stand"), ("bent", "step"))[k], (-8, 8)[k])
    return out + [(2, _sine(-100, (-34, -10)[k], -30, 14, 1.5, 8)), (1, [[-100, -84], [100, -84]])]


def _listener(k: int = 0) -> list:
    """An ear, and the cyan can held to it; the sound a step nearer the second time."""
    k %= 2
    ear = [(0, [[4, -84], [-4, -50], [14, -24], [2, 10], [8, 52], [36, 82], [72, 74], [90, 40], [82, 4], [60, -28], [52, -64], [30, -88], [4, -84]]), (0, [[26, 6], [30, 40], [52, 52], [68, 32], [54, 6], [38, -8], [44, -34], [28, -46]])]
    return ear + _can(-62, 2, 0.74, -1, 1, 0, 2, "") + [(2, [[-92, 2], [-104, 2]])] + [(2, _arc(-34, 2, r, r * 1.5, -44, 44, 3)) for r in ((14, 26) if k else (14,))]


def _speaker(k: int = 0) -> list:
    """A mouth, wide open, talking into the red can."""
    k %= 2
    h = (0.75, 1.15)[k]
    lips = [[-14, 4], [8, 30 * h], [28, 44 * h], [42, 36 * h], [56, 44 * h], [76, 30 * h], [98, 4], [76, -36 * h], [42, -54 * h], [8, -36 * h], [-14, 4]]
    mouth = [[0, 4], [28, 24 * h], [56, 24 * h], [84, 4], [62, -26 * h], [42, -34 * h], [22, -26 * h], [0, 4]]
    return [(1, lips), (1, mouth), (2, [[18, 9 * h], [66, 9 * h]])] + _can(-66, 2, 0.74, -1, 0, 0, 2, "") + [(2, _arc(-40, 4, r, r * 1.4, -40, 40, 3)) for r in ((10, 18) if k else (12,))]


def _scope(k: int = 0) -> list:
    """An oscilloscope with the call on its screen: a sine, a square wave, spikes."""
    k %= 3
    wave = (_sine(-86, 42, 10, 40, 2, 16), _string(3, -86, 42, 10, 36), [[-86, 10], [-58, 10], [-48, 46], [-36, -40], [-24, 10], [-6, 10], [4, 58], [16, -34], [26, 10], [42, 10]])[k]
    return [(2, _rect(100, 72)), (2, _rect(70, 60, -22, 0)), (0, wave), *[(1, _arc(76, y, 13, 13, 0, 360, 7)) for y in (38, 0)], (1, _ray(76, 38, (120, 40, 200)[k], 0, 13)), (1, _ray(76, 0, (60, 150, 300)[k], 0, 13)),
            (2, [[62, -40], [90, -40]]), (2, [[-70, -72], [-78, -88]]), (2, [[70, -72], [78, -88]])]


def _nail(k: int = 0) -> list:
    """A can bottom up, a nail and a hammer: 0 lifted, 1 through."""
    k %= 2
    y = (30, 12)[k]
    out = [(0, _arc(-22, 4, 50, 15, 0, 360, 11)), (0, [[-72, 4], [-72, -76], [-46, -88], [2, -88], [28, -76], [28, 4]]), (2, [[-22, y - 26], [-22, y + 22]]), (2, [[-31, y + 22], [-13, y + 22]])]
    hammer = [(1, [[-24, -14], [-24, 14], [18, 14], [34, 2], [18, -14], [-24, -14]]), (1, [[-6, -14], [-2, -98]]), (1, [[8, -14], [10, -98]])]
    return out + _all(hammer, scale=0.8, turn=(38, 90)[k], dx=(20, -20)[k], dy=(72, 58)[k]) + ([(2, _ray(-22, 26, d, 26, 42)) for d in (20, 160, 200)] if k else [])


def _reel(k: int = 0) -> list:
    """A spool of string: 0 full, 1 nearly run out."""
    k %= 2
    w = (52, 26)[k]
    out = [(1, _arc(-10, 66, 58, 15, 0, 360, 11)), (1, [[-68, 66], [-68, 54], [48, 54], [48, 66]]), (1, [[-68, -54], [-68, -70], [-40, -80], [20, -80], [48, -70], [48, -54], [-68, -54]])]
    out += [(2, [[-10 - w, 54], [-10 - w, -54]]), (2, [[-10 + w, -54], [-10 + w, 54]])] + [(2, [[-10 - w, y - 8], [-10 + w, y + 8]]) for y in (36, 12, -12, -36)]
    return out + [(2, [[-10 + w, -40], [62, -20], [76, 20], [98, 6]] if not k else [[-10 + w, -40], [40, -20], [62, 30], [76, -10], [62, -20], [70, 10], [98, 40]])]


def _knotting(k: int = 0) -> list:
    """The string's two ends: 0 crossed, 1 tied in a bow."""
    if k % 2 == 0:
        return [(0, [[-104, 52], [4, 52], [34, 40], [50, 0], [34, -40], [4, -52], [-104, -52]]), (1, [[104, 38], [44, 38]]), (1, [[24, 38], [-4, 38], [-34, 28], [-50, 0], [-34, -28], [-4, -38], [24, -38]]), (1, [[44, -38], [104, -38]])]
    return [(0, [[-10, 4], [-40, 44], [-76, 48], [-88, 16], [-66, -12], [-10, -4]]), (1, [[10, 4], [40, 44], [76, 48], [88, 16], [66, -12], [10, -4]]), (2, _arc(0, 0, 14, 16, 0, 360, 7)),
            (0, [[-8, -14], [-30, -52], [-20, -62], [-44, -90]]), (1, [[8, -14], [30, -52], [20, -62], [44, -90]])]


def _night_sill(k: int = 0) -> list:
    """A window at night, the red can on the sill, its string out into the dark; then the moon has moved on."""
    k %= 2
    return [(2, _rect(66, 72, 0, 24)), (2, [[0, 96], [0, -48]]), (2, [[-66, 28], [66, 28]]), (2, [[-84, -48], [84, -48]]), (1, _moon((34, -30)[k], (62, 66)[k], 22, 20)),
            *_tin(34, -12, 0.62, 0, None, None, None, 0, 2, ("oh", "sad")[k]), (2, [[16, -20], [-30, -40], [-60, -62], [-70, -92]] if not k else [[16, -20], [-10, -46], [-6, -80], [-30, -92]]),
            *([(1, _ray(-34, 62, d, -9, 9)) for d in (0, 90)] if not k else [(1, _ray(34, 60, d, -9, 9)) for d in (0, 90)])]


def _street(k: int = 0) -> list:
    """Two houses across a street, a can in each top window, the string over the road: 0 quiet, 1 singing, lights on."""
    k %= 2
    out = []
    for s in (-1, 1):
        out += [(2, [[s * 100, 52], [s * 72, 84], [s * 44, 52], [s * 44, -88], [s * 100, -88], [s * 100, 52]]), (0 if s < 0 else 1, _rect(11, 13, s * 62, 30))]
        out += [(0 if s < 0 else 1, _rect(9, 11, s * x, y)) for x, y in (((84, -10), (60, -10), (72, -52)) if k else ((60, -20),))]
    return out + [(2, _sine(-44, 44, 26, 13, 2, 12) if k else _arc(0, 30, 44, 26, 180, 360, 6)), (1, _moon(0, 78, 16, 20) if not k else [[-100, -88], [100, -88]])]


def _maze(k: int = 0) -> list:
    """A maze with the other can in the middle: 0 the thread goes in, 1 it gets there."""
    k %= 2
    walls = [(1, [[-12, -92], [-92, -92], [-92, 92], [92, 92], [92, -92], [14, -92]]), (1, [[-34, -62], [62, -62], [62, 62], [-62, 62], [-62, -62]]), (1, [[2, 32], [-32, 32], [-32, -32], [32, -32], [32, 32]])]
    path = [[0, -110], [0, -77], [-48, -77], [-48, -47], [47, -47], [47, 47], [17, 47], [17, 6]]
    return walls + [(0, path if k else path[:5])] + ([(2, _arc(0, 0, 11, 11, 0, 360, 6))] if k else [(2, _arc(0, 0, 11, 11, 0, 360, 6)), (0, _ray(47, -47, 90, 0, 14))])


def _bubbles(k: int = 0) -> list:
    """Two speech bubbles: 0 a wave from one to the other, 1 all of a tangle."""
    k %= 2
    left = [[-94, 78], [2, 78], [10, 66], [10, 14], [2, 4], [-54, 4], [-78, -24], [-74, 4], [-94, 6], [-100, 16], [-100, 68], [-94, 78]]
    right = [[-p[0], p[1] - 62] for p in left]
    if k:
        return [(0, [[p[0] + 14, p[1] - 6] for p in left]), (1, [[p[0] - 14, p[1] + 6] for p in right]), (2, _string(5, -70, 70, 8, 32))]
    return [(0, left), (1, right), (2, _sine(-84, -6, 42, 14, 2, 10)), (2, _sine(6, 84, -20, 14, 2, 10))]


def _thought(k: int = 0) -> list:
    """The red can thinking of the cyan one."""
    k %= 2
    cloud = [[-22, 22], [-40, 44], [-24, 66], [4, 66], [24, 90], [56, 86], [68, 68], [94, 60], [98, 34], [78, 16], [48, 10], [22, 4], [-2, 8], [-22, 22]]
    return _tin(-60, -34, 0.76, 0, ("hip", "up")[k], "down", ("stand", "stand"), 0, 2, "sad", True) + [(2, cloud)] + _can(34, 48, 0.6, (-1, 1)[k], 1, 0, 2, "glad", 6) + [(2, _arc(-36, 8, 7, 7, 0, 360, 4))]


def _footsteps(k: int = 0) -> list:
    """Footprints wandering off along a string."""
    k %= 2
    out = [(2, [[p[1] * 0.55 + (12 if k else -12), p[0]] for p in _sine(-100, 100, 0, 62, 1, 8)])]
    for i in range(4):
        y = -74 + 48 * i
        x = 0.55 * 62 * math.sin(2 * math.pi * (y + 100) / 200) + (12 if k else -12)
        s = 1 if (i + k) % 2 else -1
        out += [(0 if s > 0 else 1, st) for _, st in _all([(0, _arc(0, 11, 14, 19, 0, 360, 7)), (0, _arc(0, -19, 10, 8, 0, 360, 5))], turn=(-16, 14, 10, -14)[i], dx=x + s * 27, dy=y)]
    return out


def _palms(k: int = 0) -> list:
    """Two open palms painted for a wedding: a coil in each, dots round it."""
    k %= 2
    out = _hand(-54, -8, 0.72, 1, (4, 14)[k]) + _hand(54, -8, 0.72, -1, (-4, -14)[k])
    for s in (-1, 1):
        out += [(1, [[s * 48 + s * p[0], -34 + p[1]] for p in icons._coil(1.5, 2, 16, 8, 90 * k)])]
    return out + [(2, _ray(0, 74, d, 8, 24)) for d in ((0, 60, 120, 180, 240, 300) if k else (30, 90, 150, 210, 270, 330))]


def _moon_string(k: int = 0) -> list:
    """The moon: 0 held on a string like a balloon, 1 let down on two strings for a swing."""
    k %= 2
    if not k:
        return [(1, _moon(38, 46, 44, 20))] + _tin(-50, -34, 0.76, 0, "out", "up", ("stand", "step")) + [(2, [[-86, 4], [-66, 30], [-30, 24], [-6, 40]]), *[(2, _ray(x, y, d, -9, 9)) for x, y in ((-62, 76), (84, -30)) for d in (0, 90)]]
    return [(1, _moon(0, -30, 62, 90)), (2, [[-58, -26], [-40, 100]]), (2, [[58, -26], [40, 100]])] + _tin(0, 4, 0.66, 0, "out", "out", ("sit", "sit"))


def _snip(k: int = 0) -> list:
    """Scissors on the string: 0 open, 1 shut, the ends flying."""
    k %= 2
    a = (24, 5)[k]
    out = []
    for s in (-1, 1):
        c, n = math.cos(math.radians(a)), s * math.sin(math.radians(a))
        turn = lambda x, y: [x * c - y * n, x * n + y * c - 6]
        out += [(0, [turn(-6, 0), turn(-96, 0), turn(-84, s * 10), turn(20, s * 7)]), (0, [turn(20, 0), turn(38, -s * 4)]), (0, [turn(62 + 24 * math.cos(t), -s * 14 + 18 * math.sin(t)) for t in (2 * math.pi * i / 9 for i in range(10))])]
    if k:
        return out + [(2, [[-60, 100], [-56, 62], [-70, 48], [-58, 34], [-74, 24]]), (1, [[-60, -100], [-64, -66], [-48, -52], [-62, -40], [-46, -30]]), *[(2, _ray(-60, -4, d, 18, 34)) for d in (140, 180, 220)]]
    return out + [(2, [[-60, 100], [-60, -4]]), (1, [[-60, -4], [-60, -100]])]


def _dangling(k: int = 0) -> list:
    """The cyan can hanging off the edge of a table by its string, swinging, and nobody there."""
    k %= 2
    x, t = ((-6, 14), (58, -14))[k]
    out = [(2, [[-100, 62], [-6, 62], [-6, 50], [-100, 50]]), (2, [[-36, 50], [-36, -96]]), (0, [[-100, 70], [-60, 70], [-30, 74], [-6, 62], [24, 40], [x + 20, 2]])]
    return out + _tin(x + 20, -42, 0.82, 1, None, None, None, t, 2, "sad") + [(2, _arc(x + 20, -42, w, 40, a - 28, a + 28, 2)) for w, a in (((40, 180), (52, 180)) if k else ((40, 0), (52, 0)))]


def _ajar(k: int = 0) -> list:
    """The string runs out through a door: 0 ajar, 1 wide open, light on the floor."""
    k %= 2
    w = (30, 12)[k]
    out = [(2, [[-34, -70], [-34, 92], [50, 92], [50, -70]]), (1, [[50, 92], [50 + w, 78], [50 + w, -92], [50, -70]]), (1, _arc(50 + w * 0.7, -4, 4, 4, 0, 360, 4)), (2, [[-100, -70], [-34, -70]]), (2, [[50 + w, -70], [100, -70]]),
           (0, [[-100, -92], [-70, -80], [-48, -92], [-24, -76], [0, -66], [14, -40], [24, -22]])]
    return out + ([(1, _ray(8, 10, d, 14, 44)) for d in (40, 90, 140, 0, 180)] if k else [(1, [[2, 20], [8, 34], [20, 34], [24, 22], [10, 8], [10, -4]]), (1, [[10, -12], [10, -17]])])


def _route(k: int = 0) -> list:
    """A folded map, a string for the route, a pin at the end of it."""
    k %= 2
    fold = [[-96, 52], [-32, 70], [32, 52], [96, 70], [96, -52], [32, -70], [-32, -52], [-96, -70], [-96, 52]]
    way = [[-78, -40], [-60, -10], [-40, -22], [-14, 16], [10, -20], [36, -6], [56, 22]]
    pin = [[56, 22], [40, 50], [42, 66], [56, 74], [70, 66], [72, 50], [56, 22]]
    return [(1, fold), (1, [[-32, 70], [-32, -52]]), (1, [[32, 52], [32, -70]]), (0, way if k else way[:5]), (2, [[p[0], p[1] + (0 if k else 18)] for p in pin]), (2, _arc(56, 58 + (0 if k else 18), 5, 5, 0, 360, 4)), (0, _arc(-78, -40, 6, 6, 0, 360, 5))]


def _lens(k: int = 0) -> list:
    """A magnifying glass going along the string: what is under it is a wave."""
    x = (-24, 14)[k % 2]
    return [(1, _arc(x, 14, 56, 56, 0, 360, 15)), (1, [[x + 38, -30], [x + 76, -82]]), (1, [[x + 46, -24], [x + 84, -76], [x + 76, -82]]), (2, [[-100, 14], [x - 56, 14]]), (0, _sine(x - 54, x + 54, 14, 32, 2, 14)), (2, [[x + 56, 14], [100, 14]]),
            (2, _arc(x, 14, 45, 45, 110, 160, 3))]


def _laces(k: int = 0) -> list:
    """Two shoes with one lace between them, walking off."""
    k %= 2
    shoe = [[-50, -24], [-50, 24], [-26, 24], [-18, 8], [16, 2], [44, -8], [48, -24], [-50, -24]]
    out = []
    for i, (x, y, t) in enumerate((((-46, -44, 0), (44, 34, 14)), ((-40, 26, 14), (48, -44, 0)))[k]):
        out += _all([(i, shoe), (i, [[-52, -32], [50, -32]]), (2, [[-14, 16], [-4, 0]]), (2, [[-2, 14], [8, -2]])], scale=0.95, turn=t, dx=x, dy=y)
    return out + [(2, [[-50, -26], [-60, 6], [-40, 34], [-10, 30], [6, 62], [36, 54]] if not k else [[-44, 46], [-34, 78], [4, 70], [10, 20], [30, -4], [44, -26]])]


def _tin_boat(k: int = 0) -> list:
    """The red can in a paper boat, by itself, under the moon."""
    k %= 2
    sea = [[-100 + 20 * i, -74 + (11 if (i + k) % 2 else -4)] for i in range(11)]
    return _all([(2, [[-84, -22], [-54, -62], [54, -62], [84, -22], [30, -28], [0, -10], [-30, -28], [-84, -22]])] + _tin(0, 18, 0.72, 0, "out", "down", None, 0, 2, "sad"), turn=(5, -5)[k]) + \
        [(1, sea), (1, _moon(66, 70, 22, 20)), *[(2, _ray(-68, 68, d, -10, 10)) for d in (0, 90)]]


def _puzzle_knot(k: int = 0) -> list:
    """A riddle of a knot: 0 pulled tight, 1 it comes undone, one easy loop."""
    if k % 2:
        return [(0, [[-100, -40], [-50, -34], [10, -10], [44, 30], [30, 68], [-6, 80]]), (1, [[-6, 80], [-42, 66], [-50, 26], [-14, -12], [50, -34], [100, -40]]), *[(2, _ray(0, 20, d, 88, 104)) for d in (30, 90, 150)]]
    pts = [[34 * (math.sin(t) + 2 * math.sin(2 * t)), 34 * (math.cos(t) - 2 * math.cos(2 * t))] for t in (2 * math.pi * i / 30 for i in range(31))]
    return [(0, pts[:16]), (1, pts[15:]), (2, [[-104, -90], [-78, -60], [-62, -50]]), (2, [[104, -90], [78, -60], [62, -50]])]


def _kite(k: int = 0) -> list:
    """A kite with a can on the end of its string."""
    k %= 2
    kite = _all([(1, [[0, 54], [38, 6], [0, -56], [-38, 6], [0, 54]]), (1, [[0, 54], [0, -56]]), (1, [[-38, 6], [38, 6]])], turn=(-28, -46)[k], dx=(30, 40)[k], dy=(40, 34)[k])
    return kite + _can(-66, -66, 0.66, 1, 0, 30) + [(2, [[-44, -52], [-20, -58], [-14, -30], (8, -8)] if not k else [[-44, -52], [-12, -44], [-20, -16], [4, -4]])] + \
        [(2, [[x - 9, y + 7], [x + 9, y - 7], [x + 9, y + 7], [x - 9, y - 7], [x - 9, y + 7]]) for x, y in (((60, -28), (78, -60)) if not k else ((84, -10), (74, -48)))]


def _exchange(k: int = 0) -> list:
    """A telephone exchange: jacks and cords, 0 two calls through, 1 every one."""
    k %= 2
    xs = (-66, -22, 22, 66)
    out = [(2, _rect(96, 88)), *[(2, _arc(x, y, 9, 9, 0, 360, 5)) for x in xs for y in (52, -52)]]
    pairs = ((0, 2), (3, 1)) if not k else ((0, 1), (1, 3), (2, 0), (3, 2))
    return out + [(i % 2, [[xs[a], 43], [xs[a] * 0.8 + xs[b] * 0.2, 8], [xs[a] * 0.2 + xs[b] * 0.8, -10], [xs[b], -43]]) for i, (a, b) in enumerate(pairs)]


def _hello(k: int = 0) -> list:
    """The two cans meet: 0 shaking hands, 1 jumping for it, a spark between them."""
    k %= 2
    if not k:
        return _tin(-48, 0, 0.92, 0, "down", None, ("stand", "stand"), plain_=True) + _tin(48, 0, 0.92, 1, None, "down", ("stand", "stand"), plain_=True) + [(0, [[-20, 2], [-8, -8], [4, 2]]), (1, [[20, 2], [8, -8], [-4, 2]]), (2, [[-100, -72], [100, -72]])]
    return _tin(-50, 4, 0.9, 0, "up", "up", ("bent", "bent"), -8, plain_=True) + _tin(50, 4, 0.9, 1, "up", "up", ("bent", "bent"), 8, plain_=True) + [(2, _ray(0, 74, d, -22, 22)) for d in (30, 90, 150)]


def _party_line(k: int = 0) -> list:
    """Six cans round a room, every one tied to every other."""
    t = (0, 30)[k % 2]
    at = [(82 * math.cos(math.radians(60 * i + t)), 82 * math.sin(math.radians(60 * i + t))) for i in range(6)]
    p = lambda *order: [[at[i][0] * 0.82, at[i][1] * 0.82] for i in order]
    return [(2, p(0, 1, 2, 3, 4, 5, 0)), (0, p(0, 2, 4, 0)), (1, p(1, 3, 5, 1)), *[(2, p(i, i + 3)) for i in range(3)]] + [(i % 2, _arc(x, y, 15, 15, 0, 360, 6)) for i, (x, y) in enumerate(at)]


def _hop(k: int = 0) -> list:
    """The two cans dancing on their string: left, right, up, down."""
    k %= 4
    a = (("up", "hip"), ("hip", "up"), ("up", "up"), ("out", "out"))[k]
    legs = (("stand", "step"), ("step", "stand"), ("bent", "bent"), ("sit", "sit"))[k]
    y = (6, 6, 20, -4)[k]
    return _tin(-46, y, 0.84, 0, *a, legs, (8, -8, 0, 0)[k], plain_=True) + _tin(46, y, 0.84, 1, *a[::-1], legs[::-1], (-8, 8, 0, 0)[k], plain_=True) + [(2, _sine(-100, 100, -78, (8, -8, 18, -14)[k], 1.25, 5))]


def _ringing(k: int = 0) -> list:
    """The red can going off like an alarm, shaking."""
    k %= 2
    out = _can(0, -4, 1.35, 1, 0, (16, -16)[k], 2, "oh")
    return out + [(1, _arc(0, 0, r, r, a, a + 40, 4)) for r in (84, 100) for a in ((70, 160) if not k else (40, 150))] + [(2, [[52, (18, -20)[k]], [70, (-6, -44)[k]], [80, (8, -30)[k]], [100, (-10, -52)[k]]])]


def _heart_line(k: int = 0) -> list:
    """Two cans side by side, and the string between them standing up in a heart; then beating."""
    s = (0.86, 1.0)[k % 2]
    half = [[0, -36], [30, -8], [62, 22], [66, 56], [44, 78], [16, 72], [0, 48]]
    out = _can(-62, -66, 0.7, 1, 0) + _can(62, -66, 0.7, -1, 1)
    for i in (-1, 1):
        out.append((2, [[i * 34, -66], [i * 14, -58]] + [[i * x * s, 20 + (y - 20) * s] for x, y in half]))
    return out


def _lantern(k: int = 0) -> list:
    """A can with holes punched in it for a night light, swinging from its string."""
    k %= 2
    out = [(0, _arc(0, 34, 44, 12, 0, 360, 10)), (0, [[-44, 34], [-44, -56], [-20, -68], [20, -68], [44, -56], [44, 34]]), (2, [[-44, 34], [-30, 74], [0, 86], [30, 74], [44, 34]]), (2, [[0, 86], [0, 110]]),
           (1, [[0, 10], [7, -12], [24, -16], [10, -28], [14, -48], [0, -36], [-14, -48], [-10, -28], [-24, -16], [-7, -12], [0, 10]])]
    return _all(out + [(1, _ray(0, -14, d, 62, 90)) for d in ((0, 180, 28, 152, 330, 210) if k else (14, 166, 344, 196, 46, 134))], turn=(6, -6)[k], dy=-6)


def _marigold(k: int = 0) -> list:
    """A marigold, opening."""
    a, b = ((66, 40), (90, 58))[k % 2]
    ring = lambda r, n, t: [[(r * (1 if i % 2 else 0.78)) * math.cos(math.radians(t + 180 * i / n)), r * (1 if i % 2 else 0.78) * math.sin(math.radians(t + 180 * i / n))] for i in range(2 * n + 1)]
    return [(0, ring(a, 11, 0)), (2, ring(b, 8, 12)), (0, _arc(0, 0, b * 0.4, b * 0.4, 0, 360, 7)), *[(1, [[s * 50, -62], [s * 74, -66], [s * 98, -92], [s * 70, -92], [s * 50, -62]]) for s in (-1, 1)]]


def _head_string(k: int = 0) -> list:
    """A head with the string wound up inside it; then the end is found and pulled."""
    k %= 2
    head = [[-34, -96], [-30, -62], [-58, -40], [-72, 4], [-62, 50], [-28, 82], [20, 84], [52, 58], [60, 26], [76, -2], [60, -10], [58, -38], [44, -50], [18, -48], [18, -96]]
    coil = [[-10 + p[0], 24 + p[1]] for p in icons._coil((2.8, 1.6)[k], 5, 40, (22, 13)[k], 0)]
    return [(1, head), (0, coil + ([[8, 74], [40, 98], [98, 92]] if k else []))] + ([(2, _ray(x, y, d, -9, 9)) for x, y in ((88, 40),) for d in (0, 60, 120)] if k else [(2, [[84, 50], [98, 62]]), (2, [[86, 30], [104, 32]])])


def _cradle_pair(k: int = 0) -> list:
    """The two cans playing cat's cradle with their string: crosses, then diamonds."""
    k %= 2
    out = _tin(-74, -4, 0.8, 0, None, "out", ("stand", "stand"), plain_=True) + _tin(74, -4, 0.8, 1, "out", None, ("stand", "stand"), plain_=True)
    if k:
        return out + [(2, [[-46, 5], [-23, 46], [0, 5], [23, 46], [46, 5], [23, -36], [0, 5], [-23, -36], [-46, 5]]), (2, [[-23, 46], [23, 46]]), (2, [[-23, -36], [23, -36]])]
    return out + [(2, [[-44, 40], [44, -30], [44, 40], [-44, -30], [-44, 40]]), (2, [[-44, 40], [44, 40]]), (2, [[-44, -30], [44, -30]])]


def _stack(k: int = 0) -> list:
    """Six cans in a pyramid; then the string pulls the bottom one out."""
    k %= 2
    one = [[-26, 24], [-26, -24], [0, -30], [26, -24], [26, 24], [0, 18], [-26, 24]]
    at = ((-60, -60, 0), (0, -60, 0), (60, -60, 0), (-30, -4, 0), (30, -4, 0), (0, 52, 0)) if not k else ((-74, -50, 20), (-8, -66, -12), (70, -62, 80), (-46, 14, 40), (46, 16, -34), (6, 70, 24))
    return [(i % 2, st) for i, (x, y, t) in enumerate(at) for _, st in _all([(0, one)], turn=t, dx=x, dy=y)] + [(2, [[100, -96], [84, -84], [72, -70]] if k else [[86, -60], [104, -60]])]


MINE = {"tin_telephone": (_telephone, 6, {11: 150}, "two cans and their string: slack, tight, sine, square, saw, tangle", 3, {"music", "story"}),
        "tin_alone": (_alone, 2, {11: 110}, "one can, its string going nowhere", 1, {"story", "calm"}),
        "tin_walker": (_walker, 2, {8: 165}, "a can walking, paying string out", 3, {"story", "playful"}),
        "tin_listener": (_listener, 2, {11: 150}, "an ear with a can held to it", 3, {"music", "story"}),
        "tin_mouthpiece": (_speaker, 2, {11: 160}, "a mouth talking into a can", 3, {"music", "face"}),
        "tin_scope": (_scope, 3, {11: 130}, "an oscilloscope: sine, square, spikes", 3, {"music"}),
        "tin_nail": (_nail, 2, {11: 110}, "a nail through the bottom of a can", 2, {"story"}),
        "string_reel": (_reel, 2, {8: 160}, "a spool of string running out", 2, {"story"}),
        "string_bow_tied": (_knotting, 2, {8: 165}, "two ends crossed, then tied in a bow", 2, {"story"}),
        "tin_on_the_sill": (_night_sill, 2, {11: 115}, "a can on a window sill at night", 1, {"story", "calm"}),
        "string_street": (_street, 2, {11: 130}, "a string over the street from window to window", 2, {"story", "home"}),
        "string_maze": (_maze, 2, {8: 160}, "a thread through a maze", 3, {"story"}),
        "string_bubbles": (_bubbles, 2, {11: 140}, "two speech bubbles, in step and then in a tangle", 3, {"story"}),
        "tin_thought": (_thought, 2, {11: 130}, "a can thinking of another can", 2, {"story", "love"}),
        "string_footsteps": (_footsteps, 2, {8: 160}, "footprints along a string", 2, {"travel", "story"}),
        "painted_palms": (_palms, 2, {11: 130}, "two open palms painted for a wedding", 2, {"love"}),
        "string_moon": (_moon_string, 2, {11: 130}, "the moon on a string, then for a swing", 2, {"sky", "playful"}),
        "string_snip": (_snip, 2, {11: 160}, "scissors through a string", 4, {"story"}),
        "tin_dangling": (_dangling, 2, {11: 150}, "a can swinging off the edge of a table", 2, {"story"}),
        "string_door": (_ajar, 2, {11: 130}, "a string out through an open door", 2, {"story", "home"}),
        "string_route": (_route, 2, {8: 160}, "a map with a string for a route", 2, {"travel"}),
        "string_lens": (_lens, 2, {11: 150}, "a magnifying glass along a string", 3, {"story"}),
        "shared_lace": (_laces, 2, {8: 165}, "two shoes on one lace", 3, {"playful", "travel"}),
        "tin_boat": (_tin_boat, 2, {11: 150}, "a can alone in a paper boat", 2, {"story", "calm"}),
        "string_riddle": (_puzzle_knot, 2, {8: 165}, "a knot, and the same string undone", 3, {"story"}),
        "tin_kite": (_kite, 2, {11: 160}, "a kite with a can on its string", 3, {"sky", "playful"}),
        "string_exchange": (_exchange, 2, {8: 165}, "a telephone exchange, cords in", 4, {"party"}),
        "tin_hello": (_hello, 2, {11: 140}, "two cans meeting", 4, {"love", "party"}),
        "tin_party_line": (_party_line, 2, {6: 170}, "six cans, every one tied to every other", 5, {"party"}),
        "tin_hop": (_hop, 4, {8: 170}, "two cans dancing on their string", 4, {"dance", "party"}),
        "tin_ringing": (_ringing, 2, {11: 170}, "a can ringing", 4, {"music"}),
        "string_heart_line": (_heart_line, 2, {11: 120}, "the string standing up in a heart", 3, {"love"}),
        "tin_night_light": (_lantern, 2, {8: 160}, "a can for a lantern", 2, {"calm"}),
        "painted_marigold": (_marigold, 2, {6: 160}, "a marigold opening", 3, {"nature"}),
        "string_in_the_head": (_head_string, 2, {11: 130}, "a head wound up with string", 3, {"face", "story"}),
        "tin_cat_cradle": (_cradle_pair, 2, {11: 140}, "two cans at cat's cradle", 3, {"playful"}),
        "tin_pyramid": (_stack, 2, {11: 150}, "a pyramid of cans, then the bottom one goes", 4, {"playful"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural; the title, a new way each time it is said; and its echo ---------------------------------------------------------

def plain(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, ride: float = 0) -> list[list[int]]:
    """Upright capitals, `width` either side of x, the letters (or, in pairs of colours, the words) taking the colours in turn; `ride` puts them on a wave."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    for ch, g in zip(text, glyphs):             # straight sides: a rounder O leans into a D when the frame bends
        if ch == "O":
            ox, oy = [p[0] for s in g for p in s], [p[1] for s in g for p in s]
            cx, cy, w, h = (max(ox) + min(ox)) / 2, (max(oy) + min(oy)) / 2, (max(ox) - min(ox)) / 2, (max(oy) - min(oy)) / 2
            g[:] = [[[cx + a * w, cy + b * h] for a, b in ((-0.4, 1), (0.4, 1), (1, 0.7), (1, -0.7), (0.4, -1), (-0.4, -1), (-1, -0.7), (-1, 0.7), (-0.4, 1))]]
    out, i = [], 0
    for ch, g in zip(text, glyphs):
        if not g:
            i += len(colors) < 4
            continue
        lift = ride * math.sin(2 * math.pi * (sum(p[0] for s in g for p in s) / sum(len(s) for s in g) - mid) * k / width) if ride else 0
        out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y + lift] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
        i += len(colors) >= 4
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _cans(x: float, y: float, size: float, colors: tuple = LINE_UP) -> list[list[int]]:
    """A plain can at either end, their strings inwards."""
    parts = _can(-x / size * 100, 0, 1, 1, 0, 0, 2, "") + _can(x / size * 100, 0, 1, -1, 1, 0, 2, "")
    return icons.render(parts, colors, size, 0, y)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is said: (points, motion, how)."""
    k %= 14
    word = lambda colors, height, width, spare, x=0, y=0, ride=0: plain(TALK, colors, height, width, room - spare, x, y, ride)
    if k == 0:          # on a tight string, a can at either end
        return word(("white",), 170, 300, 34, 0, 50) + _cans(280, -170, 130) + _lines([[[-228, -170], [228, -170]]], "white"), {11: 120}, "over a tight string"
    if k == 1:          # in a speech bubble
        bubble = [[-330, 150], [330, 150], [330, -130], [-90, -130], [-190, -260], [-180, -130], [-330, -130], [-330, 150]]
        return word(("white",), 160, 280, 8, 0, 10) + _lines([bubble], "red"), {11: 125}, "in a speech bubble"
    if k == 2:          # on an oscilloscope
        grid = [_rect(332, 210), *[[[x, -210], [x, -184]] for x in (-200, -66, 66, 200)], *[[[x, 210], [x, 184]] for x in (-200, -66, 66, 200)]]
        return word(("red",), 160, 285, 34, 0, 40) + _lines(grid, "cyan") + _lines([_sine(-320, 320, -120, 36, 3, 12)], "white"), {11: 130}, "on an oscilloscope"
    if k == 3:          # on the label of a can
        tin = [_arc(0, 200, 330, 60, 0, 360, 14), [[-330, 200], [-330, -180], [-160, -246], [160, -246], [330, -180], [330, 200]]]
        return word(("white",), 150, 275, 22, 0, -10) + _lines(tin, "red"), {11: 115}, "on a can's own label"
    if k == 4:          # pegged on the line like washing
        pegs = [[[x, 158 - 34 * math.sin(math.pi * (x + 300) / 600)], [x, 100]] for x in (-270, -190, -100, 0, 60, 180, 270)]
        return word(("cyan",), 170, 300, 24, 0, 0) + _lines([_arc(0, 168, 336, 46, 180, 360, 8), *pegs], "white"), {11: 160}, "pegged on the line"
    if k == 5:          # the string cut either side of it
        ends = [[[-336, 200], [-120, 200], [-90, 170], [-60, 196], [-40, 160]], [[336, 200], [100, 200], [70, 230], [44, 204], [20, 236]]]
        return word(("red", "white", "white"), 190, 320, 10, 0, -20) + _lines(ends, "white"), {11: 150}, "under a string cut in two"
    if k == 6:          # under a knot
        loops = [[[-336, 180], [-60, 180], [20, 230], [70, 190], [20, 150], [-20, 160]], [[336, 180], [60, 180], [-20, 130], [-70, 170], [-20, 214], [20, 200]]]
        return word(("white",), 180, 320, 12, 0, -40) + _lines(loops[:1], "red") + _lines(loops[1:], "cyan"), {11: 125}, "under a knot in the string"
    if k == 7:          # caught in a web
        web = [[[s * 336, t * 336], [s * 210, t * 130]] for s in (-1, 1) for t in (-1, 1)] + [[[-210, 130], [0, 190], [210, 130]], [[-210, -130], [0, -190], [210, -130]], [[0, 190], [0, 336]], [[0, -190], [0, -336]]]
        return word(("white",), 170, 318, 20) + _lines(web, "cyan"), {11: 120}, "held in a web of string"
    if k == 8:          # called and answered: red says it first, cyan says it back
        return plain("TALK", ("red",), 230, 230, 24, -90, 150) + plain(ECHO, ("cyan",), 230, 230, 30, 90, -140), {11: 130}, "half red, half cyan"
    if k == 9:          # in two bubbles that touch
        two = [[-334, 190], [20, 190], [20, 10], [-200, 10], [-270, -70], [-260, 10], [-334, 10], [-334, 190]]
        return plain("TALK", ("white",), 120, 145, 24, -158, 100) + plain(ECHO, ("white",), 120, 145, 30, 158, -100) + _lines([two], "red") + _lines([[[-x, -y] for x, y in two]], "cyan"), {11: 125}, "in two bubbles that touch"
    if k == 10:         # the peak: every colour
        rays = [_ray(0, 0, d, 220, 330) for d in (50, 70, 90, 110, 130)]
        return plain(TALK, SIX, 200, 326, room - 20) + _lines(rays, "yellow") + _lines([[[x, -y] for x, y in r] for r in rays], "purple"), {11: 130}, "in every colour, rays above and below"
    if k == 11:         # riding the wave
        return word(("white",), 150, 312, 16, 0, 30, 56) + _lines([_sine(-330, 330, -170, 60, 2, 15)], "red"), {11: 110}, "riding on the wave"
    if k == 12:         # on the lid of a can
        return word(("red",), 120, 236, 30) + _lines([_arc(0, 0, 330, 330, 0, 360, 16), _arc(0, 0, 286, 286, 25, 155, 6), _arc(0, 0, 286, 286, 205, 335, 6)], "white"), {11: 120}, "pressed into a lid"
    return word(("cyan",), 180, 316, 34, 0, 70) + _cans(230, -150, 150) + _lines([_sine(-168, 168, -150, 34, 2, 12)], "white"), {11: 135}, "over a string that sings"


def to_me(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title's echo, the sample in every odd bar: an arrow, a can, or the string brings it."""
    k %= 4
    if k == 0:
        return plain(ECHO, ("red",), 230, 200, room - 6, 110) + _lines([[[-330, 0], [-150, 0]], [[-210, 60], [-150, 0], [-210, -60]]], "white"), {11: 150}, "an arrow"
    if k == 1:
        return plain(ECHO, ("cyan",), 230, 200, room - 6, -110) + _lines([[[330, 0], [150, 0]], [[210, 60], [150, 0], [210, -60]]], "white"), {11: 150}, "an arrow back"
    if k == 2:
        return plain(ECHO, ("white",), 210, 210, room - 17, 110, 0) + icons.render(_can(-230, 0, 1, 1, 0, 0, 2, ""), ("red",), 100) + _lines([[[-190, 0], [-130, 0]]], "white"), {11: 160}, "out of the red can"
    return plain(ECHO, ("white",), 230, 290, room - 24, 0, 40) + _lines([_sine(-330, 330, -170, 50, 3, 18)], "cyan"), {11: 165}, "over a wave"


# --- the lists: the projector plays the riff itself ---------------------------------------------------------------------------------

KICKS = (0, 1, 2, 3)
BASS = {0: (0.5, 2.5, 3.75), 1: (0.5, 1.5, 2.5, 3.75)}      # even bars, odd bars


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, bass, n: float, beat: float, beats: float) -> list[Scene]:
    """The riff from bar n + beat: `kick(i)` on every beat, `bass(i)` on the stutter between."""
    hits = []
    for b in range(3):
        hits += [(4 * b + q - beat, True) for q in KICKS] + [(4 * b + q - beat, False) for q in BASS[int(n + b) % 2]]
    hits = sorted((round(at, 3), on) for at, on in hits if -0.01 <= at < beats - 0.1)
    if hits[0][0] > 0.05:
        hits = [(0, True), *hits]
    return struck(tuple(at for at, _ in hits), [kick(i) if on else bass(i) for i, (_, on) in enumerate(hits)], beats)


def waveforms(a, b, k):
    """The string on the scope: sine, saw and square by turns."""
    shapes = ((m.SINE, "arcs"), (m.ZIGZAG, "lines"), (m.STAIRS, "lines"))
    return (lambda i: m.spec(*shapes[(i + k) % 3], color=a, hmove=(248, 240)[i % 2], rotate=(64, 250)[i % 2])), lambda i: m.spec(m.LINE, color=b, wave=230, rotate=(64, 58)[i % 2], vmove=215)


def plucks(a, b, k):
    """Strings plucked one after another."""
    return (lambda i: m.spec((m.VLINE, m.SIDES, m.BARS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(242, 222)[i % 2], wave=(0, 200)[i % 2])), lambda i: m.spec(m.BARS, color=b, hmove=247, rotate=(64, 50)[i % 2])


def mouthpiece(a, b, k):
    """Rings coming out of the open end of a can, a size a hit."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(150, 90, 30, 0)[i % 4], hmove=(0, 225)[i % 2], vmove=(225, 0)[i % 2], rotate=220)), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def cats_cradle(a, b, k):
    """Cat's cradle: a cross, an hourglass, a diamond, one out of the other."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.DIAMOND, m.STAR4)[(i + k) % 4], color=(a, b)[i % 2], rotate=(64, 48, 32, 16)[i % 4], hmove=(232, 0)[i % 2], zoom=(0, 200)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=246, zoom=205)


def call_and_answer(a, b, k):
    """One colour calls, the other answers from the far side."""
    return (lambda i: m.spec((m.FAN5, m.VEE, m.Y3)[(i + k) % 3], color=a, rotate=(20, 44)[i % 2], hmove=236)), lambda i: m.spec((m.WEDGES, m.FAN5)[(i + k) % 2], color=b, rotate=(244, 166)[i % 2], vmove=228)


def in_a_tangle(a, b, k):
    """String all over the floor: coils and swirls."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(247, 172)[i % 2], hmove=(0, 224)[i % 2], zoom=(185, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250)


def down_the_wire(a, b, k):
    """A message running down the wire."""
    return (lambda i: m.spec((m.DASH, m.DIAG, m.LINE)[(i + k) % 3], color=(a, b)[i % 2], hmove=(249, 240)[i % 2], rotate=(64, 44, 20)[i % 3])), lambda i: m.spec(m.SHARDS, color=b, rotate=246, zoom=195)


def webbing(a, b, k):
    """A web: spokes on the kick, a ring of string on the bass."""
    return (lambda i: m.spec((m.STAR8, m.STAR12, m.WEDGES)[(i + k) % 3], color=a, rotate=(240, 164)[i % 2], zoom=(0, 205)[i % 2])), lambda i: m.spec((m.OCTAGON, m.PENTAGON)[i % 2], color=b, size=(0, 90)[i % 2], rotate=242)


def switchboard(a, b, k):
    """An exchange with every light going."""
    return (lambda i: m.spec((m.BOX, m.RAILS, m.BARS, m.CROSS)[(i + k) % 4], color=(a, b)[i % 2], vmove=(249, 0)[i % 2], hmove=(0, 249)[i % 2], rotate=(64, 244)[i % 2])), lambda i: m.spec(m.OCTAGON, color=b, size=(30, 110)[i % 2], rotate=244)


def spinning_lids(a, b, k):
    """Can lids spinning like plates."""
    return (lambda i: m.spec((m.SUN, m.SAW_RING, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(249, 178)[i % 2], vflip=(0, 200)[i % 2])), lambda i: m.spec((m.TREFOIL, m.BLADES)[i % 2], color=b, rotate=248, zoom=190)


def skipping_rope(a, b, k):
    """The string swung round like a skipping rope."""
    return (lambda i: m.spec(*((m.ARCH, "arcs"), (m.SINE, "arcs"), (m.VEE, "lines"))[(i + k) % 3], color=(a, b)[i % 3 == 2], hflip=(205, 0)[i % 2], vmove=(0, 236)[i % 2], rotate=(64, 0)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=247)


LISTS = {f.__name__: f for f in (waveforms, plucks, mouthpiece, cats_cradle, call_and_answer, in_a_tangle, down_the_wire, webbing, switchboard, spinning_lids, skipping_rope)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "strings":
        return points + m.sheets((-318, 318), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, HUSH)
        self.lines, self.missed, self.titles, self.echoes, self.rainbow = table, [], 0, 0, False

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.72):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, line=line, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 300, motion_: dict | None = None, frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.66, 0, 106, **how)
            low = plain(said, (colors[1],), 130, min(300, 62 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -215)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 165}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size, **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, sent alone, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        if any(show.is_program(c) for c in self.cues):
            cue.commands = cue.commands[:1]                          # the first list keeps its switch, whatever mode the night left on
        if last is not None and at - cue.seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 4, k: int = 0, what: str | None = None):
        """One of LISTS, on the riff."""
        scenes = groove(*LISTS[name](a, b, k), n, beat, beats)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, in even steps."""
        self.play(n, beat, G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]), what, f"list:{name}")

    def builtin(self, n: float, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[(n, beat)]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            cue.commands = cue.commands[:1]
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def threads(self, n: float, beat: float, lines: list, colors: tuple, what: str, motion_: dict, line: int | None = None):
        """Strings of light pulled across the room."""
        points = [p for i, seg in enumerate(lines) for p in m.segs([seg], colors[i % len(colors)])]
        self.pic(n, beat, f"Haze: {what}", points, motion_, line, "haze:threads")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks: a knot is what a string is tied in."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.7)

    def title(self, n: int, line: int | None = None):
        """The title as it is said, printed another way."""
        points, motion_, how = the_title(self.titles, min(140, self.room(bar(n, SAID))))
        self.pic(n, SAID, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", TALK)
        self.titles += 1

    def echo(self, n: int, beat: float = 2.3, line: int | None = None):
        """The title's last two words, on the sample."""
        points, motion_, how = to_me(self.echoes, self.room(bar(n, beat)))
        self.pic(n, beat, f"The echo: {how}", points, motion_, line, f"echo:{self.echoes % 4}", ECHO)
        self.echoes += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str, hush: float = 0, start: float = 0.3, end: float = 0.1, between=None):
        """An accelerating strobe; with `hush`, it leaves the wall dark for that many beats and more, until the next cue."""
        steps = G.riser(lit, beats, start, end, between)
        steps = steps[1:] + steps[:1]
        if hush:
            steps[-1] = Scene(*m.OFF[:2], round(steps[-1].seconds + hush * BEAT + 2, 1), dict(m.OFF[2]))
        self.play(n, beat, steps[-1:] + steps[:-1], what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 4):
        """Everything, on the bar line, straight after the title said in the dark; its steps on the riff."""
        self.play(n, 0, groove(lambda i: specs[i % len(specs)], lambda i: specs[i % len(specs)], n, 0, beats), what, "drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, CY = m.WHITE, m.RED, m.CYAN
E = 332


def _making(s: Score) -> None:
    """Bars 0-11: the riff alone, soft. A telephone gets made."""
    s.dark(-1.2, "dark")
    s.threads(0, 0, [((-E, 40), (0, -30)), ((0, -30), (E, 40))], ("white",), "a string, hanging slack", {11: 130})
    s.run(1, 0, "first_pluck", "The string is plucked on the riff", [m.spec(m.LINE, color=W, wave=(0, 170, 230, 200)[i % 4], rotate=(64, 62, 64, 60)[i % 4], vmove=(0, 160)[i % 2]) for i in range(4)], 4)
    s.icon(2, 0, "tin_nail", 0, ("red", "white", "white"), "A can, a nail, a hammer", None, 290, {11: 110})
    s.icon(3, 0, "tin_nail", 1, ("red", "white", "white"), "Through", None, 300, {11: 160})
    s.beams(4, 0, "waveforms", W, R, 4, 0)
    s.icon(5, 0, "string_reel", 0, ("red", "white", "white"), "A spool of string", None, 285, {11: 150})
    s.icon(5, 2.6, "string_reel", 1, ("red", "white", "white"), "It runs out", None, 285, {11: 200})
    s.beams(6, 0.2, "down_the_wire", W, R, 3.8, 0)
    s.icon(7, 0, "tin_telephone", 0, LINE_UP, "A second can, a slack string", None, 325, {11: 130})
    s.icon(7, 2.8, "tin_telephone", 1, LINE_UP, "Pulled tight", None, 325, {11: 190})
    s.beams(8, 0.4, "plucks", CY, W, 3.6, 0)
    s.logo(9, 0, "knot", ("white",), {8: 170})
    s.beams(9, 2, "waveforms", R, CY, 2, 1)
    s.rise(10, 0, 5, lambda i: m.spec((m.LINE, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(W, R, CY)[i % 3], rotate=(64 - 7 * i) % 65, zoom=205, hmove=(215, 0)[i % 2]), "RISER: one string, two, eight, and it all stops", 0.9)
    s.title(11, 0)


def _line_works(s: Score) -> None:
    """Bars 12-27: drop 1. Red calls, cyan answers."""
    s.drop(12, [m.spec(m.STAR12, color=W, rotate=242), m.spec(m.SINE, "arcs", color=R, hmove=240), m.spec(m.WEDGES, color=CY, rotate=226, zoom=205), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.SUN, "arcs", color=R, rotate=236),
                m.spec(m.FAN5, color=CY, rotate=230, hmove=215), m.spec(m.STAR12, color=R, rotate=248)], "DROP 1: the line is open")
    s.beams(13, 0, "call_and_answer", R, CY, 4, 0)
    s.echo(13, 2.3, 1)
    s.beams(14, 0, "waveforms", R, W, 2, 0)
    s.haze(14, 2, "light_sheet_sweep", ("cyan",), "the drop's own sweep, one sheet of light") if 12 in HAZE_DROPS else s.beams(14, 2, "mouthpiece", CY, W, 3, 0)
    s.icon(15, 1, "tin_telephone", 2, LINE_UP, "A voice on the string: a sine", None, 330, {11: 232}, "strings")
    s.beams(16, 0, "plucks", W, CY, 2.4, 1)
    s.icon(16, 2.6, "tin_ringing", 0, LINE_UP, "The red can rings", None, 300, {11: 232})
    s.beams(17, 0.7, "down_the_wire", R, W, 3.3, 1)
    s.beams(18, 0, "webbing", W, R, 4, 0)
    s.title(19, 4)
    s.beams(20, 0, "cats_cradle", CY, W, 2.4, 0)
    s.icon(20, 2.6, "tin_listener", 1, ("white", "cyan", "white"), "Somebody listens", None, 300, {11: 218}, "posts")
    s.beams(21, 0.7, "call_and_answer", CY, R, 3.3, 1)
    s.beams(22, 0, "spinning_lids", R, W, 2.2, 0)
    s.icon(22, 2.4, "tin_hop", 0, LINE_UP, "They dance on their string", None, 300, {8: 212})
    s.beams(23, 0, "waveforms", CY, R, 2.2, 2)
    s.echo(23, 2.3, 6)
    s.beams(24, 0, "switchboard", W, R, 2.4, 0)
    s.icon(24, 2.6, "tin_scope", 1, HOT, "The call on a scope: a square wave", None, 300, {8: 206})
    s.beams(25, 0.7, "skipping_rope", W, CY, 3.3, 0)
    s.beams(26, 0, "mouthpiece", R, W, 2.8, 1)
    s.logo(26, 3, "knot_echo", ("white", "red"), {8: 216})
    s.title(27, 8)


def _calling(s: Score) -> None:
    """Bars 28-35, haze: the red beam calls and holds; the cyan ones look everywhere else."""
    s.threads(28, 0, [((-E, -E), (E, 120))], ("red",), "the call: one long red beam", {11: 140}, 9)
    s.haze(28, 2, "light_sheet_sweep", ("red",), "it sweeps the room", 9)
    s.haze(29, 0.4, "rolling_swell", ("red", "white"), "it wavers")
    s.haze(29, 2.4, "searchlights", ("cyan", "white"), "the question: two beams look about", 10, {8: 175})
    s.threads(30, 0.6, [((E, -E), (-E, 160)), ((E, -E), (-160, E)), ((E, -E), (120, E))], ("cyan",), "a cyan fan from the far corner", {11: 150}, 10)
    s.haze(30, 2.8, "beam_sweep", ("cyan", "white"), "it sweeps, and finds nobody", 10)
    s.haze(31, 1, "liquid_sky", ("white",), "a ripple on the string")
    s.threads(31, 3, [((-E, -E), (E, 200)), ((-E, E), (E, -200))], ("red",), "the call again: two red beams, crossing", {11: 160}, 11)
    s.haze(32, 1, "fan_swing", ("red", "white"), "they open", 11, {8: 170})
    s.haze(32, 3, "scissor_planes", ("red", "white"), "and shut", 11)
    s.run(33, 0.8, "hat_sheets", "Haze: sheets of light on the hats", [m.spec((m.LINE, m.RAILS)[i % 2], color=(CY, W)[i % 2], rotate=(64, 52, 32, 12)[i % 4], vmove=(222, 205)[i % 2]) for i in range(8)], 4)
    s.haze(33, 3, "three_planes", ("cyan", "white"), "three sheets tilt and pass each other", 12, {8: 172})
    s.haze(34, 1.2, "harp_sweep", ("cyan", "white"), "every string of the harp", 12)
    s.haze(35, 0, "double_helix", ("red", "cyan"), "two threads, twisted, never touching")


def _window(s: Score) -> None:
    """Bars 36-43: her voice comes in over the call. Night, a window, one can."""
    s.icon(35, 3.2, "tin_on_the_sill", 0, LINE_UP, "The window at night, the string out in the dark", 13, 300, {11: 130})
    s.icon(37, 0.2, "tin_alone", 0, LINE_UP, "One can by itself", 13, 290, {11: 140})
    s.icon(37, 3.0, "tin_dangling", 0, HOT, "The other end, left hanging", 14, 300, {11: 150})
    s.icon(38, 1.8, "string_bubbles", 0, LINE_UP, "Two bubbles, one wave", 14, 300, {11: 160})
    s.icon(39, 0.8, "string_maze", 0, HOT, "A thread into a maze", 14, 290, {11: 140})
    s.icon(39, 3.4, "tin_ringing", 1, LINE_UP, "It rings", 15, 300, {11: 200})
    s.icon(40, 2.2, "tin_on_the_sill", 1, LINE_UP, "The moon has moved on", 15, 300, {11: 130})
    s.icon(41, 1.2, "tin_dangling", 1, HOT, "Still hanging", 16, 300, {11: 160})
    s.run(41, 3.3, "held_note", "One note held: one string, shaking", [m.spec(m.LINE, color=(CY, W)[i % 2], wave=(140, 190)[i % 2], vmove=(140, 0)[i % 2]) for i in range(2)], 2)
    s.rise(42, 1.4, 3.4, lambda i: m.spec(*((m.LINE, "lines"), (m.SINE, "arcs"), (m.ZIGZAG, "lines"))[min(2, i // 2)], color=(CY, W)[i % 2], wave=(150, 230)[i % 2], size=min(120, 20 * i), hmove=230), "RISER: the string shakes harder, and stops", 0.9)
    s.title(43, 17)


def _verse_one(s: Score) -> None:
    """Bars 44-59: drop 2, the Hindi verse. Cyan; a picture for each half of a line, the riff between."""
    s.drop(44, [m.spec(m.STAR8, color=CY, rotate=244), m.spec(m.RING, "arcs", color=W, size=40, hmove=228), m.spec(m.STAR12, color=CY, rotate=232), m.spec(m.X, color=W, rotate=246), m.spec(m.SAW_RING, "arcs", color=CY, rotate=248),
                m.spec(m.WEDGES, color=R, rotate=230, zoom=200), m.spec(m.STAR8, color=W, rotate=248)], "DROP 2: the night opens")
    s.icon(44, 2.6, "string_street", 1, LINE_UP, "The street at night, a string from window to window", 18, 300, {8: 206})
    s.icon(45, 1.4, "tin_alone", 1, LINE_UP, "Alone, looking up", 18, 290, {8: 202}, "posts")
    s.beams(45, 3, "waveforms", CY, W, 2.9, 0)
    s.icon(46, 1.8, "string_bubbles", 1, LINE_UP, "The talk gets in a tangle", 19, 300, {11: 228}, "strings")
    s.icon(47, 0.8, "string_maze", 1, ("red", "cyan", "white"), "The riddle solved: the thread reaches the middle", 19, 290, {8: 209})
    s.beams(47, 2.5, "in_a_tangle", CY, W, 2.7, 0)
    s.icon(48, 1.3, "tin_thought", 0, LINE_UP, "Thinking of the other one", 20, 300, {8: 204})
    s.icon(49, 0.4, "string_footsteps", 0, ("cyan", "white", "red"), "Feet wandering off along the string", 20, 295, {8: 206}, "posts")
    s.beams(49, 2, "plucks", CY, W, 2.6, 0)
    s.icon(50, 0.6, "painted_palms", 0, ("white", "cyan", "red"), "Two open palms, painted", 21, 300, {11: 218})
    s.icon(50, 3.4, "string_moon", 0, ("red", "cyan", "white"), "The moon on a string", 22, 300, {8: 200})
    s.title(51)
    s.beams(52, 0, "webbing", CY, W, 2.4, 1)
    s.icon(52, 2.6, "tin_boat", 0, ("red", "cyan", "white"), "Alone in a paper boat", 23, 300, {11: 228})
    s.beams(53, 0.8, "skipping_rope", CY, W, 3.2, 1)
    s.icon(54, 0.2, "string_riddle", 0, LINE_UP, "The riddle: a knot", 24, 290, {8: 209})
    s.icon(54, 3.0, "string_riddle", 1, LINE_UP, "It comes undone", 24, 300, {8: 212}, "corners")
    s.beams(55, 0.8, "cats_cradle", W, CY, 3.2, 1)
    s.icon(56, 0.4, "tin_kite", 0, LINE_UP, "Thoughts on a long string", 25, 300, {8: 204})
    s.icon(56, 3.2, "shared_lace", 0, LINE_UP, "Two shoes, one lace", 25, 300, {8: 206})
    s.icon(57, 2.3, "string_snip", 0, HOT, "Scissors", 26, 290, {11: 178})
    s.icon(58, 0.2, "string_snip", 1, HOT, "Snip: the word is cut short, and so is the string", 26, 300, {11: 218})
    s.rise(58, 2, 2.7, lambda i: m.spec((m.SHARDS, m.DIAG, m.STAR4)[i % 3], color=(R, W, CY)[i % 3], rotate=(64 - 11 * i) % 65, zoom=210, hmove=(0, 235)[i % 2]), "RISER: loose ends, flying", 0.8, 0.2, 0.1)
    s.title(59, None)


def _where(s: Score) -> None:
    """Bars 60-67: drop 3. Red: the call, the question, looking for the end of the string."""
    s.drop(60, [m.spec(m.STAR12, color=R, rotate=246), m.spec(m.SHARDS, color=W, rotate=230), m.spec(m.ZIGZAG, color=R, hmove=245), m.spec(m.STAR8, color=W, rotate=242), m.spec(m.SUN, "arcs", color=R, rotate=248),
                m.spec(m.X, color=CY, rotate=240, zoom=205), m.spec(m.STAR12, color=W, rotate=236)], "DROP 3: ringing, ringing")
    s.icon(60, 2.2, "tin_ringing", 0, LINE_UP, "The red can rings and rings", 27, 300, {11: 232}, word=True)
    s.beams(61, 0, "down_the_wire", R, W, 2, 2)
    s.icon(61, 2.4, "string_route", 1, ("red", "cyan", "white"), "A map, and the string for a route", 28, 300, {8: 206}, word=True)
    s.beams(62, 0.4, "mouthpiece", W, R, 2, 2)
    s.icon(62, 3, "string_lens", 0, LINE_UP, "Following it with a magnifying glass", 28, 300, {8: 206}, "strings")
    s.beams(63, 0.8, "switchboard", R, W, 2, 1)
    s.icon(63, 3.2, "string_street", 0, LINE_UP, "The street at night, both windows dark", 29, 300, {11: 232}, word=True)
    s.beams(64, 1.2, "waveforms", R, W, 2.8, 0)
    s.icon(65, 0, "tin_walker", 0, LINE_UP, "Off after the string", 29, 290, {8: 204}, "posts")
    s.icon(65, 2.8, "string_door", 0, ("red", "cyan", "white"), "It goes out through a door", 30, 300, {8: 206}, "posts")
    s.beams(66, 0.4, "call_and_answer", R, W, 2, 0)
    s.logo(66, 2.4, "knot_viewfinder", ("white", "red"), {8: 212})
    s.titles = 6
    s.title(67, None)


WEB = [((-E, -E), (E, E)), ((E, -E), (-E, E)), ((-E, 0), (E, 0)), ((0, -E), (0, E)), ((-E, -E), (0, E)), ((E, -E), (0, E)), ((-E, E), (0, -E)), ((E, E), (0, -E)),
       ((-E, 0), (E, E)), ((-E, 0), (E, -E)), ((E, 0), (-E, E)), ((E, 0), (-E, -E))]


def _web(s: Score) -> None:
    """Bars 68-79: the long build. A flash of lightning on the line, then a web pulled across the room, a few threads more each time; then it shakes itself to bits."""
    s.threads(68, 0.4, WEB[:1], ("red",), "one thread across the room", {8: 160}, 31)
    s.haze(68, 2.4, "fan_swing", ("red", "white"), "it swings", 31, {8: 175})
    s.builtin(69, 2.0)
    s.threads(71, 0, WEB[:2], ("red", "white"), "two threads", {8: 165})
    s.icon(71, 3, "tin_telephone", 4, LINE_UP, "The call, sharper: a saw on the string", 33, 330, {11: 180})
    s.threads(72, 1, WEB[:4], ("red", "white"), "four threads", {8: 170}, 33)
    s.haze(72, 3, "gateway", ("cyan", "white"), "a way through", 33)
    s.threads(73, 1.2, WEB[:6], ("red", "cyan", "white"), "six threads", {8: 175}, 34)
    s.threads(73, 3.4, WEB[:9], ("red", "cyan", "white"), "nine threads", {8: 182}, 34)
    step = lambda shapes, hues: lambda i: m.spec(shapes[i % len(shapes)], color=hues[i % len(hues)], rotate=(64 - 6 * i) % 65, zoom=205, hmove=(0, 225)[i % 2])
    s.rise(74, 1.2, 4, step((m.X, m.CROSS), (R, W)), "RISER: the web, knotted on every beat", start=0.4, end=0.3)
    s.rise(75, 1.2, 4, step((m.STAR8, m.X, m.STAR4), (CY, W)), "RISER: more of it, faster", start=0.3, end=0.2)
    s.rise(76, 1.2, 3.8, step((m.STAR12, m.WEDGES), (W, R, CY)), "RISER: faster", start=0.2, end=0.2, between=lambda i: m.spec(m.OCTAGON, color=(R, CY)[i % 2], size=(160, 110, 60, 0)[i % 4], rotate=240))
    s.rise(77, 2, 5, lambda i: m.spec((m.STAR12, m.SHARDS, m.STAR8)[i % 3], color=(W, R, CY)[i % 3], rotate=(248, 170)[i % 2], zoom=220), "RISER: it shakes itself to bits, and stops", 1.4, 0.2, 0.1)
    s.title(79, 35)


def _verse_two(s: Score) -> None:
    """Bars 80-95: drop 4. Two bars of only bass and voice, then the drums. White; the verse again, and everything in it comes out better."""
    s.drop(80, [m.spec(m.LINE, color=W, wave=220, rotate=236), m.spec(m.LINE, color=R, rotate=222), m.spec(m.X, color=W, rotate=234), m.spec(m.LINE, color=CY, wave=235, rotate=242), m.spec(m.X, color=R, rotate=226),
                m.spec(m.LINE, color=W, rotate=246), m.spec(m.CROSS, color=CY, rotate=240)], "DROP 4: only the string and the bass")
    s.icon(80, 2.4, "tin_night_light", 0, ("white", "red", "cyan"), "A can with holes in it, for a lantern", 36, 290, {8: 202})
    s.icon(81, 1.0, "tin_boat", 1, ("red", "cyan", "white"), "Still rowing, not so far out", 36, 300, {11: 198})
    s.play(82, 0, groove(*webbing(W, R, 0), 82, 0, 2.2), "DROP 4: and the drums", "drop")
    s.icon(82, 2.4, "tin_cat_cradle", 0, LINE_UP, "A game with the string, for two", 37, 310, {11: 228}, "strings")
    s.icon(83, 1.2, "tin_cat_cradle", 1, LINE_UP, "The figure changes: solved", 37, 310, {11: 232}, "posts")
    s.beams(83, 2.8, "cats_cradle", W, CY, 2.6, 2)
    s.icon(84, 1.6, "string_in_the_head", 0, ("red", "white", "cyan"), "A head wound up with string", 38, 290, {8: 206})
    s.icon(85, 0.6, "shared_lace", 1, LINE_UP, "Two shoes on one lace, dancing", 38, 300, {8: 214})
    s.beams(85, 2.2, "skipping_rope", W, R, 2.4, 2)
    s.icon(86, 0.6, "painted_marigold", 1, ("white", "cyan", "red"), "A marigold for the wedding", 39, 290, {6: 197})
    s.icon(86, 3.4, "string_moon", 1, ("red", "white", "cyan"), "The moon let down for a swing", 40, 300, {8: 206})
    s.beams(87, 1, "plucks", W, CY, 3, 2)
    s.icon(88, 0.2, "tin_mouthpiece", 1, ("red", "cyan", "white"), "A mouth, wide, at the red can", 41, 300, {8: 204}, "strings")
    s.beams(88, 2, "mouthpiece", R, W, 2, 0)
    s.icon(89, 0.6, "tin_listener", 0, ("white", "cyan", "white"), "An ear to it", 41, 300, {8: 204}, "posts")
    s.beams(89, 2.4, "waveforms", W, R, 2, 1)
    s.icon(90, 0.8, "tin_telephone", 3, LINE_UP, "An answer: a square wave", 42, 330, {11: 232}, "strings")
    s.beams(90, 2.4, "call_and_answer", CY, R, 2, 2)
    s.icon(91, 0.8, "tin_pyramid", 1, LINE_UP, "Down come the cans", 42, 300, {6: 215})
    s.logo(91, 3.4, "knot_target", ("white", "red"), {8: 214})
    s.beams(92, 1, "spinning_lids", W, R, 2.4, 1)
    s.icon(92, 3.4, "string_in_the_head", 1, ("red", "white", "cyan"), "The end is found, and pulled", 43, 290, {8: 209})
    s.icon(93, 2.2, "string_bow_tied", 0, LINE_UP, "The two ends cross", 43, 300, {8: 206}, "corners")
    s.icon(94, 0.4, "string_bow_tied", 1, LINE_UP, "Tied, for good", 44, 300, {8: 212})
    s.beams(94, 2, "in_a_tangle", R, CY, 2.5, 1)
    s.titles = 9
    s.title(95, None)


def _two_beams(s: Score) -> None:
    """Bars 96-105: no drums. Two beams find each other; she says her name; the cans shake hands."""
    s.threads(96, 0, [((-E, -E), (-140, E))], ("red",), "a red beam on one side", {11: 150}, 45)
    s.threads(96, 2, [((-E, -E), (-140, E)), ((E, -E), (140, E))], ("red", "cyan"), "a cyan one on the other", {11: 160}, 45)
    s.haze(97, 0, "searchlights", ("red", "cyan"), "they look about", 45, {8: 172})
    s.haze(97, 2.4, "scissor_planes", ("red", "cyan"), "they pass", 46)
    s.haze(98, 0.6, "corkscrew", ("cyan", "white"), "round and round", 46)
    s.haze(98, 3, "sunburst_breathe", ("cyan", "white"), "warmer", 46)
    s.threads(99, 1, [((-E, -E), (60, 0)), ((E, -E), (-60, 0)), ((-E, E), (60, 0)), ((E, E), (-60, 0))], ("red", "cyan"), "nearer: four beams, almost touching", {8: 165})
    s.haze(99, 3, "breathing_cone", ("red", "white"), "the call, a cone of it", 47)
    s.haze(100, 1.4, "beam_vortex", ("red", "cyan"), "they turn together", 47)
    s.haze(100, 3.6, "helix_storm", ("red", "cyan"), "two threads, twisted into one", 47)
    s.threads(101, 2, [((-E, -E), (E, E)), ((E, -E), (-E, E))], ("red", "cyan"), "they cross: found", {8: 160}, 48)
    s.run(102, 0, "one_string", "Haze: one string between them, held as long as the note", [m.spec(m.LINE, color=(W, CY, W, R)[i % 4], wave=(150, 0, 200, 0)[i % 4], vmove=(150, 0)[i % 2]) for i in range(4)], 4)
    s.rise(103, 0, 1, lambda i: m.spec(m.LINE, color=W, wave=140), "Haze: the note lets go", 1.6, 0.4, 0.2)
    tag = [_rect(330, 190), [[-330, 96], [330, 96]], [[-40, 190], [-40, 250], [40, 250], [40, 190]]]
    s.pic(103, 2.4, f"Credit: {CREDITS[3]} on a name tag, as she says it", plain(CREDITS[3], ("white",), 190, 280, 60, 0, -46) + _lines(tag, "cyan") + _lines([_sine(-120, 120, 142, 20, 2, 12)], "red"), {11: 115}, 49, "credit", CREDITS[3])
    s.icon(104, 2.0, "tin_hello", 0, LINE_UP, "The cans shake hands", 49, 300, {11: 120})
    s.dark(bar(104, 3.9), "dark, for the last time she says it")
    s.titles = 8
    s.title(105, None)


def _party_time(s: Score) -> None:
    """Bars 106-113: the peak and the only rainbow: everybody is on the line."""
    s.rainbow = True
    c = m.RAINBOW
    s.drop(106, [m.spec(m.STAR12, color=c[0], rotate=248), m.spec(m.PETALS, "arcs", color=c[1], rotate=234), m.spec(m.WEDGES, color=c[2], rotate=240, zoom=210), m.spec(m.SUN, "arcs", color=c[3], rotate=250), m.spec(m.STAR8, color=c[4], rotate=246),
                 m.spec(m.SAW_RING, "arcs", color=c[5], rotate=250), m.spec(m.STAR12, color=c[6], rotate=244)], "DROP 5: every line open at once")
    s.beams(107, 0, "webbing", W, W, 2, 0)
    s.icon(107, 2.2, "tin_party_line", 0, SIX, "Six cans, everybody tied to everybody", 50, 310, {6: 230})
    s.beams(108, 0, "spinning_lids", W, W, 2, 1)
    s.icon(108, 2.2, "tin_hop", 2, SIX, "Up they go", None, 310, {8: 229})
    s.beams(109, 0, "waveforms", W, W, 2, 1)
    s.icon(109, 2.2, "string_exchange", 1, SIX, "The exchange, every cord in", 51, 290, {8: 229}, "posts")
    s.builtin(110, 0.0)
    s.beams(111, 1, "cats_cradle", W, W, 3, 1)
    s.icon(111, 3.4, "tin_hello", 1, SIX, "They jump for it", 52, 310, {8: 224})
    s.beams(112, 1, "switchboard", W, W, 1.6, 2)
    s.logo(112, 2.8, "knot_rainbow", SIX[:2], {8: 230})
    s.titles = 10
    s.title(113, 53)


def _hanging_up(s: Score) -> None:
    """Bars 114-121: a can for each of the makers, the title between them; a heart; dark."""
    s.rainbow = False

    def credit(n: int, i: int, color: str, tin: str) -> None:
        shell = [_arc(0, 190, 326, 54, 0, 360, 12), [[-326, 190], [-326, -150], [-150, -210], [150, -210], [326, -150], [326, 190]]]
        s.pic(n, 2.5, f"Credit: {CREDITS[i]} on a can", plain(CREDITS[i], (color,), 180, 280, 60, 0, -10) + _lines(shell, tin), {11: 130}, None, "credit", CREDITS[i], least=0.8)

    s.beams(114, 0, "webbing", R, W, 2.4, 2)
    credit(114, 0, "white", "red")
    s.title(115, 54)
    s.beams(116, 0, "plucks", CY, W, 2.4, 1)
    credit(116, 1, "white", "cyan")
    s.title(117, 55)
    s.beams(118, 0, "waveforms", R, CY, 2.4, 2)
    credit(118, 2, "red", "white")
    s.title(119, 56)
    s.logo(120, 0.6, "knot_halo", ("white", "cyan"), {8: 165})
    s.icon(120, 3.4, "string_heart_line", 0, LINE_UP, "Side by side, and the string stands up in a heart", None, 320, {11: 120})
    s.dark(bar(END), "dark: they hang up")


PARTS = (_making, _line_works, _calling, _window, _verse_one, _where, _web, _verse_two, _two_beams, _party_time, _hanging_up)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 8) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    page = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
