"""Sundress, A$AP Rocky: the story told in laundry. A dress slips off a washing line, and a shirt watches it go.

    .venv/bin/python -m shows.tracks.sundress             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.sundress --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.sundress --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.sundress --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/sundress.mp3, 158.206 s decoded, the row's own length)
  Tempo    125.00 BPM. Combs over the low end, the snare band and the hats all fit it, and the kick fit gives 125.003.
  Bar one  0.204 s, so bar n starts at 0.204 + 1.92 n. The low end comes in on the line at bar 8 (15.56 s), leaves on it at 76
           (146.12 s), and the kick's rise sits within 0.02 beats of the line in every bar from 44 to 58.
  Drums    Two parts. THE LINE (bars 8-42, 60-75): kick on all four beats, the last one softer, bass on 1.5, 2.5 and 3.5. THE STREET
           (bars 44-58): one long low note on 0, a second kick on 3, bass on 1.5, 2.5 and 3.5; in 47, 51 and 55 the kick is on 1.5 too.
           The lists change on those hits.
  Holes    No low end in bars 0-7. No kick in 26-27, nor in 43 after its first beat. Bar 59 has none at all, and from its beat 2 there is
           only a held voice: the biggest drop is 60. The real drops are 8, 28, 44 and 60. The band stops dead at 76; the tail rings to 153.
  Voice    Read off spectrograms. The refrain is the same recording three times (8, 28, 60): its held notes start 1:3.1, 2:1.1, 5:3.1 and
           6:1.1 after its first bar. In verse 1 the held word of each line is on beat 1.1 of every even bar. In verse 2 the rhyme is on beat
           1.6. A timed page's own marks are up to a beat out, so they are not used. Not certain: the intro (half a beat), bars 58-59 (same).

  bars     what is heard                      what is seen
  0-7      the tune alone, a voice            MORNING, white and blue. One bare line; a dress and a shirt on it; a peg gives; she is gone
  8-15     DROP 1: the refrain                YELLOW. She falls: into two left oven mitts, then into the arms of a cactus
  16-27    verse 1, sung                      NOON, blue and yellow. The garden: a sundial, a weathercock, a signpost, a needle, a blind, a
                                              watering can. The kick goes: RISER
  28-35    DROP 2: the refrain                WHITE AND YELLOW. The town clock has too many hands; a snowman in July. Flowers (built-in)
  36-43    the sample sings alone             HAZE ONLY: the wind, and long afternoon shadows. RISER
  44-59    DROP 3: verse 2, rapped            NIGHT, blue, white and yellow windows. A thing for every line: lanterns, bags, tiny washing, a
                                              seesaw, a tin-can telephone, a wall going up again, an empty suit, a bicycle; the shirt laughs
  60-75    DROP 4: the refrain, all of it     PEAK, THE ONLY RAINBOW. The whole wash is out, and everything on the line dances
  76-80    the tail                           The artist, then the title in handwriting; the bare line again; dark

THE CAST is clothes with nobody in them. She is a sundress (yellow), he is a shirt (blue), the other one is a suit still on its hanger.
THE MOTIF is a sunflower: a shoot in the intro, a bud in drop 1, watered in verse 1, half open in drop 2, wilting in verse 2, a field of them at
the peak. The washing line runs under all of it, and the show begins and ends on it bare.
A LINE THAT KEEPS COMING BACK: the refrain has two jokes, a pair of hands and a man, and both are new each time (`_hands`, `_man`).
THE TITLE is drawn four ways: pegged out letter by letter, on a swing tag, in every colour, and in handwriting.
COLOUR: three at most, but for PEAK to CALM. TYPE: Futural, and Script for the one short word at the end. Words only ever bend.
WORDS: the page is optional, read at runtime; WORDS lets two plain words through by digest. Pictures and times are the same without it.
Lines about gangs, sex or harm get a snapshot, a telephone, a flower that wilts. No size pulse anywhere.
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

TITLE = "Sundress"
ARTIST = "A$AP Rocky"
AUDIO = "music/sundress.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "sundress-lyrics.txt"
DURATION = 158.206

BPM = 125.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.204
END = 80                                      # the tail has rung out
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "morning"), (8, "drop 1: the refrain"), (16, "verse 1: the garden"), (26, "the kick goes"), (28, "drop 2: the refrain"), (36, "haze: the wind"),
            (44, "drop 3: the town at night"), (52, "the town: thinking"), (60, "drop 4: RAINBOW"), (68, "the whole wash"), (76, "credits"))
DROPS = (8, 28, 44, 60)
FULL = ((8, 16), (28, 36), (44, 76))           # the bars with the drums in full
PEAK, CALM = 60, 76                           # the rainbow starts on one of these bar lines and is over by the other
STREET = (44, 60)                             # the bars that play the other drum part
_seeded = random.Random("sundress")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {34.8: ("prog:animation_a:42", 6.8), 72.15: ("prog:animation_b:8", 7)}      # bar: (flowers / a dancer with sparks, how many beats)
WORD, MAKER = "SUNDRESS", "A$AP ROCKY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DAY, NOON, DAWN, NIGHT = ("yellow", "cyan", "white"), ("cyan", "yellow", "white"), ("white", "cyan", "yellow"), ("blue", "yellow", "white")
PAIR = ("yellow", "cyan", "white")            # she is role 0, he is role 1, everything else is white


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  haze: the wind' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_REFRAIN = ((0, 2.4), (2, 1.1), (4, 2.6), (6, 1.1))                       # after the refrain's first bar
_SAMPLE = ((8, 0.6), (9, 0.6), (10, 1.1), (12, 0.6), (13, 0.6), (14, 1.1))
ONSETS = ((1, 0.1), (2, 1.0), (4, 2.1), (5, 1.5), (6, 3.0),
          *((8 + n, b) for n, b in _REFRAIN),
          (16, 0.6), (17, 2.7), (17, 3.1), (19, 3.3), (21, 0.5), (21, 3.1), (23, 3.4), (25, 1.5), (25, 3.0),
          *((28 + n, b) for n, b in _REFRAIN + _SAMPLE),
          (44, 0.0), (45, 2.5), (46, 2.6), (47, 2.5), (48, 2.6), (49, 2.4), (50, 2.7), (51, 2.6), (52, 1.8), (53, 2.9), (54, 2.9), (55, 2.3), (56, 2.0), (57, 2.6),
          (58, 1.5), (59, 0.3),
          *((60 + n, b) for n, b in _REFRAIN + _SAMPLE))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {12: (3, "e259202cf023"), 35: (-1, "9fe5e0a43712")}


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


# --- the cast: clothes with nobody in them (strokes in a box of -100..100, y up) ---------------------------------------------------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _heart(x: float = 0, y: float = 0, s: float = 1.0) -> list:
    return [[x + s * a, y + s * b] for a, b in ((0, -88), (-80, 2), (-92, 40), (-62, 76), (-26, 72), (0, 42), (26, 72), (62, 76), (92, 40), (80, 2), (0, -88))]


def frock(x: float = 0, y: float = 0, s: float = 1.0, wind: float = 0, turn: float = 0, role: int = 0, trim: int = 2, plain: bool = False) -> list:
    """The sundress: two straps, a fitted top, a full skirt. `wind` throws the skirt to one side. plain: seven points, for a small one."""
    blow = lambda pts: [[px + wind * 62 * max(0, (60 - py) / 134) ** 1.4, py + abs(wind) * 26 * max(0, (0 - py) / 74) ** 1.5] for px, py in pts]       # noqa: E731
    if plain:
        return _all([(role, blow([[-22, 74], [0, 56], [22, 74], [16, 8], [56, -70], [-56, -70], [-16, 8], [-22, 74]]))], scale=s, turn=turn, dx=x, dy=y)
    hem = [[62, -72], [40, -62], [20, -76], [0, -64], [-20, -76], [-40, -62], [-62, -72]]
    out = [(role, blow([[-28, 54], [-13, 61], [0, 50], [13, 61], [28, 54], [19, 8], *hem, [-19, 8], [-28, 54]])), (role, [[-25, 55], [-19, 88]]), (role, [[25, 55], [19, 88]]),
           (trim, blow([[-19, 8], [19, 8]])), (trim, blow([[-8, 0], [-16, -30], [-20, -58]])), (trim, blow([[8, 0], [16, -30], [20, -58]]))]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def tee(x: float = 0, y: float = 0, s: float = 1.0, arms: str = "dd", turn: float = 0, role: int = 1, trim: int = 2, plain: bool = False) -> list:
    """The shirt. arms: left then right, each (d)own, (o)ut or (u)p. plain: no buttons."""
    sleeve = {"d": ([44, 64], [80, 12], [58, 2]), "o": ([44, 66], [98, 58], [96, 32]), "u": ([40, 66], [76, 104], [94, 84])}
    left, right = ([[-px, py] for px, py in sleeve[arms[0]]], [list(p) for p in sleeve[arms[1]]])
    out = [(role, [[-16, 74], *left, [-40, 28], [-40, -72], [40, -72], [40, 28], *right[::-1], [16, 74], [0, 56], [-16, 74]])]
    return _all(out + ([] if plain else [(trim, [[0, 56], [0, -72]])]), scale=s, turn=turn, dx=x, dy=y)


def suit(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, role: int = 1, trim: int = 2, hook: bool = True) -> list:
    """The other one: a suit, still on its hanger."""
    out = [(role, [[-14, 70], [-50, 58], [-70, -24], [-52, -28], [-41, 16], [-46, -80], [46, -80], [41, 16], [52, -28], [70, -24], [50, 58], [14, 70], [0, 2], [-14, 70]]),
           (trim, [[0, 58], [-7, 26], [0, 10], [7, 26], [0, 58]]), (role, [[0, 2], [0, -80]])]
    return _all(out + ([(trim, [[-14, 70], [0, 82], [0, 92], [9, 99], [0, 108], [-9, 101]])] if hook else []), scale=s, turn=turn, dx=x, dy=y)


def cord(y: float = 84, sag: float = 8, role: int = 2, wide: float = 104) -> tuple:
    return role, [[-wide, y], [-wide / 2, y - sag * 0.75], [0, y - sag], [wide / 2, y - sag * 0.75], [wide, y]]


def peg(x: float, y: float, role: int = 2, s: float = 1.0) -> tuple:
    return role, [[x - 5 * s, y - 13 * s], [x, y + 11 * s], [x + 5 * s, y - 13 * s]]


# --- the pictures: role 0 the thing, 1 its partner, 2 a third colour --------------------------------------------------------------------

def _line_frock(k: int = 0) -> list:
    """The dress on the line: hanging, blown one way, blown the other."""
    return [cord(90, 6), peg(-17, 84), peg(17, 84), *frock(0, -4, 0.98, (0.12, 1.0, -1.0)[k % 3], trim=1)]


def _two_on_a_line(k: int = 0) -> list:
    """The dress and the shirt side by side; then a sleeve round her."""
    k %= 2
    return [cord(84, 6), *[peg(x, 76) for x in (-60, -36, 36, 60)], *frock(48, 4, 0.8, (0.1, -0.5)[k]), *tee(-48, 8, 0.86, ("dd", "do")[k])]


def _peg_gives(k: int = 0) -> list:
    """One peg has gone and the dress hangs by a strap; then it is off, and the peg is left."""
    if k % 2:
        return [cord(84, 10), peg(-50, 76), *frock(34, -14, 0.92, 1.0, -34, trim=1), *[(1, [[x, y], [x + 34, y + 10]]) for x, y in ((-92, 14), (-78, -16), (-94, -46))]]
    return [cord(90, 14), peg(-4, 78), *frock(20, -10, 0.94, 0.5, 24, trim=1), (1, [[54, 78], [62, 54]]), (1, [[70, 74], [84, 56]])]


def _shirt_left(k: int = 0) -> list:
    """The shirt on its own, two empty pegs beside it; then its sleeve reaching for them."""
    k %= 2
    return [cord(84, 6), peg(-62, 77), peg(-36, 76), peg(34, 76, 0), peg(60, 77, 0), *tee(-48, 6, 0.9, ("dd", "do")[k]), *([peg(48, 14, 0, 1.3)] if not k else [(0, [[56, 40], [72, 46]]), (0, [[56, 22], [74, 20]])])]


def _she_falls(k: int = 0) -> list:
    """The dress coming down: tipping, upside down, and at last hanging from a parasol, in no hurry."""
    k %= 3
    if k == 2:
        return [(1, [*_arc(0, 26, 92, 70, 180, 0, 10), [62, 16], [31, 26], [0, 16], [-31, 26], [-62, 16], [-92, 26]]), (1, [[0, 96], [0, 4]]), *frock(0, -52, 0.56, 0.5), *[(2, [[x, y], [x, y + 24]]) for x, y in ((-72, -50), (72, -30), (-60, -96), (66, -86))]]
    x, y, turn = ((-14, 16, -52), (14, -14, -165))[k]
    return [*frock(x, y, 0.88, (0.9, -0.7)[k], turn), *[(1, [[a, b], [a, b + 34]]) for a, b in (((-86, 40), (74, 60), (92, 4)) if k == 0 else ((-84, 50), (-66, 14), (80, 56), (90, 14)))], (1, [[-100, -98], [100, -98]])]


def _mitten(x: float, y: float, s: float = 1.0, turn: float = 0, role: int = 1, flip: int = 1) -> list:
    """A padded oven mitt: a wide round palm and a thumb."""
    out = [(role, [[-26, -58], [-30, -8], [-52, 12], [-54, 34], [-36, 38], [-28, 22], [-26, 48], [-10, 68], [14, 68], [30, 48], [30, -8], [26, -58], [-26, -58]]), (role, [[-27, -40], [27, -40]])]
    return _all([(r, [[flip * a, b] for a, b in p]) for r, p in out], scale=s, turn=turn, dx=x, dy=y)


def _odd_mitts(k: int = 0) -> list:
    """Two left oven mitts and the dress coming down between them; then they have got her."""
    if k % 2:
        return [*_mitten(-54, -10, 1.0, -30), *_mitten(58, -10, 1.0, 26), *frock(0, 26, 0.6, 0.3, plain=True), *[(2, _ray(0, 30, d, 72, 92)) for d in (60, 90, 120)]]
    return [*_mitten(-58, -30, 0.95, 16), *_mitten(62, -30, 0.95, -4), *frock(0, 56, 0.52, 0.6, -20, plain=True), *[(2, [[x, 78], [x, 98]]) for x in (-34, 38)]]


def _cactus(k: int = 0) -> list:
    """A cactus in a pot with its arms out; then with the dress on one of them, and prickles."""
    k %= 2
    trunk = [[-19, -52], [-19, -14], [-46, -14], [-60, 2], [-60, 38], [-42, 38], [-42, 8], [-19, 8], [-19, 62], [0, 84], [19, 62], [19, 22], [42, 22], [42, 52], [60, 52], [60, 16], [46, 0], [19, 0], [19, -52]]
    out = [(0, trunk), (1, [[-34, -52], [34, -52], [26, -96], [-26, -96], [-34, -52]])]
    if k:
        return _all(out, dx=-22) + [*frock(46, 20, 0.58, 0.8, 0, role=1, plain=True), *[(2, _ray(46, 20, d, 58, 76)) for d in (20, 60, -20)], (2, [[-30, 40], [-22, 34]]), (2, [[-22, 40], [-14, 34]])]
    return out + [(2, [[x, y], [x + 6, y + 8]]) for x, y in ((-8, 40), (4, 14), (-6, -16), (6, -40))] + [(2, _arc(0, 92, 12, 10, -30, 210, 6))]


def _flower(x: float, y: float, r: float, petals: int = 12, turn: float = 0, eye: int = 7, roles: tuple = (0, 1)) -> list:
    """A sunflower's face: a ring of pointed petals round a dark eye."""
    ring = [[x + (r if i % 2 else r * 0.62) * math.cos(math.radians(turn + 180 * i / petals)), y + (r if i % 2 else r * 0.62) * math.sin(math.radians(turn + 180 * i / petals))] for i in range(2 * petals + 1)]
    return [(roles[0], ring), (roles[1], _arc(x, y, r * 0.42, r * 0.42, 0, 360, eye))]


