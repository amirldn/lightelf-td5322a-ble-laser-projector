"""SWEET, BROCKHAMPTON: one biscuit goes down the line in a cake factory that cuts seven figures and builds one cake.

    .venv/bin/python -m shows.tracks.sweet_brockhampton             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.sweet_brockhampton --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.sweet_brockhampton --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.sweet_brockhampton --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/sweet-brockhampton.mp3, 274.274 s decoded, the row's own length)
  Tempo    A fit to the kicks gives 92.00 BPM; combs over the kick, the clap and the hats each give 92.00 too.
  Bar one  0.247 s, so bar n starts at 0.247 + 2.6087 n. The low end comes back within 15 ms of that line at bars 1, 9, 17, 25, 33, 41, 49, 57,
           65, 73, 81, 89, 97, 101 and 103: no drift from end to end. Claps are on beats 1 and 3 (counted from 0) of every bar with drums.
  Eights   The whole song is eight-bar turns, and the LAST bar of each loses its bass: 8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88 and 96 hold a fifteenth
           of the low end of the bars round them (40 and 80 are close to silent). So the drops are the bars after those: that is the song's own trick.
  Drums    One two-bar pattern, read by folding the bars over each other. Kicks on beats 0, .75, 1.25, 1.5, 2, then 0, .75, 1.25, 1.5, 2, 2.75, 3.25,
           3.5: a little roll round the first clap. That is KICKS, and the lists here change on it.
  Weight   Hooks (17, 57, 89) carry about a third more low end than verses; 73-79 a third of it. From bar 97 a sustained bass doubles it for
           four bars, then the record fades from 101 to a last note in 104. So the peak is at the very end: 97-100.
  Voice    The timings that came with the page run 0.3-0.5 of a bar early and unevenly, so they were used only to know which line is which. ONSETS is
           read off the voice with the two-bar groove taken out of the spectrum: good to a quarter of a beat in the verses. Less sure (half a
           beat): the hooks, where the voice is chopped into the loop, and lines 26-31, 67-73 and 75-78, which run into each other.

  bars     what is heard                      what is seen
  0        the loop with no bass              the press comes down: a gingerbread man
  1-8      verse 1, one voice                 DROP. Strawberry and cream. He has bones piped on, he howls, he stands apart, there are three of him
  9-16     four questions, four more          the mixer jams, a mirror, empty pockets then full ones, a house key, a head too big, a gull
  17-24    HOOK                               DROP. Neapolitan: a lace twists, mitts, icing on three biscuits and a wrist, a jar of his own. One layer
  25-40    verse 2, the fast one              DROP. Mint and cream: ice-cream mountains, the cutter splits, a hot dog, a clam, plans, a flying cake tin, a sea
                                              of milk; then he is dunked, icing sugar falls (built-in), and two layers
  41-56    verse 3, the loud drawl            DROP. Custard: a badge nobody can read, an arrow that misses, a doughnut on a pool, bees, a street, cocoa,
                                              woods, honey, a burger. Three layers
  57-64    HOOK                               DROP. A wheel of licorice; the tray jumps. Four layers
  65-72    verse 4                            DROP. Strawberry and mint: a clean record, a dinosaur, a duck in dark glasses, a box on wheels, a bus
  73-80    the drums thin, sung               HAZE ONLY: inside the cake. One sheet of light a bar until there are five: the fifth layer
  81-88    verse 5, over the loop             DROP. Mint: a tape player, a disc, frosted hair, a dream of cake, wafers falling, a stone splits
  89-96    HOOK                               DROP. The laces tie themselves in a heart; a dancer (built-in). Six layers, then the only riser
  97-100   the hook over the big bass         PEAK, THE ONLY RAINBOW: seven layers and all seven figures round them
  101-104  it fades                           thanks to the band, the bakery sign, and he sleeps

THE MOTIF is the cake, a layer more each time an eight-bar hole comes round: 1, 2, 3, 4, five sheets of light, 6, and 7 at the peak.
THE SECOND ONE is the press, and the seven figures it cuts: man, star, heart, wolf, tree, house, moon. They only meet at the peak.
THE LEAD is the gingerbread man. He comes out of the press in bar 0 and is asleep on a wafer in bar 103, dreaming of the cake.
A HOOK THAT KEEPS COMING BACK never looks the same: licorice as two laces, as something he is wound up in, as a wheel, as a heart; mitts with a tray, with
the tray jumping, with a cake; icing on biscuits, a watch, a bracelet. `the_title(k)` prints the title seven ways.
COLOUR: strawberry (red, violet), mint (cyan, green), cream (white), custard (yellow) for the honey verse. Three at most, but for PEAK to CALM.
TYPE: Futural capitals set down like biscuits on a belt, each tipped a little the other way. Frames with letters only ever bend.
NOT the other sweet shows: nothing is sold here, it is made. Belts, cogs, whisks and rollers move the lists, on this song's own roll.
WORDS: the page is optional, read at runtime; WORDS lets three plain words through by digest. Pictures and times are the same without it.
Lines about drink, medicine, guns, gangs or a named person get honey, a cocoa fountain, a running biscuit, a bee.
No size pulse anywhere.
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

TITLE = "SWEET"
ARTIST = "BROCKHAMPTON"
AUDIO = "music/sweet-brockhampton.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "sweet-brockhampton-lyrics.txt"
DURATION = 274.274

BPM = 92.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.247
END = (104, 2.4)                              # the last note has gone by here
GAP = 0.42                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "the press"), (1, "verse 1: strawberry"), (9, "eight questions"), (17, "hook 1"), (25, "verse 2: mint"), (40, "two layers"), (41, "verse 3: custard"),
            (57, "hook 2"), (65, "verse 4"), (73, "haze: inside the cake"), (81, "verse 5"), (89, "hook 3"), (97, "hook 4: RAINBOW"), (101, "it fades"))
DROPS = (1, 17, 25, 41, 57, 65, 81, 89, 97)
HOLES = tuple(range(8, 97, 8))                # the bars with no bass
PEAK, CALM = 97, 101                          # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("sweet")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {39: ("prog:animation_a:0", 0.8, 3.6), 93: ("prog:animation_b:8", 0.7, 4.3)}       # bar: (falling sparkles / a dancer, from which beat, for how many)
WORD, MAKER = "SWEET", "BROCKHAMPTON"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DOUGH, HOOK, MINTED, CUSTARD, BOTH, FRESH = ("red", "white", "purple"), ("purple", "white", "cyan"), ("cyan", "white", "green"), ("yellow", "white", "red"), ("red", "white", "cyan"), ("green", "white", "cyan")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

def _hook(n: int) -> tuple:
    """The four lines of the hook, twice: a line a bar."""
    return tuple((n + 4 * turn + i, beat) for turn in (0, 1) for i, beat in enumerate((0.25, 0.25, 0.5, 0.25)))


ONSETS = ((1, 0.7), (2, 0.35), (3, 0.7), (3, 3.65), (4, 1.65), (4, 3.4), (5, 2.65), (6, 2.1), (7, 3.65),
          (9, 0.6), (10, 0.6), (11, 0.6), (12, 0.6), (13, 0.35), (14, 0.35), (15, 0.4), (16, 0.3),
          *_hook(17),
          (24, 3.6), (26, 0.0), (27, 0.0), (28, 0.0), (28, 3.8), (29, 3.8), (31, 0.5), (32, 0.5), (33, 0.3), (34, 0.25), (35, 0.5), (36, 0.4), (37, 0.0), (38, 1.5),
          (41, 0.5), (43, 0.5), (45, 0.5), (45, 2.5), (47, 0.5), (47, 2.5), (49, 0.45), (50, 1.05), (51, 1.2), (53, 1.0), (55, 1.2),
          *_hook(57),
          (65, 0.3), (66, 0.2), (67, 0.2), (68, 0.4), (69, 0.3), (70, 0.1), (71, 0.0), (72, 0.1),
          (73, 0.0), (73, 3.3), (74, 3.6), (76, 0.0), (77, 0.4), (77, 3.1), (78, 3.3), (79, 3.1),
          (81, 0.5), (82, 0.8), (83, 0.1), (84, 0.25), (85, 0.5), (86, 0.3), (87, 0.55), (88, 0.5),
          *_hook(89), *_hook(97))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {4: (-1, "b5d61dc89a35"), 25: (-1, "c463cdd645ea"), 34: (-1, "f2e40fc1edb7")}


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


def slot_report(lyrics: str | None = None) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed; a star marks the places that use one."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in WORDS else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its icing, 2 a third colour ---------------

_arc, _all = icons.arc, icons.arrange


def _rot(pts: list, deg: float, x: float = 0, y: float = 0, s: float = 1.0) -> list:
    c, n = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + s * (px * c - py * n), y + s * (px * n + py * c)] for px, py in pts]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    return _rot([[a, 0], [b, 0]], deg, x, y)


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _man(x: float = 0, y: float = 0, s: float = 1.0, arms: tuple = (0, 0), legs: tuple = (0, 0), lean: float = 0, small: bool = False) -> list:
    """The biscuit: one closed outline. arms: degrees up from level (left, right); legs: how far each foot steps out."""
    def side(a, step):
        c, n = math.cos(math.radians(a)), math.sin(math.radians(a))
        at = lambda along, off: [18 + along * c - off * n, 16 + along * n + off * c]
        if small:
            return [[16, 90], [31, 68], [17, 42], at(56, 13), at(54, -13), [22, -14], [42 + step, -84], [16 + step, -92]]
        return [[18, 89], [31, 70], [28, 48], [16, 34], at(40, 15), at(58, 10), at(60, -6), at(42, -13), [24, -14], [44 + step, -74], [36 + step, -92], [14 + step, -90], [4, -46]]
    right, left = side(arms[1], legs[1]), [[-px, py] for px, py in side(arms[0], legs[0])]
    whole = [*right, [0, -44], *left[::-1], right[0]] if small else [[0, 94], *right, *left[::-1], [0, 94]]
    return _rot(whole, lean, x, y, s)


def _face(x: float, y: float, s: float = 1.0, mood: int = 0) -> list:
    """Two eyes and a mouth for a biscuit standing at x, y: 0 content, 1 downcast, 2 singing out."""
    put = lambda pts: [[x + s * px, y + s * py] for px, py in pts]
    mouth = (_arc(0, 60, 12, 9, 200, 340, 3), _arc(0, 46, 11, 8, 160, 20, 3), _arc(0, 54, 8, 9, 90, 450, 6))[mood]
    return [put([[e - 3, 72], [e + 3, 70]]) for e in (-11, 11)] + [put(mouth)]


def _heart(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0) -> list:
    return _rot([(0, -84), (-78, 4), (-88, 42), (-58, 74), (-22, 68), (0, 40), (22, 68), (58, 74), (88, 42), (78, 4), (0, -84)], turn, x, y, s)


WOLF = [[-36, -90], [-60, -52], [-86, -40], [-92, -8], [-74, -22], [-56, -20], [-34, 18], [-14, 40], [-12, 74], [4, 56], [20, 54], [60, 28], [58, 16], [26, 10], [30, -30], [38, -78], [52, -90], [-36, -90]]
HOWL = [[-36, -90], [-60, -52], [-86, -40], [-92, -8], [-74, -22], [-56, -20], [-34, 12], [-30, 42], [-52, 48], [-20, 66], [4, 100], [16, 96], [18, 82], [32, 80], [14, 48], [26, 6], [30, -30], [38, -78], [52, -90], [-36, -90]]
CLOUD = [(-60, -20), (-86, -4), (-82, 24), (-56, 32), (-40, 56), (-6, 58), (14, 42), (44, 50), (70, 30), (70, 4), (88, -8), (70, -26), (-60, -20)]


def _seventh(i: int, x: float = 0, y: float = 0, s: float = 1.0) -> list:
    """The seven figures the factory cuts: a man, a star, a heart, a wolf, a tree, a house, a moon."""
    i %= 7
    if i == 0:
        return _man(x, y, s, (12, 12), small=True)
    if i == 2:
        return _heart(x, y, s)
    pts = {1: [_rot([[(96, 50)[j % 2], 0]], 90 + 36 * j)[0] for j in range(11)], 3: WOLF,
           4: [[-12, -92], [-12, -64], [-72, -64], [-34, -14], [-54, -14], [-20, 34], [-36, 34], [0, 94], [36, 34], [20, 34], [54, -14], [34, -14], [72, -64], [12, -64], [12, -92], [-12, -92]],
           5: [[-62, -86], [-62, 6], [-88, 6], [0, 92], [88, 6], [62, 6], [62, -86], [-62, -86]],
           6: _arc(-14, 0, 88, 88, 62, 298, 9) + _arc(14, 0, 68, 80, 285, 75, 6)}[i]
    return [[x + s * a, y + s * b] for a, b in pts]


def _press(k: int = 0) -> list:
    """The cutting press: its head comes down on the belt and one of the seven figures is left, another each step."""
    k %= 7
    return [(2, [[-60, 98], [60, 98], [60, 66], [-60, 66], [-60, 98]]), (2, [[-84, 100], [-84, -72]]), (2, [[84, 100], [84, -72]]), (0, _seventh(k, 0, -10, 0.62)),
            (2, [[-100, -72], [100, -72]]), *[(1, _arc(x, -86, 11, 11, 0, 360, 6)) for x in (-60, 0, 60)], *[(1, [[s * 46, y], [s * 66, y + 12]]) for s in (-1, 1) for y in (-44, 26)]]


def _tiers(k: int = 0) -> list:
    """The cake: k + 1 layers, a candle on top, and from the third on a row of piping."""
    n = k % 7 + 1
    top = {1: -34, 2: -2, 3: 24, 4: 44, 5: 58, 6: 64, 7: 68}[n]
    h = (top + 80) / n
    wide = [88 - (62 / max(1, n - 1) if n > 1 else 0) * i for i in range(n)] if n > 1 else [80]
    left = [p for i, w in enumerate(wide) for p in ([-w, -80 + i * h], [-w, -80 + (i + 1) * h])]
    outline = left + [[-x, y] for x, y in left[::-1]] + [left[0]]
    out = [(0, outline), (2, [[-100, -90], [100, -90]])]
    out += [(1, [[-w, -80 + i * h], [w, -80 + i * h]]) for i, w in list(enumerate(wide))[1:]]
    if n < 5:
        w, y = wide[0], -80 + h
        out.append((1, [[-w + 2 * w * i / 8, y - (0 if i % 2 == 0 else min(16, h * .5))] for i in range(9)]))
    return out + [(2, [[0, top], [0, top + 16]]), (1, [[0, top + 18], [-6, top + 25], [0, top + 34], [6, top + 25], [0, top + 18]])]


def _belt(k: int = 0) -> list:
    """The line: 0 two blanks of dough and a biscuit, 1 three biscuits, 2 the middle one is a wolf."""
    k %= 3
    out = [(2, [[-90, -44], [90, -44], [100, -58], [90, -72], [-90, -72], [-100, -58], [-90, -44]]), *[(2, _arc(x, -58, 9, 9, 0, 360, 3)) for x in (-66, 66)]]
    if k == 0:
        return out + [(1, _arc(x, -14, 26, 24, 0, 360, 8)) for x in (-66, 0)] + [(0, _man(66, 0, 0.42, small=True))]
    row = [(0, _man(x, 0, 0.42, (20, -20) if x < 0 else (-20, 20), small=True)) for x in ((-66, 0, 66) if k == 1 else (-66, 66))]
    return out + row + ([(1, [[a * 0.44, b * 0.44 - 3] for a, b in WOLF])] if k == 2 else [])


def _bones(k: int = 0) -> list:
    """The biscuit with bones piped on it, arms down and then up."""
    a = (-24, 34)[k % 2]
    out = [(0, _man(0, 0, 1.0, (a, a))), *[(1, s) for s in _face(0, 0, 1.0, 2 * (k % 2))], (1, [[0, 34], [0, -34]]), *[(1, [[-13, y + 3], [0, y], [13, y + 3]]) for y in (20, 4, -12)]]
    return out + [(1, _rot([[8, 0], [48, 0]], a if s > 0 else 180 - a, s * 18, 16)) for s in (-1, 1)] + [(1, [[s * 10, -40], [s * 27, -78]]) for s in (-1, 1)]


def _wolf(k: int = 0) -> list:
    """The wolf biscuit: 0 sitting, 1 howling at a moon of icing, 2 its howl going up."""
    k %= 3
    out = [(0, [[a * 0.95 - 8, b * 0.95 - 6] for a, b in (HOWL if k else WOLF)]), (1, [[-34, -74], [-22, -30], [-2, -8]]), (1, [[4, -72], [8, -34]])]
    if not k:
        return out + [(1, [[8, 34], [16, 34]]), (2, _ray(72, 72, 0, -12, 12)), (2, _ray(72, 72, 90, -12, 12))]
    out.append((2, _arc(74, 66, 24, 24, 0, 360, 10)))
    return out + ([(2, _arc(14, 80, r, r, 95, 150, 3)) for r in (22, 36)] if k == 2 else [(2, _arc(68, 72, 6, 6, 0, 360, 4))])


def _apart(k: int = 0) -> list:
    """A tray of biscuits in a row, and one at the edge: 0 looking on, 1 its head down."""
    k %= 2
    out = [(0, _man(x, 26, 0.5, (24, 24), small=True)) for x in (-70, -8)]
    return out + [(1, _man(72, -34, 0.62, (-30, -30), lean=(0, -9)[k], small=True)), (2, [[-104, -26], [28, -26]]), (2, [[36, -94], [108, -94]]), *[(1, s) for s in _face(72 + 6 * k, -34, 0.62, 1)]]


def _whisked(k: int = 0) -> list:
    """The biscuit with a whisk going in its head, and sprinkles everywhere."""
    k %= 2
    out = [(0, _man(0, -28, 0.78, ((40, -10), (-10, 40))[k])), *[(1, s) for s in _face(0, -28, 0.78, 2)], (2, [[(-14, 14)[k], 100], [(-6, 6)[k], 70]])]
    out += [(2, _rot(_arc(0, 0, w, 24, 0, 360, 6), (-14, 14)[k], (-2, 2)[k], 56)) for w in (6, 15)]
    return out + [(1, _ray(x, y, d, 0, 16)) for x, y, d in (((-60, 62, 40), (-84, 26, 100), (52, 66, 150), (80, 34, 20), (-74, -30, 60), (72, -22, 120)) if k else ((-46, 74, 100), (-80, 44, 20), (62, 54, 80), (84, 14, 140), (-82, -8, 150), (84, -36, 30)))]


def _same(k: int = 0) -> list:
    """A cutter and what it cut: 0 the hole and the biscuit, 1 the same one three times over."""
    if k % 2:
        return [(i % 2, _man(x, 0, 0.72, (18, 18), small=True)) for i, x in enumerate((-66, 0, 66))] + [(2, [[-104, -74], [104, -74]])]
    return [(2, _rect(46, 72, -54, 0)), (1, _man(-54, 0, 0.6, (18, 18), small=True)), (0, _man(50, 0, 0.7, (18, 18))), *[(1, s) for s in _face(50, 0, 0.7)]]


def _flats(k: int = 0) -> list:
    """A gingerbread block of flats, icing on the roof; the lights change over."""
    wall = [[-64, -90], [-64, 58], [64, 58], [64, -90], [-64, -90]]
    out = [(0, wall), (1, [[-74, 58], [-60, 78], [60, 78], [74, 58], [58, 48], [42, 58], [26, 46], [10, 58], [-8, 46], [-26, 58], [-42, 46], [-58, 58], [-74, 58]]), (2, [[-13, -90], [-13, -56], [13, -56], [13, -90]])]
    lit = ((-38, 26), (0, -4), (38, 26), (-38, -36), (38, -36)) if k % 2 else ((0, 26), (-38, -4), (38, -4), (-38, -60), (38, -60))
    return out + [(1, _rect(11, 10, x, y)) for x, y in lit]


def _clapper(k: int = 0) -> list:
    """A clapperboard with the biscuit's face on it: open, then shut."""
    stick = [[-84, 0], [84, 0], [84, 22], [-84, 22], [-84, 0]]
    marks = [[[x, 0], [x + 20, 22]] for x in (-54, -14, 26)]
    turn = (20, 0)[k % 2]
    return [(0, _rect(84, 50, 0, -30)), (0, _rot(stick, turn, 0, 26 + (22 if turn else 0))), *[(1, _rot(s, turn, 0, 26 + (22 if turn else 0))) for s in marks], (2, _arc(0, -30, 34, 34, 0, 360, 11)),
            *[(1, [[p[0] * 1.3, (p[1] - 64) * 1.4 - 30] for p in s]) for s in _face(0, 0, 1.0, 2 * (k % 2))]]


