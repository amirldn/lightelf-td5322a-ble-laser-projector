"""BE YOUR GIRL, Teedra Moses (the KAYTRANADA remix): two roller skates, and a figure eight that takes both of them.

    .venv/bin/python -m shows.tracks.be_your_girl             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.be_your_girl --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.be_your_girl --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.be_your_girl --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (268.12 s decoded, the row's own length)
  Tempo    The beat tracker reads 115.000 BPM and a comb over the low end peaks at 115.0. Folded over two bars, bars 0-15, the kicks sit within .01 of a beat.
  Bar one  0.103 s, so bar n starts at 0.103 + 2.0870 n. The low end turns up within 20 ms of the line at bars 16, 24, 32, 40, 52, 80, 96 and 112. The
           claps, folded over the song, sit on beats 0.98 and 2.97 of every bar that has them: 2 and 4, so the count is not a beat out.
  Drums    Four kicks to the bar. The swing is in the open hats, late on purpose: .79, 1.53, 1.78, 2.54, 3.29 and .79, 1.54, 1.79, 2.54, 3.28, 3.52 over two bars.
  Bass     Two bars long, read where it plays with no kick (bars 72-77): 0.1, 1.63, 2.63, 3.37, 4.14, 4.89, 5.64, 6.08, 6.82, 7.32, 7.83, on four notes
           (four on E, three on F sharp, a B, two on the B above; the last one changes). BOUNCE and BASS are those hits, and the lists step on them, not on eighths.
  Holes    No bass in bars 0-15 and 48-51. Claps from 32 on. Bars 64-71 have claps and pads only, 72-77 the bass line and claps with no kick, and
           78-79 nothing but the voice. So the drops are 16 (bass), 32 (claps), 52 (bass back), 80 (all of it at once, the biggest) and 96 (the voice stops).
  Voice    Read by taking the bare loop of bars 114-123 out of the spectrum. Lines start a median 0.4 of a beat after the page's own
           timings, 65 of 68 within -.15 to .8, three backing lines .9 to 1.3. Most of the lead lines are on 2.25 of an even bar, the backing voices on
           about 3.4 of the odd bar before. Not certain: the backing voices (a quarter to half a beat, they fade in under a hat), bars 74 and 94, the
           echoes in 99-102, and any word inside a line.

  bars     what is heard                      what is seen
  0-7      a kick, and nothing under it       The rink opens: wheels, laces tied, the mirror ball comes down, a rose skate cuts half an eight
  8-15     verse 1                            A bench with a place free, a cap raised, a globe on wheels, the moon, spectacles for two. RISER
  16-23    the bass comes in                  DROP. A street lamp he keeps rolling past, a palm in a bubble, a shy tortoise, a follow spot, a can squashed flat
  24-31    chorus                             Call and answer: spots swing in on the backing voice, a bulb sign, a palm, a heart on wheels; the title. RISER
  32-39    the claps come in, verse 2         DROP. Alone on the rink, moored in a harbour, a pillow hugged, her own reflection, a daydream; two halves that miss
  40-47    she makes a plan                   A day ringed, across the floor to him, a megaphone, an optician's chart, popcorn, and the can gives up a heart
  48-55    kick only, then the bass           A paper plane he doesn't see, a magnet. RISER, DROP. The title in script
  56-63    chorus                             Somebody skating; the magnet has him; one cup, two straws; the title round a wheel; the ball, low
  64-71    claps and pads                     HAZE ONLY. A rose beam and a turquoise one: apart, crossing, missing, round each other, a change on the claps
  72-79    the bass alone, then the voice     A wheel for every bass note, bigger as the note goes up. The title whispered; two halves, touching. Dark
  80-87    everything at once                 DROP. PEAK, THE ONLY RAINBOW. He turns round. Hand in hand
  88-95    chorus                             Rose and turquoise. Toe to toe, two hearts on one axle, the title over the humps. RISER
  96-111   no voice                           DROP. Everybody skates: three in a line, a dancer and a trail of sparkle (built-in), tricks, a record, the pair
  112-127  the tune thins, and stops          The credits, a swirl (built-in), the title on a lace, the eight whole, two skates on one hook

THE MOTIF is a figure eight, which one skate can't finish: half of it, two halves that miss, two that touch, one line. THE LEAD is the rose skate, hers; his is
turquoise, and it is going the other way until bar 80.
THE BALL never turns the same way twice: `ball` takes the next of SPINS each time. THE TITLE is written nine ways by `the_title(k)`, eight of them used.
COLOUR: rose (the laser's purple) is hers, turquoise (cyan) is his, white is light: lamps, wheels, laces. Three at most, but for PEAK to CALM.
TYPE: Futural on a baseline that can roll like a floor; Script for one short word. A frame with letters only ever bends: a word that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets four plain words through by digest. Pictures and times are the same without it.
Lines about bed and touch get a pillow, a reflection and a daydream. No size pulse anywhere.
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

TITLE = "BE YOUR GIRL"
ARTIST = "Teedra Moses"
AUDIO = "music/be-your-girl.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "be-your-girl-lyrics.txt"
DURATION = 268.12

BPM = 115.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.103
END = 128                                     # the file's last bar line; the loop has stopped by then
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "the lights go on"), (8, "verse 1: the bench"), (16, "drop 1: the bass"), (24, "chorus 1"), (32, "drop 2: the claps"), (40, "verse 2: next time"),
            (48, "chorus 2: kick only"), (52, "drop 3: bass back"), (56, "chorus 3"), (64, "haze: two beams"), (72, "bass alone"), (78, "hush"), (80, "drop 4: RAINBOW"),
            (88, "chorus 5"), (96, "drop 5: everybody skates"), (112, "last lap"), (120, "laces undone"))
DROPS = (16, 32, 52, 80, 96)
PEAK, CALM = 80, 88                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("be-your-girl")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {98: ("prog:animation_b:8", 8), 106: ("prog:animation_a:0", 8), 116: ("prog:animation_b:13", 6)}      # bar: (which of the projector's own, how many beats)
WORD = "BE YOUR GIRL"
SINGER, REMIXER = "TEEDRA MOSES", "KAYTRANADA"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
ROSE, TURQ, LAMP = "purple", "cyan", "white"  # hers, his, and the light: the laser's own purple is a hot rose
RINK = (ROSE, TURQ, LAMP)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2: next time' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song -----------------------------------------------

ONSETS = ((7, 3.6), (9, 0.55), (10, 0.25), (11, 0.5), (13, 1.6),
          (16, 0.2), (17, 0.55), (18, 0.25), (19, 0.5), (21, 2.25),
          (23, 3.3), (24, 2.25), (25, 3.4), (26, 2.25), (27, 3.3), (28, 1.6), (29, 2.2),
          (32, 0.2), (33, 0.55), (34, 0.35), (35, 0.6), (37, 2.25),
          (40, 0.15), (41, 0.6), (42, 0.25), (43, 0.5), (44, 3.6), (46, 3.6),
          (47, 3.4), (48, 2.25), (49, 3.3), (50, 2.25), (51, 3.3), (52, 1.65), (53, 2.25), (54, 0.25),
          (55, 3.4), (56, 2.25), (57, 3.6), (58, 2.25), (59, 3.4), (60, 1.65), (61, 2.25),
          (72, 2.25), (74, 1.95), (76, 1.65), (78, 0.1), (78, 3.1), (79, 2.15),
          (79, 3.2), (80, 2.25), (81, 3.4), (82, 1.9), (83, 3.4), (84, 1.65), (85, 2.25),
          (87, 3.4), (88, 1.9), (89, 3.4), (90, 2.25), (91, 3.4), (92, 1.7), (93, 2.7), (94, 1.9),
          (99, 4.0), (100, 3.4), (102, 0.2), (102, 3.4))
CALLS = tuple(i for i, (n, beat) in enumerate(ONSETS) if n % 2 and beat > 3.1 and n > 20 and n < 95)      # the backing voices: a call on the bar before each answer

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {2: (-1, "486ea46224d1"), 6: (4, "8f434346648f"), 9: (-1, "daecc0bd2864"), 24: (-1, "1c48f6310f1c")}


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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 hers (rose), 1 his (turquoise), 2 the light (white) --------

_arc, _all = icons.arc, icons.arrange


def _hrt(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0) -> list:
    """A heart, eleven points."""
    pts = [(0, -88), (-80, 2), (-92, 40), (-62, 76), (-26, 72), (0, 42), (26, 72), (62, 76), (92, 40), (80, 2), (0, -88)]
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [[x + s * (px * c - py * n), y + s * (px * n + py * c)] for px, py in pts]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _o(x: float, y: float, r: float, n: int = 6, start: float = 0) -> list:
    return _arc(x, y, r, r, start, start + 360, n)


def _glint(x: float, y: float, r: float) -> list:
    return [[[x - r, y], [x + r, y]], [[x, y - r], [x, y + r]]]


BOOT = [[-54, 88], [-8, 88], [0, 42], [20, 18], [60, 8], [82, -14], [82, -36], [-60, -36], [-60, 8], [-54, 88]]
SMALL = [[-54, 88], [-6, 88], [4, 30], [64, 6], [84, -36], [-60, -36], [-54, 88]]


def _boot(who: int = 0, x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, left: bool = False, detail: int = 2, spin: float = 0) -> list:
    """A roller skate, rolling to the right (or to the left). detail: 2 laces, plate and toe stop, 1 laces, 0 boot and wheels, -1 the wheels only dashes."""
    out = [(who, BOOT if detail == 2 else SMALL)]
    out += [(2, _o(wx, -66, 23, (5, 6, 8)[detail], spin) if detail >= 0 else [[wx - 14, -60], [wx + 14, -60]]) for wx in (-36, 56)]
    if detail == 2:
        out += [(2, [[-66, -36], [90, -36], [102, -52]]), (2, [[-2, 74], [-26, 66], [2, 52], [-20, 42], [10, 32], [-8, 20]])]
    if detail == 1:
        out += [(2, [[0, 74], [-26, 62], [4, 48], [-20, 34]])]
    return _all(out, scale=s, turn=turn, dx=x, dy=y, sx=-1 if left else 1)


def _skate(k: int = 0) -> list:
    """Her skate: 0 rolling, 1 up on its toe stop, 2 in the air, 3 a heart on its ankle, wheels smoking."""
    k %= 4
    if k == 0:
        return _boot(0, 8, 4, 0.96) + [(1, [[-100, y], [-72, y]]) for y in (30, 6, -18)]
    if k == 1:
        return _boot(0, -4, 12, 0.9, -24, spin=20) + [(1, _arc(60, -62, r, r, -10, 50, 3)) for r in (26, 40)] + [(1, [[-20, -98], [100, -98]])]
    if k == 2:
        return _boot(0, 0, 24, 0.82, 20, spin=30) + [(1, _arc(4, -92, w, 7, 0, 360, 8)) for w in (52,)] + [(1, [[x, -74], [x * 1.3, -58]]) for x in (-56, 62)]
    return _boot(0, 8, 4, 0.96, spin=10) + [(1, _hrt(-28, 0, 0.17)), (1, [[-100, -60], [-74, -76], [-98, -92]]), (1, [[-84, -50], [-60, -62]])]


def _ball(k: int = 0) -> list:
    """The mirror ball on its chain: 0 and 1 its tiles a step round, 2 low, throwing three beams."""
    k %= 3
    r, y = (76, 76, 58)[k], (-14, -14, 24)[k]
    out = [(2, _o(0, y, r, 16, 90)), (2, [[0, y + r], [0, 104]])]
    for h in ((-0.5, 0.0, 0.5), (-0.6, -0.12, 0.36), (-0.4, 0.3))[k]:
        w = r * math.sqrt(1 - h * h)
        out.append((1, [[-w, y + h * r], [-w * 0.5, y + h * r - 7], [w * 0.5, y + h * r - 7], [w, y + h * r]]))
    for a in ((-0.62, 0.0, 0.62), (-0.86, -0.32, 0.32, 0.86), (-0.5, 0.5))[k]:
        out.append((0, [[a * r * math.cos(t), y + r * math.sin(t)] for t in (math.pi * (0.5 - i / 6) for i in range(7))]))
    if k == 2:
        return out + [(0, [[-34, -34], [-92, -98]]), (2, [[0, -40], [0, -100]]), (1, [[34, -34], [92, -98]])]
    return out + [(2, s) for gx, gy in (((-88, 62),), ((90, 56),))[k] for s in _glint(gx, gy, 13)]


def _eight_curve(a: float, b: float, n: int, w: float = 96, h: float = 150, turn: float = 0) -> list:
    """A stretch of the figure eight, from a to b (0 to 2: the whole of it), starting at the right-hand end."""
    out = []
    for i in range(n + 1):
        t = math.pi * (a + (b - a) * i / n)
        d = 1 + math.sin(t) ** 2
        out.append([w * math.cos(t) / d, h * math.sin(t) * math.cos(t) / d])
    return [[p[0] * math.cos(turn) - p[1] * math.sin(turn), p[0] * math.sin(turn) + p[1] * math.cos(turn)] for p in out]


def _eight(k: int = 0) -> list:
    """THE MOTIF, a figure eight cut in the floor by two pairs of wheels: 0 hers alone, half of it, 1 the two halves missing each other, 2 touching, 3 one line, two strands."""
    k %= 4
    half = lambda side, n=13: _eight_curve(-0.5, 0.5, n) if side > 0 else _eight_curve(0.5, 1.5, n)      # noqa: E731
    skate = lambda who, x, y, left=False, s=0.3: _boot(who, x, y, s, left=left, detail=0)                 # noqa: E731
    if k == 0:
        return [(0, half(-1, 15))] + skate(0, -44, 72, s=0.36) + [(2, [[x, -y] for x, y in ((14, 0), (30, 0))]), (2, [[46, 0], [62, 0]]), (2, [[78, 0], [94, 0]])]
    if k == 1:
        return [(0, [[x - 6, y + 26] for x, y in half(-1)]), (1, [[x + 6, y - 26] for x, y in half(1)])] + skate(0, -58, 88) + skate(1, 58, -86 + 48, True)
    if k == 2:
        return [(0, half(-1)), (1, half(1))] + skate(0, -52, 72) + skate(1, 52, 72, True)
    return [(0, _eight_curve(0, 1, 15)), (1, _eight_curve(1, 2, 15))] + skate(0, -52, 74) + skate(1, 52, 74, True)


def _laces(k: int = 0) -> list:
    """Laces: 0 loose in their eyelets, 1 tied in a bow."""
    if k % 2 == 0:
        return [(2, [[s * 30, 60], [s * 44, -70]]) for s in (-1, 1)] + [(2, _o(s * (34 + 3 * i), 40 - 34 * i, 5, 4)) for i in range(3) for s in (-1, 1)] + \
            [(0, [[-34, 40], [37, 6], [-40, -28], [-20, -70], [-60, -92], [-92, -72]]), (0, [[34, 40], [-37, 6], [40, -28], [24, -66], [62, -96], [96, -78]])]
    return [(0, [[0, 6], [-30, 48], [-74, 62], [-96, 34], [-80, 4], [-40, -6], [0, 6]]), (0, [[0, 6], [30, 48], [74, 62], [96, 34], [80, 4], [40, -6], [0, 6]]),
            (0, [[-4, -4], [-22, -42], [-58, -74], [-52, -96]]), (0, [[4, -4], [22, -42], [58, -74], [52, -96]]), (2, _o(0, 2, 13, 6))]


def _seat() -> list:
    return [(2, [[-100, -44], [100, -44], [100, -56], [-100, -56], [-100, -44]]), (2, [[-78, -56], [-84, -98]]), (2, [[78, -56], [84, -98]])]


def _bench(k: int = 0) -> list:
    """A bench at the side of the rink: 0 his skate, and is the other place taken? 1 both of them on it."""
    if k % 2:
        return _seat() + _boot(0, -48, 4, 0.52, detail=1) + _boot(1, 50, 4, 0.52, left=True, detail=1)
    return _seat() + _boot(1, -48, 4, 0.52) + [(0, _arc(48, 48, 24, 24, 170, -60, 7) + [[48, 6]]), (0, [[48, -14], [48, -24]])]


CAP = [[-62, 0], [-58, 30], [-14, 48], [36, 38], [60, 10], [94, -2], [88, -12], [48, -8], [-62, 0]]


def _cap(k: int = 0) -> list:
    """A flat cap, raised politely: 0 on the skate's head, as it were, 1 lifted."""
    lift, turn = ((44, -4), (62, 22))[k % 2]
    return _boot(0, 0, -40, 0.6) + _all([(1, CAP), (2, [[-10, 48], [-6, 56], [4, 46]]), (2, [[-58, 8], [50, 10]])], scale=0.62, turn=turn, dx=-14 + 10 * (k % 2), dy=lift) + \
        ([(2, _arc(-14, 22, 40, 10, a, a + 50, 2)) for a in (20, 110)] if k % 2 else [])