def _sunflower(k: int = 0) -> list:
    """The motif: 0 a shoot, 1 a bud, 2 half open, 3 wide open, 4 wilting."""
    k %= 5
    soil = (1, [[-60, -92], [-30, -84], [30, -84], [60, -92]])
    if k == 0:
        return [soil, (2, [[0, -84], [2, -40], [-4, -4]]), (2, [[-4, -4], [-44, 24], [-52, 2], [-4, -4]]), (2, [[-4, -4], [26, 40], [48, 18], [-4, -4]]), (0, _arc(62, 62, 22, 22, 0, 360, 9)), *[(0, _ray(62, 62, d, 30, 42)) for d in (180, 225, 270)]]
    leaves = [(2, [[0, -44], [-34, -22], [-58, -38], [-30, -54], [0, -44]]), (2, [[0, -58], [32, -34], [58, -48], [32, -66], [0, -58]])]
    if k == 1:
        return [soil, (2, [[0, -84], [2, 26]]), *leaves, (2, [[2, 26], [-26, 40], [-24, 66], [2, 26], [28, 40], [26, 66], [2, 26]]), (0, [[-20, 58], [-12, 86], [2, 98], [16, 86], [22, 58]])]
    if k == 2:
        return [soil, (2, [[0, -84], [0, 14]]), *leaves, (0, [[-28, 26], [-58, 56], [-30, 58], [-36, 92], [-10, 74], [2, 100], [14, 74], [38, 92], [32, 58], [60, 56], [28, 26]]), (1, _arc(0, 30, 28, 18, 0, 360, 8))]
    if k == 3:
        return [soil, (2, [[0, -84], [0, -8]]), *leaves, *_flower(0, 42, 56, 12)]
    droop = [[0, -84], [-4, 10], [12, 44], [38, 46], [50, 24]]
    return [soil, (2, droop), (2, [[-2, -34], [-30, -46], [-40, -76]]), (2, [[-2, -20], [20, -34], [26, -62]]), (0, [[30, 14], [22, -12], [38, 0], [42, -26], [54, -2], [70, -22], [72, 4], [88, -4], [74, 22]]), (1, _arc(52, 14, 22, 12, 0, 360, 7)), *[(0, [[x, -80], [x + 10, -76]]) for x in (44, 70)]]


def _dial(k: int = 0) -> list:
    """A sundial on its post: a short shadow, then a long one right across the lawn."""
    k %= 2
    out = [(0, _arc(0, 10, 86, 34, 0, 360, 16)), (0, [[-24, -26], [-16, -92], [16, -92], [24, -26]]), (2, [[-14, 10], [30, 66], [30, 10], [-14, 10]]), *[(0, [[70 * math.cos(math.radians(a)), 10 + 27 * math.sin(math.radians(a))], [80 * math.cos(math.radians(a)), 10 + 31 * math.sin(math.radians(a))]]) for a in (20, 90, 160, 215, 270, 325)]]
    return out + ([(1, [[-14, 10], [-104, -30], [-98, -44], [30, 10]]), (1, _arc(82, 82, 14, 14, 0, 360, 7))] if k else [(1, [[-14, 10], [-46, 2], [30, 10]]), (1, _arc(-20, 88, 14, 14, 0, 360, 7))])


def _cockerel(k: int = 0) -> list:
    """A weathercock: swung one way, then made up its mind the other way."""
    s = (1, -1)[k % 2]
    bird = [[-22, 16], [-48, 30], [-80, 38], [-60, 50], [-86, 66], [-58, 68], [-66, 92], [-36, 74], [-20, 50], [4, 46], [20, 58], [24, 80], [20, 97], [31, 88], [38, 100], [44, 87], [55, 92], [50, 77], [66, 69], [49, 63], [44, 42], [26, 18], [-22, 16]]
    arrow = [[-92, -6], [92, -6], [70, 10], [92, -6], [70, -22]]
    out = [(1, [[s * a, b] for a, b in bird]), (0, [[s * a, b] for a, b in arrow]), (0, [[0, 16], [0, -92]]), (2, [[-40, -56], [40, -56]]), (0, [[-34, -92], [34, -92]])]
    return out + [(2, [[-s * 98, y], [-s * 72, y + 6]]) for y in ((34, 50) if k % 2 == 0 else (34, 52, 70))]


