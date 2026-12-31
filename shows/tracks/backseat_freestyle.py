"""Backseat Freestyle, Kendrick Lamar: a kid in a paper crown, on the back seat, wishing out loud.

    .venv/bin/python -m shows.tracks.backseat_freestyle             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.backseat_freestyle --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.backseat_freestyle --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.backseat_freestyle --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/backseat-freestyle.mp3, 212.664 s decoded, the row's own length)
  Tempo    Combs over the low end, the clap and the hats all peak at 154.00 BPM and again at half of it. It is counted here at 77.00, because the
           snare then sits on 2 and 4 and every rapped line is one bar long.
  Bar one  0.121 s, so bar n starts at 0.121 + 3.1169 n. The 808 first hits at bar 4: 12.589 s, within 5 ms; it also comes back out of a silence on
           the line at 28, 36, 44, 52 and 56 (3-8 ms). The last chord is hit on beat 2.5 of bar 67; its tail is gone at 212.1 s.
  Drums    One two-bar loop from bar 4 on, found by folding the bars over each other: kicks on 0, .75, 1.5, 2.5, 3.5, then the same and one
           more on 3.75; snares on 1 and 3. That is KICKS and SNARES, and the lists here change on those hits. The intro has a part of its
           own, a roll and two stabs: 2.375, 2.625, 2.875, 3, 3.25, 3.5. That is ROLL.
  Holes    The low end stops for all of bars 11, 27, 35, 43, 51 and 55 (each but 51 is the last bar of a section), and from beat 1.5 of bar 14 to
           its last kick. In 46, 47 and 50 the band stops on beat 2 after every shout.
  Voice    Taking the loop out of the song leaves the voice. Its lines start on the bar line or up to half a beat before it. In the hook the
           rhyme is held on beat 3 (3.00-3.12) of all the bars checked: 8, 9, 10, 20-23, 36, 38, 56-59. The lyrics page's own timings run 0.2 to 0.4 s
           early. Not certain: any other word inside a line (they are placed by counting syllables: up to half a beat).

  bars     what is heard                      what is seen
  0-3      a siren loop, a drum roll          HAZE: street lamps go over the car; the title on the rear window. Blue and white
  4-7      the 808; a dream, three times      DROP. Headlights in haze; two eyelids of light get heavier at each of the three lines, then shut
  8-11     hook 1                             The kid finds the crown. A piggy bank, a light bulb, a TOY TOWER on a key ring, a globe
  12-19    verse 1                            DROP. Out of the window: a cloud, a dashboard, a hotel, a hoop, a church, a podium
  20-27    hook 2, whole                      Blood orange. The car starts to bounce; the tower comes up THROUGH THE SUNROOF
  28-35    verse 2                            DROP. The junk on the back shelf comes alive: flames, a leg in plaster, a tape measure, records, popcorn
  36-43    hook 3, a choir behind it          DROP. The tower is FULL SIZE, the car under it; the traffic light changes
  44-55    verse 3, with stops                DROP. The streets: a relay, a bouquet, a cake; no, no, no, yes; play; a blood orange; the city itself (built-in)
  56-63    hook 4                             PEAK, THE ONLY RAINBOW. The tower wears the crown, and the car has left the ground
  64-67    the loop, the dream again          Blue. The tape runs out; the credits; parked, the kid asleep, crown over one eye

THE MOTIF is the tower: the third line of every hook, up on the rhyme, one size bigger every time. The A-Knot stands there just before it.
THE LEAD is the kid: bored, crowned, arms up, showing muscles, rapping into a seat-belt buckle, asleep. The nodding dog on the shelf answers.
WISHES THAT KEEP COMING BACK: the hook's first two lines come seven times, the first of them with other pictures every time.
COLOUR: blue and white is the road at night; red with yellow in it (blood orange) is the wish. Three at most, but for PEAK to CALM.
TYPE: Roman Duplex where there is room for its double line, as on a number plate. Words only ever bend: one that turns reads backwards.
TURNING: a tall narrow thing (bell, bulb, coins, umbrella, window, cake, bucket) only bends too: seen edge-on it could be taken for something else.
NOT the other car show: no chrome, no palms, no wheel; this is seen from inside, and from behind.
WORDS: the page is optional, read at runtime; WORDS lets a few plain ones through by digest. Pictures and times are the same without it.
Lines about guns, pills or bed get showers, a hotel bell, a hoop, popcorn. No size pulse anywhere. The kid's hands are plain lines.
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

TITLE = "Backseat Freestyle"
ARTIST = "Kendrick Lamar"
AUDIO = "music/backseat-freestyle.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "backseat-freestyle-lyrics.txt"
DURATION = 212.664

BPM = 77.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.121
END = 67.75                                   # the last chord has rung out
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "street lamps"), (4, "headlights"), (8, "hook 1: a toy"), (12, "verse 1: the window"), (20, "hook 2: the sunroof"), (28, "verse 2: the shelf"),
            (36, "hook 3: full size"), (44, "verse 3: the streets"), (52, "verse 3: the city"), (56, "hook 4: RAINBOW"), (64, "home"))
DROPS = (4, 12, 28, 36, 44, 52, 56)
PEAK, CALM = 56, 64                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("backseat-freestyle")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {23.1: ("prog:animation_a:1", 1.6), 54: ("prog:animation_b:1", 1.6)}       # bar: (a map of the world / a city drawing itself, beats)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
ROAD, WISH, HOT, DAY, SHELF = ("blue", "white", "red"), ("white", "red", "yellow"), ("red", "yellow", "white"), ("white", "red", "blue"), ("yellow", "white", "red")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 3: full size' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((4, 1.5), (5, 3.0), (6, 3.0),
          *((n, 0.0) for n in range(8, 12)), *((n, 0.0) for n in range(12, 20)), *((n, 0.0) for n in range(20, 28)), *((n, 0.0) for n in range(28, 36)),
          *((n, 0.0) for n in range(36, 44)),
          (44, 0.0), (44, 2.0), (45, 0.0), (45, 2.3), (46, 0.0), (48, 0.0), (49, 0.0), (50, 0.0), (51, 2.5), (53, 0.0), (54, 0.0), (55, 0.0),
          *((n, 0.0) for n in range(56, 64)),
          (63, 3.4), (64, 3.0), (65, 3.0), (66, 3.0))
RHYME = 3.0                                   # the beat the hook's rhyme is held on

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS: dict[int, tuple[int, str]] = {6: (-2, "872261620421"), 18: (-2, "872261620421"), 7: (3, "01431b46f183"), 30: (4, "dd56de413795"), 46: (2, "aba4cc9b8af8"), 49: (0, "3d9087d26cd8")}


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
    """Which bar, beat and time each line starts at. The words themselves are never printed: `words` only marks the places that use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _flip(stroke: list) -> list:
    return [[-x, y] for x, y in stroke]


def _crown(x: float, y: float, s: float, turn: float = 0, role: int = 1) -> list:
    """The paper crown: three points, sitting at (x, y)."""
    return _all([(role, [[-30, 0], [-36, 34], [-16, 16], [0, 42], [16, 16], [36, 34], [30, 0], [-30, 0]])], scale=s, turn=turn, dx=x, dy=y)


def _bolt(x: float, y: float, s: float) -> list:
    return [[x + s * a, y + s * b] for a, b in ((8, 50), (-18, -4), (4, -4), (-10, -50), (20, 10), (-2, 10), (8, 50))]


def _kid(k: int = 0) -> list:
    """The kid, belted in on the back seat: 0 bored, 1 crowned, 2 arms up, 3 showing muscles, 4 asleep, 5 rapping into the buckle."""
    k %= 6
    x, y = ((-4, 28), (0, 28), (0, 32), (0, 30), (10, 18), (-4, 28))[k]
    seat = [(2, [[-24, 62], [-86, 62], [-100, 46], [-100, -92], [100, -92], [100, 46], [86, 62], [24, 62]] if k != 2 else [[-100, 20], [-100, -92], [100, -92], [100, 20]]), (2, [[-100, -58], [-44, -58]]), (2, [[44, -58], [100, -58]])]
    body = [(0, [[-42, -92], [-34, -20], [-16, -4], [16, -4], [34, -20], [42, -92]]), (1, [[24, -12], [-40, -76]])]
    head = [(0, _arc(x, y, 30, 31, 90, 450, 11))]
    if k == 4:
        face = [(0, _arc(x + s * 12, y + 2, 7, 6, 180, 360, 3)) for s in (-1, 1)] + [(0, [[x - 5, y - 16], [x + 6, y - 15]])]
        return seat + body + head + face + _crown(x + 12, y + 20, 0.95, -28) + [(1, [[a, b + r], [a + r, b + r], [a, b], [a + r, b]]) for a, b, r in ((-58, 66, 13), (-84, 84, 17))]
    gaze = -5 if k == 0 else 0
    face = [(0, [[x + s * 11 + gaze, y + 9], [x + s * 11 + gaze, y + 1]]) for s in (-1, 1)]
    face += {0: [(0, [[x - 12, y - 13], [x + 6, y - 13]])], 1: [(0, _arc(x, y - 6, 14, 11, 200, 340, 4))], 2: [(0, _arc(x, y - 9, 12, 10, 180, 540, 6))],
             3: [(0, _arc(x, y - 6, 14, 11, 200, 340, 4))], 5: [(0, _arc(x + 4, y - 12, 8, 7, 0, 360, 5))]}[k]
    arms = {0: [[[-34, -20], [-62, -34], [-66, 2], [-30, 12]]], 1: [[[-34, -20], [-52, -58]], [[34, -20], [52, -58]]],
            2: [[[-34, -20], [-60, 24], [-56, 78]], [[34, -20], [60, 24], [56, 78]]],
            3: [[[-34, -20], [-74, -18], [-78, 24], [-58, 30]], [[34, -20], [74, -18], [78, 24], [58, 30]]],
            5: [[[34, -20], [54, -34], [30, 8]], [[-34, -20], [-66, 8], [-78, 44]]]}[k]
    out = seat + body + head + face + [(0, a) for a in arms]
    if k:
        out += _crown(x, y + (40 if k == 2 else 27), 0.95, (0, 0, 8, 0, 0, -8)[k])
    if k == 3:
        out += [(1, _arc(s * 58, -10, 14, 12, 20, 160, 3)) for s in (-1, 1)]
    if k == 5:
        out += [(1, _rect(7, 9, 26, 14)), (1, [[30, 6], [44, -40]])] + [(1, _arc(26, 14, r, r, -30, 30, 3)) for r in (22, 36)]
    return out


def _ride(k: int = 0) -> list:
    """The car from behind, crown in the rear window, tyres on the road: 0 low, 1 up on the left, 2 up on the right, 3 right up."""
    k %= 4
    turn, up = ((0, -8), (-9, 6), (9, 6), (0, 26))[k]
    body = [(0, [[-94, -40], [-94, 0], [-80, 12], [80, 12], [94, 0], [94, -40], [-94, -40]]), (0, [[-68, 12], [-48, 56], [48, 56], [68, 12]]), (1, _rect(13, 8, -72, -12)), (1, _rect(13, 8, 72, -12)),
            (2, _rect(26, 11, 0, -20)), (2, _arc(0, 12, 17, 24, 180, 0, 6)), *_crown(0, 32, 0.5, 0, 2)]
    out = _all(body, turn=turn, dy=up)
    for s in (-1, 1):
        out += [(0, [[s * 84, -46], [s * 84, -86], [s * 54, -86], [s * 54, -46]])]
        if k == 3:
            out += [(1, [[s * 69, -46], [s * 62, -38], [s * 76, -30], [s * 69, -20]])]
    return out + ([(2, _ray(s * 100, 30, 90 + s * d, 10, 30)) for s in (-1, 1) for d in (-20, -60)] if k in (1, 2) else [])


_LEG = [[-62, -92], [-40, -44], [-24, 0], [-11, 46], [-3, 90]]


def _iron(small: bool = False) -> list:
    """The iron tower: splayed legs, an arch, two decks, its lattice."""
    out = [(0, _LEG + _flip(_LEG)[::-1]), (0, [[-46, -44], [46, -44]]), (0, [[-29, 2], [29, 2]]), (0, [[-38, -92], *_arc(0, -74, 26, 24, 180, 0, 6), [38, -92]]), (0, [[-62, -92], [-38, -92]]), (0, [[62, -92], [38, -92]])]
    out += [(1, [[-38, -40], [22, 2]]), (1, [[38, -40], [-22, 2]]), (1, [[-22, 6], [11, 46], [-11, 46], [22, 6]])]
    return out if small else out + [(1, [[0, 90], [0, 104]])]


