"""Bullet Train, Stephen Swartz feat. Joni Fatora: one train, first a speck on the horizon, then right on top of you.

130 BPM, felt at half that: the snare is on beat three. Drops at bars 30, 38, 52, 80 and 104.

The train is the character. In the intro there are only rails and a dot of light. It passes side-on whenever it is
named, and every drop is the same train head-on, bigger each time. Between its passes each line gets a picture:
feet leaving the ground, a pin that will not stay put, a needle climbing. At bar 96 it runs off into the distance
and the wall goes quiet; it comes back up the line through bars 100 to 103, and the last drop, bar 104, is the only
place with every colour.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/bullettrain-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Bullet Train (feat. Joni Fatora)"
ARTIST = "Stephen Swartz, Joni Fatora"
CREDITS = ("STEPHEN SWARTZ", "JONI FATORA")
AUDIO = "music/bullettrain.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "bullettrain-lyrics.txt"
DURATION = 244.297
BPM, BAR0 = 130.0, 0.169
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (30, 38, 52, 80, 104)
PEAK = 104
SECTIONS = [(-1, "intro"), (14, "verse 1"), (30, "drop 1"), (38, "drop 2"), (44, "breath"), (52, "drop 3"),
            (78, "build"), (80, "verse 2"), (96, "the distance"), (104, "THE drop"), (124, "credits")]
END = 244.1


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "intro")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def bullet_train(k: int = 0) -> list:
    """A bullet train side-on, its long nose to the right: the air streaming off it, further along each step."""
    k %= 3
    body = [[-96, -26], [-96, 26], [16, 26], [48, 18], [78, 2], [96, -16], [92, -26], [-96, -26]]
    out = [(0, body), (1, [[-96, -8], [82, -8]]), (1, [[34, 20], [40, 6], [66, 6]])]
    out += [(1, [[x, 6], [x, 17], [x + 18, 17], [x + 18, 6], [x, 6]]) for x in (-82, -48, -14)]
    out.append((0, [[-100, -38], [100, -38]]))
    return out + [(1, [[-90 + 34 * k + d, y], [-50 + 34 * k + d, y]]) for d, y in ((0, 44), (26, 58))]


def train_front(k: int = 0) -> list:
    """The train head-on, coming down the line at you: 0 a speck where the rails meet, to 3, filling the wall."""
    k %= 4
    s = (0.16, 0.42, 0.74, 1.0)[k]
    face = [[-46, -52], [-58, -10], [-44, 44], [-20, 64], [20, 64], [44, 44], [58, -10], [46, -52], [-46, -52]]
    out = [(0, face)]
    if k:
        out += [(1, [[-32, 14], [-24, 42], [24, 42], [32, 14], [-32, 14]]),
                (1, _arc(-32, -22, 9, 9, 0, 360, 5)), (1, _arc(32, -22, 9, 9, 0, 360, 5))]
    up = 52 * (1 - s)
    out = [(r, [[x * s, y * s + up] for x, y in stroke]) for r, stroke in out]
    foot = up - 52 * s
    if k < 3:                                                        # the rails run on towards you, under it
        out += [(0, [[-34 * s, foot], [-80, -96]]), (0, [[34 * s, foot], [80, -96]])]
    else:                                                            # the air coming off it
        out += [(1, [[math.cos(a) * 74, math.sin(a) * 74], [math.cos(a) * 100, math.sin(a) * 100]])
                for a in map(math.radians, (0, 35, 65, 115, 145, 180))]
    return out


def railway(k: int = 0) -> list:
    """Rails running to the horizon; the sleepers slide nearer each step."""
    k %= 3
    out = [(0, [[-8, 50], [-84, -90]]), (0, [[8, 50], [84, -90]]), (1, [[-96, 50], [96, 50]])]
    for i in range(5):
        f = ((i + k / 3) / 5) ** 1.8
        y, half = 50 - 140 * f, 12 + 86 * f
        out.append((1, [[-half, y], [half, y]]))
    return out


def sound_barrier(k: int = 0) -> list:
    """A nose cone going through the sound barrier: the shock waves fan off it, one more pair each step."""
    k %= 2
    out = [(0, [[-70, -12], [-70, 12], [20, 12], [62, 0], [20, -12], [-70, -12]])]
    for i in range(2 + k):
        x = 74 - 34 * i
        out.append((1, [[x - 56, 74], [x - 20, 34], [x, 0], [x - 20, -34], [x - 56, -74]]))
    return out


def brake_lever(k: int = 0) -> list:
    """A brake lever in its slot: 0 standing up; 1 snapped off, the handle flying away."""
    k %= 2
    base = [(0, [[-50, -84], [-50, -52], [50, -52], [50, -84], [-50, -84]]), (0, _arc(0, -52, 26, 24, 0, 180, 5))]
    if k == 0:
        return base + [(1, [[0, -30], [30, 50]]), (1, _arc(34, 62, 13, 13, 0, 360, 6))]
    return base + [(1, [[0, -30], [8, -8], [0, -2], [14, 8]]), (1, [[36, 14], [64, 62]]),
                   (1, _arc(70, 74, 13, 13, 0, 360, 6)), (0, [[24, 24], [6, 40]]), (0, [[46, -2], [70, -8]])]


def stop_sign(k: int = 0) -> list:
    """An octagon stop sign on its post: 0 standing; 1 knocked flat aside, struck through."""
    k %= 2
    sign = [[48 * math.cos(math.radians(22.5 + 45 * i)), 34 + 48 * math.sin(math.radians(22.5 + 45 * i))] for i in range(9)]
    out = [(0, sign), (1, [[-26, 34], [26, 34]]), (0, [[0, -10], [0, -90]])]
    if k:
        out = [(r, _move(s, turn=-38, dx=10, dy=-6)) for r, s in out] + [(1, [[-92, 20], [-52, 20]]), (1, [[-96, 0], [-44, 0]])]
    return out


PICTURES = {
    "bullet_train": icons.Icon(bullet_train, 3, {11: 60}, "a bullet train side-on, the air streaming off it"),
    "train_front": icons.Icon(train_front, 4, {11: 40}, "a train head-on: a speck on the rails, nearer, nearer, on top of you"),
    "railway": icons.Icon(railway, 3, {11: 40}, "rails to the horizon, the sleepers sliding nearer"),
    "sound_barrier": icons.Icon(sound_barrier, 2, {11: 90}, "a nose cone and its shock waves"),
    "brake_lever": icons.Icon(brake_lever, 2, {11: 60}, "a brake lever, then snapped off"),
    "stop_sign": icons.Icon(stop_sign, 2, {11: 40}, "a stop sign, then knocked over"),
}
icons.add(PICTURES, {"bullet_train": (4, {"travel", "story"}), "train_front": (5, {"travel", "story"}),
                     "railway": (2, {"travel", "story"}), "sound_barrier": (4, {"travel", "story"}),
                     "brake_lever": (3, {"story"}), "stop_sign": (3, {"sign-post", "story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

ICE, NIGHT, SIGNAL = ("cyan", "white"), ("white", "blue"), ("red", "white")
AMBER, DUSK, GO = ("yellow", "white"), ("purple", "cyan"), ("green", "white")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3,
# checked on slowed excerpts; the sampled lines inside the drops were found by matching the clear ones.
LINES = [
    (6.72, "bullet_train", 0, NIGHT, (0, 6, 2)),
    (14.30, "sound_barrier", 1, NIGHT, (1, 3, 3)),
    (19.90, "footsteps", 0, NIGHT, (2, 0, 1)),
    (21.90, "wings", 0, NIGHT, (2, 4, 2)),
    (27.00, "pin", 0, NIGHT, (3, 0, 2)),
    (28.30, "pin", 1, SIGNAL, (3, 3, 2)),
    (34.10, "runner", 0, ICE, (4, 0, 2)),
    (36.00, "bullet_train", 1, ICE, (4, 4, 2)),
    (40.00, "bullet_train", 2, ICE, (5, 2, 2)),
    (53.85, "speedometer", 2, AMBER, (6, 0, 1)),
    (60.60, "footsteps", 1, AMBER, (7, 0, 1)),
    (62.50, "wings", 1, AMBER, (7, 4, 2)),
    (67.60, "pin", 0, AMBER, (8, 0, 2)),
    (69.20, "pin", 1, SIGNAL, (8, 3, 2)),
    (74.70, "runner", 1, ICE, (9, 0, 2)),
    (76.86, "bullet_train", 0, ICE, (9, 4, 2)),
    (80.63, "bullet_train", 1, ICE, (10, 2, 2)),
    (88.00, "bullet_train", 2, NIGHT, (11, 4, 2)),
    (95.20, "bullet_train", 0, NIGHT, (12, 4, 2)),
    (125.00, "shock", 1, SIGNAL, (13, 0, 1)),
    (139.69, "bullet_train", 1, DUSK, (14, 4, 2)),
    (146.89, "bullet_train", 2, DUSK, (15, 4, 2)),
    (150.65, "stopwatch", 1, ICE, (16, 2, 3)),
    (153.30, "dizzy", 1, DUSK, (17, 2, 1)),
    (156.10, "constellation", 0, DUSK, (18, 1, 1)),
    (157.70, "compass", 1, DUSK, (18, 3, 1)),
    (160.62, "railway", 1, ICE, (19, 1, 3)),
    (164.05, "hourglass", 1, ICE, (20, 1, 2)),
    (167.70, "stop_sign", 1, SIGNAL, (21, 0, 2)),
    (168.95, "bullet_train", 0, ICE, (21, 2, 2)),
    (171.50, "eyes", 1, AMBER, (22, 1, 2)),
    (173.05, "brake_lever", 1, SIGNAL, (22, 3, 2)),
    (175.70, "bullet_train", 1, ICE, (23, 2, 2)),
    (186.25, "train_front", 1, NIGHT, (24, 2, 1)),
    (188.25, "stop_sign", 0, SIGNAL, (24, 3, 1)),
    (221.00, "shock", 1, SIX, (25, 0, 1)),
    (235.69, "bullet_train", 1, SIX, (26, 4, 2)),
    (242.89, "bullet_train", 2, SIX, (27, 4, 2)),
]
# Pictures with no words, by bar: the rails and the far light, the train going away, and coming back up the line.
SCENES = {0.5: ("railway", 0, NIGHT), 2: ("train_front", 0, NIGHT), 9: ("railway", 1, NIGHT), 13: ("railway", 2, NIGHT),
          24: ("train_front", 1, NIGHT), 26: ("train_front", 2, ICE), 46: ("railway", 0, NIGHT), 49.5: ("train_front", 1, NIGHT),
          96: ("train_front", 2, NIGHT), 97: ("train_front", 1, NIGHT), 98: ("train_front", 0, NIGHT), 99: ("railway", 0, NIGHT)}
HITS = {30: AMBER, 38: ICE, 52: SIGNAL, 80: DUSK, 104: SIX}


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
B, C, W, V, R, Y = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD
BEAMS = {"intro": (NIGHT, B, W, "twin bloom"), "verse 1": (ICE, B, C, "orbit twin fan_scan"),
         "drop 1": (AMBER, Y, W, "gate_rush star_chase rails scissor"), "drop 2": (ICE, C, W, "pinwheel gate_rush weave rails"),
         "breath": (NIGHT, B, W, "orbit bloom twin"), "drop 3": (SIGNAL, R, W, "gate_rush pinwheel rails star_chase scissor iris"),
         "build": (DUSK, V, W, "fan_scan"), "verse 2": (DUSK, V, C, "gate_rush iris weave rails"),
         "the distance": (NIGHT, B, W, "twin"), "THE drop": (GO, C, Y, "gate_rush pinwheel star_chase rails iris scissor"),
         "credits": (AMBER, R, Y, "gate_rush star_chase rails pinwheel")}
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
        if n == PEAK:                                                # it comes back up the line, faster and faster, then dark
            star = m.take_away(m.BLUE, m.WHITE)
            scenes = G.riser(lambda i: star[i % len(star)], 3)
            s._add(show.program(bar(102, 2.5), "the rails start to shake", scenes), scenes=scenes, role="riser")
        front = icons.icon("train_front", 3, what, 330, each=what == SIX)
        s.slam(n, "DROP: the train, head-on", front, {11: 90}).role = "impact"
    for n, text in zip((124, 126), CREDITS):
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(3, 131):
        name = section(n)
        colours, a, b, moves = BEAMS[name]
        moves, hard = moves.split(), "drop" in name or name in ("verse 2", "credits")
        if name == "the distance":                                   # left almost empty: that is what makes bar 104 big
            continue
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
        turn = n % 4
        if turn in (0, 2):                                           # the projector's own movement, a whole bar
            if any(_builtin(built, bar(n, beat), moves[n // 2 % len(moves)], a, b, n % 4, 4) for beat in (0, 1, 2)):
                continue
        if turn == 3 and n % 8 == 3:                                 # the train goes by between the phrases
            rainbow = n >= PEAK
            train = icons.icon("bullet_train", n // 8 % 3, SIX if rainbow else colours, 300, each=rainbow)
            cue = show.frame(bar(n), "picture: bullet_train", train, {9: 200})
            if _place(built, cue, "train"):
                continue
        for beat in (0, 2):                                          # two drawn looks: the bar, and the snare on three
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
