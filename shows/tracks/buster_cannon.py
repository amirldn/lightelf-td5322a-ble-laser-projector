"""Buster Cannon, AJ Tracey: one night at the circus, and a human cannonball who keeps coming back for another go.

    .venv/bin/python -m shows.tracks.buster_cannon             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.buster_cannon --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.buster_cannon --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.buster_cannon --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (224.000 s decoded, the row's own length)
  Tempo    Combs over the snare band and over the hats each peak at 140.00 BPM; the kick's own comb at its half, 70.00. A bar is 1.714 s.
  Bar 0    0.036 s, the first sound in the file. The snare's rise sits 35.7 ms after k x 60/140 in bars 17-94 (10th to 90th percentile
           34.6-37.0), so nothing drifts. Bar lines: the bass comes in on 16, 72 and 112 within 10 ms of them, every hole ends on one,
           and the bells, the bass line and the snare part all repeat every four bars counted from 0.
  Bells    Bars 0-15 have one bell figure of four bars: beats 0, 1, 2, 6, 11, 12, 14. That is BELLS. From bar 8 a click on beats 0 and 2.
  Drums    Snares on beats 1 and 3, always, with ghosts that make a round of four bars (HITS, folded over bars 36-47 and 76-94).
           Bars 56-63 and 96-103 have no drums but a clap on every beat; 64-70 and 104-110 a soft kick under the claps (PULSE).
  Holes    Bar 15 (two clicks, then almost nothing), 71, 95, 111 and 120-121. The bass comes back out of them at 16, 72, 112 and 122.
           Smaller: the drums miss bars 32-33 and 72-73, and stop at the end of 47 and for all of 55.
  Voice    The hook is two takes of eight bars, A and B, used in turn four times: each return lines up with its first to the sample
           (correlation 0.6-1.0 at zero lag, bar by bar), so one reading serves all eight. In bars 3, 4, 5 and 7 of a take the name starts on beat
           0.95, the shot is sung on 2.1 and the vowel that ends the line on 3.1 (spectrograms of the clap bars, where nothing covers it).
           Verse 1 is a line a bar, from about beat 1.1. In verse 2 the lines slide earlier, from about beat 1 to about beat 0.3.
           The lyrics page's own timings run 0.1-0.3 s ahead of the voice. Not certain: any single word inside a verse line under drums.

  bars     what is heard                     what is seen
  0-7      bells, nothing else               HAZE ONLY: a lamp for each bell; then the big top goes up, rope by rope
  8-15     a click joins; then a hole        The bill is posted: who, and what. The cannon, Buster, the fuse. RISER, dark
  16-23    DROP, hook take A                 FIRST TRY. Bang: a flag comes out. Then smoke, and Buster sitting in it
  24-31    take B                            SECOND TRY. He flies, briefly, and finds the net
  32-55    verse 1, a line a bar             BLUE. The other acts: a thing for every line, two a pair of bars, the drum part between them
  56-63    hook A over claps                 Round the back; then the name in circus type, three bars running, each hung up another way
  64-71    hook B, a soft kick               Horses (built-in). THIRD TRY: the ring of fire, the paper drum. The hole: the fuse goes out
  72-95    DROP, verse 2                     RED. The green room is green, the only time. More acts; the curtain comes down
  96-103   hook A over claps                 HAZE ONLY but for the name, twice: trapezes, nets and ladders of light
  104-111  hook B, a soft kick               The big cat (built-in). FOURTH TRY: over the tent. The hole: one more fuse
  112-119  DROP, hook A, everything          PEAK, THE ONLY RAINBOW: over the moon
  120-127  a hole, then DROP, hook B         He comes down on a parachute, on to the net, and takes his bow; the last shot
  128      the last note rings               Who it was. Dark

THE LEAD is Buster: crash helmet, cape, no luck and no sense. THE MOTIF is the shot: the fuse on his name, the blast on the end of the line, and each
blast is another shape and each flight goes further: a flag, a cloud of soot, the net, the ring, the drum, over the tent, over the moon.
COLOUR: circus red, cream (white) and blue. Gold is fire and nothing else. Green is one room. Three at most, but for PEAK to CALM.
TYPE: Roman Duplex, the two-line face of a circus bill, big, one word at a time. Words only ever bend: a word that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets two plain words through by digest. Pictures and times are the same without it.
Lines about weapons, smoking, drink, fights or bodies get the elephant, the steam organ, plates, a drum with a hole. The cannon only ever fires Buster.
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

TITLE = "Buster Cannon"
ARTIST = "AJ Tracey"
AUDIO = "music/buster-cannon.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "buster-cannon-lyrics.txt"
DURATION = 224.0

BPM = 140.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.036
END = 130                                     # the last note (bar 128) has rung out by here
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.94                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "bells: haze"), (8, "the bill"), (16, "hook 1A: first try"), (24, "hook 1B: second try"), (32, "verse 1"), (48, "verse 1, on"), (56, "hook 2A: the name"),
            (64, "hook 2B: third try"), (72, "verse 2"), (96, "hook 3A: haze"), (104, "hook 3B: fourth try"), (112, "hook 4A: RAINBOW"), (120, "hook 4B: home"), (128, "last note"))
DROPS = (16, 72, 112, 122)
PEAK, CALM = 112, 120                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("buster-cannon")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {64.0625: ("prog:animation_a:7", 7.75), 104: ("prog:animation_a:34", 8)}        # bar: (a galloping horse / a big cat prowling, how many beats)
MAKER = "AJ TRACEY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
RWB, WRB, BWR, WBR, FIRE = ("red", "white", "blue"), ("white", "red", "blue"), ("blue", "white", "red"), ("white", "blue", "red"), ("white", "red", "yellow")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

TAKE = ((0, 1.6), (1, 1.1), (2, 1.1), (2, 3.9), (4, 0.95), (5, 0.95), (6, 0.9), (7, 0.95))      # the eight lines of the hook, in either take
ROOM = 3.1                                    # the beat the end of the title line falls on, in bars 3, 4, 5 and 7 of a take
ONSETS = (*((n + a, b) for n in (16, 24) for a, b in TAKE),
          *((32 + i, 1.1) for i in range(24)),
          *((n + a, b) for n in (56, 64) for a, b in TAKE),
          (72, 2.4), (73, 0.8), (74, 0.2), (75, 1.1), (76, 1.1), (77, 1.1), (78, 1.1), (79, 0.3), (80, 0.0), (81, 1.2), (82, 0.4), (83, 0.0),
          *((84 + i, b) for i, b in enumerate((0.3, 0.4, 0.6, 1.0, 0.3, 0.5, 0.8, 0.5, 0.6, 0.3, 0.5, 0.5))),
          *((n + a, b) for n in (96, 104, 112, 120) for a, b in TAKE))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {22: (-1, "9390298f3fb0"), 39: (-1, "187897ce0afc")}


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


# --- drawing: strokes in a box of -100..100, y up; role 0 the thing, 1 its detail, 2 a third colour ------------------------------------
# These are plain functions and not library icons: some need more points than an icon may have.

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rays(role: int, x: float, y: float, degs, a: float, b: float) -> list:
    return [(role, _ray(x, y, d, a, b)) for d in degs]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ring(x: float, y: float, r: float, n: int = 8, ry: float | None = None, a: float = 0) -> list:
    return _arc(x, y, r, r if ry is None else ry, a, a + 360, n)


POSES = {      # Buster's body from the neck (0, 34) down, and his cape: strokes in a box of about 60 either way
    "stand": ([[0, 34], [0, -8]], [[-26, -52], [-12, -50], [0, -8], [12, -50], [26, -52]], [[-34, -2], [-24, 14], [0, 26], [24, 14], [34, -2]], [[-6, 32], [-34, -26], [-10, -20]]),
    "bow": ([[0, 34], [0, -8]], [[-26, -52], [-12, -50], [0, -8], [12, -50], [26, -52]], [[-46, 58], [-24, 30], [0, 26], [24, 30], [46, 58]], [[-4, 32], [-40, 8], [-44, -30], [44, -30], [40, 8], [4, 32]]),
    "fly": ([[0, 34], [0, -14]], [[-14, -58], [-6, -34], [0, -14], [10, -36], [6, -60]], [[-20, 94], [-31, 54], [0, 26], [31, 54], [20, 94]], [[-2, 30], [-36, 0], [-30, -30], [-46, -56]]),
    "jump": ([[0, 34], [0, -8]], [[-40, -22], [-22, -36], [0, -8], [22, -36], [40, -22]], [[-46, 52], [-26, 36], [0, 26], [26, 36], [46, 52]], [[-4, 30], [-40, 16], [-52, -12]]),
    "hang": ([[0, 34], [0, -10]], [[-12, -56], [-6, -34], [0, -10], [14, -32], [20, -54]], [[-28, 92], [-33, 54], [0, 26], [33, 54], [28, 92]], [[-4, 30], [-30, -6], [-38, -40]]),
    "sit": ([[0, 34], [0, -8]], [[-44, 10], [-30, -4], [0, -8], [30, -4], [44, 10]], [[-40, 40], [-22, 24], [0, 26], [22, 24], [40, 40]], [])}


def _buster(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, pose: str = "stand", sooty: bool = False) -> list:
    """The human cannonball: a crash helmet with a visor, a cape. `turn` 0 is upright, -90 flying to the right."""
    body, legs, arms, cape = POSES[pose]
    out = [(0, _ring(0, 54, 20, 8, a=22)), (1, [[-14, 52], [0, 46], [14, 52]] if not sooty else [[-12, 58], [-4, 50]]), (0, body), (0, legs), (0, arms)]
    if sooty:
        out += [(1, [[-12, 50], [-4, 58]]), (1, [[4, 58], [12, 50]]), (1, [[4, 50], [12, 58]])]
    if cape:
        out.append((1, cape))
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _gun(x: float, y: float, s: float, aim: float, fuse: int = 0) -> list:
    """The circus cannon, short and fat, aimed `aim` degrees up to the right; `fuse` 0 none, 1 lit, 2 nearly gone."""
    barrel = [(0, [[-40, -25], [-54, 0], [-40, 25], [32, 21], [40, 33], [54, 33], [54, -33], [40, -33], [32, -21], [-40, -25]]), (1, [[-22, 24], [-4, -23], [14, 22]])]
    out = _all(barrel, turn=aim, dy=10) + [(1, _ring(-4, -34, 33, 10)), (1, [[-37, -34], [29, -34]]), (1, [[-4, -67], [-4, -1]]), (0, [[-26, -28], [-70, -66], [-90, -66]])]
    c, d = math.cos(math.radians(aim)), math.sin(math.radians(aim))
    bx, by = -54 * c, -54 * d + 10
    if fuse:
        tip = (bx - (28, 12)[fuse - 1], by + (24, 12)[fuse - 1])
        out += [(1, [[bx, by], list(tip)])] + _rays(2, *tip, (20, 80, 140, 200, 280), 6, (19, 25)[fuse - 1])
    return _all(out, scale=s, dx=x, dy=y)


def _mouth(x: float, y: float, s: float, aim: float, out: float = 0) -> tuple[float, float]:
    """Where the muzzle of `_gun` is (and `out` further along)."""
    c, d = math.cos(math.radians(aim)), math.sin(math.radians(aim))
    return x + s * (54 + out) * c, y + s * ((54 + out) * d + 10)


def _tent(x: float, y: float, s: float) -> list:
    """The big top, small: a flag, a roof, stripes."""
    return _all([(0, [[-90, 0], [-70, 26], [0, 70], [70, 26], [90, 0], [-90, 0]]), (0, [[-78, 0], [-78, -46], [78, -46], [78, 0]]), (1, [[0, 70], [-30, 0], [-28, -46]]), (1, [[0, 70], [30, 0], [28, -46]]),
                 (2, [[0, 70], [0, 98], [24, 90], [0, 82]])], scale=s, dx=x, dy=y)


def _net(y: float, sag: float, x: float = 0, w: float = 96) -> list:
    """The trampoline net between two posts, sagging by `sag` at x."""
    return [(1, [[-w, y - 34], [-w, y], [x - 24, y - sag], [x + 24, y - sag], [w, y], [w, y - 34]]), *[(1, [[a, y - sag * (1 - abs(a - x) / (w + abs(x))) - 2], [a + 12, y - sag * 0.8 - 20]]) for a in (-66, -34, 24, 54)]]


# the shot, in order: how every try went

def _loaded(k: int = 0) -> list:
    """Buster in the barrel, waving: 0 the fuse just lit, 1 aimed higher and nearly burnt, 2 the other hand up, a bigger spark."""
    aim, x, y, s = ((26, -22, -16, 1.1), (38, -20, -20, 1.1), (32, -20, -18, 1.14))[k % 3]
    a, b = _mouth(x, y, s, aim, 22)
    up = ((30, 44), (44, 30), (48, 22))[k % 3]
    crew = _all([(0, _ring(0, 0, 20, 8, a=22)), (1, [[-14, 2], [0, -4], [14, 2]]), (0, [[-20, -20], [-34, -2], [-28, up[0]]]), (0, [[20, -20], [34, -2], [28, up[1]]])], turn=aim - 90, dx=a, dy=b)
    return _gun(x, y, s, aim, (1, 2, 2)[k % 3]) + crew


def _misfire(k: int = 0) -> list:
    """A flag comes out of the barrel, with room on it for one word."""
    a, b = _mouth(-52, -46, 0.86, 34)
    return _gun(-52, -46, 0.86, 34)[:-1] + [(1, [[a, b], [a - 4, b + 100]]), (2, [[a - 4, b + 100], [98, b + 100], [98, b + 46], [a - 2, b + 46]])]


def _soot(k: int = 0) -> list:
    """Smoke, and Buster sitting in it, black, his eyes crossed."""
    k %= 2
    puff = [(1, [p for a in range(4) for p in _arc(x + s * 20 * math.cos(math.radians(90 * a)), y + s * 16 * math.sin(math.radians(90 * a)), 17 * s, 15 * s, 90 * a - 95, 90 * a + 95, 4)]) for x, y, s in ((-66, 56, (0.8, 1.0)[k]), (70, 30, (1.0, 0.8)[k]))]
    return _buster(0, -24, 1.35, (6, -6)[k], "sit", True) + puff + [(2, [[-96, -52], [96, -52]]), (2, [[-14, 78], [-6, 94 + 6 * k]]), (2, [[10, 78], [16, 98 - 4 * k]])]


def _away(k: int = 0) -> list:
    """He is out: Buster in the air, the wind behind him; 1 higher and steeper."""
    k %= 2
    turn = (-68, -48)[k]
    return _buster((14, 10)[k], (6, 10)[k], 1.3, turn, "fly") + [(2, _ray(x, y, 90 + turn, 0, -d)) for x, y, d in ((-58, 26, 40), (-48, -30, 50), (-28, -62, 40), (-66, 0, 24))]


def _landed(k: int = 0) -> list:
    """The net: 0 it has him, 1 it throws him back up."""
    if k % 2:
        return _buster(0, 30, 1.0, 0, "jump") + _net(-52, 8) + [(2, [[x, -30], [x, -6]]) for x in (-56, 56, -28, 28)]
    return _buster(0, -14, 1.0, 14, "sit") + _net(-16, 56) + [(2, _arc(0, 34, r, r * 0.6, 50, 130, 3)) for r in (44, 62)]


def _fire_ring(k: int = 0) -> list:
    """Through the ring of fire: 0 coming, 1 half way through."""
    k %= 2
    flames = [[(66 + (30 if i % 2 else 4) + (8 if (i // 2 + k) % 2 else 0)) * math.cos(math.radians(18 * i)) * 0.62 + 30, (66 + (30 if i % 2 else 4) + (8 if (i // 2 + k) % 2 else 0)) * math.sin(math.radians(18 * i))] for i in range(21)]
    return [(2, flames), (1, _ring(30, 0, 36, 12, 58))] + _buster((-52, 14)[k], 0, (0.8, 0.9)[k], -84, "fly")


def _paper_drum(k: int = 0) -> list:
    """The paper drum: 0 whole, a harlequin diamond on it, 1 he is through and it is torn."""
    if k % 2 == 0:
        return [(0, _ring(-24, 0, 60, 14, 86)), (0, [[-24, 86], [10, 86], *_arc(10, 0, 60, 86, 90, -90, 7)[1:], [-24, -86]]), (1, [[-24, 52], [-56, 0], [-24, -52], [8, 0], [-24, 52]]), (1, [[-24, 24], [-38, 0], [-24, -24], [-10, 0], [-24, 24]]), (2, [[-24, -86], [-44, -100]]), (2, [[10, -86], [30, -100]])]
    torn = [[-40 + (32, 25, 30, 23)[i % 4] * math.cos(math.radians(30 * i)), (60, 48, 56, 44)[i % 4] * math.sin(math.radians(30 * i))] for i in range(13)]
    return [(1, _ring(-40, 0, 50, 13, 84)), (1, torn)] + _buster(32, 2, 1.0, -84, "fly") + [(2, [[x, y], [x + 10, y + 8], [x + 12, y - 5], [x, y]]) for x, y in ((-6, 62), (10, -62), (70, 66))]


def _over_tent(k: int = 0) -> list:
    """Out through the roof: the big top far below."""
    k %= 2
    return _tent(-10, -58, 0.66) + _buster((-6, 24)[k], (38, 46)[k], 0.85, (-36, -80)[k], "fly") + [(2, _arc(-20, -4, (30, 62)[k], 56, 180, 100, 4))] + _all([(2, [[-7, 0], [7, 0]]), (2, [[0, -7], [0, 7]])], dx=-70, dy=66) + _all([(2, [[-7, 0], [7, 0]]), (2, [[0, -7], [0, 7]])], dx=78, dy=-8)


def _over_moon(k: int = 0) -> list:
    """Over the moon, which has noticed."""
    k %= 2
    moon = [(1, _arc(-10, -34, 58, 58, 50, 310, 13) + _arc(16, -34, 48, 46, 292, 68, 8)), (1, _arc(-40, -20, 7, 7, 200, 340, 3)), (1, _arc(-34, -54, 12, 9, 200, 340, 3))]
    return moon + _buster((-24, 26)[k], (62, 56)[k], 0.72, (-64, -104)[k], "fly") + _rays(2, (78, -84)[k], (2, 70)[k], (0, 90, 180, 270), 4, 15) + _rays(2, (62, -86)[k], (-70, 8)[k], (45, 135, 225, 315), 4, 12)


def _parachute(k: int = 0) -> list:
    """Coming down under a striped parachute, swinging."""
    turn = (-9, 9)[k % 2]
    canopy = [(1, _arc(0, 34, 84, 62, 180, 0, 9)), (1, [[-84, 34], [-56, 22], [-28, 34], [0, 22], [28, 34], [56, 22], [84, 34]]), (2, [[0, 96], [-28, 34], [-10, -10]]), (2, [[0, 96], [28, 34], [10, -10]]), (2, [[-84, 34], [-12, -12]]), (2, [[84, 34], [12, -12]])]
    return _all(canopy + _buster(0, -52, 0.72, 0, "hang"), turn=turn, scale=0.96)


def _takes_bow(k: int = 0) -> list:
    """Buster on his tub, arms up, cape wide, bouquets landing."""
    k %= 2
    tub = [(2, [[-44, -92], [-36, -56], [36, -56], [44, -92], [-44, -92]]), (2, [[-24, -56], [-12, -92], [0, -56], [12, -92], [24, -56]])]
    return _buster(0, 2 + 6 * k, 1.05, 0, "bow") + tub + [(1, _ray(x, y, d, 0, 16)) for x, y in (((-78, 20), (78, 40)) if k else ((-74, 60), (76, 6))) for d in (30, 90, 150, 270)]


SHOTS = {f.__name__: f for f in (_loaded, _misfire, _soot, _away, _landed, _fire_ring, _paper_drum, _over_tent, _over_moon, _parachute, _takes_bow)}


# the hook's other lines

def _soda(k: int = 0) -> list:
    """Two paper cups of pop with straws, clinking."""
    t = (8, 20)[k % 2]
    out = []
    for s in (-1, 1):
        cup = [(0, [[-28, 40], [-20, -60], [20, -60], [28, 40], [-28, 40]]), (1, [[-24, 8], [24, 8]]), (1, [[-22, -24], [22, -24]]), (2, [[4, 40], [16, 84], [34, 88]])]
        out += [(r, [[s * p[0], p[1]] for p in st]) for r, st in _all(cup, turn=t, dx=-46 + t / 2, dy=-8)]
    return out + (_rays(1, 0, 48, (60, 90, 120), 6, 28) if k % 2 else [(2, _ring(x, y, 5, 5)) for x, y in ((-8, 66), (10, 84))])


def _stands(k: int = 0) -> list:
    """The audience, two rows of them; then their arms go up."""
    k %= 2
    out = []
    for y, xs in ((-42, (-72, -24, 24, 72)), (18, (-48, 0, 48))):
        for i, x in enumerate(xs):
            arms = [[x - 22, y + 40], [x - 18, y - 12], [x, y - 6], [x + 18, y - 12], [x + 22, y + 40]] if (k and y > 0) else [[x - 18, y - 32], [x - 14, y - 14], [x + 14, y - 14], [x + 18, y - 32]]
            out += [(i % 2 if y < 0 else 0, _ring(x, y + 8, 14, 7)), (i % 2 if y < 0 else 0, arms)]
    return out + [(2, [[-98, -78], [98, -78]]), (2, [[-76, -18], [76, -18]])]


def _stage(k: int = 0) -> list:
    """The curtain: 0 opening, a tub in the light, 1 wide open, Buster on it."""
    k %= 2
    out = [(1, [[-100, 88], [100, 88]])]
    for s in (-1, 1):
        x = (30, 62)[k]
        out += [(0, [[s * x, 88], [s * (x + 4), 30], [s * (x + 24), 4], [s * (x + 14), -80], [s * 100, -80], [s * 100, 88]]), (0, [[s * 84, 88], [s * 84, -80]])]
    out += [(2, [[-24, -80], [-20, -56], [20, -56], [24, -80], [-24, -80]])]
    return out + (_buster(0, -8, 0.88, 0, "bow") if k else [(1, [[-6, 88], [-20, -56]]), (1, [[6, 88], [20, -56]])])


def _tickets(k: int = 0) -> list:
    """A roll of tickets running out across the floor."""
    x = (30, 66)[k % 2]
    out = [(0, _ring(-44, 26, 46, 14)), (0, _ring(-44, 26, 15, 7)), (1, _arc(-44, 26, 31, 31, 30, 240, 6)), (0, [[-44, -20], [x + 30, -20], [x + 24, -36], [x + 30, -52], [-70, -52], [-82, 2]])]
    return out + [(1, [[a, -20], [a, -52]]) for a in range(-22, x + 16, 28)] + [(2, _ray(a - 14, -36, d, -7, 7)) for a in range(-22, x + 16, 28) for d in (0, 90)]


def _juggler(k: int = 0) -> list:
    """Buster, juggling cannonballs."""
    k %= 2
    a0 = (0, 36)[k]
    return _buster(0, -46, 0.95, 0, "jump") + [(2, _ring(74 * math.cos(math.radians(a)), 6 + 82 * math.sin(math.radians(a)), 13, 7)) for a in (18 + a0, 54 + a0, 90 + a0, 126 + a0)[:4]]


# verse 1: the acts

def _grove(k: int = 0) -> list:
    """The tent pitched in a grove."""
    trees = [(2, [[x - 5, -72], [x - 5, y - 26], *_arc(x, y, 22, 30, 250, -70, 7), [x + 5, -72]]) for x, y in ((-80, 26), (82, 30), (-46, 58), (50, 60))]
    return _tent(0, -24, 0.62)[:4] + trees + [(1, [[-100, -72], [100, -72]])]


def _boot(k: int = 0) -> list:
    """A clown's boot, a ball, a hole in the ground."""
    k %= 2
    boot = [(0, [[-22, 60], [-20, 6], [-30, -22], [44, -22], [54, -2], [34, 16], [12, 14], [10, 60], [-22, 60]]), (1, [[-26, -10], [48, -10]]), (1, [[-22, 48], [10, 48]])]
    bx, by = ((22, -30), (62, -54))[k]
    return _all(boot, scale=0.95, turn=(-18, 26)[k], dx=-46, dy=28) + [(2, _ring(bx, by, 17, 9)), (2, _ray(bx, by, 40, -17, 17)), (1, _ring(64, -74, 34, 10, 10)), (0, [[-100, -74], [28, -74]])] + [(2, [[4, y], [28, y - 14]]) for y in ((20, 0) if k else ())]


