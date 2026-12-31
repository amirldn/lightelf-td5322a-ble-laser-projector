"""MONTERO (Call Me By Your Name) - Lil Nas X. Down one long beam, from the garden to the throne below.

The file: 137.876 s decoded (the row says 137.875).

Grid, measured on this file. 89.500 BPM; bar n starts at 1.568 + 2.68156 n seconds.
  - The second chorus is the first one again 64.3576 s later (cross-correlation of the waveform, 0.67-0.77 in four places): exactly 24
    bars of 89.500. A beat tracker reads this song at 119 or 179, because the claps are dembow, not backbeat.
  - The claps sit on sixteenths 3, 6, 11 and 14 of every bar with drums (three-three-two, twice a bar), the kick and the 808 on 0
    and 3. The chorus slams back in on a bar line both times (39.11 s and 103.47 s), out of half a beat of silence, and the first
    chord under the voice falls on bar 2 (6.93 s). The attacks lie 5-15 ms after the line put through them.
  - The recording opens half a bar early: a guitar, alone and far away, its first note at 0.24 s.

    bars      time      what plays                                  what is on the wall
    -0.5-1    0:00.2    a guitar, alone                             the strings: a string of light is added on every note, up to six
    2-5       0:06.9    verse 1, voice and chords                   the garden, pink: Cupid's arrow, the call, a door, a smile
    6-9       0:17.7    DROP. drums and 808; verse 1 goes on        the garden in flower; the projector's lotus opens
    10-13     0:28.4    pre-chorus, bass out                        violet: friends, a candle, a mask, the apple, the serpent's tree
    14-17     0:39.1    DROP. chorus 1                              six strings snap into one beam; telephones; the title; the leap
    18-21     0:49.8    the hummed hook, the 808 at its loudest     THE DESCENT, haze: the traveller circles down the beam
    22-25     1:00.6    verse 2, no claps                           still falling: haze, and small things that fly past
    26-33     1:11.3    verse 2, claps back; the 808 stops at 33    below, red: the ferry, the barred arch, bats, green eyes, horns
    34-37     1:32.7    pre-chorus, bass out                        the garden remembered: a mask, the snake, the tree on fire
    38-41     1:43.5    DROP. chorus 2                              red and gold: the call from below, a black sun, the title in fire
    42-45     1:54.2    DROP AND PEAK. title hook over the hum      the rainbow, the only one: the horns become a crown
    46-50     2:04.9    drums and hums, then the guitar rings out   the throne; the credits; six strings, one string, dark

What is this song's own
  * The guitar string. One beam is a string; six are the instrument; at the first chorus they snap into the one long beam the
    traveller goes down; below, they are the bars of the arch; at the peak they come back in every colour; the last one rings and goes out.
  * The horns. Two horns grow through the red bars, put out points, and at the peak are a crown (`horn_crown`, one step at a time).
  * The dembow. Beam lists are cut three-three-two (`dembow`), so the light changes on the claps instead of in even eighths.
  * The descent. The beam stands on the axis the projector turns a frame about, so it stays still while the traveller circles it.
  * The call, six times over two choruses, never the same way twice.
Colours: pink (the laser's purple) and white for the garden, violet and blue at dusk, violet to red on the way down, red and gold below.
Green is only ever temptation: the serpent, a pair of envious eyes. Never more than three colours at once outside the peak.

It is told as a myth, and stays one: a robed traveller with wings, a tree, a ferryman, a throne. Lines about sex, drink, drugs, or that
swear (page lines 6 to 9, 21 to 23 and 30 to 32, counting from 1) get beams or a harmless picture, never a word.

Credits: LIL NAS X (bar 47), MONTERO (bars 17, 41, 48), in Times Italic.

Words: from the user's page only, and only three of them, each matched by a hash (WORDS). Without the page the picture is larger.

Estimates, not measurements: a line's onset is good to about a quarter of a beat (it was checked on a spectrogram of the centre of
the stereo picture, against the bar grid); where a word falls inside a line is a guess from the length of the line.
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
from ..lyrics import Slot, parse_lyrics

# --- pictures of this song's own (strokes in a box of -100..100, y up; role 0 the line, 1 the accent, 2 a second accent) ---

_arc, _all = icons.arc, icons.arrange
_flip = lambda stroke: [[-x, y] for x, y in stroke]
_pair = lambda role, stroke: [(role, stroke), (role, _flip(stroke))]


def winged_traveller(k: int = 0) -> list:
    """The one the song follows, in a long robe, with wings: 0 waiting, wings folded; 1 leaping, wings thrown up; 2 gliding down, wings
    wide; 3 landed, wings low; 4 crowned, arms and wings up."""
    k %= 5
    head = [(1, _arc(0, 72, 13, 14, 90, 450, 6))]
    if k == 0:
        return head + [(0, [[-9, 54], [9, 54], [25, -76], [-25, -76], [-9, 54]])] + _pair(1, [[-10, 48], [-32, 66], [-46, 22], [-36, -44], [-15, 4]]) + \
            _pair(0, [[-9, -76], [-9, -94], [-18, -96]])
    if k == 1:
        body = [(0, [[-9, 54], [9, 54], [16, 4], [44, -58], [-6, -70], [-14, 4], [-9, 54]]), (0, [[30, -62], [52, -90]]), (0, [[4, -68], [2, -98]])]
        return head + body + _pair(1, [[-10, 46], [-34, 96], [-80, 98], [-62, 74], [-76, 62], [-50, 50], [-58, 34], [-12, 26]])
    if k == 2:
        body = [(0, [[-9, 54], [9, 54], [12, 6], [22, -54], [-22, -54], [-12, 6], [-9, 54]]), (0, [[-8, -54], [-14, -92]]), (0, [[8, -54], [14, -92]])]
        return head + body + _pair(1, [[-10, 46], [-52, 78], [-99, 60], [-78, 42], [-88, 24], [-58, 22], [-62, 2], [-13, 16]])
    if k == 3:
        body = [(0, [[-9, 54], [9, 54], [30, -66], [-34, -66], [-9, 54]]), (0, [[-20, -66], [-26, -96], [-40, -96]]), (0, [[16, -66], [20, -96], [34, -96]])]
        return _all(head, dx=5, dy=-3) + body + _pair(1, [[-10, 46], [-46, 44], [-82, -4], [-92, -58], [-68, -36], [-60, -62], [-42, -26], [-18, -6]])
    crown = [(2, [[-15, 86], [-19, 104], [-8, 94], [0, 108], [8, 94], [19, 104], [15, 86], [-15, 86]])]
    return _all(head + crown + [(0, [[-9, 54], [9, 54], [28, -78], [-28, -78], [-9, 54]])] + _pair(0, [[-9, 46], [-30, 62], [-34, 92]]) +
                _pair(1, [[-12, 30], [-52, 46], [-99, 92], [-88, 48], [-98, 26], [-72, 16], [-76, -8], [-14, 4]]), scale=0.92, dy=-4)


def serpent_tree(k: int = 0) -> list:
    """The tree in the middle of the garden: 0 in blossom; 1 hung with fruit; 2 a serpent wound up its trunk; 3 its crown on fire."""
    k %= 4
    trunk = [(0, [[-30, -92], [-13, -70], [-11, -8], [-34, 18]]), (0, [[30, -92], [13, -70], [11, -8], [34, 18]]), (0, [[-98, -92], [98, -92]])]
    if k == 3:
        blaze = [[-58, 4], [-88, 34], [-66, 40], [-78, 76], [-44, 56], [-40, 96], [-12, 66], [4, 100], [22, 64], [46, 94], [48, 54], [80, 72], [68, 38], [90, 30], [58, 4]]
        return trunk + [(1, blaze), (2, [[-30, 18], [-34, 42], [-16, 34], [-2, 62], [12, 34], [32, 46], [30, 18]])]
    crown = _arc(-46, 30, 46, 34, 300, 100, 6) + _arc(0, 62, 46, 36, 165, 15, 6) + _arc(46, 30, 46, 34, 80, -120, 6)
    out = trunk + [(1, crown)]
    if k == 0:
        return out + [(2, _all([(0, [[-9, 0], [9, 0]])], dx=x, dy=y)[0][1]) for x, y in ((-54, 34), (-22, 56), (16, 70), (56, 38), (30, 34), (-8, 28))] + \
            [(2, [[x, y - 9], [x, y + 9]]) for x, y in ((-54, 34), (-22, 56), (16, 70), (56, 38), (30, 34), (-8, 28))]
    fruit = [(2, _arc(x, y, 9, 9, 90, 450, 5)) for x, y in ((-54, 28), (-4, 64), (54, 30))]
    if k == 1:
        return out + fruit
    snake = [[-34, -82], [-6, -86], [20, -70], [16, -58], [-18, -48], [-20, -34], [16, -22], [20, -8], [-14, 4], [-18, 18], [6, 28], [34, 14], [50, -2], [62, -10]]
    return out + fruit[:2] + [(3, snake), (3, [[62, -10], [76, -6], [84, -18], [70, -24], [62, -10]]), (2, _arc(84, -44, 11, 11, 90, 450, 6))]


def forbidden_apple(k: int = 0) -> list:
    """An apple with its leaf: 0 whole, 1 bitten, 2 down to the core."""
    k %= 3
    leaf = [(1, [[0, 54], [6, 84]]), (1, [[6, 74], [26, 96], [50, 88], [32, 72], [6, 74]])]
    left = [[0, 48], [-34, 64], [-72, 44], [-80, 0], [-62, -52], [-30, -84], [0, -74]]
    if k == 0:
        return [(0, left + [[30, -84], [62, -52], [80, 0], [72, 44], [34, 64], [0, 48]])] + leaf
    if k == 1:
        return [(0, left + [[30, -84], [60, -54], [66, -34], [42, -30], [46, -8], [26, 4], [42, 20], [38, 40], [58, 52], [34, 64], [0, 48]])] + leaf
    return [(0, [[-46, 58], [0, 46], [46, 58], [18, 20], [16, -28], [44, -78], [0, -68], [-44, -78], [-16, -28], [-18, 20], [-46, 58]]),
            (1, [[0, 4], [-5, -10], [5, -10], [0, 4]])] + leaf[:1]


def horn_crown(k: int = 0) -> list:
    """Two horns that become a crown: 0 the horns; 1 grown, on a band; 2 points rise between them; 3 the crown, its outer points still curved."""
    k %= 4
    if k == 0:
        return _pair(0, [[-12, -58], [-46, -52], [-74, -14], [-72, 38], [-46, 78], [-52, 36], [-46, 2], [-28, -20], [-10, -26]]) + [(0, [[-12, -58], [12, -58]])]
    band = [(1, [[-62, -74], [62, -74], [62, -50], [-62, -50], [-62, -74]])]
    if k == 1:
        return _pair(0, [[-22, -50], [-66, -44], [-94, 0], [-90, 50], [-60, 88], [-66, 44], [-58, 10], [-34, -14], [-12, -20]]) + [(0, [[-12, -20], [12, -20]])] + band
    if k == 2:
        return [(0, [[-62, -50], [-92, 0], [-90, 46], [-68, 76], [-66, 34], [-46, -10], [-28, 34], [-14, -10], [0, 50], [14, -10], [28, 34], [46, -10], [66, 34],
                     [68, 76], [90, 46], [92, 0], [62, -50]])] + band
    return [(0, [[-62, -50], [-94, 40], [-84, 64], [-50, 0], [-36, 66], [-16, 4], [0, 88], [16, 4], [36, 66], [50, 0], [84, 64], [94, 40], [62, -50]])] + band + \
        [(2, [[x, -56], [x - 6, -62], [x, -68], [x + 6, -62], [x, -56]]) for x in (-34, 0, 34)]


def ferry_crossing(k: int = 0) -> list:
    """The ferry over the dark river: a hooded ferryman with a pole, a lantern at the prow; it rocks."""
    s = (1, -1)[k % 2]
    boat = [(0, [[-98, 0], [-84, -14], [-66, -44], [54, -44], [80, -14], [88, 22], [76, 30]]), (0, [[-84, -14], [80, -14]]),
            (0, [[-48, -14], [-40, 44], [-28, 66], [-14, 44], [-8, -14]]), (0, [[-30, 22], [-62, 34]]), (0, [[-54, 92], [-72, -64]]),
            (1, [[76, 30], [76, 14]]), (1, [[76, 14], [68, 2], [76, -10], [84, 2], [76, 14]])]
    swell = [[-100 + 25 * i, -66 + (9 if (i + k) % 2 else -7)] for i in range(9)]
    return _all(boat, turn=3 * s, dy=4) + [(1, swell), (2, [[x + 14, y - 22] for x, y in swell[1:7]])]


def underworld_arch(k: int = 0) -> list:
    """The way in below: an arch on two columns. 0 shut, its bars the strings of a guitar; 1 the bars sprung apart and fire behind them."""
    out = [(0, [[-86, -92], [-86, 24], *_arc(0, 24, 86, 70, 180, 0, 8)[1:], [86, -92]]), (0, [[-60, -92], [-60, 20], *_arc(0, 20, 60, 48, 180, 0, 8)[1:], [60, -92]]),
           (0, [[-98, -92], [98, -92]])]
    if k % 2 == 0:
        return out + [(1, [[x, -92], [x, h]]) for x, h in ((-36, 56), (-12, 66), (12, 66), (36, 56))]
    return out + [(1, [[-40, -92], [-52, -20], [-40, 52]]), (1, [[40, -92], [52, -20], [40, 52]]),
                  (2, [[-28, -92], [-34, -52], [-20, -60], [-14, -18], [0, -44], [10, 14], [18, -34], [30, -22], [28, -92]])]


def horned_throne(k: int = 0) -> list:
    """A tall throne with horns on its back: 0 empty; 1 a crown waiting over the seat."""
    out = [(0, [[-40, -40], [-44, 58], [0, 74], [44, 58], [40, -40]]), (0, [[-62, -40], [62, -40], [62, -62], [-62, -62], [-62, -40]]),
           *_pair(0, [[-62, -40], [-62, -6], [-42, -6]]), *_pair(0, [[-54, -62], [-54, -80]]), *_pair(1, [[-44, 58], [-72, 62], [-84, 84], [-74, 98]]),
           (0, [[-84, -80], [84, -80]]), (0, [[-98, -96], [98, -96]])]
    if k % 2:
        return out + [(2, [[-22, -8], [-28, 26], [-12, 10], [0, 34], [12, 10], [28, 26], [22, -8], [-22, -8]])]
    return out + [(2, [[0, 50], [12, 30], [0, 10], [-12, 30], [0, 50]])]


def spanish_guitar(k: int = 0) -> list:
    """A Spanish guitar standing up; the string is plucked one way, then the other."""
    half = [[0, -96], [-34, -92], [-52, -66], [-46, -40], [-30, -24], [-36, -4], [-28, 14], [-6, 20]]
    pull = (0, 9, -9)[k % 3]
    return [(0, half + _flip(half)[::-1][:-1] + [[0, -96]]), (0, [[-6, 20], [-6, 76], [-12, 98], [12, 98], [6, 76], [6, 20]]), (1, _arc(0, -20, 12, 12, 90, 450, 8)),
            (1, [[0, -66], [pull, -6], [0, 84]]), (0, [[-16, -66], [16, -66]]), *[(1, [[s * 9, y], [s * 20, y]]) for s in (-1, 1) for y in (82, 92)]]


def keyhole_heart(k: int = 0) -> list:
    """A heart with a keyhole in it: 0 locked, 1 light coming through the hole."""
    r, d = ((15, 34), (19, 42))[k % 2]
    out = [(0, icons.ICONS["heart"].draw(1)[0][1]), (1, _arc(0, 16, r, r, -60, 240, 7) + [[-r * 0.8, -d], [r * 0.8, -d], [r * 0.5, 16 - r * 0.87]])]
    if k % 2:
        out += [(1, [[math.cos(a) * 32, 8 + math.sin(a) * 32], [math.cos(a) * 52, 8 + math.sin(a) * 50]]) for a in (math.radians(v) for v in (20, 70, 110, 160))]
    return out


MINE = {
    "winged_traveller": icons.Icon(winged_traveller, 5, {11: 90}, "a robed traveller with wings: waiting, leaping, gliding down, landed, crowned"),
    "serpent_tree": icons.Icon(serpent_tree, 4, {11: 80}, "the tree in the garden: in blossom, in fruit, a serpent round it, on fire"),
    "forbidden_apple": icons.Icon(forbidden_apple, 3, {8: 150}, "an apple: whole, bitten, down to the core"),
    "horn_crown": icons.Icon(horn_crown, 4, {11: 80}, "two horns that grow, sprout points and become a crown"),
    "ferry_crossing": icons.Icon(ferry_crossing, 2, {11: 110}, "a hooded ferryman's boat rocking on a dark river"),
    "underworld_arch": icons.Icon(underworld_arch, 2, {11: 70}, "an arch barred with guitar strings; the bars spring apart on fire"),
    "horned_throne": icons.Icon(horned_throne, 2, {11: 60}, "a throne with horns on its back; a crown over the seat"),
    "spanish_guitar": icons.Icon(spanish_guitar, 3, {11: 80}, "a Spanish guitar, its string plucked one way and the other"),
    "keyhole_heart": icons.Icon(keyhole_heart, 2, {11: 80}, "a heart with a keyhole; light comes through it"),
}
icons.add(MINE, {"winged_traveller": (3, {"story"}), "serpent_tree": (3, {"story"}), "forbidden_apple": (2, {"story"}), "horn_crown": (4, {"story", "dark"}),
                 "ferry_crossing": (3, {"story", "travel", "dark"}), "underworld_arch": (3, {"place", "dark"}), "horned_throne": (3, {"place", "dark"}),
                 "spanish_guitar": (2, {"party"}), "keyhole_heart": (3, {"love"})})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "MONTERO (Call Me By Your Name)"
ARTIST = "Lil Nas X"
AUDIO = "music/montero-call-me-by-your-name.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "montero-call-me-by-your-name-lyrics.txt"
DURATION = 137.876
BPM = 89.5
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.568
G = m.Grid(BPM)
FACE = "Times Italic"
NAME, SIGNED = TITLE.split(" (")[0], ARTIST.upper()
OWN_WORDS = (NAME, SIGNED)

SECTIONS = [(-1, "the strings"), (2, "verse 1: the garden"), (6, "verse 1: in flower"), (10, "pre-chorus 1: the serpent"), (14, "chorus 1: one beam"),
            (18, "the descent: the hum"), (22, "the descent: verse 2"), (26, "verse 2: below"), (34, "pre-chorus 2: the garden burns"),
            (38, "chorus 2: the call from below"), (42, "title hook: RAINBOW"), (46, "the throne"), (47.5, "the credits"), (50, "one string")]
DROPS = (6, 14, 38, 42)
PEAK, PEAK_END = 42, 46
DESCENT = (18, 26)                           # eight bars led by beams in the haze
BLACKOUT = 0.98                              # seconds of dark before a drop: what a list needs after a blackout, and a tenth
BUILTINS = {7.6875: "prog:animation_a:26", 31.4375: "prog:animation_a:38", 35.6875: "prog:animation_a:41"}      # a lotus; bats; a snake
# One drop in three gets a haze look inside it, by the song's own seed.
HAZE_DROPS = tuple(n for r in [random.Random("montero")] for n in DROPS if r.random() < 1 / 3)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.2f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'the strings')}"


# --- the words: only ever from the user's own page ------------------------------------------------------------------

# Where each line of the page starts: (bar, beat), in the page's order.
ONSETS = ((2, 0), (2, 3.75), (3, 3.75), (4, 2.5), (5, 2.5), (6, 3.25), (7, 2.75), (9, 0),                                   # verse 1
          (10, 0), (11, 0), (12, 0.25), (12, 3.75), (14, 0), (15, 0), (16, 0), (16, 3.5), (18, 0), (19, 3.75),              # pre, chorus, hum
          (21, 2.5), (22, 1.25), (23, 0), (24, 0.25), (25, 0), (26, 0), (26, 3.5), (27, 3.75), (28, 3.5), (29, 3.5),        # verse 2
          (30, 2), (31, 1.75), (32, 2), (34, 0), (35, 0), (36, 0), (37, 0), (38, 0), (39, 0), (40, 0), (40, 3.75),          # and pre, chorus
          (41, 3), (43, 0.75), (43, 3.75), (45, 0.75), (46, 0.75), (47, 0.75), (47, 3), (48, 1), (48, 2.75))                # hook, hums
# The words that may be shown: page line (from 0) -> (place in the line, hash). Anything else stays off the wall.
WORDS = {13: (4, "c23b31a0179b"), 20: (7, "195f33b50fa6"), 34: (6, "23eeb69c681d")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a line, in the page's order. A page of another shape is reported, and WORDS then match nothing."""
    text = lyrics_source() if lyrics is None else lyrics
    sections, _ = parse_lyrics(text, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if len(lines) == len(ONSETS) + 1:           # the page's first line is its title
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=line, yours=bool(line), role=f"line {i + 1}")
            for i, (n, beat) in enumerate(ONSETS) for line in [lines[i] if i < len(lines) else None]]
    return rows, ([f"expected {len(ONSETS)} lines, found {len(lines)}"] if lines and len(lines) != len(ONSETS) else [])


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def token(rows: list[Slot], line: int) -> str | None:
    """The word of a page line that WORDS allows, in capitals, or None."""
    place, digest = WORDS[line]
    said = re.findall("[a-z0-9]+", (rows[line].text or "").lower())
    if place < len(said) and hashlib.sha256(said[place].encode()).hexdigest()[:12] == digest:
        return said[place].upper()
    return None


