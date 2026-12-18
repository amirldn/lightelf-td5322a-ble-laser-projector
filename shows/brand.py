"""Brand pack: the A-Knot logo, the wordmark and party-name looks for the whole night.

Artwork and the party name come from shows/settings.py (placeholder knot if the SVGs are missing).

Design language (laser-native, minimal, modern):
  * thin single-stroke type, lots of empty space, one idea per frame;
  * colour as a gradient across the mark rather than flat fills (each point
    carries its own colour, so a frame can blend cyan -> blue -> purple);
  * echoes, brackets and rings framing the mark like a viewfinder or badge;
  * motion comes only from the projector (coin flip, flip, zoom, scroll, warp),
    so every look is ONE frame sent once.

Each look is a function returning points; SET_PIECES are short sequences of
Steps (a few frames with a little arc: dark -> reveal -> motion). The night
plan turns Steps into show cues and decides when they play.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from lightelf import art
from shows.nye_countdown import logo, pts, two_line_name, words
from shows import settings
from shows.settings import LOGO_MARK as KNOT, LOGO_SIGNATURE as SIGNATURE, LOGO_WORDMARK as WORDMARK, PARTY_NAME

C = art.COLORS

PALETTES = {  # gradient bands, first = left/top
    "ice": ("cyan", "blue", "purple"),
    "sunset": ("yellow", "red", "purple"),
    "jungle": ("green", "cyan", "yellow"),
    "neon": ("purple", "red", "yellow"),
    "mono": ("white",),
    "fire": ("yellow", "red"),
    "aqua": ("cyan", "blue"),
    "royal": ("purple", "blue"),
    "gold": ("white", "yellow"),
    "rainbow": ("red", "yellow", "green", "cyan", "blue", "purple"),
}

# Motions that have been seen working on this unit. The DMX-table guesses
# (2D rotation, draw-on, scaling pulse) stay out until they are tested.
MOTIONS = {
    "still": None,
    "coin": {8: 160},
    "coin_fast": {8: 210},
    "flip": {7: 170},
    "zoom": {7: 170, 8: 170},
    "ticker": {9: 150},
    "rise": {10: 140},
    "warp": {11: 140},
    "coin_slow": {8: 138},
    "coin_mid": {8: 185},
    "coin_max": {8: 235},
    "zoom_fast": {7: 220, 8: 220},
    "tumble": {7: 150, 8: 205},
    "wave": {11: 100},
    "wave_ticker": {9: 150, 11: 110},
    "chaos": {7: 170, 8: 220, 11: 150},
}


# --- colour ---------------------------------------------------------------------

def gradient(points: list[list[int]], palette: str = "ice", axis: int = 0) -> list[list[int]]:
    """Recolour the lit points in bands along x (axis 0) or y (axis 1)."""
    colors = [C[c] for c in PALETTES[palette]]
    lit = [p[axis] for p in points if p[2]]
    lo, hi = min(lit), max(lit)
    span = (hi - lo) or 1
    out = []
    for p in points:
        if p[2]:
            band = min(len(colors) - 1, int((p[axis] - lo) / span * len(colors)))
            if axis == 1:  # top band first
                band = len(colors) - 1 - band
            p = [p[0], p[1], colors[band], p[3]]
        out.append(p)
    return out


# --- looks ------------------------------------------------------------------------

def knot(color: str = "white", size: int = 560, y: int = 0, budget: int = 100):
    return logo(KNOT, color, size=size, y=y, budget=budget)


def knot_gradient(palette: str = "ice", axis: int = 1):
    return gradient(knot(), palette, axis)


def knot_echo(back: str = "cyan", front: str = "white"):
    """Offset-print look: the mark twice, the back copy nudged down-right in another colour."""
    return art.combine(art.shift(knot(back, size=520, budget=70), dx=22, dy=-22), knot(front, size=520, budget=70))


def knot_badge(palette: str = "ice"):
    """The mark inside a ring, like an enamel pin."""
    ring = pts([art.circle(320, segments=36)], PALETTES[palette][-1])
    return art.combine(gradient(knot(size=440, budget=90), palette, 1), ring)


def knot_viewfinder(mark: str = "white", corners: str = "cyan"):
    """The mark framed by four corner brackets (camera viewfinder)."""
    r, arm = 300, 90
    brackets = [[[sx * (r - arm), sy * r], [sx * r, sy * r], [sx * r, sy * (r - arm)]]
                for sx in (-1, 1) for sy in (-1, 1)]
    return art.combine(knot(mark, size=420, budget=100), pts(brackets, corners))


def knot_pair(colors=("cyan", "purple")):
    """Two full-detail marks side by side; with the ticker motion they scroll past like a logo band.
    (Three in one frame forces ~48 points each, which bends the corners into arrows.)"""
    parts = [art.shift(knot(c, size=250, budget=63), dx=dx) for c, dx in zip(colors, (-170, 170))]
    return art.combine(*parts)


def wordmark(color: str = "white", size: int = 620, y: int = 0):
    """The wordmark SVG; without one, the first word of the party name (a wide, short shape, as a wordmark is)."""
    if not (settings.LOGO_DIR / WORDMARK).is_file():
        return words(PARTY_NAME.split()[0], color, 90, y=y, budget=90)
    return logo(WORDMARK, color, size=size, y=y, budget=110)


def lockup(mark: str = "white", word: str = "cyan"):
    """A-Knot over the wordmark: the full signature."""
    return art.combine(knot(mark, size=300, y=110, budget=62), wordmark(word, size=440, y=-170))


def year_lockup(year: str, palette: str = "ice"):
    return art.combine(gradient(knot(size=320, y=100, budget=80), palette, 1),
                       words(year, PALETTES[palette][-1], 100, y=-185))


def party_lockup(top: str = "white", bottom: str = "yellow"):
    return two_line_name(top, bottom, 160, 85)


def party_stack(colors=("cyan", "white", "purple")):
    """The last three words of the party name stacked: big editorial type."""
    lines = PARTY_NAME.split()[-3:]
    ys = [190 - 380 * i / max(1, len(lines) - 1) for i in range(len(lines))] if len(lines) > 1 else [0]
    return art.combine(*[words(t, c, 150, y=y) for t, y, c in zip(lines, ys, colors)])


def party_ticker(color: str = "cyan"):
    return words(PARTY_NAME, color, 120)


# --- more A-Knot looks ---------------------------------------------------------------

def knot_halo(mark: str = "white", halo: str = "yellow", rays: int = 12):
    """The mark radiating: short rays all round it, like a sun or a struck bell."""
    return art.combine(knot(mark, size=400, budget=96), pts(art.rays(rays, 285, 335, rotate_deg=90 + 180 / rays), halo))


def knot_framed(sides: int = 6, mark: str = "white", frame: str = "cyan"):
    """The mark inside a polygon: hexagon (a nut), diamond, or triangle."""
    size, y = {3: (230, -55), 4: (300, -10)}.get(sides, (410, -15))
    return art.combine(knot(mark, size=size, y=y, budget=100), pts([art.polygon(335, sides)], frame, steps=3))


def knot_target(mark: str = "white", rings=("blue", "cyan")):
    """The mark at the centre of two rings: on the wall a roundel, in haze the mark at the end of a tunnel."""
    return art.combine(knot(mark, size=370, y=-20, budget=90), pts([art.circle(330, segments=28)], rings[0]),
                       pts([art.circle(262, segments=24)], rings[1]))


def knot_partial(fraction: float, color: str = "white"):
    """The first part of the mark's line, for a draw-on in three beats."""
    full = knot(color)
    cut = max(4, int(len(full) * fraction))
    while cut < len(full) and full[cut][2] == 0:   # never end on a travel point
        cut += 1
    return full[:cut]