def _shoes(k: int = 0) -> list:
    """A pair of enormous clown's shoes, tapping."""
    out = []
    for s in (-1, 1):
        up = (18 if (s > 0) == bool(k % 2) else 0)
        shoe = [(0, [[-34, 46], [-36, -24], [30, -24], [58, -18], [66, 6], [44, 22], [16, 12], [0, 20], [-4, 46], [-34, 46]]), (1, [[-34, -12], [60, -12]]), (2, [[-6, 26], [-22, 38], [-22, 18], [-6, 26], [8, 38], [8, 18], [-6, 26]])]
        out += [(r, [[s * p[0], p[1]] for p in st]) for r, st in _all(shoe, scale=0.78, turn=up, dx=46, dy=-14 + up)]
    return out + [(2, _ray(x, 58, d, 0, 18)) for x, d in ((-72, 120), (72, 60))]


def _mask(k: int = 0) -> list:
    """A mask on a stick; then lifted, and a wink under it."""
    k %= 2
    mask = [(0, [[-70, 24], [-56, 40], [-20, 34], [0, 24], [20, 34], [56, 40], [70, 24], [58, -14], [26, -22], [0, -4], [-26, -22], [-58, -14], [-70, 24]]), (1, _ring(-34, 10, 16, 7, 10)), (1, _ring(34, 10, 16, 7, 10)), (2, [[66, 6], [84, -70]]),
            *[(2, [[s * 60, 36], [s * a, b]]) for s in (-1, 1) for a, b in ((62, 74), (84, 62))]]
    if not k:
        return mask + [(1, _arc(0, -44, 26, 16, 200, 340, 5))]
    return _all(mask, scale=0.86, dy=46, turn=-8) + [(0, _arc(0, -12, 58, 70, 200, 340, 7)), (1, [[-34, -8], [-14, -8]]), (1, _arc(24, -10, 9, 9, 0, 360, 6)), (1, _arc(0, -38, 26, 20, 200, 340, 5))]


