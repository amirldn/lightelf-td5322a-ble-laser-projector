"""People Ain't Dancing, Billen Ted with Kah-Lo: a row of wallflowers unroot one by one, until the wall itself dances.

    .venv/bin/python -m shows.tracks.people_aint_dancing             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.people_aint_dancing --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.people_aint_dancing --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.people_aint_dancing --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (154.860 s decoded, the row's own length)
  Tempo    Kick, clap and hat combs all fit 125.00 BPM. A bar is 1.92 s, 80 of them.
  Bar one  0.225 s. In the drums-only bars 72-78 the click of every kick sits 0.004-0.005 s after 0.220 + 0.48 n, and the low end's rise keeps
           the same distance from that grid (0.038 s, filter included) in all seven sections with drums, so nothing drifts. It is a bar line and
           not another beat because the full drums enter on it at 8, 24, 32, 48 and 64, the claps fall on beats 1 and 3, and both breaks open on it.
  Drums    Four on the floor, claps on 1 and 3, hats between. The bass answers in a two-bar round: beats .75 and 1.5, then .5, 1.5, 1.75, 2.5 and
           3.5 (read by folding bars 72-77 over each other). STABS holds it, and the lists here step on it.
  Whoops   A tone slides up through the last half beat of bars 2, 6, 10, 14, 22, 26, 30, 38, 50, 54, 58, 62, 66, 70 and 78 and lands on the bar line.
           Out of 30, 62 and 78 it is a siren that hangs over a bar with no drums, then falls.
  Holes    No kick or bass in 16-23 and 40-47. In 7, 23, 31, 47, 63 and 79 the drums are out altogether; three kicks bring them back in 23 and 47.
  Voice    The refrain starts on beat 1.45 (within 0.02 beat in all 24 of them) and its last word is on beat 3. The long line starts on beat 2.93 of
           the bar before; the word everything hangs on is near beat 1.5 of the next. Starts come from the harmonic part of the voice band,
           checked on spectrograms; the web timings run up to half a beat off either way. Words inside a line are good to a quarter
           beat, and to half a beat in the bridge (56-62) and the spoken aside (44-45).

  bars     what is heard                      what is seen
  0-7      the loop through a wall, refrain   GREEN AND WHITE. Five wallflowers in a row by the wall. A root twitches; one looks; the frock with its tag
  8-15     verse 1, full drums                DROP. What they would do if they could: parasol, pineapple, sweatband, a watering can with fruit on it, a rosette. The
                                              dark club. On bar 15 the daisy pulls up its roots
  16-23    drums out, sung                    HAZE ONLY, but for the title: beams that bounce, blades, a doorway, a corridor. RISER. The bulb goes out
  24-31    the refrain                        DROP. PINK comes in. The daisy dances alone, a new step each refrain; the tulip follows
  32-39    verse 2                            DROP. A daisy at peace, a flat speaker, new shoes, springs, tape deck, masks, a bouquet; the sunflower is out
  40-47    drums out, sung                    Three holes. The kangaroo (built-in), a deckchair that folds, a moon in a bow tie, a chair the poppy won't sit on. RISER. The bulb goes out
  48-55    the refrain                        DROP. They dance in twos and threes; the carnation comes out: an empty bed. A lotus (built-in)
  56-63    bridge: steps called out           Shimmy left, shimmy right, a dancer (built-in), side to side, a step chart. The wall lifts a foot
  64-71    the refrain, last time             PEAK, THE ONLY RAINBOW. The wall dances
  72-79    drums, then the voice alone        Pink and green, thinning: credits, the title with its middle word struck out, a bow; the bulb goes out

THE MOTIF is the row: five in the ground, then four, then two, then nobody. Every flower leaves a hole, and is on the dance floor from then on.
THE LEAD is the daisy: first to look, first out, and the one who shows the steps. The wall is the surprise: it is behind them all night and moves last.
A LINE THAT KEEPS COMING BACK: the long one gets another lamp each time (`PLACES`): a dark club, a bulb, a still mirror ball, a string with
one lantern lit... Before a drop the lamp goes out ON the sung word, and the rest of that line is heard in the dark. The show ends that way.
A WORD THAT KEEPS COMING BACK: `the_word(k)` prints the title's last word another way each time, its letters learning to hop.
COLOUR: green and white is standing about, pink (the laser's purple) is dancing. Three at most, but for PEAK to CALM.
TYPE: Futural, each letter on its own feet. Its frames only ever bend: a word that turns reads backwards.
NOT the other flower shows: these have legs, arms and steps, and the lists play this song's own bass line.
WORDS: the page is optional, read at runtime; WORDS lets three plain words through by digest. Pictures and times are the same without it.
Lines about drink or being sexy get fruit, a watering can, a moon in a bow tie, a chair. No size pulse anywhere.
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

TITLE = "People Ain't Dancing (feat. Kah-Lo)"
ARTIST = "Billen Ted, Kah-Lo"
AUDIO = "music/people-aint-dancing.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "people-aint-dancing-lyrics.txt"
DURATION = 154.86

BPM = 125.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.225
END = 80
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 1.1                                # the dark before a drop: from the word the lamp goes out on
LIT = 1.5                                     # the beat of the last bar before a drop on which the lamp goes out
G = m.Grid(BPM)

SECTIONS = ((-1, "dark"), (0, "against the wall"), (8, "verse 1"), (16, "break 1: haze"), (24, "refrain: one out"), (32, "verse 2"), (40, "break 2"),
            (48, "refrain: all out"), (56, "bridge: steps"), (64, "the wall dances: RAINBOW"), (72, "drums, credits"), (79, "lights out"))
DROPS = (8, 24, 32, 48, 64)
PEAK, CALM = 64, 72                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("people-aint-dancing")
DRUMS = ((8, 15), (24, 31), (32, 39), (48, 55), (56, 63), (64, 72))
TOP = {8: 200, 11: 230}                       # the fastest a picture turns or bends and still reads
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
WORD = "DANCING"
MAKER, GUEST = "BILLEN TED", "KAH-LO"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
SHY, PINK, BRICK = ("white", "white", "green"), ("purple", "white", "green"), ("white", "green", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  break 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_refrains = lambda n, count=3: tuple((n + i, 1.45) for i in range(count))          # noqa: E731
_long = lambda n: ((n - 1, 2.93),)                                                  # noqa: E731    the long line, whose lamp is on bar n

ONSETS = (*_refrains(0), *_refrains(4), (7, 0.1),
          (8, 0.4), (9, 0.4), (10, 0.35), (10, 3.6), (11, 2.9), (13, 0.05), (14, 0.4), *_long(15),
          (15, 2.1), (16, 2.93), (17, 2.9), (18, 2.9),
          *_long(23), *_refrains(24), *_long(27), *_refrains(28), *_long(31),
          (32, 0.26), (32, 2.93), (33, 3.57), *_long(35), (35, 3.6), (36, 2.93), (37, 3.86), *_long(39),
          (39, 2.3), (40, 2.85), (41, 2.85), (42, 2.9), (44, 0.86),
          *_long(47), *_refrains(48), *_long(51), *_refrains(52), *_long(55),
          (56, 0.43), (57, 0.43), (58, 2.05), (61, 1.45),
          *_refrains(64), *_refrains(68), *_long(71), *_long(79))
SUNG = 3.0                                    # the beat the refrain's last word falls on
THE_LONG_ONE = {i: n + 1 for i, (n, beat) in enumerate(ONSETS) if beat == 2.93 and n + 1 in (15, 23, 27, 31, 35, 39, 47, 51, 55, 71, 79)}    # line: bar of its lamp

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {13: (-1, "305238273bb0"), 37: (-1, "392222f99a75"), 50: (-1, "5fce9515359f")}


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


def slot_report(lyrics: str | None = None) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- the flowers: a head, a face, a stem, two leaves for arms, two roots for legs (a box of -100..100, y up) -----------------------------
# role 0 the head, 1 the face, 2 the green parts

_arc, _all = icons.arc, icons.arrange


def _polar(r: float, deg: float, x: float = 0, y: float = 0) -> list:
    return [x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    return [_polar(a, deg, x, y), _polar(b, deg, x, y)]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


HEADS = {"daisy": [_polar(r, 60 * i + d + 30) for i in range(6) for r, d in ((21, -30), (38, -15), (38, 15))] + [_polar(21, 0)],
         "tulip": [[-27, 34], [-31, -4], [-14, -28], [14, -28], [31, -4], [27, 34], [13, 12], [0, 36], [-13, 12], [-27, 34]],
         "sunflower": [_polar((40, 25)[i % 2], 18 * i + 90) for i in range(21)],
         "carnation": [[-9, -30], [-38, 8], [-29, 25], [-19, 14], [-10, 33], [0, 18], [10, 33], [19, 14], [29, 25], [38, 8], [9, -30], [-9, -30]],
         "poppy": [[-38, 6], [-28, 30], [-10, 24], [0, 36], [10, 24], [28, 30], [38, 6], [22, -22], [0, -30], [-22, -22], [-38, 6]]}
KINDS = tuple(HEADS)

# pose: head's lean, lift off the floor, left and right arm (degrees), left and right leg (knee, foot; from the hip)
POSES = {"stand": (0, 0, 215, -35, ((-9, -28), (-12, -56)), ((9, -28), (12, -56))),
         "sway": (-20, 0, 165, 38, ((-4, -30), (-16, -56)), ((26, -26), (18, -56))),
         "jump": (0, 26, 155, 25, ((-34, -10), (-20, -34)), ((34, -10), (20, -34))),
         "kick": (-14, 4, 172, 34, ((-6, -30), (-10, -60)), ((34, -2), (66, 10))),
         "shimmy": (8, 0, 165, -28, ((-20, -26), (-14, -56)), ((20, -26), (14, -56))),
         "point": (16, 0, 222, 22, ((-24, -24), (-34, -56)), ((12, -28), (10, -56))),
         "wide": (0, -10, 178, 2, ((-34, -14), (-52, -46)), ((34, -14), (52, -46))),
         "cross": (10, 0, 168, 192, ((14, -26), (24, -56)), ((-10, -28), (-14, -56))),
         "bow": (52, 0, 200, -60, ((-8, -28), (-10, -56)), ((10, -28), (12, -56)))}


def _leaf(x: float, y: float, deg: float, long: float = 46) -> list:
    """A leaf held out like an arm."""
    return [[x, y], _polar(long * 0.55, deg + 22, x, y), _polar(long, deg, x, y), _polar(long * 0.55, deg - 22, x, y), [x, y]]


def _face(x: float, y: float, mood: str = "glad", look: float = 0) -> list:
    eyes = [(1, [[x + s * 9 + look, y + 8], [x + s * 9 + look, y + (1 if mood != "shut" else 7)]]) for s in (-1, 1)] if mood != "shut" else \
        [(1, [[x + s * 9 - 4, y + 5], [x + s * 9 + 4, y + 5]]) for s in (-1, 1)]
    dip = {"glad": -7, "shut": -5, "flat": 0, "sad": 5}[mood]
    return eyes + [(1, [[x - 9, y - 7], [x, y - 7 + dip], [x + 9, y - 7]])]


def _flower(kind: str, pose: str = "stand", flip: bool = False, mood: str = "glad", arms: tuple | None = None) -> list:
    """One of the five, on its feet."""
    lean, lift, left, right, *legs = POSES[pose]
    left, right = arms or (left, right)
    hip, neck = (0, -36 + lift), (lean, 16 + lift + (-34 if pose == "bow" else 0))
    head = (lean * 1.15, neck[1] + (28 if kind != "daisy" else 22))
    out = [(0, [[head[0] + p[0], head[1] + p[1]] for p in HEADS[kind]]), *_face(head[0], head[1] - (4 if kind == "tulip" else 0), mood)]
    waist = (-lean * 0.45, -8 + lift)
    out.append((2, [list(neck), list(waist), list(hip)]))
    out += [(2, _leaf(waist[0], waist[1] + 6, d)) for d in (left, right)]
    for s, (knee, foot) in zip((-1, 1), legs):
        out.append((2, [list(hip), [hip[0] + knee[0], hip[1] + knee[1]], [hip[0] + foot[0], hip[1] + foot[1]], [hip[0] + foot[0] + s * 13, hip[1] + foot[1]]]))
    return [(role, [[-x, y] for x, y in st]) for role, st in out] if flip else out


def _planted(kind: str, mood: str = "flat", look: float = 0, y: float = 0) -> list:
    """The same flower still in the ground, its leaves hanging."""
    return [(0, [[p[0], p[1] + 44 + y] for p in HEADS[kind]]), *_face(0, 44 + y, mood, look), (2, [[0, (22 if kind == "daisy" else 14) + y], [4, -30], [0, -74]]),
            (2, _leaf(2, -26 + y / 2, 228, 38)), (2, _leaf(2, -26 + y / 2, -48, 38))]


def _hole(x: float, y: float, s: float = 1.0) -> list:
    return [(2, _arc(x, y, 14 * s, 5 * s, 0, 360, 6))]


# --- the row by the wall -----------------------------------------------------------------------------------------------------------------

_SMALL = {"daisy": [_polar(17, 60 * i) for i in range(7)], "tulip": [[-13, 15], [-12, -8], [0, -15], [12, -8], [13, 15], [0, 3], [-13, 15]],
          "sunflower": [_polar((21, 11)[i % 2], 36 * i + 90) for i in range(11)], "carnation": [[-4, -14], [-19, 5], [-9, 16], [0, 5], [9, 16], [19, 5], [4, -14], [-4, -14]],
          "poppy": [[-18, 4], [-9, 16], [9, 16], [18, 4], [0, -14], [-18, 4]]}
ROW = ("carnation", "tulip", "daisy", "sunflower", "poppy")
LEAVES = ("daisy", "tulip", "sunflower", "poppy", "carnation")                      # the order they get out in


def _row(k: int = 0) -> list:
    """Five wallflowers in a bed by the wall; the first k of LEAVES have gone and left holes."""
    k %= 6
    gone = LEAVES[:k]
    out = [(1, [[-104, -62], [104, -62]])]
    for i, kind in enumerate(ROW):
        x = -84 + 42 * i
        if kind in gone:
            out += _hole(x, -74, 0.9)
            continue
        y = (30, 16, 34, 24, 14)[i]
        out += [(0, [[x + p[0], y + p[1]] for p in _SMALL[kind]]), (2, [[x, y - 14], [x + (3, -3)[i % 2], -62]]), (2, [[x + (3, -3)[i % 2], -48], [x + (16, -16)[i % 2], -28]])]
    return out + [(1, [[-104, 74], [104, 74]])] + ([(1, [[x, 74], [x, 92]]) for x in (-60, 0, 60)] if k < 3 else [(1, [[x, 74], [x, 92]]) for x in (-60, 60)])


def _shy(k: int = 0) -> list:
    """The daisy in the ground: 0 staring ahead, 1 looking across, 2 one root out, 3 up and out, crumbs falling."""
    k %= 4
    if k < 2:
        return _planted("daisy", "flat", (0, 5)[k]) + [(1, [[-70, -74], [70, -74]])] + ([(1, _arc(62, 70, 11, 13, 150, -60, 5)), (1, [[66, 48], [66, 44]])] if k else [(1, [[-70, -86], [-40, -86]]), (1, [[36, -86], [66, -86]])])
    if k == 2:
        return _planted("daisy", "flat", 3, 8) + [(1, [[-70, -74], [-14, -74]]), (1, [[14, -74], [28, -74]]), (2, [[2, -52], [26, -40], [48, -58], [60, -52]]), *[(1, [[x, y], [x + 5, y + 5]]) for x, y in ((30, -26), (62, -34), (52, -80))]]
    up = [(r, [[x, y + 14] for x, y in st]) for r, st in _flower("daisy", "jump")]
    return up + _hole(0, -88, 1.9) + [(1, [[x, y], [x + 6, y - 6]]) for x, y in ((-34, -58), (30, -62), (-8, -70))]


STEPS = (("sway", False), ("sway", True), ("jump", False), ("kick", False), ("kick", True), ("point", False), ("cross", True), ("wide", False))


def _dancer(kind: str):
    def draw(k: int = 0) -> list:
        pose, flip = STEPS[k % len(STEPS)]
        return _flower(kind, pose, flip, "shut" if pose == "wide" else "glad")
    draw.__name__ = draw.__qualname__ = f"_{kind}_steps"
    return draw


def _uproot(kind: str):
    """Out of the ground in one go: 0 straining, 1 out, over its own hole."""
    def draw(k: int = 0) -> list:
        if k % 2 == 0:
            return _planted(kind, "flat", 0, 6) + [(1, [[-60, -74], [60, -74]]), *[(1, _ray(0, 44, d, 54, 68)) for d in (30, 90, 150)]]
        return [(r, [[x, y + 12] for x, y in st]) for r, st in _flower(kind, "jump")] + _hole(0, -86, 1.8) + [(1, [[x, -56], [x * 1.3, -64]]) for x in (-26, 26)]
    draw.__name__ = draw.__qualname__ = f"_{kind}_uproots"
    return draw


def _two(k: int = 0) -> list:
    """Daisy and tulip together: 0 away from each other, 1 towards, 2 both up."""
    k %= 3
    a, b = ((("sway", False), ("sway", True)), (("sway", True), ("sway", False)), (("jump", False), ("jump", False)))[k]
    return _slim(_all(_flower("daisy", *a), scale=0.72, dx=-48, dy=(0, 0, 8)[k])) + _slim([(0 if r == 1 else r, s) for r, s in _all(_flower("tulip", *b), scale=0.72, dx=50)], 1)


def _slim(parts: list, head: int | None = None) -> list:
    """A flower for a small place: no face, leaves as single lines."""
    out = []
    for i, (role, st) in enumerate(parts):
        if i in (1, 2, 3):
            continue
        out.append((head if i == 0 and head is not None else role, [st[0], st[2]] if len(st) == 5 else st))
    return out


def _conga(k: int = 0) -> list:
    """Three in a line, all on the same foot, then on the other."""
    k %= 2
    out = []
    for i, kind in enumerate(("tulip", "carnation", "poppy")):
        x, y, d = -62 + 58 * i, (0, 10)[(i + k) % 2], (1, -1)[k]
        out += [(i % 2, [[x + 6 * d + 1.5 * p[0], y + 46 + 1.5 * p[1]] for p in _SMALL[kind]]), (2, [[x + 6 * d, y + 24], [x, y - 34]]), (2, [[x + 3 * d, y], [x + 34, y + 14]]),
                (2, [[x + 22 * d, y - 82], [x + 16 * d, y - 58], [x, y - 34], [x - 12 * d, y - 60], [x - 8 * d, y - 86]])]
    return out


# --- the wall ----------------------------------------------------------------------------------------------------------------------------

def _wall(k: int = 0) -> list:
    """The brick wall: 0 just a wall, 1 it opens its eyes and lifts a foot, 2 leans left, 3 leans right, 4 jumps, arms up, 5 a bow."""
    k %= 6
    if k == 0:
        return [(0, _rect(92, 60)), *[(1, [[-92, y], [92, y]]) for y in (-30, 0, 30)], *[(1, [[x, y], [x, y + 30]]) for y, xs in ((-60, (-46, 0, 46)), (-30, (-69, -23, 23, 69)), (0, (-46, 0, 46)), (30, (-69, -23, 23, 69))) for x in xs]]
    skew, lift = ((0, 0), (-22, 0), (22, 0), (0, 22), (0, -8))[k - 1]
    at = lambda x, y: [x + skew * (y + 40) / 100, y + lift]                                                             # noqa: E731
    top = 74 if k != 5 else 52
    out = [(0, [at(-70, -40), at(-70, top), at(70, top), at(70, -40), at(-70, -40)])]
    out += [(1, [at(-70, y), at(70, y)]) for y in (0, 40)] + [(1, [at(x, y), at(x, y2)]) for x, y, y2 in ((-24, 40, top), (24, 40, top), (-48, 0, 40), (48, 0, 40), (0, -40, -26))]
    out += [(2, [at(s * 18, 30), at(s * 18, 18)]) for s in (-1, 1)] + [(2, [at(-18, -8), at(0, -20), at(18, -8)] if k != 1 else [at(-12, -14), at(12, -14)])]
    feet = {1: (((-40, -92), (-54, -92)), ((52, -62), (70, -66))), 2: (((-30, -92), (-46, -92)), ((58, -84), (74, -76))), 3: (((-58, -84), (-74, -76)), ((30, -92), (46, -92))),
            4: (((-56, -52), (-70, -62)), ((56, -52), (70, -62))), 5: (((-36, -92), (-52, -92)), ((36, -92), (52, -92)))}[k]
    out += [(0, [at(s * 36, -40), [s * 36 + (f[0][0] - s * 36) * 0.6 + s * 6, -66 + lift], list(f[0]), list(f[1])]) for s, f in zip((-1, 1), feet)]
    hands = {1: ((-100, -12), (100, -12)), 2: ((-104, 62), (104, 4)), 3: ((-104, 4), (104, 62)), 4: ((-100, 92), (100, 92)), 5: ((-104, 24), (60, -30))}[k]
    return out + [(0, [at(s * 70, 20), [s * 92, (14, 30, 12, 40, 6)[k - 1]], [h[0], h[1]]]) for s, h in zip((-1, 1), hands)]


# --- the lamps: one for each time the long line comes round (role 0 the lamp, 1 its light, 2 the rest) ------------------------------------

def _bulb(k: int = 0) -> list:
    """A bare bulb on its flex with a pull cord: 0 off, 1 lit."""
    out = [(2, [[0, 100], [0, 56]]), (0, [[-12, 56], [12, 56], [12, 38], [-12, 38], [-12, 56]]), (0, [[-12, 38], [-34, 10], [-36, -14], [-20, -38], [0, -45], [20, -38], [36, -14], [34, 10], [12, 38]]), (2, [[52, 100], [54, 20], [54, 6]])]
    if k % 2:
        return out + [(1, _ray(0, -6, d, 56, (92, 76)[i % 2])) for i, d in enumerate((-90, -50, -130, -10, 190, 30, 150))] + [(1, [[-12, -8], [-5, 8], [4, -8], [12, 8]])]
    return out + [(1, [[-10, -6], [-4, 4], [4, -6], [10, 4]])]


def _club(k: int = 0) -> list:
    """A little club: 0 dark, a sign on its door, 1 every window lit."""
    k %= 2
    out = [(0, [[-84, -84], [-84, 40], [-50, 40], [-50, 66], [50, 66], [50, 40], [84, 40], [84, -84], [-84, -84]]), (2, [[-18, -84], [-18, -24], [18, -24], [18, -84]]), *[(2 if not k else 1, _rect(13, 15, x, 0)) for x in (-52, 52)]]
    if not k:
        return out + [(2, _rect(34, 9, 0, 46)), (1, _rect(11, 6, 0, -48)), (1, _arc(80, 82, 14, 14, 60, 300, 6))]
    return out + [(1, _rect(34, 9, 0, 46)), (1, [[0, -24], [0, -84]])] + [(1, _ray(0, 40, d, 58, 84)) for d in (45, 70, 90, 110, 135)] + [(1, _ray(s * 88, 0, d, 8, 24)) for s, d in ((1, 0), (-1, 180), (1, -40), (-1, 220))]


def _mirror(k: int = 0) -> list:
    """A mirror ball: 0 hanging still in the dark, a spider come down beside it, 1 turning, throwing light."""
    k %= 2
    out = [(2, [[0, 100], [0, 46]]), (0, _arc(0, -4, 50, 50, 90, 450, 14)), (0, _arc(0, -4, (20, 28)[k], 50, 90, 450, 10)), *[(0, [[-(50 ** 2 - y * y) ** 0.5, y - 4], [(50 ** 2 - y * y) ** 0.5, y - 4]]) for y in (-22, 22)]]
    if k:
        return out + [(1, _ray(0, -4, d, 60, 98)) for d in (-90, -52, -128, -14, 194, 24, 156)]
    return out + [(2, [[70, 100], [70, 22]]), (1, _arc(70, 12, 9, 9, 90, 450, 6)), (1, [[54, 22], [60, 14], [54, 0]]), (1, [[86, 22], [80, 14], [86, 0]])]


def _lanterns(k: int = 0) -> list:
    """Four paper lanterns on a string: 0 only one of them lit, 1 all of them."""
    k %= 2
    out = [(2, [[-104, 74], [-60, 50], [0, 40], [60, 50], [104, 74]])]
    for i, (x, y) in enumerate(((-72, 26), (-24, 12), (24, 12), (72, 26))):
        out.append((0, [[x, y + 18], [x - 17, y + 4], [x - 17, y - 14], [x, y - 28], [x + 17, y - 14], [x + 17, y + 4], [x, y + 18]]))
        if k or i == 2:
            out += [(1, _ray(x, y - 5, d, 30, 44)) for d in ((-90,) if k and i % 2 else (-60, -120))] + [(1, [[x, y + 4], [x, y - 14]])]
    return out


def _moth(k: int = 0) -> list:
    """A street lamp, out, and the moth that waits by it; then lit, the moth dancing."""
    k %= 2
    out = [(0, [[-46, -96], [-46, 62], [-34, 80], [6, 80]]), (0, [[-6, 80], [-16, 58], [40, 58], [28, 80], [-6, 80]]), (0, [[-62, -96], [-30, -96]])]
    x, y = ((52, 4), (30, -8))[k]
    moth = [(2, [[x, y], [x - 20, y + 16], [x - 18, y - 8], [x, y], [x + 20, y + 16], [x + 18, y - 8], [x, y]]), (2, [[x, y + 10], [x, y - 10]])]
    return out + moth + ([(1, [[-10, 48], [-26, -60]]), (1, [[34, 48], [74, -60]]), (1, _arc(24, -66, 52, 12, 180, 360, 6)), (1, [[2, 48], [0, 30]])] if k else [(1, [[2, 50], [22, 50]]), (1, [[x - 34, y - 26], [x - 24, y - 20]]), (1, [[x + 24, y - 24], [x + 34, y - 18]])])


def _torch(k: int = 0) -> list:
    """A torch: 0 shaken, nothing comes out, 1 a beam, dust dancing in it."""
    k %= 2
    out = _all([(0, [[-92, 14], [-30, 14], [-10, 30], [6, 30], [6, -30], [-10, -30], [-30, -14], [-92, -14], [-92, 14]]), (2, [[-66, 14], [-48, 14], [-48, 20], [-66, 20], [-66, 14]]), (2, [[-30, 14], [-30, -14]])], turn=(18, 4)[k], dx=(6, -4)[k])
    if k:
        return out + [(1, [[8, 28], [104, 70]]), (1, [[8, -26], [104, -62]]), *[(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((44, 10), (72, -20), (80, 28))]]
    return out + [(1, _arc(-40, 0, 84, 84, a, a + 22, 3)) for a in (150, 206)] + [(1, [[44, 44], [58, 58], [72, 44], [58, 30], [44, 44]])]


def _table_light(k: int = 0) -> list:
    """A table lamp with its plug out; then plugged in and glowing."""
    k %= 2
    out = [(0, [[-26, 84], [26, 84], [52, 24], [-52, 24], [-26, 84]]), (2, [[0, 24], [0, -8], [-16, -28], [-16, -52], [0, -64], [16, -52], [16, -28], [0, -8]]), (2, [[-32, -70], [32, -70]])]
    if k:
        return out + [(1, _ray(0, 20, d, 60, 96)) for d in (-20, 10, 40, 140, 170, 200)] + [(1, [[-22, 14], [-30, -4]]), (1, [[22, 14], [30, -4]]), (2, [[32, -70], [70, -80], [100, -70]])]
    return out + [(2, [[32, -70], [54, -84], [70, -66]]), (1, [[70, -56], [70, -76], [84, -76], [84, -56], [70, -56]]), (1, [[84, -61], [94, -61]]), (1, [[84, -71], [94, -71]])]


def _chandelier(k: int = 0) -> list:
    """A chandelier: 0 five cold candles, 1 all burning."""
    k %= 2
    out = [(2, [[0, 100], [0, 30]]), (0, _arc(0, 30, 76, 56, 180, 360, 8)), (0, _arc(0, 30, 38, 56, 180, 360, 6)), (0, [[-8, -26], [0, -44], [8, -26]])]
    for x in (-76, -38, 38, 76):
        out.append((2, [[x - 7, 30], [x - 7, 52], [x + 7, 52], [x + 7, 30]]))
        out.append((1, [[x, 58], [x - 7, 70], [x, 88], [x + 7, 70], [x, 58]] if k else [[x, 52], [x + 2, 60]]))
    return out


# --- the things the verses name ------------------------------------------------------------------------------------------------------------

def _frock(k: int = 0) -> list:
    """A petal frock on a hanger, its price still on it, swinging."""
    k %= 2
    body = [(2, [[0, 76], [-34, 58], [34, 58], [0, 76]]), (2, [[0, 76], [0, 86], [8, 94], [16, 86]]), (0, [[-24, 58], [-20, 30], [-14, 8], [-52, -58], [-34, -70], [-18, -58], [0, -72], [18, -58], [34, -70], [52, -58], [14, 8], [20, 30], [24, 58]]), (0, [[-24, 58], [0, 38], [24, 58]]), (1, [[-14, 8], [14, 8]])]
    tag = [(1, [[14, 8], [50, 6]]), (1, [[50, 14], [62, 22], [92, 22], [92, -8], [62, -8], [50, 0], [50, 14]]), (1, [[70, 7], [82, 7]])]
    return _all(body + tag, turn=(-7, 9)[k])


def _parasol(k: int = 0) -> list:
    """A parasol, a bucket and the sun; the sun is higher on the second step."""
    y = (48, 66)[k % 2]
    out = [(0, [[-92, 16], [-70, 52], [-30, 66], [10, 52], [32, 16], [-92, 16]]), (0, [[-30, 66], [-50, 16]]), (0, [[-30, 66], [-10, 16]]), (2, [[-30, 16], [-24, -76]]), (1, _arc(68, y, 17, 17, 0, 360, 9))]
    out += [(1, _ray(68, y, d + 20 * (k % 2), 23, 33)) for d in range(0, 360, 60)]
    return out + [(2, [[-100, -76], [-50, -70], [40, -78], [100, -72]]), (0, [[30, -38], [36, -72], [64, -72], [70, -38], [30, -38]]), (0, _arc(50, -38, 20, 22, 180, 0, 5))]


def _pineapple(k: int = 0) -> list:
    """A pineapple with a straw in it; on the second step half of it has gone and it tips."""
    k %= 2
    out = [(0, _arc(0, -32, 42, 58, 60, 480, 14)), *[(1, [[a, -32 + b], [c, -32 + d]]) for a, b, c, d in ((-38, 20, 24, -46), (-22, 46, 38, -16), (38, 20, -24, -46), (22, 46, -38, -16))],
           (2, [[-20, 22], [-46, 50], [-16, 42], [-22, 82], [0, 50], [22, 82], [16, 42], [46, 50], [20, 22]]), (1, [[26, 16], [58, 84], [86, 92]])]
    return _all(out, turn=(0, -14)[k], scale=(1.0, 0.94)[k]) + ([(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((84, 40), (74, 60))] if k else [])


def _sweatband(k: int = 0) -> list:
    """The sunflower working out in a sweatband, drops flying."""
    k %= 2
    out = [(r, [[x, y] for x, y in st]) for r, st in _flower("sunflower", ("wide", "jump")[k], False, "flat")]
    y = (36, 72)[k]
    return out + [(1, [[-26, y + 12], [26, y + 12]]), (1, [[-22, y + 20], [22, y + 20]])] + [(1, [[s * a, b], [s * (a + 8), b + 10]]) for s in (-1, 1) for a, b in ((54, y + 8), (62, y + 28))]


def _can(k: int = 0) -> list:
    """The flowers' round: a watering can with a slice of orange on its rim, then pouring."""
    k %= 2
    can = [(0, [[-36, -40], [-36, 24], [30, 24], [30, -40], [-36, -40]]), (0, [[30, -20], [68, 20], [62, 30], [84, 16], [68, 20]]), (0, _arc(-36, -6, 28, 26, 90, 270, 6)), (0, _arc(-3, 24, 26, 30, 180, 0, 5)),
           (1, _arc(-34, 36, 19, 19, 0, 360, 9)), *[(1, _ray(-34, 36, d, -14, 14)) for d in (30, 90, 150)]]
    drops = [(2, [[a, b], [a + 3, b - 14]]) for a, b in (((78, -6), (90, -20), (74, -34), (94, -50), (80, -66)) if k else ((84, 2),))]
    return _all(can, turn=(6, -22)[k], dx=(-6, -12)[k], dy=(0, 22)[k]) + drops + ([(2, [[62, -92], [78, -78], [84, -92]])] if k else [(2, [[-60, -56], [60, -56]])])


