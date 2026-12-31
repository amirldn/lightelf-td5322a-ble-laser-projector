"""Rush, 4am Kru with Layla Sibelle: an otter on a raft, at four in the morning, on a river that keeps getting steeper.

    .venv/bin/python -m shows.tracks.rush_4am_kru             the cue list
    .venv/bin/python -m shows.tracks.rush_4am_kru --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.rush_4am_kru --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (199.711 s decoded, the row's own length)
  Tempo    Combs over the kick, the snare and the hats of bars 40-122 each peak at 165.00 BPM with the same phase, 0.020 s.
  Bar one  0.020 s, so bar n starts at 0.020 + 1.4545 n. The bass and kick attack is within 4 ms of that line at bars 32, 40, 48, 56, 60, 64, 72,
           75, 76, 96, 104, 112, 117 and 120. Not half time: the break has its kick on 0 and 1.5 and its first snare on 1, at this tempo.
  Drums    One two-bar break from the first second, read by folding the bars over each other (in beats): kicks 0, 1.5, 4, 5.5; snares 1, 2.5, 3, 5, 6.5.
           Extra hits on 2, 3.5, 4.5, 6 and 7 once the bass is in. The loop opens on even bars. That is KICKS, SNARES and GHOSTS, and the lists
           here change on those hits.
  Bass     A long note on 0 and one on 1.5 of the even bars, the answer at the end of the odd ones. Alone in bars 72-74: 0, 1.5 | 0, 1.5, 3 | 0, 1.5.
  Holes    The bass stops for bars 59, 67, 79, 103, 115 and 127; the drums too in the ends of 31, 39, 95, 103 and nearly all of 72-74.
  Voice    Pitch tracked on the harmonic part. Each two-bar phrase climbs a third or more through the odd bar and is at its top on the downbeat of the
           next even bar (8, 10, 12 ... 22; the same tune over the drums at 40-54 and 104-118). PEAKS holds them, CALLS the lines in between.
           Good to a tenth of a beat where the drums are thin, a quarter of a beat under the bass. There is no lyrics page, so nothing here claims a word.

  bars      what is heard                       what is seen
  0-7       the break, a chord a bar            NIGHT: a stone skips on the drums; four o'clock; a drop off a leaf; eyes in the water
  8-15      the voice, a climb every 2 bars     THE RAFT: logs, a rope, a paddle; a heron; the river, flat (SLOPE 0)
  16-23     the voice doubled                   under the bridge, a family of ducks, SLOPE 1; a fish leaps (built-in) on the long note
  24-31     organ stabs on 0 and 2.5            HAZE ONLY: the river seen from inside: sheets, swells, planes. Dark
  32-39     two bass hits, then no drums        DROP, hollow: a gorge; the sign; ears up. RISER on the snare roll. Dark
  40-55     DROP 1, the voice over the bass     WHITE WATER: the title on the rapids, SLOPE 2, a rock, a whirlpool, ducks who don't care
  56-71     a siren lead, no voice              lightning (built-in); DROP; SLOPE 3, over the edge; a paddle snaps; four long notes: a rope is thrown and holds
  72-74     the bass alone                      UNDER WATER: one ring a bass note, and the otter swimming
  75-79     everything back, then a fade        DROP: up for air; the title out of the splash
  80-95     the opening again, then the stabs   THE POOL: moored, a lantern; a salmon goes up the falls, so it can be done; the headband goes on
  96-103    the bass, no drums, the voice       DROP, hollow, in haze: the foot of the falls. RISER. Dark
  104-119   DROP 2, the voice, the loudest      PEAK, THE ONLY RAINBOW, the one in the spray: SLOPE 4 is up. The otter climbs the waterfall
  120-127   the stabs with the bass             DROP: over the top: sunrise, a lake, the makers' name, the title for a sail
  128-135   the voice alone                     SLOPE 5, flat again; the singer's name while only she is heard; the otter floats asleep. Dark

THE MOTIF is the slope of the river: flat, tilting, steep, over the edge, and then the wrong way, up. Flat again at the end.
THE LEAD is the otter, always lime. Water is azure (cyan and blue), foam and danger are white. Three colours at most but for PEAK to CALM.
IN THE VERSES a picture lands on the top note of each phrase and beams climb under it; in the drops the changes fall on the break's own hits.
THE TITLE is drawn six ways, each doing what the river does. TYPE: Futural leaning downstream. Its frames only bend: a word that turns reads backwards.
"""

from __future__ import annotations

import math
import random

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m

TITLE = "Rush"
ARTIST = "4am Kru, Layla Sibelle"
AUDIO = "music/rush-4am-kru.mp3"
DURATION = 199.712

BPM = 165.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.020
END = 136                                     # the last of the voice has gone by this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.72                               # at least this long in the dark before a drop (two beats)
G = m.Grid(BPM)

SECTIONS = ((-2, "night"), (8, "verse: the raft"), (16, "verse doubled"), (24, "stabs: haze"), (32, "the gorge"), (40, "drop 1: white water"),
            (56, "the siren"), (60, "over the edge"), (72, "under water"), (75, "up for air"), (80, "the pool"), (88, "the falls"),
            (96, "foot of the falls: haze"), (104, "drop 2: RAINBOW"), (120, "over the top"), (128, "the lake"))
DROPS = (32, 40, 60, 75, 96, 104)             # out of the dark; the lists at 56 and 120 follow on without a gap, as the bass does
PEAK, CALM = 104, 120                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("rush-4am-kru")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {22: ("prog:animation_a:21", 8), 57: ("prog:animation_a:15", 8)}        # bar: (a leaping fish / lightning, how many beats)
WORD = "RUSH"
MAKER, SINGER = "4AM KRU", "LAYLA SIBELLE"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

LIFE = ("green", "cyan", "white")             # role 0 the otter and what it owns, 1 the water, 2 foam, rock and rope
DEEP = ("green", "blue", "white")
STONE = ("white", "cyan", "green")

PEAKS = tuple((n, 0.0) for n in (8, 10, 12, 14, 16, 18, 20, 22, 42, 44, 46, 48, 50, 52, 54, 106, 108, 110, 112, 114, 116, 118))
CALLS = ((30, 0.3), (32, 0.4), (35, 0.0), (36, 0.3), (39, 0.8), (69, 1.8), (70, 1.6), (70, 2.5), (71, 0.0), (85, 0.4), (86, 0.3), (87, 0.0),
         (94, 0.3), (96, 1.6), (99, 0.9), (126, 0.3), (128, 0.3), (129, 0.0), (131, 0.0), (133, 1.3), (134, 1.4), (135, 0.8))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the otter's, 1 water, 2 foam, rock and rope ------------

_arc, _all = icons.arc, icons.arrange


def _ripple(y: float, x0: float = -100, x1: float = 100, n: int = 8, h: float = 7, flip: int = 0) -> list:
    """A line of water: n steps, up and down."""
    return [[x0 + (x1 - x0) * i / n, y + (h if (i + flip) % 2 else -h)] for i in range(n + 1)]


def _head(x: float, y: float, s: float = 1.0) -> list:
    """An otter's head from the front, ears and all, in one line; (x, y) the middle of its chin."""
    return [[x + s * a, y + s * b] for a, b in ((-12, 0), (-23, 10), (-21, 26), (-29, 34), (-20, 42), (-9, 35), (9, 35), (20, 42), (29, 34), (21, 26), (23, 10), (12, 0), (-12, 0))]


def _boat(x: float, y: float, s: float = 1.0, turn: float = 0, arms: str = "paddle", big: bool = False) -> list:
    """The raft from the side with the otter on it, (x, y) the middle of the deck; `big` adds the logs' ends and its nose."""
    out = [(0, [[-62, 0], [-54, -17], [54, -17], [62, 0], [-62, 0]]), (0, [[-13, 0], [-20, 20], [-10, 40]]), (0, [[15, 0], [20, 20], [10, 40]]), (0, _head(0, 40)),
           (0, [[-17, 10], [-38, 10], [-54, 28], [-34, 2], [-15, 2]])]
    if big:
        out += [(0, [[-20, 0], [-20, -17]]), (0, [[20, 0], [20, -17]]), (2, [[-6, 58], [6, 58], [0, 50], [-6, 58]])]
    out += {"paddle": [(2, [[34, 74], [40, -40], [48, -40], [46, -18]]), (0, [[14, 32], [37, 26]])],
            "other": [(2, [[-34, 74], [-40, -40], [-48, -40], [-46, -18]]), (0, [[-14, 32], [-37, 26]])],
            "up": [(2, [[-56, 104], [56, 104]]), (0, [[-13, 34], [-38, 60], [-40, 102]]), (0, [[13, 34], [38, 60], [40, 102]])],
            "hold": [(0, [[14, 30], [44, 2]]), (0, [[-14, 30], [-40, 2]])]}[arms]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _rafting(k: int = 0) -> list:
    """The otter on its raft: 0 a stroke on the right, 1 a stroke on the left, 2 paddle over its head, off the water, 3 holding on, bow up."""
    k %= 4
    boat = (_boat(0, -26, 1.05, 4, big=True), _boat(0, -26, 1.05, -4, "other", True), _boat(0, -6, 0.95, 7, "up", True), _boat(4, -20, 1.05, 21, "hold", True))[k]
    water = [(1, _ripple(-66, flip=k)), (1, _ripple(-86, -70, 70, 5, flip=k + 1))]
    if k == 2:
        water += [(2, [[s * 74, -58], [s * 92, -24], [s * 100, -50]]) for s in (-1, 1)]
    return boat + water


