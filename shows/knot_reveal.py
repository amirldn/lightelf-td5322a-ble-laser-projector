"""A-Knot reveal. Four macro cuts, then a stepped orbit around the extruded mark."""

from __future__ import annotations

import math

from lightelf import art

_LIMIT = 310  # leave room for the two slight firmware bends


def _clip(a, b):
    """Clip one projected edge to the square lens, preserving its direction."""
    lo, hi = 0., 1.
    for p, q in zip(a, b):
        if p == q:
            if abs(p) > _LIMIT:
                return None
            continue
        near, far = sorted(((-_LIMIT - p) / (q - p), (_LIMIT - p) / (q - p)))
        lo, hi = max(lo, near), min(hi, far)
        if hi <= lo:
            return None
    return tuple([round(p + t * (q - p)) for p, q in zip(a, b)] for t in (lo, hi))


def _projector(yaw, pitch, roll):
    """Perspective lens with +Z towards the viewer."""
    y, p, r = map(math.radians, (yaw, pitch, roll))
    cy, sy = math.cos(y), math.sin(y)
    cp, sp = math.cos(p), math.sin(p)
    cr, sr = math.cos(r), math.sin(r)

    def project(x, y, z):
        x, z = cy * x + sy * z, -sy * x + cy * z
        y, z = cp * y - sp * z, sp * y + cp * z
        scale = 1600 / (1600 - z)
        return (cr * x - sr * y) * scale, (sr * x + cr * y) * scale

    return project


def _pose(paths, angles, crop, faces, sides):
    project = _projector(*angles)
    layers = [[[project(x, y, z) for x, y in path] for z in (14, -14)] for path in paths]
    if crop:
        x, y, zoom = crop
        cx, cy = project(x, y, 0)
    else:
        xs, ys = zip(*(pt for pair in layers for layer in pair for pt in layer))
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        zoom = 2 * _LIMIT / max(max(xs) - min(xs), max(ys) - min(ys))

    points = []

    def screen(pt):
        return (pt[0] - cx) * zoom, (pt[1] - cy) * zoom

    def edge(a, b, color):
        clipped = _clip(screen(a), screen(b))
        if not clipped or math.dist(*clipped) < 5:
            return
        start, end = clipped
        if not points or points[-1][:2] != start:
            points.append([*start, 0, 0])
        points.append([*end, art.COLORS[color], 0])

    for i, (front, rear) in enumerate(layers):
        for a, b in zip(front, front[1:]):
            edge(a, b, faces[i % 3])

    for i, (front, rear) in enumerate(layers):
        # Cull walls facing away so the logo reads as a solid ribbon. The
        # single-stroke trefoil fallback has no inside, so give it wire ribs.
        color = sides[i % 3]
        wire = len(paths) == 1
        winding = sum(x * v - y * u for (x, y), (u, v) in zip(front, front[1:]))
        ribs = set()
        for j, ((x, y), (u, v), (s, t)) in enumerate(zip(front, front[1:], rear)):
            if wire or winding * ((u - x) * (t - y) - (v - y) * (s - x)) < 0:
                edge(rear[j], rear[j + 1], color)
                ribs.update((j, (j + 1) % (len(front) - 1)))
        for j in sorted(ribs):
            if not wire or j % 3 == 0:
                edge(front[j], rear[j], color)
    return points


def poses():
    """Return nine (label, points, motion) shots, one frame per musical step."""
    from shows import brand

    # At 28 points the SVG retains all three closed contours and their corners.
    paths = []
    for x, y, color, _ in brand.knot(size=640, budget=28):
        if not color:
            paths.append([])
        paths[-1].append((x, y))

    def shot(label, angles, crop, faces, sides, bend=0):
        points = _pose(paths, angles, crop, faces.split(), sides.split())
        return label, points, {11: bend} if bend else None

    return [
        shot("Crown", (-32, 25, 30), (-12, 201, 5.1), "cyan white white", "blue purple purple"),
        shot("Left bevel", (28, 15, -27), (-150, -165, 3.5), "white yellow red", "purple red purple"),
        shot("Right fold", (-24, -19, 21), (142, -124, 2.6), "yellow white green", "red blue cyan"),
        shot("Interlock", (16, 32, -12), (0, -47, 1.7), "white cyan purple", "blue green red"),
        shot("Reveal", (-21, 18, 0), None, "white cyan yellow", "purple blue red"),
        shot("Swing left", (-45, -9, 13), None, "yellow white purple", "red cyan blue", 36),
        shot("Twist", (-6, -35, 22), None, "green cyan white", "cyan blue purple", 66),
        shot("Swing right", (40, -16, 9), None, "cyan purple yellow", "blue red green"),
        shot("Lock", (16, 14, 0), None, "white white white", "cyan purple yellow"),
    ]