# --- light of this song's own ---------------------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
STRING_X = (-300, -180, -60, 60, 180, 300)
# Sixteenths of half a bar where a beam list changes: a hit on 0, 3 and 6 (the claps' three-three-two) with echoes between them, or
# with fewer where there is no time to send so long a list.
CUTS = ((0, 2, 3, 5, 6, 7), (0, 2, 3, 5, 6), (0, 3, 6))


def strings(count: int = 6, pulled: int = -1, colors: tuple = ("purple", "white"), pull: float = 46, xs: tuple = STRING_X) -> list:
    """Guitar strings from floor to ceiling, one of them pulled aside (in the accent colour)."""
    out = []
    for i, x in enumerate(xs[:count]):
        if i == pulled:
            out += icons.render([(0, [[x, -335], [x + pull * 0.8, -110], [x + pull, 20], [x + pull * 0.5, 190], [x, 335]])], (colors[-1],), 100)
        else:
            out += m.segs([((x, -335), (x, 335))], colors[i % max(1, len(colors) - 1)])
    return out


def posts(color: str, k: int = 0) -> list:
    """Two strings either side of a picture, a different one ringing each time."""
    a = (0, 14, -14)[k % 3]
    return m.segs([((-322, -330), (-322 + a, 330)), ((-286 + a, -330), (-286, 330)), ((286, -330), (286 + a, 330)), ((322 - a, -330), (322, 330))], color)


