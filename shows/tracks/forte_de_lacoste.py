"""Forte Forte de Lacoste, DJ Jeeh FDC and friends: a crocodile comes up out of the water and takes over the baile.

    .venv/bin/python -m shows.tracks.forte_de_lacoste             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.forte_de_lacoste --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.forte_de_lacoste --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.forte_de_lacoste --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/forte-de-lacoste.mp3, 182.769 s decoded, the row's own length)
  Tempo    A comb over the voice band and the hats fits 130.00-130.01 BPM. (An open search says 162.5: it is counting the drum's lopsided gaps.)
  Bar one  0.008 s, so bar n starts at 0.008 + 1.84615 n. Proof: one enormous low boom, 0.55 s long, falls on the first beat of every fourth bar
           from bar 16 to 44 and again from bar 50 to 90, each within a hundredth or two of the line; the guitar's first pluck is on bar 0.
  Drums    Not four on the floor. One bar, over and over, read by taking the median of the bars laid on top of each other: a soft bass note on
           beats 0 and 2, a hard crack on .625, 1.375 and 3 (a small echo of the second at 1.625). The cracks are the SNAPS here.
  Holes    No cracks in bars 0-15 (guitar, then an old love song sampled in 8-14), 35, 44-49, 66-69 and from 90 on. So the drops are 16, 36
           (the hook), 50, 70 and 82. The loudest bars are 86-89, when the rapping has stopped and the tune comes back over the drums.
  Voice    Read off spectrograms with the page's own timings drawn on them: those run 0.1-0.4 s early, and nearly every rapped line really starts
           on beat 1. The word for the bite is held on the bar lines 40, 42 and 44; the letter is sung on every other beat from 44.2 to 47.2, and on
           every bar line from 91. Less certain (a quarter to half a beat): 8-14, where the sample blurs, and a word inside a rapped line.

  bars     what is heard                      what is seen
  0-7      a guitar; three shouted names      WATER, blue: two eyes, then a snout; a loudspeaker for each DJ, stacked one, two, three
  8-15     the love song                      HAZE ONLY, blue and white: pavement waves, lone beams that answer each other. RISER
  16-35    verse 1                            DROP 1. GREEN AND GOLD: the weekend, a bow and a bell, a racket, cats on a roof, a quad, a contract, the maze
  36-43    the hook                           DROP 2. Open palms; the jaws make the letter; he charges; three bites, each on its word
  44-47    the letter, alone, dying away      seven letters L made of seven things, smaller and bluer
  48-49    a shout, a voice alone             the roar; the barber's pole
  50-65    verse 2                            DROP 3. A trainer, a key, a car with its roof down, a paper plane, Mars, a lizard (built-in), a deck chair
  66-69    go, go, stand still: no drums      a traffic light. RISER
  70-81    the drums again                    DROP 4. The light, the crew, the tower, the city (built-in), a collar and our knot for its tag, and who is walking whom. RISER
  82-89    no rap, everything playing         PEAK, THE ONLY RAINBOW: the crocodile dances, the tower turns, the three names again, fireworks
  90-98    the letter in an empty street      the jaws once more, the two MCs, the whole title, the eyes go under

THE MOTIF is a pair of jaws. Shut in the water, ajar in the verse, at a right angle in the hook, where they ARE the letter the song asks for,
  then shut with a bang on the word for biting. The beam list `snap` does the same with light, on the cracks. The song asks for that letter
  as a hand sign: there is no hand sign here, only jaws, boxes, beams, a kite's tail, a wall. Hands are open palms.
THE LEAD is a cartoon: he stands on two legs, in a yellow cap, tail along the ground, with one gold tooth. Never on all fours, never on
  a shirt: the mark on the shirt is our own knot. The brand's name appears once, inside the song's title on the last card.
COLOUR: blue is water and night, green the crocodile, yellow the gold and the lamps, white the crack. Red only for the light and Mars.
TYPE: Futural, in stacked blocks like the boxes. Its frames only ever bend. WORDS: hardly any, it is not in English: the title, the names,
  and two plain words the page lends at runtime by digest. Pictures and times are the same without the page.
Lines about flirting, war or informers get gates, fireworks over the hill, a phone. No size pulse anywhere.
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

TITLE = "Forte Forte de Lacoste - Pra Começar o Final de Semana"
ARTIST = "DJ Jeeh FDC, MC LCKaiique, MC Celo BK, DJ Menezes, DJ Arana"
AUDIO = "music/forte-de-lacoste.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "forte-de-lacoste-lyrics.txt"
DURATION = 182.769

BPM = 130.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.008
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.92                               # at least this long in the dark before a drop: two beats
G = m.Grid(BPM)

SECTIONS = ((-1, "water"), (8, "the love song: haze"), (16, "drop 1: verse 1"), (36, "drop 2: the hook"), (44, "seven letters"), (48, "a voice alone"),
            (50, "drop 3: verse 2"), (66, "stop and go"), (70, "drop 4: the crew"), (82, "PEAK: rainbow"), (90, "empty street"))
DROPS = (16, 36, 50, 70, 82)
PEAK, CALM = 82, 90                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("forte-de-lacoste")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(61, 1.2): ("prog:animation_a:22", 5), (76, 3.0): ("prog:animation_b:1", 5)}       # (bar, beat): (a lizard / a city going by, beats)
NAMES = (("DJ JEEH", "FDC"), ("DJ", "MENEZES"), ("DJ", "ARANA"))
MCS = (("MC", "LCKAIIQUE"), ("MC", "CELO BK"))
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
JACA, NIGHT, GOLDEN, POOL = ("green", "white", "yellow"), ("blue", "white", "cyan"), ("yellow", "white", "green"), ("cyan", "white", "yellow")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 2: the hook' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((2, 0.45), (4, 1.0), (6, 1.0),
          (8, 0.8), (9, 1.0), (12, 0.9), (13, 1.0),
          (15, 0.55), (16, 1.5), (17, 1.0), (18, 0.6), (19, 1.0), (20, 0.6), (21, 1.0), (22, 0.6),
          (23, 1.0), (24, 1.3), (25, 1.0), (26, 0.6), (27, 0.9), (28, 0.8), (29, 0.9), (30, 2.05), (31, 0.9), (32, 0.9), (33, 0.8), (34, 2.05),
          (36, 0.4), (38, 1.0), (40, 1.0), (42, 1.0), (44, 1.0), (45, 1.0), (46, 1.0),
          (48, 0.4), (48, 2.0), (49, 0.1), (50, 0.9), (52, 1.0), (53, 0.9), (54, 0.6), (55, 0.9), (56, 1.0), (57, 1.0), (58, 1.0),
          (60, 0.4), (62, 0.5), (63, 0.4), (64, 2.0), (66, 0.4), (68, 0.5), (70, 1.0), (72, 0.7), (74, 1.0), (76, 0.7), (78, 0.8), (80, 1.0),
          (84, 0.45), (86, 1.0), (88, 1.0), (90, 2.0), (92, 2.0), (94, 2.0))
BITES = (40, 42, 44)                          # the bar lines the word for the bite is held on
LETTERS = ((44, 2), (45, 0), (45, 2), (46, 0), (46, 2), (47, 0), (47, 2))         # where the letter is sung, with nothing under it

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {41: (-1, "448221588d7a"), 51: (0, "df0724e3b90f"), 53: (0, "df0724e3b90f")}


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
    """Which bar, beat and time each line is sung at. The words themselves are never printed; with `words` a star says one of them is used."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if words and i in WORDS else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- the crocodile ------------------------------------------------------------------------------------------------------------------
# Strokes in a box of -100..100, y up: role 0 the thing, 1 its detail, 2 a third colour.

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _head(x: float, y: float, s: float, jaw: float, drop: float = 0, tilt: float = 0) -> list:
    """The big head, looking right, its hinge at x, y: the upper jaw up by `jaw` degrees, the lower one down by `drop`. One tooth is gold."""
    upper = [(0, [[0, 3], [128, 3], [140, 14], [132, 30], [112, 22], [62, 26], [50, 50], [26, 52], [10, 34], [-26, 30], [-34, 2]]),
             (1, [[126, 3], [112, -13], [98, 3], [84, -13], [70, 3], [56, -13], [42, 3]]), (1, [[28, 36], [42, 38]])]
    lower = [(0, [[-34, 2], [-26, -26], [24, -34], [110, -26], [130, -12], [122, -3], [0, -3]]), (1, [[92, -3], [78, 13], [64, -3], [50, 13], [36, -3]]), (2, [[120, -3], [108, 18], [96, -3]])]
    return _all(upper, scale=s, turn=jaw + tilt, dx=x, dy=y) + _all(lower, scale=s, turn=tilt - drop, dx=x, dy=y)


ARMS = {"hips": ([[-20, 8], [-46, -8], [-28, -24]], [[18, 6], [44, -8], [26, -24]]), "left": ([[-20, 8], [-52, 22], [-58, 58]], [[18, 6], [46, -6], [70, 6]]),
        "right": ([[-20, 8], [-48, -4], [-66, 10]], [[18, 6], [56, 6], [74, 26]]), "folded": ([[-20, 8], [-30, -14], [22, -8]], [[18, 6], [34, -12], [-14, -20]]),
        "forward": ([[-20, 8], [6, -8], [52, -2]], [[18, 6], [36, -10], [68, 4]])}
LEGS = {"stand": ([[-12, -60], [-16, -90], [2, -90]], [[10, -60], [14, -90], [34, -90]]), "left": ([[-12, -60], [-40, -72], [-34, -92]], [[10, -60], [14, -90], [34, -90]]),
        "right": ([[-12, -60], [-16, -90], [2, -90]], [[10, -60], [44, -66], [52, -46]]), "run": ([[-12, -60], [-42, -76], [-62, -62]], [[10, -60], [40, -70], [34, -92]])}


def _croc(jaw: float = 12, arms: str = "hips", legs: str = "stand", wag: float = 0, tilt: float = 0) -> list:
    """The lead, on two legs, in his cap: about fifty points."""
    up = [(0, [[0, 3], [128, 3], [138, 18], [110, 24], [62, 24], [46, 50], [14, 44], [-34, 10]]), (1, [[120, 3], [106, -15], [92, 3]]), (1, [[28, 32], [42, 34]]),
          (2, [[0, 46], [8, 88], [46, 90], [58, 54], [100, 58]])]
    down = [(0, [[-34, 0], [-16, -28], [100, -26], [128, -6], [0, -3]])]
    out = _all(up, scale=0.46, turn=jaw + tilt, dx=0, dy=38) + _all(down, scale=0.46, turn=tilt - jaw / 3, dx=0, dy=38)
    out += [(0, [[-14, 34], [-30, 0], [-34, -36], [-20, -60], [14, -60], [28, -34], [22, 0], [8, 24]]), (1, [[-10, -42], [20, -42]]), (1, [[-10, -20], [20, -20]]),
            (0, [[-34, -36], [-66, -56 + wag], [-100, -58 + 2 * wag], [-62, -78 + wag], [-20, -60]])]
    return out + [(0, a) for a in ARMS[arms]] + [(0, a) for a in LEGS[legs]]


