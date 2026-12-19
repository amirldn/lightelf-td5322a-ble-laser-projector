"""Laser pictograms: emoji drawn the way a galvo wants them, as a few single strokes.

A show that is all words reads as slow. These are the pictures to put next to (or instead of) the words: each is
small (about 10-50 points, so it is on the wall in a few tenths of a second), has two or more STEPS (the same
picture a moment later: the heart bigger, the flag's cloth the other way, the runner's other stride) and a firmware
MOTION that suits it. Animate one the way this hardware allows: send step 0 on a beat with its motion, step 1 a
half bar later (two commands can never be closer than a third of a second plus their own length), and let the
projector move it in between. Never stream steps.

    from shows import icons
    points = icons.icon("heart", 1, colors=("red", "white"), size=220, x=-80)     # step 1, 220 units half-height
    cnf = icons.ICONS["heart"].motion                                              # {5: 110}: it beats

Every icon is drawn in a box of -100..100 (y up) as [(role, stroke)], role 0 the main colour and 1 the accent;
`icon` scales, turns, moves and colours it. `double_vision` prints any frame (a word, an icon) twice in two colours,
a little apart. `python -m shows.icons out.png` writes a contact sheet of every step of every icon: look at it
after changing one, at the size it will be shown (a laser line is thick; small detail closes up).

Nothing here knows about any song. No words: `tally` and `fingers` count, the rest are things.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from lightelf import art

from . import illustrate as il

Stroke = list  # [[x, y], ...]
Part = tuple   # (role, stroke)


def _arc(cx: float, cy: float, rx: float, ry: float, a0: float, a1: float, n: int) -> Stroke:
    """An elliptical arc from a0 to a1 degrees (anticlockwise if a1 > a0) in n segments."""
    return [[cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))]
            for i in range(n + 1)]


def _move(stroke: Stroke, dx: float = 0, dy: float = 0, scale: float = 1.0, turn: float = 0, sx: float = 1.0) -> Stroke:
    """A stroke scaled (sx: sideways only, -1 mirrors), turned by `turn` degrees about the origin, then moved."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [[(x * sx * scale) * c - (y * scale) * s + dx, (x * sx * scale) * s + (y * scale) * c + dy] for x, y in stroke]


def _all(parts: list[Part], **how) -> list[Part]:
    return [(role, _move(stroke, **how)) for role, stroke in parts]


# --- the pictures: each takes its step k and returns [(role, stroke)] ----------------------------------------------

def _heart_outline(n: int = 16) -> Stroke:
    """The heart curve from its bottom tip round and back (n segments)."""
    out = []
    for i in range(n + 1):
        t = math.pi + 2 * math.pi * i / n
        out.append([16 * math.sin(t) ** 3 * 5.6, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * 5.6 + 12])
    return out


CRACK = [[0, 40], [-16, 12], [14, -12], [-10, -40], [0, -83]]      # down the middle of the heart, top notch to tip


def heart(k: int = 0) -> list[Part]:
    """0 a heart; 1 the same, bigger (the beat); 2 cracked down the middle; 3 broken: the halves fallen apart."""
    whole = _heart_outline()
    if k % 4 == 0:
        return [(0, _move(whole, scale=0.8))]
    if k % 4 == 1:
        return [(0, whole)]
    if k % 4 == 2:
        return [(0, whole), (1, CRACK)]
    half = len(whole) // 2                                        # the tip, up the left side to the notch: then the crack back
    left = whole[:half + 1] + CRACK[1:]
    right = [[-x, y] for x, y in left]
    return [(0, _move(left, dx=-26, dy=-6, turn=12)), (0, _move([[-x, y] for x, y in _move(left, turn=12)], dx=26, dy=-6))] if right else []


def skull(k: int = 0) -> list[Part]:
    """A skull, face on: 0 jaw shut, 1 jaw dropped (it laughs when the two alternate)."""
    drop = -14 if k % 2 else 0
    dome = [[-40, -38], [-72, -30]] + _arc(0, 22, 84, 78, 205, -25, 9) + [[72, -30], [40, -38]]
    jaw = [[-40, -38], [-34, -92 + drop], [34, -92 + drop], [40, -38]]
    eye = lambda x: _arc(x, 12, 22, 24, 90, 450, 5)
    nose = [[0, -8], [-11, -30], [11, -30], [0, -8]]
    teeth = [[[x, -62 + drop], [x, -92 + drop]] for x in (-14, 14)]
    return [(0, dome), (0, jaw), (1, eye(-34)), (1, eye(34)), (1, nose), (0, [[-36, -62 + drop], [36, -62 + drop]]),
            *[(0, t) for t in teeth]]


def _almond(w: float, h: float, n: int = 5) -> Stroke:
    """An eye's outline: the upper lid from the left corner to the right, the lower lid back."""
    top = [[-w + 2 * w * i / n, h * math.sin(math.pi * i / n)] for i in range(n + 1)]
    return top + [[x, -0.8 * y] for x, y in reversed(top[:-1])]


def eye(k: int = 0) -> list[Part]:
    """One eye: 0 looking at you, 1 looking left, 2 looking right, 3 half shut."""
    k %= 4
    look = (0, -26, 26, 0)[k]
    lid = 30 if k == 3 else 56
    return [(0, _almond(98, lid)), (1, _arc(look, 2 if k < 3 else -4, 27, 27 if k < 3 else 20, 90, 450, 7))]


def eyes(k: int = 0) -> list[Part]:
    """A pair of eyes: 0 wide, 1 looking left, 2 looking right, 3 narrowed."""
    k %= 4
    look, lid = (0, -12, 12, 0)[k], (34, 34, 34, 18)[k]
    out = []
    for x in (-52, 52):
        out += [(0, _move(_almond(44, lid), dx=x)), (1, _arc(x + look, 2, 14, min(14, lid * 0.6), 90, 450, 5))]
    return out


def _coil(turns: float, r0: float, r1: float, n: int, phase: float = 0) -> Stroke:
    return [[(r0 + (r1 - r0) * i / n) * math.cos(math.radians(phase) + 2 * math.pi * turns * i / n),
             (r0 + (r1 - r0) * i / n) * math.sin(math.radians(phase) + 2 * math.pi * turns * i / n)] for i in range(n + 1)]


def spiral(k: int = 0) -> list[Part]:
    """A spiral, a quarter turn further on each step (spin it with rotate as well)."""
    return [(0, _coil(2.6, 6, 98, 26, 90 * k))]


