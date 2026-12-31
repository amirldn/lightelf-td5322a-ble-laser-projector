"""Fashion Killa - A$AP Rocky. One needle and one thread.

The file: 236.280 s decoded, the same as the row. Grid, measured on this file: 70.000 BPM, bar n starts at 0.138 + 3.42857 n seconds.
  - The kick is on beats 1 and 3 and the clap on 2 and 4 of every bar with drums, so the analyser's 140 is double time.
  - Kicks folded at 139.98-140.02 score best at 140.00, and the pattern sits in the same place in bars 4-8 and 36-42: no drift.
  - The downbeat: the bass enters exactly on bars 4, 24, 36, 44 and 52, and leaves exactly on bars 23, 32, 43 and 60.
  - The four hooks are one recording: bars 24-31 taken from bars 4-11 sample by sample leave 16 dB less.

    bars     time     what plays                              what is on the wall
    0-3      0:00.1   strings, no bass                        one beam in the haze is the thread; it goes through the needle's eye
    4-11     0:13.9   DROP. hook 1                            lavender: a dress is sewn in three goes, then a jacket
    12-22    0:41.3   verse 1, drums (half out in 15)         a garment on every line, one thread running from each into the next
    23       1:19.0   bass out                                a face in one line, in the glasses of the line before
    24-31    1:22.6   DROP. hook 2                            gold: a coat; the projector's own dancer for two bars
    32-35    1:49.9   verse 2, no drums                       white line drawings, bigger and slower
    36-42    2:03.6   DROP. verse 2, drums                    gold again: heart, boutique, open car, a rail of clothes
    43       2:27.6   bass out                                something tiny for the next generation: it grows wings
    44-51    2:31.0   DROP. hook 3                            THE LOOM, eight bars of beams in the haze: warp, then weft, then cloth
    52-55    2:58.4   DROP AND PEAK. bridge, bass twice as    the rainbow, the only one: four things on four words, patchwork
                      heavy as anywhere else
    56       3:12.1   everything stops after one kick         two faces, one line
    57-59    3:15.6   DROP. bridge                            a plane; crossing beams and the shears; then real dark
    60-67    3:25.9   hook 4, no drums                        the gown is unpicked, back to a bare hanger; the credits
    68       3:53.3   one last kick                           the thread is tied off, and the knot is the A-Knot; dark

The motif is the thread (sewn): every garment is a single stroke, so it can be sewn along its own length with the needle at the end of
the line, and unpicked the same way. The thread leaves one picture at the height it comes into the next. It starts as one beam, makes
one garment a hook, multiplies into a loom, takes every colour at the peak, is pulled out again, and ends in a knot.

The hook's ad-libs are three pairs of hits. What goes off here is a tailor's bench and nothing else: two jabs of a needle, two snips of the
shears, two press-studs (six_hits), a list on the projector's own clock, in other shapes every time. The title falls on the downbeat of
every fourth bar and is never set the same way twice (the_title).

While the drums play the garments turn, as if on a turntable; in the bars without drums they only ripple, and words never do more than bend.

Colours: lavender, white, gold; lavender leads hook 1 and verse 1, gold hook 2 and the drums of verse 2, white the bars without drums. Never more
than three at once before bar 52. No house's name and nobody's name is shown: a line that is only names gets a thing they make.

Where the voice is (SUNG): the .lrc from the web, held against onsets in 300-3800 Hz. In the sparse bars (33-35, 43, 55) they agree to
0.1-0.2 beats, a tenth of a second or so. Lines start on beat 4 or a little before, in the bar ahead of the one they fill.
Estimates, not measurements: where a word falls inside a line (a quarter to half a beat), and the six hits: a one-beat echo on the voice
covers them. The bare hook at bars 60-66 puts them from about beat 0.75 to 2.1, and they are spaced evenly over that.

Credits: FASHION KILLA (bar 63), A$AP ROCKY (bar 66). Words: a few, only from the user's own page (VOCALS), looked up by line and place
and matched to a digest. Without the page every picture is still there.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics


# --- the thread: every garment is ONE stroke (a box of -100..100, y up), so it can be sewn, and unpicked, along its length ---------

_arc = icons.arc


def _lens(cx: float, cy: float, rx: float, ry: float, a0: float = 180, n: int = 10) -> list:
    return _arc(cx, cy, rx, ry, a0, a0 - 360, n)


PATHS = {
    # belt first, down the right side, along the hem, up the left side, over the straps, and out where the belt ended
    "dress": [[-21, 8], [21, 8], [40, -34], [76, -84], [52, -92], [28, -82], [0, -94], [-28, -82], [-52, -92], [-76, -84], [-40, -34], [-21, 8], [-36, 46],
              [-30, 92], [-20, 92], [-14, 60], [0, 48], [14, 60], [20, 92], [30, 92], [36, 46], [21, 8]],
    "gown": [[-15, 22], [15, 22], [24, -14], [40, -54], [70, -78], [98, -86], [60, -96], [10, -90], [-30, -96], [-56, -88], [-36, -40], [-22, -6], [-15, 22], [-27, 52],
             [-34, 70], [-18, 64], [0, 76], [18, 64], [34, 70], [27, 52], [15, 22]],
    "jacket": [[0, -84], [-46, -80], [-42, 14], [-54, -56], [-80, -50], [-66, 58], [-24, 88], [-40, 44], [-24, 40], [0, -4], [24, 40], [40, 44], [24, 88], [66, 58],
               [80, -50], [54, -56], [42, 14], [46, -80], [0, -84], [0, -4], [0, 88]],
    "coat": [[-28, 6], [28, 6], [28, -6], [-28, -6], [-28, 6], [-34, 44], [-52, -20], [-74, -12], [-54, 66], [-22, 88], [0, 40], [22, 88], [54, 66], [74, -12], [52, -20],
             [34, 44], [28, 6], [28, -6], [50, -94], [0, -90], [-50, -94], [-28, -6]],
    "trousers": [[-40, 70], [40, 70], [42, 90], [-42, 90], [-40, 70], [-52, -92], [-16, -92], [0, 14], [16, -92], [52, -92], [44, 26], [24, 48], [22, 70]],
    "heel": [[-60, -42], [-94, -62], [-94, -76], [-44, -76], [2, -38], [38, 4], [56, -76], [68, -76], [70, 6], [60, 54], [44, 40], [14, -4], [-24, -34], [-60, -42]],
    "trainer": [[-94, -40], [92, -40], [94, -60], [-90, -60], [-94, -40], [-88, 14], [-80, 44], [-52, 34], [-28, 46], [-16, 36], [8, 12], [-6, 2], [18, 2], [6, -8], [34, -8],
                [66, -14], [92, -40]],
    "tee": [[-22, 82], [-84, 48], [-62, 8], [-42, 20], [-42, -86], [42, -86], [42, 20], [62, 8], [84, 48], [22, 82], [12, 60], [-12, 60], [-22, 82], [0, 74], [22, 82]],
    "glasses": [[-98, 36], [-86, 26], [-10, 24], [-16, -16], [-40, -32], [-70, -28], [-84, -6], [-86, 26], [-10, 24], [0, 30], [10, 24], [86, 26], [84, -6], [70, -28], [40, -32],
                [16, -16], [10, 24], [86, 26], [98, 36]],
    "handbag": [[-30, 26], [-26, 66], [0, 84], [26, 66], [30, 26], [70, 26], [84, -78], [-84, -78], [-70, 26], [-30, 26], [0, -22], [30, 26]],
    "parcels": [[-94, -80], [-94, 12], [-76, 12], [-70, 52], [-44, 52], [-38, 12], [-20, 12], [-20, -80], [-94, -80], [4, -80], [4, 44], [28, 44], [36, 88], [68, 88], [76, 44], [98, 44], [98, -80], [4, -80]],
    "hat": [[-98, -26], [-60, -44], [0, -50], [60, -44], [98, -26], [56, -24], [52, -4], [-52, -4], [-56, -24], [-98, -26], [-56, -24], [-46, 46], [-18, 58], [0, 46], [18, 58], [46, 46], [56, -24]],
    "hanger": [[-18, 72], [-10, 90], [10, 90], [16, 70], [0, 52], [0, 30], [94, -34], [90, -46], [-90, -46], [-94, -34], [0, 30]],
    "bow": [[0, 14], [-70, 58], [-92, 24], [-78, -24], [0, -6], [0, 14], [70, 58], [92, 24], [78, -24], [0, -6], [-34, -86], [-14, -76], [-6, -92], [0, -6], [40, -86], [18, -78], [6, -92]],
    "spool": [[-48, 88], [48, 88], [48, 70], [30, 70], [30, 42], [-30, 30], [30, 18], [-30, 6], [30, -6], [-30, -18], [30, -30], [-30, -42], [30, -54], [30, -70], [48, -70], [48, -88], [-48, -88], [-48, -70],
              [-30, -70], [-30, 70], [-48, 70], [-48, 88]],
    "form": [[-24, -30], [24, -30], [18, 4], [34, 44], [28, 70], [10, 78], [10, 94], [-10, 94], [-10, 78], [-28, 70], [-34, 44], [-18, 4], [-24, -30], [-32, -44], [32, -44], [24, -30], [0, -44], [0, -78],
             [-40, -94], [0, -78], [40, -94]],
    "perfume": [[-50, -86], [50, -86], [58, -70], [58, 18], [-58, 18], [-58, -70], [-50, -86], [-58, 18], [-18, 18], [-18, 42], [-30, 42], [-30, 72], [30, 72], [30, 42], [18, 42], [18, 18]],
    "finger": [[-54, -94], [-60, -10], [-56, 80], [-46, 94], [-32, 94], [-24, 82], [-24, 48], [-58, 40], [-24, 44], [14, 72], [22, 48], [-24, 44], [16, 34], [6, 14], [-24, 44], [-24, 8], [-10, 16], [4, 6],
               [18, 14], [32, 2], [46, 8], [58, -8], [56, -50], [40, -66], [38, -94]],
    "machine": [[-98, -60], [98, -60], [98, -82], [-98, -82], [-98, -60], [52, -60], [52, 4], [-34, 4], [-34, -14], [-52, -14], [-52, -44], [-52, -14], [-70, -14], [-70, 46], [-56, 58], [70, 58], [84, 44], [98, 44], [98, 6],
                [84, 6], [84, 44], [84, -60]],
    "face": [[-22, -94], [-14, -58], [-50, -44], [-62, -4], [-54, 48], [-14, 84], [30, 72], [44, 40], [42, 22], [66, -8], [50, -14], [54, -26], [44, -30], [50, -40], [38, -60], [8, -58], [10, -94]],
    "shades face": [[-22, -94], [-14, -58], [-50, -44], [-62, -4], [-54, 48], [-14, 84], [30, 72], [44, 40], [-20, 34], [6, 34], [10, 10], [34, 10], [42, 32], [42, 22], [66, -8], [50, -14], [54, -26], [44, -30], [50, -40], [38, -60],
                    [8, -58], [10, -94]],
    "pearls": [[-86, 80], *[p for i in range(7) for p in _lens(-72 + 24 * i, 40 - 96 * math.sin(math.pi * (i + 0.5) / 7), 11, 11, 150, 6)], [86, 80]],
    "case": [[-88, 42], [88, 42], [88, -76], [-88, -76], [-88, 42], [-76, 76], [76, 76], [88, 42], [54, 42], [54, -76], [38, -76], [38, 42], [14, 42], [14, 18], [-14, 18], [-14, 42], [-38, 42], [-38, -76], [-54, -76], [-54, 42]],
    "boutique": [[-90, -86], [-90, 40], *[p for i in range(6) for p in _arc(-75 + 30 * i, 40, 15, 16, 180, 360, 3)[1:]], [72, 82], [-72, 82], [-90, 40], [90, 40], [90, -86], [58, -86], [58, 4], [22, 4], [22, -86], [4, -86], [4, 4], [-72, 4], [-72, -46],
             [4, -46], [4, -86], [-90, -86]],
    "roadster": [[-98, -12], [-94, 12], [-30, 18], [-6, 52], [2, 50], [-12, 18], [54, 18], [62, 30], [74, 20], [96, 10], [98, -20], [76, -20], *_lens(56, -26, 20, 20, 20), [36, -22], [-38, -22], *_lens(-58, -26, 20, 20, 10), [-78, -22], [-98, -12]],
    "wardrobe": [[-60, -90], [-60, 88], [60, 88], [60, -90], [-60, -90], [-96, -98], [-96, 78], [-60, 88], [60, 88], [96, 78], [96, -98], [60, -90], [60, 62], [0, 62], [0, 26], [8, 34], [12, 54], [18, 54],
                 [22, 26], [13, 2], [25, -24], [46, -56], [31, -61], [17, -55], [0, -62], [-17, -55], [-31, -61], [-46, -56], [-25, -24], [-13, 2], [13, 2], [-13, 2], [-22, 26], [-18, 54], [-12, 54], [-8, 34], [0, 26]],
    "wardrobe shut": [[-62, -88], [-62, 88], [62, 88], [62, -88], [0, -88], [0, 88], [0, 6], [-14, 6], [-14, -12], [14, -12], [14, 6], [0, 6], [0, -88], [-62, -88]],
    "babygrow": [[-20, 74], [-66, 48], [-54, 14], [-36, 24], [-40, -40], [-22, -76], [0, -58], [22, -76], [40, -40], [36, 24], [54, 14], [66, 48], [20, 74], [0, 56], [-20, 74], [20, 74]],
    "flying babygrow": [[-20, 74], [-34, 62], [-60, 96], [-98, 84], [-78, 66], [-94, 50], [-68, 44], [-72, 26], [-36, 24], [-40, -40], [-22, -76], [0, -58], [22, -76], [40, -40], [36, 24], [72, 26], [68, 44], [94, 50], [78, 66], [98, 84],
                        [60, 96], [34, 62], [20, 74], [0, 56], [-20, 74], [20, 74]],
    "heart": [[-6, -78], [0, -84], [54, -30], [88, 20], [74, 62], [38, 74], [0, 36], [-38, 74], [-74, 62], [-88, 20], [-54, -30], [0, -84]],
    "spiral": [[(12 + 86 * i / 26) * math.cos(2 * math.pi * 2.7 * i / 26), (12 + 86 * i / 26) * math.sin(2 * math.pi * 2.7 * i / 26)] for i in range(27)],
    "studs": [[-98, -30], *[p for i in range(6) for p in ([-90 + 32 * i, -30], [-76 + 32 * i, 44], [-62 + 32 * i, -30])], [98, -30], [98, -56], [-98, -56], [-98, -30]],
    "rope belt": [[98 * math.cos(math.pi * i / 12), 34 * math.sin(3 * math.pi * i / 12)] for i in range(25)],
}


def cut(path: list, a: float = 0.0, b: float = 1.0) -> list:
    """The piece of a stroke between two shares of its length (0 = where the needle went in, 1 = where it came out)."""
    steps = [math.dist(p, q) for p, q in zip(path, path[1:])]
    total, out, run = sum(steps), [], 0.0
    lo, hi = a * total, b * total
    for p, q, d in zip(path, path[1:], steps):
        if d and run + d >= lo - 1e-9 and run <= hi + 1e-9:
            at = lambda s: [p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s]
            first, last = at(max(0.0, (lo - run) / d)), at(min(1.0, (hi - run) / d))
            out += ([] if out and math.dist(out[-1], first) < 1e-6 else [first]) + [last]
        run += d
    return out


def needle(x: float, y: float, angle: float, length: float = 110) -> list:
    """A sewing needle: its eye at (x, y), its point `length` further on in the direction `angle` (degrees)."""
    w, c, s = length * 0.07, math.cos(math.radians(angle)), math.sin(math.radians(angle))
    shape = [[0, 0], [0.1, w], [0.32, w * 0.8], [1, 0], [0.32, -w * 0.8], [0.1, -w], [0, 0]]
    return [[x + u * length * c - v * s, y + u * length * s + v * c] for u, v in shape]


def _slack(p: list, q: list, sag: float = 40, n: int = 4) -> list:
    """A length of thread hanging between two points."""
    return [[p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n - sag * math.sin(math.pi * i / n)] for i in range(n + 1)]


def _heading(path: list) -> float:
    (x0, y0), (x1, y1) = path[-2:]
    return math.degrees(math.atan2(y1 - y0, x1 - x0))


def _picture(name: str, share: float = 1.0):
    """The same drawing for the shared kit: step 0 being sewn, the needle at the end of the line; step 1 finished."""
    def draw(k: int = 0) -> list:
        path = PATHS[name]
        if k % 2:
            return [(0, path)]
        part = cut(path, 0, 0.62)
        (x, y), angle = part[-1], _heading(part)
        reach = max(abs(x + 46 * math.cos(math.radians(angle))), abs(y + 46 * math.sin(math.radians(angle))))
        return [(0, part), (1, needle(x, y, angle if reach <= 100 else angle + 150, 46))]
    draw.__name__ = draw.__qualname__ = f"sewn_{name.replace(' ', '_')}"
    return draw


KIT = {"dress": 3, "gown": 3, "jacket": 3, "coat": 3, "trousers": 2, "heel": 3, "trainer": 3, "tee": 2, "glasses": 2, "handbag": 2, "hat": 3, "hanger": 2, "bow": 3, "spool": 3, "form": 2,
       "perfume": 2, "machine": 4, "face": 2, "case": 2, "boutique": 3, "roadster": 4, "babygrow": 2}
MINE = {f"sewn_{name}": icons.Icon(_picture(name), 2, {11: 110}, f"{name}, in one line: the needle part way round, then finished") for name in KIT}
icons.add(MINE, {f"sewn_{name}": (energy, {"playful"}) for name, energy in KIT.items()})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "Fashion Killa"
ARTIST = "A$AP Rocky"
AUDIO = "music/fashion-killa.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "fashion-killa-lyrics.txt"
DURATION = 236.280
BPM = 70.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.138
G = m.Grid(BPM)

SECTIONS = [(0, "threading the needle"), (4, "hook 1: a dress"), (8, "hook 1: a jacket"), (12, "verse 1"), (23, "verse 1: the face"), (24, "hook 2: a coat"),
            (28, "hook 2: the dancer"), (32, "verse 2: no drums"), (36, "verse 2: drums"), (43, "verse 2: wings"), (44, "hook 3: THE LOOM"), (52, "bridge: RAINBOW"),
            (56, "bridge: two faces"), (57, "bridge: away"), (60, "hook 4: unpicked"), (63, "the credits"), (68, "tied off")]
DROPS = (4, 24, 36, 44, 52, 57)              # the bars the drums come (back) in on: each out of the dark
PEAK, PEAK_END = 52, 60                      # the only bars the rainbow is allowed in
LOOM = (44, 52)                              # the bars led by beams alone
HOOKS = (4, 8, 24, 28, 44, 48, 60, 64)       # the first bar of every four of the hook
LEFT_DARK = (58, 3.15)                      # the end of this line is left dark
BUILTINS = {28: "prog:animation_b:2", 64: "prog:animation_a:50"}       # a dancer; a ring of loops: two bars each
HAZE_DROPS = tuple(n for r in [random.Random("fashion-killa")] for n in DROPS if r.random() < 1 / 3)
SLACK = 0.1                                  # seconds to spare on every send, at least


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the words: only ever from the user's own page ------------------------------------------------------------------

def _sung() -> list[tuple[int, float]]:
    """(bar, beat) every line starts on, in the order of the page: each comes in just ahead of the bar it fills."""
    hook = lambda first: [(first - 1 + i, beat) for i, beat in enumerate((3.5, 3.65, 3.3, 3.05, 3.1, 3.45, 3.25, 3.15))]
    verse = lambda first, beats: [(first - 1 + i, beat) for i, beat in enumerate(beats)]
    return [*hook(4), *verse(12, (3.25, 3.5, 3.55, 3.55, 3.5, 3.6, 3.6, 3.6, 3.55, 3.4, 4.0, 3.35)),
            *hook(24), *verse(32, (3.1, 3.5, 3.55, 3.6, 3.5, 3.55, 3.5, 3.75, 3.8, 3.4, 3.45, 3.4)),
            *hook(44), (51, 3.1), *verse(52, (3.75, 3.6, 3.55, 3.6, 3.7, 3.55, 3.7, 3.75)), *hook(60), (67, 3.15)]


SUNG = _sung()
OWN_WORDS = ("FASHION KILLA", "A$AP ROCKY")
# The only words of the page that may be shown, with the picture on this bar and beat: (line, place in the line, digest). Another page,
# or none, and the picture is there alone.
VOCALS: dict[tuple[float, float], tuple[int, int, str]] = {
    (20, 2.2): (17, 4, "3eb874ba0149"), (21, 1.0): (18, 0, "01ea5ddd3be5"), (21, 2.4): (18, 6, "a52514252adf"), (34, 0.9): (31, 4, "07d31623714b"),
    (35, 0.6): (32, 3, "3e341d2d9c67"), (36, 1.2): (33, 1, "686f746a95b6"), (37, 2.5): (34, -1, "824d80d71985"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, dealt out in order whatever headers the page has. The page's own
    "Artist - Title" line is not one of them."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and lines[0].lower().endswith("- " + TITLE.lower()):
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
            for i, ((n, beat), text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]
    return rows, [f"{len(lines)} lines on the page for {len(rows)} sung"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, in capitals, if the page has the very word expected there."""
    if at not in VOCALS:
        return None
    line, place, digest = VOCALS[at]
    words = re.findall(r"[a-z0-9]+", (rows[line - 1].text or "").lower())
    if not -len(words) <= place < len(words) or hashlib.sha256(words[place].encode()).hexdigest()[:12] != digest:
        return None
    return words[place].upper()


