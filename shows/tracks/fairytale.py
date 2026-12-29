"""Fairytale of New York, The Pogues & Kirsty MacColl: one Christmas Eve inside a snow globe.

It is played by people and not by a machine: a slow, free first part, then a 6/8 waltz from 77.5 s that breathes and has
one stretched bar before the last chorus. So there is no fixed grid. LINES_AT holds measured downbeats, bar() runs
between them, and a bar's inside is counted in six, not in sixteenths. Before bar 50 the bars are only a ruler.

It opens on a snow globe with the city in it and ends on the same globe with two people dancing in it. In between a tree
gets more lights each time it is seen, and a church bell swings on the line about the bells and is the hit that starts
each dance after it (bars 81, 103 and 133). Every colour waits for the last chorus.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/fairytale-lyrics.txt. Without the page the pictures play alone. The insults in the quarrel have no captions.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Fairytale of New York"
ARTIST = "The Pogues, Kirsty MacColl"
CREDITS = ((146, "THE POGUES"), (152, "KIRSTY MACCOLL"), (158, "FAIRYTALE OF NEW YORK"))
AUDIO = "music/fairytale.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "fairytale-lyrics.txt"
DURATION = 272.47
BAR0, BAR = 1.42, 1.5224                                             # the ruler for the free part; the waltz is measured
BPM = 240 / BAR
G = m.Grid(BPM)
# (bar, seconds): downbeats of the waltz
LINES_AT = ((50, 77.54), (54, 83.73), (58, 89.87), (62, 95.88), (66, 101.86), (70, 107.89), (74, 113.89), (78, 120.01),
            (82, 126.08), (86, 132.12), (90, 138.16), (94, 144.14), (98, 150.15), (102, 156.18), (106, 162.39),
            (110, 168.47), (114, 174.69), (118, 180.81), (122, 187.01), (125, 191.62), (126, 193.80), (130, 199.84),
            (134, 205.88), (138, 211.96), (142, 218.04), (146, 224.14), (150, 230.18), (154, 236.28), (158, 242.38),
            (162, 248.44), (166, 254.37), (169, 258.91))
DROPS = (50, 81, 103, 133)
PEAK = 126
GAPS = (range(48, 50), range(125, 126))
SECTIONS = [(-1, "Christmas Eve"), (50, "the band comes in"), (57, "Broadway"), (74, "the bells 1"), (81, "dance 1"),
            (87, "the quarrel"), (96, "the bells 2"), (103, "dance 2"), (109, "dreams"), (126, "the bells 3"),
            (133, "last dance"), (165, "snow")]
HARD_SECTIONS = {"dance 1", "dance 2", "last dance"}
END = 268.0
EIGHTH = 2 / 3                                                       # of a quarter of a bar: six to the bar


def bar(n: float, beat: float = 0) -> float:
    """Seconds of bar n, plus quarters of a bar: along the measured downbeats, at the usual pace outside them."""
    n += beat / 4
    first, last = LINES_AT[0], LINES_AT[-1]
    if n <= first[0]:
        return first[1] - (first[0] - n) * BAR
    for (a, start), (b, stop) in zip(LINES_AT, LINES_AT[1:]):
        if n <= b:
            return start + (n - a) / (b - a) * (stop - start)
    return last[1] + (n - last[0]) * BAR


def _bar_at(t: float) -> float:
    first, last = LINES_AT[0], LINES_AT[-1]
    if t <= first[1]:
        return first[0] - (first[1] - t) / BAR
    for (a, start), (b, stop) in zip(LINES_AT, LINES_AT[1:]):
        if t <= stop:
            return a + (t - start) / (stop - start) * (b - a)
    return last[0] + (t - last[1]) / BAR


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "Christmas Eve")


def where(t: float) -> str:
    n = _bar_at(t)
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def waltz_pair(k: int = 0) -> list:
    """Two people waltzing, hands up on one side; each step is a quarter turn, so they change places."""
    k %= 4
    side = (1, .45, -1, -.45)[k]
    a, b = -30 * side, 30 * side
    out = [(0, _arc(a, 60, 13, 13, 0, 360, 7)), (0, [[a, 47], [a, -8]]), (0, [[a - 15, -78], [a, -8], [a + 15, -78]]),
           (1, _arc(b, 52, 13, 13, 0, 360, 7)), (1, [[b, 39], [b, 2], [b - 27, -66], [b + 27, -66], [b, 2]]),
           (1, [[b - 7, -66], [b - 7, -80]]), (1, [[b + 7, -66], [b + 7, -80]]), (0, [[a, 32], [b, 14]])]
    hand = 74 if side > 0 else -74
    far, near = (b, a) if (b > a) == (hand > 0) else (a, b)
    return out + [(1, [[near, 30], [hand, 40], [far, 26]])]


def church_bell(k: int = 0) -> list:
    """A big bell: 0 hanging still, 1 swung to the right, 2 swung to the left, ringing."""
    k %= 3
    lean = (0, 24, -24)[k]
    shell = [[-62, -52], [-44, -30], [-38, 14], [-22, 44], [0, 52], [22, 44], [38, 14], [44, -30], [62, -52], [-62, -52]]
    parts = [(0, shell), (0, _arc(0, 62, 10, 10, 0, 360, 6)), (1, [[-41, -22], [41, -22]])]
    out = [(r, _move(s, turn=lean, dy=4)) for r, s in parts]
    out.append((1, _arc(-lean * 1.1, -66, 11, 11, 0, 360, 7)))
    if k:
        for s in (-1, 1):
            out += [(1, [[s * 80, 34], [s * 95, 46]]), (1, [[s * 84, 8], [s * 98, 8]])]
    return out


def xmas_tree(k: int = 0) -> list:
    """A Christmas tree: 0 dark, 1 and 2 with more lights on it, 3 all lit with the star on top."""
    k %= 4
    half = [[0, 66], [26, 28], [14, 28], [42, -10], [26, -10], [60, -54]]
    out = [(0, half + [[-x, y] for x, y in reversed(half)]), (0, [[-10, -54], [-10, -80], [10, -80], [10, -54]])]
    lights = [(0, 28), (-16, -4), (18, -8), (-30, -38), (4, -34), (34, -40)][:2 * k]
    out += [(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in lights]
    if k == 3:
        out.append((1, [[-9, 70], [10, 82], [-10, 82], [9, 70], [0, 94], [-9, 70]]))
    return out


def night_skyline(k: int = 0) -> list:
    """The city's towers across the water: 0 dark, 1 with its windows lit and a moon."""
    k %= 2
    roofs = [[-96, -50], [-96, -8], [-74, -8], [-74, 20], [-52, 20], [-52, -14], [-34, -14], [-34, 34], [-22, 48], [-14, 48],
             [-8, 92], [-2, 48], [6, 48], [18, 34], [18, 2], [38, 2], [38, 40], [52, 56], [66, 40], [66, -18], [96, -18], [96, -50]]
    out = [(0, roofs), (0, [[-96, -50], [96, -50]])]
    if k == 0:
        return out + [(1, [[-60, -66], [-20, -66]]), (1, [[10, -74], [56, -74]])]
    out += [(1, [[x, y], [x, y - 10]]) for x, y in ((-85, -22), (-63, 6), (-63, -18), (-8, 32), (-8, 8), (-8, -16), (52, 32), (52, 8), (81, -30))]
    return out + [(1, _arc(-66, 66, 15, 15, 0, 360, 8))]


