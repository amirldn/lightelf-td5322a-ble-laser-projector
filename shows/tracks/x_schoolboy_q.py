"""X, ScHoolboy Q with 2 Chainz & Saudi: a letter off a treasure map gets up, counts to ten, and turns out to be ten.

    .venv/bin/python -m shows.tracks.x_schoolboy_q             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.x_schoolboy_q --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.x_schoolboy_q --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.x_schoolboy_q --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/x-schoolboy-q.mp3, 267.427 s decoded, the row's own length)
  Tempo    131.00 BPM, in half time (the clap is on the third beat of every bar). The hook's backing is the same recording each time, and laying
           the first over the other three finds it 73.2824, 146.5649 and 219.8473 s later: 40, 80 and 120 bars of 1.83206 s, to the millisecond.
  Bar one  0.015 s. The low end comes up within 10 ms of the bar line at bars 8, 14, 24, 56, 58, 60, 64, 72, 76, 88, 104 and 128 (it is up by
           0.011-0.027 s after n bars); the clap folds onto beat 2 and the hats onto the eighths in every section with drums.
  Drums    One four-bar loop from bar 8 on, read off spectrograms of the low end: the 808 on beats 0, 3, 4, 5, 7, 8, 11, 12, 13, 14, 15 and
           two quick ones after it; claps on 2, 6, 10, 14. That is KICKS and CLAPS, and the lists here step on those hits, with black gaps between.
  Holes    No 808 in bars 0-7, 40-47, 80-87 and 120-127 (the hook), 96-103 (the beat switches), nor from 13.2 to 14, 16.1 to 16.3, 22.3 to 24, 39 to
           40, 55.2 to 56, 57.2 to 58, 59.1 to 60, 63.2 to 64, 66 to 66.3, 71.1 to 72, 75.1 to 76, 95 to 96 and 108.1 to 109.3 (bar.beat). It comes back on the bar.
  Voice    The hook's lines start on beat 1.05 (0.1 s after the lyrics page's own timings), the answer on the next downbeat. In the drops the
           question is asked five times and its number falls at 0.2.6, 1.0.6, 1.3.6, 2.2.6 and 4.2.6 after the drop, the boast between them at 3.0:
           a rising note, plain on a spectrogram. In 95 the word comes three times on beats 0, 1 and 2 and the number on 3. One line of verse 2
           is three beats later than its timing says (59.1). Most others are within a quarter of a beat; 28, 30, 33 and 102 are not certain.

  bars     what is heard                      what is seen
  0-7      the hook, no drums                 GOLD. X on the map gets up, sets off, is crowned, finds everybody else round an O, dives, drives
  8-15     DROP 1, the question               GOLD, WHITE, black gaps. The count: I, II, III, and IV; X for the boast
  16-39    verse 1, half of it in Zulu        CRIMSON. A wall comes down, two cups, a tenner, eyes in the leaves, a jigsaw, crossed cherries, a plait, a
                                              tooth, a balloon, the dial, tea, X against O, a lens, a dripping shirt, a winged shoe, the tape
  40-47    the hook                           GOLD. Out of a box, the level crossing, the crown, a cactus and a balloon, a seesaw, two flags, a croc
  48-55    DROP 2                             V, VI, VII, VIII; X is two roads, seen from the air
  56-79    verse 2, full of holes             GOLD and WHITE. Stop; a hen; a ring; ten o'clock; car doors open into an X; a wheel; a kite; a long arm made of
                                              X's; bread; an alarm clock; a clover; the clouds part; three tens; crossed-off days; a present; first
                                              place; keys; XXL; a gold tooth; the family; top marks; coins
  80-87    the hook                           HAZE ONLY, but for one X: searchlights cross, planes shear, a door of light
  88-95    DROP 3                             IX. The I in front of the X starts to lean, falls over, and X is ten
  96-103   the beat switches, no drums        WHITE and CRIMSON. A bulb, a car in a wrapper, X runs from nobody, an apple and a bee, a phone, a dusty letterbox
  104-119  verse 3, the 808 back              DROP. A horse (built-in), shorts in the snow, a tortoise in a polo neck, the L-plate, a cage left open, chopsticks,
                                              shades, cross-stitch, a chopper, two rings, a cake, wellingtons, a stage, a stadium, a hoop
  120-127  the hook                           GOLD and all three. A popper, footsteps, the crown, the board, X digs, drives home, the cat purrs, the chest
  128-135  DROP 4                             PEAK, THE ONLY RAINBOW: the chest is open. Every X is drawn another way
  136-145  pads; three taps; a last hit       GOLD, going out. The credits. The board again: an X on each tap, three in a row

THE MOTIF is the count. The song keeps asking one question, and the letter is also the Roman ten: so the drops count up to it, and at the end of drop 3
the I falls off the front of IX. Nobody has to know Latin: the numbers get bigger, then the X is on its own.
THE LEAD is X itself: two crossed strokes are somebody with both arms up, so it has eyes, feet and a crown. The map is where it comes from
and the chest is what it was marking.
A WORD THAT KEEPS COMING BACK: `the_title(k)` draws the X nine ways, never the same twice. X's OPPONENT is O: the board, the scoreboard, the board again.
COLOUR: gold, crimson and white, with black gaps cut between the hits. Three at most, but for PEAK to CALM.
TYPE: Roman Duplex, a double line; the numerals are cut between two rules like a clock face. Anything with letters only ever bends.
NOT the other rap shows: the lists count too (one post, two, a row, a V, an X), and they leave the wall black where the drum part does.
WORDS: the page is optional and none of its words go on the wall; only letters and numbers of the show's own do.
Lines about drink, drugs, weapons, people by name or bed get a hen, tea, cups, a horse, a helicopter, or beams. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "X"
ARTIST = "ScHoolboy Q, 2 Chainz, Saudi"
AUDIO = "music/x-schoolboy-q.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "x-schoolboy-q-lyrics.txt"
DURATION = 267.427

BPM = 131.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.015
END = 145.6                                   # dark: the last hit has rung out, and the file has 0.6 s left
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.72                               # at least this long in the dark before a drop: a beat and a half
G = m.Grid(BPM)

SECTIONS = ((-1, "hook 1: the map"), (8, "drop 1: I to IV"), (16, "verse 1: crimson"), (40, "hook 2: the level crossing"), (48, "drop 2: V to VIII"),
            (56, "verse 2: gold"), (80, "hook 3: haze"), (88, "drop 3: IX"), (96, "the beat switches"), (104, "verse 3"), (120, "hook 4: the chest"),
            (128, "drop 4: RAINBOW"), (136, "credits"), (141, "three in a row"))
DROPS = (8, 48, 88, 104, 128)
PEAK, CALM = 128, 136                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("x-schoolboy-q")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {34: ("prog:animation_a:2", 6.4), 104: ("prog:animation_a:7", 4.6)}      # bar: (a winged lion / a galloping horse, how many beats)
MAKER, GUESTS = "SCHOOLBOY Q", ("2 CHAINZ", "SAUDI")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

GILT, RUBY, CHALK, LEAD = ("yellow", "red", "white"), ("red", "white", "yellow"), ("white", "red", "yellow"), ("yellow", "white", "red")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2: the level crossing' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_HOOK = tuple((i, 1.05) for i in range(8))
_ASKS = ((8, 0.1), (9, 2.2), (10, 1.0), (11, 1.7), (12, 1.0))
_from = lambda n, rows: tuple((n + a, b) for a, b in rows)                                       # noqa: E731

ONSETS = (*_HOOK, *_ASKS, (13, 0.0), (14, 0.0), (15, 0.0),
          (16, 1.0), (18, 0.2), (19, 3.0), (19, 3.9), (21, 3.5), (22, 2.95), (24, 0.4), (24, 3.8), (26, 1.05), (27, 0.0), (28, 0.35), (29, 0.35), (30, 0.9),
          (31, 0.3), (31, 3.2), (33, 3.0), (36, 0.0), (38, 1.1),
          *_from(40, _HOOK), *_from(40, _ASKS), (53, 0.0), (54, 0.0), (55, 0.0),
          (56, 1.0), (57, 1.95), (58, 1.05), (59, 1.0), (59, 3.9), (61, 0.0), (62, 0.1), (62, 3.8), (64, 0.0), (65, 0.0), (66, 2.0), (67, 1.9),
          (68, 1.0), (69, 1.0), (70, 1.0), (71, 1.0), (72, 1.0), (73, 1.0), (74, 1.1), (75, 2.0), (75, 3.5), (76, 3.6), (77, 3.6), (78, 3.9),
          *_from(80, _HOOK), *_from(80, _ASKS), (93, 0.0), (94, 0.0), (95, 0.0),
          (96, 0.1), (97, 0.0), (97, 3.0), (98, 0.0), (99, 0.0), (99, 3.0), (100, 0.7), (101, 1.05), (101, 2.6), (102, 0.7), (102, 3.9), (103, 1.0), (104, 1.1),
          (105, 1.05), (106, 0.1), (107, 1.1), (108, 0.4), (108, 3.6), (109, 3.5), (110, 2.8), (112, 0.2), (113, 0.1), (114, 0.0), (115, 0.0), (116, 0.0),
          (117, 1.0), (118, 0.9), (119, 0.9),
          *_from(120, _HOOK), *_from(120, _ASKS), (133, 0.0), (134, 0.0), (135, 0.0))
TEN = ((0, 2.6), (1, 0.6), (1, 3.6), (2, 2.6), (4, 2.6))                                         # where the number falls, bars after a drop
BOAST = (3, 0.6)                                                                                 # and where the boast does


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
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: the show is the same"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _o(x: float, y: float, r: float, n: int = 6, role: int = 0) -> tuple:
    return role, _arc(x, y, r, r, 90, 450, n)


def _x(x: float, y: float, r: float, role: int = 1, h: float | None = None) -> list:
    """A plain crossed pair of strokes."""
    h = r if h is None else h
    return [(role, [[x - r, y - h], [x + r, y + h]]), (role, [[x - r, y + h], [x + r, y - h]])]


def _dash(points: list, role: int = 2) -> list:
    return [(role, [a, b]) for a, b in zip(points[::2], points[1::2])]


def _somebody(x: float = 0, y: float = 0, s: float = 1.0, lh=(-56, 84), rh=(56, 84), lf=(-50, -84), rf=(50, -84), role: int = 0, face: int = 2, crown: int | None = None,
              shades: bool = False, turn: float = 0) -> list:
    """X, who is two crossed strokes with eyes, a smile and feet. Hands and feet can go anywhere: the strokes bend where they cross."""
    out = [(role, [[*lh], [0, 0], [*rf], [rf[0] + 18, rf[1]]]), (role, [[*rh], [0, 0], [*lf], [lf[0] - 18, lf[1]]])]
    if shades:
        out += [(face, [[-30, 62], [30, 62], [26, 44], [8, 44], [4, 60], [-4, 60], [-8, 44], [-26, 44], [-30, 62]])]
    else:
        out += [(face, _arc(e * 14, 58, 10, 13, 90, 450, 6)) for e in (-1, 1)]
    out += [(face, [[-9, 33], [0, 27], [9, 33]])]
    if crown is not None:
        out += [(crown, [[-30, 82], [-36, 116], [-16, 98], [0, 122], [16, 98], [36, 116], [30, 82], [-30, 82]])]
    return _all(out, scale=s, dx=x, dy=y, turn=turn)


def _board(marks: str, last: float = 1.0, strike: bool = False) -> list:
    """Noughts and crosses: nine squares, row by row, 'x', 'o' or '.'."""
    out = [(2, [[a, -96], [a, 96]]) for a in (-32, 32)] + [(2, [[-96, a], [96, a]]) for a in (-32, 32)]
    for i, c in enumerate(marks):
        x, y = (i % 3 - 1) * 64, (1 - i // 3) * 64
        out += _x(x, y, 19, 0) if c == "x" else [_o(x, y, 20, 7, 1)] if c == "o" else []
    return out + ([(1, [[-96, -96], [96, 96]])] if strike else [])


def _map(k: int = 0) -> list:
    """A treasure map: a torn sheet, a dotted line past a palm and a wave, and the X; on the second step the X has eyes."""
    sheet = [[-100, 70], [-60, 80], [-20, 70], [30, 80], [100, 72], [94, 20], [100, -30], [96, -76], [40, -70], [-10, -80], [-60, -70], [-98, -78], [-92, -20], [-100, 70]]
    out = [(0, sheet), *_dash([[-78, 46], [-62, 40], [-50, 30], [-40, 16], [-28, 4], [-14, 0], [0, 4], [14, 0]]), (2, [[-76, -46], [-64, -36], [-52, -46], [-40, -36], [-28, -46]]),
           (2, [[58, 26], [60, 42], [66, 56]]), (2, [[44, 46], [54, 60], [66, 56], [78, 62], [88, 48]]), (2, [[52, 72], [66, 56], [82, 74]])]
    return out + (_x(50, -22, 24) if k % 2 == 0 else _somebody(50, -18, 0.42, role=1))


def _afoot(k: int = 0) -> list:
    """X walks along its own dotted line, one stride and then the other."""
    k %= 2
    legs = (dict(lf=(-60, -70), rf=(30, -84)), dict(lf=(-24, -84), rf=(62, -66)))[k]
    arms = (dict(lh=(-58, 70), rh=(50, 88)), dict(lh=(-48, 90), rh=(60, 68)))[k]
    return _somebody(0, 0, 0.94, **legs, **arms) + _dash([[-100, -94], [-82, -94], [-66, -94], [-48, -94], [-32, -94], [-14, -94], [2, -94], [20, -94], [36, -94], [54, -94], [70, -94], [88, -94]][k:-1 if k else None] if not k else
                                                         [[-92, -94], [-74, -94], [-58, -94], [-40, -94], [-24, -94], [-6, -94], [10, -94], [28, -94], [44, -94], [62, -94], [78, -94], [96, -94]], 1)


def _corn(k: int = 0) -> list:
    """A tub of popcorn going off."""
    k %= 2
    puffs = (((-30, 34, 15), (4, 40, 16), (36, 32, 14), (-14, 74, 12)), ((-34, 40, 16), (30, 38, 16), (-62, 78, 14), (0, 74, 17), (58, 86, 15)))[k]
    puff = lambda x, y, r: [[x - r, y - r * .5], [x - r * 1.1, y + r * .5], [x - r * .3, y + r], [x + r * .6, y + r * .9], [x + r * 1.1, y], [x + r * .4, y - r * .8], [x - r, y - r * .5]]   # noqa: E731
    return [(1, [[-54, 18], [-38, -94], [38, -94], [54, 18], [-54, 18]]), *[(1, [[a, 18], [a * .7, -94]]) for a in (-27, 0, 27)], *[(0, puff(*p)) for p in puffs],
            *([(2, _ray(0, 30, d, 78, 96)) for d in (20, 160)] if k else [])]


def _crowned(k: int = 0) -> list:
    """X, crowned; on the second step it bows."""
    if k % 2:
        return _somebody(0, -14, 0.84, lh=(-70, 30), rh=(70, 30), crown=1) + [(1, _ray(0, 80, d, 26, 44)) for d in (30, 90, 150)]
    return _somebody(0, -14, 0.84, crown=1)


def _dive(k: int = 0) -> list:
    """A submarine: down among the bubbles, then up."""
    k %= 2
    y = (-36, 16)[k]
    out = [(0, _arc(-6, y, 74, 32, 0, 360, 13)), (0, [[-26, y + 31], [-22, y + 52], [18, y + 52], [22, y + 30]]), (0, [[4, y + 52], [4, y + 78], [22, y + 78]]), (0, [[-78, y], [-98, y + 22], [-98, y - 22], [-78, y]])]
    out += [_o(a, y, 11, 6, 2) for a in (-34, 2)] + _x(38, y, 10)
    if k:
        return out + [(2, [[-100, -10], [-84, -2], [-70, -10]]), (2, [[72, -10], [86, -2], [100, -10]]), *[(1, [[a, -88], [a, -44]]) for a in (-40, 0, 40)], *[(1, [[a - 12, -58], [a, -44], [a + 12, -58]]) for a in (-40, 0, 40)]]
    return out + [(2, [[-100, 72], [-75, 84], [-50, 72], [-25, 84], [-6, 74]]), (2, [[34, 74], [50, 84], [75, 72], [100, 84]]), *[_o(a, b, 6, 5, 2) for a, b in ((74, 6), (86, 30))]]


def _roadster(k: int = 0) -> list:
    """An open car with X at the wheel, both arms up; on the second step the lines behind it are longer."""
    k %= 2
    body = [[-94, -34], [-90, -6], [-52, 2], [-44, -12], [8, -12], [18, 6], [70, -2], [96, -16], [96, -34], [-94, -34]]
    out = [(0, body), (0, [[10, -8], [28, 28]]), *[_o(a, -42, 21, 9, 2) for a in (-54, 56)], *_x(-54, -42, 11), *_x(56, -42, 11)]
    out += _somebody(-18, 38, 0.56, lf=(-20, -86), rf=(20, -86), lh=(-56 - 10 * k, 84 - 20 * k), role=1)
    return out + [(2, [[-100, b], [-100 + (18, 34)[k], b]]) for b in (44, 70)]


def _tiger(k: int = 0) -> list:
    """A big cat's face, an X for a nose; then it roars."""
    k %= 2
    head = [[-62, 50], [-78, 88], [-40, 74], [0, 80], [40, 74], [78, 88], [62, 50], [74, 0], [52, -56], [0, -84], [-52, -56], [-74, 0], [-62, 50]]
    out = [(0, head), *[(2, [[s * 46, 34], [s * 18, 22], [s * 40, 14], [s * 46, 34]]) for s in (-1, 1)], *[(1, [[s * 72, b], [s * 50, b - 5]]) for s in (-1, 1) for b in (-2, -22)], *[(1, [[a, 78], [a * .5, 54]]) for a in (-20, 0, 20)]]
    if k:
        return out + [(1, [[-12, 0], [12, 0], [0, -12], [-12, 0]]), (2, [[-32, -26], [-22, -60], [22, -60], [32, -26], [18, -20], [12, -36], [6, -20], [-6, -20], [-12, -36], [-18, -20], [-32, -26]])]
    return out + _x(0, -10, 10) + [(2, [[-26, -38], [0, -28], [26, -38]])] + [(2, [[s * 26, -26], [s * 92, -20 - b]]) for s in (-1, 1) for b in (0, 22)]


