"""Calm Down - Rema (the solo version). A hibiscus opens in the heat, and turned upside down it is her skirt.

The file is 219.813 s decoded, the row's length exactly.

Grid, measured on this file: 107.000 BPM, bar n starts at 0.015 + 2.24299 n seconds.
  - tools.beatgrid fits 107.000 and a first beat at 0.015 s to the kicks. Fitted apart, the first, middle and last thirds of the
    song give the same phase within 4 ms: no drift, and no half or double time (kick on every beat).
  - The bar line: the low drum answers on beat 1.5 and the bass figure starts over on beat 0 of bars 16, 48, 58 and 80. The rim
    plays 3-3-2: onsets on sixteenths 0, 3, 6, 8, 11 and 14 of every bar with drums. That is the sway of the whole show.
  - The three choruses are one recording: bars 9-10 against 41-42 and 73-74, and 17-18 against 49-50 and 81-82, correlate at
    0.94-0.99 with a lag of 0.0000 s. So one table of onsets serves all three, 32 bars apart.
  - The bass (20-120 Hz between the kicks) is out in bars 0-15, comes in on bar 16, leaves at 40, returns at 48, stops dead
    after beat 0 of bar 57, returns at 58, stops dead at 71, returns at 80. The drums stop for bars 88-89, come back at 90 and
    everything ends on the line of bar 96 (215.34 s).

    bars     time     what plays                              what is on the wall
    0-7      0:00     guitar and rim, no bass                 haze only: one sheet of sun, then two, a harp, a fan
    8-15     0:18     chorus, first half, no bass             the bud. Title word falls; heart, padlock, orange pop, hand fan
    16-23    0:36     BASS. chorus, second half (vocables)    the flower half open; she sways; ripples on the running eighths
    24-31    0:54     verse 1, a rhyme on beat 1.5            the party: flags, the girl, the others, a wave, she walks off
    32-39    1:12     the short lines                         eyes over a fan, the odd stem out, the heat, gum blown till it bursts
    40-47    1:30     chorus, no bass                         the same story a step on, in coral
    48-56    1:48     BASS. second half                       nine bars of haze: the flower is made of light sheets, no picture
    57       2:08     drums stop, voice alone                 a lit house
    58-70    2:10     BASS. verse 2                           hammock, sunrise, flower on the mind, phone, links, a heart that breaks
    71       2:39     drums stop                              one petal falls
    72-79    2:41     chorus, no bass                         gold and red; the padlock springs, the flower grows out of it
    80-87    2:59     BASS AND PEAK. second half              the whole flower, every petal its colour: the only rainbow
    88-89    3:17     drums stop, the voice trails off        the artist's name
    90-95    3:22     DRUMS. the groove alone                 the projector's own dancer in green, the two of them, the title, the bud shuts

The motif is one flower (`hibiscus`) that is further open at each return: a bud at 8, half open at 16, made of beams at 48, on its
stem at 72, the whole wall at 80. In the sad half of verse 2 it droops and drops a petal. She (`sun_dress`) wears it upside down.
Her dress is always yellow. The signature movement is `sway`: Program steps cut 3-3-2 like the rim, leaning one way then the
other, so the light has hips. Running eighths in the voice are answered by eight steps of ripples or petals.

Afrobeats has no risers, so there are none: before each return light is taken away, it is dark for 1.1 s, and the first light is a
Program graphic because only those appear whole on a beat. Colours: sun yellow, coral (the laser's red beside yellow), leaf green,
white. Three at most in any look until bar 80, every colour in bars 80-87, three again after.

Vocal onsets are the voice left when the median of the groove is taken away, in sixteenths. The lines of the choruses and the rhyme
words of verse 1 (all four on beat 1.5) are clear. Words inside the quick lines of bars 32-39 and 58-70 are good to about a quarter
of a beat. The web's line timings agree with those onsets, so no offset was needed; none of them is used at run time.

Words: the title is ours. A few plain words come from the user's page at run time, by row and digest; without the page the same
pictures are drawn larger. Lines about her body or the drink get a dance and an orange. Credits: REMA (88), CALM DOWN (94).
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE, ARTIST = "Calm Down", "Rema"
AUDIO = "music/calm-down.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "calm-down-lyrics.txt"
DURATION, BPM, BAR0 = 219.813, 107.0, 0.015
G = m.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(0, "heat haze"), (8, "chorus 1: the bud"), (16, "chorus 1: half open"), (24, "verse 1: the party"),
            (32, "verse 1: short lines"), (40, "chorus 2: coral"), (48, "chorus 2: haze"), (57, "home"), (58, "verse 2"),
            (65, "verse 2: the heart"), (71, "one petal"), (72, "chorus 3: gold"), (80, "chorus 3: RAINBOW"),
            (88, "the artist"), (90, "the groove alone"), (94, "the title")]
CHORUSES = (8, 40, 72)
DROPS = (16, 48, 58, 80, 90)                  # returns of the bass or the drums, each out of the dark
PEAK, PEAK_END = 80, 88                       # every colour here and nowhere else
HAZE_SECTION = (48, 57)
BLACKOUT = 1.10                               # holds the switch to Program mode, a whole list and the command gaps
BUILTINS = {22: "prog:animation_a:26", 91: "prog:animation_b:3"}
RIM = (3, 3, 2, 3, 3, 2)                      # sixteenths

SUN = ("yellow", "white", "green")            # petal, stamen, leaf
CORAL = ("red", "yellow", "green")
GOLD = ("yellow", "red", "white")
HER = ("yellow", "white")
SIX = icons.PALETTE

arc, arrange = icons.arc, icons.arrange


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  " + next((name for first, name in reversed(SECTIONS) if n >= first - 1e-6), "intro")


# --- pictures of this song's own (strokes in a box of -100..100, y up) ------------------------------------------------

def _petal(angle, inner, outer, width):
    """One petal from the heart of the flower out and back, its tip a little ruffled."""
    a = math.radians(angle)
    side = [(inner, 0), (inner + .55 * (outer - inner), width), (outer, width * .55), (outer * .93, 0),
            (outer, -width * .55), (inner + .55 * (outer - inner), -width), (inner, 0)]
    return [[r * math.cos(a) - w * math.sin(a), r * math.sin(a) + w * math.cos(a)] for r, w in side]


def _leaf(x, y, dx, dy):
    """A pointed leaf from (x, y) out to (x + dx, y + dy) and back."""
    return [[x, y], [x + .4 * dx - .25 * dy, y + .4 * dy + .25 * abs(dx)], [x + dx, y + dy],
            [x + .55 * dx + .2 * dy, y + .55 * dy - .22 * abs(dx)], [x, y]]


def hibiscus(k=0):
    """0 a bud; 1 the bud splitting; 2 half open, side on; 3 open on its stem; 4 the whole wall in flower; 5 it droops."""
    k %= 6
    stem = [[0, -98], [-5, -55], [0, -12]]
    leaves = [(2, _leaf(-3, -70, -46, 22)), (2, _leaf(-3, -48, 46, 24))]
    if k == 0:
        return [(2, stem), *leaves, (0, [[0, -12], [-22, 14], [-20, 48], [0, 84], [20, 48], [22, 14], [0, -12]]),
                (0, [[0, 84], [-6, 44], [6, 8]])]
    if k == 1:
        return [(2, stem), *leaves, (0, [[0, -12], [-34, 18], [-44, 62], [-12, 40], [0, 92], [12, 40], [44, 62], [34, 18], [0, -12]]),
                (1, [[0, 12], [0, 62]])]
    if k == 2:
        return [(2, stem), *leaves, (0, [[0, -12], [-28, 16], [-82, 40], [-70, 66], [-34, 58], [-22, 88], [0, 74], [22, 88], [34, 58],
                                         [70, 66], [82, 40], [28, 16], [0, -12]]),
                (1, [[0, 10], [8, 98]]), (1, [[-6, 86], [20, 92]])]
    if k == 3:
        flower = [(0, _petal(90 + 72 * i, 8, 62, 25)) for i in range(5)]
        return [(2, [[0, -98], [-6, -60], [0, -24]]), (2, _leaf(-4, -72, -50, 18)), (2, _leaf(-4, -72, 50, 18)),
                *arrange(flower, dy=36), (1, [[0, 36], [16, 64], [26, 74]]), (1, arc(26, 74, 5, 5, 0, 360, 4))]
    if k == 4:
        out = [(0, _petal(90 + 72 * i, 12, 98, 42)) for i in range(5)]
        out += [(1, [[14 * math.cos(math.radians(126 + 72 * i)), 14 * math.sin(math.radians(126 + 72 * i))],
                     [52 * math.cos(math.radians(126 + 72 * i)), 52 * math.sin(math.radians(126 + 72 * i))]]) for i in range(5)]
        return out + [(1, arc(0, 0, 12, 12, 0, 360, 6))]
    return [(2, [[-8, -98], [-20, -20], [0, 52], [34, 62], [52, 34]]), (2, _leaf(-16, -46, -42, -14)),
            (0, [[52, 34], [30, 14], [24, -26], [40, -10], [54, -34], [64, -10], [82, -22], [74, 16], [52, 34]]),
            (0, arrange([(0, _petal(0, 0, 30, 9))], dx=30, dy=-82, turn=20)[0][1])]


def sun_dress(k=0):
    """A girl whose skirt is the flower upside down. 0 hips left, 1 hips right, 2 a twirl, 3 she walks off, 4 at ease."""
    k %= 5
    lean = (-16, 16, 0, 6, 0)[k]
    waist, hip = [lean * .4, 18], [lean, -8]
    wide = (52, 52, 84, 46, 44)[k]
    hem = [[lean + wide * u, -48 + dy] for u, dy in ((-1, 6), (-.72, -8), (-.36, 4), (0, -10), (.36, 4), (.72, -8), (1, 6))]
    if k == 2:
        hem = [[x, y + 14] for x, y in hem]
    dress = [[-15, 52], [waist[0] - 10, waist[1]], [hip[0] - 21, hip[1]], *hem, [hip[0] + 21, hip[1]], [waist[0] + 10, waist[1]], [15, 52], [0, 42], [-15, 52]]
    head = arc(-lean * .3, 76, 14, 16, 90, 450, 7)
    arms = {0: ([[-15, 52], [-48, 74], [-34, 98]], [[15, 52], [44, 30], [18, 10]]),
            1: ([[15, 52], [48, 74], [34, 98]], [[-15, 52], [-44, 30], [-18, 10]]),
            2: ([[-15, 52], [-52, 78], [-20, 100]], [[15, 52], [52, 78], [20, 100]]),
            3: ([[-15, 52], [-50, 40], [-84, 52]], [[15, 52], [36, 30], [30, 6]]),
            4: ([[-15, 52], [-32, 26], [-24, -4]], [[15, 52], [32, 26], [24, -4]])}[k]
    legs = {0: ([[-24, -50], [-18, -98]], [[-6, -50], [10, -98]]), 1: ([[24, -50], [18, -98]], [[6, -50], [-10, -98]]),
            2: ([[-10, -40], [-8, -98]], [[12, -40], [40, -72], [18, -84]]), 3: ([[-4, -50], [-26, -98]], [[14, -50], [40, -94]]),
            4: ([[-10, -52], [-8, -98]], [[10, -52], [8, -98]])}[k]
    hair = [[-lean * .3 - 10, 90], [-lean * .3 - 24, 72], [-lean * .3 - 18, 52]]
    return [(0, dress), (1, head), (1, hair), *[(1, p) for p in arms], *[(1, p) for p in legs]]


def folding_fan(k=0):
    """A hand fan: 0 flung wide, 1 half shut, 2 snapped shut."""
    k %= 3
    if k == 2:
        return [(0, [[-6, -80], [-9, 84], [9, 84], [6, -80], [-6, -80]]), (1, arc(0, -84, 9, 9, 0, 360, 5))]
    span, n = ((78, 7), (36, 5))[k]
    ribs = [90 + span - 2 * span * i / (n - 1) for i in range(n)]
    P = lambda a, r: [r * math.cos(math.radians(a)), -48 + r * math.sin(math.radians(a))]
    rim = [p for a, b in zip(ribs, ribs[1:]) for p in (P(a, 94), P((a + b) / 2, 101))] + [P(ribs[-1], 94)]
    out = [(0, [P(ribs[0], 8), *rim, P(ribs[-1], 8)]), (0, [P(a, 46) for a in ribs])]
    return arrange(out + [(1, [P(a, 8), P(a, 94)] if i % 2 else [P(a, 94), P(a, 8)]) for i, a in enumerate(ribs[1:-1])],
                   scale=(1, 1.25)[k], dy=(0, 10)[k])


def soda_bottle(k=0):
    """A cold bottle of orange pop with a straw; the bubbles climb."""
    k %= 2
    glass = [[-12, 62], [-12, 34], [-32, 6], [-26, -28], [-34, -60], [-30, -98], [30, -98], [34, -60], [26, -28], [32, 6], [12, 34], [12, 62], [-12, 62]]
    lift = 14 * k
    return [(0, glass), (1, [[-31, 0], [31, 0]]), (2, [[4, -84], [8, 80], [34, 98]]),
            *[(1, arc(x, y + lift, 6, 6, 0, 360, 4)) for x, y in ((-14, -76), (16, -56), (-12, -34))]]


def orange_wheel(k=0):
    """A slice of orange, face on, a segment further round each step."""
    turn = 20 * (k % 3)
    rim = [(0, arc(0, 0, 96, 96, 0, 360, 18)), (1, arc(0, 0, 80, 80, 0, 360, 14))]
    return arrange(rim + [(1, [[80 * math.cos(math.radians(a)), 80 * math.sin(math.radians(a))],
                               [-80 * math.cos(math.radians(a)), -80 * math.sin(math.radians(a))]]) for a in (0, 45, 90, 135)], turn=turn)


def heart_padlock(k=0):
    """A heart that is a padlock: 0 its shackle open, 1 shut, 2 rattled, 3 sprung with a flower growing out of the keyhole."""
    k %= 4
    body = arrange([(0, icons.heart(1)[0][1])], scale=.74, dy=-26)
    shut = [[-24, 34], *arc(0, 60, 24, 32, 180, 0, 6), [24, 34]]
    swung = [[24, 34], [24, 62], *arc(48, 62, 24, 32, 180, 0, 6), [72, 50]]
    hole = [(1, [*arc(0, -16, 10, 10, 250, -70, 6), [8, -48], [-8, -48], [-3, -25]])]
    if k == 3:
        grow = arrange([(1, _petal(90 + 72 * i, 5, 40, 15)) for i in range(5)], dy=36)
        return body + [(1, [[0, -34], [0, 28]]), *grow]
    return arrange(body + [(1, swung if k == 0 else shut)] + hole, turn=(0, 0, 14)[k])


def bubblegum(k=0):
    """A face blowing gum: 0 a small bubble, 1 a big one, 2 bigger than the face, 3 it has burst."""
    k %= 4
    face = [(0, arc(0, 22, 62, 70, 90, 450, 12))]
    shut = [(0, [[-34, 42], [-24, 34], [-14, 42]]), (0, [[34, 42], [24, 34], [14, 42]])]
    if k < 3:
        r = (16, 38, 60)[k]
        glint = [(1, arc(0, -2 - .62 * r, r * .66, r * .66, 150, 105, 2))] if k else []
        return face + shut + [(1, arc(0, -2 - .62 * r, r, r, 90, 450, (7, 10, 14)[k]))] + glint
    splat = [[(72 if i % 2 else 34) * math.cos(math.radians(90 + 22.5 * i)), -20 + (72 if i % 2 else 34) * math.sin(math.radians(90 + 22.5 * i))] for i in range(17)]
    return [(0, arc(0, 22, 62, 70, 215, -35, 9)), (0, arc(-24, 44, 8, 9, 0, 360, 5)), (0, arc(24, 44, 8, 9, 0, 360, 5)), (1, splat)]


def loose_petal(k=0):
    """One petal on its way down, rocking on the air."""
    k %= 4
    x, y, turn = ((-46, 70, 35), (12, 18, -30), (-20, -32, 28), (6, -78, 4))[k]
    path = [[52 * math.sin(.62 * i + 3.3), 98 - 13.5 * i] for i in range((0, 6, 10, 13)[k])]
    return [(0, arrange([(0, _petal(0, -30, 34, 20))], dx=x, dy=y, turn=turn)[0][1])] + ([(1, path)] if k else [])


def hammock(k=0):
    """Somebody asleep in a hammock between two palms; it swings."""
    s = (-9, 9)[k % 2]
    out = []
    for side in (-1, 1):
        out.append((1, [[side * 84, -98], [side * 88, -20], [side * 74, 56]]))
        out.append((2, [[side * 74 - 28, 38], [side * 74 - 14, 68], [side * 74, 56], [side * 74 + 14, 74], [side * 74 + 26, 40]]))
        out.append((2, [[side * 74 - 6, 92], [side * 74, 56]]))
    out += [(0, [[-84, 8], [-46 + s, -34], [s, -50], [46 + s, -34], [84, 8]]), (0, [[-38 + s, -28], [-20 + s, -14], [14 + s, -10], [30 + s, -22], [46 + s, -34]]),
            (0, arc(-44 + s, -12, 13, 13, 0, 360, 7))]
    return out


def flower_on_the_mind(k=0):
    """A head in profile with the flower turning inside it."""
    head = [[-30, -98], [-32, -62], [-66, -26], [-70, 26], [-40, 72], [8, 88], [50, 66], [62, 26], [80, -6], [62, -14], [62, -36],
            [54, -58], [18, -58], [18, -98]]
    return [(0, head)] + arrange([(1, _petal(90 + 72 * i, 5, 42, 16)) for i in range(5)], dx=-6, dy=20, turn=(0, 36)[k % 2])


def odd_stem(k=0):
    """Four stalks stand to attention; the fifth sways and is in flower."""
    s = (-1, 1)[k % 2]
    out = [(0, [[x, -80], [x, 34]]) for x in (-94, -64, 64, 94)]
    out += [(0, [[x, 34], [x - 9, 50], [x, 68], [x + 9, 50], [x, 34]]) for x in (-94, -64, 64, 94)]
    out += [(2, [[0, -80], [14 * s, -36], [-6 * s, 8], [10 * s, 40]])]
    return out + arrange([(1, _petal(90 + 72 * i, 5, 40, 16)) for i in range(5)], dx=10 * s, dy=52, turn=14 * s)


def two_links(k=0):
    """Two links of a chain: 0 apart, 1 joined."""
    gap = (62, 34)[k % 2]
    link = lambda x: [*arc(x - 18, 0, 34, 34, 90, 270, 6), *arc(x + 18, 0, 34, 34, 270, 450, 6), [x - 18, 34]]
    return arrange([(0, link(-gap)), (1, link(gap))], turn=18, scale=.88)


def buzzing_phone(k=0):
    """A phone buzzing: the arcs jump outwards and it tips the other way."""
    k %= 2
    out = [(0, [[-34, -72], [-34, 72], [34, 72], [34, -72], [-34, -72]]), (0, [[-24, -50], [-24, 56], [24, 56], [24, -50], [-24, -50]]),
           *arrange([(1, icons.heart(1)[0][1])], scale=.2, dy=2)]
    for r in (56, 78)[: 1 + k]:
        out += [(1, arc(0, 0, r, r, 28, -28, 3)), (1, arc(0, 0, r, r, 152, 208, 3))]
    return arrange(out, turn=(9, -9)[k])


def heat_sun(k=0):
    """The sun over a hot road: it climbs, the air under it ripples."""
    k %= 3
    y = (-34, -4, 13)[k]
    disc = arc(0, y, 46, 46, 0, 180, 8) if k == 0 else arc(0, y, 42, 42, 0, 360, 12)
    rays = [(0, [[58 * math.cos(math.radians(a)), y + 58 * math.sin(math.radians(a))], [(78 + 8 * (i % 2)) * math.cos(math.radians(a)), y + (78 + 8 * (i % 2)) * math.sin(math.radians(a))]])
            for i, a in enumerate(range(20, 161, 28))]
    ripple = [(1, [[x, yy + (7 if (i + j) % 2 else -7)] for i, x in enumerate(range(-w, w + 1, w // 3))]) for j, (yy, w) in enumerate(((-52, 96), (-76, 66)))]
    return [(0, disc), *rays, *ripple]


def party_flags(k=0):
    """Two strings of party flags across the room, blown one way and then the other."""
    out = []
    for y, sag in ((66, 34), (-14, 30)):
        curve = [[x, y - sag * (1 - (x / 100) ** 2)] for x in (-100, -66, -33, 0, 33, 66, 100)]
        out.append((1, curve))
        for x, top in curve[1::2] if y > 0 else curve[2:5:2]:
            out.append((0, [[x - 17, top], [x + (9 if k % 2 else -9), top - 46], [x + 17, top]]))
    return out


def lit_house(k=0):
    """Home: 0 the door shut and a window lit, 1 the door open and a path of light."""
    out = [(0, [[-62, -72], [-62, 12], [-88, 12], [0, 84], [88, 12], [62, 12], [62, -72], [-62, -72]]),
           (1, [[18, -14], [18, 10], [44, 10], [44, -14], [18, -14]]), (1, [[-36, -72], [-36, -12], [-6, -12], [-6, -72]])]
    return out + ([(1, [[-36, -72], [-62, -98]]), (1, [[-6, -72], [8, -98]])] if k % 2 else [])


MINE = {
    "hibiscus": icons.Icon(hibiscus, 6, {11: 70}, "a hibiscus: bud, splitting, half open, open, filling the wall, drooping; ripples in the heat"),
    "sun_dress": icons.Icon(sun_dress, 5, {11: 80}, "a girl in a petal skirt: hips left, hips right, a twirl, walking off, at ease; sways"),
    "folding_fan": icons.Icon(folding_fan, 3, {11: 90}, "a hand fan flung open, half shut, snapped shut; flutters"),
    "soda_bottle": icons.Icon(soda_bottle, 2, {11: 60}, "a bottle of orange pop with a straw, its bubbles climbing"),
    "orange_wheel": icons.Icon(orange_wheel, 3, {6: 150}, "a slice of orange that rolls; spin it"),
    "heart_padlock": icons.Icon(heart_padlock, 4, {11: 60}, "a heart-shaped padlock: open, shut, rattled, with a flower growing out of it"),
    "bubblegum": icons.Icon(bubblegum, 4, {11: 60}, "a face blowing a gum bubble: small, big, enormous, burst"),
    "loose_petal": icons.Icon(loose_petal, 4, {11: 90}, "one petal rocking its way down to the ground"),
    "hammock": icons.Icon(hammock, 2, {11: 60}, "somebody asleep in a hammock between two palms, swinging"),
    "flower_on_the_mind": icons.Icon(flower_on_the_mind, 2, {11: 60}, "a head in profile with a flower turning inside it"),
    "odd_stem": icons.Icon(odd_stem, 2, {11: 70}, "four straight stalks and one that sways in flower"),
    "two_links": icons.Icon(two_links, 2, {11: 60}, "two links of a chain, apart and then joined"),
    "buzzing_phone": icons.Icon(buzzing_phone, 2, {11: 120}, "a phone with a heart on its screen, buzzing"),
    "heat_sun": icons.Icon(heat_sun, 3, {11: 110}, "the sun climbing over rippling air"),
    "party_flags": icons.Icon(party_flags, 2, {11: 80}, "two strings of party flags in the wind"),
    "lit_house": icons.Icon(lit_house, 2, {11: 40}, "a house with a lit window, then its door open"),
}
icons.add(MINE, {"hibiscus": (2, {"calm", "festive"}), "sun_dress": (3, {"people", "music", "party"}), "folding_fan": (2, {"playful"}),
                 "soda_bottle": (2, {"playful", "party"}), "orange_wheel": (3, {"playful", "party"}), "heart_padlock": (2, {"love"}),
                 "bubblegum": (3, {"playful"}), "loose_petal": (1, {"calm"}), "hammock": (1, {"calm"}), "flower_on_the_mind": (2, {"love"}),
                 "odd_stem": (2, {"playful"}), "two_links": (2, {"love"}), "buzzing_phone": (3, {"love"}), "heat_sun": (2, {"calm", "festive"}),
                 "party_flags": (3, {"party", "festive"}), "lit_house": (1, {"place"})})
P = icons.icon


# --- the voice ----------------------------------------------------------------------------------------------------------

# (bar, beat) at which each line starts, in the page's order. A chorus is counted from its own first bar.
CHORUS = ((0, 0), (1, 0), (2, 1.5), (3, 2), (4, 3.75), (6, 3), (8, 0), (9, 2), (11, 3), (13, 2))
VERSE_1 = ((24, .5), (26, 1), (28, 1), (30, 1), (31, 3), (32, 2.5), (33, 2.5), (34, 3), (35, 2), (36, 2.5), (37, 1.5), (38, 2))
VERSE_2 = ((57, 0), (59, 0), (61, 0), (62, 3.5), (64, 3.5), (66, 3.5), (69, 0), (70, 2))


def onsets() -> list[tuple[str, float, float]]:
    lines = lambda name, at, first=0: [(f"{name} line {i + 1}", first + n, beat) for i, (n, beat) in enumerate(at)]
    return ([("opening 1", 1, 0), ("opening 2", 3, 3), ("opening 3", 7, 0)] + lines("chorus 1", CHORUS, 8) + lines("verse 1", VERSE_1)
            + lines("chorus 2", CHORUS, 40) + lines("verse 2", VERSE_2) + lines("chorus 3", CHORUS, 72))


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line of the page with the bar it is sung on. The page has no headers, so its lines are dealt out in order."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, group in sections for line in group]
    table = onsets()
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=lines[i] if i < len(lines) else None, yours=i < len(lines), role=role)
            for i, (role, n, beat) in enumerate(table)]
    return rows, [f"expected {len(table)} lines, found {len(lines)}"] if lines and len(lines) != len(table) else []


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """One row a line: where it is sung, and the line itself only on the owner's own screen (words=True)."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:18} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {(s.text or '') if words else len(s.text or '')}" for s in rows] + notes)


