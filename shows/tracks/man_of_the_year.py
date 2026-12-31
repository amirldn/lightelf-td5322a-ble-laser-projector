"""Man Of The Year, ScHoolboy Q: a magazine prints its cover, and the cover star is a bucket hat on legs.

    .venv/bin/python -m shows.tracks.man_of_the_year             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.man_of_the_year --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.man_of_the_year --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.man_of_the_year --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/man-of-the-year.mp3, 216.594 s decoded, the row's own length)
  Tempo    Combs over the kick, the clap and the hats each fit 112.00 BPM. The clap falls once a bar, on beat 2 (counting from 0), so it
           feels like half that; the bar here is four beats of 112.
  Bar one  0.210 s, so bar n starts at 0.210 + 2.1429 n. The low end jumps within 3 ms of that line at bars 4, 20, 32, 40, 52, 60, 72, 80
           and 92, and the last note is cut off at bar 100 (214.5 s).
  Form     Every one of those nine bars is a drop. At 4, 32, 52, 72 and 92 the drums come back; at 20, 40, 60 and 80 a second, bigger bass
           joins. No drums at all in bars 0-3, 28-31, 48-51, 68-71 and 88-91. Bars 40-51 are repeated sample for sample as 80-91.
  Drums    A two-bar loop. Kicks on 0, 1, 1.25, 3.5, then 4.25 and 5; clap on 2 and 6; hats run 1, 1.25, 1.5. That is LOOP, and the lists here
           change on those hits. In bars 23 and 67 the whole track is chopped into eighths with silence between: CHOPS.
  Voice    Bars 92-99 are the bare loop, and it subtracts from the verses and choruses to the sample, which leaves the voice alone. In a turn
           of the chorus (four bars) the words that matter start on: first line 0:2, second 1:2, third 2:0, title 2:2 with its last word on 2:3,
           title again 3:1 with its last word on 3:2, and the shout that ends it is the next bar line. The page's own timings are
           4 bars late from the first verse on: they belong to an edit with one more turn at the start (six lines this file has not got).
           In bars 3, 31 and 71 a voice stammers on 1.5, 2, 2.5, 3 and 3.5: STAMMER, a flashbulb on each until the dark.
           In the breaks a shout repeats: 48 on every beat, 50 on every half beat.
           Not certain: any word inside a rapped line (a quarter to half a beat); rhymes were read off the vowels.

  bars     what is heard                      what is seen
  0-3      a pad, then the stammer            white: a blank page with its crop marks, a hat on a stand, a camera; three flashes; dark
  4-11     chorus, twice                      DROP. Red and white: dancers, open palms, a mirror ball; the title; 2014, 2016 on a date stamp
  12-19    verse 1, the light loop            PALM GREEN and white: palms, sun, a window, a car with its roof down, a kiss, a peace sign, a burger,
                                              a limousine, a stereo, an empty plate
  20-27    verse 1, the big bass              DROP. Green and red: the hat is crowned; a lounger, a hound, a gown, jewels, a skyline, a compass
  28-31    break                              white: the scanner; the hat bounces on the shout; flashes
  32-43    chorus, three times                DROP, and DROP at 40: 2018, 2020, 2022; heels, a handbag, shades; balloons, a sign
  44-51    the shout over the bass, then bare HAZE ONLY: a beam calls, another answers; a sheet of light for every shout, on beats and then on halves
  52-59    verse 2, the light loop            DROP. White and red, the print room: a street lamp, a corner, a bird, a pitch, a film reel, the press,
                                              a house, a speech bubble, a calendar, a broken piggy bank
  60-67    verse 2, the big bass              DROP. Red and green: fast forward, a cat, the moon, hands, jumping, a gown, a pogo stick, a speaker,
                                              the picture library
  68-71    break                              a calendar turning its pages (built-in); the hat; flashes
  72-79    chorus, twice                      DROP: 2024, 2026
  80-87    chorus and shout, the loudest      PEAK, THE ONLY RAINBOW: 2027, and the finished cover
  88-91    break                              white again, beams coming down, flashes
  92-99    the loop alone                     DROP. The carpet: the credit, a palm beach (built-in), the title, the hat says goodnight

THE LEAD is the hat: on its stand, photographed, crowned at 20, jumping whenever the shout comes, on the cover at the peak, lifting its hat goodnight at 99.
THE MOTIF is the date stamp: every turn of the chorus ends on the word that it prints, two years later each time, 2014 (the song) to 2027.
A LINE THAT KEEPS COMING BACK: `the_title(k)` sets the title nine ways, one for each turn and one for the credits.
COLOUR: red and white is the chorus, palm green is the first verse, white is paper and flash. Three at most, but for PEAK to CALM.
TYPE: Times Roman, in a light cut drawn here (SERIF) because the full one needs 227 points for the title. Its frames only ever bend.
Lines about sex, drugs or fighting get flashes, a limousine, a plate, the A-Knot; never the words. No size pulse anywhere.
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

TITLE = "Man Of The Year"
ARTIST = "ScHoolboy Q"
AUDIO = "music/man-of-the-year.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "man-of-the-year-lyrics.txt"
DURATION = 216.594

BPM = 112.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.210
END = 100                                     # the loop is cut off on this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.63                               # this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "the blank page"), (4, "chorus: 2014"), (12, "verse 1: palms"), (20, "verse 1: big bass"), (28, "break"), (32, "chorus: 2018"),
            (40, "chorus: big bass"), (44, "haze: the shout"), (52, "verse 2: print room"), (60, "verse 2: big bass"), (68, "break"), (72, "chorus: 2024"),
            (80, "chorus: RAINBOW"), (84, "the cover: RAINBOW"), (88, "break"), (92, "the carpet"))
DROPS = (4, 20, 32, 40, 52, 60, 72, 80, 92)
PEAK, CALM = 80, 88                           # the rainbow starts on one of these bar lines and is over by the other
TURNS = (4, 8, 32, 36, 40, 72, 76, 80)        # each turn of the chorus, four bars
YEARS = ("2014", "2016", "2018", "2020", "2022", "2024", "2026", "2027")
_seeded = random.Random("man-of-the-year")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {68.25: ("prog:animation_a:12", 6), 95.25: ("prog:animation_a:35", 7)}      # bar: (a calendar's pages / a palm beach, how many beats)
MAKER = "SCHOOLBOY Q"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

PRESS, PALM, PAPER, INK = ("red", "white", "green"), ("green", "white", "red"), ("white", "red", "green"), ("white", "green", "red")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  chorus: big bass' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

def _turn(n: int) -> tuple:
    """The six lines of one turn of the chorus."""
    return (n, 1.0), (n + 1, 0.0), (n + 1, 2.7), (n + 2, 0.9), (n + 2, 3.9), (n + 3, 2.5)


NOT_HERE = (None,) * 6                        # the page's extra turn, which this file has not got
ONSETS = ((3, 1.5), *_turn(4), *_turn(8), *NOT_HERE,
          (12, 1.0), (13, 2.0), (13, 3.7), (14, 1.5), (14, 3.8), (15, 2.9), (16, 1.5), (16, 3.6), (17, 2.3), (18, 1.0), (18, 3.5), (19, 2.4),
          (20, 0.5), (21, 0.2), (21, 2.8), (22, 1.3), (23, 0.0), (23, 3.3), (24, 1.2), (24, 3.8), (25, 3.0), (26, 1.7), (27, 0.0), (27, 3.0),
          (28, 3.0), (29, 2.5), (30, 0.0), *_turn(32), *_turn(36), *_turn(40),
          (44, 3.0), (45, 2.5), (46, 0.0), (46, 3.0), (47, 2.5), (48, 0.0), (48, 3.0), (49, 2.5), (50, 0.0),
          (52, 1.0), (53, 0.2), (53, 2.3), (54, 0.9), (55, 0.0), (55, 2.3), (56, 1.1), (56, 3.5), (57, 2.3), (58, 0.9), (58, 3.6), (59, 2.2),
          (60, 0.7), (60, 3.6), (61, 2.5), (62, 1.1), (63, 0.1), (64, 1.5), (64, 3.0), (65, 3.0), (66, 0.9), (67, 0.0), (67, 3.0),
          (68, 3.0), (69, 2.5), (70, 0.0), *_turn(72), *_turn(76), *_turn(80))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {24: (0, "c2e10c20bf46"), 75: (-1, "7a5179eecc0f"), 80: (-1, "98c1eb4ee934"), 82: (-1, "a7937b64b8ca")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(at[0] + at[1] / 4 if at else -1, 4, "line", ("song", 0), role=f"line {i}") for i, at in enumerate(ONSETS)]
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
    """Which bar, beat and time each line is sung at. The words themselves are never printed; a star marks a line that lends one."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in WORDS else ''}" if s.bar >= 0 else
            f"  {s.role:8} not in this file" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _crown(y: float = 0, s: float = 1.0, x: float = 0) -> list:
    return [[x + s * a, y + s * b] for a, b in ((-40, 0), (-50, 44), (-24, 20), (0, 56), (24, 20), (50, 44), (40, 0), (-40, 0))]


def _bucket(y: float = 0) -> list:
    """The hat itself: brim, crown, band."""
    return [(0, [[-40, y + 14], [-76, y - 16], [76, y - 16], [40, y + 14], [30, y + 62], [16, y + 72], [-16, y + 72], [-30, y + 62], [-40, y + 14], [40, y + 14]]), (1, [[-36, y + 30], [36, y + 30]])]


def _hat(k: int = 0) -> list:
    """The bucket hat on legs: 0 waving, 1 crouching, 2 jumping, 3 crowned, 4 lifting its hat, 5 walking, 6 on a hat stand, nobody under it."""
    k %= 7
    if k == 6:
        return _bucket(20) + [(2, [[0, 4], [0, -84]]), (2, [[-34, -94], [0, -78], [34, -94]]), (2, _arc(0, 4, 30, 14, 180, 360, 4))]
    y = (8, -22, 24, -8, -14, 8)[k]
    face = [(1, [[-46, y - 16], [-40, y - 48], [-16, y - 62], [16, y - 62], [40, y - 48], [46, y - 16]]), *[(1, [[s * 16, y - 26], [s * 16, y - 36]]) for s in (-1, 1)], (1, [[-14, y - 46], [0, y - 52], [14, y - 46]])]
    b = y - 60
    legs = {0: ([[-14, b], [-14, -92], [-32, -92]], [[14, b], [14, -92], [32, -92]]), 1: ([[-14, b], [-38, b + 6], [-26, -96], [-44, -96]], [[14, b], [38, b + 6], [26, -96], [44, -96]]),
            2: ([[-14, b], [-40, b - 16], [-58, b - 4]], [[14, b], [40, b - 16], [58, b - 4]]), 3: ([[-14, b], [-14, -94], [-32, -94]], [[14, b], [14, -94], [32, -94]]),
            4: ([[-14, b], [-14, -96], [-32, -96]], [[14, b], [14, -96], [32, -96]]), 5: ([[-10, b], [-34, -84], [-48, -74]], [[10, b], [30, -78], [22, -94], [42, -94]])}[k]
    arms = {0: ([[-44, y - 34], [-70, y - 56]], [[44, y - 34], [74, y - 22], [88, y + 14]]), 1: ([[-44, y - 34], [-74, y - 50]], [[44, y - 34], [74, y - 50]]),
            2: ([[-44, y - 30], [-84, y - 2], [-92, y + 34]], [[44, y - 30], [84, y - 2], [92, y + 34]]), 3: ([[-44, y - 34], [-68, y - 50], [-50, y - 66]], [[44, y - 34], [68, y - 50], [50, y - 66]]),
            4: ([[-44, y - 34], [-70, y - 54]], [[44, y - 34], [80, y - 6], [78, y + 46]]), 5: ([[-44, y - 34], [-66, y - 58]], [[44, y - 34], [70, y - 44]])}[k]
    hat = _all(_bucket(0), turn=-18, dx=26, dy=y + 48) if k == 4 else _bucket(y)
    out = hat + face + [(2, s) for s in legs + arms]
    if k == 4:
        out += [(1, _arc(0, y - 16, 46, 26, 180, 0, 5))]
    if k == 3:
        out += [(2, _crown(y + 76, 0.62))]
    if k == 2:
        out += [(1, [[x, -78], [x, -98]]) for x in (-30, 0, 30)]
    return out


def _dancer(x: float, y: float, s: float, up: int) -> list:
    """One dancer in a flared dress, both arms up to one side."""
    body = [(1, _arc(0, 66, 13, 14, 0, 360, 6)), (0, [[0, 52], [-12, 20], [-36, -30], [36, -30], [12, 20], [0, 52]]), (1, [[-62 * up, 72], [-30 * up, 40], [0, 44], [34 * up, 62], [50 * up, 92]]),
            (1, [[-10, -30], [-14 - 6 * up, -92]]), (1, [[10, -30], [18 - 8 * up, -62], [26, -90]])]
    return _all(body, scale=s, dx=x, dy=y)


