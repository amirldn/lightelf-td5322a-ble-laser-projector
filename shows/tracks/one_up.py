"""One Up · Central Cee. The song as an arcade cabinet: a square-headed player with one life, and a tower that gets one
block taller every level.

Neither the song nor its words are in the repo (music/one-up.mp3 and -lyrics.txt are private). What is here is the show,
and the numbers it was measured from.

THE GRID, measured on the 160.000 s file. A comb over the kicks (90-180 Hz attacks) and one over the claps (1.5-4 kHz)
both fit 144.00 BPM. A tracker reads 72, because it is drill: the clap sits on beat 3 of the even bars and on the "and"
of 4 in the odd ones. A bar is 1.6667 s. Bar n starts at 0.004 + 1.6667 n: the kick reaches 40 % of its peak there on
25 downbeats, all inside 3 ms, and the claps fall 2 ms either side of their beat.

THE FIGURE. The drums are the same eight bars from bar 16 to bar 87 (`HITS`, beats of the bar):

    bar  +0 +2 +4 +6   kick on 0, clap on 2 (the 808 rings through the whole of +0 and +4, and stops dead after +2, +6)
    bar  +1 +5         kicks on 2 and 3, clap on 3.5
    bar  +3            kicks on 1.5 and 2, clap on 3.5
    bar  +7            kicks on .5, 1.25 and 2, clap on 3.5; in the hooks the 808 slides on 2.5, 3 and 3.5 as well

    bars  0-7    a melody alone, eight bars, no drums
    bars  8-15   the hook over one held 808 at 8 and at 12; hats, no kicks
    bars 16-39   VERSE 1: the kicks come in on 16 (26.67 s). Twelve lines, two bars each
    bars 40-47   THE HOOK (66.67 s), eight short lines
    bars 48-71   VERSE 2, twelve lines
    bars 72-79   the hook again, the same take
    bars 80-87   and again, but the beat stops: one kick at 80, silence under the title line, then three kicks alone on
                 beats 0, 1 and 2 of bar 81, silence, and everything back on 82 (136.67 s)
    bars 88-91   the drums without the voice; 92-95 the tail, gone by 157 s

THE STORY
  * Bars 0-7: the cabinet warms up. Eight bars of beams in haze and no picture: one scan line, then the tube opens.
  * Bars 8-15: attract mode. A coin goes in, and the title line gives the first 1UP.
  * Verse 1 is levels 1 to 3, verse 2 levels 4 to 6. Every level opens on THE TOWER: one more block than the last time,
    and the player hopping on top. That is the motif. It starts knee high and ends at the ceiling.
  * Every line gets the thing it names as an arcade would draw it: three players and an odd one out, a speed camera, a chart
    that climbs, a pit with spikes, an energy bar on its last block, a game of pairs, a maze solved, a see-saw.
  * Every hook gives a life. The title is sung five times and drawn five ways (`one_up`): in a coin's rays; with him on
    the letters; as a staircase; in a cabinet's frame; alone, huge, in the silence of bar 80. The sixth, in bar 82, is the
    rainbow one.
  * The three kicks of bar 81 are the CONTINUE count: three beams, two beams, one beam, dark.
  * PEAK, bars 82-87: bonus stage, the only rainbow. The tower is six blocks in six colours and he wears a crown on it.
  * Bars 88-95: the high-score table. The artist, the title, then the scan line again, and the tube goes out.

LOCKED TO THE DRUMS. `drums` builds a Program list from the figure: a new shape and the accent colour on every kick and
clap, the same shape turned a notch on the half beats between, so the beams play the pattern and never stand still. No
step is under 0.2 s and nothing in a list goes dark. Drawings show 0.20-0.27 s after their last byte (docs/FINDINGS.md
section 3), so they land DRAWN_EARLY ahead of their beat; a list starts when it lands, so lists are sent without the
mode switch (the first one carries it).

COLOUR. The player is white, all night. Green, yellow and blue are the machine: green for levels 1 and 5, yellow for 2,
4 and the hooks, blue (and cyan) for 3 and 6. Red is danger and lives. All six at once only from bar 82.
LETTERING. The title in hollow block capitals drawn here (`big`); everything else in Futural capitals.
KEPT OFF THE WALL. Lines that swear, threaten, sell or name a person get the game's version of the feeling (a glitching
screen, two players, a claw that misses) and no words.

Line starts came from a web .lrc and were checked against attacks in the voice, got by subtracting the repeated beat.
The title falls on beats 2.93 and 3.25 of its bar in all five places, read straight off those attacks. Words inside the
verses were placed by aligning synthetic speech to the same voice and are good to about half a beat.
A few numbers and neutral words come from the private page at run time; without it the picture takes the room.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene, scenes_command

from .. import icons, library, motion as m
from ..lyrics import Slot, parse_lyrics
from ..motion import BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, spec

TITLE, ARTIST = "One Up", "Central Cee"
AUDIO = "music/one-up.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "one-up-lyrics.txt"
DURATION = 160.0
BPM, BAR0 = 144.0, 0.004
BEAT = 60 / BPM
BAR = 4 * BEAT
G = m.Grid(BPM)

SECTIONS = [(0, "power on (haze)"), (8, "attract mode: the hook"), (16, "LEVEL 1"), (24, "LEVEL 2"), (32, "LEVEL 3"),
            (40, "1UP: the hook"), (48, "LEVEL 4"), (56, "LEVEL 5"), (64, "LEVEL 6"), (72, "1UP: the hook"),
            (80, "continue?"), (82, "BONUS STAGE: RAINBOW"), (88, "high scores"), (94, "power off")]
DROPS = (16, 40, 72, 82)                     # bars that land out of the dark
PEAK, PEAK_END = 82, 88
DARK = 0.66                                  # seconds of dark before a drop: a beat and a half
END = 94.9
HAZE_BARS = (0, 8)                           # beams only
LEVELS = {16: 1, 24: 2, 32: 3, 48: 4, 56: 5, 64: 6}
UP = (8, 12, 40, 72, 80)                     # the bars whose beat 2.93 has the title
THREE = (0, 1, 2)                            # the three kicks of bar 81
HITS = {0: (0, 2), 1: (2, 3, 3.5), 2: (0, 2), 3: (1.5, 2, 3.5), 4: (0, 2), 5: (2, 3, 3.5), 6: (0, 2), 7: (.5, 1.25, 2, 3.5)}
SLIDES = (.5, 1.25, 2, 2.5, 3, 3.5)          # bar +7 of a hook
GAP = show.COMMAND_GAP_SECONDS + 0.1         # after a cue lands: the command gap and a tenth of a second to spare
DRAWN_EARLY = 0.1
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
HUES = (RED, GOLD, GREEN, CYAN, BLUE, VIOLET)
HAZE_DROPS = tuple(n for r in [random.Random("one-up")] for n in DROPS if r.random() < 1 / 3)      # a seeded roll

# Row of the page (its title is row 0): (bar, beat) at which the line starts.
_HOOK = ((0, .99), (1, 1.2), (2, .05), (3, .96), (4, .03), (5, 1.23), (5, 3.84), (7, .27))
ONSETS = {1: (8, .99), 2: (9, 2.75), 3: (12, .99), 4: (13, 2.5),
          5: (16, .51), 6: (18, .53), 7: (20, 1.55), 8: (21, 3.89), 9: (24, 1.23), 10: (26, 1.57), 11: (28, 1.47), 12: (29, 3.73),
          13: (32, .4), 14: (34, .59), 15: (36, .53), 16: (38, .03),
          **{17 + i: (40 + n, b) for i, (n, b) in enumerate(_HOOK)},
          25: (47, 3.81), 26: (50, 2.0), 27: (52, .29), 28: (54, .91), 29: (56, 1.57), 30: (58, .72), 31: (60, 1.6), 32: (62, 1.57),
          33: (64, .91), 34: (65, 3.9), 35: (67, 3.68), 36: (70, .69),
          **{37 + i: (72 + n, b) for i, (n, b) in enumerate(_HOOK)}, **{45 + i: (80 + n, b) for i, (n, b) in enumerate(_HOOK)}}
ROWS = 53
# Rows whose picture has room for one word: digest of the word this show was drawn for. Another page shows the picture alone.
WORDS = {14: "c064fbca9d9d", 18: "f796e2f28ae5", 25: "f2d1ba57ddbb", 35: "5751e048eb6f", 38: "f796e2f28ae5"}


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.2f}  " + next((name for first, name in reversed(SECTIONS) if b >= first - 1e-6), SECTIONS[0][1])


def hits(n: int) -> tuple:
    """The beats of bar n that have a kick or a clap."""
    if n < 16 or n >= 92:
        return (0,)
    if n in (47, 79, 83, 87):
        return SLIDES
    return THREE if n == 81 else HITS[n % 8]


# --- the page ------------------------------------------------------------------------------------------------------

def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    groups, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in groups for line in group]
    fits = len(lines) == ROWS
    out = [Slot(n + b / 4, 4, "line", ("song", 0), text=lines[row] if fits else None, yours=fits, role=f"row {row}")
           for row, (n, b) in ONSETS.items()]
    return out, [f"expected {ROWS} rows, found {len(lines)}: pictures only"] if lines and not fits else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    table, notes = slots(lyrics)
    return "\n".join([f"{s.role:7} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in table] + notes)


def _text(table: list[Slot], row: int) -> str:
    return next((s.text for s in table if s.role == f"row {row}"), None) or ""


def token(table: list[Slot], row: int) -> str | None:
    """The word of a row that this show was drawn for, or None if the page has another line there."""
    for w in re.findall("[a-z0-9]+", _text(table, row).lower()):
        if hashlib.sha256(w.encode()).hexdigest()[:12] == WORDS.get(row):
            return w.upper()
    return None


def number(table: list[Slot], row: int, most: int) -> str | None:
    """The number in a row, digits only, if it has one of at most `most` digits."""
    found = re.findall(r"\d[\d,]*", _text(table, row))
    digits = found[0].replace(",", "") if found else ""
    return digits if 0 < len(digits) <= most else None


# --- the player and his world: [(role, stroke)] in a box of -100..100 --------------------------------------------------

def _box(x0, y0, x1, y1) -> list:
    return [[x0, y0], [x0, y1], [x1, y1], [x1, y0], [x0, y0]]


_LEGS = {"stand": ([[-26, -40], [-26, -96], [-44, -96]], [[26, -40], [26, -96], [44, -96]]),
         "walk": ([[-26, -40], [-52, -92], [-72, -84]], [[26, -40], [44, -96], [66, -96]]),
         "stride": ([[-26, -40], [-8, -96], [14, -96]], [[26, -40], [62, -74], [74, -92]]),
         "hop": ([[-26, -40], [-48, -62], [-26, -80]], [[26, -40], [48, -62], [26, -80]]),
         "low": ([[-26, -62], [-60, -96], [-78, -96]], [[26, -62], [60, -96], [78, -96]])}
_ARMS = {"down": ([[-50, 0], [-78, -34]], [[50, 0], [78, -34]]), "up": ([[-50, 4], [-84, 62]], [[50, 4], [84, 62]]),
         "swing": ([[-50, 0], [-86, 20]], [[50, 0], [82, -26]]), "point": ([[-50, 0], [-74, -30]], [[50, 10], [100, 10]])}


def kid(legs: str = "stand", arms: str = "down", look: float = 0, crown: bool = False, plain: bool = False) -> list:
    """THE PLAYER. A square, two slots for eyes, a bent aerial, legs with feet. look: which way his eyes slide."""
    drop = -22 if legs == "low" else 0
    out = [(0, _box(-50, -40 + drop, 50, 50 + drop))]
    out += [(1, [[x + look, 26 + drop], [x + look, -2 + drop]]) for x in (-18, 18)]
    out += [(0, s) for s in _LEGS[legs]]
    if not plain:
        out += [(0, [[x, y + drop] for x, y in s]) for s in _ARMS[arms]]
    if crown:
        out.append((1, [[-40, 58], [-48, 100], [-20, 78], [0, 104], [20, 78], [48, 100], [40, 58], [-40, 58]]))
    elif not plain:
        out.append((0, [[0, 50 + drop], [0, 80 + drop], [26, 80 + drop]]))
    return out


def _heart(broken: bool = False) -> list:
    """A life: a heart cut out of blocks. Broken: a zigzag down it."""
    edge = [[0, -80], [-80, 0], [-80, 50], [-50, 80], [-22, 80], [0, 50], [22, 80], [50, 80], [80, 50], [80, 0], [0, -80]]
    return [(0, edge)] + ([(1, [[0, 50], [-20, 20], [18, -8], [-6, -34], [0, -80]])] if broken else [])


def _dog(step: int = 0) -> list:
    """A dog made of steps, facing right: 0 standing, 1 running."""
    legs = ([[-58, -20], [-58, -72]], [[34, -20], [34, -72]]) if step == 0 else ([[-58, -20], [-92, -66]], [[34, -20], [72, -60]])
    return [(0, [[-70, 20], [30, 20], [30, 66], [48, 66], [48, 50], [92, 50], [92, 16], [58, 16], [58, -20], [-70, -20], [-70, 20]]),
            (0, [[-70, 20], [-96, 52]]), (0, legs[0]), (0, legs[1]), (1, [[62, 40], [62, 30]])]


def _coin(slot: bool = False, mark: bool = True) -> list:
    out = [(0, icons.arc(0, 0, 62, 84, 90, 450, 12))]
    return out + ([(1, _box(-14, -42, 14, 42))] if mark else [])


def _car(step: int = 0) -> list:
    """The car of a driving game, from behind."""
    body = [[-90, -40], [-90, 6], [-62, 14], [-42, 62], [42, 62], [62, 14], [90, 6], [90, -40], [-90, -40]]
    out = [(0, body), (1, _box(-78, -20, -52, -4)), (1, _box(52, -20, 78, -4)), (0, [[-72, -40], [-72, -66], [-44, -66], [-44, -40]]),
           (0, [[44, -40], [44, -66], [72, -66], [72, -40]])]
    return out + ([(1, [[-34, 24], [-26, 50], [26, 50], [34, 24], [-34, 24]])] if step == 0 else [])


def _road() -> list:
    return [(0, [[-100, -100], [-14, 40]]), (0, [[100, -100], [14, 40]]), (0, [[-100, 40], [100, 40]]), (1, [[0, 6], [0, 28]])]


def _speed_camera() -> list:
    """A box on a pole, its flash going off."""
    rays = [(1, [[-66 + 30 * math.cos(math.radians(a)), 44 + 30 * math.sin(math.radians(a))],
                 [-66 + 74 * math.cos(math.radians(a)), 44 + 74 * math.sin(math.radians(a))]]) for a in (110, 145, 180, 215, 250)]
    return [(0, _box(-38, 6, 62, 82)), (0, icons.arc(-8, 44, 20, 20, 90, 450, 8)), (0, [[12, 6], [12, -98]]), (0, [[-20, -98], [44, -98]])] + rays


def _pit() -> list:
    """Two ledges and the spikes between them."""
    return [(0, [[-100, -20], [-46, -20], [-46, -90]]), (0, [[100, -20], [46, -20], [46, -90]]),
            (1, [[-44, -90], [-30, -50], [-15, -90], [0, -50], [15, -90], [30, -50], [44, -90]])]


def _coat(step: int = 0) -> list:
    """The player in a coat down to the ground."""
    flare = (62, 78)[step]
    return [(0, [[-34, 18], [-flare, -92], [flare, -92], [34, 18]]), (0, _box(-34, 18, 34, 84)), (1, [[-12, 66], [-12, 46]]), (1, [[12, 66], [12, 46]]),
            (0, [[0, 18], [0, -92]]), (1, [[-34, 18], [0, -16], [34, 18]]), (0, [[-46, -20], [-82, -48]]), (0, [[46, -20], [82, -48]])]


def _trousers() -> list:
    """Jeans, worn low: a belt, a pocket, two legs."""
    return [(0, [[-60, 80], [-70, -92], [-18, -92], [0, 14], [18, -92], [70, -92], [60, 80], [-60, 80]]), (1, [[-62, 56], [62, 56]]),
            (1, [[20, 44], [24, 16], [50, 16]]), (1, [[0, 80], [0, 40]])]


def _claw(open_: bool = True) -> list:
    """The claw of a grab machine."""
    d = 62 if open_ else 34
    return [(0, [[0, 100], [0, 44]]), (0, _box(-26, 14, 26, 44)), (0, [[-22, 14], [-d, -18], [-d + 26, -58]]), (0, [[22, 14], [d, -18], [d - 26, -58]])]


def _bike(step: int = 0) -> list:
    """A mountain bike, wheels as octagons."""
    tilt = (0, 16)[step]
    return icons.arrange([(0, icons.arc(-56, -40, 38, 38, 90, 450, 8)), (0, icons.arc(56, -40, 38, 38, 90, 450, 8)),
                          (1, [[-56, -40], [-20, 26], [36, 20], [-4, -40], [-56, -40]]), (1, [[-4, -40], [-26, 40]]), (1, [[-42, 40], [-12, 40]]),
                          (1, [[56, -40], [32, 48], [56, 56]])], turn=tilt)


def _window(down: bool = True) -> list:
    """A car window, wound half way down, and its handle."""
    return [(0, [[-96, -40], [-96, 10], [-40, 84], [96, 84], [96, -40], [-96, -40]]), (1, [[-96, 6], [96, 6]] if down else [[-60, 58], [96, 58]]),
            (0, [[-96, -40], [-96, -92], [96, -92], [96, -40]]), (1, [[20, -66], [60, -66], [60, -52]])]


def _sprouts(n: int, cut: bool = False) -> list:
    """A row of crops; cut: stumps."""
    out = []
    for i in range(n):
        x = -84 + 168 * i / (n - 1)
        out += [(1, [[x, -30], [x, -10]])] if cut else [(1, [[x, -30], [x, 14]]), (0, [[x - 18, 40], [x, 14], [x + 18, 40]])]
    return out + [(1, [[-100, -30], [100, -30]])]


def _beam_down() -> list:
    """A beam from above that finds the player."""
    return [(1, [[-22, 100], [-74, -96]]), (1, [[22, 100], [74, -96]]), (1, [[-74, -96], [74, -96]])]


MAZE = [[[-100, 60], [-100, -100], [100, -100], [100, -60]], [[-60, 100], [100, 100], [100, -20]], [[-100, 60], [-20, 60], [-20, 20]],
        [[-60, 20], [-60, -60], [-20, -60]], [[20, 100], [20, -20], [-20, -20]], [[20, -60], [60, -60], [60, 60]]]
ROUTE = [[-80, 100], [-80, 80], [0, 80], [0, 0], [-40, 0], [-40, -40], [0, -40], [0, -80], [80, -80], [80, -40], [100, -40]]


def _maze(solved: bool = True) -> list:
    return [(0, w) for w in MAZE] + ([(1, ROUTE)] if solved else [])


def _chain() -> list:
    """Three links and a square pendant."""
    return [(0, icons.arc(x, 40 + abs(x) * .5, 26, 16, 0, 360, 6)) for x in (-74, -28, 28, 74)] + [(1, _box(-24, -60, 24, -12)), (0, [[0, 30], [0, -12]])]


def _yin() -> list:
    """Two halves of one circle, a dot in each."""
    s = [[0, 90], [30, 80], [44, 45], [30, 12], [0, 0], [-30, -12], [-44, -45], [-30, -80], [0, -90]]
    return [(0, icons.arc(0, 0, 90, 90, 90, 450, 18)), (1, s), (1, _box(-12, 34, 12, 56)), (0, _box(-12, -56, 12, -34))]


def _seesaw(tip: float = 0) -> list:
    """A plank on a wedge with a block at each end. tip: how far the left end is up."""
    return [(0, [[-96, -20 + tip], [96, -20 - tip]]), (1, [[-26, -90], [0, -20], [26, -90], [-26, -90]]),
            (1, _box(-94, -18 + tip, -56, 20 + tip)), (1, _box(56, -18 - tip, 94, 20 - tip))]


def _screen(glitch: bool = True) -> list:
    """The cabinet's tube, the picture torn into bands."""
    tube = [[-84, 80], [84, 80], [100, 60], [100, -60], [84, -80], [-84, -80], [-100, -60], [-100, 60], [-84, 80]]
    rows = [(1, [[-76, 46], [-20, 46], [-6, 20], [70, 20]]), (1, [[-50, -4], [10, -4], [24, -26], [78, -26]]), (1, [[-78, -50], [-24, -50]])]
    return [(0, tube)] + (rows if glitch else [])


