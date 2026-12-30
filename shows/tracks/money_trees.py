"""Money Trees - Kendrick Lamar, Jay Rock. One tree through one day.

The file: 386.927 s decoded (the row says 386.906). Album version, with the spoken scene at the end.

Grid, measured on this file. 72.000 BPM; bar n starts at 0.060 + 3.3333 n seconds.
  - The snare is on beats 2 and 4 of every bar that has drums and the kick on sixteenths 0, 7 and 10 (beats 1, 2.75, 3.5), so the
    analyser's 144 is double time and two of its bars are one of these.
  - Folding the kicks at 71.998 and 72.002 is worse than at 72.000, and the kicks sit equally early in bars 8-24 and 88-103
    (a median of 2.8 ms both times): no drift over 320 s.
  - The drums are a loop of four bars. In its third bar the kick and bass fall 6-7 dB from beat 3 on (a breath), and its fourth
    has extra hits.
  - The voice was found by taking the median of the loop away. The refrain comes back almost exactly: bars 24-31, 56-63 and
    96-103 are the same eight (correlation 0.70-0.97), and so are 32-39 and 64-71 (0.80-0.95).
  - The analyser's drops (its bars 16, 64, 112) are bars 8, 32 and 56 here. It missed the drums coming back at 88 and 96.

    bars      time      what plays                                  what is on the wall
    0-7       0:00.1    guitar loop and hats; bass from bar 2       before dawn: blue beams in the haze, nothing drawn
    8-23      0:26.7    DROP. drums and bass, verse 1               the seed splits, sprout, sapling, first coins, in leaf
    24-31     1:20.1    refrain, first half, no drums               the shade: cool green, somebody asleep under the tree
    32-39     1:46.7    DROP. refrain, second half                  noon, gold and white: coins, scales, hearts, the A-Knot
    40-47     2:13.4    verse 2                                     afternoon, green and gold: birds, the knot on the top bough
    48-55     2:40.1    verse 2, no drums                           the light goes, violet and gold: the first leaves blow off
    56-63     3:06.7    DROP. refrain, first half, over drums       sundown: its pictures a step further on, red and gold
    64-71     3:33.4    refrain, second half                        the wind: the projector's own leaves, then coins blown sideways
    72-79     4:00.1    bridge: shouts on beats 2 and 3             two crosses of beams a bar, red then white; a picture between
    80-87     4:26.7    verse 3 (second voice), no drums            rain, white and blue
    88-91     4:53.4    DROP. verse 3, drums                        the storm: the projector's own lightning, a snake in the grass
    92-95     5:06.7    verse 3, no drums                           bare branches, two coins on the ground
    96-103    5:20.1    DROP AND PEAK. refrain, first half, drums   the rainbow, the only one: all of its pictures in every colour
    104-115   5:46.7    drums stop dead; two people talking         night: telephone, tape, headlights, domino; the credits; one new
                                                                    leaf, a seed, dark

The motif is the tree (STAGES). It stands alone in the loop's breath, every four bars, and has always changed since the last time.
Verses go one line to a bar: beams on the kick, a picture on the snare, its answer at beat 2.5. Before each drop the picture is
taken away, beams speed up, and it is dark for 0.98 s; the first light is a Program graphic, which appears whole on the kick.
The colours follow the light: blue, white and green, green and gold, violet, red and gold, white and cyan, white and blue,
rainbow, night blue. Never more than three at once outside the rainbow.

Credits: KENDRICK LAMAR (bar 108), JAY ROCK (110), MONEY TREES in Times Roman (in the rainbow at 103, and at 113).

Words: only from the user's own page, music/money-trees-lyrics.txt, when there is one. A bar's word goes under its picture if
it is on the short list WELCOME. Without the page every bar has its picture and nothing is missing.

Estimates, not measurements: that a line of a verse is one bar (from where the voice starts, to about a quarter beat, with no
page to check it against); which picture belongs to which line; where things fall in the spoken scene.
"""

from __future__ import annotations

import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

# --- pictures of this song's own (strokes in a box of -100..100, y up) -------------------------------------------
# Roles in the tree: 0 wood, 1 coins and leaves, 2 canopy, 3 shade / figure / rain.

_arc, _all = icons.arc, icons.arrange
TIPS = ((-68, 50), (70, 46), (0, 78), (-38, 66), (38, 68), (-86, 22), (88, 18), (-14, 44), (22, 40))


def _coin(x: float, y: float, r: float = 11, turn: float = 0) -> list:
    """A coin for a leaf: a hexagon with a bar down it (thinner as it turns)."""
    w = r * abs(math.cos(math.radians(turn))) + 2
    return [(1, _arc(x, y, w, r, 90, 450, 6)), (1, [[x, y + r * 0.5], [x, y - r * 0.5]])]


def _bent(parts: list, wind: float) -> list:
    """The tree leaning downwind: the higher, the further; the roots stay where they are."""
    if not wind:
        return parts
    push = lambda x, y: [x + wind * max(0, (y + 60) / 150) ** 1.4 * 42, y - abs(wind) * max(0, (y + 60) / 150) ** 2 * 14]
    return [(role, [push(x, y) for x, y in stroke]) for role, stroke in parts]


def _lean(parts: list) -> list:
    """The leaning tree brought back inside the box, its foot still on the ground line."""
    return _all(parts, scale=0.82, dx=-14, dy=-16)


def _wood(twigs: bool = False) -> list:
    """The trunk from its roots to its five boughs, in four strokes; twigs: the winter tree's bare ends."""
    out = [(0, [[-36, -90], [-16, -74], [-11, -34], [-20, -4], [-46, 18], [-66, 44]]),
           (0, [[38, -90], [16, -72], [11, -32], [20, 0], [46, 16], [68, 40]]),
           (0, [[-38, 58], [-18, 20], [-3, 6], [0, 70]]), (0, [[-1, 22], [22, 34], [37, 60]])]
    if twigs:
        out += [(0, [[-46, 18], [-76, 26], [-92, 20]]), (0, [[46, 16], [78, 22], [94, 14]]),
                (0, [[-66, 44], [-72, 68]]), (0, [[-60, 36], [-88, 48]]), (0, [[-38, 58], [-46, 84]]), (0, [[-33, 48], [-18, 72]]),
                (0, [[0, 70], [-8, 94]]), (0, [[0, 56], [14, 84]]), (0, [[37, 60], [36, 86]]), (0, [[33, 52], [54, 72]]),
                (0, [[68, 40], [76, 66]]), (0, [[62, 34], [90, 44]])]
    return out


def _canopy(bumps: int = 9) -> list:
    """The outline of the leaves: a ring of scallops round the boughs."""
    pts = []
    for i in range(bumps * 3 + 1):
        a = math.radians(-65 + 310 * i / (bumps * 3))
        r = 1.0 if i % 3 else 0.84
        pts.append([95 * r * math.cos(a), 48 + 47 * r * math.sin(a)])
    return [(2, pts)]


def _sleeper(k: int = 0) -> list:
    """Somebody with their back against the trunk and their legs stretched out in the shade."""
    return [(3, _arc(30, -50, 7, 8, 90, 450, 6)), (3, [[27, -59], [22, -84], [46, -74 + 3 * k], [58, -88], [68, -86]]), (3, [[25, -68], [42, -72]])]


GROUND = [(2, [[-98, -90], [98, -90]])]
STAGES = ("seed", "seed split", "sprout", "sapling", "first coins", "in leaf", "the shade", "in the wind", "in the storm", "bare",
          "rainbow", "night: one new leaf", "rainbow, and the sleeper up")