def _clever(k: int = 0) -> list:
    """The tulip in round glasses and a bow tie; then with an eyebrow up."""
    k %= 2
    out = [(0, [[p[0] * 2.1, p[1] * 1.9 + 24] for p in HEADS["tulip"]]), *[(1, _arc(s * 23, 26, 17, 17, 0 if s < 0 else 180, 360 if s < 0 else 540, 8)) for s in (-1, 1)], (1, [[-6, 26], [6, 26]])]
    out += [(1, [[s * 23 + 6 * (k * 2 - 1), 31], [s * 23 + 6 * (k * 2 - 1), 21]]) for s in (-1, 1)] + [(1, [[-14, -8], [2, -14 - 4 * k], [18, -4]])]
    return out + [(2, [[0, -44], [-30, -28], [-30, -60], [30, -28], [30, -60], [0, -44]]), (2, [[0, -52], [4, -98]])] + ([(1, [[8, 60], [22, 68], [36, 60]])] if k else [])


def _rosette(k: int = 0) -> list:
    """First prize at the flower show: a rosette, its ribbons swinging."""
    s = (1, -1)[k % 2]
    ring = [_polar((56, 44)[i % 2], 22.5 * i + 11 * (k % 2), 0, 22) for i in range(17)]
    return [(0, ring), (1, _arc(0, 22, 31, 31, 0, 360, 11)), (1, [[-9, 32], [2, 42], [2, 4]]), (1, [[-10, 4], [14, 4]]),
            (2, [[-20, -30], [-34 - 8 * s, -92], [-18 - 8 * s, -80], [-6 - 8 * s, -94], [2, -34]]), (2, [[6, -34], [16 - 8 * s, -94], [28 - 8 * s, -80], [42 - 8 * s, -90], [22, -30]])]