def _slope(k: int = 0) -> list:
    """The river and how steep it is: 0 flat, 1 tilting, 2 steep, 3 over the edge, 4 straight up, 5 flat, with the sun on it."""
    k %= 6
    if k in (0, 5):
        out = _boat(0, -14, 0.8, 0, "paddle" if k == 0 else "up") + [(1, _ripple(-38, -112, 112, 10, 5)), (1, _ripple(-60, -90, 90, 7, 5))]
        return out + ([(2, [[-112, 92], [-86, 92]]), (2, [[78, 78], [110, 78]])] if k == 0 else [(2, _arc(84, -32, 28, 30, 180, 0, 6))])
    if k in (1, 2):
        a = (-15, -34)[k - 1]
        water = [(1, _ripple(-26, -114, 114, 11, (6, 11)[k - 1])), (1, _ripple(-50, -96, 96, 7, (5, 9)[k - 1]))]
        foam = [(2, [[62, -8], [76, 14], [84, -4], [98, 6]])] + ([(2, [[96, 12], [104, 30]]), (2, [[-92, 0], [-104, 20]])] if k == 2 else [])
        return _all(_boat(-6, 0, 0.78, 0, ("paddle", "hold")[k - 1]) + water + foam, turn=a)
    if k == 3:
        lip = [[-112, 34], [-60, 34], [-26, 28], [-6, 8], [2, -30], [4, -104]]
        return _boat(10, 32, 0.68, -52, "hold") + [(1, lip), (1, [[-112, 16], [-62, 16], [-34, 4], [-22, -30], [-20, -104]]), (1, [[28, -44], [30, -104]]),
                                                 (2, [[-60, -92], [-44, -74], [-34, -96]]), (2, [[42, -96], [58, -72], [76, -98]]), (2, [[82, -66], [92, -48]])]
    water = [(1, [[x + 5 * (-1) ** i, y] for i, y in enumerate((-104, -62, -20, 22, 64, 104))]) for x in (-64, 72)] + [(1, [[x, -104], [x, -76]]) for x in (-30, 0, 34)]
    return _boat(24, -8, 0.8, 90, "hold") + water + [(2, [[-22, 82], [0, 108], [22, 82]])]


def _falls(k: int = 0) -> list:
    """The waterfall: 0 seen whole, 1 the otter on the rope, a third of the way up, 2 two thirds, 3 on the top."""
    k %= 4
    out = [(2, [[-104, 56], [-46, 56], [-40, -8], [-50, -72]]), (2, [[104, 56], [46, 56], [40, -8], [50, -72]])]
    out += [(1, [[x, 56], [x * 1.06 + (3 if k % 2 else -3), 8], [x, -30 - 8 * (i % 2)]]) for i, x in enumerate((-32, -18, 18, 32))]
    out += [(1, [[-72, -86], [-52, -68], [-34, -86], [-12, -66], [12, -86], [34, -66], [54, -86], [74, -70]])]
    if k == 0:
        return out + [(1, [[0, 56], [2, 10], [0, -44]]), (1, _ripple(-100, -90, 90, 6, 4)), (2, [[-8, 76], [0, 92], [8, 76]]), (2, [[0, 92], [0, 66]])]
    if k == 3:
        body = [(0, [[-12, 57], [-15, 78], [-8, 90]]), (0, [[12, 57], [15, 78], [8, 90]]), (0, _head(0, 88, 0.72)), (0, [[-13, 82], [-34, 106]]), (0, [[13, 82], [34, 106]]), (0, [[12, 60], [32, 62], [40, 74]])]
        return out + body + [(2, [[0, 56], [0, -56]])]
    y = (-42, 8)[k - 1]
    body = [(0, _head(0, y + 27, 0.72)), (0, [[-7, y + 28], [-14, y + 8], [-8, y - 8]]), (0, [[7, y + 28], [14, y + 8], [8, y - 8]]), (0, [[-10, y + 22], [-16, y + 46], [0, y + 60]]),
            (0, [[8, y - 8], [18, y - 18], [6, y - 26]]), (0, [[0, y - 8], [-10, y - 28]])]
    return out + body + [(2, [[0, 60], [0, y + 54]]), (2, [[0, y - 10], [3, y - 34]])]


def _face(k: int = 0) -> list:
    """The otter at the water line: 0 just its eyes, 1 right up, shaking off the spray, 2 a band tied round its head, 3 ears up: what was that?"""
    k %= 4
    y = (-58, 0, 0, 0)[k]
    ears = [(0, _arc(s * 58, y + 54 + (10 if k == 3 else 0), 13, 13 + (6 if k == 3 else 0), 200 if s > 0 else -20, -60 if s > 0 else 240, 4)) for s in (-1, 1)]
    if k == 0:
        return [(0, [[-70, -18], [-60, 0], [-32, 10], [32, 10], [60, 0], [70, -18]]), *ears, *[(2, _arc(s * 28, -8, 8, 8, 0, 360, 6)) for s in (-1, 1)],
                (1, _ripple(-24, -112, 112, 10, 4)), (1, _ripple(-46, -80, 80, 6, 4)), (1, _arc(0, -24, 100, 26, 200, 340, 6))]
    out = [(0, [[-60, -36], [-72, 4], [-58, 42], [-30, 60], [30, 60], [58, 42], [72, 4], [60, -36]]), *ears, (2, [[-13, 14], [13, 14], [0, -2], [-13, 14]]),
           (0, [[-30, -14], [-14, -20], [0, -2], [14, -20], [30, -14]]), *[(2, [[s * 36, y1], [s * 88, y2]]) for s in (-1, 1) for y1, y2 in ((0, 6), (-10, -14))]]
    out.append((1, _ripple(-46, -104, 104, 8, 6, k)))
    if k == 1:
        return out + [(0, [[s * 36, 22], [s * 27, 32], [s * 18, 22]]) for s in (-1, 1)] + [(0, _arc(0, -20, 13, 14, 180, 360, 4))] + [(1, [[s * a, b], [s * c, d]]) for s in (-1, 1) for a, b, c, d in ((74, 62, 96, 88), (30, 78, 38, 104))]
    eyes = [(0, _arc(s * 27, 26, (4, 9)[k == 3], (5, 10)[k == 3], 0, 360, 5)) for s in (-1, 1)]
    if k == 2:
        return out + eyes + [(2, [[-60, 46], [60, 46]]), (2, [[-44, 58], [44, 58]]), (2, [[62, 48], [94, 66], [84, 44], [100, 30], [62, 48]])]
    return out + eyes + [(2, [[x, 82], [x * 1.1, 104]]) for x in (-24, 0, 24)]


def _fouroclock(k: int = 0) -> list:
    """An alarm clock at four, and the same with its bells going."""
    k %= 2
    out = [(1, _arc(0, -8, 64, 64, 90, 450, 14)), (0, [[0, 38], [0, -8], [28, -24]]), *[(2, [[x, y], [x * 0.84, (y + 8) * 0.84 - 8]]) for x, y in ((0, 48), (56, -8), (0, -64), (-56, -8))],
           (1, [[-42, -58], [-54, -84]]), (1, [[42, -58], [54, -84]])]
    out += _all([(1, _arc(s * 40, 64, 24, 20, 200 if s > 0 else -20, 20 if s > 0 else 160, 5) + [[s * 40 + 22 * math.cos(math.radians(200 if s > 0 else -20)), 57]]) for s in (-1, 1)], turn=(0, 3)[k])
    if k:
        return out + [(2, _arc(0, 20, r, r * 0.86, a, a + 24, 2)) for r in (98, 114) for a in (28, 128)]
    return out + [(2, _arc(88, 76, 20, 20, 60, 300, 6) + _arc(96, 76, 13, 17, 290, 70, 4))]


