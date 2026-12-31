"""Love Me Not - Skepta, Cheb Rabi, B Live. A daisy loses a petal at a time, and what is left when they are gone is a star tile.

The file is 203.760 s decoded, the row's length exactly.

Grid, measured on this file: 135.000 BPM, bar n starts at 0.210 + 1.77778 n seconds.
  - A comb over the onsets peaks at 135.000, and the first, middle and last thirds of the song give the same phase within 3 ms: no
    drift. (tools.beatgrid says 185.6 here. That is an alias, eleven pulses to every eight beats, of the drums' uneven strokes.)
  - The bar line: the first sound of the file is at 0.210 s and the kicks fold to 0.209-0.213 s on it. The bass line is four bars long.
  - The drums play five strokes a bar, on sixteenths 0, 3, 6, 9 and 12: kick on 0 and 6, clap on 3, 9 and 12, the last the hardest.
    So 3-3-3-3-4 is the pulse of the show: every pattern of its own changes on those strokes, and in the verses the rhyme word is on
    the fifth stroke (beat 3) of nearly every bar, which is where the picture lands.

    bars      time    what plays                              what is on the wall
    0-7       0:00    filtered bass and pad                   one sheet of light, a stem; then the flower opens, back round the clock
    8-15      0:14    pre-chorus 1, sung, no drums            the flower as a clock, asleep, looked for, an eye, half dark; a petal let go
    16-31     0:29    DRUMS. verse 1                          a petal at each of four one-word questions, and a picture to a line
    32-39     0:57    pre-chorus 2, with drums                the same four lines a step on
    40-47     1:11    chorus, the loudest voice               four petals pulled in eight bars; the voice stops for 43 and 47: NOT
    48-63     1:26    verse 2, first half                     turquoise: shoe, torn photograph, the letters mixed up, phone, daisy chain
    64-79     1:54    verse 2, second half                    the party: ink, a door, the floor, a glass, the rope, cards
    80-87     2:22    PEAK. pre-chorus 3, last of the drums   the only rainbow: all twelve petals again, each its colour; then none
    88-95     2:37    chorus 2, bass and held voice           eight bars of haze: the bare centre becomes a tile made of beams
    96-103    2:51    outro, muffled, no drums                a chalk outline under a mirror ball, a record, steps, a roof alight
    104-111   3:05    the same eight bars again               the names, and between them the tile is drawn, star, crown, panel, wall
    112       3:19    last chord, gone by 3:22                LOVE ME. NOT.

The motif is one flower with twelve petals, so it is also a clock face, and they go in the order of the hours. FALLS says how many are
left; most falls are a petal alone, tumbling, then the flower without it with a question or its answer. The answers take turns and end
on NOT, and the wall never says it the same way twice. `losing` is the same thing in beams, a star with fewer rays at every stroke.
The centre keeps changing job: clock, eye, question mark, coil, and once bare the seed of the tile (`khatam`, `tiles`, `rosette`).

Colours: white petals, yellow centre, turquoise stem, and nothing else until bar 80. Before each drop it is dark for 1.1 s (at 80 only
for the end of a list, because the line before it is sung right up to the bar) and the first light is a Program graphic, because only
those appear whole on a beat.

Vocal onsets are the voice left when the median of the groove is taken away. Lines and rhyme words are clear; words inside the quick
lines are good to about a quarter of a beat. The web's line timings drift by bars after the second pre-chorus, so none is used.

Words: the title is ours. A few plain words come from the user's page at run time, by row and digest; without the page the same
pictures are drawn larger. Lines about bodies or drugs get light, the mark or a built-in, never a drawing (49, 52, 60, 70).
Credits: SKEPTA (104), CHEB RABI (106), B LIVE (107), the title (112).
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE, ARTIST = "Love Me Not", "Skepta, Cheb Rabi, B Live"
AUDIO = "music/love-me-not.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "love-me-not-lyrics.txt"
DURATION, BPM, BAR0 = 203.76, 135.0, 0.210
G = m.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(0, "a stem, then a flower"), (8, "pre-chorus 1: the clock"), (16, "verse 1"), (32, "pre-chorus 2"), (40, "chorus 1: pulling petals"),
            (48, "verse 2, first half"), (64, "verse 2, second half"), (80, "pre-chorus 3: RAINBOW"), (88, "chorus 2: the tile, in haze"),
            (96, "outro 1: the dance floor"), (104, "outro 2: the credits"), (112, "the title")]
DROPS = (16, 40, 80, 88)                      # each out of the dark
PEAK, PEAK_END = 80, 88                       # every colour here and nowhere else
HAZE_SECTION = (88, 96)
BLACKOUT = 1.10                               # holds the switch to Program mode, a whole list and the command gaps
STROKES = (0, 3, 6, 9, 12)                    # the sixteenths the drums play in every bar
FALLS = {16: 11, 20: 10, 24: 9, 28: 8, 42: 7, 43: 6, 46: 5, 47: 4, 56: 3, 64: 2, 73: 1, 87: 0}       # bar: petals left
BUILTINS = {33: "prog:christmas:70", 52: "prog:animation_a:42", 109: "prog:animation_b:2"}

DAISY = ("white", "yellow", "cyan")           # petal, centre, stem
SUNNY = ("yellow", "white", "cyan")
COOL = ("cyan", "white", "yellow")
NIGHT = ("white", "cyan", "yellow")
SIX = icons.PALETTE

arc, arrange = icons.arc, icons.arrange


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  " + next((name for first, name in reversed(SECTIONS) if n >= first - 1e-6), "intro")


# --- pictures of this song's own ------------------------------------------------------------------------------------------

def _at(angle, r, x=0, y=0):
    """The point at `angle` degrees and radius r; angle 90 is twelve o'clock."""
    return [x + r * math.cos(math.radians(angle)), y + r * math.sin(math.radians(angle))]


def petals(left=12, r=100.0, r0=34.0, of=12):
    """What is left of the flower, one stroke: petals go clockwise from twelve o'clock, the way hours do."""
    step, out = 360 / of, []
    for i in range(of - left, of):
        a = 90 - step * (i + .5)
        if not out:
            out.append(_at(a + step / 2, r0))
        out += [_at(a + step * .36, r * .82), _at(a, r), _at(a - step * .36, r * .82), _at(a - step / 2, r0)]
    return out


def daisy(left=12, r=100.0, eye=26.0, **how):
    """Petals (role 0) round a centre (role 1)."""
    return ([(0, petals(left, r, **how))] if left else []) + [(1, arc(0, 0, eye, eye, 90, 450, 8))]


def loose(x, y, turn=0.0, size=1.0):
    """One petal on its own, notched at the tip."""
    return arrange([(0, [[0, -30], [-13, 4], [-8, 26], [0, 18], [8, 26], [13, 4], [0, -30]])], dx=x, dy=y, turn=turn, scale=size)


def potted(left=12, k=0):
    """The daisy on its stem with a leaf, nodding to one side and then the other."""
    s = (-1, 1)[k % 2]
    return (arrange(daisy(left, 62, 17, r0=21), dx=6 * s, dy=36, turn=0) +
            [(2, [[4 * s, 18], [-7 * s, -36], [0, -98]]), (2, [[-4 * s, -62], [30 * s, -38], [44 * s, -10], [14 * s, -28], [-4 * s, -62]])])


def clock_daisy(k=0):
    """The flower is a clock: twelve petals, two hands; each step is a later hour."""
    hour, minute = ((60, 90), (150, -30), (-30, 90), (240, 0))[k % 4]
    return [(0, petals(12, 100, 40)), (2, [_at(hour, 34), [0, 0], _at(minute, 74)])]


def daisy_eye(k=0):
    """The flower's centre is an eye and the petals are its lashes: 0 open, 1 narrowed, 2 shut."""
    k %= 3
    if k == 2:
        lid = [[-62 + 124 * i / 6, 18 - 46 * math.sin(math.pi * i / 6)] for i in range(7)]
        lashes = [[[x, y], [x * 1.45, y - 40 - 16 * math.cos(x / 40)]] for x, y in lid]
        return [(1, lid)] + [(0, q if i % 2 else q[::-1]) for i, q in enumerate(lashes)]
    lid = (40, 17)[k]
    top = [[-62 + 124 * i / 6, lid * math.sin(math.pi * i / 6)] for i in range(7)]
    return [(0, petals(12, 100, 72)), (1, top + [[x, -y] for x, y in top[-2::-1]]), (2, arc(0, 0, 15, min(15, lid - 3), 90, 450, 6))]


def half_lit(k=0):
    """Half the flower is lit; the other petals are only their tips. The second step turns it over."""
    lit = petals(6, 100, 34)
    tips = [(2, [_at(90 - 30 * (i + .5) + 9, 84), _at(90 - 30 * (i + .5), 98), _at(90 - 30 * (i + .5) - 9, 84)]) for i in range(6)]
    out = [(0, lit), *tips, (1, arc(0, 0, 26, 26, 90, 270, 5)), (1, [[0, 98], [0, -98]])]
    return out if k % 2 == 0 else [(r, [[-x, y] for x, y in q]) for r, q in out]


def asking(left=12, r=100.0):
    """The flower with a question mark where its centre was."""
    mark = [[-16, 14], [-10, 26], [6, 28], [16, 16], [12, 2], [0, -6], [0, -14]]
    return [(0, petals(left, r, 44))] + [(1, mark), (1, [[0, -24], [0, -30]])]


def dizzy_daisy(k=0):
    """The flower with its head spinning: the centre is a coil."""
    coil = [_at(90 * k + 60 * i, 4 + 2.2 * i) for i in range(14)]
    return [(0, petals(12, 100, 42)), (1, coil)]


def _posy(x, y, r, left=5, of=5, eye=True):
    """A small daisy with square-cut petals, cheap enough to draw three of."""
    step = 360 / of
    ring = [_at(90 + step / 2, .36 * r, x, y)]
    for i in range(left):
        a = 90 + step * i
        ring += [_at(a + step * -.33 + step, r, x, y), _at(a + step * .33 + step, r, x, y), _at(a + step * 1.5, .36 * r, x, y)]
    return ([(0, ring)] if left else []) + ([(1, arc(x, y, .24 * r, .24 * r, 0, 360, 4))] if eye else [])


