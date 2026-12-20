"""Twenty wall scenes. Reflections give way to architecture, then to moving type.

The geometry can turn right over. The lettering stays facing the room.
Only the groove and lightning cut to black, just before the title lands.
"""

from math import cos, pi, sin

from lightelf import art
from shows.ambience import _backdrop, _look, _title
from shows.brand import PALETTES, dark, gradient
from shows.nye_countdown import fine_words, pts


def _inks(palette):
    colors = PALETTES[palette]
    return colors[0], colors[-1]


def _type(color="white", y=0, *, width=620, height=140, bend=lambda x: 0):
    """Keep letter corners intact and reserve 40 points for scenery."""
    letters = fine_words(_title(), color, height, "Futural", art.DRAW_POINT_BUDGET - 40)
    span = max(abs(x) for x, *_ in letters)
    scale = min(1, width / (2 * span))
    return [[round(x * scale), round(y + v * scale + bend(x * scale)), c, k] for x, v, c, k in letters]


def _oval(rx, ry, y=0, x=0, start=0, angle=2*pi, segments=32):
    return [(x + rx*cos(start + angle*i/segments), y + ry*sin(start + angle*i/segments)) for i in range(segments + 1)]


def title_lagoon(palette="ice", *, haze=True):
    a, b = _inks(palette)
    pool = pts([_oval(r, r/6, -145) for r in (95, 192, 305)], b)
    # Break the reflection into glints. Two full copies exceed the scanner budget.
    reflection = pts([[(x, -136 - 12*sin(x/38) - 24*i) for x in range(-300, 301, 50)]
                      for i in range(3)], b)
    return [
        _look("Ripples", pool, "rise", 10),
        _look("Letters surface", _backdrop(_type(a, 50), pool), "wave", 12),
        _look("Water mirror", art.combine(_type(y=66), reflection), "wave", 14),
        _look("Last reflection", reflection, "ticker", 6),
    ]