def _leaf(k: int = 0) -> list:
    """Where the river starts: a drop hangs from a leaf, then lets go, and the pool rings."""
    k %= 2
    tip = (22, 34)
    drop = [[0, 22], [-11, 2], [-9, -9], [0, -14], [9, -9], [11, 2], [0, 22]]
    out = [(0, [[-100, 92], [-62, 84], [-36, 92], [0, 78], [tip[0], tip[1] + 14 * k], [-14, 40 + 8 * k], [-48, 58], [-62, 84]]), (0, [[-62, 84], [-20, 66], [tip[0], tip[1] + 14 * k]])]
    out.append((2, [[tip[0] + a, (4, -34)[k] + b] for a, b in drop]))
    return out + ([(1, _arc(22, -74, r, r * 0.25, 0, 360, 10)) for r in (20, 50, 82)] if k else [(1, _arc(10, -72, 74, 18, 0, 360, 12)), (1, [[-10, -70], [30, -70]])])


def _skipper(k: int = 0) -> list:
    """A flat stone skipping over the water, one skip and then three."""
    k %= 2
    hops = ((-100, -34, 62), (-34, 18, 40), (18, 56, 24))[: 3 if k else 2]
    out = [(2, [[a + (b - a) * i / 6, -30 + h * math.sin(math.pi * i / 6)] for i in range(7)]) for a, b, h in hops]
    x, y = (76, -2) if k else (18, -18)
    out.append((0, _all([(0, _arc(0, 0, 24, 10, 0, 360, 8))], turn=16, dx=x + 14, dy=y + 8)[0][1]))
    return out + [(1, _arc(x1, -40, r, r * 0.26, 0, 360, 7)) for x1, r in ((-34, 28), (18, 21), (56, 14))[: 3 if k else 2]] + [(1, _ripple(-72, flip=k))]


def _logs(k: int = 0) -> list:
    """Three logs and a rope: 0 adrift, 1 lashed together."""
    k %= 2
    spots = ((0, 46, 0), (0, 14, 0), (0, -18, 0)) if k else ((-8, 58, 12), (12, 4, -9), (-10, -44, 7))
    out = []
    for x, y, turn in spots:
        out += _all([(0, [[74, 15], [-74, 15], [-82, 0], [-74, -15], [74, -15]]), (0, _arc(74, 0, 9, 15, 90, 450, 7))], turn=turn, dx=x, dy=y)
    if k:
        out += [(2, [[x, 66], [x - 7, 30], [x, -4], [x - 7, -38]]) for x in (-44, 42)] + [(2, [[-51, 66], [-74, 92], [-44, 70], [-22, 94], [-44, 66]]), (1, _ripple(-66, flip=1))]
        return out
    return out + [(1, _ripple(-84)), (1, [[60, 74], [80, 82], [100, 74]]), (1, [[-100, 26], [-84, 34], [-70, 26]])]


def _heron(k: int = 0) -> list:
    """A heron in the shallows: 0 perfectly still, 1 got one."""
    k %= 2
    out = [(2, [[-58, 6], [-30, 26], [4, 30], [26, 14], [8, -10], [-24, -10], [-58, 6], [-86, -8]]), (2, [[-10, -10], [-8, -46], [-12, -80]]), (2, [[6, -8], [14, -44], [8, -80]]), (2, [[-40, 12], [-10, 8]])]
    if k:
        out += [(2, [[24, 18], [46, 34], [62, 22], [58, -8], [64, -30]]), (2, _arc(66, -36, 10, 9, 90, 450, 6)), (2, [[70, -44], [84, -78], [60, -44]]), (0, [[84, -62], [100, -54], [112, -66], [98, -76], [84, -62], [74, -54]])]
    else:
        out += [(2, [[22, 20], [36, 44], [22, 62], [30, 82]]), (2, _arc(38, 86, 11, 10, 180, 540, 7)), (2, [[48, 90], [94, 80], [48, 80]]), (2, [[28, 90], [8, 94]])]
    return out + [(1, _ripple(-80, flip=k)), (0, [[-84, -80], [-78, 0], [-88, 40]]), (0, [[-96, -80], [-100, 20]])]


def _bridge(k: int = 0) -> list:
    """An old stone bridge, and the raft coming to it and then under it."""
    k %= 2
    out = [(2, [[-112, 40], [0, 70], [112, 40]]), (2, [[-112, 18], [-74, 30]]), (2, [[112, 18], [74, 30]]), (2, [[-72, -72]] + _arc(0, -28, 72, 74, 180, 0, 8) + [[72, -72]])]
    out += [(2, [[78 * math.cos(math.radians(a)), -28 + 80 * math.sin(math.radians(a))], [92 * math.cos(math.radians(a)), -28 + 94 * math.sin(math.radians(a))]]) for a in (40, 90, 140)]
    return out + _boat((-22, 14)[k], (-50, -54)[k], (0.4, 0.62)[k], (0, -4)[k], "hold") + [(1, _ripple(-78, flip=k))]


def _duck(x: float, y: float, s: float) -> list:
    return [[x + s * a, y + s * b] for a, b in ((-40, 14), (-30, -14), (18, -16), (30, 2), (20, 20), (32, 28), (46, 24), (34, 38), (20, 46), (6, 36), (8, 14), (-14, 6), (-40, 14))]


def _ducks(k: int = 0) -> list:
    """A duck and three ducklings, taking the water as it comes; up and down in turn."""
    k %= 2
    out = [(2, _duck(52, 10 - 16 * k, 1.05))]
    for i, x in enumerate((0, -42, -84)):
        up = (i + k) % 2
        out += [(0, _duck(x, -20 + 26 * up, 0.46))]
    crest = [[-112 + 22.4 * i, -44 + 22 * math.sin(i * 1.52 + (0, math.pi)[k])] for i in range(11)]
    return out + [(1, crest), (1, _ripple(-84, -90, 90, 5, 6, k))]


def _sign(k: int = 0) -> list:
    """A river sign: a raft going over an edge. On the second step the water has got to it."""
    k %= 2
    board = [(2, [[0, 98], [-78, -22], [78, -22], [0, 98]]), (0, [[-46, 14], [-8, 14], [-2, 4], [0, -12]]), (0, _all([(0, [[-20, 0], [20, 0], [17, -9], [-17, -9], [-20, 0]])], turn=-38, dx=10, dy=24)[0][1]), (0, _arc(16, 42, 7, 7, 0, 360, 5)),
             *[(1, [[x, 6], [x, -14]]) for x in (10, 24, 38)], (2, [[-5, -22], [-5, -94]]), (2, [[5, -22], [5, -94]])]
    return _all(board, turn=(0, -13)[k]) + [(1, _ripple((-94, -70)[k], -100, 100, 8, (5, 12)[k])), *([(1, [[-34, -52], [-44, -30], [-54, -50]]), (1, [[42, -52], [54, -26], [62, -54]])] if k else [(1, [[-70, -78], [-50, -78]])])]


def _gorge(k: int = 0) -> list:
    """Two walls of rock and a small raft between them, closer on the second step."""
    k %= 2
    w = (0, 22)[k]
    wall = [[34, 104], [58, 62], [40, 30], [62, -10], [48, -44], [76, -92]]
    out = [(2, [[s * (x - w), y] for x, y in wall]) for s in (-1, 1)] + [(2, [[s * (112 - w), 104], [s * (100 - w), 40], [s * (110 - w), -20], [s * (104 - w), -92]]) for s in (-1, 1)]
    out += [(2, [[s * (62 - w), -10], [s * (90 - w), -18]]) for s in (-1, 1)]
    return out + _boat(0, -52, (0.48, 0.38)[k], 0, "hold") + [(1, _ripple(-78, -52 + w / 2, 52 - w / 2, 4, 5, k))]


def _rock(k: int = 0) -> list:
    """A rock in the white water: 0 dead ahead, 1 the raft thrown over it."""
    k %= 2
    out = [(2, [[-34, -70], [-26, -30], [-6, -6], [14, -16], [28, -44], [40, -70]]), (2, [[-6, -6], [2, -34], [-8, -52]]), (1, [[-110, -62], [-84, -78], [-58, -56], [-34, -74]]), (1, [[40, -74], [62, -54], [86, -78], [110, -60]]),
           (1, _ripple(-94, -90, 90, 5, 5, k))]
    if k:
        return out + _boat(4, 34, 0.74, -16, "up") + [(1, [[s * 44, -40], [s * 66, 4], [s * 88, -14]]) for s in (-1, 1)] + [(1, [[88, 20], [98, 38]])]
    return out + _boat(-52, -18, 0.62, 16, "hold") + [(1, [[36, -34], [58, -4], [80, -20]]), (1, [[52, 14], [62, 34]])]