def daisy_chain(k=0):
    """Daisies threaded stem through stem: 0 two of them reaching, 1 three of them joined."""
    if k % 2 == 0:
        return _posy(-58, 18, 40) + _posy(58, 18, 40) + [(2, [[-40, -20], [-26, -52], [-8, -44]]), (2, [[40, -20], [26, -52], [8, -44]])]
    return _posy(-64, 28, 34, eye=False) + _posy(0, -22, 38) + _posy(64, 28, 34, eye=False) + [(2, [[-44, 4], [-28, -8]]), (2, [[44, 4], [28, -8]])]


def chalk_daisy(k=0):
    """A chalk outline on the floor where the flower fell, and the little numbered tent beside it."""
    x, y, out = -30, 30, []
    for i in range(8):
        a = 90 + 45 * i
        out.append((0, [_at(a + 17, 34, x, y), _at(a + 15, 62, x, y), _at(a, 72, x, y), _at(a - 15, 62, x, y), _at(a - 17, 34, x, y)]))
    out += [(0, [[-10, -42], [4, -58]]), (0, [[16, -66], [42, -70]]), (0, [[56, -68], [80, -58]])]
    tent = [[58, 4], [77, 52], [96, 4], [58, 4]]
    return out + [(1, tent), (1, [[72, 28], [77, 34], [77, 12]])] + [(2, [[(-98, 20)[k % 2], -90], [(-20, 98)[k % 2], -90]])]


def rosette(k=0, points=12, skip=5):
    """The bare centre grown into a tile: 0 the ring and its star, 1 a crown of kites, 2 the whole twelve-fold panel."""
    star = lambda r, turn=0.0: [_at(90 + turn + 360 * skip * i / points, r) for i in range(points + 1)]
    kites = lambda a, b: [_at(90 + 180 / points * i, (a, b)[i % 2]) for i in range(2 * points + 1)]
    k %= 3
    if k == 0:
        return [(0, star(64)), (1, arc(0, 0, 98, 98, 90, 450, 12))]
    if k == 1:
        return [(1, star(56)), (0, kites(98, 60))]
    return [(1, star(48)), (0, kites(80, 52)), (2, kites(80, 101))]


def zellige(k=0):
    """A wall of eight-pointed tiles: a star in the middle, four round it, the cross between them."""
    star = lambda x, y, r, t: [_at(90 + t + 22.5 * i, r * (1 if i % 2 == 0 else .72), x, y) for i in range(17)]
    t = (0, 22.5)[k % 2]
    out = [(0, star(0, 0, 40, t))]
    out += [(1, star(x, y, 34, t)) for x, y in ((-64, 64), (64, 64), (64, -64), (-64, -64))]
    return out + [(2, [[0, 98], [0, 42]]), (2, [[98, 0], [42, 0]]), (2, [[0, -98], [0, -42]]), (2, [[-98, 0], [-42, 0]])]


def wire_ball(k=0):
    """A mirror ball on its wire: the facets move round a notch a step and the glints change places."""
    R, cy = 66, -6
    out = [(2, [[0, 100], [0, cy + R]]), (0, arc(0, cy, R, R, 90, 450, 16))]
    for y in (34, 0, -34):
        w = math.sqrt(R * R - y * y)
        out.append((1, [[w * math.cos(math.pi * i / 4), cy + y - 9 * math.sin(math.pi * i / 4)] for i in range(5)]))
    for q in (-.62, -.12, .38, .82):
        a = q + .25 * (k % 2)
        if abs(a) < .97:
            out.append((0, [[R * a * math.cos(math.radians(v)), cy + R * math.sin(math.radians(v))] for v in (72, 36, 0, -36, -72)]))
    for x, y in (((-84, 62), (86, -52)), ((86, 58), (-86, -58)))[k % 2]:
        out += [(1, [[x - 12, y], [x + 12, y]]), (1, [[x, y + 14], [x, y - 14]])]
    return out


# --- the things the lines name ------------------------------------------------------------------------------------------

def finger_bow(k=0):
    """A bow tied round a finger."""
    s = (-1, 1)[k % 2]
    finger = [[-24, -98], [-26, 40], [-20, 76], [0, 92], [20, 76], [26, 40], [24, -98]]
    return [(0, finger), (0, [[-12, 68], [0, 60], [12, 68]]), (1, [[-26, 4], [26, 4]]), (1, [[-26, -6], [26, -6]]),
            (1, [[0, 0], [-46, 28 + 6 * s], [-52, -10], [0, 0], [46, 28 - 6 * s], [52, -10], [0, 0]]), (1, [[-30, -44 - 5 * s], [0, 0], [28, -48 + 5 * s]])]


def tape_back(k=0):
    """A tape running backwards, its reels a notch further round."""
    t = 30 * (k % 2)
    reel = lambda x: [(1, arc(x, 14, 22, 22, 0, 360, 6)), *[(1, [_at(t + a, 11, x, 14), _at(t + a + 180, 11, x, 14)]) for a in (0, 90)]]
    return [(0, [[-92, -36], [-92, 58], [92, 58], [92, -36], [-92, -36]]), (0, [[-52, -36], [-40, -12], [40, -12], [52, -36]]), *reel(-42), *reel(42),
            (2, [[-2, -52], [-34, -72], [-2, -92], [-2, -52]]), (2, [[38, -52], [6, -72], [38, -92], [38, -52]])]


def finder(k=0):
    """A magnifying glass: 0 nothing in it, 1 the last petal, found."""
    glass = [(0, arc(-14, 20, 60, 60, -45, 315, 14)), (0, [[28, -22], [80, -80], [92, -68], [38, -14]])]
    return glass + (_posy(-14, 20, 46) if k % 2 else [(1, arc(-14, 20, 42, 42, 160, 100, 3))])


def moonlit(k=0):
    """A crescent and three stars, and the daisy asleep underneath with its petals shut."""
    moon = [[*_at(a, 50, -30, 38)] for a in range(60, 301, 30)] + [[*_at(a, 42, -8, 38)] for a in (285, 240, 195, 150, 105, 75)]
    moon.append(moon[0])
    s = (12, 18)
    twinkle = lambda x, y, r: (1, [[x - r, y], [x, y], [x, y + r], [x, y - r], [x, y], [x + r, y]])
    stars = [twinkle(x, y, s[(i + k) % 2]) for i, (x, y) in enumerate(((44, 74), (76, 24), (34, 8)))]
    bud = [(2, [[(-4, 6)[k % 2], -98], [0, -62]]), (0, [[0, -62], [-18, -44], [-10, -14], [0, -30], [10, -14], [18, -44], [0, -62]])]
    return [(0, moon), *stars, *bud]


def bye_hand(k=0):
    """A hand waving."""
    return arrange([(0, icons.hand(0)[0][1])], turn=(16, -18)[k % 2], scale=.95) + [(1, arc(0, 0, 98, 98, *a, 2)) for a in ((128, 150), (30, 52))]


def fool_cap(k=0):
    """A fool's cap with its bells, nodding."""
    d = (0, 8)[k % 2]
    cap = [[-44, -52], [-50, 0], [-92, 10 - d], [-58, 52], [-24, 40], [0, 92 - d], [24, 40], [58, 52], [92, 10 + d], [50, 0], [44, -52], [-44, -52]]
    bells = [(1, arc(x, y, 8, 8, 0, 360, 4)) for x, y in ((-94, -2 - d), (94, -2 + d))]
    return [(0, cap), *bells, (2, [[-44, -66], [44, -66]])]


def podium(k=0):
    """Three steps with a star on the top one; the second step has it higher."""
    y = (52, 66)[k % 2]
    star = [_at(90 + 36 * i, (30, 12)[i % 2], 0, y) for i in range(11)]
    return [(0, [[-96, -90], [-96, -40], [-32, -40], [-32, 6], [32, 6], [32, -56], [96, -56], [96, -90], [-96, -90]]), (1, star), (1, [[-6, -28], [2, -20], [2, -58]])]


def moneybox(k=0):
    """A money box with horns and a coin going into it."""
    y = (84, 70)[k % 2]
    face = [[-30, 38], [-36, 4], [-30, -34], [-34, -64], [0, -80], [34, -64], [30, -34], [36, 4], [30, 38], [-30, 38]]
    ear = lambda s: (0, [[s * 34, 22], [s * 76, 34], [s * 66, 6], [s * 36, 6]])
    horn = lambda s: (2, [[s * 28, 38], [s * 52, 62], [s * 40, 40]])
    return [(0, face), ear(-1), ear(1), horn(-1), horn(1), (0, [[-30, -40], [30, -40]]), (0, [[-16, 10], [-16, -2]]), (0, [[16, 10], [16, -2]]),
            (2, [[-14, -58], [-8, -58]]), (2, [[8, -58], [14, -58]]), (1, arc(0, y, 15, 15, 0, 360, 7))]


def ring_off(k=0):
    """An engagement ring: 0 on offer, 1 struck out."""
    out = [(0, arc(0, -28, 52, 52, 90, 450, 14)), (1, [[-26, 58], [-14, 78], [14, 78], [26, 58], [0, 26], [-26, 58], [26, 58]])]
    return out + ([(2, [[-92, -84], [92, 88]])] if k % 2 else [(1, [[-46, 74], [-62, 82]]), (1, [[46, 74], [62, 82]])])


def front_page(k=0):
    """A folded newspaper; the second step has turned the page."""
    s = (0, 14)[k % 2]
    out = [(0, [[-76, -88], [-76, 86], [70, 86 - s], [70, -88 - s / 2], [-76, -88]]), (1, [[-58, 64], [52, 64 - s]]), (1, [[-58, 44], [52, 44 - s]]),
           (0, [[-58, 20], [-58, -28], [-8, -28], [-8, 20], [-58, 20]])]
    return out + [(2, [[8, y], [54, y - s / 2]]) for y in (16, -4, -24)] + [(2, [[-58, y], [54, y - s / 2]]) for y in (-48, -68)]


def round_the_world(k=0):
    """The world with an aeroplane going round it, further round on each step."""
    a = (150, 30, -60)[k % 3]
    meridian = lambda w: (1, [[w * math.sin(math.pi * i / 6), 58 * math.cos(math.pi * i / 6)] for i in range(7)])
    plane = arrange([(2, [[-16, -8], [16, 0], [-16, 8], [-8, 0], [-16, -8]])], turn=a - 90)
    return [(0, arc(0, 0, 58, 58, 0, 360, 14)), (1, [[-58, 0], [58, 0]]), meridian(26), meridian(-26), (2, arc(0, 0, 86, 86, a + 90, a + 14, 5)),
            *arrange(plane, dx=_at(a, 86)[0], dy=_at(a, 86)[1])]


