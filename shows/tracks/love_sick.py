"""Love$ick, Mura Masa with A$AP Rocky: a heart with a temperature, washed up on a steel-drum island.

    .venv/bin/python -m shows.tracks.love_sick             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.love_sick --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.love_sick --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.love_sick --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/love-sick.mp3, 192.160 s decoded, the row's own length)
  Tempo    Combs over the kick, the clap and the hats each fit 89.00 BPM. (The beat tracker said 118.7: it was counting the dotted kick.)
  Bar one  0.826 s, so bar n starts at 0.826 + 2.6966 n. The combs alone put a beat at 0.152 s; the bar line is the beat after it, because
           that is where the low end hits: within 20 ms at bars 1, 17, 23, 25, 29, 41, 61 and 65 (its slope reads 60-90 ms late at 21, 45
           and 53, though the kick folded over the section is on the beat). It is also where the clap falls on 2 and 4, where
           the bass opens its two-bar round, and where the last note stops: bar 69 to the tick (186.9 s). A tail rings to 188.5 s.
  Drums    One two-bar pattern from bar 21 on, read by folding the bars over each other. Kicks on beats 0, .75, 1.75, 2, 2.25, 3.25, 3.75, then
           .5, 1.25, 1.75, 2, 3.5; claps on 1 and 3. That is GROOVE, and the lists here change on those hits, not on even eighths.
  Holes    No kick or bass in bars 5-20 or 37-44. The hats stop on beat 2 of bars 20 and 44 and nothing but a sliding voice is left: the two
           real drops are 21 and 45. In 13, 37 and 65 a chord falls like a glider and settles on beat 1: `glide`.
  Voice    A line starts 0.05-0.25 s after the time the lyrics page's own timings give (a sample checked on spectrograms, and the
           refrains by taking one turn of the loop from another). The title's vowel is on about beat 3.05 in bars 53, 55, 57, 59, 65 and 67.
           Not certain: bars 18, 41 and 43, where the pads cover it (a quarter to half a beat), and any word inside a rapped line.

  bars     what is heard                      what is seen
  0        a voice, asking nicely             a sundae, for its cherry; dark
  1-4      steel pans, a soft kick            DROP. The island: 36 on the thermometer, a steel pan, a palm beach (built-in)
  5-12     verse 1, no drums                  COLD, mint and white: snow on the palm, a penguin down a slope, a coconut with a straw, sweets in
                                              wrappers, stepping stones, a cross crab, sand running out, a hut with nobody home, a hammock
  13-20    the refrain spoken over pads       HAZE ONLY, but for the title: a glider falls, a lighthouse waits, two beams lean and miss. RISER
  21-28    DROP 1                             38. The heart is ill; on the hospital monitor it gets up and dances
  29-36    verse 2, full drums                DROP. White and coral: a parcel, a flat battery, the sun in shades, a snapshot, a heart factory, two
                                              rivals, watching eyes, a plug pulled out, Italy, a fan, a stamp, a card snapped, a frog, a lime
  37-44    the drums stop, sung to            CORAL: three is a crowd, boxing gloves, a dancer (built-in), shorts on a line, a message in a
                                              bottle; the title on a wristband and on the monitor's own line. RISER
  45-52    DROP 2, the loudest bars           PEAK, THE ONLY RAINBOW. The thermometer bursts, and everything on the island dances
  53-60    the title, four times              DROP. Coral and mint: the heart goes dizzy, gets an ice bag, rows home
  61-68    pans alone, then the title twice   DROP, small. Mint: a ring for each note of the pan solo; 37 again; the credits; well

THE MOTIF is the thermometer: 36, then 5 in the snow, 38, 39, 40 and over the top, and 37 at the end. What follows is as hot as it says.
THE LEAD is the heart. It is on the monitor when it dances, in the hammock when it is worn out, and the ending is its face, well again.
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints the title ten ways (nine sung, one for the peak). The $ always stands out in a colour of its own.
COLOUR: mint (green and cyan) is well, coral (red, with a little violet) is ill, white is the ward. Three at most, but for PEAK to CALM.
TYPE: Futural leaning to the right by a quarter, everywhere. Its frames only ever bend: a word that turns reads backwards.
NOT the other island and heart shows: the lists play this song's own drum part, and every picture is drawn for it.
WORDS: the page is optional, read at runtime; WORDS lets four plain words through by digest. Pictures and times are the same without it.
Lines about medicine, weapons or bed get sweets in wrappers, a crab, stepping stones, washing. No size pulse anywhere.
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

TITLE = "Love$ick"
ARTIST = "Mura Masa, A$AP Rocky"
AUDIO = "music/love-sick.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "love-sick-lyrics.txt"
DURATION = 192.16

BPM = 89.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.826
END = 69                                      # the last note stops on this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "asking nicely"), (1, "the island"), (5, "verse 1: cold"), (13, "refrain: haze"), (17, "refrain: hats"), (21, "drop 1: 38"),
            (29, "verse 2: ward"), (37, "three is a crowd"), (41, "refrain: 39"), (45, "drop 2: RAINBOW"), (53, "the title"), (61, "pan solo"), (65, "well again"))
DROPS = (1, 21, 29, 45, 53, 61)
PEAK, CALM = 45, 53                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("love-sick")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {3: ("prog:animation_a:35", 6), 39.25: ("prog:animation_b:3", 5)}       # bar: (a palm beach / a dancer, how many beats)
WORD = "LOVE$ICK"
MAKER, GUEST = "MURA MASA", "A$AP ROCKY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

MINT, FROST, CORAL, WARD, BLUSH = ("green", "cyan", "white"), ("cyan", "white", "green"), ("red", "white", "purple"), ("white", "red", "cyan"), ("red", "purple", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  refrain: 39' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((-1, 3.0),
          (5, 0.8), (5, 2.7), (6, 0.9), (7, 0.7), (7, 2.6), (8, 0.6), (9, 0.6), (10, 0.5), (11, 0.4), (11, 2.6), (12, 0.6), (12, 2.6),
          (13, 0.3), (14, 0.9), (15, 0.4), (16, 0.9), (17, 0.6), (18, 0.8),
          (20, 3.0), (22, 0.2), (23, 0.2), (24, 0.1), (25, 0.2), (26, 0.2), (27, 0.2), (28, 0.2),
          (28, 3.6), (29, 1.3), (29, 3.3), (30, 3.3), (31, 1.5), (31, 3.5), (33, 0.0), (34, 0.0), (34, 3.9), (36, 0.1),
          (37, 1.1), (38, 1.0), (39, 1.1), (40, 1.1),
          (41, 0.2), (41, 2.6), (43, 0.2), (43, 2.6),
          (45, 0.1), (46, 0.2), (47, 0.2), (48, 0.2), (49, 0.2), (50, 0.2), (51, 0.2), (52, 0.2),
          (53, 0.1), (53, 2.6), (55, 0.1), (55, 2.6), (57, 0.1), (57, 2.6), (59, 0.1), (59, 2.6),
          (65, 2.6), (67, 2.6))
SUNG = 3.0                                    # the beat the title's vowel falls on, from bar 41 to the end

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {1: (-1, "e272deecde72"), 8: (-1, "283bb9deef02"), 27: (-1, "686f746a95b6"), 33: (1, "e12f02057977")}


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


def _hrt(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0) -> list:
    """The heart, eleven points."""
    pts = [(0, -88), (-80, 2), (-92, 40), (-62, 76), (-26, 72), (0, 42), (26, 72), (62, 76), (92, 40), (80, 2), (0, -88)]
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [[x + s * (px * c - py * n), y + s * (px * n + py * c)] for px, py in pts]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _patient(k: int = 0) -> list:
    """The heart, ill: 0 a thermometer in its mouth, 1 an ice bag on its head, 2 its eyes going round, 3 well again."""
    k %= 4
    out = [(0, _hrt(0, -8 if k == 1 else 0, 0.9))]
    if k == 3:
        return out + [(1, _arc(s * 32, 16, 13, 14, 180, 0, 4)) for s in (-1, 1)] + [(1, _arc(0, -8, 30, 26, 200, 340, 6))] + \
            [(2, [[s * 58, -4], [s * 44, -4]]) for s in (-1, 1)] + [(2, [[x, y - 14], [x, y + 14]]) for x, y in ((-88, 88), (92, 86))] + [(2, [[x - 14, y], [x + 14, y]]) for x, y in ((-88, 88), (92, 86))]
    stick = [(1, [[6, -22], [74, 14], [80, 2], [12, -34], [6, -22]]), (2, [[14, -26], [54, -5]])]
    if k == 2:
        return out + [(1, [[x + s * p[0], p[1] + 20] for p in icons._coil(1.3, 3, 19, 8)]) for x, s in ((-34, 1), (34, -1))] + \
            [(2, [[-28, -26], [-16, -18], [-4, -28], [8, -18], [20, -26]])] + [(2, _arc(0, 20, 112, 90, a, a + 30, 3)) for a in (-20, 170)]
    face = [(1, [[s * 46, 14], [s * 22, 24]]) for s in (-1, 1)] + [(1, [[s * 40, 4], [s * 28, 4]]) for s in (-1, 1)] + [(1, [[-22, -24], [6, -22]])]
    if k == 0:
        return out + face + stick + [(2, [[s * 62, -4], [s * 50, 4]]) for s in (-1, 1)]
    bag = [(2, [[-40, 42], [-50, 66], [-30, 84], [-8, 88], [-12, 100], [16, 100], [12, 88], [34, 82], [48, 64], [38, 42]]), (2, [[-10, 88], [12, 88]])]
    return out + face + stick + bag + [(2, [[x, y], [x - 6, y - 14], [x + 6, y - 14], [x, y]]) for x, y in ((-88, 60), (90, 58))]


def _monitor(k: int = 0) -> list:
    """The heart on the hospital monitor, dancing between two beats of its own trace: left, right, a jump, a high kick."""
    k %= 4
    y, lean = ((8, 14), (8, -14), (26, 0), (12, 30))[k]
    screen = [(2, [[-100, -58], [-100, 68], [-88, 80], [88, 80], [100, 68], [100, -58], [-100, -58]]), (2, [[-24, -58], [-34, -88], [34, -88], [24, -58]])]
    trace = [(1, [[s * 94, -10], [s * 80, -10], [s * 70, 26], [s * 60, -34], [s * 52, -10]]) for s in (-1, 1)]
    legs = {0: ([[-10, -26], [-22, -44], [-34, -44]], [[10, -26], [16, -36], [32, -30]]), 1: ([[-10, -26], [-16, -36], [-32, -30]], [[10, -26], [22, -44], [34, -44]]),
            2: ([[-10, -6], [-30, -18], [-20, -34]], [[10, -6], [30, -18], [20, -34]]), 3: ([[6, -26], [0, -42], [-14, -44]], [[20, -20], [36, -10], [48, 8]])}[k]
    arms = {0: ([[-30, 14], [-44, 34]], [[30, 6], [44, -8]]), 1: ([[-30, 6], [-44, -8]], [[30, 14], [44, 34]]),
            2: ([[-32, 34], [-44, 58]], [[32, 34], [44, 58]]), 3: ([[-34, 6], [-46, 28]], [[24, 34], [36, 52]])}[k]
    return screen + trace + [(0, _hrt(0, y, 0.37, lean))] + [(0, s) for s in legs + arms]


def _gauge(k: int = 0) -> list:
    """The island's wall thermometer: 0 nearly nothing, 1 normal, 2 high, 3 higher, 4 over the top."""
    k %= 5
    top = (-34, -6, 28, 56, 74)[k]
    out = [(2, [[-42, -98], [-42, 74], [-26, 92], [26, 92], [42, 74], [42, -98], [-42, -98]] if k < 4 else
            [[-26, 92], [-42, 74], [-42, -98], [42, -98], [42, 74], [26, 92]]),
           (0, [[-7, -48], [-7, 64], [0, 72], [7, 64], [7, -48]] if k < 4 else [[-7, -48], [-7, 66]]), (0, _arc(0, -64, 17, 17, 70, 430, 9)),
           (1, [[-2, -64], [-2, top], [3, top], [3, -64]])] + [(0, [[18, y], [30, y]]) for y in (-34, -6, 28, 56)]
    if k == 4:
        out += [(0, [[7, -48], [7, 66]])] + [(1, _arc(s * r / 2, 74, r / 2, h, 180 if s > 0 else 0, 10 if s > 0 else 170, 5)) for r, h in ((56, 40), (104, 24)) for s in (-1, 1)] + [(1, [[0, 78], [0, 118]])]
    return out


