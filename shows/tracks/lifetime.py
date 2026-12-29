"""LIFETIME, M Huncho: one candle, burning down.

128 BPM, felt at half that, and exactly 112 bars. The bar lines are a beat before where the analyser put them: that is
where the bass enters, and it puts the snare on beat three. Hits at bars 16, 44, 56 and 72.

The candle is the character. It is a step shorter each time the line about having one life comes round, and goes out
at bar 104, where the music stops. Around it somebody grows up: crawling in the intro, a stick in their hand by the
outro. Each hit is the same clock with its hand further on; the last one, bar 72, is midnight and the first place
with every colour. The show ends on a seed coming up.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/lifetime-lyrics.txt. Without the page the pictures play alone. (Lines 22 to 29 of the page are a
website's song suggestions, not lyrics, so nothing points at them.)
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "LIFETIME"
ARTIST = "M Huncho"
CREDITS = ((97, "M HUNCHO"), (100, "LIFETIME"))
AUDIO = "music/lifetime.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "lifetime-lyrics.txt"
DURATION = 210.0
BPM, BAR0 = 128.0, 0.005
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (16, 44, 56, 72)
PEAK = 72
SECTIONS = [(-1, "growing up"), (16, "the bass"), (24, "chorus 1"), (40, "verse"), (44, "verse, bass"), (49, "family"),
            (56, "last bars"), (64, "one life"), (72, "chorus 2"), (88, "growing old"), (104, "out")]
HARD_SECTIONS = {"the bass", "chorus 1", "verse, bass", "last bars", "chorus 2"}
END = 209.5


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "growing up")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def life_candle(k: int = 0) -> list:
    """A candle in its dish, shorter each step from 0 to 4; at 5 it is out, a thread of smoke going up."""
    k %= 6
    top = (44, 24, 4, -16, -36, -44)[k]
    out = [(0, [[-18, -72], [-18, top], [18, top], [18, -72]]), (0, [[-56, -62], [-44, -80], [44, -80], [56, -62]]),
           (0, [[-56, -62], [-18, -62]]), (0, [[18, -62], [56, -62]]), (0, [[0, top], [0, top + 10]])]
    if k == 5:
        return out + [(1, [[0, top + 14], [10, top + 36], [-10, top + 62], [8, top + 90], [-4, top + 116]])]
    lean = 5 if k % 2 else -5
    flame = [[0, top + 10], [-13, top + 24], [-7, top + 38], [lean, top + 52], [9, top + 38], [13, top + 24], [0, top + 10]]
    return out + [(1, flame)] + [(1, [[s * 26, top + 34], [s * 42, top + 40]]) for s in (-1, 1)]


def life_walk(k: int = 0) -> list:
    """One person through a life: 0 crawling, 1 a child with a balloon, 2 grown and striding, 3 old, with a stick."""
    k %= 4
    ground = (0, [[-90, -84], [90, -84]])
    if k == 0:
        return [ground, (1, _arc(42, -22, 17, 17, 0, 360, 8)), (0, [[26, -34], [-34, -38], [-46, -60], [-20, -82], [-60, -82]]),
                (0, [[20, -36], [24, -82], [36, -82]])]
    if k == 1:
        return [ground, (1, _arc(-10, 6, 15, 15, 0, 360, 8)), (0, [[-10, -9], [-10, -48]]),
                (0, [[-24, -84], [-10, -48], [4, -84]]), (0, [[-32, -34], [-10, -20], [18, -2]]),
                (1, [[18, -2], [28, 38]]), (1, _arc(32, 58, 18, 21, 0, 360, 8))]
    if k == 2:
        return [ground, (1, _arc(4, 70, 17, 17, 0, 360, 8)), (0, [[2, 53], [-4, -8]]),
                (0, [[-44, -84], [-26, -44], [-4, -8], [22, -44], [38, -84]]), (0, [[-34, 0], [-24, 30], [2, 44], [24, 22], [38, 34]])]
    return [ground, (1, _arc(26, 34, 16, 16, 0, 360, 8)), (0, [[16, 22], [-6, 6], [-18, -34]]),
            (0, [[-32, -84], [-18, -34], [2, -58], [0, -84]]), (0, [[-2, 6], [22, -18], [48, -14]]), (1, [[40, -10], [50, -14], [54, -84]])]


def life_clock(k: int = 0) -> list:
    """A clock with four times on it: 0 a quarter past, 1 half past, 2 a quarter to, 3 midnight, ringing."""
    k %= 4
    long, short = ((0, 58), (-90, 45), (180, 30), (90, 8))[k]
    hand = lambda a, r: [[0, 0], [r * math.cos(math.radians(a)), r * math.sin(math.radians(a))]]
    out = [(0, _arc(0, 0, 76, 76, 0, 360, 16))]
    out += [(1, [[62 * c, 62 * s], [74 * c, 74 * s]]) for c, s in ((0, 1), (1, 0), (0, -1), (-1, 0))]
    out += [(1, hand(long, 54)), (1, hand(90 if k == 3 else short, 36))]
    if k == 3:
        out += [(i % 2, [[82 * math.cos(a), 82 * math.sin(a)], [97 * math.cos(a), 97 * math.sin(a)]])
                for i, a in enumerate(math.radians(22.5 + 45 * j) for j in range(8))]
    return out


def snake(k: int = 0) -> list:
    """A snake rearing up out of its own bends, its tongue in and out."""
    k %= 2
    body = [[-92, -70], [-66, -48], [-40, -70], [-12, -48], [16, -70], [44, -50], [40, -16], [14, 8], [10, 36], [30, 56]]
    head = [[30, 56], [44, 74], [70, 70], [84, 56], [68, 44], [42, 42], [30, 56]]
    out = [(0, body), (0, head), (1, _arc(56, 60, 5, 5, 0, 360, 4))]
    reach = 12 if k else 4
    return out + [(1, [[84, 56], [84 + reach * 0.5, 54], [84 + reach, 60]]), (1, [[84 + reach * 0.5, 54], [84 + reach, 48]])]


def couch(k: int = 0) -> list:
    """A sofa: 0 empty, 1 somebody flat out on it."""
    k %= 2
    out = [(0, [[-64, -8], [-64, 34], [64, 34], [64, -8]]), (0, [[-64, -28], [64, -28]]),
           (0, [[-64, -8], [-90, -4], [-90, -58], [90, -58], [90, -4], [64, -8], [64, -28]]), (0, [[-64, -8], [-64, -28]]),
           (0, [[-78, -58], [-78, -74]]), (0, [[78, -58], [78, -74]])]
    if k == 0:
        return out + [(1, [[0, -28], [0, 34]])]
    return out + [(1, _arc(-44, -4, 13, 13, 0, 360, 8)), (1, [[-30, -10], [6, -4], [30, 14], [50, -20]]), (1, [[-14, -8], [0, -24]])]


PICTURES = {
    "life_candle": icons.Icon(life_candle, 6, {11: 40}, "a candle burning down a step at a time, then out"),
    "life_walk": icons.Icon(life_walk, 4, {11: 40}, "one person crawling, a child, grown, then old"),
    "life_clock": icons.Icon(life_clock, 4, {11: 60}, "a clock moving on a quarter at a time to midnight"),
    "snake": icons.Icon(snake, 2, {11: 90}, "a snake rearing up, tongue in and out"),
    "couch": icons.Icon(couch, 2, {11: 40}, "a sofa, empty, then with somebody asleep on it"),
}
icons.add(PICTURES, {"life_candle": (2, {"story"}), "life_walk": (2, {"story"}), "life_clock": (4, {"story"}),
                     "snake": (3, {"animal", "story"}), "couch": (2, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

GOLD, ICE, BLOOD = ("yellow", "white"), ("cyan", "white"), ("red", "white")
DUSK, LEAF, FIRE = ("purple", "white"), ("green", "white"), ("white", "yellow")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# The chorus: seconds from its first bar line, picture, step, colours, (line, first word, words). It comes twice, 48
# bars and 47 lines of the page apart.
CHORUS = [
    (2.00, "road", 2, ICE, (9, 1, 3)),
    (4.40, "couch", 1, DUSK, (10, 5, 1)),
    (5.95, "house", 1, GOLD, (11, 3, 3)),
    (8.15, "falling", 0, BLOOD, (12, 6, 1)),
    (9.35, "mountain_climber", 1, LEAF, (13, 0, 2)),
    (11.05, "scales", 0, BLOOD, (14, 0, 3)),
    (12.35, "tally", 4, ICE, (14, 6, 2)),
    (15.00, "steering_wheel", 1, GOLD, (16, 1, 1)),
    (16.90, "falling", 2, BLOOD, (17, 1, 1)),
    (18.05, "open_book", 3, LEAF, (17, 3, 1)),
    (24.95, "bubble", 0, ICE, (20, 1, 3)),
    (29.50, "heart", 1, BLOOD, (21, 4, 3)),
]
# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3. The
# first three were too faint for it: they are the same sample as at 126.5, matched 48 bars earlier.
LINES = [
    (36.50, "life_candle", 0, FIRE, (5, 3, 2)),
    (38.00, "life_candle", 1, FIRE, (5, 5, 2)),
    (39.50, "life_candle", 2, FIRE, (5, 7, 2)),
    (44.95, "cash", 1, LEAF, (8, 1, 3)),
    *[(round(bar(24) + at, 2), name, k, colours, ref) for at, name, k, colours, ref in CHORUS],
    (78.10, "drum_kit", 1, GOLD, (30, 7, 3)),
    (79.95, "road", 0, ICE, (31, 8, 2)),
    (81.45, "suitcase", 1, DUSK, (32, 6, 3)),
    (83.75, "mask", 1, DUSK, (33, 5, 3)),
    (84.95, "snake", 1, LEAF, (34, 3, 2)),
    (87.30, "thermometer", 3, BLOOD, (35, 6, 2)),
    (88.50, "police_siren", 1, ("red", "blue"), (36, 0, 1)),
    (89.90, "lungs", 1, ICE, (36, 7, 2)),
    (92.05, "parent_and_child", 0, GOLD, (37, 2, 3)),
    (93.90, "candle", 0, FIRE, (38, 1, 3)),
    (96.45, "jigsaw_heart", 0, DUSK, (39, 6, 3)),
    (98.60, "crown", 1, GOLD, (40, 3, 3)),
    (100.30, "stairway", 2, ICE, (41, 4, 2)),
    (102.15, "runner", 0, LEAF, (42, 3, 3)),
    (103.45, "champagne", 1, GOLD, (43, 0, 2)),
    (106.10, "cocktail", 0, ICE, (44, 0, 2)),
    (107.40, "falling_glass", 0, DUSK, (45, 0, 2)),
    (108.70, "person", 0, ICE, (45, 6, 2)),
    (109.95, "lion", 1, GOLD, (46, 3, 1)),
    (111.40, "gold_bar", 1, GOLD, (47, 2, 2)),
    (112.60, "person", 0, BLOOD, (47, 7, 2)),
    (126.50, "life_candle", 2, FIRE, (5, 3, 2)),
    (128.00, "life_candle", 3, FIRE, (5, 5, 2)),
    (129.50, "life_candle", 4, FIRE, (5, 7, 2)),
    *[(round(bar(72) + at, 2), name, k, SIX, (ref[0] + 47, *ref[1:])) for at, name, k, _, ref in CHORUS],
]
# Pictures with no words, by bar: a life starting, and the same life at the other end.
SCENES = {0: ("sprout", 0, LEAF), 1.5: ("sprout", 1, LEAF), 3: ("life_walk", 0, GOLD), 6: ("life_walk", 1, GOLD),
          9: ("life_walk", 2, GOLD), 12: ("hourglass", 0, ICE), 14: ("life_candle", 0, FIRE), 65: ("hourglass", 1, ICE),
          89: ("life_candle", 4, FIRE), 90: ("life_walk", 2, DUSK), 93: ("life_walk", 3, DUSK), 95: ("hourglass", 3, ICE),
          103: ("life_candle", 4, FIRE), 104: ("life_candle", 5, DUSK), 108: ("sprout", 1, LEAF), 109.5: ("sprout", 2, LEAF)}
# What goes by between the phrases in the loud parts.
PASSING = (("hourglass", 1), ("ecg", 1), ("life_walk", 2), ("tally", 4), ("dice", 1), ("life_candle", 1))
HITS = {16: GOLD, 44: ICE, 56: BLOOD, 72: SIX}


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
BEAMS = {"growing up": (LEAF, N, W, "bloom twin"), "the bass": (GOLD, Y, W, "rails weave gate_rush"),
         "chorus 1": (ICE, C, W, "pinwheel rails scissor weave"), "verse": (DUSK, V, W, "orbit"),
         "verse, bass": (ICE, C, B, "gate_rush weave"), "family": (GOLD, Y, W, "twin bloom orbit"),
         "last bars": (BLOOD, R, W, "gate_rush star_chase rails pinwheel"), "one life": (DUSK, V, W, "bloom twin"),
         "chorus 2": (GOLD, Y, C, "star_chase pinwheel gate_rush iris"), "growing old": (DUSK, V, B, "twin orbit"),
         "out": (DUSK, V, W, "twin")}
CALM = "haze:light_sheet_sweep haze:liquid_sky haze:searchlights haze:breathing_cone haze:portal haze:ceiling_and_floor"
HARD = ("haze:scissor_planes reel:cross_curtain geo:nested_triangles haze:triangle_corridor reel:corner_beams geo:moire "
        "haze:three_planes reel:radial_star haze:fan_swing geo:star_8_3 reel:lattice_dense geo:nested_squares")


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
        clock = icons.icon("life_clock", DROPS.index(n), what, 330, each=what == SIX)
        s.slam(n, "DROP: the clock", clock, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(2, 102):                                          # after that only the candle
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
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 16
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
