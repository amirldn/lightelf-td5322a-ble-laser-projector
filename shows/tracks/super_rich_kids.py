"""Super Rich Kids - Frank Ocean, Earl Sweatshirt. A mansion with every light on and nobody home, and a piano that will not stop.

The file: 304.760 s decoded (the row says 304.760). Album version, with half a minute of ending: the last chord, silence, then noises.

Grid, measured on this file. 60.500 BPM; bar n starts at 0.156 + 3.9669 n seconds; a beat is 0.992 s.
  - The song is one piano chord stamped on every beat. Fitting a line to 275 of those attacks (250-1000 Hz) gives 60.49999 BPM, and to
    267 of the brighter ones (1.5-5 kHz) 60.50004, with a median error of 2.5 ms. The error at beats 0-19 and 280-299 is the same to a
    millisecond: no drift. (Twice the tempo, 121, is what a beat tracker would like; the chord, the voice and the sections all count 60.5.)
  - Bar lines: the first chord is at 4.12 s, and the refrain's lines start a tenth of a beat after a bar line, one a bar.
    The kick is heavy on beats 1 and 3 (-7 dB against -17 on 2 and 4, below 110 Hz) and the snap (above 5 kHz) is on 2 and 4.
  - The kick and the snap come in on bar 2 (the kick band jumps 14 dB). The chord on beat 4 is left out in bars 21 and 57, and only there:
    the bars after those are where the song turns. Bars 8, 16, 17, 21, 28, 36, 37, 44, 52, 53 and 57 have a kick on beat 4.5.
  - Bars 58-61: the piano stops. A held bass (below 60 Hz it is 8 dB up on anything before) and the voice, nothing else. On bar 62 the piano
    comes back over it: 62-65 are the four loudest bars of the file (-8.6 to -9.4 dB against about -12).

    bars      time      what plays                                    what is on the wall
    0         0:00.2    next to nothing                               dark
    1         0:04.1    the piano alone, four chords                  four stamps: one beam, a cross, a fan, a star
    2-9       0:08.1    refrain, a line a bar                         the house, gold and white: a room for each line, ONE glass
    10-21     0:39.8    verse 1, the lines half a bar long            morning by the pool, aqua: a shopping list, a thing a beat
    22-29     1:27.4    refrain                                       the same rooms a step on, gold and aqua: THREE glasses; a big cat
    30-37     1:59.2    bridge: one phrase, over and over             beams only, in the haze: searchlights go through the house, and
                                                                      cross, red, each time they think they have found it
    38-45     2:30.9    verse 2, rapped, 13 lines in 8 bars           the brats at play, green and white: things get broken
    46-57     3:02.6    verse 3, sung                                 night, violet and gold: the party; SIX glasses, then TEN, poured
    58-61     3:50.2    refrain over the held bass, no piano          under water, blue: a ring on the pool, a whale in the deep end
    62-65     4:06.1    PEAK. refrain, everything                     the rainbow, the only one: the tower runs over, the title in lights
    66-73     4:22.0    outro: the bridge's phrase again              the party is over: a small red heart, glasses taken away, the credits
    74-76     4:53.7    the last chord; silence; noises               the LAST GLASS; a television left on, switched off, dark

What makes it this song:
  * The piano is the clock. Pictures change on its chords, four to a bar, and wherever a line ends half-way through its bar (4, 5, 10, 11,
    12, 24, 25, 47, 52) the other two chords are played on the wall: a keyboard with the chord's keys down and a beam standing on each, an
    empty room, or the family crest. The stamped lists (`stamps`) hit white and large on the beat and shrink away before the next.
  * The motif is the champagne tower (STAGES): one glass, three, six, ten, running over in every colour, then six, three and one, empty.
  * The one who lives here is a small figure in a crown: on a sofa, at the far end of a very long table, on a ring in the pool.
  * One drop in three or so gets a haze sweep (HAZE_DROPS, drawn by lot): here it is bar 22, and the sweep goes through bar 23.
  * Between rooms the light goes off for the last chord of the bar (DARKS) and the next opens on the bar line with a list, which shows whole.
  * The title is sung twice at the end of every refrain; it is on the wall all six times and never the same way twice (between the columns,
    only its middle word, at the edge of the pool, in lights), and once more, small and blue, as the last credit.
Colours: gold and white, aqua, gold and aqua, white with one red, green, violet and gold, blue, rainbow, blue with one red. Three at most in
a frame or list outside bars 62-65.
Lines that go anywhere dark or high up get the furniture instead: a chord on the piano, curtains, a lamp. Nobody falls; nobody is on a roof.

Where the voice is (SUNG): the loop's quarter-quantile spectrum taken away, 300-3800 Hz. Verses 1 and 3 and the refrains stand clear of the
piano and are good to about 0.1 s; the rap is dense, and its thirteen lines are good to about half a beat. The .lrc from the web runs 0.25 to 0.5 s
early on most lines, has the first line 1.2 to 1.4 s late, and a few lines (rap, refrains 2 and 3) up to 1 or 2 s off. The audio wins.

Credits: FRANK OCEAN (bar 70), EARL SWEATSHIRT (72), the title (73). Words: a few, only from the user's own page, each checked against a digest
(VOCALS), under its picture. Without the page every line has its picture and nothing is missing.
Estimates, not measurements: where a word falls inside a line (a quarter to half a beat).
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

_arc, _all = icons.arc, icons.arrange


# --- pictures of this song's own (strokes in a box of -100..100, y up; role 0 the main colour, 1 the accent) ------------------

def _box(x0: float, y0: float, x1: float, y1: float) -> list:
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]


def grand_piano(k: int = 0) -> list:
    """A grand piano from the side, its lid up; on the second step a note comes out of it."""
    out = [(0, [[-84, -8], [-84, 16], [-62, 22], [92, 22], [92, -8], [-84, -8]]), (0, [[-58, 22], [40, 92], [92, 22]]), (1, [[10, 22], [26, 66]]),
           (0, [[-66, -8], [-62, -80]]), (0, [[78, -8], [74, -80]]), (0, [[8, -8], [8, -56], [-8, -66]]), (1, [[-96, 8], [-84, 8]])]
    return out + ([(1, [[-78, 52], [-78, 88], [-58, 80]]), (1, _arc(-84, 52, 7, 6, 0, 360, 5))] if k % 2 else [])


def chandelier(k: int = 0) -> list:
    """A chandelier on its chain, five candles; it swings, and the flames swap."""
    out = [(0, [[0, 98], [0, 44]]), (0, [[-78, 0], [-52, -26], [0, -36], [52, -26], [78, 0]]), (0, [[0, 44], [-52, -26]]), (0, [[0, 44], [52, -26]]),
           (0, [[0, 44], [0, -58], [-8, -68], [0, -82], [8, -68], [0, -58]])]
    for i, (x, y) in enumerate(((-78, 0), (-40, -6), (40, -6), (78, 0))):
        h = 26 if (i + k) % 2 else 16
        out.append((1, [[x, y], [x, y + 10], [x - 6, y + 16], [x, y + 16 + h], [x + 6, y + 16], [x, y + 10]]))
    return _all(out, turn=(-6, 7)[k % 2], dy=-4)


def _crowned(x: float, y: float, s: float) -> list:
    """A head with a crown on it."""
    return [(1, _arc(x, y, 9 * s, 10 * s, 90, 450, 7)),
            (1, [[x - 10 * s, y + 10 * s], [x - 13 * s, y + 26 * s], [x - 5 * s, y + 18 * s], [x, y + 30 * s], [x + 5 * s, y + 18 * s], [x + 13 * s, y + 26 * s], [x + 10 * s, y + 10 * s]])]


def long_table(k: int = 0) -> list:
    """A dining table that runs away into the distance; somebody small in a crown at the far end. The camera backs off."""
    s = (1.0, 0.68)[k % 2]
    out = [(0, [[-96, -66], [-20 * s, 22], [20 * s, 22], [96, -66], [-96, -66]]), (0, [[-96, -66], [-96, -84], [96, -84], [96, -66]])]
    for f in (0.2, 0.46, 0.66):
        w, y = 96 - (96 - 20 * s) * f, -66 + 88 * f
        for side in (-1, 1):
            out.append((0, [[side * (w + 5), y], [side * (w + 9), y + 46 * (1 - f * 0.8)]]))
    return out + _crowned(0, 38, 0.9 * s) + [(1, [[-9 * s, 22], [0, 30], [9 * s, 22]]), (1, [[0, -40], [0, -14]])]


def great_hall(k: int = 0) -> list:
    """Looking down an empty hall, a door either side and one at the end; the camera moves up on each step."""
    z = (16, 26, 42)[k % 3]
    d = lambda f: 98 - (98 - z) * f
    out = [(0, _box(-z, -z * 0.8, z, z * 0.8)), *[(0, [[sx * z, sy * z * 0.8], [sx * 98, sy * 90]]) for sx in (-1, 1) for sy in (-1, 1)],
           (1, [[-z * 0.3, -z * 0.8], [-z * 0.3, z * 0.25], [z * 0.3, z * 0.25], [z * 0.3, -z * 0.8]])]
    a, b = ((0.25, 0.5), (0.12, 0.42), (0.35, 0.7))[k % 3]
    for sx in (-1, 1):
        out.append((1, [[sx * d(a), -90 + (90 - z * .8) * a], [sx * d(a), 40 - 34 * a], [sx * d(b), 40 - 34 * b], [sx * d(b), -90 + (90 - z * .8) * b]]))
    return out


def great_house(k: int = 0) -> list:
    """A mansion: columns, a pediment, wings; other windows are lit on each step."""
    out = [(0, [[-96, -70], [-96, 24], [-34, 24], [0, 62], [34, 24], [96, 24], [96, -70], [-96, -70]]), (0, [[-34, 24], [34, 24]]),
           *[(0, [[x, 24], [x, -70]]) for x in (-30, -13, 13, 30)]]
    lit = (((-82, 4), (-56, -44), (60, 4), (82, -44)), ((-56, 4), (-82, -44), (82, 4), (60, -44)), ())[k % 3]
    return out + [(1, _box(x - 7, y - 9, x + 7, y + 9)) for x, y in lit]


def pool_ring(k: int = 0) -> list:
    """The one in the crown lying across a ring on the water, legs up; ripples go out."""
    out = [(0, _arc(0, -22, 62, 22, 90, 450, 14)), *_crowned(-52, 12, 1.1), (1, [[-44, 4], [-14, -14], [18, -8], [40, 22], [62, 2]]), (1, [[-24, -10], [-6, 12]])]
    a, b = ((78, 96), (90, 70))[k % 2]
    return out + [(0, _arc(0, -40, a, 34, 205, 335, 6)), (0, _arc(0, -58, b, 30, 215, 325, 5))]


def sofa_kid(k: int = 0) -> list:
    """The one in the crown slumped on a sofa far too big; on the second step the head tips back."""
    x, y = ((-22, 18), (-34, 20))[k % 2]
    return [(0, [[-96, -58], [-96, 6], [-78, 6], [-78, -22], [78, -22], [78, 6], [96, 6], [96, -58], [-96, -58]]), (0, [[-70, 6], [-70, 48], [70, 48], [70, 6]]),
            *_all(_crowned(0, 0, 1.1), turn=(8, 40)[k % 2], dx=x, dy=y), (1, [[x + 4, 6], [10, -16], [46, -14], [58, -52]]), (1, [[-6, -4], [(26, 8)[k % 2], 14]])]


def clicker(k: int = 0) -> list:
    """A remote control, pointed; on the second step it sends."""
    out = _all([(0, _box(-24, -74, 24, 60)), (1, _arc(0, 38, 10, 10, 90, 450, 6)), *[(1, [[-12, y], [12, y]]) for y in (12, -8, -28, -48)]], turn=-38, dx=-26, dy=-14)
    return out + ([(1, _arc(26, 48, r, r, 2, 84, 4)) for r in (24, 44, 64)] if k % 2 else [(1, _arc(26, 48, 18, 18, 2, 84, 4))])


def shower_rose(k: int = 0) -> list:
    """A shower head and its water; the drops move down on the second step."""
    out = [(0, [[-92, 92], [-20, 92], [0, 82], [0, 58]]), (0, [[-46, 36], [-34, 54], [0, 58], [34, 54], [46, 36], [-46, 36]])]
    for i, x in enumerate((-38, -19, 0, 19, 38)):
        for j in range(2):
            y = 22 - 62 * j - 30 * ((i + k) % 2)
            out.append((1, [[x * (1 + 0.25 * j), y], [x * (1.12 + 0.25 * j), y - 28]]))
    return out


def service_bell(k: int = 0) -> list:
    """A bell on a desk; it is struck on the second step."""
    out = [(0, [[-84, -56], [84, -56], [84, -38], [-84, -38], [-84, -56]]), (0, [[-70, -38], *_arc(0, -30, 70, 70, 180, 0, 10), [70, -38]]), (1, [[0, 40], [0, (58, 50)[k % 2]]]),
           (1, [[-14, (58, 50)[k % 2]], [14, (58, 50)[k % 2]]])]
    return out + ([(1, [[r * math.cos(a), -20 + r * math.sin(a)] for r in (86, 112)]) for a in map(math.radians, (35, 65, 115, 145))] if k % 2 else [])


def silver_cloche(k: int = 0) -> list:
    """A silver dome on a tray; it is lifted on the second step and there is nothing under it."""
    dome = [(0, _arc(0, -30, 70, 72, 180, 0, 10)), (0, [[-70, -30], [70, -30]]), (0, _arc(0, 50, 9, 8, 270, 630, 6)), (1, _arc(0, -30, 52, 54, 150, 110, 3))]
    tray = [(0, [[-96, -46], [-80, -58], [80, -58], [96, -46], [-96, -46]])]
    return tray + (_all(dome, turn=-16, dx=16, dy=44, scale=0.86) + [(1, [[-24, -40], [-30, -18]]), (1, [[0, -40], [0, -14]]), (1, [[24, -40], [30, -18]])] if k % 2 else dome)


def cereal_bowl(k: int = 0) -> list:
    """A breakfast bowl with rings of cereal in it; on the second step the milk jumps."""
    out = [(0, [[-86, 4], [86, 4], [66, -46], [30, -66], [-30, -66], [-66, -46], [-86, 4]]), (0, [[46, 4], [84, 74]])]
    up = (0, 26)[k % 2]
    out += [(1, _arc(x, y + up * f, 11, 9, 90, 450, 6)) for x, y, f in ((-52, 18, 1.0), (-22, 22, 2.0), (12, 18, 1.4))]
    return out + ([(1, [[-70, 10], [-60, 36], [-44, 12]]), (1, [[-8, 12], [4, 34], [22, 10]])] if k % 2 else [])


def lucky_horseshoe(k: int = 0) -> list:
    """A horseshoe the right way up; it tips on the second step."""
    out = [(0, [*_arc(0, -10, 74, 80, 125, 415, 14), [26, 48], *_arc(0, -10, 44, 50, 50, -230, 12), [-42, 56]]), *[(1, [[62 * math.cos(a), -10 + 66 * math.sin(a)], [54 * math.cos(a), -10 + 58 * math.sin(a)]])
           for a in map(math.radians, (180, 225, 315, 360))]]
    return _all(out, turn=(0, -26)[k % 2])


def feather_duster(k: int = 0) -> list:
    """A feather duster, flicked one way and then the other, with dust coming off."""
    lobes = [[26 * math.cos(math.radians(c)) + 15 * math.cos(math.radians(a)), 32 + 40 * math.sin(math.radians(c)) + 15 * math.sin(math.radians(a))]
             for c in range(-60, 241, 50) for a in (c - 70, c, c + 70)]
    out = [(0, _box(-5, -98, 5, -34)), (0, [[-12, -34], [12, -34], [9, -20], [-9, -20], [-12, -34]]), (1, [[-9, -20], *lobes[::-1], [9, -20]]), (1, [[0, -4], [0, 30]])]
    s = (1, -1)[k % 2]
    return _all(out, turn=24 * s, dy=-4) + [(0, [[s * x, y], [s * (x + 12), y + 8]]) for x, y in ((66, 50), (76, 20), (56, 84))]


def opera_glasses(k: int = 0) -> list:
    """Opera glasses on a stick, two round lenses; they catch the light on the second step."""
    out = [(0, _arc(-42, 22, 36, 36, 0, 360, 12)), (0, _arc(42, 22, 36, 36, 180, 540, 12)), (0, [[-6, 28], [0, 34], [6, 28]]), (0, [[78, 18], [92, 8], [92, -92]]), (0, [[86, -92], [98, -92]])]
    glint = [(1, [[x - 16, 14], [x + 8, 40]]) for x in (-42, 42)]
    return out + (glint + [(1, [[x, 70], [x * 1.25, 94]]) for x in (-72, -34, 34, 72)] if k % 2 else [(1, _arc(x, 22, 14, 14, 90, 450, 7)) for x in (-42, 42)])


def rubber_duck(k: int = 0) -> list:
    """A rubber duck on the water, bobbing."""
    dy = (0, 10)[k % 2]
    duck = [(0, [[-86, 22], [-66, -30], [-20, -44], [40, -40], [66, -10], [56, 18], [66, 40], [56, 72], [24, 80], [-2, 58], [2, 28], [-24, 14], [-60, 14], [-86, 22]]),
            (1, [[62, 54], [92, 46], [66, 36]]), (1, _arc(32, 56, 5, 5, 90, 450, 4)), (1, [[-44, -4], [-12, -20], [16, -4]])]
    w = (8, -8)[k % 2]
    return _all(duck, dy=dy, turn=(-4, 6)[k % 2]) + [(1, [[-98, -58], [-65, -58 + w], [-33, -58 - w], [0, -58 + w], [33, -58 - w], [65, -58 + w], [98, -58]])]


def golf_flag(k: int = 0) -> list:
    """The flag on the back lawn, a ball rolling up to it; the flag flips on the second step."""
    s = (1, -1)[k % 2]
    return [(0, [[20, -66], [20, 92]]), (1, [[20, 92], [20 + 62 * s, 72], [20, 50]]), (0, _arc(20, -68, 62, 16, 90, 450, 10)), (0, [[-98, -84], [98, -84]]), (1, _arc((-66, -36)[k % 2], -62, 11, 11, 90, 450, 7)),
            *([(1, [[-98, -62], [-60, -62]])] if k % 2 else [])]


def broken_pane(k: int = 0) -> list:
    """A window; on the second step a ball has come through it."""
    out = [(0, _box(-70, -86, 70, 86)), (0, [[0, 86], [0, (-86, 26)[k % 2]]]), (0, [[-70, 0], [(70, -30)[k % 2], 0]])]
    if k % 2:
        star = [[(46 if i % 2 else 20) * math.cos(math.radians(22 + 36 * i)), (46 if i % 2 else 20) * math.sin(math.radians(22 + 36 * i))] for i in range(11)]
        return out + [(1, star), (0, [[30, 0], [70, 0]]), (0, [[0, -28], [0, -86]]), (1, _arc(0, 0, 9, 9, 90, 450, 6))]
    return out + [(1, [[-54, 40], [-34, 64]]), (1, [[-54, 24], [-22, 64]])]


def rag_doll(k: int = 0) -> list:
    """A rag doll with button eyes and plaits; it flops the other way on the second step."""
    out = [(0, _arc(0, 52, 30, 28, 90, 450, 10)), (1, [[-34, 58], [-52, 34], [-46, 12]]), (1, [[34, 58], [52, 34], [46, 12]]), (1, _arc(-11, 57, 5, 5, 90, 450, 5)), (1, _arc(11, 57, 5, 5, 90, 450, 5)),
           (0, [[-12, 24], [-40, -42], [40, -42], [12, 24]]), (0, [[-16, 12], [-60, -8]]), (0, [[16, 12], [58, 26]]), (0, [[-16, -42], [-22, -90], [-36, -90]]), (0, [[16, -42], [24, -88], [38, -84]]), (1, [[-11, 41], [0, 34], [11, 41]])]
    return _all(out, turn=(-7, 12)[k % 2])


def sticking_plaster(k: int = 0) -> list:
    """A sticking plaster; a second one goes across it."""
    one = [(0, [[-62, 24], *_arc(-62, 0, 24, 24, 90, 270, 5), [62, -24], *_arc(62, 0, 24, 24, -90, 90, 5), [-62, 24]]), (1, _box(-26, -24, 26, 24)), *[(1, [[x, y], [x + 4, y]]) for x, y in ((-12, 8), (8, 8), (-2, -8))]]
    return _all(one, turn=36) + (_all(one[:2], turn=-36) if k % 2 else [])


def water_arches(k: int = 0) -> list:
    """A Roman aqueduct: two tiers of arches and the water along the top, which runs on the second step."""
    out = [(0, [[-98, 44], [98, 44]]), (0, [[-98, 0], [98, 0]]), (0, [[-98, -88], [98, -88]])]
    for x in (-66, 0, 66):
        out.append((0, [[x - 24, -88], [x - 24, -40], *_arc(x, -40, 24, 26, 180, 0, 5)[1:], [x + 24, -88]]))
    for x in (-82, -49, -16, 16, 49, 82):
        out.append((0, [[x - 10, 0], [x - 10, 18], [x, 32], [x + 10, 18], [x + 10, 0]]))
    w = (7, -7)[k % 2]
    return out + [(1, [[-98 + 28 * i, 60 + (w if i % 2 else -w)] for i in range(8)])]


def waking_volcano(k: int = 0) -> list:
    """A volcano: a wisp, then rising, then it goes."""
    out = [(0, [[-98, -80], [-28, 20], [-14, 10], [0, 22], [14, 10], [28, 20], [98, -80], [-98, -80]])]
    if k % 3 == 0:
        return out + [(1, [[0, 34], [-10, 48], [6, 62], [-6, 80]])]
    h = (0, 58, 78)[k % 3]
    out += [(1, [[x * 0.3, 28], [x * 0.7, 28 + h * f], [x * 1.25, 28 + h * f * 0.7]]) for x, f in ((-60, .8), (-26, 1.0), (26, 1.0), (60, .8))]
    return out + ([(1, [[-16, 14], [-26, -20], [-16, -46]]), (1, [[12, 14], [22, -12], [14, -34]]), (1, [[0, 30], [0, 98]])] if k % 3 == 2 else [])


def stage_drapes(k: int = 0) -> list:
    """Velvet curtains on a rail: open, half drawn, shut."""
    w = (30, 62, 97)[k % 3]
    out = [(1, [[-98, 88], [98, 88]])]
    for s in (-1, 1):
        inner = s * (98 - w)
        out += [(0, [[s * 98, 88], [inner, 88], [inner + s * w * 0.35 * (k % 3 != 2), 0], [inner, -88], [s * 98, -88], [s * 98, 88]]),
                *[(0, [[s * (98 - w * f), 88], [s * (98 - w * f * (1 if k % 3 == 2 else 0.8)), -88]]) for f in (0.35, 0.7)],
                (1, [[inner + s * w * 0.2, -4], [s * 98, 6]])]
    return out


def crash_cymbal(k: int = 0) -> list:
    """A cymbal on its stand; struck on the second step."""
    t = (6, -14)[k % 2]
    out = [(0, [[0, 26], [0, -58]]), (0, [[-34, -92], [0, -58], [34, -92]]), *_all([(0, _arc(0, 0, 76, 13, 90, 450, 12)), (1, _arc(0, 4, 18, 8, 180, 0, 4))], turn=t, dy=28)]
    return out + ([(1, [[r * math.cos(a), 34 + r * 0.7 * math.sin(a)] for r in (62, 98)]) for a in map(math.radians, (25, 55, 90, 125, 155))] if k % 2 else [])


def ticker_tape(k: int = 0) -> list:
    """A row of market candles, level; they change places on the second step."""
    out = [(0, [[-98, -72], [98, -72]])]
    for i, x in enumerate((-78, -47, -16, 16, 47, 78)):
        y, h = (((-8, 26), (14, 18), (-2, 34), (18, 22), (2, 28), (12, 20)) if k % 2 else ((14, 20), (-4, 30), (12, 18), (-6, 32), (16, 24), (0, 28)))[i]
        out += [((i + k) % 2, _box(x - 9, y - h, x + 9, y + h)), ((i + k) % 2, [[x, y + h], [x, y + h + 14]])]
    return out


MINE = {
    "grand_piano": icons.Icon(grand_piano, 2, {11: 90}, "a grand piano, then a note out of it"),
    "chandelier": icons.Icon(chandelier, 2, {11: 110}, "a chandelier swinging, its flames taking turns"),
    "long_table": icons.Icon(long_table, 2, {11: 60}, "a very long table with one small crowned figure at the end; the camera backs off"),
    "great_hall": icons.Icon(great_hall, 3, {11: 60}, "a walk down an empty hall"),
    "great_house": icons.Icon(great_house, 3, {11: 60}, "a mansion, its windows taking turns, then dark"),
    "pool_ring": icons.Icon(pool_ring, 2, {11: 120}, "somebody in a crown on a ring in the pool; ripples"),
    "sofa_kid": icons.Icon(sofa_kid, 2, {11: 60}, "a crowned figure bored on a sofa"),
    "clicker": icons.Icon(clicker, 2, {11: 90}, "a remote control, then its signal"),
    "shower_rose": icons.Icon(shower_rose, 2, {11: 100}, "a shower, the water running"),
    "service_bell": icons.Icon(service_bell, 2, {11: 110}, "a desk bell, struck"),
    "silver_cloche": icons.Icon(silver_cloche, 2, {11: 90}, "a silver dome lifted off nothing"),
    "cereal_bowl": icons.Icon(cereal_bowl, 2, {11: 100}, "a bowl of cereal; the milk jumps"),
    "lucky_horseshoe": icons.Icon(lucky_horseshoe, 2, {8: 150}, "a horseshoe that tips"),
    "feather_duster": icons.Icon(feather_duster, 2, {11: 120}, "a feather duster flicked side to side"),
    "opera_glasses": icons.Icon(opera_glasses, 2, {11: 80}, "opera glasses that catch the light"),
    "rubber_duck": icons.Icon(rubber_duck, 2, {11: 120}, "a rubber duck bobbing"),
    "golf_flag": icons.Icon(golf_flag, 2, {11: 120}, "a golf flag and a ball rolling up"),
    "broken_pane": icons.Icon(broken_pane, 2, {11: 60}, "a window, then a ball through it"),
    "rag_doll": icons.Icon(rag_doll, 2, {11: 110}, "a rag doll flopping"),
    "sticking_plaster": icons.Icon(sticking_plaster, 2, {8: 150}, "a sticking plaster, then two crossed"),
    "water_arches": icons.Icon(water_arches, 2, {11: 70}, "an aqueduct, its water running"),
    "waking_volcano": icons.Icon(waking_volcano, 3, {11: 130}, "a volcano that wakes up"),
    "stage_drapes": icons.Icon(stage_drapes, 3, {11: 90}, "curtains drawing shut"),
    "crash_cymbal": icons.Icon(crash_cymbal, 2, {11: 150}, "a cymbal, struck"),
    "ticker_tape": icons.Icon(ticker_tape, 2, {11: 110}, "market candles changing places"),
}
_PLACE = {"great_hall", "great_house", "long_table", "water_arches", "stage_drapes"}
icons.add(MINE, {name: (3 if name in ("waking_volcano", "crash_cymbal", "broken_pane") else 2, {"place"} if name in _PLACE else {"playful"}) for name in MINE})


# --- the motif and the piano (too many points for the shared kit) -------------------------------------------------------------

STAGES = ("one glass", "three glasses", "six glasses", "six, poured", "ten, poured", "ten, running over", "six, empty", "three, empty", "the last glass")
_ROWS = {"one glass": 1, "three glasses": 2, "six glasses": 3, "six, poured": 3, "ten, poured": 4, "ten, running over": 4, "six, empty": 3, "three, empty": 2, "the last glass": 1}


def _coupe(x: float, y: float, s: float, full: bool, foot: bool) -> list:
    """A champagne coupe standing at (x, y), s units to a half-width. Role 0 the glass, 1 what is in it."""
    out = [(0, [[x - s, y + 1.7 * s], [x - 0.72 * s, y + 1.05 * s], [x, y + 0.8 * s], [x + 0.72 * s, y + 1.05 * s], [x + s, y + 1.7 * s], [x - s, y + 1.7 * s]]), (0, [[x, y + 0.8 * s], [x, y]])]
    if foot:
        out.append((0, [[x - 0.55 * s, y], [x + 0.55 * s, y]]))
    return out + ([(1, [[x - 0.86 * s, y + 1.36 * s], [x + 0.86 * s, y + 1.36 * s]])] if full else [])


def champagne_tower(stage: str) -> list:
    """The motif: a pyramid of coupes, a row more each time it comes back."""
    rows = _ROWS[stage]
    full = not stage.endswith("empty") and stage != "the last glass"
    if rows == 1:
        glass = _coupe(0, -92, 76, full, True)
        return glass + ([(1, _arc(x, y, 4, 4, 90, 450, 4)) for x, y in ((-26, -2), (8, 4), (30, -4))] + [(1, [[0, 62], [0, 88]]), (1, [[-26, 58], [-38, 80]]), (1, [[26, 58], [38, 80]])] if full else [])
    s = {2: 45, 3: 32, 4: 23.5}[rows]
    out = []
    for r in range(rows):                                    # from the bottom row up: each stands on the rims of the one below
        for i in range(rows - r):
            out += _coupe((2 * i - (rows - r - 1)) * s * 1.04, -92 + r * 1.7 * s, s, full, r == 0)
    top = -92 + rows * 1.7 * s
    if stage in ("six, poured", "ten, poured", "ten, running over"):
        out.append((1, [[14, 100], [2, 92], [0, top - 6]]))
    if stage == "ten, running over":
        out += [(1, [[sx * 0.9 * s, top - 4], [sx * 1.9 * s, top - 1.7 * s], [sx * 2.9 * s, top - 3.4 * s], [sx * 3.9 * s, top - 5.1 * s], [sx * 4.05 * s, -92]]) for sx in (-1, 1)]
    return out


CHORDS = ((0, 2, 4), (1, 3, 5), (2, 4, 6), (0, 3, 5), (1, 4, 6), (0, 2, 5))


def keyboard(k: int, colors: tuple, x: float = 0) -> list:
    """An octave of piano keys along the bottom of the wall, chord k held down: a beam of light stands on each key that is down."""
    keys, w, top, bottom = 7, 92, -60, -290
    left = -keys * w / 2 + x
    out = icons.render([(0, _box(left, bottom, left + keys * w, top)), *[(0, [[left + w * i, bottom], [left + w * i, top]]) for i in range(1, keys)],
                        *[(0, [[left + w * i - 19, top], [left + w * i - 19, top - 128], [left + w * i + 19, top - 128], [left + w * i + 19, top]]) for i in (1, 2, 4, 5, 6)]], (colors[0],), 100)
    for i in CHORDS[k % len(CHORDS)]:
        c = left + w * (i + 0.5)
        out += m.segs([((c, top - 150), (c + (c - x) * 0.05, 325))], colors[1])
        out += icons.render([(0, [[c - 24, bottom + 24], [c + 24, bottom + 24], [c, bottom + 62], [c - 24, bottom + 24]])], (colors[1],), 100)
    return out


# --- the song's grid ----------------------------------------------------------------------------------------------------------

TITLE = "Super Rich Kids"
ARTIST = "Frank Ocean, Earl Sweatshirt"
AUDIO = "music/super-rich-kids.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "super-rich-kids-lyrics.txt"
DURATION = 304.760
BPM = 60.5
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.156
G = m.Grid(BPM)

SECTIONS = [(0, "before the piano"), (1, "the piano alone"), (2, "refrain 1: the house"), (10, "verse 1: by the pool"), (22, "refrain 2: the house again"),
            (30, "bridge: searchlights"), (38, "verse 2: the brats"), (46, "verse 3: the party"), (58, "refrain 3: under water"),
            (62, "refrain 3: RAINBOW"), (66, "outro: the party is over"), (70, "outro: the credits"), (74, "the last glass")]
DARKS = (10, 22, 38, 46, 58, 62, 66)          # bars that open out of the dark: the light is off for the last beat of the bar before
DROPS = (22, 62)                              # the two of them the piano itself makes: its last chord is missing, and then all of it is back
PEAK, PEAK_END = 62, 66                       # the only bars the rainbow is allowed in
SEARCH = (30, 38)                             # beams only
BLACKOUT = 0.985                              # seconds of dark: what a list needs after a blackout, and a tenth; and one beat of this song
HAZE_DROPS = tuple(n for r in [random.Random("super-rich-kids")] for n in DROPS if r.random() < 1 / 3)
BUILTINS = {26: "prog:animation_a:34", 60: "prog:animation_a:32"}      # a big cat prowling (the car's namesake); a whale in the deep end


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the words: only ever from the user's own page ----------------------------------------------------------------------------

def _sung() -> list[tuple[int, float]]:
    """(bar, beat) of every sung line, in the order of the page (see the docstring)."""
    refrain = lambda first: [(first + n, .1) for n in range(8)]
    return [*refrain(2),
            (10, .1), (10, 3.8), (12, .1), (13, .05), (13, 2.8), (14, .8), (14, 2.8), (15, 1.55), (16, .1), (16, 3.8), (17, 2.8), (18, 2.8), (19, 3.75), (20, 3.8),
            *refrain(22),
            (30, .4), (33, 3.0), (36, 3.3),
            (37, 3.6), (38, 2.5), (39, .15), (39, 2.0), (40, .1), (40, 2.45), (41, .4), (42, .35), (42, 2.4), (43, .4), (43, 3.5), (44, 2.7), (45, .1),
            (45, 3.72), (46, 3.78), (47, 3.8), (48, 2.7), (49, 2.65), (50, 2.75), (51, 1.25), (52, .1), (52, 3.8), (53, 2.8), (54, 2.75), (55, 3.75), (57, .05),
            *refrain(58),
            (66, .4), (67, 1.55), (69, .55), (69, 3.5), (70, 3.6), (72, .05)]


SUNG = _sung()
OWN_WORDS = ("SUPER RICH KIDS", "RICH", "RICH KIDS", "FRANK OCEAN", "EARL SWEATSHIRT")
# The only words of the page that may be shown, under the picture on this bar and beat: (line, place in the line, digest).
VOCALS = {(5, 1.85): (4, -1, "6f6465f9dd06"), (11, 1.5): (10, -1, "2bcb43cbc8f6"), (13, 1.7): (12, -1, "19fba0e995b9"),
          (19, 2.1): (20, -1, "f9ed2b54fd72"), (66, 2.2): (68, -1, "50270c12c086")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, dealt out in order whatever headers the page has. The page's own
    "Artist - Title" line is not one of them."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and lines[0].lower().endswith("- " + TITLE.lower()):
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 2, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
            for i, ((n, beat), text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]
    return rows, [f"{len(lines)} lines on the page for {len(rows)} sung"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def digest(word: str) -> str:
    return hashlib.sha256(word.encode()).hexdigest()[:12]


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, in capitals, if the page has the very word expected there."""
    if at not in VOCALS:
        return None
    line, place, expected = VOCALS[at]
    words = re.findall(r"[a-z0-9]+", (rows[line - 1].text or "").lower())
    if not -len(words) <= place < len(words) or digest(words[place]) != expected:
        return None
    return words[place].upper()