def _circle(k: int = 0) -> list:
    """Eight X's in a ring, everybody with their arms up; on the second step they lean and an O has joined them in the middle."""
    k %= 2
    out = []
    for i in range(8):
        a = 45 * i + 22 * k
        out += _all(_x(0, 72, 17, (0, 2)[i % 2], 24), turn=a)
    return out + [_o(0, 0, 26, 8, 1)] + (_x(0, 0, 13, 1) if k else [])


def _wall(k: int = 0) -> list:
    """X leans on a wall, and the wall comes down."""
    if k % 2 == 0:
        return _somebody(-44, -8, 0.8, lh=(-40, 78), rh=(66, 50), lf=(-62, -84), rf=(20, -84)) + [(1, _rect(24, 84, 52, -8)), *[(1, [[28, b], [76, b]]) for b in (-64, -36, -8, 20, 48)], *[(1, [[52, b], [52, b + 28]]) for b in (-64, -8)]]
    bricks = ((34, 60, 30), (74, 28, -20), (30, 4, 60), (78, -28, 15), (40, -66, -10), (84, -78, 0))
    return _somebody(-46, -8, 0.8) + [part for x, y, t in bricks for part in _all([(1, _rect(17, 9))], turn=t, dx=x, dy=y)] + [(2, _ray(30, -20, d, 0, 18)) for d in (100, 160)]


def _cups(k: int = 0) -> list:
    """Two winner's cups, one a step ahead of the other, then level."""
    def cup(x, y, role):
        return [(role, [[x - 30, y + 40], [x - 24, y - 2], [x, y - 20], [x + 24, y - 2], [x + 30, y + 40], [x - 30, y + 40]]), (role, [[x, y - 20], [x, y - 44]]), (role, [[x - 20, y - 56], [x - 20, y - 44], [x + 20, y - 44], [x + 20, y - 56], [x - 20, y - 56]]),
                (role, [[x - 30, y + 32], [x - 46, y + 24], [x - 26, y + 6]]), (role, [[x + 30, y + 32], [x + 46, y + 24], [x + 26, y + 6]]), *_x(x, y + 16, 9, 2)]
    a, b = ((-12, 20), (14, 14))[k % 2]
    return cup(-48, a, 0) + cup(48, b, 1) + ([(2, _ray(0, 30, d, 60, 76)) for d in (70, 90, 110)] if k % 2 else [])


def _tenner(k: int = 0) -> list:
    """A banknote with nobody on it but X; then a second one slides out from behind."""
    out = [(0, _rect(96, 50, 0, -6 * (k % 2))), (2, _arc(0, -6 * (k % 2), 34, 40, 90, 450, 12)), *[(1, s) for r, s in _all(_x(0, 0, 9), dx=-76, dy=26 - 6 * (k % 2))], *[(1, s) for r, s in _all(_x(0, 0, 9), dx=76, dy=-26 - 6 * (k % 2))]]
    out += _somebody(0, -6 * (k % 2) - 2, 0.34, role=1)
    return out + ([(0, [[-84, 44], [-80, 62], [100, 62], [100, -34], [96, -34]])] if k % 2 else [])


def _leaves(k: int = 0) -> list:
    """Big leaves, and a pair of eyes between them that look the other way on the second step."""
    look = (-7, 7)[k % 2]
    leaf = lambda x, y, t, r: _all([(r, [[0, -60], [-24, -20], [-20, 24], [0, 60], [20, 24], [24, -20], [0, -60]]), (r, [[0, -60], [0, 40]])], dx=x, dy=y, turn=t)   # noqa: E731
    out = leaf(-66, 44, 40, 0) + leaf(66, 46, -42 - 6 * (k % 2), 0) + leaf(-64, -48, 130, 0) + leaf(62, -50, -132, 0)
    return out + [(2, _arc(s * 24, 0, 18, 13, 0, 360, 7)) for s in (-1, 1)] + [_o(s * 24 + look, 0, 6, 4, 1) for s in (-1, 1)]


def _jigsaw(k: int = 0) -> list:
    """Two pieces of a puzzle with half an X on each: apart, then home."""
    d = (26, 0)[k % 2]
    left = [[0, 62], [-78, 62], [-78, -62], [0, -62], [0, -20], [14, -22], [24, -8], [24, 8], [14, 22], [0, 20], [0, 62]]
    right = [[0, 62], [78, 62], [78, -62], [0, -62], [0, -20], [14, -22], [24, -8], [24, 8], [14, 22], [0, 20], [0, 62]]
    out = _all([(0, left), (2, [[-52, 42], [18, -15]]), (2, [[-52, -42], [18, 15]])], dx=-d, turn=(8, 0)[k % 2]) + _all([(1, right), (2, [[52, 42], [24, 19]]), (2, [[52, -42], [24, -19]])], dx=d, dy=-d / 4, turn=(-10, 0)[k % 2])
    return out + ([(2, _ray(0, 0, d, 92, 108)) for d in (55, 90, 125, 235, 270, 305)] if k % 2 else [])


def _cherries(k: int = 0) -> list:
    """Two cherries whose stalks cross into an X; they swing."""
    d = (0, 12)[k % 2]
    return [(1, _arc(-46 - d, -50 + d, 34, 32, 90, 450, 12)), (1, _arc(46 + d, -50 - d, 34, 32, 90, 450, 12)), (0, [[-44 - d, -18 + d], [-14, 28], [40, 84]]), (0, [[44 + d, -18 - d], [14, 28], [-40, 84]]),
            (0, [[40, 84], [66, 98], [92, 82], [68, 70], [40, 84]]), (2, _arc(-50 - d, -46 + d, 18, 17, 110, 170, 2)), (2, _arc(42 + d, -46 - d, 18, 17, 110, 170, 2))]


def _plait(k: int = 0) -> list:
    """A tower and the plait let down from its window, all X's; on the second step it reaches the ground."""
    n = (3, 5)[k % 2]
    out = [(2, [[-10, -96], [-6, 42], [-22, 42], [-22, 76], [-6, 76], [-6, 62], [12, 62], [12, 76], [30, 76], [30, 62], [48, 62], [48, 76], [64, 76], [64, 42], [48, 42], [52, -96], [-10, -96]]), (1, _arc(21, 12, 15, 18, 0, 180, 5) + [[6, -8], [36, -8], [36, 12]])]
    a, b = [], []
    for i in range(n + 1):
        s = (1, -1)[i % 2]
        y = 4 - 18 * i
        a.append([-46 + 13 * s, y])
        b.append([-46 - 13 * s, y])
    return out + [(0, [[8, -4], [-20, 14], *a]), (0, [[8, -8], [-26, 4], *b]), (1, [[-58, 4 - 18 * n - 8], [-34, 4 - 18 * n - 8]])] + ([(0, [[-54, -96], [-46, -100], [-38, -96]])] if k % 2 else [])


def _molar(k: int = 0) -> list:
    """A tooth with an X where it hurts; then with a gold crown on, and shining."""
    y = (6, -14)[k % 2]
    s = (1.0, 0.86)[k % 2]
    tooth = [[-60, 40], [-34, 62], [0, 50], [34, 62], [60, 40], [56, -4], [40, -40], [34, -88], [14, -80], [0, -30], [-14, -80], [-34, -88], [-40, -40], [-56, -4], [-60, 40]]
    out = _all([(0 if k % 2 else 2, tooth)], dy=y, scale=s)
    if k % 2:
        return out + [(1, [[-48, 48], [-60, 92], [-28, 68], [0, 100], [28, 68], [60, 92], [48, 48]]), (2, [[-16, 0], [0, -8], [16, 0]]), *[_o(e * 14, 18, 6, 5, 2) for e in (-1, 1)], *[(2, _ray(0, 0, d, 78, 96)) for d in (0, 180, 25, 155)]]
    return out + _x(20, 22, 13) + [(1, [[-44, 92], [-34, 74], [-46, 74], [-34, 56]]), (1, [[62, 92], [54, 74], [66, 74], [56, 56]])]


def _balloon(k: int = 0) -> list:
    """A hot-air balloon with an X on it, over a cloud; then higher, and the cloud is far below."""
    k %= 2
    y = (0, 14)[k]
    out = [(0, _arc(0, y + 30, 54, 56, -50, 230, 12)), (0, [[-34, y - 14], [-14, y - 52]]), (0, [[34, y - 14], [14, y - 52]]), (2, [[-16, y - 52], [16, y - 52], [12, y - 76], [-12, y - 76], [-16, y - 52]]), *_x(0, y + 32, 25)]
    cloud = lambda x, b, s: [[x - 34 * s, b], [x - 30 * s, b + 14 * s], [x - 10 * s, b + 24 * s], [x + 12 * s, b + 18 * s], [x + 32 * s, b + 10 * s], [x + 34 * s, b], [x - 34 * s, b]]   # noqa: E731
    return out + ([(2, cloud(-58, -98, .7)), (2, cloud(58, -90, .6)), (1, [[80, 10], [80, 60]]), (1, [[68, 46], [80, 62], [92, 46]])] if k else [(2, cloud(-62, -66, 1)), (2, cloud(66, -20, .8))])


def _dial(k: int = 0) -> list:
    """The gauge the song keeps asking about: five of ten, nearly, and right over on X."""
    k %= 3
    a = (90, 48, 18)[k]
    out = [(0, _arc(0, -34, 92, 92, 0, 180, 14)), (0, [[-92, -34], [92, -34]]), *[(2, _ray(0, -34, d, 76, 90)) for d in (30, 60, 90, 120, 150, 180)], (1, _ray(0, -34, a, 0, 70)), _o(0, -34, 9, 6, 1), *_x(60, -14, 9)]
    return out + ([(1, _ray(0, -34, d, 100, 116)) for d in (0, 18, 36)] if k == 2 else [])


def _pot(k: int = 0) -> list:
    """A teapot, then the teapot pouring."""
    k %= 2
    pot = [(0, _arc(0, 0, 42, 34, 50, 490, 13)), (0, [[40, -4], [60, 8], [76, 34], [86, 30]]), (0, [[-40, 14], [-68, 18], [-66, -16], [-38, -12]]), (2, [[-24, 30], [24, 30]]), (2, _arc(0, 42, 7, 7, 0, 360, 5)), *_x(0, -2, 13)]
    cup = [(1, [[34, -46], [40, -84], [76, -84], [82, -46], [34, -46]]), (1, [[82, -54], [96, -60], [80, -74]]), (1, [[26, -92], [92, -92]])]
    if k:
        return _all(pot, turn=-26, dx=-34, dy=30) + cup + [(2, [[49, 24], [57, 4], [58, -46]])]
    return _all(pot, dx=-20, dy=10) + cup + [(2, [[50, -36], [56, -24], [50, -12]]), (2, [[66, -36], [72, -24], [66, -12]])]


def _scores(k: int = 0) -> list:
    """The scoreboard: X, that is ten, against O, that is nil; then the lamps come on round it."""
    out = [(0, _rect(92, 48, 0, 10)), (0, [[0, -38], [0, 58]]), (0, [[-60, -38], [-60, -92]]), (0, [[60, -38], [60, -92]]), *_x(-46, 10, 24), (2, _arc(46, 10, 24, 28, 90, 450, 9))]
    lamps = [(-92, 80), (-46, 80), (0, 80), (46, 80), (92, 80)]
    return out + ([(2, _ray(a, 66, d, 0, 18)) for a, _ in lamps for d in (60, 120)] if k % 2 else [_o(0, -72, 14, 6, 2), *_x(0, -72, 7, 2)])


def _lens(k: int = 0) -> list:
    """A magnifying glass going over the ground: dots, then an X much too big for it."""
    k %= 2
    x, y = ((-26, 20), (16, 22))[k]
    out = [(0, _arc(x, y, 52, 52, -45, 315, 15)), (0, [[x + 37, y - 37], [x + 78, y - 78], [x + 70, y - 88], [x + 30, y - 46]])]
    if k:
        return out + _x(x, y, 32) + [(2, _arc(x, y, 42, 42, 110, 160, 3)), *_dash([[-96, -60], [-80, -52], [-66, -44], [-52, -34]])]
    return out + [(2, _arc(x, y, 42, 42, 110, 160, 3)), *_dash([[-100, -76], [-84, -72], [-70, -66], [-54, -62]]), *_x(74, 58, 12), (1, _arc(x - 14, y - 6, 9, 13, 0, 360, 5)), (1, _arc(x + 14, y + 8, 9, 13, 0, 360, 5))]


def _drip(k: int = 0) -> list:
    """A shirt with an X on it on the line, dripping."""
    k %= 2
    shirt = [[-26, 58], [-66, 36], [-54, 6], [-38, 14], [-38, -54], [38, -54], [38, 14], [54, 6], [66, 36], [26, 58], [0, 46], [-26, 58]]
    drops = (((-26, -66), (6, -78), (30, -66)), ((-26, -86), (-8, -66), (18, -88), (34, -76)))[k]
    return [(2, [[-100, 72], [0, 62], [100, 72]]), (0, shirt), *_x(0, -6, 21), *[(2, [[a, 74], [a, 50]]) for a in (-24, 24)], *[(2, [[a, b], [a - 5, b - 13], [a + 5, b - 13], [a, b]]) for a, b in drops]]


