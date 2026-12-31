"""Big Drip by Fivio Foreign: a frozen chain melts, runs, and freezes again as diamonds.

The song is NOT in the repo (put the MP3 at music/big-drip.mp3, which git ignores), and neither are its words (a
pasted page at music/big-drip-lyrics.txt, also ignored). What is here is the show, written against the file.

THE GRID, measured on the 168.307 s file: 140.00 BPM, the first downbeat at 0.105 s, so bar n starts at
0.105 + 1.7143 n seconds. (A beat tracker reads it as 70, one bar for every two.) Evidence: the summed onsets of
the lows and of the mids both peak at 140.00 exactly; folded over eight beats, the snare sits on beat 3 of the
first bar and beat 4 of the second, the drill pattern, and its attack is within 2 ms of this grid from 30 s to
150 s; the 808 comes in on the bar line at bars 18, 26, 40, 50, 66, 74 and 82. The 808 then plays an eight-bar
figure: a long note on bars 1, 3 and 5, two short ones late in bars 2 and 6, and nothing at all in bar 4.

    bars  0-7    talking over a pad, no drums to speak of
    bars  8-15   the snare arrives; more talking
    bars 16-31   the hook. No 808 for two bars, then six with it; two without, six with
    bars 32-39   verse, the 808 gone
    bars 40-55   verse, the 808 back (bars 48-49 without it)
    bars 56-65   verse, ten bars without the 808
    bars 66-71   a four-line refrain, twice: the 808 in short stabs
    bars 72-87   the hook again: the same recording, 56 bars (96.000 s) later, up to bar 84
    bars 88-     no drums; an echo dying away, inaudible from about bar 92

THE STORY. Everything in this show is made of ice, and it is on the clock.

  * Bars 0-7, COLD AIR: haze only. Sheets of light, planes, a harp, a corkscrew, a gate. Nothing drawn.
  * Bars 8-15, FROZEN: icicles grow down from a ledge on the snare, a block of ice turns, and the chain is found
    inside it, frosted solid.
  * Bars 16-31, THE THAW: the title hangs with icicles off its letters. The 808 is the first drop to land, and the
    chain runs. Fire melts it, a link bends, a hard frost cracks right across the wall and shatters.
  * Bars 32-39, REFREEZE: violet and still. A clock with horns, a level beam, then a wristwatch that stops.
  * Bars 40-55, MELTWATER: ice cube, a shoe in a puddle, coins, a phone, a heart that splits, a bottle that pours.
  * Bars 56-65, HARD FROST: ten bars of clean pictures, one or two to a line, no bass.
  * Bars 66-71: an imp jumps out of the dark, a cup, a grin with ice in the teeth.
  * Bars 72-87, THE PRISM: the hook once more, and at bar 74 the ice is clear at last and splits white light. That is
    the only warm colour in the song and the only rainbow (bars 74-79). At bar 82 it is white: the chain whole
    again, hung with a diamond.
  * Bars 88-92: the title, one last drop, its ripple, dark.

THE MOTIF is the splash: a crown of water where each 808 entry lands. 3 prongs at bar 18, then 5, 7, 9, and 13 in
every colour at bar 74. `crown_prongs` holds the sizes and a test keeps them growing.

COLOUR: white, cyan, blue and violet, nothing else, until the prism. Fire is blue here. Program lists keep to
white, blue and violet, because the projector's "cyan" is a segment colour with other hues in it.

Where the words go: the loop under the voice repeats every eight bars, so its median spectrum was taken off and
what was left read by eye, syllable by syllable (`SUNG`, seconds into the song). Good to about 0.05 s where the
808 is out, a quarter of a beat where it is in. Lines that swear, name a person or a group, or are about sex,
drugs or weapons get beams, cracks or a harmless picture; no word of theirs can reach the wall. Five neutral words
are looked up on the page by row and position and matched by hash; without the page the pictures carry on alone.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import BLUE, VIOLET, WHITE, busy, spec

TITLE, ARTIST = "Big Drip", "Fivio Foreign"
AUDIO = "music/big-drip.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "big-drip-lyrics.txt"
DURATION, BPM, BAR0 = 168.307, 140.0, 0.105
G = motion.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(-1, "cold air"), (8, "frozen"), (16, "the thaw"), (18, "the thaw: first drop"), (24, "the thaw: held"),
            (26, "the thaw: second drop"), (32, "refreeze"), (40, "meltwater"), (48, "meltwater: held"),
            (50, "meltwater: again"), (56, "hard frost"), (66, "the imp"), (72, "the hook again"), (74, "THE PRISM"),
            (80, "clear ice"), (82, "diamonds"), (86, "credits"), (88, "the last drop")]
DROPS = (18, 26, 40, 50, 74, 82)         # the 808 comes in out of a blackout
SLAMS = (66,)                            # and here out of a frame that is dark first (the line before runs too close)
# A haze sweep goes in between the pictures of about one drop in three, by the song's own dice: bars 26 and 40.
_dice = random.Random("big-drip")
HAZE_DROPS = tuple(n for n in sorted(DROPS + SLAMS) if _dice.random() < 1 / 3)
PEAK, PEAK_END = 74, 80                  # the only rainbow
ENCORE = 56                              # the second hook is the first one this many bars later
END = 92.25
GAP = show.COMMAND_GAP_SECONDS + 0.11    # from one cue landing to the next one starting to send
COLD = {"white", "cyan", "blue", "purple"}

ICE, FROST, DEEP, DUSK = ("cyan", "white"), ("white", "cyan"), ("blue", "white"), ("purple", "white")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    n = (t - BAR0) / BAR
    return f"bar {n:.2f}  {next((name for first, name in reversed(SECTIONS) if n >= first - 1e-6), SECTIONS[0][1])}"


# --- the voice ---------------------------------------------------------------------------------------------------

# When each line of the page starts, in seconds (row 1 is the first line under the page's heading). The hook's rows
# 63-74 are rows 15-26 again, 96 s later.
_FIRST = (0.16, 1.42, 2.68, 3.74, 5.00, 6.37, 8.33, 11.39)
_TALK = (16.28, 18.49, 19.55, 21.94, 23.76, 26.26)
_HOOK = (27.97, 28.87, 31.37, 32.30, 34.79, 36.51, 38.03, 39.05, 41.82, 45.05, 46.81, 48.27)
_VERSE = (51.94, 55.40, 57.77, 59.70, 63.80, 65.68, 69.35, 69.98, 71.60, 73.62, 75.04, 76.83, 78.78, 79.79, 82.95, 86.09,
          89.71, 91.42, 93.04, 94.84, 96.50, 97.91, 99.91, 101.07, 103.12, 104.43, 105.53, 107.45, 110.22, 111.08, 112.78,
          114.53, 117.11, 117.90, 119.63, 121.36)
_LAST = (147.94,)
LINES = _FIRST + _TALK + _HOOK + _VERSE + tuple(round(t + ENCORE * BAR, 2) for t in _HOOK) + _LAST

# The moment inside a line that a picture lands on: {name of the moment: (row of the page, seconds)}.
SUNG = {
    "gaze": (14, 26.80), "title": (15, 27.97), "heart": (16, 29.22), "fire": (19, 35.55), "fire again": (20, 37.35),
    "spin": (21, 38.50), "fold": (22, 39.92), "coat": (23, 42.90), "pin again": (25, 47.22),
    "clock": (28, 56.12), "arrow": (29, 57.77), "level": (29, 58.78), "freeze": (30, 59.70), "dial": (30, 60.52),
    "dial stops": (30, 61.70), "bag": (31, 64.02), "cube": (34, 70.80), "question": (36, 73.80), "shoe": (37, 75.95),
    "coin": (38, 77.15), "coins": (38, 78.00), "phone": (39, 79.30), "split": (40, 81.02), "bottle": (41, 82.98),
    "pour": (41, 84.20), "pair": (42, 87.10), "lock": (43, 89.72), "imp": (43, 90.62), "eyes": (44, 91.62),
    "cup": (45, 93.36), "shield": (45, 94.18), "calendar": (46, 95.64), "lipstick": (47, 96.96), "plus": (48, 98.19),
    "no plus": (48, 99.03), "hand": (49, 99.92), "no": (49, 100.78), "ring": (50, 101.64), "stone": (50, 102.52),
    "shut": (51, 103.66), "smile": (52, 105.00), "camera": (53, 106.24), "label": (54, 108.08), "no label": (54, 109.00),
    "cup again": (55, 110.24), "glance": (56, 111.08), "whirl": (56, 111.94), "imp jumps": (57, 113.248),
    "burst": (58, 114.54), "grin": (58, 115.80), "crown": (59, 117.36), "round": (60, 118.76), "imps": (61, 119.64),
    "burst again": (62, 121.38), "grin again": (62, 122.65),
}

# The five words that may appear: {second it is sung at: (row of the page, word of that row, digest)}.
VOCALS = {61.7: (30, -1, "336074805fc8"), 77.15: (38, 3, "8d2ac8b58ead"),
          105.0: (52, -1, "489f719cadf9"), 106.24: (53, -1, "2cea274d0bed"), 110.24: (55, 0, "7bdb25401e8f")}


def moment(name: str, encore: bool = False) -> float:
    """The bar (with its fraction) a named moment is sung at; encore: the same moment of the second hook."""
    return (SUNG[name][1] - BAR0) / BAR + (ENCORE if encore else 0)


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line of the page on the time it is sung at, and notes if the page is not the one measured."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and all(name.lower() in lines[0].lower() for name in (TITLE, ARTIST)):
        lines = lines[1:]                # the page's own heading
    rows = [Slot((t - BAR0) / BAR, 4, "line", ("song", 0), text=lines[i] if i < len(lines) else None, yours=i < len(lines),
                 role=f"line {i + 1}") for i, t in enumerate(LINES)]
    return rows, [f"expected {len(rows)} lines, found {len(lines)}"] if lines and len(lines) != len(rows) else []


def token(rows: list[Slot], name: str) -> str | None:
    """The one word of the page a moment may show, or None (no page, another page, or no word for it)."""
    if SUNG[name][1] not in VOCALS:
        return None
    row, k, digest = VOCALS[SUNG[name][1]]
    words = re.findall("[a-z0-9]+", (rows[row - 1].text or "").lower())
    word = words[k] if -len(words) <= k < len(words) else ""
    return word.upper() if hashlib.sha256(word.encode()).hexdigest()[:12] == digest else None


# --- things made of ice ([(role, stroke)] in a box of -100..100, like shows/icons.py) -------------------------------

_arc, _all = icons.arc, icons.arrange


def _drop(x: float, y: float, r: float, role: int = 1) -> tuple:
    """A drop of water hanging point up, its round end centred on (x, y)."""
    return (role, [[x, y + 2.1 * r], [x - r, y], [x - 0.6 * r, y - 0.8 * r], [x + 0.6 * r, y - 0.8 * r], [x + r, y], [x, y + 2.1 * r]])


def _spike(x: float, y: float, w: float, h: float, role: int = 1) -> tuple:
    """An icicle: w wide at the top (y), h long."""
    return (role, [[x - w / 2, y], [x, y - h], [x + w / 2, y]])


def chain(k: int = 0) -> list:
    """The chain, round no neck: 0 frosted solid with icicles off the links, 1 dripping, 2 snapped, 3 whole, with a
    diamond and its sparkle."""
    curve = [(92 * u / 40, 92 - 118 * (1 - (u / 40) ** 2)) for u in range(-40, 41)]
    along = [0.0]
    for (x0, y0), (x1, y1) in zip(curve, curve[1:]):
        along.append(along[-1] + math.hypot(x1 - x0, y1 - y0))
    out, n = [], 11
    reach = along[-1] / (n - 1)          # links sit at even steps along the curve, so each one meets the next
    for i in range(n):
        j = min(range(1, 80), key=lambda q: abs(along[q] - i * reach))
        (x, y), (x0, y0), (x1, y1) = curve[j], curve[j - 1], curve[j + 1]
        turn = math.degrees(math.atan2(y1 - y0, x1 - x0))
        if k == 2 and i > 5:
            x, y, turn = x + 6, y - 5 * (i - 5), turn - 6 * (i - 5)
        piece = [(0, [[-0.5 * reach, 0], [0.5 * reach, 0]])] if i % 2 else [(0, _arc(0, 0, 0.68 * reach, 0.42 * reach, 0, 360, 6))]
        out += _all(piece, turn=turn, dx=x, dy=y)
    if k == 0:
        out += [_spike(-58, 12, 12, 34), _spike(-28, -22, 13, 44), _spike(0, -34, 15, 62), _spike(28, -22, 13, 38), _spike(58, 12, 12, 30)]
    elif k == 1:
        out += [_drop(-44, -48, 8), _drop(0, -76, 12), _drop(44, -36, 7)]
    elif k == 3:
        out += [(1, [[-26, -38], [26, -38], [38, -54], [0, -100], [-38, -54], [-26, -38]]), (1, [[-38, -54], [38, -54]]),
                (1, [[-14, -54], [0, -100], [14, -54]])]
    return out


def ledge(k: int = 0) -> list:
    """Icicles along a ledge, longer on every step; on the last they drip."""
    lengths = (62, 110, 84, 150, 70, 126, 58)
    grow = (0.3, 0.62, 1.0, 1.0)[k % 4]
    out, x = [[-100, 92]], -100
    for h in lengths:
        w = 200 / len(lengths)
        out += [[x + w * 0.5, 92 - h * grow], [x + w, 92]]
        x += w
    drips = [_drop(-43 + 86 * i, (-84, -62)[i], 9) for i in range(2)] if k % 4 == 3 else []
    return [(0, out), (1, [[-100, 99], [100, 99]])] + drips


def drip(k: int = 0) -> list:
    """One drop: 0 swelling on its icicle, 1 let go, 2 most of the way down, 3 the ripple where it went in."""
    k %= 4
    if k == 3:
        return [(0, _arc(0, -62, 92, 24, 0, 360, 14)), (1, _arc(0, -62, 48, 12, 0, 360, 10)), _drop(0, -8, 11)]
    y = (22, -14, -46)[k]
    out = [(0, [[-34, 100], [0, 40], [34, 100]]), _drop(0, y, (20, 24, 26)[k])]
    return out + ([(1, [[-11, y + 74], [-11, y + 104]]), (1, [[11, y + 74], [11, y + 104]])] if k else [])


def crown(prongs: int) -> list:
    """The splash a drop throws up: a crown of water with this many prongs, a bead over every other one."""
    rim, beads = [], []
    for i in range(prongs):
        u = 2 * i / (prongs - 1) - 1
        dip = math.sqrt(1 - u * u)
        tall, x = 62 + 40 * dip, 94 * u
        rim += [[70 * (u - 1 / (prongs - 1)), -52 - 12 * dip], [x, -50 + tall * (1 if i % 2 == 0 else 0.66)]]
        if i % 2 == 0 and 0 < i < prongs - 1 or prongs == 3 and i == 1:
            beads.append(_drop(x, -50 + tall + 12, 6))
    rim.append([74, -52])
    return [(0, rim), (1, _arc(0, -66, 98, 22, 180, 360, 8)), *beads]


def crystal(k: int = 0) -> list:
    """A snow crystal: 0 bare arms, 1 branched, 2 a hexagonal plate."""
    out = []
    for i in range(3):
        a = math.radians(30 + 60 * i)
        out.append((0, [[-98 * math.cos(a), -98 * math.sin(a)], [98 * math.cos(a), 98 * math.sin(a)]]))
    if k % 3 == 2:
        return out + [(1, _arc(0, 0, r, r, 0, 360, 6)) for r in (34, 66)]
    for i in range(6):
        c, s = math.cos(math.radians(30 + 60 * i)), math.sin(math.radians(30 + 60 * i))
        for r, w in ((52, 24),) + (((78, 15),) if k % 3 else ()):
            out.append((1, [[(r + w) * c - w * s, (r + w) * s + w * c], [r * c, r * s], [(r + w) * c + w * s, (r + w) * s - w * c]]))
    return out


def cracks(k: int = 0) -> list:
    """Ice giving way: two cracks from the middle, then more on every step, then the rings between them."""
    paths = []
    for i, a in enumerate((20, 200, 110, 290, 65, 245, 155, 335)[:2 + 2 * (k % 4)]):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        kink = 11 if i % 2 else -11
        paths.append((0 if i < 4 else 1, [[0, 0], [34 * c - kink * s, 34 * s + kink * c], [62 * c + kink * s, 62 * s - kink * c], [98 * c, 98 * s]]))
    return paths


def block(k: int = 0) -> list:
    """A cube of ice: 0 whole, 1 with a crack and a puddle."""
    hexa = _arc(0, 6, 88, 88, 90, 450, 6)
    out = [(0, hexa), (0, [[-76, 50], [0, 6], [76, 50]]), (0, [[0, 6], [0, -82]]), (1, [[-52, 14], [-52, -22]]), (1, [[-34, 2], [-34, -14]])]
    return out + ([(1, [[52, 34], [34, 6], [50, -14], [36, -44]]), (1, [[-100, -96], [-40, -90], [30, -98], [100, -92]])] if k % 2 else [])


def coldfire(k: int = 0) -> list:
    """A flame, leaning one way and then the other; it is drawn blue. A drop falls off it: something is melting."""
    lean = (-1, 1, -0.4)[k % 3]
    tall = (78, 92, 100)[k % 3]
    outer = [[0, -70], [-46, -46], [-58, 0], [-34, 34], [-26, 10], [12 * lean, tall], [24, 22], [40, 40], [58, -4], [44, -48], [0, -70]]
    inner = [[0, -56], [-22, -34], [-16, -8], [6 * lean, 30], [18, -10], [22, -34], [0, -56]]
    return [(0, outer), (1, inner)] + ([_drop(0, -96, 7)] if k % 3 else [])


def link(k: int = 0) -> list:
    """Three links in a row: 0 in a row, 1 the middle one folded over."""
    side = _arc(0, 0, 36, 20, 0, 360, 8)
    if not k % 2:
        return _all([(0, side)], dx=-60) + _all([(1, side)]) + _all([(0, side)], dx=60)
    bent = [[-34, -34], [-14, 6], [0, 26], [14, 6], [34, -34], [20, -42], [4, -10], [0, -2], [-4, -10], [-20, -42], [-34, -34]]
    return _all([(0, side)], turn=58, dx=-52, dy=-46) + [(1, bent)] + _all([(0, side)], turn=-58, dx=52, dy=-46)


def coat(k: int = 0) -> list:
    """A quilted winter coat: 0 plain, 1 glittering."""
    body = [[-24, 78], [-60, 62], [-94, -30], [-66, -42], [-48, 14], [-50, -84], [50, -84], [48, 14], [66, -42], [94, -30], [60, 62],
            [24, 78], [-24, 78]]
    out = [(0, body), (1, [[0, 78], [0, -84]])] + [(1, [[-48, y], [48, y]]) for y in (32, -6, -46)]
    return out + (_all(icons.ICONS["sparkle"].draw(0), scale=0.24, dx=-84, dy=84) + _all(icons.ICONS["sparkle"].draw(0), scale=0.24, dx=84, dy=84)
                  if k % 2 else [])


def horned_clock(k: int = 0) -> list:
    """A clock with a little pair of horns; the hand jumps a quarter on each step."""
    a = math.radians(90 - 90 * k)
    return [(0, _arc(0, -14, 76, 76, 0, 360, 12)), (1, [[-58, 38], [-84, 92], [-24, 60]]), (1, [[58, 38], [84, 92], [24, 60]]),
            (1, [[56 * math.cos(a), -14 + 56 * math.sin(a)], [0, -14], [30 * math.cos(a - 2), -14 + 30 * math.sin(a - 2)]])]


def wristwatch(k: int = 0) -> list:
    """A wristwatch: 0 running, 1 stopped, frozen to its strap with icicles, stones round the bezel."""
    out = [(0, _arc(0, 6, 48, 48, 0, 360, 10)), (0, [[-28, 46], [-24, 98], [24, 98], [28, 46]]), (0, [[-28, -34], [-24, -70], [24, -70], [28, -34]]),
           (1, [[0, 38], [0, 6], [22, -8]])]
    if k % 2:
        out += [_spike(-16, -70, 12, 24), _spike(4, -70, 14, 34), _spike(-56, 0, 8, 40), _spike(56, 0, 8, 34)]
        out += [(1, [[62 * c, 6 + 62 * s], [84 * c, 6 + 84 * s]]) for c, s in ((math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (35, 145))]
    return out


def rucksack(k: int = 0) -> list:
    """A rucksack: 0 shut, 1 hopping, something bright in it."""
    out = [(0, [[-58, -86], [-62, 20], [-40, 62], [40, 62], [62, 20], [58, -86], [-58, -86]]), (0, _arc(0, 62, 20, 28, 180, 0, 4)),
           (1, [[-40, -70], [-40, -16], [40, -16], [40, -70], [-40, -70]]), (1, [[-60, 14], [60, 14]])]
    return _all(out, dy=8, turn=9) + [(1, [[x, 92], [1.3 * x, 100]]) for x in (-54, 54)] if k % 2 else out


def shoe(k: int = 0) -> list:
    """A trainer, side on: 0 on the ground, 1 in the puddle it has melted, drops flying."""
    out = [(0, [[-86, 50], [-50, 58], [-26, 34], [22, 4], [74, -8], [94, -30], [92, -46], [-88, -46], [-94, 0], [-86, 50]]),
           (1, [[-92, -28], [94, -28]]), (1, [[-18, 26], [-2, 42]]), (1, [[0, 14], [16, 30]]), (1, [[18, 4], [32, 18]])]
    return out + ([(1, _arc(0, -62, 100, 16, 180, 360, 6)), _drop(-60, 84, 8), _drop(62, 40, 8)] if k % 2 else [])


def dollar(k: int = 0) -> list:
    """A coin: 0 one, 1 with two more coming down behind it."""
    ess = [[26, 30], [0, 42], [-26, 26], [-18, 4], [18, -4], [26, -26], [0, -42], [-26, -30]]
    coin = [(0, _arc(0, 0, 78, 78, 0, 360, 12)), (1, ess), (1, [[0, 58], [0, -58]])]
    if not k % 2:
        return coin
    return _all(coin, scale=0.72, dy=-20) + [(0, _arc(x, y, 22, 26, 0, 360, 7)) for x, y in ((-76, 64), (76, 52))]


def phone(k: int = 0) -> list:
    """A phone: 0 ringing with a heart on it, 1 with a plus, 2 with the plus struck out."""
    out = [(0, [[-42, -92], [-42, 92], [42, 92], [42, -92], [-42, -92]]), (0, [[-10, -80], [10, -80]])]
    if k % 3 == 0:
        heart = [[0, -30], [-28, 4], [-22, 26], [0, 14], [22, 26], [28, 4], [0, -30]]
        return out + [(1, heart)] + [(1, _arc(0, 0, r, r, a - 24, a + 24, 3)) for r in (68, 90) for a in (0, 180)]
    out += [(1, [[-24, 10], [24, 10]]), (1, [[0, 34], [0, -14]])]
    return out + ([(1, [[-92, -70], [92, 88]]), (1, [[-92, 88], [92, -70]])] if k % 3 == 2 else [])


def split_heart(k: int = 0) -> list:
    """A heart of ice: 0 whole, a glint on it, 1 split down the middle, 2 in two halves, melting."""
    half = [[0, 44], [-30, 80], [-72, 72], [-92, 30], [-66, -24], [0, -88]]
    jag = [[0, 44], [-14, 20], [12, 0], [-10, -26], [6, -50], [0, -88]]
    if k % 3 == 0:
        return [(0, half + [[66, -24], [92, 30], [72, 72], [30, 80], [0, 44]]), (1, [[-66, 34], [-56, 54], [-36, 58]])]
    gap = (6, 14)[k % 3 - 1]
    left = [[x - gap, y] for x, y in half + jag[::-1][1:]]
    right = [[-x + gap, y] for x, y in half] + [[x + gap, y] for x, y in jag[::-1][1:]]
    return _all([(0, left)], turn=(0, 9)[k % 3 - 1]) + _all([(1, right)], turn=(0, -9)[k % 3 - 1]) + ([_drop(0, -20, 8), _drop(0, -76, 7)] if k % 3 == 2 else [])


def bottle(k: int = 0) -> list:
    """A bottle of water: 0 standing, 1 tipped over and pouring."""
    out = [(0, [[-12, 96], [-12, 70], [-34, 46], [-34, -92], [34, -92], [34, 46], [12, 70], [12, 96], [-12, 96]]),
           (1, [[-34, 14], [-12, 22], [12, 8], [34, 16]]), (1, [[-34, -24], [34, -24]]), (1, [[-34, -58], [34, -58]])]
    if not k % 2:
        return out
    return _all(out, scale=0.74, turn=118, dx=30, dy=44) + [(1, [[-44, 4], [-60, -26], [-62, -60]]), _drop(-62, -90, 9), _drop(-36, -58, 7), _drop(-86, -48, 6)]


def lock(k: int = 0) -> list:
    """A padlock: 0 shut, 1 sprung open."""
    shackle = [[-34, 12], [-34, 48], [-18, 72], [18, 72], [34, 48], [34, 12]]
    if k % 2:
        shackle = [[-34, 12], [-34, 66], [-18, 92], [18, 92], [34, 66], [34, 48]]
    out = [(0, [[-60, 12], [60, 12], [60, -86], [-60, -86], [-60, 12]]), (0, shackle), (1, _arc(0, -28, 12, 12, 270, 630, 6)), (1, [[0, -40], [0, -62]])]
    return out + ([(1, [[60, 74], [84, 88]]), (1, [[62, 52], [92, 54]])] if k % 2 else [])


def imp(k: int = 0) -> list:
    """A small imp: 0 scowling, 1 with its tongue out, horns up."""
    d = 8 * (k % 2)
    out = [(0, [[-30, 62], [0, 56], [30, 62], [84, 98], [70, 36], [74, -8], [44, -62], [0, -92], [-44, -62], [-74, -8], [-70, 36], [-84, 98], [-30, 62]]),
           (1, [[-50, 24 + d], [-14, 4], [-40, -4], [-50, 24 + d]]), (1, [[50, 24 + d], [14, 4], [40, -4], [50, 24 + d]]),
           (1, [[-36, -30], [-14, -46], [14, -46], [36, -30]])]
    return out + ([(1, [[-10, -46], [-6, -70], [8, -70], [10, -46]])] if k % 2 else [])


def cup(k: int = 0) -> list:
    """A silver cup: 0 plain, 1 shining."""
    out = [(0, [[-46, 78], [-38, 14], [-10, -18], [-10, -56], [-38, -76], [38, -76], [10, -56], [10, -18], [38, 14], [46, 78], [-46, 78]]),
           (1, [[-44, 62], [-80, 58], [-68, 18], [-36, 8]]), (1, [[44, 62], [80, 58], [68, 18], [36, 8]])]
    return out + ([(1, [[0, 88], [0, 100]]), (1, [[-54, 86], [-68, 98]]), (1, [[54, 86], [68, 98]]), (1, [[0, 54], [0, 22]])] if k % 2 else [])


def shield(k: int = 0) -> list:
    """A shield: 0 plain, 1 with something glancing off it."""
    out = [(0, [[0, 92], [70, 68], [64, -20], [0, -92], [-64, -20], [-70, 68], [0, 92]]), (1, [[0, 92], [0, -92]]), (1, [[-68, 22], [68, 22]])]
    return out + ([(1, [[100, 10], [74, 34], [100, 62]])] if k % 2 else [])


def calendar(k: int = 0) -> list:
    """A week on the wall with its last two days boxed; 1 ticks them."""
    out = [(0, [[-92, -70], [-92, 70], [92, 70], [92, -70], [-92, -70]]), (0, [[-92, 38], [92, 38]]), (1, [[-50, 88], [-50, 54]]), (1, [[50, 88], [50, 54]]),
           (1, [[8, 16], [44, 16], [44, -36], [8, -36], [8, 16]]), (1, [[50, 16], [84, 16], [84, -36], [50, -36], [50, 16]])]
    return out + ([(0, [[14, -10], [24, -26], [38, 8]]), (0, [[56, -10], [66, -26], [78, 8]])] if k % 2 else [])


def lipstick(k: int = 0) -> list:
    """A lipstick: 0 wound up, 1 with a glint."""
    out = [(0, [[-34, -92], [-34, -10], [34, -10], [34, -92], [-34, -92]]), (1, [[-26, -10], [-26, 22], [26, 22], [26, -10]]),
           (1, [[-20, 22], [-20, 58], [20, 92], [20, 22]])]
    return out + (_all(icons.ICONS["sparkle"].draw(0), scale=0.26, dx=66, dy=66) if k % 2 else [])


def halt(k: int = 0) -> list:
    """A flat hand in a ring: no."""
    return _all(icons.ICONS["hand"].draw(0), scale=0.72) + [(1, _arc(0, 0, 96, 96, 0, 360, 14))]


def ring(k: int = 0) -> list:
    """A ring with a stone: 0 the band and the diamond, 1 the stone far too big, throwing light."""
    s, y = ((1.0, 34), (1.6, 22))[k % 2]
    stone = [[-22, 18], [22, 18], [36, 0], [0, -34], [-36, 0], [-22, 18]]
    out = [(0, _arc(0, -44, 52, 50, 60, 480 - 360 + 360, 10)), *_all([(1, stone), (1, [[-36, 0], [36, 0]])], scale=s, dy=y + 14)]
    return out + ([(1, [[-60, 70], [-86, 92]]), (1, [[60, 70], [86, 92]]), (1, [[0, 82], [0, 100]])] if k % 2 else [])


def smile(k: int = 0) -> list:
    """A round face: 0 beaming, 1 grinning, with ice across the teeth."""
    out = [(0, _arc(0, 0, 94, 94, 0, 360, 14)), (1, _arc(-34, 26, 12, 14, 0, 180, 3)), (1, _arc(34, 26, 12, 14, 0, 180, 3))]
    if not k % 2:
        return out + [(1, _arc(0, -8, 54, 46, 200, 340, 6))]
    out += [(1, [[-60, -10], [60, -10], [42, -48], [0, -62], [-42, -48], [-60, -10]]), (1, [[-54, -30], [-36, -14], [-18, -46], [0, -14], [18, -46], [36, -14], [54, -30]])]
    return out + _all(icons.ICONS["sparkle"].draw(0), scale=0.22, dx=72, dy=-62)


def camera(k: int = 0) -> list:
    """A camera: 0 waiting, 1 its flash going off."""
    out = [(0, [[-90, -56], [90, -56], [90, 34], [38, 34], [24, 58], [-24, 58], [-38, 34], [-90, 34], [-90, -56]]), (1, _arc(0, -10, 32, 32, 0, 360, 8))]
    return out + ([(1, [[62 + 14 * c, 66 + 14 * s], [62 + 38 * c, 66 + 34 * s]]) for c, s in ((1, 0), (.7, .7), (0, 1), (-.7, .7))] if k % 2 else [])


def tag(k: int = 0) -> list:
    """A swing tag on its string: 0, and 1 struck through."""
    out = [(0, [[-94, 0], [-56, 44], [86, 44], [86, -44], [-56, -44], [-94, 0]]), (1, _arc(-58, 0, 9, 9, 0, 360, 5)), (1, [[-66, 6], [-88, 52], [-60, 84]]),
           (1, [[-24, 14], [64, 14]]), (1, [[-24, -14], [40, -14]])]
    return out + ([(1, [[-80, -84], [92, 88]]), (1, [[-80, 88], [92, -84]])] if k % 2 else [])


def tiara(k: int = 0) -> list:
    """A crown of icicles, stood on its head."""
    return [(0, [[-80, -50], [-92, 40], [-50, -6], [-28, 72], [0, 4], [28, 72], [50, -6], [92, 40], [80, -50], [-80, -50]]), (1, [[-76, -30], [76, -30]])]


DRAWN = {"chain": (chain, 4), "ledge": (ledge, 4), "drip": (drip, 4), "crystal": (crystal, 3), "cracks": (cracks, 4), "block": (block, 2),
         "coldfire": (coldfire, 3), "link": (link, 2), "coat": (coat, 2), "horned_clock": (horned_clock, 4), "wristwatch": (wristwatch, 2),
         "rucksack": (rucksack, 2), "shoe": (shoe, 2), "dollar": (dollar, 2), "phone": (phone, 3), "split_heart": (split_heart, 3),
         "bottle": (bottle, 2), "lock": (lock, 2), "imp": (imp, 2), "cup": (cup, 2), "shield": (shield, 2), "calendar": (calendar, 2),
         "lipstick": (lipstick, 2), "halt": (halt, 1), "ring": (ring, 2), "smile": (smile, 2), "camera": (camera, 2), "tag": (tag, 2),
         "tiara": (tiara, 1)}
# The ones another show may want, in the shared kit under names of their own.
MINE = {
    "drip_chain": icons.Icon(chain, 4, {11: 80}, "a chain with icicles off it, then dripping, snapped, and whole with a diamond"),
    "drip_ledge": icons.Icon(ledge, 4, {11: 70}, "icicles growing down from a ledge, then dripping"),
    "drip_falls": icons.Icon(drip, 4, {11: 60}, "a drop swells on an icicle, lets go, falls and leaves a ripple"),
    "drip_crown": icons.Icon(lambda k=0: crown(3 + 2 * (k % 4)), 4, {8: 165}, "the splash a drop throws up, more prongs each step"),
    "drip_cracks": icons.Icon(cracks, 4, {11: 90}, "cracks running out across ice, more each step"),
    "drip_watch": icons.Icon(wristwatch, 2, {8: 150}, "a wristwatch that freezes solid"),
    "drip_imp": icons.Icon(imp, 2, {11: 90}, "a small horned imp scowling, then sticking its tongue out"),
}
icons.add(MINE, {"drip_chain": (3, {"party"}), "drip_ledge": (2, {"calm"}), "drip_falls": (2, {"calm"}), "drip_crown": (4, {"party"}),
                 "drip_cracks": (4, {"peak"}), "drip_watch": (3, {"party"}), "drip_imp": (3, {"party"})})


def P(name: str, k: int = 0, colors: tuple = ICE, size: float = 290, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points: one of this song's (DRAWN), or one of shows/icons.py's own."""
    if name in DRAWN:
        return icons.render(DRAWN[name][0](k), colors, size, x, y, **how)
    return icons.icon(name, k, colors, size, x, y, **how)