def _pyramid(k: int = 0) -> list:
    """Six acrobats in a pyramid; then the top one has his arms out."""
    out = []
    for y, xs in ((-66, (-56, 0, 56)), (-10, (-28, 28)), (46, (0,))):
        for x in xs:
            top = y > 40
            out += [(0, _ring(x, y + 32, 9, 6)), (0, [[x - 14, y - 26], [x, y], [x + 14, y - 26]]), (0, [[x, y], [x, y + 22]]),
                    (1, [[x - 28, y + (26 if k % 2 else -2)], [x, y + 16], [x + 28, y + (26 if k % 2 else -2)]] if top else [[x - 24, y + 28], [x, y + 14], [x + 24, y + 28]])]
    return out + [(2, [[-96, -94], [96, -94]])]


def _tandem(k: int = 0) -> list:
    """A bicycle made for three, all pedalling."""
    k %= 2
    out = [(1, _ring(s * 66, -46, 28, 10)) for s in (-1, 1)] + [(1, _ray(s * 66, -46, 45 * k + d, -28, 28)) for s in (-1, 1) for d in (20, 110)] + [(0, [[-66, -46], [-52, -8], [58, -8], [66, -46], [-44, -46], [-66, -46]]), (0, [[58, -8], [54, 12], [68, 18]])]
    for i, x in enumerate((-44, -4, 36)):
        out += [(2, _ring(x + 10, 60, 11, 6)), (2, [[x + 22, 18], [x + 6, 38], [x, 4], [x + 16, -14], [x + 6, -34 + (10 if (i + k) % 2 else 0)]])]
    return out


def _megaphone(k: int = 0) -> list:
    """The ringmaster's megaphone, crossed out."""
    k %= 2
    out = [(0, [[-58, -12], [-58, 14], [30, 54], [30, -52], [-58, -12]]), (0, _ring(30, 1, 12, 9, 53)), (1, [[-42, -20], [-36, -50], [-18, -50], [-22, -28]])]
    return out + ([(2, [[-84, -74], [84, 76]]), (2, [[-84, 76], [84, -74]])] if k else [(2, _arc(40, 1, r, r, -35, 35, 4)) for r in (34, 52)])


def _organ(k: int = 0) -> list:
    """A steam organ on its wagon, puffing."""
    k %= 2
    pipes = [(0, [[x, 0], [x, h], [x + 14, h], [x + 14, 0]]) for x, h in ((-50, 28), (-28, 44), (-6, 56), (16, 44), (38, 28))]
    puffs = [(2, _ring(x, y + 8 * k, r + 3 * k, 6)) for x, y, r in ((-42, 46, 8), (1, 76, 11), (46, 46, 8))]
    return pipes + puffs + [(0, _rect(68, 24, 0, -24)), (1, [[-56, -12], [56, -12], [56, -26], [-56, -26], [-56, -12]]), *[(1, [[x, -12], [x, -26]]) for x in (-28, 0, 28)], (1, _ring(-42, -66, 18, 8)), (1, _ring(42, -66, 18, 8))]


def _teeth(k: int = 0) -> list:
    """Clockwork teeth, chattering: open, shut, on two feet."""
    gap = (24, 5)[k % 2]
    out = []
    for s in (-1, 1):
        y = s * gap
        out += [(0, [[-60, y], [-66, y + s * 20], [-48, y + s * 38], [48, y + s * 38], [66, y + s * 20], [60, y], [-60, y]]), *[(1, [[x, y], [x, y + s * 20]]) for x in (-40, -20, 0, 20, 40)], (1, [[-62, y + s * 20], [62, y + s * 20]])]
    return out + [(2, [[72, 0], [86, 0], [86, 16], [98, 16], [98, -16], [86, -16], [86, 0]]), *[(2, [[s * 30, -gap - 38], [s * 30, -78], [s * 52, -78]]) for s in (-1, 1)]]


def _chest(k: int = 0) -> list:
    """The takings: a strongbox, open, coins up out of it."""
    k %= 2
    return [(0, _rect(62, 28, 0, -50)), (0, [[-62, -22], [-74, 14], [-60, 34], [-50, 38]]), (0, [[62, -22], [74, 14], [60, 34], [50, 38]]), (1, [[-62, -34], [62, -34]]), (2, [[-9, -38], [-9, -58], [9, -58], [9, -38], [-9, -38]])] + \
        [(1, _ring(x, y + (10 if (i + k) % 2 else -4), 13, 8, 13 if (i + k) % 3 else 8)) for i, (x, y) in enumerate(((-36, 0), (0, 12), (36, 0), (-18, 48), (20, 54)))]


def _banana(k: int = 0) -> list:
    """A banana skin, and Buster on it: 0 the foot goes, 1 so does the rest."""
    k %= 2
    skin = [(2, [[a - 34, -84], [a - 20, -66], [a, -58], [a + 6, -44], [a + 12, -58], [a + 30, -66], [a + 42, -84]]) for a in (-34,)] + [(2, [[-34, -58], [-30, -86]])]
    return skin + (_buster(14, 4, 1.05, 74, "jump") if k else _buster(14, 4, 1.05, 24, "jump")) + [(1, [[-100, -88], [100, -88]]), (1, _arc(20, 10, 88, 76, *((-20, 20) if k else (20, 60)), 4)), (1, _arc(20, 10, 74, 62, *((-15, 15) if k else (25, 55)), 3))]


def _tears(k: int = 0) -> list:
    """A clown in a bowler hat, crying two fountains."""
    k %= 2
    out = [(0, _arc(0, -10, 50, 54, 205, 515, 12)), (1, _ring(0, -14, 11, 7)), (1, _arc(0, -48, 24, 13, 20, 160, 5)), (0, [[-46, 34], [46, 34]]), (0, [[-32, 34], [-30, 62], [-14, 72], [14, 72], [30, 62], [32, 34]]), *[(1, [[s * 28, 4], [s * 14, 10]]) for s in (-1, 1)]]
    for s in (-1, 1):
        out += [(2, [[s * 26, 4], [s * 44, (44, 34)[k]], [s * 66, (48, 38)[k]], [s * 84, 16], [s * 92, -34]]), (2, [[s * 26, -4], [s * 48, (18, 10)[k]], [s * 64, (12, 4)[k]], [s * 74, -44]]), (2, [[s * 88, -60], [s * 84, -76]])]
    return out


def _tightrope(k: int = 0) -> list:
    """Buster on the high wire with a pole, not at all steady."""
    t = (14, -14)[k % 2]
    return _buster(0, -2, 1.0, t, "stand") + _all([(1, [[-96, 8], [96, 8]])], turn=-t * 1.2, dy=6) + [(2, [[-100, -44], [0, -56], [100, -44]]), (2, [[-94, -96], [-94, -30]]), (2, [[94, -96], [94, -30]])] + [(1, _arc(0, 56, 34, 34, *((20, 60) if t > 0 else (120, 160)), 3))]


def _gramophone(k: int = 0) -> list:
    """A gramophone: the horn, the disc; the notes fall out of it on the floor."""
    k %= 2
    out = [(0, [[-12, 0], [-2, 24], [18, 34], [28, 82], [82, 40], [44, 12], [10, 12], [-12, -8]]), (0, [[-62, -30], [-62, -62], [42, -62], [42, -30], [-62, -30]]), (1, _ring(-12, -20, 44, 12, 11)), (1, [[-74, -62], [54, -62]])]
    return out + [(2, [[x - 8, y], [x, y], [x, y + 28], [x + 14, y + 22]]) for x, y in (((82, -14), (66, -54)) if k else ((-60, 44), (-28, 62)))] + [(1, _ray(56, 60, 50, 34, 48))]


def _strongman(k: int = 0) -> list:
    """The strongman, moustache and all: the bar at his chest, then over his head."""
    k %= 2
    y = (12, 78)[k]
    arms = [[[s * 24, 22], [s * 46, 4], [s * 38, y]] for s in (-1, 1)] if not k else [[[s * 24, 22], [s * 48, 42], [s * 40, y]] for s in (-1, 1)]
    return [(0, _ring(0, 46, 16, 8)), (1, [[-16, 36], [-6, 42], [0, 38], [6, 42], [16, 36]]), (0, [[-26, 24], [26, 24], [14, -24], [-14, -24], [-26, 24]]), (0, [[-26, -88], [-20, -50], [-14, -24], [14, -24], [20, -50], [26, -88]]), *[(0, a) for a in arms],
            (2, [[-70, y], [70, y]]), (2, _ring(-84, y, 17, 9)), (2, _ring(84, y, 17, 9)), (1, [[-20, 6], [18, 6]])]


def _elephant(k: int = 0) -> list:
    """The elephant on a tub: 0 its trunk out, long as you like, 1 trunk up, a fountain."""
    k %= 2
    trunk = [[36, 26], [56, 22], [74, 4], [82, -26], [98, -30]] if not k else [[36, 26], [58, 30], [66, 52], [58, 78], [70, 90]]
    under = [[72, -30], [64, 0], [50, 6], [32, -4]] if not k else [[52, 86], [46, 66], [50, 46], [32, -4]]
    body = [[-6, 56], [-40, 54], [-72, 38], [-82, 4], [-78, -52], [-54, -52], [-50, -20], [-16, -22], [-14, -52], [10, -52], [16, -10], [32, -4]]
    out = [(0, [[-6, 56], [18, 58], *trunk]), (0, under), (0, body), (0, [[-10, 48], [-34, 30], [-30, 0], [-8, 4], [4, 26], [-10, 48]]), (1, _ring(22, 36, 4, 4)), (0, [[34, 8], [50, -4]]), (0, [[-82, 10], [-94, -14]]), (1, [[-92, -92], [-84, -54], [16, -54], [24, -92], [-92, -92]]), (1, [[-58, -54], [-46, -92], [-34, -54], [-22, -92], [-10, -54]])]
    return out + ([(2, _arc(70 + s * 14, 88, 14, 12, *((180, 0) if s > 0 else (0, 180)), 4)) for s in (-1, 1)] if k else [(2, _ray(100, -34, d, 6, 18)) for d in (-60, -20)])


def _stilts(k: int = 0) -> list:
    """Buster on stilts, stepping over a chequered floor."""
    k %= 2
    a, b = ((-34, 14), (-12, 40))[k]
    return _buster(0, 48, 0.74, 0, "bow") + [(2, [[-10, 12], [a, -72]]), (2, [[10, 12], [b, -72 + 14 * k]]), (2, [[a - 8, -72], [a + 8, -72]]), (2, [[b - 8, -72 + 14 * k], [b + 8, -72 + 14 * k]])] + \
        [(1, [[-100, -76], [100, -76]]), (1, [[-100, -96], [100, -96]]), *[(1, [[x, -76], [x + 10, -96]]) for x in (-80, -40, 0, 40, 80)]]


def _drum(k: int = 0) -> list:
    """A big drum: 0 struck, 1 a boot-sized hole in it."""
    k %= 2
    out = [(0, _ring(-8, -4, 70, 16)), (0, _ring(-8, -4, 58, 14)), (1, [[-50, -62], [-66, -92]]), (1, [[34, -62], [50, -92]])]
    if k:
        return out + [(2, [[-44, 32], [-24, 12], [-32, -2], [-6, -8], [-14, -26], [20, -44], [8, -18], [24, -6], [-2, 8], [6, 28], [-18, 22], [-44, 32]]), (1, [[60, 66], [90, 92]])]
    return out + [(1, [[26, 22], [84, 84]]), (1, _ring(20, 16, 11, 7))] + _rays(2, 20, 16, (150, 200, 250, 300), 20, 38)


