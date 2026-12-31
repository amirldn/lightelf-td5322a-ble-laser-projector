"""Trojan Horse - Dave, Central Cee. A game of chess that is won from the inside.

The song is NOT in the repo (shows/audio.py finds the MP3), and neither are its words (a pasted page at
music/trojan-horse-lyrics.txt, ignored by git). What is here is the show.

THE GRID, measured on this file (248.867 s decoded; the row says 248.866). It is drill, and it has TWO tempos:

  * 138.000 BPM, bar n at 0.097 + 1.73913 n seconds, up to the break at bar 112. The kick fit gives 137.994-138.004 in
    every window from 27 to 194 s. Folding the drums over two bars settles the bar line and its parity: in every even
    bar the kick is on beat 0 and 3 and the snare on beat 2; in every odd bar the kicks are on 2 and 2.5 and the snare
    on 3 (counting from 0), with a ghost snare on 1.5. A fit at 92 BPM is a 2:3 alias and catches fewer kicks.
  * 140.000 BPM from the beat switch: the kicks from 201 to 234 s fit 140.00, the first downbeat at 201.742 s, and
    the same kick and snare pattern folds onto it. Counted back, its bar 113 is 196.599 s, 19 ms from where the old
    grid has it, so the two join there, inside the break where no drum plays. `bar(n)` does this; bars count straight on.

    bars      time      what plays                                what is on the wall
    0-7       0:00.1    a melody, nobody speaking                 HAZE, eight bars, no pictures: the empty board, files and ranks
    8-15      0:14.0    the voice, no drums                       the pieces come out: ivory and blue line drawings on the words
    16-47     0:27.9    DROP. drums and bass                      the opening: ivory kicks, pale blue snares
    48-55     1:23.6    the low end thins (6-9 dB down)           outside the walls at night: blue
    56-77     1:37.5    DROP. bass back                           the middle game: the snare turns red
    78        2:15.8    the drums and bass stop for one bar       nothing at all
    79-91     2:17.5    DROP. heavier bass                        the attack; at 88 the title is said twice and the knight is let in
    92-105    2:40.1    bass thins again from 96                  a bat over the tower, then lying low inside the walls
    106-111   3:04.4    DROP. bass back                           check
    112-115   3:14.9    the break, voice over a held chord        cards on the table; a riser; dark
    116-123   3:21.7    DROP AND PEAK. the beat switch, 140 BPM   the rainbow, the only one: every piece at once
    124-135   3:35.5    the same beat to the end                  the endgame, ivory and blood red
    136       3:56.0    one last hit, then two people talking     mate: the king goes over; the credits; dark

WHERE THE WORDS ARE. The page has 96 lines and the web's timings for them are good to about a sixth of a second (the
voice's own attacks sit a median 0.04 s after them). For the words inside a line I took the four-bar loop away from the song and
force-aligned the page to what was left with a small phone model trained on this voice alone. Two runs with different
slack agree to 80 ms on 88 words in 100; the one phrase that is said twice (lines 54 and 56) comes out with the same
inner timing both times, to 60 ms; and the energy steps up just after the aligned starts. `STORY` holds the bar
and beat of each word that has a picture, so nothing here needs those timings to build.

THE STORY. One knight crosses the board and gets inside the castle. It is a chessman throughout, never a wooden horse
(shows/tracks/trojan_horse_garage_remix.py has that one, in a loading bay). It stands alone (8), goes two squares and
one across (25), looks at the walls from outside (48), is let in under its own name (88-89), waits (91-105),
gives check from the inside (107) and the king falls on the last hit of the song (136).

THE MOTIF is the knight's own star: the eight squares a knight can jump to, as rays from the middle at their true,
uneven angles, with a square of the board at the end of each. Every drop's snare opens more of it: four rays, eight,
eight in red, two stars crossed, and at the peak both in every colour. (Straight rays, never hooked L-shaped arms.)

THE DRUMS ARE THE COLOURS. `drummed` cuts any beam pattern on the song's own two-bar kick and snare: ivory on the kick, the
section's accent on the snare, a sliver of dark just before each snare. The accent goes from pale blue to blood red at 56.

Lines about sex, weapons or drugs, or that swear, get beams, the projector's own animals or something neutral.
Women in the lines are the queen on the board. Named people get no name and no likeness. Credits: the artists over two
bars, then the title, then dark. `.venv/bin/python -m shows.tracks.trojan_horse --slots` lists where each line lands.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import BLUE, CYAN, OFF, RED, WHITE, spec

TITLE, ARTIST = "Trojan Horse", "Dave, Central Cee"
AUDIO = "music/trojan-horse.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "trojan-horse-lyrics.txt"
DURATION = 248.867

BPM, BAR0 = 138.0, 0.097
BPM2, SWITCH, SWITCH_AT = 140.0, 116, 201.742        # the beat switch: its first downbeat, measured
JOIN = 113                                           # the bar, inside the break, from which the second grid counts
G, G2 = motion.Grid(BPM), motion.Grid(BPM2)
BAR = 4 * G.beat                                     # of the first grid; `bar` knows both

SECTIONS = [(-1, "the empty board"), (8, "the pieces"), (16, "the opening"), (48, "outside the walls"),
            (56, "the middle game"), (78, "nothing"), (79, "the attack"), (88, "let in"), (92, "the night watch"),
            (96, "lying low"), (106, "check"), (112, "cards"), (116, "THE SWITCH"), (124, "the endgame"),
            (136, "mate"), (139, "credits")]
DROPS = (16, 56, 79, 106, 116)
PEAK, PEAK_END = 116, 124
DARK = 1.08                                          # seconds of dark before a drop, the switch to Program mode included
STOP = 78                                            # the bar with no drums and no light
HAZE = (0, 8)
BUILTINS = {28: ("prog:animation_a:34", 1.0, 7.0), 92: ("prog:animation_a:19", 1.6, 7.4)}      # bar: (look, beat, beats)
OWN_WORDS = ("TROJAN", "HORSE", "CHECK", "MATE", "DAVE", "CENTRAL CEE")
SPARE = 0.103                                        # seconds of slack every send keeps

W, B, C, R = "white", "blue", "cyan", "red"
IVORY, NIGHT, STEEL, BLOOD, WAR = (W, B), (B, W), (C, W), (R, W), (W, R)
SPECTRUM = icons.PALETTE


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats), over both tempos."""
    b = n + beat / 4
    if b < JOIN:
        return BAR0 + b * 4 * G.beat
    return SWITCH_AT + (b - SWITCH) * 4 * G2.beat


def bars(t: float) -> float:
    """The bar (with its fraction) that is playing at t seconds."""
    return (t - BAR0) / (4 * G.beat) if t < bar(JOIN) else SWITCH + (t - SWITCH_AT) / (4 * G2.beat)


def where(t: float) -> str:
    b = bars(t)
    return f"bar {b:6.2f}  " + next((name for first, name in reversed(SECTIONS) if b >= first - 1e-6), "intro")


# --- the page: where each of its lines starts, and the few words that may go on the wall ---------------------------------

