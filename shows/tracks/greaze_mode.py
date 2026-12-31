"""Greaze Mode, Skepta with Nafe Smallz: one night in a garage where the spilt oil gets up and does the work.

    .venv/bin/python -m shows.tracks.greaze_mode             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.greaze_mode --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.greaze_mode --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.greaze_mode --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/greaze-mode.mp3, 168.400 s decoded, the row's own length)
  Tempo    Combs over the kick, the clap and the hats all peak at 150.00: that is the eighth note. The clap and the rhymes make it 75.00 BPM,
           a bar every 3.2 s. The beat is a programmed loop: the low end of one bar repeats in the next to the third figure.
  Bar one  0.000 s, so bar n starts at 3.2 n. The first kick of bars 4, 12, 16, 24, 36, 40 and 44 starts 0-8 ms after that line.
  Drums    One pattern, one bar long. Kicks on beats 0, .75, 1.5, 2.5, 3.25, 3.75; claps on 1, 2.25 and 3. That is GROOVE, and the lists
           here change on those hits. What changes from section to section is who plays: see the table.
  Voice    Read off spectrograms with the loop taken away. In verse 1 and the guest's verse the rhyme falls on beat 0 or beat 2; in verse 3
           it falls on beat 3, on the clap, sixteen bars running, with a smaller one near beat 1. The pictures land there.
           Not certain: the hook (the voice sits under the synth: half a beat either way) and any word inside a rapped line.

  bars     what is heard                         what is seen
  0-3      a synth; hats from bar 2              The shutter goes up on a car with a flat. An oil can drips, and the drip opens its eyes. RISER (a ratchet)
  4-11     verse 1: kick and clap, no bass       DROP. The job comes in. VIOLET AND AMBER: a piggy bank on wheels, a safe with an alloy for a dial, spilt nuts,
                                                 one more tyre, door number 20, a tour van, the drip flexing, light through the roof, the title, a cross grille
  12-15    hook: the bass comes in               DROP. The lift, one step up: the drip on its back under the car. A snowflake wheel, a pine air freshener, a burnout
  16-23    guest verse, bass and drums           HAZE ONLY: the workshop fills with smoke. A low ceiling, heavy eyelids, a ring of posts, one lamp; two alignment
                                                 lasers come true; a spirit level finds its level; stairs; and a tick as big as the wall
  24-27    hook                                  DROP. The lift, two steps up. A frozen car, the drive-mode switch, leaves (built-in), smoke rings
  28-35    verse 3, the bass out again           WHITE JOINS: test day. A foot pump, a car in orbit, a kicked tyre, a daydream, an exhaust test, a time clock, pistons,
                                                 sparks off the grinder, a pedal car, an open boot, the A-Knot for a target, a roundabout, eyes in the mirror
  36-39    the kick drops out, bass alone        a city (built-in), a winged wheel, a drag car's parachute, fluffy dice, the camera, a palm on a pump, soup
  40-43    kick and bass together                RACE NIGHT: full beam, a wheel on a plinth, a handbrake stop, a car that hops, a hubcap for a mirror ball, a tool chest
                                                 that sings from its drawers
  44-47    the last hook                         PEAK, THE ONLY RAINBOW: oil on water. Light hits the slick and every colour in it comes out; the lift goes through the roof
  48-51    synth and hats                        tail lights; the drip waves; two number plates for the credits; the shutter comes down; one last drop

THE LEAD is the drip: a drop of oil with a face and a pair of legs. It falls out of the can in bar 2, does the whole job and waves the car off.
THE MOTIF is the lift and the slick under it: each hook the car is a step higher and the puddle a ring wider. It is why the rainbow waits: spilt
oil is violet and amber until light hits it square, and that happens once.
THE TITLE is printed five ways: dripping, round a tyre's sidewall, on the drive-mode switch, in the colours of the slick, on the shutter.
COLOUR: violet is oil, amber is the lamp, white is chrome, red only for tail lights and warnings. Three at most, but for PEAK to CALM.
TYPE: Futural, upright and wide. Its frames only ever bend: a word that turns reads backwards.
HAZE as well as bars 16-23: the seed gave the drops at 4 and 24 a sweep each, a fan of lamplight in bar 9 and two crossing planes in bar 27.
WORDS: the page is optional, read at runtime; WORDS lets two plain words through by digest. Pictures and times are the same without it.
The song's talk of girls, smoking and threats gets a workshop's things instead: a heart on a key ring, exhausts and burnouts, two lasers and a level.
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

TITLE = "Greaze Mode"
ARTIST = "Skepta, Nafe Smallz"
AUDIO = "music/greaze-mode.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "greaze-mode-lyrics.txt"
DURATION = 168.4

BPM = 75.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 52                                      # the loop stops on this bar line; a tail rings for two seconds
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "shutter up"), (4, "verse 1: the job"), (12, "hook 1: lift"), (16, "guest verse: haze"), (24, "hook 2: lift"), (28, "verse 3: test day"),
            (36, "bass alone"), (40, "race night"), (44, "hook 3: RAINBOW"), (48, "shutter down"))
DROPS = (4, 12, 24, 44)                       # out of the dark
SLAMS = (16, 28, 40)                          # the drums or the bass change and the voice runs straight over: a new list on the bar line, no dark
PEAK, CALM = 44, 48                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random(TITLE)
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(26, 0.8): ("prog:animation_a:27", 4.2), (36, 0.3): ("prog:animation_b:1", 4.4)}      # (bar, beat): (blowing leaves / a city, how many beats)
WORD, MODE = "GREAZE", "MODE"
MAKER, GUEST = "SKEPTA", "NAFE SMALLZ"
SIX = ("purple", "red", "yellow", "green", "cyan", "blue")

OIL, LAMP, CHROME, WARN = ("purple", "yellow", "white"), ("yellow", "purple", "white"), ("white", "yellow", "purple"), ("yellow", "red", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  race night' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song; and the beat its rhyme falls on ------------------

ONSETS = ((3, 3.0), (4, 1.0), (4, 3.2), (5, 1.0), (5, 2.7), (6, 1.4), (6, 2.9), (7, 0.9), (7, 2.5), (8, 1.25), (9, 1.4), (10, 1.5), (11, 1.0),
          (12, 1.5), (12, 2.5), (13, 0.5), (14, 0.5), (15, 0.5),
          (15, 3.5), (16, 1.5), (17, 1.5), (18, 1.5), (19, 1.4), (20, 0.25), (20, 3.5), (21, 3.0), (22, 3.2), (23, 3.2),
          (24, 2.5), (25, 0.5), (26, 0.5), (27, 0.5),
          (27, 3.5), (28, 0.4), (28, 2.4), (29, 0.25), (29, 3.5), (30, 1.5), (31, 0.2), (31, 3.5), (32, 3.5), (33, 3.5), (34, 3.5), (35, 1.5), (35, 3.5),
          (36, 1.5), (36, 3.5), (37, 1.5), (37, 3.5), (38, 1.5), (38, 3.5), (39, 1.5), (39, 3.5), (40, 3.5), (41, 3.5), (42, 3.5),
          (43, 3.5), (44, 2.5), (45, 0.5), (46, 0.5), (47, 0.5))
TITLED = 9                                    # the line that ends on the title's own first word, on the bar line of bar 9

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {2: (5, "8b3369944dd2"), 34: (7, "cb5815fe5c3c")}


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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _puff(x: float, y: float, r: float) -> list:
    """A little cloud."""
    return [[x + r * a, y + r * b] for a, b in ((-0.9, -0.5), (-1.15, -0.1), (-0.85, 0.3), (-0.5, 0.3), (-0.3, 0.8), (0.25, 0.85), (0.5, 0.4), (0.95, 0.35), (1.15, -0.1), (0.85, -0.5), (-0.9, -0.5))]


ARMS = {"down": ((-30, 0), (-46, -14), (-42, -30)), "up": ((-30, 4), (-54, 22), (-50, 50)), "flex": ((-30, 4), (-62, 2), (-56, 36), (-40, 26)), "out": ((-30, 0), (-52, 2), (-76, 8)), "hip": ((-30, 4), (-54, -8), (-30, -24))}
LEGS = {"stand": ((-12, -46), (-16, -74), (-30, -74)), "step": ((-12, -46), (-30, -62), (-44, -56)), "bent": ((-12, -46), (-34, -58), (-24, -78), (-38, -78))}


def _drip(x: float = 0, y: float = 0, s: float = 1.0, left: str = "down", right: str = "down", legs: tuple = ("stand", "stand"), eyes: str = "open", turn: float = 0, role: int = 0, face: int = 1) -> list:
    """The lead: a drop of oil with a face, two arms and two legs, 100 high and 60 wide at s = 1."""
    out = [(role, [[4, 76], [-10, 40], [-31, 8], [-34, -20], [-20, -42], [0, -48], [20, -42], [34, -20], [31, 8], [14, 40], [4, 76]])]
    if eyes == "open":
        out += [(face, [[-12, 8], [-12, -4]]), (face, [[12, 8], [12, -4]])]
    elif eyes == "shut":
        out += [(face, [[-18, 2], [-7, 2]]), (face, [[7, 2], [18, 2]])]
    elif eyes == "shades":
        out += [(face, [[-30, 10], [30, 10], [24, -4], [8, -4], [2, 10], [-4, -4], [-20, -4], [-26, 10]])]
    elif eyes == "wide":
        out += [(face, _arc(-12, 3, 8, 9, 0, 360, 5)), (face, _arc(12, 3, 8, 9, 0, 360, 5))]
    out.append((face, [[-11, -18], [-4, -25], [4, -25], [11, -18]] if eyes != "wide" else [[-7, -24], [7, -24]]))
    for side, arm, leg in ((1, left, legs[0]), (-1, right, legs[1])):
        out += [(role, [[side * a, b] for a, b in ARMS[arm]]), (role, [[side * a, b] for a, b in LEGS[leg]])]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _car(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, wheels: int = 8, flat: bool = False) -> list:
    """The car: a small square hatchback, its nose to the right, two hundred long at s = 1."""
    out = [(0, [[-96, -18], [-98, 8], [-90, 28], [-70, 34], [-56, 62], [24, 62], [54, 32], [92, 22], [98, 2], [96, -18], [74, -18], [66, -2], [44, -2], [36, -18], [-36, -18], [-44, -2], [-66, -2], [-74, -18], [-96, -18]]),
           (1, [[-60, 34], [-48, 55], [20, 55], [42, 33], [-60, 34]]), (1, [[-14, 55], [-14, 34]])]
    if wheels:
        out += [(1, _arc(-55, -20, 17, 17, 0, 360, wheels)), (1, _arc(55, -20, 17, 17, 0, 360, wheels) if not flat else [[40, -28], [40, -10], [50, -3], [62, -3], [71, -12], [70, -28], [78, -36], [32, -36], [40, -28]])]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _minicar(x: float, y: float, s: float, turn: float = 0) -> list:
    """The same car, small and far away."""
    out = [(0, [[-96, -18], [-96, 28], [-70, 34], [-56, 62], [24, 62], [54, 32], [98, 20], [96, -18], [-96, -18]]), (1, [[-54, 34], [-44, 52], [18, 52], [36, 33], [-54, 34]]), (1, _arc(-52, -22, 21, 21, 0, 360, 5)), (1, _arc(54, -22, 21, 21, 0, 360, 5))]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _wheel(x: float, y: float, r: float, spokes: int = 5, turn: float = 0, n: int = 12) -> list:
    return [(0, _arc(x, y, r, r, 0, 360, n)), (1, _arc(x, y, r * 0.66, r * 0.66, 0, 360, max(8, n - 3))), *[(1, _ray(x, y, turn + 360 * i / spokes, r * 0.16, r * 0.62)) for i in range(spokes)]]


def _shutter(k: int = 0) -> list:
    """The garage's roller shutter: 0 a slit of light under it, 1 half way up, two wheels showing, 2 right up, the car there on a flat."""
    k %= 3
    foot = (-66, 4, 66)[k]
    slats = [y for y in (74, 50, 26, 2, -22, -46) if y > foot + 8]
    out = [(0, [[-98, -92], [-98, 92], [98, 92], [98, -92]]), *[(0, [[-88, y], [88, y]][::1 if i % 2 else -1]) for i, y in enumerate(slats)], (1, [[-88, foot], [88, foot]])]
    if k == 0:
        return out + [(1, [[-88, -88], [88, -88]]), *[(1, _ray(x, -74, 270 + x * 0.5, 0, 14)) for x in (-60, -20, 20, 60)]]
    if k == 1:
        return out + [(2, _arc(s * 46, -64, 22, 22, 0, 360, 8)) for s in (-1, 1)] + [(2, [[-80, -62], [-72, -30], [72, -30], [80, -62]]), (1, [[-88, -90], [88, -90]])]
    return out + [(2 if r else 1, s) for r, s in _car(0, -42, 0.82, 0, 6, True)]


