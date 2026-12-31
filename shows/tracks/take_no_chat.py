"""Take No Chat, Bushbaby: a bush baby up a tree at night, and everything in the forest that will not stop talking.

    .venv/bin/python -m shows.tracks.take_no_chat             the cue list
    .venv/bin/python -m shows.tracks.take_no_chat --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.take_no_chat --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/take-no-chat.mp3, 214.335 s decoded, the row's own length)
  Tempo    140.00 BPM: combs over the low end, the snare and the hats agree over the whole file. (The snare and hats also comb at 175 and
           the kit's beat fitter said 93.3: both are the garage swing, 5/4 and 2/3 of the real tempo.) The file is 125 bars long to 0.05 s.
  Bar one  0.000 s, so bar n starts at 1.7143 n. The snare rises 4 ms before beats 1 and 3 in every bar of 20-67; the kick peaks 6-39 ms
           after the bar line. The first bass note, the two drops, the two fills and the last hit are all on whole bars.
  Drums    From bar 8, two-step: snare on 1 and 3, open hats on every off-beat, a swung ghost at 1.83. That is DRUMS; the lists step on it.
  Bass     Bars 20-21 and their repeats: a note from beat 1 that slides up and is then chopped four to the beat (WUB).
  Fills    Bars 18 and 82: six chords, at 0, .75, 1.5, 2.25, 3 and 3.5 (STABS), then a bar with no drums, then the drop.
  Voice    Read off spectrograms, one bar loops of it, so the times are exact but the words are not known (no lyrics page was found; none
           are guessed here). THE TAG: hits on 3 and 3.5, and its last syllable on the next bar line, every fourth bar from 4 to 120. A
           running line on the half beats (bars 22-23, 36-37 ...), a chopped one (26, 38 ...: CHOPS) and a long one before the tag (27, 39 ...).
  Loops    84-99 is 20-35 again, and 100-115 is 36-51, the same bars to the ear: so the pictures are what must grow.

  bars     what is heard                       what is seen
  0-19     chirps, pads, hats, a riser, a fill DUSK, green and white. The moon, a bush with somebody in it, the first chatterboxes. RISER
  20-35    DROP. bass two bars, voice two      AMBER. Its eyes snap open. It goes after the parrots, a woodpecker, a telephone, a toucan
  36-51    DROP. heavier, the voice never stops EMBER. It finds headphones. Teeth, a nest, a loudhailer: all shut up
  52-67    DROP. the first drop again          LIME. The chase, trunk to trunk; a big cat (built-in)
  68-83    pads, drums thinning, riser, fill   MOONLIGHT, HAZE: light through trunks, two eyes sweeping the dark; bats (built-in). RISER
  84-99    DROP                                AMBER. The silent disco: every chatterbox comes back in headphones
  100-115  DROP, the last and fullest          PEAK, THE ONLY RAINBOW. The whole forest dances and nobody says a word
  116-123  everything stops but the pads       leaves (built-in), the credit, the title, the moon in headphones, asleep

THE MOTIF is the pair of eyes, the width of the wall: shut, wide, cross, in rays, hypnotised, half shut (`the_eyes`). They are always amber.
THE LEAD is the bush baby: asleep, disturbed, cross, hunting, dancing, asleep again.
THE TAG is the hook: every time it lands something that was talking is SHUT on the bar line (`hush`): zipped, padlocked, swallowed, jarred, pegged,
hung up, struck out, clammed up, clapped to, cut off, burst. The other times it is the title, drawn a new way each time (`the_title`).
COLOUR: three at most in a frame but for PEAK to CALM. Amber is awake, green the forest, white the moon, red its temper, cyan the small hours.
TYPE: Futural capitals, upright, like a sign on a tree. Letters only ever bend: a word that turns reads backwards. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m

TITLE = "Take No Chat"
ARTIST = "Bushbaby"
AUDIO = "music/take-no-chat.mp3"
DURATION = 214.335

BPM = 140.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 123                                     # the pads have rung out by this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "dusk"), (8, "dusk: hats"), (16, "riser"), (18, "fill"), (20, "drop 1: awake"), (36, "drop 1: temper"), (52, "drop 1: the chase"), (68, "moonlight: haze"),
            (76, "small hours"), (82, "fill"), (84, "drop 2: silent disco"), (100, "peak: RAINBOW"), (116, "asleep"))
DROPS = (20, 36, 52, 84, 100)
FILLS = (18, 82)
TAGS = tuple(range(4, 121, 4))                # the bar lines the voice's tag lands on
PEAK, CALM = 100, 116                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("take-no-chat")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(5, 0): ("prog:animation_a:5", 5), (56, 2.5): ("prog:animation_a:34", 6), (76, 2.5): ("prog:animation_a:38", 5), (117, 0): ("prog:animation_a:27", 4)}   # a parrot, a big cat, bats, leaves
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, AMBER, EMBER, LIME, MOON = ("green", "yellow", "white"), ("yellow", "white", "green"), ("yellow", "red", "white"), ("green", "white", "yellow"), ("cyan", "yellow", "white")
PALE, HOT = ("white", "yellow", "green"), ("red", "yellow", "white")       # the bush baby's coats, with DUSK and MOON: its eyes stay amber


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1: temper' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """There is no lyrics page for this song: where its tag lands, instead."""
    return "\n".join(f"  the tag  {n:4d}:0.00  {bar(n):6.2f} s" for n in TAGS)


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons._arc, icons._all


def _ring(x: float, y: float, r: float, n: int = 8, squash: float = 1.0, start: float = 90) -> list:
    return _arc(x, y, r, r * squash, start, start + 360, n)


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _both(stroke: list) -> list:
    """A stroke and its mirror image."""
    return [stroke, [[-x, y] for x, y in stroke]]


def _bubble(x: float, y: float, s: float = 1.0, tail: int = 1) -> list:
    """A speech bubble, its tail down to one side."""
    pts = [(-52, 34), (52, 34), (62, 22), (62, -20), (52, -32), (-12, -32), (-36, -58), (-34, -32), (-52, -32), (-62, -20), (-62, 22), (-52, 34)]
    return [[x + tail * s * a, y + s * b] for a, b in pts]


def _phones(x: float, y: float, r: float, drop: float = 0) -> list:
    """Headphones on a head of radius r: the band and two cups."""
    return [_arc(x, y, r, r * 1.05, 165, 15, 5)] + [[[x + s * r * a, y + b * r - drop] for a, b in ((0.86, 0.3), (1.2, 0.26), (1.2, -0.36), (0.86, -0.4))] for s in (-1, 1)]


# the lead ---------------------------------------------------------------------------------------------------------------------------

def _galago(k: int = 0) -> list:
    """The bush baby's face: 0 asleep, 1 one eye open, 2 both, huge, 3 cross, 4 its own mouth zipped, 5 headphones on."""
    k %= 6
    out = [(0, s) for s in _both([[-30, 50], [-50, 98], [-88, 96], [-96, 56], [-62, 18], [-58, -22], [-32, -58], [0, -70]])] + [(0, [[-30, 50], [0, 58], [30, 50]])]
    out += [(2, [[-7, -30], [7, -30], [0, -39], [-7, -30]])]
    for s in (-1, 1):
        if k == 0 or (k == 1 and s < 0):
            out += [(1, _arc(s * 30, 8, 24, 14, 200, 340, 4))] + [(1, _ray(s * 30, 8, d, 20, 32)) for d in (235, 270, 305)]
        elif k == 3:
            out += [(1, [[s * 6, 8], [s * 54, 26], [s * 54, -2], [s * 40, -18], [s * 20, -18], [s * 6, 8]]), (1, _ring(s * 32, 0, 8, 5))]
        else:
            out += [(1, _ring(s * 31, 6, 27, 8 if k == 5 else 10)), (1, _ring(s * 31 + (4 if k == 1 else 0), 6, 10, 4 if k == 5 else 5))]
    if k == 4:
        return out + [(2, [[-30, -52], [30, -52]])] + [(2, [[x, -46], [x, -58]]) for x in (-20, -7, 7, 20)]
    out += [(2, {2: _ring(0, -51, 6, 5), 3: [[-14, -54], [0, -48], [14, -54]]}.get(k, _arc(0, -44, 14, 9, 200, 340, 3)))]
    return out + ([(2, s) for s in _phones(0, 6, 66)] if k == 5 else [])


def _leaper(k: int = 0) -> list:
    """It leaps between two trunks: 0 clinging on, 1 in the air, tail streaming, 2 landed on the other one."""
    k %= 3
    if k == 1:
        return [(0, _ring(50, 34, 22, 9)), (0, [[36, 52], [26, 82], [48, 72], [52, 56]]), (1, _ring(57, 37, 10, 6)), (0, [[30, 26], [-4, 18], [-32, 0], [-26, -20], [6, -12], [38, 14]]),
                (0, [[34, 14], [64, 6], [88, 22], [98, 16]]), (0, [[26, 0], [58, -10], [84, -2]]), (0, [[-30, -2], [-56, 8], [-78, -8], [-94, 0]]), (0, [[-24, -18], [-50, -26], [-72, -42]]),
                (0, [[-30, 6], [-50, 34], [-78, 34], [-94, 56], [-82, 78], [-62, 72]]), *[(2, [[x, y], [x + 30, y + 8]]) for x, y in ((-24, 62), (-14, -46), (22, -62))]]
    s, up = (1, 0) if k == 0 else (-1, 16)
    body = [(0, _ring(8, 34, 25, 10)), (0, [[-10, 52], [-26, 84], [4, 76], [6, 60]]), (0, [[12, 60], [24, 80], [44, 74], [26, 52]]), (1, _ring(0, 36, 9, 6)), (1, _ring(20, 36, 9, 6)),
            (0, [[-6, 12], [-20, -24], [-4, -56], [22, -50], [28, -14], [20, 12]]), (0, [[-10, 2], [-36, 18], [-64, 10]]), (0, [[-6, -52], [-34, -36], [-62, -50]]),
            (0, [[20, -46], [44, -64], [40, -90], [62, -96], [76, -78]])]
    trunk = [(2, [[-72, -100], [-66, 100]]), (2, [[-42, -100], [-44, 100]]), (2, [[-66, 62], [-98, 88]])]
    return [(r, [[s * x, y + up] for x, y in st]) for r, st in body] + [(r, [[s * x, y] for x, y in st]) for r, st in trunk]