def _jaws(k: int = 0) -> list:
    """The motif: 0 shut, 1 ajar, 2 wide, 3 at a right angle, which is the letter, 4 shut with a bang."""
    k %= 5
    if k == 3:
        return _head(-52, -58, 1.06, 90)
    if k == 4:
        return _head(-62, -6, 1.02, 3) + [(2, _ray(12, 0, d, 62, 100)) for d in (62, 90, 118, 242, 270, 298)]
    return _head(-70, (-10, -20, -30)[k], 1.12, (2, 20, 48)[k], (0, 6, 14)[k])


def _strut(k: int = 0) -> list:
    """The crocodile: 0 hands on hips, 1 dancing to the left, 2 dancing to the right, 3 arms folded, not having it."""
    k %= 4
    return _croc((8, 24, 24, 2)[k], ("hips", "left", "right", "folded")[k], ("stand", "left", "right", "stand")[k], (0, 10, -6, 0)[k], (0, 8, -8, 0)[k])


def _pond(k: int = 0) -> list:
    """Two eyes above the water: 0 looking left, 1 looking right, 2 the snout is up too, 3 going under."""
    k %= 4
    y = (0, 0, 14, -16)[k]
    sea = [[-100 + 20 * i, -28 + (9 if (i + k) % 2 else -5)] for i in range(11)]
    out = [(1, sea), (1, [[p[0] * 0.66, p[1] - 30] for p in sea[1:10]])]
    for x in (-34, 34):
        out += [(0, [[x - 30, -24], [x - 24, y + 14], [x, y + 28], [x + 24, y + 14], [x + 30, -24]])]
        out += [(2, _arc(x + (-8, 8, 0)[k], y + 6, 9, 11, 0, 360, 6))] if k < 3 else [(2, [[x - 12, y + 8], [x + 12, y + 8]])]
    if k == 2:
        out += [(0, [[-46, -40], [-30, -8], [30, -8], [46, -40]]), (1, [[-14, -16], [-8, -20]]), (1, [[14, -16], [8, -20]])]
    if k == 3:
        out += [(0, _arc(x, 40 + a, 5, 5, 0, 360, 5)) for x, a in ((-14, 0), (6, 26))]
    return out


def _charge(k: int = 0) -> list:
    """Out of the way: he comes running, 0 far off, 1 close, his mouth open."""
    k %= 2
    out = _croc((14, 34)[k], "forward", "run", (4, 14)[k], -4)
    return _all(out, scale=(0.7, 0.98)[k], dx=(-26, 8)[k]) + [(1, [[x, y], [x + 26 + 10 * k, y]]) for x, y in (((-104, 26), (-104, 2)) if not k else ((-108, 44), (-108, 18), (-104, -8)))]


def _leaper(k: int = 0) -> list:
    """Someone in the way: 0 turns round, 1 dives aside, his hat left in the air."""
    k %= 2
    if not k:
        man = [(1, _arc(52, 56, 13, 14, 0, 360, 7)), (1, [[52, 42], [50, -14]]), (1, [[50, 28], [26, 8], [36, -8]]), (1, [[50, 28], [76, 44], [92, 66]]), (1, [[34, -72], [50, -14], [70, -44], [64, -74]]), (2, [[34, 72], [70, 72]])]
        return man + _head(-92, -26, 0.62, 30, 8)
    man = [(1, _arc(78, 24, 12, 12, 0, 360, 7)), (1, [[68, 16], [26, -6]]), (1, [[60, 12], [82, -8], [100, -4]]), (1, [[58, 14], [54, 44], [70, 60]]), (1, [[-16, 12], [26, -6], [2, -34], [-22, -40]]),
           (2, [[14, 84], [58, 76]]), (2, [[22, 82], [26, 98], [46, 94], [48, 78]])]
    return man + _head(-100, -46, 0.62, 52, 8)


def _bitten(k: int = 0) -> list:
    """What he got his teeth into: 0 a cap, 1 a loudspeaker with its corner gone."""
    if k % 2:
        return [(0, [[20, 92], [-58, 92], [-58, -92], [58, -92], [58, 46], [44, 34], [40, 52], [22, 50], [30, 72], [14, 76], [20, 92]]), (1, _arc(-2, -34, 40, 40, 0, 360, 12)), (1, _arc(-2, -34, 15, 15, 0, 360, 7)), (2, _arc(-22, 48, 20, 20, 0, 360, 8)),
                *[(2, [[x, y], [x + 12, y + 8], [x + 10, y - 6], [x, y]]) for x, y in ((66, 72), (44, 92), (80, 40))]]
    return [(2, [[-70, -20], [-62, 34], [-22, 62], [6, 60], [2, 42], [20, 42], [18, 24], [38, 24], [40, 4], [54, -14], [-70, -20]]), (2, [[-70, -20], [54, -14], [96, -34], [30, -40], [-70, -20]]), (1, [[-22, 62], [-18, -18]]),
            *[(1, [[x, y], [x + 14, y + 8], [x + 10, y - 8], [x, y]]) for x, y in ((40, 62), (66, 36), (28, 84))]]


# --- the baile, and the things the lines name ------------------------------------------------------------------------------------------

def _box(x: float, y: float, w: float = 40, h: float = 31, push: float = 0) -> list:
    """One loudspeaker of the wall: a cabinet, a cone and its cap."""
    return [(0, _rect(w, h, x, y)), (1, _arc(x, y, h * (0.72 + push), h * (0.72 + push), 0, 360, 8)), (2, _arc(x, y, h * 0.24, h * 0.24, 0, 360, 5))]


def _stack(k: int = 0) -> list:
    """The tower of sound: one box, two, three; then three with the cones right out."""
    k %= 4
    return [p for i in range(min(3, k + 1)) for p in _box(0, -66 + 66 * i, push=0.16 if k == 3 else 0)] + ([(2, _ray(0, 0, d, 58, 100)) for d in (18, -18, 162, 198)] if k == 3 else [])


def _weekend(k: int = 0) -> list:
    """A week on a page, its last two days ringed; on the second step they burst."""
    k %= 2
    out = [(0, _rect(94, 56, 0, -8)), (0, [[-94, 26], [94, 26]]), *[(1, [[x, 40], [x, 62]]) for x in (-60, 60)], *[(1, _rect(7, 14, x, -14)) for x in (-76, -50, -24, 2, 28)]]
    return out + ([(2, _rect(8, 16, x, -14)) for x in (55, 80)] + [(2, _ray(67, -14, d, 28, 46)) for d in (60, 90, 120, 240, 270, 300)] if k else [(2, _arc(67, -14, 24, 26, 0, 360, 9))])


def _bowbell(k: int = 0) -> list:
    """A choice: 0 a bow, 1 a bell, swinging."""
    if k % 2:
        bell = [(0, [[-54, -46], [-38, -26], [-32, 22], [-16, 48], [16, 48], [32, 22], [38, -26], [54, -46], [-54, -46]]), (1, _arc(0, 60, 11, 12, 0, 360, 7)), (2, _arc(8, -58, 12, 12, 0, 360, 7)), (1, [[-28, -24], [30, -24]])]
        return _all(bell, turn=16) + [(2, _arc(0, 0, 92, 92, a, a + 34, 4)) for a in (-22, 162)]
    return [(0, [[-12, 10], [-58, 48], [-92, 36], [-92, -26], [-58, -36], [-12, -8]]), (0, [[12, 10], [58, 48], [92, 36], [92, -26], [58, -36], [12, -8]]), (1, _rect(13, 14, 0, 1)), (2, [[-10, -13], [-34, -80], [-14, -72], [-4, -84], [2, -13]]),
            (2, [[4, -13], [20, -84], [28, -70], [44, -76], [12, -11]]), (1, [[-26, 12], [-62, 22]]), (1, [[26, 12], [62, 22]])]


def _dazzle(k: int = 0) -> list:
    """Two eyes wide open, a star in each, then bigger stars."""
    r = (20, 30)[k % 2]
    out = []
    for x in (-50, 50):
        out += [(0, _arc(x, 0, 42, 46, 0, 360, 12)), (2, [[x + q * math.cos(math.radians(a)), q * math.sin(math.radians(a))] for a, q in ((90 + 45 * i, r if i % 2 == 0 else r * 0.4) for i in range(9))]), (1, [[x - 34, 62 + 8 * (k % 2)], [x, 74 + 10 * (k % 2)], [x + 34, 62 + 8 * (k % 2)]])]
    return out


def _rally(k: int = 0) -> list:
    """A racket and a ball: 0 waiting, 1 a full swing, 2 hung up on its nail, off duty."""
    k %= 3
    bat = [(0, _arc(0, 44, 36, 46, 0, 360, 12)), *[(1, [[x, 6 + abs(x) * 0.3], [x, 82 - abs(x) * 0.3]]) for x in (-14, 14)], *[(1, [[-33, y], [33, y]]) for y in (30, 58)], (0, [[-10, 0], [0, -22], [10, 0]]), (0, [[0, -22], [0, -80]]), (2, [[-5, -48], [-5, -82], [5, -82], [5, -48]])]
    ball = lambda x, y: [(2, _arc(x, y, 14, 14, 0, 360, 8))]                               # noqa: E731
    if k == 0:
        return _all(bat, turn=24, dx=-20) + ball(62, 60)
    if k == 1:
        return _all(bat, turn=-52, dx=-26, dy=-22) + ball(86, 62) + [(1, _arc(-40, -40, 122, 122, a, a + 16, 3)) for a in (72, 100)]
    return _all(bat, turn=180, dx=0, dy=-8) + [(1, [[0, 74], [0, 96]]), (1, [[-14, 96], [14, 96]]), (1, _arc(0, 60, 20, 26, 40, 140, 3))]


