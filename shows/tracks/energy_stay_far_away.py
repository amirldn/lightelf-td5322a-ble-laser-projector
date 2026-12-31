"""Energy (Stay Far Away) - Skepta and Wizkid. One dancer inside a force field that grows until it fills the wall.

The file is 199.521 s decoded, the row's length exactly.

Grid, measured on this file: 102.000 BPM, bar n starts at 1.290 + 2.35294 n seconds.
  - tools.beatgrid fits 102.000 to the kicks; fitted apart, bars 13-23, 28-39, 44-67 and 67-78 give one phase within 2 ms.
  - Its first beat (0.421 s) is NOT the bar line: it follows the bass, whose figure starts with a pickup half a beat early. The heavy
    kick (double the level of anything else in the low band) attacks at 1.289 s and every bar after it, within 2 ms. The proof is where
    the arrangement is cut: when the bass leaves at bars 24 and 40 the pickup still sounds and the kick is the first thing missing;
    when it returns at 12, 28, 44 and 68 the pickup is missing and the kick is the first thing back.
  - In sixteenths the drums are kick 0 and 10, snare 3 and 12, bass 14 (the pickup), 0, 6, 8 and 10. No half or double time.
  - The choruses are one recording: bars 24, 44 and 68 line up with a lag of 0.0005 s, so one table of onsets serves all three.

    bars     time     what plays                                what is on the wall
    0-7      0:01     the groove, no verse                      haze only: a ring is lit, sheets are pushed apart
    8-11     0:20     verse 1, drums and bass out               blue and white: notes, the crew one by one, the telly
    12-15    0:30     DROP. the full bass                       lime arrives: the roof lifts, the week, coins, a mountain top
    16-23    0:39     thinner bass, full again from 20          rewind, helix, stitches, an open door; a phone, the stairs, shades
    24-27    0:58     chorus 1, no drums                        she calls; a heart; two magnets pulled together; ONE ring round him
    28-31    1:07     DROP on the title line                    the field goes off: ENERGY, then STAY FAR AWAY
    32-39    1:17     verse 2, full bass from 36                breakfast, an airliner, the cane, a cup; a button hit again, the club, shoes
    40-43    1:35     drums out, then silence                   the projector's own dancer; an eye, a spiral, the plug pulled
    44-51    1:45     DROP. chorus 2, bass under all of it      the same story in lime; the magnets are turned round and fly apart
    52-67    2:04     verse 3, full bass throughout             a necklace, a suit, the street, a bird's eye, the dance, the sax, space
    68-75    2:41     DROP AND PEAK. chorus 3                   five rings and every colour: the only rainbow, the only red
    76-81    3:00     the groove alone, last kick on bar 80     the two artists, the title, dark

The motif is the field: concentric rings round one dancer (`force_dancer`), one ring at 27, two at 45, three at 55 and five at 74. The
second thread is a pair of horseshoe magnets. Opposite poles for the line about being close: they snap together. Like poles for the
title line: they fly apart. The signature movement is `push`: Program steps cut on the song's own drums (3-3-2-2-2-4 sixteenths),
each one a ring thrown further out than the last.

Colour: deep blue is what is outside, lime (the laser's green beside its yellow) is the field, white is the voice. Three at most in
any look. Red never appears before bar 68, so the peak has a colour nobody has seen yet.

Vocal onsets come from subtracting the bare groove (bars 0-6 and 76-78, aligned to the sample) from every bar, which leaves 2 % in
the instrumental bars and the voice alone elsewhere. Each verse line has a bar to itself: it starts near beat 1.25 and its rhyme falls
on beat 3. The web's line timings run early against that by roughly half a bar, unevenly, so only their order was used. Line starts and
rhymes are good to about a quarter of a beat; words inside a line are estimates.

Words: the title is ours. A few plain words come from the user's page at run time, by row and digest; without it the same pictures
are drawn larger. Lines about sex, smoke or a named person get a dance, one of the projector's own animations, or a crowd.
Credits: SKEPTA (76), WIZKID (78), the title (80).
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE, ARTIST = "Energy (Stay Far Away)", "Skepta, Wizkid"
AUDIO = "music/energy-stay-far-away.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "energy-stay-far-away-lyrics.txt"
DURATION, BPM, BAR0 = 199.521, 102.0, 1.290
G = m.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(0, "the field is lit"), (8, "verse 1: no drums"), (12, "verse 1: bass"), (16, "verse 1: thinner"), (20, "verse 1: full"),
            (24, "chorus 1: no drums"), (28, "chorus 1: the title"), (32, "verse 2"), (36, "verse 2: full"), (40, "drums out"),
            (44, "chorus 2"), (48, "chorus 2: the title"), (52, "verse 3"), (60, "verse 3: second half"), (68, "chorus 3: RAINBOW"),
            (76, "credits"), (80, "the last kick")]
CHORUSES = (24, 44, 68)
DROPS = (12, 28, 44, 68)                      # the kick returns after bars without it, each time out of the dark
RETURNS = (12, 20, 28, 36, 44, 52, 68)        # every bar the full bass comes back on
PEAK, PEAK_END = 68, 76                       # every colour here and nowhere else
HAZE_SECTION = (0, 8)
BLACKOUT = 1.02                               # holds the switch to Program mode, a whole list and the command gaps
BUILTINS = {40: "prog:animation_b:2", 57: "prog:animation_a:39"}
DRUMS = (3, 3, 2, 2, 2, 4)                    # sixteenths: kick, snare, bass, bass, kick, snare

LIME = ("green", "yellow")
SIX = icons.PALETTE
arc, arrange = icons.arc, icons.arrange


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  " + next((name for first, name in reversed(SECTIONS) if n >= first - 1e-6), "intro")


# --- pictures of this song's own (strokes in a box of -100..100, y up) ------------------------------------------------

def _dot(x, y, r=7, n=5):
    return arc(x, y, r, r, 0, 360, n)


def _rays(x, y, r0, r1, angles):
    return [[[x + r0 * math.cos(math.radians(a)), y + r0 * math.sin(math.radians(a))],
             [x + r1 * math.cos(math.radians(a)), y + r1 * math.sin(math.radians(a))]] for a in angles]


def force_dancer(k=0):
    """0 and 1 the low crossed-wrist shuffle, left and right; 2 both palms shoved outwards; 3 arms up; 4 one arm held out; 5 flexing."""
    k %= 6
    s = (-1, 1, 0, 0, 0, 0)[k]
    both = lambda path: [path, [[-x, y] for x, y in path]]
    head = arc(6 * s, 76, 15, 17, 90, 450, 7)
    torso = [[-21, 50], [21, 50], [13 + 5 * s, -8], [-13 + 5 * s, -8], [-21, 50]]
    low = both([[-9, -8], [-36, -44], [-42, -92], [-60, -92]])
    legs = {0: [[[-12, -8], [-48, -36], [-34, -92], [-52, -92]], [[8, -8], [30, -48], [14, -92], [32, -92]]],
            1: [[[12, -8], [48, -36], [34, -92], [52, -92]], [[-8, -8], [-30, -48], [-14, -92], [-32, -92]]],
            3: both([[-8, -8], [-22, -48], [-16, -92], [-32, -92]]), 4: both([[-8, -8], [-20, -48], [-18, -92], [-32, -92]])}.get(k, low)
    crossed = [[[-21, 50], [-48, 14], [12, -4 + 5 * s]], [[21, 50], [48, 14], [-12, -4 - 5 * s]]]
    arms = {0: crossed, 1: crossed, 2: both([[-21, 50], [-52, 40], [-84, 50], [-84, 78], [-84, 28]]), 3: both([[-21, 50], [-52, 68], [-38, 100]]),
            4: [[[21, 50], [54, 48], [92, 60]], [[-21, 50], [-42, 22], [-26, -2]]], 5: both([[-21, 50], [-62, 46], [-54, 84], [-40, 74]])}[k]
    return [(0, torso), (1, head), *[(1, a) for a in arms], *[(0, p) for p in legs]]


def _horseshoe(x, side, reach=42):
    """A horseshoe magnet with its back at x, its two feet towards the middle; the feet are capped."""
    ring = lambda r: [[x + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))] for a in range(90, 271, 36)]
    path = [[x + reach, 44], *ring(44), [x + reach, -44], [x + reach, -20], *ring(20)[::-1], [x + reach, 20], [x + reach, 44]]
    caps = [[[x + reach - 15, y], [x + reach - 15, z]] for y, z in ((44, 20), (-20, -44))]
    flip = lambda p: [[-a, b] for a, b in p] if side > 0 else p
    return flip(path), [flip(c) for c in caps]


def horseshoe_pair(k=0):
    """Two magnets: 0 like poles, nose to nose and straining; 1 flung apart; 2 the other way round, drawn in; 3 snapped together."""
    k %= 4
    x = (-54, -56, -56, -43)[k]
    out = []
    for side in (-1, 1):
        body, caps = _horseshoe(x, side)
        out += [(0 if side < 0 or k < 2 else 1, body), *[(1 if side < 0 or k < 2 else 0, c) for c in caps]]
    if k == 0:
        return out + [(1, [[0, y - 14], [-6, y - 4], [6, y + 4], [0, y + 14]]) for y in (32, -32)]
    if k == 1:
        return arrange(out[:3], dx=-24, dy=-22, turn=16, scale=.78) + arrange(out[3:], dx=24, dy=22, turn=16, scale=.78) + [
            (1, arc(24 * s, 0, 18, 78, 60 if s < 0 else 120, -60 if s < 0 else 240, 4)) for s in (-1, 1)]
    if k == 2:
        return out + [(1, [[-12, y], [12, y]]) for y in (38, 26, -26, -38)]
    return out + [(1, r) for r in _rays(0, 0, 58, 96, (70, 90, 110, 250, 270, 290))]


def uk_socket(k=0):
    """A three-pin wall socket with its switch: 0 off, 1 on and spitting sparks."""
    box = lambda x, y, w, h: [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]
    out = [(0, box(0, 0, 78, 78)), (1, box(-22, 28, 6, 17)), (1, box(-46, -22, 15, 6)), (1, box(4, -22, 15, 6)), (0, box(48, 4, 13, 28))]
    return out + ([(1, [[35, 4], [61, 4]])] if k % 2 == 0 else [(1, [[-50, 84], [-42, 98]]), (1, [[-22, 84], [-22, 100]]), (1, [[6, 84], [-2, 98]]),
                                                               (1, [[-84, -10], [-99, -4]]), (1, [[-84, -34], [-99, -42]])])


def yanked_plug(k=0):
    """A three-pin plug: 0 pins first, 1 pulled away with a spark where it was."""
    dx = (0, -26)[k % 2]
    body = [[-30, -34], [-30, 34], [6, 44], [30, 44], [30, -44], [6, -44], [-30, -34]]
    out = [(0, body), (1, [[30, 0], [62, 0]]), (1, [[30, 28], [54, 28]]), (1, [[30, -28], [54, -28]]),
           (0, [[-30, 0], [-52, 0], [-62, -26], [-46, -54], [-68, -88]])]
    return arrange(out, dx=dx) + ([(1, r) for r in _rays(74, 0, 8, 25, range(0, 360, 60))] if k % 2 else [])


def _stone(x, y, r, turn):
    return [[x + r * (1 if i % 2 else .74) * math.cos(math.radians(turn + 60 * i)), y + r * (1 if i % 2 else .74) * math.sin(math.radians(turn + 60 * i))]
            for i in range(7)]


def held_stones(k=0):
    """Stones that cannot come any nearer: they go round the outside, a step further each time."""
    k %= 4
    out = [(0, arc(0, 0, 97, 34, 20, 380, 16)), (0, arc(0, 0, 34, 97, 20, 380, 16))]
    for i in range(3):
        a = math.radians(120 * i + 30 * k)
        out.append((1, _stone(97 * math.cos(a), 34 * math.sin(a), 13, 40 * i)) if i % 2 else (1, _stone(34 * math.cos(a), 97 * math.sin(a) * .87, 13, 20 * i)))
    return out


def fanned_notes(k=0):
    """Paper money: 0 one note, 1 three fanned out."""
    note = lambda t: arrange([(0, [[-62, -32], [-62, 32], [62, 32], [62, -32], [-62, -32]]), (1, _dot(0, 0, 17, 7))], turn=t)
    if k % 2 == 0:
        return arrange(note(0), scale=1.5)
    behind = [(0, [[-62 + 30 * i, 32 + 34 * (i - 1)], [-62 + 30 * i, 32 + 34 * i], [62 + 30 * i, 32 + 34 * i], [62 + 30 * i, -32 + 34 * i], [62 + 30 * (i - 1), -32 + 34 * i]])
              for i in (1, 2)]
    return arrange(note(0) + behind + [(1, arc(30 * i, 34 * i, 17, 17, 100, -30, 3)) for i in (1, 2)], dx=-30, dy=-34)


_POUND = [[16, 20], [4, 28], [-9, 20], [-6, 0], [-14, -24], [18, -24]]


def pound_shower(k=0):
    """Coins with a pound sign, falling."""
    drop = (0, -16)[k % 2]
    out = []
    for x, y, s in ((-60, 34, .82), (10, -24, 1.05), (66, 46, .7)):
        out += arrange([(0, arc(0, 0, 44, 44, 0, 360, 9)), (1, _POUND), (1, [[-16, 1], [8, 1]])], scale=s, dx=x, dy=y + drop * (1 if x else -1))
    return out


def crew_row(k=0):
    """Heads and shoulders in a row: three, then five."""
    n = (3, 5)[k % 2]
    w = 190 / n
    out = []
    for i in range(n):
        x, y = -95 + w * (i + .5), (10 if i % 2 else -6)
        s = w * .5
        out += [(1 if i == n // 2 else 0, arc(x, y + s * .75, s * .42, s * .5, 0, 360, 6)),
                (1 if i == n // 2 else 0, [[x - s * .9, y - s * 1.1], [x - s * .7, y - s * .1], [x + s * .7, y - s * .1], [x + s * .9, y - s * 1.1]])]
    return out


def telly(k=0):
    """A television on its legs: 0 snow, 1 a man on the screen."""
    out = [(0, [[-86, -58], [-86, 50], [86, 50], [86, -58], [-86, -58]]), (1, [[-44, 96], [0, 50], [48, 92]]), (0, [[-50, -58], [-62, -92]]), (0, [[50, -58], [62, -92]]),
           (0, [[54, 38], [54, -46]]), (1, _dot(70, 22, 7, 4))]
    if k % 2 == 0:
        return out + [(1, [[-74 + 20 * i, y + (9 if i % 2 else -9)] for i in range(7)]) for y in (18, -24)]
    return out + arrange([(1, arc(0, 34, 15, 17, 0, 360, 6)), (1, [[-44, 40], [-20, 6], [20, 6], [44, 40]]), (1, [[0, 6], [0, -30]]), (1, [[-22, -62], [0, -30], [22, -62]])],
                         scale=.66, dx=-16, dy=0)


def packed_house(k=0):
    """A house with a head at every window; on the second step the roof lifts off."""
    lift = (0, 24)[k % 2]
    out = [(0, [[-64, 14], [-64, -90], [64, -90], [64, 14]]), (0, [[-84, 10 + lift], [0, 70 + lift], [84, 10 + lift], [-84, 10 + lift]]), (0, [[-14, -90], [-14, -50], [14, -50], [14, -90]])]
    for x, y in ((-38, -14), (0, -14), (38, -14)):
        out.append((1, _dot(x, y, 12, 6)))
    return out + [(1, [[x, 24 - 2 * abs(x) / 60], [x * 1.25, 36]]) for x in (-50, 0, 50) if k % 2]


def week_chart(k=0):
    """A week on the wall: seven boxes, three of them ticked, then all seven."""
    out = [(0, [[-98, -30], [-98, 44], [98, 44], [98, -30], [-98, -30]]), (0, [[-98, 22], [98, 22]])] + [(0, [[-98 + 28 * i, 22], [-98 + 28 * i, -30]]) for i in range(1, 7)]
    return out + [(1, [[-92 + 28 * i, -4], [-86 + 28 * i, -16], [-74 + 28 * i, 12]]) for i in range((3, 7)[k % 2])]


def dozing_head(k=0):
    """A head on a pillow, z after z."""
    z = lambda x, y, s: [[x - s, y + s], [x + s, y + s], [x - s, y - s], [x + s, y - s]]
    out = [(0, arc(-16, -10, 44, 48, 0, 360, 11)), (0, arc(-34, -4, 10, 7, 180, 360, 3)), (0, arc(2, -4, 10, 7, 180, 360, 3)), (0, _dot(-16, -34, 6, 5)),
           (0, [[-92, -34], [-80, -62], [58, -62], [70, -34]])]
    return out + [(1, z(44, 20, 9)), (1, z(66, 50, 13))] + ([(1, z(34, 84, 15))] if k % 2 else [])


def snow_cap(k=0):
    """A mountain: 0 snow on it, 1 somebody at the very top with a flag."""
    drop = (0, -30)[k % 2]
    out = [(0, [[-100, -90], [-52, -8], [-34, -26], [6, 78 + drop], [44, 0], [58, 14], [100, -90], [-100, -90]]),
           (1, [[-14, 30 + drop], [-4, 40 + drop], [6, 24 + drop], [16, 40 + drop], [26, 28 + drop]])]
    if k % 2:
        out += [(1, [[6, 48], [6, 98], [40, 86], [6, 74]])]
    return out


def rewind_arrows(k=0):
    """Back to the start: two arrowheads pointing left; they jump further left."""
    d = (12, -8)[k % 2]
    tri = lambda x: [[x, 0], [x + 66, 56], [x + 66, -56], [x, 0]]
    return [(0, tri(-70 + d)), (0, tri(-2 + d)), (1, [[-82 + d, 56], [-82 + d, -56]])] + ([(1, [[78, 40], [98, 40]]), (1, [[78, 0], [98, 0]]), (1, [[78, -40], [98, -40]])] if k % 2 else [])


def helix_strand(k=0):
    """Two strands winding round each other, a quarter turn on each step."""
    ph = math.pi / 2 * (k % 4)
    y = [-96 + 16 * i for i in range(13)]
    a = [[42 * math.sin(v / 34 + ph), v] for v in y]
    b = [[-x, v] for x, v in a]
    return [(0, a), (1, b)] + [(1, [a[i], b[i]]) for i in range(0, 13, 2) if abs(a[i][0]) > 9]


def needle_thread(k=0):
    """A needle pulling a thread through a seam of stitches."""
    d = (0, 14)[k % 2]
    out = [(0, [[-60 + d, -20], [52 + d, 76], [70 + d, 80], [62 + d, 64], [-60 + d, -20]]), (1, [[60 + d, 72], [30, 92], [-20, 66], [-50, 84], [-84, 50], [-70, 0], [-84, -52]])]
    return out + [(1, [[-84 + 30 * i, -52], [-68 + 30 * i, -52]]) for i in range(6)] + [(0, [[-98, -78], [98, -78]])]


def blown_kiss(k=0):
    """A mouth, and a heart that leaves it."""
    lips = [[-70, -20], [-30, 14], [-12, 18], [0, 8], [12, 18], [30, 14], [70, -20], [30, -56], [0, -64], [-30, -56], [-70, -20]]
    out = [(0, lips), (0, [[-70, -20], [-20, -16], [0, -22], [20, -16], [70, -20]])]
    s, x, y = ((.24, 22, 52), (.42, 40, 60))[k % 2]
    return out + arrange([(1, icons.heart(1)[0][1])], scale=s, dx=x, dy=y)


def new_handset(k=0):
    """A phone fresh out of the box: 0 a star on it, 1 ringing."""
    out = [(0, [[-40, -84], [-46, -78], [-46, 78], [-40, 84], [40, 84], [46, 78], [46, -78], [40, -84], [-40, -84]]), (0, [[-14, 72], [14, 72]])]
    if k % 2 == 0:
        return out + arrange(icons.sparkle(0), scale=.36)
    return arrange(out, turn=12) + [(1, arc(0, 0, r, r, a, a + 44, 3)) for r in (72, 92) for a in (-10, 170)]


def top_step(k=0):
    """A flight of steps: 0 half way, 1 at the top with both arms up."""
    x, y = ((-10, -34), (68, 10))[k % 2]
    stairs = [[-98, -90], [-98, -70], [-58, -70], [-58, -52], [-22, -52], [-22, -34], [10, -34], [10, -12], [46, -12], [46, 10], [98, 10], [98, -90], [-98, -90]]
    arms = [[-20, 52], [0, 40], [20, 52]] if k % 2 else [[-16, 18], [0, 40], [18, 20]]
    man = [(1, _dot(0, 58, 11, 6)), (1, arms), (1, [[0, 46], [0, 20], [-10, 0]]), (1, [[0, 20], [10, 0]])]
    return [(0, stairs)] + arrange(man, dx=x, dy=y)


def dark_shades(k=0):
    """Sunglasses: 0 plain, 1 with rings of light in both lenses."""
    lens = lambda s: [[8 * s, 22], [20 * s, -20], [52 * s, -34], [84 * s, -18], [92 * s, 28], [8 * s, 22]]
    out = [(0, lens(-1)), (0, lens(1)), (0, [[-8, 14], [0, 20], [8, 14]]), (0, [[-92, 28], [-100, 34]]), (0, [[92, 28], [100, 34]])]
    if k % 2 == 0:
        return out + [(1, [[24 * s + 14, 12], [24 * s + 2, -10]]) for s in (-2, 2)]
    return out + [(1, _dot(50 * s, 0, r, 6)) for s in (-1, 1) for r in (20, 9)]


def breakfast_tray(k=0):
    """Breakfast brought to you: an egg on a plate, a steaming cup."""
    s = (-5, 5)[k % 2]
    return [(0, [[-98, -44], [-84, -62], [84, -62], [98, -44], [-98, -44]]), (0, arc(-38, -30, 48, 14, 180, -180, 10)), (1, arc(-38, -22, 17, 15, 0, 180, 5)),
            (0, [[26, 12], [32, -40], [66, -40], [72, 12], [26, 12]]), (0, arc(72, -10, 16, 14, 80, -80, 4)),
            *[(1, [[x, 24], [x + s, 42], [x - s, 60], [x + s, 78]]) for x in (38, 58)]]


def jet_liner(k=0):
    """An airliner from the side: 0 level, 1 climbing, its lights streaming behind."""
    hull = [[-92, 8], [-98, 48], [-78, 48], [-56, 16], [58, 16], [88, 4], [96, -8], [80, -18], [-70, -18], [-92, 8]]
    wing = [[4, -4], [-34, -56], [-14, -56], [40, -4], [4, -4]]
    out = [(0, hull), (0, wing)] + [(1, [[x, 6], [x + 12, 6]]) for x in (-40, -16, 8, 32)]
    return arrange(out, turn=(4, 24)[k % 2]) + ([(1, [[-60, -72], [-98, -90]]), (1, [[-20, -76], [-62, -98]])] if k % 2 else [])


def cane_walker(k=0):
    """A man in a hat with a cane, taking his time."""
    d = (0, 10)[k % 2]
    legs = ([[-6, -20], [-26, -54], [-34, -94], [-18, -94]], [[-6, -20], [14, -56], [10, -94], [26, -94]]) if k % 2 == 0 else (
        [[-6, -20], [-8, -56], [-18, -94], [-2, -94]], [[-6, -20], [20, -50], [30, -92], [46, -90]])
    return [(1, arc(4, 62, 15, 16, 200, 520, 7)), (1, [[-20, 74], [28, 78]]), (1, [[-10, 76], [-8, 96], [18, 98], [20, 78]]), (0, [[0, 46], [-6, -20]]),
            (0, [[0, 40], [-24, 14], [-14, -10]]), (0, [[0, 40], [24, 18], [50 + d, 6]]), (1, [[34 + d, 2], [50 + d, 10], [58 + d, -2], [62 + 2 * d, -94]]), *[(0, p) for p in legs]]


def loving_cup(k=0):
    """A winner's cup: 0 on its own, 1 shining."""
    out = [(0, [[-46, 74], [-40, 20], [-14, -14], [-8, -48], [-34, -60], [-34, -80], [34, -80], [34, -60], [8, -48], [14, -14], [40, 20], [46, 74], [-46, 74]]),
           (0, [[-46, 60], [-78, 56], [-72, 18], [-36, 8]]), (0, [[46, 60], [78, 56], [72, 18], [36, 8]])]
    return arrange(out + ([(1, r) for r in _rays(0, 40, 90, 112, (35, 60, 90, 120, 145))] if k % 2 else [(1, [[-22, 60], [-18, 26]])]), scale=.75, dy=-14)


