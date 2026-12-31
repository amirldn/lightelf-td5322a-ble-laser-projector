"""Praise The Lord (Da Shine), A$AP Rocky with Skepta: two cities share one wall, it rains on both, and the shine makes the rainbow.

    .venv/bin/python -m shows.tracks.praise_the_lord             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.praise_the_lord --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.praise_the_lord --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.praise_the_lord --sheet out.png [first bar, last bar]   every frame, drawn from the cues

WHAT WAS MEASURED, on this file (205.813 s decoded; the row says 205.814)
  Tempo    A comb over the snare fits 80.00 BPM; the kick alone fits 89.98, a false one: its pattern is dotted (below). Bars 64-65
           laid over bars 66-67 match sample for sample (r2 0.997, no drift), so a bar is exactly 3.000 s.
  Bar one  The kick and the sub come in together out of the flute at 12.0785 s, bar 4. The snare is on beats 2 and 4 of every bar.
           So bar n starts at 0.0785 + 3 n.
  Kicks    On sixteenths 0, 3, 6, 10 and 13 of every bar. In tenths of a second that is 0.6 0.5 0.8 0.6 0.5, exactly one bar, so a
           list can sit ON the kick drum for ever. Every list here does (`on_kicks`); no other song's lists have this shape.
  Flute    The tune has five notes (F5 G5 C6 D6 E flat 6) and lasts two bars. A strong note falls on beats 1 2 3 4 of the first, and
           on 1, 2, 3 and a quarter, and 4 of the second: TUNE.
  Holes    Sub out in bars 0-3; under beats 2 and 4 of bar 18; from 2.5 beats into bar 39 to the end of it (1.1 s); the last half beat of
           bar 55. Everything stops at 204.07 s, the end of bar 67.
  Voice    The two-bar loop was subtracted from the song, sample by sample, which leaves the voices almost alone; the syllables are the rises
           in what is left. Verse one runs in sixteenths. From bar 18 on the song is one iamb a beat: four stresses a bar, each
           within 0.1 beat of the beat, for every hook and both later verses. So in those sections there is ONE THING A BEAT.
           The .lrc belongs to a longer edit: its times are 19.7 s late, steady to 0.3 s in all six sections.

  bars     what is heard                      what is seen
  0-3      the flute alone                    five pipes; the one that sounds lights up. Then the two skylines, back to back. Dark
  4-19     verse 1, sixteenths                DROP (haze sweep). HARLEM, violet: a phone, a weightlifter, a hoop, a sleeping cat, loudhailers, a
                                              playbook, a fire escape, a rain dance (built-in), a rocket, a guitar, a clock on legs,
                                              barrels, a stone, a chart made of the pipes, a window, a queue round the block; sunglasses. Dark
  20-27    hook 1, twice through              DROP. BOTH, split down the middle, violet left and green right, on a turntable so that they
                                              swap: a train and an eye; the title; a gavel that snaps; a pie; the rain
  28-39    verse 2, one stress a beat         LONDON, green: cards, headphones, four animals in four beats, a trap and a shield, a gem cut,
                                              the word SHINE; the world map (built-in); a lemon, an imp with bad knees, a balloon. Dark
  40-47    hook 2                             DROP. AIR ONLY: the same four lines with no picture at all. A door of light; hands of light; one
                                              beam, two, four, eight; rain, then a downpour. For the haze
  48-55    verse 3, one stress a beat         the cities have swapped colours: trains, a name badge, a chain with the A-Knot on it, a cap
                                              and shades, a stage, a van, a plait, a cab; the title. Dark
  56-63    hook 3                             PEAK (haze sweep), THE ONLY RAINBOW, because it has rained long enough and the shine is out: every
                                              list in six colours, the title, and a rainbow standing with one foot in each city
  64-67    flute and drums, no voice          the pipes again under the credits: A$AP ROCKY, SKEPTA, the sun. Dark as the sound stops

THE MOTIF is the pan flute. Five pipes, one per note of the tune: they play the intro, are the chart that climbs in verse 1, organ pipes
behind the title in hook 1, the level meter in verse 2, six colours at the peak, and hold up the credits.
THE LEAD is the weather. Rain in every hook, heavier each time; the word of the title's bracket in bar 34; both together make the peak.
COLOUR: violet is Harlem, green is London, white is light. Nothing else before PEAK except a lemon's yellow and a heart's red.
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints it five ways, and the last card has a way of its own.
WHO RAPS WHAT is not on the page, which has no names: the violet and green verses follow the slang, not a credit.
KEPT OFF THE WALL: the page's drugs, guns, sex and slurs become cards, oak barrels, a lemon and a heart. No underground roundel and no
subway bullet either, both are trade marks: the two trains are told apart by the shape of their fronts. No size pulse anywhere.
WORDS: the page is optional and read at runtime. WORDS names a few plain words by digest; the times are the same without it.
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

TITLE = "Praise The Lord (Da Shine) (feat. Skepta)"
ARTIST = "A$AP Rocky, Skepta"
AUDIO = "music/praise-the-lord.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "praise-the-lord-lyrics.txt"
DURATION = 205.813

BPM = 80.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0785
END = 68                                      # the bar line on which the sound stops
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.72                               # at least this long in the dark before a drop
G = m.Grid(BPM)
KICKS = (0, 0.75, 1.5, 2.5, 3.25)             # beats of the bar the kick is on
TUNE = ((0, 0, 4), (0, 1, 4), (0, 2, 4), (0, 3, 1), (1, 0, 2), (1, 1, 2), (1, 2.25, 0))      # (bar of two, beat, which of the five pipes); the last note is too close behind to draw

SECTIONS = ((0, "intro: the flute"), (4, "verse 1: Harlem"), (12, "verse 1: rocket to barrels"), (18, "verse 1: on the beat"), (20, "hook 1: both cities"),
            (28, "verse 2: London"), (34, "verse 2: the shine"), (40, "hook 2: air only"), (48, "verse 3: swapped"), (56, "hook 3: RAINBOW"),
            (64, "outro: credits"))
DROPS = (4, 20, 40, 56)
PEAK = 56
_seeded = random.Random("praise-the-lord")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # drops with a haze sweep between the pictures: 4 and 56
BUILTINS = {(10, 2.76): "prog:animation_b:8", (35, 2.4): "prog:animation_a:1"}      # a dancer in a shower of sparks, the world map
LEAD, GUEST = ("A$AP", "ROCKY"), "SKEPTA"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
W, V, N = m.WHITE, m.VIOLET, m.GREEN
HARLEM, LONDON, NIGHT, DAY = ("purple", "white"), ("green", "white"), ("white", "purple"), ("white", "green")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2: air only' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) of each line's first stressed syllable, measured on the song -------------------------------------------

ONSETS = ((3, 3.42), (5, 1.16), (6, 0.79), (7, 1.08), (8, 1.06), (9, 1.07), (10, 1.02), (11, 0.57), (12, 0.53), (13, 0.58), (14, 0.57), (15, 0.55), (16, 0.55),
          (17, 0.54), (18, 0.06), (19, 0.08), *[(n, 0.05) for n in range(20, 64)])
HOOKS = (20, 40, 56)

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {5: (-2, "b3140286ac71"), 11: (-1, "2348f9987442"), 12: (3, "45d227c4b297"), 44: (-1, "82a3537ff0db"), 47: (-1, "c7ff6dcd94d7")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, group in sections for line in group]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text or None, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail or its light -----------------
# One lands on every beat of the later verses, and a beat has room for 34 points, so most of these are drawn in about thirty.

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


PIPES = tuple((-72 + 36 * i, 110 - 22 * i) for i in range(5))        # (x, how far down each pipe reaches): the long one is the low note


def _flute(k: int = 0) -> list:
    """A pan flute, its five pipes hung from one bar. Pipe k sounds: it is a hollow tube of light, with breath over it."""
    k %= 5
    out = [(0, [[-94, 40], [94, 40]])]
    for i, (x, down) in enumerate(PIPES):
        if i == k:
            out += [(1, [[x - 13, 62], [x - 13, 24 - down], [x + 13, 24 - down], [x + 13, 62], [x - 13, 62]]), (1, [[x, 72], [x, 100]])]
        else:
            out.append((0, [[x, 60], [x, 24 - down]]))
    return out


def _harlem(k: int = 0) -> list:
    """Uptown: a stepped tower, a water tank on its legs, a stoop. On the second step the windows are lit."""
    out = [(0, [[-98, -90], [-98, 20], [-84, 20], [-84, 62], [-70, 62], [-70, 96], [-70, 62], [-56, 62], [-56, 20], [-42, 20], [-42, -90]]),
           (0, [[-42, -14], [36, -14], [36, -90]]), (0, [[-24, -14], [-20, 14]]), (0, [[8, -14], [4, 14]]), (0, [[-28, 14], [-28, 50], [-8, 68], [12, 50], [12, 14], [-28, 14]]),
           (0, [[36, 30], [98, 30], [98, -90], [36, -90], [36, 30]]), (1, [[56, -90], [56, -72], [66, -72], [66, -54], [80, -54], [80, -90]])]
    return out + ([(1, [[-78, y], [-62, y]]) for y in (0, -30, -60)] + [(1, [[-22, -44], [16, -44]]), (1, [[52, 4], [82, 4]])] if k % 2 else [])


def _thames(k: int = 0) -> list:
    """The river: a bridge with two towers; on the second step its road is up."""
    out = []
    for s in (-1, 1):
        out.append((0, [[s * 62, -90], [s * 62, 40], [s * 50, 92], [s * 38, 40], [s * 38, -90]]))
        out.append((0, [[s * 100, -30], [s * 62, 34]]))
    road = [(1, [[-100, -30], [-38, -30], [-14, 14]]), (1, [[100, -30], [38, -30], [14, 14]])] if k % 2 else [(1, [[-100, -30], [100, -30]])]
    return out + road + [(0, [[-38, 34], [38, 34]]), (0, [[-38, 20], [38, 20]]), (1, [[-34, -72], [-12, -64], [12, -72], [34, -64]])]


def _train(k: int = 0) -> list:
    """The front of a train: 0 the square one, 1 the round one that fills its tunnel."""
    if k % 2:
        return [(0, _arc(0, 4, 88, 88, -50, 230, 11) + [[56, -64]]), (0, _rect(18, 40, 0, 6)), (1, _rect(16, 22, -44, 22)), (1, _rect(16, 22, 44, 22)),
                (1, _arc(-40, -36, 9, 9, 90, 450, 4)), (1, _arc(40, -36, 9, 9, 90, 450, 4))]
    return [(0, _rect(76, 88)), (0, _rect(20, 50, 0, 2)), (1, _rect(19, 22, -48, 26)), (1, _rect(19, 22, 48, 26)), (1, _arc(-50, -48, 9, 9, 90, 450, 4)), (1, _arc(50, -48, 9, 9, 90, 450, 4)),
            (0, [[-50, 70], [50, 70]])]


def _caller(k: int = 0) -> list:
    """A telephone with a message on it: 0 it arrives, 1 nobody knows whose it is."""
    phone = [(0, [[-52, -96], [-52, 86], [-42, 96], [42, 96], [52, 86], [52, -96], [-52, -96]]), (0, [[-14, -80], [14, -80]])]
    if k % 2:
        return phone + [(1, [[-24, 34], [-18, 58], [0, 66], [20, 56], [22, 34], [0, 12], [0, -10]]), (1, [[0, -30], [0, -38]])]
    return phone + [(1, [[-36, 58], [36, 58], [36, 14], [-6, 14], [-24, -8], [-22, 14], [-36, 14], [-36, 58]]), (1, [[-20, 42], [20, 42]]), (1, [[-20, 28], [8, 28]])]


def _lifter(k: int = 0) -> list:
    """Somebody lifting a barbell: 0 at the shoulders, 1 over their head."""
    y, elbow = ((22, -4), (88, 56))[k % 2]
    out = [(0, _arc(0, 42, 15, 17, 90, 450, 7)), (0, [[-36, -96], [-26, -52], [0, -26], [26, -52], [36, -96]]), (0, [[0, -26], [0, 24]]),
           (0, [[-46, y], [-40, elbow], [0, 14], [40, elbow], [46, y]]), (1, [[-98, y], [98, y]])]
    return out + [(1, [[s * x, y - h], [s * x, y + h]]) for s in (-1, 1) for x, h in ((74, 34), (88, 22))]


def _hoop(k: int = 0) -> list:
    """A playground hoop: 0 the ball on its way, 1 through the net."""
    x, y = ((-62, 48), (34, -34))[k % 2]
    out = [(0, _rect(8, 44, 88, 34)), (0, [[88, -10], [88, -98]]), (1, [[2, 14], [80, 14]]), (0, [[6, 14], [18, -44], [50, -44], [62, 14]]), (0, [[24, 14], [44, -44]]), (0, [[44, 14], [24, -44]]),
           (1, _arc(x, y, 21, 21, 90, 450, 8))]
    return out + ([(1, [[-98, -40], [-88, 4], [-74, 24]])] if k % 2 == 0 else [(1, _ray(34, -60, d, 12, 34)) for d in (-130, -90, -50)])


def _cat(k: int = 0) -> list:
    """A cat asleep on a wall without a care; on the second step the tail has flicked."""
    tail = [[72, -30], [96, 0], [84, 30]] if k % 2 else [[72, -30], [92, -62], [70, -84]]
    return [(0, [[-92, -34], [-94, 0], [-88, 32], [-72, 12], [-50, 12], [-36, 32], [-30, 4], [0, 26], [40, 22], [70, -4], [72, -34]]), (1, [[-100, -36], [100, -36]]), (0, tail),
            (1, [[-80, -8], [-74, -14], [-66, -8]]), (1, [[-54, -8], [-48, -14], [-40, -8]]), (1, [[-14, 56], [8, 56], [-14, 80], [8, 80]])]


def _hailer(k: int = 0) -> list:
    """A loudhailer: 0 a shout, 1 a bigger one."""
    out = [(0, [[-60, 16], [-60, -20], [30, -58], [30, 60], [-60, 16]]), (0, [[-60, 10], [-84, 8], [-84, -14], [-60, -14]]), (0, [[-46, -26], [-36, -72], [-14, -72], [-20, -38]])]
    return out + [(1, _ray(20, 0, d, 34, (64, 82)[k % 2])) for d in ((-32, 0, 32), (-50, -25, 0, 25, 50))[k % 2]]


def _playbook(k: int = 0) -> list:
    """A coach's board: three rings, two crosses, and the run between them."""
    run = [[-52, -40], [-20, 6], [14, -20], [46, 44]]
    out = [(0, _rect(96, 72)), *[(0, _arc(x, y, 11, 11, 90, 450, 6)) for x, y in ((-60, -46), (-66, 36), (-14, 48))]]
    for x, y in ((20, 14), (62, -30)):
        out += [(1, [[x - 9, y - 9], [x + 9, y + 9]]), (1, [[x - 9, y + 9], [x + 9, y - 9]])]
    return out + [(1, run[:3] if k % 2 == 0 else run)] + ([(1, [[24, 38], [47, 46], [48, 22]])] if k % 2 else [])