def _roofcats(k: int = 0) -> list:
    """Two cats on a tin roof at night, tails one way and then the other."""
    t = (1, -1)[k % 2]
    out = [(1, [[-100, -72], [-70, -58], [-40, -72], [-10, -58], [20, -72], [50, -58], [80, -72], [100, -62]])]
    for x, s in ((-44, 1.0), (46, 0.8)):
        cat = [(0, [[-24, -58], [-30, -18], [-14, 6], [-20, 24], [-22, 54], [-8, 40], [8, 40], [22, 54], [20, 24], [14, 6], [30, -18], [24, -58]]), (2, [[-10, 26], [-5, 26]]), (2, [[5, 26], [10, 26]]), (0, [[26, -46], [46, -34], [44 + 14 * t, -2]])]
        out += _all(cat, scale=s, dx=x, dy=-4 if s == 1 else -14)
    return out + [(2, _arc(8, 78, 14, 14, 50, 310, 6))]


def _quad(k: int = 0) -> list:
    """The crocodile on a quad bike; on the second step the front wheels are off the ground."""
    k %= 2
    bike = [(1, _arc(x, -54, 26, 26, 0, 360, 9)) for x in (-54, 54)] + [(2, [[-88, -22], [-60, -14], [-16, -18], [10, -36], [28, -14], [84, -18], [92, -30]]), (2, [[32, -14], [22, 20], [36, 24]])]
    him = _all([p for p in _head(0, 0, 1, 16) if p[0] != 2], scale=0.44, dx=-12, dy=50) + [(0, [[-22, 40], [-44, 4], [-40, -16]]), (0, [[-20, 24], [6, 10], [26, 20]])]
    return _all(bike + him, turn=(0, 20)[k], dy=(0, 4)[k]) + ([(1, [[-100, -92], [-30, -92]])] if k else [])


def _gates(k: int = 0) -> list:
    """A pair of gates: shut, then thrown wide, light coming out."""
    out = [(1, [[s * 84, -84], [s * 84, 76]]) for s in (-1, 1)] + [(2, _arc(s * 84, 86, 9, 9, 0, 360, 5)) for s in (-1, 1)]
    if k % 2:
        for s in (-1, 1):
            out += [(0, [[s * 84, 60], [s * 50, 40], [s * 50, -100], [s * 84, -80]]), (0, [[s * 67, 50], [s * 67, -90]])]
        return out + [(2, _ray(0, -40, d, 12, 96)) for d in (50, 70, 90, 110, 130)]
    for s in (-1, 1):
        out += [(0, [[s * 84, 50], [s * 44, 66], [s * 3, 70], [s * 3, -80], [s * 84, -80]]), *[(0, [[s * x, 60], [s * x, -80]]) for x in (30, 57)]]
    return out + [(2, _arc(0, -8, 9, 9, 0, 360, 5))]


def _storybook(k: int = 0) -> list:
    """An open book; on the second step a crocodile looks out of it."""
    out = [(0, [[0, -40], [-40, -30], [-92, -44], [-92, -84], [-40, -72], [0, -84], [40, -72], [92, -84], [92, -44], [40, -30], [0, -40]]), (0, [[0, -40], [0, -84]])]
    if k % 2:
        return out + _all(_head(0, 0, 1, 30), scale=0.62, dx=-26, dy=6)
    return out + [(1, [[s * 18, y - 48], [s * 76, y - 52]]) for s in (-1, 1) for y in (-2, -16)] + [(2, _ray(0, -30, d, 20, 70)) for d in (50, 90, 130)]


def _hearted(k: int = 0) -> list:
    """A heart with room for one: the crocodile's head in it, singing on the second step."""
    k %= 2
    heart = [[0, -92], [-84, -4], [-98, 38], [-68, 78], [-28, 74], [0, 42], [28, 74], [68, 78], [98, 38], [84, -4], [0, -92]]
    return [(2, heart)] + _all(_head(0, 0, 1, (4, 34)[k], (0, 8)[k]), scale=0.68, dx=-36, dy=(4, -8)[k])


def _contract(k: int = 0) -> list:
    """A contract for life: 0 the pen comes down, 1 signed, and sealed with a crown of points."""
    k %= 2
    out = [(0, [[-60, 88], [60, 88], [60, -70], [46, -88], [-60, -88], [-60, 88]]), *[(1, [[-42, y], [42, y]]) for y in (62, 40, 18)], (1, [[-46, -52], [22, -52]])]
    if not k:
        return out + [(2, [[-42, -54], [-34, -36], [52, 26], [64, 10], [-24, -50], [-42, -54]]), (2, [[42, 19], [54, 3]])]
    return out + [(2, [[-42, -46], [-34, -20], [-26, -50], [-16, -24], [-8, -48], [4, -30], [20, -44]]), (2, [[42 + r * math.cos(t), -56 + r * math.sin(t)] for t, r in ((math.pi * i / 6, (30, 20)[i % 2]) for i in range(13))])]


def _rail(k: int = 0) -> list:
    """The trade: a rail of plain shirts, pushed along on the second step."""
    k %= 2
    out = [(1, [[-94, -90], [-94, 74], [94, 74], [94, -90]]), (1, [[-104, -90], [-84, -90]]), (1, [[84, -90], [104, -90]])]
    for i, x in enumerate(((-56, 0, 56), (-60, -22, 58))[k]):
        shirt = [[-10, 40], [-34, 26], [-28, 2], [-20, 8], [-20, -48], [20, -48], [20, 8], [28, 2], [34, 26], [10, 40], [0, 28], [-10, 40]]
        out += [((0, 2, 0)[i], [[x + p[0] * 0.84, p[1] + 6] for p in shirt]), (1, [[x, 52], [x, 74]])]
    return out


def _eastbound(k: int = 0) -> list:
    """The train out east: 0 its face, 1 going by in a hurry, a sunrise ahead of it."""
    if k % 2:
        return [(0, [[-104, 28], [44, 28], [72, 4], [78, -30], [-104, -30]]), *[(1, _rect(13, 10, x, 4)) for x in (-84, -46, -8)], (1, [[34, 14], [48, 14], [60, -6], [34, -6], [34, 14]]), (1, [[-104, -44], [104, -44]]),
                (2, _arc(88, -44, 26, 30, 100, 0, 5)), *[(2, _ray(88, -40, d, 40, 58)) for d in (70, 100, 130)], *[(1, [[x, 46], [x + 40, 46]]) for x in (-100, -30)]]
    return [(0, [[-50, -56], [-56, 40], [-36, 76], [36, 76], [56, 40], [50, -56], [-50, -56]]), (1, [[-40, 4], [-42, 40], [42, 40], [40, 4], [-40, 4]]), (1, [[0, 4], [0, 40]]), (2, _rect(24, 8, 0, 58)), *[(2, _arc(s * 34, -26, 9, 9, 0, 360, 6)) for s in (-1, 1)],
            (1, [[-28, -58], [-62, -96]]), (1, [[28, -58], [62, -96]]), (1, [[-44, -78], [44, -78]])]


def _shout(k: int = 0) -> list:
    """A megaphone, and more noise on the second step."""
    horn = [(0, [[-60, 18], [-22, 24], [44, 62], [44, -52], [-22, -12], [-60, -8], [-60, 18]]), (0, [[-22, 24], [-22, -12]]), (1, _arc(44, 5, 12, 57, 0, 360, 9)), (0, [[-46, -8], [-38, -52], [-22, -50], [-26, -12]])]
    return _all(horn, dx=-18) + [(2, _arc(26, 5, r, r, -34, 34, 4)) for r in ((56, 74) if k % 2 else (56,))] + ([(2, _ray(26, 5, d, 80, 98)) for d in (-46, 46)] if k % 2 else [])


def _hillside(k: int = 0) -> list:
    """Houses piled up a hill, their windows lit; on the second step fireworks over them."""
    out = [(0, [[-100, -92], [-100, -48], [-60, -48], [-60, -92]]), (0, [[-60, -48], [-60, -20], [-72, -20], [-72, 6], [-28, 6], [-28, -20], [-60, -20]]), (0, [[-18, -92], [-18, -34], [34, -34], [34, -92]]), (0, [[-28, -14], [-8, -14], [-8, 26], [40, 26], [40, -34]]),
           (0, [[52, -92], [52, -10], [98, -10], [98, -92]]), *[(2, _rect(6, 7, x, y)) for x, y in ((-80, -68), (-50, -8), (8, -58), (16, 4), (76, -34))]]
    if k % 2:
        return out[:5] + out[6:9] + [(1, _ray(x, y, d, -r, r)) for x, y, r in ((-56, 60, 30), (64, 58, 36)) for d in (0, 60, 120)]
    return out + [(1, _arc(62, 68, 18, 18, 60, 300, 7)), (1, [[-86, 6], [-86, 34], [-94, 42]]), (1, [[-86, 34], [-78, 42]])]


MAZE = [(1, [[-90, 58], [-90, -90], [90, -90], [90, 90], [-90, 90]]), (1, [[-90, 30], [-30, 30], [-30, 60], [30, 60]]), (1, [[60, 90], [60, 0], [0, 0], [0, 30], [30, 30]]), (1, [[-60, 0], [-30, 0], [-30, -30], [60, -30], [60, -60]]), (1, [[-60, -90], [-60, -30]]), (1, [[-30, -60], [30, -60], [30, -90]])]
WAY = [[-104, 74], [-60, 74], [-60, 46], [-46, 46], [-46, 74], [44, 74], [44, 44], [14, 44], [14, 14], [44, 14], [44, 44]]


def _labyrinth(k: int = 0) -> list:
    """The maze: 0 he looks in, 1 half way, 2 out at the other side, the way he came drawn in gold."""
    k %= 3
    him = lambda x, y, s: _all([(0, [[-34, 2], [-10, 36], [14, 34], [30, 52], [50, 50], [62, 26], [130, 24], [138, 4], [0, 3], [124, -8], [110, -26], [-16, -28], [-34, 2]])], scale=s, dx=x, dy=y)    # noqa: E731
    if k == 0:
        return MAZE + him(-108, 70, 0.3)
    if k == 1:
        return MAZE + [(2, [[-104, 74], [-60, 74], [-60, 45], [-45, 45], [-45, 75], [45, 75], [45, 15]])] + him(20, 6, 0.3)
    return MAZE[1:] + [(1, [[-90, 58], [-90, -90], [58, -90]]), (1, [[90, -58], [90, 90], [-90, 90]]), (2, [[-104, 74], [-75, 74], [-75, 15], [-75, -75], [45, -75], [76, -75], [104, -75]])] + him(66, -72, 0.34)