def knot_rainbow(axis: int = 0):
    return gradient(knot(), "rainbow", axis)


# --- type ----------------------------------------------------------------------------------

def ring_text(message: str, color: str = "white", radius: float = 255, height: float = 74, start_deg: float | None = None,
              budget: int = art.DRAW_POINT_BUDGET, fill: float | None = None, max_height: float = 84):
    """Text bent round a circle, reading clockwise, centred on the top (or starting at start_deg).
    fill=0.9 sizes the letters so the text takes that fraction of the whole circle; a message too short to
    fill it at a sensible letter size is repeated round the ring."""
    from lightelf.hershey import render_text_segments

    def measure(text):
        strokes = render_text_segments(text, "Futural", height=height)
        xs = [p[0] for stroke in strokes for p in stroke]
        return strokes, (max(xs) - min(xs)) or 1.0

    strokes, width = measure(message)
    if fill:
        arc = fill * 2 * math.pi * radius
        repeats = max(1, math.ceil(arc / width * height / max_height - 0.25))
        if repeats > 1:
            strokes, width = measure("   ".join([message] * repeats))
        grow = arc / width
        strokes = [[[x * grow, y * grow] for x, y in stroke] for stroke in strokes]
    xs = [p[0] for stroke in strokes for p in stroke]
    ys = [p[1] for stroke in strokes for p in stroke]
    x0, width, y_mid = min(xs), (max(xs) - min(xs)) or 1.0, (max(ys) + min(ys)) / 2
    radius = min(radius, 336 - (max(ys) - min(ys)) / 2)     # the tops of the letters stay inside the safe area
    span = min(width / radius, 2 * math.pi * 0.94)          # radians of arc the text takes
    first = math.radians(start_deg) if start_deg is not None else math.pi / 2 + span / 2
    bent = []
    for stroke in strokes:
        out = []
        for x, y in stroke:
            angle = first - (x - x0) / width * span
            r = radius + (y - y_mid)
            out.append([r * math.cos(angle), r * math.sin(angle)])
        bent.append(out)
    return pts(bent, color, budget=budget)


