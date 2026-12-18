"""Wayfinding signage that plays every now and then: the "draw yourself" board and the take-home chips.

Two things to point at, so two visual languages (guests must never confuse them):
  * the BOARD is cyan and white, drawn by a yellow pencil: scribbles, a doodled face, chevrons;
  * the CHIP is a green disc with gold lettering, and its way out is a door: exit-sign green, a walking figure.

Where things are and every word said come from shows/settings.py (overridden in settings_local.py); nothing
here names a place. A side of "none" drops the arrows and keeps the reminder. settings.MIRROR_X is honoured in
exactly one place, side_sign().

Like everything else in the show, a signage scene is a short run of Steps (shows/brand.py) with an arc. Motion is
the projector's own (a coin flip, a spin, a shiver, a wave), or a few small
frames a beat apart (a sheet of light stepping across the wall, a face being drawn, a door opening, a chip rolling).
SCENES maps name -> (builder, energy, family); shows/night.py decides when each family plays.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from lightelf import art
from shows import brand, settings
from shows.brand import Step, dark
from shows.nye_countdown import fine_words, pts, words

EDGE = 320            # the furthest out anything is drawn
BOARD, BOARD_HI, PENCIL = "cyan", "white", "yellow"       # the board's colours
CHIP, GOLD, WAY = "green", "yellow", "green"              # the chip's colours


@dataclass
class Ctx:
    """What a builder may want to know: the phase palette (unused so far: signage keeps its own colours so it
    reads as signage) and the night time in seconds relative to midnight."""
    palette: str = "ice"
    t: float = -3 * 3600.0


# --- settings: sides and words ----------------------------------------------------------------

def side_sign(side: str) -> int:
    """+1 = draw pointing to +x, -1 = to -x, 0 = no arrow. The one place a mirrored projector is corrected."""
    sign = {"right": 1, "left": -1}.get(str(side).lower(), 0)
    return -sign if settings.MIRROR_X else sign


def board_sign() -> int:
    return side_sign(settings.DRAW_BOARD_SIDE)


def chip_heading() -> str:
    """'right' / 'left' as drawn on the wall, 'behind', or '' for no arrow."""
    side = str(settings.CHIP_SIDE).lower()
    sign = side_sign(side)
    return "right" if sign > 0 else "left" if sign < 0 else "behind" if side == "behind" else ""


def wrap(text: str, width: int = 13) -> list[str]:
    """Break a line into the fewest lines of at most `width` letters, as even in length as possible."""
    tokens = text.split()
    if not tokens:
        return []
    best: list[str] | None = None

    def walk(i: int, lines: list[str]) -> None:
        nonlocal best
        if i == len(tokens):
            score = (len(lines), max(map(len, lines)) - min(map(len, lines)))
            if best is None or score < (len(best), max(map(len, best)) - min(map(len, best))):
                best = list(lines)
            return
        if lines and len(lines[-1]) + 1 + len(tokens[i]) <= width:
            walk(i + 1, lines[:-1] + [lines[-1] + " " + tokens[i]])
        walk(i + 1, lines + [tokens[i]])

    walk(0, [])
    return best or []


def say(key: str, ctx: Ctx | None = None) -> list[str]:
    """The lines of one message, with the places and the time filled in, in capitals, wrapped to fit a frame.
    A message that needs a location the host has not given comes back empty."""
    from shows import night
    value = settings.SIGNAGE_TEXT[key]
    lines = [value] if isinstance(value, str) else list(value)
    hours = max(1, round(-(ctx.t if ctx else -3 * 3600) / 3600))
    year = night.EVENT_MIDNIGHT.year
    fill = {"board": settings.DRAW_BOARD_LOCATION.strip(), "chips": settings.CHIP_LOCATION.strip(),
            "hours": f"{hours} HOUR" + ("S" if hours != 1 else ""), "old": str(year - 1), "new": str(year)}
    out: list[str] = []
    for line in lines:
        if any("{" + k + "}" in line and not v for k, v in fill.items()):
            return []
        out += wrap(line.format(**fill).upper())
    return out


def pairs(lines: list[str]) -> list[list[str]]:
    """Lines grouped into frames, from the end (so the place stays together under its chevrons): two to a frame
    while they total at most 20 letters, which is what stays legible; otherwise a frame each."""
    out: list[list[str]] = []
    for line in reversed(lines):
        if out and len(out[0]) == 1 and len(out[0][0]) + len(line) <= 20:
            out[0].insert(0, line)
        else:
            out.insert(0, [line])
    return out


# --- type -------------------------------------------------------------------------------------

def line(text: str, color: str, height: float, y: float, budget: int):
    """One line of single-stroke capitals, simplified by shape (as the credits' lettering is) when it has to
    shed points: thinning every n-th point bends letters, dropping the least-needed corner does not."""
    plain = words(text, color, height, y=y)
    return plain if len(plain) <= budget else fine_words(text, color, height, "Futural", budget, y=y)


def big(word: str, color: str):
    """One line as large as it goes (kinetic type: a line a beat). About a dozen points a letter: fewer and the
    thinning starts to eat the curves of digits."""
    return line(word, color, 230 if len(word) <= 4 else 170, 0, min(150, 24 + 12 * len(word)))


def stack(lines: list[str], colors=("white", "cyan"), top: float = 100, gap: float = 205, height: float = 140,
          budget: int = 156):
    """One or two centred lines sharing a frame's points by letter count."""
    if len(lines) == 1:
        return line(lines[0], colors[0], 170, top - gap / 2, budget)
    total = sum(len(x) for x in lines)
    return art.combine(*[line(text, colors[i % len(colors)], height, top - gap * i,
                              max(30, round(budget * len(text) / total)))
                         for i, text in enumerate(lines)], budget=budget)


# --- arrows -----------------------------------------------------------------------------------

def chevron(x: float, y: float, sign: int, h: float = 70) -> list:
    """One '>' (sign +1) or '<' with its point at x."""
    return [[x - sign * h * 0.6, y + h], [x, y], [x - sign * h * 0.6, y - h]]


def chevrons(sign: int, lit: int = 3, count: int = 3, y: float = 0, h: float = 70, spacing: float = 120,
             color: str = BOARD, lead: str = BOARD_HI):
    """A row of chevrons pointing at the board; `lit` of them drawn, the one nearest the board in white.
    Sent with 1, 2, 3 lit a beat apart they march."""
    xs = [sign * spacing * (i - (count - 1) / 2) + sign * h * 0.3 for i in range(count)]
    parts = [pts([chevron(x, y, sign, h)], lead if i == lit - 1 else color, steps=3) for i, x in enumerate(xs[:lit])]
    return art.combine(*parts)


def arrow(heading: str, cx: float = 0, cy: float = 0, size: float = 150, color: str = GOLD):
    """A bold signage arrow: 'right', 'left', 'ahead' (up) or 'behind' (a U-turn)."""
    s = size
    if heading == "behind":
        hook = [[-s * 0.45, -s], [-s * 0.45, s * 0.3]] + \
               [[s * 0.45 * math.cos(math.radians(a)), s * 0.3 + s * 0.45 * math.sin(math.radians(a))]
                for a in range(150, -1, -30)] + [[s * 0.45, -s * 0.55]]
        head = [[s * 0.1, -s * 0.3], [s * 0.45, -s * 0.75], [s * 0.8, -s * 0.3]]
        strokes = [hook, head]
    else:
        strokes = [[[-s, 0], [s, 0]], [[s * 0.35, s * 0.6], [s, 0], [s * 0.35, -s * 0.6]]]
        turn = {"right": 0, "ahead": 90, "left": 180}[heading]
        c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        strokes = [[[x * c - y * d, x * d + y * c] for x, y in stroke] for stroke in strokes]
    return pts([[[cx + x, cy + y] for x, y in stroke] for stroke in strokes], color, steps=3)


def pointed(lines: list[str], sign: int, colors=("white", "cyan"), arrows=None, budget: int = 156):
    """Up to two lines over a row of chevrons (no chevrons when sign is 0: the lines take the frame)."""
    if not sign:
        return stack(lines, colors, budget=budget)
    arrows = chevrons(sign, y=-225, h=62) if arrows is None else arrows
    text = stack(lines, colors, top=215 if len(lines) > 1 else 110, gap=185, height=125, budget=budget - len(arrows))
    return art.combine(text, arrows)


# --- the board's language: a pencil, a doodle ----------------------------------------------------

def pencil(x: float, y: float, sign: int = 1, length: float = 120, color: str = PENCIL):
    """A pencil with its point on (x, y), leaning away from the line it has just drawn."""
    a = math.radians(55 if sign >= 0 else 125)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy * 14, ux * 14
    at = lambda d, side: [x + ux * d + nx * side, y + uy * d + ny * side]
    body = [[x, y], at(30, 1), at(length, 1), at(length, -1), at(30, -1), [x, y]]
    return pts([body, [at(30, 1), at(30, -1)]], color, steps=2)


def _wobble(radius: float, cx: float, cy: float, squash: float = 1.12, segments: int = 18, start: float = 100):
    """A circle drawn by hand: not quite round, and it overshoots its own start."""
    out = []
    for i in range(segments + 2):
        a = math.radians(start + 360 * i / segments)
        r = radius * (1 + 0.05 * math.sin(3 * a + 1) + 0.012 * i / segments * 4)
        out.append([cx + r * math.cos(a), cy + r * squash * math.sin(a)])
    return out


def portrait_strokes(cx: float = 0, cy: float = 0, s: float = 1.0, wink: bool = False) -> list[tuple[str, list]]:
    """A doodled self-portrait, in the order a hand would draw it: head, eyes, smile, hair, a party hat."""
    p = lambda x, y: [cx + x * s, cy + y * s]
    head = _wobble(150 * s, cx, cy - 30 * s)
    left = [p(-70, 0), p(-40, 0)] if wink else [p(*q) for q in ((-70, 12), (-55, 30), (-40, 12), (-55, -4), (-70, 12))]
    right = [p(*q) for q in ((40, 12), (55, 30), (70, 12), (55, -4), (40, 12))]
    smile = [p(-75 + 150 * i / 6, -85 - 42 * math.sin(math.pi * i / 6)) for i in range(7)]
    hair = [p(-150 + 300 * i / 10, 95 + (48 if i % 2 else 0) + 30 * math.sin(math.pi * i / 10)) for i in range(11)]
    hat = [p(-60, 165), p(25, 300), p(95, 150)]
    return [(BOARD_HI, head), (BOARD, left), (BOARD, right), (BOARD_HI, smile), (BOARD, hair), (PENCIL, hat)]


def portrait(stage: int = 6, cx: float = 0, cy: float = 0, s: float = 1.0, with_pencil: bool = False,
             wink: bool = False, budget: int = art.DRAW_POINT_BUDGET):
    """The first `stage` strokes of the portrait (6 = all), optionally with the pencil on the end of the line."""
    strokes = portrait_strokes(cx, cy, s, wink)[:stage]
    parts = [pts([stroke], color, steps=2) for color, stroke in strokes]
    if with_pencil and strokes:
        tip = strokes[-1][1][-1]
        parts.append(pencil(tip[0], tip[1], 1 if tip[0] <= cx else -1, length=110 * max(s, 0.7)))
    return art.combine(*parts, budget=budget)


def scribble(turns: float = 5.5, radius: float = 250, color: str = BOARD, points: int = 110):
    """A ball of scribble in one stroke: it traces itself in as it arrives, like a pen finding its line."""
    stroke = []
    for i in range(points):
        u = i / (points - 1)
        a = 2 * math.pi * turns * u
        r = radius * (0.4 + 0.6 * abs(math.sin(1.37 * a + 0.7)))
        stroke.append([r * math.cos(a) * 1.1, r * math.sin(a) * 0.9])
    return pts([stroke], color, steps=2)


def easel(sign: int, x: float = 235, color: str = BOARD_HI, face: bool = True):
    """The board itself, standing at the edge of the wall nearest the real one, a small doodle already on it."""
    cx = (sign or 1) * x
    w, h = 82, 125
    frame_ = [[cx - w, -h + 30], [cx - w, h + 30], [cx + w, h + 30], [cx + w, -h + 30], [cx - w, -h + 30]]
    legs = [[[cx - w * 0.6, -h + 30], [cx - w, -h - 90]], [[cx + w * 0.6, -h + 30], [cx + w, -h - 90]]]
    parts = [pts([frame_], color, steps=3), pts(legs, color, steps=2)]
    if face:
        parts.append(portrait(4, cx, 40, 0.36, budget=40))
    return art.combine(*parts)


def sheet(x: float, color: str = BOARD):
    """A vertical line: in haze, a sheet of light standing in the room."""
    return pts([[[x, -EDGE], [x, EDGE]]], color, steps=4)


# --- the chip's language: a green disc, gold letters, a door ---------------------------------------

R_OUT, R_IN = 318, 236


def arc_text(message: str, color: str, radius: float, height: float, budget: int, bottom: bool = False):
    """Lettering round a ring: over the top reading clockwise, or (bottom) under it reading left to right,
    letters upright either way, as on a coin."""
    from lightelf.hershey import render_text_segments
    strokes = render_text_segments(message, "Futural", height=height)
    xs = [p[0] for s in strokes for p in s]
    ys = [p[1] for s in strokes for p in s]
    x0, width, y_mid = min(xs), (max(xs) - min(xs)) or 1.0, (max(ys) + min(ys)) / 2
    span = min(width / radius, math.radians(150))
    bent = []
    for stroke in strokes:
        out = []
        for x, y in stroke:
            u = (x - x0) / width - 0.5
            if bottom:
                a, r = -math.pi / 2 + u * span, radius - (y - y_mid)
            else:
                a, r = math.pi / 2 - u * span, radius + (y - y_mid)
            out.append([r * math.cos(a), r * math.sin(a)])
        bent.append(out)
    return pts(bent, color, budget=budget)


def palm(cx: float, cy: float, s: float = 1.0, color: str = CHIP, fronds: int = 5):
    """A palm in a few strokes: a leaning trunk and a crown of drooping fronds."""
    top = [cx + 14 * s, cy + 70 * s]
    trunk = [[cx, cy], [cx + 4 * s, cy + 36 * s], top]
    crown = []
    for i in range(fronds):
        a = math.radians(200 - 220 * i / (fronds - 1))
        reach = 58 * s
        crown.append([top, [top[0] + reach * 0.6 * math.cos(a), top[1] + reach * 0.6 * math.sin(a) + 14 * s],
                      [top[0] + reach * math.cos(a), top[1] + reach * math.sin(a) - 6 * s]])
    return art.combine(pts([trunk], color, steps=2), pts(crown, color, steps=2))


def palm_crown(cx: float, cy: float, s: float = 1.0, color: str = CHIP):
    """Just the fronds: the crown that sits on top of the mark in the middle of the chip."""
    fan = []
    for mid, tip in (((58, 40), (116, -8)), ((40, 70), (92, 56)), ((12, 72), (34, 104))):   # each arches, then droops
        for f in (-1, 1):
            fan.append([[cx, cy], [cx + f * mid[0] * s, cy + mid[1] * s], [cx + f * tip[0] * s, cy + tip[1] * s]])
    return pts(fan, color, steps=2)


def rings(color: str = CHIP, outer: int = 22, inner: int = 18):
    return art.combine(pts([art.circle(R_OUT, segments=outer)], color), pts([art.circle(R_IN, segments=inner)], color))


def chip_front(mark: str = "white"):
    """The face of the chip: the band, and in the middle the palm crown on top of the mark."""
    return art.combine(rings(), brand.knot(mark, size=265, y=-55, budget=60), palm_crown(0, 95, 1.0))


def chip_lettered(color: str = GOLD):
    """The band's lettering: the party name over the top, the year round the bottom, a palm either side."""
    name = settings.PARTY_NAME.split()
    while len(name) > 1 and len(" ".join(name)) > 14:      # the band holds about 14 legible letters
        name = name[:-1]
    mid = (R_OUT + R_IN) / 2
    band = settings.CHIP_BAND.split()
    while True:   # lettering has a floor of points (every stroke's ends): shed the palms, then words, to fit a frame
        parts = [pts([art.circle(R_IN, segments=20)], CHIP), arc_text(" ".join(name), color, mid + 6, 50, 74)]
        if band:
            parts.append(arc_text(" ".join(band), color, mid + 4, 46, 40, bottom=True))
        palms = [palm(f * mid - 8, -40, 0.62, "white", fronds=3) for f in (-1, 1)]
        for extra in (palms, []):
            if sum(map(len, parts + extra)) <= art.DRAW_POINT_BUDGET:
                return art.combine(*parts, *extra)
        if band:
            band = band[:-1]
        elif len(name) > 1:
            name = name[:-1]
        else:
            return art.combine(*parts, budget=158)


def chip_back(code: str | None = None, color: str = "white"):
    """The other side: a band of shark-fin teeth, and in the middle the guest's own code."""
    teeth = []
    for i in range(14):
        a = math.radians(90 + 360 * i / 14)
        half = math.radians(9)
        root = lambda da: [(R_IN + 8) * math.cos(a + da), (R_IN + 8) * math.sin(a + da)]
        teeth.append([root(-half), [(R_OUT - 12) * math.cos(a + half * 1.5), (R_OUT - 12) * math.sin(a + half * 1.5)], root(half)])
    return art.combine(pts([art.circle(R_OUT, segments=24)], CHIP), pts(teeth, CHIP, steps=2),
                       words(code or settings.CHIP_CODE, color, 150, budget=44, y=0))


def chip_small(cx: float = 0, cy: float = 0, r: float = 70, turn: float = 0, color: str = CHIP, mark: str = GOLD):
    """The chip from across the room: a ring with a three-spoke knot, `turn` degrees round (it rolls)."""
    spokes = art.polygon(r * 0.62, 3, cx=cx, cy=cy, rotate_deg=90 - turn)
    return art.combine(pts([art.circle(r, cx=cx, cy=cy, segments=12, start_deg=90 - turn)], color),
                       pts([spokes], mark, steps=2))


def door(open_: float = 0.0, cx: float = 0, w: float = 105, h: float = 200, hinge: int = -1, color: str = WAY,
         glow: bool = False):
    """A doorway, its door `open_` of the way open (0 shut, 1 flat against the wall); glow = light on the floor."""
    left, right, bottom, top = cx - w, cx + w, -h, h
    frame_ = [[left, bottom], [left, top], [right, top], [right, bottom]]
    hx = left if hinge < 0 else right
    reach = 2 * w * (1 - open_) * 0.96 + 14
    ex = hx + reach * (1 if hinge < 0 else -1)
    skew = 46 * math.sin(math.pi * min(open_, 0.999)) + 26 * open_
    leaf = [[hx, bottom], [ex, bottom - skew], [ex, top + skew * 0.4], [hx, top]]
    parts = [pts([frame_], color, steps=3), pts([leaf], "white" if open_ else color, steps=3)]
    if open_ < 0.2:
        parts.append(pts([[[ex - 26 * (1 if hinge < 0 else -1), -10], [ex - 26 * (1 if hinge < 0 else -1), 10]]], GOLD))
    if glow:
        spread = max(10, min(70, 335 - max(abs(left), abs(right))))
        parts.append(pts([[[left, bottom], [left - spread, bottom - 110]], [[right, bottom], [right + spread, bottom - 110]]], GOLD))
    return art.combine(*parts)


def walker(cx: float, stride: int, sign: int = 1, color: str = WAY, s: float = 1.0):
    """The figure from an exit sign, mid-stride, heading the way of `sign`; stride 0/1 are the two halves of a step."""
    f = sign or 1
    p = lambda x, y: [cx + f * x * s, y * s]
    head = art.circle(30 * s, cx=cx + f * 26 * s, cy=150 * s, segments=8)
    body = [p(18, 112), p(-8, 10)]
    if stride % 2 == 0:
        arms = [p(-62, 55), p(-10, 100), p(18, 112), p(62, 78), p(98, 100)]
        legs = [p(-100, -110), p(-50, -60), p(-8, 10), p(52, -50), p(60, -140)]
    else:
        arms = [p(-30, 30), p(-8, 100), p(18, 112), p(40, 50), p(70, 30)]
        legs = [p(-30, -140), p(-22, -60), p(-8, 10), p(22, -62), p(-6, -140)]
    return art.combine(pts([head], color), pts([body, arms, legs], color, steps=2))


def route_map(route: list, color: str = WAY, end: str = GOLD):
    """The way to the chips as a tube-map line: it starts at the bottom facing the wall, turns as the route
    turns, and ends on a chip. Drawn with plenty of points on purpose, so it traces itself in like a pen."""
    heading, pos = 90, (0.0, 0.0)
    path = [pos, (0.0, 0.6)]
    pos = path[-1]
    for turn, _ in route:
        heading += {"right": -90, "left": 90}.get(turn, 0)
        pos = (pos[0] + math.cos(math.radians(heading)), pos[1] + math.sin(math.radians(heading)))
        path.append(pos)
    xs, ys = [p[0] for p in path], [p[1] for p in path]
    k = min(520 / max(max(xs) - min(xs), 1e-6), 380 / max(max(ys) - min(ys), 1e-6))
    mx, my = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    line = [[(x - mx) * k, (y - my) * k] for x, y in path]
    stops = [art.polygon(13, 4, cx=x, cy=y) for x, y in line[1:-1]]
    ex, ey = line[-1]
    return art.combine(pts([line], color, steps=9, budget=96), pts(stops, "white", steps=2),
                       pts([art.circle(36, cx=line[0][0], cy=line[0][1] - 36, segments=3, start_deg=90)], "white"),
                       chip_small(ex, ey, 58, color=end, mark="white"))


def route_beat(turn: str, caption: str, index: int, total: int):
    """One instruction of the route, like a sign in a station: a bold arrow, the words, and where you are in it."""
    heading = turn if turn in ("left", "right", "ahead") else "ahead"
    if settings.MIRROR_X and heading in ("left", "right"):
        heading = "left" if heading == "right" else "right"
    lines = wrap(caption.upper(), 11)[:2]
    text = stack(lines, ("white", "white"), top=-70 if len(lines) > 1 else -150, gap=140, height=105, budget=104)
    dots = [art.polygon(15 if i == index else 5, 4, cx=(i - (total - 1) / 2) * 60, cy=-300) for i in range(total)]
    return art.combine(arrow(heading, cy=185, size=120), text, pts(dots, WAY, steps=2))


# --- motion ---------------------------------------------------------------------------------------

M = {
    "still": None,
    "coin": {8: 160}, "coin_slow": {8: 138}, "coin_fast": {8: 215},
    "zoom": {7: 170, 8: 170},
    "wave": {11: 75}, "shake": {11: 230},     # shake: short words only; it tears a long line apart
    "shiver": {11: 140},
    # Webcam-checked for this module (docs/FINDINGS.md 4): cnf 6 turns a frame in its own plane (128-191 clockwise,
    # 192-255 anticlockwise) and cnf 5 at ~30 makes it grow from a point, over and over. A horizontal scroll (cnf 9)
    # is a carousel: the frame comes back mirrored, so an arrow would point the wrong way half the time. Arrows
    # therefore march as three small frames a beat apart, never by scrolling.
    "roll_cw": {6: 150}, "roll_ccw": {6: 220}, "spin": {6: 170},
    "grow": {5: 30}, "pulse": {5: 110},
}


def _s(label: str, points, motion: str = "still", hold: float = 3.0) -> Step:
    return Step(label, points, M[motion], hold)


def _beats(lines: list[str], colors, hold: float = 1.1, last: float | None = None, label: str = "") -> list[Step]:
    """Kinetic type: one line a beat, as large as it goes; the last one stays a little longer."""
    out = []
    for i, line in enumerate(lines):
        end = i == len(lines) - 1
        out.append(_s(f"{label}{line}", big(line, colors[i % len(colors)]), "still", (last or hold * 1.8) if end else hold))
    return out


def _march(sign: int, lines: list[str], colors, label: str, hold: float = 5.0, arrows_color=(BOARD, BOARD_HI)) -> list[Step]:
    """Chevrons march across the whole wall towards the place (one, two, three: tiny frames, so they land a beat
    apart with nothing redrawn in between), then the words settle over a row of them."""
    if not sign:
        return [_s(label, stack(lines, colors), "still", hold)]
    run = [_s(f"{label}: chevrons march ({lit}/3)",
              chevrons(sign, lit, h=165, spacing=200, color=arrows_color[0], lead=arrows_color[1]), hold=0.3)
           for lit in (1, 2, 3)]
    words_ = pointed(lines, sign, colors, chevrons(sign, y=-225, h=62, color=arrows_color[0], lead=arrows_color[1]))
    return [*run, _s(f"{label}, over the chevrons", words_, hold=hold)]


def _roll(sign: int, label: str = "Chip") -> list[Step]:
    """A small chip rolls along the floor: towards the place (it turns the way it travels), or with no direction
    in from the side to the middle. Four small frames, each one turning by itself."""
    xs = (-250, -150, -50, 50, 150, 250) if sign else (-250, -190, -125, -60, 0)
    f, r = sign or 1, 78
    # (the projector's own rotation turns the whole frame about the middle of the wall, so a chip that is
    # anywhere else is turned here, by as much as it has rolled)
    return [_s(f"{label}: a small chip rolls {'towards the place' if sign else 'in'} ({n + 1}/{len(xs)})",
               art.combine(chip_small(f * x, -150, r, turn=f * math.degrees((x - xs[0]) / r)),
                           pts([[[-EDGE, -236], [EDGE, -236]]], "white", steps=3)), hold=0.5) for n, x in enumerate(xs)]


def _where(key: str, sign: int, colors, ctx: Ctx, label: str, arrows_color=(BOARD, BOARD_HI), march: bool = False) -> list[Step]:
    """The location, if the host gave one: a line or two a frame, a row of chevrons under the last.
    march=True sends the big chevrons across first (for a scene that has not marched yet)."""
    groups = pairs(say(key, ctx))
    out = []
    for n, group in enumerate(groups):
        name = f"{label}: {' '.join(group)}"
        if n < len(groups) - 1:
            out.append(_s(name, stack(group, colors), hold=1.8))
        elif march:
            out += _march(sign, group, colors, name, 5.0, arrows_color)
        else:
            row = chevrons(sign, y=-225, h=62, color=arrows_color[0], lead=arrows_color[1]) if sign else None
            out.append(_s(name + (", over the chevrons" if sign else ""), pointed(group, sign, colors, row), hold=5.0))
    return out


# --- the board: scenes ---------------------------------------------------------------------------

def draw_ask(ctx: Ctx) -> list[Step]:
    """The question, a line a beat, the last one shaking; then the answer with chevrons marching to the board."""
    sign = board_sign()
    ask = say("draw_ask", ctx)
    beats = _beats(ask[:-1], (BOARD_HI, BOARD), 1.0, label="Board: ")
    return [dark(1.5), *beats, _s(f"Board: {ask[-1]} (shaking)", big(ask[-1], PENCIL), "shake", 2.6),
            *_march(sign, say("draw_go", ctx), (BOARD_HI, BOARD), "Board: try it out"),
            *_where("draw_where", sign, (BOARD_HI, BOARD), ctx, "Board")]


def draw_portrait(ctx: Ctx) -> list[Step]:
    """A face draws itself, the pencil on the end of the line; it winks; then it is your turn."""
    sign = board_sign()
    names = ["a head", "an eye", "two eyes", "a smile", "hair", "a party hat"]
    build = [_s(f"Portrait: the pencil draws {names[n - 1]}", portrait(n, cy=-40, with_pencil=True), hold=0.95)
             for n in (1, 3, 4, 5, 6)]
    return [dark(1.5), *build,
            _s("Portrait: finished, pencil down", portrait(cy=-40), hold=1.6),
            _s("Portrait: it winks", portrait(cy=-40, wink=True), hold=0.6),
            _s("Portrait: a slow wave through it", portrait(cy=-40), "wave", 5),
            *_march(sign, say("draw_turn", ctx), (BOARD_HI, BOARD), "Board: your turn"),
            *_where("draw_where", sign, (BOARD_HI, BOARD), ctx, "Board")]


def draw_beam(ctx: Ctx) -> list[Step]:
    """For the haze: a sheet of light walks across the room to the board's side and lands on it."""
    sign = board_sign() or 1
    xs = [-300, -200, -90, 30, 150, 250, 310]
    sweep = [_s(f"Board: a sheet of light steps across ({n + 1}/{len(xs)})", sheet(sign * x), hold=0.42)
             for n, x in enumerate(xs)]
    title = art.shift(stack(say("draw_title", ctx), (BOARD_HI, BOARD), budget=78), dx=-sign * 105, scale=0.66)
    return [dark(1.5), *sweep,
            _s("Board: the sheet lands and flashes white", sheet(sign * 310, BOARD_HI), hold=0.5),
            _s("Board: the board appears where it landed", easel(sign, face=False), hold=1.0),
            _s("Board: a doodle appears on it", easel(sign), hold=1.6),
            _s("Board: DRAW YOURSELF beside it", art.combine(title, easel(sign)), hold=6),
            *(_where("draw_where", board_sign(), (BOARD_HI, BOARD), ctx, "Board")
              or _march(board_sign(), say("draw_go", ctx), (BOARD_HI, BOARD), "Board: try it out"))]


def draw_hours(ctx: Ctx) -> list[Step]:
    """Before midnight: the hours left to draw this year's you. After: new year, new face."""
    sign = board_sign()
    lines = say("draw_hours" if ctx.t < 0 else "draw_new", ctx)
    face = art.shift(portrait(5, budget=70), dy=-20, scale=0.8)
    return [dark(1.5), *_beats(lines, (PENCIL, BOARD_HI, BOARD), 1.3, label="Board: "),
            _s("Board: a scribble, turning", scribble(), "spin", 2.8),
            _s("Board: ...and becomes a face", face, hold=1.8),
            _s("Board: the face, turning", face, "coin_slow", 4),
            *_march(sign, say("draw_title", ctx), (BOARD_HI, BOARD), "Board: draw yourself"),
            *_where("draw_where", sign, (BOARD_HI, BOARD), ctx, "Board")]


def draw_frame(ctx: Ctx) -> list[Step]:
    """An empty picture frame asks YOU?; a scribble fills it and turns into a face; the frame points the way."""
    sign = board_sign()
    box = lambda: pts([[[-215, -285], [-215, 285], [215, 285], [215, -285], [-215, -285]]], BOARD_HI, steps=4)
    you = art.shift(words(say("draw_you", ctx)[0], PENCIL, 150, budget=60), scale=0.5)
    face = lambda **kw: art.combine(box(), portrait(cy=-45, s=0.78, budget=120, **kw))
    return [dark(1.5), _s("Board: an empty frame", box(), hold=1.4),
            _s("Board: YOU? in the frame", art.combine(box(), you), "still", 2.2),
            _s("Board: a scribble fills the frame", art.combine(box(), art.shift(scribble(points=90), scale=0.62)), hold=1.6),
            _s("Board: the scribble is a face", face(), hold=1.8),
            _s("Board: it winks", face(wink=True), hold=0.6),
            _s("Board: the framed face, turning like a sign", face(), "coin_slow", 4.5),
            *_march(sign, say("draw_title", ctx), (BOARD_HI, BOARD), "Board: draw yourself"),
            *_where("draw_where", sign, (BOARD_HI, BOARD), ctx, "Board")]


# --- the chip: scenes ------------------------------------------------------------------------------

CHIP_TEXT = (GOLD, "white")
CHIP_ARROWS = (WAY, GOLD)


def _chip_way(ctx: Ctx, label: str = "Chip") -> list[Step]:
    """Where the chips are: the words (if the host gave a place) with the chip's own green chevrons, or for
    'behind' a U-turn arrow. No direction and no place = nothing."""
    heading = chip_heading()
    lines = say("chip_where", ctx)
    if not lines and not heading:
        return []
    if heading == "behind":
        text = stack((lines or say("chip_take", ctx))[-2:], CHIP_TEXT, top=-110, gap=140, height=100, budget=110)
        return [_s(f"{label}: behind you", art.combine(arrow("behind", cy=170, size=120), text), hold=6)]
    sign = {"right": 1, "left": -1}.get(heading, 0)
    if not lines:
        return _march(sign, say("chip_take", ctx), CHIP_TEXT, f"{label}: take yours home", 6, CHIP_ARROWS)
    return _where("chip_where", sign, CHIP_TEXT, ctx, label, CHIP_ARROWS, march=True)


def _chip_sign() -> int:
    return {"right": 1, "left": -1}.get(chip_heading(), 0)


def _flip(label: str = "Chip") -> list[Step]:
    """The chip, front to back: its face, a coin flip, a faster flip, the back with a code. (The band-lettering
    frame, chip_lettered, is left out: on the wall its palms read as crosses and the bottom line ran off the edge.)"""
    return [_s(f"{label}: the face traces in", chip_front(), hold=2.2),
            _s(f"{label}: coin flip", chip_front(), "coin", 3.5),
            _s(f"{label}: flips over, faster", rings(), "coin_fast", 1.6),
            _s(f"{label}: the back, a code in the middle", chip_back(), hold=2.6)]


def chip_flip(ctx: Ctx) -> list[Step]:
    """The chip itself, front and back, then whose it is and where it waits."""
    return [dark(1.5), *_flip(), *_beats(say("chip_name", ctx), CHIP_TEXT, 1.2, label="Chip: "),
            *_roll(_chip_sign()), *_chip_way(ctx)]


def chip_route(ctx: Ctx) -> list[Step]:
    """Station signage: the route a turn a beat, the whole line tracing itself in, the chip at the end of it."""
    route = [(str(turn).lower(), str(caption)) for turn, caption in settings.CHIP_ROUTE]
    if not route:
        return chip_flip(ctx)
    beats = [_s(f"Route {n + 1}/{len(route)}: {turn}, {caption}", route_beat(turn, caption, n, len(route)), hold=1.9)
             for n, (turn, caption) in enumerate(route)]
    shown = [(("left" if t == "right" else "right") if settings.MIRROR_X and t in ("left", "right") else t, c)
             for t, c in route]
    return [dark(1.5), *_beats(say("chip_ask", ctx), CHIP_TEXT, 1.1, label="Chip: "), *beats,
            _s("Route: the whole way, drawn like a tube line, a chip at the end", route_map(shown), hold=4.5),
            _s("Chip: the face", chip_front(), hold=1.6), _s("Chip: coin flip", chip_front(), "coin", 4),
            *_chip_way(ctx)]


def chip_door(ctx: Ctx) -> list[Step]:
    """A door opens, light falls out of it, and a chip rolls out towards you."""
    roll = [(0, -120, 46, 0), (-30, -150, 70, 70), (-10, -110, 110, 150)]
    return [dark(1.5), _s("Door: shut", door(0), hold=1.5), _s("Door: ajar", door(0.35), hold=0.6),
            _s("Door: open, light on the floor", door(0.85, glow=True), hold=1.0),
            *[_s(f"Door: a chip rolls out ({n + 1}/3)", art.combine(door(0.85), chip_small(x, y, r, turn)), hold=0.6)
              for n, (x, y, r, turn) in enumerate(roll)],
            _s("Chip: it rolls up to you, turning", chip_small(0, 0, 200), "roll_cw", 2.2),
            _s("Chip: it fills the wall", chip_front(), hold=1.6), _s("Chip: coin flip", chip_front(), "coin", 3.5),
            *_beats(say("chip_name", ctx), CHIP_TEXT, 1.2, label="Chip: "), *_chip_way(ctx)]


def chip_forgot(ctx: Ctx) -> list[Step]:
    """The gag: forgetting something? Dark. A very small chip, waiting. Then all of it."""
    lines = say("chip_forgot", ctx)
    return [dark(1.5), _s(f"Chip: {' '.join(lines)} (shaking)", stack(lines, ("white", GOLD)), "shiver", 3.2), dark(1.6),
            _s("Chip: a very small chip, waiting", chip_small(0, 0, 34), hold=1.6),
            _s("Chip: it grows, and grows again", chip_small(0, 0, 250), "grow", 3.2),
            _s("Chip: all of it", chip_front(), hold=1.5), _s("Chip: coin flip", chip_front(), "coin", 3.5),
            *_beats(say("chip_ask", ctx), CHIP_TEXT, 1.2, label="Chip: "), *_chip_way(ctx)]


def chip_exit(ctx: Ctx) -> list[Step]:
    """An exit sign that walks: the green figure strides to the door, the door opens on a chip."""
    sign = {"right": 1, "left": -1}.get(chip_heading(), 1)
    gate = lambda open_=0.0, **kw: door(open_, cx=sign * 232, w=78, h=190, hinge=-sign, **kw)
    walk = [_s(f"Exit: the figure walks to the door ({n + 1}/4)", art.combine(walker(sign * x, n, sign, s=0.9), gate()),
               hold=0.55) for n, x in enumerate((-240, -140, -40, 50))]
    lines = say("chip_leaving", ctx)
    return [dark(1.5), _s(f"Exit: {lines[0]}", big(lines[0], WAY), hold=1.4), *walk,
            _s("Exit: the door opens", gate(0.8, glow=True), hold=0.7),
            _s("Exit: a chip in the doorway", art.combine(gate(0.8), chip_small(sign * 232, -40, 52)), hold=1.4),
            *([_s(f"Chip: {' '.join(lines[1:])}", stack(lines[1:3], CHIP_TEXT), hold=2.6)] if lines[1:] else []),
            _s("Chip: coin flip", chip_front(), "coin", 3.5), *_chip_way(ctx)]


def chip_last_call(ctx: Ctx) -> list[Step]:
    """The end of the night: don't leave without it. Loud, then the chip, then the way."""
    lines = say("chip_last", ctx)
    return [dark(1.5), *_beats(lines, ("white", "white", GOLD), 1.0, label="Chip: "),
            _s("Chip: spinning fast", chip_front(GOLD), "coin_fast", 3.0), _s("Chip: stops dead", chip_front(), hold=1.4),
            *_roll(_chip_sign()),
            _s("Chip: the back, a code in the middle", chip_back(), hold=2.2),
            *_beats(say("chip_name", ctx), CHIP_TEXT, 1.2, label="Chip: "), *_chip_way(ctx)]


SCENES = {  # name -> (builder, energy, family)
    "draw_ask": (draw_ask, 3, "draw"),
    "draw_portrait": (draw_portrait, 2, "draw"),
    "draw_beam": (draw_beam, 2, "draw"),
    "draw_hours": (draw_hours, 3, "draw"),
    "draw_frame": (draw_frame, 2, "draw"),
    "chip_flip": (chip_flip, 2, "chip"),
    "chip_route": (chip_route, 2, "chip"),
    "chip_door": (chip_door, 2, "chip"),
    "chip_forgot": (chip_forgot, 3, "chip"),
    "chip_exit": (chip_exit, 2, "chip"),
    "chip_last_call": (chip_last_call, 3, "chip"),
}


def build(name: str, palette: str = "ice", t: float = -3 * 3600.0) -> list[Step]:
    return SCENES[name][0](Ctx(palette, t))


def seconds(steps: list[Step]) -> float:
    """Roughly how long a scene takes: its holds plus a little send time per step."""
    return sum(step.hold + 0.6 for step in steps)