def _oilcan(k: int = 0) -> list:
    """An oil can with a long spout: 0 a drop hanging off it, 1 the drop falling, its eyes open."""
    k %= 2
    out = [(0, [[-92, -30], [-84, 26], [-36, 26], [-28, -30], [-92, -30]]), (0, [[-70, 26], [-66, 42], [-54, 42], [-50, 26]]), (0, [[-34, 0], [44, 64], [50, 58], [-32, -18]]), (0, [[-90, -4], [-104, 16], [-98, 34], [-84, 24]]),
           (2, [[-82, -8], [-38, -8]])]
    x, y, s = ((50, 26, 0.3), (50, -34, 0.62))[k]
    drop = [[4, 76], [-10, 40], [-31, 8], [-34, -20], [-20, -42], [0, -48], [20, -42], [34, -20], [31, 8], [14, 40], [4, 76]]
    out += [(1, [[x + s * a, y + s * b] for a, b in drop])]
    if k:
        out += [(2, [[x + a, y + 5], [x + a, y - 5]]) for a in (-8, 8)] + [(2, [[x - 7, y - 13], [x, y - 17], [x + 7, y - 13]]), (1, [[34, 46], [34, 30]]), (1, [[66, 46], [66, 30]])]
    return out + [(1, _arc(50, -88, 34 + 10 * k, 7, 0, 360, 8))]


def _piggy(k: int = 0) -> list:
    """A piggy bank on four car wheels; on the second step it goes over a bump and a coin jumps out."""
    k %= 2
    y = 6 * k
    out = [(0, [[-72, -20 + y], [-80, 14 + y], [-58, 46 + y], [-10, 56 + y], [36, 46 + y], [46, 62 + y], [58, 38 + y], [70, 18 + y], [92, 14 + y], [92, -10 + y], [68, -20 + y], [50, -36 + y], [-52, -36 + y], [-72, -20 + y]]), (0, [[-78, 18 + y], [-96, 26 + y], [-90, 38 + y]]),
           (2, [[50, 22 + y], [50, 14 + y]]), (1, [[-26, 50 + y], [10, 52 + y]]), (2, [[78, 6 + y], [78, -2 + y]]), (2, [[86, 6 + y], [86, -2 + y]])]
    out += [(1, _arc(x, -54, 21, 21, 0, 360, 9)) for x in (-38, 36)] + [(1, _arc(x, -54, 6, 6, 0, 360, 4)) for x in (-38, 36)]
    return out + [(2, _arc(-8, (74, 88)[k], 13, 13, 0, 360, 8)), (0, [[-100, -78], [-20, -78], [0, -78 + 14 * k], [20, -78], [100, -78]])]


def _strongbox(k: int = 0) -> list:
    """A safe whose dial is an alloy wheel: 0 shut, 1 the wheel turned and the door open a hand's width, light in it."""
    k %= 2
    out = [(0, _rect(84, 80, 0, 6)), (0, [[-60, -74], [-60, -92], [-40, -92], [-40, -74]]), (0, [[40, -74], [40, -92], [60, -92], [60, -74]])]
    if not k:
        return out + [(2, _rect(66, 62, 0, 6)), *_all(_wheel(0, 6, 38, 5, 90, 11)), (2, [[58, 40], [74, 40]]), (2, [[58, -28], [74, -28]])]
    return out + [(2, [[-66, 68], [44, 52], [44, -44], [-66, -56], [-66, 68]]), *_all(_wheel(-10, 5, 34, 5, 126, 10)), *[(1, [[54, y], [76, y * 1.25 + 2]]) for y in (46, 18, -10, -38)]]


def _nut(x: float, y: float, r: float, turn: float = 0) -> list:
    return [(0, _arc(x, y, r, r, turn, turn + 360, 6)), (1, _arc(x, y, r * 0.45, r * 0.45, 0, 360, 6))]


def _spill(k: int = 0) -> list:
    """A tin of wheel nuts tipped over, the nuts bouncing across the floor."""
    k %= 2
    tin = _all([(2, [[-26, -36], [-26, 36], [26, 36], [26, -36], [-26, -36]]), (2, _arc(0, 36, 26, 8, 0, 360, 6))], turn=-68 - 12 * k, dx=-62, dy=-10)
    at = ((-8, -40, 15, 10), (28, -4, 17, 40), (56, -58, 15, 0), (84, -20, 14, 20)) if not k else ((-6, -58, 15, 40), (30, -34, 17, 10), (62, 6, 16, 30), (86, -56, 14, 50))
    return tin + [p for n in at for p in _nut(*n)] + [(2, [[-100, -78], [100, -78]])]


def _tyres(k: int = 0) -> list:
    """A stack of tyres: 0 three of them, 1 a fourth going on, the drip sitting on the top."""
    k %= 2
    out = []
    for i in range(3 + k):
        y = -78 + 34 * i
        out += [(0, [[-58, y - 10], [-64, y], [-58, y + 12], [58, y + 12], [64, y], [58, y - 10], [-58, y - 10]])]
    top = -78 + 34 * (2 + k) + 14
    if not k:
        return out + [(1, _arc(0, 4 + top, 42, 9, 0, 360, 9)), (0, _all([(0, _arc(0, 0, 58, 16, 0, 360, 11))], turn=12, dx=6, dy=top + 52)[0][1]), (1, [[-70, top + 42], [-70, top + 24]]), (1, [[76, top + 60], [76, top + 42]])]
    return out + [(2 if r else 1, s) for r, s in _drip(0, top + 26, 0.52, "up", "up", ("bent", "bent"))]


def _twenty(k: int = 0) -> list:
    """A racing number on a car door: 20."""
    a = 4 * (k % 2)
    return [(0, [[-92, -72], [-96, 8], [-52, 82], [84, 82], [92, 8], [86, -72], [-92, -72]]), (0, [[-78, 14], [-44, 70], [72, 70], [78, 14], [-78, 14]]), (0, [[58, 2], [78, 2]]), (1, _arc(-4, -30, 38 + a, 36 + a, 0, 360, 14)),
            (2, [[-30, -20], [-24, -10], [-12, -10], [-8, -20], [-30, -50], [-6, -50]]), (2, [[10, -10], [2, -20], [2, -40], [10, -50], [18, -50], [24, -40], [24, -20], [18, -10], [10, -10]])]


def _van(k: int = 0) -> list:
    """A van with its load strapped on the roof, the road running under it."""
    k %= 2
    y = 5 * k
    out = [(0, [[-94, -34 + y], [-94, 46 + y], [40, 46 + y], [66, 12 + y], [94, 4 + y], [96, -34 + y], [-94, -34 + y]]), (1, [[36, 38 + y], [56, 12 + y], [22, 12 + y], [22, 38 + y], [36, 38 + y]]), (2, _rect(24, 12, -58, 60 + y)), (2, _rect(18, 9, -10, 57 + y)),
           (1, _arc(-56, -38, 18, 18, 0, 360, 8)), (1, _arc(58, -38, 18, 18, 0, 360, 8)), (0, [[-94, 6 + y], [10, 6 + y], [22, -10 + y]])]
    return out + [(2, [[x, -80], [x + 30, -80]]) for x in ((-90, -30, 30) if k else (-70, -10, 50))]


def _flex(k: int = 0) -> list:
    """The drip shows its arms: one, then both, a spanner held up."""
    k %= 2
    spanner = [[-66, 40], [-66, 78], [-78, 90], [-74, 100], [-66, 90], [-54, 90], [-46, 100], [-42, 90], [-54, 78], [-54, 40]]
    out = _drip(0, -6, 1.02, "flex", "flex" if k else "hip", ("stand", "stand"), "open")
    return out + [(2, spanner)] + [(2, _ray(62, 30, d, 20, 34)) for d in ((20, 60, 100) if k else (20, 70))]


def _skylight(k: int = 0) -> list:
    """The drip under the roof light, arms up, the light coming down on it."""
    k %= 2
    return [(1, [[-52, 96], [52, 96], [40, 78], [-40, 78], [-52, 96]]), (1, [[0, 96], [0, 78]]), *[(1, [[x * 0.42, 72], [x, -88]]) for x in ((-96, -66, 66, 96) if k else (-84, -54, 54, 84))], *_drip(0, -18, 0.72, "up", "up", ("stand", "stand"), "shut" if not k else "open", face=2),
            (1, [[-100, -92], [100, -92]])]


def _cool(k: int = 0) -> list:
    """The drip in shades, a comb in one hand; then it leans the other way."""
    k %= 2
    comb = [(2, [[-84, 26], [-84, 40], [-44, 40], [-44, 26]]), *[(2, [[x, 40], [x, 26]]) for x in (-74, -64, -54)]]
    return _drip(0, -8, 1.05, "up", "out", ("stand", "step"), "shades", (9, -9)[k]) + _all(comb, turn=18 * (1 - k), dx=-4) + [(1, _ray(24, 74, d, 8, 24)) for d in (20, 70, 120)]


def _grille(k: int = 0) -> list:
    """The front of a cross car: its headlamps scowl; on the second step it bares its grille."""
    k %= 2
    out = [(0, [[-92, -40], [-96, 6], [-76, 26], [-50, 74], [50, 74], [76, 26], [96, 6], [92, -40], [-92, -40]]), (0, [[-66, 28], [-42, 64], [42, 64], [66, 28], [-66, 28]]), (0, [[-78, -40], [-78, -66], [-52, -66], [-52, -40]]), (0, [[78, -40], [78, -66], [52, -66], [52, -40]])]
    for s in (-1, 1):
        out += [(1, [[s * 86, 14], [s * 38, -4], [s * 46, -20], [s * 80, -14], [s * 86, 14]]), (1, [[s * 62, -2], [s * 60, -14]])]
    return out + ([(2, [[-30, -26], [-22, -12], [22, -12], [30, -26], [-30, -26]]), *[(2, [[x, -12], [x, -26]]) for x in (-12, 0, 12)]] if k else [(2, [[-28, -28], [-14, -18], [14, -18], [28, -28]]), (2, [[-20, 56], [20, 44]])])


def _pound(k: int = 0) -> list:
    """A wheel nut as big as a coin, a pound sign for its hole."""
    k %= 2
    return [(0, _arc(0, 0, 94, 94, 30 * k, 360 + 30 * k, 6)), (0, _arc(0, 0, 66, 66, 0, 360, 14)), (1, [[28, 26], [16, 42], [-6, 42], [-16, 26], [-12, -4], [-16, -34], [-26, -40], [28, -40]]), (1, [[-28, 0], [12, 0]])] + \
        [(2, _ray(0, 0, d + 30 * k, 76, 84)) for d in range(0, 360, 60)]


def _skid(k: int = 0) -> list:
    """The warning triangle for a slippery floor, a car sliding on it one way and then the other."""
    k %= 2
    s = (1, -1)[k]
    car = [(1, [[-26, -8], [-26, 6], [-14, 8], [-8, 22], [14, 22], [20, 8], [30, 6], [30, -8], [-26, -8]]), (1, _arc(-14, -10, 6, 6, 0, 360, 5)), (1, _arc(18, -10, 6, 6, 0, 360, 5))]
    tracks = [[s * (x + dx), y] for x, y in ((-22, -66), (-10, -58), (-22, -48), (-8, -38)) for dx in (0,)]
    return [(0, [[0, 92], [-98, -80], [98, -80], [0, 92]]), (0, [[0, 66], [-76, -68], [76, -68], [0, 66]]), *_all(car, scale=0.95, turn=s * 14, dy=-12), (2, tracks), (2, [[p[0] + 30, p[1]] for p in tracks])]


