"""21 Questions, 50 Cent with Nate Dogg: a television quiz for two, and the lightbox counts every question.

    .venv/bin/python -m shows.tracks.fifty_21_questions             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.fifty_21_questions --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.fifty_21_questions --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.fifty_21_questions --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/fifty-21-questions.mp3, 224.44 s decoded, the row's own length)
  Tempo    158 of the 164 claps in bars 0-81 sit on one straight line: 93.047 BPM, 3 ms of spread. One tempo from end to end.
  Bar one  1.829 s, so bar n starts at 1.829 + 2.5793 n. Five taps of a count-in (0.20, 0.68, 1.17, 1.49, 1.67 s), then the first full hit at
           1.84 s. The clap falls on beats 2 and 4 from there, the C sharp minor chord and its low C sharp come back on the bar line, and
           the F sharp on every fourth bar. (Counted from the first tap the bar would be half a bar early, and the chords would change on beat 3.)
  Drums    One bar, looped 85 times and never dropped out: kicks on beats 0, 2.33 and a pickup at 3.85; claps on 1 and 3; hats on every beat, with
           an open one on 1.5 and 3.5. That is HITS, and the lists change on it. As the drums never stop, every drop here is made by going dark.
  Loop     The harmony goes round in four bars. The three hooks are the same recording (bars 12, 36 and 60: a beat of one is the same as that
           beat of the others within 1 %), and so are the two halves of each from their second bar on.
  Voice    Found by taking the loop's own spectrum away. A rapped line starts on about beat 3.5 of the bar before its own and rhymes on beat 2;
           in the hook a line starts on 0.1, on 2.6 of the next bar, on 3.2 of the one after. Good to a quarter of a beat in the hooks and the
           bridge, to about half a beat inside a rapped line (syllables spread over the line and pulled to the nearest attack).
  End      The voice stops in bar 75; the beat goes on alone and fades from bar 81. Nothing can be heard after bar 85 (221 s).

THE COUNT is the motif. Leave the hook out and the two of them really ask twenty-one: nine in verse 1, eight in verse 2, four in the bridge.
Each one lights the next number on the lightbox as the question ends, in another corner of the studio every time (`the_box`), and the last
number is lit on the beat it is sung. That is what the jackpot pays out for.
THE LEADS are two question marks, a blue one who asks and a gold one, turned towards each other, who may answer. Their shape is half a heart.
They start at podiums far apart; each hook brings them nearer; at the jackpot they touch, their two dots become one, and it was a heart all along.

  bars     what is heard                      what is seen
  before   five taps                          five lamps clunk on, one a tap
  0-3      a voice and its echo               the studio lights; the skyline; the title; the host's name; applause
  4-11     the sung opening                   blue: a sofa, a saloon car, a giddy question mark, two chairs sliding together, prizes, a tear, cards, a bulb
  12-19    hook 1                             DROP. The answer card with a heart to tick; rain on the asker; the two podiums. Lists on the drums between
  20-35    verse 1                            DROP. Royal blue and gold: a thing for every line, a number for every question: 1 to 9
  36-43    hook 2                             HAZE ONLY, but for the title: two spotlights look for each other round the room, and cross
  44-59    verse 2                            DROP. The hot seat, red and gold: 10 to 17
  60-67    hook 3                             DROP. The hook's pictures again, but answered: the gold one brings an umbrella
  68-75    the bridge                         a long car and a bus, twice: 18, 19, 20, and 21 as it is sung
  76-79    the beat alone                     DROP. JACKPOT, THE ONLY RAINBOW: the wheel, the two halves of the heart, 21 in every colour
  80-85    the fade                           credits, the title, the set in the dark, the television switched off

COLOUR: royal blue asks, warm gold answers, white is studio light. Red comes in with the hot seat in verse 2 and with every wrong answer.
TYPE: Roman Duplex, whose double line looks like neon tube, for the numbers and short words; long words in Futural, its single-line sister.
WORDS: the page is optional, read at runtime; WORDS lets a few plain words through by digest. Pictures and times are the same without it.
Lines about smoking, violence, prison or bed get a sofa, a steering wheel, a padlock and lights. No size pulse anywhere.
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

TITLE = "21 Questions"
ARTIST = "50 Cent, Nate Dogg"
AUDIO = "music/fifty-21-questions.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "fifty-21-questions-lyrics.txt"
DURATION = 224.44

BPM = 93.047
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.829
TAPS = (0.197, 0.677, 1.165, 1.485, 1.666)    # the count-in, seconds
END = 85                                      # nothing is heard after this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "count-in"), (0, "on air"), (4, "sung opening"), (12, "hook 1"), (20, "verse 1: 1 to 9"), (36, "hook 2: haze"), (44, "verse 2: 10 to 17"),
            (60, "hook 3"), (68, "bridge: 18 to 21"), (76, "JACKPOT"), (80, "credits"))
DROPS = (12, 20, 44, 60, 76)
PEAK, CALM = 76, 80                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("fifty-21-questions")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(22, 2.2): ("prog:animation_a:12", 3.6), (64, 2.3): ("prog:animation_b:12", 5.5)}      # bar and beat: (a calendar / a blue mystery box, how many beats)
WORD = "21 QUESTIONS"
MAKER, GUEST = "50 CENT", "NATE DOGG"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

STUDIO, GILT, SEAT = ("blue", "yellow", "white"), ("yellow", "blue", "white"), ("yellow", "red", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2: haze' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_HOOK = ((0, 0.1), (1, 2.6), (2, 3.2), (3, 3.8), (5, 2.6), (6, 3.2))
ONSETS = ((0, 1.2), (1, 1.4), (2, 1.2), (3, 1.4),
          (4, 1.0), (5, 0.4), (6, 0.4), (7, 0.4), (7, 3.9), (9, 0.4), (10, 0.1), (10, 3.8),
          *((12 + n, b) for n, b in _HOOK),
          (19, 3.5), (20, 2.9), (21, 2.8), (22, 2.8), (23, 3.1), (24, 2.6), (25, 3.1), (26, 2.8), (27, 2.8), (28, 2.8), (29, 3.4), (30, 2.7), (31, 3.3), (32, 3.2), (33, 2.8), (34, 3.2),
          *((36 + n, b) for n, b in _HOOK),
          (44, 0.4), (44, 3.8), (45, 3.1), (46, 3.1), (47, 3.2), (48, 3.5), (49, 3.0), (50, 3.0), (51, 2.9), (52, 3.1), (53, 2.9), (54, 2.2), (55, 2.7), (56, 3.2), (58, 0.4), (58, 3.7),
          *((60 + n, b) for n, b in _HOOK),
          (67, 3.3), (69, 2.3), (71, 3.3), (73, 2.3))
SUNG = 3.3                                    # the beat of bars 69 and 73 on which the number itself is sung

# The lines that ask, in order (the hook's own question is the one they are all about, and is not counted). The bridge asks two in a line.
ASKED = (18, 19, 21, 23, 24, 25, 29, 30, 31, 40, 41, 42, 43, 44, 46, 50, 51, 62, 62, 64, 64)

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {9: (2, "fa1eadc4c699"), 10: (2, "17d5efa695de"), 11: (-2, "677fe21b65f4"), 44: (-1, "1f6f699c7589"), 54: (-1, "32cdb6191962")}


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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange
# Half a heart, which is also a question mark: from the notch over the lobe and down to the point. `side` -1 is the other half.
HALF = [[-2, 36], [6, 58], [26, 74], [52, 74], [72, 56], [74, 30], [58, 4], [32, -16], [12, -36], [4, -58]]
# The same thing standing on its own: hook, stem and a dot.
HOOK = [[-36, 30], [-30, 58], [-6, 76], [20, 72], [38, 50], [34, 24], [14, 4], [2, -14], [0, -42]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _hrt(x: float = 0, y: float = 0, s: float = 1.0) -> list:
    pts = [(0, -88), (-80, 2), (-92, 40), (-62, 76), (-26, 72), (0, 42), (26, 72), (62, 76), (92, 40), (80, 2), (0, -88)]
    return [[x + s * a, y + s * b] for a, b in pts]


def _ask(x: float, y: float, s: float = 1.0, side: int = 1, role: int = 0, turn: float = 0, eyes: float | None = 0) -> list:
    """One of the two question marks, centred on (x, y): side 1 asks, -1 is the one who may answer. eyes: which way they look, None for shut."""
    parts = [(role, HOOK), (role, _arc(0, -74, 13, 13, 90, 450, 6))]
    parts += [(2, [[a, 38], [a + 11, 38]]) for a in (-16, 6)] if eyes is None else [(2, [[a + eyes, 50], [a + eyes, 34]]) for a in (-10, 11)]
    return _all(parts, scale=s, turn=turn, sx=side, dx=x, dy=y)


def _podium(x: float, w: float = 26, y: float = -34, role: int = 2) -> list:
    return [(role, [[x - w - 6, y], [x + w + 6, y], [x + w - 4, -96], [x - w + 4, -96], [x - w - 6, y]])]


def _couple(k: int = 0) -> list:
    """The two question marks: 0 at podiums far apart, 1 nearer, 2 nose to nose, 3 together: one heart, one dot."""
    k %= 4
    if k == 3:
        return [(0, HALF), (1, [[-a, b] for a, b in HALF]), (2, _hrt(0, -84, 0.13)), *[(2, [[s * a, 44], [s * a, 30]]) for s in (-1, 1) for a in (24, 44)]]
    if k == 2:
        return [(0, [[a + 14, b] for a, b in HALF]), (1, [[-a - 14, b] for a, b in HALF]), *[(r, _arc(s * 20, -82, 9, 9, 90, 450, 5)) for r, s in ((0, 1), (1, -1))], *[(2, [[s * a, 48], [s * a, 34]]) for s in (-1, 1) for a in (34, 54)], (2, [[-84, -100], [84, -100]])]
    x = (72, 44)[k]
    return _ask(-x, 36, 0.68, -1, 1, 0, 6) + _ask(x, 36, 0.68, 1, 0, 0, -6) + _podium(-x) + _podium(x)          # each opens towards the other


def _asker(k: int = 0) -> list:
    """The asker alone in a spotlight: 0 waiting, 1 up on its toes, 2 its head down, 3 leaning in."""
    k %= 4
    y, turn, eyes = ((6, 0, 0), (18, 8, 6), (-8, -26, None), (8, 22, -6))[k]
    return _ask(0, y, 0.84, 1, 0, turn, eyes) + [(1, _arc(0, -88, 74, 12, 0, 360, 12)), (1, [[-14, 104], [-74, -84]]), (1, [[14, 104], [74, -84]])]


def _chairs(k: int = 0) -> list:
    """Two studio chairs under one lamp: 0 far apart, 1 slid together, a heart between them."""
    k %= 2
    out = []
    for s in (-1, 1):
        x = (62, 44)[k]
        out += [(0 if s > 0 else 1, [[s * (x + 30), 34], [s * (x + 24), -22], [s * (x - 22), -22], [s * (x - 22), -34], [s * (x + 26), -34]]), (2, [[s * x, -34], [s * x, -76]]), (2, [[s * (x - 24), -80], [s * x, -70], [s * (x + 24), -80]])]
    return out + [(2, [[-16, 96], [-10, 78], [10, 78], [16, 96]]), (2, [[-12, 74], [-92, -84]]), (2, [[12, 74], [92, -84]])] + ([(1, _hrt(0, 24, 0.16))] if k else [])


def _skyline(k: int = 0) -> list:
    """A skyline with a spire, two searchlights behind it, which swing on the second step."""
    k %= 2
    city = [[-100, -70], [-100, -20], [-76, -20], [-76, 14], [-54, 14], [-54, -30], [-36, -30], [-36, 40], [-20, 40], [-12, 62], [-12, 92], [-12, 62], [-4, 40], [12, 40], [12, -10], [32, -10], [32, 26], [56, 26], [56, -24], [78, -24], [78, 4], [100, 4], [100, -70], [-100, -70]]
    lights = [(2, _ray(s * 66, 34, 90 + s * (a, -a)[s > 0], 0, 74)) for s in (-1, 1) for a in ((22, 40), (-8, 12))[k]]
    return [(0, city), *[(1, [[x, y], [x, y - 14]]) for x, y in ((-88, -34), (-64, 0), (-28, 22), (2, 22), (-28, -8), (2, -40), (44, 10), (66, -40), (88, -12))], *lights]


def _sofa(k: int = 0) -> list:
    """A sofa with a cushion, somebody's cat asleep on it."""
    k %= 2
    out = [(0, [[-92, -50], [-98, 12], [-70, 16], [-66, -12], [66, -12], [70, 16], [98, 12], [92, -50], [-92, -50]]), (0, [[-72, 16], [-66, 54], [66, 54], [72, 16]]), (2, [[-80, -50], [-84, -72]]), (2, [[80, -50], [84, -72]]),
           (1, [[-40, -12], [-46, 12], [-30, 26], [8, 26], [30, 8], [34, -12]]), (1, [[-44, 14], [-46, 32], [-36, 24], [-30, 26], [-22, 34], [-20, 20]])]
    return out + [(2, [[x, y], [x + r, y], [x, y - r], [x + r, y - r]]) for x, y, r in (((-6, 62, 12), (14, 80, 16)) if k else ((-2, 72, 14), (22, 92, 18)))]


