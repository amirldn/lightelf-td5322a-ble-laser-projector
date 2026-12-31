"""No Role Modelz, J. Cole: a gallery at night, hung with gilt frames, and every one of them is empty.

    .venv/bin/python -m shows.tracks.no_role_modelz            the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.no_role_modelz --slots    where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.no_role_modelz --missed   looks there was no room for (should be none)

WHAT WAS MEASURED, on this file (music/no-role-modelz.mp3, 292.799 s decoded; the playlist row says 292.799)
  Tempo    A comb over the kick band fits 100.000 BPM, first bar line at 0.007 s: bar n is at 0.007 + 2.4 n. (Half of it, 50, fits
           the same onsets; 100 puts the kick and the snare on whole beats.) The bass is a two-bar loop: beats 1, 2 and 4 of the even
           bars, beat 2 of the odd ones. In the hooks, the bridge and bars 90-105 the kick and hats fill every beat.
  Holes    The drums and bass drop out in bars 15, 31, 39, 51 (thin), 59 and 89, and altogether in 68-73, where near silence was
           measured at 70:0.5-3.6, 71:0.3-72:0.4 and 72:1.4-73:1.6. So the drums come back on 16, 40, 60, 74 and 90: the drops.
           Bar 98 has no hole before it: the show makes its own, with a riser. After bar 106 the loop fades, inaudible by 283 s.
  Voice    The loop was taken off by comparing bars of the same parity; what is left gives the onsets. The line timings that came with
           the page agree with them to about a third of a beat, and lean late or early by 0.1-0.35. ONSETS holds the measured ones.

  bars     what is heard                             what is seen
  0-7      the loop alone                            HAZE ONLY: a torch in the dark; sheets, gateways, then frames, taking shape
  8-15     verse, first part; bar 15 bare            the first portraits, each hung in its gilt frame, a picture to a line
  16-23    HOOK 1, full drums                        DROP: a frame of light. One finger, a palm, two portraits to tell apart, the A-Knot;
                                                     then help and its answer, a bar to a pair: she steps out of her frame and walks
  24-31    verse, second part; bar 31 bare           THE TITLE on a brass plate; the search: pin, wall, magnifier, telephone
  32-39    it goes on, harder; bar 39 bare           a siren, red and blue; then a mirror, only glimpsed (bar 36)
  40-47    HOOK 2                                    DROP: the frame mitred, a haze sweep in it; rain, and she would rather dance
  48-59    verse, about love; bar 59 bare            the gallery in red: rings, toothbrushes, a pram; television; a cage; a shirt
  60-67    HOOK 3                                    DROP: the frame carved; a palm beach (the projector's own); the hero drops his cape
  68-73    a speech, no drums, long silences         a lectern, a hat, a lost thread; in the silences one thin beam and nothing else
  74-81    the bridge, two passes of four bars       DROP: harlequin; fingers going up; the peace sign struck out; a helicopter
  82-89    verse, last part; bar 89 bare             blue: sand running out, an oval portrait and then only its oval; a record; a mask
  90-97    the refrain about depth, full drums       DROP: a wave. Four goes at deep water, none past the ankle; haze between; RISER
  98-105   the calls and answers, eight bars         PEAK, THE ONLY RAINBOW: every rescue again, every colour, and she still walks
  106-117  the loop, fading                          the wall of frames, all empty; THE LAST FRAME IS A MIRROR; the name, the title, dark

THE MOTIF is the empty frame. It is a plain square of light, then double, mitred, carved, in every colour with somebody stepping out of
it, then bare again. The people in it leave; the visitor who came to look at them ends up in front of a mirror.

COLOUR: gilt on night blue; cyan, then red, in the hooks; red for love; violet for the jester; cold blue; sea; all six only at the peak.
MOVEMENT: a picture sways (cnf 11) at least as hard as SWAY_FROM says, every other frame turns like a coin (cnf 8), and what can
spin or fly does. No size pulse.
WORDS: the page is optional and is read at runtime. WORDS names nine places by digest; a picture is there with or without them.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, illustrate, motion as m
from ..lyrics import Slot, parse_lyrics

# --- pictures of this song's own (strokes in a box of -100..100, y up) -------------------------------------------
# Roles: 0 the gilt (or the thing itself), 1 its detail, 2 the living.

_arc, _all = icons.arc, icons.arrange
_pose = illustrate._pose
STEP_OUT = _pose((8, 70), (4, 52), (-2, -10), (-20, 32), (-34, 14), (28, 34), (44, 20), (-12, -50), (-22, -92), (34, -26), (44, -66))
STRIDE = _pose((6, 72), (2, 54), (0, -8), (-20, 26), (-8, 2), (24, 30), (40, 12), (-20, -46), (-48, -84), (22, -48), (30, -94))


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _lady(pose="stand", scale: float = 1.0, dx: float = 0, dy: float = 0, mirror: bool = False, role: int = 2) -> list:
    """The one who walks out: the kit's jointed figure in a full skirt."""
    p = illustrate.POSES[pose] if isinstance(pose, str) else pose
    (hx, hy), (lx, ly), (rx, ry) = p["hip"], p["lk"], p["rk"]
    skirt = [[hx - 6, hy + 8], [min(lx, rx) - 14, min(ly, ry) - 2], [max(lx, rx) + 14, min(ly, ry) + 2], [hx + 6, hy + 8]]
    parts = [(0, s) for _, s in illustrate.figure(pose)] + [(0, skirt)]
    return [(role, s) for _, s in illustrate.place(parts, scale, dx, dy, mirror)]


def _man(pose="stand", scale: float = 1.0, dx: float = 0, dy: float = 0, mirror: bool = False, role: int = 2) -> list:
    return [(role, s) for _, s in illustrate.place(illustrate.figure(pose), scale, dx, dy, mirror)]