def _tower(k: int = 0) -> list:
    """What the kid wishes for: 0 a toy on a key ring, 1 up through the sunroof, 2 full size with the car under it, 3 wearing the crown."""
    k %= 4
    if k == 0:
        return _all(_iron(True), scale=0.62, turn=10, dx=8, dy=-34) + [(2, _arc(-10, 74, 25, 25, 0, 360, 10)), (2, _arc(-7, 42, 6, 11, 0, 360, 5)), (2, _arc(-5, 28, 5, 8, 0, 360, 4)), (2, [[12, 72], [58, 82], [62, 72], [70, 74]])]
    if k == 1:
        car = [(2, [[-100, -92], [-100, -62], [-84, -50], [84, -50], [100, -62], [100, -92], [-100, -92]]), (2, [[-72, -50], [-52, -14], [-34, -14]]), (2, [[72, -50], [52, -14], [34, -14]]), (1, _rect(10, 6, -82, -72)), (1, _rect(10, 6, 82, -72))]
        return car + _all(_iron(), scale=0.62, dy=43) + [(1, _ray(s * 40, 24, 90 - s * d, 8, 28)) for s in (-1, 1) for d in (30, 75)]
    if k == 2:
        beams = [(2, [[0, 98], [s * 104, 104]]) for s in (-1, 1)] + [(2, [[0, 98], [s * 104, 58]]) for s in (-1, 1)]
        car = [(1, [[70, -92], [70, -82], [76, -80], [80, -72], [94, -72], [98, -80], [104, -82], [104, -92], [70, -92]])]
        return _iron() + beams + car + [(2, [[-104, -92], [-66, -92]])]
    return _all(_iron(True), scale=0.9, dy=-12) + _crown(0, 68, 1.0) + [(2, _ray(0, 20, d, 78, 108)) for d in (0, 24, 156, 180)] + [(1, _ray(0, 20, d, 88, 112)) for d in (48, 132)]


def _piggy(k: int = 0) -> list:
    """A piggy bank: 0 a coin going in, 1 it has grown wings."""
    k %= 2
    out = [(0, _arc(0, -10, 66, 48, 28, 328, 13)), (0, [[56, 14], [66, 14], [84, 8], [84, -24], [66, -30], [56, -34]]), (1, [[74, 0], [74, -6]]), (0, [[26, 34], [40, 58], [50, 24]]), (1, [[46, 8], [46, 0]]), (0, [[-65, 0], [-80, 8], [-76, 18], [-90, 20]])]
    out += [(0, [[x - 9, -52 + (4 if abs(x) > 30 else 0)], [x - 9, -78], [x + 9, -78], [x + 9, -52]]) for x in (-36, 34)] + [(1, [[-20, 36], [10, 37]])]
    if k:
        return out + [(2, [[-14 + 14 * s, 22], [-44 + 14 * s, 82], [-26 + 14 * s, 78], [-24 + 14 * s, 94], [0 + 14 * s, 84], [10 + 14 * s, 26]]) for s in (0,)] + [(2, [[-70, -92], [-46, -92]]), (2, [[20, -94], [48, -94]])]
    return out + [(2, _arc(-5, 74, 20, 20, 0, 360, 9)), (2, [[-5, 84], [-5, 64]])]


def _coins(k: int = 0) -> list:
    """Three stacks of coins; on the second step they are taller and one is in the air."""
    out = []
    for x, n in ((-62, 3), (0, 5), (62, 2)) if not k % 2 else ((-62, 3), (0, 5), (62, 4)):
        top = -84 + 20 * n
        out += [(0, _arc(x, top, 27, 10, 0, 360, 8)), (0, [[x - 27, top], [x - 27, -84]]), (0, [[x + 27, top], [x + 27, -84]])]
        out += [(1 if j else 0, _arc(x, top - 20 * (j + 1), 27, 10, 180, 360, 4)) for j in range(n)]
    return out + ([(2, _arc(x, y, a, b, 0, 360, 8)) for x, y, a, b in ((-62, 60, 20, 9), (62, 48, 9, 20))] if k % 2 else [(2, _ray(0, 40, d, 8, 34)) for d in (50, 90, 130)])


def _notes(k: int = 0) -> list:
    """A wad of banknotes: the top one whole, the edges of the rest behind it; then two of them fly off."""
    out = [(0, _rect(84, 40, -8, -24)), (1, _arc(-8, -24, 24, 28, 90, 450, 10)), (0, [[-78, 2], [-78, -6]]), (0, [[62, -42], [62, -50]]), (2, [[-84, 16], [-84, 28], [88, 28], [88, -50], [76, -50]]), (2, [[-76, 28], [-76, 40], [100, 40], [100, -38], [88, -38]])]
    if not k % 2:
        return out
    return out + [(1, [[x - 22, y - 8], [x - 16, y + 14], [x + 24, y + 8], [x + 18, y - 14], [x - 22, y - 8]]) for x, y in ((-46, 70), (34, 82))]


def _chest(k: int = 0) -> list:
    """A treasure chest: 0 a crack of light, 1 wide open."""
    box = [(0, [[-74, -84], [-74, -20], [74, -20], [74, -84], [-74, -84]]), (1, _rect(10, 11, 0, -30)), (0, [[-48, -84], [-48, -20]]), (0, [[48, -84], [48, -20]])]
    if not k % 2:
        return box + _all([(0, [[-74, 0], [-74, 14], [-56, 38], [56, 38], [74, 14], [74, 0], [-74, 0]]), (0, [[-48, 0], [-48, 36]]), (0, [[48, 0], [48, 36]])], turn=8, dy=4) + [(2, _ray(80, -8, d, 10, 32)) for d in (-20, 10, 40)]
    lid = [(0, [[-74, -20], [-86, 26], [-70, 60], [70, 60], [86, 26], [74, -20]])]
    return box + lid + [(2, _arc(x, y, 14, 9, 0, 360, 6)) for x, y in ((-40, -8), (0, 0), (40, -8))] + [(2, _ray(0, 0, d, 70, 102)) for d in (55, 75, 105, 125)]


def _bulb(k: int = 0) -> list:
    """A light bulb, its rays a notch round on the second step."""
    out = [(0, [[-18, -40], [-22, -16], *_arc(0, 24, 48, 48, 215, -35, 11), [22, -16], [18, -40]]), (1, [[-14, -16], [-16, 18], [-6, 4], [0, 20], [6, 4], [16, 18], [14, -16]]), *[(2, [[-18, y], [18, y - 6]]) for y in (-46, -58, -70)], (2, [[-10, -82], [10, -82]])]
    return out + [(1, _ray(0, 24, d + 12 * (k % 2), 62, 88 + 10 * (k % 2))) for d in (-10, 20, 50, 80, 110, 140, 170)]


def _leads(k: int = 0) -> list:
    """A car battery and a pair of jump leads, a spark between the clamps."""
    out = [(0, _rect(62, 32, 0, -56)), (0, _rect(10, 6, -38, -18)), (0, _rect(10, 6, 38, -18)), (1, [[-48, -50], [-28, -50]]), (1, [[-38, -40], [-38, -60]]), (1, [[28, -50], [48, -50]])]
    for s in (-1, 1):
        out += [(1 if s < 0 else 2, [[s * 38, -10], [s * 60, 14], [s * 92, 10], [s * 84, 62], [s * 44, 58]]), (0, [[s * 44, 66], [s * 20, 70], [s * 12, 60]]), (0, [[s * 44, 50], [s * 20, 46], [s * 12, 56]])]
    return out + [(2, [[-10, 58], [-3, 66], [2, 50], [10, 58]])] + [(2, _ray(0, 58, d, 24, 40 + 10 * (k % 2))) for d in (60, 90, 120, 240, 270, 300)]


def _pylon(k: int = 0) -> list:
    """A pylon carrying its lines across the wall; a bolt on either side."""
    out = [(0, [[-34, -92], [-12, 30], [0, 92], [12, 30], [34, -92]]), (0, [[-34, -92], [22, -30], [-17, 0], [12, 30]]), (0, [[34, -92], [-22, -30], [17, 0], [-12, 30]]), (0, [[-62, 30], [62, 30]]), (0, [[-46, 58], [46, 58]]), (0, [[-62, 30], [0, 76], [62, 30]])]
    out += [(2, [[s * 62, 30], [s * 62, 20], [s * 84, 12], [s * 104, 16]]) for s in (-1, 1)] + [(2, [[s * 46, 58], [s * 76, 46], [s * 104, 52]]) for s in (-1, 1)]
    return out + [(1, _bolt(s * 74, -40, 0.8 + 0.25 * (k % 2))) for s in (-1, 1)]


def _lever(k: int = 0) -> list:
    """A big wall switch: 0 off, 1 thrown, sparks."""
    out = [(0, _rect(46, 88)), (1, _rect(24, 40)), (0, [[-32, 74], [-24, 74]]), (0, [[24, 74], [32, 74]]), (0, [[-32, -74], [-24, -74]]), (0, [[24, -74], [32, -74]])]
    if not k % 2:
        return out + [(2, [[-16, 0], [-22, -58], [22, -58], [16, 0], [-16, 0]])]
    return out + [(2, [[-16, 0], [-22, 58], [22, 58], [16, 0], [-16, 0]])] + [(1, _bolt(s * 76, 20, 0.8)) for s in (-1, 1)] + [(2, _ray(s * 50, 60, 90 - s * d, 14, 38)) for s in (-1, 1) for d in (20, 60)]


def _head(k: int = 0) -> list:
    """A head from the side, its mind at work: 0 a cog turning, 1 a storm in it."""
    out = [(0, [[-34, -92], [-32, -56], [-58, -26], [-66, 20], [-50, 62], [-10, 86], [36, 76], [58, 44], [58, 16], [74, -12], [58, -18], [58, -40], [46, -56], [20, -54], [18, -92]])]
    if k % 2:
        return out + [(1, _bolt(-4, 22, 0.95))] + [(2, _ray(0, 20, d, 96, 112)) for d in (60, 90, 120, 150)]
    cog = [[-4 + r * math.cos(math.radians(a)), 24 + r * math.sin(math.radians(a))] for i in range(8) for a, r in ((45 * i, 24), (45 * i + 12, 34), (45 * i + 30, 34))]
    return out + [(1, cog + cog[:1]), (2, _arc(-4, 24, 9, 9, 0, 360, 6))]


def _brolly(k: int = 0) -> list:
    """An umbrella in the rain: 0 holding, 1 blown inside out, 2 carrying the kid away."""
    k %= 3
    if k == 1:
        return [(0, [[-84, 74], [-50, 24], [0, 10], [50, 24], [84, 74], [40, 50], [0, 60], [-40, 50], [-84, 74]]), (0, [[0, 10], [0, -76], *_arc(-12, -76, 12, 14, 0, -180, 4)]), (0, [[0, 10], [0, 60]])] + [(1, [[x, y], [x - 16, y - 24]]) for x, y in ((-70, 0), (-34, -20), (36, -10), (72, 10), (96, -40), (-60, -56), (62, -60))]
    scale, dy = ((1, 0), (1, 0), (0.62, 40))[k]
    out = _all([(0, _arc(0, 10, 88, 76, 180, 0, 10) + [[59, 22], [29, 10], [0, 22], [-29, 10], [-59, 22], [-88, 10]]), (0, [[-29, 10], [-12, 60], [0, 86]]), (0, [[29, 10], [12, 60], [0, 86]]), (0, [[0, 98], [0, -76], *_arc(-12, -76, 12, 14, 0, -180, 4)])], scale=scale, dy=dy)
    if k == 0:
        return out + [(1, [[x, y], [x, y - 22]]) for x, y in ((-104, 50), (-96, 0), (104, 50), (96, 0), (-104, -50), (104, -50), (-84, 92), (84, 92))]
    return out + [(1, _arc(16, -32, 13, 13, 90, 450, 7)), *_crown(16, -20, 0.42, 0, 2), (1, [[14, -46], [22, -72], [44, -92]]), (1, [[22, -72], [8, -96]]), (1, [[15, -52], [0, -14]]), (1, [[16, -52], [40, -44]])] + [(2, [[-90, y], [-56, y]]) for y in (-40, -66)]


def _duck(k: int = 0) -> list:
    """A bath duck under the shower; on the second step it is a flood."""
    out = [(0, [[-60, -44], [-70, -14], [-40, -26], [-6, -24], [2, -4], *_arc(18, 18, 26, 26, 210, -40, 9), [52, -28], [40, -58], [6, -74], [-36, -70], [-60, -44]]), (1, [[42, 24], [66, 16], [42, 8]]), (0, _arc(24, 26, 4, 4, 0, 360, 4)), (0, [[-32, -40], [-8, -52], [18, -40]]),
           (2, [[-100, 98], [-24, 98], [-24, 86]]), (2, [[-56, 72], [-46, 86], [-2, 86], [8, 72], [-56, 72]])]
    return out + [(1, [[x, y], [x - 4, y - 20]]) for x, y in ((-50, 62), (-24, 62), (0, 62), (-40, 28), (-18, 24))] + [(2, [[-100 + 20 * i, -80 + (10 if (i + k) % 2 else -4) + 14 * (k % 2)] for i in range(11)])]