def _cog(x: float, y: float, r: float, teeth: int, turn: float) -> list:
    pts = []
    for i in range(teeth):
        for d, q in ((-0.28, 0.76), (-0.18, 1.0), (0.18, 1.0), (0.28, 0.76)):
            a = math.radians(turn) + 2 * math.pi * (i + d) / teeth
            pts.append([x + r * q * math.cos(a), y + r * q * math.sin(a)])
    return [*pts, pts[0]]


def _cogs(k: int = 0) -> list:
    """The crew: two cogs in mesh with faces, a tooth further round on the second step."""
    k %= 2
    out = [(0, _cog(-40, 20, 58, 7, 26 * k)), (1, _cog(54, -36, 46, 6, 30 - 30 * k))]
    for x, y, role in ((-40, 20, 1), (54, -36, 0)):
        out += [(role, [[x - 10, y + 12], [x - 10, y + 2]]), (role, [[x + 10, y + 12], [x + 10, y + 2]]), (role, [[x - 12, y - 10], [x, y - 17], [x + 12, y - 10]])]
    return out


def _keyring(k: int = 0) -> list:
    """A car key on a ring with a heart on it, swinging."""
    k %= 2
    heart = [(1, [[0, -34], [-30, 2], [-30, 18], [-16, 28], [0, 16], [16, 28], [30, 18], [30, 2], [0, -34]])]
    key = [(0, [[-20, 40], [-26, 6], [-16, -8], [16, -8], [26, 6], [20, 40], [-20, 40]]), (0, [[-7, -8], [-7, -74], [0, -84], [7, -74], [7, -60], [14, -54], [7, -46], [7, -8]]), (2, [[-10, 18], [10, 18]])]
    t = (16, -14)[k]
    return [(2, _arc(0, 62, 24, 24, 0, 360, 10)), *_all(key, turn=-t * 1.6, dx=-34 - t * 0.4, dy=-4), *_all(heart, scale=1.15, turn=t, dx=44 - t * 0.2, dy=-6), (2, [[12, 42], [42 - t * 0.2, 16]])]


def _snowwheel(k: int = 0) -> list:
    """A wheel with a snowflake for spokes, a twelfth of a turn on at the second step."""
    k %= 2
    out = [(0, _arc(0, 0, 96, 96, 0, 360, 16)), (0, _arc(0, 0, 74, 74, 0, 360, 13))]
    for i in range(6):
        a = 60 * i + 30 * k
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        out += [(1, [[0, 0], [66 * c, 66 * s]]), (2, [[40 * c - 18 * math.cos(math.radians(a + 60)) * -1, 40 * s + 18 * math.sin(math.radians(a + 60))], [40 * c, 40 * s], [40 * c + 18 * math.cos(math.radians(a - 60)), 40 * s + 18 * math.sin(math.radians(a - 60))]])]
    return out


def _freshener(k: int = 0) -> list:
    """The pine-tree air freshener on the mirror, swinging."""
    k %= 2
    tree = [(1, [[0, 0], [-22, -34], [-10, -34], [-34, -68], [-18, -68], [-46, -106], [-8, -106], [-8, -124], [8, -124], [8, -106], [46, -106], [18, -68], [34, -68], [10, -34], [22, -34], [0, 0]]), (0, [[0, 0], [0, 34]]), (2, [[-10, -52], [12, -56]]), (2, [[-18, -88], [20, -92]])]
    return [(0, [[-70, 62], [-78, 78], [-66, 94], [66, 94], [78, 78], [70, 62], [-70, 62]]), (0, [[0, 94], [0, 100]]), *_all(tree, scale=0.98, turn=(17, -17)[k], dx=(10, -10)[k], dy=28), *[(2, _arc(0, 62, r, r, *((292, 312) if k else (248, 228)), 3)) for r in (118, 140)]]


def _burnout(k: int = 0) -> list:
    """A wheel spinning on the spot, smoke rolling off the back of it."""
    k %= 2
    puffs = ((-50, -52, 24), (-82, -26, 18)) if not k else ((-58, -46, 32), (-72, 14, 25))
    return _all(_wheel(34, -18, 58, 5, 36 * k, 13)) + [(2, _puff(*p)) for p in puffs] + [(0, [[-100, -78], [100, -78]]), *[(2, _arc(34, -18, 72, 72, a, a + 32, 3)) for a in ((20, 100) if k else (50, 130))]]


def _frosted(k: int = 0) -> list:
    """The car frozen solid: icicles off it, a flake over it."""
    k %= 2
    ice = [[-92, -20], [-86, -50], [-80, -20], [-30, -20], [-22, -58], [-14, -20], [0, -20], [8, -46], [16, -20], [82, -20], [88, -54], [94, -20]]
    return _all(_car(0, -14, 0.98, 0, 0)) + [(2, [[p[0], p[1] - 12] for p in ice])] + [(2, _ray(x, y, d, -r, r)) for x, y, r in (((-72, 70, 16), (70, 74, 20)) if k else ((-66, 78, 20), (78, 64, 16))) for d in (30, 90, 150)] + [(1, [[-98, -84], [98, -84]])]


def _rings(k: int = 0) -> list:
    """The car's tail pipe blowing smoke rings, each wider than the last."""
    k %= 2
    out = [(role, [[-a * 0.6 - 42, b * 0.6 + 8] for a, b in line]) for role, line in _minicar(0, 0, 1.0)]      # its nose to the left
    return out + [(2, _arc(x, y, q * 0.5, q, 0, 360, 9)) for x, y, q in (((28, -8, 12), (52, 4, 20), (80, 22, 32)) if not k else ((32, -4, 15), (58, 10, 25), (86, 34, 38)))]


def _footpump(k: int = 0) -> list:
    """The drip on a foot pump, out of breath: 0 the tyre flat, 1 the pump down and the tyre round."""
    k %= 2
    tyre = [(0, [[24, -76], [20, -50], [34, -16], [58, -8], [82, -16], [94, -50], [90, -76], [24, -76]]), (1, _arc(57, -44, 18, 17, 0, 360, 8))] if not k else [(0, _arc(58, -30, 46, 46, 0, 360, 13)), (1, _arc(58, -30, 26, 26, 0, 360, 9))]
    pump = [(1, [[-70, -78], [-20, -78], [-26, (-52, -68)[k]], [-66, (-58, -72)[k]], [-70, -78]]), (1, [[-20, -76], [-6, -70], [4, -80], [20, -60]])]
    return tyre + pump + _drip(-48, (22, 6)[k], 0.8, "hip", "up" if k else "hip", ("stand", "step") if not k else ("stand", "stand"), "shut" if k else "wide", face=2) + [(2, [[-4, 66], [10, 74]]), (2, [[-2, 52], [14, 52]])]


def _orbit(k: int = 0) -> list:
    """The car leaving a ringed planet behind it."""
    k %= 2
    x, y, t = ((26, 34, 24), (38, 48, 30))[k]
    return [(1, _arc(-46, -46, 40, 40, 0, 360, 12)), (2, _all([(0, _arc(0, 0, 70, 17, 200, 520, 12))], turn=18, dx=-46, dy=-46)[0][1]), *_minicar(x, y, 0.6, t), *[(2, _ray(x, y, t + 180 + a, 66, 88)) for a in (-9, 3, 14)],
            *[(2, _ray(a, b, d, -8, 8)) for a, b in ((-78, 66), (84, -56)) for d in (0, 90)]]


def _kick(k: int = 0) -> list:
    """The drip kicks a tyre; the tyre hops, the drip holds its foot."""
    k %= 2
    if not k:
        return _drip(-42, -2, 0.98, "out", "up", ("step", "stand"), "open", 8, face=2) + _all(_wheel(56, -36, 40, 5, 18, 12)) + [(2, _ray(12, -52, d, 6, 20)) for d in (60, 120, 180)]
    return _drip(-44, 6, 0.98, "up", "up", ("bent", "stand"), "wide", 12, face=2) + _all(_wheel(56, 6, 40, 3, 60, 10)) + [(2, [[x, -52], [x, -74]]) for x in (38, 56, 74)]


def _daydream(k: int = 0) -> list:
    """The drip with the car on its mind."""
    k %= 2
    cloud = [[-28, 34], [-42, 54], [-26, 78], [10, 94], [50, 90], [94, 62], [80, 26], [-28, 34]]
    return _drip(-50, -34, 0.78, "hip", "down", ("stand", "stand"), "shut" if k else "open", face=2) + [(1, cloud), (1, _arc(-34, 16, 6, 6, 0, 360, 4))] + [(2 if r else 0, s) for r, s in _minicar(32, 52, 0.42, (0, 6)[k])]


def _emissions(k: int = 0) -> list:
    """An exhaust test: a pipe, too much smoke, and a needle in the red."""
    k %= 2
    a = (50, 14)[k]
    return [(0, [[-100, -30], [-40, -30], [-40, -56], [-100, -56]]), (0, _arc(-40, -43, 5, 13, 0, 360, 7)), (2, _puff(-6, -34, 22 + 4 * k)), (2, _puff(38, -16 + 6 * k, 28 + 5 * k)), (0, _arc(-28, 30, 58, 58, 180, 0, 11)), (0, [[-86, 30], [30, 30]]),
            (1, _ray(-28, 30, a, 0, 48)), *[(1, _ray(-28, 30, d, 46, 56)) for d in (150, 115, 80)], (1, _arc(-28, 30, 48, 48, 44, 6, 3)), (1, [[80, 30], [80, 66]]), (1, _arc(80, 20, 3, 3, 0, 360, 4))]


def _timeclock(k: int = 0) -> list:
    """A works time clock and a card going into it."""
    k %= 2
    y = (-52, -34)[k]
    return [(0, _rect(62, 56, 0, 36)), (0, _arc(0, 46, 36, 36, 0, 360, 13)), (1, [[(-14, 20)[k], (62, 62)[k]], [0, 46], [0, 74]]), *[(1, _ray(0, 46, d, 28, 34)) for d in (0, 90, 180, 270)], (0, [[-40, -8], [40, -8]]),
            (2, [[-30, -12], [-30, y - 44], [30, y - 44], [30, -12]]), *[(2, [[-18, y - v], [18, y - v]]) for v in (0, 12, 24)], *([(1, _ray(s * 66, 84, 90 - s * 40, 4, 22)) for s in (-1, 1)] if k else [(1, [[70, -40], [70, -60]])])]


def _pistons(k: int = 0) -> list:
    """Three pistons on a crank, taking turns."""
    k %= 2
    out = []
    for i, x in enumerate((-62, 0, 62)):
        up = (i + k) % 2
        y = (4, 44)[up]
        out += [(0, [[x - 26, -8], [x - 26, 88], [x + 26, 88], [x + 26, -8]]), (1, _rect(20, 15, x, y)), (1, [[x, y - 15], [x + (12, -12)[up], -52]]), (2, _arc(x, -52, 19, 19, 0, 360, 8))]
    return out + [(2, [[-100, -52], [-81, -52]]), (2, [[81, -52], [100, -52]]), (1, [[(-62, 0)[k] - 10, 74], [(-62, 0)[k] + 10, 74]])]


