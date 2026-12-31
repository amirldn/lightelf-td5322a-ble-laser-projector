"""Horns For 2024, 4am Kru: a small horn goes out to look for other horns, and finds every one there is.

    .venv/bin/python -m shows.tracks.horns_for_2024             the cue list
    .venv/bin/python -m shows.tracks.horns_for_2024 --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.horns_for_2024 --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (142.655 s decoded, the row's own length)
  Tempo    Combs over the kick band, the middle and the hats each peak at 175.00 BPM. It is a loop record, cut to the sample: one turn of the two-bar
           loop taken from the next leaves almost nothing (-14 dB), and the music is 104 bars long exactly.
  Bar one  0.025 s (the MP3's own padding), so bar n starts at 0.025 + 1.3714 n. Every kick at the section starts is on that line. Not half time: the
           break has a snare on 1 and on 3 of every bar at this tempo.
  Horns    The tune is one two-bar loop from the first second to the last. Stabs on 0, 1, 1.5, 2, 3 | 0, 1.5, 2, 2.5, 3, 3.5; the chords are F C Bb Ab G |
           F C F C F C, the top F an octave up. That is RIFF: (beat, semitones). In the drops the sub-bass plays the same roots.
  Drums    The break, from bar 8: kicks on 0 and 2.5, snares on 1 and 3, a ghost before the third beat. KICKS and SNARES. Every list here changes on
           those hits and on the horns' stabs, and most take their size or angle from how high the stab is.
  Holes    No sub before 24, or in 40-63. Bars 22 and 70 are one held bass note with the drums gone; in 23 and 71 that stops too and only a voice is left.
           The hats go in 39, 87 and 95. Four kicks a bar in 64-67, eight in 68-69.
  Voice    A call that swoops up, on beat 2.6 of every fourth bar (3, 7, 11, 15, 27, 31, 75, 79, 83, 91); long wails from 12, 19, 40 and 79; more voices
           over everything in 96-103. Found by taking the loop off each bar; good to about a quarter of a beat. No lyrics page: nothing here claims a word.

  bars      what is heard                        what is seen
  0-7       the horns alone                      ONE HORN: a flare a note; a small horn asleep under a lamp; the tune on a staff
  8-21      the break comes in                   DROP. OUT IT GOES: a drum marches by, the street wakes; a bicycle's horn, a gramophone; the title, blown
  22-23     one long note, then nothing          two sheets of light shake themselves into a star. Dark
  24-39     DROP 1: the bass joins the tune      THE BAND: three horns raised; a trombone, a French horn, a sousaphone, and the little horn marching with them
  40-47     the break alone, a voice far off     HAZE ONLY: fog. The band has gone
  48-63     long chords, one every two bars      THE HARBOUR: a pier, a lighthouse, a whale (built-in); the old foghorn wakes and answers; a calendar (built-in)
  64-69     a kick a beat, then two              THE YEARS: the counter turns over once a bar, 2024 to 2027. RISER on the half beats
  70-71     the long note again, then nothing    the little horn holds it. Dark
  72-87     DROP 2                               EVERY HORN IN TOWN: six raised; an air horn, a car, an alphorn, a horn of plenty; the cat has had enough
  88-95     the loop with the band at its back   DROP. THE PARADE: the makers' name on a bell, the whole title on a banner
  96-103    more voices: the loudest bars        PEAK, THE ONLY RAINBOW: eight horns, bells outward; the title; the little horn off the ground. Cut

THE LEAD is the little horn: a trumpet on two legs with its bell for a mouth. It calls when the voice calls. Asleep, up, out, not alone, lost, answered.
THE MOTIF is the fanfare, horns raised together, more each time: the one, then three, six, and eight in every colour.
COLOUR: brass gold with red and white for the town; cyan and white for fog and sea, where the only gold is brass. Three at most but from PEAK on.
THE TITLE is drawn four ways. TYPE: Futural, every other letter hopping. Its frames only bend: a word that turns reads backwards.
All the horns are brass, rubber, fruit or fog: nothing here wears them on its head. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m

TITLE = "Horns For 2024"
ARTIST = "4am Kru"
AUDIO = "music/horns-for-2024.mp3"
DURATION = 142.655

BPM = 175.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.025
END = 104                                     # the file stops dead on this bar line, everything still playing
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.72                               # at least this long in the dark before a drop (two beats)
G = m.Grid(BPM)

SECTIONS = ((-2, "one horn"), (8, "out it goes"), (22, "the long note"), (24, "drop 1: the band"), (40, "fog: haze"), (48, "the harbour"),
            (64, "the years"), (70, "the long note again"), (72, "drop 2: every horn in town"), (88, "the parade"), (96, "fanfare: RAINBOW"))
DROPS = (8, 24, 72, 88, 96)
PEAK, CALM = 96, 104                          # the only rainbow: the last eight bars
_seeded = random.Random(TITLE)
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {54: ("prog:animation_a:32", 6), 62: ("prog:animation_a:12", 6)}        # bar: (a whale / a calendar turning over, how many beats)
WORD, YEAR, MAKER = "HORNS", "2024", "4AM KRU"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
BRASS, HOT, SEA = ("yellow", "white", "red"), ("red", "white", "yellow"), ("cyan", "white", "yellow")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  fog: haze' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- what is played, in beats from an even bar line (measured: see the top) ---------------------------------------------------------------

RIFF = ((0, 0), (1, 7), (1.5, 5), (2, 3), (3, 2), (4, 0), (5.5, 7), (6, 12), (6.5, 7), (7, 12), (7.5, 7))    # the horns: (beat, semitones above the lowest)
KICKS, SNARES = (0, 2.5, 4, 6.5), (1, 3, 5, 7)
CALLS = ((3, 2.6), (7, 2.6), (11, 2.6), (15, 2.6), (19, 3), (23, .6), (27, 2.6), (31, 2.6), (71, .6), (75, 2.6), (79, 2.6), (83, 2.6), (91, 2.6))   # the voice


# --- the pictures (strokes in a box of -100..100, y up): role 0 the brass, 1 its detail, 2 the sound it makes ---------------------------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _eyes(x: float, y: float, r: float = 10, shut: bool = False, gap: float = 21) -> list:
    """Two round eyes side by side, or two lids."""
    if shut:
        return [(1, _arc(x + s * gap / 2, y, r, r * 0.6, 200, 340, 3)) for s in (-1, 1)]
    return [(1, _arc(x + s * gap / 2, y, r, r, 0, 360, 5)) for s in (-1, 1)] + [(1, [[x + s * gap / 2 + 2, y - 3], [x + s * gap / 2 + 4, y + 3]]) for s in (-1, 1)]


def _sound(x: float, y: float, radii: tuple, half: float = 38, deg: float = 0, flat: float = 1.0) -> list:
    """Arcs of sound coming out of a bell that points along `deg`."""
    return [(2, _arc(x, y, r, r * flat, deg - half, deg + half, 3)) for r in radii]


def _legs(a: float, b: float, top: float, foot: float, stride: int) -> list:
    """Two legs from x = a and b: 0 standing, 1 and 2 the two strides, 3 tucked up in a jump."""
    out = []
    for i, x in enumerate((a, b)):
        fwd = {0: 0, 1: (-18, 20)[i], 2: (16, -14)[i], 3: (-12, 10)[i]}[stride]
        y = foot + (14 if stride in (1, 2) and i == (stride == 2) else 0) + (12 if stride == 3 else 0)
        out.append((1, [[x, top], [x + fwd * 0.6 + 4, (top + y) / 2], [x + fwd, y], [x + fwd + 13, y + (0 if stride != 3 else -6)]]))
    return out


def _toot(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, stride: int = 0, shut: bool = False, loud: tuple = (), valves: bool = True) -> list:
    """The little horn: a trumpet on two legs, its bell for a mouth, facing right. Legs stay under it when it tips back to blow."""
    body = [(0, [[-92, 6], [-92, 30], [-84, 21], [12, 24], [44, 36], [72, 60]]), (0, [[-92, 6], [-84, 15], [12, 10], [44, 0], [72, -24]]), (0, _arc(72, 18, 13, 42, 90, 450, 9)),
            (1, [[-54, 14], [-58, -14], [-44, -24], [18, -24], [24, 8]])]
    if valves:
        body += [(1, [[v, 23], [v, 40]]) for v in (-48, -34, -20)]
    body += _eyes(16, 42, 10, shut) + _sound(74, 18, loud)
    return _all(_all(body, turn=turn, dy=6 if stride == 3 else 0) + _legs(-32, 4, -20, -72, stride), scale=s, dx=x, dy=y)


def _mini(x: float, y: float, s: float, turn: float, role: int = 0, wide: float = 32) -> tuple:
    """A horn in seven points, bell to the right of (x, y)."""
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = ((0, 0), (72, wide * 0.3), (100, wide), (94, 0), (100, -wide), (72, -wide * 0.3), (0, 0))
    return role, [[x + s * (px * c - py * n), y + s * (px * n + py * c)] for px, py in pts]


def _little(k: int = 0) -> list:
    """The little horn: 0 listening, 1 and 2 walking, 3 blowing, 4 blowing with all it has, 5 a jump for joy."""
    k %= 6
    return (_toot(4, 8), _toot(4, 8, turn=5, stride=1), _toot(4, 8, turn=-5, stride=2), _toot(-14, 0, 0.88, 14, loud=(26, 42, 58)), _toot(-20, -4, 0.8, 24, 3, True, (28, 48, 68, 88)),
            _toot(-8, 12, 0.9, 30, 3, False, (26, 44)) + [(1, [[x, -84], [x + 22, -84]]) for x in (-44, -6)])[k]


def _streetlamp(k: int = 0) -> list:
    """The little horn under a street lamp: 0 asleep, 1 one eye on the world: awake and up."""
    k %= 2
    out = [(1, [[72, -92], [72, 66], [60, 84], [40, 84]]), (1, [[24, 70], [32, 88], [48, 88], [56, 70], [24, 70]]), (1, [[-100, -92], [100, -92]]), (2, [[24, 60], [4, 22]]), (2, [[40, 58], [40, 26]])]
    if k:
        return out[:-1] + _toot(-30, -34, 0.68, 8, 0)
    return out + _all(_toot(0, 0, 0.62, 0, 0, True)[:-2], turn=-14, dx=-34, dy=-66) + [(2, [[x, y + r], [x + r, y + r], [x, y], [x + r, y]]) for x, y, r in ((-52, -18, 13), (-72, 10, 17), (-92, 44, 21))]


def _staff(k: int = 0) -> list:
    """The horns' tune written out: 0 its first bar, five notes; 1 its second, six."""
    out = [(1, [[-100, y], [100, y]]) for y in (-48, -24, 0, 24, 48)]
    for b, p in ((b - 4 * (k % 2), p) for b, p in RIFF if (b >= 4) == bool(k % 2)):
        x, y = -86 + 48 * b, -54 + 8.5 * p
        out.append((0, [[x + 11, y + 40], [x + 11, y], *_arc(x, y, 11, 10, 0, 360, 6)[1:]]))
    return out