def _knight(k: int = 0) -> list:
    """The knight from a chess set, on its square; then it jumps."""
    up = 16 * (k % 2)
    horse = [[-36, -56], [-28, -24], [-2, 6], [-24, 0], [-46, -10], [-60, 4], [-46, 34], [-22, 62], [-20, 84], [-4, 68], [26, 58], [44, 26], [46, -12], [38, -56]]
    return [(0, [[x, y + up] for x, y in horse]), (0, _rect(48, 9, -1, -66 + up)), (1, _arc(-22, 38 + up, 5, 5, 0, 360, 4)), (1, [[6, 52 + up], [22, 26 + up], [22, -14 + up]]), (2, [[-100, -92], [100, -92]]), (2, [[-64, -78], [-100, -92]]), (2, [[64, -78], [100, -92]])] + \
        ([(2, _arc(70, 0, 26, 50, 90, -20, 4)), (2, [[82, -14], [94, -18], [100, 0]])] if k % 2 else [])


def _lights(k: int = 0) -> list:
    """A traffic light: 0 the top lamp, 1 two lamps, 2 the bottom one, blazing."""
    k %= 3
    out = [(0, [[-34, -70], [-34, 82], [-22, 94], [22, 94], [34, 82], [34, -70], [-34, -70]]), (0, [[-8, -70], [-8, -100]]), (0, [[8, -70], [8, -100]])]
    for i, y in enumerate((62, 12, -38)):
        lit = {0: i == 0, 1: i < 2, 2: i == 2}[k]
        out += [(1 if lit else 0, _arc(0, y, 19, 19, 0, 360, 9))] + ([(1, _arc(0, y, 9, 9, 0, 360, 6))] if lit else [])
        out += [(1, _ray(0, y, d, 46, 76 if k == 2 else 62)) for d in (0, 30, -30, 180, 150, 210)] if lit and i != 1 else []
    return out


def _globe(k: int = 0) -> list:
    """The world on its stand; on the second step the car is driving round it."""
    out = [(0, _arc(0, 14, 62, 62, 0, 360, 15)), (1, _arc(0, 14, 26, 62, 90, 270, 6)), (1, _arc(0, 14, 26, 62, -90, 90, 6)), (1, [[-62, 14], [62, 14]]), (1, [[-52, 46], [52, 46]]), (1, [[-52, -18], [52, -18]])]
    if not k % 2:
        return out + [(2, _arc(0, 14, 78, 78, 118, -62, 9)), (2, [[0, -64], [0, -86]]), (2, [[-36, -90], [36, -90]])]
    car = [(2, [[-30, 0], [-30, 12], [-14, 14], [-6, 28], [14, 28], [22, 14], [32, 10], [32, 0], [-30, 0]]), (2, _arc(-15, -1, 7, 7, 0, 360, 5)), (2, _arc(17, -1, 7, 7, 0, 360, 5))]
    return _all(out, scale=0.95, dy=-24) + _all(car, turn=-24, dx=32, dy=58) + [(2, [[-30 - 14 * i, 70 - 8 * i], [-48 - 14 * i, 60 - 12 * i]]) for i in range(2)]


def _alarm(k: int = 0) -> list:
    """An alarm clock with two bells: ticking, then ringing."""
    tip = (0, 9)[k % 2]
    a = (60, -70)[k % 2]
    clock = [(0, _arc(0, -8, 62, 62, 90, 450, 15)), *[(0, _arc(s * 40, 58, 22, 16, 180 - s * 38, -s * 38, 5) + [[s * 40 + 22 * math.cos(math.radians(180 - s * 38)), 58 + 16 * math.sin(math.radians(180 - s * 38))]]) for s in (-1, 1)], (0, [[-42, -56], [-56, -82]]), (0, [[42, -56], [56, -82]]),
             (1, [[0, 34], [0, -8], [36 * math.cos(math.radians(a)), -8 + 36 * math.sin(math.radians(a))]]), *[(1, _ray(0, -8, d, 48, 56)) for d in (0, 90, 180, 270)]]
    return _all(clock, turn=tip) + ([(2, _arc(s * 74, 60, 24, 24, 90 - s * 90 - 40, 90 - s * 90 + 40, 3)) for s in (-1, 1)] + [(2, _arc(s * 80, 62, 32, 32, 90 - s * 90 - 30, 90 - s * 90 + 30, 3)) for s in (-1, 1)] if k % 2 else [])


def _dog(k: int = 0) -> list:
    """The nodding dog on the back shelf: chin up, chin down."""
    head = [(0, [[-26, 34], [-34, 8], [-26, -14], [0, -22], [26, -14], [34, 8], [26, 34], [0, 40], [-26, 34]]), (1, [[-26, 34], [-50, 18], [-46, -16], [-32, -4]]), (1, [[26, 34], [50, 18], [46, -16], [32, -4]]),
            (0, [[-12, 14], [-12, 6]]), (0, [[12, 14], [12, 6]]), (1, [[-8, -4], [8, -4], [0, -12], [-8, -4]])]
    body = [(0, [[-22, 4], [-44, -44], [-46, -80], [46, -80], [44, -44], [22, 4]]), (0, [[-16, -80], [-14, -48], [14, -48], [16, -80]]), (2, [[-100, -80], [-50, -80]]), (2, [[50, -80], [100, -80]])]
    return _all(head, dx=(0, 0)[k % 2], dy=(48, 26)[k % 2], turn=(6, -6)[k % 2]) + body + [(2, _arc(s * 66, (64, 34)[k % 2], 14, 22, 60 if s > 0 else 120, -60 if s > 0 else 240, 4)) for s in (-1, 1)]


def _horn(k: int = 0) -> list:
    """A megaphone, shouting; louder on the second step."""
    out = [(0, [[-62, -16], [-62, 20], [-34, 24], [34, 62], [34, -54], [-34, -20], [-62, -16]]), (0, [[-34, 24], [-34, -20]]), (0, [[-50, -18], [-44, -64], [-22, -64], [-24, -26]]), (1, _arc(34, 4, 13, 58, 90, -90, 7))]
    return out + [(1 + i % 2, _ray(34, 4, d, 28 + 10 * (k % 2), 58 + 12 * (k % 2))) for i, d in enumerate((-50, -25, 0, 25, 50))]


def _trio(k: int = 0) -> list:
    """A ring, a heart and a party mask, side by side; on the second step they jump."""
    a, b = ((0, 14), (14, 0))[k % 2]
    ring = [(0, _arc(-68, -14 + a, 26, 26, 60, 420, 9)), (1, [[-68, 14 + a], [-82, 32 + a], [-76, 42 + a], [-60, 42 + a], [-54, 32 + a], [-68, 14 + a]]), (1, [[-82, 32 + a], [-54, 32 + a]])]
    heart = [(1, [[0, -36 + b], [-28, -2 + b], [-28, 18 + b], [-14, 28 + b], [0, 14 + b], [14, 28 + b], [28, 18 + b], [28, -2 + b], [0, -36 + b]])]
    mask = [(2, [[38, 26 + a], [70, 16 + a], [102, 26 + a], [98, -8 + a], [82, -18 + a], [70, -6 + a], [58, -18 + a], [42, -8 + a], [38, 26 + a]]), (0, _arc(56, 5 + a, 7, 5, 0, 360, 5)), (0, _arc(84, 5 + a, 7, 5, 0, 360, 5))]
    return ring + heart + mask + [(0, [[-94, -62], [94, -62]])]


def _box_ring(k: int = 0) -> list:
    """A little box with a ring in it: the lid up, then a sparkle."""
    out = [(0, [[-56, -78], [-56, -26], [56, -26], [56, -78], [-56, -78]]), (0, [[-56, -26], [-66, 60], [66, 60], [56, -26]]), (1, _arc(0, -6, 26, 26, -50, 230, 9)), (2, [[0, 20], [-15, 36], [-9, 46], [9, 46], [15, 36], [0, 20]]), (0, [[-56, -52], [56, -52]])]
    return out + [(2, _ray(0, 36, d, 26, 48 + 10 * (k % 2))) for d in ((0, 45, 90, 135, 180) if k % 2 else (60, 90, 120))]


def _cloud(k: int = 0) -> list:
    """The kid looking over the edge of a cloud, arms on it, drifting."""
    dx = (-8, 8)[k % 2]
    cloud = [[-84, -40], [-98, -14], [-76, 8], [-56, 4], [-44, 30], [-14, 38], [10, 24], [34, 40], [62, 28], [66, 4], [92, -4], [94, -32], [76, -44], [-84, -40]]
    out = [(0, [[x + dx, y - 14] for x, y in cloud])]
    out += [(1, _arc(dx - 12, 44, 19, 19, -40, 220, 8)), *_crown(dx - 12, 60, 0.62, 8, 2), (1, [[dx - 18, 48], [dx - 18, 43]]), (1, [[dx - 6, 48], [dx - 6, 43]]), (1, [[dx + 16, 24], [dx + 52, 46]]), (1, [[dx - 40, 20], [dx - 66, 50]])]
    return out + [(2, [[x, y], [x + 30, y]]) for x, y in ((-90, -76), (-40, -90), (30, -78), (64, 78), (-100, 78))]


def _case(k: int = 0) -> list:
    """A suitcase that never went anywhere: stickers on it, then crossed out."""
    out = [(0, [[-76, -70], [-76, 30], [76, 30], [76, -70], [-76, -70]]), (0, [[-28, 30], [-28, 54], [28, 54], [28, 30]]), (0, [[-50, 30], [-50, -70]]), (0, [[50, 30], [50, -70]])]
    if k % 2:
        return out + [(1, [[-96, -92], [96, 70]]), (1, [[-96, 70], [96, -92]])]
    return out + [(1, _arc(-14, -4, 18, 18, 0, 360, 8)), (1, _ray(-14, -4, 45, -18, 18)), (2, [[4, -56], [22, -24], [40, -56], [4, -56]])]


def _dial(k: int = 0) -> list:
    """The speedometer, its needle going round."""
    a = (150, 10)[k % 2]
    out = [(0, _arc(0, -30, 96, 96, 205, -25, 16)), (0, [[-87, -70], [87, -70]]), *[(0, _ray(0, -30, d, 78, 92)) for d in (180, 150, 120, 90, 60)], *[(1, _ray(0, -30, d, 72, 92)) for d in (30, 10, -10)], (1, [[0, -38], [84 * math.cos(math.radians(a)), -30 + 84 * math.sin(math.radians(a))], [0, -22], [-8, -30], [0, -38]])]
    return out + [(2, _rect(24, 10, 0, -54)), (2, [[-14, -54], [14, -54]])]


def _racer(k: int = 0) -> list:
    """A low sports car flat out, speed lines behind it."""
    y = 4 * (k % 2)
    out = [(0, [[-92, -30], [-96, 0], [-62, 10], [-24, 36], [22, 34], [52, 8], [98, -8], [100, -30], [72, -30]]), (0, [[36, -30], [-40, -30]]), (0, [[-76, -30], [-92, -30]]), (1, [[-34, 12], [-18, 28], [16, 27], [34, 9], [-34, 12]]), (0, _arc(-58, -34, 18, 18, 0, 360, 9)), (0, _arc(54, -34, 18, 18, 0, 360, 9)),
           (0, [[-96, 0], [-100, 24], [-78, 22]])]
    return [(r, [[p[0], p[1] + y] for p in s]) for r, s in out] + [(2, [[a, b], [a + 44, b]]) for a, b in ((-104, 56), (-70, 72), (-100, -66), (-40, -70), (20, -66))] + [(1, [[-100, -54], [100, -54]])]


def _bell(k: int = 0) -> list:
    """The bell on a hotel desk: pressed, and it rings."""
    out = [(0, [[-66, -40], *_arc(0, -40, 58, 62, 180, 0, 10), [66, -40], [-66, -40]]), (0, _rect(76, 8, 0, -52)), (1, _rect(9, 6, 0, 28 + 4 * (1 - k % 2))), (2, [[-104, -62], [104, -62]]), (0, _arc(-20, -30, 20, 34, 170, 110, 3))]
    return out + [(1, _ray(0, -10, d, 72, 92 + 10 * (k % 2))) for d in (30, 60, 90, 120, 150)]