def _saloon(k: int = 0) -> list:
    """A big saloon car, then its lights on."""
    k %= 2
    out = [(0, [[-98, -30], [-96, 0], [-58, 8], [-34, 42], [34, 42], [62, 8], [96, -2], [98, -30]]), (0, [[-34, -30], [34, -30]]), (2, [[-48, 8], [-28, 34], [-2, 34], [-2, 8], [-48, 8]]), (2, [[6, 8], [6, 34], [30, 34], [52, 8], [6, 8]])]
    for x in (-62, 62):
        out += [(1, _arc(x, -32, 25, 25, 0, 360, 10)), (1, _arc(x, -32, 9, 9, (0, 45)[k], (360, 405)[k], 4))]
    return out + ([(1, [[-100, -8], [-117, 2]]), (1, [[-100, -14], [-119, -16]]), (1, [[-100, -20], [-117, -34]])] if k else [(1, [[-98, -12], [-88, -12]])])


def _giddy(k: int = 0) -> list:
    """The asker going giddy: its hook winds up into a coil."""
    k %= 2
    coil = [[(10 + 5.0 * i) * math.cos(0.72 * i + 2.6 * k), 24 + (10 + 5.0 * i) * math.sin(0.72 * i + 2.6 * k)] for i in range(14)]
    return [(0, coil + [[4, -52]] if k else [*coil, [30, -30], [4, -52]]), (0, _arc(4, -82, 10, 10, 0, 360, 5)), *[(1, _ray(0, 14, d + 20 * k, 84, 98)) for d in range(0, 360, 60)]]


def _prizes(k: int = 0) -> list:
    """The prize table: three parcels, then their lids off."""
    k %= 2
    out = [(2, [[-100, -60], [100, -60], [90, -78], [-90, -78], [-100, -60]])]
    for i, (x, w, h) in enumerate(((-62, 30, 48), (4, 28, 78), (66, 26, 38))):
        lift = 18 * k
        out += [(i % 2, [[x - w, -60], [x - w, -60 + h], [x + w, -60 + h], [x + w, -60], [x - w, -60]]), (1 - i % 2, [[x, -60], [x, -60 + h]]), (i % 2, [[x - w - 4, -56 + h + lift], [x + w + 4, -56 + h + lift]]),
                (1 - i % 2, [[x, -56 + h + lift], [x - 16, -38 + h + lift], [x + 16, -38 + h + lift], [x, -56 + h + lift]])]
    return out


def _smile_tear(k: int = 0) -> list:
    """A face with one tear, then the tear wiped away and the smile wide."""
    k %= 2
    out = [(0, _arc(0, 0, 84, 84, 0, 360, 18)), (2, _arc(-30, 22, 13, 13, 20, 160, 4)), (2, _arc(30, 22, 13, 13, 20, 160, 4))]
    if k:
        return out + [(1, [[-54, -14], [-34, -46], [0, -58], [34, -46], [54, -14], [-54, -14]]), *[(1, _ray(0, 0, d, 92, 108)) for d in (45, 135, 225, 315)]]
    return out + [(1, _arc(0, -20, 44, 26, 200, 340, 6)), (2, [[40, 14], [30, -8], [40, -18], [50, -8], [40, 14]])]


def _cards(k: int = 0) -> list:
    """The host's cards in a fan, a question mark on the top one."""
    k %= 2
    w, y = ((66, 62), (84, 48))[k]
    out = [(0, _rect(40, 62, 0, 14)), (1, [[a * 0.66, 22 + b * 0.58] for a, b in HOOK]), (1, _arc(0, -24, 5, 5, 0, 360, 4))]
    for s in (-1, 1):                               # the cards behind show only their outer edges
        out += [(0, [[s * 40, 70], [s * w, y], [s * (w - 26), y - 106], [s * 40, -48]]), (2, [[s * (w - 14), y - 16], [s * (w - 26), y - 12]])]
    return out + [(2, [[-52, -62], [-24, -78], [24, -78], [52, -62]])]


def _bulb(k: int = 0) -> list:
    """The answer: a light bulb, then lit."""
    k %= 2
    out = [(0, [[-20, -40], [-24, -14], [-48, 14], [-50, 46], [-28, 76], [0, 84], [28, 76], [50, 46], [48, 14], [24, -14], [20, -40]]), (2, [[-20, -48], [20, -48]]), (2, [[-18, -60], [18, -60]]), (2, [[-12, -72], [0, -80], [12, -72]])]
    return out + ([(1, _hrt(0, 32, 0.3)), *[(1, _ray(0, 34, d, 62, 83)) for d in (-20, 15, 50, 90, 130, 165, 200)]] if k else [(1, [[-12, -36], [-16, 24], [-6, 36], [0, 22], [6, 36], [16, 24], [12, -36]])])


def _answers(k: int = 0) -> list:
    """The answer card: three boxes, a cross, a square, a heart; on the second step the heart's box is ticked and shines."""
    k %= 2
    out = [(0, _rect(94, 84)), *[(2, _rect(17, 17, -60, y)) for y in (52, 0, -52)], (0, [[-24, 38], [4, 66]]), (0, [[-24, 66], [4, 38]]), (0, _rect(14, 14, -10, 0)), (1, _hrt(4, -52, (0.24, 0.3)[k]))]
    return out + ([(1, [[-74, -50], [-62, -66], [-34, -26]]), *[(1, _ray(4, -52, d, 38, 58)) for d in (-30, 0, 30)]] if k else [(2, [[30, 52], [74, 52]]), (2, [[30, 0], [74, 0]])])


def _rained(k: int = 0) -> list:
    """The asker under a rain cloud; on the second step the other one has come with an umbrella."""
    k %= 2
    cloud = [(2, [[-52, 62], [-66, 74], [-52, 92], [-28, 88], [-8, 102], [18, 92], [44, 96], [58, 76], [46, 62], [-52, 62]])]
    if not k:
        return cloud + _ask(0, -30, 0.7, 1, 0, -14, None) + [(1, [[x, y], [x - 7, y - 20]]) for x, y in ((-44, 48), (-10, 50), (28, 48), (-60, 10), (56, 14), (-54, -30), (54, -28))]
    brolly = [(1, _arc(0, 16, 80, 44, 180, 0, 7)), (1, [[-80, 16], [-40, 26], [0, 16], [40, 26], [80, 16]]), (1, [[0, 60], [0, -70], [8, -78], [16, -70]])]
    return brolly + _ask(-40, -42, 0.5, -1, 1, 0, 6) + _ask(42, -42, 0.5, 1, 0, 0, -6) + [(2, [[x, y], [x - 7, y - 18]]) for x, y in ((-66, 92), (-22, 98), (28, 96), (74, 90))]


def _piggy(k: int = 0) -> list:
    """An empty piggy bank: its last coin has rolled out; then nothing but a moth."""
    k %= 2
    pig = [(0, [[-62, 26], [-34, 48], [16, 50], [54, 32], [66, 4], [54, -26], [38, -36], [38, -62], [18, -62], [16, -42], [-26, -42], [-28, -62], [-48, -62], [-50, -32], [-66, -16], [-84, -16], [-84, 12], [-70, 14], [-62, 26]]), (0, [[-44, 42], [-46, 66], [-22, 50]]),
           (1, [[-12, 50], [18, 50]]), (2, [[-50, 20], [-50, 12]]), (2, [[-78, 2], [-78, -6]]), (0, [[66, 4], [80, 12], [74, 24], [86, 28]]), (2, [[-96, -66], [96, -66]])]
    if k:
        return pig + [(1, [[8, 78], [-14, 98], [-20, 76], [8, 72], [36, 76], [30, 98], [8, 78]]), (1, [[8, 80], [8, 62]])]
    return pig + [(1, _arc(74, -48, 16, 16, 0, 360, 9)), (1, [[74, -41], [74, -55]]), (2, [[96, -30], [106, -24]]), (2, [[98, -46], [110, -46]])]


def _tumble(k: int = 0) -> list:
    """The asker slipping off its podium, then upside down in the air."""
    k %= 2
    if not k:
        return _podium(-44, 30, 0) + _ask(16, 40, 0.62, 1, 0, -38, 6) + [(1, _arc(-10, 40, 66, 60, a, a - 26, 3)) for a in (60, 20)]
    return _podium(-62, 26, 10) + _ask(34, -14, 0.68, 1, 0, 168, 6) + [(1, [[x, 98], [x, 98 - h]]) for x, h in ((4, 34), (28, 24), (52, 38), (76, 22))] + [(1, [[4, -98], [92, -98]])]


def _scent(k: int = 0) -> list:
    """A bottle of scent with a squeeze bulb, and then the cloud of it."""
    k %= 2
    out = [(0, [[-30, -84], [-56, -56], [-56, -14], [-30, 10], [10, 10], [36, -14], [36, -56], [10, -84], [-30, -84]]), (2, [[-54, -34], [-32, -28], [-10, -38], [12, -28], [34, -34]]), (0, _rect(14, 10, -10, 22)), (1, [[-24, 26], [-52, 34], [-66, 30]]), (1, _arc(-82, 26, 16, 13 - 5 * k, 0, 360, 8)), (0, [[4, 28], [20, 28]])]
    puff = ((30, 28), (52, 44), (50, 22), (74, 34), (70, 10), (96, 44), (90, 14))
    return out + ([(1, _hrt(80, 74, 0.16))] + [(1, [[x, y], [x + 6, y + 3]]) for x, y in puff] if k else [(1, [[x, y], [x + 6, y + 3]]) for x, y in puff[:3]])


def _padlock(k: int = 0) -> list:
    """A big padlock with a heart for a keyhole: shut, then open."""
    k %= 2
    hoop = [[-34, 12], [-34, 50], [-18, 76], [18, 76], [34, 50], [34, 12]]
    if k:
        hoop = [[-34, 12], [-34, 62], [-52, 88], [-86, 88], [-102, 62], [-102, 44]]
    return [(0, _rect(62, 48, 0, -36)), (2, hoop), (2, [[x * 0.72, 12 + (y - 12) * 0.86] for x, y in hoop] if not k else [[-46, 12], [-46, 58], [-60, 76], [-80, 76], [-90, 60], [-90, 44]]), (1, _hrt(0, -28, 0.26)), (1, [[0, -50], [0, -66]]), *([(1, _ray(0, -34, d, 74, 98)) for d in (20, 0, -20)] if k else [])]


def _abacus(k: int = 0) -> list:
    """An abacus; the beads slide over on the second step."""
    k %= 2
    out = [(0, _rect(92, 74)), *[(2, [[-92, y], [92, y]]) for y in (42, 0, -42)]]
    for y, n in ((42, 3), (0, 4), (-42, 2)):
        for i in range(n):
            x = (-70 + 26 * i) if (y == 0) == bool(k) else (70 - 26 * i)
            out.append((1, [[x, y + 15], [x + 10, y], [x, y - 15], [x - 10, y], [x, y + 15]]))
    return out


def _banger(k: int = 0) -> list:
    """An old banger on wobbly wheels, smoking; then its bumper falls off."""
    k %= 2
    out = [(0, [[-86, -26], [-90, 8], [-52, 14], [-44, 52], [28, 48], [40, 12], [88, 6], [86, -28], [-86, -26]]), (2, [[-40, 16], [-34, 42], [-8, 42], [-8, 14], [-40, 16]]), (2, [[2, 14], [2, 40], [20, 40], [28, 12], [2, 14]]), (0, [[-20, 0], [-8, -10], [0, 4], [12, -8]]),
           (1, _arc(-52, -36, 21, (25, 19)[k], 0, 360, 9)), (1, _arc(52, -38, 21, (19, 25)[k], 0, 360, 9)), (2, [[88, -20], [104, -20]]), (2, [[108, -10], [116, 2], [106, 10], [118, 24], [110, 34]])]
    return [(r, [[x - 8, y] for x, y in s]) for r, s in out] + ([(1, [[-112, -66], [-74, -80]]), (1, [[-104, -40], [-96, -56]])] if k else [(1, [[-98, -10], [-98, -30]])])