def _band(k: int = 0) -> list:
    """The one-man band: a drum on his back, cymbals on his knees, a horn."""
    k %= 2
    return [(0, _ring(8, 62, 15, 8)), (0, [[8, 46], [8, -14]]), (0, [[-8, -88], [-2, -50], [8, -14], [30 + 6 * k, -44], [26, -84]]), (1, _ring(-38, 14, 34, 11)), (1, _ring(-38, 14, 22, 8)), (0, [[8, 34], [34, 20], [48, 46]]),
            (2, [[24, 56], [58, 54], [82, 72], [82, 34], [58, 48]]), (1, [[-4 - 10 * k, -46], [18 + 8 * k, -50]]), (0, [[8, 34], [-14, 60], [-24, 58 - 20 * k]]), (2, [[-28, 78], [-22, 92]]), (2, _ray(92, 54, 30, 0, 12)), (2, _ray(92, 48, -20, 0, 12))]


def _striker(k: int = 0) -> list:
    """Try your strength: the mallet up; then the puck at the top, the bell ringing."""
    k %= 2
    y = (-52, 56)[k]
    return [(0, [[14, -78], [14, 62], [44, 62], [44, -78], [14, -78]]), (1, _arc(29, 74, 18, 18, 0, 180, 6)), (1, [[11, 74], [47, 74]]), (2, _rect(11, 7, 29, y)), *[(0, [[14, a], [23, a]]) for a in (-40, -10, 20)], (0, [[-30, -84], [80, -84]])] + \
        _buster(-50, -22, 0.8, (0, -16)[k], "stand") + ([(1, [[-32, -8], [2, -66]]), (1, _rect(9, 13, 2, -70)), *_rays(1, 29, 78, (30, 60, 120, 150), 26, 42)] if k else [(1, [[-34, 0], [-66, 58]]), (1, _rect(15, 9, -66, 64))])


def _stage_door(k: int = 0) -> list:
    """The way in round the back: a flap in the canvas, a star over it, a lantern."""
    k %= 2
    star = [[(17, 8)[i % 2] * math.cos(math.radians(90 + 36 * i)), 70 + (17, 8)[i % 2] * math.sin(math.radians(90 + 36 * i))] for i in range(11)]
    x = (6, 34)[k]
    return [(0, [[-46, -88], [-46, 44], [46, 44], [46, -88]]), (0, [[-46, 44], [-x, -88], [-46, -88]]), (0, [[46, 44], [x, -88], [46, -88]]), (1, star), (2, [[72, 60], [72, 30], [62, 22], [62, -2], [82, -2], [82, 22], [72, 30]]), (2, [[60, 60], [46, 60]]), (0, [[-100, -88], [100, -88]]),
            *_rays(2, 72, 10, (200, 340), 18, 28)]


def _clown_car(k: int = 0) -> list:
    """One very small car and everyone in it."""
    k %= 2
    out = [(0, [[-76, -52], [-80, -22], [-48, -16], [-38, 10], [36, 10], [46, -16], [82, -22], [80, -52], [-76, -52]]), (1, _ring(-44, -54, 18, 8)), (1, _ring(44, -54, 18, 8)), (0, [[-2, 10], [-2, -40]])]
    for i, (x, y) in enumerate(((-54, 22), (-28, 38), (0, 48), (28, 38), (54, 22), (0, 78))):
        up = 6 if (i + k) % 2 else 0
        out += [((2, 1)[i % 2], _ring(x, y + up, 12, 7))]
    return out + [(2, [[-88, -34], [-100, -30 + 6 * k]])]


def _caravan(k: int = 0) -> list:
    """A showman's caravan on the road at night."""
    k %= 2
    return [(0, [[-60, -38], [-66, 26], [-40, 44], [28, 44], [54, 26], [48, -38], [-60, -38]]), (0, [[-74, 26], [62, 26]]), (1, _rect(13, 12, -30, 4)), (1, [[8, -38], [8, 16], [32, 16], [32, -38]]), (1, _ring(-34, -52, 17, 8)), (1, _ring(26, -52, 17, 8)), (1, _ray(-34, -52, 45 + 45 * k, -17, 17)), (1, _ray(26, -52, 45 + 45 * k, -17, 17)),
            (0, [[48, -38], [90, -46]]), (2, _arc(72, 74, 19, 19, 60, 300, 7) + _arc(80, 74, 12, 15, 290, 70, 4)), (2, [[-30, 44], [-30, 60], [-20, 60], [-20, 44]]), (2, _ring(-18 + 8 * k, 74 + 5 * k, 8, 6)), (0, [[-100, -70], [100, -70]])]


def _hat(k: int = 0) -> list:
    """A rabbit out of a top hat; and another, and another."""
    def rabbit(x, y, s):
        return _all([(1, _ring(0, 0, 17, 8)), (1, [[-10, 14], [-18, 52], [-4, 48], [-2, 17]]), (1, [[2, 17], [6, 50], [20, 50], [10, 14]]), (2, [[-7, 2], [-5, 2]]), (2, [[5, 2], [7, 2]]), (2, [[-6, -4], [0, -8], [6, -4]])], scale=s, dx=x, dy=y)
    hat = [(0, _ring(0, -22, 58, 12, 11)), (0, [[-38, -30], [-32, -84], [32, -84], [38, -30]]), (0, [[-34, -68], [34, -68]])]
    return hat + (rabbit(-38, 18, 0.72) + rabbit(0, 30, 0.85) + rabbit(38, 18, 0.72) if k % 2 else rabbit(0, 14, 1.15) + _rays(2, 0, 14, (10, 40, 140, 170), 44, 66))


# verse 2: more of them

def _mirror(k: int = 0) -> list:
    """The dressing-room mirror, bulbs all round, a helmet waiting on the table."""
    k %= 2
    bulbs = [(-66, 74), (0, 88), (66, 74), (-80, 30), (80, 30), (-80, -14), (80, -14)]
    return [(0, _rect(62, 52, 0, 20)), (0, [[-92, -44], [92, -44]]), *[(1, _ring(x, y, (9, 6)[(i + k) % 2], 5)) for i, (x, y) in enumerate(bulbs)], (2, _arc(0, -20, 32, 38, 180, 0, 8)), (2, [[-32, -20], [32, -20]]), (2, [[-22, 0], [0, -8], [22, 0]]), (0, [[-76, -44], [-76, -92]]), (0, [[76, -44], [76, -92]])]


def _parrot(k: int = 0) -> list:
    """A green parrot on a hoop, swinging."""
    k %= 2
    bird = [(0, [[-6, 48], [14, 46], [24, 30], [18, 4], [6, -26], [-14, -76], [-26, -72], [-18, -30], [-24, 6], [-18, 36], [-6, 48]]), (0, [[-2, 26], [-10, -2], [2, -26]]), (1, [[22, 38], [38, 28], [24, 18]]), (1, _ring(8, 34, 4, 5))]
    return _all([(2, _ring(0, 0, 72, 16)), (2, [[0, 72], [0, 100]]), (1, [[-16, -26], [16, -26]]), *_all(bird, scale=0.95, dy=2)], turn=(-10, 10)[k])


def _seal(k: int = 0) -> list:
    """A seal, a ball on its nose."""
    k %= 2
    body = [[34, 40], [20, 44], [4, 34], [-6, 6], [-34, -24], [-66, -40], [-92, -30], [-80, -48], [-92, -62], [-60, -58], [16, -58], [30, -44], [28, -10], [30, 14], [42, 28], [34, 40]]
    return [(0, body), (0, [[8, -20], [34, -40 - 14 * k], [44, -58], [24, -52]]), (1, _ring(20, 30, 4, 4)), (2, _ring(46, 68 + 8 * k, 26, 11)), (2, _arc(46, 68 + 8 * k, 11, 26, 90, 270, 4)), (2, _arc(46, 68 + 8 * k, 11, 26, 90, -90, 4)), (1, [[-88, -92], [-78, -62], [46, -62], [56, -92], [-88, -92]]), (1, [[42, 24], [60, 14]])]


def _squirt(k: int = 0) -> list:
    """The flower in a clown's buttonhole: it squirts."""
    k %= 2
    petals = [p for i in range(6) for p in _arc(-22 + 30 * math.cos(math.radians(60 * i)), 22 + 30 * math.sin(math.radians(60 * i)), 17, 17, 60 * i - 100, 60 * i + 100, 3)]
    out = [(0, petals + [petals[0]]), (1, _ring(-22, 22, 13, 7)), (1, [[-26, -26], [-34, -88]]), (1, [[-30, -54], [-60, -36], [-66, -58], [-30, -62]])]
    return out + ([(2, [[-8, 24], [30, 50], [66, 44], [90, 10]]), (2, [[-8, 20], [30, 34], [62, 22], [80, -10]]), *[(2, [[x, y], [x + 3, y - 12]]) for x, y in ((92, -8), (76, -30), (98, -36))]] if k else [(2, [[10, 26], [26, 30]]), (2, [[10, 14], [24, 10]])])


def _bottles(k: int = 0) -> list:
    """Six milk bottles and one ball; then five."""
    k %= 2
    one = [[-13, -26], [-13, 6], [-5, 18], [-5, 28], [5, 28], [5, 18], [13, 6], [13, -26], [-13, -26]]
    spots = [(-34, -46, 0), (0, -46, 0), (34, -46, 0), (-17, 10, 0), (17, 10, 0), (0, 66, 0)]
    if k:
        spots = [(-36, -46, 0), (0, -46, 0), (34, -46, -8), (-26, 14, 24), (34, 26, -40), (-4, 72, 62)]
    return [(0 if i % 2 else 1, s) for i, (x, y, t) in enumerate(spots) for _, s in _all([(0, one)], turn=t, dx=x, dy=y)] + [(1, [[-70, -74], [70, -74]]), (2, _ring((-86, 10)[k], (30, 44)[k], 12, 7))]


def _bull(k: int = 0) -> list:
    """A pantomime bull: four feet that don't match, and a ring in its nose."""
    k %= 2
    out = [(0, [[-34, 34], [-44, 4], [-26, -40], [-14, -58], [14, -58], [26, -40], [44, 4], [34, 34], [-34, 34]]), (0, _ring(0, -44, 21, 9, 13)), (2, _arc(0, -58, 11, 13, 170, 370, 6)), *[(1, _ring(s * 18, 6, 6, 6)) for s in (-1, 1)], *[(1, [[s * 8, -44], [s * 11, -44]]) for s in (-1, 1)]]
    for s in (-1, 1):
        out += [(1, [[s * 30, 34], [s * 62, 40], [s * 78, 66 + 8 * k], [s * 70, 82], [s * 52, 60], [s * 22, 52], [s * 18, 34]]), (0, [[s * 40, 18], [s * 72, 14 - 10 * k], [s * 62, -4], [s * 44, 2]])]
    return out + [(2, _ray(s * 40, -62, 90 - s * 110, 0, 22)) for s in (-1, 1)] + [(2, _ray(s * 32, -72, 90 - s * 130, 0, 20)) for s in (-1, 1)]


def _springs(k: int = 0) -> list:
    """A tin that said nuts: three spring snakes out of it."""
    h = (0.7, 1.0)[k % 2]
    out = [(0, [[-24, -92], [-24, -40], [24, -40], [24, -92], [-24, -92]]), (1, _ring(0, -40, 24, 8, 7)), (1, [[-24, -66], [24, -66]])]
    for d, L, role in ((122, 130, 2), (90, 134, 0), (58, 130, 2)):
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        pts = [[(t * L * c + (10 if i % 2 else -10) * s) * h, -40 + (t * L * s - (10 if i % 2 else -10) * c) * h] for i, t in enumerate(j / 8 for j in range(9))]
        hx, hy = pts[-1]
        out += [(role, pts), (role, _ring(hx + 9 * c, hy + 9 * s, 10, 6)), (1, _ray(hx + 9 * c, hy + 9 * s, d, 10, 22))]
    return out


def _piggy(k: int = 0) -> list:
    """A piggy bank, and a coin on its way in."""
    k %= 2
    return [(0, _arc(-6, -10, 62, 44, 20, 340, 14)), (0, [[52, 6], [72, 8], [74, -20], [52, -26]]), (0, [[22, 30], [30, 52], [44, 24]]), (1, _ring(36, 8, 4, 4)), (1, [[62, -4], [63, -10]]), (1, [[68, -4], [69, -10]]), *[(0, [[x - 8, -48], [x - 8, -74], [x + 8, -74], [x + 8, -50]]) for x in (-38, 24)],
            (0, [[-68, -4], [-82, 6], [-76, 16], [-90, 20]]), (2, _ring(-10, (74, 50)[k], 17, 9)), (2, [[-10, (82, 58)[k]], [-10, (66, 42)[k]]]), (1, [[-24, 32], [6, 32]])]