def push_button(k=0):
    """A big round button: 0 up, 1 hit, 2 hit again, harder."""
    k %= 3
    y = (16, -6, -14)[k]
    out = [(0, [[-90, -70], [-74, -36], [74, -36], [90, -70], [-90, -70]]), (1, [[-54, -36], *arc(0, y, 54, 34, 180, 0, 8), [54, -36]])]
    return out + [(1, r) for r in _rays(0, -20, 78, (0, 98, 114)[k], range(30, 151, (120, 30, 20)[k]))] * (k > 0)


def club_ball(k=0):
    """A mirror ball on its chain, throwing beams."""
    out = [(0, [[0, 100], [0, 72]]), (0, arc(0, 20, 52, 52, 90, 450, 12)), (0, [[-46, 44], [46, 44]]), (0, [[-52, 20], [52, 20]]), (0, [[-46, -4], [46, -4]]),
           (0, arc(0, 20, 22, 52, 90, 450, 8))]
    return arrange(out + [(1, r) for r in _rays(0, 20, 64, 116, ((200, 230, 260, 290, 320, 350), (185, 215, 245, 275, 305, 335))[k % 2])], scale=.86, dy=2)


def laced_trainer(k=0):
    """A trainer: 0 on the floor, 1 on its toes and moving."""
    shoe = [(0, [[-88, -34], [-92, 44], [-46, 48], [-28, 20], [22, -4], [76, -12], [92, -34], [-88, -34]]), (0, [[-88, -34], [-88, -52], [92, -52], [92, -34]]),
            *[(1, [[-34 + 18 * i, 26 - 9 * i], [-20 + 18 * i, 42 - 10 * i]]) for i in range(4)], (1, [[-76, 40], [-70, 8], [-90, 4]])]
    return shoe if k % 2 == 0 else arrange(shoe, turn=-24, scale=.92) + [(1, [[-98, y], [-72, y]]) for y in (-20, -44, -68)]