def _dancers(k: int = 0) -> list:
    """Three dancers, the middle one in front; they swap arms on the second step."""
    u = 1 if k % 2 == 0 else -1
    return _dancer(0, 4, 0.92, u) + _dancer(-68, -16, 0.62, -u) + _dancer(68, -16, 0.62, -u)


def _heel(k: int = 0) -> list:
    """A high-heeled shoe, and then the pair."""
    shoe = [(0, [[-84, -56], [-40, -58], [0, -30], [40, 18], [52, 52], [82, 40], [84, 10], [74, -60], [64, -60], [58, -14], [30, -40], [-6, -62], [-40, -70], [-84, -68], [-84, -56]]), (1, [[-84, -56], [-66, -34], [-34, -38], [0, -4], [40, 34]]), (1, [[52, 52], [40, 66], [60, 82], [92, 66], [82, 40]])]
    if k % 2:
        return _all(shoe, scale=0.72, dx=-26, dy=26) + _all(shoe, scale=0.72, dx=26, dy=-26)
    return shoe + [(2, icons._spark(20, -40, 40))]


def _handbag(k: int = 0) -> list:
    """A handbag, its catch glinting."""
    r = (18, 30)[k % 2]
    return [(0, [[-80, -80], [-62, 18], [62, 18], [80, -80], [-80, -80]]), (1, [[-34, 18], [-30, 66], [-12, 86], [12, 86], [30, 66], [34, 18]]), (0, [[-62, 18], [-20, -28], [20, -28], [62, 18]]), (2, icons._spark(r, 0, -28)), (1, [[-74, -62], [74, -62]])]


def _shades(k: int = 0) -> list:
    """Big sunglasses, earrings and lips: a cover face with nobody in particular behind it."""
    a = (0, 10)[k % 2]
    out = []
    for s in (-1, 1):
        out += [(0, [[s * 8, 52], [s * 14, 14], [s * 44, 2], [s * 74, 16], [s * 82, 58], [s * 8, 52]]), (2, [[s * 26, 40], [s * 40, 18]]), (0, [[s * 82, 58], [s * 100, 64]]), (2, _arc(s * 92, -20, 12, 20, 90, 450, 7))]
    return out + [(1, [[-34, -56], [-12, -40], [0, -46], [12, -40], [34, -56], [14, -76 - a], [-14, -76 - a], [-34, -56]]), (1, [[-34, -56], [0, -54 - a / 2], [34, -56]]), (0, [[-8, 52], [8, 52]])]


def _open_hand(x: float, y: float, s: float, turn: float, left: bool = False) -> list:
    """An open palm, five fingers spread, and its wrist."""
    out = [[-20, -96], [-22, -44], [-66, -4], [-56, 10], [-28, -8], [-40, 60], [-25, 64], [-14, 12], [-10, 84], [6, 84], [6, 12], [22, 74], [36, 68], [22, 8], [44, 42], [56, 32], [30, -36], [22, -52], [20, -96]]
    return icons._move([[-a if left else a, b] for a, b in out], dx=x, dy=y, scale=s, turn=turn)


def _palms_up(k: int = 0) -> list:
    """Raised palms, fingers spread: 0 two, 1 two swaying the other way, 2 three with confetti, 3 two with sound between them."""
    k %= 4
    if k == 2:
        return [(0, _open_hand(-66, -22, 0.62, 10)), (1, _open_hand(0, 18, 0.7, 0, True)), (0, _open_hand(66, -22, 0.62, -10, True)), *[(2, [[x, y], [x + 8, y + 12]]) for x, y in ((-92, 78), (-34, 90), (28, 88), (86, 76))]]
    t = (14, -10, 0, 4)[k]
    out = [(0, _open_hand(-50, -2, 0.92, t)), (1, _open_hand(50, -2, 0.92, t if k < 2 else -t, True))]
    return out + ([(2, _arc(0, -76, r, r * 0.6, 40, 140, 4)) for r in (24, 42)] if k == 3 else [(2, [[s * 98, 40], [s * 92, 66]]) for s in (-1, 1)])


def _mirrorball(k: int = 0) -> list:
    """A mirror ball on its cord, its panels a notch round on the second step."""
    d = (0, 9)[k % 2]
    out = [(2, [[0, 100], [0, 62]]), (0, _arc(0, 0, 62, 62, 90, 450, 14)), *[(0, _arc(0, y, w, 7, 180, 360, 4)) for y, w in ((32, 54), (2, 62), (-28, 55))], *[(0, [[x + d, 58 - abs(x) * 0.3], [x * 1.7 + d * 1.6, 0], [x + d, -58 + abs(x) * 0.3]]) for x in (-24, 0, 20)]]
    return out + [(1, _ray(0, 0, a + d, 72, 98)) for a in (20, 65, 115, 160, 200, 245, 295, 340)]


def _popper(k: int = 0) -> list:
    """A party popper going off: streamers, then more of them."""
    cone = [(0, [[-92, -92], [-46, -4], [2, -52], [-92, -92]]), (0, [[-76, -61], [-60, -78]]), (0, [[-61, -33], [-29, -65]]), (0, _arc(-22, -28, 36, 12, 135, 315, 4))]
    curl = lambda x, y, dx, dy: [[x, y], [x + dx * 0.3 - dy * 0.14, y + dy * 0.3 + dx * 0.14], [x + dx * 0.6 + dy * 0.14, y + dy * 0.6 - dx * 0.14], [x + dx, y + dy]]           # noqa: E731
    out = cone + [(1, curl(-14, -8, 26, 98)), (2, curl(-6, -16, 84, 84)), (1, curl(0, -26, 96, 20))]
    dots = ((-40, 50), (14, 28), (60, 26), (40, 92)) if k % 2 == 0 else ((-52, 74), (-10, 52), (28, 56), (72, 2), (92, 46), (60, 96), (30, 16))
    return out + [(2 if i % 2 else 1, [[x, y], [x + 10, y + 7]]) for i, (x, y) in enumerate(dots)]


def _balloons(k: int = 0) -> list:
    """Three balloons on their strings, let go on the second step."""
    d = (0, 14)[k % 2]
    out = []
    for i, (x, y, r) in enumerate(((-46, 34, 30), (0, 60, 32), (46, 30, 30))):
        out += [(i, _arc(x, y + d, r, r * 1.16, -90, 270, 11)), (i, [[x, y + d - r * 1.16], [x * 0.5 + 6, -20 + d], [d * 0.6, -90 + d]])]
    return out


def _sign(k: int = 0) -> list:
    """A bulb-lit arrow sign that points down at the spot; its bulbs trade places on the second step."""
    out = [(0, [[-64, 92], [64, 92], [64, 22], [96, 22], [0, -62], [-96, 22], [-64, 22], [-64, 92]]), (2, [[-30, -88], [30, -88]]), (2, [[-14, -98], [14, -98]])]
    spots = ((-46, 76), (0, 76), (46, 76), (-46, 40), (46, 40), (-56, 8), (56, 8), (-28, -18), (28, -18), (0, -40))
    return out + [(1, [[x - 6, y], [x + 6, y]] if (i + k) % 2 else [[x - 8, y - 8], [x + 8, y + 8]]) for i, (x, y) in enumerate(spots)] + [(1, [[0, 60], [0, -14]]), (1, [[-16, 6], [0, -14], [16, 6]])]


def _camera(k: int = 0) -> list:
    """A press camera with a flash pan: 0 ready, 1 the flash going off."""
    out = [(0, _rect(62, 40, -10, -40)), (1, _arc(-10, -40, 27, 27, 0, 360, 10)), (1, _arc(-10, -40, 13, 13, 0, 360, 6)), (0, [[-34, 0], [-26, 16], [6, 16], [14, 0]]), (0, [[44, 0], [44, 34]]), (0, [[22, 34], [66, 34], [74, 62], [14, 62], [22, 34]])]
    return out + ([(2, _ray(44, 62, a, 14, 40)) for a in (0, 36, 72, 108, 144, 180)] if k % 2 else [(2, [[30, 48], [58, 48]])])


def _page(k: int = 0) -> list:
    """The page before it is printed: a sheet with its crop marks, and then a column of type and a barcode."""
    out = [(0, _rect(56, 76)), *[(1, s) for a in (-1, 1) for b in (-1, 1) for s in ([[a * 64, b * 76], [a * 88, b * 76]], [[a * 56, b * 84], [a * 56, b * 100]])], *[(1, [[x, 0], [x + 12, 0]]) for x in (-88, 76)]]
    return out + ([(2, [[x, -64], [x, -42]]) for x in (20, 25, 32, 36, 43, 46)] + [(2, [[-44, y], [w, y]]) for y, w in ((40, 44), (28, 30), (16, 40))] if k % 2 else [])


def _barcode(w: float = 90, h: float = 46, x: float = 0, y: float = 0, n: int = 12) -> list:
    """A barcode: bars at uneven gaps, the outer two longer."""
    gaps = (0, 3, 4, 8, 11, 12, 16, 19, 20, 24, 27, 28, 32, 34)[:n]
    return [[[x - w + 2 * w * g / gaps[-1], y + h], [x - w + 2 * w * g / gaps[-1], y - h * (1.3 if i in (0, n - 1) else 1)]] for i, g in enumerate(gaps)]


def _fronds(x: float, y: float, s: float = 1.0) -> list:
    return [[[x, y], [x + s * a, y + s * b], [x + s * c, y + s * d]] for a, b, c, d in ((-34, 30, -74, 6), (-14, 44, -48, 56), (18, 46, 52, 52), (38, 28, 74, 0), (30, 4, 42, -28), (-30, 4, -46, -24))]


def _avenue(k: int = 0) -> list:
    """Two tall palms and the road between them; on the second step the hat's carpet runs down it, with its ropes."""
    out = []
    for s in (-1, 1):
        out += [(1, [[s * 66, -84], [s * 60, -20], [s * 64, 42]]), *[(0, f) for f in _fronds(s * 64, 42, 0.62)]]
    if k % 2:
        return out + [(2, [[-46, -96], [-14, 10], [14, 10], [46, -96], [-46, -96]]), (1, [[-14, 10], [-14, 34], [0, 48], [14, 34], [14, 10]])]
    return out + [(1, [[-40, -96], [-5, -8], [5, -8], [40, -96]]), (2, [[0, -24], [0, -40]]), (2, [[0, -56], [0, -84]]), (2, _arc(0, -8, 22, 22, 180, 0, 6))]


def _sunny(k: int = 0) -> list:
    """The sun over the sea in sunglasses, its rays a notch round on the second step."""
    d = (0, 15)[k % 2]
    out = [(0, _arc(0, 8, 46, 46, 200, -20, 11)), *[(0, _ray(0, 8, a, 56, 84)) for a in range(d, 181, 30)], *[(1, [[s * 4, 24], [s * 8, 6], [s * 26, 4], [s * 34, 24]]) for s in (-1, 1)], (1, [[-40, 24], [40, 24]])]
    return out + [(2, [[-98 + 28 * i, y + (9 if (i + j) % 2 else -3)] for i in range(8)]) for j, y in enumerate((-26, -52))]


def _window(k: int = 0) -> list:
    """A window thrown open, the curtains blowing in, more on the second step."""
    b = (0, 16)[k % 2]
    return [(0, _rect(52, 74)), (0, [[0, 74], [0, -74]]), (0, [[-52, 0], [52, 0]]), (0, [[-70, -78], [70, -78]]), (1, [[-60, 90], [-20, 40], [-44 - b, -20], [-84 - b, -58]]), (1, [[60, 90], [20, 40], [44 + b, -20], [84 + b, -58]]), (1, [[-74, 90], [74, 90]]),
            *[(2, [[x, y], [x + 20, y + 6], [x + 40, y]]) for x, y in ((-34, 34), (-6, -30))]]


def _roadster(k: int = 0) -> list:
    """An open car, the hat at the wheel, the wind behind it."""
    k %= 2
    out = [(0, [[-94, -40], [-92, -12], [-58, -4], [-46, 6], [-8, 4], [8, -4], [84, -8], [96, -26], [94, -44], [-94, -40]]), (1, [[8, -4], [26, 32]]), *[(1, _arc(x, -46, 19, 19, 0, 360, 8)) for x in (-56, 56)]]
    head = _all(_bucket(0), scale=0.36, turn=-6 * k, dx=-22, dy=40) + [(1, [[-36, 34], [-32, 14], [-12, 14], [-8, 34]])]
    return out + head + [(2, [[-98 + d, y], [-62 + d, y]]) for y, d in ((62, 0), (44, -4 + 14 * k), (26, 4))] + [(2, [[-100, -70], [100, -70]])]


