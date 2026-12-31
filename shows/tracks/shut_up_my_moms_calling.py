"""Shut up My Moms Calling, Hotel Ugly: a phone call smuggled into a bedroom on a very long curly cord.

    .venv/bin/python -m shows.tracks.shut_up_my_moms_calling             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.shut_up_my_moms_calling --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.shut_up_my_moms_calling --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.shut_up_my_moms_calling --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (164.598 s decoded, the row's own length)
  Tempo    Combs over the kick, the clap and the hats all fit 70.00 BPM (the hats and claps loudest at 140, their eighths; 105 is the
           dotted kick). A bar is 3.4286 s.
  Bar one  0.000 s. Folded over two bars, the clap sits on beats 1, 3, 5 and 7 to the hundredth, the hats on every eighth, and the bass and
           drums enter at 27.43 s, which is bar 8 to the tick. The chord changes and both verses' first syllables open on the same line.
  Drums    One two-bar loop from bar 8 on: kicks on beats 0, 1.8, 2, 4, 5.8, 6, 6.5 and 7.3 (the 1.8s are pushed, a swung pickup), claps on
           1, 3, 5, 7. With the hats on the half beats that is KICKS and CLAPS, and the lists step on those hits.
  Holes    No drums or bass in bars 0-7 (verse 1) and in bar 31 (sub energy 122 falls to 1). So the real drops are 8 and 32; at 16
           the harmonies fall away under the drums, and at 40 the voice goes and the band fades (gone by bar 46).
  Voice    Read on spectrograms. Verses: bars 0-7 and 16-23 are the same take; the line breaks are the silences after 1.8, 3.8, 4.8, 5.8
           and 6.8. Bridge phrases open at 24 (beat 1.2), 26, 28 and 30 (beat 2.1), and end on long notes at 25, 27 and 29, beat 3.5. The page's own
           timings are for a cut with 17.5 s more in front; less that, they agree to about half a beat, and say the refrain comes
           before verse 2. Not certain: words inside the refrain, where the choir covers them (its two-bar turn is sure).

  bars     what is heard                       what is seen
  0-7      verse 1, no drums                   LIGHTS OUT, blue and white, a little lamp yellow: light under the door, a mixtape wound back, days crossed
                                               off, a window seat, the door, an eye at the keyhole, a coat that looked like somebody, two
                                               handsets nose to nose, a cross cushion, a cupcake, a maze, a tangle, a blanket fort, sock puppets
  8-15     the refrain, drums and bass in      DROP 1. Yellow lamp: the phone in the hall rings; a house drawn in cord; a note under the
                                               door; the title in three parts; slippers. RISER
  16-23    verse 2, the same tune, drums       DROP. Soft blue: the same bedroom an hour later, every object a turn further on: the tape spilled, the
                                               calendar cobwebbed, a cat on the sill (it was the coat), the cords tied in a heart
  24-30    the bridge, long notes              HAZE ONLY. A beam falls, everything spills, a harp, one thin line
  31       no drums, one phrase three times    The light under the door, and two feet standing in it: nearer, nearer, here
  32-39    the refrain again, the fullest bars PEAK, THE ONLY RAINBOW. She has found the phone, and she dances. RISER
  40-47    no voice, a long fade               Lamp yellow: caught; the title on a note; the credit on a door hanger; two mugs; slippers, large
                                               and small; the light under the door goes out

THE MOTIF is the light under the door: a bare line in bar 0, a rug of light in the haze, two feet in it at bar 31, off at the end.
THE LEAD is the phone and its curly cord: it rings, it is smuggled, it ties itself in a heart, it skips, it hangs up. The cord underlines every word.
THE TITLE is never sung here, so it is the interruption: in parts in both refrains, whole once at the end; seven ways, no two alike.
COLOUR: lamp yellow is the hall, soft blue is the bedroom, white joins them. Three at most, but for PEAK to CALM.
TYPE: Script, written like cord, for a single sung word; Futural for the title. Words only ever bend: one that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets four plain words through by digest. Pictures and times are the same without it.
The line about bedclothes gets a blanket fort, then a washing line. No size pulse anywhere.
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

TITLE = "Shut up My Moms Calling"
ARTIST = "Hotel Ugly"
AUDIO = "music/shut-up-my-moms-calling.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "shut-up-my-moms-calling-lyrics.txt"
DURATION = 164.598

BPM = 70.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 47                                      # dark from this bar line: the fade is down to nothing
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "dark"), (0, "verse 1: lights out"), (8, "refrain 1: the hall phone"), (16, "verse 2: an hour later"), (24, "bridge: haze"), (31, "feet at the door"),
            (32, "refrain 2: RAINBOW"), (40, "caught"), (43, "hung up"))
DROPS = (8, 16, 32, 40)
PEAK, CALM = 32, 40                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("shut-up-my-moms-calling")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {13: ("prog:animation_a:34", 4), 35: ("prog:animation_b:8", 4)}       # bar: (the cat, prowling / a dancer with sparks, how many beats)
MAKER = "HOTEL UGLY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

NIGHT, LAMP, SOFT, SILL = ("blue", "white", "yellow"), ("yellow", "white", "blue"), ("cyan", "white", "yellow"), ("white", "cyan", "yellow")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  refrain: 39' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 0.1), (1, 1.2), (2, 0.1), (2, 3.6), (4, 0.2), (5, 0.1), (6, 0.2), (7, 0.1),
          (8, 0.1), (10, 0.1), (12, 0.1), (14, 0.1),
          (16, 0.1), (17, 1.2), (18, 0.1), (18, 3.6), (20, 0.2), (21, 0.1), (22, 0.2), (23, 0.1),
          (24, 1.2), (26, 2.1), (28, 2.1), (30, 2.1),
          (32, 0.1), (34, 0.1), (36, 0.1), (38, 0.1))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {0: (4, "c51185739fab"), 4: (-1, "b9043c16af36"), 9: (2, "4ea140588150"), 25: (2, "4ea140588150")}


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


def _cord(x0: float, y0: float, x1: float, y1: float, loops: int, r: float, sag: float = 0) -> list:
    """The curly cord from one point to another: a row of loops, sagging in the middle."""
    n, out = loops * 5, []
    for i in range(n + 1):
        f, a = i / n, 2 * math.pi * loops * i / n
        out.append([x0 + (x1 - x0) * f + r * math.sin(a), y0 + (y1 - y0) * f + r * (1 - math.cos(a)) - sag * 4 * f * (1 - f)])
    return out


def _handset(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0) -> list:
    """The receiver, eleven points, its ear and its mouth pointing down."""
    pts = [(-60, -14), (-62, 12), (-42, 28), (42, 28), (62, 12), (60, -14), (30, -14), (24, 6), (-24, 6), (-30, -14), (-60, -14)]
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [[x + s * (px * c - py * n), y + s * (px * n + py * c)] for px, py in pts]


def _dot(x: float, y: float, r: float = 4) -> list:
    return _arc(x, y, r, r, 0, 360, 4)


def _slipper(x: float, y: float, s: float = 1.0, way: int = 1) -> list:
    """One of her slippers from the side, with its pom-pom: (role, stroke) twice."""
    sole = [(-40, -14), (38, -14), (44, 0), (34, 18), (10, 22), (-4, 2), (-40, -2), (-40, -14)]
    return [(0, [[x + way * s * a, y + s * b] for a, b in sole]), (1, _arc(x + way * s * 24, y + s * 30, 11 * s, 11 * s, 0, 360, 6))]


def _phone(k: int = 0) -> list:
    """The phone in the hall: 0 ringing, 1 off the hook, the cord away under something, 2 skipping with its own cord, 3 hung up, asleep."""
    k %= 4
    y = 14 if k == 2 else 0
    body = [(0, [[-62, -74 + y], [-44, 10 + y], [44, 10 + y], [62, -74 + y], [-62, -74 + y]]), (1, _arc(0, -34 + y, 25, 25, 0, 360, 10)), (1, _dot(0, -34 + y, 6))]
    if k == 0:
        return body + [(0, _handset(0, 44, 1.05, 8))] + [(2, _ray(0, 36, d, 74, 88)) for d in (20, 45, 70, 110, 135, 160)] + [(1, _cord(62, -66, 100, -80, 2, 6))]
    if k == 1:
        return body + [(2, _cord(-56, -62, -98, 40, 4, 9)), (0, _handset(-42, 72, 0.8, 38)), (1, [[34, 24], [44, 34]]), (1, [[10, 24], [12, 36]])]
    if k == 2:
        return body + [(0, _handset(0, 58, 0.95)), (2, _arc(0, 0, 98, 98, 200, 340, 9)), (2, [[-92, -34], [-62, -20]]), (2, [[92, -34], [62, -20]]),
                       (0, [[-26, -60], [-34, -78], [-46, -74]]), (0, [[26, -60], [34, -78], [46, -74]]), (1, [[-14, 0], [-14, 6]]), (1, [[14, 0], [14, 6]])]
    return body + [(0, _handset(0, 32, 1.05)), (2, _cord(60, -66, 98, -88, 2, 7))] + [(2, [[a, b + r], [a + r, b + r], [a, b], [a + r, b]]) for a, b, r in ((46, 64, 14), (70, 82, 18))]


def _tape(k: int = 0) -> list:
    """A mixtape: 0 winding back, 1 its tape spilled out in curls, a pencil through one reel."""
    k %= 2
    y = (0, 24)[k]
    out = [(0, [[-94, -58 + y], [-94, 58 + y], [94, 58 + y], [94, -58 + y], [-94, -58 + y]]), (1, [[-60, -58 + y], [-48, -30 + y], [48, -30 + y], [60, -58 + y]]),
           (0, _arc(-42, 10 + y, 22, 22, 0, 360, 8)), (0, _arc(42, 10 + y, 22, 22, 0, 360, 8))]
    if k == 0:
        return out + [(2, _arc(-42, 10, 34, 34, 60, 230, 5) + [[-54, -32]]), (2, _arc(42, 10, 34, 34, 60, 230, 5) + [[30, -32]])] + \
            [(1, [[x + 20, 74], [x, 84], [x + 20, 94]]) for x in (-26, 4)]
    return out + [(2, _cord(-34, -40, 60, -74, 5, 13)), (1, [[34, 26], [64, 98], [74, 94], [46, 26]])]


def _days(k: int = 0) -> list:
    """A wall calendar: 0 the days crossed off, 1 so long ago that a spider has moved in."""
    k %= 2
    out = [(0, [[-78, -84], [-78, 66], [78, 66], [78, -84], [-78, -84]]), (0, [[-78, 36], [78, 36]]), *[(1, [[x, 56], [x, 82]]) for x in (-40, 40)]]
    if k == 0:
        cross = lambda x, y: [(2, [[x - 13, y - 13], [x + 13, y + 13]]), (2, [[x - 13, y + 13], [x + 13, y - 13]])]                    # noqa: E731
        return out + [s for x, y in ((-50, 10), (0, 10), (50, 10), (-50, -28), (0, -28)) for s in cross(x, y)] + [(1, [[37, -41], [63, -41], [63, -15], [37, -15], [37, -41]]), (1, _dot(-50, -64)), (1, _dot(0, -64)), (1, _dot(50, -64))]
    web = [(1, [[78, 36], [78 + r * math.cos(math.radians(d)), 36 + r * math.sin(math.radians(d))]]) for d, r in ((200, 104), (225, 118), (250, 104))]
    rings = [(1, [[78 + r * math.cos(math.radians(d)), 36 + r * math.sin(math.radians(d))] for d in (180, 200, 225, 250, 270)]) for r in (44, 82)]
    return out + web + rings + [(2, [[-36, 36], [-36, -18]]), (2, _arc(-36, -32, 14, 14, 90, 450, 8)), *[(2, [[-36 + s * 12, -28 + a], [-36 + s * 28, -20 + 2 * a], [-36 + s * 32, -38 + 2 * a]]) for s in (-1, 1) for a in (4, -10)]]


def _cat(x: float, y: float, s: float = 1.0) -> list:
    """The cat sitting with its back to us: body and ears in one line, and a tail."""
    body = [(-24, -40), (-32, -10), (-18, 18), (-22, 34), (-20, 58), (-8, 46), (8, 46), (20, 58), (22, 34), (18, 18), (32, -10), (24, -40), (-24, -40)]
    tail = [(24, -34), (44, -36), (52, -20), (44, -10)]
    return [[[x + s * a, y + s * b] for a, b in part] for part in (body, tail)]


def _sill(k: int = 0) -> list:
    """A window seat at night: 0 somebody alone with their knees up, 1 a cat has come to sit there too."""
    k %= 2
    x = (0, -28)[k]
    kid = [(0, _arc(x - 14, 26, 17, 17, 0, 360, 8)), (0, [[x - 30, 34], [x - 24, 48], [x - 14, 42], [x - 6, 50], [x + 2, 36]]), (0, [[x - 18, 9], [x - 34, -20], [x - 34, -52], [x + 6, -52]]), (0, [[x - 32, -46], [x + 6, -8], [x + 18, -52], [x + 30, -52]]), (0, [[x - 26, -6], [x + 8, -14]])]
    out = [(1, [[-86, -54], [-86, 90], [86, 90], [86, -54]]), (1, [[-100, -54], [100, -54], [100, -68], [-100, -68], [-100, -54]]), (2, _arc(54, 58, 18, 18, 50, 310, 7) + _arc(62, 58, 13, 14, 300, 60, 4))]
    return out + kid + ([(2, s) for s in _cat(46, -14, 0.95)] if k else [(2, [[-60, 70], [-60, 58]]), (2, [[-66, 64], [-54, 64]]), (2, [[46, 8], [46, -2]]), (2, [[41, 3], [51, 3]])])


def _doorway(k: int = 0) -> list:
    """The bedroom door: 0 shut, light under it, the cord coming through, 1 open a crack, 2 wide open, slippers on the mat."""
    k %= 3
    out = [(1, [[-58, -72], [-58, 92], [58, 92], [58, -72]])]
    if k == 0:
        return out + [(0, [[-48, -66], [-48, 82], [48, 82], [48, -66], [-48, -66]]), (0, _dot(34, 4, 6)), (2, [[-58, -78], [58, -78]]), (2, [[-58, -78], [-84, -96]]), (2, [[58, -78], [84, -96]]), (0, _cord(-4, -92, -96, -76, 5, 8))]
    if k == 1:
        return out + [(0, [[20, -72], [20, 84], [-46, 92]]), (0, [[-46, 92], [-46, -90], [20, -72]]), (0, _dot(6, 0, 6)), (2, [[22, -72], [-10, -100], [92, -100], [58, -72]]), (2, [[34, 70], [34, -60]]), (2, [[47, 70], [47, -60]])]
    return out + [(0, [[-58, 92], [-98, 78], [-98, -92], [-58, -72]]), (0, _dot(-90, -4, 5)), (2, [[-58, -72], [-84, -100], [96, -100], [58, -72]]), *_slipper(-22, -66, 0.6, -1), *_slipper(28, -66, 0.6), *[(2, _ray(0, 26, d, 22, 44)) for d in (20, 55, 90, 125, 160)]]


def _keyhole(k: int = 0) -> list:
    """An eye at the keyhole, looking one way; then nearly shut, having seen enough."""
    k %= 2
    hole = _arc(0, 22, 54, 54, -58, 238, 13)
    out = [(0, _rect(80, 98)), (0, hole + [[-46, -78], [46, -78], hole[0]]), *[(0, _dot(0, y, 5)) for y in (88, -88)]]
    out += [(1, _arc(0, 22, 42, (25, 10)[k], 0, 360, 10)), (2, _arc((-12, 8)[k], 22, (14, 9)[k], (15, 9)[k], 0, 360, 7)), (2, _dot((-12, 8)[k], 22, 3))]
    return out + ([(1, [[-34, 54], [0, 64], [34, 54]])] if k == 0 else [(1, [[-38, 44], [30, 34]])])


def _coat(k: int = 0) -> list:
    """A coat and a flat cap on a stand, which looked like somebody; then the cat looks out of the collar."""
    k %= 2
    out = [(1, [[0, -44], [0, -88]]), (1, [[-30, -96], [0, -84], [30, -96]]), (0, [[-20, 38], [-52, 22], [-60, -40], [-42, -42], [-38, 2], [-40, -58], [40, -58], [38, 2], [42, -42], [60, -40], [52, 22], [20, 38], [0, 14], [-20, 38]]), (0, [[0, 14], [0, -56]]),
           *[(1, _dot(10, y, 3)) for y in (-6, -28)]]
    if k == 0:
        return out + [(2, [[-30, 62], [-24, 84], [10, 90], [28, 72], [48, 62], [-30, 62]]), (1, [[0, 58], [0, 30]]), (1, [[-74, 74], [-82, 88]]), (1, [[-86, 58], [-100, 62]])]
    return out + [(2, _arc(0, 48, 25, 22, 30, 150, 4)[::-1] + _arc(0, 48, 25, 22, 150, 390, 7)), (2, [[-22, 58], [-24, 84], [-6, 70]]), (2, [[22, 58], [24, 84], [6, 70]]), (1, _dot(-9, 52, 3)), (1, _dot(9, 52, 3)), (1, [[-5, 42], [0, 38], [5, 42]]), *[(1, [[s * 18, 44], [s * 44, 48]]) for s in (-1, 1)]]


def _pair(k: int = 0) -> list:
    """Two receivers nose to nose; then their two cords have tied themselves in a heart."""
    k %= 2
    y = (22, 56)[k]
    out = [(0, _handset(-36, y, 0.72, -62)), (2, _handset(36, y, 0.72, 62))]
    if k == 0:
        return out + [(0, _cord(-56, -26, -96, -84, 4, 9)), (2, _cord(56, -26, 96, -84, 4, 9))] + [(1, [[-6, 66 + a], [6, 66 + a]]) for a in (0, 14)] + [(1, _ray(0, 40, 90, 44, 58))]
    heart = _hrt(0, -40, 0.56)
    return out + [(0, [[-46, 24], [-30, 14], [-14, -2]] + heart[5::-1]), (2, [[46, 24], [30, 14], [14, -2]] + heart[5:]), (1, _hrt(0, -38, 0.24)), (0, _cord(-4, -92, -40, -92, 1, 6)), (2, _cord(4, -92, 40, -92, 1, 6))]


def _dense(pts: list, n: int) -> list:
    """The same line with n steps on every side."""
    return [[a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n] for a, b in zip(pts, pts[1:]) for i in range(n)] + [pts[-1]]


def _cushion(k: int = 0) -> list:
    """A heart cushion: 0 cross, 1 hugged until it smiles."""
    k %= 2
    out = [(0, _hrt(0, 0, 1.0)), (1, [[-74, 34], [-54, 58], [-30, 56]])]
    if k == 0:
        return out + [(1, [[s * 44, 30], [s * 14, 14]]) for s in (-1, 1)] + [(1, _dot(s * 28, 6, 5)) for s in (-1, 1)] + [(1, _arc(0, -36, 24, 16, 20, 160, 5))] + [(2, [[88, 70], [96, 88]]), (2, [[72, 86], [70, 100]]), (2, [[98, 52], [112, 56]])]
    arms = [(2, [[s * 100, -40], [s * 82, -26], [s * 34, -34], [s * 24, -24], [s * 34, -16], [s * 80, -4], [s * 100, -14]]) for s in (-1, 1)]
    return out + [(1, _arc(s * 28, 16, 12, 12, 180, 0, 4)) for s in (-1, 1)] + [(1, _arc(0, 0, 20, 14, 200, 340, 5))] + arms


def _cupcake(k: int = 0) -> list:
    """A cupcake with one candle; then one bite out of it, and crumbs."""
    k %= 2
    case = [(0, [[-54, -14], [-38, -84], [38, -84], [54, -14], [-54, -14]]), *[(0, [[x, -14], [x * 0.7, -84]]) for x in (-26, 0, 26)]]
    if k == 0:
        return case + [(1, [[-54, -14], [-66, 4], [-54, 22], [-40, 24], [-38, 42], [-18, 52], [0, 62], [18, 52], [38, 42], [40, 24], [54, 22], [66, 4], [54, -14]]), (1, [[-40, 24], [30, 16]]), (2, [[-5, 60], [-5, 84], [5, 84], [5, 60]]), (2, [[0, 86], [-7, 96], [0, 110], [7, 96], [0, 86]])]
    return case + [(1, [[-54, -14], [-66, 4], [-54, 22], [-40, 24], [-38, 42], [-18, 52], [0, 58], [4, 40], [18, 36], [20, 20], [36, 18], [42, 2], [54, -14]]), (1, [[-40, 24], [4, 18]]), *[(2, _dot(x, y, 4)) for x, y in ((62, 30), (76, 10), (48, 52), (82, -30))]]


def _maze(k: int = 0) -> list:
    """A maze with the phone's end of the cord at the door and a heart in the middle; then the cord finds its way in."""
    k %= 2
    walls = [(0, [[-14, -88], [-88, -88], [-88, 88], [88, 88], [88, -88], [14, -88]]), (0, [[-14, -88], [-14, -58], [-58, -58], [-58, 58], [30, 58]]), (0, [[14, -88], [14, -58], [58, -58], [58, 58]]),
             (0, [[-30, 28], [30, 28], [30, -28], [-30, -28], [-30, 0]]), (2, _hrt(2, 0, 0.17))]
    if k == 0:
        return walls + [(1, _cord(0, -100, 0, -72, 2, 5)), (1, [[-8, 72], [8, 72]])]
    way = [[0, -100], [0, -44], [44, -44], [44, 72], [-73, 72], [-73, -73], [-30, -73]]
    path = [[0, -100], [0, -43], [44, -43], [44, 43], [-44, 43], [-44, 14], [-12, 10]]
    return walls[:3] + [(0, [[-30, 28], [30, 28], [30, -28], [-30, -28], [-30, -8]]), (2, _hrt(4, 0, 0.2))] + [(1, [[x + 5 * math.sin(i * 2.1), y + 5 * math.cos(i * 2.1)] for i, (x, y) in enumerate(_dense(path, 4))])] + [(1, way[:0])][:0]