def _house(door: bool = True) -> list:
    """A house out of steps."""
    return [(0, [[-70, -96], [-70, 10], [-96, 10], [-96, 34], [-48, 34], [-48, 62], [-20, 62], [-20, 88], [20, 88], [20, 62], [48, 62], [48, 34],
                 [96, 34], [96, 10], [70, 10], [70, -96], [-70, -96]])] + ([(1, [[-18, -96], [-18, -34], [18, -34], [18, -96]])] if door else [])


def _chart(k: int = 4) -> list:
    """Columns climbing, a star on the last."""
    tops = (-50, -14, 22, 60)
    out = [(0 if i < 3 else 1, _box(-96 + 50 * i, -96, -58 + 50 * i, tops[i])) for i in range(k)]
    return out


def _energy(left: int, of: int = 6) -> list:
    """An energy bar with `left` blocks in it."""
    return [(0, _box(-100, -24, 100, 24))] + [(1, _box(-94 + 32 * i, -16, -70 + 32 * i, 16)) for i in range(left)]


def _cards(k: int = 0) -> list:
    """A game of pairs: six tiles face down, a pair turned up."""
    out = [(0, _box(-90 + 64 * c, 8 - 88 * r, -40 + 64 * c, 80 - 88 * r)) for r in range(2) for c in range(3)]
    pair = ((0, 0), (2, 1)) if k == 0 else ((1, 0), (1, 1))
    return out + [(1, [[-65 + 64 * c - 14, 44 - 88 * r], [-65 + 64 * c, 62 - 88 * r], [-65 + 64 * c + 14, 44 - 88 * r], [-65 + 64 * c, 26 - 88 * r],
                       [-65 + 64 * c - 14, 44 - 88 * r]]) for c, r in pair]


