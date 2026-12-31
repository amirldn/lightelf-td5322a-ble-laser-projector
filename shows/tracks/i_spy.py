"""I Spy, Skepta: a game of hide and seek between an Eye in a hat and one scarlet sheet of paper.

    .venv/bin/python -m shows.tracks.i_spy             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.i_spy --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.i_spy --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.i_spy --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/i-spy.mp3, 170.319 s decoded, the row's own length)
  Tempo    Sixteenth-note combs over the kick, the snare and the hats each peak at 140.00 BPM.
  Bar one  0.010 s, so bar n starts at 0.010 + 1.7143 n. The combs only fix the sixteenth. The bar line is the one the bass note is held from
           (every even bar), where the loop starts over, and where every section begins: 8, 24, 32, 48, 56, 72, 80, 88. The last kick is bar 95 (162.87 s).
  Drums    One two-bar loop from bar 8 to the end, read off the bare drums in bars 88-95. Kicks on beats 0, then 0, 1.5, 2.75, 3.5 of the
           second bar; snares on 2 and 3, then 2 and 3.25; hats between. That is KICKS, SNARES and HATS, and every list here steps on them.
  Entry    Bars 0-7 have only a whining string, hats, a rush of noise (bar 0 beat 2) and three stabs (bar 3, beats 1, 2 and 3). The drums come in
           with three kicks from bar 7 beat 2 (12.87 s), not on a bar line. So the first drop is there.
  Bass     Three times as much below 70 Hz in bars 16-31, 40-55 and 64-87 as in the first half of each verse: a list hits as it opens, 16, 40, 64.
           Nothing is taken out of this song before a hook, only a rush of noise put in, so the dark before each drop is ours.
  Voice    The three hooks are one recording: their bars measure alike. In it the title is on beats 0 and 1 of bars 1 and 5, the letter on beat 3.3 of
           bars 2 and 6, the thing spied on 1.2 of bars 3, 4, 7 and 8, all read off spectrograms. In the verses a line's start is good to about half
           a beat (line 25, with no gap before it, only to about two), a word inside it to about a beat; the quiet chant in bars 4-7 and 88-91 is only as good as the page's own timings.

  bars     what is heard                      what is seen
  0-7      a string, hats, a rush, a chant    HAZE. A lamp comes on and goes round: a lighthouse with an eye for a lamp. A lens tries letters, all wrong; a
                                              scarlet sheet slips past behind it
  7.5-15   DROP: the drums, verse 1           Cyan. Whatever is said is drawn, and one thing in each picture is scarlet: that is where the sheet is hiding
  16-23    the bass opens                     a bin, a swing, two microphones, two telephones, a radar, a chain, a lock
  24-31    DROP: hook 1                       Scarlet. The title, the letter under the lens, and the sheet in disguise: a note, a plane, a newspaper, a boat
  32-47    verse 2; the bass opens at 40      White and cyan, abroad: a baker, an island in the binoculars, a waiter's dome, a jet, three coins, a pancake
  48-55    DROP: hook 2                       Scarlet: a hat, a lantern, a fan, and one of the projector's own: a parrot
  56-71    verse 3; the bass opens at 64      Gold, home and rich: a house on a hill, dice, a pram, and the Eye in a bowler and its best tie
  72-79    DROP: hook 3                       PEAK, THE ONLY RAINBOW. Found: a crane, a crown, a row of dolls, a whole squadron of planes
  80-87    DROP: no voice, the string again   HAZE ONLY: the lamp goes round the empty room, and a new sheet of light on each stab of the string
  88-95    bare drums, the chant, the end     the credit on a pass, the plane gets away, the title in the lens; the Eye shuts on the last kick

THE LEAD is the Eye: a hat with a scarlet band, two legs, and a new disguise each time. THE QUARRY is the sheet of paper, always scarlet.
THE MOTIF is the letter: `the_letter(k)`, six ways, bigger each time: a row under a lens, a toy brick, an eye chart, the end of a spyglass, the wall, a nest.
A LINE THAT KEEPS COMING BACK: `the_title(k)`, seven ways, always seen through something. In the hooks what is spied is always made of paper.
COLOUR: cyan is looking, scarlet is what it looks for, white is light. Gold only in verse 3. Three at most, but for PEAK to CALM.
TYPE: Futural swollen in the middle, as a lens would. It only ever bends: a word that turns reads backwards.
WORDS: the page is optional, read at runtime. One plain word of it is let through, by digest, at the end of hooks 1 and 3. Times are the same without it.
Lines about fighting, brands, people or the police get a glove on a spring, a plain shoe, a printing press, a lamp on a car. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "I Spy"
ARTIST = "Skepta"
AUDIO = "music/i-spy.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "i-spy-lyrics.txt"
DURATION = 170.32

BPM = 140.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.010
END = 95                                      # the last kick
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.85                               # at least this long in the dark before a drop: two beats
G = m.Grid(BPM)

SECTIONS = ((-1, "the lamp"), (4, "wrong letters"), (7.5, "verse 1: hiding"), (16, "verse 1: bass"), (24, "hook 1"), (32, "verse 2: abroad"), (40, "verse 2: bass"),
            (48, "hook 2"), (56, "verse 3: rich"), (64, "verse 3: bass"), (72, "hook 3: RAINBOW"), (80, "haze"), (88, "bare drums"))
DROPS = (7.5, 24, 48, 72, 80)
OPENS = (16, 40, 64)                          # the bass opens up under the voice: a list lands on the bar line, with no dark before it
PEAK, CALM = 72, 80                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("i_spy")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {43: ("prog:animation_a:1", 3), 55.25: ("prog:animation_a:10", 3.5)}      # bar: (the world map / a parrot in flight, how many beats)
WORD, MAKER = "I SPY", "SKEPTA"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

LOOK, HUNT, AWAY, RICH = ("cyan", "white", "red"), ("red", "white", "cyan"), ("white", "cyan", "red"), ("yellow", "white", "red")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

HOOK = ((0, 0.1), (1, 0.1), (2, 0.2), (3, 0.1), (4, 0.1), (5, 0.1), (6, 0.2), (7, 0.1))
SPIED, LETTER, THING = 1.1, 3.3, 1.3          # beats in the hook: the title's second word, the letter, what is seen
ONSETS = ((3, 3.7), (5, 0.8), (6, 0.8),
          (7, 3.3), (9, 0.8), (10, 0.1), (11, 0.3), (12, 0.9), (14, 0.4), (15, 1.7), (17, 0.2), (17, 3.3), (20, 0.4), (21, 0.2), (23, 0.5),
          *[(24 + n, b) for n, b in HOOK],
          (31, 3.6), (34, 0.4), (35, 0.1), (37, 0.2), (39, 0.8), (41, 0.9), (42, 0.0), (43, 0.0), (44, 1.4), (46, 0.0), (47, 0.3),
          *[(48 + n, b) for n, b in HOOK],
          (56, 1.3), (58, 1.2), (60, 0.6), (62, 0.4), (63, 2.2), (64, 2.7), (66, 0.6), (68, 0.6), (70, 0.0),
          *[(72 + n, b) for n, b in HOOK],
          (88, 1.0), (89, 0.3), (90, 1.0))
HOOKS = {24: 15, 48: 34, 72: 51}              # bar: the page's first line of that hook

# The only word that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {i: (0, "382635c9325b") for i in (22, 58)}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 where the sheet is hiding ------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _pupil(x: float, y: float, r: float = 24) -> list:
    return [(1, _arc(x, y, r, r, 0, 360, 8)), (1, _arc(x, y, r * 0.36, r * 0.36, 45, 405, 4))]


def _fedora(y: float = 40, tilt: float = 0) -> list:
    return _all([(0, [[-74, 0], [74, 0]]), (0, [[-44, 0], [-38, 42], [-12, 48], [0, 40], [12, 48], [38, 42], [44, 0]]), (2, [[-42, 13], [42, 13]])], turn=tilt, dy=y)


def _bowler(y: float = 40, tilt: float = 0, dx: float = 0) -> list:
    return _all([(0, [[-70, 8], [-56, 0], [56, 0], [70, 8]]), (0, _arc(0, 0, 44, 50, 180, 0, 7)), (2, [[-43, 12], [43, 12]])], turn=tilt, dx=dx, dy=y)


def _agent(k: int = 0) -> list:
    """The Eye, a hat on it and two legs: 0 looking left, 1 right, 2 cross, in false glasses and a moustache, 3 behind a newspaper with a hole in it,
    4 behind a lens, 5 in a bowler and a bow tie, 6 raising the bowler, 7 asleep on its feet."""
    k %= 8
    ball = [(0, _arc(0, 0, 58, 58, 134, 406, 11))]
    legs = [(0, [[s * 18, -55], [s * 22, -92], [s * 42, -92]]) for s in (-1, 1)]
    if k in (0, 1):
        return ball + legs + _pupil((-22, 22)[k], -2) + _fedora(42, (4, -4)[k])
    if k == 2:
        return ball + legs + _pupil(0, 0, 15) + [(2, _arc(0, 0, 32, 28, 0, 360, 8)), (2, [[-32, 4], [-56, 14]]), (2, [[32, 4], [56, 14]]), (1, [[-40, 40], [0, 26], [40, 40]]),
                                                 (1, [[-38, -44], [-22, -28], [0, -36], [22, -28], [38, -44]])] + _fedora(48)[:2]
    if k == 3:
        page = [(0, [[0, -72], [-88, -82], [-88, 22], [0, 32], [88, 22], [88, -82], [0, -72], [0, 32]]), *[(0, [[s * 76, y], [s * 46, y + 3]]) for s in (-1, 1) for y in (0, -58)]]
        return page + [(2, _arc(0, -20, 34, 30, 0, 360, 10))] + _pupil(0, -20, 15) + [(2 if r == 0 else 1, st) for r, st in _fedora(44)]
    if k == 4:
        return ball + legs + [(2, _arc(6, -2, 46, 46, 0, 360, 12)), (2, [[40, -36], [84, -80]])] + _pupil(6, -2, 30) + _fedora(48)[:2]
    if k == 7:
        return ball + legs + [(1, _arc(0, 8, 42, 22, 200, 340, 6)), *[(1, _ray(0, 8, d, 26, 40)) for d in (235, 270, 305)]] + _fedora(30, -7)
    tie = [(2, [[0, -62], [-30, -46], [-30, -80], [30, -46], [30, -80], [0, -62]])]
    hat = _bowler(42) if k == 5 else _bowler(82, -24, 34) + [(0, [[56, 6], [84, 30], [74, 72]])]
    ball = ball if k == 5 else [(0, _arc(0, 0, 58, 58, 90, 450, 13))]
    return _all(ball + legs + _pupil((0, -14)[k - 5], 4) + tie + hat, scale=(1, 0.88)[k - 5], dy=(0, -8)[k - 5])


def _beacon_eye(k: int = 0) -> list:
    """A lighthouse with an eye for a lamp: 0 its light to the left, 1 to the right, 2 the lid down."""
    k %= 3
    out = [(0, [[-30, -94], [-17, 14], [17, 14], [30, -94], [-30, -94]]), (2, [[-26, -62], [23, -34]]), (2, [[-21, -24], [18, 2]]), (0, [[-28, 14], [28, 14]]), (0, [[-16, 76], [0, 96], [16, 76]]),
           (0, [[-100, -88], [-84, -96], [-68, -88], [-52, -96]]), (0, [[52, -96], [68, -88], [84, -96], [100, -88]])]
    if k == 2:
        return out + [(1, _arc(0, 58, 38, 22, 180, 360, 6)), *[(1, _ray(0, 58, d, 28, 42)) for d in (230, 270, 310)]]
    s = (-1, 1)[k]
    return out + [(0, [[-38, 46], [-16, 66], [16, 66], [38, 46], [16, 28], [-16, 28], [-38, 46]]), (1, _arc(s * 8, 47, 12, 13, 0, 360, 7)),
                  (1, [[s * 40, 54], [s * 104, 88]]), (1, [[s * 40, 46], [s * 108, 46]]), (1, [[s * 40, 38], [s * 104, 6]])]


def _sheet(k: int = 0) -> list:
    """The sheet of paper on the loose: 0 and 1 tumbling, 2 a corner of it going round the edge of something."""
    k %= 3
    if k == 2:
        return [(1, [[20, -96], [20, 96]]), (0, [[20, 40], [-50, 62], [-68, 50], [-52, -40], [20, -58]]), (0, [[-50, 62], [-46, 44], [-68, 50]]), (0, [[-34, 26], [20, 12]]), (0, [[-30, -6], [20, -18]]),
                *[(1, [[-96, y], [-76, y - 4]]) for y in (30, 0, -28)]]
    page = [(0, [[-46, -62], [-46, 62], [26, 62], [46, 42], [46, -62], [-46, -62]]), (0, [[26, 62], [26, 42], [46, 42]]), *[(0, [[-28, y], [28, y]]) for y in (24, 0, -24)]]
    return _all(page, turn=(24, -32)[k]) + [(1, _arc(x, y, 26, 16, a, a + 120, 4)) for x, y, a in (((-78, 40, 100), (80, -40, 280)) if k == 0 else ((78, 44, -30), (-78, -48, 150)))]


def _pawns(k: int = 0) -> list:
    """Four playing pieces side by side; one of them is not what it seems. On the second step it has moved."""
    out = [(1, [[-104, -62], [104, -62]])]
    for i, x in enumerate((-78, -26, 26, 78)):
        role, y = (2, 14 * (k % 2)) if i == 2 else (0, 0)
        out += [(role, _arc(x, 34 + y, 15, 16, -60, 240, 7)), (role, [[x - 8, 20 + y], [x - 12, -22 + y], [x - 21, -44 + y], [x + 21, -44 + y], [x + 12, -22 + y], [x + 8, 20 + y]])]
    return out


def _dominoes(k: int = 0) -> list:
    """A line of dominoes going over: 0 the first two, 1 all but the last."""
    out = [(1, [[-104, -52], [104, -52]])]
    for i in range(6):
        lean = ((50, 32, 8, 0, 0, 0), (66, 60, 52, 40, 24, 0))[k % 2][i]
        out += _all([(2 if i == 5 else 0, [[-6, 0], [-6, 84], [6, 84], [6, 0], [-6, 0]]), *([(1, [[-6, 42], [6, 42]])] if i > 2 else [])], turn=-lean, dx=-86 + 32 * i, dy=-50)
    return out


def _wages(k: int = 0) -> list:
    """A pay packet, and what is in it coming out."""
    y = (0, 22)[k % 2]
    return [(0, _rect(84, 46, 0, -40)), (0, [[-84, 6], [0, -44], [84, 6]]), (2, [[-56, 8], [-52, 56 + y], [40, 62 + y], [46, 8]]), (2, _arc(-4, 34 + y, 15, 13, 0, 360, 8)), (1, [[-40, 60 + y], [-36, 76 + y], [58, 80 + y], [60, 8]]),
            *[(1, _ray(0, 24, d, 88 + y / 4, 102 + y / 4)) for d in (30, 60, 120, 150)]]


def _wheel(k: int = 0) -> list:
    """A roulette wheel from above, the ball on its way round."""
    t = 25 * (k % 2)
    a = math.radians((60, 215)[k % 2])
    return [(0, _arc(0, 0, 94, 94, 0, 360, 18)), (0, _arc(0, 0, 58, 58, 0, 360, 12)), *[(0, _ray(0, 0, t + 45 * i, 58, 94)) for i in range(8)],
            (1, _ray(0, 0, t, -30, 30)), (1, _ray(0, 0, t + 90, -30, 30)), (1, _arc(0, 0, 12, 12, 0, 360, 6)), (2, _arc(76 * math.cos(a), 76 * math.sin(a), 11, 11, 0, 360, 6))]


def _jack(k: int = 0) -> list:
    """A boxing glove on a spring, out of a toy box: 0 half out, 1 all the way."""
    x = (-14, 14)[k % 2]
    n = 6
    spring = [[-52 + (x + 50) * i / n, -8 + (16 if i % 2 else -10)] for i in range(n + 1)]
    glove = [[x + 14, -32], [x + 14, 28], [x + 34, 44], [x + 62, 42], [x + 82, 22], [x + 84, -10], [x + 66, -34], [x + 14, -32]]
    return [(0, _rect(23, 40, -76, -8)), (0, [[-53, 32], [-40, 76], [-86, 84]]), (1, spring), (2, glove), (2, [[x + 14, -26], [x, -30], [x, 20], [x + 14, 16]]), (2, [[x + 22, 26], [x + 30, 6], [x + 52, 2], [x + 56, 18]])] + \
        ([(1, _ray(x + 40, 0, d, 54, 66)) for d in (60, 25, -10, -45)] if k % 2 else [])


def _bin(k: int = 0) -> list:
    """A dustbin: 0 its lid up, a ball of paper on the way in, 1 slammed, a corner left out."""
    can = [(0, [[-46, 22], [-38, -92], [38, -92], [46, 22]]), (0, [[-54, 22], [54, 22]]), *[(1, [[x, 6], [x * 0.84, -78]]) for x in (-24, 0, 24)]]
    lid = [(0, [[-56, 0], [-46, 14], [-14, 22], [14, 22], [46, 14], [56, 0], [-56, 0]]), (0, [[-11, 22], [-11, 34], [11, 34], [11, 22]])]
    if k % 2:
        return can + _all(lid, dy=25) + [(2, [[44, 24], [70, 8], [86, 22], [66, 32], [46, 28]]), *[(1, _ray(0, 30, d, 70, 92)) for d in (35, 60, 120, 145)]]
    ball = [[-16, 40], [-24, 58], [-10, 76], [10, 74], [24, 60], [16, 42], [-2, 36], [-16, 40]]
    return can + _all(lid, turn=-58, dx=70, dy=58) + [(2, ball), (2, [[-14, 60], [2, 54], [12, 64]]), (1, _arc(-46, 50, 34, 40, 60, 130, 4))]


def _swing(k: int = 0) -> list:
    """The Eye on a playground swing: out one way, then the other."""
    a = math.radians((-25, 25)[k % 2])
    out = [(0, [[-94, -92], [-62, 88], [62, 88], [94, -92]])]
    end = lambda x, d=132: [x + d * math.sin(a), 88 - d * math.cos(a)]                      # noqa: E731
    (lx, ly), (rx, ry) = end(-36), end(36)
    out += [(1, [[-30, 88], [lx, ly], [rx, ry], [30, 88]])]
    rider = [(0, _arc(0, 30, 28, 28, 145, 395, 9)), (1, _arc((-9, 9)[k % 2], 28, 11, 11, 0, 360, 6)), (2, [[-34, 47], [34, 47]]), (2, [[-19, 47], [-16, 66], [16, 66], [19, 47]]), *[(0, [[x, 2], [x + (16, -16)[k % 2], -18]]) for x in (-9, 9)]]
    return out + _all(rider, turn=math.degrees(a), dx=(lx + rx) / 2, dy=(ly + ry) / 2)


def _mics(k: int = 0) -> list:
    """Two microphones crossed, and a spark where they meet."""
    out = []
    for s in (-1, 1):
        mic = [(0 if s < 0 else 2, _arc(0, 64, 22, 24, -60, 240, 9)), (0 if s < 0 else 2, [[-12, 42], [-8, -84], [8, -84], [12, 42], [-12, 42]]), (1, [[-20, 66], [20, 66]])]
        out += [(r, [[s * p[0], p[1]] for p in st]) for r, st in _all(mic, turn=-(38, 46)[k % 2], dx=-14, dy=-4)]
    return out + [(1, _ray(0, 20, d, 34, (52, 70)[k % 2])) for d in (70, 90, 110)]


def _dial(k: int = 0) -> list:
    """A telephone with a dial: 0 on the hook, 1 jumping off it as it rings."""
    k %= 2
    body = [(0, [[-76, -76], [-62, -18], [-34, 12], [34, 12], [62, -18], [76, -76], [-76, -76]]), (1, _arc(0, -36, 27, 27, 0, 360, 11)), (2, _arc(0, -36, 11, 11, 0, 360, 6))]
    hand = [(0, [[-86, -8], [-90, 12], [-62, 32], [62, 32], [90, 12], [86, -8], [58, -8], [50, 10], [-50, 10], [-58, -8], [-86, -8]])]
    return body + _all(hand, turn=(0, 13)[k], dy=(26, 48)[k]) + ([(1, _arc(s * 78, 6, 24, 34, (130, 50)[s > 0], (230, -50)[s > 0], 4)) for s in (-1, 1)] if k else [])


def _brick(k: int = 0) -> list:
    """An old brick of a phone; on the second step it is calling somebody."""
    out = [(0, [[-38, -94], [-42, 44], [-32, 58], [32, 58], [42, 44], [38, -94], [-38, -94]]), (1, _rect(27, 19, 0, 28)), (0, [[24, 58], [24, 88], [34, 88], [34, 57]]), (1, [[-15, -4], [15, -4]]), *[(1, [[x, y], [x + 11, y]]) for y in (-28, -50, -72) for x in (-28, -5, 18)]]
    return out + [(2, _arc(30, 84, r, r, (20, -40)[k % 2], (90, 60)[k % 2], 4)) for r in (16, 28, 40)] if k % 2 else out + [(2, [[-14, 28], [-4, 18], [14, 38]])]


def _radar(k: int = 0) -> list:
    """A radar screen: the line comes round and finds something."""
    a = (62, 20)[k % 2]
    return [(0, _arc(0, 0, 92, 92, 0, 360, 18)), (0, _arc(0, 0, 50, 50, 0, 360, 12)), (0, [[-92, 0], [92, 0]]), (0, [[0, -92], [0, 92]]), (1, [[0, 0], _ray(0, 0, a, 0, 90)[1], _ray(0, 0, a + 22, 0, 90)[1], [0, 0]]),
            (2, _rect(8, 10, 50, 40)), (2, _arc(50, 40, 24, 24, 20, 160, 4))]


def _chain(k: int = 0) -> list:
    """Three links of a chain, the middle one scarlet, pulled tight on the second step."""
    d = (52, 60)[k % 2]
    return [part for x, role in ((-d, 0), (0, 2), (d, 0)) for part in _all([(role, _arc(0, 0, 42, 25, 0, 360, 10)), (role, _arc(0, 0, 27, 12, 0, 360, 7))], turn=(28, -28)[role == 2], dx=x)] + \
        [(1, [[s * 88, y], [s * 104, y * 1.5]]) for s in (-1, 1) for y in (-34, 34)]


def _lock(k: int = 0) -> list:
    """A padlock: 0 open, 1 shut."""
    up = (22, 0)[k % 2]
    return [(0, [[-60, -86], [-60, 10], [60, 10], [60, -86], [-60, -86]]), (1, [[-38, (10, 10)[k % 2] if k % 2 else 34], [-38, 44 + up], [-24, 74 + up], [0, 84 + up], [24, 74 + up], [38, 44 + up], [38, 10]]),
            (2, _arc(0, -28, 14, 14, -60, 240, 7)), (2, [[-6, -40], [-11, -66], [11, -66], [6, -40]])]


# the sheet's disguises, in the hooks: role 0 is always the paper itself

def _note(k: int = 0) -> list:
    """A bank note with the Eye for a portrait."""
    b = (0, 12)[k % 2]
    return [(0, [[-98, -46], [-98, 50], [-34, 50 + b], [34, 50 - b], [98, 50], [98, -46], [34, -46 - b], [-34, -46 + b], [-98, -46]]), (1, [[-46, 2], [-20, 28], [20, 28], [46, 2], [20, -24], [-20, -24], [-46, 2]]),
            (2, _arc(0, 2, 17, 18, 0, 360, 8)), (2, _arc(0, 2, 5, 5, 0, 360, 4)), *[(1, [[s * 82, y], [s * 66, y]]) for s in (-1, 1) for y in (34, -30)]]


def _dart(k: int = 0) -> list:
    """A paper plane: climbing, then diving."""
    plane = [(0, [[-88, 26], [94, 14], [-52, -14], [-88, 26]]), (0, [[-52, -14], [-40, -52], [94, 14]]), (0, [[-40, -52], [-22, -10]])]
    return _all(plane, turn=(20, -16)[k % 2], dx=8, dy=(6, 10)[k % 2]) + [(1, [[-100, y], [-70, y + (10, -8)[k % 2]]]) for y in ((-60, -82) if k % 2 == 0 else (72, 92))]


def _boat(k: int = 0) -> list:
    """A paper boat on a line of waves."""
    sea = [[-100 + 25 * i, -62 + (12 if (i + k) % 2 else -6)] for i in range(9)]
    return _all([(0, [[-92, 6], [-56, -46], [56, -46], [92, 6], [32, 6], [0, 80], [-32, 6], [-92, 6]]), (0, [[-32, 6], [32, 6]]), (0, [[0, 80], [0, 6]])], turn=(6, -6)[k % 2]) + [(2, sea), (1, [[p[0] * 0.6, p[1] - 26] for p in sea[1:8]])]


def _hat(k: int = 0) -> list:
    """The Eye in a folded paper hat."""
    return [(0, [[-86, 6], [(0, 8)[k % 2], 92], [86, 6], [-86, 6]]), (0, [[-86, 6], [-74, -16], [74, -16], [86, 6]]), (0, [[(0, 8)[k % 2], 92], [0, 6]]), (2, _arc(0, -34, 58, 56, 162, 378, 9)), *_pupil((-18, 18)[k % 2], -46, 19)]


def _lantern(k: int = 0) -> list:
    """A paper lantern, lit."""
    x = (-6, 6)[k % 2]
    return [(0, _arc(0, 0, 62, 54, 0, 360, 14)), (0, _arc(0, 0, 26, 54, 0, 360, 10)), (1, [[-24, 54], [-24, 66], [24, 66], [24, 54]]), (1, [[-24, -54], [-24, -66], [24, -66], [24, -54]]), (1, [[0, 66], [0, 98]]),
            (2, [[0, -66], [x, -98]]), (2, [[-9, -66], [x - 10, -94]]), (2, [[9, -66], [x + 10, -94]]), *[(1, _ray(0, 0, d, 76, 96)) for d in (20, 160, 200, 340)]]


def _pleats(k: int = 0) -> list:
    """A sheet folded into a fan."""
    a = (34, 12)[k % 2]
    n = 10
    rim = [_ray(0, -48, a + (180 - 2 * a) * i / n, 0, (118, 100)[i % 2])[1] for i in range(n + 1)]
    return [(0, rim), *[(0, [[0, -48], rim[i]]) for i in range(0, n + 1, 2)], (1, [[0, -48], rim[3]]), (1, [[0, -48], rim[7]]), (2, _arc(0, -57, 11, 11, 0, 360, 6))]


def _dolls(k: int = 0) -> list:
    """A row of dolls cut out of one sheet, holding hands; then all of them dancing."""
    out = []
    for i, x in enumerate((-66, 0, 66)):
        y, hand = (0, 14 if i % 2 else -6)[k % 2], (18, 30 if i % 2 else 8)[k % 2]
        out += [(0, _arc(x, 56 + y, 16, 17, -90, 270, 6)), (0, [[x - 33, 18 if k % 2 == 0 else 48 - hand], [x, 30 + y], [x + 33, 18 if k % 2 == 0 else 48 - hand]]), (0, [[x, 39 + y], [x - 25, -34 + y], [x + 25, -34 + y], [x, 39 + y]]),
                *[(0, [[x + t * 9, -34 + y], [x + t * (9, 18)[k % 2], -76 + y]]) for t in (-1, 1)]]
    return out + [(1, [[-104, -90], [104, -90]])]


def _crane(k: int = 0) -> list:
    """A folded crane beating its wings."""
    w = (90, 40)[k % 2]
    return [(0, [[-26, -16], [-54, w], [6, 10], [42, w + 4], [36, -12]]), (0, [[-26, -16], [-74, 34], [-100, 18], [-70, 22]]), (0, [[36, -12], [98, 42], [30, -26]]), (0, [[-26, -16], [4, -62], [36, -12], [-26, -16]]), (1, [[6, 10], [4, -62]]),
            *[(2, [[x, y], [x + 26, y]]) for x, y in ((-92, -40), (-70, -66), (52, -58))]]


def _tiara(k: int = 0) -> list:
    """A paper crown out of a cracker."""
    j = (0, 10)[k % 2]
    return [(0, [[-82, -54], [-94, 34 + j], [-48, -4], [-26, 58 - j], [0, 6], [26, 58 - j], [48, -4], [94, 34 + j], [82, -54], [-82, -54]]), (1, [[-84, -32], [84, -32]]),
            *[(2, [[x, y - 11], [x - 9, y], [x, y + 11], [x + 9, y], [x, y - 11]]) for x, y in ((-94, 50 + j), (-26, 74 - j), (26, 74 - j), (94, 50 + j))]]


def _squadron(k: int = 0) -> list:
    """Four paper planes in formation."""
    one = [(0, [[-88, 26], [94, 14], [-52, -14], [-88, 26]]), (1, [[-52, -14], [-40, -52], [94, 14]])]
    return [(r + i % 3 if r == 0 else r, s) for i, (x, y) in enumerate(((54, 46), (-6, 4), (-58, -44), (-62, 62))) for r, s in _all(one, scale=0.46, turn=(14, -6)[k % 2], dx=x, dy=y + (0, 6 if i % 2 else -6)[k % 2])]


# the verses: role 2 is where the sheet is

def _bundle(k: int = 0) -> list:
    """Bank notes in a pile, and a taller pile."""
    h = (-26, 34)[k % 2]
    top = [[-92, h], [-22, h + 34], [92, h + 14], [22, h - 24], [-92, h]]
    out = [(0, top), (0, [[-92, h], [-92, -58], [22, -84], [92, -46], [92, h + 14]]), (0, [[22, h - 24], [22, -84]]), (1, _arc(0, h + 5, 24, 11, 0, 360, 8))]
    out += [(1, [[-92, y], [22, y - 25], [92, y + 13]]) for y in ((-42,) if k % 2 == 0 else (-34, -10, 14))]
    return out + [(2, [[-48, h + 21], [-34 + 20, h - 16], [-14, -76]])]


def _baker(k: int = 0) -> list:
    """A baker's hat over a loaf; steam on the second step."""
    loaf = [(0, [[-84, -88], [-94, -54], [-66, -28], [66, -28], [94, -54], [84, -88], [-84, -88]]), *[(2 if x == 0 else 0, [[x - 10, -36], [x + 8, -62]]) for x in (-44, 0, 44)]]
    hat = [(1, [[-42, 6], [-42, 34], [-72, 50], [-56, 84], [-18, 80], [6, 98], [40, 86], [66, 70], [66, 44], [42, 34], [42, 6], [-42, 6]]), (1, [[-42, 20], [42, 20]])]
    return loaf + _all(hat, turn=(0, 8)[k % 2]) + ([(1, [[s * 84, -18], [s * 76, -4], [s * 88, 10], [s * 80, 24]]) for s in (-1, 1)] if k % 2 else [])