def dizzy(k: int = 0) -> list[Part]:
    """A dizzy face: coils for eyes and a wobbling mouth; each step tips the head and turns the coils."""
    tip = (0, 14, 0, -14)[k % 4]
    face = [(0, _arc(0, 0, 94, 94, 90, 450, 12)),
            (1, _move(_coil(1.4, 3, 24, 7, 120 * k), dx=-36, dy=22)), (1, _move(_coil(1.4, 3, 24, 7, 180 + 120 * k), dx=36, dy=22)),
            (0, [[-36, -42], [-18, -30], [0, -44], [18, -30], [36, -42]])]
    return _all(face, turn=tip)


FINGERS = ((-40, -22, 66), (-20, -2, 88), (0, 18, 80), (20, 38, 60))       # (left edge, right edge, tip) of each finger


def _hand(up: int = 4, level: float | None = None) -> Stroke:
    """An open right hand, palm out, as one stroke from the wrist: thumb, then the fingers; only the first `up`
    fingers are raised (the rest are folded: stubs). level: one height for every raised finger (a count)."""
    out = [[-22, -96], [-40, -34], [-86, 0], [-76, 16], [-40, -4]]
    for i, (left, right, tip) in enumerate(FINGERS):
        top = (level or tip) if i < up else 26
        out += [[left, top], [right, top], [right, 14 if i < 3 else -34]]
    return out + [[22, -96]]


def hand(k: int = 0) -> list[Part]:
    """An open hand: 0 still, then 1 and 2 thrown to either side with shake marks beside it (it trembles when
    they alternate)."""
    if k % 3 == 0:
        return [(0, _hand())]
    tilt = 13 if k % 3 == 1 else -13
    marks = [(1, _arc(0, -10, 112, 100, a - 12, a + 12, 2)) for a in (25, 155)]
    return [(0, _move(_hand(), turn=tilt)), *marks]


def hands(k: int = 0) -> list[Part]:
    """Two hands held up, trembling: each step tips them the other way."""
    tilt = (10, -10)[k % 2]
    one = _move(_hand(), scale=0.62)
    return [(0, _move(one, dx=-56, turn=tilt)), (0, _move(one, dx=56, turn=-tilt, sx=-1)),
            (1, _arc(0, 0, 4, 30, 90, 270, 2)) if k % 2 else (1, _arc(0, 0, 4, 30, -90, 90, 2))]


def fingers(k: int = 0) -> list[Part]:
    """A hand counting: step k holds up k + 1 fingers; on the fourth the hand is open."""
    n = k % 4 + 1
    return [(0, _hand(n, None if n == 4 else 84))]


def tally(k: int = 0) -> list[Part]:
    """A tally: k + 1 strokes, the fifth struck through the four."""
    n = k % 5 + 1
    marks = [(0, [[-60 + 40 * i, -70], [-60 + 40 * i, 70]]) for i in range(min(n, 4))]
    return marks + ([(1, [[-90, -50], [90, 50]])] if n == 5 else [])


def flag(k: int = 0) -> list[Part]:
    """A chequered flag on its pole; the cloth ripples the other way on each step (wave it with warp too)."""
    sign = -1 if k % 2 else 1
    xs, wave = (-78, -22, 34, 90), (0, 13 * sign, -9 * sign, 8 * sign)
    row = lambda y: [[x, y + w] for x, w in zip(xs, wave)]
    top, mid, bottom = row(92), row(46), row(0)
    cloth = top + bottom[::-1] + [top[0]]
    posts = [[top[i], bottom[i]] for i in (1, 2)]
    hatch = [[top[0], mid[1]], [mid[1], bottom[2]], [top[2], mid[3]]]                # the dark squares, as one stroke across each
    return [(0, [[-78, -100], [-78, 96]]), (0, cloth), (0, mid), *[(0, p) for p in posts], *[(1, h) for h in hatch]]


def ecg(k: int = 0) -> list[Part]:
    """A heartbeat on a monitor, left to right (draw it with steps=4 or more and it traces itself across as it
    arrives): 0 one beat, 1 two beats closer together, 2 the flat line."""
    beat = lambda x, s: [[x - 34 * s, 0], [x - 24 * s, 16], [x - 14 * s, 0], [x - 8 * s, -26], [x, 92], [x + 10 * s, -48], [x + 18 * s, 0]]
    if k % 3 == 0:
        return [(0, [[-100, 0]] + beat(0, 1.0) + [[52, 0], [64, 20], [76, 0], [100, 0]])]
    if k % 3 == 1:
        return [(0, [[-100, 0]] + beat(-40, 0.8) + beat(40, 0.8) + [[100, 0]])]
    return [(0, [[-100, 0], [-20, 0], [-12, 10], [-4, 0], [100, 0]])]


def runner(k: int = 0) -> list[Part]:
    """A figure running to the right: two strides, which alternate."""
    head = _arc(22, 76, 17, 17, 90, 450, 6)
    if k % 2 == 0:
        arms = [[-42, 14], [-22, 38], [8, 50], [34, 28], [56, 46]]
        legs = [[-74, -34], [-34, -40], [-8, 0], [28, -30], [14, -84], [34, -90]]
    else:
        arms = [[42, 14], [28, 34], [8, 50], [-18, 32], [-34, 52]]
        legs = [[-52, -74], [-22, -44], [-8, 0], [10, -44], [-2, -90], [18, -92]]
    return [(1, head), (0, [[12, 58], [-8, 0]]), (0, arms), (0, legs)]


def stopwatch(k: int = 0) -> list[Part]:
    """A stopwatch; its hand is a quarter of the way further round on each step."""
    a = math.radians(90 - 90 * (k % 4))
    return [(0, _arc(0, -12, 76, 76, 90, 450, 12)), (0, [[-10, 64], [-10, 84], [10, 84], [10, 64]]), (0, [[52, 44], [66, 58]]),
            (1, [[0, -12], [56 * math.cos(a), -12 + 56 * math.sin(a)]])]


def room(k: int = 0) -> list[Part]:
    """A room seen from inside (the far wall and the four edges running to it), closing in: each step is smaller,
    its far wall nearer. Step 3 is nearly shut."""
    half = (98, 76, 54, 34)[k % 4]
    back = half * (0.42, 0.5, 0.6, 0.7)[k % 4]
    box = lambda h: [[-h, -h], [h, -h], [h, h], [-h, h], [-h, -h]]
    return [(0, box(half)), (1, box(back)), *[(0, [[sx * half, sy * half], [sx * back, sy * back]]) for sx in (-1, 1) for sy in (-1, 1)]]


