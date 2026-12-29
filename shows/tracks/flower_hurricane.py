"""Flower In A Hurricane, Justice with Tame Impala, SZA and King Gizzard & The Lizard Wizard: one flower, one storm.

126 BPM. The storm is far off in the intro, the music stops dead at bar 22, and it hits at bar 26 (the measured drop was
a bar early: that bar is only the pickup). The same flower is on the wall all through: upright, leaning, losing its
petals, bare in the break, then open again. The storm seen from above has it standing in the calm of the eye.

The song is on the GTA 6 soundtrack, so the storm is over Vice City: a palm at sunset, a neon hotel and a
convertible in the intro; stars, a police helicopter, an alligator and a speedboat once it hits; and VI in hot pink as the music comes back at bar 58, then between two palms at bar 105.

From bar 86 everything has every colour but the VI, which stays pink. The music goes at bar 109; the flower is still there.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/flower-hurricane-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Flower In A Hurricane (feat. Tame Impala, SZA, King Gizzard & The Lizard Wizard)"
ARTIST = "Justice, King Gizzard & The Lizard Wizard, SZA, Tame Impala"
CREDITS = ((110.5, "JUSTICE"), (111.8, "TAME IMPALA"), (113.1, "SZA"), (114.4, "KING GIZZARD"))
AUDIO = "music/flower-hurricane.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "flower-hurricane-lyrics.txt"
DURATION = 224.88
BPM, BAR0 = 126.0, 0.135
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (26, 42, 58, 66, 86, 102)
PEAK = 86
HELD = (58, 105)                                                     # the VI has these bars to itself
GAPS = (range(22, 26), range(74, 76), range(109, 118))
SECTIONS = [(-1, "far off"), (17, "closer"), (22, "held breath"), (26, "storm 1"), (74, "the eye"), (86, "storm 2"),
            (109, "still standing")]
HARD_SECTIONS = {"storm 1", "storm 2"}
END = 222.4


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "far off")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def _petals(x: float, y: float, which, size: float = 1.0, turn: float = 90) -> list:
    """Round petals about a flower's middle, 72 degrees apart; `which` of the five are still there."""
    return [(0, _arc(x + 25 * size * math.cos(math.radians(turn + 72 * i)), y + 25 * size * math.sin(math.radians(turn + 72 * i)),
                     15 * size, 15 * size, 0, 360, 6)) for i in which]


def storm_flower(k: int = 0) -> list:
    """The flower: 0 upright, 1 leaning, 2 bent with petals blowing off, 3 bare but for one, 4 open again."""
    k %= 5
    x, y = ((0, 48), (24, 42), (44, 22), (56, -8), (0, 44))[k]
    left = (range(5), range(5), (1, 2, 3), (2,), range(5))[k]
    out = [(1, [[0, -96], [x * .1, -40], [x * .5, y * .4 - 8], [x * .9, y - 12]]), (1, _arc(x, y, 9, 9, 0, 360, 5))]
    out += _petals(x, y, left, 1.3 if k == 4 else 1.05)
    if k in (0, 4):
        out += [(1, [[0, -50], [-30, -28], [0, -62]]), (1, [[0, -36], [30, -14], [0, -48]])]
    else:                                                            # the wind, and what it takes
        out += [(1, [[-96, h], [-52, h], [-42, h + 10]]) for h in ((62, 4), (74, 34, -6), (60, 10))[k - 1]]
        out += [(0, [[px - 9, py], [px, py + 7], [px + 9, py], [px, py - 7], [px - 9, py]])
                for px, py in ((), ((88, 62), (92, 4)), ((92, 40),))[k - 1]]
    return out


def hurricane(k: int = 0) -> list:
    """A hurricane from above: 0 and 1 its arms turning, 2 the flower standing in the eye."""
    k %= 3
    out = []
    for arm in range(3):
        turn, inner = 120 * arm - 40 * k, 34 if k == 2 else 16
        out.append((arm % 2, [[r * math.cos(a), r * math.sin(a)] for i in range(11)
                              for r, a in [(inner + (96 - inner) * i / 10, math.radians(turn - 21 * i))]]))
    if k == 2:
        return out + [(1, [[0, -26], [0, 2]]), *((0, s) for _, s in _petals(0, 10, range(3), .55, 90 - 72))]
    return out + [(1, _arc(0, 0, 10, 10, 0, 360, 7))]