def _booth(k: int = 0) -> list:
    """The ticket booth, notes going in, tickets coming out."""
    k %= 2
    return [(0, [[-58, -92], [-58, 34], [58, 34], [58, -92], [-58, -92]]), (1, [[-70, 34], [-54, 70], [54, 70], [70, 34], [56, 24], [42, 34], [28, 24], [14, 34], [0, 24], [-14, 34], [-28, 24], [-42, 34], [-56, 24], [-70, 34]]), (0, _arc(0, -28, 30, 44, 180, 0, 7)), (0, [[-46, -28], [46, -28]]),
            (1, [[-26, 34], [-20, 70]]), (1, [[26, 34], [20, 70]]), (2, _ring(0, -10, 10, 7)), (2, _all([(0, _rect(18, 10))], turn=(20, 4)[k], dx=(84, 66)[k], dy=(-14, -28)[k])[0][1]), (2, _all([(0, _rect(16, 8))], turn=(-6, -20)[k], dx=(-62, -80)[k], dy=(-32, -46)[k])[0][1]), (1, [[-44, -60], [44, -60]])]


def _padlock(k: int = 0) -> list:
    """The escape: a padlock and chain; then it is off."""
    k %= 2
    out = [(0, _rect(36, 28, 0, -30)), (0, [[-22, -2], [-22, 24], *_arc(0, 24, 22, 24, 180, 0, 6)[1:], *([[22, -2]] if not k else [[22, 16]])] if not k else [[-22, -2], [-22, 40], *_arc(0, 40, 22, 24, 180, 0, 6)[1:], [22, 22]]), (1, _ring(0, -24, 7, 6)), (1, [[0, -31], [0, -44]])]
    for s in (-1, 1):
        out += [(2, _all([(0, _ring(0, 0, 15, 7, 8))], turn=s * (28, -40)[k] + (90 if i % 2 else 0), dx=s * (48 + 20 * i), dy=((8, 26, 44)[i] if not k else (-20, -46, -72)[i]))[0][1]) for i in range(3)]
    return out + (_rays(1, 0, 40, (60, 90, 120), 32, 50) if k else [])


def _trapeze(k: int = 0) -> list:
    """The bar: Buster on the trapeze, one side and then the other."""
    t = (26, -26)[k % 2]
    return _all([(1, [[-34, 130], [-34, 22]]), (1, [[34, 130], [34, 22]]), (1, [[-46, 22], [46, 22]]), *_buster(0, -62, 0.92, 0, "hang")], turn=t, scale=0.78, dy=-8, dx=-t * 1.1) + [(2, [[-90, 96], [90, 96]]), (2, _arc(0, 96, 168, 176, 270 - t - 9, 270 - t + 9, 3))]


def _trousers(k: int = 0) -> list:
    """A clown's trousers: spots, braces, room for two."""
    b = (0, 10)[k % 2]
    return [(0, [[-46, 34], [-66 - b, -84], [-14 - b, -84], [0, -10], [14 + b, -84], [66 + b, -84], [46, 34], [-46, 34]]), (0, [[-48, 22], [48, 22]]), (1, [[-32, 34], [-22, 92], [-8, 92]]), (1, [[32, 34], [22, 92], [8, 92]]), *[(2, _ring(x, y, 9, 6)) for x, y in ((-30, 0), (28, 2), (-42 - b / 2, -40), (42 + b / 2, -38), (-36 - b, -70), (38 + b, -68), (0, 10))],
            (1, _ring(-32, 28, 4, 4)), (1, _ring(32, 28, 4, 4))]


def _dodgem(k: int = 0) -> list:
    """A dodgem car, Buster at the wheel, sparks off the pole."""
    k %= 2
    x = (-8, 8)[k]
    return [(0, [[-70 + x, -30], [-62 + x, 0], [-30 + x, 4], [-22 + x, -12], [18 + x, -12], [30 + x, 2], [66 + x, -4], [76 + x, -30], [-70 + x, -30]]), (1, [[-80 + x, -30], [-84 + x, -52], [88 + x, -52], [84 + x, -30], [-80 + x, -30]]), (0, _ring(-2 + x, 32, 17, 8)), (1, [[8 + x, 34], [15 + x, 30]]), (0, [[-2 + x, 14], [-4 + x, -12]]), (0, [[-2 + x, 8], [22 + x, 8]]), (1, [[16 + x, -4], [28 + x, 18]]),
            (1, [[-52 + x, 2], [-52 + x, 84]]), (2, [[-100, 86], [100, 86]]), *_rays(2, -52 + x, 86, (200, 235, 270, 305, 340), 6, 24 + 6 * k), (2, [[-94 + x, -4], [-80 + x, -4]]), (2, [[-98 + x, -16], [-82 + x, -16]])]


def _diver(k: int = 0) -> list:
    """The high dive: into a very small tub; then the splash."""
    k %= 2
    tub = [(1, [[14, -48], [22, -92], [78, -92], [86, -48]]), (1, _ring(50, -48, 36, 9, 8)), (0, [[-76, -92], [-76, 84]]), (0, [[-56, -92], [-56, 84]]), *[(0, [[-76, y], [-56, y]]) for y in (-60, -20, 20, 60)], (0, [[-84, 84], [-26, 84]])]
    if k:
        return tub + [(2, _arc(50 + s * 24, -44, 24, h, *((180, 20) if s < 0 else (0, 160)), 5)) for s, h in ((-1, 56), (1, 56))] + [(2, _arc(50 + s * 16, -44, 14, 84, *((180, 30) if s < 0 else (0, 150)), 4)) for s in (-1, 1)] + [(0, [[44, -44], [40, -14]]), (0, [[56, -44], [60, -16]])]
    return tub + _buster(28, 34, 0.7, 196, "fly") + [(2, _arc(-20, 40, 50, 50, 100, 40, 4))]


def _jack(k: int = 0) -> list:
    """A parcel, not yet open; then Jack is out of it on his spring."""
    k %= 2
    box = [(0, _rect(44, 32, 0, -60)), (1, [[0, -92], [0, -28]]), (1, [[-44, -60], [44, -60]])]
    if not k:
        return box + [(0, [[-50, -28], [-50, -12], [50, -12], [50, -28], [-50, -28]]), (2, [[0, -12], [-28, 16], [-34, -4], [0, -12], [28, 16], [34, -4], [0, -12]]), *_rays(2, 0, 4, (60, 90, 120), 34, 58)]
    spring = [[(18 if i % 2 else -18), -28 + 9 * i] for i in range(8)]
    return box + [(0, [[-44, -28], [-86, -6]]), (2, spring), (0, _ring(0, 56, 23, 9)), (1, _ring(0, 55, 5, 5)), (1, _arc(0, 52, 14, 12, 205, 335, 4)), (2, [[-24, 74], [24, 74]]), (2, [[-15, 74], [-15, 94], [15, 94], [15, 74]]), (0, [[-16, 38], [-46, 48]]), (0, [[16, 38], [46, 48]]), (1, [[-10, 62], [-7, 62]]), (1, [[7, 62], [10, 62]])]


def _scarves(k: int = 0) -> list:
    """Knotted scarves, more and more of them, out of one sleeve."""
    n = (4, 6)[k % 2]
    out = [(0, [[-100, -30], [-62, -34], [-54, -72], [-100, -84]]), (1, [[-62, -34], [-50, -36], [-43, -70], [-54, -72]])]
    x, y = -46, -52
    for i in range(n):
        a = (78, -8, 72, -14, 66, 0)[i]
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        L = 40
        out.append(((1, 2, 0)[i % 3], [[x, y], [x + L * .5 * c - 19 * s, y + L * .5 * s + 19 * c], [x + L * c, y + L * s], [x + L * .5 * c + 19 * s, y + L * .5 * s - 19 * c], [x, y]]))
        x, y = x + L * c, y + L * s
    return out + _rays(2, x, y, (20, 80, 320), 8, 24)


def _cards(k: int = 0) -> list:
    """A deck: a fan of five cards; then wider, one of them turned up."""
    k %= 2
    spread = (15, 21)[k]
    out = []
    for i in range(5):
        t = (2 - i) * spread
        out += _all([(0, _rect(23, 36, 0, 70))], turn=t, dy=-56, scale=1.02)
        pip = [(1, [[0, 54], [-11, 70], [0, 86], [11, 70], [0, 54]])] if i % 2 == 0 else [(2, [[0, 54], [-13, 72], [-6, 82], [0, 76], [6, 82], [13, 72], [0, 54]])]
        out += _all(pip, turn=t, dy=-56 + (8 if k and i == 2 else 0), scale=1.02)
    return out


def _hoop_cat(k: int = 0) -> list:
    """A lion coming through a burning hoop, paws first."""
    k %= 2
    mane = [[(40 if i % 2 else 29) * math.cos(math.radians(22.5 * i)), 14 + (40 if i % 2 else 29) * math.sin(math.radians(22.5 * i))] for i in range(17)]
    hoop = [[(72 + (22 if (i + k) % 2 else 2)) * math.cos(math.radians(18 * i)), (72 + (22 if (i + k) % 2 else 2)) * math.sin(math.radians(18 * i))] for i in range(21)]
    return [(2, hoop), (1, mane), (0, _ring(0, 14, 23, 9)), *[(0, [[s * 11, 20], [s * 6, 20]]) for s in (-1, 1)], (1, [[-5, 11], [5, 11], [0, 5], [-5, 11]]), (0, [[-9, 1], [0, 4], [9, 1]]), *[(0, [[s * 18, -22], [s * 34, -56 - 8 * k], [s * 20, -62 - 8 * k], [s * 8, -26]]) for s in (-1, 1)]]


def _loaves(k: int = 0) -> list:
    """Buster with a stack of loaves; it leans."""
    t = (4, -8)[k % 2]
    out = _buster(0, -44, 0.95, 0, "bow")[:5]
    for i in range(4):
        out += _all([(1, [[-34, -7], [-36, 2], [-26, 10], [26, 10], [36, 2], [34, -7], [-34, -7]]), *[(2, [[a, 10], [a - 5, 2]]) for a in (-14, 4, 20)]], turn=t * i * 0.6, dx=-t * i * i * 0.6, dy=28 + 20 * i, scale=0.95)
    return out


def _owl(k: int = 0) -> list:
    """An owl with a book, and a flat cap with a tassel."""
    k %= 2
    return [(0, [[-40, 40], [-46, -10], [-34, -56], [34, -56], [46, -10], [40, 40]]), (1, _ring(-19, 22, 17, 8)), (1, _ring(19, 22, 17, 8)), *[(1, [[s * 19 - 6, 22 - 6 * k], [s * 19 + 6, 22 - 6 * k]]) for s in (-1, 1)], (2, [[-6, 12], [0, 0], [6, 12]]), (0, [[-62, 52], [0, 68], [62, 52], [0, 38], [-62, 52]]), (2, [[0, 54], [48, 46], [50, 22]]),
            (2, [[0, -44], [-30, -34], [-66, -42], [-66, -82], [-30, -74], [0, -84], [30, -74], [66, -82], [66, -42], [30, -34], [0, -44]]), (2, [[0, -44], [0, -84]]), *[(1, [[s * 14, -56], [s * 48, -60]]) for s in (-1, 1)]]


def _burger(k: int = 0) -> list:
    """The burger stand's best; and a bite out of it."""
    k %= 2
    out = [(0, _arc(0, 14, 74, 54, 180, 0, 10)), (0, [[-74, 14], [74, 14]]), (2, [[-80, 2], [-54, -8], [-28, 4], [0, -8], [28, 4], [54, -8], [80, 2]]), (1, [[-74, -14], [-74, -30], [74, -30], [74, -14], [-74, -14]]), (0, [[-72, -40], [-64, -64], [64, -64], [72, -40], [-72, -40]])]
    return out + [(1, _ray(x, y, 30, -5, 5)) for x, y in ((-36, 38), (-8, 50), (20, 38), (42, 44), (-14, 28))] + ([(2, _ray(x, 78, 90, 0, 16)) for x in (-24, 0, 24)] if k else [(2, [[0, 68], [0, 96], [24, 89], [0, 82]])])


def _trumpet(k: int = 0) -> list:
    """A fanfare: a long trumpet with a banner."""
    k %= 2
    out = [(0, [[-88, 34], [34, 34], [66, 60], [66, 4], [34, 26], [-88, 26]]), (0, [[-88, 40], [-88, 20]]), (0, _ring(66, 32, 8, 7, 28)), (1, [[-56, 26], [-56, -52], [-32, -36], [-8, -52], [-8, 26]]), (2, _tent(-32, -10, 0.2)[0][1])]
    return out + _rays(2, 74, 32, ((-30, 0, 30) if k else (-18, 18)), 10, 26) + [(1, [[x, 34], [x, 48], [x + 8, 48], [x + 8, 34]]) for x in (-76, 6)]


