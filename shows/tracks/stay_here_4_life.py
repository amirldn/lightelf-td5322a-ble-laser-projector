"""STAY HERE 4 LIFE (feat. Brent Faiyaz), A$AP Rocky: one room, one window, one night.

THE GRID (measured in the owner's own file, 346.09 s; the row says 346.093)
  Three clocks. 1) 75.0 BPM from bar 0 = 0.036 s (bar = 3.2 s), bars 0-73. The onset envelope repeats at 1.600, 3.200 and 6.400 s; the
  phase of the eighths and sixteenths stays inside 0.03-0.05 s from 6 s to 234 s (no drift); the clap folds onto beats 2 and 4, the
  kick onto beats 1, 2.5, 4 and 4.5. tools.beatgrid agrees on 75.000 (its "first beat" is half a beat off, on the kick's push).
  2) A real beat switch at 237.345 s: 115.28 BPM (bar = 2.0819 s), steady eighth hats, the clap on beat 3, the sub 4 dB louder than anywhere
  before. Written as bars 100, 101... Its sixteen bars come round again at bar 116 (270.655 s) and it fades from about bar 121.
  3) 301.4 s to the end: no grid. Held chords, a voice speaking. Written in seconds; the chords were found by ear-band onsets:
  301.4, 304.5, 307.55, 310.4, 316.1, 320.4, 324.1, 329.0, 332.4, 338.1, 342.14.
  Voice: the onsets were measured in the voice band; a web .lrc was only a guide (it runs about 0.1 s early all the way through).
  The hook's lines come back exactly 28 bars apart. A word's place inside a line is an estimate, good to a quarter or half beat.

THE STORYBOARD
  One window, never the same twice, and one rule of colour: INDOORS IS WARM (yellow, red, white: the lamp), OUTDOORS IS BLUE
  (blue, cyan: the blue hour). At the very end the light outside turns the colour of the lamp.
  Two things grow. THE BLIND: a slit, then slats tilting open, then light through them, more shafts each time the refrain is back (4, 8, 10, 12),
  all six colours at the peak. THE CLOCK of the refrain, nine times, and never one that could tell you the time: its marks fall off, then its
  hands, there is a moon in it, it is a round window, it is nothing but rings of light, it is the A-Knot...
  bars   0-4   a looped voice over a pad: a strip of light; a slat more on every repeat
  bars   5-11  hook 1, no drums: the blind goes up, a moon; one person at the window, then two
  bar  12      DROP: the sub and the drums. Refrain, clocks 1-4: a face, then a watch, then a clock being paid or run backwards
  bar  20      DROP: verse 1, a picture on the line's own thing, two or three a bar, beams between them
  bar  34      hook 2, the drums thin out: HAZE, eight bars with no picture in them: only light through the blind; clock 5 is rings of light
  bar  40      DROP, still only light
  bar  44      DROP: verse 2, colder: ice first, then the hearts and the house
  bar  52      bridge: the year goes by (built-in calendar), a second window lit across the street, two hands (built-in sparkle trail)
  bar  60      hook 3: rain on the glass, the two of them behind it
  bar  68      DROP: refrain, clocks 7-9, the last of them only a moon; bar 73 the beat stops and the blind comes down
  bar 100      DROP: the second beat. Snow, blue and white, everything twice as fast
  bar 116      DROP and PEAK: the glass is a prism; the only rainbow. To bar 122
  bar 122      the beat fades: the two names, two bars and more each; dark in the silence from 298 s
  301.4 s      somebody talking over held chords: a picture to a chord; the title; dawn through the blind; dark

Lyrics: read at run time from the owner's own page if it is there (LYRICS_FILE); without it only the handful of words under pictures go.
"""
from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

_arc, _all = icons.arc, icons.arrange


# --- the room and what is outside it (strokes in a box of -100..100, y up). Roles: 0 the window or the thing, 1 what is lit, 2 the sky ------

PANE = (72, 98)                              # half the window's width and height, in the box


def _sash(w: float = PANE[0], h: float = PANE[1], bars: bool = True) -> list:
    """The window: a frame, and the cross that makes four panes of it."""
    frame = [(0, [[-w, -h], [-w, h], [w, h], [w, -h], [-w, -h]])]
    return frame + ([(0, [[0, -h], [0, h]]), (0, [[-w, 0], [w, 0]])] if bars else [])


def _slats(count: int, top: float, bottom: float, w: float = PANE[0], role: int = 1, tilt: float = 0) -> list:
    """The blind: level slats from `top` down to `bottom`."""
    return [(role, [[-w, y + tilt], [w, y - tilt]]) for y in (top + (bottom - top) * i / max(1, count - 1) for i in range(count))]


def _crescent(x: float, y: float, r: float, role: int = 2) -> list:
    outer, inner = _arc(x, y, r, r, 60, 300, 8), _arc(x + r * .42, y, r * .72, r * .8, 292, 68, 6)
    return [(role, outer + inner + outer[:1])]


def _plus(x: float, y: float, r: float, role: int = 2) -> list:
    return [(role, [[x - r, y], [x + r, y]]), (role, [[x, y - r], [x, y + r]])]


def _head(x: float, y: float, r: float = 15, role: int = 1, lean: float = 0) -> list:
    """Somebody seen from behind, from the shoulders up, standing at the sill."""
    return [(role, _arc(x + lean, y, r, r * 1.2, 270, -90, 7)),
            (role, [[x - 2 * r, -PANE[1]], [x - 1.8 * r, y - 2.4 * r], [x - .5 * r + lean * .5, y - 1.7 * r], [x + .5 * r + lean * .5, y - 1.7 * r],
                    [x + 1.8 * r, y - 2.4 * r], [x + 2 * r, -PANE[1]]])]


def night_window(k: int = 0) -> list:
    """The window, all night long: 0 the blind down, 1 half way up and a moon, 2 the moon and stars, 3 one person looking out,
    4 two, 5 their heads together, 6 rain, 7 snow, 8 the sun coming up."""
    k %= 9
    if k == 0:
        return _sash(bars=False) + _slats(9, 80, -80)
    if k == 1:
        return _sash() + _slats(5, 88, 30) + _crescent(-30, -46, 24)
    if k == 2:
        return _sash() + _crescent(-30, 44, 30) + _plus(38, 62, 9) + _plus(24, -30, 7) + _plus(-42, -52, 8)
    if k == 3:
        return _sash(bars=False) + _crescent(-34, 54, 24) + _head(24, -26)
    if k == 4:
        return _sash(bars=False) + _crescent(0, 58, 22) + _head(-36, -26) + _head(36, -20)
    if k == 5:
        return _sash(bars=False) + _crescent(0, 58, 24) + _head(-24, -24, lean=10) + _head(24, -20, lean=-10)
    if k == 6:
        drops = ((-54, 74), (-28, 44), (-58, 8), (-20, -26), (-48, -62), (20, 70), (50, 38), (26, 2), (56, -34), (30, -68))
        return _sash() + [(2, [[x + 5, y + 14], [x - 5, y - 14]]) for x, y in drops]
    if k == 7:
        flakes = ((-46, 66), (-22, 22), (-52, -26), (-24, -66), (28, 76), (50, 30), (22, -20), (48, -58))
        return _sash() + [p for i, (x, y) in enumerate(flakes) for p in _plus(x, y, (10, 7)[i % 2])]
    rays = [(1, [[34 * math.cos(math.radians(a)), -96 + 34 * math.sin(math.radians(a))], [r * math.cos(math.radians(a)), -96 + r * math.sin(math.radians(a))]])
            for a, r in ((20, 70), (55, 100), (90, 150), (125, 100), (160, 70))]
    return _sash(bars=False) + [(1, _arc(0, -97, 26, 26, 0, 180, 7))] + rays


def table_lamp(k: int = 0) -> list:
    """The lamp in the room: 0 off, 1 on, its light falling both ways."""
    shade = [[-34, 72], [34, 72], [58, 10], [-58, 10], [-34, 72]]
    out = [(0, shade), (0, [[0, 10], [0, -30], [-20, -58], [0, -86], [20, -58], [0, -30]]), (0, [[-34, -92], [34, -92]])]
    return out + ([(1, [[x, y], [x * 1.45, y - 58]]) for x, y in ((-66, -4), (-32, -4), (32, -4), (66, -4))] + [(1, [[-14, 80], [-24, 100]]), (1, [[14, 80], [24, 100]])]
                  if k % 2 else [])