def money_tree(k: int = 0) -> list:
    """The tree of the song, a stage of its day at a time: see STAGES."""
    k %= len(STAGES)
    leaf = lambda x, y, dx, dy: (1, [[x + dx * f + dy * g, y + dy * f - dx * g] for f, g in
                                     ((0, 0), (0.3, -0.24), (0.65, -0.2), (1, 0), (0.65, 0.2), (0.3, 0.24), (0, 0))])
    if k == 0:
        return [(1, _arc(0, -8, 34, 52, 90, 450, 12)), (0, [[0, 44], [-8, 16], [2, -10], [-4, -34]]), (2, [[-98, -62], [98, -62]])]
    if k == 1:
        return [(1, _arc(-22, -14, 34, 52, 100, 280, 7)), (1, _arc(22, -14, 34, 52, 80, -100, 7)), (0, [[0, -62], [0, 0], [12, 40], [4, 82]]),
                leaf(6, 76, 44, 16), (2, [[-98, -62], [98, -62]])]
    if k == 2:
        return [(0, [[0, -62], [4, -20], [-2, 28]]), leaf(-2, 24, -64, 44), leaf(-2, 24, 62, 52), (0, [[0, -62], [-14, -84]]),
                (0, [[0, -62], [16, -88]]), (2, [[-98, -62], [98, -62]])]
    if k == 3:
        return [(0, [[-2, -90], [2, -40], [-4, 6], [2, 84]]), (0, [[0, -34], [-46, 6]]), (0, [[-2, -8], [48, 34]]), (0, [[-3, 26], [-36, 60]]),
                leaf(-46, 6, -34, 22), leaf(48, 34, 40, 12), leaf(-36, 60, -26, 28), leaf(2, 84, 28, 14), leaf(20, 12, 34, -14), *GROUND]
    if k == 4:
        return _wood() + [c for i, (x, y) in enumerate(TIPS[:5]) for c in _coin(x, y + 8, 13, 0)] + GROUND
    if k == 5:
        return _wood() + _canopy() + [c for i in (0, 1, 2, 5, 6, 7, 8) for c in _coin(*TIPS[i], 11, 25 * i)] + GROUND
    if k == 6:
        shade = [(3, [[x, -90], [x + 18, -90]]) for x in (-88, -60, 78)] + [(3, [[x - 8, -97], [x + 10, -97]]) for x in (-72, -40, 40, 66)]
        return _wood() + _canopy() + [c for i in (0, 1, 2, 5, 6) for c in _coin(*TIPS[i], 11, 30 * i)] + shade + _sleeper()
    if k == 7:
        loose = [c for x, y, t in ((86, 84, 20), (96, -6, 60), (62, -40, 40)) for c in _coin(x, y, 9, t)]
        return _lean(_bent(_wood() + _canopy() + [c for i in (0, 2, 3, 7) for c in _coin(*TIPS[i], 11, 25 * i)], 0.9) + loose + GROUND)
    if k == 8:
        rain = [(3, [[x, 98], [x + 26, 40]]) for x in (-98, -70, -40)] + [(3, [[x, 14], [x + 26, -44]]) for x in (-92, -62)] + \
               [(3, [[x, 0], [x + 26, -58]]) for x in (44, 70)]
        return _lean(_bent(_wood(True), 1.35) + [c for x, y, t in ((82, 80, 30), (92, 36, 60)) for c in _coin(x, y, 10, t)] + rain + GROUND)
    if k == 9:
        return _wood(True) + [c for c in _coin(-62, -86, 9, 40) + _coin(66, -84, 9, 60)] + [(3, [[-98, -97], [98, -97]])]
    if k in (10, 12):
        bow = [(role, _arc(0, -34, 98 - 7 * i, 124 - 9 * i, 8, 172, 12)) for i, role in enumerate((1, 2, 5) if k == 10 else (1, 2, 3, 5))]
        up = _all([(2, stroke) for _, stroke in icons.person(2)], scale=0.27, dx=52, dy=-66) if k == 12 else []
        return bow + _all(_wood(), scale=0.74, dy=-24) + [(1 + i % 6, s) for i, (x, y) in enumerate(TIPS[:7])
                                                          for _, s in _coin(x * 0.74, y * 0.74 - 20, 10)[:1]] + up
    moon = [(3, _arc(62, 72, 22, 22, 50, 310, 8) + _arc(70, 72, 15, 18, 290, 70, 6)[1:] + [_arc(62, 72, 22, 22, 50, 310, 8)[0]])]
    return _wood(True)[:10] + [leaf(-40, 60, -34, 30)] + moon + [(2, [[-98, -90], [98, -90]])]


def _wavy(x: float, y: float, h: float, a: float, n: int = 4, s: int = 1) -> list:
    return [[x + a * s * (1 if i % 2 else -1), y + h * i / n] for i in range(n + 1)]


def noodle_bowl(k: int = 0) -> list:
    """A bowl of noodles with chopsticks standing in it; the steam leans one way, then the other."""
    return [(0, [[-86, 2], [86, 2]]), (0, [[86, 2], [70, -44], [34, -74], [34, -88], [-34, -88], [-34, -74], [-70, -44], [-86, 2]]),
            (1, [[-70, 2], [-58, 16], [-44, 4], [-30, 18], [-16, 4], [0, 18], [14, 4]]), (0, [[26, 2], [70, 92]]), (0, [[44, 2], [92, 84]]),
            *[(1, _wavy(x, 28, 52, 6, 4, 1 - 2 * (k % 2))) for x in (-60, -30, 0)]]


def silver_spoon(k: int = 0) -> list:
    """A spoon: 0 lying at a slant, 1 stood up with a glint on it."""
    s = _all([(0, _arc(0, 56, 26, 38, -90, 270, 12)), (0, [[0, 18], [-3, -60], [-9, -90], [9, -90], [3, -60], [0, 18]]),
              (1, _arc(0, 56, 14, 24, 110, 200, 3))], turn=(-42, 0)[k % 2])
    return s + ([(1, [[-60, 74], [-40, 74]]), (1, [[-50, 86], [-50, 62]])] if k % 2 else [])


def pot_of_gold(k: int = 0) -> list:
    """A round pot brim-full of coins; on the second step they jump."""
    up = (0, 22)[k % 2]
    pot = [(0, [[-66, 14], [66, 14], [60, 0], [-60, 0], [-66, 14]]), (0, _arc(0, -28, 74, 52, 148, 392, 10)),
           (0, [[-40, -72], [-48, -92]]), (0, [[40, -72], [48, -92]])]
    return pot + [c for x, y in ((-36, 30 + up), (0, 34 + 2 * up), (36, 30 + up)) for c in _coin(x, y, 17)] + _coin(18, 66 + up, 15)


def hamburger(k: int = 0) -> list:
    """A burger; on the second step the lid lifts."""
    up = (0, 22)[k % 2]
    return [(0, [[-80, 22 + up], *_arc(0, 22 + up, 80, 56, 180, 0, 8)[1:], [-80, 22 + up]]),
            (1, [[-86, 6], [-58, -8], [-30, 8], [0, -8], [30, 8], [58, -8], [86, 6]]), (0, [[-80, -18], [80, -18], [80, -36], [-80, -36], [-80, -18]]),
            (0, [[-80, -46], [80, -46], [66, -76], [-66, -76], [-80, -46]]), *[(1, [[x, 50 + up], [x + 10, 56 + up]]) for x in (-34, 0, 30)]]


def buckled_belt(k: int = 0) -> list:
    """A belt and its buckle: 0 undone, its tongue out; 1 done up."""
    gap = (34, 0)[k % 2]
    return [(0, [[-98, 22], [-30 - gap, 22], [-30 - gap, -22], [-98, -22]]), (1, [[-30 - gap, 36], [30 - gap, 36], [30 - gap, -36], [-30 - gap, -36], [-30 - gap, 36]]),
            (0, [[98, 22], [20, 22], [4, 0], [20, -22], [98, -22]]), (1, [[-30 - gap, 0], [22 - gap / 2, 0]]),
            *[(1, [[x, 5], [x, -5]]) for x in (44, 62, 80)]]


def fireside_stocking(k: int = 0) -> list:
    """A Christmas stocking hanging from its loop, swinging."""
    return _all([(1, [[-34, 88], [30, 88], [30, 60], [-34, 60], [-34, 88]]),
                 (0, [[-28, 60], [-28, -24], [-62, -48], [-70, -70], [-54, -88], [-20, -84], [24, -40], [24, 60]]),
                 (1, [[-28, -22], [-6, -34], [-4, -66]]), (0, [[24, 88], [32, 98], [20, 98], [24, 88]])], turn=(-7, 9)[k % 2])