def gem_band(k=0):
    """A ring with a stone in it that catches the light."""
    gem = [[-26, 58], [-14, 76], [14, 76], [26, 58], [0, 28], [-26, 58], [26, 58]]
    out = [(0, arc(0, -30, 56, 56, 100, 440, 14)), (0, arc(0, -30, 44, 44, 100, 440, 12)), (1, gem)]
    return out + ([(1, r) for r in _rays(0, 56, 38, 50, (20, 55, 90, 125, 160))] if k % 2 else [])


def rope_chain(k=0):
    """A heavy chain round a neck with a cut stone hanging from it; it swings."""
    s = (-7, 7)[k % 2]
    pts = [[-70 + 140 * i / 10, 88 - 118 * math.sin(math.pi * i / 10) ** .8] for i in range(11)]
    links = [(0, arc(x, y, 9, 9, 0, 360, 4)) for x, y in pts[:4] + pts[7:]]
    gem = [[-28, -44], [-14, -28], [14, -28], [28, -44], [0, -86], [-28, -44], [28, -44]]
    return links + [(0, pts[3:8])] + arrange([(1, gem)], dx=s) + [(1, r) for r in _rays(s, -50, 44, 58, (10, 170))]


def evening_suit(k=0):
    """Black tie: 0 the shirt front and the bow, 1 the whole man in outline."""
    bow = [(1, [[0, 34], [-24, 48], [-24, 20], [0, 34], [24, 48], [24, 20], [0, 34]])]
    if k % 2 == 0:
        return arrange([(0, [[-92, -90], [-80, 26], [-26, 52], [0, -62], [26, 52], [80, 26], [92, -90]]), (0, [[-26, 52], [-50, 6], [-34, -4], [0, -62]]), (0, [[26, 52], [50, 6], [34, -4], [0, -62]]),
                        *bow, (1, _dot(0, 2, 4, 4)), (1, _dot(0, -24, 4, 4))])
    return [(0, arc(0, 76, 16, 19, 0, 360, 8)), (0, [[-34, 46], [-46, -10], [-30, -14], [-26, 16], [-22, -92], [-4, -92], [0, -24], [4, -92], [22, -92], [26, 16], [30, -14], [46, -10], [34, 46], [-34, 46]]),
            *arrange(bow, scale=.5, dy=30)]