# --- drawing with the thread ------------------------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
LAVENDER = ("purple", "white", "yellow")     # (the garment, the thread, the needle)
SILVER = ("white", "purple", "yellow")
GILT = ("yellow", "white", "purple")
EDGE = 332


def sewn(name: str, colors: tuple = LAVENDER, share: float = 1.0, left: float | None = 0, right: float | None = 0, size: float = 235, x: float = 0,
         y: float = 0, loose: bool = False) -> list:
    """A garment on its thread. The thread comes in at the left edge at height `left`, IS the garment, and goes out to the needle on the
    right at height `right`. share < 1: only that much of the line is sewn, the needle at the end of it. loose: it is being unpicked: the
    rest of the thread hangs off in curls. left/right None: no thread that side."""
    garment, line, tip = (art.COLORS[c] for c in colors)
    path = [[px * size / 100 + x, py * size / 100 + y] for px, py in (PATHS[name] if share >= 1 else cut(PATHS[name], 0, share))]
    near = lambda p: min(path, key=lambda q: math.dist(p, q))
    out = []
    if left is not None:
        out += art.to_points([_slack([-EDGE, left], near([-EDGE, left]), 26)], line, steps=2)
    out += art.to_points([path], garment, steps=2)
    if loose:
        (px, py), n = path[-1], 24
        loop = lambda i: min(1, i / 4, (n - i) / 4) * 34          # three loops, small at both ends
        curls = [[px + (290 - px) * i / n - loop(i) * math.sin(math.pi * i / 4), py + (right - py) * i / n + loop(i) * math.cos(math.pi * i / 4)] for i in range(n + 1)]
        out += art.to_points([curls], line, steps=2)
    elif share < 1:
        px, py = path[-1]
        angle = _heading(path)
        far = max(abs(px + 120 * math.cos(math.radians(angle))), abs(py + 120 * math.sin(math.radians(angle))))
        out += art.to_points([needle(px, py, angle if far < 325 else angle + 150, 120)], tip, steps=2)
    elif right is not None:
        out += art.to_points([_slack(near([210, right]), [212, right], 22, 3)], line, steps=2) + art.to_points([needle(212, right, 0, 120)], tip, steps=2)
    return out