def _boards(k: int = 0) -> list:
    """A garden signpost: three boards all pointing apart, then all pointing one way, a small dress on the top one."""
    k %= 2
    out = [(0, [[-5, -96], [-5, 92]]), (0, [[5, -96], [5, 92]])]
    for i, (y, side) in enumerate(((62, 1), (20, (-1, 1)[k]), (-22, 1))):
        out.append(((1, 2, 1)[i], [[-side * 40, y - 16], [side * 60, y - 16], [side * 88, y], [side * 60, y + 16], [-side * 40, y + 16], [-side * 40, y - 16]]))
    return out + [(2, [[-60, -96], [60, -96]])] + ([(0, [[62, y - 10], [74, y], [62, y + 10]]) for y in (62, 20, -22)] if k else [(0, [[-30, 62], [40, 62]]), (0, [[-60, 20], [24, 20]])])


def _specs(k: int = 0) -> list:
    """Spectacles: the view through them out of focus, then sharp."""
    k %= 2
    out = [(0, _arc(s * 50, 0, 42, 38, 90, 450, 12)) for s in (-1, 1)] + [(0, _arc(0, 4, 9, 10, 180, 0, 4))] + [(0, [[s * 92, 8], [s * 108, 26]]) for s in (-1, 1)]
    if k:
        return out + [p for s in (-1, 1) for p in frock(s * 50, -2, 0.32, 0.3, role=1, plain=True)] + [(2, _ray(0, 0, d, 64, 90)) for d in (70, 90, 110)]
    return out + [(1, _arc(s * 50 + d, 0, 16, 16, 0, 360, 6)) for s in (-1, 1) for d in (-5, 7)]


def _needle(k: int = 0) -> list:
    """A needle sewing a heart onto cloth: half way round, then the last stitch pulled tight."""
    k %= 2
    whole = _heart(-14, -12, 0.74)
    out = [(1, whole if k else whole[:7])]
    x, y, t = ((24, 40, 30), (52, 50, 62))[k]
    eye = _all([(0, [[-48, 0], [38, 5], [48, 0], [38, -5], [-48, 0]]), (0, [[30, 0], [42, 0]])], turn=t, dx=x + 16, dy=y + 6)
    out += eye + [(2, [[-90, -90], [-90, 84], [-60, 92]]), (2, [[-90, -90], [84, -92], [90, -60]])]
    thread = [[x + 50, y + 40], [92, 60], [80, 20], [96, -10]] if not k else [[x + 34, y + 44], [100, 60], [88, 10], [40, -20], [-14, -77]]
    return out + [(2, thread)] + [(2, _ray(-14 + 74 * a, -12 + 74 * b, d, 4, 18)) for a, b, d in ((-0.9, 0.3, 180), (-0.5, -0.4, 215), (-0.6, 0.78, 120))]


def _blinds(k: int = 0) -> list:
    """A heart at a window, and the blind coming down over it."""
    k %= 2
    out = [(0, _rect(78, 90)), (0, [[-92, -90], [92, -90]])]
    y = (28, -36)[k]
    out += [(2, [[-78, y], [78, y]]), *[(2, [[-78, v], [78, v]]) for v in range(y + 18, 90, 22)][:4], (2, [[0, y], [0, y - 20]]), (2, _arc(0, y - 26, 6, 6, 90, 450, 5))]
    return out + ([(1, [[-34, y], [0, -84], [34, y]])] if k else [(1, _heart(0, -34, 0.6)[:4]), (1, _heart(0, -34, 0.6)[7:]), (1, [[-37, 12], [-15, 9], [0, -9], [15, 9], [37, 12]])])


def _plaster(k: int = 0) -> list:
    """A heart with a sticking plaster on it; then two, and it smiles."""
    k %= 2
    strip = lambda t: _all([(2, [[-44, -11], [44, -11], [52, 0], [44, 11], [-44, 11], [-52, 0], [-44, -11]]), (2, _rect(11, 6))], turn=t, dx=22, dy=30, scale=0.86)   # noqa: E731
    out = [(1, _heart(0, 0, 1.0)), *strip(-32)]
    return out + ([(0, _arc(-8, -20, 26, 20, 200, 340, 5)), (0, [[-34, 6], [-28, 12]]), (0, [[-8, 6], [-2, 12]])] if k else [(0, _ray(0, 0, d, 104, 120)) for d in (150, 190, 350)])


def _watering(k: int = 0) -> list:
    """A watering can tipped over the bud; then more of it, and the bud has started to open."""
    k %= 2
    can = _all([(1, [[-36, -30], [-30, 28], [30, 28], [36, -30], [-36, -30]]), (1, [[-32, -16], [-70, 20], [-80, 12], [-62, 34], [-70, 20]]), (1, _arc(34, 2, 26, 30, 80, -80, 6)), (1, _arc(0, 28, 24, 22, 180, 0, 5))], turn=(14, 26)[k], dx=40, dy=48, scale=0.95)
    drops = [(2, [[x, y], [x - 3, y - 14]]) for x, y in (((-40, 40), (-52, 18), (-30, 8)) if not k else ((-46, 34), (-60, 16), (-34, 12), (-66, -8), (-28, -10)))]
    if k:
        return can + drops + [(2, [[-46, -94], [-46, -58]]), (0, [[-62, -58], [-82, -36], [-60, -36], [-58, -16], [-46, -30], [-34, -16], [-32, -36], [-10, -36], [-30, -58]]), (0, _arc(-46, -56, 16, 10, 0, 360, 6)), (2, [[-80, -94], [0, -94]])]
    return can + drops + [(2, [[-46, -94], [-46, -64]]), (0, [[-46, -64], [-62, -48], [-46, -24], [-30, -48], [-46, -64]]), (2, [[-80, -94], [0, -94]])]


def _clock(k: int = 0) -> list:
    """The town clock, with far too many hands; then the dress is caught on one of them."""
    k %= 2
    out = [(0, _arc(0, 14, 78, 78, 90, 450, 16)), *[(0, _ray(0, 14, 90 * i, 64, 74)) for i in range(4)], (0, [[-60, -40], [-60, -98]]), (0, [[60, -40], [60, -98]])]
    angles = ((80, 145, 200, 262, 330), (52, 110, 175, 240, 300))[k]
    hands = [(2, [[0, 14], _ray(0, 14, a, 0, 54 - 6 * (i % 2))[1]]) for i, a in enumerate(angles)]
    return out + hands + ([*frock(40, -40, 0.56, 0.7, role=1, plain=True)] if k else [(1, _arc(0, 14, 8, 8, 0, 360, 6))])


def _snowman(k: int = 0) -> list:
    """A snowman in July, in sunglasses; then what is left of him."""
    sun = [(1, _arc(78, 80, 17, 17, 0, 360, 8)), *[(1, _ray(78, 80, d, 26, 40)) for d in (170, 215, 260)]]
    if k % 2:
        return sun + [(0, [[-88, -84], [-62, -58], [-24, -66], [0, -48], [30, -64], [66, -56], [92, -82], [40, -94], [-46, -94], [-88, -84]]), (2, [[-34, -36], [-34, -58], [8, -50], [4, -28], [-34, -36]]), (2, [[-48, -40], [18, -26]]), (1, [[28, -72], [58, -78], [30, -82], [28, -72]]),
                      (0, [[-70, -66], [-92, -14], [-98, 4]]), (0, [[-92, -14], [-78, 6]]), *[(0, [[x, y], [x, y - 14]]) for x, y in ((40, -20), (60, -34))]]
    return sun + [(0, _arc(-10, -44, 50, 46, 60, 480 - 60, 12)), (0, _arc(-10, 30, 32, 32, -58, 238, 10)), (2, [[-42, 58], [22, 58]]), (2, [[-30, 58], [-28, 86], [8, 86], [10, 58]]), (2, [[-34, 38], [-32, 24], [-14, 24], [-10, 36], [-6, 24], [12, 24], [14, 38], [-34, 38]]), (1, [[-10, 20], [16, 12], [-10, 10]]),
                  (0, [[-56, -28], [-94, 2]]), (0, [[36, -28], [72, 6]])]


def _lanterns(k: int = 0) -> list:
    """Far from home: a tall lattice tower and paper lanterns on a string, swinging."""
    k %= 2
    d = (-6, 8)[k]
    out = [(0, [[-60, -96], [-34, -30], [-20, 30], [-14, 96], [-8, 30], [6, -30], [32, -96]]), (0, [[-38, -40], [10, -40], [-24, 10], [-4, 10], [-38, -40]]), (0, [[-30, -20], [2, -20]]), (2, [[-104, 78], [-14, 58], [104, 86]])]
    for x, y in ((48, 40), (84, 48)):
        out += [(1, _arc(x + d, y, 15, 19, 90, 450, 8)), (1, [[x + d - 13, y - 6], [x + d + 13, y - 6]]), (2, [[x, y + 32], [x + d, y + 19]])]
    return out + [(1, _arc(-76 + d, 42, 14, 18, 90, 450, 8)), (2, [[-76, 74], [-76 + d, 60]])]


def _bags(k: int = 0) -> list:
    """Shopping bags and a box with a bow; then the pile is higher and leaning."""
    k %= 2
    bag = lambda x, y, s, t, r: _all([(r, [[-30, -40], [-34, 32], [34, 32], [30, -40], [-30, -40]]), (r, _arc(0, 32, 14, 24, 180, 0, 4))], scale=s, turn=t, dx=x, dy=y)   # noqa: E731
    box = lambda x, y, s, t: _all([(1, _rect(34, 26)), (2, [[0, -26], [0, 26], [-20, 44], [-24, 28], [0, 26], [20, 44], [24, 28], [0, 26]])], scale=s, turn=t, dx=x, dy=y)          # noqa: E731
    if k:
        return bag(-54, -52, 1.0, 4, 0) + box(26, -62, 1.05, 0) + bag(20, 10, 0.9, -12, 2) + box(-46, 24, 0.8, 10) + [(2, [[-100, -94], [100, -94]])]
    return bag(-58, -50, 1.0, 0, 0) + bag(56, -46, 1.1, -5, 0) + box(0, -62, 1.0, 0) + [(2, [[-100, -94], [100, -94]])]


