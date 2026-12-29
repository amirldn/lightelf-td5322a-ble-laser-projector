"""Watercolour, Pendulum: a picture for every sung line, landing as it is sung.

The song is 174 BPM and turns over every 16 bars, two bars late: drops at bars 34 and 66, the chorus at 82, a
breakdown at 98, the bridge at 106 and the last drop at 130. (The automatic analysis hears one long intro.)

The story is told cold, then in colour. Verse one is white and blue: someone falls, is hauled up on a rope, is a
dot on a long road. The build opens a door a little further each time it is asked for, until the drop comes through
it. Verse two loses a home and runs two worlds together. The chorus has one picture for each of its four phrases:
a fire, an eye that cracks, a fist, a crowd. The bridge drops anchor and lets the wave go flat, and the last chorus
is the same four pictures in every colour in the box. A paintbrush opens and closes it.

The words stay private: LINES only points at the lyrics page (section, which one, line, first word, how many), read
at run time from music/Watercolour-lyrics.txt. Without the page the pictures play alone.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, illustrate as il, motion as m
from ..lyrics import parse_lyrics
from ._melodic import _place

TITLE = "Watercolour"
ARTIST = "Pendulum"
CREDITS = ("PENDULUM", "WATERCOLOUR")
AUDIO = "music/Watercolour.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "Watercolour-lyrics.txt"
DURATION = 212.584
BPM, BAR0 = 173.994, 0.421
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
DROPS = (34, 66, 130)
SECTIONS = [(-1, "intro"), (2, "verse 1"), (18, "build"), (34, "drop 1"), (50, "verse 2"), (66, "drop 2"),
            (82, "chorus"), (98, "breakdown"), (106, "bridge"), (122, "last chorus"), (130, "THE drop"), (146, "credits")]
END = 208.9


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def section(n: float) -> str:
    return next((name for first, name in reversed(SECTIONS) if n >= first), "intro")


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {section(n + 1e-6)}"


# --- this song's own pictures ------------------------------------------------------------------------------------

_arc, _move = icons._arc, icons._move


def paintbrush(k: int = 0) -> list:
    """A brush at a slant: 0 lifted, a drop falling off it; 1 to 3 pulling a longer and longer wavy stroke."""
    k %= 4
    x = (0, -40, 0, 34)[k]
    out = [(0, _move(s, dx=x)) for s in ([[8, -12], [70, 84], [82, 76], [22, -20], [8, -12]],
                                         [[8, -12], [-4, -28], [-8, -52], [14, -38], [22, -20]])]
    if k == 0:
        return out + [(1, [[-8, -62], [-16, -80], [-8, -90], [0, -80], [-8, -62]])]
    reach = [i for i in range(13) if -90 + 15 * i <= x - 6]
    return out + [(1, [[-90 + 15 * i, -62 + 9 * math.sin(i * 1.3)] for i in reach]),
                  (1, [[-90 + 15 * i, -82 + 9 * math.sin(i * 1.3)] for i in reach])]


def paint_splash(k: int = 0) -> list:
    """Paint hitting paper, seen from above: a wobbly blot with drops flying off; each step bigger."""
    k %= 3
    r, n = (34, 48, 62)[k], 10
    blot = [[(r if i % 2 else r * 0.62) * math.cos(math.pi * i / n), (r if i % 2 else r * 0.62) * math.sin(math.pi * i / n)]
            for i in range(2 * n + 1)]
    out = [(0, blot)]
    for i in range(6):
        a = math.radians(60 * i + 20 + 14 * k)
        x, y = (r + 26) * math.cos(a), (r + 26) * math.sin(a)
        out.append((1, _arc(x, y, 6 + 2 * k, 6 + 2 * k, 0, 360, 4)))
    return out


def gun_barrel(k: int = 0) -> list:
    """Looking down a barrel: 0 the muzzle and its sight; 1 closer, the rifling twisting away inside."""
    k %= 2
    r = (62, 90)[k]
    out = [(0, _arc(0, 0, r, r, 0, 360, 14)), (1, _arc(0, 0, r * 0.6, r * 0.6, 0, 360, 10)),
           (0, [[-9, r], [-6, r + 10], [6, r + 10], [9, r]])]
    if k:
        for i in range(5):
            a = math.radians(72 * i)
            out.append((1, [[54 * math.cos(a), 54 * math.sin(a)], [22 * math.cos(a + .6), 22 * math.sin(a + .6)]]))
    return out


def two_worlds(k: int = 0) -> list:
    """Two ringed worlds: 0 apart; 1 run together, sparks off the join."""
    k %= 2
    d, out = (56, 37)[k], []
    for side, role in ((-1, 0), (1, 1)):
        out += [(role, _arc(side * d, 0, 38, 38, 0, 360, 12)), (role, _arc(side * d, 0, 38, 11, 180, 360, 5))]
    if k:
        out += [(0, [[0, 46], [0, 84]]), (1, [[-12, 44], [-34, 74]]), (1, [[12, 44], [34, 74]]),
                (0, [[0, -46], [0, -84]]), (1, [[-12, -44], [-34, -74]]), (1, [[12, -44], [34, -74]])]
    return out


def broken_eye(k: int = 0) -> list:
    """An eye with a crack down it: 0 cracked; 1 split, its halves slipped apart."""
    k %= 2
    crack = [[4, 56], [-10, 26], [8, 6], [-8, -14], [8, -34], [-4, -58]]
    left = [[-4, 40], [-44, 34], [-92, 0], [-44, -34], [-2, -40]]
    right = [[8, 40], [44, 34], [92, 0], [44, -34], [10, -40]]
    iris_l, iris_r = _arc(0, 0, 25, 25, 110, 250, 5), _arc(0, 0, 25, 25, -70, 70, 5)
    if not k:
        return [(0, left), (0, right), (1, iris_l), (1, iris_r), (1, crack)]
    apart = lambda s, way: _move(s, dx=12 * way, dy=12 * way)
    return [(0, apart(left, -1)), (1, apart(iris_l, -1)), (1, apart(crack, -1)),
            (0, apart(right, 1)), (1, apart(iris_r, 1)), (1, apart(crack, 1))]


def raised_fist(k: int = 0) -> list:
    """A clenched fist on a forearm: 0 held; 1 thrown up, with the punch coming off it."""
    k %= 2
    dy = (-22, 4)[k]
    out = [[[-20, -90], [-22, -22], [-36, -4], [-36, 42], [34, 42], [36, -2], [22, -22], [20, -90]],
           [[-18, 42], [-18, 12]], [[0, 42], [0, 12]], [[17, 42], [17, 12]],
           [[-36, 8], [10, 12], [14, -4], [-14, -8]]]
    parts = [(0, _move(s, dy=dy)) for s in out]
    if k:
        parts += [(1, [[0, 60], [0, 88]]), (1, [[-36, 58], [-54, 80]]), (1, [[36, 58], [54, 80]])]
    return parts


def falling(k: int = 0) -> list:
    """Someone falling, head first, turning a little further each step, the air rushing up past them."""
    k %= 3
    body = [(r, _move(s, turn=(150, 195, 240)[k])) for r, s in il.place(il.figure("free", head=15), 0.62)]
    return body + [(1, [[x, y], [x, y + 34]]) for x, y in ((-74, 26), (-50, 62), (52, 60), (76, 20))]


PICTURES = {
    "paintbrush": icons.Icon(paintbrush, 4, {11: 60}, "a paintbrush dripping, then pulling a wavy stroke; a sway"),
    "paint_splash": icons.Icon(paint_splash, 3, {6: 140}, "a blot of paint with drops flying off, growing; turn it"),
    "gun_barrel": icons.Icon(gun_barrel, 2, {11: 40}, "looking down a barrel, then closer, with its rifling"),
    "two_worlds": icons.Icon(two_worlds, 2, {11: 60}, "two ringed worlds apart, then collided with sparks"),
    "broken_eye": icons.Icon(broken_eye, 2, {11: 60}, "an eye cracked down the middle, then split apart"),
    "raised_fist": icons.Icon(raised_fist, 2, {11: 60}, "a clenched fist, then thrown up"),
    "falling": icons.Icon(falling, 3, {11: 90}, "someone falling head first, turning over"),
}
icons.add(PICTURES, {"paintbrush": (2, {"art", "story"}), "paint_splash": (4, {"art", "party"}),
                     "gun_barrel": (3, {"danger", "story"}), "two_worlds": (4, {"space", "story"}),
                     "broken_eye": (4, {"story"}), "raised_fist": (4, {"party", "story"}), "falling": (2, {"story"})})


# --- the words: when each is sung, its picture, and where it is on the private page ------------------------------

COLD, PALE, DUSK = ("white", "blue"), ("cyan", "white"), ("purple", "white")
WARM, BLOOD, GLOW = ("yellow", "white"), ("red", "white"), ("yellow", "red")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Seconds, picture, step, colours, (section, which, line, first word, words): all counted from 0. Timed against the
# MP3 with a speech recogniser's word times, checked on slowed excerpts.
LINES = [
    (4.50, "falling", 0, COLD, ("verse", 0, 0, 2, 2)),
    (9.66, "rescue", 0, COLD, ("verse", 0, 1, 2, 3)),
    (11.30, "rescue", 3, COLD, None),
    (15.12, "road", 2, COLD, ("verse", 0, 2, 2, 3)),
    (20.04, "skull", 0, COLD, ("verse", 0, 3, 0, 4)),
    (21.62, "people", 0, COLD, ("verse", 0, 3, 5, 2)),
    (26.10, "door", 0, DUSK, ("build", 0, 0, 2, 3)),
    (29.10, "gun_barrel", 0, DUSK, ("build", 0, 1, 2, 2)),
    (30.22, "gun_barrel", 1, DUSK, ("build", 0, 1, 5, 1)),
    (31.90, "sun", 0, WARM, ("build", 0, 2, 2, 1)),
    (35.28, "mask", 1, DUSK, ("build", 0, 3, 4, 2)),
    (37.50, "door", 0, PALE, ("build", 0, 4, 0, 3)),
    (40.24, "door", 1, PALE, ("build", 0, 5, 0, 3)),
    (43.00, "door", 2, PALE, ("build", 0, 6, 0, 3)),
    (45.96, "runner", 0, PALE, ("drop", 0, 0, 0, 3)),
    (69.60, "praying", 1, DUSK, ("verse", 1, 0, 0, 3)),
    (71.45, "open_book", 1, DUSK, ("verse", 1, 0, 4, 3)),
    (73.95, "hand", 1, DUSK, ("verse", 1, 1, 2, 3)),
    (76.92, "house", 0, DUSK, ("verse", 1, 1, 5, 3)),
    (80.20, "globe", 0, PALE, ("verse", 1, 2, 0, 4)),
    (82.02, "two_worlds", 1, PALE, ("verse", 1, 2, 5, 2)),
    (85.10, "ghost", 1, DUSK, ("verse", 1, 3, 1, 3)),
    (87.54, "gift_box", 0, DUSK, ("verse", 1, 3, 5, 2)),
    (89.94, "door", 2, PALE, ("drop", 1, 0, 0, 3)),
    (148.80, "anchor", 0, COLD, ("bridge", 0, 0, 1, 4)),
    (154.10, "calm", 0, COLD, ("bridge", 0, 1, 1, 2)),
    (156.40, "calm", 2, COLD, ("bridge", 0, 1, 3, 1)),
    (159.84, "pin", 0, COLD, ("bridge", 0, 2, 1, 4)),
    (165.60, "mask", 0, COLD, ("bridge", 0, 3, 2, 3)),
]
# The chorus comes round every four bars: seconds from its downbeat, picture, colours, (line of the pair, word, words).
PHRASES = [(-1.03, "flame", GLOW, (0, 0, 3)), (0.21, "broken_eye", PALE, (0, 3, 1)),
           (1.65, "raised_fist", BLOOD, (1, 1, 3)), (3.13, "crowd", WARM, (1, 4, 4))]
ROUNDS = [(0, i, 82 + 4 * i) for i in range(4)] + [(1, i, 122 + 4 * i) for i in range(6)]


def lines() -> list[tuple]:
    """LINES and every round of the chorus, in time order."""
    out = list(LINES)
    for which, i, n in ROUNDS:
        for off, name, colours, (line, first, count) in PHRASES:
            # the last drop's first beat belongs to the picture sung over it
            at = bar(n) if n == 130 and name == "broken_eye" else bar(n) + off
            step = 1 + i % 3 if name == "flame" else 1 + i % 2 if name == "crowd" else i % 2
            hot = SIX if at >= bar(130) - 0.01 else COLD if which and i < 2 else colours
            out.append((at, name, step, hot, ("chorus", which, 2 * i + line, first, count)))
    return sorted(out, key=lambda row: row[0])


def page(lyrics: str | None = None) -> dict:
    """The private page as {(section, which one): [its lines, as lists of words]}. A line all in brackets is sung too."""
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    out, seen = {}, {}
    for tag, rows in parse_lyrics(lyrics, tags={})[0]:
        nth = seen[tag] = seen.get(tag, -1) + 1
        out[tag, nth] = [re.sub(r"[^A-Z0-9' ]", "", (r.text or " ".join(r.asides)).upper()).split() for r in rows]
    return out


def caption(words: dict, ref: tuple | None) -> str:
    if ref is None:
        return ""
    tag, nth, line, first, count = ref
    rows = words.get((tag, nth), [])
    return " ".join(rows[line][first:first + count]) if line < len(rows) else ""


# --- the score ---------------------------------------------------------------------------------------------------

# Beams between the lines: section -> (colours, movements in turn).
B, C, W, V, R, Y = m.BLUE, m.CYAN, m.WHITE, m.VIOLET, m.RED, m.GOLD
BEAMS = {"intro": ((B, W), "bloom"), "verse 1": ((B, W), "bloom twin orbit"), "build": ((V, W), "fan_scan weave scissor"),
         "drop 1": ((C, W), "star_chase scissor pinwheel lattice gate_rush weave iris rails"),
         "verse 2": ((V, B), "orbit weave twin fan_scan"),
         "drop 2": ((V, C), "pinwheel gate_rush star_chase curtain iris scissor lattice rails"),
         "chorus": ((R, Y), "star_chase"), "breakdown": ((B, C), "orbit bloom twin bloom"),
         "bridge": ((B, W), "bloom orbit twin fan_scan"), "last chorus": ((R, Y), "star_chase"),
         "THE drop": ((R, C), "star_chase")}
# Drawn beams, which take turns with the built-in ones: (calm parts, drops), as library looks.
DRAWN = ("haze:light_sheet_sweep haze:liquid_sky haze:breathing_cone geo:waves_flow haze:searchlights haze:portal",
         "reel:lattice_dense haze:laser_harp geo:star_7_3 reel:gate haze:scissor_planes geo:nested_triangles "
         "reel:cross_curtain haze:sunburst_breathe geo:moire reel:corner_beams haze:triangle_corridor")
PAIRS = {"intro": COLD, "verse 1": ("cyan", "blue"), "build": ("purple", "white"), "drop 1": ("cyan", "white"),
         "verse 2": ("purple", "blue"), "drop 2": ("purple", "cyan"), "chorus": GLOW, "breakdown": ("blue", "cyan"),
         "bridge": ("cyan", "blue"), "last chorus": GLOW, "THE drop": GLOW}
# Paint between the lines: bar -> (picture, step, colours).
PAINT = {38: ("paint_splash", 1, PALE), 42: ("paintbrush", 2, DUSK), 46: ("paint_splash", 2, WARM),
         70: ("paint_splash", 0, DUSK), 74: ("paintbrush", 3, PALE), 78: ("paint_splash", 2, GLOW),
         99: ("paintbrush", 1, COLD), 101: ("paintbrush", 2, COLD), 103: ("paintbrush", 3, COLD)}


def _frame(s: m.Score, at: float, name: str, k: int, colours: tuple, text: str = "", role: str = "picture") -> None:
    """A picture whole at `at`, its words under it; alone it takes the whole wall. Fitted to the time there is."""
    icon, each = icons.ICONS[name], colours == SIX
    room = min(145, s.room(at))
    if text:
        scheme = "rainbow" if each else {"yellow": "gold", "purple": "violet"}.get(colours[0], colours[0])
        letters = m.lettering(text, "Futural", scheme, 105, y=-205, budget=room - 30, width=300)
        picture = icons.icon(name, k % icon.steps, colours, 165, 0, 75, each=each)
        points = m.hard_fit(picture, room - len(letters)) + letters
        motion = {11: 40}                                            # words are read: no turning or pulsing
    else:
        points, motion = m.hard_fit(icons.icon(name, k % icon.steps, colours, 255, each=each), room), icon.motion
    s.picture(f"picture: {name}", [(at, points)], motion, text=text or None, role=role, names=(name,))


def _drawn(look, at: float, colours: tuple, k: int) -> show.Cue:
    """A library look as one drawn frame, light enough to go out between two others."""
    cue = look.cues(at, grid=G, beats=4, colors=colours, k=k)[0]
    cue.points, cue.label = m.hard_fit(cue.points, 80), f"beams: {look.name}"
    cue.cnf = list(cue.cnf or [0] * 13)
    cue.cnf[5] = 0                                                   # a size pulse cut short shows as a dot
    if not any(cue.cnf):
        cue.cnf[11] = 120
    return cue


def cues(lyrics: str | None = None) -> list[show.Cue]:
    # the library imports every finished song, so the pictures other songs drew are in the kit
    from .. import library
    s, words = m.Score(G, bar), page(lyrics)
    _frame(s, 1.05, "paintbrush", 3, COLD)
    title = m.lettering(TITLE.upper(), "Futural", "ice", 130, budget=120)
    s._add(show.frame(2.75, "the title", title, {11: 40}), text=TITLE.upper(), role="title")
    slams = {n: splash for n, splash in ((34, PALE), (66, GLOW))}
    rows = [(at, (name, k, colours, caption(words, ref), "voice")) for at, name, k, colours, ref in lines()]
    rows += [(bar(n), None) for n in slams]
    for at, row in sorted(rows, key=lambda r: r[0]):
        if row:
            _frame(s, at, *row)
        else:                                                        # dark first, then paint across the whole wall
            n = round((at - BAR0) / BAR)
            blot = icons.icon("paint_splash", 2, slams[n], 330)
            s.slam(n, "DROP: paint hits the wall", m.hard_fit(blot, 70), {6: 150}).role = "impact"
    for i, (at, text) in enumerate(zip((202.9, 205.7), CREDITS)):
        points = m.lettering(text, "Futural", ("white", "rainbow")[i], 140, budget=130)
        s._add(show.frame(at, "credit", points, {11: 40}), text=text, role="credit")
    s.dark(END, "end")

    built = sorted(map(show.encode, s.cues), key=lambda c: c.at)
    for n, (name, k, colours) in PAINT.items():
        icon = icons.ICONS[name]
        _place(built, show.frame(bar(n), f"picture: {name}", icons.icon(name, k, colours, 260), icon.motion), "paint")
    for n in range(2, 146):
        name = section(n)
        (a, b), moves = BEAMS[name]
        moves, looks = moves.split(), DRAWN[name.startswith("drop")].split()
        loud = name in ("drop 1", "drop 2")
        # calm parts change every two bars; the drops every bar
        if not loud and n % 2 and any(abs(c.at - bar(n - 1)) < BAR for c in built if getattr(c, "role", "") == "movement"):
            continue
        turn = n if loud else n // 2
        if turn % 4 != 2:                                            # three in four are drawn, one is the projector's own
            colours = PAIRS[name][::1 if n % 4 < 2 else -1]
            look = library.get(looks[(turn - turn // 4) % len(looks)])
            if any(_place(built, _drawn(look, bar(n, beat), colours, k), "movement") for beat, k in ((0, n), (1, n), (2, n))):
                continue
        move = moves[turn % len(moves)]
        steps = getattr(m, move)(*((a, b) if n % 4 < 2 else (b, a)), n % 4)
        for beat, count in ((0, 8), (0, 4), (1, 4), (2, 4), (3, 3), (2, 2)):
            scenes = G.fit(steps[:count], 4 if loud else 8)
            cue = show.program(bar(n, beat), f"beams: {move}", scenes)
            cue.scenes = scenes
            if _place(built, cue, "movement"):
                break
    return show.build(show.chain(built))


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """When each line's picture lands, and its words (or only how long they are)."""
    known, out = page(lyrics), []
    for at, name, k, _, ref in lines():
        text = caption(known, ref)
        out.append(f"{at:7.2f}  {where(at):24s} {name + ' ' + str(k):16s} {text if words else f'({len(text)} letters)'}")
    return "\n".join(out)


if __name__ == "__main__":
    print(slot_report())