def _hanger(k: int = 0) -> list:
    """The card on a hotel door handle: a moon and a star, do not disturb."""
    out = [(0, [[-40, -92], [-40, 60], [-26, 88], [26, 88], [40, 60], [40, -92], [-40, -92]]), (0, _arc(0, 56, 18, 18, -90, 210, 8)), (2, [[14, 56], [92, 56], [92, 46], [18, 46]])]
    return _all(out[:2], turn=(-4, 8)[k % 2]) + out[2:] + [(1, _arc(-4, -14, 25, 25, 50, 310, 8) + _arc(6, -14, 20, 20, 290, 70, 6)), (1, [[18, 14], [18, -2]]), (1, [[10, 6], [26, 6]]), (1, [[-22, -62], [22, -62]]), (1, [[-14, -74], [14, -74]])]


def _hoop(k: int = 0) -> list:
    """A basketball hoop: 0 the ball on its way, 1 straight in."""
    out = [(0, _rect(66, 44, -20, 48)), (0, _rect(22, 16, -20, 36)), (1, _arc(-20, 6, 30, 8, 0, 360, 9)), *[(2, [[-20 + a, 4], [-20 + a * 0.65, -20], [-20 + a * 0.5, -44]]) for a in (-28, -10, 10, 28)], (2, [[-36, -22], [-4, -22]])]
    x, y = ((76, -30), (-20, -72))[k % 2]
    out += [(1, _arc(x, y, 22, 22, 0, 360, 9)), (1, _ray(x, y, 60, -22, 22)), (1, _arc(x + 20, y + 10, 24, 24, 150, 235, 3))]
    return out + ([(2, _arc(30, -40, 60, 122, 10, 50, 4))] if not k % 2 else [(2, _ray(-20, -72, d, 32, 50)) for d in (200, 240, 300, 340)])


def _window(k: int = 0) -> list:
    """A tall church window, light coming through it."""
    out = [(0, [[-46, -92], [-46, 26], [-30, 66], [0, 94], [30, 66], [46, 26], [46, -92], [-46, -92]]), (0, _arc(0, 34, 24, 24, 90, 450, 10)), *[(1, _ray(0, 34, d + 30 * (k % 2), 0, 24)) for d in (90, 210, 330)], (1, [[0, 10], [0, -92]]), (1, [[-46, -8], [0, -32], [46, -8]]), (1, [[-46, -56], [0, -80], [46, -56]])]
    return out + [(2, _ray(0, 34, d, 74, 100 + 6 * (k % 2))) for d in (20, 0, -20, 160, 180, 200)]


def _rise(k: int = 0) -> list:
    """The kid getting up off a cushion: 0 kneeling, 1 standing tall."""
    cushion = [(2, [[-56, -92], [-64, -78], [-52, -68], [52, -68], [64, -78], [56, -92], [-56, -92]]), (2, [[-14, -80], [14, -80]])]
    if not k % 2:
        return cushion + [(0, _arc(4, 34, 20, 20, 90, 450, 9)), *_crown(4, 52, 0.62), (0, [[2, 14], [-6, -26], [30, -32], [30, -66], [-14, -66]]), (0, [[0, 4], [22, -14], [36, 6]])]
    return cushion + [(0, _arc(0, 58, 19, 19, 90, 450, 9)), *_crown(0, 75, 0.6), (0, [[0, 39], [0, -14]]), (0, [[-20, -68], [0, -14], [20, -68]]), (0, [[0, 30], [-28, 10], [-10, -8]]), (0, [[0, 30], [28, 10], [10, -8]])] + [(1, _ray(0, 10, d, 56, 84)) for d in (0, 25, 155, 180)]


def _parking(k: int = 0) -> list:
    """A parking sign, and the back of the car pulling in under it."""
    out = [(0, _rect(38, 38, -40, 50)), (1, [[-54, 26], [-54, 74], [-34, 74], [-22, 62], [-34, 48], [-54, 48]]), (0, [[-44, 12], [-44, -92]]), (0, [[-36, 12], [-36, -92]])]
    return out + _all([p for p in _ride(k % 2) if p[1]][:7], scale=0.6, dx=42, dy=-40) + [(2, [[-100, -92], [104, -92]])]


def _bucket(k: int = 0) -> list:
    """A bucket of chicken, a drumstick on top; then one jumps out."""
    y = 18 * (k % 2)
    out = [(0, [[-52, 0], [-38, -90], [38, -90], [52, 0], [-52, 0]]), *[(1, [[x, 0], [x * 0.74, -90]]) for x in (-26, 0, 26)]]
    leg = [(2, [[-8, 0], [-26, 20], [-26, 44], [-6, 60], [16, 54], [26, 34], [18, 14], [8, 0]]), (0, [[-7, 0], [-6, -20], [-14, -30], [0, -34], [12, -30], [7, -20], [8, 0]])]
    return out + _all(leg, scale=0.86, turn=150, dx=-6, dy=62 + y) + [(2, _arc(-34, 0, 18, 26, 180, 20, 5)), (2, _arc(36, 0, 16, 22, 160, 0, 5))]


def _podium(k: int = 0) -> list:
    """The winners' steps, the kid on the top one with a cup."""
    out = [(0, [[-96, -92], [-96, -46], [-32, -46], [-32, -14], [32, -14], [32, -58], [96, -58], [96, -92], [-96, -92]]), (1, [[-6, -42], [2, -34], [2, -72]]), (1, [[-74, -58], [-58, -58], [-58, -68], [-74, -78], [-56, -78]]), (1, [[54, -66], [72, -66], [62, -74], [72, -82], [54, -84]])]
    x = 0
    out += [(0, _arc(x, 46, 15, 15, 90, 450, 8)), *_crown(x, 59, 0.5), (0, [[x, 31], [x, 6]]), (0, [[x - 12, -14], [x, 6], [x + 12, -14]]), (0, [[x, 24], [x - 24, 46], [x - 26, 70]]), (0, [[x, 24], [x + 24, 40], [x + 36, 62]])]
    return out + [(2, [[24, 62], [28, 90], [52, 90], [48, 62], [24, 62]])] + [(2, _ray(0, 46, d, 72, 96)) for d in ((0, 180, 155) if not k % 2 else (15, 165, 190))]


def _dresser(k: int = 0) -> list:
    """A chest of drawers with a row of little flames along the top; then twice as many."""
    out = [(0, [[-84, -92], [-84, 0], [84, 0], [84, -92], [-84, -92]]), (0, [[-84, -46], [84, -46]]), (0, [[0, 0], [0, -92]]), *[(1, [[x - 9, y], [x + 9, y]]) for x in (-42, 42) for y in (-22, -70)]]
    n = (5, 7)[k % 2]
    for i in range(n):
        x, h = -72 + 144 * i / (n - 1), 40 + 12 * ((i + k) % 2)
        out += [(1, [[x, 2], [x, 14]]), (2, [[x, 18], [x - 8, 30], [x, 18 + h], [x + 8, 30], [x, 18]])]
    return out


def _hose(k: int = 0) -> list:
    """A fire extinguisher putting something out."""
    out = [(0, [[-66, -92], [-66, 12], [-52, 30], [-28, 30], [-14, 12], [-14, -92], [-66, -92]]), (0, [[-48, 30], [-48, 44], [-32, 44], [-32, 30]]), (1, [[-54, 62], [-20, 50], [-54, 48]]), (1, [[-32, 40], [-4, 40], [6, 20], [10, 40]]), (1, [[4, 46], [30, 58], [34, 44], [10, 36], [4, 46]]), (1, _rect(16, 18, -40, -32))]
    return out + [(2, [[38, 52 - 4 * a], [70, 56 - 14 * a], [102, 62 - 26 * a - 6 * ((k + a) % 2)]]) for a in range(5)]


def _plaster(k: int = 0) -> list:
    """A foot in plaster, signed with a heart, between a pair of crutches; the crutches lean."""
    lean = 8 * (k % 2)
    out = [(0, [[-26, 70], [-28, -44], [-20, -66], [44, -66], [50, -50], [40, -38], [16, -30], [14, 70], [-26, 70]]), (0, [[-32, 70], [-32, 84], [20, 84], [20, 70]]), *[(0, _arc(46, y, 7, 5, -90, 90, 3)) for y in (-44, -58)],
           (1, [[-7, 8], [-22, 24], [-21, 34], [-13, 38], [-7, 31], [-1, 38], [7, 34], [8, 24], [-7, 8]]), (1, [[-18, -14], [6, -18]]), (1, [[-16, -26], [4, -30]])]
    for s in (-1, 1):
        x = s * 80
        out += [(2, [[x - 16 + lean, 88], [x + 16 + lean, 88]]), (2, [[x - 12 + lean, 88], [x, -40], [x, -92]]), (2, [[x + 12 + lean, 88], [x, -40]]), (2, [[x - 8 + lean / 2, 30], [x + 8 + lean / 2, 30]])]
    return out


def _tape(k: int = 0) -> list:
    """A tape measure running out of tape."""
    end = (60, 104)[k % 2]
    out = [(0, [[-96, -40], [-96, 30], [-78, 48], [-44, 48], [-26, 30], [-26, -40], [-96, -40]]), (1, _arc(-61, 4, 22, 22, 0, 360, 9)), (0, [[-26, -40], [end, -40], [end, -56]]), (0, [[-26, -22], [end, -22], [end, -40]])]
    out += [(2, [[x, -22], [x, -31 if i % 2 else -36]]) for i, x in enumerate(range(-14, int(end) - 4, 12))]
    return out + ([(1, _bolt(60, 40, 0.8)), (1, _ray(end, -40, 0, 0, 0.5))] if k % 2 else [(1, [[10, 20], [46, 20], [36, 30]]), (1, [[46, 20], [36, 10]])])


def _hare(k: int = 0) -> list:
    """A hare flat out: stretched, then gathered."""
    if not k % 2:
        out = [(0, [[-84, -34], [-62, -4], [-30, 12], [14, 10], [40, 24], [50, 40], [18, 64], [8, 76], [40, 66], [62, 46], [84, 34], [90, 20], [66, 8], [44, -10], [76, -40], [96, -44]]), (0, [[-84, -34], [-100, -52]]), (0, [[-60, -26], [-30, -20], [6, -22], [30, -18], [62, -52]]), (0, [[-60, -26], [-92, -64]])]
    else:
        out = [(0, [[-58, -30], [-62, 4], [-30, 30], [10, 20], [36, 26], [44, 42], [14, 60], [4, 74], [36, 66], [58, 48], [82, 36], [86, 22], [62, 10], [42, -8], [30, -40], [10, -60]]), (0, [[-58, -30], [-10, -46], [30, -62]]), (0, [[-34, -36], [4, -14]])]
    return out + [(1, _arc(68, 30, 3, 3, 0, 360, 4)), (1, _arc(-69, 3 + 7 * (k % 2), 9, 9, 0, 360, 6))] + [(2, [[x, y], [x + 34, y]]) for x, y in ((-104, 36), (-84, 54), (-104, -78), (-30, -84), (40, -78))]


def _blush(k: int = 0) -> list:
    """A face trying to look as if nothing happened, cheeks burning."""
    out = [(0, _arc(0, 0, 86, 86, 90, 450, 15)), *[(0, _arc(s * 32, 22, 13, 9, 200, 340, 3)) for s in (-1, 1)], (0, [[-20, -40], [-8, -34], [6, -42], [22, -36]]), *[(0, [[s * 46, 46], [s * 20, 54]]) for s in (-1, 1)]]
    return out + [(1, [[s * 52 + d, -2], [s * 52 + d - 8, -20 - 4 * (k % 2)]]) for s in (-1, 1) for d in (-10, 2, 14)] + [(2, [[64, 88], [56, 70], [64, 62], [72, 70], [64, 88]])]


def _deck(k: int = 0) -> list:
    """A record on a turntable, the arm on it; the label a notch round."""
    a = 50 * (k % 2)
    return [(0, _rect(98, 74)), (1, _arc(-22, 0, 62, 62, 0, 360, 16)), (1, _arc(-22, 0, 44, 44, 20 + a, 110 + a, 5)), (1, _arc(-22, 0, 44, 44, 200 + a, 290 + a, 5)), (2, _arc(-22, 0, 19, 19, a, a + 360, 8)), (2, _ray(-22, 0, a, 0, 19)), (0, _arc(72, 50, 12, 12, 0, 360, 7)), (0, [[72, 50], [70, -10], [30, -34], [22, -28]]), (0, [[64, -58], [84, -58]])]