def _night_cloud(k: int = 0) -> list:
    """Asleep: a moon on a cloud, and what it dreams going up, bigger."""
    k %= 2
    cloud = [[-88, -60], [-98, -36], [-78, -18], [-58, -22], [-44, 4], [-12, 8], [6, -14], [34, -2], [58, -18], [70, -38], [96, -46], [90, -64], [-88, -60]]
    moon = _arc(-10, 34, 36, 36, 70, 290, 9) + _arc(6, 34, 26, 34, 255, 105, 6)
    puffs = [(2, _arc(x, y, r, r, 0, 360, 6)) for x, y, r in ((44, 34, 5), (58, 54, 9))]
    return [(0, cloud), (1, moon), *puffs, *([*frock(82, 82, 0.24, plain=True, role=2)] if not k else [(2, _heart(80, 84, 0.2)), (2, [[-84, 60], [-70, 60]]), (2, [[-77, 53], [-77, 67]])])]


def _small_washing(k: int = 0) -> list:
    """Four on the line: the shirt, a very small dress, a very small shirt, and the big dress."""
    w = (-0.4, 0.5)[k % 2]
    return [cord(78, 8), *tee(-72, 24, 0.56, "do" if k % 2 else "dd", plain=True), *frock(-20, 44, 0.3, w, plain=True), *tee(16, 44, 0.3, plain=True), *frock(68, 22, 0.62, w, plain=True), *[peg(x, y, 2, 0.8) for x, y in ((-72, 74), (-20, 71), (16, 70), (68, 73))],
            (2, [[-104, -58], [104, -58]]), *([(2, [[x, -58], [x + 5, -40]]) for x in (-60, 0, 50)])]


def _home(k: int = 0) -> list:
    """A house with a little car outside; then its lights on, and the car home."""
    k %= 2
    x = (62, 34)[k]
    out = [(0, [[-84, -72], [-84, 14], [-100, 14], [-38, 74], [24, 14], [8, 14], [8, -72], [-84, -72]]), (0, [[-10, 48], [-10, 74], [4, 74], [4, 34]]), (2, [[-24, -72], [-24, -28], [-4, -28], [-4, -72]])]
    out += _all([(1, [[-46, -14], [-46, 6], [-26, 10], [-14, 28], [16, 28], [28, 8], [46, 4], [46, -14], [-46, -14]]), (1, _arc(-24, -16, 10, 10, 0, 360, 6)), (1, _arc(24, -16, 10, 10, 0, 360, 6))], dx=x, dy=-62, scale=0.92)
    return out + ([(2, _rect(13, 13, -58, -8)), (2, [[-58, -21], [-58, 5]]), *[(1, _ray(-58, -8, d, 24, 36)) for d in (45, 135)]] if k else [(2, _rect(13, 13, -58, -8)), (2, [[70, 60], [84, 70], [94, 60]])])


def _album(k: int = 0) -> list:
    """A snapshot out of an album: the two of them in front of a low sun; then it slips out of its corners."""
    k %= 2
    inside = [*frock(20, -8, 0.46, 0.3, plain=True), *tee(-24, -6, 0.46, "do", plain=True), (2, _arc(0, -44, 60, 22, 180, 0, 6))]
    card = [(2, _rect(74, 62)), *inside]
    out = _all(card, turn=(-6, 14)[k], dx=(0, 10)[k], dy=(6, -6)[k], scale=1.06)
    if k:
        return out + [(2, [[-92, 60], [-92, 84], [-66, 84]]), (2, [[92, 60], [92, 84], [66, 84]])]
    return out + [(1, [[s * 98, t * 60 + 6], [s * 98, t * 84 + 6], [s * 72, t * 84 + 6]]) for s in (-1, 1) for t in (-1, 1)]


def _seesaw(k: int = 0) -> list:
    """A seesaw: the dress up and the shirt down; then the other way."""
    d = (24, -24)[k % 2]
    return [(2, [[-96, -40 - d], [96, -40 + d]]), (2, [[-22, -92], [0, -42], [22, -92], [-22, -92]]), *frock(60, 14 + d, 0.6, 0.3 if d > 0 else -0.4, d * 0.3, trim=2), *tee(-60, 10 - d, 0.6, "ud" if d > 0 else "uu", d * 0.3)]


def _table(k: int = 0) -> list:
    """A garden table laid for two; then turned right over, the jug in the air."""
    table = [(0, [[-84, 10], [84, 10], [84, 0], [-84, 0], [-84, 10]]), (0, [[-60, 0], [-70, -84]]), (0, [[60, 0], [70, -84]])]
    jug = [(1, [[-14, -20], [-20, 6], [-10, 24], [12, 24], [18, 6], [14, -20], [-14, -20]]), (1, _arc(17, 6, 12, 12, 80, -80, 4))]
    if k % 2:
        return _all(table, turn=172, dy=-60) + _all(jug, turn=140, dx=-44, dy=36, scale=1.25) + [(2, _arc(50, 40, 22, 9, 20, 380, 8)), (2, _arc(0, -20, 92, 92, 120, 60, 5)), (2, [[46, 60], [52, 50], [38, 50]][::-1]), *[(1, [[x, y], [x + 5, y - 12]]) for x, y in ((-70, 8), (-82, 24))]]
    return table + _all(jug, dy=30) + [(2, _arc(s * 54, 14, 20, 6, 0, 360, 7)) for s in (-1, 1)] + [(2, [[-100, -88], [100, -88]])]


def _can_phone(k: int = 0) -> list:
    """Two tin cans and a string: a word goes across, then the answer to it."""
    k %= 2
    out = []
    for s in (-1, 1):
        out += [(0, [[s * 58, 34], [s * 58, -28], [s * 96, -22], [s * 96, 28], [s * 58, 34]]), (0, [[s * 68, 32], [s * 68, -26]])]
    wire = [[-58, 2]] + [[-44 + 11 * i, 2 + (16 if (i + k) % 2 else -16) * (1 if (i < 5) != bool(k) else 0.3)] for i in range(9)] + [[58, 2]]
    s = (-1, 1)[k]
    return out + [(1, wire)] + [(2, _arc(s * 90, 2, r, r, -50 if s > 0 else 130, 50 if s > 0 else 230, 4)) for r in (16, 30)] + [(2, [[-s * x, 60], [-s * x - 6, 74]]) for x in (62, 78, 94)]


def _lolly(k: int = 0) -> list:
    """An ice lolly, dripping; then with a bite gone."""
    top = [[-38, -30], [-38, 50], [-26, 80], [0, 94], [26, 80], [38, 50], [38, -30], [-38, -30]] if not k % 2 else [[-38, -30], [-38, 34], [-22, 40], [-18, 58], [0, 56], [8, 76], [24, 80], [38, 50], [38, -30], [-38, -30]]
    out = [(0, top), (1, [[-10, -30], [-10, -88], [10, -88], [10, -30]]), (2, [[-16, -12], [-16, 28]]), (2, [[16, -12], [16, 44]])]
    return out + [(2, [[x, y], [x - 4, y - 12], [x + 4, y - 12], [x, y]]) for x, y in (((-30, -42), (32, -50)) if not k % 2 else ((-30, -56), (32, -38), (24, -72)))] + [(1, _ray(0, 20, d, 62, 84)) for d in ((0, 180) if not k % 2 else (20, 160, 200, 340))]


def _thought(k: int = 0) -> list:
    """The shirt on its line, thinking: a cloud over it with the dress inside."""
    k %= 2
    cloud = [[-34, 4], [-52, 26], [-38, 48], [-36, 74], [-4, 82], [20, 98], [48, 84], [80, 82], [84, 54], [98, 34], [78, 12], [54, 10], [26, -4], [2, 8], [-34, 4]]
    return [(2, cloud), *frock(24, 46, (0.44, 0.52)[k], (-0.5, 0.6)[k], plain=not k), *[(2, _arc(x, y, r, r, 0, 360, 5)) for x, y, r in ((-42, -14, 8), (-54, -32, 5))], *tee(-62 + 4 * k, -66, 0.46, ("dd", "du")[k], plain=True), (2, [[-104, -100], [100, -100]])]


def _bricks(k: int = 0) -> list:
    """A wall going up again, brick by brick, and a trowel."""
    k %= 2
    rows = 3 + k
    out = [(0, [[-88, -92 + 30 * r], [88 if r < rows else 30, -92 + 30 * r]]) for r in range(rows + 1)]
    for r in range(rows):
        xs = ((-88, -30, 28, 88) if r % 2 == 0 else (-88, -58, 0, 58, 88)) if r < rows - 1 else (-88, -30, 28)
        out += [(0, [[x, -92 + 30 * r], [x, -62 + 30 * r]]) for x in xs]
    y = -92 + 30 * rows
    return out[:18 + k] + [(1, _rect(28, 14, 60, y - 2)), *_all([(2, [[0, 0], [-34, 16], [-44, 0], [-34, -16], [0, 0], [14, 0], [18, 10], [46, 10]])], turn=(24, 44)[k], dx=6, dy=y + 34)]


def _hollow(k: int = 0) -> list:
    """The dress out walking in boots with a hole where its heart was; the heart a few steps behind."""
    k %= 2
    a, b = ((-16, 22), (12, -10))[k]
    boot = lambda x: (2, [[x, -52], [x, -88], [x + 20, -88], [x + 18, -78], [x + 6, -74], [x + 6, -52]])                                    # noqa: E731
    return [*frock(24, 18, 0.9, (-0.4, 0.3)[k], trim=0)[:3], (2, _heart(24, 38, 0.14)), boot(24 + a), boot(24 + b), (1, _heart(-72, -62 + 8 * k, 0.26)), *[(2, [[x, -94], [x + 9, -94]]) for x in (-50, -30, -10)]]