def _pipa(k: int = 0) -> list:
    """A kite over the roofs, its tail and string flying one way and then the other."""
    t = (1, -1)[k % 2]
    kite = [(0, [[0, 52], [-40, 8], [0, -44], [40, 8], [0, 52]]), (1, [[0, 52], [0, -44]]), (1, [[-40, 8], [40, 8]])]
    tail = [(2, [[p, -44 - 12 * i] for i, p in enumerate((0, 12 * t, -8 * t, 14 * t, -4 * t))])]
    return _all(kite + tail, turn=14 * t, dx=22 * t, dy=36) + [(1, [[22 * t, 40], [-30 * t, -30], [-92 * t, -82]]), (0, [[-100, -70], [-70, -52], [-40, -70], [-40, -92], [-100, -92], [-100, -70]] if t < 0 else [[40, -70], [70, -52], [100, -70], [100, -92], [40, -92], [40, -70]])]


def _clippers(k: int = 0) -> list:
    """The barber's pole, its stripes a notch further on the second step, and a comb."""
    d = (0, 13)[k % 2]
    out = [(0, [[-58, -62], [-58, 62], [-10, 62], [-10, -62], [-58, -62]]), (1, _arc(-34, 76, 20, 14, 180, 0, 6)), (1, [[-64, 62], [-4, 62]]), (1, [[-64, -62], [-4, -62]]), (1, _arc(-34, -76, 16, 12, 180, 360, 5)), *[(2, [[-58, y + d], [-10, y + d + 22]]) for y in (-60, -34, -8, 18)]]
    return out + [(1, [[34, -74], [34, 74], [52, 74], [52, -74], [34, -74]]), *[(1, [[52, y], [84, y]]) for y in (-66, -40, -14, 12, 38, 64)]]


def _trainer(k: int = 0) -> list:
    """A running shoe, plain; on the second step it is off the ground."""
    shoe = [(0, [[-84, 40], [-88, -18], [92, -18], [90, 2], [62, 12], [22, 20], [-10, 52], [-30, 40], [-54, 34], [-84, 40]]), (1, [[-88, -18], [-86, -36], [88, -36], [92, -18]]), *[(2, [[x, y], [x + 16, y + 12]]) for x, y in ((-6, 22), (8, 12), (22, 4))], (1, [[-84, 12], [-52, 10], [-40, -18]]), (1, [[50, -18], [62, 12]])]
    if k % 2:
        return _all(shoe, turn=22, dy=16) + [(2, [[x, y], [x - 24, y - 10]]) for x, y in ((-70, -56), (-34, -44), (0, -34))]
    return shoe + [(2, [[-96, -52], [96, -52]])]


def _keyed(k: int = 0) -> list:
    """A big gold key whose bow is the crocodile's own head; turned on the second step."""
    him = _all([p for p in _head(0, 0, 1, 26, 4) if p[0] != 2], scale=0.5, dx=-78, dy=0)
    shaft = [(2, _arc(-56, 4, 44, 46, 0, 360, 14)), (2, [[-12, 10], [92, 10], [92, -34], [76, -34], [76, -8], [62, -8], [62, -28], [46, -28], [46, -8], [-12, -8]])]
    return _all(him + shaft, turn=(0, -28)[k % 2], dy=(0, -6)[k % 2]) + ([(1, _arc(0, 0, 100, 100, a, a + 24, 3)) for a in (20, 200)] if k % 2 else [])


def _softtop(k: int = 0) -> list:
    """A car with a soft roof: up, then folded away, the crocodile at the wheel."""
    k %= 2
    car = [(0, [[-98, -30], [-94, 2], [-44, 10], [34, 10], [84, -2], [98, -30], [76, -30]]), (0, [[-98, -30], [-74, -30]]), (0, [[-32, -30], [32, -30]]), *[(1, _arc(x, -36, 20, 20, 0, 360, 9)) for x in (-53, 54)], (1, [[34, 10], [16, 40]])]
    if not k:
        return car + [(2, [[-50, 10], [-38, 40], [16, 40]]), (2, [[-24, 40], [-28, 10]]), (1, [[78, -8], [90, -8]])]
    return car + [(2, [[-52, 10], [-66, 22], [-48, 28], [-40, 10]])] + _all([p for p in _head(0, 0, 1, 24) if p[0] != 2], scale=0.42, dx=-26, dy=36)


def _dart(k: int = 0) -> list:
    """A paper plane and the loop it has just flown."""
    k %= 2
    dart = [(0, [[-46, 8], [56, 0], [-30, -34], [-24, -8], [-46, 8]]), (0, [[-24, -8], [56, 0], [-12, -26]])]
    if not k:
        return _all(dart, turn=18, dx=18, dy=26, scale=1.1) + [(2, [[-96, -60], [-78, -52]]), (2, [[-62, -44], [-46, -34]]), (2, [[-34, -26], [-24, -14]])]
    loop = [[-98 + 30 * i / 2, -64 + 2 * i] for i in range(4)] + [[-6 + 40 * math.sin(a), -16 - 42 * math.cos(a)] for a in (math.pi * j / 5 for j in range(1, 11))]
    return _all(dart, turn=34, dx=58, dy=52, scale=0.86) + [(2, loop[:13]), (1, [[-80, 60], [-66, 70], [-50, 66], [-40, 76]])]


def _redplanet(k: int = 0) -> list:
    """Mars, with a rocket landing on it; then the crocodile's flag is up."""
    k %= 2
    out = [(0, _arc(0, -96, 118, 88, 160, 20, 11)), *[(0, _arc(x, y, r, r * 0.4, 0, 360, 7)) for x, y, r in ((-48, -48, 15), (44, -56, 20))], *[(1, _ray(x, y, d, -7, 7)) for x, y in ((-84, 70), (84, 84)) for d in (0, 90)]]
    if not k:
        return out + [(2, [[-14, 26], [-14, 62], [0, 88], [14, 62], [14, 26], [-14, 26]]), (2, [[-14, 40], [-30, 18], [-14, 26]]), (2, [[14, 40], [30, 18], [14, 26]]), (1, [[-7, 20], [0, 0], [7, 20]])]
    return out + [(1, [[-8, -10], [-8, 84]]), (2, [[-8, 84], [70, 76], [66, 28], [-8, 32]])] + _all([(1, [[-34, 2], [-10, 34], [30, 50], [62, 24], [130, 20], [0, 0], [124, -14], [-16, -28], [-34, 2]])], scale=0.36, dx=12, dy=54)


def _screen(k: int = 0) -> list:
    """A phone with him on it: shut, then roaring out of the glass."""
    k %= 2
    body = [(1, [[-46, 82], [-38, 94], [38, 94], [46, 82], [46, -82], [38, -94], [-38, -94], [-46, -82], [-46, 82]]), (1, [[-12, -82], [12, -82]])]
    return body + _all(_head(0, 0, 1, (4, 40)[k], (0, 8)[k]), scale=(0.44, 0.8)[k], dx=(-24, -22)[k], dy=(4, -8)[k])


def _lounger(k: int = 0) -> list:
    """The crocodile in a deck chair under a parasol, a drink in reach on the second step."""
    chair = [(1, [[-84, 28], [-14, -48], [74, -48]]), (1, [[-60, -86], [-14, -48], [10, -86]]), (1, [[60, -48], [70, -86]])]
    him = _all([p for p in _head(0, 0, 1, 10) if p[0] != 2], scale=0.42, dx=-46, dy=30, turn=12) + [(0, [[-54, 20], [-14, -24], [40, -34], [78, -26], [82, -8]]), (0, [[-38, 6], [-10, 10], [10, -8]])]
    shade = [(2, [[-30, 78], [10, 100], [50, 98], [84, 70], [-30, 78]]), (2, [[32, 74], [40, -10]])]
    return chair + him + shade + ([(2, [[86, -40], [82, -64], [100, -64], [98, -40], [86, -40]]), (1, [[92, -40], [104, -20]])] if k % 2 else [])


def _bowed(k: int = 0) -> list:
    """The crocodile with a bow on, very pleased with it; a wink on the second step."""
    k %= 2
    out = _all(_head(0, 0, 1, (6, 20)[k]), scale=1.0, dx=-60, dy=-26)
    x, y, t = -40, (44, 38)[k], (10, 26)[k]
    return out + _all([(2, [[0, 0], [-40, 26], [-44, -20], [0, 0], [40, 26], [44, -20], [0, 0]]), (2, _arc(0, 0, 9, 9, 0, 360, 6))], turn=t, dx=x, dy=y) + ([(1, _ray(84, 62, d, -14, 14)) for d in (0, 45, 90, 135)] if k else [])


def _stagemic(k: int = 0) -> list:
    """A microphone on its stand; on the second step it is telling the truth, loudly."""
    out = [(0, _arc(0, 54, 24, 28, 0, 360, 11)), (1, [[-23, 58], [23, 58]]), (1, [[-22, 44], [22, 44]]), (0, [[-16, 30], [-8, -14], [8, -14], [16, 30]]), (0, [[0, -14], [0, -84]]), (0, [[-40, -92], [0, -80], [40, -92]])]
    return out + ([(2, _ray(0, 54, d, 38, 66)) for d in (0, 35, 90, 145, 180)] if k % 2 else [(2, _arc(0, 54, 42, 44, a, a + 60, 4)) for a in (-30, 150)])


def _troop(k: int = 0) -> list:
    """The crew: three small crocodiles in step, caps on; the other foot on the second step."""
    k %= 2
    out = [(1, [[-104, -66], [104, -66]])]
    for i, (x, s) in enumerate(((-66, 0.8), (0, 1.0), (66, 0.8))):
        a = 9 if (i + k) % 2 else -9
        out += _all([(0, [[-16, -56], [-26, -22], [-16, 14], [-14, 36], [4, 46], [54, 32], [54, 22], [12, 16], [22, -22], [12, -56], [-16, -56]]), (0, [[-24, -34], [-46, -62], [-16, -56]]), (2, [[-14, 40], [-6, 60], [12, 56], [30, 52]]), (1, [[-10, -56], [-10 - a, -80]]), (1, [[8, -56], [8 + a, -80]])], scale=s * 0.92, dx=x, dy=12 if s == 1 else 0)
    return out


def _signal(k: int = 0) -> list:
    """The street's traffic light: 0 go, 1 stand still."""
    k %= 2
    lit = (-44, 44)[k]
    out = [(1, [[-34, 90], [34, 90], [34, -78], [-34, -78], [-34, 90]]), (1, [[0, -78], [0, -100]]), (1, _arc(0, -lit + 6, 15, 15, 0, 360, 7))]
    return out + [(0, _arc(0, lit + 6, r, r, 0, 360, n)) for r, n in ((25, 11), (13, 7))] + [(0, _ray(0, lit + 6, d, 50, 86)) for d in (0, 28, -28, 180, 152, 208)]