def lamp_road(k=0):
    """A road running away between street lamps; the white line comes towards you."""
    out = [(0, [[-96, -96], [-10, 26]]), (0, [[96, -96], [10, 26]])]
    for i in range(3):
        a, b = ((.06, .2), (.36, .54), (.7, .92))[i] if k % 2 == 0 else ((.0, .1), (.2, .36), (.54, .74))[i]
        out.append((1, [[0, 26 - 122 * a], [0, 26 - 122 * b]]))
    for s in (-1, 1):
        for x, y, h in ((92, -40, 128), (44, 6, 60)):
            out.append((0, [[s * x, y], [s * x, y + h], [s * (x - h * .22), y + h]]))
            out.append((1, _dot(s * (x - h * .24), y + h - h * .07, h * .06, 4)))
    return out


def long_ball(k=0):
    """A ball knocked out of the park, its path behind it."""
    d = (0, 10)[k % 2]
    path = [[-98, -86], [-66, -22], [-26, 18], [10, 34]]
    return [(1, path), (0, arc(46 + d, 40 + d, 40, 40, 0, 360, 12)), (0, arc(16 + d, 40 + d, 32, 36, 50, -50, 4)), (0, arc(76 + d, 40 + d, 32, 36, 130, 230, 4)),
            (1, [[-60, -70], [-34, -34]]), (1, [[-20, -40], [4, -14]])]


def high_seat(k=0):
    """A high-backed chair, and then somebody sitting in it, legs crossed."""
    out = [(0, [[-44, -30], [-44, 84], [0, 98], [44, 84], [44, -30]]), (0, [[-68, -92], [-68, 6], [-44, 10]]), (0, [[68, -92], [68, 6], [44, 10]]), (0, [[-68, -30], [68, -30]]), (0, [[-68, -56], [68, -56]])]
    if k % 2:
        out += [(1, arc(0, 56, 14, 16, 0, 360, 7)), (1, [[-60, 8], [-24, 34], [24, 34], [60, 8]]), (1, [[0, 36], [0, -24], [40, -26], [24, -84]]), (1, [[0, -24], [-24, -40], [30, -50]])]
    return out


def bird_above(k=0):
    """A bird seen from over its back, the ground turning in rings beneath it."""
    d = (0, 16)[k % 2]
    wing = [[0, 34], [30, 26 + d], [62, 34 + d], [96, 4 + d], [60, 8 + d], [28, -4], [10, -14]]
    out = [(0, [*wing, [16, -54], [0, -44], [-16, -54], *[[-x, y] for x, y in wing[::-1]]]), (0, [[-8, 34], [0, 54], [8, 34]])]
    return out + [(1, arc(0, 0, r, r, a, a + 70, 4)) for r in (72, 98) for a in (55 + 20 * (k % 2), 235 + 20 * (k % 2))]


def gold_sax(k=0):
    """A saxophone, notes coming out of the bell."""
    body = [[-46, 88], [-22, 92], [-8, 74], [-14, -40], [0, -68], [30, -66], [40, -40], [34, 8], [70, 22], [62, -46], [36, -92], [-10, -94], [-40, -60], [-28, 66], [-46, 76]]
    keys = [(1, _dot(-20, y, 6, 4)) for y in (44, 16, -12)]
    note = lambda x, y: [(1, _dot(x, y, 7, 5)), (1, [[x + 7, y], [x + 7, y + 32], [x + 20, y + 24]])]
    return [(0, body), *keys, *note(58, 40), *(note(26, 60) if k % 2 else [])]


def card_sleeve(k=0):
    """A shirt cuff with cards coming out of it: one, then a fan of four."""
    cuff = [(0, [[-98, -84], [-60, -98], [-6, -38], [-42, -2], [-98, -56]]), (0, [[-24, -58], [-60, -20]]), (1, _dot(-44, -42, 5, 4))]
    card = lambda t, d: arrange([(0, [[-20, -30], [-20, 30], [20, 30], [20, -30], [-20, -30]]), (1, [[0, 14], [10, 0], [0, -14], [-10, 0], [0, 14]])],
                                dx=-24 + d * math.cos(math.radians(t)), dy=-22 + d * math.sin(math.radians(t)), turn=t - 90)
    return cuff + [p for t in ((45,), (92, 60, 28, -4))[k % 2] for p in card(t, (56, 88)[k % 2])]


def crescent_stars(k=0):
    """A crescent moon and three stars; the stars change places."""
    moon = [*arc(-14, 0, 78, 78, 60, 300, 11), *arc(26, 0, 68, 68, 266, 94, 8)]
    stars = ((56, 56, .2), (84, 0, .14), (52, -44, .24)) if k % 2 == 0 else ((50, 40, .26), (88, 22, .18), (64, -56, .16))
    return [(0, moon), *[p for x, y, s in stars for p in arrange([(1, icons.sparkle(0)[0][1])], scale=s, dx=x, dy=y)]]


def africa(k=0):
    """The continent in one line, a ring spreading from it on the second step."""
    out = [(0, [[-62, 62], [-30, 82], [2, 86], [8, 74], [40, 72], [52, 62], [66, 22], [92, 18], [80, -6], [54, -32], [52, -52], [36, -66], [18, -96], [0, -96],
                [-10, -58], [-6, -34], [-20, -10], [-26, 4], [-52, 0], [-78, 18], [-80, 38], [-62, 62]]), (0, [[70, -44], [78, -58], [68, -78], [62, -60], [70, -44]])]
    return out + ([(1, _dot(4, 10, 14, 6)), (1, _dot(4, 10, 30, 9))] if k % 2 else [(1, _dot(4, 10, 12, 6))])


def flame_floor(k=0):
    """Low flames along the ground, leaning one way and then the other."""
    d = (-7, 7)[k % 2]
    return [(i % 2, [[x - 16, -96], [x - 18, -78], [x + d, (-34, -52)[(i + k) % 2]], [x + 16, -76], [x + 16, -96]]) for i, x in enumerate((-80, -40, 0, 40, 80))]