def _binoculars(k: int = 0) -> list:
    """An island as seen through a pair of binoculars; on the second step they have moved along it."""
    x = (-34, 26)[k % 2]
    mask = _arc(-46, 0, 58, 66, 38, 322, 12) + _arc(46, 0, 58, 66, 218, 502, 12)
    return [(0, mask), (1, [[-92, -26], [-60, -20], [-20, -28], [20, -20], [60, -28], [92, -22]]), (1, _arc(x, -24, 34, 13, 180, 0, 5)), (1, [[x, -12], [x + 6, 12], [x + 2, 28]]),
            *[(1, [[x + 2, 28], [x + a, 28 + b], [x + c, 28 + d]]) for a, b, c, d in ((-16, 14, -32, 4), (18, 14, 32, 2))], (2, _arc(-x * 1.4, 26, 14, 14, 0, 360, 8))]


def _ticket(k: int = 0) -> list:
    """A ticket for tonight, then torn."""
    d = (0, 9)[k % 2]
    star = [_ray(-26, 0, 90 + 36 * i, 0, (30, 13)[i % 2])[1] for i in range(11)]
    left = [(0, [[42 - d, 44], [-94, 44], [-94, 14], [-82, 0], [-94, -14], [-94, -44], [42 - d, -44]]), (2, star)]
    right = [(0, [[52 + d, 44], [94, 44], [94, 14], [82, 0], [94, -14], [94, -44], [52 + d, -44]]), *[(1, [[62 + d, y], [78 + d, y]]) for y in (24, 0, -24)]]
    return _all(left, turn=2 * d / 3) + _all(right, turn=-2 * d) + [(1, [[47, y], [47, y - 14]]) for y in ((40, 14, -14) if not k % 2 else ())]


