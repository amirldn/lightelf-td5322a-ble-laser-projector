"""Ladbroke Grove, AJ Tracey: one carnival day on one west London street, from the first feather to the last bus.

THE GRID (measured in the owner's own file, 190.537 s; the row says 190.537)
  134.0 BPM, bar 0 = 0.000 s (the first sample), a bar = 1.79104 s, a beat = 0.44776 s. 103 claps on beats 2 and 4 of bars 8-95 sit a median of
  0.0001 s off that grid, early and late alike; at 133.99 or 134.01 they drift. The kick is on beat 1, and near 2.9 and 3.5: two-step garage.
  tools.beatgrid agrees on 134.0 (its "first beat", 0.239 s, is half a beat off: an offbeat hat).
  Voice: the start of each of the 95 lines was read off the voice band, good to about a quarter of a beat; a web .lrc was only a guide (0.1 to 0.4 s
  early). Two traps: chorus lines begin on the push, a tenth of a beat before the bar; verse lines put their rhyme on beats 4 and 4 1/2.

THE STORYBOARD
  The motif is the feathered headdress, and it only ever grows: one feather falling (bar 0), three (10), five (20), a fan of three, five, seven and nine
  beams in the smoke (32-38), seven beams of sun (41), nine feathers in every colour (56), eleven (60), thirteen beams (61). On the way home they come off
  again: seven, five, three (96-98), and one on the ground (103).
  Colour: yellow, green and white is the street by day; the hooks are purple, what is behind the mask; verse 1 is a yellow and red midday; verse 2 is
  after dark, purple, white and cyan. Never more than three at once, but for bars 56 to 63.
  bars   0-7   a voice cut up and looped: a feather comes down a step on every cut; three houses asleep, then lit; the street's nameplate is the title
  bars   8-15  hook 1, the bass and the shuffle: a mask, a tear under it, eyes, three masks alike; the drums drop out, a whistle
  bar  16      DROP: chorus 1. The MC, his name, the deck, the record in two, the crowned microphone, back to the top, the mast, the boxes
  bar  24      the drums stop on one word: bubbles; a steel pan, a square car, a tortoise in no hurry
  bars  32-39  hook 2: HAZE, eight bars and not one picture; the headdress is a fan of beams, then it folds
  bar  40      DROP: verse 1, midday, each line's own thing: chimneys, the grill, a coconut, the bus, a shutter, a wave, a dancer, a watch
  bar  48      the same eight lines again: hotter, every picture a step on
  bar  56      DROP and PEAK: chorus 2, every colour, the only time; bunting over the whole road. To bar 64
  bar  64      the drums stop on the word again: green and purple; a bus stop, the train over the bridge, the projector's own dancer
  bars  72-79  hook 3: this time in words, and behind them somebody takes the mask off: a smile
  bar  80      DROP: verse 2, night: guitar, star, tower, blue light, the square car parked, two up on somebody's shoulders, a cold coin
  bar  88      again; a float goes by, the projector's own winged lion
  bars  96-99  hook 4, the bass gone: feathers coming off, the last bus
  bars 100-103 no drums: AJ TRACEY, then the nameplate, lit; one feather; dark from 186.5 s, where the music ends

Lyrics: read at run time from the owner's own page if it is there (LYRICS_FILE). Without it the picture behind each word is shown big instead.
"""
from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

_arc, _all = icons.arc, icons.arrange


# --- what is on the street (strokes in a box of -100..100, y up). Roles: 0 the thing, 1 its detail, 2 what lights it --------------------

def _polar(x: float, y: float, r: float, deg: float) -> list:
    return [x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))]


def _box(x0: float, y0: float, x1: float, y1: float) -> list:
    return [[x0, y0], [x0, y1], [x1, y1], [x1, y0], [x0, y0]]