def _popcorn(k: int = 0) -> list:
    """A striped tub of popcorn, popping."""
    out = [(0, [[-48, 10], [-34, -92], [34, -92], [48, 10], [-48, 10]]), *[(1, [[x, 10], [x * 0.72, -92]]) for x in (-28, -9, 9, 28)], (2, [[-48, 10], [-54, 30], [-34, 42], [-18, 34], [-4, 50], [16, 36], [36, 44], [54, 28], [48, 10]])]
    for i, (x, y) in enumerate(((-58, 66), (-22, 84), (20, 76), (62, 62), (-84, 32), (86, 28))):
        y += 12 * ((i + k) % 2)
        out.append((2, [[x - 9, y], [x - 3, y + 9], [x + 6, y + 8], [x + 9, y - 2], [x, y - 9], [x - 9, y]]))
    return out


def _bow(k: int = 0) -> list:
    """Dressed to impress: a dinner jacket and a bow tie."""
    t = 8 * (k % 2)
    return [(1, [[0, 34], [-34, 54 + t], [-38, 16 - t], [0, 34], [34, 54 + t], [38, 16 - t], [0, 34]]), (0, [[-96, -92], [-88, 20], [-40, 60]]), (0, [[96, -92], [88, 20], [40, 60]]), (0, [[-40, 60], [-52, -8], [0, -84], [52, -8], [40, 60]]), (0, [[0, -84], [0, -98]]),
            (2, [[0, 0], [0, -8]]), (2, [[0, -30], [0, -38]]), (1, [[58, -30], [72, -22], [84, -32]]), (0, [[-22, 92], [-22, 62]]), (0, [[22, 92], [22, 62]])]


def _skate(k: int = 0) -> list:
    """A roller skate, rolling."""
    out = [(0, [[-44, 84], [-46, 0], [-56, -34], [70, -34], [74, -10], [44, 6], [16, 18], [12, 84], [-44, 84]]), (0, [[-62, -34], [-62, -46], [78, -46], [78, -34]]), *[(1, _arc(x, -66, 18, 18, 0, 360, 8)) for x in (-38, 54)], *[(1, _ray(x, -66, 45 + 45 * (k % 2), -18, 18)) for x in (-38, 54)], *[(2, [[-4, y], [18, y - 8]]) for y in (64, 44, 24)], (2, [[-44, 66], [-20, 66]])]
    return out + [(2, [[x, y], [x + 24, y]]) for x, y in ((-104, -20), (-100, -50), (-104, -80))]


def _polaroid(k: int = 0) -> list:
    """An instant photo of the kid, posing."""
    kid = [(1, _arc(0, 40, 16, 16, 90, 450, 8)), *_crown(0, 54, 0.52, 0, 2), (1, [[0, 24], [0, -14]]), (1, [[0, 14], [-34, 14], [-36, 42]]), (1, [[0, 14], [34, 14], [36, 42]] if k % 2 else [[0, 14], [26, -2], [6, -14]])]
    return _all([(0, _rect(62, 80)), (0, _rect(50, 52, 0, 18))] + _all(kid, dy=-2), turn=(8, -8)[k % 2]) + ([(2, _ray(s * 78, 80, 90 - s * d, 6, 24)) for s in (-1, 1) for d in (0, 60, 120)] if k % 2 else [])


def _mic(k: int = 0) -> list:
    """An old stage microphone, shining."""
    out = [(0, [[-34, 0], [-40, 34], [-32, 66], [0, 82], [32, 66], [40, 34], [34, 0], [18, -14], [-18, -14], [-34, 0]]), (1, [[-38, 24], [38, 24]]), (1, [[-38, 46], [38, 46]]), (1, [[0, 82], [0, -14]]), (1, [[-20, 74], [-20, -12]]), (1, [[20, 74], [20, -12]]), (0, [[0, -14], [0, -72]]), (0, [[-34, -92], [-26, -76], [26, -76], [34, -92], [-34, -92]])]
    return out + [(2, _ray(0, 34, d + 9 * (k % 2), 58, 88)) for d in range(-40, 230, 30) if not 60 < d < 120]


def _runner(x: float, k: int, role: int = 0) -> list:
    legs = ([[0, -10], [26, -30], [16, -62]], [[0, -10], [-20, -36], [-50, -34]]) if not k % 2 else ([[0, -10], [18, -38], [38, -60]], [[0, -10], [-14, -40], [-36, -58]])
    return [(role, [[p[0] + x, p[1]] for p in s]) for s in (_arc(10, 52, 14, 14, 90, 450, 7), [[6, 38], [0, -10]], *legs)]


def _relay(k: int = 0) -> list:
    """Two runners, one passing the other a baton; then a bouquet."""
    out = _runner(-50, k) + _runner(50, k + 1, 1) + [(0, [[-46, 26], [-20, 14], [0, 22]]), (1, [[54, 26], [30, 8], [10, 18]]), (0, [[-46, 26], [-68, 8], [-60, -8]]), (1, [[54, 26], [78, 16], [84, 34]])]
    if k % 2:
        return out + [(2, [[2, 20], [-8, 46], [16, 46], [2, 20]]), *[(2, _arc(x, y, 8, 8, 0, 360, 5)) for x, y in ((-10, 56), (4, 64), (18, 56))], (2, [[-100, -74], [100, -74]])]
    return out + [(2, [[-10, 16], [16, 28], [18, 23], [-8, 11], [-10, 16]]), (2, [[-100, -74], [100, -74]])]


def _posy(k: int = 0) -> list:
    """A bouquet, tied; the flowers open."""
    r = (13, 18)[k % 2]
    out = [(0, [[-14, -30], [-52, 26], [52, 26], [14, -30], [-14, -30]]), (0, [[-14, -30], [-24, -86]]), (0, [[14, -30], [24, -86]]), (0, [[0, -30], [0, -90]]), (2, [[0, -30], [-28, -18], [-26, -44], [0, -30], [28, -18], [26, -44], [0, -30]])]
    return out + [(1, [[x + (r if i % 2 else r * 0.5) * math.cos(math.pi * i / 5), y + (r if i % 2 else r * 0.5) * math.sin(math.pi * i / 5)] for i in range(11)]) for x, y in ((-40, 50), (0, 44), (40, 50), (-20, 78), (20, 78))]


def _cake(k: int = 0) -> list:
    """A wedding cake; at the second step two hearts jump off the top."""
    out = [(0, _rect(78, 18, 0, -72)), (0, _rect(54, 18, 0, -36)), (0, _rect(30, 17, 0, -1))] + [(1, [[-w + 2 * w * i / n, y - (0 if i % 2 == 0 else 13)] for i in range(n + 1)]) for w, y, n in ((78, -54, 8), (54, -18, 6), (30, 16, 4))] + [(0, [[-98, -92], [98, -92]])]
    up = 12 * (k % 2)
    return out + [(2, [[x, 24 + up], [x - 17, 46 + up], [x - 16, 58 + up], [x - 7, 62 + up], [x, 54 + up], [x + 7, 62 + up], [x + 16, 58 + up], [x + 17, 46 + up], [x, 24 + up]]) for x in (-20, 20)]


def _answer(k: int = 0) -> list:
    """Four answers: 0 no entry, 1 a cross, 2 the barrier down, 3 yes: a tick, and the barrier up."""
    k %= 4
    if k == 0:
        return [(1, _arc(0, 0, 92, 92, 90, 450, 18)), (0, _rect(60, 16)), (1, _arc(0, 0, 78, 78, 30, 150, 6)), (1, _arc(0, 0, 78, 78, 210, 330, 6))]
    if k == 1:
        return [(1, [[-94, 66], [-66, 94], [0, 28], [66, 94], [94, 66], [28, 0], [94, -66], [66, -94], [0, -28], [-66, -94], [-94, -66], [-28, 0], [-94, 66]])]
    post = [(0, _rect(13, 46, -74, -46)), (0, [[-104, -92], [104, -92]])]
    arm = [(1, [[0, -9], [0, 9], [172, 6], [172, -6], [0, -9]]), *[(1, [[x, -8], [x + 14, 8]]) for x in (28, 62, 96, 130)]]
    if k == 2:
        return post + _all(arm, dx=-74, dy=-14) + [(2, _arc(12, 48, 24, 24, 0, 360, 9)), (2, [[-2, 48], [26, 48]])]
    return post + _all(arm, turn=68, scale=0.72, dx=-74, dy=-14) + [(2, [[-8, 10], [20, -28], [92, 74], [78, 86], [20, 6], [4, 26], [-8, 10]])]


def _cage(k: int = 0) -> list:
    """A birdcage: 0 its door open, 1 the bird is out."""
    out = [(0, [[-48, -80], [-48, 20], *_arc(0, 20, 48, 48, 180, 0, 8), [48, -80], [-48, -80]]), *[(0, [[x, -80], [x, 60 - abs(x) * 0.5]]) for x in (-24, 0)], (0, _arc(0, 80, 9, 11, 0, 360, 6)), (0, [[24, -80], [24, -44]]), (0, [[24, 14], [24, 48]]), (2, [[24, 14], [66, 24], [66, -54], [24, -44]])]
    if k % 2:
        return _all(out, scale=0.85, dx=-36, dy=-8) + [(1, [[36, 40], [54, 62], [66, 48], [92, 76], [80, 44], [96, 34], [78, 30], [60, 20], [36, 40]]), (1, [[54, 62], [44, 88], [70, 56]]), (2, _arc(30, 6, 60, 40, 10, 40, 3))]
    return out + [(1, [[-40, -46], [-24, -30], [-6, -30], [2, -20], [14, -20], [18, -28], [8, -34], [-4, -52], [-24, -54], [-40, -46]]), (1, [[-14, -54], [-14, -64]])]


def _specs(k: int = 0) -> list:
    """Dark glasses and a white stick; still, a heart gets through."""
    out = [(0, [[-92, 40], [-86, 0], [-60, -14], [-30, -6], [-16, 40], [-92, 40]]), (0, [[92, 40], [86, 0], [60, -14], [30, -6], [16, 40], [92, 40]]), (0, [[-16, 34], [0, 42], [16, 34]]), *[(1, [[x, 30], [x + 24, 0]]) for x in (-76, -52, 34, 58)]]
    y = -56 + 10 * (k % 2)
    return out + [(2, [[0, y - 28], [-30, y + 4], [-30, y + 18], [-15, y + 28], [0, y + 14], [15, y + 28], [30, y + 18], [30, y + 4], [0, y - 28]])] + ([(2, _ray(0, y, d, 46, 64)) for d in (0, 180, 215, 325)] if k % 2 else [])


def _asks(k: int = 0) -> list:
    """Question marks, one after another, each a different size."""
    out = []
    for i, (x, s, t) in enumerate(((-64, 0.72, 10), (2, 1.0, -6), (66, 0.66, 12))):
        t = t if not k % 2 else -t
        out += _all([(i, [[-30, 40], [-24, 68], [0, 80], [26, 68], [30, 42], [4, 14], [0, -16]]), (i, _arc(0, -44, 7, 7, 0, 360, 5))], scale=s, turn=t, dx=x, dy=(-14, 8, 0)[i])
    return out


def _stall(k: int = 0) -> list:
    """A market stall, everything must go."""
    out = [(0, [[-86, 76], [-98, 34], [98, 34], [86, 76], [-86, 76]]), (1, [p for i in range(7) for p in ([-98 + 28 * i, 34], [-84 + 28 * i, 20])] + [[98, 34]]), *[(1, [[-86 + 28.6 * i, 76], [-98 + 32.6 * i, 34]]) for i in (1, 2, 3, 4, 5)], (0, [[-84, 24], [-84, -92]]), (0, [[84, 24], [84, -92]]), (0, _rect(84, 14, 0, -34))]
    return out + [(2, _arc(x, -8 + 8 * ((i + k) % 2), 11, 11, 0, 360, 6)) for i, x in enumerate((-54, -20, 14))] + [(2, _arc(54, 2, 16, 16, 90, 450, 7)), (2, [[54, 12], [54, 2], [62, 2]])]


def _play(k: int = 0) -> list:
    """Go and play: 0 a ball, 1 a game pad, 2 a swing."""
    k %= 3
    if k == 0:
        star = [[34 * math.cos(math.radians(90 + 72 * i)), 6 + 34 * math.sin(math.radians(90 + 72 * i))] for i in range(6)]
        return [(0, _arc(0, 6, 82, 82, 90, 450, 16)), (1, star), *[(1, _ray(0, 6, 90 + 72 * i, 34, 82)) for i in range(5)], (2, [[-60, -94], [60, -94]])]
    if k == 1:
        return [(0, [[-60, 44], [-92, 8], [-100, -44], [-78, -62], [-46, -24], [46, -24], [78, -62], [100, -44], [92, 8], [60, 44], [-60, 44]]), (1, [[-52, 26], [-52, -10]]), (1, [[-70, 8], [-34, 8]]), *[(2, _arc(x, y, 8, 8, 0, 360, 6)) for x, y in ((38, 8), (66, 8), (52, 22), (52, -6))], (0, [[0, 44], [0, 64], [30, 76], [24, 98]])]
    kid = [(0, _arc(28, 14, 15, 15, 90, 450, 8)), *_crown(28, 26, 0.5), (0, [[24, 0], [14, -40], [48, -46], [66, -22]])]
    return kid + [(2, [[-92, -92], [-60, 90], [-30, -92]]), (2, [[-60, 90], [60, 90]]), (2, [[92, -92], [60, 90], [44, -10]]), (1, [[-8, 90], [18, -46]]), (1, [[6, -40], [36, -52]])]


