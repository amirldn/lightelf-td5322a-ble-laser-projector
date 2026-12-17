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

from dataclasses import dataclass

from lightelf import art
from shows.nye_countdown import logo, pts, two_line_name, words
from shows.settings import LOGO_MARK as KNOT, LOGO_SIGNATURE as SIGNATURE, LOGO_WORDMARK as WORDMARK, PARTY_NAME

C = art.COLORS

PALETTES = {  # gradient bands, first = left/top
    "ice": ("cyan", "blue", "purple"),
    "sunset": ("yellow", "red", "purple"),
    "jungle": ("green", "cyan", "yellow"),
    "neon": ("purple", "red", "yellow"),
    "mono": ("white",),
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
    """NYE / FLAT / PARTY stacked: big editorial type."""
    lines = (("NYE", 190), ("FLAT", 0), ("PARTY", -190))
    return art.combine(*[words(t, c, 150, y=y) for (t, y), c in zip(lines, colors)])


def party_ticker(color: str = "cyan"):
    return words(PARTY_NAME, color, 120)


# --- set pieces -----------------------------------------------------------------

@dataclass
class Step:
    label: str
    points: list | None          # None = blackout
    motion: dict | None
    hold: float                  # seconds this look stays up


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
    return [_s("NYE / FLAT / PARTY", party_stack((a, "white", c)), hold=8),
            _s("NYE / FLAT / PARTY flip", party_stack((c, a, b)), "flip", 12)]


def year(year_text: str, palette="ice"):
    return [dark(2), _s(f"A-Knot + {year_text}", year_lockup(year_text, palette), hold=6),
            _s(f"A-Knot + {year_text}, coin", year_lockup(year_text, palette), "coin_fast", 12)]


SET_PIECES = {  # name -> (factory, energy 1-5, tags)
    "logo_sting": (logo_sting, 3, {"brand", "sting"}),
    "signature_reveal": (signature_reveal, 2, {"brand", "party"}),
    "viewfinder": (viewfinder, 3, {"brand"}),
    "echo": (echo, 4, {"brand"}),
    "badge": (badge, 3, {"brand"}),
    "ticker": (ticker, 3, {"brand", "party"}),
    "stack": (stack, 3, {"brand", "party"}),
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