def blown_curtain(k: int = 0) -> list:
    """The window open and the curtain blowing into the room; on the next step it is thrown further."""
    d = (0, 26)[k % 2]
    cloth = [[-60, 96], [-30, 60], [-2 + d, 40], [30 + d, 52], [62 + d, 30], [94, 6 + d], [70 + d * .4, -14], [34, -4], [6, -34], [-28, -26], [-60, -70]]
    return [(0, [[-60, 98], [-60, -98]]), (0, [[-60, 98], [40, 98]]), (0, [[-96, -98], [-60, -98]]), (1, cloth),
            (1, [[-60, 40], [-24, 14], [12 + d, 6], [44 + d, 16]])] + [(2, [[-98, y], [-70, y + 6]]) for y in (60, 10, -40)]


def blank_clock(k: int = 0) -> list:
    """A clock that has given up telling the time: 0 its marks have dropped off, 1 its hands have, 2 there is a moon in it instead,
    3 it has turned into a round window."""
    k %= 4
    ring = [(0, _arc(0, 18, 76, 76, 90, 450, 16))]
    if k == 0:
        return ring + [(1, [[x, y], [x + dx, y + dy]]) for x, y, dx, dy in ((-60, -74, 14, 4), (-28, -86, 5, 14), (4, -78, 14, -6), (34, -88, 3, 14), (62, -72, -10, 10))]
    if k == 1:
        return ring + [(1, _arc(0, 18, 5, 5, 0, 360, 4)), (1, [[-56, -84], [8, -72]]), (1, [[20, -88], [56, -76]])]
    if k == 2:
        return ring + [(0, _arc(0, 18, 64, 64, 90, 450, 12))] + _crescent(-4, 18, 38, 1)
    return ring + [(1, [[0, -58], [0, 94]]), (1, [[-76, 18], [76, 18]]), (0, [[-92, -78], [92, -78]])]


def blank_watch(k: int = 0) -> list:
    """A wristwatch with nothing on its face: 0 as it is, 1 the strap undone, 2 a pocket watch on its chain."""
    k %= 3
    if k == 2:
        chain = [[8, 40], [26, 62], [14, 78], [40, 92], [66, 80], [92, 96]]
        return [(0, _arc(-4, -24, 58, 58, 90, 450, 14)), (1, _arc(-4, -24, 46, 46, 90, 450, 10)), (0, _arc(-2, 42, 8, 8, 0, 360, 5)), (1, chain)]
    d = (0, 14)[k]
    top, low = [[-24, 38], [-20 - d, 96], [20 - d, 96], [24, 38]], [[-24, -38], [-20 + d, -96], [20 + d, -96], [24, -38]]
    return [(0, _arc(0, 0, 45, 45, 90, 450, 12)), (0, top), (0, low), (0, [[45, 0], [56, 0]])] + ([(1, _arc(0, 0, 33, 33, 90, 450, 8))] if k == 0 else
                                                                                                 [(1, [[-16, 0], [16, 0]])])


def paid_clock(k: int = 0) -> list:
    """Paying for more time: 0 a coin at the slot in the clock, 1 the coin half way in, 2 a price tag on it."""
    k %= 3
    clock = [(0, _arc(0, -20, 68, 68, 90, 450, 14))]
    if k == 2:
        return clock + [(1, [[48, 28], [66, 52]]), (1, [[66, 52], [58, 84], [84, 98], [100, 66], [66, 52]]), (0, [[0, -20], [0, 18]]), (0, [[0, -20], [26, -20]])]
    y = (78, 46)[k]
    coin = _arc(0, y, 21, 21, 90, 450, 8) if k == 0 else _arc(0, y, 21, 21, -10, 190, 6)
    return clock + [(0, [[-26, 43], [26, 43]]), (1, coin), (1, [[0, y - 9 + 9 * k], [0, y + 10]]), (0, [[0, -20], [0, 14]]), (0, [[0, -20], [-24, -32]])]


def wound_back(k: int = 0) -> list:
    """Time going the other way: an arrow run anticlockwise round a pair of hands; every step it has gone further."""
    a = (200, 260, 320)[k % 3]
    end = math.radians(70 + a)
    tip = [82 * math.cos(end), 82 * math.sin(end)]
    barb = lambda turn: [tip[0] - 34 * math.cos(end + math.pi / 2 + turn), tip[1] - 34 * math.sin(end + math.pi / 2 + turn)]
    hand = math.radians(90 + a / 2)
    return [(0, _arc(0, 0, 82, 82, 70, 70 + a, 12)), (0, [barb(.6), tip, barb(-.6)]), (1, [[0, 46], [0, 0], [30 * math.cos(hand), 30 * math.sin(hand)]])]


def tinted_glass(k: int = 0) -> list:
    """A car door: 0 two eyes over the glass as it goes up, 1 the glass right up, nothing to see."""
    door = [(0, [[-96, -88], [-96, 6], [-44, 82], [70, 82], [92, 6], [92, -88]]), (0, [[-96, 6], [92, 6]]), (0, [[44, -24], [74, -24]])]
    if k % 2:
        return door + [(1, [[x, 6 + 3], [x + 40, 80]]) for x in (-72, -46, -20, 6, 32)]
    eyes = [(1, [[x - 14, 56], [x, 64], [x + 14, 56], [x, 49], [x - 14, 56]]) for x in (-14, 28)]
    return door + [(1, [[-70, 38], [82, 38]])] + eyes


def turned_up(k: int = 0) -> list:
    """A dial turned as far as it goes: 0 on its way, 1 there."""
    a = math.radians((115, -40)[k % 2])
    marks = [(1, [[78 * math.cos(math.radians(d)), 78 * math.sin(math.radians(d))], [r * math.cos(math.radians(d)), r * math.sin(math.radians(d))]])
             for d, r in ((220, 92), (185, 92), (150, 92), (115, 92), (80, 92), (45, 92), (10, 92), (-40, (92, 118)[k % 2]))]
    return [(0, _arc(0, 0, 56, 56, 90, 450, 14)), (0, [[14 * math.cos(a), 14 * math.sin(a)], [52 * math.cos(a), 52 * math.sin(a)]])] + marks


def thrown_towel(k: int = 0) -> list:
    """A towel in the air: 0 leaving, 1 opening out."""
    if k % 2 == 0:
        return [(0, [[-88, -20], [-40, 10], [0, -8], [44, 24], [84, 12], [70, 58], [34, 66], [-8, 36], [-46, 54], [-94, 24], [-88, -20]]),
                (1, [[-62, -4], [-68, 42]]), (1, [[58, 20], [48, 64]])]
    return [(0, [[-70, 84], [-24, 70], [22, 88], [66, 72], [84, -30], [58, -78], [10, -58], [-36, -80], [-86, -56], [-70, 84]]),
            (1, [[-76, 46], [-28, 32], [20, 50], [72, 34]]), (1, [[-84, -24], [-36, -44], [12, -22], [78, -40]])]


def puzzle_cube(k: int = 0) -> list:
    """A puzzle cube: every step the top layer is turned a bit further."""
    turn = math.radians((0, 28, 58)[k % 3])

    def at(x: float, y: float, z: float, spin: float) -> list:
        a = math.radians(-45) + spin
        px, py = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        return [px * .77, z + py * .4]

    def layer(low: float, high: float, spin: float, cuts: tuple) -> list:
        corners = [at(x, y, 0, spin) for x, y in ((-80, -80), (80, -80), (80, 80), (-80, 80))]
        i = min(range(4), key=lambda j: corners[j][1])                      # the corner nearest us, and the two beside it
        near = [corners[i - 1], corners[i], corners[(i + 1) % 4]]
        edge = lambda z: (0, [[x, y + z] for x, y in near])
        out = [edge(low), edge(high)] + [(1, [[x, y + z] for x, y in near]) for z in cuts]
        out += [(0, [[x, y + low], [x, y + high]]) for x, y in near]
        for a, b in ((0, 1), (1, 2)):
            for f in (1 / 3, 2 / 3):
                x, y = near[a][0] + (near[b][0] - near[a][0]) * f, near[a][1] + (near[b][1] - near[a][1]) * f
                out.append((1, [[x, y + low], [x, y + high]]))
        far = corners[(i + 2) % 4]
        return out + ([(0, [[near[2][0], near[2][1] + high], [far[0], far[1] + high], [near[0][0], near[0][1] + high]])] if high > 40 else [])
    return layer(-54, 12, 0, (-21,)) + layer(16, 48, turn, ())


def soft_pillow(k: int = 0) -> list:
    """A pillow: 0 plump, 1 with the dent of a head."""
    dip = (52, 14)[k % 2]
    return [(0, [[-92, 50], [-60, 42], [0, dip], [60, 42], [92, 50], [82, 0], [92, -50], [40, -42], [-40, -42], [-92, -50], [-82, 0], [-92, 50]]),
            (1, [[-70, 26], [-48, 12]]), (1, [[70, 26], [48, 12]]), (1, [[-70, -26], [-48, -14]]), (1, [[70, -26], [48, -14]])]