def _whirl(k: int = 0) -> list:
    """A whirlpool, the raft a third of the way round it on each step."""
    k %= 3
    out = [(1, [[(14 + 6.1 * i) * math.cos(i * 0.62 + k * 2.1), -14 + 0.5 * (14 + 6.1 * i) * math.sin(i * 0.62 + k * 2.1)] for i in range(17)])]
    x, y, turn = ((-62, 24, 14), (56, 24, -14), (4, -44, 6))[k]
    return out + _boat(x, y, 0.62, turn, ("hold", "up", "other")[k]) + [(2, [[a, b], [a + 14, b + 10]]) for a, b in ((-104, -52), (88, -60), (-20, 84))]


def _throw(k: int = 0) -> list:
    """The rope: 0 a coil in its paw, 1 the loop in the air, 2 round the stump, and it holds."""
    k %= 3
    if k == 0:
        boat = _boat(-18, -30, 0.95, -5, "hold")
        return boat + [(2, _arc(56, 34, r, r * 0.8, 200, 560, 9)) for r in (22, 34)] + [(2, [[44, 8], [36, -20], [48, -44]]), (1, _ripple(-68))]
    stump = [(2, [[62, -62], [68, -8], [96, -8], [104, -62]]), (2, _arc(82, -6, 14, 5, 0, 360, 7))]
    boat = _boat(-56, -32, 0.72, (0, 12)[k - 1], "hold")
    if k == 1:
        return boat + stump + [(2, [[-24, -10], [-6, 34], [16, 58], [32, 62]]), (2, _arc(54, 62, 24, 13, 180, 540, 10)), (1, _ripple(-68))]
    return boat + stump + [(2, [[-22, -24], [66, 4]]), (2, _arc(82, 6, 17, 7, 180, 540, 8)), (1, _ripple(-68, flip=1)), *[(1, [[a, b], [a - 14, b + 16]]) for a, b in ((-104, -40), (-108, -14))]]


_FISH = [(0, [[-58, 0], [-30, 19], [6, 24], [40, 14], [58, 0], [40, -14], [6, -20], [-30, -13], [-58, 0], [-86, 22], [-76, 0], [-86, -20], [-58, 0]]), (0, [[-6, 23], [6, 40], [20, 21]]), (2, _arc(38, 4, 5, 5, 0, 360, 5)), (0, [[24, 16], [18, 0], [24, -14]]),
         (2, [[-26, 6], [-14, 0], [-26, -6]]), (2, [[-6, 6], [6, 0], [-6, -6]])]


def _salmon(k: int = 0) -> list:
    """A salmon and the falls: 0 out of the pool, 1 half way up, 2 over the top."""
    k %= 3
    x, y, turn, s = ((-34, -14, 58, 0.72), (-6, 14, 78, 0.78), (4, 66, 16, 0.72))[k]
    top = [(2, [[112, 34], [52, 34], [44, -14], [50, -92]])]
    water = [(1, [[x1, 34], [x1 - 6, -20], [x1, -84 + 8 * i]]) for i, x1 in enumerate((38, 22) if k != 1 else (38, 28))] + [(1, _ripple(-90, -106, 44, 6, 7, k))]
    drops = {0: ((-66, -58), (-4, -62), (-80, -40)), 1: ((-34, -56), (16, -60), (-40, -30)), 2: ((-60, 30), (-40, 12), (-70, 56))}[k]
    return _all(_FISH, scale=s, turn=turn, dx=x, dy=y) + top + water + [(1, [[a, b], [a - 6, b - 14]]) for a, b in drops]


def _dive(k: int = 0) -> list:
    """The otter under water, one stroke and the next, bubbles going up."""
    k %= 2
    s = (1, -1)[k]
    body = [[-46, -6 - 6 * s], [-16, 14 * s + 8], [22, 14], [44, 20]]
    under = [[48, -8], [20, -14], [-14, 14 * s - 18], [-46, -18 - 6 * s]]
    out = [(0, body), (0, under), (0, _arc(64, 8, 23, 17, 150, -150, 7)), (0, [[-46, -6 - 6 * s], [-78, -10 * s - 4], [-108, 8 * s - 8], [-78, -10 * s - 14], [-46, -18 - 6 * s]]), (0, [[26, -14], [34 - 14 * k, -38], [48 - 20 * k, -34]]),
           (0, [[-30, -20 + 4 * s], [-48, -40], [-36, -46]]), (2, _arc(70, 14, 3, 3, 0, 360, 4)), (2, [[84, 4], [98, 8]]), (2, [[82, -2], [96, -8]])]
    out += [(1, _arc(x, y + 10 * k, r, r, 0, 360, 6)) for x, y, r in ((86, 42, 6), (74, 62, 8))]
    return out + [(1, _ripple(92, -108, 108, 8, 5, k)), (1, [[-90, -74], [-84, -52], [-94, -36]]), (1, [[-76, -74], [-70, -58]])]


def _paddle(k: int = 0) -> list:
    """A paddle, and then two halves of a paddle."""
    k %= 2

    def blade(side):
        return [[side * 40, 7], [side * 62, 19], [side * 96, 15], [side * 104, 0], [side * 96, -15], [side * 62, -19], [side * 40, -7]]
    if not k:
        return _all([(0, blade(-1)), (0, blade(1)), (0, [[-40, 7], [40, 7]]), (0, [[-40, -7], [40, -7]]), (2, [[-72, 0], [-92, 0]]), (2, [[72, 0], [92, 0]])], turn=28) + [(1, _ripple(-84)), (1, [[-96, 60], [-70, 78]]), (1, [[-80, 42], [-54, 60]])]
    out = []
    for side in (-1, 1):
        half = [(0, blade(side) + [[side * 6, -7], [side * 14, 0], [side * 2, 7], [side * 40, 7]]), (2, [[side * 72, 0], [side * 92, 0]])]
        out += _all(half, turn=side * -34 + 12, dx=side * 12, dy=(16, -4)[side > 0])
    return out + [(2, [[a, b], [c, d]]) for a, b, c, d in ((0, 40, 2, 70), (-20, 40, -34, 62), (22, 38, 40, 58))] + [(1, _ripple(-84, flip=1))]


def _moored(k: int = 0) -> list:
    """The raft tied up for the night: 0 the otter curled on it, a lantern, 1 the lantern lit."""
    k %= 2
    out = [(0, [[-96, -40], [-88, -58], [22, -58], [30, -40], [-96, -40]]), (0, [[-54, -40], [-54, -58]]), (0, [[-12, -40], [-12, -58]]), (0, [[-78, -40], [-82, -20], [-58, -2], [-26, 0], [-6, -16], [-8, -40]]),
           (0, _arc(-62, -26, 13, 11, 0, 360, 6)), (0, [[-8, -36], [-30, -26], [-50, -34]]), (2, [[74, -72], [78, 4], [96, 4], [104, -72]]), (2, [[30, -44], [54, -52], [78, -22]]), (2, [[78, 4], [78, 84], [48, 84], [48, 70]]),
           (2, [[36, 70], [60, 70], [56, 36], [40, 36], [36, 70]]), (1, _ripple(-72, -108, 66, 7, 5, k))]
    if k:
        return out + [(2, [[48 + 22 * math.cos(math.radians(a)), 53 + 24 * math.sin(math.radians(a))], [48 + 38 * math.cos(math.radians(a)), 53 + 40 * math.sin(math.radians(a))]]) for a in (100, 140, 180, 220, 260)]
    return out + [(2, _arc(-60, 74, 24, 24, 60, 300, 6) + _arc(-50, 74, 16, 20, 290, 70, 4))]