def _plume(x: float, y: float, deg: float, long: float, fat: float, role: int = 0, bend: float = 0) -> tuple:
    """One feather as one stroke: up one edge, over the tip, back down the other."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    shape = ((0, 0), (.5, .75), (.84, 1), (1, 0), (.84, -1), (.5, -.75), (0, 0))
    return role, [[x + long * f * c - (fat * w + bend * f * f) * s, y + long * f * s + (fat * w + bend * f * f) * c] for f, w in shape]


def _dress(count: int, y: float = -34, inner: float = 34, spread: float = 156, eyes: bool = True) -> list:
    """The headdress: `count` feathers fanned over a band, and the face under it behind its mask."""
    out = []
    for i in range(count):
        deg = 90 + spread / 2 - spread * i / max(1, count - 1) if count > 1 else 90
        x, yy = _polar(0, y, inner, deg)
        a = math.radians(deg)
        reach = min(96 / max(.01, abs(math.cos(a))), (96 - y) / max(.01, math.sin(a))) - inner      # to the edge of the box, whichever is nearer
        out.append(_plume(x, yy, deg, reach * (.97 if i % 2 == 0 or count < 5 else .84), min(15, 74 / count), 2 * (i % 2)))
    out.append((1, _arc(0, y, inner - 4, inner - 4, 0, 180, 7)))
    if eyes:
        out += [(1, [[-30, y], [-24, y - 36], [0, y - 58], [24, y - 36], [30, y]]), (1, [[-22, y - 12], [-13, y - 5], [-5, y - 14], [-22, y - 12]]),
                (1, [[22, y - 12], [13, y - 5], [5, y - 14], [22, y - 12]])]
    return out


def feather_crown(k: int = 0) -> list:
    """The headdress of the whole show. Every step it has more feathers: 3, 5, 7."""
    return _dress((3, 5, 7)[k % 3])


def falling_feather(k: int = 0) -> list:
    """One feather coming down: every step it has swung the other way, lower."""
    deg, x, y = ((62, -36, 0), (128, 34, -6), (18, -60, -30))[k % 3]
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    quill = [[x - 34 * c, y - 34 * s], [x + 88 * c, y + 88 * s]]
    barbs = [(1, [[x + d * c, y + d * s], [x + (d + 22) * c - side * 15 * s, y + (d + 22) * s + side * 15 * c]]) for d, side in ((8, 1), (24, -1), (40, 1), (54, -1))]
    return [_plume(x, y, deg, 104, 24, 0, (14, -14, 10)[k % 3]), (1, quill)] + barbs


def carnival_mask(k: int = 0) -> list:
    """A feathered mask: 0 on, nobody to be seen, 1 a tear under it, 2 lifted off, the face behind it smiling."""
    k %= 3
    up, tip = (0, 0, 46)[k], (0, 0, 14)[k]
    rim = [[-88, 18], [-54, 40], [-18, 28], [0, 18], [18, 28], [54, 40], [88, 18], [72, -22], [38, -36], [10, -14], [-10, -14], [-38, -36], [-72, -22], [-88, 18]]
    hole = lambda x: [[x - 20, 4], [x, 14], [x + 20, 4], [x, -10], [x - 20, 4]]
    mask = [(0, rim), (1, hole(-42)), (1, hole(42)), _plume(62, 34, 62, 62, 11, 2), _plume(74, 26, 34, 50, 10, 2), _plume(46, 40, 90, 58, 10, 2)]
    out = _all(mask, dx=-7, dy=up - (11 if k == 2 else 8), turn=tip, scale=.62 if k == 2 else .9)
    if k == 1:
        out += [(1, [[-46, -44], [-58, -70], [-46, -84], [-34, -70], [-46, -44]])]
    if k == 2:
        out += [(1, [[-60, 0], [-50, -52], [0, -96], [50, -52], [60, 0]]), (1, _arc(-24, -22, 9, 7, 180, 0, 3)), (1, _arc(24, -22, 9, 7, 180, 0, 3)),
                (1, _arc(0, -50, 24, 18, 200, 340, 5))]
    return out


def three_masks(k: int = 0) -> list:
    """Three masks in a row, all alike; on the next step the one in the middle has turned its head."""
    rim = [[-44, 8], [-26, 20], [0, 10], [26, 20], [44, 8], [34, -14], [12, -14], [0, -4], [-12, -14], [-34, -14], [-44, 8]]
    out = []
    for i, (x, y) in enumerate(((-54, 44), (50, 44), (0, -40))):
        lift, odd = 1.0, k % 2 and i == 2
        out += [(2 if odd else 0, [[x + (1.4 if odd else lift) * px, y + (1.4 if odd else 1) * py] for px, py in rim])]
        out += [(1, [[x + dx - 7, y + 3], [x + dx + 7, y + 3]]) for dx in ((-20, 20) if not odd else (-28, 28))]
        out += [_plume(x + 28, y + 18, 60, 34 if not odd else 58, 7, 1)]
    return out


def terrace_street(k: int = 0) -> list:
    """Three tall houses in a row: 0 asleep, 1 the windows lit, 2 bunting strung across them."""
    k %= 3
    out = [(0, [[-98, -92], [-98, 50], [-88, 50], [-88, 70], [-72, 70], [-72, 50], [-22, 50], [-22, 70], [-8, 70], [-8, 50], [44, 50], [44, 70], [58, 70], [58, 50], [98, 50], [98, -92]]),
           (0, [[-33, 50], [-33, -92]]), (0, [[33, 50], [33, -92]])]
    for x in (-66, 0, 66):
        out.append((1, [[x - 22, -92], [x - 22, -46], [x - 4, -46], [x - 4, -92]]))
        out += [(1, _box(x - 20, 8, x - 6, 34)), (1, _box(x + 6, 8, x + 20, 34))] if k != 1 else [(2, [[x - 20, 8], [x - 20, 34], [x + 20, 34], [x + 20, 8], [x - 20, 8]]), (2, [[x, 8], [x, 34]])]
    if k == 2:
        out = [p for i, p in enumerate(out) if i < 3 or i % 3 != 2] + [(2, [[-98, 92], [-80, 72], [-68, 86], [-46, 62], [-32, 80], [-6, 58], [8, 78], [36, 62], [48, 82], [74, 72], [98, 92]])]
    return out


def street_shutter(k: int = 0) -> list:
    """A shop under its awning: 0 open, fruit in boxes out in front, 1 the shutter half way down, 2 shut."""
    k %= 3
    scallop = [[-96, 40]] + [[-96 + 24 * i + dx, y] for i in range(8) for dx, y in ((12, 26), (24, 40))]
    out = [(0, [[-96, 40], [-72, 88], [72, 88], [96, 40]]), (2, scallop[:17]), (0, [[-84, 28], [-84, -92], [84, -92], [84, 28]])]
    if k == 0:
        return out + [(1, [[-70, -40], [70, -40], [58, -72], [-58, -72], [-70, -40]])] + [(2, _arc(x, -30, 11, 11, 0, 180, 4)) for x in (-46, -16, 16, 46)]
    ys = (14, -6, -26) if k == 1 else (12, -10, -32, -54, -76)
    return out + [(1, [[-84, y], [84, y]]) for y in ys] + [(1, [[-10, ys[-1] - 2], [10, ys[-1] - 2]])]


def red_double_decker(k: int = 0) -> list:
    """A double-decker: 0 at the stop, 1 pulling away, its lamps on."""
    d = (-4, 8)[k % 2]
    out = [(0, [[-86 + d, -62], [-86 + d, 66], [-74 + d, 76], [74 + d, 76], [84 + d, 64], [86 + d, -62], [-86 + d, -62]]),
           (1, [[-76 + d, 58], [76 + d, 58], [76 + d, 24], [-76 + d, 24], [-76 + d, 58]]), (1, [[-26 + d, 58], [-26 + d, 24]]), (1, [[26 + d, 58], [26 + d, 24]]),
           (1, [[-44 + d, -46], [-44 + d, 0], [76 + d, 0], [76 + d, -30], [-44 + d, -30]]), (1, [[-76 + d, -56], [-76 + d, 2], [-56 + d, 2], [-56 + d, -56]]),
           (2, _arc(-48 + d, -66, 17, 17, 90, 450, 7)), (2, _arc(48 + d, -66, 17, 17, 90, 450, 7))]
    return out + ([(2, [[90, -44], [100, -42]]), (2, [[-86, 40], [-100, 40]]), (2, [[-86, 14], [-100, 14]])] if k % 2 else [])


def request_stop(k: int = 0) -> list:
    """A bus stop: 0 nobody, 1 somebody waiting under the shelter, with feathers on."""
    out = [(0, [[-74, -92], [-74, 92]]), (0, _box(-74, 52, -34, 90)), (1, [[-64, 76], [-44, 76]]), (1, [[-64, 64], [-44, 64]]),
           (0, [[-20, -92], [-20, 34], [96, 46], [96, -92]]), (1, [[-6, -52], [84, -52]])]
    if k % 2:
        out += [(2, _arc(40, -2, 11, 13, 90, 450, 7)), (2, [[40, -16], [40, -50], [62, -52], [64, -90]]), (2, [[40, -24], [58, -36]])] + [_plume(40, 10, a, 30, 6, 1) for a in (130, 90, 50)]
    return out


def pan_and_mallets(k: int = 0) -> list:
    """A steel pan with two mallets over it: 0 the left one down, 1 the right one, 2 both, and the notes flying off."""
    k %= 3
    rim = (0, _arc(0, 0, 88, 30, 0, 360, 16))
    bowl = (0, [[-88, 0], [-72, -46], [-34, -70], [34, -70], [72, -46], [88, 0]])
    notes = [(1, _arc(x, y, rx, ry, 0, 360, 6)) for x, y, rx, ry in ((-46, 4, 20, 9), (2, 14, 20, 8), (46, 2, 20, 9), (0, -12, 22, 9))]
    down, up = (lambda s: (2, [[s * 98, 74], [s * 40, 14]])), (lambda s: (2, [[s * 98, 84], [s * 58, 62]]))
    sticks = [down(-1) if k in (0, 2) else up(-1), down(1) if k in (1, 2) else up(1)]
    fly = [(2, [[x, y], [x * 1.12, y + 22]]) for x, y in (((-40, 30), (-22, 40)), ((40, 30), (22, 40)), ((-40, 34), (40, 34)))[k]]
    return [rim, bowl] + notes + sticks + fly


def carnival_whistle(k: int = 0) -> list:
    """A whistle on its cord: 0 quiet, 1 blown."""
    body = [[-88, 34], [-88, 8], [-24, 8]] + _arc(18, -14, 46, 46, 150, 395, 11) + [[56, 34], [-88, 34]]
    out = [(0, body), (1, [[-30, 34], [-30, 16], [-6, 16], [-6, 34]]), (1, _arc(18, -14, 14, 14, 0, 360, 7)),
           (2, [[64, -18], [84, -10], [92, -40], [74, -72], [40, -92], [-20, -88]])]
    return out + ([(2, [[-26 + 14 * i, 46], [-40 + 26 * i, 86]]) for i in range(4)] if k % 2 else [])


def stacked_system(k: int = 0) -> list:
    """A sound system on the pavement, boxes on boxes: every step it throws further."""
    k %= 3
    out = [(0, _box(-52, -94, 52, 90)), (0, [[-52, -28], [52, -28]]), (0, [[-52, 40], [52, 40]]),
           (1, _arc(0, -61, 26, 26, 0, 360, 10)), (1, _arc(0, 6, 26, 26, 0, 360, 10)), (1, _arc(-24, 65, 13, 13, 0, 360, 6)), (1, _arc(24, 65, 13, 13, 0, 360, 6))]
    for i in range(k):
        r = 22 + 18 * i
        out += [(2, _arc(52 + 8 * i, -20, r * .7, r * 1.6, -50, 50, 4)), (2, _arc(-52 - 8 * i, -20, r * .7, r * 1.6, 230, 130, 4))]
    return out


def leaping_mc(k: int = 0) -> list:
    """Somebody on the microphone: 0 leaning in to it, 1 off the ground, an open arm out."""
    if k % 2 == 0:
        return [(0, _arc(-4, 66, 18, 20, 270, -90, 8)), (0, [[-8, 44], [-22, -18], [-52, -52], [-58, -94]]), (0, [[-22, -18], [18, -46], [22, -94]]),
                (0, [[-10, 34], [22, 12], [34, 48]]), (2, [[30, 46], [20, 62], [32, 70], [42, 54], [30, 46]]), (0, [[-10, 34], [-54, 22], [-74, 54]]), (1, [[52, 58], [78, 66]]), (1, [[52, 44], [82, 40]])]
    return [(0, _arc(4, 74, 17, 19, 270, -90, 8)), (0, [[4, 54], [0, -4], [-42, -14], [-66, -54]]), (0, [[0, -4], [40, -20], [30, -66]]),
            (0, [[2, 42], [34, 28], [38, 60]]), (2, [[34, 58], [24, 72], [36, 82], [46, 66], [34, 58]]), (0, [[2, 42], [-46, 50], [-84, 86]]),
            (1, [[56, 70], [84, 80]]), (1, [[56, 56], [88, 54]]), (1, [[-44, -88], [48, -88]])]


def mashed_deck(k: int = 0) -> list:
    """A turntable: 0 playing, 1 the arm jumping, 2 the record in two halves."""
    k %= 3
    out = [(0, _box(-96, -70, 96, 74))]
    if k == 2:
        out += [(1, _arc(-34, 8, 56, 56, 100, 280, 9) + [[-12, -22], [-40, -4], [-20, 22], [-44, 63]]), (1, _arc(-10, -4, 56, 56, -80, 100, 9) + [[-6, 24], [10, -4], [-12, -24], [0, -59]])]
    else:
        out += [(1, _arc(-22, 2, 60, 60, 0, 360, 16)), (1, _arc(-22, 2, 18, 18, 0, 360, 7)), (2, _arc(-22, 2, 40, 40, 200 + 90 * k, 260 + 90 * k, 4))]
    arm = ([[76, 58], [76, -8], [38, -36]], [[76, 58], [84, 10], [52, 4]], [[76, 58], [98, 30], [90, 4]])[k]
    return out + [(2, arm), (0, _arc(76, 60, 8, 8, 0, 360, 5)), (1, [[60, -54], [86, -54]])]


def crowned_mic(k: int = 0) -> list:
    """A microphone standing up: 0 on its own, 1 wearing a crown, 2 the crown and rays."""
    k %= 3
    out = [(0, _arc(0, 22, 30, 34, -50, 230, 11)), (0, [[-22, -4], [22, -4]]), (1, [[-27, 34], [27, 34]]), (1, [[-29, 16], [29, 16]]), (0, [[-18, -4], [-10, -94], [10, -94], [18, -4]])]
    if k:
        out += [(2, [[-32, 58], [-42, 98], [-16, 78], [0, 100], [16, 78], [42, 98], [32, 58], [-32, 58]])]
    if k == 2:
        out += [(1, [[s * 52, y], [s * 92, y * 1.5 - 6]]) for s in (-1, 1) for y in (50, 22, -4)]
    return out


def signal_mast(k: int = 0) -> list:
    """A pirate-radio mast on a roof: every step the signal goes further."""
    k %= 3
    out = [(0, [[-34, -92], [0, 48], [34, -92]]), (0, [[-22, -44], [16, -20], [-10, 6]]), (0, [[22, -44], [-16, -20], [10, 6]]), (0, [[-98, -92], [98, -92]])]
    for i in range(k + 1):
        r = 24 + 25 * i
        out += [(1 + i % 2, _arc(0, 52, r, r, -38, 38, 4)), (1 + i % 2, _arc(0, 52, r, r, 218, 142, 4))]
    return out


def wheel_it_up(k: int = 0) -> list:
    """Back to the top: two arrows running backwards round a record."""
    a = (0, 60)[k % 2]
    out = [(1, _arc(0, 0, 34, 34, 0, 360, 10)), (1, _arc(0, 0, 8, 8, 0, 360, 5))]
    for s in (0, 180):
        run = _arc(0, 0, 78, 78, 200 + s + a, 60 + s + a, 8)
        end = 60 + s + a
        out.append((0, run[::1]))
        out.append((0, [_polar(0, 0, 100, end + 24), _polar(0, 0, 78, end - 8), _polar(0, 0, 54, end + 24)]))
    return out


def rising_bubbles(k: int = 0) -> list:
    """Bubbles, coming up: every step they are higher, and one has burst."""
    k %= 3
    out = []
    for i, (x, y, r) in enumerate(((-58, -50, 32), (18, -62, 26), (62, -6, 34), (-18, 16, 24), (-66, 52, 22), (26, 66, 28))):
        y = (y + 38 * k + 100) % 200 - 100
        y = max(-98 + r, min(98 - r, y))
        if i == (5, 3, 2)[k]:
            out += [(2, [_polar(x, y, r * .5, d), _polar(x, y, r, d)]) for d in range(0, 360, 60)]
        else:
            out += [(i % 2, _arc(x, y, r, r, 0, 360, 8)), (2, _arc(x, y, r * .6, r * .6, 110, 170, 1))]
    return out


def street_jeep(k: int = 0) -> list:
    """A square four-by-four, no badge: 0 cruising, 1 up on its back wheels, 2 parked, somebody at the wheel."""
    k %= 3
    body = [[-94, -34], [-94, 16], [-84, 62], [36, 62], [54, 18], [92, 12], [96, -34], [80, -34]]
    out = [(0, body), (0, [[-94, -34], [-84, -34]]), (0, [[-24, -34], [22, -34]]), (1, [[-78, 20], [-72, 50], [-28, 50], [-28, 20], [-78, 20]]), (1, [[-16, 20], [-16, 50], [30, 50], [42, 20], [-16, 20]]),
           (2, _arc(-54, -40, 26, 26, 0, 360, 9)), (2, _arc(52, -40, 26, 26, 0, 360, 9)), (0, [[-94, 38], [-100, 38], [-100, 0], [-94, 0]])]
    if k == 1:
        return _all(out, turn=14, scale=.9, dy=8) + [(1, [[-60, -86], [96, -86]])]
    if k == 2:
        return out + [(1, _arc(8, 34, 9, 10, 270, -90, 6)), (2, [[98, 0], [100, 14]])]
    return out + [(1, [[-98, -72], [-40, -72]]), (1, [[-10, -72], [98, -72]])]


def easy_tortoise(k: int = 0) -> list:
    """A tortoise, in no hurry: two steps."""
    d = (0, 8)[k % 2]
    shell = _arc(-10, -28, 68, 66, 0, 180, 9)
    out = [(0, shell + [shell[0]]), (1, [[-52, -28], [-34, 8], [-10, 38], [16, 8], [34, -28]]), (1, [[-34, 8], [16, 8]]),
           (0, [[58, -28], [70, -6], [78, 18], [98, 12], [96, -8], [80, -18], [70, -36]]), (1, [[84, 6], [89, 6]]), (0, [[-78, -30], [-96, -40]])]
    return out + [(0, [[x, -28], [x + dx, -66], [x + dx + 14, -66], [x + 20, -28]]) for x, dx in ((-62, -d), (24, d))]


def oil_drum_grill(k: int = 0) -> list:
    """Half an oil drum with a fire in it: 0 a steak on the bars, smoking, 1 the lid down, done."""
    out = [(0, [[-84, 0], [-84, -14], [-62, -48], [62, -48], [84, -14], [84, 0], [-84, 0]]), (0, [[-56, -48], [-70, -96]]), (0, [[56, -48], [70, -96]])]
    smoke = lambda x, h: (2, [[x, 38 + h], [x + 12, 52 + h], [x - 8, 68 + h], [x + 6, 90]])
    if k % 2 == 0:
        steak = [[-36, 8], [-44, 24], [-20, 36], [10, 30], [38, 34], [46, 16], [26, 6], [-36, 8]]
        return out + [(1, steak), (1, [[-18, 14], [-8, 28]]), (1, [[8, 12], [18, 27]]), smoke(-52, 0), smoke(0, 6), smoke(56, 0), (1, [[-40, -24], [-30, -10], [-20, -30], [-8, -12], [4, -30], [16, -10], [28, -30], [40, -20]])]
    lid = [[-84, 0], [-74, 34], [-46, 56], [46, 56], [74, 34], [84, 0]]
    return out + [(1, lid), (1, [[-18, 56], [-18, 66], [18, 66], [18, 56]]), (2, [[-30, 24], [-8, 6], [34, 42]])]


def coconut_cup(k: int = 0) -> list:
    """A coconut with a straw and a paper umbrella: 0 upright, 1 tipping."""
    cup = [(0, _arc(0, -28, 62, 62, 168, 372, 12)), (0, _arc(0, -15, 61, 14, 0, 360, 10)), (1, [[8, -14], [34, 58], [58, 66]]), (2, [[-16, -12], [-40, 52]]), (2, [[-82, 40], [-44, 78], [2, 60], [-82, 40]]),
           (1, _arc(-6, -46, 6, 6, 0, 360, 4)), (1, _arc(20, -46, 6, 6, 0, 360, 4))]
    return _all(cup, turn=-24, dx=6) + [(2, [[82, 14], [92, -8]]), (2, [[70, -6], [78, -28]])] if k % 2 else cup


def wave_rider(k: int = 0) -> list:
    """Somebody riding a wave: 0 dropping in, 1 under the lip."""
    curl = [[-98, -78], [-52, -70], [-10, -42], [14, 4], [22, 50], [54, 84], [90, 70], [92, 36], [68, 32], [62, 48]]
    x, y = ((-34, -22), (-14, 6))[k % 2]
    man = [(1, [[x - 34, y - 22], [x + 34, y + 10]]), (1, [[x - 12, y - 10], [x - 14, y + 12], [x + 2, y + 24], [x + 14, y + 2]]), (1, [[x + 2, y + 24], [x + 4, y + 50]]),
           (1, [[x - 26, y + 50], [x + 4, y + 44], [x + 32, y + 58]]), (1, _arc(x + 6, y + 62, 10, 11, 270, -90, 6))]
    return [(0, curl), (0, [[-98, -96], [98, -96]]), (2, [[40, -80], [58, -52], [50, 0]]), (2, [[72, -80], [84, -40], [76, 6]])] + man


def rooftop_sunset(k: int = 0) -> list:
    """The sun going down behind the chimneys: 0 clear of them, 1 half way, 2 a last slice."""
    k %= 3
    y = (44, 2, -28)[k]
    roof = [[-98, -92], [-98, -34], [-74, -14], [-74, 8], [-60, 8], [-60, -4], [-34, -34], [-2, -34], [-2, -10], [12, -10], [12, -34], [40, -34], [66, -8], [66, 12], [80, 12], [80, -20], [98, -36], [98, -92]]
    a = (0, 14, 42)[k]
    sun = _arc(4, y, 46, 46, -26 if k == 0 else a, 206 if k == 0 else 180 - a, 12)
    if k == 0:
        sun = _arc(4, y, 40, 40, 0, 360, 13)
    rays = [(2, [_polar(4, y, 58, d), _polar(4, y, 58 + (20, 34, 48)[k], d)]) for d in ((20, 160) if k == 0 else (30, 60, 90, 120, 150))]
    return [(0, roof), (1, sun)] + [(r, [[max(-98, min(98, px)), min(98, py)] for px, py in s]) for r, s in rays]


def touchdown_posts(k: int = 0) -> list:
    """Goalposts: 0 the ball on its way, 1 the ball between them, and the noise."""
    posts = [(0, [[-62, 92], [-62, 0], [62, 0], [62, 92]]), (0, [[0, 0], [0, -94]]), (0, [[-28, -94], [28, -94]])]
    x, y, t = ((-60, -58, 40), (0, 52, 40))[k % 2]
    ball = _all([(1, _arc(0, 0, 32, 18, 0, 360, 10)), (1, [[-14, 0], [14, 0]]), (1, [[-5, -5], [-5, 5]]), (1, [[5, -5], [5, 5]])], turn=t, dx=x, dy=y)
    return posts + ball + ([(2, [[s * 74, v], [s * 98, v + d]]) for s in (-1, 1) for v, d in ((78, 14), (50, 0), (22, -14))] if k % 2 else [(2, [[-92, -92], [-80, -80]]), (2, [[-74, -96], [-68, -86]])])


def vexed_face(k: int = 0) -> list:
    """Somebody vexed: 0 brows down, 1 steam coming out of the ears."""
    d = (0, 7)[k % 2]
    s = (1, .74)[k % 2]
    face = _all([(0, _arc(0, 0, 92, 92, 90, 450, 14)), (1, [[-58, 42 + d], [-14, 18 - d]]), (1, [[58, 42 + d], [14, 18 - d]]), (1, _arc(-34, 6, 7, 7, 0, 360, 4)), (1, _arc(34, 6, 7, 7, 0, 360, 4)),
                 (1, [[-38, -52], [-24, -36], [-8, -46], [8, -36], [24, -46], [38, -52]])], scale=s)
    return face + ([(2, [[sx * 74, 6], [sx * 84, 18], [sx * 80, 32], [sx * 96, 40], [sx * 92, 56]]) for sx in (-1, 1)] + [(2, [[-14, 78], [-20, 96]]), (2, [[14, 78], [20, 96]])] if k % 2 else [])


def jewelled_watch(k: int = 0) -> list:
    """A wristwatch: 0 plain, 1 stones all round it and a flash of light."""
    out = [(0, _arc(0, 0, 50, 50, 90, 450, 14)), (0, [[-28, 42], [-24, 98], [24, 98], [28, 42]]), (0, [[-28, -42], [-24, -98], [24, -98], [28, -42]]), (1, [[0, 30], [0, 0], [20, -12]])]
    if k % 2:
        out += [(1, [_polar(0, 0, 58, d), _polar(0, 0, 68, d)]) for d in range(-30, 211, 30) if d not in (90,)]
        out += [(2, [[74, 42], [79, 63], [100, 68], [79, 73], [74, 94], [69, 73], [48, 68], [69, 63], [74, 42]])]
    return out


def up_we_go(k: int = 0) -> list:
    """Up: three chevrons made of feathers; every step they are one higher."""
    out = []
    for i in range(3):
        y = -70 + 58 * i + (0, 20)[k % 2]
        out += [(i % 3, [[-70 + 10 * i, y - 26], [0, y + 24], [70 - 10 * i, y - 26], [0, y + 2], [-70 + 10 * i, y - 26]])]
    return out


def strung_guitar(k: int = 0) -> list:
    """An electric guitar: 0 leaning, 1 thrown back, the chord flying off it."""
    body = [[-20, 4], [-40, 24], [-62, 14], [-66, -10], [-82, -30], [-84, -66], [-54, -92], [-18, -86], [2, -58], [26, -50], [30, -26], [8, -16], [4, -4], [-20, 4]]
    neck = [[-16, -10], [58, 70], [54, 86], [74, 96], [88, 80], [70, 66], [-2, -14]]
    out = [(0, body), (1, neck), (1, _arc(-34, -40, 13, 13, 0, 360, 6)), (1, [[-58, -66], [-44, -54]])]
    return _all(out, turn=16, scale=.9) + [(2, [[a, b], [c, d], [e, f]]) for a, b, c, d, e, f in ((40, -40, 60, -34, 50, -20), (52, -62, 84, -52, 70, -30), (-92, 40, -70, 54, -88, 70))] if k % 2 else out


def stage_star(k: int = 0) -> list:
    """A star on a stage, two spotlights on it: 1 is bigger, and the lights have swapped sides."""
    r = (44, 54)[k % 2]
    star = [_polar(0, -4, r if i % 2 == 0 else r * .42, 90 + 36 * i) for i in range(11)]
    s = (1, -1)[k % 2]
    return [(1, star), (0, [[-98, -74], [98, -74]]), (0, [[-76, -92], [76, -92]]), (2, [[-90 * s, 98], [-56 * s, -74]]), (2, [[-90 * s, 98], [44 * s, -74]]), (2, [[90 * s, 98], [56 * s, -74]]), (2, [[90 * s, 98], [-44 * s, -74]])]


def bridged_tower(k: int = 0) -> list:
    """A tall block with its lift tower beside it and walkways across: 0 a few windows lit, 1 others, 2 a star over the roof."""
    k %= 3
    out = [(0, [[-20, -96], [-20, 72], [66, 72], [66, -96]]), (0, [[-62, -96], [-62, 88], [-40, 88], [-40, -96]]), (0, [[-96, -96], [96, -96]])]
    out += [(1, [[-40, y], [-20, y]]) for y in (54, 18, -18, -54)]
    lit = (((-8, 48), (28, 26), (4, -10), (40, -34), (10, -66)), ((22, 48), (-6, 20), (42, 2), (12, -36), (40, -70)), ((0, 40), (30, 40), (14, 4), (42, -30), (-2, -60)))[k]
    out += [(2, _box(x, y, x + 16, y + 12)) for x, y in lit]
    return out + ([(1, [_polar(24, 88, 11 if i % 2 == 0 else 4, 90 + 45 * i) for i in range(9)])] if k == 2 else [])


def blue_light(k: int = 0) -> list:
    """The light on the roof of a car, turning: the beam to one side, then to the other."""
    s = (1, -1)[k % 2]
    return [(0, [[-98, -64], [-76, -34], [76, -34], [98, -64]]), (0, _box(-44, -34, 44, -16)), (1, [[-34, -16], [-34, 26], [-20, 44], [20, 44], [34, 26], [34, -16]]), (1, _arc(0, 8, 12, 12, 0, 360, 6)),
            (2, [[34 * s, 20], [98 * s, 58]]), (2, [[34 * s, 8], [98 * s, 8]]), (2, [[34 * s, -4], [98 * s, -30]]), (2, [[-34 * s, 24], [-62 * s, 44]]), (2, [[8, 54], [14, 82]]), (2, [[-8, 54], [-14, 82]])]


def on_my_shoulders(k: int = 0) -> list:
    """One person carrying two on their shoulders; on the next step all of them have their arms up."""
    up = (0, 1)[k % 2]
    big = [(0, _arc(0, 2, 16, 18, 270, -90, 8)), (0, [[-46, -18], [46, -18]]), (0, [[0, -18], [0, -56], [-26, -96]]), (0, [[0, -56], [26, -96]]), (0, [[-46, -18], [-58, -52]]), (0, [[46, -18], [58, -52]])]
    for x in (-42, 42):
        big += [(1, [[x, -16], [x, 40]]), (1, _arc(x, 54, 11, 13, 270, -90, 7)), (1, [[x - 26, (20, 66)[up]], [x, 32], [x + 26, (20, 66)[up]]])]
    return big + ([(2, [[0, 70], [0, 96]]), (2, [[-14, 72], [-20, 94]]), (2, [[14, 72], [20, 94]])] if up else [])


def cold_coin(k: int = 0) -> list:
    """A coin with a snowflake struck in it: 0 one, 1 a pile of them."""
    flake = lambda x, y, r: [(1, [_polar(x, y, r, d), _polar(x, y, r, d + 180)]) for d in (90, 30, 150)]
    if k % 2 == 0:
        ticks = [(1, [_polar(0, 0, 34, d - 20), _polar(0, 0, 24, d), _polar(0, 0, 34, d + 20)]) for d in range(30, 390, 60)]
        return [(0, _arc(0, 0, 92, 92, 0, 360, 18)), (2, _arc(0, 0, 76, 76, 0, 360, 14))] + flake(0, 0, 52) + ticks
    out = [(0, _arc(0, 44, 46, 46, 0, 360, 12))] + flake(0, 44, 28)
    for i in range(4):
        x, y = (-4, 6, -6, 4)[i], -22 - 20 * i
        out += [(2 * (i % 2), [[x - 62, y], [x - 62, y - 14], [x + 62, y - 14], [x + 62, y], [x - 62, y]])]
    return out


def bridge_train(k: int = 0) -> list:
    """The railway bridge over the road: 0 nothing on it, 1 a train, 2 the train further on and its windows lit."""
    k %= 3
    out = [(0, [[-98, 8], [98, 8]]), (0, [[-98, -8], [98, -8]]), (0, [[-70, -8], [-70, -92]]), (0, [[70, -8], [70, -92]]), (0, _arc(0, -92, 60, 66, 180, 0, 9))]
    if k:
        d = (-24, 6)[k - 1]
        out += [(1, [[-70 + d, 14], [-70 + d, 54], [64 + d, 54], [78 + d, 34], [80 + d, 14], [-70 + d, 14]])] + [(2, _box(x + d, 28, x + d + 22, 44)) for x in (-58, -24, 10)]
        out += [(1, [[84 + d, 26], [min(100, 100 + d), 26]])] if k == 2 and d < 10 else []
    return out


def masked_dancer(k: int = 0) -> list:
    """Somebody dancing in feathers: 0 an arm up, 1 the other, 2 a jump."""
    k %= 3
    s, up = (1, -1, 1)[k], (0, 0, 16)[k]
    out = [(0, _arc(0, 40 + up, 12, 14, 270, -90, 7)), (0, [[0, 26 + up], [6 * s, 6 + up], [-4 * s, -18 + up], [12 * s, -34 + up], [-12 * s, -36 + up], [-4 * s, -18 + up]]),
           (0, [[36 * s, 54 + up], [30 * s, 26 + up], [0, 18 + up], [-32 * s, 6 + up], [-44 * s, 24 + up]])]
    out += [(0, [[10 * s, -36 + up], [24 * s, -62 + up], [14 * s, -96]]), (0, [[-10 * s, -36 + up], [-26 * s, -64 + up], [-30 * s, -96]])] if k < 2 else [(0, [[10, -20], [40, -36], [28, -70]]), (0, [[-10, -20], [-42, -40], [-60, -72]])]
    return _all(out + [_plume(*_polar(0, 44 + up, 15, d), d, 46 if k < 2 else 38, 9, 1 + i % 2) for i, d in enumerate((160, 125, 90, 55, 20))], scale=.93, dy=-3)


_NEW = {
    "feather_crown": (feather_crown, 3, {11: 110}, "a feathered headdress over a mask, more feathers every time", 4, {"party", "festive"}),
    "falling_feather": (falling_feather, 3, {11: 100}, "one feather, coming down, swinging from side to side", 1, {"calm"}),
    "carnival_mask": (carnival_mask, 3, {11: 110}, "a feathered mask: on, a tear under it, lifted off", 2, {"story", "festive"}),
    "three_masks": (three_masks, 2, {11: 120}, "three masks alike, then one that turns", 2, {"story", "festive"}),
    "terrace_street": (terrace_street, 3, {11: 80}, "three tall houses: asleep, lit, hung with bunting", 2, {"place", "calm"}),
    "street_shutter": (street_shutter, 3, {11: 90}, "a shop under its awning, and its shutter coming down", 2, {"place"}),
    "red_double_decker": (red_double_decker, 2, {11: 120}, "a double-decker at the stop, then pulling away", 3, {"travel", "place"}),
    "request_stop": (request_stop, 2, {11: 80}, "a bus stop, then somebody in feathers waiting at it", 1, {"travel", "place"}),
    "pan_and_mallets": (pan_and_mallets, 3, {11: 170}, "a steel pan: left, right, both", 4, {"music", "party"}),
    "carnival_whistle": (carnival_whistle, 2, {11: 170}, "a whistle on its cord, then blown", 3, {"music", "party"}),
    "stacked_system": (stacked_system, 3, {11: 170}, "a stack of speakers, throwing further every step", 4, {"music", "party"}),
    "leaping_mc": (leaping_mc, 2, {8: 160}, "somebody on the microphone, then off the ground", 5, {"music", "party"}),
    "mashed_deck": (mashed_deck, 3, {11: 170}, "a turntable: playing, the arm jumping, the record in two", 4, {"music"}),
    "crowned_mic": (crowned_mic, 3, {8: 165}, "a microphone, a crown on it, then rays", 4, {"music"}),
    "signal_mast": (signal_mast, 3, {11: 140}, "a radio mast on a roof, its signal spreading", 3, {"music", "place"}),
    "wheel_it_up": (wheel_it_up, 2, {6: 220}, "two arrows running backwards round a record", 4, {"music"}),
    "rising_bubbles": (rising_bubbles, 3, {11: 150}, "bubbles coming up, one bursting every step", 3, {"playful", "party"}),
    "street_jeep": (street_jeep, 3, {11: 170}, "a square four-by-four: cruising, rearing, parked", 3, {"travel"}),
    "easy_tortoise": (easy_tortoise, 2, {11: 90}, "a tortoise in no hurry", 2, {"animal", "playful"}),
    "oil_drum_grill": (oil_drum_grill, 2, {11: 150}, "a steak on an oil-drum grill, then the lid down", 2, {"food", "place"}),
    "coconut_cup": (coconut_cup, 2, {8: 160}, "a coconut with a straw, tipping", 2, {"food", "playful"}),
    "wave_rider": (wave_rider, 2, {11: 170}, "somebody on a surfboard, dropping in, then under the lip", 4, {"playful", "water"}),
    "rooftop_sunset": (rooftop_sunset, 3, {11: 100}, "the sun going down behind the chimneys", 2, {"calm", "place"}),
    "touchdown_posts": (touchdown_posts, 2, {8: 155}, "a ball on its way to the goalposts, then between them", 4, {"sport"}),
    "vexed_face": (vexed_face, 2, {11: 190}, "a cross face, then steam", 3, {"playful"}),
    "jewelled_watch": (jewelled_watch, 2, {8: 160}, "a wristwatch, then stones all round it", 3, {"time"}),
    "up_we_go": (up_we_go, 2, {11: 160}, "three chevrons climbing", 4, {"geometry"}),
    "strung_guitar": (strung_guitar, 2, {8: 160}, "an electric guitar, then thrown back", 5, {"music"}),
    "stage_star": (stage_star, 2, {11: 160}, "a star on a stage, the spotlights crossing", 4, {"music"}),
    "bridged_tower": (bridged_tower, 3, {8: 150}, "a tall block and its lift tower, windows going on and off", 2, {"place"}),
    "blue_light": (blue_light, 2, {11: 190}, "the light on a car roof, sweeping round", 4, {"travel"}),
    "on_my_shoulders": (on_my_shoulders, 2, {11: 150}, "one person carrying two, then all with their arms up", 3, {"story"}),
    "cold_coin": (cold_coin, 2, {8: 165}, "a coin with a snowflake struck in it, then a pile", 3, {"playful"}),
    "bridge_train": (bridge_train, 3, {11: 90}, "a railway bridge over a road, and the train on it", 2, {"travel", "place"}),
    "masked_dancer": (masked_dancer, 3, {8: 165}, "somebody dancing in feathers", 5, {"party", "festive"}),
}
MINE = {name: icons.Icon(draw, steps, move, note) for name, (draw, steps, move, note, _, _) in _NEW.items()}
icons.add(MINE, {name: (energy, tags) for name, (*_, energy, tags) in _NEW.items()})


# --- the song's grid ------------------------------------------------------------------------------------------------------------------

TITLE = "Ladbroke Grove"
ARTIST = "AJ Tracey"
AUDIO = "music/ladbroke-grove.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "ladbroke-grove-lyrics.txt"
DURATION = 190.537
BPM = 134.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0                                   # the first sample of the file is the first downbeat
G = m.Grid(BPM)

SECTIONS = [(-1, "before"), (0, "dawn: one feather"), (4, "the street sign"), (8, "hook 1: the mask"), (16, "chorus 1"), (24, "bubble 1"), (32, "hook 2: haze"),
            (40, "verse 1: the sun"), (48, "verse 1 again: hotter"), (56, "PEAK: chorus 2"), (64, "bubble 2"), (72, "hook 3: words, and the mask comes off"),
            (80, "verse 2: night"), (88, "verse 2 again: the float"), (96, "hook 4: everybody goes home"), (100, "credits")]
DROPS = (16, 40, 56, 80)                     # bars whose downbeat lands out of the dark
PEAK, PEAK_END = 56, 64                      # the only bars the rainbow is allowed in
HAZE = (32, 40)                              # light in the smoke and no pictures
LOUD = ((16, 32), (40, 72), (80, 96))
BLACKOUT = 1.00                              # seconds of dark before a drop (what a list needs after a blackout, and a tenth)
HAZE_DROPS = tuple(                           # one drop in three, by lot: these get a sweep of haze between the pictures
    n for n, r in zip(DROPS, (lambda rng: [rng.random() for _ in DROPS])(random.Random(TITLE))) if r < 1 / 3)
FEATHERS = {16: 5, 41: 7, 56: 9, 60: 11}     # how many feathers the big headdress has, by the bar it comes up in
BUILTINS = {(70, .3): "prog:animation_b:3", (92, 1.2): "prog:animation_a:2"}      # a dancer; a winged lion
OWN_WORDS = ("AJ TRACEY", "LADBROKE GROVE")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:6.2f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'before')}"


# --- the words: only ever from the owner's own page -----------------------------------------------------------------------------------

_HOOK = ((0, 0), (2, 0), (4, 0), (6, 0))                                                                    # bars after the hook's first, and the beat
_CHORUS = ((0, 0), (1, 0), (1, 3.9), (3, -.4), (3, 3.4), (4, 1), (5, 0), (5, 3.9), (7, -.4))
_BUBBLE = ((-1, 3.3), (0, 2), (0, 3.9), (2, 0), (2, 3.2), (3, 3), (4, 2), (4, 3.9), (6, 0), (6, 3.2))
_VERSE_1 = ((0, 2.2), (1, .9), (2, 1), (3, .5), (4, .5), (5, 1), (6, .5), (7, .4))
_VERSE_2 = ((0, 2.2), (1, .8), (2, .9), (3, .5), (4, 1.2), (5, .3), (6, .3), (7, .2))
SUNG = tuple((first + n, beat) for first, lines in (
    (0, tuple((n, 0) for n in range(8)) + ((7, 1.3),)), (8, _HOOK), (16, _CHORUS), (24, _BUBBLE), (32, _HOOK), (40, _VERSE_1), (48, _VERSE_1), (56, _CHORUS),
    (64, _BUBBLE), (72, _HOOK), (80, ((0, 1.5),) + _VERSE_2[1:]), (88, _VERSE_2), (96, _HOOK)) for n, beat in lines)          # where each line of the page starts

# The only words of the page that may be shown, by the bar and beat they land on: (line, first word, how many, digest).
VOCALS = {
    (16, 2.7): (14, -3, 2, "f310159c0f68"),
    (24, 0): (23, -1, 1, "df4ac4162573"),
    (43, 3): (40, -2, 2, "53a25cb61867"),
    (44, 3.4): (41, -1, 1, "5a66028a0b1d"),
    (64, 0): (62, -1, 1, "df4ac4162573"),
    (72, 2.9): (72, 0, 3, "d4f871bc3ea0"),
    (74, 1.6): (73, 0, 3, "2bf89c76e4f8"),
    (76, 1.6): (74, 0, 3, "23f06b205a44"),
    (80, 3): (76, -2, 2, "0b01e0defda9"),
    (89, 3.1): (85, -2, 2, "6ae6d249e60c"),
    (82, 3): (78, -2, 2, "e981a2b09ec6"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, dealt out in order. The page's own "Artist - Title" line is not one."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and f"- {TITLE.lower()}" in lines[0].lower():
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 2, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
            for i, ((n, beat), text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]
    return rows, [f"{len(lines)} lines on the page for {len(rows)} sung"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def phrase(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word or words for this bar and beat, if the page has the very ones expected there."""
    if at not in VOCALS:
        return None
    line, first, count, digest = VOCALS[at]
    words = re.findall(r"[a-z0-9']+", (rows[line - 1].text or "").lower())
    found = " ".join(words[first:][:count])
    return found if found and hashlib.sha256(found.encode()).hexdigest()[:12] == digest else None