def _kiss(k: int = 0) -> list:
    """A lipstick kiss on the page, and a second one."""
    lips = [(0, [[-70, 4], [-26, 36], [0, 22], [26, 36], [70, 4], [30, -36], [-30, -36], [-70, 4]]), (0, [[-52, 4], [-20, 10], [0, 4], [20, 10], [52, 4], [20, -10], [-20, -10], [-52, 4]]), *[(1, [[x, 20], [x * 0.9, 12]]) for x in (-28, 28)], *[(1, [[x, -14], [x * 0.8, -28]]) for x in (-24, 0, 24)]]
    return _all(lips, scale=1.18, turn=-8) if k % 2 == 0 else _all(lips, scale=0.8, turn=14, dx=-32, dy=34) + _all(lips, scale=0.7, turn=-12, dx=40, dy=-38)


def _peace(k: int = 0) -> list:
    """The peace sign, on a badge; its shine moves round on the second step."""
    out = [(0, _arc(0, 0, 80, 80, 90, 450, 18)), (0, [[0, 80], [0, -80]]), (0, [[-56, -56], [0, 0], [56, -56]])]
    return out + [(1, _ray(0, 0, a + 20 * (k % 2), 88, 100)) for a in (20, 60, 120, 160, 200, 240, 300, 340)]


def _burger(k: int = 0) -> list:
    """A burger with a lid that lifts."""
    y = (0, 14)[k % 2]
    return [(0, [[-72, 14 + y], [-60, 50 + y], [-26, 68 + y], [26, 68 + y], [60, 50 + y], [72, 14 + y], [-72, 14 + y]]), (2, [[-82, 0], [-56, 10], [-30, -4], [0, 10], [30, -4], [56, 10], [82, 0]]), (1, [[-76, -14], [76, -14], [76, -32], [-76, -32], [-76, -14]]), (0, [[-72, -42], [72, -42], [60, -70], [-60, -70], [-72, -42]]),
            *[(1, [[x, h + y], [x + 8, h + y + 4]]) for x, h in ((-34, 44), (-4, 54), (26, 42))]]


def _limo(k: int = 0) -> list:
    """A long car at the kerb; on the second step its door is open and the carpet is out."""
    out = [(0, [[-98, -34], [-98, -6], [-70, 0], [-54, 30], [48, 30], [66, 0], [96, -6], [98, -34], [-98, -34]]), *[(1, _arc(x, -36, 15, 15, 0, 360, 7)) for x in (-66, 66)], *[(1, _rect(11, 9, x, 13)) for x in (-32, -4, 24)]]
    return out + ([(2, [[-14, -34], [-40, -84], [30, -84], [10, -34]]), (2, [[-24, -56], [20, -56]])] if k % 2 else [(2, [[-100, -56], [100, -56]])]) + [(2, icons._spark(14, 84, 52))]


def _stereo(k: int = 0) -> list:
    """A portable stereo, its cones pushed out on the second step."""
    r = (24, 31)[k % 2]
    return [(0, _rect(94, 50, 0, -18)), (0, [[-60, 32], [-60, 58], [60, 58], [60, 32]]), *[(1, _arc(s * 54, -22, r, r, 0, 360, 9)) for s in (-1, 1)], *[(1, _arc(s * 54, -22, 9, 9, 0, 360, 5)) for s in (-1, 1)], (2, _rect(17, 12, 0, -2)), (2, [[-15, -34], [15, -34]]), (2, [[-15, -46], [15, -46]]),
            *[(2, _arc(s * 84, 60, 16, 22, 90 - 80 * s, 90 - 170 * s, 3)) for s in (-1, 1)]]


def _plate(k: int = 0) -> list:
    """A knife, a fork and a covered dish; the cover comes off, and there is nothing under it but a shine."""
    d = (0, 40)[k % 2]
    lid = _all([(0, _arc(0, 0, 54, 50, 180, 0, 8)), (0, [[-58, 0], [58, 0]]), (1, _arc(0, 58, 8, 8, 0, 360, 5))], turn=-d * 0.6, dx=d * 0.5, dy=-16 + d)
    return lid + [(0, _arc(0, -26, 66, 12, 180, 360, 6)), (0, [[-66, -26], [66, -26]]), (2, [[-90, -70], [-90, 10], [-98, 50]]), (2, [[-90, 10], [-82, 50]]), (2, [[90, -70], [90, 50], [80, 30], [82, 0], [90, 0]]), (1, icons._spark(12 + d * 0.3, 0, -8 if d else 8))]


def _lounger(k: int = 0) -> list:
    """A pool lounger under a parasol, nobody on it."""
    s = (0, 6)[k % 2]
    return [(0, [[-88, -40], [20, -40], [72, 16 + s]]), (0, [[-88, -52], [22, -52], [78, 8 + s]]), *[(0, [[x, -52], [x, -80]]) for x in (-76, 14)], (1, [[-30, -92], [-22, 62]]), (1, [[-92, 44], [-66, 76], [-20, 90], [26, 72], [48, 36], [-92, 44]]), (1, [[-46, 42], [-20, 90], [0, 40]]), (2, [[-100, -92], [100, -92]]), (2, _arc(78, 74, 15, 15, 0, 360, 8))]


def _hound(k: int = 0) -> list:
    """A long hound with long ears: 0 sniffing, 1 its head up, howling."""
    k %= 2
    body = [(0, [[-60, 10], [34, 14], [44, -18], [44, -82], [30, -82], [26, -32], [-40, -32], [-46, -82], [-60, -82], [-66, -20], [-60, 10]]), (1, [[-60, 10], [-86, 34], [-92, 62]])]
    head = [(0, [[34, 14], [42, 42], [66, 46], [98, 26], [94, 12], [62, 8], [44, -6]]), (2, [[50, 42], [36, 28], [40, -2], [54, 4], [58, 38]]), (1, [[74, 28], [80, 30]]), (1, _arc(96, 19, 5, 5, 0, 360, 4))] if not k else \
        [(0, [[34, 14], [40, 52], [58, 66], [82, 96], [92, 86], [80, 60], [92, 50], [72, 36], [44, -6]]), (2, [[46, 56], [26, 44], [22, 14], [36, 16], [54, 44]]), (1, [[64, 62], [68, 68]])]
    return body + head + [(1, [[30, 2], [46, -10]]), (2, [[-100, -92], [100, -92]])]


def _gown(k: int = 0) -> list:
    """An evening gown on a dressmaker's stand; on the second step its train swings the other way."""
    s = (1, -1)[k % 2]
    return [(0, [[-22, 70], [-26, 40], [-14, 10], [-34, -40], [-58 - 24 * (s < 0), -86], [58 + 24 * (s > 0), -86], [34, -40], [14, 10], [26, 40], [22, 70], [0, 54], [-22, 70]]), (1, [[-14, 10], [14, 10]]), *[(1, [[x, 0], [x * 3.4 + 8 * s, -80]]) for x in (-6, 0, 6)], (2, [[0, 54], [0, 84]]), (2, _arc(0, 90, 7, 7, 0, 360, 5)),
            *[(2, icons._spark(r, x, y)) for x, y, r in ((62 * s, 52, 18), (-66 * s, 8, 12))]]


def _jewels(k: int = 0) -> list:
    """A cut diamond, and light coming off it."""
    r = (0, 14)[k % 2]
    return [(0, [[-78, 26], [-44, 62], [44, 62], [78, 26], [0, -78], [-78, 26], [78, 26]]), (0, [[-44, 62], [-28, 26], [0, 62], [28, 26], [44, 62]]), (0, [[-28, 26], [0, -78], [28, 26]]), *[(1, _ray(0, 12, a, 86 + r / 3, 100 + r / 2)) for a in (28, 62, 90, 118, 152)], (2, icons._spark(18 + r, 70, -44)), (2, icons._spark(12 + r, -66, -52))]


def _town(k: int = 0) -> list:
    """The skyline with a speech bubble over it: everybody is talking."""
    line = [[-100, -80], [-100, -20], [-76, -20], [-76, 8], [-52, 8], [-52, -34], [-30, -34], [-30, 26], [-18, 44], [-6, 26], [-6, -14], [18, -14], [18, 10], [44, 10], [44, -40], [66, -40], [66, -8], [92, -8], [92, -80], [-100, -80]]
    n = 2 + k % 2
    return [(0, line), (1, [[22, 40], [16, 54], [16, 92], [94, 92], [94, 48], [44, 48], [22, 40]]), *[(1, [[30 + 20 * i, 70], [38 + 20 * i, 70]]) for i in range(n + 1)], *[(2, _rect(4, 6, x, y)) for x, y in ((-88, -40), (-64, -14), (-18, 6), (30, -20), (80, -30))]]


def _megaphone(k: int = 0) -> list:
    """A megaphone and what comes out of it, louder on the second step."""
    out = [(0, [[-66, -14], [-66, 22], [26, 66], [26, -50], [-66, -14]]), (0, _arc(26, 8, 12, 58, -90, 90, 5)), (1, [[-66, 14], [-84, 12], [-84, -6], [-66, -6]]), (1, [[-44, -22], [-34, -66], [-14, -66], [-20, -32]])]
    return out + [(2, _arc(30, 8, r, r, -28, 28, 4)) for r in ((44, 62) if k % 2 == 0 else (40, 56, 72))]


def _southward(k: int = 0) -> list:
    """A compass whose needle has just found the south."""
    a = (-62, -90)[k % 2]
    needle = [_ray(0, 0, a, -46, 58)]
    tip = _ray(0, 0, a, 0, 58)[1]
    return [(0, _arc(0, 0, 80, 80, 90, 450, 16)), (0, _arc(0, 90, 10, 10, 0, 360, 5)), *[(0, _ray(0, 0, d, 64, 78)) for d in (0, 45, 90, 135, 180, 225, 315)], *[(1, n) for n in needle], (1, [_ray(tip[0], tip[1], a + 150, 0, 26)[1], tip, _ray(tip[0], tip[1], a - 150, 0, 26)[1]]), (2, [[10, -84], [-8, -84], [-10, -92], [10, -96], [8, -106], [-10, -106]])]


def _bulbs(k: int = 0) -> list:
    """Three flashbulbs, going off one after the other, each lower than the last."""
    k %= 3
    out = []
    for i, (x, y) in enumerate(((-62, 44), (0, 4), (62, -38))):
        out += [(0, _arc(x, y, 20, 20, -60, 240, 8)), (1, [[x - 10, y - 17], [x - 8, y - 38], [x + 8, y - 38], [x + 10, y - 17]])]
        if i <= k:
            out += [(2, _ray(x, y, a, 27, 42)) for a in (10, 60, 120, 170)]
    return out


def _streetlamp(k: int = 0) -> list:
    """A street lamp at the kerb and a fire hydrant; the light comes on."""
    out = [(0, [[-34, -70], [-34, 74], [-18, 90], [14, 90], [22, 78]]), (0, [[6, 78], [38, 78], [32, 62], [12, 62], [6, 78]]), (1, [[-100, -70], [34, -70], [34, -88], [100, -88]]), (2, [[50, -88], [50, -44], [58, -34], [74, -34], [82, -44], [82, -88]]), (2, [[42, -62], [90, -62]]), (2, [[60, -34], [60, -26], [72, -26], [72, -34]])]
    return out + ([(1, [[10, 56], [-16, -62]]), (1, [[34, 56], [60, -18]])] if k % 2 else [])


def _corner(k: int = 0) -> list:
    """The signpost on a street corner; the plates swing on the second step."""
    t = (6, -8)[k % 2]
    one = _all([(1, [[-64, -13], [64, -13], [78, 0], [64, 13], [-64, 13], [-64, -13]]), (2, [[-48, 0], [44, 0]])], turn=t, dx=14, dy=56)
    two = _all([(1, [[64, -13], [-64, -13], [-78, 0], [-64, 13], [64, 13], [64, -13]]), (2, [[-44, 0], [48, 0]])], turn=-t, dx=-14, dy=20)
    return one + two + [(0, [[-4, 88], [4, 88], [4, 72]]), (0, [[-4, 88], [-4, 6]]), (0, [[-4, 4], [-4, -84]]), (0, [[4, 4], [4, -84]]), (0, [[-100, -50], [-34, -84], [34, -84], [100, -50]])]