def every_colour(points: list, turn: int = 0) -> list:
    """The whole rainbow along the thread: the same line, its colour changing six times on the way."""
    lit, seen = max(1, sum(1 for p in points if p[2])), 0
    out = []
    for p in points:
        seen += bool(p[2])
        out.append([p[0], p[1], art.COLORS[SIX[(int(6 * max(0, seen - 1) / lit) + turn) % 6]] if p[2] else 0, p[3]])
    return out


def running_stitch(w: float, h: float, color: str, n: int = 5, y: float = 0) -> list:
    """A box of dashes: the stitching round a label."""
    lines = []
    for i in range(n):
        a, b = -w + 2 * w * (i + 0.2) / n, -w + 2 * w * (i + 0.8) / n
        lines += [((a, y + h), (b, y + h)), ((b, y - h), (a, y - h))]
    k = max(2, round(n * h / w))
    for i in range(k):
        a, b = -h + 2 * h * (i + 0.2) / k, -h + 2 * h * (i + 0.8) / k
        lines += [((w, y + b), (w, y + a)), ((-w, y + a), (-w, y + b))]
    return m.segs(lines, color)


def loom(warp: int, weft: int, colors: tuple = ("purple", "white"), slant: float = 0) -> list:
    """The loom in the haze: `warp` upright beams and `weft` level ones, every other one leaning."""
    across = lambda n: [0] if n == 1 else [-310 + 620 * i / (n - 1) for i in range(n)]
    up = m.segs([((x - slant * (-1) ** i, -EDGE), (x + slant * (-1) ** i, EDGE))[:: 1 if i % 2 else -1] for i, x in enumerate(across(warp))], colors[0]) if warp else []
    level = m.segs([((-EDGE, y + slant * (-1) ** i), (EDGE, y - slant * (-1) ** i))[:: 1 if i % 2 else -1] for i, y in enumerate(across(weft))], colors[1]) if weft else []
    keep = lambda pts: [[max(-335, min(335, p[0])), max(-335, min(335, p[1])), *p[2:]] for p in pts]
    return keep(up + level)