LINE_STARTS = (  # bar and beat of each line of the page, measured (see the docstring)
    (8, 2.5), (9, 1.4), (10, .5), (11, .7), (12, .9), (13, 1.0), (14, .9), (15, 3.9), (18, .3), (19, 3.7), (22, .7),
    (24, 2.2), (26, 1.1), (28, .9), (29, 1.9), (31, 1.4), (32, .6), (33, .9), (34, 1.9), (35, 1.9), (37, .6), (38, 1.3),
    (39, .3), (40, .4), (41, .6), (42, .9), (43, 1.4), (44, 1.1), (46, 1.3), (48, .5), (49, .2), (50, .3), (51, 0),
    (52, .2), (53, .4), (54, 3.9), (56, 1.0), (57, .1), (58, .3), (59, .5), (60, 1.4), (62, .3), (62, 2.4), (64, .2),
    (66, 1.2), (68, .9), (69, .8), (71, 1.3), (72, 1.2), (73, 3.9), (74, 3.9), (75, 3.9), (77, .4), (78, 1.0), (79, .4),
    (80, .9), (82, 1.5), (84, .4), (86, .9), (88, .9), (88, 2.9), (90, .3), (92, .3), (93, .9), (94, .7), (95, 1.2),
    (96, .4), (97, .6), (99, .4), (101, .8), (103, .5), (104, .7), (105, .4), (107, .7), (109, .3), (110, 3.3),
    (112, 1.9), (114, .9), (116, .9), (117, .8), (119, 1.2), (120, .9), (121, 3.8), (124, .8), (125, .9), (126, .4),
    (127, .2), (128, .6), (129, .5), (130, 1.3), (132, .5), (133, .6), (134, .6), (136, 3.3), (137, 2.9), (142, 1.1))      # the last one is spoken after the credits: the web's time, not measured