def _fire_escape(k: int = 0) -> list:
    """The iron stairs on the front of a tenement; on the second step the ladder is down."""
    out = [(0, [[-70, -98], [-70, 98], [76, 98], [76, -98]]), *[(1, [[-54, y], [58, y]]) for y in (56, 6, -44)], (1, [[-44, 6], [44, 56]]), (1, [[44, -44], [-44, 6]]),
           *[(0, _rect(12, 13, x, y)) for x, y in ((-30, 78), (30, 78), (30, 26), (-34, -22))]]
    low = -96 if k % 2 else -66
    return out + [(1, [[-46, -44], [-46, low]]), (1, [[-28, -44], [-28, low]]), *[(1, [[-46, y], [-28, y]]) for y in ((-56,), (-56, -70, -84))[k % 2]]]


def _guitar(k: int = 0) -> list:
    """An electric guitar, held out; on the second step it rings."""
    body = [[-24, -6], [-42, 8], [-60, 30], [-78, 22], [-76, -4], [-92, -24], [-84, -56], [-52, -64], [-34, -48], [-10, -44], [0, -26], [-14, -20], [-10, -4], [-24, -6]]
    out = [(0, body), (0, [[-20, -16], [62, 56]]), (0, [[-12, -26], [70, 46]]), (0, [[62, 56], [74, 86], [98, 66], [70, 46]]), (1, [[-58, -40], [66, 60]]), (1, [[-54, -14], [-34, -34]])]
    return out + ([(1, _ray(-46, -20, d, 66, 92)) for d in (100, 130, 250, 280)] if k % 2 else [])


def _late_clock(k: int = 0) -> list:
    """A clock on legs, running for it: one stride, then the other."""
    legs = (([[-16, -30], [-46, -50], [-72, -34]], [[16, -30], [34, -60], [18, -92], [36, -92]]), ([[-16, -30], [-24, -66], [-56, -84]], [[16, -30], [52, -42], [58, -82], [76, -80]]))[k % 2]
    return [(0, _arc(4, 26, 62, 62, 90, 450, 12)), (1, [[4, 66], [4, 26], [(34, 40)[k % 2], (44, 18)[k % 2]]]), *[(0, leg) for leg in legs], (1, [[-98, 40], [-74, 40]]), (1, [[-92, 12], [-70, 12]])]


def _padlock(k: int = 0) -> list:
    """A padlock: 0 shut, 1 sprung."""
    bow = _arc(0, 20, 34, 52, 180, 0, 7) if k % 2 == 0 else [[-34, 14], [-38, 44], *_arc(4, 50, 34, 40, 160, -10, 5)]
    return [(0, _rect(58, 48, 0, -40)), (0, bow), (1, _arc(0, -32, 12, 12, 90, 450, 6)), (1, [[0, -44], [0, -68]])] + ([(1, _ray(66, 30, d, 8, 30)) for d in (-20, 25, 70)] if k % 2 else [])


def _barrels(k: int = 0) -> list:
    """Two oak barrels, a wisp of steam off the bungs. The coopers' kind."""
    out = []
    for x in (-50, 50):
        out += [(0, [[x - 26, -66], [x - 40, -10], [x - 26, 44], [x + 26, 44], [x + 40, -10], [x + 26, -66], [x - 26, -66]]), (1, [[x - 34, 14], [x + 34, 14]]), (1, [[x - 34, -36], [x + 34, -36]])]
        s = (1, -1)[k % 2]
        out.append((1, [[x, 52], [x + 10 * s, 68], [x - 8 * s, 82], [x + 6 * s, 98]]))
    return out


def _chart(k: int = 0) -> list:
    """The flute's five pipes stood on end as a chart that climbs; on the second step it goes off the top."""
    tall = ((22, 48, 74, 104, 138), (52, 82, 116, 150, 186))[k % 2]
    out = [(0, _rect(13, h / 2, -72 + 36 * i, -92 + h / 2)) for i, h in enumerate(tall)]
    top = [[-72 + 36 * i, min(98, -80 + h)] for i, h in enumerate(tall)]
    return out + [(1, top), (1, [[50, 92], [76, 98], [82, 70]] if k % 2 else [[54, 52], [73, 60], [78, 40]])]


def _sash(k: int = 0) -> list:
    """A sash window: 0 shut, 1 thrown up, the curtains blowing in."""
    out = [(0, _rect(66, 90)), (0, [[-84, -92], [84, -92]])]
    if k % 2:
        return out + [(0, _rect(56, 22, 0, 60)), (1, [[-60, 34], [-34, 0], [-52, -34], [-26, -72]]), (1, [[60, 34], [36, 4], [50, -30], [30, -72]]), *[(1, [[-12 + 12 * i, 20 - 8 * i], [-12 + 12 * i, -40]]) for i in (0, 2)]]
    return out + [(0, [[-66, 0], [66, 0]]), (1, [[0, 90], [0, -90]])]


def _queue(k: int = 0) -> list:
    """A queue going round the corner of a block; on the second step it has moved up."""
    out = [(0, [[-14, 92], [-14, -40], [-98, -8], [-98, 74]]), (0, [[-14, -40], [98, -4], [98, 78]]), (0, [[-98, 74], [-14, 92], [98, 78]]), (0, _rect(12, 14, -56, 40)), (0, _rect(14, 14, 40, 44))]
    d = (0, 14)[k % 2]
    for i in range(6):
        x = -88 + 34 * i + d
        y = -52 - 0.38 * (x + 98) if x < -14 else -84 + 0.3 * (x + 14)
        out += [(1, [[x, y - 14], [x, y + 8]]), (1, _arc(x, y + 17, 6, 6, 90, 450, 4))]
    return out


def _chimney(k: int = 0) -> list:
    """A chimney pot: 0 smoking, 1 it has stopped, and a star is out."""
    out = [(0, [[-98, -92], [-30, -40], [-30, 4], [-38, 4], [-38, 18], [38, 18], [38, 4], [30, 4], [30, -40], [98, -92]]), (0, [[-16, 18], [-16, 36], [16, 36], [16, 18]])]
    return out + ([(1, _ray(48, 70, d, 4, 24)) for d in (0, 72, 144, 216, 288)] if k % 2 else [(1, [[0, 42], [-18, 56], [6, 70], [-14, 84], [12, 98]]), (1, [[14, 46], [30, 62], [16, 78], [36, 94]])])