def _conjuror(k: int = 0) -> list:
    """A top hat with a wand over it, then a puff of smoke and nobody there."""
    k %= 2
    out = [(0, [[-46, -10], [-38, -84], [38, -84], [46, -10]]), (0, _arc(0, -10, 72, 13, 0, 360, 12)), (1, [[-44, -30], [44, -30]])]
    if k:
        puff = [[-30, 6], [-60, 22], [-48, 48], [-60, 72], [-26, 78], [0, 100], [26, 78], [60, 72], [48, 48], [60, 22], [30, 6]]
        return out + [(2, puff), (1, [[-14, 40], [-6, 48], [2, 40], [10, 48], [18, 40]]), *[(1, _ray(0, 46, d, 74, 90)) for d in (0, 40, 140, 180)]]
    return out + _ask(0, 42, 0.5, 1, 2, 0, 0) + [(1, [[44, 34], [92, 76]]), (1, [[86, 90], [98, 90]]), (1, [[92, 84], [92, 98]])]


def _plaster(k: int = 0) -> list:
    """A heart with a plaster on it, then two hearts side by side, holding up."""
    k %= 2
    if k:
        return [(0, _hrt(-42, 0, 0.62)), (1, _hrt(46, 0, 0.62)), *_all([(2, _rect(26, 9)), (2, [[-6, -4], [-6, 4]]), (2, [[6, -4], [6, 4]])], turn=24, dx=-46, dy=8), (2, [[-90, -72], [94, -72]]), (2, _arc(46, 12, 18, 14, 200, 340, 4))]
    strip = [(2, _rect(50, 15)), (2, _rect(14, 15)), *[(2, [[x, y], [x + 3, y]]) for x in (-5, 5) for y in (-5, 5)]]
    return [(0, _hrt(0, 0, 0.98)), *_all(strip, turn=28, dy=16), (1, [[-96, 74], [-80, 62]]), (1, [[-108, 48], [-92, 46]]), (1, [[96, 74], [80, 62]]), (1, [[108, 48], [92, 46]])]


def _tandem(k: int = 0) -> list:
    """A bicycle made for two; the pedals go round and it leaves lines behind it."""
    k %= 2
    out = [(1, _arc(x, -46, 34, 34, 11 * k, 360 + 11 * k, 11)) for x in (-66, 66)] + [(1, _ray(x, -46, 90 * k / 2 + d, -34, 34)) for x in (-66, 66) for d in (0, 90)]
    out += [(0, [[-66, -46], [-46, 14], [6, 14], [58, 14], [66, -46]]), (0, [[-46, 14], [-22, -46], [6, 14], [30, -46], [58, 14]]), (0, [[-22, -46], [30, -46]]), (0, [[58, 14], [62, 34], [80, 38]]), *[(2, [[x - 14, 26], [x + 12, 26]]) for x in (-48, 4)], (0, [[6, 26], [12, 40], [28, 42]])]
    return out + [(2, [[x - 10 * (-1) ** k, -46 - 10], [x + 10 * (-1) ** k, -46 + 10]]) for x in (-22, 30)] 


def _wheel(k: int = 0) -> list:
    """A steering wheel, turned one way and the other, the road in front of it."""
    k %= 2
    spokes = [(1, _ray(0, -22, d + (13, -13)[k], 18, 60)) for d in (0, 180, 270)]
    return [(0, _arc(0, -22, 74, 74, 0, 360, 18)), (0, _arc(0, -22, 60, 60, 10, 370, 14)), (1, _arc(0, -22, 18, 18, 0, 360, 8)), *spokes, (2, [[-98, 48], [-20, 98], [20, 98], [98, 48]]), (2, [[0, 62], [0, 74]]), (2, [[0, 82], [0, 92]])]


def _lens(k: int = 0) -> list:
    """A magnifying glass going over a heart, and what it finds in it."""
    k %= 2
    x, y = ((-26, 22), (0, 16))[k]
    out = [(2, _arc(x, y, 58, 58, 0, 360, 16)), (2, [[x + 41, y - 41], [x + 84, y - 84]]), (2, [[x + 49, y - 33], [x + 92, y - 76]])]
    return out + ([(1, _hrt(x, y, 0.44)), (0, [[x + a * 0.46 - 14, y + 2 + b * 0.36] for a, b in HALF]), (0, _arc(x - 12, y - 24, 3, 3, 0, 360, 3))] if k else [(1, _hrt(30, -24, 0.5)), (0, _arc(x, y, 44, 44, 110, 160, 3))])


def _burger(k: int = 0) -> list:
    """A burger on a flipper; then tossed, all its layers in the air."""
    k %= 2
    d = 18 * k
    out = [(1, [[-54, 26 + 2 * d], [-50, 52 + 2 * d], [-24, 70 + 2 * d], [24, 70 + 2 * d], [50, 52 + 2 * d], [54, 26 + 2 * d], [-54, 26 + 2 * d]]), (2, [[-58, 14 + d], [-38, 4 + d], [-18, 14 + d], [2, 4 + d], [22, 14 + d], [42, 4 + d], [58, 14 + d]]), (0, [[-54, -6], [54, -6], [54, -20], [-54, -20], [-54, -6]]),
           (1, [[-54, -32 - d / 2], [54, -32 - d / 2], [46, -50 - d / 2], [-46, -50 - d / 2], [-54, -32 - d / 2]]), (2, [[-60, -66 - d / 2], [60, -66 - d / 2], [104, -46 - d / 2]]), *[(2, [[x, y + 2 * d], [x + 5, y + 3 + 2 * d]]) for x, y in ((-24, 50), (0, 58), (22, 50))]]
    return out + ([(0, _arc(0, 0, 92, 92, a, a + 28, 3)) for a in (150, 190)] if k else [])


def _telephone(k: int = 0) -> list:
    """An old telephone: ringing, then off the hook."""
    k %= 2
    base = [(0, [[-60, -76], [-52, -22], [-26, 10], [26, 10], [52, -22], [60, -76], [-60, -76]]), (2, _arc(0, -34, 26, 26, 0, 360, 10)), *[(2, _ray(0, -34, d, 12, 17)) for d in range(0, 360, 60)]]
    hand = [(1, [[-74, 14], [-78, 36], [-48, 56], [48, 56], [78, 36], [74, 14], [48, 14], [44, 34], [-44, 34], [-48, 14], [-74, 14]])]
    if k:
        return base + _all(hand, turn=24, dx=-6, dy=30, scale=0.92) + [(2, [[62, -60], [78, -40], [66, -16], [84, 6], [74, 30]])]
    return base + hand + [(1, _ray(0, 40, d, a, a + 18)) for d, a in ((20, 92), (45, 64), (135, 64), (160, 92))]


def _post(k: int = 0) -> list:
    """A letter sealed with a heart; then the answer coming back out of the envelope."""
    k %= 2
    if k:
        return [(0, [[-86, 0], [-86, -84], [86, -84], [86, 0], [0, -46], [-86, 0]]), (2, [[-62, -12], [-62, 84], [62, 84], [62, -12]]), *[(2, [[-42, y], [x, y]]) for y, x in ((62, 40), (44, 28))], (1, _hrt(0, 12, 0.26))]
    return [(0, _rect(92, 62)), (0, [[-92, 62], [0, -10], [92, 62]]), (0, [[-92, -62], [-30, 14]]), (0, [[92, -62], [30, 14]]), (1, _hrt(0, -8, 0.3)), (2, _rect(13, 15, 70, 80)), *[(2, [[-100, y], [-119, y]]) for y in (30, 0, -30)]]


def _nightcap(k: int = 0) -> list:
    """The moon in a nightcap, asleep; its tassel swings."""
    k %= 2
    moon = [[20, 44], [-14, 34], [-40, 8], [-46, -26], [-32, -60], [0, -84], [40, -84], [6, -58], [-4, -34], [0, -8], [-14, -16], [-4, -34]]
    tx = (74, 54)[k]
    return [(1, moon[:10] + [[20, 44]]), (1, [[0, -34], [-12, -40], [0, -44]]), (2, [[-26, -14], [-16, -18], [-8, -14]]), (0, [[-58, 22], [30, 58], [24, 72], [-64, 36], [-58, 22]]), (0, [[-60, 38], [-40, 82], [2, 96], [44, 84], [tx, 44]]), (0, [[22, 70], [36, 66], [tx, 44]]), (2, _arc(tx, 32, 11, 11, 90, 450, 6)),
            *[(2, [[x, y], [x + r, y], [x, y - r], [x + r, y - r]]) for x, y, r in ((44, -6, 14), (68, -30 + 8 * k, 18))]]


def _tickets(k: int = 0) -> list:
    """Two tickets for tonight, side by side and then torn off."""
    k %= 2
    one = [[-74, 26], [-74, 8], [-66, 0], [-74, -8], [-74, -26], [74, -26], [74, -8], [66, 0], [74, 8], [74, 26], [-74, 26]]
    out = []
    for i, (turn, dy) in enumerate((((10, 34), (-8, -34)), ((24, 40), (-18, -42)))[k]):
        out += _all([(i, one), (2, [[34, 26], [34, 12]]), (2, [[34, 4], [34, -10]]), (2, [[34, -18], [34, -26]]), (1 - i, _hrt(-18, 0, 0.18))], turn=turn, dy=dy)
    return out


def _dad(k: int = 0) -> list:
    """Somebody's father in the doorway: glasses, moustache, eyebrows; then one eyebrow up."""
    k %= 2
    return [(2, [[-78, -98], [-78, 98], [78, 98], [78, -98]]), (2, [[64, -4], [64, -18]]), (0, [[-48, 30], [-46, -34], [-24, -66], [24, -66], [46, -34], [48, 30]]), (0, [[-48, 30], [-40, 60], [0, 72], [40, 60], [48, 30]]), *[(1, _arc(s * 22, 14, 17, 14, 0, 360, 8)) for s in (-1, 1)], (1, [[-5, 14], [5, 14]]),
            (0, [[-38, 38], [-8, (30, 40)[k]]]), (0, [[38, (38, 52)[k]], [8, (30, 44)[k]]]), (1, [[0, -18], [-14, -14], [-34, -30], [-10, -30], [0, -26], [10, -30], [34, -30], [14, -14], [0, -18]]), (0, [[-10, -44], [10, -44]])]


def _polygraph(k: int = 0) -> list:
    """The lie detector: a needle on a roll of paper; the line is calm, then it leaps into a heart."""
    k %= 2
    line = [[-86, -14], [-58, -14], [-50, 8], [-40, -36], [-30, -14], [-4, -14], [6, 4], [16, -30], [24, -14], [44, -14]]
    if k:
        line = [[-86, -14], [-52, -14], [-34, -40], [-62, -6], [-54, 14], [-34, 4], [-14, 14], [-6, -6], [-34, -40], [-10, -14], [44, -14]]
    return [(0, [[-92, -66], [-92, 38], [66, 38], [66, -66], [-92, -66]]), *[(2, [[x, 38], [x, 28]]) for x in (-70, -40, -10, 20, 50)], (1, line), (2, [[44, -14], [82, 54], [96, 54]]), (2, _arc(92, 62, 9, 9, 0, 360, 6)), (0, [[-92, 54], [58, 54]]), *[(0, _arc(x, 62, 8, 8, 0, 360, 6)) for x in (-92, 60)]]


def _steaming(k: int = 0) -> list:
    """A cross face, steam from its ears; then more of it."""
    k %= 2
    out = [(0, _arc(0, -10, 66, 66, 0, 360, 16)), (1, [[-40, 24], [-12, 8]]), (1, [[40, 24], [12, 8]]), (2, [[-26, 6], [-26, -6]]), (2, [[26, 6], [26, -6]]), (1, [[-30, -46], [-16, -34], [-4, -44], [8, -34], [20, -44], [30, -34]])]
    for s in (-1, 1):
        out += [(2, [[s * (72 + 9 * j), 8 + 14 * j + 4 * k], [s * (90 + 5 * j), 22 + 12 * j], [s * (78 + 9 * j), 34 + 14 * j + 4 * k]]) for j in range(2 + k)]
    return out + ([(1, _ray(0, -10, d, 72, 92)) for d in (70, 90, 110)] if k else [])