def _wings(k: int = 0) -> list:
    """A shoe with a wing on its heel: down, then up."""
    k %= 2
    shoe = [[-52, 34], [-58, -42], [-52, -56], [84, -56], [88, -36], [56, -18], [16, 4], [2, 34], [-52, 34]]
    wing = ([[-54, 8], [-98, 34], [-84, 12], [-96, 2], [-82, -10], [-54, -8]], [[-50, 14], [-88, 92], [-66, 72], [-60, 88], [-46, 62], [-36, 70], [-26, 34]])[k]
    return [(0, shoe), (0, [[-58, -40], [88, -40]]), *_x(-24, 2, 13), *[(2, [[a, b], [a + 12, b + 14]]) for a, b in ((20, -12), (36, -20), (52, -28))], (1, wing), *([(2, [[a, -88], [a + 26, -88]]) for a in (-60, -10, 40)] if k else [(2, [[-80, -72], [90, -72]])])]


def _tape(k: int = 0) -> list:
    """X runs at the finishing tape, and through it."""
    k %= 2
    posts = [(2, [[a, -92], [a, 70]]) for a in (-90, 90)] + [(2, [[-90, 70], [-90, 94], [90, 94], [90, 70], [-90, 70]]), *[(2, [[a, 70], [a + 22, 94]]) for a in (-68, -22, 24, 68)]]
    if k:
        return posts + _somebody(0, -20, 0.8, lh=(-68, 80), rh=(68, 80), lf=(-64, -60), rf=(50, -84)) + [(1, [[-90, -4], [-66, 6], [-44, -10]]), (1, [[90, -4], [66, 6], [44, -10]])]
    return posts + _somebody(-34, -26, 0.72, lh=(-60, 40), rh=(50, 70), lf=(-64, -50), rf=(36, -84)) + [(1, [[8, -8], [90, -8]])]


def _jack(k: int = 0) -> list:
    """X springs out of a box."""
    k %= 2
    y = (-2, 26)[k]
    coil = [[(-14, 14)[i % 2], -40 + (y + 6) * i / 5] for i in range(6)]
    out = [(1, _rect(44, 28, 0, -68)), *_x(0, -68, 15, 2), (1, [[44, -40], [74, -10 - 12 * k], [66, 2 - 12 * k]]), (2, coil)]
    return out + _somebody(0, y + 26, (0.5, 0.62)[k], lf=(-34, -58), rf=(34, -58)) + ([(2, _ray(0, 44, d, 84, 100)) for d in (10, 170, 35, 145)] if k else [])


def _crossing(k: int = 0) -> list:
    """The sign at the level crossing, its two lamps taking turns, the bar coming down."""
    k %= 2
    arm = lambda t: _all([(0, _rect(70, 10))], turn=t, dy=44)                                    # noqa: E731
    out = arm(38) + arm(-38) + [(2, [[0, 16], [0, -92]]), (2, [[-34, -14], [34, -14]]), (1, _arc(-34, -14, 15, 15, 0, 360, 8)), (1, _arc(34, -14, 15, 15, 0, 360, 8)), (2, [[-24, -92], [24, -92]])]
    out += _x((-34, 34)[k], -14, 9, 1) + [(1, _ray((-34, 34)[k], -14, d, 20, 34)) for d in ((120, 180, 240) if not k else (60, 0, 300))]
    return out + [(0, [[0, -56], _ray(0, -56, (24, 2)[k], 0, 98)[1]])]


def _regalia(k: int = 0) -> list:
    """The crown itself, an X on its band, on a cushion; then it shines."""
    k %= 2
    out = [(0, [[-62, -30], [-80, 48], [-42, 14], [0, 74], [42, 14], [80, 48], [62, -30], [-62, -30]]), (0, [[-62, -30], [-62, -52], [62, -52], [62, -30]]), *[_o(a, b, 7, 5, 1) for a, b in ((-80, 56), (0, 82), (80, 56))], *_x(0, -2, 15), *[(1, [[a - 7, -41], [a, -34], [a + 7, -41], [a, -48], [a - 7, -41]]) for a in (-34, 0, 34)]]
    return out + ([(2, _ray(0, 0, d, 96, 116)) for d in (15, 50, 90, 130, 165)] if k else [(2, [[-92, -62], [-70, -92], [70, -92], [92, -62], [70, -56], [-70, -56], [-92, -62]])])


def _prickly(k: int = 0) -> list:
    """A cactus and a balloon: they will never get on. On the second step there is only the string and the bang."""
    k %= 2
    cactus = [[-66, -70], [-66, -10], [-86, -10], [-90, 20], [-78, 20], [-76, 4], [-66, 4], [-66, 50], [-50, 64], [-34, 50], [-34, -8], [-24, -8], [-22, 14], [-10, 14], [-12, -24], [-34, -24], [-34, -70]]
    out = [(0, cactus), (2, [[-78, -70], [-22, -70], [-30, -94], [-70, -94], [-78, -70]]), *[(2, [[-56, b], [-46, b + 8]]) for b in (-40, -6, 28)]]
    if k:
        return out + [(1, [[40 + (52, 26)[i % 2] * math.cos(math.pi * i / 7), 30 + (52, 26)[i % 2] * math.sin(math.pi * i / 7)] for i in range(15)]), (2, [[40, -4], [48, -36], [36, -66], [44, -94]])]
    return out + [(1, _arc(42, 34, 36, 44, -90, 270, 12)), (1, [[42, -10], [34, -20], [50, -20], [42, -10]]), (2, [[42, -20], [48, -44], [38, -68], [44, -94]]), *[_o(a, 40, 4, 4, 2) for a in (30, 54)], (2, [[30, 18], [42, 24], [54, 18]])]


def _seesaw(k: int = 0) -> list:
    """X and O on a seesaw: X stays down, then goes up."""
    t = (16, -16)[k % 2]
    end = lambda a: (a * math.cos(math.radians(t)), -44 + a * math.sin(math.radians(t)))          # noqa: E731
    (ax, ay), (bx, by) = end(-72), end(72)
    return [(2, [[-24, -90], [0, -46], [24, -90], [-24, -90]]), (2, [[*end(-98)], [*end(98)]])] + _somebody(ax + 4, ay + 46, 0.52) + [(1, _arc(bx, by + 34, 30, 30, 90, 450, 10)), *[_o(bx + e, by + 40, 4, 4, 2) for e in (-9, 9)], (2, [[bx - 8, by + 22], [bx, by + 18], [bx + 8, by + 22]])] + \
        ([(1, [[ax, 62 + 14], [ax, 100]]), (1, [[ax - 10, 90], [ax, 100], [ax + 10, 90]])] if k % 2 else [])


def _flags(k: int = 0) -> list:
    """Two chequered flags crossed: the sticks are the X; the cloths ripple."""
    k %= 2
    out = []
    for s in (-1, 1):
        w = (6, -6)[k] * s
        out += [(2, [[s * -58, -92], [s * 40, 84]]), (0, [[s * 40, 84], [s * 66, 88 + w], [s * 98, 72], [s * 72, 20], [s * 40, 34 - w], [s * 13, 34], [s * 40, 84]])]
        out += [(1, [[s * 27, 58], [s * 85, 48]]), (1, [[s * 66, 86 + w], [s * 42, 34 - w]]), (1, [[s * 82, 78], [s * 56, 26]])]
    return out + ([(2, _ray(0, -4, 90, 30, 50))] if k else [])


def _croc(k: int = 0) -> list:
    """A crocodile, its mouth shut and then wide open."""
    k %= 2
    a = (6, 30)[k]
    top = [[-10, 8], [90 * math.cos(math.radians(a)), 6 + 96 * math.sin(math.radians(a))], [84 * math.cos(math.radians(a)), 22 + 96 * math.sin(math.radians(a))], [8, 34], [-14, 46], [-34, 34], [-72, 24], [-100, 40]]
    teeth = [[14 + 11 * i, (8 if i % 2 else -4) - 12] for i in range(7)]
    out = [(0, top), (0, [[-10, 8], [14, -12], [92, -14], [90, -26], [0, -34], [-60, -30], [-100, 40]]), (2, teeth), _o(-14, 34, 6, 5, 1), *[(1, [[-90 + 18 * i, 30 - 2 * i], [-80 + 18 * i, 44 - 2 * i], [-72 + 18 * i, 28 - 2 * i]]) for i in range(3)], (0, [[-46, -30], [-50, -52], [-34, -52]]), (0, [[0, -34], [0, -54], [16, -54]])]
    return out + ([(1, [[14, 0], [40, 4], [52, -2]]), *_x(70, 72, 0.1)[:0]] if k else [(2, [[-100, -66], [-70, -58], [-40, -66], [-10, -58], [20, -66], [50, -58], [80, -66]])])


def _carousel(k: int = 0) -> list:
    """A roundabout with X's riding it, up and down by turns."""
    k %= 2
    out = [(0, [[-92, 40], [0, 88], [92, 40], [-92, 40]]), (1, [[-92, 40], [-76, 26], [-61, 40], [-46, 26], [-30, 40], [-15, 26], [0, 40], [15, 26], [30, 40], [46, 26], [61, 40], [76, 26], [92, 40]]), (0, [[-92, -74], [92, -74], [78, -92], [-78, -92], [-92, -74]])]
    for i, a in enumerate((-60, 0, 60)):
        y = (-34, -4)[(i + k) % 2]
        out += [(2, [[a, 34], [a, y + 4]]), (2, [[a, y - 24], [a, -74]]), *_x(a, y, 17, 0, 22)]
    return out + [(1, [[0, 88], [0, 104], [(18, -18)[k], 98], [0, 94]])]


def _halt(k: int = 0) -> list:
    """An eight-sided sign with an open palm on it; then it flashes."""
    k %= 2
    r = (96, 88)[k]
    side = [[r * math.cos(math.radians(22.5 + 45 * i)), r * math.sin(math.radians(22.5 + 45 * i))] for i in range(9)]
    palm = [[-26, -56], [-30, -20], [-52, 8], [-42, 18], [-28, 4], [-30, 44], [-18, 46], [-14, 12], [-10, 58], [2, 58], [3, 12], [10, 50], [21, 48], [18, 8], [28, 30], [38, 26], [30, -20], [22, -56], [-26, -56]]
    return [(1, side), (2, palm)] + ([(1, _ray(0, 0, 45 * i, 98, 116)) for i in range(8)] if k else [(1, [[p[0] * .88, p[1] * .88] for p in side])])


def _hen(k: int = 0) -> list:
    """A hen; then she gets up, and there is a gold egg."""
    k %= 2
    y = (0, 22)[k]
    hen = [[-84, 40 + y], [-60, 2 + y], [-20, 6 + y], [14, 24 + y], [26, 62 + y], [48, 68 + y], [62, 50 + y], [52, 10 + y], [30, -36 + y], [-30, -42 + y], [-66, -16 + y], [-84, 40 + y]]
    out = [(2, hen), (1, [[26, 62 + y], [22, 82 + y], [36, 74 + y], [42, 88 + y], [50, 68 + y]]), (0, [[62, 54 + y], [80, 46 + y], [60, 40 + y]]), _o(46, 54 + y, 4, 4, 1), (2, [[-34, -6 + y], [-8, -22 + y], [22, -10 + y]])]
    if k:
        return out + [(0, _arc(-6, -62, 20, 26, 90, 450, 9)), *[(0, _ray(-6, -62, d, 32, 46)) for d in (0, 180, 215, 325)], *[(0, [[a, -18], [a + 2, -44], [a + 14, -46]]) for a in (26,)]]
    return out + [(0, [[-92, -30], [-70, -76], [58, -76], [84, -30]]), *[(0, [[a, -44], [a + 16, -74]]) for a in (-66, -28, 10, 48)]]


def _ring(k: int = 0) -> list:
    """A ring with a stone in it, catching the light."""
    k %= 2
    out = [(0, _arc(0, -38, 50, 50, 105, 435, 14)), (0, _arc(0, -38, 38, 38, 105, 435, 11)), (2, [[-34, 46], [-20, 66], [20, 66], [34, 46], [0, 8], [-34, 46]]), (2, [[-34, 46], [34, 46]]), (2, [[-20, 66], [-10, 46], [0, 8], [10, 46], [20, 66]])]
    return out + [(1, _ray(0, 44, d, (48, 44)[k], (62, 74)[k])) for d in ((30, 90, 150) if not k else (0, 45, 90, 135, 180))]


def _watch(k: int = 0) -> list:
    """A wristwatch, at ten o'clock exactly: an X where the ten should be; the second hand moves."""
    k %= 2
    ten = _ray(0, 0, 150, 0, 26)
    return [(0, _arc(0, 0, 58, 58, 90, 450, 16)), (0, [[-30, 50], [-24, 98], [24, 98], [30, 50]]), (0, [[-30, -50], [-24, -98], [24, -98], [30, -50]]), (0, [[58, 6], [68, 6], [68, -6], [58, -6]]), (2, ten), (2, [[0, 0], [0, 40]]), *_x(-38, 23, 8),
            *[(2, _ray(0, 0, d, 46, 54)) for d in (0, 90, 270, 30, 210, 330)], (1, _ray(0, 0, (300, 240)[k], 0, 44)), *([(1, _ray(0, 0, d, 68, 84)) for d in (135, 150, 165)] if k else [])]


def _doors(k: int = 0) -> list:
    """A sports car from the front; then both its doors go up, and they make an X with their shadows."""
    k %= 2
    out = [(0, [[-34, 18], [-24, 44], [24, 44], [34, 18]]), (0, [[-66, -36], [-70, -6], [-52, 14], [52, 14], [70, -6], [66, -36], [-66, -36]]), *[(2, _arc(s * 48, -8, 12, 7, 0, 360, 6)) for s in (-1, 1)], (1, [[-26, -14], [26, -14], [20, -26], [-20, -26], [-26, -14]]), *[(0, [[s * 62, -36], [s * 62, -54], [s * 40, -54], [s * 40, -36]]) for s in (-1, 1)]]
    if k:
        return out + [(1, [[s * 34, 20], [s * 88, 84], [s * 96, 54], [s * 56, 14]]) for s in (-1, 1)] + [(2, [[s * 46, 30], [s * 80, 72]]) for s in (-1, 1)] + [(2, _ray(0, 44, d, 14, 34)) for d in (60, 90, 120)]
    return out + [(1, [[s * 34, 18], [s * 72, 26], [s * 72, 14]]) for s in (-1, 1)] + [(2, [[-96, -62], [96, -62]])]


def _alloy(k: int = 0) -> list:
    """A wheel with a gold rim, its spokes an X inside an X."""
    k %= 2
    t = (0, 22)[k]
    out = [(2, _arc(0, 0, 94, 94, 0, 360, 18)), (0, _arc(0, 0, 72, 72, 0, 360, 14)), _o(0, 0, 14, 6, 0)]
    for d in (45, 135, 225, 315):
        out += [(0, _ray(0, 0, d + t - 10, 14, 72)), (0, _ray(0, 0, d + t + 10, 14, 72))]
    return out + [(1, _ray(0, 0, d + t, 24, 60)) for d in (0, 90, 180, 270)]


def _kite(k: int = 0) -> list:
    """A kite, its sticks an X, its tail the other way on the second step."""
    s = (1, -1)[k % 2]
    out = _all([(0, [[0, 60], [-46, 14], [0, -56], [46, 14], [0, 60]]), (1, [[0, 60], [0, -56]]), (1, [[-46, 14], [46, 14]])], turn=-30 + 8 * s, dx=18, dy=36)
    tail = [[-12, -16], [-30 - 6 * s, -34], [-22 + 8 * s, -52], [-46 - 8 * s, -68], [-40 + 6 * s, -92]]
    return out + [(2, tail), *[(1, [[x - 9, y + 6], [x + 9, y - 6], [x + 9, y + 6], [x - 9, y - 6], [x - 9, y + 6]]) for x, y in (tail[1], tail[3])], (2, [[60, -40], [84, -40 + 6 * s], [98, -28]]), (2, [[48, -64], [78, -64 + 6 * s], [92, -52]]), (2, [[-98, 70], [-70, 70 + 6 * s], [-56, 82]])]


