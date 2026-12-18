"""Reel looks: the vocabulary of a studio beam show (one beam that multiplies, mirrored lattices, a hard blackout,
a radial star, a logo framed by moving beams), cut down to what ONE small projector can send.

What carries the energy, and how each part is done here:

  * on the beat      Program lists stepped by the projector's own clock on a 120 BPM pulse: a beat is 0.5 s, so
                     every step is a whole number of tenths and nothing drifts. A new list lands every phrase
                     (8 s) and re-syncs it. There is no soundtrack to follow: the pulse is the clock's.
  * restraint        blue, white and violet only (the three Program colours verified on this unit); colour is an
                     event, so the rainbow looks are separate functions that a show spends once.
  * symmetry         every drawn frame is mirrored left-right; a flip or a coin turn keeps it symmetric.
  * beams, not art   2-point strokes: a whole lattice is 16 points, so it sends in 0.2 s and every beam is bright.
  * one -> many      `multiply()`: one sheet, two, three, five, eight, sixteen.
  * a lattice        one laser head cannot cross beams from several origins. Three stand-ins: `lattice_frame`
                     (two mirrored fans drawn from the bottom corners, crossing on the wall), `weave` (a curtain
                     that alternates upright / lying down on the eighths) and `scissor` (an X opening and closing).
  * the wall show    `wall_show`: the mark in the middle, a new framing of beams every two bars.

Program lists are returned as scene lists (wrap them in show.program); frames as point lists. `SEQUENCES`,
`LOOKS` and `wall_show()` are the handles for the all-night set (tools.gallery validates them all).
"""

from __future__ import annotations

import math

from lightelf import art
from lightelf.program import Scene
from shows import choreo
from shows.choreo import (BARS, BLUE, CROSS, FAN5, LINE, OCTAGON, OWN, RAINBOW, RING, STAR8, VIOLET, WHITE,
                          X, Y3)
from shows.nye_countdown import pts

BEAT, BAR, PHRASE = 0.5, 2.0, 8.0     # 120 BPM: a countdown second is two beats, a bar is two seconds
PULSE = (0.5,)                        # one step a beat
EIGHTH = (0.2, 0.3)                   # two steps a beat (tenths only, so the off-beat comes 50 ms early)
CYCLE = 208                           # Program colour: dashed multi-colour segments (after midnight only)
STARS = (33, 34, 37, 38)              # four-, five-, seven- and twelve-point stars (lines group)


def on_pulse(make, count: int = 16, unit=PULSE) -> list[Scene]:
    """`count` steps locked to the pulse; step 0 plays first. 16 beats = one 8 s phrase."""
    return choreo.locked(make, count, unit)


# --- beat-locked beams (Program lists) ----------------------------------------------------------------

def one_beam(color=BLUE) -> list[Scene]:
    """ONE sheet of light, turning a notch on every beat: the whole show starts from this."""
    return on_pulse(lambda i: ("lines", LINE, {"rotate": 64 - 4 * i, "color": color}))


def click_round(picture: int, color=BLUE, hit=WHITE) -> list[Scene]:
    """Beams that click round a sixteenth of a half-turn on every beat, the bar's downbeat in the hit colour.
    For pictures a half-turn leaves unchanged (line, cross, X, the even stars), so the loop is seamless."""
    return on_pulse(lambda i: ("lines", picture, {"rotate": 64 - 4 * i, "color": hit if i % 4 == 0 else color}))


def flip_flop(picture: int, color=BLUE, hit=WHITE) -> list[Scene]:
    """An odd fan (three or five beams) thrown upright / upside down on every beat: twice the beams, alternating."""
    return on_pulse(lambda i: ("lines", picture, {"rotate": (64, 0)[i % 2], "color": hit if i % 4 == 0 else color}))