def big_and_small(k=0):
    """A big figure with a small one next to it."""
    big, small = icons.person((2, 1)[k % 2]), icons.person(0)
    return arrange([(0, q) for _, q in big], scale=.94, dx=-18) + arrange([(1, q) for _, q in small], scale=.42, dx=(72, 80)[k % 2], dy=-54)


def phone_screen(k=0):
    """A phone and what is on it: 0 a message coming in, 1 somebody typing, 2 nothing: a cobweb."""
    k %= 3
    out = [(0, [[-44, -92], [-44, 92], [44, 92], [44, -92], [-44, -92]]), (0, [[-10, -80], [10, -80]])]
    if k == 0:
        return out + [(1, [[-30, 14], [-30, 58], [88, 58], [88, 14], [0, 14], [-14, -4], [-14, 14], [-30, 14]]), (2, [[-14, 44], [70, 44]]), (2, [[-14, 28], [44, 28]])]
    if k == 1:
        return out + [(1, [[-34, 4], [-34, 48], [34, 48], [34, 4], [10, 4], [0, -12], [-10, 4], [-34, 4]])] + [(2, arc(x, 26, 5, 5, 0, 360, 4)) for x in (-18, 0, 18)]
    c = [44, 92]
    rays = [[c, _at(a, 84, *c)] for a in (184, 210, 240, 266)]
    return out + [(1, q) for q in rays] + [(1, [_at(a, r, *c) for a in (184, 210, 240, 266)]) for r in (34, 66)] + [(2, [[-22, -36], [22, -36]])]


def half_lemon(k=0):
    """Half a lemon: 0 whole, 1 flattened, the juice running."""
    k %= 2
    rx, ry, cy = ((78, 78, 6), (92, 50, 30))[k]
    rim = [(1, arc(0, cy, rx, ry, 0, 360, 16))]
    cuts = [(0, [[.8 * rx * math.cos(math.radians(a)), cy + .8 * ry * math.sin(math.radians(a))],
                 [-.8 * rx * math.cos(math.radians(a)), cy - .8 * ry * math.sin(math.radians(a))]]) for a in (0, 45, 90, 135)]
    if not k:
        return rim + [(1, arc(0, cy, 62, 62, 0, 360, 12))] + cuts
    drop = lambda x, y: (2, [[x, y + 14], [x - 9, y - 6], [x, y - 14], [x + 9, y - 6], [x, y + 14]])
    return rim + cuts + [drop(-44, -46), drop(4, -74), drop(48, -42)]


def itchy_nose(k=0):
    """A face whose nose tickles, and then it has gone off."""
    if k % 2 == 0:
        return [(0, arc(0, 0, 80, 80, 90, 450, 14)), (0, [[-44, 30], [-28, 20], [-14, 28]]), (0, [[44, 30], [28, 20], [14, 28]]), (1, [[-6, 8], [6, -8], [-6, -10]]),
                (1, arc(0, -40, 14, 16, 0, 360, 6)), (2, [[-40, 56], [-14, 48]]), (2, [[40, 56], [14, 48]])]
    face = arrange([(0, arc(0, 0, 62, 62, 60, 330, 11)), (0, [[-16, 30], [6, 20], [-16, 10]]), (0, [[22, 30], [38, 20], [22, 12]])], dx=-34, dy=18, turn=-14)
    spray = [(1, [_at(a, 36, -10, 2), _at(a, r, -10, 2)]) for a, r in ((12, 104), (-8, 88), (-28, 116), (-48, 92), (-66, 100))]
    return face + spray + [(2, arc(x, y, 6, 6, 0, 360, 4)) for x, y in ((92, -10), (60, -78), (30, -92))]


def fever(k=0):
    """A thermometer: 0 climbing, 1 the top blown off it."""
    glass = [[-14, -48], [-14, 46], [-7, 58], [7, 58], [14, 46], [14, -48]]
    out = [(0, glass), (1, arc(0, -70, 28, 28, 55, -235, 9)), (1, [[0, -50], [0, (0, 56)[k % 2]]])]
    out += [(2, [[24, y], [42, y]]) for y in (-28, -8, 12, 32)]
    return out if k % 2 == 0 else out + [(1, [_at(a, 20, 0, 62), _at(a, 42, 0, 56)]) for a in (170, 130, 90, 50, 10)]


def high_shoe(k=0):
    """A high-heeled shoe; the second step taps its toe."""
    shoe = [[-74, 62], [-52, 66], [-22, 10], [26, -40], [82, -52], [92, -68], [30, -72], [-16, -34], [-48, 0], [-56, -72], [-66, -72], [-70, 10], [-74, 62]]
    return arrange([(0, shoe), (1, arc(-10, 34, 14, 10, 0, 360, 6)), (2, [[-90, -84], [96, -84]])], turn=(0, 7)[k % 2], scale=.96)


def torn_photo(k=0):
    """A photograph of two people torn down the middle, the halves further apart on the second step."""
    d = (6, 20)[k % 2]
    tear = [[0, 78], [-10, 46], [10, 16], [-8, -14], [8, -46], [0, -78]]
    left = [(0, [[0, 78], [-72, 78], [-72, -78], [0, -78], *tear[::-1][1:]]), (1, arc(-38, 24, 16, 18, 0, 360, 7)), (1, [[-64, -50], [-54, -16], [-24, -16], [-12, -50]])]
    right = [(0, [[0, 78], [72, 78], [72, -78], [0, -78], *tear[::-1][1:]]), (2, arc(38, 24, 16, 18, 0, 360, 7)), (2, [[16, -50], [24, -16], [54, -16], [64, -50]])]
    return arrange(left, dx=-d, turn=d / 3) + arrange(right, dx=d, turn=-d / 3)


def strong_arm(k=0):
    """A flexed arm; the muscle jumps."""
    b = (0, 16)[k % 2]
    return [(0, [[-96, -34], [-44, -20], [-20, 6 + b], [14, 14 + b], [36, -2], [40, 34], [26, 56], [34, 82], [66, 86], [78, 62], [70, 24], [72, -34], [44, -62], [-30, -60], [-96, -76]]),
            (1, [[-24, 30 + b], [-34, 48 + b]]), (1, [[2, 34 + b], [2, 54 + b]])]


def loudhailer(k=0):
    """A megaphone, and more noise coming out of it."""
    out = [(0, [[-80, -16], [-80, 16], [-46, 20], [20, 62], [20, -62], [-46, -20], [-80, -16]]), (0, [[-46, 20], [-46, -20]]), (0, [[-60, -18], [-52, -62], [-34, -62], [-38, -24]])]
    return arrange(out + [(1 + i % 2, arc(20, 0, r, r, 34, -34, 4)) for i, r in enumerate((34, 54, 76)[: 2 + k % 2])], turn=(0, 9)[k % 2])


def letter(k=0):
    """An envelope sealed with a daisy; then it is open and the letter is coming out."""
    body = [(0, [[-86, 34], [-86, -62], [86, -62], [86, 34], [-86, 34]])]
    if k % 2 == 0:
        return body + [(0, [[-86, 34], [0, -22], [86, 34]])] + arrange(daisy(6, 26, 8, r0=10, of=6), dy=-22)
    return [(0, [[-86, 20], [-86, -76], [86, -76], [86, 20], [0, -34], [-86, 20], [-60, 38]]), (0, [[60, 38], [86, 20]]),
            (1, [[-60, 2], [-60, 90], [60, 90], [60, 2]]), (2, [[-40, 68], [40, 68]]), (2, [[-40, 46], [40, 46]]), (2, [[-40, 24], [14, 24]])]


def swing_tag(k=0):
    """A price tag swinging on its string."""
    tag = [(0, [[-30, 48], [0, 74], [30, 48], [30, -84], [-30, -84], [-30, 48]]), (1, arc(0, 48, 7, 7, 0, 360, 5)), (2, [[0, 54], [-12, 84], [6, 100]]),
           (1, [[14, 12], [-10, 18], [-16, 4], [12, -14], [8, -30], [-16, -26]]), (1, [[0, 26], [0, -40]])]
    return arrange(tag, turn=(14, -14)[k % 2], scale=.95)


def phone_dial(k=0):
    """The dial of an old telephone: nine holes round it, as if the petals had been cut out."""
    t = 36 * (k % 3) / 2
    holes = [(1, arc(*_at(60 - 34 * i - t, 68), 13, 13, 0, 360, 4)) for i in range(9)]
    return [(0, arc(0, 0, 97, 97, 0, 360, 16)), (2, arc(0, 0, 32, 32, 0, 360, 7)), *holes]


def handset(k=0):
    """A telephone receiver off its hook, ringing."""
    body = [[-84, 22], [-80, 46], [-46, 60], [46, 60], [80, 46], [84, 22], [48, 12], [44, 32], [-44, 32], [-48, 12], [-84, 22]]
    cord = [[(-70 + 24 * i) if i < 6 else 58, -8 - 13 * (i % 2) - 6 * i] for i in range(7)]
    return arrange([(0, body), (2, cord)], turn=(12, -10)[k % 2]) + [(1, [[-26, 76], [-32, 94]]), (1, [[0, 78], [0, 98]]), (1, [[26, 76], [32, 94]])]


def tall_glass(k=0):
    """A glass on a stem: 0 empty, 1 filling, 2 full, with bubbles getting away."""
    k %= 3
    out = [(0, [[-46, 72], [-40, 34], [-16, 8], [0, 2], [16, 8], [40, 34], [46, 72], [-46, 72]]), (0, [[0, 2], [0, -76]]), (0, [[-36, -84], [0, -76], [36, -84], [-36, -84]])]
    if k:
        y = (30, 58)[k - 1]
        w = (36, 43)[k - 1]
        out += [(1, [[-w, y], [-w / 3, y + 5], [w / 3, y - 5], [w, y]])]
        out += [(1, arc(x, v + 14 * (k - 1), 5, 5, 0, 360, 4)) for x, v in ((-14, 22), (10, 34), (20, 66), (-22, 76))[: 2 * k]]
    return out