def gilt_frame(k: int = 0) -> list:
    """A picture frame with nothing in it. 0 a bare moulding, 1 double, 2 its corners mitred, 3 a carved crest,
    4 knocked crooked on its nail, 5 a picture light burning over it for nobody."""
    k %= 6
    out = [(0, _rect(74, 90))]
    if k:
        out += [(0, _rect(56, 72))]
    if k in (2, 3):
        out += [(1, [[sx * 74, sy * 90], [sx * 56, sy * 72]]) for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    if k == 3:
        out = _all(out, scale=0.86, dy=-14) + [(1, [[-40, 64], [-52, 78], [-34, 88], [-18, 74], [0, 98], [18, 74], [34, 88], [52, 78], [40, 64]])]
    if k == 4:
        out = _all(out, scale=0.8, turn=-13, dy=-16) + [(1, [[-46, 66], [0, 96], [52, 44]])]
    if k == 5:
        out = _all(out, scale=0.8, dy=-20) + [(1, [[-26, 78], [26, 78]]), (1, [[0, 78], [0, 94], [-14, 98]]),
                                             *[(1, [[x, 72], [2.4 * x, 34]]) for x in (-20, 0, 20)]]
    return out


def walkout(k: int = 0) -> list:
    """A portrait that will not stay in its frame: 0 posing, 1 a leg over the edge, 2 walking away, 3 gone, footprints left."""
    k %= 4
    if k == 0:
        return [(0, _rect(62, 98)), (0, _rect(50, 86))] + _lady("stand", 0.8)
    if k == 1:
        return _all([(0, _rect(56, 94)), (0, _rect(45, 82))], dx=-36) + _lady(STEP_OUT, 0.84, 14, 2)
    if k == 2:
        return _all([(0, _rect(50, 82)), (0, _rect(40, 70))], dx=-44, turn=4) + _lady(STRIDE, 0.84, 54, -12)
    prints = [(2, _all([(2, _arc(0, 0, 5, 9, 0, 360, 5))], dx=x, dy=y, turn=-70)[0][1]) for x, y in ((8, -90), (30, -76), (54, -90), (78, -76))]
    return _all([(0, _rect(46, 78)), (0, _rect(36, 66))], dx=-42, dy=4, turn=-9) + prints


def looking_glass(k: int = 0) -> list:
    """The last frame of the gallery is a mirror: the visitor stands in front, and so does the one inside. 0 stands,
    1 lifts a hand (and so does he), 2 both arms up."""
    pose = ("stand", "wave", "free")[k % 3]
    return ([(0, _rect(58, 74, 26, 16)), (0, _rect(47, 63, 26, 16))] + _man(pose, 0.56, 26, 4, mirror=False, role=1) +
            _man(pose, 0.84, -52, -14, mirror=False))


def salon_wall(k: int = 0) -> list:
    """A whole wall of frames, every one empty; the camera moves along on each step."""
    rows = (((-66, 40, 26, 44), (-4, 54, 28, 30), (62, 36, 28, 48), (-60, -52, 32, 26), (6, -36, 26, 46), (68, -58, 24, 28)),
            ((-70, 52, 24, 30), (-10, 36, 26, 48), (58, 54, 32, 28), (-66, -34, 28, 46), (0, -58, 30, 26), (64, -34, 26, 46)))[k % 2]
    return [(i % 2, _rect(w, h, x, y)) for i, (x, y, w, h) in enumerate(rows)]


def portrait_bust(k: int = 0) -> list:
    """An oval portrait: 0 a gentleman in a bow tie, 1 a lady with long hair, 2 a singer with cropped curls, 3 only the oval."""
    k %= 4
    out = [(0, _arc(0, 0, 76, 97, 90, 450, 14)), (0, _arc(0, 0, 64, 85, 90, 450, 14))]
    if k == 3:
        return out
    face, shoulders = (2, _arc(0, 24, 21, 27, 270, 630, 8)), (2, [[-46, -58], [-36, -26], [-10, -16], [10, -16], [36, -26], [46, -58]])
    extra = ([(2, [[0, -24], [-16, -14], [-16, -34], [16, -14], [16, -34], [0, -24]])],
             [(2, [[-22, -14], [-32, 10], [-30, 46], [0, 62], [30, 46], [32, 10], [22, -14]])],
             [(2, [[-24, 34], [-28, 50], [-14, 56], [-8, 64], [8, 64], [14, 56], [28, 50], [24, 34]]), (2, _arc(-23, 4, 4, 5, 90, 450, 4)), (2, _arc(23, 4, 4, 5, 90, 450, 4))])[k]
    return out + [face, shoulders] + extra


def spot_the_difference(k: int = 0) -> list:
    """Two portraits side by side, the same but for one thing: a wink, a hat, a frown."""
    k %= 3

    def head(x: float, odd: bool) -> list:
        eye = (2, [[x + 8, 14], [x + 18, 14]]) if odd and k == 0 else (2, _arc(x + 12, 14, 4, 5, 90, 450, 4))
        mouth = _arc(x, -26, 14, 10, 20, 160, 3) if odd and k == 2 else _arc(x, -10, 15, 11, 200, 340, 3)
        hat = [(1, [[x - 34, 40], [x - 18, 40], [x - 14, 62], [x + 14, 62], [x + 18, 40], [x + 34, 40]])] if odd and k == 1 else []
        return [(0, _rect(44, 74, x)), (2, _arc(x, 2, 29, 38, 90, 450, 8)), (2, _arc(x - 12, 14, 4, 5, 90, 450, 4)), eye, (2, mouth)] + hat
    return head(-52, False) + head(52, True)


def lifebuoy(k: int = 0) -> list:
    """A lifebelt: 0 on its line, 1 thrown, turned a little."""
    ring = [(0, _arc(0, 0, 62, 62, 90, 450, 14)), (0, _arc(0, 0, 32, 32, 90, 450, 10))]
    bands = [(1, [[32 * math.cos(a), 32 * math.sin(a)], [62 * math.cos(a), 62 * math.sin(a)]]) for d in (30, 60, 120, 150, 210, 240, 300, 330) for a in [math.radians(d)]]
    return _all(ring + bands, turn=(0, 22)[k % 2], dy=-26) + [(1, [[0, 36], [(-14, 16)[k % 2], 56], [(10, -20)[k % 2], 76], [0, 98]])]


def umbrella(k: int = 0) -> list:
    """An umbrella: 0 open, 1 open with the rain coming down round it."""
    dome = [(0, _arc(0, 0, 84, 74, 180, 0, 8)), (1, [[-84, 0], [-70, 10], [-56, 0], [-42, 10], [-28, 0], [0, 12], [28, 0], [42, 10], [56, 0], [70, 10], [84, 0]]),
            (0, [[0, 86], [0, -70], [8, -84], [22, -82], [26, -70]]), (1, [[-28, 0], [0, 74], [28, 0]])]
    rain = [(2, [[x, y], [x - 8, y - 26]]) for x, y in ((-94, 78), (-66, 98), (72, 98), (98, 74), (-80, -26), (-52, -56), (58, -30), (88, -58))]
    return _all(dome, scale=(1, 0.86)[k % 2], dy=(0, -8)[k % 2]) + (rain if k % 2 else [])


def pram(k: int = 0) -> list:
    """A pram, rocking."""
    parts = [(0, [[-70, 14], [58, 14], [44, -24], [18, -40], [-34, -40], [-60, -20], [-70, 14]]), (0, [[-4, 14], *_arc(-4, 14, 66, 66, 90, 180, 5), [-70, 14]]),
             (1, [[-4, 14], [-52, 60]]), (0, [[58, 14], [84, 50], [98, 50]]), (1, _arc(-38, -58, 20, 20, 90, 450, 8)), (1, _arc(28, -58, 20, 20, 90, 450, 8))]
    return _all(parts, turn=(-5, 6)[k % 2])


def crystal_ball(k: int = 0) -> list:
    """A crystal ball on its stand: 0 clouded, 1 a small star in it."""
    ball = [(0, _arc(0, 20, 68, 68, 90, 450, 14)), (0, [[-42, -36], [-62, -80], [62, -80], [42, -36]]), (0, [[-46, -50], [46, -50]])]
    inside = [(1, [[-44, 6], [-24, 20], [-4, 6], [18, 20], [42, 4]]), (1, [[-28, 38], [-8, 48], [14, 36]])] if not k % 2 else \
        [(1, [[(30 if i % 2 == 0 else 12) * math.cos(math.radians(90 + 36 * i)), 22 + (30 if i % 2 == 0 else 12) * math.sin(math.radians(90 + 36 * i))] for i in range(11)])]
    return ball + inside


def turned_pockets(k: int = 0) -> list:
    """Trousers with both pockets pulled inside out: nothing in them. A moth gets away on the second step."""
    legs = [(0, [[-40, 84], [40, 84], [52, -90], [14, -90], [0, 24], [-14, -90], [-52, -90], [-40, 84]]), (0, [[-41, 68], [41, 68]])]
    out = legs + [(1, [[s * 42, 58], [s * 74, 44], [s * 84, 12], [s * 60, 10], [s * 45, 36]]) for s in (-1, 1)]
    return out + ([(1, [[82, 62], [66, 82], [82, 74], [98, 82], [82, 62]])] if k % 2 else [])


def siren(k: int = 0) -> list:
    """An emergency light on its base: the beam swings from one side to the other."""
    s = (1, -1)[k % 2]
    return [(0, [[-46, -36], [-46, 10], *_arc(0, 10, 46, 46, 180, 0, 7)[1:], [46, -36]]), (0, _rect(66, 14, 0, -52)),
            (1, [[s * 6, -4], [s * 98, 34]]), (1, [[s * 6, 6], [s * 86, 76]]), (1, [[s * 2, 14], [s * 44, 98]]), (1, [[-s * 58, 20], [-s * 88, 30]]),
            (0, _arc(0, 0, 12, 16, 90, 450, 6))]


def toothbrushes(k: int = 0) -> list:
    """Two toothbrushes in one glass, leaning apart, then together."""
    a = (16, 7)[k % 2]
    brush = lambda role, turn, dx: _all([(role, [[-4, -84], [-4, 90], [4, 90], [4, -84]]), (1, [[4, 88], [20, 88], [20, 56], [4, 56]]), (1, [[4, 72], [20, 72]])], turn=turn, dx=dx, dy=8)
    return [(0, [[-50, 0], [-40, -92], [40, -92], [50, 0], [-50, 0]]), (0, [[-46, -36], [46, -36]])] + \
        [(2 if i else 1, s) for i, t, dx in ((0, a, -14), (1, -a, 14)) for _, s in brush(0, t, dx)]


def hillside_sign(k: int = 0) -> list:
    """A row of blank white boards standing on a hill, a searchlight behind them on the second step."""
    hill = lambda x: -30 + 34 * math.cos(x / 100 * 1.5)
    boards = [(1, _rect(8, 13, x, hill(x) + 20 + (3 if i % 2 else 0))) for i, x in enumerate(range(-80, 81, 20))]
    beams = [(2, [[-60, 40], [-96, 98]]), (2, [[60, 40], [96, 98]])] if k % 2 else []
    return [(0, [[x, hill(x)] for x in range(-100, 101, 25)]), (0, [[-100, -70], [-40, -46], [20, -74], [100, -48]])] + boards + beams


def birdcage(k: int = 0) -> list:
    """A birdcage: 0 the bird on its perch, 1 the door open and the bird away."""
    cage = [(0, [[-52, -78], [-52, 14], *_arc(0, 14, 52, 58, 180, 0, 8)[1:], [52, -78], [-52, -78]]), (0, [[-26, -78], [-26, 62]]), (0, [[26, -78], [26, 62]]), (0, _arc(0, 84, 9, 11, 270, 630, 6))]
    bird = [(2, [[-24, -4], [-6, 6], [6, 22], [18, 22], [28, 14], [16, 10], [10, -10], [-10, -14], [-24, -4]])]
    if k % 2:
        return _all(cage, scale=0.86, dx=-34, dy=-10) + [(1, [[11, -50], [36, -40], [36, 0], [11, -10]])] + _all(bird, scale=1.5, dx=54, dy=56)
    return cage + bird + [(1, [[-26, -18], [26, -18]])]


def lectern(k: int = 0) -> list:
    """A lectern with two microphones: 0 a speaker behind it, 1 nobody there."""
    desk = [(0, [[-46, 0], [46, 0], [36, -20], [28, -92], [-28, -92], [-36, -20], [-46, 0]]), (0, [[-36, -20], [36, -20]]),
            (1, [[-12, 0], [-22, 24], [-14, 32]]), (1, [[12, 0], [22, 24], [14, 32]]), (1, _arc(0, -54, 14, 14, 90, 450, 8))]
    who = [(2, _arc(0, 74, 17, 21, 270, 630, 8)), (2, [[-46, 6], [-42, 34], [-12, 46], [12, 46], [42, 34], [46, 6]]), (2, [[0, 46], [-5, 28], [0, 14], [5, 28], [0, 46]])]
    return desk + ([] if k % 2 else who)


def ten_gallon(k: int = 0) -> list:
    """A wide-brimmed hat, tipped on the second step."""
    return _all([(0, [[-96, 4], [-70, -24], [0, -36], [70, -24], [96, 4], [62, -6], [48, -8], [36, 58], [16, 66], [0, 54], [-16, 66], [-36, 58], [-48, -8], [-62, -6], [-96, 4]]),
                 (1, [[-46, 6], [0, -4], [46, 6]]), (1, [[-48, -8], [0, -18], [48, -8]])], turn=(0, 16)[k % 2], dy=-8)


def jester_cap(k: int = 0) -> list:
    """A jester: a grin under a cap with three horns; the bells swing."""
    s = (0, 9)[k % 2]
    bell = lambda x, y: (1, _arc(x, y, 8, 8, 90, 450, 5))
    cap = [[-42, -22], [-62, 14], [-90, -14 + s], [-94, 28], [-64, 52], [-26, 32], [-16, 66], [26, 86 - s], [18, 60], [26, 32], [64, 52], [94, 28], [90, -14 - s], [62, 14], [42, -22], [-42, -22]]
    return [(0, cap), bell(-90, -24 + s), bell(90, -24 - s), bell(33, 90 - s), (2, [[-40, -22], [-36, -62], [-14, -92], [14, -92], [36, -62], [40, -22]]),
            (2, [[-22, -36], [-10, -36]]), (2, [[10, -36], [22, -36]]), (2, [[-20, -58], [-10, -72], [10, -72], [20, -58]])]


def helicopter(k: int = 0) -> list:
    """A little helicopter, its rotor a half turn on at each step."""
    r = (92, 44)[k % 2]
    return [(0, [[-14, 40], [-52, 26], [-66, 0], [-54, -26], [-14, -34], [22, -26], [34, -2], [92, 12], [92, 26], [30, 24], [14, 40], [-14, 40]]), (1, [[-58, 14], [-26, 14], [-20, -12], [-64, -10]]),
            (0, [[-52, -58], [24, -58]]), (0, [[-32, -58], [-28, -32]]), (0, [[6, -58], [2, -30]]), (0, [[0, 40], [0, 58]]), (1, [[-r, 60], [r, 56]]),
            (1, [[92 - 14 * (k % 2), 4], [92 + 6 * (k % 2), 40]])]


def low_water(k: int = 0) -> list:
    """Looking for deep water and never finding it: 0 wading, up to the ankles; 1 a big fish that sticks out of it;
    2 a rowing boat, aground; 3 a diver who has seen the ruler."""
    k %= 4
    water = [(0, [[-98 + 14 * i, -62 + (6 if i % 2 else -4)] for i in range(15)]), (1, [[-98, -84], [98, -84]])]
    if k == 0:
        return water + _man("offer", 0.78, 0, 2)
    if k == 1:
        return water + [(2, [[-78, -40], [-46, -10], [0, 4], [40, -14], [66, -34], [92, 0], [92, -62], [66, -40], [30, -60]]), (2, _arc(-48, -28, 4, 4, 90, 450, 4)), (2, [[-16, 2], [4, 34], [18, -4]])]
    if k == 2:
        return water + [(2, [[-66, -20], [66, -20], [48, -58], [-48, -58], [-66, -20]]), (2, [[-30, 4], [-62, -78]]), *_man("slump", 0.5, 22, 24)]
    return water + _all([(2, s) for _, s in illustrate.figure("reach")], scale=0.62, dx=-34, dy=22) + \
        [(1, [[-98, -38], [-14, -38]]), (1, [[-80, -38], [-80, -84]]), (1, [[54, -84], [54, 60], [76, 60], [76, -84]]), *[(1, [[54, y], [66, y]]) for y in (-40, -10, 20, 45)]]


MINE = {
    "gilt_frame": icons.Icon(gilt_frame, 6, {11: 80}, "an empty picture frame: bare, double, mitred, carved, crooked, lit"),
    "walkout": icons.Icon(walkout, 4, {11: 80}, "a portrait steps out of its frame and leaves"),
    "looking_glass": icons.Icon(looking_glass, 3, {11: 60}, "the last frame is a mirror"),
    "salon_wall": icons.Icon(salon_wall, 2, {11: 80}, "a wall of empty frames"),
    "portrait_bust": icons.Icon(portrait_bust, 4, {11: 70}, "an oval portrait, then only the oval"),
    "spot_the_difference": icons.Icon(spot_the_difference, 3, {11: 60}, "two portraits, one thing different"),
    "lifebuoy": icons.Icon(lifebuoy, 2, {11: 90}, "a lifebelt on its line, swinging"),
    "umbrella": icons.Icon(umbrella, 2, {11: 80}, "an umbrella, then rain round it"),
    "pram": icons.Icon(pram, 2, {11: 70}, "a pram, rocking"),
    "crystal_ball": icons.Icon(crystal_ball, 2, {11: 90}, "a crystal ball clearing"),
    "turned_pockets": icons.Icon(turned_pockets, 2, {11: 70}, "empty pockets"),
    "siren": icons.Icon(siren, 2, {11: 110}, "an emergency light sweeping"),
    "toothbrushes": icons.Icon(toothbrushes, 2, {11: 60}, "two toothbrushes in a glass"),
    "hillside_sign": icons.Icon(hillside_sign, 2, {11: 60}, "blank boards on a hill"),
    "birdcage": icons.Icon(birdcage, 2, {11: 70}, "a caged bird, then an open door"),
    "lectern": icons.Icon(lectern, 2, {11: 50}, "a speaker at a lectern, then nobody"),
    "ten_gallon": icons.Icon(ten_gallon, 2, {11: 70}, "a wide hat, tipped"),
    "jester_cap": icons.Icon(jester_cap, 2, {11: 100}, "a jester's cap, bells swinging"),
    "helicopter": icons.Icon(helicopter, 2, {11: 90}, "a helicopter, rotor turning"),
    "low_water": icons.Icon(low_water, 4, {11: 90}, "four goes at deep water, none past the ankle"),
}
icons.add(MINE, {"gilt_frame": (2, {"story"}), "walkout": (3, {"people", "story"}), "looking_glass": (2, {"people", "story"}), "salon_wall": (2, {"place", "story"}),
                 "portrait_bust": (2, {"people"}), "spot_the_difference": (3, {"people", "playful"}), "lifebuoy": (3, {"story"}), "umbrella": (2, {"playful"}),
                 "pram": (2, {"people"}), "crystal_ball": (2, {"playful"}), "turned_pockets": (2, {"playful"}), "siren": (4, {"peak"}), "toothbrushes": (2, {"love"}),
                 "hillside_sign": (2, {"place"}), "birdcage": (2, {"story"}), "lectern": (2, {"people"}), "ten_gallon": (2, {"playful"}),
                 "jester_cap": (3, {"playful"}), "helicopter": (3, {"travel"}), "low_water": (2, {"playful", "calm"})})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "No Role Modelz"
ARTIST = "J. Cole"
AUDIO = "music/no-role-modelz.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "no-role-modelz-lyrics.txt"
DURATION = 292.799
BPM = 100.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.007
G = m.Grid(BPM)

SECTIONS = [(0, "the gallery at night: haze"), (8, "verse 1: the first portraits"), (16, "hook 1: one finger"), (20, "hook 1: no rescue"),
            (24, "verse 2: the search"), (32, "verse 2: the siren"), (40, "hook 2: one finger"), (44, "hook 2: no rescue"), (48, "verse 3: love, in red"),
            (60, "hook 3: one finger"), (64, "hook 3: no rescue"), (68, "the speech"), (74, "the bridge: fooled"), (82, "verse 4: too late"),
            (90, "low water"), (98, "no rescue: RAINBOW"), (106, "the empty gallery"), (110, "the mirror"), (113, "the credits")]
DROPS = (16, 40, 60, 74, 90, 98)             # bars the full drums come in on, each after a hole in the beat (98: after a riser)
PEAK, PEAK_END = 98, 106                     # the only bars the rainbow is allowed in
BLACKOUT = 0.98                              # seconds of dark before a drop: what a list needs after it, and a tenth
END = 117                                    # the loop is all but gone
HAZE_DROPS = tuple(n for r in [random.Random("no-role-modelz")] for n in DROPS if r.random() < 1 / 3)
BUILTINS = {61: "prog:animation_a:35", 101: "prog:animation_b:2"}      # a palm beach; somebody dancing: two bars each
# The least a picture sways (cnf 11), from a bar on: how hard the room shakes.
SWAY_FROM = ((0, 60), (8, 90), (16, 140), (24, 110), (32, 125), (40, 150), (48, 125), (60, 160), (68, 60), (74, 160), (82, 110), (90, 145), (98, 190), (106, 70))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the voice: where each line of the page starts, as (bar, beat) ------------------------------------------------

def _hook(n: int) -> list:
    return [(n, .65), (n + 1, .65), (n + 2, .6), (n + 3, .65)]


def _rescues(first: int, end: int) -> list:
    """Two lines a bar: the first starts just before the bar line, its answer at beat 1.65."""
    return [at for n in range(first, end) for at in ((n - 1, 3.6), (n, 1.65))]


ONSETS = [(7, 3.05), (9, 3.05), (10, 2.3), (11, 2.0), (13, 3.0), (14, 3.0), (15, 2.6), *_hook(16), *_rescues(20, 24),
          (24, .3), (25, .4), (25, 3.1), (26, 1.3), (26, 3.85), (27, 3.15), (28, 3.1), (29, 2.1), (29, 3.9), (30, 3.4), (31, 3.3), (33, 1.5), (33, 3.55),
          (34, 3.75), (35, 3.5), (36, 3.85), (37, 3.1), (38, 3.1), (39, 3.0), *_hook(40), *_rescues(44, 48),
          (47, 3.6), (49, .85), (49, 3.8), (50, 3.35), (51, 3.6), (53, 1.1), (53, 3.6), (55, 0), (56, .2), (57, .55), (58, .1), (58, 3.1), (59, 3.2),
          *_hook(60), *_rescues(64, 68), (68, .35), (68, 3.9), (69, 2.6), (70, 3.6), (72, .4), (73, 1.75), (73, 2.1),
          *[(n, .1) for n in range(74, 82)], (81, 3.4), (82, 3.4), (83, 3.3), (84, 3.35), (85, 3.4), (86, 3.4), (87, 3.3), (88, 3.5),
          (89, 3.8), (91, 3.8), (94, 0), (95, 3.7), *_rescues(98, 106)]

# The only words of the page that may be shown: (its line, its place in the line, sha-256). Anything else fails closed.
WORDS = {"a": (1, 3, "88a1881f0025"), "b": (22, 1, "c064fbca9d9d"), "c": (33, -2, "d7d5dcc36942"), "d": (50, 3, "aa33996d60e8"), "e": (90, 2, "d5259acec0d8"),
         "f": (94, 2, "d5259acec0d8"), "g": (98, 1, "91d80a4942da"), "h": (105, -1, "d81c55f49c5b"), "i": (97, -1, "63f75c890b05")}
OWN_WORDS = ("NO ROLE MODELZ", "J. COLE")


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot for each line of the page, at the beat it is sung on. The page has no section headers: its first line is
    its title, and the rest are dealt out in order."""
    rows = [Slot(n + b / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, b) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and lines[0].casefold() == f"{ARTIST} - {TITLE}".casefold():
        lines = lines[1:]
    for slot, text in zip(rows, lines):
        slot.text, slot.yours = text, bool(text)
    return rows, [f"expected {len(rows)} lines, found {len(lines)}"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:9} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def token(rows: list[Slot], key: str) -> str | None:
    """One of WORDS in capitals, if the page has exactly that word in that place."""
    line, place, digest = WORDS[key]
    words = re.findall("[a-z0-9]+", (rows[line].text or "").lower())
    if -len(words) <= place < len(words) and hashlib.sha256(words[place].encode()).hexdigest()[:12] == digest:
        return words[place].upper()
    return None


# --- mouldings and this song's own beams ----------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
SHAPES = ("portrait", "oval", "landscape", "arch", "octagon")      # the frames take turns, as in any gallery
INSIDE = {"portrait": 185, "oval": 172, "landscape": 165, "arch": 180, "octagon": 180}      # half the height of what hangs in them


def moulding(shape: str, color: str, room: int, k: int = 0) -> list[list[int]]:
    """A gilt frame round a picture, as rich as there is room for: double, single, or none."""
    def ring(f: float) -> list:
        if shape == "oval":
            return _arc(0, 0, 268 * f, 322 * f, 90, 450, 14)
        if shape == "octagon":
            return _arc(0, 0, 322 * f, 322 * f, 112.5, 472.5, 8)
        if shape == "arch":
            w, h = 240 * f, 318 * f
            return [[-w, -h], [-w, h - 150 * f], *_arc(0, h - 150 * f, w, 150 * f, 180, 0, 6)[1:], [w, -h], [-w, -h]]
        return _rect(*{"landscape": (322 * f, 232 * f), "plate": (324 * f, 318 * f)}.get(shape, (238 * f, 318 * f)))
    for rings in ((1, .9), (1,)):
        pts = icons.render([(0, ring(f)) for f in rings], (color,), 100)
        if len(pts) <= room:
            return pts
    return []


def enfilade(a, b, k=0):
    """Walking through a gallery: one frame after another rushes up and past, each a little crooked."""
    return [m.spec(m.BOX, size=(200, 130, 60, 0)[i % 4], rotate=32 + (0, 3, -3, 5)[(i + k) % 4], color=(a, b)[i // 4 % 2], zoom=(190, 0)[k % 2]) for i in range(8)]


def crooked(a, b, k=0):
    """One big frame knocked from side to side on its nail."""
    return [m.spec(m.BOX, rotate=32 + (5, -5, 9, -9)[(i + k) % 4], color=(a, b)[i % 4 == 0], size=(0, 24)[i % 2]) for i in range(8)]


def joiner(a, b, k=0):
    """A frame put together: its uprights, its rails, the whole, and the corners kicked out."""
    order = (m.SIDES, m.RAILS, m.BOX, m.DIAMOND)
    return [m.spec(order[(i + k) % 4], rotate=64, color=(a, b)[i % 4 == 2], size=(0, 0, 0, 40)[(i + k) % 4], hmove=(0, 190)[i // 4 % 2]) for i in range(8)]


def salon(a, b, k=0):
    """Small frames drifting about the room, a different one each beat."""
    return [m.spec((m.BOX, m.OCTAGON, m.DIAMOND, m.BOX)[(i + k) % 4], size=(120, 90, 140, 60)[i % 4], color=(a, b)[i % 2], hmove=(200, 0)[i % 2], vmove=(0, 205)[i % 2],
                   rotate=64) for i in range(8)]


FRAMES = {f.__name__: f for f in (enfilade, crooked, joiner, salon)}


# --- the score ------------------------------------------------------------------------------------------------------

def P(name: str, k: int = 0, colors: tuple = ("white", "yellow"), size: float = 235, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed, self.hung = rows, [], 0

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, row: int | None = None, text: str | None = None, least: float = 0.82, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is. row: the line of the page it belongs to."""
        at = bar(n, beat)
        if 0 < move.get(11, 0) and text is None:
            move = {**move, 11: max(move[11], next(w for first, w in reversed(SWAY_FROM) if n >= first))}
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, role=None if row is None else f"line {row}", row=row, **tags)

    def hang(self, n: float, beat: float, name: str, k: int, colors: tuple, row: int | None = None, note: str = "", shape: str | None = None, word: str | None = None,
             move: dict | None = None, light: list | None = None, **how) -> show.Cue | None:
        """One picture in a gilt frame: colors = (the frame, the detail, the living). word: a key of WORDS, set under the picture
        when the page has it."""
        frame, detail, living = colors
        room = min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET)
        inks = colors if name in MINE else (living, detail)
        label = note or icons.ICONS[name].note
        said = token(self.rows, word) if word else None
        if said:
            small = P(name, k, inks, 125, y=165, **how)
            spare = min(110, room - len(small) - 5)
            if m.readable(said, "Futural", spare):
                letters = m.lettering(said, "Times Roman", "white", 155, y=-150, budget=spare, width=270)
                return self.pic(n, beat, label + ", and the line's word", small + letters + moulding("plate", frame, room - len(small) - len(letters)), {11: 50}, row, said,
                                look=f"icon:{name}")
            self.missed.append(f"{where(bar(n, beat))} beat {beat}: no room for the line's word ({spare} points)")
        shape = shape or SHAPES[self.hung % len(SHAPES)]
        turn = self.hung % 2
        self.hung += 1
        pts = P(name, k, inks, INSIDE[shape], **how)
        pts += light if light and len(pts) + len(light) <= room else moulding(shape, frame, room - len(pts), k)
        return self.pic(n, beat, f"{label} ({shape} frame)", pts, move or ({8: 140 + 6 * (self.hung % 5)} if turn else {11: 60}), row, look=f"icon:{name}")

    def loose(self, n: float, beat: float, name: str, k: int, colors: tuple, row: int | None = None, note: str = "", size: float = 285, move: dict | None = None,
              light: list | None = None, **how) -> show.Cue | None:
        """A picture too big for any frame: colors = (the thing, its detail, the living)."""
        pts = P(name, k, colors if name in MINE else (colors[2], colors[1]), size, **how)
        if light and len(pts) + len(light) <= min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET):
            pts = pts + light
        return self.pic(n, beat, note or icons.ICONS[name].note, pts, move or {11: 80}, row, look=f"icon:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        """A Program list on bar n + beat. One that is too long to send in time keeps its first six steps, or four."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.105
            if last is None or at - need >= last.at - 1e-6:
                return self._add(cue, scenes=scenes, look=look)
            if raw or len(specs) <= 4:
                self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
                return None
            specs = specs[:len(specs) - 2]

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern (the kit's, or this song's FRAMES), its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        if name in FRAMES:
            specs = FRAMES[name](ca, cb, k)
        else:
            fn, k = m.PATTERNS[name], k % 4
            specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "strobe":
            specs = m.strobe(specs)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        if name == "burst":
            return self.specs(n, beat, "beams: a starburst, a colour a step", specs[:steps], beats, look="beam:burst")
        return self.specs(n, beat, f"{a} and {b} beams: {name}" if wrap != "rainbow" else f"beams in every colour: {name}", specs[:steps], beats, look=f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple, beats: float = 4, move: dict | None = None, row: int | None = None) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, library.get(name).note, [], look=name, raw=step.scenes)
        motion_ = move or {i: v for i, v in (step.motion or {}).items() if i != 5} or {8: 150}
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[name.split(":")[0]]
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        return self.pic(n, beat, f"{note}: {name.split(':')[1].replace('_', ' ')}", points, motion_, row, look=name)

    def hit(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The dark, then one bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="hit")