def _collar(k: int = 0) -> list:
    """A big collar with a name tag; on the second step it is undone, and nobody is in it."""
    k %= 2
    if k:
        return [(0, [[-96, 20], [-60, -14], [0, -26], [60, -14], [96, 20]]), (0, [[-88, 36], [-54, 4], [0, -8], [54, 4], [88, 36]]), (0, [[-96, 20], [-88, 36]]), (0, _rect(10, 12, 96, 32)), (2, _arc(0, -50, 20, 22, 90, 450, 9)), (1, [[-8, -50], [8, -50]]), *[(1, [[x, y], [x, y + 12]]) for x, y in ((-46, -14), (-20, -22), (20, -22), (46, -14))],
                *[(2, _ray(0, 56, d, 14, 34)) for d in (30, 90, 150)]]
    return [(0, _arc(0, 14, 88, 40, 0, 360, 15)), (0, _arc(0, 2, 88, 40, 185, 355, 8)), *[(1, _ray(0, 8, d, 62, 72)) for d in (215, 325)], (1, [[-26, -36], [-26, -22]]), (1, [[26, -36], [26, -22]]), (2, _arc(0, -60, 21, 23, 90, 450, 9)), (1, [[-9, -60], [9, -60]])]


def _leash(k: int = 0) -> list:
    """Who is walking whom: 0 a man with the crocodile on a lead, 1 the crocodile off at a run, the man flying along behind it."""
    k %= 2
    man = [(1, _arc(0, 52, 13, 14, 0, 360, 7)), (1, [[0, 38], [0, -18]]), (1, [[-20, -76], [0, -18], [22, -76]]), (1, [[0, 26], [24, 2]])]
    him = _all([p for p in _croc(14, "forward", "stand") if p[0] != 1], scale=0.78)
    if k:
        fast = _all([p for p in _croc(20, "forward", "run", 14, -6) if p[0] != 1], scale=0.78, dx=50, dy=-6)
        flying = [(1, _arc(-52, 34, 12, 13, 0, 360, 7)), (1, [[-62, 28], [-92, 10], [-108, 24]]), (1, [[-92, 10], [-110, -4]]), (1, [[-60, 30], [-34, 18]])]
        return fast + flying + [(2, [[-34, 18], [6, 10], [40, 20]]), (1, [[-104, -72], [-70, -72]]), (1, [[-96, -50], [-72, -50]])]
    return _all(him, dx=36, dy=-6) + _all(man, dx=-78) + [(2, [[-54, 2], [-10, -8], [30, 20]])]


def _palms(k: int = 0) -> list:
    """Three open palms in the air, every finger up; they sway on the second step."""
    hand = [[-16, -70], [-20, -24], [-46, 4], [-40, 14], [-19, 0], [-24, 48], [-13, 52], [-8, 12], [-6, 64], [5, 64], [6, 12], [14, 57], [24, 53], [17, 8], [30, 36], [39, 30], [24, -24], [18, -70]]
    t = (1, -1)[k % 2]
    return [p for role, x, y, s in ((0, -66, -22, 0.82), (1, 0, 10, 1.0), (2, 66, -22, 0.82)) for p in _all([(role, hand)], scale=s, turn=-9 * t, dx=x, dy=y)]


MINE = {"jaca_jaws": (_jaws, 5, {11: 150}, "a crocodile's jaws: shut, ajar, wide, at a right angle, shut with a bang", 4, {"animal", "playful"}),
        "jaca_strut": (_strut, 4, {8: 170}, "a cartoon crocodile on two legs in a cap, dancing", 4, {"animal", "dance", "party"}),
        "pond_eyes": (_pond, 4, {11: 120}, "two eyes above the water, a snout, going under", 1, {"animal", "calm"}),
        "jaca_charge": (_charge, 2, {11: 170}, "the crocodile running at you", 4, {"animal", "playful"}),
        "jaca_leaper": (_leaper, 2, {11: 150}, "someone diving out of a crocodile's way", 4, {"animal", "playful"}),
        "jaca_palms": (_palms, 2, {11: 170}, "three open palms in the air", 3, {"party"}),
        "bitten_things": (_bitten, 2, {11: 160}, "a cap, then a loudspeaker, with a bite out of it", 3, {"playful"}),
        "baile_stack": (_stack, 4, {11: 170}, "a tower of loudspeakers, one box to three", 4, {"music", "party"}),
        "weekend_page": (_weekend, 2, {8: 165}, "a week on a page, its last two days ringed", 3, {"time", "party"}),
        "bow_or_bell": (_bowbell, 2, {11: 150}, "a bow, then a bell", 2, {"fashion"}),
        "dazzled_eyes": (_dazzle, 2, {11: 170}, "two wide eyes with stars in them", 3, {"face", "playful"}),
        "racket_rally": (_rally, 3, {8: 165}, "a racket and ball: ready, swung, hung up", 3, {"sport"}),
        "tin_roof_cats": (_roofcats, 2, {11: 130}, "two cats on a tin roof", 2, {"animal", "playful"}),
        "jaca_quad": (_quad, 2, {11: 170}, "a crocodile on a quad bike, then a wheelie", 4, {"animal", "travel"}),
        "wide_gates": (_gates, 2, {11: 120}, "gates, shut and then wide open", 3, {"story"}),
        "jaca_book": (_storybook, 2, {11: 130}, "a book with a crocodile coming out of it", 2, {"story"}),
        "jaca_heart": (_hearted, 2, {8: 165}, "a crocodile in a heart", 3, {"love", "animal"}),
        "life_contract": (_contract, 2, {11: 120}, "a contract, then signed and sealed", 2, {"story"}),
        "shirt_rail": (_rail, 2, {11: 150}, "a rail of plain shirts", 2, {"fashion"}),
        "eastern_train": (_eastbound, 2, {11: 150}, "a train, then the same one speeding into a sunrise", 3, {"travel"}),
        "street_megaphone": (_shout, 2, {11: 180}, "a megaphone", 3, {"music", "party"}),
        "hill_of_houses": (_hillside, 2, {11: 120}, "houses up a hill, then fireworks over them", 3, {"festive", "story"}),
        "jaca_maze": (_labyrinth, 3, {11: 120}, "a crocodile finding its way through a maze", 3, {"story", "geometry"}),
        "roof_pipa": (_pipa, 2, {11: 160}, "a kite over the roofs", 2, {"playful", "calm"}),
        "barber_comb": (_clippers, 2, {8: 165}, "a barber's pole and a comb", 2, {"fashion"}),
        "plain_trainer": (_trainer, 2, {11: 150}, "a running shoe, then off the ground", 3, {"sport", "fashion"}),
        "jaca_key": (_keyed, 2, {8: 165}, "a gold key with a crocodile's head for a bow", 3, {"animal", "playful"}),
        "soft_roof_car": (_softtop, 2, {11: 150}, "a car with its soft roof up, then down", 3, {"travel"}),
        "looping_dart": (_dart, 2, {11: 160}, "a paper plane and its loop", 3, {"travel", "playful"}),
        "mars_landing": (_redplanet, 2, {11: 130}, "a rocket landing on Mars, then a flag", 4, {"travel", "story"}),
        "jaca_phone": (_screen, 2, {8: 160}, "a crocodile on a phone, then out of it", 3, {"animal", "playful"}),
        "jaca_lounger": (_lounger, 2, {11: 130}, "a crocodile in a deck chair", 1, {"animal", "calm"}),
        "jaca_bow": (_bowed, 2, {11: 150}, "a crocodile with a bow on", 2, {"animal", "fashion"}),
        "truth_mic": (_stagemic, 2, {8: 160}, "a microphone on a stand", 3, {"music"}),
        "jaca_troop": (_troop, 2, {11: 160}, "three small crocodiles marching", 4, {"animal", "party"}),
        "street_signal": (_signal, 2, {11: 150}, "a traffic light: go, then stop", 3, {"story"}),
        "tagged_collar": (_collar, 2, {11: 160}, "a collar with a tag, then undone", 2, {"playful"}),
        "who_walks_whom": (_leash, 2, {11: 130}, "a man walking a crocodile, then hanging on behind it", 3, {"animal", "playful", "story"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- type: Futural, stacked like the boxes ----------------------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def block(rows: tuple, colors: tuple, height: float, width: float, x: float = 0, y: float = 0, gap: float = 1.42, each: bool = False) -> list[list[int]]:
    """Words one above the other, every row as wide as it may go (at most `width` either side of x), a colour a row (or a letter)."""
    out = []
    for i, text in enumerate(rows):
        glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
        xs = [p[0] for g in glyphs for s in g for p in s]
        k, mid = min(1.3, 2 * width / (max(xs) - min(xs))), (max(xs) + min(xs)) / 2
        base = y + ((len(rows) - 1) / 2 - i) * height * gap
        for j, g in enumerate([g for g in glyphs if g]):
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + base] for p in s] for s in g], art.COLORS[colors[(j if each else i) % len(colors)]], steps=2)
    return out