# --- whole frames (not icons) ---------------------------------------------------------------------------------------------------------

SIX = icons.PALETTE
SUNNY = ("yellow", "white", "green")         # the street by day
PARADE = ("green", "yellow", "purple")       # the parade
BEHIND = ("purple", "white", "yellow")       # the hooks: what is behind the mask
HOT = ("red", "yellow", "white")
NIGHT = ("purple", "white", "cyan")


def street_sign(scheme: str = "white", plate: str = "green", budget: int = 144) -> list:
    """The title as the nameplate on the corner of the street."""
    top = m.lettering("LADBROKE", "Futural", scheme, 125, y=78, budget=budget - 62, width=272)
    low = m.lettering("GROVE", "Futural", scheme, 125, y=-92, budget=52, width=200)
    return top + low + icons.render([(0, _box(-106, -72, 106, 72))], (plate,), 300)


def headdress(count: int, colors: tuple = PARADE, each: bool = False, eyes: bool = True) -> list:
    """The headdress, as big as the wall."""
    return icons.render(_dress(count, eyes=eyes), colors, 330, each=each)


def feather_beams(count: int, colors: tuple = ("yellow", "green"), y: float = -300, spread: float = 150) -> list:
    """The headdress as nothing but light: `count` beams fanned up from one point."""
    out = []
    for i in range(count):
        a = math.radians(90 + spread / 2 - spread * i / max(1, count - 1) if count > 1 else 90)
        far = min(325 / max(.01, abs(math.cos(a))), (325 - y) / max(.01, math.sin(a)))
        out += m.segs([((0, y), (far * math.cos(a), y + far * math.sin(a)))], colors[i % len(colors)])
    return out