def _grinder(k: int = 0) -> list:
    """A bench grinder throwing sparks."""
    k %= 2
    out = [(0, _arc(-34, 14, 48, 48, 0, 360, 14)), (0, _arc(-34, 14, 12, 12, 0, 360, 6)), (0, [[-52, -30], [-62, -74], [-6, -74], [-16, -30]]), (0, [[-100, -74], [100, -74]]), (2, [[22, 2], [96, 26], [98, 14], [20, -8], [22, 2]])]
    return out + [(1, _ray(16, 0, d, a, b)) for d, a, b in (((-70, 10, 62), (-52, 20, 84), (-35, 14, 70), (-18, 30, 88), (60, 16, 60), (84, 10, 72), (104, 24, 66)) if k else ((-78, 18, 56), (-60, 10, 74), (-44, 24, 90), (-26, 12, 62), (50, 12, 74), (74, 20, 60), (96, 12, 80)))]


def _pedalcar(k: int = 0) -> list:
    """The drip when it was small, in a pedal car."""
    k %= 2
    out = [(0, [[-84, -34], [-90, 0], [-52, 6], [-40, -8], [6, -8], [14, 8], [70, 2], [90, -14], [88, -34], [-84, -34]]), (0, _all([(0, _arc(0, 0, 13, 13, 0, 360, 6))], dx=24, dy=22)[0][1]), (0, [[18, 12], [10, 2]])]
    out += [(1, _arc(x, -46, 23, 23, 0, 360, 9)) for x in (-52, 54)] + [(1, _ray(x, -46, (30, 75)[k], -20, 20)) for x in (-52, 54)]
    return out + [(r + 1, s) for r, s in _drip(-18, 32 + 3 * k, 0.62, "up" if k else "out", "up", ("bent", "bent"), "open")[:-4]] + [(1, [[-14, 24], [6, 20], [14, 24]]), (2, [[-94, 26], [-94, 62], [-72, 54], [-94, 46]])]


def _boot(k: int = 0) -> list:
    """The car with its boot up, tunes and tools jumping out of it."""
    k %= 2
    car = [(0, [[-92, -26], [-94, 4], [-58, 8], [-30, 40], [30, 40], [54, 10], [90, 2], [96, -26], [-92, -26]]), (1, [[-26, 34], [24, 34], [42, 12], [-46, 10], [-26, 34]]), (0, [[-58, 10], [-92, (44, 56)[k]], [-98, (36, 50)[k]]])]
    car += [(1, _arc(x, -30, 18, 18, 0, 360, 8)) for x in (-54, 56)]
    note = [(2, [[0, 0], [0, 28], [18, 34], [18, 6]]), (2, _arc(-5, 0, 5, 4, 0, 360, 4)), (2, _arc(13, 6, 5, 4, 0, 360, 4))]
    spanner = [(2, [[-4, -20], [-4, 12], [-12, 20], [-8, 30], [0, 22], [8, 30], [12, 20], [4, 12], [4, -20], [-4, -20]])]
    return _all(car, dx=4, dy=-24) + _all(note, dx=(-64, -52)[k], dy=(34, 52)[k]) + _all(spanner, turn=(30, 70)[k], dx=(-30, -84)[k], dy=(62, 58)[k])


def _roundabout(k: int = 0) -> list:
    """The sign for a roundabout: no way but round."""
    k %= 2
    out = [(0, _arc(0, 0, 97, 97, 0, 360, 18))]
    for i in range(3):
        a = 120 * i + 30 - 40 * k
        out += [(1, _arc(0, 0, 60, 60, a, a - 72, 4)), (1, _arc(0, 0, 46, 46, a, a - 72, 4)), (1, [_ray(0, 0, a - 68, 34, 74)[0], _ray(0, 0, a - 98, 53, 53)[0], _ray(0, 0, a - 68, 34, 74)[1], _ray(0, 0, a - 68, 34, 74)[0]])]
    return out + [(2, _arc(0, 0, 12, 12, 0, 360, 6))]


def _lookback(k: int = 0) -> list:
    """A wing mirror with a pair of eyes in it, looking at you and then away."""
    k %= 2
    x = (0, 12)[k]
    out = [(0, [[-96, 34], [-78, 66], [60, 74], [90, 44], [84, -20], [52, -46], [-66, -44], [-92, -16], [-96, 34]]), (0, [[-78, 30], [-66, 52], [54, 58], [74, 38], [68, -12], [46, -32], [-58, -30], [-76, -8], [-78, 30]]), (0, [[30, -46], [44, -88], [86, -88]])]
    for cx in (-36, 32):
        out += [(1, [[cx - 28, 10], [cx, 32], [cx + 28, 10], [cx, -10], [cx - 28, 10]]), (2, _arc(cx + x * 0.7, 11, 9, 10, 0, 360, 7)), (1, [[cx - 26, 36], [cx + 22, 42 - 6 * k]])]
    return out


def _wiring(k: int = 0) -> list:
    """The drip under the bonnet with a handful of wires, no idea which goes where."""
    k %= 2
    q = [(1, [[-14, 18], [-12, 34], [2, 40], [16, 32], [14, 16], [2, 6], [2, -6]]), (1, _arc(2, -17, 3, 3, 0, 360, 4))]
    wires = [(2, [[28, -78], [40, -40], [22, -10], [52, 8], [40, 30]]), (0, [[46, -78], [60, -44], [80, -14], [58, 14], [66, 34]]), (1, [[68, -78], [44, -30], [86, 2], [80, 34]])]
    return _drip(-40, -10, 0.92, "out", "up" if k else "flex", ("stand", "stand"), "wide", face=2) + _all(q, scale=0.95, turn=(10, -12)[k], dx=(-84, -78)[k], dy=62) + _all(wires, dx=4 * k) + [(0, [[14, -80], [96, -80]])]


def _cctv(k: int = 0) -> list:
    """A camera on the yard wall, looking one way and then the other."""
    k %= 2
    cam = [(0, [[-66, -22], [-66, 22], [38, 22], [38, -22], [-66, -22]]), (0, [[-76, 30], [52, 30]]), (0, [[38, 16], [60, 22], [60, -22], [38, -16]]), (1, _arc(-46, 6, 5, 5, 0, 360, 5))]
    beam = [(1, [[62, 14], [128, 34]]), (1, [[62, -14], [128, -34]]), (1, [[64, 0], [132, 0]])]
    s = (1, -1)[k]
    body = [(r, [[s * a, b] for a, b in st]) for r, st in _all(cam + beam, scale=0.74, turn=-22, dx=-14, dy=28)]
    return body + [(0, [[s * -14, 12], [0, -30], [0, -90]]), (0, [[-24, -90], [24, -90]]), (2, _arc(s * 70, -44, 12, 14, 0, 360, 7)), (2, [[s * 58, -60], [s * 52, -92]]), (2, [[s * 82, -60], [s * 88, -92]])]


def _flames(k: int = 0) -> list:
    """The car flat out, flames off its tail pipe."""
    k %= 2
    f = ((-44, 4), (-70, -12), (-58, -18), (-84, -28), (-50, -34)) if k else ((-44, 2), (-62, -4), (-56, -16), (-96, -24), (-46, -34))
    return _all(_car(34, 2, 0.66, 3 * k, 8)) + [(2, [[-34, -4], *[[a, b] for a, b in f], [-34, -28]]), (1, [[-36, -8], [-56, -16], [-36, -22]]), *[(1, [[x, y], [x + 40, y]]) for x, y in (((-98, 40), (-84, 58), (-100, -52)) if k else ((-84, 40), (-100, 56), (-80, -52)))], (0, [[-100, -72], [100, -72]])]


def _wingwheel(k: int = 0) -> list:
    """A wheel with wings: up, then down."""
    k %= 2
    out = _all(_wheel(0, -8, 38, 5, 36 * k, 12))
    for s in (-1, 1):
        w = [[36, 10], [58, 44], [98, 62], [90, 38], [96, 26], [80, 14], [82, 2], [40, -8]] if not k else [[38, 4], [66, 16], [100, -2], [88, -16], [90, -30], [74, -30], [70, -44], [34, -24]]
        out += [(2, [[s * a, b] for a, b in w]), (2, [[s * a, b] for a, b in ([[52, 14], [84, 36]] if not k else [[52, -2], [82, -14]])])]
    return out


def _dragchute(k: int = 0) -> list:
    """A drag car stopping on its parachute."""
    k %= 2
    r = (36, 42)[k]
    c = [[-98 + 38, 10 - r], [-60 - r * 0.6, 10 - r * 0.8], [-60 - r * 0.95, 10], [-60 - r * 0.6, 10 + r * 0.8], [-60, 10 + r], [-54, 10 + r * 0.33], [-54, 10 - r * 0.33], [-60, 10 - r]]
    car = [(0, [[-4, -16], [0, 14], [22, 16], [30, 30], [46, 30], [54, 12], [100, -8], [100, -16], [-4, -16]]), (1, _arc(16, -18, 20, 20, 0, 360, 10)), (1, _arc(84, -22, 10, 10, 0, 360, 7)), (0, [[-10, 38], [14, 38], [8, 18]])]
    return _all(car, dy=(0, 4)[k]) + [(2, c), *[(2, [[-54, 10 + b], [-4, 2]]) for b in (r, r * 0.33, -r * 0.33, -r)], (1, [[-100, -44], [100, -44]]), *[(1, [[x, -58], [x + 26, -58]]) for x in ((-80, -20, 40) if k else (-60, 0, 60))]]


def _dice(k: int = 0) -> list:
    """Two fluffy dice off the mirror."""
    k %= 2
    t = (12, -12)[k]

    def die(n):
        s = 31
        fluff = [[-s, -s], [-s - 7, -12], [-s, 0], [-s - 7, 14], [-s, s], [-12, s + 7], [0, s], [14, s + 7], [s, s], [s + 7, 12], [s, 0], [s + 7, -14], [s, -s], [12, -s - 7], [0, -s], [-14, -s - 7], [-s, -s]]
        dots = ((-14, 14), (14, -14), (0, 0)) if n == 3 else ((-13, 13), (13, 13), (-13, -13), (13, -13))
        return [(0, fluff)] + [(1, [[a - 3, b], [a + 3, b]]) for a, b in dots]
    return _all(die(3), turn=t, dx=-46 + t, dy=-18) + _all(die(4), turn=-t, dx=46 + t, dy=-48) + [(2, [[-46 + t, 18], [0, 78], [46 + t, -10]]), (2, [[-60, 78], [-66, 96], [66, 96], [60, 78], [-60, 78]])]


def _palmpump(k: int = 0) -> list:
    """A petrol pump that has grown into a palm, its hose in a gourd."""
    k %= 2
    x = 6 * k
    out = [(0, [[-58, -86], [-58, 8], [0, 8], [0, -86], [-58, -86]]), (1, _rect(20, 13, -29, -12)), (0, [[-34, 8], [-30, 34], [-22 + x, 52]]), (0, [[-22, 8], [-20, 34], [-22 + x, 52]])]
    out += [(2, [[-22 + x, 52], [-22 + x + a, 52 + b], [-22 + x + c, 52 + d]]) for a, b, c, d in ((-34, 26, -66, 6), (-14, 38, -36, 44), (20, 36, 50, 40), (38, 18, 64, -8))]
    return out + [(0, [[0, -20], [20, -26], [28, -60], [44, -64], [52, -20], [62, 2], [78, -4]]), (1, [[78, 4], [88, -22], [74, -40], [66, -62], [76, -84], [96, -84], [104, -62], [96, -40]]), (1, [[88, -20], [88, -30 - 4 * k]])]


def _soup(k: int = 0) -> list:
    """A pot of soup on the boil, two peppers in it."""
    k %= 2
    out = [(0, [[-70, 4], [-62, -58], [-44, -72], [44, -72], [62, -58], [70, 4]]), (0, _arc(0, 4, 72, 14, 0, 360, 13)), (0, [[-70, -8], [-92, -8], [-92, -28], [-66, -28]]), (0, [[70, -8], [92, -8], [92, -28], [66, -28]]),
           (1, [[-30, 14], [-44, 34], [-34, 52], [-22, 34], [-14, 14]]), (1, [[20, 14], [16, 36], [30, 54], [40, 34], [36, 14]])]
    return out + [(2, [[x, 60 + 6 * ((i + k) % 2)], [x + 9 * (-1) ** k, 74], [x - 7 * (-1) ** k, 86], [x, 98]]) for i, x in enumerate((-56, 0, 58))] + [(2, _all([(0, _arc(0, 0, 26, 7, 0, 360, 6))], dy=-90)[0][1])]