def the_title(k: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time: (points, motion, how)."""
    k %= 3
    pair = ("FORTE", "FORTE")
    if k == 0:          # between two rows of speakers' edges
        posts = [[[s * 332, -210], [s * 332, 210]] for s in (-1, 1)] + [[[s * 300, y], [s * 332, y]] for s in (-1, 1) for y in (-210, 0, 210)]
        return block(pair, ("white", "yellow"), 170, 268) + _lines(posts, "green"), {11: 125}, "between two towers"
    if k == 1:          # on a swing tag
        tag = [[[-330, 0], [-250, 190], [330, 190], [330, -190], [-250, -190], [-330, 0]], _arc(-268, 0, 18, 18, 0, 360, 7)]
        return block(pair, ("yellow", "white"), 130, 250, 46) + _lines(tag, "green"), {11: 120}, "on a swing tag"
    return block(("FORTE FORTE", "DE LACOSTE"), ("yellow", "green"), 150, 326) + _lines([[[-326, y], [326, y]] for y in (-244, 244)], "blue"), {11: 112}, "the whole of it"


def the_letter(k: int) -> tuple[list[list[int]], dict, str]:
    """The letter the song asks for, seven ways, each smaller and bluer than the last."""
    k %= 7
    if k == 0:
        return icons.icon("jaca_jaws", 3, JACA, 290), {11: 130}, "his jaws"
    if k == 1:          # three boxes up, one to the side
        boxes = [p for x, y in ((-60, 74), (-60, 0), (-60, -74), (36, -74)) for p in _box(x, y, 44, 34)[:2]]
        return icons.render(boxes, ("yellow", "white"), 255), {11: 130}, "loudspeakers"
    if k == 2:          # beams, for the air
        return m.segs([((-230, 320), (-230, -230)), ((-180, 320), (-180, -180)), ((-230, -230), (320, -230)), ((-180, -180), (320, -180))], "green"), {11: 150}, "four long beams"
    if k == 3:          # a kite and its string
        return icons.render([(0, [[-60, 100], [-88, 66], [-60, 30], [-32, 66], [-60, 100]]), (1, [[-60, 100], [-60, 30]]), (1, [[-88, 66], [-32, 66]]), (2, [[-60, 30], [-60, -78], [90, -78]]), *[(1, [[x - 7, -88], [x + 7, -68], [x + 7, -88], [x - 7, -68], [x - 7, -88]]) for x in (-16, 28, 72)]],
                            ("cyan", "white", "yellow"), 235), {11: 140}, "a kite's string"
    if k == 4:          # a lit alley: a wall and the pavement
        return icons.render([(0, [[-66, 96], [-66, -76], [92, -76], [92, -44], [-34, -44], [-34, 96], [-66, 96]]), *[(1, _rect(6, 8, -50, y)) for y in (66, 26, -14)], *[(1, _rect(8, 5, x, -60)) for x in (0, 36, 70)]], ("cyan", "yellow"), 215), {11: 120}, "a wall with its windows lit"
    if k == 5:
        return icons.icon("jaca_jaws", 3, ("blue", "cyan", "white"), 185), {11: 120}, "his jaws again, further off"
    return _lines([[[-46, 90], [-46, -50], [60, -50]]], "blue"), {11: 150}, "one line of light"


def pavement(rows: int, colors: tuple, phase: float = 0, amp: float = 46, budget_each: int = 13) -> list[list[int]]:
    """The mosaic pavement by the sea: black waves on white stone, here rows of long light."""
    out = []
    for r in range(rows):
        y = 0 if rows == 1 else 260 - 520 * r / (rows - 1)
        pts = [[-335 + 670 * i / (budget_each - 1), y + amp * math.sin(2 * math.pi * (i / 6 + phase + 0.5 * r))] for i in range(budget_each)]
        out += _lines([pts], colors[r % len(colors)])
    return out


# --- the lists: the projector plays the drum itself --------------------------------------------------------------------------------------

BASS = (0, 2)                                 # beats into the bar: the soft note
SNAPS = (.625, 1.375, 3)                      # the cracks


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(bass, snap, beat: float, beats: float) -> list[Scene]:
    """The drum from `beat` of any bar on: `snap(i)` on every crack, `bass(i)` on the rest. A long wait is broken by the look echoing smaller."""
    hits = sorted({round((h - beat) % 4 + 4 * r, 3) for h in (*BASS, *SNAPS) for r in range(3) if (h - beat) % 4 + 4 * r < beats - 0.1})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    onsets, specs = [], []
    for i, (h, after) in enumerate(zip(hits, [*hits[1:], beats])):
        look = snap(i) if min(abs((h + beat) % 4 - c) for c in SNAPS) < 0.05 else bass(i)
        onsets.append(h)
        specs.append(look)
        if after - h > 0.95:
            onsets.append(h + (after - h) / 2)
            specs.append((look[0], look[1], {**look[2], "size": min(200, look[2].get("size", 0) + 70)}))
    return struck(tuple(onsets), specs, beats)


SWELLS = 26                                    # a row of waves, in the arcs group


def snap(a, b, k):
    """Jaws of light: a wide V swinging open, shut flat on the crack."""
    return (lambda i: m.spec((m.VEE, m.HOURGLASS)[(i + k) % 2], color=a, rotate=(16, 48)[i % 2], vmove=(222, 0)[i % 2], hmove=(0, 232)[i % 2], zoom=200)), lambda i: m.spec((m.LINE, m.DASH)[(i + k) % 2], color=b, rotate=246, vmove=236)


def wall_of_sound(a, b, k):
    """Boxes and bars shaking like a stack of speakers."""
    return (lambda i: m.spec((m.BOX, m.BARS, m.SIDES)[(i + k) % 3], color=a, size=(0, 60)[i % 2], hmove=(238, 222)[i % 2], vmove=(0, 230)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=246, zoom=205)


def seafront(a, b, k):
    """The pavement's waves rolling up the wall."""
    return (lambda i: m.spec((SWELLS, m.ARCHES, m.SINE)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 1], vmove=(246, 232)[i % 2], wave=(0, 180)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=248, rotate=(64, 32)[i % 2])


def pipas(a, b, k):
    """Kites thrown across the sky, cutting each other's strings."""
    return (lambda i: m.spec((m.DIAMOND, m.TRIANGLE)[(i + k) % 2], color=(a, b)[i % 2], size=(30, 100)[i % 2], hmove=(240, 226)[i % 2], vmove=(226, 238)[i % 2], rotate=(210, 0)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=250, zoom=200)


def teeth(a, b, k):
    """Rows of teeth running sideways; the crack is a saw blade."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS)[(i + k) % 2], color=a, hmove=(248, 236)[i % 2], rotate=(64, 0)[i % 2], vmove=(0, 220)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=200)


def corridors(a, b, k):
    """Maze walls: a turn at every hit, a quarter at a time."""
    return (lambda i: m.spec((m.CROSS, m.STAIRS, m.SIDES)[(i + k) % 3], color=(a, b)[i % 2], rotate=(64, 32)[(i + k) % 2], hmove=(242, 0)[i % 2], vmove=(0, 242)[i % 2])), lambda i: m.spec(m.BOX, color=b, rotate=242, zoom=210)


def boomers(a, b, k):
    """Rings leaving the speaker, a size a hit."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(150, 40, 90)[i % 3], rotate=230, hmove=(230, 0)[i % 2], vmove=(0, 234)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=250, zoom=195)


def scales(a, b, k):
    """A crocodile's back: shards and octagons turning over."""
    return (lambda i: m.spec((m.SHARDS, m.OCTAGON)[(i + k) % 2], color=(a, b)[i % 3 == 2], rotate=(246, 214)[i % 2], vflip=(0, 190)[i % 2], hmove=(0, 226)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=244, zoom=200)


def headlamps(a, b, k):
    """Fans of light swinging over the roofs."""
    return (lambda i: m.spec((m.FAN5, m.Y3, m.VEE)[(i + k) % 3], color=(a, b)[i % 2], rotate=(238, 168)[i % 2], hmove=(0, 236)[i % 2], zoom=190)), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def lanterns(a, b, k):
    """Strings of round lamps circling, a sun on the crack."""
    return (lambda i: m.spec((m.FOUR_RINGS, m.PETALS, m.BLOOM)[(i + k) % 3], "arcs", color=a, rotate=(244, 200)[i % 2], hmove=(222, 0)[i % 2], vmove=(0, 222)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248, zoom=205)


def rockets(a, b, k):
    """Fireworks over the hill: up, and open."""
    return (lambda i: m.spec((m.VLINE, m.BARS)[(i + k) % 2], color=a, vmove=246, size=(120, 40)[i % 2], hmove=(0, 230)[i % 2])), lambda i: m.spec((m.STAR12, m.WEDGES)[(i + k) % 2], color=b, rotate=246, zoom=212)


def propellers(a, b, k):
    """Blades: the little plane, and everything else that spins."""
    return (lambda i: m.spec((m.BLADES, m.TREFOIL, m.STAR4)[(i + k) % 3], color=(a, b)[i % 2], rotate=(250, 172)[i % 2], hmove=(0, 230)[i % 2], zoom=190)), lambda i: m.spec(m.DIAG, color=b, hmove=250, rotate=(64, 0)[i % 2])


LISTS = {f.__name__: f for f in (snap, wall_of_sound, seafront, pipas, teeth, corridors, boomers, scales, headlamps, lanterns, rockets, propellers)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 276, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


DRUMS = ((16, 35), (36, 44), (50, 66), (70, 90))         # the bars where the kit plays
STILL = {"street_signal", "jaca_jaws"}                   # red means nobody moves; the jaws only bite


def _livelier(motion_: dict) -> dict:
    """The motion under the drum: a picture that only bends hardly moves on the wall, so there it turns as well."""
    return {**{k: min(255, v + 45) for k, v in motion_.items() if k == 11}, 8: min(205, motion_.get(8, 148) + 14)}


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
        words = re.findall(r"\w+", self.lines[i].text or "")
        word = words[n] if -len(words) <= n < len(words) else ""
        return word.upper() if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.75):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 295, motion_: dict | None = None, frame: str = ""):
        """A picture on its line."""
        points = icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **({"each": True} if self.rainbow else {}))
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if name not in STILL and any(a <= n < b for a, b in DRUMS):
            motion_ = _livelier(motion_)
        self.pic(n, beat, what, _guarded(points, frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0):
        """One of LISTS, on the drum: it comes in on the first measured hit from bar n + beat on that it can be sent for."""
        last = self.last(bar(n, beat))
        for r, h in ((r, h) for r in range(2) for h in sorted((*BASS, *SNAPS))):
            if 4 * r + h < beat - 0.02:
                continue
            scenes = groove(*LISTS[name](a, b, k), h, beats)
            cue = show.program(0, name, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or bar(n + r, h) - seconds - last.at >= GAP:
                n, beat = n + r, h
                break
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float, beat: float, line: int):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[(n, beat)]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look, line=line)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(name if ":" in name else f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        found = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_ or found, line, name if ":" in name else f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict, line: int | None = None):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, line, f"logo:{name}", least=0.8)

    def shirt(self, n: float, beat: float, line: int):
        """The mark on the shirt: ours."""
        from ..brand import knot
        tee = [[-90, 250], [-300, 150], [-240, 10], [-170, 40], [-170, -280], [170, -280], [170, 40], [240, 10], [300, 150], [90, 250], [0, 190], [-90, 250]]
        self.pic(n, beat, "The A-Knot, on the chest of a shirt", _lines([tee], "green") + art.shift(knot("yellow", 210, 0, 34), dy=-20), {8: 165}, line, "logo:shirt")

    def mars(self, n: float, beat: float, line: int):
        """The rocket lands; with the page, the planet's name stands over it."""
        word = self.said(line)
        if word:
            low = icons.icon("mars_landing", 0, ("red", "white", "yellow"), 205, 0, -110)
            self.pic(n, beat, "Mars, and its name", low + block((word,), ("red",), 130, 300, 0, 220), {11: 130}, line, "icon:mars_landing", word, least=0.7)
        else:
            self.icon(n, beat, "mars_landing", 0, ("red", "white", "yellow"), "Mars, and a rocket coming down", line, 300, {11: 150})

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        points, motion_, how = the_title(k)
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", "FORTE FORTE", least=0.68)

    def letter(self, n: float, beat: float, k: int, line: int | None = None):
        points, motion_, how = the_letter(k)
        self.pic(n, beat, f"The letter: {how}", points, motion_, line, f"letter:{k}", "L")

    def named(self, n: float, beat: float, k: int, colors: tuple, line: int):
        """A DJ shouts his name: it stands beside the tower, a box taller for each of the three."""
        how = {"each": True} if self.rainbow else {}
        points = icons.render(_all(_stack(k), dx=0, dy=0), colors, 250, -236, 0, **how) + block(NAMES[k], SIX if self.rainbow else (colors[1], colors[0]), 130, 200, 124, each=self.rainbow)
        self.pic(n, beat, f"Credit: {' '.join(NAMES[k])}, and box {k + 1} of the tower", points, {11: 120}, line, f"name:{k}", " ".join(NAMES[k]), least=0.62)

    def shouted(self, n: float, beat: float, line: int, colors: tuple, k: int):
        """The word WORDS allows, big, on its beat; the green light when there is no page."""
        word = self.said(line)
        if word:
            trim = m.sheets((-262, 262), colors[1]) if k == 0 else m.rays_round(8, colors[1], 250, 332)
            self.pic(n, beat, "One word, on its beat", block((word,), (colors[0],), 270, 230) + trim, {11: 150}, line, "word", word, least=0.6)
        else:
            self.icon(n, beat, "street_signal", 0, (colors[0], colors[1], colors[1]), "Go", line)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.2, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the bass and the cracks."""
        scenes = struck((0, .3125, .625, 1, 1.375, 1.7), specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, Y, MG, B, R, C = m.WHITE, m.GOLD, m.GREEN, m.BLUE, m.RED, m.CYAN


def _water(s: Score) -> None:
    """Bars 0-7: a guitar. Eyes on the water; three shouts, three boxes; the snout; the crocodile stands up."""
    s.dark(-1.0, "dark")
    s.icon(0, 2, "pond_eyes", 0, NIGHT, "Two eyes on the water", None, 280)
    s.icon(1, 2, "pond_eyes", 1, NIGHT, "They look the other way", None, 280)
    s.named(2, 1.4, 0, ("blue", "white", "cyan"), 0)
    s.icon(3, 2.4, "pond_eyes", 2, ("green", "blue", "white"), "A snout comes up", None, 300, {11: 130})
    s.named(4, 1.6, 1, ("cyan", "white", "blue"), 1)
    s.icon(5, 2.4, "jaca_jaws", 0, ("green", "white", "yellow"), "The jaws, shut", None, 270, {11: 120})
    s.named(6, 1.6, 2, ("green", "white", "yellow"), 2)
    s.icon(7, 2.4, "jaca_strut", 0, JACA, "He stands up, in his cap", None, 300, {11: 120})


def _love_song(s: Score) -> None:
    """Bars 8-15, haze: pavement waves and lone beams that answer each other, blue and white. Then a riser."""
    s.haze(8, 0.8, "ceiling_and_floor", ("blue", "cyan"), "Haze: sea and sky", 3)
    s.pic(9, 0.8, "Haze: the pavement by the sea, three long waves", pavement(3, ("blue", "white", "blue")), {7: 138, 11: 200}, 4, "haze:pavement")
    s.pic(10, 1.4, "Haze: one beam calls", m.segs([((-330, -330), (120, 330))], "white"), {8: 160}, None, "haze:call")
    s.pic(11, 1.4, "Haze: one beam answers", m.segs([((330, -330), (-120, 330)), ((330, -330), (40, 330))], "cyan"), {8: 160}, None, "haze:answer")
    s.haze(12, 0.9, "laser_harp", ("blue", "white"), "Haze: a harp of beams", 5)
    s.haze(13, 1.0, "scissor_planes", ("cyan", "blue"), "Haze: blades of light, closing like jaws", 6)
    s.pic(13, 3.3, "Haze: the pavement again, four waves and rising", pavement(4, ("blue", "cyan"), 0.25), {7: 158, 11: 230}, None, "haze:pavement")
    s.rise(14, 2.1, 3.3, lambda i: m.spec((m.LINE, m.VEE, m.HOURGLASS, m.STAR8)[min(3, i // 2)], color=(B, W, MG)[i % 3], rotate=(64 - 7 * i) % 65, zoom=205, vmove=(220, 0)[i % 2]), "RISER: the jaws of light open, faster and faster")


def _verse_one(s: Score) -> None:
    """Bars 16-35: a thing for every line, the lists on the cracks between them. Green and gold."""
    s.drop(16, [m.spec(m.STAR12, color=MG, rotate=240), m.spec(m.BOX, color=W, hmove=236), m.spec(m.LINE, color=W, rotate=246, vmove=240), m.spec(m.RING, "arcs", color=MG, size=90, rotate=220), m.spec(m.WEDGES, color=Y, rotate=244, zoom=205), m.spec(m.STAR8, color=MG, rotate=248)],
           "DROP 1: the boom, and the drums under it")

    s.icon(16, 2.2, "weekend_page", 1, ("white", "green", "yellow"), "A week, and its last two days burst", 7, 300, {8: 170})
    s.title(17, 1.2, 0, 9)
    s.beams(18, 0, "wall_of_sound", MG, W, 2)
    s.icon(18, 2.0, "bow_or_bell", 0, GOLDEN, "A bow?", 10, 300, {11: 170})
    s.icon(19, 0.0, "bow_or_bell", 1, ("yellow", "white", "white"), "Or a bell?", 10, 300, {11: 190})
    s.icon(19, 2.0, "jaca_strut", 1, JACA, "The crocodile, dancing", 11, 315, {8: 172})
    s.shirt(20, 0.0, 11)
    s.icon(20, 2.0, "dazzled_eyes", 1, ("white", "green", "yellow"), "Eyes with stars in them", 12, 315, {11: 205})
    s.beams(21, 0.5, "headlamps", Y, W, 2.1)
    s.icon(21, 2.7, "racket_rally", 1, ("green", "white", "yellow"), "A racket, swung", 13, 305, {11: 190})
    s.icon(22, 0.65, "tin_roof_cats", 0, ("yellow", "blue", "white"), "Cats on a tin roof", 14, 305, {11: 160})
    s.beams(22, 3, "scales", MG, W, 2.1)
    s.icon(23, 1.1, "jaca_quad", 1, JACA, "The crocodile does a wheelie", 15, 315, {11: 190})
    s.icon(23, 3.1, "wide_gates", 1, ("white", "green", "yellow"), "The gates fly open", 15, 305, {8: 168})
    s.icon(24, 1.3, "jaca_book", 1, ("white", "green", "yellow"), "A book, and who is in it", 16, 295, {11: 165})
    s.beams(25, 0, "snap", MG, W, 2)
    s.icon(25, 2.1, "jaca_heart", 1, ("green", "white", "yellow"), "Room for one in this heart", 17, 305, {8: 168})
    s.icon(26, 0.8, "life_contract", 0, ("white", "green", "yellow"), "A contract", 18, 295, {11: 140})
    s.icon(26, 2.8, "life_contract", 1, ("white", "green", "yellow"), "Signed, for life", 18, 295, {8: 162})
    s.beams(27, 1.3, "pipas", Y, MG, 2.2)
    s.icon(27, 3.6, "shirt_rail", 0, ("green", "white", "yellow"), "The trade: a rail of shirts", 19, 305, {11: 180})
    s.icon(28, 1.6, "eastern_train", 0, ("white", "green", "yellow"), "The train out east", 20, 295, {11: 155})
    s.icon(28, 3.6, "street_megaphone", 1, ("yellow", "green", "white"), "A shout", 20, 310, {11: 215})
    s.beams(29, 2, "rockets", MG, Y, 2)
    s.icon(30, 0.0, "hill_of_houses", 1, ("green", "yellow", "white"), "Fireworks over the hill", 21, 310, {11: 165})
    s.icon(30, 2.2, "jaca_maze", 0, ("green", "white", "yellow"), "Into the maze", 22, 305, {11: 115})
    s.beams(31, 0.6, "corridors", MG, W, 2.2)
    s.icon(31, 2.8, "shirt_rail", 1, ("yellow", "white", "green"), "The rail again, pushed along", 23, 305, {8: 170})
    s.icon(32, 0.65, "eastern_train", 1, ("white", "green", "yellow"), "The train at full speed", 24, 315, {11: 200})
    s.beams(32, 3, "teeth", MG, Y, 2.1)
    s.icon(33, 1.1, "roof_pipa", 0, ("yellow", "white", "green"), "A kite over the roofs", 25, 305, {11: 185})
    s.icon(33, 3.1, "roof_pipa", 1, ("yellow", "white", "green"), "It swings the other way", 25, 305, {11: 195})
    s.icon(34, 2.2, "jaca_maze", 1, ("green", "white", "yellow"), "Half way through the maze", 26, 305, {11: 120})
    s.icon(35, 0.2, "jaca_maze", 2, ("green", "white", "yellow"), "Out at the other side", 26, 305, {11: 120})


def _hook(s: Score) -> None:
    """Bars 36-47: palms, the letter, three charges and three bites; then the letter alone, seven ways, going out."""
    s.drop(36, [m.spec(m.VEE, color=MG, rotate=16, zoom=210), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.LINE, color=W, rotate=248, vmove=244), m.spec(m.HOURGLASS, color=MG, rotate=232, zoom=205), m.spec(m.SAW_RING, "arcs", color=Y, rotate=250), m.spec(m.WEDGES, color=W, rotate=240)],
           "DROP 2: the jaws of light, wide open")

    s.icon(36, 2.2, "jaca_palms", 0, ("yellow", "white", "green"), "Open palms, up", 27, 310, {11: 180})
    s.letter(37, 0.2, 0, 27)
    s.haze(37, 2.7, "triangle_corridor", ("green", "white"), "Haze: a corridor of light, its walls turning", 27, {8: 200})
    s.icon(38, 1.0, "jaca_charge", 0, JACA, "Here he comes", 28, 310, {11: 180})
    s.icon(38, 3.0, "jaca_charge", 1, JACA, "Closer", 28, 330, {11: 205})
    s.icon(39, 1.6, "jaca_jaws", 2, JACA, "Wide open", 28, 325, {11: 170}, "posts")
    s.icon(40, 0, "jaca_jaws", 4, JACA, "SNAP", 28, 335, {11: 215})
    s.beams(40, 3, "teeth", MG, W, 2, 1)
    s.icon(41, 1.0, "jaca_leaper", 1, ("green", "white", "yellow"), "Somebody dives out of the way", 29, 325, {11: 195})
    s.icon(42, 0, "bitten_things", 0, ("green", "white", "yellow"), "SNAP: his cap", 29, 310, {11: 215}, "corners")
    s.beams(42, 3, "scales", Y, W, 2, 1)
    s.icon(43, 1.0, "jaca_troop", 0, ("green", "white", "yellow"), "Now there are three of them", 30, 330, {11: 205})
    s.icon(44, 0, "bitten_things", 1, ("yellow", "white", "green"), "SNAP: a corner of the speaker", 30, 315, {11: 215})
    for k, (n, beat) in enumerate(LETTERS):
        s.letter(n, beat, k, 31 + min(2, (k + 1) // 2))


def _alone(s: Score) -> None:
    """Bars 48-49: a shout, a voice with nothing under it."""
    s.icon(48, 0.5, "jaca_jaws", 2, ("yellow", "white", "green"), "The roar", 34, 320, {11: 225}, "posts")
    s.icon(48, 3.4, "barber_comb", 0, ("white", "green", "yellow"), "The barber's pole and a comb", 36, 295, {8: 162})


def _verse_two(s: Score) -> None:
    """Bars 50-65: gold, white and blue-green; brisker than the first verse."""
    s.drop(50, [m.spec(m.WEDGES, color=Y, rotate=240, zoom=205), m.spec(m.BARS, color=W, hmove=242), m.spec(m.X, color=W, rotate=250), m.spec(m.DIAMOND, color=Y, rotate=226, hmove=230), m.spec(m.SUN, "arcs", color=MG, rotate=250), m.spec(m.STAR12, color=W, rotate=246)],
           "DROP 3: gold")

    s.icon(50, 2.2, "plain_trainer", 1, ("white", "yellow", "green"), "A running shoe, off the ground", 36, 305, {11: 195})
    s.title(51, 1.3, 1, 37)
    s.icon(52, 1.0, "jaca_jaws", 2, ("green", "white", "yellow"), "The big crocodile", 38, 338, {11: 190}, "posts")
    s.icon(52, 3.0, "jaca_key", 0, ("green", "white", "yellow"), "A gold key, and whose head is on it", 38, 305, {8: 172})
    s.icon(53, 1.1, "soft_roof_car", 1, ("yellow", "white", "green"), "The roof is down, and there he is", 39, 315, {11: 175})
    s.beams(53, 3.4, "boomers", Y, W, 2)
    s.icon(54, 1.6, "looping_dart", 1, ("white", "cyan", "yellow"), "A paper plane loops the loop", 40, 310, {11: 205})
    s.beams(55, 0, "propellers", Y, W, 3)
    s.mars(55, 3.0, 41)
    s.icon(56, 1.2, "jaca_phone", 1, ("green", "white", "yellow"), "He comes out of the phone", 42, 305, {8: 168})
    s.beams(57, 0, "lanterns", MG, W, 2)
    s.icon(57, 2.0, "jaca_strut", 2, ("yellow", "white", "green"), "Dancing in gold", 43, 315, {8: 180}, "corners")
    s.icon(58, 0.6, "racket_rally", 2, ("green", "white", "yellow"), "The racket is hung on its nail", 44, 295, {11: 160})
    s.beams(58, 3, "seafront", MG, W, 2.4)
    s.logo(59, 1.4, "knot_viewfinder", ("yellow", "white"), {8: 182}, 44)
    s.beams(60, 0, "wall_of_sound", Y, W, 2, 2)
    s.icon(60, 2.1, "jaca_bow", 1, ("green", "white", "yellow"), "A bow suits him", 45, 305, {11: 175})
    s.builtin(61, 1.2, 45)
    s.icon(62, 2.6, "jaca_lounger", 1, ("green", "white", "yellow"), "Feet up, under a parasol", 46, 305, {11: 150})
    s.icon(63, 1.0, "truth_mic", 1, ("white", "green", "yellow"), "A microphone, telling the truth", 47, 305, {8: 172}, "posts")
    s.beams(64, 0, "corridors", Y, W, 2, 1)
    s.icon(64, 2.1, "who_walks_whom", 0, ("green", "white", "yellow"), "Out for a walk", 48, 310, {11: 160})
    s.icon(65, 0.4, "jaca_strut", 3, ("green", "white", "yellow"), "Arms folded: he is not having it", 48, 320, {11: 165}, "corners")
    s.beams(65, 3, "teeth", MG, W, 2)


def _stop_go(s: Score) -> None:
    """Bars 66-69: the drums are out. Go, go, stand still; the crew sets off; a riser."""
    go, halt = ("green", "white", "white"), ("red", "white", "white")
    s.icon(66, 1.1, "street_signal", 0, go, "Green: go", 49, 300, {11: 140})
    s.icon(66, 3.1, "street_signal", 1, halt, "Red: nobody move", 49, 300, {11: 110})
    s.icon(67, 1.1, "street_signal", 0, go, "Green", 49, 315, {11: 170})
    s.icon(67, 3.1, "street_signal", 1, halt, "Red", 49, 315, {11: 110})
    s.rise(68, 2.0, 3.4, lambda i: m.spec((m.SIDES, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(MG, W, Y)[i % 3], rotate=(64 - 8 * i) % 65, zoom=212, hmove=(226, 0)[i % 2]), "RISER: the walls of the street close in")


def _crew(s: Score) -> None:
    """Bars 70-81: the drums again; go and stop, the crew through the city, a collar, and who is walking whom."""
    halt = ("red", "white", "white")
    s.drop(70, [m.spec(m.STAR8, color=MG, rotate=248), m.spec(m.RAILS, color=W, vmove=246), m.spec(m.LINE, color=W, rotate=250), m.spec(m.OCTAGON, color=MG, rotate=230, zoom=200), m.spec(m.STAR12, color=W, rotate=246), m.spec(m.FAN5, color=MG, rotate=242, hmove=226)], "DROP 4: go")
    s.shouted(70, 2.2, 51, ("green", "white"), 0)
    s.icon(71, 0.2, "street_signal", 1, halt, "Red", 51, 325, {11: 110})
    s.beams(71, 3, "rockets", MG, W, 2.2, 1)
    s.icon(72, 1.2, "jaca_troop", 0, ("green", "white", "yellow"), "The crew comes down the street", 52, 330, {11: 185})
    s.icon(72, 3.2, "jaca_troop", 1, ("yellow", "white", "green"), "In step", 52, 335, {11: 205})
    s.icon(73, 1.4, "baile_stack", 2, ("yellow", "white", "green"), "The tower, three boxes high", 52, 305, {11: 215}, "posts")
    s.beams(74, 0, "boomers", MG, W, 2, 1)
    s.shouted(74, 2.0, 53, ("yellow", "white"), 1)
    s.icon(75, 0.2, "street_signal", 1, halt, "Red again", 53, 325, {11: 110})
    s.beams(75, 3, "scales", MG, Y, 4)
    s.builtin(76, 3.0, 54)
    s.icon(78, 1.4, "tagged_collar", 0, ("yellow", "white", "green"), "A big collar", 55, 305, {11: 175})
    s.logo(78, 3.6, "knot_hexagon", ("yellow", "white"), {8: 185}, 55)
    s.beams(79, 2, "headlamps", Y, W, 3.2, 2)
    s.icon(80, 1.2, "who_walks_whom", 1, ("green", "white", "yellow"), "The crocodile walks a man, at a run", 56, 325, {11: 185})
    s.rise(81, 0, 1.45, lambda i: m.spec((m.VEE, m.WEDGES)[i % 2], color=(MG, W)[i % 2], rotate=(16, 230)[i % 2], zoom=215), "RISER: the jaws open")


def _peak(s: Score) -> None:
    """Bars 82-89: the only rainbow. No rap, everything playing: he dances, the wall shakes, the three names come round again."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(82, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.BOX, color=six[1], rotate=232, zoom=205), m.spec(m.WEDGES, color=six[2], rotate=214, zoom=205), m.spec(m.PETALS, "arcs", color=six[3], rotate=246), m.spec(m.SUN, "arcs", color=six[4], rotate=250), m.spec(m.STAR8, color=six[5], rotate=250)],
           "PEAK: every colour at once")
    s.icon(82, 2.1, "jaca_strut", 1, SIX, "He dances, a colour a limb", None, 320, {8: 198}, "corners")
    s.beams(83, 0.5, "wall_of_sound", W, W, 2.2, 1)
    s.icon(83, 2.8, "baile_stack", 3, SIX, "The tower, its cones right out", None, 320, {8: 205})
    s.named(84, 1.9, 0, SIX, 57)
    s.beams(85, 0.6, "lanterns", W, W, 2.2, 2)
    s.icon(85, 2.8, "jaca_strut", 2, SIX, "And the other way", None, 320, {8: 205}, "posts")
    s.named(86, 1.9, 1, SIX, 58)
    s.beams(87, 0.6, "scales", W, W, 2.4, 1)
    s.icon(87, 3.0, "hill_of_houses", 1, SIX, "Fireworks over the hill, every colour", None, 325, {8: 186})
    s.named(88, 2.6, 2, SIX, 59)
    s.logo(89, 1.2, "knot_rainbow", SIX, {8: 205})