def _pan(k: int = 0) -> list:
    """A steel pan and two sticks: 0 the left one down, 1 the right one, 2 both up, a note ringing off it."""
    k %= 3
    out = [(0, _arc(0, 4, 96, 40, 180, 540, 14)), (0, [[-96, 4], [-88, -34], [-54, -66], [0, -78], [54, -66], [88, -34], [96, 4]]),
           (2, _arc(-46, 4, 26, 13, 0, 360, 6)), (2, _arc(46, 4, 26, 13, 0, 360, 6)), (2, _arc(0, 24, 20, 8, 0, 360, 5))]
    for side, down in ((-1, k == 0), (1, k == 1)):
        tip = (side * 46, 16) if down else (side * 40, 56)
        out += [(1, [[tip[0], tip[1]], [side * 98, tip[1] + 48]]), (1, _arc(tip[0], tip[1], 8, 8, 0, 360, 4))]
    if k == 2:
        return out + [(1, _arc(0, 34, r, r * 0.7, 60, 120, 3)) for r in (60, 84)]
    x = (-46, 46)[k]
    return out + [(1, _ray(x, 16, d, 18, 38)) for d in ((100, 140), (80, 40))[k]]


def _fronds(x: float, y: float, s: float = 1.0) -> list:
    return [[[x, y], [x + s * a, y + s * b], [x + s * c, y + s * d]] for a, b, c, d in
            ((-34, 34, -78, 18), (-10, 44, -46, 54), (22, 46, 56, 50), (40, 26, 74, -2), (-36, 6, -62, -24), (30, 2, 44, -30))]


def _palm(k: int = 0) -> list:
    """A palm on its island: 0 on a quiet sea, 1 with snow coming down, 2 the wind in it, 3 the sun going down behind it."""
    k %= 4
    lean = (0, 0, 14, 0)[k]
    x, y = 18 + lean, 34
    out = [(1, _arc(0, -78, 72, 20, 180, 0, 6)), (0, [[-14, -62], [-6, -20], [6 + lean / 2, 14], [x - 5, y]]), (0, [[4, -60], [10, -20], [20 + lean / 2, 12], [x + 5, y - 4]]),
           *[(0, s) for s in _fronds(x, y, 1.1)], (2, _arc(x + 14, y - 12, 8, 8, 0, 360, 5)),
           (1, [[-100, -84], [-86, -92], [-72, -84], [-58, -92], [58, -92], [72, -84], [86, -92], [100, -84]][::1 if k % 2 else -1])]
    if k == 1:
        flakes = [(-84, 78), (-70, -6), (88, 82), (84, -20)]
        out = out[:-1] + [(2, _ray(a, b, d, -11, 11)) for a, b in flakes for d in (30, 90, 150)]
    if k == 3:
        out += [(2, _arc(-52, -58, 34, 34, 180, 0, 6))] + [(2, _ray(-52, -58, d, 44, 60)) for d in (40, 90, 140)]
    return out


def _sundae(k: int = 0) -> list:
    """A sundae and its cherry, which has just landed on the second step."""
    y = (92, 76)[k % 2]
    out = [(0, [[-60, 4], [-46, -36], [-12, -60], [-10, -84], [-38, -96], [38, -96], [10, -84], [12, -60], [46, -36], [60, 4], [-60, 4]]),
           (2, _arc(-28, 6, 27, 30, 180, 0, 5)), (2, _arc(28, 6, 27, 30, 180, 0, 5)), (2, _arc(0, 34, 27, 28, 200, -20, 6)), (1, _arc(0, y, 14, 13, 90, 450, 8)), (1, [[0, y + 12], [6, y + 21], [20, y + 24]])]
    return out + ([(1, _ray(0, 76, d, 24, 40)) for d in (150, 180, 0, 30)] if k % 2 else [])


def _penguin(k: int = 0) -> list:
    """A penguin: 0 standing, 1 on its side, rolling down a slope, 2 head over heels, further down."""
    k %= 3
    bird = [(0, [[-30, -80], [-46, -36], [-42, 14], [-30, 54], [0, 78], [30, 54], [42, 14], [46, -36], [30, -80], [-30, -80]]), (2, _arc(0, -28, 27, 44, 90, 450, 9)),
            (0, [[-42, 14], [-68, -22], [-48, -20]]), (0, [[42, 14], [68, -22], [48, -20]]), (1, [[-10, 38], [10, 38], [0, 24], [-10, 38]]),
            (2, _arc(-13, 50, 4, 4, 0, 360, 4)), (2, _arc(13, 50, 4, 4, 0, 360, 4)), (1, [[-34, -88], [-8, -88]]), (1, [[34, -88], [8, -88]])]
    if k == 0:
        return bird
    x, y, turn = ((-26, 26, -80), (34, -4, -205))[k - 1]
    return _all(bird, scale=0.62, turn=turn, dx=x, dy=y) + [(2, [[-100, -8], [100, -96]]), (1, _arc(x, y, 72, 72, 60, 120, 4)), (1, _arc(x, y, 86, 86, 70, 110, 3))]