def _jigsaw(k: int = 0) -> list:
    """Two pieces of a jigsaw, then locked together with a halo over them."""
    k %= 2
    d = (18, 0)[k]
    left = [[-6, 48], [-84, 48], [-84, -48], [-6, -48], [-6, -14], [12, -20], [24, -8], [24, 8], [12, 20], [-6, 14], [-6, 48]]
    right = [[-6, 48], [76, 48], [76, -48], [-6, -48], [-6, -14], [12, -20], [24, -8], [24, 8], [12, 20], [-6, 14], [-6, 48]]
    out = [(0, [[x - d, y] for x, y in left]), (1, [[x + d + 4, y] for x, y in right])]
    return out + ([(2, _arc(0, 76, 52, 13, 0, 360, 12)), (2, _hrt(-46, 0, 0.18)), (2, _hrt(50, 0, 0.18))] if k else [(2, [[-50, 0], [-46, 0]]), (2, [[60, 0], [64, 0]]), *[(2, [[x, y], [x, y + 16]]) for x, y in ((0, 62), (0, -78))]])


def _dream(k: int = 0) -> list:
    """A sleeper's dream: a cloud with a star in it, then with a heart."""
    k %= 2
    cloud = [[-60, -14], [-88, 2], [-86, 34], [-60, 44], [-48, 74], [-12, 80], [10, 94], [48, 82], [62, 54], [88, 40], [86, 6], [58, -14], [20, -20], [-20, -22], [-60, -14]]
    star = [[r * math.cos(math.radians(90 + 36 * i)), 32 + r * math.sin(math.radians(90 + 36 * i))] for i, r in enumerate([38, 16] * 5 + [38])]
    return [(2, cloud), (1, _hrt(0, 32, 0.42) if k else star), (2, _arc(-30, -40, 11, 8, 0, 360, 7)), (2, _arc(-46, -60, 7, 5, 0, 360, 6)), (0, [[-100, -92], [-96, -74], [-60, -72], [-54, -92], [-100, -92]]), (0, [[-54, -84], [40, -80], [92, -92]])]


def _jeans(k: int = 0) -> list:
    """A pair of jeans: hung up straight, then dancing."""
    k %= 2
    b = (0, 22)[k]
    return [(0, [[-46, 84], [46, 84], [56 + b, -88], [16 + b, -88], [2, 22], [-14 - b, -88], [-54 - b, -88], [-46, 84]]), (0, [[-48, 68], [48, 68]]), (1, [[0, 68], [0, 36], [-10, 40]]), (1, [[-46, 48], [-24, 52], [-18, 68]]), (1, [[46, 48], [24, 52], [18, 68]]), *[(1, [[x, 84], [x, 66]]) for x in (-30, 30)], *[(1, [[x + 4 + s * b, -78], [x + 34 + s * b, -78]]) for x, s in ((-56, -1), (14, 1))], (2, _arc(-14, 76, 3, 3, 0, 360, 4))]


def _clown(k: int = 0) -> list:
    """A clown doing its best: hat, big nose, turned-down mouth and then a grin."""
    k %= 2
    mouth = [[-46, -28], [-24, -52], [0, -58], [24, -52], [46, -28], [0, -38], [-46, -28]] if k else [[-34, -52], [-16, -36], [16, -36], [34, -52]]
    out = [(0, _arc(0, -8, 62, 62, 128, 412, 13)), (1, _arc(0, -8, 15, 15, 0, 360, 9)), (2, mouth), *[(2, [[x, 24], [x, 8]]) for x in (-24, 24)], (1, [[-30, 48], [8 * k, 104], [30, 48], [-30, 48]])]
    for s in (-1, 1):
        out.append((1, [[s * 54, 26], [s * 78, 40], [s * 74, 18], [s * 94, 8], [s * 72, -4], [s * 62, -14]]))
    return out + [(2, _arc(8 * k, 104, 7, 7, 0, 360, 5))]


def _slate(k: int = 0) -> list:
    """A blackboard on its easel: one and one, then what they make: a heart; an apple for the teacher."""
    k %= 2
    out = [(0, _rect(80, 52, 0, 26)), (0, [[-50, -26], [-66, -94]]), (0, [[50, -26], [66, -94]]), (1, [[-10, -40], [-22, -56], [-14, -80], [0, -76], [14, -80], [22, -56], [10, -40], [0, -46], [-10, -40]]), (1, [[0, -46], [6, -32]])]
    return out + ([(2, _hrt(0, 28, 0.42)), *[(2, _ray(0, 28, d, 48, 62)) for d in (0, 180)]] if k else [(2, [[-44, 0], [-44, 54], [-54, 44]]), (2, [[-14, 28], [14, 28]]), (2, [[0, 14], [0, 42]]), (2, [[44, 0], [44, 54], [34, 44]])])


def _chick(k: int = 0) -> list:
    """A chick, only just out of the egg; then its beak open and its wings up."""
    k %= 2
    out = [(0, [[-40, -20], [-46, 14], [-34, 50], [0, 68], [34, 50], [46, 14], [40, -20]]), (2, [[-62, -14], [-42, -30], [-22, -12], [0, -30], [22, -12], [42, -30], [62, -14], [56, -62], [28, -90], [-28, -90], [-56, -62], [-62, -14]]), *[(2, [[x, 36], [x, 24]]) for x in (-16, 16)], (0, [[-6, 68], [-10, 86], [0, 74], [10, 88], [6, 68]])]
    return out + ([(1, [[-14, 12], [0, 22], [14, 12], [-14, 12]]), (1, [[-10, 4], [0, -8], [10, 4]]), (0, [[-46, 14], [-80, 40], [-70, 10], [-44, -4]]), (0, [[46, 14], [80, 40], [70, 10], [44, -4]])] if k else [(1, [[-12, 14], [0, 2], [12, 14], [-12, 14]])])


def _mask(k: int = 0) -> list:
    """A carnival mask on a stick; then lowered, and a face that knows nothing."""
    k %= 2
    mask = [(0, [[0, 22], [-30, 40], [-86, 48], [-80, 0], [-50, -24], [-16, -14], [0, 4], [16, -14], [50, -24], [80, 0], [86, 48], [30, 40], [0, 22]]), *[(1, [[s * 60, 14], [s * 40, 24], [s * 22, 10], [s * 42, 2], [s * 60, 14]]) for s in (-1, 1)], (2, [[80, 0], [92, -92]]), *[(1, [[s * 30, 40], [s * 38, 72], [s * 50, 44]]) for s in (-1, 1)]]
    if not k:
        return mask
    return _all(mask, scale=0.62, dx=26, dy=-52, turn=-12) + _ask(-34, 34, 0.7, 1, 0, 8, 6) + [(2, [[x, y], [x + 10, y + 12]]) for x, y in ((38, 70), (52, 52))]


def _suitcase(k: int = 0) -> list:
    """A suitcase packed in a hurry, a sleeve hanging out; then walking off."""
    k %= 2
    case = [(0, _rect(68, 46, 0, -12)), (2, [[-22, 34], [-22, 56], [22, 56], [22, 34]]), (1, [[-40, 34], [-40, -58]]), (1, [[40, 34], [40, -58]]), (1, _hrt(0, -10, 0.22)), (2, [[50, -58], [58, -80], [74, -76], [66, -58]])]
    return case + [(2, [[-58, -90], [58, -90]])] if not k else _all(case, turn=-12, dx=14) + [(2, [[-108, y], [-78, y]]) for y in (30, 0, -30)] + [(2, [[-20, -84], [-10, -98], [14, -98]]), (2, [[34, -76], [50, -92], [74, -92]])]


def _anchor(k: int = 0) -> list:
    """An anchor going down on its chain with a heart for a ring: under the waves, then deep, among fish."""
    k %= 2
    y = (6, -26)[k]
    out = [(0, [[0, y + 26], [0, y - 56]]), (0, [[-26, y + 10], [26, y + 10]]), (0, [[-58, y - 22], [-44, y - 48], [0, y - 62], [44, y - 48], [58, y - 22]]), (0, [[-66, y - 36], [-58, y - 22], [-46, y - 30]]), (0, [[66, y - 36], [58, y - 22], [46, y - 30]]), (1, _hrt(0, y + 42, 0.19))]
    out += [(2, [[0, 98 - 16 * i], [(-5, 5)[i % 2], 91 - 16 * i], [0, 84 - 16 * i]]) for i in range((2, 4)[k])]
    if not k:
        return out + [(2, [[-100 + 20 * i, 72 + (8 if i % 2 else -4)] for i in range(11)])]
    return out + [(1, [[s * 88, h], [s * 70, h + 9], [s * 52, h], [s * 70, h - 9], [s * 88, h], [s * 98, h + 9], [s * 98, h - 9], [s * 88, h]]) for s, h in ((-1, 44), (1, 14))]


def _banana(k: int = 0) -> list:
    """A banana skin on the floor; then the asker's feet in the air."""
    k %= 2
    skin = [(1, [[-6, -34], [-2, -54], [-50, -62], [-72, -84], [-34, -78], [-8, -68], [-4, -88], [10, -90], [12, -68], [40, -76], [74, -84], [48, -60], [8, -54], [8, -34], [-6, -34]])]
    if not k:
        return _all(skin, scale=1.25, dy=66) + [(2, [[-96, -48], [96, -48]]), *[(0, _ray(0, -10, d, 62, 88)) for d in (40, 65, 115, 140)]]
    return skin + _ask(-6, 34, 0.68, 1, 0, 74, None) + [(2, _arc(0, 24, 86, 72, a, a + 24, 3)) for a in (10, 44, 150)] + [(2, [[-96, -92], [96, -92]])]


def _bunch(k: int = 0) -> list:
    """A bunch of flowers, bigger the second time."""
    k %= 2
    out = [(2, [[-26, -18], [0, -94], [26, -18], [10, -28], [-10, -28], [-26, -18]]), (0, [[-10, -52], [-26, -60], [-8, -60]]), (0, [[10, -52], [26, -60], [8, -60]])]
    for i, (x, y, r) in enumerate(((0, (46, 58)[k], 22 + 6 * k), (-44, 26, 19 + 6 * k), (44, 26, 19 + 6 * k))):
        out += [(1 if i % 2 else 0, [[x + r * (1.0, 0.6)[j % 2] * math.cos(math.pi * j / 5), y + r * (1.0, 0.6)[j % 2] * math.sin(math.pi * j / 5)] for j in range(11)])]
        if i < 3:
            out.append((2, [[x * 0.86, y - r], [x * 0.3, -20]]))
    return out


def _cake(k: int = 0) -> list:
    """A slice of cake with a cherry; then somebody's fork has been at it."""
    k %= 2
    out = [(0, [[-80, 10], [60, 34], [80, 4], [-80, 10], [-80, -50], [80, -56], [80, 4]]), (1, [[-80, -18], [80, -24]]), (1, [[-80, -28], [80, -34]]), (2, [[-60, 14], [-54, 0], [-44, 10], [-30, -4], [-18, 8], [-2, -6], [12, 6], [28, -8], [44, 4]]), (1, _arc(8, 44, 14, 14, 0, 360, 9)), (1, [[8, 58], [18, 80], [30, 84]]), (2, _arc(0, -58, 98, 14, 180, 360, 8))]
    return out + ([(2, [[-96, 96], [-58, 44]]), *[(2, [[-58 + a, 44 + b], [-46 + a, 24 + b]]) for a, b in ((-8, -5), (0, 0), (8, 5))], (2, [[-68, 36], [-48, 50]])] if k else [])


def _grin(k: int = 0) -> list:
    """A top hat, a bow tie and nothing else but a grin; then the hat is raised."""
    k %= 2
    y = (0, 18)[k]
    return [(0, [[-34, 36 + y], [-38, 92 + y], [38, 92 + y], [34, 36 + y]]), (0, [[-66, 36 + y], [66, 36 + y]]), (1, [[-36, 52 + y], [36, 52 + y]]), (2, [[-56, 8], [-34, -22], [0, -32], [34, -22], [56, 8], [0, -8], [-56, 8]]), *[(2, [[x, y0], [x, y1]]) for x, y0, y1 in ((-28, 0, -20), (0, -8, -32), (28, 0, -20))],
            (1, [[0, -66], [-46, -48], [-46, -86], [0, -66], [46, -48], [46, -86], [0, -66]]), *([(1, _ray(0, 10, d, 88, 104)) for d in (10, 170)] if k else [(2, [[-24, 24], [-14, 24]]), (2, [[14, 24], [24, 24]])])]


