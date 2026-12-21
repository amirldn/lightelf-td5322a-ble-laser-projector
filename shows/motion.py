"""Motion kit for music shows: beams that never hold still, and words that arrive a different way every time.

Everything here is tempo-free (a `Grid` carries the tempo) and sends nothing: Program patterns come back as scene
lists, text as timed frames. shows/delilah.py scores a whole song with it; any beat-locked show can.

Three ideas, taken from watching a studio beam show frame by frame:

  * the projector does the fast work. A Program list is up to 20 scenes on the projector's own clock (tenths of
    a second). `Grid.fit` spreads any number of steps over any number of beats and snaps every boundary to the
    nearest tenth of the TRUE time, so a list never drifts by more than 50 ms inside itself, and a fresh list
    every bar or half bar re-syncs it. Every step also carries continuous motion channels (spin, scan, zoom,
    wave, colour flow), so the picture moves between steps too.
  * flicker is on/off. `OFF` is a near-dark step (two faint spinning dots from the dots group, never a parked
    dot); `strobe` alternates it with beams at a third of a beat, `Grid.riser` tightens the same alternation
    from 0.3 s to 0.1 s for a build.
  * words are frames, and a frame writes itself in while it arrives (~6 points per 32 ms). The text styles in
    STYLES each give the same words a different entrance, font, colour scheme and firmware motion; `Looks`
    rotates through them so no two text moments match.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from lightelf import art, hershey, show
from lightelf.program import MAX_SCENES, Scene

# --- Program colours and pictures ------------------------------------------------------------------------
WHITE, RED, VIOLET, BLUE, GREEN, OWN = 0, 16, 32, 48, 64, 80
GOLD, CYAN, MAGENTA, CYCLE = 112, 144, 176, 208       # segment colours: less certain on the wall than the five above
RAINBOW = (RED, GOLD, GREEN, CYAN, BLUE, VIOLET, MAGENTA, WHITE)

# lines group
DASH, DIAG, VEE, STAIRS, RAILS, VLINE, LINE, BARS, Y3, CROSS, X, SIDES, FAN5 = 0, 1, 4, 5, 6, 16, 17, 18, 21, 22, 23, 24, 25
TRIANGLE, BOX, DIAMOND, PENTAGON, OCTAGON, SHARDS, STAR4, STAR5, WEDGES, STAR7, STAR12, STAR8 = 26, 27, 28, 29, 30, 31, 33, 34, 35, 37, 38, 39
PINWHEEL, TREFOIL, BLADES, HOURGLASS, ZIGZAG = 40, 41, 42, 45, 51
# arcs group
RING, FOUR_RINGS, DASH_RING, ARCH, ARCHES, SPIRAL, SINE, STAR_RING, SWIRL, SAW_RING, IRIS, SUN, WAVY_RING = 0, 9, 11, 17, 18, 19, 26, 31, 32, 33, 34, 36, 37
SPARK = 30
FLOWER, BLOOM, PETALS = 44, 45, 46


def spec(picture: int, group: str = "lines", **channels) -> tuple:
    """One step of a pattern: (group, picture, channels), without a time."""
    return group, picture, channels


OFF = spec(1, "dots", rotate=200)      # the strobe's dark half: two faint dots, turning (never parked)


def tint(specs: list[tuple], color: int) -> list[tuple]:
    """The same pattern in one colour (the dark steps stay dark)."""
    return [s if s is OFF else (s[0], s[1], {**s[2], "color": color}) for s in specs]


def also(specs: list[tuple], **channels) -> list[tuple]:
    """Stack more continuous motion on every lit step of a pattern (spin, scan, zoom, wave, flow)."""
    return [s if s is OFF else (s[0], s[1], {**s[2], **channels}) for s in specs]


# --- the grid: beats -> tenths of a second ------------------------------------------------------------------

FRAME_BYTES, POINT_BYTES, WRITE_BYTES, WRITE_SECONDS, CUE_GAP = 26, 5, 20, 0.032, 0.36


@dataclass(frozen=True)
class Grid:
    """A tempo. `fit` turns patterns into beat-locked Program lists; `budget` says how big a frame may be."""
    bpm: float

    @property
    def beat(self) -> float:
        return 60 / self.bpm

    def fit(self, specs: list[tuple], beats: float = 4) -> list[Scene]:
        """`specs` as equal steps across `beats`: every boundary on the tenth nearest its true time. Rotated so
        step 0 plays first (a list starts at its second scene). A list held longer than `beats` loops."""
        if not 1 <= len(specs) <= MAX_SCENES:
            raise ValueError(f"{len(specs)} steps (1-{MAX_SCENES})")
        span = beats * self.beat
        edges = [round(10 * span * k / len(specs)) for k in range(len(specs) + 1)]
        scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
        return scenes[-1:] + scenes[:-1]

    def hold(self, one: tuple) -> list[Scene]:
        """One step held until the next cue: all its motion is the continuous kind."""
        return [Scene(one[0], one[1], 25.5, dict(one[2]))]

    def riser(self, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, between=None) -> list[Scene]:
        """An accelerating strobe over `beats`: beam, dark, beam, dark... the cuts tightening from `start`
        seconds to `end` (tenths). `lit(i)` gives the i-th flash. Ends on a dark step, ready for a blackout.
        between(i): what shows between flashes instead of the dark (a chase between two looks)."""
        span, steps, t = round(10 * beats * self.beat), [], 0
        while t < span and len(steps) < 14:      # 14 steps still fit three beats after a frame; the list loops
            gap = start + (end - start) * (t / span) ** 0.8
            n = min(max(1, round(10 * gap)), span - t)
            steps.append(n)
            t += n
        if len(steps) % 2:               # an even count, so it ends dark
            steps[-2:] = [steps[-2] + steps[-1]] if len(steps) > 1 else steps
        scenes = []
        for i, n in enumerate(steps):
            g, p, ch = lit(i // 2) if i % 2 == 0 else between(i // 2) if between else OFF
            scenes.append(Scene(g, p, n / 10, dict(ch)))
        return scenes[-1:] + scenes[:-1]

    def budget(self, beats: float, cap: int = 150) -> int:
        """The most points a frame may have if it must be sent in `beats` after the cue before it."""
        writes = int((beats * self.beat - CUE_GAP) / WRITE_SECONDS)
        return max(0, min(cap, (writes * WRITE_BYTES - FRAME_BYTES) // POINT_BYTES))


# --- beam patterns: each returns the steps of ONE bar (or of `beats`), to hand to Grid.fit ----------------------
# a, b: Program colours (main, accent). k: a variation number, so a repeat of the same pattern is not a repeat.

def beam(a=WHITE, k=0):
    """ONE sheet of light, turning and scanning sideways: where everything starts."""
    return [spec(LINE, color=a, rotate=(140, 150, 165)[k % 3], hmove=(150, 0, 170)[k % 3], vmove=(0, 150, 0)[k % 3])]


def twin(a=BLUE, b=WHITE, k=0):
    """Two sheets: an X that opens to a cross on the half bar, spinning all the while."""
    return [spec((X, CROSS)[(i + k) % 2], color=(a, b)[i % 2], rotate=160 + 10 * k, zoom=150) for i in range(2)]


def sweep(a=BLUE, b=WHITE, k=0, n=16):
    """A rotor blade: one sheet stepping round on the sixteenths, a flash of the accent on each beat."""
    turn = (4, -4, 6)[k % 3]
    return [spec(LINE, color=b if i % 4 == 0 else a, rotate=(64 - turn * i) % 65, hmove=(205, 0, 215)[k % 3],
                 vmove=(0, 205, 0)[k % 3]) for i in range(n)]


def fan_scan(a=BLUE, b=CYAN, k=0):
    """A fan of beams thrown from side to side on the eighths while it scans across the room."""
    pics = ((FAN5, WEDGES), (Y3, FAN5), (WEDGES, STAR8))[k % 3]
    angles = (64, 52, 40, 28, 16, 28, 40, 52)
    return [spec(pics[i // 4 % 2], color=(a, b)[i // 2 % 2], rotate=angles[(i + 2 * k) % 8], hmove=200) for i in range(8)]


def lattice(a=BLUE, b=WHITE, k=0):
    """The mirrored lattice as an on/off chase at a third of a beat: X, dark, cross, hourglass, dark..."""
    shapes = ((X, CROSS, HOURGLASS), (X, STAR4, CROSS), (HOURGLASS, X, DIAMOND))[k % 3]
    out = []
    for i in range(12):
        if i % 3 == 1:
            out.append(OFF)
        else:
            out.append(spec(shapes[i % 3], color=b if i % 6 == 0 else a, rotate=(64 - 5 * (i // 3) + 8 * k) % 65, zoom=200,
                            hmove=(200, 0, 215)[k % 3], vmove=(0, 200, 0)[k % 3]))
    return out


def weave(a=BLUE, b=WHITE, k=0):
    """A curtain of finger beams woven with an X on the eighths: upright, X, lying down, cross; scanning."""
    order = ((BARS, 64), (X, 64), (BARS, 32), (CROSS, 64), (BARS, 64), (HOURGLASS, 64), (BARS, 32), (X, 48))
    return [spec(p, color=b if i % 4 == 0 else a, rotate=r, hmove=(190, 0)[k % 2], vmove=(0, 190)[k % 2])
            for i, (p, r) in enumerate(order[k % 2:] + order[:k % 2])]


def curtain(a=BLUE, b=WHITE, k=0):
    """Curtains of vertical beams: the row scans sideways, breathes in on the off-beat and tips over on four."""
    return [spec(BARS, color=(a, a, b, a)[(i + k) % 4], size=(0, 34)[i % 2], rotate=32 if i % 8 == 6 else 64,
                 hmove=215, flow=160 if a == OWN else 0) for i in range(8)]


def tunnel(a=BLUE, b=WHITE, k=0):
    """Rings rushing outwards on the eighths (a cone that keeps bursting past you); every fourth one the accent."""
    sizes = ((200, 130, 60, 0), (0, 60, 130, 200), (200, 100, 0, 100))[k % 3]
    pic = (RING, RING, DASH_RING)[k % 3]
    return [spec(pic, "arcs", size=sizes[i % 4], color=b if i % 4 == 3 else a, rotate=180, hmove=(190, 215, 0)[k % 3],
                 vmove=(215, 190, 220)[k % 3]) for i in range(8)]


def star_strobe(a=WHITE, b=BLUE, k=0):
    """The radial star, on and off at a third of a beat, a notch round every flash."""
    star = (STAR8, STAR12, WEDGES)[k % 3]
    return [OFF if i % 2 else spec(star, color=(a, b)[i // 2 % 2], rotate=(64 - 3 * i) % 65, size=(0, 0, 40)[i // 2 % 3],
                                    zoom=220, vmove=(0, 205, 0)[k % 3], hmove=(210, 0, 0)[k % 3])
            for i in range(12)]


def scissor(a=VIOLET, b=BLUE, k=0):
    """The X opens and closes on the eighths while it turns; the off-beats squeeze flat (a flip caught edge-on)."""
    return [spec((X, CROSS, X, HOURGLASS)[i % 4], color=(a, b)[i % 2], rotate=(64 - 4 * i + 6 * k) % 65,
                 vflip=(0, 0, 0, 150)[i % 4], zoom=205, hmove=(195, 0, 215)[k % 3], vmove=(0, 205, 0)[k % 3])
            for i in range(8)]


def pinwheel(a=BLUE, b=WHITE, k=0):
    """A pinwheel spinning flat out and pulsing, a new wheel every beat."""
    wheels = ((PINWHEEL, SHARDS, TREFOIL, BLADES), (WEDGES, PINWHEEL, BLADES, SHARDS))[k % 2]
    return [spec(wheels[i], color=(a, b)[i % 2], rotate=(230, 250)[i % 2], zoom=190) for i in range(4)]


def rails(a=BLUE, b=WHITE, k=0):
    """Sheets above and below (a ceiling and a floor) that scan up and down, a box snapping round them."""
    order = (RAILS, SIDES, BOX, RAILS, SIDES, DIAMOND, RAILS, BOX)
    return [spec(order[(i + k) % 8], color=b if i % 4 == 0 else a, vmove=200, zoom=160 if i % 2 else 0,
                 rotate=(64, 64, 48, 32)[i % 4]) for i in range(8)]


def gate_rush(a=BLUE, b=VIOLET, k=0):
    """Polygons rushing at you on the eighths, twisting: an octagon tunnel, then squares, then triangles."""
    shape = (OCTAGON, DIAMOND, TRIANGLE, PENTAGON)[k % 4]
    sizes = (200, 130, 60, 0)
    return [spec(shape, size=sizes[i % 4], rotate=(64 - 3 * i) % 65, color=(a, b)[i // 4 % 2], hmove=(205, 0)[k % 2],
                 vmove=(0, 210)[k % 2], zoom=190) for i in range(8)]


def star_chase(a=WHITE, b=VIOLET, k=0):
    """Four stars taking turns on the sixteenths, each a notch round."""
    stars = ((STAR4, STAR5, STAR7, STAR12), (STAR8, STAR4, STAR12, STAR7))[k % 2]
    return [spec(stars[i % 4], rotate=(64 - 5 * i) % 65, color=(a, b)[i // 2 % 2], size=(0, 30)[i % 2], hmove=(215, 0)[k % 2],
                 vmove=(0, 215)[k % 2]) for i in range(16)]


def iris(a=WHITE, b=BLUE, k=0):
    """The camera iris and the swirl, spinning fast and breathing; they swap on the half bar."""
    pics = ((IRIS, SWIRL), (SWIRL, SAW_RING), (SUN, IRIS))[k % 3]
    return [spec(pics[i // 2], "arcs", color=(a, b)[i % 2], rotate=(220, 245)[i % 2], zoom=175) for i in range(4)]


def ladder(a=BLUE, b=WHITE, k=0):
    """Steps and zigzags that run sideways, flipped over on every beat."""
    pics = (STAIRS, ZIGZAG, DIAG, VEE)
    return [spec(pics[(i // 2 + k) % 4], color=(a, b)[i % 2], hmove=225, rotate=(64, 0)[i % 2]) for i in range(8)]


def orbit(a=BLUE, b=WHITE, k=0):
    """Dots of light in orbit: rings of circles drifting on both axes at once (in haze, beams circling the room)."""
    pics = (FOUR_RINGS, 35, 38, 6)
    return [spec(pics[(i + k) % 4], "arcs", color=(a, b)[i % 2], hmove=160, vmove=215, rotate=170) for i in range(4)]


def cross_click(a=BLUE, b=WHITE, k=0):
    """A cross clicking round on the eighths and kicking in size on the beat."""
    pic = (CROSS, STAR8, X)[k % 3]
    return [spec(pic, color=b if i % 4 == 0 else a, rotate=(64 - 4 * i) % 65, size=(0, 26)[i % 2], zoom=200,
                 vmove=(200, 0, 215)[k % 3], hmove=(0, 205, 0)[k % 3]) for i in range(8)]


def bloom(a=VIOLET, b=WHITE, k=0):
    """Petals opening and closing while they turn (the quiet look: it breathes, it never stops)."""
    seq = ((RING, WAVY_RING, BLOOM, FLOWER), (PETALS, FLOWER, BLOOM, WAVY_RING))[k % 2]
    return [spec(p, "arcs", color=(a, b)[i == 2], rotate=140 + 8 * k, zoom=140) for i, p in enumerate(seq)]


def liquid(a=BLUE, k=0):
    """Liquid sky: one sheet (or a sine) rippling like water, drifting slowly."""
    return [spec(*((LINE, "lines"), (SINE, "arcs"), (ARCHES, "arcs"))[k % 3], color=a, wave=(140, 165, 150)[k % 3],
                 vmove=140, rotate=132 if k % 3 == 0 else 64)]


def spiral(a=VIOLET, k=0):
    """A spiral turning and breathing, drawing itself in."""
    return [spec(SPIRAL, "arcs", color=a, rotate=(160, 200, 240)[k % 3], zoom=150, draw=150 if k % 2 == 0 else 0)]


def burst(colors=RAINBOW, k=0):
    """Colour as the event: starbursts and rings cut on the sixteenths, a new colour on every one."""
    shapes = [spec(STAR8), spec(RING, "arcs", size=60), spec(STAR12), spec(SUN, "arcs"), spec(WEDGES),
              spec(RING, "arcs"), spec(PINWHEEL), spec(BLOOM, "arcs")]
    return [(g, p, {**ch, "color": colors[(i * 3 + k) % len(colors)], "rotate": (64 - 4 * i) % 65, "zoom": 210,
                         "hmove": (0, 205)[(i + k) % 2], "vmove": (210, 0)[(i + k) % 2]})
            for i, (g, p, ch) in enumerate(shapes[k % 8:] + shapes[:k % 8])] * 2


def rainbow(pattern, k=0):
    """Any pattern in the pictures' own colours with the colour chase running: the whole rainbow at once."""
    return also(tint(pattern(OWN, OWN, k), OWN), flow=(200, 250)[k % 2])