def _hanger(k: int = 0) -> list:
    """The suit on its hanger with nobody in it: straight, swinging, and in a heap on the floor under it."""
    k %= 3
    rail = (2, [[-100, 98], [100, 98]])
    if k == 2:
        return [rail, *_all([(2, [[0, 76], [0, 86], [8, 92], [0, 100], [-8, 94]]), (2, [[0, 76], [-56, 48], [56, 48], [0, 76]])], turn=10, dx=6, dy=2), (1, [[-88, -92], [-70, -58], [-40, -66], [-22, -40], [6, -56], [34, -36], [58, -64], [84, -56], [94, -92], [-88, -92]]), (1, [[-22, -40], [-2, -72], [6, -56]]), (0, [[0, -66], [24, -76], [52, -70]]),
                *[(0, [[x, 20], [x, -8]]) for x in (-30, 6, 40)]]
    return [rail, *suit(0, -10, 1.0, (0, 13)[k], trim=0), *([(2, [[s * 84, 10 + 18 * i], [s * 96, 16 + 18 * i]]) for s in (-1, 1) for i in range(2)] if k else [(2, _arc(0, 98, 10, 6, 0, 180, 3))])]


def _trunk(k: int = 0) -> list:
    """A tree with a heart cut into its bark, still there; then it has leaves again."""
    k %= 2
    out = [(0, [[-56, -94], [-36, -70], [-34, 40], [-66, 74]]), (0, [[56, -94], [36, -70], [34, 40], [62, 78]]), (0, [[-34, 78], [0, 48], [28, 84]]), (1, _heart(0, -14, 0.32)), (2, [[-28, -36], [28, 8], [16, 8]])]
    leaf = [(2, [[x, y], [x + 16, y + 12], [x + 24, y - 2], [x, y]]) for x, y in ((-92, 70), (-60, 88), (-14, 86), (30, 88), (66, 72))]
    return out + (leaf if k else [(2, [[-18, -56], [-14, -76]]), (2, [[18, 34], [20, 20]]), (2, [[-90, -94], [90, -94]])])


def _glare(k: int = 0) -> list:
    """Two eyes narrowed over the top of a pair of sunglasses, then sparks off them."""
    k %= 2
    out = [(0, [[-100, -8], [-94, -48], [-60, -62], [-24, -50], [-10, -10], [10, -10], [24, -50], [60, -62], [94, -48], [100, -8], [-100, -8]])]
    for s in (-1, 1):
        out += [(2, [[s * 86, 30 + 8 * k], [s * 52, 34], [s * 18, 12], [s * 48, 4], [s * 86, 30 + 8 * k]]), (1, _arc(s * 48, 18, 8, 9, 0, 360, 6)), (0, [[s * 90, 58], [s * 16, 32 - 6 * k]])]
    return out + ([(1, [[s * 60, -70], [s * 72, -82], [s * 62, -84], [s * 76, -100]]) for s in (-1, 1)] if k else [(1, [[s * 76, -20], [s * 54, -42]]) for s in (-1, 1)])


def _stroll(k: int = 0) -> list:
    """The suit and the dress out in town under a street lamp, arm in arm, their shadows long; then past it."""
    k %= 2
    x = (-26, 24)[k]
    lamp = 78 if not k else -80
    s = 1 if not k else -1
    return [(2, [[lamp, -86], [lamp, 72], [lamp - 14 * s, 88], [lamp - 32 * s, 80]]), (2, [[lamp - 44 * s, 66], [lamp - 32 * s, 80], [lamp - 20 * s, 66], [lamp - 44 * s, 66]]), *suit(x - 32, -16, 0.62, 3 - 6 * k, trim=2, hook=False), *frock(x + 30, -14, 0.64, (0.5, -0.5)[k], plain=True),
            (2, [[-100, -86], [100, -86]]), (2, [[x - 20, -72], [x - 60 * s, -98]]), (2, [[x + 20, -72], [x - 16 * s, -98]])]


def _cycle(k: int = 0) -> list:
    """A bicycle going by, a sunflower in its basket and the dress flying from the saddle; then further on, wheels turned."""
    k %= 2
    out = []
    for x in (-50, 50):
        out += [(1, _arc(x, -48, 36, 36, 90, 450, 12)), (1, _ray(x, -48, (0, 45)[k], -34, 34)), (1, _ray(x, -48, (90, 135)[k], -34, 34))]
    out += [(2, [[-50, -48], [-20, 6], [34, 6], [2, -48], [-20, 6]]), (2, [[-50, -48], [2, -48]]), (2, [[50, -48], [30, 26], [44, 34]]), (2, [[-34, 14], [-8, 14]])]
    return out + [(0, _flower(60, 58, 24, 7, 13 * k)[0][1]), *frock(-54, 48, 0.42, -1.0 if k else -0.6, 12, role=0, plain=True)]


def _in_stitches(k: int = 0) -> list:
    """The shirt laughing: sleeves on its sides, then in the air."""
    k %= 2
    face = [(2, _arc(s * 17, 22, 9, 9, 180, 0, 3)) for s in (-1, 1)] + [(2, [*_arc(0, 0, 24, (22, 34)[k], 180, 360, 6), [-24, 0]])]
    return _all(tee(0, 0, 1.0, ("dd", "uu")[k], plain=True), turn=(-8, 8)[k]) + _all(face, turn=(-8, 8)[k]) + [(0, _ray(0, 10, d, 100, 118)) for d in ((30, 150, 0, 180) if k else (45, 135))]


def _two_step(k: int = 0) -> list:
    """The dress and the shirt dancing: he turns her one way, then the other."""
    k %= 2
    return [*frock(36, (-6, 6)[k], 0.8, (0.85, -0.6)[k], (-10, 10)[k], trim=2), (2, _arc(0, -92, 60, 9, 200, 340, 5)), *tee(-44, (0, -8)[k], 0.72, ("uo", "ou")[k], (8, -10)[k]), (2, _arc(0, -92, 90, 9, 200, 340, 5))]


def _mitt_row(k: int = 0) -> list:
    """Every mitt in the house pegged out along the line, waving one way, then the other."""
    t = (-14, 14)[k % 2]
    return [cord(74, 10), *[p for i, x in enumerate((-74, -25, 25, 74)) for p in _mitten(x, 8, 0.66, 180 + t * (1 if i % 2 else -1), role=i % 3, flip=1 if i % 2 else -1)[:1]], *[peg(x, 64) for x in (-74, -25, 25, 74)]]


def _field(k: int = 0) -> list:
    """A field of sunflowers, all looking the same way; then all the other way."""
    k %= 2
    d = (-7, 7)[k]
    out = [p for x, y, r in ((-62, 22, 30), (0, 48, 38), (62, 20, 30)) for p in _flower(x + d, y, r, 7, 12 * k, 4)]
    return out + [(2, [[x, -92], [x + d, y]]) for x, y in ((-62, -10), (0, 8), (62, -12))] + [(2, [[-104, -88], [104, -88]])]