def _reach(k: int = 0) -> list:
    """A long arm made of X's: folded up, then right across the room to press the button."""
    k %= 2
    n, w, h = ((4, 13, 44), (4, 32, 22))[k]
    x0 = -86
    a = [[x0 + w * i, (h, -h)[i % 2]] for i in range(n + 1)]
    b = [[x0 + w * i, (-h, h)[i % 2]] for i in range(n + 1)]
    x1 = x0 + w * n
    fist = [(1, _arc(x1 + 24, 0, 20, 20, 0, 360, 9)), (1, [[x1, h], [x1 + 10, 14]]), (1, [[x1, -h], [x1 + 10, -14]])]
    return [(0, a), (0, b), (2, [[-98, -60], [-98, 60]]), (2, [[-98, 0], [x0, h]]), (2, [[-98, 0], [x0, -h]]), *fist, *[_o(x0 + w * (i + .5), 0, 4, 4, 2) for i in range(n)], *([(2, _ray(88, 0, d, 4, 20)) for d in (50, 0, 310)] if k else [(2, [[20 + 0, 0], [40, 0]]), (2, _rect(8, 24, 88, 0))])]


def _loaf(k: int = 0) -> list:
    """A loaf with crosses cut in its crust; then somebody has stretched it."""
    w = (58, 96)[k % 2]
    h = (46, 28)[k % 2]
    out = [(0, [[-w, -h], [-w - 2, h * .3], [-w * .7, h], [w * .7, h], [w + 2, h * .3], [w, -h], [-w, -h]])]
    for a in ((-32, 0, 32) if k % 2 == 0 else (-60, -20, 20, 60)):
        out += _x(a, h * .3, 11, 1, 14 if k % 2 == 0 else 9)
    return out + ([(2, [[s * 44, -58], [s * 92, -58]]) for s in (-1, 1)] + [(2, [[s * 80, -48], [s * 92, -58], [s * 80, -68]]) for s in (-1, 1)] if k % 2 else [(2, [[a, 58], [a + 8, 70], [a, 82], [a + 8, 94]]) for a in (-34, 0, 30)])


def _alarm(k: int = 0) -> list:
    """An alarm clock, hopping with the noise it makes; nobody sleeps here."""
    k %= 2
    t = (-7, 7)[k]
    clock = [(0, _arc(0, -8, 58, 58, 90, 450, 15)), (1, _arc(-38, 54, 24, 20, 20, 200, 5) + [[-24, 62]]), (1, _arc(38, 54, 24, 20, -20, 160, 5) + [[60, 47]]), (0, [[-38, -54], [-54, -84]]), (0, [[38, -54], [54, -84]]), (2, [[0, 30], [0, -8], [-26, 8]]), *_x(-42, 16, 6), (2, [[0, 62], [0, 80]]), (2, [[-10, 80], [10, 80]])]
    return _all(clock, turn=t) + [(2, _arc(s * 62, 40, 30, 40, (-30 if s > 0 else 150), (40 if s > 0 else 210) + 0, 3)) for s in ((-1, 1) if k else (1, -1))][: 2] + ([(2, [[a, -96], [a + 20, -96]]) for a in (-60, 40)] if k else [])


def _clover(k: int = 0) -> list:
    """A four-leafed clover; the second time it is struck out: luck had nothing to do with it."""
    out = []
    for d in (45, 135, 225, 315):
        out += _all([(0, [[0, 6], [-26, 34], [-22, 58], [-6, 60], [0, 50], [6, 60], [22, 58], [26, 34], [0, 6]])], turn=d, dy=14)
    out += [(2, [[0, 8], [8, -40], [30, -86]])]
    return out + (_x(0, 14, 88, 1, 74) if k % 2 else [(2, _ray(0, 14, d, 34, 50)) for d in (45, 135, 225, 315)])


def _blessed(k: int = 0) -> list:
    """The clouds part, and the light comes down on X."""
    k %= 2
    out = [(2, [[-40 - 14 * k, 60], [-92, 56], [-98, 76], [-76, 92], [-52, 88], [-36 - 14 * k, 78], [-40 - 14 * k, 60]]), (2, [[40 + 14 * k, 60], [92, 56], [98, 76], [76, 92], [52, 88], [36 + 14 * k, 78], [40 + 14 * k, 60]])]
    out += _somebody(0, -40, 0.62) + [(1, [[a * .5, 84], [a * (1.3 + .3 * k), -96]]) for a in ((-50, 50) if not k else (-50, -28, 28, 50))]
    return out + ([(1, _arc(0, 24, 22, 7, 0, 360, 8))] if k else [])


def _judges(k: int = 0) -> list:
    """Three judges hold up their cards: a ten, a ten and, a moment later, a ten."""
    out = []
    for i, (a, b) in enumerate(((-64, -4), (0, 14), (64, -4))):
        if k % 2 or i < 2:
            out += [(0, _rect(27, 34, a, b + 14)), *_x(a, b + 14, 16, 1, 21), (2, [[a, b - 20], [a, -84]])]
        else:
            out += [(0, _rect(27, 34, a, -34)), (2, [[a, -68], [a, -84]])]
    return out + [(2, [[-98, -84], [98, -84]])] + ([(2, _ray(0, 28, d, 58, 74)) for d in (60, 90, 120)] if k % 2 else [])


def _week(k: int = 0) -> list:
    """A calendar page: the days crossed off, more of them on the second step."""
    k %= 2
    out = [(0, _rect(84, 72, 0, -12)), (0, [[-84, 32], [84, 32]]), *[(2, [[a, 48], [a, 76]]) for a in (-44, 44)], *[(2, [[a, 32], [a, -84]]) for a in (-42, 0, 42)], *[(2, [[-84, b], [84, b]]) for b in (-6, -46)]]
    return out + [part for a, b in [(-63, 13), (-21, 13), (21, 13), (63, 13), (-63, -26), (-21, -26), (21, -26)][: 3 + 4 * k] for part in _x(a, b, 11)]


def _present(k: int = 0) -> list:
    """A present, its ribbon an X; then the lid is off and there is snow."""
    k %= 2
    out = [(1, _rect(54, 40, 0, -50)), *_x(0, -50, 38, 0, 40)]
    if not k:
        return out + [(1, _rect(64, 11, 0, 2)), (0, [[0, 13], [-34, 44], [-44, 22], [0, 13], [34, 44], [44, 22], [0, 13]]), *[(2, _ray(a, 70, d, -12, 12)) for a in (-70, 70) for d in (30, 90, 150)]]
    return out + _all([(1, _rect(64, 10)), (0, [[0, 10], [-24, 32], [-32, 16], [0, 10], [24, 32], [32, 16], [0, 10]])], turn=-24, dx=44, dy=36) + [(2, _ray(a, b, d, -13, 13)) for a, b in ((-60, 74), (-18, 30), (-80, 20), (-10, 88)) for d in (30, 90, 150)]


def _podium(k: int = 0) -> list:
    """X on the top step, and an O on each of the others."""
    k %= 2
    out = [(0, [[-96, -92], [-96, -46], [-32, -46], [-32, -20], [32, -20], [32, -62], [96, -62], [96, -92], [-96, -92]]), (1, [[-6, -44], [2, -38], [2, -70]]), _o(-64, -26, 18, 8, 2), _o(64, -42, 18, 8, 2)]
    return out + _somebody(0, 40 + 6 * k, 0.62, lh=(-56 - 10 * k, 84 - 34 * k), rh=(56 + 10 * k, 84 - 34 * k), crown=1 if k else None) + ([] if k else [(2, _ray(0, 46, d, 70, 88)) for d in (0, 180, 30, 150)])


def _keys(k: int = 0) -> list:
    """A house, and a key going into its door."""
    k %= 2
    x = (0, -26)[k]
    out = [(0, [[-94, 14], [-40, 72], [14, 14], [-94, 14]]), (0, [[-82, 14], [-82, -74], [2, -74], [2, 14]]), (2, [[-54, -74], [-54, -22], [-26, -22], [-26, -74]]), *_x(-40, 34, 12), (2, _rect(9, 9, -68, -8))]
    return out + [(1, _arc(72 + x, -34, 22, 22, 180, 540, 9)), (1, [[50 + x, -34], [4 + x, -34], [4 + x, -48]]), (1, [[18 + x, -34], [18 + x, -46]]), _o(78 + x, -34, 6, 5, 1)] + ([(2, _ray(-20, -34, d, 8, 20)) for d in (120, 240)] if k else [])


def _sizes(k: int = 0) -> list:
    """A shirt with XL on it; then it is XXL, and so is the shirt."""
    k %= 2
    s = (0.72, 1.0)[k]
    shirt = [[-28, 66], [-92, 40], [-78, 0], [-56, 10], [-56, -78], [56, -78], [56, 10], [78, 0], [92, 40], [28, 66], [0, 50], [-28, 66]]
    out = _all([(0, shirt)], scale=s)
    if k:
        return out + _x(-28, -14, 13, 1, 24) + _x(6, -14, 13, 1, 24) + [(1, [[27, 10], [27, -38], [44, -38]]), *[(2, [[s * 98, -60], [s * 80, -60]]) for s in (-1, 1)], *[(2, [[s * 90, -50], [s * 98, -60], [s * 90, -70]]) for s in (-1, 1)]]
    return out + _x(-13, -12, 11, 1, 18) + [(1, [[9, 6], [9, -30], [24, -30]]), (2, [[-80, -84], [80, -84]])]


def _family(k: int = 0) -> list:
    """The family portrait: two big X's and a small one, in a gold frame; the small one jumps."""
    k %= 2
    out = [(0, _rect(98, 82)), (0, _rect(88, 72))]
    return out + _somebody(-48, 4, 0.52, role=2, face=1) + _somebody(48, 4, 0.52, role=2, face=1) + _x(0, (-36, -8)[k], 14, 1, 20)


def _marks(k: int = 0) -> list:
    """A report with the top mark on it; then the flat cap goes up in the air."""
    k %= 2
    out = [(2, [[-66, 74], [-66, -90], [46, -90], [46, 48], [20, 74], [-66, 74]]), (2, [[20, 74], [20, 48], [46, 48]]), (1, [[-48, -14], [-24, 50], [0, -14]]), (1, [[-38, 8], [-10, 8]]), (1, [[24, 0], [24, 28]]), (1, [[10, 14], [38, 14]]), *[(2, [[-48, b], [28, b]]) for b in (-36, -54, -72)]]
    if k:
        return _all(out, dx=-14, dy=-8) + _all([(0, [[-44, 0], [0, 20], [44, 0], [0, -20], [-44, 0]]), (0, [[-22, -10], [-22, -30], [0, -40], [22, -30], [22, -10]]), (0, [[0, 0], [36, -8], [36, -34]])], turn=16, dx=62, dy=62, scale=.8)
    return out + [(0, _arc(66, -60, 22, 22, 0, 360, 9)), (0, [[56, -80], [50, -100], [66, -90], [82, -100], [76, -80]])]


def _piles(k: int = 0) -> list:
    """Piles of coins, each higher than the last; then a tick over them."""
    k %= 2
    out = []
    for a, n in ((-62, 1 + k), (0, 3 + k), (62, 5 + k)):
        n = min(n, 5)
        out += [(0, _arc(a, -84 + 17 * n, 27, 9, 0, 360, 8)), (0, [[a - 27, -84 + 17 * n], [a - 27, -84], [a, -93], [a + 27, -84], [a + 27, -84 + 17 * n]])] + [(0, [[a - 27, -84 + 17 * i], [a, -93 + 17 * i], [a + 27, -84 + 17 * i]]) for i in range(1, n)]
    return out + ([(1, [[-52, 56], [-22, 28], [46, 96]])] if k else _x(62, 48, 13))


def _bulb(k: int = 0) -> list:
    """A light bulb whose wire is an X; then it is on."""
    k %= 2
    out = [(0 if k else 2, _arc(0, 22, 52, 52, -55, 235, 13)), (2, [[-30, -20], [-20, -46], [20, -46], [30, -20]]), *[(2, [[-19, b], [19, b - 6]]) for b in (-56, -68)], (2, [[-10, -84], [10, -84]]), (1, [[-14, -46], [22, 40]]), (1, [[14, -46], [-22, 40]])]
    return out + ([(0, _ray(0, 22, d, 64, 84)) for d in (0, 30, 60, 90, 120, 150, 180)] if k else [])


def _bonbon(k: int = 0) -> list:
    """A car that is a sweet in its wrapper, stripes and all; the wheels are humbugs."""
    k %= 2
    d = (0, 12)[k]
    out = [(1, _arc(0, 6, 56, 34, 0, 360, 13)), *[(1, [[s * 56, 6], [s * 94, 34 - d], [s * 84, 6], [s * 94, -22 + d], [s * 56, 6]]) for s in (-1, 1)], *[(2, [[a, 38 - abs(a) * .3], [a - 14, 6], [a, -26 + abs(a) * .3]]) for a in (-24, 6, 36)]]
    for a in (-34, 34):
        out += [_o(a, -44, 19, 9, 2), *_x(a, -44, 10, 1, 10 - 4 * k)]
    return out + [(2, [[-98, b], [-98 + 20, b]]) for b in ((-60, -44) if k else (-60,))]


def _nobody(k: int = 0) -> list:
    """X running flat out, and nobody behind it at all: only its own dust."""
    k %= 2
    legs = (dict(lf=(-70, -48), rf=(46, -84)), dict(lf=(-20, -84), rf=(76, -44)))[k]
    puff = lambda x, y, r: (2, _arc(x, y, r, r * .8, 0, 300, 5))                                  # noqa: E731
    return _somebody(32, 0, 0.82, lh=(-66, 46), rh=(48, 84), **legs, turn=-8) + [puff(-52, -66, 13), puff(-76, -60, 10), *([puff(-92, -46, 7)] if k else [])] + [(1, [[-98, b], [-98 + c, b]]) for b, c in ((50, 40), (24, 56 - 20 * k), (-4, 34 + 14 * k))]


def _orchard(k: int = 0) -> list:
    """An apple, and a bee coming to see it."""
    k %= 2
    x, y = ((58, 66), (46, 42))[k]
    apple = [[-20, 40], [-48, 48], [-74, 24], [-72, -26], [-46, -70], [-20, -62], [6, -70], [32, -26], [34, 24], [8, 48], [-20, 40]]
    bee = [(0, _arc(0, 0, 21, 14, 0, 360, 9)), *[(2, [[a, 13], [a, -13]]) for a in (-7, 5)], (2, _arc(-4, 22, 8, 12, 250, 610, 6)), (2, _arc(9, 22, 8, 12, 290, 650, 6)), (0, [[-21, 0], [-30, 0]])]
    return [(1, apple), (0, [[-20, 40], [-16, 64], [-6, 78]]), (0, [[-16, 60], [-38, 78], [-52, 66], [-16, 60]]), (2, _arc(-20, -8, 38, 38, 130, 175, 3))] + _all(bee, dx=x, dy=y, turn=(-12, 14)[k]) + _dash([[x + 32, y - 8], [x + 42, y - 24], [x + 34, y - 40], [x + 20, y - 46]][:2 + 2 * (1 - k)])


def _ringing(k: int = 0) -> list:
    """An old telephone, its receiver jumping."""
    k %= 2
    y, t = ((40, 0), (56, 9))[k]
    base = [(2, [[-34, 26], [-58, -56], [-62, -76], [62, -76], [58, -56], [34, 26], [-34, 26]]), (1, _arc(0, -26, 27, 27, 0, 360, 11)), *_x(0, -26, 11, 0)]
    top = _all([(0, [[-76, -8], [-72, 16], [-40, 28], [40, 28], [72, 16], [76, -8], [46, -8], [40, 6], [-40, 6], [-46, -8], [-76, -8]])], dy=y, turn=t)
    return base + top + [(1, _arc(s * 70, 60, 26 + b, 30 + b, *((-25, 45) if s > 0 else (205, 135)), 3)) for s in (-1, 1) for b in ((6, 20) if k else (10,))]