def _empty_street(s: Score) -> None:
    """Bars 90-98: one last boom; the letter on the bar line; the MCs, the title, and the eyes go under."""
    s.rainbow = False
    s.play(90, 0, struck((0, 1.3), [m.spec(m.RING, "arcs", color=MG, size=40, rotate=220, hmove=226), m.spec(m.VEE, color=W, rotate=16, zoom=200)], 4), "The last boom goes down the street", "list:last_boom")
    s.letter(91, 0, 0, 60)
    for k, (n, colors) in enumerate(((92, ("green", "white", "yellow")), (94, ("yellow", "white", "green")))):
        rows = block(MCS[k], (colors[0], colors[1]), 150, 300)
        s.pic(n, 0, f"Credit: {' '.join(MCS[k])}", rows + _lines([[[-320 + 80 * i, -262 + (22 if (i + k) % 2 else -14)] for i in range(9)]], "blue"), {11: 115}, 61 + k, "credit", " ".join(MCS[k]))
    s.title(96, 0, 2)
    s.icon(97, 3.2, "pond_eyes", 3, NIGHT, "The eyes go under", None, 270, {11: 120})
    s.dark(bar(98, 3.2), "dark, and still water")


PARTS = (_water, _love_song, _verse_one, _hook, _alone, _verse_two, _stop_go, _crew, _peak, _empty_street)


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