def pickup(specs: list[tuple]) -> list[tuple]:
    """A bar's pattern with its own last beat played first: five beats, for a list that has to land one beat
    before the bar line (a Program list cannot follow a drawn frame any sooner than three beats)."""
    q = max(1, len(specs) // 4)
    return specs[-q:] + specs


def busy(specs: list[tuple], how: str = "pump") -> list[tuple]:
    """Twice the cuts: every lit step is followed by itself changed a little (pump: smaller; twist: a notch
    round; flip: lying down), so eighths become sixteenths without the picture going dark."""
    out = []
    for g, p, ch in specs:
        out.append((g, p, ch))
        if (g, p, ch) is OFF or g == "dots":
            out.append(OFF)
        elif how == "twist":
            out.append((g, p, {**ch, "rotate": (ch.get("rotate", 64) + 5) % 65 if ch.get("rotate", 64) < 128 else ch["rotate"],
                               "size": ch.get("size", 0) + 12}))
        elif how == "flip":
            out.append((g, p, {**ch, "vflip": 0 if ch.get("vflip") else 150, "size": ch.get("size", 0) + 20}))
        else:
            out.append((g, p, {**ch, "size": min(220, ch.get("size", 0) + 38)}))
    return out[:MAX_SCENES - 4]


def strobe(lit: list[tuple], every: int = 2) -> list[tuple]:
    """Any pattern as an on/off chase: every `every`-th step goes dark."""
    return [OFF if i % every == every - 1 else s for i, s in enumerate(lit)]


def take_away(a=BLUE, b=WHITE):
    """Thinning out before a drop, a step a beat: the star, a cross, a V, one sheet."""
    return [spec(STAR8, color=a, rotate=180), spec(X, color=a, rotate=170), spec(VEE, color=b, hmove=170),
            spec(LINE, color=b, rotate=150)]


PATTERNS = {f.__name__: f for f in (beam, twin, sweep, fan_scan, lattice, weave, curtain, tunnel, star_strobe, scissor,
                                    pinwheel, rails, gate_rush, star_chase, iris, ladder, orbit, cross_click, bloom, liquid, spiral, burst)}


def moves(scenes: list[Scene]) -> bool:
    """True if a Program list has motion of its own: more than one scene, or a continuous channel running."""
    return len(scenes) > 1 or any(v >= 128 for k, v in scenes[0].channels.items()
                                  if k in ("flow", "zoom", "rotate", "hflip", "vflip", "hmove", "vmove", "wave", "draw"))


# --- drawn beams: true colours, two points a beam ---------------------------------------------------------------

E = 320
C = art.COLORS


def segs(lines, color: str) -> list[list[int]]:
    """Straight beams, two points each: [((x1, y1), (x2, y2)), ...] in one colour."""
    return art.to_points([[list(a), list(b)] for a, b in lines], C[color], steps=2)


def radial(count: int = 16, colors=("white",), outer: float = E, inner: float = 0, turn: float = 0) -> list[list[int]]:
    """A radial star drawn as diameters (inner=0) or separate rays, the colours taking turns."""
    out = []
    if inner == 0:
        for i in range(count // 2):
            a = math.pi * i / (count // 2) + math.radians(turn)
            out += segs([((-outer * math.cos(a), -outer * math.sin(a)), (outer * math.cos(a), outer * math.sin(a)))],
                          colors[i % len(colors)])
        return out
    for i in range(count):
        a = 2 * math.pi * i / count + math.radians(turn)
        out += segs([((inner * math.cos(a), inner * math.sin(a)), (outer * math.cos(a), outer * math.sin(a)))],
                      colors[i % len(colors)])
    return out


def corner_fans(per_side: int = 3, colors=("blue", "cyan"), reach: float = 1.0, bottom: bool = True) -> list[list[int]]:
    """Fans from two corners (the bottom pair, or the top), crossing in the middle: the lattice of a beam show."""
    out, y0 = [], -E if bottom else E
    for i in range(per_side):
        a = math.radians(90 * (i + 1) / (per_side + 1))
        dx, dy = math.cos(a), math.sin(a) * (1 if bottom else -1)
        t = reach * min(2 * E / dx, 2 * E / abs(dy))
        for sx in (-1, 1):
            out += segs([((sx * E, y0), (sx * E - sx * dx * t, y0 + dy * t))], colors[i % len(colors)])
    return out


def posts(xs=(-E, -200, 200, E), color: str = "blue") -> list[list[int]]:
    """Vertical beams: a curtain with the middle left open."""
    return segs([((x, -E), (x, E)) for x in xs], color)


def sheets(ys=(-300, 300), color: str = "blue") -> list[list[int]]:
    """Horizontal sheets: a ceiling and a floor round a word."""
    return segs([((-E, y), (E, y)) for y in ys], color)


def rays_round(count: int = 8, color: str = "yellow", inner: float = 230, outer: float = E, squash: float = 1.0):
    """Short rays round whatever sits in the middle (a word that has just hit)."""
    out = []
    for i in range(count):
        a = 2 * math.pi * (i + 0.5) / count
        out += segs([((inner * math.cos(a), inner * squash * math.sin(a)), (outer * math.cos(a), outer * squash * math.sin(a)))], color)
    return out


# --- paced frames: one frame whose parts arrive on cue ---------------------------------------------------------
# The projector draws a frame while it is still arriving (docs/FINDINGS.md section 1), four points every 32 ms. So
# blanked points are time: put some ahead of a part and it appears that much later, with nothing more to send.
# That is how a count lands a number a beat, a line writes itself in as it is sung, and a drop gets its dark gap,
# all inside one command (two commands can never be closer than a third of a second, plus their own length).

WIRE = WRITE_BYTES / POINT_BYTES / WRITE_SECONDS        # points a second on the wire (125)
POINT_LIMIT = art.DRAW_POINT_BUDGET


def rest(n: int, before: list[list[int]]) -> list[list[int]]:
    """n blanked points parked where the part `before` which they wait starts (dark: nothing is drawn)."""
    x, y = (before[0][0], before[0][1]) if before else (0, 0)
    return [[x, y, 0, 0] for _ in range(max(0, n))]


def paced_parts(parts: list[tuple[float, list[list[int]]]], dark: float = 0.0) -> tuple[list[list[int]], float, list[tuple[int, int]]]:
    """`paced`, and also where each part sits in the frame: [(index of its first point, index of its last)]."""
    out = rest(round(dark * WIRE), parts[0][1])
    t0, lead, spans = parts[0][0], len(out), []
    for at, points in parts:
        out += rest(lead + round((at - t0) * WIRE) - len(out), points)
        spans.append((len(out), len(out) + len(points) - 1))
        out += [list(p) for p in points]
    if len(out) > POINT_LIMIT:
        raise ValueError(f"a paced frame of {len(out)} points (the limit is {POINT_LIMIT}): {(len(out) - lead) / WIRE:.2f} s of parts")
    return out, t0 + (len(out) - lead) / WIRE, spans


def paced(parts: list[tuple[float, list[list[int]]]], dark: float = 0.0) -> tuple[list[list[int]], float]:
    """One frame from parts that should each START arriving at their own time: [(seconds, points), ...], in
    order (any time base). Blanked points fill the waits; `dark` seconds of them lead the frame, so whatever
    was on the wall goes dark that long before the first part shows. Returns (points, landing): the frame, and
    when its last point is out, in the same time base (a show.frame cue's `at`). A part that has not finished
    when the next is due just runs late; more than a frame can hold (160 points, 1.3 s) is an error."""
    points, landing, _ = paced_parts(parts, dark)
    return points, landing


# --- lettering ---------------------------------------------------------------------------------------------

FONTS = ("Futural", "Script", "Times Roman", "Cursive", "Times Italic", "Roman Duplex")
THINNABLE = {"Script": 0.7, "Cursive": 0.7, "Futural": 0.8}   # share of a font's points it survives thinning to and still reads (measured: round letters break below ~0.75)
SCHEMES = {  # per-letter colours, cycled. One colour = solid.
    "white": ("white",), "cyan": ("cyan",), "blue": ("blue",), "violet": ("purple",), "gold": ("yellow",),
    "red": ("red",), "green": ("green",),
    "ice": ("cyan", "blue", "purple"), "aqua": ("cyan", "white"), "royal": ("purple", "blue"),
    "frost": ("white", "cyan", "blue"), "dusk": ("purple", "red"), "neon": ("purple", "red", "yellow"),
    "sunset": ("yellow", "red", "purple"), "fire": ("yellow", "red"), "champagne": ("white", "yellow"),
    "mint": ("green", "cyan"), "toxic": ("green", "white"), "lime": ("green", "yellow"), "alarm": ("red", "white"),
    "rainbow": ("red", "yellow", "green", "cyan", "blue", "purple"),
}


def glyph_strokes(text: str, font: str, height: float, y: float = 0, width: float = 325) -> list[list[list]]:
    """Strokes per character (spaces give an empty list), centred, shrunk to fit `width` either side."""
    strokes = hershey.render_text(text, font, height=height, y=y)
    counts = [len(hershey.render_text(text[:i + 1], font, height=height)) for i in range(len(text))]
    reach = max((abs(p[0]) for s in strokes for p in s), default=1) or 1
    k = min(1.0, width / reach)
    scaled = [[[p[0] * k, (p[1] - y) * k + y] for p in s] for s in strokes]
    return [scaled[a:b] for a, b in zip([0] + counts, counts)]


def dress(text: str, font: str) -> str:
    """Capitals for the plain and serif faces; sentence case for the two script faces (their capitals are all
    flourish and a word set in them cannot be read)."""
    return text.capitalize() if font in ("Script", "Cursive") else text.upper()


def cost(text: str, font: str) -> int:
    """Points this text needs in this font before any thinning."""
    strokes = hershey.render_text(text, font, height=100)
    return sum(len(s) for s in strokes)


def floor_cost(text: str, font: str) -> int:
    """The fewest points this text can be thinned to in this font (a stroke keeps its two ends and one more)."""
    return sum(min(len(s), 3) for s in hershey.render_text(text, font, height=100))


def readable(text: str, font: str, budget: int) -> bool:
    """True if `budget` points are enough for this text to survive thinning and still read."""
    return max(floor_cost(text, font) * 1.1, cost(text, font) * THINNABLE.get(font, 0.7)) <= budget


def _rdp_keep(points: list[list[int]], a: int, b: int, eps: float, keep: set[int]) -> None:
    """Ramer-Douglas-Peucker on points[a..b]: mark the points needed to stay within eps of the stroke."""
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        if b - a < 2:
            continue
        ax, ay, bx, by = points[a][0], points[a][1], points[b][0], points[b][1]
        dx, dy = bx - ax, by - ay
        seg = (dx * dx + dy * dy) ** 0.5
        best, at = -1.0, a + 1
        for k in range(a + 1, b):
            px, py = points[k][0], points[k][1]
            d = abs(dy * (px - ax) - dx * (py - ay)) / seg if seg > 1e-6 else ((px - ax) ** 2 + (py - ay) ** 2) ** 0.5
            if d > best:
                best, at = d, k
        if best > eps:
            keep.add(at)
            stack += [(a, at), (at, b)]


def _simplified(points: list[list[int]], eps: float, loops: bool = True) -> list[int]:
    """Indices kept when every stroke (a blank move to its start, then its lit points) is simplified to within
    eps. A stroke's start and end always stay: two points is the least a stroke can cost."""
    n = len(points)
    starts = [i for i in range(n) if i == 0 or int(points[i][2]) == 0]
    keep: set[int] = set()
    for k, i in enumerate(starts):
        j = (starts[k + 1] if k + 1 < len(starts) else n) - 1
        keep.update((i, j))
        (ax, ay), (bx, by) = points[i][:2], points[j][:2]
        if loops and j - i >= 4 and abs(ax - bx) + abs(ay - by) < 3:      # a closed loop (O, D, 0): never fewer
            keep.update(i + (j - i) * q // 4 for q in (1, 2, 3))           # than four corners, or it is a line
        _rdp_keep(points, i, j, eps, keep)
    return sorted(keep)


def shape_fit(points: list[list[int]], budget: int) -> list[list[int]]:
    """Thin to the budget by simplifying every stroke to the same tolerance (the smallest that fits), so each
    letter keeps the points that define its shape: an O becomes a clean octagon. Thinning evenly across a line
    starved the curves instead: an O built from many small steps kept only its ends and became a V or an I."""
    if len(points) <= budget:
        return points
    lo, hi = 0.0, 400.0
    loops = len(_simplified(points, hi)) <= budget      # keep closed loops at four corners when that still fits
    best = _simplified(points, hi, loops)
    for _ in range(24):
        mid = (lo + hi) / 2
        kept = _simplified(points, mid, loops)
        if len(kept) <= budget:
            best, hi = kept, mid
        else:
            lo = mid
    return [points[k] for k in best]


def hard_fit(points: list[list[int]], budget: int) -> list[list[int]]:
    """Thin to the budget; if the strokes' own ends are already too many, drop whole strokes off the end (a
    frame over budget cannot be sent at all)."""
    points = shape_fit(points, budget)
    if len(points) <= budget:
        return points
    cut = max(i for i, p in enumerate(points[:budget + 1]) if p[2] == 0)
    return points[:cut] if cut else points[:budget]


def lettering(text: str, font: str = "Futural", scheme: str = "white", height: float = 150, y: float = 0,
              budget: int = 150, shift: int = 0, upto: int | None = None, by_word: bool = False,
              width: float = 325) -> list[list[int]]:
    """Text as one frame, every letter (or word) in the next colour of the scheme. `shift` moves the colours
    along (re-send with shift+1 for a colour chase); `upto` keeps only the first letters (for spelling a word
    out) without moving them. A font too heavy for the budget is swapped for the plain one."""
    if not readable(text, font, budget):
        font = "Futural"
    text = dress(text, font)
    colors, parts, n = SCHEMES[scheme], [], 0
    for ch, strokes in zip(text, glyph_strokes(text, font, height, y, width)):
        if ch == " ":
            n += by_word
            continue
        parts.append((strokes, colors[(n + shift) % len(colors)]))
        n += not by_word
    if upto is not None:
        parts = parts[:upto]
    raw = sum(len(s) for strokes, _ in parts for s in strokes)
    steps = 3 if raw * 1.9 <= budget else 2
    points = [p for strokes, color in parts for p in art.to_points(strokes, C[color], steps=steps)]
    return hard_fit(points, budget)


def stacked(lines: list[str], font: str, scheme: str, budget: int = 150, shift: int = 0, scale: float = 1.0) -> list[list[int]]:
    """Two or three lines, one above the other, thinned together so every line keeps its letters' shapes."""
    n = len(lines)
    height = {1: 150, 2: 120, 3: 85}.get(n, 85) * scale
    gap = {1: 0, 2: 190, 3: 175}.get(n, 175) * scale
    if not readable(" ".join(lines), font, budget):
        font = "Futural"
    out = []
    for i, t in enumerate(lines):          # full detail first, then one thinning over the whole frame, so a
        out += lettering(t, font, scheme, height, y=gap * ((n - 1) / 2 - i), budget=10 ** 6,   # short line is
                         shift=shift + i, by_word=True, width=325 * scale)                     # not starved
    return hard_fit(out, budget)


def block(text: str, font: str, scheme: str, budget: int = 150, shift: int = 0, height: float = 180,
          scale: float = 1.0) -> list[list[int]]:
    """A word or a line as big as it will go (times `scale`): one line if it is short, otherwise two or three
    balanced lines."""
    words = text.split()
    if len(text) <= 8 or len(words) == 1:
        return lettering(text, font, scheme, height * scale, budget=budget, shift=shift, width=325 * scale)
    n = 2 if len(text) <= 20 or len(words) == 2 else 3
    lines, per = [], len(text) / n
    for w in words:
        if lines and (len(lines[-1]) + len(w) / 2 < per or len(lines) == n):
            lines[-1] += " " + w
        else:
            lines.append(w)
    return stacked(lines, font, scheme, budget, shift, scale)


def groups(text: str, most: int, font: str = "Futural", budget: int = 56) -> list[str]:
    """Split a line into at most `most` word groups, each small enough to draw with `budget` points (falling
    back to even groups when the line is simply too long, which `lettering` then thins)."""
    words = text.split()
    out, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if cur and not readable(trial, font, budget):
            out.append(cur)
            cur = w
        else:
            cur = trial
    out.append(cur)
    if len(out) <= most:
        return out
    per, out = math.ceil(len(words) / most), []           # too long: even groups, thinned later
    for i in range(0, len(words), per):
        out.append(" ".join(words[i:i + per]))
    return out


# --- text styles: the same words, a different entrance every time -------------------------------------------------

@dataclass
class TextStep:
    beat: float                    # beats after the slot starts
    points: list
    motion: dict | None            # cnf block as {index: value}
    note: str


@dataclass(frozen=True)
class Look:
    """How one text moment is dressed: style (entrance + motion), font, colour scheme; `scale` shrinks it (a
    repeated line starts small and grows), `drive` (0-1) speeds its motion up."""
    style: str
    font: str
    scheme: str
    scale: float = 1.0
    drive: float = 0.0


@dataclass(frozen=True)
class Style:
    """step: beats between its frames (2 = a word group every half bar, 4 = one frame a bar).
    motion(i): the firmware motion of frame i. draw(part, look, budget, i, parts): the frame's points.
    again: the same words re-sent on every step (a chase), instead of the next word group each time.
    plain: always the plain font (the style spends its points on something else)."""
    note: str
    step: int
    motion: object
    draw: object = None
    again: bool = False
    plain: bool = False


def _block(part, look, budget, i, parts):
    return block(part, look.font, look.scheme, budget, shift=i, scale=look.scale)


def _big(part, look, budget, i, parts):
    return lettering(part, look.font, look.scheme, 200 * look.scale, budget=budget, shift=i, width=325 * look.scale)


def _stack(part, look, budget, i, parts):
    return stacked(parts[:i + 1], "Futural", look.scheme, budget, scale=look.scale)


def _in_beams(part, look, budget, i, parts):
    if not readable(part, "Futural", budget - 14):
        return _block(part, look, budget, i, parts)
    word = block(part, "Futural", look.scheme, max(20, budget - 14), shift=i, scale=0.8 * look.scale, height=150)
    return art.combine(word, sheets((-265, 265), "blue"), corner_fans(2, ("cyan",), 0.2))


def _hit(part, look, budget, i, parts):
    if not readable(part, "Futural", budget - 12):
        return _block(part, look, budget, i, parts)
    word = block(part, look.font, look.scheme, max(20, budget - 12), shift=i, scale=0.86 * look.scale)
    return art.combine(word, rays_round(6, "yellow", 262, E, 0.85))


def _echo(part, look, budget, i, parts):
    if not readable(part, "Futural", budget // 2):
        return _block(part, look, budget, i, parts)
    front = block(part, "Futural", look.scheme, budget // 2, shift=i, scale=0.92 * look.scale)
    back = art.shift(block(part, "Futural", "blue", budget // 2, scale=0.92 * look.scale), dx=14, dy=-14)
    return art.combine(back, front)


def _whisper(part, look, budget, i, parts):
    return lettering(part, look.font, look.scheme, 64, y=-170, budget=min(budget, 70), width=260)


STYLES = {
    "write": Style("writes itself in, rippling", 4, lambda i: {11: 70, 5: 110}),
    "words": Style("a word group every half bar, punching out of a point", 2, lambda i: {5: 30}, _big),
    "stack": Style("lines stacking up", 2, lambda i: {11: 60, 5: 110}, _stack, plain=True),
    "coin": Style("turning like a coin", 4, lambda i: {8: 185}),
    "wave": Style("riding a wave", 4, lambda i: {11: 165, 5: 200}),
    "roll": Style("rolling up the wall", 4, lambda i: {10: 165}),
    "grow": Style("growing out of a point", 4, lambda i: {5: 30}),
    "tilt": Style("thrown to a new angle every half bar", 2, lambda i: {6: (5, 123, 3, 125)[i % 4], 11: 40}, again=True, plain=True),
    "chase": Style("a colour chase, the colours moving along every half bar", 2, lambda i: {11: 90, 5: (110, 200)[i % 2]}, again=True, plain=True),
    "spin": Style("spinning flat on the wall", 4, lambda i: {6: (150, 215)[i % 2]}),
    "tumble": Style("tumbling on both axes", 4, lambda i: {7: 150, 8: 205}),
    "zoom": Style("flying in and out on a zoom", 4, lambda i: {5: 215}),
    "beams": Style("built into the beams: sheets above and below, fans from the corners", 4, lambda i: {7: 150}, _in_beams, plain=True),
    "hit": Style("hits, rays bursting round it", 4, lambda i: {5: 110}, _hit),
    "echo": Style("printed twice, a little off, breathing", 4, lambda i: {5: 110}, _echo, plain=True),
    "pulse": Style("breathing", 4, lambda i: {5: 110}),
    "whisper": Style("small and low, an aside", 4, lambda i: {11: 50, 5: 110}, _whisper),
}
MIRRORS = {"coin": "pulse", "spin": "tilt", "tumble": "hit"}     # these turn the words over: for short words only
ONE_FRAME = {"words": "grow", "stack": "write", "chase": "wave", "tilt": "zoom", "spell": "pulse"}


def _driven(motion: dict | None, drive: float) -> dict | None:
    """The same motion, faster: continuous values (128+) pushed up by `drive` (0-1)."""
    if not motion or not drive:
        return motion
    return {k: min(250, v + round(55 * drive)) if v >= 128 else v for k, v in motion.items()}


def _spell(text, look, grid, beats, lead):
    """Spelled out on the beat: a few more letters every half bar, then the whole word breathes."""
    letters = len(text.replace(" ", ""))
    n = max(2, min(int(beats // 2), 3, letters))
    out = []
    for i in range(n):
        upto, full = round(letters * (i + 1) / n), i == n - 1
        out.append(TextStep(2 * i, lettering(text, look.font if full else "Futural", look.scheme, 180 * look.scale,
                                            budget=grid.budget(min(lead, 4) if i == 0 else 2), upto=upto),
                            {5: 110} if full else None, f"spelled on the beat: {upto}/{letters} letters"))
    return out


def text_steps(text: str, look: Look, grid: Grid, beats: float, lead: float = 4, single: bool = False) -> list[TextStep]:
    """The frames of one text moment: `text` dressed as `look`, inside `beats`. `lead` is how many beats ago
    the cue before it landed (it sets how many points the first frame may have). single: one frame only (for a
    moment that beams must follow, since a Program list needs three beats after a frame)."""
    name = look.style
    if len(text) > 12:
        name = MIRRORS.get(name, name)
    if single or beats < 4:
        name = ONE_FRAME.get(name, name)
    if name == "spell":
        return _spell(text, look, grid, beats, lead)
    style = STYLES[name]
    step = style.step
    font = "Futural" if style.plain else look.font
    most = 1 if single or beats < 4 else max(1, int(beats // step))
    if style.again:
        parts = [text] * most
    elif most == 1:
        parts = [text]
    else:
        parts = groups(text, most, font, grid.budget(step))
    out = []
    for i, part in enumerate(parts):
        budget = grid.budget(min(lead, 4) if i == 0 else step)
        points = (style.draw or _block)(part, look, budget, i, parts)
        if len(points) > budget:                      # the style's extras do not fit round these words: words only
            points = hard_fit(_block(part, Look(look.style, "Futural", look.scheme, look.scale), budget, i, parts), budget)
        out.append(TextStep(step * i, points, _driven(style.motion(i), look.drive), style.note))
    return out


@dataclass
class Looks:
    """Hands out a different Look every time: styles, fonts and colour schemes each on their own cycle (the
    cycle lengths share no factor, so the same three never meet twice in a show)."""
    styles: tuple = ("words", "wave", "coin", "stack", "grow", "chase", "roll", "tilt", "zoom", "echo", "tumble", "spin", "beams")
    fonts: tuple = FONTS
    schemes: tuple = ("ice", "white", "aqua", "royal", "frost", "cyan", "dusk")
    n: int = field(default=0)

    def next(self) -> Look:
        i, self.n = self.n, self.n + 1
        return Look(self.styles[i % len(self.styles)], self.fonts[(i * 5 + 1) % len(self.fonts)],
                    self.schemes[(i * 3) % len(self.schemes)])


BUILD_SCHEMES = ("cyan", "aqua", "ice", "royal", "dusk", "neon", "sunset")       # a repeated line gains colour


def building(look: Look, i: int, n: int) -> Look:
    """The look of repeat i of n of the same line: it starts small, calm and one colour, and ends full size,
    fast and in many colours (so seven repeats read as a build, not as seven copies)."""
    share = i / max(1, n - 1)
    scheme = BUILD_SCHEMES[round(share * (len(BUILD_SCHEMES) - 1))]
    return Look(look.style, look.font, scheme, scale=0.55 + 0.45 * share, drive=share)


# --- the score: a cue list written bar by bar ----------------------------------------------------------------------

SEND_GAP = 0.36                 # seconds from one cue landing to the next one starting to send
WIRE_HEAD = 0.075               # seconds a frame is on the wire before its first point shows (its header, and rounding)


class Score:
    """The cue list of a song being written. Every method takes a bar (and a beat) and adds what lands there.
    grid: the song's tempo; bar(n, beat): seconds into the song; blackout: seconds of dark before a drop."""

    def __init__(self, grid: Grid, bar, blackout: float = 0.72) -> None:
        self.cues: list[show.Cue] = []
        self.grid, self.bar, self.blackout = grid, bar, blackout

    def _add(self, cue: show.Cue, **tags) -> show.Cue:
        for k, v in tags.items():
            setattr(cue, k, v)
        self.cues.append(cue)
        return cue

    def lead(self, at: float) -> float:
        """Beats since the cue before time `at` (how long there is to send a frame that lands then)."""
        before = [c.at for c in self.cues if c.at < at - 1e-6]
        return min(4.0, (at - max(before)) / self.grid.beat) if before else 4.0

    def last(self, at: float) -> show.Cue | None:
        before = [c for c in self.cues if c.at < at - 1e-6]
        return max(before, key=lambda c: c.at) if before else None

    def fill(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat, if they can be sent in time after the cue before (a list that follows a drawn
        frame needs the mode switch too). Too long a list is thinned to every other step; if even four steps
        cannot make it, the look before simply stays."""
        at, last = self.bar(n, beat), self.last(self.bar(n, beat))
        while True:
            scenes = self.grid.fit(specs, beats) if len(specs) > 1 else self.grid.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            seconds = show.cue_seconds(cue.commands[:1] if chained else cue.commands)
            if last is None or at - seconds - last.at >= SEND_GAP:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 4:
                return None
            specs = specs[::2]

    def beams(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue:
        """A pattern as a Program list locked to `beats`, landing on bar n + beat."""
        scenes = self.grid.fit(specs, beats) if len(specs) > 1 else self.grid.hold(specs[0])
        return self._add(show.program(self.bar(n, beat), label, scenes), scenes=scenes)

    def halves(self, n: float, label: str, first: list[tuple], second: list[tuple]) -> None:
        """Two patterns in one bar: the configuration changes on the half bar."""
        a, _, b = label.partition(" / ")
        head = a.split(": ")[0] + ": " if ": " in a else ""
        self.beams(n, a, first[:len(first) // 2] if len(first) > 4 else first, 2)
        self.beams(n, head + (b or a), second[:len(second) // 2] if len(second) > 4 else second, 2, beat=2)

    def riser(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0,
              between=None):
        scenes = self.grid.riser(lit, beats, start, end, between)
        return self._add(show.program(self.bar(n, beat), label, scenes), scenes=scenes)

    def frame(self, n: float, label: str, points, motion_=None, beat: float = 0, text: str | None = None) -> show.Cue:
        return self._add(show.frame(self.bar(n, beat), label, points, motion_), text=text)

    def words(self, n: float, label: str, text: str, look: Look, beats: float, beat: float = 0, single: bool = True,
              private: bool = False) -> None:
        """A text moment: `text` dressed as `look` (see STYLES), its frames landing on the beat.
        private: keep the words out of the cue's label (the user's own lines are theirs)."""
        quote = "" if private else f" '{text}'"
        lead = self.lead(self.bar(n, beat))
        if cost(text, "Futural") <= self.grid.budget(3):    # short enough for 114 points: sent in a second, so
            lead = min(lead, 3)                             # it stands whole for longer before the next arrives
        for step in text_steps(text, look, self.grid, beats, lead, single):
            self.frame(n, f"{label}:{quote} {step.note} ({look.font}, {look.scheme})", step.points, step.motion,
                       beat + step.beat, text=text)

    def look(self, n: float, look_id: str, beat: float = 0, beats: float = 4, label: str | None = None, **how) -> list[show.Cue]:
        """A look from the shared library (shows/library.py) by its id, landing on bar n + beat and given
        `beats` at the song's tempo: s.look(16, "beam:lattice", colors=("blue", "white"), k=1),
        s.look(24, "icon:heart", beats=4, colors=("red", "white")), s.look(32, "text:coin", beats=8, text=line).
        how: colors, text, k, palette and anything else the entry takes. Returns the cues it added."""
        from shows import library                  # the library wraps this module: imported here, not at the top
        entry = library.get(look_id)
        cues = entry.cues(self.bar(n, beat), grid=self.grid, beats=beats, label=label, **how)
        for cue in cues:
            self._add(cue, **({"text": how.get("text") if entry.kind == "text" else None} if cue.kind == show.FRAME else {}))
        return cues

    def dark(self, at: float, label: str) -> show.Cue:
        return self._add(show.blackout(at, label))

    def drop(self, n: int, label: str, points, motion_, blackout: float | None = None) -> None:
        """`blackout` seconds of dark, then a drawn look that finishes arriving exactly on the downbeat."""
        cue = show.encode(show.frame(self.bar(n), label, points, motion_))
        self.dark(self.bar(n) - cue.seconds - (self.blackout if blackout is None else blackout), f"blackout before bar {n}")
        self._add(cue, text=None)

    def paced(self, label: str, parts: list[tuple[float, list]], motion_=None, dark: float = 0.0,
              text: str | None = None) -> show.Cue:
        """One frame whose parts start arriving at their own times (seconds into the song): see `paced`."""
        points, at = paced(parts, dark)
        return self._add(show.frame(at, label, points, motion_), text=text)

    def room(self, at: float) -> int:
        """The most points a frame landing at `at` seconds may have, given the cue before it (the 0.3 s command
        gap, a little slack, and whole 20-byte writes)."""
        before = [c.at for c in self.cues if c.at < at - 1e-6]
        if not before:
            return POINT_LIMIT
        writes = int((at - max(before) - CUE_GAP) / WRITE_SECONDS)
        return max(0, min(POINT_LIMIT, (writes * WRITE_BYTES - FRAME_BYTES) // POINT_BYTES))

    def slam(self, n: float, label: str, points, motion_=None, dark: float | None = None, beat: float = 0) -> show.Cue:
        """A drop with no time for a blackout cue: one frame that is dark first (blanked points) and then the
        look, complete exactly on bar n + beat. dark: seconds; None = as long as the wire allows after the cue
        before, up to the score's blackout. A look too big for the room it has is thinned."""
        at = self.bar(n, beat)
        room = self.room(at)
        points = hard_fit(points, room)
        most = (room - len(points)) / WIRE
        dark = min(self.blackout, most) if dark is None else min(dark, most)
        return self.paced(label, [(at - len(points) / WIRE, points)], motion_, dark)

    def sing(self, onset: float, label: str, points, motion_=None, lead: float = 0.1, text: str | None = None) -> show.Cue:
        """A line that writes itself in as it is sung: its first point goes out `lead` beats before the vocal
        `onset` (seconds), the rest follow at the wire's pace."""
        return self.paced(label, [(onset - lead * self.grid.beat, points)], motion_, text=text)

    def picture(self, label: str, parts: list[tuple], motion_=None, text: str | None = None, **tags) -> show.Cue:
        """Pictures (or words) ON the words that name them, in one frame: parts = [(onset, points)] or
        [(onset, points, "write")], in order, `onset` the seconds into the song at which the word is sung. A
        part is WHOLE as its word starts (it traces in just before, where the singer draws breath); a "write"
        part starts at its onset instead and writes itself in while it is sung (for a run of words). Parts
        stay up together under one firmware motion; for a different motion, or to replace the picture, call
        again (the second frame needs `room`: a third of a second after the first lands, plus its own length).
        The cue gets `lands`: [(onset, index of the point that should be out then, how)], which a test can
        hold to the vocal. tags: anything else to set on the cue (a role, the icons' names). A frame that reaches
        past the drawable area is shrunk about the centre until it fits."""
        reach = max((max(abs(p[0]), abs(p[1])) for _, points, *_ in parts for p in points), default=0)
        if reach > art.PROJECTOR_LIMIT:
            parts = [(onset, art.shift(points, scale=(art.PROJECTOR_LIMIT - 2) / reach), *how) for onset, points, *how in parts]
        timed, hows = [], []
        for onset, points, *how in parts:
            hows.append(how[0] if how else "whole")
            timed.append((onset - (0 if hows[-1] == "write" else len(points) / WIRE), points))
        points, at, spans = paced_parts(timed)
        lands = [(onset, first if how == "write" else last, how) for (onset, *_), (first, last), how in zip(parts, spans, hows)]
        return self._add(show.frame(at, label, points, motion_), text=text, lands=lands, **tags)
