"""Cherries: red fruit on green stalks, and the A-Knot that ties them. Every look MOVES.

Like the safari pieces, nothing here is a still picture. A look is either
  * LOOKS: one drawn frame whose point is the projector's motion on it (a pair twirling on its stalk like a coin,
    a bough in the wind, slot-machine reels rolling, a burst that keeps exploding out of a point), so it can
    stay on the wall for a minute by itself: the all-night set fills with these; or
  * ARCS: a short authored run of frames (a cherry drops, bounces, cracks and comes back as a heart; a fuse
    burns down to a burst of red and green beams; a bud flowers and ripens; two stalks tie themselves into the
    A-Knot): the night drops these between its scenes as stings; or
  * SET_PIECES: longer scenes built from both, each with its own arc and its own dark beats.

Colour is the idea, so these keep their own colours: red fruit, green stalks and leaves, white for the glint on
the fruit, the blossom and the mark, yellow for sparks and the win. The mark comes from shows/brand.py (your own
logo if shows/settings.py has one, the stand-in knot otherwise) and is always the thing the stalks hang from.

All of it is registered in shows/library.py (`geo:cherry_*`, `haze:cherry_*`, `reel:cherry_*`, `beam:cherry_*`,
`scene:cherry_*`); the pictograms `icon:cherry` and `icon:cherry_heart` are in shows/icons.py.
"""

from __future__ import annotations

import math

from lightelf import art
from shows import brand
from shows.brand import Step, dark
from shows.nye_countdown import pts

Ink = list          # [(colour name, stroke)]: a drawing still in strokes, so it can be turned and moved

TAGS = {"cherry", "festive"}        # on every cherry look (festive: kept out of the tense run-in to midnight)

MOTIONS = {
    "still": None,
    "twirl": {8: 138},             # a slow coin turn: hung by its stalk, the pair twirls
    "carousel": {8: 185},          # the same turn, faster: things on a ring orbit what is in the middle
    "sway": {11: 75},              # the faintest wave: wind
    "wind": {11: 110},
    "fizz": {11: 60},
    "shake": {11: 190},            # a hard warp: about to go off
    "breathe": {5: 110},           # a size pulse
    "explode": {5: 30},            # grows out of a point, again and again
    "reels": {10: 205},            # rolls upwards and round: slot-machine reels
    "wheel": {6: 150},             # turns about the middle
    "swing": {8: 150},             # a fan of beams swinging in the haze
    "win": {7: 170, 8: 170},       # both flips: a zoom pulse
}


# --- strokes ----------------------------------------------------------------------------------------------------

def fruit(cx: float, cy: float, r: float, n: int = 12, squash: float = 1.0, stretch: float = 1.0) -> list:
    """A cherry's outline: one closed stroke from the dimple on top (where the stalk goes in) and round."""
    out = []
    for i in range(n + 1):
        a = math.radians(90 + 360 * i / n)
        k = 0.82 if i % n == 0 else 1.0
        out.append([cx + r * k * stretch * math.cos(a), cy + r * k * squash * math.sin(a)])
    return out


def glint(cx: float, cy: float, r: float) -> list:
    """The highlight: a short arc inside the fruit, upper left."""
    return art.circle(r * 0.6, cx=cx, cy=cy, segments=2, start_deg=118, sweep_deg=52)


def stalk(a, b, bend: float = 0.0, n: int = 4) -> list:
    """A stalk from a to b, bowed sideways by `bend` (to the left of the way it runs if positive)."""
    (ax, ay), (bx, by) = a, b
    length = math.hypot(bx - ax, by - ay) or 1.0
    mx, my = (ax + bx) / 2 - (by - ay) / length * bend, (ay + by) / 2 + (bx - ax) / length * bend
    return [[(1 - t) ** 2 * ax + 2 * t * (1 - t) * mx + t * t * bx, (1 - t) ** 2 * ay + 2 * t * (1 - t) * my + t * t * by]
            for t in (i / n for i in range(n + 1))]