def _raver(k: int = 0) -> list:
    """It dances in its headphones: four poses."""
    k %= 4
    lean = (-6, 6, 0, 0)[k]
    arms = (([[-16, 12], [-40, 30], [-34, 58]], [[16, 12], [40, 0], [58, 18]]), ([[-16, 12], [-40, 0], [-58, 18]], [[16, 12], [40, 30], [34, 58]]),
            ([[-16, 12], [-42, 32], [-60, 62]], [[16, 12], [42, 32], [60, 62]]), ([[-16, 12], [-44, 14], [-66, 2]], [[16, 12], [44, 14], [66, 26]]))[k]
    legs = (([[-12, -32], [-22, -60], [-16, -90], [-32, -90]], [[12, -32], [34, -50], [30, -80], [46, -80]]), ([[-12, -32], [-34, -50], [-30, -80], [-46, -80]], [[12, -32], [22, -60], [16, -90], [32, -90]]),
            ([[-12, -32], [-36, -44], [-26, -68], [-42, -72]], [[12, -32], [36, -44], [26, -68], [42, -72]]), ([[-12, -32], [-26, -62], [-48, -86]], [[12, -32], [26, -62], [48, -86]]))[k]
    tail = [[14, -28], [48, -30], [72, -8], [92, -26], [80, -46]]
    out = [(0, _ring(lean, 44, 25, 9)), (0, [[lean - 18, 62], [lean - 38, 92], [lean - 44, 60], [lean - 25, 46]]), (0, [[lean + 18, 62], [lean + 38, 92], [lean + 44, 60], [lean + 25, 46]]),
           (1, _ring(lean - 10, 46, 9, 6)), (1, _ring(lean + 10, 46, 9, 6)), (2, _arc(lean, 48, 33, 34, 170, 10, 5)), (2, [[lean - 33, 56], [lean - 33, 34]]), (2, [[lean + 33, 56], [lean + 33, 34]])]
    out += [(0, [[-14, 18], [-22, -10], [-12, -34], [12, -34], [22, -10], [14, 18]]), (0, [[-x, y] for x, y in tail] if k == 1 else tail)]
    return out + [(0, s) for s in (*arms, *legs)]


def _napper(k: int = 0) -> list:
    """Curled up asleep on a branch, its tail for a blanket; its ear flicks on the second step."""
    y = (72, 56)[k % 2]
    return [(2, [[-100, -44], [-50, -52], [40, -46], [100, -58]]), (2, [[66, -50], [84, -26], [98, -24]]), (0, _arc(0, -8, 58, 40, -40, 220, 11)), (0, _ring(-34, 0, 26, 9)), (0, [[-50, 18], [-66, y], [-36, 52], [-30, 26]]),
            (1, _arc(-42, 0, 9, 6, 190, 350, 3)), (1, _arc(-22, 0, 9, 6, 190, 350, 3)), (0, [[52, -24], [30, -42], [-10, -44], [-20, -34], [20, -28], [40, -8], [30, 8]]),
            *[(1, [[x, y1 + r], [x + r, y1 + r], [x, y1], [x + r, y1]]) for x, y1, r in ((16, 50, 14), (42, 72, 20))]]


def _bush(k: int = 0) -> list:
    """A bush at night with somebody in it: 0 eyes shut, 1 one open, 2 both, looking left, 3 looking right, ears out."""
    k %= 4
    leaves = [[(96 if i % 2 else 78) * math.cos(math.radians(200 - 220 * i / 14)), -30 + (92 if i % 2 else 74) * math.sin(math.radians(200 - 220 * i / 14))] for i in range(15)]
    out = [(0, leaves), (0, [[-96, -74], [-50, -66], [0, -76], [50, -66], [96, -74]]), (0, [[-72, -40], [-60, -20], [-48, -40]]), (0, [[48, -40], [60, -20], [72, -40]])]
    for s in (-1, 1):
        if k == 0 or (k == 1 and s < 0):
            out.append((1, _arc(s * 27, -4, 20, 10, 200, 340, 4)))
        else:
            out += [(1, _ring(s * 27, -4, 23, 9)), (1, _ring(s * 27 + (0, 0, -8, 8)[k], -4, 8, 5))]
    return out + ([(2, s) for s in _both([[-34, 54], [-56, 96], [-72, 62], [-58, 42]])] if k == 3 else [(2, _ray(-84, 84, d, -8, 8)) for d in (0, 90)] + [(2, _ray(78, 88, d, -8, 8)) for d in (0, 90)])


def _canopy(k: int = 0) -> list:
    """Two tall trees and the moon between them, higher on the second step."""
    y = (22, 50)[k % 2]
    out = [(1, _ring(0, y, 30, 12)), (1, _arc(8, y + 4, 22, 22, 120, 250, 4))]
    for s in (-1, 1):
        out += [(0, [[s * 78, -100], [s * 72, 30]]), (0, [[s * 60, -100], [s * 60, 26]]), (0, [[s * 60, -20], [s * 34, 2], [s * 22, -4]]),
                (0, [[s * 40, 30], [s * 32, 56], [s * 52, 66], [s * 60, 90], [s * 82, 82], [s * 100, 66], [s * 96, 36], [s * 68, 26], [s * 40, 30]])]
    return out + [(2, [[-100, -84], [-40, -92], [40, -92], [100, -84]])]


# the chatterboxes ---------------------------------------------------------------------------------------------------------------------

def _gossips(k: int = 0) -> list:
    """Two parrots on a branch: 0 one talks, 1 the other answers, 2 both quiet, in headphones."""
    k %= 3
    out = [(2, [[-100, -62], [-30, -56], [40, -62], [100, -54]])]
    for s, talks in ((-1, k == 0), (1, k == 1)):
        bird = [(0, [[62, 42], [54, 64], [34, 62], [26, 40], [30, 12], [46, -58], [60, -98], [68, -96], [66, -56], [76, -14], [74, 22], [62, 42]][::-1]), (0, [[70, 14], [54, -2], [58, -32]]), (1, _ring(43, 48, 5, 4))]
        bird += [(1, [[27, 54], [8, 56], [28, 44]]), (1, [[27, 40], [14, 28], [32, 32]])] if talks else [(1, [[27, 54], [12, 46], [16, 34], [29, 38]])]
        if talks:
            bird += [(2, _ray(0, 48, d, 8, 24)) for d in (120, 180)]
        if k == 2:
            bird += [(2, [[34, 40], [34, 56]]), (2, _arc(46, 54, 18, 20, 160, 10, 4))]
        out += [(r, [[s * (x + 10), y] for x, y in st]) for r, st in bird]
    return out


def _bigbill(k: int = 0) -> list:
    """A toucan: 0 bill wide open, 1 shut, 2 a clothes peg on it, 3 quiet, in headphones."""
    k %= 4
    out = [(0, [[10, 66], [-10, 78], [-34, 72], [-46, 44], [-48, -16], [-34, -56], [-46, -96], [-24, -94], [-12, -58], [10, -26], [16, 8], [10, 34]]), (0, [[-38, 24], [-14, 6], [-16, -34]]),
           (1, _ring(-12, 54, 9, 6)), (2, [[-100, -58], [-30, -64], [70, -56]])]
    if k == 0:
        return out + [(1, [[10, 66], [48, 92], [84, 88], [98, 70], [56, 66], [10, 48]]), (1, [[10, 34], [46, 14], [72, -14], [54, -20], [22, -2], [12, 18]]), (2, _ray(40, 40, 10, 20, 46)), (2, _ray(40, 40, -12, 20, 46))]
    out += [(1, [[10, 68], [50, 74], [86, 58], [98, 30], [84, 24], [50, 32], [10, 34]]), (1, [[12, 50], [56, 54], [92, 36]])]
    if k == 2:
        return out + [(2, [[40, 98], [54, 54], [52, 12]]), (2, [[78, 98], [64, 54], [66, 12]]), (2, _ring(59, 62, 9, 6))]
    return out + ([(2, _arc(-16, 58, 32, 34, 165, 30, 5)), (2, [[-26, 66], [-10, 66], [-10, 40], [-26, 40], [-26, 66]])] if k == 3 else [])