def inked_arm(k=0):
    """A forearm with a daisy inked on it, and the needle."""
    arm = [(0, [[-98, 34], [-40, 44], [40, 30], [98, 22]]), (0, [[-98, -52], [-30, -56], [40, -38], [98, -34]])]
    out = arm + arrange(daisy(8, 34, 10, r0=13, of=8), dx=-26, dy=-6)
    return out + ([(2, [[10, 8], [22, 24], [58, 84], [74, 74], [34, 18], [10, 8]])] if k % 2 == 0 else [(2, [[10, -18], [28, -26], [48, -8], [30, -4], [10, -18]])])


def one_eye_shut(k=0):
    """A face: 0 both eyes open, 1 one of them shut."""
    out = [(0, arc(0, 0, 90, 90, 90, 450, 14)), (1, arc(0, -8, 50, 46, 200, 340, 6)), (2, arc(-34, 28, 9, 14, 0, 360, 6))]
    return out + ([(2, arc(34, 28, 9, 14, 0, 360, 6))] if k % 2 == 0 else [(2, [[16, 34], [34, 20], [54, 32]]), (1, [[74, 74], [96, 96]]), (1, [[88, 60], [100, 66]])])


def thumb_down(k=0):
    """Thumbs down, lower on the second step."""
    fist = [[-60, 44], [34, 52], [48, 38], [40, 26], [52, 14], [42, 0], [50, -12], [38, -24], [6, -24], [14, -72], [0, -90], [-14, -76], [-30, -28], [-60, -12], [-60, 44]]
    return arrange([(0, fist), (1, [[-64, 52], [-90, 52], [-90, -18], [-64, -18]])], dy=(6, -6)[k % 2])


def velvet_rope(k=0):
    """The rope outside a club, swinging."""
    s = (-12, 12)[k % 2]
    post = lambda x: [(0, [[x, 44], [x, -72]]), (0, [[x - 18, -80], [x, -72], [x + 18, -80], [x - 18, -80]]), (1, arc(x, 54, 10, 10, 0, 360, 6))]
    rope = lambda d: (2, [[-74 + 148 * i / 8, 38 - d * math.sin(math.pi * i / 8) + s * math.sin(math.pi * i / 4) * .5] for i in range(9)])
    return post(-76) + post(76) + [rope(52), rope(66)]


def zipped(k=0):
    """A mouth zipped shut; the zip runs further on the second step."""
    x = (10, 56)[k % 2]
    out = [(0, arc(0, 0, 90, 90, 90, 450, 14)), (0, [[-46, 30], [-20, 30]]), (0, [[20, 30], [46, 30]]), (1, [[-56, -30], [56, -30]])]
    return out + [(1, [[a, -40], [a, -20]]) for a in range(-46, int(x) - 8, 18)] + [(2, [[x, -30], [x + 12, -40], [x + 4, -58], [x - 8, -46], [x, -30]])]


def two_faces(k=0):
    """0 a long face; 1 the opposite."""
    face = [(0, arc(0, 0, 90, 90, 90, 450, 14))]
    if k % 2 == 0:
        return face + [(1, arc(0, -62, 36, 26, 160, 20, 5)), (2, [[-52, 38], [-22, 50]]), (2, [[52, 38], [22, 50]]), (1, [[-36, 26], [-36, 14]]), (1, [[36, 26], [36, 14]])]
    return face + [(1, [[-46, -14], [46, -14], [28, -46], [-28, -46], [-46, -14]]), (2, [[-54, 26], [-34, 40], [-16, 26]]), (2, [[54, 26], [34, 40], [16, 26]])]


def card_hand(k=0):
    """Four cards fanned out from one hand, each showing its edge from behind the next; wider on the second step."""
    out, spread = [], (17, 25)[k % 2]
    front = [[-30, -40], [-30, 52], [30, 52], [30, -40], [-30, -40]]
    for i in range(4):
        a = spread * (1.5 - i)
        out += arrange(arrange([(i % 2, front if i == 3 else [[-30, -40], [-30, 52], [30 - 34 * (i < 3), 52]])], dy=36), turn=a, dy=-50)
    return out + arrange(arrange([(2, petals(6, 20, 7, of=6))], dy=44), turn=-1.5 * spread, dy=-50)


def crowned_pair(k=0):
    """Two court cards side by side, a crown on each."""
    s = (4, -4)[k % 2]
    card = [[-40, -84], [-40, 84], [40, 84], [40, -84], [-40, -84]]
    crown = [[-26, -8], [-30, 28], [-14, 10], [0, 34], [14, 10], [30, 28], [26, -8], [-26, -8]]
    K, Q = [(2, [[-12, -26], [-12, -66]]), (2, [[12, -26], [-12, -48], [12, -66]])], [(2, arc(0, -44, 14, 18, 0, 360, 8)), (2, [[4, -54], [16, -68]])]
    lay = lambda extra, x, t: arrange([(0, card), (1, [[a, b + 22] for a, b in crown]), *extra], scale=.92, dx=x, turn=t, dy=0)
    return lay(K, -50, 6 + s) + lay(Q, 50, -6 + s)


def needle_down(k=0):
    """A record with the arm on it, a quarter turn on at the second step."""
    t = 90 * (k % 2)
    groove = [_at(t + 40 * i, 80 - 1.9 * i, -14, -6) for i in range(21)]
    return [(0, arc(-14, -6, 86, 86, 0, 360, 16)), (1, groove), (2, arc(-14, -6, 16, 16, 0, 360, 6)), (2, [[90, 84], [84, 10], [44, -22]])]


def footwork(k=0):
    """A dance step drawn out on the floor: a pair of prints, where they go, and the pair they become."""
    def shoe(x, y, turn, role):
        return arrange([(role, [[0, 44], [15, 32], [16, 6], [9, -10], [-9, -10], [-13, 8], [-11, 32], [0, 44]]), (role, [[-9, -18], [9, -18], [7, -40], [-7, -40], [-9, -18]])],
                       dx=x, dy=y, turn=turn, scale=.92)
    a, b = shoe(-68, -46, 10, 0) + shoe(-28, -52, -8, 0), shoe(38, 44, -24, 1) + shoe(70, 20, -40, 1)
    way = [(2, [[-48, 8], [-34, 34]]), (2, [[-18, 48], [4, 54]])]
    return a + b + way if k % 2 == 0 else [(r, [[-x, y] for x, y in q]) for r, q in a + b + way]


def roof_alight(k=0):
    """A house: 0 whole, 1 the roof alight, 2 only the walls left."""
    k %= 3
    lean = (0, -6, 6)[k]
    if k == 2:
        return [(0, [[-66, -86], [-66, -40], [-44, -52], [-30, -86]]), (0, [[-16, -86], [-16, -30], [18, -30], [18, -86]]), (0, [[66, -86], [66, -52], [38, -44], [34, -86]]),
                *[(1, [[x - 16, -34], [x - 20, 0], [x - 6, -10], [x + 4, h], [x + 12, -6], [x + 18, -30]]) for x, h in ((-52, 40), (0, 74), (52, 34))]]
    walls = [(0, [[-62, -10], [-62, -86], [62, -86], [62, -10]]), (0, [[-82, -10], [0, 46], [82, -10], [-82, -10]]), (2, [[-14, -86], [-14, -42], [14, -42], [14, -86]])]
    if k == 0:
        return walls + [(2, [[-46, -36], [-46, -58], [-28, -58], [-28, -36], [-46, -36]]), (2, [[46, -36], [46, -58], [28, -58], [28, -36], [46, -36]])]
    fire = [[-62, 8], [-66, 40], [-46, 26], [-36, 70 + lean], [-18, 50], [2, 98], [18, 54], [36, 76 - lean], [44, 28], [66, 42], [60, 6]]
    return walls + [(1, fire), (1, [[-22, 30], [-10, 56], [2, 38], [14, 58], [22, 30]])]