def _wing(k: int = 0) -> list:
    """A chicken drumstick that has kept its wings: up, then down."""
    up = (34, -30)[k % 2]
    out = [(0, _arc(0, 6, 34, 46, 250, 610, 13)), (2, [[-7, -36], [-6, -70], [-18, -82], [-6, -94], [0, -86], [8, -94], [18, -80], [7, -70], [7, -36]]), (0, [[-16, 24], [-6, 34]]), (0, [[6, 8], [16, 16]])]
    for s in (-1, 1):
        out += [(1, [[s * 32, 18], [s * 66, 18 + up], [s * 100, 14 + up * 1.3], [s * 86, 2 + up * 0.8], [s * 74, 0 + up * 0.7], [s * 62, -8 + up * 0.4], [s * 34, -6]])]
    return out


def _stack(k: int = 0) -> list:
    """Bills in a pile that reaches the ceiling; on the second step it leans and the top one is off."""
    k %= 2
    out = [(2, [[-100, 92], [100, 92]]), (2, [[-90, -92], [90, -92]])]
    for i in range(8):
        x = (8, -6)[i % 2] + (i * i * 0.9 if k else 0)
        out.append((i % 2, _rot([[-44, -9], [-44, 9], [44, 9], [44, -9], [-44, -9]], (-4 * k if i > 3 else 0), x, -80 + 21 * i)))
    return out + ([(1, _rot(_rect(26, 16), 28, -70, 54)), (2, [[-84, 50], [-62, 62]])] if k else [(2, [[-16, 67], [18, 67]])])


def _mixer(k: int = 0) -> list:
    """The stand mixer: 0 stopped with a spanner in the bowl, 1 a spring out and smoke."""
    out = [(0, [[-70, -88], [70, -88], [70, -74], [-34, -74], [-34, 20], [-52, 42], [-44, 74], [60, 74], [74, 56], [60, 32], [-16, 32], [-16, -74]]), (2, [[2, -8], [8, -54], [22, -70], [48, -70], [62, -54], [68, -8], [2, -8]]), (1, [[34, 32], [34, -8]])]
    if k % 2:
        return out + [(1, [[-20 + (10 if j % 2 else -10), 74 + 6 * j] for j in range(5)]), *[(1, [[x, 78], [x - 8, 86], [x + 4, 96], [x - 4, 106]]) for x in (24, 50)], (2, [[82, 40], [96, 48]]), (2, [[82, 16], [98, 10]])]
    return out + [(1, _rot([[-6, -34], [-6, 26], [-16, 36], [-12, 48], [-4, 42], [4, 42], [12, 48], [16, 36], [6, 26], [6, -34]], -34, 52, 12))]


def _mirror(k: int = 0) -> list:
    """The biscuit at a mirror: 0 a question looks back, 1 a star does."""
    k %= 2
    out = [(0, _man(-52, -8, 0.82, (-20, 34))), *[(1, s) for s in _face(-52, -8, 0.82, (1, 0)[k])], (2, _arc(56, 18, 38, 58, 0, 360, 13)), (2, [[40, -34], [30, -92]]), (2, [[72, -34], [82, -92]])]
    if k:
        return out + [(1, _seventh(1, 56, 18, 0.28))]
    return out + [(1, [[44, 36], [48, 50], [60, 52], [68, 40], [58, 24], [56, 8]]), (1, [[56, -6], [57, -12]])]


def _pockets(k: int = 0) -> list:
    """Dungarees: 0 the pockets turned out with nothing in them, 1 stuffed, coins coming out."""
    out = [(0, [[-40, 60], [-52, 4], [-58, -92], [-10, -92], [0, -30], [10, -92], [58, -92], [52, 4], [40, 60], [-40, 60]]), (0, [[-30, 60], [-34, 96]]), (0, [[30, 60], [34, 96]]), (2, [[-24, 52], [-24, 22], [24, 22], [24, 52]])]
    for s in (-1, 1):
        if k % 2:
            out += [(1, _arc(s * 50, -18, 26, 28, 90, 90 + s * -330, 8)), (1, _arc(s * 62, 24, 11, 11, 0, 360, 6)), (2, _arc(s * 86, 44, 10, 10, 0, 360, 6))]
        else:
            out += [(1, [[s * 48, 0], [s * 78, 4], [s * 92, -22], [s * 74, -34], [s * 54, -14]]), (2, [[s * 84, 18], [s * 94, 28]])]
    return out


def _cane(k: int = 0) -> list:
    """A question mark made of candy cane, its stripes moving; two of them on the second step."""
    def one(x, s, p):
        curve = [(-34, 44), (-26, 74), (6, 88), (36, 68), (36, 38), (8, 14), (2, -30)]
        back = [(-14, 44), (-8, 60), (6, 68), (17, 58), (17, 42), (-10, 18), (-18, -30)]
        out = [(0, [[x + s * a, s * b] for a, b in [*curve, *back[::-1], curve[0]]]), (0, _arc(x - 8 * s, -58 * s, 13 * s, 13 * s, 0, 360, 7))]
        return out + [(1, [[x + s * curve[i][0], s * curve[i][1]], [x + s * back[j][0], s * back[j][1]]]) for i, j in ((1, 1), (2, 3), (3, 4), (5, 5))[p:]]
    return one(-48, 0.9, 0) + one(48, 0.9, 1) if k % 2 else one(0, 1.08, 0)


def _paid(k: int = 0) -> list:
    """A gingerbread house, and the key to it: held out, then in the door."""
    out = [(0, [[-70, -86], [-70, 4], [28, 4], [28, -86], [-70, -86]]), (1, [[-88, 0], [-21, 74], [46, 0], [32, -8], [18, 2], [4, -8], [-8, 2], [-21, -8], [-34, 2], [-46, -8], [-60, 2], [-74, -8], [-88, 0]]), (0, [[-34, -86], [-34, -40], [-8, -40], [-8, -86]]), (1, _heart(-21, 30, 0.17))]
    x, y, t = ((74, 26, 90), (40, -58, 180))[k % 2]
    return out + [(2, _rot(_arc(-22, 0, 14, 14, 0, 360, 8), t, x, y)), (2, _rot([[-8, 0], [34, 0], [34, -12]], t, x, y)), (2, _rot([[22, 0], [22, -10]], t, x, y))] + ([(1, _ray(-21, -18, d, 66, 84)) for d in (160, 200)] if k % 2 else [])


def _swollen(k: int = 0) -> list:
    """The biscuit on a stand, its head too big for it; bigger still, with a paper crown, on the second step."""
    k %= 2
    r = (36, 50)[k]
    y = (32, 26)[k]
    out = [(0, _arc(0, y, r, r, -60, 240, 12)), (0, [[-r * 0.5, y - r * 0.86], [-34, -34], [-44, -26], [-48, -38], [-16, -56], [-24, -76], [24, -76], [16, -56], [48, -38], [44, -26], [34, -34], [r * 0.5, y - r * 0.86]]), (2, [[-50, -96], [-42, -78], [42, -78], [50, -96], [-50, -96]])]
    out += [(1, [[p[0] * r / 28, y + (p[1] - 62) * r / 28] for p in s]) for s in _face(0, 0, 1.0)]
    top = y + r
    return out + ([(2, [[-34, top - 14], [-38, top + 18], [-16, top + 4], [0, top + 24], [16, top + 4], [38, top + 18], [34, top - 14]])] if k else [(1, [[s * 60, 40], [s * 72, 40 + 10 * s]]) for s in (-1, 1)])


def _gull(k: int = 0) -> list:
    """A seagull off with a biscuit: wings up, wings down, two more behind it."""
    up = (1, -1)[k % 2]
    bird = [(0, [[-60, -6], [-24, 14], [20, 16], [38, 28], [54, 22], [70, 12], [50, 8], [30, -10], [-14, -14], [-60, -6]]), (1, [[-14, 14], [-26, 14 + 40 * up], [-62, 14 + 66 * up], [-46, 14 + 30 * up], [-36, 10]]), (1, [[18, 15], [14, 14 + 44 * up], [-18, 14 + 74 * up], [-4, 14 + 32 * up], [0, 15]]), (1, [[45, 20], [48, 20]])]
    far = [(2, [[x - 18, y + 8 * up], [x - 6, y + 12 * up], [x, y], [x + 6, y + 12 * up], [x + 18, y + 8 * up]]) for x, y in ((66, 78), (-76, -66 * up - 10))]
    return bird + far + [(0, _man(74, -28, 0.44, (24, 24), small=True))]


def _lace(k: int = 0) -> list:
    """Licorice: 0 two laces wound round each other, 1 the winding moved on, 2 a wheel of it, 3 one lace tied in a heart."""
    k %= 4
    if k < 2:
        phase = (0, math.pi / 2)[k]
        two = [[[34 * math.cos(math.pi * i / 4 + phase + q), -96 + 12 * i] for i in range(17)] for q in (0, math.pi)]
        return [(0, two[0]), (1, two[1]), *[(2, [[s * 60, 70 * t], [s * 78, 70 * t + 14 * s]]) for s in (-1, 1) for t in (-1, 1)]]
    if k == 2:
        coil = lambda r: [_rot([[r + 5.2 * i, 0]], 45 * i)[0] for i in range(17)]
        return [(0, coil(4)), (1, [_rot([[14 + 5.2 * i, 0]], 45 * i)[0] for i in range(16)]), (0, [[62, 58], [84, 78], [100, 74]])]
    loop = [(-46, -78), (30, 10), (62, 48), (44, 80), (10, 72), (0, 40), (-10, 72), (-44, 80), (-62, 48), (-30, 10), (46, -78)]
    return [(0, loop), (1, [[p[0] * 1.24, p[1] * 1.12 - 2] for p in loop]), *[(2, _ray(x, y, d, 0, 12)) for x, y, d in ((-34, 52, 40), (30, 58, 120), (-2, -8, 80), (22, -46, 30), (-26, -44, 150))]]