# (line of the page, word in it, digest), by the bar and beat it lands on. A page that differs simply shows no word.
VOCALS: dict[tuple, tuple] = {
    (15, 0.0): (7, 8, "686f746a95b6"), (19, 0.92): (9, 11, "367a1c592458"), (42, 3.84): (26, 7, "4839625482ad"),
    (48, 1.85): (30, 1, "14493f5f5470"), (64, 2.41): (44, 3, "f796e2f28ae5"),
    (65, 3.79): (44, 10, "389ec5f1112d"), (82, 1.07): (56, 15, "123fd666aa39"), (86, 0.66): (58, 16, "ee139bd0fd94"),
    (130, 1.68): (90, 2, "5944ae849448")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The page's lines on their measured bars, and a note if the page is not the one that was measured."""
    text = lyrics_source() if lyrics is None else lyrics
    parsed, _ = parse_lyrics(re.sub(r"(?i)\A\s*dave\s*-\s*trojan horse\s*\n", "", text), tags={})
    lines = [line.text for _, group in parsed for line in group]
    rows = []
    for i, (n, beat) in enumerate(LINE_STARTS):
        said = lines[i] if i < len(lines) else None
        rows.append(Slot(n + beat / 4, 4, "line", ("song", 0), text=said, yours=bool(said), role=f"line {i + 1}"))
    return rows, ([f"{len(lines)} lines on the page, {len(LINE_STARTS)} measured"] if lines and len(lines) != len(rows) else [])


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where every line lands, by number and length (never its words)."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def token(rows: list[Slot], key: tuple) -> str | None:
    """The word chosen for this moment, in capitals, if the page has the very word that was chosen."""
    line, pos, digest = VOCALS.get(key, (0, 0, ""))
    words = re.findall("[a-z0-9]+", (rows[line - 1].text or "").lower()) if line else []
    if line and -len(words) <= pos < len(words) and hashlib.sha256(words[pos].encode()).hexdigest()[:12] == digest:
        return words[pos].upper()
    return None


# --- the pieces, and the few other things this song needs that nobody had drawn ----------------------------------------------

_arc, _all = icons.arc, icons.arrange
FOOT = [[-54, -94], [54, -94], [46, -74], [-46, -74], [-54, -94]]
HORSE = [[-38, -74], [-44, -34], [-40, 6], [-26, 42], [-6, 66], [0, 94], [14, 70], [34, 56], [60, 22], [76, -4],
         [66, -20], [48, -18], [34, -4], [14, -2], [28, -26], [36, -50], [38, -74]]


def _knight(k: int = 0) -> list:
    """The knight: 0 standing, 1 leaping (tipped forward, off its square), 2 rearing, 3 its eye lit."""
    mane = [[[-40, 6], [-20, 0]], [[-30, 34], [-10, 24]], [[-14, 58], [2, 44]]]
    eye = [[16, 44], [30, 36]] if k % 4 != 3 else [[14, 40], [24, 50], [36, 38], [24, 30], [14, 40]]
    piece = [(0, HORSE), (0, FOOT), (1, eye), *[(1, m) for m in mane]]
    if k % 4 == 1:
        return _all(piece, scale=0.9, turn=-14, dy=10) + [(1, [[-96, y], [-62, y]]) for y in (-40, -10, 20)]
    return _all(piece, scale=0.95, turn=13) if k % 4 == 2 else piece


def _pawn_strokes(simple: bool = False) -> list:
    body = [[-16, 16], [-24, -26], [-46, -90], [46, -90], [24, -26], [16, 16]]
    return [(0, _arc(0, 42, 27, 27, -90, 270, 6)), (0, body)] + ([] if simple else [(1, [[-32, 14], [32, 14]]), (1, [[-40, -62], [40, -62]])])


def _pawns(k: int = 0) -> list:
    """Three pawns in a row: 0 level, 1 the middle one steps out ahead."""
    return [p for x in (-66, 0, 66) for p in _all(_pawn_strokes(True), scale=0.62, dx=x, dy=(34 if k % 2 and x == 0 else -14))]


TOWER = [[-60, -94], [60, -94], [52, -72], [40, -62], [36, 26], [54, 42], [54, 88], [30, 88], [30, 66], [12, 66], [12, 88],
         [-12, 88], [-12, 66], [-30, 66], [-30, 88], [-54, 88], [-54, 42], [-36, 26], [-40, -62], [-52, -72], [-60, -94]]
ARCH = [[-22, -72], [-22, -26], [-12, -10], [12, -10], [22, -26], [22, -72]]


def _rook(k: int = 0) -> list:
    """The castle: 0 its gate down, 1 the gate up and light in it, 2 eyes in the dark of it, 3 split by a crack."""
    out = [(0, TOWER), (1, ARCH)]
    if k % 4 == 0:
        return out + [(1, [[-8, -72], [-8, -10]]), (1, [[8, -72], [8, -10]]), (1, [[-22, -42], [22, -42]])]
    if k % 4 == 1:
        return out + [(1, [[0, -52], [0, -24]]), (1, [[-8, -54], [-16, -34]]), (1, [[8, -54], [16, -34]])]
    if k % 4 == 2:
        return out + [(1, [[x - 7, -38], [x, -31], [x + 7, -38], [x, -45], [x - 7, -38]]) for x in (-10, 10)]
    return [(0, TOWER), (1, [[-6, 66], [8, 38], [-10, 12], [12, -18], [-8, -48], [6, -94]]), (1, [[8, 38], [30, 30]]), (1, [[12, -18], [34, -30]])]


def _inside(k: int = 0) -> list:
    """The knight inside the castle: 0 hidden in it, 1 as tall as the walls, 2 breaking out of the top."""
    s, dy = ((0.38, -36), (0.62, -20), (0.8, 22))[k % 3]
    walls = _all([(0, TOWER)], sx=1.32 if k % 3 else 1.0)
    if k % 3 == 2:
        walls = [(0, [[-92, -94], [-84, -10], [-60, 6], [-78, 40]]), (0, [[92, -94], [84, -10], [62, 10], [80, 44]]), (0, [[-92, -94], [92, -94]])]
    return walls + _all([(1, HORSE), (1, [[16, 44], [30, 36]])], scale=s, dy=dy)


def _royal(top: list, k: int) -> list:
    body = [[-28, 18], [-20, -14], [-28, -48], [-44, -74], [44, -74], [28, -48], [20, -14], [28, 18]]
    return top + [(0, body), (0, [[-54, -94], [54, -94], [44, -74]]), (0, [[-54, -94], [-44, -74]]), (1, [[-34, 18], [34, 18]])]


def _queen(k: int = 0) -> list:
    """The queen: 0 upright, 1 a turn of the head and a glint, 2 small and far away on her board."""
    crown = [[-28, 18], [-54, 66], [-26, 46], [-16, 78], [0, 48], [16, 78], [26, 46], [54, 66], [28, 18]]
    piece = _royal([(1, crown), (1, _arc(0, 90, 7, 7, 0, 360, 4))], k)
    if k % 3 == 1:
        return _all(piece, turn=-8) + [(1, [[70, 78], [92, 78]]), (1, [[81, 67], [81, 89]])]
    if k % 3 == 2:
        return _all(piece, scale=0.6, dy=-30) + [(1, [[-100, -88], [100, -88]]), (1, [[-70, -74], [70, -74]])]
    return piece


def _king(k: int = 0) -> list:
    """The king: 0 standing, 1 in check (rays round him), 2 tipping, 3 down."""
    top = [(0, [[-28, 18], [-40, 52], [0, 64], [40, 52], [28, 18]]), (1, [[0, 64], [0, 99]]), (1, [[-15, 84], [15, 84]])]
    piece = _royal(top, k)
    if k % 4 == 1:
        return _all(piece, scale=0.82) + [(1, [[70 * x, 60 * y], [98 * x, 84 * y]]) for x, y in ((-1, 1), (1, 1), (-1, -.4), (1, -.4), (-1.0, .3), (1.0, .3))]
    if k % 4 == 2:
        return _all(piece, scale=0.95, turn=-32, dx=6)
    if k % 4 == 3:
        return _all(piece, scale=0.95, turn=-97, dy=-30) + [(1, [[-90, -84], [96, -84]])]
    return piece


def _move(k: int = 0) -> list:
    """The knight's move over a patch of board, seen from above: two squares and one across, the knight where it lands.
    Each step goes another way."""
    lines = [(0, [[x, -96], [x, 96]]) for x in (-96, -32, 32, 96)] + [(0, [[-96, y], [96, y]]) for y in (-96, -32, 32, 96)]
    path = [(1, [[-64, -64], [-64, 64], [40, 64]]), (1, [[24, 76], [42, 64], [24, 52]])]
    return _all(lines, scale=1) + _all(path, sx=-1 if k % 2 else 1, turn=180 if k % 4 > 1 else 0)


def _clock(k: int = 0) -> list:
    """The chess clock: one side running, then the other (its rocker goes down on the side that has just moved)."""
    tip = 8 if k % 2 else -8
    face = lambda x, a: [(1, _arc(x, -8, 32, 32, 90, 450, 8)), (1, [[x, -8], [x + 24 * math.sin(a), -8 + 24 * math.cos(a)]])]
    return [(0, [[-94, -56], [94, -56], [94, 40], [-94, 40], [-94, -56]]), *face(-46, 0.5 + 1.6 * k), *face(46, 5.2),
            (0, [[-62, 62 + tip], [62, 62 - tip]]), (0, [[0, 40], [0, 62]])]


def _shears(k: int = 0) -> list:
    """Scissors: 0 open, 1 shut, the thread they have cut falling in two."""
    a = 9 if k % 2 else 24
    half = [(0, [[0, 0], [-6, 60], [0, 98]]), (0, [[0, 0], [10, -38]]), (1, _arc(18, -62, 21, 30, 100, 460, 7))]
    out = _all(half, turn=a) + _all(_all(half, sx=-1), turn=-a)
    return out + ([(1, [[-96, 62], [-34, 52]]), (1, [[34, 52], [96, 40]])] if k % 2 else [(1, [[-90, 62], [90, 62]])])


def _scarab(k: int = 0) -> list:
    """A beetle on the floor: its legs swap over on each step."""
    s = 12 if k % 2 else -12
    legs = [(1, [[side * 34, y], [side * 64, y + 12 + s * side * (-1) ** i], [side * 80, y - 14 + s * side * (-1) ** i]])
            for side in (-1, 1) for i, y in enumerate((26, -6, -38))]
    return [(0, _arc(0, -10, 40, 58, 90, 450, 9)), (0, [[0, 48], [0, -68]]), (0, _arc(0, 58, 20, 16, -20, 200, 4)), *legs]


def _sheet(k: int = 0) -> list:
    """The score sheet of the game: another move ticked off on each step."""
    rows = [p for i, y in enumerate((52, 14, -24, -62)) for p in
            [(0, [[-10, y], [46, y]])] + ([(1, [[-48, y + 2], [-38, y - 10], [-22, y + 14]])] if i <= k % 4 else [])]
    return [(0, [[-66, -94], [66, -94], [66, 94], [-66, 94], [-66, -94]])] + rows


def _cards(k: int = 0) -> list:
    """A hand of cards: 0 three of them fanned, 1 the wild one turned up: a jester's cap."""
    card = [[-34, -56], [34, -56], [34, 56], [-34, 56], [-34, -56]]
    if k % 2:
        cap = [[-30, -20], [-46, 26], [-22, 10], [0, 52], [22, 10], [46, 26], [30, -20], [-30, -20]]
        bells = [(1, _arc(x, y, 6, 6, 0, 360, 4)) for x, y in ((-48, 34), (0, 60), (48, 34))]
        return [(0, [[-66, -94], [66, -94], [66, 94], [-66, 94], [-66, -94]]), (1, cap), *bells, (1, _arc(0, -28, 24, 24, 200, 340, 4))]
    spade = [[0, 30], [-22, 0], [-8, -10], [8, -10], [22, 0], [0, 30]]
    return (_all([(0, card)], turn=26, dx=-46, dy=-4) + _all([(0, card)], turn=-26, dx=46, dy=-4)
            + _all([(0, card), (1, spade), (1, [[0, -10], [0, -28]])], dy=14, scale=1.15))


def _denim(k: int = 0) -> list:
    """A pair of jeans, a wave of stitching on the pocket; the second step kicks a leg."""
    out = 20 if k % 2 else 0
    leg = [[-44, 90], [44, 90], [50 + out, -94], [14 + out, -94], [0, 30], [-14, -94], [-50, -94], [-44, 90]]
    return [(0, leg), (1, [[-45, 72], [45, 72]]), (1, [[-34, 52], [-22, 40], [-12, 52], [-4, 40]]), (1, [[34, 52], [22, 40], [12, 52]])]


def _headland(k: int = 0) -> list:
    """A chalk headland with a castle on top and water below: the swell moves a step on."""
    face = [[-98, 26], [6, 26], [14, 4], [2, -14], [20, -34], [10, -58]]
    p = 14 * (k % 2)
    sea = [[-98 + 28 * i, -72 + (10 if (i + k) % 2 else -8)] for i in range(8)]
    return [(0, face), (0, [[-60, 26], [-54, -20]]), (0, [[-24, 26], [-20, -30]]), (1, sea), (1, [[24 + p, -44], [44 + p, -36], [64 + p, -44], [84 + p, -36]]),
            *_all([(1, TOWER)], scale=0.34, dx=-52, dy=58)]


def _pagoda(k: int = 0) -> list:
    """A pagoda, its roofs turning up at the corners; the second step lights its windows."""
    roof = lambda y, w: (0, [[-w - 10, y + 8], [-w, y], [w, y], [w + 10, y + 8]])
    out = [roof(44, 34), roof(-2, 50), roof(-50, 66), (0, [[-22, 44], [0, 68], [22, 44]]), (1, [[0, 68], [0, 99]])]
    for y, h, w in ((44, 34, 22), (-2, 34, 34), (-50, 42, 48)):
        out += [(0, [[-w, y], [-w, y - h]]), (0, [[w, y], [w, y - h]])]
    return out + ([(1, [[x, -90], [x, -68], [x + 12, -68], [x + 12, -90]]) for x in (-28, 14)] if k % 2 else [(1, [[-12, -92], [-12, -64], [12, -64], [12, -92]])])


def _pines(k: int = 0) -> list:
    """A wood: 0 just trees, 1 a pair of eyes between them."""
    tree = [[-6, -92], [-6, -62], [-34, -62], [-14, -20], [-24, -20], [0, 40], [24, -20], [14, -20], [34, -62], [6, -62], [6, -92]]
    out = _all([(0, tree)], scale=1.0, dx=-62) + _all([(0, tree)], scale=1.3, dx=58, dy=24)
    return out + [(1, [[x - 9, -28], [x, -20], [x + 9, -28], [x, -36], [x - 9, -28]]) for x in (-16, 8)] if k % 2 else out + [(1, [[-100, -92], [100, -92]])]


MINE = {
    "chess_knight": icons.Icon(_knight, 4, {8: 150}, "stands, leaps, rears, then its eye lights"),
    "chess_pawns": icons.Icon(_pawns, 2, {11: 90}, "three pawns; the middle one steps out"),
    "chess_rook": icons.Icon(_rook, 4, {11: 60}, "gate down, gate up, eyes in the dark, a crack from top to bottom"),
    "chess_inside": icons.Icon(_inside, 3, {11: 70}, "a knight inside a castle: hidden, filling it, breaking out"),
    "chess_queen": icons.Icon(_queen, 3, {8: 155}, "upright, a glint, far away on her board"),
    "chess_king": icons.Icon(_king, 4, {11: 70}, "standing, in check, tipping, down"),
    "chess_move": icons.Icon(_move, 4, {11: 50}, "two squares and one across, another way each step"),
    "chess_clock": icons.Icon(_clock, 2, {11: 60}, "one side running, then the other"),
    "thread_shears": icons.Icon(_shears, 2, {11: 60}, "open, then shut on a thread"),
    "floor_beetle": icons.Icon(_scarab, 2, {11: 120}, "a beetle, its legs swapping over"),
    "chess_score_sheet": icons.Icon(_sheet, 4, {8: 145}, "one more line ticked on each step"),
    "wild_card": icons.Icon(_cards, 2, {8: 150}, "three cards fanned, then the wild one"),
    "stitched_denim": icons.Icon(_denim, 2, {11: 110}, "a pair of jeans; it kicks a leg"),
    "headland_castle": icons.Icon(_headland, 2, {11: 90}, "a castle on a headland, the swell moving below"),
    "roof_pagoda": icons.Icon(_pagoda, 2, {11: 60}, "a pagoda; its windows light"),
    "pine_eyes": icons.Icon(_pines, 2, {11: 60}, "a wood, then eyes in it"),
}
icons.add(MINE, {"chess_knight": (4, {"chess", "animal", "story"}), "chess_pawns": (3, {"chess", "people"}), "chess_rook": (3, {"chess", "place", "story"}),
                 "chess_inside": (4, {"chess", "story"}), "chess_queen": (3, {"chess"}), "chess_king": (3, {"chess", "story"}),
                 "chess_move": (3, {"chess", "geometry"}), "chess_clock": (3, {"chess", "time"}), "thread_shears": (3, {"story"}),
                 "floor_beetle": (2, {"animal"}), "chess_score_sheet": (2, {"chess"}), "wild_card": (3, {"party"}), "stitched_denim": (2, {"party"}),
                 "headland_castle": (2, {"place", "calm"}), "roof_pagoda": (2, {"place"}), "pine_eyes": (2, {"dark", "place"})})


# --- the motif, the drums, the edges of the board ------------------------------------------------------------------------------

JUMPS = ((1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2))


def knight_star(rays: int, colors: tuple, squares: int = 8, crossed: bool = False, unit: float = 132) -> list[list[int]]:
    """The squares a knight can jump to: rays from the middle (drawn as diameters: straight, never hooked) and a square of
    the board at the end of each. rays: 4 or 8. squares: how many of the ends get one. crossed: a second, smaller star an
    eighth of a turn round."""
    ends = JUMPS if rays == 8 else JUMPS[::2]
    out = []
    for i, (x, y) in enumerate(ends[:rays // 2]):
        out += motion.segs([((-x * unit, -y * unit), (x * unit, y * unit))], colors[i % len(colors)])
    if crossed:
        for i in range(4):
            a = math.radians(22.5 + 45 * i)
            out += motion.segs([((-190 * math.cos(a), -190 * math.sin(a)), (190 * math.cos(a), 190 * math.sin(a)))], colors[(i + 1) % len(colors)])
    h = 24
    for i, (x, y) in list(enumerate(ends))[::max(1, len(ends) // squares)]:
        box = [[x * unit + a, y * unit + b] for a, b in ((-h, -h), (h, -h), (h, h), (-h, h), (-h, -h))]
        out += art.to_points([box], motion.C[colors[(i + 1) % len(colors)]], steps=2)
    return out


def edge(k: int, color: str) -> list[list[int]]:
    """The board's edge: a chequered row above and below, a square further on for odd k."""
    return motion.segs([((x + 80 * ((k + row) % 2), y), (x + 80 * ((k + row) % 2) + 80, y))
                        for row, y in enumerate((304, -304)) for x in (-320, -160, 0, 160)], color)


HITS = (  # the drums of the two-bar loop: (beat, what plays there), measured by folding the song over two bars
    ((0, "kick"), (.75, ""), (1.5, ""), (1.75, "dark"), (2, "snare"), (2.75, ""), (3, "kick"), (3.5, "")),
    ((0, ""), (.75, ""), (1.5, "snare"), (2, "kick"), (2.5, "kick"), (2.75, "dark"), (3, "snare"), (3.5, "")))


def drummed(n: int, beat: float, beats: float, specs: list[tuple], kick: int, snare: int, base: int | None) -> list[Scene]:
    """Any beam pattern cut on the song's own kick and snare over `beats` from bar n + beat: its next shape on every hit,
    `kick`'s colour on the kicks and `snare`'s on the snares, dark for a sixteenth before each snare. base None leaves
    the pattern its own colours (the rainbow)."""
    start, cuts = 4 * n + beat, []
    for m in range(int(start // 4), int((start + beats) // 4) + 1):
        cuts += [(4 * m + b, what) for b, what in HITS[m % 2]]
    inside = [(b, what) for b, what in cuts if start - 1e-6 <= b < start + beats - 0.2]
    if not inside or inside[0][0] > start + 0.2:
        inside.insert(0, (start, ""))
    edges = [round(10 * (bar(0, b) - bar(0, start))) for b, _ in inside] + [round(10 * (bar(0, start + beats) - bar(0, start)))]
    lit = [q for q in specs if q is not OFF]
    out, i = [], 0
    for (b, what), t0, t1 in zip(inside, edges, edges[1:]):
        if t1 <= t0:
            continue
        group, picture, channels = lit[i % len(lit)]
        i += what != "dark"
        channels = dict(channels)
        if what == "dark":
            group, picture, channels = OFF[0], OFF[1], dict(OFF[2])
        elif base is not None:
            channels["color"] = {"kick": kick, "snare": snare}.get(what, base)
            channels["size"] = 0 if what else min(120, channels.get("size", 0) + 26)
        out.append(Scene(group, picture, (t1 - t0) / 10, channels))
    return out[-1:] + out[:-1]


# --- the score --------------------------------------------------------------------------------------------------------------------

MOVES = ({8: 160}, {11: 130}, {8: 172, 11: 50}, {11: 165}, {8: 150, 11: 90})     # what a picture does if its row does not say


class Score(motion.Score):
    """The cue list, plus this song's moves. The sections may be written in any order: everything is kept until `play`
    lays it out in time order, so each frame knows what room the cue before it leaves. A cue that cannot be sent in time
    is left out and noted in `missed`."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, DARK)
        self.rows, self.missed, self.count = rows, [], 0
        self.todo: list[tuple] | None = []

    def play(self) -> None:
        """Lay out everything asked for so far, in time order."""
        todo, self.todo = sorted(self.todo or [], key=lambda q: q[0]), None
        for _, move in todo:
            move()

    def _add(self, cue: show.Cue, **tags) -> show.Cue:
        if self.todo is not None:
            self.todo.append((cue.at, lambda: self._add(cue, **tags)))
            return cue
        return super()._add(cue, **tags)

    def free(self, at: float) -> int:
        """The points a frame landing at `at` may have, keeping SPARE seconds of slack."""
        return self.room(at - max(0.0, SPARE + show.COMMAND_GAP_SECONDS - motion.CUE_GAP))

    def fits(self, cue: show.Cue) -> bool:
        last = self.last(cue.at)
        chained = last is not None and show.is_program(last) and show.is_program(cue)
        seconds = show.cue_seconds(cue.commands[:1] if chained else cue.commands)
        return last is None or cue.at - seconds - last.at >= show.COMMAND_GAP_SECONDS + SPARE

    def draw(self, n: float, beat: float, what: str, points, cnf: dict, text: str | None = None, least: float = 0.8, **tags):
        """One frame, whole on bar n + beat."""
        at = bar(n, beat)
        if self.todo is not None:
            return self.todo.append((at, lambda: self.draw(n, beat, what, points, cnf, text, least, **tags)))
        room = self.free(at)
        if len(points) > room:
            if room < least * len(points):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = motion.hard_fit(points, room)
        return self._add(show.frame(at, what, points, cnf), text=text, bar_beat=(n, beat), **tags)

    def pic(self, n: float, beat: float, name: str, k: int = 0, colors: tuple = IVORY, cnf: dict | None = None, size: float = 262,
            each: bool = False, **how):
        """A picture on the word that calls for it; the word under it if the page has it; the board's edge round it if it fits."""
        if self.todo is not None:
            return self.todo.append((bar(n, beat), lambda: self.pic(n, beat, name, k, colors, cnf, size, each, **how)))
        self.count += 1
        cnf = cnf or MOVES[self.count % len(MOVES)]
        room, said = self.free(bar(n, beat)), token(self.rows, (n, beat))
        small = icons.icon(name, k, colors, size * 0.62, y=112, each=each, **how)
        if said and motion.readable(said, "Futural", room - len(small)):
            word = art.shift(motion.lettering(said, "Futural", "white", 140, budget=min(70, room - len(small)), width=300), dy=-185)
            return self.draw(n, beat, f"{name} {k}, its word under it", small + word, {11: 60}, text=said, icon=name)
        points = icons.icon(name, k, colors, size, each=each, **how)
        if len(points) + 16 <= room:
            points += edge(self.count, colors[-1])
        return self.draw(n, beat, f"{name} {k}", points, cnf, icon=name)

    def line(self, n: float, look: str, colors: tuple, beat: float = 0, beats: float = 4, k: int = 0):
        """A line look or a logo look from the shared library."""
        if self.todo is not None:
            return self.todo.append((bar(n, beat), lambda: self.line(n, look, colors, beat, beats, k)))
        from .. import library
        step = library.get(look).steps(grid=G if n < JOIN else G2, beats=beats, colors=colors, k=k)[0]
        if step.scenes:
            cue = show.program(bar(n, beat), look, step.scenes)
            if not self.fits(cue):
                self.missed.append(f"{where(cue.at)}: {look} (no time to send the list)")
                return None
            return self._add(cue, scenes=step.scenes, look=look)
        cnf = {i: v for i, v in (step.motion or {}).items() if i != 5 and v}
        if not any(cnf.get(i, 0) >= 128 for i in range(6, 11)):
            cnf[8] = 150
        return self.draw(n, beat, look, step.points, cnf, least=0.72, look=look)

    def beat(self, n: float, beat: float, beats: float, name: str, k: int, palette: tuple) -> bool:
        """A beam pattern of the kit on the song's drums; False if there is no time for it."""
        kick, snare, base = palette
        pattern = motion.PATTERNS[name]
        if name == "burst":
            specs = pattern(motion.RAINBOW, k)
        elif base is None:
            specs = motion.rainbow(pattern, k)
        else:
            specs = pattern(base, k) if name in ("beam", "liquid", "spiral") else pattern(base, kick, k)
        cue = show.program(bar(n, beat), f"beams: {name} on the drums", scenes := drummed(int(n), beat, beats, specs, kick, snare, base))
        if not self.fits(cue):
            return False
        self._add(cue, scenes=scenes, look=f"beam:{name}")
        return True

    def strike(self, n: int, label: str, colors: tuple, star: list, snare: float, spin: int, dark: bool = True) -> None:
        """A drop: dark, then the kick opens one white burst, and the snare the knight's star."""
        if dark:
            self.dark(bar(n) - DARK, f"blackout before bar {n}")
        a, b = colors
        burst = [spec(motion.STAR12, color=WHITE, rotate=228), spec(motion.WEDGES, color=a, rotate=236), spec(motion.STAR8, color=b, rotate=214),
                 spec(motion.X, color=a, rotate=240)]
        scenes = (G if n < JOIN else G2).fit(burst, snare)
        self._add(show.program(bar(n), label, scenes), scenes=scenes, look="strike")
        self.draw(n, snare, f"the knight's star on the snare of bar {n}", star, {6: spin}, star=True)


# Every row: bar, beat, picture, its step, colours, and (if it needs them) its motion and how it is placed. The bar and beat are where the word
# that calls for it starts.
STORY = {
    "the pieces": (
        (8, 2.5, "chess_knight", 0, NIGHT, {8: 146}, {"mirror": True}), (9, 3.66, "high_top", 0, IVORY), (10, 1.84, "high_top", 1, IVORY),
        (10, 3.8, "sparkles", 0, IVORY, {6: 160}), (11, 1.8, "football", 2, IVORY, {11: 140}), (11, 3.45, "football", 1, NIGHT, {6: 190}),
        (12, 1.32, "chess_pawns", 0, IVORY), (12, 3.6, "thinking_head", 1, STEEL), (13, 1.57, "skull", 0, IVORY, {11: 140}),
        (13, 3.4, "spider_web", 0, NIGHT, {6: 150}), (14, 1.1, "question", 0, IVORY), (15, 0.0, "heart", 1, NIGHT, {11: 160}),),
    "the opening": (
        (17, 2.9, "lightbulb", 1, IVORY), (18, 1.74, "runner", 0, STEEL, {11: 140}), (19, .92, "lungs", 1, IVORY, {11: 160}),
        (20, 2.83, "padlock", 0, IVORY), (21, 3.87, "hand", 0, IVORY, {11: 200}), (24, .33, "scales", 1, IVORY, {11: 160}),
        (25, .84, "chess_move", 0, NIGHT, {11: 160}), (26, 2.75, "eye", 3, IVORY, {11: 150}),
        (27, .91, "floor_beetle", 0, IVORY, {11: 150}), (27, 2.7, "floor_beetle", 1, STEEL, {11: 175}),
        (30, 1.9, "exposure_camera", 2, IVORY), (30, 3.8, "chess_score_sheet", 1, STEEL), (31, 1.89, "marcher", 1, IVORY, {11: 140}),
        (32, 2.83, "rescue", 1, STEEL, {11: 140}), (33, .4, "rescue", 3, IVORY, {11: 140}), (33, 2.2, "car_front", 0, IVORY, {11: 160}),
        (33, 3.95, "exposure_coupe", 0, STEEL, {11: 175}), (34, 1.4, "bolt", 0, IVORY, {7: 160, 8: 230}),
        (36, 2.84, "calm", 1, STEEL, {11: 150}), (37, 3.4, "runner", 0, STEEL, {11: 175}), (38, 1.32, "microphone", 1, IVORY, {11: 140}),
        (39, 1.2, "flip_cassette", 0, IVORY), (39, 3.1, "stitched_denim", 1, NIGHT), (40, .91, "question", 1, IVORY),
        (40, 3.3, "sunglasses", 1, STEEL, {11: 160}), (41, 3.6, "chess_queen", 0, IVORY), (42, 3.84, "temple", 0, IVORY, {11: 140}),
        (44, 1.1, "wall_clock", 3, STEEL, {8: 150}), (45, 2.4, "stranger", 1, STEEL), (46, 3.69, "smartphone", 1, IVORY, {11: 160}),
        (47, 1.87, "scales", 0, STEEL, {11: 160}),),
    "outside the walls": (
        (48, 1.85, "chess_rook", 2, NIGHT, {11: 140}), (48, 3.7, "door", 2, IVORY), (49, 1.6, "hamburger", 0, STEEL),
        (49, 3.5, "iron_gate", 0, NIGHT, {11: 160}), (50, 1.3, "eye", 0, IVORY, {11: 140}, {"size": 200}),
        (50, 2.9, "eye", 1, IVORY, {11: 150}, {"size": 325}), (51, 2.64, "flame", 2, NIGHT, {11: 170}),
        (52, 2.4, "note", 0, STEEL, {11: 150}), (53, 2.85, "thread_shears", 0, IVORY, {11: 140}),
        (54, 2.6, "thread_shears", 1, NIGHT, {11: 140}), (55, .35, "couple", 0, STEEL, {8: 170}),),
    "the middle game": (
        (57, 1.9, "chess_pawns", 1, IVORY), (58, 3.78, "handshake", 1, WAR, {11: 160}), (59, 1.7, "envelope", 3, IVORY),
        (60, 2.47, "shirt", 1, IVORY, {11: 140}), (60, 3.95, "mortarboard", 1, WAR), (62, 1.97, "mask", 0, IVORY),
        (63, 1.9, "heart", 1, BLOOD, {11: 140}), (64, 2.41, "handshake", 0, IVORY, {11: 140}), (65, 3.79, "spiral", 2, BLOOD, {6: 220}),
        (68, 1.89, "car_front", 1, WAR, {11: 160}), (69, 2.6, "crowd", 1, IVORY, {11: 130}), (70, .4, "crowd", 2, WAR, {11: 170}),
        (71, 2.6, "praying", 1, IVORY, {11: 140}), (72, 2.7, "mask", 1, BLOOD), (73, 3.92, "chess_king", 0, IVORY, {8: 150}),
        (75, 1.24, "microphone", 0, WAR, {11: 140}), (75, 3.05, "laugh", 1, IVORY, {11: 150}), (76, 1.0, "padlock", 1, WAR),
        (76, 2.73, "spider_web", 0, BLOOD, {6: 160}),),
    "the attack": (
        (81, .7, "paper_plane", 0, IVORY, {11: 175}), (81, 2.6, "shield", 1, WAR), (82, 1.07, "warning", 0, BLOOD, {11: 150}),
        (83, .49, "gem", 1, WAR, {6: 165}), (84, 2.87, "chess_pawns", 1, WAR), (86, .66, "roof_pagoda", 1, WAR),
        (86, 2.6, "parent_and_child", 0, IVORY, {11: 140}), (87, .8, "ton_weight", 0, BLOOD, {11: 140}),
        (87, 2.4, "bed", 2, IVORY, {11: 140}),),
    "let in": (
        (91, 1.59, "pine_eyes", 1, WAR), (91, 3.3, "eyes", 3, BLOOD, {11: 160}),),
    "the night watch": (
        (94, 3.2, "question", 2, STEEL), (95, 1.0, "scales", 0, IVORY, {11: 160}), (95, 3.0, "calm", 2, STEEL, {11: 150}),),
    "lying low": (
        (96, 3.28, "record", 1, STEEL, {6: 170}), (97, 1.2, "question", 0, IVORY), (97, 3.03, "bubble", 1, STEEL, {11: 140}),
        (98, 3.5, "ghost", 0, NIGHT, {11: 130}), (99, 3.6, "microphone", 1, IVORY, {11: 140}),
        (100, 1.72, "trampoline", 1, STEEL, {11: 140}), (100, 3.86, "kick_drum", 0, IVORY, {11: 170}),
        (102, 1.75, "coin", 0, IVORY, {8: 210}), (102, 3.7, "gold_bar", 1, IVORY, {8: 150}), (103, 3.32, "chess_score_sheet", 3, STEEL),
        (104, 1.9, "crown", 1, NIGHT, {11: 160}), (105, .1, "chess_rook", 2, IVORY, {11: 140}),),
    "check": (
        (107, 3.6, "dinner_plate", 1, WAR, {6: 160}), (109, 1.12, "chess_queen", 2, IVORY), (111, .32, "shock", 0, BLOOD, {6: 170}),
        (111, 2.4, "bubble", 0, IVORY, {11: 160}),),
    "cards": (
        (112, 2.8, "chess_queen", 1, IVORY), (113, .8, "mask", 0, WAR), (113, 2.4, "wild_card", 0, WAR),
        (114, .3, "wild_card", 1, WAR, {8: 160}),),
    "THE SWITCH": (
        (117, 1.9, "chess_knight", 1, SPECTRUM, {8: 165}, {"each": True}),
        (118, 1.6, "ecg", 1, SPECTRUM, {11: 160}, {"each": True, "size": 310}),
        (119, 2.5, "chess_inside", 2, ("purple", "yellow"), {11: 160}),
        (121, 2.7, "leaning_tower", 0, SPECTRUM, {11: 130}, {"each": True}),),
    "the endgame": (
        (124, .83, "headland_castle", 0, IVORY, {11: 160}), (125, 2.66, "steam_locomotive", 1, WAR, {11: 160}),
        (126, 3.6, "coin", 0, WAR, {8: 210}), (127, 1.64, "heart", 3, BLOOD, {11: 160}), (129, .5, "chess_clock", 0, IVORY, {11: 160}),
        (129, 2.85, "sun_calendar", 1, WAR), (130, 1.68, "eye", 0, BLOOD, {11: 140}), (131, 2.74, "cocktail", 1, WAR, {11: 160}),
        (132, 3.7, "pastry", 0, IVORY), (133, 3.3, "exposure_coupe", 1, IVORY, {11: 175}), (134, 2.9, "handbag", 1, WAR, {11: 130}),),
    "mate": (
        (137, 1.33, "no_smoking", 1, WAR, {11: 140}),),
}

# The beams between the pictures: for each section the order its patterns come in, and its colours (kick, snare, the rest)
BEAMS = {
    "the opening": (("sweep", "cross_click", "ladder", "scissor", "rails", "fan_scan", "gate_rush", "curtain", "twin", "tunnel"), (WHITE, CYAN, BLUE)),
    "outside the walls": (("rails", "twin", "liquid", "curtain", "beam", "cross_click"), (CYAN, WHITE, BLUE)),
    "the middle game": (("curtain", "star_chase", "gate_rush", "scissor", "weave", "ladder", "pinwheel", "fan_scan", "lattice"), (WHITE, RED, BLUE)),
    "the attack": (("star_chase", "scissor", "lattice", "gate_rush", "fan_scan", "cross_click", "pinwheel"), (WHITE, RED, RED)),
    "let in": (("rails", "gate_rush", "curtain"), (WHITE, RED, BLUE)),
    "the night watch": (("curtain", "rails", "tunnel"), (WHITE, CYAN, BLUE)),
    "lying low": (("twin", "liquid", "sweep", "rails", "curtain", "orbit"), (CYAN, WHITE, BLUE)),
    "check": (("lattice", "star_chase", "weave", "pinwheel", "scissor", "gate_rush"), (WHITE, RED, RED)),
    "THE SWITCH": (("burst", "tunnel", "pinwheel", "lattice", "star_chase", "gate_rush", "fan_scan"), (WHITE, WHITE, None)),
    "the endgame": (("scissor", "ladder", "cross_click", "star_chase", "curtain", "fan_scan", "weave", "lattice"), (WHITE, RED, RED)),
}


def _tell(s: Score, section: str) -> None:
    for n, beat, name, k, colors, *rest in STORY[section]:
        cnf = rest[0] if rest else None
        s.pic(n, beat, name, k, colors, cnf, **(rest[1] if len(rest) > 1 else {}))


def _empty_board(s: Score) -> None:
    """Bars 0-7: nobody on the board yet. Eight bars of beams in the haze: one sheet, a floor, then files and ranks."""
    s.line(0, "haze:light_sheet_sweep", (W,), beat=1.5)
    for n, look, colors in ((1, "haze:ceiling_and_floor", (B, C)), (2, "haze:scanning_wall", (W, B)), (3, "haze:three_planes", (B, W)),
                            (4, "haze:gateway", (C, W)), (5, "haze:scissor_planes", (W, B)), (6, "haze:harp_sweep", (B, W)), (7, "haze:fan_swing", (W, C))):
        s.line(n, look, colors)
    s.beams(4, "haze: files, scanning", motion.also(motion.curtain(BLUE, WHITE, 0)[:4], size=0), 1.5, beat=2.5)
    s.beams(5, "haze: ranks, one sheet at a time", motion.sweep(WHITE, BLUE, 1)[:4], 1.5, beat=2.5)
    s.beams(6, "haze: files and ranks crossed", motion.weave(BLUE, WHITE, 0)[:4], 1.5, beat=2.5)
    s.beams(7, "haze: a cone closing", motion.tunnel(BLUE, WHITE, 1)[:4], 1.5, beat=2.5)


def _opening(s: Score) -> None:
    s.strike(16, "DROP: the kick opens one burst, ivory and blue", (BLUE, CYAN), knight_star(4, (W, B)), 2, 176)
    _tell(s, "the opening")
    s.line(23, "logo:knot_badge", (W, C, B), beat=2.0)
    s.line(41, "logo:knot_diamond", (W, B), beat=1.7)


def _native(s: Score, n: int) -> None:
    """One of the projector's own animals, full size, for two bars."""
    from .. import library
    look, beat, beats = BUILTINS[n]
    cue = library.get(look).cues(bar(n, beat), hold=beats * G.beat)[0]
    cue.look = look
    s._add(cue)


def _middle_game(s: Score) -> None:
    s.strike(56, "DROP: the burst again, and the first red on the wall", (RED, BLUE), knight_star(8, (W, B)), 2, 196)
    _tell(s, "the middle game")
    chain = [[(-190, 318), (-120, 180), (-40, 96)], [(190, 318), (120, 180), (40, 96)]]
    pendant = art.to_points([[list(p) for p in line] for line in chain], motion.C[R], steps=2) + brand.knot(W, size=300, y=-70, budget=60)
    s.draw(61, 3.72, "the A-Knot, worn as a pendant", pendant, {11: 70}, look="logo:pendant")
    pair = icons.icon("chess_knight", 0, WAR, 170, x=150) + icons.icon("chess_knight", 0, BLOOD, 170, x=-150, mirror=True)
    s.draw(66, 3.5, "two knights, back to back", pair, {11: 160}, icon="chess_knight")
    s.line(71, "logo:wall_corners", (W, R), beat=.4)
    s.line(64, "reel:lattice_dense", (B, W), beat=0)
    s.dark(bar(STOP), "the drums stop: so does the light, for a whole bar")


def _attack(s: Score) -> None:
    s.strike(79, "DROP: out of a bar of nothing, white and red", (RED, WHITE), knight_star(8, (R, W)), 3, 212, dark=False)
    _tell(s, "the attack")


def _let_in(s: Score) -> None:
    """Bars 88-91: the title, said twice. Its first word alone out of the dark; the castle, shut; its second word; then the knight, inside."""
    s.dark(bar(87, 3.55), "blackout before the title")
    s.draw(88, 1.63, "the title's first word", motion.lettering("TROJAN", "Futural", "white", 210, budget=58, width=318), {11: 70}, text="TROJAN", least=.7)
    s.draw(89, 0.1, "the castle, its gate up", icons.icon("chess_rook", 1, WAR, 300), {11: 140}, icon="chess_rook")
    s.draw(89, 1.8, "the title's second word", motion.lettering("HORSE", "Futural", "alarm", 230, budget=48, width=318), {11: 70}, text="HORSE", least=.7)
    s.draw(89, 3.8, "the knight, inside the castle", icons.icon("chess_inside", 1, WAR, 300), {11: 140}, icon="chess_inside")
    s.draw(90, 1.9, "the knight, taller than the walls", icons.icon("chess_inside", 2, WAR, 318) + edge(1, B), {11: 160}, icon="chess_inside")
    _tell(s, "let in")


def _check(s: Score) -> None:
    s.strike(106, "DROP: red", (RED, WHITE), knight_star(8, (R, W), squares=4, crossed=True), 2, 224)
    king = art.shift(icons.icon("chess_king", 1, WAR, 165), dy=120) + motion.lettering("CHECK", "Futural", "red", 150, y=-190, budget=52, width=300)
    s.draw(107, .9, "the king, in check, and the word for it", king, {11: 80}, text="CHECK", icon="chess_king")
    _tell(s, "check")
    s.line(108, "geo:moire", (R, W), beat=2.0)


def _cards(s: Score) -> None:
    """Bars 112-115: the drums have gone. The last quiet before the switch."""
    s.beams(112, "one sheet of light, turning", motion.beam(WHITE, 0), beat=1.0)
    _tell(s, "cards")
    step = lambda i: spec((motion.X, motion.STAR8, motion.STAR12)[min(2, i // 2)], color=(WHITE, RED)[i % 2], rotate=(64 - 9 * i) % 65)
    scenes = G2.riser(lambda i: step(2 * i), 2.4, 0.2, 0.1, between=lambda i: step(2 * i + 1))
    s._add(show.program(bar(114, 3.0), "riser: a cross, a star, a bigger star, faster and faster", scenes), scenes=scenes, look="riser")


def _switch(s: Score) -> None:
    """Bars 116-123: the beat switch and the only rainbow."""
    s.dark(bar(PEAK) - DARK, f"blackout before bar {PEAK}")
    scenes = G2.fit([spec(motion.STAR12, color=WHITE, rotate=228), spec(motion.PETALS, "arcs", color=motion.OWN, flow=240, rotate=246),
                     spec(motion.STAR12, color=motion.OWN, flow=250, rotate=236), spec(motion.SUN, "arcs", color=motion.OWN, flow=230, rotate=250)], 2)
    s._add(show.program(bar(PEAK), "THE SWITCH: every colour at once", scenes), scenes=scenes, look="strike")
    s.draw(PEAK, 2, "the knight's star in every colour, on the first snare", knight_star(8, SPECTRUM), {6: 232}, star=True)
    s.draw(117, 0, "both stars crossed, every colour", knight_star(8, SPECTRUM, squares=4, crossed=True), {6: 160}, star=True, least=.7)
    _tell(s, "THE SWITCH")
    s.line(123, "logo:knot_rainbow", SPECTRUM, beat=0)


def _endgame(s: Score) -> None:
    _tell(s, "the endgame")
    s.draw(135, 1.0, "the word before the last one", motion.lettering("CHECK", "Futural", "white", 210, budget=56, width=318), {11: 90}, text="CHECK", least=.7)
    mate = icons.icon("chess_king", 3, BLOOD, 215, y=105) + motion.lettering("MATE", "Futural", "white", 150, y=-200, budget=44, width=290)
    s.draw(136, 0, "the last hit of the song: the king goes over", mate, {11: 60}, text="MATE", icon="chess_king")


def _credits(s: Score) -> None:
    _tell(s, "mate")
    names = motion.lettering("DAVE", "Roman Duplex", "white", 130, y=110, budget=60, width=230) + motion.lettering("CENTRAL CEE", "Roman Duplex", "alarm", 120, y=-110, budget=95, width=318)
    s.draw(139, 0, "credit: the artists", names, {11: 45}, text="DAVE CENTRAL CEE", least=.6)
    title = (motion.stacked(["TROJAN", "HORSE"], "Roman Duplex", "white", 112, scale=.86) + edge(0, R))
    s.draw(141, 0, "the title, between two rows of the board", title, {11: 45}, text="TROJAN HORSE", least=.6)
    s.dark(bar(143), "end")


def _fill(s: Score) -> None:
    """Beams on the drums wherever two cues leave room for them: at most one pattern a bar, each section's in its own order."""
    turn = {name: 0 for name in BEAMS}
    fixed = sorted(s.cues, key=lambda c: c.at)
    show.build(show.chain([c for c in fixed]))                      # so every cue knows when its sending starts
    starts = {id(c): c.send_start for c in fixed}
    for cue, nxt in zip(fixed, fixed[1:]):
        section = next(name for first, name in reversed(SECTIONS) if bars(cue.at) >= first - 1e-6)
        if section not in BEAMS or cue.kind == show.BLACKOUT or getattr(cue, "look", "") == "strike":
            continue
        order, palette = BEAMS[section]
        native = getattr(cue, "look", "").startswith("prog:")
        b = math.ceil(bars(cue.at) * 8 + (0 if not native else 8 * BUILTINS[int(bars(cue.at))][2] / 4) - 1e-6) / 8       # half beats
        while bar(b) < cue.at + 0.1:
            b += 0.125
        while True:
            stop = starts[id(nxt)]
            if bar(b) + show.COMMAND_GAP_SECONDS + SPARE > stop or bars(nxt.at) - b < 0.24:
                break
            n = int(b + 1e-9)
            beat = round((b - n) * 4, 3)
            beats = min(4.0, max(1.0, 4 * (min(n + 1, bars(nxt.at)) - b)))
            i = turn[section]
            if beats >= 1 and s.beat(n, beat, beats, order[i % len(order)], (i // len(order) + i) % 3, palette):
                turn[section] += 1
                b = n + 1 if n + 1 > b + .2 else b + .5
            else:
                b += 0.125


def steady(built: list[show.Cue]) -> None:
    """No frame of this show uses the size pulse (cnf 5): most are replaced within a bar, and on the projector a short-lived
    frame is caught mid-pulse, as a dot."""
    for cue in built:
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[5]:
            cue.cnf = list(cue.cnf)
            cue.cnf[5] = 0


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    _empty_board(s)
    _tell(s, "the pieces")
    _opening(s)
    _native(s, 28)
    _tell(s, "outside the walls")
    _middle_game(s)
    _attack(s)
    _let_in(s)
    _native(s, 92)
    _tell(s, "the night watch")
    s.line(94, "geo:nested_triangles", (B, W), beat=1.2)
    _tell(s, "lying low")
    _check(s)
    _cards(s)
    _switch(s)
    _endgame(s)
    _credits(s)
    s.play()
    _fill(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads the one in music/ if it is there."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


if __name__ == "__main__":
    import sys
    if "--slots" in sys.argv:
        print(slot_report())
    else:
        for cue in cues("" if "--ours" in sys.argv else None):
            print(f"{cue.at:7.2f}  {where(cue.at):34} slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