def leaf(x: float, y: float, deg: float, length: float, width: float | None = None, n: int = 3) -> list:
    """A leaf from (x, y) pointing along `deg`: one closed almond."""
    width = length * 0.26 if width is None else width
    ca, sa = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    side = lambda sign: [[x + length * t * ca - sign * width * math.sin(math.pi * t) * sa,
                          y + length * t * sa + sign * width * math.sin(math.pi * t) * ca] for t in (i / n for i in range(n + 1))]
    return side(1) + side(-1)[::-1][1:]


def blossom(cx: float, cy: float, r: float, turn: float = 0.0) -> list:
    """A five-petalled flower: one closed stroke, each petal a round lobe."""
    out = []
    for i in range(5):
        a = 90 + turn + 72 * i
        for da, k in ((-36, 0.3), (-22, 0.86), (0, 1.0), (22, 0.86)):
            out.append([cx + r * k * math.cos(math.radians(a + da)), cy + r * k * math.sin(math.radians(a + da))])
    return out + out[:1]


def heart(cx: float, cy: float, half: float, n: int = 20) -> list:
    """The heart curve, `half` wide each side, from its bottom tip round and back; its notch is at (cx, cy + 0.3 half)."""
    s = half / 16
    out = []
    for i in range(n + 1):
        t = math.pi + 2 * math.pi * i / n
        out.append([cx + 16 * math.sin(t) ** 3 * s,
                    cy + (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * s])
    return out


# --- ink: coloured strokes that can still be turned and moved ---------------------------------------------------------

def turned(ink: Ink, deg: float, ox: float = 0.0, oy: float = 0.0) -> Ink:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(colour, [[ox + (x - ox) * c - (y - oy) * s, oy + (x - ox) * s + (y - oy) * c] for x, y in stroke]) for colour, stroke in ink]


def moved(ink: Ink, dx: float = 0.0, dy: float = 0.0) -> Ink:
    return [(colour, [[x + dx, y + dy] for x, y in stroke]) for colour, stroke in ink]


def frame(ink: Ink, *more: list, steps: int = 2, budget: int = art.DRAW_POINT_BUDGET) -> list:
    """Ink as one frame of points (strokes that follow each other in one colour go out together), followed by any
    ready-made point lists (the mark)."""
    runs: list[tuple[str, list]] = []
    for colour, stroke in ink:
        if runs and runs[-1][0] == colour:
            runs[-1][1].append(stroke)
        else:
            runs.append((colour, [stroke]))
    return art.combine(*[pts(strokes, colour, steps=steps) for colour, strokes in runs], *more, budget=budget)


def cherry(cx: float, cy: float, r: float, top, bend: float = 0.0, shine: bool = True, colour: str = "red", n: int = 12) -> Ink:
    """One cherry at (cx, cy) on a stalk that comes down from `top`."""
    ink = [("green", stalk(top, (cx, cy + 0.82 * r), bend)), (colour, fruit(cx, cy, r, n))]
    return ink + ([("white", glint(cx, cy, r))] if shine else [])


def pair(joint, r: float = 85, reach: float = 1.0, left=(-105, -360), right=(95, -425), shine: bool = True,
         colour: str = "red", with_leaf: bool = True, n: int = 12) -> Ink:
    """The classic pair: two cherries whose stalks meet at `joint`, and a leaf there. left / right: where each
    fruit hangs from the joint; reach: how much of that length the stalks have grown."""
    jx, jy = joint
    ink: Ink = []
    for (dx, dy), bend in ((left, -0.11), (right, 0.11)):
        ink += cherry(jx + dx * reach, jy + dy * reach, r, joint, bend * math.hypot(dx, dy) * reach, shine, colour, n)
    return ink + ([("green", leaf(jx, jy, 22, 150))] if with_leaf else [])


# --- the looks: one frame each, and the projector moves it --------------------------------------------------------------

def twirl():
    """The pair, hung by the point where its stalks meet: on a slow coin turn it twirls like fruit on a string."""
    return frame(pair((0, 262)))