def _windup(k: int = 0) -> list:
    """Wind-up teeth: 0 open, 1 snapped together, 2 quiet, in headphones."""
    k %= 3
    gap = (24, 2, 2)[k]
    bite = [[-60, 0], [-60, 34], [-34, 50], [34, 50], [60, 34], [60, 0]]
    teeth = [[-60 + 15 * i, (0, 12)[i % 2]] for i in range(9)]
    out = [(0, [[x, y + gap] for x, y in bite]), (1, [[x, y + gap] for x, y in teeth]), (0, [[x, -y - gap] for x, y in bite]), (1, [[x, -y - gap] for x, y in teeth]), (2, [[62, 0], [80, 0]]),
           (2, [[80, 0], [96, 16], [96, -16], [80, 0]]), *[(2, [[s * 26, -50 - gap], [s * 26, -72 - gap], [s * 46, -72 - gap]]) for s in (-1, 1)]]
    return out + ([(2, s) for s in _phones(0, 8, 74)] if k == 2 else [(2, _ray(-70, 0, d, 8, 24)) for d in (140, 180, 220)] if k else [])


def _nestful(k: int = 0) -> list:
    """Three chicks in a nest: 0 two of them shouting, 1 the other one, 2 all quiet, in headphones."""
    k %= 3
    out = [(0, [[-84, -22], [-58, -72], [58, -72], [84, -22], [-84, -22]]), (2, [[-100, -78], [100, -86]])]
    out += [] if k == 2 else [(0, [[-70, -40], [-40, -58], [-14, -40], [14, -58], [42, -40], [70, -54]])]
    for i, (x, y) in enumerate(((-52, 4), (0, 26), (52, 4))):
        out += [(0, _arc(x, y, 23, 23, -40, 220, 6)), (0, [[x, y + 23], [x + 5, y + 36]]), (2, [[x - 11, y + 6], [x - 8, y + 6]]), (2, [[x + 8, y + 6], [x + 11, y + 6]])]
        if k == 2:
            out += [(2, _arc(x, y + 4, 29, 26, 160, 20, 3)), (1, [[x - 10, y - 5], [x + 10, y - 5], [x, y - 17], [x - 10, y - 5]])]
        elif (i % 2 == 0) == (k == 0):
            out += [(1, [[x - 14, y], [x, y + 10], [x + 14, y], [x, y - 22], [x - 14, y]]), (1, [[x - 14, y], [x + 14, y]])]
        else:
            out += [(1, [[x - 10, y - 5], [x + 10, y - 5], [x, y - 17], [x - 10, y - 5]])]
    return out


def _pecker(k: int = 0) -> list:
    """A woodpecker at a trunk: 0 drawn back, 1 knocking, chips flying."""
    k %= 2
    bird = [(0, [[-22, 44], [-2, 62], [20, 52], [22, 26], [28, -10], [22, -50], [34, -92], [18, -88], [6, -44], [-6, -10], [-8, 22], [-22, 44]]), (1, [[-6, 60], [22, 82], [18, 54]]), (2, _ring(2, 46, 4, 4)), (0, [[18, 16], [10, -8], [20, -34]]),
            (1, [[-20, 48], [-54, 40], [-16, 34]]), (0, [[0, -28], [-24, -24], [-38, -30]])]
    return [(2, [[-62, -100], [-64, 100]]), (2, [[-98, -100], [-96, 100]]), (2, _ring(-80, -40, 9, 6))] + _all(bird, turn=(-20, 6)[k], dx=(26, 2)[k], dy=(-4, 0)[k]) + \
        ([(1, _ray(-58, 42, d, 10, 34)) for d in (60, 100, 260, 300)] if k else [(1, [[-60, 42], [-52, 46]])])


def _dialler(k: int = 0) -> list:
    """An old telephone: 0 ringing, 1 off the hook, talking away, 2 hung up."""
    k %= 3
    base = [(0, [[-62, -76], [-48, -18], [-22, 2], [22, 2], [48, -18], [62, -76], [-62, -76]]), (1, _ring(0, -38, 21, 9)), (1, _ring(0, -38, 7, 5))]
    hand = [(0, [[-78, -4], [-78, 22], [-48, 40], [48, 40], [78, 22], [78, -4], [44, -4], [36, 16], [-36, 16], [-44, -4], [-78, -4]])]
    if k == 2:
        return base + _all(hand, dy=16) + [(2, [[-26, 2], [-26, 30]]), (2, [[26, 2], [26, 30]])]
    if k == 0:
        return base + _all(hand, turn=10, dy=44) + [(2, _arc(0, 40, 98, 60, a, a + 26, 3)) for a in (22, 132)]
    return base + _all(hand, turn=-58, dx=-54, dy=40, scale=0.8) + [(1, _bubble(48, 62, 0.62, -1)), (2, [[20, 62], [32, 72], [44, 54], [56, 72], [68, 54], [78, 64]])]


def _hailer(k: int = 0) -> list:
    """A loudhailer: 0 loud, 1 louder, 2 struck out."""
    k %= 3
    out = [(0, [[-88, 12], [-88, -14], [-52, -16], [8, -48], [8, 50], [-52, 16], [-88, 12]]), (0, _arc(8, 1, 12, 49, 90, -90, 6)), (0, [[-60, -16], [-52, -56], [-34, -56], [-36, -26]])]
    if k == 2:
        return out + [(1, [[36, 36], [96, -36]]), (1, [[36, -36], [96, 36]])]
    return out + [(1, _arc(14, 1, r, r, -34, 34, 4)) for r in ((34, 56), (34, 58, 82))[k]]


def _tincans(k: int = 0) -> list:
    """Two tin cans and a string: 0 a word on its way, 1 the answer, 2 the string cut."""
    k %= 3
    out = []
    for s in (-1, 1):
        out += [(0, [[s * 58, 22], [s * 90, 28], [s * 90, -28], [s * 58, -22], [s * 58, 22]]), (0, _arc(s * 90, 0, 9, 28, -90 * s, 90 * s, 4) if s > 0 else _arc(s * 90, 0, 9, 28, 270, 90, 4))]
    if k < 2:
        return out + [(1, [[-58 + 116 * i / 10, (0, 16, 0, -16)[(i + 2 * k) % 4]] for i in range(11)]), (2, _bubble((-52, 52)[k], 66, 0.5, (1, -1)[k])), (2, [[(-70, 34)[k], 68], [(-34, 70)[k], 68]])]
    return out + [(1, [[-58, 0], [-38, -8], [-28, -40]]), (1, [[58, 0], [38, -8], [28, -40]]), (2, [[-16, 56], [6, -14]]), (2, [[16, 56], [-6, -14]]), (2, _ring(-20, 68, 12, 6)), (2, _ring(20, 68, 12, 6))]


def _mouths(k: int = 0) -> list:
    """Four mouths, all talking at once, two at a time."""
    out = []
    for i, (x, y) in enumerate(((-50, 46), (50, 46), (-50, -46), (50, -46))):
        wide = (i % 3 == 0) == (k % 2 == 0)
        out.append((0 if wide else 2, [[x - 44, y], [x - 16, y + (30 if wide else 14)], [x, y + (24 if wide else 9)], [x + 16, y + (30 if wide else 14)], [x + 44, y], [x + 14, y - (32 if wide else 14)], [x - 14, y - (32 if wide else 14)], [x - 44, y]]))
        out.append((1, _ring(x, y - 2, 20, 7, 0.75) if wide else [[x - 44, y], [x + 44, y]]))
    return out


# the hush: 0 open, 1 shut ----------------------------------------------------------------------------------------------------------------

def _zipped(k: int = 0) -> list:
    """A mouth with a zip: 0 wide open, the zip waiting, 1 zipped, 2 zipped and smiling."""
    k %= 3
    if k == 0:
        return [(0, [[-92, 4], [-40, 58], [0, 44], [40, 58], [92, 4], [40, -58], [-40, -58], [-92, 4]]), (0, [[-66, 4], [-30, 30], [30, 30], [66, 4], [30, -34], [-30, -34], [-66, 4]]), (2, _arc(0, -32, 26, 16, 170, 10, 4)),
                *[(1, [[x, y], [x, y - 12 if y > 0 else y + 12]]) for x in (-36, -12, 12, 36) for y in (30, -34)], (1, [[-92, 4], [-104, 12], [-104, -8], [-92, 4]])]
    lift = (0, 26)[k - 1]
    curve = lambda x: lift * (x / 92) ** 2                                    # noqa: E731
    return [(0, [[-92, curve(92)], [-40, 30], [0, 20], [40, 30], [92, curve(92)], [40, -34], [-40, -34], [-92, curve(92)]]), (1, [[x, curve(x)] for x in (-92, -46, 0, 46, 92)]),
            *[(1, [[x, curve(x) + 9], [x, curve(x) - 9]]) for x in range(-72, 73, 18)], (2, [[92, curve(92)], [104, curve(92) - 20], [92, curve(92) - 34], [82, curve(92) - 20], [92, curve(92)]])]


def _locked(k: int = 0) -> list:
    """A speech bubble: 0 talking, a padlock open beside it, 1 the padlock shut on it."""
    if k % 2:
        return [(0, _bubble(0, 8, 1.5)), (1, [[-28, 12], [-28, -28], [28, -28], [28, 12], [-28, 12]]), (1, _arc(0, 12, 18, 30, 180, 0, 6)), (2, [[0, -2], [0, -16]])]
    return [(0, _bubble(-18, 34, 1.15)), *[(2, _ring(x, 36, 6, 5)) for x in (-48, -18, 12)], (1, [[42, -46], [42, -88], [92, -88], [92, -46], [42, -46]]), (1, [[84, -46], [84, -20], [100, -4], [116, -20]])]


