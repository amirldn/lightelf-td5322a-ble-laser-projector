"""Skin Tight, Mr Eazi feat. Efya: two hearts that start apart and end up locked together.

100 BPM Afrobeats. The bar lines are half a beat before where the analyser put them: that is where the bass comes in
and stops at every section, and where the title lands in each chorus. Hits at bars 25, 65 and 89; the choruses, bars
17 and 53, open on the title itself.

The hearts are the character: a gap between them in the first verse, a little less each time, touching by the first
chorus, joined by the second. An empty wallet is the other running joke: no money, and still side by side. Every
colour waits for bar 89.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/skin-tight-lyrics.txt. Without the page the pictures play alone. (Lines 27 to 34 of the page are a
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

TITLE = "Skin Tight"
ARTIST = "Mr Eazi, Efya"
CREDITS = ((98, "MR EAZI"), (99, "EFYA"), (102, "SKIN TIGHT"))
AUDIO = "music/skin-tight.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "skin-tight-lyrics.txt"
DURATION = 254.25
BPM, BAR0 = 100.073, 0.597
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (25, 65, 89)
PEAK = 89
SECTIONS = [(-1, "intro"), (9, "ask 1"), (17, "chorus 1"), (25, "sweet 1"), (33, "nobody"), (37, "verse"),
            (45, "ask 2"), (53, "chorus 2"), (61, "hush"), (65, "sweet 2"), (69, "Efya"), (77, "love ya"),
            (81, "chorus 3"), (89, "last dance"), (97, "goodbye")]
HARD_SECTIONS = {"chorus 1", "sweet 1", "chorus 2", "sweet 2", "last dance"}
END = 251.5


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "intro")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def _heart(x: float, y: float, s: float, turn: float = 0) -> list:
    half = [(0, -50), (32, -18), (46, 10), (42, 32), (24, 42), (8, 36), (0, 20)]
    a = math.radians(turn)
    return [[x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))]
            for u, v in half + [(-u, v) for u, v in reversed(half[:-1])]]


def two_hearts(k: int = 0) -> list:
    """Two hearts closing the gap: 0 far apart, 1 nearer, 2 touching, 3 overlapping, 4 locked together and shining."""
    k %= 5
    apart, s = (62, 48, 36, 24, 17)[k], (0.62, 0.72, 0.8, 0.95, 1.05)[k]
    lean = (0, 0, 6, 10, 14)[k]
    out = [(0, _heart(-apart, 0, s, lean)), (1, _heart(apart, 0, s, -lean))]
    if k < 2:                                                        # pulling towards each other
        out += [(1, [[side * (18 - 8 * k), 62], [side * (6 - 3 * k), 52], [side * (18 - 8 * k), 42]]) for side in (-1, 1)]
    if k == 4:
        out += [(i % 2, [[78 * math.cos(a), 78 * math.sin(a)], [96 * math.cos(a), 96 * math.sin(a)]])
                for i, a in enumerate(map(math.radians, (50, 90, 130, 215, 325)))]
    return out


def empty_wallet(k: int = 0) -> list:
    """A wallet with nothing in it: 0 shut, 1 held upside down, and only a moth comes out."""
    k %= 2
    if k == 0:
        return [(0, [[-74, -46], [-74, 40], [74, 40], [74, -46], [-74, -46]]), (0, [[-74, 24], [74, 24]]),
                (1, [[74, 10], [40, 10], [32, -4], [40, -18], [74, -18]]), (1, _arc(50, -4, 5, 5, 0, 360, 5))]
    out = [(0, [[-80, 20], [-66, 80], [0, 62], [66, 80], [80, 20], [0, 4], [-80, 20]]), (0, [[0, 62], [0, 4]])]
    out += [(1, [[0, -40], [side * 40, -14], [side * 46, -42], [side * 10, -56], [side * 34, -84], [side * 8, -84], [0, -62]])
            for side in (-1, 1)]
    return out + [(0, [[0, -36], [0, -80]]), (0, [[-10, -20], [0, -36], [10, -20]])]


def talking_drum(k: int = 0) -> list:
    """A West African talking drum with its hooked stick: 0 the stick back, 1 on the skin, the sound coming off."""
    k %= 2
    out = [(0, _arc(-10, 58, 46, 12, 0, 360, 10)), (0, _arc(-10, -62, 46, 12, 180, 360, 6)),
           (0, [[-56, 58], [-24, 0], [-56, -62]]), (0, [[36, 58], [4, 0], [36, -62]])]
    out += [(1, [[x, 48], [-10 + (x + 10) * 0.3, 0], [x, -72]]) for x in (-34, -10, 14)]
    if k == 0:
        return out + [(1, [[92, 60], [66, 92], [48, 90], [44, 82]])]
    return out + [(1, [[92, 40], [54, 78], [36, 74], [30, 64]]), (0, [[-62, 72], [-80, 84]]), (0, [[-66, 58], [-88, 60]])]


def soup_bowl(k: int = 0) -> list:
    """A bowl of soup with a spoon in it, the steam curling one way and then the other."""
    k %= 2
    d = 8 if k else -8
    out = [(0, [[-76, 0], [76, 0]]), (0, _arc(0, 0, 70, 62, 180, 360, 9)), (0, [[-26, -66], [26, -66]]),
           (1, [[24, 0], [68, 58], [80, 62], [82, 50], [70, 46]])]
    return out + [(1, [[x, 14], [x + d, 30], [x - d, 48], [x + d, 66]]) for x in (-40, -10)]


PICTURES = {
    "two_hearts": icons.Icon(two_hearts, 5, {11: 40}, "two hearts closing the gap until they lock together"),
    "empty_wallet": icons.Icon(empty_wallet, 2, {11: 40}, "a wallet, shut, then upside down with only a moth in it"),
    "talking_drum": icons.Icon(talking_drum, 2, {11: 60}, "a West African talking drum and its hooked stick"),
    "soup_bowl": icons.Icon(soup_bowl, 2, {11: 40}, "a bowl of soup, steaming"),
}
icons.add(PICTURES, {"two_hearts": (3, {"love", "story"}), "empty_wallet": (2, {"story"}),
                     "talking_drum": (4, {"story"}), "soup_bowl": (2, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

WARM, ROSE, NIGHT = ("yellow", "white"), ("red", "yellow"), ("purple", "cyan")
SEA, GREEN, PALE = ("cyan", "white"), ("green", "yellow"), ("white", "red")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3, and
# where it lost the thread, the same words one chorus earlier or later, a whole number of bars away.
LINES = [
    (7.10, "microphone", 0, WARM, (1, 1, 3)),
    (18.96, "eyes", 1, WARM, (3, 0, 3)),
    (20.94, "heart_in_hands", 0, ROSE, (4, 2, 3)),
    (23.90, "padlock", 2, ROSE, (4, 8, 5)),
    (26.90, "scribble", 1, NIGHT, (5, 6, 2)),
    (28.70, "handshake", 1, SEA, (5, 9, 3)),
    (30.90, "heart_in_hands", 1, ROSE, (6, 2, 3)),
    (33.50, "padlock", 2, ROSE, (6, 8, 5)),
    (36.60, "scribble", 1, NIGHT, (7, 6, 2)),
    (38.45, "handshake", 1, SEA, (7, 9, 3)),
    (41.37, "two_hearts", 2, ROSE, (8, 6, 2)),
    (43.50, "couple", 0, WARM, (9, 4, 3)),
    (45.80, "empty_wallet", 0, GREEN, (10, 4, 3)),
    (48.18, "embrace", 0, WARM, (11, 2, 3)),
    (50.96, "two_hearts", 3, ROSE, (12, 7, 2)),
    (53.05, "couple", 1, WARM, (12, 13, 3)),
    (55.40, "empty_wallet", 1, GREEN, (13, 5, 3)),
    (57.70, "embrace", 1, WARM, (14, 2, 3)),
    (59.10, "microphone", 1, WARM, (15, 0, 5)),
    (64.35, "lips", 1, ROSE, (16, 1, 3)),
    (69.20, "cherry_heart", 0, ROSE, (17, 1, 1)),
    (74.20, "crown", 1, WARM, (18, 1, 3)),
    (84.30, "person", 0, SEA, (20, 0, 1)),
    (85.95, "heart_in_hands", 2, ROSE, (20, 4, 3)),
    (88.45, "fingers", 0, WARM, (21, 3, 4)),
    (90.60, "gem", 1, SEA, (21, 7, 4)),
    (92.40, "crown", 0, WARM, (22, 3, 2)),
    (97.15, "runner", 0, NIGHT, (23, 9, 1)),
    (98.90, "house", 1, WARM, (23, 11, 3)),
    (100.90, "soup_bowl", 0, GREEN, (24, 3, 3)),
    (102.80, "house", 1, WARM, (25, 4, 3)),
    (105.35, "infinity", 1, ROSE, (26, 5, 3)),
    (107.34, "heart_in_hands", 2, ROSE, (35, 2, 3)),
    (110.25, "padlock", 2, ROSE, (35, 8, 5)),
    (113.20, "scribble", 0, NIGHT, (36, 6, 2)),
    (115.10, "handshake", 1, SEA, (36, 9, 3)),
    (116.90, "heart_in_hands", 1, ROSE, (37, 2, 3)),
    (119.85, "padlock", 2, ROSE, (37, 8, 5)),
    (122.46, "heart", 2, NIGHT, (38, 4, 3)),
    (124.70, "handshake", 1, SEA, (38, 9, 3)),
    (127.70, "two_hearts", 3, ROSE, (39, 6, 1)),
    (129.85, "couple", 0, WARM, (40, 4, 3)),
    (132.10, "empty_wallet", 0, GREEN, (41, 5, 3)),
    (134.50, "embrace", 0, WARM, (42, 2, 3)),
    (137.29, "two_hearts", 4, ROSE, (43, 6, 2)),
    (139.40, "couple", 1, WARM, (44, 4, 3)),
    (141.70, "empty_wallet", 1, GREEN, (45, 5, 3)),
    (144.00, "embrace", 1, WARM, (45, 11, 3)),
    (145.45, "microphone", 1, WARM, (46, 0, 5)),
    (150.66, "lips", 1, ROSE, (47, 1, 3)),
    (155.10, "cherry_heart", 0, ROSE, (48, 1, 1)),
    (160.50, "lips", 0, ROSE, (49, 1, 3)),
    (166.35, "heart_arrow", 1, ROSE, (51, 2, 4)),
    (169.60, "heart_in_hands", 1, ROSE, (52, 2, 3)),
    (171.40, "heart_arrow", 0, ROSE, (53, 3, 4)),
    (174.10, "teardrop", 0, SEA, (54, 0, 4)),
    (176.20, "heart_arrow", 1, ROSE, (55, 2, 4)),
    (179.10, "infinity", 2, NIGHT, (56, 0, 2)),
    (181.00, "heart_arrow", 0, ROSE, (57, 2, 4)),
    (184.10, "cash", 1, GREEN, (58, 2, 1)),
    (190.95, "heart_arrow", 1, ROSE, (59, 2, 4)),
    (194.86, "two_hearts", 4, ROSE, (63, 6, 2)),
    (196.95, "couple", 0, WARM, (64, 4, 3)),
    (199.10, "empty_wallet", 0, GREEN, (65, 4, 3)),
    (201.50, "embrace", 0, WARM, (65, 9, 3)),
    (204.45, "two_hearts", 4, ROSE, (66, 6, 2)),
    (206.55, "couple", 1, WARM, (66, 12, 3)),
    (208.70, "empty_wallet", 1, GREEN, (67, 4, 3)),
    (211.10, "embrace", 1, WARM, (67, 9, 3)),
    (212.60, "microphone", 1, WARM, (68, 0, 5)),
    (221.20, "rings", 1, SIX, (71, 2, 4)),
    (223.80, "talking_drum", 1, SIX, (72, 0, 3)),
    (226.38, "talking_drum", 0, SIX, (73, 2, 3)),
    (240.40, "rings", 1, SIX, (76, 2, 4)),
]
# Pictures with no words, by bar: the evening it starts on, the drum, the hearts still apart, and the night it ends on.
SCENES = {0.5: ("sunset", 0, WARM), 2: ("sunset", 1, ROSE), 4: ("sunset", 3, NIGHT), 5: ("talking_drum", 0, WARM),
          6: ("talking_drum", 1, WARM), 7: ("two_hearts", 0, ROSE), 33: ("two_hearts", 0, NIGHT), 34: ("two_hearts", 1, ROSE),
          39.5: ("soup_bowl", 1, GREEN), 61: ("moon", 0, NIGHT), 68: ("face_profile", 2, ROSE), 78: ("two_hearts", 3, ROSE),
          97: ("moon", 1, NIGHT), 101: ("two_hearts", 4, SIX)}
# What goes by between the phrases in the loud parts.
PASSING = (("talking_drum", 1), ("dancer", 0), ("palm", 0), ("samba_dancer", 0), ("steel_pan", 0), ("dancer", 1))
HITS = {25: ROSE, 65: WARM, 89: SIX}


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
BEAMS = {"intro": (WARM, Y, W, "bloom"), "ask 1": (NIGHT, V, C, "orbit twin"),
         "chorus 1": (ROSE, R, Y, "weave rails"), "sweet 1": (WARM, Y, R, "weave pinwheel iris star_chase"),
         "nobody": (SEA, C, W, "twin"), "verse": (GREEN, C, Y, "orbit fan_scan"), "ask 2": (NIGHT, V, C, "bloom orbit"),
         "chorus 2": (ROSE, R, Y, "rails weave iris"), "hush": (NIGHT, V, W, "twin"),
         "sweet 2": (WARM, Y, R, "pinwheel weave"), "Efya": (NIGHT, V, C, "bloom"), "love ya": (ROSE, R, W, "orbit"),
         "chorus 3": (ROSE, R, Y, "twin"), "last dance": (GREEN, C, R, "star_chase pinwheel iris weave"),
         "goodbye": (NIGHT, V, W, "bloom")}
CALM = "haze:light_sheet_sweep haze:breathing_cone haze:liquid_sky haze:searchlights geo:waves_flow haze:portal"
HARD = ("haze:fan_swing haze:laser_harp geo:star_7_3 haze:scissor_planes reel:cross_curtain haze:sunburst_breathe "
        "geo:nested_squares haze:three_planes reel:corner_beams geo:moire reel:radial_star haze:triangle_corridor")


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
        hearts = icons.icon("two_hearts", 4, what, 330, each=what == SIX)
        s.slam(n, "DROP: the hearts, locked", hearts, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 101):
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
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 25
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