NIGHT = ("yellow", "blue", "white")          # the gallery: gilt, the wall at night, the living
DAWN = ("yellow", "cyan", "white")
EMBER = ("yellow", "red", "white")
LOVE = ("red", "yellow", "white")
STAGE = ("blue", "red", "white")
MOTLEY = ("purple", "yellow", "white")
COLD = ("blue", "purple", "white")
SEA = ("cyan", "blue", "white")


def rain(color: str, k: int = 0) -> list:
    """Rain either side of a picture: slanted streaks that jump down the wall on the next step."""
    y = (330, 190)[k % 2]
    return m.segs([((sx - 24, y - d), (sx + 24, y - d - 170)) for sx, d in ((-300, 0), (-262, 230), (268, 60), (306, 290))], color)


def dancing(k: int, colors: tuple, size: float = 235, wet: bool = True) -> list:
    """She dances, out of any frame; in the rain, if it is raining."""
    body = icons.render(_lady(("dance1", "dance2", "free", "twirl")[k % 4], role=0), (colors[2],), size)
    return body + (rain(colors[1], k) if wet else [])


def _intro(s: Score) -> None:
    """Bars 0-7: haze only. Somebody walks through the gallery with a torch: one sheet, then the frames of it, taking shape."""
    y, b = NIGHT[:2]
    s.dark(-1.2, "dark")
    s.beam(0, 0, "beam", b, y)
    s.lib(1, 0, "haze:light_sheet_sweep", (b, y))
    s.lib(2, 0, "haze:searchlights", (y, b))
    s.beam(3, 0, "liquid", b, y, 0)
    s.lib(3, 2, "haze:ceiling_and_floor", (y, b), move={11: 120})
    s.lib(4, 0, "haze:gateway", (y, b))
    s.beam(4, 2, "twin", b, y, 1)
    s.lib(5, 0, "haze:scanning_wall", (b, y))
    s.beam(5, 2, "joiner", y, b, 0, 2)
    s.lib(6, 0, "haze:portal", (y, b))
    s.beam(6, 2, "enfilade", y, b, 0, 2)
    s.beam(7, 0, "enfilade", y, b, 1, 3)