def _figure(arms: int = 0, head: bool = True) -> list[Part]:
    """A standing figure. arms: 0 down, 1 one raised (a wave), 2 both up."""
    left = [-34, -6] if arms < 2 else [-38, 74]
    right = [34, -6] if arms == 0 else [40, 76]
    out = [(0, [[-26, -96], [0, -22], [26, -96]]), (0, [[0, -22], [0, 44]]), (0, [left, [0, 36], right])]
    return out + ([(1, _arc(0, 68, 22, 22, 90, 450, 6))] if head else [])


def _hook(n: int = 5) -> Stroke:
    """The hook of a question mark, about the origin: 44 wide, from its upper left round to its stem."""
    return _arc(0, 0, 22, 22, 170, -50, n) + [[0, -30], [0, -44]]


def person(k: int = 0) -> list[Part]:
    """A standing figure: 0 arms down, 1 waving, 2 both arms up."""
    return _figure(k % 3)


def people(k: int = 0) -> list[Part]:
    """Three friends side by side; they take turns to wave."""
    out = []
    for i, x in enumerate((-66, 0, 66)):
        out += _all(_figure(1 if i == k % 3 else 0), scale=0.62, dx=x, dy=-8 if i != 1 else 6)
    return out


def stranger(k: int = 0) -> list[Part]:
    """A figure with a question mark for a head: 0 one, 1 one nearer (bigger), 2 one with two more behind."""
    one = _figure(0, head=False) + [(1, _move(_hook(), dy=72)), ]
    if k % 3 == 0:
        return _all(one, scale=0.86, dy=-10)
    if k % 3 == 1:
        return one
    return _all(one, scale=0.56, dx=-70, dy=-20) + _all(one, scale=0.8, dy=-6) + _all(one, scale=0.56, dx=70, dy=-20)


def question(k: int = 0) -> list[Part]:
    """A question mark: each step tips it over a little more, one way then the other."""
    tip = (0, -16, 0, 16)[k % 4]
    hook = _move(_hook(6), scale=2.1, dy=42)
    dot = _arc(0, -84, 9, 9, 90, 450, 4)
    return _all([(0, hook), (1, dot)], turn=tip)


def exclaim(k: int = 0) -> list[Part]:
    """An exclamation mark; step 1 is bigger."""
    s = 1.0 if k % 2 else 0.8
    return _all([(0, [[-14, 96], [14, 96], [0, -36], [-14, 96]]), (1, _arc(0, -80, 11, 11, 90, 450, 4))], scale=s)


def pin(k: int = 0) -> list[Part]:
    """A map pin (you are here): 0 standing on its spot, 1 lifted off it with the spot left below."""
    lift = 26 if k % 2 else 0
    body = [[0, -92]] + _arc(0, 30, 58, 58, 215, -35, 8) + [[0, -92]]
    spot = _arc(0, -92, 34, 9, 0, 360, 6)
    return [(0, _move(body, dy=lift, scale=1 - lift / 300)), (1, _move(_arc(0, 30, 20, 20, 90, 450, 6), dy=lift)), (1, spot)]


def compass(k: int = 0) -> list[Part]:
    """A compass whose needle is 50 degrees further round on each step (lost: it never settles)."""
    a = 50 * k
    north = _move([[-15, 0], [0, 70], [15, 0]], turn=a)
    south = _move([[15, 0], [0, -70], [-15, 0]], turn=a)
    ticks = [[[0, 78], [0, 94]], [[78, 0], [94, 0]], [[0, -78], [0, -94]], [[-78, 0], [-94, 0]]]
    return [(0, _arc(0, 0, 94, 94, 90, 450, 12)), (1, north), (0, south), *[(0, t) for t in ticks]]


def lungs(k: int = 0) -> list[Part]:
    """A pair of lungs: 0 breathed out, 1 breathed in (bigger)."""
    s = 1.16 if k % 2 else 1.0
    lobe = [[-12, 36], [-46, 50], [-80, 8], [-86, -58], [-48, -82], [-14, -52], [-12, 36]]
    lobe = [[x * s, (y + 20) * s - 20] for x, y in lobe]
    return [(1, [[-12 * s, 36 * s], [0, 52], [12 * s, 36 * s]]), (1, [[0, 52], [0, 98]]), (0, lobe), (0, [[-x, y] for x, y in lobe])]


def wave(k: int = 0) -> list[Part]:
    """Two lines of swell, one under the other; each step moves them on a quarter of a wave."""
    line = lambda y, amp, phase: [[-100 + 200 * i / 16, y + amp * math.sin(2 * math.pi * (2 * i / 16) + phase)] for i in range(17)]
    return [(0, line(30, 34, math.pi / 2 * k)), (1, line(-40, 26, math.pi / 2 * k + math.pi / 2))]


def bolt(k: int = 0) -> list[Part]:
    """A lightning bolt: 0 one way, 1 mirrored (it flickers when they alternate)."""
    shape = [[26, 100], [-44, 4], [-4, 4], [-30, -100], [50, 26], [8, 26], [26, 100]]
    return [(0, shape if k % 2 == 0 else [[-x, y] for x, y in shape])]


def rocket(k: int = 0) -> list[Part]:
    """A rocket, nose up, tilted: its flame is longer on every other step."""
    f = 22 if k % 2 else 0
    body = [[0, 100], [26, 56], [26, -36], [-26, -36], [-26, 56], [0, 100]]
    fins = [[[26, -4], [54, -56], [26, -36]], [[-26, -4], [-54, -56], [-26, -36]]]
    flame = [[-18, -36], [-9, -70 - f], [0, -52], [9, -76 - f], [18, -36]]
    return _all([(0, body), *[(0, s) for s in fins], (1, _arc(0, 30, 12, 12, 90, 450, 5)), (1, flame)], turn=-24, scale=0.94)


def _spark(r: float, cx: float = 0, cy: float = 0, waist: float = 0.24) -> Stroke:
    return [[cx + (r if i % 2 == 0 else r * waist) * math.cos(math.pi / 4 * i + math.pi / 2),
             cy + (r if i % 2 == 0 else r * waist) * math.sin(math.pi / 4 * i + math.pi / 2)] for i in range(9)]