def _globe(k: int = 0) -> list:
    """A globe in a paper crown, on two wheels; the second step it has gone round."""
    k %= 2
    out = [(1, _o(0, 2, 58, 14, 90)), (1, [[-58, 2], [-28, -8], [28, -8], [58, 2]])]
    out += [(1, [[a * math.cos(t), 2 + 58 * math.sin(t)] for t in (math.pi * (0.5 - i / 6) for i in range(7))]) for a in ((-30, 30), (-44, 6))[k]]
    out += [(0, [[-40, 56], [-48, 96], [-22, 76], [0, 100], [22, 76], [48, 96], [40, 56], [-40, 56]])]
    return out + [(2, _o(x, -78, 19, 7, 25 * k)) for x in (-34, 34)] + [(2, [[-44, -52], [44, -52]])]


def _moon(k: int = 0) -> list:
    """Her skate hung by its lace from a new moon, asleep; it swings."""
    k %= 2
    x, t = ((44, 10), (60, -12))[k]
    out = [(2, _arc(-14, 14, 82, 82, 62, 298, 13) + _arc(10, 14, 62, 74, 282, 78, 9)), (0, [[24, 86], [38, 50], [x - 14, 10]])]
    return out + _boot(0, x, -26, 0.46, t, detail=1) + [(1, [[a, b + r], [a + r, b + r], [a, b], [a + r, b]]) for a, b, r in (((74, 52, 12), (86, 78, 14)), ((72, 40, 14), (88, 72, 11)))[k]]


def _specs(k: int = 0) -> list:
    """A pair of round glasses: 0 a heart in each lens, one of each colour, 1 a wheel in each, turning."""
    k %= 2
    out = [(2, _o(s * 50, 0, 44, 12, 0 if s < 0 else 180)) for s in (-1, 1)] + [(2, [[-7, 4], [0, 12], [7, 4]])] + [(2, [[s * 92, 10], [s * 104, 34]]) for s in (-1, 1)]
    if k == 0:
        return out + [(0, _hrt(-50, 0, 0.27)), (1, _hrt(50, 0, 0.27))]
    return out + [(who, _o(s * 50, 0, 21, 8)) for who, s in ((0, -1), (1, 1))] + [(who, _ray(s * 50, 0, d, -21, 21)) for who, s in ((0, -1), (1, 1)) for d in (30, 120)]


def _lamp(k: int = 0) -> list:
    """A street lamp and his skate going by: 0 coming, 1 gone past it."""
    k %= 2
    out = [(2, [[-8, -96], [-8, 70], [6, 88], [34, 88]]), (2, [[18, 72], [30, 92], [46, 92], [56, 72], [18, 72]]), (2, [[-24, -96], [12, -96]])]
    out += [(2, [[24, 62], [8 - 8 * k, 20]]), (2, [[50, 62], [70, 20]])]
    return out + _boot(1, (-58, 62)[k], -58, 0.42) + [(1, [[x, y], [x + 16, y]]) for x, y in (((-104, -36), (-104, -56)), ((12, -36), (8, -56)))[k]]


def _hello(k: int = 0) -> list:
    """A speech bubble with an open palm in it, waving."""
    t = (12, -14)[k % 2]
    out = [(1, [[-70, -40], [-92, -20], [-92, 72], [-74, 90], [74, 90], [92, 72], [92, -20], [74, -40], [-18, -40], [-52, -84], [-46, -40], [-70, -40]])]
    return out + _all([(0, icons._hand(4))], scale=0.52, turn=t, dy=26) + \
        [(2, [[s * (62 + 6 * (k % 2)), 60], [s * (72 + 4 * (k % 2)), 36]]) for s in (-1, 1)]


def _shy(k: int = 0) -> list:
    """A tortoise on wheels: 0 out for a look, 1 tucked right in."""
    k %= 2
    out = [(1, _arc(-6, -30, 70, 84, 180, 0, 9) + [[-76, -30]]), (1, [[-44, 24], [-22, -2], [18, -2], [38, 26]]), (1, [[-22, -2], [-34, -30]]), (1, [[18, -2], [30, -30]])]
    out += [(2, _o(x, -66, 20, 8, 20 * k)) for x in (-42, 32)] + [(2, [[-62, -44], [54, -44]])]
    if k == 0:
        return out + [(0, [[62, -16], [80, 6], [80, 30], [92, 44], [108, 38], [110, 18], [98, 8], [94, -14], [66, -30]]), (0, [[94, 28], [100, 28]]), (0, [[-76, -26], [-94, -34], [-76, -36]])]
    return out + [(0, [[64, -30], [70, -16], [62, -4]]), (0, [[84, 20], [96, 32]]), (0, [[88, 4], [104, 6]]), (0, [[80, 36], [84, 50]])]


