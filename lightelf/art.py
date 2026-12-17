"""Vector art -> projector point frames.

Projector space is -400..400 on both axes with +Y up. A frame is a list of
[x, y, color, blanking] records; color 0 marks a blanked travel point at the
start of each stroke. Colors: 1 red, 2 green, 3 blue, 4 yellow, 5 cyan,
6 purple, 7 white.
"""

from __future__ import annotations

import math

from .hershey import render_text_segments
from .protocol import segments_to_points

PROJECTOR_LIMIT = 340  # stay inside the drawable area (from lightelf_laser)
DRAW_POINT_BUDGET = 160  # transmission-safe frame size (from lightelf_laser)
COLORS = {"red": 1, "green": 2, "blue": 3, "yellow": 4, "cyan": 5, "purple": 6, "white": 7}

Stroke = list[list[float]]

# Projector-side motion for a drawn frame (F0 config block, "cnfValus").
# Field meanings confirmed on a type-0 unit by lightelf_laser: each index takes
# 0-127 = static offset/angle, 128-255 = continuous motion (higher = faster).
#   7 horizontal-axis spin, 8 vertical-axis spin (coin flip), 7+8 zoom pulse,
#   9 horizontal scroll, 10 vertical scroll, 11 barrel warp (1-255).
MOTION = {
    "none": {},
    "coin": {8: 190},          # vertical-axis spin: the coin flip
    "flip": {7: 190},          # horizontal-axis spin
    "zoom": {7: 170, 8: 170},  # uniform zoom in/out
    "scroll_x": {9: 170},
    "scroll_y": {10: 170},
    "warp": {11: 120},
}


def motion_cnf(name: str) -> list[int] | None:
    fields = MOTION[name]
    if not fields:
        return None
    cnf = [0] * 13
    for index, value in fields.items():
        cnf[index] = value
    return cnf


def spark(radius: float = 200, rays: int = 12, inner: float = 0.22, seed_lengths=None) -> list[Stroke]:
    """A Claude-style spark: one closed star outline with uneven ray lengths.

    Drawn as a single continuous stroke so the galvos never blank mid-shape.
    """
    lengths = seed_lengths or [1.0, 0.78, 0.92, 0.70, 0.98, 0.82, 0.88, 0.72, 1.0, 0.76, 0.90, 0.80]
    stroke: Stroke = []
    for i in range(rays):
        a_tip = math.pi / 2 - 2 * math.pi * i / rays
        a_valley = a_tip - math.pi / rays
        r_tip = radius * lengths[i % len(lengths)]
        stroke.append([r_tip * math.cos(a_tip), r_tip * math.sin(a_tip)])
        stroke.append([radius * inner * math.cos(a_valley), radius * inner * math.sin(a_valley)])
    stroke.append(stroke[0])
    return [stroke]


def text(message: str, *, height: float = 90, y: float = 0, font: str = "Futural") -> list[Stroke]:
    """Single-stroke Hershey text, auto-shrunk to fit the drawable area."""
    strokes = render_text_segments(message, font, height=height)
    xs = [p[0] for s in strokes for p in s]
    ys = [p[1] for s in strokes for p in s]
    span_x = max(abs(min(xs)), abs(max(xs))) or 1.0
    span_y = max(abs(min(ys)), abs(max(ys))) or 1.0
    fit = min(1.0, PROJECTOR_LIMIT / span_x, PROJECTOR_LIMIT / span_y)
    return [[[p[0] * fit, p[1] * fit + y] for p in s] for s in strokes]


def to_points(strokes: list[Stroke], color: int, *, steps: int = 3, budget: int = DRAW_POINT_BUDGET) -> list[list[int]]:
    return fit_point_budget(segments_to_points(strokes, color=color, steps_per_segment=steps), budget)


def svg_points(path: str, color: int, *, size: int = 560, y: int = 0, steps: int = 3,
               budget: int = DRAW_POINT_BUDGET) -> list[list[int]]:
    """SVG outlines -> one frame, recoloured, simplified to fit the point budget."""
    from . import svg

    segments = svg.transform_segments(svg.read_svg(path), size=size, y=y)
    segments = svg.prepare_laser_segments(segments, color_map={c: color for c in range(1, 8)})
    fitted = svg.fit_segments_to_point_budget(segments, max_points=budget,
                                              steps_per_segment=steps, initial_tolerance=1.0)
    return svg.drawing_to_points(fitted, steps_per_segment=steps)