def cheese_wedge(k: int = 0) -> list:
    """A wedge of cheese; a bite is gone on the second step."""
    front = [[-88, 0], [88, 0], [88, -60], [-88, -60], [-88, 0]] if not k % 2 else \
        [[-88, 0], [88, 0], [88, -14], [66, -22], [62, -38], [78, -50], [88, -60], [-88, -60], [-88, 0]]
    return [(0, front), (0, [[-88, 0], [38, 58], [88, 0]]), *[(1, _arc(x, y, r, r * 0.8, 90, 450, 6)) for x, y, r in ((-46, -30, 14), (6, -22, 10), (32, -44, 12), (20, 24, 10))]]


def grass_serpent(k: int = 0) -> list:
    """A snake rearing up out of long grass; on the second step it sways the other way and its tongue comes out."""
    s = (1, -1)[k % 2]
    out = [(0, [[-84, -78], [-30, -88], [34, -80], [52, -58], [30, -38], [-16, -30], [-34 * s, -4], [-22 * s, 26], [14 * s, 44], [16 * s, 62],
                [2 * s, 84], [30 * s, 96], [54 * s, 80], [40 * s, 60], [16 * s, 62]])]
    out += [(1, _arc(32 * s, 80, 4, 4, 90, 450, 4))] + ([(1, [[54 * s, 80], [76 * s, 80], [90 * s, 90]]), (1, [[76 * s, 80], [90 * s, 70]])] if k % 2 else [])
    return out + [(1, [[x - 12, -92], [x - 18, h - 14], [x - 4, -84], [x + 4, h], [x + 10, -92]]) for x, h in ((-82, -20), (78, -14))]


def high_top(k: int = 0) -> list:
    """A high-top trainer: 0 on the ground, 1 kicking, with speed lines."""
    shoe = [(0, [[-70, 78], [-14, 78], [-6, 26], [40, -4], [84, -14], [92, -44], [-74, -44], [-70, 78]]), (1, [[-76, -44], [-76, -64], [94, -64], [92, -44]]),
            (1, [[-12, 58], [10, 64]]), (1, [[-8, 38], [16, 42]]), (1, [[2, 20], [26, 26]]), (1, [[-64, -34], [-20, -6], [4, -40]])]
    return _all(shoe, turn=(0, 24)[k % 2], scale=(1, 0.86)[k % 2]) + ([(1, [[-96, y], [-70, y - 8]]) for y in (-10, -36, -62)] if k % 2 else [])


def tower_blocks(k: int = 0) -> list:
    """A skyline of tower blocks; different windows are lit on each step."""
    line = [[-98, -80], [-98, 10], [-58, 10], [-58, 62], [-18, 62], [-18, -14], [10, -14], [10, 90], [50, 90], [50, 26], [94, 26], [94, -80], [-98, -80]]
    lit = (((-84, -20), (-46, 36), (-46, -20), (22, 60), (22, 4), (64, -4)), ((-84, -50), (-46, 8), (24, 32), (24, -36), (66, -34), (66, 4)))[k % 2]
    return [(0, line)] + [(1, [[x, y], [x + 14, y], [x + 14, y - 14], [x, y - 14], [x, y]]) for x, y in lit]


def bell_chapel(k: int = 0) -> list:
    """A small chapel; the bell in its tower swings."""
    s = (-1, 1)[k % 2]
    return [(0, [[-84, -84], [-84, 0], [-28, 34], [-28, 60], [0, 96], [28, 60], [28, 34], [84, 0], [84, -84], [-84, -84]]),
            (1, _all([(1, [[-12, 24], [-7, 46], [7, 46], [12, 24], [-12, 24]])], turn=14 * s, dx=6 * s)[0][1]), (0, [[-20, -84], [-20, -44], [0, -26], [20, -44], [20, -84]]),
            (1, [[-60, -30], [-60, -56]]), (1, [[60, -30], [60, -56]])]


def back_alley(k: int = 0) -> list:
    """Looking down an alley: two walls and the path between them; the camera moves up on the second step."""
    z = (22, 34)[k % 2]
    return [(0, [[-98, 92], [-z, z], [-z, -z], [-98, -92]]), (0, [[98, 92], [z, z], [z, -z], [98, -92]]), (1, [[-z, -z], [z, -z]]),
            (1, [[-80, 40], [-54, 26], [-54, -10], [-80, -14], [-80, 40]]), (1, [[80, 40], [54, 26], [54, -10], [80, -14], [80, 40]]),
            (1, [[0, -z - 8], [0, -z - 24]]), (1, [[0, -z - 34], [0, -92]])]


def domino_tile(k: int = 0) -> list:
    """A domino; its spots change on the second step."""
    spots = (((-22, 66), (22, 26), (-22, -26), (22, -26), (0, -46), (-22, -66), (22, -66)), ((0, 46), (-22, -26), (22, -66), (0, -46)))[k % 2]
    return _all([(0, [[-46, 92], [46, 92], [46, -92], [-46, -92], [-46, 92]]), (0, [[-34, 0], [34, 0]]),
                 *[(1, _arc(x, y, 8, 8, 90, 450, 4)) for x, y in spots]], turn=(-12, 14)[k % 2])


MINE = {
    "money_tree": icons.Icon(money_tree, len(STAGES), {11: 80}, "a tree through one day: seed, sprout, coin leaves, shade, wind, storm, bare, rainbow, a new leaf"),
    "noodle_bowl": icons.Icon(noodle_bowl, 2, {11: 70}, "steam leaning one way and the other over a bowl of noodles"),
    "silver_spoon": icons.Icon(silver_spoon, 2, {11: 110}, "a spoon at a slant, then upright with a glint"),
    "pot_of_gold": icons.Icon(pot_of_gold, 2, {11: 90}, "a pot of coins; they jump"),
    "hamburger": icons.Icon(hamburger, 2, {11: 60}, "a burger whose lid lifts"),
    "buckled_belt": icons.Icon(buckled_belt, 2, {11: 110}, "a belt done up"),
    "fireside_stocking": icons.Icon(fireside_stocking, 2, {11: 60}, "a stocking swinging from its loop"),
    "cheese_wedge": icons.Icon(cheese_wedge, 2, {11: 110}, "a wedge of cheese, then a bite out of it"),
    "grass_serpent": icons.Icon(grass_serpent, 2, {11: 130}, "a snake sliding through long grass"),
    "high_top": icons.Icon(high_top, 2, {11: 60}, "a trainer, then a kick"),
    "tower_blocks": icons.Icon(tower_blocks, 2, {11: 50}, "tower blocks, their windows taking turns"),
    "bell_chapel": icons.Icon(bell_chapel, 2, {11: 50}, "a chapel, its bell swinging"),
    "back_alley": icons.Icon(back_alley, 2, {11: 50}, "a walk down an alley"),
    "domino_tile": icons.Icon(domino_tile, 2, {8: 150}, "a domino turning over"),
}
icons.add(MINE, {"money_tree": (4, {"story", "festive"}), "noodle_bowl": (2, {"playful"}), "silver_spoon": (2, {"playful"}), "pot_of_gold": (3, {"festive"}),
                 "hamburger": (2, {"playful"}), "buckled_belt": (2, {"playful"}), "fireside_stocking": (2, {"festive"}), "cheese_wedge": (2, {"playful"}),
                 "grass_serpent": (3, {"dark"}), "high_top": (3, {"playful"}), "tower_blocks": (2, {"place"}), "bell_chapel": (2, {"place"}),
                 "back_alley": (2, {"place", "3d"}), "domino_tile": (2, {"playful"})})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "Money Trees"
ARTIST = "Kendrick Lamar, Jay Rock"
AUDIO = "music/money-trees.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "money-trees-lyrics.txt"
DURATION = 386.927
BPM = 72.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.060
G = m.Grid(BPM)

SECTIONS = [(0, "before dawn: haze"), (8, "verse 1: it grows"), (24, "refrain 1: the shade"), (32, "refrain 1: noon"), (40, "verse 2: in leaf"),
            (48, "verse 2: the light goes"), (56, "refrain 2: sundown"), (64, "refrain 2: the wind"), (72, "the bridge: two shouts a bar"),
            (80, "verse 3: rain"), (88, "verse 3: the storm"), (92, "verse 3: bare branches"), (96, "refrain 3: RAINBOW"), (104, "night"),
            (108, "night: the credits"), (112, "night: one new leaf")]
