"""Slow aerial studies. Sheets fold into fans, tunnels twist, strands interlace.

Each study grows from one contour and resolves back to open space. Four
cut to the wall instead, with a dark breath before the two title reveals.
"""

from math import cos, sin, tau

from lightelf import art
from shows import beams, brand, geometry
from shows.nye_countdown import pts


def _piece(score, energy, kind="beam"):
    def build(palette="ice", *, haze=True):
        colors = brand.PALETTES[palette]

        def air(label, frame, motion, hold):
            if not haze:
                # Make a two-colour contour print for the wall. Offset the
                # echoes so even a single horizontal sheet has visible depth.
                frame = brand.gradient(art.combine(
                    frame, art.shift(frame, dy=52, scale=.72),
                    art.shift(frame, dy=-52, scale=.44)), palette, axis=1)
            return brand.Step(label, frame, beams.MOTIONS[motion], hold)

        return score(air, colors[0], colors[-1])

    tags = {"haze", kind}
    if energy == 1:
        tags.add("calm")
    if kind != "beam":
        tags.update({"brand", "party"})
    return build, energy, kind, tags


def _fold(color, depth, folds):
    return pts([[[-320 + 640*i/(2*folds), depth * (-1)**i]
                 for i in range(2*folds + 1)]], color, steps=4 if folds == 1 else 3)


def _vault(color, height, y=0):
    return pts([[[40*i, y + height * (1 - (i/8)**2)] for i in range(-8, 9)]], color)


def _braid(a, b, cycles, depth):
    def strand(sign):
        return [[40*i, sign * depth * sin(tau * cycles * i/16)] for i in range(-8, 9)]
    return art.combine(pts([strand(1)], a), pts([strand(-1)], b))


def _coil(color, turns, phase=0, n=34):
    line = []
    for i in range(n+1):
        angle = phase + turns*tau*i/n
        r = 52 + 258*i/n
        line.append([r*cos(angle), r*sin(angle)])
    return pts([line], color)


def _ribs(a, b, count, tilt):
    """Two sloping banks. Changing tilt slides their crossing along the ribs."""
    return art.combine(*[
        pts([[[s*(300-40*i), -285], [s*(300-40*i-tilt), 285]]
             for i in range(count)], c, steps=3)
        for s, c in ((1, a), (-1, b))])


def _estuary(air, a, b):
    return [
        air("Waterline", beams.sheet(b), "swell", 14),
        air("Current lifts", beams.wave_sheet(b, 1, 50), "sweep_x", 12),
        air("Banks separate", beams.double_sheet(a, b, 115), "sweep_y_slow", 10),
        air("High water", beams.sheet(a, y=180), "swell", 12),
    ]


def _accordion(air, a, b):
    return [
        air("Single crease", _fold(b, 95, 1), "sweep_y_slow", 9),
        air("Concertina", _fold(a, 165, 4), "swing", 9),
        air("Pleats interlock", art.combine(_fold(a, 165, 4), _fold(b, -165, 4)), "ripple", 10),
        air("Ironed flat", _fold(b, 30, 4), "swell", 8),
    ]


def _cathedral(air, a, b):
    return [
        air("Low arch", _vault(a, 120), "swell", 11),
        air("Nave rises", _vault(a, 470, -220), "sweep_y_slow", 12),
        air("Vault within a vault", art.combine(_vault(a, 550, -270),
                                                _vault(b, 350, -270)), "breathe_slow", 14),
    ]


def _reed_bed(air, a, b):
    return [
        air("Three reeds", beams.harp(b, 3, a), "sweep_x", 9),
        air("Wind in the reeds", beams.harp(b, 9, a), "ripple", 12),
        air("Leaning out", _ribs(b, a, 4, 135), "swing", 9),
    ]


def _fork(air, a, b):
    return [
        air("Split ray", beams.vee(b, a, 24), "swing", 8),
        air("Spread", beams.fan(a, 5, 72), "sweep_x", 8),
        air("Full fan", beams.fan(a, 12, 115), "scissor", 8),
        air("Outer edges", beams.vee(a, b, 52), "swell", 10),
    ]


def _equinox(air, a, b):
    def paired(distance):
        return art.combine(*(art.shift(pts([art.circle(155, segments=18)], c), dx=s*distance)
                           for s, c in ((1, a), (-1, b))))
    return [
        air("Two moons", paired(165), "sweep_x", 11),
        air("Eclipse", paired(68), "swing", 12),
        air("One corona", beams.cone(a, 268), "breathe_slow", 14),
    ]


def _cut_glass(air, a, b):
    return [
        air("Triangular bore", beams.portal((b, a), 3), "swing", 8),
        air("Six facets", beams.portal((b, a, b), 6), "breathe", 8),
        air("Edges soften", beams.portal((a, b, a), 10), "ripple", 9),
        air("Polished rim", beams.cone(a, 310), "swell", 9),
    ]


def _stairwell(air, a, b):
    return [
        air("First landing", beams.portal((a, b), 4), "sweep_y_slow", 10),
        air("Steps turn", geometry.nested(4, 4, 12, (a, b)), "swing", 10),
        air("Spiral staircase", geometry.nested(4, 6, 30, (b, a)), "breathe", 11),
    ]


def _nautilus(air, a, b):
    return [
        air("Curl", _coil(b, .7), "swell", 12),
        air("Inner chamber", _coil(b, 1.5), "swing", 12),
        air("Shell expands", _coil(a, 2.6), "breathe_slow", 13),
    ]


