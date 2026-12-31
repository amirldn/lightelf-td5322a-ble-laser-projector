"""3005 - Childish Gambino. A Ferris wheel at night with one seat lit. The wheel is also a clock.

    .venv/bin/python -m shows.tracks.gambino_3005               the cue list
    .venv/bin/python -m shows.tracks.gambino_3005 --slots       where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.gambino_3005 --sheet a.png every frame, drawn straight from the cues

WHAT WAS MEASURED, on this file (234.215 s decoded; the playlist row says 234.215)
  Tempo    83.000 BPM; bar n starts at 0.008 + 2.8916 n seconds. The sub's attacks sit at the same few milliseconds from that grid in
           bars 9, 12, 20, 41 and 54, and the claps in bars 32 and 75: no drift. (A general beat tracker said 112.)
  Bar one  A kick-fitted grid lands half a beat late (0.379 s), because most kicks here are off the beat: they fall on beats 1, 2.5 and 3.5.
           The bar line is where the sub enters (23.14 s, bar 8), where both drops land (92.54 s, bar 32; 185.07 s, bar 64) and where
           the drums stop (219.77 s, bar 76). The music-box stab that opens and closes the song is a 3-3-2, 3-3-2 of sixteenths on the same bar line.
  Voice    The verses are a voice over a sub and nothing else, so each word could be placed: the page's words were lined up with the
           recording by dynamic time warping and snapped to the nearest measured attack, and the rhymes then fall on the same place in bar after
           bar (beat 3.75, or the bar's end). Good to about a quarter of a beat. The hook was placed from spectrograms; its five turns
           are the same take on the same beats. The .lrc from the web wanders by up to half a second and is useless after 3:23.
  Shouts   The two-word shout and its answer take turns, one a beat, always on the half beat: fifteen of them after each hook.

  bars     what is heard                          what is seen
  0-3      the music box alone                    beams on its stabs: a spoke a stab, then a cross, a star, a ring: a wheel built of light
  4-7      HOOK 1, voice and music box            the wheel stands, one amber seat. Its story: words; one alone in the seat; a teddy bear gets in; 3005
  8-21     verse 1, voice over the sub            the fairground after dark: a picture for each line, blue, white and amber
  22-23    the sub drops out                      a crystal ball; 3005 under the lit seat; a hand held up
  24-31    HOOK 2 and 15 shouts, all swelling     HAZE ONLY, eight bars. One beam alone, then a second joins it; each shout throws beams from one
                                                  side and the answer from the other, more every bar; riser; the music gasps: dark
  32-39    HOOK 3 with drums                      DROP. The wheel at full speed; the seat; two wheels; 3005 with wheels for noughts; the calendar's pages
                                                  fly (built-in); hands, left and right
  40-55    verse 2, voice over the sub            cooler, cyan and white, amber only where something is warm: a picture for each line; bar 55 is bare
  56-59    HOOK 4, bare and swelling              the wheel stops for them; the bear waits; they hold hands
  60-63    the shouts                             THE CLOCK: twelve shouts, twelve hours round the wheel, the last on the last shout; the gasp: dark
  64-71    HOOK 5 with drums, shouts              DROP AND PEAK, the only rainbow: every seat lit
  72-75    drums, only the answers left           the years run back from 3005 to 2027, and the credit
  76-80    the music box; a tone; children talk   a ring of lamps (built-in); the wheel, the seat for two, 3005; the tone puts the lamps out; the bear waves

THE MOTIF is the wheel: built from beams, standing still, spinning, a clock, a rainbow, and at the end the size it began. The projector can really
turn it: rotation is about the middle of the wall, which is where the axle is. THE LEAD is whoever is in the lit seat, and the bear that keeps them company.
A NUMBER THAT KEEPS COMING BACK: `the_title(k)` prints 3005 six ways; from the first drop its noughts are little wheels.
COLOUR has one rule. Blue is the night, white the bulbs, cyan the cold; AMBER IS COMPANY: the lit seat, the bear, friends, a warm window. Nothing
else is on the wall before bar 64, so the rainbow is a new year's worth of colour at once.
WORDS: seven, only from the user's own page and only if it has the very word expected (WORDS, by digest). Without it every picture is the same.
One hook line swears: it has beams and people, never words. Lines that name a person, a drug or a war get the instrument, a tear, a palm.
Lettering is Futural throughout, like the painted signs on a ride, and it only ever bends. No size pulse anywhere.
Estimates: where a word falls inside the hook's lines (a quarter of a beat), and what the children do after bar 80.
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

TITLE = "3005"
ARTIST = "Childish Gambino"
AUDIO = "music/gambino-3005.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "gambino-3005-lyrics.txt"
DURATION = 234.215
BPM = 83.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.008
G = m.Grid(BPM)

SECTIONS = ((0, "music box: the wheel is built"), (4, "hook 1: one lit seat"), (8, "verse 1"), (22, "verse 1: the sub drops out"),
            (24, "hook 2: haze"), (27.875, "the shouts: haze"), (32, "hook 3: DROP"), (36, "the calendar"), (38, "the shouts: hands"), (40, "verse 2"),
            (55, "verse 2: bare"), (56, "hook 4: they stop for you"), (59.875, "the shouts: the clock"), (64, "hook 5: RAINBOW"),
            (67.875, "the shouts: RAINBOW"), (72, "the years run back"), (76, "music box: lamps"), (80, "lamps out"))
DROPS = (32, 64)
PEAK, PEAK_END = 64, 72                      # the only bars the rainbow is allowed in
HAZE = (24, 32)                              # beams only, no picture
STABS = (0, .75, 1.5, 2, 2.75, 3.5)          # the music box: a 3-3-2 of sixteenths, twice a bar
BUILTINS = {36: "prog:animation_a:12", 76: "prog:animation_a:39"}     # a calendar's pages; a ring of lamps: two bars each
HAZE_DROPS = tuple(n for r in [random.Random("gambino-3005")] for n in DROPS if r.random() < 1 / 3)       # none: hook 2 is the haze
SWAY_FROM = ((0, 90), (4, 105), (8, 130), (22, 110), (32, 185), (40, 140), (55, 110), (60, 150), (64, 205), (72, 130), (76, 85))      # the least a picture bends

COLD, WARM, NIGHT, BULBS = ("white", "cyan"), ("yellow", "white"), ("blue", "white"), ("white", "yellow")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
BEFORE_PEAK = {"blue", "cyan", "white", "yellow"}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {int(b // 1):2d} beat {b % 1 * 4:4.2f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- pictures of this song's own (strokes in a box of -100..100, y up) ---------------------------------------------

_arc, _all = icons.arc, icons.arrange


def _at(angle: float, r: float) -> list[float]:
    """A place on the wheel: degrees clockwise from the top, like a clock."""
    return [r * math.sin(math.radians(angle)), r * math.cos(math.radians(angle))]


def _lamp(angle: float, r: float, s: float) -> list:
    x, y = _at(angle, r)
    return [[x, y + s], [x + s, y], [x, y - s], [x - s, y], [x, y + s]]


def _wheel(seats: int = 12, lit: tuple = (0,), offset: float = 0, hub: bool = True, rim: int = 24, seat: float = 11, open_to: float = 0) -> list:
    """The big wheel, face on. Roles: 0 rim, 1 the lit seats, 2 the dark seats, 3 the spokes.
    open_to: the spokes stop that far from the middle. No legs, so the projector can turn it."""
    turn = [offset + 360 * i / seats for i in range(seats)]
    out = [(0, _arc(0, 0, 80, 80, 90, -270, rim))]
    out += [(3, [_at(a, 80), _at(a, open_to)]) for a in turn] if open_to else [(3, [_at(a, 80), _at(a + 180, 80)]) for a in turn[:seats // 2]]
    if hub:
        out.append((0, _arc(0, 0, 22, 22, 90, -270, 8)))
    return out + [(1 if i in lit else 2, _lamp(a, 88, seat * (1.25 if i in lit else 1))) for i, a in enumerate(turn)]


def ferris_wheel(k: int = 0) -> list:
    """A wheel on its two legs; the lit seat (accent) goes up a place on each step."""
    lift = lambda parts: _all(parts, scale=0.76, dy=20)
    wheel = [(0 if role == 3 else role, s) for role, s in _wheel(6, (k % 6,), 0, False, 18, 13)]
    return lift(wheel) + [(0, [[-62, -98], [0, 20], [62, -98]])]


def _person(x: float, lean: float = 0, up: bool = False) -> list:
    arms = [[x - 26, 6], [x - 12, -14], [x + 12, -14], [x + 26, 6]] if up else [[x - 22, -30], [x - 13, -12], [x + 13, -12], [x + 22, -30]]
    return [(2, _arc(x + lean, 8, 13, 14, -90, 270, 7)), (2, arms)]


def _bear(x: float, lean: float = 0, up: bool = False) -> list:
    ears = [(1, _arc(x + lean + s * 13, 21, 7, 7, 90 - s * 130, 90 + s * 60, 3)) for s in (-1, 1)]
    arms = [[x - 24, 6], [x - 14, -15], [x + 14, -15], [x + 24, 6]] if up else [[x - 20, -30], [x - 13, -14], [x + 13, -14], [x + 20, -30]]
    return [(1, _arc(x + lean, 6, 16, 15, -90, 270, 8)), *ears, (1, arms)]


def wheel_seat(k: int = 0) -> list:
    """The seat, close to: 0 one alone in it, 1 a teddy bear beside them, 2 heads together, a heart over them, 3 arms up, 4 the bear alone."""
    k %= 5
    out = [(0, [[-84, 42], [-52, 70], [0, 80], [52, 70], [84, 42], [-84, 42]]), (0, [[0, 80], [0, 98]]), (0, [[-72, 42], [-72, -30]]), (0, [[72, 42], [72, -30]]),
           (0, [[-84, -30], [84, -30], [64, -84], [-64, -84], [-84, -30]])]
    if k != 4:
        out += _person((-32, -30, -24, -30)[k], (0, 0, 6, 0)[k], k == 3)
    if k:
        out += _bear((0, 30, 24, 30, 32)[k], (0, 0, -6, 0, 0)[k], k == 3)
    return out + ([(1, _all([(1, icons._heart_outline(8))], scale=0.13, dy=54)[0][1])] if k == 2 else [])


def teddy_bear(k: int = 0) -> list:
    """The bear itself: 0 sitting, 1 a paw up, 2 both paws up."""
    k %= 3
    paw = lambda s, up: [[s * 34, -22], [s * 70, 14], [s * 84, 2], [s * 44, -46]] if up else [[s * 34, -22], [s * 62, -44], [s * 52, -60], [s * 36, -52]]
    return [(0, _arc(0, 34, 42, 38, -90, 270, 11)), (0, _arc(-34, 66, 17, 17, 210, 20, 4)), (0, _arc(34, 66, 17, 17, 160, -30, 4)),
            (1, _arc(0, 20, 18, 13, 90, 450, 6)), (1, [[-18, 46], [-14, 40]]), (1, [[18, 46], [14, 40]]), (1, [[-5, 25], [5, 25]]),
            (0, [[-24, 2], [-40, -30], [-36, -66], [0, -78], [36, -66], [40, -30], [24, 2]]),
            (0, paw(-1, k == 2)), (0, paw(1, k >= 1)), (0, _arc(-40, -76, 18, 16, 60, 330, 4)), (0, _arc(40, -76, 18, 16, 120, -150, 4))]


def boombox(k: int = 0) -> list:
    """A portable radio, then the sound coming out of it."""
    r = (22, 28)[k % 2]
    out = [(0, [[-92, -58], [-92, 34], [92, 34], [92, -58], [-92, -58]]), (0, [[-58, 34], [-58, 62], [58, 62], [58, 34]]),
           (1, _arc(-54, -14, r, r, 90, 450, 8)), (1, _arc(54, -14, r, r, 90, 450, 8)), (0, [[-20, 18], [20, 18], [20, -6], [-20, -6], [-20, 18]]),
           (0, [[70, 34], [92, 92]])]
    return out + ([(1, _arc(s * 72, 44, 26, 34, 90 - s * 74, 90 - s * 24, 3)) for s in (-1, 1)] if k % 2 else [(1, [[-16, -26], [16, -26]])])


def volcano(k: int = 0) -> list:
    """A volcano: smoking, then blowing its top."""
    out = [(0, [[-98, -84], [-54, -20], [-28, 30], [-12, 22], [4, 30], [28, 28], [56, -22], [98, -84], [-98, -84]]),
           (1, [[-14, 22], [-20, -10], [-6, -28], [-12, -56]]), (1, [[12, 28], [22, -4], [16, -30], [30, -60]])]
    if k % 2 == 0:
        return out + [(1, [[0, 40], [-12, 56], [8, 72], [-6, 92]])]
    return out + [(1, [[x0, 36], [x1, y], [x2, y - 24]]) for x0, x1, x2, y in ((-14, -48, -74, 76), (-6, -18, -36, 96), (4, 16, 34, 98), (14, 48, 76, 78))] + \
        [(1, [[x, y], [x + 8, y + 8]]) for x, y in ((-86, 34), (76, 36), (0, 78))]


def many_heads(k: int = 0) -> list:
    """A serpent with three heads, swaying one way and then the other."""
    s = (1, -1)[k % 2]
    out = [(0, [[-70, -96], [-44, -70], [0, -62], [44, -70], [70, -96]])]
    for d, x, y in ((-1, -46, 34 + 8 * s), (s, 0, 66), (1, 46, 34 - 8 * s)):
        foot = x * 0.55
        out.append((0, [[foot, -66], [foot - 14 * d, -44], [foot - 6 * d, -18], [x + 10 * d, 0], [x + 12 * d, y - 22], [x, y]]))
        out.append((1, [[x, y], [x + 4 * d, y + 20], [x + 24 * d, y + 28], [x + 52 * d, y + 18], [x + 24 * d, y + 8], [x + 46 * d, y - 8], [x + 14 * d, y - 6], [x, y]]))
        out.append((1, [[x + 16 * d, y + 18], [x + 24 * d, y + 18]]))
    return out


def saxophone(k: int = 0) -> list:
    """A saxophone, then a note out of its bell."""
    out = [(0, [[-70, 78], [-46, 90], [-22, 80], [-14, 44], [-4, -36], [12, -62], [36, -56], [46, -26], [40, 8], [84, 26], [80, -14], [76, -58], [44, -92],
                [2, -92], [-28, -60], [-34, 30], [-38, 66], [-52, 72], [-70, 78]])]
    out += [(1, _arc(x, y, 5, 5, 90, 450, 4)) for x, y in ((-24, 26), (-20, -2), (-15, -30))]
    return _all(out, turn=(0, -7)[k % 2]) + ([(1, _arc(58, 46, 9, 7, 90, 450, 5)), (1, [[67, 46], [70, 94], [90, 80]])] if k % 2 else [])


def gliding_swan(k: int = 0) -> list:
    """A swan on the water; it lifts its wing."""
    up = (0, 26)[k % 2]
    return [(0, [[-92, -30], [-74, -58], [-20, -70], [36, -60], [52, -30], [40, 6], [30, 40], [40, 66], [58, 68], [66, 52], [92, 44], [68, 64], [54, 82], [28, 76],
                 [12, 44], [18, 8], [6, -14], [-92, -30]]), (1, [[2, -18], [-34, 8 + up], [-86, 14 + 1.6 * up], [-52, -20 + up / 2], [-16, -40]]),
            (1, [[-98, -84], [-50, -76], [0, -84], [50, -76], [98, -84]])]


def new_hair(k: int = 0) -> list:
    """A head with three hairs on it, then with a great deal of it."""
    face = [(0, _arc(0, -20, 54, 62, 160, 380, 10)), (1, [[-24, -10], [-16, -10]]), (1, [[16, -10], [24, -10]]), (1, _arc(0, -38, 22, (6, 16)[k % 2], 180, 360, 4))]
    if k % 2 == 0:
        return face + [(0, _arc(0, -20, 54, 62, 160, 20, 6))] + [(1, [[x, 41], [x * 1.5, 62], [x * 1.2 + 8, 76]]) for x in (-14, 0, 14)]
    curls = [[(62 + (0, 26)[i % 2]) * math.cos(math.radians(190 - 12.5 * i)), -6 + (70 + (0, 26)[i % 2]) * math.sin(math.radians(190 - 12.5 * i))] for i in range(17)]
    return face + [(1, curls), (0, _arc(0, -4, 52, 34, 160, 20, 5))]


def log_cabin(k: int = 0) -> list:
    """A cabin in the woods; its window lights."""
    out = [(0, [[-58, -76], [-58, 2], [50, 2], [50, -76], [-58, -76]]), (0, [[-74, -4], [-4, 58], [66, -4]]), (0, [[-58, -24], [-20, -24]]), (0, [[-58, -50], [-20, -50]]),
           (0, [[-14, -76], [-14, -22], [10, -22], [10, -76]]), (2, [[86, -76], [86, -48], [66, -48], [86, -8], [80, -8], [92, 26], [98, -8]])]
    return out + ([(1, [[22, -20], [42, -20], [42, -42], [22, -42], [22, -20]])] if k % 2 else []) + [(1, [[28, 36], [28, 60], [40, 60], [40, 24]])] + \
        ([(1, [[34, 66], [26, 78], [40, 90]])] if k % 2 else [])


def yapping_dog(k: int = 0) -> list:
    """A friendly dog's face, ears down; then barking, ears flying."""
    f = k % 2
    ear = lambda s: (1, [[s * 30, 66], [s * (62 + 16 * f), 60 + 6 * f], [s * (78 + 18 * f), 16 + 24 * f], [s * (68 + 20 * f), -20 + 18 * f], [s * 50, 4], [s * 46, 34]])
    out = [(0, [[-30, 66], [0, 72], [30, 66], [46, 34], [44, -4], [40, -34], [16, -50], [-16, -50], [-40, -34], [-44, -4], [-46, 34], [-30, 66]]), ear(-1), ear(1),
           (0, [[-20, 36], [-20, 24]]), (0, [[20, 36], [20, 24]]), (1, [[-13, 4], [13, 4], [0, -10], [-13, 4]]), (0, [[-26, -24], [0, -10], [26, -24]])]
    if f:
        return out + [(1, [[-16, -50], [-12, -84], [12, -84], [16, -50]])] + [(1, [[s * 62, y], [s * 88, y - 10]]) for s in (-1, 1) for y in (-42, -64)]
    return out + [(1, [[-10, -50], [-8, -66], [8, -66], [10, -50]])]