def name_ring(color: str = "white", inner: str | None = "cyan"):
    """The whole party name round a ring, like the label on a record."""
    name = PARTY_NAME.split()
    while len(name) > 1 and len(" ".join(name)) > 24:     # ~160 points draw about 24 legible letters: keep the last words
        name = name[1:]
    text = ring_text(" ".join(name), color, radius=255, fill=0.9, budget=140 if inner else 160)
    return art.combine(text, pts([art.circle(150, segments=18)], inner)) if inner else text


def knot_roundel(text: str, mark: str = "white", color: str = "cyan"):
    """The mark with a short word arched over it (a year, 'NYE')."""
    return art.combine(knot(mark, size=300, y=-40, budget=84), ring_text(text, color, radius=285, height=64, budget=90))


def name_words() -> list[str]:
    return PARTY_NAME.split()


def big_word(word: str, color: str, font: str = "Futural", budget: int = 60):
    """One word as large as it goes (kinetic type: one word per beat)."""
    return words(word, color, 230 if len(word) <= 4 else 170, font=font, budget=budget)


def name_crawl(colors=("yellow", "white", "cyan", "purple")):
    """The party name as a title crawl: one word a line, each line smaller and higher than the last."""
    lines = name_words()
    parts = []
    for i, word in enumerate(lines):                       # first word at the top: furthest away, smallest
        depth = 1 - i / max(1, len(lines) - 1)             # 1 = far, 0 = near
        scale = 1 - 0.6 * depth
        y = -235 + 490 * depth ** 0.7
        parts.append(art.shift(words(word, colors[i % len(colors)], 125), scale=scale, dy=y))
    return art.combine(*parts)


def name_echo(palette: str = "ice"):
    """The first word three times, stacked, in the palette's three colours: a poster."""
    word = name_words()[0]
    colors = (PALETTES[palette] * 3)[:3]
    return art.combine(*[words(word, c, 140, y=y, budget=53) for c, y in zip(colors, (190, 0, -190))])


def initial_badge(mark: str = "white", frame: str = "cyan"):
    """The party's initial, big, in a hexagon."""
    return art.combine(words(PARTY_NAME[0], mark, 330, font="Roman Duplex", budget=70),
                       pts([art.polygon(335, 6)], frame, steps=3))


# --- set pieces -----------------------------------------------------------------

@dataclass
class Step:
    label: str
    points: list | None          # a drawn frame; None (and no scenes) = blackout
    motion: dict | None
    hold: float                  # seconds this look stays up
    scenes: list | None = None   # instead of points: a Program scene list the projector plays by itself


def seq(name: str, hold: float, label: str | None = None) -> Step:
    """A keyframed Program sequence from shows/choreo.py as a Step."""
    from shows import choreo
    return Step(label or choreo.SEQUENCES[name][3], None, None, hold, choreo.scenes(name))


def prog(label: str, group: str, picture: int, hold: float, **channels) -> Step:
    """One Program graphic with stacked motions as a Step."""
    from lightelf.program import Scene
    return Step(label, None, None, hold, [Scene(group, picture, 25, channels)])


def _s(label, points, motion="still", hold=10.0) -> Step:
    return Step(label, points, MOTIONS[motion], hold)