def lamp_cones(count: int, colors: tuple = ("yellow", "white")) -> list:
    """Street lamps in the smoke: `count` cones of light down from the top."""
    out = []
    for i in range(count):
        x = -325 + 650 * (i + .5) / count
        w = min(150, 300 / count)
        out += icons.render([(0, [[(x - w) / 3.25, -100], [x / 3.25, 100], [(x + w) / 3.25, -100]])], (colors[i % len(colors)],), 325)
    return out


def bunting(rows: int, colors: tuple = PARADE, k: int = 0) -> list:
    """Bunting strung over the road, row behind row."""
    out = []
    for r in range(rows):
        y, line, n = 84 - 62 * r, [], 6
        for i in range(n):
            x0, x1 = -98 + 196 * i / n, -98 + 196 * (i + 1) / n
            dip = lambda x: y - 22 * (1 - (x / 98) ** 2) * (1 if (r + k) % 2 else -.3)
            line += [[x0, dip(x0)], [(x0 + x1) / 2, dip((x0 + x1) / 2) - 36]]
        out.append((r % 3, line + [[98, y]]))
        out.append(((r + 1) % 3, [[-98, y], [0, y - 22 * (1 if (r + k) % 2 else -.3)], [98, y]]))
    return icons.render(out, colors, 325)