def _snare(k: int = 0) -> list:
    """A snare drum with its own two sticks, marching: left stick down, right stick down."""
    k %= 2
    out = [(0, _arc(0, 14, 62, 17, 0, 360, 12)), (0, [[-62, 14], [-62, -40]]), (0, [[62, 14], [62, -40]]), (0, _arc(0, -40, 62, 17, 180, 360, 7)), (1, [[-62, 8], [-42, -52], [-20, -4], [0, -57], [20, -4], [42, -52], [62, 8]])]
    for s, down in ((-1, k == 0), (1, k == 1)):
        tip = (s * 18, 18) if down else (s * 24, 52)
        out += [(2, [[s * 92, tip[1] + 34], [tip[0], tip[1]]]), (2, _arc(tip[0], tip[1], 6, 6, 0, 360, 4))]
        if down:
            out += [(2, _ray(tip[0], 20, d, 18, 34)) for d in (60, 120)]
    return out + _legs(-30, 24, -56, -94, 1 + k)


def _houses(k: int = 0) -> list:
    """A row of houses at night: 0 one light on, 1 everybody up at the window."""
    k %= 2
    out = [(0, [[-100, -92], [-100, 20], [-66, 56], [-32, 20], [-32, 44], [32, 44], [32, 6], [66, 42], [100, 6], [100, -92], [-100, -92]]), (0, [[-32, 20], [-32, -92]]), (0, [[32, 6], [32, -92]]), (0, [[-10, -92], [-10, -58], [10, -58], [10, -92]])]
    for i, (x, y) in enumerate(((-66, 4), (0, 16), (66, -10), (-66, -48), (66, -56))):
        if k or i == 1:
            out += [(2, _rect(15, 14, x, y))] + ([(1, _arc(x, y - 5, 8, 9, 0, 360, 5))] if i % 2 == 0 or not k else [(2, [[x, y - 14], [x, y + 14]])])
    return out


def _bulbhorn(k: int = 0) -> list:
    """A bicycle's horn with a rubber bulb: 0 round, 1 squeezed."""
    k %= 2
    bulb = [(1, _arc(-70, -8, 28, 28, 0, 360, 10))] if not k else [(1, [[-42, -8], [-54, 6], [-70, -2], [-88, 14], [-98, 2], [-98, -18], [-88, -30], [-70, -14], [-54, -22], [-42, -8]])]
    tube = [(0, [[-42, -8], [-14, -8], [4, -22], [2, -46], [-22, -52], [-34, -34], [-20, -14], [14, 0], [34, 16], [54, 50]]), (0, [[-20, -14], [22, -12], [44, -14], [66, -34]]), (0, _arc(62, 8, 15, 44, 90, 450, 10))]
    if not k:
        return bulb + tube + [(1, [[-14, -52], [-14, -84]]), (1, [[-60, -84], [60, -84]])]
    return _all(bulb + tube + _sound(64, 8, (28, 44, 60), 44), scale=0.88, dx=-12)


