"""Haze looks: frames designed to be seen as beams in the air, not as pictures on the wall.

In haze a laser's path is visible, so geometry turns three-dimensional:
  a line   -> a flat SHEET of light       (scroll it and the sheet sweeps)
  a circle -> a hollow CONE                (zoom-pulse it and the cone breathes)
  rays     -> a FAN of beams               (coin-flip it and the fan swings)
  dots     -> separate BEAMS               (few points = more dwell = brighter beams)
Low point counts are the point here: they send fast and every beam stays bright.

Safety: aim the projector so beams pass ABOVE head height (tilt it up at the
ceiling or a high wall). Never let sheets, fans or dot beams sweep across faces.
"""

from __future__ import annotations

import math

from lightelf import art
from shows.brand import Step
from shows.nye_countdown import pts

MOTIONS = {
    "still": None,
    "sweep_y": {10: 140},          # sheet sweeps up/down
    "sweep_x": {9: 140},           # sheet / beams sweep sideways
    "ripple": {11: 110},           # wave rolls through the sheet
    "swing": {8: 150},             # fan / ring swings in 3D
    "swing_fast": {8: 210},
    "scissor": {7: 170},
    "breathe": {7: 160, 8: 160},   # cone grows and shrinks
}


def _dot(x: float, y: float) -> list:
    return [[x, y], [x + 2, y]]     # a near-zero stroke: the galvos dwell, the beam is bright


def sheet(color="green", y=0, half=320, vertical=False):
    line = [[0, -half], [0, half]] if vertical else [[-half, y], [half, y]]
    return pts([line], color, steps=6)


def fan(color="cyan", count=9, spread=120, length=380):
    """Beams fanning up from one point near the bottom edge."""
    base = (0, -300)  # with spread 120 and length 380 the outer beams end at |x| = 329
    strokes = []
    for i in range(count):
        a = math.radians(90 - spread / 2 + spread * i / (count - 1))
        strokes.append([[base[0], base[1]], [base[0] + length * math.cos(a), base[1] + length * math.sin(a)]])
    return pts(strokes, color, steps=2)


def scissor(a="green", b="purple"):
    return art.combine(pts([[[-320, -260], [320, 260]]], a, steps=5), pts([[[-320, 260], [320, -260]]], b, steps=5))


def cone(color="cyan", radius=260):
    return pts([art.circle(radius, segments=36)], color, steps=2)


def tunnel(colors=("blue", "cyan", "white")):
    return art.combine(*[pts([art.circle(r, segments=28)], c, steps=2) for r, c in zip((300, 200, 100), colors)])


def beam_row(color="green", count=9):
    return pts([_dot(-300 + 600 * i / (count - 1), 0) for i in range(count)], color, steps=2)


def beam_ring(color="cyan", count=12, radius=260):
    return pts([_dot(radius * math.cos(2 * math.pi * i / count), radius * math.sin(2 * math.pi * i / count))
                for i in range(count)], color, steps=2)


def _s(label, points, motion="still", hold=12.0) -> Step:
    return Step(label, points, MOTIONS[motion], hold)


# Single looks the night can drop in as fill (name -> (factory, energy, motion)).
LOOKS = {
    "light_sheet_sweep": (lambda: sheet("green"), 3, "sweep_y"),
    "scanning_wall": (lambda: sheet("cyan", vertical=True), 3, "sweep_x"),
    "liquid_sky": (lambda: sheet("blue", y=120), 2, "ripple"),
    "fan_swing": (lambda: fan("cyan"), 4, "swing"),
    "scissor_planes": (lambda: scissor(), 4, "scissor"),
    "breathing_cone": (lambda: cone("cyan"), 2, "breathe"),
    "tunnel": (lambda: tunnel(), 3, "breathe"),
    "beam_sweep": (lambda: beam_row("green"), 4, "sweep_x"),
    "beam_vortex": (lambda: beam_ring("purple"), 5, "swing_fast"),
}


def look_step(name: str, hold: float) -> Step:
    factory, _, motion = LOOKS[name]
    return _s(name.replace("_", " "), factory(), motion, hold)


def haze_calm():
    return [_s("Liquid sky: a rippling sheet overhead", sheet("blue", y=120), "ripple", 20),
            _s("Breathing cone", cone("cyan"), "breathe", 16)]


def haze_sweep():
    return [_s("Light sheet sweeps the room", sheet("green"), "sweep_y", 12),
            _s("Fan of beams swings", fan("cyan"), "swing", 12),
            _s("Breathing cone", cone("purple"), "breathe", 12),
            _s("Scissoring planes", scissor(), "scissor", 10)]


def beam_storm():
    return [_s("Beams sweep sideways", beam_row("green"), "sweep_x", 10),
            _s("Beam vortex", beam_ring("purple"), "swing_fast", 10),
            _s("Tunnel breathes", tunnel(), "breathe", 10),
            Step("dark beat", None, None, 1.5),
            _s("Fan swings fast", fan("white"), "swing_fast", 10)]


SET_PIECES = {
    "haze_calm": (haze_calm, 2, {"beam", "haze", "calm"}),
    "haze_sweep": (haze_sweep, 4, {"beam", "haze"}),
    "beam_storm": (beam_storm, 5, {"beam", "haze", "peak"}),
}