def _peace(k: int = 0) -> list:
    """The daisy cross-legged in the air, eyes shut: a little higher on the second step."""
    k %= 2
    y = (0, 14)[k]
    out = [(0, [[p[0], p[1] + 42 + y] for p in HEADS["daisy"]]), *_face(0, 42 + y, "shut"), (2, [[0, 20 + y], [0, -28 + y]])]
    for s in (-1, 1):
        out += [(2, [[0, 4 + y], [s * 36, -14 + y], [s * 58, -26 + y]]), (2, [[0, -28 + y], [s * 56, -40 + y], [s * 10, -54 + y], [s * -22, -48 + y]])]
    return out + [(1, _arc(0, -78, (50, 38)[k], 9, 0, 360, 9))] + [(1, _arc(0, 42 + y, r, r, a, a + 40, 3)) for r in ((56, 70) if k else (60,)) for a in (20, 120)]


def _flat_speaker(k: int = 0) -> list:
    """A loudspeaker with nothing to say: a note droops out of it, then falls over."""
    k %= 2
    out = [(0, _rect(38, 74, -38, 0)), (0, _arc(-38, -26, 26, 26, 0, 360, 10)), (0, _arc(-38, 38, 13, 13, 0, 360, 7)), (1, [[-48, -30], [-38, -24], [-28, -30]])]
    note = [(2, _arc(0, 0, 12, 9, 0, 360, 7)), (2, [[12, 0], [12, 44], [28, 30]])]
    return out + _all(note, turn=(-24, -96)[k], dx=(36, 34)[k], dy=(4, -62)[k]) + [(1, [[18, 52], [30, 46], [44, 50]] if not k else [[14, -80], [96, -80]])]