def price_tag(k: int = 0) -> list:
    """A price tag on a string, a heart on it: 0 whole, 1 the tag swung round and the heart cracked."""
    k %= 2
    tag = [[-34, 52], [0, 80], [34, 52], [34, -84], [-34, -84], [-34, 52]]
    heart = [[0, -48], [-22, -20], [-22, -4], [-11, 4], [0, -8], [11, 4], [22, -4], [22, -20], [0, -48]]
    strokes = [(1, tag), (1, _arc(0, 56, 6, 6, 0, 360, 6)), (0, heart)]
    if k:
        strokes.append((1, [[0, -8], [-7, -20], [6, -30], [0, -48]]))
    a = math.radians((-14, 16)[k])
    out = [(c, [[x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)] for x, y in s]) for c, s in strokes]
    top = [-56 * math.sin(a), 56 * math.cos(a)]
    return out + [(1, [top, [0, 98]])]


def arrow_heart(k: int = 0) -> list:
    """An arrow that doesn't stop to think: 0 on its way to the heart, 1 through it."""
    k %= 2
    x, size = ((42, 1.0), (0, 1.5))[k]
    heart = [[0, -46], [-42, 2], [-42, 26], [-24, 42], [0, 24], [24, 42], [42, 26], [42, 2], [0, -46]]
    tail, tip = ((-96, -14), (-96, 96))[k]
    shaft = [[[tail, 0], [tip, 0]]] if k == 0 else [[[tail, 0], [-60, 0]], [[60, 0], [tip, 0]]]
    out = [(0, _move(heart, scale=size, dx=x)), *((1, s) for s in shaft), (1, [[tip - 16, 13], [tip, 0], [tip - 16, -13]])]
    return out + [(1, [[tail + d, 12], [tail + d + 10, 0], [tail + d, -12]]) for d in (0, 12)]


def flood_house(k: int = 0) -> list:
    """A house, and the water: 0 at the door, 1 at the windows, 2 over everything but the roof."""
    k %= 3
    level = (-62, -22, 20)[k]
    out = [(1, [[-60, 22], [0, 82], [60, 22]])]
    if k < 2:
        out += [(1, [[-46, 34], [-46, level + 8]]), (1, [[46, 34], [46, level + 8]]),
                (1, [[-14, 0], [-14, 24], [14, 24], [14, 0], [-14, 0]])]
    for row in range(3 if k else 2):
        h = level - 26 * row
        out.append((0, [[-96 + 24 * i, h + (8 if (i + row) % 2 else -4)] for i in range(9)]))
    return out


def into_wind(k: int = 0) -> list:
    """Somebody who won't be moved: 0 leaning into the wind, 1 lower, feet dug in."""
    k %= 2
    lean = (24, 44)[k]
    hip, neck = [30, -34], [30 - lean, 30 - 6 * k]
    out = [(0, _arc(neck[0] - 7, neck[1] + 18, 14, 14, 0, 360, 7)), (0, [neck, hip]),
           (0, [[8 - 6 * k, -90], [16, -60], hip, [52, -62], [66, -90]]), (0, [[neck[0] - 34, neck[1] - 4], [neck[0] + 5, neck[1] - 14], [44, 4]])]
    winds = ((-96, 70, 40), (-96, 10, 34), (-96, -50, 40), (14, 78, 60), (52, 30, 40))
    return out + [(1, [[x, y], [x + w, y], [x + w + 8, y + 10]]) for x, y, w in (winds if k else winds[:4])]


def vice_six(k: int = 0) -> list:
    """The numerals VI as tall solid letters: 0 alone with a neon line under them, 1 smaller, a palm each side and the sun behind."""
    k %= 2
    v = [[-88, 78], [-52, 78], [-24, -22], [4, 78], [40, 78], [-6, -78], [-42, -78], [-88, 78]]
    i = [[54, 78], [88, 78], [88, -78], [54, -78], [54, 78]]
    if k == 0:
        return [(0, v), (0, i), (1, [[-88, -94], [88, -94]])]
    out = [(0, _move(s, scale=.55, dy=-24)) for s in (v, i)]
    out += [(1, _arc(0, 30, 52, 52, 8, 172, 9)), (1, [[-96, -78], [96, -78]])]
    for side in (-1, 1):
        x = side * 76
        out += [(1, [[x, -78], [x + side * 3, -30], [x - side * 2, 14]])]
        out += [(1, [[x - 22, 2], [x - 14, 22], [x - side * 2, 14], [x + 14, 24], [x + 22, 4]]), (1, [[x - 14, 38], [x - side * 2, 14], [x + 12, 40]])]
    return out