def shine(kind: str, colors: tuple = ("yellow", "green"), k: int = 0) -> list:
    """Beams cheap enough to go between two pictures: 8 to 20 points, and never the same shape twice in a row."""
    a, b = colors[0], colors[-1]
    if kind == "corner fans":
        return m.corner_fans(3, colors, bottom=k % 2 == 0)
    if kind == "wheel":
        return m.radial(12 + 4 * (k % 2), colors, 325, 0, 11 * k)
    if kind == "gates":
        return [p for i, (w, h) in enumerate(((325, 325), (215, 215), (105, 105))) for p in m.segs([((-w, -h), (-w, h)), ((w, -h), (w, h)), ((-w, h if (i + k) % 2 else -h), (w, h if (i + k) % 2 else -h))], colors[i % len(colors)])]
    if kind == "crossed posts":
        return m.posts((-325, -160, 160, 325), a) + m.segs([((-325, -325), (325, 325)), ((-325, 325), (325, -325))], b)
    if kind == "stairs":
        s = (1, -1)[k % 2]
        return icons.render([(0, [[s * (-98 + 28 * i + dx), -98 + 28 * i] for i in range(8) for dx in (0, 28) if -98 + 28 * i + dx <= 98]), (1, [[-98 * s, -40], [40 * s, 98]]), (1, [[-40 * s, -98], [98 * s, 40]])], (a, b), 325)
    if kind == "sunrise":
        return feather_beams(8, colors, -325, 170)
    raise KeyError(kind)


def in_six(points: list) -> list:
    """The same strokes, every one the next of the six colours; a long stroke changes on the way."""
    out, i = [], -1
    for j, (x, y, c, last) in enumerate(points):
        i += c == 0 or j % 7 == 6
        out.append([x, y, art.COLORS[SIX[i % 6]] if c else 0, last])
    return out


# --- the score --------------------------------------------------------------------------------------------------------------------------