def _shoes(k: int = 0) -> list:
    """A pair of dancing shoes with a root in each: left heel up, right heel up."""
    out = []
    for s in (-1, 1):
        shoe = [(0, [[-34, 20], [-36, -20], [40, -20], [38, -4], [14, 4], [2, 20], [-34, 20]]), (1, [[-36, -12], [39, -12]]), (1, [[4, 16], [14, 22]]), (1, [[12, 6], [22, 12]]), (2, [[-16, 20], [-20, 48], [-10, 84]])]
        up = (s < 0) == (k % 2 == 0)
        out += _all(shoe, turn=-24 if up else 0, dx=s * 48 + 2, dy=(-30 if up else -40) + 6, scale=1.0)
    return out + [(1, [[-100, -58], [100, -58]])] + [(2, [[x, y], [x + 12, y + 8]]) for x, y in (((-92, -12), (-96, 6)) if k % 2 == 0 else ((2, -12), (-2, 6)))]


def _springs(k: int = 0) -> list:
    """Three flowers on springs, up and down by turns."""
    out = []
    for i, kind in enumerate(("poppy", "sunflower", "carnation")):
        x, up = -66 + 66 * i, (i + k) % 2
        top = (-26, 14)[up]
        out += [(0, [[x + p[0] * 1.35, top + 42 + p[1] * 1.35] for p in _SMALL[kind]]), (2, [[x, top + 22], [x, top]]), (1, [[x + (13 if j % 2 else -13), top - (top + 86) * j / 6] for j in range(7)])]
    return out + [(2, [[-100, -90], [100, -90]])]


def _deck(k: int = 0) -> list:
    """A tape deck; then the same one jumping off the floor with the noise."""
    k %= 2
    out = [(0, _rect(84, 44, 0, -10)), *[(1, _arc(s * 50, -14, 25, 25, 0, 360, 9)) for s in (-1, 1)], (2, _rect(17, 11, 0, -4)), (0, [[-50, 34], [-50, 58], [50, 58], [50, 34]]), *[(2, [[x, 22], [x + 10, 22]]) for x in (-18, 6)]]
    if not k:
        return out
    return _all(out, turn=9, dy=10) + [(1, _arc(s * 58, 0, 48, 48, a - 24, a + 24, 4)) for s, a in ((-1, 180), (1, 0))] + [(2, [[x, -74], [x + 8, -86]]) for x in (-40, 20)]


def _masks(k: int = 0) -> list:
    """The two masks of the stage: one laughing, one hamming up its tears; then they swap places."""
    k %= 2
    out = []
    for s, glad in ((-1, k == 0), (1, k == 1)):
        d = 1 if glad else -1
        mask = [(0, [[-38, 40], [0, 34], [38, 40], [34, -10], [0, -48], [-34, -10], [-38, 40]]), *[(1, [[t * 24, 14 - 4 * d], [t * 15, 14 + 5 * d], [t * 6, 14 - 4 * d]]) for t in (-1, 1)], (1, [[-18, -10 - 3 * d], [0, -14 - 12 * d], [18, -10 - 3 * d], [0, -14 - 4 * d], [-18, -10 - 3 * d]])]
        out += _all(mask, turn=-s * 12, dx=s * 46, dy=(18 if glad else -18))
    return out + [(2, [[-90, 30], [-104, -30], [-92, -70]]), (2, [[90, 30], [104, -30], [92, -70]]), (2, [[24 * (1 if k == 0 else -1) + 10, -8], [24 * (1 if k == 0 else -1) + 7, -22]])]


def _bouquet(k: int = 0) -> list:
    """The whole lot in one wrapper with a bow; on the second step they have grown."""
    g = (0, 12)[k % 2]
    out = [(2, [[-52, 4], [0, -92], [52, 4], [26, -8], [0, 6], [-26, -8], [-52, 4]]), (1, [[0, -56], [-26, -44], [-26, -70], [26, -44], [26, -70], [0, -56]])]
    for (x, y), kind in zip(((-48, 36), (0, 62), (48, 36)), ("tulip", "daisy", "poppy")):
        out += [(0, [[x * (1 + g / 80) + p[0] * 1.5, y + g + p[1] * 1.5] for p in _SMALL[kind]]), (2, [[x * 0.8, y - 24 + g], [x * 0.4, -2]])]
    return out + [(1, _arc(0, 62 + g, 9, 9, 0, 360, 6))]