def needle_and_eye(k: int = 0, colors: tuple = SILVER) -> list:
    """The needle stood up close, and the thread: 0 coming to the eye, 1 through it."""
    body = icons.render([(0, [[0, -100], [9, -40], [13, 60], [8, 92], [0, 100], [-8, 92], [-13, 60], [-9, -40], [0, -100]]), (0, [[0, 86], [5, 74], [0, 40], [-5, 74], [0, 86]])],
                        (colors[2],), 318)
    end = [[-EDGE, 60], [-240, 130], [-150, 250], [-60, 180], [-16, 200]]
    if k:
        end = end[:-1] + [[0, 200], [70, 230], [160, 150], [230, 210], [EDGE - 10, 120]]
    return body + art.to_points([end], art.COLORS[colors[1]], steps=2)


def rail(k: int = 0) -> list:
    """A rail with four garments on it."""
    one = lambda name, x, s: [[x + px * s, 10 + (py - 90) * s] for px, py in PATHS[name]]
    out = [(1, [[-98, 34], [98, 34]]), (1, [[-94, 34], [-94, -92]]), (1, [[94, 34], [94, -92]])]
    for i, name in enumerate(("dress", "coat", "tee", "trousers")):
        x = -66 + 44 * i + (4 if (i + k) % 2 else -4)
        out += [(1, [[x, 34], [x, 22], [x, 12]]), (0, one(name, x, 0.30 if name != "tee" else 0.26))]
    return out


def patchwork(k: int = 0) -> list:
    """Four squares of different cloth, sewn to each other: stripes, checks, zigzag, spots."""
    q = 92
    parts = [(0, [[-q, q], [q, q], [q, -q], [-q, -q], [-q, q]]), (1, [[0, q], [0, -q]]), (2, [[-q, 0], [q, 0]])]
    parts += [(3, [[-q + 23 * i, 0 if i % 2 else q], [-q + 23 * i, q if i % 2 else 0]]) for i in (1, 2, 3)]
    parts += [(4, [[0, 46], [q, 46]]), (4, [[46, 0], [46, q]])]
    parts += [(5, [[-q + 92 * i / 6, -20 - 26 * (i % 2) + d] for i in range(7)]) for d in (0, -34)]
    parts += [(0 if k else 1, _arc(x, y, 11, 11, 90, 450, 5)) for x, y in ((24, -24), (66, -24), (24, -68), (66, -68))]
    return parts


def two_faces(colors: tuple = ("white", "purple", "yellow"), size: float = 205, gap: float = 172) -> list:
    """Two people looking at each other, drawn in one line that goes from one to the other."""
    s = size / 100
    a = [[px * s - gap, py * s] for px, py in PATHS["face"]]
    b = [[-x, y] for x, y in reversed(a)]
    link = _slack(a[-1], b[0], 60, 6)
    return (art.to_points([[[-EDGE, a[0][1]], *a]], art.COLORS[colors[0]], steps=2) + art.to_points([link], art.COLORS[colors[2]], steps=2)
            + art.to_points([[*b, [EDGE, b[-1][1]]]], art.COLORS[colors[1]], steps=2))


def masthead(top: str, bottom: str, a: str, b: str, y: float = 0, budget: int = 150, width: float = 318, low: str = "Futural") -> list:
    """Two words set like a magazine's masthead: the first in Times Italic right across, the second in wide plain capitals under it."""
    second = m.lettering(bottom, low, b, 96, y=y - 112, budget=70, width=width)
    return m.lettering(top, "Times Italic", a, 190, y=y + 62, budget=budget - len(second), width=width) + second


