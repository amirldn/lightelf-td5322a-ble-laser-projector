"""Drawn geometry: curves and figures a galvo draws well, each ONE frame animated by the projector.

Design rules (docs/show-craft.md): a tiny vocabulary, one continuous stroke where possible, far under the
160-point budget (fewer points = brighter and steadier), one palette per look. Curves are sampled at even
parameter steps, so the same function gives a 40-point haze figure or a 120-point wall figure.

LOOKS maps name -> (factory, energy, motion, tags); the motion names are in MOTIONS (all cnf channels that have
been seen working on this projector).
"""

from __future__ import annotations

import math

from lightelf import art
from shows.brand import gradient
from shows.nye_countdown import pts

R = 300   # default radius: comfortably inside the +-340 safe area, even with a little warp

MOTIONS = {
    "still": None,
    "coin": {8: 150},
    "coin_fast": {8: 215},
    "flip": {7: 165},
    "zoom": {7: 165, 8: 165},
    "zoom_fast": {7: 225, 8: 225},
    "tumble": {7: 150, 8: 205},
    "warp": {11: 120},
    "melt": {11: 190},
    "drift": {9: 140},
    "rise": {10: 140},
    "swirl": {8: 150, 11: 110},
    "chaos": {7: 170, 8: 220, 11: 150},
}


def curve(fx, fy, n: int, t0: float = 0.0, t1: float = 2 * math.pi) -> list[list[float]]:
    """One stroke: (fx(t), fy(t)) sampled at n+1 even steps of t."""
    return [[fx(t0 + (t1 - t0) * i / n), fy(t0 + (t1 - t0) * i / n)] for i in range(n + 1)]


def _one(stroke, palette: str | None, color: str = "white", axis: int = 1):
    points = pts([stroke], color, steps=2)
    return gradient(points, palette, axis) if palette else points


# --- curves ---------------------------------------------------------------------------

def lissajous(a: int = 3, b: int = 2, phase: float = math.pi / 2, n: int = 90, palette: str | None = "ice"):
    """The oscilloscope classic: x = sin(a t + phase), y = sin(b t)."""
    return _one(curve(lambda t: R * math.sin(a * t + phase), lambda t: R * math.sin(b * t), n), palette)


def rose(petals: int = 5, n: int = 100, palette: str | None = "neon"):
    """A rose curve r = cos(k theta): k petals when k is odd, 2k when even."""
    span = math.pi if petals % 2 else 2 * math.pi
    r = lambda t: R * math.cos(petals * t)
    return _one(curve(lambda t: r(t) * math.cos(t), lambda t: r(t) * math.sin(t), n, 0, span), palette)


def spirograph(big: int = 8, small: int = 3, pen: float = 0.9, n: int = 120, palette: str | None = "ice"):
    """A hypotrochoid: the toy with the cog wheels. big/small sets the number of lobes."""
    k = (big - small) / small
    scale = R / ((big - small) + pen * small)
    turns = small // math.gcd(big, small)
    fx = lambda t: scale * ((big - small) * math.cos(t) + pen * small * math.cos(k * t))
    fy = lambda t: scale * ((big - small) * math.sin(t) - pen * small * math.sin(k * t))
    return _one(curve(fx, fy, n, 0, 2 * math.pi * turns), palette, axis=0)


def star_polygon(points: int = 7, skip: int = 3, palette: str | None = None, color: str = "cyan"):
    """A star drawn without lifting the pen: {7/3}, {8/3}, {5/2}, {9/4}..."""
    stroke = [[R * math.cos(math.pi / 2 + 2 * math.pi * skip * i / points),
               R * math.sin(math.pi / 2 + 2 * math.pi * skip * i / points)] for i in range(points + 1)]
    return _one(stroke, palette, color)


def spiral(turns: float = 3.5, n: int = 70, palette: str | None = "ice"):
    """An Archimedean spiral: in haze, a corkscrew of light."""
    r = lambda t: R * t / (2 * math.pi * turns)
    return _one(curve(lambda t: r(t) * math.cos(t), lambda t: r(t) * math.sin(t), n, 0.6, 2 * math.pi * turns),
                palette, axis=0)


def infinity(n: int = 48, palette: str | None = None, color: str = "white"):
    """A lemniscate: the infinity loop, the simplest knot-like figure."""
    d = lambda t: 1 + math.sin(t) ** 2
    return _one(curve(lambda t: 330 * math.cos(t) / d(t), lambda t: 420 * math.sin(t) * math.cos(t) / d(t), n),
                palette, color, axis=0)