def sparkle(k: int = 0) -> list[Part]:
    """A four-pointed sparkle: 0 big, 1 small (it twinkles)."""
    return [(0, _spark(98 if k % 2 == 0 else 60))]


def sparkles(k: int = 0) -> list[Part]:
    """Three sparkles; the big one and the small ones swap on each step."""
    a, b = (64, 34) if k % 2 == 0 else (38, 52)
    return [(0, _spark(a, -34, -10)), (1, _spark(b, 56, 52)), (1, _spark(b * 0.8, 58, -62))]


def scribble(k: int = 0) -> list[Part]:
    """A tangle (a mess): a different knot on each step."""
    phase = (0.3, 1.2, 2.2)[k % 3]
    return [(0, [[92 * math.sin(3 * t + phase), 92 * math.sin(4 * t)] for t in (2 * math.pi * i / 26 for i in range(27))])]


def arrow(k: int = 0) -> list[Part]:
    """An arrow pointing right (go!): step 1 has moved on."""
    dx = 24 if k % 2 else -8
    return _all([(0, [[-90, 0], [60, 0]]), (0, [[14, 46], [66, 0], [14, -46]])], dx=dx)


# --- the figure and its story: a person (shows/illustrate.py) who is stuck, is pulled out, calms down and dances ---

def _fig(pose, scale: float = 1.0, dx: float = 0, dy: float = 0, mirror: bool = False, accent: bool = False, **how) -> list[Part]:
    """The figure in a pose, placed. accent: the whole body in the accent colour (the other person)."""
    parts = il.place(il.figure(pose, **how), scale, dx, dy, mirror)
    return [(1, stroke) for _, stroke in parts] if accent else parts


def slump(k: int = 0) -> list[Part]:
    """The figure sitting on the floor, curled round its knees: 0 head down, 1 looking up."""
    return _fig(("slump", "look_up")[k % 2], 1.3, dx=-4, dy=48, head=18)


def trapped(k: int = 0) -> list[Part]:
    """The figure curled up in a box whose walls step inwards: three steps, each tighter."""
    half = (98, 80, 62)[k % 3]
    walls = [[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]]
    return [(1, walls)] + _fig("slump", half / 98 * 1.2, dy=half * 0.2, head=18)


def cage(k: int = 0) -> list[Part]:
    """The figure curled up inside a wireframe cage, and a camera going round it: each step is the next angle."""
    cam = dict(yaw=(-38, -14, 14, 38)[k % 4], pitch=16, dist=420, zoom=1.05)
    bars = [(1, stroke) for stroke in il.seen(il.box(70, 70, 70), **cam)]
    return bars + il.seen_parts(il.stand_up(il.place(il.figure("slump", head=18), 1.0, dx=-2, dy=24)), **cam)


def rope(k: int = 0) -> list[Part]:
    """A rope let down from above with a loop on its end: each step it is lower and hangs straighter."""
    end, sway = (36, -14, -62)[k % 3], (18, 9, 0)[k % 3]
    line = [[sway * math.sin(math.pi * 1.5 * i / 6) * (i / 6), 100 - (100 - end) * i / 6] for i in range(7)]
    return [(0, line), (1, _arc(line[-1][0], end - 13, 10, 13, 90, 450, 5))]


def rescue(k: int = 0) -> list[Part]:
    """Pulled out: the figure on a rope, rising out of a hole a step at a time (head and arms, to the waist, clear
    of the rim and kicking, then high above it)."""
    k %= 4
    dy, s = (-76, -50, -14, 24)[k], 0.72
    hole = _arc(0, -84, 66, 12, 90, 450, 8)
    body = _fig("kick" if k == 2 else "hang", s, dy=dy, legs=k >= 2)
    return [(1, hole), (1, [[0, 100], [0, dy + 100 * s]]), *body]


def _rope_shape() -> Stroke:
    return [[5, 100], [9, 40], [-3, -20], [4, -80], [-4, -80], [-9, -20], [3, 40], [-5, 100]]


def unravel(k: int = 0) -> list[Part]:
    """A metamorphosis in five steps: a tangle straightens into a rope, and the rope opens into a hand reaching down."""
    tangle = [[92 * math.sin(3 * t + 0.3), 92 * math.sin(4 * t)] for t in (2 * math.pi * i / 26 for i in range(27))]
    reach = _move(_hand(), turn=180, scale=0.95)
    return [(0, il.chain([tangle, _rope_shape(), reach], k % 5, 2, 27))]


def touch(k: int = 0) -> list[Part]:
    """Two beams reach in from the edges and become two hands whose fingers meet: 0 beams, 1 half hands, 2 hands
    a little apart, 3 touching, with a spark where they meet."""
    k %= 4
    hand_ = [[-100, 22], [-54, 25], [-38, 21], [-3, 8], [0, 2], [-4, -3], [-34, 1], [-29, -12], [-34, -24], [-52, -29], [-100, -21]]
    beam = il.resample([[-100, 2], [-34, 0], [-100, -2]], len(hand_))
    shape = il.blend(beam, hand_, (0, 0.55, 1, 1)[k])
    gap = (26, 20, 13, 2)[k]
    edge = lambda stroke: [[max(-100, min(100, x)), y] for x, y in stroke]          # the arms start at the edges of the box
    left = edge(_move(shape, dx=-gap, dy=6))
    right = edge(_move(shape, dx=gap, dy=-6, sx=-1))
    return [(0, left), (1, right)] + ([(1, _spark(30, 0, 62))] if k == 3 else [])


def bubble(k: int = 0) -> list[Part]:
    """Talking: 0 one speech bubble with three dots, 1 a second one answers, 2 the answer grows."""
    shape = [[-60, 20], [-40, 50], [40, 50], [60, 20], [60, -10], [40, -40], [-10, -40], [-30, -66], [-26, -40], [-40, -40], [-60, -10], [-60, 20]]
    dots = [[[x - 5, 5], [x + 5, 5]] for x in (-30, 0, 30)]
    one = [(0, shape), *[(1, d) for d in dots]]
    if k % 3 == 0:
        return _all(one, scale=1.3, dy=6)
    a, b = (0.72, 0.72) if k % 3 == 1 else (0.56, 0.9)
    return _all(one, scale=a, dx=-46, dy=44) + [(1, s) for _, s in _all([one[0]], scale=b, dx=40 if k % 3 == 1 else 30, dy=-36, sx=-1)]


