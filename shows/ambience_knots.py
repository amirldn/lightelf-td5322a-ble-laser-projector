"""Wall studies for the A-Knot.

First deform the actual outline (torsion, lens, paper, signal, sand).
Then give it weight in little landscapes, from a pendulum to a kite.
Finally play with depth and missing lines. Darkness separates the impact
from the rebound, the fossil from its cast and the maze from its exit.
"""

from math import cos, pi, sin, tau

from lightelf import art
from shows import beams, brand
from shows.brand import dark
from shows.nye_countdown import pts


def _colors(palette):
    bands = brand.PALETTES[palette]
    return bands[0], bands[-1]


def _cue(label, hold, motion, *parts):
    return brand.Step(label, art.combine(*parts), brand.MOTIONS[motion], hold)


def _mark(size, x=0, y=0, color="white"):
    return art.shift(brand.knot(color, size, budget=72), dx=x, dy=y)


def _lines(color, *paths):
    return pts(paths, color, steps=2)


def _oval(rx, ry, x=0, y=0, start=0, sweep=tau, n=32):
    return [(x + rx * cos(start + sweep*i/n), y + ry * sin(start + sweep*i/n))
            for i in range(n + 1)]


def _map(points, transform):
    # Include the blank travel at each contour's start to avoid drawing seams.
    return [[round(u), round(v), c, flag] for x, y, c, flag in points
            for u, v in [transform(x, y)]]


def knot_torsion(palette="ice", *, haze=True):
    mark = brand.gradient(_mark(430), palette)

    def twist(turn):
        def turn_point(x, y):
            t = turn * (x*x + y*y) / 50000
            return x*cos(t) - y*sin(t), x*sin(t) + y*cos(t)
        return _map(mark, turn_point)

    return [
        _cue("Wind up the vanes", 8, "warp", twist(3)),
        _cue("Outer tips release", 5, "zoom", twist(1)),
        _cue("A-Knot at rest in the current", 10, "wave", mark),
        _cue("Wind back the other way", 6, "coin", twist(-1.8)),
    ]


def knot_glass(palette="ice", *, haze=True):
    a, b = _colors(palette)
    mark = _mark(480)

    def lens(cx):
        def refract(x, y):
            gain = 1.4 * max(0, 1 - ((x-cx)**2 + y*y)/160**2)
            return x + (x-cx)*gain, y*(1+gain)
        return _map(mark, refract), _lines(a, _oval(160, 160, cx), [(cx+115, -115), (cx+175, -230)])

    return [
        _cue("Loupe at left", 7, "wave", *lens(-150)),
        _cue("Magnify the crossing", 8, "coin_slow", *lens(0)),
        _cue("Loupe at right", 7, "wave", *lens(150)),
        _cue("Clear glass", 11, "zoom", _mark(620, color=b)),
    ]


def knot_paper(palette="ice", *, haze=True):
    a, b = _colors(palette)
    mark = brand.gradient(_mark(530), palette)

    def fold(crease):
        return (_map(mark, lambda x, y: (min(x, 2*crease-x), y)),
                _lines(b, [(crease, -290), (crease, 290)]))

    return [
        _cue("Paper triangle", 6, "flip", _lines(a, [(-270, -215), (0, 250), (0, -215), (-270, -215)])),
        _cue("Ink on the folded page", 8, "coin_slow", *fold(0)),
        _cue("Lift one edge", 6, "coin", *fold(125)),
        _cue("A-Knot unfolded", 12, "wave", mark),
    ]


def knot_receiver(palette="ice", *, haze=True):
    a, b = _colors(palette)
    mark = brand.gradient(_mark(450), palette, 1)

    def signal(height, noise):
        return _map(mark, lambda x, y: (x + noise*sin(y*.057), y*height + noise*cos(x*.05)))

    return [
        _cue("Carrier wave", 7, "ticker", _lines(a, [(x, 62*sin(x/24)) for x in range(-320, 321, 10)])),
        _cue("Interference", 5, "warp", signal(.25, 85)),
        _cue("Tune the receiver", 5, "wave_ticker", signal(.8, 40)),
        _cue("A-Knot comes into focus", 10, "coin_slow", mark),
        _cue("Signal drops out", 5, "flip", _lines(b, [(-320, 0), (-60, 0), (0, 80), (60, 0), (320, 0)])),
    ]