MINE = {
    "force_dancer": icons.Icon(force_dancer, 6, {11: 90}, "a dancer: a low crossed-wrist shuffle left and right, palms shoved out, arms up, one arm held out, flexing"),
    "horseshoe_pair": icons.Icon(horseshoe_pair, 4, {11: 90}, "two horseshoe magnets: straining nose to nose, flung apart, drawn in, snapped together"),
    "uk_socket": icons.Icon(uk_socket, 2, {11: 70}, "a three-pin wall socket, off and then sparking"),
    "yanked_plug": icons.Icon(yanked_plug, 2, {11: 90}, "a three-pin plug, then pulled out with a spark"),
    "held_stones": icons.Icon(held_stones, 4, {6: 160}, "stones held on two orbits, a step further round each time"),
    "fanned_notes": icons.Icon(fanned_notes, 2, {11: 90}, "one banknote, then three fanned out"),
    "pound_shower": icons.Icon(pound_shower, 2, {11: 90}, "three pound coins falling"),
    "crew_row": icons.Icon(crew_row, 2, {11: 70}, "heads and shoulders in a row, three and then five"),
    "telly": icons.Icon(telly, 2, {11: 60}, "a television on legs: snow, then a man on the screen"),
    "packed_house": icons.Icon(packed_house, 2, {11: 90}, "a house with a head at every window; the roof lifts off"),
    "week_chart": icons.Icon(week_chart, 2, {11: 60}, "a week in seven boxes, three ticked and then all of them"),
    "dozing_head": icons.Icon(dozing_head, 2, {11: 70}, "a head on a pillow, z after z"),
    "snow_cap": icons.Icon(snow_cap, 2, {11: 60}, "a snowy mountain, then a flag on its top"),
    "rewind_arrows": icons.Icon(rewind_arrows, 2, {11: 60}, "two arrowheads pointing left that jump further left"),
    "helix_strand": icons.Icon(helix_strand, 4, {8: 160}, "a double helix winding a quarter turn a step"),
    "needle_thread": icons.Icon(needle_thread, 2, {11: 70}, "a needle pulling thread through a seam"),
    "blown_kiss": icons.Icon(blown_kiss, 2, {11: 90}, "lips, and a heart leaving them"),
    "new_handset": icons.Icon(new_handset, 2, {11: 90}, "a phone with a star on its screen, then ringing"),
    "top_step": icons.Icon(top_step, 2, {11: 60}, "a man half way up a flight of steps, then at the top"),
    "dark_shades": icons.Icon(dark_shades, 2, {11: 80}, "sunglasses, then rings of light in both lenses"),
    "breakfast_tray": icons.Icon(breakfast_tray, 2, {11: 80}, "a tray with an egg and a steaming cup"),
    "jet_liner": icons.Icon(jet_liner, 2, {11: 70}, "an airliner, level and then climbing"),
    "cane_walker": icons.Icon(cane_walker, 2, {11: 70}, "a man in a hat walking with a cane"),
    "loving_cup": icons.Icon(loving_cup, 2, {8: 160}, "a winner's cup, then shining"),
    "push_button": icons.Icon(push_button, 3, {11: 90}, "a big button: up, hit, hit harder"),
    "club_ball": icons.Icon(club_ball, 2, {8: 170}, "a mirror ball throwing beams"),
    "laced_trainer": icons.Icon(laced_trainer, 2, {11: 80}, "a trainer standing, then on its toes"),
    "gem_band": icons.Icon(gem_band, 2, {8: 160}, "a ring with a stone that catches the light"),
    "rope_chain": icons.Icon(rope_chain, 2, {11: 80}, "a heavy chain with a cut stone, swinging"),
    "evening_suit": icons.Icon(evening_suit, 2, {11: 60}, "black tie: the shirt front, then the whole man"),
    "lamp_road": icons.Icon(lamp_road, 2, {11: 70}, "a road between street lamps, its white line running at you"),
    "long_ball": icons.Icon(long_ball, 2, {11: 90}, "a ball knocked out of the park"),
    "high_seat": icons.Icon(high_seat, 2, {11: 60}, "a high-backed chair, then a man in it"),
    "bird_above": icons.Icon(bird_above, 2, {11: 90}, "a bird seen from above, rings turning on the ground below"),
    "gold_sax": icons.Icon(gold_sax, 2, {11: 90}, "a saxophone with notes leaving the bell"),
    "card_sleeve": icons.Icon(card_sleeve, 2, {11: 70}, "a cuff with one card, then a fan of four coming out of it"),
    "crescent_stars": icons.Icon(crescent_stars, 2, {11: 70}, "a crescent moon and three stars that change places"),
    "africa": icons.Icon(africa, 2, {11: 60}, "the African continent, then a ring spreading from it"),
    "flame_floor": icons.Icon(flame_floor, 2, {11: 130}, "low flames leaning one way and then the other"),
}
_TAGS = {"force_dancer": (4, {"people", "music", "party"}), "horseshoe_pair": (3, {"playful"}), "uk_socket": (3, {"playful"}),
         "yanked_plug": (3, {"playful"}), "held_stones": (3, {"calm"}), "crew_row": (3, {"people"}), "club_ball": (4, {"party", "music"}), "gold_sax": (3, {"music"}),
         "crescent_stars": (1, {"calm"}), "blown_kiss": (2, {"playful"}), "dozing_head": (1, {"calm"}), "packed_house": (4, {"party", "place"})}
icons.add(MINE, {name: _TAGS.get(name, (2, {"playful"})) for name in MINE})
P = icons.icon


# --- the voice ----------------------------------------------------------------------------------------------------------

# (bar, beat) at which each line starts, in the page's order. Every rhyme of a verse falls on beat 3 of its line's bar.
CHORUS = ((0, -.5), (1, 1.5), (2, 1.25), (4, .5), (6, 1), (6, 3.75))
VERSE_1 = ((7, 3.5), (9, 1.5), (10, 1.25), (11, 1.5), (12, 2), (13, 1.25), (14, 2.25), (15, 1.25), (16, 1.25), (17, 1.25), (18, 1.25), (19, 1),
           (20, 1.25), (21, 1), (22, 1.25), (23, 1))
VERSE_2 = ((32, 1.75), (33, 1.5), (34, 1.5), (35, 1), (36, 1.25), (37, 1), (38, 1), (39, 1), (40, 1), (41, 1), (42, 1))
VERSE_3 = ((52, 1), (53, 1), (54, 1), (55, 1), (56, 1), (57, 1.25), (58, 1), (59, 1), (60, 1.25), (61, 1.25), (62, 1.5), (63, 1.25), (64, 1.25),
           (65, 1), (66, 1), (67, 1))
RHYME = 3


def onsets() -> list[tuple[str, float, float]]:
    lines = lambda name, at, first=0: [(f"{name} line {i + 1}", first + n, beat) for i, (n, beat) in enumerate(at)]
    return ([("tag 1", 3, 3.5), ("tag 2", 6, 1.5)] + lines("verse 1", VERSE_1) + lines("chorus 1", CHORUS, 24) + lines("verse 2", VERSE_2)
            + lines("chorus 2", CHORUS, 44) + lines("verse 3", VERSE_3) + lines("chorus 3", CHORUS, 68))


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line of the page with the bar it is sung on. The page has no headers, so its lines are dealt out in order."""
    page = lyrics_source() if lyrics is None else lyrics
    head, _, rest = page.partition("\n")
    sections, _ = parse_lyrics(rest if TITLE.lower() in head.lower() else page, tags={})       # the page opens on "Artist - Title"
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    table = onsets()
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=lines[i] if i < len(lines) else None, yours=i < len(lines), role=role)
            for i, (role, n, beat) in enumerate(table)]
    return rows, [f"expected {len(table)} lines, found {len(lines)}"] if lines and len(lines) != len(table) else []


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """One row a line: where it is sung, and the line itself only on the owner's own screen (words=True)."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:18} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {(s.text or '') if words else len(s.text or '')}" for s in rows] + notes)


# bar: (row of the page, place in the row, digest). An edited page, or none, gives no word and the picture is drawn larger.
WORDS = {14: (9, -1, "0afa5bb5d5f1"), 25: (20, -1, "686f746a95b6"),
         30: (23, -1, "176473d73133"), 32: (25, -1, "fad900280ce5"), 37: (30, -1, "dc8ffdbf2736"), 50: (40, -1, "176473d73133"),
         63: (53, -1, "52a39733bfab")}


def token(rows: list[Slot], n: int) -> str | None:
    if n not in WORDS:
        return None
    row, place, digest = WORDS[n]
    words = re.findall("[a-z0-9]+", (rows[row - 1].text or "").lower())
    if -len(words) <= place < len(words) and hashlib.sha256(words[place].encode()).hexdigest()[:12] == digest:
        return words[place].upper()
    return None


# --- light that pushes --------------------------------------------------------------------------------------------------

def tinted(colors) -> list[int]:
    table = {"white": m.WHITE, "red": m.RED, "green": m.GREEN, "yellow": m.GOLD, "blue": m.BLUE}
    return [table[c] for c in colors]