def blossom_branch():
    """A branch in flower with the first fruit on it, and petals coming down; the wind goes through it."""
    branch = [[-318, 118], [-170, 176], [0, 196], [160, 236], [316, 300]]
    ink: Ink = [("green", branch), ("green", [[-170, 176], [-236, 92]]), ("green", [[160, 236], [214, 150]]),
                ("white", blossom(-236, 30, 64, 10)), ("white", blossom(214, 84, 68, -14)), ("white", blossom(-40, 258, 54, 30)),
                ("purple", art.circle(13, cx=-236, cy=30, segments=4)), ("purple", art.circle(14, cx=214, cy=84, segments=4))]
    ink += pair((0, 196), 56, left=(-62, -292), right=(58, -356), with_leaf=False, n=10)
    ink += [("white", leaf(x, y, deg, 34, 12, 2)) for x, y, deg in ((-262, -150, 40), (176, -118, 120), (-150, -272, -20))]
    return frame(ink)


def bough():
    """A bough across the top with fruit hanging from it at three lengths: wind in the orchard."""
    ink: Ink = [("green", [[-318, 262], [-150, 296], [40, 284], [200, 300], [318, 282]]),
                ("green", leaf(-90, 292, -32, 96)), ("green", leaf(110, 290, -150, 90))]
    ink += pair((-205, 286), 50, left=(-52, -270), right=(50, -350), with_leaf=False, n=10)
    ink += cherry(18, -196, 54, (18, 285), 26, n=10)
    ink += pair((214, 298), 50, left=(-50, -330), right=(56, -250), with_leaf=False, n=10)
    return frame(ink)


def stalks():
    """For haze: two green stalks as sheets of light from one point overhead, a red cone hanging on each."""
    top = (0, 312)
    parts = [pts([[list(top), [-196, -84]]], "green", steps=6), pts([art.circle(92, cx=-196, cy=-176, segments=10)], "red"),
             pts([[list(top), [176, -150]]], "green", steps=6), pts([art.circle(92, cx=176, cy=-242, segments=10)], "red"),
             pts([[list(top), [150, 276]]], "green", steps=4)]
    return art.combine(*parts)


def _mark(size: int, y: int, budget: int):
    """The mark, and the lowest point of its line: where stalks tied to it hang from."""
    mark = brand.knot("white", size=size, y=y, budget=budget)
    floor = min(p[1] for p in mark if p[2])
    low = min((p for p in mark if p[2] and p[1] <= floor + 12), key=lambda p: abs(p[0]))
    return mark, (low[0], low[1])


def _hung(low, loose: bool = False) -> Ink:
    """Two cherries on stalks that meet at `low`; loose: the ends of the stalks stand up past it, not yet tied."""
    ink: Ink = []
    for (cx, cy), bend in (((-118, -150), -34), ((114, -196), 34)):
        ink += cherry(cx, cy, 88, low, bend)
    if loose:
        ink += [("green", stalk(low, (low[0] + 70, low[1] + 150), 26, 3)), ("green", stalk(low, (low[0] - 62, low[1] + 172), -22, 3))]
    return ink


def tied():
    """The pair hanging from the A-Knot: the mark is the knot their stalks are tied in. It breathes."""
    mark, low = _mark(250, 180, 70)
    return frame(_hung(low), mark)


def orbit():
    """Three cherries on a ring round the A-Knot, stalks trailing: on the coin turn they orbit it."""
    ink: Ink = []
    for deg in (90, 210, 330):
        one = cherry(0, 0, 54, (-20, 150), -16, shine=False, n=10)
        ink += moved(turned(one, deg), 250 * math.cos(math.radians(deg)), 250 * math.sin(math.radians(deg)))
    return frame(ink, brand.knot("white", size=250, budget=84))