def on_the_beam(k: int, y: float, colors: tuple, size: float = 165) -> list:
    """The long beam down the middle of the wall and the traveller beside it at height y, wings out. Turned about the upright axis, the
    beam stays where it is and the traveller circles it."""
    beam = m.segs([((0, 335), (0, -335))], colors[1])
    marks = m.segs([((-34, y + d), (34, y + d + 26)) for d in (150, -150) if abs(y + d) < 300], colors[1])
    return beam + marks + icons.icon("winged_traveller", k, colors, size, x=172, y=y)


def name_in(room: int, color: str = "white") -> list:
    """The title in the show's own face, one colour: a serif face with a colour a letter does not read."""
    return m.lettering(NAME, FACE, color, 190, budget=min(150, room), width=325)


def horned_phone(k: int, colors: tuple, size: float = 235) -> list:
    """The telephone of the first chorus with a pair of horns on it: the same call, from below."""
    return icons.icon("telephone", 1 + k % 2, colors, size * 0.86, y=-50) + \
        icons.render(_all(horn_crown(0)[:2], scale=0.5, dy=64), (colors[-1],), size)


def dembow(specs: list, beat: float, beats: float, on: tuple = CUTS[0]) -> list[Scene]:
    """Any beam pattern cut on the claps: its steps change three-three-two, twice a bar, wherever in the bar the list starts."""
    first, last = round(beat * 4), round((beat + beats) * 4)
    cuts = [q for q in range(first, last) if q == first or q % 8 in on]
    if on == CUTS[-1]:
        cuts = cuts[:3]
    edges = [round((q - first) * BEAT / 4 * 10) for q in cuts + [last]]
    if on == CUTS[-1]:                          # three steps, for at most a beat and a half: the last one plays in slot one, which has
        edges[-1] = min(edges[-1], edges[-2] + 4)           # to be under half a second or the list opens late
    steps = [(specs[i % len(specs)], b - a) for i, (a, b) in enumerate(zip(edges, edges[1:]))]
    scenes = [Scene(g, p, max(1, n) / 10, dict(ch)) for (g, p, ch), n in steps]
    return scenes[-1:] + scenes[:-1]