def torus_knot(p: int = 2, q: int = 5, n: int = 110, palette: str | None = "sunset"):
    """A (p, q) torus knot seen from above: a cousin of the A-Knot (2,3 is the trefoil, 2,5 the cinquefoil)."""
    r = lambda t: 0.62 + 0.38 * math.cos(q * t)
    return _one(curve(lambda t: R * r(t) * math.cos(p * t), lambda t: R * r(t) * math.sin(p * t), n), palette)


# --- figures --------------------------------------------------------------------------

def nested(sides: int = 4, count: int = 5, twist: float = 12, colors=("blue", "cyan", "white")):
    """Polygons inside each other, each turned a little further: an op-art whirl, a tunnel in haze."""
    parts = []
    for i in range(count):
        radius = R * (1 - i / (count + 0.6))
        parts.append(pts([art.polygon(radius, sides, rotate_deg=90 + twist * i)], colors[i % len(colors)]))
    return art.combine(*parts)


def cube(colors=("cyan", "white")):
    """A wire cube seen corner-on: a hexagon with three spokes (two cubes at once, if you stare)."""
    hexagon = art.polygon(R, 6)
    spokes = [[[0, 0], hexagon[i]] for i in (1, 3, 5)]
    return art.combine(pts([hexagon], colors[0]), pts(spokes, colors[1]))


def atom(colors=("cyan", "purple", "white")):
    """Three orbits at 60 degrees."""
    parts = []
    for k, color in enumerate(colors):
        ca, sa = math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))
        ellipse = curve(lambda t: 310 * math.cos(t), lambda t: 110 * math.sin(t), 28)
        parts.append(pts([[[x * ca - y * sa, x * sa + y * ca] for x, y in ellipse]], color))
    return art.combine(*parts)


def horizon_grid(colors=("purple", "cyan")):
    """A floor of light running to a vanishing point: in haze, a fan of sheets under a ceiling line."""
    horizon = 60
    floor = [[[0, horizon], [x, -320]] for x in (-330, -200, -70, 70, 200, 330)]
    rungs = [[[-330 * f, horizon - 380 * f], [330 * f, horizon - 380 * f]] for f in (0.18, 0.4, 0.68, 1.0)]
    return art.combine(pts(floor, colors[0]), pts(rungs, colors[1]),
                       pts([[[-330, horizon], [330, horizon]]], "white", steps=4))


def waves(count: int = 3, colors=("blue", "cyan", "white"), cycles: float = 2.0, amp: float = 55):
    """Stacked sine waves, each a little out of step: scroll them and they flow."""
    parts = []
    for i in range(count):
        y0 = 190 - 190 * i if count == 3 else 220 - 440 * i / max(1, count - 1)
        line = curve(lambda t: -320 + 640 * t, lambda t: y0 + amp * math.sin(2 * math.pi * cycles * t + i * 1.3), 24, 0, 1)
        parts.append(pts([line], colors[i % len(colors)]))
    return art.combine(*parts)


def moire(colors=("cyan", "purple"), lines: int = 6, tilt: float = 7):
    """Two combs of lines at a slight angle: where they cross, slow bands appear."""
    parts = []
    for color, angle in zip(colors, (tilt, -tilt)):
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        strokes = []
        for i in range(lines):
            y = -250 + 500 * i / (lines - 1)
            strokes.append([[-300 * ca - y * sa, -300 * sa + y * ca], [300 * ca - y * sa, 300 * sa + y * ca]])
        parts.append(pts(strokes, color))
    return art.combine(*parts)


def diamond_lattice(color: str = "cyan", accent: str = "white"):
    """A diamond inside a diamond with its diagonals: a cut gem."""
    outer, inner = art.polygon(R, 4), art.polygon(R * 0.45, 4, rotate_deg=45)
    facets = [[inner[i], outer[i], inner[(i + 3) % 4]] for i in range(4)]
    return art.combine(pts([outer], color), pts([inner], accent), pts(facets, color))


def target(colors=("red", "white", "red")):
    """Three rings. On a wall: a target. In haze: a tunnel."""
    return art.combine(*[pts([art.circle(r, segments=26)], c) for r, c in zip((300, 195, 90), colors)])