def wanted_stars(k: int = 0) -> list:
    """A row of five stars, the wanted level going up: 0 two are lit, 1 four, 2 all five, over a siren's rays."""
    k %= 3
    lit, out = (2, 4, 5)[k], []
    for i in range(5):
        x, r = -80 + 40 * i, 19 if i < lit else 13
        out.append((0 if i < lit else 1, [[x + (r if j % 2 == 0 else r * .42) * math.cos(math.radians(90 + 36 * j)),
                                          (r if j % 2 == 0 else r * .42) * math.sin(math.radians(90 + 36 * j))] for j in range(11)]))
    return out


def speedboat(k: int = 0) -> list:
    """A speedboat flat out: 0 on the water, 1 its nose up over a wave."""
    k %= 2
    a = math.radians((4, 15)[k])
    hull = [[-74, 12], [-66, -20], [40, -20], [92, 22], [16, 16], [-74, 12]]
    parts = [(0, hull), (1, [[-14, 15], [6, 40], [22, 17]]), (0, _arc(-32, 38, 9, 9, 0, 360, 6)), (0, [[-32, 29], [-34, 14]]), (0, [[-32, 24], [-12, 22]])]
    out = [(c, [[x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a) + 8 * k] for x, y in p]) for c, p in parts]
    out += [(1, [[-96 + 24 * i, (-44 if i % 2 else -34) - 6 * k] for i in range(9)]), (1, [[-96, -60 - 6 * k], [30, -60 - 6 * k]])]
    return out + [(1, [[-76, -26 - 6 * k], [-96, 4 + 10 * k]]), (1, [[-84, -30 - 6 * k], [-98, -14]])]


def convertible(k: int = 0) -> list:
    """An open-topped sports car from the side: 0 cruising, 1 flat out, its nose up and lines behind it."""
    k %= 2
    a = math.radians(5 * k)
    body = [[-90, -22], [-92, 10], [-66, 18], [-34, 18], [-28, 6], [14, 6], [22, 16], [70, 8], [92, -6], [90, -22], [-90, -22]]
    parts = [(0, body), (0, [[22, 16], [2, 44]]), (1, _arc(-10, 34, 9, 10, 0, 360, 6)), (1, [[-12, 24], [-14, 6]]), (1, [[-12, 18], [8, 16]])]
    for x in (-54, 56):
        parts += [(1, _arc(x, -24, 18, 18, 0, 360, 8)), (1, _arc(x, -24, 6, 6, 0, 360, 4))]
    out = [(c, [[x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)] for x, y in p]) for c, p in parts]
    return out + ([(1, [[-98, y], [-98 + w, y]]) for y, w in ((46, 40), (32, 26), (-54, 60))] if k else [(1, [[-96, -46], [96, -46]])])


def beach_hotel(k: int = 0) -> list:
    """A seafront hotel with a tall neon fin, a palm beside it: 0 its windows dark, 1 all lit."""
    k %= 2
    out = [(0, [[-70, -76], [-70, 22], [-50, 34], [-14, 34], [-14, 84], [0, 96], [14, 84], [14, 34], [42, 34], [42, -76]]), (1, [[-94, -76], [96, -76]]),
           (1, [[0, 80], [0, -14]]), (1, [[-14, -76], [-14, -46], [14, -46], [14, -76]])]
    for y in (14, -12, -38):
        out += [(1, [[-60, y], [-24, y]]), (1, [[22, y], [36, y]])]
    if k:
        out += [(1, [[-60, y - 9], [-24, y - 9]]) for y in (14, -12, -38)] + [(1, [[s * 22, 74], [s * 36, 84]]) for s in (-1, 1)]
    out += [(0, [[72, -76], [76, -34], [72, 2]]), (1, [[50, -10], [58, 12], [72, 2], [86, 14], [94, -8]]), (1, [[60, 26], [72, 2], [84, 28]])]
    return out