MINE = {
    "clock_daisy": icons.Icon(clock_daisy, 4, {6: 134}, "a daisy that is a clock: twelve petals, two hands, a later hour each step"),
    "daisy_eye": icons.Icon(daisy_eye, 3, {11: 90}, "an eye whose lashes are a daisy's petals: open, narrowed, shut"),
    "half_lit": icons.Icon(half_lit, 2, {8: 150}, "a daisy lit on one half only, turned over"),
    "dizzy_daisy": icons.Icon(dizzy_daisy, 4, {6: 180}, "a daisy whose centre is a coil; spin it"),
    "daisy_chain": icons.Icon(daisy_chain, 2, {11: 90}, "daisies reaching for each other, then linked in a chain"),
    "chalk_daisy": icons.Icon(chalk_daisy, 2, {11: 50}, "the chalk outline of a fallen daisy and a numbered tent"),
    "wire_ball": icons.Icon(wire_ball, 2, {11: 60}, "a mirror ball turning on its wire, its glints changing places"),
    "finger_bow": icons.Icon(finger_bow, 2, {11: 70}, "a bow tied round a finger"),
    "tape_back": icons.Icon(tape_back, 2, {11: 80}, "a tape running backwards"),
    "finder": icons.Icon(finder, 2, {11: 70}, "a magnifying glass, empty and then with a daisy in it"),
    "moonlit": icons.Icon(moonlit, 2, {11: 70}, "a crescent, three stars taking turns to twinkle and a flower asleep"),
    "bye_hand": icons.Icon(bye_hand, 2, {11: 160}, "a hand waving"),
    "fool_cap": icons.Icon(fool_cap, 2, {11: 90}, "a fool's cap, its bells nodding"),
    "podium": icons.Icon(podium, 2, {11: 60}, "a podium with a star over the top step, rising"),
    "moneybox": icons.Icon(moneybox, 2, {11: 70}, "a money box with horns, a coin going in"),
    "ring_off": icons.Icon(ring_off, 2, {8: 160}, "an engagement ring, then struck out"),
    "front_page": icons.Icon(front_page, 2, {8: 150}, "a newspaper, its page turning"),
    "round_the_world": icons.Icon(round_the_world, 3, {11: 60}, "a globe with an aeroplane going round it"),
    "big_and_small": icons.Icon(big_and_small, 2, {11: 60}, "a big figure and a small one next to it"),
    "phone_screen": icons.Icon(phone_screen, 3, {11: 90}, "a phone: a message, somebody typing, a cobweb"),
    "half_lemon": icons.Icon(half_lemon, 2, {11: 90}, "half a lemon, then flattened with the juice running"),
    "itchy_nose": icons.Icon(itchy_nose, 2, {11: 120}, "a face whose nose tickles, and then it goes off"),
    "fever": icons.Icon(fever, 2, {11: 120}, "a thermometer climbing until the top blows off"),
    "high_shoe": icons.Icon(high_shoe, 2, {11: 60}, "a high-heeled shoe tapping"),
    "torn_photo": icons.Icon(torn_photo, 2, {11: 50}, "a photograph of two people torn in half"),
    "strong_arm": icons.Icon(strong_arm, 2, {11: 60}, "a flexed arm, the muscle jumping"),
    "loudhailer": icons.Icon(loudhailer, 2, {11: 190}, "a megaphone, louder on the second step"),
    "letter": icons.Icon(letter, 2, {11: 60}, "an envelope sealed with a daisy, then opened"),
    "swing_tag": icons.Icon(swing_tag, 2, {11: 60}, "a price tag swinging"),
    "phone_dial": icons.Icon(phone_dial, 3, {6: 170}, "a telephone dial going round"),
    "handset": icons.Icon(handset, 2, {11: 200}, "a telephone receiver ringing"),
    "tall_glass": icons.Icon(tall_glass, 3, {11: 60}, "a glass on a stem, filling, the bubbles getting away"),
    "inked_arm": icons.Icon(inked_arm, 2, {11: 50}, "a daisy inked on a forearm"),
    "one_eye_shut": icons.Icon(one_eye_shut, 2, {11: 60}, "a face, then one eye shuts"),
    "thumb_down": icons.Icon(thumb_down, 2, {11: 70}, "thumbs down"),
    "velvet_rope": icons.Icon(velvet_rope, 2, {11: 90}, "a velvet rope swinging between its posts"),
    "zipped": icons.Icon(zipped, 2, {11: 60}, "a mouth being zipped shut"),
    "two_faces": icons.Icon(two_faces, 2, {8: 170}, "a long face, and then the opposite; turn it over like a coin"),
    "card_hand": icons.Icon(card_hand, 2, {11: 80}, "four cards fanned out, wider on the second step"),
    "crowned_pair": icons.Icon(crowned_pair, 2, {8: 150}, "two court cards, crowned"),
    "needle_down": icons.Icon(needle_down, 2, {6: 160}, "a record with the arm on its groove"),
    "footwork": icons.Icon(footwork, 2, {11: 70}, "dance steps drawn on the floor, then the other way"),
    "roof_alight": icons.Icon(roof_alight, 3, {11: 170}, "a house, its roof alight, only the walls left"),
}
icons.add(MINE, {"clock_daisy": (2, {"calm"}), "daisy_eye": (2, {"playful"}), "half_lit": (2, {"calm"}), "dizzy_daisy": (3, {"playful"}),
                 "daisy_chain": (2, {"love"}), "chalk_daisy": (2, {"playful"}), "wire_ball": (3, {"party", "music"}), "finger_bow": (2, {"playful"}),
                 "tape_back": (2, {"music"}), "finder": (2, {"playful"}), "moonlit": (1, {"calm"}), "bye_hand": (3, {"people"}),
                 "fool_cap": (3, {"playful"}), "podium": (3, {"party"}), "moneybox": (2, {"playful"}), "ring_off": (2, {"love"}),
                 "front_page": (2, {"playful"}), "round_the_world": (2, {"place"}), "big_and_small": (2, {"people"}), "phone_screen": (2, {"love"}),
                 "half_lemon": (3, {"playful"}), "itchy_nose": (3, {"playful"}), "fever": (3, {"playful"}), "high_shoe": (3, {"party"}),
                 "torn_photo": (2, {"love"}), "strong_arm": (3, {"playful"}), "loudhailer": (4, {"party"}), "letter": (2, {"love"}),
                 "swing_tag": (2, {"playful"}), "phone_dial": (2, {"playful"}), "handset": (3, {"playful"}), "tall_glass": (3, {"party", "festive"}),
                 "inked_arm": (2, {"people"}), "one_eye_shut": (3, {"party", "playful"}), "thumb_down": (2, {"playful"}),
                 "velvet_rope": (2, {"party", "place"}), "zipped": (2, {"playful"}), "two_faces": (3, {"playful"}), "card_hand": (3, {"playful"}),
                 "crowned_pair": (3, {"playful"}), "needle_down": (3, {"music", "party"}), "footwork": (3, {"party", "music"}),
                 "roof_alight": (4, {"party", "place"})})
P = icons.icon


# --- the voice ----------------------------------------------------------------------------------------------------------

# Bar at which each line of the page starts, in its order (.25 = one beat). The page's first row is its own heading.
PRE = (0.10, 2.10, 4.10, 6.10)
VERSE_1 = (16.0, 17.0, 18.0, 19.0, 20.0, 21.0, 21.5, 22.0, 22.45, 23.0, 24.0, 25.0, 26.0, 27.0, 28.0, 29.0, 30.0, 31.0)
CHORUS = (1.5, 5.5)
VERSE_2 = (47.8, 48.9, 50.0, 50.9, 52.0, 53.0, 54.0, 55.0, 56.77, 57.8, 58.8, 60.1, 61.1, 62.1, 63.1,
           63.9, 64.15, 64.93, 65.93, 66.9, 67.9, 68.95, 69.9, 70.9, 71.9, 72.77, 73.95, 75.15, 76.17, 77.0, 77.9, 78.95)
OUTRO = (0.0, 1.35, 3.0, 4.0, 5.3, 6.3)


def onsets() -> list[tuple[str, float]]:
    part = lambda name, at, first=0: [(f"{name} line {i + 1}", first + n) for i, n in enumerate(at)]
    return ([("heading", 0)] + part("pre-chorus 1", PRE, 8) + part("verse 1", VERSE_1) + part("pre-chorus 2", PRE, 32) + part("chorus 1", CHORUS, 40)
            + part("verse 2", VERSE_2) + part("pre-chorus 3", PRE, 80) + part("chorus 2", CHORUS, 88) + part("outro 1", OUTRO, 96) + part("outro 2", OUTRO, 104))


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every row of the page with the bar it is sung on, dealt out in order."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, group in sections for line in group]
    table = onsets()
    rows = [Slot(n, 4, "line", ("song", 0), text=lines[i] if i < len(lines) else None, yours=i < len(lines), role=role)
            for i, (role, n) in enumerate(table)]
    return rows, [f"expected {len(table)} rows, found {len(lines)}"] if lines and len(lines) != len(table) else []


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """One row a line: where it is sung, and the line itself only on the owner's own screen (words=True)."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:20} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {(s.text or '') if words else len(s.text or '')}" for s in rows] + notes)


# Bar: row of the page, place in the row, digest. An edited page, or none, gives no word and the picture is drawn larger.
WORDS = {16: (6, -1, "8044aae1f868"), 20: (10, -1, "6ed0337140bd"), 24: (16, -1, "15eaa75240ae"),
         28: (20, -1, "56ccc4dcfc96"), 53: (35, -1, "222f930b8752"), 57: (38, 3, "82244417f956"),
         99: (70, 0, "fa690b82061e"), 100: (71, -1, "a3e1f4935b09")}


def token(rows: list[Slot], n: int) -> str | None:
    row, place, digest = WORDS[n]
    words = re.findall("[a-z0-9]+", (rows[row - 1].text or "").lower())
    if -len(words) <= place < len(words) and hashlib.sha256(words[place].encode()).hexdigest()[:12] == digest:
        return words[place].upper()
    return None


# --- light on the drums' five strokes -------------------------------------------------------------------------------------

def tinted(colors) -> list[int]:
    table = {"white": m.WHITE, "yellow": m.GOLD, "cyan": m.CYAN}
    return [table[c] for c in colors]


def strokes(beat: float, beats: float) -> list[float]:
    """The beats, from `beat`, on which a list starting there changes: its start and every drum stroke after it."""
    marks = [16 * n + s for n in range(4) for s in STROKES]
    first, last = 4 * beat, 4 * (beat + beats)
    return [beat] + [q / 4 for q in marks if first + 1.5 < q < last - 1.5] + [beat + beats]


def on_the_strokes(step, beat: float, beats: float) -> list:
    """step(i) for each stroke, every edge on the tenth of a second nearest its true time."""
    edges = [round(10 * (b - beat) * BEAT) for b in strokes(beat, beats)]
    scenes = [m.Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(map(step, range(len(edges))), edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def losing(i, a, b, k):
    """A star with fewer rays on every stroke: twelve, eight, seven, five, four."""
    j = i % 5 if k % 2 == 0 else 4 - i % 5                                    # an odd k gains them instead
    return m.spec((m.STAR12, m.STAR8, m.STAR7, m.STAR5, m.STAR4)[j], color=(a, b)[i % 2], rotate=(150, 214)[i % 2], size=(0, 26)[(i + k) % 2], hmove=(0, 186)[k // 2 % 2])


def yes_no(i, a, b, k):
    """A sheet nodding for yes, a cross for no, taking turns on the strokes."""
    if i % 2 == 0:
        return m.spec((m.LINE, m.RAILS)[k % 2], color=a, rotate=(64, 0)[k // 2 % 2], vmove=(196, 0)[k // 2 % 2], hmove=(0, 196)[k // 2 % 2])
    return m.spec(m.X, color=b, rotate=(4, 60)[i // 2 % 2], size=(40, 0)[i // 2 % 2], zoom=(0, 180)[k % 2], hmove=(0, 210)[k % 2], vmove=(206, 0)[k % 2])


def khatam(i, a, b, k):
    """Square against square an eighth of a turn round: the eight-pointed star of the tiles."""
    return m.spec((m.BOX, m.BOX, m.DIAMOND, m.BOX, m.OCTAGON)[(i + k) % 5], color=(a, b)[i % 2], rotate=(64, 16, 150, 48, 220)[i % 5], size=(0, 0, 40, 70, 20)[(i + k) % 5],
                  hmove=(204, 0)[i % 2], vmove=(0, 198)[i % 2], zoom=(188, 0)[k // 2 % 2])


def hands(i, a, b, k):
    """One blade of light going round like a clock hand, an hour a stroke."""
    return m.spec((m.LINE, m.LINE, m.CROSS)[i % 3 if k % 2 else 0], color=(a, a, b)[i % 3], rotate=(64 - 11 * i) % 64 or 64, hmove=(198, 0)[i % 2], vmove=(0, 198)[i % 2], wave=(0, 165)[k % 2])


def rays(i, a, b, k):
    """Facets: spots and bars sweeping across the room from a turning ball."""
    group, pic = (("arcs", m.DASH_RING), ("lines", m.BARS), ("arcs", m.SUN), ("lines", m.FAN5), ("arcs", m.SAW_RING))[(i + k) % 5]
    return m.spec(pic, group, color=(a, b)[i % 2], rotate=(146, 206)[(i + k) % 2], hmove=(200, 0)[i % 2], vmove=(0, 196)[i % 2], size=(0, 30)[i % 2])


def tiles(i, a, b, k):
    """The tile laid ring by ring: spots, a sun, a saw edge, and the star that fills it."""
    group, pic = (("arcs", m.FOUR_RINGS), ("arcs", m.SUN), ("lines", m.STAR8), ("arcs", m.SAW_RING), ("lines", m.STAR12))[(i + k) % 5]
    return m.spec(pic, group, color=(a, b)[i % 2], rotate=(160, 228)[i % 2], size=(110, 60, 30, 0, 0)[i % 5], zoom=(0, 178)[k % 2])


def torn(i, a, b, k):
    """The two halves of a sheet pulled apart, further on every stroke."""
    return m.spec((m.LINE, m.RAILS, m.SIDES, m.WEDGES, m.SHARDS)[i % 5], color=(a, b)[i % 2], rotate=(64, 60, 6, 170, 220)[(i + k) % 5], hmove=(184, 0)[k % 2], vmove=(0, 184)[k % 2])


def crowns(a, b) -> list:
    """A zigzag of light tipped left, one tipped right, and the last third of a second dark."""
    crown = lambda color, turn, tenths: m.Scene("lines", m.ZIGZAG, tenths / 10, {"color": color, "rotate": turn, "hmove": 180})
    group, dots, still = m.OFF
    return [m.Scene(group, dots, .3, dict(still)), crown(a, 4, 3), crown(b, 60, 2)]


MOVES = {f.__name__: f for f in (losing, yes_no, khatam, hands, rays, tiles, torn)}


# --- drawing ------------------------------------------------------------------------------------------------------------

def letters(text: str, colors, budget: int, y: float = 0, height: float = 150, width: float = 290, font: str = "Futural") -> list:
    scheme = "+".join(colors)
    m.SCHEMES.setdefault(scheme, tuple(colors))
    return m.lettering(text, font, scheme, height, y=y, budget=budget, width=width)


def draw(parts: list, colors=DAISY, size: float = 262, x: float = 0, y: float = 0, **how) -> list:
    return icons.render(parts, colors, size, x, y, **how)


def fallen(k: int, colors=DAISY) -> list:
    """One petal by itself, big, in a different attitude each time."""
    x, y, turn = ((-90, 60, 24), (80, 40, -30), (-40, -60, 100), (100, 70, -70), (0, 0, 10), (-110, -30, 60))[k % 6]
    return draw(loose(0, 0, turn, 3.6), (colors[k % 2],), 262, x, y)


def tile_badge(k: int = 0, colors=DAISY) -> list:
    """The A-Knot in the middle of the tile's crown of kites."""
    ring = [_at(90 + 15 * i, (99, 72)[i % 2]) for i in range(25)]
    return draw([(1, ring)], colors, 325, turn=15 * (k % 2)) + brand.knot(colors[0], size=300, budget=40)


