"""Buss The Red: a drive told by one traffic light.

175 BPM drum and bass, bar 0 at 0.121 s. Sixteen bars of intro, a verse over almost nothing, and the bass at bar 32. It
comes back at bars 64, 96, 112 and 128, each time after a bar or two without it; bars 80-95 are the hook, stripped bare.

The light is the clock. It is red in the intro, amber as the voice draws near, green when the verse sets off. On the
hook it is red again, and the car goes through it: at bar 80 the light alone, at bar 96 the car under it with every
colour, then again every four bars, closer each time. At the end the light is broken. The verses are what the driver
sees: mirrors, sirens, a fence at seventeen. Every colour at once is kept for bars 96-111.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/buss-the-red-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import timed_lines
from ._melodic import _place

TITLE = "Buss The Red"
ARTIST = "P Money, Whiney"
CREDITS = ((199.9, "P MONEY"), (201.9, "WHINEY"))
AUDIO = "music/buss-the-red.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "buss-the-red-lyrics.txt"
DURATION = 205.012
BPM, BAR0 = 175.002, 0.121
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (32, 64, 96, 112, 128)
PEAK = range(96, 112)                                                # every colour, here only
GAPS = (range(30, 32), range(62, 64), range(94, 96), range(110, 112), range(126, 128), range(143, 160))
SECTIONS = [(-1, "red light"), (16, "green light"), (32, "the come up"), (48, "pulled over"), (64, "hook 1"), (80, "hook, bare"),
            (96, "through the red"), (112, "the raves"), (128, "hook 3"), (143, "lights out")]
HARD_SECTIONS = {"the come up", "pulled over", "hook 1", "through the red", "the raves", "hook 3"}
END = 203.9


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "red light")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def _box(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]


def traffic_light(k: int = 0) -> list:
    """A traffic light: 0 green, 1 amber, 2 red (the lit lamp shines, in the first colour), 3 broken, hanging crooked."""
    k %= 4
    lamps = (56, 4, -48)                                             # red on top, then amber, then green
    out = [(1, [[-34, 88], [34, 88], [34, -80], [-34, -80], [-34, 88]])]
    if k == 3:
        out += [(1, _arc(0, y, 18, 18, 0, 360, 8)) for y in lamps[1:]]
        out += [(0, [[-20, 74], [-4, 58], [-12, 50], [10, 36]]), (0, [[20, 72], [6, 60], [16, 44]])]
        lean = math.radians(-14)
        return [(c, [[x * math.cos(lean) - y * math.sin(lean), x * math.sin(lean) + y * math.cos(lean)] for x, y in s]) for c, s in out] + [
            (0, [[48, 78], [66, 92]]), (0, [[56, 60], [80, 62]]), (0, [[-50, 84], [-64, 98]])]
    lit = lamps[2 - k]
    out += [(1, _arc(0, y, 17, 17, 0, 360, 8)) for y in lamps if y != lit]
    out += [(0, _arc(0, lit, 20, 20, 0, 360, 10)), (0, _arc(0, lit, 9, 9, 0, 360, 6))]
    return out + [(0, [[s * 46, lit + d * 16], [s * 82, lit + d * 34]]) for s in (-1, 1) for d in (-1, 0, 1)]


def red_runner(k: int = 0) -> list:
    """A car and a red light: 0 coming up to the line, 1 going under it, 2 gone, the light behind."""
    k %= 3
    x, s = ((-46, .52), (6, .62), (34, .72))[k]
    y = -44
    body = [[-78, -20], [-80, 6], [-62, 14], [-34, 40], [22, 40], [46, 12], [80, 4], [82, -20], [-78, -20]]
    car = [(1, body), (1, [[-52, 14], [-28, 32], [16, 32], [34, 12]])] + [(1, _arc(w, -22, 16, 16, 0, 360, 6)) for w in (-46, 48)]
    out = [(c, _move(p, scale=s, dx=x, dy=y)) for c, p in car]
    lx = (56, 40, -62)[k]
    out += [(0, [[lx, -68], [lx, 24]]), (1, _box(lx - 14, 24, lx + 14, 92)), (0, _arc(lx, 76, 10, 10, 0, 360, 8)),
            (1, _arc(lx, 56, 7, 7, 0, 360, 4)), (1, _arc(lx, 38, 7, 7, 0, 360, 4))]
    out += [(0, [[lx + a * 20, 76 + b * 8], [lx + a * 36, 76 + b * 18]]) for a in (-1, 1) for b in (0, 1)]
    if k:
        out += [(1, [[-98, h], [-98 + w * k, h]]) for h, w in ((-34, 14), (-52, 22))]
    return out + ([(1, [[-98, -70], [98, -70]])] if k == 0 else [])


def fence_hop(k: int = 0) -> list:
    """Somebody and a garden fence: 0 running at it, 1 a hand on top and over, 2 away on the far side."""
    k %= 3
    fence = [(1, [[x - 9, -80], [x - 9, -4], [x, 10], [x + 9, -4], [x + 9, -80]]) for x in (-8, 18, 44)] + [(1, [[-26, -26], [62, -26]])]
    if k == 0:
        who = [_arc(-62, 48, 11, 12, 0, 360, 8), [[-64, 36], [-72, -10]], [[-88, 10], [-78, 26], [-64, 28], [-48, 12], [-36, 22]],
               [[-94, -38], [-88, -20], [-72, -10], [-52, -26], [-54, -54]]]
    elif k == 1:
        who = [_arc(34, 78, 11, 12, 0, 360, 8), [[26, 68], [-6, 46]], [[24, 64], [28, 38], [20, 12]], [[22, 66], [46, 54], [62, 62]],
               [[-6, 46], [-30, 54], [-54, 40]], [[-6, 46], [-26, 34], [-50, 18]]]
    else:
        fence = [(c, _move(s, dx=-70)) for c, s in fence]
        who = [_arc(62, 34, 11, 12, 0, 360, 8), [[58, 22], [44, -20]], [[30, 0], [40, 14], [56, 14], [74, 0], [86, 10]],
               [[14, -44], [26, -26], [44, -20], [66, -38], [62, -66]]]
    return fence + [(0, s) for s in who]


def turn_arrow(k: int = 0) -> list:
    """A road arrow: 0 bending right, 1 bending left."""
    s = -1 if k % 2 else 1
    path = [[-46, -84], [-46, 8], [-34, 36], [-8, 46], [30, 46], [30, 74], [84, 28], [30, -18], [30, 10], [0, 10], [-8, 2], [-8, -84], [-46, -84]]
    return [(0, [[s * x, y] for x, y in path])]


def handcuffs(k: int = 0) -> list:
    """A pair of handcuffs: 0 locked, 1 one of them sprung open."""
    k %= 2
    ring = lambda x, a, b: [(0, _arc(x, -10, 38, 38, a, b, 12))]
    out = ring(-52, 0, 360) + (ring(52, 0, 360) if not k else ring(52, 150, 400))
    return out + [(1, _box(-66, 28, -38, 44)), (1, _box(38, 28, 66, 44)), (1, _arc(-20, 40, 18, 9, 0, 360, 8)), (1, _arc(20, 40, 18, 9, 0, 360, 8))]


def fridge(k: int = 0) -> list:
    """A tall fridge: 0 shut, 1 open and full."""
    k %= 2
    out = [(0, _box(-44, -84, 40, 88)), (1, [[-34, -84], [-34, -94]]), (1, [[30, -84], [30, -94]])]
    if k == 0:
        return out + [(0, [[-44, 30], [40, 30]]), (1, [[-32, 44], [-32, 72]]), (1, [[-32, -20], [-32, 16]]), (1, _arc(14, 62, 8, 8, 0, 360, 6))]
    out += [(1, [[-44, y], [40, y]]) for y in (42, 2, -40)]
    out += [(0, [[40, 88], [84, 72], [84, -98], [40, -84]]), (1, _box(-32, 42, -18, 70)), (1, _arc(12, 53, 11, 10, 0, 360, 7))]
    return out + [(1, _box(-28, 2, 4, 22)), (1, _arc(-14, -30, 9, 9, 0, 360, 6)), (1, _arc(8, -30, 9, 9, 0, 360, 6))]


def tennis(k: int = 0) -> list:
    """A racket and a ball: 0 the ball coming, 1 hit, away."""
    k %= 2
    out = [(0, _arc(-20, 32, 38, 48, 0, 360, 14)), (0, [[-28, -14], [-22, -34], [-22, -88], [-12, -88], [-12, -34], [-10, -12]])]
    out += [(1, [[x, 32 - h], [x, 32 + h]]) for x, h in ((-38, 40), (-20, 46), (-2, 40))]
    out += [(1, [[-20 - w, y], [-20 + w, y]]) for y, w in ((10, 32), (32, 36), (54, 32))]
    x, y = ((54, 6), (74, 66))[k]
    out += [(0, _arc(x, y, 15, 15, 0, 360, 9)), (1, _arc(x - 14, y, 13, 14, -50, 50, 4))]
    return out + ([(1, [[34, 44 - d], [54, 54 - d]]) for d in (0, 16)] if k else [])


def two_voices(k: int = 0) -> list:
    """A head with voices in it: 0 one speaks, 1 two at once, 2 all of them."""
    k %= 3
    out = [(0, [[-26, -90], [-28, -58], [-54, -30], [-60, 8], [-46, 48], [-10, 68], [30, 58], [50, 28], [50, 6], [64, -20], [50, -24],
                [50, -50], [38, -60], [18, -58], [16, -90]])]
    bubble = lambda x, y, s: [[x - 22 * s, y + 12 * s], [x + 22 * s, y + 12 * s], [x + 22 * s, y - 12 * s], [x - 4 * s, y - 12 * s], [x - 14 * s, y - 24 * s],
                              [x - 14 * s, y - 12 * s], [x - 22 * s, y - 12 * s], [x - 22 * s, y + 12 * s]]
    spots = ((-12, 28, .95), (18, -12, .8), (-30, -16, .7))[:k + 1]
    out += [(1, bubble(x, y, s)) for x, y, s in spots]
    return out + [(1, _arc(66 + 13 * i, 0, 6 + 6 * i, 22 + 13 * i, -45, 45, 4)) for i in range(k)]


def motorway(k: int = 0) -> list:
    """A motorway going under a sign: 0 empty, 1 headlights coming the other way."""
    k %= 2
    out = [(0, [[-96, -84], [-14, 14]]), (0, [[96, -84], [14, 14]]), (0, [[-8, -84], [-2, 14]]), (0, [[8, -84], [2, 14]])]
    out += [(1, [[s * a, -80], [s * b, -58]]) for s in (-1, 1) for a, b in ((52, 44),)] + [(1, [[s * 32, -30], [s * 24, -12]]) for s in (-1, 1)]
    out += [(1, _box(-52, 34, 52, 84)), (1, [[-74, -30], [-74, 58], [-52, 58]]), (1, [[74, -30], [74, 58], [52, 58]]),
            (0, [[-20, 44], [-20, 74], [0, 54], [20, 74], [20, 44]])]
    return out + ([(1, _arc(x, -40, 6, 6, 0, 360, 6)) for x in (-44, -26)] if k else [])


PICTURES = {
    "traffic_light": icons.Icon(traffic_light, 4, {11: 40}, "a traffic light: green, amber, red, then broken"),
    "red_runner": icons.Icon(red_runner, 3, {11: 60}, "a car coming up to a red light, going under it, gone"),
    "fence_hop": icons.Icon(fence_hop, 3, {11: 60}, "somebody running at a fence, over it, away"),
    "turn_arrow": icons.Icon(turn_arrow, 2, {11: 60}, "a road arrow bending right, then left"),
    "handcuffs": icons.Icon(handcuffs, 2, {11: 40}, "handcuffs locked, then one sprung open"),
    "fridge": icons.Icon(fridge, 2, {11: 40}, "a tall fridge shut, then open and full"),
    "tennis": icons.Icon(tennis, 2, {11: 60}, "a tennis racket with the ball coming, then hit away"),
    "two_voices": icons.Icon(two_voices, 3, {11: 60}, "a head with one, two, then three voices in it"),
    "motorway": icons.Icon(motorway, 2, {11: 40}, "a motorway under a sign, empty, then with headlights coming"),
}
icons.add(PICTURES, {"traffic_light": (3, {"story"}), "red_runner": (5, {"story"}), "fence_hop": (3, {"story"}), "turn_arrow": (3, {"story"}),
                     "handcuffs": (3, {"story"}), "fridge": (2, {"story"}), "tennis": (3, {"story"}), "two_voices": (3, {"story"}),
                     "motorway": (3, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

GO, AMBER, STOP = ("green", "white"), ("yellow", "white"), ("red", "white")
ICE, NIGHT, DUSK, POLICE = ("cyan", "white"), ("blue", "white"), ("purple", "white"), ("blue", "red")
FIRE = ("red", "yellow")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3.
LINES = [
    (23.10, "ecg", 1, GO, (0, 3, 3)),
    (27.96, "empty_wallet", 0, GO, (2, 1, 3)),
    (30.06, "handshake", 1, ICE, (3, 4, 3)),
    (31.62, "motorway", 1, GO, (4, 5, 2)),
    (33.96, "cash", 0, GO, (6, 4, 2)),
    (39.48, "tennis", 1, GO, (9, 4, 2)),
    (41.76, "mask", 0, ICE, (11, 1, 3)),
    (47.46, "fridge", 1, ICE, (13, 0, 2)),
    (49.20, "television", 1, NIGHT, (13, 11, 2)),
    (51.93, "lips", 0, STOP, (14, 12, 3)),
    (53.40, "broken_eye", 1, DUSK, (15, 5, 2)),
    (56.64, "race_car", 0, AMBER, (17, 5, 2)),
    (58.20, "police_siren", 0, POLICE, (18, 1, 3)),
    (59.93, "crosshair", 1, STOP, (19, 5, 3)),
    (63.66, "mask", 1, DUSK, (22, 1, 3)),
    (65.10, "question", 1, AMBER, (23, 1, 3)),
    (66.95, "police_siren", 1, POLICE, (24, 1, 3)),
    (69.15, "stop_sign", 0, STOP, (26, 1, 3)),
    (70.65, "question", 0, ICE, (27, 1, 2)),
    (72.10, "laugh", 0, AMBER, (28, 2, 3)),
    (74.56, "hands", 1, ICE, (29, 1, 3)),
    (76.60, "wristwatch", 0, AMBER, (30, 7, 3)),
    (78.00, "repeat", 1, DUSK, (31, 2, 3)),
    (81.34, "handcuffs", 0, STOP, (34, 1, 2)),
    (82.90, "runner", 1, GO, (35, 2, 2)),
    (84.95, "couple", 0, DUSK, (36, 4, 4)),
    # hook 1
    (90.55, "night_skyline", 1, NIGHT, (39, 10, 2)),
    (92.62, "two_voices", 0, DUSK, (40, 6, 4)),
    (94.20, "eyes", 2, STOP, (41, 0, 1)),
    (95.80, "stranger", 1, POLICE, (41, 6, 3)),
    (97.95, "repeat", 0, ICE, (42, 5, 2)),
    (99.95, "fence_hop", 0, GO, (43, 3, 1)),
    (101.30, "fence_hop", 1, GO, (43, 9, 3)),
    (102.78, "steering_wheel", 0, ICE, (44, 2, 2)),
    (103.80, "turn_arrow", 0, AMBER, (44, 7, 1)),
    (104.62, "turn_arrow", 1, AMBER, (44, 11, 1)),
    (106.46, "getaway_mirror", 1, NIGHT, (45, 5, 1)),
    (108.20, "getaway_car", 2, FIRE, (46, 3, 2)),
    (109.83, "traffic_light", 2, STOP, (47, 4, 3)),
    # the hook, bare
    (112.45, "ghost_street", 1, DUSK, (48, 10, 2)),
    (114.50, "two_voices", 1, ICE, (49, 6, 4)),
    (116.10, "eye", 2, STOP, (50, 0, 1)),
    (117.60, "stranger", 2, NIGHT, (50, 6, 3)),
    (119.90, "repeat", 3, DUSK, (51, 5, 2)),
    (121.80, "fence_hop", 0, ICE, (52, 3, 1)),
    (123.17, "fence_hop", 2, ICE, (52, 9, 3)),
    (124.72, "dash_view", 0, NIGHT, (53, 2, 2)),
    (125.72, "turn_arrow", 0, GO, (53, 7, 1)),
    (126.52, "turn_arrow", 1, GO, (53, 11, 1)),
    (128.30, "getaway_mirror", 2, NIGHT, (54, 5, 1)),
    (130.10, "red_runner", 0, STOP, (55, 3, 2)),
    # the raves
    (156.40, "mirror_ball", 1, DUSK, (60, 6, 2)),
    (158.85, "club_turnstile", 1, ICE, (61, 9, 3)),
    (160.45, "gem", 1, AMBER, (62, 5, 3)),
    (162.40, "pint", 0, GO, (63, 1, 2)),
    (163.80, "laugh", 1, AMBER, (63, 8, 3)),
    (166.00, "warning", 0, STOP, (64, 5, 2)),
    (167.40, "eyes", 1, GO, (64, 11, 2)),
    (169.80, "open_book", 1, ICE, (66, 4, 2)),
    (173.85, "stairway", 2, AMBER, (69, 3, 3)),
    # hook 3
    (178.30, "night_skyline", 0, STOP, (71, 10, 2)),
    (180.42, "two_voices", 2, FIRE, (72, 6, 4)),
    (181.95, "eyes", 3, STOP, (73, 0, 1)),
    (183.55, "stranger", 1, POLICE, (73, 6, 3)),
    (185.70, "repeat", 2, AMBER, (74, 5, 2)),
    (187.68, "fence_hop", 0, FIRE, (75, 3, 1)),
    (189.05, "fence_hop", 1, FIRE, (75, 9, 3)),
    (190.55, "steering_wheel", 1, STOP, (76, 2, 2)),
    (191.56, "turn_arrow", 0, STOP, (76, 7, 1)),
    (192.38, "turn_arrow", 1, STOP, (76, 11, 1)),
    (194.20, "getaway_mirror", 3, ICE, (77, 5, 1)),
    (196.02, "red_runner", 2, FIRE, (78, 3, 2)),
    (197.68, "traffic_light", 3, STOP, (79, 4, 3)),
]
# Pictures with no words, by bar: the light before anything starts, then changing.
SCENES = {.75: ("traffic_light", 2, STOP), 5: ("night_skyline", 0, NIGHT), 9: ("headlights", 1, AMBER), 12: ("traffic_light", 2, STOP),
          14: ("traffic_light", 1, AMBER), 15.5: ("traffic_light", 0, GO)}
# What goes by between the phrases in the loud parts.
PASSING = (("traffic_light", 1), ("getaway_car", 2), ("police_siren", 1), ("dash_view", 2), ("speedometer", 2), ("red_runner", 1))
# bar -> picture, step, colours, words
HITS = {32: ("getaway_car", 1, FIRE, None), 64: ("traffic_light", 2, STOP, None), 96: ("red_runner", 1, SIX, (56, 4, 3)),
        100: ("traffic_light", 2, SIX, (57, 0, 3)), 104: ("red_runner", 1, SIX, (58, 0, 3)), 108: ("red_runner", 2, SIX, (59, 0, 3)),
        112: ("speaker", 2, FIRE, None), 128: ("traffic_light", 2, FIRE, None)}


def page(lyrics: str | None = None) -> list[list[str]]:
    """The private page as its sung lines, each a list of words."""
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    return [re.sub(r"[^A-Z0-9' ]", "", text.upper().replace("\u2019", "'").replace("-", " ")).split() for _, text in timed_lines(lyrics)]


def caption(words: list[list[str]], ref: tuple | None) -> str:
    if ref is None or ref[0] >= len(words):
        return ""
    line, first, count = ref
    return " ".join(words[line][first:first + count])


# --- the score ---------------------------------------------------------------------------------------------------

# section -> (drawn colours, the built-in movements in turn)
B, C, W, V, R, Y, N = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD, m.GREEN
BEAMS = {"red light": (STOP, R, W, "twin orbit"), "green light": (GO, N, W, "twin sweep"),
         "the come up": (GO, N, Y, "gate_rush weave rails"), "pulled over": (POLICE, B, R, "star_chase scissor gate_rush"),
         "hook 1": (STOP, R, W, "lattice gate_rush pinwheel"), "hook, bare": (NIGHT, B, W, "orbit twin"),
         "through the red": (FIRE, R, Y, "star_chase gate_rush pinwheel rails"), "the raves": (DUSK, V, C, "weave scissor star_chase"),
         "hook 3": (STOP, R, Y, "gate_rush pinwheel lattice"), "lights out": (NIGHT, B, W, "twin")}
CALM = "haze:light_sheet_sweep geo:horizon_grid haze:searchlights haze:portal haze:liquid_sky haze:ceiling_and_floor"
HARD = ("reel:lattice_dense haze:triangle_corridor geo:star_9_4 haze:scissor_planes reel:radial_star geo:nested_squares "
        "reel:corner_beams haze:three_planes geo:star_8_3 reel:cross_curtain geo:moire haze:fan_swing geo:nested_triangles")


def _frame(s: m.Score, at: float, name: str, k: int, colours: tuple, text: str, role: str) -> None:
    """A picture whole at `at`, its words under it; alone it takes the whole wall. Fitted to the time there is."""
    icon, each = icons.ICONS[name], colours == SIX
    room = min(145, s.room(at))
    if text:
        scheme = "rainbow" if each else {"yellow": "gold", "purple": "violet"}.get(colours[0], colours[0])
        letters = m.lettering(text, "Futural", scheme, 105, y=-205, budget=room - (14 if name == "turn_arrow" else 40), width=300)
        points = m.hard_fit(icons.icon(name, k, colours, 165, 0, 75, each=each), room - len(letters)) + letters
        motion = {11: 40}                                            # words are read: no turning or pulsing
    else:
        points, motion = m.hard_fit(icons.icon(name, k, colours, 270, each=each), room), icon.motion
    s.picture(f"picture: {name}", [(at, points)], motion, text=text or None, role=role, names=(name,))


def _drawn(look, at: float, colours: tuple, k: int, budget: int) -> show.Cue:
    """A library look as one drawn frame, light enough to go out between two others."""
    cue = look.cues(at, grid=G, beats=4, colors=colours, k=k)[0]
    cue.points, cue.label = m.hard_fit(cue.points, budget), f"beams: {look.name}"
    cue.cnf = list(cue.cnf or [0] * 13)
    cue.cnf[5] = 0                                                   # a size pulse cut short shows as a dot
    if not any(cue.cnf):
        cue.cnf[11] = 120
    return cue


def _builtin(built: list, at: float, move: str, a: int, b: int, k: int, beats: float) -> bool:
    """One of the projector's own movements, stepping on the beat, as many steps as there is time to send."""
    steps = getattr(m, move)(a, b, k)
    for count in (8, 4, 3, 2):
        scenes = G.fit(steps[:count], beats)
        cue = show.program(at, f"beams: {move}", scenes)
        cue.scenes = scenes
        if _place(built, cue, "movement"):
            return True
    return False


