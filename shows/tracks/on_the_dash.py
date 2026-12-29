"""On the Dash: a getaway, seen from the driver's seat.

140 BPM grime, bar 0 at 1.067 s. A police message over sirens, then the bass at bar 7. It hits again at bars 26, 34, 50,
59, 63, 83, 91 and 95, nearly always after one bar with the bass out.

The story is in the mirror. A police car fills it at the start; each time the line about getting away comes round it is
smaller, and after the last chorus the mirror is empty. The rest is the car: the view over the wheel, the car side-on
with its tyres smoking, the open boot, lanes taken in a zigzag. From bar 91 everything has every colour.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/jj-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "On the Dash"
ARTIST = "manicminidisc626"
CREDITS = ((99.5, "MANIC MINIDISC"), (102, "ON THE DASH"))
AUDIO = "music/jj.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "jj-lyrics.txt"
DURATION = 182.92
BPM, BAR0 = 140.0, 1.067
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (7, 26, 34, 50, 59, 63, 83, 91, 95)
PEAK = 91
GAPS = (range(-1, 1), range(25, 26), range(33, 34), range(49, 50), range(58, 59), range(62, 63), range(82, 83),
        range(90, 91), range(94, 95), range(98, 107))
SECTIONS = [(-1, "wanted"), (7, "the run"), (26, "chorus 1"), (34, "foot down"), (42, "side street"), (50, "hatchback"),
            (59, "chorus 2"), (66, "back roads"), (74, "engine off"), (83, "the race"), (91, "chorus 3"), (98, "gone")]
HARD_SECTIONS = {"the run", "chorus 1", "foot down", "hatchback", "chorus 2", "back roads", "the race", "chorus 3"}
END = 181.8


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "wanted")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def getaway_mirror(k: int = 0) -> list:
    """A rear-view mirror: 0 a police car filling it, 1 further back, 2 only its light, 3 an empty road."""
    k %= 4
    out = [(1, [[-84, 46], [84, 46], [97, 30], [92, -44], [76, -56], [-76, -56], [-92, -44], [-97, 30], [-84, 46]]),
           (1, [[-9, 46], [-6, 84], [6, 84], [9, 46]])]
    if k == 3:                                                       # nobody: a road going back to the sky line
        return out + [(1, [[-80, 6], [80, 6]]), (1, [[-54, -48], [-8, 6]]), (1, [[54, -48], [8, 6]]),
                      (1, [[0, -46], [0, -30]]), (1, [[0, -18], [0, -8]])]
    size, y = ((.62, -8), (.36, -4), (.17, 0))[k]
    car = [(1, [[-62, -40], [-66, -4], [-44, 8], [-30, 40], [30, 40], [44, 8], [66, -4], [62, -40], [-62, -40]]),
           (0, [[-20, 42], [-20, 58], [20, 58], [20, 42]])]
    if k == 0:
        car += [(1, _arc(x, -14, 10, 9, 0, 360, 6)) for x in (-44, 44)]
    out += [(c, _move(s, scale=size, dy=y)) for c, s in car]
    top = y + 62 * size
    rays = ((0, 1), (.8, .6), (-.8, .6)) if k < 2 else ((.9, .5), (-.9, .5), (0, 1))
    return out + [(0, [[x * 14 * size + x * 6, top + r * 2], [x * 34 * size + x * 6, top + r * 18 * size + 2]]) for x, r in rays]


def dash_view(k: int = 0) -> list:
    """Over the wheel at the road: 0 straight on, 1 into a left-hander, 2 into a right-hander."""
    k %= 3
    turn, bend = ((0, 0), (32, -46), (-32, 46))[k]
    a = [math.radians(turn + d) for d in (90, 210, 330)]
    out = [(1, [[-98, -8], [-70, 2], [70, 2], [98, -8]]), (0, _arc(0, -50, 46, 46, 0, 360, 14))]
    out += [(0, [[0, -50], [46 * math.cos(t), -50 + 46 * math.sin(t)]]) for t in a]
    out += [(1, [[s * 74, 6], [s * 34 + bend * .3, 44], [s * 10 + bend, 84]]) for s in (-1, 1)]
    return out + [(1, [[bend * .06, 14], [bend * .16, 30]]), (1, [[bend * .42, 48], [bend * .66, 62]])]


def getaway_car(k: int = 0) -> list:
    """A hatchback side-on: 0 waiting, 1 its tyres spinning and smoking, 2 nose up and gone."""
    k %= 3
    body = [[-78, -28], [-82, 4], [-70, 34], [-20, 38], [14, 8], [66, 0], [80, -12], [80, -28], [-78, -28]]
    car = [(0, body), (1, [[-64, 8], [-58, 26], [-24, 28], [-4, 8], [-64, 8]]), (1, [[-36, 8], [-36, 28]])]
    car += [(1, _arc(x, -30, 17, 17, 0, 360, 9)) for x in (-48, 50)]
    if k == 0:
        return car + [(0, [[-96, -49], [96, -49]])]
    if k == 1:
        return car + [(0, [[-96, -49], [96, -49]]), (1, [[-54, -40], [-42, -20]]), (1, [[44, -40], [56, -20]]),
                      (1, [[-66, -44], [-84, -40], [-80, -24], [-94, -18], [-92, 0], [-99, 10]])]
    lean = math.radians(9)
    car = [(c, [[x * math.cos(lean) - y * math.sin(lean) + 12, x * math.sin(lean) + y * math.cos(lean) + 8] for x, y in s]) for c, s in car]
    return [(c, _move(s, scale=.9, dx=6)) for c, s in car] + [(1, [[-98, y], [-98 + w, y]]) for y, w in ((34, 22), (10, 16), (-60, 60), (-74, 100))]


def open_boot(k: int = 0) -> list:
    """The car from behind: 0 the boot shut, 1 open with a bag in it."""
    k %= 2
    out = [(0, [[-72, -56], [-76, -6], [-60, 10], [60, 10], [76, -6], [72, -56], [-72, -56]]),
           (1, [[-70, -14], [-50, -14], [-50, -28], [-70, -28]]), (1, [[70, -14], [50, -14], [50, -28], [70, -28]]),
           (1, [[-22, -38], [22, -38], [22, -50], [-22, -50], [-22, -38]]),
           (0, [[-58, -56], [-58, -74], [-38, -74], [-38, -56]]), (0, [[58, -56], [58, -74], [38, -74], [38, -56]])]
    if k == 0:
        return out + [(0, [[-60, 10], [-42, 54], [42, 54], [60, 10]]), (1, [[-44, 16], [-32, 44], [32, 44], [44, 16], [-44, 16]])]
    return out + [(0, [[-60, 10], [-56, 86], [56, 86], [60, 10]]), (1, [[-32, 10], [-36, 38], [36, 38], [32, 10]]),
                  (1, [[-14, 38], [-10, 54], [10, 54], [14, 38]])]


def zigzag_lanes(k: int = 0) -> list:
    """Three lanes from above and the line somebody took through them: 0 half way, 1 all the way."""
    k %= 2
    out = [(1, [[x, -96], [x * .72, 96]]) for x in (-84, 84)]
    out += [(1, [[x * (1 - .28 * (y + 96) / 192), y], [x * (1 - .28 * (y + 124) / 192), y + 28]]) for x in (-28, 28) for y in (-88, -30, 28)]
    path = [[-54, -92], [-50, -58], [46, -34], [44, -4], [-44, 16], [-42, 42]] + ([[36, 58], [34, 74]] if k else [])
    x, y = path[-1]
    return out + [(0, path), (0, [[x - 9, y], [x - 9, y + 22], [x + 9, y + 22], [x + 9, y], [x - 9, y]])]


def wanted_poster(k: int = 0) -> list:
    """A poster on a nail: 0 nobody knows the face, 1 a grin under a flat cap."""
    k %= 2
    out = [(1, [[-60, 84], [60, 84], [60, -92], [-60, -92], [-60, 84]]), (1, [[-40, 66], [40, 66]]), (1, [[-40, -74], [40, -74]])]
    out += [(0, _arc(0, 4, 30, 34, 0, 360, 12)), (0, [[-46, -56], [-34, -40], [-12, -32], [12, -32], [34, -40], [46, -56]])]
    if k == 0:
        return out + [(1, [[-10, 14], [-8, 24], [4, 26], [11, 16], [6, 6], [0, 0], [0, -7]]), (1, [[0, -15], [0, -18]])]
    return out + [(1, [[-34, 24], [-28, 44], [14, 48], [32, 30], [50, 24], [-34, 24]]), (1, _arc(0, -6, 16, 13, 200, 340, 5)),
                  (1, [[-14, 10], [-8, 10]]), (1, [[8, 10], [14, 10]])]


def air_trainer(k: int = 0) -> list:
    """A running shoe with a bubble in its heel: 0 on the floor, 1 pushing down."""
    k %= 2
    dy = -8 * k
    out = [(0, [[-82, -34], [-84, 40 + dy], [-46, 44 + dy], [-34, 22 + dy], [6, 6 + dy], [60, -8], [86, -22], [88, -36]]),
           (1, [[-82, -34], [88, -36], [84, -56], [-84, -56], [-82, -34]]), (0, _arc(-52, -45, 20, 6 + k, 0, 360, 8)),
           (1, [[-62, 8 + dy], [-30, -14], [44, -4 + dy]])]
    return out + [(1, [[x, y + dy], [x + 12, y + 15 + dy]]) for x, y in ((-26, 6), (-10, 0), (6, -6))]


def storm_palm(k: int = 0) -> list:
    """An open hand with a small storm standing in it: the lightning in, then out."""
    k %= 2
    out = [(1, [[-70, -40], [-84, -14], [-74, -8], [-48, -34], [38, -34], [72, -12], [82, -20], [44, -60], [30, -76], [-34, -76], [-70, -40]]),
           (0, [[-44, 34], [-58, 46], [-46, 64], [-26, 64], [-14, 82], [14, 80], [24, 64], [46, 64], [54, 44], [40, 34], [-44, 34]])]
    bolt = [[4, 34], [-10, 8], [6, 10], [-6, -22]]
    return out + ([(1, bolt)] if k == 0 else [(1, _move(bolt, dx=-18)), (1, _move(bolt, dx=22))])


PICTURES = {
    "getaway_mirror": icons.Icon(getaway_mirror, 4, {11: 40}, "a police car in the mirror, further back each step, then gone"),
    "dash_view": icons.Icon(dash_view, 3, {11: 60}, "the road over a steering wheel, straight, left, right"),
    "getaway_car": icons.Icon(getaway_car, 3, {11: 60}, "a hatchback waiting, spinning its wheels, then gone"),
    "open_boot": icons.Icon(open_boot, 2, {11: 40}, "a car from behind, its boot shut, then open with a bag in it"),
    "zigzag_lanes": icons.Icon(zigzag_lanes, 2, {11: 40}, "a zigzag path through three lanes of a road"),
    "wanted_poster": icons.Icon(wanted_poster, 2, {11: 40}, "a wanted poster with a question mark, then a grin and a cap"),
    "air_trainer": icons.Icon(air_trainer, 2, {11: 60}, "a running shoe, then pressing down on its air bubble"),
    "storm_palm": icons.Icon(storm_palm, 2, {11: 40}, "a storm cloud with lightning held in an open hand"),
}
icons.add(PICTURES, {"getaway_mirror": (3, {"story"}), "dash_view": (3, {"story"}), "getaway_car": (4, {"story"}),
                     "open_boot": (2, {"story"}), "zigzag_lanes": (3, {"story"}), "wanted_poster": (2, {"story"}),
                     "air_trainer": (2, {"story"}), "storm_palm": (3, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

ICE, GOLD, RED = ("cyan", "white"), ("yellow", "white"), ("red", "white")
LEAF, DUSK, POLICE = ("green", "white"), ("purple", "white"), ("blue", "red")
MIRROR, FIRE = ("blue", "white"), ("red", "yellow")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3.
LINES = [
    (1.50, "wanted_poster", 0, ICE, (0, 7, 3)),
    (4.02, "eyes", 0, ICE, (1, 0, 2)),
    (5.52, "clock_tower", 0, GOLD, (1, 7, 1)),
    (7.44, "question", 0, ICE, (2, 4, 1)),
    (9.48, "telephone", 0, RED, (3, 1, 2)),
    (17.04, "wanted_poster", 1, GOLD, (4, 1, 3)),
    (18.42, "dash_view", 0, ICE, (5, 1, 3)),
    (20.34, "lips", 0, RED, (6, 3, 1)),
    (21.78, "shock", 0, GOLD, (8, 1, 1)),
    (24.96, "getaway_mirror", 0, MIRROR, (12, 0, 2)),
    (27.48, "sunglasses", 0, DUSK, (15, 0, 2)),
    (30.24, "clover", 1, LEAF, (18, 1, 1)),
    (33.12, "question", 1, ICE, (134, 1, 3)),
    (34.86, "wanted_poster", 1, GOLD, (22, 0, 3)),
    (36.72, "sun", 1, GOLD, (23, 3, 1)),
    (39.66, "open_boot", 0, LEAF, (26, 3, 4)),
    (41.52, "dash_view", 1, ICE, (27, 3, 3)),
    (48.48, "dash_view", 2, ICE, (25, 3, 3)),
    (49.98, "open_boot", 0, LEAF, (26, 3, 4)),
    (51.60, "wanted_poster", 1, GOLD, (27, 0, 3)),
    (55.32, "dash_view", 1, ICE, (27, 3, 3)),
    (56.82, "open_boot", 1, LEAF, (28, 3, 4)),
    (60.96, "road", 0, ICE, (136, 0, 2)),
    (62.46, "zigzag_lanes", 0, GOLD, (29, 0, 3)),
    (64.02, "skull", 0, RED, (30, 0, 1)),
    (66.54, "ecg", 1, RED, (31, 3, 1)),
    (67.80, "drift_car", 0, GOLD, (32, 1, 2)),
    (69.18, "getaway_car", 1, FIRE, (33, 0, 2)),
    (72.66, "compass", 1, RED, (35, 0, 3)),
    (74.34, "crossroads", 1, LEAF, (36, 0, 3)),
    (76.02, "pin", 0, RED, (37, 0, 2)),
    (77.40, "road", 2, RED, (37, 3, 2)),
    (82.62, "race_car", 0, GOLD, (40, 0, 2)),
    (84.48, "wanted_poster", 1, ICE, (41, 0, 1)),
    (89.22, "air_trainer", 0, ICE, (46, 0, 2)),
    (91.20, "road", 1, GOLD, (50, 0, 2)),
    (92.82, "snake", 1, LEAF, (51, 5, 2)),
    (95.40, "getaway_mirror", 0, MIRROR, (54, 0, 2)),
    (96.54, "bed", 0, DUSK, (55, 0, 1)),
    (99.06, "speedometer", 1, GOLD, (58, 0, 2)),
    (103.56, "getaway_car", 1, FIRE, (63, 1, 1)),
    (106.62, "speaker", 2, RED, (66, 2, 3)),
    (112.50, "getaway_mirror", 1, MIRROR, (72, 0, 2)),
    (113.64, "laugh", 0, GOLD, (73, 1, 1)),
    (115.26, "sound_system", 1, RED, (75, 1, 2)),
    (116.52, "steering_wheel", 0, ICE, (76, 2, 3)),
    (118.86, "storm_cloud", 2, ICE, (82, 0, 3)),
    (120.42, "crown", 0, GOLD, (84, 0, 2)),
    (124.44, "zigzag_lanes", 0, GOLD, (89, 2, 3)),
    (125.70, "tightrope", 2, ICE, (90, 1, 2)),
    (126.84, "sparkles", 0, FIRE, (90, 7, 2)),
    (129.00, "dash_view", 0, DUSK, (91, 1, 3)),
    (130.44, "getaway_car", 1, DUSK, (93, 0, 2)),
    (133.92, "speaker", 1, RED, (96, 2, 3)),
    (135.90, "dash_view", 2, DUSK, (97, 1, 3)),
    (138.36, "zigzag_lanes", 1, GOLD, (100, 0, 2)),
    (139.92, "getaway_mirror", 2, MIRROR, (102, 0, 2)),
    (141.78, "start_lights", 1, RED, (104, 0, 3)),
    (147.06, "night_skyline", 1, DUSK, (113, 0, 2)),
    (149.76, "storm_palm", 1, GOLD, (115, 5, 4)),
    (151.20, "speedometer", 2, RED, (117, 0, 3)),
    (152.82, "race_car", 0, GOLD, (119, 0, 2)),
    (161.52, "speaker", 3, SIX, (126, 2, 3)),
    (167.34, "getaway_mirror", 3, SIX, (132, 0, 2)),
    (168.60, "laugh", 1, SIX, (133, 1, 1)),
]
# Pictures with no words, by bar.
SCENES = {5.6: ("police_siren", 0, POLICE), 105: ("getaway_mirror", 3, ICE)}
# What goes by between the phrases in the loud parts.
PASSING = (("getaway_car", 2), ("police_siren", 1), ("dash_view", 2), ("headlights", 1), ("speedometer", 2), ("start_lights", 2))
HITS = {7: ("getaway_car", 2, FIRE), 26: ("dash_view", 0, ICE), 34: ("police_siren", 1, POLICE), 50: ("headlights", 1, GOLD),
        59: ("getaway_car", 1, FIRE), 63: ("dash_view", 1, ICE), 83: ("start_lights", 2, LEAF), 91: ("getaway_car", 2, SIX),
        95: ("dash_view", 0, SIX)}


def page(lyrics: str | None = None) -> list[list[str]]:
    """The private page as its lines, each a list of words."""
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    rows = [r for _, lines in parse_lyrics(lyrics, tags={})[0] for r in lines]
    return [re.sub(r"[^A-Z0-9' ]", "", r.text.upper().replace("\u2019", "'").replace("-", " ")).split() for r in rows]


def caption(words: list[list[str]], ref: tuple) -> str:
    line, first, count = ref
    return " ".join(words[line][first:first + count]) if line < len(words) else ""


# --- the score ---------------------------------------------------------------------------------------------------

# section -> (drawn colours, the built-in movements in turn)
B, C, W, V, R, Y, N = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD, m.GREEN
BEAMS = {"wanted": (POLICE, B, R, "orbit twin"), "the run": (ICE, C, B, "gate_rush rails weave"),
         "chorus 1": (LEAF, N, W, "weave pinwheel rails star_chase"), "foot down": (FIRE, R, Y, "gate_rush star_chase rails"),
         "side street": (DUSK, V, B, "twin orbit bloom"), "hatchback": (ICE, C, W, "rails scissor weave gate_rush"),
         "chorus 2": (FIRE, R, Y, "pinwheel star_chase gate_rush"), "back roads": (LEAF, N, C, "weave rails scissor"),
         "engine off": (DUSK, V, W, "bloom twin"), "the race": (FIRE, R, W, "gate_rush rails star_chase"),
         "chorus 3": (GOLD, Y, C, "star_chase weave pinwheel gate_rush"), "gone": (ICE, C, W, "twin")}
CALM = "geo:horizon_grid haze:light_sheet_sweep haze:liquid_sky haze:searchlights haze:portal haze:ceiling_and_floor"
HARD = ("haze:scissor_planes reel:lattice_dense geo:star_8_3 reel:corner_beams geo:nested_triangles haze:triangle_corridor "
        "reel:radial_star haze:three_planes geo:moire reel:cross_curtain geo:star_9_4 haze:fan_swing geo:nested_squares")


def _frame(s: m.Score, at: float, name: str, k: int, colours: tuple, text: str, role: str) -> None:
    """A picture whole at `at`, its words under it; alone it takes the whole wall. Fitted to the time there is."""
    icon, each = icons.ICONS[name], colours == SIX
    room = min(145, s.room(at))
    if text:
        scheme = "rainbow" if each else {"yellow": "gold", "purple": "violet"}.get(colours[0], colours[0])
        letters = m.lettering(text, "Futural", scheme, 105, y=-205, budget=room - 40, width=300)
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
    rows += [(bar(n), "impact", colours) for n, colours in HITS.items()]
    for at, role, what in sorted(rows, key=lambda r: r[0]):
        if role != "impact":
            _frame(s, at, *what, role)
            continue
        n, (name, k, colours) = round((at - BAR0) / BAR), what
        points = icons.icon(name, k, colours, 330, each=colours == SIX)
        s.slam(n, f"DROP: {name}", points, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 98):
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
            every = n >= PEAK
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