def _gramophone(k: int = 0) -> list:
    """An old gramophone, its big horn open: 0 waiting, 1 playing."""
    k %= 2
    out = [(1, _rect(62, 20, -18, -68)), (1, _arc(-22, -40, 46, 10, 0, 360, 10)), (0, [[-60, -44], [-66, -4], [-40, 14], [-8, 22], [22, 58]]), (0, [[-60, -30], [-48, -14], [-24, -2], [24, -2], [72, 0]]),
           (0, [[22, 58], [34, 84], [56, 76], [78, 64], [84, 38], [90, 14], [72, 0], [46, 4], [30, 18], [20, 38], [22, 58]]), (0, [[52, 40], [34, 84]]), (0, [[52, 40], [90, 14]]), (0, [[52, 40], [78, 64]]), (1, [[44, -66], [66, -66], [66, -50]])]
    return out + (_sound(54, 40, (56,), 34, 40) + [(2, [[x, y], [x, y + 26], [x + 12, y + 20]]) for x, y in ((-40, 44), (-78, 30))] if k else [])


def _trombone(k: int = 0) -> list:
    """A trombone on two legs: 0 the slide pulled in, 1 let right out."""
    k %= 2
    x = (28, 96)[k]
    out = [(0, [[-84, 34], [-84, 26], [16, 26], [40, 18], [58, -2]]), (0, [[-84, 34], [16, 40], [40, 50], [58, 74]]), (0, _arc(58, 36, 11, 38, 90, 450, 9)), (0, [[-84, 30], [-98, 18], [-96, -2], [-80, -8], [-60, -8]]),
           (1, [[-60, -8], [x, -8], [x + 6, -16], [x, -24], [-60, -24], [-60, -8]]), (1, [[-34, -8], [-34, -24]]), (1, [[x - 16, -8], [x - 16, -24]])]
    return out + _eyes(0, 54, 11) + _legs(-52, -16, -24, -84, 1 + k) + (_sound(58, 36, (24, 40), 40) if k else [])


def _frenchhorn(k: int = 0) -> list:
    """A French horn on two legs, its coil for a face, rolling along: tipped back, tipped forward."""
    k %= 2
    out = [(0, _arc(-14, 16, 56, 56, -40, 290, 12)), (0, _arc(-14, 16, 41, 41, 0, 360, 8)), (0, [[29, -20], [44, -26], [62, -18]]), (0, [[5, -37], [24, -50], [36, -72]]), (0, _arc(52, -45, 13, 31, 145, 505, 8)), (1, [[-54, 54], [-78, 80], [-86, 72]])]
    return _all(out + _eyes(-14, 24, 11, gap=30) + [(1, _arc(-14, 8, 16, 12, 200, 340, 3))], turn=(9, -9)[k]) + [(r, s[:3]) for r, s in _legs(-38, -8, -40, -92, 1 + k)] + (_sound(48, -36, (44,), 30, -22) if k else [])


def _sousaphone(k: int = 0) -> list:
    """A sousaphone on two legs, the biggest bell in the street: quiet, then blowing."""
    k %= 2
    out = [(0, _arc(-14, -26, 44, 44, 50, 350, 11)), (0, _arc(-14, -26, 30, 30, 0, 360, 7)), (0, [[14, 8], [6, 24], [-16, 32]]), (0, [[30, -20], [34, 10], [54, 24]]), (0, _arc(20, 54, 50, 36, -20, 340, 12)), (0, _arc(20, 52, 15, 10, 0, 360, 5))]
    return _all(out + _eyes(-14, -20, 9, bool(k), 25), turn=(6, -6)[k]) + [(r, s[:3]) for r, s in _legs(-34, 0, -66, -98, 1 + k)] + (_sound(24, 52, (64, 80), 34, 70, 0.72) if k else [])


def _band(k: int = 0) -> list:
    """The band in step, small to large, left foot, right foot."""
    k %= 2
    out = []
    for i, (x, foot, s) in enumerate(((-100, -78, 0.52), (-44, -78, 0.66), (26, -78, 0.8))):
        up = foot + 62 * s + (5 if (i + k) % 2 else -3)
        out += [_mini(x, up, s, 12), (1, [[x + 14 * s, up], [x + 14 * s, up - 26 * s], [x + 54 * s, up - 22 * s], [x + 56 * s, up + 6 * s]])]
        for j, dx in enumerate((22, 46)):
            f = (9 if (i + j + k) % 2 else -8) * s
            out.append((1, [[x + dx * s, up - 25 * s], [x + dx * s + f, foot], [x + dx * s + f + 10 * s, foot]]))
    return _all(out, scale=1.0, dy=34) + [(2, [[-104, -56], [104, -56]])]


def _fanfare(k: int = 0) -> list:
    """The motif: horns raised all together. 0 three with banners, 1 six in a ring, 2 eight, bells outward."""
    k %= 3
    if k == 0:
        out = []
        for i, y in enumerate((36, -20, -76)):
            x, c, n = -96 + 12 * i, math.cos(math.radians(16)), math.sin(math.radians(16))
            at = lambda u, v=0: [x + u * c, y + u * n + v]                           # noqa: B023, E731
            out += [_mini(x, y, 1.5, 16, 0, 20), (2, [at(18, -4), at(18, -38), at(46, -27), at(74, -38), at(74, -4)]), (1, _arc(*at(150), 24, 30, -26, 58, 3))]
        return _all(out, scale=0.94)
    n = (6, 8)[k - 1]
    ring = [_mini(20 * math.cos(2 * math.pi * i / n), 20 * math.sin(2 * math.pi * i / n), 0.8, 360 * i / n, i % 2 if k == 1 else 0) for i in range(n)]
    return ring + ([(2, _arc(0, 0, 14, 14, 0, 360, 6))] if k == 1 else [])


def _pier(k: int = 0) -> list:
    """The end of a pier: 0 the little horn looks out, 1 it blows."""
    k %= 2
    sea = [(0, [[-100 + 25 * i, -76 + (7 if (i + k) % 2 else -5)] for i in range(9)])]
    deck = [(1, [[-104, -36], [6, -36], [6, -44], [-104, -44]]), *[(1, [[x, -44], [x, -84]]) for x in (-84, -44, -4)]]
    horn = [(2 if r == 0 else 1, s[:3] if len(s) == 4 else s) for r, s in _toot(-44, 6, 0.64, 16 * k, 0, True, (), False)]
    return sea + deck + horn + ([(1, _arc(8, 26, r, r, -30, 50, 3)) for r in (28, 48, 70)] if k else [(1, _arc(66, 62, 17, 17, 60, 300, 6) + _arc(73, 62, 11, 14, 290, 70, 4))])


def _lighthouse(k: int = 0) -> list:
    """A lighthouse on its rock, the light out to the right, then to the left."""
    s = (1, -1)[k % 2]
    return [(1, [[-22, -62], [-14, 36], [14, 36], [22, -62]]), (0, [[-20, -30], [20, -14]]), (0, [[-17, 0], [17, 16]]), (1, _rect(11, 11, 0, 48)), (1, [[-15, 60], [0, 78], [15, 60], [-15, 60]]), (1, [[-22, 36], [22, 36]]),
            (2, [[s * 16, 52], [s * 104, 88]]), (2, [[s * 16, 46], [s * 104, 14]]), (2, [[s * 20, 49], [s * 100, 50]]), (0, [[-60, -92], [-46, -66], [-22, -62], [22, -62], [50, -70], [64, -92]]), (0, [[-104, -84], [-88, -92], [-72, -84]]), (0, [[74, -84], [88, -92], [104, -84]])]