# --- the score ------------------------------------------------------------------------------------------------------

NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows = rows
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.85, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < least * len(points):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], NO_PULSE(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, move: dict | None = None, note: str = "", size: float = 255,
             light: str | None = None, line: int | None = None, word: int | None = None, extra: list | None = None, **how) -> show.Cue | None:
        """One of the pictures. light: the colour of two strings either side of it, if there is room. line: the page line (from 0) it
        belongs to. word: the page line whose allowed word goes under it."""
        info = icons.ICONS[name]
        move = NO_PULSE(move or info.motion) or {11: 90}
        said = token(self.rows, word) if word is not None else None
        label = (f"line {line + 1}: " if line is not None else "") + (note or info.note)
        tags = {"look": f"icon:{name}", "line": line}
        if said:
            pts = icons.icon(name, k, colors, size * 0.56, y=150)
            letters = m.lettering(said, FACE, "white" if "white" in colors else "gold", 150, y=-165, budget=self.room(bar(n, beat)) - len(pts), width=315)
            return self.pic(n, beat, label + ", and the line's word", pts + letters, {11: 60}, text=said, **tags)
        pts = icons.icon(name, k, colors, size, **how) + (extra or [])
        side = posts(light, n + k) if light else []
        if side and len(pts) + len(side) <= min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET):
            pts = pts + side
        return self.pic(n, beat, label, pts, move, **tags)

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        for on in CUTS if len(specs) > 1 else CUTS[:1]:
            scenes = raw or (dembow(specs[::1 if on != CUTS[-1] or len(specs) < 6 else 2], beat, beats, on) if len(specs) > 1 else G.hold(specs[0]))
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
            if last is None or at - need >= last.at:
                return self._add(cue, scenes=scenes, look=look)
        self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
        return None

    def beam(self, n: float, beat: float, name: str, a: int, b: int, k: int = 0, beats: float = 2, wrap: str | None = None) -> show.Cue | None:
        """A beam pattern from the shared kit, cut on the claps."""
        fn = m.PATTERNS[name]
        specs = fn(a, k) if name in ("beam", "liquid", "spiral") else fn(a, b, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        return self.specs(n, beat, f"beams on the claps: {name}", specs, beats, look=f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple, move: dict | None = None) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=4, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, f"the projector's own {library.get(name).note}", [], look=name, raw=step.scenes)
        kind, what = name.split(":")
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[kind]
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if kind == "logo" else step.points
        return self.pic(n, beat, f"{note}: {what.replace('_', ' ')}", points, move or NO_PULSE(step.motion or {}) or {8: 150}, look=name)

    def hit(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The dark, then one bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="hit")

    def down(self, n: float, beat: float, k: int, y: float, colors: tuple, spin: int) -> None:
        self.pic(n, beat, "THE DESCENT: the traveller circles down the beam", on_the_beam(k, y, colors), {8: spin}, look="descent", height=y)