def _reel_fruit(x: float, y: float, r: float = 62) -> Ink:
    return [("red", fruit(x, y - 26, r, 10)), ("green", stalk((x, y - 26 + 0.82 * r), (x + 40, y + 118), -16, 3)),
            ("green", [[x + 40, y + 118], [x + 88, y + 96]])]


def reels():
    """Slot-machine reels: two rows of three cherries between the reel edges, rolling upwards and round."""
    ink: Ink = [("yellow", [[x, -322], [x, 322]]) for x in (-104, 104)]
    for y in (166, -166):
        for x in (-208, 0, 208):
            ink += _reel_fruit(x, y)
    return frame(ink)


def burst(rays: int = 14, outer=(312, 214)):
    """The cherry bomb going off: red and green beams out of a red core. Sent on the grow loop it keeps exploding
    out of a point; in haze it is a fan of beams."""
    ink: Ink = [("red", art.circle(46, segments=8))]
    for i, ray in enumerate(art.rays(rays, 78, 1.0)):
        a = math.atan2(ray[1][1], ray[1][0])
        length = outer[i % len(outer)]
        ink.append((("red", "green")[i % 2], [[78 * math.cos(a), 78 * math.sin(a)], [length * math.cos(a), length * math.sin(a)]]))
    return frame(ink, steps=3)


def wheel():
    """Six cherries on a wheel, their stalks curving in to one hub: a pinwheel that turns."""
    ink: Ink = []
    for i in range(6):
        deg = 60 * i
        one = [("red", fruit(0, 236, 52, 10)), ("green", stalk((0, 236 - 52), (0, 0), 62, 4))]
        ink += turned(one, deg)
    return frame(ink)


LOOKS = {  # name -> (factory, library kind, energy, motion, tags, note)
    "twirl": (twirl, "geo", 1, "twirl", {"calm"}, "a cherry pair hung by its stalks, twirling slowly like fruit on a string"),
    "blossom": (blossom_branch, "geo", 1, "sway", {"calm"}, "a branch in flower with the first cherries on it, petals coming down, a breeze through it"),
    "bough": (bough, "geo", 2, "wind", {"calm"}, "a bough of cherries hanging at three lengths, wind in the orchard"),
    "stalks": (stalks, "haze", 2, "swing", {"calm", "haze", "beam"}, "two green stalks as sheets of light, a red cone hanging on each, swinging"),
    "tied": (tied, "geo", 2, "breathe", {"brand", "knot", "calm"}, "a cherry pair hanging from the A-Knot, the knot their stalks are tied in; it breathes"),
    "orbit": (orbit, "geo", 3, "carousel", {"brand", "knot", "geometry"}, "three cherries orbiting the A-Knot, stalks trailing"),
    "wheel": (wheel, "geo", 4, "wheel", {"geometry"}, "six cherries on a pinwheel of stalks, turning"),
    "reels": (reels, "geo", 4, "reels", {"geometry"}, "slot-machine reels of cherries rolling upwards and round"),
    "burst": (burst, "haze", 5, "explode", {"peak", "haze", "beam"}, "the cherry bomb going off: red and green beams exploding out of a point, again and again"),
}


def look(name: str, hold: float = 12.0, label: str | None = None, motion: str | None = None) -> Step:
    factory, _, _, own, _, note = LOOKS[name]
    return Step(label or note, factory(), MOTIONS[motion or own], hold)


def _s(label: str, points, motion: str = "still", hold: float = 2.0) -> Step:
    return Step(label, points, MOTIONS[motion], hold)


# --- the arcs: short authored runs of frames ----------------------------------------------------------------------------

TWIG = [("green", [[-70, 316], [70, 316]])]