def _wound(k: int = 0) -> list:
    """The biscuit with licorice wound round it: round its middle, then up to the neck."""
    k %= 2
    out = [(0, _man(0, 0, 0.98, ((6, 6), (24, 24))[k])), *[(1, s) for s in _face(0, 0, 0.98, (0, 2)[k])]]
    out += [(1, [[-34, y], [-12, y - 9], [14, y - 7], [36, y + 5]]) for y in ((6, -10) if not k else (30, 14, -2, -18))]
    return out + [(1, [[36, 11], [66, -18], [84, -14], [92, -44]] if not k else [[36, 35], [54, 62], [74, 66], [90, 94]]), (1, [[-34, (-10, -18)[k]], [-62, -34], [-70, -58], [-94, -66]])]


def _mitts(k: int = 0) -> list:
    """Two oven mitts that can handle it: 0 holding a hot tray, 1 the biscuits jumping, 2 a whole cake held up."""
    k %= 3
    out = []
    y = (-34, -34, -44)[k]
    for s in (-1, 1):
        mitt = [[-20, -46], [-24, 4], [-20, 34], [0, 44], [18, 32], [20, 10], [36, 20], [44, 8], [24, -20], [20, -46], [-20, -46]]
        out += [(0, [[s * p[0], p[1]] for p in _rot(mitt, 14, -64, y)]), (1, [[s * p[0], p[1]] for p in _rot([[-21, -30], [21, -30]], 14, -64, y)])]
    if k == 2:
        return out + [(2, [[-46, 6], [46, 6]]), (1, [[-38, 6], [-38, 32], [-22, 32], [-22, 56], [22, 56], [22, 32], [38, 32], [38, 6]]), (2, [[-22, 32], [22, 32]]), (2, [[0, 56], [0, 74]]), *[(2, _ray(0, 78, d, 14, 26)) for d in (20, 90, 160)]]
    out.append((2, [[-46, 22], [-40, 8], [40, 8], [46, 22]]))
    if k:
        return out + [(1, _seventh(i, x, 60, 0.24)) for i, x in ((2, -40), (5, 0), (1, 40))]
    return out + [(1, _seventh(i, x, 34, 0.24)) for i, x in ((2, -30), (1, 30))] + [(2, [[x, 60], [x - 6, 70], [x + 6, 80], [x, 92]]) for x in (-30, 0, 30)]


def _watch(k: int = 0) -> list:
    """A wristwatch of icing: 0 its hands at one time, 1 at another and shining, 2 a bracelet of sweets."""
    k %= 3
    if k == 2:
        beads = [_rot([[70, 0]], 36 * i)[0] for i in range(10)]
        return [(i % 2, _arc(x, y * 0.72, 17, 17, 0, 360, 5)) for i, (x, y) in enumerate(beads)] + [(2, _ray(76, 62, d, -14, 14)) for d in (0, 90)]
    out = [(0, _arc(0, 0, 48, 48, 0, 360, 14)), (1, _arc(0, 0, 37, 37, 0, 360, 10)), (0, [[-28, 40], [-24, 96], [24, 96], [28, 40]]), (0, [[-28, -40], [-24, -96], [24, -96], [28, -40]]), (1, [[-22, 58], [0, 70], [22, 58]]), (1, [[-22, -58], [0, -70], [22, -58]])]
    out.append((2, ([0, 26], [0, 0], [18, 8]) if not k else ([-24, 8], [0, 0], [6, -20])))
    return out + ([(2, _ray(0, 0, d, 60, 88)) for d in (25, 155, 205, 335)] if k else [(2, _ray(76, 50, d, -12, 12)) for d in (0, 90)])


def _iced(k: int = 0) -> list:
    """Three biscuits and the icing coming down on them: from the bag, then all over."""
    k %= 2
    out = [(0, _man(x, -26, 0.56, (24, 24), small=True)) for x in (-66, 0, 66)]
    if k:
        return out + [(1, [[x + a, b - 26] for a, b in ((-16, 14), (-8, 28), (0, 10), (8, 28), (16, 14))]) for x in (-66, 66)] + [(2, _ray(0, 64, d, -14, 14)) for d in (0, 90)]
    return out + [(2, [[-24, 98], [24, 98], [5, 54], [-5, 54], [-24, 98]]), (2, [[-19, 86], [19, 86]]), (1, [[0, 52], [6, 44], [-6, 36], [4, 28]]), (1, [[-20, 6], [-8, 20], [8, 20], [20, 6]])]


def _jar(k: int = 0) -> list:
    """The biscuit in a jar of its own: 0 the lid coming, 1 shut, and very happy."""
    k %= 2
    out = [(2, [[-52, 56], [-70, 34], [-70, -76], [-54, -92], [54, -92], [70, -76], [70, 34], [52, 56], [-52, 56]]), (0, _man(0, -22, 0.68, ((20, 20), (44, 44))[k])), *[(1, s) for s in _face(0, -22, 0.68)]]
    lid = [[-58, 58], [-58, 74], [-12, 74], [-8, 88], [8, 88], [12, 74], [58, 74], [58, 58], [-58, 58]]
    return out + [(1, _rot(lid, 0 if k else -20, 0 if k else 22, 0 if k else 6))] + ([(1, [[-60, 10], [-60, -30]])] if k else [])


def _cone(k: int = 0) -> list:
    """A mountain range that is an ice cream: 0 two scoops of peak, 1 the flag on top of a third."""
    out = [(0, [[-96, -8], [-52, 40], [-34, 24], [2, 82], [30, 36], [46, 50], [96, -8], [-96, -8]]), (1, [[-22, 44], [-8, 32], [4, 46], [14, 30], [22, 50]]), (1, [[-64, 26], [-52, 14], [-42, 30]]), (2, [[-70, -8], [0, -98], [70, -8]]), (2, [[-42, -8], [18, -74]]), (2, [[42, -8], [-18, -74]])]
    return out + ([(1, [[2, 82], [2, 104], [26, 97], [2, 90]])] if k % 2 else [(1, _arc(74, 66, 12, 12, 0, 360, 7))])


def _mould(k: int = 0) -> list:
    """The biscuit cutter: 0 whole, a crack in it, 1 in two pieces, the biscuit walking out between them."""
    if not k % 2:
        return [(2, _man(0, 0, 1.05, (14, 14))), (0, _man(0, 2, 0.8, (14, 14), small=True)), (1, [[60, 70], [30, 40], [44, 22], [16, 0], [30, -20], [6, -44]])]
    half = _man(0, 0, 0.94, (14, 14), small=True)
    n = len(half) // 2 + 1
    return [(2, _rot(half[:n], -12, 44, 0)), (2, _rot(half[n - 1:], 12, -44, 0)), (0, _man(0, -6, 0.62, (50, 50), (4, 4))), *[(1, s) for s in _face(0, -6, 0.62, 2)], *[(1, _ray(0, 10, d, 74, 94)) for d in (75, 90, 105)]]


def _temple(k: int = 0) -> list:
    """A temple built of wafers: 0 upright, 1 the floor tipped and a column going."""
    out = [(0, [[-92, 38], [0, 88], [92, 38], [-92, 38]]), (1, [[-80, -74], [80, -74]]), (0, [[-94, -88], [94, -88], [94, -74], [-94, -74], [-94, -88]]), (1, _heart(0, 56, 0.16))]
    cols = [(1, _rot([[-9, -52], [-9, 52], [9, 52], [9, -52]], t, x, -18)) for x, t in ((-66, 0), (-22, 0), (22, 0 if not k % 2 else -14), (66, 0))]
    return _all(out + cols, turn=-13, scale=0.94) + [(2, [[-104, -58], [-92, -74]]), (2, [[104, -100], [92, -88]])] if k % 2 else out + cols


def _altar(k: int = 0) -> list:
    """Two biscuits bowing to a cake: up, then right down."""
    k %= 2
    out = [(1, [[-26, -52], [-26, -20], [-15, -20], [-15, 8], [15, 8], [15, -20], [26, -20], [26, -52], [-26, -52]]), (1, [[-15, -20], [15, -20]]), (2, [[-34, -90], [-34, -52], [34, -52], [34, -90]]), (2, [[0, 8], [0, 24]]), *[(2, _ray(0, 34, d, 22, 46)) for d in (30, 60, 90, 120, 150)]]
    return out + [(0, _man(s * 74, -42, 0.52, (36, 36) if not k else (10, 40) if s < 0 else (40, 10), lean=(0, s * 40)[k], small=True)) for s in (-1, 1)]


def _timer(k: int = 0) -> list:
    """The kitchen timer going off: its bell one side, then the other, the whole thing hopping."""
    s = (-1, 1)[k % 2]
    body = [(0, _arc(0, -16, 58, 58, 0, 360, 14)), (1, [[0, 20], [0, -16], [s * 26, -30]]), *[(0, [[t * 30, -66], [t * 44, -90]]) for t in (-1, 1)], *[(2, _arc(t * 40, 48, 24, 20, 20 if t > 0 else 160, 200 if t > 0 else -20, 5)) for t in (-1, 1)], (2, [[0, 42], [0, 58], [s * 18, 66]])]
    return _all(body, turn=-6 * s) + [(1, _arc(s * 58, 50, r, r, 10 if s > 0 else 110, 70 if s > 0 else 170, 3)) for r in (34, 48)]


def _dog(k: int = 0) -> list:
    """A hot dog doing a turn: mustard one way, then the other."""
    k %= 2
    out = [(0, _arc(0, -6, 88, 40, 180, 360, 10)), (1, [[-98, 0], [-104, 16], [-92, 28], [92, 28], [104, 16], [98, 0], [-98, 0]]), (0, [[-86, 28], [-70, 48], [70, 48], [86, 28]]), (2, [[-80 + 20 * i, (22, 6)[(i + k) % 2]] for i in range(9)])]
    out = _all(out, turn=(10, -10)[k], dy=6)
    return out + [(2, [[s * 26, -40], [s * (34 + 10 * (k if s > 0 else 1 - k)), -72], [s * (48 + 10 * (k if s > 0 else 1 - k)), -72]]) for s in (-1, 1)] + [(1, [[x, 72], [x + 5, 80], [x - 5, 88], [x, 96]]) for x in (-34, 0, 34)]


def _cups(k: int = 0) -> list:
    """Three cups and one sweet: 0 it is under the middle one, 1 they have moved and it is under none."""
    k %= 2
    cup = [[-22, -34], [-14, 26], [14, 26], [22, -34], [-22, -34]]
    at = ((-68, 0, 0), (0, 34, -16), (68, 0, 0)) if not k else ((-68, 24, 14), (0, 20, 0), (68, 24, -14))
    out = [(0, _rot(cup, t, x, y - 10)) for x, y, t in at] + [(2, [[-104, -48], [104, -48]])]
    if not k:
        return out + [(1, _arc(0, -34, 11, 11, 0, 360, 7)), (1, [[-11, -34], [-22, -26], [-22, -42], [-11, -34]]), (1, [[11, -34], [22, -26], [22, -42], [11, -34]])]
    return out + [(1, _arc(x, 74, 24, 14, a, b, 4)) for x, a, b in ((-34, 170, 10), (34, 170, 10))] + [(1, [[s * 58, 66], [s * 58, 78], [s * 68, 76]]) for s in (-1, 1)]


def _clam(k: int = 0) -> list:
    """A clam: open on a round white sweet, two eyes on the rim; then snapped shut."""
    k %= 2
    low = [(0, [[-84, -14], [-70, -50], [-30, -74], [30, -74], [70, -50], [84, -14], [-84, -14]]), *[(1, [[x * 0.25, -72], [x, -16]]) for x in (-52, -18, 18, 52)]]
    top = [(0, [[-84, 0], [-74, 38], [-34, 66], [34, 66], [74, 38], [84, 0], [-84, 0]]), *[(1, [[x * 0.3, 64], [x, 2]]) for x in (-52, -18, 18, 52)]]
    if k:
        return low + _all(top, scale=1, dy=-12) + [(2, [[s * 92, 20], [s * 104, 30]]) for s in (-1, 1)] + [(2, [[s * 94, -30], [s * 106, -38]]) for s in (-1, 1)]
    return low + _all(top, dy=14) + [(2, _arc(0, 0, 12, 12, 0, 360, 8)), *[(2, _arc(s * 24, 90, 10, 11, 0, 360, 5)) for s in (-1, 1)]]


def _doctor(k: int = 0) -> list:
    """The biscuit has a check-up: 0 the stethoscope on its buttons, 1 the light box behind it is off."""
    k %= 2
    out = [(0, _man(-34, -4, 0.88, (10, 10))), *[(1, s) for s in _face(-34, -4, 0.88, (2, 0)[k])]]
    if k:
        return out + [(2, _rect(34, 48, 64, 14)), (2, [[32, -32], [96, 60]]), (2, [[64, -34], [64, -88]]), (1, [[-34, 18], [-34, 22]]), (1, [[-34, -6], [-34, -2]])]
    return out + [(2, _arc(-34, 6, 11, 11, 0, 360, 7)), (2, [[-23, 6], [10, -30], [50, -34], [70, -6], [70, 30]]), (2, [[52, 72], [54, 46], [70, 30], [86, 46], [88, 72]])]


def _plans(k: int = 0) -> list:
    """The plans for the cake: drawing compasses and half of it; then all of it, measured."""
    k %= 2
    cake = [[-72, -62], [-72, -26], [-50, -26], [-50, 8], [-26, 8], [-26, 40], [14, 40], [14, 8], [38, 8], [38, -26], [60, -26], [60, -62], [-72, -62]]
    out = [(2, _rect(100, 84)), (0, cake if k else cake[:7])]
    if k:
        return out + [(0, [[-50, -26], [38, -26]]), (0, [[-26, 8], [14, 8]]), (1, [[78, -62], [78, 40]]), (1, [[70, 40], [86, 40]]), (1, [[70, -62], [86, -62]]), (1, [[-6, 40], [-6, 62]])]
    return out + [(1, [[24, -54], [46, 58], [68, -54]]), (1, _arc(46, 66, 8, 8, 0, 360, 6)), (1, [[33, -10], [59, -10]]), (2, _arc(24, -54, 44, 20, 0, 70, 4))]