def _shades(k: int = 0) -> list:
    """Sunglasses: 0 plain, 1 a glint runs across them."""
    out = []
    for s in (-1, 1):
        out.append((0, [[s * 12, 26], [s * 92, 30], [s * 86, -20], [s * 58, -38], [s * 26, -28], [s * 12, 26]]))
        out.append((0, [[s * 92, 30], [s * 100, 14]]))
    out.append((0, [[-12, 20], [12, 20]]))
    return out + ([(1, [[-70, -14], [-40, 18]]), (1, [[34, -14], [64, 18]]), *[(1, _ray(76, 56, d, 6, 26)) for d in (45, 135, 225, 315)]] if k % 2 else [(1, [[-60, -8], [-44, 10]]), (1, [[44, -8], [60, 10]])])


def _flares(k: int = 0) -> list:
    """Velvet flares: 0 hanging, 1 swinging, 2 with a chain on the hip."""
    s = (0, 14, -10)[k % 3]
    out = [(0, [[-38, 92], [-44, 40], [-40 + s, -20], [-76 + s, -92], [-14 + s, -92], [0, 34], [14 + s, -92], [76 + s, -92], [40 + s, -20], [44, 40], [38, 92], [-38, 92]]), (0, [[-40, 76], [40, 76]])]
    return out + ([(1, [[32, 76], [62, 40], [66, 8], [54, -12], [42, 8]])] if k % 3 == 2 else [(1, [[-26 + s, -30], [-44 + s, -84]]), (1, [[26 + s, -30], [44 + s, -84]])])


def _explorer(k: int = 0) -> list:
    """Four verbs in four beats: 0 a pencil drawing, 1 a telescope, 2 arrows pushing outwards, 3 a flag on a peak."""
    k %= 4
    if k == 0:
        return [(0, [[-30, -56], [-46, -88], [-14, -72], [66, 58], [46, 76], [-30, -56], [-14, -72]]), (0, [[36, 60], [56, 42]]), (1, [[-46, -88], [-92, -80], [-86, -40], [-98, 0], [-60, 24]])]
    if k == 1:
        return [(0, [[-78, -30], [-10, 4], [-22, 30], [-90, -4], [-78, -30]]), (0, [[-12, 0], [46, 26], [32, 58], [-26, 32]]), (0, [[-34, 0], [-60, -92]]), (0, [[-34, 0], [0, -92]]),
                *[(1, _ray(46, 46, d, 16, 52)) for d in (10, 46)]]
    if k == 2:
        return [(0, _rect(20, 20)), *[(1, _all([(0, [[30, 0], [94, 0]]), (0, [[70, 20], [96, 0], [70, -20]])], turn=d)[j][1]) for d in (45, 135, 225, 315) for j in (0, 1)]]
    return [(0, [[-98, -80], [-30, 6], [-12, -14], [12, 20], [98, -80]]), (0, [[12, 20], [12, 96]]), (1, [[12, 96], [66, 78], [12, 60]])]


def _gavel(k: int = 0) -> list:
    """A judge's gavel: 0 coming down, 1 snapped clean in two."""
    head = [(0, _all([(0, _rect(24, 38))], turn=35, dx=-24, dy=34)[0][1]), (0, [[-60, 22], [-28, 0]])]
    block = [(1, _rect(48, 10, -36, -72))]
    if k % 2:
        return head + block + [(0, [[-2, 18], [22, 4], [18, -4], [32, -6]]), (0, _all([(0, [[-10, 10], [2, 2], [-2, -8], [44, -40]])], dx=48, dy=-20, turn=-25)[0][1]),
                               *[(1, _ray(36, 8, d, 10, 34)) for d in (20, 60, 100)]]
    return head + block + [(0, [[-2, 18], [88, -46]]), (0, [[-8, 8], [82, -56], [88, -46]]), *[(1, _ray(-36, -58, d, 6, 24)) for d in (160, 20)]]


def _pie(k: int = 0) -> list:
    """A pie: 0 one slice lifted out, 1 half of it gone, 2 one thin slice left."""
    k %= 3
    a, b = ((60, 360), (110, 290), (150, 190))[k]
    edge = _arc(0, 0, 84, 84, a, b, (12, 8, 3)[k])
    out = [(0, [[0, 0], *edge, [0, 0]])]
    if k == 0:
        return out + [(1, [[24, 14], *_arc(24, 14, 78, 78, 0, 60, 4), [24, 14]]), (1, [[-40, 30], [-24, 44]]), (1, [[-44, -20], [-28, -34]])]
    return out + [(1, _arc(0, 0, 98, 98, 90, 450, 14))]


def _brolly(k: int = 0) -> list:
    """An umbrella: 0 up in the drizzle, 1 blown inside out in the downpour, 2 rolled."""
    k %= 3
    if k == 2:
        return [(0, [[0, 96], [0, 80], [-18, 56], [-6, -50], [6, -50], [18, 56], [0, 80]]), (0, [[0, -50], [0, -84], [12, -96], [24, -84]]), (1, [[-14, 40], [14, 20]])]
    if k == 1:
        return [(0, [[-92, 74], [-60, 20], [0, -6], [60, 20], [92, 74], [52, 56], [28, 84], [0, 58], [-28, 84], [-52, 56], [-92, 74]]), (0, [[0, 58], [0, -80], [14, -92], [26, -80]]),
                *[(1, [[x, y], [x - 12, y - 30]]) for x, y in ((-70, -6), (-36, -30), (44, -20), (80, 0))]]
    return [(0, [[-88, 6], *_arc(0, 6, 88, 76, 160, 20, 6), [88, 6], [58, 18], [30, 4], [0, 18], [-30, 4], [-58, 18], [-88, 6]]), (0, [[0, 18], [0, -76], [14, -90], [28, -76]]), *[(1, [[x, -20], [x - 6, -40]]) for x in (-60, 60)]]


CLOUD = [[-70, 10], [-92, 28], [-80, 56], [-52, 58], [-38, 86], [2, 92], [26, 70], [58, 76], [84, 50], [84, 22], [62, 10], [-70, 10]]


def _raincloud(k: int = 0) -> list:
    """A cloud: 0 a few drops, 1 a downpour, 2 the sun coming out behind it."""
    k %= 3
    if k == 2:
        return [(0, CLOUD), *[(1, _ray(36, 44, d, 56, 78)) for d in (-20, 10, 40, 70, 100)]]
    return [(0, CLOUD), *[(1, [[x, y], [x - d, y - h]]) for x, y, d, h in (((-46, -12, 4, 20), (-2, -34, 4, 20), (40, -12, 4, 20)), tuple((-58 + 24 * i, -6 - 8 * (i % 2), 22, 80) for i in range(6)))[k]]]


def _cards(k: int = 0) -> list:
    """Playing cards: 0 three in a fan, 1 one of them flying loose."""
    card = [(0, _rect(28, 42)), (1, [[0, 18], [14, 0], [0, -18], [-14, 0], [0, 18]])]
    if k % 2:
        return _all(card, scale=1.5, turn=24, dx=22, dy=14) + [(1, [[-98, -30 + 24 * i], [-52 - 8 * i, -20 + 26 * i]]) for i in (0, 1, 2)]
    return _all([card[0]], scale=1.2, turn=26, dx=-46, dy=-8) + _all(card, scale=1.2, dy=18) + _all([card[0]], scale=1.2, turn=-26, dx=46, dy=-8)


def _cans(k: int = 0) -> list:
    """Headphones: 0 quiet, 1 sound coming off both sides."""
    out = [(0, _arc(0, 4, 72, 84, 180, 0, 9)), (0, _arc(0, 4, 58, 68, 180, 0, 7))]
    for s in (-1, 1):
        out.append((1, _rect(16, 32, s * 66, -28)))
        if k % 2:
            out.append((1, _arc(s * 78, -28, 18, 26, -50 if s > 0 else 230, 50 if s > 0 else 130, 3)))
    return out


def _creature(k: int = 0) -> list:
    """Four animals in four beats: 0 a snake, 1 a rat, 2 a cat, 3 a dog."""
    k %= 4
    if k == 0:
        return [(0, [[-96, -70], [-70, -40], [-40, -46], [-26, -72], [4, -84], [34, -66], [30, -34], [0, -14], [-26, 6], [-22, 36], [10, 50], [40, 40], [70, 56], [88, 44], [78, 26], [48, 22], [14, 28]]), (1, [[88, 42], [98, 46]]), (1, [[88, 42], [98, 34]]), (1, [[64, 42], [68, 42]])]
    if k == 1:
        return [(0, [[96, -40], [66, -10], [52, 14], [44, 36], [28, 34], [24, 12], [-10, 30], [-50, 20], [-66, -10], [-62, -44], [70, -44], [96, -40]]), (0, [[-64, -30], [-88, -42], [-98, -14], [-84, 14]]), (1, [[62, -16], [66, -16]]), (1, [[84, -34], [98, -20]]), (1, [[84, -38], [100, -48]]),
                (0, [[-40, -44], [-34, -60]]), (0, [[40, -44], [46, -60]])]
    if k == 2:
        return [(0, [[-70, 10], [-66, 92], [-30, 60], [30, 60], [66, 92], [70, 10], [40, -44], [0, -58], [-40, -44], [-70, 10]]), *[(1, [[s * 20, 14], [s * 34, 24], [s * 46, 14], [s * 34, 4], [s * 20, 14]]) for s in (-1, 1)],
                (1, [[-8, -14], [8, -14], [0, -24], [-8, -14]]), *[(1, [[s * 44, -18], [s * 98, -10 - 14 * j]]) for s in (-1, 1) for j in (0, 1)]]
    return [(0, [[-36, 72], [-74, 62], [-88, -10], [-62, -26], [-48, 20], [-40, -44], [-22, -72], [22, -72], [40, -44], [48, 20], [62, -26], [88, -10], [74, 62], [36, 72], [-36, 72]]), (1, _arc(0, -20, 14, 10, 90, 450, 5)),
            (1, [[-24, 24], [-20, 24]]), (1, [[20, 24], [24, 24]]), (1, [[-14, -48], [-12, -92], [12, -92], [14, -48]])]


def _dice(k: int = 0) -> list:
    """A pair of dice; on the second step they have rolled on."""
    t = (14, -22)[k % 2]
    one = lambda dots: [(0, _rect(38, 38)), *[(1, _rect(4, 4, x, y)) for x, y in dots]]
    return _all(one(((-18, 18), (0, 0), (18, -18))), turn=t, dx=-48, dy=20) + _all(one(((0, 0),)), turn=-t, dx=48, dy=-26)


def _mousetrap(k: int = 0) -> list:
    """A mousetrap with its cheese: 0 set, 1 sprung."""
    out = [(0, [[-96, -40], [-60, -10], [96, -10], [60, -40], [-96, -40]]), (1, [[24, -20], [58, -20], [58, 10], [24, -20]])]
    bow = [[-50, -26], [-86, 26], [-54, 48], [-14, -20]] if k % 2 == 0 else [[-10, -26], [44, 30], [76, 34], [16, -18]]
    return out + [(0, bow)] + ([(1, _ray(50, 40, d, 14, 48)) for d in (30, 60, 90, 120, 150)] if k % 2 else [(0, [[-14, -20], [24, -20]])])