def drop():
    """A cherry hangs, lets go, hits the floor, bounces up cracked, and comes back as a heart on a stalk."""
    hang = TWIG + cherry(0, 30, 92, (0, 316), 20) + [("green", leaf(0, 316, -28, 110))]
    fall = TWIG + [("green", stalk((0, 316), (14, 232), 8, 2)), ("red", fruit(0, -96, 92, 12, squash=1.12, stretch=0.94)),
                   ("white", [[-48, 44], [-48, 150]]), ("white", [[48, 20], [48, 118]])]
    splat = [("red", fruit(0, -244, 138, 12, squash=0.42)), ("yellow", [[-170, -296], [-246, -262]]),
             ("yellow", [[170, -296], [246, -262]]), ("yellow", [[-196, -236], [-286, -226]]), ("yellow", [[196, -236], [286, -226]])]
    crack = [("red", fruit(0, 10, 124)), ("white", [[0, 112], [-26, 58], [24, 8], [-18, -52], [0, -112]])]
    whole = [("red", heart(0, -40, 190)), ("green", stalk((0, 17), (64, 300), -36)), ("green", leaf(64, 300, -18, 120)),
             ("white", glint(-92, 20, 86))]
    return [_s("a cherry hangs on its stalk", frame(hang), "sway", 3.0), _s("it lets go", frame(fall), hold=1.4),
            _s("it hits the floor", frame(splat), hold=1.3), _s("it bounces up, cracked", frame(crack), hold=1.7),
            _s("and comes back a heart", frame(whole), "breathe", 8.6)]


FUSE = [[0, 22], [34, 84], [-12, 142], [50, 200], [18, 262]]


def _bomb(burnt: int, r: float = 150) -> Ink:
    """The cherry bomb with `burnt` segments of its fuse gone, and the spark where the fuse now ends."""
    fuse = FUSE[:len(FUSE) - burnt]
    x, y = fuse[-1]
    spark = [("yellow", [[x + 44 * math.cos(math.radians(a)), y + 44 * math.sin(math.radians(a))],
                         [x - 44 * math.cos(math.radians(a)), y - 44 * math.sin(math.radians(a))]]) for a in (20, 80, 140)]
    return [("red", fruit(0, -128, r, 14)), ("white", glint(0, -128, r)), ("green", fuse)] + spark


def bomb():
    """The cherry bomb: its stalk is a fuse that fizzes down, a dark beat, then red and green beams."""
    return [_s("a cherry with a fuse for a stalk, fizzing", frame(_bomb(0)), "fizz", 3.2),
            _s("the fuse burns down", frame(_bomb(2)), "fizz", 2.4),
            _s("almost there: it shakes", frame(_bomb(3, 164)), "shake", 2.0), dark(0.8),
            _s("it goes off: red and green beams", burst(16, (318, 236, 290, 200)), "explode", 7.6)]


def _row(win: bool) -> list:
    ink: Ink = [("yellow", [[x, -150], [x, 190]]) for x in (-108, 108)]
    for x in (-216, 0, 216):
        ink += [("red", fruit(x, -36, 70, 10)), ("green", stalk((x, 21), (x + 42, 150), -18, 3)), ("green", [[x + 42, 150], [x + 92, 128]])]
    if win:
        ink += [("yellow", [[-320, y], [320, y]]) for y in (222, -182)]
        ink += [("white", ray) for y, sign in ((246, 1), (-206, -1)) for ray in
                ([[x, y], [x * 1.16, y + sign * 70]] for x in (-240, -120, 0, 120, 240))]
    return frame(ink)


def jackpot():
    """The slot machine: the reels roll, stop on cherry cherry cherry, and it pays out."""
    return [look("reels", 3.4, "the reels roll"), _s("they stop: cherry, cherry, cherry", _row(False), hold=1.2),
            _s("jackpot", _row(True), "win", 3.4)]


def _twig() -> Ink:
    return [("green", [[-318, 262], [-140, 296], [0, 280], [170, 300], [318, 286]]), ("green", leaf(0, 280, 14, 124))]