def _follow(k: int = 0) -> list:
    """A follow spot up in the corner: 0 its light lands beside her skate, 1 right on her."""
    k %= 2
    x = (-36, 34)[k]
    lamp = _all([(2, [[-24, 16], [18, 22], [18, -22], [-24, -16], [-24, 16]]), (2, [[18, 26], [18, -26]])], turn=(-58, -38)[k], dx=-78, dy=78)
    return lamp + [(2, [[-76, 54], [x - 56, -82]]), (2, [[-56, 68], [x + 60, -82]]), (2, _arc(x, -86, 60, 12, 0, 360, 10))] + _boot(0, 40, -40, 0.48) + \
        ([(1, _ray(40, -36, d, 58, 74)) for d in (20, 55, 90)] if k else [(1, [[84, 16], [84, -6]]), (1, [[84, -18], [84, -24]])])


def _can(k: int = 0) -> list:
    """A can of pop with a heart on it: 0 cold, 1 squashed flat, 2 a heart jumps out of it."""
    k %= 3
    if k == 0:
        return [(1, [[-44, 62], [-50, 50], [-50, -70], [-40, -84], [40, -84], [50, -70], [50, 50], [44, 62]]), (1, _arc(0, 62, 44, 11, 0, 360, 10)), (0, _hrt(0, -14, 0.33)), (2, [[-6, 62], [4, 66], [14, 62]]),
                *[(2, _o(x, y, 6, 5)) for x, y in ((-20, 86), (6, 98), (28, 84))]]
    out = [(1, [[-62, -34], [-46, -46], [-66, -58], [-48, -70], [-60, -84], [60, -84], [48, -70], [66, -58], [46, -46], [62, -34]]), (1, _arc(0, -34, 62, 13, 0, 360, 10))]
    if k == 1:
        return out + [(2, [[-14, 78], [-14, 26], [-32, 26], [0, -8], [32, 26], [14, 26], [14, 78], [-14, 78]]), (0, [[-94, -70], [-76, -62]]), (0, [[94, -70], [76, -62]]), (0, [[-90, -38], [-76, -42]]), (0, [[90, -38], [76, -42]])]
    return out + [(0, _hrt(0, 42, 0.52)), (2, [[-8, -28], [10, -20], [-8, -12], [8, -6]])] + [(2, _ray(0, 40, d, 62, 80)) for d in (10, 50, 130, 170)]


def _alone(k: int = 0) -> list:
    """The whole rink from above, empty but for one skate, a new moon in the window."""
    k %= 2
    x, y = ((-44, -22), (40, -44))[k]
    return [(1, _arc(0, -38, 100, 56, 0, 360, 18)), (1, _arc(0, -38, 44, 18, 0, 360, 9)), (2, _arc(62 - 10 * k, 72, 24, 24, 50, 300, 7) + _arc(72 - 10 * k, 74, 17, 21, 280, 80, 5))] + _boot(0, x, y + 18, 0.26, detail=0) + \
        [(2, s) for gx, gy in ((-70, 74), (-14 + 8 * k, 88)) for s in _glint(gx, gy, 7)]


def _moored(k: int = 0) -> list:
    """Her skate afloat in a harbour, its lace round a bollard; the tide lifts it."""
    k %= 2
    y = (0, 14)[k]
    sea = [[-40 + 20 * i, -62 + (12 if (i + k) % 2 else -4)] for i in range(8)]
    return [(2, [[-104, -96], [-104, -26], [-50, -26], [-50, -96]]), (1, [[-88, -26], [-88, 4], [-98, 10], [-94, 24], [-58, 24], [-54, 10], [-64, 4], [-64, -26]]), (1, sea), (1, [[p[0] * 0.8 + 16, p[1] - 26] for p in sea[1:7]]),
            (0, [[-66, 14], [-40, y - 8], [-10, y + 22], [16, y + 30]])] + _boot(0, 44, y, 0.6, (6, -6)[k], detail=0)


def _pillow(k: int = 0) -> list:
    """A pillow with a lace round its middle: 0 plump, 1 hugged tight."""
    k %= 2
    a = (58, 22)[k]
    side = [[-96, 60], [-50, 66], [0, a], [50, 66], [96, 60], [88, 0], [96, -60], [50, -66], [0, -a], [-50, -66], [-96, -60], [-88, 0], [-96, 60]]
    bow = [(0, [[0, 4], [-24, 26], [-36, 6], [0, 4], [24, 26], [36, 6], [0, 4]]), (0, [[0, a], [0, -a]])]
    return [(2, side)] + bow + [(1, [[s * 60, 30 * t], [s * 44, 14 * t]]) for s in (-1, 1) for t in (-1, 1)] + ([(1, _hrt(0, 82, 0.2))] if k else [(1, [[66, 82], [80, 82], [66, 98], [80, 98]])])


def _twin(k: int = 0) -> list:
    """Her skate and its own reflection in the polished floor; the floor ripples."""
    k %= 2
    up = _boot(0, 0, 50, 0.52, (0, -14)[k], detail=0)
    down = [(1 if role == 0 else role, [[x + (0, 5)[k], -y - 2] for x, y in s]) for role, s in _boot(0, 0, 50, 0.52, (0, -14)[k], detail=0)]
    return up + down + [(2, [[-100, 0], [-58, 0]]), (2, [[62, 0], [100, 0]])] + [(1, [[x, y], [x + 20, y + 5], [x + 40, y]]) for x, y in (((-98, -40), (58, -62)), ((-90, -66), (56, -34)))[k]]


def _daydream(k: int = 0) -> list:
    """Her skate with a thought over it: 0 his, on its own, 1 the two of them, close."""
    k %= 2
    cloud = _arc(-34, 44, 30, 30, 200, 80, 3) + _arc(14, 62, 34, 32, 150, 30, 3) + _arc(64, 42, 34, 30, 80, -60, 3) + _arc(22, 14, 40, 16, -30, -160, 3)
    out = [(2, cloud + [cloud[0]]), (2, _o(-46, -2, 7, 5))] + _boot(0, -62, -56, 0.4, detail=0)
    return out + (_boot(0, -4, 42, 0.26, detail=-1) + _boot(1, 48, 42, 0.26, left=True, detail=-1) if k else _boot(1, 20, 42, 0.36, left=True, detail=0)) + [(1, [[a, -92], [a + 22, -92]]) for a in ((-10, 30), (10, 56))[k]]


def _diary(k: int = 0) -> list:
    """A page of the calendar: 0 the days in rows, 1 one of them ringed with a heart."""
    k %= 2
    out = [(2, _rect(80, 82, 0, -10)), (2, [[-80, 36], [80, 36]])] + [(1, [[x, 60], [x, 88]]) for x in (-40, 0, 40)]
    days = [(x, y) for y in (12, -24, -60) for x in (-50, 0, 50)]
    if k == 0:
        return out + [(1, [[x - 10, y], [x + 10, y]]) for x, y in days] + [(0, _o(50, -60, 20, 7))]
    return out + [(1, [[x - 10, y], [x + 10, y]]) for x, y in days if (x, y) not in ((0, -24), (0, 12), (0, -60))] + [(0, _hrt(0, -22, 0.42)), (2, [[60, -92], [80, -72]])]


def _meet(k: int = 0) -> list:
    """The two of them on the floor: 0 far apart, 1 close, 2 toe to toe, a heart over them."""
    k %= 3
    d, s = ((66, 0.36), (54, 0.44), (50, 0.5))[k]
    out = _boot(0, -d, -20, s, detail=1) + _boot(1, d, -20, s, left=True, detail=1) + [(2, [[-104, -58], [104, -58]])]
    if k == 2:
        return out + [(0, _hrt(0, 60, 0.3))] + [(2, _ray(0, 60, a, 36, 48)) for a in (40, 140)]
    return out + ([(2, [[x, -16], [x + 12, -16]]) for x in (-22, 10)] if k == 0 else [(2, [[0, 40], [0, 70]]), (2, [[0, 20], [0, 26]])])


def _horn(k: int = 0) -> list:
    """A megaphone with something to say: hearts, more and bigger at the second step."""
    k %= 2
    out = _all([(1, [[-80, 14], [-20, 22], [44, 62], [44, -62], [-20, -22], [-80, -14], [-80, 14]]), (1, _arc(44, 0, 12, 62, 90, -90, 6)), (2, [[-40, -20], [-32, -56], [-12, -56], [-16, -24]])], scale=0.72, turn=14, dx=-38, dy=-10)
    return out + [(0, _hrt(x, y, s, t)) for x, y, s, t in ((((44, 32, 0.16, 0), (76, 56, 0.2, -10)), ((46, 10, 0.17, 0), (58, 66, 0.3, 12), (90, 10, 0.2, -14)))[k])]


def _chart(k: int = 0) -> list:
    """An optician's chart that has only one thing on it, smaller and smaller; then the pointer finds the last line."""
    k %= 2
    out = [(2, _rect(62, 92, -14, 0)), (0, _hrt(-14, 52, 0.3)), (1, _o(-38, 0, 13, 6)), (1, _o(10, 0, 13, 6))]
    if k == 0:
        return out + [(0, _hrt(x, -44, 0.1)) for x in (-44, -14, 16)] + [(1, [[64, 60], [92, 92]])]
    return out + [(0, [[x - 9, -44], [x + 9, -44]]) for x in (-44, -14, 16)] + [(1, [[24, -44], [98, -12]]), (0, _arc(-14, -44, 48, 16, 0, 360, 10))]


def _popcorn(k: int = 0) -> list:
    """A box of popcorn: 0 full, 1 pouring over, hearts among it."""
    k %= 2
    top = [[-56, 14], [-66, 36], [-44, 48], [-34, 66], [-10, 60], [8, 74], [28, 60], [50, 56], [62, 34], [54, 14]]
    out = [(1, [[-54, 14], [-38, -90], [38, -90], [54, 14], [-54, 14]])] + [(1, [[x, 14], [x * 0.7, -90]]) for x in (-20, 20)] + [(2, top)]
    if k == 0:
        return out + [(0, _hrt(0, 38, 0.17)), *[(2, _o(x, y, 7, 5)) for x, y in ((-30, 86), (34, 84))]]
    return out + [(0, _hrt(x, y, s, t)) for x, y, s, t in ((-60, 72, 0.17, 16), (0, 92, 0.2, 0), (62, 74, 0.17, -16))] + [(2, _o(x, y, 7, 5)) for x, y in ((-82, 8), (84, 0))]