def helicopter(k: int = 0) -> list:
    """A police helicopter: 0 on its way, 1 its searchlight on the ground."""
    k %= 2
    y = 14 + 16 * k
    body = [[-8, 26], [-26, 12], [-30, -6], [-14, -22], [24, -22], [36, -4], [88, 6], [92, 24], [80, 10], [34, 16], [18, 26], [-8, 26]]
    out = [(0, body), (0, [[-28, -2], [-4, -2], [-4, 26]]), (1, [[4, 26], [4, 38]]), (0, [[-28, -36], [32, -36]]), (0, [[-8, -22], [-12, -36]]), (0, [[18, -22], [22, -36]]),
           (1, [[-70, 38], [78, 38]] if k else [[-40, 34], [48, 42]])]
    out = [(c, _move(p, dy=y)) for c, p in out]
    return out + ([(1, [[-24, y - 20], [-84, -90], [4, -90], [-14, y - 24]])] if k else [])


def alligator(k: int = 0) -> list:
    """An alligator in the water: 0 only its back and eyes, jaws shut, 1 its jaws wide open."""
    k %= 2
    back = [[-96, -22], [-78, -2], [-70, 8], [-62, 0], [-54, 12], [-44, 4], [-34, 16], [-24, 8], [-14, 18], [-4, 10], [6, 18]]
    out = [(0, back), (0, _arc(16, 22, 10, 9, -10, 190, 6)), (1, _arc(17, 24, 3, 3, 0, 360, 4))]
    if k:
        out += [(0, [[26, 20], [50, 38], [86, 62], [92, 54], [84, 46], [34, 2]]), (0, [[34, 2], [92, -8], [90, -18], [20, -22]]),
                (1, [[84, 46], [80, 34], [72, 38], [68, 26], [60, 30], [56, 18], [48, 22]]), (1, [[88, -7], [82, 6], [76, -5], [70, 8], [64, -3], [58, 9], [52, -1]])]
    else:
        out += [(0, [[26, 20], [46, 10], [82, 8], [92, 14], [96, 2], [92, -8], [20, -14]]), (1, [[30, 0], [94, 0]]), (1, [[50, 0], [55, -8], [60, 0], [65, -8], [70, 0]])]
    return out + [(1, [[-96 + 24 * i, -34 if i % 2 else -44] for i in range(9)])]