def _orange(k: int = 0) -> list:
    """Half a blood orange; then a glass of it, with a straw."""
    if k % 2:
        return [(1, [[-44, 40], [-32, -92], [32, -92], [44, 40], [-44, 40]]), (0, [[-40, 10], [-20, 16], [0, 8], [20, 16], [40, 10]]), (2, [[-4, -60], [26, 84], [54, 92]])] + [(0, _arc(-46, 44, 30, 30, 0, 360, 10)), *[(0, _ray(-46, 44, d, -24, 24)) for d in (0, 60, 120)]]
    out = [(1, _arc(0, 0, 92, 92, 0, 360, 18)), (0, _arc(0, 0, 78, 78, 0, 360, 14))]
    for i in range(8):
        a = 45 * i + 22
        out.append((0 if i % 2 else 1, [[14 * math.cos(math.radians(a)), 14 * math.sin(math.radians(a))], [66 * math.cos(math.radians(a - 15)), 66 * math.sin(math.radians(a - 15))], [66 * math.cos(math.radians(a + 15)), 66 * math.sin(math.radians(a + 15))], [14 * math.cos(math.radians(a)), 14 * math.sin(math.radians(a))]]))
    return out


def _playbook(k: int = 0) -> list:
    """The coach's board: noughts, crosses and a way through."""
    out = [(0, _rect(98, 80))] + [(1, _arc(x, y, 11, 11, 0, 360, 7)) for x, y in ((-60, -40), (-16, -46), (36, -40))]
    for x, y in ((-50, 30), (6, 40), (56, 22)):
        out += [(0, [[x - 10, y - 10], [x + 10, y + 10]]), (0, [[x - 10, y + 10], [x + 10, y - 10]])]
    way = [[-16, -32], [-22, 0], [-20, 60], [36, 64], [82, 62]] if not k % 2 else [[36, -26], [30, 6], [82, 0], [84, 60]]
    a, b = way[-1]
    return out + [(2, way), (2, [[a - 14, b + 12], [a, b], [a - 14, b - 12]] if not k % 2 else [[a - 12, b - 14], [a, b], [a + 10, b - 14]])]


def _signs(k: int = 0) -> list:
    """A signpost with too many ways to go."""
    f = 1 if not k % 2 else -1
    out = [(0, [[-5, -92], [-5, 90], [5, 90], [5, -92]]), (0, [[-34, -92], [34, -92]])]
    for i, (y, s, role) in enumerate(((66, 1, 1), (28, -1, 2), (-10, 1, 1), (-48, -1, 2))):
        s *= f
        out.append((role, [[s * -30, y - 15], [s * -30, y + 15], [s * 66, y + 15], [s * 88, y], [s * 66, y - 15], [s * -30, y - 15]]))
    return out


def _skyline(k: int = 0) -> list:
    """The city, low, with its palms, the car on the road in front."""
    out = [(0, [[-104, -40], [-104, -4], [-78, -4], [-78, 30], [-54, 30], [-54, 4], [-34, 4], [-34, 62], [-22, 76], [-10, 62], [-10, 16], [14, 16], [14, 46], [40, 46], [40, 0], [64, 0], [64, 26], [104, 26], [104, -40]])]
    out += [(1, [[x, y], [x, y - 10]]) for x, y in ((-66, 18), (-22, 48), (-22, 24), (27, 34), (27, 12), (84, 14))]
    return out + [(2, [[-104, -52], [104, -52]]), *_all([(1, [[-26, 0], [-26, 10], [-14, 12], [-6, 22], [10, 22], [18, 11], [28, 8], [28, 0], [-26, 0]])], dx=(-50, 40)[k % 2], dy=-76), (2, [[-104, -84], [104, -84]])]


def _street(k: int = 0) -> list:
    """The road ahead under its lamps, the car riding into it."""
    out = [(0, [[-104, -92], [-14, 20]]), (0, [[104, -92], [14, 20]]), (0, [[-104, 20], [104, 20]])] + [(1, [[0, a], [0, b]]) for a, b in (((-88, -56), (-38, -18), (-6, 6)) if not k % 2 else ((-70, -40), (-26, -8), (2, 12)))]
    for d in (0.42, 1.0):
        for s in (-1, 1):
            x = s * (30 + 66 * d)
            out += [(2, [[x, 20 - 70 * d], [x, 20 + 76 * d], [x - s * 26 * d, 20 + 80 * d]]), (1, _ray(x - s * 26 * d, 20 + 76 * d, 270, 0, 16 * d))]
    return out


def _reels(k: int = 0) -> list:
    """A tape, still running."""
    out = [(0, [[-98, -58], [-98, 58], [98, 58], [98, -58], [-98, -58]]), (0, [[-56, -58], [-46, -30], [46, -30], [56, -58]])]
    for x in (-44, 44):
        out += [(1, _arc(x, 14, 24, 24, 0, 360, 10)), *[(1, _ray(x, 14, d + 30 * (k % 2), 8, 24)) for d in (90, 210, 330)]]
    return out + [(2, _arc(-44, 14, 34, 34, 40, 320, 8)), (2, [[-18, -8], [18, -8]])]


PICTURES = {f.__name__[1:]: f for f in (_kid, _ride, _tower, _piggy, _coins, _notes, _chest, _bulb, _leads, _pylon, _lever, _head, _brolly, _duck, _knight, _lights, _globe, _alarm, _dog, _horn, _trio, _box_ring,
                                        _cloud, _case, _dial, _racer, _bell, _hanger, _hoop, _window, _rise, _parking, _bucket, _podium, _dresser, _hose, _plaster, _tape, _hare, _blush, _deck, _popcorn, _bow,
                                        _skate, _polaroid, _mic, _relay, _posy, _cake, _answer, _cage, _specs, _asks, _stall, _play, _orange, _playbook, _signs, _skyline, _street, _reels)}