def snow_globe(k: int = 0) -> list:
    """A snow globe on its stand: 0 the city in it, 1 two people dancing in it, 2 the same with the snow flying."""
    k %= 3
    out = [(0, _arc(0, 18, 74, 74, -52, 232, 14)), (0, [[-46, -40], [46, -40], [62, -84], [-62, -84], [-46, -40]])]
    if k == 0:
        city = [[-52, -30], [-52, 0], [-32, 0], [-32, 24], [-14, 24], [-6, 60], [2, 24], [16, 24], [16, -4], [34, -4], [34, 14], [52, 14], [52, -30]]
        return out + [(1, city)] + [(1, [[x, y], [x + 4, y - 4]]) for x, y in ((-40, 50), (24, 48), (40, 34))]
    pair = [(1, _move(s, scale=.52, dy=2)) for _, s in waltz_pair(0)]
    if k == 1:
        return out + pair
    flakes = ((-52, 34), (-44, 58), (0, 76), (46, 54), (54, 20))
    return out + pair + [(0, [[x, y], [x + 4, y - 5]]) for x, y in flakes]


def cell_window(k: int = 0) -> list:
    """A small barred window: 0 with the moon in it, 1 with snow coming down behind the bars."""
    k %= 2
    out = [(0, [[-60, -76], *reversed(_arc(0, 14, 60, 62, 0, 180, 10)), [60, -76], [-60, -76]])]
    out += [(0, [[x, -76], [x, y]]) for x, y in ((-30, 67), (0, 76), (30, 67))]
    if k == 0:
        return out + [(1, _arc(15, 34, 11, 11, 0, 360, 7))]
    return out + [(1, [[x, y], [x + 5, y - 7]]) for x, y in ((-48, 20), (-17, 48), (12, 30), (42, 8), (-44, -34), (-16, -12), (14, -44), (43, -50))]