MINE = {"line_frock": (_line_frock, 3, {11: 150}, "a sundress on a washing line, blown one way and the other", 2, {"garden", "fashion"}),
        "line_couple": (_two_on_a_line, 2, {11: 130}, "a dress and a shirt side by side on a line", 2, {"love", "story"}),
        "peg_gives": (_peg_gives, 2, {11: 160}, "a dress hanging by one peg, then off", 3, {"story"}),
        "shirt_left": (_shirt_left, 2, {11: 120}, "a shirt beside two empty pegs", 1, {"love", "story"}),
        "frock_falling": (_she_falls, 3, {8: 165}, "a dress falling, and at last under a parasol", 3, {"story", "playful"}),
        "odd_mitts": (_odd_mitts, 2, {11: 170}, "two left oven mitts catching a dress", 3, {"playful"}),
        "cactus_arms": (_cactus, 2, {8: 165}, "a cactus with its arms out, a dress caught on one", 3, {"playful", "garden"}),
        "growing_sunflower": (_sunflower, 5, {11: 130}, "a sunflower: shoot, bud, half open, open, wilting", 2, {"garden", "story"}),
        "garden_dial": (_dial, 2, {8: 160}, "a sundial, its shadow short and then long", 2, {"time", "garden"}),
        "roof_cockerel": (_cockerel, 2, {8: 170}, "a weathercock swinging round", 3, {"weather"}),
        "three_boards": (_boards, 2, {8: 160}, "a signpost, its boards apart and then all one way", 2, {"travel"}),
        "clear_specs": (_specs, 2, {8: 165}, "spectacles, blurred and then sharp", 2, {"face"}),
        "sewn_on_heart": (_needle, 2, {11: 140}, "a needle sewing a heart onto cloth", 2, {"love", "fashion"}),
        "heart_and_blind": (_blinds, 2, {11: 140}, "a heart at a window, the blind coming down", 2, {"love", "story"}),
        "plastered_heart": (_plaster, 2, {11: 150}, "a heart with a sticking plaster, then smiling", 2, {"love"}),
        "tipped_can": (_watering, 2, {11: 140}, "a watering can over a bud", 2, {"garden"}),
        "handy_clock": (_clock, 2, {8: 165}, "a town clock with too many hands", 3, {"time", "playful"}),
        "july_snowman": (_snowman, 2, {11: 170}, "a snowman in sunglasses, then a puddle", 3, {"weather", "playful"}),
        "lantern_string": (_lanterns, 2, {8: 160}, "a lattice tower and paper lanterns", 3, {"travel", "night"}),
        "shopping_pile": (_bags, 2, {11: 160}, "shopping bags and boxes piling up", 3, {"fashion", "party"}),
        "moon_asleep": (_night_cloud, 2, {11: 140}, "a moon asleep on a cloud", 1, {"night", "calm"}),
        "small_washing": (_small_washing, 2, {11: 150}, "a family of washing", 2, {"love", "story"}),
        "car_home": (_home, 2, {8: 160}, "a house and a little car", 2, {"travel"}),
        "slipped_photo": (_album, 2, {8: 160}, "a snapshot slipping out of its corners", 2, {"story"}),
        "frock_seesaw": (_seesaw, 2, {11: 150}, "a dress and a shirt on a seesaw", 3, {"playful"}),
        "turned_table": (_table, 2, {11: 170}, "a table, then upside down", 4, {"playful", "story"}),
        "two_can_phone": (_can_phone, 2, {11: 200}, "two tin cans and a string", 3, {"playful"}),
        "bitten_lolly": (_lolly, 2, {8: 165}, "an ice lolly, then a bite gone", 2, {"food", "calm"}),
        "shirt_thinks": (_thought, 2, {11: 140}, "a shirt thinking of a dress", 2, {"love", "story"}),
        "brick_on_brick": (_bricks, 2, {11: 130}, "a wall going up brick by brick", 3, {"story"}),
        "hollow_frock": (_hollow, 2, {11: 160}, "a dress walking, its heart left behind", 2, {"love", "story"}),
        "nobody_suit": (_hanger, 3, {8: 165}, "a suit on its hanger, then in a heap", 2, {"fashion", "story"}),
        "carved_trunk": (_trunk, 2, {8: 160}, "a heart cut into a tree", 2, {"love", "garden"}),
        "over_the_shades": (_glare, 2, {11: 190}, "a glare over sunglasses", 4, {"face"}),
        "lamp_stroll": (_stroll, 2, {11: 150}, "a suit and a dress under a street lamp", 2, {"night", "love"}),
        "basket_cycle": (_cycle, 2, {11: 160}, "a bicycle with a sunflower in its basket", 3, {"travel", "garden"}),
        "shirt_laughs": (_in_stitches, 2, {11: 200}, "a shirt laughing", 4, {"playful"}),
        "washing_waltz": (_two_step, 2, {8: 175}, "a dress and a shirt dancing", 4, {"dance", "love"}),
        "mitt_row": (_mitt_row, 2, {11: 190}, "a row of mitts waving on a line", 4, {"playful"}),
        "sunflower_field": (_field, 2, {8: 180}, "a field of sunflowers turning", 4, {"garden"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the title, four ways ------------------------------------------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def lettered(text: str, colors: tuple, height: float, width: float, budget: int, y: float = 0, font: str = "Futural", hop: float = 0) -> list[list[int]]:
    """A word `width` either side of the middle, its letters taking the colours in turn; `hop` hangs every other one lower."""
    glyphs = m.glyph_strokes(text, font, height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid, out, i = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2, [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k, p[1] + y - hop * (i % 2)] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _pegged(text: str, colors: tuple, line: str, room: int, height: float = 190, width: float = 300) -> list[list[int]]:
    """Letters hanging from a washing line, each on a peg."""
    n = len(text.replace(" ", ""))
    xs = [-width + 2 * width * (i + 0.5) / n for i in range(n)]
    rig = [[[-336, 182], [-170, 160], [0, 152], [170, 160], [336, 182]], *[[[x, 170], [x, 118 - 22 * (i % 2)]] for i, x in enumerate(xs)]]
    return lettered(text, colors, height, width, room - 5 - 2 * n, 10, hop=22) + _lines(rig, line)


def _two_lines(first: str, last: str, room: int) -> list[list[int]]:
    """Two words, each on a washing line of its own."""
    rig = [[[-336, y + 14], [0, y], [336, y + 14]] for y in (262, -28)] + [[[x, y + 6], [x, y - 26]] for word, y, w in ((first, 262, 210), (last, -28, 270)) for x in (-w * 0.8, w * 0.8)]
    return lettered(first, ("yellow",), 190, 210, 60, 130) + lettered(last, ("cyan",), 190, 270, 76, -160) + _lines(rig, "white")


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time: (points, motion, how)."""
    if k == 0:
        return _pegged(WORD, ("yellow",), "white", room), {11: 125}, "pegged out along the line, a letter a peg"
    if k == 1:
        tag = [[[-334, 0], [-276, 130], [334, 130], [334, -130], [-276, -130], [-334, 0]], _arc(-284, 0, 13, 13, 0, 360, 6), [[-284, 13], [-300, 120], [-236, 236], [-290, 330]]]
        return art.shift(lettered(WORD, ("yellow",), 170, 262, room - 17), dx=36) + _lines(tag, "white"), {11: 120}, "on a swing tag"
    if k == 2:
        rays = [_ray(0, 0, s * d, 240, 334) for d in (50, 70, 90, 110, 130) for s in (-1, 1)]
        return lettered(WORD, SIX, 230, 328, room - 20) + _lines(rays[:5], "yellow") + _lines(rays[5:], "cyan"), {11: 130}, "in every colour, the sun out"
    hem = [[-300 + 60 * i, -190 + (22 if i % 2 else 0)] for i in range(11)]
    return lettered(TITLE, ("yellow",), 260, 326, room - 11, 20, "Script") + _lines([hem], "white"), {11: 115}, "in handwriting, over a hem"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS, BASS = (0, 1, 2, 3), (1.5, 2.5, 3.5)            # the line: beats into the bar
LOW, WALK, EXTRA = (0, 3), (1.5, 2.5, 3.5), 1.5         # the street: its kick, its bass, and the third kick
EXTRA_BARS = (47, 51, 55)


def kick_hits(n: int) -> tuple:
    """The beats of bar n with a kick on them, as measured."""
    return KICKS if not STREET[0] <= n < STREET[1] else (*LOW, EXTRA) if n in EXTRA_BARS else LOW


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, bass, n: float, beat: float, beats: float, most: int = 9) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick, `bass(i)` on every bass note between them."""
    start, hits = 4 * n + beat, []
    for b in range(int(start // 4), int((start + beats) // 4) + 1):
        kicks = kick_hits(b)
        hits += [(4 * b + h - start, h in kicks) for h in sorted({*kicks, *BASS})]
    hits = [(h, on) for h, on in hits if -0.05 < h < beats - 0.05]
    if not hits or hits[0][0] > 0.05:
        hits = [(0, False), *hits]
    hits = hits[:most]
    return struck(tuple(max(0, h) for h, _ in hits), [(kick if on else bass)(i) for i, (_, on) in enumerate(hits)], beats)


SWELLS = 26                                    # a row of waves, in the arcs group


def billow(a, b, k):
    """A sheet on the line filling with wind."""
    return lambda i: m.spec(*((m.LINE, "lines"), (SWELLS, "arcs"), (m.RAILS, "lines"))[(i + k) % 3], color=a, wave=(0, 185)[i % 2], vmove=(242, 230)[i % 2], rotate=(64, 58, 6)[i % 3]), \
        lambda i: m.spec((m.STAR8, m.RAILS)[i % 2], color=b, vmove=(0, 248)[i % 2], rotate=250)


def petals(a, b, k):
    """Sunflowers thrown open, one a beat."""
    return lambda i: m.spec((m.SUN, m.BLOOM, m.PETALS)[(i + k) % 3], "arcs", color=a, rotate=(246, 168)[i % 2], size=(0, 40)[i % 2], hmove=(0, 224)[i % 2]), \
        lambda i: m.spec(m.STAR12, color=b, rotate=(244, 170)[i % 2], zoom=205)


def spokes(a, b, k):
    """Bicycle wheels freewheeling across the wall."""
    return lambda i: m.spec((m.STAR8, m.STAR12, m.CROSS)[(i + k) % 3], color=a, rotate=(250, 246)[i % 2], hmove=(234, 0)[i % 2]), \
        lambda i: m.spec(m.SAW_RING, "arcs", color=b, size=(0, 50)[i % 2], hmove=240, rotate=250)


def pegs(a, b, k):
    """A row of pegs hopping along the line."""
    return lambda i: m.spec((m.BARS, m.SIDES, m.BARS)[(i + k) % 3], color=(a, a, b)[i % 3], hmove=(240, 226)[i % 2], size=(0, 60)[i % 2], rotate=(64, 58)[i % 2]), \
        lambda i: m.spec((m.STAR12, m.ZIGZAG)[i % 2], color=b, hmove=(0, 250)[i % 2], rotate=250)


def kites(a, b, k):
    """Kites on short strings, diving."""
    return lambda i: m.spec((m.DIAMOND, m.STAR4, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 2], rotate=(238, 20, 170, 44)[i % 4], hmove=(230, 0)[i % 2], vmove=(0, 236)[i % 2]), \
        lambda i: m.spec((m.WEDGES, m.STAIRS)[i % 2], color=b, hmove=246, rotate=248)


def bunting(a, b, k):
    """Bunting snapping in the wind."""
    return lambda i: m.spec((m.VEE, m.TRIANGLE, m.WEDGES)[(i + k) % 3], color=(a, b)[i % 2], rotate=(0, 64, 240)[i % 3], hmove=(240, 222)[i % 2], size=(0, 36)[i % 2]), \
        lambda i: m.spec((m.STAR8, m.SHARDS)[i % 2], color=b, hmove=246, rotate=250)


def long_shadows(a, b, k):
    """Shadows swinging round as the sun goes over."""
    return lambda i: m.spec((m.FAN5, m.DIAG, m.Y3)[(i + k) % 3], color=a, rotate=(60, 44, 28, 12)[i % 4], hmove=(232, 214)[i % 2], zoom=(0, 190)[i % 2]), \
        lambda i: m.spec(m.WEDGES, color=b, rotate=(242, 166)[i % 2])


def gusts(a, b, k):
    """The wind itself, in coils."""
    return lambda i: m.spec((m.SWIRL, m.SPIRAL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(250, 172)[i % 2], hmove=(226, 0)[i % 2], zoom=(0, 195)[i % 2]), \
        lambda i: m.spec((m.X, m.STAR8)[i % 2], color=b, rotate=250, vmove=240)


def windows(a, b, k):
    """Lit windows going past, and a crossing."""
    return lambda i: m.spec((m.BOX, m.OCTAGON, m.HOURGLASS)[(i + k) % 3], color=(a, b)[i % 2], size=(0, 90, 40)[i % 3], rotate=(64, 240, 48)[i % 3], hmove=(238, 222)[i % 2]), \
        lambda i: m.spec(m.X, color=b, rotate=(248, 172)[i % 2], hmove=(0, 220)[i % 2])


def headlamps(a, b, k):
    """Headlamps sweeping round a corner."""
    return lambda i: m.spec((m.FAN5, m.WEDGES, m.STAR8)[(i + k) % 3], color=(b, a)[i % 2], rotate=(232, 168)[i % 2], hmove=(240, 0)[i % 2], zoom=(0, 200)[i % 2]), \
        lambda i: m.spec((m.STAR12, m.SIDES)[i % 2], color=a, hmove=246, rotate=250)


def hems(a, b, k):
    """Hems swishing, a frill at a time."""
    return lambda i: m.spec((m.ARCHES, m.WAVY_RING, SWELLS)[(i + k) % 3], "arcs", color=(a, b)[i % 2], rotate=(240, 64, 170)[i % 3], hmove=(228, 240)[i % 2], wave=(0, 170)[i % 2]), \
        lambda i: m.spec((m.SUN, m.SAW_RING)[i % 2], "arcs", color=b, rotate=250, vmove=240)


LISTS = {f.__name__: f for f in (billow, petals, spokes, pegs, kites, bunting, long_shadows, gusts, windows, headlamps, hems)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles, self.rainbow = table, [], 0, False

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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 295, motion_: dict | None = None,
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.66, 0, 116, **how)
            low = lettered(said, (colors[1],), 140, min(300, 62 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), -215)
            return self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        room = self.room(bar(n, beat))
        points = icons.icon(name, k, colors, size, **how)
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if any(a <= n < b for a, b in FULL):                 # with the drums in full, a picture turns on its upright axis as well as bending
            motion_ = {8: 192, **motion_}
        around = _guarded(points, frame, colors[-1])
        return self.pic(n, beat, what, around if len(around) <= room else points, motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP - 1e-6:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at:.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None, most: int = 9):
        """One of LISTS, on the drums."""
        kick, bass = LISTS[name](a, b, k)
        scenes = groove(kick, bass, n, beat, beats, most)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, what or LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        moving = motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 160}
        self.pic(n, beat, what, cue.points, moving, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.7)

    def title(self, n: float, beat: float):
        """The title, printed another way."""
        points, motion_, how = the_title(self.titles, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, None, f"title:{self.titles}", WORD)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2.5):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kick, the bass and between."""
        scenes = struck((0, .5, 1, 1.5, 2) if n not in range(*STREET) else (0, .25, .5, 1, 1.5), specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, Y, C, B = m.WHITE, m.GOLD, m.CYAN, m.BLUE


def _morning(s: Score) -> None:
    """Bars 0-7: the tune alone. The line, the two of them on it, and then one."""
    s.dark(-1.2, "dark")
    s.pic(0, 0, "A bare washing line, from wall to wall", _lines([[[-336, 60], [-170, 20], [0, 4], [170, 20], [336, 60]]], "white"), {11: 120}, look="bare line")
    s.icon(0, 2, "line_frock", 0, DAWN[::-1], "A sundress on it", None, 300, {11: 130})
    s.icon(1, 1, "line_frock", 1, DAWN[::-1], "The wind gets into her", 0, 300, {11: 160})
    s.icon(2, 0.5, "line_couple", 0, PAIR, "And a shirt beside her", 1, 300, {11: 130})
    s.icon(2, 3, "line_couple", 1, PAIR, "A sleeve round her", 1, 300, {11: 145})
    s.icon(3, 1.5, "peg_gives", 0, PAIR, "One peg gives", 1, 295, {11: 170})
    s.icon(3, 3.5, "peg_gives", 1, PAIR, "And she is away", 1, 300, {11: 190})
    s.icon(4, 2, "shirt_left", 0, PAIR, "The shirt, and two empty pegs", 2, 300, {11: 120})
    s.title(5, 2)
    s.icon(6, 0.5, "growing_sunflower", 0, ("yellow", "white", "cyan"), "Where the line's shadow falls, a shoot", 3, 280, {11: 130})
    s.rise(6, 3.2, 2.7, lambda i: m.spec((m.LINE, m.RAILS, m.BARS)[i % 3], color=(W, C, Y)[i % 3], rotate=(64 - 9 * i) % 65, vmove=(220, 0)[i % 2], hmove=(0, 230)[i % 2]), "RISER: the wind gets up")


def _hands(s: Score, n: int, k: int, colors: tuple) -> None:
    """The refrain's first joke, on the held word: a pair of hands, never the right ones. Two left mitts; a clock's; every mitt in the house."""
    line = {8: 5, 28: 18, 60: 44}[n]
    name, look, motion_ = (("odd_mitts", "Caught, by two left oven mitts", {11: 200}), ("handy_clock", "Caught, by a clock with too many hands", {8: 178}), ("mitt_row", "Every mitt in the house, waving", {11: 225}))[k]
    s.icon(n + 1, 3.0, name, (1, 1, 0)[k], colors, look, line, 305, motion_)


def _man(s: Score, n: int, k: int, colors: tuple) -> None:
    """The refrain's second joke, twice over, on both held words: a cactus, a snowman, a suit with nobody in it."""
    line = {8: 7, 28: 20, 60: 46}[n]
    name, looks, motions = (("cactus_arms", ("A cactus, its arms out", "And she is caught on it"), ({8: 172}, {11: 195})), ("july_snowman", ("A snowman, in July", "What is left of him"), ({8: 170}, {11: 200})),
                            ("nobody_suit", ("A suit with nobody in it, swinging", "It slides off its hanger"), ({8: 185}, {11: 215})))[k]
    steps = ((0, 1), (0, 1), (1, 2))[k]
    s.icon(n + 5, 3.0, name, steps[0], colors, looks[0], line, 295, motions[0])
    s.icon(n + 6, 1.1, name, steps[1], colors, looks[1], line, 300, motions[1])


def _refrain_one(s: Score) -> None:
    """Bars 8-15: drop 1. Yellow."""
    s.drop(8, [m.spec(m.SUN, "arcs", color=Y, rotate=246), m.spec(m.STAR12, color=W, rotate=238), m.spec(m.PETALS, "arcs", color=Y, rotate=232), m.spec(m.STAR8, color=C, rotate=248), m.spec(m.BLOOM, "arcs", color=Y, rotate=246)], "DROP 1: the sun comes over the wall")
    s.icon(8, 2.5, "frock_falling", 0, DAY, "She comes down, tipping", 5, 300, {8: 185}, "posts")
    s.beams(9, 1, "petals", Y, W, 2, 0)
    _hands(s, 8, 0, DAY)
    s.beams(10, 1.5, "billow", C, Y, 2, 0)
    s.icon(10, 3.5, "growing_sunflower", 1, ("yellow", "white", "cyan"), "The shoot has a bud on it", 6, 295, {11: 190})
    s.logo(11, 1.8, "knot_halo", ("yellow", "white"), {8: 188})
    s.beams(12, 0, "gusts", C, W, 2.5, 0)
    s.icon(12, 2.5, "peg_gives", 1, DAY, "Off again, over the fence", 7, 300, {8: 180}, "corners")
    s.beams(13, 1, "spokes", Y, W, 2, 0)
    _man(s, 8, 0, DAWN[1:] + ("white",))
    s.title(15, 1)


def _garden(s: Score) -> None:
    """Bars 16-27: verse 1. A thing in the garden for every line, on its held word; the drums between."""
    s.icon(16, 1.1, "garden_dial", 0, NOON, "A sundial, near noon", 9, 290, {8: 172})
    s.icon(16, 3.1, "garden_dial", 1, NOON, "Its shadow gets away from it", 9, 300, {11: 185})
    s.beams(17, 1.6, "long_shadows", C, Y, 3, 0)
    s.icon(18, 1.1, "roof_cockerel", 0, NOON, "A weathercock, swinging", 11, 295, {8: 188})
    s.icon(18, 3.1, "roof_cockerel", 1, NOON, "Its mind made up", 11, 300, {11: 160})
    s.beams(19, 1.6, "billow", Y, C, 3, 1)
    s.icon(20, 1.1, "three_boards", 0, NOON, "A signpost", 12, 295, {8: 170}, word=True)
    s.icon(20, 3.1, "clear_specs", 1, NOON, "Spectacles, and all of it sharp", 12, 300, {8: 176})
    s.beams(21, 1.6, "pegs", C, W, 3, 0)
    s.icon(22, 1.1, "sewn_on_heart", 0, NOON, "A needle, half way round a heart", 14, 290, {11: 170})
    s.icon(22, 3.1, "sewn_on_heart", 1, NOON, "Sewn on", 14, 300, {11: 200})
    s.beams(23, 1.6, "kites", Y, C, 3, 0)
    s.icon(24, 1.1, "heart_and_blind", 0, NOON, "A heart at the window, a blind", 15, 290, {11: 175})
    s.icon(24, 3.1, "plastered_heart", 0, NOON, "A plaster on it", 15, 290, {11: 200})
    s.beams(25, 1.6, "hems", C, Y, 3, 0)
    s.icon(26, 0.5, "tipped_can", 0, DAY, "The kick has gone: a watering can", 17, 290, {11: 150})
    s.icon(26, 2.4, "tipped_can", 1, DAY, "And the bud begins to open", 17, 300, {11: 170})
    s.rise(27, 0.6, 1.4, lambda i: m.spec((m.VLINE, m.STAR8, m.STAR12)[min(2, i)], color=(C, W, Y)[i % 3], rotate=(64, 240, 246)[min(2, i)], zoom=210), "RISER: up through the leaves")


def _refrain_two(s: Score) -> None:
    """Bars 28-35: drop 2. White and yellow, the town."""
    s.drop(28, [m.spec(m.STAR12, color=W, rotate=248), m.spec(m.SAW_RING, "arcs", color=Y, rotate=236), m.spec(m.WEDGES, color=W, rotate=214, zoom=205), m.spec(m.SUN, "arcs", color=Y, rotate=248), m.spec(m.STAR8, color=C, rotate=246)], "DROP 2: over the rooftops")
    s.icon(28, 2.5, "frock_falling", 1, ("yellow", "white", "cyan"), "Head over heels", 18, 305, {8: 192}, "posts")
    s.beams(29, 1, "spokes", W, Y, 2, 1)
    _hands(s, 28, 1, ("white", "yellow", "cyan"))
    s.haze(30, 1.5, "scissor_planes", ("yellow", "white"), "Haze: two blades of light cross over the roofs", 19)
    s.icon(30, 3.5, "growing_sunflower", 2, ("yellow", "white", "cyan"), "The sunflower, half open", 19, 300, {8: 170})
    s.logo(31, 1.75, "knot_hexagon", ("white", "yellow"), {8: 190})
    s.beams(32, 0, "kites", W, Y, 2.5, 1)
    s.icon(32, 2.5, "roof_cockerel", 0, ("white", "yellow", "cyan"), "Past the weathercock", 20, 300, {8: 192}, "corners")
    s.beams(33, 1, "bunting", W, Y, 2, 1)
    _man(s, 28, 1, ("white", "yellow", "cyan"))
    s.builtin(34.8)


def _wind(s: Score) -> None:
    """Bars 36-43, haze: no pictures. The sample sings to itself; beams swing over the room like shadows on a lawn."""
    s.haze(36, 2, "liquid_sky", ("cyan",), "Haze: a sheet of sky, rippling", 22)
    s.beams(37, 0.5, "billow", C, W, 2.5, 2, "Haze: the sheets fill")
    s.haze(37, 3, "fan_swing", ("yellow", "white"), "Haze: beams turning over the lawn", 23)
    s.beams(38, 1.5, "long_shadows", Y, W, 2.5, 1, "Haze: long shadows")
    s.haze(39, 0, "laser_harp", ("cyan", "white"), "Haze: the lines of the wash, plucked", 24)
    s.haze(39, 2, "triangle_corridor", ("yellow", "cyan"), "Haze: a way through between the sheets", 24)
    s.beams(40, 1, "gusts", C, Y, 3, 1, "Haze: a gust")
    s.haze(41, 0.6, "ladder_climb", ("yellow",), "Haze: rungs of light going up", 26)
    s.haze(41, 2.6, "sunburst_breathe", ("yellow", "white"), "Haze: the low sun, straight into the room", 26, {8: 170})
    s.rise(42, 1.6, 4.3, lambda i: m.spec((m.LINE, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(Y, W, C)[i % 3], rotate=(64 - 8 * i) % 65, zoom=205, hmove=(215, 0)[i % 2]), "RISER: one beam, two, eight, twelve, until the light goes")


def _town(s: Score) -> None:
    """Bars 44-59: verse 2, at night. A thing for every line, most of them on its rhyme, the low notes between."""
    N = NIGHT
    s.drop(44, [m.spec(m.STAR8, color=B, rotate=246), m.spec(m.WEDGES, color=W, rotate=236), m.spec(m.STAR12, color=B, rotate=248), m.spec(m.OCTAGON, color=Y, rotate=240, zoom=205), m.spec(m.FAN5, color=B, rotate=232)], "DROP 3: the lights of a town")
    s.icon(44, 2.5, "lantern_string", 0, N, "A tower, and lanterns on a string", 28, 295, {8: 172})
    s.icon(45, 1.5, "shopping_pile", 1, N, "Bags and boxes", 28, 300, {11: 195})
    s.icon(45, 3.5, "moon_asleep", 0, ("blue", "yellow", "white"), "A moon asleep, dreaming", 29, 295, {11: 170})
    s.icon(46, 1.6, "small_washing", 1, PAIR, "Two very small ones on the line", 29, 305, {11: 180})
    s.beams(47, 0, "windows", B, Y, 2, 0)
    s.icon(47, 2, "car_home", 1, N, "A house, the car home", 30, 295, {8: 174})
    s.icon(48, 1.6, "slipped_photo", 0, PAIR, "An old snapshot of the two of them", 31, 300, {8: 172})
    s.beams(49, 0, "headlamps", B, W, 1.8, 0)
    s.icon(49, 1.8, "frock_seesaw", 0, PAIR, "A seesaw: she is up", 32, 300, {11: 175})
    s.icon(50, 0, "frock_seesaw", 1, PAIR, "And down", 33, 300, {11: 195})
    s.icon(50, 2, "turned_table", 1, N, "A table, right over", 33, 300, {11: 215})
    s.icon(51, 0.4, "two_can_phone", 0, N, "Two cans and a string: news travels", 34, 305, {11: 215})
    s.icon(51, 3.5, "bitten_lolly", 0, ("blue", "yellow", "white"), "An ice lolly", 35, 290, {8: 172}, word=True)
    s.icon(52, 2, "shirt_thinks", 0, PAIR, "The shirt has something on its mind", 36, 300, {11: 160})
    s.icon(53, 1, "brick_on_brick", 1, ("blue", "yellow", "white"), "A wall going up again", 36, 295, {11: 170})
    s.icon(53, 3.4, "hollow_frock", 0, PAIR, "She walks by, her heart left behind", 37, 300, {11: 185})
    s.beams(54, 2, "headlamps", B, Y, 2.4, 1)
    s.icon(55, 0.4, "nobody_suit", 0, ("yellow", "blue", "white"), "The suit: nobody in it", 38, 295, {8: 178})
    s.beams(55, 3, "windows", B, W, 1.2, 2, most=4)
    s.icon(56, 1, "carved_trunk", 1, ("blue", "yellow", "white"), "A heart cut in a tree, still there", 39, 295, {8: 172})
    s.icon(56, 3.2, "over_the_shades", 1, ("blue", "yellow", "white"), "A look over the sunglasses", 40, 305, {8: 150, 11: 230})
    s.icon(57, 1.3, "growing_sunflower", 4, ("yellow", "blue", "white"), "The sunflower wilts under it", 40, 295, {11: 185})
    s.icon(57, 3.6, "lamp_stroll", 0, PAIR, "The suit and the dress, under a lamp", 41, 300, {8: 158, 11: 190})
    s.icon(58, 2.1, "basket_cycle", 0, PAIR, "And a bicycle goes past them", 42, 305, {8: 165, 11: 200})
    s.icon(59, 0.6, "shirt_laughs", 1, PAIR, "The shirt cannot stop laughing", 43, 300, {8: 150, 11: 235})


def _refrain_three(s: Score) -> None:
    """Bars 60-67: the peak begins, and the only rainbow."""
    s.rainbow, six = True, m.RAINBOW
    s.drop(60, [m.spec(m.SUN, "arcs", color=six[0], rotate=248), m.spec(m.STAR12, color=six[1], rotate=238), m.spec(m.PETALS, "arcs", color=six[2], rotate=246), m.spec(m.WEDGES, color=six[3], rotate=240, zoom=205), m.spec(m.STAR8, color=six[5], rotate=250)], "DROP 4: every colour at once")
    s.icon(60, 2.5, "frock_falling", 2, SIX, "She comes down under a parasol, in no hurry", 44, 305, {8: 188}, "corners")
    s.beams(61, 1, "petals", W, W, 2, 2)
    _hands(s, 60, 2, SIX)
    s.beams(62, 1.5, "spokes", W, W, 2, 2)
    s.logo(62, 3.5, "knot_rainbow", SIX[:2], {8: 200})
    s.icon(63, 1.7, "growing_sunflower", 3, SIX, "The sunflower, wide open", 45, 310, {8: 196})
    s.beams(64, 0, "gusts", W, W, 2.5, 2)
    s.icon(64, 2.5, "basket_cycle", 1, SIX, "The bicycle, flat out", 46, 310, {11: 220}, "corners")
    s.beams(65, 1, "kites", W, W, 2, 2)
    _man(s, 60, 2, SIX)
    s.beams(66, 3.5, "hems", W, W, 2.5, 2)
    s.icon(67, 2, "line_frock", 1, SIX, "And she is back on the line", 47, 305, {11: 215})


def _whole_wash(s: Score) -> None:
    """Bars 68-75: the sample sings, the whole wash is out and it dances."""
    s.beams(68, 0.5, "petals", W, W, 2.5, 3)
    s.icon(68, 3, "washing_waltz", 0, SIX, "The two of them dance", 48, 310, {8: 190})
    s.icon(69, 1, "washing_waltz", 1, SIX, "And turn", 49, 310, {8: 205})
    s.beams(69, 3.5, "billow", W, W, 2.5, 4)
    s.icon(70, 2, "sunflower_field", 0, SIX, "A field of sunflowers", 50, 310, {8: 185})
    s.icon(71, 0.3, "sunflower_field", 1, SIX, "All of them turn round", 50, 310, {11: 220})
    s.logo(71, 2.5, "wall_corners", SIX[:2], {8: 195})
    s.builtin(72.15)
    s.title(74, 0)
    s.rise(75, 0, 3.5, lambda i: m.spec((m.SUN, m.STAR12, m.WEDGES)[i % 3], "arcs" if i % 3 == 0 else "lines", color=m.RAINBOW[(2 * i) % 7], rotate=(246, 216)[i % 2], zoom=215), "Petals coming off, faster and faster, to the last kick")
    s.rainbow = False


def _credits(s: Score) -> None:
    """Bars 76-80: the band has stopped. The artist on the line, the title by hand, the line."""
    first, last = MAKER.split()
    s.pic(76, 0, f"Credit: {MAKER}, on two lines of washing", _two_lines(first, last, 150), {11: 115}, None, "credit", MAKER)
    s.titles = 3
    s.title(78, 0)
    s.pic(79, 2, "The bare line again", _lines([[[-336, 60], [-170, 20], [0, 4], [170, 20], [336, 60]]], "white"), {11: 110}, look="bare line")
    s.dark(bar(END), "dark")


PARTS = (_morning, _refrain_one, _garden, _refrain_two, _wind, _town, _refrain_three, _whole_wash, _credits)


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
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)                                                    # noqa: E731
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