def _alarm(k: int = 0) -> list:
    """An alarm clock, going off."""
    k %= 2
    return [(0, _ring(0, -8, 52, 14)), *[(1, _arc(s * 34, 48, 21, 19, *((-20, 170) if s > 0 else (10, 200)), 6) + [_arc(s * 34, 48, 21, 19, *((-20, 170) if s > 0 else (10, 200)), 6)[0]]) for s in (-1, 1)], (2, [[0, 28], [0, -8], [26, -20]]), *[(0, [[s * 34, -48], [s * 50, -78]]) for s in (-1, 1)], (1, [[0, 46], [(-10, 10)[k], 74]]),
            *[(2, _arc(s * 34, 44, r, r, 55 if s > 0 else 95, 85 if s > 0 else 125, 2)) for s in (-1, 1) for r in ((36, 50) if k else (40,))], *[(1, _ray(0, -8, d, 40, 48)) for d in (0, 90, 180, 270)]]


def _curtain(k: int = 0) -> list:
    """The curtain, coming down; then down."""
    y = (6, -84)[k % 2]
    folds = [(0, [[x, 84], [x - 4, y + 8]]) for x in (-72, -48, -24, 0, 24, 48, 72)]
    hem = [[x, y + (0 if i % 2 else 12)] for i, x in enumerate(range(-96, 97, 24))]
    return [(1, [[-100, 96], [100, 96], [100, 84], [-100, 84], [-100, 96]]), (0, [[-96, 84], *hem, [96, 84]]), *folds, (1, [[p[0], p[1] - 10] for p in hem])] + ([(2, [[-20, -88], [-14, -68], [14, -68], [20, -88]])] if not k % 2 else [])


# --- the type: Roman Duplex, a circus bill's -----------------------------------------------------------------------------------------