PINK = ("white", "purple", "red")
DUSK = ("purple", "white", "blue")
FALL = ("white", "purple", "red")
BELOW = ("red", "white", "yellow")
EMBER = ("red", "yellow", "white")


def _strings(s: Score) -> None:
    """Bars -0.5 to 1. The guitar alone: a string of light on every note, the last one pulled white; then the guitar they belong to."""
    s.dark(-0.9, "dark")
    for i, (n, beat) in enumerate(((-0.5, 0), (0, -0.25), (0, 0.85), (0, 1.95), (0, 3), (1, 0.05))):
        s.pic(n, beat, f"THE STRINGS: {('one', 'two', 'three', 'four', 'five', 'six')[i]}, the new one plucked", strings(i + 1, i, pull=(46, -46)[i % 2]),
              {11: 60 + 12 * i}, look="strings", count=i + 1)
    s.icon(1, 1.75, "spanish_guitar", 1, PINK, {11: 90}, "THE STRINGS: and the guitar they belong to", 320, light="purple")


def _garden(s: Score) -> None:
    """Bars 2-9, verse 1. Pink and white. Voice and chords first; then the drums, and the garden comes into flower."""
    s.icon(2, 0, "heart_arrow", 0, ("purple", "white"), {11: 90}, "Cupid's arrow on its way", 290, line=0)
    s.icon(2, 2, "heart_arrow", 1, ("red", "white"), {11: 150}, "it goes in", 320, line=0)
    s.icon(2, 3.75, "telephone", 1, PINK, {11: 130}, "the telephone rings", light="purple", line=1)
    s.icon(3, 1.75, "house", 0, PINK, {8: 145}, "a house", light="purple", line=1)
    s.icon(3, 3.75, "door", 0, PINK, {11: 60}, "a door, shut", light="purple", line=2)
    s.icon(4, 1.1, "door", 2, PINK, {11: 80}, "the door opens", 285, light="purple", line=2)
    s.icon(4, 2.75, "mask", 0, ("purple", "white"), {8: 160}, "a mask, grinning", light="purple", line=3)
    s.icon(5, 0.5, "laugh", 1, ("purple", "white"), {11: 150}, "a laugh", 280, light="red", line=3)
    s.hit(6, m.PETALS, "arcs", m.WHITE, "THE DRUMS: a white flower opens and spins, the instant the 808 lands", rotate=215, zoom=200)
    s.beam(6, 0.75, "bloom", m.VIOLET, m.WHITE, 1, 2, "twist")
    s.icon(6, 2.25, "bubble", 1, PINK, {8: 160}, "sweet talk: two speech bubbles", 265, line=4, extra=icons.icon("heart", 0, ("red",), 62, x=-215, y=215))
    s.icon(6, 3.5, "sparkles", 0, ("white", "purple"), {6: 165}, "sparkles", 300, line=5)
    s.icon(7, 1, "moon", 1, ("white", "purple"), {8: 150}, "a moon", light="purple", line=5)
    s.lib(7, 2.75, BUILTINS[7.6875], ("white",))
    s.icon(9, 0, "crown", 1, PINK, {11: 120}, "a crown, tipped, over scales that will not balance", 150, y=150, line=7,
           extra=icons.icon("scales", 1, ("white", "purple"), 190, y=-140))
    s.lib(9, 2, "logo:knot_badge", ("white", "purple"), {8: 160})