def _fullbeam(k: int = 0) -> list:
    """The car head on with its lamps full up."""
    k %= 2
    out = [(0, [[-52, -30], [-56, 2], [-44, 14], [-30, 44], [30, 44], [44, 14], [56, 2], [52, -30], [-52, -30]]), (0, [[-38, 16], [-24, 38], [24, 38], [38, 16], [-38, 16]]), (0, [[-46, -30], [-46, -46], [-30, -46], [-30, -30]]), (0, [[46, -30], [46, -46], [30, -46], [30, -30]])]
    for s in (-1, 1):
        out += [(1, _arc(s * 36, -6, 11, 11, 0, 360, 7)), *[(1, [[s * 48, -6 + b * 0.12], [s * 104, b + (6 if k else 0)]]) for b in (64, 22, -20, -62)]]
    return out + [(2, _rect(18, 6, 0, -20))]


def _plinth(k: int = 0) -> list:
    """The guest of honour: a wheel on a plinth under two spotlights."""
    k %= 2
    return _all(_wheel(0, 10, 46, 5, 90 + 36 * k, 13)) + [(0, [[-46, -38], [-56, -90], [56, -90], [46, -38], [-46, -38]]), *[(2, [[s * 100, 92], [s * (22, 34)[k], 58]]) for s in (-1, 1)], *[(2, [[s * 100, 92], [s * 54, (12, 30)[k]]]) for s in (-1, 1)], (1, [[-22, -64], [22, -64]])]


def _handbrake(k: int = 0) -> list:
    """The car arrives sideways, smoke behind it, and stops on the line."""
    k %= 2
    return _all(_car(18, 8, 0.76, (-9, 0)[k], 8)) + [(2, _puff(-76, -22, 20 + 4 * k)), (1, [[-100, -44], [-40, -36], [4, -44]]), (1, [[-96, -58], [-30, -50], [40, -58]]), *[(2, _ray(18, 20, d, 76, 92)) for d in ((40, 70, 100, 130) if k else (55, 85, 115))]]


def _hop(k: int = 0) -> list:
    """The car on its springs: nose up, tail up, all four off the floor."""
    k %= 3
    t, y = ((13, 8), (-13, 8), (0, 26))[k]
    out = _all(_car(0, 0, 0.88, 0, 8), turn=t, dy=y)
    spring = lambda x, top: [[x, -84], [x - 8, -84 + (top + 84) * 0.25], [x + 8, -84 + (top + 84) * 0.5], [x - 8, -84 + (top + 84) * 0.75], [x, top]]      # noqa: E731
    return out + [(2, spring(x, -30 + y + x * math.sin(math.radians(t)))) for x in (-48, 48)] + [(1, [[-100, -86], [100, -86]])]


def _hubcapball(k: int = 0) -> list:
    """A hubcap hung up for a mirror ball."""
    k %= 2
    out = [(0, [[0, 98], [0, 62]]), (0, _arc(0, 6, 56, 56, 0, 360, 14))]
    out += [(1, _arc(0, 6, 56 * q, 56, 90, 450, 10)) for q in ((0.35,) if not k else (0.6,))] + [(1, [[-math.sqrt(56 ** 2 - b * b), 6 + b], [math.sqrt(56 ** 2 - b * b), 6 + b]]) for b in (-28, 0, 28)]
    return out + [(2, _ray(0, 6, d + 22 * k, 66, 98)) for d in range(12, 372, 45)]


def _satnav(k: int = 0) -> list:
    """A sat nav: the route drawn, the pin at the end of it."""
    k %= 2
    y = 6 * k
    return [(0, [[-96, -50], [-96, 60], [-86, 70], [86, 70], [96, 60], [96, -50], [86, -60], [-86, -60], [-96, -50]]), (0, _rect(84, 48, 0, 5)), (1, [[-66, -34], [-66, -8], [-20, -8], [-20, 24], [24, 24], [24, -10], [44, -10]]), (2, [[44, -10 + y], [32, 12 + y], [36, 28 + y], [52, 28 + y], [56, 12 + y], [44, -10 + y]]),
            (2, _arc(44, 17 + y, 4, 4, 0, 360, 4)), (1, _arc(-66, -34, 5, 5, 0, 360, 5)), (0, [[-18, -60], [-30, -90], [30, -90], [18, -60]]), (2, [[-72, 38], [-50, 38]])]


def _toolchest(k: int = 0) -> list:
    """A tool chest singing: its drawers are its mouth, wider on the second step."""
    k %= 2
    d = (12, 30)[k]
    out = [(0, [[-66, -72], [-66, 74], [66, 74], [66, -72], [-66, -72]]), (0, [[-66, 74], [-50, 90], [50, 90], [66, 74]]), *[(1, _arc(s * 26, 50, 9, (11, 13)[k], 0, 360, 7)) for s in (-1, 1)], (1, _rect(48, d, 0, 6 - d / 3)), (1, [[-16, 6 - d / 3 - d + 7], [16, 6 - d / 3 - d + 7]]),
           (0, [[-54, -50], [54, -50]]), (0, _arc(-46, -82, 9, 9, 0, 360, 6)), (0, _arc(46, -82, 9, 9, 0, 360, 6))]
    return out + [(2, _ray(s * 70, 4, 90 - s * 90 + a, 4, 24 + 6 * k)) for s in (-1, 1) for a in (-32, 0, 32)]


def _away(k: int = 0) -> list:
    """The car's tail lights going away down the road."""
    k %= 2
    s, y = ((0.8, -10), (0.46, 22))[k]
    back = [(0, [[-60, -34], [-64, 4], [-48, 16], [-36, 48], [36, 48], [48, 16], [64, 4], [60, -34], [-60, -34]]), (0, [[-40, 18], [-30, 42], [30, 42], [40, 18], [-40, 18]]), (0, _rect(16, 6, 0, -22)), *[(1, _rect(9, 6, t * 46, -4)) for t in (-1, 1)], *[(0, [[t * 52, -34], [t * 52, -48], [t * 34, -48], [t * 34, -34]]) for t in (-1, 1)]]
    return _all(back, scale=s, dy=y) + [(2, [[t * 100, -92], [t * (72, 38)[k], (-51, -1)[k]]]) for t in (-1, 1)] + [(2, [[0, a], [0, b]]) for a, b in (((-92, -70), (-62, -52)) if not k else ((-88, -58), (-44, -22)))] + [(1, _ray(t * 46 * s, y - 4 * s, 90 - t * 80, 14, 30)) for t in (-1, 1)]


def _wave(k: int = 0) -> list:
    """The drip waves the car off, a rag in its hand."""
    k %= 2
    rag = [(1, [[-50, 44], [-70, 66], [-54, 74], [-60, 92], [-34, 74], [-50, 44]])]
    return _drip(0, -8, 1.0, "hip", "up", ("stand", "stand"), "open" if k else "shut", face=2) + _all(rag, dx=(0, 6)[k], dy=-6, turn=(8, -10)[k]) + [(2, _arc(-56, 52, 44, 44, a, a + 26, 3)) for a in ((100, 160) if k else (80, 140))]


def _dance(k: int = 0) -> list:
    """The drip dancing on the slick: left, right, down, and off the floor."""
    k %= 4
    left, right, legs, turn, y = ((("up", "hip", ("step", "stand"), 12, 0), ("hip", "up", ("stand", "step"), -12, 0), ("out", "out", ("bent", "bent"), 0, -8), ("up", "up", ("step", "step"), 0, 20))[k])
    return _drip(0, y - 4, 1.04, left, right, legs, "open", turn) + [(2, _arc(0, -88, 70, 9, 0, 360, 10)), (2, _arc(0, -88, 44, 5, 0, 360, 7))] + [(1, _ray(0, y, d, 78, 96)) for d in ((30, 60, 120, 150) if k == 3 else (45, 135))]