def the_title(k: int) -> tuple[list, dict, str]:
    """The title, a different way each time the hook comes round to it."""
    if k == 0:
        return masthead("FASHION", "KILLA", "white", "violet") + m.segs([((-318, -205), (318, -205))], "purple"), {11: 115}, "a masthead, underlined by the thread"
    if k == 1:
        return m.lettering("FASHION", "Times Italic", "violet", 180, y=95, budget=104, width=290) + m.lettering("KILLA", "Times Italic", "white", 180, y=-105, budget=56, width=235)[:56], {11: 125}, "both words in italics"
    if k == 2:
        return masthead("FASHION", "KILLA", "gold", "white", -50, 142) + art.to_points([[[-22, 262], [-8, 288], [16, 284], [20, 256], [0, 236], [0, 208], [318, 92], [-318, 92], [0, 208]]], art.COLORS["yellow"], steps=2), {11: 120}, "gold, on a hanger"
    if k == 3:
        box = running_stitch(326, 215, "purple", 4)
        return masthead("FASHION", "KILLA", "gold", "white", 0, 158 - len(box), 270) + box, {11: 112}, "a label, stitched all round"
    if k == 4:
        return masthead("FASHION", "KILLA", "white", "gold", 0, 146) + m.sheets((-318, 318), "purple"), {11: 110}, "woven between two sheets of light"
    return masthead("FASHION", "KILLA", "white", "violet", 0, 150), {11: 110}, "the masthead again"


# --- the score ------------------------------------------------------------------------------------------------------

HEIGHTS = (-150, 90, -40, 180, -210, 30, 140, -90)            # where the thread leaves each picture, and comes into the next


def _s(picture: int, group: str = "lines", **ch) -> tuple:
    return m.spec(picture, group, **ch)


# The hook's three pairs, eight ways: two jabs (upright beams), two snips (crossing beams), two press-studs (rings), and the kick they follow.
JABS = ((_s(m.VLINE, hmove=200), _s(m.DIAG, hmove=215)), (_s(m.SIDES), _s(m.VLINE, hmove=210)), (_s(m.BARS), _s(m.SIDES, size=60)), (_s(m.VLINE, vmove=200), _s(m.BARS, size=40)))
SNIPS = ((_s(m.X), _s(m.CROSS, rotate=44)), (_s(m.HOURGLASS), _s(m.X, size=50)), (_s(m.STAR4), _s(m.X)), (_s(m.CROSS), _s(m.HOURGLASS, rotate=32)))
STUDS = ((_s(m.RING, "arcs", size=130), _s(m.RING, "arcs")), (_s(m.DASH_RING, "arcs", size=120), _s(m.SUN, "arcs")), (_s(m.SAW_RING, "arcs", size=120), _s(m.FOUR_RINGS, "arcs")),
         (_s(m.IRIS, "arcs", size=110), _s(m.WAVY_RING, "arcs")))
KICKS = (_s(m.STAR12, rotate=225, zoom=205), _s(m.WEDGES, rotate=215, zoom=200), _s(m.STAR8, rotate=228, zoom=205), _s(m.PINWHEEL, rotate=235, zoom=195),
         _s(m.FAN5, rotate=205, hmove=205), _s(m.SHARDS, rotate=230, zoom=200))
AFTER = (_s(m.BARS, hmove=220), _s(m.FAN5, rotate=200, hmove=205), _s(m.X, rotate=205, zoom=190), _s(m.ZIGZAG, hmove=230), _s(m.SINE, "arcs", hmove=215, wave=150), _s(m.RAILS, vmove=215))
HITS = (0.75, 1.0, 1.25, 1.5, 1.75, 2.0)      # beats after the bar line: an estimate (see the docstring)