def _letterbox(k: int = 0) -> list:
    """A letterbox nobody has opened: it is full; then there is a cobweb on it."""
    k %= 2
    out = [(0, _arc(-52, 24, 24, 28, 180, 0, 7) + [[-28, -30], [-76, -30], [-76, 24]]), (0, [[-52, 52], [50, 52], [64, 44], [72, 24], [72, -30], [-28, -30]]), (2, [[-8, -30], [-8, -94]]), (2, [[10, -30], [10, -94]]), (1, [[34, 20], [34, 74], [54, 74], [54, 60], [34, 60]])]
    if k:
        web = [(2, _ray(-98, 94, d, 0, 62)) for d in (-5, -30, -58, -85)]
        return out + web + [(2, [[-98 + r * math.cos(math.radians(d)), 94 + r * math.sin(math.radians(d))] for d in (-5, -30, -58, -85)]) for r in (24, 46)] + _x(-52, 6, 12)
    letter = [(2, _rect(24, 15)), (1, [[-24, 15], [0, -2], [24, 15]])]
    return out + _all(letter, dx=-74, dy=14, turn=12, scale=.9) + _all(letter, dx=-80, dy=-52, turn=-14, scale=.9)


def _weigh(k: int = 0) -> list:
    """A horse, much too big for the scales it is standing on: the needle goes right round to X."""
    k %= 2
    horse = [[-52, 34], [-56, -18], [-44, -18], [-38, 6], [16, 6], [22, -18], [34, -18], [34, 26], [50, 52], [70, 44], [74, 56], [54, 78], [44, 88], [38, 74], [14, 40], [-52, 34]]
    out = [(0, horse), (0, [[-52, 34], [-72, 24], [-74, -4]]), (1, [[38, 74], [22, 66], [14, 40]]), _o(54, 66, 3, 4, 2)]
    return out + [(2, [[-78, -22], [78, -22], [70, -36], [-70, -36], [-78, -22]]), (2, _arc(0, -64, 28, 28, 0, 360, 11)), (1, _ray(0, -64, (120, 30)[k], 0, 22)), (2, [[-46, -94], [46, -94]])] + ([(1, _ray(0, -64, d, 34, 46)) for d in (0, 30, 180, 150)] if k else [])


def _chilly(k: int = 0) -> list:
    """Shorts, in the snow."""
    k %= 2
    shorts = [[-54, 40], [54, 40], [66, -44], [12, -50], [0, -6], [-12, -50], [-66, -44], [-54, 40]]
    flakes = (((-84, 74), (0, 78), (82, 66), (-86, -78), (84, -80)), ((-78, 58), (30, 82), (88, 40), (-40, -82), (60, -76)))[k]
    return _all([(0, shorts), (1, [[-56, 26], [56, 26]]), (1, [[0, 40], [0, 26]]), (1, [[-34, 10], [-46, -36]]), (1, [[34, 10], [46, -36]])], turn=(-5, 5)[k]) + [(2, _ray(a, b, d, -12, 12)) for a, b in flakes for d in (30, 90, 150)]


def _polo(k: int = 0) -> list:
    """A tortoise in a polo neck, and the sun out; on the second step the neck is longer still."""
    k %= 2
    h = (26, 48)[k]
    neck = [(1, [[30, -30], [34, h], [58, h], [62, -30]]), *[(1, [[33, b], [59, b]]) for b in range(-14, h, 14)]]
    out = [(0, _arc(-22, -40, 58, 56, 0, 180, 8)), (0, [[-52, -40], [-38, 0], [-6, 0], [8, -40]]), (0, [[-38, 0], [-30, 14]]), (0, [[-6, 0], [-14, 14]]), *[(0, [[a, -40], [a - 4, -66], [a + 16, -66], [a + 16, -40]]) for a in (-62, 6)], *neck, (0, _arc(48, h + 16, 19, 16, 0, 360, 7)), _o(54, h + 20, 3, 3, 2), (0, [[-80, -40], [-94, -50]])]
    return out + [(2, _arc(-70, 70, 16, 16, 0, 360, 7)), *[(2, _ray(-70, 70, d, 22, 32)) for d in ((0, 90, 180, 270) if not k else (45, 135, 225, 315))]]


def _learner(k: int = 0) -> list:
    """A learner's plate; then it is crossed out."""
    k %= 2
    plate = [(2, _rect(66, 66)), (1, [[-26, 42], [-26, -40], [32, -40], [32, -22], [-8, -22], [-8, 42], [-26, 42]])]
    if k:
        return _all(plate, scale=.9, turn=-6) + _x(0, 0, 88, 0)
    return plate + [_o(a, b, 5, 5, 2) for a in (-54, 54) for b in (-54, 54)]


def _flown(k: int = 0) -> list:
    """A birdcage with its bird in; then the door is open and the bird is out."""
    k %= 2
    out = [(2, _arc(-14, 20, 48, 48, 0, 180, 9)), (2, [[-62, 20], [-62, -70], [34, -70], [34, 20], [-62, 20]]), *[(2, [[a, 20 + math.sqrt(max(0, 48 ** 2 - (a + 14) ** 2))], [a, -70]]) for a in ((-42, -14, 14) if not k else (-42, -14))], (2, [[-14, 68], [-14, 84]]), (2, [[-72, -80], [44, -80]])]
    bird = [(0, [[-26, 6], [-10, -10], [10, -10], [20, 4], [30, 6], [20, 12], [8, 16], [-26, 6]])]
    if k:
        return out + [(1, [[34, 6], [66, 18], [66, -42], [34, -54]])] + _all(bird + [(0, [[-4, 6], [-20, 34], [6, 14]])], dx=74, dy=66, turn=16) + _dash([[40, 34], [48, 42], [56, 48], [60, 52]], 0)
    return out + _all(bird, dx=-14, dy=-28) + [(1, [[-40, -40], [12, -40]])]


def _supper(k: int = 0) -> list:
    """A bowl of noodles and two chopsticks, crossed."""
    k %= 2
    out = [(1, _arc(0, -10, 74, 66, 180, 360, 11) + [[-74, -10]]), (1, [[-28, -76], [-24, -88], [24, -88], [28, -76]])]
    noodles = [[-60 + 15 * i, (4, -8)[(i + k) % 2] + 2] for i in range(9)]
    sticks = [(0, [[-60, 90], [46, 0]]), (0, [[60, 90], [-46, 0]])] if not k else [(0, [[-30, 96], [28, 0]]), (0, [[46, 96], [-14, 0]])]
    return out + [(2, noodles), *sticks, *([(2, [[2, 42], [-6, 26], [4, 12], [-2, 0]]), (2, [[16, 42], [10, 26], [18, 12], [14, 0]])] if k else [(2, [[a, 26], [a + 7, 38], [a, 50]]) for a in (-74, 70)])]


def _strut(k: int = 0) -> list:
    """X in dark glasses, going past as if it owned the pavement."""
    k %= 2
    pose = (dict(lf=(-60, -76), rf=(36, -84), lh=(-60, 40), rh=(60, 78)), dict(lf=(-26, -84), rf=(66, -70), lh=(-62, 78), rh=(64, 36)))[k]
    return _somebody(0, 0, 0.94, shades=True, face=1, **pose) + [(2, [[-96, -88], [96, -88]]), *[(2, _ray((-72, 72)[k], 80, d, 0, 14)) for d in (0, 90, 180, 270)]]


def _stitch(k: int = 0) -> list:
    """A patch sewn on with cross-stitch; the needle has got further on the second step."""
    k %= 2
    out = [(1, [[-66, 62], [58, 66], [64, -58], [-60, -66], [-66, 62]])]
    spots = [(-62, 30), (-62, -4), (-60, -36), (-30, -64), (4, -62), (36, -60), (62, -30), (62, 4), (60, 36)][: 5 + 4 * k]
    for a, b in spots:
        out += _x(a, b, 9, 0)
    a, b = ((36, -60), (40, 66))[k]
    needle = [(2, [[a, b], [a + 34, b + (-26, 20)[k]], [a + 40, b + (-24, 26)[k]], [a + 32, b + (-16, 26)[k]], [a, b]]), (0, [[a + 38, b + (-26, 24)[k]], [a + 50, b + (-6, 0)[k]], [a + 42, b + (14, -24)[k]], [a + 54, b + (30, -46)[k]]])]
    return out + needle + _x(0, 0, 26, 2)


def _chopper(k: int = 0) -> list:
    """A helicopter, its blades going round."""
    k %= 2
    out = [(0, _arc(-24, -10, 46, 36, 0, 360, 13)), (0, [[18, 4], [84, 14], [88, 34], [96, 34], [96, 4], [20, -18]]), (2, [[-66, -4], [-34, -4], [-34, 24]]), (2, [[-24, 26], [-24, 46]]), (0, [[-68, -66], [22, -66], [32, -58]]), *[(0, [[a, -44], [a - 4, -66]]) for a in (-42, -4)], *_x(2, -12, 10)]
    return out + ([(2, _arc(-24, 48, 74, 9, 0, 360, 9))] if k else [(2, [[-98, 46], [50, 50]]), (2, [[-90, 54], [42, 42]])]) + _x(92, 24, (12, 7)[k], 2, (5, 13)[k])


def _pair(k: int = 0) -> list:
    """Two rings, side by side and then through each other."""
    d = (54, 32)[k % 2]
    out = [(0, _arc(-d, -8, 44, 44, 90, 450, 14)), (0, _arc(-d, -8, 34, 34, 90, 450, 10)), (2, _arc(d, -8, 44, 44, 90, 450, 14)), (2, _arc(d, -8, 34, 34, 90, 450, 10))]
    return out + ([(1, _ray(0, 46, a, 6, 34)) for a in (45, 90, 135)] if k % 2 else [(1, [[d - 14, 38], [d, 62], [d + 14, 38]])])


def _cake(k: int = 0) -> list:
    """A cake in three tiers and two X's on top; then they jump."""
    k %= 2
    y = (54, 64)[k]
    out = [(0, _rect(76, 18, 0, -76)), (0, _rect(54, 18, 0, -40)), (0, _rect(32, 18, 0, -4)), (2, [[-76 + 19 * i, (-58, -68)[i % 2]] for i in range(9)]), (2, [[-54 + 18 * i, (-22, -32)[i % 2]] for i in range(7)])]
    for a, r in ((-18, 1), (18, 2)):
        out += [*_x(a, y - 10, 12, r, 22), _o(a, y + 14, 7, 5, r)]
    return out + ([(1, _ray(0, 60, d, 44, 60)) for d in (0, 40, 140, 180)] if k else [])


def _wellies(k: int = 0) -> list:
    """A pair of wellington boots, jumping in a puddle."""
    k %= 2
    y = (0, 22)[k]
    boot = lambda x, b, t: _all([(1, [[-20, 56], [18, 56], [18, -10], [48, -24], [52, -46], [-20, -46], [-20, 56]]), (0, [[-20, 40], [18, 40]]), *_x(-1, 12, 9, 0)], dx=x, dy=b, turn=t, scale=.9)   # noqa: E731
    out = boot(-56, y, (0, 8)[k]) + boot(26, y + (0, 8)[k], (0, -8)[k]) + [(2, _arc(0, -64, 90, 20, 0, 360, 13))]
    return out + ([(2, _ray(a, -56, d, 14, 34)) for a, ds in ((-70, (100, 140)), (70, (40, 80))) for d in ds] if k else [])


def _stage(k: int = 0) -> list:
    """The curtain, and X in the light when it opens."""
    k %= 2
    w = (6, 58)[k]
    out = [(1, [[-98, 82], [98, 82]]), (1, [[-98, 82], [-98, -66], [-w - 8, -66], [-w, 0], [-w - 14 * k, 82]]), (1, [[98, 82], [98, -66], [w + 8, -66], [w, 0], [w + 14 * k, 82]]), (0, [[-100, -72], [100, -72], [90, -92], [-90, -92], [-100, -72]])]
    if k:
        return out + _somebody(0, -14, 0.58) + [(2, [[-10, 82], [-40, -66]]), (2, [[10, 82], [40, -66]])]
    return out + [(1, [[s * a, 82], [s * (a + 4), -66]]) for s in (-1, 1) for a in (34, 66)] + [(2, _arc(0, -10, 28, 28, 0, 360, 9))]


def _ground(k: int = 0) -> list:
    """A stadium with its floodlights on, and X on the centre spot."""
    k %= 2
    out = [(0, _arc(0, -34, 96, 42, 0, 360, 13)), (0, _arc(0, -38, 60, 22, 0, 360, 9)), (0, [[-96, -34], [-90, -2]]), (0, [[96, -34], [90, -2]]), (0, _arc(0, -2, 90, 30, 180, 0, 7))]
    for s in (-1, 1):
        out += [(2, [[s * 66, 18], [s * 66, 60]]), (2, _rect(15, 9, s * 66, 69)), *[(1, _ray(s * 60, 58, (270 - s * a), 8, 60)) for a in ((14, 40) if k else (26,))]]
    return out + _x(0, -38, 9, 1) + ([(2, _ray(s * 66, 69, d, 20, 30)) for s in (-1, 1) for d in (60, 120)] if k else [])


def _hoop(k: int = 0) -> list:
    """The shot: on its way, and in. The net is all X's."""
    k %= 2
    out = [(2, _rect(56, 38, 0, 44)), (2, _rect(18, 13, 0, 32)), (1, _arc(0, 6, 32, 8, 0, 360, 10)), (2, [[-32, 6], [-10, -20], [14, -48]]), (2, [[32, 6], [10, -20], [-14, -48]]), (2, [[-10, 0], [-24, -20], [-8, -48]]), (2, [[10, 0], [24, -20], [8, -48]])]
    x, y = ((-74, -30), (0, -74))[k]
    out += [_o(x, y, 21, 10, 0), (0, _arc(x - 24, y, 18, 20, -50, 50, 3)), (0, _arc(x + 24, y, 18, 20, 130, 230, 3))]
    return out + (_dash([[-84, -64], [-86, -80], [-80, 0], [-70, 24], [-56, 48], [-40, 62]], 0)[:2] if not k else [(0, _ray(0, 20, d, 78, 96)) for d in (20, 160, 200, 340)])


def _popper(k: int = 0) -> list:
    """A party popper going off, and what comes out of it is X's and O's."""
    k %= 2
    out = [(1, [[-92, -92], [-54, -22], [-18, -58], [-92, -92]]), (1, [[-76, -62], [-60, -78]]), (0, _arc(-36, -40, 27, 12, -45, 315, 7))]
    bits = ((-10, 6), (30, -14), (6, 48), (54, 26))if not k else ((-8, 34), (40, -20), (4, 84), (74, 24), (42, 62), (84, 84))
    for i, (a, b) in enumerate(bits):
        out += _x(a, b, 11, (0, 2)[i % 2]) if i % 3 != 2 else [_o(a, b, 11, 6, 1)]
    return out + [(2, [[-24, -26], [0, -10], [2, 12], [22, 20]] if not k else [[-24, -26], [6, -6], [8, 20], [34, 26], [40, 44]])]


def _dig(k: int = 0) -> list:
    """X with a spade: into the ground, and up with a heap of it."""
    k %= 2
    ground = [(2, [[-100, -72], [10, -72], [22, -96], [70, -96], [82, -72], [100, -72]])]
    man = _somebody(-34, -2, 0.78, lh=(-34, 70), rh=(76, 20), rf=(46, -84))
    if k:
        return ground + man + [(1, [[-8, 0], [58, 40]]), (1, [[58, 40], [70, 62], [90, 60], [92, 42], [76, 30], [58, 40]]), *[(2, [[a, b], [a + 7, b + 8], [a + 14, b]]) for a, b in ((62, 78), (80, 86), (74, 68))]]
    return ground + man + [(1, [[4, 46], [44, -50]]), (1, [[34, -54], [54, -46], [62, -74], [50, -90], [38, -78], [34, -54]]), (1, [[-6, 42], [14, 50]])]