def _cart(k: int = 0) -> list:
    """A heart on wheels: 0 rolling along, 1 flat out, 2 two hearts on one axle."""
    k %= 3
    if k == 2:
        return [(0, _hrt(-42, 22, 0.52, 12)), (1, _hrt(42, 22, 0.52, -12)), (2, [[-62, -40], [62, -40]])] + [(2, _o(x, -66, 24, 9)) for x in (-46, 46)] + [(2, _ray(x, -66, d, -24, 24)) for x in (-46, 46) for d in (20, 110)]
    t = (0, -16)[k]
    out = [(0, _hrt(0, 18 + 6 * k, 0.8, t)), (2, [[-46, -54], [46, -54]])] + [(2, _o(x, -76, 21, 9)) for x in (-32, 32)]
    return out + ([(1, [[-100, y], [-100 + w, y]]) for y, w in ((40, 26), (6, 34), (-28, 26), (-70, 30))] if k else [(1, [[-34, 56], [-54, 40], [-54, 18]]), (1, [[-96, -98], [96, -98]])])


def _palm(k: int = 0) -> list:
    """An open palm held out: 0 empty, 1 a heart in it, beating."""
    k %= 2
    out = _all([(2, icons._hand(4))], scale=0.98, dy=-2)
    return out + ([(0, _hrt(4, -34, 0.3))] + [(1, [[s * 86, 60], [s * 100, 74]]) for s in (-1, 1)] + [(1, [[s * 90, 30], [s * 106, 32]]) for s in (-1, 1)] if k else
                  [(1, [[-14, -40], [22, -40]]), (1, [[-10, -22], [24, -16]])])


def _magnet(k: int = 0) -> list:
    """A horseshoe magnet and his skate: 0 it feels the pull, 1 caught."""
    k %= 2
    shoe = _all([(0, _arc(0, 0, 52, 52, 90, 270, 8) + [[44, -52], [44, -24]] + _arc(0, 0, 24, 24, 270, 90, 5) + [[44, 24], [44, 52], [0, 52]]), (2, [[26, 52], [26, 24]]), (2, [[26, -24], [26, -52]])], scale=0.86, dx=-54, dy=6)
    x = (62, 34)[k]
    return shoe + _boot(1, x, 4, 0.46, (0, 14)[k], left=True, detail=0) + ([(2, [[-6, y], [6, y + 8], [18, y]]) for y in (40, 4, -32)] if k == 0 else [(2, _ray(34, 6, d, 56, 72)) for d in (-40, 0, 40, 80)])


def _bulbs(k: int = 0) -> list:
    """A sign with bulbs all round it, an arrow, pointing down at her skate: every other bulb lit in turn."""
    k %= 2
    ring = [(-78, 84), (-26, 84), (26, 84), (78, 84), (78, 40), (30, 34), (0, 8), (-30, 34), (-78, 40)]
    out = [(1, [[-92, 98], [92, 98], [92, 28], [44, 28], [0, -10], [-44, 28], [-92, 28], [-92, 98]]), (1, [[-58, 66], [58, 66]]), (1, [[-34, 50], [34, 50]])]
    return out + [(2, _o(x, y, 6, 4)) for i, (x, y) in enumerate(ring) if i % 2 == k] + _boot(0, 0, -54, 0.44, detail=0)


def _legs(*wheels) -> list:
    """Four little wheels under two feet: [(x, y, tilt)]."""
    return [(2, _o(x + dx * math.cos(math.radians(t)), y - 9 + dx * math.sin(math.radians(t)), 7, 5)) for x, y, t in wheels for dx in (-9, 11)]


def _skater(k: int = 0) -> list:
    """Someone on skates: 0 gliding, arms wide, 1 one leg out behind, 2 down low, one leg out in front, 3 a spin, arms up."""
    k %= 4
    if k == 0:
        return [(0, _o(10, 74, 15, 8)), (0, [[8, 58], [-4, 0], [-28, -36], [-34, -78]]), (0, [[-4, 0], [28, -30], [34, -76]]), (0, [[-60, 22], [6, 44], [66, 40]]), *_legs((-32, -80, 0), (36, -78, 0)), (1, [[-92, 0], [-62, 0]]), (1, [[-92, -30], [-54, -30]])]
    if k == 1:
        return [(0, _o(56, 56, 15, 8)), (0, [[44, 44], [-4, 16], [-52, 38], [-92, 52]]), (0, [[-4, 16], [10, -26], [2, -76]]), (0, [[96, 24], [36, 38], [0, 70], [-26, 88]]), *_legs((4, -78, 0), (-94, 60, -60)), (1, _arc(2, -96, 60, 5, 180, 360, 5))]
    if k == 2:
        return [(0, _o(-6, 40, 15, 8)), (0, [[-10, 24], [-30, -28], [6, -26], [-14, -76]]), (0, [[-30, -28], [20, -34], [80, -46]]), (0, [[-14, 12], [26, 4], [62, 14]]), *_legs((-12, -78, 0), (88, -48, 50)), (1, [[-96, -40], [-62, -40]]), (1, [[-96, -66], [-52, -66]])]
    return [(0, _o(0, 48, 15, 8)), (0, [[0, 32], [0, -14], [-6, -76]]), (0, [[0, -14], [26, -34], [6, -52]]), (0, [[-56, 86], [-34, 46], [0, 26], [34, 46], [56, 86]]), *_legs((-4, -78, 0), (14, -52, -30)), (1, _arc(0, -4, 60, 16, 150, 390, 8)), (1, _arc(0, -88, 50, 9, 160, 380, 6))]


def _pair(k: int = 0) -> list:
    """The two of them, in person: 0 reaching, 1 hand in hand, 2 one turning under the other's arm, 3 leaning out, a whole wheel between them."""
    k %= 4

    def one(who, x, lean, hand, free, legs, y=0):
        neck, hip = (x + lean, 36 + y), (x, -10 + y)
        return [(who, _o(neck[0] + lean * 0.4, 58 + y, 14, 7)), (who, [hand, list(neck), free]), (who, [list(neck), list(hip), [x + legs[0], -76 + y]]), (who, [list(hip), [x + legs[1], -76 + y]]), *[(2, _o(x + f, -87 + y, 9, 5)) for f in legs]]
    if k == 0:
        return one(0, -56, 6, [-14, 28], [-96, 20], (-16, 16)) + one(1, 56, -6, [14, 28], [96, 20], (-16, 16))
    if k == 1:
        return one(0, -44, 8, [0, 6], [-90, 50], (-30, 14)) + one(1, 44, 8, [0, 6], [92, 52], (-16, 28)) + [(2, [[-100, -98], [100, -98]])]
    if k == 2:
        return one(0, -42, 0, [4, 78], [-66, -2], (-6, 14), -6) + one(1, 44, -4, [4, 78], [84, 14], (-18, 18)) + [(2, _arc(-42, -34, 40, 10, 180, 400, 7))]
    return one(0, -40, -22, [0, 20], [-100, 8], (4, 28)) + one(1, 40, 22, [0, 20], [100, 8], (-28, -4)) + [(2, _arc(0, -92, 100, 8, 190, 350, 5))]


def _train(k: int = 0) -> list:
    """Three of them in a line, hands on shoulders, kicking the same way, then the other."""
    d = (-1, 1)[k % 2]
    out = []
    for i, x in enumerate((-64, 0, 64)):
        y, who = (8 if (i + k) % 2 else 0), i % 2
        out += [(who, _o(x, 56 + y, 14, 5, -90)), (who, [[x + (50 if i < 2 else 34), (34 if i < 2 else 54) + y], [x, 36 + y], [x, -10 + y], [x - 6 * d, -74]]), (who, [[x, -10 + y], [x + 14 * d, -36], [x + 34 * d, -50]]),
                (2, _o(x - 6 * d, -84, 9, 4)), (2, _o(x + 40 * d, -56, 9, 4))]
    return out


def _record(k: int = 0) -> list:
    """A record with a heart for a label, the arm on it."""
    k %= 2
    return [(1, _o(-14, 0, 80, 18)), (1, _arc(-14, 0, 58, 58, (20, 110)[k], (150, 240)[k], 6)), (1, _arc(-14, 0, 58, 58, (200, 290)[k], (330, 420)[k], 6)), (0, _hrt(-14, 2, 0.26, (0, 90)[k])),
            (2, [[86, 88], [80, 20], [(44, 34)[k], (-28, -14)[k]]]), (2, _o(86, 88, 11, 6)), (2, _o(-14, 2, 3, 3))]


def _hook(k: int = 0) -> list:
    """The two skates hung up together by their laces; they swing in and out."""
    t = (0, 16)[k % 2]
    out = [(2, [[-16, 98], [16, 98]]), (2, [[0, 98], [0, 78], [10, 72]])]
    return out + [(0, [[0, 76], [-30 - t, 30]]), (1, [[0, 76], [30 + t, 30]])] + _boot(0, -42 - t * 1.3, -22, 0.5, -t - 6, left=True, detail=1) + _boot(1, 42 + t * 1.3, -22, 0.5, t + 6, detail=1)


def _slush(k: int = 0) -> list:
    """One cup of slush, two straws, one of each colour; the level goes down."""
    k %= 2
    y = (26, -24)[k]
    w = 44 + 0.14 * y
    return [(2, [[-52, 48], [-36, -90], [36, -90], [52, 48], [-52, 48]]), (2, [[-w, y], [-w / 2, y + 9], [0, y], [w / 2, y + 9], [w, y]]), (0, [[-8, -60], [-30, 74], [-66, 96]]), (1, [[8, -60], [30, 74], [66, 96]])] + \
        ([(0, _hrt(0, 84, 0.18)), (2, [[-12, -50], [-4, -50]]), (2, [[4, -66], [12, -66]])] if k else [(2, _arc(0, 48, 52, 34, 180, 0, 7)), (2, [[-20, -30], [-10, -20]]), (2, [[14, -44], [22, -34]])])


def _plane(k: int = 0) -> list:
    """A paper plane with a heart on its wing: 0 thrown, 1 straight past him, and he has not looked."""
    k %= 2
    dart = [(2, [[-70, 22], [72, 0], [-30, -34], [-70, 22]]), (2, [[72, 0], [-44, -10], [-30, -34]]), (0, _hrt(-20, 2, 0.12, 20))]
    x, y, t, s = ((-34, 34, 16, 0.86), (50, 62, 6, 0.6))[k]
    trail = [[-100, -30], [-90, -6], [-84, 14]] if k == 0 else [[-100, 6], [-70, 34], [-40, 26], [-34, 52], [0, 58]]
    return _all(dart, scale=s, turn=t, dx=x, dy=y) + [(0, trail)] + _boot(1, (62, 6)[k], -52, 0.46) + [(1, [[-104 + 14 * k, -96], [-40, -96]])]