def _warning() -> list:
    return [(0, [[0, 92], [-96, -76], [96, -76], [0, 92]]), (1, [[0, 34], [0, -22]]), (1, _box(-7, -54, 7, -40))]


def _crown() -> list:
    return [(0, [[-70, -40], [-84, 50], [-36, 4], [0, 64], [36, 4], [84, 50], [70, -40], [-70, -40]])]


def _pad() -> list:
    """A joystick and two buttons."""
    return [(0, _box(-96, -70, 96, -10)), (0, [[-46, -10], [-34, 46]]), (1, icons.arc(-32, 64, 18, 18, 90, 450, 8)), (1, _box(14, -50, 38, -28)),
            (1, _box(54, -50, 78, -28))]


def P(parts: list, colors=("white", "green"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    return icons.render(parts, colors, size, x, y, **how)


def player(size: float = 130, x: float = 0, y: float = 0, legs: str = "stand", arms: str = "down", eyes: str = "white", **how) -> list[list[int]]:
    return P(kid(legs, arms, **how), ("white", eyes), size, x, y)


# --- hollow block capitals: the title -----------------------------------------------------------------------------------
# A letter is outlines on a grid 5 wide and 7 high, strokes 2 thick.
BLOCK = {"1": [[(1, 0), (1, 5), (0, 5), (0, 6), (1, 7), (3, 7), (3, 0), (1, 0)]],
         "U": [[(0, 7), (0, 0), (5, 0), (5, 7), (3, 7), (3, 2), (2, 2), (2, 7), (0, 7)]],
         "P": [[(0, 0), (0, 7), (5, 7), (5, 2), (2, 2), (2, 0), (0, 0)], [(2, 4), (2, 5), (3, 5), (3, 4), (2, 4)]],
         "O": [[(0, 0), (0, 7), (5, 7), (5, 0), (0, 0)], [(2, 2), (2, 5), (3, 5), (3, 2), (2, 2)]],
         "N": [[(0, 0), (0, 7), (1.8, 7), (3.3, 3.4), (3.3, 7), (5, 7), (5, 0), (3.2, 0), (1.7, 3.6), (1.7, 0), (0, 0)]],
         "E": [[(0, 0), (0, 7), (5, 7), (5, 5.4), (2, 5.4), (2, 4.3), (4, 4.3), (4, 2.7), (2, 2.7), (2, 1.6), (5, 1.6), (5, 0), (0, 0)]]}
WIDE = {"1": 3}


def big(text: str, colors, height: float = 200, x: float = 0, y: float = 0, step: float = 0) -> list[list[int]]:
    """Hollow block capitals, one colour a letter (cycled). step: each letter stands that much higher than the one before."""
    u, out = height / 7, []
    width = sum(WIDE.get(c, 5) + 1 for c in text) - 1
    at = -width / 2
    for i, c in enumerate(text):
        for ring in BLOCK[c]:
            out += art.to_points([[[x + (at + a) * u, y + (b - 3.5) * u + step * (i - (len(text) - 1) / 2)] for a, b in ring]],
                                 art.COLORS[colors[i % len(colors)]], steps=2)
        at += WIDE.get(c, 5) + 1
    return out


def word(text: str, scheme: str, budget: int, height: float = 120, width: float = 300, y: float = 0) -> list[list[int]]:
    return m.lettering(text, "Futural", scheme, height, y=y, budget=budget, width=width)


def ground(y: float, color: str) -> list[list[int]]:
    return m.sheets((y,), color)


def tower(n: int, colors, crown: bool = False) -> list[list[int]]:
    """THE TOWER: n blocks, each a little out of line with the one below, and the player hopping on top. Six reach the ceiling."""
    h, w, out = 72, 118, []
    for i in range(n):
        dx = (-14, 12, -6, 16, -12, 8)[i]
        out += P([(0, _box(-w + dx, -330 + h * i, w + dx, -330 + h * i + h - 8))], (colors[i % len(colors)],), 100)
    top = -330 + h * n
    room = min(330 - top, 230)
    size = room / 2.12
    return out + player(size, 0, top + size * .98, "hop" if not crown else "stand", "up", crown=crown, eyes=colors[-1])


def one_up(k: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is sung: (points, motion, how)."""
    if k == 0:
        return big("1UP", ("yellow",), 190) + m.rays_round(8, "white", 262, 325), {11: 130}, "in a ring of rays"
    if k == 1:
        return big("1UP", ("green", "yellow", "yellow"), 170, y=-90) + player(88, 112, 88, "hop", "up"), {11: 150}, "and the player hopping on the last letter"
    if k == 2:
        return big("ONE", ("yellow",), 150, -140, -150, 60) + big("UP", ("green",), 190, 150, 150, 40), {11: 150}, "in words, climbing like stairs"
    if k == 3:
        return P([(0, _screen(False)[0][1])], ("green",), 320) + big("1UP", ("yellow", "white", "yellow"), 220), {8: 136, 11: 160}, "on the cabinet's screen"
    return big("1UP", ("white",), 330), {11: 50}, "alone, huge, in the silence"


# --- beams that play the drums ------------------------------------------------------------------------------------------

def drums(n: int, beat: float, beats: float, shapes: list[tuple], a: int, b: int, most: int = 13, **channels) -> list[Scene]:
    """A Program list that starts on bar n + beat and plays `beats` of the drum figure: every kick and clap brings the next
    shape, in the accent colour b; between them the same shape turns a notch on each half beat, in a. most: steps there is
    time to send; turns go first, never a hit."""
    struck = {round(4 * (k - n) + h - beat, 3) for k in range(n, n + 4) for h in hits(k)}
    struck = sorted(h for h in struck if 0 <= h < beats - .45)
    edges = sorted({0.0, *struck})
    for h in list(edges):                                   # the half beats that are not too near a hit
        nxt = min([e for e in edges if e > h] + [beats])
        t = h + .5
        while nxt - t >= .5 - 1e-6 and t < beats:
            edges.append(t)
            t += .5
    edges = sorted(set(edges))
    while len(edges) > most:
        gone = [e for e in edges if e and e not in struck]
        if not gone:
            break
        edges.remove(min(gone, key=lambda e: min([x for x in edges if x > e] + [beats]) - max(x for x in edges if x < e)))
    out, shape, lit = [], -1, a
    for i, e in enumerate(edges):
        end = edges[i + 1] if i + 1 < len(edges) else beats
        hit = e in struck
        shape += hit or i == 0
        group, picture, ch = shapes[shape % len(shapes)]
        turn = {} if ch.get("rotate", 0) >= 128 else {"rotate": (ch.get("rotate", 64) - 6 * i) % 65}
        seconds = (round(10 * end * BEAT) - round(10 * e * BEAT)) / 10
        out.append(Scene(group, picture, max(.2, seconds), {"zoom": 190, **ch, **turn, "size": 0 if hit else 46, "color": b if hit else a, **channels}))
    return out[-1:] + out[:-1]


def equal(shapes: list[tuple], seconds) -> list[Scene]:
    """A list of steps of the given lengths (one number, or one each), whole tenths."""
    seconds = seconds if isinstance(seconds, (list, tuple)) else [seconds] * len(shapes)
    out = [Scene(g, p, s, dict(ch)) for (g, p, ch), s in zip(shapes, seconds)]
    return out[-1:] + out[:-1]


# Each part of the song has shapes of its own.
CRATES = [spec(m.BOX, hmove=205), spec(m.SIDES, hmove=190), spec(m.OCTAGON, vmove=205), spec(m.RAILS, vmove=200)]                 # level 1: blocks
STEPS = [spec(m.STAIRS, hmove=225), spec(m.ZIGZAG, hmove=215), spec(m.DIAG, hmove=225), spec(m.VEE, vmove=205)]                  # level 2: stairs
LANES = [spec(m.BARS, hmove=215), spec(m.X, vmove=200), spec(m.CROSS, hmove=205), spec(m.HOURGLASS, vmove=205)]                   # level 3: lanes
COINS = [spec(m.STAR8, vmove=205), spec(m.WEDGES, hmove=210), spec(m.STAR12, vmove=200), spec(m.STAR5, hmove=205)]                # the hook: a burst
RINGS = [spec(m.RING, "arcs", hmove=205, vmove=190), spec(m.DASH_RING, "arcs", hmove=200, rotate=200), spec(m.SUN, "arcs", rotate=215),
         spec(m.SAW_RING, "arcs", rotate=225)]                                                                                    # level 4: tyres
ROWS_OF = [spec(m.FAN5, hmove=205), spec(m.Y3, hmove=215), spec(m.BARS, vmove=205), spec(m.WEDGES, hmove=190)]                    # level 5: furrows
BLADE = [spec(m.PINWHEEL, rotate=232), spec(m.SHARDS, rotate=245), spec(m.TREFOIL, rotate=225), spec(m.BLADES, rotate=250)]       # level 6: wheels


class Score(m.Score):
    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, DARK)
        self.table, self.missed = table, []

    def _free(self, at: float) -> float:
        """Seconds of wire there are for a cue that lands at `at`."""
        last = self.last(at)
        return at - (last.at if last else -9) - GAP

    def pic(self, n: float, beat: float, label: str, points, motion_, **tags) -> show.Cue | None:
        """One drawing, on bar n + beat. If it cannot be sent whole it is left out and noted."""
        at, reach = bar(n, beat), art.frame_bounds(points)
        if reach > art.PROJECTOR_LIMIT:                         # too big for the wall: the whole drawing a touch smaller
            points = art.shift(points, scale=(art.PROJECTOR_LIMIT - 2) / reach)
        cue = show.encode(show.frame(at - DRAWN_EARLY, label, points, motion_))
        if cue.seconds > self._free(cue.at) + 1e-6:
            self.missed.append(f"{where(at)}: {label} ({len(points)} points, {cue.seconds:.2f} s, room {self._free(cue.at):.2f} s)")
            return None
        return self._add(cue, **{"text": None, "beat_at": at, **tags})

    def budget(self, n: float, beat: float) -> int:
        """Points a drawing on bar n + beat may have."""
        writes = int((self._free(bar(n, beat) - DRAWN_EARLY) + 1e-6) / m.WRITE_SECONDS)
        return max(0, min(art.DRAW_POINT_BUDGET, (writes * m.WRITE_BYTES - m.FRAME_BYTES) // m.POINT_BYTES))

    def list(self, n: float, beat: float, label: str, scenes, switch: bool = False, **tags) -> show.Cue | None:
        """A Program list, exactly on bar n + beat, sent alone."""
        cue = show.program(bar(n, beat), label, scenes)
        if not switch:
            cue.commands = cue.commands[:1]
        if cue.seconds > self._free(cue.at) + 1e-6:
            self.missed.append(f"{where(cue.at)}: {label} ({len(scenes)} steps, {cue.seconds:.2f} s, room {self._free(cue.at):.2f} s)")
            return None
        return self._add(cue, **{"scenes": scenes, "beat_at": cue.at, **tags})

    def play(self, n: int, beat: float, beats: float, label: str, shapes, a: int, b: int, **channels) -> show.Cue | None:
        """Beams on the drums, from bar n + beat until the next picture."""
        return self.list(n, beat, f"{label}, on the drums", self.fitted(n, beat, beats, shapes, a, b, **channels), drums=(n, beat, beats))

    def fitted(self, n: int, beat: float, beats: float, shapes, a: int, b: int, **channels) -> list[Scene]:
        """`drums` with as many turns between the hits as there is time to send."""
        for most in range(13, 2, -1):
            scenes = drums(n, beat, beats, shapes, a, b, most=most, **channels)
            if show.command_seconds(scenes_command(scenes)) <= self._free(bar(n, beat)):
                break
        return scenes

    def lib(self, n: float, beat: float, look: str, label: str, colors=("green", "white"), motion_=None, row=None, **how) -> show.Cue | None:
        step = library.get(look).steps(colors=None if look.startswith("logo:") else colors, grid=G, **how)[0]
        if step.scenes:
            for scene in step.scenes:
                scene.channels["color"] = library.program_colors(colors)[0]
            return self.list(n, beat, label, step.scenes, look=look, row=row)
        move = {i: v for i, v in (motion_ or step.motion).items() if i != 5} or {11: 90}
        return self.pic(n, beat, label, step.points, move, look=look, row=row)

    def drop(self, n: int, beats: float, label: str, shapes, a: int, b: int, hues: tuple = ()) -> None:
        """The dark, then beams on the drums from the downbeat. hues: a colour a step instead of a and b."""
        self.dark(bar(n) - DARK, f"dark before bar {n}")
        scenes = self.fitted(n, 0, beats, shapes, a, b)
        for i, scene in enumerate(scenes if hues else []):
            scene.channels["color"] = hues[i % len(hues)]
        self.list(n, 0, f"{label}, on the drums", scenes, drop=True, drums=(n, 0, beats))

    def title(self, k: int) -> None:
        points, motion_, how = one_up(k)
        self.pic(UP[k], 2.93, f"1UP, {how}", points, motion_, text="1UP", up=k)

    def level(self, n: int, beat: float, colors) -> None:
        k = LEVELS[n]
        self.pic(n, beat, f"LEVEL {k}: the tower is {k} block{'s' if k > 1 else ''} high, and he hops on it", tower(k, colors), {8: 142, 11: 110}, tower=k)


# --- the song ------------------------------------------------------------------------------------------------------------

def _power_on(s: Score) -> None:
    """Bars 0-7: the melody alone. Beams in the air and no picture: one scan line, then more and more of the tube."""
    s.list(0, 0, "Power on: ONE green scan line, rolling up the wall", G.hold(spec(m.LINE, color=GREEN, rotate=64, vmove=165)), switch=True, look="beam:beam")
    s.lib(1, 2, "haze:light_sheet_sweep", "Power on: a second sheet sweeps over it", ("green", "white"))
    s.lib(2, 2, "haze:ceiling_and_floor", "Power on: the tube opens, a ceiling and a floor", ("green", "blue"), motion_={7: 146})
    s.lib(3, 2, "haze:gateway", "Power on: a doorway of light", ("blue", "green"))
    s.lib(4, 2, "haze:harp_sweep", "Power on: the scan lines stand up and sweep the room", ("green", "white"))
    s.lib(5, 2, "haze:scissor_planes", "Power on: two planes open and close like scissors", ("blue", "white"))
    s.list(6, 2, "Power on: beams by addition, one more every two beats", equal(
        [spec(p, color=c, rotate=r, hmove=170) for p, c, r in ((m.LINE, GREEN, 60), (m.X, GREEN, 56), (m.Y3, GREEN, 52), (m.FAN5, WHITE, 48))], .6))


def _attract(s: Score) -> None:
    """Bars 8-15: the hook over one held 808. A coin goes in; the first two 1UPs."""
    s.pic(8, 0, "Attract mode: a coin drops into the slot", P(_coin(), ("yellow", "yellow"), 120, 0, 130) + P([(0, _box(-60, -14, 60, 14)), (1, [[-34, 0], [34, 0]])],
          ("green", "white"), 260, 0, -190), {10: 140}, row=1)
    s.title(0)
    s.lib(9, 2.1, "logo:knot_badge", "Attract mode: the mark struck on the coin", palette="gold", motion_={8: 160})
    s.pic(10, .95, "Attract mode: three dogs in a row", [p for i, x in enumerate((-215, 0, 215)) for p in P(_dog(), ("white", "white"), 100, x, 0)] + ground(-74, "green"), {11: 170}, row=2)
    s.pic(10, 3.6, "Attract mode: one of them has a heart over it", P(_dog(), ("green", "white"), 170, 0, -90) + P(_heart(), ("red",), 70, 0, 170), {8: 140, 11: 90}, row=2)
    s.lib(11, 1.2, "geo:horizon_grid_run", "Attract mode: the grid runs to the horizon", ("green", "blue"))
    s.pic(12, .3, "Attract mode: INSERT COIN", m.stacked(["INSERT", "COIN"], "Futural", "gold", 96, scale=1.05), {11: 60}, text="INSERT COIN")
    s.title(1)
    s.list(13, .9, "Attract mode: stairs, a step every beat", equal([(g, p, {**ch, "color": (GREEN, GOLD)[i % 2], "rotate": 64 - 5 * i}) for i, (g, p, ch) in
                                                                    enumerate(STEPS)], .4))
    s.pic(13, 3.1, "Attract mode: the picture tears", P(_screen(), ("green", "white"), 280), {11: 235}, row=4)
    s.pic(14, 1.93, "Attract mode: a wall of players", [p for i, x in enumerate((-240, -80, 80, 240)) for p in
                                                       player(92, x, (0, 26)[i % 2], ("walk", "stride")[i % 2], plain=True)] + ground(-92, "green"), {11: 215}, row=4)
    s.list(15, .9, "Attract mode: three bursts for the shout, red", equal([spec(p, color=RED, rotate=r, zoom=200, hmove=200) for p, r in
                                                                          ((m.STAR8, 64), (m.STAR12, 56), (m.WEDGES, 48))], .4), row=4)


def _level1(s: Score) -> None:
    """Bars 16-23. Green. The kicks come in."""
    s.drop(16, 4, "LEVEL 1: crates of light tumble, green and white", CRATES, GREEN, WHITE)
    s.level(16, 2, ("green",))
    s.pic(17, .45, "Level 1: three players, all alike", [p for x in (-215, 0, 215) for p in player(105, x, 0, "stand", plain=True)] + ground(-103, "green"),
          {8: 140, 11: 120}, row=5)
    s.play(17, 2, 3, "Level 1: crates again", CRATES[2:] + CRATES[:2], WHITE, GREEN)
    s.pic(18, .65, "Level 1: the odd one out steps up in a box", player(100, -215, -40, plain=True) + player(100, 215, -40, plain=True)
          + player(110, 0, 50, "hop", "up", eyes="green") + P([(0, _box(-100, -100, 100, 100))], ("green",), 145, 0, 50), {11: 190}, row=5)
    if 16 in HAZE_DROPS:
        s.lib(18, 2.7, "haze:three_planes", "Level 1: three planes of light swing across the room", ("green", "white"))
    else:
        s.play(18, 2.6, 5, "Level 1: gates rush past", [spec(m.OCTAGON, vmove=200), spec(m.DIAMOND, hmove=205), spec(m.BOX, vmove=205)], GREEN, WHITE)
    s.pic(19, 2.1, "Level 1: far away, down a corridor, somebody small", P([(0, _box(-100, -100, 100, 100)), (0, _box(-62, -62, 62, 62)), (0, _box(-36, -36, 36, 36))],
          ("green",), 315) + player(62, 0, -34), {7: 134, 8: 134}, row=6)
    s.play(19, 3.6, 6, "Level 1: lanes", LANES, WHITE, GREEN)
    s.pic(20, 2.3, "Level 1: a speed camera goes off", P(_speed_camera(), ("white", "yellow"), 260), {8: 136, 11: 170}, row=7)
    s.lib(21, .5, "geo:horizon_grid_run", "Level 1: the road grid runs", ("green", "white"))
    s.pic(21, 3.6, "Level 1: a car ahead on the road", P(_road(), ("green", "white"), 320) + P(_car(), ("white", "red"), 105, 0, -170), {11: 210}, row=7)
    s.pic(22, 2.95, "Level 1: a chart climbs, and he is on top of it", P(_chart(), ("green", "yellow"), 260, 0, -70) + player(74, 205, 162, "hop", "up"), {8: 136, 11: 130}, row=8)
    s.play(23, .5, 3.4, "Level 1: the star of the hook, early", [COINS[0], CRATES[0], COINS[3], CRATES[2]], GREEN, WHITE)


def _level2(s: Score) -> None:
    """Bars 24-31. Yellow. The alarm, the pit, the long coat."""
    s.level(24, 0, ("green", "yellow"))
    s.pic(24, 3.0, "Level 2: a warning sign", P(_warning(), ("red", "white"), 270), {8: 140, 11: 180}, row=9)
    s.pic(25, 1.85, "Level 2: a pit full of spikes, and he is over it", P(_pit(), ("yellow", "red"), 320, 0, -40) + player(110, 0, 130, "hop", "up"), {11: 190}, row=9)
    s.play(25, 3.5, 7, "Level 2: stairs run", STEPS, GOLD, WHITE)
    s.pic(26, 3.0, "Level 2: the player in a coat down to the ground", P(_coat(), ("white", "yellow"), 290), {8: 150}, row=10)
    s.play(27, 1.5, 6.5, "Level 2: zigzags on the kicks", STEPS[1:] + STEPS[:1], WHITE, GOLD, wave=140)
    s.pic(28, 3.4, "Level 2: a new number plate", P([(0, _box(-100, -36, 100, 36))], ("yellow",), 310) + big("1UP", ("white",), 130), {8: 134, 11: 140}, row=11, text="1UP")
    s.play(29, 2, 5, "Level 2: a cross clicks round", [spec(m.CROSS, hmove=205), spec(m.X, vmove=205), spec(m.STAR4, hmove=200)], GOLD, WHITE)
    s.pic(30, 2.9, "Level 2: he heads a crate and coins fly out", player(110, 0, -200, "hop", "up") + P([(0, _box(-30, -30, 30, 30))], ("yellow",), 150, 0, 0)
          + [p for x, y in ((-150, 110), (0, 200), (150, 110)) for p in P(_coin(mark=False), ("yellow",), 60, x, y)], {8: 142, 11: 120}, row=12)
    s.play(31, 1.25, 2.75, "Level 2: ladders", [spec(m.ZIGZAG, vmove=225), spec(m.STAIRS, hmove=225)], GOLD, WHITE)


def _level3(s: Score) -> None:
    """Bars 32-39. Blue. The energy runs down, then a game of pairs."""
    s.level(32, 0, ("green", "yellow", "blue"))
    s.play(32, 2, 7, "Level 3: lanes of beams", LANES, BLUE, WHITE)
    s.pic(33, 1, "Level 3: a full energy bar", P(_energy(6), ("white", "green"), 300, 0, 0), {8: 138, 11: 100}, row=13)
    s.pic(33, 3.5, "Level 3: one block left in it", P(_energy(1), ("red", "red"), 310, 0, 0) + player(80, 0, 170, "low"), {11: 235}, row=13)
    s.pic(34, 1.85, "Level 3: he signs in with three letters", big_line("CEE", "cyan") + P([(0, [[-100, 0], [100, 0]])], ("yellow",), 280, 0, -170), {11: 60}, row=14, text="CEE")
    s.play(34, 3.5, 7.5, "Level 3: a weave", [spec(m.BARS, hmove=190), spec(m.X, hmove=190), spec(m.CROSS, vmove=190), spec(m.HOURGLASS, vmove=190)], CYAN, WHITE)
    said = token(s.table, 14)
    s.pic(35, 3.6, "Level 3: a card game, two of a kind turned up", P(_cards(0), ("blue", "yellow"), 225 if said else 300, 0, 85 if said else 0)
          + (word(said, "white", 46, 110, 290, -235) if said else []), {11: 120}, row=14, text=said)
    s.play(36, 1.5, 4.5, "Level 3: rails", [spec(m.RAILS, vmove=200), spec(m.BOX, vmove=205), spec(m.SIDES, hmove=200)], BLUE, CYAN)
    s.pic(37, .4, "Level 3: a second player joins", player(180, -160, 0, "walk", "point", look=8) + P(kid("walk", "point", look=8), ("cyan", "white"), 180, 160, 0, mirror=True),
          {8: 136, 11: 190}, row=15)
    s.play(37, 2, 4.6, "Level 3: three shouts, three stars", COINS, BLUE, WHITE)
    s.lib(38, .6, "prog:animation_a:12", "Level 3: every day: the projector's own calendar, its pages flipping", ("white",), row=16)


def big_line(text: str, color: str) -> list[list[int]]:
    """Squared single-stroke capitals, wide apart: the letters of a score table."""
    return m.lettering(text, "Futural", {"cyan": "cyan", "yellow": "gold"}[color], 230, y=20, budget=60, width=250)


def _hook(s: Score, n: int, again: bool) -> None:
    """The hook: 40-47, and 72-79 with every picture moved on."""
    a, b = (GOLD, GREEN) if again else (GOLD, WHITE)
    c = ("yellow", "white") if not again else ("green", "yellow")
    s.drop(n, 4, f"1UP TIME: coins burst, {'yellow and green' if again else 'yellow and white'}", COINS[again:] + COINS[:again], a, b)
    s.title(2 + again)
    said = token(s.table, 38 if again else 18)
    if not again:
        s.pic(n + 1, 1.7, "1UP: three lives", [p for x in (-215, 0, 215) for p in P(_heart(), ("red",), 90, x, 90 if said else 0)]
              + (word(said, "white", 40, 170, 290, -150) if said else []), {11: 190}, row=18, text=said)
        s.play(n + 1, 3.5, 5, "1UP: pinwheels", BLADE, GOLD, WHITE)
        s.pic(n + 2, 2, "1UP: three dogs, one of them lit", [p for x, col in ((-215, "white"), (0, "yellow"), (215, "white")) for p in P(_dog(), (col, "green"), 98, x, 0)],
              {8: 146, 11: 190}, row=19)
    else:
        s.pic(n + 1, 1.7, "1UP: a life breaks, two are left", P(_heart(True), ("white", "red"), 130, 0, 120) + P(_heart(), ("red",), 60, -240, 120) + P(_heart(), ("red",), 60, 240, 120)
              + (word(said, "red", 34, 170, 290, -160) if said else []), {11: 215}, row=38, text=said)
        s.play(n + 1, 3.5, 5, "1UP: rings rush out", RINGS, GOLD, GREEN)
        s.pic(n + 2, 2, "1UP: the dogs run", [p for x, y, col in ((-190, 100, "white"), (20, -20, "yellow"), (215, -140, "green")) for p in P(_dog(1), (col, "white"), 105, x, y)],
              {8: 138, 11: 240}, row=39)
    s.play(n + 2, 3.6, 7, "1UP: a star clicks round", [COINS[3], COINS[1], spec(m.STAR7, vmove=205)], b, a)
    if not again:
        s.pic(n + 3, 2.6, "1UP: the picture tears", P(_screen(), ("green", "white"), 300), {11: 245}, row=20)
    else:
        s.pic(n + 3, 2.6, "1UP: his eyes, wide, and the frame shaking", P([(0, _box(-100, -80, 100, 80)), (1, _box(-60, -30, -22, 40)), (1, _box(22, -30, 60, 40)), (1, [[-41, 20], [-41, -10]]),
                                                                       (1, [[41, 20], [41, -10]])], ("white", "green"), 300), {11: 250}, row=40)
    s.play(n + 4, 0, 6, "1UP: fans", ROWS_OF, a, b)
    if not again:
        s.pic(n + 4, 2.7, "1UP: they all run at him", [p for i, x in enumerate((-235, -80, 75)) for p in player(90, x, (0, 24)[i % 2], ("walk", "stride")[i % 2], look=10, plain=True)]
              + player(110, 240, 10, "stride", "swing", look=10, eyes="green"), {11: 230}, row=21)
    else:
        s.pic(n + 4, 2.7, "1UP: he goes over the top of them", [p for i, x in enumerate((-215, 0, 215)) for p in player(90, x, -190, ("walk", "stride")[i % 2], plain=True)]
              + player(130, 0, 120, "hop", "up", eyes="green"), {8: 138, 11: 220}, row=41)
    age = number(s.table, 22 if not again else 42, 2)
    s.pic(n + 5, 1.7, "1UP: he walks away from a house" + (", a number over him" if age else ""), P(_house(), c, 150, -165, -60) + player(100, 180, -110, "stride", "swing", look=10)
          + (big_number(age, 180, 90) if age else []), {8: 136, 11: 200}, row=22 if not again else 42, text=age)
    s.play(n + 5, 3.1, 7, "1UP: the wheel", BLADE if again else [COINS[2], COINS[0], spec(m.PENTAGON, vmove=205)], b, a)
    s.pic(n + 6, 2.3, "1UP: the smallest one fills the house", P(_house(False), c, 320) + (player(190, 0, -130, "stand", "up", crown=again, eyes="green")),
          {8: 138, 11: 170}, row=23 if not again else 43)
    s.pic(n + 7, 1.5, "1UP: small, bigger, grown", [p for x, z, leg in ((-245, 55, "walk"), (-85, 100, "stride"), (150, 175, "stand")) for p in player(z, x, -170 + z * .96, leg)],
          {8: 138, 11: 200}, row=24 if not again else 44)


def big_number(text: str, x: float, y: float) -> list[list[int]]:
    return art.shift(m.lettering(text, "Futural", "gold", 110, budget=24, width=70), dx=x, dy=y)


def _level4(s: Score) -> None:
    """Bars 48-55. Yellow and blue. Toys, the claw, the drive."""
    s.level(48, 0, ("blue", "yellow"))
    said = token(s.table, 25)
    s.pic(48, 3.1, "Level 4: a joystick and two buttons", P(_pad(), ("white", "yellow"), 230 if said else 290, 0, 100 if said else 0)
          + (word(said, "gold", 58, 100, 315, -190) if said else []), {11: 140} if said else {8: 140, 11: 150}, row=25, text=said)
    s.play(49, 1, 7, "Level 4: tyres of light", RINGS, GOLD, BLUE)
    s.pic(50, 2.8, "Level 4: the claw comes down and misses", P(_claw(), ("yellow",), 200, -60, 130) + player(105, 150, -200, "low", look=-10), {8: 140, 11: 150}, row=26)
    s.play(51, 1.5, 6, "Level 4: a tunnel", [spec(m.RING, "arcs", hmove=190, vmove=215), spec(m.OCTAGON, hmove=205), spec(m.DASH_RING, "arcs", rotate=190, vmove=205)], BLUE, WHITE)
    s.pic(52, 1.2, "Level 4: out of sight: he is half off the screen", P([(0, [[-100, 100], [60, 100], [60, -100], [-100, -100]])], ("blue",), 300) +
          player(150, 200, -40, "stride", "swing", look=12, plain=True), {8: 138, 11: 150}, row=27)
    s.play(52, 3, 7, "Level 4: a sawtooth wheel", RINGS[2:] + RINGS[:2], GOLD, WHITE)
    s.pic(53, 2.7, "Level 4: the car, flat out", P(_road(), ("blue", "white"), 325) + P(_car(1), ("yellow", "white"), 120, 0, -160), {11: 240}, row=27)
    s.pic(54, 2.0, "Level 4: a window winds down", P(_window(), ("yellow", "white"), 260), {8: 140, 11: 120}, row=28)
    s.play(54, 3.6, 7.4, "Level 4: spokes", [spec(m.STAR12, rotate=215), spec(m.WEDGES, rotate=230), spec(m.STAR8, rotate=205)], BLUE, GOLD)
    s.pic(55, 2.9, "Level 4: a mountain bike goes up on one wheel", P(_bike(1), ("white", "yellow"), 280), {8: 138, 11: 170}, row=28)


def _level5(s: Score) -> None:
    """Bars 56-63. Green. The farm, the light from above, the maze, the ledge."""
    s.level(56, 2, ("green", "blue", "yellow"))
    s.pic(57, 1.3, "Level 5: rows of crops", P(_sprouts(5), ("green", "yellow"), 300, 0, 90) + P(_sprouts(4), ("green", "yellow"), 320, 0, -160), {8: 136, 11: 170}, row=29)
    s.play(57, 3.5, 7, "Level 5: furrows, cut in fans", ROWS_OF, GREEN, WHITE)
    s.pic(58, 2.2, "Level 5: a light from above finds him", P(_beam_down(), ("white", "yellow"), 330) + player(130, 0, -180, "stand", "up"), {8: 144, 11: 100}, row=30)
    s.play(58, 3.6, 7, "Level 5: fans both ways", ROWS_OF[1:] + ROWS_OF[:1], WHITE, GREEN)
    s.pic(59, 3.0, "Level 5: the maze, and the way through it", P(_maze(), ("green", "yellow"), 310), {8: 140}, row=30)
    s.play(60, .6, 6, "Level 5: a trap of crossed beams", [spec(m.X, hmove=205), spec(m.HOURGLASS, vmove=205), spec(m.STAR4, hmove=200)], GREEN, GOLD)
    s.pic(60, 3.2, "Level 5: the coin counter, full", P(_coin(), ("yellow", "yellow"), 150, -190, 0) + art.shift(m.lettering("X99", "Futural", "white", 170, budget=44, width=150), dx=130),
          {11: 80}, row=31, text="X99")
    s.lib(61, .9, "geo:nested_squares", "Level 5: squares inside squares, tumbling", ("green", "yellow"))
    s.pic(61, 3.1, "Level 5: he rocks on the edge", P([(0, [[-100, -30], [10, -30], [10, -100]])], ("green",), 320) + player(140, 20, 45, "stride", "up", look=12), {11: 230}, row=31)
    s.play(62, .7, 6, "Level 5: links of light", [spec(m.FOUR_RINGS, "arcs", hmove=190, rotate=170), spec(m.RING, "arcs", vmove=205), spec(m.DASH_RING, "arcs", rotate=200)], GOLD, GREEN)
    price = number(s.table, 32, 6)
    s.pic(62, 3.7, "Level 5: a chain" + (" and the line's number on the counter" if price else ""), P(_chain(), ("yellow", "white"), 290, 0, 60 if price else -10)
          + (m.lettering(price, "Futural", "white", 90, y=-215, budget=44, width=220) if price else []), {11: 150}, row=32, text=price)
    s.play(63, 2, 3, "Level 5: stage lights for the club", [spec(m.FAN5, rotate=0, hmove=215), spec(m.WEDGES, hmove=215), spec(m.Y3, rotate=0, hmove=215)], GREEN, WHITE)


def _level6(s: Score) -> None:
    """Bars 64-71. Blue and yellow. Low and high, the jeans, the see-saw."""
    s.level(64, .6, ("green", "yellow", "blue"))
    s.play(64, 2.3, 7, "Level 6: wheels", BLADE, BLUE, WHITE)
    s.pic(65, .8, "Level 6: low: he is under the floor", P([(0, [[-100, 0], [100, 0]])], ("blue",), 320, 0, -80) + player(120, -120, -205, "low", look=6), {11: 180}, row=33)
    s.pic(65, 3.0, "Level 6: high: he is on the roof", P([(0, [[-100, 0], [100, 0]])], ("yellow",), 320, 0, 60) + player(125, 120, 183, "stand", "up"), {8: 140, 11: 150}, row=33)
    s.play(66, .6, 6, "Level 6: blades", BLADE[2:] + BLADE[:2], GOLD, BLUE)
    s.pic(66, 3.2, "Level 6: he has traded two limbs for coins", _short_of_an_arm(), {8: 138, 11: 140}, row=34)
    s.pic(67, 1.6, "Level 6: jeans, worn low", P(_trousers(), ("blue", "yellow"), 270), {8: 150, 11: 140}, row=34)
    s.lib(68, .2, "logo:knot_diamond", "Level 6: the mark in a diamond, tumbling", palette="aqua", motion_={8: 170, 11: 60})
    s.play(68, 2, 7, "Level 6: scissors of light", [spec(m.X, hmove=205), spec(m.CROSS, vmove=205), spec(m.HOURGLASS, hmove=200)], BLUE, WHITE)
    s.pic(69, 1.0, "Level 6: two halves of one circle", P(_yin(), ("white", "blue"), 290), {6: 150}, row=35)
    said = token(s.table, 35)
    up = 90 if said else 0
    s.pic(69, 3.9, "Level 6: a see-saw, a block at each end, him in the middle", P(_seesaw(18), ("white", "yellow"), 310 - up, 0, up - 80) + player(100, 0, 28 + .8 * up, "stand", "up")
          + (word(said, "cyan", 46, 100, 290, -250) if said else []), {11: 160}, row=35, text=said)
    s.play(70, 1.6, 6, "Level 6: wheels again", BLADE[1:] + BLADE[:1], WHITE, GOLD)
    s.pic(71, .5, "Level 6: a front door with two shadows in it, and he is off", P(_house(False), ("yellow",), 200, -120, -20) + player(95, -165, -120, "stand", plain=True)
          + player(80, -70, -135, "stand", plain=True) + player(110, 210, -120, "stride", "swing", look=12), {11: 215}, row=36)


def _short_of_an_arm() -> list[list[int]]:
    """The player with one arm and one leg missing, and the two of them in a box with a price in coins."""
    parts = kid("stand", "down")
    body = [q for i, q in enumerate(parts) if i not in (3, 5)]              # his left limbs
    limbs = [(0, [[-70, 66], [-34, 24]]), (0, [[30, 74], [30, 18], [12, 18]])]
    return (P(body, ("white", "white"), 190, -130, 0) + P([(1, _box(-100, 0, 80, 92))] + limbs, ("white", "yellow"), 165, 205, 20)
            + [p for x in (120, 200, 280) for p in P(_coin(mark=False), ("yellow",), 48, x, -80)])


def _continue(s: Score) -> None:
    """Bars 79-81. The 808 slides, one kick, silence and the title alone; then the count on three kicks."""
    s.play(79, 3, 5, "The 808 slides: steps running down", [spec(m.STAIRS, hmove=225), spec(m.DIAG, hmove=225), spec(m.VEE, vmove=205)], GOLD, WHITE)
    s.dark(bar(80, .8), "the beat stops: dark")
    s.title(4)
    s.list(81, 0, "CONTINUE? three beams, two beams, one beam, on the three kicks", equal(
        [spec(m.Y3, color=GOLD, rotate=64, zoom=150), spec(m.X, color=GOLD, rotate=64, zoom=150), spec(m.LINE, color=RED, rotate=140)], (.4, .4, .9)), count=True)


def _bonus(s: Score) -> None:
    """Bars 82-87. Everything back, and every colour."""
    def all_six(n, beat, beats, shapes, label):
        scenes = s.fitted(n, beat, beats, shapes, WHITE, WHITE)
        for i, scene in enumerate(scenes):
            scene.channels["color"] = HUES[i % 6]
        s.list(n, beat, f"{label}, a colour a step, on the drums", scenes, drums=(n, beat, beats))

    s.drop(82, 4, "BONUS STAGE: the coins burst in every colour", [COINS[2], RINGS[2], COINS[1]], WHITE, WHITE, HUES)
    s.pic(82, 3.2, "Bonus stage: 1UP, a colour a letter, and rays in the colours left over", big("1UP", ("red", "yellow", "cyan"), 210) + m.radial(3, ("green",), 330, 270)
          + m.radial(3, ("purple",), 330, 270, 60), {8: 134, 11: 215}, text="1UP")
    all_six(83, 1.25, 4, BLADE + COINS, "Bonus stage: wheels")
    s.pic(84, 0, "Bonus stage: THE TOWER, six blocks, six colours, and he wears the crown", tower(6, SIX, crown=True), {8: 138, 11: 200}, tower=6)
    all_six(84, 2, 6, [CRATES[2], CRATES[0], COINS[0]], "Bonus stage: gates")
    s.lib(85, 1.2, "logo:knot_rainbow", "Bonus stage: the mark in every colour", motion_={8: 190})
    all_six(85, 3, 6, ROWS_OF, "Bonus stage: fans")
    s.pic(86, 2.2, "Bonus stage: three players, arms up", [p for i, (x, y) in enumerate(((-215, -40), (0, 60), (215, -40))) for p in
                                                        P(kid("hop", "up"), (SIX[2 * i], SIX[2 * i + 1]), 130, x, y)], {8: 140, 11: 240}, row=51)
    all_six(87, 0, 4, COINS[1:] + BLADE, "Bonus stage: the last burst")
    s.pic(87, 2.6, "Bonus stage: small, bigger, grown, every one a colour", [p for x, z, leg, c in ((-245, 55, "walk", "green"), (-85, 100, "stride", "cyan"), (150, 175, "stand", "purple"))
                                                                         for p in P(kid(leg, "up"), (c, "yellow"), z, x, -170 + z * .96)], {8: 138, 11: 230}, row=52)


def _scores(s: Score) -> None:
    """Bars 88-95. The drums without the voice, then only a tail: the credits, and the tube goes out."""
    s.lib(88, .5, "prog:animation_b:12", "High scores: the projector's own cube, turning", ("cyan",))
    s.lib(89, 2.4, "logo:knot_viewfinder", "High scores: the mark in the corners of the screen", palette="mono", motion_={8: 146, 11: 70})
    first, last = ARTIST.upper().split()
    s.pic(90, 2, "Credit: the artist, first on the table", m.stacked([first, last], "Futural", "gold", 88, scale=1.02), {11: 45}, text=ARTIST.upper())
    s.pic(92, 1.5, "Credit: the title, and him on the step up", big("ONE", ("yellow",), 150, -140, -150, 60) + big("UP", ("green",), 150, 150, 60, 40) + player(80, 215, 250, "stand", "up"), {11: 45}, text=TITLE.upper())
    s.list(94, 0, "Power off: ONE green scan line", G.hold(spec(m.LINE, color=GREEN, rotate=64, vmove=165)))
    s.dark(bar(END), "power off")


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    for part in (_power_on, _attract, _level1, _level2, _level3, lambda s: _hook(s, 40, False), _level4, _level5, _level6, lambda s: _hook(s, 72, True),
                 _continue, _bonus, _scores):
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(s.cues)


if __name__ == "__main__":
    for c in cues():
        print(f"{c.at:7.2f}  {where(getattr(c, 'beat_at', c.at)):42} {len(c.points or []):4d} pts  slack {c.slack or 0:5.2f}  {c.label}")