def _serpent(s: Score) -> None:
    """Bars 10-13, the pre-chorus with the bass gone. It gets dark: violet and blue. Then the only green so far."""
    s.icon(10, 0, "people", 0, DUSK, {11: 90}, "friends", 280, light="blue", line=8)
    s.icon(10, 1.5, "people", 2, ("white", "purple"), {11: 130}, "friends: another one waves", 300, light="blue", line=8)
    s.lib(10, 3, "haze:light_sheet_sweep", ("blue", "purple"))
    s.icon(11, 0, "candle", 0, ("white", "purple"), {11: 140}, "one candle in the dark", 230, light="blue", line=9)
    s.icon(11, 1.25, "eyes", 0, ("purple", "white"), {11: 120}, "a pair of eyes in the dark", 300, line=9)
    s.icon(11, 2.6, "mask", 1, ("purple", "white"), {8: 165}, "the mask again, its smile gone", 270, light="blue", line=9)
    s.icon(12, 0.25, "forbidden_apple", 0, ("red", "white"), {8: 150}, "an apple", 250, light="purple", line=10)
    s.icon(12, 1.75, "forbidden_apple", 1, ("red", "white"), {8: 165}, "the apple, bitten", 290, light="purple", line=10)
    s.icon(12, 3.75, "serpent_tree", 2, ("purple", "purple", "red", "green"), {11: 85}, "THE TREE, a serpent round it", 318, line=11)


def _chorus_1(s: Score) -> None:
    """Bars 14-17. The strings snap into one beam. A call on the first half of a bar, its answer on the second; the title; the leap."""
    snap = [m.spec(m.BARS, color=m.MAGENTA, hmove=215), m.spec(m.BARS, color=m.WHITE, size=60, hmove=215), m.spec(m.RAILS, color=m.MAGENTA, rotate=32, vmove=205),
            m.spec(m.X, color=m.WHITE, rotate=225), m.spec(m.VLINE, color=m.MAGENTA, zoom=200), m.spec(m.VLINE, color=m.WHITE, hmove=200)]
    s.hit(14, m.STAR12, "lines", m.WHITE, "CHORUS: a white twelve-pointed star, spinning flat out", rotate=230, zoom=205)
    s.specs(14, 0.75, "CHORUS: six strings snap into one beam, on the claps", snap, 1.25, look="snap")
    s.icon(14, 2, "telephone", 2, PINK, {8: 165}, "the call, ringing harder", 300, light="purple", line=12)
    s.icon(15, 0, "mirage", 1, ("red", "white"), {11: 110}, "a sun low over the water", 290, light="purple", line=13, word=13)
    if 14 in HAZE_DROPS:
        s.lib(15, 1.5, "haze:sunburst_breathe", ("red", "purple"), {8: 165})
    else:
        s.beam(15, 1.5, "gate_rush", m.MAGENTA, m.WHITE, 0, 2, "twist")
    s.icon(15, 2.75, "winged_traveller", 0, FALL, {8: 165}, "THE TRAVELLER, wings folded, ready to go", 300, light="purple", line=13)
    s.icon(16, 0, "telephone", 4, ("white", "red"), {8: 175}, "the call, picked up", 280, light="purple", line=14)
    s.beam(16, 1.5, "lattice", m.WHITE, m.MAGENTA, 1, 2)
    s.icon(16, 2.75, "envelope", 4, ("white", "red"), {8: 185}, "the call, as a sealed letter", 280, light="purple", line=14)
    s.pic(17, 1, f"line 16: the title, '{NAME}', in white ({FACE})", name_in(s.room(bar(17, 1))), {11: 60}, text=NAME, line=15, look="title")
    s.pic(17, 2.5, "line 16: THE LEAP: the traveller steps off, on to the beam", on_the_beam(1, 150, FALL, 230), {8: 175}, line=15, look="descent", height=230)