def _notice(k: int = 0) -> list:
    """His skate: 0 going the other way, hers behind it, 1 it has turned round."""
    k %= 2
    if k == 0:
        return _boot(1, 40, -10, 0.62) + _boot(0, -64, -34, 0.36, detail=0) + [(1, [[x, y], [x + 18, y]]) for x, y in ((-34, 20), (-30, 0))]
    return _boot(1, 46, -10, 0.64, 6, left=True, detail=1) + _boot(0, -66, -34, 0.38, detail=0) + [(2, _ray(40, 56, d, 14, 34)) for d in (60, 90, 120, 150)] + [(0, _hrt(-66, 34, 0.16))]


MINE = {"rink_skate": (_skate, 4, {11: 150}, "a rose roller skate: rolling, on its toe, in the air, a heart on its ankle", 3, {"love", "sport"}),
        "rink_ball": (_ball, 3, {8: 160}, "a mirror ball, its tiles going round", 3, {"party", "dance"}),
        "rink_eight": (_eight, 4, {11: 130}, "a figure eight cut by two skates: half of it, missed, touching, whole", 3, {"love", "story"}),
        "rink_laces": (_laces, 2, {11: 150}, "laces, loose and then in a bow", 2, {"fashion"}),
        "rink_bench": (_bench, 2, {11: 120}, "a bench for two skates", 1, {"love", "story"}),
        "rink_cap": (_cap, 2, {11: 130}, "a flat cap, raised over a skate", 2, {"playful"}),
        "rink_globe": (_globe, 2, {11: 150}, "a globe in a paper crown, on wheels", 2, {"playful", "love"}),
        "rink_moon": (_moon, 2, {11: 130}, "a skate asleep, hung from the moon", 1, {"calm", "night"}),
        "rink_specs": (_specs, 2, {11: 150}, "round glasses with hearts for eyes, then wheels", 2, {"playful", "love"}),
        "rink_lamp": (_lamp, 2, {11: 120}, "a skate rolling past a street lamp", 2, {"story"}),
        "rink_hello": (_hello, 2, {11: 150}, "a speech bubble with a palm waving in it", 2, {"playful"}),
        "rink_shy": (_shy, 2, {11: 130}, "a tortoise on wheels, out and then tucked in", 2, {"animal", "playful"}),
        "rink_follow": (_follow, 2, {11: 120}, "a follow spot that finds a skate", 3, {"party", "story"}),
        "rink_can": (_can, 3, {11: 160}, "a can of pop, squashed, and a heart out of it", 3, {"playful", "love"}),
        "rink_alone": (_alone, 2, {11: 110}, "an empty rink at night, one skate on it", 1, {"night", "story"}),
        "rink_moored": (_moored, 2, {11: 140}, "a skate moored in a harbour", 2, {"love", "story"}),
        "rink_pillow": (_pillow, 2, {11: 130}, "a pillow hugged by a lace", 1, {"night", "love"}),
        "rink_twin": (_twin, 2, {11: 140}, "a skate and its reflection", 2, {"story"}),
        "rink_daydream": (_daydream, 2, {11: 120}, "a skate thinking of another", 2, {"love", "story"}),
        "rink_diary": (_diary, 2, {11: 150}, "a calendar, a day ringed with a heart", 2, {"time", "love"}),
        "rink_meet": (_meet, 3, {11: 130}, "two skates rolling up to each other", 3, {"love", "story"}),
        "rink_horn": (_horn, 2, {11: 170}, "a megaphone with hearts coming out", 3, {"love", "music"}),
        "rink_chart": (_chart, 2, {11: 140}, "an optician's chart of hearts", 2, {"playful"}),
        "rink_popcorn": (_popcorn, 2, {11: 150}, "popcorn with hearts in it, pouring over", 3, {"food", "playful"}),
        "rink_cart": (_cart, 3, {11: 150}, "a heart on wheels, then two on one axle", 3, {"love"}),
        "rink_palm": (_palm, 2, {11: 130}, "an open palm, then a heart in it", 2, {"love"}),
        "rink_magnet": (_magnet, 2, {11: 170}, "a magnet that catches a skate", 3, {"love", "playful"}),
        "rink_bulbs": (_bulbs, 2, {11: 110}, "a bulb sign pointing at a skate", 3, {"party"}),
        "rink_skater": (_skater, 4, {11: 175}, "someone on roller skates: a glide, a leg out, down low, a spin", 4, {"dance", "sport"}),
        "rink_pair": (_pair, 4, {11: 170}, "two people skating together", 4, {"dance", "love"}),
        "rink_train": (_train, 2, {11: 180}, "three skaters in a line", 4, {"dance", "party"}),
        "rink_record": (_record, 2, {11: 150}, "a record with a heart on its label", 3, {"music"}),
        "rink_hook": (_hook, 2, {11: 120}, "two skates hung up together", 1, {"love", "calm"}),
        "rink_slush": (_slush, 2, {11: 130}, "one cup, two straws", 2, {"food", "love"}),
        "rink_plane": (_plane, 2, {11: 140}, "a paper plane that flies past a skate", 3, {"love", "story"}),
        "rink_notice": (_notice, 2, {11: 140}, "a skate going away, then turning round", 4, {"love", "story"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural on a baseline that rolls like a floor, Script when the word is short; and the ways the title is written ---------------

def lettered(text: str, color, height: float, width: float, budget: int, x: float = 0, y: float = 0, roll=None, font: str = "Futural") -> list[list[int]]:
    """A word of half-width `width`, its letters (which take the colours in turn if there are several) riding on the curve `roll(x)`."""
    colors = (color,) if isinstance(color, str) else color
    glyphs = m.glyph_strokes(text, font, height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            centre = sum(p[0] for s in g for p in s) / sum(len(s) for s in g)
            lift = roll((centre - mid) * k + x) if roll else 0
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y + lift] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _round(text: str, color: str, r: float, start: float, sweep: float, height: float, budget: int, y: float = 0) -> list[list[int]]:
    """A word written round the rim of a wheel, over the top: from `start` degrees, `sweep` of them to the right."""
    glyphs = [g for g in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)]
    out, n = [], len(glyphs)
    for i, g in enumerate(glyphs):
        if not g:
            continue
        xs, a = [p[0] for s in g for p in s], math.radians(start - sweep * i / (n - 1))
        mid, c, d = (max(xs) + min(xs)) / 2, math.cos(a - math.pi / 2), math.sin(a - math.pi / 2)
        out += art.to_points([[[r * math.cos(a) + (p[0] - mid) * c - p[1] * d, y + r * math.sin(a) + (p[0] - mid) * d + p[1] * c] for p in s] for s in g], art.COLORS[color], steps=2)
    return m.hard_fit(out, budget)


FIRST, LAST = WORD.rsplit(" ", 1)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is sung: (points, motion, how)."""
    k %= 9
    if k == 0:          # the rink's scoreboard
        board = _lines([_rect(332, 236)], TURQ)
        n = room - len(board)
        return board + lettered(FIRST, LAMP, 150, 270, round(n * 0.62), 0, 112) + lettered(LAST, ROSE, 210, 230, round(n * 0.38), 0, -96), {11: 110}, "on the scoreboard"
    if k == 1:          # in script, the last word large, over the line two wheels have cut
        n = room - 14
        cut = _lines([[[-330 + 66 * i, -262 + (22 if i % 2 else -14)] for i in range(11)]], TURQ)
        return lettered(FIRST, LAMP, 120, 230, round(n * 0.52), 0, 205) + lettered(LAST.title(), ROSE, 330, 270, round(n * 0.48), 0, -30, font="Script") + cut, {11: 120}, "the last word in script, over a cut line"
    if k == 2:          # round the rim of a wheel
        rim = _lines([_arc(0, -96, 158, 158, 0, 360, 14)], TURQ)
        n = room - len(rim)
        return rim + _round(FIRST, LAMP, 252, 168, 156, 100, round(n * 0.62), -96) + lettered(LAST, ROSE, 120, 118, round(n * 0.38), 0, -96), {11: 105}, "round the rim of a wheel"
    if k == 3:          # whispered: small and level, one lace under it
        return lettered(WORD, TURQ, 105, 300, room - 10, 0, 20) + _lines([[[-300, -96], [-120, -110], [60, -92], [220, -112], [300, -90], [318, -120]]], ROSE), {11: 105}, "whispered, a lace under it"
    if k == 4:          # the peak: every colour
        rays = _lines([_ray(0, 0, d, 268, 330) for d in (62, 76, 90, 104, 118, -62, -76, -90, -104, -118)], "yellow")
        n = room - len(rays)
        return lettered(FIRST, SIX, 160, 300, round(n * 0.64), 0, 118) + lettered(LAST, SIX[2:] + SIX[:2], 190, 240, round(n * 0.36), 0, -112) + rays, {11: 120}, "in every colour, rays above and below"
    if k == 5:          # rolling over the humps
        hump = lambda x: 62 * math.cos(x / 95)                                                              # noqa: E731
        floor = _lines([[[x, -118 + hump(x)] for x in range(-330, 331, 44)]], LAMP)
        return lettered(WORD, ROSE, 135, 318, room - len(floor), 0, 34, hump) + floor, {11: 130}, "rolling over the humps"
    if k == 6:          # hers and his, a skate at each side of the last word
        n = room - 40
        sides = icons.render(_boot(0, detail=0), RINK, 78, -262, -130) + icons.render(_boot(1, left=True, detail=0), RINK, 78, 262, -130)
        return lettered(FIRST, LAMP, 170, 300, round(n * 0.62), 0, 130) + lettered(LAST, (ROSE, TURQ), 200, 160, round(n * 0.38), 0, -120) + sides, {11: 125}, "a skate either side"
    if k == 7:          # lit from a corner by a follow spot
        spot = _lines([[[-335, 330], [-300, -210]], [[-335, 330], [325, 40]], _arc(20, -90, 318, 176, 0, 360, 14)], TURQ)
        n = room - len(spot)
        return lettered(FIRST, LAMP, 110, 190, round(n * 0.62), 20, -20) + lettered(LAST, ROSE, 150, 160, round(n * 0.38), 20, -170) + spot, {11: 115}, "in a follow spot"
    sag = lambda x: 90 * (x / 320) ** 2                                                                     # noqa: E731
    lace = _lines([[[x, 96 + sag(x)] for x in range(-330, 331, 60)], *[[[s * 330, 186], [s * 300, 230], [s * 338, 262]] for s in (-1, 1)]], TURQ)
    return lettered(WORD, (ROSE, LAMP), 130, 300, room - len(lace), 0, 0, sag) + lace, {11: 110}, "pegged along a lace"


# --- the lists: the projector plays the drum part itself -----------------------------------------------------------------------------------

BASS = (0, 1.63, 2.63, 3.37, 4.14, 4.89, 5.64, 6.08, 6.82, 7.32, 7.83)             # beats into the two-bar loop: the bass line
NOTES = (0, 0, 0, 0, 1, 1, 1, 2, 3, 3, 1)                                           # and which note each is, from the lowest up
HATS = (0.79, 1.53, 1.78, 2.54, 3.29, 4.79, 5.54, 5.79, 6.54, 7.28, 7.52)          # the open hats, late on purpose: this is the swing
CLAPS = (1, 3, 5, 7)
KICKS = (0, 2, 4, 6)                                                                # the kick is on all eight; the claps take the odd ones
BOUNCE = tuple(sorted((*KICKS, 0.79, 1.63, 2.54, 3.37, 4.79, 5.64, 6.54, 7.32, 7.83)))    # what a list steps on in a full bar


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def hits(n: float, beat: float, beats: float, part: tuple = BOUNCE) -> list[tuple[float, bool]]:
    """The measured hits from bar n + beat: (beats from there, is it a clap). The loop is two bars long and starts on even bars."""
    start = (4 if int(n) % 2 else 0) + beat
    every = sorted({round((b - start) % 8, 3) for b in (*part, *CLAPS) if (b - start) % 8 < beats - 0.12})
    if not every or every[0] > 0.05:
        every = [0, *[b for b in every if b > 0.19]]
    return [(b, any(abs((b + start) % 8 - c) < 0.03 for c in CLAPS)) for b in every]


def groove(kick, clap, n: float, beat: float, beats: float, part: tuple = BOUNCE) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick, hat or bass note of `part`, `clap(i)` on every clap."""
    on = hits(n, beat, beats, part)
    return struck(tuple(b for b, _ in on), [clap(i) if c else kick(i) for i, (_, c) in enumerate(on)], beats)


def wheels(a, b, k):
    """Wheels rolling across the floor, a size a hit; the clap throws sparks."""
    return (lambda i: m.spec((m.RING, m.SAW_RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(20, 110, 60, 150)[i % 4], rotate=(236, 170)[i % 2], hmove=(232, 217)[i % 2])), \
        lambda i: m.spec(m.STAR12, color=b, rotate=246, zoom=200)


def eights(a, b, k):
    """Two rings going round each other, one of each colour: an eight in the air."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING)[(i + k) % 2], "arcs", color=(a, b)[i % 2], size=(90, 70)[i % 2], hmove=(222, 238)[i % 2], vmove=(240, 224)[i % 2])), \
        lambda i: m.spec(m.TREFOIL, color=b, rotate=(240, 176)[k % 2])


def tiles(a, b, k):
    """The ball's tiles: squares catching the light one after another."""
    return (lambda i: m.spec((m.DIAMOND, m.BOX, m.OCTAGON)[(i + k) % 3], color=(a, b)[i % 3 == 2], size=(0, 90, 40, 130)[i % 4], rotate=(228, 164)[i % 2], vflip=(0, 190)[i % 2])), \
        lambda i: m.spec(m.STAR8, color=b, rotate=242)


def lanes(a, b, k):
    """The floorboards running under the wheels."""
    return (lambda i: m.spec((m.RAILS, m.BARS, m.SIDES)[(i + k) % 3], color=a, vmove=(244, 0, 0)[(i + k) % 3], hmove=(0, 244, 236)[(i + k) % 3], rotate=(64, 58)[i % 2], zoom=(0, 180)[i % 2])), \
        lambda i: m.spec(m.X, color=b, rotate=240, zoom=190)


def strides(a, b, k):
    """Push, glide, push: a stroke to the left, a stroke to the right."""
    return (lambda i: m.spec((m.DIAG, m.VEE)[(i + k) % 2], color=(a, b)[i % 2], rotate=(48, 16)[i % 2], hmove=(240, 226)[i % 2], size=(0, 40)[i % 2])), lambda i: m.spec(m.DASH, color=b, rotate=244)


def lacing(a, b, k):
    """Laces going over and under, pulled tight on the clap."""
    return (lambda i: m.spec((m.X, m.ZIGZAG, m.HOURGLASS)[(i + k) % 3], color=a, rotate=(64, 32)[i % 2], vmove=(236, 220)[i % 2], size=(0, 70)[i % 2])), lambda i: m.spec(m.LINE, color=b, rotate=248, vmove=214)


def turns(a, b, k):
    """A spin on the spot: spirals one way and then the other."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL)[(i + k) % 2], "arcs", color=a, rotate=(248, 172)[i % 2], zoom=(0, 190)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=240)


def spots(a, b, k):
    """Follow spots crossing: fans swung from side to side."""
    return (lambda i: m.spec((m.FAN5, m.Y3, m.VEE)[(i + k) % 3], color=(a, b)[i % 2], rotate=(216, 152)[i % 2], hmove=(232, 214)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=246)


def petals(a, b, k):
    """The skirt of a coat in a spin, opening and closing."""
    return (lambda i: m.spec((m.PETALS, m.BLOOM, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 1], rotate=(238, 160)[i % 2], size=(0, 50)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=246)


def scatter(a, b, k):
    """The ball's light thrown all over the walls."""
    return (lambda i: m.spec((m.SHARDS, m.WEDGES, m.STAR12)[(i + k) % 3], color=(a, b)[i % 2], rotate=(230, 156)[i % 2], hmove=(0, 226)[i % 2], vmove=(222, 0)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=205)


def bends(a, b, k):
    """Leaning into the bend at the end of the rink."""
    return (lambda i: m.spec((m.ARCHES, m.ARCH, m.SINE)[(i + k) % 3], "arcs", color=a, rotate=(230, 158)[i % 2], hmove=(226, 0)[i % 2], size=(0, 40)[i % 2])), lambda i: m.spec(m.BLADES, color=b, rotate=242)


LISTS = {f.__name__: f for f in (wheels, eights, tiles, lanes, strides, lacing, turns, spots, petals, scatter, bends)}
SPINS = ({8: 150}, {6: 146}, {7: 160}, {11: 150}, {8: 206}, {8: 178, 11: 100}, {6: 170}, {7: 184})     # the ball: never the same way twice


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rails":
        return points + m.sheets((-326, 326), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 276, 335)
    if frame == "lane":                         # the floor running away under it
        return points + m.segs([((-335, -330), (-190, -120)), ((335, -330), (190, -120)), ((-335, 330), (-190, 120)), ((335, 330), (190, 120))], color)
    return points


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles, self.balls, self.rainbow = table, [], 0, 0, False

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

    def icon(self, n: float, beat: float, name: str, k: int, what: str, line: int | None = None, motion_: dict | None = None, frame: str = "", size: float = 290,
             word: bool = False, colors: tuple = RINK):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        name = f"rink_{name}"
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        colors = SIX if self.rainbow else colors
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 118, **how)
            low = lettered(said, colors[2], 125, min(290, 56 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -212)
            return self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        return self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 0.92 if frame == "lane" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}:{k}")

    def ball(self, n: float, beat: float, k: int, what: str, frame: str = "", line: int | None = None):
        """The mirror ball, turning a way it has not turned before."""
        self.icon(n, beat, "ball", k, f"The mirror ball: {what}", line, SPINS[self.balls], frame, 285)
        self.balls += 1

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, part: tuple = BOUNCE):
        """One of LISTS, on the drums."""
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, n, beat, beats, part)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def bassline(self, n: float, beat: float, beats: float, a: int, b: int, k: int = 0):
        """The bass on its own: a wheel for every note, bigger as the note goes up; the clap a flash."""
        on = hits(n, beat, beats, BASS)
        start = (4 if int(n) % 2 else 0) + beat
        note = lambda h: NOTES[min(range(len(BASS)), key=lambda j: abs((h + start) % 8 - BASS[j]))]      # noqa: E731
        specs = [m.spec(m.STAR12, color=b, rotate=238) if clap else
                 m.spec((m.RING, m.WAVY_RING, m.SAW_RING, m.SUN)[note(h)], "arcs", color=a, size=(150, 100, 50, 0)[note(h)], rotate=(222, 158)[(i + k) % 2], hmove=(226, 0)[i % 2], vmove=(0, 226)[i % 2]) for i, (h, clap) in enumerate(on)]
        self.play(n, beat, struck(tuple(h for h, _ in on), specs, beats), "The bass line, a wheel a note", "list:bassline")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        own = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_ or own, line, f"haze:{name}")

    def tracks(self, n: float, beat: float, one: tuple, two: tuple | None, what: str, motion_: dict, line: int | None = None, look: str = "tracks"):
        """Hers and his as two long beams, given by their ends."""
        self.pic(n, beat, f"Haze: {what}", m.segs([one], ROSE) + (m.segs([two], TURQ) if two else []), motion_, line, look)

    def call(self, n: float, beat: float, line: int, k: int):
        """A backing voice: two follow spots swing in from the corners, another way every time."""
        x = (-120, 60, 180, -30, 130, -190)[k % 6]
        y = 335 if k % 2 == 0 else -335
        colors = (ROSE, TURQ) if k % 4 < 2 else (LAMP, ROSE)
        cone = [m.segs([((s * 335, y), (x + s * 40, -y)), ((s * 335, y), (x - s * 90, -y))], c) for s, c in zip((-1, 1), SIX[k % 5:] if self.rainbow else colors)]
        self.pic(n, beat, "Haze: the call: two follow spots swing in", cone[0] + cone[1], ({8: 178}, {11: 170}, {11: 215}, {8: 205}, {11: 200}, {8: 190})[k % 6], line, f"call:{k % 6}")

    def geo(self, n: float, beat: float, name: str, colors: tuple, what: str, motion_: dict, line: int | None = None):
        """A curve from the library."""
        from ..library import get
        cue = get(f"geo:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        self.pic(n, beat, what, cue.points, motion_, line, f"geo:{name}", least=0.6)

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        """The title as it is sung, written another way."""
        points, motion_, how = the_title(k, min(136, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", WORD)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drums."""
        on = [b for b, _ in hits(n, 0, beats)]
        scenes = struck(tuple(on), [specs[i % len(specs)] for i in range(len(on))], beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


W, R, C = m.WHITE, m.VIOLET, m.CYAN           # the lists' own white, rose and turquoise


def _lights_on(s: Score) -> None:
    """Bars 0-7: a kick and nothing under it. The rink opens: wheels, laces, the ball comes down, one skate cuts half an eight."""
    s.dark(-1.2, "dark")
    s.beams(0, 0, "wheels", R, W, 4, 0, KICKS)
    s.icon(1, 0.6, "laces", 0, "Laces, loose")
    s.icon(1, 2.8, "laces", 1, "Laces, tied")
    s.beams(2, 1, "lacing", R, W, 3, 0, KICKS)
    s.ball(3, 0, 0, "it comes down on its chain")
    s.ball(3, 2.4, 1, "its tiles go round")
    s.beams(4, 0.6, "tiles", W, C, 3.4, 0, KICKS)
    s.icon(5, 0, "skate", 0, "The lead: a rose skate rolls on")
    s.icon(5, 2, "skate", 1, "It stops on its toe")
    s.beams(6, 0, "strides", R, W, 2, 0, KICKS)
    s.icon(6, 2, "eight", 0, "THE EIGHT: half of one, and nobody to do the rest")
    s.beams(7, 1, "bends", W, R, 3, 1, KICKS)


def _verse_one(s: Score) -> None:
    """Bars 8-15: verse 1, still no bass. A thing for every line; the turquoise skate is always going the other way."""
    s.icon(8, 0.5, "bench", 0, "His skate on the bench: is the other place taken?", 0)
    s.icon(8, 2.6, "notice", 0, "He rolls off, the other way", 0)
    s.icon(9, 1.3, "cap", 0, "A flat cap over her skate", 1)
    s.icon(9, 3.3, "cap", 1, "Raised, politely", 1)
    s.icon(10, 2.2, "globe", 0, "A globe in a paper crown, on wheels", 2, word=True)
    s.icon(11, 1.2, "moon", 0, "Her skate asleep, hung from the moon", 3)
    s.icon(11, 3.2, "moon", 1, "It swings", 3)
    s.beams(12, 1.4, "tiles", C, W, 2.6, 1, KICKS)
    s.ball(13, 0, 1, "seen from below")
    s.icon(13, 2.2, "specs", 0, "Spectacles with the two of them in the lenses", 4)
    s.icon(14, 0.2, "meet", 0, "The two of them, a rink apart", 4, frame="rails")
    s.rise(14, 3, 3, lambda i: m.spec((m.LINE, m.VEE, m.FAN5, m.STAR8)[min(3, i // 2)], color=(R, W)[i % 2], rotate=(64 - 8 * i) % 65, zoom=205), "RISER: one beam, two, five, eight")


def _bass_in(s: Score) -> None:
    """Bars 16-23: drop 1, the bass arrives; the rest of the verse on top of it."""
    s.drop(16, [m.spec(m.RING, "arcs", color=R, rotate=230), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.SAW_RING, "arcs", color=C, size=70, rotate=236), m.spec(m.STAR12, color=R, rotate=240)], "DROP 1: the bass comes in: wheels and sparks")
    s.icon(16, 2, "lamp", 0, "A street lamp, and his skate coming", 5, frame="lane")
    s.icon(17, 0.3, "lamp", 1, "He goes by, again", 5, motion_={11: 205})
    s.icon(17, 2.6, "hello", 0, "A palm waving in a bubble", 6, word=True)
    s.icon(18, 0.8, "shy", 0, "A tortoise on wheels has a look", 7, motion_={11: 205})
    s.icon(18, 2.7, "shy", 1, "And goes back in", 7, motion_={11: 205})
    s.icon(19, 1.3, "follow", 0, "A follow spot, landing beside her", 8, motion_={11: 205})
    s.icon(19, 3.3, "follow", 1, "On her", 8, motion_={11: 205})
    s.beams(20, 1.63, "wheels", R, W, 2.37, 1)
    s.beams(21, 0, "lanes", C, W, 2.3, 0)
    s.icon(21, 2.3, "can", 0, "A can of pop with a heart on it", 9, motion_={11: 205})
    s.icon(22, 0.3, "can", 1, "Squashed flat", 9, {11: 200}, word=True)
    s.beams(22, 2.54, "scatter", R, W, 1.46, 0)
    s.beams(23, 0, "eights", R, C, 3.2, 0)


def _chorus_one(s: Score) -> None:
    """Bars 24-31: call and answer: follow spots on the backing voices, a picture on every line, the title on the scoreboard."""
    s.call(23, 3.3, 10, 0)
    s.icon(24, 2.3, "bulbs", 0, "A bulb sign pointing at her", 11, {11: 160}, "posts")
    s.beams(25, 0.79, "spots", W, R, 2.7, 0)
    s.call(25, 3.5, 12, 1)
    s.icon(26, 2.3, "palm", 0, "An open palm", 13, {11: 170}, "rays")
    s.beams(27, 0.79, "strides", R, C, 2.6, 1)
    s.call(27, 3.4, 14, 2)
    s.icon(28, 1.7, "cart", 0, "A heart on wheels", 15, {11: 165}, "lane")
    s.beams(29, 0, "wheels", R, C, 2.7, 2)
    s.title(29, 2.7, 0, 16)
    s.beams(30, 1, "petals", R, W, 2, 0)
    s.rise(30, 3, 3, lambda i: m.spec((m.X, m.STAR8, m.STAR12)[min(2, i // 2)], color=(W, C, R)[i % 3], rotate=(236, 160)[i % 2], zoom=215), "RISER: sparks off the wheels")


def _night(s: Score) -> None:
    """Bars 32-39: drop 2, the claps come in. The skate at home: night, a harbour, a pillow, a floor like a mirror, a daydream."""
    s.drop(32, [m.spec(m.OCTAGON, color=C, rotate=226), m.spec(m.STAR12, color=W, rotate=246), m.spec(m.DIAMOND, color=C, size=60, rotate=234), m.spec(m.STAR8, color=R, rotate=240)], "DROP 2: the claps come in: tiles and stars")
    s.icon(32, 2, "alone", 0, "The whole rink, and one skate on it", 17, {11: 180}, "rails")
    s.icon(33, 1.3, "moored", 0, "Her skate, moored in a harbour", 18, {11: 200})
    s.icon(33, 3.3, "moored", 1, "The tide lifts it", 18, {11: 220})
    s.icon(34, 1.3, "pillow", 0, "A pillow with a lace round it", 19, motion_={11: 205})
    s.icon(34, 3.3, "pillow", 1, "Hugged tight", 19, {11: 200})
    s.icon(35, 1.4, "twin", 0, "Her skate, and its reflection in the floor", 20, motion_={11: 205})
    s.icon(35, 3.4, "twin", 1, "They lean the same way", 20, {11: 205})
    s.tracks(36, 1, ((0, 0), (300, 120)), ((0, 0), (300, -120)), "a harbour light goes round", {6: 172}, look="haze:harbour_light")
    s.beams(36, 3.37, "bends", C, W, 3, 0)
    s.icon(37, 2.4, "daydream", 0, "She thinks of him", 21, motion_={11: 205})
    s.icon(38, 0.5, "daydream", 1, "She thinks of the two of them", 21, {11: 190})
    s.beams(38, 3, "turns", R, W, 3, 0)
    s.icon(39, 2, "eight", 1, "THE EIGHT: two halves that miss", None, {11: 200}, "rails")


def _next_time(s: Score) -> None:
    """Bars 40-47: she makes a plan."""
    s.icon(40, 0.5, "diary", 0, "A page of the calendar", 22, {11: 140})
    s.icon(40, 2.5, "diary", 1, "One day ringed with a heart", 22, {11: 175})
    s.icon(41, 1.2, "meet", 0, "She sets off across the floor", 23, {11: 150}, "rails")
    s.icon(41, 3.2, "meet", 1, "Right up to him", 23, {11: 165})
    s.icon(42, 2.1, "horn", 1, "A megaphone with hearts to say", 24, {11: 190}, word=True)
    s.icon(43, 1.2, "chart", 0, "An optician's chart with only one thing on it", 25)
    s.icon(43, 3.2, "chart", 1, "The last line, found", 25, {11: 180})
    s.beams(44, 1.3, "lacing", C, W, 2, 1)
    s.icon(44, 3.6, "popcorn", 0, "A box of popcorn", 26, {11: 160})
    s.icon(45, 1.6, "popcorn", 1, "It pours over", 26, {11: 185})
    s.beams(46, 0, "scatter", W, R, 1.9, 1)
    s.icon(46, 1.9, "can", 0, "The can again, cold", None, {11: 165})
    s.icon(46, 3.9, "can", 1, "Squashed", 27, {11: 205})
    s.icon(47, 1.8, "can", 2, "And a heart jumps out of it", 27, {11: 175}, "rays")


def _kick_only(s: Score) -> None:
    """Bars 48-55: the bass drops out for four bars; a paper plane goes past him. Drop 3 brings it back, and the title in script."""
    s.call(47, 3.5, 28, 3)
    s.icon(48, 2.3, "plane", 0, "A paper plane with a heart on its wing", 29, motion_={11: 205})
    s.icon(49, 0.3, "plane", 1, "It goes straight past him", 29, {11: 205})
    s.call(49, 3.3, 30, 4)
    s.icon(50, 2.3, "magnet", 0, "A magnet, and his skate feels it", 31, {11: 230})
    s.rise(51, 0.5, 1.6, lambda i: m.spec((m.VEE, m.X, m.STAR8, m.STAR12)[min(3, i)], color=(C, W, R)[i % 3], rotate=(64, 240)[i > 0], zoom=210), "RISER: the pull")
    s.drop(52, [m.spec(m.SUN, "arcs", color=R, rotate=240), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.PETALS, "arcs", color=C, rotate=230), m.spec(m.WEDGES, color=R, rotate=238)], "DROP 3: the bass is back", 1.9)
    s.icon(52, 1.9, "cart", 1, "The heart on wheels, flat out", 33, {11: 230}, "lane")
    s.beams(53, 0, "strides", R, W, 2.7, 0)
    s.title(53, 2.7, 1, 34)
    s.beams(54, 1, "wheels", C, W, 2.2, 0)
    s.logo(54, 3.2, "knot_gradient", (ROSE, TURQ), {11: 160})
    s.beams(55, 1.63, "tiles", W, R, 1.9, 0)


def _chorus_three(s: Score) -> None:
    """Bars 56-63: she shows him what she can do."""
    s.call(55, 3.5, 36, 5)
    s.icon(56, 2.3, "skater", 0, "Somebody skating: a glide", 37, {11: 220}, "rails")
    s.beams(57, 0.79, "turns", R, C, 2.8, 1)
    s.call(57, 3.6, 38, 0)
    s.icon(58, 2.3, "magnet", 1, "The magnet has him", 39, {11: 230}, "posts")
    s.beams(59, 0.79, "petals", C, R, 2.4, 1)
    s.icon(59, 3.2, "skater", 1, "A leg out behind", 40, {11: 230}, "rails")
    s.icon(60, 1.7, "slush", 0, "One cup, two straws", 41, {11: 205}, "rays")
    s.beams(61, 0, "spots", R, C, 2.7, 1)
    s.title(61, 2.7, 2, 42)
    s.beams(62, 1, "lanes", R, W, 2, 1)
    s.ball(62, 3, 2, "low, throwing beams")
    s.beams(63, 1.63, "scatter", W, C, 1.7, 2)


def _two_beams(s: Score) -> None:
    """Bars 64-71: no kick, no bass, only the claps: beams in the air and nothing on the wall. Two of them, apart, crossing, missing, going round each other. Every cue lands on a clap."""
    s.dark(bar(63, 3.4), "the drums stop")
    s.tracks(64, 1, ((-335, -300), (300, -120)), None, "one rose beam, low across the floor", {8: 146})
    s.tracks(64, 3, ((-335, -300), (300, -120)), ((335, 320), (-60, 250)), "a turquoise one, far up in the corner", {11: 150})
    s.tracks(65, 1, ((-335, -335), (-120, 335)), ((335, -335), (120, 335)), "they stand up, a floor between them", {8: 156})
    s.tracks(65, 3, ((-320, -95), (320, 95)), ((-320, 95), (320, -95)), "they cross and miss", {6: 142})
    s.haze(66, 1, "liquid_sky", (ROSE, TURQ), "two sheets, like the ceiling and the floor", motion_={11: 170})
    s.haze(66, 3, "breathing_cone", (TURQ, LAMP), "a cone from the ball")
    s.haze(67, 1, "double_helix", (ROSE, TURQ), "two strands going round each other", motion_={8: 170})
    s.haze(67, 3, "portal", (LAMP, ROSE), "a way through")
    s.haze(68, 1, "laser_harp", (TURQ, ROSE), "a harp", motion_={8: 165})
    s.haze(68, 3, "triangle_corridor", (ROSE, LAMP), "a corridor, turning")
    s.haze(69, 1, "corkscrew", (TURQ, ROSE), "a corkscrew", motion_={8: 180})
    s.haze(69, 3, "sunburst_breathe", (LAMP, ROSE), "the ball's own light")
    s.haze(70, 1, "beam_vortex", (ROSE, TURQ), "every beam round one point")
    s.haze(70, 3, "ladder_climb", (TURQ, LAMP), "rungs, going up")
    s.tracks(71, 1, ((-236, 236), (236, -236)), ((-236, -236), (236, 236)), "the two again, crossing in the middle", {6: 206})


def _bass_alone(s: Score) -> None:
    """Bars 72-79: the bass line by itself, a wheel a note, and a voice asking. Then nothing but the voice: the title, whispered; two halves that touch."""
    s.bassline(72, 0, 2.4, R, W)
    s.icon(72, 2.4, "follow", 1, "The follow spot finds her", 43, {11: 165})
    s.bassline(73, 1, 5, C, W, 1)
    s.icon(74, 2.0, "palm", 1, "The palm, a heart in it", 44, {11: 160})
    s.bassline(75, 1, 5, R, W)
    s.icon(76, 2, "cart", 2, "Two hearts on one axle", 45, {11: 165})
    s.bassline(77, 1, 3.2, C, R, 1)
    s.title(78, 0.2, 3, 46)
    s.icon(78, 3.4, "eight", 2, "THE EIGHT: two halves, touching", 47, {11: 120})


def _peak(s: Score) -> None:
    """Bars 80-87: the peak and the only rainbow: everything comes back at once, and he turns round."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(80, [m.spec(m.STAR12, color=six[0], rotate=246), m.spec(m.PETALS, "arcs", color=six[1], rotate=236), m.spec(m.SUN, "arcs", color=six[2], rotate=248), m.spec(m.WEDGES, color=six[4], rotate=238), m.spec(m.STAR8, color=six[5], rotate=250)], "DROP 4: every colour the ball has")
    s.icon(80, 2.3, "notice", 1, "HE TURNS ROUND", 50, {11: 225}, "rays")
    s.beams(81, 0.79, "scatter", W, W, 2.2, 0)
    s.beams(81, 3, "spots", W, W, 3.2, 1)
    s.icon(82, 2.2, "magnet", 1, "Caught, in every colour", 52, {11: 215}, "posts")
    s.beams(83, 0.79, "petals", W, W, 2.1, 2)
    s.logo(83, 2.9, "knot_rainbow", SIX, {8: 214})
    s.icon(84, 1.8, "pair", 1, "Hand in hand", 54, {8: 212}, "rails")
    s.beams(85, 0, "tiles", W, W, 2.6, 2)
    s.title(85, 2.6, 4, 55)
    s.beams(86, 1, "turns", W, W, 2, 0)
    s.ball(86, 3, 1, "every colour it has", "posts")
    s.beams(87, 1.63, "scatter", W, W, 1.9, 3)
    s.rainbow = False


def _chorus_five(s: Score) -> None:
    """Bars 88-95: rose, turquoise and white again, and nobody on their own."""
    s.call(87, 3.5, 56, 1)
    s.icon(88, 2, "meet", 2, "Toe to toe", 57, {11: 165}, "posts")
    s.beams(89, 0.79, "eights", R, C, 2.8, 0)
    s.call(89, 3.6, 58, 3)
    s.icon(90, 2.3, "pair", 0, "In person: two hands, nearly", 59, {11: 170}, "rails")
    s.beams(91, 0.79, "wheels", C, R, 2.7, 0)
    s.call(91, 3.5, 60, 5)
    s.icon(92, 1.8, "cart", 2, "Two hearts, one axle", 61, {11: 190}, "lane")
    s.beams(93, 0, "strides", C, R, 2.7, 1)
    s.title(93, 2.7, 5, 62)
    s.beams(94, 1, "lacing", R, W, 2, 2)
    s.rise(94, 3, 3, lambda i: m.spec((m.VEE, m.X, m.FAN5, m.STAR8, m.STAR12)[min(4, i)], color=(R, C, W)[i % 3], rotate=(236, 160)[i % 2], zoom=215), "RISER: round and round the bend")


def _everybody(s: Score) -> None:
    """Bars 96-111: the voice stops and the floor fills: tricks, a line of three, the projector's own dancer, the ball's sparkle, the title again when the echo of it comes round."""
    s.drop(96, [m.spec(m.SAW_RING, "arcs", color=R, rotate=240), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.SUN, "arcs", color=C, rotate=246), m.spec(m.STAR12, color=R, rotate=238)], "DROP 5: everybody skates")
    s.icon(96, 2, "train", 0, "Three in a line", None, {8: 208}, "rails")
    s.icon(97, 0.1, "train", 1, "The other leg", None, {8: 220}, "rails")
    s.builtin(98)
    s.icon(100, 1, "skater", 3, "A spin, arms up", None, {8: 222}, "rails")
    s.title(100, 3.9, 6, 65)
    s.haze(101, 2.4, "fan_swing", (ROSE, TURQ), "a fan over the whole floor", motion_={8: 215})
    s.geo(102, 0.4, "infinity_flip", (ROSE, TURQ), "The eight, flipping over", {7: 180}, 66)
    s.logo(102, 2.6, "knot_diamond", (ROSE, TURQ), {7: 150, 8: 195})
    s.beams(103, 1, "petals", R, C, 2, 0)
    s.icon(103, 3, "record", 0, "A record with a heart for a label", None, {11: 170}, "posts")
    s.icon(104, 1, "record", 1, "Round it goes", None, {11: 190}, "posts")
    s.beams(104, 3.37, "wheels", C, W, 2.6, 2)
    s.icon(105, 2, "skater", 2, "Down low, a leg out in front", None, {8: 210}, "rails")
    s.builtin(106)
    s.icon(108, 1.4, "pair", 2, "One turns under the other's arm", None, {8: 206}, "rails")
    s.beams(109, 0, "bends", R, C, 2, 1)
    s.beams(109, 2, "scatter", C, R, 2, 1)
    s.haze(110, 0, "searchlights", (ROSE, TURQ), "two follow spots that keep finding each other", motion_={8: 210})
    s.icon(110, 2, "pair", 3, "Leaning out, going round", None, {8: 216}, "rails")
    s.beams(111, 0.79, "eights", R, C, 2.2, 1)
    s.logo(111, 3, "knot_hexagon", (LAMP, TURQ), {8: 205})


def _last_lap(s: Score) -> None:
    """Bars 112-119: the tune thins out. The credits, a cup with two straws, one more turn of the ball."""
    s.beams(112, 1.63, "lanes", R, W, 2.6, 0)
    s.icon(113, 0.3, "slush", 1, "The cup, nearly finished", None, {11: 170})
    s.ball(113, 2.3, 0, "the other way", "rails")
    s.pic(114, 2, f"Credit: {SINGER} over a cut line", lettered(SINGER, ROSE, 170, 318, 128, 0, 30) + _lines([[[-320 + 64 * i, -150 + (20 if i % 2 else -12)] for i in range(11)]], TURQ), {11: 115}, None, "credit", SINGER)
    s.builtin(116)
    s.pic(118, 0, f"Credit: {REMIXER} between two wheels", lettered(REMIXER, TURQ, 170, 316, 74) + _lines([_o(-220, -200, 62, 10), _o(220, -200, 62, 10)], LAMP) + _lines([[[-320, 160], [320, 160]]], ROSE), {11: 115}, None, "credit", REMIXER)
    s.beams(119, 1, "wheels", R, C, 3, 0)


def _laces_undone(s: Score) -> None:
    """Bars 120-127: the title once more, the eight whole, two skates hung up together. Dark."""
    s.title(120, 1, 8)
    s.beams(121, 1, "eights", R, C, 3, 1)
    s.icon(122, 0, "eight", 3, "THE EIGHT: one line, two of them on it", None, {11: 150}, "rails")
    s.beams(122, 2.54, "tiles", C, R, 2, 1)
    s.logo(123, 1.8, "knot_echo", (ROSE, TURQ), {11: 140})
    s.beams(124, 0.79, "petals", R, W, 2.2, 1)
    s.ball(124, 3, 1, "slowing down")
    s.icon(125, 1, "bench", 1, "The bench, both places taken", None, {11: 130})
    s.tracks(125, 2.8, ((-335, 320), (335, 260)), ((-335, 260), (335, 320)), "the two beams, nearly one", {11: 130})
    s.icon(126, 0.8, "hook", 0, "Two skates hung up together", None, {11: 130})
    s.icon(126, 3, "hook", 1, "They swing", None, {11: 110})
    s.dark(bar(END) - 0.5, "dark on the last of it")


PARTS = (_lights_on, _verse_one, _bass_in, _chorus_one, _night, _next_time, _kick_only, _chorus_three, _two_beams, _bass_alone, _peak, _chorus_five, _everybody, _last_lap, _laces_undone)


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
