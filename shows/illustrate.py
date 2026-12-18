"""Illustration helpers for laser pictures: a jointed line figure, morphs between shapes, and fake 3D.

The icon kit (shows/icons.py) draws things; this is what lets those things act. Three ideas borrowed from motion
graphics, cut down to what this projector can do (a new frame every half bar at most, firmware motion in between):

  * a CHARACTER. `figure(pose)` draws a person from a dozen joints (POSES: slumped, reaching, hanging from a rope,
    standing, arms wide, dancing, crouched, jumping...). `between` blends two poses, so a show can step one figure
    through a story: the same body, changed. Three strokes, about 22 points.
  * MORPHS. `morph(a, b, n)` turns one single-stroke shape into another in n keyframes with matched points (both
    are resampled along their length). Send the keyframes on successive beats with a firmware spin or pulse on
    each and the eye fills the gaps: a tangle straightens into a rope, a heart opens into a speaker.
  * a CAMERA. `project` is a perspective camera (yaw, pitch, distance); `box`, `tunnel`, `floor` and `stand_up`
    give wireframes and cut-out figures in 3D, so each step of a picture can be the next camera angle: orbit a
    cage, fly down a tunnel, pull back from a dancer to the whole floor.

Everything is in the icon kit's drawing box (-100..100, y up) as plain strokes ([[x, y], ...]); nothing here knows
about colours, points or any song.
"""

from __future__ import annotations

import math

Stroke = list  # [[x, y], ...]


# --- strokes ------------------------------------------------------------------------------------------------------

def length(stroke: Stroke) -> float:
    return sum(math.dist(a, b) for a, b in zip(stroke, stroke[1:]))


def resample(stroke: Stroke, n: int) -> Stroke:
    """The same line as n points evenly spaced along its length (its ends kept)."""
    total = length(stroke)
    if total == 0 or n < 2:
        return [list(stroke[0]) for _ in range(max(1, n))]
    out, want, i, walked = [], 0.0, 0, 0.0
    for k in range(n):
        want = total * k / (n - 1)
        while i < len(stroke) - 2 and walked + math.dist(stroke[i], stroke[i + 1]) < want:
            walked += math.dist(stroke[i], stroke[i + 1])
            i += 1
        seg = math.dist(stroke[i], stroke[i + 1]) or 1.0
        f = min(1.0, max(0.0, (want - walked) / seg))
        out.append([stroke[i][0] + (stroke[i + 1][0] - stroke[i][0]) * f, stroke[i][1] + (stroke[i + 1][1] - stroke[i][1]) * f])
    return out


def ease(t: float) -> float:
    """Slow out of the first shape and slow into the last (a smoothstep)."""
    return t * t * (3 - 2 * t)


def blend(a: Stroke, b: Stroke, t: float) -> Stroke:
    """Point by point from a (t = 0) to b (t = 1): the two must have the same number of points."""
    return [[p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t] for p, q in zip(a, b)]


def morph(a: Stroke, b: Stroke, n: int = 4, points: int | None = None, eased: bool = True) -> list[Stroke]:
    """n keyframes from shape a to shape b (both included), each with the same number of points. Draw both as ONE
    stroke starting from matching places (both from the top, say), or the shape turns inside out on the way."""
    m = points or max(len(a), len(b))
    ra, rb = resample(a, m), resample(b, m)
    return [blend(ra, rb, (ease if eased else float)(k / (n - 1))) for k in range(n)]