DROPS = (8, 32, 56, 88, 96)                 # the bars the drums come (back) in on: each out of the dark
PEAK, PEAK_END = 96, 104                     # the only bars the rainbow is allowed in
BREATHS = (10, 14, 18, 22, 34, 38, 42, 46, 50, 54, 58, 62, 66, 70, 74, 78, 82, 86, 94, 98, 102)     # third bar of a loop: the tree
BLACKOUT = 0.98                              # seconds of dark before a drop (what a list needs after a blackout, and a tenth)
HAZE_DROPS = tuple(n for r in [random.Random("money-trees")] for n in DROPS if r.random() < 1 / 3)
BUILTINS = {64: "prog:animation_a:27", 88: "prog:animation_a:15"}      # leaves blowing; lightning: two bars each


# How hard the pictures sway (the least the warp is, 0-255), from a bar on: the wind of the day. It rises to the storm, and drops
# for the bare branches; the rainbow dances.
WIND_FROM = ((0, 60), (8, 130), (24, 110), (32, 140), (48, 135), (56, 150), (64, 170), (80, 185), (92, 150), (96, 200), (104, 85))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the words: only ever from the user's own page ------------------------------------------------------------------

# (kind of section on the page, which one) -> (first bar, bars): one line a bar, measured on the voice
PLACES = {("verse", 0): (8, 16), ("chorus", 0): (24, 16), ("verse", 1): (40, 16), ("chorus", 1): (56, 16), ("bridge", 0): (72, 8),
          ("verse", 2): (80, 16), ("chorus", 2): (96, 8)}
KINDS = {"verse": "verse", "chorus": "chorus", "hook": "chorus", "refrain": "chorus", "prechorus": "chorus", "postchorus": "chorus", "bridge": "bridge",
         "interlude": "bridge"}