def _chest(k: int = 0) -> list:
    """The chest: shut, an X on the lock; a crack of light; wide open."""
    k %= 3
    out = [(0, _rect(72, 32, 0, -52)), *[(0, [[s * 48, -84], [s * 48, -20]]) for s in (-1, 1)], (1, _rect(13, 14, 0, -34)), *_x(0, -34, 8, 1)]
    if k == 0:
        return out + [(0, [[-72, -20], [-72, 6], [-52, 32], [52, 32], [72, 6], [72, -20]]), *[(0, [[s * 48, -20], [s * 48, 30]]) for s in (-1, 1)], (2, [[-94, -90], [94, -90]])]
    if k == 1:
        return out + [(0, [[-72, -8], [-78, 16], [-60, 42], [46, 54], [68, 30], [72, 4], [-72, -8]]), *[(2, _ray(a, -14, d, 6, 30)) for a, d in ((-92, 160), (92, 20))], (2, [[-68, -14], [68, -2]])]
    return out + [(0, [[-72, -20], [-84, 24], [84, 24], [72, -20]]), (0, [[-84, 24], [-62, 44], [62, 44], [84, 24]]), *_x(0, 16, 15, 1), *[(2, _ray(0, -10, d, 66, 108)) for d in (42, 66, 90, 114, 138)], *[_o(a, -12, 8, 6, 2) for a in (-46, -26, 28, 48)]]