def _dome(k: int = 0) -> list:
    """A waiter's silver dome on its tray; then it is lifted, and there is the bill."""
    lid = [(0, _arc(0, 0, 70, 66, 180, 0, 10)), (0, [[-78, 0], [78, 0]]), (0, _arc(0, 74, 9, 8, 0, 360, 6)), (1, _arc(0, 0, 52, 48, 160, 110, 3))]
    tray = [(0, [[-98, -38], [-82, -52], [82, -52], [98, -38], [-98, -38]])]
    if k % 2:
        return tray + _all(lid, turn=24, dx=-14, dy=34) + [(2, [[-22, -38], [-26, 10], [34, 12], [30, -38]]), *[(2, [[-12, y], [20, y + 1]]) for y in (-4, -18)], *[(1, _ray(6, -20, d, 60, 80)) for d in (0, 24)]]
    return tray + _all(lid, dy=-36) + [(1, _ray(0, -20, d, 90, 108)) for d in (35, 60, 120, 145)]


def _weight(k: int = 0) -> list:
    """An iron weight, and the sheet it is sitting on; the floor gives way on the second step."""
    y = (6, -8)[k % 2]
    return [(0, [[-40, 34 + y], [-72, -60 + y], [72, -60 + y], [40, 34 + y], [-40, 34 + y]]), (0, _arc(0, 54 + y, 26, 24, -52, 232, 9)), (1, [[-24, 8 + y], [24, 8 + y]]), (1, [[-32, -22 + y], [32, -22 + y]]), (2, [[-72, -64 + y], [-98, -58 + y], [-90, -74 + y], [94, -74 + y], [100, -60 + y], [72, -64 + y]]),
            *([(1, [[s * 24, -84], [s * 38, -92], [s * 56, -84], [s * 84, -98]]) for s in (-1, 1)] if k % 2 else [(1, [[-104, -84], [104, -84]])])]


def _signpost(k: int = 0) -> list:
    """A signpost: three ways to go, and the scarlet one points up and away."""
    t = (18, 30)[k % 2]
    arm = [[-8, -13], [-8, 13], [62, 13], [80, 0], [62, -13], [-8, -13]]
    return [(1, [[-5, -96], [-5, 80], [5, 80], [5, -96]]), *_all([(2, arm)], turn=t, dy=56), *_all([(0, [[-p[0], p[1]] for p in arm])], turn=(6, -4)[k % 2], dy=22), *_all([(0, arm)], turn=(-8, 0)[k % 2], dy=-14), (1, [[-46, -96], [46, -96]])]


def _piggy(k: int = 0) -> list:
    """A piggy bank, and something scarlet going in at the slot."""
    y = (76, 58)[k % 2]
    return [(0, _arc(-4, -10, 70, 50, 0, 360, 14)), (0, [[54, 20], [70, 24], [86, 8], [86, -14], [62, -26]]), (1, [[78, 8], [78, -6]]), (0, [[22, 34], [36, 60], [50, 26]]), *[(0, [[x, -52], [x, -80], [x + 18, -80], [x + 18, -54]]) for x in (-46, 14)],
            (1, _arc(42, 8, 5, 5, 0, 360, 4)), (0, [[-74, -2], [-92, 6], [-86, 20], [-78, 8], [-98, -6]]), (1, [[-28, 40], [4, 40]]), (2, [[-28, y - 22], [-30, y + 10], [4, y + 12], [4, y - 22]])]