HEART = [[0, -40], [-38, 0], [-36, 28], [-18, 36], [0, 18], [18, 36], [36, 28], [38, 0], [0, -40]]


def _shield(k: int = 0) -> list:
    """A shield: 0 with two chevrons on it, 1 a heart behind it, safe."""
    out = [(0, [[-76, 72], [0, 94], [76, 72], [72, -8], [44, -64], [0, -96], [-44, -64], [-72, -8], [-76, 72]])]
    return out + ([(1, HEART)] if k % 2 else [(1, [[-54, 4 + d], [0, 44 + d], [54, 4 + d]]) for d in (0, -40)])


def _turn_back(k: int = 0) -> list:
    """An arrow that goes, and comes back; on the second step it comes back the other way round."""
    out = [(0, [[62, -84], [62, 24], *_arc(8, 24, 54, 56, 0, 180, 7), [-46, -30]]), (1, [[-82, -4], [-46, -46], [-10, -4]])]
    return out if k % 2 == 0 else [(r, [[-x, -y] for x, y in s]) for r, s in out]


def _stone(k: int = 0) -> list:
    """A stone: 0 rough, 1 cut and catching the light."""
    if k % 2 == 0:
        return [(0, [[-70, -20], [-52, 40], [-10, 66], [44, 48], [72, 6], [48, -46], [-4, -62], [-50, -54], [-70, -20]]), (1, [[-52, 40], [-14, 8], [44, 48]]), (1, [[-14, 8], [-4, -62]])]
    return [(0, [[-86, 24], [-50, 66], [50, 66], [86, 24], [0, -84], [-86, 24], [86, 24]]), (1, [[-32, 24], [0, 66], [32, 24], [0, -84], [-32, 24]]), *[(1, _ray(0, 0, d, 92, 100)) for d in (48, 132)]]


def _compasses(k: int = 0) -> list:
    """A draughtsman's pair of compasses, a quarter and then all of its circle drawn."""
    return [(0, [[-34, -60], [-4, 84], [34, -46]]), (0, _arc(-3, 90, 8, 8, 90, 450, 5)), (0, [[-20, 6], [17, 6]]), (1, _arc(-34, -60, 62, 30, 20, (150, 380)[k % 2], (5, 12)[k % 2]))]


def _lemon(k: int = 0) -> list:
    """A lemon: 0 whole, 1 squeezed till it runs."""
    if k % 2 == 0:
        return [(0, [[-94, 0], [-70, 14], [-40, 46], [0, 58], [40, 46], [70, 14], [94, 0], [70, -14], [40, -46], [0, -58], [-40, -46], [-70, -14], [-94, 0]]), (1, [[-30, 26], [6, 38]]), (1, [[-46, 6], [-40, 14]])]
    return [(0, [[-90, 34], [-52, 44], [-20, 30], [20, 30], [52, 44], [90, 34], [56, 0], [18, 10], [-18, 10], [-56, 0], [-90, 34]]), *[(1, [[x, y], [x - 8, y - 18], [x, y - 26], [x + 8, y - 18], [x, y]]) for x, y in ((-30, -8), (4, -34), (34, -6), (-10, -72))],
            (1, [[-60, 70], [-46, 54]]), (1, [[60, 70], [46, 54]])]


def _imp(k: int = 0) -> list:
    """A little imp whose knees have gone: together, then apart."""
    kx = (6, 44)[k % 2]
    return [(0, _arc(0, 48, 26, 24, 110, 430, 8)), (0, [[-20, 64], [-34, 94], [-8, 72]]), (0, [[20, 64], [34, 94], [8, 72]]), (0, [[0, 24], [0, -24]]), (0, [[-34, -92], [-kx, -56], [0, -24], [kx, -56], [34, -92]]), (0, [[-44, -8], [0, 10], [44, -8]]),
            (1, [[62, -88], [62, 20]]), (1, [[46, 44], [46, 20], [78, 20], [78, 44]]), (1, [[-kx - 16, -44], [-kx - 28, -56], [-kx - 16, -68]]), (1, [[kx + 12, -44], [kx + 20, -56], [kx + 12, -68]])]


def _popped(k: int = 0) -> list:
    """A balloon: 0 on its string, 1 gone, a burst and the string falling."""
    if k % 2 == 0:
        return [(0, _arc(0, 36, 48, 58, 270, 630, 12)), (0, [[-8, -30], [0, -22], [8, -30], [-8, -30]]), (1, [[0, -30], [10, -52], [-8, -74], [4, -98]]), (1, [[-24, 54], [-12, 72]])]
    return [(0, _ray(0, 36, 45 * i + 10, 26, (62, 44)[i % 2])) for i in range(8)] + [(1, [[-10, -30], [16, -46], [-14, -64], [12, -84]])]


def _badge(k: int = 0) -> list:
    """A name badge on its lanyard with nothing on it but a question; on the second step it has been filled in, illegibly."""
    out = [(0, _rect(62, 62, 0, -34)), (0, [[-62, 4], [62, 4]]), (0, [[-44, 98], [0, 46], [44, 98]]), (0, [[0, 46], [0, 28]])]
    if k % 2:
        return out + [(1, [[-46, -52], [-36, -28], [-26, -62], [-14, -30], [-4, -58], [10, -34], [20, -60], [46, -44]])]
    return out + [(1, [[-20, -24], [-12, -10], [8, -8], [20, -20], [0, -42], [0, -58]]), (1, [[0, -70], [0, -78]])]


def _cap(k: int = 0) -> list:
    """Somebody known by a flat cap and nothing else; on the second step, by the shades too."""
    out = [(0, [[-80, 16], [-72, 54], [-30, 82], [30, 80], [66, 56], [72, 26], [98, 10], [70, 8], [-80, 16]]), (0, [[-62, 14], [-58, -44], [-26, -88], [22, -88], [54, -50], [58, 8]]), (1, [[-6, 82], [0, 92]])]
    return out + ([(1, [[-50, -8], [-8, -8], [-14, -34], [-42, -34], [-50, -8]]), (1, [[8, -8], [50, -8], [44, -34], [16, -34], [8, -8]]), (1, [[-8, -14], [8, -14]])] if k % 2 else [(1, [[-20, -60], [16, -60]])])


def _mic(k: int = 0) -> list:
    """A microphone tipped up: 0 waiting, 1 a voice going through it."""
    one = [(0, _arc(0, 56, 30, 34, -60, 240, 9)), (0, [[-26, 34], [26, 34], [22, 16], [-22, 16], [-26, 34]]), (0, [[-16, 16], [-10, -92], [10, -92], [16, 16]]), (1, [[-28, 62], [28, 62]]), (1, [[0, 88], [0, 34]])]
    return _all(one, turn=-28, dx=-10) + ([(1, _arc(38, 60, r, r, -20, 80, 4)) for r in (38, 56)] if k % 2 else [])


def _stage(k: int = 0) -> list:
    """A stage from the floor: lamps on a truss, somebody at the front, the crowd's heads; on the second step their arms are up."""
    out = [(0, [[-98, -34], [98, -34]]), (0, [[-90, -34], [-90, 86], [90, 86], [90, -34]]), *[(1, [[x, 86], [x * 0.2 - 22, -34]]) for x in (-54, 54)], *[(1, [[x, 86], [x * 0.2 + 22, -34]]) for x in (-54, 54)],
           (0, [[-10, -34], [0, -6], [10, -34]]), (0, [[0, -6], [0, 18]]), (0, _arc(0, 28, 9, 10, 90, 450, 6))]
    heads = [(1, _arc(x, -80, 14, 16, 180, 0, 4)) for x in (-76, -38, 0, 38, 76)]
    return out + heads + ([(1, [[x, -66], [x + 6, -44]]) for x in (-57, -19, 19, 57)] if k % 2 else [])


def _van(k: int = 0) -> list:
    """A white van, its wheels a little further on at the second step."""
    d = (0, 8)[k % 2]
    return [(0, [[-96, -44], [-96, 52], [30, 52], [66, 14], [96, 4], [98, -44], [-96, -44]]), (1, [[36, 40], [36, 10], [62, 10]]), (0, [[18, 52], [18, -44]]), (1, _arc(-56 + d, -48, 20, 20, 90, 450, 7)), (1, _arc(62 + d, -48, 20, 20, 90, 450, 7))]


def _plait(k: int = 0) -> list:
    """A long plait with a bead at its end, swinging one way and then the other."""
    s = (1, -1)[k % 2]
    mid = [(s * 6 * i * (i / 6), 88 - 24 * i) for i in range(7)]
    left = [[x + (18 if i % 2 else -18), y] for i, (x, y) in enumerate(mid)]
    right = [[x - (18 if i % 2 else -18), y] for i, (x, y) in enumerate(mid)]
    x, y = mid[-1]
    return [(0, left), (0, right), (1, _arc(x, y - 16, 14, 14, 90, 450, 6)), (0, [[-34, 98], [34, 98]])]


def _mates(k: int = 0) -> list:
    """Two mates, arms round each other; on the second step the other arms go up."""
    out = []
    for s in (-1, 1):
        out += [(0, _arc(s * 34, 56, 17, 19, 90, 450, 7)), (0, [[s * 34, 36], [s * 34, -24]]), (0, [[s * 54, -92], [s * 34, -24], [s * 16, -92]]), (1, [[s * 34, 24], [s * 74, (-14, 74)[k % 2]]])]
    return out + [(1, [[-34, 24], [0, 14], [34, 24]])]


def _old_flame(k: int = 0) -> list:
    """A heart: 0 whole, 1 crossed out."""
    big = [[2.2 * x, 2.2 * y + 4] for x, y in HEART]
    return [(0, big)] + ([(1, [[-92, 84], [92, -84]]), (1, [[-92, -84], [92, 84]])] if k % 2 else [(1, [[-50, 28], [-34, 54]])])


def _shoe(k: int = 0) -> list:
    """A boot stepping down onto the kerb; on the second step it lands."""
    y = (22, -8)[k % 2]
    return [(0, [[-44, 74 + y], [-50, -10 + y], [-54, -44 + y], [70, -44 + y], [74, -22 + y], [40, -4 + y], [6, 18 + y], [2, 74 + y]]), (0, [[-54, -30 + y], [72, -30 + y]]), (1, [[-98, -60], [98, -60], [98, -80]]), *[(1, [[-4, 24 + 16 * j + y], [18, 18 + 16 * j + y]]) for j in (0, 1)]] + \
        ([(1, _ray(0, -60, d, 78, 96)) for d in (12, 24, 156, 168)] if k % 2 else [])