# name: (draw, steps, the motion that suits it, note, energy 1-5, tags)
MINE = {"x_map": (_map, 2, {11: 120}, "a treasure map; the X on it opens its eyes", 2, {"travel", "story"}),
        "x_afoot": (_afoot, 2, {11: 150}, "X walks its own dotted line, a stride a step", 3, {"character"}),
        "popcorn_tub": (_corn, 2, {11: 170}, "a tub of popcorn going off", 4, {"food", "party"}),
        "x_crowned": (_crowned, 2, {8: 165}, "X in a crown, then bowing", 3, {"character"}),
        "x_submarine": (_dive, 2, {11: 150}, "a submarine, down and then up", 3, {"sea", "playful"}),
        "x_roadster": (_roadster, 2, {11: 160}, "an open car, X at the wheel with both arms up", 4, {"travel", "character"}),
        "x_nosed_tiger": (_tiger, 2, {11: 150}, "a tiger's face, then the roar", 4, {"animal"}),
        "x_ring_dance": (_circle, 2, {6: 160}, "eight X's in a ring, going round", 4, {"party", "geometry"}),
        "x_wall_push": (_wall, 2, {11: 170}, "X pushes a wall, and it comes down", 4, {"character", "story"}),
        "twin_trophies": (_cups, 2, {8: 160}, "two winner's cups", 3, {"sport"}),
        "x_tenner": (_tenner, 2, {11: 150}, "a banknote with an X on it, then two", 2, {"money"}),
        "leaf_eyes": (_leaves, 2, {11: 150}, "eyes between big leaves, looking about", 2, {"animal", "nature"}),
        "x_jigsaw": (_jigsaw, 2, {11: 130}, "two pieces with half an X on each, then together", 2, {"story", "game"}),
        "crossed_cherries": (_cherries, 2, {11: 160}, "two cherries, their stalks an X", 2, {"food"}),
        "tower_plait": (_plait, 2, {11: 140}, "a plait let down from a tower", 2, {"story"}),
        "x_molar": (_molar, 2, {11: 150}, "a sore tooth, then one with a gold crown", 3, {"playful"}),
        "x_hot_air": (_balloon, 2, {11: 130}, "a hot-air balloon, higher on the second step", 2, {"travel"}),
        "ten_dial": (_dial, 3, {11: 130}, "a gauge: half way, nearly, all the way to X", 4, {"story"}),
        "tipped_teapot": (_pot, 2, {11: 140}, "a teapot, then pouring", 2, {"food"}),
        "x_o_scores": (_scores, 2, {11: 150}, "a scoreboard: X against O", 3, {"sport", "game"}),
        "x_lens": (_lens, 2, {11: 140}, "a magnifying glass finds an X", 2, {"story"}),
        "dripping_shirt": (_drip, 2, {11: 160}, "a shirt on the line, dripping", 2, {"fashion"}),
        "wing_heeled_shoe": (_wings, 2, {11: 160}, "a shoe with a wing on its heel", 3, {"fashion", "sport"}),
        "x_finish_tape": (_tape, 2, {11: 160}, "X goes through the finishing tape", 4, {"sport", "character"}),
        "x_in_the_box": (_jack, 2, {11: 180}, "X springs out of a box", 4, {"playful", "character"}),
        "level_crossing": (_crossing, 2, {11: 130}, "a level crossing's X, its lamps by turns", 3, {"travel", "sign"}),
        "x_regalia": (_regalia, 2, {8: 160}, "a crown on a cushion, then shining", 3, {"royal"}),
        "cactus_and_balloon": (_prickly, 2, {11: 140}, "a cactus and a balloon, then the bang", 3, {"playful"}),
        "x_o_seesaw": (_seesaw, 2, {11: 140}, "X and O on a seesaw", 3, {"playful", "character"}),
        "crossed_chequers": (_flags, 2, {11: 170}, "two chequered flags, crossed", 4, {"sport"}),
        "snap_crocodile": (_croc, 2, {11: 150}, "a crocodile, shut and then open", 3, {"animal"}),
        "x_carousel": (_carousel, 2, {11: 140}, "a roundabout with X's riding it", 3, {"party"}),
        "open_palm_sign": (_halt, 2, {11: 140}, "a stop sign with an open palm", 3, {"sign"}),
        "gold_egg_hen": (_hen, 2, {11: 160}, "a hen, and then her gold egg", 3, {"animal", "playful"}),
        "x_solitaire": (_ring, 2, {8: 160}, "a ring with a stone, catching the light", 3, {"fashion"}),
        "ten_oclock_watch": (_watch, 2, {11: 130}, "a wristwatch at ten", 2, {"fashion"}),
        "winged_doors": (_doors, 2, {11: 140}, "a sports car opens its doors upwards", 4, {"travel"}),
        "x_alloy": (_alloy, 2, {6: 170}, "a gold-rimmed wheel turning", 4, {"travel", "geometry"}),
        "x_kite": (_kite, 2, {11: 170}, "a kite in the wind", 2, {"nature", "playful"}),
        "x_long_arm": (_reach, 2, {11: 130}, "a folding arm of X's, shut and then across the room", 4, {"playful"}),
        "stretched_loaf": (_loaf, 2, {11: 150}, "a loaf, then a much longer one", 2, {"food"}),
        "hopping_alarm": (_alarm, 2, {11: 180}, "an alarm clock, hopping", 4, {"playful"}),
        "struck_clover": (_clover, 2, {11: 140}, "a four-leafed clover, then struck out", 2, {"nature"}),
        "x_blessed": (_blessed, 2, {11: 130}, "the clouds part over X", 3, {"character"}),
        "three_tens": (_judges, 2, {11: 140}, "three judges' cards, the last one late", 4, {"sport", "game"}),
        "crossed_week": (_week, 2, {11: 130}, "a calendar, its days crossed off", 2, {"story"}),
        "x_present": (_present, 2, {11: 140}, "a present, then its lid off", 3, {"party"}),
        "x_podium": (_podium, 2, {11: 150}, "X on the top step", 4, {"sport", "character"}),
        "door_key": (_keys, 2, {11: 130}, "a house and the key to it", 2, {"story"}),
        "xxl_shirt": (_sizes, 2, {11: 130}, "a shirt a size up from the last one", 3, {"fashion"}),
        "x_family": (_family, 2, {11: 130}, "a family portrait of X's", 2, {"character"}),
        "top_marks": (_marks, 2, {11: 140}, "a report with the top mark, then the cap in the air", 3, {"story"}),
        "coin_piles": (_piles, 2, {11: 150}, "three piles of coins growing", 3, {"money"}),
        "x_filament": (_bulb, 2, {11: 140}, "a bulb whose wire is an X, off and on", 3, {"story"}),
        "bonbon_car": (_bonbon, 2, {11: 170}, "a car in a sweet's wrapper", 3, {"food", "travel"}),
        "x_and_nobody": (_nobody, 2, {11: 170}, "X running from nobody", 4, {"character"}),
        "apple_and_bee": (_orchard, 2, {11: 150}, "an apple, and a bee", 2, {"food", "animal"}),
        "hopping_phone": (_ringing, 2, {11: 180}, "an old telephone ringing", 4, {"playful"}),
        "cobweb_letterbox": (_letterbox, 2, {11: 130}, "a full letterbox, then a cobweb on it", 1, {"story"}),
        "weighed_horse": (_weigh, 2, {11: 140}, "a horse on the scales", 3, {"animal", "playful"}),
        "snowed_shorts": (_chilly, 2, {11: 150}, "shorts in the snow", 3, {"fashion", "playful"}),
        "polo_tortoise": (_polo, 2, {11: 140}, "a tortoise in a polo neck, in the sun", 2, {"animal", "playful"}),
        "struck_l_plate": (_learner, 2, {11: 140}, "a learner's plate, then crossed out", 3, {"sign"}),
        "flown_cage": (_flown, 2, {11: 150}, "a birdcage, then the bird out of it", 2, {"animal", "story"}),
        "crossed_chopsticks": (_supper, 2, {11: 150}, "a bowl of noodles and two chopsticks", 2, {"food"}),
        "x_strut": (_strut, 2, {11: 160}, "X in dark glasses", 4, {"character", "fashion"}),
        "cross_stitch": (_stitch, 2, {11: 140}, "a patch sewn on with X's", 2, {"fashion"}),
        "x_chopper": (_chopper, 2, {11: 170}, "a helicopter", 4, {"travel"}),
        "joined_rings": (_pair, 2, {8: 160}, "two rings, then through each other", 2, {"love"}),
        "x_x_cake": (_cake, 2, {11: 140}, "a tiered cake, two X's on top", 3, {"love", "food"}),
        "puddle_wellies": (_wellies, 2, {11: 170}, "wellington boots in a puddle", 4, {"playful"}),
        "x_curtain_up": (_stage, 2, {11: 130}, "a curtain, then X in the light", 3, {"music", "character"}),
        "x_stadium": (_ground, 2, {11: 130}, "a stadium under floodlights", 4, {"sport", "music"}),
        "x_net_hoop": (_hoop, 2, {11: 150}, "the shot, and in", 4, {"sport"}),
        "x_o_popper": (_popper, 2, {11: 180}, "a party popper full of X's and O's", 5, {"party"}),
        "x_digs": (_dig, 2, {11: 150}, "X digs", 3, {"character", "story"}),
        "x_chest": (_chest, 3, {11: 140}, "a treasure chest: shut, a crack of light, open", 4, {"story"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: numerals cut between two rules, and Roman Duplex; and the nine ways the X is drawn --------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _bars(char: str, x: float, h: float, t: float) -> list:
    """One numeral as double strokes, centred on x: I, V or X."""
    if char == "I":
        return [[[x - t, h], [x - t, -h]], [[x + t, -h], [x + t, h]]]
    w = h * 0.56
    if char == "V":
        return [[[x - w - t, h], [x - t, -h], [x + w - t, h]], [[x + w + t, h], [x + t, -h], [x - w + t, h]]]
    return [[[x - w - t, h], [x + w - t, -h]], [[x + w + t, -h], [x - w + t, h]], [[x + w - t, h], [x - w - t, -h]], [[x - w + t, -h], [x + w + t, h]]]


def numeral(text: str, colors: tuple = GILT, h: float = 170, x: float = 0, y: float = 0, rules: bool = True, width: float = 310) -> list[list[int]]:
    """A Roman number, cut between two rules like the figures on a clock."""
    wide = [(0.2 if c == "I" else 0.68) * 2 * h for c in text]
    gap, total = 0.14 * h, sum(wide) + 0.14 * h * (len(wide) - 1)
    k = min(1.0, 2 * width / (total + 40))
    out, at = [], -total / 2
    for c, w in zip(text, wide):
        out += _bars(c, at + w / 2, h, 0.05 * h)
        at += w + gap
    strokes = [[[p[0] * k + x, p[1] + y] for p in s] for s in out]
    e = total / 2 * k + 20
    return _lines(strokes, colors[0]) + (_lines([[[x - e, y + h + 16], [x + e, y + h + 16]], [[x + e, y - h - 16], [x - e, y - h - 16]]], colors[1]) if rules else [])


def lettering(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, font: str = "Roman Duplex") -> list[list[int]]:
    """A name in the double-line face, its letters taking the colours in turn."""
    glyphs, out, i = m.glyph_strokes(text, font, height, 0, width), [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[p[0] + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The X, another way each time it stands alone: (points, motion, how). It is the one letter that is the same turned over, so it may turn."""
    if k == 0:          # the numeral, between a floor and a ceiling of light
        return numeral("X", ("yellow", "white"), 200, rules=False) + m.sheets((-300, 300), "white") + m.posts((-310, 310), "white"), {8: 175}, "a numeral with the whole wall for its rules"
    if k == 1:          # two roads, dashed down the middle
        a = 330 / math.sqrt(2)
        roads = [[[s * (a - 40) - 0, -a - 40], [s * -a - 0 * s, a - 0]] for s in (-1, 1)] + [[[s * a, -a + 40 * 0], [s * (-a + 40), a + 40]] for s in (-1, 1)]
        dashes = [[[s * -r, r], [s * -(r - 44), r - 44]] for s in (-1, 1) for r in (190, 100, -20, -110)]
        return _lines(roads, "yellow") + _lines(dashes, "white"), {8: 170}, "two roads, seen from the air"
    if k == 2:          # searchlights
        return m.segs([((-330, -330), (150, 330)), ((-290, -330), (290, 330)), ((330, -330), (-150, 330)), ((290, -330), (-290, 330))], "yellow") + m.segs([((-330, -330), (330, -330))], "red"), {8: 165}, "two searchlights, crossed"
    if k == 3:          # on its own: the I is on the floor
        return numeral("X", ("yellow", "red"), 190, y=40, rules=False) + _lines([[[-300, -250], [300, -250]], [[-160, -226], [160, -226], [160, -206], [-160, -206], [-160, -226]]], "red"), {8: 175}, "alone, and the I flat on the floor"
    if k == 4:          # crowned
        crown = [[[-120, 190], [-140, 310], [-60, 240], [0, 330], [60, 240], [140, 310], [120, 190], [-120, 190]]]
        return numeral("X", ("yellow", "red"), 160, y=-40, rules=False) + _lines(crown, "red") + _lines([_ray(0, -40, d, 250, 320) for d in (0, 180, 200, 340)], "white"), {8: 170}, "crowned"
    if k == 5:          # the peak: one inside another, every colour
        out = []
        for i, c in enumerate(SIX):
            r = 330 - 50 * i
            out += _lines([[[-r, r], [-r + 60, r]], [[-r, r], [-r, r - 60]], [[r, r], [r - 60, r]], [[r, r], [r, r - 60]], [[-r, -r], [-r + 60, -r]], [[-r, -r], [-r, -r + 60]], [[r, -r], [r - 60, -r]], [[r, -r], [r, -r + 60]]][: 8 if i < 3 else 0], c)
        return numeral("X", ("yellow", "red"), 170, rules=False) + out, {8: 185}, "four corners of the wall running in to it, in three colours"
    if k == 6:          # made of X's, a colour each
        out = []
        for i, (a, b) in enumerate([(0, 0), *[(s * r, t * r) for r in (110, 220) for s in (-1, 1) for t in (-1, 1)]]):
            out += _lines([p for _, p in _x(a, b, 46)], SIX[i % 6])
        return out, {8: 190}, "sewn out of nine small ones, a colour each"
    if k == 7:          # X and O
        return numeral("X", ("red", "white"), 170, rules=False) + _lines([_arc(0, 0, 300, 300, 0, 360, 20)], "cyan") + _lines([_arc(0, 0, 250, 250, 0, 360, 18)], "purple"), {8: 180}, "in two O's"
    if k == 8:          # four fans of light
        out = []
        for i, d in enumerate((45, 135, 225, 315)):
            for j, a in enumerate((-14, -5, 5, 14)):
                out += _lines([_ray(0, 0, d + a, 20, 330)], SIX[(i + j) % 6])
        return out, {8: 195}, "four fans of light"
    raise IndexError(k)


# --- the lists: the projector plays the drum part itself, and leaves the gaps black --------------------------------------------------------

KICKS = (0, 3, 4, 5, 7, 8, 11, 12, 13, 15, 15.33, 15.67)      # beats into the four-bar loop (14 is under a clap)
CLAPS = (2, 6, 10, 14)
LOOP = 16


def struck(onsets: tuple, specs: list[tuple], beats: float, gap: int = 1) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first; any step of 0.4 s or
    more ends `gap` tenths early, in the dark."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = []
    for (g, p, ch), a, b in zip(specs, edges, edges[1:]):
        dark = gap if b - a >= 4 else 0
        scenes.append(Scene(g, p, max(1, b - a - dark) / 10, dict(ch)))
        if dark:
            scenes.append(Scene(m.OFF[0], m.OFF[1], dark / 10, dict(m.OFF[2])))
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, n: float, beat: float, beats: float, gap: int = 1) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every 808, `clap(i)` on every clap, and on a beat with neither the look before, turned."""
    start = 4 * (n % 4) + beat
    hits = sorted({round((b - start) % LOOP, 3) for b in (*KICKS, *CLAPS, 1, 9) if (b - start) % LOOP < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    is_clap = lambda h: any(abs((h + start) % LOOP - c) < 0.05 for c in CLAPS)                 # noqa: E731
    return struck(tuple(hits), [clap(i) if is_clap(h) else kick(i) for i, h in enumerate(hits)], beats, gap)


def counting(a, b, k):
    """The count: a post, two posts, a row, a V, an X."""
    return (lambda i: m.spec((m.VLINE, m.SIDES, m.BARS, m.VEE, m.X)[(i + k) % 5], color=(a, b)[i % 2], hmove=(232, 0, 222)[i % 3], vmove=(0, 222)[i % 2], zoom=(0, 200)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=246, zoom=205)


def crossfire(a, b, k):
    """Searchlights crossing: an X thrown about and opened out."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.X, m.CROSS)[(i + k) % 4], color=a, rotate=(236, 164)[i % 2], hmove=(0, 222)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def noughts(a, b, k):
    """Noughts and crosses: an O on one hit, an X on the next."""
    return (lambda i: m.spec(m.X, color=a, rotate=240, zoom=195) if (i + k) % 2 else m.spec((m.RING, m.DASH_RING)[i // 2 % 2], "arcs", color=b, size=(0, 80)[i // 2 % 2], hmove=230, vmove=222)), \
        lambda i: m.spec(m.STAR12, color=a, rotate=246)


def stitches(a, b, k):
    """Stitches: dashes and zigzags pulled through."""
    return (lambda i: m.spec((m.ZIGZAG, m.DASH, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 3 == 1], hmove=(248, 236)[i % 2], rotate=(64, 40, 88)[i % 3], vmove=(0, 225)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=250)


def blades(a, b, k):
    """A saw, and the blades of the helicopter."""
    return (lambda i: m.spec(*((m.BLADES, "lines"), (m.SAW_RING, "arcs"), (m.WEDGES, "lines"))[(i + k) % 3], color=a, rotate=(250, 170)[i % 2], hmove=(0, 215)[i % 2])), lambda i: m.spec(m.IRIS, "arcs", color=b, rotate=248, zoom=205)


def shutters(a, b, k):
    """Shutters: rows and rails slammed up and across."""
    return (lambda i: m.spec((m.BARS, m.RAILS, m.SIDES, m.BOX)[(i + k) % 4], color=(a, b)[i % 2], vmove=(247, 0)[i % 2], hmove=(0, 247)[i % 2], rotate=(64, 32, 48)[i % 3])), lambda i: m.spec(m.HOURGLASS, color=b, rotate=244, zoom=205)


def spokes(a, b, k):
    """Spokes and rims."""
    return (lambda i: m.spec(*((m.STAR8, "lines"), (m.SUN, "arcs"), (m.FAN5, "lines"))[(i + k) % 3], color=a, rotate=(244, 166)[i % 2], zoom=(0, 195)[i % 2])), lambda i: m.spec(m.WAVY_RING, "arcs", color=b, rotate=242, hmove=225)


def upstairs(a, b, k):
    """Going up: stairs, a V and a slope, climbing."""
    return (lambda i: m.spec((m.STAIRS, m.VEE, m.DIAG)[(i + k) % 3], color=(a, b)[i % 2], vmove=(246, 238)[i % 2], hmove=(225, 0)[i % 2])), lambda i: m.spec(m.STAR4, color=b, rotate=248, zoom=205)


def gemstones(a, b, k):
    """Cut stones, tumbling."""
    return (lambda i: m.spec((m.DIAMOND, m.TREFOIL, m.OCTAGON)[(i + k) % 3], color=a, rotate=(240, 168)[i % 2], vflip=(0, 215)[i % 2], hmove=(225, 0)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=242, zoom=205)


LISTS = {f.__name__: f for f in (counting, crossfire, noughts, stitches, blades, shutters, spokes, upstairs, gemstones)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that it never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 280, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles, self.rainbow = table, [], 0, False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.72):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, line=line, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 295, motion_: dict | None = None, frame: str = ""):
        """A picture on its line."""
        how = {"each": True} if self.rainbow else {}
        points = icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how)
        self.pic(n, beat, what, _guarded(points, frame, colors[1]), dict(motion_ or icons.ICONS[name].motion), line, f"icon:{name}")

    def count(self, n: float, beat: float, text: str, colors: tuple, line: int | None = None, frame: str = "corners", points: list | None = None, how: str = ""):
        """The motif: how far up the count has got."""
        self.pic(n, beat, f"THE COUNT: {text}{how}", _guarded(points or numeral(text, colors), frame, colors[1]), {11: 170}, line, f"count:{text}{how}", text)

    def title(self, n: float, beat: float, line: int | None = None):
        """The X alone, drawn another way."""
        points, motion_, how = the_title(self.titles, 150)
        self.pic(n, beat, f"THE X, {how}", points, motion_, line, f"title:{self.titles}", TITLE)
        self.titles += 1

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)} beat {beat}: {what} (no time to send the list, {at - seconds - last.at - GAP:+.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None):
        """One of LISTS, on the drums."""
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, n, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, in even steps."""
        self.play(n, beat, G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]), what, f"list:{name}")

    def builtin(self, n: float, dark: bool = False):
        """One of the projector's own animations; `dark`: out of the black, as a drop."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            if dark:
                self.darken(n, cue)
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2.5):
        """Dark, then a list whole on the downbeat, cut on the eighths with the wall black between."""
        scenes = struck(tuple(i / 2 for i in range(len(specs))), specs, beats, 0)
        self.darken(n, show.program(bar(n), what, scenes))
        self._add(show.program(bar(n), what, scenes), scenes=scenes, look="drop")

    def darken(self, n: int, cue: show.Cue):
        """The blackout before the drop on bar n, early enough for `cue` to follow it."""
        self.dark(bar(n) - max(BLACKOUT, show.cue_seconds(cue.commands) + m.SEND_GAP + 0.08), f"dark before bar {n}")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every lit step its own colour."""
    return [s if s.group == "dots" else Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, Y, R = m.WHITE, m.GOLD, m.RED


def _slash(a: int, b: int, star: int = m.STAR8) -> list[tuple]:
    """A drop's opening: X, black, X, black, and it bursts."""
    return [m.spec(m.X, color=a, rotate=246), m.OFF, m.spec(m.X, color=b, rotate=170, zoom=205), m.spec(star, color=a, rotate=246), m.spec(m.HOURGLASS, color=b, rotate=240)]


def _hook_map(s: Score) -> None:
    """Bars 0-7, no drums. Gold: X gets up off the map and goes."""
    s.dark(-1.4, "dark")
    s.icon(0, 0, "x_map", 0, GILT, "A map, and X on it", None, 320)
    s.icon(0, 2.6, "popcorn_tub", 1, ("white", "red", "yellow"), "Popcorn, going off", 0)
    s.icon(1, 2.2, "x_afoot", 0, GILT, "X gets up and sets off", 1)
    s.icon(2, 2.2, "x_crowned", 0, GILT, "X, crowned", 2)
    s.pic(3, 2.3, "Noughts and crosses: one O, and everybody else an X", icons.render(_board("xxxxox.xx"), GILT, 300), {11: 130}, 3, "board")
    s.icon(4, 2.3, "x_submarine", 0, LEAD, "A submarine, down among the bubbles", 4)
    s.icon(5, 0.4, "x_submarine", 1, LEAD, "And up", 4)
    s.icon(5, 2.7, "x_roadster", 1, GILT, "X in an open car", 5, 300)
    s.icon(6, 1.3, "x_nosed_tiger", 1, ("yellow", "red", "white"), "A tiger, roaring", 6)
    s.icon(7, 0.1, "x_ring_dance", 0, GILT, "Everybody in a ring, going round", 7, 330)


def _first_drop(s: Score) -> None:
    """Bars 8-15: drop 1. The question five times, and the count begins."""
    s.drop(8, _slash(Y, W), "DROP 1: X, black, X, black")
    s.count(8, 2.6, "I", GILT, 8, "corners")
    s.beams(9, 1, "counting", Y, W, 2.6, 0)
    s.count(9, 3.6, "II", GILT, 9)
    s.count(10, 2.6, "III", GILT, 10)
    s.title(11, 0.8, 10)
    s.beams(11, 3.33, "crossfire", Y, W, 3.27, 0)
    s.count(12, 2.6, "IV", GILT, 12)
    s.icon(13, 2, "x_wall_push", 0, GILT, "The 808 drops out: X, on its own with a wall", 13)
    s.beams(14, 1, "noughts", Y, W, 3.1, 0)
    s.logo(15, 0.1, "knot_viewfinder", ("yellow", "white"), {8: 185})
    s.beams(15, 2.9, "shutters", W, Y, 2.1, 0)


def _crimson(s: Score) -> None:
    """Bars 16-39: verse 1. Crimson; a thing for every line, the lists on the bar lines between."""
    s.icon(16, 1.3, "x_wall_push", 1, ("white", "red", "yellow"), "And the wall comes down", 16)
    s.beams(17, 0, "crossfire", R, W, 2.4, 1)
    s.icon(17, 2.6, "twin_trophies", 0, RUBY, "Two winner's cups", None)
    s.icon(18, 1.2, "twin_trophies", 1, RUBY, "Level", 17, motion_={8: 175})
    s.beams(19, 0, "stitches", R, W, 2.6, 0)
    s.icon(19, 3.6, "x_tenner", 1, ("red", "yellow", "white"), "A tenner with X on it", 18, 310)
    s.beams(20, 2.6, "spokes", W, R, 4, 0)
    s.icon(21, 3.4, "leaf_eyes", 0, ("red", "white", "yellow"), "Eyes between the leaves", 20)
    s.icon(22, 1.7, "leaf_eyes", 1, ("red", "white", "yellow"), "They look the other way", 20)
    s.icon(22, 3.9, "x_jigsaw", 0, RUBY, "The drums stop: two pieces of a puzzle", 21)
    s.icon(23, 2.1, "x_jigsaw", 1, RUBY, "They fit", 21)
    s.icon(24, 1.4, "crossed_cherries", 1, ("yellow", "red", "white"), "Cherries, their stalks an X", 22)
    s.beams(25, 0, "upstairs", R, W, 2, 0)
    s.icon(25, 2, "tower_plait", 1, ("yellow", "red", "white"), "A plait let down from a tower", 23)
    s.icon(26, 2.0, "x_molar", 0, RUBY, "A tooth, and where it hurts", 24)
    s.icon(27, 1, "x_hot_air", 1, RUBY, "A balloon, higher than the clouds", 25)
    s.icon(28, 0.9, "ten_dial", 0, RUBY, "The gauge: half way to X", 26, 310)
    s.beams(29, 0, "blades", R, W, 2, 0)
    s.icon(29, 2, "tipped_teapot", 1, ("red", "white", "yellow"), "Tea", 27)
    s.beams(30, 1, "gemstones", W, R, 2.2, 0)
    s.icon(30, 3.2, "x_o_scores", 1, RUBY, "The scoreboard: X against O", 28)
    s.icon(31, 1.3, "x_lens", 1, ("red", "yellow", "white"), "A lens goes over the ground, and there it is", 29)
    s.icon(32, 0.2, "dripping_shirt", 1, RUBY, "A shirt on the line, dripping", 30)
    s.beams(33, 0, "noughts", R, W, 4, 1)
    s.builtin(34)
    s.beams(35, 2.4, "shutters", W, R, 2, 1)
    s.icon(36, 1, "wing_heeled_shoe", 1, RUBY, "A shoe with a wing on its heel", 32)
    s.beams(37, 0, "crossfire", R, W, 3, 2)
    s.icon(38, 1.4, "x_finish_tape", 0, ("yellow", "red", "white"), "X, running at the tape", 33)
    s.icon(39, 0, "x_finish_tape", 1, ("yellow", "red", "white"), "Through it, and the drums stop", 33)


def _hook_crossing(s: Score) -> None:
    """Bars 40-47: the hook again. Gold; the same eight lines, eight other things."""
    s.icon(40, 0, "x_in_the_box", 0, GILT, "A box, and somebody in it", None)
    s.icon(40, 2.2, "x_in_the_box", 1, GILT, "Out", 34, 300)
    s.icon(41, 1.8, "level_crossing", 0, GILT, "A level crossing: something is coming", 35, 310)
    s.icon(42, 0, "level_crossing", 1, GILT, "The other lamp", 35, 310)
    s.icon(42, 2.3, "x_regalia", 1, GILT, "The crown", 36)
    s.icon(43, 1.9, "cactus_and_balloon", 0, GILT, "A cactus and a balloon, getting to know each other", 37)
    s.icon(44, 0, "cactus_and_balloon", 1, GILT, "Bang", 37)
    s.icon(44, 2.2, "x_o_seesaw", 0, GILT, "A seesaw: X stays down", 38)
    s.icon(45, 0.4, "x_o_seesaw", 1, GILT, "X goes up", 38)
    s.icon(45, 2.6, "crossed_chequers", 0, LEAD, "Two chequered flags, crossed", 39, 310)
    s.icon(46, 1.3, "snap_crocodile", 1, ("yellow", "red", "white"), "A crocodile", 40, 310)
    s.icon(47, 0.1, "x_carousel", 0, GILT, "A roundabout", 41, 310)


def _second_drop(s: Score) -> None:
    """Bars 48-55: drop 2. The count goes on."""
    s.drop(48, _slash(W, Y, m.STAR12), "DROP 2: X, black, X, black")
    s.count(48, 2.6, "V", LEAD, 42)
    s.beams(49, 1, "noughts", W, Y, 2.6, 0)
    s.count(49, 3.6, "VI", LEAD, 43)
    s.count(50, 2.6, "VII", LEAD, 44)
    s.title(51, 0.8, 44)
    s.beams(51, 3.33, "blades", Y, W, 3.27, 1)
    s.count(52, 2.6, "VIII", LEAD, 46)
    s.beams(53, 1.2, "counting", Y, W, 2.8, 1)
    s.icon(54, 0, "x_in_the_box", 1, GILT, "The box again", 48, 300, {8: 185}, "corners")
    s.beams(54, 3, "crossfire", W, Y, 3, 0)
    s.logo(55, 2, "knot_diamond", ("yellow", "white"), {8: 195})


def _gold(s: Score) -> None:
    """Bars 56-79: verse 2, gold and white, full of holes: in each the drums leave one picture standing."""
    s.icon(56, 1, "open_palm_sign", 1, ("yellow", "red", "white"), "Stop: an open palm", 50)
    s.beams(57, 0, "shutters", Y, W, 2.2, 0)
    s.icon(57, 2.3, "gold_egg_hen", 1, GILT, "The drums stop: a hen, and a gold egg", 51)
    s.icon(58, 1.5, "x_solitaire", 1, ("yellow", "white", "white"), "A stone, catching the light", 52, motion_={8: 175})
    s.icon(59, 0.2, "ten_oclock_watch", 0, GILT, "A watch", 53)
    s.icon(59, 2.2, "ten_oclock_watch", 1, GILT, "Ten o'clock: there is an X there", 53)
    s.icon(60, 1.2, "winged_doors", 1, GILT, "Both car doors go up", 54, 310)
    s.beams(61, 0, "spokes", Y, W, 2.2, 1)
    s.icon(61, 2.2, "x_alloy", 1, LEAD, "A wheel with a gold rim", 55, 320, {6: 190})
    s.icon(62, 1.2, "x_kite", 0, GILT, "A kite", 56, 310)
    s.icon(63, 0.2, "x_long_arm", 0, GILT, "An arm made of X's, folded", 57, 320)
    s.icon(63, 2.3, "x_long_arm", 1, GILT, "Unfolded", 57, 330)
    s.icon(64, 0.9, "stretched_loaf", 0, GILT, "A loaf", 58)
    s.icon(64, 3, "stretched_loaf", 1, GILT, "The same loaf", 58, 320)
    s.icon(65, 1.2, "hopping_alarm", 1, GILT, "An alarm clock, hopping", 59)
    s.icon(66, 2.4, "struck_clover", 1, ("yellow", "red", "white"), "A lucky clover, struck out", 60)
    s.icon(67, 2.0, "x_blessed", 1, ("white", "yellow", "white"), "The clouds part over X", 61, 310)
    s.icon(68, 1.4, "three_tens", 1, GILT, "Three judges, three tens", 62, 310)
    s.beams(69, 0, "counting", Y, W, 2.2, 2)
    s.icon(69, 2.2, "crossed_week", 1, LEAD, "A calendar, the days crossed off", 63, 310)
    s.icon(70, 1.8, "x_present", 1, ("yellow", "red", "white"), "A present, with snow in it", 64)
    s.icon(71, 1.2, "x_podium", 1, GILT, "First place", 65)
    s.beams(72, 0, "gemstones", Y, W, 2.2, 1)
    s.icon(72, 2.2, "door_key", 1, GILT, "A house, and its key", 66, 310)
    s.icon(73, 1.4, "xxl_shirt", 0, GILT, "A shirt, XL", 67)
    s.icon(73, 3.2, "xxl_shirt", 1, GILT, "XXL", 67, 325)
    s.icon(74, 1.6, "x_molar", 1, ("yellow", "red", "white"), "The tooth, with a gold crown on", 68)
    s.beams(75, 0, "upstairs", W, Y, 2.3, 0)
    s.icon(75, 2.4, "x_family", 1, GILT, "The family portrait", 69, 320)
    s.beams(76, 1, "crossfire", Y, W, 3, 1)
    s.icon(77, 0, "top_marks", 1, ("yellow", "red", "white"), "Top marks, and the cap in the air", 71, 310)
    s.beams(77, 2.6, "stitches", W, Y, 2.4, 1)
    s.icon(78, 1.1, "coin_piles", 1, GILT, "Piles of coins", 72, 310)
    s.logo(79, 0, "wall_cross", ("yellow", "white"), {8: 175})


def _haze(s: Score) -> None:
    """Bars 80-87, haze: the third hook has no picture in it, only beams that cross. One X."""
    s.haze(80, 0, "light_sheet_sweep", ("yellow",), "Haze: one sheet of light, high up", None, {11: 150})
    s.haze(80, 3, "fan_swing", ("yellow", "white"), "Haze: a fan opens and swings", 74)
    s.haze(81, 2.4, "searchlights", ("yellow", "red"), "Haze: two searchlights, looking for each other", 75)
    s.haze(82, 1.6, "scissor_planes", ("white", "yellow"), "Haze: two planes shear", 76)
    s.haze(83, 0.8, "triangle_corridor", ("yellow", "red"), "Haze: a corridor, three-sided", 77)
    s.titles = 2
    s.title(84, 0.2)
    s.haze(84, 3, "gateway", ("red", "yellow"), "Haze: a door of light", 78)
    s.haze(85, 2, "laser_harp", ("yellow", "white"), "Haze: a harp of beams", 79)
    climb = lambda i: m.spec((m.VEE, m.X, m.HOURGLASS, m.STAR8, m.STAR8, m.STAR12)[min(5, i)], color=(Y, W)[i % 2], rotate=(232, 160)[i % 2], hmove=(210, 0)[i % 2])      # noqa: E731
    s.play(86, 1.2, G.riser(climb, 4.6, 0.3, 0.1, lambda i: m.OFF if i < 2 else m.spec(m.X, color=R, rotate=240)), "RISER: a V, an X, all of them, faster and faster", "riser")


def _third_drop(s: Score) -> None:
    """Bars 88-95: drop 3. Nine: the I begins to lean, falls over, and leaves an X. In bar 95 there is nothing but the voice."""
    s.drop(88, _slash(Y, R), "DROP 3: X, black, X, black")
    s.count(88, 2.6, "IX", GILT, 82)
    s.beams(89, 1, "spokes", Y, R, 2.6, 2)
    leaning = lambda t: art.to_points([[[-150 + p[0] * math.cos(t) - (p[1] + 170) * math.sin(t), -170 + p[0] * math.sin(t) + (p[1] + 170) * math.cos(t)] for p in q] for q in _bars("I", 0, 170, 9)], art.COLORS["red"], steps=2)   # noqa: E731
    beside = lambda: numeral("X", GILT, x=80, rules=False) + _lines([[[-300, -190], [300, -190]]], "white")                                                                                        # noqa: E731
    s.count(89, 3.6, "IX", GILT, 83, points=leaning(math.radians(16)) + beside(), how=", the I leaning")
    s.count(90, 2.6, "IX", GILT, 84, points=leaning(math.radians(52)) + beside(), how=", the I going over")
    s.titles = 3
    s.title(91, 0.8, 84)
    s.beams(91, 3.33, "gemstones", Y, R, 3.27, 2)
    s.title(92, 2.6, 86)
    s.beams(93, 1.2, "noughts", Y, R, 2.8, 0)
    s.logo(94, 0, "knot_hexagon", ("yellow", "red"), {8: 190})
    s.run(95, 0, "voice_count", "Only the voice: a post, two, a V, and X", [m.spec(m.VLINE, color=W, hmove=215), m.spec(m.SIDES, color=W, hmove=215), m.spec(m.VEE, color=Y, vmove=215), m.spec(m.X, color=R, rotate=236)], 4)


def _switch(s: Score) -> None:
    """Bars 96-103: another beat, no drums. White and crimson; something not quite right about each thing."""
    s.icon(96, 0.4, "x_filament", 0, ("yellow", "red", "white"), "A bulb whose wire is an X", 90)
    s.icon(96, 2.6, "x_filament", 1, ("white", "red", "white"), "On", 90)
    s.icon(97, 1, "bonbon_car", 0, CHALK, "A car in a sweet's wrapper", 91, 310)
    s.icon(97, 3.4, "bonbon_car", 1, CHALK, "It drives", 91, 310)
    s.icon(98, 1.9, "x_and_nobody", 0, CHALK, "X runs", 93, 310)
    s.icon(99, 0.4, "apple_and_bee", 0, ("yellow", "red", "white"), "An apple, and a bee", 94)
    s.icon(99, 2.9, "ten_dial", 2, CHALK, "The gauge: right over on X", 95, 310)
    s.icon(100, 1.3, "hopping_phone", 0, CHALK, "A telephone", 96)
    s.icon(100, 3.2, "hopping_phone", 1, CHALK, "It hops", 96, 310)
    s.icon(101, 1.5, "cobweb_letterbox", 0, CHALK, "A full letterbox", 97, 310)
    s.icon(102, 0.6, "cobweb_letterbox", 1, CHALK, "Nobody has looked in it for years", 99, 310)
    s.play(103, 0, struck((0, 1, 2), [m.spec(m.X, color=W, rotate=236), m.spec(m.X, color=R, rotate=164), m.spec(m.X, color=W, zoom=205)], 3, 2), "Only the voice: X, X, X, a beat apart", "list:voice_count")


def _the_rest(s: Score) -> None:
    """Bars 104-119: verse 3, the 808 back. White and crimson, gold coming in; the last thing is a ball through a hoop."""
    s.builtin(104, dark=True)
    s.icon(105, 1.8, "snowed_shorts", 0, RUBY, "Shorts, in the snow", 103)
    s.icon(106, 0.7, "polo_tortoise", 1, ("white", "red", "yellow"), "A tortoise in a polo neck", 104, 310)
    s.beams(107, 0, "stitches", W, R, 2, 2)
    s.icon(107, 2, "struck_l_plate", 1, ("yellow", "red", "white"), "The learner's plate, crossed out", 105, 320)
    s.beams(108, 0.4, "blades", R, W, 2.8, 0)
    s.icon(108, 3.4, "flown_cage", 0, CHALK, "The drums stop: a bird in a cage", 107)
    s.icon(109, 1.3, "flown_cage", 1, CHALK, "Not any more", 107)
    s.icon(110, 0, "crossed_chopsticks", 1, ("yellow", "red", "white"), "Noodles, and two crossed chopsticks", 108)
    s.icon(110, 3.4, "x_strut", 0, ("yellow", "white", "red"), "X in dark glasses", 109, 310)
    s.icon(111, 1.2, "x_strut", 1, ("yellow", "white", "red"), "Going past", 109, 310)
    s.beams(111, 3.6, "shutters", R, W, 2, 2)
    s.icon(112, 1.7, "cross_stitch", 1, ("white", "red", "yellow"), "A patch, sewn on with X's", 110)
    s.icon(113, 0.8, "x_chopper", 1, ("yellow", "white", "red"), "A helicopter", 111, 310)
    s.beams(113, 3.2, "blades", W, R, 2.2, 2)
    s.icon(114, 1.4, "joined_rings", 1, ("yellow", "red", "white"), "Two rings, one through the other", 112, 310, {8: 170})
    s.icon(115, 1, "x_x_cake", 1, ("white", "red", "yellow"), "A cake with two X's on it", 113)
    s.beams(116, 0, "upstairs", R, W, 2, 1)
    s.icon(116, 2, "puddle_wellies", 1, ("yellow", "red", "white"), "Wellingtons in a puddle", 114)
    s.icon(117, 1.3, "x_curtain_up", 0, ("yellow", "red", "white"), "A curtain", 115, 320)
    s.icon(117, 3.2, "x_curtain_up", 1, ("yellow", "red", "white"), "X, on a stage", 115, 320)
    s.icon(118, 1.6, "x_stadium", 1, ("yellow", "red", "white"), "X, in a stadium", 116, 325)
    s.icon(119, 0.8, "x_net_hoop", 0, ("yellow", "red", "white"), "The shot", 117)
    s.icon(119, 3, "x_net_hoop", 1, ("yellow", "red", "white"), "In", 117, 310)


def _hook_chest(s: Score) -> None:
    """Bars 120-127: the last hook. Everything X has met is back, and what the map was for."""
    s.icon(120, 2.1, "x_o_popper", 1, GILT, "A popper goes off, all X's and O's", 118, 320)
    s.icon(121, 1.8, "x_afoot", 1, GILT, "X, nearly there", 119)
    s.icon(122, 0, "x_map", 1, GILT, "The map, and X standing on it", 119, 320)
    s.icon(122, 2.3, "x_crowned", 1, GILT, "The crown, and a bow", 120)
    s.pic(123, 2.0, "Noughts and crosses: O has nearly got it", icons.render(_board("x.o.o.x.."), GILT, 300), {11: 130}, 121, "board")
    s.icon(124, 1.6, "x_digs", 0, GILT, "X digs down", 122, 310)
    s.icon(124, 3.6, "x_digs", 1, GILT, "And up it comes", 122, 310)
    s.icon(125, 1.9, "x_chest", 0, GILT, "A chest, with an X on the lock", 123, 310)
    s.icon(126, 0.8, "x_nosed_tiger", 0, GILT, "The tiger comes to look", None)
    s.icon(126, 3.6, "x_chest", 1, GILT, "A crack of light", None, 320)


def _open(s: Score) -> None:
    """Bars 128-135: the peak and the only rainbow. The chest is open, and every X is another X."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(128, [m.spec(m.X, color=six[0], rotate=248), m.spec(m.SUN, "arcs", color=six[1], rotate=248), m.spec(m.X, color=six[2], rotate=170, zoom=205), m.spec(m.STAR12, color=six[3], rotate=248), m.spec(m.HOURGLASS, color=six[4], rotate=246)], "DROP 4: every colour at once")
    s.titles = 5
    s.title(128, 2.6, 126)
    s.beams(129, 1, "counting", W, W, 2.6, 0)
    s.icon(129, 3.6, "x_chest", 2, SIX, "The chest, wide open", 127, 320, {8: 185})
    s.title(130, 2.5, 128)
    s.beams(131, 1, "noughts", W, W, 3.4, 0)
    s.logo(132, 0.4, "knot_rainbow", SIX[:2], {8: 200})
    s.title(132, 2.6, 130)
    s.beams(133, 1, "spokes", W, W, 3, 0)
    s.icon(134, 0, "x_ring_dance", 1, SIX, "Everybody in the ring, a colour a stroke", 132, 335, {6: 185})
    s.beams(134, 2.4, "crossfire", W, W, 3.2, 2)
    s.title(135, 1.8, 133)


def _out(s: Score) -> None:
    """Bars 136-145: pads, and the credits; three taps, an X on each, three in a row; a last hit."""
    s.rainbow = False
    q = lettering("SCHOOLBOY", ("yellow",), 110, 320, 96, 0, 200, "Futural") + lettering("Q", ("red",), 330, 200, 44, 0, -90)
    s.pic(136, 1.6, f"Credit: {MAKER}", q, {11: 110}, None, "credit", MAKER)
    s.pic(138, 0, f"Credit: {GUESTS[0]}", lettering(GUESTS[0], ("yellow",), 170, 320, 110, 0, 20) + _lines([[[-320, -130], [320, -130]], [[-320, 170], [320, 170]]], "red"), {11: 110}, None, "credit", GUESTS[0])
    s.pic(139, 2, f"Credit: {GUESTS[1]}", lettering(GUESTS[1], ("white",), 200, 300, 110, 0, 20) + _lines([[[-320, -150], [320, -150]], [[-320, 190], [320, 190]]], "red"), {11: 110}, None, "credit", GUESTS[1])
    s.logo(140, 2.6, "knot_gradient", ("yellow", "red"), {11: 120})
    for i, (n, marks) in enumerate(zip(TAPS, ("o.ox.....", "o.oxx....", "o.oxxx..."))):
        s.pic(n, 0, f"The board: a tap, and an X ({'one, two, three'.split(', ')[i]})", icons.render(_board(marks), GILT, 300), {11: 120}, None, "board")
    s.pic(142, 3.7, "Three in a row", icons.render(_board("o.oxxx...") + [(1, [[-100, 0], [100, 0]])], GILT, 300) + m.posts((-332, 332), "yellow"), {11: 150}, None, "board")
    s.icon(144, 1.4, "x_crowned", 1, GILT, "X takes a bow", None, 300, {11: 120})
    s.dark(bar(END), "dark: the last hit has rung out")


TAPS = (141.64, 142.04, 142.45)               # three taps on their own near the end, in bars

PARTS = (_hook_map, _first_drop, _crimson, _hook_crossing, _second_drop, _gold, _haze, _third_drop, _switch, _the_rest, _hook_chest, _open, _out)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 9) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)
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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