def facing_windows(k: int = 0) -> list:
    """Two windows across a street, somebody in each: 0 only one is lit, 1 both are, 2 they have seen each other."""
    k %= 3
    out = []
    for side in ((-1,) if k == 0 else (-1, 1)):
        x = 62 * side
        out += [(0, [[x - 34, -30], [x - 34, 62], [x + 34, 62], [x + 34, -30], [x - 34, -30]]), (1, _arc(x, 18, 12, 15, 270, -90, 7)),
                (1, [[x - 22, -30], [x - 14, -12], [x + 14, -12], [x + 22, -30]])]
    out += [(2, [[-98, -84], [-18, -84]]), (2, [[18, -84], [98, -84]])]
    if k == 0:
        out += [(2, [[28, -30], [28, 62], [96, 62], [96, -30], [28, -30]])]
    if k == 2:
        out += [(1, [[x, 26], [x + 8, 26]]) for x in (-22, -4, 14)]
    return out


def snow_globe(k: int = 0) -> list:
    """A snow globe with a house in it; every step it has been shaken again."""
    flakes = (((-46, 40), (-14, 62), (30, 54), (52, 18)), ((-54, 14), (-28, 50), (14, 70), (46, 40)), ((-38, 58), (2, 48), (40, 62), (-56, 28)))[k % 3]
    return ([(0, _arc(0, 14, 80, 80, -52, 232, 16)), (0, [[-52, -50], [52, -50], [66, -92], [-66, -92], [-52, -50]]),
             (1, [[-28, -48], [-28, -10], [-38, -10], [0, 26], [38, -10], [28, -10], [28, -48]]), (1, [[-7, -48], [-7, -26], [7, -26], [7, -48]])]
            + [p for x, y in flakes for p in _plus(x, y, 7, 1)])


def downhill_skier(k: int = 0) -> list:
    """Somebody skiing: 0 tucked in, 1 up and turning, the snow flying."""
    if k % 2 == 0:
        return [(1, [[-98, -28], [98, -84]]), (0, [[-62, -30], [52, -62], [70, -60]]), (0, _arc(32, 40, 14, 14, 90, 450, 7)),
                (0, [[-6, -46], [22, -20], [-28, -4], [20, 24]]), (0, [[14, 18], [40, -8], [-66, 14]])] + [(1, [[x, y], [x - 20, y + 10]]) for x, y in ((-70, -18), (-78, 4), (-62, 40))]
    return [(1, [[-98, -40], [98, -92]]), (0, [[-46, -40], [60, -80], [78, -76]]), (0, _arc(-4, 74, 14, 14, 90, 450, 7)),
            (0, [[12, -62], [30, -30], [-2, 0], [-4, 52]]), (0, [[44, 48], [-4, 40], [-52, 60]]), (0, [[44, 48], [66, -40]]),
            (0, [[-52, 60], [-60, -26]])] + [(1, [[x, y], [x - 16, y + 24]]) for x, y in ((-50, -26), (-68, -30), (-84, -34))]


def ski_goggles(k: int = 0) -> list:
    """Ski goggles: 0 a mountain in the glass, 1 the sun over it."""
    glass = [[-82, 34], [82, 34], [90, 4], [74, -40], [28, -44], [0, -20], [-28, -44], [-74, -40], [-90, 4], [-82, 34]]
    out = [(0, glass), (0, [[-88, 18], [-100, 22]]), (0, [[88, 18], [100, 22]]), (1, [[-66, -22], [-40, 16], [-26, -2], [-8, 22], [18, -8]])]
    return out + ([(1, _arc(48, 8, 10, 10, 90, 450, 6))] if k % 2 else [(1, [[38, 22], [60, -14]])])


def fold_wallet(k: int = 0) -> list:
    """A wallet: 0 shut, a note showing, 1 open and full."""
    if k % 2 == 0:
        return [(0, [[-82, 38], [82, 38], [82, -58], [-82, -58], [-82, 38]]), (0, [[82, 8], [40, 8], [40, -28], [82, -28]]), (1, _arc(56, -10, 5, 5, 0, 360, 5)),
                (1, [[-66, 38], [-60, 66], [54, 66], [60, 38]])]
    return [(0, [[-98, 10], [0, 24], [98, 10], [98, -72], [0, -58], [-98, -72], [-98, 10]]), (0, [[0, 24], [0, -58]]),
            (1, [[-86, 14], [-80, 58], [-6, 70], [-6, 26]]), (1, [[6, 26], [10, 84], [84, 70], [86, 14]]), (1, _arc(46, 48, 11, 11, 90, 450, 6))]


MINE = {
    "night_window": icons.Icon(night_window, 9, {11: 70}, "one window all night: the blind, the moon, one person, two, rain, snow, the sun"),
    "table_lamp": icons.Icon(table_lamp, 2, {11: 80}, "a table lamp, off and on"),
    "blown_curtain": icons.Icon(blown_curtain, 2, {11: 170}, "a curtain blown in at an open window"),
    "blank_clock": icons.Icon(blank_clock, 4, {11: 110}, "a clock without marks, without hands, with a moon in it, turned into a round window"),
    "blank_watch": icons.Icon(blank_watch, 3, {8: 160}, "a watch with nothing on its face"),
    "paid_clock": icons.Icon(paid_clock, 3, {11: 100}, "a coin going into a clock, and a price tag on it"),
    "wound_back": icons.Icon(wound_back, 3, {6: 220}, "an arrow running anticlockwise round a pair of hands"),
    "tinted_glass": icons.Icon(tinted_glass, 2, {11: 80}, "a car window going up on a pair of eyes"),
    "turned_up": icons.Icon(turned_up, 2, {11: 160}, "a dial turned right up"),
    "thrown_towel": icons.Icon(thrown_towel, 2, {6: 160}, "a towel thrown, opening in the air"),
    "puzzle_cube": icons.Icon(puzzle_cube, 3, {8: 165}, "a puzzle cube, its top layer turning"),
    "soft_pillow": icons.Icon(soft_pillow, 2, {11: 90}, "a pillow, then one somebody has slept on"),
    "facing_windows": icons.Icon(facing_windows, 3, {11: 70}, "two windows across a street, one lit, both lit, and a look between them"),
    "snow_globe": icons.Icon(snow_globe, 3, {11: 110}, "a snow globe, shaken on every step"),
    "downhill_skier": icons.Icon(downhill_skier, 2, {11: 150}, "a skier tucked in, then turning"),
    "ski_goggles": icons.Icon(ski_goggles, 2, {11: 120}, "ski goggles with a mountain in the glass"),
    "fold_wallet": icons.Icon(fold_wallet, 2, {11: 110}, "a wallet, shut and then open"),
}
icons.add(MINE, {"night_window": (2, {"calm", "place", "story"}), "table_lamp": (1, {"calm", "place"}), "blown_curtain": (3, {"place", "story"}),
                 "blank_clock": (3, {"time"}), "blank_watch": (3, {"time"}), "paid_clock": (3, {"time"}), "wound_back": (4, {"time"}),
                 "tinted_glass": (2, {"dark", "travel"}), "turned_up": (3, {"music"}), "thrown_towel": (3, {"playful"}), "puzzle_cube": (3, {"playful"}),
                 "soft_pillow": (1, {"calm"}), "facing_windows": (2, {"story", "love"}), "snow_globe": (2, {"festive"}), "downhill_skier": (4, {"playful"}),
                 "ski_goggles": (2, {"playful"}), "fold_wallet": (2, {"playful"})})


# --- the song's grid ------------------------------------------------------------------------------------------------

TITLE = "STAY HERE 4 LIFE (feat. Brent Faiyaz)"
ARTIST = "A$AP Rocky, Brent Faiyaz"
AUDIO = "music/stay-here-4-life.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "stay-here-4-life-lyrics.txt"
DURATION = 346.094
BPM, BPM_2 = 75.0, 115.28
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0, SWITCH, OUTRO = 0.036, 237.345, 301.4  # seconds: bar 0, bar 100, and where the grid ends
G, G2 = m.Grid(BPM), m.Grid(BPM_2)

PLACES = [(0, "a strip of light"), (5, "hook 1"), (12, "refrain 1"), (20, "verse 1"), (34, "hook 2: haze"), (40, "refrain 2"), (44, "verse 2"),
            (52, "bridge"), (60, "hook 3"), (68, "refrain 3"), (73, "the blind comes down"), (100, "the second beat: snow"), (116, "PEAK: the prism"),
            (122, "the fade: the names"), (200, "outro")]