def knot_hourglass(palette="ice", *, haze=True):
    a, b = _colors(palette)
    glass = _lines(b, [(-260, 300), (260, 300), (-260, -300), (260, -300), (-260, 300)])
    sand = _mark(195, color=a)
    return [
        _cue("Sand above", 9, "wave", glass, art.shift(sand, dy=203)),
        _cue("Through the neck", 6, "rise", glass, _map(sand, lambda x, y: (x*.16, y*2.1))),
        _cue("A-Knot collects below", 8, "wave", glass, _mark(245, y=-165)),
        _cue("Invert the glass", 8, "flip", glass, _mark(210, y=-175, color=b)),
    ]


def knot_pendulum(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def bob(x, y, seconds, color):
        return _cue("Pendulum swing", seconds, "wave", _mark(205, x, y, color),
                    _lines(b, [(-95, 300), (95, 300)], [(0, 300), (x, y+78)]))

    return [
        bob(-212, -65, 6, a), bob(0, -125, 4, "white"), bob(212, -65, 6, b),
        _cue("Pendulum leaves a trace", 10, "coin_slow", _mark(205, y=-125),
             _lines(a, _oval(500, 500, 0, 300, -2.22, 1.3), [(0, 300), (0, -47)])),
    ]


def knot_impact(palette="ice", *, haze=True):
    a, b = _colors(palette)
    ground = _lines(b, [(-330, -195), (330, -195)])
    return [
        _cue("Free fall", 7, "tumble", _mark(225, y=65), ground,
             _lines(a, *[[(x, 205), (x, 325-abs(x))] for x in (-75, 0, 75)])),
        _cue("Compression", 4, "flip", ground, _map(_mark(575), lambda x, y: (x, .19*y-136))),
        dark(1.5),
        _cue("Floor fractures", 6, "zoom", _mark(320, y=50),
             _lines(b, *[[(s*35, -185), (s*155, -240), (s*136, -181), (s*330, -150)] for s in (-1, 1)])),
        _cue("A-Knot rebounds", 9, "rise", brand.knot_gradient(palette)),
    ]


def knot_lake(palette="ice", *, haze=True):
    a, b = _colors(palette)
    mark = _mark(300, y=160, color=a)

    def reflection(chop):
        return _map(_mark(300, y=160, color=b), lambda x, y: (x+chop*sin(y/23), -y))

    return [
        _cue("Far shore", 11, "ticker", _lines(b, [(-320, 0), (-135, 130), (0, 25), (90, 88), (320, 0), (-320, 0)])),
        _cue("Mirror lake", 12, "coin_slow", mark, reflection(0), _lines(a, [(-320, 0), (320, 0)])),
        _cue("Ripples across the reflection", 9, "wave", mark, reflection(72)),
        _cue("Only the reflection remains", 9, "warp", reflection(110)),
    ]


def knot_transit(palette="ice", *, haze=True):
    a, b = _colors(palette)
    rails = _lines(b, *[[(s*38, 155), (s*310, -325)] for s in (-1, 1)])
    sleepers = _lines(a, *[[(-60-i*i*10, 130-i*i*19), (60+i*i*10, 130-i*i*19)] for i in range(5)])
    return [
        _cue("Vanishing point", 8, "rise", rails, sleepers),
        _cue("Signal on the horizon", 7, "wave", rails, sleepers, _mark(145, y=245)),
        _cue("A-Knot rushes closer", 6, "zoom", _lines(b, *[[(s*190, -113), (s*310, -325)] for s in (-1, 1)]),
             _mark(380, y=110)),
        _cue("Speed lines", 8, "ticker", _mark(455, x=95), _lines(a, *[
            [(-330, y), (-165-abs(y)//2, y)] for y in range(-180, 181, 60)])),
    ]


def knot_kite(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def flight(x, y, wind):
        tail = [(x-i*wind + 26*sin(i/2), y-155-12*i) for i in range(15)]
        return (_mark(142, x, y+9), _lines(a, [(x, y+134), (x+156, y), (x, y-155), (x-156, y), (x, y+134)]),
                _lines(b, tail))

    return [
        _cue("Catch the breeze", 8, "rise", *flight(-140, 20, -8)),
        _cue("Kite climbs", 9, "wave", *flight(110, 185, 14)),
        _cue("Crosswind", 7, "wave_ticker", *flight(10, 120, -18)),
        _cue("A-Knot breaks free", 9, "tumble", _mark(470, color=a)),
    ]


def knot_elevator(palette="ice", *, haze=True):
    a, b = _colors(palette)
    shaft = _lines(b, *[[(x, -320), (x, 320)] for x in (-155, 155)],
                   *[[(s*155, y), (s*310, y)] for s in (-1, 1) for y in (-100, 100)])
    return [
        _cue("Ground floor", 7, "wave", shaft, _mark(190, y=-210)),
        (_cue("Aerial lift", 7, "rise", beams.gate(a, b)) if haze else
         _cue("Passing floors", 7, "rise", shaft, _mark(190, color=a))),
        _cue("Penthouse", 6, "coin_slow", shaft, _mark(190, y=210)),
        _cue("Doors open", 10, "wave", _mark(450), _lines(a, *[
            [(s*327, -315), (s*270, -260), (s*270, 260), (s*327, 315)] for s in (-1, 1)])),
    ]


def knot_zipper(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def teeth(gap):
        return _lines(b, *[[(s*gap, i*45), (s*(gap+55), i*45)] for i in range(-6, 7)
                           for s in [1 if i % 2 else -1]])

    return [
        _cue("Interlocked teeth", 7, "rise", teeth(0)),
        (_cue("Strings open", 7, "wave", beams.harp(a, accent=b)) if haze else
         _cue("Pull the tab", 7, "rise", teeth(95), _mark(150, y=215))),
        _cue("A-Knot unzipped", 9, "coin_slow", teeth(245), _mark(418)),
        _cue("Fasten again", 7, "flip", teeth(65), _map(_mark(480, color=a), lambda x, y: (.21*x, y))),
    ]


def knot_fossil(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def strata(depth):
        return _lines(b, *[[(x, depth-i*64 + 16*cos(x/65+i)) for x in range(-320, 321, 64)]
                           for i in range(5)])
    return [
        _cue("Buried strata", 10, "wave", strata(145)),
        _cue("First find", 8, "coin_slow", strata(28), _mark(214, y=165, color=a)),
        dark(2),
        _cue("Fossil cast in white", 12, "wave", _mark(490, y=55),
             _lines(a, [(-320, -245), (-160, -210), (90, -268), (320, -215)])),
    ]


def knot_launch(palette="ice", *, haze=True):
    a, b = _colors(palette)
    hull = _lines(a, [(-128, -120), (-128, 140), (0, 310), (128, 140), (128, -120), (-128, -120)],
                  *[[(s*128, 30), (s*225, -165), (s*128, -120)] for s in (-1, 1)])
    return [
        _cue("A-Knot on the launch pad", 8, "wave", hull, _mark(203, y=35)),
        _cue("Ignition plume", 6, "rise", hull, _mark(203, y=35),
             _lines(b, [(-75, -135), (-48, -255), (0, -325), (48, -255), (75, -135)])),
        _cue("Stage separation", 5, "tumble", _mark(200, y=190), _lines(a, *[
            [(s*80, -10), (s*200, -220), (s*300, -135)] for s in (-1, 1)])),
        _cue("Weightless", 11, "coin_slow", brand.knot_gradient(palette, 0)),
    ]


def knot_needle(palette="ice", *, haze=True):
    a, b = _colors(palette)
    groove = _lines(b, _oval(305, 305), _oval(264, 264))
    return [
        _cue("Vinyl lead in", 9, "coin_slow", groove, _oval_arm(a, 205)),
        _cue("Needle reaches the label", 10, "wave", _lines(b, _oval(305, 305)),
             _mark(236), _oval_arm(a, 126)),
        _cue("Locked groove", 8, "warp", _lines(a, _oval(300, 300)), _mark(300, color=b)),
        _cue("Warped record goes edge on", 6, "flip", _lines(a, _oval(305, 85)),
             _map(_mark(340), lambda x, y: (x, y*.33))),
    ]


def _oval_arm(color, tip):
    return _lines(color, [(307, 310), (307, 135), (tip, 40), (tip+26, 14), (tip+56, 46), (tip+27, 74)])


def knot_maze(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def maze(turns):
        path = [(320, 320)]
        for i in range(turns):
            r = 320-i*56
            path.extend([(-r, r), (-r, -r), (r-56, -r), (r-56, r-56)])
        return _lines(b, path)

    return [
        _cue("Into the square spiral", 8, "zoom", maze(5)),
        _cue("A-Knot in the labyrinth", 8, "coin_slow", maze(3), _mark(220, color=a)),
        _cue("Walls retreat", 6, "flip", maze(1), _mark(455)),
        dark(1.5),
        _cue("Out of the maze", 9, "ticker", _mark(590, color=a)),
    ]


def knot_void(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def gap(slope):
        return _lines(a, *[[(s*328, y), (s*(190-slope*y), y)]
                           for y in range(-240, 241, 48) for s in (-1, 1)])

    return [
        _cue("Bars around a blank", 7, "rise", gap(0)),
        _cue("Triangle in negative space", 9, "wave", gap(.54)),
        _cue("A-Knot inside the void", 11, "coin_slow", gap(.54), _mark(265, y=-84)),
        _cue("Invert the field", 8, "wave", _lines(b, *[
            [(-190+.54*y, y), (190-.54*y, y)] for y in range(-240, 241, 48)])),
    ]


def knot_necker(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def cube(d):
        corners = [(-216, -216), (216, -216), (216, 216), (-216, 216), (-216, -216)]
        return (_lines(a, [(x+d, y+d) for x, y in corners]),
                _lines(b, [(x-d, y-d) for x, y in corners],
                       *[[(x-d, y-d), (x+d, y+d)] for x, y in corners[:-1]]))

    return [
        _cue("Ambiguous cube", 8, "coin_slow", *cube(90)),
        _cue("A-Knot on the near plane", 8, "wave", *cube(66), _mark(230, 50, 50)),
        _cue("Planes coincide", 6, "flip", _lines(a, art.polygon(305, 4, rotate_deg=45)), _mark(358)),
        _cue("Back face becomes front", 10, "coin_slow", *cube(-90), _mark(175, -35, -35)),
    ]


def knot_hypnosis(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def pinwheel(twist):
        return _lines(b, *[[(r*cos(t+twist*i), r*sin(t+twist*i))
                            for i, r in enumerate((153, 190, 250, 327))]
                           for t in [tau*j/10 for j in range(10)]])

    return [
        _cue("Clockwise pinwheel", 8, "wave", pinwheel(.28), _mark(210)),
        (_cue("Crossing blades", 6, "flip", beams.scissor(a, b)) if haze else
         _cue("Spokes straighten", 6, "zoom", pinwheel(0))),
        _cue("Reverse the spin", 8, "warp", pinwheel(-.28), _mark(210, color=a)),
        _cue("Hub takes over", 9, "coin", _mark(620)),
    ]


def knot_bow(palette="ice", *, haze=True):
    a, b = _colors(palette)

    def strings(offset):
        return _lines(a, *[[(s*(54+i*34), 315), (s*315, offset-i*55)]
                           for s in (-1, 1) for i in range(8)])

    return [
        _cue("Parabolas of straight lines", 10, "wave", strings(210)),
        _cue("A-Knot hangs below", 9, "coin_slow", strings(145), _mark(310, y=-144)),
        _cue("Arch turns to a bowl", 9, "flip", _map(strings(145), lambda x, y: (x, -y)),
             _mark(310, y=144, color=b)),
        _cue("Slide out of the bowl", 8, "wave_ticker", _mark(394, x=-122, color=a)),
    ]


SET_PIECES = {
    factory.__name__: (factory, energy, "knot", {"brand", "knot", tag})
    for energy, tag, factories in [
        (1, "calm", (knot_lake, knot_pendulum, knot_fossil, knot_void, knot_bow)),
        (2, "illusion", (knot_glass, knot_paper, knot_hourglass, knot_needle, knot_necker)),
        (2, "flight", (knot_elevator, knot_kite)),
        (3, "motion", (knot_torsion, knot_receiver, knot_impact, knot_transit, knot_zipper,
                       knot_launch, knot_maze, knot_hypnosis)),
    ]
    for factory in factories
}