def _snaptrap(k: int = 0) -> list:
    """A flytrap and a speech bubble: 0 its jaws open under it, 1 shut, the bubble gone."""
    stem = [(0, [[0, -26], [-8, -60], [0, -98]]), (0, [[-4, -80], [-40, -62], [-60, -84], [-28, -92], [-4, -80]])]
    if k % 2:
        return stem + [(1, _arc(0, 12, 64, 40, 180, 0, 7)), (1, _arc(0, 12, 64, 40, 180, 360, 7)), (2, [[-64, 12], *[[-56 + 14 * i, (24, 0)[i % 2]] for i in range(9)], [64, 12]])]
    return stem + [(1, [[0, -26], [-46, -22], [-84, 14], [-90, 56], [-52, 34], [0, -26]]), (1, [[0, -26], [46, -22], [84, 14], [90, 56], [52, 34], [0, -26]]), *[(1, s) for x, y in ((-70, 44), (-34, 14)) for s in _both([[x, y], [x + 18, y + 16]])],
                   (2, _bubble(0, 62, 0.62))]


def _jarred(k: int = 0) -> list:
    """A jam jar: 0 a speech bubble dropping in, 1 the lid on, the bubble inside."""
    k %= 2
    glass = [(0, [[-34, 34], [-52, 18], [-52, -84], [-42, -94], [42, -94], [52, -84], [52, 18], [34, 34]])]
    if k:
        return glass + [(1, [[-42, 34], [-42, 56], [42, 56], [42, 34], [-42, 34]]), (1, [[-20, 34], [-20, 56]]), (1, [[20, 34], [20, 56]]), (2, _bubble(0, -34, 0.6)), (2, [[-18, -34], [18, -34]])]
    return glass + [(0, [[-34, 34], [34, 34]]), (2, _bubble(-10, 66, 0.6)), (2, [[-28, 66], [8, 66]]), *_all([(1, [[-42, -10], [-42, 10], [42, 10], [42, -10], [-42, -10]])], turn=62, dx=80, dy=62)]


def _clammed(k: int = 0) -> list:
    """A clam: 0 open, chattering, 1 shut tight."""
    if k % 2:
        return [(0, _arc(0, -14, 88, 52, 180, 0, 8)), (0, _arc(0, -14, 88, 40, 180, 360, 8)), (1, [[-88 + 22 * i, (-14, -4)[i % 2] if 0 < i < 8 else -14] for i in range(9)]), *[(2, [[x * 0.35, 30], [x, 0]]) for x in (-54, 0, 54)]]
    return [(0, _arc(0, 14, 84, 74, 170, 10, 8)), (0, _arc(0, -36, 88, 42, 180, 360, 8)), (0, [[-83, 26], [-60, -6], [60, -6], [83, 26]]), (0, [[-88, -36], [88, -36]]), *[(2, [[x * 0.4, 0], [x, 62]]) for x in (-44, 0, 44)], (1, _ring(0, -22, 13, 7)),
            (1, _ray(-104, 0, 40, 0, 16)), (1, _ray(104, 0, 140, 0, 16))]


def _shutbook(k: int = 0) -> list:
    """A story: 0 open and telling itself, 1 clapped shut."""
    if k % 2:
        return [(0, [[-60, 72], [46, 72], [46, -78], [-60, -78], [-60, 72]]), (0, [[46, 72], [62, 60], [62, -90], [46, -78]]), (0, [[-60, -78], [-44, -90], [62, -90]]), (1, _bubble(-6, 6, 0.5)), *[(2, _ray(0, 0, d, 96, 116)) for d in (30, 150, 210, 330)]]
    return [(0, [[0, 6], [-40, 22], [-92, 14], [-92, -76], [-40, -66], [0, -82], [40, -66], [92, -76], [92, 14], [40, 22], [0, 6], [0, -82]]), *[(2, [[s * 22, y], [s * 76, y - 2]]) for s in (-1, 1) for y in (-10, -34)], (1, _bubble(-30, 66, 0.52)), (1, _bubble(44, 58, 0.42, -1))]


def _corked(k: int = 0) -> list:
    """A bottle: 0 a speech bubble streaming out of it, 1 corked, the bubble kept in."""
    k %= 2
    glass = [(0, [[-14, 46], [-14, 18], [-44, -8], [-44, -92], [44, -92], [44, -8], [14, 18], [14, 46]])]
    if k:
        return glass + [(1, [[-14, 40], [-20, 72], [20, 72], [14, 40], [-14, 40]]), (1, [[-10, 58], [8, 52]]), (2, _bubble(0, -44, 0.52)), (2, [[-16, -44], [16, -44]])]
    return glass + [(0, [[-14, 46], [14, 46]]), (2, _bubble(-22, 78, 0.5)), (2, _ring(6, 54, 5, 5)), (2, [[-38, 78], [-6, 78]]), *_all([(1, [[-12, -16], [-18, 16], [18, 16], [12, -16], [-12, -16]])], turn=-40, dx=66, dy=52)]


def _hollow(k: int = 0) -> list:
    """A house in a hollow tree: 0 the door open, two eyes and a lamp, 1 shut for the night."""
    k %= 2
    out = [(0, [[-84, -96], [-56, -70], [-54, 50], [-84, 90]]), (0, [[84, -96], [56, -70], [54, 50], [84, 90]]), (0, [[-34, -70], [-34, 14], [-20, 36], [0, 44], [20, 36], [34, 14], [34, -70], [-34, -70]])]
    if k:
        return out + [(1, _ring(0, 6, 13, 8)), (1, [[0, -7], [0, 19]]), (1, [[-13, 6], [13, 6]]), (2, _ring(22, -26, 4, 4)), (2, [[-12, -70], [-12, -8]]), (2, [[12, -70], [12, -36]])]
    return out + [(2, [[34, 14], [66, 26], [66, -86], [34, -70]]), (1, _ring(-13, 6, 11, 7)), (1, _ring(13, 6, 11, 7)), (1, _ring(-13, 6, 3, 4)), (1, _ring(13, 6, 3, 4)), (2, [[-10, -22], [0, -18], [10, -22]])]


def _popped(k: int = 0) -> list:
    """A speech bubble and a thorn: 0 nearly there, 1 burst."""
    if k % 2:
        jag = [(r * math.cos(math.radians(22.5 * i)), 0.86 * r * math.sin(math.radians(22.5 * i))) for i, r in enumerate([88, 44] * 8 + [88])]
        return [(1, [list(p) for p in jag]), *[(0, _arc(0, 0, 106, 92, a, a + 22, 2)) for a in range(12, 372, 45)], *[(2, [[x, 6], [x + 8, -8], [x + 16, 6]]) for x in (-28, 12)]]
    return [(0, _bubble(-18, 24, 1.3)), *[(2, [[x, 36], [x + 10, 20], [x + 20, 36]]) for x in (-68, -30, 8)], (1, [[100, -96], [66, -30], [84, -26], [100, -96]]), (1, _ray(62, -22, 130, 2, 14))]


def _moonphones(k: int = 0) -> list:
    """The moon asleep in headphones, a note or two about it."""
    k %= 2
    notes = ((-88, 70), (84, 78)) if k else ((-92, 40), (90, 50))
    return [(1, _ring(0, 0, 58, 16)), (0, _arc(-20, 6, 12, 8, 190, 350, 4)), (0, _arc(20, 6, 12, 8, 190, 350, 4)), (0, _arc(0, -20, 16, 10, 200, 340, 4)), *[(2, s) for s in _phones(0, 4, 68)],
            *[(0, [[x - 8, y - 14], [x, y - 12], [x, y + 14], [x + 12, y + 8]]) for x, y in notes]]


MINE = {"galago_face": (_galago, 6, {8: 160}, "a bush baby's face: asleep, one eye, both, cross, zipped, in headphones", 3, {"animal", "face"}),
        "galago_leap": (_leaper, 3, {11: 150}, "a bush baby leaping from trunk to trunk", 4, {"animal", "jungle"}),
        "galago_rave": (_raver, 4, {8: 180}, "a bush baby dancing in headphones", 5, {"animal", "dance", "party"}),
        "galago_nap": (_napper, 2, {11: 115}, "a bush baby asleep on a branch", 1, {"animal", "calm"}),
        "bush_with_eyes": (_bush, 4, {11: 120}, "a bush at night with eyes in it", 2, {"animal", "jungle"}),
        "moon_canopy": (_canopy, 2, {11: 115}, "the moon between two tall trees", 1, {"jungle", "calm"}),
        "gossip_parrots": (_gossips, 3, {11: 160}, "two parrots gossiping, then quiet in headphones", 3, {"animal", "playful"}),
        "loud_toucan": (_bigbill, 4, {11: 155}, "a toucan: bill open, shut, pegged, in headphones", 3, {"animal", "playful"}),
        "clockwork_teeth": (_windup, 3, {11: 170}, "wind-up chattering teeth", 4, {"playful"}),
        "shouting_nest": (_nestful, 3, {11: 165}, "three chicks shouting in a nest, then quiet in headphones", 4, {"animal", "playful"}),
        "knock_woodpecker": (_pecker, 2, {11: 170}, "a woodpecker knocking", 4, {"animal", "jungle"}),
        "rotary_telephone": (_dialler, 3, {11: 160}, "an old telephone: ringing, off the hook, hung up", 3, {"playful"}),
        "struck_hailer": (_hailer, 3, {11: 165}, "a loudhailer, louder, struck out", 3, {"playful"}),
        "can_telephone": (_tincans, 3, {11: 160}, "two tin cans and a string, then the string cut", 3, {"playful"}),
        "four_mouths": (_mouths, 2, {11: 170}, "four mouths talking at once", 4, {"face"}),
        "zip_mouth": (_zipped, 3, {11: 130}, "a mouth, open and then zipped", 3, {"face", "playful"}),
        "padlocked_bubble": (_locked, 2, {8: 165}, "a speech bubble, then a padlock on it", 3, {"playful"}),
        "bubble_flytrap": (_snaptrap, 2, {8: 165}, "a flytrap swallowing a speech bubble", 4, {"jungle", "playful"}),
        "bubble_jar": (_jarred, 2, {8: 170}, "a speech bubble put in a jar", 3, {"playful"}),
        "shut_clam": (_clammed, 2, {11: 170}, "a clam, open and then shut tight", 3, {"animal", "playful"}),
        "clapped_book": (_shutbook, 2, {8: 170}, "a book telling a story, clapped shut", 3, {"playful"}),
        "corked_bubble": (_corked, 2, {8: 170}, "a speech bubble corked in a bottle", 3, {"playful"}),
        "hollow_door": (_hollow, 2, {8: 160}, "a door in a hollow tree, open and then shut", 2, {"jungle", "story"}),
        "burst_bubble": (_popped, 2, {8: 175}, "a speech bubble burst on a thorn", 4, {"playful"}),
        "moon_in_headphones": (_moonphones, 2, {8: 160}, "the moon asleep in headphones", 2, {"calm", "music"})}

icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- drawn wall-wide: the eyes, the title, light through the trees ------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def words(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """Futural capitals, exactly `width` either side of x, the letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


EYE_MOODS = ("shut", "one open", "half shut", "wide open", "cross", "wide open, in rays", "hypnotised", "shut for the night")


def the_eyes(k: int, amber: str = "yellow", other: str = "white", third: str = "green", y: float = 0) -> list[list[int]]:
    """The motif: two eyes the width of the wall, in one of EYE_MOODS."""
    out = []
    for s in (-1, 1):
        x = s * 160
        if k in (0, 7) or (k == 1 and s < 0):
            out += _lines([_arc(x, y + 20, 130, 90, 195, 345, 7)], amber) + _lines([_ray(x, y + 20, d, 100, 150) for d in (225, 250, 290, 315)], other)
            continue
        if k == 2:
            out += _lines([_arc(x, y, 132, 132, 160, 380, 10) + [[x - 124, y + 45]]], amber) + _lines([_arc(x, y - 14, 52, 58, 90, 450, 8)], amber) + _lines([[[x - 136, y + 74], [x + 136, y + 74]]], other)
            continue
        if k == 4:
            lid = [[x - s * 130, y + 8], [x + s * 130, y + 110]]
            out += _lines([[*lid, *_arc(x, y, 132, 120, 40 if s > 0 else 140, -170 if s > 0 else 350, 7)[1:], lid[0]]], amber) + _lines([_ring(x, y - 10, 34, 7)], amber) + _lines([[[p[0], p[1] + 44] for p in lid]], other)
            continue
        out += _lines([_ring(x, y, 138, 14)], amber)
        if k == 6:
            out += _lines([_ring(x, y, 96, 11)], third) + _lines([_ring(x, y, 54, 8)], other) + _lines([_ring(x, y, 18, 5)], amber)
        else:
            out += _lines([_ring(x, y, 62, 9)], amber) + _lines([_arc(x - 20, y + 24, 22, 22, 90, 200, 3)], other)
    if k == 5:
        out += _lines([_ray(0, y, d, 270, 335) for d in (50, 70, 90, 110, 130, 230, 250, 270, 290, 310)], third)
    if k == 3:
        out += _lines([[[s * 250, y + 180], [s * 300, y + 300], [s * 180, y + 200]] for s in (-1, 1)], third)
    if k == 7:
        out += _lines([[[250, y + 210], [310, y + 210], [250, y + 140], [310, y + 140]]], other)
    return out


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    if k == 0:          # over a zip
        teeth = [[[x, -196], [x, -236]] for x in range(-270, 271, 60)]
        rest = _lines([[[-320, -216], [300, -216]]], "yellow") + _lines(teeth, "yellow") + _lines([[[300, -216], [330, -196], [330, -236], [300, -216]]], "white")
        return words("TAKE NO", ("green",), 150, 300, 44, 0, 190) + words("CHAT", ("white",), 170, 250, 34, 0, -30) + rest, {11: 115}, "over a zip"
    if k == 1:          # the O is an eye
        eye = _lines([_ring(150, 20, 104, 14), _ring(150, 20, 46, 8)], "yellow") + _lines([_arc(134, 40, 16, 16, 90, 200, 3)], "white")
        return words("TAKE", ("white",), 100, 200, 32, 0, 245) + words("N", ("yellow",), 205, 85, 8, -120, 20) + eye + words("CHAT", ("white",), 100, 200, 34, 0, -225), {11: 110}, "an eye for its O"
    if k == 2:          # the last word in a bubble
        talk = [[p[0] * 4.4, p[1] * 3.7 - 120] for p in _bubble(0, 0)]
        return words("TAKE NO", ("red",), 150, 300, 44, 0, 210) + words("CHAT", ("yellow",), 130, 200, 34, 0, -120) + _lines([talk], "white"), {11: 125}, "its last word in a speech bubble"
    if k == 3:          # a sign hung from a branch
        ropes = [[[s * 220, 240], [s * 220, 130]] for s in (-1, 1)]
        board = [[-310, 130], [310, 130], [310, -210], [-310, -210], [-310, 130]]
        return words("TAKE NO", ("white",), 110, 250, 44, 0, 50) + words("CHAT", ("white",), 120, 190, 34, 0, -115) + _lines([[[-335, 262], [-120, 236], [120, 246], [335, 226]]], "green") + _lines(ropes, "yellow") + _lines([board], "green"), \
            {11: 105}, "a sign hung from a branch"
    if k == 4:          # in the haze, between two sheets
        return words("TAKE NO CHAT", ("white",), 150, 325, room - 4) + m.sheets((-200, 200), "cyan"), {11: 120}, "between two sheets of moonlight"
    if k == 5:          # one eye each side of the small word
        eyes = [s for x in (-235, 235) for s in (_ring(x, 0, 78, 11), _ring(x, 0, 32, 6))]
        return words("TAKE", ("white",), 120, 230, 32, 0, 220) + words("NO", ("green",), 130, 110, 26, 0, 0) + words("CHAT", ("white",), 120, 230, 34, 0, -220) + _lines(eyes, "yellow"), {11: 120}, "with the eyes either side of it"
    if k == 6:          # the peak: every colour
        rays = _lines([_ray(0, 0, d, 236, 330) for d in (0, 180)], "red") + _lines([_ray(0, 0, d, 280, 332) for d in (62, 90, 118)], "yellow") + _lines([_ray(0, 0, -d, 280, 332) for d in (62, 90, 118)], "purple")
        return words("TAKE NO", SIX, 170, 325, 44, 0, 125) + words("CHAT", SIX[::-1], 190, 280, 36, 0, -125) + rays, {11: 125}, "in every colour"
    return the_eyes(7, y=140) + words("TAKE NO CHAT", ("green",), 120, 320, room - 44, 0, -170), {11: 105}, "under two shut eyes"


def the_beams(name: str, k: int = 0) -> tuple[list[list[int]], dict]:
    """Light made for the air of this song: few points, long lines."""
    if name == "forest":            # moonlight between the trunks, moving as if you walked
        return m.posts(((-320, -190, -40, 130, 300), (-300, -110, 60, 260))[k % 2], "cyan") + m.posts((-250, 210), "white"), {9: (150, 215)[k % 2]}
    if name == "lookout":           # a cone from each eye, sweeping the room
        x, y = 110, (250, -40)[k % 2]
        reach = (((-330, -330), (-70, -330)), ((-334, 320), (-334, -330)))[k % 2]
        out = m.segs([((s * x, y), (-s * a if s > 0 else a, b)) for s in (-1, 1) for a, b in reach], "white" if k % 2 else "cyan")
        return out + _lines([_ring(s * x, y, 46, 9) for s in (-1, 1)], "yellow"), {8: (145, 160)[k % 2]}
    y = (-230, -60, 130)[k]         # rise: a wing of light climbing with the sweep
    return m.segs([((0, y + 90), (-335, y - 90)), ((0, y + 90), (335, y - 90)), ((0, y - 60), (-335, y - 240 if y > -90 else -330)), ((0, y - 60), (335, y - 240 if y > -90 else -330))], ("green", "white", "yellow")[k]), {11: 150 + 20 * k}


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

DRUMS = (0, .5, 1, 1.5, 1.83, 2.5, 3, 3.5)    # beats into a bar
CHOPS = (0, .5, 1, 1.5, 2, 2.5, 3, 3.5)       # the voice's half beats
WUB = tuple(i / 4 for i in range(16))         # the chopped bass
STABS = (0, .75, 1.5, 2.25, 3, 3.5)
SNARES = (1, 3)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, beat: float, beats: float, part: tuple = DRUMS) -> list[Scene]:
    """`part` from a beat of the bar on: `kick(i)` on every hit, `clap(i)` on the snares."""
    hits = [h + 4 * b - beat for b in range(3) for h in part if -0.05 < h + 4 * b - beat < beats - 0.12]
    if not hits or hits[0] > 0.05:
        hits = [0, *(h for h in hits if h > 0.2)]
    specs = [clap(i) if any(abs((h + beat) % 4 - c) < 0.05 for c in SNARES) else kick(i) for i, h in enumerate(hits)]
    return struck((0, *hits[1:]), specs, beats)


def pupils(a, b, k):
    """Pupils opening and closing on the chopped bass."""
    return (lambda i: m.spec((m.RING, m.DASH_RING)[(i // 2 + k) % 2], "arcs", color=a, size=(0, 120, 50, 170)[i % 4], hmove=(222, 0)[i // 2 % 2], vmove=(0, 222)[i // 2 % 2], rotate=230)), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246)


def prowl(a, b, k):
    """Two beams searching the dark; the snare is a flash."""
    return (lambda i: m.spec((m.VEE, m.X, m.Y3)[(i + k) % 3], color=a, rotate=(20, 44, 10, 54)[i % 4], hmove=(244, 222)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=246, zoom=200)


def fronds(a, b, k):
    """Leaves thrown open and shaken."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.TREFOIL)[(i + k) % 3], color=(a, b)[i % 4 == 3], rotate=(236, 165)[i % 2], hmove=(0, 224)[i % 2], zoom=190)), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def trunks(a, b, k):
    """Tree trunks rushing past; the snare is a branch across."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.BARS, m.VLINE)[(i + k) % 4], color=a, hmove=(248, 236)[i % 2], size=(0, 40)[i % 2])), lambda i: m.spec(m.DIAG, color=b, rotate=244, vmove=222)


def fireflies(a, b, k):
    """Small lights circling the room."""
    return (lambda i: m.spec((m.FOUR_RINGS, m.SPARK, m.FOUR_RINGS)[(i + k) % 3], "arcs", color=a, hmove=(226, 238)[i % 2], vmove=(238, 214)[i % 2], rotate=(170, 240)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=242, size=60)


def babble(a, b, k):
    """Mouths going: a shape that opens and shuts on every half beat."""
    return (lambda i: m.spec((m.DIAMOND, m.HOURGLASS, m.OCTAGON)[(i // 2 + k) % 3], color=(a, b)[i % 2], size=(0, 110)[i % 2], hmove=(222, 240)[i % 2], rotate=(64, 32)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=246)


def ziplines(a, b, k):
    """Zips running across the wall."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS)[(i + k) % 2], color=a, hmove=(250, 238)[i % 2], rotate=(64, 0, 32)[i % 3])), lambda i: m.spec(m.RAILS, color=b, vmove=247)


def vines(a, b, k):
    """Vines swinging: arches and long waves."""
    return (lambda i: m.spec((m.SINE, m.ARCHES, m.ARCH)[(i + k) % 3], "arcs", color=a, hmove=(242, 226)[i % 2], wave=(190, 0)[i % 2], rotate=(64, 236)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=248, zoom=205)


def moonrise(a, b, k):
    """The moon's edge, wavy, dashed and sharp, spinning."""
    return (lambda i: m.spec((m.WAVY_RING, m.SAW_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(246, 175)[i % 2], hmove=(0, 224)[i % 2], size=(0, 60)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=238)


def nightflowers(a, b, k):
    """Night flowers opening, spinning."""
    return (lambda i: m.spec((m.BLOOM, m.PETALS, m.FLOWER)[(i + k) % 3], "arcs", color=a, rotate=(244, 165)[i % 2], size=(30, 0)[i % 2], vmove=(0, 222)[i % 2])), lambda i: m.spec(m.IRIS, "arcs", color=b, rotate=248)


def bounding(a, b, k):
    """Something small and quick: corners bouncing off the walls."""
    return (lambda i: m.spec((m.TRIANGLE, m.PENTAGON, m.BOX, m.DIAMOND)[(i + k) % 4], color=(a, b)[i % 2], hmove=(246, 230)[i % 2], vmove=(230, 246)[i % 2], rotate=(240, 170)[i % 2])), lambda i: m.spec(m.STAR5, color=b, rotate=248)


def dizzy_dark(a, b, k):
    """The dark going round: a swirl, a coil, blades."""
    return (lambda i: m.spec(*((m.SWIRL, "arcs"), (m.SPIRAL, "arcs"), (m.BLADES, "lines"))[(i + k) % 3], color=a, rotate=(250, 172)[i % 2], hmove=(0, 218)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=240, zoom=200)


LISTS = {f.__name__: f for f in (pupils, prowl, fronds, trunks, fireflies, babble, ziplines, vines, moonrise, nightflowers, bounding, dizzy_dark)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rays":
        return points + m.rays_round(6, color, 276, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour, never two dark ones together, and nothing standing still."""
    six = (m.RED, m.CYAN, m.GOLD, m.MAGENTA, m.GREEN, m.VIOLET, m.WHITE)
    return [Scene(s.group, s.picture, s.seconds, {"zoom": 200, **s.channels, "color": six[(i + 2 * k) % 7]}) for i, s in enumerate(scenes)]


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed, self.titles, self.lists, self.rainbow = [], 0, 0, False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, look: str = "", text: str | None = None, least: float = 0.85):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, motion_: dict | None = None, frame: str = "", size: float = 290, look: str = "icon"):
        """One of the song's pictures; `frame`: beams round it, if there is room for them (in a drop, always)."""
        how = {"each": True} if self.rainbow else {}
        points = icons.icon(name, k, SIX if self.rainbow else colors, size * (0.86 if frame == "rays" else 1), **how)
        if not frame and any(d <= n < d + 16 for d in DROPS):
            frame = "corners"
        framed = _guarded(points, frame, "white" if self.rainbow else colors[1])
        self.pic(n, beat, what, framed if len(framed) <= self.room(bar(n, beat)) else points, dict(motion_ or icons.ICONS[name].motion), f"{look}:{name}")

    def hush(self, n: int, name: str, colors: tuple, talking: str, silenced: str, motion_: dict | None = None, steps: tuple = (0, 1), early: float = 1.95):
        """The tag: something still talking in the bar before, and shut on the bar line as the last syllable lands."""
        self.icon(n - 1, early, name, steps[0], colors, talking, motion_, "", 270)
        self.icon(n, 0, name, steps[1], colors, f"SHUT: {silenced}", motion_, "corners", 290, "hush")

    def eyes(self, n: float, beat: float, k: int, motion_: dict, colors: tuple = ("yellow", "white", "green")):
        """The motif."""
        self.pic(n, beat, f"The eyes: {EYE_MOODS[k]}", the_eyes(k, *colors), motion_, f"eyes:{k}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list, {at - seconds - last.at - GAP:.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2.5, part: tuple = DRUMS):
        """One of LISTS, on the drums, the bass or the voice."""
        k, self.lists = self.lists % 3, self.lists + 1
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, beat % 4, beats, part)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n + beat // 4, beat % 4, scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: int, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, f"haze:{name}")

    def light(self, n: float, beat: float, name: str, k: int, what: str):
        """This song's own haze looks."""
        points, motion_ = the_beams(name, k)
        self.pic(n, beat, f"Haze: {what}", points, motion_, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: int):
        """The title on the tag's last syllable, printed another way."""
        points, motion_, how = the_title(self.titles, min(132, self.room(bar(n))))
        self.pic(n, 0, f"THE TITLE, {how}", points, motion_, f"title:{self.titles}", TITLE.upper())
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 3, part: tuple = (0, .5, 1, 1.5, 1.83, 2.5)):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        scenes = struck(part, specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


W, R, GR, CY, AM = m.WHITE, m.RED, m.GREEN, m.CYAN, m.GOLD
SPIN, FAST, BEND = {8: 185}, {8: 202}, {11: 170}


def _fill(s: Score, n: int, a: int, b: int) -> None:
    """Six chords: an eye opening a size at a time, the last two a star."""
    ring = [m.spec(m.RING, "arcs", color=a, size=size, rotate=214, vmove=vm) for size, vm in ((210, 0), (150, 214), (90, 0), (40, 214))]
    s.drop(n, [*ring, m.spec(m.STAR8, color=b, rotate=244), m.spec(m.STAR12, color=b, rotate=250)], "FILL: six chords, an eye opening a size at a time", 4, STABS)


def _sweep(s: Score, n: int) -> None:
    """The sound that climbs for two bars: a wing of light, low, then higher."""
    s.light(n, 1.6, "rise", 0, "a wing of light, low down")
    s.light(n, 2.9, "rise", 1, "it climbs")
    s.light(n + 1, 0.15, "rise", 2, "and climbs")


def _dusk(s: Score) -> None:
    """Bars 0-19: a forest with somebody asleep in it, and the first of the noise."""
    s.dark(-1.2, "dark")
    chirp = [m.spec(m.RING, "arcs", color=(GR, W)[i % 8 > 5], size=(120, 185)[i % 2], hmove=(210, 0, 236, 0)[i // 2 % 4], vmove=(0, 216)[i % 2], rotate=220) for i in range(8)]
    s.play(0, 0, struck(tuple(i / 2 for i in range(8)), chirp, 4), "Chirps: a small ring falling, a beat at a time", "list:chirps")
    s.icon(1, 1, "moon_canopy", 0, DUSK, "The moon between two trees")
    s.icon(2, 0, "bush_with_eyes", 0, DUSK, "A bush, two eyes in it, shut")
    s.icon(2, 2.8, "bush_with_eyes", 1, DUSK, "One of them opens", {11: 140})
    s.hush(4, "zip_mouth", DUSK, "A mouth, wide open", "zipped")
    s.builtin(5, 0)
    s.icon(6, 2, "loud_toucan", 0, DUSK, "A toucan, going on")
    s.icon(7, 0.4, "loud_toucan", 1, DUSK, "and on", {11: 180})
    s.title(8)
    s.beams(8, 3, "fireflies", GR, W, 2.2)
    s.icon(9, 1.2, "galago_face", 1, DUSK, "The bush baby: one eye open", {8: 165})
    s.beams(9, 3.8, "moonrise", GR, W, 2.1)
    s.icon(10, 1.95, "galago_leap", 0, DUSK, "It clings to a trunk", {11: 165})
    s.icon(11, 0, "galago_leap", 1, DUSK, "It jumps", {11: 190}, size=310)
    s.hush(12, "padlocked_bubble", DUSK, "A speech bubble, a padlock standing by", "padlocked", {8: 168})
    s.beams(12, 3, "prowl", GR, W, 2.4)
    s.icon(13, 1.4, "galago_face", 2, DUSK, "Both eyes open", {8: 170}, "corners")
    s.icon(13, 3.6, "clockwork_teeth", 0, DUSK, "Clockwork teeth, chattering", {11: 200})
    s.icon(14, 1.6, "clockwork_teeth", 1, DUSK, "Snap", {11: 220})
    s.rise(15, 0.2, 1.7, lambda i: m.spec((m.LINE, m.X, m.STAR8)[min(2, i)], color=(GR, W)[i % 2], rotate=(64 - 11 * i) % 65, zoom=205, vmove=214), "RISER: one beam, two, eight")
    s.hush(16, "bubble_flytrap", DUSK, "A flytrap, open, under a speech bubble", "swallowed", {8: 168})
    _sweep(s, 16)
    _fill(s, 18, GR, W)
    s.icon(19, 0.15, "galago_face", 3, PALE, "It has had enough", {11: 150}, "rays")


def _awake(s: Score) -> None:
    """Bars 20-35: amber. Two bars of bass and beams, two of voice and a chatterbox; the tag shuts it up."""
    s.drop(20, [m.spec(m.STAR12, color=AM, rotate=244), m.spec(m.RING, "arcs", color=W, size=40, rotate=214), m.spec(m.SUN, "arcs", color=AM, rotate=236), m.spec(m.WEDGES, color=GR, rotate=246, zoom=205),
                m.spec(m.STAR8, color=W, rotate=250), m.spec(m.SAW_RING, "arcs", color=AM, rotate=240)], "DROP: the night snaps open")
    s.eyes(20, 2.5, 3, {7: 150})
    s.beams(21, 1.25, "pupils", AM, W, 2.3, WUB)
    s.icon(21, 3.6, "galago_leap", 1, PALE, "It is off", {11: 205}, "", 310)
    s.icon(22, 1.8, "gossip_parrots", 0, LIME, "Two parrots gossiping", {8: 195})
    s.icon(22, 3.9, "gossip_parrots", 1, LIME, "The other one answers", {11: 205})
    s.hush(24, "bubble_jar", AMBER, "A speech bubble over a jam jar", "in the jar, the lid on", FAST)
    s.beams(24, 3, "pupils", AM, GR, 2.4, WUB)
    s.icon(25, 1.4, "bush_with_eyes", 2, DUSK, "The bush looks left", {8: 172}, "posts")
    s.beams(26, 0, "fronds", GR, AM, 2.2)
    s.icon(26, 2.2, "knock_woodpecker", 0, AMBER, "A woodpecker draws back", {11: 190}, "corners")
    s.icon(27, 0.3, "knock_woodpecker", 1, AMBER, "and knocks", {8: 198})
    s.title(28)
    s.beams(28, 3, "trunks", GR, AM, 2.4)
    s.icon(29, 1.4, "galago_leap", 0, PALE, "On to the next trunk", FAST, "corners")
    s.beams(30, 0, "babble", AM, W, 2.2, CHOPS)
    s.icon(30, 2, "rotary_telephone", 0, AMBER, "A telephone rings", {11: 215}, "corners")
    s.icon(31, 0, "rotary_telephone", 1, AMBER, "It is for the whole forest", {8: 200})
    s.hush(32, "loud_toucan", DUSK, "The toucan again", "a peg on its bill", BEND, (0, 2), 2.05)
    s.beams(32, 3, "prowl", AM, W, 2.4)
    s.logo(33, 1.4, "knot_hexagon", ("yellow", "white"), FAST)
    s.beams(34, 0, "ziplines", AM, GR, 2.2)
    s.icon(34, 2.2, "clockwork_teeth", 0, LIME, "The teeth again", {11: 215}, "corners")
    s.icon(35, 0.15, "clockwork_teeth", 1, LIME, "Snap", {11: 235})


def _temper(s: Score) -> None:
    """Bars 36-51: ember. The voice never stops now, so nor do the chatterboxes; it finds a pair of headphones."""
    s.drop(36, [m.spec(m.WEDGES, color=R, rotate=248, zoom=205), m.spec(m.STAR12, color=AM, rotate=240), m.spec(m.X, color=W, rotate=246), m.spec(m.SUN, "arcs", color=R, rotate=248), m.spec(m.SHARDS, color=AM, rotate=242),
                m.spec(m.STAR12, color=R, rotate=250)], "DROP: its temper goes")
    s.icon(36, 2.6, "galago_face", 5, HOT, "It finds a pair of headphones", FAST, "corners")
    s.beams(37, 1.25, "bounding", R, AM, 2.4)
    s.icon(37, 3.7, "galago_rave", 0, ("green", "yellow", "white"), "It dances", FAST)
    s.beams(38, 2.3, "babble", R, W, 2, CHOPS)
    s.haze(39, 0, "triangle_corridor", ("red", "yellow"), "a corridor of red, turning")
    s.hush(40, "rotary_telephone", EMBER, "The telephone, off the hook", "hung up", FAST, (1, 2), 2.1)
    s.beams(40, 3, "dizzy_dark", R, AM, 2.4)
    s.icon(41, 1.4, "galago_rave", 1, ("green", "yellow", "white"), "The other foot", FAST, "posts")
    s.beams(42, 0, "fronds", AM, R, 2.2)
    s.icon(42, 2.45, "shouting_nest", 0, EMBER, "A nest, two of them shouting", {11: 205})
    s.beams(43, 1.1, "ziplines", R, W, 2.8, CHOPS)
    s.title(44)
    s.beams(44, 3, "vines", R, AM, 2.4)
    s.eyes(45, 1.4, 4, {7: 165}, ("yellow", "red", "white"))
    s.beams(46, 0, "prowl", R, W, 2.2)
    s.icon(46, 2.2, "can_telephone", 1, EMBER, "Two tin cans and a string", {8: 195}, "corners")
    s.icon(47, 0.2, "four_mouths", 0, EMBER, "Everyone talks at once", {11: 225})
    s.hush(48, "struck_hailer", EMBER, "The loudhailer, louder", "struck out", {8: 200}, (1, 2))
    s.beams(48, 3, "nightflowers", R, AM, 2.4)
    s.logo(49, 1.4, "knot_diamond", ("red", "yellow"), FAST)
    s.beams(50, 0, "dizzy_dark", AM, R, 2.2)
    s.icon(50, 2.2, "shouting_nest", 1, EMBER, "The nest, the other one now", {11: 215})
    s.icon(51, 0.15, "four_mouths", 1, EMBER, "Everyone else answers", {11: 235})


def _chase(s: Score) -> None:
    """Bars 52-67: lime. The first drop again: this time it is a chase."""
    s.drop(52, [m.spec(m.FAN5, color=GR, rotate=248, zoom=200), m.spec(m.STAR12, color=W, rotate=244), m.spec(m.BARS, color=GR, hmove=246), m.spec(m.TREFOIL, color=W, rotate=250), m.spec(m.STAR8, color=AM, rotate=246),
                m.spec(m.WEDGES, color=GR, rotate=250)], "DROP: leaves everywhere")
    s.icon(52, 2.6, "bush_with_eyes", 3, DUSK, "The bush has ears", FAST, "posts")
    s.beams(53, 1.25, "trunks", GR, W, 2.4)
    s.icon(53, 3.7, "galago_leap", 0, DUSK, "From this trunk", {8: 195}, "corners")
    s.icon(54, 1.8, "galago_leap", 1, DUSK, "through the air", {11: 215}, size=315)
    s.icon(54, 3.95, "galago_leap", 2, DUSK, "to that one", FAST)
    s.hush(56, "shut_clam", LIME, "A clam, open, chattering", "clammed up", {11: 190})
    s.builtin(56, 2.5)
    s.icon(58, 1.5, "gossip_parrots", 0, LIME, "The parrots have seen it too", FAST, "corners")
    s.beams(59, 0.2, "bounding", GR, AM, 3.6, CHOPS)
    s.title(60)
    s.beams(60, 3, "pupils", GR, W, 2.4, WUB)
    s.icon(61, 1.4, "moon_canopy", 1, ("green", "white", "yellow"), "The moon has moved", SPIN, "posts")
    s.beams(62, 0, "vines", W, GR, 2.2)
    s.icon(62, 2.1, "gossip_parrots", 1, LIME, "At it again", {8: 195})
    s.icon(63, 0, "can_telephone", 0, LIME, "A word on its way down a string", {8: 195})
    s.hush(64, "clapped_book", LIME, "A long story", "clapped shut", FAST, early=2.05)
    s.beams(64, 3, "fireflies", GR, AM, 2.4)
    s.pic(65, 1.4, "The A-Knot in an amber eye", brand.knot("white", 290, budget=40) + _lines([_ring(0, 0, 215, 12)], "yellow") + _lines([_arc(0, -60, 335, 325, 150, 30, 6), _arc(0, 60, 335, 325, 210, 330, 6)], "green"), FAST, "logo:knot_in_eye")
    s.beams(66, 0, "nightflowers", GR, W, 2.2)
    s.icon(66, 2.2, "four_mouths", 0, LIME, "And everyone talks at once", {11: 225})
    s.beams(67, 0.8, "moonrise", W, GR, 3.2)


def _moonlight(s: Score) -> None:
    """Bars 68-83: cyan. Eight bars of beams in the haze with nothing but the title among them; then it nods off, and the fill wakes it."""
    s.eyes(68, 0, 0, {11: 120}, ("yellow", "white", "cyan"))
    s.light(68, 2.4, "forest", 0, "moonlight between the trunks")
    s.haze(69, 0.8, "breathing_cone", ("cyan",), "a cone of light, breathing")
    s.haze(69, 3.4, "triangle_corridor", ("cyan", "white"), "a corridor through the trees")
    s.light(70, 1.6, "lookout", 0, "two eyes, a beam from each, looking down")
    s.haze(71, 0.2, "laser_harp", ("cyan", "white"), "stems, a draught in them")
    s.title(72)
    s.haze(72, 3.4, "corkscrew", ("cyan",), "a coil to look down")
    s.haze(73, 1.8, "ladder_climb", ("cyan", "white", "cyan"), "rungs of light, climbing")
    s.light(74, 0.2, "forest", 1, "the trunks again, faster")
    s.light(74, 2.2, "lookout", 1, "the two beams swing across the room")
    s.play(75, 1, struck((0, .25, .5, .75, 1, 1.5, 2), [m.spec(m.X if i % 2 else m.STAR8, color=(W, CY)[i % 2], rotate=(64 - 9 * i) % 65, hmove=(0, 222)[i % 2], zoom=200) for i in range(7)], 3), "The voice caught on a syllable: a star stammering", "list:stammer")
    s.icon(76, 0, "corked_bubble", 1, MOON, "SHUT: corked, the bubble still inside", {8: 168}, "corners", 290, "hush")
    s.builtin(76, 2.5)
    s.icon(78, 0.6, "galago_nap", 0, MOON, "Asleep again, nearly", {11: 115})
    s.rise(79, 0, 1.9, lambda i: m.spec((m.VLINE, m.BARS, m.STAR12)[min(2, i)], color=(CY, W)[i % 2], rotate=(64, 40, 210)[min(2, i)], zoom=215, vmove=225), "RISER: something coming up through the leaves")
    s.hush(80, "hollow_door", MOON, "A lamp on in a hollow tree", "shut for the night", {8: 165})
    _sweep(s, 80)
    _fill(s, 82, CY, W)
    s.icon(83, 0.15, "galago_face", 4, PALE, "It zips its own mouth", {11: 150}, "rays")


def _disco(s: Score) -> None:
    """Bars 84-99: amber. The silent disco: the chatterboxes come back one by one, in headphones."""
    s.drop(84, [m.spec(m.STAR12, color=W, rotate=250), m.spec(m.SUN, "arcs", color=AM, rotate=244), m.spec(m.STAR8, color=GR, rotate=248), m.spec(m.WEDGES, color=AM, rotate=250, zoom=205), m.spec(m.SAW_RING, "arcs", color=W, rotate=246),
                m.spec(m.STAR12, color=AM, rotate=240, zoom=200)], "DROP 2: the silent disco")
    s.eyes(84, 2.7, 5, {7: 160})
    s.beams(85, 1.4, "pupils", AM, W, 2.3, WUB)
    s.icon(85, 3.8, "galago_rave", 0, PALE, "It dances", FAST)
    s.icon(86, 2.2, "loud_toucan", 3, DUSK, "The toucan, in headphones", {8: 200}, "posts")
    s.haze(87, 0.1, "searchlights", ("yellow", "white"), "two beams lean out of the trees")
    s.hush(88, "can_telephone", AMBER, "The last call down the string", "cut off", {8: 198}, (0, 2), 2.05)
    s.beams(88, 3, "moonrise", AM, W, 2.4)
    s.icon(89, 1.4, "gossip_parrots", 2, LIME, "The parrots, in headphones", FAST, "corners")
    s.beams(90, 0, "fronds", GR, AM, 2.3)
    s.icon(90, 2.3, "galago_rave", 2, PALE, "Both feet off the branch", FAST)
    s.haze(91, 0.8, "fan_swing", ("yellow",), "a fan of amber across the clearing")
    s.title(92)
    s.beams(92, 3, "dizzy_dark", AM, GR, 2.4)
    s.logo(93, 1.4, "knot_viewfinder", ("yellow", "white"), FAST)
    s.beams(94, 0, "trunks", GR, W, 2.4)
    s.icon(94, 2.4, "shouting_nest", 2, AMBER, "The whole nest, in headphones", FAST)
    s.haze(95, 0.3, "scissor_planes", ("yellow", "green"), "two blades of light")
    s.hush(96, "burst_bubble", AMBER, "One last speech bubble, and a thorn", "burst", {8: 185})
    s.beams(96, 3, "nightflowers", AM, W, 2.4)
    s.icon(97, 1.4, "moon_in_headphones", 0, AMBER, "The moon, in headphones", FAST, "corners")
    s.icon(97, 3.6, "clockwork_teeth", 2, LIME, "Even the teeth", FAST)
    s.rise(98, 2.3, 3.4, lambda i: m.spec((m.STAR8, m.WEDGES, m.STAR12)[i % 3], color=(AM, W)[i % 2], rotate=(236, 214)[i % 2], zoom=215), "RISER: sparks")


def _forest_dances(s: Score) -> None:
    """Bars 100-115: the peak and the only rainbow."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(100, [m.spec(m.STAR12, color=six[0], rotate=250), m.spec(m.PETALS, "arcs", color=six[1], rotate=240), m.spec(m.WEDGES, color=six[2], rotate=248, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250), m.spec(m.STAR8, color=six[4], rotate=244),
                 m.spec(m.BLOOM, "arcs", color=six[6], rotate=250)], "DROP: the whole forest, in every colour")
    s.eyes(100, 2.8, 6, {7: 185}, ("yellow", "purple", "cyan"))
    s.beams(101, 1.4, "nightflowers", W, W, 2.4)
    s.icon(101, 3.8, "galago_rave", 2, SIX, "It leaps, a colour a limb", {8: 212})
    s.beams(102, 2.4, "bounding", W, W, 2.3, CHOPS)
    s.icon(103, 0.8, "gossip_parrots", 2, SIX, "The parrots dance", {8: 212}, "posts")
    s.title(104)
    s.beams(104, 3, "fronds", W, W, 2.4)
    s.beams(105, 1, "trunks", W, W, 2.5)
    s.icon(105, 3.5, "galago_rave", 1, SIX, "Left foot", {8: 212}, "corners")
    s.icon(106, 2.2, "shouting_nest", 2, SIX, "The nest dances", {8: 212})
    s.haze(107, 0.1, "sunburst_breathe", ("purple",), "beams out of one bright point")
    s.hush(108, "zip_mouth", SIX, "The first mouth of all", "zipped, and smiling about it", {11: 235}, (0, 2), 2.05)
    s.beams(108, 3, "dizzy_dark", W, W, 2.4)
    s.beams(109, 1, "moonrise", W, W, 2.5)
    s.logo(109, 3.5, "knot_rainbow", SIX[:2], {8: 212})
    s.icon(110, 2.1, "galago_rave", 3, SIX, "Right foot", {8: 212})
    s.beams(111, 0.8, "babble", W, W, 3.2, CHOPS)
    s.icon(112, 0, "moon_in_headphones", 1, SIX, "SHUT: even the moon has its headphones on", {8: 212}, "rays", 300, "hush")
    s.beams(112, 3, "vines", W, W, 2.4)
    s.beams(113, 1, "pupils", W, W, 2.5)
    s.icon(113, 3.5, "galago_rave", 0, SIX, "And again", {8: 212}, "posts")
    s.icon(114, 2.1, "galago_face", 5, SIX, "Not a word", {8: 212})
    s.rise(115, 0.8, 3.1, lambda i: m.spec((m.STAR12, m.WEDGES, m.SUN, m.STAR8)[i % 4], *(("arcs",) if i % 4 == 2 else ()), color=six[(2 * i) % 7], rotate=(236, 214)[i % 2], zoom=215), "Sparks, faster and faster, until it all stops")
    s.rainbow = False


def _asleep(s: Score) -> None:
    """Bars 116-122: only the pads. Leaves coming down, the credit, the title, and the bush baby back where it began."""
    s.eyes(116, 0, 2, {11: 115})
    s.builtin(117, 0)
    s.pic(118, 2, "Credit: BUSHBABY, two eyes over it", words("BUSHBABY", ("green",), 170, 325, 84, 0, -70) + _lines([ring for x in (-85, 85) for ring in (_ring(x, 170, 64, 11), _ring(x, 170, 24, 6))], "yellow"), {11: 110}, "credit", ARTIST.upper())
    s.title(120)
    s.icon(121, 1.6, "moon_in_headphones", 1, DUSK, "The moon, listening", {11: 115})
    s.icon(122, 0.2, "galago_nap", 1, DUSK, "Asleep", {11: 110})
    s.dark(bar(END), "dark")


PARTS = (_dusk, _awake, _temper, _chase, _moonlight, _disco, _forest_dances, _asleep)


def score() -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score()
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: ignored; the show needs no page, and prints only the title and the artist."""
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