def grow():
    """A bud on a twig flowers, sets green fruit, and the fruit swells, yellows and ripens on lengthening stalks."""
    joint = (0, 280)
    grown = lambda r, reach, colour, shine=False: pair(joint, r, reach, shine=shine, colour=colour, with_leaf=False)
    return [_s("a bud on the twig", frame(_twig() + [("white", leaf(0, 280, -90, 62, 20))]), "fizz", 2.4),
            _s("it flowers", frame(_twig() + [("white", blossom(0, 198, 84)), ("purple", art.circle(18, cx=0, cy=198, segments=5))]), "fizz", 2.6),
            _s("the fruit sets, green", frame(_twig() + grown(26, 0.36, "green")), hold=2.3),
            _s("it swells and yellows", frame(_twig() + grown(50, 0.68, "yellow")), hold=2.3),
            _s("ripe: red cherries on long stalks", frame(_twig() + grown(82, 1.0, "red", True)), "sway", 6.4)]


def _part(points: list, fraction: float) -> list:
    """The first part of a ready-made line (the mark), never ending on a blanked move."""
    cut = max(4, int(len(points) * fraction))
    while cut < len(points) and points[cut][2] == 0:
        cut += 1
    return points[:cut]


def tie():
    """Two cherries with loose stalks; the stalks tie themselves, stroke by stroke, into the A-Knot; it turns."""
    mark, low = _mark(250, 180, 70)
    return [_s("a pair, their stalks loose", frame(_hung(low, loose=True)), hold=2.6),
            _s("the stalks start to tie", frame(_hung(low), _part(mark, 0.34)), hold=1.5),
            _s("two thirds of the knot", frame(_hung(low), _part(mark, 0.67)), hold=1.5),
            _s("tied: the A-Knot", frame(_hung(low), mark), hold=2.4),
            _s("the cherries turn on their knot", frame(_hung(low), mark), "twirl", 8.0)]


ARCS = {  # name -> (factory, library kind, energy, tags, note). The night plays these whole, as stings.
    "grow": (grow, "reel", 2, {"calm"}, "a bud flowers, sets green fruit and ripens into a red pair on long stalks"),
    "drop": (drop, "reel", 3, {"love"}, "a cherry drops, hits the floor, bounces up cracked and comes back as a heart"),
    "tie": (tie, "reel", 3, {"brand", "knot"}, "a pair whose loose stalks tie themselves, stroke by stroke, into the A-Knot"),
    "jackpot": (jackpot, "beam", 4, {"geometry"}, "the slot machine: reels roll, stop on cherry cherry cherry, and it pays out"),
    "bomb": (bomb, "reel", 5, {"peak", "haze", "beam"}, "the cherry bomb: its stalk a fuse fizzing down, a dark beat, a burst of red and green beams"),
}


# --- scenes: longer pieces with their own arc ---------------------------------------------------------------------------

def orchard():
    """From a bud to a bough: it flowers and ripens, the branch is in blossom, then the whole orchard sways."""
    return [dark(2), *grow(), look("blossom", 12), dark(1.2), look("bough", 14), look("twirl", 10)]


def cherry_knot():
    """The pair twirls alone, ties itself into the A-Knot, and the mark takes the fruit into orbit."""
    return [dark(2), look("twirl", 8), *tie(), dark(1.2), look("orbit", 12), look("tied", 9)]


def cherry_bomb():
    """Jackpot, then the bomb: reels, the win, a dark beat, the fuse, the burst, and the wheel spinning it out."""
    return [*jackpot(), dark(1.5), *bomb(), look("wheel", 10)]


SET_PIECES = {  # name -> (factory, energy 1-5, tags)
    "cherry_orchard": (orchard, 2, {"calm"}),
    "cherry_knot": (cherry_knot, 3, {"brand", "knot"}),
    "cherry_bomb": (cherry_bomb, 5, {"peak", "haze"}),
}


def all_looks() -> list[tuple[str, list, dict | None]]:
    """Every drawn frame, for previews and validation."""
    out = [(f"{name}: {step.label}", step.points, step.motion) for name in LOOKS for step in [look(name)]]
    for name, (factory, *_rest) in ARCS.items():
        out += [(f"{name}: {step.label}", step.points, step.motion) for step in factory() if step.points is not None]
    return out