def _cab(k: int = 0) -> list:
    """A taxi from the side: 0 its door open, 1 polished till it shines."""
    out = [(0, [[-96, -36], [-94, 4], [-56, 12], [-40, 50], [30, 52], [58, 12], [94, 2], [96, -36], [-96, -36]]), (0, _arc(-54, -38, 18, 18, 90, 450, 7)), (0, _arc(56, -38, 18, 18, 90, 450, 7)), (1, [[-18, 52], [-14, 68], [10, 68], [14, 52]])]
    return out + ([(1, _ray(x, y, d, 5, 22)) for x, y in ((-76, 40), (78, 40)) for d in (45, 135)] if k % 2 else [(1, [[2, 46], [2, -36], [40, -58], [40, 18], [2, 46]])])


def _tulips(k: int = 0) -> list:
    """Three tulips held out; on the second step they have opened."""
    out = []
    for x, y, t in ((-44, 34, 18), (0, 54, 0), (44, 34, -18)):
        cup = [[-16, 18], [-18, -6], [0, -20], [18, -6], [16, 18], [6, 4], [0, 24], [-6, 4], [-16, 18]] if k % 2 == 0 else [[-28, 20], [-16, -10], [0, -20], [16, -10], [28, 20], [8, 6], [0, 28], [-8, 6], [-28, 20]]
        out += _all([(1, cup)], turn=t, dx=x, dy=y) + [(0, [[x * 0.92, y - 22], [0, -90]])]
    return out + [(0, [[-22, -50], [22, -50]])]


MINE = {"pan_flute": icons.Icon(_flute, 5, {11: 90}, "five pipes, the one that sounds lit: a note a step"),
        "uptown_block": icons.Icon(_harlem, 2, {11: 60}, "a stepped tower, a water tank and a stoop, then the windows lit"),
        "bascule_bridge": icons.Icon(_thames, 2, {11: 60}, "a bridge with two towers, then its road up"),
        "train_fronts": icons.Icon(_train, 2, {8: 165}, "a square train front, then a round one"),
        "unknown_caller": icons.Icon(_caller, 2, {11: 130}, "a telephone: a message, then nobody knows whose"),
        "weightlifter": icons.Icon(_lifter, 2, {11: 120}, "a barbell at the shoulders, then overhead"),
        "playground_hoop": icons.Icon(_hoop, 2, {11: 110}, "a ball on its way, then through the net"),
        "cat_on_a_wall": icons.Icon(_cat, 2, {11: 110}, "a cat asleep, its tail flicking"),
        "loud_shout": icons.Icon(_hailer, 2, {11: 170}, "a loudhailer, louder on the second step"),
        "coach_board": icons.Icon(_playbook, 2, {11: 90}, "a coach's board, the run drawn further"),
        "iron_stairs": icons.Icon(_fire_escape, 2, {11: 80}, "a fire escape, then its ladder down"),
        "electric_guitar": icons.Icon(_guitar, 2, {8: 185}, "an electric guitar, then ringing"),
        "clock_on_legs": icons.Icon(_late_clock, 2, {11: 160}, "a clock running for it, stride by stride"),
        "sprung_padlock": icons.Icon(_padlock, 2, {8: 180}, "a padlock, then sprung"),
        "oak_barrels": icons.Icon(_barrels, 2, {11: 150}, "two oak barrels, steam off the bungs"),
        "climbing_chart": icons.Icon(_chart, 2, {11: 90}, "a chart that climbs, then goes off the top"),
        "sash_window": icons.Icon(_sash, 2, {11: 120}, "a window shut, then thrown up"),
        "corner_queue": icons.Icon(_queue, 2, {11: 70}, "a queue round the block, moving up"),
        "chimney_pot": icons.Icon(_chimney, 2, {11: 130}, "a chimney smoking, then stopped"),
        "glinting_shades": icons.Icon(_shades, 2, {8: 175}, "sunglasses, then a glint"),
        "velvet_flares": icons.Icon(_flares, 3, {8: 170}, "flares hanging, swinging, with a chain"),
        "four_verbs": icons.Icon(_explorer, 4, {11: 120}, "a pencil, a telescope, arrows outwards, a flag on a peak"),
        "snapped_gavel": icons.Icon(_gavel, 2, {11: 140}, "a gavel, then snapped in two"),
        "shared_pie": icons.Icon(_pie, 3, {6: 170}, "a pie: a slice out, half gone, a sliver left"),
        "storm_brolly": icons.Icon(_brolly, 3, {8: 170}, "an umbrella up, inside out, rolled"),
        "rain_or_shine": icons.Icon(_raincloud, 3, {11: 140}, "a cloud: drops, a downpour, the sun behind it"),
        "fan_of_cards": icons.Icon(_cards, 2, {8: 175}, "three cards in a fan, then one flying loose"),
        "ear_cans": icons.Icon(_cans, 2, {11: 150}, "headphones, then sound coming off them"),
        "four_creatures": icons.Icon(_creature, 4, {11: 130}, "a snake, a rat, a cat, a dog"),
        "rolled_dice": icons.Icon(_dice, 2, {6: 200}, "a pair of dice, rolled on"),
        "cheese_trap": icons.Icon(_mousetrap, 2, {11: 140}, "a mousetrap set, then sprung"),
        "guarded_heart": icons.Icon(_shield, 2, {8: 170}, "a shield, then a heart behind it"),
        "there_and_back": icons.Icon(_turn_back, 2, {8: 190}, "an arrow that comes back, one way and the other"),
        "rough_and_cut": icons.Icon(_stone, 2, {8: 180}, "a stone rough, then cut"),
        "pair_of_compasses": icons.Icon(_compasses, 2, {11: 110}, "compasses, the circle a quarter then all drawn"),
        "squeezed_lemon": icons.Icon(_lemon, 2, {11: 150}, "a lemon, then squeezed till it runs"),
        "knock_kneed_imp": icons.Icon(_imp, 2, {11: 180}, "an imp, its knees together, then apart"),
        "gone_balloon": icons.Icon(_popped, 2, {11: 130}, "a balloon, then a burst"),
        "blank_badge": icons.Icon(_badge, 2, {11: 110}, "a name badge with a question on it, then a scrawl"),
        "cap_and_shades": icons.Icon(_cap, 2, {11: 120}, "somebody under a flat cap, then with shades"),
        "tipped_mic": icons.Icon(_mic, 2, {11: 130}, "a microphone tipped up, then a voice through it"),
        "stage_from_the_floor": icons.Icon(_stage, 2, {11: 90}, "a stage and the heads in front of it, then their arms up"),
        "white_van": icons.Icon(_van, 2, {11: 140}, "a van, its wheels rolling on"),
        "beaded_plait": icons.Icon(_plait, 2, {11: 170}, "a plait swinging, a bead at its end"),
        "two_mates": icons.Icon(_mates, 2, {8: 165}, "two mates, then their arms up"),
        "old_flame": icons.Icon(_old_flame, 2, {11: 120}, "a heart, then crossed out"),
        "boot_on_the_kerb": icons.Icon(_shoe, 2, {11: 120}, "a boot stepping down, then landing"),
        "polished_cab": icons.Icon(_cab, 2, {11: 130}, "a taxi with its door open, then shining"),
        "three_tulips": icons.Icon(_tulips, 2, {11: 110}, "three tulips, then opened")}
icons.add(MINE, {name: (3 if ic.steps < 4 else 4, {"city"}) for name, ic in MINE.items()})