def carol_choir(k: int = 0) -> list:
    """Three singers in caps: 0 between notes, 1 mouths open and the notes going up."""
    k %= 2
    out = []
    for i, x in enumerate((-60, 0, 60)):
        y = 8 if i == 1 else -4
        out += [(0, _arc(x, y, 18, 18, 0, 360, 6)), (1, [[x - 20, y + 15], [x, y + 30], [x + 20, y + 15]]),
                (0, [[x - 26, -74], [x - 18, y - 28], [x + 18, y - 28], [x + 26, -74]])]
        if k:
            out.append((1, [[x, y - 2], [x, y - 11]]))
    if k:
        out += [(1, [[x, 56], [x, 84], [x + 11, 77]]) for x in (-34, 34)]
    return out


PICTURES = {
    "waltz_pair": icons.Icon(waltz_pair, 4, {11: 60}, "two people waltzing, a quarter turn a step"),
    "church_bell": icons.Icon(church_bell, 3, {11: 50}, "a big bell, still, then swinging both ways"),
    "xmas_tree": icons.Icon(xmas_tree, 4, {11: 40}, "a Christmas tree getting its lights and its star"),
    "night_skyline": icons.Icon(night_skyline, 2, {11: 40}, "the city's towers, dark, then lit"),
    "snow_globe": icons.Icon(snow_globe, 3, {11: 50}, "a snow globe with the city in it, then two dancers"),
    "cell_window": icons.Icon(cell_window, 2, {11: 30}, "a barred window with the moon, then snow"),
    "carol_choir": icons.Icon(carol_choir, 2, {11: 60}, "three singers in caps, then in full voice"),
}
icons.add(PICTURES, {"waltz_pair": (3, {"love", "party", "story"}), "church_bell": (4, {"story"}), "xmas_tree": (3, {"party", "story"}),
                     "night_skyline": (3, {"travel", "story"}), "snow_globe": (2, {"love", "story"}), "cell_window": (1, {"story"}),
                     "carol_choir": (3, {"party", "story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

SNOW, GOLD, PINE = ("cyan", "white"), ("yellow", "white"), ("green", "yellow")
HOLLY, DUSK, MOSS = ("red", "white"), ("purple", "white"), ("green", "white")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3.
LINES = [
    (8.88, "xmas_tree", 0, PINE, (0, 2, 2)),
    (14.30, "cell_window", 0, SNOW, (1, 2, 2)),
    (17.80, "life_walk", 3, DUSK, (2, 1, 2)),
    (22.14, "hourglass", 2, SNOW, (3, 2, 2)),
    (27.12, "microphone", 1, GOLD, (4, 3, 3)),
    (31.50, "pint", 0, GOLD, (5, 3, 2)),
    (34.68, "face_profile", 0, SNOW, (6, 1, 3)),
    (38.70, "thinking_head", 1, DUSK, (7, 1, 3)),
    (44.50, "clover", 0, MOSS, (8, 3, 2)),
    (47.52, "timber_horse", 0, GOLD, (9, 0, 2)),
    (52.16, "heart", 1, HOLLY, (10, 1, 3)),
    (56.90, "couple", 0, SNOW, (11, 2, 4)),
    (60.42, "xmas_tree", 1, PINE, (12, 1, 2)),
    (65.10, "two_hearts", 1, HOLLY, (13, 0, 3)),
    (70.20, "sunset", 0, GOLD, (14, 4, 2)),
    (74.40, "sparkles", 1, SNOW, (15, 3, 3)),
    (89.82, "lowrider", 0, SNOW, (16, 2, 4)),
    (91.50, "gold_bar", 1, GOLD, (16, 8, 3)),
    (93.00, "storm_cloud", 0, DUSK, (17, 1, 2)),
    (94.65, "life_walk", 3, SNOW, (17, 10, 3)),
    (96.24, "handshake", 1, HOLLY, (18, 3, 3)),
    (97.70, "snowflake", 1, SNOW, (18, 9, 2)),
    (99.48, "theatre_marquee", 1, GOLD, (19, 3, 1)),
    (101.75, "hand_mirror", 1, SNOW, (20, 2, 1)),
    (103.30, "crown", 1, GOLD, (20, 6, 4)),
    (104.95, "drum_kit", 1, HOLLY, (21, 1, 2)),
    (106.55, "crowd", 1, SNOW, (21, 6, 2)),
    (108.00, "microphone", 0, GOLD, (22, 0, 1)),
    (109.45, "pint", 1, GOLD, (22, 4, 2)),
    (110.88, "lips", 1, HOLLY, (23, 0, 2)),
    (112.32, "waltz_pair", 0, SNOW, (23, 6, 1)),
    (113.90, "carol_choir", 1, HOLLY, (24, 0, 2)),
    (117.62, "clover", 1, MOSS, (24, 8, 2)),
    (120.01, "church_bell", 1, GOLD, (25, 1, 2)),
    (122.24, "xmas_tree", 2, PINE, (25, 7, 2)),
    (134.94, "champagne", 0, MOSS, (26, 1, 2)),
    (138.40, "bed", 0, SNOW, (27, 2, 2)),
    (143.98, "heart", 3, HOLLY, (29, 0, 2)),
    (146.05, "praying", 0, DUSK, (29, 8, 2)),
    (147.90, "carol_choir", 0, SNOW, (30, 4, 2)),
    (150.90, "clover", 0, MOSS, (30, 8, 2)),
    (153.16, "church_bell", 2, GOLD, (31, 1, 2)),
    (155.30, "xmas_tree", 2, PINE, (31, 7, 2)),
    (167.94, "shooting_star", 1, SNOW, (32, 1, 3)),
    (170.94, "crowd", 0, DUSK, (32, 6, 3)),
    (174.12, "thinking_head", 1, DUSK, (33, 2, 2)),
    (177.20, "couple", 0, SNOW, (33, 8, 3)),
    (180.10, "gift_box", 0, GOLD, (34, 1, 2)),
    (183.70, "two_hearts", 3, HOLLY, (34, 9, 3)),
    (187.02, "person", 0, SNOW, (35, 3, 2)),
    (189.74, "embrace", 1, HOLLY, (35, 9, 2)),
    (193.85, "carol_choir", 1, SIX, (36, 0, 2)),
    (197.64, "clover", 1, SIX, (36, 8, 2)),
    (199.88, "church_bell", 1, SIX, (37, 1, 2)),
    (201.92, "xmas_tree", 3, SIX, (37, 7, 2)),
]
# Pictures with no words, by bar.
SCENES = {0: ("snow_globe", 0, SNOW), 3: ("night_skyline", 0, SNOW), 6.9: ("snowflake", 0, SNOW), 15.2: ("cell_window", 1, SNOW),
          26.5: ("night_skyline", 0, DUSK), 52: ("waltz_pair", 0, SNOW), 54: ("waltz_pair", 1, SNOW), 55.5: ("snowflake", 0, SNOW),
          85: ("waltz_pair", 2, HOLLY), 92: ("jigsaw_heart", 0, HOLLY), 107: ("snowflake", 1, SNOW),
          165: ("night_skyline", 1, SNOW), 167: ("snow_globe", 2, GOLD), 171: ("snow_globe", 1, SNOW)}
# What goes by between the hits while the band plays.
PASSING = (("waltz_pair", 0), ("xmas_tree", 3), ("waltz_pair", 1), ("night_skyline", 1), ("waltz_pair", 2), ("pint", 1),
           ("waltz_pair", 3), ("snowflake", 1))
HITS = {50: ("night_skyline", 1, GOLD), 81: ("church_bell", 2, GOLD), 103: ("church_bell", 1, HOLLY), 133: ("church_bell", 2, SIX)}


def page(lyrics: str | None = None) -> list[list[str]]:
    """The private page as its lines, each a list of words."""
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    rows = [r for _, lines in parse_lyrics(lyrics, tags={})[0] for r in lines]
    return [re.sub(r"[^A-Z0-9' ]", "", r.text.upper().replace("\u2019", "'")).split() for r in rows]


def caption(words: list[list[str]], ref: tuple) -> str:
    line, first, count = ref
    return " ".join(words[line][first:first + count]) if line < len(words) else ""


# --- the score ---------------------------------------------------------------------------------------------------

# section -> (drawn colours, the built-in movements in turn)
B, C, W, V, R, Y, N = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD, m.GREEN
BEAMS = {"Christmas Eve": (SNOW, C, W, "twin"), "the band comes in": (GOLD, Y, W, "twin bloom"),
         "Broadway": (GOLD, Y, C, "orbit twin bloom"), "the bells 1": (HOLLY, R, Y, "bloom twin"),
         "dance 1": (GOLD, Y, N, "pinwheel rails weave"), "the quarrel": (HOLLY, R, W, "orbit"),
         "the bells 2": (SNOW, C, Y, "bloom twin"), "dance 2": (HOLLY, R, N, "rails pinwheel weave"),
         "dreams": (DUSK, V, W, "twin orbit"), "the bells 3": (PINE, N, Y, "bloom twin"),
         "last dance": (GOLD, Y, R, "pinwheel star_chase weave iris rails"), "snow": (SNOW, C, W, "twin")}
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
    for count in (6, 3, 2):                                         # six to the bar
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
        n, (name, k, colours) = round(_bar_at(at)), what
        points = icons.icon(name, k, colours, 330, each=colours == SIX)
        s.slam(n, f"DROP: {name}", points, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 165):
        if any(n in gap for gap in GAPS):                            # held breath: only the voice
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
            for beat in (0, EIGHTH, 2 * EIGHTH):
                if n % 4 < 2 and _builtin(built, bar(n, beat), moves[n // 4 % len(moves)], a, b, n % 4, 8):
                    break
                if _place(built, _drawn(pick(n // 2), bar(n, beat), colours, n, 80), "movement"):
                    break
            continue
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 50
        if turn in (0, 2):                                           # the projector's own movement, a whole bar
            if any(_builtin(built, bar(n, beat), moves[n // 2 % len(moves)], a, b, n % 4, 4) for beat in (0, EIGHTH, 2 * EIGHTH)):
                continue
        if turn == 3:                                                # a picture goes by between the phrases
            every = n >= PEAK
            thing, k = PASSING[n // 4 % len(PASSING)]
            points = m.hard_fit(icons.icon(thing, k, SIX if every else colours, 270, each=every), 90)
            if _place(built, show.frame(bar(n), f"picture: {thing}", points, icons.ICONS[thing].motion), "passing"):
                continue
        for beat in (0, 2):                                          # two drawn looks, half a bar each
            for late in (0, EIGHTH):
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