def scissor(color=BLUE, hit=WHITE) -> list[Scene]:
    """Two sheets: the X opens to a cross and closes again on the beat while it turns."""
    return on_pulse(lambda i: ("lines", (X, CROSS)[i % 2], {"rotate": 64 - 4 * (i // 2),
                                                           "color": hit if i % 4 == 0 else color}))


def star_double(color=BLUE, hit=WHITE) -> list[Scene]:
    """Eight beams on the beat, the same eight turned half a step on the off-beat: sixteen, by alternation."""
    return on_pulse(lambda i: ("lines", STAR8, {"rotate": (64, 56)[i % 2], "color": hit if i % 8 == 0 else color}),
                    16, EIGHTH)


def star_pump(picture: int = STAR8, color=BLUE, hit=WHITE) -> list[Scene]:
    """A star that punches to full size on the beat and falls back on the off-beat, turning a notch a beat."""
    return on_pulse(lambda i: ("lines", picture, {"size": (0, 70)[i % 2], "rotate": 64 - 2 * (i // 2),
                                                  "color": hit if i % 8 == 0 else color}), 16, EIGHTH)


# One beam becomes many: (label, scene list) in order. A show plays them a phrase apart.
def multiply(color=BLUE, hit=WHITE) -> list[tuple[str, list[Scene]]]:
    return [("one beam", one_beam(color)),
            ("two: a scissor", scissor(color, hit)),
            ("three", flip_flop(Y3, color, hit)),
            ("five", flip_flop(FAN5, color, hit)),
            ("eight", click_round(STAR8, color, hit)),
            ("sixteen: the star doubles on the off-beat", star_double(color, hit))]


def weave(color=BLUE, hit=WHITE) -> list[Scene]:
    """The lattice by alternation: a row of finger beams upright on the beat, an X on the off-beat, the row lying
    down on the next beat (a ladder), a cross after it. The eye joins them into a woven grid."""
    def make(i):
        picture, rotate = ((BARS, 64), (X, 64), (BARS, 32), (CROSS, 64))[i % 4]
        return "lines", picture, {"rotate": rotate, "color": hit if i % 8 == 0 else color}
    return on_pulse(make, 16, EIGHTH)


def curtain_chase(colors=(BLUE, BLUE, BLUE, WHITE)) -> list[Scene]:
    """A row of finger beams (a low curtain), the colour stepping on the beat, breathing in on the off-beat."""
    return on_pulse(lambda i: ("lines", BARS, {"color": colors[i // 2 % len(colors)], "size": (0, 30)[i % 2]}),
                    16, EIGHTH)


def tunnel(color=BLUE, hit=WHITE) -> list[Scene]:
    """Rings rushing outwards, two a beat; the ring that fills the room lands on every other beat, white."""
    sizes = (130, 60, 0, 200)
    return on_pulse(lambda i: ("arcs", RING, {"size": sizes[i % 4], "color": hit if i % 4 == 2 else color}), 16, EIGHTH)


def gate_rush(a=BLUE, b=VIOLET) -> list[Scene]:
    """Octagons rushing at you on the eighths, twisting, the colour changing every bar."""
    sizes = (200, 130, 60, 0)
    return on_pulse(lambda i: ("lines", OCTAGON, {"size": sizes[i % 4], "rotate": 64 - 2 * i,
                                                  "color": (a, b)[i // 8 % 2]}), 16, EIGHTH)


def star_burst(color=WHITE, picture: int = STAR8) -> list[Scene]:
    """The radial star: it explodes from a point to full size inside one beat, then clicks round on every beat
    (7 s) and holds. A one-shot: the hold scene sits in slot 1, which plays last."""
    grow = [Scene("lines", picture, 0.1, {"size": s, "color": color}) for s in (200, 150, 100, 50, 0)]
    turn = [Scene("lines", picture, 0.5, {"rotate": 64 - 3 * i, "color": color}) for i in range(1, 15)]
    return choreo.one_shot(grow + turn, Scene("lines", picture, 25.5, {"color": color}))


# --- colour as the event (after midnight) --------------------------------------------------------------

def supernova() -> list[Scene]:
    """A white starburst on every bar's downbeat, rainbow rings blooming outwards on the beats between."""
    def make(i):
        if i % 4 == 0:
            return "lines", STAR8, {"color": WHITE, "rotate": 64 - 4 * (i // 4)}
        return "arcs", RING, {"size": (150, 80, 0)[i % 4 - 1], "color": RAINBOW[i % 8]}
    return on_pulse(make)


def rainbow_cross() -> list[Scene]:
    """The cross clicking round on the beat, a new colour on every beat."""
    return on_pulse(lambda i: ("lines", CROSS, {"rotate": 64 - 4 * i, "color": RAINBOW[i % 8]}))


def rainbow_fan() -> list[Scene]:
    """The five-beam fan thrown over on every beat, every beam its own colour."""
    return on_pulse(lambda i: ("lines", FAN5, {"rotate": (64, 0)[i % 2], "color": (OWN, CYCLE)[i // 2 % 2]}))


def rainbow_star_chase() -> list[Scene]:
    """Four stars taking turns on the eighths, each a notch round and a new colour."""
    return on_pulse(lambda i: ("lines", STARS[i % 4], {"rotate": 64 - (i * 5) % 65, "color": RAINBOW[i % 8]}),
                    16, EIGHTH)


def rainbow_curtain() -> list[Scene]:
    """The curtain of beams in its own colours, breathing on the beat."""
    return on_pulse(lambda i: ("lines", BARS, {"color": OWN, "size": (0, 30)[i % 2]}), 16, EIGHTH)


SEQUENCES = {  # name -> (builder, energy 1-5, tags, note)
    "star_double": (star_double, 4, {"haze", "beam", "peak"}, "eight beams doubled to sixteen on the off-beat"),
    "one_beam": (one_beam, 1, {"haze", "beam", "calm"}, "one blue sheet turning a notch a beat"),
    "scissor": (scissor, 3, {"haze", "beam"}, "an X opening and closing on the beat"),
    "weave": (weave, 4, {"haze", "beam", "peak"}, "a curtain woven into a lattice on the eighths"),
    "curtain_chase": (curtain_chase, 3, {"haze", "beam"}, "a curtain of beams, colour stepping on the beat"),
    "tunnel": (tunnel, 4, {"haze", "beam"}, "rings rushing outwards, two a beat"),
    "gate_rush": (gate_rush, 4, {"haze", "geometry"}, "octagons rushing at you on the eighths"),
    "star_pump": (star_pump, 4, {"haze", "beam", "peak"}, "a star punching on the beat"),
    "star_burst": (star_burst, 4, {"haze", "beam"}, "a star exploding from a point, then clicking round"),
    "supernova": (supernova, 5, {"reserved", "festive"}, "starbursts and rainbow rings on the pulse"),
    "rainbow_cross": (rainbow_cross, 5, {"reserved", "festive"}, "a cross in a new colour every beat"),
    "rainbow_fan": (rainbow_fan, 5, {"reserved", "festive"}, "the fan thrown over on the beat, every colour"),
    "rainbow_star_chase": (rainbow_star_chase, 5, {"reserved", "festive"}, "stars taking turns on the eighths"),
    "rainbow_curtain": (rainbow_curtain, 4, {"reserved", "festive"}, "the curtain in every colour"),
}


# --- drawn beams (frames): two points a beam, mirrored left-right ------------------------------------------

E = 320                      # the edge the beams run to (inside the +-340 safe area)


def _beams(lines, color: str) -> list[list[int]]:
    return pts([[list(a), list(b)] for a, b in lines], color, steps=2)


def _mirror(lines):
    return [((-ax, ay), (-bx, by)) for (ax, ay), (bx, by) in lines]


def _from_corner(angle_deg: float):
    """A beam from the bottom-left corner at `angle_deg` above the floor, run to the far edge of the square."""
    t = math.tan(math.radians(angle_deg))
    end = (E, -E + 2 * E * t) if t <= 1 else (-E + 2 * E / t, E)
    return (-E, -E), end


def _toward_centre(corner, radius: float, swing_deg: float = 0.0):
    """A beam from a corner to the ring of `radius` round the middle (so it stops short of a logo there)."""
    a = math.atan2(corner[1], corner[0]) + math.radians(swing_deg)
    return corner, (radius * math.cos(a), radius * math.sin(a))


def lattice_frame(per_side: int = 4, colors=("blue", "cyan")) -> list[list[int]]:
    """Two fans from the bottom corners, crossing: a diamond lattice on the wall, two crossing fans in the haze."""
    left = [_from_corner(90 * (i + 1) / (per_side + 1)) for i in range(per_side)]
    parts = []
    for i, color in enumerate(colors):
        mine = left[i::len(colors)]
        parts.append(_beams(mine + _mirror(mine), color))
    return art.combine(*parts)


def single_beam(color: str = "purple", radius: float = 205) -> list[list[int]]:
    """One beam from the bottom-left corner to the middle of the wall."""
    return _beams([_toward_centre((-E, -E), radius)], color)


def corner_beams(per_side: int = 3, color: str = "blue", radius: float = 215, spread: float = 26) -> list[list[int]]:
    """Beams rising from both bottom corners to whatever sits in the middle."""
    swings = [0.0] if per_side == 1 else [spread * (2 * i / (per_side - 1) - 1) for i in range(per_side)]
    left = [_toward_centre((-E, -E), radius, s) for s in swings]
    return _beams(left + _mirror(left), color)


def cross_curtain(cross: str = "blue", curtain: str = "white", radius: float = 225) -> list[list[int]]:
    """An X from the four corners, broken where the logo sits, behind two curtains of vertical beams."""
    diagonals = [_toward_centre((sx * E, sy * E), radius) for sx in (-1, 1) for sy in (-1, 1)]
    posts = [((x, -E), (x, E)) for x in (-E, -260)]
    return art.combine(_beams(diagonals, cross), _beams(posts + _mirror(posts), curtain))


def ring_and_posts(ring: str = "cyan", posts: str = "white", radius: float = 235) -> list[list[int]]:
    """A ring round the logo with vertical beams either side: a cone inside a curtain."""
    lines = [((x, -E), (x, E)) for x in (-E, -270)]
    return art.combine(pts([art.circle(radius, segments=32)], ring), _beams(lines + _mirror(lines), posts))


def arcs(color: str = "purple", accent: str = "blue") -> list[list[int]]:
    """Two parabolas, one thrown up from the bottom corners and one hanging from the top: a lens round the logo."""
    arch = [[x, E - 2 * E * (x / E) ** 2] for x in (E * (i / 8 - 1) for i in range(17))]
    return art.combine(pts([arch], color), pts([[[x, -y] for x, y in arch]], accent))


def wavy_ring(color: str = "purple", radius: float = 262, amp: float = 22, waves: int = 9) -> list[list[int]]:
    """A wavy outline round the logo."""
    n = 6 * waves
    ring = [[(radius + amp * math.sin(waves * a)) * math.cos(a), (radius + amp * math.sin(waves * a)) * math.sin(a)]
            for a in (2 * math.pi * i / n for i in range(n + 1))]
    return pts([ring], color)


def curtain(colors=("blue",), count: int = 9, gap: float = 0) -> list[list[int]]:
    """A curtain of vertical beams across the wall; `gap` leaves the middle open for a logo."""
    xs = [x for x in (-E + 2 * E * i / (count - 1) for i in range(count)) if abs(x) >= gap]
    return art.combine(*[_beams([((x, -E), (x, E))], colors[i % len(colors)]) for i, x in enumerate(xs)])


def star(count: int = 12, colors=("white",), outer: float = E) -> list[list[int]]:
    """A radial star from one point. One colour: drawn as diameters (two points for two beams, so an eight-beam
    star is 8 points and lands in 0.13 s). Several colours: one ray each."""
    if len(colors) == 1:
        lines = [((-outer * math.cos(a), -outer * math.sin(a)), (outer * math.cos(a), outer * math.sin(a)))
                 for a in (math.pi * i / (count // 2) + math.pi / 2 for i in range(count // 2))]
        return _beams(lines, colors[0])
    parts = []
    for i, ray in enumerate(art.rays(count, 0, outer)):
        parts += pts([ray], colors[i % len(colors)])
    return parts


def gate(per_side: int = 1, color: str = "blue", lean: float = 55) -> list[list[int]]:
    """Beams rising from the bottom corners up the sides of the wall, each leaning a little further in: a gate
    that fills with beams while the middle stays clear (for a countdown digit)."""
    left = [((-E, -E), (-E + lean * i, E)) for i in range(per_side)]
    return _beams(left + _mirror(left), color)


def rails(pairs: int = 1, color: str = "blue", y: float = 235, step: float = 45) -> list[list[int]]:
    """Sheets of light above and below a word (in haze: a ceiling and a floor)."""
    ys = [y + step * i for i in range(pairs)]
    return _beams([((-E, s * v), (E, s * v)) for v in ys for s in (1, -1)], color)


def framed(mark: list[list[int]], *beams: list[list[int]]) -> list[list[int]]:
    """The mark first, then its beams: a frame draws while it arrives, so the mark appears and the beams join it."""
    return art.combine(mark, *beams)


# --- the wall show: the mark in the middle, framed by beams --------------------------------------------------

MARK_SIZE = 340


def _mark(color: str = "white"):
    from shows import brand
    return brand.knot(color, size=MARK_SIZE)


def wall_show(palette=("purple", "blue", "white", "cyan"), hold: float = 4.0):
    """The second half of the reel: the mark stays put and its framing changes every two bars. One violet beam,
    beams from both corners, a wavy outline, an X behind curtains, a ring between posts, two parabolas."""
    from shows.brand import Step
    violet, blue, white, cyan = palette
    looks = [
        ("One violet beam finds the mark", framed(_mark(), single_beam(violet)), None),
        ("Beams rise from both corners", framed(_mark(), corner_beams(3, blue)), None),
        ("A wavy outline, breathing", framed(_mark(), wavy_ring(violet)), {11: 60}),
        ("An X behind curtains of beams", framed(_mark(), cross_curtain(blue, white)), None),
        ("A ring between posts", framed(_mark(), ring_and_posts(cyan, white)), None),
        ("Two parabolas round the mark", framed(_mark(), arcs(violet, blue)), None),
    ]
    return [Step(label, points, motion, hold) for label, points, motion in looks]


LOOKS = {  # name -> (factory, energy, motion as a cnf dict or None)
    "lattice": (lattice_frame, 3, {7: 150}),
    "lattice_dense": (lambda: lattice_frame(6, ("blue", "white", "blue")), 4, {7: 185}),
    "curtain": (lambda: curtain(("blue",)), 2, {11: 70}),
    "curtain_rainbow": (lambda: curtain(("red", "yellow", "green", "cyan", "blue", "purple")), 3, {11: 110}),
    "radial_star": (lambda: star(16), 4, {6: 150}),
    "rainbow_star": (lambda: star(16, ("red", "yellow", "green", "cyan", "blue", "purple", "white", "cyan")), 5, {6: 160}),
    "gate": (lambda: gate(4), 2, {8: 150}),
    "arcs": (arcs, 2, {7: 140}),
    "wavy_ring": (wavy_ring, 2, {11: 60}),
}