LOVE, NOT = TITLE.upper().rsplit(" ", 1)       # LOVE ME / NOT: the petal's two answers


# --- the score ----------------------------------------------------------------------------------------------------------

TUMBLE, TUMBLE_BACK = {6: 176, 8: 156}, {6: 226, 7: 154}      # a petal on its way down
TURN, NOD = {8: 156, 11: 70}, {7: 154, 11: 90}   # lands face on, then turns about its upright or its level axis
AWAY = {11: 160}                                 # a picture with a word on it only sways: turned away, the word would read backwards
GAP = 0.41                                       # the projector's 0.3 s, and 0.11 s to spare on every send


class Score(m.Score):
    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed = rows, []

    def free(self, n: float, beat: float) -> int:
        return self.room(bar(n, beat) - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, **tags):
        """One picture, whole on its word."""
        reach = art.frame_bounds(points)
        if reach > art.PROJECTOR_LIMIT:
            points = art.shift(points, scale=(art.PROJECTOR_LIMIT - 1) / reach)
        if len(points) > self.free(n, beat):
            self.missed.append(f"{where(bar(n, beat))} beat {beat} {label}: {len(points)} points, room for {self.free(n, beat)}")
            return None
        return self._add(show.frame(bar(n, beat), label, points, move), text=text, picture=True, **tags)

    def tell(self, n: int, beat: float, label: str, name: str, k: int, colors, move: dict, size: float = 262, **how):
        """A picture with the line's own word under it when the page has that word, the picture alone and larger when not."""
        said = token(self.rows, n)
        if said:
            points = P(name, k, colors, 172, y=118, **how)
            budget = self.free(n, beat) - len(points)
            if m.readable(said, "Futural", budget):
                return self.pic(n, beat, label, points + letters(said, colors[1:2], budget, -205, 128), AWAY, said, word=True)
        return self.pic(n, beat, label, P(name, k, colors, size, **how), move)

    def ask(self, n: int, beat: float, colors, turn: dict) -> None:
        """The flower with what is left of it, and the line's one-word question (a question mark without the page)."""
        left, said = FALLS[n], token(self.rows, n)
        if said:
            points = draw(daisy(left, 100, 26), colors, 178, y=130)
            budget = self.free(n, beat) - len(points)
            if m.readable(said, "Futural", budget):
                self.pic(n, beat, f"{left} left, and the question", points + letters(said, colors[1:2], budget, -200, 150), AWAY, said, word=True, left=left)
                return
        self.pic(n, beat, f"{left} left, and a question", draw(asking(left), colors, 300), turn, left=left)

    def answer(self, n: int, beat: float, colors, k: int, no: bool) -> None:
        """What the petal said: LOVE ME, or NOT, dressed differently every time, with the flower as it is now."""
        left, word = FALLS[n], NOT if no else LOVE
        size, y, ty, tall = ((165, 145, -170, 190), (150, -160, 130, 200), (150, 160, -130, 240))[k % 3]
        points = draw(daisy(left, 100, 26), colors, size, y=y)
        budget = self.free(n, beat) - len(points)
        self.pic(n, beat, f"{left} left: {word}", points + letters(word, colors[1:] if no else colors[:2], budget, ty, tall), AWAY,
                 word, left=left)

    def list(self, n: float, beat: float, label: str, scenes: list, **tags):
        """A Program list, if it can be sent in time after the cue before."""
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        commands = cue.commands[:1] if last is not None and show.is_program(last) else cue.commands
        if last is not None and bar(n, beat) - show.cue_seconds(commands) - last.at < GAP - 1e-6:
            self.missed.append(f"{where(bar(n, beat))} beat {beat} {label}: no time for the list")
            return None
        return self._add(cue, scenes=scenes, **tags)

    def move(self, n: float, beat: float, name: str, colors, k: int = 0, beats: float = 4, rainbow: bool = False):
        """One of this song's own patterns, changing on the drums' strokes."""
        a, b = tinted(colors)[:2]
        step = lambda i: MOVES[name](i, a, b, k)
        if rainbow:
            step = lambda i: m.also(m.tint([MOVES[name](i, a, b, k)], m.OWN), flow=(205, 240)[k % 2])[0]
        return self.list(n, beat, f"{name.replace('_', ' ')} {k}{', every colour' if rainbow else ''}", on_the_strokes(step, beat, beats), look=f"own:{name}")

    def line(self, n: float, beat: float, name: str, colors, beats: float = 4, k: int = 0, move: dict | None = None, **how):
        """A look from the library on the song's grid; no size pulse, and always something turning or rippling."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors, k=k, **how)[0]
        if step.scenes:
            return self.list(n, beat, name, step.scenes, look=name)
        own = {} if name.startswith("logo:") else {i: v for i, v in (step.motion or {}).items() if i != 5 and v}
        return self.pic(n, beat, name, step.points, move or own or {11: 80}, look=name)

    def returns(self, n: int, name: str, colors, k: int = 0, beats: float = 4, rainbow: bool = False) -> None:
        """Dark, then beams that are whole on the kick."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.move(n, 0, name, colors, k, beats, rainbow)


def stem_and_flower(s: Score) -> None:
    """Bars 0-7, bass and pad: a stem of light, then the flower opens, back round the clock, three petals at a time."""
    s.move(0, 1.5, "hands", ("cyan", "white"), 0, 6.5)
    s.line(2, 0, "haze:light_sheet_sweep", ("cyan", "white"))
    s.move(3, 0, "yes_no", ("cyan", "white"), 0)
    for i, (n, beat) in enumerate(((4, 0), (4, 3), (5, 2), (6, 1))):
        s.pic(n, beat, f"{3 * i + 3} petals open", draw(daisy(3 * i + 3), DAISY, 325), {6: (136, 200, 138, 134)[i]})
    s.pic(7, 0, "the whole flower on its stem", draw(potted(12, 0), DAISY, 325), {11: 70})
    s.pic(7, 2.25, "it nods", draw(potted(12, 1), DAISY, 325), {11: 100})