def cues(lyrics: str | None = None) -> list[show.Cue]:
    from .. import library                                           # it also brings in the pictures other songs drew
    s, words = m.Score(G, bar), page(lyrics)
    rows = [(at, "voice", (name, k, colours, caption(words, ref))) for at, name, k, colours, ref in LINES]
    rows += [(bar(n), "scene", (name, k, colours, "")) for n, (name, k, colours) in SCENES.items()]
    rows += [(bar(n), "impact", hit) for n, hit in HITS.items()]
    for at, role, what in sorted(rows, key=lambda r: r[0]):
        if role != "impact":
            _frame(s, at, *what, role)
            continue
        n, (name, k, colours, ref) = round((at - BAR0) / BAR), what
        if (text := caption(words, ref)):                            # the hook itself: the picture and its words, whole on the beat
            letters = m.lettering(text, "Futural", "rainbow", 120, y=-215, budget=70, width=310)
            points = m.hard_fit(icons.icon(name, k, colours, 210, 0, 70, each=True), 145 - len(letters)) + letters
        else:
            points = m.hard_fit(icons.icon(name, k, colours, 330, each=colours == SIX), 145)
        s.slam(n, f"DROP: {name}", points, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked([text], "Futural", "champagne", 130)
        s._add(show.frame(n, "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 143):
        if any(n in gap for gap in GAPS):                            # the bass is out: only the voice
            continue
        name = section(n)
        colours, a, b, moves = BEAMS[name]
        moves, hard = moves.split(), name in HARD_SECTIONS
        if n % 8 >= 4:
            colours, a, b = colours[::-1], b, a
        pick = lambda i: looks[hard][i % len(looks[hard])]
        if not hard:                                                 # a look every two bars, drawn and built-in by turns
            if n % 2 and any(abs(c.at - bar(n - 1)) < BAR for c in built if getattr(c, "role", "") == "movement"):
                continue
            for beat in (0, 1, 2):
                if n % 4 < 2 and _builtin(built, bar(n, beat), moves[n // 4 % len(moves)], a, b, n % 4, 8):
                    break
                if _place(built, _drawn(pick(n // 2), bar(n, beat), colours, n, 80), "movement"):
                    break
            continue
        turn = (n - max(d for d in DROPS if d <= n)) % 4                                    # the phrases in the loud parts start on the hits
        if turn != 3:                                           # the projector's own movement, a whole bar
            if any(_builtin(built, bar(n, beat), moves[n // 2 % len(moves)], a, b, n % 4, 4) for beat in (0, 1, 2, 3)):
                continue
        if turn == 3:                                                # a picture goes by between the phrases
            every = n in PEAK
            thing, k = PASSING[n // 4 % len(PASSING)]
            points = m.hard_fit(icons.icon(thing, k, SIX if every else colours, 270, each=every), 90)
            if _place(built, show.frame(bar(n), f"picture: {thing}", points, icons.ICONS[thing].motion), "passing"):
                continue
        for beat in (0, 2):                                          # two drawn looks, half a bar each
            for late in (0, 1):
                if _place(built, _drawn(pick(2 * n + beat // 2), bar(n, beat + late), colours, n, 45), "movement"):
                    break
    return show.build(show.chain(built))


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """When each line's picture lands, and its words (or only how long they are)."""
    known, out = page(lyrics), []
    for at, name, k, _, ref in LINES:
        text = caption(known, ref)
        out.append(f"{at:7.2f}  {where(at):26s} {name + ' ' + str(k):18s} {text if words else f'({len(text)} letters)'}")
    return "\n".join(out)


if __name__ == "__main__":
    print(slot_report())