def speaker(k: int = 0) -> list[Part]:
    """A loudspeaker from the side: each step it throws one more ring of sound (none, one, two, three)."""
    body = [[-86, -24], [-58, -24], [-20, -66], [-20, 66], [-58, 24], [-86, 24], [-86, -24]]
    return [(0, body)] + [(1, _arc(-20, 0, r, r, -40, 40, 3)) for r in (40, 68, 96)[:k % 4]]


def metronome(k: int = 0) -> list[Part]:
    """A metronome: the arm swings left and right, wider on the later steps."""
    a = math.radians((22, -22, 34, -34)[k % 4])
    tip = [150 * math.sin(a), -66 + 150 * math.cos(a)]
    bob = [0.62 * tip[0], -66 + 0.62 * (tip[1] + 66)]
    weight = [[bob[0] + dx, bob[1] + dy] for dx, dy in ((-12, 0), (0, 12), (12, 0), (0, -12), (-12, 0))]
    return [(0, [[-46, -94], [46, -94], [15, 84], [-15, 84], [-46, -94]]), (1, [[0, -66], tip]), (1, weight)]


def note(k: int = 0) -> list[Part]:
    """Music: 0 two notes joined by a beam, 1 a single note with a flag; they tip the other way on each step."""
    if k % 2 == 0:
        shape = _arc(-38, -62, 20, 14, 0, 360, 6) + [[-18, 58], [58, 78], [58, -42]] + _arc(38, -42, 20, 14, 0, 360, 6)
        return [(0, _move(shape, turn=6, dx=-8))]
    shape = _arc(-12, -62, 24, 17, 0, 360, 6) + [[12, 84], [50, 52], [34, 16]]
    return [(0, _move(shape, turn=-10))]


def dancer(k: int = 0) -> list[Part]:
    """The figure dancing: an arm thrown up one side, then the other, a crouch (the wind-up), then the jump."""
    k %= 4
    marks = [(1, [[-34, -70], [-22, -88]]), (1, [[34, -70], [22, -88]])] if k == 3 else []
    return _fig(("dance1", "dance2", "crouch", "jump")[k]) + marks


def couple(k: int = 0) -> list[Part]:
    """Two people: 0 hand in hand, 1 the joined hands thrown high and a leg kicked out (a twirl)."""
    pose = ("offer", "twirl")[k % 2]
    return _fig(pose, 0.72, dx=-41) + _fig(pose, 0.72, dx=41, mirror=True, accent=True)


def laugh(k: int = 0) -> list[Part]:
    """A laughing face: eyes screwed up, mouth wide; on the second step the head goes back and the mouth wider."""
    wide = 1.25 if k % 2 else 1.0
    eye_ = lambda x: [[x - 17, 22], [x, 42], [x + 17, 22]]
    mouth = [[-46, -12], [46, -12], [30, -12 - 38 * wide], [0, -12 - 50 * wide], [-30, -12 - 38 * wide], [-46, -12]]
    face = [(0, _arc(0, 0, 92, 92, 90, 450, 12)), (1, eye_(-34)), (1, eye_(34)), (1, mouth)]
    return _all(face, turn=12 if k % 2 else -4, scale=0.98)


def calm(k: int = 0) -> list[Part]:
    """A line that settles: 0 jagged (a racing pulse), 1 a big swell, 2 a gentle one, 3 almost flat."""
    k %= 4
    if k == 0:
        ys = (0, 70, -60, 84, -78, 52, -66, 74, -48, 62, -72, 40, 0)
        return [(0, [[-100 + 200 * i / 12, y] for i, y in enumerate(ys)])]
    amp, cycles, n = ((58, 2, 16), (32, 1.5, 12), (12, 1, 8))[k - 1]
    return [(0, [[-100 + 200 * i / n, amp * math.sin(2 * math.pi * cycles * i / n)] for i in range(n + 1)])]


def sun(k: int = 0) -> list[Part]:
    """The sun: a disc and eight rays, which turn and lengthen on the second step."""
    turn, reach = (0, 96) if k % 2 == 0 else (22.5, 84)
    ray = lambda a: [[60 * math.cos(math.radians(a)), 60 * math.sin(math.radians(a))], [reach * math.cos(math.radians(a)), reach * math.sin(math.radians(a))]]
    return [(0, _arc(0, 0, 44, 44, 90, 450, 10))] + [(1, ray(turn + 45 * i)) for i in range(8)]


def birds(k: int = 0) -> list[Part]:
    """Three birds in an open sky; their wings beat (up, down)."""
    tip = 10 if k % 2 == 0 else -12
    one = [[-30, tip], [-14, 12], [0, 0], [14, 12], [30, tip]]
    return [(i % 2, _move(one, dx=x, dy=y, scale=s)) for i, (x, y, s) in enumerate(((-46, 34, 1.2), (44, 62, 0.8), (26, -34, 1.0)))]


def shock(k: int = 0) -> list[Part]:
    """A comic-book burst with an exclamation mark in it (a gasp): bigger and turned on the second step."""
    out_, in_, turn = ((80, 52, 0), (97, 62, 18))[k % 2]
    star = [[(out_ if i % 2 == 0 else in_) * math.cos(math.radians(turn + 90 + 18 * i)), (out_ if i % 2 == 0 else in_) * math.sin(math.radians(turn + 90 + 18 * i))]
            for i in range(21)]
    mark = [(1, [[-8, 42], [8, 42], [0, -8], [-8, 42]]), (1, _arc(0, -28, 6, 6, 90, 450, 4))]
    return [(0, star)] + _all(mark, scale=1.0 if k % 2 == 0 else 1.2)


def door(k: int = 0) -> list[Part]:
    """A way out: 0 a shut door, 1 ajar, 2 wide open, light pouring through."""
    k %= 3
    frame = [[-46, -96], [-46, 84], [46, 84], [46, -96]]
    if k == 0:
        return [(0, frame + [[-46, -96]]), (1, _arc(26, -8, 7, 7, 90, 450, 4))]
    leaf = [[-46, 84], [8, 66], [8, -82], [-46, -96]] if k == 1 else [[-46, 84], [-78, 62], [-78, -76], [-46, -96]]
    glow = [[[0, 0], [0, 0]]][:0]
    if k == 2:
        glow = [[[r0 * math.cos(math.radians(a)), r0 * math.sin(math.radians(a)) - 6], [r1 * math.cos(math.radians(a)), r1 * math.sin(math.radians(a)) - 6]]
                for a, r0, r1 in ((-30, 16, 40), (30, 16, 40), (90, 16, 70), (150, 16, 40), (210, 16, 40), (270, 16, 70))]
    return [(0, frame), (0, leaf), *[(1, g) for g in glow]]