OWN_WORDS = ("MONEY TREES", "KENDRICK LAMAR", "JAY ROCK")
# A word of the page gets on the wall only if it is one of these, each a plain picture word of the shared vocabulary
# (lite.KEYWORD_ICONS). Nothing else is ever shown, whatever is on the page.
WELCOME = {"bird", "birds", "city", "clock", "crowd", "dream", "dreams", "family", "friend", "friends", "gold", "golden", "hand", "hands", "heart", "hearts",
           "home", "house", "light", "lights", "melody", "money", "moon", "morning", "music", "ocean", "peace", "people", "place", "radio", "rain", "river",
           "room", "sea", "sky", "song", "songs", "star", "stars", "street", "streets", "sun", "sunshine", "time", "town", "water", "wave", "waves",
           "wings", "wonder"}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a bar for every sung bar, with the page's line on it. The page's sections are matched by kind and
    order (a chorus in several parts counts once); a section with more or fewer lines than bars is spread evenly."""
    rows = [Slot(first + i, 4, "line", place, role=f"{place[0]} {place[1] + 1}, line {i + 1}") for place, (first, n) in PLACES.items() for i in range(n)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    merged: list[tuple[str, list]] = []
    for tag, lines in sections:
        kind = KINDS.get(re.sub(r"(one|two|three|i+|v)$", "", tag or ""))
        if kind and merged and merged[-1][0] == kind and kind != "verse":
            merged[-1][1].extend(lines)
        elif kind:
            merged.append((kind, list(lines)))
    seen, notes = {}, []
    for kind, lines in merged:
        place = (kind, seen.get(kind, 0))
        seen[kind] = place[1] + 1
        pool = [s for s in rows if s.section == place]
        if not pool:
            notes.append(f"{kind} {place[1] + 1}: no such section in the song ({len(lines)} lines not used)")
            continue
        if len(lines) != len(pool):
            notes.append(f"{kind} {place[1] + 1}: {len(lines)} lines over {len(pool)} bars, spread evenly")
        for i, slot in enumerate(pool):
            line = lines[i * len(lines) // len(pool)]
            slot.text, slot.yours = line.text or None, bool(line.text)
    return rows, notes


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:20} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def key_word(text: str | None) -> str | None:
    """The last welcome word of a line, in capitals, or None."""
    return next((w.upper() for w in reversed(re.findall(r"[a-z]+", (text or "").lower())) if w in WELCOME), None)


# --- the score ------------------------------------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}
STEADY = {"cloud": {11: 120}, "wristwatch": {11: 110}, "peace_sign": {11: 120}, "choice_doors": {11: 80}, "cheese_wedge": {11: 110}, "runner": {11: 150},
          "coin": {8: 150}, "birds": {11: 170}, "question": {8: 146}, "crown": {11: 120}, "candle": {11: 130}, "bubble": {11: 110}, "laugh": {11: 130},
          "door": {11: 110}, "eyes": {11: 130}, "stairway": {11: 90}, "house": {11: 70}}      # their own motions, minded for this song


def P(name: str, k: int = 0, colors: tuple = ("white", "green"), size: float = 235, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


def tree(stage: str, colors: tuple, size: float = 318, **how) -> list:
    return P("money_tree", STAGES.index(stage), colors, size, **how)


def shafts(color: str, k: int = 0) -> list:
    """Light coming down through leaves: slanted beams either side of a picture, a different pair each step."""
    a, b = ((330, 262), (300, 322))[k % 2]
    return m.segs([((-a, 330), (-b, -330)), ((b, 330), (a, -330))], color)


def rain(color: str, k: int = 0) -> list:
    """Rain either side of a picture: four slanted streaks that jump down the wall on the next step."""
    y = (330, 190)[k % 2]
    return m.segs([((sx - 24, y - d), (sx + 24, y - d - 170)) for sx, d in ((-300, 0), (-262, 230), (268, 60), (306, 290))], color)


def ring_of_coins(colors: tuple, k: int = 0, n: int = 8) -> list:
    """Coins all the way round, one big one in the middle."""
    parts = []
    for i in range(n):
        a = math.radians(360 / n * i + 11 * k)
        parts += [(i % 2, s) for _, s in _coin(82 * math.cos(a), 82 * math.sin(a), 13, 0)[:1]]
    return icons.render(parts + [(0, s) for _, s in _coin(0, 0, 44)], colors, 320)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.said = {int(s.bar): key_word(s.text) for s in rows}
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        if 0 < move.get(11, 0) and text is None:
            move = {**move, 11: max(move[11], next(w for first, w in reversed(WIND_FROM) if n >= first))}
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], NO_PULSE(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, size: float = 235, move: dict | None = None, note: str = "",
             light: list | None = None, word: bool = False, **how) -> show.Cue | None:
        """One of the pictures, with light (shafts or rain) either side of it if there is room. word: the page's word for
        this bar goes under the picture, if there is one that is welcome on the wall."""
        info = icons.ICONS[name]
        move = NO_PULSE(move or STEADY.get(name) or info.motion) or {11: 90}
        said = self.said.get(int(n)) if word else None
        label = f"{note or info.note}"
        if said:
            pts = P(name, k, colors, 118, y=178, **how)
            pts = m.shape_fit(pts, 40)
            letters = m.lettering(said, "Times Roman", "white", 150, y=-130, budget=max(30, self.room(bar(n, beat)) - len(pts)), width=300)
            return self.pic(n, beat, label + ", and the line's word", pts + letters, {11: 60}, text=said, look=f"icon:{name}")
        pts = P(name, k, colors, size, **how)
        turning = any(move.get(i, 0) >= 128 for i in (6, 7, 8, 9, 10))       # these would carry the light round with the picture
        if light and not turning and len(pts) + len(light) <= min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET):
            pts = pts + light
        return self.pic(n, beat, label, pts, move, look=f"icon:{name}")

    def tree(self, n: float, beat: float, stage: str, colors: tuple, move: dict, note: str = "", size: float = 318, extra: list | None = None,
             **how) -> show.Cue | None:
        cue = self.pic(n, beat, f"THE TREE, {note or stage}", tree(stage, colors, size, **how) + (extra or []), move, look="icon:money_tree")
        if cue:
            cue.stage = stage
        return cue

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn, k = m.PATTERNS[name], k % 4
        specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "strobe":
            specs = m.strobe(specs)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        return self.specs(n, beat, f"{a} and {b} beams: {name}" if wrap != "rainbow" else f"beams in every colour: {name}", specs[:steps], beats, look=f"beam:{name}")

    def two_beams(self, n: float, beat: float, first: str, second: str, a: str, b: str, k: int = 0) -> show.Cue | None:
        """Two patterns in one list, three quarters of a beat each: the end of a loop."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        specs = m.PATTERNS[first](ca, cb, k % 4)[:5] + m.PATTERNS[second](cb, ca, k % 4)[:5]
        return self.specs(n, beat, f"{a} and {b} beams: {first}, then {second}", specs, 1.3, look=f"beam:{first}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def lib(self, n: float, beat: float, name: str, colors: tuple, beats: float = 4, move: dict | None = None) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, library.get(name).note, [], look=name, raw=step.scenes)
        motion_ = move or NO_PULSE(step.motion or {}) or {8: 150}
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[name.split(":")[0]]
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        return self.pic(n, beat, f"{note}: {name.split(':')[1].replace('_', ' ')}", points, motion_, look=name)

    def hit(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The dark, then one bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="hit")

    def rise(self, n: int, beat: float, lit, label: str) -> None:
        """An accelerating strobe from bar n + beat to the dark before the next bar."""
        beats = 4 - BLACKOUT / BEAT - beat
        self.specs(n, beat, label, [], raw=G.riser(lit, beats, 0.2, 0.1), look="riser")


DAWN = ("cyan", "white")
MORNING = ("white", "green")
LEAF = ("green", "yellow")
NOON = ("yellow", "white")
SHADE = ("cyan", "green")
DUSK = ("purple", "yellow")
WIND = ("white", "cyan")
STORM = ("white", "blue")
NIGHT = ("blue", "white")
DAY_TREE = ("white", "yellow", "green", "green")


def _dawn(s: Score) -> None:
    """Bars 0-7, eight bars of nothing but beams in the haze: the hats tick, the guitar loops, the bass fades up from bar 2. One sheet
    of blue light; it lifts; two, then fans, a harp, a swell. Then all of it is taken away but one falling beam: the seed."""
    s.dark(-0.9, "dark")
    s.lib(0, 0, "reel:single_beam", ("blue",), move={6: 150, 11: 60})
    s.lib(1, 0, "haze:light_sheet_sweep", ("blue", "cyan"))
    s.lib(1, 2, "haze:searchlights", ("blue", "cyan"))
    s.lib(2, 0, "haze:three_planes", ("blue", "cyan"))
    s.lib(2, 2, "haze:light_sheet_sweep", ("cyan", "blue"), move={10: 160})
    s.lib(3, 0, "haze:fan_swing", ("blue", "cyan"))
    s.lib(3, 2, "haze:scissor_planes", ("cyan", "white"))
    s.lib(4, 0, "haze:laser_harp", ("cyan", "blue"), move={8: 150, 11: 110})
    s.lib(4, 2, "haze:harp_sweep", ("cyan", "white"))
    s.lib(5, 0, "haze:corkscrew", ("cyan", "blue"))
    s.lib(5, 2, "haze:ladder_climb", ("white", "cyan"), move={10: 165})
    s.lib(6, 0, "haze:sunburst_breathe", ("white", "cyan"), move={6: 160})
    s.lib(6, 2, "haze:beam_vortex", ("cyan", "white"))
    s.specs(7, 0, "taken away, a step a beat: a star, a cross, a V, one falling beam", m.take_away(m.CYAN, m.WHITE), 2.7, look="beam:take_away")


# (bar, first picture, second picture or None for beams, the beams that open the bar). A picture: (name, step, note).
VERSE_1 = {
    8: (None, ("people", 1, "line 1: three friends"), None),
    9: (("house", 0, "line 2: a house"), ("question", 0, "line 2: a question mark"), "fan_scan"),
    10: (("door", 1, "line 3: a door"), "sprout", None),
    11: (("wall_clock", 1, "line 4: a clock"), None, "ladder"),
    12: (("cloud", 0, "line 5: a cloud"), ("microphone", 1, "line 5: a microphone"), "curtain"),
    13: (("record", 1, "line 6: a record"), ("record", 3, "line 6: it turns"), "sweep"),
    14: (("telephone", 1, "line 7: a telephone"), "sapling", None),
    15: (("wind_flame", 0, "line 8: a flame"), None, "bloom"),
    16: (("noodle_bowl", 0, "line 9: a bowl of noodles"), ("chili", 1, "line 9: a chili"), "weave"),
    17: (("lowrider", 0, "line 10: a lowrider"), ("bubble", 1, "line 10: a speech bubble"), "rails"),
    18: (("thinking_head", 1, "line 11: a head, thinking"), "first coins", None),
    19: (("snowflake", 0, "line 12: a snowflake"), None, "scissor"),
    20: (("stairway", 0, "line 13: a stairway"), ("eyes", 1, "line 13: a pair of eyes"), "cross_click"),
    21: (("silver_spoon", 0, "line 14: a spoon"), ("silver_spoon", 1, "line 14: it shines"), "twin"),
    22: (("crown", 0, "line 15: a crown"), "in leaf", None),
    23: (("bell_chapel", 0, "line 16: a chapel"), None, "gate_rush"),
}
VERSE_2 = {
    40: (("cloud", 0, "line 1: the cloud again"), ("moon", 0, "line 1: a moon"), "orbit"),
    41: (("headphones", 1, "line 2: headphones"), ("sound_system", 1, "line 2: a sound system"), "star_chase"),
    42: (("people", 0, "line 3: the friends again"), "in leaf", None),
    43: (("lightbulb", 1, "line 4: an idea"), None, "iris"),
    44: (("coin", 0, "line 5: one coin"), ("coin", 1, "line 5: turning"), "lattice"),
    45: (("candle", 0, "line 6: a candle"), ("candle", 1, "line 6: the draught catches it"), "pinwheel"),
    46: (("spirit", 1, "line 7: a spirit, rising"), "first coins", None),
    47: (("singer", 1, "line 8: a singer"), None, "tunnel"),
    48: (("hamburger", 0, "line 9: a burger"), ("hamburger", 1, "line 9: the lid off"), "liquid"),
    49: (("buckled_belt", 0, "line 10: a belt"), ("heart", 2, "line 10: a heart"), "spiral"),
    50: (("handbag", 1, "line 11: a handbag"), "in the wind", None),
    51: (("car_front", 1, "line 12: headlights"), ("steering_wheel", 1, "line 12: a steering wheel"), "bloom"),
    52: (("hand", 1, "line 13: a hand"), ("hands", 1, "line 13: two hands"), "beam"),
    53: (("laugh", 0, "line 14: a laugh"), ("laugh", 1, "line 14: louder"), "twin"),
    54: (("pot_of_gold", 1, "line 15: a pot of gold"), "in the wind", None),
}
VERSE_3 = {
    80: (("tower_blocks", 0, "line 1: tower blocks"), ("tower_blocks", 1, "line 1: other windows light"), None),
    81: (("fireside_stocking", 0, "line 2: a stocking"), ("falling_glass", 2, "line 2: a glass tips"), "sweep"),
    82: (("dinner_plate", 1, "line 3: an empty plate"), "in the storm", None),
    83: (("praying", 0, "line 4: hands together"), ("praying", 1, "line 4: hands together, lit"), "liquid"),
    84: (("runner", 0, "line 5: a runner"), ("stopwatch", 2, "line 5: a stopwatch"), "scissor"),
    85: (("cheese_wedge", 0, "line 6: cheese"), ("temple", 1, "line 6: a building with columns"), "rails"),
    86: (("parent_and_child", 0, "line 7: a parent and child"), "in the storm", None),
}


def _verse(s: Score, table: dict, look, light) -> None:
    """The verse shape, one rapped line a bar in a four-bar loop: beams on the kick, the line's picture on the snare (beat 2),
    its answer on the kick at beat 3.5. In the loop's third bar the drums step back from beat 3, and the tree stands there alone,
    grown since the last time. In the fourth the answer is beams, twice."""
    for n, (first, second, opener) in table.items():
        colors, tree_colors, a, b = look(n)
        q = n % 4
        k = n // 4
        if opener:
            s.beam(n, 0, opener, a, b, k=k, beats=2)
        if first:
            s.icon(n, 0.6 if q == 2 else 1, *first[:2], colors, note=first[2], light=light(a, n))
        if q == 2:
            wind = {"in the wind": {11: 165}, "in the storm": {11: 215}}.get(second, {11: 105})
            extra, how = {42: (P("birds", 1, ("yellow",), 95, x=-245, y=265) + P("birds", 0, ("yellow",), 95, x=245, y=265), "birds round it"),
                          46: (brand.knot("white", size=170, y=240, budget=40), "with the A-Knot on its top bough"),
                          86: (P("bolt", 0, ("yellow",), 90, x=-240, y=200), "lightning beside it")}.get(n, ([], "alone while the drums step back"))
            s.tree(n, 2.5, second, tree_colors, wind, f"{second}, {how}", 318 if n not in (42, 46) else 240, extra, mirror=n in (54, 86),
                   y=-70 if n == 46 else 0)
        elif second:
            s.icon(n, 2.5, *second[:2], colors[::-1], size=262, note=second[2], light=light(b, n + 1), word=True)
        else:
            extra = {11: ("star_strobe", "fan_scan"), 15: ("cross_click", "tunnel"), 19: ("pinwheel", "lattice"), 23: ("weave", "take"),
                     43: ("scissor", "burst2"), 47: ("star_strobe", "weave")}[n]
            s.beam(n, 2.4, extra[0], b, a, k=k, beats=1.6, wrap="twist")
            if extra[1] == "take":
                s.specs(n, 3.2, "thinning out: a cross, one sheet", [m.spec(m.X, color=m.WHITE, rotate=170), m.spec(m.LINE, color=m.CYAN, rotate=150)], 0.8, look="beam:take_away")
            elif extra[1] == "burst2":
                s.beam(n, 3.2, "gate_rush", a, b, k=1, beats=1.6)
            else:
                s.beam(n, 3.2, extra[1], a, b, k=k + 1, beats=1.6, wrap="pump")


def _verse_1(s: Score) -> None:
    """Bars 8-23. Morning: white and green, gold from the first coins on. The seed splits on the first snare."""
    s.hit(8, m.SUN, "arcs", m.WHITE, "THE BEAT COMES IN: a white sun, spinning, the instant the kick lands", rotate=215, zoom=200)
    s.pic(8, 1, "THE TREE, seed: it splits on the first snare", tree("seed split", ("white", "green", "yellow"), 250), {11: 90}, look="icon:money_tree")
    young = ("white", "green", "yellow")

    def look(n):
        if n < 16:
            return MORNING, young, "green", "white"
        return LEAF, DAY_TREE if n >= 18 else young, "green", "yellow"
    _verse(s, VERSE_1, look, shafts)


def _refrain_shade(s: Score) -> None:
    """Bars 24-31: the refrain with the drums out (the same eight bars return at 56 and 96 over the drums). Cool: we are under
    the leaves. A star and hands held up; two ways to go; a crowd; a flame and an endless loop; one runner and back; water, an alley;
    then the picture the song is named for, with somebody asleep under it; and a heart."""
    c = SHADE
    s.lib(24, 0, "haze:rolling_swell", ("cyan", "green"), move={9: 140, 11: 120})
    s.icon(24, 1.6, "praying", 1, c, note="refrain, line 1: hands held up", light=shafts("green"))
    s.icon(24, 3, "sparkle", 0, ("white", "cyan"), 300, {6: 160}, note="refrain, line 1: a star")
    s.icon(25, 0.75, "path_fork", 0, c, 250, note="refrain, line 2: two ways", light=shafts("cyan", 1))
    s.icon(25, 2, "path_fork", 3, c, 290, note="refrain, line 2: they part", light=shafts("green"))
    s.beam(25, 3.4, "liquid", "green", "cyan", 1)
    s.icon(26, 0.75, "people", 1, c, 260, note="refrain, line 3: a crowd", light=shafts("green"))
    s.lib(26, 2.5, "haze:gateway", ("green", "cyan"), move={8: 150})
    s.icon(27, 1, "wind_flame", 0, ("white", "cyan"), 250, note="refrain, line 4: a flame", light=shafts("cyan"))
    s.icon(27, 2.75, "infinity", 2, c, 290, {11: 120, 8: 140}, note="refrain, line 4: an endless loop")
    s.icon(28, 0.4, "runner", 0, c, 250, {9: 140}, note="refrain, line 5: a runner", x=-150)
    s.icon(28, 1.6, "runner", 1, ("green", "cyan"), 250, note="refrain, line 5: and back", light=shafts("cyan"), mirror=True)
    s.beam(28, 3, "ladder", "cyan", "green", 1)
    s.icon(29, 0.75, "wave", 1, ("cyan", "blue"), 300, note="refrain, line 6: along the water")
    s.icon(29, 2, "back_alley", 0, ("green", "cyan"), 300, {11: 60, 8: 140}, note="refrain, line 6: an alley")
    s.tree(30, 1.5, "the shade", ("green", "yellow", "green", "blue"), {11: 85}, "line 7: in full leaf, and somebody asleep in its shade")
    s.icon(31, 0.5, "heart", 1, ("green", "white"), 250, {11: 110}, note="refrain, line 8: a heart", light=shafts("cyan", 1))
    s.rise(31, 1.9, lambda i: m.spec(m.STAR8, color=(m.GREEN, m.WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=220), "the bass stops: beams, faster and faster")


def _coins(s: Score, first: int, colors: tuple, pair: tuple, stage: str, turn: int) -> None:
    """The refrain's second half, a four-bar loop twice: a short call, and a longer line. Coins on the calls, hearts on the lines."""
    a, b = pair
    names = (("weave", "tunnel", "star_chase", "cross_click", "pinwheel"), ("rails", "iris", "scissor", "lattice", "ladder"),
             ("sweep", "orbit", "tunnel", "gate_rush", "weave"), ("fan_scan", "pinwheel", "star_strobe", "rails", "scissor"))[turn]
    n = first
    if n not in (32, 64):
        s.beam(n, 0, names[0], a, b, turn, 1.5)
    if n != 64:
        s.pic(n, 1.5, "the refrain, a short call: coins all the way round", ring_of_coins(colors, turn), {6: (150, 208)[turn % 2]}, look="coins")
        s.beam(n, 3, names[1], b, a, turn, 2, "pump")
        s.icon(n + 1, 0.6, *(("scales", 1), ("cash", 1), ("cash", 0), ("scales", 0))[turn], colors, 260, note="the refrain, the long line: weighed up", light=shafts(b))
        s.beam(n + 1, 1.95, names[2], a, b, turn, 1.5)
        s.icon(n + 1, 3.1, "heart", (1, 2, 1, 2)[turn], colors[::-1], 230, {11: 120}, note="the refrain, the long line: a heart")
    s.beam(n + 2, 0.45 if n != 64 else 0, names[3], b, a, turn, 2, "twist")
    s.tree(n + 2, 2.55, stage, DAY_TREE if turn < 2 else ("white", "yellow", "green", "cyan"), {11: (110, 120, 185, 200)[turn]}, f"{stage}, alone while the drums step back", mirror=turn == 3)
    s.beam(n + 3, 0, names[4], a, b, turn, 1.5)
    logo = ("logo:knot_halo", "logo:knot_hexagon", "logo:knot_diamond", "logo:knot_viewfinder")[turn]
    s.lib(n + 3, 1.25, logo, ("white", b if b != "white" else a), move={8: 160} if turn % 2 else {11: 90, 7: 150})
    s.two_beams(n + 3, 2.75, names[2], names[0], b, a, turn + 1)


def _refrain_noon(s: Score) -> None:
    """Bars 32-39: the drums back, gold and white: the sun straight overhead."""
    s.hit(32, m.STAR12, "lines", m.WHITE, "THE DRUMS ARE BACK: a white twelve-pointed star, spinning", rotate=225, zoom=205)
    _coins(s, 32, NOON, ("yellow", "white"), "in leaf", 0)
    _coins(s, 36, ("yellow", "green"), ("yellow", "green"), "the shade", 1)


def _verse_2(s: Score) -> None:
    """Bars 40-55. Afternoon, green and gold, with the drums; from 48 the drums are gone and the light goes with them: violet and gold,
    the wind gets up and the first leaves come off."""
    def look(n):
        if n < 48:
            return LEAF, DAY_TREE, "green", "yellow"
        return DUSK, ("purple", "yellow", "blue", "blue"), "purple", "yellow"
    _verse(s, VERSE_2, look, shafts)
    s.icon(55, 0.6, "house", 0, DUSK, 260, {8: 145}, note="verse 2, line 16: a house, turning", light=shafts("purple"))
    s.rise(55, 2, lambda i: m.spec(m.WEDGES, color=(m.VIOLET, m.WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=220), "the bass stops: beams, faster and faster")


def _refrain_sundown(s: Score) -> None:
    """Bars 56-63: the refrain over the drums. The same pictures a step on, in the colours of a low sun."""
    c = ("yellow", "red")
    s.hit(56, m.PETALS, "arcs", m.WHITE, "THE REFRAIN OVER THE DRUMS: a white flower opens and spins", rotate=220, zoom=195)
    s.icon(56, 1.4, "praying", 1, c, 270, note="refrain, line 1: hands held up", light=shafts("red"))
    s.icon(56, 2.75, "sunset", 1, c, 290, note="refrain, line 1: the sun going down")
    s.beam(57, 0.15, "cross_click", "yellow", "red", 1, 1.5)
    s.icon(57, 1, "choice_doors", 0, c, 260, note="refrain, line 2: two doors", light=shafts("yellow", 1))
    s.icon(57, 2.25, "choice_doors", 2, c, 290, note="refrain, line 2: one of them opens", light=shafts("red"))
    s.beam(57, 3.6, "lattice", "red", "yellow", 0, 2)
    s.icon(58, 0.75, "people", 2, c, 270, note="refrain, line 3: a crowd", light=shafts("yellow"))
    s.tree(58, 2.75, "in leaf", ("red", "yellow", "purple"), {11: 115}, "against the low sun, alone while the drums step back")
    s.beam(59, 0.15, "iris", "yellow", "red", 1, 1.5)
    s.icon(59, 1, "wind_flame", 2, c, 260, note="refrain, line 4: the flame", light=shafts("red", 1))
    s.icon(59, 2.75, "infinity", 3, c, 300, {11: 130, 8: 150}, note="refrain, line 4: an endless loop")
    s.beam(60, 0.1, "gate_rush", "red", "yellow", 0, 1.5)
    s.icon(60, 1, "runner", 1, c, 260, {9: 145}, note="refrain, line 5: a runner", x=-150)
    s.icon(60, 2, "runner", 0, ("red", "yellow"), 260, note="refrain, line 5: and back", light=shafts("yellow"), mirror=True)
    s.beam(60, 3.35, "fan_scan", "yellow", "red", 2, 2)
    s.icon(61, 0.75, "wave", 3, ("yellow", "red"), 310, note="refrain, line 6: along the water")
    s.icon(61, 2, "back_alley", 1, ("red", "yellow"), 310, {11: 60, 8: 145}, note="refrain, line 6: further down the alley")
    s.tree(62, 1.5, "the shade", ("yellow", "yellow", "red", "purple"), {11: 100}, "line 7: the shade gets longer; the same sleeper")
    s.icon(63, 1, "heart", 1, ("red", "yellow"), 280, {11: 130}, note="refrain, line 8: a heart", light=shafts("yellow"))
    s.beam(63, 2.4, "pinwheel", "red", "yellow", 1, 1.6)
    s.beam(63, 3.2, "star_strobe", "yellow", "white", 1, 1.6)


def _refrain_wind(s: Score) -> None:
    """Bars 64-71: the wind. The projector's own drawing of leaves for two bars, then the coins again, blown sideways: white and cyan."""
    s.lib(64, 0, BUILTINS[64], ("green", "white"), 8)
    _coins(s, 64, WIND, ("cyan", "white"), "in the wind", 2)
    _coins(s, 68, ("white", "green"), ("white", "cyan"), "in the wind", 3)


def _bridge(s: Score) -> None:
    """Bars 72-79: call and response. Every bar has a line picked up on beat 4 and two shouts back, on beats 2 and 3 (measured): each
    shout is a great cross of beams slammed shut, red then white; the line's picture sits in the gap."""
    pictures = {72: ("coin", 0, "coins"), 73: ("boxing_ring", 0, "a ring"), 75: ("runner", 0, "a runner"), 76: ("padlock", 0, "a lock"),
                77: ("crossroads", 0, "a crossroads"), 79: ("car_front", 1, "headlights")}
    crosses = ((m.X, m.CROSS), (m.CROSS, m.X), (m.HOURGLASS, m.CROSS), (m.X, m.STAR4), (m.STAR8, m.X), (m.X, m.STAR8), (m.HOURGLASS, m.STAR12), (m.STAR8, m.STAR12))
    for n in range(72, 80):
        for i, beat in enumerate((1, 2)):
            shape, color = crosses[n - 72][i], ("red", "white")[i]
            c = m.RED if i == 0 else m.WHITE
            slam = lambda z, r: m.spec(shape, color=c, size=z, rotate=r, zoom=215, hmove=(200, 0)[i], vmove=(0, 200)[i])
            s.specs(n, beat, f"the bridge: shout {i + 1}: a cross of beams, {color}, slammed twice", [slam(0, 64), slam(40, 58), m.OFF, slam(0, 48), slam(40, 42), m.OFF],
                    0.95, look="shout")
        if n in pictures:
            name, k, note = pictures[n]
            s.icon(n, 3.05, name, k, WIND, 250, {11: 130}, note=f"the bridge: the line picked up: {note}")
        else:
            s.tree(n, 3.65, "in the wind", ("white", "yellow", "cyan"), {11: 200}, "leaning, coins going past", 300, mirror=n == 78)


def _verse_3(s: Score) -> None:
    """Bars 80-95, the second voice, the loudest and the closest-packed. No drums and rain (80-87); the drums and lightning (88-91);
    the drums gone again and the branches bare (92-95)."""
    storm_tree = ("white", "yellow", "blue", "blue")
    _verse(s, VERSE_3, lambda n: (STORM, storm_tree, "blue", "white"), lambda color, k: rain("blue", k))
    s.icon(87, 0.6, "marcher", 1, STORM, 260, {11: 150}, note="verse 3, line 8: a marching drum", light=rain("blue"))
    s.rise(87, 2, lambda i: m.spec(m.SHARDS, color=(m.BLUE, m.WHITE)[i % 2], rotate=(64 - 9 * i) % 65, zoom=230), "thunder coming: beams, faster and faster")
    from .. import library
    s.dark(bar(88) - BLACKOUT, "dark before bar 88")
    s.specs(88, 0, "THE STORM BREAKS: the projector's own lightning, two bars", [], raw=library.get(BUILTINS[88]).steps()[0].scenes, look=BUILTINS[88])
    s.beam(90, 0, "sweep", "white", "blue", 2, 1.5)
    s.icon(90, 1.25, "grass_serpent", 1, ("green", "white"), 280, {11: 150}, note="verse 3, line 11: a snake in long grass", light=None)
    s.beam(90, 2.7, "star_strobe", "white", "blue", 0, 1.6)
    s.beam(90, 3.5, "scissor", "blue", "white", 1, 1.6, "flip")
    s.icon(91, 0.55, "peace_sign", 0, STORM, 260, {8: 160}, note="verse 3, line 12: a peace sign", light=rain("blue", 1))
    s.beam(91, 2, "lattice", "blue", "white", 2, 1.6)
    s.beam(91, 3, "weave", "white", "blue", 1, 1.6, "twist")
    s.icon(92, 1, "wristwatch", 1, STORM, 260, {8: 160}, note="verse 3, line 13: a wristwatch")
    s.icon(92, 2.5, "wristwatch", 3, ("blue", "white"), 290, {8: 190}, note="verse 3, line 13: its hands go round", light=rain("blue"), word=True)
    s.beam(93, 0, "liquid", "blue", "white", 0, 2)
    s.icon(93, 1, "high_top", 0, STORM, 260, note="verse 3, line 14: a trainer")
    s.icon(93, 2.5, "high_top", 1, ("blue", "white"), 290, {11: 130}, note="verse 3, line 14: it kicks", light=None, word=True)
    s.icon(94, 0.6, "road", 0, STORM, 280, {11: 80}, note="verse 3, line 15: a road")
    s.tree(94, 2.55, "bare", ("white", "yellow", "blue", "blue"), {11: 70}, "bare: two coins left, on the ground")
    s.icon(95, 0.75, "moon", 1, STORM, 260, {11: 90}, note="verse 3, line 16: a moon")
    s.rise(95, 2.1, lambda i: m.spec(m.STAR12, color=(m.BLUE, m.WHITE)[i % 2], rotate=(64 - 5 * i) % 65, zoom=230), "the cloud splits: beams, faster and faster")


def _rainbow(s: Score) -> None:
    """Bars 96-103: the refrain for the last time, and the only colour of its kind: every picture of it once more in the whole rainbow,
    the tree under a rainbow, the title in lights."""
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    six = lambda k, n=10: m.radial(n, SIX[k % 6:] + SIX[:k % 6], 335, 285, turn=9 * k)
    s.hit(96, m.PETALS, "arcs", m.OWN, "THE RAINBOW: the storm is over, a flower in every colour", rotate=235, zoom=200, flow=220)
    s.pic(96, 1.5, "the rainbow: thirty beams, every colour, spinning", m.radial(30, SIX, 335), {6: 236}, look="star")
    s.pic(96, 2.85, "the rainbow: refrain, line 1: a star in a ring of rays", R("sparkle", 0, 230) + six(0), {6: 200}, look="icon:sparkle")
    s.beam(97, 0.2, "burst", "white", "white", 0, 1.6)
    s.pic(97, 1.2, "the rainbow: refrain, line 2: two ways", R("path_fork", 3, 270) + six(1, 6), {11: 130}, look="icon:path_fork")
    fan = [p for i, x in enumerate(range(-330, 331, 60)) for p in m.segs([((0, -330), (x, 330))], SIX[i % 6])]
    s.pic(97, 2.6, "the rainbow: a fan of beams in the haze, swinging right round", fan, {8: 152}, look="haze:fan")      # the one drop in three with a haze sweep between its pictures
    s.pic(98, 0.5, "the rainbow: refrain, line 3: a crowd", R("people", 1, 290), {11: 130}, look="icon:people")
    s.tree(98, 2.5, "rainbow", ("white", *SIX), {11: 105}, "under a rainbow, alone while the drums step back", 330)
    s.beam(99, 0, "star_chase", "white", "white", 0, 1.6, "rainbow")
    s.lib(99, 1, "logo:knot_rainbow", None, move={8: 175})
    s.pic(99, 2.6, "the rainbow: refrain, line 4: an endless loop", R("infinity", 2, 260) + six(2, 10), {11: 200}, look="icon:infinity")
    s.beam(100, 0, "gate_rush", "white", "white", 0, 1.6, "rainbow")
    s.pic(100, 1, "the rainbow: refrain, line 5: a runner", R("runner", 0, 270, x=-150), {9: 145}, look="icon:runner")
    s.pic(100, 2, "the rainbow: refrain, line 5: and back", R("runner", 1, 270, mirror=True) + six(3), {11: 150}, look="icon:runner")
    s.beam(100, 3.4, "pinwheel", "white", "white", 0, 1.6, "rainbow")
    s.pic(101, 0.75, "the rainbow: refrain, line 6: along the water", P("wave", 2, ("cyan", "blue"), 320), {11: 165}, look="icon:wave")
    s.pic(101, 2.1, "the rainbow: refrain, line 6: fans crossing from every corner", m.corner_fans(4, SIX), {7: 190}, look="reel:lattice")
    s.beam(101, 3.5, "star_strobe", "white", "white", 1, 1.6, "rainbow")
    s.tree(102, 1.5, "rainbow, and the sleeper up", ("white", *SIX), {11: 130}, "line 7: under the whole rainbow, and the sleeper is up", 335)
    s.beam(103, 0, "burst", "white", "white", 1, 1.6)
    s.pic(103, 2.13, "the rainbow: the title in lights (Times Roman)", m.stacked(["MONEY", "TREES"], "Times Roman", "rainbow", 156, scale=0.96), {11: 120},
          text=TITLE.upper(), look="title")


def _night(s: Score) -> None:
    """Bars 104-115: the drums stop dead. Two voices on a tape, no music to speak of: night, and the tree is only wood. A telephone, a
    tape, a car on its way home, a domino. The credits. Then the tree has one new leaf; and under it, a seed."""
    s.dark(bar(104), "the drums stop dead: dark")
    s.icon(104, 1.2, "telephone", 1, NIGHT, 230, {11: 70}, note="night: a telephone rings")
    s.icon(104, 2.7, "telephone", 2, NIGHT, 240, {11: 110}, note="night: it rings")
    s.icon(105, 0.4, "flip_cassette", 1, NIGHT, 260, {8: 143, 11: 60}, note="night: a tape, turning")
    s.icon(105, 2.4, "flip_cassette", 3, ("white", "blue"), 270, {8: 146, 11: 60}, note="night: a tape, turning")
    s.beam(106, 0, "beam", "blue", "white", 0)
    s.icon(106, 2, "car_front", 2, ("blue", "yellow"), 270, {11: 80}, note="night: headlights, coming home")
    s.icon(107, 0.2, "domino_tile", 0, NIGHT, 250, {8: 146}, note="night: a domino")
    s.icon(107, 1.95, "domino_tile", 1, ("white", "blue"), 260, {8: 152}, note="night: it turns over")
    s.pic(108, 0, "credits: KENDRICK LAMAR", m.stacked(["KENDRICK", "LAMAR"], "Futural", "frost", 130), {11: 90}, text="KENDRICK LAMAR", look="credit")
    s.pic(109, 0, "credits: KENDRICK LAMAR, the colours moved along", m.stacked(["KENDRICK", "LAMAR"], "Futural", "frost", 130, shift=1), {11: 100},
          text="KENDRICK LAMAR", look="credit")
    s.pic(110, 0, "credits: JAY ROCK (Times Roman)", m.lettering("JAY ROCK", "Times Roman", "aqua", 190, budget=150), {11: 90}, text="JAY ROCK", look="credit")
    s.pic(111, 0, "credits: JAY ROCK, the colours moved along", m.lettering("JAY ROCK", "Times Roman", "aqua", 190, budget=150, shift=1), {11: 100},
          text="JAY ROCK", look="credit")
    s.tree(112, 0, "bare", ("blue", "white", "blue"), {11: 60}, "bare, at night")
    s.tree(112, 2.5, "night: one new leaf", ("blue", "green", "blue", "white"), {11: 80}, "ONE NEW LEAF, green, under the moon")
    s.pic(113, 2, "credits: MONEY TREES (Times Roman)", m.stacked(["MONEY", "TREES"], "Times Roman", "mint", 156, scale=0.96), {11: 85},
          text=TITLE.upper(), look="title")
    s.pic(115, 0.3, "THE TREE, seed: it starts again", tree("seed", ("white", "green", "blue"), 220), {11: 90}, look="icon:money_tree")
    s.pic(115, 1.9, "the seed, smaller", tree("seed", ("white", "green", "blue"), 110), {11: 90}, look="icon:money_tree")
    s.dark(bar(115, 3.4), "dark")


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures, which some of these are)
    s = Score(slots(lyrics)[0])
    for part in (_dawn, _verse_1, _refrain_shade, _refrain_noon, _verse_2, _refrain_sundown, _refrain_wind, _bridge, _verse_3, _rainbow, _night):
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show, checked and timed."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    print(slot_report())