def _limousine(k: int = 0) -> list:
    """A long open car, the two of them in the back; a scarf flies out on the second step."""
    k %= 2
    out = [(0, [[-104, -34], [-100, -6], [-34, 2], [-22, -4], [52, -4], [62, 6], [100, 0], [104, -34], [-104, -34]]), (2, [[-34, 2], [-22, 34]]), *[(2, _arc(x, -38, 20, 20, 20 * k, 360 + 20 * k, 8)) for x in (-66, 66)], *_ask(-2, 36, 0.4, -1, 1, 0, 6)[:3], *_ask(38, 36, 0.4, 1, 0, 0, -6)[:3], (1, [[-100, -16], [100, -16]])]
    return out + ([(1, [[56, 50], [76, 58], [90, 48]])] if k else [(2, [[-104, -12], [-96, -12]])])


def _bus(k: int = 0) -> list:
    """A city bus, the two of them at the window; the second time it is a double decker."""
    k %= 2
    top = (40, 92)[k]
    out = [(0, [[-94, -44], [-94, top - 8], [-84, top], [88, top], [96, top - 10], [96, -44], [-94, -44]]), *[(2, _arc(x, -48, 18, 18, 22 * k, 360 + 22 * k, 7)) for x in (-54, 54)], (2, [[-84, -14], [-84, 28], [44, 28], [44, -14], [-84, -14]]), (2, [[56, -40], [56, 28], [86, 28]])]
    out += _ask(-52, 7, 0.22, -1, 1, 0, None)[:2] + _ask(-14, 7, 0.22, 1, 0, 0, None)[:2]
    return out + ([(1, [[-94, 40], [96, 40]]), (2, [[-84, 52], [-84, 80], [86, 80], [86, 52], [-84, 52]])] if k else [(1, [[-94, -26], [54, -26]]), (1, [[-102, 4], [-118, 4]]), (1, [[-102, -18], [-118, -18]])])


def _fortune(k: int = 0) -> list:
    """The wheel of fortune, a notch further round; the pointer clicks."""
    k %= 2
    out = [(0, _arc(0, 0, 80, 80, 0, 360, 16)), (2, _arc(0, 0, 16, 16, 0, 360, 8)), *[((1, 2)[i % 2], _ray(0, 0, 45 * i + 22.5 * k, 16, 80)) for i in range(8)], (1, [[-9, 104], [9, 104], [(0, 7)[k], 84], [-9, 104]])]
    return out + [(2, [[-46, -66], [-66, -100], [66, -100], [46, -66]])]


def _cup(k: int = 0) -> list:
    """The winners' cup, a heart on it; then held high, shining."""
    k %= 2
    out = [(0, [[-46, 70], [-40, 14], [-16, -16], [-8, -44], [8, -44], [16, -16], [40, 14], [46, 70], [-46, 70]]), (0, [[-46, 58], [-78, 54], [-74, 20], [-38, 10]]), (0, [[46, 58], [78, 54], [74, 20], [38, 10]]), (2, _rect(32, 14, 0, -60)), (1, _hrt(0, 38, 0.25))]
    return out + ([(1, _ray(0, 40, d, a, a + 18)) for d, a in ((20, 88), (45, 70), (90, 48), (135, 70), (160, 88))] if k else [(2, [[-50, -84], [50, -84]])])


def _set(k: int = 0) -> list:
    """An old television: 0 the couple on it, 1 the picture shrinking to a line, 2 only a dot."""
    k %= 3
    out = [(0, [[-84, -56], [-90, 0], [-84, 56], [84, 56], [90, 0], [84, -56], [-84, -56]]), (0, [[-20, 56], [-50, 96]]), (0, [[20, 56], [50, 96]]), (0, [[-56, -56], [-66, -82]]), (0, [[56, -56], [66, -82]]), (2, [[70, 24], [76, 24]]), (2, [[70, 4], [76, 4]])]
    if k == 0:
        return out + [(r, [[x * 0.5 - 8, y * 0.5 + 2] for x, y in s]) for r, s in _couple(3)[:3]]
    return out + ([(1, [[-62, 0], [52, 0]]), (1, [[-40, 5], [30, 5]])] if k == 1 else [(1, _arc(-6, 0, 5, 5, 0, 360, 4))])