def pre_chorus(s: Score, first: int, turn: int) -> None:
    """The same four lines three times, two bars each: every picture a step further on."""
    c, sky = first, (NIGHT, COOL)[turn]
    s.pic(c, .75 + turn / 2, "the flower is a clock", P("clock_daisy", 2 * turn, DAISY, 325), {6: 131} if turn else {11: 40})
    if turn == 0:
        s.pic(c, 3, "an hour later", P("clock_daisy", 1, DAISY, 325), {11: 60})
        s.pic(c + 1, 2, "the flower asleep", P("moonlit", 0, sky, 310), {11: 80})
        s.pic(c + 2, .25, "the stars change places", P("moonlit", 1, sky, 310), {11: 110})
        s.pic(c + 2, 2.25, "a bow round a finger", P("finger_bow", 0, SUNNY, 310), {11: 100})
        s.pic(c + 3, 0, "pulled tight", P("finger_bow", 1, SUNNY, 310, mirror=True), {7: 146})
        s.pic(c + 3, 2, "the tape runs back", P("tape_back", 0, NIGHT, 325), {11: 100})
        s.pic(c + 4, 0, "and back", P("tape_back", 1, NIGHT, 325), {8: 146, 11: 90})
    else:
        s.line(c + 1, 0, BUILTINS[c + 1], None, 4)
        s.move(c + 2, 0, "hands", ("white", "cyan"), 1, 3)
        s.pic(c + 2, 3, "a bow round a finger", P("finger_bow", 1, COOL, 310), {7: 150})
        s.pic(c + 3, 1, "the tape runs back", P("tape_back", 1, SUNNY, 325), {8: 146, 11: 60})
        s.move(c + 3, 3.5, "losing", ("white", "yellow"), 1, 2.5)
    s.pic(c + 4, 2.5, "looked for and found", P("finder", 1, (DAISY, SUNNY)[turn], 310, mirror=turn == 1), TURN)
    s.pic(c + 5, 1.5, "an eye with petals for lashes", P("daisy_eye", turn, DAISY, 325), {11: 70} if turn == 0 else {8: 140})
    s.pic(c + 5, 3.25, "it shuts", P("daisy_eye", 2, (DAISY, COOL)[turn], 325, y=40), {7: 146, 11: 140})
    s.pic(c + 6, 2, "half of it is dark", P("half_lit", turn, (DAISY, NIGHT)[turn], 325), {8: 142})
    s.pic(c + 7, 0, "a hand, and a petal let go", P("bye_hand", turn, (SUNNY, COOL)[turn], 262, x=-60, y=30) + draw(loose(0, 0, 40, 1.6), ("white",), 262, 200, -190), {11: 190})


def verse_1(s: Score) -> None:
    """Bars 16-31, the drums: a petal falls at every one-word question; odd bars lead with light, even bars with pictures."""
    s.returns(16, "losing", ("yellow", "white"), 0)
    s.ask(16, 3, DAISY, {8: 150})
    s.move(17, 1.5, "yes_no", ("cyan", "white"), 1, 2.5)
    s.pic(17, 3, "the highest step", P("podium", 1, NIGHT, 320), NOD)
    s.pic(18, 1, "the cap", P("fool_cap", 0, SUNNY, 310), {11: 170})
    s.pic(18, 3, "the money box", P("moneybox", 1, DAISY, 310), TURN)
    s.move(19, 1.5, "tiles", ("white", "yellow"), 0, 2.5)
    s.pic(19, 3, "the ring struck out", P("ring_off", 1, DAISY, 310), {8: 158})
    s.pic(20, .25, "a petal", fallen(1), TUMBLE)
    s.ask(20, 3, SUNNY, {8: 154})
    s.pic(21, 1, "a big laugh", P("laugh", 0, SUNNY, 310), {11: 180})
    s.pic(21, 3, "the front page", P("front_page", 0, NIGHT, 310), {8: 150})
    s.pic(22, 1, "once round the globe", P("round_the_world", 0, COOL, 325), {6: 150})
    s.pic(22, 3, "nobody in the glass", P("finder", 0, DAISY, 310, mirror=True), {7: 144, 11: 90})
    s.move(23, 1.5, "torn", ("yellow", "white"), 0, 2.5)
    s.pic(23, 3, NOT, letters(NOT, ("white", "yellow", "cyan"), 26, 0, 330, 320), {11: 190}, NOT)
    s.pic(24, .25, "a petal", fallen(2), TUMBLE_BACK)
    s.ask(24, 3, COOL, {8: 206})
    s.move(25, 1.5, "yes_no", ("yellow", "cyan"), 2, 2.5)
    s.pic(25, 3, "small, at the edge", P("person", 0, ("yellow",), 120, x=215, y=-160) + m.segs([((-60, -320), (-60, 320))], "white"), {9: 134, 11: 90})
    s.pic(26, 1, "a big one and a small one", P("big_and_small", 0, DAISY, 310), TURN)
    s.pic(26, 3, "two friends", P("couple", 0, ("yellow", "cyan"), 310), {8: 156})
    s.move(27, 1.5, "hands", ("cyan", "white"), 2, 2.5)
    s.pic(27, 3, "a message, at last", P("phone_screen", 0, DAISY, 310), {11: 190})
    s.pic(28, .25, "a petal", fallen(3), TUMBLE)
    s.ask(28, 3, DAISY, {8: 158})
    s.pic(29, 1, "half a lemon", P("half_lemon", 0, DAISY, 325), {6: 160})
    s.pic(29, 3, "flattened", P("half_lemon", 1, DAISY, 325), NOD)
    s.pic(30, 1, "a nose that tickles", P("itchy_nose", 0, DAISY, 310), {11: 60, 8: 150})
    s.pic(30, 3, "and goes off", P("itchy_nose", 1, DAISY, 325), {7: 144, 11: 200})
    s.move(31, 1.5, "losing", ("yellow", "white"), 1, 2.5)
    s.pic(31, 3, "off the scale", P("fever", 0, SUNNY, 320), {8: 150, 11: 200})


def chorus_1(s: Score) -> None:
    """Bars 40-47, the loudest voice: four petals pulled in eight bars. The voice stops for bars 43 and 47, and the wall says NOT."""
    s.returns(40, "losing", ("white", "yellow"), 2)
    s.move(40, 2.25, "yes_no", ("yellow", "white"), 3, 1.75)
    s.move(41, 0, "khatam", ("white", "cyan"), 0, 4)
    s.answer(42, 0, DAISY, 0, no=False)
    s.pic(42, 3, "a petal", fallen(0), TUMBLE_BACK)
    s.answer(43, 1.25, SUNNY, 1, no=True)
    s.move(44, 0, "tiles", ("yellow", "white"), 1, 4)
    s.pic(44, 2.25, "the mark in the tile", tile_badge(0, NIGHT), {8: 150}, look="own:tile_badge")
    s.move(45, 1, "torn", ("white", "cyan"), 1, 3)
    s.answer(46, 0, COOL, 2, no=False)
    s.pic(46, 3, "a petal", fallen(4), TUMBLE_BACK)
    s.answer(47, 1.25, NIGHT, 0, no=True)


def verse_2a(s: Score) -> None:
    """Bars 48-63: the voice changes; turquoise leads. Its bedroom lines get light, never a picture."""
    s.move(48, 0, "rays", ("cyan", "white"), 0)
    s.pic(48, 3, "its head is spinning", P("dizzy_daisy", 0, DAISY, 325), {6: 186})
    s.line(49, 1.25, "logo:knot_hexagon", ("white", "cyan"), move={8: 143, 11: 50})
    s.move(49, 3.75, "khatam", ("cyan", "yellow"), 1, 3)
    s.pic(50, 1.5, "a high shoe", P("high_shoe", 0, COOL, 320), {8: 143, 11: 120})
    s.move(51, 0, "losing", ("white", "cyan"), 0, 3)
    s.pic(51, 3, "the photograph torn", P("torn_photo", 1, DAISY, 325), NOD)
    s.line(52, 1.5, BUILTINS[52], None, 5)
    s.pic(53, 1, "two bangs", P("shock", 1, SUNNY, 325), {8: 160})
    s.tell(53, 3, "the arm", "strong_arm", 1, SUNNY, NOD, 310)
    s.pic(54, 1, "somebody typing", P("phone_screen", 1, COOL, 310), TURN)
    s.pic(54, 3, "the title's letters in the wrong order", scrambled(s.free(54, 3)), {8: 146, 11: 190})
    s.move(55, 1.5, "yes_no", ("cyan", "white"), 0, 2.5)
    s.pic(55, 3, "louder", P("loudhailer", 0, SUNNY, 320), {7: 146, 11: 215})
    s.pic(56, .75, "a petal in the gap", fallen(5), TUMBLE)
    s.answer(56, 3, DAISY, 1, no=False)
    s.tell(57, 1.5, "a letter", "letter", 0, DAISY, NOD, 325)
    s.pic(57, 3, "opened", P("letter", 1, DAISY, 325), {8: 150})
    s.pic(58, 1.5, "a price", P("swing_tag", 0, COOL, 320), {6: 140, 8: 146})
    s.pic(58, 3, "read closely", P("finder", 0, SUNNY, 320), {8: 146, 11: 90})
    s.move(59, 1.5, "torn", ("cyan", "white"), 1, 2.5)
    s.pic(59, 3, "birds let go", P("birds", 1, ("white", "yellow"), 325), {8: 152, 10: 131, 11: 90})
    s.line(60, 1.5, "logo:knot_diamond", ("cyan", "white"), move={7: 148, 11: 50})
    s.pic(61, .5, "the dial", P("phone_dial", 0, DAISY, 325), {6: 176})
    s.pic(61, 2.25, "it rings", P("handset", 0, SUNNY, 320), {7: 150, 11: 215})
    s.pic(62, 0, "typing", P("phone_screen", 1, NIGHT, 310), {8: 139, 11: 130})
    s.pic(62, 3, "nothing but a cobweb", P("phone_screen", 2, NIGHT, 320), {8: 146})
    s.pic(63, 1, "two daisies reach", P("daisy_chain", 0, DAISY, 325), NOD)
    s.pic(63, 3.25, "linked", P("daisy_chain", 1, DAISY, 325), TURN)