def in_drum_time(specs: list[tuple], beats: float = 4) -> list:
    """Steps cut on the drums (kick, snare, bass, bass, kick, snare), each edge on the tenth nearest its true time. Three steps make
    the first half of the bar."""
    cuts, t = [0], 0
    for i in range(len(specs)):
        t += DRUMS[i % 6]
        cuts.append(t)
    edges = [round(10 * beats * BEAT * c / cuts[-1]) for c in cuts]
    scenes = [m.Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def push(colors, k=0):
    """The field going off: every drum throws a ring further out than the last, and the snares crack it into a star."""
    a, b = tinted(colors)[:2]
    pics = ((m.RING, m.DASH_RING, m.SUN, m.WAVY_RING, m.RING, m.SAW_RING), (m.WAVY_RING, m.IRIS, m.SUN, m.DASH_RING, m.RING, m.SUN),
            (m.RING, m.SAW_RING, m.IRIS, m.RING, m.WAVY_RING, m.SUN))[k % 3]
    return [m.spec(p, "arcs", color=(a, b, a, a, a, b)[i], size=(110, 45, 0, 0, 90, 0)[i], rotate=(226, 238, 246)[k % 3], zoom=(0, 232, 0, 222, 0, 240)[i],
                   wave=(0, 190, 0, 210, 0, 200)[i], hmove=(0, 214, 0)[k % 3], vmove=(222, 0, 214)[k % 3]) for i, p in enumerate(pics)]


def shove(colors, k=0):
    """Two sheets of light forced apart, from touching to the walls, then slapped down again on the kick."""
    a, b = tinted(colors)[:2]
    turn = (64, 32, 48)[k % 3]
    return [m.spec(m.RAILS, color=(a, a, a, b, a, b)[i], size=(210, 130, 60, 0, 150, 0)[i], rotate=turn, wave=(0, 200, 0, 215, 0, 230)[i],
                   hmove=(0, 218)[k % 2], vmove=(222, 0)[k % 2]) for i in range(6)]


def poles(colors, k=0):
    """Two points of light that refuse to meet: nose to nose, thrown apart, turned round."""
    a, b = tinted(colors)[:2]
    return [m.spec((m.HOURGLASS, m.HOURGLASS, m.BLADES)[(i // 2 + k) % 3], color=(a, b)[i % 2], size=(120, 0, 80, 20, 110, 0)[i],
                   rotate=(64, 56, 32, 24, 48, 40)[i], hmove=(224, 0)[k % 2], vmove=(0, 226)[k % 2], zoom=228) for i in range(6)]


def stones(colors, k=0):
    """Small rings held at arm's length, going round."""
    a, b = tinted(colors)[:2]
    pics = (m.FOUR_RINGS, 35, 38)
    return [m.spec(pics[(i // 2 + k) % 3], "arcs", color=(a, b)[i % 2], size=(70, 0, 40, 0, 60, 0)[i], rotate=(222, 242)[k % 2], zoom=(0, 205)[k % 2], hmove=196, vmove=(0, 190)[k % 2])
            for i in range(6)]


def crackle(colors, k=0):
    """Current jumping: zigzags and shards, a flash of dark between them."""
    a, b = tinted(colors)[:2]
    lit = [m.spec(p, color=c, rotate=r, hmove=214, zoom=196) for p, c, r in ((m.ZIGZAG, a, 64), (m.SHARDS, b, 40), (m.STAIRS, a, 20), (m.ZIGZAG, b, 34))]
    return m.strobe([lit[(i // 2 + k) % 4] for i in range(8)])


def shield(colors, k=0):
    """One ring, breathing: the field with nothing pushing on it."""
    a, b = tinted(colors)[:2]
    return [m.spec((m.RING, m.WAVY_RING)[(i + k) % 2], "arcs", color=(a, a, b)[i], size=(70, 30, 0)[i], rotate=156, zoom=150, wave=(140, 0)[k % 2], vmove=172) for i in range(3)]


OWN = {f.__name__: f for f in (push, shove, poles, stones, crackle, shield)}
EVEN = ("crackle",)


# --- drawing ------------------------------------------------------------------------------------------------------------

def letters(text: str, colors, budget: int, y: float = 0, height: float = 150, width: float = 300, x: float = 0) -> list:
    scheme = "+".join(colors)
    m.SCHEMES.setdefault(scheme, tuple(colors))
    return art.shift(m.lettering(text, "Futural", scheme, height, y=y, budget=budget, width=width), dx=x)


def rings(count: int, colors, first: float = 200, last: float = 334, corners: int = 14, turn: float = 0) -> list:
    """The field: `count` rings between two radii, each broken once, the break a little further round every time."""
    out = []
    for i in range(count):
        r = last if count == 1 else first + (last - first) * i / (count - 1)
        start = 70 + turn + 47 * i
        out += icons.render([(0, arc(0, 0, r, r, start, start + 322, corners))], (colors[i % len(colors)],), 100)
    return out


def ripples(colors, y: float, wide: float = 300) -> list:
    """A pair of brackets of light pushing outwards on either side of a word."""
    return icons.render([(0, arc(s * (wide - 52), y, 44, 105, 52 if s > 0 else 128, -52 if s > 0 else 232, 4)) for s in (-1, 1)], colors, 100)


def in_the_field(k: int, count: int, body, ring, size: float = 170, **how) -> list:
    """The dancer in the middle of the field."""
    return P("force_dancer", k, body, size) + rings(count, ring, **how)


def stay_far_away(colors, budget: int, far: float = 0) -> list:
    """The rest of the title on three lines, the middle word stretched to the walls."""
    stay, far_, away = re.findall("[A-Z]+", TITLE.upper())[1:]
    each = budget // 11
    out = letters(stay, colors[:1], each * 4, 215, 120, 190)
    for i, letter in enumerate(far_):
        out += letters(letter, (colors[1 % len(colors)],), each, 0, 135, x=(-250 + 20 * far, 0, 250 - 20 * far)[i])
    return m.hard_fit(out + letters(away, (colors[2 % len(colors)],), each * 4, -215, 120, 220), budget)


def haze_drops() -> tuple:
    rng = random.Random("energy-stay-far-away")
    return tuple(n for n in RETURNS if rng.random() < 1 / 3)


HAZE_RETURNS = haze_drops()


# --- the score ----------------------------------------------------------------------------------------------------------

AWAY = {8: 142, 11: 90}                       # lands face on and has swung edge on about two beats later, as the next one comes
FULL_BASS = ((12, 16), (20, 24), (28, 32), (36, 40), (44, 76))
GAP = 0.41                                    # the projector's 0.3 s, and 0.11 s to spare on every send


def swung(n: float, move: dict, points: list) -> dict:
    """The same move, harder, where the whole bass is playing: a deeper, quicker ripple and a brisker turn. What only rippled is pushed
    away as well: it lands face on and swings off, a tall picture round its spine and a wide one over the top, edge on after about two
    beats, as the next one lands. Letters never come here."""
    if not any(a <= n < b for a, b in FULL_BASS):
        return move
    if not {6, 7, 8} & set(move):
        xs, ys = [p[0] for p in points], [p[1] for p in points]
        move = move | {8 if max(ys) - min(ys) >= max(xs) - min(xs) else 7: 132}
    return {i: min(235, v + 75) if i == 11 else min(225, v + 14) for i, v in ({11: 60} | move).items()}


class Score(m.Score):
    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed = rows, []

    def free(self, n: float, beat: float) -> int:
        return self.room(bar(n, beat) - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, still: bool = False, **tags):
        """One picture, whole on its word. still: it stays where it lands (a swung map pin would cross the room, a swung palm would close up)."""
        reach = art.frame_bounds(points)
        if reach > art.PROJECTOR_LIMIT:
            points = art.shift(points, scale=(art.PROJECTOR_LIMIT - 1) / reach)
        if len(points) > self.free(n, beat):
            self.missed.append(f"{where(bar(n, beat))} {label}: {len(points)} points, room for {self.free(n, beat)}")
            return None
        return self._add(show.frame(bar(n, beat), label, points, move if text or still else swung(n, move, points)), text=text, picture=True, **tags)

    def tell(self, n: int, beat: float, label: str, name: str, k: int, colors, move: dict, size: float = 300, **how):
        """A picture with the line's own word under it when the page has that word, the picture alone and larger when not."""
        said = token(self.rows, n)
        if said:
            points = P(name, k, colors, 180, y=122, **how)
            budget = self.free(n, beat) - len(points)
            if m.readable(said, "Futural", budget):
                points += letters(said, colors[-1:], budget, -215, 130)
                return self.pic(n, beat, label, points, {11: 95}, said, word=True)
            self.missed.append(f"{where(bar(n, beat))} {label}: no room for its word ({budget})")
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
        """One of this song's own patterns, cut on the drums."""
        specs = OWN[name](("white", "yellow") if rainbow else colors, k)
        if rainbow:
            specs = m.also(m.tint(specs, m.OWN), flow=(205, 240)[k % 2])
        if name in EVEN:
            scenes = G.fit(specs[:round(2 * beats)], beats)
        else:
            scenes = in_drum_time(specs[:3] if beats <= 2 else specs, beats)
        return self.list(n, beat, f"{name} {k}{', every colour' if rainbow else ''}", scenes, look=f"own:{name}")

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


def field_is_lit(s: Score) -> None:
    """Bars 0-7: no picture. One ring in the air, then sheets forced apart, then crossed planes and a corkscrew of light."""
    b = ("blue", "white")
    s.move(0, 0, "shield", b, 0)
    s.line(1, 0, "haze:light_sheet_sweep", b)
    s.move(2, 0, "shove", b, 0)
    s.line(3, 0, "haze:three_planes", b)
    s.move(4, 0, "shove", ("blue", "blue"), 1)
    s.line(5, 0, "haze:scissor_planes", b, 2)
    s.move(5, 2, "stones", b, 0, 2)
    s.line(6, 0, "haze:corkscrew", b)
    s.move(7, 0, "push", b, 0, 2)
    s.dark(bar(7, 2), "a breath before the first line")


def no_drums(s: Score) -> None:
    """Bars 8-11: the voice and a few notes. Blue and white, two pictures a bar."""
    c = ("white", "blue")
    s.pic(8, 0, "one banknote", P("fanned_notes", 0, c, 280), {11: 120})
    s.pic(8, 1.5, "three, fanned", P("fanned_notes", 1, c, 310), {8: 146, 11: 70})
    s.pic(8, 3.25, "pound coins, falling", P("pound_shower", 0, c, 310), {11: 160})
    s.pic(9, 1.5, "a pair of eyes", P("eyes", 0, c, 310), {7: 146, 11: 90})
    s.pic(9, 3, "the crew: three", P("crew_row", 0, c, 310), {11: 130})
    s.pic(10, 1.25, "the crew: five", P("crew_row", 1, c, 325), {11: 170})
    s.line(10, 3, "logo:knot_hexagon", ("white", "blue"))
    s.pic(11, .75, "he is on the telly", P("telly", 1, c, 315), {11: 110})


def verse_1(s: Score) -> None:
    """Bars 12-23: lime. Every line gets the thing it names, whole on the rhyme."""
    c = ("green", "yellow")
    w = ("white", "green")
    s.returns(12, "push", c, 0, 2)
    s.pic(12, 1.75, "a head at every window", P("packed_house", 0, w, 300), {11: 90})
    s.pic(12, 3.5, "the roof lifts", P("packed_house", 1, c, 320), {11: 190})
    s.pic(13, 1.25, "a week, three days gone", P("week_chart", 0, w, 325), {11: 110})
    s.pic(13, 3, "all seven", P("week_chart", 1, c, 325), {7: 142, 11: 90})
    s.move(14, .75, "stones", c, 1, 2)
    s.tell(14, 2.75, "a head on a pillow", "dozing_head", 1, w, {11: 130})
    s.pic(15, .4, "and the pounds come down", P("pound_shower", 1, ("yellow", "green"), 320), {11: 190})
    s.pic(15, 1.75, "a mountain", P("snow_cap", 0, w, 325), {11: 110})
    s.pic(15, 3.25, "the very top, a flag on it", P("snow_cap", 1, c, 325), {11: 150})

    b = ("blue", "white")
    s.pic(16, 1.25, "back to the start", P("rewind_arrows", 0, ("white", "blue"), 300), {11: 120})
    s.pic(16, 3, "further back", P("rewind_arrows", 1, b, 320), {8: 150, 11: 80})
    s.move(17, .75, "poles", b, 0, 2)
    s.pic(17, 2.75, "somebody talking straight", P("bubble", 1, ("white", "blue"), 310), {11: 170})
    s.pic(18, .75, "a helix, winding", P("helix_strand", 0, ("white", "blue"), 330), {8: 176})
    s.pic(18, 2.5, "a needle through a seam", P("needle_thread", 0, ("white", "blue"), 320), {11: 140})
    s.pic(19, .75, "a door, wide open", P("door", 2, ("white", "blue"), 320), AWAY)
    s.pic(19, 2.25, "two empty hands", P("hands", 0, ("white", "green"), 330), {11: 200})

    s.move(20, 0, "push", c, 1, 2)
    s.pic(20, 1.75, "a mouth", P("blown_kiss", 0, w, 310), {11: 100})
    s.pic(20, 3.25, "a kiss blown across the room", P("blown_kiss", 1, ("white", "yellow"), 325), {11: 180})
    s.pic(21, 1, "a phone out of its box", P("new_handset", 0, w, 320), {8: 156})
    s.pic(21, 3, "already ringing", P("new_handset", 1, c, 325), {11: 210})
    s.move(22, 1, "crackle", c, 0, 1.75)
    s.pic(22, 2.75, "top of the stairs", P("top_step", 1, ("green", "white"), 325), {11: 130})
    s.pic(23, .5, "dark glasses", P("dark_shades", 0, w, 325), {11: 110})
    s.pic(23, 2.25, "what he sees through them: rings", P("dark_shades", 1, c, 330), {7: 146, 11: 100})


def chorus(s: Score, turn: int) -> None:
    """Three times: she calls, a heart, two magnets drawn together; then the title line, and the field throws everything out."""
    c, top = CHORUSES[turn], turn == 2
    colors = (("blue", "white"), LIME, SIX)[turn]
    body, warm = (("white", "blue"), ("white", "green"), ("white", "yellow"))[turn], (("white", "blue"), ("yellow", "green"), ("red", "yellow"))[turn]
    draw = lambda name, k, size, cols=None, **how: P(name, k, SIX, size, each=True, **how) if top else P(name, k, cols or body, size, **how)
    ring = (("blue",), LIME, SIX)[turn]

    # the call
    if turn == 0:
        s.pic(c, 0, "he holds out an arm, she is talking", P("force_dancer", 4, body, 230, x=-90, y=-40) + P("bubble", 0, ("blue", "white"), 110, x=205, y=190), {11: 90})
    else:
        s.returns(c, "push", colors, turn, 2, rainbow=top)
    s.pic(c, 1.75, "an eye", P("eye", turn, body, 300), {7: 150, 11: 90})
    s.pic(c, 3, "a heart", P("heart", 0, warm, (250, 320, 320)[turn]), ({11: 130}, AWAY, {8: 168, 11: 60})[turn])
    if turn == 0:
        s.move(c + 1, .75, "shield", colors, 1, 2)
    else:
        s.move(c + 1, .75, "stones" if turn == 1 else "poles", colors, turn, 2, rainbow=top)
    if turn == 0:
        s.tell(25, 3, "a heart, nearer", "heart", 1, ("white", "blue"), {11: 160}, 290)
    else:
        s.pic(c + 1, 3, f"a heart in {('two', 'three')[turn - 1]} rings", P("heart", 1, warm, 170) + rings(turn + 1, ring, 250, 334, 9), ({8: 160}, {8: 176})[turn - 1])
    # drawn together
    s.pic(c + 2, 1.25, "two magnets, unlike poles, drawn in", P("horseshoe_pair", 2, (("white", "blue"), ("green", "white"), ("green", "red"))[turn], 325), ({11: 110}, {11: 140}, {7: 146, 11: 120})[turn])
    s.pic(c + 2, 3, "they snap together", P("horseshoe_pair", 3, (("white", "blue"), ("green", "yellow"), ("yellow", "red"))[turn], 325), ({11: 200}, {8: 134, 11: 160}, {6: 166})[turn])
    if turn == 0:
        s.pic(c + 3, .75, "ONE RING shuts round the dancer", in_the_field(0, 1, ("white",), ("green",), 190, last=325, corners=12), {8: 138, 11: 60}, rings=1)
    else:
        s.move(c + 3, .75, ("", "shove", "stones")[turn], colors, turn, 1.75, rainbow=top)
        s.pic(c + 3, 2.5, "the road", P("lamp_road", turn, (("", ""), ("white", "yellow"), ("cyan", "yellow"))[turn], 325), {11: 140})

    # the title line: a word, the field, the rest of the title
    word = TITLE.split()[0].upper()
    if turn == 0:
        s.returns(28, "push", LIME, 2, 2)
        s.pic(28, 1.75, "ENERGY between two pushes of light", letters(word, ("yellow",), 48, 0, 190, 235) + ripples(("green",), 0, 335), {11: 110}, word)
        s.line(29, 0, "haze:sunburst_breathe" if 28 in HAZE_RETURNS else "beam:gate_rush", LIME, 2, move={6: 200})
        s.pic(29, 2, "STAY FAR AWAY, pushed to the walls", stay_far_away(("white", "green", "white"), 88), {11: 90}, "STAY FAR AWAY")
    elif turn == 1:
        s.pic(48, .5, "ENERGY, a letter lime, a letter yellow", letters(word, LIME, 88, 0, 230, 325) + m.sheets((-250, 250), "blue"), {11: 125}, word)
        s.pic(48, 2.25, "the magnets turned round: they will not touch", P("horseshoe_pair", 0, ("green", "yellow"), 320), {11: 215})
        s.pic(49, 0, "flung apart", P("horseshoe_pair", 1, ("green", "yellow"), 335), {11: 150})
        s.pic(49, 2, "STAY FAR AWAY, the other way about", stay_far_away(("yellow", "white", "green"), 90), {11: 125}, "STAY FAR AWAY")
    else:
        s.pic(72, .5, "ENERGY, a colour a letter", letters(word, SIX, 92, 0, 235, 325), {11: 130}, word)
        s.move(72, 2.5, "push", SIX, 1, 4, rainbow=True)
        s.pic(73, 2, "STAY FAR AWAY in three colours", stay_far_away(("red", "yellow", "cyan"), 110), {11: 120}, "STAY FAR AWAY")

    # a heart, the moon, the clock running
    if top:
        s.pic(74, 1.5, "THE WHOLE FIELD: five rings, a colour each, everything pushed out", in_the_field(2, 5, ("white", "yellow"), SIX, 125, first=160, last=334, corners=15),
              {6: 172}, rings=5)
        s.line(75, .5, "logo:knot_rainbow", None, move={8: 172})
        s.pic(75, 2.25, "a stopwatch in every colour", P("stopwatch", 3, SIX, 300, each=True), {8: 172})
        return
    sky = (("white", "green"), ("yellow", "white"))[turn]
    s.pic(c + 6, 1, "a heart", P("heart", 1, (("yellow",), ("white",))[turn], 180) + rings(1, (("green",), ("green",))[turn], last=300, corners=12), {8: 156, 11: 70})
    s.tell(c + 6, 3, "a crescent moon", "crescent_stars", turn, sky, {11: 140}, 325)
    if turn == 0:
        s.move(31, .75, "poles", LIME, 0, 2)
    else:
        s.pic(51, .75, "a wall socket, live", P("uk_socket", 1, ("green", "yellow"), 320), {11: 200})
    s.pic(c + 7, 2.75, "a stopwatch", P("stopwatch", 1 + turn, (("white", "yellow"), ("green", "yellow"))[turn], 300), AWAY)


def verse_2(s: Score) -> None:
    """Bars 32-43: breakfast in the air, the cane, the cup; full bass from 36; then the drums go and the wall empties."""
    b, w, c = ("white", "blue"), ("white", "green"), LIME
    s.pic(32, 1.5, "breakfast on a tray", P("breakfast_tray", 0, b, 325), {11: 130})
    s.tell(32, 3.25, "in the air", "jet_liner", 1, b, {11: 120}, 330)
    s.move(33, 1, "shove", ("blue", "white"), 2, 2)
    s.pic(33, 3, "not a word against it: a laugh", P("laugh", 1, ("white", "blue"), 290), {11: 180})
    s.pic(34, 1.25, "a man with a cane", P("cane_walker", 0, b, 325), {11: 120})
    s.pic(34, 3, "his next step", P("cane_walker", 1, b, 325), {11: 160})
    s.pic(35, 1, "a winner's cup", P("loving_cup", 1, ("white", "blue"), 310), {8: 166})
    s.line(35, 2.75, "logo:knot_diamond", ("white", "blue"))
    s.line(36, .75, "haze:helix_storm" if 36 in HAZE_RETURNS else "beam:tunnel", LIME, 2)
    s.line(36, 3, "geo:infinity", LIME, move={8: 150, 11: 80})
    s.pic(37, 1, "a big button, hit", P("push_button", 1, w, 325), {11: 110})
    s.tell(37, 3, "hit again, harder", "push_button", 2, c, {11: 200}, 325)
    s.line(38, 1, "beam:iris", LIME, 1.75)
    s.pic(38, 2.75, "a mirror ball", P("club_ball", 0, ("white", "yellow"), 325), {8: 176})
    s.pic(39, 1.25, "a trainer on its toes", P("laced_trainer", 1, w, 325), {11: 170})
    s.pic(39, 3, "a ring with a stone", P("gem_band", 1, ("yellow", "white"), 320), {8: 160})
    s.line(40, 1, BUILTINS[40], None, 8)
    s.pic(42, 1.25, "her eye", P("eye", 0, b, 325), {7: 146, 11: 100})
    s.pic(42, 3, "it turns into a spiral", P("spiral", 1, ("blue",), 325), {6: 232})
    s.pic(43, .75, "somebody pulls the plug", P("yanked_plug", 1, ("white", "blue"), 325), {11: 170})


def verse_3(s: Score) -> None:
    """Bars 52-67: sixteen lines over the full bass. Necklace, suit, street; the chair, the bird, the dance, the sax; space; the door."""
    c, w, y = LIME, ("white", "green"), ("yellow", "white")
    s.line(52, .75, "haze:fan_swing" if 52 in HAZE_RETURNS else "beam:fan_scan", LIME, 2)
    s.pic(52, 3, "he flexes", P("force_dancer", 5, c, 310), {8: 144, 11: 90})
    s.pic(53, 1, "a continent, a ring spreading from it", P("africa", 1, ("green", "yellow"), 330), {11: 110})
    s.pic(53, 3, "a chain with a stone", P("rope_chain", 0, y, 325), {11: 170})
    s.pic(54, 1, "black tie", P("evening_suit", 0, ("white", "blue"), 320), {11: 90})
    s.pic(54, 3, "his outline", P("evening_suit", 1, ("blue", "white"), 330), {8: 164})
    s.move(55, .75, "shove", c, 1, 1.75)
    s.pic(55, 2.75, "out in the street, three rings round him", in_the_field(1, 3, ("white",), ("green", "yellow", "green"), 130, first=215, last=332, corners=8), {8: 144, 11: 60}, rings=3)
    s.pic(56, 1, "running", P("runner", 0, w, 300), {11: 150})
    s.pic(56, 2.75, "out of the park", P("long_ball", 1, y, 325), {8: 128, 11: 170})
    s.line(57, 1, BUILTINS[57], None, 8)
    s.pic(59, .9, "he takes the chair", P("high_seat", 1, ("green", "yellow"), 325), {11: 120})
    s.line(59, 3.25, "logo:knot_target", ("white", "green"))
    s.pic(60, 1.25, "counting", P("tally", 4, c, 205, x=-165) + P("tally", 3, ("green",), 205, x=165), {11: 160})
    s.pic(60, 3, "sparkles", P("sparkles", 1, y, 310), {6: 172})
    s.pic(61, 1.25, "a bird from above", P("bird_above", 0, w, 330), {11: 150})
    s.pic(61, 3, "its wings go down, the ground turns", P("bird_above", 1, c, 335), {6: 150})
    flames = lambda k: P("flame_floor", k, ("yellow", "green"), 325)
    s.pic(62, 1.25, "the shuffle, flames at his feet", P("force_dancer", 0, ("white",), 210, y=50) + flames(0), {8: 132, 11: 160})
    s.pic(62, 3, "the other foot", P("force_dancer", 1, ("white",), 210, y=50) + flames(1), {8: 132, 11: 200})
    s.line(63, .75, "geo:moire", LIME, 2, move={6: 158})
    s.tell(63, 3, "a saxophone", "gold_sax", 1, y, {11: 160}, 325)
    s.pic(64, 1.25, "a palm held up", P("hand", 1, w, 310), {11: 220}, still=True)
    s.pic(64, 3, "stones held on their orbits", P("held_stones", 0, ("blue", "white"), 335), {6: 156})
    pin = lambda x, y_, k: P("pin", k, ("yellow", "white"), 150, x=x, y=y_)
    s.pic(65, 1, "here", pin(-200, -110, 0), {11: 160}, still=True)
    s.pic(65, 2.25, "no, there", pin(0, 150, 1), {11: 180}, still=True)
    s.pic(65, 3.5, "no, over there", pin(205, -90, 0), {11: 200}, still=True)
    s.pic(66, 1.25, "one card out of a sleeve", P("card_sleeve", 0, w, 325), {11: 120})
    s.pic(66, 3, "and four more", P("card_sleeve", 1, c, 325), {11: 180})
    s.pic(67, .75, "a door, shut, a heart on it", P("door", 0, ("green", "white"), 320) + P("heart", 1, ("white",), 80, y=70), {11: 110})


def credits(s: Score) -> None:
    """Bars 76-81: the groove alone. The two names and the title, dark before the last echo has gone."""
    one, two = ARTIST.upper().split(", ")
    s.move(76, 0, "push", LIME, 0, 2)
    s.pic(76, 2, "SKEPTA between two sheets", letters(one, ("green", "yellow"), 84, 0, 220, 320) + m.sheets((-240, 240), "blue"), {11: 120}, one)
    s.line(77, 3, "logo:knot_halo", ("white", "green"), move={6: 150})
    s.move(78, .75, "stones", LIME, 1, 1.25)
    s.pic(78, 2.75, "WIZKID between two pushes of light", letters(two, ("yellow", "white"), 60, 0, 190, 235) + ripples(("green",), 0, 335), {11: 125}, two)
    first, rest = TITLE.upper().split(" (")
    title = letters(first, ("green", "yellow"), 60, 70, 190, 310) + letters("STAY FAR AWAY", ("white",), 80, -130, 100, 310)
    s.pic(80, 0, "the title, on the last kick", m.hard_fit(title, 138), {11: 95}, TITLE.upper())
    s.dark(bar(82), "end")


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    field_is_lit(s)
    no_drums(s)
    verse_1(s)
    chorus(s, 0)
    verse_2(s)
    chorus(s, 1)
    verse_3(s)
    chorus(s, 2)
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