def _closed(points: list, n: int) -> Stroke:
    return il.resample(points, n)


def heart_to_sun(k: int = 0) -> list[Part]:
    """A metamorphosis in five steps: a heart opens into the cone of a speaker, which bursts into a sun."""
    k %= 5
    ring = _arc(0, 0, 82, 82, -90, -450, 24)
    star = [[(98 if i % 2 == 0 else 58) * math.cos(math.radians(-90 - 15 * i)), (98 if i % 2 == 0 else 58) * math.sin(math.radians(-90 - 15 * i))] for i in range(25)]
    shape = il.chain([_heart_outline(24), ring, star], k, 2, 25)
    inside = {2: [(1, _arc(0, 0, 30, 30, 90, 450, 6))], 3: [(1, _arc(0, 0, 22, 22, 90, 450, 5))], 4: [(1, _arc(0, 0, 34, 34, 90, 450, 6))]}
    return [(0, shape)] + inside.get(k, [])


def way_out(k: int = 0) -> list[Part]:
    """A metamorphosis in five steps: a box narrows into a doorway, and the doorway rounds into the sun."""
    k %= 5
    square = [[0, -90], [-90, -90], [-90, 90], [90, 90], [90, -90], [0, -90]]
    doorway = [[0, -96], [-44, -96], [-44, 86], [44, 86], [44, -96], [0, -96]]
    disc = _arc(0, 10, 56, 56, -90, -450, 20)
    shape = il.chain([square, doorway, disc], k, 2, 21)
    extra = []
    if k == 2:
        extra = [(1, _arc(24, -8, 7, 7, 90, 450, 4))]
    if k == 4:
        extra = [(1, [[72 * math.cos(math.radians(a)), 10 + 72 * math.sin(math.radians(a))], [98 * math.cos(math.radians(a)), 10 + 98 * math.sin(math.radians(a))]])
                 for a in range(0, 360, 60)]
    return [(0, shape)] + extra


def tunnel(k: int = 0) -> list[Part]:
    """A square tunnel seen from inside, and the camera flying down it: each step is a quarter of a frame further."""
    frames = il.tunnel((k % 4) / 4, rings=5, size=92, gap=150, dist=300)
    frames = [f for f in frames if max(abs(c) for p in f for c in p) <= 122]
    return [(i % 2, f) for i, f in enumerate(frames)]


def dancefloor(k: int = 0) -> list[Part]:
    """The camera pulled back: three people dancing on a floor drawn in perspective; they change pose on each step."""
    poses = ("dance1", "free", "dance2")
    grid = [(1, line) for line in il.floor(depth=3, across=4, width=112, y=-62, far=260)]
    front = _fig(poses[k % 3], 0.52, dy=-12, simple=True)
    left = _fig(poses[(k + 1) % 3], 0.34, dx=-50, dy=-4, simple=True)
    right = _fig(poses[(k + 2) % 3], 0.34, dx=50, dy=-4, simple=True, mirror=True)
    return grid + front + left + right


def _cherry(cx: float, cy: float, r: float, top, bend: float = 0.0, n: int = 10) -> list[Part]:
    """One cherry on a stalk that comes down from `top`: the fruit (main), its stalk (accent), a glint (role 2)."""
    mx, my = (top[0] + cx) / 2 + bend, (top[1] + cy + 0.82 * r) / 2
    fruit = [[cx + r * (0.82 if i % n == 0 else 1) * math.cos(math.radians(90 + 360 * i / n)),
              cy + r * (0.82 if i % n == 0 else 1) * math.sin(math.radians(90 + 360 * i / n))] for i in range(n + 1)]
    return [(1, [list(top), [mx, my], [cx, cy + 0.82 * r]]), (0, fruit), (2, _arc(cx, cy, r * 0.58, r * 0.58, 118, 170, 2))]


def cherry(k: int = 0) -> list[Part]:
    """A cherry pair on its stalks, with a leaf: 0 swung left, 1 hanging, 2 swung right, 3 hanging, the leaf over."""
    k %= 4
    joint = (0, 94)
    hung = _cherry(-42, -50, 36, joint, -16) + _cherry(40, -62, 36, joint, 14)
    blade = [list(joint), [34, 116], [72, 104], [40, 86], list(joint)]
    hung.append((1, [[-x, y] for x, y in blade] if k == 3 else blade))
    swing = (-15, 0, 15, 0)[k]
    return [(role, [[joint[0] + (x - joint[0]) * math.cos(math.radians(swing)) - (y - joint[1]) * math.sin(math.radians(swing)),
                     joint[1] + (x - joint[0]) * math.sin(math.radians(swing)) + (y - joint[1]) * math.cos(math.radians(swing))]
                    for x, y in stroke]) for role, stroke in hung]


def cherry_heart(k: int = 0) -> list[Part]:
    """0 a cherry on its stalk; 1 it has dropped and squashed on the floor; 2 it comes back as a heart on a stalk."""
    k %= 3
    blade = lambda x, y: (1, [[x, y], [x + 30, y + 20], [x + 66, y + 6], [x + 34, y - 10], [x, y]])
    if k == 0:
        return _cherry(0, -34, 56, (22, 96), 14, 12) + [blade(22, 96)]
    if k == 1:
        flat = [[72 * math.cos(math.radians(90 + 36 * i)), -70 + 30 * math.sin(math.radians(90 + 36 * i))] for i in range(11)]
        marks = [(2, [[sx * 84, -96], [sx * 114, -80]]) for sx in (-1, 1)] + [(2, [[sx * 92, -62], [sx * 120, -58]]) for sx in (-1, 1)]
        return [(0, flat), (1, [[0, -40], [10, -4], [34, 12]])] + marks
    whole = _move(_heart_outline(), scale=0.86, dy=-22)
    return [(0, whole), (1, [[0, 12], [2, 58], [24, 98]]), blade(24, 98), (2, _arc(-38, 4, 24, 24, 118, 170, 2))]


# --- the kit --------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Icon:
    """draw(k): the strokes of step k. steps: how many distinct steps. motion: the firmware motion (cnf block)
    that suits it. note: how it animates, for a cue label or a report."""
    draw: object
    steps: int
    motion: dict
    note: str