def _no_pulse(move: dict) -> dict:
    return {i: v for i, v in move.items() if i != 5}


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        from .. import library                         # it registers the shared pictures, and wraps modules like this one: not at the top
        super().__init__(G, bar, BLACKOUT)
        self.library, self.rows, self.missed = library, rows, []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.85, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        if not text and any(a <= n < b for a, b in LOUD):     # the drums are up: everything that moves moves faster
            move = {i: min(235, v + (45 if i in (11, 12) else 32)) for i, v in move.items()}
            if set(move) <= {11, 12}:                        # a bend alone hardly shows from across a room: a turn on its feet does
                move |= {8: 212 if PEAK <= n < PEAK_END else 196}
        return self.picture(label, [(at, points)], _no_pulse(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int = 0, colors: tuple = SUNNY, size: float = 310, move: dict | None = None, note: str = "",
             least: float = 0.85, **how) -> show.Cue | None:
        info = icons.ICONS[name]
        return self.pic(n, beat, note or info.note, icons.icon(name, k, colors, size, **how), _no_pulse(move or info.motion) or {11: 120}, least=least, look=f"icon:{name}")

    def said(self, n: float, beat: float, name: str, k: int, colors: tuple, scheme: str, note: str, move: dict | None = None, size: float = 310) -> show.Cue | None:
        """A key phrase as it is sung, big, over a small picture where there is room for both; without the page, the picture alone, big."""
        words = phrase(self.rows, (n, beat))
        if not words:
            return self.icon(n, beat, name, k, colors, size, move, note)
        room = min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET)
        need = round(.82 * m.cost(words, "Futural"))
        small = icons.icon(name, k, colors, 125, y=205)
        if need + len(small) > room or " " in words and len(words) > 8:
            small = []
        lines = words.split(" ") if len(words) > 8 else [words]
        if len(lines) == 3:
            lines = [" ".join(lines[:2]), lines[2]] if len(lines[0]) + len(lines[1]) < 10 else [lines[0], " ".join(lines[1:])]
        spare = room - len(small)
        if len(lines) == 1:
            points = small + m.lettering(words, "Futural", scheme, 190 if small else 250, y=-95 if small else 0, budget=spare, width=305)
        else:
            points = m.stacked(lines, "Futural", scheme, spare, scale=1.15 if max(map(len, lines)) < 9 else .98)
        if len(points) < .75 * m.cost(words, "Futural"):
            self.missed.append(f"{where(bar(n, beat))} beat {beat}: words ({len(points)} points for them)")
        return self.pic(n, beat, note + (", over the words" if small else ": the words"), points, {11: 130, 12: 125}, text=words, look="words")

    def light(self, n: float, beat: float, label: str, points: list, move: dict, **tags) -> show.Cue | None:
        """Drawn light: beams, cones, sheets."""
        return self.pic(n, beat, f"light: {label}", points, move, look=f"light:{label}", **tags)

    def shine(self, n: float, beat: float, kind: str, a: str, b: str, k: int = 0, speed: int = 160) -> show.Cue | None:
        axis = {"corner fans": 7, "wheel": 6, "gates": 8, "crossed posts": 8, "stairs": 7, "sunrise": 8}[kind]
        return self.light(n, beat, f"{kind}, {a} and {b}", shine(kind, (a, b), k), {axis: speed + (40 if axis == 6 else 0), 11: 60})

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 0) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        ca, cb = self.library.program_colors((a, b))
        fn = m.PATTERNS[name]
        specs = fn(ca, k % 4) if name == "liquid" else fn(ca, cb, k % 4)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "strobe":
            specs = m.strobe(specs)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        last = self.last(bar(n, beat))
        steps = steps or (8 if last is None or show.is_program(last) or bar(n, beat) - last.at > 1.13 else 4)     # what the wire has time for
        note = f"beams in every colour: {name}" if wrap == "rainbow" else f"{a} and {b} beams: {name}"
        return self.specs(n, beat, note, specs[:steps], beats, look=f"beam:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at - 1e-6:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need:.2f} s, has {at - last.at:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def lib(self, n: float, beat: float, name: str, colors: tuple, move: dict | None = None, least: float = 0.85) -> show.Cue | None:
        """A drawn look from the shared library, thinned to the room there is."""
        step = self.library.get(name).steps(grid=G, beats=4, colors=colors)[0]
        kind, what = name.split(":")
        return self.pic(n, beat, f"{ {'logo': 'the A-Knot', 'geo': 'shape'}.get(kind, kind)}: {what.replace('_', ' ')}", step.points,
                        _no_pulse(move or step.motion or {}) or {8: 150}, look=name, least=least)

    def knot(self, n: float, beat: float, look: str, points: list, move: dict, least: float = 0.55) -> show.Cue | None:
        return self.pic(n, beat, f"the A-Knot: {look}", m.hard_fit(points, 150), move, look=f"logo:{look}", least=least)

    def builtin(self, n: int, beat: float, color: int, label: str, **channels) -> None:
        """One of the projector's own animations, in one colour, until the next cue."""
        name = BUILTINS[(n, beat)]
        _, group, picture = name.split(":")
        self.specs(n, beat, label, [], raw=[Scene(group, int(picture), 25.5, {"color": color, **channels})], look=name)

    def hit(self, n: int, steps: list, label: str, beats: float = 1) -> None:
        """The dark, then a bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, f"DROP: {label}", steps, beats, look="hit")


def _dawn(s: Score) -> None:
    """Bars 0-7: a voice cut up and looped. A feather comes down a step on every cut; it lands; the street is there, and its name."""
    s.dark(-0.9, "dark")
    for i, (n, beat) in enumerate(((0, 1.1), (1, 0), (1, 2.5))):
        s.icon(n, beat, "falling_feather", i, ("yellow", "white"), 250 + 30 * i, {11: (90, 130, 170)[i]}, note=f"one feather, coming down ({i + 1} of 3)", x=(0, 40, -30)[i], y=(110, 30, -70)[i])
    s.icon(2, 1.1, "terrace_street", 0, ("purple", "white", "yellow"), 320, {11: 70}, note="where it lands: three houses, asleep")
    s.icon(3, 0, "terrace_street", 1, ("purple", "white", "yellow"), 320, {11: 100}, note="the lights go on")
    s.pic(4, 0, "the title: the name on the corner of the street", street_sign(), {11: 70}, text="LADBROKE GROVE", look="title")
    s.icon(6, 0, "street_shutter", 0, ("yellow", "white", "green"), 310, {11: 100}, note="the awning is out: fruit")
    s.icon(6, 2.5, "pan_and_mallets", 0, ("yellow", "white", "green"), 310, {11: 150}, note="somebody tries out a pan")
    s.icon(7, 1.3, "carnival_whistle", 1, SUNNY, 300, {11: 130}, note="the drums stop, somebody speaks: a whistle")


def _hook_1(s: Score) -> None:
    """Bars 8-15: the bass, the shuffle, and somebody in a mask. The feathers behind it: none, then three."""
    s.specs(8, 0, "the bass comes in: two purple sheets", [m.spec(m.RAILS, color=m.VIOLET, vmove=190, zoom=160), m.spec(m.X, color=m.WHITE, rotate=170, zoom=160)], 2, look="hit 8")
    s.icon(8, 2.2, "carnival_mask", 0, BEHIND, 320, {8: 140}, note="hook, line 1: a mask, nobody behind it")
    s.icon(9, .1, "carnival_mask", 1, BEHIND, 320, {11: 110}, note="hook, line 1: a tear under it")
    s.beam(9, 2.5, "bloom", "purple", "white", 0, 2)
    s.icon(10, 1.1, "eyes", 1, ("white", "purple"), 320, {11: 150}, note="hook, line 2: eyes, looking")
    s.icon(10, 3.1, "feather_crown", 0, BEHIND, 325, {11: 120}, note="hook, line 2: what they see: three feathers")
    s.beam(11, 1.5, "weave", "purple", "yellow", 1, 2)
    s.icon(12, 1.1, "three_masks", 0, BEHIND, 320, {11: 120}, note="hook, line 3: three masks, all alike")
    s.icon(12, 3.5, "three_masks", 1, BEHIND, 320, {11: 150}, note="hook, line 3: one of them turns")
    s.beam(13, 2, "iris", "purple", "white", 1, 2)
    s.icon(14, 1.1, "carnival_mask", 0, BEHIND, 320, {11: 110}, note="hook, line 4: the mask again")
    s.icon(14, 2.8, "couple", 0, ("purple", "yellow"), 300, {8: 145}, note="hook, line 4: somebody to dance with")
    s.icon(15, .65, "carnival_whistle", 1, SUNNY, 300, {11: 190}, note="a whistle: here it comes")


def _chorus_1(s: Score) -> None:
    """Bars 16-23: the MC, the system, the deck. Yellow and green. Five feathers."""
    s.hit(16, [m.spec(m.STAR12, color=m.GOLD, rotate=235, zoom=210), m.spec(m.FAN5, color=m.GREEN, rotate=64, hmove=210), m.spec(m.STAR8, color=m.WHITE, rotate=140, zoom=215)], "the parade turns the corner: yellow, green, white", 1.5)
    s.said(16, 2.7, "leaping_mc", 0, SUNNY, "lime", "chorus, line 1: on the microphone")
    s.pic(17, 1.2, "his own name, as he says it", m.lettering("AJ TRACEY", "Futural", "gold", 190, budget=66, width=315), {11: 130, 12: 125}, text="AJ TRACEY", look="name")
    s.icon(17, 3.2, "leaping_mc", 1, ("yellow", "green", "white"), 320, {8: 158}, note="chorus, line 2: off the ground")
    s.icon(18, 1, "mashed_deck", 0, SUNNY, 315, {11: 150}, note="chorus, line 3: a deck")
    s.icon(18, 2.9, "mashed_deck", 2, ("green", "yellow", "white"), 315, {11: 185}, note="chorus, line 3: the record in two")
    s.icon(19, .8, "crowned_mic", 1, ("yellow", "white", "green"), 325, {8: 165}, note="chorus, line 4: a microphone with a crown on")
    s.beam(19, 3.2, "gate_rush", "yellow", "green", 0, 1.5)
    s.icon(20, 1.1, "wheel_it_up", 0, ("green", "white"), 310, {6: 215}, note="chorus, line 5: back to the top")
    s.pic(20, 3.2, "chorus, line 6: the headdress, five feathers", headdress(FEATHERS[16]), {11: 160}, look="headdress")
    s.beam(21, 1.6, "fan_scan", "green", "yellow", 1, 1.5)
    s.icon(21, 3.4, "signal_mast", 1, ("yellow", "white", "green"), 325, {11: 170}, note="chorus, line 7: a mast, sending")
    s.icon(22, 1.3, "signal_mast", 2, ("yellow", "white", "green"), 325, {11: 200}, note="chorus, line 7: further")
    s.lib(22, 2.7, "haze:searchlights", ("green", "white"), {8: 165})               # this drop gets its sweep in the smoke (HAZE_DROPS)
    s.icon(23, 1.1, "stacked_system", 2, ("green", "yellow", "white"), 325, {11: 200}, note="chorus, line 9: the boxes on the pavement, and what comes out of them")


def _bubble_1(s: Score) -> None:
    """Bars 24-31: the drums stop on the word, and come back under it. Bubbles, the pan, a square car, a tortoise."""
    s.said(24, 0, "rising_bubbles", 0, ("green", "white", "yellow"), "toxic", "the drums stop: bubbles")
    s.icon(24, 2.1, "pan_and_mallets", 0, SUNNY, 320, {11: 160}, note="bubble, line 2: a steel pan, the left hand")
    s.icon(25, .2, "pan_and_mallets", 1, SUNNY, 320, {11: 190}, note="bubble, line 2: the right")
    s.icon(25, 2.1, "street_jeep", 0, ("white", "green", "yellow"), 320, {11: 160}, note="bubble, line 3: a square car, cruising")
    s.shine(25, 3.5, "stairs", "green", "yellow")
    s.icon(26, 1.3, "easy_tortoise", 0, ("green", "yellow"), 315, {11: 90}, note="bubble, line 4: a tortoise")
    s.icon(26, 3, "easy_tortoise", 1, ("yellow", "green"), 315, {11: 110}, note="bubble, line 4: and its other two feet")
    s.icon(27, .8, "leaping_mc", 0, ("white", "yellow", "green"), 320, {8: 160}, note="bubble, line 5: the microphone")
    s.beam(27, 3.1, "star_chase", "green", "yellow", 0, 1.4)
    s.icon(28, 1.5, "rising_bubbles", 1, ("green", "yellow", "white"), 325, {11: 170}, note="bubble, line 6: more of them")
    s.icon(28, 3.5, "carnival_whistle", 1, SUNNY, 310, {11: 200}, note="bubble, line 7: the whistle")
    s.shine(29, .9, "wheel", "green", "white", 1)
    s.icon(29, 2.7, "street_jeep", 1, ("green", "white", "yellow"), 320, {11: 190}, note="bubble, line 8: up on two wheels")
    s.beam(30, 1, "tunnel", "green", "yellow", 0, 1.4)
    s.icon(30, 2.4, "bolt", 0, ("yellow", "white"), 310, {7: 160, 8: 215}, note="bubble, line 9: live")
    s.shine(31, 0, "gates", "yellow", "green")
    s.icon(31, 2, "crowned_mic", 2, SUNNY, 325, {8: 165}, note="bubble, line 10: the crowned microphone")


def _haze(s: Score) -> None:
    """Bars 32-39: the hook again, and not one picture: street lamps in the smoke. The headdress is a fan of beams: 3, 5, 7, 9; then it folds up."""
    s.light(32, 0, "one lamp in the smoke", lamp_cones(1, ("yellow",)), {8: 145})
    s.light(32, 2.2, "three beams, fanned like feathers", feather_beams(3, ("purple", "white"), spread=80), {8: 150})
    s.lib(33, .5, "haze:light_sheet_sweep", ("purple", "yellow"))
    s.lib(33, 2.9, "haze:three_planes", ("purple", "white"), {8: 165})
    s.light(34, .9, "two lamps", lamp_cones(2, ("yellow", "purple")), {8: 155})
    s.light(34, 3, "five beams", feather_beams(5, ("purple", "yellow"), spread=115), {8: 155})
    s.lib(35, 1, "haze:rolling_swell", ("purple", "white"), {11: 170, 8: 145})
    s.lib(35, 3, "haze:gateway", ("yellow", "purple"), {8: 160})
    s.light(36, .9, "seven beams", feather_beams(7, ("purple", "white")), {8: 160})
    s.lib(36, 3, "haze:laser_harp", ("yellow", "purple"), {11: 170, 8: 145})
    s.beam(37, 1.2, "liquid", "purple", "white", 1, 2)
    s.light(37, 2.9, "three lamps", lamp_cones(3, ("yellow", "white")), {8: 165})
    s.light(38, .9, "nine beams, open as far as they go", feather_beams(9, ("yellow", "purple")), {8: 160})
    s.lib(38, 3, "haze:searchlights", ("white", "purple"), {8: 165})
    s.light(39, .4, "folding: three", feather_beams(3, ("yellow", "white"), spread=60), {8: 160})


def _verse_1(s: Score) -> None:
    """Bars 40-47: midday. A picture on each line's own thing, where the voice leans: beats 2 and 3 1/2."""
    s.hit(40, [m.spec(m.SUN, "arcs", color=m.GOLD, rotate=220, zoom=205), m.spec(m.WEDGES, color=m.WHITE, rotate=235, zoom=200), m.spec(m.SUN, "arcs", color=m.GOLD, rotate=150, zoom=215)], "the sun, right overhead", 1.5)
    s.icon(40, 2.9, "rooftop_sunset", 0, ("green", "yellow", "white"), 325, {11: 120}, note="verse 1, line 1: the sun over the chimneys")
    s.light(41, .6, "seven beams of sun, fanned like feathers", feather_beams(FEATHERS[41], ("yellow", "white")), {8: 175})
    s.icon(41, 2.4, "oil_drum_grill", 0, ("white", "red", "yellow"), 315, {11: 150}, note="verse 1, line 2: something on the grill")
    s.icon(41, 3.9, "oil_drum_grill", 1, ("white", "red", "yellow"), 315, {11: 130}, note="verse 1, line 2: the lid goes down on it")
    s.icon(42, 1.9, "coconut_cup", 0, ("yellow", "white", "green"), 310, {8: 158}, note="verse 1, line 3: a coconut with a straw")
    s.icon(43, .2, "red_double_decker", 0, ("red", "white", "yellow"), 320, {11: 120}, note="verse 1, line 4: everybody off the bus")
    s.said(43, 3, "street_shutter", 2, ("yellow", "white", "green"), "champagne", "verse 1, line 4: a shutter, down", {11: 170})
    s.icon(44, 1, "wave_rider", 0, ("green", "white", "yellow"), 320, {11: 180}, note="verse 1, line 5: on a wave")
    s.said(44, 3.4, "rooftop_sunset", 1, ("purple", "yellow", "white"), "sunset", "verse 1, line 5: the sun, half gone")
    s.icon(45, 1.7, "masked_dancer", 0, PARADE, 320, {8: 162}, note="verse 1, line 6: somebody worth looking at")
    s.icon(45, 3.5, "touchdown_posts", 1, ("white", "yellow", "green"), 320, {8: 158}, note="verse 1, line 6: between the posts")
    s.shine(46, .95, "crossed posts", "red", "yellow")
    s.icon(46, 2.7, "vexed_face", 0, ("red", "yellow"), 300, {11: 200}, note="verse 1, line 7: a cross face")
    s.icon(47, .2, "up_we_go", 0, PARADE, 310, {8: 150, 11: 120}, note="verse 1, line 7: up")
    s.icon(47, 1.7, "up_we_go", 1, PARADE, 325, {8: 165, 11: 140}, note="verse 1, line 8: and up")
    s.icon(47, 3.6, "jewelled_watch", 1, ("yellow", "white", "white"), 320, {8: 160}, note="verse 1, line 8: a watch, stones all round it")


def _verse_1_again(s: Score) -> None:
    """Bars 48-55: the same eight lines, hotter, every picture a step on."""
    s.specs(48, 2, "the second time round: red and yellow", [m.spec(m.STAR12, color=m.RED, rotate=235, zoom=210), m.spec(m.WEDGES, color=m.GOLD, rotate=245, zoom=200)], 1, look="hit 48")
    s.icon(48, 3.7, "rooftop_sunset", 0, ("red", "yellow", "white"), 325, {11: 170}, note="again, line 1: the sun, lower and redder")
    s.shine(49, 1.1, "sunrise", "red", "yellow")
    s.icon(49, 3, "oil_drum_grill", 0, ("yellow", "white", "red"), 320, {11: 190}, note="again, line 2: the grill, going well")
    s.icon(50, .7, "oil_drum_grill", 1, ("yellow", "white", "red"), 320, {11: 170}, note="again, line 2: done")
    s.icon(50, 2.5, "coconut_cup", 1, ("yellow", "white", "red"), 310, {8: 165}, note="again, line 3: tipping")
    s.knot(51, .3, "in a ring", brand.knot("white", size=360, budget=40) + icons.render([(0, _arc(0, 0, 98, 98, 0, 360, 14))], ("yellow",), 320), {8: 165})
    s.icon(51, 2.2, "red_double_decker", 1, ("red", "white", "yellow"), 320, {11: 160}, note="again, line 4: the next bus")
    s.icon(51, 3.95, "street_shutter", 1, ("yellow", "white", "red"), 320, {11: 190}, note="again, line 4: another shutter on its way down")
    s.icon(52, 1.8, "wave_rider", 1, ("yellow", "white", "red"), 325, {11: 200}, note="again, line 5: under the lip")
    s.icon(52, 3.6, "rooftop_sunset", 2, ("red", "yellow", "white"), 325, {11: 170}, note="again, line 5: a last slice of it")
    s.icon(53, 1.7, "masked_dancer", 1, ("yellow", "red", "white"), 320, {8: 165}, note="again, line 6: the dancer, the other arm up")
    s.icon(53, 3.3, "touchdown_posts", 0, HOT, 320, {8: 162}, note="again, line 6: one more")
    s.shine(54, .7, "corner fans", "red", "white", 1)
    s.icon(54, 2.5, "vexed_face", 1, ("red", "yellow", "white"), 320, {11: 215}, note="again, line 7: steam")
    s.icon(55, .5, "jewelled_watch", 1, ("yellow", "white", "red"), 320, {8: 175}, note="again, line 8: the watch")


def _peak(s: Score) -> None:
    """Bars 56-63: the chorus again, and every colour at once, the only time. Nine feathers, then eleven."""
    s.hit(56, [m.spec(m.PETALS, "arcs", color=m.OWN, flow=230, rotate=240, zoom=210), m.spec(m.STAR12, color=m.OWN, flow=250, rotate=150, zoom=215)], "EVERY COLOUR", 1)
    s.pic(56, 2.9, "every colour: the headdress, nine feathers", headdress(FEATHERS[56], SIX, each=True), {11: 175}, look="headdress")
    s.pic(57, 1.4, "every colour: his name", m.lettering("AJ TRACEY", "Futural", "rainbow", 190, budget=66, width=315), {11: 130, 12: 125}, text="AJ TRACEY", look="name")
    s.beam(57, 3.7, "gate_rush", "white", "white", 0, 1.5, "rainbow")
    s.pic(58, 1.5, "every colour: the deck", in_six(icons.icon("mashed_deck", 1, ("white",), 325)), {11: 180}, look="icon:mashed_deck")
    s.beam(58, 3.8, "orbit", "white", "white", 0, 1.6, "rainbow")
    s.lib(59, 1.9, "logo:knot_rainbow", SIX, {8: 190})
    s.beam(60, .2, "scissor", "white", "white", 1, 1.6, "rainbow")
    s.pic(60, 3, "every colour: the headdress, eleven feathers, as big as it gets", headdress(FEATHERS[60], SIX, each=True, eyes=False), {11: 190}, look="headdress")
    s.light(61, .6, "every colour: the feathers turn to light", feather_beams(13, SIX, spread=170), {8: 185})
    s.beam(61, 2.9, "star_chase", "white", "white", 0, 1.5, "rainbow")
    s.pic(62, 1, "every colour: bunting over the whole road", in_six(bunting(3)), {11: 190}, look="bunting")
    s.pic(62, 3.2, "every colour: the dancer, in the air", in_six(icons.icon("masked_dancer", 2, ("white",), 330)), {8: 172}, look="icon:masked_dancer")
    s.pic(63, 1.4, "every colour: the pan, both hands", in_six(icons.icon("pan_and_mallets", 2, ("white",), 325)), {11: 200}, look="icon:pan_and_mallets")


def _bubble_2(s: Score) -> None:
    """Bars 64-71: cooler, green and purple. The bus stop, the train over the bridge, and the projector's own dancer."""
    s.said(64, 0, "rising_bubbles", 2, ("purple", "white", "green"), "violet", "the drums stop again: bubbles, purple")
    s.icon(64, 2.1, "carnival_whistle", 1, ("green", "white", "purple"), 310, {11: 190}, note="bubble 2, line 2: the whistle")
    s.icon(65, .1, "request_stop", 1, ("white", "green", "purple"), 320, {11: 110}, note="bubble 2, line 3: feathers, waiting for a bus")
    s.icon(65, 2, "street_jeep", 0, ("purple", "white", "green"), 320, {11: 170}, note="bubble 2, line 3: or a lift")
    s.shine(65, 3.5, "wheel", "purple", "green")
    s.icon(66, 1.3, "bridge_train", 1, ("green", "white", "purple"), 325, {11: 120}, note="bubble 2, line 4: a train over the bridge")
    s.icon(66, 3.2, "bridge_train", 2, ("green", "white", "purple"), 325, {11: 150}, note="bubble 2, line 4: no hurry")
    s.lib(67, 1.4, "logo:knot_diamond", ("purple", "green"), {8: 172})
    s.beam(67, 3.7, "weave", "green", "purple", 1, 1.4)
    s.icon(68, 1.9, "rising_bubbles", 0, ("purple", "green", "white"), 325, {11: 180}, note="bubble 2, line 6: bubbles")
    s.icon(68, 3.95, "pan_and_mallets", 2, ("purple", "white", "green"), 320, {11: 200}, note="bubble 2, line 7: the pan, both hands")
    s.icon(69, 2.1, "street_jeep", 1, ("green", "white", "purple"), 320, {11: 200}, note="bubble 2, line 8: two wheels again")
    s.builtin(70, .3, m.GREEN, "the projector's own dancer")


def _hook_3(s: Score) -> None:
    """Bars 72-79: the hook in words this time, the drums thin, and behind the words somebody takes a mask off."""
    s.light(72, 0, "a purple sheet", m.sheets((-200, 200), "purple"), {11: 120})
    s.said(72, 2.9, "carnival_mask", 0, BEHIND, "violet", "hook 3, line 1", {8: 140})
    s.icon(73, 1.5, "carnival_mask", 1, BEHIND, 320, {11: 120}, note="hook 3, line 1: the tear")
    s.said(74, 1.6, "eyes", 0, ("white", "purple"), "champagne", "hook 3, line 2", {11: 150})
    s.icon(74, 3.8, "feather_crown", 1, BEHIND, 325, {11: 120}, note="hook 3, line 2: five feathers")
    s.beam(75, 2.3, "bloom", "yellow", "purple", 1, 2)
    s.said(76, 1.6, "three_masks", 0, BEHIND, "dusk", "hook 3, line 3", {11: 130})
    s.icon(76, 3.9, "three_masks", 1, ("purple", "yellow", "white"), 320, {11: 150}, note="hook 3, line 3: one turns round")
    s.lib(77, 2.2, "logo:knot_halo", ("white", "purple"), {8: 150})
    s.icon(78, 1.1, "carnival_mask", 0, BEHIND, 320, {11: 100}, note="hook 3, line 4: the mask")
    s.icon(78, 3.4, "carnival_mask", 2, ("purple", "yellow", "white"), 325, {11: 90}, note="hook 3, line 4: off it comes, and a smile")


def _verse_2(s: Score) -> None:
    """Bars 80-87: after dark. Purple and white; the words that end the lines, big, and a picture between them."""
    s.hit(80, [m.spec(m.BLADES, color=m.VIOLET, rotate=235, zoom=205), m.spec(m.STAR8, color=m.WHITE, rotate=240, zoom=210), m.spec(m.SHARDS, color=m.VIOLET, rotate=150, zoom=215)], "night: purple and white", 1.4)
    s.said(80, 3, "strung_guitar", 0, NIGHT, "royal", "verse 2, line 1: a guitar", {8: 160})
    s.icon(81, 1.2, "strung_guitar", 1, NIGHT, 320, {8: 170}, note="verse 2, line 1: thrown back")
    s.icon(81, 3, "stage_star", 0, NIGHT, 320, note="verse 2, line 2: a star, two spotlights", move={11: 180})
    s.lib(82, .4, "haze:triangle_corridor", ("purple", "cyan"), {8: 180})             # and this one (HAZE_DROPS)
    s.said(82, 3, "bridged_tower", 0, NIGHT, "royal", "verse 2, line 3: the tower", {8: 150})
    s.icon(83, 1.2, "runner", 0, ("white", "purple"), 300, {11: 150, 8: 150}, note="verse 2, line 4: somebody running")
    s.icon(83, 3, "blue_light", 0, ("white", "purple", "blue"), 320, note="verse 2, line 4: a blue light going round", move={11: 200})
    s.icon(84, .9, "blue_light", 1, ("white", "purple", "blue"), 320, {11: 215}, note="verse 2, line 4: the other way")
    s.icon(84, 2.9, "coconut_cup", 1, ("purple", "white", "cyan"), 310, {8: 165}, note="verse 2, line 5: the coconut, tipping")
    s.icon(85, 1, "bridged_tower", 1, NIGHT, 325, {8: 155}, note="verse 2, line 6: the tower, other windows")
    s.icon(85, 3, "street_jeep", 2, ("white", "purple", "cyan"), 320, {11: 170}, note="verse 2, line 6: the square car, parked, somebody in it")
    s.beam(86, 1.3, "scissor", "purple", "white", 1, 1.5)
    s.icon(86, 3.1, "on_my_shoulders", 0, NIGHT, 320, {11: 140}, note="verse 2, line 7: two up on his shoulders")
    s.beam(87, 1.4, "iris", "cyan", "white", 0, 1.5)
    s.icon(87, 3.6, "cold_coin", 0, ("white", "cyan", "purple"), 310, {8: 165}, note="verse 2, line 8: a coin, ice cold")


def _verse_2_again(s: Score) -> None:
    """Bars 88-95: the same again; half way through a float goes by, a winged lion, the projector's own."""
    s.specs(88, 1.9, "purple and cyan, spinning", [m.spec(m.BLADES, color=m.VIOLET, rotate=245, zoom=205), m.spec(m.STAR12, color=m.CYAN, rotate=235, zoom=210)], 1, look="hit 88")
    s.icon(88, 3.6, "strung_guitar", 1, ("cyan", "white", "purple"), 325, {8: 172}, note="again, line 1: the guitar")
    s.said(89, 3.1, "stage_star", 1, ("cyan", "blue", "purple"), "ice", "again, line 2: the star, bigger", {11: 200})
    s.icon(90, 1.3, "terrace_street", 2, ("purple", "white", "yellow"), 325, {11: 130}, note="again, line 3: the street, bunting up")
    s.icon(90, 3.2, "bridged_tower", 2, ("purple", "white", "cyan"), 325, {8: 160}, note="again, line 3: a star over the tower")
    s.icon(91, .8, "runner", 1, ("white", "cyan"), 300, {11: 160, 8: 155}, note="again, line 4: running")
    s.icon(91, 2.7, "blue_light", 0, ("white", "purple", "blue"), 325, {11: 190}, note="again, line 4: the light goes round")
    s.builtin(92, 1.2, m.VIOLET, "a float goes by: the projector's own winged lion")
    s.beam(94, 1.3, "curtain", "purple", "cyan", 1, 1.6)
    s.icon(94, 3.75, "on_my_shoulders", 1, ("purple", "yellow", "white"), 325, {11: 170}, note="again, line 7: everybody's arms up")
    s.beam(95, 2.1, "gate_rush", "cyan", "purple", 1, 1.6)
    s.icon(95, 3.95, "cold_coin", 1, ("white", "cyan", "purple"), 315, {8: 165}, note="again, line 8: a pile of them")


def _home(s: Score) -> None:
    """Bars 96-103: the hook a last time; the bass has gone, and at bar 100 the drums. The feathers come off the headdress: seven, five, three, one."""
    s.icon(96, 2.3, "feather_crown", 2, BEHIND, 325, {11: 110}, note="hook 4, line 1: seven feathers")
    s.icon(97, .5, "feather_crown", 1, BEHIND, 325, {11: 110}, note="hook 4, line 1: five")
    s.icon(97, 2.6, "couple", 1, ("yellow", "purple"), 310, {8: 150}, note="hook 4, line 1: the two of them, dancing home")
    s.icon(98, 1.1, "feather_crown", 0, BEHIND, 325, {11: 110}, note="hook 4, line 2: three")
    s.icon(98, 3.2, "red_double_decker", 1, ("red", "white", "yellow"), 320, {11: 120}, note="hook 4, line 2: the last bus")
    s.lib(99, 1.4, "logo:knot_hexagon", ("white", "purple"), {8: 150})
    s.pic(100, 0, "credit: AJ TRACEY, under the bunting", m.lettering("AJ TRACEY", "Futural", "gold", 190, y=-60, budget=92, width=315) + icons.render(
        [(0, [[-98, 70], [-78, 58], [-64, 74], [-40, 52], [-22, 66], [0, 48], [22, 66], [40, 52], [64, 74], [78, 58], [98, 70]])], ("purple",), 325), {11: 80}, text="AJ TRACEY", look="credit")
    s.pic(101, 3.4, "the title: the name on the corner, lit", street_sign("champagne", "purple"), {11: 70}, text="LADBROKE GROVE", look="title")
    s.icon(103, 1.7, "falling_feather", 2, ("yellow", "white"), 280, {11: 110}, note="one feather, on the ground")
    s.dark(bar(104, .6), "end")


SCORE = (_dawn, _hook_1, _chorus_1, _bubble_1, _haze, _verse_1, _verse_1_again, _peak, _bubble_2, _hook_3, _verse_2, _verse_2_again, _home)


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--slots" in sys.argv:
        print(slot_report())
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