def verse_2b(s: Score) -> None:
    """Bars 64-79: the party. Two more petals; the voice runs on and the light with it."""
    s.pic(64, .5, "a petal", fallen(1), TUMBLE)
    s.answer(64, 3, SUNNY, 2, no=True)
    s.move(65, 1.5, "rays", ("yellow", "cyan"), 1, 2.5)
    s.pic(65, 3, "down to the floor", P("dancer", 2, ("yellow", "white"), 320), NOD)
    s.pic(66, 1.25, "a daisy in ink", P("inked_arm", 0, DAISY, 325), {7: 146, 11: 60})
    s.pic(66, 3.5, "it stays", P("inked_arm", 1, DAISY, 325), {8: 142, 11: 70})
    s.move(67, 2, "tiles", ("cyan", "white"), 2, 3)
    s.pic(67, 3.5, "a door", P("door", 0, ("white", "yellow"), 320), TURN)
    s.pic(68, 1, "wide open", P("door", 2, ("white", "yellow"), 320), {8: 150, 11: 110})
    s.pic(68, 3.25, "the floor is full", P("dancefloor", 0, DAISY, 325), {7: 142, 11: 170})
    s.pic(69, 1.25, "a smile", P("one_eye_shut", 0, SUNNY, 310), {8: 144, 11: 90})
    s.pic(69, 3, "one eye shuts", P("one_eye_shut", 1, SUNNY, 310), {8: 150})
    s.line(70, 1.5, "logo:wall_corners", ("yellow", "white"), move={8: 154, 11: 40})
    s.pic(71, .5, "an empty glass", P("tall_glass", 0, NIGHT, 320), NOD)
    s.pic(71, 2.25, "filling", P("tall_glass", 1, DAISY, 320), TURN)
    s.pic(72, 0, "over the top", P("tall_glass", 2, DAISY, 320), {8: 142, 11: 90})
    s.pic(72, 2.5, "the eleventh petal", fallen(2), TUMBLE_BACK)
    s.answer(73, .75, DAISY, 0, no=False)
    s.pic(73, 3, "the rope", P("velvet_rope", 0, SUNNY, 325), {7: 142, 11: 150})
    s.move(74, 1.5, "yes_no", ("yellow", "white"), 2, 2.5)
    s.pic(74, 3, "two sides talking", P("bubble", 0, ("white", "cyan"), 320), {8: 156})
    s.pic(75, 1, "a mouth", P("zipped", 0, SUNNY, 310), TURN)
    s.pic(75, 3, "zipped", P("zipped", 1, SUNNY, 310), {7: 156, 11: 190})
    s.pic(76, 1, "the rope swings", P("velvet_rope", 1, COOL, 325), {8: 154, 11: 200})
    s.pic(76, 3, "and in they come", P("people", 1, COOL, 325), {8: 146, 11: 150})
    s.pic(77, 1, "a long face", P("two_faces", 0, SUNNY, 310), {8: 150, 11: 60})
    s.pic(77, 3, "turned over", P("two_faces", 1, SUNNY, 310), {8: 172})
    s.pic(78, 1, "a hand of cards", P("card_hand", 1, DAISY, 325), {8: 142, 11: 170})
    s.pic(78, 3.75, "two crowned", P("crowned_pair", 0, DAISY, 325), {8: 146})
    s.list(79, 2.25, "a crown each, then dark", crowns(m.GOLD, m.WHITE), look="own:crowns")


def every_colour(s: Score) -> None:
    """Bars 80-87, the last eight with drums: the tape runs back, the flower has all its petals again, each its own colour.
    Then they go at once, and the last one is NOT."""
    s.move(80, 0, "losing", ("white", "yellow"), 1, 4, rainbow=True)
    s.pic(80, 2.25, "all twelve again, every colour", icons.render([(i, q) for i, q in enumerate(coloured_petals(12))], SIX, 325, each=True), {6: 158})
    s.move(81, .75, "hands", ("white", "yellow"), 3, 3.25, rainbow=True)
    s.pic(81, 3, "the clock runs", P("clock_daisy", 3, ("yellow", "red", "cyan"), 325), {6: 230})
    s.pic(82, 1, "the bow", P("finger_bow", 0, ("green", "red", "yellow"), 310, each=True), {7: 156})
    s.pic(82, 3, "the tape", P("tape_back", 0, SIX, 325, each=True), {7: 156, 11: 70})
    s.move(83, 1.5, "tiles", ("white", "yellow"), 3, 4, rainbow=True)
    s.move(84, .5, "rays", ("white", "yellow"), 2, 3, rainbow=True)
    s.line(84, 3, "logo:knot_rainbow", None, move={8: 166, 11: 40})
    s.pic(85, 1.5, "the eye, wide", P("daisy_eye", 0, SIX, 325, each=True), {8: 143, 11: 90})
    s.move(86, 0, "khatam", ("white", "yellow"), 2, 3, rainbow=True)
    s.pic(86, 2.25, "half of it goes", icons.render([(i, q) for i, q in enumerate(coloured_petals(6))], SIX, 325, each=True) + draw([(0, arc(0, 0, 26, 26, 0, 360, 6))], ("white",), 325),
          {6: 172})
    s.answer(87, 0, ("magenta", "yellow", "white"), 0, no=True)


def coloured_petals(left: int) -> list:
    """The petals as strokes of their own, so that each can have its colour."""
    line = petals(left)
    return [line[4 * i:4 * i + 5] for i in range(left)]


def scrambled(budget: int) -> list:
    """LOVE with its letters out of order, each at its own height."""
    word, out = LOVE.split()[0], []
    for i, j in enumerate((0, 2, 1, 3)):
        out += art.shift(letters(word[j], (DAISY[i % 3],), max(8, budget // 4), 0, 170), dx=-222 + 148 * i, dy=(50, -50)[i % 2])
    return out


def made_of_light(s: Score) -> None:
    """Bars 88-95, the drums gone, bass and a held voice: the bare centre becomes a tile, in beams alone."""
    s.returns(88, "khatam", ("white", "cyan"), 1, 4)
    s.line(88, 3, "haze:portal", ("white", "cyan"))
    s.move(89, 1.5, "tiles", ("cyan", "white"), 0, 4)
    s.line(90, 0, "haze:gateway", ("cyan", "white"))
    s.line(90, 2, "haze:sunburst_breathe", ("white", "yellow"))
    s.move(91, .5, "khatam", ("yellow", "white"), 2, 4)
    s.line(91, 2.5, "haze:scissor_planes", ("yellow", "white"))
    s.move(92, 1, "torn", ("cyan", "white"), 0, 4)
    s.line(92, 3, "haze:three_planes", ("cyan", "white"))
    s.line(93, 1.25, "haze:corkscrew", ("white", "cyan"))
    s.move(93, 3.75, "tiles", ("white", "yellow"), 1, 4)
    s.line(94, 1.5, "haze:triangle_corridor", ("yellow", "white"))
    s.line(95, .5, "haze:tunnel", ("white", "cyan"))
    s.move(95, 3, "khatam", ("cyan", "white"), 3, 2)


def dance_floor(s: Score) -> None:
    """Bars 96-103, everything muffled: the flower's outline in chalk under a mirror ball."""
    s.pic(96, 1.25, "where it fell", P("chalk_daisy", 0, NIGHT, 325), {7: 142, 11: 70})
    s.pic(96, 3.5, "the ball", P("wire_ball", 0, DAISY, 325), {8: 154, 11: 60})
    s.pic(97, 1.75, "the needle", P("needle_down", 0, DAISY, 325), {6: 168})
    s.move(98, .25, "rays", ("white", "yellow"), 0, 3.75)
    s.tell(99, 0, "hands", "hands", 0, SUNNY, {11: 170}, 325)
    s.pic(99, 2, "hands again", P("hands", 1, SUNNY, 325), {7: 150, 11: 180})
    s.tell(100, 1, "three dancers", "dancefloor", 1, NIGHT, NOD, 325)
    s.pic(100, 3.25, "the ball has turned", P("wire_ball", 1, COOL, 325), {8: 156, 11: 60})
    s.pic(101, 1.5, "the steps", P("footwork", 0, DAISY, 325), {7: 146, 11: 90})
    s.pic(101, 3.75, "and the other foot", P("footwork", 1, DAISY, 325), {8: 146, 11: 90})
    s.pic(102, 2, "a house", P("roof_alight", 0, NIGHT, 320), TURN)
    s.pic(103, 0, "its roof alight", P("roof_alight", 1, DAISY, 320), {11: 190})
    s.pic(103, 2, "only the walls", P("roof_alight", 2, DAISY, 320), {7: 138, 11: 215})


def credits(s: Score) -> None:
    """Bars 104-113: the names in lights, the bare centre growing into a tile between them, and the last petal's answer."""
    first, second, third = ARTIST.upper().split(", ")
    top, low = second.split()
    s.move(104, .5, "rays", ("cyan", "white"), 2, 3.5)
    s.pic(104, 3, first, letters(first, ("white", "yellow"), min(56, s.free(104, 3)), 0, 230, 320), {11: 140}, first)
    s.pic(105, 1, "the bare centre is a star", draw(rosette(0), COOL, 325), {6: 170})
    s.pic(106, 0, second, letters(top, ("cyan", "white"), 40, 130, 210, 300) + letters(low, ("white", "cyan"), 38, -140, 210, 300), {11: 140}, second)
    s.move(106, 2.5, "tiles", ("white", "cyan"), 3, 3)
    s.pic(107, 1, "the star has a crown", draw(rosette(1), DAISY, 325), {6: 218})
    s.pic(107, 3.25, third, letters(third, ("yellow", "white"), min(50, s.free(107, 3.25)), 0, 230, 320), {11: 140}, third)
    s.move(108, 2.5, "rays", ("yellow", "white"), 3, 1.5)
    s.line(109, 0, BUILTINS[109], None, 6)
    s.pic(110, 2, "the whole tile", draw(rosette(2), DAISY, 325), {6: 160})
    s.pic(111, 1, "a wall of them", draw(zellige(0), DAISY, 325), {6: 150, 8: 140})
    s.pic(112, 0, LOVE, letters(LOVE, ("white", "yellow"), s.free(112, 0), 0, 210, 320), {11: 140}, LOVE)
    s.pic(112, 2.5, NOT, letters(NOT, ("cyan",), s.free(112, 2.5), 0, 360, 320, font="Cursive"), {11: 60}, NOT)
    s.dark(bar(113.25), "dark")


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    stem_and_flower(s)
    pre_chorus(s, 8, 0)
    verse_1(s)
    pre_chorus(s, 32, 1)
    chorus_1(s)
    verse_2a(s)
    verse_2b(s)
    every_colour(s)
    made_of_light(s)
    dance_floor(s)
    credits(s)
    s.cues.sort(key=lambda cue: cue.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads the user's own, if there is one."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    import sys
    if "--slots" in sys.argv:
        print(slot_report())
    else:
        for q in cues("" if "--ours" in sys.argv else None):
            print(f"{q.at:7.2f}  {where(q.at):32}  {q.seconds:.2f}s slack {q.slack or 0:+.2f}  {len(q.points or []):3d}  {q.label}")