def _saucer(k: int = 0) -> list:
    """A flying cake tin: 0 its beam lifts the biscuit, 1 off for a lap, 2 over the parking bays, none of them wide enough."""
    k %= 3
    ship = [(0, [[-88, 48], [-60, 32], [60, 32], [88, 48], [60, 62], [-60, 62], [-88, 48]]), (1, [[-34, 62], [-28, 86], [0, 96], [28, 86], [34, 62]]), *[(2, _arc(x, 47, 6, 6, 0, 360, 4)) for x in (-44, 0, 44)]]
    if k == 0:
        return ship + [(2, [[-40, 30], [-66, -92]]), (2, [[40, 30], [66, -92]]), (0, _man(0, -34, 0.56, (50, 50), (8, 8))), *[(1, s) for s in _face(0, -34, 0.56, 2)]]
    if k == 1:
        return _all(ship, turn=20, scale=0.9, dx=26, dy=-4) + [(2, [[-100, -60 + 24 * i], [-52 + 10 * i, -44 + 22 * i]]) for i in range(3)] + [(1, _arc(-60, 70, 12, 12, 0, 360, 6))]
    return _all(ship, dy=0) + [(2, [[x * 0.6, -28], [x, -88]]) for x in (-100, -50, 0, 50, 100)] + [(1, [[-12, 14], [0, 2], [12, 14]]), (1, [[-12, 0], [0, -12], [12, 0]])]


def _parted(k: int = 0) -> list:
    """A sea of milk parted down the middle: the biscuit setting out, then a good way along."""
    k %= 2
    out = []
    for s in (-1, 1):
        out += [(1, [[s * 100, 44], [s * 74, 56], [s * 54, 40], [s * 44, 62], [s * 30, 40], [s * 40, -10], [s * 58, -90]]), (1, [[s * 100, 10], [s * 80, 20], [s * 62, 6], [s * 50, 14]]), (1, [[s * 102, -30], [s * 84, -20], [s * 66, -34]])]
    y, z = ((-52, 0.44), (-4, 0.28))[k]
    return out + [(0, _man(0, y, z, ((70, 20), (20, 70))[k], (4, 10))), (2, [[-10, 44], [10, 44]]), *[(2, [[0, b], [0, b - 7]]) for b in ((10, 26) if not k else (-48, -66, -84))]]


def _dunk(k: int = 0) -> list:
    """A glass of milk, and the biscuit going in: up to the waist, then up to the eyes, bubbles coming up."""
    k %= 2
    out = [(2, [[-56, 70], [-44, -92], [44, -92], [56, 70]])]
    if k:
        return out + [(1, [[-54, 40], [-34, 48], [-14, 38], [6, 48], [26, 38], [54, 44]]), (0, _arc(0, 44, 30, 32, 180, 0, 7)), *[(1, _arc(e, 60, 3, 4, 0, 360, 4)) for e in (-11, 11)], *[(1, _arc(x, y, r, r, 0, 360, 5)) for x, y, r in ((-18, 8, 8), (12, -14, 6), (-6, -40, 5), (22, 16, 5))], *[(2, [[s * 40, 62], [s * 46, 84]]) for s in (-1, 1)]]
    return out + [(1, [[-52, 14], [-34, 22], [-14, 12], [14, 12], [34, 22], [52, 14]]), (0, _man(0, 42, 0.62, (56, 56))), *[(1, s) for s in _face(0, 42, 0.62, 2)]]