def _tangle(k: int = 0) -> list:
    """A speech bubble with nothing but a tangle in it; then it has come apart and its pieces lie on the floor."""
    k %= 2
    if k == 0:
        knot = [[52 * math.sin(3 * t), 22 + 34 * math.sin(4 * t + 0.6)] for t in (2 * math.pi * i / 26 for i in range(27))]
        return [(0, [[-84, -24], [-92, 20], [-78, 66], [-30, 86], [30, 86], [78, 66], [92, 20], [78, -24], [30, -40], [-8, -40], [-46, -84], [-38, -40], [-84, -24]]), (1, knot), (2, [[96, 74], [106, 92]]), (2, [[82, 88], [84, 106]])]
    return [(0, [[-92, 10], [-88, 52], [-40, 78], [-10, 62], [-26, 40], [-6, 20], [-30, 0], [-62, -10], [-92, 10]]), (0, [[24, 76], [70, 62], [90, 24], [70, -6], [34, -6], [44, 18], [20, 36], [36, 56], [24, 76]]),
            (1, [[-30, -20], [-6, -34], [-22, -44], [6, -58], [-12, -68]]), *[(2, [[x, y], [x + 18, y + 8], [x + 16, y - 10], [x, y]]) for x, y in ((-70, -80), (-26, -90), (24, -84), (66, -78))], (1, [[-100, -98], [100, -98]])]