def _kiosk(k: int = 0) -> list:
    """A telephone box, and an eye at one of its panes."""
    out = [(2, [[-44, -92], [-44, 66], [44, 66], [44, -92], [-44, -92]]), (2, [[-48, 66], [-40, 80], [0, 92], [40, 80], [48, 66]]), (2, _rect(32, 68, 0, -18)), (0, [[-30, 58], [30, 58]]), (2, [[0, 14], [0, -86]]), (2, [[-32, 16], [32, 16]]), (2, [[-32, -18], [32, -18]]), (2, [[-32, -52], [32, -52]]), (0, [[-60, -92], [60, -92]])]
    x = (-16, 16)[k % 2]
    return out + [(0, _arc(x, 33, 13, 10, 0, 360, 8)), (1, _arc(x, 33, 4, 4, 0, 360, 4))]


def _jumbo(k: int = 0) -> list:
    """A jumbo jet: on the runway, then climbing."""
    plane = [(0, [[-90, 14], [-98, 52], [-82, 52], [-58, 20], [20, 20], [38, 34], [66, 32], [92, 6], [84, -10], [-62, -14], [-90, 14]]), (2, [[-90, 26], [-74, 42]]), (0, [[-6, -4], [-46, -46], [-28, -46], [26, -6]]), (0, _arc(-4, -34, 12, 7, 0, 360, 6)), (1, [[46, 24], [62, 23]]),
             *[(1, [[x, 6], [x + 12, 6]]) for x in (-50, -26, 26, 50)]]
    return _all(plane, turn=(3, 20)[k % 2], dy=(-4, 12)[k % 2]) + ([(1, [[-100, -64], [100, -64]]), (1, [[-60, -78], [-20, -78]]), (1, [[20, -78], [60, -78]])] if k % 2 == 0 else [(1, _arc(x, -72, 26, 13, 180, 0, 4)) for x in (-62, -24, 48)])


def _coins(k: int = 0) -> list:
    """Three coins of three countries, one more with each step."""
    k %= 3
    sign = ([(1, [[16, 20], [0, 28], [-16, 18], [-12, 4], [12, -4], [16, -18], [0, -28], [-16, -20]]), (1, [[0, 38], [0, -38]])],
            [(1, _arc(6, 0, 24, 28, 50, 310, 7)), (1, [[-28, 6], [8, 6]]), (1, [[-28, -7], [6, -7]])],
            [(1, [[-20, 28], [0, 2], [20, 28]]), (1, [[0, 2], [0, -30]]), (1, [[-16, -2], [16, -2]]), (1, [[-16, -14], [16, -14]])])
    if k == 0:
        return _all(sign[0], scale=1.9) + [(2, _arc(0, 0, 90, 90, 0, 360, 16))]
    spots = ((-50, -14, 0.98), (52, 18, 0.98)) if k == 1 else ((-60, -34, 0.8), (0, 42, 0.8), (62, -34, 0.8))
    return [part for i, (x, y, s) in enumerate(spots) for part in _all(sign[i] + [(2 if i == k else 0, _arc(0, 0, 48, 48, 0, 360, 11))], scale=s, dx=x, dy=y)]


def _toss(k: int = 0) -> list:
    """A coin going up and over, end over end."""
    out = [(1, _arc(0, -70, 78, 138, 172, 8, 6))]
    for i, (x, y, w, h, t) in enumerate(((-76, -48, 24, 24, 0), (-46, 40, 27, 11, 40), (0, 76, 28, 5, 0), (48, 38, 27, 12, -40), (76, -50, 24, 24, 0))):
        out += _all([(2 if i == (1, 3)[k % 2] else 0, _arc(0, 0, w, h, 0, 360, 7))], turn=t, dx=x, dy=y)
    return out


def _pancake(k: int = 0) -> list:
    """A pancake tossed out of a pan, and higher."""
    y, t = ((34, 14), (62, -24))[k % 2]
    cake = _all([(2, _arc(0, 6, 46, 14, 0, 360, 12)), (2, _arc(0, -2, 46, 14, 180, 360, 6))], turn=t, dx=-22, dy=y)
    return [(0, [[-78, -44], [-66, -72], [22, -72], [34, -44], [-78, -44]]), (0, [[32, -50], [98, -30], [98, -40], [30, -60]])] + cake + [(1, _arc(-22, -30, 72, 74, a, a + 34, 3)) for a in (20, 126)] + [(1, [[x, -30], [x, -14]]) for x in (-44, -22, 0)]


def _pickaxe(k: int = 0) -> list:
    """A miner's helmet with its lamp on, and a pickaxe that comes down on the second step."""
    helmet = [(0, _arc(0, 0, 50, 48, 180, 0, 8)), (0, [[-68, 0], [68, 0]]), (0, [[-10, 47], [-8, 0]]), (2, _arc(22, 24, 12, 12, 0, 360, 7)), *[(1, _ray(22, 24, d, 22, 44)) for d in (-14, 14, 42)]]
    pick = [(1, [[-5, -84], [-5, 52], [5, 52], [5, -84], [-5, -84]]), (0, [[-62, 34], [-30, 58], [0, 64], [30, 58], [62, 34], [30, 46], [0, 50], [-30, 46], [-62, 34]])]
    return _all(helmet, scale=0.8, dx=-48, dy=-62) + _all(pick, scale=0.94, turn=(-34, -78)[k % 2], dx=(38, 30)[k % 2], dy=(14, 18)[k % 2])


def _checklist(k: int = 0) -> list:
    """A clipboard: two things ticked off, then the last."""
    out = [(0, _rect(62, 82, 0, -10)), (0, [[-24, 72], [-24, 88], [24, 88], [24, 72]])]
    for i, y in enumerate((42, 0, -44)):
        out += [(1, [[-8, y], [44, y]]), *([(2 if i == 2 else 1, [[-46, y + 2], [-36, y - 10], [-18, y + 16]])] if i < 2 + k % 2 else [(1, _rect(10, 10, -34, y))])]
    return out


def _hillhouse(k: int = 0) -> list:
    """A house on a hill, the sun beside it; then the same view on a folded holiday leaflet."""
    view = [(0, [[-100, -70], [-56, -30], [-16, -10], [40, -10], [72, -34], [100, -70]]), (1, [[-16, -10], [-16, 30], [40, 30], [40, -10]]), (1, [[-26, 30], [12, 62], [50, 30], [-26, 30]]), (1, [[4, -10], [4, 12], [18, 12], [18, -10]]), (0, [[12, -10], [-6, -34], [16, -52], [0, -72]]),
            (2, _arc(-64, 52, 18, 18, 0, 360, 9)), *[(2, _ray(-64, 52, d, 25, 35)) for d in (0, 90, 180, 270)]]
    if k % 2 == 0:
        return view
    folds = [(0, [[-98, -74], [-98, 74], [-34, 90], [32, 74], [98, 90], [98, -58], [32, -74], [-34, -58], [-98, -74]]), (0, [[-34, 90], [-34, -58]]), (0, [[32, 74], [32, -74]])]
    return folds + _all(view[:4] + view[5:], scale=0.66, dy=4)


def _bulb(k: int = 0) -> list:
    """A light bulb coming on."""
    a, b = ((78, 90), (78, 106))[k % 2]
    return [(0, [[-20, -44], [-24, -20], [-50, 8], [-54, 40], [-34, 72], [0, 84], [34, 72], [54, 40], [50, 8], [24, -20], [20, -44], [-20, -44]]), (2, [[-10, -44], [-16, 20], [-6, 34], [0, 18], [6, 34], [16, 20], [10, -44]]), (1, [[-20, -58], [20, -58]]), (1, [[-18, -72], [18, -72]]), (1, [[-10, -86], [10, -86]]),
            *[(1, _ray(0, 30, d, a, b)) for d in (0, 35, 145, 180, 215, 325)]]


def _dice(k: int = 0) -> list:
    """A pair of dice, thrown, and thrown again."""
    def die(turn, dx, dy, pips):
        spots = [(1 if dx < 0 else 2, [[x - 5, y - 4], [x, y + 6], [x + 5, y - 4], [x - 5, y - 4]]) for x, y in pips]
        return _all([(0, _rect(38, 38)), *spots], turn=turn, dx=dx, dy=dy)
    five, two = ((-20, 20), (20, 20), (0, 0), (-20, -20), (20, -20)), ((-18, 18), (18, -18))
    return (die(16, -48, -22, five) + die(-24, 48, 26, two) if k % 2 == 0 else die(-30, -44, 28, two) + die(12, 50, -26, five)) + [(1, _arc(0, -10, 100, 84, a, a + 30, 3)) for a in ((100, 290) if k % 2 == 0 else (60, 235))]


def _trainer(k: int = 0) -> list:
    """A plain old gym shoe; on the second step its sole is coming off."""
    upper = [(0, [[-86, 50], [-92, -22], [88, -22], [92, 0], [64, 14], [22, 24], [-8, 58], [-26, 62], [-34, 44], [-62, 38], [-86, 50]]), *[(1, [[x, y], [x + 16, y + 13]]) for x, y in ((-6, 32), (10, 18), (28, 8))], (2, [[-88, 30], [-70, 28], [-74, -22]])]
    if k % 2:
        return _all(upper, turn=6, dy=6) + [(0, [[-96, -30], [-20, -34], [40, -52], [96, -66], [90, -50], [44, -36]]), (1, [[74, -26], [80, -38]]), (1, [[58, -26], [62, -38]])]
    return upper + [(0, [[-92, -26], [-92, -44], [90, -44], [92, -26]])] + [(1, [[-60, -35], [60, -35]])]


def _pram(k: int = 0) -> list:
    """An old pram with the Eye in it, very small, already in a hat."""
    w = [(0, _arc(x, -66, 24, 24, 0, 360, 9)) for x in (-42, 44)] + [(1, _ray(x, -66, (20, 65)[k % 2], -24, 24)) for x in (-42, 44)]
    return w + [(0, [[-76, 10], [-60, -30], [-30, -42], [36, -42], [64, -28], [76, 10], [-76, 10]]), (0, [[-76, 10], [-74, 46], [-50, 74], [-10, 82], [-6, 10]]), (1, [[-6, 10], [-50, 74]]), (0, [[76, 10], [100, 38]]),
                (1, _arc(30, 26, 19, 18, -50, 230, 8)), (1, _arc((24, 36)[k % 2], 26, 6, 6, 0, 360, 5)), (2, [[6, 42], [54, 42]]), (2, [[16, 42], [18, 58], [42, 58], [44, 42]])]


def _press(k: int = 0) -> list:
    """A printing press rolling out a sheet with the letter all over it."""
    n = 1 + k % 2 * 1
    ps = [(2, [[x, y - 13], [x, y + 13], [x + 13, y + 13], [x + 15, y + 1], [x, y - 1]]) for x, y in ((8, -46), (44, -46), (76, -46))[:1 + 2 * n]]
    return [(0, _arc(-46, 42, 32, 32, 0, 360, 11)), (0, _arc(-46, -28, 32, 32, 0, 360, 11)), (1, _ray(-46, 42, (30, 80)[k % 2], -32, 32)), (1, _ray(-46, -28, (110, 60)[k % 2], -32, 32)), (0, [[-92, 86], [-92, -84], [-80, -84]]), (0, [[-92, 86], [0, 86], [0, 70]]),
            (1, [[-46, 6], [-10, 6], [0, -16], [100, -20]]), (1, [[0, -74], [100, -76]])] + ps