def _descent(s: Score) -> None:
    """Bars 18-25, eight bars led by beams in the haze: rings rush up past us, sheets and fans sweep, and the traveller is lower every time.
    Bars 18-21 are the hum over the loudest 808 of the song. In 22-25 a few things from the lines fly by; bar 25 is beams alone."""
    v, r, w = m.VIOLET, m.RED, m.WHITE
    s.beam(18, 0.1, "tunnel", v, w, 0, 2)
    s.down(18, 1.75, 2, 205, FALL, 170)
    s.lib(18, 3, "haze:searchlights", ("purple", "white"), {8: 175})
    s.lib(19, 0, "haze:three_planes", ("purple", "blue"), {8: 185})
    s.down(19, 1.5, 2, 75, FALL, 182)
    s.lib(19, 2.75, "haze:harp_sweep", ("purple", "white"), {9: 185})
    s.lib(20, 0, "haze:scissor_planes", ("white", "purple"), {7: 190})
    s.beam(20, 1.5, "weave", v, w, 0, 2)
    s.down(20, 3, 2, -60, FALL, 194)
    s.lib(21, 0, "haze:portal", ("purple", "red"), {7: 175, 8: 175})
    s.beam(21, 1.5, "tunnel", v, r, 2, 2, "twist")
    s.lib(21, 3, "logo:knot_target", ("white", "purple", "red"), {7: 150, 8: 150})
    s.lib(22, 0.25, "haze:fan_swing", ("purple", "red"), {8: 170})
    s.icon(22, 1.5, "coin", 0, ("white", "red"), {8: 200}, "a coin, spinning past", 190, line=19)
    s.beam(22, 3, "curtain", v, r, 1, 2)
    s.lib(23, 0, "haze:ladder_climb", ("purple", "red"), {10: 190})
    s.beam(23, 1.5, "sweep", v, w, 1, 2)
    s.icon(23, 3, "palm", 1, ("white", "purple"), {11: 130}, "a palm tree goes by", 270, light="red", line=20, word=20)
    s.icon(24, 0.25, "airliner", 1, ("white", "purple"), {9: 145, 11: 60}, "a plane goes by", 220, x=-100, line=21)
    s.beam(24, 1.75, "scissor", r, v, 0, 2)
    s.down(24, 3.25, 2, -190, FALL, 205)
    s.lib(25, 0.25, "haze:gateway", ("red", "purple"), {7: 180, 8: 190})
    s.beam(25, 1.75, "ladder", r, v, 0, 2)


def _below(s: Score) -> None:
    """Bars 26-33, the rest of verse 2. The claps are back and everything is red. The traveller has landed: a question, the time, a coin for
    the ferryman, a hill, light from far above, the barred arch; bats; green eyes; and out of the dark, two horns."""
    r, w, g = m.RED, m.WHITE, m.GOLD
    s.specs(26, 0, "THE LANDING: shards and saw teeth on the claps, red and white",
            [m.spec(m.SAW_RING, "arcs", color=r, rotate=225), m.spec(m.SAW_RING, "arcs", color=w, rotate=225, size=50), m.spec(m.SHARDS, color=r, rotate=215, zoom=205),
             m.spec(m.SHARDS, color=w, size=40, rotate=215), m.spec(m.STAR7, color=r, rotate=230), m.spec(m.STAR7, color=w, size=50, rotate=230)], 2, look="shards")
    s.icon(26, 1.75, "winged_traveller", 3, ("white", "red"), {8: 150}, "THE TRAVELLER, landed, and one question", 270, x=70, line=23,
           extra=icons.icon("question", 0, ("red", "white"), 150, x=-235, y=60))
    s.icon(26, 3.5, "hourglass", 1, ("red", "white"), {8: 155}, "an hourglass", 280, light="red", line=24)
    s.beam(27, 1, "cross_click", r, w, 0, 2)
    s.icon(27, 2.5, "megaphone", 1, ("red", "white"), {8: 175}, "a megaphone", 280, light="red", line=24)
    s.icon(27, 3.75, "coin", 0, ("yellow", "red"), {8: 170}, "a coin for the ferryman", 220, light="red", line=25)
    s.beam(28, 1.25, "star_chase", r, w, 1, 2)
    s.icon(28, 2.5, "ferry_crossing", 0, BELOW, {8: 150}, "THE FERRY over the dark river", 315, line=25)
    s.icon(28, 3.75, "mountain_climber", 0, ("red", "white"), {8: 155}, "a climber on a slope", 290, light="red", line=26)
    s.beam(29, 1.25, "fan_scan", g, r, 1, 2)
    s.icon(29, 2.5, "cloud", 1, ("white", "yellow"), {9: 155}, "light falling from a cloud, far above", 290, y=60, line=26)
    s.icon(29, 3.75, "underworld_arch", 0, ("red", "white"), {8: 145}, "THE ARCH, barred with guitar strings", 318, line=27)
    s.beam(30, 1.25, "pinwheel", r, g, 0, 2)
    s.icon(30, 2.25, "horn_crown", 0, ("red", "white"), {8: 165}, "TWO HORNS in the dark", 280, light="red", line=28)
    s.lib(31, 0, "logo:wall_corners", ("white", "red"), {8: 165})
    s.lib(31, 1.75, BUILTINS[31.4375], ("red",))
    s.icon(32, 2, "eyes", 0, ("green", "white"), {7: 150}, "a pair of green eyes, blinking", 318, line=30)
    s.icon(32, 3.6, "eyes", 3, ("green", "white"), {7: 180}, "the green eyes narrow", 325, line=30)
    s.lib(33, 1, "haze:triangle_corridor", ("red", "white"), {8: 190})
    s.icon(33, 2.25, "horn_crown", 1, ("red", "yellow"), {8: 175}, "THE HORNS, grown", 310)


def _burning_garden(s: Score) -> None:
    """Bars 34-37, the pre-chorus again with the bass gone: the garden remembered from below. The same pictures, wrong: red friends, the
    candle nearly out, the mask, the projector's own snake, the tree on fire."""
    s.icon(34, 0, "people", 1, ("red", "white"), {11: 170}, "the friends again, wavering in the heat", 290, light="red", line=31)
    s.icon(34, 1.5, "people", 0, ("red", "yellow"), {8: 185, 11: 215}, "the friends melting", 310, light="red", line=31)
    s.lib(34, 3, "haze:ceiling_and_floor", ("red", "purple"), {7: 185})
    s.icon(35, 0, "candle", 1, ("red", "yellow"), {11: 190}, "the candle, guttering", 260, light="purple", line=32)
    s.icon(35, 1.25, "mask", 1, ("white", "red"), {8: 185}, "the mask comes off", 280, light="purple", line=32)
    s.lib(35, 2.75, BUILTINS[35.6875], ("green",))
    s.icon(37, 0, "serpent_tree", 3, ("purple", "red", "yellow"), {11: 140}, "THE TREE, on fire", 325, light="red", line=34, word=34)