def growing_nose(k: int = 0) -> list:
    """A face telling a story, and then what happens to its nose."""
    n = (14, 62)[k % 2]
    return [(0, _arc(-28, 0, 60, 66, 14, 346, 13)), (1, [[30, 14], [32 + n, 20], [34 + n, 8], [30, -12]]), (0, [[-44, 22], [-36, 28], [-28, 22]]),
            (0, [[-2, 22], [6, 28], [14, 22]]), (0, [[-40, -34], [-18, -40], [6, -30 + 6 * (k % 2)]])]


def week_page(k: int = 0) -> list:
    """A page of a calendar: a day ringed near the start of the week, then the last one."""
    out = [(0, [[-84, -78], [-84, 68], [84, 68], [84, -78], [-84, -78]]), (0, [[-84, 34], [84, 34]]), (0, [[-44, 54], [-44, 88]]), (0, [[44, 54], [44, 88]])]
    out += [(0, [[x, 6 - 28 * r], [x + 8, 6 - 28 * r]]) for r in (0, 2) for x in (-64, -28, 12, 48)]
    return out + [(1, _arc((-24, 52)[k % 2], (6, -50)[k % 2], 20, 18, 90, 450, 7))]


def full_house(k: int = 0) -> list:
    """A house with everybody in it; on the second step they jump."""
    up = lambda i: 7 if (i + k) % 2 else 0
    return [(0, [[-86, -84], [-86, 12], [-98, 12], [0, 92], [98, 12], [86, 12], [86, -84], [-86, -84]])] + \
        [p for i, (x, y) in enumerate(((-54, -34), (0, -34), (54, -34), (-24, 18), (24, 18))) for p in
         ((1, _arc(x, y + up(i), 11, 11, -90, 270, 6)), (1, [[x - 18, y - 28 + up(i)], [x, y - 15 + up(i)], [x + 18, y - 28 + up(i)]]))]