def _fort(k: int = 0) -> list:
    """A pointed blanket den with a flag on top: 0 somebody asleep in the doorway, 1 awake, with fairy lights down both sides."""
    k %= 2
    out = [(0, [[-98, -78], [0, 62], [98, -78], [-98, -78]]), (1, [[0, 62], [0, 92], [26, 82], [0, 74]]), (1, _arc(0, -44, 28, 28, 0, 360, 10)), (2, _arc(0, -48, 12, 9, 200, 340, 3))]
    if k == 0:
        return out + [(2, [[s * 6, -38], [s * 16, -38]]) for s in (-1, 1)] + [(1, [[46, 22], [60, 22], [46, 8], [60, 8]]), (1, [[70, 50], [88, 50], [70, 32], [88, 32]])]
    lights = [(s * x, 62 - x * 140 / 98) for s in (-1, 1) for x in (22, 44, 66)]
    return out + [(2, [[s * 10, -40], [s * 10, -32]]) for s in (-1, 1)] + [(2, [[x, y], [x - 6, y - 14], [x + 6, y - 14], [x, y]]) for x, y in lights]


def _socks(k: int = 0) -> list:
    """Two sock puppets acting on the edge of the bed; at the second step they have turned their backs."""
    k %= 2
    out = [(1, [[-98, -58], [98, -58], [98, -90], [-98, -90], [-98, -58]])]
    sock = [[-16, -58], [-14, 14], [-26, 34], [-22, 58], [0, 70], [40, 58], [46, 44], [12, 40], [44, 28], [38, 18], [16, 14], [16, -58]]
    for s in (-1, 1):
        face, x, low = (-s if k == 0 else s), s * (46, 40)[k], (0, 1)[k and s > 0]
        put = lambda a, b: [x + face * a, b - 22 * low if b > 0 else b]                                                                  # noqa: E731
        out += [(0 if s < 0 else 2, [put(a, b) for a, b in sock]), (1, _dot(*put(4, 54), 5))]
    return out + ([(1, _ray(0, 74, d, 8, 24)) for d in (50, 90, 130)] if not k else [(1, [[8, 98], [-6, 80], [8, 80], [-6, 60]])])