def title_dunes(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def ridge(offset, phase, color):
        return pts([[(x, offset + 68*sin(x/120 + phase)) for x in range(-320, 321, 20)]], color)

    sand = ridge(-116, 0, a)
    wind = ridge(-198, 1.2, b)
    return [
        _look("Windswept sand", art.combine(sand, wind, ridge(-32, -1, a)), "ticker", 12),
        _look("On the crest", _backdrop(_type(y=5, bend=lambda x: 68*sin(x/120)), sand, wind), "wave", 12),
        _look("Drift clear", art.combine(wind, _type(a, 92)), "rise", 9),
    ]


def title_transit(palette="ice", *, haze=True):
    a, b = _inks(palette)
    sky = pts([_oval(215, 215)], a)
    rim = pts([_oval(211, 211, x=60, start=pi/2, angle=pi)], b)
    crescents = pts([_oval(244, 244, start=t, angle=2*pi/3) for t in (pi/6, 7*pi/6)], a)
    return [
        _look("Moonrise", sky, "rise", 9),
        _look("Partial eclipse", art.combine(sky, rim), "coin_slow", 9),
        _look("Light through the gap", _backdrop(_type(), crescents), "wave", 13),
        _look("Two horizons", crescents, "flip", 7),
    ]


def title_drizzle(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def rain(y, color):
        return pts([[(x, y + i*37 % 96), (x-25, y + i*37 % 96 - 84)]
                    for i, x in enumerate(range(-280, 301, 58))], color)

    drops = rain(200, a)
    return [
        _look("Rain in three planes", art.combine(drops, rain(0, b), rain(-192, a)), "ticker", 8),
        _look("Shelter", art.combine(drops, pts([[(-315, 88), (315, 88)]], b), _type(y=-24)), "wave", 13),
        _look("Drops below the sill", art.combine(_type(a, 80), rain(-170, b)), "wave_ticker", 10),
    ]


def title_glide(palette="ice", *, haze=True):
    a, b = _inks(palette)
    flock = pts([[(x-48, y+18), (x, y-13), (x+48, y+18)]
                 for x, y in ((-240, 199), (-92, 152), (43, 212), (212, 246))], b)
    wings = pts([[(-300, 237), (-110, 181), (0, 90), (110, 181), (300, 237)]], a)
    return [
        _look("Wingbeat", wings, "flip", 8),
        _look("Distant flock", flock, "ticker", 10),
        _look("Gliding in formation", art.combine(flock, _type(y=-72, bend=lambda x: abs(x)/3)), "wave", 14),
    ]


def title_vault(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def arch(r):
        return [(r, -250), *_oval(r, r, start=0, angle=pi), (-r, -250)]

    door = pts([arch(310)], a)
    return [
        _look("Arcade", art.combine(door, pts([arch(215), arch(120)], b)), "coin", 8),
        _look("Open arch", art.combine(door, _type(width=544, y=-46)), "wave", 11),
        _look("Through the door", gradient(_type(height=213), palette), "rise", 9),
        _look("Vanishing arch", pts([arch(145)], b), "zoom", 6),
    ]


def title_bridge(palette="ice", *, haze=True):
    a, b = _inks(palette)
    cables = pts([[(x, 78 + x*x/400) for x in range(-300, 301, 20)]], a)
    deck = pts([[(x, 78 + x*x/400), (x, 38)] for x in range(-300, 301, 60)]
               + [[(-320, 38), (320, 38)]], b)
    return [
        _look("Suspension cable", cables, "wave", 7),
        _look("Bridge spans the wall", art.combine(deck, cables), "flip", 8),
        _look("Crossing under", _backdrop(_type(y=-93), deck, cables), "ticker", 12),
        _look("Across the river", art.combine(_type(a), pts([[(-300, -107), (300, -107)]], b)), "wave", 9),
    ]


def title_prism(palette="ice", *, haze=True):
    a, b = _inks(palette)
    prism = pts([[(-240, -163), (0, 252), (240, -163), (-240, -163)]], a)
    beam = pts([[(-320, 111), (-131, 26), (139, 12), (320, y)] for y in (-22, -126, -230)], b)
    spectrum = gradient(pts([[(-300, y), (300, y)] for y in (-144, -195, -246)], a), palette, 1)
    return [
        _look("Glass turns", prism, "tumble", 7),
        _look("Refraction", art.combine(prism, beam), "wave", 7),
        _look("Spectrum lands", art.combine(spectrum, _type(y=27)), "rise", 8),
        _look("Pigment in the strokes", gradient(_type(), palette, 1), "wave", 11),
    ]


def title_groove(palette="ice", *, haze=True):
    a, b = _inks(palette)
    disc = pts([_oval(r, r) for r in (77, 213, 249, 286)], a)
    needle = pts([[(305, 298), (291, 60), (156, -85), (119, -52), (156, -14)]], b)
    groove = pts([_oval(r, r, start=1.25*pi, angle=pi/2, segments=12) for r in (207, 244, 281)], b)
    return [
        _look("Vinyl", disc, "coin_slow", 10),
        _look("Needle drops", art.combine(disc, needle), "wave", 7),
        dark(2.2),
        _look("Record label", art.combine(_type(), groove), "wave", 13),
    ]


def title_cassette(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def reels(r, s):
        return pts([_oval(r, r, 86, -163), _oval(s, s, 86, 163),
                    [(-163-r, 86), (-242, -182), (242, -182), (163+s, 86)]], a)

    return [
        _look("Full spool", reels(123, 41), "coin", 7),
        _look("Tape runs", reels(91, 91), "wave", 8),
        _look("Last turn", reels(41, 123), "coin_mid", 6),
        _look("Tape unspools", art.combine(_type(), pts([[(-312, -106), (312, -106), (312, -198),
                                                           (-180, -198), (-291, -274)]], b)), "wave_ticker", 12),
    ]


def title_kite(palette="ice", *, haze=True):
    a, b = _inks(palette)
    kite = pts([[(88, 297), (195, 210), (88, 57), (-19, 210), (88, 297)],
                [(-19, 210), (195, 210)], [(88, 297), (88, 57)]], a)
    string = pts([[(88-14*i + 42*sin(i/2), 57 - 17*i) for i in range(20)]], b)
    return [
        _look("Kite pulls away", art.combine(kite, string), "wave", 9),
        _look("Loose tail", string, "warp", 6),
        _look("Catch the wind", art.combine(kite, _type(y=-97, bend=lambda x: x/4)), "rise", 10),
        _look("Length of string", _type(b, bend=lambda x: 39*sin(x/85)), "wave", 10),
    ]


def title_rooftops(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def city(heights, color):
        return pts([[(x, h) for i, h in enumerate(heights) for x in (80*i-320, 80*i-240)]], color)

    near = city([-170, -84, -218, -134, -158, -73, -222, -118], a)
    far = city([95, 124, 51, 245, 60, 139, 105, 187], b)
    return [
        _look("Two skylines", art.combine(far, near), "ticker", 10),
        _look("City lifts", far, "rise", 6),
        _look("Above the roofs", art.combine(near, _type(y=70)), "wave", 12),
    ]


def title_sundial(palette="ice", *, haze=True):
    a, b = _inks(palette)
    rim = pts([[(r*cos(i*pi/12), r*sin(i*pi/12)) for r in (210 if i % 3 else 162, 285)]
               for i in range(13)], b)
    return [
        _look("Hour marks", rim, "coin_slow", 7),
        *[_look("Shadow sweeps", art.combine(rim, pts([[(0, 0), (176*cos(t), 176*sin(t))]], a)), "wave", 4)
          for t in (2.55, pi/2, .59)],
        _look("Name in the sun", art.combine(rim, _type(y=-74)), "wave", 12),
    ]


def title_runway(palette="ice", *, haze=True):
    a, b = _inks(palette)
    track = pts([[(s*33, 92), (s*310, -300)] for s in (-1, 1)], a)
    bars = pts([[(-w, 92-w*1.45), (w, 92-w*1.45)] for w in (36, 61, 102, 169, 266)], b)
    return [
        _look("Approach lights", bars, "rise", 6),
        _look("On the runway", art.combine(track, bars), "zoom_fast", 6),
        _look("At the horizon", art.combine(track, bars, _type(y=185, width=410)), "wave", 9),
        _look("Liftoff", gradient(_type(height=200), palette), "rise", 9),
    ]


def title_slalom(palette="ice", *, haze=True):
    a, b = _inks(palette)
    gates = pts([[(x, y-65), (x, y+45), (x+77, y+45), (x, y+5)]
                 for x, y in ((-202, 221), (112, 91), (-202, -48), (112, -192))], b)
    trail = pts([[(252*sin(i*pi/10-1.5), 284-i*14) for i in range(41)]], a)
    return [
        _look("Passing flags", gates, "rise", 7),
        _look("Carve the course", art.combine(gates, trail), "warp", 7),
        _look("Bank hard", _type(a, bend=lambda x: -x*.55), "ticker", 8),
        _look("Bank back", _type(b, bend=lambda x: x*.36), "wave", 9),
    ]


def title_zip(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def teeth(gap, step=75):
        return art.combine(*(pts([[(x, s*gap), (x, s*(gap+64)), (x+33, s*(gap+64)), (x+33, s*gap)]
                                   for x in range(-287 + 18*s, 280, step)], c)
                             for s, c in ((1, a), (-1, b))))

    return [
        _look("Fastened", teeth(6), "wave_ticker", 6),
        _look("Seam opens", teeth(72), "flip", 6),
        _look("Through the seam", art.combine(teeth(160, 120), _type()), "wave", 11),
        _look("Fly apart", teeth(246), "tumble", 6),
    ]


def title_meter(palette="ice", *, haze=True):
    def bars(n, step=30):
        strokes = [[(x, -265), (x, -265 + n*(1.1+sin(i*1.7)))] for i, x in enumerate(range(-300, 301, step))]
        return gradient(pts(strokes, "white"), palette, 1)

    return [
        _look("Sound check", bars(80), "ticker", 5),
        _look("Peak signal", bars(259), "warp", 6),
        _look("Drop to the bass", art.combine(bars(95, 32), _type(y=65)), "wave", 11),
        _look("Sound in colour", gradient(_type(), palette), "wave_ticker", 8),
    ]


def title_pinball(palette="ice", *, haze=True):
    a, b = _inks(palette)
    bumpers = pts([_oval(61, 61, y, x, segments=19) for x, y in ((-215, 211), (215, 211), (0, -211))], a)
    shot = pts([[(-286, -298), (-194, 153), (0, -144), (193, 152), (290, -300)]], b)
    return [
        _look("Bumpers", bumpers, "zoom", 7),
        _look("Ricochet", art.combine(bumpers, shot), "tumble", 6),
        _look("Ball in play", _backdrop(_type(), bumpers), "wave", 10),
        _look("Free ball", pts([_oval(147, 147)], b), "coin_fast", 6),
    ]


def title_split(palette="ice", *, haze=True):
    a, b = _inks(palette)

    def halves(dy):
        # Split in the widest gap between letters, preserving each glyph.
        strokes = sorted(art.text(_title(), height=166), key=lambda s: min(x for x, _ in s))
        def gap(i):
            left = max(x for stroke in strokes[:i] for x, _ in stroke)
            right = min(x for x, _ in strokes[i])
            return right - left, -abs(left + right)

        mid = max(range(1, len(strokes)), key=gap, default=1)
        return art.combine(pts([[(x*.92, y+dy) for x, y in s] for s in strokes[:mid]], a),
                           pts([[(x*.92, y-dy) for x, y in s] for s in strokes[mid:]], b))

    return [
        _look("Opposite tracks", halves(202), "ticker", 6),
        _look("Tracks cross", halves(-103), "wave_ticker", 6),
        _look("Almost level", halves(26), "wave", 6),
        _look("Read as one", halves(0), "wave", 11),
    ]


def title_lightning(palette="ice", *, haze=True):
    a, b = _inks(palette)
    bolt = pts([[(90, 306), (-125, -41), (58, -12), (-100, -301), (179, 72), (-3, 42), (90, 306)]], a)
    cracks = pts([[(s*90, s*90), (s*205, s*142), (s*190, s*215), (s*313, s*241)] for s in (-1, 1)], b)
    return [
        _look("Charge", bolt, "coin_fast", 6),
        _look("Forked lightning", art.combine(bolt, cracks), "warp", 6),
        dark(2.2),
        _look("Afterimage", art.combine(cracks, _type(height=108)), "wave", 11),
        _look("Thunder rolls", gradient(_type(), palette), "ticker", 7),
    ]


SET_PIECES = {
    factory.__name__: (factory, energy, "type", {"brand", "type", "party"} | ({"calm"} if energy == 1 else set()))
    for energy, factories in (
        (1, (title_lagoon, title_dunes, title_transit, title_drizzle, title_glide)),
        (2, (title_vault, title_bridge, title_prism, title_groove, title_cassette,
             title_kite, title_rooftops, title_sundial)),
        (3, (title_runway, title_slalom, title_zip, title_meter, title_pinball, title_split, title_lightning)),
    )
    for factory in factories
}