def _fizz(k: int = 0) -> list:
    """A plain glass bottle of something fizzy, tipped, then going off."""
    bottle = [(0, [[-26, -84], [-28, -16], [-20, 8], [-10, 28], [-9, 58], [9, 58], [10, 28], [20, 8], [28, -16], [26, -84], [-26, -84]]), (1, [[-27, -12], [27, -12]]), *[(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((-10, -34), (10, -50), (-6, -66))]]
    spray = [(2, [[-10, 62], [-14, 74], [10, 78], [10, 64]])] if k % 2 == 0 else [(2, [[-12, 88], [-8, 98], [14, 94], [12, 84], [-12, 88]]), *[(1, _ray(0, 58, d, 8, 34)) for d in (40, 65, 115, 140)]]
    return _all(bottle + spray, turn=(-14, 10)[k % 2])


def _mansion(k: int = 0) -> list:
    """A big house with columns; its lights come on."""
    out = [(0, [[-96, -64], [-96, 26], [96, 26], [96, -64], [-96, -64]]), (0, [[-44, 26], [0, 66], [44, 26]]), *[(1, [[x, 26], [x, -64]]) for x in (-38, -20, 20, 38)], (2, [[-10, -64], [-10, -22], [10, -22], [10, -64]]), (0, [[-56, -64], [-64, -80], [64, -80], [56, -64]]),
           *[(1, _rect(10, 14, x, -14)) for x in (-68, 68)], (0, [[-96, 26], [-82, 48], [-28, 48]]), (0, [[96, 26], [82, 48], [28, 48]])]
    return out + ([(1, _ray(0, 10, d, 100, 112)) for d in (30, 60, 90, 120, 150)] if k % 2 else [])


def _offroad(k: int = 0) -> list:
    """A big square car on big wheels; on the second step a lamp is going round on its roof."""
    out = [(0, [[-94, -40], [-94, 8], [-78, 10], [-70, 56], [28, 56], [48, 14], [90, 8], [94, -40], [-94, -40]]), (1, [[-62, 14], [-56, 44], [-20, 44], [-20, 14], [-62, 14]]), (1, [[-8, 14], [-8, 44], [20, 44], [36, 14], [-8, 14]]), *[(0, _arc(x, -44, 25, 25, 0, 360, 9)) for x in (-54, 54)], (1, [[82, -8], [92, -8]])]
    return out + ([(2, [[-34, 56], [-30, 72], [-10, 72], [-6, 56]]), *[(2, _ray(-20, 64, d, 22, 40)) for d in (20, 55, 90, 125, 160)]] if k % 2 else [(2, _arc(-54, -44, 9, 9, 0, 360, 5))])


def _deed(k: int = 0) -> list:
    """A certificate with a scarlet seal, all in order."""
    out = [(0, [[-86, -54], [-86, 62], [86, 62], [86, -54], [-86, -54]]), (0, _rect(74, 46, 0, 4)), (1, [[-36, 34], [36, 34]]), (1, [[-54, 12], [54, 12]]), (1, [[-54, -8], [10, -8]]), (2, _arc(46, -34, 21, 21, 0, 360, 9)), (2, [[36, -52], [28, -88], [44, -78], [54, -92], [58, -52]])]
    return out + [(1, [[36, -34], [44, -44], [58, -24]])] if k % 2 else out


def _gaze(k: int = 0) -> list:
    """One eye, very close: 0 wide, the sheet reflected in it, 1 narrowed, 2 looking away, 3 shut."""
    k %= 4
    if k == 3:
        return [(0, _arc(0, 24, 98, 54, 190, 350, 10)), *[(0, _ray(0, 40, d, 82, 108)) for d in (222, 246, 270, 294, 318)], (1, _arc(0, 34, 70, 34, 150, 30, 6))]
    h, x = ((56, 0), (26, 0), (50, 34))[k]
    rim = [[-100, 0], [-66, h * 0.7], [-24, h], [24, h], [66, h * 0.7], [100, 0], [66, -h * 0.7], [24, -h], [-24, -h], [-66, -h * 0.7], [-100, 0]]
    r = min(40, h * 0.92)
    out = [(0, rim), (1, _arc(x, 0, 40, r, 0, 360, 12)), (0, _arc(0, h * 0.5, 104, 50, 150, 30, 7)), *[(0, _ray(0, h * 0.2, d, 66 + h * 0.4, 86 + h * 0.4)) for d in (60, 90, 120)]]
    return out + [(2, [[x - 11, -13], [x - 11, 13], [x + 11, 13], [x + 11, -13], [x - 11, -13]])]


MINE = {"agent_eye": (_agent, 8, {11: 140}, "an eye in a hat, on two legs, in one disguise after another", 3, {"face", "playful", "story"}),
        "eye_beacon": (_beacon_eye, 3, {11: 110}, "a lighthouse with an eye for a lamp", 2, {"story"}),
        "loose_sheet": (_sheet, 3, {8: 165}, "a sheet of paper on the loose", 3, {"story", "playful"}),
        "odd_pawn_out": (_pawns, 2, {11: 150}, "four playing pieces, one of them scarlet", 2, {"playful"}),
        "toppling_dominoes": (_dominoes, 2, {11: 150}, "a line of dominoes going over", 3, {"playful"}),
        "pay_packet": (_wages, 2, {8: 170}, "a pay packet with a note coming out", 2, {"story"}),
        "roulette_top": (_wheel, 2, {6: 170}, "a roulette wheel and its ball", 4, {"playful", "party"}),
        "glove_in_a_box": (_jack, 2, {11: 160}, "a boxing glove on a spring", 4, {"playful"}),
        "slammed_dustbin": (_bin, 2, {11: 160}, "a ball of paper into a dustbin", 3, {"playful"}),
        "eye_on_a_swing": (_swing, 2, {11: 130}, "an eye in a hat on a swing", 3, {"playful"}),
        "crossed_stage_mics": (_mics, 2, {8: 175}, "two microphones crossed", 4, {"music"}),
        "jumping_dial_phone": (_dial, 2, {11: 170}, "a telephone ringing off its hook", 3, {"playful"}),
        "aerial_phone": (_brick, 2, {8: 165}, "an old phone with an aerial", 2, {"story"}),
        "radar_find": (_radar, 2, {6: 160}, "a radar screen that finds something", 3, {"story"}),
        "scarlet_link": (_chain, 2, {11: 150}, "three links of a chain", 2, {"story"}),
        "spied_padlock": (_lock, 2, {8: 165}, "a padlock, open and shut", 2, {"story"}),
        "portrait_note": (_note, 2, {11: 160}, "a bank note with an eye on it", 2, {"story"}),
        "paper_dart": (_dart, 2, {11: 140}, "a paper plane", 3, {"playful", "travel"}),
        "folded_boat": (_boat, 2, {11: 150}, "a paper boat on the waves", 2, {"playful"}),
        "folded_hat_eye": (_hat, 2, {8: 160}, "an eye in a folded paper hat", 3, {"playful", "party"}),
        "tasselled_lantern": (_lantern, 2, {8: 170}, "a paper lantern", 3, {"party"}),
        "pleated_sheet": (_pleats, 2, {11: 160}, "a sheet folded into a fan", 3, {"fashion"}),
        "cut_out_dolls": (_dolls, 2, {11: 160}, "a row of paper dolls", 4, {"playful", "dance"}),
        "folded_crane": (_crane, 2, {8: 175}, "a folded paper crane", 4, {"animal"}),
        "cracker_crown": (_tiara, 2, {8: 180}, "a paper crown", 4, {"party"}),
        "dart_squadron": (_squadron, 2, {11: 170}, "four paper planes in formation", 4, {"playful", "travel"}),
        "note_pile": (_bundle, 2, {8: 165}, "a pile of bank notes, growing", 2, {"story"}),
        "bakers_loaf": (_baker, 2, {11: 140}, "a baker's hat and a loaf", 2, {"food"}),
        "spied_island": (_binoculars, 2, {11: 120}, "an island in a pair of binoculars", 2, {"travel", "island"}),
        "torn_ticket": (_ticket, 2, {8: 165}, "a ticket, then torn", 2, {"party"}),
        "lifted_dome": (_dome, 2, {11: 140}, "a waiter's dome, lifted off the bill", 3, {"food"}),
        "sheet_under_weight": (_weight, 2, {11: 130}, "an iron weight on a sheet of paper", 3, {"story"}),
        "three_way_post": (_signpost, 2, {8: 160}, "a signpost with three arms", 2, {"travel"}),
        "slot_piggy": (_piggy, 2, {11: 150}, "a piggy bank and what goes in", 3, {"animal", "playful"}),
        "watched_kiosk": (_kiosk, 2, {8: 165}, "a telephone box with an eye in it", 2, {"travel"}),
        "climbing_jumbo": (_jumbo, 2, {11: 130}, "a jumbo jet taking off", 4, {"travel"}),
        "three_currencies": (_coins, 3, {11: 130}, "coins of three countries", 3, {"travel"}),
        "coin_over": (_toss, 2, {8: 170}, "a coin going up and over", 3, {"playful"}),
        "tossed_pancake": (_pancake, 2, {11: 160}, "a pancake tossed from a pan", 3, {"food", "playful"}),
        "helmet_and_pick": (_pickaxe, 2, {11: 150}, "a miner's helmet and a pickaxe", 3, {"story"}),
        "last_tick": (_checklist, 2, {8: 160}, "a clipboard with everything ticked", 2, {"story"}),
        "leaflet_house": (_hillhouse, 2, {11: 120}, "a house on a hill, then on a leaflet", 2, {"story", "travel"}),
        "waking_bulb": (_bulb, 2, {8: 165}, "a light bulb coming on", 3, {"story"}),
        "thrown_dice": (_dice, 2, {6: 160}, "a pair of dice, thrown", 4, {"playful", "party"}),
        "old_gym_shoe": (_trainer, 2, {11: 150}, "a plain old gym shoe", 2, {"story"}),
        "eye_in_a_pram": (_pram, 2, {11: 140}, "an old pram, an eye in it", 2, {"playful"}),
        "letter_press": (_press, 2, {11: 130}, "a press printing a letter", 3, {"story"}),
        "popping_fizz": (_fizz, 2, {8: 170}, "a plain fizzy bottle", 3, {"food", "party"}),
        "columned_house": (_mansion, 2, {8: 160}, "a big house with columns", 2, {"story"}),
        "square_offroader": (_offroad, 2, {11: 150}, "a big square car, a lamp on its roof", 3, {"travel"}),
        "sealed_deed": (_deed, 2, {8: 160}, "a certificate with a seal", 2, {"story"}),
        "close_gaze": (_gaze, 4, {11: 140}, "one eye, very close: wide, narrowed, aside, shut", 3, {"face"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural through a lens; the six ways the letter is found and the seven ways the title is seen ----------------------------

def lensed(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, swell: float = 0.5) -> list[list[int]]:
    """A word swollen in the middle, as a lens would show it, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            strokes = [[((p[0] - mid) * k + x, p[1] * (1 - swell / 2 + swell * math.cos(math.pi * (p[0] - mid) * k / (2 * width))) + y) for p in s] for s in g]
            out += art.to_points(strokes, art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _pee(x: float = 0, y: float = 0, s: float = 1.0) -> list:
    """The letter, cut out like a sign: its outline and its hole."""
    rim = [(-46, -90), (-46, 90), (18, 90), (54, 74), (66, 40), (54, 4), (18, -14), (-10, -14), (-10, -90), (-46, -90)]
    eye = [(-10, 18), (-10, 58), (14, 58), (28, 50), (32, 38), (28, 26), (14, 18), (-10, 18)]
    return [[[x + s * a, y + s * b] for a, b in ring] for ring in (rim, eye)]


def the_letter(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The letter, found another way each time: (points, motion, how)."""
    k %= 6
    if k == 0:          # one of a row, under the lens
        out = _lines(_pee(0, 20, 1.15), "red") + _lines([_arc(0, 20, 160, 160, 0, 360, 14), [[113, -93], [240, -250]]], "white")
        return out + lensed("N", ("cyan",), 110, 40, 8, -272, 20, 0) + lensed("Q", ("cyan",), 110, 46, 18, 274, 20, 0), {11: 120}, "one of a row, under the lens"
    if k == 1:          # on a toy brick
        brick = [_rect(150, 150, -40, -50), [[-190, 100], [-110, 200], [190, 200], [110, 100]], [[190, 200], [190, -100], [110, -200]]]
        return _lines(_pee(-46, -50, 1.25), "red") + _lines(brick, "white") + _lines([[[-60, 118], [-20, 180], [40, 180]], [[134, -90], [170, -40], [170, 60]]], "cyan"), {11: 125}, "on a toy brick"
    if k == 2:          # on an optician's chart
        out = _lines([_rect(210, 316)], "white") + lensed("E", ("cyan",), 150, 62, 9, 0, 200, 0) + _lines(_pee(80, 0, 0.9), "red") + lensed("F", ("cyan",), 120, 52, 8, -90, 0, 0)
        return out + _lines([[[x, -200], [x, -150], [x + 40, -150], [x + 40, -200]] for x in (-150, -50, 50)] + [[[x, -262], [x + 30, -262]] for x in (-150, -80, -10, 60, 120)], "cyan"), {11: 115}, "on an optician's chart"
    if k == 3:          # at the end of a spyglass
        rings = [_arc(0, 0, r, r, 0, 360, n) for r, n in ((325, 20), (245, 16))]
        return _lines(_pee(-10, 0, 1.9), "red") + _lines(rings[:1], "white") + _lines(rings[1:], "cyan"), {11: 130}, "at the end of a spyglass"
    if k == 4:          # the peak: as big as the wall
        rim, eye = _pee(-60, 0, 3.1)
        rays = [(_ray(40, 100, d, 250, 330), c) for d, c in ((62, "yellow"), (36, "green"), (8, "purple"), (-24, "yellow"), (-48, "green"))]
        return _lines([rim], "red") + _lines([eye], "cyan") + [p for s, c in rays for p in _lines([[[max(-335, min(335, a)), max(-335, min(335, b))] for a, b in s]], c)], {11: 135}, "as big as the wall"
    return [p for s, c in ((3.3, "purple"), (2.4, "cyan"), (1.6, "yellow"), (0.85, "red")) for p in _lines([_pee(-18, 0, s)[0]], c)], {11: 150}, "one inside another, every one its own colour"


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, seen through something else each time: (points, motion, how)."""
    k %= 7
    if k == 0:          # a pair of binoculars
        mask = _arc(-150, 0, 184, 210, 36, 324, 12) + _arc(150, 0, 184, 210, 216, 504, 12)
        return lensed(WORD, ("red",), 150, 235, room - 26) + _lines([mask], "white"), {11: 120}, "in a pair of binoculars"
    if k == 1:          # between two eyelids
        lids = [_arc(0, -150, 400, 390, 146, 34, 8), _arc(0, 150, 400, 390, 214, 326, 8)]
        return lensed(WORD, ("white",), 170, 216, room - 26, swell=0.7) + _lines(lids, "red") + _lines([_ray(0, -150, d, 400, 460) for d in (72, 90, 108)], "cyan"), {11: 130}, "between two eyelids"
    if k == 2:          # through a blind, two slats parted
        slats = [[[-335, y], [335, y]] for y in (300, 235, -235, -300)] + [[[-335, 170], [-120, 176], [0, 200], [120, 176], [335, 170]], [[-335, -170], [-120, -176], [0, -200], [120, -176], [335, -170]]]
        return lensed(WORD, ("red",), 150, 300, room - 20) + _lines(slats, "cyan"), {11: 115}, "through a blind"
    if k == 3:          # in the light of a torch
        torch = [[[-335, -36], [-240, -36], [-205, -70], [-205, 70], [-240, 36], [-335, 36]]]
        return lensed(WORD, ("red",), 150, 214, room - 12, 104, 0, 0.2) + _lines(torch, "white") + _lines([[[-190, 70], [335, 250]], [[-190, -70], [335, -250]]], "cyan"), {11: 125}, "in the light of a torch"
    if k == 4:          # the peak: every colour, brows and rays
        rays = [([[330 * math.cos(math.radians(d)), 330 * math.sin(math.radians(d))], [225 * math.cos(math.radians(d)), 225 * math.sin(math.radians(d))]], c) for d, c in
                ((45, "yellow"), (75, "green"), (105, "blue"), (135, "purple"), (225, "red"), (255, "cyan"), (285, "yellow"), (315, "green"))]
        return lensed(WORD, SIX, 220, 326, room - 16) + [p for s, c in rays for p in _lines([s], c)], {11: 130}, "in every colour, the light all round it"
    if k == 5:          # over a pair of eyes
        eyes = [p for s, c in ((-1, "cyan"), (1, "yellow")) for p in _lines([[[s * 170 + a, -130 + b] for a, b in ((-130, 0), (-50, 62), (50, 62), (130, 0), (50, -62), (-50, -62), (-130, 0))]], c)]
        return lensed(WORD, SIX, 160, 300, room - 34, 0, 130) + eyes + _lines([_arc(s * 170 + 24, -130, 36, 38, 0, 360, 7) for s in (-1, 1)], "red"), {11: 140}, "over a pair of eyes"
    return lensed(WORD, ("white",), 170, 212, room - 20, -40, 40) + _lines([_arc(-40, 40, 270, 270, 0, 360, 17), [[151, -151], [300, -300]]], "cyan"), {11: 110}, "in the lens"


def the_word(k: int, word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """The word WORDS lets through, on three kinds of sheet."""
    k %= 3
    if k == 0:
        return lensed(word, ("red",), 140, 262, room - 10) + _lines([[[-320, -140], [-320, 140], [250, 140], [320, 80], [320, -140], [-320, -140]], [[250, 140], [250, 80], [320, 80]]], "white"), {11: 125}, "its word, on a sheet"
    if k == 1:
        return lensed(word, ("white",), 140, 262, room - 12, swell=0.2) + _lines([[[-330, -130], [-270, 0], [-330, 130], [330, 130], [270, 0], [330, -130], [-330, -130]]], "red"), {11: 160}, "its word, on a streamer"
    return lensed(word, SIX, 220, 322, room), {11: 140}, "its word, in every colour"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, 4, 5.5, 6.75, 7.5)                 # beats into the two-bar loop, which starts on even bars
SNARES = (2, 3, 6, 7.25)
HATS = (0.5, 1, 1.5, 2.5, 3.5, 5, 6.5)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    marks = [*onsets, beats]
    edges = [round(10 * b * BEAT) for b in marks]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick and hat, `snare(i)` on every snare."""
    start = (n % 2) * 4 + beat
    near = lambda b, group: any(abs((b + start + .05) % 8 - .05 - c) < 0.13 for c in group)       # noqa: E731
    hits = sorted({round((b - start) % 8, 3) for b in (*KICKS, *SNARES, *HATS)})
    hits = [h for h in hits if h < beats - 0.2]
    if not hits or hits[0] > 0.2:
        hits = [0, *hits]
    hits[0] = 0
    return struck(tuple(hits), [snare(i) if near(h, SNARES) else kick(i) for i, h in enumerate(hits)], beats)


def lamp(a, b, k):
    """The lamp going round: one long beam, two, a fan."""
    return (lambda i: m.spec((m.LINE, m.VEE, m.Y3)[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(246, 250)[i % 2], hmove=(0, 222)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=248, zoom=195)


def zooming(a, b, k):
    """A lens being focused: rings in and out."""
    return (lambda i: m.spec((m.RING, m.DASH_RING, m.FOUR_RINGS)[(i + k) % 3], "arcs", color=a, size=(90, 0, 60, 20)[i % 4], rotate=246, hmove=(248, 0)[i % 2], vmove=(0, 248)[i % 2])), lambda i: m.spec(m.IRIS, "arcs", color=b, rotate=250, zoom=205)


def shutter(a, b, k):
    """A camera's shutter: a frame, a smaller one, the flash."""
    return (lambda i: m.spec((m.BOX, m.OCTAGON, m.DIAMOND)[(i + k) % 3], color=a, size=(0, 110, 60)[i % 3], rotate=(240, 170)[i % 2], hmove=(0, 214)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=248, zoom=205)


def blinds(a, b, k):
    """Peeping through a blind: slats tipped one way and the other."""
    return (lambda i: m.spec((m.BARS, m.RAILS)[(i + k) % 2], color=(a, b)[i % 4 == 3], rotate=(32, 64, 26, 40)[i % 4], vmove=(244, 0)[i % 2], hmove=(0, 240)[i % 2], hflip=(0, 190)[i % 2])), lambda i: m.spec(m.BARS, color=b, rotate=242)


def tripwires(a, b, k):
    """A room full of tripwires: beams crossing, and crossing again."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.CROSS, m.STAR4)[(i + k) % 4], color=(a, b)[i % 2], rotate=(50, 20, 60, 34)[i % 4], hmove=(244, 0)[i % 2], vmove=(0, 236)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=244, zoom=195)


def creeping(a, b, k):
    """Creeping along a wall: a step, a stop, a step."""
    return (lambda i: m.spec((m.DIAG, m.VLINE, m.STAIRS)[(i + k) % 3], color=a, hmove=(248, 236)[i % 2], rotate=(64, 44, 20)[i % 3])), lambda i: m.spec(m.SHARDS, color=b, rotate=248)


def codewheel(a, b, k):
    """A cipher wheel, its rims turning against each other."""
    return (lambda i: m.spec((m.SAW_RING, m.SUN, m.WAVY_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 2], rotate=(250, 168)[i % 2], size=(0, 70)[i % 2], hmove=(0, 218)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248, zoom=200)


def morse(a, b, k):
    """Morse: short, short, long, tapped across the wall."""
    return (lambda i: m.spec((m.DASH, m.DASH, m.LINE)[(i + k) % 3], color=a, hmove=(246, 220)[i % 2], vmove=(224, 0)[i % 2], rotate=(64, 32)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=250, zoom=190)


def revolving(a, b, k):
    """A revolving door: in, round, and out again."""
    return (lambda i: m.spec((m.SIDES, m.BLADES, m.BOX, m.TREFOIL)[(i + k) % 4], color=(a, b)[i % 3 == 2], vflip=(200, 0)[i % 2], rotate=(64, 246)[i % 2], hmove=(0, 212)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=246, zoom=200)


def periscope(a, b, k):
    """A periscope: up, a look round, and down."""
    return (lambda i: m.spec((m.VLINE, m.SIDES, m.VEE)[(i + k) % 3], color=(a, b)[i % 2], vmove=(248, 238)[i % 2], hmove=(0, 230)[i % 2], size=(40, 0)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=248, rotate=(64, 240)[i % 2])


def getaway(a, b, k):
    """The getaway: flat out, round every corner."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS, m.VEE, m.DIAG)[(i + k) % 4], color=(a, b)[i % 2], hmove=(250, 244)[i % 2], rotate=(64, 0, 40, 24)[i % 4])), lambda i: m.spec(m.STAR7, color=b, rotate=250, zoom=190)


def folding(a, b, k):
    """A sheet being folded: a square, a diamond, a triangle, a dart."""
    return (lambda i: m.spec((m.BOX, m.DIAMOND, m.TRIANGLE, m.VEE)[(i + k) % 4], color=a, rotate=(64, 244)[i % 2], hflip=(196, 0)[i % 2], hmove=(0, 236)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=250)


LISTS = {f.__name__: f for f in (lamp, zooming, shutter, blinds, tripwires, creeping, codewheel, morse, revolving, periscope, getaway, folding)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rails":
        return points + m.sheets((-330, 330), color)
    if frame == "finder":                       # the corners of a camera's viewfinder
        return points + _lines([[[s * 335, t * 215], [s * 335, t * 335], [s * 215, t * 335]] for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.rainbow = table, [], False

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.78):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, line=line, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, size: float = 295, frame: str = ""):
        """A picture on its line."""
        how = {"each": True} if self.rainbow else {}
        text = "$" if name in ("three_currencies", "letter_press") else None                      # these have signs or letters on them: they may not turn over
        self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size, **how), frame, colors[1]), motion_ or dict(icons.ICONS[name].motion), line, f"icon:{name}", text)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at - GAP:.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None, exact: bool = False):
        """One of LISTS, on the drums: from the first hit of the drum part, at or just after bar n + beat, that the list can be sent in time for."""
        kick, snare = LISTS[name](a, b, k)
        last, tries = self.last(bar(n, beat)), [beat]
        if not exact:
            on = (n % 2) * 4
            tries = [h - on for h in sorted({x + 8 * r for x in (*KICKS, *SNARES, *HATS) for r in (0, 1)}) if beat - 0.01 <= h - on <= beat + 0.8] or [beat]
        for at in tries:
            scenes = groove(kick, snare, n, at, beats)
            cue = show.program(bar(n, at), name, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or bar(n, at) - seconds - last.at >= GAP:
                break
        if self.rainbow:
            scenes = [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]
        self.play(n, at, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def run(self, n: float, beat: float, name: str, what: str, hits: tuple, specs: list[tuple], beats: float):
        """A list written out for one place, its steps on given beats."""
        self.play(n, beat, struck(hits, specs, beats) if len(specs) > 1 else G.hold(specs[0]), what, f"list:{name}")

    def builtin(self, n: float, line: int | None = None):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look, line=line)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        own = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_ or own, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        """The title as it is sung, seen through something else."""
        points, motion_, how = the_title(k, min(100, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", WORD)

    def letter(self, n: float, beat: float, k: int, line: int):
        """The letter, as it is named."""
        points, motion_, how = the_letter(k, self.room(bar(n, beat)))
        self.pic(n, beat, f"The letter, {how}", points, motion_, line, f"letter:{k}", "P")

    def drop(self, n: float, hits: tuple, specs: list[tuple], what: str, beats: float):
        """Dark, then a list whole on the beat (a drawing would trace itself in early), its steps on the drums."""
        scenes = struck(hits, specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


W, R, V, CY, YE = m.WHITE, m.RED, m.VIOLET, m.CYAN, m.GOLD


def _wrong(s: Score, n: int, beat: float, letter: str, x: float, line: int) -> None:
    """The lens over a letter that is not the one."""
    glass = _lines([_arc(x, 40, 170, 170, 0, 360, 14), [[x + 120, -80], [x + 215, -200]]], "white")
    s.pic(n, beat, f"The lens on a letter: {letter}, no", lensed(letter, ("cyan",), 190, 74, 24, x, 40) + glass, {11: 130}, line, "lens", letter)


def _the_lamp(s: Score) -> None:
    """Bars 0-7: one lamp in the dark; then the lens tries letters, and something scarlet slips by."""
    s.dark(-1.0, "dark")
    s.run(0, 0, "lamp_on", "Haze: a lamp comes on: one beam, going round", (0,), [m.spec(m.LINE, color=CY, rotate=236, hmove=170)], 2)
    s.run(0, 2, "rush", "Haze: a rush: the beam is a storm", (0, .5, 1, 1.5, 2, 2.5, 3), [m.spec(*((m.SWIRL, "arcs"), (m.WEDGES, "lines"), (m.SWIRL, "arcs"), (m.STAR8, "lines"))[i % 4], color=(CY, W)[i % 2], rotate=250, size=(150, 110, 80, 50, 30, 10, 0)[i]) for i in range(7)], 3.5)
    s.icon(1, 2.2, "eye_beacon", 0, LOOK, "A lighthouse with an eye for a lamp", None, {11: 110}, 320)
    s.icon(2, 0.4, "eye_beacon", 1, LOOK, "Its light comes round", None, {11: 110}, 320)
    s.icon(2, 2.3, "close_gaze", 3, LOOK, "The string stops: shut", None, {11: 100}, 260)
    s.run(3, 1, "stabs", "Haze: three stabs, three doors of light", (0, .6, 1, 1.6, 2, 2.6), [m.spec(m.SIDES, color=CY, zoom=170), m.OFF, m.spec(m.DIAMOND, color=W), m.OFF, m.spec(m.OCTAGON, color=CY, zoom=170), m.spec(m.LINE, color=W, rotate=240)], 3)
    _wrong(s, 4, 1.0, "M", -120, 0)
    s.haze(4, 3.3, "light_sheet_sweep", ("cyan",), "one sheet of light over the wall", 0)
    s.icon(5, 1.4, "loose_sheet", 0, HUNT, "A scarlet sheet, just for a moment", 1, {8: 170}, 250)
    _wrong(s, 5, 3.7, "K", 100, 1)
    s.icon(6, 1.7, "loose_sheet", 2, HUNT, "It slips round a corner", 2, {11: 150}, 280)


def _hiding(s: Score) -> None:
    """Bars 7.5-23: verse 1. Cyan; one thing in every picture is scarlet."""
    s.drop(7.5, (0, .75, 1.5, 2, 2.5, 3), [m.spec(m.STAR8, color=CY, rotate=244), m.spec(m.STAR12, color=W, rotate=236, zoom=200), m.spec(m.X, color=R, rotate=250, zoom=200), m.spec(m.WEDGES, color=CY, rotate=248), m.spec(m.RING, "arcs", color=W, size=60, hmove=230),
                                          m.spec(m.STAR12, color=CY, rotate=250)], "DROP: three kicks, and the drums are in", 4)
    s.icon(8, 1.2, "odd_pawn_out", 0, LOOK, "Four playing pieces, one of them scarlet", 3, {11: 170})
    s.beams(8, 3.3, "tripwires", CY, W, 2, 0)
    s.icon(9, 1.9, "toppling_dominoes", 0, LOOK, "Dominoes: the first one goes", 4, {11: 150}, frame="rails")
    s.icon(9, 3.9, "toppling_dominoes", 1, LOOK, "And the rest", 4, {11: 180})
    s.icon(10, 2.1, "agent_eye", 2, LOOK, "The Eye scowls, in false glasses and a moustache", 5, {11: 165})
    s.icon(11, 0.6, "pay_packet", 1, LOOK, "A pay packet", 6, {11: 170}, frame="posts")
    s.beams(11, 3, "codewheel", W, CY, 1.5, 0)
    s.icon(12, 1.8, "roulette_top", 0, LOOK, "A roulette wheel", 7, {6: 170}, 310)
    s.icon(13, 0.4, "roulette_top", 1, LOOK, "The ball goes round", 7, {6: 240}, 320)
    s.icon(14, 0.4, "glove_in_a_box", 0, LOOK, "A toy box, a spring", 8, {11: 150})
    s.icon(14, 2.6, "glove_in_a_box", 1, LOOK, "And a glove on the end of it", 8, {11: 190})
    s.icon(15, 1.2, "slammed_dustbin", 0, LOOK, "A ball of paper, over a bin", 9, {11: 150})
    s.beams(16, 0, "lamp", W, CY, 2, 0, "The bass opens: the lamp goes round", True)
    s.icon(16, 2.2, "slammed_dustbin", 1, LOOK, "Slam", 9, {11: 190}, frame="posts")
    s.icon(17, 0.7, "eye_on_a_swing", 0, LOOK, "The Eye on a swing", 10, {11: 130})
    s.icon(17, 2.9, "eye_on_a_swing", 1, LOOK, "And back", 10, {11: 150})
    s.beams(18, 1, "morse", CY, W, 1.5, 0)
    s.icon(18, 3.5, "crossed_stage_mics", 1, LOOK, "Two microphones crossed", 11, {8: 185})
    s.logo(19, 2.1, "knot_viewfinder", ("white", "cyan"), {8: 175})
    s.icon(20, 1.0, "jumping_dial_phone", 0, LOOK, "A telephone", 12, {11: 120}, frame="posts")
    s.icon(20, 3.1, "jumping_dial_phone", 1, LOOK, "It rings", 12, {11: 215})
    s.icon(21, 1.2, "aerial_phone", 1, LOOK, "An old brick of a phone, calling", 13, {11: 170}, frame="posts")
    s.icon(21, 3.6, "radar_find", 0, LOOK, "The radar has found somebody", 13, {6: 200}, 310)
    s.icon(22, 2.0, "scarlet_link", 1, LOOK, "Linked", 13, {11: 180}, frame="rails")
    s.icon(23, 0.0, "spied_padlock", 1, LOOK, "Locked", 14, {11: 170})


def _hook(s: Score, n: int, lists: tuple, papers: tuple, main: tuple, a: int, b: int) -> None:
    """The eight bars that come round three times: the title, the letter, the sheet in two disguises; and all of it again."""
    first, k = HOOKS[n], (n - 24) // 24
    s.title(n, 2.4, 2 * k, first)
    s.beams(n + 1, 0.7, lists[0], a, b, 1.5, k)
    s.letter(n + 1, LETTER + 0.2, 2 * k, first + 1)
    s.icon(n + 2, THING + 0.2, papers[0][0], papers[0][1], main, papers[0][2], first + 2, papers[0][3], frame="posts")
    s.beams(n + 2, LETTER + 0.2, lists[1], b, a, 1.5, k)
    s.icon(n + 3, THING + 0.6, papers[1][0], papers[1][1], main, papers[1][2], first + 3, papers[1][3])
    s.title(n + 4, SPIED, 2 * k + 1, first + 4)
    if len(lists) > 2:
        s.beams(n + 4, 3.5, lists[2], a, b, 4, k)
    else:
        s.haze(n + 4, 3.4, "harp_sweep", ("red", "cyan"), "a harp of beams, swept", first + 4)
    s.letter(n + 5, LETTER + 0.2, 2 * k + 1, first + 5)
    s.icon(n + 6, THING + 0.2, papers[2][0], papers[2][1], main, papers[2][2], first + 6, papers[2][3], frame="posts")


def _last_paper(s: Score, n: int, beat: float, paper: tuple, colors: tuple, frame: str = "") -> None:
    """The hook's last thing spied: its word when the page is there, another disguise when it is not."""
    k, line = (n - 24) // 24, HOOKS[n] + 7
    word = s.said(line)
    if word:
        points, motion_, how = the_word(k, word, s.room(bar(n + 7, beat)))
        s.pic(n + 7, beat, f"The sheet: {how}", points, motion_, line, "word", word)
    else:
        s.icon(n + 7, beat, paper[0], paper[1], colors, paper[2], line, paper[3], frame=frame)


def _hook1(s: Score) -> None:
    """Bars 24-31. Scarlet."""
    s.drop(24, (0, .5, 1, 1.5, 2, 2.5, 3, 3.5), [m.spec(m.STAR12, color=R, rotate=244), m.spec(m.IRIS, "arcs", color=W, rotate=250), m.spec(m.STAR8, color=R, rotate=250, zoom=200), m.spec(m.RING, "arcs", color=CY, size=60, hmove=232), m.spec(m.WEDGES, color=W, rotate=246),
                                                 m.spec(m.SUN, "arcs", color=R, rotate=250), m.spec(m.X, color=W, rotate=248), m.spec(m.SUN, "arcs", color=CY, rotate=244)], "DROP: the lens opens on scarlet", 4)
    _hook(s, 24, ("zooming", "lamp", "tripwires"),
          (("portrait_note", 0, "A bank note, the Eye on it", {8: 205}), ("paper_dart", 0, "Folded: a plane", {8: 200}), ("agent_eye", 3, "The Eye behind a newspaper, a hole in it", {8: 190})),
          HUNT, R, W)
    _last_paper(s, 24, 0, ("folded_boat", 0, "Folded: a boat", {8: 200}), HUNT)
    s.beams(31, 2.4, "blinds", W, R, 2, 0)


def _abroad(s: Score) -> None:
    """Bars 32-47: verse 2. White and cyan, a long way from home."""
    s.icon(32, 1.6, "note_pile", 0, AWAY, "A pile of notes", 23, {8: 170})
    s.beams(32, 3.7, "shutter", W, CY, 1.5, 1)
    s.icon(33, 2.1, "note_pile", 1, AWAY, "A taller pile", 23, {8: 185}, frame="posts")
    s.beams(33, 4.0, "getaway", CY, W, 1.5, 1)
    s.icon(34, 2.4, "bakers_loaf", 1, AWAY, "A baker's hat and a loaf", 24, {11: 165})
    s.icon(35, 0.6, "agent_eye", 0, AWAY, "The Eye tiptoes past", 25, {11: 170}, frame="posts")
    s.icon(35, 3.0, "spied_island", 0, AWAY, "An island, in the binoculars", 25, {11: 130}, 325)
    s.icon(36, 1.2, "torn_ticket", 0, AWAY, "A ticket for the show", 25, {8: 170}, frame="rails")
    s.logo(36, 3.7, "knot_hexagon", ("white", "cyan"), {8: 185})
    s.icon(37, 2.0, "agent_eye", 4, AWAY, "The Eye and its lens", 26, {11: 150}, frame="posts")
    s.icon(38, 0.4, "lifted_dome", 0, AWAY, "A waiter's silver dome", 26, {11: 130})
    s.icon(38, 2.6, "lifted_dome", 1, AWAY, "Under it, the bill", 26, {11: 150})
    s.icon(39, 1.0, "sheet_under_weight", 1, AWAY, "An iron weight, and the floor gives", 27, {11: 185})
    s.beams(40, 0, "tripwires", W, CY, 2, 1, "The bass opens: tripwires, wall to wall", True)
    s.icon(40, 2.2, "three_way_post", 0, AWAY, "A signpost: the scarlet arm points up and away", 27, {11: 160}, frame="posts")
    s.beams(41, 0.3, "revolving", CY, W, 1.5, 1)
    s.icon(41, 3.1, "slot_piggy", 1, AWAY, "A piggy bank, and what goes in", 28, {11: 170})
    s.icon(42, 1.4, "watched_kiosk", 0, AWAY, "A telephone box, somebody in it", 29, {11: 160}, 305)
    s.builtin(43, 29)
    s.icon(43, 3.2, "climbing_jumbo", 0, AWAY, "A jumbo jet on the runway", 30, {11: 120}, 310)
    s.icon(44, 1.3, "climbing_jumbo", 1, AWAY, "And up", 30, {11: 150}, 325)
    s.icon(44, 3.3, "three_currencies", 0, AWAY, "A coin", 31, {11: 140}, 280)
    s.icon(45, 1.4, "three_currencies", 1, AWAY, "Another country's coin", 31, {11: 150}, 310)
    s.icon(45, 3.6, "three_currencies", 2, AWAY, "And a third", 31, {11: 160}, 325)
    s.icon(46, 1.7, "coin_over", 0, AWAY, "Heads over tails", 32, {8: 185}, 305)
    s.icon(46, 3.8, "tossed_pancake", 1, AWAY, "And a pancake, over again", 33, {11: 180})


def _hook2(s: Score) -> None:
    """Bars 48-55. Scarlet, with more disguises."""
    s.drop(48, (0, .5, 1, 1.5, 2, 2.5, 3, 3.5), [m.spec(m.SUN, "arcs", color=R, rotate=250), m.spec(m.X, color=W, rotate=246), m.spec(m.STAR12, color=CY, rotate=250), m.spec(m.HOURGLASS, color=R, rotate=248), m.spec(m.STAR8, color=W, rotate=250, zoom=200),
                                                 m.spec(m.SWIRL, "arcs", color=R, rotate=250), m.spec(m.FAN5, color=W, rotate=246, hmove=214), m.spec(m.STAR12, color=R, rotate=250)], "DROP: a hundred beams, one scarlet door", 4)
    _hook(s, 48, ("codewheel", "tripwires"),
          (("folded_hat_eye", 0, "Folded: a hat, and the Eye is in it", {8: 205}), ("tasselled_lantern", 0, "Folded: a lantern", {8: 210}), ("pleated_sheet", 1, "Folded: a fan", {8: 200})),
          HUNT, R, CY)
    s.builtin(55.25, 41)


def _rich(s: Score) -> None:
    """Bars 56-71: verse 3. Gold: home again with all of it."""
    s.icon(56, 1.9, "helmet_and_pick", 0, RICH, "A helmet with a lamp, a pickaxe", 42, {11: 140})
    s.icon(57, 0.2, "helmet_and_pick", 1, RICH, "It comes down", 42, {11: 190})
    s.logo(57, 2.8, "knot_diamond", ("yellow", "white"), {8: 180})
    s.icon(58, 0.9, "last_tick", 1, RICH, "The last thing on the list, ticked", 42, {11: 160}, frame="posts")
    s.icon(58, 3.2, "leaflet_house", 0, RICH, "A house on a hill", 43, {11: 120}, 310)
    s.beams(59, 1.5, "lamp", YE, W, 1.5, 1)
    s.icon(59, 4.0, "leaflet_house", 1, RICH, "The same house, on a leaflet", 43, {11: 130}, 320)
    s.icon(60, 2.4, "waking_bulb", 1, RICH, "A light bulb comes on", 44, {11: 180})
    s.icon(61, 1.0, "thrown_dice", 0, RICH, "A pair of dice", 44, {6: 170})
    s.icon(61, 3.1, "thrown_dice", 1, RICH, "Thrown again", 44, {6: 225}, 310)
    s.icon(62, 1.3, "old_gym_shoe", 0, RICH, "A plain old gym shoe", 45, {11: 150}, frame="rails")
    s.icon(62, 3.7, "old_gym_shoe", 1, RICH, "Its sole is coming off", 45, {11: 180}, frame="rails")
    s.beams(63, 2.0, "creeping", YE, W, 2, 2)
    s.beams(64, 0, "codewheel", YE, W, 2, 1, "The bass opens: every wheel turns", True)
    s.icon(64, 2.2, "eye_in_a_pram", 0, RICH, "The Eye in a pram, already in a hat", 46, {11: 150})
    s.beams(65, 0.4, "blinds", W, YE, 1.5, 1)
    s.icon(65, 3.1, "agent_eye", 5, RICH, "The Eye in its best: bowler, bow tie", 47, {11: 130}, 305)
    s.icon(66, 1.3, "agent_eye", 6, RICH, "It raises the bowler", 47, {11: 160}, 305)
    s.beams(66, 3.7, "folding", YE, W, 1.5, 1)
    s.icon(67, 2.2, "letter_press", 1, RICH, "A press, printing the letter by the yard", 48, {11: 140}, 305)
    s.icon(68, 0.3, "popping_fizz", 1, RICH, "A plain bottle goes pop", 48, {11: 185}, 300)
    s.icon(68, 2.5, "columned_house", 1, RICH, "A big house with columns", 49, {11: 160}, 310)
    s.icon(69, 1.2, "square_offroader", 0, RICH, "A big square car", 49, {11: 160}, frame="rails")
    s.icon(69, 3.4, "sealed_deed", 1, RICH, "Papers with a seal: all in order", 50, {11: 160})
    s.icon(70, 2.0, "square_offroader", 1, RICH, "A lamp going round on the roof", 50, {11: 200})
    s.icon(71, 0.0, "close_gaze", 0, RICH, "One eye, very close, the sheet in it", 50, {11: 180}, frame="finder")


def _hook3(s: Score) -> None:
    """Bars 72-79: the peak and the only rainbow: found."""
    six = m.RAINBOW
    s.drop(72, (0, .5, 1, 1.5, 2, 2.5, 3, 3.5), [m.spec(*((m.STAR12, "lines"), (m.SUN, "arcs"), (m.WEDGES, "lines"), (m.PETALS, "arcs"), (m.STAR8, "lines"), (m.BLOOM, "arcs"), (m.STAR12, "lines"), (m.SAW_RING, "arcs"))[i], color=six[(3 * i) % 7], rotate=(250, 238)[i % 2], zoom=(0, 205)[i % 2]) for i in range(8)],
           "DROP: found: every colour at once", 4)
    s.rainbow = True
    _hook(s, 72, ("tripwires", "zooming", "getaway"),
          (("folded_crane", 0, "Folded: a crane, in every colour", {8: 215}), ("cracker_crown", 0, "Folded: a crown", {8: 215}), ("cut_out_dolls", 1, "Cut out: a row of dolls, dancing", {8: 210})),
          SIX, W, W)
    _last_paper(s, 72, 0, ("dart_squadron", 0, "Folded: a whole squadron of planes", {8: 210}), SIX, "finder")
    s.rainbow = False


def _empty_room(s: Score) -> None:
    """Bars 80-87, haze: no voice; the lamp goes round an empty room, and each stab of the string brings another sheet of light."""
    s.drop(80, (0, .5, 1.5, 2, 2.5, 3, 3.5), [m.spec(m.LINE, color=CY, rotate=250), m.spec(m.LINE, color=W, rotate=246, hmove=220), m.spec(m.VEE, color=CY, rotate=250), m.spec(m.X, color=R, rotate=250), m.spec(m.LINE, color=CY, rotate=250, vmove=226), m.spec(m.X, color=W, rotate=246),
                                              m.spec(m.LINE, color=R, rotate=250)], "DROP: Haze: only the lamp is left, going round", 4)
    s.haze(80, 3.0, "searchlights", ("cyan", "white"), "searchlights cross the room", None, {8: 215})
    s.beams(81, 1.4, "lamp", CY, R, 2, 1, "Haze: the lamp goes round")
    s.haze(81, 3.6, "scanning_wall", ("red",), "one scarlet wall, looking")
    s.haze(82, 1.6, "triangle_corridor", ("cyan", "white"), "a corridor of light")
    s.beams(82, 3.6, "periscope", CY, W, 1.5, 1, "Haze: a periscope of light")
    s.haze(83, 2.1, "scissor_planes", ("red", "white"), "a stab: two blades of light")
    s.beams(84, 0.1, "tripwires", CY, W, 2, 2, "Haze: tripwires")
    s.haze(84, 2.4, "portal", ("cyan", "red"), "a doorway")
    s.haze(85, 0.2, "ladder_climb", ("white", "cyan"), "rungs of light, climbing")
    s.haze(85, 2.1, "fan_swing", ("red", "cyan"), "a stab: a fan thrown open")
    s.beams(86, 0, "blinds", CY, W, 2, 2, "Haze: light through a blind")
    s.haze(86, 2.1, "three_planes", ("cyan", "red"), "a stab: three sheets, tilting")
    s.run(87, 1, "stabs", "Haze: three stabs, three doors of light", (0, .6, 1, 1.6, 2, 2.6), [m.spec(m.SIDES, color=R, rotate=236), m.spec(m.LINE, color=W, rotate=250), m.spec(m.X, color=CY, rotate=240), m.spec(m.LINE, color=W, rotate=250), m.spec(m.STAR8, color=R, rotate=248), m.spec(m.LINE, color=CY, rotate=250)], 3)


def _shut(s: Score) -> None:
    """Bars 88-95: bare drums and the chant. The credit, the plane gets away, the title; the Eye shuts on the last kick."""
    s.icon(88, 1.2, "loose_sheet", 1, HUNT, "The sheet is loose again", 59, {8: 180}, 270)
    card = [_rect(330, 190), [[-60, 190], [-60, 230], [60, 230], [60, 190]]]
    s.pic(89, 0.9, f"Credit: {MAKER} on a pass", lensed(MAKER, ("white",), 150, 285, 74) + _lines(card, "cyan") + _lines([[[-285, -140], [285, -140]]], "red"), {11: 110}, None, "credit", MAKER)
    s.icon(91, 0.8, "dart_squadron", 0, HUNT, "A plane, and more behind it", 61, {11: 150}, 310)
    s.logo(91, 3.6, "knot_halo", ("white", "cyan"), {8: 165})
    s.title(92, 2.2, 6)
    s.icon(94, 0.4, "agent_eye", 7, LOOK, "The Eye, asleep on its feet", None, {11: 110}, 290)
    s.icon(94, 3.3, "close_gaze", 3, LOOK, "Shut", None, {11: 100}, 300)
    s.dark(bar(END, 1.2), "dark after the last kick")


PARTS = (_the_lamp, _hiding, _hook1, _abroad, _hook2, _rich, _hook3, _empty_room, _shut)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 8) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)          # noqa: E731
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    page = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
