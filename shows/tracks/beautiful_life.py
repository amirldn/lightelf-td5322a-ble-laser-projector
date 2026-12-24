"""Beautiful Life, Ocean's Four feat. Adam Clay: a hot-air balloon that goes a little higher each time it is told to.

127.68 BPM house, a kick on every beat. Hits at bars 49, 65, 81, 122 and 130; the two breaks before 49 and 122 are
nine bars long, not eight, because the voice has the ninth to itself.

The balloon is the character. It stands on the grass through the intro, and in both breaks it climbs one step per
repeat of the line until the sun is beside it. The hook has a flower that opens a petal ring at a time, and the hits
are the sun, smiling. Bar 130, the last chorus, is the first place with every colour; a rainbow ends it.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/beautiful-life-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Beautiful Life"
ARTIST = "Ocean's Four, Adam Clay"
CREDITS = ((162, "OCEAN'S FOUR"), (165, "ADAM CLAY"), (173, "BEAUTIFUL LIFE"))
AUDIO = "music/beautiful-life.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "beautiful-life-lyrics.txt"
DURATION = 336.797
BPM, BAR0 = 127.679, 0.641
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (49, 65, 81, 122, 130)
PEAK = 130
SECTIONS = [(-1, "intro"), (24, "verse 1"), (32, "chorus 1"), (40, "climb 1"), (49, "drop 1"), (65, "chorus 2"),
            (81, "groove"), (97, "verse 2"), (113, "climb 2"), (122, "drop 2"), (130, "THE chorus"), (154, "outro"),
            (170, "goodbye")]
HARD_SECTIONS = {"drop 1", "chorus 2", "groove", "drop 2", "THE chorus", "outro"}
END = 336.4


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "intro")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def _cloud(x: float, y: float, w: float) -> list:
    return [[x - w, y], [x - 0.6 * w, y + 0.5 * w], [x, y + 0.7 * w], [x + 0.6 * w, y + 0.5 * w], [x + w, y], [x - w, y]]


def hot_air_balloon(k: int = 0) -> list:
    """A hot-air balloon: 0 on the grass, then one step higher each time, past the clouds, to 7 beside the sun."""
    k %= 8
    up = -38 + 11 * k
    bag = [[-9, -22], [-30, 4], [-34, 24], [-22, 42], [0, 48], [22, 42], [34, 24], [30, 4], [9, -22], [-9, -22]]
    ribs = [[-9, -22], [-12, 14], [0, 48], [12, 14], [9, -22]]
    basket = [[-8, -34], [-7, -46], [7, -46], [8, -34], [-8, -34]]
    out = [(r, _move(s, dy=up)) for r, s in ((0, bag), (1, ribs), (0, basket))]
    if k == 0:
        return out + [(1, [[-95, -86], [95, -86]])]
    sink = 26 * k                                                    # the clouds drop away as it goes up
    out += [(1, _cloud(x, y, w)) for x, y, w in ((-70, 80 - sink, 20), (70, 150 - sink, 18)) if -92 < y < 70]
    if k == 7:
        out += [(1, _arc(72, 62, 12, 12, 0, 360, 6))]
        out += [(1, [[72 + 17 * c, 62 + 17 * s], [72 + 24 * c, 62 + 24 * s]])
                for c, s in ((math.cos(a), math.sin(a)) for a in map(math.radians, range(0, 360, 90)))]
    return out


def flower(k: int = 0) -> list:
    """A flower opening: 0 a bud, 1 half open, 2 open, 3 wide open with the petals out."""
    k %= 4
    out = [(1, [[0, -92], [4, -50], [0, -6]]), (1, [[3, -58], [30, -40], [44, -52], [20, -66], [3, -58]])]
    if k == 0:
        return out + [(0, [[0, -6], [-16, 14], [-8, 40], [0, 52], [8, 40], [16, 14], [0, -6]]), (0, [[0, -6], [0, 34]])]
    count, reach = (0, 3, 5, 8)[k], (0, 52, 56, 60)[k]
    turns = [30 + 60 * i for i in range(3)] if k == 1 else [90 + 360 / count * i for i in range(count)]
    y, wide = (4, 26, 30)[k - 1], (22, 30, 20)[k - 1]
    for a in turns:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        out.append((0, [[u * c - v * s, y + u * s + v * c] for u, v in
                        ((12, 0), (reach * 0.7, wide * 0.6), (reach, 0), (reach * 0.7, -wide * 0.6), (12, 0))]))
    return out + [(1, _arc(0, y, 10, 10, 0, 360, 6))]


def smiling_sun(k: int = 0) -> list:
    """The sun with a smile, its rays long and short by turns."""
    k %= 2
    out = [(0, _arc(0, 0, 50, 50, 0, 360, 14)), (1, _arc(0, -4, 28, 24, 200, 340, 6))]
    out += [(1, _arc(x, 16, 7, 8, 0, 180, 3)) for x in (-18, 18)]
    for i in range(10):
        a, far = math.radians(90 + 36 * i), 94 if i % 2 == k else 76
        out.append((i % 2, [[60 * math.cos(a), 60 * math.sin(a)], [far * math.cos(a), far * math.sin(a)]]))
    return out


def open_cage(k: int = 0) -> list:
    """A birdcage with its door open: 0 the bird at the door, 1 the bird away and up."""
    k %= 2
    cage = [[-70, -84], [-70, 10], [-58, 38], [-30, 50], [-2, 38], [10, 10], [10, -84], [-70, -84]]
    bars = [(1, [[x, -84], [x, 44]]) for x in (-50, -30, -10)]
    door = (0, [[10, -60], [40, -72], [40, -14], [10, -6]])
    x, y, s = ((44, 26, 0.8), (62, 66, 1.0))[k]
    bird = [[x - 30 * s, y + 14 * s], [x - 12 * s, y + 18 * s], [x, y], [x + 12 * s, y + 18 * s], [x + 30 * s, y + 14 * s]]
    return [(0, cage), *bars, door, (1, bird)]


def rainbow_clouds(k: int = 0) -> list:
    """A rainbow from cloud to cloud, which rock up and down by turns."""
    k %= 2
    out = [(i % 2, _arc(0, -30, r, r, 180, 0, 10)) for i, r in enumerate((86, 72, 58, 44))]
    return out + [(1, _cloud(x, -54 + (8 if (x > 0) == k else 0), 27)) for x in (-66, 66)]


PICTURES = {
    "hot_air_balloon": icons.Icon(hot_air_balloon, 8, {11: 40}, "a hot-air balloon, higher each step until it meets the sun"),
    "flower": icons.Icon(flower, 4, {11: 40}, "a flower opening, from bud to full bloom"),
    "smiling_sun": icons.Icon(smiling_sun, 2, {6: 140}, "the sun with a smile, its rays long and short"),
    "open_cage": icons.Icon(open_cage, 2, {11: 40}, "a birdcage with its door open, the bird flying out"),
    "rainbow_clouds": icons.Icon(rainbow_clouds, 2, {11: 40}, "a rainbow from cloud to cloud"),
}
icons.add(PICTURES, {"hot_air_balloon": (3, {"travel", "story"}), "flower": (2, {"love", "story"}),
                     "smiling_sun": (4, {"story"}), "open_cage": (2, {"story"}), "rainbow_clouds": (3, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

SKY, SUN, ROSE = ("cyan", "white"), ("yellow", "white"), ("red", "yellow")
LEAF, DUSK, DAWN = ("green", "white"), ("purple", "cyan"), ("white", "yellow")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3.
LINES = [
    (47.82, "open_cage", 0, SKY, (2, 6, 3)),
    (49.74, "open_cage", 1, SKY, (3, 0, 3)),
    (51.70, "birds", 1, SKY, (4, 0, 3)),
    (54.60, "globe", 3, LEAF, (5, 3, 3)),
    (57.40, "couple", 0, ROSE, (6, 0, 3)),
    (59.10, "couple", 1, ROSE, (6, 3, 3)),
    (61.98, "hot_air_balloon", 1, SKY, (7, 1, 4)),
    (63.80, "thinking_head", 1, DUSK, (7, 5, 4)),
    (67.26, "flower", 0, ROSE, (8, 3, 2)),
    (69.30, "sunglasses", 1, SKY, (9, 0, 3)),
    (71.70, "smiling_sun", 0, SUN, (10, 2, 1)),
    (74.85, "flower", 1, ROSE, (11, 3, 2)),
    *[(76.76 + 1.873 * i, "hot_air_balloon", i + 1, SKY if i % 2 else DAWN, (12 + i, 0, 4)) for i in range(7)],
    (90.90, "flower", 2, ROSE, (22, 3, 2)),
    (106.90, "hot_air_balloon", 3, SKY, (23, 0, 4)),
    (114.40, "hot_air_balloon", 5, SKY, (24, 0, 4)),
    (124.35, "hot_air_balloon", 6, SKY, (25, 1, 4)),
    (126.10, "dizzy", 1, DUSK, (25, 5, 4)),
    (129.40, "flower", 3, ROSE, (26, 3, 2)),
    (131.30, "laugh", 0, SUN, (27, 0, 3)),
    (133.80, "smiling_sun", 1, SUN, (28, 2, 1)),
    (136.90, "globe", 3, LEAF, (29, 3, 2)),
    (138.72, "hot_air_balloon", 7, SKY, (30, 0, 4)),
    (140.70, "thinking_head", 0, DUSK, (30, 4, 4)),
    (144.35, "heart_in_hands", 1, ROSE, (31, 3, 2)),
    (146.28, "dancer", 3, SUN, (32, 0, 3)),
    (148.80, "palm_sunset", 1, SUN, (33, 2, 1)),
    (151.00, "flower", 3, ROSE, (34, 3, 2)),
    (158.55, "megaphone", 1, SUN, (35, 3, 3)),
    (166.10, "crowd", 1, SUN, (37, 3, 3)),
    (184.40, "globe", 0, LEAF, (40, 4, 3)),
    (187.40, "handshake", 1, ROSE, (41, 0, 2)),
    (189.40, "embrace", 1, ROSE, (41, 2, 2)),
    (191.30, "thinking_head", 2, DUSK, (42, 1, 2)),
    (193.10, "heart_in_hands", 2, ROSE, (42, 7, 2)),
    (204.10, "megaphone", 1, SUN, (45, 3, 3)),
    (213.96, "hot_air_balloon", 1, SKY, (47, 1, 4)),
    *[(213.96 + 1.873 * i, "hot_air_balloon", i + 1, DAWN if i % 2 else SKY, (47 + i, 0, 4)) for i in range(1, 7)],
    (228.10, "flower", 3, ROSE, (54, 3, 2)),
    (246.50, "hot_air_balloon", 7, SIX, (55, 1, 4)),
    (248.10, "dizzy", 0, SIX, (55, 5, 4)),
    (251.52, "flower", 3, SIX, (56, 3, 2)),
    (253.50, "sunglasses", 1, SIX, (57, 0, 3)),
    (255.90, "smiling_sun", 0, SIX, (58, 2, 1)),
    (259.02, "globe", 3, SIX, (59, 3, 2)),
    (261.00, "rocket", 1, SIX, (60, 0, 4)),
    (262.86, "thinking_head", 3, SIX, (60, 4, 4)),
    (266.46, "heart_in_hands", 3, SIX, (61, 3, 2)),
    (268.62, "dancer", 3, SIX, (62, 0, 3)),
    (270.96, "smiling_sun", 1, SIX, (63, 2, 1)),
    (274.08, "embrace", 1, SIX, (64, 3, 2)),
    (281.64, "flower", 3, SIX, (66, 3, 2)),
    (289.14, "rainbow_clouds", 0, SIX, (68, 3, 2)),
]
# Pictures with no words, by bar: the morning it starts on, a few between the verses, and the evening it ends on.
SCENES = {0.5: ("sunset", 2, SUN), 2: ("sunset", 1, SUN), 4: ("sunset", 0, SUN), 7: ("hot_air_balloon", 0, SKY),
          11: ("birds", 0, SKY), 15: ("flower", 0, ROSE), 19: ("palm_sunset", 0, SUN), 23: ("leaf", 0, LEAF),
          105: ("surfer", 0, SKY), 106: ("surfer", 1, SKY), 111: ("hot_air_balloon", 0, SKY),
          157: ("champagne", 1, SUN), 170: ("sunset", 0, SUN), 171: ("sunset", 1, ROSE), 172: ("sunset", 2, ROSE),
          175: ("sunset", 3, DUSK)}
# What goes by between the phrases in the loud parts.
PASSING = (("birds", 1), ("dancer", 0), ("paper_plane", 1), ("flower", 2), ("dancer", 1), ("balloon", 2))
HITS = {49: SUN, 65: ROSE, 81: SKY, 122: DAWN, 130: SIX}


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
BEAMS = {"intro": (SUN, Y, W, "twin bloom orbit fan_scan"), "verse 1": (SKY, C, W, "orbit twin"),
         "chorus 1": (ROSE, R, Y, "bloom fan_scan"), "climb 1": (SKY, C, W, "bloom"),
         "drop 1": (SUN, Y, W, "pinwheel star_chase weave gate_rush"), "chorus 2": (ROSE, R, Y, "iris pinwheel rails weave"),
         "groove": (SKY, C, W, "star_chase weave scissor pinwheel"), "verse 2": (LEAF, C, W, "orbit bloom twin fan_scan"),
         "climb 2": (DAWN, W, Y, "bloom"), "drop 2": (DAWN, Y, C, "gate_rush star_chase pinwheel iris"),
         "THE chorus": (ROSE, R, C, "pinwheel iris gate_rush weave star_chase"),
         "outro": (DUSK, V, C, "weave rails pinwheel star_chase"), "goodbye": (DUSK, V, W, "twin")}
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
        if n == PEAK:                                                # rising into the last chorus
            star = m.take_away(m.CYAN, m.WHITE)
            scenes = G.riser(lambda i: star[i % len(star)], 5)
            s._add(show.program(bar(128), "the sky opens", scenes), scenes=scenes, role="riser")
        sun = icons.icon("smiling_sun", 0, what, 330, each=what == SIX)
        s.slam(n, "DROP: the sun", sun, {6: 150}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 176):
        if PEAK - 2 <= n < PEAK:                                     # the rise has these two bars to itself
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
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 49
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