# --- the type, and the ways the title is printed ----------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def letters(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, halves: bool = False) -> list[list[int]]:
    """A word in Futural, `width` each side, thinned so that every letter keeps its shape. The letters take the colours in turn, or with
    `halves` the left half of the word takes the first and the right half the second."""
    glyphs = [g for g in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6) if g]
    reach = max(abs(p[0]) for g in glyphs for s in g for p in s)
    out = []
    for i, glyph in enumerate(glyphs):
        color = colors[2 * i // len(glyphs)] if halves else colors[i % len(colors)]
        out += _lines([[[q[0] * width / reach + x, q[1] + y] for q in s] for s in glyph], color)
    return m.hard_fit(out, budget)


def organ(colors: tuple, base: float = -320, tall: tuple = (150, 210, 270, 210, 150), half: float = 270) -> list[list[int]]:
    """The five pipes as an organ's, standing on the floor."""
    return [p for i, h in enumerate(tall) for p in _lines([[[-half + half * i / 2, base], [-half + half * i / 2, base + h]]], colors[i % len(colors)])]


def rainbow(count: int = 6, foot: float = -110, outer: float = 325, step: float = 26, n: int = 9) -> list[list[int]]:
    """The arch itself: one arc a colour, red outside."""
    return [p for i in range(count) for p in _lines([_arc(0, foot, outer - step * i, outer - step * i, 0, 180, n)], SIX[i])]


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 5
    if k == 0:          # the first word over the five pipes
        return letters("PRAISE", ("white",), 210, 300, room - 12, 0, 120) + organ(("purple",) * 5), {11: 115}, "its first word over five organ pipes"
    if k == 1:          # all of it in a pointed window
        window = [[[-325, -325], [-325, 60], [-190, 236], [0, 330], [190, 236], [325, 60], [325, -325], [-325, -325]]]
        return letters("PRAISE", ("white",), 130, 215, (room - 10) // 2, 0, 90) + letters("THE LORD", ("green",), 130, 280, (room - 10) // 2, 0, -140) + _lines(window, "green"), {11: 110}, "in a pointed window"
    if k == 2:          # one half in each city's colour, light over it
        rays = [_ray(0, -60, d, 225, 325) for d in (50, 70, 90, 110, 130)]
        return letters("PRAISE", ("green", "purple"), 220, 320, room - 12, 0, -80, halves=True) + _lines(rays, "white"), {11: 130}, "half in each city's colour, light coming down on it"
    if k == 3:          # a colour a letter over a skyline of pipes
        return letters("PRAISE", SIX, 230, 325, room - 12, 0, 110) + organ(SIX, tall=(130, 190, 120, 210, 160)), {11: 125}, "a colour a letter, over pipes in five colours"
    return (letters("PRAISE", SIX, 190, 280, room - 88, 0, 130) + letters("THE LORD", SIX[3:] + SIX[:3], 160, 325, 80, 0, -120) + _lines([[[-325, 0], [325, 0]]], "white")), {11: 120}, "all of it, in every colour"


# --- the lists: city things, every one of them stepping on the kick drum ----------------------------------------------------------------

DASHES, THREE, ROW6 = 9, 3, 7


def on_kicks(looks: list[tuple], start: float = 0, punch: bool = True) -> list[Scene]:
    """Five looks, one a kick, as a list of exactly one bar that begins on the kick at beat `start`. With `punch` each arrives small
    and white for a fifth of a second first, so the drum is seen as well as the change."""
    edges = [0, 6, 11, 19, 24, 30]
    first = KICKS.index(start)
    scenes = []
    for j in range(5):
        i = (first + j) % 5
        (group, picture, ch), tenths = looks[i % len(looks)], edges[i + 1] - edges[i]
        if punch:
            scenes.append(Scene(group, picture, 0.2, {**ch, "color": W, "size": min(210, ch.get("size", 0) + 45)}))
            tenths -= 2
        scenes.append(Scene(group, picture, tenths / 10, dict(ch)))
    return scenes[-1:] + scenes[:-1]            # a list opens on its second scene


def turnstile(a, b, k=0):
    """A turnstile: three arms clicking round a notch at a time."""
    return [m.spec((m.Y3, m.Y3, m.BLADES)[(i + k) % 3], color=(a, b)[i % 2], rotate=(64 - 13 * i) % 65, zoom=(0, 180)[i % 2], hmove=(200, 215)[k % 2]) for i in range(5)]


def doors(a, b, k=0):
    """Train doors: shut, a crack of light, open, wide open, gone."""
    return [m.spec(p, color=c, rotate=r, size=z, hmove=h, zoom=zz) for p, c, r, z, h, zz in
            ((m.LINE, a, 32, 0, 190, 0), (m.SIDES, b, 64, 130, 200, 0), (m.SIDES, a, 64, 60, 0, 190), (m.BOX, b, (64, 48)[k % 2], 0, 0, 200), (m.CROSS, a, 210, 0, 200, 0))]


def two_tunnels(a, b, k=0):
    """Two tunnels, one square and one round, taking turns to rush at you."""
    return [m.spec(*((m.OCTAGON, "lines") if (i + k) % 2 else (m.RING, "arcs")), color=(a, b)[(i + k) % 2], size=(170, 60, 120, 30, 0)[i], zoom=200, rotate=200, vmove=(0, 210)[k % 2]) for i in range(5)]


def iron(a, b, k=0):
    """Iron stairs zigzagging down the front of a block."""
    return [m.spec((m.STAIRS, m.ZIGZAG)[(i + k) % 2], color=(a, b)[i % 2], rotate=(64, 0, 32, 64, 0)[i], hmove=(225, 205)[i % 2], vmove=(0, 210)[i % 2]) for i in range(5)]


def pipes(a, b, k=0):
    """Five pipes sounding: a row of beams that draws breath and tips."""
    return [m.spec(m.BARS, color=(a, b)[(i + k) % 2], size=(90, 40, 0, 60, 0)[i], rotate=(64, 60, 64, 32, 68 - 8)[i], hmove=(210, 230)[i % 2], zoom=(0, 185)[i % 2]) for i in range(5)]


def drizzle(a, b, k=0):
    """Drizzle: broken lines falling, thinly."""
    return [m.spec((DASHES, 10, m.DASH)[(i + k) % 3], color=(a, b)[i % 2], rotate=(32, 30, 34, 32, 28)[i], hmove=(190, 205)[i % 2], vmove=225) for i in range(5)]


def downpour(a, b, k=0):
    """A downpour: sheets of it, slanting."""
    return [m.spec((m.BARS, 12, m.BARS, m.DIAG, 10)[(i + k) % 5], color=(a, b)[i % 2], rotate=(64, 26, 58, 40, 24)[i], hmove=(235, 215)[i % 2], vmove=240) for i in range(5)]


def daylight(a, b, k=0):
    """The shine: rays growing, more of them on every kick."""
    return [m.spec(*p, color=(a, b)[(i + k) % 2], size=z, rotate=r, zoom=195) for i, (p, z, r) in
            enumerate((((m.STAR4,), 30, 200), ((m.STAR8,), 20, 212), ((m.SUN, "arcs"), 10, 220), ((m.STAR12,), 0, 232), ((m.WEDGES,), 0, 246)))]


def shatter(a, b, k=0):
    """Something breaking: shards, blades, bits."""
    return [m.spec(p, color=(a, b)[(i + k) % 2], rotate=r, zoom=z, vmove=(0, 205)[k % 2]) for i, (p, r, z) in
            enumerate(((m.X, 200, 0), (m.SHARDS, 236, 200), (m.BLADES, 250, 0), (m.HOURGLASS, 226, 205), (m.SHARDS, 248, 0)))]


def one_two_four(a, b, k=0):
    """Helping yourself: one beam, two, four, eight, twelve."""
    return [m.spec(p, color=(a, b)[(i + k) % 2], rotate=(170, 186, 202, 218, 236)[i], hmove=(180, 0)[i % 2]) for i, p in enumerate((m.LINE, m.X, m.STAR4, m.STAR8, m.STAR12))]


def lamps_out(a, b, k=0):
    """Street lamps along a road, passing."""
    return [m.spec((THREE, m.FOUR_RINGS, ROW6, THREE, m.FOUR_RINGS)[i], "arcs", color=(a, b)[(i + k) % 2], hmove=(230, 215)[i % 2], vmove=(0, 200)[(i + k) % 2], rotate=(64, 50, 32, 14, 200)[i]) for i in range(5)]


def corners(a, b, k=0):
    """Searchlights swinging between two rooftops."""
    return [m.spec((m.FAN5, m.VEE)[(i + k) % 2], color=(a, b)[i % 2], rotate=(226, 212, 240, 206, 248)[i], hmove=(215, 0)[i % 2], zoom=(0, 190)[i % 2]) for i in range(5)]


def flags(a, b, k=0):
    """Two flags of light, one a side, whirling round each other."""
    return [m.spec((m.HOURGLASS, m.SHARDS, m.HOURGLASS, m.WEDGES, m.SHARDS)[(i + k) % 5], color=(a, b)[i % 2], rotate=(238, 246, 206, 250, 212)[i], hmove=(0, 205)[i % 2]) for i in range(5)]


LISTS = {f.__name__: f for f in (flags, turnstile, doors, two_tunnels, iron, pipes, drizzle, downpour, daylight, shatter, one_two_four, lamps_out, corners)}
SIX_P = (m.RED, m.GOLD, m.GREEN, m.CYAN, m.VIOLET)


def in_six(name: str, k: int = 0) -> list[tuple]:
    """One of LISTS with a colour of the rainbow on every kick."""
    return [(g, p, {**ch, "color": SIX_P[(i + k) % 5]}) for i, (g, p, ch) in enumerate(LISTS[name](W, W, k))]


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles = table, [], 0

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 300, motion_: dict | None = None,
             word: bool = False, **how):
        """A picture on its word; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said, motion_ = self.said(line) if word else None, motion_ or icons.ICONS[name].motion
        motion_ = {c: v for c, v in motion_.items() if c != 5}
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 125)
            room = self.room(bar(n, beat))
            if room - len(top) < 0.55 * m.cost(said, "Futural"):
                self.missed.append(f"{where(bar(n, beat))}: no room for the word of line {line} to stay legible")
            low = letters(said, (colors[-1],), 150, min(310, 62 * len(said)), max(12, room - len(top)), 0, -195)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 120}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, icons.icon(name, k, colors, size, **how), motion_, line, f"icon:{name}")

    def split(self, n: float, beat: float, what: str, left: tuple, right: tuple, line: int | None = None, motion_: dict | None = None, size: float = 150):
        """Two cities on one wall: a picture in Harlem's half, one in London's, and the line between them. It turns about that line, so the
        two halves change places. left, right: (icon, step, colours)."""
        points = icons.icon(left[0], left[1], left[2], size, -170) + _lines([[[0, -320], [0, 320]]], "white") + icons.icon(right[0], right[1], right[2], size, 170)
        self.pic(n, beat, what, points, motion_ or {8: 160}, line, f"split:{left[0]}+{right[0]}")

    def beams(self, n: float, beat: float, name: str, a: int = W, b: int = W, k: int = 0, what: str | None = None, six: bool = False):
        """One of LISTS from a kick on, if it can be sent in time (without its punches if that is all there is time for)."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        what, looks = what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), in_six(name, k) if six else LISTS[name](a, b, k)
        for punch in (True, False):
            scenes = on_kicks(looks, beat % 4, punch)
            cue = show.program(at, what, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                self._add(cue, scenes=scenes, look=f"list:{name}")
                return
        self.missed.append(f"{where(at)}: {what} (no time to send the list)")

    def builtin(self, n: float, beat: float):
        """One of the projector's own animations, up to the next cue."""
        from ..library import get
        for cue in get(BUILTINS[n, beat]).cues(bar(n, beat), hold=2 * BAR):
            self._add(cue, look=BUILTINS[n, beat])

    def haze(self, n: float, beat: float, name: str, colors: tuple, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), colors=colors)[0]
        points = _recolour(cue.points, colors)
        self.pic(n, beat, f"Air: {name.replace('_', ' ')}", points, motion_ or {8: 170}, look=f"haze:{name}")

    def air(self, n: float, beat: float, what: str, lines: list, colors: tuple, motion_: dict, line: int | None = None):
        """Long straight beams drawn for one moment, a colour each in turn."""
        self.pic(n, beat, f"Air: {what}", [p for i, one in enumerate(lines) for p in _lines([one], colors[i % len(colors)])], motion_, line, f"air:{what}")

    def logo(self, n: float, beat: float, name: str, colors: tuple | None, motion_: dict, line: int | None = None):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), **({"colors": colors} if colors else {}))[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, line, f"logo:{name}", least=0.7)

    def title(self, n: float, beat: float, line: int | None = None):
        """The title as it is sung, printed another way."""
        points, motion_, how = the_title(self.titles, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", "PRAISE")
        self.titles += 1

    def drop(self, n: int, name: str, what: str, a: int = W, b: int = W, k: int = 0, six: bool = False, dark: float = BLACKOUT):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        looks, free = in_six(name, k) if six else LISTS[name](a, b, k), bar(n) - self.last(bar(n)).at
        for punch in (True, False):                     # the punches make the list longer to send, so the dark longer: only where there is time
            scenes = on_kicks(looks, 0, punch)
            cue = show.program(bar(n), what, scenes)
            gone = max(dark, cue.seconds + GAP + 0.04)
            if gone + GAP + 0.07 <= free:
                break
        self.dark(bar(n) - gone, f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _recolour(points: list, colors: tuple) -> list:
    """A drawing with a colour a stroke."""
    out, i = [], -1
    for x, y, c, ctl in points:
        i += c == 0
        out.append([x, y, art.COLORS[colors[max(0, i) % len(colors)]] if c else 0, ctl])
    return out


def _intro(s: Score) -> None:
    """Bars 0-3: the flute, one pipe at a time, then the two cities back to back."""
    s.dark(-1.0, "dark")
    for n, beat, pipe in TUNE:
        shown = min(5, 2 + 4 * n + round(beat))             # the flute is put together as it is played: two pipes, three, all five
        points = [p for i, (x, down) in enumerate(PIPES) if i == pipe or i >= 5 - shown for p in
                  icons.render([(1, [[x - 13, 62], [x - 13, 24 - down], [x + 13, 24 - down], [x + 13, 62], [x - 13, 62]]), (1, [[x, 72], [x, 104]])] if i == pipe else [(0, [[x, 60], [x, 24 - down]])],
                               ("purple", "white") if i < 3 else ("green", "white"), 310, 0, 10)]
        s.pic(n, beat, f"The flute: pipe {pipe + 1} sounds", points, {11: 90}, look="flute")
    s.icon(2, 0, "uptown_block", 1, HARLEM, "Uptown, its windows lit", size=290, motion_={8: 150})
    s.icon(2, 2, "bascule_bridge", 1, LONDON, "And the river, its bridge up", size=290, motion_={8: 150})
    s.split(3, 0, "The two of them on one wall, changing places", ("uptown_block", 0, HARLEM), ("bascule_bridge", 0, LONDON), motion_={8: 175})


def _verse_one(s: Score) -> None:
    """Bars 4-19: Harlem, violet and white; a thing for every line."""
    s.drop(4, "daylight", "DROP: the drums; a violet star bursts", V, W)
    s.icon(4, 1.81, "unknown_caller", 0, HARLEM, "A message arrives", 0, motion_={8: 170})
    s.icon(4, 3.06, "unknown_caller", 1, NIGHT, "Nobody knows whose", 0, motion_={11: 170})
    s.haze(5, 0, "fan_swing", ("purple", "white"), {8: 200})
    s.icon(5, 1.16, "weightlifter", 0, HARLEM, "A weightlifter", 1, motion_={11: 130})
    s.icon(5, 2.77, "weightlifter", 1, NIGHT, "And up", 1, motion_={11: 190})
    s.beams(6, 0.75, "turnstile", V, W)
    s.icon(6, 2.0, "playground_hoop", 0, HARLEM, "A shot at the hoop", 2, motion_={11: 120})
    s.icon(6, 3.05, "playground_hoop", 1, NIGHT, "Through the net", 2, motion_={11: 190})
    s.beams(7, 0.75, "iron", V, W)
    s.icon(7, 2.54, "cat_on_a_wall", 0, HARLEM, "A cat asleep on a wall", 3, motion_={11: 110})
    s.icon(7, 3.55, "cat_on_a_wall", 1, HARLEM, "Its tail flicks", 3, motion_={11: 150})
    s.icon(8, 1.06, "loud_shout", 0, HARLEM, "A loudhailer", 4, motion_={11: 190})
    s.icon(8, 3.07, "coach_board", 1, NIGHT, "A coach's board, and the run across it", 4, motion_={8: 160})
    s.haze(9, 0.04, "searchlights", ("purple", "white"), {8: 195})
    s.icon(9, 1.07, "loud_shout", 1, NIGHT, "The loudhailer again, from the other side", 5, motion_={11: 205}, mirror=True)
    s.icon(9, 3.08, "iron_stairs", 1, HARLEM, "A fire escape, its ladder down", 5, motion_={8: 165}, word=True)
    band = letters("20", ("white",), 210, 150, 60) + _lines([_arc(0, 0, 320, 215, 90, 450, 14), _arc(0, 0, 296, 190, 90, 450, 14)], "purple")
    s.pic(10, 1.45, "A number in a rubber band", band, {11: 90}, 6, "band", "20")
    s.builtin(10, 2.76)
    s.icon(12, 2.05, "rocket", 1, NIGHT, "A rocket", 8, motion_={7: 170, 11: 60})
    s.icon(12, 3.54, "electric_guitar", 1, HARLEM, "A guitar, ringing", 8, motion_={8: 200})
    s.icon(13, 1.07, "clock_on_legs", 0, HARLEM, "A clock on legs, running for it", 9, motion_={11: 170})
    s.icon(13, 2.04, "sprung_padlock", 0, NIGHT, "A padlock", 9, motion_={8: 200})
    s.icon(13, 3.04, "oak_barrels", 0, HARLEM, "Two oak barrels, steaming", 9, motion_={11: 170})
    s.haze(14, 0.05, "scissor_planes", ("purple", "white"), {7: 190})
    s.logo(14, 1.56, "knot_diamond", ("white", "purple"), {8: 175}, 10)
    s.icon(14, 3.07, "climbing_chart", 0, HARLEM, "The five pipes stood up as a chart", 10, motion_={11: 110})
    s.beams(15, 0.75, "pipes", V, W, what="The chart: a row of beams climbing")
    s.icon(15, 2.11, "sash_window", 0, HARLEM, "A window, shut", 11, motion_={8: 160})
    s.icon(15, 3.53, "sash_window", 1, NIGHT, "Thrown open, the curtains blowing", 11, motion_={11: 190}, word=True)
    s.icon(16, 1.55, "corner_queue", 0, HARLEM, "A queue round the block", 12, motion_={11: 110}, word=True)
    s.icon(16, 3.03, "corner_queue", 1, NIGHT, "It moves up", 12, motion_={11: 160})
    s.beams(17, 0.75, "lamps_out", V, W, what="Lamps going by, street after street")
    s.icon(17, 2.06, "chimney_pot", 1, HARLEM, "A chimney that has stopped smoking", 13, motion_={11: 150})
    s.logo(17, 3.53, "knot_viewfinder", ("white", "purple"), {8: 160}, 13)
    s.icon(18, 1.05, "glinting_shades", 1, HARLEM, "Sunglasses, and a glint", 14, motion_={8: 185})
    s.icon(18, 2.11, "velvet_flares", 0, HARLEM, "Velvet flares", 14, motion_={8: 180})
    s.icon(18, 3.05, "velvet_flares", 1, NIGHT, "Swinging", 14, motion_={11: 200})
    for k, (beat, what) in enumerate(((0.08, "A pencil, drawing"), (0.92, "A telescope"), (1.86, "Arrows pushing outwards"))):
        s.icon(19, beat, "four_verbs", k, (HARLEM, NIGHT, HARLEM)[k], f"Four verbs, {k + 1}: {what.lower()}", 15, motion_=({11: 170}, {11: 150}, {6: 190})[k])


def _hook_one(s: Score) -> None:
    """Bars 20-27: both cities on one wall, turning about the line between them. Then the same again with the sides exchanged."""
    s.drop(20, "flags", "DROP: a flag of light on each side: the two cities", V, N)
    s.split(20, 2.0, "They came, they saw: a train and an eye", ("train_fronts", 0, HARLEM), ("eye", 0, LONDON), 16, {8: 200})
    s.title(21, 0.04, 17)
    s.icon(21, 2.11, "snapped_gavel", 0, HARLEM, "A gavel comes down", 17, motion_={11: 150})
    s.icon(21, 3.04, "snapped_gavel", 1, LONDON, "And snaps", 17, motion_={11: 205})
    s.icon(22, 0.04, "shared_pie", 0, HARLEM, "A pie, and one slice of it", 18, motion_={6: 190})
    s.beams(22, 1.5, "one_two_four", V, N)
    s.icon(23, 0.05, "rain_or_shine", 0, HARLEM, "A few drops", 19, motion_={11: 130})
    s.icon(23, 1.05, "rain_or_shine", 1, LONDON, "Then buckets", 19, motion_={11: 190})
    s.beams(23, 2.5, "drizzle", V, N)
    s.split(24, 0.05, "The sides exchanged: an eye and the round train", ("eye", 1, LONDON), ("train_fronts", 1, HARLEM), 20, {8: 185})
    s.beams(24, 1.5, "doors", N, V)
    s.title(25, 0.04, 21)
    s.icon(25, 2.12, "sprung_padlock", 0, LONDON, "A padlock", 21, motion_={8: 190})
    s.icon(25, 3.05, "sprung_padlock", 1, HARLEM, "Sprung", 21, motion_={11: 205})
    s.icon(26, 0.05, "shared_pie", 1, LONDON, "Half the pie gone", 22, motion_={6: 205})
    s.icon(26, 1.03, "shared_pie", 2, HARLEM, "All but a sliver", 22, motion_={6: 220})
    s.beams(26, 2.5, "one_two_four", N, V, 1)
    s.icon(27, 0.05, "storm_brolly", 0, LONDON, "An umbrella", 23, motion_={8: 180})
    s.icon(27, 1.05, "storm_brolly", 1, HARLEM, "Inside out", 23, motion_={11: 200})
    s.beams(27, 2.5, "downpour", N, V)


def _verse_two(s: Score) -> None:
    """Bars 28-39: London, green and white; one thing a beat."""
    s.icon(28, 1.05, "fan_of_cards", 0, LONDON, "Three cards in a fan", 24, motion_={8: 175})
    s.icon(28, 2.04, "fan_of_cards", 1, DAY, "One flies loose", 24, motion_={6: 195})
    s.icon(29, 0.05, "ear_cans", 1, LONDON, "Headphones, loud", 25, motion_={11: 180})
    s.beams(29, 1.5, "pipes", N, W, 1, "The pipes as a level meter")
    for k, (beat, name) in enumerate(((0.02, "snake"), (1.04, "rat"), (2.02, "cat"), (3.02, "dog"))):
        s.icon(30, beat, "four_creatures", k, (LONDON, DAY)[k % 2], f"Four animals in four beats: a {name}", 26, motion_={11: (170, 140, 150, 180)[k]})
    s.icon(31, 0.02, "rolled_dice", 0, LONDON, "Dice", 27, motion_={6: 215})
    s.icon(31, 1.02, "cheese_trap", 1, DAY, "A mousetrap goes off", 27, motion_={11: 190})
    s.icon(31, 2.07, "guarded_heart", 0, LONDON, "A shield", 27, motion_={8: 190})
    s.icon(31, 3.07, "guarded_heart", 1, ("green", "red"), "And the heart behind it", 27, motion_={8: 165})
    s.beams(32, 0.75, "turnstile", N, W, 1, "Waiting: the turnstile, a notch at a time")
    s.icon(32, 2.0, "there_and_back", 0, LONDON, "An arrow that comes back", 28, motion_={8: 195})
    s.icon(32, 3.04, "rough_and_cut", 0, LONDON, "A rough stone", 28, motion_={8: 170})
    s.icon(33, 0.01, "rough_and_cut", 1, DAY, "Cut", 28, motion_={8: 200})
    s.icon(33, 1.01, "pair_of_compasses", 1, LONDON, "A pair of compasses", 29, motion_={11: 160})
    s.icon(33, 2.02, "clock_on_legs", 1, DAY, "The clock on legs again", 29, motion_={11: 190})
    s.beams(34, 0, "daylight", N, W, 1, "THE SHINE: rays, more of them on every kick")
    rays = [_ray(0, 0, 90 + 22.5 * i, 215, 325) for i in range(-2, 3)] + [_ray(0, 0, 270 + 22.5 * i, 215, 325) for i in range(-2, 3)]
    s.pic(34, 2.02, "THE SHINE: the word itself, rays above it and below", letters("SHINE", ("white",), 200, 300, 90) + _lines(rays, "green"), {11: 130}, 30, "shine", "SHINE")
    s.icon(35, 0.05, "weightlifter", 1, LONDON, "The weightlifter, in green", 31, motion_={11: 190})
    s.builtin(35, 2.4)
    s.icon(37, 2.02, "squeezed_lemon", 0, ("yellow", "white"), "A lemon", 33, motion_={8: 180})
    s.icon(37, 3.05, "squeezed_lemon", 1, ("yellow", "white"), "Squeezed", 33, motion_={11: 200})
    s.icon(38, 1.03, "knock_kneed_imp", 0, LONDON, "An imp", 34, motion_={11: 130})
    s.icon(38, 2.0, "knock_kneed_imp", 1, DAY, "Whose knees have gone", 34, motion_={11: 180})
    s.icon(38, 3.07, "knock_kneed_imp", 0, LONDON, "Completely", 34, motion_={11: 215})
    s.icon(39, 0.04, "gone_balloon", 0, LONDON, "A balloon", 35, motion_={11: 150})
    s.icon(39, 1.02, "gone_balloon", 1, DAY, "Gone", 35, motion_={6: 200})


def _hook_two(s: Score) -> None:
    """Bars 40-47: the same four lines with no picture, twice through, in the air."""
    both = ("purple", "green")
    s.drop(40, "doors", "DROP: a door of light opens, violet and green", V, N, dark=1.12)
    s.haze(40, 3.0, "gateway", both, {8: 200})
    palm = [[[s0 * 60, -330], [s0 * (60 + 62 * i), 330 - 26 * i]] for s0 in (-1, 1) for i in range(5)]
    s.air(41, 0.05, "two hands of light, reaching up from the floor", palm, ("purple",) * 5 + ("green",) * 5, {8: 175}, 37)
    s.beams(41, 2.5, "shatter", V, N)
    s.beams(42, 0, "one_two_four", N, V, what="One beam, two, four, eight, twelve")
    s.haze(42, 3.0, "fan_swing", both, {8: 215})
    s.haze(43, 0.05, "liquid_sky", both, {7: 175})
    s.beams(43, 1.5, "drizzle", V, N, 1)
    s.beams(44, 0, "two_tunnels", V, N, what="Two tunnels, a square one and a round one, rushing at you in turn")
    s.haze(44, 3.0, "searchlights", both, {8: 210})
    s.haze(45, 0.05, "sunburst_breathe", both, {6: 190})
    s.beams(45, 2.5, "shatter", N, V, 1)
    s.haze(46, 0.05, "scissor_planes", both, {7: 200})
    s.beams(46, 1.5, "corners", N, V, 1)
    s.haze(47, 0.05, "triangle_corridor", both, {8: 205})
    s.beams(47, 1.5, "downpour", V, N, 1, "The downpour, heavier")


def _verse_three(s: Score) -> None:
    """Bars 48-55: the cities have each other's colours; one thing a beat."""
    a, b = ("purple", "green"), ("green", "purple")
    s.split(48, 1.11, "Two trains, each in the other one's colour", ("train_fronts", 0, LONDON), ("train_fronts", 1, HARLEM), 44, {8: 215})
    s.icon(48, 3.07, "blank_badge", 0, a, "A name badge with a question on it", 44, motion_={11: 185}, word=True)
    chain = [_arc(0, 330, 300, 330, 200, 340, 12), _arc(0, 330, 276, 306, 200, 340, 12)]
    s.pic(49, 1.1, "The A-Knot: hung on a chain", _lines(chain, "green") + brand.knot("white", size=300, y=-140, budget=60), {8: 190}, 45, "logo:chain")
    s.icon(49, 2.1, "velvet_flares", 1, a, "The flares again", 45, motion_={8: 210})
    s.icon(49, 3.09, "velvet_flares", 2, b, "With a chain on the hip", 45, motion_={11: 220})
    s.beams(50, 0.75, "corners", V, N, 0, "Searchlights: everybody looks round")
    s.icon(50, 2.04, "cap_and_shades", 0, a, "A cap", 46, motion_={11: 165})
    s.icon(50, 3.03, "cap_and_shades", 1, b, "And the shades", 46, motion_={8: 185})
    s.icon(51, 1.06, "tipped_mic", 1, a, "A microphone, a voice going through it", 47, motion_={11: 205})
    s.icon(51, 3.0, "stage_from_the_floor", 1, b, "The stage, from the floor", 47, motion_={11: 195}, word=True)
    s.icon(52, 0.05, "white_van", 0, a, "A van", 48, motion_={11: 205})
    s.icon(52, 1.05, "beaded_plait", 0, b, "A plait, swinging", 48, motion_={11: 220})
    s.icon(52, 2.04, "two_mates", 1, a, "Two mates", 48, motion_={8: 205})
    s.icon(52, 3.06, "old_flame", 0, ("red", "white"), "A heart", 48, motion_={8: 195})
    s.icon(53, 1.09, "old_flame", 1, ("purple", "red"), "Crossed out", 49, motion_={11: 220})
    s.beams(53, 3.25, "two_tunnels", N, V, 1, "The two tunnels, going away")
    s.icon(54, 1.05, "boot_on_the_kerb", 1, b, "A boot comes down on the kerb", 50, motion_={11: 215})
    s.icon(54, 2.02, "polished_cab", 0, a, "A cab, its door open", 50, motion_={11: 175})
    s.icon(54, 3.04, "polished_cab", 1, b, "Polished", 50, motion_={8: 200})
    s.icon(55, 0.06, "three_tulips", 1, a, "Three tulips", 51, motion_={8: 195})
    s.title(55, 1.76, 51)


def _peak(s: Score) -> None:
    """Bars 56-63: the rain and the shine at once. Every colour there is."""
    s.drop(56, "daylight", "DROP, THE ONLY RAINBOW: a sun in a new colour on every kick", six=True)
    s.haze(56, 3.0, "sunburst_breathe", SIX, {6: 225})
    s.title(57, 1.02, 53)
    s.beams(57, 2.5, "shatter", six=True)
    s.pic(58, 0.05, "The pie, six slices, six colours", [p for i in range(6) for p in _lines([[[0, 0], *_arc(0, 0, 300, 300, 60 * i + 4, 60 * i + 56, 3), [0, 0]]], SIX[i])], {6: 215}, 54, "icon:shared_pie")
    s.beams(58, 1.5, "one_two_four", k=1, six=True, what="One beam, two, four, eight, twelve, a colour each")
    drops = [p for i in range(6) for p in _lines([[[-190 + 78 * i, -20 - 24 * (i % 2)], [-250 + 78 * i, -300]]], SIX[i])]
    s.pic(59, 0.05, "Rain in six colours", _lines([[[3.3 * x, 3.1 * y] for x, y in CLOUD]], "white") + drops, {11: 200}, 55, "icon:rain_or_shine")
    s.beams(59, 1.5, "downpour", six=True, what="The downpour, every sheet of it another colour")
    home = icons.icon("uptown_block", 0, HARLEM, 118, -215, -215) + icons.icon("bascule_bridge", 0, LONDON, 118, 215, -215)
    s.pic(60, 0.05, "THE RAINBOW, one foot in each city", rainbow() + home, {8: 190}, 56, "rainbow")
    s.beams(60, 2.5, "doors", six=True, what="The door of light, a colour a step")
    s.title(61, 1.04, 57)
    s.beams(61, 2.5, "corners", six=True)
    s.logo(62, 1.02, "knot_rainbow", None, {8: 220}, 58)
    s.beams(62, 2.5, "turnstile", k=1, six=True, what="The turnstile, spinning free, every arm a colour")
    s.logo(63, 0.05, "knot_halo", ("white", "yellow"), {6: 215}, 59)
    s.beams(63, 1.5, "daylight", k=2, six=True, what="The shine, once more, every colour")


def _outro(s: Score) -> None:
    """Bars 64-67: the flute and the drums. The five pipes hold up the names; the last card is the shine; dark as the sound stops."""
    foot = lambda colors: organ(colors, tall=(170, 140, 110, 80, 50))
    s.pic(64, 1.0, f"Credit: {' '.join(LEAD)}, held up by the pipes", letters(LEAD[0], ("white",), 150, 200, 48, 0, 215) + letters(LEAD[1], ("purple",), 180, 270, 66, 0, 10) + foot(("purple",) * 5),
          {11: 70}, look="credit", text=" ".join(LEAD))
    s.pic(65, 2.0, f"Credit: {GUEST}, held up by the pipes", letters(GUEST, ("white", "green"), 220, 320, 60, 0, 90) + foot(("green",) * 5), {11: 70}, look="credit", text=GUEST)
    sun = [_arc(0, -20, 150, 150, 0, 180, 10), [[-325, -20], [325, -20]]] + [_ray(0, -20, d, 185, 300) for d in range(15, 180, 30)]
    s.pic(66, 3.0, "The last card: the title's own bracket, the sun going down on it", _lines(sun, "yellow") + letters("DA SHINE", ("purple", "green"), 170, 310, 64, 0, -180, halves=True), {11: 80}, look="credit", text="DA SHINE")
    s.dark(bar(END), "dark, as the sound stops")


SCORE = (_intro, _verse_one, _hook_one, _verse_two, _hook_two, _verse_three, _peak, _outro)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded."""
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads the private file if it is there."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, first: float = 0, last: float = END, tile: int = 200, cols: int = 8, lyrics: str | None = None) -> str:
    """Every frame between two bars, drawn from the cues, with its bar, beat and point count (lists are named only)."""
    from PIL import Image, ImageDraw, ImageFont
    picked = [c for c in cues(lyrics) if bar(first) - 0.01 <= c.at < bar(last)]
    cap, rows = 30, -(-len(picked) // cols)
    img = Image.new("RGB", (cols * tile, rows * (tile + cap)))
    d, font, z = ImageDraw.Draw(img), ImageFont.load_default(size=11), tile / 700
    for i, c in enumerate(picked):
        ox, oy = i % cols * tile, i // cols * (tile + cap)
        for a, b in zip(c.points or [], (c.points or [])[1:]):
            if b[2]:
                d.line([ox + (a[0] + 350) * z, oy + (350 - a[1]) * z, ox + (b[0] + 350) * z, oy + (350 - b[1]) * z], fill=art.PREVIEW_RGB[b[2]], width=2)
        n, beat = divmod((c.at - BAR0) / BEAT, 4)
        d.text((ox + 4, oy + tile), f"{int(n)}.{beat:.2f}  {len(c.points or [])} pts\n{c.label[:36]}", fill=(200, 200, 200), font=font)
        d.rectangle([ox, oy, ox + tile - 1, oy + tile + cap - 1], outline=(50, 50, 60))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    pasted = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(pasted))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        rest = sys.argv[sys.argv.index("--sheet") + 1:]
        print(sheet(rest[0], *[float(x) for x in rest[1:3]], lyrics=pasted))
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