def _snub(k: int = 0) -> list:
    """The cat looks round; then it turns its back, tail up, not knowing anybody."""
    k %= 2
    if k:
        return [(0, [[p[0] * 1.5, p[1] * 1.5 - 18] for p in _cat(0, 0)[0]]), (0, [[34, -72], [62, -66], [70, -30], [58, 8], [66, 40], [84, 44]]), (1, [[-6, 20], [-6, -40]]), (2, [[-96, -80], [96, -80]]), (2, [[-84, 60], [-62, 78]]), (2, [[-92, 34], [-66, 40]])]
    return [(0, [[-46, 14], [-50, 66], [-26, 46], [26, 46], [50, 66], [46, 14], [30, -12], [-30, -12], [-46, 14]]), (0, [[-28, -14], [-40, -80], [40, -80], [28, -14]]), (0, [[40, -74], [74, -70], [80, -40], [64, -30]]), *[(1, _arc(s * 22, 20, 9, 11, 0, 360, 6)) for s in (-1, 1)],
            (1, [[-7, 6], [7, 6], [0, -2], [-7, 6]]), *[(2, [[s * 30, 2], [s * 74, 2 + a]]) for s in (-1, 1) for a in (10, -8)]]


def _washing(k: int = 0) -> list:
    """A sheet on the washing line with one pair of socks; then the wind in it."""
    b = (0, 22)[k % 2]
    out = [(1, [[-104, 76], [-40, 68], [40, 68], [104, 76]]), (0, [[-62, 68], [-60 + b, 10], [-66 + b, -62], [-20 + b * 1.4, -52], [24 + b, -66], [38 + b, -56], [38 + b * 0.8, 6], [32, 68]]), *[(2, [[x, 80], [x, 56]]) for x in (-56, 26, 54, 80)],
           *[(2, [[x - 6, 64], [x - 6, 34], [x + 8 + b / 3, 22], [x + 14 + b / 3, 30], [x + 6, 40], [x + 6, 64]]) for x in (54, 80)]]
    return out + [(0, [[-34 + b, 40], [-36 + b, -30]]), (0, [[6 + b, 40], [4 + b, -34]])] + ([(1, [[x, y], [x + 30, y + 3]]) for x, y in ((-104, 30), (-100, 0), (-104, -30))] if k % 2 else [])


def _house(k: int = 0) -> list:
    """Home, drawn in one length of phone cord: 0 one window lit, 1 a heart from the chimney, 2 walking home on its own legs, 3 every window lit."""
    k %= 4
    y = 14 if k == 2 else 0
    out = [(0, [[-60, -70 + y], [-60, 8 + y], [-84, 8 + y], [0, 76 + y], [34, 49 + y], [34, 74 + y], [52, 74 + y], [52, 34 + y], [84, 8 + y], [60, 8 + y], [60, -70 + y], [-60, -70 + y]]), (1, [[-14, -70 + y], [-14, -26 + y], [14, -26 + y], [14, -70 + y]])]
    lit = lambda x: [(2, _rect(12, 12, x, -10 + y)), (2, [[x, -22 + y], [x, 2 + y]])]                                                       # noqa: E731
    if k == 0:
        return out + lit(36) + [(0, _cord(-60, -84, -104, -84, 3, 7))]
    if k == 1:
        return out + lit(36) + [(1, _rect(12, 12, -36, -10)), (2, _hrt(44, 92, 0.16)), (0, _cord(60, -84, 104, -84, 3, 7))]
    if k == 2:
        return out + lit(-36) + lit(36) + [(0, [[-30, -56], [-44, -76], [-34, -96], [-18, -96]]), (0, [[30, -56], [44, -74], [62, -84], [70, -72]]), (1, [[-98, -40], [-76, -40]]), (1, [[-104, -14], [-78, -14]])]
    return out + lit(-36) + lit(36) + [(1, _arc(0, 28, 11, 11, 0, 360, 7))] + [(2, _ray(0, 0, d, 100, 118)) for d in (10, 40, 140, 170, 200, 340)]


def _kid(k: int = 0) -> list:
    """The one with the phone: 0 listening, the cord round and round, 1 caught, hair on end, 2 dancing with it, 3 dancing the other way."""
    k %= 4
    if k < 2:
        hair = [[-34, 40], [-42, 58], [-26, 60], [-22, 76], [-4, 68], [8, 80], [20, 66], [36, 64], [34, 44]] if k == 0 else [[-34, 40], [-62, 62], [-36, 62], [-44, 92], [-14, 72], [0, 104], [14, 72], [44, 92], [36, 62], [62, 62], [34, 40]]
        out = [(0, _arc(0, 30, 34, 34, 170, 370, 9)), (0, hair), (1, [[-26, -8], [-54, -30], [-62, -84], [62, -84], [54, -30], [26, -8]])]
        if k == 0:
            return out + [(1, _dot(-12, 32)), (1, _dot(12, 32)), (1, _arc(0, 18, 11, 7, 200, 340, 3)), (2, _handset(52, 24, 0.52, -80)), (2, _cord(58, -14, 90, -90, 3, 11)), (1, [[40, -32], [58, 8]])]
        return out + [(1, _arc(s * 13, 34, 8, 10, 0, 360, 6)) for s in (-1, 1)] + [(1, _arc(0, 8, 7, 9, 0, 360, 6)), (2, _handset(0, -42, 0.5)), (2, _cord(-34, -48, -84, -88, 2, 11))]
    s = 1 if k == 2 else -1
    flip = lambda pts: [[s * x, y] for x, y in pts]                                                                                      # noqa: E731
    return [(0, _arc(0, 58, 18, 18, 0, 360, 8)), (0, flip([[-18, 62], [-26, 78], [-10, 78], [-2, 90], [8, 78], [24, 80], [18, 62]])), (1, flip([[0, 40], [6, 0], [4, -20]])), (1, flip([[4, -20], [-22, -44], [-14, -84], [-30, -84]])), (1, flip([[4, -20], [34, -36], [54, -74], [66, -66]])),
            (1, flip([[2, 26], [-30, 34], [-46, 66]])), (1, flip([[2, 26], [34, 14], [58, 34]])), (2, _handset(s * -54, 80, 0.36, s * 60)), (2, flip(_cord(-62, 60, -40, -88, 4, 11)))]