def _pinwheel(air, a, b):
    def arms(count):
        return art.combine(*[_coil(a if i % 2 else b, .42, tau*i/count, 9)
                             for i in range(count)])
    return [
        air("Opposite blades", arms(2), "swing", 8),
        air("Four curling blades", arms(4), "scissor", 9),
        air("Blades straighten", beams.sunburst(a, 8, 95), "breathe", 8),
        air("Open hub", beams.sunburst(b, 8, 220), "swell", 8),
    ]


def _loom(air, a, b):
    return [
        air("Threads approach", _ribs(a, b, 3, 205), "sweep_x", 8),
        air("First crossing", _ribs(a, b, 4, 340), "swing", 9),
        air("Woven centre", _ribs(a, b, 6, 420), "ripple", 9),
        air("Last crossing", beams.scissor(b, a), "scissor", 8),
    ]


def _ribbon(air, a, b):
    return [
        air("Loose twist", _braid(a, b, .5, 100), "swell", 10),
        air("Double twist", _braid(a, b, 1, 200), "sweep_x", 10),
        air("Tight braid", _braid(a, b, 2, 130), "swing", 11),
        air("Silk strand", beams.wave_sheet(a, 2, 65, 0), "sweep_x", 10),
    ]


def _sundial(air, a, b):
    return [
        air("Shadow tilted", beams.scissor(a, b), "sweep_y_slow", 10),
        air("Third plane", beams.asterisk((a, b, a)), "swing", 10),
        air("Hour marks", beams.sunburst(b, 12, 170), "breathe_slow", 11),
    ]


def _undertow(air, a, b):
    return [
        air("Upper lip", _vault(b, -195, 230), "swell", 13),
        air("Reflected lips", art.combine(_vault(b, -195, 230), _vault(a, 195, -230)), "ripple", 12),
        air("Current turns over", art.combine(_vault(b, -425, 230),
                                               _vault(a, 425, -230)), "scissor", 10),
    ]


def _shutters(air, a, b):
    return [
        air("Slit of light", beams.double_sheet(b, a, 45), "sweep_y_slow", 11),
        air("Venetian blinds", beams.ladder((a, b)*4), "scissor", 9),
        air("Every other slat", beams.ladder((b,)*4), "sweep_y", 10),
        air("Open window", beams.double_sheet(a, b, 280), "swell", 10),
    ]


def _pendulum(air, a, b):
    return [
        air("Pendulum arcs", geometry.infinity(32, color=b), "swing", 10),
        air("Third loop", pts([geometry.curve(lambda t: 300*cos(3*t), lambda t: 300*sin(2*t), 36)], a), "breathe", 9),
        air("Long ellipse", pts([geometry.curve(lambda t: 315*cos(t),
                                                lambda t: 95*sin(t), 32)], a), "swell", 11),
    ]


def _iris(air, a, b):
    return [
        air("Iris opens", beams.cone(b, 150), "breathe_slow", 10),
        air("Iris breaks into rays", beams.sunburst(a, 10, 165), "swing", 9),
        brand.Step("A-Knot halo", brand.knot_halo(b, a, rays=10), brand.MOTIONS["wave"], 12),
    ]


def _prism(air, a, b):
    return [
        air("Prism turns", beams.portal((b, a, b), 3), "swing", 9),
        brand.Step("A-Knot in glass", brand.knot_framed(6, a, b), brand.MOTIONS["coin_slow"], 11),
        air("Empty prism", beams.portal((a, b), 6), "sweep_y_slow", 10),
    ]


def _marquee(air, a, b):
    from shows.ambience import _card
    return [
        air("Doorway", beams.gate(a, b), "swing", 10),
        air("Curtain parts", _ribs(a, b, 3, 65), "sweep_x", 9),
        brand.dark(1.5),
        brand.Step("Party title", _card(a, b), brand.MOTIONS["wave"], 12),
    ]


def _inscription(air, a, b):
    from shows.ambience import _title
    return [
        air("Seal unwinds", _coil(b, -2), "breathe_slow", 11),
        brand.dark(2),
        brand.Step("Party inscription", brand.knot_roundel(_title(), a, b), brand.MOTIONS["wave"], 12),
        air("Wax rim", beams.cone(b, 305), "swell", 10),
    ]


SET_PIECES = {
    "air_estuary": _piece(_estuary, 1),
    "air_accordion": _piece(_accordion, 2),
    "air_cathedral": _piece(_cathedral, 1),
    "air_reed_bed": _piece(_reed_bed, 2),
    "air_fork": _piece(_fork, 3),
    "air_equinox": _piece(_equinox, 1),
    "air_cut_glass": _piece(_cut_glass, 2),
    "air_stairwell": _piece(_stairwell, 2),
    "air_nautilus": _piece(_nautilus, 1),
    "air_pinwheel": _piece(_pinwheel, 3),
    "air_loom": _piece(_loom, 3),
    "air_ribbon": _piece(_ribbon, 2),
    "air_sundial": _piece(_sundial, 2),
    "air_undertow": _piece(_undertow, 1),
    "air_shutters": _piece(_shutters, 2),
    "air_pendulum": _piece(_pendulum, 2),
    "air_iris": _piece(_iris, 2, "knot"),
    "air_prism": _piece(_prism, 2, "knot"),
    "air_marquee": _piece(_marquee, 2, "type"),
    "air_inscription": _piece(_inscription, 1, "type"),
}