LOOKS = {  # name -> (factory, energy, motion, tags)
    "lissajous_3_2": (lambda: lissajous(3, 2), 2, "warp", {"calm"}),
    "lissajous_5_4": (lambda: lissajous(5, 4, palette="neon", n=120), 3, "coin", set()),
    "lissajous_knot": (lambda: lissajous(3, 4, math.pi / 4, palette="sunset", n=110), 3, "swirl", set()),
    "rose_5": (lambda: rose(5), 3, "zoom", set()),
    "rose_4": (lambda: rose(4, n=130, palette="ice"), 3, "coin", set()),
    "rose_3": (lambda: rose(3, n=70, palette="jungle"), 2, "warp", {"calm", "haze"}),
    "spirograph_8_3": (lambda: spirograph(8, 3), 3, "coin", set()),
    "spirograph_7_2": (lambda: spirograph(7, 2, 1.0, n=110, palette="neon"), 4, "tumble", {"peak"}),
    "spirograph_5_2": (lambda: spirograph(5, 2, 0.8, n=80, palette="sunset"), 2, "warp", {"calm"}),
    "star_7_3": (lambda: star_polygon(7, 3), 4, "coin_fast", {"haze", "peak"}),
    "star_8_3": (lambda: star_polygon(8, 3, palette="neon"), 4, "zoom", {"haze"}),
    "star_9_4": (lambda: star_polygon(9, 4, palette="ice"), 5, "chaos", {"peak"}),
    "pentagram": (lambda: star_polygon(5, 2, color="white"), 3, "flip", {"haze"}),
    "spiral": (lambda: spiral(), 2, "coin", {"calm", "haze"}),
    "spiral_melt": (lambda: spiral(4.5, 90, "neon"), 4, "melt", {"peak"}),
    "infinity": (lambda: infinity(), 1, "warp", {"calm", "haze"}),
    "infinity_flip": (lambda: infinity(palette="ice"), 3, "flip", {"haze"}),
    "cinquefoil": (lambda: torus_knot(2, 5), 3, "coin", set()),
    "torus_3_7": (lambda: torus_knot(3, 7, 130, "ice"), 4, "tumble", {"peak"}),
    "trefoil": (lambda: torus_knot(2, 3, 80, "neon"), 2, "warp", {"calm"}),
    "nested_squares": (lambda: nested(4), 3, "zoom", {"haze"}),
    "nested_triangles": (lambda: nested(3, 5, 20, ("purple", "red", "yellow")), 4, "coin_fast", {"haze", "peak"}),
    "nested_hexagons": (lambda: nested(6, 4, 15, ("green", "cyan", "white")), 3, "warp", {"haze"}),
    "cube": (lambda: cube(), 3, "tumble", {"haze"}),
    "atom": (lambda: atom(), 3, "coin", {"haze"}),
    "horizon_grid": (lambda: horizon_grid(), 2, "warp", {"haze", "calm"}),
    "horizon_grid_run": (lambda: horizon_grid(("red", "yellow")), 4, "rise", {"haze"}),
    "waves_flow": (lambda: waves(), 1, "drift", {"calm", "haze"}),
    "waves_storm": (lambda: waves(3, ("purple", "red", "yellow"), 3.0, 70), 4, "melt", {"haze", "peak"}),
    "moire": (lambda: moire(), 2, "warp", {"calm", "haze"}),
    "moire_flip": (lambda: moire(("green", "yellow"), 7, 10), 4, "flip", {"haze"}),
    "gem": (lambda: diamond_lattice(), 3, "coin", {"haze"}),
    "target": (lambda: target(), 3, "zoom", {"haze"}),
    "target_cool": (lambda: target(("blue", "cyan", "white")), 2, "warp", {"haze", "calm"}),
}


def look(name: str):
    """(points, motion dict, energy) for a named look."""
    factory, energy, motion, _ = LOOKS[name]
    return factory(), MOTIONS[motion], energy


# --- scenes: a few looks in an order that builds (still -> slow -> fast), with the dark as punctuation ---

def _g(name: str, hold: float, label: str | None = None, motion: str | None = None):
    from shows.brand import Step
    factory, _, default_motion, _ = LOOKS[name]
    return Step(label or name.replace("_", " "), factory(), MOTIONS[motion or default_motion], hold)


def _dark(hold: float = 1.5):
    from shows.brand import Step
    return Step("dark beat", None, None, hold)


def oscilloscope(palette="ice"):
    return [_dark(2), _g("lissajous_3_2", 6, "Lissajous 3:2, still", "still"), _g("lissajous_3_2", 12, "Lissajous 3:2, slow wave"),
            _g("lissajous_5_4", 12, "Lissajous 5:4, coin"), _g("lissajous_knot", 12, "Lissajous 3:4, swirl")]


def spirograph_set(palette="ice"):
    return [_g("spirograph_5_2", 12, "Spirograph, five lobes, slow wave"), _g("spirograph_8_3", 12, "Spirograph, eight points, coin"),
            _dark(1.2), _g("spirograph_7_2", 10, "Spirograph, seven points, tumble")]


def knot_theory(palette="ice"):
    """Loops and knots of rising complexity, ending on the host's own."""
    from shows import brand
    return [_dark(2), _g("infinity", 10, "One loop: infinity"), _g("trefoil", 10, "Trefoil"),
            _g("cinquefoil", 10, "Cinquefoil, coin"), _g("torus_3_7", 9, "Seven-lobed torus knot, tumble"), _dark(1.5),
            brand.Step("...and the A-Knot", brand.knot_gradient(palette), brand.MOTIONS["coin"], 12)]