def _mum(k: int = 0) -> list:
    """Her, in curlers and a dressing gown: 0 hands on hips, 1 arms wide open, 2 dancing with the receiver, 3 dancing the other way."""
    k %= 4
    s = -1 if k == 3 else 1
    lean = (0, 0, 8, -8)[k]
    head = [(0, _arc(lean, 48, 21, 22, 0, 360, 9)), *[(2, _arc(lean + x, y, 10, 9, 0, 360, 4)) for x, y in ((-22, 68), (0, 78), (22, 68))], (1, [[lean - 8, 50], [lean - 8, 54]]), (1, [[lean + 8, 50], [lean + 8, 54]])]
    gown = [(1, [[lean - 14, 26], [lean - 26, 14], [-20, -14], [-38, -72], [38, -72], [20, -14], [lean + 26, 14], [lean + 14, 26], [0, 4], [lean - 14, 26]]), (1, [[-21, -14], [21, -14]])]
    feet = [(2, [[x, -72], [x + d * 16, -86], [x - d * 4, -86], [x, -72]]) for x, d in ((-18, -1), (18, 1))]
    if k == 0:
        arms = [(0, [[q * 26, 14], [q * 56, -4], [q * 22, -16]]) for q in (-1, 1)] + [(1, [[lean - 7, 38], [lean + 7, 38]])]
    elif k == 1:
        arms = [(0, [[q * 26, 14], [q * 60, 20], [q * 88, 44]]) for q in (-1, 1)] + [(1, _arc(0, 42, 9, 7, 200, 340, 3)), (2, _hrt(0, -40, 0.15))]
    else:
        arms = [(0, [[lean - s * 26, 14], [-s * 54, 34], [-s * 60, 66]]), (0, [[lean + s * 26, 14], [s * 56, 0], [s * 76, 22]]), (1, _arc(lean, 42, 9, 7, 200, 340, 3)), (2, _handset(-s * 66, 82, 0.34, s * 40))]
    return head + gown + feet + arms


def _shoes(k: int = 0) -> list:
    """Her slippers: 0 side by side, 1 one of them tapping, 2 a big pair and a small pair."""
    k %= 3
    if k == 2:
        return _slipper(-50, 26, 1.0) + _slipper(42, 26, 1.0) + [(2, st) for x in (-36, 34) for _, st in _slipper(x, -56, 0.66)] + [(1, [[-104, 4], [104, 4]]), (1, [[-84, -72], [84, -72]])]
    lift = _slipper(46, -4, 1.1)
    if k == 1:
        lift = [(r, [[46 + (x - 6) * 0.86 - y * 0.42 - 30, -20 + (x - 6) * 0.42 + y * 0.86] for x, y in st]) for r, st in _slipper(46, -4, 1.1)] + [(2, _arc(60, -28, r, r, 320, 380, 3)) for r in (44, 58)]
    return _slipper(-52, -4, 1.1) + lift + [(2, [[-104, -26], [104, -26]]), *([(2, [[x, 60], [x, 82]]) for x in (-28, 0, 28)] if k else [(2, _ray(0, 30, d, 40, 60)) for d in (60, 90, 120)])]


def _note(k: int = 0) -> list:
    """A folded note coming under the door; then it is through, and open."""
    k %= 2
    if k == 0:
        return [(1, [[-90, -10], [-90, 94], [90, 94], [90, -10], [-90, -10]]), (1, _dot(66, 40, 7)), (0, [[-36, -10], [-46, -72], [34, -80], [36, -10]]), (2, _hrt(-4, -46, 0.18)), (2, [[-104, -18], [-50, -18]]), (2, [[50, -18], [104, -18]])]
    return [(0, [[-66, -70], [-54, 76], [30, 82], [66, 48], [60, -76], [-66, -70]]), (0, [[30, 82], [32, 50], [66, 48]]), (2, _hrt(0, 8, 0.36)), (1, [[-38, -48], [40, -52]]), (1, [[-36, 54], [14, 58]])]


def _mugs(k: int = 0) -> list:
    """Two mugs of cocoa, steam going one way and then the other."""
    q = (1, -1)[k % 2]
    out = []
    for x, w, role in ((-44, 30, 0), (48, 24, 2)):
        h = 26 + w
        out += [(role, [[x - w, 8], [x - w + 5, 8 - h], [x + w - 5, 8 - h], [x + w, 8], [x - w, 8]]), (role, _arc(x + w - 2, -14, 15, 15, 80, -80, 5)), (1, [[x, 22], [x + q * 9, 38], [x - q * 9, 56], [x + q * 6, 74]])]
    return out + [(2, _hrt(-46, -22, 0.15)), (1, [[-92, -52], [96, -52]])]