def poster(text: str, colors: tuple, width: float, budget: int, x: float = 0, y: float = 0, height: float = 200, font: str = "Roman Duplex", arch: float = 0) -> list[list[int]]:
    """A word as wide as it is told, its letters taking the colours in turn; `arch` lifts the middle, as on a tent's fascia."""
    glyphs = m.glyph_strokes(text, font, height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            placed = [[[(p[0] - mid) * k + x, p[1] + y + arch * (1 - ((p[0] - mid) * k / width) ** 2)] for p in s] for s in g]
            out += art.to_points(placed, art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _boom(colors: tuple, y: float = 0) -> list[list[int]]:
    """BOOM! in the same type, its Os cannonballs, so that they stay round however few points there are."""
    out = []
    for i, (ch, x) in enumerate((("B", -262), ("O", -112), ("O", 40), ("M", 196), ("!", 312))):
        color = colors[i % len(colors)]
        if ch == "O":
            out += _lines([_ring(x, y, 68, 12, 108), _ring(x, y, 48, 10, 86)], color)
        else:
            out += poster(ch, (color,), {"B": 58, "M": 68, "!": 9}[ch], {"B": 30, "M": 24, "!": 10}[ch], x, y, 216)
    return out


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def the_name(k: int, room: int) -> tuple[str, list[list[int]], dict, str]:
    """The name in lights, a word at a time, hung up another way each time: (word, points, motion, how)."""
    k %= 8
    if k == 0:          # the bill, pasted up
        return "BUSTER", poster("BUSTER", ("red",), 306, room - 10, height=230) + _lines([[[-334, 200], [334, 200]], [[-334, -200], [334, -200]]], "white"), {11: 110}, "between two rules, as on the bill"
    if k == 1:
        return "CANNON", poster("CANNON", ("white",), 306, room - 10, height=230) + _lines([[[-334, 200], [334, 200]], [[-334, -200], [334, -200]]], "red"), {11: 110}, "between two rules, as on the bill"
    if k == 2:          # over the tent's door
        roof = [[[-334, -120], [0, 40], [334, -120]], [[-334, -190], [-222, -260], [-111, -190], [0, -260], [111, -190], [222, -260], [334, -190]]]
        return "BUSTER", poster("BUSTER", ("white", "red"), 300, room - 12, y=120, height=170, arch=70) + _lines(roof, "blue"), {11: 120}, "arched over the tent"
    if k == 3:          # on a pennant
        flag = [[[-334, 250], [-334, -250]], [[-334, 170], [334, 120], [270, 0], [334, -120], [-334, -170]]]
        return "CANNON", poster("CANNON", ("red", "white"), 262, room - 9, x=-28, height=170) + _lines(flag, "blue"), {11: 130}, "on a pennant"
    if k == 4:          # in the smoke
        burst = [[[x0, y0], [x1, y1]] for x0, y0, x1, y1 in ((-250, 190, -320, 290), (-90, 200, -110, 320), (90, 200, 110, 320), (250, 190, 320, 290), (-250, -190, -320, -290), (-90, -200, -110, -320), (90, -200, 110, -320), (250, -190, 320, -290))]
        return "BOOM!", _boom(("red",)) + _lines(burst, "yellow"), {11: 130}, "the shot itself, in gold sparks"
    if k == 5:          # between two sheets of light, in the haze
        return "BUSTER", poster("BUSTER", ("white",), 300, room - 5, height=190) + m.sheets((-230, 230), "blue"), {11: 115}, "between two sheets of light"
    if k == 6:
        return "CANNON", poster("CANNON", ("white",), 300, room - 5, height=190) + m.posts((-334, 334), "red"), {11: 115}, "between two posts of light"
    return "BOOM!", _boom(SIX) + _lines([_ray(0, 0, d, 260, 330) for d in (60, 90, 120, 240, 270, 300)], "yellow"), {11: 130}, "the shot itself, in every colour"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

HITS = (0, .75, 1, 1.75, 2.5, 3, 3.5, 4, 5, 5.5, 6.5, 7, 7.75, 8, 9, 9.75, 10.5, 11, 11.5, 12, 13, 13.5, 14.5, 15)     # beats into the four-bar round
PULSE = (0, 1, 1.75, 2.5, 3, 3.5)             # one bar, where the kick is soft
BELLS = (0, 1, 2, 6, 11, 12, 14)              # beats into the bells' four bars
SNARES = (1, 3)                               # in every bar


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    marks = [*onsets, beats]
    edges = [round(10 * b * BEAT) for b in marks]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def part(n: float, beat: float, beats: float) -> tuple:
    """The drum hits from bar n + beat on, in beats from there: the full kit's round of four bars, the claps, or the soft kick."""
    if 56 <= n < 64 or 96 <= n < 104:
        loop, span = (0, 1, 2, 3), 4
    elif 64 <= n < 71 or 104 <= n < 111:
        loop, span = PULSE, 4
    else:
        loop, span = HITS, 16
    start = (n * 4 + beat) % span
    hits = sorted({round((h - start) % span + turn * span, 3) for h in loop for turn in range(3) if (h - start) % span + turn * span < beats - 0.05})
    return tuple(hits) if hits and hits[0] < 0.05 else (0, *hits)


def groove(kick, snare, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every hit but the snares, `snare(i)` on beats 1 and 3."""
    hits = part(n, beat, beats)
    specs = [snare(i) if any(abs((h + beat) % 4 - c) < 0.05 for c in SNARES) else kick(i) for i, h in enumerate(hits)]
    return struck(hits, specs, beats)


def drum_roll(a, b, k):
    """Two sticks on a side drum: flat sheets, up and down."""
    return (lambda i: m.spec((m.RAILS, m.LINE, m.SIDES)[(i + k) % 3], color=a, vmove=(246, 238)[i % 2], rotate=(64, 58, 32, 38)[i % 4])), lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=205)


def big_top(a, b, k):
    """The tent's stripes, swinging round the pole."""
    return (lambda i: m.spec((m.FAN5, m.VEE, m.WEDGES)[(i + k) % 3], color=(a, b)[i % 2], rotate=(236, 170)[i % 2], hmove=(0, 224)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=244)


def trapezes(a, b, k):
    """One long bar of light, swung from side to side."""
    return (lambda i: m.spec((m.LINE, m.DIAG, m.VLINE)[(i + k) % 3], color=a, rotate=(44, 20, 54, 10)[i % 4], hmove=(244, 236)[i % 2], zoom=190)), lambda i: m.spec(m.X, color=b, rotate=246, hmove=220)


def hoops(a, b, k):
    """Hoops, thrown up and caught, a size a hit."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], size=(0, 120, 50, 160)[i % 4], hmove=(238, 0)[i % 2], vmove=(0, 238)[i % 2], rotate=222)), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248)


def carousel(a, b, k):
    """The merry-go-round: arms and blades, round and round."""
    return (lambda i: m.spec(*((m.SWIRL, "arcs"), (m.BLADES, "lines"), (m.SPIRAL, "arcs"), (m.TREFOIL, "lines"))[(i + k) % 4], color=a, rotate=(249, 172)[i % 2], hmove=(0, 218)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=205)


def bunting(a, b, k):
    """Strings of flags, pulled across the ring."""
    return (lambda i: m.spec((m.ZIGZAG, m.TRIANGLE, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(248, 240)[i % 2], rotate=(64, 0, 40)[i % 3], vmove=(0, 218)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=246)


def confetti(a, b, k):
    """Paper in the air: shards and diamonds, tumbling."""
    return (lambda i: m.spec((m.SHARDS, m.DIAMOND, m.STAR4, m.BOX)[(i + k) % 4], color=(a, b)[i % 2], rotate=(247, 168)[i % 2], hflip=(0, 205)[i % 2], hmove=(222, 0)[i % 2], size=(0, 60, 20)[i % 3])), lambda i: m.spec(m.STAR12, color=b, rotate=250, zoom=210)


def springboard(a, b, k):
    """The trampoline: a net pulled down, let go."""
    return (lambda i: m.spec((m.X, m.HOURGLASS, m.CROSS)[(i + k) % 3], color=a, vmove=(248, 240)[i % 2], size=(0, 70, 30)[i % 3], rotate=(64, 48)[i % 2], wave=(0, 170)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=248, wave=180, rotate=64)


def stilt_walk(a, b, k):
    """Long legs, going past."""
    return (lambda i: m.spec((m.SIDES, m.BARS, m.VLINE)[(i + k) % 3], color=(a, b)[i % 3 == 1], hmove=(248, 240)[i % 2], rotate=(64, 56, 60, 52)[i % 4])), lambda i: m.spec(m.WEDGES, color=b, rotate=244, zoom=200)


def spotlights(a, b, k):
    """Two follow spots that have lost him."""
    return (lambda i: m.spec((m.VEE, m.Y3, m.X)[(i + k) % 3], color=a, hmove=(238, 228)[i % 2], rotate=(64, 50, 60, 44)[i % 4], vflip=(0, 200)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=242, zoom=190)


def plates(a, b, k):
    """Plates, spinning on their sticks."""
    return (lambda i: m.spec((m.IRIS, m.FOUR_RINGS, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 2], rotate=(250, 236)[i % 2], vmove=(220, 0)[i % 2], hmove=(0, 230)[i % 2])), lambda i: m.spec(m.STAR7, color=b, rotate=249, zoom=205)


LISTS = {f.__name__: f for f in (drum_roll, big_top, trapezes, hoops, carousel, bunting, confetti, springboard, stilt_walk, spotlights, plates)}


def blast(k: int, a: int, b: int, c: int) -> tuple[str, list[tuple]]:
    """The shot, on the word that ends the line: five steps, another shape for each of the tries."""
    k %= 8
    A, L = "arcs", "lines"
    seq = (("rings going out", ((m.STAR12, L, 0), (m.RING, A, 190), (m.RING, A, 110), (m.RING, A, 40), (m.RING, A, 0))),
           ("a star, thrown open", ((m.RING, A, 0), (m.STAR8, L, 160), (m.STAR12, L, 80), (m.STAR12, L, 0), (m.WEDGES, L, 0))),
           ("splinters", ((m.WEDGES, L, 0), (m.SHARDS, L, 90), (m.SHARDS, L, 0), (m.STAR4, L, 40), (m.STAR12, L, 0))),
           ("smoke rings", ((m.STAR8, L, 0), (m.WAVY_RING, A, 170), (m.DASH_RING, A, 90), (m.WAVY_RING, A, 30), (m.SAW_RING, A, 0))),
           ("a rosette", ((m.STAR12, L, 0), (m.PETALS, A, 120), (m.BLOOM, A, 60), (m.FLOWER, A, 0), (m.SUN, A, 0))),
           ("a saw of light", ((m.SUN, A, 0), (m.SAW_RING, A, 150), (m.SAW_RING, A, 60), (m.SUN, A, 0), (m.STAR12, L, 0))),
           ("blades", ((m.CROSS, L, 0), (m.BLADES, L, 80), (m.TREFOIL, L, 0), (m.WEDGES, L, 40), (m.STAR8, L, 0))),
           ("everything at once", ((m.STAR12, L, 0), (m.SUN, A, 60), (m.WEDGES, L, 0), (m.SAW_RING, A, 0), (m.SHARDS, L, 0))))[k]
    return seq[0], [m.spec(p, g, color=(a, b, c, b, a)[i], size=size, rotate=(250, 226, 246, 250, 242)[i], zoom=(0, 205, 210, 0, 215)[i], hmove=(0, 0, 0, 228, 0)[i], vmove=222 if i == 2 and size >= 80 else 0) for i, (p, g, size) in enumerate(seq[1])]


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    if frame == "ropes":            # the tent's: from the top of the pole to the corners
        return points + m.segs([((0, 335), (s * 335, -335 + 260)) for s in (-1, 1)], color)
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

    def act(self, n: float, beat: float, draw, k: int, colors: tuple, line: int | None = None, motion_: dict | None = None, frame: str = "", size: float = 300, what: str | None = None):
        """A picture on its line; if WORDS allows a word from that line, it stands under the picture when the page is there."""
        what = what or (draw.__doc__ or "").split(":")[0].split(";")[0].strip().rstrip(".")
        motion_ = dict(motion_ or {11: 130})
        how = {"each": True} if self.rainbow else {}
        said = self.said(line)
        look = f"act:{draw.__name__[1:]}"
        if said:
            top = icons.render(draw(k), colors, size * 0.66, 0, 100, **how)
            low = poster(said, (colors[1],), min(300, 62 * len(said)), 200, 0, -230, 130, "Futural")
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 120}, line, look, said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.render(draw(k), colors, size, **how), frame, colors[1]), motion_, line, look)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at - GAP:+.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2.5, k: int = 0, what: str | None = None):
        """One of LISTS, on the drums."""
        kick, snare = LISTS[name](a, b, k)
        scenes = groove(kick, snare, n, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def bang(self, n: float, k: int, a: int, b: int, c: int, beat: float = ROOM):
        """THE SHOT: the blast on the word that ends the title line."""
        how, specs = blast(k, a, b, c)
        scenes = struck((0, .25, .6, 1, 1.5), specs, 2.25)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, f"THE SHOT: {how}", f"blast:{k}")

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

    def air(self, n: float, beat: float, name: str, beams: list, colors: tuple, motion_: dict, what: str, line: int | None = None):
        """A few long beams of this show's own, for the air."""
        points = [p for i, b in enumerate(beams) for p in m.segs([b], colors[i % len(colors)])]
        self.pic(n, beat, f"Haze: {what}", points, motion_, line, f"haze:own:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def name(self, n: float, beat: float, k: int, line: int | None = None):
        """The name in lights."""
        word, points, motion_, how = the_name(k, min(128, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE NAME, {how}", points, motion_, line, f"name:{k}", word)

    def flag(self, n: float, beat: float, line: int):
        """The oldest joke in the ring: the cannon goes off, and a flag comes out with the noise written on it."""
        points = icons.render(_misfire(), ("white", "red", "red"), 300)
        b = 3 * (_mouth(-52, -46, 0.86, 34)[1] + 73)
        points += poster("BANG", ("white",), 118, 60, 3 * 47, b, 96, "Futural")
        self.pic(n, beat, "Bang, says the flag", points, {11: 120}, line, "act:misfire", "BANG")

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2.5):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drum part."""
        scenes = struck(part(n, 0, beats)[:len(specs)], specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, B, GR, AU = m.WHITE, m.RED, m.BLUE, m.GREEN, m.GOLD


def _bells(s: Score) -> None:
    """Bars 0-7, haze: a lamp for each bell; then the big top goes up, two ropes at a time."""
    s.dark(-1.2, "dark")
    lamps = [m.spec(m.LINE, color=W, rotate=52, hmove=170), m.spec(m.VLINE, color=R, rotate=60, hmove=190), m.spec(m.VEE, color=W, rotate=64, hmove=180), m.spec(m.X, color=B, rotate=150, zoom=160)]
    s.play(0, 0, struck((0, 1, 2, 6), lamps, 11), "Haze: a lamp comes on for each bell", "haze:own:lamps")
    top = lambda xs: [((0, 335), (x, -300)) for x in xs]                     # noqa: E731
    s.air(2, 3, "two ropes", top((-320, 320)), ("white",), {8: 145}, "the big top: a pole's height, two ropes")
    s.air(3, 2, "four ropes", top((-330, -150, 150, 330)), ("white", "red", "red", "white"), {8: 150}, "four ropes")
    s.haze(4, 2, "breathing_cone", ("red", "white"), "the canvas filling with air", k=0)
    s.air(5, 2, "eight ropes", top((-332, -238, -142, -48, 48, 142, 238, 332)), ("red", "white"), {8: 158}, "eight ropes, striped")
    s.haze(6, 3, "triangle_corridor", ("white", "blue"), "looking up into the roof")
    s.haze(7, 2, "sunburst_breathe", ("white", "red"), "all the lamps at once")


def _bill(s: Score) -> None:
    """Bars 8-15: the click joins. The bill is posted, the cannon wheeled in, the fuse lit; dark in the hole."""
    s.play(8, 1, G.fit([m.spec((m.RAILS, m.SIDES)[i % 2], color=(W, R)[i % 2], rotate=(64, 58)[i % 2], vmove=(236, 0)[i % 2], hmove=(0, 236)[i % 2]) for i in range(4)], 4), "The click: a sheet of light for each", "list:clicks")
    points = poster(MAKER, ("white",), 306, 116, 0, 0, 200) + _lines([[[-334, 180], [334, 180]], [[-334, -180], [334, -180]]], "red")
    s.pic(9, 1, f"Credit: tonight, {MAKER}", points, {11: 110}, None, "credit", MAKER)
    s.name(10, 3, 0)
    s.name(11, 3, 1)
    s.act(12, 3, _stage, 1, ("red", "white", "blue"), None, {11: 120}, what="The curtain, and the man himself")
    s.act(13, 2.8, _loaded, 0, FIRE, None, {11: 115}, what="He is in the cannon, the fuse is lit")
    s.rise(14, 1.65, 3.9, lambda i: m.spec((m.STAR4, m.STAR8, m.STAR12)[min(2, i // 2)], color=(AU, W)[i % 2], size=(150, 120, 90, 60, 30, 0, 0)[min(6, i)], rotate=(64 - 7 * i) % 65, hmove=(222, 0)[i % 2]), "RISER: the fuse burning down")


def _first(s: Score) -> None:
    """Bars 16-31: the first two tries. Red and white, a little gold."""
    s.drop(16, [m.spec(m.STAR12, color=R, rotate=246), m.spec(m.RING, "arcs", color=W, size=70, rotate=214), m.spec(m.WEDGES, color=R, rotate=240, zoom=205), m.spec(m.SUN, "arcs", color=W, rotate=248), m.spec(m.STAR8, color=B, rotate=244)], "DROP: the show begins")
    s.act(16, 2.7, _soda, 0, RWB, 0, {8: 200}, "posts")
    s.act(17, 1.8, _stands, 0, WRB, 1, {8: 198})
    s.act(18, 1.2, _stage, 0, ("red", "white", "blue"), 2, {8: 198}, "corners")
    s.act(19, 0.6, _loaded, 0, FIRE, 3, {11: 205}, "corners", what="Buster in the barrel, the fuse lit")
    s.bang(19, 0, R, W, R)
    s.flag(20, ROOM, 4)
    s.beams(21, 1.6, "carousel", W, R, 1.5, 0)
    s.bang(21, 1, W, R, B)
    s.act(22, 1.8, _soot, 0, WRB, 6, {8: 198}, "corners", what="Smoke, and Buster sitting in it")
    s.act(23, 0.6, _loaded, 1, FIRE, 7, {11: 205}, "posts", what="He gets back in")
    s.bang(23, 2, W, R, W)
    s.act(24, 1.8, _soda, 1, ("white", "red", "blue"), 8, {8: 200}, "corners")
    s.act(25, 1.0, _stands, 1, RWB, 9, {8: 198}, "posts", what="The audience, arms up")
    s.beams(25, 3.6, "hoops", W, R, 2.6, 0)
    s.act(26, 2.2, _juggler, 0, WRB, 10, {8: 198}, "corners")
    s.act(27, 0.6, _loaded, 1, FIRE, 11, {11: 205}, what="Second try: aimed a little higher")
    s.bang(27, 3, R, W, B)
    s.act(28, 2.1, _away, 0, WRB, 12, {8: 198}, "corners")
    s.logo(29, 0.6, "knot_viewfinder", ("white", "red"), {8: 196})
    s.bang(29, 0, W, R, B)
    s.act(30, 1.9, _landed, 0, WBR, 14, {8: 198}, "corners", what="The net has him")
    s.beams(31, 0.5, "springboard", W, B, 2.6, 0)
    s.act(31, ROOM, _landed, 1, WBR, 15, {8: 198}, "corners", what="And throws him back up")


def _verse_one(s: Score) -> None:
    """Bars 32-55: blue and white, a touch of red. A thing for every line, the drum part between the pairs."""
    s.act(32, 1.4, _grove, 0, ("white", "red", "blue"), 16, {11: 140}, what="The tent, pitched in a grove")
    s.act(33, 1.3, _boot, 1, WRB, 17, {11: 150})
    s.beams(34, 0, "big_top", B, W, 2.5, 0)
    s.act(34, 2.7, _shoes, 0, BWR, 18, {8: 180}, "corners")
    s.act(35, 1.6, _mask, 0, ("blue", "white", "red"), 19, {8: 172})
    s.beams(36, 0.1, "bunting", W, B, 2.5, 0)
    s.act(36, 2.8, _pyramid, 1, ("white", "blue", "red"), 20, {8: 168})
    s.act(37, 1.7, _tandem, 0, WRB, 21, {8: 180})
    s.beams(38, 0.2, "stilt_walk", B, W, 2.5, 0)
    s.act(38, 2.9, _megaphone, 1, ("white", "blue", "red"), 22, {8: 180}, "corners")
    s.act(39, 1.7, _organ, 0, BWR, 23, {8: 180})
    s.beams(40, 0.2, "plates", W, B, 2.5, 0)
    s.act(40, 2.9, _teeth, 0, WBR, 24, {8: 180})
    s.act(41, 1.7, _chest, 0, ("blue", "white", "red"), 25, {8: 172}, "corners")
    s.beams(42, 0.2, "trapezes", W, R, 2.5, 0)
    s.act(42, 2.8, _banana, 1, ("white", "blue", "red"), 26, {11: 185})
    s.act(43, 1.6, _tears, 0, ("white", "red", "blue"), 27, {8: 180})
    s.beams(44, 0.1, "drum_roll", B, W, 2.5, 0)
    s.act(44, 2.8, _tightrope, 0, ("white", "red", "blue"), 28, {11: 195})
    s.act(45, 1.7, _gramophone, 1, ("blue", "white", "red"), 29, {11: 175}, "corners")
    s.beams(46, 0.2, "spotlights", W, B, 2.5, 0)
    s.act(46, 2.9, _strongman, 1, WRB, 30, {8: 175})
    s.act(47, 1.7, _elephant, 0, ("blue", "red", "white"), 31, {11: 145})
    s.act(48, 0.6, _elephant, 1, ("blue", "red", "white"), 31, {11: 175}, what="Its trunk goes up")
    s.act(48, 3.4, _stilts, 0, ("white", "blue", "red"), 32, {8: 180})
    s.beams(49, 1.9, "springboard", B, W, 2.5, 0)
    s.act(50, 0.5, _drum, 1, ("blue", "white", "red"), 33, {8: 175}, "corners", what="The big drum has a hole in it")
    s.act(50, 3.4, _band, 0, ("white", "blue", "red"), 34, {8: 180})
    s.beams(51, 1.9, "confetti", W, B, 2.5, 0)
    s.act(52, 0.6, _striker, 1, ("white", "red", "blue"), 35, {11: 165}, what="Try your strength: the bell rings")
    s.act(52, 3.5, _stage_door, 1, ("blue", "white", "red"), 36, {11: 150})
    s.beams(53, 2, "hoops", B, R, 2.2, 1)
    s.act(54, 0.6, _clown_car, 0, ("blue", "white", "red"), 37, {8: 180})
    s.act(54, 3.4, _caravan, 0, ("white", "red", "blue"), 38, {11: 150})
    s.act(55, 3.2, _hat, 1, ("white", "white", "red"), 39, {11: 135}, what="A rabbit out of a hat, and another, and another")


def _name_in_lights(s: Score) -> None:
    """Bars 56-63: only claps. The name in circus type, a beam or a sheet on every clap between."""
    s.beams(56, 2, "drum_roll", W, R, 4, 1, "Claps: a sheet of light for each")
    s.act(57, 0, _stage_door, 0, ("red", "white", "blue"), 40, {11: 160}, what="Round the back again: the flap, the star, the lantern")
    s.beams(57, 2.6, "trapezes", W, R, 4, 1)
    s.name(59, 0.95, 2, 43)
    s.name(60, 0.95, 3, 44)
    s.beams(60, 3.6, "big_top", W, R, 3, 1)
    s.name(61, ROOM, 4, 45)
    s.beams(62, 1.7, "bunting", R, W, 3, 1)
    s.act(63, 0.6, _juggler, 1, WRB, 47, {11: 185}, "corners", what="Buster keeps his hand in: cannonballs")
    s.bang(63, 4, W, R, B)


def _third(s: Score) -> None:
    """Bars 64-71: a soft kick. Horses; then the ring of fire and the paper drum. In the hole the fuse goes out."""
    s.builtin(64.0625)
    s.beams(66, 0, "carousel", W, R, 4, 1)
    s.act(67, 0.6, _loaded, 1, FIRE, 51, {11: 170}, "posts", what="Third try")
    s.bang(67, 5, AU, R, W)
    s.act(68, 2.0, _fire_ring, 1, FIRE, 52, {8: 188}, what="Through the ring of fire")
    s.act(69, 0.5, _paper_drum, 0, ("red", "white", "blue"), 53, {11: 185}, what="The paper drum, a harlequin diamond on it")
    s.act(69, ROOM, _paper_drum, 1, WRB, 53, {11: 200}, what="Through that too")
    s.beams(70, 1.7, "hoops", R, W, 2.1, 1)
    s.act(71, 0.0, _loaded, 0, FIRE, 55, {11: 140}, what="One more: the fuse burns, and goes out")


def _verse_two(s: Score) -> None:
    """Bars 72-95: the drums come in late. Red and white; one green room; gold where it burns."""
    s.drop(72, [m.spec(m.SUN, "arcs", color=R, rotate=246), m.spec(m.CROSS, color=W, rotate=242), m.spec(m.STAR12, color=R, rotate=248), m.spec(m.SAW_RING, "arcs", color=W, rotate=244, zoom=205), m.spec(m.X, color=R, rotate=250)], "DROP: the bass is back, on its own")
    s.act(72, 2.7, _mirror, 0, ("green", "white", "green"), 56, {8: 176}, what="A mirror with bulbs round it, in a green room")
    s.act(73, 1.6, _parrot, 0, ("green", "white", "white"), 57, {8: 188}, what="A green parrot on a hoop")
    s.act(74, 0.5, _seal, 0, WRB, 58, {11: 195})
    s.beams(74, 3, "springboard", R, W, 2.5, 1)
    s.act(75, 1.7, _squirt, 1, RWB, 59, {8: 192}, "corners", what="The flower in his buttonhole squirts")
    s.act(76, 0.8, _bottles, 1, ("white", "red", "blue"), 60, {8: 192}, what="Six milk bottles, one ball")
    s.haze(76, 3.3, "scanning_wall", ("red", "white"), "a wall of light going past", 60)
    s.act(77, 2.0, _bull, 0, ("white", "white", "red"), 61, {8: 192}, "corners", what="A pantomime bull")
    s.act(78, 1.0, _springs, 1, ("white", "red", "blue"), 62, {8: 192}, what="Spring snakes out of a tin")
    s.beams(78, 3.5, "stilt_walk", R, W, 2.2, 1)
    s.act(79, 2.0, _piggy, 0, ("red", "white", "white"), 63, {8: 190}, "corners")
    s.act(80, 1.0, _booth, 1, ("white", "red", "blue"), 64, {8: 190})
    s.beams(80, 3.5, "trapezes", R, W, 2.2, 2)
    s.act(81, 2.0, _padlock, 1, ("blue", "white", "red"), 65, {11: 160}, "corners", what="The escape: the padlock is off")
    s.act(82, 1.0, _trapeze, 0, ("white", "red", "blue"), 66, {11: 200}, what="Buster on the bar of a trapeze")
    s.beams(82, 3.5, "confetti", R, W, 2.2, 1)
    s.act(83, 2.0, _trousers, 0, ("red", "white", "white"), 67, {8: 190}, "corners")
    s.act(84, 1.0, _dodgem, 1, ("red", "white", "yellow"), 68, {11: 185})
    s.beams(84, 3.5, "bunting", R, W, 2.2, 2)
    s.act(85, 2.1, _diver, 0, ("white", "red", "blue"), 69, {8: 192}, what="The high dive, into a very small tub")
    s.act(86, 0.9, _diver, 1, ("white", "red", "blue"), 70, {8: 192}, what="Splash")
    s.act(86, 3.8, _jack, 1, ("red", "white", "blue"), 70, {8: 192}, what="A parcel, and Jack out of it")
    s.act(87, 2.7, _scarves, 1, ("red", "white", "blue"), 71, {11: 200}, what="Scarves out of a sleeve, and more scarves")
    s.beams(88, 1.2, "spotlights", W, R, 2.2, 1)
    s.act(88, 3.9, _cards, 1, ("white", "red", "blue"), 72, {8: 172}, what="A deck of cards, fanned")
    s.act(89, 2.8, _hoop_cat, 1, ("white", "red", "yellow"), 73, {8: 192}, what="A lion through a burning hoop")
    s.beams(90, 1.3, "drum_roll", R, W, 2.2, 1)
    s.act(91, 0.0, _loaves, 0, ("white", "red", "blue"), 74, {8: 192}, what="A stack of loaves, leaning")
    s.act(91, 2.9, _owl, 0, ("white", "red", "blue"), 75, {8: 190}, what="An owl with a book")
    s.beams(92, 1.4, "big_top", R, W, 2.2, 2)
    s.act(93, 0.0, _burger, 1, ("white", "red", "red"), 76, {8: 175}, "corners")
    s.act(93, 2.7, _trumpet, 1, ("red", "white", "white"), 77, {11: 185}, what="A fanfare")
    s.act(94, 1.6, _alarm, 1, ("white", "red", "red"), 78, {8: 192}, "corners", what="An alarm clock, going off")
    s.act(95, 0.4, _curtain, 0, ("red", "white", "blue"), 79, {11: 150}, what="The curtain comes down")
    s.act(95, 3.0, _curtain, 1, ("red", "white", "blue"), 79, {11: 120}, what="And is down")


def _in_the_air(s: Score) -> None:
    """Bars 96-103, haze over claps: the flying act with nobody drawn in it, only its ropes and nets; the name twice."""
    s.beams(96, 1.5, "trapezes", B, W, 4, 0, "Haze: a bar of light, swung on the claps")
    s.haze(97, 0.2, "ladder_climb", ("white", "blue"), "the ladder up", 80)
    s.air(97, 2.4, "two trapezes", [((-200, 335), (-60, -120)), ((-110, 335), (30, -120)), ((-60, -120), (30, -120)), ((200, 335), (330, -40)), ((290, 335), (335, 60))], ("blue", "blue", "white", "blue", "white"), {8: 172}, "two trapezes, one coming, one going", 81)
    s.haze(98, 1.2, "fan_swing", ("blue", "white"), "a fan of ropes, opening and shutting", 82)
    s.name(99, 0.95, 5, 83)
    s.air(100, 0.4, "the net", [((-335, -80 - 60 * i), (335, -200 + 60 * i)) for i in range(3)] + [((-300 + 200 * i, -40), (-300 + 200 * i, -260)) for i in range(4)], ("white", "white", "white", "blue"), {11: 200}, "the net, shaking", 84)
    s.name(101, 0.95, 6, 85)
    s.haze(101, 3.4, "double_helix", ("white", "blue"), "two ropes winding round each other", 85)
    s.haze(102, 2, "corkscrew", ("blue", "white"), "a corkscrew, all the way down", 86)
    s.beams(103, 0.7, "spotlights", W, B, 3.3, 2, "Haze: two spots looking for him")


def _fourth(s: Score) -> None:
    """Bars 104-111: a soft kick. The big cat; then over the tent. In the hole, the longest fuse."""
    s.builtin(104)
    s.beams(106, 0, "hoops", R, W, 4, 2)
    s.act(107, 0.6, _loaded, 2, FIRE, 91, {11: 175}, "corners", what="Fourth try: more powder")
    s.bang(107, 6, R, W, B)
    s.act(108, 2.1, _over_tent, 0, ("white", "red", "blue"), 92, {8: 188}, what="Out through the roof of the tent")
    s.logo(109, 0.6, "knot_hexagon", ("white", "blue"), {8: 185})
    s.act(109, ROOM, _over_tent, 1, ("white", "red", "blue"), 93, {8: 188}, what="And still going")
    s.act(110, 1.6, _tickets, 0, ("red", "white", "blue"), 94, {8: 188}, "corners", what="Everybody wants a ticket")
    s.act(111, 0.0, _loaded, 2, FIRE, 95, {11: 140}, what="Everything is in the barrel this time")


def _over_the_moon(s: Score) -> None:
    """Bars 112-119: the peak and the only rainbow."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(112, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[1], rotate=236), m.spec(m.WEDGES, color=six[2], rotate=246, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250), m.spec(m.SHARDS, color=six[4], rotate=244)], "DROP: THE SHOT, in every colour")
    s.act(112, 2.8, _away, 1, SIX, 96, {8: 204}, "corners", what="Buster, going up")
    s.beams(113, 1.3, "confetti", W, W, 2, 0)
    s.act(114, 0, _over_moon, 0, SIX, 97, {8: 204}, "posts", what="Over the moon")
    s.beams(114, 2.5, "carousel", W, W, 1.5, 2)
    s.beams(115, 0, "hoops", W, W, 2.5, 0)
    s.name(115, ROOM, 7, 99)
    s.beams(116, 1.6, "plates", W, W, 1.5, 0)
    s.bang(116, 7, W, W, W)
    s.logo(117, 1.7, "knot_rainbow", SIX[:2], {8: 205})
    s.act(118, 1.0, _over_moon, 1, SIX, 102, {8: 204}, "corners", what="And round the back of it")
    s.beams(118, 3.6, "big_top", W, W, 3, 0)
    s.bang(119, 2, W, W, W)


def _home(s: Score) -> None:
    """Bars 120-128: the hole; down on a parachute, on to the net; the last shot, a bow, and who it was."""
    s.rainbow = False
    s.act(120, 1.4, _parachute, 0, WRB, 104, {11: 130}, what="A parachute, and Buster under it")
    s.act(121, 0.1, _parachute, 1, WRB, 104, {11: 130}, what="Swinging the other way")
    s.drop(122, [m.spec(m.STAR12, color=W, rotate=248), m.spec(m.RAILS, color=R, vmove=248), m.spec(m.WEDGES, color=B, rotate=246), m.spec(m.SUN, "arcs", color=W, rotate=248), m.spec(m.FAN5, color=R, rotate=248, zoom=200)], "DROP: red, cream and blue, all of the band")
    s.beams(122, 2, "springboard", R, W, 2.6, 0)
    s.act(123, 0.6, _loaded, 1, FIRE, 107, {11: 205}, "corners", what="Of course he goes again")
    s.bang(123, 1, W, R, B)
    s.haze(124, 0.8, "laser_harp", ("red", "white"), "a fan of beams, end to end of the room", 108)
    s.act(124, ROOM, _away, 1, WRB, 108, {8: 198}, "corners", what="One for the road")
    s.beams(125, 1.6, "confetti", R, B, 1.5, 1)
    s.bang(125, 4, W, R, B)
    s.logo(126, 1.8, "knot_diamond", ("white", "red"), {8: 196})
    s.act(127, 0.6, _takes_bow, 1, WRB, 111, {11: 200}, "posts", what="Buster takes his bow")
    s.bang(127, 7, R, W, B)
    points = poster(MAKER, ("red", "white"), 306, 100, 0, 0, 200) + _lines([[[-334, 180], [334, 180]], [[-334, -180], [334, -180]]], "blue")
    s.pic(128, 2.2, f"Credit: that was {MAKER}", points, {11: 110}, None, "credit", MAKER)
    s.dark(bar(END, 0.4), "dark")


PARTS = (_bells, _bill, _first, _verse_one, _name_in_lights, _third, _verse_two, _in_the_air, _fourth, _over_the_moon, _home)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for write in PARTS:
        write(s)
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