# --- the score ------------------------------------------------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
HOUSE = ("yellow", "white")
POOL = ("cyan", "white")
BOTH = ("yellow", "cyan")
LAWN = ("green", "white")
PARTY = ("purple", "yellow")
DEEP = ("blue", "cyan")
AFTER = ("blue", "white")
SPINS = (6, 7, 8, 9, 10)


def P(name: str, k: int = 0, colors: tuple = HOUSE, size: float = 270, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


def columns(color: str, k: int = 0) -> list:
    """The columns either side of a room: two tall beams each side, a different pair each step."""
    a, b = ((326, 292), (306, 332))[k % 2]
    return m.segs([((-a, -325), (-a, 325)), ((-b, 325), (-b, -325)), ((b, -325), (b, 325)), ((a, 325), (a, -325))], color)


def water(color: str, k: int = 0) -> list:
    """The pool under a picture: a rippling line right across; the ripple turns over on the next step."""
    a = (16, -16)[k % 2]
    return art.to_points([[[-330 + 66 * i, -300 + (a if i % 2 else -a)] for i in range(11)]], art.COLORS[color], steps=2)


def searchlight(x0: float, x: float, y: float, color: str, r: float = 62) -> list:
    """A searchlight from the floor at x0: the two edges of its beam, and the pool of light where it falls."""
    side = 1 if x >= x0 else -1
    lit = _arc(x, y, r, r * 0.8, 0, 360, 9)
    return m.segs([((x0, -330), (x - r * 0.9, y + side * r * 0.25)), ((x + r * 0.9, y - side * r * 0.25), (x0, -330))], color) + art.to_points([lit], art.COLORS[color], steps=2)


def stamps(shapes: tuple, a: int, b: int, k: int = 0, last_dark: bool = False) -> list:
    """The piano as light: every shape hits white and full size on its beat, then shrinks away in colour before the next one."""
    out = []
    for i, (picture, group) in enumerate(shapes):
        r = (64, 48, 56, 40)[(i + k) % 4]
        step = lambda **ch: m.spec(picture, group, **ch)
        out += [step(color=m.WHITE, rotate=r, zoom=0), step(color=a, size=26, rotate=(r + 6) % 65, hmove=(205, 0)[(i + k) % 2], vmove=(0, 205)[(i + k) % 2], zoom=200),
                step(color=b, size=80, rotate=(r + 12) % 65, zoom=215), m.OFF if last_dark and i == len(shapes) - 1 else step(color=b, size=150, rotate=(r + 18) % 65, zoom=215)]
    return out


L = lambda *pictures: tuple((p, "lines") for p in pictures)            # noqa: E731
A = lambda *pictures: tuple((p, "arcs") for p in pictures)             # noqa: E731


def big(text: str, colors: tuple, height: float, budget: int, font: str = "Times Roman", y: float = 0, width: float = 325, shift: int = 0) -> list:
    """A word in the song's own colours, a letter each."""
    counts, raw = [], []
    for i, strokes in enumerate(m.glyph_strokes(text, font, height, y, width)):
        raw += [p for p in art.to_points(strokes, art.COLORS[colors[(i + shift) % len(colors)]], steps=2)]
        counts.append(len(raw))
    return m.shape_fit(raw, budget)


def title(colors: tuple, budget: int = 158, shift: int = 0, height: float = 118, each: bool = False) -> list:
    """The title in three lines, a colour a line (or a colour a letter)."""
    out = []
    for i, (word, y) in enumerate(zip(("SUPER", "RICH", "KIDS"), (200, 0, -200))):
        out += big(word, tuple(colors[(i + shift + j) % len(colors)] for j in range(len(colors))) if each else (colors[(i + shift) % len(colors)],), height, 10 ** 6, "Futural", y)
    return m.shape_fit(out, budget)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows = rows
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.82, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, note: str, move: dict | None = None, size: float = 270, light: list | None = None,
             **how) -> show.Cue | None:
        """One picture, with columns or water round it if there is room and it does not turn. If the page has the word that
        belongs to this moment (VOCALS), it goes under the picture."""
        move = {i: v for i, v in (move or icons.ICONS[name].motion).items() if i != 5} or {11: 110}
        said, room = key_word(self.rows, (n, beat)), min(self.room(bar(n, beat)), 158)
        if said:
            pts = P(name, k, colors, 128, y=170, **how)
            if m.readable(said, "Futural", room - len(pts)):
                font = "Times Roman" if m.readable(said, "Times Roman", room - len(pts)) else "Futural"
                return self.pic(n, beat, f"{note}, and the line's word ({font})", pts + big(said, ("white",), 170, room - len(pts), font, -140), {11: 70}, text=said, look=f"icon:{name}")
        pts = P(name, k, colors, size, **how)
        if light and not any(move.get(i, 0) >= 128 for i in SPINS) and len(pts) + len(light) <= room:
            pts = pts + light
        return self.pic(n, beat, note, pts, move, look=f"icon:{name}")

    def tower(self, n: float, beat: float, stage: str, colors: tuple, move: dict | None = None, note: str = "", size: float = 318, extra: list | None = None, **how) -> show.Cue | None:
        cue = self.pic(n, beat, f"THE TOWER, {stage}{': ' + note if note else ''}", icons.render(champagne_tower(stage), colors, size, **how) + (extra or []), move or {11: 80}, look="tower")
        if cue:
            cue.stage = stage
        return cue

    def keys(self, n: float, beat: float, k: int, colors: tuple) -> show.Cue | None:
        return self.pic(n, beat, "the piano: a chord held down, a beam standing on each key", keyboard(k, colors), {11: 50}, look="keys")

    def stamp(self, n: float, beat: float, shapes: tuple, a: str, b: str, k: int = 0, last_dark: bool = False) -> show.Cue | None:
        """One stamped shape a beat, from bar n + beat."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        return self.specs(n, beat, f"the piano stamped in light, {a} and {b}: {len(shapes)} chord{'s' * (len(shapes) > 1)}", stamps(shapes, ca, cb, k, last_dark), len(shapes), look=f"stamp:{shapes[0][1]}{shapes[0][0]}")

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 1, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn = m.PATTERNS[name]
        specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        return self.specs(n, beat, f"{a} and {b} beams: {name}" if wrap != "rainbow" else f"beams in every colour: {name}", specs[:steps], beats, look=f"beam:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def lib(self, n: float, beat: float, name: str, colors: tuple, move: dict | None = None, note: str | None = None, beats: float = 4) -> show.Cue | None:
        """A look from the shared library: a drawn one, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, note or library.get(name).note, [], look=name, raw=step.scenes)
        kind = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[name.split(":")[0]]
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        return self.pic(n, beat, note or f"{kind}: {name.split(':')[1].replace('_', ' ')}", points, move or {i: v for i, v in (step.motion or {}).items() if i != 5} or {11: 110}, look=name)

    def opens(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The light goes off for a beat, then one bright graphic exactly on the bar line (a list shows whole: a drawing would
        trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="opens")

    def search(self, n: float, beat: float, x: float, y: float, colors: tuple, note: str, move: dict | None = None, froms: tuple = (-250, 250), spread: float = 0) -> show.Cue | None:
        """Searchlights from the floor, all on one spot (spread: how far apart they fall instead)."""
        pts = [p for i, x0 in enumerate(froms) for p in searchlight(x0, x + spread * (i - (len(froms) - 1) / 2), y, colors[i % len(colors)])]
        return self.pic(n, beat, f"searchlights: {note}", pts, move or {11: 130}, look="haze:search")


def _piano(s: Score) -> None:
    """Bar 1, the piano alone: four chords, each a wider stamp than the last. White, then gold; dark after the fourth."""
    s.dark(-1.0, "dark")
    s.stamp(1, 0, L(m.VLINE, m.CROSS, m.FAN5, m.STAR8), "white", "yellow", last_dark=True)


def _refrain_1(s: Score) -> None:
    """Bars 2-9: a room for each line, gold and white."""
    c = HOUSE
    s.stamp(2, 0, A(m.SUN), "yellow", "white")
    s.icon(2, .85, "champagne", 0, c, "refrain, line 1: a bottle", {11: 120}, light=columns("yellow"))
    s.icon(2, 1.85, "champagne", 1, ("white", "yellow"), "refrain, line 1: the cork goes", {11: 150}, light=columns("yellow", 1))
    s.tower(2, 2.9, "one glass", ("white", "yellow"), {11: 90})
    s.icon(3, .8, "cereal_bowl", 0, c, "refrain, line 2: a breakfast bowl", light=columns("white"))
    s.icon(3, 1.8, "cereal_bowl", 1, c, "refrain, line 2: the milk jumps", {11: 150}, light=columns("white", 1))
    s.icon(3, 2.8, "lucky_horseshoe", 0, ("yellow", "white"), "refrain, line 2: a horseshoe", {8: 165})
    s.icon(4, .1, "service_bell", 0, c, "refrain, line 3: a bell for the staff", light=columns("yellow"))
    s.icon(4, 1, "feather_duster", 1, ("white", "yellow"), "refrain, line 3: a feather duster", {11: 160})
    s.icon(4, 2, "great_hall", 0, c, "the line is over, two chords left: an empty hall", {11: 70}, 325)
    s.icon(4, 3, "great_hall", 1, c, "further down the hall", {11: 90}, 325)
    s.icon(5, .1, "portrait_bust", 0, c, "refrain, line 4: a portrait")
    s.icon(5, 1.85, "portrait_bust", 3, ("yellow", "white"), "refrain, line 4: the frame, empty", {8: 150})
    s.pic(5, 3.1, "the A-Knot in a gilt frame, on the landing", brand.knot("white", size=360, budget=74) + icons.render([(0, _box(-100, -100, 100, 100))], ("yellow",), 262) + columns("yellow"),
          {11: 70}, look="logo:gilt_frame", least=.7)
    s.icon(6, .85, "sewn_roadster", 1, c, "refrain, line 5: an open car, driving", {11: 170}, 300)
    s.icon(6, 2.35, "car_front", 1, ("white", "yellow"), "refrain, line 5: its headlights", {11: 130}, light=columns("yellow", 1))
    s.icon(7, .1, "mask", 0, ("white", "yellow"), "refrain, line 6: a mask, smiling", {8: 160})
    s.icon(7, 1.1, "mask", 1, ("yellow", "white"), "refrain, line 6: the other face", {8: 175})
    s.beam(7, 2.55, "weave", "yellow", "white", 0, 1.5)
    s.pic(8, .4, "THE TITLE, in three lines, gold and white (Futural)", title(("yellow", "white", "yellow")), {11: 80}, text=TITLE.upper(), look="title")
    s.icon(8, 2.3, "sewn_bow", 1, c, "refrain, line 7: a bow tie, undone", {11: 160}, light=columns("white"))
    s.beam(8, 3.5, "cross_click", "yellow", "white", 0, 1, steps=4)
    s.pic(9, .6, "THE TITLE: its middle word only, huge (Times Roman)", big("RICH", ("yellow",), 250, 90, width=330), {11: 100}, text="RICH", look="title", least=.7)
    s.icon(9, 1.9, "bowler_hats", 0, ("white", "yellow"), "refrain, line 8: hats, all the same, and nobody under them", {11: 140}, 290)


def _verse_1(s: Score) -> None:
    """Bars 10-21: morning, aqua and white. The lines are half a bar long and the piano has the other half; then a shopping list, a thing
    on every chord; then the bathroom, the staff, the money."""
    c, w = POOL, ("white", "cyan")
    s.opens(10, m.SUN, "arcs", m.CYAN, "VERSE 1: morning: a sunburst on the water", rotate=205, zoom=170)
    s.icon(10, .9, "sunset", 1, w, "verse 1, line 1: the sun half out of the pool", {11: 120}, 300, light=water("cyan"))
    s.icon(10, 1.9, "sunset", 0, ("yellow", "cyan"), "verse 1, line 1: the sun is up", {11: 150}, 300, light=water("cyan", 1))
    s.keys(10, 2.95, 0, w)
    s.icon(11, .2, "opera_glasses", 0, c, "verse 1, line 2: opera glasses")
    s.icon(11, 1.5, "opera_glasses", 1, w, "verse 1, line 2: opera glasses, raised")
    s.keys(11, 2.5, 1, c)
    s.keys(11, 3.4, 3, w)
    s.icon(12, .3, "clicker", 0, w, "verse 1, line 3: a remote control")
    s.icon(12, 1.3, "clicker", 1, c, "verse 1, line 3: it sends", {11: 150})
    s.icon(12, 2.2, "television", 1, w, "verse 1, line 3: a television", {11: 90})
    s.icon(12, 3.1, "tv_static", 1, c, "nothing on", {11: 180})
    s.icon(13, .3, "front_page", 0, w, "verse 1, line 4: a newspaper", {11: 70})
    s.icon(13, 1.7, "front_page", 1, c, "verse 1, line 4: a newspaper")
    s.icon(13, 3, "exposure_coupe", 0, w, "the shopping list: a car", {8: 152}, 280)
    s.icon(14, 0, "ballerina", 1, c, "the shopping list: a dancer, turning like the one in a music box", {8: 178}, 300)
    s.icon(14, 1, "gem", 1, w, "the shopping list: a diamond", {8: 170}, 280)
    s.icon(14, 2, "goblet", 1, c, "the shopping list: a glass", {8: 165}, 290)
    s.icon(14, 3, "wristwatch", 1, w, "the shopping list: a watch", {8: 175}, 290)
    s.icon(15, 0, "mirror_ball", 0, ("white", "cyan"), "the shopping list, line 7: a mirror ball", {8: 165}, 290)
    s.icon(15, 1.6, "party_flags", 0, c, "verse 1, line 8: bunting", {11: 140}, 310)
    s.beam(15, 2.9, "orbit", "cyan", "white", 0, 1)
    s.icon(16, .3, "shower_rose", 0, w, "verse 1, line 9: a shower")
    s.icon(16, 1.2, "shower_rose", 1, c, "verse 1, line 9: the water runs", {11: 140})
    s.icon(16, 2.1, "rubber_duck", 0, w, "verse 1, line 9: a rubber duck")
    s.stamp(16, 3.45, A(m.RING), "cyan", "white")
    s.icon(17, .3, "shower_rose", 1, w, "verse 1, line 10: the shower again, bigger", {11: 170}, 320)
    s.beam(17, 1.6, "curtain", "cyan", "white", 0, 1)
    s.icon(17, 2.85, "air_bubbles", 1, c, "verse 1, line 11: bubbles", {11: 180}, 300)
    s.icon(18, .9, "service_bell", 1, w, "verse 1, line 11: the bell for the staff", {11: 170})
    s.icon(18, 1.9, "eyes", 1, c, "verse 1, line 11: eyes, looking away", {11: 130}, 290)
    s.icon(18, 2.9, "footsteps", 0, w, "verse 1, line 12: footsteps", {11: 170})
    s.icon(18, 3.85, "footsteps", 1, c, "verse 1, line 12: and the other foot", {11: 170})
    s.icon(19, .9, "sofa_kid", 0, w, "verse 1, line 12: somebody small in a crown, on a sofa", {11: 50}, 300)
    s.icon(19, 2.1, "sofa_kid", 1, w, "verse 1, line 12: bored", {11: 70}, 300)
    s.beam(19, 3.6, "rails", "cyan", "white", 0, 1)
    s.icon(20, .4, "cash", 0, w, "verse 1, line 13: a banknote", {8: 160}, 290)
    s.icon(20, 1.4, "cash", 1, c, "verse 1, line 13: more of them", {8: 175}, 300)
    s.icon(20, 2.4, "flying_bills", 1, w, "verse 1, line 13: all over the place", {11: 160}, 310)
    s.icon(21, .2, "gold_bar", 1, ("yellow", "white"), "verse 1, line 14: gold", {8: 150}, 290)
    s.icon(21, 1.2, "pedal_bin", 0, w, "verse 1, line 14: a waste bin", {11: 60})
    s.icon(21, 2.1, "pedal_bin", 1, w, "verse 1, line 14: it goes in the bin", {11: 120})


def _refrain_2(s: Score) -> None:
    """Bars 22-29: the same rooms, a step further on; gold and aqua. The car is the animal it is called after."""
    c, d = BOTH, ("cyan", "yellow")
    s.opens(22, m.PETALS, "arcs", m.GOLD, "REFRAIN 2: the piano is back: gold flowers open", rotate=240, zoom=205)
    s.icon(22, .9, "champagne", 1, d, "refrain, line 1: the bottle opened, spinning", {8: 185}, 300)
    s.icon(22, 1.9, "tall_glass", 2, c, "refrain, line 1: a glass, spinning", {8: 195}, 300)
    s.tower(22, 2.95, "three glasses", d, {8: 165})
    s.icon(23, .8, "cereal_bowl", 1, d, "refrain, line 2: the bowl again", {11: 160}, 290)
    s.icon(23, 1.8, "lucky_horseshoe", 1, c, "refrain, line 2: the horseshoe, turning over", {6: 205})
    s.lib(23, 2.8, "haze:sunburst_breathe", ("yellow", "cyan"), {6: 215}, note="haze: a wheel of beams turns through the room")
    s.icon(24, .1, "silver_cloche", 0, c, "refrain, line 3: a silver dome")
    s.icon(24, 1.05, "silver_cloche", 1, c, "refrain, line 3: nothing under it", {11: 120})
    s.icon(24, 2, "long_table", 0, ("cyan", "yellow"), "two chords left: a long table, one place taken", {11: 60}, 325)
    s.icon(24, 3, "long_table", 1, ("cyan", "yellow"), "the table is longer than that", {11: 80}, 325)
    s.icon(25, .1, "telephone", 1, c, "refrain, line 4: a telephone rings", {11: 200})
    s.icon(25, 1.05, "telephone", 3, d, "refrain, line 4: off the hook", {11: 90})
    s.lib(25, 2.5, "logo:wall_cross", ("cyan", "yellow"), {8: 175})
    s.lib(26, 0, BUILTINS[26], ("green", "white"), note="refrain, line 5: the projector's own big cat, prowling, two bars", beats=8)
    s.pic(28, .4, "THE TITLE, aqua and gold, between the columns (Futural)", title(("cyan", "yellow", "cyan"), 140) + columns("yellow"), {11: 110}, text=TITLE.upper(), look="title")
    s.icon(28, 2.2, "loose_knot", 0, d, "refrain, line 7: a knot", {11: 110}, 320)
    s.icon(28, 3.3, "loose_knot", 3, c, "refrain, line 7: it comes undone", {11: 190}, 320)
    s.pic(29, .75, "THE TITLE: its last two words, at the edge of the water (Futural)", _by_the_pool(("yellow", "cyan"), 88), {11: 90}, text="RICH KIDS", look="title", least=.7)
    s.icon(29, 2.1, "looking_glass", 1, ("cyan", "yellow"), "refrain, line 8: a friend, in the mirror", {11: 70}, 300)


def _by_the_pool(colors: tuple, budget: int) -> list:
    """Two words standing at the edge of the water: two rippling lines under them."""
    waves = [[[-325 + 65 * i, y + (h if i % 2 else -h)] for i in range(11)] for y, h in ((-60, 16), (-130, 26))]
    pool = art.to_points(waves, art.COLORS[colors[1]], steps=2)
    return big("RICH KIDS", (colors[0],), 150, budget - len(pool), "Futural", 70, 330) + pool


def _bridge(s: Score) -> None:
    """Bars 30-37, eight bars of beams in the haze and nothing drawn: searchlights go through the dark house, white, looking. Each time the
    word comes (SUNG and the envelope: 30:.4, 31:3, 32:.4, 33:3, 34:.4, 34:3.8, 35:2.7, 36:3.4) they cross on one spot, red. Never the same one."""
    W, R = ("white", "cyan"), ("red", "red")
    s.dark(bar(30) - .72, "the light goes down")
    s.search(30, .45, 0, 90, R, "crossing in the middle, red", {8: 145})
    s.search(30, 1.6, -120, 60, W, "off again, apart", {8: 140}, spread=260)
    s.lib(30, 2.8, "haze:searchlights", W, {8: 165})
    s.lib(31, 0, "haze:three_planes", ("white", "cyan", "white"), {8: 150})
    s.search(31, 1.55, 160, -60, ("white",), "one on its own, along the wall", {8: 150}, (0,))
    s.search(31, 3, 180, 150, R, "found: top right, red", {8: 150})
    s.search(32, .5, -190, 130, R, "found: top left, red", {8: 155})
    s.lib(32, 1.6, "haze:scissor_planes", W, {7: 170})
    s.lib(32, 2.8, "haze:beam_sweep", ("cyan", "white"), {9: 160})
    s.lib(33, 0, "haze:light_sheet_sweep", ("cyan", "white"), {10: 155})
    s.lib(33, 1.5, "haze:fan_swing", W, {8: 165})
    s.search(33, 3, 0, 180, R, "found: high in the middle, red", {8: 150}, (-300, 300))
    s.search(34, .45, 150, 40, R, "red, from three sides", {8: 158}, (-300, 0, 300))
    s.lib(34, 1.6, "haze:laser_harp", ("cyan", "white"), {11: 150})
    s.lib(34, 2.7, "haze:gateway", W, {8: 160})
    s.search(34, 3.8, -160, 20, R, "red, lower down", {8: 165}, (-300, 0, 300))
    s.lib(35, 1, "haze:double_helix", ("cyan", "white"), {8: 165})
    s.search(35, 2.7, 0, 120, R, "red, all four", {8: 165}, (-310, -110, 110, 310))
    s.lib(36, .2, "haze:corkscrew", W, {8: 170})
    s.lib(36, 1.5, "reel:cross_curtain", ("white", "cyan"), {8: 160})
    s.search(36, 3.4, 0, 150, R, "red, all four, the longest one", {8: 175}, (-310, -110, 110, 310))
    s.search(37, 1.2, 0, 40, W, "apart, and lost again", {8: 155}, spread=420)
    s.lib(37, 2.1, "reel:single_beam", ("white",), {6: 150}, note="one beam left")


def _verse_2(s: Score) -> None:
    """Bars 38-45, rapped, close-packed: the brats at play in the garden, green and white, and things get broken. A picture a chord."""
    c, w = LAWN, ("white", "green")
    s.opens(38, m.WEDGES, "lines", m.GREEN, "VERSE 2: green blades, spinning", rotate=226, zoom=200)
    s.icon(38, .9, "shut_eye", 1, w, "verse 2, line 1: an eye, shut", {11: 150}, 300)
    s.icon(38, 1.85, "thinking_head", 1, c, "verse 2, line 1: a head, turning it over", {11: 130})
    s.icon(38, 2.9, "chandelier", 0, w, "verse 2, line 2: the chandelier swings", {11: 160}, 300)
    s.icon(39, .2, "golf_flag", 0, c, "verse 2, line 3: a flag on the back lawn", {11: 140}, 290)
    s.icon(39, 1.15, "broken_pane", 1, w, "verse 2, line 3: a ball through the window", {11: 120}, 290)
    s.icon(39, 2.2, "wedge_car", 0, c, "verse 2, line 4: the car", {11: 150}, 280)
    s.icon(39, 3.2, "wedge_car", 2, w, "verse 2, line 4: the car, badly driven", {11: 190}, 290)
    s.icon(40, .3, "baseball", 0, c, "verse 2, line 5: bat and ball", {8: 165}, 290)
    s.icon(40, 1.3, "baseball", 0, w, "verse 2, line 5: the other way", {8: 190}, 300, mirror=True)
    s.icon(40, 2.5, "tennis_racket", 0, c, "verse 2, line 6: a racket", {6: 175}, 290)
    s.beam(40, 3.75, "scissor", "green", "white", 0, .9, steps=6)
    s.icon(41, .7, "handbag", 1, w, "verse 2, line 7: a handbag", {8: 160}, 280)
    s.icon(41, 1.7, "cash", 1, c, "verse 2, line 7: what is in it", {8: 180}, 290)
    s.icon(41, 2.7, "turned_pockets", 1, w, "verse 2, line 7: pockets, turned out", {11: 150}, 290)
    s.icon(42, .4, "sticking_plaster", 0, c, "verse 2, line 8: a sticking plaster", {8: 160}, 280)
    s.icon(42, 1.4, "sticking_plaster", 1, w, "verse 2, line 8: two", {8: 175}, 290)
    s.icon(42, 2.5, "key", 0, c, "verse 2, line 9: a door key", {8: 160}, 290)
    s.icon(42, 3.4, "door", 2, w, "verse 2, line 9: nobody in", {11: 110}, 290)
    s.icon(43, .5, "rag_doll", 0, c, "verse 2, line 10: a rag doll", {11: 130}, 290)
    s.icon(43, 1.5, "rag_doll", 1, w, "verse 2, line 10: it flops", {11: 180}, 290)
    s.lib(43, 2.85, "logo:wall_outline", ("green", "white"), {11: 120})
    s.icon(44, .3, "water_arches", 0, c, "verse 2, line 11: an aqueduct", {11: 80}, 320)
    s.icon(44, 1.3, "water_arches", 1, ("white", "cyan"), "verse 2, line 11: the water gets out", {11: 170}, 320)
    s.icon(44, 2.7, "hand", 1, w, "verse 2, line 12: a palm up, no thank you", {11: 170}, 290)
    s.icon(45, .2, "waking_volcano", 0, c, "verse 2, line 13: a volcano, quiet", {11: 90}, 300)
    s.icon(45, 1.1, "waking_volcano", 1, ("white", "red"), "verse 2, line 13: not quiet", {11: 150}, 310)
    s.icon(45, 2.05, "waking_volcano", 2, ("green", "red"), "verse 2, line 13: up it goes", {11: 210}, 320)


def _verse_3(s: Score) -> None:
    """Bars 46-57: night, violet and gold, the party in full and nobody at it."""
    c, g = PARTY, ("yellow", "purple")
    s.opens(46, m.STAR12, "lines", m.VIOLET, "VERSE 3: a violet star", rotate=215, zoom=190)
    s.icon(46, .9, "sunset", 1, g, "verse 3, line 1: the sun goes into the pool", {11: 130}, 300, light=water("purple"))
    s.icon(46, 1.9, "moon", 1, ("yellow", "white"), "verse 3, line 1: a moon", {11: 120}, 290)
    s.icon(46, 2.9, "great_house", 0, c, "the house, lit up", {11: 80}, 325)
    s.icon(47, .2, "great_house", 1, c, "verse 3, line 2: other windows", {11: 110}, 325)
    s.icon(47, 1.4, "stage_drapes", 1, c, "verse 3, line 2: curtains", {11: 130}, 310)
    s.keys(47, 2.4, 2, g)
    s.keys(47, 3.3, 4, c)
    s.icon(48, .5, "portrait_bust", 0, g, "verse 3, line 3: the portrait on the stairs", {11: 90}, 300)
    s.icon(48, 1.5, "portrait_bust", 1, c, "verse 3, line 3: the portrait looks the other way", {11: 130}, 300)
    s.icon(48, 2.75, "bubble", 1, g, "verse 3, line 4: talk", {11: 110}, 290)
    s.icon(49, .3, "sofa_kid", 1, c, "verse 3, line 4: the one on the sofa has heard it all before", {11: 70}, 310)
    s.icon(49, 1.4, "sewn_jacket", 1, g, "verse 3, line 4: a tailored jacket", {8: 155}, 300)
    s.beam(49, 2.7, "iris", "purple", "yellow", 0, 1)
    s.beam(49, 3.75, "ladder", "yellow", "purple", 1, 1)
    s.icon(50, .8, "handshake", 1, g, "verse 3, line 5: a hand, taken", {11: 100}, 320)
    s.icon(50, 1.8, "chandelier", 1, c, "verse 3, line 5: the chandelier", {11: 150}, 300)
    s.icon(50, 3, "shock", 1, ("yellow", "red"), "verse 3, line 6: a comic-book burst", {6: 165}, 300)
    s.beam(51, .3, "star_strobe", "yellow", "purple", 0, 1)
    s.icon(51, 1.3, "confetti", 0, c, "verse 3, line 7: a party popper", {11: 150}, 310)
    s.icon(51, 2.3, "confetti", 1, g, "verse 3, line 7: it all comes out", {11: 190}, 320)
    s.icon(51, 3.3, "mirror_ball", 2, ("white", "purple"), "verse 3, line 7: the mirror ball", {8: 175}, 290)
    s.icon(52, .4, "stage_drapes", 2, c, "verse 3, line 8: the curtains, shut", {11: 120}, 310)
    s.icon(52, 1.4, "grand_piano", 1, g, "verse 3, line 8: the piano goes on without them", {11: 90}, 310)
    s.keys(52, 2.4, 5, c)
    s.stamp(52, 3.8, L(m.HOURGLASS), "purple", "yellow")
    s.icon(53, .7, "ticker_tape", 0, c, "verse 3, line 9: the market", {11: 120}, 310)
    s.icon(53, 1.7, "ticker_tape", 1, g, "verse 3, line 9: the market, changing its mind", {11: 170}, 310)
    s.icon(53, 2.9, "hourglass", 1, c, "verse 3, line 10: an hourglass", {8: 160}, 290)
    s.icon(54, .1, "hourglass", 3, g, "verse 3, line 10: run through", {8: 180}, 290)
    s.beam(54, 1.4, "twin", "purple", "yellow", 0, 1.4)
    s.icon(54, 2.75, "silver_spoon", 0, ("white", "yellow"), "verse 3, line 11: a silver spoon", {8: 160}, 290)
    s.icon(55, .1, "silver_spoon", 1, ("white", "yellow"), "verse 3, line 11: it shines", {8: 180}, 310)
    s.icon(55, 1.1, "dinner_plate", 0, g, "verse 3, line 11: dinner, for one", {11: 120}, 290)
    s.tower(55, 2.7, "six, poured", ("purple", "yellow"), {11: 90})
    s.icon(56, .3, "cash", 1, g, "verse 3, line 12: banknotes", {8: 170}, 290)
    s.icon(56, 1.3, "flying_bills", 0, c, "verse 3, line 12: banknotes, everywhere", {11: 180}, 320)
    s.tower(56, 3, "ten, poured", ("purple", "yellow"), {11: 100}, "poured from the top")
    s.icon(57, .6, "great_house", 2, c, "verse 3, line 13: the house, every light out", {11: 80}, 325)
    s.icon(57, 1.6, "crash_cymbal", 1, c, "verse 3, line 13: a cymbal", {11: 210}, 310)


def _deep(s: Score) -> None:
    """Bars 58-61: the piano has stopped; a held bass and the voice. Under water, blue. Big slow beams with small things in them."""
    c = DEEP
    s.opens(58, m.RING, "arcs", m.BLUE, "THE DEEP END: one blue ring on the water", rotate=150, zoom=140, wave=150)
    s.icon(58, 1.85, "tall_glass", 2, ("cyan", "blue"), "refrain, line 1: a glass, bubbles going up", {11: 150}, 290)
    s.lib(58, 2.9, "geo:waves_flow", ("blue", "cyan"), {11: 170})
    s.icon(59, .9, "pool_ring", 0, ("blue", "cyan"), "refrain, line 2: somebody in a crown on a ring in the pool", {11: 130}, 310)
    s.icon(59, 2, "pool_ring", 1, ("blue", "cyan"), "refrain, line 2: ripples", {11: 160}, 310)
    s.lib(59, 3, "haze:liquid_sky", ("blue", "cyan"), {11: 160})
    s.lib(60, .1, BUILTINS[60], ("blue", "white"), note="refrain, lines 3 and 4: the projector's own whale, in the deep end, nearly two bars", beats=8)


def _rainbow(s: Score) -> None:
    """Bars 62-65, the four loudest: the piano comes back over the bass, and every light in the house goes on, in every colour."""
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    s.opens(62, m.PETALS, "arcs", m.OWN, "THE RAINBOW: the piano is back: a flower in every colour", rotate=235, zoom=205, flow=225)
    s.pic(62, .95, "the rainbow: thirty beams, every colour, spinning", m.radial(30, SIX, 335), {6: 232}, look="star")
    s.pic(62, 2.45, "THE TOWER, ten, running over: every glass its own colour", _rainbow_tower(), {8: 190}, look="tower", least=.75).stage = "ten, running over"
    s.beam(62, 3.8, "star_chase", "white", "white", 0, 1, "rainbow", steps=6)
    s.pic(63, .8, "the rainbow: refrain, line 6: both masks", R("mask", 0, 175, x=-165) + R("mask", 1, 175, x=165), {8: 205}, look="icon:mask", least=.6)
    s.lib(63, 1.9, "logo:knot_rainbow", None, {8: 222})
    s.beam(63, 3.05, "pinwheel", "white", "white", 0, 1, "rainbow")
    s.pic(64, .85, "THE TITLE IN LIGHTS: a colour a letter (Futural)", title(SIX, 158, each=True), {11: 130}, text=TITLE.upper(), look="title", least=.7)
    fans = m.corner_fans(4, SIX)
    s.pic(64, 2, "the rainbow: fans crossing from both corners", fans, {8: 220}, look="reel:lattice")
    s.beam(64, 3.15, "gate_rush", "white", "white", 0, 1, "rainbow")
    s.pic(65, .9, "THE TITLE: its middle word, a colour a letter (Times Roman)", big("RICH", SIX[:4], 270, 110, width=335), {11: 130}, text="RICH", look="title", least=.7)
    s.pic(65, 1.9, "the rainbow: twenty-four beams, flat out", m.radial(24, SIX[::-1], 335), {6: 250}, look="star")


def _rainbow_tower() -> list:
    """Ten glasses, a colour each, and the champagne running down both sides."""
    out, n = [], -1
    for role, stroke in champagne_tower("ten, running over"):
        n += role == 0 and len(stroke) == 6
        out.append((n % 6 if role == 0 else 1 if len(stroke) > 2 else (n + 3) % 6, stroke))
    return icons.render(out, SIX, 330)


def _outro(s: Score) -> None:
    """Bars 66-76: the bridge's phrase again over the piano, and the party is over. Blue and white, one red heart. The glasses are cleared; the
    credits; the last glass; and in the noises at the very end a television somebody left on."""
    c, h = AFTER, ("red", "white")
    s.opens(66, m.LINE, "lines", m.BLUE, "THE PARTY IS OVER: one blue sheet of light", rotate=140, wave=140)
    s.icon(66, .95, "heart", 0, h, "outro, line 1: a small red heart", {8: 145}, 190)
    s.icon(66, 2.2, "gem", 0, c, "outro, line 1: a diamond", {8: 160}, 260)
    s.lib(66, 3.3, "haze:searchlights", ("blue", "white"), {8: 160})
    s.icon(67, .6, "great_hall", 2, c, "the hall, nobody in it", {11: 70}, 325)
    s.icon(67, 1.6, "magnifier", 0, c, "outro, line 2: looking", {8: 150}, 270)
    s.search(67, 2.9, 0, 100, ("red", "red"), "crossing once more, red", {8: 160}, (-310, -110, 110, 310))
    s.icon(68, .4, "heart", 1, h, "outro, line 2: the heart, bigger", {8: 155}, 240)
    s.beam(68, 1.6, "liquid", "blue", "white", 0)
    s.tower(68, 2.75, "six, empty", c, {11: 80}, "nothing in them")
    s.icon(69, .6, "heart_lock", 0, h, "outro, line 3: the heart, locked", {11: 110}, 270)
    s.tower(69, 2, "three, empty", c, {11: 80}, "half of them cleared")
    s.icon(69, 3.5, "keyhole_heart", 1, h, "outro, line 4: light through the keyhole", {11: 130}, 280)
    credit = m.shape_fit(big("FRANK", ("white",), 135, 999, y=105) + big("OCEAN", ("cyan",), 135, 999, y=-105), 158)
    s.pic(70, 1.6, "credits: FRANK OCEAN (Times Roman)", credit, {11: 80}, text="FRANK OCEAN", look="credit")
    s.lib(71, .5, "logo:knot_echo", ("blue", "white"), {11: 90})
    s.icon(71, 2.2, "heart", 2, h, "outro, line 5: the heart, a crack in it", {11: 130}, 260, light=columns("blue"))
    credit = m.shape_fit(big("EARL", ("cyan",), 140, 999, "Futural", 105) + big("SWEATSHIRT", ("white",), 140, 999, "Futural", -105, 330), 158)
    s.pic(72, .3, "credits: EARL SWEATSHIRT (Futural)", credit, {11: 80}, text="EARL SWEATSHIRT", look="credit")
    s.keys(72, 2.6, 1, ("white", "blue"))
    s.keys(72, 3.6, 3, ("blue", "white"))
    s.icon(73, .6, "grand_piano", 1, c, "outro, line 6: the piano, still going", {11: 80}, 310)
    s.pic(73, 2.3, "credits: the title, blue and white (Futural)", title(("cyan", "white", "cyan"), 146), {11: 70}, text=TITLE.upper(), look="title")
    s.tower(74, .6, "the last glass", ("white", "white"), {11: 60}, "one, empty, on its own")
    s.dark(bar(74, 3), "dark: the chord has died away")
    s.icon(75, .9, "tv_static", 0, c, "the noises: a television left on in another room", {11: 150}, 150)
    s.icon(75, 2.2, "tv_static", 1, c, "the noises: still on", {11: 190}, 150)
    s.icon(75, 3.6, "television", 3, c, "switched off: the spot in the middle", {11: 50}, 150)
    s.dark(bar(76, .8), "dark")


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures, which some of these are)
    library.LIBRARY
    s = Score(slots(lyrics)[0])
    for part in (_piano, _refrain_1, _verse_1, _refrain_2, _bridge, _verse_2, _verse_3, _deep, _rainbow, _outro):
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show, checked and timed."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    print(slot_report())