def _verse_one(s: Score) -> None:
    c, y, b = NIGHT, "yellow", "blue"
    s.hang(7, 3.1, "gilt_frame", 5, c, 0, "a light over a frame with nobody in it", light=[])
    s.hang(8, 1.3, "candle", 0, c, 0, "a candle", "arch")
    s.hang(8, 3.0, "candle", 1, c, 0, "its flame leans", "arch")
    s.beam(9, 1, "beam", y, b, 1)
    s.hang(10, .2, "parent_and_child", 0, c, 1, "one tall, one small, hand in hand", word="a")
    s.hang(10, 3.4, "pram", 0, c, 2, "a pram", "octagon")
    s.hang(11, 1.2, "parent_and_child", 2, c, 2, "the small one, grown", "landscape")
    s.hang(12, .1, "crystal_ball", 0, c, 3, "a crystal ball, clouded", "portrait")
    s.hang(12, 2.5, "crystal_ball", 1, c, 3, "it clears: a star", "portrait")
    s.pic(13, 1, "the A-Knot, hung in the gallery", brand.knot("white", size=300, budget=62) + moulding("oval", y, 30), {8: 146}, look="logo:gilt")
    s.hang(13, 3.2, "ear", 1, c, 4, "an ear", "octagon")
    s.hang(14, 1.3, "turned_pockets", 1, c, 4, "empty pockets, and a moth", "portrait")
    s.hang(14, 2.9, "people", 1, c, 5, "three of them, one waving", "landscape")
    s.hang(15, .9, "cloud_house", 1, c, 5, "a house on a cloud", "octagon")