def _foghorn(k: int = 0) -> list:
    """The old foghorn on its rocks: 0 asleep, 1 it answers."""
    k %= 2
    horn = [(2, [[-66, 0], [-66, 30], [-30, 28], [6, 40], [36, 72]]), (2, [[-66, 0], [-30, 2], [6, -12], [36, -44]]), (2, _arc(36, 14, 18, 58, 90, 450, 11)), (1, [[-54, 0], [-60, -50], [0, -50], [-8, -8]])]
    face = _eyes(-26, 44, 13, not k, 28)
    rock = [(0, [[-100, -92], [-84, -58], [-60, -50], [0, -50], [22, -64], [34, -92]]), (0, [[40, -80], [56, -90], [72, -80], [88, -90], [104, -80]])]
    return _all(horn + face, scale=0.96, turn=6 * k) + rock + ([(1, _arc(44, 14, r, r * 1.5, -34, 34, 5)) for r in (32, 46, 60)] if k else [])


def _steamer(k: int = 0) -> list:
    """A steamship: 0 coming in, 1 its whistle going."""
    k %= 2
    out = [(1, [[-92, -14], [-70, -58], [70, -58], [96, -8], [48, -14], [-92, -14]]), (1, [[-62, -14], [-62, 10], [44, 10], [44, -14]]), (2, [[-30, 10], [-24, 56], [2, 56], [8, 10]]), (2, [[-27, 34], [5, 34]]), (0, [[-100 + 20 * i, -72 + (8 if (i + k) % 2 else -6)] for i in range(11)]),
           *[(1, _arc(x, -34, 6, 6, 0, 360, 5)) for x in (-40, -8, 24)]]
    return out + ([(0, _arc(-12 - 16 * i, 70 + 9 * i, 12 + 3 * i, 9 + 2 * i, 0, 360, 6)) for i in range(3)] + [(2, _ray(-11, 60, d, 22, 44)) for d in (20, 50)] if k else [(0, _arc(-12, 70, 11, 9, 0, 360, 6))])


def _airhorn(k: int = 0) -> list:
    """An air horn: a can with a trumpet on top: 0 ready, 1 let off."""
    k %= 2
    out = [(1, [[-52, -92], [-52, 4], [-38, 20], [-4, 20], [10, 4], [10, -92], [-52, -92]]), (1, [[-52, -24], [10, -24]]), (1, [[-52, -62], [10, -62]]), (0, [[-34, 20], [-34, 40], [-42, 56], [0, 50], [28, 60], [54, 86]]), (0, [[-8, 20], [-8, 36], [28, 28], [54, 4]]),
           (0, _arc(54, 45, 12, 41, 90, 450, 9)), (0, [[-42, 56], [-58, 62 - 10 * k], [-60, 46 - 10 * k], [-34, 38]])]
    return _all(out, dx=-14) + (_sound(44, 45, (28, 44, 60), 40) if k else [(2, _arc(-35, -43, 9, 12, 0, 360, 6))])


def _car(k: int = 0) -> list:
    """A little old car, head on: 0 lights on, 1 honking."""
    k %= 2
    out = [(0, [[-46, 22], [-34, 68], [34, 68], [46, 22]]), (0, [[-80, -56], [-86, -6], [-70, 22], [70, 22], [86, -6], [80, -56], [-80, -56]]), *[(1, _arc(s * 58, -8, 17, 17, 0, 360, 9)) for s in (-1, 1)], (1, [[-30, 6], [-24, -34], [24, -34], [30, 6], [-30, 6]]), *[(1, [[x, 6], [x * 0.8, -34]]) for x in (-12, 12)],
           *[(0, [[s * 74, -56], [s * 74, -78], [s * 48, -78], [s * 48, -56]]) for s in (-1, 1)]]
    return out + ([(2, _arc(0, 30, r, r * 0.8, 50, 130, 4)) for r in (60, 78)] + [(2, _ray(s * 58, -8, d, 24, 46)) for s in (-1, 1) for d in ((90 - s * 70), (90 - s * 110))] if k else [(2, _ray(s * 58, -8, 90 - s * d, 22, 44)) for s in (-1, 1) for d in (70, 100, 130)])


def _plenty(k: int = 0) -> list:
    """A horn of plenty on its side: fruit in its mouth, then fruit everywhere."""
    out = [(0, [[24, 44], [-20, 40], [-58, 24], [-84, 34], [-98, 62], [-92, 30], [-80, -4], [-48, -30], [-10, -44], [24, -48]]), (0, _arc(24, -2, 15, 46, 90, 450, 9)), (0, [[-22, 40], [-12, -4], [-16, -42]]), (0, [[-56, 24], [-46, -4], [-50, -28]])]
    fruit = [(46, 14, 15), (48, -26, 17), (72, -42, 14)] + ([(78, -6, 13), (74, 30, 11), (92, 54, 8)] if k % 2 else [])
    return out + [(1 + i % 2, _arc(x, y, r, r, 0, 360, 5)) for i, (x, y, r) in enumerate(fruit)] + [(1, [[x, y + r], [x + 5, y + r + 9]]) for x, y, r in fruit[:3]]


def _alphorn(k: int = 0) -> list:
    """A very long horn on a mountain top; on the second step the next mountain has heard it."""
    out = [(1, [[-104, -14], [-66, 44], [-40, 6], [4, 82], [40, 18], [62, 44], [100, -14]]), (1, [[-12, 54], [0, 44], [10, 56], [20, 46]]), (0, [[-94, -30], [-94, -22], [0, -62], [26, -64], [46, -48], [58, -26]]), (0, [[-94, -30], [-2, -74], [34, -80], [62, -66], [82, -48]]), (0, _arc(70, -37, 17, 9, 45, 405, 7))]
    return _all(out, scale=0.92, dx=-10) + _sound(50, -30, (30, 44, 58) if k % 2 else (30,), 32, 42)


def _cat(k: int = 0) -> list:
    """The cat next door: 0 asleep, 1 awake, both paws over its ears."""
    k %= 2
    head = [[-30, -52], [-66, -26], [-72, 8], [-62, 36], [-58, 78], [-28, 54], [28, 54], [58, 78], [62, 36], [72, 8], [66, -26], [30, -52], [-30, -52]]
    out = [(0, head), (1, [[-8, -6], [8, -6], [0, -16], [-8, -6]]), (1, [[-18, -28], [-6, -30], [0, -16], [6, -30], [18, -28]]), *[(1, [[s * 34, -14 + d], [s * 88, -10 + 3 * d]]) for s in (-1, 1) for d in (-5, 5)]]
    if not k:
        return out + [(1, _arc(s * 32, 16, 15, 9, 200, 340, 4)) for s in (-1, 1)] + [(2, [[78, 62], [96, 62], [78, 40], [96, 40]])]
    return out + [(1, _arc(s * 30, 14, 15, 17, 0, 360, 7)) for s in (-1, 1)] + [(1, [[s * 30, 8], [s * 30, 20]]) for s in (-1, 1)] + \
        [(2, [[s * 78, -58], [s * 92, 10], [s * 86, 60], [s * 66, 76], [s * 46, 66], [s * 48, 42], [s * 66, 34]]) for s in (-1, 1)]