def proof(path: str, tile: int = 190, cols: int = 12) -> str:
    """Every picture, steps 0 and 1 (and the rest of the ones that tell a story), with its point count."""
    from PIL import Image, ImageDraw
    tiles = [(n, k) for n in PICTURES for k in range({"kid": 6, "tower": 4, "ride": 4, "answer": 4, "brolly": 3, "lights": 3, "play": 3}.get(n, 2))]
    img = Image.new("RGB", (cols * tile, -(-len(tiles) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for i, (n, k) in enumerate(tiles):
        ox, oy = i % cols * tile, i // cols * (tile + 14)
        points = icons.render(PICTURES[n](k), ("white", "red", "yellow"), 290)
        for a, b in zip(points, points[1:]):
            if b[2]:
                d.line([(ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700) for p in (a, b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{n} {k}: {len(points)}", fill=(200, 200, 200))
    img.save(path)
    return path


# --- the type, and the three ways the title is printed ----------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def lettered(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, font: str = "") -> list[list[int]]:
    """A word, its letters taking the colours in turn: in Roman Duplex if the budget lets the double line live, else in the plain face."""
    font = font or "Roman Duplex" if font or m.cost(text, "Roman Duplex") * 0.75 <= budget else "Futural"
    glyphs = m.glyph_strokes(text, font, height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid, out, i = min(2 * width / (max(xs) - min(xs)), 1.6), (max(xs) + min(xs)) / 2, [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 3
    if k == 0:          # written across the rear window
        pane = [[[-334, -190], [-236, 190], [236, 190], [334, -190], [-334, -190]], [[-60, 190], [60, 190]]]
        return lettered("BACKSEAT", ("white",), 170, 236, room - 12, 0, -10) + _lines(pane, "blue"), {11: 118}, "BACKSEAT, across the rear window"
    if k == 1:          # the peak: every colour
        rays = [p for i, d in enumerate((40, 60, 80, 100, 120, 140)) for s in (1, -1) for p in _lines([_ray(0, 0, s * d, 200, 325)], SIX[(i + (s < 0)) % 6])]
        return lettered("FREESTYLE", SIX, 210, 322, room - 24) + rays, {11: 122}, "FREESTYLE, in every colour, rays above and below"
    plate = [[[-334, -170], [-334, 170], [334, 170], [334, -170], [-334, -170]], *[_arc(s * 300, 0, 10, 10, 0, 360, 5) for s in (-1, 1)]]
    a = lettered("BACKSEAT", ("white",), 110, 262, 72, 0, 78, "Futural")
    b = lettered("FREESTYLE", ("red",), 110, 262, 200, 0, -78, "Futural")
    return m.hard_fit(a + b, room - 19) + _lines(plate, "blue"), {11: 112}, "both words, on a number plate"


def eyelids(k: int) -> list[list[int]]:
    """Two long arcs of light, the width of the wall: 0 heavy, 1 nearly closed, 2 shut, and the lashes."""
    up, low = ((190, -130), (80, -90), (-70, -70))[k]
    out = _lines([_arc(0, 0, 334, abs(up), 180, 0 if up > 0 else 360, 12)], "white")
    if k < 2:
        out += _lines([_arc(0, 0, 334, abs(low), 180, 360, 12)], "blue") + _lines([_arc(0, 0, 70, 70, *((0, 360) if k == 0 else (195, 345)), 10)], "blue")
    if k == 2:
        out += _lines([[[334 * math.cos(math.radians(a)), -70 * math.sin(math.radians(a))], [350 * math.cos(math.radians(a)) * 0.95, -70 * math.sin(math.radians(a)) - 110]] for a in (30, 50, 70, 90, 110, 130, 150)], "blue")
    return out


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .75, 1.5, 2.5, 3.5, 4, 4.75, 5.5, 6.5, 7.5, 7.75)                      # beats into the two-bar loop, which starts on even bars
SNARES = (1, 3, 5, 7)
ROLL = (0, 1, 1.5, 2.375, 2.625, 2.875, 3, 3.25, 3.5)                              # the intro's own bar


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick, `snare(i)` on every snare."""
    start = (4 if int(n) % 2 else 0) + beat
    hits = sorted({(b - start) % 8 for b in (*KICKS, *SNARES) if (b - start) % 8 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [snare(i) if any(abs((h + start) % 8 - c) < 0.05 for c in SNARES) else kick(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


def street_lamps(a, b, k):
    """Street lamps going over the roof: arches running across, one after another."""
    return (lambda i: m.spec((m.ARCHES, m.ARCH, m.SINE)[(i + k) % 3], "arcs", color=a, hmove=(246, 236)[i % 2], size=(0, 60)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=246)


def headlights(a, b, k):
    """Headlights swinging in from behind: fans thrown from side to side."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=a, rotate=(232, 162)[i % 2], hmove=(0, 226)[i % 2], zoom=190)), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def suspension(a, b, k):
    """The suspension: the floor and the roof bouncing."""
    return (lambda i: m.spec((m.RAILS, m.BOX, m.RAILS)[(i + k) % 3], color=(a, b)[i % 2], vmove=(248, 240)[i % 2], size=(0, 60)[i % 2], rotate=(60, 4)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=246, zoom=200)


def wipers(a, b, k):
    """The wipers: one blade of light, left, right, left."""
    return (lambda i: m.spec((m.LINE, m.VEE, m.LINE)[(i + k) % 3], color=a, rotate=(48, 14)[i % 2], hmove=(236, 226)[i % 2], vmove=(0, 214)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=244, zoom=200)


def wheels(a, b, k):
    """Wheels spinning on the spot."""
    return (lambda i: m.spec((m.SAW_RING, m.IRIS, m.SWIRL)[(i + k) % 3], "arcs", color=a, rotate=(250, 170)[i % 2], hmove=(0, 222)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246)


def lane_lines(a, b, k):
    """The lines on the road, tearing past."""
    return (lambda i: m.spec((m.DASH, m.DIAG, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(250, 244)[i % 2], rotate=(64, 40, 24)[i % 3])), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def seat_belts(a, b, k):
    """Seat belts: two straps crossing, pulled tight."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.CROSS)[(i + k) % 3], color=(a, b)[i % 2], rotate=(20, 44, 8, 56)[i % 4], hmove=(244, 222)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=246)


def woofers(a, b, k):
    """The speakers in the back shelf: rings, a size a kick."""
    return (lambda i: m.spec((m.RING, m.DASH_RING, m.WAVY_RING)[(i + k) % 3], "arcs", color=a, size=(0, 110, 40, 160)[i % 4], rotate=224, hmove=(230, 0)[i % 2], vmove=(0, 230)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=250, zoom=200)


def hazards(a, b, k):
    """The hazard lights: both sides at once, on and off."""
    return (lambda i: m.spec((m.SIDES, m.BARS, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 2], size=(0, 80)[i % 2], hmove=(242, 230)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=240, zoom=205)


def underpass(a, b, k):
    """An underpass: square after square rushing at the windscreen."""
    return (lambda i: m.spec((m.OCTAGON, m.BOX, m.PENTAGON)[(i + k) % 3], color=(a, b)[i % 3 == 2], size=(150, 70, 0, 110)[i % 4], rotate=(236, 164)[i % 2], zoom=195)), lambda i: m.spec(m.STAR12, color=b, rotate=242)


def crown_points(a, b, k):
    """The points of a crown, spinning."""
    return (lambda i: m.spec((m.STAR5, m.STAR7, m.TREFOIL)[(i + k) % 3], color=a, rotate=(248, 168)[i % 2], hmove=(0, 218)[i % 2], zoom=185)), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=242, zoom=200)


LISTS = {f.__name__: f for f in (street_lamps, headlights, suspension, wipers, wheels, lane_lines, seat_belts, woofers, hazards, underpass, crown_points)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a hook never shrinks to a small drawing in the middle of the wall."""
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
        self.lines, self.missed, self.rainbow = table, [], False

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9'-]+", self.lines[i].text or "")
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, frame: str = "", size: float = 300, word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there and it has room to read."""
        said = self.said(line) if word else None
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.render(PICTURES[name](k), colors, size * 0.62, 0, 120, **how)
            spare = self.room(bar(n, beat)) - len(top)
            if not m.readable(said, "Futural", spare):
                said = None
        if said:
            low = lettered(said, colors[1:2] if not self.rainbow else SIX, 140, min(320, 66 * len(said)), min(90, spare), 0, -210)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"pic:{name}:{k}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.render(PICTURES[name](k), colors, size * (0.88 if frame == "rays" else 1), **how), frame, colors[1]), motion_ or {8: 172}, line, f"pic:{name}:{k}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, name: str, a: int, b: int, k: int = 0, beat: float = 0, beats: float = 2):
        """One of LISTS, on the drums."""
        kick, snare = LISTS[name](a, b, k)
        scenes = groove(kick, snare, n, beat, beats)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        points, motion_, how = the_title(k, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE: {how}", points, motion_, line, f"title:{k}", TITLE.upper())

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, line: int | None = None):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kicks and the snare."""
        scenes = struck((0, .375, .75, 1, 1.25, 1.5), specs, 2)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop", line=line)


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, B = m.WHITE, m.RED, m.BLUE


def _night(s: Score) -> None:
    """Bars 0-7, haze: the car at night. Street lamps, the title, a riser; headlights, and two eyelids that get heavier."""
    s.dark(-1.2, "dark")
    s.haze(0, 0.6, "light_sheet_sweep", ("blue",), "a street lamp goes over")
    s.haze(0, 2.4, "beam_sweep", ("white", "blue"), "and another, faster")
    kick, snare = street_lamps(B, W, 0)
    s.play(1, 0, struck(ROLL, [snare(i) if i in (1, 6, 7, 8) else kick(i) for i in range(len(ROLL))], 4), "Street lamps, on the intro's own roll and stabs", "list:street_lamps")
    s.title(2, 0.6, 0)
    s.rise(3, 0, 2.7, lambda i: m.spec((m.LINE, m.VEE, m.FAN5)[min(2, i // 2)], color=(B, W)[i % 2], rotate=(64 - 7 * i) % 65, zoom=205, hmove=(214, 0)[i % 2]), "RISER: a pair of headlights catching up")
    s.drop(4, [m.spec(m.WEDGES, color=W, rotate=238, zoom=200), m.spec(m.RING, "arcs", color=B, size=60, rotate=214), m.spec(m.FAN5, color=W, rotate=226), m.spec(m.STAR12, color=B, rotate=246), m.spec(m.RAILS, color=W, vmove=246), m.spec(m.X, color=B, rotate=240)], "DROP: the 808, and full beam")
    s.haze(4, 1.6, "searchlights", ("white", "blue"), "two headlights, feeling about")
    s.pic(4, 3.2, "Eyelids of light, heavy", eyelids(0), {11: 118}, 0, "lids")
    s.beams(5, "headlights", B, W, 0, 0.6)
    s.haze(5, 1.8, "fan_swing", ("blue", "white"), "a fan of light opens and shuts")
    s.pic(5, 3.2, "Eyelids of light, nearly closed", eyelids(1), {11: 122}, 1, "lids")
    s.haze(6, 0.6, "three_planes", ("blue", "white"), "three sheets tilting")
    s.haze(6, 1.9, "gateway", ("white", "blue"), "a doorway of light")
    s.pic(6, 3.2, "Eyelids of light, shut", eyelids(2), {11: 126}, 2, "lids")
    s.beams(7, "underpass", B, W, 0, 0.6)
    s.haze(7, 1.8, "triangle_corridor", ("blue", "white"), "down a corridor, into the dream")


def _toy(s: Score) -> None:
    """Bars 8-11: hook 1. White, red and a little yellow. The kid finds a crown; the tower is a toy on a key ring."""
    s.icon(8, 0.2, "kid", 0, ("white", "red", "blue"), "The kid, bored, on the back seat", 3, {11: 130})
    s.icon(8, 1.6, "piggy", 0, WISH, "A piggy bank, a coin going in", 3, {8: 165})
    s.icon(8, RHYME, "bulb", 0, WISH, "A light bulb", 3, {11: 200}, "corners")
    s.beams(9, "wipers", W, R, beat=0.4)
    s.icon(9, 1.75, "head", 0, WISH, "A head, a cog turning in it", 4, {11: 150})
    s.icon(9, RHYME, "brolly", 0, WISH, "An umbrella, and it pours", 4, {11: 200})
    s.beams(10, "suspension", R, W, beat=0.4)
    s.logo(10, 1.75, "knot_viewfinder", ("white", "red"), {8: 170})
    s.icon(10, RHYME, "tower", 0, WISH, "THE TOWER: a toy, on a key ring", 5, {11: 175})
    s.icon(11, 0.4, "globe", 0, WISH, "The world, on its stand", 6, {8: 175}, word=True)
    s.icon(11, 1.7, "kid", 1, ("white", "yellow", "red"), "The kid puts on the paper crown", 6, {11: 130})


def _window_seat(s: Score) -> None:
    """Bars 12-19: verse 1. White, red and blue: what goes past the window."""
    s.drop(12, [m.spec(m.STAR12, color=W, rotate=242), m.spec(m.X, color=R, rotate=224, zoom=200), m.spec(m.SUN, "arcs", color=W, rotate=236), m.spec(m.WEDGES, color=B, rotate=246), m.spec(m.RAILS, color=W, vmove=248), m.spec(m.STAR8, color=R, rotate=248)], "DROP: the window comes down")
    s.icon(12, 2.8, "kid", 2, ("white", "red", "blue"), "Both arms up", 7, {11: 165}, word=True)
    s.beams(13, "headlights", W, B, 1, beat=0.4)
    s.icon(13, 1.55, "cloud", 0, DAY, "The kid on a cloud", 8, {11: 185})
    s.icon(13, 2.7, "case", 1, DAY, "A suitcase, crossed out", 8, {8: 186}, "posts")
    s.icon(14, 0.3, "dial", 1, DAY, "The needle goes right round", 9, {11: 165})
    s.icon(14, 2.2, "racer", 0, DAY, "A sports car, flat out", 9, {11: 220})
    s.beams(15, "lane_lines", W, R)
    s.icon(15, 1.35, "bell", 1, DAY, "The bell on a hotel desk", 10, {11: 200})
    s.icon(15, 2.65, "hanger", 1, DAY, "Do not disturb: a moon on the door handle", 10, {11: 210})
    s.icon(16, 0.2, "hoop", 0, DAY, "A shot goes up", 11, {11: 175})
    s.icon(16, 1.5, "hoop", 1, DAY, "Straight in", 11, {11: 215})
    s.beams(16, "wheels", R, W, 0, 2.9)
    s.icon(17, 0.4, "window", 0, DAY, "A church window", 12, {11: 200})
    s.icon(17, 1.7, "rise", 0, DAY, "On a cushion, on both knees", 12, {8: 168})
    s.icon(17, 3, "rise", 1, DAY, "And up", 12, {8: 193}, "corners")
    s.beams(18, "seat_belts", W, R, beat=0.4)
    s.icon(18, 1.55, "parking", 0, DAY, "Pulling in", 13, {11: 130})
    s.icon(18, 2.7, "bucket", 1, ("white", "red", "yellow"), "A bucket of chicken", 13, {11: 200}, "posts")
    s.beams(19, "crown_points", R, W, beat=0.1)
    s.icon(19, 1.35, "podium", 0, ("white", "red", "blue"), "Top of the podium", 14, {11: 130})
    s.icon(19, 2.65, "kid", 5, ("white", "red", "blue"), "The kid raps into the buckle", 14, {11: 205})


def _sunroof(s: Score) -> None:
    """Bars 20-27: hook 2. Blood orange; the car starts to bounce, the tower comes up through the roof."""
    s.beams(20, "woofers", R, W, beat=0.4)
    s.icon(20, 1.75, "coins", 0, HOT, "Coins, stacked up", 15, {11: 200}, size=290)
    s.icon(20, RHYME, "leads", 0, ("white", "red", "yellow"), "Jump leads, a spark between them", 15, {11: 210})
    s.beams(21, "wipers", R, W, 1, beat=0.4)
    s.icon(21, 1.75, "knight", 0, HOT, "The knight, on its square", 16, {8: 186})
    s.icon(21, RHYME, "duck", 0, ("yellow", "red", "white"), "A bath duck under the shower", 16, {11: 200})
    s.icon(22, 0.2, "ride", 1, ("white", "red", "yellow"), "The car from behind: up on the left", 17, {11: 175})
    s.logo(22, 1.6, "knot_hexagon", ("white", "red"), {8: 190})
    s.icon(22, RHYME, "tower", 1, ("red", "white", "yellow"), "THE TOWER: up through the sunroof", 17, {11: 190})
    s.builtin(23.1)
    s.icon(23, RHYME, "alarm", 0, HOT, "The clock, three days to go", 18, {11: 180}, word=True)
    s.icon(24, 0.4, "horn", 0, HOT, "A shout", 19, {11: 210})
    s.icon(24, 1.8, "dog", 0, ("white", "red", "yellow"), "The nodding dog agrees", 19, {11: 175})
    s.icon(24, 3.1, "horn", 1, HOT, "A louder one", 19, {11: 230})
    s.icon(25, 0.4, "dog", 1, ("white", "red", "yellow"), "The dog nods", 20, {11: 185})
    s.icon(25, 1.7, "box_ring", 1, ("red", "white", "yellow"), "A ring in its box", 20, {8: 186})
    s.icon(25, RHYME, "trio", 0, ("yellow", "red", "white"), "A ring, a heart, a mask", 20, {11: 210})
    s.icon(26, 0.2, "ride", 2, ("white", "red", "yellow"), "The car, up on the right", 21, {11: 185})
    s.icon(26, 1.5, "notes", 1, HOT, "Banknotes, and two fly off", 21, {11: 205})
    s.icon(26, RHYME, "pylon", 0, ("white", "red", "yellow"), "A pylon, a bolt on either side", 21, {8: 190})
    s.icon(27, 0.3, "head", 1, HOT, "A storm in a head", 22, {11: 195})
    s.icon(27, 1.7, "ride", 3, ("white", "red", "yellow"), "The car jumps", 22, {11: 210})


def _shelf(s: Score) -> None:
    """Bars 28-35: verse 2. Yellow, white and red: the junk on the back shelf comes alive."""
    s.drop(28, [m.spec(m.STAR8, color=W, rotate=240), m.spec(m.RING, "arcs", color=R, size=80, hmove=230), m.spec(m.STAR5, color=W, rotate=230, zoom=200), m.spec(m.SAW_RING, "arcs", color=R, rotate=248), m.spec(m.HOURGLASS, color=W, rotate=232), m.spec(m.STAR12, color=R, rotate=250)], "DROP: the back shelf wakes up")
    s.icon(28, 3, "dresser", 1, ("white", "red", "yellow"), "And more of them", 23, {11: 210})
    s.beams(29, "lane_lines", R, W, 1, beat=0.4)
    s.icon(29, 1.55, "hose", 0, ("red", "yellow", "white"), "Somebody puts it out", 24, {11: 205})
    s.icon(29, 2.7, "plaster", 1, SHELF, "A foot in plaster, and a pair of crutches", 24, {11: 190})
    s.icon(30, 0.4, "tape", 0, SHELF, "A tape measure", 25, {11: 165})
    s.beams(30, "seat_belts", R, W, 1, 1.75, 1.25)
    s.icon(30, 3, "tape", 1, SHELF, "It runs out of tape", 25, {11: 230})
    s.beams(31, "wheels", R, W, 1, beat=0.4)
    s.icon(31, 1.55, "hare", 0, ("white", "red", "yellow"), "A hare, flat out", 26, {11: 220})
    s.icon(31, 2.7, "blush", 1, ("yellow", "red", "white"), "A face with burning cheeks", 26, {8: 180})
    s.beams(32, "woofers", W, R, 1, beat=0.1)
    s.icon(32, 1.35, "deck", 0, ("white", "red", "yellow"), "A record going round", 27, {11: 155})
    s.icon(32, 2.65, "deck", 1, ("yellow", "red", "white"), "Round again", 27, {8: 186})
    s.beams(33, "hazards", R, W)
    s.icon(33, 1.35, "popcorn", 0, ("white", "red", "yellow"), "Popcorn, popping", 28, {11: 225})
    s.icon(33, 2.65, "bow", 1, ("white", "red", "yellow"), "Dressed up: a bow tie", 28, {8: 188}, "posts")
    s.beams(34, "crown_points", W, R, 1)
    s.icon(34, 1.35, "skate", 0, ("white", "red", "yellow"), "A roller skate", 29, {11: 215})
    s.icon(34, 2.65, "polaroid", 1, ("white", "red", "yellow"), "An instant photo: the kid strikes a pose", 29, {8: 186})
    s.icon(35, 0.4, "mic", 0, SHELF, "A gold microphone", 30, {11: 130}, word=True)
    s.icon(35, 1.7, "kid", 5, ("white", "yellow", "red"), "The kid, louder", 30, {11: 180})


def _full_size(s: Score) -> None:
    """Bars 36-43: hook 3, the choir behind it. Red, white and yellow; the tower full size, the traffic light changing."""
    s.drop(36, [m.spec(m.STAR12, color=R, rotate=246), m.spec(m.WEDGES, color=W, rotate=230, zoom=205), m.spec(m.RING, "arcs", color=R, size=40, rotate=230), m.spec(m.STAR7, color=W, rotate=248), m.spec(m.BOX, color=R, rotate=236, zoom=200), m.spec(m.SUN, "arcs", color=W, rotate=250)], "DROP: the choir comes in")
    s.icon(36, RHYME, "lever", 1, ("white", "red", "yellow"), "The big switch, thrown", 31, {8: 196})
    s.beams(37, "underpass", R, W, 1, beat=0.4)
    s.icon(37, 1.75, "knight", 1, HOT, "The knight jumps", 32, {11: 230})
    s.icon(37, RHYME, "brolly", 1, ("white", "red", "yellow"), "The umbrella blows inside out", 32, {11: 250})
    s.icon(38, 0.2, "ride", 2, ("white", "red", "yellow"), "The car, up on the right", 33, {11: 210})
    s.logo(38, 1.6, "knot_halo", ("white", "red"), {6: 210})
    s.icon(38, RHYME, "tower", 2, ("white", "red", "yellow"), "THE TOWER: full size, the car at its foot", 33, {11: 205}, size=325)
    s.beams(39, "woofers", R, W, 2, beat=0.4, beats=2.6)
    s.icon(39, RHYME, "alarm", 1, HOT, "The clock goes off", 34, {11: 250})
    s.icon(40, 0.4, "horn", 0, ("white", "red", "yellow"), "The shout again", 35, {8: 192}, "posts")
    s.icon(40, 1.8, "dog", 0, HOT, "The dog, chin up", 35, {11: 210})
    s.icon(40, 3.1, "dog", 1, HOT, "And down", 35, {11: 230})
    s.beams(41, "hazards", R, W, 1, 0.5, 2.5)
    s.icon(41, RHYME, "trio", 1, ("white", "red", "yellow"), "The ring, the heart and the mask jump", 36, {11: 240})
    s.beams(42, "suspension", R, W, 1, beat=0.4)
    s.icon(42, 1.75, "piggy", 1, ("red", "white", "yellow"), "The piggy bank has grown wings", 37, {11: 235})
    s.icon(42, RHYME, "kid", 3, ("white", "red", "yellow"), "The kid shows some muscle", 37, {11: 215})
    s.icon(43, 0.4, "lights", 0, ("white", "red", "yellow"), "A traffic light, the top lamp", 38, {11: 185})
    s.icon(43, 1.7, "lights", 2, ("white", "yellow", "red"), "The bottom lamp: off we go", 38, {11: 245})


def _streets(s: Score) -> None:
    """Bars 44-55: verse 3. White, red and blue; three shouts are answered no, the fourth yes; the band stops for them."""
    s.drop(44, [m.spec(m.X, color=W, rotate=244), m.spec(m.SHARDS, color=B, rotate=236), m.spec(m.STAR8, color=W, rotate=250), m.spec(m.STAR12, color=R, rotate=244), m.spec(m.DIAG, color=W, hmove=250), m.spec(m.WEDGES, color=B, rotate=246)], "DROP: out into the streets", 39)
    s.icon(44, 2.9, "relay", 0, DAY, "A relay, the baton passed", 40, {11: 240})
    s.beams(45, "lane_lines", W, B, 2, beat=0.3)
    s.icon(45, 1.75, "posy", 1, ("white", "red", "blue"), "It was a bouquet", 41, {8: 186})
    s.icon(45, 3, "cake", 1, ("white", "red", "red"), "A wedding cake", 42, {11: 200})
    s.icon(46, 0.2, "answer", 0, ("white", "red", "blue"), "No: no entry", 43, {8: 206}, size=320)
    s.icon(46, 2.2, "answer", 1, ("white", "red", "blue"), "No: a cross", 43, {6: 210}, size=320)
    s.icon(47, 0.2, "answer", 2, ("white", "red", "blue"), "No: the barrier comes down", 43, {11: 245}, size=320)
    s.icon(47, 2.2, "answer", 3, ("white", "blue", "red"), "Yes: the barrier goes up", 43, {11: 250}, size=320)
    s.beams(48, "headlights", W, R, 2)
    s.icon(48, 1.35, "cage", 1, DAY, "The bird is out of its cage", 44, {11: 240})
    s.icon(48, 2.65, "specs", 1, ("white", "blue", "red"), "Dark glasses, and a heart that sees", 44, {11: 225})
    s.beams(49, "wipers", B, W, 2)
    s.icon(49, 1.35, "asks", 0, ("white", "red", "blue"), "Question marks", 45, {11: 245})
    s.icon(49, 2.65, "stall", 0, ("white", "red", "blue"), "A market stall, right on time", 45, {11: 210})
    s.icon(50, 0.2, "play", 0, ("white", "red", "blue"), "A ball", 46, {6: 205}, word=True)
    s.icon(50, 2.2, "play", 1, ("white", "red", "blue"), "A game pad", 46, {11: 205}, word=True)
    s.icon(51, 0.2, "play", 2, ("white", "red", "blue"), "A swing", 46, {11: 200}, word=True)
    s.icon(51, 1.7, "hoop", 1, ("white", "red", "blue"), "Another one straight in", 46, {11: 195})
    s.drop(52, [m.spec(m.SUN, "arcs", color=R, rotate=248), m.spec(m.STAR8, color=W, rotate=240), m.spec(m.IRIS, "arcs", color=R, rotate=250), m.spec(m.STAR12, color=B, rotate=246), m.spec(m.SWIRL, "arcs", color=R, rotate=244), m.spec(m.CROSS, color=W, rotate=250)], "DROP: the 808 again, cut like an orange")
    s.icon(52, 2.7, "orange", 0, ("red", "yellow", "white"), "Half a blood orange", 47, {6: 215}, size=325)
    s.beams(53, "seat_belts", B, W, 2, beat=0.4)
    s.icon(53, 1.55, "signs", 0, ("white", "red", "blue"), "Four ways to go", 48, {8: 198})
    s.icon(53, 2.7, "playbook", 0, ("white", "red", "blue"), "The coach's board, a way through", 48, {11: 225})
    s.builtin(54)
    s.icon(54, 2.65, "skyline", 0, ("white", "red", "blue"), "The city, the car driving in", 49, {11: 160}, size=320, word=True)
    s.icon(55, 0.4, "street", 0, ("white", "red", "blue"), "The road, under its lamps", 50, {11: 170}, size=320)
    s.icon(55, 1.7, "ride", 3, ("white", "red", "blue"), "The car leaves the road", 50, {11: 195})


def _rainbow(s: Score) -> None:
    """Bars 56-63: the peak and the only rainbow. Every wish at once, and the tower wears the crown."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(56, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[1], rotate=236), m.spec(m.WEDGES, color=six[2], rotate=216, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250), m.spec(m.STAR7, color=six[4], rotate=240), m.spec(m.SAW_RING, "arcs", color=six[5], rotate=250)], "DROP: every colour at once")
    s.icon(56, RHYME, "pylon", 1, SIX, "The pylon, every wire its own colour", 51, {8: 208})
    s.beams(57, "crown_points", W, W, 2, beat=0.4, beats=2.6)
    s.icon(57, RHYME, "duck", 1, SIX, "The duck rides the flood", 52, {11: 250})
    s.icon(58, 0.2, "ride", 3, SIX, "The car is off the ground", 53, {11: 245})
    s.logo(58, 1.6, "knot_rainbow", SIX[:2], {6: 220})
    s.icon(58, RHYME, "tower", 3, SIX, "THE TOWER: it wears the crown", 53, {11: 235}, size=335)
    s.beams(59, "underpass", W, W, 2, beat=0.4)
    s.icon(59, 1.75, "globe", 1, SIX, "Round the world again", 54, {6: 200})
    s.icon(59, RHYME, "alarm", 1, SIX, "The clock, ringing in every colour", 54, {11: 250})
    s.beams(60, "wheels", W, W, 2, beat=0.4)
    s.title(60, 2.2, 1, 55)
    s.beams(61, "woofers", W, W, 0)
    s.pic(61, 1.4, "Haze: a sun of beams, every colour", m.radial(18, SIX, inner=40, outer=330), {6: 245}, 56, "haze:sun")
    s.icon(61, RHYME, "trio", 1, SIX, "The ring, the heart, the mask", 56, {11: 250}, "corners")
    s.beams(62, "headlights", W, W, 3, beat=0.4, beats=2.6)
    s.icon(62, RHYME, "chest", 1, SIX, "The chest again, overflowing", 57, {8: 205}, "rays")
    s.beams(63, "suspension", W, W, 2, beat=0.4, beats=2.6)
    s.icon(63, 2.8, "brolly", 2, SIX, "The umbrella carries the kid away", 58, {11: 240})


def _home(s: Score) -> None:
    """Bars 64-67: the loop alone. Blue and white; the tape, the credits, and the kid asleep."""
    s.rainbow = False
    s.haze(64, 0.3, "ceiling_and_floor", ("blue", "white"), "the road goes quiet, two long sheets")
    s.icon(64, 1.6, "reels", 0, ("white", "red", "blue"), "The tape keeps running", 59, {11: 130})
    first, last = ARTIST.upper().split()
    at = min(112, s.room(bar(64, 3.4)))
    names = m.hard_fit(lettered(first, ("white",), 130, 300, 10 ** 6 if at > 150 else 74, 0, 100) + lettered(last, ("red",), 130, 230, 38, 0, -100), at - 4)
    s.pic(64, 3.4, f"Credit: {ARTIST.upper()}", names + m.sheets((-250,), "blue"), {11: 112}, 60, "credit", ARTIST.upper())
    s.icon(65, 2.65, "ride", 0, ("white", "red", "blue"), "Parked", 61, {11: 120})
    s.title(66, 1.4, 2)
    s.icon(67, 0.2, "kid", 4, ("white", "red", "blue"), "The kid, asleep, crown over one eye", 62, {11: 118})
    s.dark(bar(END), "dark: the chord has rung out")


PARTS = (_night, _toy, _window_seat, _sunroof, _shelf, _full_size, _streets, _rainbow, _home)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 10) -> str:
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
    elif "--proof" in sys.argv:
        print(proof(sys.argv[sys.argv.index("--proof") + 1]))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
