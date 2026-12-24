"""Ghost Town, Fats & Milson: a night drive through an empty town, with ghosts in the gaps.

174 BPM drum and bass, bar 0 on the first sample. Hits at bars 8, 34, 56, 74, 82, 104, 122 and 130.

The bass drops out for a bar or two again and again (GAPS), and those holes are the show's joke: the beams stop and a
ghost is standing there, then the bass comes back and the car has gone by. In between, everything is seen from the
car: headlights on each hit, start lights, sirens, tyre marks, the road. Every colour waits for bar 122.

There is no lyrics page for this one. The words are a handful of short captions picked out by ear, kept in a private
file (music/ghost-town-fats-words.txt, one caption a line); LINES only holds the line's number. Without the file the
pictures play alone. It is not the other Ghost Town (ghost_town.py): that is another song with the same title.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ._melodic import _place

TITLE = "Ghost Town"
ARTIST = "Fats, Milson"
CREDITS = ((125, "FATS"), (127, "MILSON"), (136, "GHOST TOWN"))
AUDIO = "music/ghost-town-fats.mp3"
WORDS_FILE = Path(__file__).resolve().parents[2] / "music" / "ghost-town-fats-words.txt"
DURATION = 190.38
BPM, BAR0 = 174.0, 0.014
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (8, 34, 56, 74, 82, 104, 122, 130)
PEAK = 122
GAPS = (range(24, 26), range(32, 34), range(63, 64), range(72, 74), range(80, 82), range(107, 108), range(120, 122),
        range(128, 130))
SECTIONS = [(-1, "engine on"), (8, "night drive 1"), (24, "country lanes"), (40, "overthinking"), (56, "night drive 2"),
            (72, "the chase"), (88, "London"), (104, "night drive 3"), (120, "last run"), (136, "gone")]
HARD_SECTIONS = {"night drive 1", "country lanes", "night drive 2", "the chase", "night drive 3", "last run"}
END = 190.0


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "engine on")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def night_car(k: int = 0) -> list:
    """A low car side-on with its headlight beam: the beam reaches and the air streams back as k goes 0, 1, 2."""
    k %= 3
    body = [[-88, -20], [-84, 4], [-52, 10], [-30, 34], [14, 34], [36, 10], [62, 4], [66, -20], [-88, -20]]
    out = [(0, body), (1, [[-42, 10], [-26, 28], [10, 28], [26, 10], [-42, 10]])]
    out += [(0, _arc(x, -24, 14, 14, 0, 360, 8)) for x in (-56, 36)]
    out.append((1, [[95, 14 + 4 * k], [66, -2], [95, -18 - 4 * k]]))
    return out + [(1, [[-94 + 12 * i + 8 * k, 46 + 12 * i], [-58 + 12 * i + 8 * k, 46 + 12 * i]]) for i in range(2)]


def headlights(k: int = 0) -> list:
    """A car nose-on in the dark: 0 lights off, 1 full beam."""
    k %= 2
    out = [(0, [[-70, -40], [-74, -4], [-48, 10], [-32, 46], [32, 46], [48, 10], [74, -4], [70, -40], [-70, -40]]),
           (1, [[-38, 12], [-26, 38], [26, 38], [38, 12], [-38, 12]]), (0, [[-24, -24], [24, -24]])]
    out += [(1, _arc(x, -14, 13, 10, 0, 360, 8)) for x in (-50, 50)]
    out += [(0, [[x - 9, -40], [x - 9, -58], [x + 9, -58], [x + 9, -40]]) for x in (-54, 54)]
    if k:
        out += [(1, [[s * x, y], [s * u, v]]) for s in (-1, 1)
                for x, y, u, v in ((72, 4, 95, 22), (76, -14, 97, -14), (72, -30, 94, -48))]
    return out


def ghost_street(k: int = 0) -> list:
    """A street of empty houses under the moon: 0 nobody there, 1 a ghost over the roofs."""
    k %= 2
    roofs = [[-95, -80], [-95, -20], [-72, 4], [-48, -20], [-48, -44], [-22, -44], [-22, -20], [22, -20], [22, -44],
             [46, -44], [46, -10], [70, 14], [95, -10], [95, -80], [-95, -80]]
    out = [(0, roofs)] + [(0, [[x - 7, y], [x + 7, y], [x + 7, y - 16], [x - 7, y - 16], [x - 7, y]])
                          for x, y in ((-72, -28), (70, -20))]
    if k == 0:
        return out + [(1, _arc(58, 62, 18, 18, 0, 360, 9))]
    ghost = _arc(0, 48, 28, 34, 0, 180, 6) + [[-28, 2], [-14, 14], [0, 0], [14, 14], [28, 2], [28, 48]]
    return out + [(1, ghost)] + [(1, _arc(x, 50, 5, 7, 0, 360, 4)) for x in (-10, 10)]


def start_lights(k: int = 0) -> list:
    """Three start lights in a row, lit one more each step; at 2 they are all lit and shining."""
    k %= 3
    out = [(0, [[-94, -34], [-94, 34], [94, 34], [94, -34], [-94, -34]])]
    for i, x in enumerate((-60, 0, 60)):
        out.append((1 if i <= k else 0, _arc(x, 0, 22, 22, 0, 360, 9)))
        if i <= k < 2:
            out.append((1, _arc(x, 0, 11, 11, 0, 360, 6)))
        if k == 2:                                                   # all lit: rays, and no inner ring to crowd it
            out += [(1, [[x, side * 44], [x, side * 66]]) for side in (-1, 1)]
    return out


def police_siren(k: int = 0) -> list:
    """A siren light on its base, the beams flashing from one side to the other."""
    k %= 2
    out = [(0, [[-46, -62], [-46, -40], [46, -40], [46, -62], [-46, -62]]),
           (1, [[-34, -40], *reversed(_arc(0, -6, 34, 36, 0, 180, 8)), [34, -40]]), (0, [[0, -34], [0, 4]])]
    side = 1 if k else -1
    out += [(k, [[side * 46, y], [side * 94, v]]) for y, v in ((22, 52), (2, 8), (-18, -34))]
    return out + [(1 - k, [[0, 44], [0, 74]]), (1 - k, [[-side * 34, 34], [-side * 52, 56]])]


def drift_car(k: int = 0) -> list:
    """A car from above going sideways, two tyre marks curling out behind it; k swings it the other way."""
    k %= 2
    side = -1 if k else 1
    car = [[-20, -38], [-22, 30], [-12, 42], [12, 42], [22, 30], [20, -38], [-20, -38]]
    glass = [[-14, 14], [-10, 26], [10, 26], [14, 14], [-14, 14]]
    out = [(r, _move(s, turn=-48, dx=34, dy=34)) for r, s in ((0, car), (0, glass))]
    out += [(1, _arc(34, -76, x, x * 0.92, 95, 178, 7)) for x in (92, 124)]
    return [(r, [[side * x, y] for x, y in s]) for r, s in out]


def checkered_flag(k: int = 0) -> list:
    """A chequered flag on its pole, rippling."""
    k %= 2
    d = 8 if k else -8
    wave = lambda x: d * math.sin((x + 60) / 75 * math.pi)
    xs, ys = [-60, -22.5, 15, 52.5, 90], [78, 48, 18, -12]
    edge = [[x, ys[0] + wave(x)] for x in xs] + [[x, ys[-1] + wave(x)] for x in reversed(xs)] + [[-60, 78]]
    out = [(0, edge), (0, [[-60, 90], [-60, -92]])]
    out += [(1, [[x, y + wave(x)] for x in xs]) for y in ys[1:-1]]
    return out + [(1, [[x, ys[0] + wave(x)], [x, ys[-1] + wave(x)]]) for x in xs[1:-1]]


PICTURES = {
    "night_car": icons.Icon(night_car, 3, {11: 60}, "a low car side-on, its beam reaching out ahead"),
    "headlights": icons.Icon(headlights, 2, {11: 60}, "a car nose-on, lights off, then full beam"),
    "ghost_street": icons.Icon(ghost_street, 2, {11: 60}, "an empty street, then a ghost over the roofs"),
    "start_lights": icons.Icon(start_lights, 3, {5: 110}, "three start lights coming on one by one"),
    "police_siren": icons.Icon(police_siren, 2, {11: 60}, "a siren light flashing side to side"),
    "drift_car": icons.Icon(drift_car, 2, {11: 60}, "a car from above, sideways, with its tyre marks"),
    "checkered_flag": icons.Icon(checkered_flag, 2, {11: 60}, "a chequered flag rippling"),
}
icons.add(PICTURES, {"night_car": (4, {"travel", "story"}), "headlights": (5, {"travel", "story"}),
                     "ghost_street": (3, {"dark", "story"}), "start_lights": (4, {"travel", "story"}),
                     "police_siren": (4, {"story"}), "drift_car": (4, {"travel", "story"}),
                     "checkered_flag": (3, {"travel", "story"})})


# --- the words: when each is heard, its picture, and its line in the private file --------------------------------

ICE, FOG, GHOUL = ("cyan", "white"), ("white", "purple"), ("green", "white")
AMBER, ALARM, GO = ("yellow", "white"), ("red", "blue"), ("white", "green")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, line. Times: a speech recogniser's word times on the MP3.
LINES = [
    (13.14, "night_car", 0, ICE, 0),
    (15.20, "smoke_plume", 0, FOG, 1),
    (17.04, "ghost_street", 1, GHOUL, 2),
    (18.66, "night_car", 1, ICE, 3),
    (20.16, "eyes", 1, GHOUL, 4),
    (21.60, "night_car", 2, ICE, 5),
    (22.95, "road", 0, AMBER, 6),
    (24.36, "steering_wheel", 0, ICE, 7),
    (26.50, "start_lights", 2, GO, 8),
    (28.90, "night_car", 0, ICE, 9),
    (30.05, "moon", 0, FOG, 10),
    (31.75, "smoke_plume", 1, FOG, 11),
    (35.40, "eyes", 0, ICE, 12),
    (36.84, "crosshair", 0, ALARM, 13),
    (40.08, "drift_car", 1, AMBER, 14),
    (42.00, "police_siren", 0, ALARM, 15),
    (43.60, "night_car", 1, ALARM, 16),
    (45.85, "police_siren", 1, ALARM, 17),
    (48.35, "drift_car", 0, AMBER, 18),
    (49.80, "warning", 0, ALARM, 19),
    (54.12, "smartphone", 0, ICE, 20),
    (55.90, "thinking_head", 1, FOG, 21),
    (57.35, "sparkles", 0, GHOUL, 22),
    (59.10, "door", 1, FOG, 23),
    (60.60, "bubble", 0, FOG, 24),
    (62.34, "crosshair", 1, ICE, 25),
    (65.52, "ecg", 0, ALARM, 26),
    (67.70, "question", 0, FOG, 27),
    (69.24, "hourglass", 1, AMBER, 28),
    (70.75, "hand_mirror", 0, ICE, 29),
    (73.44, "ghost", 0, GHOUL, 30),
    (74.90, "speedometer", 1, AMBER, 31),
    (78.80, "night_car", 0, ICE, 32),
    (81.72, "smoke_plume", 0, FOG, 33),
    (83.25, "ghost_street", 1, GHOUL, 34),
    (84.90, "night_car", 1, ICE, 35),
    (86.40, "ghost", 1, GHOUL, 36),
    (87.75, "night_car", 2, ICE, 37),
    (89.10, "road", 0, AMBER, 38),
    (90.52, "steering_wheel", 1, ICE, 39),
    (92.75, "start_lights", 2, GO, 40),
    (95.15, "night_car", 0, ICE, 41),
    (96.30, "moon", 1, FOG, 42),
    (98.00, "smoke_plume", 1, FOG, 43),
    (100.72, "speedometer", 2, AMBER, 44),
    (103.38, "tunnel", 1, ICE, 45),
    (104.70, "lightbulb", 1, AMBER, 46),
    (106.95, "steering_wheel", 0, ICE, 47),
    (108.42, "police_siren", 0, ALARM, 48),
    (111.90, "drift_car", 0, AMBER, 49),
    (117.60, "skull", 0, ALARM, 50),
    (120.30, "shock", 1, ALARM, 51),
    (125.25, "ghost", 0, GHOUL, 52),
    (126.60, "road", 1, ALARM, 53),
    (129.10, "flame", 1, ALARM, 54),
    (130.45, "train_front", 2, ICE, 55),
    (131.90, "warning", 0, AMBER, 56),
    (133.38, "night_car", 1, ICE, 57),
    (134.86, "speaker", 1, GHOUL, 58),
    (136.62, "dizzy", 1, FOG, 59),
    (138.74, "checkered_flag", 1, ICE, 60),
    (142.10, "speaker", 2, GHOUL, 61),
    (145.10, "night_car", 0, ICE, 62),
    (149.90, "ghost_street", 1, GHOUL, 63),
    (151.38, "night_car", 1, ICE, 64),
    (152.76, "eyes", 1, GHOUL, 65),
    (154.10, "night_car", 2, ICE, 66),
    (155.40, "road", 0, AMBER, 67),
    (156.80, "steering_wheel", 1, ICE, 68),
    (158.95, "start_lights", 2, GO, 69),
    (161.40, "night_car", 0, ICE, 70),
    (162.55, "moon", 0, FOG, 71),
    (164.20, "smoke_plume", 1, FOG, 72),
    (170.40, "smoke_plume", 0, SIX, 73),
    (180.95, "smoke_plume", 1, SIX, 74),
]
# Pictures with no words, by bar: starting the engine, the ghosts in the gaps, and an empty street at the end.
SCENES = {0: ("ghost_street", 0, FOG), 2: ("key", 1, ICE), 3: ("headlights", 0, ICE), 5: ("start_lights", 0, ALARM),
          6: ("start_lights", 1, ALARM), 7: ("start_lights", 2, GO), 24: ("ghost", 0, GHOUL), 32.4: ("ghost", 1, GHOUL),
          72: ("ghost_street", 1, GHOUL), 80: ("ghost", 1, GHOUL), 89: ("headlights", 0, ICE), 107: ("ghost", 0, GHOUL),
          120: ("ghost_street", 0, FOG), 121: ("ghost_street", 1, GHOUL), 128: ("ghost", 0, GHOUL), 129: ("ghost", 1, GHOUL)}
# What goes by between the phrases in the loud parts.
PASSING = (("night_car", 2), ("speedometer", 2), ("drift_car", 1), ("road", 1), ("race_car", 0), ("start_lights", 2))
HITS = {8: ICE, 34: ALARM, 56: ICE, 74: AMBER, 82: ALARM, 104: ICE, 122: SIX, 130: SIX}


def page(lyrics: str | None = None) -> list[str]:
    """The private captions, one a line; a line that is only a dash has none."""
    if lyrics is None:
        lyrics = WORDS_FILE.read_text() if WORDS_FILE.is_file() else ""
    rows = [r.upper().replace("\u2019", "'") for r in lyrics.splitlines() if not r.startswith("#")]
    return [re.sub(r"[^A-Z0-9' ]", "", r).strip() for r in rows]


def caption(words: list[str], line: int) -> str:
    return words[line] if line < len(words) else ""


# --- the score ---------------------------------------------------------------------------------------------------

# section -> (drawn colours, the built-in movements in turn)
B, C, W, V, R, Y, N = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD, m.GREEN
BEAMS = {"engine on": (FOG, V, W, "twin"), "night drive 1": (ICE, C, W, "gate_rush rails star_chase scissor"),
         "country lanes": (AMBER, Y, W, "rails weave gate_rush pinwheel"), "overthinking": (FOG, V, W, "orbit twin bloom"),
         "night drive 2": (GHOUL, N, W, "rails gate_rush scissor star_chase"),
         "the chase": (ALARM, R, B, "star_chase gate_rush pinwheel iris"), "London": (ICE, B, W, "fan_scan orbit twin"),
         "night drive 3": (ICE, C, V, "gate_rush star_chase rails iris"),
         "last run": (GO, C, N, "gate_rush pinwheel star_chase"), "gone": (FOG, V, W, "twin")}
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
        n = round((at - BAR0) / BAR)
        lights = icons.icon("headlights", 1, what, 330, each=what == SIX)
        s.slam(n, "DROP: the headlights", lights, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 136):
        if any(n in gap for gap in GAPS):                            # the bass is out: only the ghost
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
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 8
        if turn in (0, 2):                                           # the projector's own movement, a whole bar
            if any(_builtin(built, bar(n, beat), moves[n // 2 % len(moves)], a, b, n % 4, 4) for beat in (0, 1, 2)):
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