def _chorus_2(s: Score) -> None:
    """Bars 38-41. The first chorus again, from below: red and gold, every picture changed."""
    r, w, g = m.RED, m.WHITE, m.GOLD
    s.hit(38, m.SAW_RING, "arcs", m.RED, "CHORUS: a red saw-toothed wheel, spinning flat out", rotate=235, zoom=205)
    s.beam(38, 0.75, "star_strobe", w, r, 1, 1.25)
    s.pic(38, 2, "line 36: the call, from a telephone with horns", horned_phone(1, ("red", "white", "yellow"), 300), {8: 170}, line=35, look="icon:telephone")
    s.icon(39, 0, "eclipse", 2, ("yellow", "red"), {6: 165}, "a black sun", 325, line=36)
    s.beam(39, 1.5, "scissor", r, g, 2, 2)
    s.icon(39, 2.75, "ferry_crossing", 1, BELOW, {8: 165}, "the ferry is coming", 315, line=36)
    s.icon(40, 0, "smartphone", 1, ("white", "red"), {8: 185}, "the call, on a smaller phone", 290, light="yellow", line=37)
    s.beam(40, 1.5, "lattice", g, r, 2, 2)
    s.icon(40, 2.75, "megaphone", 1, ("yellow", "red"), {8: 190}, "the call, shouted", 290, light="red", line=37)
    s.pic(41, 1, f"line 39: the title, '{NAME}', in red ({FACE})", name_in(s.room(bar(41, 1)), "red"), {11: 90}, text=NAME, line=38, look="title")


def _peak(s: Score) -> None:
    """Bars 42-45, the title hook over the hum: the rainbow, the only one. The horns put out points and are a crown."""
    all_six = {"each": True}
    s.hit(42, m.PETALS, "arcs", m.OWN, "THE RAINBOW: a wheel of petals in every colour", flow=220, rotate=230, zoom=200)
    s.beam(42, 0.75, "star_strobe", m.OWN, m.OWN, 0, 1.25, "rainbow")
    s.pic(42, 2, "line 40: THE HORNS in every colour, rays all round", icons.icon("horn_crown", 1, SIX, 235, **all_six) + m.radial(10, SIX, inner=255), {8: 170},
          line=39, look="icon:horn_crown", stage=1)
    s.pic(42, 3.25, "line 40: points come up between the horns", icons.icon("horn_crown", 2, SIX, 265, **all_six) + m.radial(8, SIX, inner=285, turn=22), {11: 200},
          line=39, look="icon:horn_crown", stage=2)
    s.icon(43, 0.75, "keyhole_heart", 1, ("red", "yellow", "white"), {8: 165}, "a heart with a keyhole, light coming through", 285, light="cyan", line=40)
    s.beam(43, 2.25, "lattice", m.OWN, m.OWN, 0, 2, "rainbow")
    s.pic(43, 3.75, "line 42: THE HORNS ARE A CROWN", icons.icon("horn_crown", 3, ("yellow", "red", "cyan"), 270) + m.radial(6, SIX, inner=295, turn=30), {8: 180},
          line=41, look="icon:horn_crown", stage=3)
    s.beam(44, 1.25, "tunnel", m.OWN, m.OWN, 1, 2, "rainbow")
    s.pic(44, 2.6, "THE STRINGS, all six, every one its own colour", strings(6, 5, SIX, -60), {8: 150}, look="strings", count=6)
    s.pic(45, 0.75, "line 43: the mask, whatever it is saying, in a ring of rays", icons.icon("mask", 0, ("white", "cyan"), 200) + m.radial(24, SIX, inner=235), {8: 170},
          line=42, look="icon:mask")
    s.lib(45, 2.25, "logo:knot_rainbow", SIX, {8: 185})


def _throne(s: Score) -> None:
    """Bars 46-50. Claps on every gap, and the hum. The throne, the one who sits in it, the names; then six strings, one string, dark."""
    r, w, g = m.RED, m.WHITE, m.GOLD
    s.beam(46, 0, "star_chase", r, w, 0, 2)
    s.icon(46, 1.5, "horned_throne", 1, ("red", "white", "yellow"), {8: 138}, "THE THRONE, a crown over the seat", 325, line=43)
    s.beam(46, 3, "cross_click", w, r, 1, 2)
    s.icon(47, 0.75, "winged_traveller", 4, ("white", "red", "yellow"), {8: 150}, "THE TRAVELLER, crowned", 320, line=44)
    s.pic(47, 2.75, f"Credit: '{SIGNED}', in white ({FACE})", m.lettering(SIGNED, FACE, "white", 170, budget=min(130, s.room(bar(47, 2.75))), width=325), {11: 50},
          text=SIGNED, look="credit")
    s.pic(48, 3.5, f"Credit: the title, '{NAME}', in gold ({FACE})", name_in(s.room(bar(48, 3.5)), "gold"), {11: 50}, text=NAME,
          look="credit")
    s.pic(49, 3.25, "THE STRINGS: six, the last chord", strings(6, 3, ("red", "white")), {11: 130}, look="strings", count=6)
    s.pic(50, 0.5, "THE STRINGS: one, still ringing", strings(1, 0, ("purple", "white"), 30, xs=(0,)), {11: 70}, look="strings", count=1)
    s.dark(bar(50, 1.9), "end")


SCORE = (_strings, _garden, _serpent, _chorus_1, _descent, _below, _burning_garden, _chorus_2, _peak, _throne)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    from .. import library  # noqa: F401  (it loads the pictures the other songs drew, which this one borrows)
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    page = "" if "--no-words" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