MINE = {
    "ferris_wheel": icons.Icon(ferris_wheel, 6, {11: 90}, "a fairground wheel, its lit seat going round"),
    "wheel_seat": icons.Icon(wheel_seat, 5, {11: 80}, "a seat on the wheel: one, then a bear beside them, heads together, arms up"),
    "teddy_bear": icons.Icon(teddy_bear, 3, {11: 90}, "a teddy bear, a paw up, then both"),
    "boombox": icons.Icon(boombox, 2, {11: 140}, "a radio, then the sound coming out of it"),
    "volcano": icons.Icon(volcano, 2, {11: 140}, "a volcano smokes, then erupts"),
    "many_heads": icons.Icon(many_heads, 2, {11: 130}, "a three-headed serpent swaying"),
    "saxophone": icons.Icon(saxophone, 2, {11: 120}, "a saxophone and a note from it"),
    "gliding_swan": icons.Icon(gliding_swan, 2, {11: 110}, "a swan lifts its wing"),
    "new_hair": icons.Icon(new_hair, 2, {11: 110}, "three hairs, then a great deal of hair"),
    "log_cabin": icons.Icon(log_cabin, 2, {11: 70}, "a cabin in the woods, its window lit"),
    "yapping_dog": icons.Icon(yapping_dog, 2, {11: 140}, "a dog barks, ears flying"),
    "growing_nose": icons.Icon(growing_nose, 2, {11: 100}, "a face whose nose grows"),
    "week_page": icons.Icon(week_page, 2, {11: 90}, "a calendar page, the ring moving along the week"),
    "full_house": icons.Icon(full_house, 2, {11: 110}, "five guests under one roof, jumping"),
}
icons.add(MINE, {"ferris_wheel": (3, {"place", "festive"}), "wheel_seat": (2, {"love"}), "teddy_bear": (2, {"playful"}), "boombox": (3, {"music"}),
                 "volcano": (4, {"place"}), "many_heads": (3, {"dark"}), "saxophone": (3, {"music"}), "gliding_swan": (1, {"calm"}), "new_hair": (2, {"playful"}),
                 "log_cabin": (1, {"place"}), "yapping_dog": (3, {"playful"}), "growing_nose": (2, {"playful"}), "week_page": (2, {"time"}),
                 "full_house": (3, {"party"})})