MINE = {"little_horn": (_little, 6, {11: 150}, "a trumpet on two legs: listening, walking, blowing, jumping", 3, {"music", "character"}),
        "lamp_horn": (_streetlamp, 2, {11: 110}, "a small horn asleep under a street lamp, then awake", 1, {"music", "night"}),
        "horn_tune": (_staff, 2, {11: 130}, "a horn riff written on a staff", 2, {"music"}),
        "marching_snare": (_snare, 2, {8: 160}, "a snare drum marching, its sticks going", 4, {"music", "dance"}),
        "waking_street": (_houses, 2, {11: 120}, "a row of houses, one light on and then all", 2, {"night", "city"}),
        "bulb_horn": (_bulbhorn, 2, {11: 160}, "a bicycle horn with a rubber bulb, squeezed", 3, {"music", "playful"}),
        "old_gramophone": (_gramophone, 2, {8: 160}, "a gramophone and its horn", 2, {"music"}),
        "walking_trombone": (_trombone, 2, {11: 170}, "a trombone on legs, its slide in and out", 4, {"music", "character"}),
        "rolling_french_horn": (_frenchhorn, 2, {11: 160}, "a French horn on legs, its coil for a face", 3, {"music", "character"}),
        "sousaphone_walk": (_sousaphone, 2, {8: 165}, "a sousaphone on legs", 4, {"music", "character"}),
        "horn_band": (_band, 2, {11: 140}, "four horns marching in step, small to large", 4, {"music", "dance"}),
        "raised_horns": (_fanfare, 3, {8: 170}, "horns raised together: three, six, eight", 5, {"music", "party"}),
        "pier_horn": (_pier, 2, {11: 120}, "a small horn at the end of a pier", 1, {"sea", "story"}),
        "rock_light": (_lighthouse, 2, {11: 110}, "a lighthouse, its light one way and the other", 2, {"sea", "night"}),
        "old_foghorn": (_foghorn, 2, {11: 150}, "an old foghorn asleep on the rocks, then sounding", 3, {"sea", "music"}),
        "whistling_steamer": (_steamer, 2, {11: 130}, "a steamship, its whistle going", 3, {"sea", "travel"}),
        "air_horn_can": (_airhorn, 2, {11: 170}, "an air horn, let off", 5, {"music", "party"}),
        "honking_car": (_car, 2, {11: 170}, "a little old car head on, honking", 3, {"city", "playful"}),
        "horn_of_plenty": (_plenty, 2, {11: 150}, "a horn of plenty, then fruit everywhere", 3, {"food", "party"}),
        "mountain_alphorn": (_alphorn, 2, {11: 140}, "an alphorn on a mountain", 3, {"music", "nature"}),
        "neighbour_cat": (_cat, 2, {11: 150}, "a cat asleep, then with its paws over its ears", 2, {"animal", "playful"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, every other letter hopping, as if on its way down the street ------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def hopping(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, hop: float = 0.1, grow: float = 1.0) -> list[list[int]]:
    """A line of type, every other letter up a little; with `grow`, the last letter is that many times the first one's size."""
    glyphs = [g for g in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)]
    n, placed, at = len(glyphs), [], 0.0
    for i, g in enumerate(glyphs):
        k = 1 + (grow - 1) * i / max(1, n - 1)
        if not g:
            at += 0.55 * height * k
            continue
        lo, hi = min(p[0] for s in g for p in s), max(p[0] for s in g for p in s)
        lift = hop * height * k * (0.5 if i % 2 else -0.5)
        placed.append([[[at + (p[0] - lo) * k, p[1] * k + lift] for p in s] for s in g])
        at += (hi - lo) * k + 0.24 * height * k
    total = max(p[0] for g in placed for s in g for p in s)
    sx = 2 * width / total
    out = []
    for i, g in enumerate(placed):
        out += _lines([[[(p[0] - total / 2) * sx + x, p[1] + y] for p in s] for s in g], colors[i % len(colors)])
    return m.hard_fit(out, budget)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str, str]:
    """The title, another way each time: (points, motion, how, the words)."""
    if k == 0:          # blown out of the little horn, a letter bigger than the last
        horn = icons.render(_toot(0, 0, 1, 10, 0, False, (), False), BRASS, 112, -224, -56)
        return horn + hopping(WORD, ("white", "red"), 92, 220, room - len(horn), 112, 30, 0.1, 2.9), {11: 120}, "blown out of the little horn, each letter bigger", WORD
    if k == 1:          # on the skin of the bass drum
        rim = _lines([_arc(0, 0, 322, 300, 0, 360, 20)] + [_ray(0, 0, d, 262, 300) for d in range(30, 360, 60)], "red")
        return hopping("FOR", ("yellow",), 84, 88, 40, 0, 120, 0.12) + hopping(YEAR, ("white",), 170, 218, room - 40 - len(rim), 0, -60, 0.08) + rim, {11: 118}, "on the skin of the big drum", f"FOR {YEAR}"
    if k == 2:          # hung on a banner between two raised horns
        poles = [[[x, -320], [x, 214], [x - 30, 314], [x + 30, 314], [x, 214]] for x in (-304, 304)]
        cloth = [[-304, 204], [304, 204], [304, -140], [150, -100], [0, -140], [-150, -100], [-304, -140]]
        frame = _lines(poles, "yellow") + _lines([cloth], "red")
        return hopping(WORD, ("white",), 120, 250, 60, 0, 116, 0.08) + hopping(f"FOR {YEAR}", ("white",), 92, 250, room - 60 - len(frame), 0, -28, 0.08) + frame, {11: 115}, "on a banner between two raised horns", f"{WORD} FOR {YEAR}"
    rays = [r for d in (48, 66, 84, 96, 114, 132) for r in (_ray(0, 0, d, 232, 325), _ray(0, 0, -d, 232, 325))]      # the peak
    return hopping(WORD, SIX, 230, 320, room - len(rays) * 2, 0, 0, 0.14) + _lines(rays[::2], "yellow") + _lines(rays[1::2], "purple"), {11: 125}, "in every colour, rays above and below", WORD


def the_year(year: str, blast: int, room: int) -> list[list[int]]:
    """A year on the counter over the clock tower's door, a longer blast either side of it each time round."""
    boxes = _lines([_rect(68, 118, x, 0) for x in (-228, -76, 76, 228)], "white")
    arcs = _lines([_arc(0, s * 70, 90 + 48 * i, 78 + 44 * i, 90 * s - 48, 90 * s + 48, 4) for i in range(1, blast + 1) for s in (-1, 1)], "red")
    out = []
    for i, ch in enumerate(year):
        out += hopping(ch, ("yellow",), 150, 38, 30, -228 + 152 * i, 0, 0)
    return m.hard_fit(out, room - len(boxes) - len(arcs)) + boxes + arcs


# --- the lists: the projector plays the horns' tune and the break itself --------------------------------------------------------------------------

TRI_RING, FUNNEL, EIGHT_RINGS = 43, 41, 35     # in the arcs group: a ring of little triangles, a funnel of coils, eight small rings


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    marks = [*onsets, beats]
    edges = [round(10 * b * BEAT) for b in marks]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def hits(n: float, beat: float, beats: float, drums: bool = True) -> list[tuple[float, int, bool]]:
    """What is played from bar n + beat: [(beats after it, how high the horns are, is it a snare)]."""
    start = (4 if int(n) % 2 else 0) + beat
    horns = {(b - start) % 8: p for b, p in RIFF}
    marks = sorted({o for o in [(b - start) % 8 for b in ([*KICKS, *SNARES] if drums else []) + [b for b, _ in RIFF]] if o < beats - 0.05})
    if not marks or marks[0] > 0.05:
        marks = [0.0, *marks]
    high = min(horns.items(), key=lambda h: (-h[0]) % 8)[1]
    out = []
    for o in marks:
        high = next((p for b, p in horns.items() if abs(b - o) < 0.05), high)
        out.append((o, high, drums and any(abs((o + start) % 8 - s) < 0.05 for s in SNARES)))
    return out


def tilt(p: int) -> int:
    """A note's height as a fixed angle: the lowest lies on its side, the highest points straight up."""
    return 32 + round(32 * p / 12)


def flares(a, b, k):
    """Bells thrown open, each as high as its note."""
    return (lambda i, p: m.spec((m.HOURGLASS, m.TREFOIL, m.VEE, m.WEDGES)[(i + k) % 4], color=(a, a, b)[i % 3], rotate=tilt(p), size=max(0, 70 - 6 * p), hmove=(238, 222)[i % 2], vmove=(0, 232)[i % 2], zoom=190)), lambda i, p: m.spec(m.STAR12, color=b, rotate=244, zoom=205)


def rims(a, b, k):
    """The rims of bells, big for the low notes and small for the high ones."""
    return (lambda i, p: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=12 * p, rotate=222, hmove=(238, 217)[i % 2], vmove=(217, 238)[i % 2])), lambda i, p: m.spec(m.SAW_RING, "arcs", color=b, rotate=246, zoom=205)