def _bird(k: int = 0) -> list:
    """A bird: 0 its wings up, 1 its wings down, higher in the sky."""
    k %= 2
    y = 14 * k
    body = [(0, [[-94, -4 + y], [-52, -10 + y], [-20, -30 + y], [24, -26 + y], [52, 0 + y], [66, 14 + y], [92, 8 + y], [68, 28 + y], [46, 26 + y], [20, 8 + y], [-24, 6 + y], [-60, 10 + y], [-94, -4 + y]]), (2, [[60, 18 + y], [66, 20 + y]])]
    wing = [(1, [[18, 8], [10, 58], [-28, 96], [-34, 62], [-54, 58], [-40, 36], [-24, 6]])] if not k else [(1, [[18, y - 4], [-4, -52 + y], [-54, -92 + y], [-50, -58 + y], [-70, -48 + y], [-46, -26 + y], [-24, 6 + y]])]
    return body + wing + [(2, [[x, h], [x + 20, h + 6], [x + 40, h]]) for x, h in ((50, 78), (-98, 74 - 40 * k), (44, -70))]


def _pitch(k: int = 0) -> list:
    """A baseball on a bending path to the bat; on the second step it has got there."""
    x, y = ((-6, 34), (34, 22))[k % 2]
    path = [[-98, -40], [-70, 6], [-40, 32]] + ([[-10, 38], [6, 34]] if k % 2 else [])
    return [(2, path), (2, [[p[0] + 4, p[1] - 22] for p in path]), (0, _arc(x, y, 27, 27, 0, 360, 11)), (1, _arc(x - 30, y, 20, 24, -48, 48, 4)), (1, _arc(x + 30, y, 20, 24, 132, 228, 4)), (0, [[62, -84], [68, -86], [98, 58], [92, 70], [78, 66], [62, -84]])] + ([(1, _ray(66, 24, a, 6, 26)) for a in (100, 150, 210)] if k % 2 else [])


def _film(k: int = 0) -> list:
    """A film reel with its film running off, a notch round on the second step."""
    d = (0, 30)[k % 2]
    out = [(0, _arc(-14, 18, 72, 72, 0, 360, 16)), (0, _arc(-14, 18, 9, 9, 0, 360, 5))]
    out += [(1, _arc(-14 + 42 * math.cos(math.radians(a + d)), 18 + 42 * math.sin(math.radians(a + d)), 16, 16, 0, 360, 6)) for a in range(0, 360, 72)]
    return out + [(2, [[-14, -54], [98, -54]]), (2, [[-14, -86], [98, -86]]), *[(2, [[x, -54], [x, -86]]) for x in (4, 34, 64, 94)]]


def _press(k: int = 0) -> list:
    """The printing press: two rollers, a sheet between them, a stack of covers; the sheet further out on the second step."""
    d = (0, 26)[k % 2]
    out = [(0, _arc(-40, 40, 32, 32, 0, 360, 11)), (0, _arc(-40, -28, 32, 32, 0, 360, 11)), *[(0, _ray(-40, y, a + d * 2 * s, -32, 32)) for y, s in ((40, 1), (-28, -1)) for a in (45,)], (1, [[-100, 6], [44 + d, 6]]), (1, [[4 + d, 6], [22 + d, 26], [62 + d, 26], [44 + d, 6]])]
    return out + [(2, [[24, y], [40, y + 12], [98, y + 12], [82, y], [24, y]]) for y in (-88, -70, -52)] + [(0, [[-84, -90], [-84, 86], [4, 86], [4, 72]])]


def _suburb(k: int = 0) -> list:
    """A house behind a picket fence, smoke from the chimney."""
    out = [(0, [[-74, 14], [0, 76], [74, 14], [-74, 14]]), (0, [[-58, 14], [-58, -46], [58, -46], [58, 14]]), (1, [[-14, -46], [-14, -8], [14, -8], [14, -46]]), *[(1, _rect(10, 10, x, -10)) for x in (-36, 36)], (0, [[36, 46], [36, 76], [52, 76], [52, 32]])]
    fence = [[-100, -84]]
    for i in range(6):
        x = -96 + 34 * i
        fence += [[x, -84], [x, -60], [x + 9, -50], [x + 18, -60], [x + 18, -84]]
    return out + [(2, fence)] + [(2, _arc(46 + 6 * k, 86 + 6 * (k % 2), 8, 6, 200, 20, 3))]


def _oneword(k: int = 0) -> list:
    """A speech bubble with one short line in it; then the three dots of somebody who has stopped talking."""
    out = [(0, [[-50, -70], [-40, -34], [-84, -26], [-92, 8], [-84, 54], [-40, 72], [40, 72], [84, 54], [92, 8], [84, -26], [-8, -36], [-50, -70]])]
    return out + ([(1, _arc(x, 18, 9, 9, 0, 360, 6)) for x in (-38, 0, 38)] if k % 2 else [(1, [[-46, 24], [46, 24]]), (2, [[-46, 6], [6, 6]])])


def _almanac(k: int = 0) -> list:
    """A tear-off calendar: 0 the first, 1 the third, its page curling."""
    k %= 2
    out = [(0, [[-66, 62], [66, 62], [66, -60 if k else -78], [40 if k else 66, -78], [-66, -78], [-66, 62]]), (1, [[-66, 34], [66, 34]]), *[(1, [[x, 50], [x, 82]]) for x in (-36, 36)]]
    digit = [[-22, 14], [-4, 24], [2, 24], [2, -60]] if not k else [[-28, 16], [-10, 26], [16, 22], [24, 4], [0, -14], [26, -30], [20, -54], [-8, -62], [-30, -50]]
    return out + [(2, digit), *([(2, [[-20, -60], [24, -60]])] if not k else [(0, [[40, -78], [44, -56], [66, -60]])])]


def _broke(k: int = 0) -> list:
    """A piggy bank: 0 whole, 1 in two pieces, one coin rolling off."""
    k %= 2
    left = [(0, [[2, 46], [-40, 44], [-68, 18], [-72, -16], [-52, -40], [-52, -70], [-32, -70], [-28, -46], [-6, -48], [8, -22], [-8, 4], [2, 46]]), (1, icons._move(_arc(0, 0, 10, 10, 0, 300, 5), dx=-82, dy=14))]
    right = [(0, [[2, 46], [36, 42], [50, 60], [58, 34], [72, 14], [90, 10], [90, -16], [72, -20], [52, -42], [52, -70], [32, -70], [28, -46], [-6, -48], [8, -22], [-8, 4], [2, 46]]), (1, [[56, 12], [60, 14]]), (1, [[82, 4], [82, -8]])]
    if not k:
        return left + right[0:3] + [(2, _arc(0, 76, 15, 15, 0, 360, 8)), (1, [[-16, 40], [14, 40]])]
    return _all(left, turn=16, dx=-14, dy=-4) + _all(right, turn=-14, dx=14, dy=-4) + [(2, _arc(0, -80, 14, 14, 0, 360, 8)), (2, [[-40, -92], [-20, -92]]), (2, _arc(0, 78, 6, 6, 0, 360, 4))]


def _forward(k: int = 0) -> list:
    """Fast forward: two arrowheads, then three, on a tape's window."""
    n = 2 + k % 2
    x0 = -34 * n
    return [(0, [[x0 + 68 * i, -46], [x0 + 68 * i, 46], [x0 + 68 * i + 62, 0], [x0 + 68 * i, -46]]) for i in range(n)] + [(1, [[x, y], [x + 52, y]]) for x, y in ((-100, 70), (-20, 84), (40, 66), (-70, -84), (10, -68))]


def _cat(k: int = 0) -> list:
    """A cat, sitting; on the second step its mouth is open."""
    k %= 2
    out = [(0, [[-40, 30], [-46, 86], [-20, 68], [20, 68], [46, 86], [40, 30], [22, 10], [-22, 10], [-40, 30]]), (0, [[-22, 10], [-44, -40], [-46, -86], [46, -86], [44, -40], [22, 10]]), (0, [[46, -80], [82, -70], [92, -36], [78, -10], [70, -24]]), *[(1, [[s * 18, 50], [s * 18, 40]]) for s in (-1, 1)],
           *[(2, [[s * 28, 28 + d], [s * 66, 32 + 2.4 * d]]) for s in (-1, 1) for d in (-4, 5)], *[(0, [[s * 14, -86], [s * 14, -50]]) for s in (-1, 1)]]
    return out + ([(1, _arc(0, 22, 8, 9, 0, 360, 6))] if k else [(1, [[-10, 22], [0, 30], [10, 22]])])


def _moonface(k: int = 0) -> list:
    """The moon in its nightcap of stars: one star, then three."""
    out = [(0, _arc(-8, 0, 76, 76, 62, 298, 13)), (0, _arc(28, 0, 72, 72, 112, 248, 9)), (1, [[-62, 16], [-50, 12]]), (1, [[-58, -28], [-46, -34], [-36, -28]])]
    return out + [(2, icons._spark(r, x, y)) for x, y, r in (((46, 20, 28),) if k % 2 == 0 else ((46, 40, 24), (74, -16, 16), (30, -34, 14)))]


def _jumpers(k: int = 0) -> list:
    """Three people jumping up and down, arms round each other: the middle one up, then the outer two."""
    out = []
    for i, x in enumerate((-58, 0, 58)):
        y = 24 if (i + k) % 2 else -10
        out += [(i % 2, _arc(x, y + 48, 13, 13, 0, 360, 7)), (i % 2, [[x, y + 34], [x, y - 14]]), (i % 2, [[x - 20, y - 62 + 16 * (y > 0)], [x - 14, y - 36], [x, y - 14], [x + 14, y - 36], [x + 20, y - 62 + 16 * (y > 0)]]), (2 if i == 1 else i % 2, [[x - 28, y + 58], [x - 16, y + 24], [x, y + 28], [x + 16, y + 24], [x + 28, y + 58]])]
    return out + [(2, [[-96, -88], [96, -88]])]


def _pogo(k: int = 0) -> list:
    """The hat on a pogo stick: down, the spring shut; up, the spring let go."""
    k %= 2
    y = (-10, 26)[k]
    top = _all([p for p in _bucket(0)], scale=0.6, dx=0, dy=y + 34) + [(1, [[-26, y + 24], [-22, y + 4], [0, y - 4], [22, y + 4], [26, y + 24]])]
    spring = [[(-10, 10)[i % 2], y - 56 - i * (3 if not k else 6)] for i in range(7)]
    return top + [(2, [[-30, y - 2], [30, y - 2]]), (2, [[0, y - 2], [0, y - 50]]), (0, [[-10, y], [-22, y - 28], [-20, y - 50], [20, y - 50], [22, y - 28], [10, y]]), (2, spring), (1, [[-60, -98], [60, -98]]), *([(1, [[s * 34, -90], [s * 54, -74]]) for s in (-1, 1)] if not k else [(1, [[s * 70, -40], [s * 70, -10]]) for s in (-1, 1)])]


def _stack(k: int = 0) -> list:
    """A tower of loudspeakers and what comes off it."""
    r = (20, 27)[k % 2]
    return [(0, _rect(42, 92)), (0, [[-42, 14], [42, 14]]), (1, _arc(0, -38, r + 8, r + 8, 0, 360, 11)), (1, _arc(0, -38, 11, 11, 0, 360, 6)), (1, _arc(0, 54, r, r, 0, 360, 9)), *[(2, _arc(s * 44, -10, d, d * 1.5, 90 - 50 * s, 90 - 130 * s, 4)) for s in (-1, 1) for d in ((24, 44) if k % 2 else (18, 34))]]


def _archive(k: int = 0) -> list:
    """The magazine's picture library: a filing cabinet, a drawer open, a photograph coming up."""
    y = (0, 16)[k % 2]
    return [(0, [[-50, -94], [-50, 60], [50, 60], [50, -94], [-50, -94]]), *[(0, [[-50, h], [50, h]]) for h in (8, -44)], *[(1, [[-12, h], [12, h]]) for h in (-20, -70)], (0, [[-50, 60], [-66, 26], [66, 26], [50, 60]]), (0, [[-66, 26], [-66, 2], [66, 2], [66, 26]]), (1, [[-12, 13], [12, 13]]),
            (2, [[-26, 44], [-26, 78 + y], [26, 78 + y], [26, 44]]), (2, _arc(0, 58 + y, 9, 9, 0, 360, 6))]