PICTURES = {
    "convertible": icons.Icon(convertible, 2, {11: 60}, "an open-topped sports car cruising, then flat out"),
    "beach_hotel": icons.Icon(beach_hotel, 2, {11: 40}, "a seafront hotel with a neon fin and a palm, then all lit"),
    "helicopter": icons.Icon(helicopter, 2, {11: 60}, "a police helicopter, then with its searchlight on the ground"),
    "alligator": icons.Icon(alligator, 2, {11: 60}, "an alligator in the water, then with its jaws open"),
    "vice_six": icons.Icon(vice_six, 2, {11: 40}, "the numerals VI in neon, then between two palms with the sun behind"),
    "wanted_stars": icons.Icon(wanted_stars, 3, {11: 40}, "a row of five stars lighting up, the wanted level rising"),
    "speedboat": icons.Icon(speedboat, 2, {11: 60}, "a speedboat on the water, then its nose up over a wave"),
    "storm_flower": icons.Icon(storm_flower, 5, {11: 40}, "a flower bending in the wind, losing its petals, opening again"),
    "hurricane": icons.Icon(hurricane, 3, {11: 60}, "a hurricane from above, then a flower standing in its eye"),
    "price_tag": icons.Icon(price_tag, 2, {11: 40}, "a price tag with a heart on it, then the heart cracked"),
    "arrow_heart": icons.Icon(arrow_heart, 2, {11: 40}, "an arrow on its way to a heart, then through it"),
    "flood_house": icons.Icon(flood_house, 3, {11: 60}, "a house with the water rising to its roof"),
    "into_wind": icons.Icon(into_wind, 2, {11: 40}, "somebody leaning into the wind, feet dug in"),
}
icons.add(PICTURES, {"storm_flower": (3, {"story"}), "hurricane": (4, {"story"}), "price_tag": (2, {"story"}),
                     "arrow_heart": (3, {"story"}), "flood_house": (3, {"story"}), "into_wind": (3, {"story"}),
                     "vice_six": (4, {"story"}), "wanted_stars": (3, {"story"}), "speedboat": (4, {"story"}),
                     "convertible": (4, {"story"}), "beach_hotel": (3, {"story"}), "helicopter": (4, {"story"}), "alligator": (3, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

ICE, DUSK, ROSE = ("cyan", "white"), ("purple", "white"), ("red", "white")
BLOOM, GOLD, SEA = ("red", "green"), ("yellow", "white"), ("blue", "white")
POLICE, SWAMP = ("blue", "red"), ("green", "white")
NEON = ("purple", "cyan")                                             # hot pink on the wall: the red and blue beams together
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3.
LINES = [
    (65.22, "arrow_heart", 0, ROSE, (0, 0, 2)),
    (66.66, "arrow_heart", 1, ROSE, (0, 2, 2)),
    (69.06, "price_tag", 0, GOLD, (1, 0, 2)),
    (70.72, "price_tag", 1, GOLD, (1, 3, 4)),
    (73.14, "storm_flower", 0, BLOOM, (2, 1, 2)),
    (74.55, "hurricane", 0, ICE, (2, 5, 1)),
    (76.08, "sun", 0, GOLD, (3, 2, 3)),
    (78.00, "sun", 1, GOLD, (3, 6, 2)),
    (81.60, "arrow_heart", 1, ROSE, (4, 2, 2)),
    (84.36, "price_tag", 0, GOLD, (5, 0, 2)),
    (85.95, "price_tag", 1, GOLD, (5, 4, 3)),
    (88.44, "storm_flower", 1, BLOOM, (6, 1, 2)),
    (89.80, "hurricane", 1, ICE, (6, 5, 1)),
    (91.20, "into_wind", 0, DUSK, (7, 0, 3)),
    (92.64, "into_wind", 1, DUSK, (7, 5, 2)),
    (95.46, "bolt", 0, GOLD, (8, 0, 2)),
    (98.22, "flood_house", 0, SEA, (9, 0, 1)),
    (99.66, "bolt", 1, GOLD, (9, 2, 1)),
    (102.42, "heart", 0, ROSE, (10, 1, 2)),
    (104.04, "price_tag", 1, ROSE, (10, 4, 1)),
    (106.92, "flood_house", 1, SEA, (11, 2, 2)),
    (108.54, "flood_house", 2, SEA, (11, 4, 2)),
    (127.68, "bolt", 0, GOLD, (12, 5, 3)),
    (129.18, "stopwatch", 0, ICE, (13, 1, 3)),
    (130.68, "storm_flower", 2, BLOOM, (13, 4, 3)),
    (132.90, "couple", 0, ROSE, (14, 0, 3)),
    (135.36, "runner", 0, ICE, (14, 9, 2)),
    (137.46, "into_wind", 0, DUSK, (15, 0, 3)),
    (138.96, "lungs", 0, ROSE, (15, 6, 2)),
    (148.98, "arrow_heart", 0, ROSE, (16, 0, 2)),
    (150.42, "arrow_heart", 1, ROSE, (16, 2, 2)),
    (152.76, "price_tag", 0, GOLD, (17, 0, 2)),
    (154.32, "price_tag", 1, GOLD, (17, 3, 4)),
    (156.84, "storm_flower", 1, BLOOM, (18, 1, 2)),
    (158.28, "hurricane", 1, ICE, (18, 5, 1)),
    (159.90, "sun", 0, GOLD, (19, 2, 3)),
    (161.82, "sun", 1, GOLD, (19, 6, 2)),
    (165.50, "arrow_heart", 1, SIX, (20, 2, 2)),
    (168.06, "price_tag", 0, SIX, (21, 0, 2)),
    (169.60, "price_tag", 1, SIX, (21, 4, 3)),
    (172.02, "storm_flower", 2, SIX, (22, 1, 2)),
    (173.46, "hurricane", 2, SIX, (22, 5, 1)),
    (174.90, "into_wind", 0, SIX, (23, 0, 3)),
    (176.34, "into_wind", 1, SIX, (23, 5, 2)),
    (181.02, "storm_flower", 1, SIX, (33, 2, 4)),
    (182.46, "stopwatch", 1, SIX, (33, 6, 3)),
    (185.64, "hurricane", 0, SIX, (34, 5, 4)),
    (188.46, "storm_flower", 4, SIX, (35, 1, 1)),
    (189.90, "storm_flower", 2, SIX, (35, 3, 3)),
    (192.06, "into_wind", 1, SIX, (36, 1, 3)),
]
# Pictures with no words, by bar.
SCENES = {0: ("storm_flower", 0, BLOOM), 4: ("palm_sunset", 2, NEON), 8: ("hurricane", 0, ICE), 12: ("storm_flower", 1, BLOOM),
          16: ("beach_hotel", 0, NEON), 19.5: ("convertible", 0, NEON), 22: ("storm_flower", 1, BLOOM), 24: ("hurricane", 2, ICE),
          29: ("wanted_stars", 2, GOLD), 31: ("helicopter", 1, SEA), 61: ("speedboat", 1, NEON), 64.5: ("storm_flower", 3, BLOOM),
          74: ("storm_flower", 3, BLOOM), 76: ("beach_hotel", 1, NEON),
          105: ("vice_six", 1, NEON), 109: ("storm_flower", 4, BLOOM), 115.7: ("storm_flower", 4, BLOOM)}
# What goes by between the phrases in the loud parts.
PASSING = (("eyes", 1), ("helicopter", 0), ("alligator", 1), ("birds", 1), ("flamingo", 1), ("flood_house", 1))
OWN = {"flamingo": NEON, "helicopter": POLICE, "alligator": SWAMP}          # these keep their own colours
HITS = {26: ("hurricane", 0, ICE), 42: ("storm_flower", 1, BLOOM), 58: ("vice_six", 0, NEON), 66: ("convertible", 1, NEON),
        86: ("hurricane", 2, SIX), 102: ("storm_flower", 4, SIX)}


def page(lyrics: str | None = None) -> list[list[str]]:
    """The private page as its lines, each a list of words."""
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    rows = [r for _, lines in parse_lyrics(lyrics, tags={})[0] for r in lines]
    return [re.sub(r"[^A-Z0-9' ]", "", r.text.upper().replace("\u2019", "'")).split() for r in rows]


def caption(words: list[list[str]], ref: tuple) -> str:
    line, first, count = ref
    return " ".join(words[line][first:first + count]) if line < len(words) else ""


# --- the score ---------------------------------------------------------------------------------------------------

# section -> (drawn colours, the built-in movements in turn)
B, C, W, V, R, Y, N = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD, m.GREEN
BEAMS = {"far off": (ICE, C, W, "twin bloom"), "closer": (DUSK, V, W, "orbit"), "held breath": (ICE, C, W, "bloom"),
         "storm 1": (("cyan", "blue"), C, B, "weave rails gate_rush pinwheel"), "the eye": (ROSE, R, W, "bloom orbit"),
         "storm 2": (GOLD, Y, C, "star_chase weave pinwheel gate_rush"), "still standing": (ICE, C, W, "twin")}
CALM = "geo:horizon_grid haze:light_sheet_sweep haze:liquid_sky haze:searchlights haze:portal haze:ceiling_and_floor"
HARD = ("haze:scissor_planes reel:lattice_dense geo:star_8_3 reel:corner_beams geo:nested_triangles haze:triangle_corridor "
        "reel:radial_star haze:three_planes geo:moire reel:cross_curtain geo:star_9_4 haze:fan_swing geo:nested_squares")


def _frame(s: m.Score, at: float, name: str, k: int, colours: tuple, text: str, role: str) -> None:
    """A picture whole at `at`, its words under it; alone it takes the whole wall. Fitted to the time there is."""
    icon, each = icons.ICONS[name], colours == SIX
    room = min(145, s.room(at))
    if text:
        scheme = "rainbow" if each else {"yellow": "gold", "purple": "violet"}.get(colours[0], colours[0])
        letters = m.lettering(text, "Futural", scheme, 105, y=-205, budget=room - 40, width=300)
        points = m.hard_fit(icons.icon(name, k, colours, 165, 0, 75, each=each), room - len(letters)) + letters
        motion = {11: 40}                                            # words are read: no turning or pulsing
    else:
        points, motion = m.hard_fit(icons.icon(name, k, colours, 270, each=each), room), icon.motion
    s.picture(f"picture: {name}", [(at, points)], motion, text=text or None, role=role, names=(name,))


def _drawn(look, at: float, colours: tuple, k: int, budget: int) -> show.Cue:
    """A library look as one drawn frame, light enough to go out between two others."""
    cue = look.cues(at, grid=G, beats=4, colors=colours, k=k)[0]
    cue.points, cue.label = m.hard_fit(cue.points, budget), f"beams: {look.name}"
    cue.cnf = list(cue.cnf or [0] * 13)
    cue.cnf[5] = 0                                                   # a size pulse cut short shows as a dot
    if not any(cue.cnf):
        cue.cnf[11] = 120
    return cue


def _builtin(built: list, at: float, move: str, a: int, b: int, k: int, beats: float) -> bool:
    """One of the projector's own movements, stepping on the beat, as many steps as there is time to send."""
    steps = getattr(m, move)(a, b, k)
    for count in (8, 4, 3, 2):
        scenes = G.fit(steps[:count], beats)
        cue = show.program(at, f"beams: {move}", scenes)
        cue.scenes = scenes
        if _place(built, cue, "movement"):
            return True
    return False


def cues(lyrics: str | None = None) -> list[show.Cue]:
    from .. import library                                           # it also brings in the pictures other songs drew
    s, words = m.Score(G, bar), page(lyrics)
    rows = [(at, "voice", (name, k, colours, caption(words, ref))) for at, name, k, colours, ref in LINES]
    rows += [(bar(n), "scene", (name, k, colours, "")) for n, (name, k, colours) in SCENES.items()]
    rows += [(bar(n), "impact", colours) for n, colours in HITS.items()]
    for at, role, what in sorted(rows, key=lambda r: r[0]):
        if role != "impact":
            _frame(s, at, *what, role)
            continue
        n, (name, k, colours) = round((at - BAR0) / BAR), what
        points = icons.icon(name, k, colours, 330, each=colours == SIX)
        s.slam(n, f"DROP: {name}", points, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 109):
        if n in HELD or any(n in gap for gap in GAPS):               # the VI stays up; the bass is out: only the voice
            continue
        name = section(n)
        colours, a, b, moves = BEAMS[name]
        moves, hard = moves.split(), name in HARD_SECTIONS
        if n % 8 >= 4:
            colours, a, b = colours[::-1], b, a
        pick = lambda i: looks[hard][i % len(looks[hard])]
        if not hard:                                                 # a look every two bars, drawn and built-in by turns
            if n % 2 and any(abs(c.at - bar(n - 1)) < BAR for c in built if getattr(c, "role", "") == "movement"):
                continue
            for beat in (0, 1, 2):
                if n % 4 < 2 and _builtin(built, bar(n, beat), moves[n // 4 % len(moves)], a, b, n % 4, 8):
                    break
                if _place(built, _drawn(pick(n // 2), bar(n, beat), colours, n, 80), "movement"):
                    break
            continue
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 26
        if turn in (0, 2):                                           # the projector's own movement, a whole bar
            if any(_builtin(built, bar(n, beat), moves[n // 2 % len(moves)], a, b, n % 4, 4) for beat in (0, 1, 2)):
                continue
        if turn == 3:                                                # a picture goes by between the phrases
            every = n >= PEAK
            thing, k = PASSING[n // 4 % len(PASSING)]
            tint = OWN.get(thing) or (SIX if every else colours)
            points = m.hard_fit(icons.icon(thing, k, tint, 270, each=every and tint == SIX), 90)
            if _place(built, show.frame(bar(n), f"picture: {thing}", points, icons.ICONS[thing].motion), "passing"):
                continue
        for beat in (0, 2):                                          # two drawn looks, half a bar each
            for late in (0, 1):
                if _place(built, _drawn(pick(2 * n + beat // 2), bar(n, beat + late), colours, n, 45), "movement"):
                    break
    return show.build(show.chain(built))


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """When each line's picture lands, and its words (or only how long they are)."""
    known, out = page(lyrics), []
    for at, name, k, _, ref in LINES:
        text = caption(known, ref)
        out.append(f"{at:7.2f}  {where(at):26s} {name + ' ' + str(k):18s} {text if words else f'({len(text)} letters)'}")
    return "\n".join(out)


if __name__ == "__main__":
    print(slot_report())
