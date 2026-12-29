"""Echo, RSCL, Repiet & Julia Kleijn: one word, and everything on the wall repeating after it.

125 BPM, bar 0 on the first sample, drops at bars 16 and 52. The song's trick is a line that is cut off in the middle of
its last word, and the word then lands on the next bar line. So does the picture: the word on its own, each time with
one more smaller copy trailing behind it. The person on the wall gets copies too (bars 24 and 60, where nobody sings).
Meanwhile somebody goes one turn further into a maze each time the line about it comes round.

From bar 52 everything has every colour. The last word comes at bar 68, after the music has stopped, and is answered by
one very small one.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/echo-lyrics.txt. Without the page the pictures play alone; the one word drawn here is the title.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Echo"
ARTIST = "RSCL, Repiet, Julia Kleijn"
CREDITS = ((58, "RSCL"), (61, "REPIET"), (66, "JULIA KLEIJN"))
AUDIO = "music/echo.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "echo-lyrics.txt"
DURATION = 134.4
BPM, BAR0 = 125.0, 0.017
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (16, 20, 24, 28, 52, 56, 60, 64, 68)
PEAK = 52
GAPS = (range(15, 16), range(31, 32), range(51, 52), range(67, 70))
SECTIONS = [(-1, "calling out"), (12, "held breath 1"), (16, "echo 1"), (32, "lost"), (48, "held breath 2"), (52, "echo 2"),
            (68, "the last one")]
HARD_SECTIONS = {"echo 1", "echo 2"}
END = 134.1


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "calling out")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move

_WORD = ([[-62, 100], [-100, 100], [-100, 0], [-62, 0]], [[-100, 50], [-68, 50]], [[-8, 100], [-46, 100], [-46, 0], [-8, 0]],
         [[8, 100], [8, 0]], [[46, 100], [46, 0]], [[8, 50], [46, 50]], [[62, 100], [100, 100], [100, 0], [62, 0], [62, 100]])


def echo_word(k: int = 0) -> list:
    """The title in block letters: 0 to 2 with that many copies under it, each smaller; 3 with the copies dying away to
    plain lines; 4 one very small one."""
    k %= 5
    rows = ([(1, -45)], [(.95, -10), (.6, -84)], [(.9, 12), (.58, -56), (.34, -98)],
            [(.86, 20), (.55, -40), (.32, -76)], [(.3, -15)])[k]
    out = [(i % 2, [[x * size, low + y * size * .9] for x, y in stroke]) for i, (size, low) in enumerate(rows) for stroke in _WORD]
    return out + ([(1, [[-20, -87], [20, -87]]), (0, [[-10, -97], [10, -97]])] if k == 3 else [])


def echo_person(k: int = 0) -> list:
    """Somebody with their arms out, and k smaller copies of them going away to the side."""
    k %= 4
    man = [_arc(0, 62, 15, 15, 0, 360, 7), [[0, 47], [0, -10]], [[-24, -70], [0, -10], [24, -70]], [[-36, 34], [0, 24], [36, 34]]]
    out, x = [], (0, -26, -44, -56)[k]
    for i in range(k + 1):
        size = 1.1 * .7 ** i
        out += [(i % 2, _move(s, scale=size, dx=x, dy=-4)) for s in man]
        x += 62 * .72 ** i
    return out


def echo_maze(k: int = 0) -> list:
    """A square maze seen from above, somebody in it: 0 at the way in, 1 a ring further, 2 stuck in the middle."""
    k %= 3
    walls = [[[-14, 90], [-90, 90], [-90, -90], [90, -90], [90, 90], [14, 90]],
             [[60, 14], [60, 60], [-60, 60], [-60, -60], [60, -60], [60, -14]],
             [[-30, -14], [-30, 30], [30, 30], [30, -30], [-30, -30]]]
    x, y = ((0, 76), (75, 0), (0, 0))[k]
    return [(0, w) for w in walls] + [(0, [[-90, 0], [-60, 0]]), (1, _arc(x, y, 9, 9, 0, 360, 6))]


def canyon_shout(k: int = 0) -> list:
    """Somebody shouting across a canyon: 0 the call going out, 1 it coming back smaller off the far wall."""
    k %= 2
    out = [(0, [[-95, -30], [-44, -30], [-54, -58], [-42, -92]]), (0, [[62, 88], [52, 40], [66, -4], [54, -48], [64, -92]]),
           (0, _arc(-66, 26, 12, 12, 0, 360, 7)), (0, [[-66, 14], [-68, -6]]), (0, [[-78, -30], [-68, -6], [-58, -30]]),
           (0, [[-68, 6], [-50, 12], [-52, 24]])]
    for i in range(3):
        if k == 0:
            out.append((1, _arc(-50, 26, 18 + 22 * i, 18 + 22 * i, -32, 32, 4)))
        else:
            out.append((1, _arc(58, 26, 18 + 22 * i, 9 + 9 * i, 150, 210, 4)))
    return out


PICTURES = {
    "echo_word": icons.Icon(echo_word, 5, {11: 40}, "the word echo with smaller copies trailing under it"),
    "echo_person": icons.Icon(echo_person, 4, {11: 60}, "one person, then more and more smaller copies of them"),
    "echo_maze": icons.Icon(echo_maze, 3, {11: 40}, "somebody going further into a square maze"),
    "canyon_shout": icons.Icon(canyon_shout, 2, {11: 60}, "a shout across a canyon, and it coming back"),
}
icons.add(PICTURES, {"echo_word": (4, {"story"}), "echo_person": (3, {"story"}), "echo_maze": (2, {"story"}),
                     "canyon_shout": (3, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

ICE, DUSK, ROSE = ("cyan", "white"), ("purple", "white"), ("red", "white")
DEEP, GOLD, LEAF = ("cyan", "purple"), ("yellow", "white"), ("green", "white")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (line, first word, words). Times: a speech recogniser's word times on the MP3, and
# the voice matched against its own repeats.
LINES = [
    (7.46, "thinking_head", 0, ICE, (1, 0, 2)),
    (9.60, "echo_maze", 0, ICE, (1, 3, 3)),
    (15.05, "head_nod", 0, DUSK, (2, 0, 2)),
    (17.10, "dizzy", 0, ROSE, (2, 3, 2)),
    (21.62, "trapped", 0, DEEP, (3, 1, 2)),
    (29.42, "trapped", 1, DEEP, (4, 1, 2)),
    (37.10, "trapped", 2, DEEP, (5, 1, 2)),
    (52.46, "trapped", 2, DEEP, (6, 1, 2)),
    (61.18, "thinking_head", 1, ICE, (7, 0, 2)),
    (63.30, "echo_maze", 1, ICE, (7, 3, 3)),
    (68.82, "head_nod", 0, DUSK, (8, 0, 2)),
    (70.90, "dizzy", 1, ROSE, (8, 3, 2)),
    (76.56, "thinking_head", 0, ICE, (9, 0, 2)),
    (78.70, "echo_maze", 2, ICE, (9, 3, 3)),
    (84.18, "head_nod", 0, DUSK, (10, 0, 2)),
    (86.28, "dizzy", 2, ROSE, (10, 3, 2)),
    (90.84, "trapped", 0, DEEP, (11, 1, 2)),
    (98.50, "trapped", 1, DEEP, (12, 1, 2)),
    (106.22, "trapped", 2, SIX, (13, 1, 2)),
    (121.56, "trapped", 1, SIX, (14, 1, 2)),
    (129.26, "trapped", 2, SIX, (15, 1, 2)),
]
# Pictures with no words, by bar. 11.93 and 47.96: the word sung whole, before each drop.
SCENES = {0: ("canyon_shout", 0, ICE), 1.8: ("canyon_shout", 1, ICE), 6.5: ("echo_person", 0, DUSK), 11.93: ("echo_word", 0, DEEP),
          13.5: ("canyon_shout", 0, ICE), 31: ("echo_person", 3, DUSK), 35: ("canyon_shout", 1, ICE), 38: ("spiral", 0, DUSK),
          42.7: ("echo_person", 1, DUSK), 47.96: ("echo_word", 1, DEEP), 49.6: ("canyon_shout", 0, ICE), 69: ("echo_word", 4, ICE)}
# What goes by between the phrases in the loud parts.
PASSING = (("eyes", 1), ("tunnel", 0), ("compass", 1), ("spiral", 1), ("canyon_shout", 0), ("wave", 0))
HITS = {16: ("echo_word", 1, DEEP), 20: ("echo_word", 2, DEEP), 24: ("echo_person", 2, GOLD), 28: ("echo_word", 3, DEEP),
        52: ("echo_word", 1, SIX), 56: ("echo_word", 2, SIX), 60: ("echo_person", 3, SIX), 64: ("echo_word", 3, SIX),
        68: ("echo_word", 3, SIX)}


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
BEAMS = {"calling out": (ICE, C, W, "twin bloom"), "held breath 1": (DUSK, V, W, "orbit"),
         "echo 1": (DEEP, C, V, "rails gate_rush weave pinwheel"), "lost": (DUSK, V, C, "orbit twin bloom"),
         "held breath 2": (ICE, C, W, "bloom"), "echo 2": (GOLD, Y, C, "star_chase pinwheel gate_rush iris"),
         "the last one": (ICE, C, W, "twin")}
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
    for n in range(1, 68):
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