def _afloat(k: int = 0) -> list:
    """The otter asleep on its back on a still lake: 0 under the last star, 1 breathing out."""
    k %= 2
    y = 4 * k
    out = [(0, [[-46, -16], [-20, 12 + y], [22, 12 + y], [50, -8]]), (0, _arc(-64, -2, 22, 18, -30, 240, 8)), (0, [[-74, 4], [-66, 0], [-60, 6]]), (0, [[-20, 12 + y], [-10, 24 + y], [0, 12 + y]]), (0, [[4, 12 + y], [14, 24 + y], [22, 12 + y]]),
           (0, [[50, -8], [56, 14], [64, 12], [62, -8]]), (0, [[62, -12], [88, -10], [106, 4]]), (1, _ripple(-20, -112, 112, 12, 4, k)), (1, _ripple(-44, -84, 84, 6, 4, k)), (1, _ripple(-66, -48, 48, 4, 4, k))]
    if k:
        return out + [(2, [[x, yy + r], [x + r, yy + r], [x, yy], [x + r, yy]]) for x, yy, r in ((-40, 34, 12), (-22, 58, 17))]
    return out + [(2, [[52, 72], [84, 72]]), (2, [[68, 56], [68, 88]]), (2, [[-30, 48], [-16, 48]])]


def _dawn(k: int = 0) -> list:
    """The sun coming up over the lake at the top: 0 half of it, 1 clear of the hills."""
    k %= 2
    y = (-10, 26)[k]
    sun = [(0, _arc(0, y, 42, 42, 180, 0, 9) if not k else _arc(0, y, 40, 40, 0, 360, 13))]
    rays = [(2, [[(56) * math.cos(math.radians(a)), y + 56 * math.sin(math.radians(a))], [(82, 74)[k] * math.cos(math.radians(a)), y + (82, 74)[k] * math.sin(math.radians(a))]]) for a in ((15, 45, 75, 105, 135, 165) if not k else (0, 45, 90, 135, 180))]
    hills = [(1, [[-112, -10], [-84, 16], [-62, -10]]), (1, [[112, -10], [80, 22], [56, -10]])]
    return sun + rays + hills + [(1, [[-112, -22], [112, -22]]), *[(1, [[-w, yy], [w, yy]]) for w, yy in ((44, -40), (30, -56), (52 - 20 * k, -72), (18, -88))]]