def splash(prongs: int, colors: tuple, size: float = 300) -> list[list[int]]:
    """The motif in two colours, or, given all six, with every prong and bead a colour of its own."""
    if len(colors) < 6:
        return icons.render(crown(prongs), colors, size)
    (_, rim), pool, *beads = crown(prongs)
    spears = [(0, rim[i:i + 3]) for i in range(0, len(rim) - 2, 2)]
    return icons.render([*spears, pool, *beads], colors, size, each=True)


def frost(colors=("blue",), k: int = 0) -> list[list[int]]:
    """Two long icicles of light down each side of the wall: the cold round a picture."""
    out = []
    for sx in (-1, 1):
        for x, h in ((318, (560, 420)[k % 2]), (262, (300, 480)[k % 2])):
            out += motion.segs([((sx * x, 318), (sx * (x - 14), 318 - h))], colors[0])
    return out


def drip_title(k: int, budget: int) -> list[list[int]]:
    """The title, three ways: 0 white and cyan with icicles off its letters, 1 in two lines, big, dripping, 2 violet
    and small over its own ripple."""
    word = TITLE.upper()
    if k == 0:
        ice = icons.render([_spike(x, 0, 12, h, 0) for x, h in ((-94, 42), (-62, 66), (-33, 30), (14, 74), (46, 38), (72, 58), (94, 34))], ("cyan",), 300, y=-78)
        return motion.lettering(word, scheme="white", height=185, y=20, budget=budget - len(ice), width=312) + ice
    big, drop = word.split()
    if k == 1:
        ice = icons.render([_drop(-52, -86, 7), _drop(4, -92, 9), _drop(60, -84, 6)], ("cyan",), 330)
        top = motion.lettering(big, scheme="white", height=200, y=165, budget=(budget - len(ice)) // 2, width=250)
        return top + motion.lettering(drop, scheme="cyan", height=200, y=-95, budget=budget - len(ice) - len(top), width=300) + ice
    pond = icons.render([(0, _arc(0, 0, 96, 16, 0, 360, 14)), _drop(0, 34, 9)], ("cyan", "white"), 310, y=-190)
    return motion.lettering(word, scheme="violet", height=170, y=95, budget=budget - len(pond), width=305) + pond


# --- lists the projector runs by itself (white, blue and violet only) ------------------------------------------------

def ripple(a=BLUE, b=WHITE, k=0):
    """A drop goes in: rings running out from a point, the last one breaking up."""
    return [spec(motion.STAR12, color=b, rotate=230, size=(0, 30)[k % 2])] + [
        spec((motion.RING, motion.DASH_RING)[i == 3], "arcs", color=(a, b)[i % 2], size=(170, 110, 50, 0)[i], rotate=200 + 10 * k, vmove=(0, 190)[k % 2],
             hmove=(190, 0)[k % 2]) for i in range(4)]


def shatter(a=WHITE, b=BLUE, k=0):
    """Ice breaking: splinters thrown a different way on every eighth."""
    pics = (motion.SHARDS, motion.STAR7, motion.BLADES, motion.WEDGES)
    return [spec(pics[(i + k) % 4], color=(a, b)[i % 2], rotate=(64 - 11 * i) % 65, size=(0, 40)[i % 2], zoom=215, hmove=(210, 0)[k % 2], vmove=(0, 210)[k % 2])
            for i in range(8)]


def facets(a=WHITE, b=VIOLET, k=0):
    """A cut stone turned under a lamp: diamond, hourglass, star, each a notch round."""
    pics = (motion.DIAMOND, motion.HOURGLASS, motion.STAR4, motion.OCTAGON)
    return [spec(pics[(i + k) % 4], color=(a, b)[i % 2], rotate=(64 - 8 * i) % 65, size=(0, 50)[i % 2], zoom=200, vflip=(0, 150)[i % 4 == 3], hmove=(0, 205)[k % 2])
            for i in range(8)]


def prism(k=0):
    """White light in, every colour out."""
    fans = (motion.FAN5, motion.WEDGES, motion.STAR12, motion.STAR8)
    return [spec(fans[(i + k) % 4], color=motion.RAINBOW[i % 7], rotate=(64 - 9 * i) % 65, zoom=215, hmove=(205, 0)[i % 2], vmove=(0, 210)[i % 2]) for i in range(7)]


# --- the score --------------------------------------------------------------------------------------------------------

class Score(motion.Score):
    """motion.Score with 0.1 s of slack on every send. A picture is one frame, whole on its moment, thinned to the
    room the wire has; whatever cannot be sent in time is noted in `missed`."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar)
        self.rows, self.missed = rows, []

    def room(self, at: float) -> int:
        return super().room(at - (GAP - motion.CUE_GAP))

    def pic(self, n: float, label: str, points, move: dict | None = None, least: float = 0.72, **tags) -> show.Cue | None:
        room = self.room(bar(n))
        if len(points) > room:
            if room < least * len(points):
                self.missed.append(f"{where(bar(n))}: {label} ({len(points)} points, room for {room})")
                return None
            points = motion.shape_fit(points, room)
            if len(points) > room:
                points = art.fit_point_budget(points, room)
        return self.picture(label, [(bar(n), points)], move or {11: 90}, **tags)

    def sung(self, name: str, label: str, points, move: dict | None = None, encore: bool = False, **tags) -> show.Cue | None:
        """A picture whole on a named moment of the voice, with the page's word under it if there is one."""
        word, text = token(self.rows, name), None
        if word:
            lettered = motion.lettering(word, scheme="white", height=125, y=-225, budget=min(motion.cost(word, "Futural"), 46), width=300)
            if len(points) + len(lettered) <= self.room(bar(moment(name))):
                points, text = art.shift(points, scale=0.72, dy=95) + lettered, word
                if set(move or {}) != {11}:
                    move = {11: 110}         # a spin or a coin flip would turn the word round with the picture
        cue = self.pic(moment(name, encore), label, points, move, text=text, **tags)
        if cue:
            cue.moment = name
        return cue

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4) -> show.Cue | None:
        """Beams on bar n, the list shortened to what can be sent since the cue before."""
        last = self.last(bar(n))
        while len(specs) > 2:
            cue = show.program(bar(n), label, self.grid.fit(specs, beats))
            commands = cue.commands[:1] if last is not None and show.is_program(last) else cue.commands
            if last is None or bar(n) - show.cue_seconds(commands) - last.at >= GAP - 1e-9:
                cue.program = label
                return self._add(cue, scenes=cue.program_scenes)
            specs, beats = specs[:-1], beats * (len(specs) - 1) / len(specs)
        self.missed.append(f"{where(bar(n))}: {label} (no time to send the list)")
        return None

    def strike(self, n: int, label: str, specs: list[tuple], beats: float = 4) -> None:
        """The 808 comes in: dark for as long as the list takes to send, then all of it on the downbeat."""
        cue = show.program(bar(n), label, self.grid.fit(specs, beats))
        self.dark(bar(n) - cue.seconds - GAP, f"blackout before bar {n}")
        self._add(cue, scenes=cue.program_scenes)

    def library(self, n: float, name: str, colors: tuple = FROST, beats: float = 4, move: dict | None = None, k: int = 0) -> None:
        """One look from the shared library."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors, k=k)[0]
        if step.scenes:
            cue = self._add(show.program(bar(n), name, step.scenes), scenes=step.scenes)
        else:
            motion_ = move or {i: v for i, v in (step.motion or {}).items() if i != 5} or {8: 165}
            points = motion.hard_fit(step.points, self.room(bar(n))) if name.startswith("logo:") else step.points
            cue = self.pic(n, name, points, motion_, least=1)
        if cue:
            cue.look = name


crown_prongs = {18: 3, 26: 5, 40: 7, 50: 9, 74: 13}      # the splash at each 808 entry


def _cold_air(s: Score) -> None:
    """Bars 0-7: beams in the haze and nothing drawn. One sheet; more every bar or two; then stripped back."""
    s.library(0.6, "haze:light_sheet_sweep", ("blue",), move={10: 150, 11: 90})
    s.library(1.5, "haze:scanning_wall", ("purple", "blue"), move={9: 150})
    s.library(2.3, "haze:three_planes", ("blue", "white"), move={8: 165})
    s.library(3.2, "haze:harp_sweep", ("cyan", "blue"))
    s.library(4, "haze:corkscrew", ("purple", "white"), move={8: 170})
    s.library(5, "haze:laser_harp", ("cyan", "white"), move={11: 190})
    s.library(6, "haze:helix_storm", ("blue", "white"), move={8: 185, 11: 130})
    s.library(7, "haze:gateway", ("purple", "white"), move={7: 160, 8: 150})


def _frozen(s: Score) -> None:
    """Bars 8-15: the snare. Icicles grow; a block of ice turns; the chain is in it."""
    for k, what in enumerate(("Icicles, short, on a ledge", "They grow on the snare", "They reach half way down the wall", "They drip")):
        s.pic(8 + 0.45 * k, what, P("ledge", k, ICE if k < 2 else FROST, 325), {11: (150, 180, 210, 235)[k]})
    s.library(10, "prog:animation_b:12", ("blue",))
    s.pic(12, "The chain, frosted solid, turning", P("chain", 0, FROST, 310), {8: 160})
    s.lit(12.8, "Facets: a stone turned under a lamp, white and violet", facets(), 3)
    s.library(13.5, "logo:knot_gradient", FROST, move={11: 150, 8: 150})
    s.pic(14.4, "A drop swells on an icicle", P("drip", 0, ICE, 300), {11: 80})
    s.pic(14.95, "It lets go", P("drip", 1, ICE, 310), {11: 110})
    s.sung("gaze", "Two eyes, wide, in the cold", P("eyes", 0, FROST, 310), {11: 120})


def _hook(s: Score, first: int) -> None:
    """Bars 16-31 and 72-87. The same recording, so the same moments; the second time the ice is a prism."""
    again = first > 16
    p = first - 16
    hot = lambda cold: SIX if again else cold
    each = {"each": True} if again else {}
    room = s.room(bar(moment("title", again)))
    s.sung("title", "The title, hung with icicles" if not again else "The title in two lines, dripping", drip_title(int(again), min(room, 108)), {11: 70}, again,
           words=TITLE.upper())
    s.sung("heart", "A heart of ice, a glint on it", P("split_heart", 0, DUSK if again else ICE, 280), {8: 165}, again)

    # the first drop lands (bar 18, bar 74)
    n = 18 + p
    s.strike(n, "THE PRISM: white light in, every colour out" if again else "THE FIRST DROP LANDS: rings run out from a point",
             prism()[:5] if again else ripple(), 2.5 if again else 2)
    prongs = crown_prongs[n]
    s.pic(n + 0.78, f"The splash, {prongs} prongs", splash(prongs, hot(ICE), 325) + (motion.posts((-318, 318), "purple") if again else frost()),
          {8: 190 if again else 175}, crown=prongs)
    s.lit(n + 1.5, "Every colour: starbursts and rings on the sixteenths" if again else "The water runs: rings and sheets, blue and violet",
          motion.burst(k=0)[:8] if again else busy(motion.tunnel(BLUE, WHITE, 0))[:8], 2)
    s.pic(n + 2.15, "The chain drips" if not again else "The chain drips colour", P("chain", 1, hot(FROST), 310, **each), {8: 170}, least=0.6)
    s.sung("fire", "A blue flame under it" if not again else "The flame, burning every colour", P("coldfire", 0, hot(DEEP), 290, **each), {11: 150}, again)
    if again:
        s.pic(77.2, "A star of every colour, spinning", motion.radial(24, SIX), {6: 225})
    else:
        s.pic(21.2, "The flame leans the other way; a drop falls off it", P("coldfire", 2, ("blue", "cyan"), 300), {11: 170})
    s.sung("fire again", "The flame leans and stands taller", P("coldfire", 1, hot(ICE), 310, **each) + (motion.radial(8, SIX, 325, 270) if again else frost(("purple",), 1)[:8]),
           {11: 190}, again)
    s.sung("spin", "A snow crystal, spinning flat out", P("crystal", 0, hot(FROST), 315, **each), {6: 235}, again)
    if again:
        s.library(79.05, "logo:knot_rainbow", SIX, move={8: 190})
    else:
        s.sung("fold", "Three links, the middle one folded over", P("link", 1, ICE, 290), {8: 165})
    s.lit(24.05 + p - 0.2, "Splinters, white and blue", shatter(WHITE, BLUE, 0), 3)
    s.sung("coat", "A quilted winter coat" if not again else "The coat, glittering", P("coat", int(again), FROST, 280), {8: 160}, again)

    # the second drop (bar 26, bar 82)
    n = 26 + p
    if again:
        s.strike(n, "DIAMONDS: a cut stone, white, turned under a lamp", facets(WHITE, BLUE, 1)[:5], 2.5)
        s.pic(n + 0.85, "THE CHAIN WHOLE AGAIN, hung with a diamond, rays behind it", P("chain", 3, FROST, 250) + motion.radial(10, ("white", "blue"), 325, 262), {8: 170})
        s.library(83.75, "logo:knot_diamond", FROST, move={7: 150, 8: 200})
        s.library(84.6, "prog:animation_a:50", ("blue",))
        return
    s.strike(n, "THE SECOND DROP: rings, wider", ripple(BLUE, VIOLET, 1), 2)
    s.pic(n + 0.78, f"The splash, {crown_prongs[n]} prongs, violet", splash(crown_prongs[n], DUSK, 325) + frost(("blue",), 1), {8: 180}, crown=crown_prongs[n])
    s.sung("pin again", "A pin in a map, a ripple round its point", P("pin", 0, FROST, 250, y=30) + icons.render([(0, _arc(0, 0, 100, 24, 0, 360, 12))], ("blue",), 300, y=-215),
           {11: 110})
    s.library(28, "haze:scissor_planes", ("white", "purple"), move={7: 175, 8: 150})
    for k, n in enumerate((28.76, 29.27, 30.02)):
        s.pic(n, f"The ice cracks, right across the wall: {2 + 2 * k} cracks", P("cracks", k, FROST, 335), {11: 60 + 45 * k}, crack=k)
    s.pic(30.77, "Eight cracks, and it moves", P("cracks", 3, FROST, 335), {6: 150, 11: 120}, crack=3)
    s.lit(31.5, "IT SHATTERS: splinters, white and violet", shatter(WHITE, VIOLET, 1), 4)


def _refreeze(s: Score) -> None:
    """Bars 32-39: the 808 is gone and everything stops running. Violet."""
    s.sung("clock", "A clock with horns", P("horned_clock", 0, DUSK, 285), {11: 100})
    s.pic(33.06, "Its hand jumps a quarter round", P("horned_clock", 1, DUSK, 300), {8: 165})
    s.sung("arrow", "An arrow, from wall to wall", P("arrow", 1, FROST, 300) + motion.sheets((-130, 130), "purple"), {11: 50})
    s.sung("level", "A single level beam", motion.sheets((0,), "white"), {11: 45, 10: 140})
    s.sung("freeze", "A snow crystal, bare", P("crystal", 0, ("white", "purple"), 300), {6: 150})
    s.sung("dial", "A wristwatch, running", P("wristwatch", 0, FROST, 300), {8: 150})
    s.sung("dial stops", "IT STOPS, frozen to its strap", P("wristwatch", 1, ICE, 315), {11: 45})
    s.library(36.9, "logo:knot_hexagon", ("white", "purple"), move={8: 175})
    s.sung("bag", "A rucksack", P("rucksack", 0, DUSK, 260), {11: 100})
    s.lit(38.2, "The lattice of frost, white and violet", motion.weave(VIOLET, WHITE, 0), 4)
    s.library(38.9, "geo:star_9_4", ("purple", "white"), move={6: 215, 8: 150})


def _meltwater(s: Score) -> None:
    """Bars 40-55: the 808 is back and everything is wet. Blue."""
    s.strike(40, "THE THIRD DROP: crystals rush past, white and blue", facets(WHITE, BLUE, 0)[:5], 2)
    s.pic(40.7, f"The splash, {crown_prongs[40]} prongs", splash(crown_prongs[40], FROST, 325), {8: 185}, crown=crown_prongs[40])
    s.sung("cube", "A cube of ice, tumbling", P("block", 0, ICE, 270), {7: 150, 8: 185})
    s.lit(42, "Rings run out, blue and white", busy(motion.tunnel(BLUE, WHITE, 1))[:10], 3)
    s.sung("question", "A question mark, turning like a coin", P("question", 0, FROST, 300) + frost(("blue",)), {8: 180})
    s.library(43.65, "haze:liquid_sky", ("blue", "white"), move={11: 190, 10: 160})
    s.sung("shoe", "A trainer, in the puddle it has melted", P("shoe", 1, FROST, 290), {11: 110})
    s.sung("coin", "A coin, spinning", P("dollar", 0, ICE, 290), {8: 200})
    s.sung("coins", "More of them come down", P("dollar", 1, FROST, 310), {8: 215})
    s.sung("phone", "A phone ringing, a heart on it", P("phone", 0, ICE, 290), {11: 170})
    s.pic(46.75, "A heart of ice", P("split_heart", 0, DEEP, 280), {8: 160})
    s.sung("split", "The heart splits", P("split_heart", 1, FROST, 290), {11: 60})
    s.pic(47.7, "Its halves fall away, melting", P("split_heart", 2, ICE, 310), {11: 150})
    s.sung("bottle", "A bottle of water", P("bottle", 0, FROST, 290), {8: 175})
    s.sung("pour", "It is poured out", P("bottle", 1, ICE, 310), {11: 160})

    s.strike(50, "THE FOURTH DROP: splinters, white and violet", shatter(WHITE, VIOLET, 0)[:5], 2)
    s.sung("pair", "Two people, hand in hand, turning", P("couple", 0, FROST, 290), {8: 165})
    s.pic(51.5, f"The splash, {crown_prongs[50]} prongs, violet and white", splash(crown_prongs[50], ("purple", "white"), 325), {8: 190}, crown=crown_prongs[50])
    s.sung("lock", "A padlock springs open", P("lock", 1, FROST, 300), {11: 170})
    s.sung("imp", "A small imp", P("imp", 0, DUSK, 300), {8: 175})
    s.sung("eyes", "Eyes, wide", P("eyes", 0, DUSK, 310), {11: 200})
    s.sung("cup", "A silver cup", P("cup", 0, ICE, 280), {8: 175})
    s.sung("shield", "A shield, something glancing off it", P("shield", 1, DEEP, 280), {8: 160})
    s.sung("calendar", "The last two days of a week, ticked", P("calendar", 1, FROST, 280), {11: 140})


def _hard_frost(s: Score) -> None:
    """Bars 56-65: no 808 for ten bars. Clean pictures, one or two a line."""
    s.sung("lipstick", "A lipstick, a glint on it", P("lipstick", 1, DUSK, 300), {8: 175})
    s.sung("plus", "A phone with a plus on it", P("phone", 1, ICE, 300), {11: 90})
    s.sung("no plus", "The plus struck out", P("phone", 2, FROST, 310), {11: 180})
    s.sung("hand", "A flat hand in a ring", P("halt", 0, DUSK, 300), {11: 120})
    s.sung("no", "A cross, right across the wall", motion.segs([((-300, -300), (300, 300)), ((-300, 300), (300, -300))], "white")
           + motion.segs([((-250, -318), (318, 250)), ((-250, 318), (318, -250))], "purple"), {11: 150})
    s.sung("ring", "A ring with a stone in it", P("ring", 0, FROST, 290), {8: 170})
    s.sung("stone", "The stone, far too big, throwing light", P("ring", 1, ICE, 310), {8: 185})
    s.sung("shut", "A padlock, shut", P("lock", 0, DUSK, 290), {8: 165})
    s.sung("smile", "A round face, beaming", P("smile", 0, ICE, 290), {6: 145})
    s.sung("camera", "A camera, its flash going off", P("camera", 1, FROST, 290), {11: 130})
    s.lit(62.55, "The flash: a star, on and off", motion.star_strobe(WHITE, VIOLET, 1)[:6], 2)
    s.sung("label", "A swing tag on its string", P("tag", 0, FROST, 290), {11: 130})
    s.sung("no label", "A swing tag, struck through", P("tag", 1, DUSK, 300), {11: 100})
    s.sung("cup again", "The cup, shining", P("cup", 1, FROST, 300), {8: 185})
    s.sung("glance", "Eyes, from one side to the other", P("eyes", 2, ICE, 310), {11: 140})
    s.sung("whirl", "A six-sided crystal, turning fast", P("crystal", 2, FROST, 320), {6: 240})


def _refrain(s: Score) -> None:
    """Bars 66-71: the 808 in stabs."""
    points = P("imp", 1, ("white", "purple"), 325)
    cue = s.slam(66, "THE IMP JUMPS OUT OF THE DARK", points, {11: 170}, dark=0.42)
    cue.moment = "imp jumps"
    s.sung("burst", "It goes in: a splash, light thrown off all round", splash(7, ICE, 270) + motion.radial(14, ("white", "blue"), 325, 285), {8: 195})
    s.sung("grin", "A grin with ice across the teeth", P("smile", 1, FROST, 310), {11: 100})
    s.sung("crown", "A crown of icicles", P("tiara", 0, ICE, 300), {8: 185})
    s.lit(moment("round"), "Round and round: pinwheels, white and violet", busy(motion.pinwheel(WHITE, VIOLET, 0), "twist"), 2).moment = "round"
    s.sung("imps", "The imp again, grown", P("imp", 0, DUSK, 325), {11: 190}, least=0.6)
    s.lit(70.35, "Gates of ice rush past", motion.gate_rush(BLUE, WHITE, 0)[:5], 1.6)
    s.sung("burst again", "The wall cracks again", P("cracks", 2, FROST, 335), {6: 150, 11: 150})
    s.sung("grin again", "The grin, spinning", P("smile", 1, ICE, 325), {8: 190})


def _end(s: Score) -> None:
    """Bars 86-92: the artist, the title over its ripple, one more drop, dark."""
    first, second = ARTIST.upper().split()
    credit = (motion.lettering(first, scheme="white", height=160, y=110, budget=52, width=290)
              + motion.lettering(second, scheme="cyan", height=150, y=-95, budget=74, width=312)
              + icons.render([_spike(x, 0, 11, h, 0) for x, h in ((-88, 30), (-40, 46), (12, 34), (58, 52), (90, 28))], ("blue",), 300, y=-175))
    s.pic(86.6, "Credit: the artist, hung with icicles", credit, {11: 80}, words=ARTIST.upper(), text=ARTIST.upper())
    s.pic(88.35, "The title in violet, over its own ripple", drip_title(2, 108), {11: 80}, words=TITLE.upper(), text=TITLE.upper())
    s.pic(89.9, "One more drop swells on its icicle", P("drip", 0, ICE, 290), {11: 90})
    s.pic(90.5, "It falls", P("drip", 2, ICE, 290), {11: 110})
    s.pic(91.1, "Its ripple", P("drip", 3, DEEP, 320), {11: 150})
    s.dark(bar(END), "end")


SCORE = (_cold_air, _frozen, lambda s: _hook(s, 16), _refreeze, _meltwater, _hard_frost, _refrain, lambda s: _hook(s, 72), _end)


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    for part in SCORE:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    else:
        for cue in cues("" if "--ours" in sys.argv else None):
            print(f"{cue.at:7.2f}  {where(cue.at):36} {cue.seconds:.2f}s slack {cue.slack or 0:+.2f}  {cue.label}")