MINE = {"hall_dialphone": (_phone, 4, {11: 150}, "the phone in the hall: ringing, off the hook, skipping with its own cord, asleep", 3, {"night", "story"}),
        "spilled_mixtape": (_tape, 2, {11: 140}, "a mixtape winding back, then its tape spilled out", 2, {"music", "time"}),
        "cobweb_calendar": (_days, 2, {8: 155}, "days crossed off, then cobwebs on the calendar", 2, {"time", "playful"}),
        "sill_sitter": (_sill, 2, {11: 115}, "somebody alone on a window seat, then with a cat", 1, {"night", "story"}),
        "bedroom_door": (_doorway, 3, {11: 125}, "a bedroom door: shut with light under it, ajar, open", 2, {"night", "story"}),
        "landing_keyhole": (_keyhole, 2, {11: 135}, "an eye at a keyhole, then nearly shut", 2, {"face", "playful"}),
        "cat_in_the_coat": (_coat, 2, {8: 150}, "a coat that looked like somebody, then the cat in its collar", 2, {"animal", "playful"}),
        "nosey_receivers": (_pair, 2, {11: 140}, "two receivers nose to nose, then their cords tied in a heart", 3, {"love"}),
        "cross_cushion": (_cushion, 2, {8: 160}, "a cross heart cushion, then hugged until it smiles", 3, {"love", "face"}),
        "candle_cupcake": (_cupcake, 2, {8: 160}, "a cupcake with a candle, then a bite out of it", 2, {"food", "party"}),
        "cord_maze": (_maze, 2, {8: 160}, "a maze with a heart in it, then the cord finding the way", 3, {"playful", "love"}),
        "tangle_bubble": (_tangle, 2, {11: 160}, "a speech bubble with a tangle in it, then in pieces", 3, {"playful"}),
        "blanket_fort": (_fort, 2, {11: 120}, "a blanket den: asleep in the doorway, then awake with fairy lights", 2, {"night", "playful"}),
        "sock_players": (_socks, 2, {11: 150}, "two sock puppets acting, then back to back", 3, {"playful"}),
        "snubbing_cat": (_snub, 2, {8: 155}, "a cat looking round, then turning its back", 2, {"animal", "playful"}),
        "sock_washing": (_washing, 2, {11: 150}, "a sheet and one pair of socks on the washing line", 2, {"playful"}),
        "cord_house": (_house, 4, {8: 165}, "home: one window lit, a heart for smoke, walking home, all lit up", 3, {"love", "story"}),
        "curly_cord_kid": (_kid, 4, {11: 150}, "somebody on the phone: listening, caught, dancing with the cord", 4, {"dance", "face"}),
        "curler_mum": (_mum, 4, {11: 150}, "a mum in curlers: hands on hips, arms open, dancing", 4, {"dance", "playful"}),
        "pompom_slippers": (_shoes, 3, {11: 130}, "slippers with pom-poms: waiting, tapping, big ones and small ones", 2, {"night", "playful"}),
        "note_under_door": (_note, 2, {11: 125}, "a note coming under a door, then open", 2, {"love", "story"}),
        "cocoa_pair": (_mugs, 2, {11: 125}, "two mugs of cocoa, steaming", 1, {"food", "calm"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: a word written like cord, and the seven ways the title is printed --------------------------------------------------------

def written(text: str, font: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word in one of the fonts, its letters taking the colours in turn, no wider than 2 x width."""
    glyphs = [g for g in m.glyph_strokes(text, font, height, 0, 10 ** 6) if g]
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = min(1.25, 2 * width / (max(xs) - min(xs))), (max(xs) + min(xs)) / 2
    out = []
    for i, g in enumerate(glyphs):
        out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _bulbs(y: float, sag: float, colors: tuple, n: int = 8, reach: float = 330) -> list[list[int]]:
    """A string of fairy lights right across the wall."""
    at = lambda f: [reach * f, y - sag * (1 - f * f)]                                                                                    # noqa: E731
    out = _lines([[at(-1 + i / 4) for i in range(9)]], "white")
    for i in range(n):
        x, z = at(-1 + (2 * i + 1) / n)
        out += _lines([[[x, z], [x - 13, z - 32], [x + 13, z - 32], [x, z]]], colors[i % len(colors)])
    return out


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str, str]:
    """The title, in parts and then whole, another way each time: (points, motion, how, the words)."""
    k %= 7
    if k == 0:          # shouted down the phone
        bubble = [[-330, -60], [-330, 190], [330, 190], [330, -60], [-90, -60], [-190, -210], [-170, -60], [-330, -60]]
        return written("SHUT UP", "Futural", ("white",), 170, 290, room - 12, 0, 66) + _lines([bubble], "yellow"), {11: 130}, "in a shout", "SHUT UP"
    if k == 1:          # over the light under the door, her slippers in it
        feet = [(st, "white") for x in (-100, 100) for _, st in _slipper(x, -158, 1.7, 1 if x > 0 else -1)]
        return written("MY MOMS", "Futural", ("yellow",), 180, 310, room - 44, 0, 70) + [p for st, c in feet for p in _lines([st], c)] + _lines([[[-330, -190], [330, -190]]], "blue"), {11: 120}, "over the light under the door", "MY MOMS"
    if k == 2:          # with the cord for an underline, and the receiver on the end of it
        return written("CALLING", "Futural", ("white",), 170, 310, room - 52, 0, 70) + _lines([_cord(-320, -190, 150, -190, 7, 26)], "yellow") + _lines([_handset(240, -150, 1.2, 14)], "blue"), {11: 135}, "underlined by the cord", "CALLING"
    if k == 3:          # the peak: rays all round
        rays = [p for i, d in enumerate((40, 65, 90, 115, 140, 220, 245, 270, 295, 320)) for p in _lines([_ray(0, 0, d, 210, 325)], SIX[i % 6])]
        return written("SHUT UP", "Futural", SIX, 210, 328, room - 22) + rays, {11: 130}, "in every colour, rays round it", "SHUT UP"
    if k == 4:          # under the fairy lights
        return written("MY MOMS", "Futural", SIX[::-1], 210, 328, room - 52, 0, -60) + _bulbs(270, 90, SIX), {11: 125}, "under the fairy lights", "MY MOMS"
    if k == 5:          # ringing, both sides
        rings = [p for i, r in enumerate((60, 105)) for s in (-1, 1) for p in _lines([_arc(0, s * 130, r * 2.4, r * 1.2, 40 if s > 0 else 220, 140 if s > 0 else 320, 5)], SIX[(2 * i + s) % 6])]
        return written("CALLING", "Futural", SIX, 200, 328, room - 26) + rings, {11: 140}, "ringing", "CALLING"
    note = [[-300, -250], [-300, 270], [210, 270], [300, 190], [300, -250], [-300, -250]]          # the last: whole, on a note
    each = (room - 9) // 3
    return written("SHUT UP", "Futural", ("yellow",), 110, 240, each, 0, 150) + written("MY MOMS", "Futural", ("white",), 110, 240, each, 0, 5) + written("CALLING", "Futural", ("yellow",), 110, 240, each, 0, -140) + _lines([note], "blue"), \
        {11: 105}, "whole, on a note", "SHUT UP MY MOMS CALLING"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .5, 1.5, 1.8, 2, 2.5, 3.5, 4, 4.5, 5.5, 5.8, 6, 6.5, 7.33)     # beats into the two-bar loop: the kicks, and the open hats on the half beats
CLAPS = (1, 3, 5, 7)
LAST_ODD = 0                                               # the two-bar loop starts on even bars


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
    """The bell: a ring, a wavier ring, a ring; the clap is the clapper."""
    return (lambda i: m.spec((m.RING, m.WAVY_RING, m.SAW_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], size=(0, 110, 40, 150)[i % 4], rotate=(236, 168)[i % 2], hmove=(232, 0)[i % 2], zoom=(0, 200)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=200)


def curls(a, b, k):
    """The curly cord: coils winding up and down."""
    return (lambda i: m.spec((m.SPIRAL, m.SINE, m.SWIRL)[(i + k) % 3], "arcs", color=a, rotate=(246, 172)[i % 2], hmove=(0, 230)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.ZIGZAG, color=b, hmove=248, rotate=(64, 30)[k % 2])


def under_door(a, b, k):
    """The light under the door: one line, two, a line, sliding across the floor and up the wall."""
    return (lambda i: m.spec((m.LINE, m.RAILS, m.DASH)[(i + k) % 3], color=(a, b)[i % 2], vmove=(240, 226)[i % 2], rotate=(64, 58, 6)[i % 3], wave=(0, 170)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=244, zoom=195)


def torchlight(a, b, k):
    """A torch waved about the room."""
    return (lambda i: m.spec((m.VEE, m.Y3, m.FAN5)[(i + k) % 3], color=a, rotate=(232, 160, 246)[i % 3], hmove=(238, 0)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=240, zoom=205)


def bedsprings(a, b, k):
    """Bouncing on the bed: zigzags and arches, up and down."""
    return (lambda i: m.spec(*((m.ZIGZAG, "lines"), (m.ARCHES, "arcs"), (m.STAIRS, "lines"))[(i + k) % 3], color=(a, b)[i % 2], vmove=(248, 238)[i % 2], size=(0, 60)[i % 2], rotate=(64, 0)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=246)


def fairylights(a, b, k):
    """Fairy lights: small stars and big ones."""
    return (lambda i: m.spec((m.STAR12, m.STAR5, m.STAR8, m.STAR7)[(i + k) % 4], color=(a, b)[i % 2], size=(120, 0, 70, 0)[i % 4], rotate=(238, 166)[i % 2], hmove=(236, 0)[i % 2], vmove=(0, 236)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246)


def footsteps(a, b, k):
    """Somebody coming down the hall: posts, left and right."""
    return (lambda i: m.spec((m.VLINE, m.SIDES, m.BARS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(246, 230)[i % 2], rotate=(26, 38)[i % 2] if i % 3 else 32)), lambda i: m.spec(m.STAR8, color=b, rotate=242, zoom=205)


def pillowfight(a, b, k):
    """Pillows: boxes and diamonds thrown across the room."""
    return (lambda i: m.spec((m.BOX, m.DIAMOND, m.HOURGLASS)[(i + k) % 3], color=(a, b)[i % 3 == 1], rotate=(240, 168)[i % 2], hmove=(244, 0)[i % 2], vmove=(0, 240)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=248, zoom=205)


def wallpaper(a, b, k):
    """The flowers on the wallpaper, turning."""
    return (lambda i: m.spec((m.FLOWER, m.PETALS, m.BLOOM)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(242, 164)[i % 2], size=(20, 0)[i % 2], hmove=(0, 226)[i % 2])), lambda i: m.spec(m.TREFOIL, color=b, rotate=248)


LISTS = {f.__name__: f for f in (ringing, curls, under_door, torchlight, bedsprings, fairylights, footsteps, pillowfight, wallpaper)}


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
            top = icons.icon(name, k, colors, size * 0.64, 0, 104, **how)
            low = written(said.capitalize(), "Script", (colors[2],), 190, 290, max(12, self.room(bar(n, beat)) - len(top)), 0, -200)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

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

    def title(self, n: float, beat: float):
        """The next way of printing the title."""
        points, motion_, how, words = the_title(self.titles, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, None, f"title:{self.titles}", words)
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

W, Y, B, C = m.WHITE, m.GOLD, m.BLUE, m.CYAN


def _feet(s: Score, n: int, beat: float, k: int) -> None:
    """The light under the door with two feet in it, nearer each time: bare lines, for the haze."""
    y, half, gap = ((-120, 70, 34), (-190, 110, 60), (-260, 160, 100))[k]
    floor = [((-335, y), (-half - gap / 2, y)), ((-half + gap / 2, y), (half - gap / 2, y)), ((half + gap / 2, y), (335, y))]
    legs = [((x + d, y), (x + d * 1.15, y + (70, 150, 480)[k])) for x in (-half, half) for d in (-gap / 2, gap / 2)]
    s.pic(n, beat, f"Haze: feet in the light under the door, {('far off', 'nearer', 'here')[k]}", m.segs(floor, "yellow") + m.segs(legs, "white" if k == 2 else "blue"), {11: (130, 150, 180)[k]}, 23, "feet")


def _rays(s: Score, n: float, beat: float, what: str, lines: list, color: str, motion_: dict, line: int | None = None) -> None:
    s.pic(n, beat, f"Haze: {what}", m.segs(lines, color), motion_, line, "haze:own")


def _lights_out(s: Score) -> None:
    """Bars 0-7, no drums: a thing for every phrase, each on its long vowel."""
    s.dark(-1.2, "dark")
    _rays(s, 0, 0.2, "a line of light under a door", [((-335, -200), (335, -200))], "yellow", {11: 140}, 0)
    s.icon(0, 2.1, "spilled_mixtape", 0, NIGHT, "A mixtape, winding back", 0, 290, {11: 135}, word=True)
    s.icon(1, 0.6, "cobweb_calendar", 0, ("white", "blue", "yellow"), "The days crossed off", 0, 285, {8: 150})
    s.icon(1, 2.5, "sill_sitter", 0, NIGHT, "Alone on the window seat", 1, 300, {11: 112})
    s.icon(2, 1.0, "bedroom_door", 1, SILL, "The door opens a crack", 2, 290, {11: 125})
    s.icon(2, 2.9, "landing_keyhole", 0, NIGHT, "An eye at the keyhole", 2, 290, {11: 150})
    s.icon(3, 0.6, "cat_in_the_coat", 0, ("blue", "white", "yellow"), "Only a coat and a cap on a stand", 3, 290, {8: 150})
    s.icon(3, 2.6, "nosey_receivers", 0, ("yellow", "white", "blue"), "Two receivers, nose to nose", 3, 300, {11: 140})
    s.icon(4, 0.7, "cross_cushion", 0, NIGHT, "A heart cushion, cross", 4, 270, {11: 165})
    s.icon(4, 2.7, "candle_cupcake", 0, ("white", "blue", "yellow"), "A cupcake with one candle", 4, 275, {8: 150}, word=True)
    s.icon(5, 0.8, "cord_maze", 0, ("blue", "yellow", "white"), "A maze, a heart in the middle", 5, 290, {11: 145})
    s.icon(5, 2.6, "tangle_bubble", 0, ("white", "yellow", "blue"), "Out comes a tangle", 5, 290, {11: 175})
    s.icon(6, 1.1, "blanket_fort", 0, NIGHT, "A blanket den, somebody asleep in it", 6, 300, {11: 115})
    s.icon(6, 2.8, "blanket_fort", 1, NIGHT, "Every fairy light on", 6, 300, {11: 135})
    s.icon(7, 0.8, "sock_players", 0, ("blue", "white", "yellow"), "Two sock puppets, acting", 7, 290, {11: 150})
    s.icon(7, 2.0, "snubbing_cat", 1, ("white", "blue", "yellow"), "The cat turns its back", 7, 285, {11: 130})


def _hall_phone(s: Score) -> None:
    """Bars 8-15: refrain 1. Lamp yellow; the phone rings; the title in three parts."""
    s.drop(8, [m.spec(m.SUN, "arcs", color=Y, rotate=246), m.spec(m.STAR12, color=W, rotate=238), m.spec(m.RING, "arcs", color=Y, size=40, rotate=214, hmove=230), m.spec(m.FAN5, color=B, rotate=246, zoom=200),
               m.spec(m.SAW_RING, "arcs", color=Y, rotate=244), m.spec(m.STAR8, color=W, rotate=250)], "DROP 1: the drums and the hall light come on")
    s.icon(8, 2, "hall_dialphone", 0, LAMP, "The phone in the hall is ringing", 8, 290, {8: 204}, "corners")
    s.beams(9, 0, "ringing", Y, W, 2, 0)
    s.icon(9, 2.1, "curly_cord_kid", 0, LAMP, "Somebody listening, the cord round and round", 8, 290, {8: 204}, "posts")
    s.beams(10, 0, "curls", Y, B, 2, 0)
    s.icon(10, 2, "cord_house", 0, LAMP, "Home, one window lit", 9, 290, {8: 178}, "corners", word=True)
    s.beams(11, 0, "under_door", Y, W, 2, 0)
    s.icon(11, 2.1, "note_under_door", 0, ("white", "yellow", "blue"), "A note comes under the door", 9, 290, {11: 175}, "posts")
    s.title(12, 0.3)
    s.title(12, 2.1)
    s.builtin(13)
    s.beams(14, 0, "bedsprings", Y, B, 1.8, 0)
    s.title(14, 2)
    s.logo(15, 0, "knot_halo", ("yellow", "white"), {6: 165})
    s.rise(15, 1.7, 1.2, lambda i: m.spec((m.LINE, m.X, m.STAR8)[min(2, i)], color=(B, W, Y)[i % 3], rotate=(64, 40, 210)[min(2, i)], zoom=205, vmove=(225, 0)[i % 2]), "RISER: somebody on the stairs")


def _hour_later(s: Score) -> None:
    """Bars 16-23: verse 2. The same eight lines, the same things, each a turn further on; the drums between them."""
    s.drop(16, [m.spec(m.STAR12, color=C, rotate=244), m.spec(m.Y3, color=W, rotate=242, zoom=200), m.spec(m.WEDGES, color=C, rotate=240), m.spec(m.STAR8, color=Y, rotate=248), m.spec(m.SPIRAL, "arcs", color=C, rotate=246),
                m.spec(m.SUN, "arcs", color=W, rotate=246)], "DROP: the voice alone over the drums", 1.6)
    s.icon(16, 1.6, "spilled_mixtape", 1, SOFT, "The tape has spilled", 12, 295, {11: 205})
    s.beams(16, 3, "curls", C, W, 1.4, 1)
    s.icon(17, 0.6, "cobweb_calendar", 1, SILL, "Cobwebs on the calendar", 12, 285, {8: 185}, "posts")
    s.icon(17, 2.5, "sill_sitter", 1, SOFT, "The cat has come to sit there too", 13, 300, {11: 135})
    s.beams(18, 0, "torchlight", C, Y, 1, 0)
    s.icon(18, 1.2, "bedroom_door", 0, SOFT, "The door shut, the cord going under it", 14, 290, {11: 150})
    s.icon(18, 2.9, "landing_keyhole", 1, SILL, "The eye has seen enough", 14, 290, {11: 175})
    s.icon(19, 0.6, "cat_in_the_coat", 1, SOFT, "It was the cat in the coat", 15, 290, {8: 185})
    s.icon(19, 2.8, "nosey_receivers", 1, ("cyan", "white", "yellow"), "The two cords have tied themselves in a heart", 15, 300, {11: 160})
    s.icon(20, 0.7, "cross_cushion", 1, SOFT, "The cushion, hugged until it smiles", 16, 280, {11: 200})
    s.icon(20, 2.7, "candle_cupcake", 1, SILL, "One bite gone", 16, 280, {8: 188}, "rays")
    s.icon(21, 0.8, "cord_maze", 1, ("cyan", "yellow", "white"), "The cord finds the way in", 17, 290, {11: 190})
    s.icon(21, 2.6, "tangle_bubble", 1, SILL, "What was said, in pieces on the floor", 17, 290, {11: 195})
    s.beams(22, 0, "pillowfight", C, W, 1, 0)
    s.icon(22, 1.2, "sock_washing", 0, SILL, "Washing on the line", 18, 290, {11: 165})
    s.icon(22, 2.8, "sock_washing", 1, SILL, "The wind gets into it", 18, 290, {11: 200})
    s.icon(23, 0.8, "sock_players", 1, SOFT, "The sock puppets, back to back", 19, 290, {11: 165})
    s.logo(23, 2.5, "knot_badge", ("cyan", "white"), {8: 175})


def _haze(s: Score) -> None:
    """Bars 24-31: nothing but beams. Something falls, everything spills, something goes numb; then the feet at the door."""
    s.haze(24, 0.6, "light_sheet_sweep", ("blue",), "Haze: one sheet of light", 20)
    s.haze(24, 2.6, "searchlights", ("cyan", "blue"), "Haze: two beams looking for each other", 20)
    _rays(s, 25, 1.6, "beams leaning over", [((-335 + 95 * i, 330), (-240 + 95 * i, -330)) for i in range(5)], "cyan", {11: 180}, 20)
    _rays(s, 25, 3.5, "they fall flat", [((-335, -290 + 60 * i), (335, -330 + 90 * i)) for i in range(4)], "blue", {11: 200}, 20)
    s.haze(26, 2.2, "rolling_swell", ("blue", "cyan"), "Haze: a swell gathering", 21)
    s.haze(27, 0, "fan_swing", ("cyan", "white"), "Haze: a fan opens and shuts", 21)
    s.haze(27, 1.8, "scissor_planes", ("blue", "white"), "Haze: blades of light through the room", 21)
    _rays(s, 27, 3.6, "all of it spills", [((0, 330), (-335 + 134 * i, -330)) for i in range(6)], "white", {6: 150}, 21)
    s.haze(28, 2.2, "harp_sweep", ("cyan", "blue"), "Haze: a harp of beams, swept", 22)
    s.haze(29, 0.4, "three_planes", ("blue", "cyan"), "Haze: three sheets tilting", 22)
    s.haze(29, 2.0, "gateway", ("blue", "white"), "Haze: a doorway of light", 22)
    _rays(s, 29, 3.5, "one thin line, nearly nothing", [((-335, 0), (335, 0))], "blue", {11: 120}, 22)
    _rays(s, 30, 2.2, "a torch along the landing", [((-335, -330), (335, y)) for y in (-190, 0, 190)], "yellow", {11: 190}, 23)
    _feet(s, 30, 3.7, 0)
    _feet(s, 31, 1.0, 1)
    _feet(s, 31, 2.0, 2)


def _everybody(s: Score) -> None:
    """Bars 32-39: the peak and the only rainbow. She has found the phone, and she dances."""
    s.rainbow, six = True, m.RAINBOW
    s.drop(32, [m.spec(m.STAR12, color=six[0], rotate=246), m.spec(m.PETALS, "arcs", color=six[1], rotate=236), m.spec(m.WEDGES, color=six[2], rotate=216, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=248),
                m.spec(m.STAR8, color=six[4], rotate=250), m.spec(m.SAW_RING, "arcs", color=six[5], rotate=246)], "DROP 2: every light in the house")
    s.icon(32, 2, "curler_mum", 2, SIX, "It is her, and she is dancing", 24, 300, {8: 218}, "corners")
    s.beams(33, 0, "fairylights", W, W, 2, 0)
    s.icon(33, 2.1, "curly_cord_kid", 2, SIX, "So does the one with the phone", 24, 300, {8: 218}, "posts")
    s.haze(34, 0, "fan_swing", ("red", "yellow", "cyan"), "Haze: a fan of every colour, thrown open", 24)
    s.icon(34, 2, "cord_house", 3, SIX, "Home, every window lit", 25, 290, {8: 200}, "corners", word=True)
    s.builtin(35)
    s.beams(36, 0, "wallpaper", W, W, 1.5, 0)
    s.title(36, 1.6)
    s.title(36, 3.2)
    s.title(37, 0.8)
    s.beams(37, 2.3, "pillowfight", W, W, 1.7, 1)
    s.icon(38, 0.2, "hall_dialphone", 2, SIX, "The phone skips with its own cord", 27, 300, {8: 218}, "corners")
    s.icon(38, 2, "cord_house", 2, SIX, "The house walks home", 27, 290, {8: 214}, "posts")
    s.logo(38, 3.8, "knot_rainbow", SIX[:2], {6: 186})
    s.rise(39, 1.6, 1.2, lambda i: m.spec((m.STAR12, m.WEDGES, m.STAR8)[i % 3], color=six[(2 * i) % 7], rotate=(236, 214)[i % 2], zoom=215), "RISER: sparks")


def _caught(s: Score) -> None:
    """Bars 40-47: the voice has gone and the band fades. Caught; forgiven; hung up; the light under the door goes out."""
    s.rainbow = False
    s.drop(40, [m.spec(m.FAN5, color=Y, rotate=240), m.spec(m.LINE, color=W, vmove=236), m.spec(m.STAR8, color=Y, rotate=232), m.spec(m.RAILS, color=B, vmove=240), m.spec(m.WEDGES, color=Y, rotate=222), m.spec(m.RING, "arcs", color=W, rotate=214, hmove=228)],
           "DROP, small: the bedroom light goes on")
    s.icon(40, 2, "curler_mum", 0, LAMP, "Hands on hips, in the doorway", None, 295, {11: 140})
    s.icon(40, 3.7, "curly_cord_kid", 1, ("white", "yellow", "blue"), "Caught", None, 295, {11: 185})
    s.beams(41, 1.6, "footsteps", Y, B, 1.5, 1)
    s.icon(41, 3.3, "curler_mum", 1, LAMP, "Arms wide open", None, 295, {11: 130})
    s.title(42, 1.6)
    s.icon(43, 1, "hall_dialphone", 3, LAMP, "The phone, hung up, asleep", None, 285, {11: 115})
    hanger = [_rect(334, 170, 0, -60), _arc(0, 190, 70, 70, -50, 230, 10)]
    s.pic(43, 3.2, f"Credit: {MAKER} on a door hanger", written(MAKER, "Futural", ("yellow",), 160, 300, 104, 0, -60) + _lines(hanger, "white"), {11: 110}, None, "credit", MAKER)
    s.icon(44, 3.6, "cocoa_pair", 0, LAMP, "Two mugs of cocoa", None, 285, {11: 120})
    s.logo(45, 1.6, "knot_target", ("yellow", "white"), {8: 150})
    s.icon(45, 3.4, "pompom_slippers", 2, LAMP, "A big pair of slippers and a small pair", None, 290, {11: 112})
    _rays(s, 46, 1.6, "the light under the door", [((-335, -200), (335, -200))], "yellow", {11: 110})
    s.dark(bar(END), "the light under the door goes out")


PARTS = (_lights_out, _hall_phone, _hour_later, _haze, _everybody, _caught)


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