MINE = {"strolling_hat": (_hat, 7, {11: 150}, "a bucket hat on legs: waves, crouches, jumps, wears a crown, lifts its hat, walks; and on its stand", 3, {"character", "playful"}),
        "gala_dancers": (_dancers, 2, {8: 170}, "three dancers in flared dresses", 4, {"dance", "party"}),
        "glint_heel": (_heel, 2, {11: 150}, "a high-heeled shoe, then the pair", 2, {"fashion"}),
        "clasp_handbag": (_handbag, 2, {11: 150}, "a handbag with a glinting catch", 2, {"fashion"}),
        "cover_shades": (_shades, 2, {11: 160}, "sunglasses, earrings and lips", 3, {"fashion", "face"}),
        "spread_palms": (_palms_up, 4, {11: 200}, "raised open palms", 4, {"party"}),
        "corded_mirrorball": (_mirrorball, 2, {8: 170}, "a mirror ball on its cord", 4, {"party", "dance"}),
        "corner_popper": (_popper, 2, {11: 180}, "a party popper going off", 4, {"party"}),
        "gala_balloons": (_balloons, 2, {11: 150}, "three balloons, let go", 2, {"party"}),
        "bulb_arrow_sign": (_sign, 2, {11: 160}, "a bulb-lit arrow pointing at the spot", 3, {"party", "sign"}),
        "flashpan_camera": (_camera, 2, {11: 150}, "a press camera, its flash going off", 3, {"fame"}),
        "cropmark_page": (_page, 2, {11: 110}, "a page with its crop marks, blank and then set", 2, {"print"}),
        "palm_avenue": (_avenue, 2, {11: 150}, "two tall palms, a road, then a carpet", 2, {"city", "fame"}),
        "sunny_shades": (_sunny, 2, {11: 160}, "the sun in sunglasses over the sea", 2, {"weather", "playful"}),
        "blown_curtains": (_window, 2, {11: 170}, "a window open, its curtains blowing", 1, {"calm"}),
        "hat_roadster": (_roadster, 2, {11: 180}, "an open car, a hat at the wheel", 3, {"car", "playful"}),
        "page_kiss": (_kiss, 2, {11: 160}, "a lipstick kiss", 2, {"love", "fashion"}),
        "peace_badge": (_peace, 2, {6: 160}, "the peace sign on a badge", 2, {"love"}),
        "lifted_burger": (_burger, 2, {11: 150}, "a burger, its lid lifting", 2, {"food", "playful"}),
        "kerbside_limo": (_limo, 2, {11: 160}, "a long car at the kerb, then its carpet", 3, {"car", "fame"}),
        "handled_stereo": (_stereo, 2, {11: 210}, "a portable stereo, its cones pumping", 4, {"music"}),
        "bare_cloche": (_plate, 2, {11: 150}, "a covered dish with nothing in it", 2, {"food", "playful"}),
        "parasol_lounger": (_lounger, 2, {11: 150}, "a pool lounger under a parasol", 1, {"calm"}),
        "long_hound": (_hound, 2, {11: 170}, "a long-eared hound, sniffing, then howling", 3, {"animal", "playful"}),
        "stand_gown": (_gown, 2, {8: 170}, "an evening gown, its train swinging", 3, {"fashion"}),
        "lit_jewel": (_jewels, 2, {8: 170}, "a cut diamond", 3, {"fashion", "money"}),
        "talking_skyline": (_town, 2, {11: 160}, "a skyline with a speech bubble", 3, {"city"}),
        "loud_megaphone": (_megaphone, 2, {11: 190}, "a megaphone, louder", 4, {"music"}),
        "southward_compass": (_southward, 2, {11: 170}, "a compass finding south", 3, {"travel"}),
        "falling_bulbs": (_bulbs, 3, {11: 180}, "three flashbulbs, one after another", 4, {"fame"}),
        "kerb_streetlamp": (_streetlamp, 2, {11: 150}, "a street lamp and a hydrant", 2, {"city"}),
        "swinging_signpost": (_corner, 2, {11: 170}, "a street-corner signpost", 2, {"city", "sign"}),
        "headline_bird": (_bird, 2, {11: 190}, "a bird, wings up, wings down", 3, {"animal"}),
        "bent_pitch": (_pitch, 2, {11: 160}, "a baseball on a bending path", 3, {"sport"}),
        "loose_filmreel": (_film, 2, {8: 165}, "a film reel running", 3, {"film"}),
        "cover_press": (_press, 2, {11: 170}, "a printing press and its stack", 3, {"print"}),
        "picket_suburb": (_suburb, 2, {11: 150}, "a house behind a picket fence", 2, {"city"}),
        "quiet_bubble": (_oneword, 2, {11: 160}, "a speech bubble that runs out of words", 2, {"story"}),
        "torn_almanac": (_almanac, 2, {11: 150}, "a tear-off calendar: the first, the third", 2, {"time"}),
        "split_piggy": (_broke, 2, {11: 160}, "a piggy bank, then its two halves", 3, {"money", "story"}),
        "tape_forward": (_forward, 2, {11: 200}, "fast forward", 4, {"time"}),
        "meowing_cat": (_cat, 2, {11: 170}, "a cat, then its mouth open", 2, {"animal", "playful"}),
        "starlit_moonface": (_moonface, 2, {8: 160}, "the moon and a star, then three", 1, {"night", "calm"}),
        "linked_jumpers": (_jumpers, 2, {11: 210}, "three people jumping, arms linked", 5, {"party", "dance"}),
        "hat_pogo": (_pogo, 2, {11: 180}, "a hat on a pogo stick", 4, {"playful"}),
        "speaker_tower": (_stack, 2, {11: 215}, "a tower of loudspeakers", 5, {"music"}),
        "photo_cabinet": (_archive, 2, {11: 150}, "a filing cabinet, a photograph coming up", 2, {"print"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: a light cut of Times Roman, a few points a letter (strokes in a box one unit high; a stem is two lines) -------------------

def _o(w: float, h: float = 1.0, n: int = 10, a0: float = 90) -> list:
    return _arc(w / 2, h / 2, w / 2, h / 2, a0, a0 + 360, n)


def _foot(x: float, y: float = 0, r: float = 0.13) -> list:
    return [[x - r, y], [x + r, y]]


T = 0.09                                       # how thick a stem is
SERIF: dict[str, tuple[float, list]] = {       # letter: (width, strokes); the stem's second line comes last, so a tight frame loses it first
    "A": (.86, [[[.1, 0], [.43, 1], [.78, 0]], [[.22, .36], [.65, .36]], _foot(.1), _foot(.76), [[.43 - T, .92], [.76 - T, 0]]]),
    "B": (.70, [[[0, 0], [.4, 0], [.64, .12], [.64, .4], [.42, .54], [.6, .68], [.58, .9], [.38, 1], [0, 1]], [[.14, 0], [.14, 1]], [[.14, .54], [.42, .54]], [[.14 + T, 0], [.14 + T, 1]]]),
    "C": (.76, [[[.72, .7], [.72, .96], [.5, 1], [.2, .92], [.02, .66], [.02, .34], [.2, .08], [.5, 0], [.74, .2]]]),
    "D": (.80, [[[0, 1], [.36, 1], [.66, .78], [.7, .5], [.66, .22], [.36, 0], [0, 0]], [[.14, 1], [.14, 0]]]),
    "E": (.68, [[[.6, .76], [.6, 1], [0, 1]], [[.12, 1], [.12, 0]], [[0, 0], [.62, 0], [.66, .26]], [[.12, .52], [.44, .52]], [[.12 + T, 1], [.12 + T, 0]]]),
    "F": (.62, [[[.58, .76], [.58, 1], [0, 1]], [[.12, 1], [.12, 0]], [[.12, .52], [.44, .52]], _foot(.14)]),
    "H": (.80, [[[.14, 0], [.14, 1]], [[.68, 0], [.68, 1]], [[.14, .52], [.68, .52]], _foot(.14), _foot(.68), _foot(.14, 1), _foot(.68, 1)]),
    "I": (.30, [[[.14, 0], [.14, 1]], _foot(.14), _foot(.14, 1)]),
    "L": (.64, [[[.14, 1], [.14, 0]], [[0, 0], [.58, 0], [.62, .26]], _foot(.14, 1), [[.14 + T, 1], [.14 + T, 0]]]),
    "M": (1.02, [[[.12, 0], [.12, 1], [.5, .08], [.88, 1], [.88, 0]], _foot(.12, 0, .11), _foot(.9), [[.88 - T, .8], [.88 - T, 0]]]),
    "N": (.86, [[[.12, 0], [.12, 1], [.74, 0], [.74, 1]], _foot(.12, 0, .11), _foot(.74, 1, .11), [[.12 + T, 1], [.74, .13]]]),
    "O": (.82, [_o(.8)]),
    "P": (.66, [[[0, 1], [.42, 1], [.62, .88], [.62, .62], [.42, .48], [.14, .48]], [[.14, 1], [.14, 0]], _foot(.14)]),
    "Q": (.82, [_o(.8), [[.4, .14], [.56, -.02], [.86, -.18]]]),
    "R": (.80, [[[0, 1], [.42, 1], [.62, .88], [.62, .64], [.42, .52], [.12, .52]], [[.12, 1], [.12, 0]], [[.38, .52], [.7, 0], [.82, 0]], _foot(.14), [[.12 + T, 1], [.12 + T, 0]]]),
    "S": (.62, [[[.54, .74], [.52, .94], [.28, 1], [.06, .86], [.1, .64], [.46, .42], [.56, .2], [.36, .01], [.08, .06], [.04, .28]]]),
    "T": (.76, [[[0, .78], [.02, 1], [.72, 1], [.74, .78]], [[.37, 1], [.37, 0]], _foot(.37)]),
    "W": (1.1, [[[.08, 1], [.32, 0], [.55, .84], [.78, 0], [1.02, 1]], _foot(.08, 1, .1), _foot(1.02, 1, .1)]),
    "Y": (.84, [[[.08, 1], [.42, .5], [.42, 0]], [[.42, .5], [.76, 1]], _foot(.42), _foot(.1, 1, .11), _foot(.74, 1, .11), [[.42 + T, .5], [.42 + T, 0]]]),
    "0": (.66, [_o(.62)]),
    "1": (.46, [[[.02, .82], [.24, 1], [.24, 0]], _foot(.24, 0, .16), [[.24 - T, .9], [.24 - T, 0]]]),
    "2": (.64, [[[.04, .76], [.14, .95], [.34, 1], [.54, .88], [.54, .66], [.02, 0], [.56, 0], [.6, .2]]]),
    "4": (.66, [[[.46, 0], [.46, 1], [.02, .3], [.62, .3]], _foot(.46), [[.46 - T, .8], [.46 - T, 0]]]),
    "6": (.64, [[[.52, .98], [.2, .8], [.04, .46], [.06, .14], [.3, 0], [.54, .14], [.56, .4], [.36, .56], [.08, .42]]]),
    "7": (.62, [[[.02, .78], [.04, 1], [.58, 1], [.22, 0]], [[.58 - T, .94], [.22 - T, 0]]]),
    "8": (.62, [[[.3, .54], [.08, .72], [.12, .94], [.3, 1], [.48, .94], [.52, .72], [.3, .54], [.04, .32], [.08, .06], [.3, 0], [.52, .06], [.56, .32], [.3, .54]]]),
}


def serif(text: str, colors: tuple, height: float, width: float, x: float = 0, y: float = 0, bold: bool = True, lean: float = 0) -> list[list[int]]:
    """A word in the light Times, centred on (x, y), at most `width` either side; its letters take the colours in turn. bold: with the stems' second line."""
    gap, at, glyphs = 0.16, 0.0, []
    for ch in text:
        if ch == " ":
            at += 0.4
            continue
        w, strokes = SERIF[ch]
        thick = sum(len(s) == 2 and abs(s[0][1] - s[1][1]) > .3 for s in strokes[1:]) and ch in "ABELMNRY147" and not bold
        glyphs.append((at, strokes[:-1] if thick else strokes))
        at += w + gap
    total = at - gap
    k = min(height, 2 * width / total)
    out = []
    for i, (left, strokes) in enumerate(glyphs):
        placed = [[[x + (left + px - total / 2 + lean * py) * k, y + (py - .5) * height] for px, py in s] for s in strokes]
        out += art.to_points(placed, art.COLORS[colors[i % len(colors)]], steps=2)
    return out


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _stacked(big: tuple, small: tuple, top: float = 142, low: float = -146, height: float = 190, width: float = 300, bold: bool = True) -> list[list[int]]:
    """The title as a masthead: its first word and its last one big, the two between small, on one line."""
    return serif("MAN", big, height, width * 0.86, 0, top, bold) + serif("OF THE", small, 46, 130, 0, (top + low) / 2 - 2, False) + serif("YEAR", big, height, width, 0, low, bold)


def the_title(k: int) -> tuple[list[list[int]], dict, str]:
    """The title, set another way each time it comes round: (points, motion, how)."""
    k %= 9
    if k == 0:          # the masthead, plain
        return _stacked(("white",), ("red",)), {11: 125}, "a plain masthead"
    if k == 1:          # with a rule above and below, in red
        return _stacked(("red",), ("white",), 128, -138, 170) + m.sheets((-270, 262), "white"), {11: 130}, "in red, between two rules"
    if k == 2:          # over a barcode
        return serif("MAN OF THE", ("white",), 130, 318, 0, 190, False) + serif("YEAR", ("red",), 170, 270, 0, 6) + _lines(_barcode(230, 60, 0, -200, 9), "white"), {11: 120}, "over its barcode"
    if k == 3:          # the hat hung on it
        hat = icons.render(_all(_bucket(0), turn=14), ("green", "white"), 88, -196, 238)
        return hat + _stacked(("white",), ("green",), 96, -176, 170, 300, False), {11: 130}, "the hat hung on its first letter"
    if k == 4:          # in the viewfinder
        corners = m.segs([((s * 330, t * 290), (s * 330 - s * d, t * 290 - t * e)) for s in (-1, 1) for t in (-1, 1) for d, e in ((90, 0), (0, 90))], "red")
        return _stacked(("white",), ("red",), 124, -126, 160, 270, False) + corners, {11: 140}, "in the viewfinder"
    if k == 5:          # slanting up the page, letters in turn
        return m.hard_fit(art.shift(_turned(_stacked(("red", "white"), ("green",), 134, -140, 170, 290), 9), scale=0.98), 143), {11: 135}, "set on a slant, red and white"
    if k == 6:          # across a sash
        sash = _lines([[[-336, 210], [336, 210]], [[-336, -236], [336, -236]], [[-336, 210], [-300, -14], [-336, -236]], [[336, 210], [300, -14], [336, -236]]], "red")
        return _stacked(("white",), ("green",), 116, -134, 150, 262, False) + sash, {11: 145}, "on a sash"
    if k == 7:          # the peak
        return _stacked(SIX, ("white",), 136, -138, 180, 292) + _lines([_ray(0, 0, a, 292, 338) for a in (0, 180)], "yellow"), {11: 150}, "in every colour"
    palms = []          # the credits: between two palms
    for s in (-1, 1):
        palms += [[[s * 300, -300], [s * 288, 30], [s * 296, 150]], *[[[s * 296, 150], [s * (296 - a), 150 + b]] for a, b in ((90, 24), (56, 84), (-30, 78), (74, -46))]]
    return _stacked(("white",), ("red",), 104, -124, 140, 236, False) + _lines(palms, "green"), {11: 120}, "between two palms"


def _turned(points: list[list[int]], deg: float) -> list[list[int]]:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[round(p[0] * c - p[1] * s), round(p[0] * s + p[1] * c), *p[2:]] for p in points]


def the_year(k: int) -> tuple[list[list[int]], dict, str]:
    """The motif: the date stamp, two years on each time, and what it is stamped on."""
    year = YEARS[k]
    if k == 0:          # the rubber stamp and its first print
        stamp = [_rect(170, 96, 0, -120), [[-120, -24], [-120, 30], [-30, 60], [-30, 150], [30, 150], [30, 60], [120, 30], [120, -24]], _arc(0, 180, 50, 34, -50, 230, 8)]
        return serif(year, ("red",), 130, 146, 0, -120) + _lines(stamp, "white"), {11: 120}, "a rubber stamp"
    if k == 1:          # stamped at an angle, double frame
        return _turned(serif(year, ("red",), 220, 250) + _lines([_rect(300, 160), _rect(278, 138)], "red"), -8), {11: 150}, "stamped in red, at an angle"
    if k == 2:          # a postage stamp
        teeth = [[-240 + 60 * i, (250, 222)[i % 2]] for i in range(9)] + [[(250, 222)[i % 2], 190 - 63 * i] for i in range(7)] + [[240 - 60 * i, (-250, -222)[i % 2]] for i in range(9)] + [[(-250, -222)[i % 2], -190 + 63 * i] for i in range(7)] + [[-240, 250]]
        return serif(year, ("white",), 200, 180) + _lines([teeth], "red") + _lines([_rect(196, 180)], "white"), {11: 140}, "a postage stamp"
    if k == 3:          # a rosette
        frill = [[r * math.cos(math.radians(15 * i)), 50 + r * math.sin(math.radians(15 * i))] for i, r in ((i, (240, 206)[i % 2]) for i in range(25))]
        tails = [[[s * 60, -150], [s * 130, -326], [s * 78, -290], [s * 30, -326], [s * 8, -168]] for s in (-1, 1)]
        return serif(year, ("white",), 130, 158, 0, 50) + _lines([frill, *tails], "red"), {11: 160}, "a rosette"
    if k == 4:          # the odometer
        cells = [_rect(75, 130, x, 0) for x in (-243, -81, 81, 243)]
        out = _lines(cells, "white")
        for ch, x in zip(year, (-243, -81, 81, 243)):
            out += serif(ch, ("red",), 170, 52, x, 0)
        return out + m.sheets((-190, 190), "green"), {11: 150}, "four wheels, turning over"
    if k == 5:          # laurels
        leaves = [[[s * 250 * math.cos(a), 250 * math.sin(a)], [s * 300 * math.cos(a + .16), 300 * math.sin(a + .16)], [s * 252 * math.cos(a + .3), 252 * math.sin(a + .3)]] for s in (-1, 1) for a in (-1.2, -.8, -.4, 0, .4, .8)]
        return serif(year, ("white",), 190, 200) + _lines(leaves, "green") + _lines([_arc(0, 0, 250, 250, 235, 305, 5)], "red"), {11: 150}, "in laurels"
    if k == 6:          # on the award itself
        cup = [[[-150, 250], [-130, 40], [-50, -60], [-20, -80], [-20, -170], [-110, -210], [-110, -290], [110, -290], [110, -210], [20, -170], [20, -80], [50, -60], [130, 40], [150, 250], [-150, 250]], *[_arc(s * 150, 150, 80, 74, 90, 90 - s * 200, 6) for s in (-1, 1)]]
        return serif(year, ("red",), 120, 116, 0, 140) + _lines(cup, "white") + _lines([_ray(0, 100, a, 270, 325) for a in (0, 180)], "red"), {11: 150}, "engraved on the cup"
    rays = [_ray(0, 0, a, 250, 336) for a in (40, 65, 90, 115, 140, 220, 245, 270, 295, 320)]      # the peak
    return serif(year, SIX, 270, 326) + [p for i, r in enumerate(rays) for p in _lines([r], SIX[i % 6])], {11: 170}, "the new year, every colour"


def the_cover() -> list[list[int]]:
    """The finished cover: masthead, hat, year, barcode, in one frame."""
    out = _lines([_rect(236, 330)], "white") + serif("MAN", ("red",), 120, 190, 0, 250, False)
    out += icons.icon("strolling_hat", 2, SIX, 175, 0, 10, each=True) + serif(YEARS[-1], ("yellow",), 76, 80, -132, -268) + _lines(_barcode(70, 34, 140, -262, 8), "cyan")
    return out


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

LOOP = (0, .5, 1, 1.25, 1.5, 2, 2.5, 3, 3.5, 4, 4.25, 4.75, 5, 5.5, 6, 6.5, 7, 7.5)       # kicks, claps and the hats that carry the beat, in beats into the two-bar loop
CLAPS = (2, 6)                                                                       # the loop starts on even bars
STAMMER = (1.5, 2, 2.5)                                                              # the voice before drops 4, 32 and 72 (its last two are in the dark)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(hit, clap, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `hit(i)` on every hit, `clap(i)` on every clap."""
    start = 4 * (int(n) % 2) + beat
    hits = sorted({(b - start) % 8 for b in LOOP if (b - start) % 8 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [clap(i) if any(abs((h + start) % 8 - c) < 0.05 for c in CLAPS) else hit(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


def flashbulbs(a, b, k):
    """Flashbulbs: a star here, a star there."""
    return (lambda i: m.spec((m.STAR8, m.WEDGES, m.STAR12)[(i + k) % 3], color=(a, b)[i % 2], size=(0, 90, 30)[i % 3], rotate=(244, 160)[i % 2], hmove=(226, 0, 240)[i % 3], vmove=(0, 230)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=250, zoom=205)


def barcodes(a, b, k):
    """The barcode going under the scanner."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.BARS, m.VLINE)[(i + k) % 4], color=a, size=(0, 40, 90, 20)[i % 4], hmove=(246, 232)[i % 2], rotate=(64, 60)[i % 2])), lambda i: m.spec(m.LINE, color=b, vmove=248, rotate=64)


def rollers(a, b, k):
    """The press running: rollers and rails."""
    return (lambda i: m.spec(*((m.RAILS, "lines"), (m.RING, "arcs"), (m.STAIRS, "lines"))[(i + k) % 3], color=(a, b)[i % 3 == 1], vmove=(247, 236)[i % 2], rotate=(64, 210)[i % 3 == 1], size=(0, 70)[i % 3 == 1])), lambda i: m.spec(m.BOX, color=b, rotate=240, zoom=200)


def pages(a, b, k):
    """Pages flicked over."""
    return (lambda i: m.spec((m.BOX, m.SIDES, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 2], vflip=(235, 215)[i % 2], hmove=(0, 236)[i % 2], size=(0, 36)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=248, zoom=200)


def carpet(a, b, k):
    """The carpet rolled out: a V that opens, its ropes swinging."""
    return (lambda i: m.spec((m.VEE, m.HOURGLASS, m.Y3)[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(64, 52, 12)[i % 3], hmove=(242, 224)[i % 2], zoom=(0, 190)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=246)


def palm_leaves(a, b, k):
    """Palm leaves thrown open, wind in them."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.TREFOIL)[(i + k) % 3], color=a, rotate=(236, 170)[i % 2], hmove=(0, 228)[i % 2], wave=(0, 170)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=244)


def spotlights(a, b, k):
    """Searchlights outside the theatre, crossing."""
    return (lambda i: m.spec((m.X, m.LINE, m.CROSS)[(i + k) % 3], color=(a, b)[i % 2], rotate=(216, 242)[i % 2], hmove=(236, 0)[i % 2], vmove=(0, 226)[i % 3 == 1])), lambda i: m.spec(m.STAR8, color=b, rotate=250)


def bouncing(a, b, k):
    """Something round, bouncing."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(30, 120, 60, 150)[i % 4], vmove=248, rotate=(222, 160)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=205)


def cuttings(a, b, k):
    """The scissors in the cutting room: blades opening and shutting."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.BLADES, m.SHARDS)[(i + k) % 4], color=(a, b)[i % 2], rotate=(20, 236, 44, 210)[i % 4], hmove=(238, 0)[i % 2], zoom=(0, 195)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=249, zoom=200)


def halftone(a, b, k):
    """Printers' dots seen close: rings in rings, circling."""
    return (lambda i: m.spec((m.FOUR_RINGS, m.IRIS, m.SWIRL)[(i + k) % 3], "arcs", color=a, rotate=(240, 170)[i % 2], hmove=(224, 0)[i % 2], vmove=(0, 236)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.PETALS, "arcs", color=b, rotate=248)


def confetti(a, b, k):
    """Cut paper in the air."""
    return (lambda i: m.spec((m.SHARDS, m.TRIANGLE, m.STAR7, m.DASH)[(i + k) % 4], color=(a, b)[i % 2], rotate=(248, 232)[i % 2], vmove=(244, 0)[i % 2], hmove=(0, 236)[i % 2], size=(0, 60, 20)[i % 3])), lambda i: m.spec(m.STAR12, color=b, rotate=246)


LISTS = {f.__name__: f for f in (flashbulbs, barcodes, rollers, pages, carpet, palm_leaves, spotlights, bouncing, cuttings, halftone, confetti)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rays":
        return points + m.rays_round(6, color, 282, 335)
    if frame == "crop":                       # the printer's crop marks, at the corners of the wall
        return points + m.segs([((s * 335, t * 335), (s * 235, t * 235)) for s in (-1, 1) for t in (-1, 1)], color)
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
        ok = word and all(ch in SERIF for ch in word) and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest
        return word if ok else None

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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 285, motion_: dict | None = None, frame: str = ""):
        """A picture on its line; the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line)
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.7, 0, 96, **how)
            low = serif(said, (colors[1],), 110, min(300, 62 * len(said)), 0, -240, False)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 130}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.9 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None):
        """One of LISTS, on the drums."""
        hit, clap = LISTS[name](a, b, k)
        scenes = groove(hit, clap, n, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def shouts(self, n: float, beat: float, onsets: tuple, specs: list[tuple], beats: float, what: str, look: str = "list:shouts"):
        """A list that steps on the voice."""
        self.play(n, beat, struck(onsets, specs, beats), what, look)

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 170}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def sheet_of(self, n: float, beat: float, what: str, lines: list, color: str, motion_: dict, line: int | None = None):
        """Bare beams of our own, for the air."""
        self.pic(n, beat, f"Haze: {what}", m.segs(lines, color), motion_, line, "haze:own")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        points, motion_, how = the_title(k)
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", TITLE.upper(), least=0.84)

    def year(self, n: float, beat: float, k: int, line: int | None = None):
        points, motion_, how = the_year(k)
        self.pic(n, beat, f"The date stamp says {YEARS[k]}: {how}", points, motion_, line, f"year:{k}", YEARS[k], least=0.66)

    def stammer(self, n: int, a: int, b: int):
        """The bar before a drop with the stammering voice: one beam closing in, then a flash on each of its first three syllables, then dark."""
        lit = [m.spec(m.LINE, color=a, rotate=214, hmove=226), m.spec(m.X, color=a, rotate=236, zoom=200), m.spec(m.STAR8, color=b, rotate=246), m.OFF, m.spec(m.WEDGES, color=a, rotate=250), m.OFF, m.spec(m.STAR12, color=b, rotate=250), m.OFF]
        self.shouts(n, 0, (0, .75, *[x + d for x in STAMMER for d in (0, .25)]), lit, 4.6, "RISER: the voice stammers, a flashbulb on each, then dark", "riser")

    def rise(self, n: int, lit: tuple, colors: tuple, what: str):
        """The bar before a drop: flashes closer and closer together, then dark (the list's own last step)."""
        ons = (0, .75, 1.25, 1.75, 2.1, 2.4)
        specs = [x for i, _ in enumerate(ons) for x in (m.spec(lit[min(i, len(lit) - 1)], color=colors[i % len(colors)], rotate=(214, 230, 240, 248)[min(i, 3)], zoom=205), m.OFF)]
        self.shouts(n, 0, tuple(x for a, b in zip(ons, (*ons[1:], 2.75)) for x in (a, a + (b - a) * .55)), specs, 4.6, what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the hits of the loop's first half bar.
        The dark is a list too (OFF), or the end of the riser before it: a list can follow a list in 0.6 s, but a blackout only in 1.1."""
        last = self.last(bar(n))
        if getattr(last, "look", "") != "riser":
            self.play(n, -BLACKOUT / BEAT, G.hold(m.OFF), f"dark before bar {n}", "dark")
        self.play(n, 0, struck((0, .5, 1, 1.25, 1.5, 1.75)[:len(specs)], specs, beats), what, "drop")


BRIGHT = (m.RED, m.GOLD, m.GREEN, m.CYAN, m.MAGENTA)


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour; the bright ones, since a thin blue beam hardly shows (blue is in the pictures)."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": BRIGHT[(2 * i + k) % 5]}) for i, s in enumerate(scenes)]


W, R, GR = m.WHITE, m.RED, m.GREEN


# one row a turn of the chorus: the first line's picture, the second's, the third's (name, step), their colours, the two lists, and the list colours
CHORUS = ((("gala_dancers", 0), ("spread_palms", 0), ("corded_mirrorball", 0), PRESS, "flashbulbs", "spotlights", (R, W)),
          (("glint_heel", 0), ("spread_palms", 1), ("corner_popper", 0), PAPER, "bouncing", "carpet", (W, R)),
          (("clasp_handbag", 0), ("spread_palms", 2), ("bulb_arrow_sign", 0), PRESS, "pages", "confetti", (R, W)),
          (("cover_shades", 0), ("spread_palms", 0), ("gala_balloons", 0), INK, "halftone", "flashbulbs", (GR, W)),
          (("gala_dancers", 1), ("spread_palms", 2), None, PRESS, "bouncing", "cuttings", (R, W)),
          (("glint_heel", 1), ("spread_palms", 1), ("corded_mirrorball", 1), PALM, "carpet", "palm_leaves", (GR, W)),
          (("cover_shades", 1), ("spread_palms", 0), ("corner_popper", 1), PAPER, "spotlights", "bouncing", (W, R)),
          (("gala_dancers", 0), ("spread_palms", 2), None, SIX, "flashbulbs", "halftone", (W, W)))


def _chorus(s: Score, k: int, line: int) -> None:
    """Turn k: a list on the bar line, the first line's picture, a list, open hands, the party, the title on its last word, the date stamp on the same word."""
    n = TURNS[k]
    girls, hands, party, colors, one, two, (a, b) = CHORUS[k]
    spin = {8: 225 if s.rainbow else 210}
    if n not in DROPS:
        s.beams(n, 0, one, a, b, 2, k)
    s.icon(n, 2, *girls, colors, icons.ICONS[girls[0]].note.split(",")[0].capitalize(), line, 290, spin, "crop")
    s.beams(n + 1, 0, two, a, b, 2, k)
    s.icon(n + 1, 2, *hands, colors, "Open palms, raised", line + 1, 290, spin, "crop")
    if party:
        s.icon(n + 2, 0, *party, colors, icons.ICONS[party[0]].note.split(",")[0].capitalize(), line + 2, 285, spin)
    else:                                     # under the big bass the party is the beams
        s.beams(n + 2, 0, "confetti", a, b, 2, k)
    s.title(n + 2, 3, k, line + 3)
    if n + 4 in DROPS:                        # the dark needs the last beats: the stamp comes down on the word before
        s.year(n + 3, 1, k, line + 4)
    else:
        s.year(n + 3, 2, k, line + 4)


def _opening(s: Score) -> None:
    """Bars 0-3: the page is blank."""
    s.dark(-1.2, "dark")
    s.icon(0, 1, "cropmark_page", 0, ("white", "red", "green"), "A blank page and its crop marks", None, 300, {11: 120})
    s.haze(0, 3, "light_sheet_sweep", ("white",), "Haze: a sheet of white paper, falling")
    s.icon(1, 1.5, "strolling_hat", 6, ("white", "red", "green"), "A bucket hat on its stand", None, 285, {8: 165})
    s.haze(1, 3.3, "searchlights", ("white", "red"), "Haze: two spotlights looking for somebody")
    s.icon(2, 1.8, "flashpan_camera", 0, ("white", "red", "white"), "A camera, ready", None, 285, {11: 160})
    s.stammer(3, W, W)


def _chorus_one(s: Score) -> None:
    s.drop(4, [m.spec(m.STAR12, color=W, rotate=246), m.spec(m.WEDGES, color=R, rotate=214, zoom=205), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.SUN, "arcs", color=R, rotate=240), m.spec(m.STAR12, color=W, rotate=232), m.spec(m.X, color=R, rotate=248)], "DROP: every flashbulb in the room")
    _chorus(s, 0, 1)
    _chorus(s, 1, 7)


def _verse_one(s: Score) -> None:
    """Bars 12-27: palm green, a thing for every line."""
    s.beams(12, 0, "palm_leaves", GR, W, 2, 0)
    s.logo(12, 2.6, "knot_viewfinder", ("green", "white"), {8: 175})
    s.icon(13, 1, "palm_avenue", 0, PALM, "Two palms and a road", 19, 290, {8: 175})
    s.icon(13, 3, "sunny_shades", 0, PALM, "The sun in shades, over the sea", 20, 285, {11: 200})
    s.icon(14, 1, "blown_curtains", 1, INK, "A window, thrown open", 21, 285, {8: 175})
    s.icon(14, 3, "hat_roadster", 0, PALM, "The hat, its roof down", 22, 300, {11: 200})
    s.icon(15, 1, "page_kiss", 0, PRESS, "A kiss on the page", 23, 285, {8: 190})
    s.icon(15, 3, "peace_badge", 0, PALM, "Peace", 24, 285, {6: 170})
    s.beams(16, 1, "cuttings", GR, W, 2, 0)
    s.icon(16, 3, "lifted_burger", 0, PALM, "A burger", 25, 285, {8: 190})
    s.icon(17, 1, "kerbside_limo", 1, INK, "A long car, its carpet out", 26, 295, {11: 190})
    s.beams(17, 3, "flashbulbs", W, GR, 2, 0)
    s.icon(18, 2, "handled_stereo", 0, PALM, "A stereo", 28, 290, {8: 185}, "crop")
    s.icon(19, 0, "bare_cloche", 1, INK, "A covered dish, nothing under it", 29, 290, {11: 200})
    s.drop(20, [m.spec(m.STAR12, color=GR, rotate=246), m.spec(m.FAN5, color=W, rotate=236), m.spec(m.WEDGES, color=R, rotate=242, zoom=205), m.spec(m.SAW_RING, "arcs", color=GR, rotate=248), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.TREFOIL, color=GR, rotate=240)], "DROP: the big bass, a crown of beams")
    s.icon(20, 2, "strolling_hat", 3, PALM, "The hat is crowned", 30, 290, {8: 190}, "crop")
    s.beams(21, 0, "carpet", GR, R, 2, 0)
    s.icon(21, 2, "parasol_lounger", 0, PALM, "A lounger, nobody on it", 32, 285, {8: 185}, "posts")
    s.icon(22, 0, "long_hound", 1, PRESS, "A hound", 33, 285, {8: 185}, "posts")
    s.haze(22, 1.8, "scissor_planes", ("red", "white"), "Haze: two blades of light through the room")
    s.shouts(23, 0, (0, .3, .5, .8, 1, 1.35, 1.5, 1.9), [m.spec(m.VLINE, color=GR, rotate=64, hmove=232), m.OFF, m.spec(m.SIDES, color=W, hmove=232), m.OFF, m.spec(m.BARS, color=GR, hmove=236), m.OFF, m.spec(m.STAR12, color=R, rotate=248), m.OFF], 2.1,
             "The track is chopped up: a beam a chop", "list:chops")
    s.icon(23, 2.6, "stand_gown", 0, PRESS, "A gown", 35, 290, {8: 195}, "crop")
    s.icon(24, 1, "spread_palms", 3, PALM, "Open hands and the sound between them", 36, 290, {8: 195}, "crop")
    s.beams(24, 3, "halftone", GR, W, 2, 0)
    s.icon(25, 1.2, "lit_jewel", 1, INK, "A cut stone", 37, 285, {8: 195}, "posts")
    s.icon(25, 3.2, "talking_skyline", 1, PALM, "The town, talking", 38, 300, {11: 210})
    s.beams(26, 1.3, "barcodes", GR, R, 2, 0)
    s.icon(26, 3.3, "southward_compass", 1, PALM, "South", 40, 285, {11: 215}, "crop")
    s.icon(27, 1.3, "falling_bulbs", 2, INK, "Three bulbs go, each lower than the last", 41, 300, {11: 220})
    s.icon(27, 3.3, "strolling_hat", 1, PALM, "The hat, crouching", 42, 285, {8: 180})


def _break_one(s: Score) -> None:
    """Bars 28-31: no drums. White: the scanner; the hat on the shout."""
    s.shouts(28, 1.4, (0, 1, 2), [m.spec(m.BARS, color=W, hmove=214), m.spec(m.LINE, color=R, vmove=226, rotate=64), m.spec(m.BARS, color=W, hmove=226, size=50)], 3, "The barcode under a red line", "list:scanner")
    s.haze(29, 0, "laser_harp", ("white", "red"), "Haze: a harp of light, one voice in it", 43)
    s.icon(29, 2, "strolling_hat", 1, PAPER, "The hat gets down", 44, 285, {11: 180})
    s.icon(30, 0, "strolling_hat", 2, PAPER, "And up, on the shout", 45, 300, {8: 185})
    s.icon(30, 1.8, "flashpan_camera", 1, ("white", "red", "white"), "The camera goes off", None, 285, {11: 190})
    s.stammer(31, W, R)


def _chorus_two(s: Score) -> None:
    s.drop(32, [m.spec(m.X, color=R, rotate=248), m.spec(m.BOX, color=W, vflip=225, rotate=0), m.spec(m.STAR12, color=R, rotate=240), m.spec(m.BLADES, color=W, rotate=248), m.spec(m.HOURGLASS, color=R, rotate=244), m.spec(m.STAR8, color=W, rotate=250)], "DROP: the pages fly")
    _chorus(s, 2, 46)
    _chorus(s, 3, 52)
    s.drop(40, [m.spec(m.SAW_RING, "arcs", color=R, rotate=250), m.spec(m.STAR12, color=W, rotate=244), m.spec(m.IRIS, "arcs", color=R, rotate=246), m.spec(m.WEDGES, color=W, rotate=238, zoom=205), m.spec(m.SUN, "arcs", color=R, rotate=250), m.spec(m.STAR8, color=W, rotate=246)], "DROP: the big bass, a shutter opening")
    _chorus(s, 4, 58)


def _shout(s: Score) -> None:
    """Bars 44-51: haze only. One side calls, the other answers; then a sheet of light for every shout."""
    up = lambda y, c, **ch: m.spec(m.LINE, color=c, rotate=64, vmove=y, **ch)                                                       # noqa: E731
    s.shouts(44, 0, (0, .5, 1, 1.5, 2), [up(240, W), m.spec(m.RAILS, color=R, vmove=240), up(232, W), m.spec(m.RAILS, color=R, vmove=248), m.spec(m.X, color=W, rotate=240)], 2.6, "Haze: a sheet of light thrown up on every shout", "haze:shouts")
    s.sheet_of(44, 3, "a fan from the left calls", [((-330, -320), (x, 320)) for x in (-330, -170, -10, 150, 310)], "red", {11: 190}, 64)
    s.sheet_of(45, 1, "a fan from the right answers", [((330, -320), (x, 320)) for x in (330, 170, 10, -150, -310)], "white", {11: 190}, 64)
    s.haze(45, 2.5, "sunburst_breathe", ("red", "white"), "Haze: both at once, a sunburst", 65)
    s.shouts(46, 1, (0, .5, 1, 1.5), [m.spec(m.BARS, color=R, hmove=244), m.spec(m.SIDES, color=W, hmove=236), m.spec(m.BARS, color=W, hmove=248), m.spec(m.X, color=R, rotate=244)], 2, "Haze: a curtain, pulled about", "haze:curtain")
    s.sheet_of(46, 3, "a fan from above calls", [((0, 330), (x, -320)) for x in (-320, -190, -64, 64, 190, 320)], "red", {8: 200}, 67)
    s.haze(47, 1, "corkscrew", ("white", "red"), "Haze: it winds itself up")
    s.haze(47, 2.6, "triangle_corridor", ("red", "white"), "Haze: a corridor of triangles", 68)
    s.shouts(48, 1, (0, 1, 2), [up(222, W, wave=150), m.spec(m.LINE, color=R, rotate=32, hmove=226), m.spec(m.CROSS, color=W, rotate=214)], 3, "Haze: the drums stop; a sheet a shout: level, upright, crossed", "haze:beats")
    s.shouts(49, 0, (0, 1, 1.5, 2, 3, 3.5), [m.spec(m.LINE, color=W, rotate=214), up(226, R), m.spec(m.VLINE, color=W, hmove=230), m.spec(m.X, color=R, rotate=222), m.spec(m.RAILS, color=W, vmove=232), m.spec(m.SIDES, color=R, hmove=232)], 4, "Haze: the shouts double up", "haze:doubling")
    s.shouts(50, 0, tuple(i / 2 for i in range(8)), [m.spec((m.LINE, m.X, m.VLINE, m.CROSS, m.RAILS, m.STAR4, m.SIDES, m.STAR8)[i], color=(W, R)[i % 2], rotate=(64, 210, 64, 226, 64, 236, 64, 244)[i], hmove=(0, 0, 236, 0, 0, 0, 240, 0)[i], vmove=(236, 0, 0, 0, 242, 0, 0, 0)[i]) for i in range(8)], 4,
             "Haze: a new sheet on every half beat", "haze:halves")
    s.rise(51, (m.LINE, m.X, m.STAR8, m.STAR12), (W, R), "RISER: one beam, two, eight, twelve, then dark")


def _verse_two(s: Score) -> None:
    """Bars 52-67: the print room, white and red; then red and green."""
    s.drop(52, [m.spec(m.RAILS, color=W, vmove=248), m.spec(m.BARS, color=R, hmove=248), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.BOX, color=R, rotate=246, zoom=205), m.spec(m.RAILS, color=W, vmove=248, rotate=32), m.spec(m.WEDGES, color=R, rotate=246)], "DROP: the presses roll")
    s.icon(52, 3, "kerb_streetlamp", 1, PAPER, "A street lamp at the kerb", 73, 290, {11: 190})
    s.icon(53, 1, "swinging_signpost", 0, PAPER, "The corner", 74, 290, {8: 185})
    s.icon(53, 3, "headline_bird", 0, PAPER, "A bird", 75, 295, {8: 190})
    s.beams(54, 1, "rollers", W, R, 2, 0)
    s.icon(54, 3, "bent_pitch", 1, PAPER, "A pitch with a bend in it", 76, 290, {11: 200})
    s.icon(55, 1, "loose_filmreel", 0, PAPER, "A reel of film", 77, 285, {8: 180})
    s.icon(55, 3, "cover_press", 1, PRESS, "The press, printing covers", 78, 290, {8: 180})
    s.beams(56, 1, "barcodes", R, W, 2, 1)
    s.icon(56, 3, "picket_suburb", 0, INK, "A house, a picket fence", 79, 290, {8: 180})
    s.icon(57, 1, "quiet_bubble", 1, PAPER, "A bubble with nothing to say", 80, 285, {11: 200})
    s.logo(57, 3, "knot_halo", ("red", "white"), {8: 185})
    s.beams(58, 1, "pages", R, W, 2, 1)
    s.icon(58, 3, "torn_almanac", 0, PAPER, "The first of the month", 82, 285, {11: 190})
    s.icon(59, 1, "split_piggy", 1, PRESS, "The piggy bank in two", 83, 295, {11: 200})
    s.drop(60, [m.spec(m.STAR12, color=R, rotate=250), m.spec(m.TREFOIL, color=GR, rotate=246), m.spec(m.STAR8, color=W, rotate=238), m.spec(m.SUN, "arcs", color=R, rotate=248), m.spec(m.FAN5, color=GR, rotate=248), m.spec(m.STAR12, color=W, rotate=250)], "DROP: the big bass, red and green")
    s.icon(60, 2, "tape_forward", 1, PRESS, "Fast forward", 85, 295, {11: 225}, "crop")
    s.beams(61, 0, "bouncing", R, GR, 2, 2)
    s.icon(61, 2, "meowing_cat", 1, PALM, "A cat with something to say", 86, 285, {8: 190}, "posts")
    s.icon(62, 0, "starlit_moonface", 1, PAPER, "Once in a blue moon", 87, 285, {8: 190}, "posts")
    s.beams(62, 2, "spotlights", GR, W, 2, 2)
    s.icon(63, 0, "spread_palms", 2, PRESS, "Hands all over the room", 88, 295, {8: 205})
    s.icon(63, 2.4, "linked_jumpers", 0, PALM, "Three people jumping, arms linked", 89, 295, {8: 205}, "crop")
    s.beams(64, 0.4, "confetti", GR, R, 1.6, 0)
    s.icon(64, 2.4, "stand_gown", 1, PALM, "The gown again, its train the other way", 90, 290, {8: 200}, "crop")
    s.beams(65, 0.4, "cuttings", R, W, 1.6, 1)
    s.icon(65, 2.4, "hat_pogo", 1, PRESS, "The hat on a pogo stick", 91, 295, {8: 200}, "posts")
    s.icon(66, 0.4, "speaker_tower", 1, PALM, "A tower of loudspeakers", 92, 290, {8: 200}, "posts")
    s.icon(66, 2.4, "photo_cabinet", 1, PAPER, "The picture library", 93, 285, {8: 185}, "posts")
    chop = [m.spec(p, color=c, rotate=r) for p, c, r in ((m.STAR8, W, 246), (m.X, R, 246), (m.WEDGES, GR, 246), (m.STAR12, W, 250))]
    s.shouts(67, 0.5, tuple(x for i in range(4) for x in (i / 2, .3 + i / 2)), [c for x in chop for c in (x, m.OFF)], 2, "Chopped up again: pop, pop, pop", "list:chops")
    s.icon(67, 3, "strolling_hat", 2, PALM, "The hat jumps", 95, 300, {8: 195})


def _break_two(s: Score) -> None:
    """Bars 68-71: the calendar turns its pages by itself; the hat; flashes."""
    s.builtin(68.25)
    s.icon(70, 0, "strolling_hat", 2, PAPER, "The hat, up on the shout", 98, 300, {8: 190})
    s.icon(70, 1.8, "flashpan_camera", 1, ("white", "red", "white"), "The camera goes off", None, 285, {11: 190})
    s.stammer(71, R, W)


def _chorus_three(s: Score) -> None:
    s.drop(72, [m.spec(m.WEDGES, color=GR, rotate=248), m.spec(m.STAR8, color=W, rotate=240), m.spec(m.FAN5, color=GR, rotate=246), m.spec(m.STAR12, color=W, rotate=250), m.spec(m.X, color=R, rotate=248), m.spec(m.SUN, "arcs", color=W, rotate=248)], "DROP: green, white, red")
    _chorus(s, 5, 99)
    _chorus(s, 6, 105)


def _peak(s: Score) -> None:
    """Bars 80-87: the only rainbow: the new year, and the finished cover."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(80, [m.spec(m.STAR12, color=six[0], rotate=250), m.spec(m.PETALS, "arcs", color=six[1], rotate=244), m.spec(m.WEDGES, color=six[2], rotate=246, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250), m.spec(m.TREFOIL, color=m.MAGENTA, rotate=248), m.spec(m.STAR12, color=m.WHITE, rotate=236)], "DROP: the loudest bars, every colour")
    _chorus(s, 7, 111)
    s.beams(84, 0, "flashbulbs", W, W, 2, 2)
    s.icon(84, 3, "strolling_hat", 2, SIX, "The hat jumps, a colour a limb", None, 310, {8: 220}, "crop")
    s.beams(85, 1, "bouncing", W, W, 2, 3)
    s.logo(85, 3, "knot_rainbow", SIX[:2], {8: 200})
    s.beams(86, 1, "palm_leaves", W, W, 2, 3)
    s.pic(87, 0.4, "THE COVER: the masthead, the hat, the year, the barcode", the_cover(), {11: 130}, look="cover", text="MAN", least=0.8)
    s.beams(87, 2.4, "confetti", W, W, 1.6, 4)
    s.rainbow = False


def _break_three(s: Score) -> None:
    """Bars 88-91: white again: beams coming down one at a time, a riser."""
    s.haze(88, 1, "breathing_cone", ("white",), "Haze: one white cone, breathing")
    s.shouts(89, 0, (0, 1, 1.5, 2, 3, 3.5), [m.spec(m.STAR8, color=W, rotate=226), m.spec(m.CROSS, color=GR, rotate=230), m.spec(m.X, color=W, rotate=222), m.spec(m.VLINE, color=W, hmove=232), m.spec(m.RAILS, color=GR, vmove=236), m.spec(m.LINE, color=W, rotate=226)], 4, "The shouts double up, the beams fewer", "list:shouts")
    s.shouts(90, 0, tuple(i / 2 for i in range(8)), [m.spec((m.VLINE, m.LINE)[i % 2], color=(W, GR)[i % 4 == 3], rotate=(64, 58, 50, 40, 32, 24, 14, 4)[i], hmove=(238, 0)[i % 2], vmove=(0, 238)[i % 2]) for i in range(8)], 4, "One beam, tipped over on every half beat", "list:one_beam")
    s.rise(91, (m.LINE, m.VEE, m.FAN5, m.STAR12), (W, GR), "RISER: a beam, a V, a fan, a star, then dark")


def _carpet(s: Score) -> None:
    """Bars 92-99: the loop alone: the carpet, the credits, goodnight."""
    s.drop(92, [m.spec(m.FAN5, color=GR, rotate=248), m.spec(m.STAR12, color=R, rotate=246), m.spec(m.WEDGES, color=W, rotate=248), m.spec(m.TREFOIL, color=GR, rotate=246), m.spec(m.STAR8, color=R, rotate=250), m.spec(m.SUN, "arcs", color=W, rotate=248)], "DROP: the doors open")
    s.pic(92, 3, "The hat on the carpet between the palms", icons.icon("palm_avenue", 1, PALM, 310) + icons.icon("strolling_hat", 5, ("white", "green", "white"), 125, 0, -120), {11: 170}, look="icon:palm_avenue")
    s.beams(93, 1, "carpet", R, GR, 2, 1)
    s.pic(94, 0, f"Credit: {MAKER} over a barcode", serif(MAKER, ("white",), 150, 322, 0, 60, False) + _lines(_barcode(180, 46, 0, -160, 9), "red"), {11: 120}, None, "credit", MAKER)
    s.builtin(95.25)
    s.title(97, 2, 8)
    s.beams(98, 1.4, "spotlights", GR, W, 1.6, 1)
    s.logo(98, 3.6, "knot_badge", ("white", "red"), {8: 175})
    s.icon(99, 2, "strolling_hat", 4, PAPER, "The hat lifts its hat: goodnight", None, 290, {11: 150})
    s.dark(bar(END), "dark on the last note")


PARTS = (_opening, _chorus_one, _verse_one, _break_one, _chorus_two, _shout, _verse_two, _break_two, _chorus_three, _peak, _break_three, _carpet)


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
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)       # noqa: E731
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.2f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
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