def chain(shapes: list[Stroke], k: int, per: int = 2, points: int | None = None) -> Stroke:
    """Step k of a metamorphosis through several shapes, `per` steps from each shape to the next: with three
    shapes and per=2 the steps are A, A/B, B, B/C, C."""
    m = points or max(len(s) for s in shapes)
    i, f = min(k // per, len(shapes) - 1), (k % per) / per
    if i >= len(shapes) - 1:
        return resample(shapes[-1], m)
    return blend(resample(shapes[i], m), resample(shapes[i + 1], m), f)


# --- the figure ---------------------------------------------------------------------------------------------------
# A pose is the joints of a body in the drawing box: head (its centre), neck, hip, and the left and right elbow,
# hand, knee and foot ("left" is the figure's left as you look at it).

def _pose(head, neck, hip, le, lh, re, rh, lk, lf, rk, rf, back=None) -> dict:
    """back: a point the spine bends through (a curled back); else it is straight."""
    mid = back or ((neck[0] + hip[0]) / 2, (neck[1] + hip[1]) / 2)
    return dict(head=head, neck=neck, hip=hip, le=le, lh=lh, re=re, rh=rh, lk=lk, lf=lf, rk=rk, rf=rf, back=mid)


POSES = {
    "stand": _pose((0, 72), (0, 54), (0, -10), (-22, 28), (-28, 0), (22, 28), (28, 0), (-12, -52), (-16, -96), (12, -52), (16, -96)),
    "wave": _pose((0, 72), (0, 54), (0, -10), (-22, 28), (-28, 0), (26, 60), (44, 92), (-12, -52), (-16, -96), (12, -52), (16, -96)),
    # sitting on the floor, knees up, arms round them, head down on the knees
    # sitting on the floor, legs out, back bent, head hanging, hands on the ground
    "slump": _pose((-2, 0), (-22, -10), (-34, -86), (-16, -46), (-8, -84), (-14, -44), (-4, -82), (12, -62), (52, -86), (18, -66), (60, -84),
                   back=(-48, -48)),
    # the same, looking up: the back straightens and the head lifts
    "look_up": _pose((-24, 30), (-30, 6), (-34, -86), (-18, -38), (-8, -84), (-16, -36), (-4, -82), (12, -62), (52, -86), (18, -66), (60, -84),
                     back=(-40, -42)),
    "reach": _pose((-10, 66), (0, 50), (0, -12), (-20, 26), (-30, 2), (16, 74), (12, 100), (-10, -52), (-14, -96), (10, -54), (14, -90)),
    # both hands on a rope overhead, legs hanging
    "hang": _pose((0, 44), (0, 26), (0, -26), (-26, 62), (-5, 100), (26, 62), (5, 100), (-8, -60), (-4, -96), (10, -58), (16, -92)),
    "kick": _pose((0, 44), (0, 26), (2, -26), (-26, 62), (-5, 100), (26, 62), (5, 100), (-24, -50), (-44, -80), (20, -54), (12, -92)),
    "free": _pose((0, 70), (0, 50), (0, -12), (-26, 66), (-54, 96), (26, 66), (54, 96), (-16, -52), (-30, -96), (16, -52), (30, -96)),
    "dance1": _pose((-6, 70), (-2, 50), (6, -12), (-28, 62), (-38, 94), (24, 34), (50, 46), (-12, -50), (-12, -96), (32, -40), (22, -80)),
    "dance2": _pose((6, 70), (2, 50), (-6, -12), (-24, 34), (-50, 22), (28, 62), (38, 94), (-32, -40), (-22, -80), (12, -50), (12, -96)),
    "crouch": _pose((0, 22), (0, 4), (0, -52), (-30, -12), (-46, -40), (30, -12), (46, -40), (-40, -60), (-22, -96), (40, -60), (22, -96)),
    "jump": _pose((0, 82), (0, 64), (0, 8), (-24, 82), (-42, 100), (24, 82), (42, 100), (-24, -18), (-10, -52), (24, -18), (10, -52)),
    # an arm held out to a partner on the right
    "offer": _pose((0, 72), (0, 54), (0, -10), (-22, 28), (-28, 0), (30, 40), (62, 34), (-12, -52), (-16, -96), (12, -52), (16, -96)),
    # a joined hand held high, the other arm flung out, a leg kicked back
    "twirl": _pose((-2, 72), (0, 54), (-2, -10), (-28, 44), (-56, 58), (30, 70), (60, 96), (-22, -46), (-44, -78), (8, -52), (10, -96)),
}


def between(a: str | dict, b: str | dict, t: float) -> dict:
    """The pose a share t of the way from a to b."""
    pa, pb = (POSES[p] if isinstance(p, str) else p for p in (a, b))
    return {j: (pa[j][0] + (pb[j][0] - pa[j][0]) * t, pa[j][1] + (pb[j][1] - pa[j][1]) * t) for j in pa}


def _loop(cx: float, cy: float, r: float, start: float, n: int) -> Stroke:
    return [[cx + r * math.cos(math.radians(start) + 2 * math.pi * i / n), cy + r * math.sin(math.radians(start) + 2 * math.pi * i / n)]
            for i in range(n + 1)]


def figure(pose: str | dict = "stand", head: float = 16, simple: bool = False, legs: bool = True) -> list[tuple]:
    """A person in a pose, as [(role, stroke)]: the legs (foot, knee, hip, knee, foot), the spine running into the
    head (role 1, the accent: a loop that starts where the neck meets it) and the arms (hand, elbow, shoulder,
    elbow, hand). simple: no elbows or knees and a rougher head, for a small figure in a crowd. legs=False
    leaves them out (a figure half out of a hole)."""
    p = POSES[pose] if isinstance(pose, str) else pose
    pt = lambda j: [p[j][0], p[j][1]]
    toward = math.degrees(math.atan2(p["neck"][1] - p["head"][1], p["neck"][0] - p["head"][0]))
    skull = _loop(p["head"][0], p["head"][1], head, toward, 4 if simple else 6)
    out = []
    if legs:
        out.append((0, [pt("lf"), pt("hip"), pt("rf")] if simple else [pt("lf"), pt("lk"), pt("hip"), pt("rk"), pt("rf")]))
    bent = abs((p["neck"][0] - p["hip"][0]) * (p["back"][1] - p["hip"][1]) - (p["neck"][1] - p["hip"][1]) * (p["back"][0] - p["hip"][0])) > 1
    out.append((0, [pt("hip"), pt("back"), pt("neck")] if bent and not simple else [pt("hip"), pt("neck")]))
    out.append((1, skull))
    out.append((0, [pt("lh"), pt("neck"), pt("rh")] if simple else [pt("lh"), pt("le"), pt("neck"), pt("re"), pt("rh")]))
    return out


def place(parts: list[tuple], scale: float = 1.0, dx: float = 0, dy: float = 0, mirror: bool = False) -> list[tuple]:
    """Parts scaled about the origin, flipped left to right if asked, then moved."""
    s = -scale if mirror else scale
    return [(role, [[x * s + dx, y * scale + dy] for x, y in stroke]) for role, stroke in parts]


# --- a camera -----------------------------------------------------------------------------------------------------

def project(p, yaw: float = 0, pitch: float = 0, dist: float = 420, zoom: float = 1.0) -> list:
    """A point in space (x right, y up, z away from you) seen by a camera `dist` in front of the origin after the
    scene is turned `yaw` degrees about the vertical and tipped `pitch` degrees towards you: nearer is bigger."""
    x, y, z = p
    cy, sy, cp, sp = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    x, z = x * cy + z * sy, -x * sy + z * cy
    y, z = y * cp - z * sp, y * sp + z * cp
    k = zoom * dist / max(40.0, dist + z)
    return [x * k, y * k]


def seen(strokes3: list[list], **camera) -> list[Stroke]:
    return [[project(p, **camera) for p in stroke] for stroke in strokes3]


def box(w: float = 80, h: float = 80, d: float = 80) -> list[list]:
    """A wireframe box about the origin (half sizes), in four strokes: the floor and the ceiling as loops joined
    by one post, then the other three posts."""
    c = lambda sx, sy, sz: [sx * w, sy * h, sz * d]
    ring = lambda sy: [c(-1, sy, -1), c(1, sy, -1), c(1, sy, 1), c(-1, sy, 1), c(-1, sy, -1)]
    return [ring(-1) + ring(1), [c(1, -1, -1), c(1, 1, -1)], [c(1, -1, 1), c(1, 1, 1)], [c(-1, -1, 1), c(-1, 1, 1)]]


def stand_up(parts: list[tuple], z: float = 0, x: float = 0, turn: float = 0) -> list[tuple]:
    """A flat drawing stood up in space as a cut-out at depth z, moved x sideways and turned `turn` degrees about
    its own vertical (a figure on a turntable): [(role, [[x, y, z], ...])], for `seen_parts`."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [(role, [[px * c + x, py, z + px * s] for px, py in stroke]) for role, stroke in parts]


def seen_parts(parts3: list[tuple], **camera) -> list[tuple]:
    return [(role, [project(p, **camera) for p in stroke]) for role, stroke in parts3]


def tunnel(k: float = 0, rings: int = 4, sides: int = 4, size: float = 96, gap: float = 150, sway: float = 0, **camera) -> list[Stroke]:
    """A tunnel of `rings` frames receding from you, seen from inside; k (0..1) is how far the camera has flown
    towards the next frame, so stepping k through 0, 0.25, 0.5, 0.75 flies down it and loops. sway bends the far
    end sideways (the tunnel turns a corner)."""
    out = []
    for i in range(rings):
        z = (i - k) * gap
        if z < -gap * 0.6:
            continue
        bend = sway * (z / gap) ** 2 / max(1, rings)
        corner = lambda j: [bend + size * math.cos(math.pi / 4 + 2 * math.pi * j / sides) * 1.414, size * math.sin(math.pi / 4 + 2 * math.pi * j / sides) * 1.414, z]
        out.append([project(corner(j), dist=camera.get("dist", 200)) for j in range(sides + 1)])
    return out


def floor(depth: int = 3, across: int = 4, width: float = 150, y: float = -60, far: float = 260, **camera) -> list[Stroke]:
    """A dance floor in perspective: `depth` lines across it and `across` lines running away from you."""
    cam = {"pitch": 0, "dist": 300, **camera}
    rows = [[project([-width, y, far * i / max(1, depth - 1)], **cam), project([width, y, far * i / max(1, depth - 1)], **cam)] for i in range(depth)]
    cols = [[project([-width + 2 * width * j / (across - 1), y, 0], **cam), project([-width + 2 * width * j / (across - 1), y, far], **cam)]
            for j in range(across)]
    return rows + cols


# --- lettering as part of the picture (these work on points: [x, y, colour, control]) --------------------------------

def ride(points: list[list[int]], amp: float = 30, period: float = 260, phase: float = 0) -> list[list[int]]:
    """Letters riding a wave: every point lifted by a sine of where it is across the wall."""
    return [[p[0], round(p[1] + amp * math.sin(2 * math.pi * p[0] / period + phase)), p[2], p[3]] for p in points]


def bend(points: list[list[int]], radius: float = 240, y: float = 0) -> list[list[int]]:
    """A line of lettering bent over an arc of `radius` (text on a path: round a speaker, over a sun); its
    middle stays where it was, lifted by y."""
    out = []
    for p in points:
        a, r = math.pi / 2 - p[0] / radius, radius + p[1]
        out.append([round(r * math.cos(a)), round(r * math.sin(a) - radius + y), p[2], p[3]])
    return out


def scatter(points: list[list[int]], size: float = 26, spread: float = 1.25, most: int = 10) -> list[list[int]]:
    """A drawing broken into sparkles: one four-pointed spark where each of its strokes was (pushed out from the
    middle by `spread`), in that stroke's colour. Send it a beat after the drawing and the drawing bursts. most: how many
    sparks at most (five points each), taken evenly from the strokes."""
    strokes, out = [], []
    for p in points:
        if not p[2] or not strokes:
            strokes.append([])
        strokes[-1].append(p)
    strokes = [s for s in strokes if any(p[2] for p in s)]
    strokes = [strokes[round(i * (len(strokes) - 1) / max(1, most - 1))] for i in range(min(most, len(strokes)))]
    for stroke in strokes:
        lit = [p for p in stroke if p[2]] or stroke
        cx, cy, color = sum(p[0] for p in lit) / len(lit) * spread, sum(p[1] for p in lit) / len(lit) * spread, lit[-1][2]
        star = [[cx + (size if i % 2 == 0 else size * 0.28) * math.cos(math.pi / 4 * i + math.pi / 2),
                 cy + (size if i % 2 == 0 else size * 0.28) * math.sin(math.pi / 4 * i + math.pi / 2)] for i in range(0, 9, 2)]
        out += [[round(x), round(y), color if i else 0, 0] for i, (x, y) in enumerate(star)]
    return out