def slides(a, b, k):
    """The trombone's slide, run in and out."""
    return (lambda i, p: m.spec((m.RAILS, m.STAIRS, m.BARS)[(i + k) % 3], color=(a, b)[i % 2], rotate=tilt(p), hmove=(248, 238)[i % 2], vmove=(0, 240)[i % 2])), lambda i, p: m.spec(m.X, color=b, rotate=246, zoom=205)


def valves(a, b, k):
    """Valves going down and up, a finger a note."""
    return (lambda i, p: m.spec((m.BARS, m.SIDES, m.RAILS)[(i + k) % 3], color=a, size=max(0, 100 - 9 * p), vmove=(248, 236)[i % 2], hmove=(0, 230)[i % 2])), lambda i, p: m.spec(m.WEDGES, color=b, rotate=244, zoom=205)


def coils(a, b, k):
    """Round and round the tubing."""
    return (lambda i, p: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, size=5 * p, rotate=(248, 172)[i % 2], hmove=(0, 230)[i % 2], zoom=195)), lambda i, p: m.spec(m.SUN, "arcs", color=b, rotate=246)


def bunting(a, b, k):
    """Little flags strung across the street."""
    return (lambda i, p: m.spec(*((TRI_RING, "arcs"), (m.ZIGZAG, "lines"), (m.TRIANGLE, "lines"))[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(240, 168)[i % 2], hmove=(236, 0)[i % 2], size=(0, 30)[i % 2])), lambda i, p: m.spec(m.STAR8, color=b, rotate=248, zoom=200)


def lamplight(a, b, k):
    """Street lamps going by."""
    return (lambda i, p: m.spec((m.FAN5, m.Y3, m.HOURGLASS)[(i + k) % 3], color=a, rotate=(tilt(p), 236)[i % 2], hmove=(242, 226)[i % 2], zoom=(0, 200)[i % 2])), lambda i, p: m.spec(m.CROSS, color=b, rotate=246, zoom=205)


def ripples(a, b, k):
    """Rings on black water, one a drum."""
    return (lambda i, p: m.spec((EIGHT_RINGS, m.ARCHES, m.DASH_RING, m.RING)[(i + k) % 4], "arcs", color=a, size=(20, 0, 90, 50)[i % 4], rotate=(170, 64, 200, 0)[(i + k) % 4], vmove=(222, 236)[i % 2], hmove=(0, 210)[i % 2])), lambda i, p: m.spec(m.WAVY_RING, "arcs", color=b, rotate=226, zoom=190)


def swell(a, b, k):
    """The sea, standing up and lying down."""
    return (lambda i, p: m.spec(*((m.SINE, "arcs"), (m.RAILS, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=a, vmove=(242, 230)[i % 2], wave=(0, 180)[i % 2], rotate=(64, 58)[i % 2])), lambda i, p: m.spec(m.LINE, color=b, rotate=228, vmove=222)


def footsteps(a, b, k):
    """Everybody in step: left, right, left, right."""
    return (lambda i, p: m.spec((m.STAIRS, m.DIAG, m.HOURGLASS, m.BOX)[(i + k) % 4], color=(a, b)[i % 2], rotate=(56, 8)[i % 2], hmove=(246, 232)[i % 2], vflip=(0, 205)[i % 2])), lambda i, p: m.spec(m.CROSS, color=b, rotate=250, zoom=200)


def confetti(a, b, k):
    """Paper in the air."""
    return (lambda i, p: m.spec(*((m.SHARDS, "lines"), (m.BLADES, "lines"), (m.PETALS, "arcs"), (m.TREFOIL, "lines"))[(i + k) % 4], color=a, rotate=(250, 172)[i % 2], hmove=(0, 232)[i % 2], vmove=(236, 0)[i % 2], zoom=195)), lambda i, p: m.spec(m.STAR12, color=b, rotate=248)


def funnels(a, b, k):
    """Sound piling up in the throat of a horn and bursting out of it."""
    return (lambda i, p: m.spec((FUNNEL, m.SPIRAL, m.RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(tilt(p), 246, 0)[(i + k) % 3], size=(0, 60, 9 * p)[(i + k) % 3], hmove=(236, 0)[i % 2], zoom=205)), lambda i, p: m.spec(m.SAW_RING, "arcs", color=b, rotate=248)


LISTS = {f.__name__: f for f in (flares, rims, slides, valves, coils, bunting, lamplight, ripples, swell, footsteps, confetti, funnels)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 280, 336)
    if frame == "corners":
        return points + m.segs([((s * 336, t * 336), (s * 226, t * 226)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed, self.rainbow = [], False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, look: str = "", text: str | None = None, least: float = 0.72):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, size: float = 290, motion_: dict | None = None, frame: str = ""):
        """A picture on its moment."""
        how = {"each": True} if self.rainbow else {}
        self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), dict(motion_ or icons.ICONS[name].motion), f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list, {GAP - (at - seconds - last.at):.2f} s short)")
            return
        self._add(cue, scenes=scenes, look=look)

    def tune(self, name: str, n: float, beat: float, beats: float, a: int, b: int, k: int) -> list[Scene]:
        """One of LISTS, played on the horns' notes and the drums."""
        horn, snare = LISTS[name](a, b, k)
        found = hits(n, beat, beats)
        scenes = struck(tuple(o for o, _, _ in found), [snare(i, p) if crack else horn(i, p) for i, (_, p, crack) in enumerate(found)], beats)
        return _coloured(scenes, k) if self.rainbow else scenes

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 4, k: int = 0, what: str | None = None):
        self.play(n, beat, self.tune(name, n, beat, beats, a, b, k), what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def drop(self, n: int, name: str, a: int, b: int, what: str, beats: float = 4, k: int = 0):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        scenes = self.tune(name, n, 0, beats, a, b, k)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look=f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int):
        points, motion_, how, text = the_title(k, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, f"title:{k}", text)

    def year(self, n: float, beat: float, year: str, blast: int):
        self.pic(n, beat, f"The counter turns over: {year}", the_year(year, blast, self.room(bar(n, beat))), {11: 112 + 8 * blast}, "year", year)


W, R, Y, C, B = m.WHITE, m.RED, m.GOLD, m.CYAN, m.BLUE


def _alone(s: Score) -> None:
    """Bars 0-7: the horns' tune on its own, a flare a note; then who is playing it. Gold in the dark."""
    s.dark(-1.6, "dark")
    horn, _ = LISTS["flares"](Y, W, 0)
    notes = hits(0, 0, 8, drums=False)
    marks, specs = [], []
    for i, (o, p, _) in enumerate(notes):               # each stab, then the dark behind it where the tune leaves a hole
        marks.append(o)
        specs.append(horn(i, p))
        gap = (notes[i + 1][0] if i + 1 < len(notes) else 8) - o
        if gap >= 1:
            marks.append(o + min(0.9, gap - 0.3))
            specs.append(m.OFF)
    s.play(0, 0, struck(tuple(marks), specs, 8), "The horns alone: a flare a note, as high as the note", "list:flares")
    s.icon(2, 0, "lamp_horn", 0, BRASS, "A small horn, asleep under a street lamp", 285, {11: 105})
    s.icon(3, 2.6, "lamp_horn", 1, BRASS, "Somebody called. It wakes", 285, {11: 150})
    s.icon(4, 2, "horn_tune", 0, BRASS, "The tune, written down", 300, {11: 135})
    s.icon(5, 1.5, "horn_tune", 1, BRASS, "And the way it answers itself", 300, {11: 165})
    s.icon(6, 2, "little_horn", 0, BRASS, "The little horn listens", 280, {8: 150})


def _out(s: Score) -> None:
    """Bars 8-23: the break comes in. Down the street, asking at every door; gold and red."""
    s.drop(8, "lamplight", Y, W, "DROP: the break: street lamps going by", 4)
    s.icon(9, 0.5, "marching_snare", 0, HOT, "A drum marches past", 290, {8: 175}, "posts")
    s.beams(10, 0, "slides", Y, R, 6, 0)
    s.icon(11, 2.6, "little_horn", 3, BRASS, "The little horn calls after it", 305, {8: 160, 11: 190})
    s.icon(12, 2.6, "waking_street", 1, BRASS, "Every light in the row goes on", 300, {11: 150})
    s.beams(13, 2, "valves", R, W, 4, 0)
    s.icon(14, 2.5, "bulb_horn", 1, HOT, "A bicycle's horn, squeezed", 300, {8: 165, 11: 190}, "posts")
    s.icon(15, 2.6, "old_gramophone", 1, BRASS, "A gramophone in a window", 300, {8: 165})
    s.beams(16, 2, "coils", Y, R, 4, 0)
    s.title(17, 2.5, 0)
    s.beams(19, 0, "bunting", R, W, 3, 0)
    s.icon(19, 3, "little_horn", 1, BRASS, "It hears something. It runs", 295, {8: 160, 11: 170}, "corners")
    s.icon(20, 2, "little_horn", 2, BRASS, "The other foot", 295, {8: 172, 11: 190}, "corners")
    s.beams(21, 1.5, "footsteps", Y, W, 2.5, 0)
    s.play(22, 0, G.riser(lambda i: m.spec((m.RAILS, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(W, Y)[i % 2], rotate=(64 - 7 * i) % 65, zoom=205, hmove=(230, 0)[i % 2]), 5, 0.3, 0.1), "RISER: one long note: two sheets of light, shaking themselves into a star", "riser")


def _band_arrives(s: Score) -> None:
    """Bars 24-39: drop 1. The bass takes up the horns' tune, and the band comes round the corner."""
    s.drop(24, "flares", Y, R, "DROP 1: the bass and the horns together", 4)
    s.icon(25, 0.5, "raised_horns", 0, ("yellow", "white", "red"), "FANFARE: three horns, with pennants", 300, {8: 185}, "corners")
    s.beams(26, 0, "slides", R, Y, 4, 1)
    s.icon(27, 0.5, "walking_trombone", 0, BRASS, "A trombone, its slide pulled in", 300, {8: 172, 11: 170})
    s.icon(27, 3.5, "walking_trombone", 1, BRASS, "And let right out", 305, {8: 165, 11: 215})
    s.beams(28, 3, "rims", Y, W, 4, 0)
    s.icon(29, 3, "rolling_french_horn", 0, HOT, "A French horn comes rolling", 300, {8: 175})
    s.icon(30, 3, "rolling_french_horn", 1, HOT, "Round it goes", 300, {6: 215})
    s.icon(31, 2.6, "little_horn", 3, BRASS, "The little horn calls, and this time it is not alone", 310, {8: 168, 11: 200}, "corners")
    s.beams(32, 2.5, "coils", R, W, 3.5, 1)
    s.icon(33, 2, "sousaphone_walk", 0, BRASS, "A sousaphone, the biggest in the street", 300, {8: 180}, "posts")
    s.icon(34, 1.5, "sousaphone_walk", 1, BRASS, "It blows", 300, {8: 170, 11: 200}, "posts")
    s.beams(35, 1, "valves", Y, R, 4, 1)
    s.logo(36, 1, "knot_target", ("yellow", "white", "red"), {8: 190})
    s.beams(37, 0.5, "footsteps", R, Y, 3.5, 1)
    s.icon(38, 0, "horn_band", 0, BRASS, "The band in step, and the little horn in front", 320, {8: 160, 11: 200})
    s.icon(39, 0, "horn_band", 1, BRASS, "The other foot", 320, {8: 172, 11: 215})


def _fog(s: Score) -> None:
    """Bars 40-47: only the break, and a voice a long way off. HAZE ONLY: the band has marched into the fog."""
    s.haze(40, 0.5, "rolling_swell", ("cyan", "white"), "fog rolls in over the street")
    s.haze(41, 0, "light_sheet_sweep", ("white",), "one sheet of light goes through it", {10: 190})
    s.pic(41, 2.5, "Haze: a ship's lamp, there and gone", m.segs([((-335, 200), (335, 60)), ((-335, 60), (335, 200))], "cyan"), {7: 200}, "haze:ship_lamp")
    s.haze(42, 1, "searchlights", ("cyan", "white"), "two beams feel their way across", {8: 190})
    s.haze(43, 0, "three_planes", ("cyan", "white"), "three planes of it, tilting", {8: 185})
    s.haze(44, 0, "fan_swing", ("white", "cyan"), "a fan opens and shuts, looking for the band", {8: 190})
    s.haze(45, 0, "scissor_planes", ("cyan", "white"), "blades of light, cutting it into slices", {7: 195})
    s.haze(46, 0, "beam_sweep", ("white", "cyan"), "a lighthouse, far out", {9: 200})
    s.pic(46, 2.6, "Haze: the way out: a gate of light", m.segs([((-250, -330), (-120, 330)), ((250, -330), (120, 330)), ((-335, -200), (335, -200))], "cyan"), {8: 195}, "haze:gate")


def _harbour(s: Score) -> None:
    """Bars 48-63: long chords, one every two bars, a picture on each. Sea colours; brass is the only gold in them."""
    s.icon(48, 0, "pier_horn", 0, SEA, "The end of a pier. The little horn, on its own", 300, {11: 115})
    s.beams(49, 0, "ripples", C, W, 4, 0)
    s.icon(50, 0, "rock_light", 0, SEA, "A lighthouse looks its way", 300, {8: 150})
    s.beams(51, 0, "swell", C, W, 4, 0)
    s.icon(52, 0, "pier_horn", 1, SEA, "It blows, out to sea", 300, {11: 160})
    s.beams(53, 0, "ripples", W, C, 4, 1)
    s.builtin(54)
    s.beams(55, 2, "swell", C, W, 2, 1)
    s.icon(56, 1, "old_foghorn", 0, SEA, "The old foghorn, asleep on its rocks", 300, {11: 110})
    s.icon(57, 0.5, "old_foghorn", 1, SEA, "It ANSWERS", 305, {11: 205})
    s.beams(58, 0, "funnels", C, W, 4, 0)
    s.icon(59, 0, "whistling_steamer", 1, SEA, "A ship joins in, whistle going", 300, {11: 160})
    s.beams(60, 0, "ripples", C, Y, 4, 2)
    s.icon(61, 0, "little_horn", 5, ("yellow", "white", "cyan"), "Somebody answered. The little horn jumps for joy", 300, {11: 200})
    s.builtin(62)


def _years(s: Score) -> None:
    """Bars 64-71: a kick on every beat, then on every half beat: the clock. The counter turns over once a bar."""
    for i, year in enumerate(("2024", "2025", "2026", "2027")):
        s.year(64 + i, 0, year, i)
    eighths = [m.spec((m.VLINE, m.CROSS, m.STAR8, m.STAR12)[i // 4], color=(Y, W, R)[i % 3], rotate=(64 - 8 * i) % 65, zoom=(0, 210)[i % 2], hmove=(228, 0)[i % 2], size=(0, 60)[i % 2]) for i in range(16)]
    s.play(68, 0, G.fit(eighths, 8), "RISER: the clock's hand on every half beat: one, four, eight, twelve", "riser")
    s.icon(70, 0, "little_horn", 4, BRASS, "Everything holds one note, and the little horn is holding it", 315, {8: 165, 11: 235}, "corners")


def _every_horn(s: Score) -> None:
    """Bars 72-87: drop 2. Every horn in town, one answering another."""
    s.drop(72, "funnels", R, W, "DROP 2: sound out of the throat of a horn", 4, 1)
    s.icon(73, 0.5, "raised_horns", 1, ("yellow", "white", "red"), "FANFARE: six horns in a ring", 300, {6: 215}, "corners")
    s.beams(74, 0, "bunting", Y, R, 4, 1)
    s.icon(75, 0, "air_horn_can", 0, HOT, "An air horn. Wait for it", 290, {8: 175})
    s.icon(75, 3, "air_horn_can", 1, HOT, "There it goes", 315, {8: 190})
    s.beams(76, 3, "flares", R, W, 4, 2)
    s.icon(77, 3, "honking_car", 1, BRASS, "A car, stuck behind the parade", 305, {8: 168, 11: 205})
    s.icon(79, 0, "mountain_alphorn", 0, BRASS, "A very long horn, on a mountain", 310, {8: 160, 11: 170})
    s.icon(80, 0, "mountain_alphorn", 1, BRASS, "The next mountain has heard it", 310, {8: 172, 11: 200})
    s.beams(81, 0, "slides", Y, W, 4, 2)
    s.logo(82, 0, "knot_hexagon", ("yellow", "red", "white"), {8: 190})
    s.beams(83, 0, "confetti", R, Y, 4, 0)
    s.icon(84, 0, "horn_of_plenty", 1, ("yellow", "red", "white"), "A horn of plenty, tipped over", 300, {8: 180})
    s.haze(85, 0, "scissor_planes", ("red", "white"), "two blades of light the length of the street", {8: 220})
    s.icon(86, 0, "neighbour_cat", 1, ("white", "yellow", "red"), "The cat next door has had enough", 285, {8: 170, 11: 215}, "posts")


def _parade(s: Score) -> None:
    """Bars 88-95: the parade goes past: who made this, and what it is called."""
    s.drop(88, "rims", W, R, "DROP: the drums turn the corner", 4, 1)
    bell = _lines([_arc(0, 0, 332, 206, 0, 360, 22), *[_arc(0, 0, 332, 206, d, d + 24, 2) for d in ()]], "yellow") + _lines([_ray(0, 0, d, 236, 300) for d in (60, 90, 120, 240, 270, 300)], "red")
    s.pic(89, 1, f"Credit: {MAKER}, on the bell of the sousaphone", hopping(MAKER, ("white",), 150, 252, 84, 0, 0, 0.1) + bell, {11: 118}, "credit", MAKER)
    s.beams(90, 2, "footsteps", Y, W, 4, 2)
    s.title(92, 0, 2)
    s.beams(93, 1, "bunting", W, R, 3, 2)
    s.logo(94, 0.6, "knot_halo", ("yellow", "white"), {8: 195})


def _finale(s: Score) -> None:
    """Bars 96-103: more voices on top, the loudest bars: PEAK, the only rainbow. It stops as the record does."""
    s.rainbow = True
    s.drop(96, "confetti", W, W, "DROP 3: every colour at once", 4, 0)
    s.icon(97, 0.6, "raised_horns", 2, SIX, "FANFARE: eight horns, a colour each, bells outward", 325, {6: 225})
    s.beams(98, 0, "flares", W, W, 4, 1)
    s.title(99, 0.6, 3)
    s.pic(100, 0, "Haze: a beam from every horn in the ring, all the way to the walls", m.radial(12, SIX, 335, 60), {6: 232}, "haze:ring_of_beams")
    s.logo(101, 0, "knot_rainbow", SIX[:2], {8: 205})
    s.beams(102, 0, "funnels", W, W, 4, 2)
    s.icon(103, 0, "little_horn", 5, SIX, "The little horn, in every colour, off the ground", 315, {8: 190, 11: 200}, "corners")
    s.dark(bar(END) - 0.04, "dark, as the record stops")


PARTS = (_alone, _out, _band_arrives, _fog, _harbour, _years, _every_horn, _parade, _finale)


def score() -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score()
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. There is no lyrics page for this song: `lyrics` is taken, as every show takes it, and changes nothing."""
    return show.build(show.chain(score().cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 8) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues()))
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