MINE = {"shop_shutter": (_shutter, 3, {11: 90}, "a garage shutter going up on a car with a flat", 2, {"car", "story"}),
        "dripping_oilcan": (_oilcan, 2, {11: 110}, "an oil can; its drop opens its eyes", 2, {"car", "playful"}),
        "wheeled_piggy": (_piggy, 2, {8: 160}, "a piggy bank on car wheels, over a bump", 3, {"car", "playful"}),
        "alloy_dial_safe": (_strongbox, 2, {8: 160}, "a safe with an alloy wheel for a dial, shut and then open", 3, {"car", "money"}),
        "spilt_wheel_nuts": (_spill, 2, {11: 160}, "a tin of wheel nuts tipped over", 3, {"car"}),
        "one_more_tyre": (_tyres, 2, {8: 160}, "a stack of tyres, one more on top", 3, {"car"}),
        "door_number": (_twenty, 2, {11: 120}, "a racing number on a car door", 3, {"car", "number"}),
        "roof_rack_van": (_van, 2, {11: 150}, "a loaded van on the road", 3, {"car", "travel"}),
        "drip_flexing": (_flex, 2, {8: 170}, "a drop of oil showing its muscles", 4, {"playful"}),
        "roof_light_drip": (_skylight, 2, {8: 150}, "a drop of oil under a roof light", 2, {"calm", "playful"}),
        "drip_in_shades": (_cool, 2, {8: 165}, "a drop of oil in sunglasses, with a comb", 3, {"playful"}),
        "cross_grille": (_grille, 2, {11: 160}, "the front of a cross car", 4, {"car", "face"}),
        "pound_nut": (_pound, 2, {11: 130}, "a wheel nut with a pound sign", 3, {"money"}),
        "slippery_sign": (_skid, 2, {11: 150}, "the sign for a slippery road, sliding", 3, {"car", "sign"}),
        "cog_mates": (_cogs, 2, {11: 170}, "two cogs in mesh, with faces", 3, {"playful"}),
        "heart_keyring": (_keyring, 2, {11: 150}, "a car key and a heart on a ring", 2, {"car", "love"}),
        "snowflake_alloy": (_snowwheel, 2, {6: 160}, "a wheel with a snowflake for spokes", 3, {"car", "weather"}),
        "mirror_pine": (_freshener, 2, {8: 160}, "a pine-tree air freshener swinging", 3, {"car"}),
        "burnout_wheel": (_burnout, 2, {11: 180}, "a wheel spinning in its own smoke", 4, {"car"}),
        "frozen_hatch": (_frosted, 2, {8: 165}, "a car frozen solid", 3, {"car", "weather"}),
        "smoke_ring_pipe": (_rings, 2, {11: 180}, "a tail pipe blowing smoke rings", 3, {"car"}),
        "drip_foot_pump": (_footpump, 2, {11: 150}, "a drop of oil on a foot pump, the tyre filling", 3, {"car", "playful"}),
        "orbiting_hatch": (_orbit, 2, {11: 160}, "a car leaving a ringed planet", 4, {"car", "space"}),
        "kicked_tyre": (_kick, 2, {11: 170}, "a drop of oil kicks a tyre", 4, {"car", "playful"}),
        "car_on_the_mind": (_daydream, 2, {11: 130}, "a drop of oil thinking of a car", 2, {"car", "playful"}),
        "exhaust_test": (_emissions, 2, {11: 160}, "an exhaust test, the needle in the red", 3, {"car"}),
        "works_time_clock": (_timeclock, 2, {8: 160}, "a time clock and a card", 2, {"time"}),
        "three_pistons": (_pistons, 2, {7: 150}, "three pistons on a crank", 4, {"car"}),
        "bench_grinder": (_grinder, 2, {11: 190}, "a bench grinder throwing sparks", 4, {"car"}),
        "small_pedal_car": (_pedalcar, 2, {11: 150}, "a small drop of oil in a pedal car", 3, {"car", "playful"}),
        "open_boot": (_boot, 2, {8: 170}, "a car boot open, tunes and tools jumping out", 3, {"car", "music"}),
        "roundabout_sign": (_roundabout, 2, {6: 165}, "the sign for a roundabout, going round", 3, {"car", "sign"}),
        "mirror_stare": (_lookback, 2, {11: 170}, "eyes in a wing mirror", 3, {"car", "face"}),
        "wire_muddle": (_wiring, 2, {11: 160}, "a drop of oil and a handful of wires", 3, {"car", "playful"}),
        "yard_camera": (_cctv, 2, {11: 150}, "a yard camera looking both ways", 3, {"story"}),
        "flaming_tailpipe": (_flames, 2, {11: 180}, "a car flat out, flames behind it", 4, {"car"}),
        "flying_wheel": (_wingwheel, 2, {8: 170}, "a wheel with wings", 4, {"car"}),
        "drag_parachute": (_dragchute, 2, {11: 150}, "a drag car on its parachute", 4, {"car"}),
        "mirror_dice": (_dice, 2, {8: 165}, "fluffy dice off a mirror", 3, {"car", "playful"}),
        "palm_on_a_pump": (_palmpump, 2, {8: 160}, "a petrol pump that grew into a palm", 3, {"car", "playful"}),
        "pepper_pot": (_soup, 2, {11: 150}, "a pot of soup with two peppers", 3, {"food"}),
        "lamps_full_up": (_fullbeam, 2, {11: 170}, "a car head on, its lamps full up", 4, {"car"}),
        "wheel_on_plinth": (_plinth, 2, {8: 170}, "a wheel on a plinth under spotlights", 3, {"car"}),
        "sideways_stop": (_handbrake, 2, {8: 175}, "a car arriving sideways", 4, {"car"}),
        "sprung_hatch": (_hop, 3, {8: 175}, "a car hopping on its springs", 4, {"car", "dance"}),
        "hubcap_mirrorball": (_hubcapball, 2, {6: 170}, "a hubcap hung up as a mirror ball", 4, {"car", "party"}),
        "dash_route": (_satnav, 2, {8: 160}, "a sat nav, the pin dropped", 2, {"car", "travel"}),
        "singing_tool_chest": (_toolchest, 2, {11: 180}, "a tool chest singing from its drawers", 4, {"music", "playful"}),
        "going_tail_lights": (_away, 2, {11: 110}, "tail lights going away down a road", 2, {"car", "calm"}),
        "drip_farewell": (_wave, 2, {11: 130}, "a drop of oil waving a rag", 2, {"playful"}),
        "drip_dance": (_dance, 4, {8: 185}, "a drop of oil dancing on a slick", 5, {"dance", "playful"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the motif: the slick, and the lift that stands in it ---------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def slick(rings: int, colors: tuple, reach: float = 320, lobes: int = 3, n: int = 18, y: float = 0, squash: float = 1.0, phase: float = 0.0) -> list[list[int]]:
    """Oil on water from above: rings that lap round each other like contour lines, a colour each."""
    out = []
    for i in range(rings):
        r = reach * (i + 1) / rings
        pts = [[r * (0.86 + 0.13 * math.sin(lobes * a + i * 0.7 + phase)) * math.cos(a), y + squash * r * (0.86 + 0.13 * math.cos((lobes - 1) * a - i * 0.5 + phase)) * math.sin(a)] for a in (2 * math.pi * j / n for j in range(n))]
        out += _lines([[*pts, pts[0]]], colors[i % len(colors)])
    return out


def lift(k: int, colors: tuple, each: bool = False) -> list[list[int]]:
    """The two-post lift with the car on it, k steps up (1-3), and k rings of oil on the floor; the drip under it lying, pumping, cheering."""
    y = (-170, -96, 0, 128)[k]
    posts = [(1, [[t * 300, -260], [t * 300, 290]]) for t in (-1, 1)] + [(1, [[t * 300, y - 46], [t * 120, y - 46]]) for t in (-1, 1)]
    car = _car(0, y, 1.9, 0, 8)
    who = {1: _drip(0, -196, 0.7, "up", "up", ("stand", "stand"), "open", 90, face=2)[:-1], 2: _drip(0, -146, 1.0, "up", "up", ("stand", "stand"), "open", face=2), 3: _drip(0, -120, 1.35, "up", "up", ("step", "step"), "open", face=2)}[k]
    pool = [(2, _arc(0, -262, 90 + 75 * i, 14 + 9 * i, 0, 360, 9 + i)) for i in range(k)]
    roof = [(2, [[-330, 250], [-200, 300], [-150, 262]]), (2, [[330, 250], [200, 300], [150, 262]])] if k == 3 else []
    return icons.render(posts + car + who + pool + roof, colors, 100, each=each)


# --- the type: Futural, upright; and the five ways the title is printed -------------------------------------------------------------------

def word(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word stretched to `width` each side of x, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 5
    if k == 0:          # wet: drops running off the letters
        runs = [[[x, -80], [x, -80 - a], [x - 9, -100 - a], [x, -112 - a], [x + 9, -100 - a], [x, -80 - a]] for x, a in ((-272, 60), (-150, 110), (-18, 40), (110, 130), (262, 70))]
        return word(WORD, ("yellow",), 220, 312, room - 36, 0, 50) + _lines(runs, "purple"), {11: 120}, "dripping"
    if k == 1:          # across a tyre
        tyre = [_arc(0, 0, 330, 300, 20, 160, 9), _arc(0, 0, 330, 300, 200, 340, 9), _arc(0, 0, 250, 220, 30, 150, 7), _arc(0, 0, 250, 220, 210, 330, 7)]
        tread = [_ray(0, 0, d, 262, 298) for d in (50, 90, 130, 230, 270, 310)]
        return word(WORD, ("white",), 150, 300, room - 56) + _lines(tyre, "purple") + _lines(tread, "yellow"), {11: 115}, "across a tyre"
    if k == 2:          # the drive-mode switch, turned right round to it
        dial = [_arc(0, -190, 96, 96, 0, 360, 14), [[-14, -178], [0, -112], [14, -178]]]
        ticks = [_ray(0, -190, d, 116, 140) for d in (20, 55, 125, 160)]
        return word(WORD, ("yellow",), 170, 300, room - 74, 0, 130) + word(MODE, ("white",), 74, 120, 38, 0, -8) + _lines(dial, "purple") + _lines(ticks, "white"), {11: 110}, "on the drive-mode switch, turned to it"
    if k == 3:          # the peak: in the slick's own colours
        return word(WORD, SIX, 230, 322, room - 40) + _lines([[[-330 + 66 * i, y + (22 if (i + j) % 2 else -14)] for i in range(11)] for j, y in enumerate((190, -190, -260))], "purple"), {11: 130}, "in every colour of the slick"
    slats = [[[-330, y], [330, y]] for y in (300, 250, 200, 150, -190)]        # the last: painted on the shutter
    return word(WORD, ("yellow",), 150, 290, max(40, room - 60), 0, 50) + word(MODE, ("white",), 100, 170, 38, 0, -100) + _lines(slats, "purple"), {11: 100}, "painted on the shutter, coming down"


def plate(text: str, budget: int, color: str) -> list[list[int]]:
    """A name on a number plate: a border, two screws, a band at the end."""
    edge = [[-334, -92], [-334, 92], [334, 92], [334, -92], [-334, -92]]
    return word(text, (color,), 118, 290, budget - 14) + _lines([edge, [[-20, 140], [0, 124], [20, 140]], [[-20, -140], [0, -124], [20, -140]]], "purple")


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .75, 1.5, 2.5, 3.25, 3.75)        # beats into the bar
CLAPS = (1, 2.25, 3)
HATS = (.5, 2)                                # the two gaps of three quarters of a beat with nothing in them get a hat, so a list never waits


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    marks = [*onsets, beats]
    edges = [round(10 * b * BEAT) for b in marks]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, beat: float, beats: float) -> list[Scene]:
    """The drum part from `beat` of a bar: `kick(i)` on every kick and hat, `clap(i)` on every clap."""
    hits = sorted({round((b - beat) % 4, 3) for b in (*KICKS, *CLAPS, *HATS) if (b - beat) % 4 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [clap(i) if any(abs((h + beat) % 4 - c) < 0.05 for c in CLAPS) else kick(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


def wheel_gun(a, b, k):
    """The wheel gun: a star knocked round a notch a hit; the clap spins it off."""
    return (lambda i: m.spec((m.STAR5, m.STAR8, m.STAR7)[(i + k) % 3], color=a, rotate=(246, 170)[i % 2], hmove=(0, 232)[i % 2], zoom=(200, 0)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=250, zoom=205)


def crankshaft(a, b, k):
    """The crank: bars going up and down past each other."""
    return (lambda i: m.spec((m.RAILS, m.BARS, m.SIDES)[(i + k) % 3], color=(a, b)[i % 3 == 2], vmove=(246, 232)[i % 2], rotate=(64, 40, 20)[i % 3])), lambda i: m.spec(m.CROSS, color=b, rotate=248, zoom=200)


def sump(a, b, k):
    """Oil going round in the sump: coils and swirls."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(248, 172)[i % 2], hmove=(0, 230)[i % 2], zoom=(195, 0)[i % 2])), lambda i: m.spec(m.WAVY_RING, "arcs", color=b, rotate=246, vmove=230)


def cogwheels(a, b, k):
    """Gears biting: saw-toothed rings one way, blades the other."""
    return (lambda i: m.spec(*((m.SAW_RING, "arcs"), (m.TREFOIL, "lines"), (m.SUN, "arcs"))[(i + k) % 3], color=(a, b)[i % 2], rotate=(250, 168)[i % 2], size=(0, 60)[i % 2], hmove=(0, 226)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248, zoom=205)


def scissor_lift(a, b, k):
    """The lift: an X that folds flat and opens again, rising."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.BOX)[(i + k) % 3], color=(a, b)[i % 2], vmove=(244, 228)[i % 2], size=(0, 70, 30)[i % 3], rotate=(64, 32)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=246, zoom=210)


def headlamps(a, b, k):
    """Lamps thrown across the room: fans, a side at a time."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=a, rotate=(240, 162)[i % 2], hmove=(242, 0)[i % 2], zoom=190)), lambda i: m.spec(m.STAR8, color=b, rotate=246, hmove=226)


def skidmarks(a, b, k):
    """Sideways and flat out: slashes, a zigzag, a snap."""
    return (lambda i: m.spec((m.DIAG, m.ZIGZAG, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(250, 243)[i % 2], rotate=(64, 44, 20)[i % 3])), lambda i: m.spec(m.SHARDS, color=b, rotate=247)


def wipers(a, b, k):
    """Wipers: a V and a sheet, thrown over and back."""
    return (lambda i: m.spec((m.VEE, m.LINE, m.Y3)[(i + k) % 3], color=(a, b)[i % 2], rotate=(52, 12, 40, 24)[i % 4], hmove=(236, 226)[i % 2], vmove=(0, 230)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=247, hmove=226)


def droplets(a, b, k):
    """Drops landing: rings, a new size a hit."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 4 == 3], size=(0, 120, 50, 160)[i % 4], hmove=(232, 0)[i % 2], vmove=(0, 236)[i % 2], rotate=230)), lambda i: m.spec(m.FOUR_RINGS, "arcs", color=b, rotate=246, zoom=200)


def tread(a, b, k):
    """Tread rolling: a diamond, a box, a pentagon, each over the last."""
    return (lambda i: m.spec((m.DIAMOND, m.PENTAGON, m.BOX, m.OCTAGON)[(i + k) % 4], color=(a, b)[i % 2], rotate=(250, 166)[i % 2], hmove=(238, 0)[i % 2], size=(0, 60)[i % 2])), lambda i: m.spec(m.BLADES, color=b, rotate=248, zoom=205)


LISTS = {f.__name__: f for f in (wheel_gun, crankshaft, sump, cogwheels, scissor_lift, headlamps, skidmarks, wipers, droplets, tread)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 280, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 220, t * 220)) for s in (-1, 1) for t in (-1, 1)], color)
    if frame == "floor":
        return points + m.sheets((-318, 318), color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles, self.rainbow = table, [], 0, False

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        found = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return found if found and hashlib.sha256(found.lower().encode()).hexdigest()[:12] == digest else None

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.75):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 300, motion_: dict | None = None,
             frame: str = "", word_: bool = False):
        """A picture on its line; with `word_`, the word WORDS allows from that line stands under it when the page is there."""
        said, room = self.said(line) if word_ else None, self.room(bar(n, beat))
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        both = icons.icon(name, k, colors, size * 0.66, 0, 105, **how) + word(said, (colors[1],), 130, min(310, 64 * len(said)), 60, 0, -215) if said else []
        if said and len(both) <= room:             # never a word with strokes missing: the picture alone instead
            self.pic(n, beat, f"{what}, and its word", both, {11: 125}, line, f"icon:{name}", said)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.88 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 1.4, k: int = 0, what: str | None = None):
        """One of LISTS, on the drums."""
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, beat % 4, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: int, beat: float, what: str, line: int):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            cue.label = f"Built-in: {what}"
            self._add(cue, look=look, line=line)

    def beam(self, n: float, beat: float, what: str, figure: list, color: str, motion_: dict, line: int | None = None, name: str = ""):
        """A figure of a few long beams, for the air."""
        parts = figure if isinstance(figure[0][0], str) else [(color, figure)]
        points = [p for c, lines in parts for p in m.segs(lines, c)]
        self.pic(n, beat, f"Haze: {what}", points, motion_, line, f"haze:{name or what}")

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict, line: int | None = None, why: str = ""):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {why or name.replace('knot_', '')}", cue.points, motion_, line, look=f"logo:{name}", least=0.7)

    def title(self, n: float, beat: float, line: int | None = None):
        """The title, printed another way."""
        points, motion_, how = the_title(self.titles, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2.2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kicks and the claps."""
        scenes = struck((0, .5, .75, 1, 1.5, 2)[:len(specs)], specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, V, A = m.WHITE, m.RED, m.VIOLET, m.GOLD


def _open_up(s: Score) -> None:
    """Bars 0-3: the shutter goes up; the hats come in with the oil; the drip opens its eyes; a ratchet winds up."""
    s.dark(-1.2, "dark")
    s.icon(0, 1.2, "shop_shutter", 0, OIL, "The shutter, a slit of light under it", None, 310)
    s.icon(0, 3.2, "shop_shutter", 1, OIL, "Half way up: two wheels", None, 310)
    s.icon(1, 1.2, "shop_shutter", 2, OIL, "Right up: a car on a flat", None, 310)
    s.beam(1, 2.8, "the lamp comes on: a cone from the roof", [("yellow", [((0, 335), (x, -335)) for x in (-320, -160, 160, 320)]), ("purple", [((-335, -335), (335, -335))])], "yellow", {8: 160}, name="roof_cone")
    s.icon(2, 0.2, "dripping_oilcan", 0, LAMP, "The hats: an oil can, a drop on its spout", None, 300)
    s.icon(2, 1.8, "dripping_oilcan", 1, LAMP, "It falls, and opens its eyes", None, 300)
    s.pic(2, 3.3, "It lands: the first two rings of oil", slick(2, ("purple", "yellow"), 300, 3, 16), {6: 165}, look="slick:1")
    s.icon(3, 0.5, "drip_dance", 0, ("purple", "white", "yellow"), "The drip gets up on its feet", None, 290, {11: 120})
    s.rise(3, 1.9, 0.8, lambda i: m.spec((m.X, m.STAR8)[i % 2], color=(V, A)[i % 2], rotate=(64, 40, 16)[i % 3], zoom=210), "RISER: a ratchet, winding")


def _the_job(s: Score) -> None:
    """Bars 4-11: verse 1. A picture where each rhyme falls (beat 0 or 2); the drums in between."""
    s.drop(4, [m.spec(m.STAR8, color=A, rotate=246), m.spec(m.STAR5, color=V, rotate=232, zoom=200), m.spec(m.X, color=V, rotate=248, hmove=226), m.spec(m.STAR12, color=A, rotate=250), m.spec(m.SAW_RING, "arcs", color=V, rotate=246), m.spec(m.WEDGES, color=A, rotate=242)],
           "DROP: the wheel gun", 2)
    s.icon(4, 2.1, "wheeled_piggy", 0, OIL, "A piggy bank on wheels", 1, 300, {8: 172}, "posts")
    s.icon(5, 0.1, "alloy_dial_safe", 0, ("yellow", "white", "purple"), "A safe with a wheel for a dial", 2, 300, {8: 168}, word_=True)
    s.icon(5, 1.9, "spilt_wheel_nuts", 1, OIL, "Wheel nuts all over the floor", 3, 310, {11: 205})
    s.beams(5, 3.2, "wheel_gun", V, A, 1.4, 0)
    s.icon(6, 0.6, "one_more_tyre", 1, ("purple", "yellow", "white"), "One more tyre on the stack", 4, 300, {8: 172})
    s.icon(6, 2.1, "door_number", 0, LAMP, "Twenty on the door", 5, 300, {11: 150})
    s.beams(6, 3.4, "crankshaft", A, V, 1.4, 0)
    s.icon(7, 0.7, "roof_rack_van", 0, ("yellow", "white", "purple"), "A van, loaded for the road", 6, 305, {11: 200})
    s.icon(7, 2.0, "drip_flexing", 1, ("purple", "yellow", "white"), "The drip shows its arms", 7, 295, {8: 178})
    s.beams(7, 3.35, "cogwheels", V, A, 1.3, 0)
    s.icon(8, 0.7, "roof_light_drip", 1, ("purple", "yellow", "white"), "Light through the roof", 8, 310, {8: 170})
    s.icon(8, 2.2, "drip_in_shades", 0, ("purple", "yellow", "white"), "The drip puts its shades on", 9, 300, {8: 172})
    s.title(9, 0.1, 9)
    s.icon(9, 2.1, "cross_grille", 0, ("yellow", "red", "purple"), "A car that is not pleased", 10, 305, {8: 176})
    s.haze(9, 3.4, "fan_swing", ("yellow", "purple"), "a fan of lamplight swung over the bonnet")
    s.icon(10, 0.5, "pound_nut", 0, ("yellow", "white", "purple"), "A wheel nut worth a pound", 10, 300, {11: 160}, "corners")
    s.icon(10, 1.9, "slippery_sign", 0, WARN, "Mind the floor", 11, 300, {8: 178})
    s.beams(10, 3.2, "sump", V, A, 1.3, 0)
    s.icon(11, 0.5, "cog_mates", 0, ("purple", "yellow"), "The crew: two cogs in mesh", 11, 310, {6: 178})
    s.icon(11, 1.6, "heart_keyring", 0, ("yellow", "purple", "white"), "A heart on the key ring", 12, 300, {8: 178})


def _first_lift(s: Score) -> None:
    """Bars 12-15: the bass; the lift goes up a step."""
    s.drop(12, [m.spec(m.X, color=V, vmove=246, rotate=64), m.spec(m.HOURGLASS, color=A, vmove=240, rotate=232), m.spec(m.X, color=V, rotate=248, zoom=210), m.spec(m.STAR12, color=A, rotate=250), m.spec(m.BOX, color=V, rotate=244, vmove=236), m.spec(m.STAR8, color=A, rotate=248)],
           "DROP: the bass, and the lift starts up", 2.2)
    s.pic(12, 2.4, "THE LIFT, one step up: the drip on its back under the car", lift(1, OIL), {8: 172}, 14, "lift:1")
    s.beams(12, 3.8, "scissor_lift", V, A, 1.4, 0)
    s.icon(13, 1.2, "snowflake_alloy", 0, ("purple", "white", "yellow"), "A snowflake for spokes", 15, 315, {6: 185})
    s.beams(13, 2.5, "droplets", A, V, 1.4, 0)
    s.logo(13, 3.9, "knot_hexagon", ("white", "yellow"), {8: 178}, 15, "on a wheel nut")
    s.icon(14, 1.3, "mirror_pine", 0, ("purple", "yellow", "white"), "A pine tree swinging off the mirror", 16, 310, {8: 172}, "posts")
    s.beams(14, 2.6, "tread", V, A, 1.3, 0)
    s.title(15, 0.3)
    s.icon(15, 2.3, "burnout_wheel", 1, ("yellow", "white", "purple"), "A burnout", 17, 310, {11: 200})


def _smoked_out(s: Score) -> None:
    """Bars 16-23, HAZE ONLY: the workshop full of smoke, and long beams through it. A figure where each rhyme falls."""
    from math import cos, radians, sin
    s.beams(16, 0, "headlamps", A, V, 1.5, 0, "Haze: work lamps swung through the smoke")
    s.haze(16, 1.5, "light_sheet_sweep", ("yellow",), "one sheet of lamplight", 19)
    s.beam(16, 2.6, "two lamps cross", [("yellow", [((-335, 300), (335, -120)), ((-335, 300), (335, -300))]), ("purple", [((335, 300), (-335, -120)), ((335, 300), (-335, -300))])], "yellow", {8: 175}, 19, "cross_lamps")
    s.beam(17, 0.1, "the smoke hangs low: a ceiling coming down", [("purple", [((-335, y), (335, y)) for y in (300, 220)]), ("white", [((-335, 120), (335, 120))])], "purple", {11: 205}, 19, "low_ceiling")
    s.beams(17, 1.45, "wipers", V, A, 1.5, 0, "Haze: wipers clear it")
    s.haze(17, 2.9, "rolling_swell", ("purple", "yellow"), "and it rolls back in", 20)
    s.beam(18, 0.1, "heavy eyelids", [("yellow", [((t * a, b), (t * c, d)) for t in (-1, 1) for a, b, c, d in ((45, 40, 120, -40), (120, -40, 260, -40), (260, -40, 335, 40))]), ("purple", [((-335, 150), (-45, 150)), ((45, 150), (335, 150))])], "yellow", {11: 170}, 20, "eyelids")
    s.beams(18, 1.45, "sump", V, W, 1.5, 1, "Haze: round it goes")
    s.beam(19, 0.1, "posts all round you", [("purple", [((x, -335), (x * 0.45, 335)) for x in (-330, -200, 200, 330)]), ("yellow", [((-70, -335), (-32, 335)), ((70, -335), (32, 335))])], "purple", {8: 172}, 21, "ring_of_posts")
    s.beams(19, 1.45, "crankshaft", V, A, 1.5, 1, "Haze: the crank turns over in the dark")
    s.beam(20, 0.1, "one lamp, left where it was", [("yellow", [((0, 335), (-120, -335)), ((0, 335), (120, -335)), ((-120, -335), (120, -335))])], "yellow", {8: 160}, 22, "one_lamp")
    s.beam(20, 1.2, "a bar across the door", [("purple", [((-335, -200), (335, 200))])], "purple", {11: 160}, 23, "barred")
    s.beam(20, 2.1, "and the other: no", [("purple", [((-335, -200), (335, 200))]), ("white", [((-335, 200), (335, -200))])], "purple", {8: 182}, 23, "barred_twice")
    s.beams(20, 3.4, "headlamps", V, W, 0.8, 1, "Haze: lamps")
    s.beam(21, 0.2, "wheel alignment: two lasers, out of true", [("yellow", [((-250, -335), (-120, 335)), ((250, -335), (90, 335))])], "yellow", {11: 150}, 24, "lasers_out")
    s.beam(21, 1.2, "nearer", [("yellow", [((-215, -335), (-160, 335)), ((215, -335), (140, 335))])], "yellow", {11: 150}, 24, "lasers_nearer")
    s.beam(21, 2.1, "dead straight", [("yellow", [((-180, -335), (-180, 335)), ((180, -335), (180, 335))]), ("white", [((-180, 0), (180, 0))])], "yellow", {8: 180}, 24, "lasers_true")
    tilt = lambda deg: [((-335 * cos(radians(deg)), -335 * sin(radians(deg))), (335 * cos(radians(deg)), 335 * sin(radians(deg))))]      # noqa: E731
    s.beam(21, 3.1, "a spirit level as wide as the wall, tipping", [("purple", tilt(24))], "purple", {11: 120}, 25, "level_tips")
    s.beam(22, 0.1, "back the other way", [("purple", tilt(-15))], "purple", {11: 120}, 25, "level_back")
    s.beam(22, 1.1, "nearly", [("purple", tilt(6))], "purple", {11: 120}, 25, "level_nearly")
    s.beam(22, 2.1, "level", [("yellow", [((-335, 0), (335, 0))]), ("white", [((-60, -46), (-60, 46)), ((60, -46), (60, 46))]), ("purple", [((-335, 90), (335, 90)), ((-335, -90), (335, -90))])], "yellow", {7: 170}, 25, "level_true")
    s.beam(23, 0.1, "three steps up", [("yellow", [((-335, -220), (-120, -220)), ((-120, -220), (-120, -60)), ((-120, -60), (100, -60)), ((100, -60), (100, 100)), ((100, 100), (335, 100))])], "yellow", {11: 160}, 26, "steps_up")
    s.beam(23, 0.9, "and three more", [("purple", [((-335, -60), (-120, -60)), ((-120, -60), (-120, 100)), ((-120, 100), (100, 100)), ((100, 100), (100, 260)), ((100, 260), (335, 260))])], "purple", {11: 175}, 26, "steps_higher")
    s.beam(23, 1.7, "a tick as big as the wall", [("yellow", [((-250, 10), (-90, -210)), ((-90, -210), (300, 270))]), ("white", [((-250, 60), (-90, -160)), ((-90, -160), (300, 320))])], "yellow", {8: 160}, 26, "big_tick")


def _second_lift(s: Score) -> None:
    """Bars 24-27: the hook again; the lift goes up another step."""
    s.drop(24, [m.spec(m.STAR12, color=A, rotate=250), m.spec(m.X, color=V, vmove=246, rotate=230), m.spec(m.WEDGES, color=A, rotate=246, zoom=205), m.spec(m.STAR8, color=V, rotate=250), m.spec(m.HOURGLASS, color=A, vmove=244, rotate=236), m.spec(m.SUN, "arcs", color=V, rotate=248)],
           "DROP: the lift again, faster", 2.2)
    s.pic(24, 2.4, "THE LIFT, two steps up: the drip stands under it", lift(2, ("yellow", "purple", "white")), {8: 176}, 28, "lift:2")
    s.beams(24, 3.8, "scissor_lift", A, V, 1.4, 2)
    s.icon(25, 1.2, "frozen_hatch", 0, ("purple", "yellow", "white"), "The car, frozen solid", 29, 310, {8: 174})
    s.title(25, 3.2)
    s.builtin(26, 0.8, "leaves blowing in", 30)
    s.haze(27, 0.9, "scissor_planes", ("purple", "yellow"), "two planes of light scissor under the car", 31)
    s.icon(27, 2.1, "smoke_ring_pipe", 1, ("yellow", "purple", "white"), "Smoke rings off the tail pipe", 31, 310, {8: 178})


def _test_day(s: Score) -> None:
    """Bars 28-35: verse 3, the bass out. White joins. A picture on every rhyme (beat 3, the clap) and one on the way to it."""
    a, b = CHROME, ("white", "purple", "yellow")
    s.beams(28, 0, "wheel_gun", W, V, 1.4, 1, "SLAM: the bass drops out: the wheel gun again")
    s.icon(28, 1.4, "drip_foot_pump", 1, ("purple", "yellow", "white"), "The drip on a foot pump, out of breath", 33, 305, {8: 176})
    s.icon(28, 3.4, "orbiting_hatch", 0, ("white", "purple", "yellow"), "The car leaves a planet behind", 34, 305, {11: 180}, word_=True)
    s.beams(29, 0.7, "headlamps", W, V, 1.3, 1)
    s.icon(29, 2.0, "kicked_tyre", 0, ("purple", "white", "yellow"), "The drip kicks a tyre", 35, 300, {8: 180})
    s.icon(29, 3.3, "car_on_the_mind", 0, ("purple", "white", "yellow"), "The car on its mind", 35, 305, {11: 200})
    s.beams(30, 0.6, "droplets", W, A, 1.0, 1)
    s.icon(30, 1.9, "exhaust_test", 1, ("white", "red", "purple"), "The exhaust test: too much", 36, 305, {11: 180})
    s.icon(30, 3.3, "works_time_clock", 0, ("yellow", "white", "purple"), "Clocking on", 37, 300, {8: 178})
    s.beams(31, 0.6, "crankshaft", W, A, 1.3, 2)
    s.icon(31, 1.85, "three_pistons", 0, ("white", "yellow", "purple"), "Three pistons, taking turns", 38, 300, {7: 172})
    s.icon(31, 3.15, "bench_grinder", 1, ("purple", "yellow", "white"), "Sparks off the grinder", 38, 305, {11: 215})
    s.beams(32, 0.5, "skidmarks", W, V, 1.3, 1)
    s.icon(32, 1.8, "small_pedal_car", 0, ("yellow", "purple", "white"), "The drip when it was small, in a pedal car", 39, 300, {8: 178})
    s.icon(32, 3.1, "open_boot", 0, a, "The boot open, tunes and tools jumping out", 39, 305, {8: 176})
    s.logo(33, 1.2, "knot_target", ("white", "purple"), {8: 178}, 40, "the target")
    s.icon(33, 3.1, "roundabout_sign", 0, ("purple", "white", "yellow"), "No way but round", 40, 310, {6: 180})
    s.beams(34, 0.45, "tread", W, A, 1.3, 1)
    s.icon(34, 1.7, "mirror_stare", 0, ("purple", "white", "yellow"), "Eyes in the mirror", 41, 305, {8: 178})
    s.icon(34, 3.1, "wire_muddle", 0, ("purple", "yellow", "white"), "Which wire goes where?", 41, 305, {11: 185})
    s.beams(35, 0.45, "wipers", W, V, 1.2, 1)
    s.icon(35, 1.6, "yard_camera", 1, b, "The yard camera, looking the other way", 42, 300, {8: 176})
    s.icon(35, 3.0, "flaming_tailpipe", 0, ("white", "yellow", "red"), "Flames off the tail pipe", 43, 310, {11: 200})


def _bass_alone(s: Score) -> None:
    """Bars 36-39: the kick is gone. A city in the smoke, then what the race needs, a thing a rhyme."""
    s.builtin(36, 0.3, "a city draws itself", 44)
    s.icon(37, 1.0, "flying_wheel", 0, ("yellow", "white", "purple"), "A wheel with wings", 46, 310, {8: 178})
    s.icon(37, 3.0, "drag_parachute", 0, ("white", "yellow", "purple"), "A drag car on its parachute", 47, 310, {11: 180})
    s.beams(38, 0.3, "sump", V, A, 1.2, 2)
    s.icon(38, 1.5, "mirror_dice", 0, ("yellow", "purple", "white"), "Fluffy dice", 48, 300, {8: 172})
    s.logo(38, 3.1, "knot_viewfinder", ("white", "yellow"), {8: 172}, 49, "in the camera's finder")
    s.icon(39, 1.0, "palm_on_a_pump", 0, ("purple", "yellow", "white"), "A pump that grew into a palm", 50, 305, {8: 168})
    s.icon(39, 2.7, "pepper_pot", 0, ("yellow", "red", "white"), "A pot of soup, two peppers in it", 51, 300, {11: 170})


def _race_night(s: Score) -> None:
    """Bars 40-43: kick and bass together. White and amber, hot; the beams get the downbeats."""
    s.beams(40, 0.1, "headlamps", W, A, 1.5, 2, "SLAM: kick and bass: every lamp on")
    s.icon(40, 1.5, "lamps_full_up", 0, ("purple", "white", "yellow"), "Full beam", 52, 315, {11: 200})
    s.icon(40, 3.1, "wheel_on_plinth", 0, ("yellow", "white", "purple"), "The guest of honour, on a plinth", 52, 305, {8: 180})
    s.beams(41, 0.45, "skidmarks", A, W, 1.3, 2)
    s.icon(41, 1.7, "sideways_stop", 0, ("white", "yellow", "purple"), "It arrives sideways", 53, 310, {8: 180})
    s.icon(41, 3.1, "sprung_hatch", 0, ("yellow", "white", "purple"), "It hops", 53, 310, {8: 184}, "corners")
    s.beams(42, 0.5, "wheel_gun", A, W, 1.2, 2)
    s.icon(42, 1.7, "hubcap_mirrorball", 0, ("white", "yellow", "purple"), "A hubcap for a mirror ball", 54, 315, {6: 190})
    s.icon(42, 3.1, "dash_route", 1, ("purple", "yellow", "white"), "The way there", 54, 300, {8: 176})
    s.beams(43, 0.45, "crankshaft", W, A, 1.2, 0)
    s.icon(43, 1.65, "singing_tool_chest", 1, ("yellow", "white", "purple"), "The tool chest sings", 55, 305, {11: 215})


def _slick_lit(s: Score) -> None:
    """Bars 44-47: the peak and the only rainbow: light hits the oil."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(44, [m.spec(m.STAR12, color=six[5], rotate=250), m.spec(m.WAVY_RING, "arcs", color=six[0], rotate=246, zoom=205), m.spec(m.WEDGES, color=six[1], rotate=248), m.spec(m.SUN, "arcs", color=six[2], rotate=250), m.spec(m.STAR8, color=six[3], rotate=250, zoom=210),
                m.spec(m.PETALS, "arcs", color=six[4], rotate=250)], "DROP: light hits the oil: every colour at once", 2.2)
    s.pic(44, 2.4, "THE SLICK, all its colours", slick(6, SIX, 336, 3, 18), {6: 222, 8: 196}, 57, "slick:3")
    s.beams(44, 3.8, "droplets", W, W, 1.4, 1)
    s.pic(45, 1.8, "THE LIFT goes through the roof", lift(3, SIX, True), {8: 194}, 58, "lift:3", least=0.7)
    s.beams(45, 3.2, "tread", W, W, 1.2, 2)
    s.logo(46, 0.5, "knot_rainbow", SIX[:2], {8: 198}, 59)
    s.beams(46, 1.8, "cogwheels", W, W, 1.2, 3)
    s.icon(46, 3.0, "drip_dance", 3, SIX, "The drip jumps, a colour a limb", 59, 300, {8: 190}, "rays")
    s.title(47, 0.6)
    s.beams(47, 2.1, "wheel_gun", W, W, 1.9, 3)