ICONS: dict[str, Icon] = {
    "heart": Icon(heart, 4, {5: 110}, "beats (small, big, on a zoom pulse), then cracks, then falls in two"),
    "skull": Icon(skull, 2, {11: 40, 5: 110}, "its jaw drops and shuts; it breathes"),
    "eye": Icon(eye, 4, {11: 150, 5: 110}, "looks about and narrows; swims on a warp (blurred)"),
    "eyes": Icon(eyes, 4, {11: 110, 5: 110}, "a pair looking left and right; warped"),
    "dizzy": Icon(dizzy, 4, {6: 150}, "the head tips, the coil eyes turn, the whole face spins"),
    "spiral": Icon(spiral, 4, {6: 200, 5: 110}, "spins fast and pumps"),
    "hand": Icon(hand, 3, {11: 200}, "thrown side to side with shake marks; shaken by a hard warp"),
    "hands": Icon(hands, 2, {11: 200}, "two hands tipping in and out; a hard warp"),
    "fingers": Icon(fingers, 4, {5: 110}, "one more finger up on each step: a count"),
    "tally": Icon(tally, 5, {5: 110}, "one more stroke on each step, the fifth struck through"),
    "flag": Icon(flag, 2, {11: 140}, "the chequered cloth ripples one way then the other; waves on a warp"),
    "ecg": Icon(ecg, 3, {5: 110}, "traces itself across as it arrives; one beat, two beats, the flat line"),
    "runner": Icon(runner, 2, {11: 50, 5: 110}, "two strides that alternate; step it across the wall"),
    "stopwatch": Icon(stopwatch, 4, {5: 110}, "the hand jumps a quarter round on each step"),
    "room": Icon(room, 4, {5: 70}, "closes in a step at a time; shrinks on a loop"),
    "person": Icon(person, 3, {5: 110}, "arms down, waving, both up"),
    "people": Icon(people, 3, {11: 40, 5: 110}, "three friends taking turns to wave"),
    "stranger": Icon(stranger, 3, {11: 60, 5: 110}, "a figure with a question mark for a head: one, nearer, then three"),
    "question": Icon(question, 4, {8: 170}, "tips one way and the other; turns like a coin"),
    "exclaim": Icon(exclaim, 2, {5: 30}, "punches out of a point, bigger on the second step"),
    "pin": Icon(pin, 2, {5: 110}, "a map pin that lifts off its spot and drops back"),
    "compass": Icon(compass, 4, {6: 170}, "the needle swings on each step and the whole thing turns: lost"),
    "lungs": Icon(lungs, 2, {5: 110}, "breathe out, breathe in; a slow pulse"),
    "wave": Icon(wave, 4, {11: 150, 5: 110}, "two lines of swell rolling on a quarter wave a step; rides a warp"),
    "bolt": Icon(bolt, 2, {7: 160, 8: 230}, "flickers mirrored; tumbles on both axes"),
    "rocket": Icon(rocket, 2, {7: 160, 8: 230, 11: 60}, "the flame flares; it tumbles end over end"),
    "sparkle": Icon(sparkle, 2, {6: 150, 5: 110}, "twinkles big and small, turning"),
    "sparkles": Icon(sparkles, 2, {5: 110, 11: 40}, "three sparkles swapping sizes"),
    "scribble": Icon(scribble, 3, {7: 150, 8: 205}, "a new tangle on each step, tumbling"),
    "arrow": Icon(arrow, 2, {10: 0, 5: 30}, "jumps forward; punches out of a point"),
    # the figure and its story (shows/illustrate.py)
    "slump": Icon(slump, 2, {11: 30, 5: 110}, "curled up on the floor; the head lifts; it breathes"),
    "trapped": Icon(trapped, 3, {5: 70}, "the box steps in round the curled-up figure; shrinks on a loop"),
    "cage": Icon(cage, 4, {11: 24, 5: 110}, "a camera orbits the figure in its cage: a new angle each step"),
    "rope": Icon(rope, 3, {11: 70}, "let down a step at a time, swaying less each step"),
    "rescue": Icon(rescue, 4, {5: 110}, "the figure rises out of the hole on the rope, a step higher each time"),
    "unravel": Icon(unravel, 5, {6: 140, 5: 110}, "a tangle morphs into a rope, the rope into a hand reaching down; a spin hides the swaps"),
    "touch": Icon(touch, 4, {11: 36, 5: 110}, "two beams become two hands that reach and meet, with a spark"),
    "bubble": Icon(bubble, 3, {5: 110, 11: 30}, "a speech bubble, then one that answers, then the answer grows"),
    "speaker": Icon(speaker, 4, {5: 215}, "throws one more ring of sound each step; pumps hard"),
    "metronome": Icon(metronome, 4, {5: 215, 11: 40}, "the arm swings wider each step; pumps"),
    "note": Icon(note, 2, {11: 110, 5: 110}, "two notes, then one, tipping from side to side on a warp"),
    "dancer": Icon(dancer, 4, {5: 215}, "an arm up each side, a crouch, then the jump; pumps on the beat"),
    "couple": Icon(couple, 2, {8: 160}, "hand in hand, then a twirl; turns like a coin"),
    "laugh": Icon(laugh, 2, {11: 60, 5: 215}, "the head goes back and the mouth wider; shakes"),
    "calm": Icon(calm, 4, {11: 90, 5: 110}, "a jagged line settles into a swell and then almost flat, a step at a time"),
    "sun": Icon(sun, 2, {6: 140, 5: 110}, "the rays turn and lengthen; it spins slowly and breathes"),
    "birds": Icon(birds, 2, {11: 60, 5: 110}, "three birds, wings up then down"),
    "shock": Icon(shock, 2, {5: 30}, "a burst with an exclamation mark, punching out of a point; bigger on the second step"),
    "door": Icon(door, 3, {5: 110}, "shut, ajar, wide open with light in it"),
    "heart_to_sun": Icon(heart_to_sun, 5, {6: 150, 5: 215}, "a heart morphs into a speaker cone and then a sun; spin and pump hide the swaps"),
    "way_out": Icon(way_out, 5, {5: 110, 11: 30}, "a box morphs into a doorway and the doorway into the sun"),
    "tunnel": Icon(tunnel, 4, {5: 30}, "the camera flies down a square tunnel a quarter frame a step; grows out of a point"),
    "dancefloor": Icon(dancefloor, 3, {11: 40, 5: 215}, "three dancers on a floor in perspective, changing pose each step"),
    # fruit (these keep their own colours: OWN_COLORS)
    "cherry": Icon(cherry, 4, {11: 36, 5: 110}, "a cherry pair swinging on its stalks: left, down, right, down; it sways and breathes"),
    "cherry_heart": Icon(cherry_heart, 3, {5: 110}, "a cherry on its stalk drops, squashes on the floor and comes back as a heart; it beats"),
}
PALETTE = ("red", "yellow", "green", "cyan", "blue", "purple")
# Pictures whose colours are the point: (main, accent, third role). The library draws them in these whatever
# palette a show asks for (a cherry is red on a green stalk); `icon()` itself still takes any colours.
OWN_COLORS: dict[str, tuple] = {"cherry": ("red", "green", "white"), "cherry_heart": ("red", "green", "white")}