def star_school(palette="ice"):
    from shows.brand import seq
    return [_g("pentagram", 6, "Pentagram, still", "still"), _g("pentagram", 8, "Pentagram, flip"),
            _g("star_7_3", 10, "Seven-point star, fast coin"), seq("star_morph", 12), _dark(1.2),
            _g("star_9_4", 9, "Nine-point star, chaos spin")]


def op_art(palette="ice"):
    from shows.brand import seq
    return [_g("nested_squares", 6, "Squares within squares, still", "still"), _g("nested_squares", 10, "Squares, zoom pulse"),
            _g("nested_hexagons", 10, "Hexagons, slow wave"), seq("square_dance", 11),
            _g("nested_triangles", 9, "Triangles, fast coin")]


def deep_field(palette="ice"):
    from shows.brand import seq
    return [_dark(2), seq("galaxy", 14), _g("spiral", 12, "Spiral, coin"), seq("spiral_breath", 12),
            _g("spiral_melt", 9, "Spiral melts")]


def grid_runner(palette="ice"):
    from shows.brand import seq
    return [_g("horizon_grid", 10, "A floor of light to the horizon, shimmering"), _g("horizon_grid_run", 12, "The grid runs"),
            seq("octagon_gate", 9), _dark(1.2), _g("target", 10, "Target, zoom pulse")]


def wave_pool(palette="ice"):
    return [_g("waves_flow", 16, "Three waves, flowing"), _g("moire", 14, "Moire: two combs of lines"),
            _g("waves_storm", 9, "The waves break"), _dark(1.5), _g("infinity", 10, "Infinity, slow wave")]


def rose_garden(palette="ice"):
    from shows.brand import seq
    return [_g("rose_3", 10, "Three petals, slow wave"), _g("rose_5", 10, "Five petals, zoom"), _g("rose_4", 10, "Eight petals, coin"),
            seq("flower_clock", 12), seq("kaleidoscope", 10)]


def atomic(palette="ice"):
    from shows.brand import seq
    return [_g("atom", 12, "Atom, coin"), _g("cube", 10, "Wire cube, tumble"), _g("gem", 10, "Cut gem, coin"),
            seq("polygon_morph", 10)]


def mandala_pulse(palette="ice"):
    from shows.brand import prog, seq
    return [seq("kaleidoscope", 9), seq("strobe_cuts", 9), _dark(1.0), seq("warp", 8),
            prog("Rainbow flower: spinning, pulsing, colour-cycling", "arcs", 46, 10, rotate=200, zoom=150, flow=150)]


def clockwork(palette="ice"):
    from shows.brand import seq
    return [seq("tick_tock", 12), seq("seconds_ring", 12), seq("metronome", 10), seq("cross_to_star", 10)]


def spin_cycle(palette="ice"):
    from shows.brand import seq
    return [_g("star_8_3", 9, "Eight-point star, zoom pulse"), _g("spirograph_7_2", 9, "Spirograph, tumble"), seq("warp", 8),
            _dark(1.0), _g("lissajous_5_4", 9, "Lissajous 5:4, chaos spin", "chaos")]


def still_life(palette="ice"):
    """Energy 1: one figure, almost still."""
    return [_dark(2.5), _g("infinity", 14, "Infinity, still", "still"), _g("infinity", 18, "Infinity, breathing"),
            _g("target_cool", 18, "Three rings, slow wave")]


SET_PIECES = {  # name -> (factory(palette), energy, tags)
    "spin_cycle": (spin_cycle, 4, {"geometry", "peak"}),
    "still_life": (still_life, 1, {"geometry", "calm", "haze"}),
    "oscilloscope": (oscilloscope, 2, {"geometry", "calm"}),
    "spirograph_set": (spirograph_set, 3, {"geometry"}),
    "knot_theory": (knot_theory, 3, {"geometry", "knot", "brand"}),
    "star_school": (star_school, 4, {"geometry", "haze"}),
    "op_art": (op_art, 3, {"geometry", "haze"}),
    "deep_field": (deep_field, 2, {"geometry", "calm", "haze"}),
    "grid_runner": (grid_runner, 4, {"geometry", "haze"}),
    "wave_pool": (wave_pool, 2, {"geometry", "calm", "haze"}),
    "rose_garden": (rose_garden, 3, {"geometry"}),
    "atomic": (atomic, 3, {"geometry", "haze"}),
    "mandala_pulse": (mandala_pulse, 5, {"geometry", "peak"}),
    "clockwork": (clockwork, 2, {"geometry", "time"}),
}