def fit_point_budget(points: list[list[int]], budget: int) -> list[list[int]]:
    """Thin a frame to <= budget, keeping travel points and stroke ends.

    Same rule as lightelf_laser's coordinator._fit_point_budget.
    """
    count = len(points)
    if count <= budget:
        return points
    mandatory: set[int] = {0, count - 1}
    for index, point in enumerate(points):
        if int(point[2]) == 0:
            mandatory.add(index)
            if index > 0:
                mandatory.add(index - 1)
            if index + 1 < count:
                mandatory.add(index + 1)
    optional = [i for i in range(count) if i not in mandatory]
    keep = budget - len(mandatory)
    chosen = set(mandatory)
    if keep > 0:
        step = len(optional) / keep
        chosen |= {optional[int(k * step)] for k in range(keep)}
    return [points[i] for i in sorted(chosen)]


PREVIEW_RGB = {1: (255, 60, 40), 2: (40, 255, 80), 3: (60, 90, 255), 4: (255, 230, 40),
               5: (40, 240, 255), 6: (220, 60, 255), 7: (255, 255, 255)}


def preview_png(points: list[list[int]], path: str, size: int = 600) -> None:
    """Render a frame the way the galvos trace it (lit segments only)."""
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (size, size), (8, 8, 12))
    draw = ImageDraw.Draw(img)
    s = size / 800

    def xy(p):
        return ((p[0] + 400) * s, (400 - p[1]) * s)

    for prev, cur in zip(points, points[1:]):
        if int(cur[2]) != 0:
            draw.line([xy(prev), xy(cur)], fill=PREVIEW_RGB.get(int(cur[2]), (255, 255, 255)), width=2)
    img.save(path)


# --- Shape helpers for show frames (strokes are lists of [x, y]) ------------

def circle(radius: float, *, cx: float = 0, cy: float = 0, segments: int = 24,
           start_deg: float = 90, sweep_deg: float = 360) -> Stroke:
    """An arc (full circle by default) as one stroke, drawn counter-clockwise."""
    return [[cx + radius * math.cos(math.radians(start_deg + sweep_deg * i / segments)),
             cy + radius * math.sin(math.radians(start_deg + sweep_deg * i / segments))]
            for i in range(segments + 1)]


def polygon(radius: float, sides: int, *, cx: float = 0, cy: float = 0, rotate_deg: float = 90) -> Stroke:
    """A closed regular polygon as one stroke (sides=4 + rotate 90 = a diamond)."""
    return circle(radius, cx=cx, cy=cy, segments=sides, start_deg=rotate_deg)


def rays(count: int, inner: float, outer: float, *, cx: float = 0, cy: float = 0,
         rotate_deg: float = 90) -> list[Stroke]:
    """Radial line strokes, e.g. a firework burst or sun rays."""
    out = []
    for i in range(count):
        a = math.radians(rotate_deg + 360 * i / count)
        out.append([[cx + inner * math.cos(a), cy + inner * math.sin(a)],
                    [cx + outer * math.cos(a), cy + outer * math.sin(a)]])
    return out


def shift(points: list[list[int]], dx: float = 0, dy: float = 0, scale: float = 1.0) -> list[list[int]]:
    """Scale (about the origin) then move a point frame."""
    return [[round(p[0] * scale + dx), round(p[1] * scale + dy), p[2], p[3]] for p in points]


def combine(*parts: list[list[int]], budget: int = DRAW_POINT_BUDGET) -> list[list[int]]:
    """Join already-coloured point lists into one frame (each starts with a travel point)."""
    return fit_point_budget([p for part in parts for p in part], budget)


def frame_bounds(points: list[list[int]]) -> int:
    """Largest |coordinate| in a frame (must stay <= PROJECTOR_LIMIT)."""
    return max((max(abs(p[0]), abs(p[1])) for p in points), default=0)