arc, arrange = _arc, _all          # for a show composing its own picture from an icon's parts (see render)


def render(parts: list[Part], colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0,
           turn: float = 0, steps: int = 2, mirror: bool = False, each: bool = False) -> list[list[int]]:
    """Any drawing in the box ([(role, stroke)]) as points: `size` is its half-height in projector units (the
    drawing box is ±100), (x, y) its centre, `turn` degrees anticlockwise, `mirror` flips it left to right.
    colors: (main, accent); with each=True every stroke takes the next colour of `colors` instead (a rainbow).
    steps: points per segment (2 = corners only; more makes a line arrive more slowly, so it draws itself on)."""
    out = []
    for i, (role, stroke) in enumerate(parts):
        color = colors[i % len(colors)] if each else colors[min(role, len(colors) - 1)]
        placed = _move(stroke, dx=x, dy=y, scale=size / 100, turn=turn, sx=-1 if mirror else 1)
        out += art.to_points([placed], art.COLORS[color], steps=steps)
    return out


FACTS: dict[str, tuple[int, set]] = {}       # pictures a song added: name -> (energy 1-5, tags), for the library


def add(new: dict[str, Icon], facts: dict[str, tuple[int, set]] | None = None) -> None:
    """Register a song's own pictures (shows/tracks/*.py) so every show and the library can use them. A name that
    is taken by a different picture is refused: pick another name, or reuse the one that is there."""
    def origin(icon):           # where the drawing is written: the same picture even when its song file was
        code = getattr(icon.draw, "__code__", None)     # loaded twice (run directly, then imported by the library)
        return (code.co_filename, code.co_firstlineno, icon.draw.__qualname__) if code else id(icon.draw)

    for name, made in new.items():
        if name in ICONS and ICONS[name] is not made and origin(ICONS[name]) != origin(made):
            raise ValueError(f"icon {name!r} is already taken: reuse it, or give yours another name")
        ICONS[name] = made
    FACTS.update(facts or {})


def icon(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0,
         turn: float = 0, steps: int = 2, mirror: bool = False, each: bool = False) -> list[list[int]]:
    """Step k of an icon as points, placed and coloured (see `render`)."""
    return render(ICONS[name].draw(k), colors, size, x, y, turn, steps, mirror, each)


def pose(name, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, accent: bool = False,
         simple: bool = False, legs: bool = True, head: float = 16, **how) -> list[list[int]]:
    """The figure in any pose of illustrate.POSES (or a pose blended with illustrate.between) as points: the
    character an icon does not have a step for. accent: the whole body in the accent colour (the other person)."""
    return render(_fig(name, accent=accent, simple=simple, legs=legs, head=head), colors, size, x, y, **how)


def cost(name: str, k: int = 0) -> int:
    """Points step k of an icon takes (at corners only)."""
    return len(icon(name, k))


def double_vision(points: list[list[int]], gap: float = 16, colors: tuple = ("cyan", "red"), rise: float = 0,
                  back: list[list[int]] | None = None) -> list[list[int]]:
    """Any frame (a word, an icon) seen double: printed twice, `gap` either side of where it was (and `rise` up
    and down), like a print out of register; the copy behind goes out first. gap 0 gives one copy in the first
    colour. This doubles the points, so thin the frame to half its budget first, or pass `back`: a lighter
    version of the same frame for the copy behind (a ghost can be rougher than the thing). Send it again with a
    smaller gap on a later beat and the two slide together."""
    recolour = lambda frame, c, dx, dy: [[p[0] + dx, p[1] + dy, art.COLORS[c] if p[2] else 0, p[3]] for p in frame]
    if not gap and not rise:
        return recolour(points, colors[0], 0, 0)
    return recolour(points if back is None else back, colors[1], round(gap), round(-rise)) + recolour(points, colors[0], round(-gap), round(rise))


def sheet(path: str, tile: int = 230, cols: int = 8, names: list[str] | None = None) -> str:
    """A contact sheet: every step of every icon (or only of those named), with its name, step and point count."""
    from PIL import Image, ImageDraw, ImageFont
    tiles = [(name, k) for name, ic in ICONS.items() if not names or name in names for k in range(ic.steps)]
    cap, rows = 34, -(-len(tiles) // cols)
    img = Image.new("RGB", (cols * tile, rows * (tile + cap)), (0, 0, 0))
    d, font = ImageDraw.Draw(img), ImageFont.load_default(size=12)
    s = tile / 800
    for n, (name, k) in enumerate(tiles):
        ox, oy = n % cols * tile, n // cols * (tile + cap)
        points = icon(name, k, ("white", "cyan"), size=280)
        for a, b in zip(points, points[1:]):
            if b[2]:
                d.line([ox + (a[0] + 400) * s, oy + (400 - a[1]) * s, ox + (b[0] + 400) * s, oy + (400 - b[1]) * s],
                       fill=art.PREVIEW_RGB[b[2]], width=2)
        d.rectangle([ox, oy, ox + tile - 1, oy + tile + cap - 1], outline=(45, 45, 55))
        d.text((ox + 6, oy + tile + 2), f"{name} {k}  ({len(points)} pts)", fill=(230, 230, 230), font=font)
        if k == 0:
            d.text((ox + 6, oy + tile + 17), " ".join(f"{i}:{v}" for i, v in ICONS[name].motion.items()), fill=(140, 140, 150), font=font)
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    print(sheet(sys.argv[1] if len(sys.argv) > 1 else "previews/icons.png", names=sys.argv[2:]))       # out.png [icon ...]
    for name, ic in ICONS.items():
        print(f"  {name:10} {'/'.join(str(cost(name, k)) for k in range(ic.steps)):>16} pts   {ic.note}")