MINE = {"raft_otter": (_rafting, 4, {11: 160}, "an otter paddling a raft: right, left, off the water, holding on", 4, {"animal", "water"}),
        "river_slope": (_slope, 6, {11: 170}, "a raft on a river that gets steeper: flat, tilting, steep, over the edge, up, flat", 4, {"water"}),
        "rope_falls": (_falls, 4, {11: 150}, "a waterfall, and an otter climbing it on a rope", 4, {"water", "animal"}),
        "otter_face": (_face, 4, {11: 140}, "an otter at the water line: eyes, a shake, a headband, ears up", 3, {"animal", "face", "playful"}),
        "clock_at_four": (_fouroclock, 2, {11: 150}, "an alarm clock at four in the morning, ringing", 2, {"time"}),
        "leaf_drop": (_leaf, 2, {11: 140}, "a drop leaves a leaf and the pool rings", 1, {"water", "calm"}),
        "skipping_stone": (_skipper, 2, {11: 150}, "a flat stone skipping over water", 3, {"water", "playful"}),
        "lashed_logs": (_logs, 2, {11: 150}, "three logs adrift, then lashed into a raft", 2, {"water"}),
        "river_heron": (_heron, 2, {11: 130}, "a heron, still, then with a fish", 2, {"animal", "water"}),
        "raft_bridge": (_bridge, 2, {11: 140}, "a raft going under an old stone bridge", 2, {"water"}),
        "duck_family": (_ducks, 2, {11: 170}, "a duck and three ducklings riding the waves", 3, {"animal", "playful"}),
        "falls_sign": (_sign, 2, {11: 150}, "a river sign with a raft going over an edge; the water gets to it", 3, {"water"}),
        "raft_gorge": (_gorge, 2, {11: 130}, "a small raft between two walls of rock", 3, {"water"}),
        "white_rock": (_rock, 2, {11: 180}, "a rock in white water, and a raft thrown over it", 5, {"water"}),
        "raft_whirlpool": (_whirl, 3, {11: 180}, "a raft going round a whirlpool", 5, {"water"}),
        "rope_throw": (_throw, 3, {11: 150}, "a rope coiled, thrown, and holding round a stump", 4, {"playful"}),
        "falls_salmon": (_salmon, 3, {11: 170}, "a salmon going up a waterfall", 4, {"animal", "water"}),
        "otter_dive": (_dive, 2, {11: 170}, "an otter swimming under water", 2, {"animal", "water"}),
        "snapped_paddle": (_paddle, 2, {8: 170}, "a paddle, then two halves of one", 3, {"playful"}),
        "moored_raft": (_moored, 2, {11: 120}, "a raft tied up for the night, a lantern lit", 1, {"water", "calm"}),
        "otter_afloat": (_afloat, 2, {11: 120}, "an otter asleep on its back on a lake", 1, {"animal", "calm"}),
        "lake_dawn": (_dawn, 2, {11: 130}, "the sun coming up over a lake", 2, {"water", "calm"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, leaning downstream; and the title, which does whatever the river is doing ----------------------------------------

LEAN = 0.3


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def leaning(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, lift=None, lean: float = LEAN) -> list[list[int]]:
    """A word leaning by `lean`, its letters taking the colours in turn; `lift(i, n)` says how far letter i of n sits above the line."""
    glyphs = [[[[p[0] + lean * p[1], p[1]] for p in s] for s in g] for g in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)]
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid, n = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2, sum(1 for g in glyphs if g)
    out, i = [], 0
    for g in glyphs:
        if g:
            up = lift(i, n) if lift else 0
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y + up] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """RUSH, another way each time: (points, motion, how)."""
    sea = lambda y, h=20, flip=0: [[-330 + 66 * i, y + (h if (i + flip) % 2 else -h)] for i in range(11)]          # noqa: E731
    if k == 0:          # riding the rapids, a letter up and a letter down
        return leaning(WORD, ("white",), 210, 300, room - 22, 0, 40, lambda i, n: (34, -34)[i % 2]) + _lines([sea(-170), sea(-240, 20, 1)], "cyan"), {11: 130}, "riding the rapids"
    if k == 1:          # down the steps of the river, a letter lower each time
        steps = [[-334, 100], [-160, 100], [-160, 20], [-6, 20], [-6, -70], [150, -70], [150, -160], [334, -160]]
        return leaning(WORD, ("green",), 190, 290, room - 16, 0, 30, lambda i, n: 126 - 86 * i) + _lines([[[x, y - 60] for x, y in steps], [[x - 20, y - 100] for x, y in steps[1:]]], "cyan"), {11: 130}, "falling down the river's steps"
    if k == 2:          # thrown up out of the water
        jets = [m.rays_round(10, "cyan", 262, 335)]
        return leaning(WORD, ("white",), 270, 236, room - 20) + jets[0], {11: 130}, "thrown up out of the splash"
    if k == 3:          # climbing: each letter higher, leaning back, every colour
        rungs = [[[-330 + 165 * i, -332 + 96 * i], [-330 + 165 * i, -236 + 96 * i], [-165 + 165 * i, -236 + 96 * i]] for i in range(4)]
        return leaning(WORD, SIX, 190, 280, room - 14, -14, 10, lambda i, n: -118 + 96 * i, 0.12) + _lines(rungs, "cyan"), {11: 130}, "climbing, a step a letter"
    if k == 4:          # on the raft's sail
        sail = [[[-310, -120], [-262, 210], [262, 210], [310, -120], [0, -96], [-310, -120]], [[0, -96], [0, -210]], [[-230, -210], [-200, -262], [200, -262], [230, -210], [-230, -210]]]
        return leaning(WORD, ("white",), 190, 236, room - 25, 0, 45) + _lines(sail, "green") + _lines([sea(-290, 12)[1:-1]], "cyan"), {11: 125}, "on the raft's sail"
    calm = [[[-w, y], [w, y]] for w, y in ((330, -120), (240, -165), (150, -210), (70, -255))]              # the last: on the flat lake
    return leaning(WORD, ("green",), 200, 290, room - 8, 0, 30) + _lines(calm, "cyan"), {11: 112}, "still, over a flat lake"


# --- the lists: the projector plays the break itself ----------------------------------------------------------------------------------------

KICKS = (0, 1.5, 4, 5.5)                      # beats into the two-bar break, which starts on even bars
SNARES = (1, 2.5, 3, 5, 6.5)
GHOSTS = (2, 3.5, 4.5, 6, 7)                  # the hits that join in once the bass is there
SUB = (0, 1.5, 4, 5.5)                        # bars 72-73, the bass alone (its last note, on beat 7, is under the picture)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def broken(kick, snare, n: float, beat: float, beats: float, full: bool) -> list[Scene]:
    """The break from bar n + beat: `kick(i)` on the kicks (and, when `full`, the ghost hits), `snare(i)` on the snares."""
    start = 4 * (int(n) % 2) + beat
    hits = sorted({(b + r - start, b in SNARES) for b in (*KICKS, *SNARES, *(GHOSTS if full else ())) for r in (0, 8) if -0.01 <= b + r - start < beats - 0.05})
    if hits[0][0] > 0.05:
        hits = [(0, False), *hits]
    return struck(tuple(b for b, _ in hits), [snare(i) if s else kick(i) for i, (_, s) in enumerate(hits)], beats)


def skimming(a, b, k):
    """A stone skipping: rings that jump away over the water, smaller every time."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(20, 80, 130, 170)[i % 4], hmove=(236, 226)[i % 2], rotate=230)), \
        lambda i: m.spec(m.RING, "arcs", color=b, size=(60, 0)[i % 2], vmove=236, rotate=214)


def strokes(a, b, k):
    """A paddle: one side, the other side, and the water it pushes back."""
    return (lambda i: m.spec((m.DIAG, m.VEE, m.X)[(i + k) % 3], color=a, rotate=(16, 48, 24, 40)[i % 4], hmove=(244, 218)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=246, rotate=(64, 56)[i % 2])


def current(a, b, k):
    """The river pulling: long swells going past, one sheet flat across them."""
    return (lambda i: m.spec(*((m.SINE, "arcs"), (m.ARCHES, "arcs"), (m.RAILS, "lines"))[(i + k) % 3], color=a, hmove=(238, 222)[i % 2], wave=(180, 0)[i % 2])), lambda i: m.spec(m.LINE, color=b, vmove=242, rotate=(60, 4)[i % 2])


def lashing(a, b, k):
    """Rope going round and pulled tight: a loop, a cross, a knot."""
    return (lambda i: m.spec((m.HOURGLASS, m.X, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(232, 160)[i % 2], vflip=(0, 190)[i % 2], hmove=(0, 220)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=244, zoom=195)


def rapids(a, b, k):
    """White water: teeth and steps flat out sideways, and a crash on the snare."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS, m.DASH)[(i + k) % 3], color=a, hmove=(250, 236)[i % 2], rotate=(64, 44, 54, 36)[i % 4], vmove=(0, 226)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=(248, 170)[i % 2], zoom=205)


def eddies(a, b, k):
    """Water going round on itself: a coil, a swirl, a saw."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(250, 170)[i % 2], hmove=(0, 224)[i % 2], zoom=(195, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=248, zoom=205)


def curtain(a, b, k):
    """The fall itself: a curtain of beams pouring down, spray where it lands."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.VLINE)[(i + k) % 3], color=a, vmove=(250, 240)[i % 2], hmove=(0, 230)[i % 2], size=(0, 60)[i % 2], rotate=(64, 58)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=246, zoom=205)


def spray(a, b, k):
    """Bursts of water off the rocks."""
    return (lambda i: m.spec(*((m.WEDGES, "lines"), (m.SUN, "arcs"), (m.STAR12, "lines"))[(i + k) % 3], color=a, rotate=(246, 214)[i % 2], hmove=(0, 226)[i % 2], zoom=200)), lambda i: m.spec(m.STAR8, color=b, rotate=248, vmove=(0, 226)[i % 2])


def ladder(a, b, k):
    """Upwards, a rung a hit."""
    return (lambda i: m.spec((m.STAIRS, m.RAILS, m.BARS)[(i + k) % 3], color=a, vmove=(246, 236)[i % 2], size=(150, 100, 50, 0)[i % 4], rotate=(64, 32)[i % 2])), lambda i: m.spec(m.VEE, color=b, rotate=(0, 64)[i % 2], vmove=248, zoom=195)


def walls(a, b, k):
    """The gorge coming in from both sides."""
    return (lambda i: m.spec((m.SIDES, m.BOX, m.OCTAGON)[(i + k) % 3], color=a, size=(0, 70, 140, 40)[i % 4], hmove=(0, 232)[i % 2], rotate=(64, 236)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=242, hmove=226)


def leaps(a, b, k):
    """Something jumping: arches thrown across, a splash as they come down."""
    return (lambda i: m.spec(*((m.ARCH, "arcs"), (m.Y3, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=a, hmove=(244, 226)[i % 2], vmove=(0, 232)[i % 2], rotate=(64, 236)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=246, zoom=195)


LISTS = {f.__name__: f for f in (skimming, strokes, current, lashing, rapids, eddies, curtain, spray, ladder, walls, leaps)}


# --- the score ------------------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "banks":
        return points + m.posts((-332, 332), color)
    if frame == "spray":
        return points + m.rays_round(8, color, 280, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed, self.rainbow = [], False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, look: str = "", text: str | None = None, least: float = 0.85):
        """One frame, whole on bar n + beat, thinned a little if the room since the cue before asks for it."""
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

    def icon(self, n: float, beat: float, name: str, k: int, what: str, colors: tuple = LIFE, motion_: dict | None = None, size: float = 295, frame: str = ""):
        """One of this song's pictures."""
        if self.rainbow:            # the otter stays lime, so that it can be found; everything round it takes the other colours in turn
            strokes = icons.ICONS[name].draw(k)
            others = [c for c in SIX if c != "green"]
            points = [p for i, (role, s) in enumerate(strokes) for p in icons.render([(0, s)], ("green" if role == 0 else others[i % 5],), size)]
        else:
            points = icons.icon(name, k, colors, size)
        self.pic(n, beat, what, _guarded(points, frame, "white" if self.rainbow else colors[2]), dict(motion_ or icons.ICONS[name].motion), f"icon:{name}")

    def slope(self, n: float, beat: float, k: int, what: str, wild: int = 170, frame: str = ""):
        """The motif: the river, and how steep it is."""
        self.icon(n, beat, "river_slope", k, f"SLOPE {k}: {what}", LIFE, {11: wild}, 300, frame)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 4, k: int = 0, full: bool = True):
        """One of LISTS, on the break."""
        scenes = broken(*LISTS[name](a, b, k), n, beat, beats, full)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air. Only straight lines may keep a library scroll: a curve tears where it wraps."""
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
        """The title, drawn way k."""
        points, motion_, how = the_title(k, min(132, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, f"title:{k}", WORD)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, onsets: tuple = (0, .5, 1, 1.5, 2, 2.5), beats: float = 3, dark: bool = True):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        scenes = struck(onsets, specs, beats)
        cue = show.program(bar(n), what, scenes)
        if dark:
            self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, B, MG, CY = m.WHITE, m.BLUE, m.GREEN, m.CYAN


def _night(s: Score) -> None:
    """Bars 0-7: the break and a chord a bar."""
    s.dark(-1.6, "dark")
    s.beams(0, 0, "skimming", CY, W, 8, 0, False)
    s.icon(2, 0, "clock_at_four", 0, "Four in the morning, the moon still up", STONE, {11: 130})
    s.icon(2, 2.75, "clock_at_four", 1, "It rings", STONE, {11: 190})
    s.icon(4, 0, "leaf_drop", 0, "A drop on the end of a leaf")
    s.icon(4, 2.75, "leaf_drop", 1, "It lets go: the river starts here", LIFE, {11: 165})
    s.beams(5, 2.5, "skimming", B, W, 4, 1, False)
    s.icon(6, 2.5, "otter_face", 0, "Two eyes in the water", LIFE, {11: 130})
    s.icon(7, 2.5, "otter_face", 1, "Up it comes, shaking its head", LIFE, {11: 175})


def _raft(s: Score) -> None:
    """Bars 8-23: the verse. A picture on the top note of every phrase, beams climbing up to the next."""
    s.beams(8, 2.4, "current", CY, W, 5.6, 0, False)
    s.icon(10, 0, "lashed_logs", 0, "Three logs adrift")
    s.icon(10, 2.75, "lashed_logs", 1, "A rope round them: a raft")
    s.beams(11, 2, "lashing", MG, W, 2, 0, False)
    s.icon(12, 0.6, "raft_otter", 0, "The otter pushes off")
    s.beams(13, 0, "strokes", MG, CY, 4, 0, False)
    s.slope(14, 0, 0, "flat, easy", 140)
    s.icon(14, 2.75, "raft_otter", 1, "A stroke on the other side")
    s.beams(15, 1.5, "strokes", CY, W, 2.5, 1, False)
    s.icon(16, 0.4, "river_heron", 0, "A heron, perfectly still", LIFE, {11: 115})
    s.icon(16, 3, "river_heron", 1, "Got one", LIFE, {8: 165})
    s.beams(17, 2, "current", B, W, 2, 1, False)
    s.icon(18, 0.6, "raft_bridge", 0, "An old stone bridge ahead")
    s.icon(18, 3.6, "raft_bridge", 1, "And under it", LIFE, {8: 160})
    s.icon(20, 0, "duck_family", 0, "Ducks, going the same way", LIFE, {8: 165})
    s.slope(21, 0.8, 1, "it starts to tilt", 195)
    s.builtin(22)


def _inside(s: Score) -> None:
    """Bars 24-31, haze: the river from inside, a new sheet of water on the stabs."""
    s.play(24, 0, struck((0, 2.5), [m.spec(m.LINE, color=CY, vmove=236, rotate=60), m.spec(m.RAILS, color=B, vmove=226, wave=165)], 4), "Haze: the first stabs: one sheet, then two", "list:stabs")
    s.haze(24, 3.5, "rolling_swell", ("cyan", "blue"), "a swell coming down the room", {7: 165})
    s.haze(25, 2.5, "light_sheet_sweep", ("cyan",), "a sheet of water going over")
    s.haze(26, 2.5, "liquid_sky", ("blue", "cyan"), "the surface, from underneath")
    s.play(27, 2.5, struck((0, 1.5, 3), [m.spec(m.SINE, "arcs", color=B, hmove=236, wave=170), m.spec(m.FAN5, color=CY, rotate=226), m.spec(m.ARCHES, "arcs", color=W, hmove=230)], 5.5), "Haze: the stabs push it along", "list:stabs")
    s.haze(29, 0, "three_planes", ("cyan", "blue"), "three planes of it, tilting")
    s.haze(30, 0.3, "harp_sweep", ("white", "cyan"), "the voice draws a hand across the beams")
    s.haze(30, 3.2, "ceiling_and_floor", ("blue",), "the banks close in")


def _gorge_part(s: Score) -> None:
    """Bars 32-39: two bass notes, then nothing under the voice but a chord; the snare roll."""
    s.drop(32, [m.spec(m.RING, "arcs", color=W, rotate=214, zoom=200), m.spec(m.OCTAGON, color=B, rotate=236, zoom=190)], "DROP, hollow: two bass notes, two great rings", (0, 1.5), 4)
    s.icon(33, 0, "raft_gorge", 0, "Walls of rock, and a very small raft", LIFE, {11: 120})
    s.icon(34, 0, "raft_gorge", 1, "Closer", LIFE, {11: 140})
    s.icon(35, 0, "otter_face", 3, "Ears up. What was that?", LIFE, {11: 130})
    s.beams(36, 0, "walls", B, W, 4, 0)
    s.icon(37, 0, "falls_sign", 0, "A sign", LIFE, {11: 130})
    s.icon(37, 2.5, "falls_sign", 1, "The water has got to it", LIFE, {11: 180})
    s.rise(38, 1.9, 3.9, lambda i: m.spec((m.LINE, m.RAILS, m.BARS, m.STAR12)[min(3, i // 2)], color=(CY, W, B)[i % 3], rotate=(60, 40, 64, 236)[min(3, i // 2)], vmove=(236, 0)[i % 2], zoom=205), "RISER: the roar gets nearer")


def _white_water(s: Score) -> None:
    """Bars 40-55: drop 1, the voice over the bass."""
    s.drop(40, [m.spec(m.STAR12, color=W, rotate=246), m.spec(m.ZIGZAG, color=CY, hmove=248), m.spec(m.SUN, "arcs", color=W, rotate=240), m.spec(m.WEDGES, color=B, rotate=248, zoom=205), m.spec(m.SHARDS, color=W, rotate=240, hmove=226),
                m.spec(m.STAR8, color=CY, rotate=248)], "DROP 1: white water")
    s.title(40, 3.5, 0)
    s.beams(41, 2.5, "rapids", CY, W, 3.5, 0)
    s.slope(42, 2, 2, "steep", 205, "corners")
    s.beams(43, 1, "spray", W, CY, 3, 0)
    s.haze(44, 0, "scissor_planes", ("cyan", "white"), "two sheets of water crossing")
    s.beams(44, 3.5, "eddies", B, W, 3.5, 0)
    s.icon(45, 3, "white_rock", 0, "A rock, dead ahead", LIFE, {11: 200})
    s.icon(46, 2, "white_rock", 1, "Over it", LIFE, {8: 180})
    s.beams(47, 1, "rapids", W, CY, 3, 1)
    s.logo(48, 0, "knot_viewfinder", ("cyan", "white"), {8: 185})
    s.beams(48, 3.5, "curtain", CY, W, 3, 0)
    s.icon(49, 2.5, "raft_whirlpool", 0, "A whirlpool", LIFE, {8: 180})
    s.beams(50, 2, "eddies", CY, W, 3, 1)
    s.icon(51, 1, "raft_whirlpool", 1, "Round again, and it likes it", LIFE, {8: 188})
    s.beams(52, 0, "strokes", MG, W, 3, 2)
    s.icon(52, 2.75, "duck_family", 0, "The ducks go by, not bothered", LIFE, {8: 184})
    s.beams(53, 2, "leaps", CY, W, 3, 0)
    s.icon(54, 1, "raft_otter", 2, "Clean out of the water on the long note", LIFE, {8: 178}, frame="corners")
    s.beams(55, 0.6, "spray", CY, W, 3.4, 1)


def _siren(s: Score) -> None:
    """Bars 56-59: the lead comes in, and a storm with it; the bass stops."""
    s.drop(56, [m.spec(m.SAW_RING, "arcs", color=W, rotate=248, zoom=205), m.spec(m.STAR8, color=CY, rotate=246), m.spec(m.RING, "arcs", color=W, size=70, hmove=240), m.spec(m.STAR12, color=B, rotate=248), m.spec(m.ZIGZAG, color=W, hmove=250),
                m.spec(m.WEDGES, color=CY, rotate=246)], "The siren: saw and stars", dark=False, beats=4)
    s.builtin(57)


def _over(s: Score) -> None:
    """Bars 60-71: the bass is back; over the edge; a paddle; a rope."""
    s.drop(60, [m.spec(m.BARS, color=W, vmove=250), m.spec(m.STAR12, color=CY, rotate=248), m.spec(m.SIDES, color=W, vmove=248), m.spec(m.SUN, "arcs", color=CY, rotate=248), m.spec(m.VLINE, color=W, hmove=248), m.spec(m.SHARDS, color=MG, rotate=246)],
           "DROP: the bottom goes out of the river")
    s.title(60, 3.5, 1)
    s.beams(61, 2.5, "curtain", CY, W, 3.5, 1)
    s.slope(62, 2, 3, "over the edge", 200, "corners")
    s.beams(63, 1, "leaps", W, B, 3, 1)
    s.haze(64, 0, "tunnel", ("cyan", "white"), "straight down the plughole")
    s.beams(64, 3.5, "rapids", CY, W, 3, 2)
    s.logo(65, 2.5, "knot_diamond", ("cyan", "white"), {8: 190})
    s.beams(66, 1.5, "eddies", W, CY, 2.5, 2)
    s.icon(67, 0, "snapped_paddle", 0, "One good paddle", LIFE, {8: 180})
    s.icon(67, 2.2, "snapped_paddle", 1, "Two bad ones", LIFE, {8: 195})
    s.beams(68, 1.5, "spray", W, B, 4, 2)
    s.icon(69, 1.8, "rope_throw", 0, "The long notes: a rope", LIFE, {11: 170})
    s.icon(70, 1.6, "rope_throw", 1, "Thrown", LIFE, {11: 185})
    s.icon(71, 0.6, "rope_throw", 2, "And it holds", LIFE, {11: 200})


def _under(s: Score) -> None:
    """Bars 72-74: the bass alone."""
    s.play(72, 0, struck(SUB, [m.spec(m.RING, "arcs", color=B, size=z, rotate=205, zoom=175) for z in (0, 60, 20, 90)], 8), "Under water: one ring a bass note", "list:bass_rings")
    s.icon(73, 3, "otter_dive", 0, "The otter, a long way down", DEEP, {11: 165})


def _air(s: Score) -> None:
    """Bars 75-79: everything at once, then a fade."""
    s.drop(75, [m.spec(m.STAR12, color=W, rotate=248), m.spec(m.SUN, "arcs", color=CY, rotate=246), m.spec(m.WEDGES, color=W, rotate=248, zoom=205), m.spec(m.RING, "arcs", color=MG, hmove=244), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.SHARDS, color=CY, rotate=248)],
           "DROP: up for air")
    s.title(75, 3.5, 2)
    s.beams(76, 3, "spray", CY, W, 3, 0)
    s.icon(77, 2, "otter_face", 1, "It shakes the river out of its ears", LIFE, {11: 215}, frame="corners")
    s.beams(78, 1, "eddies", CY, W, 3, 0)
    s.haze(79, 0, "breathing_cone", ("cyan",), "the last chord, thinning out")


def _pool(s: Score) -> None:
    """Bars 80-95: the opening again. Tied up; a lantern; a salmon shows it can be done."""
    s.icon(80, 0, "moored_raft", 0, "Tied up in the pool, fast asleep")
    s.beams(81, 0, "skimming", B, W, 4, 2, False)
    s.icon(82, 0, "moored_raft", 1, "The lantern comes on")
    s.icon(82, 3, "skipping_stone", 0, "Somebody's stone")
    s.icon(83, 2, "skipping_stone", 1, "Three skips")
    s.beams(84, 1, "current", CY, W, 4, 2, False)
    s.icon(85, 1.6, "rope_falls", 0, "What it is tied up under", LIFE, {11: 140})
    s.icon(86, 0.3, "falls_salmon", 0, "A salmon")
    s.icon(86, 3.1, "falls_salmon", 1, "Up the falls", LIFE, {11: 185})
    s.icon(87, 2, "falls_salmon", 2, "And over: so it can be done", LIFE, {11: 185})
    s.beams(88, 1, "leaps", MG, W, 4, 2, False)
    s.haze(89, 1.5, "fan_swing", ("cyan", "white"), "the stabs open a fan over the pool")
    s.beams(90, 1, "curtain", B, W, 4, 2, False)
    s.haze(91, 1.5, "double_helix", ("green", "cyan"), "two ropes of light, twisted together", {7: 175})
    s.beams(92, 1, "ladder", CY, MG, 4, 0, False)
    s.icon(94, 0.3, "otter_face", 2, "It ties a band round its head", LIFE, {11: 125})


def _foot(s: Score) -> None:
    """Bars 96-103, haze: the bass and the voice under the falls; the build."""
    s.drop(96, [m.spec(m.SIDES, color=W, vmove=246), m.spec(m.BARS, color=B, vmove=242), m.spec(m.RING, "arcs", color=W, rotate=214, zoom=200)], "DROP, hollow: three bass notes, a wall of water", (0, 1.5, 2), 4)
    s.haze(97, 0, "gateway", ("cyan", "white"), "a door of water")
    s.haze(98, 0, "scanning_wall", ("blue", "cyan"), "the whole face of it")
    s.haze(99, 0.9, "searchlights", ("white", "cyan"), "the voice looks up")
    s.haze(100, 0.9, "ladder_climb", ("cyan", "green"), "a rung, and another")
    s.beams(101, 0, "ladder", CY, W, 4, 1)
    s.rise(102, 0, 5, lambda i: m.spec((m.VLINE, m.SIDES, m.BARS, m.STAR12)[min(3, i // 2)], color=(CY, W, MG)[i % 3], rotate=(64, 64, 58, 238)[min(3, i // 2)], vmove=(246, 236)[i % 2], zoom=205), "RISER: one line up the falls, two, a curtain, a star")


def _climb(s: Score) -> None:
    """Bars 104-119: the peak, and the rainbow the spray throws. Up."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(104, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[1], rotate=240), m.spec(m.WEDGES, color=six[2], rotate=248, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250),
                 m.spec(m.STAR8, color=six[4], rotate=246), m.spec(m.SUN, "arcs", color=six[5], rotate=248)], "DROP 2: the sun hits the spray")
    s.pic(104, 3.5, "The rainbow, and the raft under it", _arch(0), {8: 188}, "arch")
    s.beams(105, 3, "curtain", W, W, 3.5, 0)
    s.slope(106, 2.5, 4, "up", 220, "banks")
    s.beams(107, 1.5, "ladder", W, W, 3.5, 0)
    s.pic(108, 1, "Haze: every colour off the water", m.radial(12, SIX, 336, 50), {6: 170}, "haze:spray_wheel")
    s.beams(109, 0, "spray", W, W, 3, 1)
    s.title(109, 3.5, 3)
    s.beams(110, 3, "eddies", W, W, 3, 2)
    s.icon(111, 2, "rope_falls", 1, "A third of the way", frame="spray", motion_={8: 186})
    s.beams(112, 1, "leaps", W, W, 3, 0)
    s.icon(113, 0, "falls_salmon", 2, "The salmon goes past, showing off", motion_={8: 190}, frame="corners")
    s.beams(113, 3, "ladder", W, W, 3.5, 2)
    s.icon(114, 2.5, "rope_falls", 2, "Two thirds", frame="spray", motion_={8: 188})
    s.logo(115, 1.5, "knot_rainbow", SIX[:2], {8: 200})
    s.beams(116, 0.5, "rapids", W, W, 3, 0)
    s.pic(117, 0, "The raft goes up over the rainbow", _arch(1), {8: 190}, "arch")
    s.beams(117, 3.5, "curtain", W, W, 3, 2)
    s.icon(118, 2.7, "rope_falls", 3, "On the top, both arms up", frame="spray", motion_={8: 182})
    s.beams(119, 2, "spray", W, W, 2, 2)


def _top(s: Score) -> None:
    """Bars 120-127: the stabs with the bass. White, azure and lime; the sun; the makers."""
    s.rainbow = False
    s.drop(120, [m.spec(m.SUN, "arcs", color=W, rotate=246), m.spec(m.RAILS, color=CY, vmove=248), m.spec(m.STAR12, color=MG, rotate=246), m.spec(m.RING, "arcs", color=W, hmove=246), m.spec(m.FAN5, color=CY, rotate=248), m.spec(m.STAR8, color=W, rotate=248)],
           "DROP: over the top", dark=False)
    s.icon(120, 3.5, "lake_dawn", 0, "Morning, and a lake", STONE, {11: 175}, frame="corners")
    s.beams(121, 2.5, "strokes", MG, W, 3.5, 0)
    s.icon(122, 2, "lake_dawn", 1, "The sun clears the hills", STONE, {8: 170}, frame="corners")
    s.pic(123, 2, f"Credit: {MAKER} on the water", leaning(MAKER, ("white", "cyan"), 210, 300, 84) + _lines([[[-330 + 66 * i, y + (14 if i % 2 else -14)] for i in range(11)] for y in (-190, 190)], "green"), {11: 125}, "credit", MAKER)
    s.beams(125, 2.5, "leaps", MG, W, 2.5, 1)
    s.title(126, 1, 4)
    s.logo(127, 1.5, "knot_hexagon", ("cyan", "white"), {8: 180})


def _lake(s: Score) -> None:
    """Bars 128-135: the voice alone."""
    s.slope(128, 1, 5, "flat again", 125)
    s.haze(129, 1.5, "light_sheet_sweep", ("cyan",), "one sheet over the lake")
    s.pic(131, 0, f"Credit: {SINGER}, while only she is heard", leaning(SINGER.split()[0], ("green",), 150, 250, 60, 0, 125) + leaning(SINGER.split()[1], ("white",), 150, 300, 70, 0, -125) + _lines([[[-320, -2], [320, -2]]], "cyan"), {11: 112}, "credit", SINGER)
    s.icon(133, 0.6, "otter_afloat", 0, "The otter on its back, one star left")
    s.title(134, 1.4, 5)
    s.icon(135, 0.9, "otter_afloat", 1, "Asleep")
    s.dark(bar(END), "dark as the voice goes")


def _arch(k: int = 0) -> list[list[int]]:
    """The rainbow in the spray, a stroke a colour; the raft going under it (0), then up over it (1)."""
    bows = [p for i, c in enumerate(SIX) for p in _lines([_arc(0, -190 - 20 * k, 325 - 30 * i, (430, 330)[k] - 34 * i, 176, 4, 7)], c)]
    raft = icons.render(_boat(0, (-60, 28)[k], (0.52, 0.66)[k], (0, 12)[k], ("hold", "up")[k]), ("white",), 300)
    return bows + raft + _lines([[[-320 + 80 * i, -262 + (18 if (i + k) % 2 else -18)] for i in range(9)]], "cyan")


PARTS = (_night, _raft, _inside, _gorge_part, _white_water, _siren, _over, _under, _air, _pool, _foot, _climb, _top, _lake)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send. There is no lyrics page to read."""
    s = Score()
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. `lyrics` is taken, like every song's, and ignored: this one is scored from the sound alone."""
    return show.build(show.chain(score().cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 9) -> str:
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