def _one_time(s: Score, n: int, go: int) -> None:
    """Four bars after a drop: the frame again, richer each time (THE MOTIF); one finger; palms; two portraits to tell apart; the A-Knot."""
    c = (DAWN, EMBER, ("white", "red", "yellow"))[go]
    y, r = c[0], c[1]
    first = 7 + 31 * go if go < 2 else 63
    color = (m.WHITE, m.GOLD, m.RED)[go]
    s.hit(n, m.BOX, "lines", color, f"DROP: one frame of light, spinning ({go + 1})", rotate=(165, 190, 215)[go], zoom=(150, 175, 200)[go])
    s.pic(n, 1.1, "one finger up", P("fingers", 0, (c[2], c[1]), 250), {11: 60}, first, look="icon:fingers")
    crest = P("gilt_frame", go + 1, c, 325)
    s.pic(n, 3, f"THE FRAME, {('double', 'mitred', 'carved')[go]}, rays round it, and a palm in it", crest + P("palm", go % 2, (c[2], c[1]), 150, y=-20) +
          m.rays_round(6 + 2 * go, y, 262, 330), {8: 150 + 6 * go}, first, look="motif", motif=go + 1)
    if go == 2:
        s.lib(61, .65, BUILTINS[61], (y, r), 8)
    else:
        s.hang(n + 1, .9, "palm", 1, c, first + 1, "another palm", "arch")
        if n in HAZE_DROPS:
            s.lib(n + 1, 2.65, "haze:scissor_planes", (y, r))
        else:
            s.beam(n + 1, 2.65, ("crooked", "scissor")[go], y, r, go, 2)
        s.loose(n + 2, .65, "spot_the_difference", go, c, first + 2, "two portraits, the same but for one thing", 325, {11: 60})
        s.hang(n + 2, 3.1, "magnifier", go, c, first + 2, "a magnifying glass over them", "oval")
    s.lib(n + 3, .8, ("logo:knot_viewfinder", "logo:knot_diamond", "logo:knot_badge")[go], ("white", y, r), row=first + 3, move=({8: 150}, {7: 150, 8: 170}, {8: 176})[go])
    s.beam(n + 3, 2.6, ("joiner", "enfilade", "cross_click")[go], y, r, 1, 1.4)