DROPS = (12, 20, 40, 44, 68, 100, 116)       # bars whose downbeat lands out of the dark
PEAK, PEAK_END = 116, 122                    # the only bars the rainbow is allowed in
HAZE = (34, 42)                              # light through the blind and nothing else
LOUD = ((12, 34), (40, 52), (68, 73), (100, 122))
BLACKOUT = 1.00                              # seconds of dark before a drop (what a list needs after a blackout, and a tenth)
BUILTINS = {(52, 0): "prog:animation_a:12", (57, 1): "prog:animation_a:0"}       # a calendar; a sparkle trail
OWN_WORDS = ("A$AP ROCKY", "BRENT FAIYAZ", "STAY HERE", "4 LIFE")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats): 0-73 the first beat, 100- the second, 200- counts 3.2 s bars from the outro's first chord."""
    if n >= 200:
        return OUTRO + (n - 200) * 4 * G.beat + beat * G.beat
    if n >= 100:
        return SWITCH + (n - 100) * 4 * G2.beat + beat * G2.beat
    return BAR0 + n * 4 * G.beat + beat * G.beat


def bar_of(t: float) -> float:
    """The other way round: the bar at a time in seconds."""
    for start, first, beat in ((OUTRO, 200, G.beat), (SWITCH, 100, G2.beat), (BAR0, 0, G.beat)):
        if t >= start - 1e-6:
            return first + (t - start) / (4 * beat)
    return (t - BAR0) / (4 * G.beat)


def where(t: float) -> str:
    b = bar_of(t)
    return f"bar {b:6.2f}  {next((s for first, s in reversed(PLACES) if b >= first - 1e-6), 'before')}"


SECTIONS = [((bar(n) - BAR0) / BAR - 1e-6, name) for n, name in PLACES]     # the same, counted in bars of the first beat all through (what the tools read)


# --- the words: only ever from the owner's own page --------------------------------------------------------------------

SUNG = (6.55, 7.9, 9.72, 11.12, 12.93, 14.12, 15.49, 20.31, 23.9, 27.72, 31.31, 33.21, 36.72, 38.15, 41.66, 44.52, 48.38, 50.95, 54.66, 57.31,
        60.96, 63.51, 67.15, 70.09, 73.72, 76.69, 79.95, 83.35, 86.16, 87.93, 88.92, 92.12, 95.32, 96.92, 98.9, 100.13, 101.89, 103.7, 104.92,
        106.52, 109.72, 113.52, 117.32, 120.92, 122.79, 126.49, 127.74, 131.58, 134.13, 135.72, 137.98, 140.93, 142.73, 146.32, 148.11, 150.94,
        153.72, 155.53, 159.1, 160.9, 163.54, 167.32, 170.52, 173.7, 177.94, 180.12, 183.32, 187.29, 190.52, 194.29, 199.55, 203.1, 206.93,
        210.32, 212.41, 215.92, 217.35, 220.93, 223.72, 224.92, 227.33, 230.14, 233.4, 233.78, 235.07, 237.7, 240.62, 245.26, 245.99, 248.94,
        252.02, 254.34, 257.85, 262.17, 266.13, 267.69, 271.3, 273.93, 278.08, 280.17, 282.26, 287.41, 290.65, 295.27, 299.04, 306.35, 307.68,
        313.33, 317.85, 323.37, 327.91, 331.61, 338.17, 342.22)      # seconds: where each line of the page starts
