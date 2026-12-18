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
from shows.brand import Step, prog, seq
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
    "breathe_slow": {7: 140, 8: 140},
    "swell": {11: 70},             # the faintest wave: a sheet that is only just alive
    "sweep_y_slow": {10: 132},
    "sweep_x_fast": {9: 200},
    "storm": {8: 200, 11: 130},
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


def double_sheet(top="blue", bottom="cyan", gap=170):
    """A ceiling and a floor of light."""
    return art.combine(sheet(top, y=gap), sheet(bottom, y=-gap))


def ladder(colors=("blue", "cyan", "white", "cyan", "blue")):
    """Five sheets stacked like the rungs of a ladder: sweep it and they climb through the room."""
    ys = [-260 + 520 * i / (len(colors) - 1) for i in range(len(colors))]
    return art.combine(*[pts([[[-300, y], [300, y]]], c, steps=3) for y, c in zip(ys, colors)])


def harp(color="green", strings=7, accent="white"):
    """Vertical strings of light; the middle one is the accent colour."""
    xs = [-300 + 600 * i / (strings - 1) for i in range(strings)]
    return art.combine(*[pts([[[x, -300], [x, 300]]], accent if i == strings // 2 else color, steps=3)
                         for i, x in enumerate(xs)])


def vee(a="cyan", b="cyan", spread=50):
    """Two beams leaving one point: a searchlight V."""
    arm = lambda sign, c: pts([[[0, -300], [sign * 600 * math.sin(math.radians(spread / 2)), 300]]], c, steps=4)
    return art.combine(arm(-1, a), arm(1, b))


def portal(colors=("purple", "blue", "cyan"), sides=4):
    """Nested squares (or any polygon): a corridor of light."""
    return art.combine(*[pts([art.polygon(r, sides, rotate_deg=45 if sides == 4 else 90)], c, steps=2)
                         for r, c in zip((330, 225, 120), colors)])


def wave_sheet(color="blue", cycles=1.5, amp=90, y=60):
    """A sheet with a slow swell in it; scrolled, the swell travels down the room."""
    line = [[-320 + 640 * i / 24, y + amp * math.sin(2 * math.pi * cycles * i / 24)] for i in range(25)]
    return pts([line], color, steps=2)


def helix(a="cyan", b="purple", cycles=2.0, amp=150):
    """Two waves in opposite phase: a double helix lying across the room."""
    wave = lambda sign: [[-320 + 640 * i / 24, sign * amp * math.sin(2 * math.pi * cycles * i / 24)] for i in range(25)]
    return art.combine(pts([wave(1)], a, steps=2), pts([wave(-1)], b, steps=2))


def asterisk(colors=("red", "white", "blue"), length=320):
    """Three sheets crossing at one line."""
    strokes = [[[-length * math.cos(math.radians(a)), -length * math.sin(math.radians(a))],
                [length * math.cos(math.radians(a)), length * math.sin(math.radians(a))]] for a in (0, 60, 120)]
    return art.combine(*[pts([s_], c, steps=4) for s_, c in zip(strokes, colors)])


def sunburst(color="yellow", count=14, inner=40, outer=320):
    """Beams in every direction from one bright point."""
    return pts(art.rays(count, inner, outer), color, steps=2)


def gate(color="white", accent="cyan"):
    """A doorway of light: two posts and a lintel, with a threshold line."""
    return art.combine(pts([[[-200, -300], [-200, 280], [200, 280], [200, -300]]], color, steps=4),
                       pts([[[-320, -300], [320, -300]]], accent, steps=4))


def corkscrew(color="cyan", turns=3.0):
    """A spiral: in haze a corkscrew you can look down."""
    n = 60
    return pts([[[300 * (i / n) * math.cos(2 * math.pi * turns * i / n), 300 * (i / n) * math.sin(2 * math.pi * turns * i / n)]
                 for i in range(4, n + 1)]], color, steps=2)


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
    "ceiling_and_floor": (lambda: double_sheet(), 1, "swell"),
    "ladder_climb": (lambda: ladder(), 3, "sweep_y"),
    "laser_harp": (lambda: harp(), 2, "ripple"),
    "harp_sweep": (lambda: harp("purple", 5, "cyan"), 4, "sweep_x_fast"),
    "searchlights": (lambda: vee(), 3, "swing"),
    "portal": (lambda: portal(), 3, "breathe"),
    "triangle_corridor": (lambda: portal(("red", "purple", "blue"), 3), 4, "swing_fast"),
    "rolling_swell": (lambda: wave_sheet(), 1, "sweep_x"),
    "double_helix": (lambda: helix(), 3, "sweep_x"),
    "helix_storm": (lambda: helix("red", "yellow", 3.0, 120), 5, "storm"),
    "three_planes": (lambda: asterisk(), 4, "swing"),
    "sunburst_breathe": (lambda: sunburst(), 3, "breathe_slow"),
    "gateway": (lambda: gate(), 2, "breathe_slow"),
    "corkscrew": (lambda: corkscrew(), 3, "swing"),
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


# --- authored haze scenes: each goes still -> slow -> build, with dark beats (docs/show-craft.md B, C) ---

def dark(hold=2.0) -> Step:
    return Step("dark beat", None, None, hold)


def horizon_line(color="blue"):
    """One line. Held still it is a ceiling; the haze does the rest."""
    return [dark(2), _s("One sheet of light, still", sheet(color, y=40), "still", 18),
            _s("The sheet begins to swell", sheet(color, y=40), "swell", 18),
            _s("It rises and falls", sheet(color, y=40), "sweep_y_slow", 20)]


def liquid_sky_suite(color="blue", second="cyan"):
    return [_s("Liquid sky: a rippling sheet overhead", sheet(color, y=120), "ripple", 20),
            _s("A swell rolls down the room", wave_sheet(color), "sweep_x", 18),
            _s("Ceiling and floor", double_sheet(color, second), "swell", 18),
            seq("liquid_sky", 24)]


def cone_suite(color="cyan"):
    return [dark(2), _s("A ring: a cone of light, still", cone(color), "still", 12),
            seq("cone_breath", 20), _s("Tunnel breathes", tunnel(), "breathe_slow", 16),
            prog("Ring orbiting in 3D", "arcs", 0, 16, hmove=140, vmove=220)]


def lighthouse_keeper():
    return [dark(2), seq("lighthouse", 24), seq("metronome", 14), seq("blade", 12), dark(1.5),
            _s("Three planes swing", asterisk(), "swing", 12)]


def laser_harp(color="green"):
    return [_s("Laser harp: strings of light", harp(color), "still", 10),
            _s("The strings tremble", harp(color), "ripple", 14),
            seq("finger_beams", 14), _s("Harp sweeps", harp("purple", 5, "cyan"), "sweep_x_fast", 12)]


def tunnel_vision():
    return [_s("Portal", portal(), "still", 8), _s("Portal breathes", portal(), "breathe", 12),
            seq("tunnel_run", 10), seq("octagon_gate", 10), dark(1.5),
            seq("tunnel_fall", 8), _s("Target, slow wave", tunnel(), "ripple", 12)]


def searchlight_sweep():
    return [_s("Searchlights", vee("white", "white"), "still", 8), _s("Searchlights cross", vee(), "swing", 14),
            seq("fan_build", 14), _s("Fan of beams swings", fan("cyan"), "swing", 12),
            _s("Sunburst breathes", sunburst("yellow"), "breathe_slow", 12)]


def helix_lab():
    return [_s("A rolling swell", wave_sheet("cyan"), "sweep_x", 14), _s("Double helix", helix(), "sweep_x", 16),
            _s("Helix storm", helix("red", "yellow", 3.0, 120), "storm", 10), dark(1.5),
            _s("Corkscrew", corkscrew(), "swing", 12)]


def blade_storm():
    return [seq("blade", 10), seq("blade_duel", 10), seq("cross_to_star", 10), dark(1.2),
            _s("Three planes swing", asterisk(), "swing", 10), seq("tunnel_run", 8),
            _s("Fan swings fast", fan("white"), "swing_fast", 8)]


def ladder_to_the_ceiling():
    return [_s("One sheet", sheet("blue", y=-200), "still", 8), _s("A ladder of sheets", ladder(), "still", 8),
            _s("The ladder climbs", ladder(), "sweep_y", 16), _s("Gateway", gate(), "breathe_slow", 14)]


def crossfire():
    return [_s("Three planes swing", asterisk(), "swing", 10), _s("Scissoring planes", scissor(), "scissor", 9),
            _s("Harp sweeps", harp("purple", 5, "cyan"), "sweep_x_fast", 9), dark(1.0),
            _s("Beam vortex", beam_ring("purple"), "swing_fast", 9), seq("blade_duel", 9)]


SET_PIECES = {
    "crossfire": (crossfire, 4, {"beam", "haze", "peak"}),
    "haze_calm": (haze_calm, 2, {"beam", "haze", "calm"}),
    "haze_sweep": (haze_sweep, 4, {"beam", "haze"}),
    "beam_storm": (beam_storm, 5, {"beam", "haze", "peak"}),
    "horizon_line": (horizon_line, 1, {"beam", "haze", "calm"}),
    "liquid_sky_suite": (liquid_sky_suite, 1, {"beam", "haze", "calm"}),
    "cone_suite": (cone_suite, 2, {"beam", "haze", "calm"}),
    "lighthouse_keeper": (lighthouse_keeper, 3, {"beam", "haze"}),
    "laser_harp": (laser_harp, 3, {"beam", "haze"}),
    "tunnel_vision": (tunnel_vision, 4, {"beam", "haze", "geometry"}),
    "searchlight_sweep": (searchlight_sweep, 3, {"beam", "haze"}),
    "helix_lab": (helix_lab, 3, {"beam", "haze", "geometry"}),
    "blade_storm": (blade_storm, 5, {"beam", "haze", "peak"}),
    "ladder_to_the_ceiling": (ladder_to_the_ceiling, 2, {"beam", "haze", "calm"}),
}