MINE = {"quiz_couple": (_couple, 4, {11: 130}, "two question marks at their podiums, nearer and nearer, until they are a heart", 3, {"love", "story"}),
        "quiz_asker": (_asker, 4, {11: 130}, "a question mark alone in a spotlight: waiting, hopeful, sad, leaning in", 2, {"story"}),
        "quiz_chairs": (_chairs, 2, {8: 160}, "two studio chairs under one lamp, sliding together", 2, {"love", "story"}),
        "spire_skyline": (_skyline, 2, {11: 120}, "a skyline and two searchlights", 3, {"travel"}),
        "cat_sofa": (_sofa, 2, {11: 110}, "a cat asleep on a sofa", 1, {"calm", "animal"}),
        "big_saloon": (_saloon, 2, {11: 150}, "a big saloon car, then its lights on", 3, {"travel"}),
        "giddy_mark": (_giddy, 2, {6: 170}, "a question mark winding itself into a coil", 4, {"playful"}),
        "prize_table": (_prizes, 2, {8: 160}, "three parcels on the prize table, then their lids off", 3, {"party"}),
        "wiped_tear": (_smile_tear, 2, {8: 160}, "a face with one tear, then a wide smile", 2, {"face"}),
        "host_cards": (_cards, 2, {11: 150}, "the quiz host's cards in a fan", 3, {"playful"}),
        "heart_bulb": (_bulb, 2, {8: 170}, "a light bulb, then lit with a heart in it", 3, {"love"}),
        "answer_card": (_answers, 2, {8: 165}, "a multiple-choice card; the heart gets the tick", 3, {"love", "playful"}),
        "rained_mark": (_rained, 2, {11: 150}, "a question mark in the rain, then an umbrella for two", 2, {"weather", "story"}),
        "empty_piggy": (_piggy, 2, {11: 150}, "a piggy bank shaken out: one coin, then a moth", 3, {"playful"}),
        "podium_slip": (_tumble, 2, {11: 170}, "a question mark slipping off its podium, then head over heels", 4, {"playful"}),
        "scent_bulb": (_scent, 2, {8: 165}, "a scent bottle with a squeeze bulb, puffing", 2, {"fashion"}),
        "quiz_padlock": (_padlock, 2, {8: 170}, "a padlock with a heart for a keyhole: shut, then open", 3, {"love"}),
        "bead_abacus": (_abacus, 2, {8: 165}, "an abacus, its beads sliding over", 2, {"playful"}),
        "old_banger": (_banger, 2, {11: 190}, "an old car on wobbly wheels, smoking", 3, {"travel", "playful"}),
        "conjuror_puff": (_conjuror, 2, {8: 175}, "a top hat, then a puff of smoke and nobody there", 4, {"playful"}),
        "plaster_heart": (_plaster, 2, {8: 165}, "a heart with a plaster on it, then two side by side", 3, {"love"}),
        "tandem_two": (_tandem, 2, {11: 150}, "a bicycle made for two", 3, {"travel", "love"}),
        "drive_wheel": (_wheel, 2, {11: 170}, "a steering wheel turning, the road in front of it", 3, {"travel"}),
        "heart_lens": (_lens, 2, {11: 150}, "a magnifying glass over a heart, and the question in it", 3, {"love"}),
        "flung_burger": (_burger, 2, {8: 175}, "a burger on a flipper, then tossed", 3, {"food", "playful"}),
        "dial_telephone": (_telephone, 2, {11: 180}, "an old telephone ringing, then off the hook", 3, {"playful"}),
        "heart_letter": (_post, 2, {8: 170}, "a letter sealed with a heart, then the answer to it", 3, {"love"}),
        "nightcap_moon": (_nightcap, 2, {11: 130}, "the moon asleep in a nightcap", 1, {"calm"}),
        "ticket_pair": (_tickets, 2, {8: 170}, "two tickets for tonight", 3, {"party"}),
        "doorway_dad": (_dad, 2, {11: 130}, "a father in the doorway, one eyebrow up", 3, {"face", "playful"}),
        "heart_polygraph": (_polygraph, 2, {11: 160}, "a lie detector whose line leaps into a heart", 3, {"love"}),
        "steam_ears": (_steaming, 2, {11: 210}, "a cross face with steam from its ears", 4, {"face"}),
        "jigsaw_pair": (_jigsaw, 2, {8: 170}, "two pieces of a jigsaw, then locked together", 3, {"love"}),
        "dream_cloud": (_dream, 2, {11: 130}, "a sleeper's dream: a star, then a heart", 1, {"calm"}),
        "dancing_jeans": (_jeans, 2, {8: 180}, "a pair of jeans, then dancing", 3, {"fashion", "playful"}),
        "nose_clown": (_clown, 2, {11: 170}, "a sad clown, then its grin", 3, {"face", "playful"}),
        "heart_slate": (_slate, 2, {8: 160}, "a blackboard: one and one make a heart", 3, {"love"}),
        "egg_chick": (_chick, 2, {8: 170}, "a chick just out of the egg, then its wings up", 3, {"animal", "playful"}),
        "stick_mask": (_mask, 2, {11: 170}, "a carnival mask on a stick, then lowered", 3, {"party", "face"}),
        "leaving_case": (_suitcase, 2, {11: 170}, "a suitcase packed in a hurry, then walking off", 3, {"travel"}),
        "deep_anchor": (_anchor, 2, {8: 160}, "an anchor with a heart for a ring, going down", 2, {"love"}),
        "banana_slip": (_banana, 2, {11: 190}, "a banana skin, then heels in the air", 4, {"playful"}),
        "flower_bunch": (_bunch, 2, {8: 170}, "a bunch of flowers, bigger the second time", 2, {"love"}),
        "cherry_slice": (_cake, 2, {8: 160}, "a slice of cake with a cherry, then a fork in it", 3, {"food"}),
        "hat_grin": (_grin, 2, {11: 170}, "a top hat, a bow tie and a grin", 3, {"party", "face"}),
        "open_tourer": (_limousine, 2, {11: 170}, "a long open car with two question marks in it", 4, {"travel", "love"}),
        "window_bus": (_bus, 2, {11: 170}, "a city bus with two question marks at the window", 3, {"travel", "love"}),
        "fortune_wheel": (_fortune, 2, {6: 200}, "the wheel of fortune", 5, {"party"}),
        "quiz_cup": (_cup, 2, {8: 185}, "the winners' cup, a heart on it", 4, {"party", "festive"}),
        "old_telly": (_set, 3, {11: 110}, "an old television with a heart on it, switched off to a dot", 1, {"story"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: neon numbers in Duplex, long words in Futural; the lightbox, and the title ------------------------------------------------

def neon(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, font: str = "Roman Duplex") -> list[list[int]]:
    """A word `width` either side of x, its letters taking the colours in turn; in Futural if Duplex's double line would be starved."""
    if not m.readable(text, font, budget):
        font = "Futural"
    glyphs = m.glyph_strokes(text, font, height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _bulbs(w: float, h: float, nx: int, ny: int, long: float = 26) -> list:
    """Little rays standing off a frame, like bulbs round a sign."""
    out = [[[w * (2 * i / (nx - 1) - 1) * 0.86, s * (h + 12)], [w * (2 * i / (nx - 1) - 1) * 0.86, s * (h + 12 + long)]] for s in (-1, 1) for i in range(nx)]
    return out + [[[s * (w + 12), h * (2 * j / (ny - 1) - 1) * 0.7], [s * (w + 12 + long), h * (2 * j / (ny - 1) - 1) * 0.7]] for s in (-1, 1) for j in range(ny)]


def _box_frame(name: str) -> tuple[list, list, tuple]:
    """What the number is lit up on: (strokes in the frame's colour, strokes in the third colour, where the number goes: x, y, height)."""
    if name == "a lightbox, bulbs all round":
        return [_rect(250, 170)], _bulbs(250, 170, 4, 2), (0, 0, 210)
    if name == "the floor, in a spotlight":
        return [[[-40, 330], [-270, -250]], [[40, 330], [270, -250]], _arc(0, -250, 270, 52, 0, 360, 12)], [[[-46, 335], [46, 335]]], (0, -60, 230)
    if name == "a television":
        return [[[-262, -160], [-282, 0], [-262, 160], [262, 160], [282, 0], [262, -160], [-262, -160]], [[-60, 160], [-150, 290]], [[60, 160], [150, 290]]], [[[-170, -160], [-200, -240]], [[170, -160], [200, -240]], [[222, 60], [240, 60]], [[222, 10], [240, 10]]], (-20, 0, 210)
    if name == "a speech bubble":
        return [[[-60, -170], [-200, -160], [-280, -80], [-280, 80], [-200, 170], [200, 170], [280, 80], [280, -80], [200, -160], [30, -170], [-90, -290], [-60, -170]]], [], (0, 0, 220)
    if name == "the stage, between curtains":
        side = [[[s * 320, 270], [s * 170, 270], [s * 190, 120], [s * 260, -20], [s * 230, -270], [s * 320, -270]] for s in (-1, 1)]
        return side, [[[-330, 300], [330, 300]], *[[[s * 275, 250], [s * 292, 0], [s * 275, -250]] for s in (-1, 1)]], (0, -10, 230)
    if name == "a ticket":
        return [[[-300, 150], [-300, 40], [-268, 0], [-300, -40], [-300, -150], [300, -150], [300, -40], [268, 0], [300, 40], [300, 150], [-300, 150]]], [[[190, y], [190, y - 34]] for y in (130, 60, -10, -80)], (-50, 0, 200)
    if name == "the studio clock":
        return [_arc(0, 0, 300, 300, 0, 360, 16)], [_ray(0, 0, d, 250, 286) for d in range(0, 360, 45)], (0, 0, 220)
    if name == "a burst":
        return [[[r * math.cos(math.pi * i / 9), 0.86 * r * math.sin(math.pi * i / 9)] for i, r in enumerate([325, 235] * 9 + [325])]], [], (0, 0, 200)
    if name == "a card on an easel":
        return [_rect(230, 150, 0, 50)], [[[-120, -100], [-200, -320]], [[120, -100], [200, -320]], [[-250, -112], [250, -112]], [[-30, 200], [-30, 230], [30, 230], [30, 200]]], (0, 50, 210)
    if name == "a podium, a question on top of it":
        return [[[-230, 40], [230, 40], [180, -310], [-180, -310], [-230, 40]]], [[[a * 1.5, 190 + b * 1.5] for a, b in HOOK], _arc(0, 74, 14, 14, 0, 360, 5)], (0, -130, 200)
    if name == "a diamond":
        return [[[0, 325], [-325, 0], [0, -325], [325, 0], [0, 325]]], [[[0, 270], [-270, 0], [0, -270], [270, 0], [0, 270]]], (0, 0, 180)
    if name == "the sea, going under":
        return [[[-330 + 66 * i, y + (26 if (i + j) % 2 else -12)] for i in range(11)] for j, y in enumerate((-90, -170))], [_arc(x, y, 14, 14, 0, 360, 5) for x, y in ((230, 60), (262, 130), (236, 200))], (0, 60, 220)
    if name == "a cloud":
        return [[[-200, -140], [-300, -70], [-290, 50], [-200, 90], [-150, 200], [-20, 220], [60, 260], [190, 220], [230, 130], [310, 70], [300, -60], [200, -140], [-200, -140]]], [_arc(-230, -210, 28, 20, 0, 360, 7), _arc(-290, -270, 16, 12, 0, 360, 5)], (0, 10, 200)
    if name == "a number plate":
        return [_rect(320, 130)], [_rect(300, 110), *[_arc(s * 270, 0, 9, 9, 0, 360, 4) for s in (-1, 1)]], (0, 0, 170)
    if name == "a bus stop":
        return [_arc(0, 90, 220, 220, 0, 360, 16)], [[[-10, -130], [-10, -335]], [[10, -130], [10, -335]], [[-90, -335], [90, -335]]], (0, 90, 190)
    if name == "a shop sign on two chains":
        return [_rect(260, 140, 0, -40)], [[[s * 200, 100], [s * 200, 330]] for s in (-1, 1)] + [[[-260, 330], [260, 330]]], (0, -40, 200)
    return [_rect(250, 165), _rect(280, 195)], _bulbs(280, 195, 7, 4, 60), (0, 0, 250)         # the last one: everything on


BOXES = ("a lightbox, bulbs all round", "the floor, in a spotlight", "a television", "a speech bubble", "the stage, between curtains", "a ticket", "the studio clock", "a burst",
         "a card on an easel", "a podium, a question on top of it", "a diamond", "a burst", "a lightbox, bulbs all round", "a cloud", "the floor, in a spotlight", "a shop sign on two chains",
         "the sea, going under", "a number plate", "a bus stop", "a television", "the lightbox, everything lit")


def the_box(q: int, room: int, colors: tuple) -> tuple[list[list[int]], dict, str]:
    """The motif: question number q lights up, somewhere else in the studio each time. colors: (number, frame, detail)."""
    name = BOXES[q - 1]
    frame, detail, (x, y, high) = _box_frame(name)
    around = _lines(frame, colors[1]) + _lines(detail, colors[2])
    digits = neon(str(q), (colors[0],), high, (62 if q < 10 else 128) * high / 210, max(20, room - len(around)), x, y)
    return around + digits, {11: (150, 170, 140, 185)[q % 4]}, name


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 6
    number = lambda c, h, w, y, x=0: neon("21", (c,), h, w, 44, x, y)
    rest = lambda c, h, w, y, used, x=0: neon("QUESTIONS", c, h, w, max(60, room - used), x, y, "Futural")
    if k == 0:          # the sign over the studio door
        frame = _lines([_rect(330, 230)], "blue") + _lines([[[s * 250, 215], [s * 170, 130], [s * 250, 45]] for s in (-1, 1)], "white")
        top = number("yellow", 180, 110, 110)
        return frame + top + rest(("white",), 120, 290, -110, len(frame) + len(top)), {11: 115}, "on the sign over the studio door"
    if k == 1:          # in the haze, between two sheets of light
        frame = m.sheets((-250, 270), "blue")
        top = number("white", 190, 116, 120)
        return frame + top + rest(("yellow",), 130, 300, -110, len(frame) + len(top)), {11: 125}, "between two sheets of light"
    if k == 2:          # on the host's card, in red
        frame = _lines([[[-300, 270], [250, 270], [320, 200], [320, -270], [-300, -270], [-300, 270]], [[250, 270], [250, 200], [320, 200]]], "red")
        top = number("yellow", 200, 120, 90)
        return frame + top + rest(("white",), 110, 262, -140, len(frame) + len(top)), {11: 120}, "on the host's card"
    if k == 3:          # under the arch of the stage
        frame = _lines([_arc(0, -60, 330, 330, 8, 172, 10)], "blue") + _lines([_ray(0, -60, d, 290, 322) for d in (40, 65, 90, 115, 140)], "white")
        top = number("yellow", 210, 126, 60)
        return frame + top + rest(("white", "yellow"), 120, 310, -170, len(frame) + len(top)), {11: 125}, "under the arch of the stage"
    if k == 4:          # the jackpot
        frame = _lines([_ray(0, 90, d, 210, 236) for d in (20, 50, 130, 160)], "cyan") + _lines([_ray(0, 90, d, 214, 240) for d in (75, 105)], "purple")
        top = neon("21", ("red", "yellow"), 250, 150, 44, 0, 90)
        return frame + top + rest(SIX, 130, 328, -170, len(frame) + len(top)), {11: 135}, "in every colour"
    frame = _lines([[[-320, -230], [320, -230]]], "blue")      # the last: small neon, a line under it
    top = number("yellow", 150, 90, 90)
    return frame + top + rest(("blue",), 110, 280, -110, len(frame) + len(top)), {11: 110}, "in small neon, the show over"


# --- the lists: the projector plays the drum loop itself --------------------------------------------------------------------------------

KICKS = (0, 2.33, 3.85)                        # beats into the one-bar loop
CLAPS = (1, 3)
HATS = (0.5, 1.5, 2, 3.5)                      # the off-beats that are played, and the hat on beat 3
HITS = tuple(sorted((*KICKS, *CLAPS, *HATS)))


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum loop), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, beat: float, beats: float) -> list[Scene]:
    """The drum loop from `beat` of a bar: `clap(i)` on every clap, `kick(i)` on every other hit."""
    hits = sorted({round((h - beat) % 4 + 4 * r, 2) for h in HITS for r in (0, 1) if (h - beat) % 4 + 4 * r < beats - 0.12})
    if not hits or hits[0] > 0.1:
        hits = [0, *hits]
    hits[0] = 0
    return struck(tuple(hits), [clap(i) if any(abs((h + beat) % 4 - c) < 0.05 for c in CLAPS) else kick(i) for i, h in enumerate(hits)], beats)


def buzzers(a, b, k):
    """Buzzers: a ring thrown out from the middle on every hit, a saw blade on the clap."""
    return (lambda i: m.spec((m.RING, m.DASH_RING, m.RING, m.WAVY_RING)[(i + k) % 4], "arcs", color=a, size=(0, 120, 50, 170)[i % 4], hmove=(238, 0, 226)[i % 3], vmove=(0, 236)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=210)


def lamps(a, b, k):
    """The lamps on their rail: fans swinging over the floor, a full star on the clap."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=a, rotate=(240, 168)[i % 2], hmove=(242, 0)[i % 2], zoom=(0, 200)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def marquee(a, b, k):
    """The bulbs round a marquee: bars and rails running, a box snapping shut on the clap."""
    return (lambda i: m.spec((m.BARS, m.RAILS, m.BARS, m.SIDES)[(i + k) % 4], color=(a, b)[i % 3 == 2], hmove=(246, 0)[i % 2], vmove=(0, 246)[i % 2], rotate=(64, 32)[i // 2 % 2])), lambda i: m.spec(m.BOX, color=b, rotate=236, zoom=215)


def big_wheel(a, b, k):
    """The wheel of fortune at full speed, a new wheel a hit."""
    return (lambda i: m.spec((m.IRIS, m.SUN, m.SWIRL)[(i + k) % 3], "arcs", color=a, rotate=(250, 172)[i % 2], hmove=(0, 230)[i % 2], size=(0, 40)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=205)


def curtains(a, b, k):
    """The curtains thrown open and shut."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.VLINE)[(i + k) % 3], color=a, size=(0, 110, 30)[i % 3], hmove=(248, 238)[i % 2], wave=(0, 190)[i % 2])), lambda i: m.spec(m.HOURGLASS, color=b, rotate=240, zoom=200)


def second_hand(a, b, k):
    """The studio clock: one hand, a jump round on every hit; on the clap the whole face."""
    return (lambda i: m.spec((m.LINE, m.CROSS)[(i + k) % 2], color=a, rotate=(64 - 11 * i - 7 * k) % 65, hmove=(236, 0)[i % 2], vmove=(0, 236)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=(238, 176)[k % 2], zoom=212)


def doubts(a, b, k):
    """Curls, like the tops of question marks, tumbling; the clap straightens them out."""
    return (lambda i: m.spec((m.SPIRAL, m.ARCH, m.SWIRL)[(i + k) % 3], "arcs", color=a, rotate=(248, 174)[i % 2], vmove=(0, 234)[i % 2], hmove=(234, 0)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=250, zoom=205)


def three_doors(a, b, k):
    """Three doors: frames rushing up one after another; the clap opens one."""
    return (lambda i: m.spec((m.BOX, m.DIAMOND, m.OCTAGON)[(i + k) % 3], color=(a, b)[i % 3 == 1], size=(190, 100, 0)[i % 3], rotate=(226, 162)[i % 2], hmove=(230, 0)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=248)


def staircase(a, b, k):
    """The showgirls' staircase: steps and zigzags running sideways, a fan on the clap."""
    return (lambda i: m.spec((m.STAIRS, m.ZIGZAG, m.VEE)[(i + k) % 3], color=(a, b)[i % 2], hmove=(250, 242)[i % 2], rotate=(64, 0, 40)[i % 3])), lambda i: m.spec(m.FAN5, color=b, rotate=246, zoom=200)


def applause(a, b, k):
    """Applause: stars of every size, everywhere."""
    return (lambda i: m.spec((m.STAR5, m.STAR8, m.STAR7, m.STAR4)[(i + k) % 4], color=(a, b)[i % 2], size=(120, 0, 70, 20)[i % 4], rotate=(250, 170)[i % 2], hmove=(0, 236)[i % 2], vmove=(236, 0)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248)


def two_spots(a, b, k):
    """Two beams that open, cross and close again, one in each colour."""
    return (lambda i: m.spec((m.VEE, m.X, m.HOURGLASS)[(i + k) % 3], color=(a, b)[i % 2], rotate=(20, 52, 8, 40)[i % 4], hmove=(246, 224)[i % 2], vflip=(0, 205)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=248, zoom=205)


def streamers(a, b, k):
    """Streamers and petals, let go on every hit."""
    return (lambda i: m.spec((m.PETALS, m.BLOOM, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(246, 168)[i % 2], hmove=(0, 226)[i % 2], size=(0, 60)[i % 2])), lambda i: m.spec(m.BLADES, color=b, rotate=250, zoom=200)


LISTS = {f.__name__: f for f in (buzzers, lamps, marquee, big_wheel, curtains, second_hand, doubts, three_doors, staircase, applause, two_spots, streamers)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 285, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles, self.count, self.rainbow, self.swing = table, [], 0, 0, False, False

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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.72):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, frame: str = "", size: float = 290):
        """A picture on its line; the word WORDS allows from that line stands under it when the page is there.
        With `swing` on, a picture that would only bend also turns about its upright axis, like a sign on a chain."""
        said = self.said(line)
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if self.swing and not {6, 7, 8} & motion_.keys():
            motion_ = {**motion_, 8: (178, 170)[k % 2]}
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 112, **how)
            low = neon(said, (colors[1],), 130, min(300, 56 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -210)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 130}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def ask(self, n: float, beat: float, colors: tuple = ("yellow", "blue", "white")):
        """The motif: the next question is counted."""
        self.count += 1
        line = ASKED[self.count - 1]
        points, motion_, how = the_box(self.count, self.room(bar(n, beat)), colors)
        self.pic(n, beat, f"Question {self.count}, on {how}", points, motion_, line, f"box:{self.count}", str(self.count), least=0.8)

    def title(self, n: float, beat: float, line: int | None = None):
        """The title, printed another way."""
        points, motion_, how = the_title(self.titles, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def credit(self, n: float, beat: float, name: str, colors: tuple, how: str, strokes: list):
        """An artist's name on something from the studio."""
        around = _lines(strokes, colors[1])
        self.pic(n, beat, f"Credit: {name} {how}", around + neon(name, (colors[0],), 170, 286, min(118, self.room(bar(n, beat)) - len(around))), {11: 115}, None, "credit", name)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at - GAP:.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0):
        """One of LISTS, on the drums."""
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: int, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def spots(self, n: float, beat: float, left: float, right: float, what: str, motion_: dict, line: int | None = None):
        """Haze: the two spotlights, blue from the left and gold from the right, on the floor at `left` and `right`."""
        points = []
        for lamp, x, color in ((-250, left, "blue"), (250, right, "yellow")):
            points += _lines([[[lamp, 330], [x - 74, -270]], [[lamp, 330], [x + 74, -270]], _arc(x, -270, 74, 22, 0, 360, 8)], color)
        self.pic(n, beat, f"Haze: {what}", points, motion_, line, "haze:own_spots")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def hit(self, n: int, specs: list[tuple], what: str, beats: float = 2, dark: bool = True):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drums."""
        scenes = struck((0, .5, 1, 1.5)[:len(specs)], specs, beats)
        cue = show.program(bar(n), what, scenes)
        if dark:
            self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop" if dark else "lights")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, B, Y = m.WHITE, m.RED, m.BLUE, m.GOLD


def _count_in(s: Score) -> None:
    """Five taps: five lamps clunk on in the dark, one a tap."""
    s.dark(-1.6, "dark")
    lit = [m.spec(p, color=c, rotate=r, size=z) for p, c, r, z in ((m.VLINE, B, 64, 0), (m.CROSS, B, 64, 0), (m.STAR8, W, 64, 90), (m.FAN5, B, 64, 0), (m.STAR12, W, 210, 0))]
    steps = []
    for on, a, b in zip(lit, TAPS, (*TAPS[1:], BAR0)):
        gap = round(10 * (b - TAPS[0])) - round(10 * (a - TAPS[0]))
        steps += [(on, max(1, gap - 2))] + ([(m.OFF, min(2, gap - 1))] if gap > 1 else [])
    steps[-1] = (lit[-1], steps[-1][1] + 1)       # held past the bar line, or the list would start over just before it
    scenes = [Scene(g, p, n / 10, dict(ch)) for (g, p, ch), n in steps]
    scenes = scenes[-1:] + scenes[:-1]            # a list starts at its second step
    s._add(show.program(TAPS[0], "Five taps: five studio lamps clunk on", scenes), scenes=scenes, look="taps")


def _on_air(s: Score) -> None:
    """Bars 0-3: the lights, the city, the title, the host."""
    s.hit(0, [m.spec(m.STAR12, color=W, rotate=236), m.spec(m.FAN5, color=B, rotate=230, hmove=236), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.WEDGES, color=B, rotate=226, zoom=205)], "The studio lights come up", 2.2, dark=False)
    s.icon(0, 2.2, "spire_skyline", 0, STUDIO, "The skyline outside", 0, {11: 125})
    s.icon(1, 0.2, "spire_skyline", 1, STUDIO, "The searchlights swing", 0, {11: 150})
    s.title(1, 2.5, 1)
    s.credit(2, 2.2, MAKER, ("yellow", "blue"), "on the host's desk", [[[-330, 150], [330, 150], [290, -190], [-290, -190], [-330, 150]]])
    s.beams(3, 2.2, "applause", B, W, 3)


def _sung(s: Score) -> None:
    """Bars 4-11: the sung opening, a thing for every line. Blue, and gold creeping in."""
    cool = ("blue", "white", "white")
    s.icon(4, 1.5, "cat_sofa", 0, cool, "A cat asleep on the studio sofa", 4, {11: 115})
    s.logo(4, 3.5, "knot_viewfinder", ("white", "blue"), {8: 160})
    s.icon(5, 1.4, "big_saloon", 0, ("blue", "white", "white"), "A big saloon car", 5, {11: 150})
    s.icon(5, 3.1, "big_saloon", 1, ("blue", "yellow", "white"), "Its lights come on", 5, {11: 185})
    s.icon(6, 1.0, "giddy_mark", 0, ("blue", "white"), "A question mark goes giddy", 6, {6: 170})
    s.icon(6, 2.7, "giddy_mark", 1, ("blue", "white"), "Round and round", 6, {6: 180})
    s.icon(7, 0.7, "quiz_asker", 1, ("blue", "white", "yellow"), "The asker, on its toes, in its spotlight", 7, {11: 140})
    s.icon(7, 2.6, "quiz_chairs", 1, STUDIO, "Two chairs slide together", 7, {8: 160})
    s.icon(8, 0.6, "prize_table", 0, STUDIO, "The prize table", 8, {8: 160})
    s.icon(8, 2.4, "prize_table", 1, STUDIO, "The lids come off", 8, {8: 172})
    s.icon(9, 0.7, "wiped_tear", 1, STUDIO, "A wide smile", 9, {8: 165})
    s.icon(9, 2.8, "wiped_tear", 0, ("blue", "white", "yellow"), "One tear", None, {11: 150})
    s.icon(10, 1.0, "host_cards", 0, ("blue", "yellow", "white"), "The host's cards", 10, {11: 150})
    s.icon(10, 2.9, "host_cards", 1, ("blue", "yellow", "white"), "The cards fan out", None, {8: 170})
    s.icon(11, 0.8, "heart_bulb", 1, STUDIO, "The bulb lights: a heart in it", 11, {8: 170})


def _hook_one(s: Score) -> None:
    """Bars 12-19: the drums get their lists; the card, the rain, the podiums far apart."""
    s.hit(12, [m.spec(m.STAR12, color=Y, rotate=242), m.spec(m.RING, "arcs", color=B, size=50, hmove=232), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.WEDGES, color=B, rotate=236, zoom=205)], "DROP: the show begins")
    s.icon(12, 2, "answer_card", 0, STUDIO, "The answer card: a cross, a square, a heart", 12, {8: 170}, "posts")
    s.beams(13, 0, "buzzers", B, Y, 4.2, 0)
    s.icon(14, 0.2, "rained_mark", 0, STUDIO, "Rain on the asker", 13, {11: 170})
    s.beams(14, 2, "lamps", Y, B, 2.2, 0)
    s.icon(15, 0.2, "quiz_couple", 0, STUDIO, "Two podiums, far apart", 14, {11: 160}, "posts")
    s.beams(15, 2, "marquee", B, W, 2.5, 0)
    s.icon(16, 0.6, "answer_card", 1, STUDIO, "The heart gets the tick", 15, {8: 176}, "posts")
    s.beams(16, 2.4, "big_wheel", B, Y, 2.2, 0)
    s.logo(17, 0.6, "knot_badge", ("white", "blue"), {8: 185})
    s.beams(17, 2.4, "doubts", B, W, 1.9, 0)
    s.icon(18, 0.3, "empty_piggy", 0, STUDIO, "A piggy bank's last coin", 16, {11: 170}, "corners")
    s.icon(18, 2.1, "empty_piggy", 1, STUDIO, "Nothing left but a moth", 16, {8: 180})
    s.icon(19, 0.2, "quiz_asker", 3, ("blue", "yellow", "white"), "The asker leans in", 17, {11: 160}, "posts")


def _first_round(s: Score) -> None:
    """Bars 20-35: a thing for every line and a number for every question, 1 to 9."""
    s.swing = True
    s.hit(20, [m.spec(m.STAR8, color=W, rotate=240), m.spec(m.X, color=B, rotate=232, zoom=200), m.spec(m.STAR12, color=Y, rotate=246)], "DROP: round one", 1.6)
    s.icon(20, 1.7, "podium_slip", 1, STUDIO, "The asker falls off its podium", 18, {11: 190})
    s.ask(20, 3.4)
    s.icon(21, 1.2, "scent_bulb", 1, STUDIO, "A puff of scent", 19, {8: 172})
    s.ask(21, 3.0, ("white", "yellow", "blue"))
    s.icon(22, 0.6, "quiz_padlock", 0, STUDIO, "A padlock", 20, {8: 175})
    s.builtin(22, 2.2)
    s.icon(23, 1.8, "bead_abacus", 1, STUDIO, "An abacus, its beads flying over", 21, {8: 172})
    s.ask(23, 3.5, ("yellow", "blue", "white"))
    s.icon(24, 1.1, "old_banger", 0, STUDIO, "An old banger", 22, {11: 200})
    s.icon(24, 2.8, "old_banger", 1, STUDIO, "Its bumper drops off", 22, {11: 215})
    s.icon(25, 0.5, "conjuror_puff", 1, STUDIO, "A puff of smoke, and nobody there", 23, {8: 182})
    s.ask(25, 2.3, ("white", "blue", "yellow"))
    s.icon(26, 0.2, "plaster_heart", 0, ("yellow", "white", "blue"), "A heart with a plaster on", 24, {8: 175})
    s.icon(26, 1.8, "plaster_heart", 1, STUDIO, "Another one beside it", 24, {11: 185})
    s.ask(26, 3.6, ("yellow", "blue", "white"))
    s.icon(27, 1.6, "tandem_two", 0, STUDIO, "A bicycle made for two", 25, {11: 170})
    s.ask(27, 3.4, ("white", "yellow", "blue"))
    s.beams(28, 1.2, "second_hand", B, Y, 1.7, 0)
    s.icon(28, 2.9, "drive_wheel", 0, STUDIO, "A steering wheel, the road ahead", 26, {11: 195})
    s.icon(29, 0.6, "heart_lens", 0, STUDIO, "A magnifying glass", 27, {8: 175})
    s.icon(29, 2.2, "heart_lens", 1, STUDIO, "In the heart, another question", 27, {11: 185})
    s.icon(30, 0.4, "flung_burger", 0, STUDIO, "A burger on a flipper", 28, {8: 176})
    s.icon(30, 2.1, "flung_burger", 1, STUDIO, "Up it goes", 28, {8: 186})
    s.icon(31, 0.7, "dial_telephone", 0, STUDIO, "The telephone rings", 29, {11: 205})
    s.ask(31, 2.6, ("yellow", "blue", "white"))
    s.beams(32, 0.4, "curtains", B, Y, 2, 0)
    s.ask(32, 2.5, ("white", "blue", "yellow"))
    s.icon(33, 0.4, "heart_letter", 0, STUDIO, "A letter sealed with a heart", 31, {8: 176})
    s.icon(33, 2.0, "heart_letter", 1, STUDIO, "And the answer to it", 31, {8: 180})
    s.ask(33, 3.8, ("yellow", "blue", "white"))
    s.icon(34, 1.8, "nightcap_moon", 0, STUDIO, "The moon in its nightcap", 32, {11: 150})
    s.icon(35, 0.0, "ticket_pair", 0, STUDIO, "Two tickets", 33, {8: 175})
    s.icon(35, 1.8, "ticket_pair", 1, STUDIO, "Torn off, and away", 33, {8: 184})


def _looking(s: Score) -> None:
    """Bars 36-43, haze: two spotlights look for each other all round the room. The title once, as the hook comes to its question."""
    s.swing = False
    s.spots(36, 0.4, -250, 250, "two spotlights, as far apart as they will go", {8: 150}, 34)
    s.haze(36, 2.4, "searchlights", ("blue", "yellow"), "they start to look for each other", 34)
    s.haze(37, 0.4, "beam_sweep", ("white", "blue"), "one long beam across the seats")
    s.haze(37, 2.6, "fan_swing", ("blue", "white"), "a fan opens over the audience", 35)
    s.haze(38, 0.6, "tunnel", ("blue", "yellow"), "a tunnel, somebody at the far end", 35)
    s.haze(38, 2.4, "scanning_wall", ("yellow",), "a wall of light goes past")
    s.title(39, 0.8, 36)
    s.haze(39, 3.4, "laser_harp", ("blue", "white"), "a harp of beams, touched", 37)
    s.haze(40, 1.2, "double_helix", ("blue", "yellow"), "two strands winding round each other", 37)
    s.haze(40, 3.2, "scissor_planes", ("white", "blue"), "blades of light, opening")
    s.haze(41, 1.2, "corkscrew", ("yellow", "blue"), "round and round the room")
    s.haze(41, 3.2, "three_planes", ("blue", "white"), "three sheets, tilting", 38)
    s.spots(42, 1.0, 150, -150, "the two spotlights cross, and miss", {8: 165}, 38)
    s.haze(42, 2.8, "sunburst_breathe", ("yellow", "white"), "every lamp in the house")
    s.spots(43, 0.6, 0, 0, "both on the same spot, and nobody in it", {11: 130}, 39)


def _hot_seat(s: Score) -> None:
    """Bars 44-59: round two. Red and gold; 10 to 17."""
    hot, cool = SEAT, ("white", "red", "yellow")
    s.swing = True
    s.hit(44, [m.spec(m.STAR12, color=R, rotate=244), m.spec(m.HOURGLASS, color=Y, rotate=232, zoom=200), m.spec(m.STAR8, color=W, rotate=248)], "DROP: round two, the hot seat", 1.6)
    s.icon(44, 1.7, "doorway_dad", 0, ("white", "yellow", "red"), "Somebody's father at the door", 40, {11: 150})
    s.ask(44, 3.4, ("yellow", "red", "white"))
    s.icon(45, 1.0, "heart_polygraph", 1, ("white", "red", "yellow"), "The lie detector draws a heart", 41, {11: 180})
    s.ask(45, 2.8, ("white", "red", "yellow"))
    s.icon(46, 0.4, "steam_ears", 1, ("red", "yellow", "white"), "Steam from its ears", 42, {11: 220})
    s.title(46, 2.6, 42)
    s.ask(47, 0.6, ("yellow", "red", "white"))
    s.icon(47, 2.2, "jigsaw_pair", 1, ("red", "yellow", "white"), "Two pieces lock together", 43, {8: 176})
    s.ask(48, 0.1, ("yellow", "red", "white"))
    s.icon(48, 2.1, "dream_cloud", 1, ("red", "yellow", "white"), "A dream with a heart in it", 44, {11: 150})
    s.ask(48, 3.9, ("yellow", "white", "red"))
    s.icon(49, 1.8, "dancing_jeans", 0, cool, "A pair of jeans", 45, {8: 176})
    s.icon(49, 3.4, "dancing_jeans", 1, cool, "The jeans dance", 45, {8: 188})
    s.icon(50, 0.9, "nose_clown", 0, hot, "A sad clown", 46, {11: 170})
    s.icon(50, 2.5, "nose_clown", 1, hot, "The clown grins", 46, {8: 178})
    s.ask(51, 0.2, ("white", "yellow", "red"))
    s.icon(51, 1.9, "heart_slate", 1, ("yellow", "red", "white"), "One and one make a heart", 47, {8: 172})
    s.beams(51, 3.6, "three_doors", R, W, 1.2, 0)
    s.icon(52, 0.8, "egg_chick", 0, hot, "A chick, just out of the egg", 48, {8: 172})
    s.icon(52, 2.4, "egg_chick", 1, hot, "It looks round, flapping", 48, {11: 210})
    s.icon(53, 0.2, "stick_mask", 0, ("red", "yellow", "white"), "A carnival mask", 49, {11: 180})
    s.icon(53, 2.0, "stick_mask", 1, ("yellow", "red", "white"), "Behind it, the asker, whistling", 49, {11: 190})
    s.icon(53, 3.7, "leaving_case", 0, hot, "A suitcase", 50, {8: 170})
    s.icon(54, 1.2, "leaving_case", 1, hot, "It walks off", 50, {11: 205})
    s.ask(54, 2.8, ("white", "red", "yellow"))
    s.icon(55, 0.5, "deep_anchor", 1, ("white", "red", "yellow"), "An anchor, a long way down", 51, {8: 165})
    s.ask(55, 2.3, ("yellow", "white", "red"))
    s.icon(56, 0.2, "banana_slip", 0, ("red", "yellow", "white"), "A banana skin", 52, {8: 176})
    s.icon(56, 1.7, "banana_slip", 1, ("red", "yellow", "white"), "Heels in the air", 52, {11: 215})
    s.beams(56, 3.5, "staircase", R, Y, 1.7, 0)
    s.icon(57, 1.2, "flower_bunch", 0, ("red", "yellow", "white"), "A bunch of flowers", 53, {8: 172})
    s.icon(57, 2.8, "flower_bunch", 1, ("red", "yellow", "white"), "A bigger bunch", 53, {8: 184})
    s.beams(58, 0.6, "curtains", R, Y, 1.9, 1)
    s.icon(58, 2.5, "cherry_slice", 0, ("yellow", "red", "white"), "A slice of cake, a cherry on it", 54, {8: 172})
    s.icon(59, 0.6, "hat_grin", 1, ("white", "red", "yellow"), "A hat, a bow tie and a grin", 55, {11: 185})


def _hook_three(s: Score) -> None:
    """Bars 60-67: the hook again, but now everything in it is answered."""
    s.swing = False
    s.hit(60, [m.spec(m.STAR12, color=Y, rotate=248), m.spec(m.SUN, "arcs", color=B, rotate=240), m.spec(m.STAR8, color=W, rotate=250), m.spec(m.SAW_RING, "arcs", color=Y, rotate=246, zoom=205)], "DROP: the hook comes home")
    s.icon(60, 2, "answer_card", 1, GILT, "The heart is ticked again, in gold", 56, {8: 182}, "posts")
    s.beams(61, 0, "applause", Y, B, 2, 1)
    s.logo(61, 2, "knot_hexagon", ("white", "yellow"), {8: 188})
    s.icon(62, 0.2, "rained_mark", 1, STUDIO, "The other one has brought an umbrella", 57, {11: 185})
    s.beams(62, 2, "two_spots", B, Y, 2.2, 0)
    s.icon(63, 0.2, "quiz_couple", 1, STUDIO, "The podiums are side by side", 58, {11: 185}, "posts")
    s.beams(63, 2, "big_wheel", Y, W, 2.5, 1)
    s.icon(64, 0.6, "quiz_padlock", 1, STUDIO, "The padlock springs open", 59, {8: 182}, "corners")
    s.builtin(64, 2.3)
    s.icon(66, 0.3, "quiz_chairs", 1, ("blue", "yellow", "white"), "Two chairs, one lamp", 60, {8: 178}, "corners")
    s.haze(66, 2.2, "triangle_corridor", ("yellow", "blue"), "a corridor of light, turning")
    s.icon(67, 0.2, "quiz_couple", 2, STUDIO, "Nose to nose", 61, {11: 190}, "posts")
    s.beams(67, 2, "lamps", B, Y, 2.4, 1)


def _last_four(s: Score) -> None:
    """Bars 68-75: two rides, twice: 18 to 21, and the last number on its own word."""
    s.swing = True
    s.icon(68, 0.4, "open_tourer", 0, STUDIO, "A long open car, both of them in it", 62, {11: 180})
    s.ask(68, 2.3)
    s.icon(69, 0.3, "window_bus", 0, STUDIO, "A bus, both of them at the window", 62, {11: 180})
    s.ask(69, 2.0, ("yellow", "blue", "white"))
    s.title(70, 0.3, 63)
    s.icon(70, 3.3, "quiz_couple", 2, STUDIO, "Nose to nose, all about the two of them", 63, {11: 175}, "posts")
    s.beams(71, 1.2, "second_hand", Y, B, 3.2, 1)
    s.icon(72, 0.4, "open_tourer", 1, GILT, "The car again, a scarf flying", 64, {11: 205})
    s.ask(72, 2.3, ("white", "yellow", "blue"))
    s.icon(73, 0.3, "window_bus", 1, STUDIO, "The bus again, a deck higher", 64, {11: 200})
    s.ask(73, SUNG, ("yellow", "blue", "white"))
    s.beams(74, 1.2, "buzzers", Y, W, 2, 2)
    s.icon(74, 3.4, "quiz_couple", 2, STUDIO, "Almost touching", 65, {11: 200}, "posts")
    s.rise(75, 1.1, 1.4, lambda i: m.spec((m.VEE, m.STAR8, m.STAR12)[min(2, i)], color=(B, Y, W)[i % 3], rotate=(64, 240, 246)[min(2, i)], zoom=215), "RISER: a drum roll of light")


def _jackpot(s: Score) -> None:
    """Bars 76-79: the peak and the only rainbow."""
    s.rainbow, s.swing, six = True, False, m.RAINBOW
    s.hit(76, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[2], rotate=242), m.spec(m.WEDGES, color=six[1], rotate=240, zoom=205), m.spec(m.SUN, "arcs", color=six[5], rotate=250)], "DROP: JACKPOT, every colour at once")
    s.icon(76, 2, "quiz_couple", 3, SIX, "They touch: it was a heart all along", None, {8: 190}, "rays")
    s.beams(77, 0, "applause", W, W, 2, 2)
    s.icon(77, 2, "fortune_wheel", 1, SIX, "The wheel of fortune", None, {6: 215}, "corners")
    s.beams(78, 0, "streamers", W, W, 2, 1)
    s.logo(78, 2, "knot_rainbow", SIX, {8: 200})
    s.titles = 4
    s.title(79, 0.3)
    s.beams(79, 2.4, "big_wheel", W, W, 1.6, 2)
    s.rainbow = False


def _good_night(s: Score) -> None:
    """Bars 80-85: the cup, the names, the title, and the television switched off."""
    s.icon(80, 0.2, "quiz_cup", 1, GILT, "The winners' cup", None, {8: 178})
    s.credit(80, 2, MAKER, ("yellow", "blue"), "on the credits", [_rect(334, 150)])
    s.credit(81, 2.2, GUEST, ("white", "blue"), "on the credits", [_rect(334, 150)])
    s.spots(82, 2.4, 40, -40, "the two spotlights, together at last", {8: 150})
    s.title(83, 1)
    s.icon(83, 3.4, "old_telly", 0, ("blue", "yellow", "white"), "All of it on an old television", None, {11: 115})
    s.icon(84, 1.4, "old_telly", 1, ("blue", "yellow", "white"), "Switched off", None, {11: 110})
    s.icon(84, 2.8, "old_telly", 2, ("blue", "yellow", "white"), "The dot goes out", None, {11: 110})
    s.dark(bar(END), "dark")


PARTS = (_count_in, _on_air, _sung, _hook_one, _first_round, _looking, _hot_seat, _hook_three, _last_four, _jackpot, _good_night)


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
        print(slot_report(page, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
