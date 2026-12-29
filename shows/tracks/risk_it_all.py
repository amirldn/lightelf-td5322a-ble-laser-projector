"""Risk It All, SHY FX & Maverick Sabre: a tightrope walker, a long way up, going for a heart on the far side.

175 BPM drum and bass, bar 0 on the first sample (the bass comes in an eighth before where the analyser put the bar).
Hits at bars 40, 88, 106 and 122, each one a die landing: a one, then a three, a five, and at bar 122 the six, which
is also the first place with every colour.

The walker is further along the rope each time they are seen, and is across at bar 152, when the music has stopped.
The two holes in the bass (GAPS) are where the beams stop: first the rope wobbles, then somebody jumps a gap.

The words stay private: LINES only points at the lyrics page (line, first word, how many, from 0), read at run time
from music/risk-it-all-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import show

from .. import icons, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Risk It All"
ARTIST = "SHY FX, Maverick Sabre"
CREDITS = ((142, "RISK IT ALL"), (147, "SHY FX"), (149.5, "MAVERICK SABRE"))
AUDIO = "music/risk-it-all.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "risk-it-all-lyrics.txt"
DURATION = 211.23
BPM, BAR0 = 175.0, 0.0
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (40, 88, 106, 122)
PEAK = 122
GAPS = (range(104, 106), range(120, 122))
SECTIONS = [(-1, "on the edge"), (24, "stepping out"), (40, "first throw"), (72, "looking down"), (88, "second throw"),
            (104, "third throw"), (120, "all of it"), (152, "across")]
HARD_SECTIONS = {"first throw", "second throw", "third throw", "all of it"}
END = 210.5


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "on the edge")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def _heart(x: float, y: float, r: float) -> list:
    shape = [(0, -1), (-.55, -.45), (-1, .1), (-.95, .6), (-.5, .85), (0, .45), (.5, .85), (.95, .6), (1, .1), (.55, -.45), (0, -1)]
    return [[x + r * a, y + r * b] for a, b in shape]


def tightrope(k: int = 0) -> list:
    """A walker with a long pole on a rope between two ledges, a heart on the far one: 0 to 3 further along each step,
    4 nearly over, 5 across, arms up beside the heart."""
    k %= 6
    out = [(0, [[-95, -34], [-68, -34], [-68, -92]]), (0, [[95, -34], [62, -34], [62, -92]])]
    if k == 5:
        out += [(0, [[-68, -34], [62, -34]]), (1, _heart(76, 26, 18)), (1, _arc(36, 30, 11, 11, 0, 360, 8))]
        return out + [(1, [[36, 19], [36, -6]]), (1, [[26, -34], [36, -6], [46, -34]]), (1, [[18, 40], [36, 10], [54, 40]])]
    x, lean = (-52, -28, -4, 20, 28)[k], (4, -5, 5, -5, -24)[k]
    out += [(0, [[-68, -34], [x, -42], [62, -34]]), (1, _heart(79, -10, 14))]
    man = [_arc(0, 66, 11, 11, 0, 360, 8), [[0, 55], [0, 24]], [[-9, 0], [0, 24], [9, 0]], [[-44, 38], [44, 38]]]
    return out + [(1, _move(stroke, turn=-lean, dx=x, dy=-42)) for stroke in man]


def one_die(k: int = 0) -> list:
    """One die, face on, big: 0 a one, 1 a three, 2 a five, 3 a six with sparks off its corners."""
    k %= 4
    out = [(0, [[-62, -72], [-72, -62], [-72, 62], [-62, 72], [62, 72], [72, 62], [72, -62], [62, -72], [-62, -72]])]
    spots = ([(0, 0)], [(-38, 38), (0, 0), (38, -38)], [(-38, 38), (38, 38), (0, 0), (-38, -38), (38, -38)],
             [(x, y) for x in (-34, 34) for y in (42, 0, -42)])[k]
    out += [(1, _arc(x, y, 13, 13, 0, 360, 7 if k == 3 else 8)) for x, y in spots]
    if k == 3:
        out += [(i % 2, [[82 * a, 82 * b], [96 * a, 96 * b]]) for i, (a, b) in enumerate(((-1, 1), (1, 1), (1, -1), (-1, -1)))]
    return out


def ace_card(k: int = 0) -> list:
    """A playing card: 0 face down, 1 turned over, the ace of hearts."""
    k %= 2
    edge = [[-50, -84], [-50, 84], [50, 84], [50, -84], [-50, -84]]
    if k == 0:
        return [(0, edge), (1, [[0, 62], [34, 0], [0, -62], [-34, 0], [0, 62]]), (1, [[0, 28], [15, 0], [0, -28], [-15, 0], [0, 28]])]
    small = [[[-9, -11], [0, 11], [9, -11]], [[-5, -3], [5, -3]]]
    out = [(0, edge), (1, _heart(0, 0, 28))]
    return out + [(0, _move(s, turn=t, dx=x, dy=y)) for s in small for x, y, t in ((-34, 64, 0), (34, -64, 180))]


def heart_door(k: int = 0) -> list:
    """A heart with a little door in it: 0 shut, 1 open, somebody looking out."""
    k %= 2
    out = [(0, _heart(0, 0, 86))]
    if k == 0:
        return out + [(1, [[-20, -40], [-20, 22], [20, 22], [20, -40], [-20, -40]]), (1, _arc(11, -9, 4, 4, 0, 360, 4))]
    return out + [(1, [[-20, -40], [-20, 22], [20, 22], [20, -40], [-20, -40]]), (1, [[-20, 22], [-46, 32], [-46, -26], [-20, -40]]),
                  (0, _arc(2, 2, 9, 9, 0, 360, 7)), (0, [[2, -7], [2, -40]])]


def cliff_leap(k: int = 0) -> list:
    """Two cliffs and a drop: 0 a run-up on the left one, 1 in the air over the gap."""
    k %= 2
    out = [(0, [[-95, -20], [-36, -20], [-44, -52], [-34, -92]]), (0, [[95, -20], [40, -20], [48, -56], [38, -92]])]
    man = [_arc(6, 54, 11, 11, 0, 360, 8), [[3, 44], [-4, 14]]]
    if k == 0:
        man += [[[-30, 6], [-14, 0], [-4, 14], [12, 6], [8, -18]], [[-20, 22], [1, 36], [20, 24]]]
        return out + [(1, _move(s, dx=-62, dy=0)) for s in man]
    man += [[[-38, 12], [-18, 6], [-4, 14], [18, 14], [34, 0]], [[-22, 52], [1, 36], [26, 54]]]
    return out + [(1, _move(s, dx=2, dy=24)) for s in man] + [(0, [[-60, 10 + 14 * i], [-42, 16 + 14 * i]]) for i in range(2)]


PICTURES = {
    "tightrope": icons.Icon(tightrope, 6, {11: 40}, "a walker crossing a high rope to a heart, and getting there"),
    "one_die": icons.Icon(one_die, 4, {11: 60}, "one big die: a one, a three, a five, a six"),
    "ace_card": icons.Icon(ace_card, 2, {11: 60}, "a card face down, then the ace of hearts"),
    "heart_door": icons.Icon(heart_door, 2, {11: 60}, "a heart with a door in it, shut, then open"),
    "cliff_leap": icons.Icon(cliff_leap, 2, {11: 60}, "a run-up at a cliff edge, then in the air"),
}
icons.add(PICTURES, {"tightrope": (3, {"story"}), "one_die": (4, {"party", "story"}), "ace_card": (3, {"party", "story"}),
                     "heart_door": (2, {"love", "story"}), "cliff_leap": (4, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

ROSE, SKY, DUSK = ("red", "white"), ("cyan", "white"), ("purple", "white")
GOLD, LEAF, DARE = ("yellow", "white"), ("green", "white"), ("white", "red")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# The chorus: seconds from its first bar line, picture, step, colours, (line, first word, words). It comes three times,
# at bars 40, 88 and 120, and 14 and then 20 lines further down the page.
CHORUS = [
    (4.70, "cliff_leap", 1, DARE, (9, 3, 2)),
    (7.10, "falling_glass", 2, SKY, (10, 2, 2)),
    (11.14, "microphone", 1, DUSK, (11, 0, 3)),
    (15.60, "thinking_head", 1, GOLD, (12, 3, 2)),
    (18.07, "crossroads", 1, SKY, (13, 1, 2)),
]
# The lines before the drop: seconds in the first verse, the same as above. They come again 48 bars on, 14 lines down.
ASKING = [
    (32.16, "question", 0, SKY, (4, 1, 3)),
    (35.28, "heart", 1, ROSE, (4, 7, 2)),
    (36.96, "person", 0, DUSK, (5, 1, 2)),
    (40.14, "heart_in_hands", 1, ROSE, (5, 5, 4)),
    (46.00, "bed", 0, DUSK, (6, 4, 2)),
]


def _again(rows: list, by: float, down: int, colours: tuple | None = None) -> list:
    """The same lines sung again: `by` seconds later, `down` lines further on the page."""
    return [(round(at + by, 2), name, k, colours or own, (ref[0] + down, *ref[1:])) for at, name, k, own, ref in rows]


# Times: a speech recogniser's word times on the MP3, checked against each other by matching the repeats of the voice.
LINES = [
    (13.14, "heart_door", 0, ROSE, (0, 4, 2)),
    (15.24, "mask", 0, DUSK, (1, 1, 2)),
    (18.12, "hand_mirror", 0, SKY, (1, 7, 3)),
    (24.33, "warning", 0, GOLD, (2, 6, 1)),
    (26.40, "hourglass", 1, SKY, (3, 2, 3)),
    (28.86, "falling", 0, DUSK, (3, 7, 1)),
    *ASKING,
    (48.15, "bubble", 0, SKY, (7, 0, 2)),
    (50.60, "stopwatch", 0, GOLD, (7, 6, 3)),
    *_again(CHORUS, bar(40), 0),
    (77.90, "sun_calendar", 1, GOLD, (14, 1, 2)),
    (80.90, "telephone", 0, LEAF, (15, 2, 2)),
    (83.95, "teardrop", 0, SKY, (15, 9, 1)),
    (89.20, "couple", 0, DUSK, (16, 3, 3)),
    (90.95, "heart_arrow", 0, ROSE, (17, 0, 2)),
    (92.75, "jigsaw_heart", 0, DUSK, (17, 5, 2)),
    (95.30, "stop_sign", 0, ROSE, (17, 8, 2)),
    *_again(ASKING, 48 * BAR, 14),
    (114.60, "hands", 0, GOLD, (21, 3, 2)),
    (116.40, "stopwatch", 1, GOLD, (21, 6, 3)),
    *_again(CHORUS, bar(88), 14),
    (164.72, "cliff_leap", 0, DARE, (28, 0, 3)),
    *_again(CHORUS, bar(120), 20, SIX),
]
# Pictures with no words, by bar: the cards, the rope, the jump.
SCENES = {0: ("tightrope", 0, SKY), 3: ("ace_card", 0, GOLD), 6: ("ace_card", 1, ROSE), 15: ("cliff_leap", 0, DUSK),
          22: ("tightrope", 1, SKY), 31: ("tightrope", 2, SKY), 32.3: ("dice", 0, GOLD), 79: ("tightrope", 3, SKY),
          80.3: ("heart_door", 1, ROSE), 104: ("tightrope", 3, SKY), 105: ("tightrope", 4, DARE),
          121: ("cliff_leap", 1, DARE), 152: ("tightrope", 5, SKY)}
# What goes by between the phrases in the loud parts.
PASSING = (("ace_card", 1), ("dice", 1), ("shooting_star", 0), ("coin", 0), ("ecg", 1), ("runner", 0))
HITS = {40: GOLD, 88: SKY, 106: ROSE, 122: SIX}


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
BEAMS = {"on the edge": (SKY, C, W, "twin"), "stepping out": (GOLD, Y, W, "orbit twin bloom"),
         "first throw": (GOLD, Y, R, "gate_rush rails star_chase scissor"), "looking down": (DUSK, V, W, "bloom orbit twin"),
         "second throw": (SKY, C, B, "rails pinwheel gate_rush weave"),
         "third throw": (ROSE, R, W, "star_chase scissor gate_rush rails"),
         "all of it": (LEAF, N, C, "gate_rush pinwheel star_chase iris"), "across": (SKY, C, W, "twin")}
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
        die = icons.icon("one_die", DROPS.index(n), what, 330, each=what == SIX)
        s.slam(n, "DROP: the die", die, {11: 90}).role = "impact"
    for n, text in CREDITS:
        points = m.stacked(text.split(), "Futural", "champagne", 130)
        s._add(show.frame(bar(n), "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    looks = {False: [library.get(i) for i in CALM.split()], True: [library.get(i) for i in HARD.split()]}
    for n in range(1, 151):
        if any(n in gap for gap in GAPS):                            # the bass is out: only the rope and the jump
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
        turn = (n - DROPS[0]) % 4                                    # the phrases in the loud parts start on bar 40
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