# Row of the page, place in the row, digest. An edited page, or none, gives no word and the picture is drawn larger.
WORDS = {25: (14, -1, "c685a2c9bab2"), 27: (15, -1, "832defad5e40"), 29: (16, -1, "2cf24dba5fb0"), 34: (20, -1, "0f0aa408c183"),
         35: (21, -1, "81db8ebbbbc6"), 59: (37, -3, "1c48f6310f1c"), 63: (39, -2, "b1b1bdb480c6"), 67: (41, -2, "686f746a95b6"),
         70: (43, -3, "5c78c8e7160e"), 77: (48, 6, "686f746a95b6")}


def token(rows: list[Slot], n: int) -> str | None:
    row, place, digest = WORDS[n]
    words = re.findall("[a-z0-9]+", (rows[row - 1].text or "").lower())
    if -len(words) <= place < len(words) and hashlib.sha256(words[place].encode()).hexdigest()[:12] == digest:
        return words[place].upper()
    return None


# --- light that sways ---------------------------------------------------------------------------------------------------

def tinted(colors) -> list[int]:
    table = {"white": m.WHITE, "red": m.RED, "green": m.GREEN, "yellow": m.GOLD}
    return [table[c] for c in colors]


def in_rim_time(specs: list[tuple], beats: float = 4) -> list:
    """Steps cut 3-3-2 like the rim, each edge on the tenth nearest its true time (Grid.fit makes them all equal)."""
    cuts, t = [0.0], 0
    for i in range(len(specs)):
        t += RIM[i % 6]
        cuts.append(t)
    edges = [round(10 * beats * BEAT * c / cuts[-1]) for c in cuts]
    scenes = [m.Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


LEANERS = ((m.LINE, m.LINE, m.RAILS), (m.X, m.X, m.X), (m.BARS, m.BARS, m.SIDES), (m.RAILS, m.HOURGLASS, m.LINE))


def sway(colors, k=0):
    """Hips: a sheet (two, a curtain, a floor) leans left, leans right and comes level, twice a bar, rippling."""
    a, b = tinted(colors)[:2]
    left, right, level = LEANERS[k % 4]
    lean = 4 if level == m.X else 8                                        # an X that leans further turns into a cross
    step = lambda pic, turn, color, i: m.spec(pic, color=color, rotate=turn, wave=(176, 188)[k % 2], vmove=(190, 0)[k % 2],
                                              hmove=(0, 200)[k % 2], size=(0, 18)[i % 2])
    return [step(pic, turn, color, i) for i, (pic, turn, color) in enumerate(
        ((left, 64 - lean, a), (right, lean, a), (level, 64, b), (right, lean + 2, a), (left, 62 - lean, a), (level, 64, b)))]


def unfold(colors, k=0):
    """The flower in beams: closed, then wider on every stroke of the rim."""
    a, b = tinted(colors)[:2]
    pics = ((m.BLOOM, m.FLOWER, m.PETALS), (m.PETALS, m.BLOOM, m.FLOWER))[k % 2]
    return [m.spec(pics[i // 2], "arcs", color=(a, b)[i % 2], size=(64, 46, 30, 16, 6, 0)[i], rotate=(156, 218)[k % 2], zoom=(0, 175)[k % 2])
            for i in range(6)]


def skirt(colors, k=0):
    """A skirt seen from above, flaring and turning one way and then the other."""
    a, b = tinted(colors)[:2]
    pics = (m.TREFOIL, m.WEDGES, m.BLADES)
    return [m.spec(pics[(i // 2 + k) % 3], color=(a, a, b)[i % 3], rotate=(178, 236)[i // 3], size=(48, 20, 0)[i % 3], hmove=186, wave=168)
            for i in range(6)]


def ripples(colors, k=0):
    """Eight syllables, eight rings spreading from where they fell."""
    a, b = tinted(colors)[:2]
    pics = (m.RING, m.WAVY_RING) if k % 2 == 0 else (m.WAVY_RING, m.DASH_RING)
    return [m.spec(pics[i // 4], "arcs", color=b if i % 4 == 3 else a, size=(150, 96, 44, 0)[i % 4], rotate=(170, 196)[k % 2], vmove=(0, 176)[k % 2],
                   hmove=(188, 0)[k % 2]) for i in range(8)]


def petal_steps(colors, k=0):
    """Eight syllables, a petal further round on each."""
    a, b = tinted(colors)[:2]
    return [m.spec((m.BLOOM, m.PETALS)[k % 2], "arcs", color=(a, b)[i % 2], rotate=(64 - 7 * i) % 65, size=(0, 34)[i % 2], zoom=190,
                   hmove=(0, 178)[i // 4]) for i in range(8)]


def silk(colors, k=0):
    """One long cloth of light, a wave running down it."""
    a, b = tinted(colors)[:2]
    return [m.spec(*((m.SINE, "arcs"), (m.LINE, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=(a, a, b)[i % 3], rotate=(60, 4, 64)[i % 3],
                   wave=(196, 212)[k % 2], vmove=194, size=0) for i in range(6)]


def crossed(colors, k=0):
    """No: an X struck on every syllable, thrown to the other side each time, then gone."""
    a, b = tinted(colors)[:2]
    return [m.spec(m.X, color=(a, b)[i % 2], rotate=(61, 3)[i % 2], size=(60, 40, 20, 0)[i], hmove=(0, 200)[k % 2]) for i in range(4)] + [m.OFF]


SWAYS = {f.__name__: f for f in (sway, unfold, skirt, silk)}                       # cut 3-3-2
RUNS = {f.__name__: f for f in (ripples, petal_steps, crossed)}                    # cut in even eighths


# --- drawing ------------------------------------------------------------------------------------------------------------

def letters(text: str, colors, budget: int, y: float = 0, height: float = 150, width: float = 290, font: str = "Futural") -> list:
    scheme = "+".join(colors)
    m.SCHEMES.setdefault(scheme, tuple(colors))
    return m.lettering(text, font, scheme, height, y=y, budget=budget, width=width)


def water(color: str, y: float = -285, wide: int = 300) -> list:
    """Two ripples on the floor."""
    return icons.render([(0, [[x, y + dy + (14 if (i + j) % 2 else -14)] for i, x in enumerate(range(-w, w + 1, w // 2))])
                         for j, (dy, w) in enumerate(((0, wide), (-32, wide * 2 // 3)))], (color,), 100)


def descending(colors, budget: int) -> list:
    """DOWN, each letter a step lower than the last."""
    word = TITLE.split()[1].upper()
    out = []
    for i, letter in enumerate(word):
        out += art.shift(letters(letter, (colors[i % len(colors)],), budget // 4, 0, 150), dx=-225 + 150 * i, dy=195 - 130 * i)
    return out


def talk(k: int, colors, size: float = 235) -> list:
    """A speech bubble with a heart in it."""
    return icons.render(icons.ICONS["bubble"].draw(0)[:1], colors[1:], size) + P("heart", 1, colors, size * .33, x=0, y=size * .18 + 8 * k)


def framed(points: list, color: str) -> list:
    """Two posts of light either side, so a small picture still fills the wall."""
    return points + m.segs([((-318, -300), (-286, 300)), ((318, -300), (286, 300))], color)


def petal_crown(colors, count: int = 5) -> list:
    """The A-Knot, white and upright, at the heart of the flower."""
    ring = [(i, _petal(90 + 360 * i / count, 46, 99, 34)) for i in range(count)]
    return icons.render(ring, colors, 325, each=True) + brand.knot("white", size=265, budget=40)


def haze_returns() -> tuple:
    rng = random.Random("calm-down")
    return tuple(n for n in DROPS if rng.random() < 1 / 3)


HAZE_RETURNS = haze_returns()


# --- the score ----------------------------------------------------------------------------------------------------------

AWAY = {8: 142, 11: 90}                       # lands face on and has swung edge on about two beats later, as the next one comes
GAP = 0.41                                    # the projector's 0.3 s, and 0.11 s to spare on every send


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
            self.missed.append(f"{where(bar(n, beat))} {label}: {len(points)} points, room for {self.free(n, beat)}")
            return None
        return self._add(show.frame(bar(n, beat), label, points, move), text=text, picture=True, **tags)

    def tell(self, n: int, beat: float, label: str, name: str, k: int, colors, move: dict, size: float = 262, **how):
        """A picture with the line's own word under it when the page has that word, the picture alone and larger when not."""
        said = token(self.rows, n)
        if said:
            points = P(name, k, colors, 172, y=118, **how)
            budget = self.free(n, beat) - len(points)
            if m.readable(said, "Futural", budget):
                points += letters(said, colors[:1], budget, -205, 128)
                return self.pic(n, beat, label, points, {11: 100}, said, word=True)
        return self.pic(n, beat, label, P(name, k, colors, size, **how), move)

    def list(self, n: float, beat: float, label: str, scenes: list, **tags):
        """A Program list, if it can be sent in time after the cue before."""
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        commands = cue.commands[:1] if last is not None and show.is_program(last) else cue.commands
        if last is not None and bar(n, beat) - show.cue_seconds(commands) - last.at < GAP - 1e-6:
            self.missed.append(f"{where(bar(n, beat))} {label}: no time for the list")
            return None
        return self._add(cue, scenes=scenes, **tags)

    def move(self, n: float, beat: float, name: str, colors, k: int = 0, beats: float = 4, rainbow: bool = False):
        """One of this song's own patterns: `sway` and its sisters in the rim's 3-3-2, the runs in even eighths."""
        specs = (SWAYS.get(name) or RUNS[name])(("white", "yellow") if rainbow else colors, k)
        if rainbow:
            specs = m.also(m.tint(specs, m.OWN), flow=(205, 240)[k % 2])
        if name in SWAYS:
            scenes = in_rim_time(specs[:3] if beats <= 2 and name != "unfold" else specs, beats)
        else:
            scenes = G.fit(specs[:round(2 * beats)], beats)
        return self.list(n, beat, f"{name.replace('_', ' ')} {k}{', every colour' if rainbow else ''}", scenes, look=f"own:{name}")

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


def heat_haze(s: Score) -> None:
    """Bars 0-7: no picture, only light in the air. One sheet, two, strings on the guitar, a fan, and it closes to nothing."""
    s.move(0, 1.5, "sway", ("yellow", "white"), 0)
    s.line(1, 1, "haze:light_sheet_sweep", ("yellow", "white"))
    s.move(2, 0, "silk", ("yellow", "red"), 0)
    s.line(3, 0, "haze:laser_harp", ("yellow", "red"))
    s.line(4, 0, "haze:rolling_swell", ("yellow", "red"))
    s.move(5, 0, "sway", ("yellow", "red"), 1)
    s.line(5, 2.5, "haze:fan_swing", ("yellow", "red"))
    s.move(6, 1, "silk", ("red", "yellow"), 1, 3)
    s.line(7, 0, "haze:breathing_cone", ("yellow", "white"), move={8: 150, 11: 60})
    s.dark(bar(7, 1.25), "a breath before the first word")


def chorus(s: Score, turn: int) -> None:
    """The first eight bars, three times: the same six lines, and every picture a step further on."""
    c, colors = CHORUSES[turn], (SUN, CORAL, GOLD)[turn]
    lead = colors[:2]
    calm, down = TITLE.upper().split()
    if turn == 0:
        s.pic(c, 0, "CALM over the bud, handwritten", P("hibiscus", 0, SUN, 150, y=-165) + letters(calm, ("white",), 80, 150, 190, font="Script"),
              {11: 60}, calm)
        s.pic(c, 2, "DOWN, sinking to the floor", letters(down, ("yellow",), 60, -130, 200) + water("green"), {11: 90}, down)
    elif turn == 1:
        s.pic(c, 0, "CALM between two ripples", letters(calm, ("yellow", "red"), 42, 60, 170) + water("red", -150) + water("yellow", 270), {11: 80}, calm)
        s.pic(c, 2, "DOWN, a letter to a stair", descending(("red", "yellow"), 60), {11: 70}, down)
    else:
        s.pic(c, 0, "CALM under a sun", P("heat_sun", 2, ("yellow", "red"), 165, y=150) + letters(calm, ("white",), 80, -190, 170, font="Script"),
              {11: 90}, calm)
        s.pic(c, 2, "DOWN, bigger, on the water", letters(down, ("yellow", "red"), 64, 40, 230) + water("white"), {11: 110}, down)
    s.pic(c + 1, 0, "she sways", P("sun_dress", (0, 1, 2)[turn], HER, 265, y=20) + water(("green", "red", "red")[turn]), {11: 170})
    s.pic(c + 1, 2, "her hips go the other way", P("sun_dress", (1, 0, 0)[turn], HER, 265, y=20) + water(("green", "red", "red")[turn], -300),
          {11: 190} if turn < 2 else {8: 168, 11: 90})
    s.pic(c + 1, 3.5, "a heart with its shackle open", P("heart_padlock", 0, ("red", "yellow"), 250), {11: 140})
    s.pic(c + 2, 1.5, "the shackle shuts", P("heart_padlock", 1, ("red", ("white", "yellow", "yellow")[turn]), 285), AWAY)
    if turn < 2:
        s.pic(c + 2, 3.5, "the lock is rattled", P("heart_padlock", 2, ("red", ("white", "yellow")[turn]), 285, mirror=turn == 1), {11: 190})
    else:
        s.pic(c + 2, 3.5, "it springs, and the flower grows out of it", P("heart_padlock", 3, ("red", "yellow"), 300), {8: 156, 11: 60})
    s.move(c + 3, 1.5, ("sway", "unfold", "skirt")[turn], lead, turn, 2)
    s.pic(c + 3, 3.5, "a cold bottle of orange pop", framed(P("soda_bottle", turn % 2, ("yellow", "white", "red"), 290), "yellow"), AWAY)
    s.pic(c + 4, 2, "a slice of orange, rolling", P("orange_wheel", turn, ("red", "yellow"), (240, 270, 310)[turn]), {6: (150, 214, 176)[turn]})
    if turn == 2:
        s.tell(77, 1, "a heart, said out loud", "heart", 1, ("red", "yellow"), {11: 70})
    else:
        s.pic(c + 5, 1, "a heart in a speech bubble", talk(turn, ("red", "white")), AWAY)
    s.pic(c + 5, 3, "a hand fan flung open, showing off", P("folding_fan", 0, lead, 320), {11: 200})
    s.pic(c + 6, 1.5, "the fan snaps shut" if turn < 2 else "the fan half shut, she has stopped posing",
          framed(P("folding_fan", 2 if turn < 2 else 1, lead, 270, turn=(-28, 28, 0)[turn]), lead[1]), {11: 60} if turn < 2 else {8: 160})
    s.pic(c + 6, 3, "a palm up, waving no", P("hand", 1 + turn % 2, ("white", lead[1 if turn else 0]), 315), {11: 200})
    s.move(c + 7, 1, "crossed", ("red", "white") if turn < 2 else ("red", "yellow"), turn % 2, 2)


def half_open(s: Score) -> None:
    """Bars 16-23: the bass. She calls on the half bar, the light answers in eighths."""
    c = ("yellow", "red")
    s.returns(16, "unfold", c, 0, 2)
    s.pic(16, 2, "the flower is half open, rays round it", P("hibiscus", 2, SUN, 270) + m.rays_round(8, "yellow", 285, 335), {8: 138, 11: 130})
    s.move(17, 0, "sway", c, 1, 2)
    s.pic(17, 2, "she sways, beckoning", P("sun_dress", 0, HER, 290), AWAY)
    s.move(18, 0, "ripples", c, 0, 2)
    s.move(18, 2, "petal_steps", c, 0, 2)
    s.line(19, 0, "geo:spirograph_5_2" if 16 not in HAZE_RETURNS else "haze:liquid_sky", c, move={11: 150, 8: 146})
    s.pic(19, 3, "eyes wide", P("eyes", 0, ("white", "yellow"), 310), {7: 150, 11: 90})
    s.move(20, 1, "ripples", ("white", "yellow"), 1, 2)
    s.line(20, 3, "logo:knot_halo", ("white", "yellow"), move={8: 146, 11: 60})
    s.pic(21, 2, "she sways the other way", P("sun_dress", 1, HER, 290) + water("red"), AWAY)
    s.line(22, 0, BUILTINS[22], None, 8)


def party(s: Score) -> None:
    """Bars 24-31: four lines, two bars each. The word that rhymes falls on beat 1.5 and gets the picture that matters."""
    red = ("red", "white")
    s.move(24, 0, "skirt", ("red", "yellow"), 0, 1.5)
    s.pic(24, 1.5, "somebody catches his eye", P("eye", 1, ("white", "yellow"), 300), {7: 146, 11: 90})
    s.pic(24, 3, "party flags", P("party_flags", 0, ("yellow", "red"), 325), {11: 170})
    s.tell(25, 1.5, "there she is, in her dress", "sun_dress", 4, HER, {8: 150, 11: 60}, 300)
    s.move(25, 3.5, "skirt", ("yellow", "white"), 1, 2)
    s.pic(26, 1.5, "the other girls, all elbows", P("dancefloor", 0, red, 300), {11: 170})
    s.pic(26, 3, "an alarm", P("shock", 1, ("red", "yellow"), 300), {6: 212})
    s.tell(27, 1.5, "she only sways", "sun_dress", 0, HER, {11: 160}, 300)
    s.move(27, 3.5, "silk", ("yellow", "white"), 1, 2)
    s.pic(28, 1.5, "the compass hunts", P("compass", 1, red, 290), {6: 160})
    s.pic(28, 3, "he picks a bud", P("hibiscus", 1, CORAL, 290), {8: 137, 11: 110})
    s.tell(29, 1.5, "a hand goes up", "hand", 1, ("white", "yellow"), {11: 190})
    s.move(29, 3.5, "sway", ("red", "white"), 2, 1.5)
    s.pic(30, 1, "a door, wide open", P("door", 2, ("red", "yellow"), 300), AWAY)
    s.pic(30, 3, "two speech bubbles", P("bubble", 1, ("white", "yellow"), 290), {11: 160})
    s.pic(31, 1.5, "she walks off", P("sun_dress", 3, HER, 240, x=60) + P("person", 1, ("red",), 170, x=-235, y=-50), {11: 150})


def short_lines(s: Score) -> None:
    """Bars 32-39: a line a bar, then the gum: small, big, bigger than the face, burst."""
    s.pic(32, 0, "eyes over a fan", P("eyes", 0, ("white", "red"), 215, y=195) + P("folding_fan", 0, ("red", "yellow"), 300, y=-105), {11: 170})
    s.move(32, 2, "sway", ("red", "yellow"), 3, 2)
    s.pic(33, 0, "four stiff stalks and one that sways", P("odd_stem", 0, ("white", "yellow", "green"), 320), {11: 150})
    s.move(33, 2, "unfold", ("yellow", "white"), 1, 2)
    s.tell(34, 0, "the sun climbs, the air ripples", "heat_sun", 1, ("red", "yellow"), {11: 200}, 320)
    s.move(34, 2, "silk", ("red", "yellow"), 0, 2)
    s.tell(35, .5, "one tiny bud", "hibiscus", 0, SUN, {11: 130}, 130)
    s.line(35, 2.5, "beam:orbit", ("yellow", "white"), 1.5)
    s.pic(36, 0, "she can do more than that: a twirl", P("sun_dress", 2, HER, 310), {8: 205})
    s.line(36, 2, "beam:bloom", ("yellow", "red"), 2, 1)
    s.pic(37, 0, "the flower hangs its head", P("hibiscus", 5, CORAL, 300), {11: 130})
    s.pic(37, 1.75, "a crowd closes in", P("people", 1, ("red", "white"), 310), {11: 180})
    s.pic(38, .5, "gum: a small bubble", P("bubblegum", 0, ("white", "red"), 290), {11: 110})
    s.pic(38, 3, "a big one", P("bubblegum", 1, ("white", "red"), 300), {11: 140})
    s.pic(39, .5, "bigger than the face", P("bubblegum", 2, ("white", "red"), 325), {11: 190})
    s.pic(39, 2, "it bursts", P("bubblegum", 3, ("white", "red"), 335), {11: 200})


def made_of_light(s: Score) -> None:
    """Bars 48-56: nine bars of haze and no picture. The voice is running syllables; each gets a sheet, a ring or a petal."""
    c, w = ("red", "yellow"), ("yellow", "white")
    s.returns(48, "unfold", c, 1)
    s.line(49, 0, "haze:scissor_planes", c)
    s.line(49, 2, "haze:beam_sweep", w)
    s.move(50, 0, "ripples", c, 0, 2)
    s.move(50, 2, "sway", c, 2, 2)
    s.move(51, 0, "sway", w, 1)
    s.line(51, 2.5, "haze:three_planes", c)
    s.move(52, .5, "petal_steps", c, 1, 2)
    s.line(52, 2.5, "haze:harp_sweep", w)
    s.move(53, .5, "silk", c, 1, 2.5)
    s.line(53, 3, "haze:searchlights", c)
    s.move(54, 1, "ripples", w, 1, 2)
    s.line(54, 3, "haze:sunburst_breathe", c, move={8: 156, 6: 150})
    s.move(55, 1, "sway", c, 3, 3)
    s.line(56, 0, "haze:gateway", c, move={8: 150, 11: 90})
    s.move(56, 2, "sway", ("yellow", "white"), 0, 2)


def verse_2(s: Score) -> None:
    """Bars 57-71: home, asleep, awake with her on his mind; he calls, he tells her, and the flower loses a petal."""
    red = ("red", "white")
    s.pic(57, .75, "a lit house", P("lit_house", 1, ("white", "yellow"), 300), {8: 136, 11: 80})
    s.returns(58, "unfold", ("green", "yellow"), 0, 2)
    s.pic(58, 2, "asleep in a hammock", P("hammock", 0, ("yellow", "white", "green"), 325), {11: 150})
    s.pic(59, 1, "the sun comes up", P("heat_sun", 0, ("yellow", "red"), 325), {11: 180})
    s.tell(59, 3, "a flower inside his head", "flower_on_the_mind", 0, ("white", "yellow"), {8: 148, 11: 60}, 310)
    s.move(60, 1, "petal_steps", ("yellow", "green"), 1, 1.75)
    s.line(60, 2.75, "seq:flower_clock" if 58 in HAZE_RETURNS else "beam:twin", ("yellow", "white"), 2)
    s.pic(61, 0, "one stroke", P("tally", 0, ("yellow",), 230, x=94) + water("green"), {11: 130})
    s.pic(61, 1.5, "and a second", P("tally", 1, ("yellow",), 230, x=94) + water("green"), {11: 130})
    s.pic(61, 3, "the eye, seen double", icons.double_vision(P("eye", 0, ("white",), 270), 30, ("white", "yellow"), 12), {11: 200})
    s.move(62, 1, "silk", ("yellow", "green"), 0, 2)
    s.line(62, 3, "logo:knot_viewfinder", ("white", "yellow"))
    s.pic(63, 1, "a phone buzzing", P("buzzing_phone", 1, red, 300), {11: 210})
    s.tell(63, 3, "two links joined", "two_links", 1, ("yellow", "white"), {11: 160}, 320)
    s.move(64, 1, "skirt", ("yellow", "green"), 2, 2)
    s.line(64, 3, "logo:knot_gradient", ("yellow", "white"))
    s.pic(65, 1, "a heart in a speech bubble, larger", talk(1, ("red", "white"), 290), AWAY)
    s.pic(65, 3, "a heart", P("heart", 0, ("red",), 280), AWAY)
    s.pic(66, .75, "it races", P("heart", 1, ("red",), 190, y=110) + P("ecg", 1, ("white",), 320, y=-210), {11: 190})
    s.line(66, 2.75, "beam:iris", ("red", "white"), 2, 1)
    s.pic(67, 1, "she walks off", P("sun_dress", 3, HER, 290, x=30), {11: 160})
    s.tell(67, 3, "a heart cracks", "heart", 2, ("red", "white"), {11: 170}, 290)
    s.move(68, 1, "sway", ("red", "white"), 2, 2)
    s.line(68, 3, "logo:wall_corners", ("white", "red"), move={8: 150, 11: 50})
    s.pic(69, 1, "three girls dancing", P("dancefloor", 1, ("red", "yellow"), 310), {11: 200})
    s.pic(69, 3, "a heart in two halves", P("heart", 3, ("red",), 290), {6: 134, 11: 120})
    s.pic(70, 1, "the flower hangs its head", P("hibiscus", 5, CORAL, 320), {11: 130})
    s.tell(70, 3.5, "a petal comes loose", "loose_petal", 1, ("red", "yellow"), {11: 180}, 320)
    s.pic(71, 1.25, "it reaches the ground", P("loose_petal", 3, ("red", "yellow"), 325), {11: 130})


def full_bloom(s: Score) -> None:
    """Bars 80-87: the whole flower and the only rainbow."""
    s.returns(80, "unfold", SIX, 1, 2, rainbow=True)
    s.pic(80, 2, "the flower fills the wall, a colour a petal", P("hibiscus", 4, SIX, 318, each=True), {6: 172})
    s.move(81, 0, "petal_steps", SIX, 0, 2, rainbow=True)
    s.pic(81, 2, "she sways in a ring of coloured light", P("sun_dress", 0, HER, 235) + m.radial(12, SIX, 338, 285), {11: 200})
    s.move(82, 0, "ripples", SIX, 0, 2, rainbow=True)
    s.line(82, 2, "beam:star_chase" if 80 not in HAZE_RETURNS else "haze:helix_storm", ("own", "own"), 2)
    s.move(83, 0, "skirt", SIX, 1, 2.75, rainbow=True)
    s.pic(83, 2.75, "everybody up", P("dancefloor", 2, SIX, 320, each=True), {11: 180})
    s.move(84, 1, "ripples", SIX, 1, 2, rainbow=True)
    s.line(84, 3, "logo:knot_rainbow", None, move={8: 172})
    s.move(85, 1, "sway", SIX, 1, 2, rainbow=True)
    s.pic(85, 3, "a twirl in every colour", P("sun_dress", 2, HER, 235) + m.radial(12, SIX[::-1], 338, 285, 15), {8: 196})
    s.move(86, 1, "petal_steps", SIX, 1, 2, rainbow=True)
    s.line(86, 3, "beam:burst", ("red", "yellow", "green", "cyan", "blue", "violet"), 4)
    s.pic(87, 1, "the A-Knot at the heart of the flower", petal_crown(SIX), {11: 110}, look="own:petal_crown")


def afterglow(s: Score) -> None:
    """Bars 88-95: the artist over the quiet; the drums again; the two of them; the title; the flower shuts for the night."""
    s.pic(88, 0, "REMA", letters(ARTIST.upper(), ("yellow", "white"), 60, 40, 230) + water("red"), {11: 110}, ARTIST.upper())
    s.pic(88, 3, "REMA, the ripples spreading", letters(ARTIST.upper(), ("white", "yellow"), 60, 0, 230) + water("red", -190) + water("red", 270)
          + water("yellow"), {11: 150}, ARTIST.upper())
    s.returns(90, "sway", ("yellow", "red"), 1)
    s.line(91, 0, BUILTINS[91], None, 8)
    s.move(93, 0, "skirt", ("yellow", "red"), 1, 2)
    s.pic(93, 2, "the two of them, and the flower between", P("couple", 1, ("red", "yellow"), 290, y=20) + P("hibiscus", 0, ("yellow", "white", "green"), 95, y=-165), {8: 158})
    calm, down = TITLE.upper().split()
    title = letters(calm, ("yellow",), 44, 205, 150) + letters(down, ("yellow",), 60, 0, 150)
    s.pic(94, 1, "CALM DOWN, the flower half shut", title + P("hibiscus", 1, CORAL, 100, y=-225), {11: 110}, TITLE.upper())
    s.pic(95, 1, "CALM DOWN, a bud again", title + P("hibiscus", 0, CORAL, 100, y=-225), {11: 80}, TITLE.upper())
    s.dark(bar(96), "end")


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    heat_haze(s)
    chorus(s, 0)
    half_open(s)
    party(s)
    short_lines(s)
    chorus(s, 1)
    made_of_light(s)
    verse_2(s)
    chorus(s, 2)
    full_bloom(s)
    afterglow(s)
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