# The only words of the page that may be shown, under the picture on this bar and beat: (line, place in the line, digest).
VOCALS = {
    (6, 3.8): (8, -1, "63bd7065ef1e"),
    (9, .3): (10, -1, "05f514fae7ca"),
    (10, 3.8): (12, -1, "63bd7065ef1e"),
    (26, 1.1): (28, 3, "9b58e68145a7"),
    (62, 3.8): (71, -1, "63bd7065ef1e"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, dealt out in order. The page's own "Artist - Title" line is not one."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and " - stay here" in lines[0].lower():
        lines = lines[1:]
    rows = [Slot(bar_of(t), 2, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
            for i, (t, text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]
    return rows, [f"{len(lines)} lines on the page for {len(rows)} sung"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, if the page has the very word expected there."""
    if at not in VOCALS:
        return None
    line, place, digest = VOCALS[at]
    words = re.findall(r"[a-z0-9]+", (rows[line - 1].text or "").lower())
    if not -len(words) <= place < len(words) or hashlib.sha256(words[place].encode()).hexdigest()[:12] != digest:
        return None
    return words[place]


# --- light through the blind (whole frames, not icons) --------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def shafts(count: int, colors: tuple = ("yellow", "white"), kind: str = "side", turn: float = 0) -> list:
    """`count` beams between the slats. side: from a window on the left, opening out across the room; above: down from a high window;
    cross: from two windows at once; slats: straight at you, level; corner: from low on one side up to the ceiling."""
    out = []
    for i in range(count):
        f = (i + .5) / count * 2 - 1                     # -1..1 down the blind
        color = colors[i % len(colors)]
        lines = {"side": [((-325, 90 - 130 * f), (325, -40 - 270 * f + turn))],
                 "above": [((60 * f + turn, 325), (300 * f - turn, -325))],
                 "cross": [((-325, 80 * f), (325, 300 * f))] if i % 2 else [((325, 80 * f), (-325, 300 * f))],
                 "slats": [((-300 + 40 * abs(f), 290 * f + turn), (300 - 40 * abs(f), 290 * f - turn))],
                 "corner": [((-325, -300 + 30 * f), (325 if f < 0 else 325 - 560 * f, 40 + 560 * f / 2 if f < 0 else 325))]}[kind]
        out += [((max(-325, min(325, x)), max(-325, min(325, y))), (max(-325, min(325, u)), max(-325, min(325, v))), color) for (x, y), (u, v) in lines]
    return [p for a, b, color in out for p in m.segs([(a, b)], color)]


def blind(lit: int, slats: int = 9, color: str = "yellow", dim: str = "blue") -> list:
    """The blind seen from the bed: every slat a level line, the first `lit` from the bottom letting light in (wider, warm)."""
    ys = [-280 + 560 * i / (slats - 1) for i in range(slats)]
    order = sorted(range(slats), key=lambda i: abs(i - 2))[:lit]
    return [p for i, y in enumerate(ys) for p in m.segs([((-300, y), (300, y))] if i in order else [((-300, y), (-236, y)), ((236, y), (300, y))], color if i in order else dim)]


def light_ring(k: int, colors: tuple = ("yellow", "blue")) -> list:
    """Clock 5: nothing but rings of light, one inside another, and a gap that goes round."""
    out = []
    for i, r in enumerate((320, 235, 150)[:2 + k % 2]):
        start = 90 + 130 * k + 120 * i
        out += icons.render([(i % 2, icons.arc(0, 0, r / 3, r / 3, start, start + 300, 18 - 3 * i))], colors, 300)
    return out


def prism(k: int = 0, beams: int = 6) -> list:
    """White light in from the left, a pane of glass, and every colour out on the right; turned over on the next step."""
    s = (1, -1)[k % 2]
    glass = [((-70, -110), (0, 130)), ((0, 130), (70, -110)), ((70, -110), (-70, -110))]
    out = m.segs([((s * x, y), (s * u, v)) for (x, y), (u, v) in glass], "white") + m.segs([((-325 * s, -90), (-36 * s, 10))], "white")
    for i in range(beams):
        out += m.segs([((36 * s, 14 - 6 * i), (325 * s, 250 - 100 * i))], SIX[i % 6])
    return out


def six_window(k: int = 0) -> list:
    """The window with a colour in every slat, and the colours moving down one on the next step."""
    out = m.segs([((-230, -310), (-230, 310)), ((230, -310), (230, 310))], "white")
    return out + [p for i in range(12) for p in m.segs([((-215, 290 - 52.7 * i), (215, 290 - 52.7 * i))], SIX[(i + k) % 6])]


def behind_slats(points: list, slats: int = 6, color: str = "blue") -> list:
    """Something seen through the blind: the slats over it, broken in the middle."""
    ys = [-280 + 560 * i / (slats - 1) for i in range(slats)]
    return points + m.segs([((s * 325, y), (s * 250, y)) for y in ys for s in (-1, 1)], color)


# --- the score ------------------------------------------------------------------------------------------------------------

LAMP = ("yellow", "red", "cyan")             # the window from indoors: a warm frame, the people warm, the sky blue
ROSE = ("red", "yellow", "white")
HOUR = ("blue", "cyan", "white")             # the same window from outside
COLD = ("cyan", "white", "blue")
NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}
STEADY = {"moon": {6: 150}, "snowflake": {6: 185}, "door": {8: 160}, "house": {11: 120}, "lit_house": {8: 155}, "wall_clock": {6: 150}, "jigsaw_heart": {8: 155},
          "airliner": {8: 155}, "car_front": {8: 150}, "stop_light": {8: 155}, "smartphone": {8: 165}, "megaphone": {11: 180}, "eyes": {11: 160},
          "touch": {11: 90}, "heart_arrow": {8: 160}, "high_shoe": {8: 165}, "pram": {8: 150}, "peony": {6: 170}}


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        from .. import library                         # it registers the shared pictures, and wraps modules like this one: not at the top
        super().__init__(G, bar, BLACKOUT)
        self.library = library
        self.rows = rows
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        if not text and any(a <= n < b for a, b in LOUD):     # the drums are up: everything that moves moves faster
            move = {i: min(235, v + (40 if i == 11 else 25)) for i, v in move.items()}
        return self.picture(label, [(at, points)], NO_PULSE(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int = 0, colors: tuple = LAMP, size: float = 290, move: dict | None = None, note: str = "",
             least: float = 0.8, **how) -> show.Cue | None:
        """One of the pictures; if the page has the word that belongs to this moment (VOCALS), it goes under it in script."""
        info = icons.ICONS[name]
        move = NO_PULSE(move or STEADY.get(name) or info.motion) or {11: 120}
        said, label = key_word(self.rows, (n, beat)), note or info.note
        if said:
            pts, room = m.shape_fit(icons.icon(name, k, colors, 185, y=145), 50), min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET)
            if m.readable(said, "Script", room - len(pts)):
                letters = m.lettering(said, "Script", "white", 170, y=-205, budget=room - len(pts), width=300)
                return self.pic(n, beat, label + ", over the line's word", pts + letters, {11: 115}, text=said, look=f"icon:{name}")
        return self.pic(n, beat, label, icons.icon(name, k, colors, size, **how), move, least=least, look=f"icon:{name}")

    def light(self, n: float, beat: float, label: str, points: list, move: dict, **tags) -> show.Cue | None:
        """Drawn light: shafts, slats, rings."""
        return self.pic(n, beat, f"light: {label}", points, move, look=f"light:{label}", **tags)

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 0) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        ca, cb = self.library.program_colors((a, b))
        fn = m.PATTERNS[name]
        specs = fn(k=k) if name == "burst" else fn(ca, k % 4) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k % 4)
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
        at, last, grid = bar(n, beat), self.last(bar(n, beat)), G2 if 100 <= n < 200 else G
        scenes = raw or (grid.fit(specs, beats) if len(specs) > 1 else grid.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at - 1e-6:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need:.2f} s, has {at - last.at:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def lib(self, n: float, beat: float, name: str, colors: tuple, move: dict | None = None, least: float = 0.8) -> show.Cue | None:
        """A drawn look from the shared library, thinned to the room there is."""
        step = self.library.get(name).steps(grid=G, beats=4, colors=colors)[0]
        motion_ = NO_PULSE(move or step.motion or {}) or {8: 150}
        note = {"logo": "the A-Knot", "haze": "haze"}[name.split(":")[0]]
        return self.pic(n, beat, f"{note}: {name.split(':')[1].replace('_', ' ')}", step.points, motion_, look=name, least=least)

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


def _strip(s: Score) -> None:
    """Bars 0-4: a pad, then a voice in a loop. A strip of light under the blind; one slat more lets light in on every repeat."""
    s.dark(-0.9, "dark")
    s.light(0, 1, "a strip under the blind", m.segs([((-300, -140), (300, -140))], "blue"), {11: 40})
    s.light(1, 1, "it has the room's width now", m.segs([((-325, -140), (325, -140)), ((-200, -170), (200, -170))], "blue"), {11: 80})
    for i, (n, beat) in enumerate(((2, .1), (2, 1.8), (3, .1), (3, 1.9), (4, .1), (4, 1.6))):
        s.light(n, beat, f"the blind, {i + 1} of its slats open", blind(i + 1), {(11, 10)[i % 2]: (110, 150)[i % 2]})
    s.icon(4, 3.7, "night_window", 0, LAMP, 320, {11: 80}, note="the whole blind")


def _hook_1(s: Score) -> None:
    """Bars 5-11: no drums. The blind goes up, a moon; one at the window, then two; a lamp comes on."""
    s.icon(5, 1.3, "night_window", 1, LAMP, 325, {11: 90}, note="half way up: a moon")
    s.light(5, 3.6, "blue light falls in", shafts(3, ("blue", "cyan"), "side"), {8: 150})
    s.icon(6, 1.3, "night_window", 3, LAMP, 325, {11: 80}, note="hook, line 1: one at the window")
    s.icon(6, 3.8, "night_window", 4, LAMP, 325, {11: 80}, note="hook, line 1: two")
    s.icon(7, 1.8, "table_lamp", 0, LAMP, 290, {11: 70}, note="hook, line 2: a lamp")
    s.icon(7, 3.5, "table_lamp", 1, ("yellow", "white"), 310, {11: 130}, note="hook, line 2: it comes on")
    s.light(8, .9, "warm light goes out", shafts(3, ("yellow", "red"), "above"), {8: 150})
    s.icon(8, 2.6, "night_window", 1, HOUR, 325, {11: 120}, note="hook, line 3: the blind, up")
    s.icon(9, .3, "night_window", 2, HOUR, 330, {11: 100}, note="hook, line 3: all the way up")
    s.icon(9, 3.4, "moon", 0, ("white", "cyan"), 300, note="hook, line 4: a moon")
    s.icon(10, .4, "moon", 1, ("white", "yellow"), 330, {8: 145}, note="hook, line 4: brighter")
    s.icon(10, 1.8, "night_window", 4, LAMP, 325, {11: 90}, note="hook, line 5: two at the window")
    s.icon(10, 3.8, "night_window", 5, LAMP, 325, {11: 90}, note="hook, line 5: their heads together")
    s.light(11, 1.9, "everything through one slat", m.segs([((-325, 0), (325, 0))], "white"), {11: 200})


# the refrain's nine clocks: (bar, face, watch, the clock being paid or run backwards), each a (name, step)
CLOCKS = ((12, ("blank_clock", 0), ("blank_watch", 0), ("paid_clock", 0)), (14, ("blank_clock", 1), ("hourglass", 1), ("paid_clock", 1)),
          (16, ("blank_clock", 2), ("blank_watch", 1), ("wound_back", 0)), (18, ("blank_clock", 3), ("blank_watch", 2), ("wound_back", 1)),
          (42, None, ("watch_ripple", 0), ("coin", 0)),
          (68, ("paid_clock", 2), ("blank_watch", 0), ("wound_back", 2)), (70, ("hourglass", 2), ("blank_clock", 1), ("coin", 0)))
SPINS = ({8: 160}, {6: 165}, {8: 170}, {8: 155}, {8: 160}, {8: 165}, {8: 175})


def _refrain(s: Score, pair: int, beams: tuple, pal: tuple, late: float = 0) -> None:
    """Two bars: beams on the bar line; a clock with something wrong with it; beams; a watch; beams; a clock being paid or run backwards; beams."""
    n, face, watch, back = CLOCKS[pair]
    a, b = pal[0], pal[1]
    if beams[0] and n not in DROPS:
        s.beam(n, 0, beams[0], a, b, pair, 1.5)
    if face:
        s.icon(n, 1.25, face[0], face[1], pal, 310, SPINS[pair], note=f"refrain {pair + 1}: {icons.ICONS[face[0]].note}")
    else:
        s.lib(n, 1.4, "logo:knot_badge", ("yellow", "red"), {6: 160}, least=.5)
    s.beam(n, (2.6 if face else 2.7) + late, beams[1], b, a, pair, 1.2)
    s.icon(n, 3.75, watch[0], watch[1], (pal[1], pal[0]), 300, {8: 165}, note=f"refrain {pair + 1}: {icons.ICONS[watch[0]].note}")
    cut = n + 2 in DROPS                                 # the dark is coming: straight to the third picture
    if not cut:
        s.beam(n + 1, 1.05, beams[2], a, "white", pair + 1, 1.2)
    s.icon(n + 1, 1 if cut else 2.2, back[0], back[1], pal, 300, {6: 230} if back[0] == "wound_back" else {8: 185}, note=f"refrain {pair + 1}: {icons.ICONS[back[0]].note}")


def _refrain_1(s: Score) -> None:
    """Bars 12-19: the sub and the drums. Four shafts burst through the blind, then clocks 1-4."""
    s.hit(12, [m.spec(m.WEDGES, color=m.GOLD, rotate=228, zoom=205), m.spec(m.RAILS, color=m.WHITE, rotate=240, zoom=200), m.spec(m.WEDGES, color=m.WHITE, rotate=150, zoom=215)], "the slats fly open: light all round, yellow", 1.5)
    _refrain(s, 0, ("", "scissor", "rails"), ("yellow", "red", "white"))
    _refrain(s, 1, ("curtain", "fan_scan", "iris"), ("red", "yellow", "white"))
    s.light(15, 3.5, "four shafts through the blind", shafts(4, ("yellow", "red")), {8: 175})
    s.beam(16, .8, "weave", "red", "yellow", 2, 1)
    s.icon(16, 1.9, "blank_clock", 2, ("yellow", "cyan"), 310, {6: 150}, note="refrain 3: a moon in the clock")
    s.beam(16, 3.2, "lattice", "blue", "cyan", 1, 1.2)
    s.icon(17, .35, "blank_watch", 1, ("red", "yellow"), 300, {8: 165}, note="refrain 3: the strap comes undone")
    s.icon(17, 1.6, "wound_back", 0, ("yellow", "white"), 300, {6: 230}, note="refrain 3: an arrow running backwards")
    s.beam(17, 2.9, "pinwheel", "yellow", "red", 0, 2)
    _refrain(s, 3, ("gate_rush", "ladder", "cross_click"), ("yellow", "blue", "white"))


def _verse_1(s: Score) -> None:
    """Bars 20-33. Beams on the bar line, pictures on the line's own thing."""
    s.hit(20, [m.spec(m.SIDES, color=m.WHITE, rotate=64, zoom=215), m.spec(m.X, color=m.RED, rotate=235, zoom=210), m.spec(m.SHARDS, color=m.WHITE, rotate=235, zoom=205)], "four posts of light, white, then red", 1.4)
    s.icon(20, 1.4, "couple", 1, ("yellow", "red"), 290, {8: 165}, note="verse 1, line 1: two of them, arms up")
    s.beam(20, 2.7, "bloom", "red", "yellow", 0, 1.2)
    s.icon(20, 3.9, "sunset", 1, ("red", "yellow"), 300, {8: 160}, note="verse 1, line 1: a low sun")
    s.icon(21, 1.1, "fashion_camera", 0, ("white", "yellow"), 280, {8: 160}, note="verse 1, line 2: a camera", least=.6)
    s.beam(21, 2.4, "star_strobe", "white", "white", 0, .8)
    s.icon(21, 3.4, "car_front", 1, ("yellow", "white"), 290, note="verse 1, line 2: headlights")
    s.beam(22, .7, "scissor", "red", "blue", 0, 1.5)
    s.icon(22, 2.2, "tinted_glass", 0, ("blue", "white"), 310, {8: 140}, note="verse 1, line 3: a car window on its way up")
    s.icon(22, 3.6, "tinted_glass", 1, ("blue", "cyan"), 310, {8: 155}, note="verse 1, line 3: right up")
    s.beam(23, .9, "gate_rush", "white", "blue", 1, 1.5)
    s.icon(23, 2.4, "airliner", 0, ("white", "cyan"), 310, note="verse 1, line 4: a plane")
    s.beam(23, 3.7, "sweep", "blue", "white", 1, 1)
    s.icon(24, .8, "teardrop", 0, ("cyan", "white"), 280, {8: 160}, note="verse 1, line 5: one drop")
    s.beam(24, 2.1, "weave", "cyan", "blue", 1, 1.5)
    s.icon(24, 3.4, "lone_figure", 0, ("yellow", "red"), 290, {8: 165}, note="verse 1, line 5: somebody taller", least=.6)
    s.beam(25, .7, "lattice", "red", "yellow", 0, 1.5)
    s.icon(25, 2.1, "teardrop", 1, ("cyan", "white"), 290, {8: 155}, note="verse 1, line 6: another")
    s.icon(25, 3.4, "torii", 0, ("red", "white"), 310, {8: 155}, note="verse 1, line 6: a gate by the water")
    s.icon(26, 1.1, "blown_curtain", 0, ("yellow", "white", "cyan"), 300, {11: 190}, note="verse 1, line 7: the curtain, thrown into the room")
    s.icon(26, 2.9, "blown_curtain", 1, ("yellow", "white", "cyan"), 325, {11: 220}, note="verse 1, line 7: further")
    s.beam(27, .2, "sweep", "yellow", "red", 2, 1)
    s.icon(27, 1.25, "turned_up", 1, ("red", "yellow"), 290, {6: 170}, note="verse 1, line 8: turned right up")
    s.icon(27, 2.4, "thrown_towel", 1, ("white", "red"), 290, {6: 200}, note="verse 1, line 9: thrown in")
    # the second half: the sub leans harder
    s.specs(28, 0, "the bass leans in: red shards", [m.spec(m.SHARDS, color=m.RED, rotate=230, zoom=200), m.spec(m.PINWHEEL, color=m.GOLD, rotate=245, zoom=190)], 1, look="hit 28")
    s.beam(28, 1, "star_chase", "red", "white", 0, 1.5)
    s.icon(28, 2.4, "table_lamp", 0, ("yellow", "white"), 300, {11: 90}, note="line 10: the lamp goes off")
    s.icon(28, 3.7, "night_window", 0, HOUR, 325, {8: 160}, note="line 11: the blind is down")
    s.beam(29, 1, "tunnel", "blue", "cyan", 0, 1.5)
    s.icon(29, 2.4, "night_window", 8, ("yellow", "white"), 325, {11: 130}, note="line 11: already light outside")
    s.beam(29, 3.7, "rails", "yellow", "red", 1, 1.2)
    s.icon(30, 1.1, "card_hand", 0, ("white", "red"), 290, {8: 160}, note="line 13: a hand of cards")
    s.light(30, 2.8, "one beam, dead straight", m.segs([((0, -325), (0, 325)), ((-22, -325), (-22, 325)), ((22, -325), (22, 325))], "white"), {7: 170})
    s.icon(31, .5, "buzzing_phone", 1, ("yellow", "red"), 290, {11: 200}, note="line 14: a telephone")
    s.icon(31, 1.9, "smartphone", 0, ("cyan", "white"), 290, note="line 15: a screen")
    s.icon(31, 3.6, "stop_light", 0, ("yellow", "red", "white"), 300, note="line 16: a red light")
    s.icon(32, .8, "car_front", 2, ("white", "yellow"), 330, {11: 220}, note="line 16: and nobody stopping")
    s.icon(32, 2.4, "pram", 0, ("yellow", "white"), 290, note="line 17: a pram")
    s.icon(33, .1, "door", 0, ("yellow", "white"), 320, note="line 18: a door, shut")
    s.icon(33, 1.6, "fairy_castle", 0, ("yellow", "red"), 300, {8: 155}, note="line 19: a castle out of a story")


def _haze(s: Score) -> None:
    """Bars 34-41: hook 2 and the first of the refrain, without one picture: light through the blind. Blue while the drums are thin,
    slats opening; the clock at bar 40 is rings of light."""
    s.dark(bar(34) - BLACKOUT, "the drums drop out: dark")
    s.specs(34, 0, "one level sheet of light", [m.spec(m.LINE, color=m.BLUE, rotate=64, vmove=190, wave=140)], look="beam:sheet")
    s.light(34, 2, "two shafts", shafts(2, ("blue", "cyan")), {8: 160})
    s.lib(35, .2, "haze:scanning_wall", ("blue", "cyan"))
    s.light(35, 2, "five shafts from a high window", shafts(5, ("cyan", "blue"), "above"), {7: 165})
    s.lib(35, 3.9, "haze:liquid_sky", ("cyan", "blue"))
    s.light(36, 1.8, "six slats straight at you", shafts(6, ("cyan", "blue"), "slats"), {10: 170})
    s.lib(37, .3, "haze:ceiling_and_floor", ("blue", "white"), {10: 165})
    s.lib(37, 2, "haze:portal", ("white", "cyan"), {8: 160})
    s.light(37, 3.4, "a moon's worth: one white ring", light_ring(0, ("white", "white"))[:19], {8: 165})
    s.light(38, .9, "seven shafts, both windows", shafts(7, ("cyan", "yellow"), "cross"), {8: 160})
    s.lib(38, 2.5, "haze:fan_swing", ("yellow", "cyan"))
    s.lib(38, 3.9, "haze:sunburst_breathe", ("yellow", "red"), {6: 170})
    s.light(39, 1.3, "eight shafts, the lamp is on", shafts(8, ("yellow", "red")), {8: 170})
    s.hit(40, [m.spec(m.RING, "arcs", color=m.GOLD, rotate=220, vflip=190, zoom=180), m.spec(m.STAR_RING, "arcs", color=m.WHITE, rotate=240, hflip=190)], "rings of light, turning over", 2)
    s.light(40, 1.5, "clock 5: rings, and a gap going round", light_ring(1), {6: 180})
    s.beam(40, 2.8, "scissor", "yellow", "blue", 1, 1.2)
    s.light(40, 4, "clock 5: the gap further round", light_ring(2, ("white", "yellow")), {6: 215})
    s.beam(41, 1.3, "fan_scan", "yellow", "white", 1, 1.2)
    s.light(41, 2.5, "eight shafts from low down", shafts(8, ("yellow", "blue"), "corner"), {7: 185})


def _refrain_2(s: Score) -> None:
    """Bars 42-43: the sixth clock is the A-Knot in a round frame."""
    _refrain(s, 4, ("orbit", "gate_rush", "weave"), ("yellow", "red", "white"))


def _verse_2(s: Score) -> None:
    """Bars 44-51: heavier bass, colder light; it warms up line by line."""
    s.hit(44, [m.spec(m.STAR8, color=m.CYAN, rotate=230, zoom=210), m.spec(m.STAR12, color=m.WHITE, rotate=240, zoom=200)], "a star of ice", 1)
    s.icon(44, 1.25, "ice_cube", 0, ("cyan", "white"), 290, {8: 165}, note="verse 2, line 1: a block of ice")
    s.beam(44, 2.55, "scissor", "cyan", "white", 0, 1.5)
    s.icon(44, 3.75, "hourglass", 2, ("yellow", "white"), 300, note="verse 2, line 2: sand running")
    s.icon(45, 1, "airliner", 1, ("white", "cyan"), 310, note="verse 2, line 2: a plane, in")
    s.beam(45, 2.3, "cross_click", "blue", "yellow", 0, 1.5)
    s.icon(45, 3.8, "magnifier", 0, ("yellow", "white"), 290, {6: 160}, note="verse 2, line 3: a lens")
    s.beam(46, 1.1, "star_strobe", "red", "yellow", 1, 1)
    s.beam(46, 2, "rails", "yellow", "red", 0, 1.5, "twist", 8)
    s.icon(46, 3.5, "key", 0, ("yellow", "red"), 290, note="verse 2, line 4: a key")
    s.icon(47, .8, "lit_house", 1, ("yellow", "white"), 290, note="verse 2, line 5: a light on in a house")
    s.icon(47, 2.7, "parent_and_child", 0, ("yellow", "red"), 300, note="verse 2, line 5: one small, one tall")
    s.beam(48, 0, "bloom", "red", "yellow", 1, 1.5)
    s.icon(48, 1.5, "heart_arrow", 1, ("red", "yellow"), 300, note="verse 2, line 6: an arrow, on target")
    s.beam(48, 2.8, "sweep", "red", "yellow", 1, 1)
    s.knot(48, 3.95, "seen through the blind", behind_slats(brand.knot("white", size=440, budget=52), 5, "red"), {8: 155})
    s.icon(49, 2.1, "high_shoe", 0, ("red", "white"), 290, note="verse 2, line 7: one shoe")
    s.icon(49, 3.8, "jigsaw_heart", 0, ("red", "yellow"), 290, note="verse 2, line 8: a heart with a piece out")
    s.beam(50, 1.1, "ladder", "yellow", "red", 0, 1.2, "flip", 4)
    s.icon(50, 2.4, "puzzle_cube", 0, ("white", "red"), 300, {8: 155}, note="verse 2, line 9: a cube")
    s.icon(50, 3.7, "puzzle_cube", 1, ("white", "yellow"), 300, {8: 165}, note="verse 2, line 9: a turn of it")
    s.icon(51, .9, "soft_pillow", 0, ("white", "yellow"), 290, {11: 110}, note="verse 2, line 10: a pillow")
    s.icon(51, 2.1, "lips", 0, ("red", "white"), 280, {8: 150}, note="verse 2, line 10: not a word")


def _bridge(s: Score) -> None:
    """Bars 52-59: another voice, on its own. A year goes by; there has been a light on across the street all along."""
    s.builtin(52, 0, m.BLUE, "the projector's own calendar, its pages turning")
    s.icon(54, .2, "facing_windows", 0, ("yellow", "red", "blue"), 325, {11: 80}, note="bridge, line 2: one lit window")
    s.icon(54, 2.2, "facing_windows", 1, ("yellow", "red", "blue"), 325, {11: 80}, note="bridge, line 3: another, across the street")
    s.icon(55, .3, "facing_windows", 2, ("yellow", "red", "white"), 325, {11: 110}, note="bridge, line 3: they have seen each other")
    s.icon(55, 2.6, "hourglass", 3, ("cyan", "white"), 300, note="bridge, line 4: sand")
    s.specs(56, 0, "the bass comes back up: six shafts, turning", [m.spec(m.WEDGES, color=m.RED, rotate=200, zoom=170), m.spec(m.FAN5, color=m.GOLD, rotate=215, zoom=170)], 2, look="hit 56")
    s.icon(56, 1.6, "embrace", 0, ("yellow", "red"), 310, {8: 150}, note="bridge, line 5: two, close")
    s.light(56, 3.4, "six shafts", shafts(6, ("red", "yellow"), "above"), {7: 160})
    s.builtin(57, 1, m.GOLD, "the projector's own sparkle trail", )
    s.icon(59, 1, "touch", 1, ("yellow", "white"), 330, note="bridge, line 7: two hands, apart")
    s.icon(59, 2.4, "touch", 2, ("yellow", "white"), 330, note="bridge, line 8: nearer")
    s.icon(60, .1, "touch", 3, ("yellow", "red"), 330, {11: 150}, note="bridge, line 8: a spark")


def _hook_3(s: Score) -> None:
    """Bars 60-67: no hats. The same window from outside, in the rain; two bars later the A-Knot is cut in the glass."""
    s.icon(60, 2.8, "night_window", 6, HOUR, 325, {11: 180}, note="hook 3: rain on the glass")
    s.icon(61, .4, "night_window", 2, ("red", "white", "cyan"), 330, {11: 110}, note="hook 3: it clears for a moment")
    s.light(61, 2.4, "rain light", shafts(5, ("blue", "white"), "above", 40), {7: 175})
    s.icon(62, 1.4, "umbrella", 0, ("red", "yellow"), 300, {11: 140}, note="hook 3, line 1: an umbrella")
    s.icon(62, 3.8, "night_window", 5, ("red", "yellow", "cyan"), 325, {11: 90}, note="hook 3, line 1: their heads together")
    s.lib(63, 1.8, "logo:knot_viewfinder", ("white", "red"), {8: 150}, least=.6)
    s.light(63, 3.9, "both windows", shafts(8, ("red", "blue"), "cross"), {8: 160})
    s.icon(64, 1.4, "candle", 1, ("yellow", "white"), 290, {11: 120}, note="hook 3: a candle")
    s.icon(64, 2.8, "night_window", 1, ("red", "yellow", "white"), 325, {11: 130}, note="hook 3, line 3: the blind")
    s.icon(65, .3, "shooting_star", 2, ("white", "cyan"), 320, {11: 170}, note="hook 3, line 3: a shooting star")
    s.icon(65, 2.6, "moonlit", 0, ("white", "blue"), 310, {11: 120}, note="hook 3, line 4: a moon over a flower")
    s.icon(66, .2, "moonlit", 1, ("yellow", "blue"), 320, {11: 170}, note="hook 3, line 4: brighter")
    s.icon(66, 1.9, "night_window", 4, ("red", "yellow", "cyan"), 325, {11: 90}, note="hook 3, line 5: the two of them")
    s.icon(66, 3.8, "embrace", 1, ("red", "yellow"), 310, {8: 150}, note="hook 3, line 5: closer")
    s.specs(67, 1.2, "one slat, faster and faster", [], raw=G.riser(lambda i: m.spec((m.LINE, m.RAILS, m.BARS)[min(2, i // 2)], color=(m.RED, m.GOLD)[i % 2], rotate=(64, 64, 32)[min(2, i // 2)], size=60 - 10 * min(5, i)), 1.4, .2, .1), look="riser")


def _refrain_3(s: Score) -> None:
    """Bars 68-73: ten shafts, clocks 7-9; then the beat stops, and the blind comes down slat by slat."""
    s.hit(68, [m.spec(m.STAR12, color=m.RED, rotate=230, zoom=210), m.spec(m.PINWHEEL, color=m.GOLD, rotate=240, zoom=205), m.spec(m.STAR12, color=m.WHITE, rotate=150, zoom=215)], "the whole window, red and yellow", 1.5)
    _refrain(s, 5, ("", "tunnel", "star_chase"), ("red", "yellow", "white"))
    s.light(69, 3.5, "ten shafts through the blind", shafts(10, ("yellow", "red")), {8: 185})
    _refrain(s, 6, ("", "iris", "scissor"), ("yellow", "red", "white"), .1)
    s.light(71, 3.5, "ten more, from above", shafts(10, ("red", "yellow"), "above"), {7: 190})
    s.beam(72, .8, "pinwheel", "yellow", "white", 1, 1)
    s.icon(72, 2, "moon", 0, ("white", "yellow"), 320, {8: 160}, note="refrain 9: the clock is only a moon")
    s.beam(72, 3.3, "curtain", "red", "yellow", 1, 1.2)
    s.light(73, .5, "the beat stops: the blind, five slats left", blind(5), {10: 150})
    s.light(73, 1.8, "three", blind(3), {10: 145})
    s.light(73, 2.7, "one", blind(1), {11: 80})


BLUE_SETS = (("cyan", "white"), ("blue", "cyan"), ("white", "blue"), ("cyan", "blue"))


def _snow(s: Score) -> None:
    """Bars 100-115: the second beat, twice as fast. Beams on every bar line, a picture on every clap; it is snowing."""
    s.hit(100, [m.spec(m.STAR12, color=m.CYAN, rotate=240, zoom=215), m.spec(m.BARS, color=m.WHITE, rotate=32, vmove=230, zoom=200),
                m.spec(m.STAR8, color=m.WHITE, rotate=130, zoom=215)], "white: the second beat", 2)
    s.icon(100, 2, "snowflake", 0, ("white", "cyan"), 310, note="snow, line 1: one flake")
    names = ("lattice", "scissor", "gate_rush", "sweep", "weave", "star_chase", "fan_scan", "rails", "cross_click", "tunnel", "curtain", "ladder", "iris", "pinwheel")
    looks = {101: ("footsteps", 1, {8: 165}, "footprints across it"), 102: ("snow_globe", 0, {7: 150}, "a globe with a house in it"),
             104: ("night_window", 7, {8: 160}, "the same window, snow outside"), 105: ("footsteps", 3, {6: 170}, "the footprints again"),
             106: ("snow_globe", 1, {8: 165}, "shaken"), 108: ("snowflake", 1, {8: 185}, "a bigger flake"), 109: ("fold_wallet", 1, {11: 190}, "a wallet, open"),
             110: ("eyes", 1, {11: 190}, "eyes, looking over"), 111: ("megaphone", 1, {11: 210}, "a megaphone"), 112: ("ski_goggles", 0, {8: 160}, "goggles"),
             113: ("crowd", 1, {11: 200}, "a crowd"), 114: ("downhill_skier", 0, {11: 200}, "a skier")}
    for i, n in enumerate(range(101, 115)):
        a, b = BLUE_SETS[i % 4]
        s.beam(n, 0, names[i], a, b, i, 2)
        if n in looks:
            name, k, move, note = looks[n]
            s.icon(n, 2, name, k, (b, a, "white"), 310, move, note=f"snow: {note}")
        else:                                              # bars 103 and 107: three patterns in the bar and no picture
            s.beam(n, 1.25, names[(i + 5) % 14], b, a, i + 1, 1.25)
            s.beam(n, 2.5, names[(i + 9) % 14], "white", a, i + 2, 1.5)
    s.specs(115, .1, "faster and faster", [], raw=G2.riser(lambda i: m.spec((m.STAR4, m.STAR8, m.STAR12)[min(2, i // 2)], color=(m.CYAN, m.WHITE)[i % 2], rotate=200 + 8 * i), 2, .2, .1), look="riser")


def _peak(s: Score) -> None:
    """Bars 116-121: the loop comes round and the glass is a prism. Every colour, the only time."""
    s.hit(116, [m.spec(m.STAR12, color=m.OWN, flow=230, rotate=240, zoom=215), m.spec(m.BARS, color=m.OWN, flow=250, rotate=32, vmove=230, zoom=205)], "EVERY COLOUR", 1)
    s.light(116, 2.2, "the prism", prism(0), {8: 175})
    s.beam(117, .2, "gate_rush", "white", "cyan", 0, 1.5, "rainbow")
    s.light(117, 2.2, "a flake in every colour", _six(icons.icon("snowflake", 0, ("white", "white"), 325)), {6: 215})
    s.beam(118, .2, "burst", "white", "white", 1, 2)
    s.light(118, 2.3, "a colour in every slat", six_window(0), {10: 190})
    s.beam(119, .4, "star_chase", "white", "cyan", 1, 1, "rainbow")
    s.knot(119, 2.4, "in the prism's colours", _six(brand.knot("white", size=560, budget=64)), {8: 185})
    s.beam(120, .4, "pinwheel", "white", "cyan", 0, 1.5, "rainbow")
    s.light(120, 2.4, "twelve shafts, six colours", shafts(12, SIX), {8: 190})
    s.beam(121, .4, "scissor", "white", "cyan", 1, 1.5, "rainbow")
    s.light(121, 2.4, "the prism, the other way round", prism(1, 6), {8: 185})


def _six(points: list) -> list:
    """The same strokes, every one the next of the six colours; a long stroke changes on the way."""
    out, i = [], -1
    for j, (x, y, c, last) in enumerate(points):
        i += c == 0 or j % 6 == 5
        out.append([x, y, art.COLORS[SIX[i % 6]] if c else 0, last])
    return out


def name_card(lines: tuple[str, str], scheme: str, sill: str) -> list:
    """A name on the window: two lines, a sill under and a head over."""
    top = m.lettering(lines[0], "Futural", scheme, 150, y=125, budget=72, width=300)
    low = m.lettering(lines[1], "Futural", scheme, 150, y=-100, budget=72, width=300)
    return top + low + m.segs([((-320, 285), (320, 285)), ((-320, -265), (320, -265))], sill)


def _names(s: Score) -> None:
    """Bars 122-129: the beat fades. The two names; the last of the snow; dark in the silence."""
    s.beam(122, .5, "liquid", "blue", "cyan", 0)
    s.pic(122, 3.6, "credit: A$AP ROCKY", name_card(("A$AP", "ROCKY"), "white", "cyan"), {11: 90}, text="A$AP ROCKY", look="credit")
    s.icon(125, 3.2, "snow_globe", 2, ("cyan", "white"), 300, {11: 90}, note="the globe, settling")
    s.pic(126, 3.4, "credit: BRENT FAIYAZ", name_card(("BRENT", "FAIYAZ"), "gold", "blue"), {11: 90}, text="BRENT FAIYAZ", look="credit")
    s.dark(298.2, "silence")


def _outro(s: Score) -> None:
    """From 301.4 s: chords and somebody talking. A picture to a chord; the title; the sun comes up through the blind."""
    at = lambda t: (bar_of(t), 0)
    s.light(*at(301.4), "blue hour: one shaft", shafts(1, ("blue",)), {11: 100})
    s.light(*at(304.5), "three shafts", shafts(3, ("blue", "cyan"), "side"), {8: 140})
    s.icon(*at(306.3), "stage_mic", 0, ("white", "blue"), 290, {8: 142}, note="outro, line 1: a microphone")
    s.light(*at(308.7), "a narrow gap", m.segs([((-26, -325), (-26, 325)), ((26, -325), (26, 325))], "blue"), {8: 140})
    s.icon(*at(310.4), "blown_curtain", 0, ("blue", "white", "cyan"), 300, {11: 180}, note="outro: the curtain moves")
    s.icon(*at(313.3), "crowd", 1, ("blue", "white"), 300, {11: 170}, note="outro, line 3: an audience")
    s.icon(*at(316.1), "open_book", 1, ("yellow", "white"), 300, {8: 138}, note="outro, line 3: a book")
    s.icon(*at(318), "card_hand", 1, ("white", "red"), 290, {8: 145}, note="outro, line 4: a hand of cards")
    s.icon(*at(320.4), "card_hand", 0, ("white", "blue"), 290, {6: 140}, note="outro, line 4: put down")
    s.icon(*at(323.4), "eyes", 0, ("cyan", "white"), 300, {11: 180}, note="outro, line 5: eyes, looking up")
    s.icon(*at(325.6), "cloud", 0, ("blue", "white"), 300, {11: 170}, note="outro, line 5: a cloud")
    s.icon(*at(329), "stairway", 0, ("yellow", "white"), 300, {11: 160}, note="outro, line 7: a stair")
    s.icon(*at(331.6), "night_window", 5, LAMP, 325, {8: 136}, note="outro, line 7: the two of them, at the window")
    s.pic(*at(334.6), "the title: STAY HERE", m.lettering("STAY HERE", "Times Roman", "gold", 175, y=0, budget=146, width=318), {11: 80}, text="STAY HERE", look="title")
    s.pic(*at(338.1), "the title: 4 LIFE, the sun behind it", m.lettering("4 LIFE", "Times Roman", "white", 230, y=60, budget=60, width=300)
          + icons.render([(0, icons.arc(0, -98, 30, 30, 0, 180, 8))], ("yellow",), 300) + m.segs([((-325, -300), (-110, -300)), ((110, -300), (325, -300))], "yellow"), {11: 80}, text="4 LIFE", look="title")
    s.icon(*at(340.7), "night_window", 8, ("yellow", "yellow"), 330, {11: 80}, note="the sun, up, in the window")
    s.light(*at(342.14), "morning: every shaft the colour of the lamp", shafts(9, ("yellow", "white")), {8: 140})
    s.dark(344.4, "end")


SCORE = (_strip, _hook_1, _refrain_1, _verse_1, _haze, _refrain_2, _verse_2, _bridge, _hook_3, _refrain_3, _snow, _peak, _names, _outro)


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