def _badge(k: int = 0) -> list:
    """A name badge: 0 the name on it is a scribble, 1 crossed out, a light bulb lit over it."""
    k %= 2
    out = [(0, [[-88, -52], [-88, 22], [-78, 32], [78, 32], [88, 22], [88, -52], [78, -62], [-78, -62], [-88, -52]]), (0, [[-88, 8], [88, 8]]), (1, [[-66 + 12 * i, (-14, -42)[(i + (i // 3)) % 2]] for i in range(12)])]
    if k:
        return out + [(2, [[-74, -8], [74, -50]]), (1, _arc(0, 74, 20, 20, -55, 235, 8)), (1, [[-10, 50], [10, 50]]), *[(2, _ray(0, 74, d, 30, 44)) for d in (0, 45, 135, 180)]]
    return out + [(2, [[-16, 34], [-16, 48], [16, 48], [16, 34]]), (2, [[-30, 20], [30, 20]])]


def _archer(k: int = 0) -> list:
    """A little bow and a heart-headed arrow: 0 drawn, 1 the arrow has gone round in a loop and missed."""
    k %= 2
    bow = [(0, [[-30, 92], [-8, 62], [2, 24], [2, -24], [-8, -62], [-30, -92]])]
    if k:
        path = [[-30, 0], [20, 6], [58, 30], [54, 64], [26, 62], [28, 28], [64, -8], [84, -46]]
        return bow + [(2, [[-30, 92], [-30, -92]]), (1, path), (1, _heart(86, -64, 0.2, -150)), (2, [[60, -86], [70, -94]]), (2, [[104, -84], [96, -94]])]
    return bow + [(2, [[-30, 92], [-76, 0], [-30, -92]]), (1, [[-76, 0], [62, 0]]), (1, _heart(78, 0, 0.24, 90)), (1, [[-76, 0], [-90, 10]]), (1, [[-76, 0], [-90, -10]])]


def _pool(k: int = 0) -> list:
    """The biscuit in a doughnut on the pool, a parasol over it; it has drifted by the second step."""
    k %= 2
    x = (-22, 14)[k]
    out = [(1, _arc(x, -24, 58, 24, 0, 360, 11)), (1, _arc(x, -20, 26, 9, 0, 360, 6)), (0, _man(x, 14, 0.5, (30, 30), small=True)), *[(1, _ray(x + a, b, d, -5, 5)) for a, b, d in ((-42, -28, 30), (0, -40, 0), (44, -26, 120))]]
    sea = [[-100 + 20 * i, -64 + (10 if (i + k) % 2 else -2)] for i in range(11)]
    return out + [(2, sea), (2, [[70, -52], [76, 72]]), (2, [[34, 60], [50, 82], [76, 92], [102, 80], [112, 56], [34, 60]])]


def _bee(k: int = 0) -> list:
    """The queen bee and a small one behind her: wings up, wings down."""
    k %= 2
    a = (14, -10)[k]

    def one(x, y, s, crown):
        body = [(0, _arc(x, y, 40 * s, 26 * s, 0, 360, 11)), *[(0, [[x + q * s, y + 24 * s], [x + q * s, y - 24 * s]]) for q in (-14, 6)], (1, _rot(_arc(-4, 32, 12, 26, 270, 630, 7), a, x, y + 6, s))]
        if crown:
            body += [(1, _rot(_arc(-24, 28, 11, 22, 270, 630, 6), a, x, y + 6, s)), (2, [[x + 22 * s, y + 24 * s], [x + 26 * s, y + 46 * s], [x + 34 * s, y + 32 * s], [x + 46 * s, y + 42 * s], [x + 46 * s, y + 26 * s], [x + 60 * s, y + 28 * s], [x + 42 * s, y + 8 * s], [x + 22 * s, y + 24 * s]]), (1, [[x + 24 * s, y + 2 * s], [x + 30 * s, y + 2 * s]])]
        return body
    return one(26, 10, 1.15, True) + one(-68, (-46, -34)[k], 0.5, False) + [(2, [[-44, -26], [-30, -36], [-20, -22]])]


def _suburb(k: int = 0) -> list:
    """A street of the same small house, a picket fence in front; on the second step one is the odd one out."""
    k %= 2
    out = []
    for i, x in enumerate((-70, 0, 70)):
        odd = k and i == 1
        out.append((1 if odd else 0, _seventh(5, x, 24 if odd else 10, 0.5 if odd else 0.34)))
    return out + [(2, [[-104, -46], [104, -46]]), *[(2, [[x - 8, -70], [x - 8, -36], [x, -26], [x + 8, -36], [x + 8, -70]]) for x in (-88, -44, 0, 44, 88)]] + ([(1, _heart(0, 26, 0.12))] if k else [])


def _fountain(k: int = 0) -> list:
    """A chocolate fountain, three bowls high, the drops moving down it."""
    k %= 2
    out = [(2, [[-14, -92], [14, -92]]), (2, [[0, -92], [0, -60]])]
    for w, y in ((74, -52), (48, -8), (24, 32)):
        out.append((0, [[-w, y], [-w * 0.6, y - 14], [w * 0.6, y - 14], [w, y], [-w, y]]))
    for w, y, z in ((48, -8, -52), (24, 32, -8)):
        out += [(1, [[s * w, y - 2], [s * (w + 9), y - 14 - 6 * k], [s * (w + 11), z + 2]]) for s in (-1, 1)] + [(1, [[s * w * 0.5, y - 16 - 5 * k], [s * w * 0.55, z + 12 - 6 * k]]) for s in (-1, 1)]
    return out + [(1, [[s * 2, 34], [s * 6, 58 + 6 * k], [s * 16, 66 + 6 * k], [s * 24, 44]]) for s in (-1, 1)] + [(1, _seventh(2, 0, 88 - 6 * k, 0.12))]


def _log(k: int = 0) -> list:
    """A log that is a chocolate roll: whole with a leaf on it, then the axe has been and a slice is out."""
    k %= 2
    swirl = lambda x, y, r: [_rot([[r * (0.15 + 0.085 * i), 0]], 60 * i)[0] for i in range(11)]
    x = (-46, -52)[k]
    out = [(0, _arc(x, -14, 34, 38, 0, 360, 12)), (1, [[x + p[0], -14 + p[1]] for p in swirl(0, 0, 32)]), (0, [[x, 24], [70, 24], [88, 6], [88, -34], [70, -52], [x, -52]]), (0, [[10, 6], [44, 6]]), (0, [[-2, -26], [30, -26]])]
    if k:
        return out + [(2, [[20, 98], [44, 30]]), (2, [[36, 52], [60, 60], [66, 40], [48, 26], [36, 52]]), (2, [[24, 40], [16, 50]])]
    return out + [(2, [[28, 24], [20, 52], [40, 62], [52, 46], [28, 24]]), (2, _arc(8, 38, 7, 7, 0, 360, 5)), (2, _arc(20, 70, 6, 6, 0, 360, 5))]


def _woods(k: int = 0) -> list:
    """The woods, everywhere: biscuit trees, and somebody small between them, further in at the second step."""
    k %= 2
    tree = lambda x, y, s: [[x + s * a, y + s * b] for a, b in ((-8, -90), (-8, -62), (-52, -62), (-22, -12), (-38, -12), (0, 82), (38, -12), (22, -12), (52, -62), (8, -62), (8, -90))]
    at = ((-78, 10, 0.72), (-28, 26, 0.56), (34, 24, 0.6), (82, 8, 0.74)) if not k else ((-76, 0, 0.84), (-32, 22, 0.52), (20, 30, 0.44), (74, 2, 0.84))
    return [(i % 2, tree(*a)) for i, a in enumerate(at)] + [(2, _man((4, -6)[k], (-34, -20)[k], (0.36, 0.28)[k], ((40, 0), (0, 40))[k], small=True)), (2, [[-104, -66], [-40, -58], [40, -62], [104, -66]])]


def _honey(k: int = 0) -> list:
    """A pot of honey and its dipper: lifted out, dripping, then held over a hot biscuit."""
    k %= 2
    dip = lambda x, y, t: [(1, _rot([[-15, 20], [-20, 6], [-20, -8], [-12, -20], [12, -20], [20, -8], [20, 6], [15, 20], [-15, 20]], t, x, y)), (1, _rot([[-20, 0], [20, 0]], t, x, y)), (2, _rot([[0, 20], [0, 74]], t, x, y))]
    if k:
        return dip(20, 34, -34) + [(1, [[14, 14], [18, -8], [10, -22], [16, -34]]), (0, _arc(6, -58, 62, 26, 180, 0, 8)), (0, [[-56, -58], [-60, -78], [-46, -86], [58, -86], [72, -78], [68, -58], [-56, -58]]), (1, [[-26, -40], [-10, -48], [6, -38], [20, -50], [36, -40]])]
    pot = [[-38, 6], [-58, -16], [-62, -58], [-44, -90], [44, -90], [62, -58], [58, -16], [38, 6], [-38, 6]]
    return dip(12, 48, -24) + [(0, pot), (0, [[-46, 6], [-46, 18], [46, 18], [46, 6]]), (1, _rot(_arc(0, 0, 22, 22, 90, 450, 6), 0, 0, -46)), (1, [[4, 26], [2, 14]])]


def _burger(k: int = 0) -> list:
    """A burger, layer on layer: built, then jumping apart."""
    k %= 2
    g = (0, 9)[k]
    out = [(0, _arc(0, 16 + 2.4 * g, 74, 56, 180, 0, 9) + [[-74, 16 + 2.4 * g]]), (1, [[-82 + 16.4 * i, (8, -6)[i % 2] + 1.2 * g] for i in range(11)]), (2, [[-76, -14], [76, -14], [76, -34], [-76, -34], [-76, -14]]), (1, [[-74, -40 - g], [-30, -40 - g], [-12, -54 - g], [6, -40 - g], [74, -40 - g]]), (0, [[-74, -56 - 1.6 * g], [74, -56 - 1.6 * g], [62, -82 - 1.6 * g], [-62, -82 - 1.6 * g], [-74, -56 - 1.6 * g]])]
    return out + [(2, _ray(x, y + 2.4 * g, d, -5, 5)) for x, y, d in ((-34, 44, 40), (0, 56, 0), (34, 44, 140))]


def _fans(k: int = 0) -> list:
    """The small ones all know who it is: three of them with their arms up, jumping in turn."""
    k %= 2
    return [(i, _man(x, (-14, 14)[(i + k) % 2], 0.68, ((44, 20), (20, 44))[(i + k) % 2], (6, 6), small=True)) for i, x in enumerate((-66, 0, 66))]


def _suds(k: int = 0) -> list:
    """A record in the washing-up: suds on it, then lifted out and shining."""
    k %= 2
    y = (6, 14)[k]
    out = [(0, _arc(0, y, 72, 72, 0, 360, 18)), (0, _arc(0, y, 48, 48, 20 + 60 * k, 110 + 60 * k, 4)), (0, _arc(0, y, 48, 48, 200 + 60 * k, 290 + 60 * k, 4)), (1, _arc(0, y, 22, 22, 0, 360, 9)), (1, _arc(0, y, 4, 4, 0, 360, 4))]
    if k:
        return out + [(2, _ray(72, 84, d, -16, 16)) for d in (0, 90)] + [(2, _ray(-84, -52, d, -11, 11)) for d in (0, 90)]
    return out + [(2, _arc(x, b, r, r, 0, 360, 6)) for x, b, r in ((-66, -66, 18), (-34, -82, 13), (60, -72, 20))]


def _dino(k: int = 0) -> list:
    """A dinosaur biscuit a street tall: 0 a foot up over the houses, 1 it roars, and somebody runs."""
    k %= 2
    beast = [[-96, -66], [-52, -44], [-34, 2], [-26, 44], [-18, 78], [8, 92], [46, 82], [50, 66], [22, 60], [48, 52 - 8 * k], [44, 44 - 10 * k], [12, 42], [10, 20], [30, 14], [30, 4], [12, 4], [14, -30], [26, -62], [38, -74], [4, -76], [-6, -44], [-24, -44], [-22, -76], [-44, -76], [-44, -62], [-96, -66]]
    out = [(0, beast), (1, [[8, 78], [14, 78]]), *[(1, [[x, y], [x - 12, y + 8], [x - 2, y + 16]]) for x, y in ((-38, 10), (-30, 38), (-22, 64))]]
    if k:
        return out + [(2, _man(80, -54, 0.4, (40, 10), (10, 2), -8, small=True)), *[(2, _arc(52, 60, r, r, -40, 30, 3)) for r in (18, 32)]]
    return out + [(2, _seventh(5, 64, -58, 0.24)), (2, _seventh(5, 96, -60, 0.18))]


def _dash(k: int = 0) -> list:
    """The biscuit running for it: one stride, then the other."""
    k %= 2
    return [(0, _man((-8, 14)[k], 4, 0.92, ((56, -34), (-34, 56))[k], ((26, -4), (-4, 26))[k], -12)), *[(1, _rot(s, -12, (-8, 14)[k], 4, 0.92)) for s in _face(0, 0, 1.0, 2)], *[(2, [[-104, y], [-104 + w, y]]) for y, w in ((40, 34), (6, 24), (-30, 38))], (2, [[-60, -92], [90, -92]])]


def _duck(k: int = 0) -> list:
    """A rubber duck in dark glasses and a flat hat, looking one way and then the other."""
    k %= 2
    duck = [(0, [[-70, -14], [-88, 10], [-54, 2], [-20, 6], [-8, 18], [-14, 40], [-2, 62], [28, 68], [50, 50], [48, 26], [38, 10], [52, -20], [44, -54], [10, -70], [-40, -66], [-66, -44], [-70, -14]]), (1, [[50, 44], [76, 40], [74, 28], [48, 30]]), (2, [[8, 50], [52, 50], [48, 36], [34, 36], [30, 48], [26, 36], [12, 36], [8, 50]]), (2, [[-22, 66], [58, 70]]), (2, [[-8, 67], [-4, 88], [40, 90], [44, 70]]), (0, [[-40, -20], [-14, -34], [14, -22]])]
    sea = [(1, [[-100 + 20 * i, -78 + (8 if (i + k) % 2 else -4)] for i in range(11)])]
    return [(r, [[-p[0], p[1]] for p in s]) for r, s in duck] + sea if k else duck + sea


def _carton(k: int = 0) -> list:
    """A removal box: 0 the biscuit's things in it, 1 on wheels, going, the biscuit looking out."""
    k %= 2
    out = [(0, _rect(64, 40, 0, -40)), (2, [[-64, 0], [-92, 22]]), (2, [[64, 0], [92, 22]]), (2, [[-12, 0], [-12, -22], [12, -22], [12, 0]])]
    if k:
        return out + [(1, _arc(0, 38, 30, 32, -48, 228, 10)), *[(1, [[p[0] * 1.1, (p[1] - 62) * 1.1 + 38] for p in s]) for s in _face(0, 0)], *[(2, _arc(x, -90, 9, 9, 0, 360, 6)) for x in (-40, 40)], *[(2, [[-104, y], [-78, y]]) for y in (-34, -56)]]
    return out + [(1, [[-46, 0], [-50, 40], [-30, 60], [-14, 40], [-20, 0]]), (1, _arc(20, 30, 20, 20, 0, 360, 9)), (1, [[20, 10], [20, 0]]), (1, _heart(-44, -44, 0.13))]


def _popstar(k: int = 0) -> list:
    """A star at a microphone; then it goes pop."""
    k %= 2
    if k:
        out = [(0, _ray(0, 24, 30 * i, 34, 66)) for i in range(12)] + [(1, _seventh(1, 0, 24, 0.2))]
        return out + [(1, _seventh(2, x, y, 0.13)) for x, y in ((-78, 72), (80, 66))] + [(2, [[30, -40], [44, -56]]), (2, [[-6, -58], [0, -78]])]
    star = [_rot([[(74, 38)[j % 2], 0]], 90 + 36 * j, -12, 14)[0] for j in range(11)]
    return [(0, star), *[(1, [[p[0] * 1.1 - 12, (p[1] - 62) * 1.2 + 16] for p in s]) for s in _face(0, 0, 1.0, 2)], (2, _arc(66, 12, 13, 17, 0, 360, 8)), (2, [[66, -5], [66, -90]]), (2, [[44, -92], [88, -92]]), (2, [[53, 12], [79, 12]])]


def _bus(k: int = 0) -> list:
    """A school bus from the side, somebody writing in its last window; it has bounced on by the second step."""
    k %= 2
    y = (0, 6)[k]
    out = [(0, [[-96, -48], [-96, 48], [-84, 58], [66, 58], [72, 10], [96, 4], [96, -48], [-96, -48]]), *[(2, _rect(15, 17, x, 28)) for x in (-24, 14, 50)], (1, _rect(18, 20, -68, 28)), (1, _arc(-70, 24, 10, 11, -40, 220, 6)), (0, [[-96, -8], [70, -8]])]
    note = [(1, [[-104, 80 + 6 * k], [-92, 92], [-80, 78 + 6 * k], [-68, 92], [-56, 80]])]
    return _all(out + note, dy=y) + [(2, _arc(x, -58, 18, 18, 0, 360, 8)) for x in (-58, 58)]


def _cogs(k: int = 0) -> list:
    """A gear stick through its gate, and two cogs turning: first, then third."""
    k %= 2

    def cog(x, y, r, n, t):
        return [_rot([[r * (1.0 if i % 4 < 2 else 0.78), 0]], t + 360 * i / (4 * n), x, y)[0] for i in range(4 * n + 1)]
    lever = [(1, [[(28, 82)[k], (-44, -34)[k]], [(20, 88)[k], 42]]), (1, _arc((20, 88)[k], 56, 14, 14, 0, 360, 7)), (2, [[28, -80], [28, -44]]), (2, [[56, -80], [56, -34]]), (2, [[84, -80], [84, -44]]), (2, [[28, -60], [84, -60]])]
    return [(0, cog(-52, 34, 46, 6, 14 * k)), (0, cog(-38, -52, 32, 5, 20 - 14 * k)), (2, _arc(-52, 34, 10, 10, 0, 360, 5))] + lever


def _tape(k: int = 0) -> list:
    """A pocket tape player and its headphones: the reels at one angle, then another, and the tune coming out."""
    k %= 2
    out = [(0, _rect(46, 62, -20, -30)), (2, _rect(34, 22, -20, -14)), *[(1, _arc(x, -14, 9, 9, 60 * k, 360 + 60 * k, 3)) for x in (-36, -4)], *[(2, [[x, -72], [x + 14, -72]]) for x in (-54, -28, -2)],
           (1, _arc(48, 46, 34, 40, 180, 0, 8)), *[(1, _rect(8, 14, 48 + s * 36, 34)) for s in (-1, 1)], (0, [[26, -50], [50, -64], [84, -40], [84, 20]])]
    return out + ([(2, _arc(48, 46, r, r, 40, 140, 4)) for r in (54, 66)] if k else [(2, [[-66, 52], [-66, 80], [-48, 86], [-48, 58]])])


def _disc(k: int = 0) -> list:
    """A disc with a name label nobody has filled in, light going round it."""
    a = 50 * (k % 2)
    out = [(0, _arc(0, 0, 90, 90, 0, 360, 18)), (0, _arc(0, 0, 16, 16, 0, 360, 8)), (1, _arc(0, 0, 32, 32, 0, 360, 10))]
    out += [(2, [_rot([[38, 0]], a + d)[0], _rot([[82, 0]], a + d - 9)[0], _rot([[82, 0]], a + d + 9)[0], _rot([[38, 0]], a + d)[0]]) for d in (30, 210)]
    return out + [(1, [[-54, -54], [-40, -46], [-28, -56], [-14, -48], [0, -58], [14, -48], [28, -56], [42, -48], [54, -54]] if k % 2 else [[-40, -56], [40, -56]])]


def _tips(k: int = 0) -> list:
    """The biscuit has its hair done in frosting: spikes, then taller ones, and a wink."""
    k %= 2
    h = (20, 38)[k]
    out = [(0, _arc(0, -22, 62, 58, -230, 50, 13)), (1, [[-40, 22], [-50, 34 + h], [-26, 32], [-22, 48 + h], [-4, 36], [6, 54 + h], [20, 34], [34, 44 + h], [40, 22]]), (0, [[-46, 14], [-22, 24], [0, 18], [22, 26], [46, 14]]), (2, [[-28, -14], [-16, -14]] if k else _arc(-22, -14, 6, 7, 0, 360, 5)), (2, _arc(22, -14, 6, 7, 0, 360, 5)), (2, _arc(0, -38, 24, 18, 200, 340, 5))]
    return out + [(2, _ray(s * 82, 40, d, -12, 12)) for s in ((-1, 1) if k else (1,)) for d in (0, 90)]


def _dream(k: int = 0) -> list:
    """The biscuit asleep on a wafer, a cake in its dream; the cake is taller on the second step."""
    k %= 2
    out = [(0, _man(-24, -62, 0.5, (0, 0), lean=90, small=True)), (2, [[-84, -100], [54, -100]]), (2, [[a * 0.84 + 18, b * 0.84 + 34] for a, b in CLOUD]), *[(2, _arc(x, y, r, r, 0, 360, 5)) for x, y, r in ((-62, -12, 7), (-72, -30, 5))]]
    cake = [[-4, 24], [-4, 42], [6, 42], [6, 56], [30, 56], [30, 42], [40, 42], [40, 24], [-4, 24]] if not k else [[-10, 22], [-10, 36], [0, 36], [0, 50], [9, 50], [9, 64], [27, 64], [27, 50], [36, 50], [36, 36], [46, 36], [46, 22], [-10, 22]]
    return out + [(1, cake)]


def _topple(k: int = 0) -> list:
    """A row of wafers stood on end: the first one goes, then all of them."""
    k %= 2
    turns = (-26, -8, 0, 0, 0, 0) if not k else (-72, -64, -56, -46, -34, -20)
    out = [(i % 2, _rot([[0, 0], [0, 84], [13, 84], [13, 0], [0, 0]], t, -92 + 31 * i + (4 if k else 0), -52)) for i, t in enumerate(turns)]
    return out + [(2, [[-104, -56], [104, -56]])] + ([(2, _arc(60, 60, 34, 20, 120, 20, 4)), (2, [[80, 72], [92, 66], [88, 80]])] if k else [(2, [[-104, 54], [-88, 44]]), (2, [[-108, 32], [-92, 28]])])


def _shut(k: int = 0) -> list:
    """A cake box done up with a ribbon: shut, then the lid up a crack and only light in it."""
    k %= 2
    y = (12, 34)[k]
    out = [(0, [[-70, 8], [-70, -84], [70, -84], [70, 8]]), (1, [[0, 8], [0, -84]]), *[(0, _rot([[-80, -8], [-80, 12], [80, 12], [80, -8], [-80, -8]], (0, 8)[k], 0, y + 6))], (1, _rot([[0, 14], [-26, 34], [-34, 16], [0, 14], [26, 34], [34, 16], [0, 14]], (0, 8)[k], 0, y + 6))]
    return out + ([(2, _ray(0, 14, d, 84, 100)) for d in (-6, 8, 172, 186)] if k else [(2, [[-44, -30], [-40, -20], [-28, -20], [-26, -32], [-34, -42], [-34, -50]]), (2, [[-34, -60], [-34, -64]])])


def _slab(k: int = 0) -> list:
    """A slab that was meant to be set in stone, a chisel on it: 0 a line cut, 1 it splits and a shoot comes up."""
    k %= 2
    if not k:
        return [(0, [[-60, -88], [-60, 40], [-40, 66], [40, 66], [60, 40], [60, -88], [-60, -88]]), *[(1, [[-38, y], [w, y]]) for y, w in ((36, 30), (14, 8))], (2, [[20, 2], [30, 14], [74, 58], [84, 48], [40, 4], [20, 2]]), (2, _rot([[-14, -22], [-14, 22], [14, 22], [14, -22], [-14, -22]], 45, 92, 66))]
    left = [[-10, -88], [-74, -88], [-70, 40], [-50, 66], [-16, 60], [-26, 30], [-6, 4], [-22, -30], [-10, -88]]
    return [(0, left), (0, [[-p[0] + 4, p[1] - 2] for p in left]), (1, [[2, -84], [0, -20], [6, 40]]), (1, [[4, 10], [26, 34], [30, 58], [10, 40], [4, 10]]), (1, [[4, 36], [-16, 56], [-14, 82], [2, 62], [4, 36]])]


def _tide(k: int = 0) -> list:
    """Milk coming in under a biscuit moon, the small one riding it; then going out."""
    k %= 2
    out = [(1, _seventh(6, 58, 62, 0.34)), (0, _man((-30, 20)[k], (8, -22)[k], 0.44, ((40, 10), (10, 40))[k], (8, 8), (10, -10)[k], small=True))]
    for j, y in enumerate((-40, -62, -84)):
        out.append(((1, 2, 1)[j], [[-100 + 25 * i, y + 14 * math.sin(0.8 * i + 1.2 * j + math.pi * k) + (10 - 2.4 * i if not k else -12 + 2.4 * i)] for i in range(9)]))
    return out


MINE = {"seven_press": (_press, 7, {11: 150}, "the cutting press and its seven figures, another on each step", 3, {"food", "story"}),
        "layer_cake": (_tiers, 7, {11: 130}, "a cake with one more layer on each step", 3, {"food", "party"}),
        "biscuit_belt": (_belt, 3, {11: 130}, "biscuits on a conveyor belt; one of them is a wolf", 3, {"food", "story"}),
        "piped_bones": (_bones, 2, {8: 160}, "a gingerbread man with bones piped on it", 3, {"food", "dance"}),
        "wolf_biscuit": (_wolf, 3, {8: 150}, "a wolf biscuit, sitting and then howling", 3, {"animal", "food"}),
        "tray_apart": (_apart, 2, {11: 120}, "three biscuits in a row and one on its own", 2, {"story", "food"}),
        "whisk_head": (_whisked, 2, {11: 190}, "a biscuit with a whisk in its head, sprinkles flying", 4, {"playful", "food"}),
        "same_again": (_same, 2, {11: 140}, "a biscuit and its cutter, then three the same", 3, {"food", "story"}),
        "ginger_flats": (_flats, 2, {8: 155}, "a gingerbread block of flats, lights changing", 2, {"food", "city"}),
        "biscuit_clapper": (_clapper, 2, {11: 150}, "a clapperboard with a biscuit's face on it", 3, {"story", "playful"}),
        "winged_drumstick": (_wing, 2, {11: 180}, "a drumstick flapping its wings", 3, {"food", "playful"}),
        "bill_tower": (_stack, 2, {11: 130}, "a pile of bills up to the ceiling, then leaning", 3, {"story"}),
        "jammed_mixer": (_mixer, 2, {11: 170}, "a stand mixer with a spanner in it, then smoking", 3, {"food", "playful"}),
        "biscuit_mirror": (_mirror, 2, {11: 120}, "a biscuit at a mirror: a question, then a star", 2, {"story"}),
        "pocket_dungarees": (_pockets, 2, {8: 165}, "dungarees with empty pockets, then stuffed ones", 3, {"story", "fashion"}),
        "cane_question": (_cane, 2, {8: 170}, "a question mark made of candy cane, then two", 3, {"food", "playful"}),
        "iced_house_key": (_paid, 2, {8: 155}, "a gingerbread house and its key", 2, {"food", "story"}),
        "swollen_biscuit": (_swollen, 2, {11: 160}, "a biscuit whose head is too big, then crowned", 3, {"playful"}),
        "gull_thief": (_gull, 2, {11: 180}, "a seagull off with a biscuit", 3, {"animal", "playful"}),
        "lace_twist": (_lace, 4, {8: 190}, "licorice laces wound together, a wheel of it, one tied in a heart", 4, {"food", "geometry"}),
        "wound_biscuit": (_wound, 2, {8: 170}, "a biscuit wound up in licorice", 3, {"food", "playful"}),
        "mitts_tray": (_mitts, 3, {11: 170}, "oven mitts with a hot tray, then a whole cake", 3, {"food", "playful"}),
        "icing_watch": (_watch, 3, {8: 170}, "a wristwatch of icing, then a bracelet of sweets", 3, {"fashion", "food"}),
        "iced_trio": (_iced, 2, {11: 150}, "three biscuits being iced", 3, {"food", "party"}),
        "own_jar": (_jar, 2, {8: 160}, "a biscuit in a jar of its own, lid on", 2, {"food", "playful"}),
        "cone_range": (_cone, 2, {8: 160}, "a mountain range on an ice-cream cone", 2, {"food", "travel"}),
        "split_cutter": (_mould, 2, {11: 170}, "a biscuit cutter cracking open, the biscuit walking out", 4, {"story", "food"}),
        "wafer_temple": (_temple, 2, {11: 140}, "a temple of wafers, then its floor tips", 3, {"story"}),
        "cake_bow": (_altar, 2, {11: 130}, "two biscuits bowing to a cake", 3, {"playful", "food"}),
        "hop_timer": (_timer, 2, {11: 200}, "a kitchen timer ringing and hopping", 4, {"time", "playful"}),
        "mustard_dog": (_dog, 2, {11: 170}, "a hot dog doing a turn", 3, {"food", "playful"}),
        "three_cups": (_cups, 2, {11: 150}, "three cups and a sweet, then no sweet", 3, {"playful"}),
        "round_clam": (_clam, 2, {11: 160}, "a clam, open and then snapped shut", 3, {"animal", "playful"}),
        "biscuit_checkup": (_doctor, 2, {8: 155}, "a biscuit having a check-up", 2, {"playful"}),
        "cake_plans": (_plans, 2, {8: 160}, "the plans of a cake, drawn and then measured", 2, {"food", "story"}),
        "tin_saucer": (_saucer, 3, {11: 160}, "a flying cake tin: a beam, a lap, a parking bay", 4, {"space", "playful"}),
        "parted_milk": (_parted, 2, {11: 140}, "a sea of milk parted for a biscuit", 3, {"story"}),
        "milk_dunk": (_dunk, 2, {11: 130}, "a biscuit going into a glass of milk", 2, {"food", "playful"}),
        "scribble_badge": (_badge, 2, {11: 130}, "a name badge with a scribble on it, then crossed out", 2, {"story"}),
        "missed_arrow": (_archer, 2, {8: 160}, "a heart-headed arrow, drawn and then looping past", 3, {"love", "playful"}),
        "doughnut_float": (_pool, 2, {11: 150}, "a biscuit in a doughnut on a pool", 2, {"food", "playful"}),
        "crowned_bee": (_bee, 2, {11: 170}, "a queen bee and a small one behind her", 3, {"animal"}),
        "picket_street": (_suburb, 2, {11: 110}, "a street of the same house, then one odd one", 2, {"city", "story"}),
        "cocoa_fountain": (_fountain, 2, {8: 170}, "a chocolate fountain, its drops moving", 3, {"food", "party"}),
        "swiss_log": (_log, 2, {8: 155}, "a log that is a chocolate roll", 2, {"food", "nature"}),
        "biscuit_woods": (_woods, 2, {11: 120}, "a wood of biscuit trees, somebody small in it", 2, {"nature", "story"}),
        "honey_drip": (_honey, 2, {8: 160}, "a honey pot and dipper, then honey on a scone", 2, {"food"}),
        "jumping_burger": (_burger, 2, {11: 180}, "a burger, its layers jumping apart", 3, {"food", "playful"}),
        "arms_up_trio": (_fans, 2, {11: 150}, "three small biscuits jumping in turn", 4, {"party", "dance"}),
        "record_suds": (_suds, 2, {6: 150}, "a record in the suds, then shining", 3, {"music", "playful"}),
        "street_dino": (_dino, 2, {8: 160}, "a dinosaur biscuit over the houses, then roaring", 4, {"animal", "playful"}),
        "biscuit_dash": (_dash, 2, {11: 170}, "a biscuit running for it", 4, {"playful"}),
        "shades_duck": (_duck, 2, {11: 150}, "a rubber duck in dark glasses", 3, {"animal", "playful"}),
        "removal_box": (_carton, 2, {11: 150}, "a removal box, then on its way with a biscuit in it", 2, {"story"}),
        "popping_star": (_popstar, 2, {8: 175}, "a star at a microphone, then it goes pop", 4, {"music", "party"}),
        "back_window_bus": (_bus, 2, {11: 160}, "a school bus, somebody writing at the back", 3, {"travel", "story"}),
        "third_gear": (_cogs, 2, {11: 150}, "a gear stick and two cogs turning", 3, {"travel"}),
        "pocket_tape": (_tape, 2, {8: 165}, "a pocket tape player and headphones", 3, {"music"}),
        "blank_disc": (_disc, 2, {6: 160}, "a disc, light going round it", 3, {"music"}),
        "frosted_spikes": (_tips, 2, {11: 160}, "a biscuit with frosted spikes for hair", 3, {"playful", "fashion"}),
        "cake_dream": (_dream, 2, {11: 110}, "a biscuit asleep, dreaming of a cake", 1, {"story", "calm"}),
        "wafer_topple": (_topple, 2, {11: 150}, "wafers falling like dominoes", 3, {"playful", "story"}),
        "ribbon_box": (_shut, 2, {8: 160}, "a cake box in a ribbon, then light in the lid", 2, {"story", "party"}),
        "split_slab": (_slab, 2, {8: 155}, "a stone slab, then split by a shoot", 2, {"story"}),
        "milk_tide": (_tide, 2, {11: 150}, "a tide of milk under a biscuit moon", 2, {"calm", "story"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: biscuits on a belt; and the seven ways the title is printed ----------------------------------------------------------------

def biscuits(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, tip: float = 6, hop: float = 0.05) -> list[list[int]]:
    """A word whose letters are tipped one way and the other and sit a little up and down, `width` either side of x."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    set_down, i = [], 0
    for g in glyphs:
        if not g:
            continue
        xs, side = [p[0] for s in g for p in s], (1, -1)[i % 2]
        mid = (max(xs) + min(xs)) / 2
        set_down.append([[[mid + q[0], side * hop * height + q[1]] for q in _rot([[p[0] - mid, p[1]] for p in s], side * tip)] for s in g])
        i += 1
    xs = [p[0] for g in set_down for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out = []
    for i, g in enumerate(set_down):
        out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 7
    if k == 0:          # riding the belt
        belt = [[[-310, -120], [310, -120], [334, -155], [310, -190], [-310, -190], [-334, -155], [-310, -120]], *[_arc(x, -155, 22, 22, 0, 360, 6) for x in (-240, 0, 240)]]
        return biscuits(WORD, ("purple", "white"), 230, 300, room - 28, 0, 30) + _lines(belt, "cyan"), {11: 130}, "riding the belt"
    if k == 1:          # on a jar's label
        label = [[[-250, 130], [250, 130], [330, 0], [250, -130], [-250, -130], [-330, 0], [-250, 130]], [[-230, 108], [230, 108]], [[-230, -108], [230, -108]]]
        return biscuits(WORD, ("yellow",), 150, 226, room - 11) + _lines(label, "white"), {11: 125}, "on a label"
    if k == 2:          # a wrapped sweet, its ends twisted
        ends = [[[s * 226, 40], [s * 334, 128], [s * 300, 0], [s * 334, -128], [s * 226, -40]] for s in (-1, 1)]
        return biscuits(WORD, ("white",), 170, 196, room - 28) + _lines([_arc(0, 0, 238, 150, 10, 170, 7), _arc(0, 0, 238, 150, 190, 350, 7)], "purple") + _lines(ends, "cyan"), {11: 140}, "in a sweet wrapper"
    if k == 3:          # round the side of a cake
        cake = [[[-330, -190], [-330, 120], [-190, 120], [-190, 240], [190, 240], [190, 120], [330, 120], [330, -190], [-330, -190]]]
        drip = [[[-330 + 66 * i, 120 - (0 if i % 2 == 0 else 44)] for i in range(11)]]
        return biscuits(WORD, ("white",), 170, 280, room - 20, 0, -60) + _lines(cake, "purple") + _lines(drip, "cyan"), {11: 120}, "round the side of a cake"
    if k == 4:          # the peak: every colour, sprinkles above and below
        dots = [[-280 + 112 * i, s * (236 + 40 * ((i + (s > 0)) % 2))] for s in (-1, 1) for i in range(6)]
        shower = [p for i, (x, y) in enumerate(dots) for p in _lines([_ray(x, y, 40 + 57 * i, -26, 26)], SIX[(i * 5 + 1) % 6])]
        return biscuits(WORD, SIX, 260, 326, room - 24, tip=9) + shower, {11: 150}, "in every colour, under sprinkles"
    if k == 5:          # between two laces of licorice
        waves = [[[-330 + 55 * i, y + 26 * math.cos(math.pi * i / 2 + q)] for i in range(13)] for y, q in ((178, 0), (178, math.pi), (-178, 0), (-178, math.pi))]
        return biscuits(WORD, ("white",), 200, 300, room - 52) + _lines(waves[::2], "red") + _lines(waves[1::2], "cyan"), {11: 150}, "between laces of licorice"
    sign = [[[-300, 120], [300, 120], [300, -140], [-300, -140], [-300, 120]], [[-200, 120], [0, 300], [200, 120]], _arc(0, 312, 14, 14, 0, 360, 5)]
    return biscuits(WORD, ("purple", "white"), 170, 250, room - 16, 0, -10) + _lines(sign, "cyan"), {11: 110}, "on the bakery's sign"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .75, 1.25, 1.5, 2, 2.5, 4, 4.75, 5.25, 5.5, 6, 6.75, 7.25, 7.5)       # beats into the two-bar loop (2.5 is a hat)
CLAPS = (1, 3, 5, 7)
ROLL = (0, .75, 1, 1.25, 1.5)                                                      # the roll round the first clap: every drop opens on it
FIRST_ODD = 1                                                                      # the two-bar loop starts on odd bars


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    marks = [*onsets, beats]
    edges = [round(10 * b * BEAT) for b in marks]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick, `clap(i)` on every clap."""
    start = (0 if int(n) % 2 == FIRST_ODD else 4) + beat
    hits = sorted({round((b - start) % 8, 4) for b in (*KICKS, *CLAPS) if (b - start) % 8 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [clap(i) if any(abs((h + start) % 8 - c) < 0.05 for c in CLAPS) else kick(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


def stamping(a, b, k):
    """The press: a plate slammed down, another shape a kick."""
    return (lambda i: m.spec((m.BOX, m.OCTAGON, m.DIAMOND)[(i + k) % 3], color=a, size=(0, 90, 40, 110)[i % 4], rotate=(64, 214)[i % 2], vmove=(236, 0)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=246, zoom=205)


def conveyor(a, b, k):
    """The belt running: bars and posts going by, flat out."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.DASH)[(i + k) % 3], color=(a, b)[i % 4 == 3], hmove=(248, 240)[i % 2], rotate=(64, 236)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=246, rotate=64)


def whisking(a, b, k):
    """The whisk: coils and swirls thrown round the bowl."""
    return (lambda i: m.spec((m.SWIRL, m.SPIRAL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(248, 172)[i % 2], hmove=(222, 0)[i % 2], vmove=(0, 222)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=200)


def sprinkling(a, b, k):
    """Sprinkles: broken rings and dashes thrown all over."""
    return (lambda i: m.spec(*((m.DASH_RING, "arcs"), (m.DASH, "lines"), (m.FOUR_RINGS, "arcs"))[(i + k) % 3], color=(a, b)[i % 2], hmove=(240, 222)[i % 2], vmove=(225, 242)[i % 2], rotate=(180, 236)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def twisting(a, b, k):
    """Licorice: two strands turning over each other."""
    return (lambda i: m.spec(*((m.SINE, "arcs"), (m.ZIGZAG, "lines"), (m.HOURGLASS, "lines"))[(i + k) % 3], color=(a, b)[i % 2], hflip=(225, 0)[i % 2], vflip=(0, 225)[i % 2], rotate=(228, 244, 236)[i % 3], hmove=(0, 236)[i % 2])), \
        lambda i: m.spec(m.X, color=b, rotate=250, zoom=200)


def piping(a, b, k):
    """Icing piped in loops along the edge."""
    return (lambda i: m.spec((m.ARCHES, m.WAVY_RING, m.ARCH)[(i + k) % 3], "arcs", color=a, hmove=(242, 0)[i % 2], vmove=(0, 236)[i % 2], rotate=(64, 232)[i % 2])), lambda i: m.spec(m.BLOOM, "arcs", color=b, rotate=246)


def rolling_pin(a, b, k):
    """The rolling pin: a sheet of light rolled up the wall and down again."""
    return (lambda i: m.spec((m.RAILS, m.LINE, m.SIDES)[(i + k) % 3], color=(a, b)[i % 3 == 2], vmove=(247, 238)[i % 2], rotate=(64, 236, 240)[i % 3], size=(0, 60)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=250, zoom=200)


def cogwheels(a, b, k):
    """Cogs turning against each other."""
    return (lambda i: m.spec(*((m.SAW_RING, "arcs"), (m.BLADES, "lines"), (m.SUN, "arcs"))[(i + k) % 3], color=(a, b)[i % 2], rotate=(248, 184)[i % 2], hmove=(0, 218)[i % 2], size=(0, 60)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=246, zoom=200)


def layering(a, b, k):
    """Layer on layer: a floor and a ceiling stepping in, a box round them."""
    return (lambda i: m.spec((m.RAILS, m.BOX)[(i + k) % 2], color=(a, b)[i % 2], size=(110, 70, 35, 0)[i % 4], vmove=(0, 232)[i % 2], hmove=(232, 0)[i % 2], rotate=(64, 238)[i % 2])), lambda i: m.spec(m.STAR4, color=b, rotate=246)


def slicing(a, b, k):
    """Knives: a slash one way, a slash the other, the cut opening."""
    return (lambda i: m.spec((m.DIAG, m.VEE, m.X)[(i + k) % 3], color=(a, b)[i % 2], rotate=(64, 240, 232, 246)[i % 4], hmove=(246, 226)[i % 2], vmove=(0, 210)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=248)


def oven(a, b, k):
    """The oven glowing: rings pushed out of the door."""
    return (lambda i: m.spec(m.RING, "arcs", color=(a, b)[i % 3 == 2], size=(90, 60, 30, 0)[i % 4], rotate=200, hmove=(230, 0)[(i + k) % 2], vmove=(0, 230)[(i + k) % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246, zoom=200)


def sugar_flowers(a, b, k):
    """Flowers of sugar, opening."""
    return (lambda i: m.spec((m.FLOWER, m.PETALS, m.BLOOM)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(244, 170)[i % 2], size=(30, 0)[i % 2], hmove=(0, 220)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=246)


LISTS = {f.__name__: f for f in (stamping, conveyor, whisking, sprinkling, twisting, piping, rolling_pin, cogwheels, layering, slicing, oven, sugar_flowers)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "floors":
        return points + m.sheets((-326, 326), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.8):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, frame: str = "", size: float = 300, word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 118, **how)
            low = biscuits(said, (colors[1],), 130, min(310, 52 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -210)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.7)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size, **how), frame, colors[-1]), motion_, line, f"icon:{name}")

    def layers(self, n: float, beat: float, count: int, colors: tuple, frame: str = ""):
        """The motif: the cake, and how many layers it has by now."""
        self.pic(n, beat, f"The cake: {count} layer{'s' if count > 1 else ''}", _guarded(icons.icon("layer_cake", count - 1, colors, 300), frame, colors[-1]), {11: 120 + 8 * count}, None, f"cake:{count}")

    def press(self, n: float, beat: float, k: int, colors: tuple, frame: str = ""):
        """The press, and the next of the seven figures."""
        self.pic(n, beat, f"The press cuts a {('man', 'star', 'heart', 'wolf', 'tree', 'house', 'moon')[k]}", _guarded(icons.icon("seven_press", k, colors, 300), frame, colors[-1]), {11: 170}, None, f"press:{k}")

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
        """One of LISTS, on the drums."""
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, n, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beat, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def sheets(self, n: float, beat: float, count: int, colors: tuple, tilt: float, motion_: dict, line: int | None = None):
        """Inside the cake: `count` sheets of light, one over another."""
        out = []
        for i in range(count):
            y = 0 if count == 1 else 250 - 500 * i / (count - 1)
            out += m.segs([((-335, y - tilt), (335, y + tilt))], colors[i % len(colors)])
        self.pic(n, beat, f"Haze: inside the cake: {count} sheet{'s' if count > 1 else ''} of light", out, motion_, line, f"haze:sheets {count}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}")

    def title(self, n: float, beat: float, k: int):
        """The title, printed another way."""
        points, motion_, how = the_title(k, min(130, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, None, f"title:{k}", WORD)

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the song's roll."""
        scenes = struck(ROLL, specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, V, MG, CY, YE = m.WHITE, m.RED, m.VIOLET, m.GREEN, m.CYAN, m.GOLD


def _verse_one(s: Score) -> None:
    """Bars 0-16: he comes out of the press; what is wrong with him; the questions."""
    s.dark(-1.2, "dark")
    s.press(0, 1.0, 0, DOUGH)
    s.drop(1, [m.spec(m.BOX, color=W, rotate=214), m.spec(m.STAR12, color=R, rotate=238), m.spec(m.OCTAGON, color=W, size=60, rotate=222), m.spec(m.STAR8, color=V, rotate=246), m.spec(m.SAW_RING, "arcs", color=R, rotate=236)], "DROP: the machines come on")
    s.icon(1, 2.6, "piped_bones", 1, DOUGH, "Bones piped on in icing", 0, {8: 165}, "posts")
    s.icon(2, 1.0, "wolf_biscuit", 0, ("white", "red", "purple"), "A wolf, sitting", 1, {8: 150})
    s.icon(2, 3.45, "wolf_biscuit", 2, ("white", "red", "purple"), "It howls", 1, {11: 200}, "corners")
    s.icon(3, 1.3, "biscuit_belt", 2, ("red", "white", "purple"), "A row on the belt, and one of them is a wolf", 2, {11: 150})
    s.icon(3, 3.0, "tray_apart", 1, ("white", "red", "purple"), "Two on the tray, and one on his own", 2, {11: 120})
    s.icon(4, 0.7, "whisk_head", 1, DOUGH, "A whisk going in his head", 3, {11: 215})
    s.icon(4, 2.9, "same_again", 1, DOUGH, "Three the same", 4, {11: 150}, word=True)
    s.icon(5, 0.7, "ginger_flats", 0, DOUGH, "A gingerbread block of flats", 5, {8: 160})
    s.icon(5, 3.6, "biscuit_clapper", 0, ("white", "red", "purple"), "A clapperboard with his face on it", 6, {11: 150})
    s.icon(6, 1.0, "biscuit_clapper", 1, ("white", "red", "purple"), "Clap", 6, {11: 200})
    s.icon(6, 2.8, "winged_drumstick", 0, DOUGH, "A drumstick that kept its wings", 7, {11: 190})
    s.icon(7, 0.4, "winged_drumstick", 1, DOUGH, "It flaps", 7, {11: 205}, "corners")
    s.beams(7, 2.5, "conveyor", R, W, 2.1)
    s.icon(8, 0.6, "bill_tower", 0, ("red", "white", "purple"), "Bills up to the ceiling", 8, {11: 130})
    s.icon(8, 3.1, "bill_tower", 1, ("red", "white", "purple"), "The pile leans", 8, {11: 190})
    s.icon(9, 1.0, "jammed_mixer", 0, ("red", "white", "purple"), "The mixer has a spanner in it", 9, {8: 160}, "floors")
    s.icon(9, 2.7, "jammed_mixer", 1, ("red", "white", "purple"), "Smoke", 9, {11: 215}, "floors")
    s.icon(10, 1.0, "biscuit_mirror", 0, DOUGH, "He asks the mirror", 10, {11: 130})
    s.title(10, 3.2, 5)
    s.icon(11, 1.0, "pocket_dungarees", 0, DOUGH, "Empty pockets", 11, {8: 170})
    s.beams(11, 2.75, "slicing", R, W, 2.2)
    s.icon(12, 0.7, "cane_question", 0, ("red", "white"), "A question mark in candy cane", 12, {8: 175}, "corners")
    s.icon(12, 2.3, "cane_question", 1, ("red", "white"), "And another", 12, {8: 190})
    s.icon(13, 0.8, "pocket_dungarees", 1, DOUGH, "Pockets fit to burst", 13, {11: 180})
    s.beams(13, 2.75, "stamping", W, R, 2.4)
    s.icon(14, 0.8, "iced_house_key", 0, ("red", "white", "purple"), "A gingerbread house and its key", 14, {8: 158})
    s.icon(14, 2.5, "iced_house_key", 1, ("red", "white", "purple"), "The key turns", 14, {11: 160})
    s.icon(15, 0.9, "swollen_biscuit", 0, DOUGH, "His head is swelling", 15, {11: 140}, "posts")
    s.icon(15, 2.5, "swollen_biscuit", 1, DOUGH, "Bigger, and a paper crown", 15, {11: 200}, "posts")
    s.icon(16, 0.2, "gull_thief", 0, ("white", "red", "purple"), "A gull has him", 16, {11: 190})


def _hook_one(s: Score) -> None:
    """Bars 17-24: twist, handle, ice, no thanks; the first layer."""
    s.drop(17, [m.spec(m.X, color=V, rotate=246), m.spec(m.HOURGLASS, color=CY, rotate=226, vflip=200), m.spec(m.STAR12, color=W, rotate=246), m.spec(m.SINE, "arcs", color=V, hflip=230, rotate=32), m.spec(m.HOURGLASS, color=CY, rotate=246, hmove=226)], "DROP: the hook: two strands start to twist")
    s.icon(17, 2.0, "lace_twist", 0, HOOK, "Licorice: two laces wound together", 17, {8: 200}, "posts")
    s.beams(18, 0, "twisting", V, CY, 2.3)
    s.icon(18, 2.0, "mitts_tray", 0, HOOK, "Oven mitts that can take the heat", 18, {11: 180})
    s.beams(19, 0, "whisking", V, W, 1.6)
    s.icon(19, 1.6, "iced_trio", 0, HOOK, "Icing on three biscuits", 19, {11: 160})
    s.icon(19, 3.2, "icing_watch", 0, HOOK, "And a watch of it", 19, {8: 175})
    s.icon(20, 1.0, "own_jar", 0, ("purple", "cyan", "white"), "A jar of his own, the lid going on", 20, {8: 160})
    s.title(20, 2.8, 0)
    s.beams(21, 0.7, "twisting", CY, V, 1.8, 1)
    s.icon(21, 2.4, "wound_biscuit", 0, HOOK, "He is getting wound up in it", 21, {8: 178}, "corners")
    s.beams(22, 0.5, "cogwheels", V, CY, 2.2)
    s.logo(22, 2.4, "knot_badge", ("white", "cyan"), {8: 185})
    s.beams(23, 0.4, "sugar_flowers", V, W, 2)
    s.press(23, 2.1, 1, HOOK, "corners")
    s.layers(24, 0.3, 1, HOOK, "posts")


def _verse_two(s: Score) -> None:
    """Bars 25-40: mint; a thing for every line, quick; then into the milk, sugar, two layers."""
    s.drop(25, [m.spec(m.WEDGES, color=CY, rotate=240), m.spec(m.TRIANGLE, color=W, rotate=222), m.spec(m.STAR8, color=MG, rotate=246), m.spec(m.DIAMOND, color=W, rotate=226, zoom=205), m.spec(m.STAR12, color=CY, rotate=244)], "DROP: mint, sharp as ice", 2.2)
    s.icon(25, 2.2, "cone_range", 1, MINTED, "A mountain range on a cone", 25, {8: 168}, word=True)
    s.icon(26, 0.9, "split_cutter", 0, MINTED, "The cutter cracks", 26, {11: 170})
    s.icon(26, 2.6, "split_cutter", 1, ("white", "green", "cyan"), "He walks out of it", 26, {11: 205})
    s.icon(27, 0.7, "cake_bow", 0, MINTED, "Two of them before a cake", 27, {11: 130})
    s.icon(27, 2.4, "cake_bow", 1, MINTED, "They bow", 27, {11: 190})
    s.icon(28, 0.7, "wafer_temple", 0, ("white", "cyan", "green"), "A temple built of wafers", 28, {8: 155})
    s.icon(28, 2.4, "wafer_temple", 1, ("white", "cyan", "green"), "Its floor tips", 28, {11: 200})
    s.beams(29, 0.5, "slicing", CY, W, 2, 1)
    s.icon(29, 2.3, "biscuit_belt", 1, MINTED, "Three on the belt", 29, {11: 190})
    s.icon(30, 1.0, "hop_timer", 0, ("green", "white", "cyan"), "The timer goes off", 30, {11: 215})
    s.icon(30, 2.6, "hop_timer", 1, ("green", "white", "cyan"), "It hops", 30, {11: 225}, "corners")
    s.icon(31, 0.7, "mustard_dog", 0, ("green", "white", "cyan"), "A hot dog does a turn", 31, {11: 180})
    s.icon(31, 2.4, "three_cups", 1, MINTED, "Three cups, and the sweet is under none", 31, {11: 190})
    s.icon(32, 1.0, "round_clam", 0, MINTED, "A clam", 32, {11: 150})
    s.icon(32, 2.6, "round_clam", 1, MINTED, "Shut", 32, {11: 205})
    s.icon(33, 0.8, "biscuit_checkup", 0, MINTED, "A check-up", 33, {8: 160})
    s.beams(33, 2.75, "cogwheels", CY, W, 2, 1)
    s.icon(34, 0.5, "cake_plans", 0, ("white", "cyan", "green"), "Plans for a cake", 34, {8: 158})
    s.icon(34, 2.6, "cake_plans", 1, ("white", "cyan", "green"), "Measured, all of it", 34, {11: 150}, word=True)
    s.icon(35, 0.8, "tin_saucer", 0, ("green", "white", "cyan"), "A flying cake tin takes him up", 35, {11: 170})
    s.icon(35, 2.4, "tin_saucer", 1, ("green", "white", "cyan"), "A lap in it", 35, {11: 215})
    s.icon(36, 0.75, "tin_saucer", 2, ("green", "white", "cyan"), "Nowhere to park it", 36, {11: 180})
    s.beams(36, 2.75, "conveyor", CY, MG, 2.2, 1)
    s.icon(37, 0.7, "parted_milk", 0, ("cyan", "white", "green"), "A sea of milk, parted", 37, {11: 150})
    s.icon(37, 2.4, "parted_milk", 1, ("cyan", "white", "green"), "He is half way over", 37, {11: 185})
    s.icon(38, 1.5, "milk_dunk", 0, ("cyan", "white", "green"), "Into the milk", 38, {11: 130})
    s.icon(38, 3.1, "milk_dunk", 1, ("cyan", "white", "green"), "Up to the eyes", 38, {11: 150})
    s.builtin(39)
    s.layers(40, 0.6, 2, MINTED)


def _verse_three(s: Score) -> None:
    """Bars 41-56: custard and honey; big slow pictures and the machines between the shouts."""
    s.drop(41, [m.spec(m.STAR12, color=YE, rotate=246), m.spec(m.SUN, "arcs", color=W, rotate=230), m.spec(m.SHARDS, color=R, rotate=246), m.spec(m.SUN, "arcs", color=YE, rotate=250), m.spec(m.STAR8, color=W, rotate=238)], "DROP: custard, out of near silence", 1.8)
    s.icon(41, 1.8, "scribble_badge", 0, CUSTARD, "A name badge nobody can read", 39, {11: 170})
    s.beams(41, 3.75, "stamping", YE, R, 1.6, 1)
    s.icon(42, 1.25, "scribble_badge", 1, CUSTARD, "Struck out, and a bulb lit", 39, {11: 190}, "floors")
    s.beams(42, 3.25, "rolling_pin", YE, W, 2)
    s.icon(43, 0.8, "missed_arrow", 0, ("yellow", "red", "white"), "A heart on an arrow", 40, {8: 160}, "corners")
    s.beams(43, 2.75, "slicing", R, YE, 2.2, 2)
    s.icon(44, 0.5, "missed_arrow", 1, ("yellow", "red", "white"), "It goes round and misses", 40, {11: 200})
    s.haze(44, 2.1, "fan_swing", ("yellow", "white"), "Haze: a fan of light swings over the room")
    s.icon(45, 0.9, "doughnut_float", 0, ("red", "yellow", "white"), "In a doughnut, on the pool", 41, {11: 150})
    s.icon(45, 2.8, "doughnut_float", 1, ("red", "yellow", "white"), "He drifts", 41, {11: 170})
    s.icon(46, 0.5, "crowned_bee", 0, CUSTARD, "The queen bee, and a small one behind", 42, {11: 190})
    s.icon(46, 2.1, "crowned_bee", 1, CUSTARD, "Wings down", 42, {11: 215})
    s.icon(47, 0.9, "picket_street", 1, CUSTARD, "A street of the same house, and one that is not", 43, {11: 130})
    s.icon(47, 2.7, "cocoa_fountain", 0, ("yellow", "red", "white"), "A cocoa fountain", 44, {8: 170})
    s.icon(48, 0.3, "cocoa_fountain", 1, ("yellow", "red", "white"), "It runs over", 44, {8: 185})
    s.beams(48, 2.5, "piping", YE, W, 2.7)
    s.icon(49, 0.8, "swiss_log", 0, CUSTARD, "A log that is a chocolate roll", 45, {8: 158}, "floors")
    s.beams(49, 2.75, "stamping", W, YE, 2.5, 2)
    s.icon(50, 1.3, "biscuit_woods", 0, ("yellow", "white", "red"), "Woods of biscuit trees", 46, {11: 140})
    s.icon(50, 3.1, "biscuit_woods", 1, ("yellow", "white", "red"), "Further in", 46, {11: 170})
    s.icon(51, 1.3, "honey_drip", 0, ("white", "yellow", "red"), "A pot of honey", 47, {8: 165}, "corners")
    s.icon(51, 2.9, "honey_drip", 1, ("white", "yellow", "red"), "It runs", 47, {11: 180}, "corners")
    s.beams(52, 0.9, "sprinkling", YE, W, 2, 1)
    s.logo(52, 2.7, "knot_hexagon", ("white", "yellow"), {8: 185})
    s.icon(53, 1.2, "jumping_burger", 0, ("yellow", "white", "red"), "A burger", 48, {11: 150}, "posts")
    s.icon(53, 2.8, "jumping_burger", 1, ("yellow", "white", "red"), "It jumps", 48, {11: 205}, "posts")
    s.icon(54, 1.0, "arms_up_trio", 0, ("yellow", "red", "white"), "The small ones know who it is", 48, {11: 170}, "floors")
    s.icon(54, 2.6, "arms_up_trio", 1, ("yellow", "red", "white"), "Arms up", 48, {11: 205}, "floors")
    s.beams(55, 0.5, "piping", YE, R, 1.6, 1)
    s.title(55, 2.2, 1)
    s.press(55, 3.8, 2, CUSTARD)
    s.layers(56, 1.3, 3, CUSTARD, "posts")


def _hook_two(s: Score) -> None:
    """Bars 57-64: the same four things, all moving; four layers."""
    s.drop(57, [m.spec(m.SPIRAL, "arcs", color=V, rotate=246), m.spec(m.WEDGES, color=CY, rotate=246), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.BLADES, color=V, rotate=248), m.spec(m.SAW_RING, "arcs", color=CY, rotate=250, zoom=205)], "DROP: the hook: it winds up in a wheel", 2.6)
    s.icon(57, 2.6, "lace_twist", 2, HOOK, "Licorice: a wheel of it", 50, {6: 205}, "corners")
    s.beams(58, 0.5, "twisting", CY, V, 2.3, 2)
    s.icon(58, 2.1, "mitts_tray", 1, HOOK, "The biscuits jump on the tray", 51, {11: 205}, "floors")
    s.beams(59, 0, "oven", V, CY, 1.6, 1)
    s.icon(59, 1.6, "iced_trio", 1, HOOK, "All three of them iced", 52, {11: 180})
    s.icon(59, 3.2, "icing_watch", 1, HOOK, "The watch shines", 52, {8: 185})
    s.icon(60, 1.0, "own_jar", 1, ("purple", "cyan", "white"), "Lid on, and very happy", 53, {8: 170})
    s.title(60, 2.8, 2)
    s.beams(61, 0.7, "twisting", V, W, 1.8)
    s.icon(61, 2.4, "wound_biscuit", 1, HOOK, "Wound up to the neck", 54, {8: 185}, "corners")
    s.beams(62, 0.5, "stamping", CY, V, 2.2, 1)
    s.logo(62, 2.4, "knot_target", ("white", "purple"), {8: 190})
    s.beams(63, 0.4, "layering", CY, V, 2, 2)
    s.press(63, 2.1, 3, HOOK, "corners")
    s.layers(64, 0.3, 4, HOOK, "posts")


def _verse_four(s: Score) -> None:
    """Bars 65-72: strawberry and mint; he runs, hides, packs, sings, writes, drives."""
    s.drop(65, [m.spec(m.RING, "arcs", color=W, rotate=230), m.spec(m.SAW_RING, "arcs", color=R, rotate=246), m.spec(m.STAR8, color=CY, rotate=246), m.spec(m.RING, "arcs", color=R, size=90, hmove=228), m.spec(m.BLADES, color=W, rotate=248)], "DROP: a needle comes down", 1.7)
    s.icon(65, 1.8, "record_suds", 0, BOTH, "A record in the washing-up", 58, {6: 165})
    s.icon(65, 3.4, "record_suds", 1, BOTH, "Clean", 58, {6: 205})
    s.icon(66, 1.0, "street_dino", 0, ("cyan", "white", "red"), "A dinosaur, a street tall", 59, {8: 160})
    s.icon(66, 2.7, "street_dino", 1, ("cyan", "white", "red"), "It roars, and somebody runs", 59, {11: 205})
    s.icon(67, 0.7, "biscuit_dash", 0, BOTH, "He runs for it", 60, {11: 180}, "floors")
    s.beams(67, 2.5, "conveyor", R, CY, 2.2, 2)
    s.icon(68, 0.6, "shades_duck", 0, ("red", "cyan", "white"), "A duck in dark glasses", 61, {11: 170})
    s.icon(68, 2.3, "shades_duck", 1, ("red", "cyan", "white"), "It looks the other way", 61, {11: 195})
    s.icon(69, 0.7, "removal_box", 0, BOTH, "His things in a box", 62, {11: 140}, "floors")
    s.icon(69, 2.3, "removal_box", 1, BOTH, "The box has wheels", 62, {11: 190}, "floors")
    s.icon(70, 0.7, "popping_star", 0, ("white", "red", "cyan"), "A star at a microphone", 63, {8: 165}, "corners")
    s.icon(70, 2.4, "popping_star", 1, ("white", "red", "cyan"), "It goes pop", 63, {8: 195})
    s.icon(71, 0.6, "back_window_bus", 0, ("red", "white", "cyan"), "Somebody writing at the back of a bus", 64, {11: 170})
    s.haze(71, 2.2, "scissor_planes", ("red", "cyan"), "Haze: two sheets of light cross")
    s.icon(72, 0.5, "third_gear", 0, BOTH, "The gear stick, and two cogs", 65, {11: 170})
    s.icon(72, 2.2, "third_gear", 1, BOTH, "Up a gear", 65, {11: 200})


def _inside(s: Score) -> None:
    """Bars 73-80, haze: beams only. A sheet more each time, and what the sung line does between them."""
    s.sheets(73, 0, 1, ("purple",), 60, {8: 150}, 66)
    s.haze(73, 1.6, "breathing_cone", ("purple", "cyan"), "Haze: a note held, a cone opening", 66, {8: 165})
    s.sheets(74, 0, 2, ("purple", "cyan"), 40, {11: 140}, 67)
    s.haze(74, 2.0, "liquid_sky", ("cyan", "purple"), "Haze: the sheet ripples", 67)
    s.sheets(75, 0, 3, ("purple", "white", "cyan"), -50, {7: 150}, 68)
    s.haze(75, 1.7, "sunburst_breathe", ("purple", "cyan"), "Haze: the held note again, wider", 68, {6: 185})
    s.haze(76, 0.3, "double_helix", ("purple", "cyan"), "Haze: two strands through the whole room", 69)
    s.haze(76, 2.6, "corkscrew", ("cyan", "purple"), "Haze: they tighten", 69, {6: 200})
    s.sheets(77, 0.4, 4, ("purple", "cyan"), 30, {11: 160}, 70)
    s.haze(77, 2.6, "laser_harp", ("cyan", "white"), "Haze: bars of light, counted out", 71)
    s.haze(78, 0.8, "triangle_corridor", ("purple", "white"), "Haze: a corridor, and you are in it", 71)
    s.haze(78, 3.0, "rolling_swell", ("cyan", "purple"), "Haze: it rolls over the room", 72)
    s.haze(79, 1.4, "helix_storm", ("purple", "cyan"), "Haze: the strands fly apart", 72)
    s.haze(79, 3.3, "portal", ("white", "purple"), "Haze: one way out", 73, {6: 180})
    s.sheets(80, 1.2, 5, ("purple", "white", "cyan"), 0, {11: 130}, 73)


def _verse_five(s: Score) -> None:
    """Bars 81-88: fresh mint; things he had, things he wants, things that fall."""
    s.drop(81, [m.spec(m.STAR8, color=MG, rotate=240), m.spec(m.BARS, color=W, hmove=246), m.spec(m.STAR12, color=CY, rotate=246), m.spec(m.SIDES, color=MG, hmove=246), m.spec(m.WEDGES, color=W, rotate=246)], "DROP: the drums walk back in", 1.7)
    s.icon(81, 1.8, "pocket_tape", 0, FRESH, "A pocket tape player", 74, {8: 165}, "floors")
    s.icon(81, 3.4, "pocket_tape", 1, FRESH, "The tune comes out", 74, {11: 180})
    s.icon(82, 0.9, "blank_disc", 0, FRESH, "A disc", 75, {6: 180}, "corners")
    s.icon(82, 2.6, "blank_disc", 1, FRESH, "Something written on it", 75, {6: 160}, "corners")
    s.icon(83, 0.6, "frosted_spikes", 0, FRESH, "Frosting for hair", 76, {11: 150}, "posts")
    s.icon(83, 2.2, "frosted_spikes", 1, FRESH, "More of it, and a wink", 76, {11: 190}, "posts")
    s.icon(84, 0.7, "cake_dream", 0, FRESH, "Asleep, and dreaming of a cake", 77, {11: 120})
    s.icon(84, 2.4, "cake_dream", 1, FRESH, "The cake in the dream gets taller", 77, {11: 140})
    s.icon(85, 0.7, "wafer_topple", 0, FRESH, "The first wafer goes", 78, {11: 140}, "corners")
    s.icon(85, 2.3, "wafer_topple", 1, FRESH, "All of them go", 78, {11: 195}, "corners")
    s.icon(86, 0.5, "ribbon_box", 0, FRESH, "A box, and nobody knows what is in it", 79, {8: 162}, "posts")
    s.beams(86, 2.75, "sugar_flowers", MG, W, 2.4, 1)
    s.icon(87, 0.7, "split_slab", 0, FRESH, "A slab and a chisel", 80, {8: 158}, "floors")
    s.icon(87, 2.4, "split_slab", 1, FRESH, "It splits, and something grows", 80, {11: 170}, "floors")
    s.icon(88, 0.4, "milk_tide", 0, FRESH, "The tide comes in", 81, {11: 160})


def _hook_three(s: Score) -> None:
    """Bars 89-96: tied in a heart; a dancer; six layers; the riser."""
    s.drop(89, [m.spec(m.PETALS, "arcs", color=V, rotate=240), m.spec(m.BLOOM, "arcs", color=W, rotate=246), m.spec(m.STAR12, color=CY, rotate=248), m.spec(m.FLOWER, "arcs", color=V, rotate=246), m.spec(m.WEDGES, color=CY, rotate=248, zoom=205)], "DROP: the hook: it comes out in flowers")
    s.icon(89, 2.0, "lace_twist", 3, HOOK, "Licorice: one lace, tied in a heart", 82, {8: 195}, "posts")
    s.beams(90, 0, "twisting", V, CY, 2.3, 1)
    s.icon(90, 2.0, "mitts_tray", 2, HOOK, "The mitts hold up a whole cake", 83, {11: 190}, "floors")
    s.beams(91, 0, "piping", CY, V, 1.6, 2)
    s.icon(91, 1.5, "iced_trio", 0, HOOK, "More icing", 84, {11: 190})
    s.icon(91, 3.1, "icing_watch", 2, HOOK, "A bracelet of sweets", 84, {6: 190})
    s.beams(92, 1.1, "cogwheels", CY, W, 2, 2)
    s.title(92, 2.9, 3)
    s.builtin(93)
    s.haze(94, 1.2, "ceiling_and_floor", ("purple", "cyan"), "Haze: the lid and the plate")
    s.logo(94, 2.8, "knot_viewfinder", ("white", "cyan"), {8: 190})
    s.press(95, 0.4, 4, HOOK, "corners")
    s.press(95, 1.9, 5, HOOK, "corners")
    s.layers(95, 3.4, 6, HOOK, "posts")
    s.play(96, 1.2, G.riser(lambda i: m.spec((m.RAILS, m.BOX, m.STAR12)[min(2, i)], color=(V, CY, W)[i % 3], rotate=(64, 64, 220)[min(2, i)], zoom=215), 1.2, 0.2, 0.1), "RISER: the last layer comes down", "riser")


def _peak(s: Score) -> None:
    """Bars 97-100: the big bass, every colour, and all seven round the finished cake."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(97, [m.spec(m.STAR12, color=six[0], rotate=246), m.spec(m.PETALS, "arcs", color=six[1], rotate=236), m.spec(m.SUN, "arcs", color=six[2], rotate=250), m.spec(m.WEDGES, color=six[3], rotate=246, zoom=205), m.spec(m.SAW_RING, "arcs", color=six[5], rotate=248)], "DROP: the bass opens up: every colour at once")
    s.beams(97, 2.0, "twisting", W, W, 2, 1)
    s.logo(98, 0.6, "knot_rainbow", SIX[:2], {8: 200})
    s.beams(98, 2.5, "sugar_flowers", W, W, 3, 2)
    s.pic(99, 1.75, "The cake: 7 layers, and all seven figures round it", party_cake(), {11: 200}, None, "cake:7")
    s.beams(99, 3.5, "cogwheels", W, W, 2, 1)
    s.title(100, 1.5, 4)
    s.beams(100, 3.25, "stamping", W, W, 1.2, 2)
    s.rainbow = False


def party_cake() -> list[list[int]]:
    """The finished cake with the seven figures in a ring round it, a colour each."""
    out = icons.icon("layer_cake", 6, SIX, 170, 0, -30, each=True)
    for i, (x, y) in enumerate(((-255, -240), (-275, -20), (-215, 190), (0, 255), (215, 190), (275, -20), (255, -240))):
        out += icons.render([(0, _seventh((0, 2, 6, 1, 3, 4, 5)[i], 0, 0, 1.0))], (("red", "purple", "yellow", "white", "cyan", "green", "blue")[i],), 74, x, y)
    return out


def _fades(s: Score) -> None:
    """Bars 101-104: the thanks, the sign, and he sleeps."""
    s.beams(101, 0.5, "oven", V, CY, 2)
    ribbon = [[[-330, 90], [330, 90], [300, 0], [330, -90], [-330, -90], [-300, 0], [-330, 90]]]
    s.pic(101, 2.4, f"Credit: {MAKER} on a ribbon", biscuits(MAKER, ("white",), 120, 282, 100, tip=0, hop=0) + _lines(ribbon, "purple"), {11: 110}, None, "credit", MAKER)
    s.title(102, 3.2, 6)
    s.icon(103, 2.8, "cake_dream", 1, HOOK, "Asleep, and the cake is in the dream", None, {11: 110})
    s.dark(bar(*END), "dark on the last note")


PARTS = (_verse_one, _hook_one, _verse_two, _verse_three, _hook_two, _verse_four, _inside, _verse_five, _hook_three, _peak, _fades)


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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