def _shut_up_shop(s: Score) -> None:
    """Bars 48-51: the drums stop. Tail lights, a wave, two plates, the shutter, a drop."""
    s.rainbow = False
    s.icon(48, 0.1, "going_tail_lights", 0, ("purple", "red", "yellow"), "Tail lights", 60, 310, {11: 120})
    s.icon(48, 1.7, "going_tail_lights", 1, ("purple", "red", "yellow"), "Further off", None, 310, {11: 120})
    s.icon(48, 3.2, "drip_farewell", 0, ("purple", "yellow", "white"), "The drip waves it off", None, 295, {11: 135})
    s.pic(49, 0.9, f"Credit: {MAKER} on a number plate", plate(MAKER, 100, "yellow"), {11: 105}, None, "credit", MAKER)
    s.pic(50, 0.3, f"Credit: {GUEST} on a number plate", plate(GUEST, 130, "white"), {11: 105}, None, "credit", GUEST)
    s.title(51, 0.0)
    s.pic(51, 2.7, "The last drop", _lines([[[0, 150], [-14, 100], [-32, 62], [-30, 34], [0, 20], [30, 34], [32, 62], [14, 100], [0, 150]]], "yellow") + slick(1, ("purple",), 200, 3, 14, -200, 0.25), {11: 90}, None, "slick:1")
    s.dark(bar(END), "dark as the loop stops")


PARTS = (_open_up, _the_job, _first_lift, _smoked_out, _second_lift, _test_day, _bass_alone, _race_night, _slick_lit, _shut_up_shop)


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