def _coconut(k: int = 0) -> list:
    """Half a coconut with a straw and a paper umbrella; on the second step it is nearly finished."""
    out = [(0, _arc(0, 4, 74, 88, 180, 360, 11)), (0, _arc(0, 4, 74, 20, 0, 360, 12)), (1, [[14, -4], [34, 74], [66, 84]]), (1, [[22, -4], [40, 68], [68, 77]]),
           (2, [[-22, 2], [-42, 74]]), (2, [[-84, 46], [-68, 72], [-38, 86], [-8, 82], [6, 66], [-84, 46]]), (2, [[-42, 84], [-58, 54]]), (2, [[-42, 84], [-26, 60]])]
    return out + ([(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((40, 14), (54, 28))] if k % 2 else [(1, [[x, -34], [x + 5, -40]]) for x in (-30, -4, 24)])


def _sweets(k: int = 0) -> list:
    """Two boiled sweets in twisted wrappers and a lollipop."""
    k %= 2

    def wrapped(x, y, turn):
        return _all([(0, _arc(0, 0, 27, 27, 0, 360, 8)), (1, [[-27, 0], [-58, 19], [-50, 0], [-58, -19], [-27, 0]]), (1, [[27, 0], [58, 19], [50, 0], [58, -19], [27, 0]]),
                     (2, [[-10, 20], [2, 6], [-6, -6], [6, -21]])], turn=turn, dx=x, dy=y)
    lolly = [(0, _arc(48, 44, 36, 36, 0, 360, 10)), (1, [[48 + p[0], 44 + p[1]] for p in icons._coil(1.6, 3, 26, 9, k * 2)]), (2, [[42, 8], [24, -78]])]
    return wrapped(-42, 56 - 6 * k, 24 - 40 * k) + wrapped(-36, -42 + 6 * k, -28 + 44 * k) + lolly


def _stones(k: int = 0) -> list:
    """The heart on legs crossing water on stepping stones: on the second one, then on the third."""
    k %= 2
    at = ((-74, -74, 24), (-20, -46, 21), (30, -14, 18), (70, 16, 14))
    out = [(2, _arc(x, y, r, r * 0.42, 0, 360, 8)) for x, y, r in at]
    x, y, _ = at[1 + k]
    out += [(0, _hrt(x, y + 58, 0.36)), (0, [[x - 8, y + 30], [x - 12, y + 14], [x - 5, y + 2]]), (0, [[x + 8, y + 30], [x + 22, y + 22], [x + 20, y + 10]])]
    return out + [(1, [[a, b], [a + 12, b + 7], [a + 24, b]]) for a, b in ((20, -72), (62, -44), (-92, -30), (-52, 2 - 12 * k))]


def _crab(k: int = 0) -> list:
    """A cross crab: 0 squaring up, claws open, 1 both claws snapped."""
    k %= 2
    out = [(0, _arc(0, -26, 56, 32, 0, 360, 10)), (1, [[-16, -38], [0, -30], [16, -38]])]
    for s in (-1, 1):
        out += [(0, [[s * 14, 4], [s * 18, 26]]), (1, _arc(s * 19, 34, 8, 8, 0, 360, 4)), (1, [[s * 34, 48], [s * 10, 40]]),
                *[(0, [[s * a, -46], [s * (a + 26), -56], [s * (a + 32), -84]]) for a in (26, 48)], (0, [[s * 50, -10], [s * 80, 10], [s * 74, 34]])]
        claw = _arc(s * 72, 60, 27, 27, (118 if s > 0 else 95), (118 if s > 0 else 95) + 328, 8) if k else _arc(s * 72, 60, 27, 27, (125 if s > 0 else 105), (125 if s > 0 else 105) + 290, 7)
        out.append((0, claw + ([[s * 72, 56], claw[0]] if not k else [])))
    return out


def _sandglass(k: int = 0) -> list:
    """An hourglass standing on the beach: 0 half way, 1 the last grains going."""
    k %= 2
    a, b = ((38, 26), (14, 46))[k]
    return [(0, [[-46, 78], [-46, 58], [-8, 4], [-8, -4], [-46, -58], [-46, -78], [46, -78], [46, -58], [8, -4], [8, 4], [46, 58], [46, 78], [-46, 78]]), (2, [[-60, 90], [60, 90], [60, 78], [-60, 78], [-60, 90]]),
            (2, [[-60, -90], [60, -90], [60, -78], [-60, -78], [-60, -90]]), (1, [[-a * 0.72, a + 6], [a * 0.72, a + 6], [0, 6], [-a * 0.72, a + 6]]), (1, [[-38, -74], [0, -74 + b], [38, -74]]), (1, [[0, 2], [0, -70 + b]]),
            (2, [[-100, -92], [-76, -84], [-66, -92]]), (2, [[100, -92], [78, -84], [66, -92]])]


def _hut(k: int = 0) -> list:
    """A beach hut on stilts with nobody in it: 0 shut, the moon up, 1 the door left open, steps going away."""
    k %= 2
    out = [(0, [[-92, 14], [-14, 84], [14, 84], [92, 14], [-92, 14]]), (0, [[-68, 14], [-68, -48], [68, -48], [68, 14]]), (0, [[-56, -48], [-56, -92]]), (0, [[56, -48], [56, -92]]),
           *[(2, [[x, 14], [x * 0.55, 62]]) for x in (-54, -18, 18, 54)], (1, _rect(14, 12, 40, -14)), (1, [[40, -2], [40, -26]])]
    if k:
        return out + [(1, [[-40, -48], [-40, 2], [-10, 2], [-10, -48]]), (1, [[-40, 2], [-62, -10], [-62, -62], [-40, -48]]), *[(2, [[x, y], [x + 11, y]]) for x, y in ((-24, -66), (-4, -78), (18, -90))]]
    return out + [(1, _rect(15, 25, -25, -23)), (1, _arc(-14, -23, 2, 2, 0, 360, 3)), (2, _arc(74, 84, 18, 18, 60, 300, 7) + _arc(82, 84, 12, 15, 290, 70, 4))]


def _hammock(k: int = 0) -> list:
    """A hammock between two palms: 0 the heart asleep in it, 1 two hearts, 2 one heart, well, the sun up."""
    k %= 3
    out = []
    for s in (-1, 1):
        out += [(0, [[s * 96, -92], [s * 84, -20], [s * 86, 44]]), *[(0, [[s * 86, 44], [s * 86 + a, 44 + b], [s * 86 + c, 44 + d]]) for a, b, c, d in
                                                                  ((-s * 22, 24, -s * 48, 14), (-s * 6, 30, -s * 24, 46), (s * 12, 24, s * 26, 6))]]
    out.append((2, _arc(0, 20, 85, 62, 180, 360, 9)))
    if k == 1:
        return out + [(1, _hrt(-25, 2, 0.33, 12)), (1, _hrt(27, 4, 0.33, -12))]
    out.append((1, _hrt(0, 2, 0.46, (14, 0, 0)[k])))
    if k == 0:
        return out + [(2, [[x, y + r], [x + r, y + r], [x, y], [x + r, y]]) for x, y, r in ((16, 46, 12), (30, 68, 16))]
    return out + [(2, _arc(0, 84, 15, 15, 0, 360, 8))] + [(2, _ray(0, 84, d, 22, 34)) for d in (30, 90, 150, 210, 330)]


def _castle(k: int = 0) -> list:
    """A sandcastle, a bucket and a spade; then a bigger castle, flags up."""
    if k % 2:
        wall = [[-92, -84], [-92, 24], [-76, 24], [-76, 12], [-60, 12], [-60, 24], [-44, 24], [-44, -12], [-24, -12], [-24, 56], [-8, 56], [-8, 44], [8, 44], [8, 56], [24, 56], [24, -12], [44, -12], [44, 24], [60, 24], [60, 12],
                [76, 12], [76, 24], [92, 24], [92, -84], [-92, -84]]
        return [(0, wall), (1, [[-15, -84], [-15, -58], [0, -46], [15, -58], [15, -84]]), *[(2, [[x, y], [x, y + 36], [x + 24, y + 27], [x, y + 18]]) for x, y in ((0, 44), (-68, 14), (68, 14))]]
    wall = [[-98, -70], [-88, 4], [-74, 4], [-74, -8], [-58, -8], [-58, 4], [-42, 4], [-42, -8], [-26, -8], [-26, 4], [-12, 4], [-2, -70], [-98, -70]]
    return [(0, wall), (2, [[-50, -8], [-50, 38], [-26, 28], [-50, 18]]), (1, [[18, -28], [26, -74], [62, -74], [70, -28], [18, -28]]), (1, _arc(44, -28, 26, 34, 180, 0, 6)), (2, [[86, -84], [86, 10]]), (2, [[76, 10], [96, 10]]),
            (2, [[78, -52], [78, -78], [86, -92], [94, -78], [94, -52], [78, -52]])]


def _sprout(k: int = 0) -> list:
    """A coconut in the sand with one green shoot; then the whole palm it grows into, and how high it got."""
    if k % 2:
        return [(role, s) for role, s in _palm(0)[:9]] + [(1, [[-78, -60], [-78, 70]]), (1, [[-90, 54], [-78, 72], [-66, 54]]), *[(2, [[-78, y], [-66, y]]) for y in (-60, -30, 0, 30)]]
    return [(2, _arc(0, -52, 40, 32, 0, 360, 11)), (1, [[-100, -76], [-60, -68], [60, -68], [100, -76]]), (0, [[4, -22], [2, 10], [10, 40]]), (0, [[10, 40], [34, 72], [66, 74], [44, 48], [10, 40]]), (0, [[4, 14], [-20, 46], [-52, 46], [-32, 20], [4, 14]]),
            (2, [[-14, -48], [-8, -42]]), (2, [[10, -48], [16, -42]])]


def _parcel(k: int = 0) -> list:
    """A parcel with a heart coming out of it, higher on the second step."""
    y = (24, 48)[k % 2]
    out = [(2, [[-62, -20], [-54, -92], [54, -92], [62, -20], [-62, -20]]), (1, [[0, -20], [0, -92]]), (1, [[-58, -56], [58, -56]]), (0, _hrt(0, y, 0.52))]
    lid = _all([(2, [[-70, -8], [70, -8], [70, 10], [-70, 10], [-70, -8]]), (1, [[0, 10], [-22, 26], [-28, 12], [0, 10], [22, 26], [28, 12], [0, 10]])], scale=0.66, turn=(-34, -52)[k % 2], dx=74, dy=(10, 34)[k % 2])
    return out + lid + [(1, _ray(0, y, d, 58, 74)) for d in ((100, 140, 175) if k % 2 else (120, 160))]


def _battery(k: int = 0) -> list:
    """A battery: 0 two bars left, 1 the last one going, and a warning light."""
    k %= 2
    out = [(0, _rect(80, 42, -8, 0)), (0, [[72, 18], [88, 18], [88, -18], [72, -18]])]
    if not k:
        return out + [(1, _rect(15, 28, x, 0)) for x in (-62, -24)] + [(2, [[36, 28], [18, -2], [36, -2], [24, -30]])]
    return out + [(1, _rect(6, 28, -72, 0)), (2, [[8, 74], [-6, 52], [22, 52], [8, 74]]), (2, [[-34, -2], [-10, 14], [10, -14], [36, 6]]), *[(1, _ray(-72, 0, d, 50, 70)) for d in (70, 100, 250, 280)]]


def _shades(k: int = 0) -> list:
    """The sun in sunglasses, its rays a notch round at the second step."""
    turn = (0, 18)[k % 2]
    out = [(0, _arc(0, 0, 56, 56, 90, 450, 14)), *[(1, _ray(0, 0, 36 * i + turn, 68, (98, 84)[i % 2])) for i in range(10)], (2, [[-50, 20], [50, 20]])]
    out += [(2, [[s * 44, 20], [s * 40, 0], [s * 24, -6], [s * 10, 2], [s * 7, 20]]) for s in (-1, 1)]
    return out + [(1, _arc(0, -14, 26, (12, 20)[k % 2], 200, 340, 5))]


def _snapshot(k: int = 0) -> list:
    """Two snapshots of last summer: a palm and a low sun, then the two hearts that were there."""
    k %= 2
    back = _all([(2, _rect(56, 66))], turn=(16, -14)[k], dx=(26, -26)[k], dy=6)
    inside = [(0, [[-14, -26], [-6, 2], [8, 22]]), *[(0, s) for s in _fronds(8, 22, 0.42)[:4]], (1, _arc(26, -26, 14, 14, 180, 0, 5)), (1, [[-44, -26], [44, -26]])] if not k else \
        [(1, _hrt(-18, 12, 0.24, 10)), (1, _hrt(18, 12, 0.24, -10)), (0, [[-44, -22], [-22, -14], [0, -22], [22, -14], [44, -22]])]
    return back + _all([(2, _rect(62, 74)), (2, _rect(50, 50, 0, 14)), *_all(inside, dy=14)], turn=(-6, 6)[k], dx=(-12, 12)[k], dy=-6)


def _factory(k: int = 0) -> list:
    """A factory with a saw-tooth roof, hearts coming out of its chimney."""
    k %= 2
    out = [(0, [[-96, -88], [-96, -6], [-62, 20], [-62, -6], [-28, 20], [-28, -6], [6, 20], [6, -88], [-96, -88]]), (0, [[20, -88], [26, 30], [54, 30], [60, -88], [20, -88]]), (2, [[24, 14], [56, 14]]),
           (2, _rect(11, 11, -72, -42)), (2, _rect(11, 11, -30, -42))]
    return out + [(1, _hrt(x, y, s, t)) for x, y, s, t in (((42, 58, 0.2, 0), (68, 92, 0.26, -14)) if k else ((40, 50, 0.16, 0), (56, 82, 0.23, 12)))]


def _rivals(k: int = 0) -> list:
    """Two hearts turned against each other: 0 glaring, a bolt between them, 1 pushed apart, the bolt longer."""
    k %= 2
    d = (52, 60)[k]
    out = [(1, [[8, 60 + 24 * k], [-12, 8], [8, 8], [-8, -52 - 24 * k]])]
    for s in (-1, 1):
        x = s * d
        out += [(0 if s < 0 else 2, _hrt(x, 0, (0.46, 0.4)[k], s * (6, 16)[k])), (1, [[x - 18, 20 - s * 6], [x - 3, 20 - s * 0]]), (1, [[x + 3, 20 + s * 0], [x + 18, 20 + s * 6]]), (1, [[x - 10, -10], [x + 10, -10]])]
    return out


def _watched(k: int = 0) -> list:
    """Four eyes in the dark, all looking one way, then the other."""
    x = (-9, 9)[k % 2]
    out = []
    for cx, cy, s in ((-50, 44, 1.0), (48, 56, 0.9), (-36, -44, 0.9), (54, -34, 1.05)):
        out += [(0, [[cx - 44 * s, cy], [cx - 18 * s, cy + 22 * s], [cx + 18 * s, cy + 22 * s], [cx + 44 * s, cy], [cx + 18 * s, cy - 20 * s], [cx - 18 * s, cy - 20 * s], [cx - 44 * s, cy]]),
                (1, _arc(cx + x, cy, 13 * s, 14 * s, 0, 360, 7))]
    return out


def _plug(k: int = 0) -> list:
    """A heart on a flex, its plug coming out of the wall: 0 half out, 1 right out, sparks."""
    k %= 2
    x = (22, -4)[k]
    plug = [(0, [[x + 14, 26], [x - 12, 26], [x - 24, 12], [x - 24, -12], [x - 12, -26], [x + 14, -26], [x + 14, 26]]), (2, [[x + 14, 12], [x + 34, 12]]), (2, [[x + 14, -12], [x + 34, -12]])]
    socket = [(0, _rect(21, 40, 78, 0)), (2, [[66, 14], [66, 6]]), (2, [[66, -6], [66, -14]])]
    lead = [(0, [[x - 24, 0], [x - 44, -4], [-60, -34], [-74, -20]]), (1, _hrt(-66, 24, 0.36, 10))]
    return plug + socket + lead + ([(1, [[34, a], [44, a + b], [54, a]]) for a, b in ((30, 14), (0, 10), (-32, -14))] if k else [])


def _italy(k: int = 0) -> list:
    """The boot of Italy with its two islands; a heart lands on the capital."""
    boot = [[-78, 64], [-62, 84], [-24, 94], [12, 92], [16, 78], [-6, 66], [-4, 50], [18, 26], [44, 2], [70, -20], [62, -30], [44, -20], [50, -42], [40, -64], [28, -68], [32, -46], [20, -26], [-6, -8], [-28, 14], [-40, 38], [-58, 44], [-74, 38], [-78, 64]]
    y = (44, 26)[k % 2]
    return [(0, boot), (0, [[24, -76], [-14, -70], [-8, -82], [12, -94], [24, -76]]), (0, [[-56, 2], [-42, 4], [-42, -30], [-56, -34], [-56, 2]]), (1, _hrt(-8, y, 0.2)), (1, _ray(-8, 8, 200, 14, 30)), (1, _ray(-8, 8, 330, 14, 30))] + \
        ([(2, _arc(-8, 8, 24, 9, 180, 360, 5))] if k % 2 else [])


def _lacefan(k: int = 0) -> list:
    """A lace fan, half open and then wide, a flower at its hinge."""
    a = (52, 14)[k % 2]
    out = [(0, _arc(0, -56, 132, 132, a, 180 - a, 9)), (2, _arc(0, -56, 100, 100, a, 180 - a, 8)), (0, _arc(0, -56, 44, 44, a, 180 - a, 5))]
    out += [(0, _ray(0, -56, a + (180 - 2 * a) * i / 6, 8, 132)) for i in range(7)]
    return _all(out, scale=0.78, dy=-4) + [(1, [[r * math.cos(t), -54 + r * math.sin(t)] for t, r in ((math.pi * i / 5, (22, 10)[i % 2]) for i in range(11))])]


def _hopper(k: int = 0) -> list:
    """A little plane over the sea to the next island: setting off, then nearly there."""
    x, y, t = ((-52, 44, 12), (22, 52, -14))[k % 2]
    plane = _all([(0, [[-54, 10], [-62, 34], [-48, 34], [-34, 12], [30, 12], [50, 2], [44, -10], [-44, -10], [-54, 10]]), (0, [[-10, 2], [-26, -26], [-12, -26], [12, 2]]), (2, [[24, 10], [34, 2]])], scale=0.72, turn=t, dx=x, dy=y)
    route = [(2, _arc(-10, -30, 88, 70, a, a + 14, 2)) for a in ((60, 34, 8) if not k % 2 else (172, 146, 120))]
    isle = [(1, _arc(64, -72, 32, 14, 180, 0, 5)), (1, [[60, -60], [66, -34], [74, -18]]), *[(1, s) for s in _fronds(74, -18, 0.34)[:4]], (0, [[-100, -74], [-80, -82], [-60, -74], [-40, -82], [-20, -74], [0, -82], [20, -74]])]
    return plane + route + isle


def _entry(k: int = 0) -> list:
    """An entry stamp with a plane in it; pressed again, the other way round, on the second step."""
    k %= 2
    plane = [[38, 0], [8, 6], [-8, 34], [-16, 34], [-10, 6], [-28, 6], [-36, 16], [-42, 16], [-38, 0], [-42, -16], [-36, -16], [-28, -6], [-10, -6], [-16, -34], [-8, -34], [8, -6], [38, 0]]
    out = [(0, _arc(-14, 6, 74, 74, 0, 360, 16)), (0, _arc(-14, 6, 58, 58, 20, 380, 13)), (1, [[p[0] - 14, p[1] + 6] for p in plane]), *[(2, [[56, y], [72, y + 7], [86, y - 3], [100, y + 4]]) for y in (28, 4, -20)]]
    return _all(out, turn=(12, -10)[k])


def _card(k: int = 0) -> list:
    """A bank card: 0 struck out, 1 snapped in two."""
    if k % 2:
        half = [(0, [[-6, 58], [-92, 58], [-92, -58], [-14, -58], [2, -20], [-14, 14], [-6, 58]]), (2, [[-92, 32], [-10, 32]]), (1, _rect(12, 10, -66, -2))]
        rest = [(0, [[6, 58], [92, 58], [92, -58], [-2, -58], [14, -20], [-2, 14], [6, 58]]), (2, [[4, 32], [92, 32]]), (1, [[30, -30], [78, -30]])]
        return _all(half, scale=0.9, turn=14, dx=-6, dy=-8) + _all(rest, scale=0.9, turn=-14, dx=8, dy=-6)
    return [(0, _rect(94, 60)), (2, [[-94, 34], [94, 34]]), (2, [[-94, 20], [94, 20]]), (0, _rect(13, 11, -66, -8)), *[(0, [[x, -38], [x + 28, -38]]) for x in (-80, -36, 8)], (1, [[-104, -74], [104, 78]]), (1, [[-104, 78], [104, -74]])]


def _frog(k: int = 0) -> list:
    """A frog on a lily pad: 0 sitting, 1 its cheeks puffed, singing."""
    k %= 2
    out = [(0, [[-58, 36], [-78, 8], [-70, -26], [-40, -46], [40, -46], [70, -26], [78, 8], [58, 36]]), (0, [[-20, 44], [20, 44]]), *[(0, _arc(s * 40, 48, 21, 21, 0, 360, 9)) for s in (-1, 1)],
           *[(2, [[s * 40 - 7, 48], [s * 40 + 7, 48]]) for s in (-1, 1)], (1, _arc(0, 12, 54, 30, 195, 345, 7)), (2, _arc(0, -66, 98, 22, 200, 500, 12))]
    return out + ([(0, _arc(s * 82, -8, 18, 20, 90 if s < 0 else -90, 270 if s < 0 else 90, 5)) for s in (-1, 1)] if k else [(0, [[s * 26, -46], [s * 36, -62], [s * 14, -62]]) for s in (-1, 1)])


def _lime(k: int = 0) -> list:
    """A wide glass with a wheel of lime on its rim; on the second step it is raised and tips."""
    out = [(0, [[-66, 46], [-58, 20], [-26, 4], [-14, -18], [-6, -28], [-6, -76], [-36, -90], [36, -90], [6, -76], [6, -28], [14, -18], [26, 4], [58, 20], [66, 46], [-66, 46]]), (2, [[-60, 30], [60, 30]]),
           (1, _arc(58, 58, 28, 28, 0, 360, 11)), *[(1, _ray(58, 58, d, -20, 20)) for d in (0, 60, 120)], (2, [[-10, 24], [-40, 92], [-56, 96]])]
    return _all(out, scale=0.94, turn=16, dy=4) + [(2, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((-84, 62), (-70, 82), (-96, 84))] if k % 2 else out


def _crowd(k: int = 0) -> list:
    """Two hearts close together, and a third one, small, out in the cold; at the second step it has turned away."""
    k %= 2
    out = [(0, _hrt(2, 24, 0.5, 12)), (0, _hrt(62, 14, 0.42, -14)), (2, _hrt(-72, -44, 0.26, (0, 24)[k]))]
    for x, y in ((2, 32), (62, 22)):
        out += [(1, [[x - 14, y], [x - 6, y]]), (1, [[x + 8, y], [x + 16, y]])]
    return out + [(1, _arc(2, 18, 14, 9, 200, 340, 3)), (1, _arc(62, 10, 12, 8, 200, 340, 3)), (2, [[-78, -40], [-74, -40]]), (2, [[-68, -40], [-64, -40]]),
                  (1, [[-104, -78], [104, -78]]), *([(2, [[x, y], [x + 5, y - 12]]) for x, y in ((-92, 2), (-72, 10), (-52, 2))] if k else [(2, _arc(-72, -8, 9, 9, 200, 0, 5)), (2, [[-68, -20], [-70, -24]])])]


def _gloves(k: int = 0) -> list:
    """A pair of boxing gloves: 0 up, 1 meeting in the middle with a bang."""
    k %= 2
    out = []
    for s in (-1, 1):
        glove = [(0 if s < 0 else 2, [[-18, -34], [-34, 0], [-34, 34], [-14, 54], [16, 54], [34, 36], [34, 4], [20, -34], [-18, -34]]), (1, [[-34, 10], [-14, 8], [-6, 24], [-16, 38]]),
                 (1, [[-20, -40], [22, -40], [24, -64], [-22, -64], [-20, -40]])]
        out += [(r, [[s * p[0], p[1]] for p in st]) for r, st in _all(glove, scale=(0.92, 0.84)[k], turn=(-14, -48)[k], dx=(-52, -46)[k], dy=(0, -10)[k])]
    return out + ([(1, _ray(0, 22, d, 34, 72)) for d in (60, 90, 120)] if k else [])


def _shorts(k: int = 0) -> list:
    """A pair of beach shorts pegged on a washing line, then the wind in them."""
    b = (0, 18)[k % 2]
    out = [(2, [[-104, 74], [-50, 66], [50, 66], [104, 74]]), (0, [[-48, 62], [48, 62], [64 + b, -44], [14 + b, -52], [2 + b * 0.4, 6], [-12 + b, -52], [-62 + b, -44], [-48, 62]]), (0, [[-48, 48], [48, 48]]),
           *[(2, [[x, 80], [x, 52]]) for x in (-38, 38)], (1, _hrt(-30 + b * 0.5, 8, 0.17)), (1, _hrt(34 + b * 0.5, 6, 0.17)), (2, [[-8, 48], [-14, 30]]), (2, [[4, 48], [10, 30]])]
    return out + ([(1, [[x, y], [x + 26, y + 3]]) for x, y in ((-102, 20), (-94, -6), (-104, -32))] if k % 2 else [])


def _bottle(k: int = 0) -> list:
    """A bottle in the sea with a heart in it: on one side of the wave, then the other."""
    k %= 2
    glass = [(0, [[-62, -24], [-68, 0], [-62, 24], [26, 24], [42, 10], [74, 10], [74, -10], [42, -10], [26, -24], [-62, -24]]), (2, [[74, 12], [92, 12], [92, -12], [74, -12]]), (1, _hrt(-20, 0, 0.21, -90)), (1, [[8, 14], [8, -14]])]
    sea = [[-100 + 20 * i, -46 + (12 if (i + k) % 2 else -4)] for i in range(11)]
    return _all(glass, turn=(28, 12)[k], dx=(-2, 4)[k], dy=(8, 14)[k]) + [(2, sea), (2, [[p[0] * 0.7 + 8, p[1] - 28] for p in sea[2:9]]), (1, [[-30, 74], [-22, 86], [-14, 74]] if k else [[24, 78], [32, 90], [40, 78]])]


def _rowing(k: int = 0) -> list:
    """The heart in a rowing boat, oars forward, then back."""
    k %= 2
    sea = [[-100 + 20 * i, -66 + (11 if (i + k) % 2 else -3)] for i in range(11)]
    a = (34, -34)[k]
    return [(0, [[-88, -8], [-60, -50], [54, -50], [90, -8], [-88, -8]]), (2, [[-76, -26], [78, -26]]), (1, _hrt((-4, 8)[k], 32, 0.44, (8, -10)[k])), (2, [[(-4, 8)[k] - 18, 40], [(-4, 8)[k] - 6, 40]]), (2, [[(-4, 8)[k] + 6, 40], [(-4, 8)[k] + 18, 40]]),
            (0, [[-a * 0.4, 14], [a, -44], [a * 1.7, -86]]), (0, [[a * 1.45, -70], [a * 1.95, -78], [a * 2.2, -98], [a * 1.6, -92], [a * 1.45, -70]]), (2, sea)]


MINE = {"feverish_heart": (_patient, 4, {11: 150}, "a heart with a thermometer in its mouth, an ice bag on its head, dizzy, well again", 3, {"love", "face"}),
        "monitor_heart": (_monitor, 4, {11: 150}, "a heart dancing on a hospital monitor", 4, {"love", "dance"}),
        "island_gauge": (_gauge, 5, {8: 160}, "a wall thermometer going up, and over the top", 3, {"weather"}),
        "tenor_pan": (_pan, 3, {11: 150}, "a steel pan and its two sticks", 3, {"music", "island"}),
        "one_palm_isle": (_palm, 4, {8: 160}, "one palm on an island: calm, snow, wind, sunset", 2, {"island"}),
        "cherry_sundae": (_sundae, 2, {8: 160}, "a sundae, its cherry landing", 2, {"food", "playful"}),
        "downhill_penguin": (_penguin, 3, {11: 140}, "a penguin, standing and then rolling downhill", 3, {"animal", "playful"}),
        "straw_coconut": (_coconut, 2, {8: 160}, "half a coconut with a straw and an umbrella", 2, {"food", "island"}),
        "twist_sweets": (_sweets, 2, {11: 150}, "sweets in twisted wrappers and a lollipop", 2, {"food", "playful"}),
        "stone_hopper": (_stones, 2, {11: 120}, "a heart crossing water on stepping stones", 2, {"love", "story"}),
        "cross_crab": (_crab, 2, {11: 160}, "a cross crab, claws open and then snapped shut", 3, {"animal", "playful"}),
        "beach_sandglass": (_sandglass, 2, {8: 165}, "an hourglass on the beach, running out", 2, {"time"}),
        "stilt_hut": (_hut, 2, {8: 150}, "a beach hut with nobody home", 2, {"island", "story"}),
        "heart_hammock": (_hammock, 3, {11: 110}, "a hammock: a heart asleep, two hearts, one that is well", 1, {"love", "calm"}),
        "bucket_castle": (_castle, 2, {11: 120}, "a sandcastle, then a bigger one", 2, {"playful", "island"}),
        "coconut_shoot": (_sprout, 2, {8: 160}, "a sprouting coconut, then the palm it becomes", 2, {"island", "story"}),
        "heart_parcel": (_parcel, 2, {11: 130}, "a heart coming out of a parcel", 3, {"love"}),
        "flat_battery": (_battery, 2, {8: 170}, "a battery on two bars, then nearly flat", 3, {"story"}),
        "shaded_sun": (_shades, 2, {6: 140}, "the sun in sunglasses", 3, {"weather", "playful"}),
        "summer_snapshot": (_snapshot, 2, {8: 160}, "snapshots of last summer", 2, {"story", "island"}),
        "heart_factory": (_factory, 2, {11: 130}, "a factory with hearts for smoke", 3, {"love", "story"}),
        "rival_hearts": (_rivals, 2, {11: 170}, "two hearts at odds, a bolt between them", 4, {"love"}),
        "four_eyes": (_watched, 2, {11: 150}, "four eyes in the dark, looking about", 3, {"face"}),
        "heart_flex": (_plug, 2, {11: 160}, "a heart on a flex, unplugged", 3, {"love", "story"}),
        "boot_map": (_italy, 2, {8: 165}, "the boot of Italy, a heart landing on it", 2, {"travel"}),
        "lace_fan": (_lacefan, 2, {11: 150}, "a lace fan opening", 3, {"fashion"}),
        "island_hop": (_hopper, 2, {11: 120}, "a little plane to the next island", 3, {"travel", "island"}),
        "plane_stamp": (_entry, 2, {8: 165}, "an entry stamp with a plane in it", 2, {"travel"}),
        "snapped_card": (_card, 2, {11: 140}, "a bank card struck out, then snapped", 3, {"story"}),
        "lily_frog": (_frog, 2, {11: 140}, "a frog on a lily pad, then singing", 3, {"animal", "playful"}),
        "lime_glass": (_lime, 2, {8: 165}, "a wide glass with a wheel of lime", 3, {"food", "party"}),
        "third_heart": (_crowd, 2, {11: 110}, "two hearts together and a third one left out", 2, {"love", "story"}),
        "glove_pair": (_gloves, 2, {11: 170}, "boxing gloves, up and then meeting", 4, {"sport"}),
        "pegged_shorts": (_shorts, 2, {11: 170}, "beach shorts on a washing line", 2, {"playful", "island"}),
        "bottle_post": (_bottle, 2, {11: 150}, "a heart in a bottle at sea", 2, {"love", "island"}),
        "rowing_heart": (_rowing, 2, {11: 140}, "a heart in a rowing boat", 2, {"love", "island"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, leaning; and the ten ways the title is printed ------------------------------------------------------------------

LEAN = 0.26


def leaning(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, hot: str | None = None) -> list[list[int]]:
    """A word leaning to the right, its letters taking the colours in turn; `hot` is the colour of every $."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    slanted = [[[[p[0] + LEAN * p[1], p[1]] for p in s] for s in g] for g in glyphs]
    xs = [p[0] for g in slanted for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for ch, g in zip(text, slanted):
        if g:
            color = hot if ch == "$" and hot else colors[i % len(colors)]
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[color], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 10
    if k == 0:          # in the haze, between two long beams
        return leaning(WORD, ("white",), 170, 300, room - 4, hot="red") + m.sheets((-190, 190), "cyan"), {11: 110}, "between two long beams"
    if k == 1:          # a hospital wristband
        band = [[[-332, 88], [250, 88], [250, -88], [-332, -88], [-332, 88]], [[250, 44], [332, 44], [332, -44], [250, -44]], _arc(292, 0, 14, 14, 0, 360, 6)]
        return leaning(WORD, ("white",), 118, 252, room - 17, -42, 0, "red") + _lines(band, "purple"), {11: 125}, "on a hospital wristband"
    if k == 2:          # the monitor's own line, running in under it and spiking
        pulse = [[-334, -170], [-150, -170], [-118, -90], [-84, -250], [-52, -130], [-30, -170], [120, -170], [152, -90], [186, -250], [218, -130], [240, -170], [334, -170]]
        return leaning(WORD, ("red",), 170, 300, room - 12, 0, 60, "white") + _lines([pulse], "white"), {11: 120}, "over the monitor's own line"
    if k == 3:          # on the skin of a steel pan
        rim = [_arc(0, 0, 334, 210, a, a + 130, 8) for a in (25, 205)]
        return leaning(WORD, ("white",), 150, 262, room - 18, hot="red") + _lines(rim, "cyan"), {11: 130}, "on the skin of a steel pan"
    if k == 4:          # a postcard
        card = [_rect(334, 196), _rect(30, 36, 276, 132)]
        return leaning(WORD, ("cyan",), 150, 286, room - 20, 0, -40, "red") + _lines(card, "white") + _lines([[[-300, -160], [60, -160]]], "white"), {11: 115}, "on a postcard"
    if k == 5:          # the peak: every colour
        top = _lines([_ray(0, 0, d, 236, 330) for d in (45, 62, 80, 100, 118, 135)], "yellow") + _lines([_ray(0, 0, -d, 236, 330) for d in (45, 62, 80, 100, 118, 135)], "purple")
        return leaning(WORD, SIX, 210, 326, room - 24) + top, {11: 120}, "in every colour, rays above and below"
    if k == 6:          # the heart over it, thermometer and all
        return icons.icon("feverish_heart", 0, ("red", "white", "white"), 120, 0, 175) + leaning(WORD, ("white",), 150, 312, room - 34, 0, -130, "red"), {11: 125}, "under the heart, thermometer and all"
    if k == 7:          # riding on the sea
        seas = [[[-330 + 66 * i, y + (26 if (i + j) % 2 else -10)] for i in range(11)] for j, y in enumerate((-190, -262))]
        return leaning(WORD, ("cyan", "white"), 190, 316, room - 24, 0, 50, "red") + _lines(seas, "cyan"), {11: 150}, "riding on the sea"
    if k == 8:          # with the thermometer lying under it
        tube = [[[-230, -130], [300, -130], [318, -150], [300, -170], [-230, -170]], _arc(-262, -150, 38, 38, 32, 328, 7), [[-262, -150], [-20, -150]], *[[[x, -130], [x, -108]] for x in (-120, 0, 120, 240)]]
        return leaning(WORD, ("green",), 160, 300, room - 26, 0, 60, "red") + _lines(tube, "white"), {11: 110}, "a thermometer lying under it"
    palms = []          # the last: strung up between two palms
    for s in (-1, 1):
        palms += [[[s * 318, -250], [s * 296, -60], [s * 300, 150]], *[[[s * 300, 150], [s * 300 - s * a, 150 + b], [s * 300 - s * c, 150 + d]] for a, b, c, d in ((56, 60, 120, 34), (16, 76, 60, 120))]]
    return leaning(WORD, ("white",), 130, 236, room - 26, 0, -20, "red") + _lines(palms, "green") + _lines([_arc(0, 150, 296, 60, 180, 360, 6)], "green"), {11: 110}, "strung up between two palms"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .75, 1.75, 2, 2.25, 3.25, 3.75, 4, 4.5, 5.25, 5.75, 6, 6.5, 7.5)      # beats into the two-bar loop (4 and 6.5 are the hat and the pan)
CLAPS = (1, 3, 5, 7)
PAN = (0, .75, 2.5, 3.75, 4.5, 5.25, 6, 6.5, 7.5)                                  # the pan's own tune in bars 61-64, a note each
LAST_ODD = 1                                                                       # the two-bar loop starts on odd bars


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    marks = [*onsets, beats]
    edges = [round(10 * b * BEAT) for b in marks]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick, `clap(i)` on every clap."""
    start = (4 if int(n) % 2 != LAST_ODD else 0) + beat
    hits = sorted({(b - start) % 8 for b in (*KICKS, *CLAPS) if (b - start) % 8 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [clap(i) if any(abs((h + start) % 8 - c) < 0.05 for c in CLAPS) else kick(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


SWELLS = 26                                    # a row of waves, in the arcs group


def ringing(a, b, k):
    """Rings off the pan, a size a kick; the clap is a star."""
    return (lambda i: m.spec((m.RING, m.DASH_RING, m.WAVY_RING)[(i + k) % 3], "arcs", color=a, size=(0, 110, 40, 160)[i % 4], rotate=222, hmove=(227, 0)[i % 2], vmove=(0, 227)[i % 2])), \
        lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=200)


def sticks(a, b, k):
    """The two sticks crossing over the pan."""
    return (lambda i: m.spec((m.X, m.VEE, m.HOURGLASS)[(i + k) % 3], color=(a, b)[i % 2], rotate=(20, 44, 8, 56)[i % 4], hmove=(242, 217)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=247, rotate=64)


def palm_fans(a, b, k):
    """Palm leaves thrown open: fans and half stars, spinning."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=a, rotate=(234, 160)[i % 2], hmove=(0, 222)[i % 2], zoom=190)), lambda i: m.spec(m.STAR12, color=b, rotate=244)


def heartbeats(a, b, k):
    """The monitor's trace, jumping across; the clap draws the flat line."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS, m.VEE)[(i + k) % 3], color=(a, b)[i % 4 == 3], hmove=(250, 234)[i % 2], size=(0, 50)[i % 2], rotate=(64, 0)[i % 2])), lambda i: m.spec(m.LINE, color=b, rotate=(242, 245)[k % 2], vmove=227)


def high_tide(a, b, k):
    """The sea coming up the wall and going down again."""
    return (lambda i: m.spec(*((m.RAILS, "lines"), (SWELLS, "arcs"), (m.ARCHES, "arcs"))[(i + k) % 3], color=a, vmove=(242, 245)[i % 2], wave=(0, 190)[i % 2], rotate=64 if i % 3 else 60)), \
        lambda i: m.spec(m.SUN, "arcs", color=b, rotate=247)


def delirium(a, b, k):
    """The room going round: coils and swirls, the clap a saw blade."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(248, 170)[i % 2], hmove=(0, 222)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=205)


def hips(a, b, k):
    """Something dancing: an hourglass and a diamond swinging from side to side."""
    return (lambda i: m.spec((m.HOURGLASS, m.DIAMOND, m.HOURGLASS, m.BOX)[(i + k) % 4], color=(a, b)[i % 2], rotate=(56, 8)[i % 2], hmove=(244, 227)[i % 2], vflip=(0, 200)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=250, zoom=200)


def mercury(a, b, k):
    """The column climbing: bars and posts growing out of nothing, then a flash."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.VLINE)[(i + k) % 3], color=a, size=(170, 90, 30, 0)[i % 4], hmove=(237, 217)[i % 2], vmove=237)), lambda i: m.spec(m.WEDGES, color=b, rotate=240, zoom=205)


def hibiscus(a, b, k):
    """A flower opening petal by petal, spinning."""
    return (lambda i: m.spec((m.BLOOM, m.FLOWER, m.PETALS)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(242, 160)[i % 2], size=(20, 0)[i % 2], vmove=(0, 217)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=242)


def crabwalk(a, b, k):
    """Sideways, flat out, and a snap."""
    return (lambda i: m.spec((m.DIAG, m.DASH, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(248, 244)[i % 2], rotate=(64, 40, 24)[i % 3])), lambda i: m.spec(m.SHARDS, color=b, rotate=246)


def spinning_top(a, b, k):
    """Pinwheels and blades, a new one a kick."""
    return (lambda i: m.spec((m.PINWHEEL, m.TREFOIL, m.BLADES, m.STAR5)[(i + k) % 4], color=a, rotate=(250, 170)[i % 2], hmove=(0, 217)[i % 2], zoom=185)), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=240, zoom=200)


LISTS = {f.__name__: f for f in (ringing, sticks, palm_fans, heartbeats, high_tide, delirium, hips, mercury, hibiscus, crabwalk, spinning_top)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 276, 335)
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 285, motion_: dict | None = None,
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 112, **how)
            low = leaning(said, (colors[1],), 130, min(300, 60 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -205)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def degrees(self, n: float, beat: float, k: int, number: str, colors: tuple, line: int | None = None):
        """The motif: the thermometer, and what it says."""
        how = {"each": True} if self.rainbow else {}
        points = icons.icon("island_gauge", k, colors, 285, -160, -20 if k == 4 else 0, **how)
        points += leaning(number, SIX if self.rainbow else (colors[1],), 210, 52 * len(number), 40, 130, -10) + _lines([_arc(290, 110, 26, 26, 0, 360, 8)], colors[1])
        self.pic(n, beat, f"The thermometer says {number}", points, {11: (120, 125, 135, 140, 150)[k]}, line, f"gauge:{k}", number)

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
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, n, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, in even steps."""
        self.play(n, beat, G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]), what, f"list:{name}")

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
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float = SUNG, line: int | None = None):
        """The title as it is sung, printed another way."""
        points, motion_, how = the_title(self.titles, min(132, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kicks and the clap."""
        scenes = struck((0, .375, .75, 1, 1.375, 1.75), specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, V, MG, CY = m.WHITE, m.RED, m.VIOLET, m.GREEN, m.CYAN


def _glide(s: Score, n: int, far: str, near: str) -> None:
    """The chord that falls like a glider and settles on beat 1: a wide wing of light high up, then low (bars 13, 37 and 65)."""
    for beat, y, dip, color, how in ((0, 230, 110, far, "a wide wing of light, high up"), (1, -40, 190, near, "it settles")):
        wing = m.segs([((0, y), (-335, y - dip)), ((0, y), (335, y - dip)), ((-200, y - dip * 0.6 - 60), (200, y - dip * 0.6 - 60))], color)
        s.pic(n, beat, f"Haze: a glider: {how}", wing, {11: (140, 170)[beat]}, look="glider")


def _opening(s: Score) -> None:
    """Bar 0, a voice asking; bars 1-4, the island."""
    s.dark(-1.2, "dark")
    s.icon(0, 0.7, "cherry_sundae", 1, ("white", "red", "cyan"), "A sundae, the cherry just landed", 0, 290, {8: 160})
    s.drop(1, [m.spec(m.RING, "arcs", color=MG, rotate=210), m.spec(m.STAR8, color=W, rotate=230), m.spec(m.RING, "arcs", size=100, color=CY, hmove=210), m.spec(m.STAR12, color=W, rotate=240),
               m.spec(m.WAVY_RING, "arcs", color=MG, rotate=226), m.spec(m.FAN5, color=CY, rotate=216)], "DROP: the pans come in: rings off the skin")
    s.degrees(1, 2.1, 1, "36", ("green", "white", "cyan"))
    s.beams(2, 0, "ringing", MG, W, 2, 0)
    s.icon(2, 1.9, "tenor_pan", 0, ("cyan", "white", "green"), "A steel pan, and the sticks", None, 290, {11: 150})
    s.builtin(3)
    s.haze(4, 2.2, "rolling_swell", ("cyan", "green"), "Haze: a swell coming in")


def _cold(s: Score) -> None:
    """Bars 5-12: no drums. Mint and white; a thing for every line."""
    s.icon(5, 1.5, "one_palm_isle", 1, ("green", "cyan", "white"), "Snow on the palm", 1, 290, {11: 130}, word=True)
    s.degrees(5, 3.6, 0, "5", ("cyan", "white", "cyan"), 2)
    s.icon(6, 1.6, "downhill_penguin", 0, ("white", "cyan", "green"), "A penguin", 3, 280, {8: 150})
    s.icon(6, 3.4, "downhill_penguin", 1, ("white", "cyan", "green"), "It rolls", 3, 290, {11: 150})
    s.icon(7, 1.5, "straw_coconut", 0, ("green", "white", "cyan"), "Half a coconut and a straw", 4, 285, {8: 160})
    s.icon(7, 3.4, "twist_sweets", 0, ("cyan", "white", "green"), "Sweets, in their wrappers", 5, 290, {11: 150})
    s.icon(8, 1.4, "stone_hopper", 0, ("red", "cyan", "white"), "Stepping stones", 6, 290, {11: 110})
    s.icon(8, 3.2, "stone_hopper", 1, ("red", "cyan", "white"), "One stone further", 6, 290, {11: 130})
    s.icon(9, 1.2, "cross_crab", 0, ("red", "white", "cyan"), "A cross crab squares up", 7, 285, {11: 150})
    s.icon(9, 3.0, "cross_crab", 1, ("red", "white", "cyan"), "Snap", 7, 300, {11: 190})
    s.icon(10, 1.0, "beach_sandglass", 0, ("cyan", "white", "green"), "Sand running through a glass", 8, 285, {8: 165})
    s.icon(10, 2.9, "beach_sandglass", 1, ("cyan", "white", "green"), "The last grains", 8, 290, {11: 140}, word=True)
    s.icon(11, 1.0, "stilt_hut", 1, ("green", "white", "cyan"), "A hut, its door open, nobody home", 9, 285, {8: 145})
    s.icon(11, 3.1, "heart_hammock", 0, ("green", "red", "cyan"), "The heart asleep in a hammock", 10, 300, {11: 110})
    s.icon(12, 1.2, "bucket_castle", 0, ("white", "red", "cyan"), "A sandcastle, a bucket and a spade", 11, 290, {11: 130})
    s.icon(12, 2.9, "coconut_shoot", 1, ("green", "white", "cyan"), "A coconut's shoot, all grown up", 12, 290, {8: 150})


def _longing(s: Score) -> None:
    """Bars 13-20, haze: beams that wait, lean, miss each other. The title once, as it is sung; then the hats, and a riser."""
    _glide(s, 13, "purple", "red")
    s.haze(13, 3.0, "light_sheet_sweep", ("purple",), "Haze: one sheet, and nobody in it", 13)
    s.haze(14, 1.2, "beam_sweep", ("white", "purple"), "Haze: a lighthouse, waiting for someone to come in", 14)
    s.haze(15, 0.6, "searchlights", ("red", "purple"), "Haze: two beams lean towards each other and miss", 15)
    s.haze(16, 1.2, "gateway", ("purple", "red"), "Haze: a doorway of light, with nobody in it", 16)
    s.haze(17, 0, "three_planes", ("red", "white"), "Haze: the hats: three sheets of light tilting", 17)
    s.haze(17, 2.2, "fan_swing", ("purple", "red"), "Haze: a fan opens and shuts", 17)
    s.title(18, 1.0, 18)
    s.haze(18, 3.2, "harp_sweep", ("red", "purple"), "Haze: a harp of beams, swept")
    s.rise(19, 1.3, 4.6, lambda i: m.spec((m.LINE, m.X, m.STAR8)[min(2, i // 2)], color=(R, W, V)[i % 3], rotate=(64 - 9 * i) % 65, zoom=200, hmove=(210, 0)[i % 2]),
           "RISER: one beam, two, eight, faster and faster until the hats stop")


def _fever(s: Score) -> None:
    """Bars 21-28: drop 1. 38 degrees; the heart gets up."""
    s.drop(21, [m.spec(m.STAR12, color=R, rotate=240), m.spec(m.RING, "arcs", color=W, size=60, rotate=210), m.spec(m.WEDGES, color=R, rotate=214, zoom=205), m.spec(m.STAR8, color=W, rotate=246),
                m.spec(m.SAW_RING, "arcs", color=V, rotate=236), m.spec(m.FAN5, color=R, rotate=224, zoom=200)], "DROP 1: the fever breaks out")
    s.degrees(21, 2, 2, "38", ("red", "white", "purple"), 19)
    s.beams(22, 0, "mercury", R, W, 2, 0)
    s.icon(22, 2, "feverish_heart", 0, CORAL, "The patient: a heart, a thermometer in its mouth", 20, 285, {8: 165}, "posts")
    s.beams(23, 0, "delirium", V, R, 2, 0)
    s.icon(23, 2, "monitor_heart", 0, BLUSH, "On the monitor the heart gets up", 21, 290, {8: 180}, "corners")
    s.beams(24, 0, "heartbeats", W, R, 2, 0)
    s.icon(24, 2, "monitor_heart", 1, BLUSH, "It dances", 22, 300, {8: 175}, "corners")
    s.beams(25, 0, "hips", R, V, 2, 0)
    s.haze(25, 2, "scissor_planes", ("red", "white"), "Haze: blades of light through the room", 23)
    s.beams(26, 0, "sticks", W, R, 2, 0)
    s.icon(26, 2, "tenor_pan", 1, ("white", "red", "purple"), "The pan again, hotter", 24, 290, {8: 180}, "posts")
    s.beams(27, 0, "palm_fans", R, W, 2, 0)
    s.logo(27, 2, "knot_pair", ("white", "red"), {8: 185})
    s.beams(28, 0, "ringing", R, W, 2.1, 1)


def _ward(s: Score) -> None:
    """Bars 29-36: verse 2. White and coral with a little mint; every line its thing, between the drums."""
    s.drop(29, [m.spec(m.STAR8, color=W, rotate=238), m.spec(m.X, color=R, rotate=220, zoom=200), m.spec(m.SUN, "arcs", color=W, rotate=230), m.spec(m.STAR12, color=R, rotate=246),
                m.spec(m.HOURGLASS, color=W, rotate=226), m.spec(m.WEDGES, color=R, rotate=240)], "DROP: the drums carry on under the voice", 1.6)
    s.icon(29, 1.6, "heart_parcel", 1, ("red", "white", "cyan"), "A heart in a parcel", 27, 280, {8: 175}, word=True)
    s.icon(29, 3.4, "flat_battery", 1, WARD, "A battery, nearly flat", 28, 280, {8: 172}, "posts")
    s.icon(30, 1.0, "shaded_sun", 0, ("red", "white", "cyan"), "The sun, in shades", 29, 290, {6: 175})
    s.icon(30, 2.8, "summer_snapshot", 0, ("green", "red", "white"), "Snapshots of last summer", 29, 290, {8: 175})
    s.icon(31, 0.6, "heart_factory", 1, WARD, "A factory with hearts for smoke", 30, 285, {8: 175})
    s.icon(31, 2.4, "rival_hearts", 1, ("red", "white", "purple"), "Two hearts, pushed apart", 31, 300, {8: 180})
    s.icon(32, 0.3, "four_eyes", 0, ("white", "red"), "Everybody looking", 32, 300, {11: 215})
    s.icon(32, 2.2, "heart_flex", 1, ("white", "red", "cyan"), "The plug comes out", 32, 300, {8: 175})
    s.icon(33, 0.6, "boot_map", 0, ("green", "red", "white"), "The boot of Italy", 33, 290, {8: 170}, word=True)
    s.icon(33, 2.5, "lace_fan", 1, ("red", "white", "white"), "A lace fan, wide open", 33, 300, {11: 205})
    s.icon(34, 0.4, "island_hop", 1, ("white", "green", "cyan"), "A little plane to the next island", 34, 300, {11: 185})
    s.icon(34, 2.4, "plane_stamp", 0, ("cyan", "white", "red"), "Stamped at the desk", 34, 290, {8: 172})
    s.icon(35, 0.7, "snapped_card", 1, WARD, "A bank card, snapped", 35, 300, {8: 178})
    s.beams(35, 2.5, "crabwalk", W, R, 1.8, 0)
    s.icon(36, 1.0, "lily_frog", 1, ("green", "red", "white"), "A frog on a lily pad, singing", 36, 285, {11: 205})
    s.icon(36, 2.8, "lime_glass", 1, ("white", "green", "cyan"), "A wide glass, a wheel of lime", 36, 290, {8: 175})


def _crowded(s: Score) -> None:
    """Bars 37-44: the drums stop. Coral; the title twice; 39 on the thermometer; a riser."""
    _glide(s, 37, "red", "white")
    s.icon(37, 2.6, "third_heart", 0, ("red", "white", "purple"), "Two hearts, and a third left out", 37, 290, {11: 115})
    s.icon(38, 0.8, "glove_pair", 0, BLUSH, "Boxing gloves, up", 38, 280, {8: 160})
    s.icon(38, 2.6, "glove_pair", 1, BLUSH, "Bang", 38, 300, {11: 200})
    s.builtin(39.25)
    s.icon(40, 2.6, "pegged_shorts", 1, ("white", "red", "purple"), "Beach shorts on a washing line", 40, 290, {11: 185})
    s.run(41, 0.9, "shaker", "The hats: a sheet of light shaken on the eighths", [m.spec((m.LINE, m.SIDES)[i % 2], color=(R, W)[i % 2], rotate=(58, 6, 48, 16)[i % 4], hmove=(225, 210)[i % 2]) for i in range(4)], 2)
    s.title(41, SUNG, 42)
    s.icon(42, 1.2, "bottle_post", 0, ("white", "red", "purple"), "A heart in a bottle, out at sea", 42, 295, {11: 170})
    s.degrees(42, 3.1, 3, "39", ("white", "red", "purple"))
    s.icon(43, 1.0, "rowing_heart", 0, ("white", "red", "purple"), "The heart takes to a boat", 43, 290, {11: 165})
    s.title(43, SUNG, 44)
    s.rise(44, 0.9, 1.6, lambda i: m.spec((m.VLINE, m.BARS, m.STAR12)[min(2, i)], color=(W, R, W)[i % 3], rotate=(64, 40, 210)[min(2, i)], zoom=215, vmove=225), "RISER: the column shoots up")


def _burst(s: Score) -> None:
    """Bars 45-52: the peak and the only rainbow: the glass breaks, and the whole island dances."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(45, [m.spec(m.STAR12, color=six[0], rotate=246), m.spec(m.PETALS, "arcs", color=six[1], rotate=232), m.spec(m.WEDGES, color=six[2], rotate=214, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=248),
                m.spec(m.PINWHEEL, color=six[4], rotate=236), m.spec(m.SUN, "arcs", color=six[5], rotate=250)], "DROP 2: every colour at once")
    s.degrees(45, 2, 4, "40", ("yellow", "red", "cyan"), 45)
    s.beams(46, 0, "palm_fans", W, W, 2, 1)
    s.icon(46, 2, "monitor_heart", 2, SIX, "The heart jumps on the monitor, a colour a limb", 46, 300, {8: 195}, "corners")
    s.beams(47, 0, "hibiscus", W, W, 2, 0)
    s.icon(47, 2, "one_palm_isle", 2, SIX, "The palm throws every colour", 47, 290, {8: 195}, "rays")
    s.beams(48, 0, "spinning_top", W, W, 2, 0)
    s.logo(48, 2, "knot_rainbow", SIX[:2], {8: 200})
    s.beams(49, 0, "hips", W, W, 2, 2)
    s.icon(49, 2, "tenor_pan", 2, SIX, "The pan, both sticks up", 49, 300, {8: 195}, "posts")
    s.beams(50, 0, "ringing", W, W, 2, 0)
    s.titles = 5
    s.title(50, 2)
    s.beams(51, 0, "delirium", W, W, 2, 3)
    s.icon(51, 2, "monitor_heart", 3, SIX, "The heart kicks up a leg", 51, 300, {8: 185}, "corners")
    s.rise(52, 0, 2.3, lambda i: m.spec((m.STAR12, m.WEDGES, m.STAR8)[i % 3], color=six[(2 * i) % 7], rotate=(236, 214)[i % 2], zoom=215), "RISER: sparks")
    s.titles = 3


def _title_four_times(s: Score) -> None:
    """Bars 53-60: the title at the end of every other bar; the heart looked after in between. Coral giving way to mint."""
    s.rainbow = False
    s.drop(53, [m.spec(m.STAR12, color=W, rotate=242), m.spec(m.RAILS, color=R, vmove=248), m.spec(m.FAN5, color=CY, rotate=248, zoom=200), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.X, color=R, rotate=248),
                m.spec(m.WEDGES, color=CY, rotate=238)], "DROP: white, coral and mint", 3)
    s.title(53, SUNG, 54)
    s.beams(54, 1.2, "high_tide", CY, W, 2, 0)
    s.icon(54, 3.2, "feverish_heart", 2, ("red", "white", "cyan"), "The heart, eyes going round", 54, 285, {8: 190}, "corners")
    s.beams(55, 1.1, "heartbeats", R, W, 2, 1)
    s.titles = 4
    s.title(55, SUNG, 56)
    s.beams(56, 1.2, "hibiscus", R, W, 2, 1)
    s.logo(56, 3.2, "knot_badge", ("white", "cyan"), {8: 185})
    s.icon(57, 1.1, "feverish_heart", 1, ("red", "white", "cyan"), "An ice bag on its head", 57, 285, {8: 170}, "posts")
    s.titles = 6
    s.title(57, SUNG, 58)
    s.beams(58, 1.2, "sticks", CY, W, 2, 1)
    s.icon(58, 3.2, "rowing_heart", 1, ("cyan", "red", "white"), "Rowing home", None, 300, {8: 188}, "corners")
    s.beams(59, 1.1, "spinning_top", MG, W, 2, 1)
    s.title(59, SUNG, 60)
    s.beams(60, 1.2, "high_tide", MG, W, 1.2, 1)


def _well(s: Score) -> None:
    """Bars 61-68: the pan on its own, a ring for every note; 37; the credits; the title twice; asleep."""
    s.drop(61, [m.spec(m.RING, "arcs", color=W, size=20, rotate=232), m.spec(m.RING, "arcs", color=MG, size=90, hmove=227), m.spec(m.STAR8, color=CY, rotate=248), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.WAVY_RING, "arcs", color=MG, rotate=238),
                m.spec(m.RING, "arcs", color=CY, size=140, vmove=227)], "DROP: only the pan is left")
    s.icon(61, 2.5, "tenor_pan", 0, ("green", "white", "cyan"), "The pan, one stick down", None, 295, {8: 180})
    ring = [m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[i % 3], "arcs", color=(MG, CY, W)[i % 3], size=(20, 120, 60, 150, 0, 90, 40, 130, 70)[i], rotate=(222, 248)[i % 2], hmove=(232, 0)[i % 2], vmove=(0, 232)[i % 2]) for i in range(9)]
    s.play(62, 0.5, struck(tuple(b - 4.5 for b in PAN[4:]), ring[4:], 3.5), "The pan's own tune, a ring a note", "list:pan_solo")
    s.haze(63, 0, "ceiling_and_floor", ("cyan", "green"), "Haze: the sea and the sky, two sheets")
    s.pic(63, 2.5, f"Credit: {MAKER} on a postcard", leaning(MAKER, ("green",), 170, 296, 84) + _lines([_rect(334, 160)], "white"), {11: 115}, None, "credit", MAKER)
    s.degrees(64, 1.6, 1, "37", ("green", "white", "cyan"))
    _glide(s, 65, "cyan", "green")
    s.titles = 8
    s.title(65, SUNG, 61)
    s.pic(66, 1.6, f"Credit: {GUEST} on a postcard", leaning(GUEST, ("cyan",), 160, 296, 100, hot="red") + _lines([_rect(334, 160)], "white"), {11: 115}, None, "credit", GUEST)
    s.logo(67, 0.6, "knot_halo", ("green", "white"), {8: 160})
    s.title(67, SUNG, 62)
    s.icon(68, 1.4, "feverish_heart", 3, ("red", "white", "green"), "The heart, well again", None, 280, {11: 120})
    s.dark(bar(END), "dark on the last note")


PARTS = (_opening, _cold, _longing, _fever, _ward, _crowded, _burst, _title_four_times, _well)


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