def six_hits(k: int, colors: tuple, drop: bool = False) -> list[Scene]:
    """One bar of the hook as one list: the kick, then the six hits, each lit and gone, then a sweep. colors: Program colours for the
    jabs, the snips and the studs."""
    a, b, c = colors
    tint = lambda look, color, **more: (look[0], look[1], {**look[2], "color": color, **({"flow": 225} if color == m.OWN else {}), **more})
    tenth = lambda beat: round(10 * beat * BEAT)
    kick = tint(KICKS[k % len(KICKS)], a if drop else b)
    steps = [(kick, tenth(0.75))] if drop else [(kick, tenth(0.45)), (tint(KICKS[(k + 2) % len(KICKS)], a), tenth(0.75) - tenth(0.45))]
    hits = [tint(look, color, zoom=210) for pair, color in ((JABS[k % 4], a), (SNIPS[(k + k // 4) % 4], b), (STUDS[(k + k // 2) % 4], c)) for look in pair]
    for i, look in enumerate(hits):
        length = (tenth(HITS[i + 1]) if i < 5 else tenth(2.35)) - tenth(HITS[i])
        steps += [(look, length - 1), (m.OFF, 1)] if i < 5 else [(look, length)]
    steps.append((tint(AFTER[k % len(AFTER)], a), 12))
    scenes = [Scene(g, p, n / 10, dict(ch)) for (g, p, ch), n in steps]
    return scenes[-1:] + scenes[:-1]


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar)
        self.rows, self.missed, self.thread = rows, [], 0

    def room(self, at: float) -> int:
        return super().room(at - 0.07)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
            points = points if len(points) <= room else m.hard_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, **tags)

    def heights(self) -> tuple[float, float]:
        """Where the thread comes in (it left the last picture there) and where it goes out."""
        self.thread += 1
        return HEIGHTS[(self.thread - 1) % 8], HEIGHTS[self.thread % 8]

    def sew(self, n: float, beat: float, name: str, colors: tuple = LAVENDER, move: dict | None = None, note: str = "", share: float = 1.0, rainbow: bool = False,
            thread: bool = True, loose: bool = False, **how) -> show.Cue | None:
        """A garment on the thread, or part of one. If the page has the word that belongs here (VOCALS), it goes under it."""
        left, right = self.heights() if thread else (None, None)
        move = move or {11: 130}
        said = key_word(self.rows, (n, beat))
        what = f"{note}: " if note else ""
        label = f"{what}{name}" + (", unpicked" if loose else f", {round(100 * share)}% sewn" if share < 1 else "")
        if said:
            small, room = sewn(name, colors, left=None, right=None, size=120, y=170), min(self.room(bar(n, beat)), 156)
            if m.readable(said, "Futural", room - len(small)):
                word = m.lettering(said, "Times Italic", {"purple": "violet", "yellow": "gold"}.get(colors[1], "white"), 170, y=-130, budget=room - len(small), width=300)
                return self.pic(n, beat, label + ", and the line's word", small + word, {11: 125}, text=said, look=f"sewn:{name}")
        points = sewn(name, colors, share, left, right, loose=loose, **how)
        room = self.room(bar(n, beat))
        if len(points) > room and share >= 1 and not loose:      # no time for the thread: the garment alone
            points = sewn(name, colors, left=None, right=None, **how)
        return self.pic(n, beat, label, every_colour(points, int(n)) if rainbow else points, move, look=f"sewn:{name}")

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, size: float = 235, move: dict | None = None, note: str = "", rainbow: bool = False,
             **how) -> show.Cue | None:
        points = icons.icon(name, k, colors, size, **how)
        return self.pic(n, beat, f"{note}: {name.replace('_', ' ')}", every_colour(points, k) if rainbow else points, move or {11: 130}, look=f"icon:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + SLACK
        if last is not None and at - need < last.at - 1e-6:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def beam(self, n: float, beat: float, name: str, a: int, b: int, k: int = 0, beats: float = 1.5, wrap: str | None = "pump", steps: int = 8, rainbow: bool = False) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        fn = m.PATTERNS[name]
        specs = fn(a, k) if name in ("beam", "liquid", "spiral") else fn(a, b, k)
        specs = m.busy(specs, wrap) if wrap else specs
        if rainbow:
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        return self.specs(n, beat, f"beams: {name}" + (", every colour" if rainbow else ""), specs[:steps], beats, look=f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple, move: dict | None = None) -> show.Cue | None:
        """A look from the shared library: a drawn one, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=2, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, f"the projector's own drawing: {library.get(name).note}", [], look=name, raw=step.scenes)
        calm = {i: v for i, v in (move or step.motion or {}).items() if i != 5} or {8: 150}
        return self.pic(n, beat, f"{name.split(':')[0].replace('logo', 'the A-Knot')}: {name.split(':')[1].replace('_', ' ')}", step.points, calm, look=name)

    def hit(self, n: int, label: str, scenes: list[Scene], look: str = "hit") -> None:
        """The dark, as short as the list allows, then light exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        dark = show.cue_seconds(show.program(0, "", scenes).commands) + show.COMMAND_GAP_SECONDS + SLACK + 0.04      # 0.04: the list goes out in two parts
        self.dark(bar(n) - dark, f"dark before bar {n}")
        self.specs(n, 0, label, [], raw=scenes, look=look)

    def rise(self, n: int, beat: float, lit, label: str, until: float) -> None:
        """An accelerating strobe from bar n + beat to beat `until`."""
        self.specs(n, beat, label, [], raw=G.riser(lit, until - beat, 0.2, 0.1), look="riser")


VI, WH, GO = m.VIOLET, m.WHITE, m.GOLD


def _hook_four(s: Score, first: int, garment: str, colors: tuple, beams: tuple, k: int, title: int, drop: bool, finished: dict) -> None:
    """Four bars of the hook. Three times: the kick and the six hits, and in the gap before the next line the garment, further sewn (the third
    time there is no gap: the title needs the wire). Then the title on its downbeat, and the garment finished."""
    for i in range(3):
        n = first + i
        scenes = six_hits(k + i, beams[i:] + beams[:i], drop and i == 0)
        if drop and i == 0:
            s.hit(n, "THE DRUMS: the kick, then two jabs, two snips, two press-studs", scenes, "hits")
        else:
            s.specs(n, 0, "the kick, then two jabs, two snips, two press-studs", [], raw=scenes, look="hits")
        if i < 2:
            s.sew(n, 2.4, garment, colors, {8: 176, 11: 90} if i else {8: 172}, "hook", share=(0.42, 0.74)[i])
    points, move, how = the_title(title)
    s.pic(first + 3, 0, f"the title on its downbeat: {how}", points, move, text="FASHION KILLA", look="title", least=0.7)
    s.sew(first + 3, 2.3, garment, colors, finished, "hook, finished")


def _intro(s: Score) -> None:
    """Bars 0-3: strings. One beam of light is the thread; it swings, there is a second; then the needle, and the thread goes through its eye;
    the machine, waiting. The first line of the voice is heard in the dark."""
    s.dark(-0.9, "dark")
    s.lib(0, 0, "reel:single_beam", ("white",), {8: 150, 11: 60})
    s.lib(0, 2, "haze:light_sheet_sweep", ("purple", "white"))
    s.lib(1, 0, "haze:searchlights", ("white", "purple"))
    s.lib(1, 2, "haze:three_planes", ("purple", "white"))
    s.pic(2, 0, "the thread comes to the needle's eye", needle_and_eye(0), {11: 70}, look="needle")
    s.pic(2, 2, "and through it", needle_and_eye(1), {11: 110}, look="needle")
    s.sew(3, 0.3, "machine", SILVER, {11: 90}, "the machine, waiting")


def _hook_1(s: Score) -> None:
    """Bars 4-11. Lavender: a dress, then a jacket."""
    _hook_four(s, 4, "dress", LAVENDER, (WH, VI, GO), 0, 0, True, {8: 178})
    _hook_four(s, 8, "jacket", SILVER, (VI, WH, GO), 3, 1, False, {8: 188, 11: 90})


def _verse_1(s: Score) -> None:
    """Bars 12-23, a line a bar. The garment the line names as it names it; a thing a tailor would have where it names a house."""
    a, b = LAVENDER, SILVER
    s.sew(12, 0.3, "hanger", b, {6: 176}, "line 1: it rocks right round")
    s.sew(12, 1.6, "spool", a, {8: 186}, "line 1: it rolls")
    s.beam(12, 3.1, "curtain", VI, WH, 0)
    s.sew(13, 0.6, "form", b, {8: 176}, "line 2: a tailor's dummy, turning")
    s.icon(13, 2.3, "price_tag", 0, ("white", "purple"), 260, {8: 174, 11: 60}, "line 2: a tag, swinging")
    s.beam(13, 3.65, "scissor", WH, VI, 0)
    s.sew(14, 0.9, "handbag", a, {8: 182, 11: 90}, "line 3")
    s.sew(14, 2.3, "perfume", b, {8: 176}, "line 3")
    s.beam(14, 3.65, "star_strobe", VI, WH, 1, steps=8, wrap=None)
    s.sew(15, 0.8, "finger", b, {8: 196, 11: 90}, "line 4: a thread tied round it", size=250)
    label = brand.knot("white", size=290, budget=60) + running_stitch(235, 215, "purple", 5)
    s.pic(15, 2.4, "line 4, the drums step back: the label, sewn in: the A-Knot in a box of stitches", label, {8: 142, 11: 50}, look="logo:label")
    s.beam(16, 0, "liquid", VI, WH, 0, wrap=None)
    s.sew(16, 1.1, "bow", a, {8: 172, 11: 90}, "line 5: a lavender ribbon")
    s.icon(16, 2.4, "hand", 1, ("white", "purple"), 250, {8: 190, 11: 90}, "line 5: a hand")
    s.beam(16, 3.75, "gate_rush", VI, WH, 0)
    s.sew(17, 1.3, "parcels", b, {8: 176, 11: 90}, "line 6")
    s.icon(17, 2.7, "sun", 1, ("yellow", "white"), 280, {6: 176}, "line 6: a sunrise")
    s.beam(18, 0.05, "fan_scan", WH, VI, 1)
    big_and_small = sewn("dress", a, left=None, right=None, size=200, x=-120, y=20) + sewn("dress", ("white", "white", "white"), left=None, right=None, size=105, x=165, y=-75)
    s.icon(18, 1.1, "voguer", 2, ("purple", "white"), 290, {8: 176}, "line 7: a pose")
    s.pic(18, 2.5, "line 7: the same dress in two sizes, mother and daughter", big_and_small, {8: 188, 11: 90}, look="sewn:two dresses")
    s.beam(18, 3.75, "pinwheel", VI, WH, 0, wrap=None)
    s.icon(19, 0.9, "dancer", 3, ("white", "purple"), 270, {8: 182, 11: 90}, "line 8: a dancer, mid-jump")
    s.sew(19, 2.2, "spiral", a, {6: 220}, "line 8: the thread winds up", thread=False, size=300)
    s.beam(19, 3.6, "iris", WH, VI, 0, wrap=None)
    s.sew(20, 0.7, "form", a, {8: 186}, "line 9: the dummy again", size=250)
    s.sew(20, 2.2, "trousers", b, {8: 196, 11: 90}, "line 9")
    s.beam(20, 3.7, "weave", VI, WH, 1)
    s.sew(21, 1.0, "heel", b, {8: 176}, "line 10", size=255)
    s.sew(21, 2.4, "tee", a, {8: 172, 11: 90}, "line 10")
    s.beam(21, 3.75, "lattice", VI, GO, 0, wrap=None)
    s.sew(22, 1.0, "pearls", b, {8: 190, 11: 90}, "line 11: a string of beads", size=270)
    s.sew(22, 2.5, "glasses", ("yellow", "white", "purple"), {8: 176, 11: 90}, "line 11: gold rims", size=275)
    s.sew(23, 0.6, "shades face", ("white", "purple", "yellow"), {11: 80}, "line 12, the bass out: a face in one line, in the same pair", size=300, x=-20)


def _hook_2(s: Score) -> None:
    """Bars 24-31. Gold: a coat; then somebody dances in it (the projector's own figure), and a hat to go with it."""
    _hook_four(s, 24, "coat", GILT, (GO, WH, VI), 1, 2, True, {8: 182})
    s.lib(28, 0, BUILTINS[28], None)
    s.specs(30, 0, "the kick, then two jabs, two snips, two press-studs", [], raw=six_hits(6, (WH, GO, VI)), look="hits")
    points, move, how = the_title(3)
    s.pic(31, 0, f"the title on its downbeat: {how}", points, move, text="FASHION KILLA", look="title", least=0.7)
    s.sew(31, 2.2, "hat", GILT, {8: 188, 11: 90}, "hook, finished: a hat", size=270)


def _verse_2(s: Score) -> None:
    """Bars 32-43. Four bars with no drums: white, larger, slower. The drums come back on 36, gold. 43 has no bass: something very small."""
    a, b = SILVER, GILT
    s.icon(32, 0.6, "eye", 1, ("white", "purple"), 300, {11: 120}, "line 1: looking")
    s.sew(32, 2.3, "glasses", a, {11: 90}, "line 1", size=300)
    s.sew(33, 0.6, "jacket", a, {8: 146}, "line 2", size=285)
    s.lib(33, 2.6, "logo:knot_target", ("white", "purple"), {8: 150})
    s.sew(34, 0.9, "trainer", a, {11: 110}, "line 3", size=280)
    s.sew(34, 2.5, "perfume", a, {8: 146}, "line 3", size=270)
    s.sew(35, 0.6, "case", a, {11: 80}, "line 4", size=265)
    s.sew(35, 1.9, "gown", a, {8: 150}, "line 4", size=300)
    s.hit(36, "THE DRUMS COME BACK: gold fans, crossing", G.fit([_s(m.STAR12, color=GO, rotate=230, zoom=205), _s(m.FAN5, color=WH, rotate=210, hmove=205), _s(m.X, color=GO, rotate=215),
                                                                 _s(m.FAN5, color=WH, rotate=20, hmove=210)], 1.2))
    s.sew(36, 1.2, "heart", b, {8: 182, 11: 90}, "line 5: a heart, sewn", size=255)
    s.sew(36, 2.5, "glasses", b, {8: 186}, "line 5", size=270)
    s.beam(36, 3.85, "cross_click", GO, WH, 0)
    s.sew(37, 1.1, "coat", b, {8: 184}, "line 6", size=240)
    s.sew(37, 2.5, "boutique", ("white", "yellow", "purple"), {8: 196, 11: 90}, "line 6", size=255)
    s.beam(38, 0, "ladder", GO, WH, 0)
    s.sew(38, 1.2, "roadster", b, {8: 172, 11: 90}, "line 7: an open car", size=275)
    s.icon(38, 2.6, "steering_wheel", 1, ("white", "yellow"), 260, {6: 191}, "line 7: at the wheel")
    s.beam(39, 0.1, "rails", WH, GO, 1)
    s.sew(39, 1.2, "gown", b, {8: 181}, "line 8: hers", size=275)
    s.sew(39, 2.6, "jacket", ("white", "yellow", "purple"), {8: 190, 11: 90}, "line 8: his", size=260)
    s.beam(40, 0, "star_chase", GO, WH, 0, wrap=None)
    s.lib(40, 1.4, "logo:knot_pair", ("yellow", "white"), {8: 182})
    s.pic(40, 3.0, "line 9: a full rail", icons.render(rail(0), ("yellow", "white"), 310), {8: 176, 11: 90}, look="sewn:rail")
    s.icon(41, 0.6, "basketball", 0, ("yellow", "white"), 230, {6: 195}, "line 10: a game")
    s.icon(41, 1.9, "marionette", 1, ("white", "yellow"), 290, {8: 188, 11: 90}, "line 10: the strings go slack")
    s.sew(41, 3.2, "parcels", b, {7: 191}, "line 10: all of it goes over", size=250)
    s.beam(42, 0.6, "tunnel", GO, WH, 0)
    s.sew(42, 1.8, "wardrobe", ("white", "yellow", "purple"), {8: 182, 11: 90}, "line 11: it hangs there", thread=False, size=300)
    s.sew(42, 3.2, "wardrobe shut", b, {8: 196, 11: 90}, "line 11: the doors are shut on it", thread=False, size=300)
    s.sew(43, 0.35, "babygrow", a, {11: 90}, "line 12, the bass out: a very small one", size=150)
    s.sew(43, 1.4, "flying babygrow", ("white", "purple", "yellow"), {11: 190}, "line 12: with wings", size=270, thread=False)


def _loom(s: Score) -> None:
    """Bars 44-51, the hook for the third time and no garment at all: eight bars of beams in the haze. Four with the six hits and a sweep in every
    gap; then the loom itself, a beat at a time: the warp goes up, the weft goes through it, it is cloth, it turns."""
    pair = ("purple", "white")
    looks = (("haze:scissor_planes", None), ("haze:harp_sweep", {9: 190}), None)
    for i in range(3):
        scenes = six_hits(4 + i, (VI, WH, GO)[i:] + (VI, WH, GO)[:i], i == 0)
        if i == 0:
            s.hit(44, "THE LOOM: the kick, then two jabs, two snips, two press-studs", scenes, "hits")
        else:
            s.specs(44 + i, 0, "the loom: the kick, then two jabs, two snips, two press-studs", [], raw=scenes, look="hits")
        if looks[i]:
            s.lib(44 + i, 2.4, looks[i][0], pair if i else pair[::-1], looks[i][1])
    points, move, how = the_title(4)
    s.pic(47, 0, f"the title on its downbeat: {how}", points, move, text="FASHION KILLA", look="title", least=0.7)
    s.lib(47, 1.8, "haze:triangle_corridor", pair)
    s.lib(47, 3, "haze:beam_sweep", ("white",), {9: 175})
    P, W, Y = "purple", "white", "yellow"
    weave = ((2, 0, (P, W), 0, {8: 150}, "two threads of the warp"), (4, 0, (P, W), 30, {8: 165}, "four"), (7, 0, (P, W), 60, {8: 188}, "seven, crossing"), (10, 0, (P, W), 0, {8: 180}, "the whole warp"),
             (10, 1, (P, W), 0, {7: 190}, "the first of the weft"), (8, 3, (P, W), 24, {8: 200}, "three"), (6, 6, (P, W), 0, {8: 175}, "half and half"), (0, 10, (W, W), 60, {7: 180}, "the weft alone"),
             (8, 8, (W, P), 0, {8: 190}, "CLOTH"), (8, 8, (P, Y), 50, {7: 190}, "gold in it"), (9, 9, (Y, P), 0, {8: 205, 7: 150}, "it turns over"), (5, 5, (W, Y), 90, {6: 210}, "it is pulled tight"))
    for i, (warp, weft, colors, slant, move, what) in enumerate(weave):
        s.pic(48 + i // 4, i % 4, f"the loom: {what}", loom(warp, weft, colors, slant), move, look="haze:loom")
    s.rise(51, 0.55, lambda i: _s((m.BARS, m.RAILS)[i % 2], color=(WH, VI)[i % 2], hmove=(215, 0)[i % 2], vmove=(0, 215)[i % 2]), "the shuttle, faster and faster: upright, level, upright, level", 2.3)


def _peak(s: Score) -> None:
    """Bars 52-59: the bridge. The bass is twice as heavy, and the thread has every colour."""
    own = m.OWN
    s.hit(52, "THE RAINBOW: a flower opens in every colour", G.fit([_s(m.PETALS, "arcs", color=own, rotate=235, zoom=200, flow=220), _s(m.STAR12, color=own, rotate=245, flow=240),
                                                                   _s(m.SWIRL, "arcs", color=own, rotate=240, flow=230), _s(m.SHARDS, color=own, rotate=235, zoom=210, flow=240)], 1.2))
    s.sew(52, 1.2, "tee", SILVER, {8: 172, 11: 90}, "bridge, line 1", rainbow=True, size=265)
    s.sew(52, 2.6, "roadster", SILVER, {8: 190, 11: 90}, "bridge, line 1: an open car", rainbow=True, size=285)
    s.beam(53, 0, "tunnel", own, own, 0, 1.3, rainbow=True)
    s.icon(53, 0.85, "lips", 0, ("red", "white"), 290, {8: 176, 11: 90}, "bridge, line 2: a smile", rainbow=True)
    s.icon(53, 1.8, "gem", 1, SIX, 280, {8: 190}, "bridge, line 2: a stone", rainbow=True)
    halves = [[p[0] + (30 if p[0] > 0 else -30), *p[1:]] for p in sewn("dress", SILVER, left=None, right=None, size=280)]
    s.pic(53, 2.9, "bridge, line 2: two halves of a dress and the stitches between them",
          every_colour(halves, 2) + m.segs([((-34, y), (34, y - 26)) for y in (100, 40, -20, -90, -160)], "white"), {8: 188, 11: 90}, look="sewn:two halves")
    for beat, name, size in ((0.15, "handbag", 270), (1.1, "rope belt", 310), (2.05, "trousers", 285), (3.0, "heel", 285)):
        s.sew(54, beat, name, SILVER, {0.15: {8: 185}, 1.1: {6: 205}, 2.05: {7: 190}, 3.0: {8: 200}}[beat], "bridge, line 3: one thing a beat", rainbow=True, thread=False, size=size)
    s.sew(55, 0.3, "studs", SILVER, {7: 188}, "bridge, line 4", rainbow=True, thread=False, size=300)
    s.sew(55, 1.4, "jacket", SILVER, {8: 190}, "bridge, line 4", rainbow=True, thread=False, size=300)
    s.pic(55, 2.9, "bridge, line 4: patchwork, four cloths in one", icons.render(patchwork(), SIX, 290), {8: 186, 11: 90}, look="sewn:patchwork")
    # everything stops: white and lavender, two people, one line
    s.pic(56, 0.45, "bridge, line 5, the drums stop: two faces, one line from one to the other", two_faces(), {11: 60}, look="two faces")
    s.pic(56, 1.7, "bridge, line 5: the other way about", two_faces(("purple", "white", "yellow"), 215, 160), {11: 85}, look="two faces")
    s.hit(57, "THE DRUMS ARE BACK: every colour, spinning", G.fit([_s(m.STAR12, color=own, rotate=250, zoom=210, flow=245), _s(m.PINWHEEL, color=own, rotate=245, flow=230),
                                                                 _s(m.WEDGES, color=own, rotate=240, flow=245), _s(m.BLOOM, "arcs", color=own, rotate=235, flow=230)], 1.2))
    s.icon(57, 1.2, "airliner", 1, SIX, 290, {8: 184, 11: 60}, "bridge, line 6: a plane", rainbow=True)
    s.lib(57, 2.5, "logo:knot_rainbow", None, {8: 195})
    s.beam(57, 3.85, "scissor", own, own, 0, 1.4, "twist", rainbow=True)
    if 57 in HAZE_DROPS:
        fan = [p for i, x in enumerate(range(-330, 331, 60)) for p in m.segs([((0, -330), (x, 330))], SIX[i % 6])]
        s.pic(58, 1.1, "bridge, line 7: a fan of beams in the haze, thrown right round", fan, {8: 215}, look="haze:fan")
    else:
        s.pic(58, 1.1, "bridge, line 7: beams from every corner, crossing", m.corner_fans(4, SIX), {7: 215}, look="reel:lattice")
    s.icon(58, 2.2, "thread_shears", 1, ("red", "yellow"), 320, {8: 182, 11: 90}, "bridge, line 7: the shears go through the thread", rainbow=True)
    s.dark(bar(*LEFT_DARK), "bridge, line 7: dark for its last words")
    s.icon(59, 0.7, "couple", 0, SIX, 290, {8: 175}, "bridge, line 8: two people", rainbow=True)
    s.icon(59, 2.1, "moon", 0, ("yellow", "white"), 290, {8: 196, 11: 90}, "bridge, line 8: the moon")


def _unpicked(s: Score) -> None:
    """Bars 60-68: the hook with no drums. The gown comes undone; the title; the loop of thread; the artist; and on the last kick, a knot."""
    s.sew(60, 0, "gown", LAVENDER, {8: 146}, "hook 4: a gown", size=305)
    for i, (share, move) in enumerate(((0.78, {11: 110}), (0.5, {11: 130}))):
        n = 61 + i
        s.specs(n, 0, "the six hits, quietly, one colour", [], raw=six_hits(7 + i, ((VI, VI, WH), (WH, VI, VI))[i]), look="hits")
        if i == 0:
            s.sew(60, 2.0, "gown", LAVENDER, {11: 100}, "hook 4", share=0.9, loose=True, size=300)
            s.sew(61, 2.4, "gown", LAVENDER, move, "hook 4", share=0.55, loose=True, size=300)
    points, move, how = the_title(5)
    s.pic(63, 0, f"credits: the title: {how}", points, move, text="FASHION KILLA", look="title", least=0.7)
    s.sew(63, 2.4, "hanger", SILVER, {11: 90}, "hook 4: nothing left on it", size=280)
    s.lib(64, 0, BUILTINS[64], None)
    s.pic(66, 0, "credits: A$AP ROCKY", masthead("A$AP", "ROCKY", "white", "violet", 0, 154), {11: 110}, text="A$AP ROCKY", look="credit", least=0.7)
    s.pic(67, 1.9, "the thread starts to tie itself", brand.knot_partial(0.55, "purple") + m.segs([((-EDGE, -250), (EDGE, -250))], "purple"), {11: 80}, look="logo:tying")
    tied = brand.knot("white", size=470, y=10, budget=76)
    s.pic(68, 0, "THE LAST KICK: tied off, and the knot is the A-Knot", tied + m.segs([((-EDGE, -300), (EDGE, -300))], "purple"), {11: 60}, look="logo:tied off")
    s.dark(bar(68, 1.9), "dark")


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures, which some of these are)
    s = Score(slots(lyrics)[0])
    for part in (_intro, _hook_1, _verse_1, _hook_2, _verse_2, _loom, _peak, _unpicked):
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show, checked and timed."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    print(slot_report())