def P(name: str, k: int = 0, colors: tuple = BULBS, size: float = 270, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


def wheel(colors: tuple = ("white", "yellow", "blue", "blue"), lit: tuple = (0,), size: float = 330, **how) -> list:
    """The big wheel as points: rim, lit seat, dark seats, spokes. 121 points with twelve seats, 85 with eight."""
    return icons.render(_wheel(lit=lit, **how), colors, size)


def rainbow_wheel(shift: int = 0, seats: int = 12) -> list:
    """Every seat lit, a colour each; the spokes too."""
    parts = [(i, s) for i, (_, s) in enumerate(_wheel(seats, tuple(range(seats)), hub=False, rim=24))]
    return icons.render(parts, SIX[shift:] + SIX[:shift], 330, each=True)


def two_wheels(a: tuple, b: tuple, seats: int = 6) -> list:
    """Two small wheels side by side, turning opposite ways (each on its own axle, so they are drawn a notch apart)."""
    one = _wheel(seats, (0,), 0, False, 12, 13)
    two = _wheel(seats, (seats - 1,), 30, False, 12, 13)
    return icons.render(one, a, 165, x=-168) + icons.render(two, b, 165, x=168)


def clock(hour: int) -> list:
    """The wheel as a clock: the rim turns amber hour by hour, one hand, the lit seat at the end of it. Under 31 points: one a beat."""
    rim = [_at(30 * i, 84) for i in range(13)]
    out = [(1, rim[:hour + 1])] + ([(0, rim[hour:])] if hour < 12 else [])
    x, y = _at(30 * hour, 60)
    out += [(2, [[0, 0], [x, y]]), (1, _lamp(30 * hour, 84, 15)), (2, [[0, 0], _at(30 * hour / 12, 34)])]
    return icons.render(out, ("blue", "yellow", "white"), 330)


def pines(colors: tuple) -> list:
    """Four fir trees in a row, near ones and far ones."""
    out = []
    for i, x in enumerate((-235, -80, 80, 235)):
        h, y = ((250, -40), (190, 20))[i % 2]
        out += icons.render([(0, [[0, -98], [0, -56], [-52, -56], [-20, -10], [-40, -10], [0, 98], [40, -10], [20, -10], [52, -56], [0, -56]])], (colors[i],), h, x=x, y=y)
    return out


def legs(color: str = "blue", k: int = 0) -> list:
    """Two struts of the wheel's legs either side of a picture, leaning the other way on the next step."""
    a, b = ((322, 262), (268, 326))[k % 2]
    return m.segs([((-b, 330), (-a, -330)), ((b, 330), (a, -330))], color)


def throw(side: int, n: int, colors: tuple) -> list:
    """A shout in the haze: n beams thrown from the bottom corner on one side (-1 left, 1 right) across the room."""
    out = []
    for i in range(n):
        a = math.radians(24 + 52 * (i + 0.5) / n)
        r = min(640 / math.cos(a), 640 / math.sin(a))
        out += m.segs([((side * 325, -325), (side * (325 - r * math.cos(a)), -325 + r * math.sin(a)))], colors[i % len(colors)])
    return out


# --- the number ----------------------------------------------------------------------------------------------------

def number(text: str, colors: tuple, height: float = 190, y: float = 0, width: float = 315, spokes: bool = True) -> list:
    """Digits in Futural. With spokes, every nought is a little wheel, spokes and all."""
    out = []
    for i, (ch, strokes) in enumerate(zip(text, m.glyph_strokes(text, "Futural", height, y, width))):
        color = colors[i % len(colors)]
        if ch == "0" and spokes:
            xs, ys = zip(*(p for s in strokes for p in s))
            cx, cy, rx, ry = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2
            at = lambda a, f: [cx + rx * f * math.cos(math.radians(a)), cy + ry * f * math.sin(math.radians(a))]
            strokes = [_arc(cx, cy, rx, ry, 90, 450, 10)] + [[at(a, 1), at(a, .55)] for a in range(30 * (i % 2), 360, 60)]     # open in the middle, so it reads
            out += art.to_points(strokes, art.COLORS[color], steps=2)
        else:
            out += m.shape_fit(art.to_points(strokes, art.COLORS[color], steps=2), 15)
    return out


def the_title(k: int) -> tuple[list, str]:
    """3005, a different way each time it is sung: (points, how)."""
    if k == 0:
        return number(TITLE, ("yellow",), 170, spokes=False) + icons.render([(0, [[-98, 46], [98, 46], [98, -46], [-98, -46], [-98, 46]])] +
                                                                           [(0, [[x, 46], [x, -46]]) for x in (-49, 0, 49)], ("blue",), 330), "on a counter, four little windows"
    if k == 1:
        return number(TITLE, ("white",), 190, -120, spokes=False) + P("wheel_seat", 0, ("blue", "yellow", "yellow"), 120, y=185), "under the lit seat"
    if k == 2:
        return number(TITLE, ("white", "yellow", "yellow", "white"), 215), "big, its noughts two little wheels"
    if k == 3:
        return number(TITLE, ("yellow",), 120, width=205, spokes=False) + icons.render([(0, _arc(0, 0, 97, 97, 90, 450, 24))] +
                                                                                      [(1, [_at(a, 97), _at(a, 82)]) for a in range(0, 360, 30)], NIGHT, 330), "on a clock face"
    if k == 4:
        return number(TITLE, ("red", "yellow", "cyan", "purple"), 215) + m.sheets((-250,), "green") + m.sheets((250,), "blue"), "a colour a digit, its noughts wheels"
    return number(TITLE, ("white", "yellow", "yellow", "white"), 150, -150) + P("ferris_wheel", 0, ("blue", "yellow", "white"), 165, y=150), "under the wheel, its noughts wheels too"


# --- the words: only ever from the user's own page --------------------------------------------------------------------

# Where the voice is, (bar, beat) of each line in the order of the page, measured (see the docstring).
HOOK = ((0, 1.7), (1, 1.75), (2, 2.0), (3, 1.5))
SHOUTS = tuple((3.875 + i / 4) for i in range(15))            # bars after the hook's first: every beat, on the half beat
VERSE_1 = ((7, 3.0), (8, 3.97), (9, 3.5), (10, 2.8), (11, 3.1), (12, 3.5), (13, 3.55), (14, 3.5), (15, 3.3), (16, 3.55), (17, 3.3), (18, 3.5), (19, 3.5),
           (20, 3.8), (22, .75), (22, 3.75))
VERSE_2 = ((40, 0), (40, 3.95), (41, 2.75), (42, 3.1), (43, 1.65), (43, 3.5), (44, 1.75), (44, 3.65), (45, 1.75), (45, 3.95), (46, 3.75), (47, 1.75), (47, 3.5),
           (48, 2.0), (49, .05), (49, 1.75), (50, .65), (51, .15), (51, 2.25), (52, 1.75), (53, .8), (53, 3.6), (54, 2.25), (55, 1.75))


def _sung() -> list[tuple[float, float]]:
    hook = lambda first: [(first + n, beat) for n, beat in HOOK]
    answers = lambda first: [(first + n, .5) for n in (4, 5, 6, 7)]
    return [*hook(4), *VERSE_1, *hook(24), *answers(24), *hook(32), *answers(32), *VERSE_2, *hook(56), *answers(56), *hook(64), *answers(64),
            *[(n, .5) for n in (72, 73, 74, 75)]]


SUNG = _sung()
OWN_WORDS = (TITLE, "2505", "2105", "2027", "CHILDISH", "GAMBINO", "CHILDISH GAMBINO")
# The only words of the page that may be shown, under the picture on this bar and beat: (line, place in it, digest).
WORDS: dict[tuple[float, float], tuple[int, int, str]] = {
    (10, 0.25): (6, 2, "aa3a05d9d57c"), (15, 2.75): (11, -1, "5ed45566f29d"), (22, 2.75): (18, -1, "ebb3de8a3d9a"),
    (40, 3.35): (36, -1, "187897ce0afc"), (42, 2.6): (38, -1, "063a4c328645"), (48, 0.9): (48, 7, "2e4b9cc2428b"),
    (55, 1.2): (58, -1, "1b001706a418")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> list[Slot]:
    """One slot a sung line with the page's line on it, dealt out in order. The page's own "Artist - Title" is not one."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and lines[0].lower().endswith("- " + TITLE.lower()):
        lines = lines[1:]
    return [Slot(n + beat / 4, 4, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i}")
            for i, ((n, beat), text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]


def slot_report(lyrics: str | None = None) -> str:
    """Where each line lands. Only its length is printed: never its words."""
    return "\n".join(f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in slots(lyrics))


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, in capitals, if the page has the very word expected there."""
    if at not in WORDS:
        return None
    line, place, digest = WORDS[at]
    words = re.findall(r"[a-z0-9]+", (rows[line].text or "").lower())
    if not -len(words) <= place < len(words) or hashlib.sha256(words[place].encode()).hexdigest()[:12] != digest:
        return None
    return words[place].upper()


# --- the score ------------------------------------------------------------------------------------------------------

TURNS = (6, 7, 8, 9, 10)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (which `cues` refuses)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, 0.9)
        self.rows = rows
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.85, sway: bool = True, **tags) -> show.Cue | None:
        """A frame, whole on bar n + beat, thinned a little if it must be."""
        at = bar(n, beat)
        if sway and text is None and 0 < move.get(11, 0):
            move = {**move, 11: max(move[11], next(w for first, w in reversed(SWAY_FROM) if n + beat / 4 >= first))}
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, note: str, size: float = 285, move: dict | None = None, struts: str | None = "blue",
             **how) -> show.Cue | None:
        """One of the pictures, with two struts of light either side if there is room, or the page's word under it."""
        move = {i: v for i, v in (move or icons.ICONS[name].motion).items() if i != 5} or {11: 90}
        if not move.get(11) and not any(move.get(i, 0) >= 128 for i in TURNS):
            move[11] = 90
        room = min(self.room(bar(n, beat)), 158)
        said = key_word(self.rows, (n, beat))
        if said:
            small = P(name, k, colors, 135, y=170)
            if m.readable(said, "Futural", room - len(small)):
                return self.pic(n, beat, note + ", and the line's word", small + m.lettering(said, "Futural", "gold", 150, y=-140, budget=room - len(small), width=300), {11: 110},
                                text=said, look=f"icon:{name}")
        pts = P(name, k, colors, size, **how)
        if struts and not any(move.get(i, 0) >= 128 for i in TURNS) and len(pts) + 4 <= room:
            pts = pts + legs(struts, n + round(beat))
        return self.pic(n, beat, note, pts, move, look=f"icon:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        """A Program list, its steps locked to `beats`, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def beam(self, n: float, beat: float, name: str, a: int, b: int, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8, note: str = "") -> show.Cue | None:
        """A beam pattern from the shared kit."""
        fn = m.PATTERNS[name]
        specs = fn(a, k) if name in ("beam", "liquid", "spiral") else fn(m.RAINBOW, k) if name == "burst" else fn(a, b, k)
        specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2]) if wrap == "rainbow" else m.busy(specs, wrap) if wrap else specs
        return self.specs(n, beat, f"beams: {note or name}", specs[:steps], beats, look=f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple | None, note: str, move: dict | None = None, beats: float = 4) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, note, [], look=name, raw=step.scenes)
        move = move or {i: v for i, v in (step.motion or {}).items() if i != 5} or {8: 150}
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        return self.pic(n, beat, note, points, move, look=name)

    def title(self, n: float, beat: float, k: int) -> show.Cue | None:
        points, how = the_title(k)
        return self.pic(n, beat, f"THE NUMBER: {TITLE}, {how}", points, {11: (110, 110, 125, 115, 130, 110)[k]}, text=TITLE, look=f"title {k}")

    def shout(self, n: float, beat: float, i: int, colors: tuple, size: float = 270, turn: int = 0) -> show.Cue | None:
        """A shout (even) or its answer (odd): a palm held up on the left, or on the right; with `turn` it swings round and back."""
        side = 1 if i % 2 else -1
        points = P("hand", 0, colors, size, x=side * 130, mirror=side < 0) + m.segs([((-side * 300, -320), (-side * (120 + 60 * (i // 2 % 2)), 320))], colors[1])
        return self.pic(n, beat, f"the {'answer' if i % 2 else 'shout'}: a palm held up on the {'right' if i % 2 else 'left'}", points, {11: 240, 8: turn} if turn else {11: 220}, look="shout")

    def gasp(self, n: int, beat: float) -> None:
        self.dark(bar(n, beat), f"the music gasps: dark until bar {n + 1}")


def stabs(spec_of) -> list[Scene]:
    """One bar of the music box: six flashes on its 3-3-2, 3-3-2, dark between. spec_of(i) is what flash i shows."""
    scenes, edges = [], [round(10 * s * BEAT) for s in (*STABS, 4)]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        lit = min(4, b - a - 1)
        for (g, p, ch), n in ((spec_of(i), lit), (m.OFF, b - a - lit)):
            scenes.append(Scene(g, p, n / 10, dict(ch)))
    return scenes[-1:] + scenes[:-1]


def _built(s: Score) -> None:
    """Bars 0-3: the music box alone. A wheel is built out of beams: a spoke a stab; then a cross; a star and its rim; all of it turning."""
    angle = lambda i, step: (64 - step * i) % 65
    s.dark(-1.4, "dark")
    s.specs(0, 0, "a spoke a stab: one beam, a sixth of a turn on each time", [], look="stab:spoke", raw=stabs(lambda i: m.spec(m.LINE, color=m.BLUE, rotate=angle(i, 11), vmove=150 * (i % 2))))
    s.specs(1, 0, "two spokes a stab, white on the first of each three", [], look="stab:cross",
            raw=stabs(lambda i: m.spec(m.CROSS, color=m.BLUE if i % 3 else m.WHITE, rotate=angle(i, 5), zoom=150 * (i % 2))))
    s.specs(2, 0, "eight spokes, and the rim between them", [], look="stab:star",
            raw=stabs(lambda i: m.spec(m.STAR8, color=m.WHITE if i % 3 == 0 else m.BLUE, rotate=(150, 200)[i % 2]) if i % 2 == 0 else m.spec(m.RING, "arcs", color=m.CYAN, hflip=150)))
    s.specs(3, 0, "twelve spokes and the ring of lamps, turning", [], look="stab:wheel",
            raw=stabs(lambda i: m.spec(m.STAR12, color=m.WHITE, rotate=170 + 8 * i, zoom=150) if i % 2 == 0 else m.spec(m.DASH_RING, "arcs", color=m.GOLD, rotate=220)))


def _hook_1(s: Score) -> None:
    """Bars 4-7: the first telling. The wheel stands there with one seat lit; somebody is alone in it; a bear gets in; two wheels; the number."""
    s.pic(4, 0, "THE WHEEL stands: twelve seats, one of them lit", icons.render(_all(_wheel(12, (0,), 0, False), scale=0.86, dy=14) + [(0, [[-62, -98], [0, 14], [62, -98]])],
                                                                             ("white", "yellow", "blue", "blue"), 330), {11: 70}, sway=False, look="wheel")
    s.icon(4, 2.9, "bubble", 0, NIGHT, "hook, line 1: somebody talking")
    s.icon(5, .35, "bubble", 2, COLD, "hook, line 1: somebody answering", 300)
    s.icon(5, 2.2, "wheel_seat", 0, ("blue", "yellow", "white"), "hook, line 2: the lit seat, close to: one alone in it", 300)
    s.icon(6, .2, "wheel_seat", 1, ("blue", "yellow", "white"), "hook, line 2: a teddy bear beside them", 310)
    s.beam(6, 2.0, "scissor", m.BLUE, m.WHITE, 0, 2.6, note="hook, line 3: everybody else crosses and is gone")
    s.pic(7, .75, "hook, line 3: two wheels side by side, turning over", two_wheels(("blue", "yellow", "blue", "blue"), ("white", "yellow", "white", "white")), {8: 150}, look="wheels")
    s.title(7, 2.6, 0)


def _verse_1(s: Score) -> None:
    """Bars 8-23. Voice and sub: nothing but pictures, on the words. Blue and white, amber for company."""
    b, w = NIGHT, BULBS
    s.icon(8, 0, "hand", 0, w, "verse 1, line 1, the sub comes in: a palm held up", 300)
    s.icon(8, 1.3, "stopwatch", 1, w, "verse 1, line 1: a stopwatch", 280)
    s.icon(8, 3.2, "week_page", 0, ("blue", "yellow"), "verse 1, line 1: a page of the calendar", 280)
    s.icon(9, 1.0, "full_house", 0, b[:1] + ("yellow",), "verse 1, line 2: a house with everybody in it", 300)
    s.icon(9, 2.4, "full_house", 1, ("white", "yellow"), "verse 1, line 2: they jump", 310)
    s.icon(10, .25, "boombox", 0, w, "verse 1, line 3: a boombox", 300)
    s.icon(10, 2.3, "boombox", 1, ("yellow", "white"), "verse 1, line 3: turned up", 310)
    s.icon(10, 3.4, "dancer", 3, w, "verse 1, line 4: bouncing", 300, struts=None)
    s.icon(11, .7, "question", 1, b, "verse 1, line 4: a question mark", 270)
    s.icon(11, 2.2, "hourglass", 1, w, "verse 1, line 4: the sand running", 290, {8: 150})
    s.icon(11, 3.7, "ecg", 2, b, "verse 1, line 5: a flat line", 320)
    s.pic(12, 1.2, "THE WHEEL as a clock, no patience: its lit seat racing round", wheel(seats=8), {6: 215}, look="wheel")
    s.icon(12, 2.75, "thermometer", 1, b, "verse 1, line 5: a thermometer", 290)
    s.icon(13, .8, "growing_nose", 1, w, "verse 1, line 6: a nose that grows", 300)
    s.icon(13, 2.5, "lion", 1, ("yellow", "white"), "verse 1, line 6: a lion roars", 310)
    s.icon(14, .1, "door", 2, w, "verse 1, line 7: a door, open", 300)
    s.pic(14, 1.35, "verse 1, line 7: two houses", P("lit_house", 0, w, 150, x=-165) + P("lit_house", 0, ("yellow", "white"), 150, x=165), {11: 130}, look="icon:lit_house")
    s.icon(14, 2.75, "palm", 0, b, "verse 1, line 7: a palm on the strip", 300)
    s.icon(15, .5, "volcano", 0, w, "verse 1, line 8: a volcano, smoking", 310)
    s.icon(15, 2.75, "volcano", 1, w, "verse 1, line 8: up it goes", 325)
    s.beam(16, .2, "liquid", m.CYAN, m.WHITE, 0, 1, note="verse 1, line 9: one sheet rippling")
    s.icon(16, 1.5, "smartphone", 1, w, "verse 1, line 9: a phone buzzing", 280)
    s.icon(16, 2.9, "envelope", 1, w, "verse 1, line 9: a message", 280)
    s.icon(17, .75, "many_heads", 0, b, "verse 1, line 10: three heads on one serpent", 310)
    s.icon(17, 2.6, "bye_hand", 1, w, "verse 1, line 10: a wave goodbye", 290)
    s.icon(18, .05, "cash", 1, w, "verse 1, line 11: money", 300)
    s.icon(18, 1.3, "people", 1, ("white", "yellow"), "verse 1, line 11: friends", 300)
    s.icon(18, 2.7, "gift_box", 1, w, "verse 1, line 11: a present", 280)
    s.icon(19, .4, "full_house", 1, ("yellow", "white"), "verse 1, line 12: the house, full again", 320)
    s.pic(19, 3.0, "THE WHEEL, dark but for one small light", wheel(("blue", "yellow", "blue", "blue"), (3,)), {6: 150}, look="wheel")
    s.icon(20, 1.7, "week_page", 1, ("blue", "yellow"), "verse 1, line 13: the last day of the week ringed", 290)
    s.icon(20, 3.0, "champagne", 1, w, "verse 1, line 13: a cork flies", 290)
    s.icon(21, .4, "two_faces", 0, b, "verse 1, line 14: a sad face", 290, {11: 120})
    s.icon(21, 2.3, "teardrop", 1, COLD, "verse 1, line 14: a tear", 270)
    s.icon(22, .75, "eyes", 0, NIGHT, "verse 1, line 15, the sub gone: a pair of eyes in the dark", 310)
    s.icon(22, 2.75, "crystal_ball", 1, b[:1] + ("yellow",), "verse 1, line 15: a crystal ball", 290)
    s.title(23, .5, 1)
    s.pic(23, 2.2, "verse 1, line 16: two of them, back to back", P("person", 0, ("white", "white"), 270, x=-95) + P("person", 1, ("yellow", "yellow"), 270, x=95, mirror=True) + legs("blue"),
          {11: 110}, look="icon:person")
    s.icon(23, 3.6, "hand", 0, w, "verse 1, line 16: a palm held up", 290)


def _haze(s: Score) -> None:
    """Bars 24-31: beams and nothing else, while everything swells. The same story told in light: a lone beam, a second beside it. Then the
    shouts: thrown from the left, answered from the right, one beam, two, up to seven; the riser; the gasp."""
    s.pic(24, 1.6, "haze: one blue beam, turning", m.segs([((-330, -120), (330, 120))], "blue"), {6: 150}, look="haze:one")
    s.lib(24, 3.0, "haze:light_sheet_sweep", ("blue", "cyan"), "haze, line 1: a sheet of light sweeping the room")
    s.lib(25, .4, "haze:scissor_planes", ("blue", "cyan"), "haze, line 1: planes that open and shut")
    s.pic(25, 2.2, "haze, line 2: one amber beam, alone", m.segs([((-110, -330), (-110, 330))], "yellow"), {8: 150}, look="haze:alone")
    s.pic(26, .2, "haze, line 2: a second beside it", m.segs([((-110, -330), (-110, 330)), ((110, 330), (110, -330))], "yellow") + m.segs([((-330, -300), (330, -300))], "blue"),
          {11: 110}, look="haze:together")
    s.lib(26, 2.0, "haze:three_planes", ("blue", "white"), "haze, line 3: three planes tilting")
    s.lib(27, .1, "haze:fan_swing", ("cyan", "blue"), "haze, line 3: a fan swinging")
    s.lib(27, 1.8, "haze:sunburst_breathe", ("yellow", "white"), "haze, line 4: the wheel again, only its spokes", {6: 190})
    for i, n in enumerate(SHOUTS[:12]):
        side = 1 if i % 2 else -1
        beams = 1 + i // 2 + (i >= 8)
        s.pic(24 + n, 0, f"haze, {'the answer' if i % 2 else 'the shout'}: {beams} beam{'s' * (beams > 1)} from the {'right' if i % 2 else 'left'}",
              throw(side, beams, ("yellow", "white") if i % 2 else ("blue", "cyan")), {11: 130 + 8 * i}, look="haze:throw")
    s.specs(31, .25, "RISER: the spokes, faster and faster", [], look="riser",
            raw=G.riser(lambda i: m.spec(m.STAR12 if i % 2 else m.STAR8, color=(m.BLUE, m.WHITE, m.GOLD)[i % 3], rotate=(64 - 7 * i) % 65, zoom=220), 2.05, 0.2, 0.1))
    s.gasp(31, 2.3)


def _drop_1(s: Score) -> None:
    """Bars 32-39: the drums. Blue, white and amber, flat out."""
    s.specs(32, 0, "DROP: every lamp at once: a white star, its ring, amber", [m.spec(m.STAR12, color=m.WHITE, rotate=225, zoom=205), m.spec(m.SUN, "arcs", color=m.GOLD, rotate=235),
                                                                             m.spec(m.STAR12, color=m.BLUE, rotate=245, zoom=215), m.spec(m.SAW_RING, "arcs", color=m.WHITE, rotate=230)], 1, look="hit")
    s.pic(32, 2.3, "THE WHEEL at full speed", wheel(), {6: 235}, look="wheel")
    s.beam(33, .1, "star_strobe", m.BLUE, m.WHITE, 0, 1, note="only its spokes, flashing round a notch at a time")
    s.icon(33, 2.2, "wheel_seat", 0, ("blue", "yellow", "white"), "hook, line 2: one alone in the seat, which swings right round", 320, {8: 160})
    s.icon(34, .2, "wheel_seat", 1, ("white", "yellow", "white"), "hook, line 2: and the bear", 330, {11: 245})
    s.beam(34, 1.8, "pinwheel", m.WHITE, m.GOLD, 0, 1, "pump", note="hook, line 3: wheels thrown off")
    s.lib(34, 3.25, "logo:knot_halo", ("white", "yellow"), "the A-Knot in a ring of bulbs, turning like a coin", {8: 190})
    s.pic(35, 1.0, "hook, line 3: two wheels side by side, turning over", two_wheels(("white", "yellow", "yellow", "white"), ("yellow", "white", "white", "yellow")), {8: 195}, look="wheels")
    s.title(35, 2.5, 2)
    s.lib(36, 0, BUILTINS[36], ("blue", "white"), "THE YEARS GO: the projector's own calendar, its pages flying, two bars", beats=8)
    s.beam(38, 0, "star_strobe", m.WHITE, m.BLUE, 1, 1, note="its lamps, on and off")
    for i, (n, beat) in enumerate(((38, 1.5), (38, 2.5), (38, 3.5), (39, .5), (39, 1.5), (39, 2.5))):
        s.shout(n, beat, i, ("yellow", "white") if i % 2 else ("white", "blue"), 270 + 8 * i, turn=150 + 4 * i)


def _verse_2(s: Score) -> None:
    """Bars 40-55. Voice and sub again, half a bar a line: cold white and cyan, amber only for what is warm."""
    c, b, w = COLD, NIGHT, BULBS
    s.lib(39, 3.95, "logo:knot_hexagon", ("white", "cyan"), "the A-Knot in a six-sided window", {11: 150})
    s.icon(40, 1.4, "people", 0, c, "verse 2, line 1: other people", 290)
    s.icon(40, 3.35, "heart", 1, ("yellow", "white"), "verse 2, line 1: a heart, bigger", 300)
    s.icon(41, .8, "question", 0, c, "verse 2, line 2: a question mark", 290)
    s.icon(41, 2.2, "scribble", 1, c, "verse 2, line 2: a tangle", 300)
    s.icon(42, .9, "open_book", 0, b, "verse 2, line 3: a storybook", 300)
    s.icon(42, 2.6, "sunset", 1, ("yellow", "cyan"), "verse 2, line 3: the sun going down on it", 320)
    s.icon(42, 3.9, "scales", 0, c, "verse 2, line 4: scales", 290, struts=None)
    s.icon(43, 1.1, "scales", 1, w, "verse 2, line 4: they tip", 300)
    s.icon(43, 2.75, "looking_glass", 0, c, "verse 2, line 5: a mirror", 300)
    s.icon(44, .3, "coin", 0, w, "verse 2, line 6: a coin spinning", 260, {8: 200})
    s.icon(44, 1.6, "saxophone", 0, w, "verse 2, line 7: a saxophone", 300)
    s.icon(44, 3.0, "saxophone", 1, ("yellow", "white"), "verse 2, line 7: a note out of it", 315)
    s.icon(45, .9, "new_hair", 1, c, "verse 2, line 8: a great deal of hair", 300)
    s.icon(45, 2.45, "door", 1, c, "verse 2, line 9: a door, ajar", 300)
    s.pic(46, .9, "THE WHEEL, all its lamps out but one, going round without them", wheel(("cyan", "yellow", "blue", "blue"), (6,)), {6: 205}, look="wheel")
    s.icon(46, 3.1, "gliding_swan", 1, c, "verse 2, line 10: a swan", 310)
    s.icon(47, .8, "alarm_clock", 0, w, "verse 2, line 11: a clock ticking", 280)
    s.icon(47, 2.2, "wedge_car", 3, c, "verse 2, line 12: a very low car", 310, {11: 120})
    s.icon(48, .9, "people", 2, ("white", "yellow"), "verse 2, line 13: company", 300)
    s.pic(48, 2.5, "verse 2, line 14: three seats, three names", [p for i, x in enumerate((-215, 0, 215)) for p in icons.render(
        [(0, [[-84, 42], [0, 84], [84, 42], [-84, 42]]), (0, [[-84, -30], [84, -30], [60, -84], [-60, -84], [-84, -30]]), (1, _arc(0, 6, 22, 22, -90, 270, 7)), (0, [[0, 84], [0, 330]])],
        (("white", "cyan", "white")[i], "yellow"), 98, x=x, y=(-60, 20, -60)[i])], {11: 140}, look="seats")
    s.icon(49, .8, "parent_and_child", 2, ("white", "yellow"), "verse 2, line 15: family", 300, {11: 140})
    s.icon(49, 3.3, "thinking_head", 0, c, "verse 2, line 16: thinking about it", 300)
    s.icon(50, .5, "question", 2, c, "verse 2, line 16: who knows", 290, {8: 165})
    s.icon(50, 2.4, "cash", 1, c, "verse 2, line 17: money", 300)
    s.icon(50, 3.7, "room", 0, b, "verse 2, line 17: an empty room", 300)
    s.icon(51, 1.5, "heart", 2, c, "verse 2, line 18: a heart, cracked", 290)
    s.icon(51, 3.0, "two_faces", 0, c, "verse 2, line 19: a sad face", 290, {11: 130})
    s.icon(52, .3, "laugh", 1, ("yellow", "white"), "verse 2, line 19: laughing anyway", 310)
    s.pic(52, 1.9, "verse 2, line 20: pines, close together", pines(("cyan", "white", "cyan", "white")), {11: 170}, look="pines")
    s.icon(53, .1, "log_cabin", 1, ("white", "yellow", "cyan"), "verse 2, line 20: a cabin", 310, struts="cyan")
    s.icon(53, 1.4, "yapping_dog", 1, ("white", "yellow"), "verse 2, line 21: a dog, yapping", 300)
    s.icon(53, 2.8, "sun", 1, ("yellow", "white"), "verse 2, line 21: glad of it", 290)
    s.icon(54, .3, "two_links", 1, ("yellow", "white"), "verse 2, line 22: two links of a chain", 310)
    s.icon(54, 1.9, "wheel_seat", 2, ("cyan", "yellow", "white"), "verse 2, line 22: the two of them, heads together", 310, struts="cyan")
    s.icon(54, 3.5, "dizzy", 1, c, "verse 2, line 23: a head in a spin", 290)
    s.icon(55, 1.2, "handshake", 1, ("white", "yellow"), "verse 2, line 23, the sub gone: a firm grip", 330)
    s.icon(55, 2.5, "question", 3, c, "verse 2, line 24: a question mark", 270)
    s.icon(55, 3.65, "hand", 0, w, "verse 2, line 24: a palm held up", 290, struts=None)


def _hook_4(s: Score) -> None:
    """Bars 56-59: bare. The wheel has stopped; this time it is the bear who waits, and somebody comes."""
    s.pic(56, 1.7, "THE WHEEL, stopped, the lit seat at the bottom, the A-Knot for its hub", icons.render(_wheel(8, (4,), hub=False, rim=16, open_to=52), ("white", "yellow", "blue", "blue"), 330) +
          brand.knot("white", size=230, budget=58), {11: 70}, sway=False, look="logo:in the wheel")
    s.icon(57, .3, "bubble", 1, COLD, "hook, line 1: whatever is said", 300)
    s.icon(57, 2.2, "wheel_seat", 4, ("blue", "yellow", "white"), "hook, line 2: the bear, alone", 310)
    s.icon(58, .2, "wheel_seat", 2, ("white", "yellow", "white"), "hook, line 2: not any more: a heart over the two of them", 325)
    s.beam(58, 2.0, "orbit", m.BLUE, m.CYAN, 0, 2.5, note="hook, line 3: everybody else goes round")
    s.icon(59, .7, "couple", 0, ("white", "yellow"), "hook, line 3: side by side", 310, {11: 130})
    s.title(59, 2.4, 3)
    for i, (n, beat) in enumerate(((59, 3.5), (60, .5), (60, 1.5))):
        s.shout(n, beat, i, ("yellow", "white") if i % 2 else ("white", "blue"), 280)


def _midnight(s: Score) -> None:
    """Bars 60.6-63: twelve shouts, twelve hours. The wheel is a clock; it strikes twelve on the last shout, and then the music gasps."""
    for h in range(1, 13):
        n = 60 + (1.5 + h) / 4
        s.pic(n, 0, f"THE CLOCK: {h} o'clock" + (": MIDNIGHT" if h == 12 else ""), clock(h), {11: 60 + 11 * h}, sway=False, look="clock", hour=h)
    s.gasp(63, 2.3)


def _rainbow(s: Score) -> None:
    """Bars 64-71: every seat on the wheel lit, a colour each. The hook's story once more in all of them, then the shouts."""
    R = lambda name, k, size=310, **how: P(name, k, SIX, size, each=True, **how)
    s.specs(64, 0, "THE RAINBOW: midnight: a wheel of every colour bursts open", [m.spec(m.PETALS, "arcs", color=m.OWN, flow=222, rotate=240, zoom=200), m.spec(m.STAR12, color=m.OWN, flow=240, rotate=230),
            m.spec(m.SUN, "arcs", color=m.OWN, flow=250, rotate=245), m.spec(m.PINWHEEL, color=m.OWN, flow=230, rotate=235, zoom=210)], 2, look="hit")
    s.pic(64, 2.3, "THE WHEEL, every seat lit, a colour each, at full speed", rainbow_wheel(), {6: 242}, look="wheel")
    s.beam(65, .1, "tunnel", m.OWN, m.OWN, 0, 2, "rainbow", note="rings rushing out in every colour")
    s.pic(65, 2.2, "the rainbow: line 2: the seat, arms up", R("wheel_seat", 3, 325), {11: 225}, look="icon:wheel_seat")
    s.pic(66, .2, "the rainbow: line 2: thirty beams, spinning", m.radial(30, SIX, 335), {6: 236}, look="star")
    s.beam(66, 1.8, "weave", m.OWN, m.OWN, 1, 2, "rainbow", 6, "the woven lattice in every colour")
    s.lib(66, 3.25, "logo:knot_rainbow", None, "the A-Knot in every colour", {8: 185})
    s.pic(67, 1.0, "the rainbow: line 3: two wheels side by side, turning over", two_wheels(SIX[:4], SIX[2:]), {8: 215}, look="wheels")
    s.title(67, 2.5, 4)
    fan = lambda side, k: throw(side, 7, SIX[k % 6:] + SIX[:k % 6])
    for i, n in enumerate(SHOUTS):
        n, side, who = 64 + n, 1 if i % 2 else -1, "the answer" if i % 2 else "the shout"
        if i < 5:
            s.pic(n, 0, f"the rainbow: {who}: a palm held up, a beam behind it", P("hand", 0, (SIX[i % 6], "white"), 300, x=side * 130, mirror=side < 0) +
                  m.segs([((-side * (320 - 60 * j), -325), (-side * (60 + 90 * j), 325)) for j in range(3)], SIX[(i + 3) % 6]), {11: 215}, look="shout")
        elif i < 9:
            s.pic(n, 0, f"the rainbow: {who}: seven beams from the {'right' if i % 2 else 'left'}", fan(side, i), {7 + i % 2: 200}, look="haze:throw")
        elif i < 13:
            s.pic(n, 0, f"the rainbow: {who}: thirty beams, a notch round", m.radial(28, SIX[i % 6:] + SIX[:i % 6], 335, turn=6 * i), {6: (180, 245)[i % 2]}, look="star")
        else:
            s.pic(n, 0, f"the rainbow: {who}: fans from every corner", art.combine(m.corner_fans(3, SIX[i % 3:]), m.corner_fans(3, SIX[2 - i % 2:], bottom=False)), {7: 200 + 20 * (i % 2)}, look="lattice")
    s.beam(71, 3.05, "burst", 0, 0, 1, 1.6, note="the last of the colour, a cut a sixteenth")


def _years(s: Score) -> None:
    """Bars 72-75: only the answers are left, one every half bar. The years run back to the one that starts tonight, and the credit."""
    for (n, beat), year, colors in zip(((72, .6), (72, 2.5), (73, .5), (73, 2.5)), (TITLE, "2505", "2105", "2027"),
                                       (("cyan", "blue"), ("blue", "white"), ("white", "cyan"), ("yellow", "white"))):
        extra = m.rays_round(12, "yellow", 270, 332) if year == "2027" else m.sheets((-235, 235), "blue")
        s.pic(n, beat, f"THE YEARS run back: {year}", number(year, colors, 200, width=255 if year == "2027" else 315) + extra, {11: 130}, text=year, look="year")
    s.pic(74, .5, "credit: CHILDISH", m.lettering("CHILDISH", "Futural", "aqua", 200, budget=80, width=315) + m.sheets((-200, 200), "blue"), {11: 125}, text="CHILDISH", look="credit")
    s.pic(74, 2.5, "credit: GAMBINO", m.lettering("GAMBINO", "Futural", "champagne", 200, budget=90, width=315) + m.sheets((-200, 200), "blue"), {11: 125}, text="GAMBINO", look="credit")
    s.pic(75, .75, "credit: CHILDISH GAMBINO", m.stacked(["CHILDISH", "GAMBINO"], "Futural", "champagne", 150), {11: 110}, text="CHILDISH GAMBINO", look="credit")


def _home(s: Score) -> None:
    """Bars 76-80: the drums stop and the music box is alone again. A ring of lamps; the wheel; the seat for two; the number. On the tone the
    lamps go out. Children's voices: the bear, by itself, waves, and both paws up; dark."""
    s.lib(76, 0, BUILTINS[76], None, "THE LAMPS: the projector's own ring of lights, turning, two bars", beats=8)
    s.icon(78, 0, "ferris_wheel", 1, ("blue", "yellow", "white"), "THE WHEEL on its legs, one seat lit, as it began", 325, struts=None)
    s.icon(78, 2.0, "wheel_seat", 2, ("blue", "yellow", "white"), "the two of them, heads together", 320, struts=None)
    s.title(79, .75, 5)
    s.dark(bar(80), "the tone: the lamps go out")
    s.icon(80, 1.3, "teddy_bear", 1, ("yellow", "white"), "the children: the bear waves", 290, {11: 100}, struts=None)
    s.icon(80, 2.7, "teddy_bear", 2, ("yellow", "white"), "the children: both paws up", 300, {11: 140}, struts=None)
    s.dark(bar(80, 3.7), "dark")


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures, which some of these are)
    s = Score(slots(lyrics))
    for part in (_built, _hook_1, _verse_1, _haze, _drop_1, _verse_2, _hook_4, _midnight, _rainbow, _years, _home):
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show, checked and timed."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


def sheet(path: str, first: float = 0, end: float = 99, tile: int = 190, cols: int = 9) -> str:
    """Every drawn frame of bars first..end, straight from the cues, with where it lands."""
    from PIL import Image, ImageDraw
    frames = [c for c in cues() if c.kind == show.FRAME and bar(first) - .01 <= c.at < bar(end)]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 16)))
    d, k = ImageDraw.Draw(img), tile / 700
    for i, c in enumerate(frames):
        ox, oy = i % cols * tile, i // cols * (tile + 16)
        for a, b in zip(c.points, c.points[1:]):
            if b[2]:
                d.line([ox + (a[0] + 350) * k, oy + (350 - a[1]) * k, ox + (b[0] + 350) * k, oy + (350 - b[1]) * k], fill=art.PREVIEW_RGB[b[2]], width=2)
        b = (c.at - BAR0) / BAR
        d.text((ox + 4, oy + tile), f"{int(b)}.{b % 1 * 4:.1f} {c.look[:16]} {len(c.points)}", fill=(200, 200, 200))
        d.rectangle([ox, oy, ox + tile - 1, oy + tile + 15], outline=(50, 50, 60))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    if "--slots" in sys.argv:
        print(slot_report())
    elif "--sheet" in sys.argv:
        at = sys.argv.index("--sheet") + 1
        print(sheet(sys.argv[at], *map(float, sys.argv[at + 1:at + 3])))
    else:
        for cue in cues("" if "--ours" in sys.argv else None):
            print(f"{cue.at:7.2f}  {where(cue.at):50}  slack {cue.slack:5.2f}  {cue.label}")