def _no_rescue(s: Score, n: int, first: int, c: tuple, pairs: list, start: int = 0) -> None:
    """A bar to a pair of lines: help arrives on the bar line, and she turns it down on beat 2."""
    lights = (m.posts((-325, 325), c[1]), m.sheets((-328, 328), c[0]))
    for i, (offer, reply) in enumerate(pairs):
        for beat, (name, k, note), row in ((.1, offer, first + 2 * i), (2.1, reply, first + 2 * i + 1)):
            move = ({11: 100}, {8: 164}, {11: 120}, {8: 172})[(2 * i + (beat > 1)) % 4]
            if name == "dancing":
                s.pic(n + i, beat, note, dancing(k, c), {11: 120}, row, look="icon:walkout")
            elif name in ("walkout", "caped_hero", "birds", "lifebuoy"):
                s.loose(n + i, beat, name, k, c, row, note, 290, move, light=lights[i % 2])
            else:
                s.hang(n + i, beat, name, k, c, row, note, move=move)


def _verse_two(s: Score) -> None:
    c, y, b = NIGHT, "yellow", "blue"
    s.pic(24, 1.1, "THE TITLE on a brass plate (Futural)", m.stacked(["NO ROLE", "MODELZ"], "Futural", "white", 138, scale=.86) + icons.render([(0, _rect(334, 210)), (0, _rect(318, 194))], (y,), 100),
          {11: 50}, 19, "NO ROLE MODELZ", look="title")
    s.hang(24, 3.4, "pin", 0, c, 19, "a map pin", "octagon")
    s.loose(25, 1.0, "salon_wall", 0, (y, b, "white"), 20, "a wall of frames, every one empty")
    s.hang(25, 3.1, "magnifier", 0, c, 21, "searching", "oval", move={9: 140})
    s.hang(26, 1.5, "thinking_head", 1, c, 22, "a head, going round in circles", word="b")
    s.loose(26, 3.3, "gilt_frame", 4, c, 22, "a crooked frame, nothing in it")
    s.beam(27, 1.05, "crooked", y, b, 0, 2)
    s.hang(27, 2.6, "footsteps", 2, c, 23, "two feet, up", "landscape")
    s.hang(28, .3, "crown", 1, c, 24, "a crown, tipped", "octagon")
    s.hang(28, 2.1, "praying", 1, c, 24, "two hands pressed together", "arch")
    s.hang(29, .1, "telephone", 1, c, 25, "a telephone rings", "landscape")
    s.hang(29, 2.4, "bubble", 1, c, 26, "two speech bubbles", "octagon")
    s.hang(30, .9, "suitcase", 1, c, 27, "a suitcase, picked up", "portrait")
    s.hang(30, 2.5, "house", 1, c, 27, "a house with its light on", "arch")
    s.hang(31, .4, "telephone", 3, c, 28, "the receiver, down", "landscape")
    s.dark(bar(31, 1.9), "the drums stop: dark")
    s.specs(32, 0, "a siren: red and blue, round and round", [m.spec((m.WEDGES, m.FAN5)[i % 2], color=(m.RED, m.BLUE)[i // 2 % 2], rotate=(64 - 8 * i) % 65, hmove=(0, 200)[i // 4 % 2])
                                                             for i in range(8)], 2, look="beam:siren")
    s.loose(32, 1.8, "siren", 0, ("white", "red", "blue"), 29, "an emergency light")
    s.loose(32, 3.1, "siren", 1, ("white", "blue", "red"), 29, "its beam swings over")
    s.beam(33, .85, "fan_scan", "red", b, 0, 2)
    s.hang(33, 2.4, "sunglasses", 1, c, 30, "sunglasses, and a glint", "landscape")
    s.hang(34, .4, "champagne", 1, c, 31, "a bottle, uncorked", "arch")
    s.hang(34, 1.9, "cash", 1, c, 31, "notes, fanned", "landscape")
    s.hang(35, .4, "shield", 0, c, 32, "a shield goes up", "octagon")
    s.hang(35, 2.3, "shield", 1, c, 32, "something bounces off it", "octagon")
    s.hang(36, .3, "wall_clock", 2, c, 33, "a clock", "octagon")
    s.hang(36, 2.8, "looking_glass", 0, c, 33, "somebody at a mirror: only a glimpse", word="c", light=[], move={11: 60})
    s.hang(37, 1.6, "theatre_marquee", 1, c, 34, "a small sign with the bulbs going", "landscape")
    s.beam(37, 3.4, "salon", y, b, 0, 2)
    s.hang(38, 1.0, "megaphone", 1, c, 35, "a megaphone", "portrait")
    s.pic(38, 2.8, "the megaphone, struck out", P("megaphone", 0, ("white", "blue"), 180) + m.segs([((-190, -190), (190, 190))], "yellow") + moulding("portrait", y, 10), {11: 60}, 35,
          look="icon:megaphone")
    s.hang(39, .5, "record", 1, c, 36, "a disc in a gilt frame", "portrait", move={8: 150})


def _verse_three(s: Score) -> None:
    c = LOVE
    s.hang(48, .3, "heart", 1, c, 50, "a heart", word="d")
    s.hang(48, 2.6, "portrait_bust", 1, ("yellow", "yellow", "white"), 50, "a lady in an oval frame", light=[], move={8: 150})
    s.hang(49, 1.2, "couple", 0, c, 51, "two people, hand in hand", "landscape")
    s.hang(49, 3.2, "rings", 1, c, 51, "two rings", "octagon")
    s.hang(50, 1.0, "toothbrushes", 0, c, 52, "two toothbrushes in one glass", "arch")
    s.hang(50, 2.8, "toothbrushes", 1, c, 52, "they lean in", "arch")
    s.hang(51, .8, "question", 1, c, 53, "a question mark", "oval", move={8: 160})
    s.hang(51, 2.6, "pram", 1, c, 53, "a pram, rocking", "octagon")
    s.beam(52, .6, "curtain", "red", "yellow", 0, 2)
    s.hang(52, 2.9, "television", 1, c, 54, "a television, all static", "landscape")
    s.hang(53, 1.2, "television", 3, c, 55, "the picture shrinks to a dot", "landscape")
    s.hang(53, 2.6, "balloon", 1, c, 55, "a balloon, let go", "portrait")
    s.loose(54, .4, "hillside_sign", 1, c, 56, "blank boards on a hill, searchlights behind")
    s.pic(54, 2.6, "five fingers, and one", P("hand", 0, ("white", "yellow"), 190, x=-130) + P("fingers", 0, ("white", "yellow"), 190, x=150), {11: 90}, 56, look="icon:hand")
    s.beam(55, .4, "weave", "red", "yellow", 1, 2)
    s.hang(55, 2.0, "door", 2, c, 57, "a door, wide open", "portrait")
    s.loose(55, 3.5, "repeat", 1, c, 57, "round it goes", move={6: 170})
    s.hang(56, 1.2, "scales", 1, c, 58, "scales, tipped", "octagon")
    s.loose(56, 2.7, "birds", 1, c, 58, "birds", 300)
    s.loose(57, .2, "birdcage", 0, ("yellow", "red", "white"), 58, "one of them in a cage")
    s.hang(57, 2.2, "microphone", 1, c, 59, "a microphone, tipped", "arch")
    s.loose(57, 3.7, "eyes", 1, c, 59, "a pair of eyes, looking sideways")
    s.hang(58, 1.4, "shirt", 0, c, 60, "a shirt", "octagon")
    s.hang(58, 2.9, "shirt", 1, c, 60, "the shirt, on somebody else", "portrait", move={8: 160})
    s.pic(59, 1.3, "an arrow brings the shirt back", P("shirt", 0, ("white", "yellow"), 160, x=110) + P("arrow", 0, ("red", "yellow"), 130, x=-170, mirror=True), {11: 90}, 61, look="icon:shirt")


def _speech(s: Score) -> None:
    """Bars 68-73: no drums; a man at a microphone loses his thread. Long holes, one thin beam in them."""
    c = STAGE
    s.loose(68, .5, "lectern", 0, c, 75, "a speaker at a lectern")
    s.loose(68, 2.5, "ten_gallon", 0, c, 75, "a wide-brimmed hat")
    s.loose(69, .7, "ten_gallon", 1, c, 76, "the hat, tipped")
    s.hang(69, 2.2, "thinking_head", 1, c, 76, "a head, going round in circles", "oval")
    s.hang(70, .3, "fingers", 0, c, 77, "one finger", "portrait")
    s.beam(70, 2.1, "beam", "blue", "white", 0)
    s.loose(70, 3.7, "arrow", 0, c, 78, "an arrow, pointing out", 240)
    s.hang(71, 1.3, "bubble", 0, c, 78, "a speech bubble with only dots in it", "landscape")
    s.beam(71, 3.0, "beam", "white", "blue", 1)
    s.loose(72, .6, "arrow", 1, c, 79, "the arrow again, bigger", 270)
    s.loose(72, 2.2, "lectern", 1, c, 79, "nobody at the lectern")
    s.loose(73, 1.5, "jester_cap", 0, c, 81, "a jester, grinning", 280)


def _fooled(s: Score) -> None:
    """Bars 74-81: the count goes up a finger a bar, twice; a peace sign is struck out; a helicopter brings the rain."""
    c, p, y = MOTLEY, "purple", "yellow"
    s.hit(74, m.DIAMOND, "lines", m.VIOLET, "DROP: harlequin: a violet diamond, spinning", rotate=200, zoom=190)
    for n, go in ((74, 0), (78, 1)):
        row = 82 + 4 * go

        def count(i: int) -> None:
            rays = [] if n + i == 74 else m.rays_round(6 + 2 * i, (p, y)[go], 270, 330)
            s.pic(n + i, 1.1, f"{('one finger', 'two fingers', 'three fingers')[i]} up", P("fingers", i, ("white", y), 250) + rays, {11: 60}, row + i, look="icon:fingers")
        count(0)
        s.loose(n, 2.7, "jester_cap", go, c, row, "a jester", 280, {8: (150, 170)[go]})
        count(1)
        if go:
            s.beam(n + 1, 2.85, "scissor", p, y, 1, 1.5)
        else:
            s.hang(n + 1, 2.7, "hands", 1, c, row + 1, "two open hands", "landscape")
        count(2)
        peace = P("peace_sign", 0, ("white", "white"), 230) + m.segs([((-250, -250), (250, 250))] + ([((-250, 250), (250, -250))] if go else []), y)
        s.pic(n + 2, 2.9, ("a peace sign, struck out", "struck out twice")[go], peace, {6: (160, 180)[go]}, row + 2, look="icon:peace_sign")
        s.loose(n + 3, .9, "helicopter", go, c, row + 3, "a helicopter", 280, {9: 140})
        if go:
            s.beam(81, 2.75, "curtain", p, "white", 1, 1.4)
        else:
            s.loose(77, 2.6, "umbrella", 1, (y, p, "white"), row + 3, "rain, and an umbrella", 270)


def _too_late(s: Score) -> None:
    """Bars 82-89: born too late for the portraits on the wall; what is on now is on television."""
    c, b, v = COLD, "blue", "purple"
    s.hang(82, .9, "hourglass", 1, c, 90, "sand running out", word="e")
    s.hang(82, 2.8, "portrait_bust", 1, ("yellow", "blue", "white"), 90, "a lady in an oval frame, years ago", light=[], move={11: 60})
    s.hang(83, .7, "sun_calendar", 1, c, 91, "a calendar, turning", "portrait")
    s.hang(83, 2.6, "portrait_bust", 3, ("yellow", "blue", "white"), 91, "the next oval: she has gone", light=[], move={8: 150})
    s.beam(84, .5, "rails", b, v, 0, 2)
    s.hang(84, 2.4, "television", 2, c, 92, "a television with a heart on it", "landscape")
    s.hang(85, .3, "open_book", 1, c, 93, "a script, open", "landscape")
    s.pic(85, 2.4, "the script, upside down, and a question mark", P("open_book", 1, ("white", "blue"), 190, y=-90, turn=180) + P("question", 1, ("purple",), 110, y=200), {11: 60}, 93,
          look="icon:open_book")
    s.hang(86, .4, "hourglass", 3, c, 94, "all the sand is down", word="f")
    s.hang(86, 2.5, "singer", 1, c, 94, "a singer in a long dress", "arch")
    s.hang(87, .4, "record", 2, c, 95, "her record, turning", "octagon", move={6: 160})
    s.hang(87, 2.8, "house", 0, c, 95, "a house, nobody in", "portrait")
    s.beam(88, .6, "orbit", b, v, 0, 2)
    s.hang(88, 2.6, "mirror_ball", 1, c, 96, "a mirror ball", light=m.posts((-325, 325), "purple"), shape="octagon", move={6: 150})
    s.hang(89, .8, "mask", 1, c, 97, "a long face", word="i")


def _low_water(s: Score) -> None:
    """Bars 90-97: four goes at deep water, and it never gets above the ankles. Two ripples answer each."""
    a, b = "cyan", "blue"
    looks = (("somebody wading, up to the ankles", {11: 100}), ("a fish too big for it", {11: 150}), ("a rowing boat, aground", {11: 120}), ("a diver who has seen the ruler", {11: 90}))
    s.hit(90, m.SINE, "arcs", m.CYAN, "DROP: one wave of light, rolling", wave=190, vmove=160, zoom=170)
    for i, (note, move) in enumerate(looks):
        n = 90 + 2 * i
        if i:
            s.loose(n, .4, "low_water", i, SEA, 98 + i, note, 320, move)
            s.beam(n, 2.6, ("tunnel", "liquid", "sweep")[i - 1], a, "white", i, 2)
        else:
            s.hang(n, 2.3, "low_water", 0, SEA, 98, note, word="g", light=m.sheets((-325, 325), b), shape="octagon", move=move)
        if i == 3:
            continue
        s.lib(n + 1, .5 if i == 0 else .3, ("haze:rolling_swell", "haze:liquid_sky", "haze:ladder_climb")[i], (a, b), move=({11: 170}, {11: 190}, None)[i])
        s.beam(n + 1, 2.3 if i == 0 else 2.05, ("orbit", "gate_rush", "iris")[i], a, b, i, 2)
    rise = G.riser(lambda i: m.spec(m.BOX, size=(120, 60, 0)[i % 3], rotate=32 + 4 * i, color=(m.BLUE, m.CYAN, m.WHITE)[i % 3]), 2.3, .3, .1)
    s.specs(97, 0, "RISER: a frame, faster and faster", [], look="fx:riser", raw=rise)


def _rainbow(s: Score) -> None:
    """Bars 98-105: every rescue again, in every colour, and she still walks. The only rainbow."""
    R = lambda name, k, size=300, **how: P(name, k, SIX, size, each=True, **how)
    s.hit(98, m.BOX, "lines", m.OWN, "PEAK: the frame in every colour, spinning flat out", rotate=240, zoom=220, flow=250)
    s.pic(98, 2.1, "THE FRAME, carved, in every colour, rays all round, and she is stepping out of it", R("walkout", 1, 230) + m.radial(18, SIX, inner=262, outer=332), {8: 160}, 103,
          look="motif", motif=4)
    s.pic(99, .1, "a lifebelt in every colour", R("lifebuoy", 0, 310), {6: 176}, 104, look="icon:lifebuoy")
    said = token(s.rows, "h")
    if said:
        s.pic(99, 2.1, "her answer: the line's last word, a colour a letter (Times Roman)", m.lettering(said, "Times Roman", "rainbow", 235, budget=92, width=318), {11: 60}, 105, said, look="word")
    else:
        s.pic(99, 2.1, "she walks away from the frame", R("walkout", 2, 310), {11: 190}, 105, look="icon:walkout")
    s.beam(100, 0, "burst", "white", "red", 0, 2)
    s.pic(100, 2.1, "she dances in the rain, all colours", icons.render(_lady("dance1"), SIX, 250, each=True) + rain("cyan", 0) + m.sheets((-326,), "purple"), {8: 146}, 107, look="icon:walkout")
    s.lib(101, 0, BUILTINS[101], SIX, 8)
    s.pic(103, .1, "a shield in every colour, rays round it", R("shield", 1, 210) + m.radial(12, SIX, inner=262, outer=332), {6: 176}, 112, look="icon:shield")
    s.pic(103, 2.1, "she has a crown already", R("crown", 1, 260) + m.radial(12, SIX, inner=280, outer=332, turn=15), {8: 166}, 113, look="icon:crown")
    s.beam(104, 0, "enfilade", "white", "red", 0, 2, wrap="rainbow")
    s.pic(104, 2.1, "she jumps, arms up", icons.render(_lady("jump"), SIX, 260, each=True) + m.radial(12, SIX, inner=275, outer=332), {8: 148}, 115, look="icon:walkout")
    s.pic(105, .1, "the whole wall of frames, each its own colour, all empty", R("salon_wall", 0, 320), {7: 150}, 116, look="icon:salon_wall")
    s.lib(105, 2.1, "logo:knot_rainbow", SIX, move={8: 150}, row=117)


def _outro(s: Score) -> None:
    """Bars 106-117: the loop alone, fading. The gallery is empty; the last frame is a mirror; the name, the title, and the light goes out."""
    c, y, b = NIGHT, "yellow", "blue"
    s.beam(106, 0, "enfilade", y, b, 1, 4)
    s.loose(107, 0, "salon_wall", 0, (y, b, "white"), None, "the wall of frames, all empty", 320)
    s.loose(107, 2, "salon_wall", 1, (y, b, "white"), None, "further along: all empty", 320)
    s.beam(108, 0, "joiner", y, b, 0, 4)
    s.loose(109, 0, "gilt_frame", 5, c, None, "one more frame, its light on", 320)
    s.loose(110, 0, "looking_glass", 0, c, None, "THE LAST FRAME IS A MIRROR", 325, {11: 60})
    s.loose(111, 0, "looking_glass", 1, c, None, "he lifts a hand, and so does the one inside", 325, {11: 70})
    s.loose(112, 0, "looking_glass", 2, c, None, "both arms up, both of them", 325, {11: 90})
    s.pic(113, 0, "Credit: 'J. COLE' on a brass plate (Times Roman)", m.lettering("J. COLE", "Times Roman", "white", 175, budget=122, width=262) +
          icons.render([(0, _rect(332, 190)), (0, _rect(316, 174))], (y,), 100), {11: 50}, text="J. COLE", look="credit")
    s.pic(115, 0, "The title: 'NO ROLE MODELZ' on a brass plate (Futural)", m.stacked(["NO ROLE", "MODELZ"], "Futural", "champagne", 138, scale=.86) +
          icons.render([(0, _rect(334, 210)), (0, _rect(318, 194))], (b,), 100), {11: 50}, text="NO ROLE MODELZ", look="title")
    s.loose(116, 2, "gilt_frame", 0, c, None, "one bare frame", 300, {8: 138})
    s.dark(bar(END, 2), "the light goes out")


HOOKS = {20: [(("lifebuoy", 0, "a lifebelt comes down"), ("walkout", 1, "she steps out of her frame")), (("rope", 2, "a rope"), ("walkout", 2, "she walks away")),
              (("caped_hero", 1, "a hero, flying in"), ("hand", 1, "a hand: no thank you")), (("door", 2, "a door held open"), ("walkout", 3, "footprints, and an empty frame"))],
         44: [(("lifebuoy", 1, "the lifebelt again"), ("swimmer", 0, "a good swimmer")), (("umbrella", 1, "an umbrella in the rain"), ("dancing", 0, "she would rather dance in it")),
              (("shield", 1, "a shield"), ("crown", 1, "a crown")), (("trampoline", 0, "a net held out"), ("birds", 1, "birds do not fall"))],
         64: [(("key", 1, "a key"), ("padlock", 1, "it was never locked")), (("anchor", 0, "an anchor"), ("surfer", 0, "she takes the wave")),
              (("caped_hero", 0, "the hero again"), ("caped_hero", 2, "his cape on the floor")), (("hands", 0, "two hands held out"), ("walkout", 2, "she walks away, again"))]}


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score(slots(lyrics)[0])
    _intro(s)
    _verse_one(s)
    _one_time(s, 16, 0)
    _no_rescue(s, 20, 11, DAWN, HOOKS[20])
    _verse_two(s)
    _one_time(s, 40, 1)
    _no_rescue(s, 44, 42, EMBER, HOOKS[44])
    _verse_three(s)
    _one_time(s, 60, 2)
    _no_rescue(s, 64, 67, ("white", "red", "yellow"), HOOKS[64])
    _speech(s)
    _fooled(s)
    _too_late(s)
    _low_water(s)
    _rainbow(s)
    _outro(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    page = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