def _deckchair(k: int = 0) -> list:
    """A deckchair, out; then snapped flat, with a hop."""
    if k % 2:
        return _all([(0, [[-14, 88], [-14, -88]]), (0, [[0, 90], [0, -90]]), (1, [[-14, 80], [0, 84]]), (1, [[-14, -80], [0, -84]]), (2, [[14, 70], [14, -70]]), (0, [[14, 82], [14, -84]])], turn=-14) + \
            [(1, [[s * 46, y], [s * 70, y + s * 8]]) for s in (-1, 1) for y in (-30, 10, 50)]
    return [(0, [[-70, 70], [60, -72]]), (0, [[-82, -72], [40, 20]]), (0, [[-22, 18], [22, -72]]), (1, [[-66, 74], [-46, 20], [-8, -14], [34, 18], [44, 22]]), (1, [[-54, 60], [-34, 14], [-6, -4], [24, 16]]), (2, [[-100, -72], [100, -72]]), (2, _arc(70, 66, 15, 15, 0, 360, 8)), *[(2, _ray(70, 66, d, 21, 30)) for d in (0, 90, 180, 270)]]


def _moon(k: int = 0) -> list:
    """The moon, got up for the evening in a bow tie; it winks on the second step."""
    k %= 2
    out = [(0, _arc(0, 14, 62, 62, 60, 300, 12)), (0, _arc(36, 14, 60, 54, 116, 244, 8)), (1, [[-40, 26], [-30, 34], [-22, 26]] if not k else [[-42, 28], [-22, 28]]), (1, [[-34, -6], [-24, -14], [-14, -10]])]
    return out + [(2, [[-2, -66], [-32, -50], [-32, -84], [28, -50], [28, -84], [-2, -66]])] + [(1, [[x, y + r], [x + r * .3, y + r * .3], [x + r, y], [x + r * .3, y - r * .3], [x, y - r], [x - r * .3, y - r * .3], [x - r, y], [x - r * .3, y + r * .3], [x, y + r]]) for x, y, r in (((66, 60, 18), (74, -6, 11)) if not k else ((60, 40, 12), (78, 2, 18)))]


def _chair(k: int = 0) -> list:
    """A chair by the wall: 0 empty, 1 a poppy sent to sit on it, arms folded, 2 the poppy up on it, dancing."""
    k %= 3
    chair = [(1, [[-40, 40], [-40, -88]]), (1, [[-40, -22], [28, -22], [28, -88]]), (1, [[-40, 40], [-46, 48]]), (1, [[-40, 10], [-30, 10]])]
    if k == 0:
        return [(0, s) for _, s in chair] + [(0, [[-40, 24], [-34, 24], [-34, -22]]), (2, [[-100, -88], [100, -88]]), (1, _arc(-6, -60, 60, 100, 60, 120, 5))]
    if k == 1:
        head = [(0, [[p[0] - 8, p[1] + 52] for p in HEADS["poppy"]]), *_face(-8, 54, "sad")]
        return chair + head + [(2, [[-8, 22], [-12, -18]]), (2, [[-12, -18], [34, -14], [38, -60], [52, -60]]), (2, [[-10, 8], [16, -2], [-6, -6]])]
    up = _all(_flower("poppy", "kick"), scale=0.66, dx=-4, dy=42)
    return chair[:2] + up


def _jack(k: int = 0) -> list:
    """A flower pot with its lid on, rattling; then the carnation out of it on a spring."""
    pot = [(2, [[-42, -26], [-30, -92], [30, -92], [42, -26], [-42, -26]]), (2, [[-50, -26], [-50, -8], [50, -8], [50, -26]])]
    if k % 2 == 0:
        return pot + _all([(1, [[-46, 0], [46, 0], [40, 14], [-40, 14], [-46, 0]]), (1, [[-8, 14], [0, 24], [8, 14]])], turn=8, dy=6) + [(0, [[s * 66, y], [s * 82, y + 8]]) for s in (-1, 1) for y in (-40, -10)] + [(0, [[-16, 4], [-10, 10]])]
    return pot + [(1, [[(16 if j % 2 else -16) + 2 * j, -8 + 7 * j] for j in range(6)])] + [(0, [[p[0] * 1.1 + 10, p[1] * 1.1 + 64] for p in HEADS["carnation"]]), *_face(10, 60, "glad"), *[(1, _ray(10, 62, d, 48, 64)) for d in (20, 70, 110, 160)]]


def _catch(k: int = 0) -> list:
    """The tulip with both leaves held out under a falling petal; then it has it."""
    k %= 2
    out = _flower("tulip", ("wide", "jump")[k], False, "glad", ((150, 30), (142, 38))[k])
    x, y = ((60, 70), (-10, 88))[k]
    out = _all(out, scale=0.92, dy=-8)
    return out + [(1, [[x, y], [x + 16, y + 8], [x + 24, y - 6], [x + 6, y - 12], [x, y]])] + [(1, [[x + a, y + 14 + b], [x + a - 6, y + 24 + b]]) for a, b in ((-8, 0), (12, 6))]


def _chart(k: int = 0) -> list:
    """A dance chart: 0 a left sole and a 1, 1 the right sole and a 2, 2 both, and the arrow back."""
    k %= 3

    def sole(x, y, turn, role):
        return _all([(role, [[-13, 42], [0, 50], [14, 40], [15, 12], [8, -6], [-10, -6], [-15, 14], [-13, 42]]), (role, [[-10, -16], [9, -16], [9, -34], [0, -40], [-10, -34], [-10, -16]])], turn=turn, dx=x, dy=y)
    one, two = [(1, [[-90, 74], [-80, 84], [-80, 44]])], [(1, [[70, 74], [78, 84], [90, 82], [94, 70], [70, 44], [96, 44]])]
    if k == 0:
        return sole(-40, -10, 12, 0) + one + [(2, [[-20, -78], [40, -78]]), (2, [[26, -68], [42, -78], [26, -88]])]
    if k == 1:
        return sole(44, -4, -12, 0) + two + [(2, [[20, -78], [-40, -78]]), (2, [[-26, -68], [-42, -78], [-26, -88]])]
    return sole(-44, -10, 12, 0) + sole(44, -10, -12, 0) + one + two + [(2, _arc(0, -64, 40, 22, 180, 360, 5))]