def dark(hold: float = 2.0) -> Step:
    return Step("dark beat", None, None, hold)


def logo_sting(palette="ice"):
    return [dark(2), _s("A-Knot traces in", knot(), hold=5),
            _s(f"A-Knot {palette} gradient, coin flip", knot_gradient(palette), "coin", 16)]


def signature_reveal(palette="ice"):
    return [dark(2), _s("A-Knot", knot(PALETTES[palette][0]), hold=4),
            _s("A-Knot + wordmark lockup", lockup(PALETTES[palette][0], PALETTES[palette][-1]), hold=8),
            _s(f"{PARTY_NAME}, coin", party_lockup(), "coin", 14)]


def viewfinder(palette="ice"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [_s("Viewfinder A-Knot", knot_viewfinder("white", a), hold=6),
            _s("Viewfinder zoom pulse", knot_viewfinder(a, b), "zoom", 14)]


def echo(palette="ice"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [_s("Offset-print knot, zoom pulse", knot_echo(a, "white"), "zoom", 14),
            _s("Gradient knot, warp", knot_gradient(palette), "warp", 10)]


def badge(palette="ice"):
    return [_s("Badge: A-Knot in a ring, coin", knot_badge(palette), "coin", 16)]


def ticker(palette="ice"):
    a, b, c = (PALETTES[palette] * 3)[:3]
    return [_s(f"{PARTY_NAME} ticker", party_ticker(a), "ticker", 18),
            _s("Logo band ticker", knot_pair((a, c)), "ticker", 14)]


def stack(palette="ice"):
    a, b, c = (PALETTES[palette] * 3)[:3]
    return [_s("Party name, stacked", party_stack((a, "white", c)), hold=8),
            _s("Party name, stacked, flip", party_stack((c, a, b)), "flip", 12)]


def year(year_text: str, palette="ice"):
    return [dark(2), _s(f"A-Knot + {year_text}", year_lockup(year_text, palette), hold=6),
            _s(f"A-Knot + {year_text}, coin", year_lockup(year_text, palette), "coin_fast", 12)]


def knot_ignition(palette="ice"):
    """Still, then faster and faster, a dark beat, and the mark returns in colour: one look with an arc."""
    a = PALETTES[palette][0]
    return [dark(2.5), _s("A-Knot traces in", knot(), hold=5), _s("A-Knot turns, slowly", knot(), "coin_slow", 9),
            _s("A-Knot turns faster", knot(a), "coin_mid", 7), _s("A-Knot spins", knot(a), "coin_max", 6), dark(1.2),
            _s(f"A-Knot, {palette} gradient, still", knot_gradient(palette), hold=5),
            _s("A-Knot breathes", knot_gradient(palette), "zoom", 10)]


def knot_build(palette="ice"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [dark(2), _s("A-Knot: the first stroke", knot_partial(0.34), hold=1.4),
            _s("A-Knot: two thirds", knot_partial(0.67), hold=1.4), _s("A-Knot: complete", knot(), hold=4),
            _s("A-Knot with a halo", knot_halo("white", a), hold=5), _s("Halo, zoom pulse", knot_halo(a, b), "zoom", 12)]


def knot_gallery(palette="ice"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [_s("A-Knot in a hexagon, coin", knot_framed(6, "white", a), "coin", 12),
            _s("A-Knot at the end of a tunnel", knot_target("white", (b, a)), "zoom", 12),
            _s("A-Knot in a diamond, tumble", knot_framed(4, a, b), "tumble", 10)]


def knot_spectrum(palette="ice"):
    """After midnight only: the mark in every colour."""
    return [dark(1.5), _s("A-Knot in every colour", knot_rainbow(), hold=4),
            _s("Rainbow A-Knot, coin", knot_rainbow(1), "coin_mid", 10),
            _s("Rainbow A-Knot, chaos spin", knot_rainbow(), "chaos", 10)]


def kinetic_name(palette="ice"):
    """The party name one word per beat, then whole."""
    colors = (PALETTES[palette] * 4)[:len(name_words())] if len(PALETTES[palette]) > 1 else ("white",) * 9
    beats = [_s(f"Kinetic type: word {n + 1}", big_word(w, c), hold=1.3)
             for n, (w, c) in enumerate(zip(name_words(), colors))]
    return [dark(1.5), *beats, _s(f"{PARTY_NAME}, coin", party_lockup(), "coin", 12)]


def record_label(palette="ice"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [_s("Party name round a ring", name_ring("white", a), hold=8),
            _s("The ring turns over", name_ring(a, b), "coin_slow", 14)]


def title_crawl(palette="ice"):
    """The name as a title card that grows down the page (small to large), then ripples.
    (A vertical scroll turns text upside down on this projector, so the 'crawl' is in the layout, not the motion.)"""
    return [dark(1.5), _s("Title card: the name, growing down the page", name_crawl(), hold=7),
            _s("Title card, a slow wave through it", name_crawl(), "wave", 13)]


def poster(palette="ice"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [_s("Poster: first word x3", name_echo(palette), hold=6), _s("Poster, flip", name_echo(palette), "flip", 10),
            _s("Initial in a hexagon, zoom", initial_badge("white", a), "zoom", 10)]


def wave_ticker(palette="ice"):
    a = PALETTES[palette][0]
    return [_s(f"{PARTY_NAME} ticker, riding a wave", party_ticker(a), "wave_ticker", 18)]


def knot_overdrive(palette="neon"):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [_s("A-Knot, top speed", knot(a), "coin_max", 8), _s("A-Knot in a diamond, tumble", knot_framed(4, "white", b), "tumble", 9),
            dark(1.0), _s("A-Knot at the end of a tunnel, fast zoom", knot_target(a, (b, "white")), "zoom_fast", 9),
            _s("Offset-print knot, zoom pulse", knot_echo(b, "white"), "zoom", 9)]


def knot_still(palette="ice"):
    """Energy 1: the mark, barely moving."""
    return [dark(2.5), _s("A-Knot traces in", knot(), hold=12), _s("A-Knot, a slow wave through it", knot_gradient(palette), "wave", 20)]


def name_storm(palette="neon"):
    colors = (PALETTES[palette] * 4)[:len(name_words())]
    beats = [_s(f"Kinetic type: word {n + 1}", big_word(w, c), hold=0.9) for n, (w, c) in enumerate(zip(name_words(), colors))]
    return [*beats, _s(f"{PARTY_NAME}, fast zoom", party_lockup(colors[0], "white"), "zoom_fast", 9),
            _s("Party name, stacked, tumble", party_stack(tuple((PALETTES[palette] * 3)[:3])), "tumble", 9)]


SET_PIECES = {  # name -> (factory, energy 1-5, tags)
    "knot_overdrive": (knot_overdrive, 4, {"brand", "knot", "peak"}),
    "knot_still": (knot_still, 1, {"brand", "knot", "calm"}),
    "name_storm": (name_storm, 4, {"brand", "party", "type", "peak"}),
    "logo_sting": (logo_sting, 3, {"brand", "sting"}),
    "signature_reveal": (signature_reveal, 2, {"brand", "party"}),
    "viewfinder": (viewfinder, 3, {"brand"}),
    "echo": (echo, 4, {"brand"}),
    "badge": (badge, 3, {"brand"}),
    "ticker": (ticker, 3, {"brand", "party"}),
    "stack": (stack, 3, {"brand", "party"}),
    "knot_ignition": (knot_ignition, 3, {"brand", "knot"}),
    "knot_build": (knot_build, 2, {"brand", "knot"}),
    "knot_gallery": (knot_gallery, 3, {"brand", "knot"}),
    "knot_spectrum": (knot_spectrum, 5, {"brand", "knot", "reserved"}),
    "kinetic_name": (kinetic_name, 3, {"brand", "party", "type"}),
    "record_label": (record_label, 2, {"brand", "party", "type"}),
    "title_crawl": (title_crawl, 2, {"brand", "party", "type"}),
    "poster": (poster, 3, {"brand", "party", "type"}),
    "wave_ticker": (wave_ticker, 3, {"brand", "party", "type"}),
}


def all_looks() -> list[tuple[str, list, dict | None]]:
    """Every distinct look, for previews and validation."""
    out = []
    for name, (factory, _, _) in SET_PIECES.items():
        for palette in ("ice", "sunset", "neon"):
            for step in factory(palette):
                if step.points is not None:
                    out.append((f"{name}/{palette}: {step.label}", step.points, step.motion))
    for y in ("2026", "2027"):
        for step in year(y):
            if step.points is not None:
                out.append((f"year/{y}: {step.label}", step.points, step.motion))
    return out