MINE = {"wallflower_row": (_row, 6, {11: 120}, "five wallflowers in a bed by the wall, fewer each step", 2, {"story"}),
        "wallflower_daisy": (_shy, 4, {11: 120}, "a daisy by the wall: staring, looking, one root out, up and out", 2, {"story", "playful"}),
        **{f"{kind}_dancer": (_dancer(kind), 8, {8: 170}, f"a {kind} with legs, dancing: eight steps", 4, {"dance", "playful"}) for kind in KINDS},
        **{f"{kind}_uproots": (_uproot(kind), 2, {11: 160}, f"a {kind} pulls itself out of the ground", 4, {"story", "playful"}) for kind in ("tulip", "sunflower", "carnation")},
        "flower_two_step": (_two, 3, {8: 165}, "a daisy and a tulip dancing together", 4, {"dance", "love"}),
        "flower_conga": (_conga, 2, {11: 180}, "three flowers in a conga", 4, {"dance", "party"}),
        "dancing_wall": (_wall, 6, {11: 150}, "a brick wall that gets up and dances", 5, {"dance", "playful"}),
        "cord_bulb": (_bulb, 2, {11: 120}, "a bare bulb with a pull cord, off and on", 2, {"story"}),
        "small_club": (_club, 2, {11: 130}, "a little club, dark and then lit", 3, {"party"}),
        "idle_mirrorball": (_mirror, 2, {11: 130}, "a mirror ball and a spider, then turning", 3, {"party"}),
        "one_lit_lantern": (_lanterns, 2, {11: 150}, "paper lanterns: one lit, then all", 3, {"party"}),
        "moth_streetlight": (_moth, 2, {11: 130}, "a dead street lamp and a moth, then both awake", 2, {"story"}),
        "dead_torch": (_torch, 2, {11: 130}, "a torch with no beam, then one", 2, {"story"}),
        "unplugged_lamp": (_table_light, 2, {11: 125}, "a table lamp, unplugged, then glowing", 2, {"story"}),
        "cold_chandelier": (_chandelier, 2, {11: 150}, "a chandelier, cold and then lit", 3, {"party"}),
        "tagged_frock": (_frock, 2, {8: 160}, "a petal frock with its price still on", 2, {"fashion"}),
        "parasol_and_sun": (_parasol, 2, {11: 140}, "a parasol, a bucket and the sun", 2, {"weather"}),
        "straw_pineapple": (_pineapple, 2, {8: 165}, "a pineapple with a straw", 3, {"food"}),
        "sweatband_sunflower": (_sweatband, 2, {11: 190}, "a sunflower working out", 4, {"sport", "playful"}),
        "orange_wateringcan": (_can, 2, {11: 130}, "a watering can with a slice of orange, pouring", 3, {"food", "playful"}),
        "clever_tulip": (_clever, 2, {11: 140}, "a tulip in glasses and a bow tie", 2, {"face", "playful"}),
        "first_rosette": (_rosette, 2, {8: 165}, "a first prize rosette", 3, {"party"}),
        "peaceful_daisy": (_peace, 2, {11: 130}, "a daisy cross-legged in the air", 1, {"calm"}),
        "flat_note_speaker": (_flat_speaker, 2, {11: 130}, "a loudspeaker whose note falls over", 2, {"music", "playful"}),
        "rooted_shoes": (_shoes, 2, {11: 160}, "dancing shoes with roots in them", 3, {"dance", "fashion"}),
        "flowers_on_springs": (_springs, 2, {11: 170}, "three flowers bouncing on springs", 4, {"playful"}),
        "hopping_tapedeck": (_deck, 2, {11: 170}, "a tape deck that hops", 4, {"music"}),
        "ham_masks": (_masks, 2, {11: 150}, "the two masks of the stage, swapping", 3, {"face"}),
        "wrapped_bouquet": (_bouquet, 2, {8: 165}, "a wrapped bouquet, growing", 3, {"love"}),
        "folding_deckchair": (_deckchair, 2, {11: 150}, "a deckchair, then folded flat", 2, {"playful"}),
        "bowtie_moon": (_moon, 2, {8: 160}, "the moon in a bow tie", 2, {"night"}),
        "chair_by_the_wall": (_chair, 3, {11: 130}, "a chair, a poppy told to sit on it, the poppy up on it", 2, {"story"}),
        "jack_in_the_pot": (_jack, 2, {11: 170}, "a flower pot with something in it", 4, {"playful"}),
        "petal_catcher": (_catch, 2, {11: 160}, "a tulip catching a petal", 3, {"playful"}),
        "step_chart": (_chart, 3, {11: 150}, "a dance chart: left, right, both", 3, {"dance"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})

# bar of the lamp: (icon, step). Off until the refrain has them all dancing; the one before a drop goes out on the word.
PLACES = {15: ("small_club", 0), 23: ("cord_bulb", 0), 27: ("idle_mirrorball", 0), 31: ("one_lit_lantern", 0), 35: ("moth_streetlight", 0), 39: ("dead_torch", 0), 47: ("unplugged_lamp", 0),
          51: ("cold_chandelier", 1), 55: ("small_club", 1), 71: ("idle_mirrorball", 1), 79: ("cord_bulb", 1)}


# --- the type: Futural, every letter on its own feet; the ways the title's last word is printed ------------------------------------------

def hopping(text: str, colors: tuple, height: float, width: float, budget: int, hop: float = 0, tilt: float = 0, phase: int = 0, x: float = 0, y: float = 0,
            curve=None, legs: str | None = None) -> list[list[int]]:
    """A word whose letters hop by turns: odd ones up, even ones down, each leaning its own way. curve(u): extra height across the word (u -1..1).
    legs: a colour for two feet under every letter."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, feet, i = [], [], 0
    for g in glyphs:
        if not g:
            continue
        gx = [p[0] for s in g for p in s]
        cx, way = (min(gx) + max(gx)) / 2, 1 if (i + phase) % 2 else -1
        c, n = math.cos(math.radians(tilt * way)), math.sin(math.radians(tilt * way))
        ox, oy = (cx - mid) * k + x, y + hop * way + (curve(((cx - mid) * k) / width) if curve else 0)
        put = lambda px, py: [ox + px * k * c - py * n, oy + px * k * n + py * c]                                       # noqa: E731
        out += art.to_points([[put(p[0] - cx, p[1]) for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
        if legs:
            low, w = -height / 2, min(20, (max(gx) - min(gx)) * k * 0.3) / k
            feet += [[put(t * w, low - 8), put(t * w + (t + way) * 7 / k, low - 58)] for t in (-1, 1)]
        i += 1
    return m.hard_fit(out, budget - 2 * len(feet)) + (_lines(feet, legs) if legs else [])


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title's last word, another way each time it is printed: (points, motion, how)."""
    k %= 8
    if k == 0:          # stood against the wall, asking
        return hopping(WORD + "?", ("white",), 170, 306, room - 10, y=0) + _lines([[[-334, 200], [334, 200]], [[-334, -130], [334, -130]], *[[[x, 200], [x, 262]] for x in (-170, 0, 170)]], "green"), {11: 110}, "stood in a line against the wall"
    if k == 1:          # in the haze, between two long beams
        return hopping(WORD, ("white",), 170, 300, room - 4) + m.sheets((-200, 200), "purple"), {11: 125}, "between two long beams"
    if k == 2:          # its first hop, over the floor
        return hopping(WORD, ("purple", "white"), 180, 316, room - 2, 28, 3, 0, y=20) + _lines([[[-334, -150], [334, -150]]], "green"), {11: 130}, "its letters trying a hop"
    if k == 3:          # on legs
        return hopping(WORD, ("white", "purple"), 160, 310, room, 32, 3, 1, y=30, legs="green"), {11: 140}, "on legs of its own"
    if k == 4:          # a wave across the word
        return hopping(WORD, ("purple",), 190, 318, room, 0, 0, y=0, curve=lambda u: 72 * math.sin(math.pi * u * 1.2)), {11: 150}, "a wave through it"
    if k == 5:          # a sign on the bricks
        return hopping(WORD, ("purple",), 160, 280, room - 17, 20, 3, 1) + _lines([_rect(332, 150), *[[[s * x, t * 150], [s * x, t * 220]] for s in (-1, 1) for t in (-1, 1) for x in (170,)]], "white"), {11: 150}, "a sign on the bricks"
    if k == 6:          # the peak: every colour, rays above and below
        return hopping(WORD, SIX, 200, 326, room - 20, 28, 3) + _lines([_ray(0, 0, d, 236, 330) for d in (52, 74, 106, 128, 180 + 52, 180 + 74, 180 + 106, 180 + 128)], "white")[:16], {11: 150}, "in every colour, rays above and below"
    return hopping(WORD, SIX, 180, 320, room, 36, 4, 1, y=30, legs="white"), {11: 150}, "in every colour, kicking"               # the peak again, on legs


def the_whole_title(room: int, struck: bool) -> list[list[int]]:
    """The title in three lines; the second time its middle word is struck out."""
    a = ("white", "white", "white") if not struck else ("purple", "white", "purple")
    strike = _lines([[[-190, -22], [190, 22]]], "green") if struck else []
    each = (room - len(strike)) / 163
    return hopping("PEOPLE", a[:1], 150, 270, int(65 * each), 12 * struck, 4 * struck, y=205) + hopping("AIN'T", a[1:2], 130, 150, int(25 * each)) + strike + \
        hopping(WORD, a[2:], 150, 310, int(73 * each), 12 * struck, 4 * struck, 1, y=-205)


# --- the lists: the projector plays the drums and the bass line itself --------------------------------------------------------------------

STABS = (.75, 1.5, 4.5, 5.5, 5.75, 6.5, 7.5)                                       # the bass, in beats into its two-bar round (which starts on even bars)
CLAPS = (1, 3, 5, 7)
KICKS = (0, 2, 4, 6)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(bass, clap, n: float, beat: float, beats: float) -> list[Scene]:
    """The groove from bar n + beat: `bass(i)` on every kick and stab, `clap(i)` on every clap."""
    start = 4 * (int(n) % 2) + beat
    hits = sorted({round((b - start) % 8, 3) for b in (*KICKS, *STABS, *CLAPS) if (b - start) % 8 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [clap(i) if any(abs((h + start) % 8 - c) < 0.05 for c in CLAPS) else bass(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


def ghosted(scenes: list[Scene]) -> list[Scene]:
    """The same list with a ghost note inside every long step: the look again, smaller, a tenth or two later."""
    order = scenes[1:] + scenes[:1]                                                 # as it plays: a list opens on its second scene
    out, spare = [], 12 - len(scenes)
    for s in order:
        n = round(10 * s.seconds)
        if n >= 3 and spare > 0:
            spare -= 1
            out += [Scene(s.group, s.picture, (n - n // 2) / 10, dict(s.channels)), Scene(s.group, s.picture, (n // 2) / 10, {**s.channels, "size": min(200, s.channels.get("size", 0) + 55)})]
        else:
            out.append(s)
    return out[-1:] + out[:-1]


def stalks(a, b, k):
    """Stalks shooting up and swaying: posts and bars growing."""
    return (lambda i: m.spec((m.VLINE, m.SIDES, m.BARS)[(i + k) % 3], color=a, size=(120, 0, 60)[i % 3], hmove=(238, 215)[i % 2], wave=(0, 180)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=246, zoom=200)


def roots(a, b, k):
    """Roots feeling about under the floor: forks and stairs."""
    return (lambda i: m.spec((m.Y3, m.VEE, m.STAIRS)[(i + k) % 3], color=a, rotate=(0, 236, 10)[i % 3], hmove=(245, 225)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=246, rotate=64)


def petals(a, b, k):
    """A flower thrown open and spun."""
    return (lambda i: m.spec((m.PETALS, m.BLOOM, m.FLOWER)[(i + k) % 3], "arcs", color=a, rotate=(246, 168)[i % 2], zoom=(0, 200)[i % 2], hmove=(222, 0)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248)


def trellis(a, b, k):
    """A garden trellis folding and unfolding."""
    return (lambda i: m.spec((m.X, m.DIAMOND, m.HOURGLASS)[(i + k) % 3], color=(a, b)[i % 2], rotate=(16, 48, 8, 56)[i % 4], hflip=(0, 190)[i % 2], hmove=(240, 220)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=248, zoom=200)


def brickwork(a, b, k):
    """Courses of bricks jumping up a row."""
    return (lambda i: m.spec((m.BOX, m.BARS, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 3 == 2], vmove=(240, 230)[i % 2], size=(0, 70, 20)[i % 3], rotate=(64, 60)[i % 2])), lambda i: m.spec(m.BOX, color=b, rotate=242, zoom=205)


def pollen(a, b, k):
    """Pollen: rings puffing out, a size a note."""
    return (lambda i: m.spec((m.DASH_RING, m.RING, m.WAVY_RING)[(i + k) % 3], "arcs", color=a, size=(130, 20, 80, 0)[i % 4], hmove=(230, 0)[i % 2], vmove=(0, 230)[i % 2], rotate=222)), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def creeper(a, b, k):
    """A creeper running along the wall."""
    return (lambda i: m.spec((m.SINE, m.SPIRAL, m.ARCHES)[(i + k) % 3], "arcs", color=a, hmove=(248, 236)[i % 2], rotate=(64, 240)[i % 2], wave=(190, 0)[i % 2])), lambda i: m.spec(m.ZIGZAG, color=b, hmove=250)


def sidestep(a, b, k):
    """Side to side: a slope, then the other slope, then a slide."""
    return (lambda i: m.spec((m.DIAG, m.VEE, m.DASH)[(i + k) % 3], color=(a, b)[i % 2], hmove=(250, 200)[i % 2], rotate=(48, 16)[i % 2])), lambda i: m.spec(m.HOURGLASS, color=b, rotate=(236, 168)[i % 2], hmove=245)


def sunbeams(a, b, k):
    """Sun through the leaves: fans and long rays."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.STAR12)[(i + k) % 3], color=a, rotate=(238, 172)[i % 2], hmove=(0, 230)[i % 2], zoom=190)), lambda i: m.spec(m.STAR8, color=b, rotate=250, zoom=205)


def shimmy(a, b, k):
    """Two shoulders: up on one side, up on the other."""
    return (lambda i: m.spec((m.HOURGLASS, m.X, m.TRIANGLE)[(i + k) % 3], color=(a, b)[i % 2], rotate=(54, 10)[i % 2], vmove=(244, 232)[i % 2], vflip=(0, 200)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=244)


def windmill(a, b, k):
    """A garden windmill, a new sail a note."""
    return (lambda i: m.spec((m.TREFOIL, m.BLADES, m.WEDGES)[(i + k) % 3], color=a, rotate=(250, 170)[i % 2], hmove=(0, 219)[i % 2], zoom=(188, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=240, zoom=200)


LISTS = {f.__name__: f for f in (stalks, roots, petals, trellis, brickwork, pollen, creeper, sidestep, sunbeams, shimmy, windmill)}
BUILTINS = {40: ("prog:animation_a:33", 4), 52: ("prog:animation_a:26", 4), 60: ("prog:animation_b:3", 4)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Light round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "floor":
        return points + m.segs([((-335, -290), (335, -290))], color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.rainbow = table, [], False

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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.8):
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
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if any(a <= n + beat / 4 < b for a, b in DRUMS):                              # with the drums in, everything moves faster
            motion_ = {i: min(TOP.get(i, 255), v + 18) if v >= 150 else v for i, v in motion_.items()}
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.66, 0, 108, **how)
            low = hopping(said, (colors[1],), 120, min(310, 46 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 14, 4, y=-225)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 150}, line, f"icon:{name}", said)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size, **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str, spare: bool = False) -> bool:
        """A Program list, if it can be sent in time; `spare`: there is a shorter one to try, so say nothing if not."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            if not spare:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return False
        self._add(cue, scenes=scenes, look=look)
        return True

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0):
        """One of LISTS, on the bass line and the claps."""
        bass, clap = LISTS[name](a, b, k)
        scenes = groove(bass, clap, n, beat, beats)
        if self.rainbow:
            scenes = [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]
        what = LISTS[name].__doc__.strip().rstrip(".")
        if not self.play(n, beat, ghosted(scenes), what, f"list:{name}", spare=True):
            self.play(n, beat, scenes, what, f"list:{name}")

    def builtin(self, n: float, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}")

    def word(self, n: float, k: int, line: int | None = None, beat: float = SUNG):
        """The title's last word as it is sung, printed another way."""
        points, motion_, how = the_word(k, min(120, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE WORD, {how}", points, motion_, line, f"word:{k}", WORD)

    def lamp(self, n: int, colors: tuple, beat: float = 0, motion_: dict | None = None, frame: str = ""):
        """The long line's lamp on the bar it falls on."""
        name, k = PLACES[n]
        self.icon(n, beat, name, k, colors, f"The lamp: {icons.ICONS[name].note}", next(i for i, b in THE_LONG_ONE.items() if b == n), 300, motion_, frame)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark from the lamp's word on, then a list whole on the downbeat, its steps on kick, bass and clap."""
        onsets = (0, .75, 1, 1.5, 2, 3)[:len(specs)]
        self.dark(bar(n - 1, LIT), f"the lamp goes out: dark before bar {n}")
        scenes = ghosted(struck(onsets, specs, beats))
        self._add(show.program(bar(n), what, scenes), scenes=scenes, look="drop")


W, P, MG = m.WHITE, m.VIOLET, m.GREEN


def _bounce(s: Score, n: float, beat: float, up: bool, line: int | None = None) -> None:
    """A sheet of light on the floor, then near the ceiling, bent as it lands."""
    y = 210 if up else -230
    s.pic(n, beat, f"Haze: a sheet of light bounces {'up' if up else 'down'}", m.segs([((-335, y), (0, y - 70)), ((0, y - 70), (335, y)), ((-335, y - 90), (335, y - 90))], ("purple", "white")[up]), {11: 200}, line, "haze:bounce")


def _by_the_wall(s: Score) -> None:
    """Bars 0-7: green and white. Nobody dances."""
    s.dark(-1.2, "dark")
    s.icon(0, 0, "wallflower_row", 0, SHY, "Five wallflowers in a row by the wall", 0, 300, {11: 110})
    s.icon(0, 3, "wallflower_daisy", 1, SHY, "One of them looks across the room", 0, 300, {11: 120})
    s.word(1, 0, 1)
    s.beams(2, 1.5, "stalks", MG, W, 2.5, 0)
    s.icon(3, 0, "wallflower_daisy", 2, SHY, "A root comes loose on the whoop", 2, 300, {11: 150})
    s.pic(3, 3.6, "The whole title, straight up", the_whole_title(s.room(bar(3, 3.6)), False), {11: 110}, None, "title:0", TITLE)
    s.beams(4, 2.3, "pollen", MG, W, 2.7, 0)
    s.icon(5, 1.5, "sunflower_uproots", 0, SHY, "The sunflower strains", 4, 300, {11: 165})
    s.beams(6, 0, "roots", W, MG, 2, 0)
    s.icon(7, 0, "tagged_frock", 0, SHY, "A frock, its price still on it", 6, 300, {8: 160})


def _verse_one(s: Score) -> None:
    """Bars 8-15: still green and white; a thing for every line; pink arrives when the daisy gets out."""
    s.drop(8, [m.spec(m.STAR12, color=MG, rotate=240), m.spec(m.RAILS, color=W, vmove=247), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.BLOOM, "arcs", color=MG, rotate=240, zoom=200)], "DROP 1: the drums come through the wall")
    s.icon(8, 2, "parasol_and_sun", 1, SHY, "A parasol, a bucket and the sun", 7, 300, {11: 185})
    s.icon(9, 0.9, "straw_pineapple", 0, ("white", "green", "green"), "A pineapple with a straw", 8, 300, {8: 175}, "corners")
    s.beams(9, 3.2, "creeper", MG, W, 2, 0)
    s.icon(10, 1.2, "sweatband_sunflower", 1, SHY, "The sunflower in a sweatband", 9, 300, {8: 176, 11: 180})
    s.icon(10, 3.4, "orange_wateringcan", 0, SHY, "A watering can, a slice of orange on its rim", 10, 300, {11: 160})
    s.icon(11, 1.4, "orange_wateringcan", 1, SHY, "It pours", 10, 300, {11: 190})
    s.icon(11, 3.5, "clever_tulip", 1, SHY, "The tulip in round glasses", 11, 300, {11: 170})
    s.haze(12, 1.6, "fan_swing", ("green", "white"), "Haze: a green fan through the room, under the verse")
    s.icon(13, 0.9, "first_rosette", 0, SHY, "First prize at the flower show", 12, 300, {8: 178}, "corners")
    s.beams(13, 3.2, "windmill", W, MG, 2, 0)
    s.icon(14, 1.5, "flower_conga", 0, SHY, "Three flowers, all on one foot", 13, 310, {11: 200}, word=True)
    s.lamp(15, SHY, 0, {11: 150})
    s.icon(15, 3, "wallflower_daisy", 3, PINK, "THE FIRST ONE OUT: the daisy pulls up its roots, in pink", 15, 300, {11: 185})


def _haze(s: Score) -> None:
    """Bars 16-23: beams only, but for the title's word. They bounce, they never sit down, they open a door. Then a riser, and the bulb goes out."""
    s.haze(16, 1.2, "searchlights", ("white", "purple"), "Haze: two beams look round the room", 15)
    _bounce(s, 16, 3.3, False, 16)
    _bounce(s, 17, 0.6, True, 16)
    s.haze(17, 3.1, "scissor_planes", ("purple", "white"), "Haze: blades of light, no sitting down", 17)
    s.haze(18, 1.1, "laser_harp", ("white", "purple"), "Haze: strings of light, plucked", 17)
    s.haze(18, 3.2, "gateway", ("purple", "white"), "Haze: a doorway of light for the evening", 18)
    s.word(19, 1, None, 2)
    s.haze(20, 0, "three_planes", ("purple", "white"), "Haze: three sheets of light, tilting")
    s.haze(20, 2, "triangle_corridor", ("purple", "white"), "Haze: a corridor of light, turning")
    s.rise(21, 1.4, 5.5, lambda i: m.spec((m.VLINE, m.SIDES, m.BARS, m.STAR8)[min(3, i // 2)], color=(P, W, MG)[i % 3], size=max(0, 90 - 14 * i), zoom=200, hmove=(210, 0)[i % 2]), "RISER: one stalk, two, a row of them, faster and faster")
    s.lamp(23, ("white", "white", "purple"), 0, {11: 150})


def _one_out(s: Score) -> None:
    """Bars 24-31: the refrain. The daisy has the floor to itself: a new step each time; on 30 the tulip comes too."""
    s.drop(24, [m.spec(m.PETALS, "arcs", color=P, rotate=244), m.spec(m.STAR8, color=W, rotate=250), m.spec(m.FAN5, color=P, rotate=236, zoom=200), m.spec(m.STAR12, color=MG, rotate=244), m.spec(m.SUN, "arcs", color=P, rotate=250)], "DROP 2: pink", 2.5)
    s.icon(24, SUNG, "daisy_dancer", 0, PINK, "The daisy dances: a sway", 20, 310, {8: 178}, "floor")
    s.beams(25, 1.45, "petals", P, W, 4, 0)
    s.word(26, 2, 22)
    s.lamp(27, ("white", "purple", "green"), 1, {8: 175})
    s.icon(27, SUNG, "daisy_dancer", 2, PINK, "A jump", 23, 310, {8: 176, 11: 180}, "corners")
    s.beams(28, 1.45, "trellis", MG, P, 2.4, 0)
    s.icon(29, 0, "wallflower_row", 1, ("white", "white", "green"), "One hole in the row", 24, 310, {11: 170})
    s.word(29, 3, 25)
    s.icon(30, 1.45, "tulip_uproots", 1, PINK, "The tulip is out", 26, 310, {8: 176, 11: 180})
    s.lamp(31, ("purple", "white", "green"), 0, {11: 175})


def _verse_two(s: Score) -> None:
    """Bars 32-39: a thing for every line again, now in pink; the tulip and the sunflower are out."""
    s.drop(32, [m.spec(m.WEDGES, color=P, rotate=242), m.spec(m.RAILS, color=MG, vmove=247), m.spec(m.X, color=W, rotate=246, zoom=200), m.spec(m.BLADES, color=P, rotate=250)], "DROP 3: the siren falls and the drums are back")
    s.icon(32, 2, "peaceful_daisy", 0, ("purple", "white", "green"), "The daisy cross-legged in the air", 28, 310, {11: 150})
    s.icon(33, 0, "flat_note_speaker", 0, ("white", "purple", "green"), "A loudspeaker with nothing to say", 29, 300, {11: 160})
    s.beams(33, 2.3, "shimmy", W, P, 2, 0)
    s.icon(34, 0.5, "rooted_shoes", 0, PINK, "New shoes, a root in each", 30, 310, {11: 190})
    s.icon(34, 2.5, "rooted_shoes", 1, PINK, "The other heel", 30, 310, {11: 200})
    s.lamp(35, ("white", "white", "purple"), 0.5, {11: 150})
    s.beams(35, 2.8, "brickwork", P, W, 2, 0)
    s.icon(36, 0.8, "flowers_on_springs", 0, PINK, "Three of them on springs", 32, 310, {8: 176, 11: 180})
    s.icon(36, 3.4, "hopping_tapedeck", 1, ("purple", "white", "green"), "A tape deck, off the floor with the noise", 33, 310, {8: 176, 11: 180})
    s.icon(37, 1.5, "ham_masks", 1, ("purple", "white", "green"), "Two masks, hamming it up", 33, 310, {11: 190})
    s.icon(38, 0.4, "wrapped_bouquet", 1, ("purple", "white", "green"), "The lot, in one wrapper", 34, 310, {8: 180})
    s.lamp(39, ("white", "white", "purple"), 0, {11: 150})
    s.icon(39, 2.8, "sunflower_uproots", 1, PINK, "The sunflower is out", 36, 310, {8: 176, 11: 180})


def _sit_down(s: Score) -> None:
    """Bars 40-47: the drums stop. White and pink; a kangaroo, a chair, a riser; the lamp turns out to be unplugged."""
    s.icon(40, 1, "wallflower_row", 3, ("white", "white", "green"), "Three holes in the row", None, 310, {11: 160})
    s.builtin(40, 3.4)
    s.icon(41, 3.6, "folding_deckchair", 0, ("white", "purple", "purple"), "A deckchair", 38, 300, {11: 140})
    s.icon(42, 1.2, "folding_deckchair", 1, ("white", "purple", "purple"), "Snapped shut", 38, 310, {11: 205})
    s.icon(42, 3.4, "bowtie_moon", 0, ("white", "purple", "purple"), "The moon in a bow tie", 39, 300, {8: 165})
    s.icon(43, 1.4, "bowtie_moon", 1, ("white", "purple", "purple"), "It winks", 39, 300, {8: 170})
    s.haze(43, 3.4, "light_sheet_sweep", ("purple",), "Haze: a sheet of light comes down")
    s.icon(44, 1.4, "chair_by_the_wall", 0, ("white", "white", "purple"), "A chair by the wall", 40, 300, {11: 130})
    s.icon(44, 3.5, "chair_by_the_wall", 1, ("purple", "white", "green"), "The poppy, sent to sit on it", 40, 300, {11: 120})
    s.icon(45, 1.6, "chair_by_the_wall", 2, ("purple", "white", "green"), "The poppy, up on it", None, 310, {11: 200})
    s.rise(46, 0, 3, lambda i: m.spec((m.LINE, m.X, m.STAR12)[min(2, i // 2)], color=(P, W, MG)[i % 3], rotate=(64 - 11 * i) % 65, zoom=205, vmove=(225, 0)[i % 2]), "RISER: roots tearing loose")
    s.lamp(47, ("white", "white", "purple"), 0, {11: 160})


def _all_out(s: Score) -> None:
    """Bars 48-55: the refrain, in twos and threes; an empty bed."""
    s.drop(48, [m.spec(m.STAR12, color=P, rotate=250), m.spec(m.BLOOM, "arcs", color=W, rotate=246), m.spec(m.STAR8, color=MG, rotate=248, zoom=200), m.spec(m.PETALS, "arcs", color=P, rotate=250), m.spec(m.WEDGES, color=W, rotate=246, zoom=205)], "DROP 4: everybody up", 2.5)
    s.icon(48, SUNG, "flower_two_step", 0, ("purple", "white", "green"), "Daisy and tulip, back to back", 42, 320, {8: 176})
    s.beams(49, 1.45, "windmill", P, W, 2.4, 1)
    s.icon(50, 0, "flower_two_step", 1, ("purple", "white", "green"), "Face to face", 43, 320, {8: 180})
    s.word(50, 4, 44)
    s.lamp(51, ("white", "purple", "green"), 1, {8: 176, 11: 160})
    s.icon(51, SUNG, "carnation_uproots", 1, PINK, "The carnation is out", 45, 310, {8: 176, 11: 180})
    s.builtin(52, 1.45)
    s.word(53, 5, 47)
    s.beams(54, 1.45, "petals", MG, P, 2.2, 1)
    s.lamp(55, ("purple", "white", "green"), 0, {11: 190})
    s.icon(55, 2.5, "wallflower_row", 5, ("white", "white", "green"), "An empty bed: five holes", 49, 320, {11: 160})


def _steps(s: Score) -> None:
    """Bars 56-63: the bridge calls the steps out and the flowers do them; then the wall lifts a foot."""
    s.icon(56, 1, "poppy_dancer", 0, PINK, "The poppy's shoulders: left", 50, 310, {11: 205}, word=True)
    s.icon(56, SUNG, "poppy_dancer", 1, PINK, "And right", 50, 310, {8: 176, 11: 180}, "corners")
    s.icon(57, 1, "jack_in_the_pot", 1, ("purple", "white", "green"), "Something in the pot", 51, 310, {8: 176, 11: 180})
    s.beams(57, 3.3, "shimmy", P, MG, 2.6, 1)
    s.icon(58, 2.3, "petal_catcher", 0, PINK, "The tulip holds its leaves out", 52, 310, {11: 170})
    s.icon(59, 0.3, "petal_catcher", 1, PINK, "Got it", None, 310, {8: 176, 11: 180})
    s.logo(59, 2.8, "knot_hexagon", ("purple", "green"), {8: 185})
    s.builtin(60, 1.1)
    s.icon(61, 3, "daisy_dancer", 3, PINK, "A kick to one side", 53, 320, {11: 190}, "floor")
    s.icon(62, 1, "step_chart", 2, ("purple", "white", "green"), "The step chart: 1, 2", 53, 310, {11: 180})
    s.icon(62, 3.4, "dancing_wall", 1, ("white", "white", "purple"), "Behind them the wall opens its eyes and lifts a foot", None, 320, {11: 150})


def _the_wall(s: Score) -> None:
    """Bars 64-71: the peak and the only rainbow. The wall dances, and the flowers with it."""
    s.rainbow = True
    c = m.RAINBOW
    s.drop(64, [m.spec(m.RAILS, color=c[0], vmove=250), m.spec(m.BOX, color=c[1], rotate=246, zoom=205), m.spec(m.STAR12, color=c[2], rotate=250), m.spec(m.PETALS, "arcs", color=c[3], rotate=250), m.spec(m.SUN, "arcs", color=c[5], rotate=250)], "DROP 5: every colour at once", 2.5)
    s.icon(64, SUNG, "dancing_wall", 2, SIX, "THE WALL DANCES: it leans left", 54, 325, {8: 180})
    s.beams(65, 1.45, "brickwork", W, W, 4, 1)
    s.word(66, 6, 56)
    s.beams(67, 1.3, "sunbeams", W, W, 2, 2)
    s.icon(67, 3.3, "flower_conga", 1, SIX, "The conga, a colour each", None, 325, {8: 176, 11: 180})
    s.beams(68, 1.6, "petals", W, W, 2, 2)
    s.logo(68, 3.9, "knot_rainbow", SIX[:2], {8: 195})
    s.icon(69, 1.9, "dancing_wall", 4, SIX, "The wall jumps", 58, 325, {8: 176, 11: 180})
    s.beams(70, 0.3, "windmill", W, W, 2, 2)
    s.word(70, 7, 59)
    s.lamp(71, SIX, 1, {8: 185}, "corners")
    s.beams(71, 3.3, "pollen", W, W, 2, 1)


def _lights_out(s: Score) -> None:
    """Bars 72-79: drums and bass alone, thinning. The credits, the title put right, a bow; and the bulb goes out on its word."""
    s.rainbow = False
    s.pic(72, 1.4, f"Credit: {MAKER}, chalked on the wall", hopping(MAKER, ("purple",), 150, 312, 74, 14) + _lines([[[-334, 130], [334, 130]], [[-334, -130], [334, -130]]], "white"), {11: 112}, None, "credit", MAKER)
    s.beams(73, 2.2, "sidestep", P, MG, 2.4, 0)
    s.pic(74, 0.9, f"Credit: {GUEST}, chalked on the wall", hopping(GUEST, ("white",), 180, 290, 56, 14, 0, 1) + _lines([[[-334, 150], [334, 150]], [[-334, -150], [334, -150]]], "purple"), {11: 115}, None, "credit", GUEST)
    s.logo(75, 0.2, "knot_halo", ("purple", "white"), {8: 176})
    s.icon(75, 2.4, "dancing_wall", 5, ("white", "white", "purple"), "The wall takes a bow", None, 320, {11: 150})
    s.logo(76, 0.8, "knot_viewfinder", ("green", "white"), {8: 170})
    s.pic(77, 0.4, "The whole title, its middle word struck out", the_whole_title(min(150, s.room(bar(77, 0.4))), True), {11: 125}, None, "title:1", TITLE)
    s.icon(78, 0.8, "wallflower_row", 5, ("white", "white", "green"), "The empty bed", None, 310, {11: 120})
    s.lamp(79, ("white", "purple", "white"), 0, {11: 140})
    s.dark(bar(79, LIT), "the lamp goes out on its word")


PARTS = (_by_the_wall, _verse_one, _haze, _one_out, _verse_two, _sit_down, _all_out, _steps, _the_wall, _lights_out)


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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
