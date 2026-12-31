"""With Them, Young Thug: one paper doll, cut out of a folded sheet, that turns out to be a whole chain.

    .venv/bin/python -m shows.tracks.with_them             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.with_them --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.with_them --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.with_them --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/with-them.mp3, 197.747 s decoded, the row's own length)
  Tempo    Combs over the low end, the snare and the hats each peak at 132.00 BPM. It is felt at half that: one snare a bar.
  Bar one  0.180 s, so bar n starts at 0.180 + 1.81818 n. The bass comes in on bar lines 4, 28, 44, 60, 84 and 100, each 16-24 ms
           before a 0.189 s grid, and the last eight bars have no voice, so their hats and snare can be read bare: all on the same grid.
  Drums    One two-bar loop, starting on even bars. Low hits on beats 0, 3, 3.5, 5, 5.5, 6.5 and 7; the snare on 2 and 6; hats on every
           eighth, with a triplet roll on beat 7. So the busy half of the loop is beats 3 to 6, and that is where the lists play it.
  Holes    No drums or bass in bars 0-3 and 20-27. Everything but the voice stops on beat 2 of bars 19, 59, 67, 83 and 99, and on beat 1.5
           of bar 43. Those holes are the dark before each drop: it starts at beat 1.6, as the last note goes, so the list can be sent.
  Voice    Far louder than the backing in its own band, so a map of it by sixteenths (less the bare last eight bars) shows each phrase.
           The second refrain half is a line a bar: a pickup on about beat 3 to 3.5, the title on beats 1 to 2 of the next bar.
           The refrain is the same recording all three times (bars 4, 44, 84). The lyrics page's own times are up to 3 s out in the first two
           refrains, so the places here come from the map. Not certain: the words inside the long lines of 4-11 and 28-35 (half a beat or
           more), and which words the quiet start of bar 4 holds.

  bars     what is heard                      what is seen
  0-3      a voice on its own                 a sheet of paper, folded; half a doll drawn on the fold; scissors along the dashes
  4-11     refrain, four long lines           DROP: the paper opens. Two dolls, a balloon for a head, a rabbit, carrots, a moon, a surfer
  12-19    refrain, eight short lines         THE CHAIN GROWS from one doll to eight; toy bricks and the title between
  20-27    no drums                           NIGHT, white and pink: a paper car, a cut snowflake, a torn heart taped up, notes, a watch, a dancer
  28-35    verse 1, long lines                DROP, green: a dunk, wind-up teeth, a necklace, a paper boat, an angel
  36-43    verse 1, a line a bar              a toy helicopter, a banana skin, a zipped-up bubble, cup phones, a bean, a cat, the roof, an egg
  44-51    refrain again                      DROP, pink: the same things a moment later: everything has moved on. A balloon (built-in)
  52-59    the short lines again              THE CHAIN SWAPS HATS; the title three ways
  60-67    second bridge                      DROP, HAZE ONLY: streamers, scissor blades and paper fans of light. RISER
  68-83    verse 2                            DROP: a bird (built-in). Green: doll clothes with tabs, a gift, slime, a jack-in-the-box, lemons, a mask
  84-91    refrain, third time                PEAK, THE ONLY RAINBOW: all of it in pairs
  92-99    the short lines, last time         the chain two, four, five, six; then every doll stands on a letter of the title
  100-107  the beat with nobody on it         DROP, small: credits; the chain folds up, eight, four, one; it waves; dark

THE MOTIF is the chain. "Them" is how many there are: one, eight, three with other hats on, eight in colour, and folded back into one.
THE LEAD is one doll in a frock, round head, two dots and a smile, arms out for the next hand.
A WORD THAT KEEPS COMING BACK: the title has eight letters and the chain eight dolls. `the_title(k)` prints it eight ways.
COLOUR: white is paper, hot pink is the crayon, green is the drums' verses. Nothing else but between PEAK and CALM.
TYPE: Futural leaning to the right, or a letter to a fold. Frames with letters only ever bend.
WORDS: the page is optional, read at runtime; WORDS lets a few plain words through by digest. Pictures and times are the same without it.
Lines about weapons, drugs, money for it or bed get a helicopter toy, sleeping dolls, lemons, streamers. No size pulse anywhere.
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

TITLE = "With Them"
ARTIST = "Young Thug"
AUDIO = "music/with-them.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "with-them-lyrics.txt"
DURATION = 197.747

BPM = 132.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.180
END = 108                                     # the loop is cut off on this bar line, 1.2 s before the file ends
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.8                                # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "scissors"), (4, "refrain 1"), (12, "the chain grows"), (20, "night"), (28, "verse 1"), (36, "verse 1: quick lines"), (44, "refrain 2"),
            (52, "the hats"), (60, "HAZE"), (68, "verse 2"), (76, "verse 2: slime"), (84, "refrain 3: RAINBOW"), (92, "all eight"), (100, "folded up"))
DROPS = (4, 28, 44, 60, 68, 84, 100)
PEAK, CALM = 84, 100                          # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("with-them")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {26.35: ("prog:animation_b:8", 4.4), 45.45: ("prog:christmas:75", 3), 68: ("prog:animation_a:10", 4)}       # bar: (a dancer / a balloon / a bird, beats)
WORD = "WITH THEM"
LETTERS = "WITHTHEM"
MAKER = "YOUNG THUG"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
PAPER, CRAYON, GRASS = ("white", "purple", "green"), ("purple", "white", "green"), ("green", "white", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  refrain 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_LONG = ((0, 1.9), (2, 0.0), (3, 3.0), (5, 3.2))                                                 # bars after a refrain's first
_SHORT = ((7, 3.5), (8, 3.5), (9, 3.2), (10, 3.0), (11, 3.0), (12, 3.0), (13, 3.0), (14, 3.0))
ONSETS = tuple(
    [(1, 0.2), (3, 2.9), (4, 0.4)] + [(4 + n, b) for n, b in _LONG + _SHORT] +
    [(19, 3.2), (21, 3.0), (23, 3.0), (25, 3.0)] + [(27, 3.3), (29, 3.0), (31, 3.0), (33, 3.0)] + [(35 + k, 2.0) for k in range(8)] +
    [(44 + n, b) for n, b in _LONG + _SHORT] + [(60, 0.0), (61, 3.0), (63, 3.0), (65, 3.0), (67, 3.0)] +
    [(68 + k, 0.0) for k in range(8)] + [(76 + k, 0.3) for k in range(8)] + [(84 + n, b) for n, b in _LONG + _SHORT])

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {4: (-6, "d37d96b42ad4"), 15: (-5, "11a62c23412b"), 21: (-1, "6f021f0268d5"), 27: (-2, "1df1fcc3cb5a"), 29: (-2, "96f16e929047"), 32: (-1, "815135dfdf4e"), 49: (-7, "5c7732c423fb"), 59: (-3, "f464d7d71c06")}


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
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only marks the places that use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _seg(*pts) -> list:
    return [list(p) for p in pts]


def _box(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _heart(x: float, y: float, s: float, turn: float = 0) -> list:
    pts = [(0, -88), (-80, 2), (-92, 40), (-62, 76), (-26, 72), (0, 42), (26, 72), (62, 76), (92, 40), (80, 2), (0, -88)]
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return [[x + s * (px * c - py * n), y + s * (px * n + py * c)] for px, py in pts]


ARMS = {"out": ((62, 30), (60, 15), (19, 11)), "up": ((54, 82), (67, 73), (20, 13)), "down": ((47, -16), (35, -23), (18, 8)), "hold": ((40, 4), (30, -5), (17, 9))}


def _body(left: str = "out", right: str = "out", frock: bool = True) -> list:
    """The outline of a paper doll from the neck down, cut in one line."""
    hem = [(38, -40), (18, -42), (18, -88), (4, -88), (4, -42)] if frock else [(17, -28), (22, -88), (6, -88), (0, -34)]
    side = lambda how: [(9, 40), *ARMS[how], *hem]                                             # noqa: E731
    return [[-x, y] for x, y in side(left)] + [[x, y] for x, y in side(right)[::-1]]


def _face(mood: int = 0) -> list:
    """Two dots and a mouth: 0 smiling, 1 asleep, 2 sorry, 3 amazed."""
    eyes = [_seg((s * 9, 69), (s * 9, 62)) if mood != 1 else _seg((s * 13, 64), (s * 5, 64)) for s in (-1, 1)]
    return eyes + [{0: _arc(0, 57, 9, 7, 200, 340, 3), 1: _seg((-4, 53), (4, 53)), 2: _arc(0, 48, 8, 6, 20, 160, 3), 3: _arc(0, 52, 4, 5, 0, 360, 4)}[mood]]


def _hat(kind: str, y: float = 0) -> list:
    """Something for a doll's head: a paper crown, a top hat, a cap, a bow, headphones, a bowler."""
    return [[[p[0], p[1] + y] for p in s] for s in {
        "crown": [_seg((-22, 80), (-28, 106), (-12, 93), (0, 109), (12, 93), (28, 106), (22, 80), (-22, 80))],
        "top": [_seg((-36, 82), (36, 82)), _seg((-21, 82), (-23, 114), (23, 114), (21, 82))],
        "cap": [_seg((-23, 74), (-19, 90), (0, 98), (19, 90), (23, 74), (52, 70), (46, 78), (22, 80))],
        "bow": [_seg((0, 88), (-26, 104), (-26, 76), (0, 88), (26, 104), (26, 76), (0, 88))],
        "phones": [_arc(0, 64, 30, 34, 180, 0, 6), _box(5, 11, -29, 60), _box(5, 11, 29, 60)],
        "bowler": [_seg((-38, 80), (38, 80)), _arc(0, 80, 24, 26, 180, 0, 5)]}[kind]]


def _doll(left: str = "out", right: str = "out", frock: bool = True, mood: int | None = 0, hat: str | None = None, head: bool = True) -> list:
    out = [(0, _body(left, right, frock))]
    if head:
        out.append((0, _arc(0, 61, 23, 23, 270, 630, 9)))
        if mood is not None:
            out += [(1, s) for s in _face(mood)]
    return out + ([(2, s) for s in _hat(hat)] if hat else [])


def _lead(k: int = 0) -> list:
    """The doll itself: 0 arms out, 1 waving, 2 asleep, 3 waving the other hand, in a paper crown."""
    return (_doll(), _doll("out", "up"), _doll("down", "down", mood=1) + [(2, _seg((34, 74), (52, 74), (34, 92), (52, 92))), (2, _seg((62, 92), (86, 92), (62, 114), (86, 114)))],
            _doll("up", "out", hat="crown"))[k % 4]


def _sheet(k: int = 0) -> list:
    """A sheet of paper: 0 flat, its folds marked, 1 folded like a fan, 2 folded up, half a doll drawn on the front."""
    k %= 3
    if k == 0:
        return [(0, _box(98, 62)), *[(1, _seg((x, -62 + 26 * i), (x, -46 + 26 * i))) for x in (-49, 0, 49) for i in range(5)]]
    if k == 1:
        xs = [-98 + 28 * i for i in range(8)]
        top, low = [[x, 62 - 16 * (i % 2)] for i, x in enumerate(xs)], [[x, -62 + 16 * (i % 2)] for i, x in enumerate(xs)]
        return [(0, top), (0, low), *[(0 if i in (0, 7) else 1, _seg(a, b)) for i, (a, b) in enumerate(zip(top, low))]]
    half = [[x - 46, y] for x, y in [(9, 40), *ARMS["out"], (38, -40), (18, -42), (18, -88), (4, -88), (4, -42), (0, -42)]]
    return [(0, _seg((-46, -100), (-46, 100), (34, 100), (34, -100), (-46, -100))), (0, _seg((34, 100), (48, 90), (48, -90), (34, -100))), (0, _seg((48, 90), (62, 98), (62, -82), (48, -90))),
            (1, half), (1, _arc(-46, 61, 23, 23, -90, 90, 5))]


def _snip(k: int = 0) -> list:
    """Scissors on a dashed line: 0 wide open, 1 further along and shut, a scrap falling."""
    k %= 2
    a, x = ((24, -14), (5, 14))[k]
    out = [(2, _seg((x0, 0), (x0 + 14, 0))) for x0 in range(-100, 101, 25) if x0 > x + 36 or x0 > 60]
    for s in (-1, 1):
        blade = [(0, _seg((-30, 5), (74, 3), (30, 13), (-30, 5))), (1, _arc(-60, 0, 28, 19, 0, 360, 9))]
        out += [(r, [[x + p[0], s * p[1]] for p in st]) for r, st in _all(blade, turn=a)]
    return out + ([(2, _seg((-70, -52), (-40, -46), (-46, -74), (-70, -52))), (2, _seg((-20, -80), (0, -66), (6, -92), (-20, -80)))] if k else [])


def _dart(k: int = 0) -> list:
    """A paper aeroplane with the doll's head looking out: 0 climbing, 1 round the loop."""
    plane = [(0, _seg((96, 26), (-84, 44), (-34, -4), (96, 26))), (0, _seg((-34, -4), (-46, -52), (-8, 2))), (0, _seg((96, 26), (-46, -52))),
             (1, _arc(-8, 58, 22, 22, -75, 255, 8)), (1, _seg((-14, 64), (-14, 58))), (1, _seg((2, 64), (2, 58)))]
    if k % 2:
        return _all(plane, scale=0.8, turn=22, dx=20, dy=22) + [(2, _arc(-20, -20, 74, 70, 300 - 40 * i, 280 - 40 * i, 2)) for i in range(8)]
    return _all(plane, scale=0.92, turn=8, dx=4, dy=2) + [(2, _seg((-100, y), (-100 + w, y + w * 0.14))) for y, w in ((-30, 26), (-56, 38), (-84, 26))]


def _airy(k: int = 0) -> list:
    """The doll with a balloon for a head: 0 tied on, 1 the head has floated off on its string."""
    k %= 2
    x, y = ((0, 76), (34, 82))[k]
    out = _all(_doll("out", "up" if k else "out", head=False), scale=0.86, dy=-16) + [(1, _arc(x, y, 32, 36, 270, 630, 11)), (1, _seg((x, y - 36), (x - 7, y - 45), (x + 7, y - 45), (x, y - 36)))]
    out += [(2, _seg((x - 11, y + 8), (x - 11, y))), (2, _seg((x + 11, y + 8), (x + 11, y))), (2, _arc(x, y - 7, 11, 8, 200, 340, 3))]
    return out + [(2, _seg((x, y - 45), (x + 8, y - 60), (0, 20)) if k else _seg((0, 31), (0, 18)))] + ([(2, _seg((-70, 60 + 24 * i), (-52, 66 + 24 * i))) for i in range(2)] if k else [])


def _bunny(k: int = 0) -> list:
    """A paper rabbit: 0 sitting up, 1 one ear folded over, 2 coming out of a top hat."""
    k %= 3
    ear = lambda s, bent: (_seg((s * 8, 34), (s * 26, 92), (s * 38, 92), (s * 30, 28)) if not bent else _seg((s * 8, 34), (s * 24, 74), (s * 62, 58), (s * 36, 60), (s * 30, 28)))      # noqa: E731
    head = [(0, _arc(0, 8, 36, 32, 270, 630, 11)), (0, ear(-1, False)), (0, ear(1, k == 1)), (1, _seg((-15, 18), (-15, 9))), (1, _seg((15, 18), (15, 9))), (1, _seg((-6, 0), (6, 0), (0, -7), (-6, 0))),
            *[(2, _seg((s * 14, -4), (s * 50, 0 - 10 * j))) for s in (-1, 1) for j in range(2)]]
    if k == 2:
        return _all(head, scale=0.86, dy=26) + [(2, _seg((-72, -10), (72, -10))), (2, _seg((-50, -10), (-42, -94), (42, -94), (50, -10))), (2, _seg((-46, -34), (46, -34)))]
    return _all(head, dy=8) + [(0, _seg((-26, -8), (-44, -44), (-40, -82), (40, -82), (44, -44), (26, -8))), (1, _seg((-14, -82), (-14, -62), (14, -62), (14, -82)))]


def _carrots(k: int = 0) -> list:
    """Three carrots pulled out in a bunch; on the second step they have been nibbled."""
    out = []
    for x, turn in ((-52, -16), (0, 0), (52, 16)):
        root = _seg((-19, 24), (0, -84), (19, 24), (-19, 24)) if not k % 2 or x == 0 else _seg((-19, 24), (-11, -22), (-3, -12), (4, -26), (11, -20), (19, 24), (-19, 24))
        out += _all([(0, root), (0, _seg((-13, 0), (0, -4))), *([(0, _seg((8, -28), (-3, -32)))] if not k % 2 or x == 0 else []), (1, _seg((-18, 74), (0, 24), (0, 82))), (1, _seg((0, 24), (18, 74)))], turn=-turn, dx=x)
    return out


def _moonstring(k: int = 0) -> list:
    """A cut-out moon on a string: 0 with two stars, 1 swinging, the doll's head peeping over it."""
    k %= 2
    moon = [(0, _arc(0, 0, 66, 66, 70, 290, 11) + _arc(20, 0, 46, 58, 270, 90, 8)[1:] + [[66 * math.cos(math.radians(70)), 66 * math.sin(math.radians(70))]])]
    star = lambda x, y, r: (1, [[x + (r if i % 2 == 0 else r * 0.42) * math.sin(math.pi * i / 4), y + (r if i % 2 == 0 else r * 0.42) * math.cos(math.pi * i / 4)] for i in range(9)])      # noqa: E731
    if k:
        return _all(moon, turn=-16, dx=-6, dy=-16) + [(2, _seg((10, 45), (24, 112))), (1, _arc(22, 0, 22, 22, 150, 480, 8)), (1, _seg((15, 8), (15, 1))), (1, _seg((29, 8), (29, 1))), star(78, 58, 18)]
    return _all(moon, dy=-14) + [(2, _seg((22, 46), (22, 112))), (2, _seg((68, 40), (68, 112))), star(68, 18, 24), star(-84, 78, 18), (2, _seg((-84, 96), (-84, 112)))]


def _surf(k: int = 0) -> list:
    """The doll on a surfboard: 0 dropping in, 1 under the curl of the wave."""
    k %= 2
    rider = _all(_doll("out", "up" if k else "out", frock=False), scale=0.6, turn=(-10, 8)[k], dx=(-14, -4)[k], dy=(26, 18)[k])
    board = _all([(1, _seg((-62, 2), (-40, -8), (40, -8), (66, 6), (40, 4), (-40, 4), (-62, 2)))], turn=(-12, 6)[k], dx=(-14, -4)[k], dy=(-33, -40)[k])
    wave = (2, _seg((-100, -52), (-70, -70), (-30, -74), (10, -84), (50, -84), (100, -74))) if not k else (2, _seg((-100, -70), (-40, -66), (30, -72), (74, -52), (96, -6), (92, 46), (66, 78), (34, 84), (14, 72), (30, 58)))
    return rider + board + [wave] + ([(2, _seg((70, 62), (86, 78), (102, 62)))] if not k else [])


def _badge(k: int = 0) -> list:
    """A name badge with a pin: 0 a scribbled name, 1 the name struck out and another under it."""
    k %= 2
    scrawl = lambda x, y, n: [[x + 11 * i, y + (9 if i % 2 else -9)] for i in range(n)]      # noqa: E731
    out = [(0, _box(94, 56, 0, -12)), (0, _seg((-94, 22), (94, 22))), (2, _seg((-14, 44), (-14, 62), (14, 62), (14, 44))), (2, _arc(0, 78, 12, 12, 270, 630, 7)), (2, _seg((-34, 34), (34, 34)))]
    if k:
        return _all(out + [(1, scrawl(-66, 0, 13)), (2, _seg((-80, -8), (80, 8))), (1, scrawl(-50, -42, 10))], turn=-7)
    return _all(out + [(1, scrawl(-72, -24, 14)), (1, _seg((-72, -50), (30, -50)))], turn=6)


def _twirl(k: int = 0) -> list:
    """The doll twirling in a wide frock, one way and the other."""
    s = (1, -1)[k % 2]
    gown = _seg((-9, 40), (-54, 78), (-64, 66), (-16, 12), (-74, -48), (-40, -62), (0, -48), (44, -66), (82, -40), (18, 12), (62, 16), (62, 2), (12, 26), (9, 40))
    out = [(0, gown), (0, _arc(0, 61, 23, 23, 270, 630, 9)), *[(1, t) for t in _face(0)], (0, _seg((-8, -54), (-14, -90))), (0, _seg((8, -54), (26, -84))), (2, _arc(0, -84, 74, 14, 200, 340, 6)), (2, _seg((-48, -34), (0, -26), (56, -38)))]
    return [(r, [[s * x, y] for x, y in st]) for r, st in out]


def _toyblocks(k: int = 0) -> list:
    """Toy bricks: 0 a stack of three, 1 a taller one, the doll's head on top."""
    k %= 2
    out = []
    for i, (x, w) in enumerate(((0, 62), (-14, 48), (10, 48), (0, 34))[:3 + k]):
        y = -92 + 40 * i
        out += [((0, 1, 2)[i % 3], _seg((x - w, y), (x - w, y + 30), (x + w, y + 30), (x + w, y), (x - w, y)))] + [((0, 1, 2)[i % 3], _seg((x + s * w * 0.5 - 9, y + 30), (x + s * w * 0.5 - 9, y + 39), (x + s * w * 0.5 + 9, y + 39), (x + s * w * 0.5 + 9, y + 30))) for s in (-1, 1)]
    if k:
        return out + [(0, _arc(0, 92, 21, 21, 270, 630, 8)), (1, _seg((-8, 98), (-8, 92))), (1, _seg((8, 98), (8, 92)))]
    return out + [(1, _seg((-6, 40), (-6, 66), (54, 66), (54, 40), (-6, 40)))]


def _facecard(k: int = 0) -> list:
    """A playing card with a doll at both ends, the way kings are printed; then a hand of three."""
    head = lambda y, s: [(1, _arc(0, y, 17, 17, 90, 450, 8)), (2, _seg((-15, y + s * 14), (-19, y + s * 32), (-8, y + s * 23), (0, y + s * 34), (8, y + s * 23), (19, y + s * 32), (15, y + s * 14)))]      # noqa: E731
    if k % 2:
        return [p for i, t in enumerate((24, 0, -24)) for p in _all([((0, 2, 0)[i], _box(34, 56)), (1, _heart(0, 0, 0.2))], turn=t, dx=-t * 2.1, dy=-abs(t) * 0.7)]
    return [(0, _box(58, 94)), *head(34, 1), *head(-34, -1), (0, _seg((-58, -14), (58, 14))), (1, _heart(-42, 76, 0.1)), (1, _heart(42, -76, 0.1, 180))]


def _topper(k: int = 0) -> list:
    """Two dolls on a wedding cake; on the second step one of them has gone, and left its hat."""
    k %= 2
    cake = [(0, _box(80, 20, 0, -74)), (0, _box(50, 18, 0, -34)), *([(1, [[-80 + 20 * i, -62 - (0 if i % 2 else 9)] for i in range(9)])] if k else [])]
    pair = [(r, s) for r, s in _all(_doll("out", "down", mood=None), scale=0.5, dx=-24, dy=30)]
    return cake + pair + ([(2, [[p[0] * 0.6 + 26, p[1] * 0.6 - 65] for p in s]) for s in _hat("top")] if k else _all(_doll("down", "out", False, None, "top"), scale=0.5, dx=26, dy=30))


def _gemcut(k: int = 0) -> list:
    """A diamond cut out of paper, solid and then turned on edge with a glint."""
    k %= 2
    w = (88, 54)[k]
    out = [(0, _seg((-w, 26), (-w * 0.55, 72), (w * 0.55, 72), (w, 26), (0, -86), (-w, 26))), (0, _seg((-w, 26), (w, 26))), (1, _seg((-w * 0.55, 72), (-w * 0.3, 26), (0, 72), (w * 0.3, 26), (w * 0.55, 72))), (1, _seg((-w * 0.3, 26), (0, -86), (w * 0.3, 26)))]
    return out + [(2, _ray(w * 0.8, 78, d, 12, 34)) for d in (0, 45, 90, 135)][:2 + 2 * k]


def _papercar(k: int = 0) -> list:
    """A folded-paper car at night, the doll at the wheel: 0 under a row of roofs, 1 further on, lights ahead."""
    k %= 2
    x = (-6, 10)[k]
    car = [(0, _seg((-86, -52), (-86, -16), (-52, -8), (-30, 28), (30, 28), (52, -8), (88, -16), (88, -52), (-86, -52))), (2, _arc(-48, -54, 19, 19, 90, 450, 7)), (2, _arc(50, -54, 19, 19, 90, 450, 7)),
           (1, _arc(8, 8, 14, 14, -20, 200, 5)), (1, _seg((-38, -6), (40, -6)))]
    roofs = _seg((-100, 52), (-84, 52), (-84, 92), (-58, 92), (-58, 64), (-36, 64), (-36, 100), (-10, 100), (-10, 58), (14, 58), (14, 84), (46, 84), (46, 60), (100, 60))
    if k:
        roofs = [[-p[0], p[1]] for p in roofs]
    return _all(car, scale=0.9, dx=x, dy=-4) + [(2, roofs)] + ([(1, _seg((92, -30), (114, -18))), (1, _seg((92, -38), (116, -42)))] if k else [(1, _seg((-112, -30), (-94, -30))), (1, _seg((-116, -44), (-94, -44)))])


def _snowcut(k: int = 0) -> list:
    """A snowflake cut from a folded circle; on the second step a sixth of a turn less one, its holes changed."""
    turn = (0, 30)[k % 2]
    out = [(0, [[(90 if i % 2 == 0 else 62) * math.cos(math.radians(turn + 15 + 30 * i)), (90 if i % 2 == 0 else 62) * math.sin(math.radians(turn + 15 + 30 * i))] for i in range(13)])]
    for i in range(6):
        a = turn + 60 * i + (15, 45)[k % 2]
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        out.append((1, [[r * c - w * s, r * s + w * c] for r, w in ((28, 0), (46, 10), (64, 0), (46, -10), (28, 0))]))
    return out + [(2, _arc(0, 0, 14, 14, 0, 360, 6))]


def _tornheart(k: int = 0) -> list:
    """A paper heart: 0 torn down the middle, 1 stuck together again with tape."""
    if k % 2:
        tapes = [_all([(2, _box(30, 9))], turn=t, dx=x, dy=y) for t, x, y in ((24, 0, 34), (-20, -2, -8), (18, 0, -46))]
        return [(0, _heart(0, 0, 1.0)), (1, _seg((0, 42), (-10, 24), (8, 6), (-8, -16), (8, -38), (0, -88)))] + [p for t in tapes for p in t]
    rip = [(-6, 40), (-18, 22), (0, 4), (-16, -18), (0, -40), (-8, -80)]
    left = _seg((-34, 72), (-68, 76), (-98, 40), (-86, 2), (-8, -80))
    return _all([(0, left + [list(p) for p in rip[::-1][1:]] + [[-34, 72]])], turn=9, dx=-6) + _all([(0, _seg((34, 72), (68, 76), (98, 40), (86, 2), (4, -84)) + [[p[0] + 14, p[1]] for p in rip[::-1][1:]] + [[34, 72]])], turn=-9, dx=6) + \
        [(1, _seg((-10, 92), (0, 108))), (1, _seg((10, 92), (22, 104)))]


def _pockets(k: int = 0) -> list:
    """The doll with paper notes: 0 sticking out of its pockets, 1 thrown in the air."""
    note = lambda x, y, t: _all([(2, _box(22, 12)), (2, _arc(0, 0, 6, 6, 0, 360, 4))], turn=t, dx=x, dy=y)      # noqa: E731
    if k % 2:
        return _all(_doll("up", "up", False, 3), scale=0.84, dy=-14) + note(-74, 66, 24) + note(74, 60, -20) + note(-70, 14, -14)
    return _doll("hold", "hold", False) + note(-44, -40, 64) + note(44, -40, -64) + note(-78, 40, 20)


def _strapwatch(k: int = 0) -> list:
    """A wrist watch doing a dance: leaning one way at ten past ten, the other way at five to two."""
    s = (1, -1)[k % 2]
    watch = [(0, _arc(0, 0, 44, 44, 0, 360, 13)), (0, _seg((-24, 38), (-20, 96), (20, 96), (24, 38))), (0, _seg((-24, -38), (-20, -96), (20, -96), (24, -38))), (1, _seg((-20, 14), (0, 0), (26, 16))),
             *[(1, _ray(0, 0, d, 33, 41)) for d in (0, 90, 180, 270)], (1, _seg((44, 6), (54, 6), (54, -6), (44, -6)))]
    return _all(watch, turn=-13 * s) + [(2, _arc(s * 70, 0, 14, 40, -50 if s > 0 else 130, 50 if s > 0 else 230, 3)), (2, _arc(-s * 70, 0, 14, 40, 130 if s > 0 else -50, 230 if s > 0 else 50, 3))]


def _dunk(k: int = 0) -> list:
    """The doll and a basketball hoop: 0 up with the ball, 1 it drops through the net."""
    k %= 2
    hoop = [(2, _box(26, 24, 72, 66)), (1, _seg((34, 44), (90, 44))), (1, _seg((38, 44), (46, 12), (76, 12), (86, 44))), (1, _seg((50, 44), (62, 12), (74, 44)))]
    x, y = ((8, 78), (62, -12))[k]
    ball = [(2, _arc(x, y, 17, 17, 0, 360, 8)), (2, _seg((x - 17, y), (x + 17, y)))]
    return _all(_doll("down" if not k else "up", "up", False), scale=0.72, turn=(-12, 0)[k], dx=(-40, -46)[k], dy=(6, -26)[k]) + hoop + ball


def _windupteeth(k: int = 0) -> list:
    """Wind-up teeth on two feet: 0 shut, 1 wide open, with a toothbrush standing by."""
    k %= 2
    gap = (2, 24)[k]
    row = lambda y, s: _seg((-66, y), (-66, y + s * 22), (-44, y + s * 38), (44, y + s * 38), (66, y + s * 22), (66, y), (-66, y))      # noqa: E731
    out = [(1, row(gap, 1)), (1, row(-gap, -1)), *[(0, _seg((x, s * gap), (x, s * (gap + 20)))) for x in (-40, -13, 13, 40) for s in (-1, 1)], (0, _seg((66, 0), (84, 0))), (2, _arc(92, 0, 8, 14, 180, 540, 6))]
    y = -gap - 38
    out += [(2, _seg((s * 26, y), (s * 26, y - 14), (s * 26 + 20, y - 14))) for s in (-1, 1)]
    return out + ([(2, _seg((-92, -80), (-92, 60))), (2, _seg((-92, 28), (-78, 28), (-78, 60), (-92, 60)))] if k else [])


def _beads(k: int = 0) -> list:
    """The doll in a necklace too big for it: 0 a row of beads, 1 the beads dripping."""
    k %= 2
    out = [(0, _arc(0, 58, 32, 32, 270, 630, 11)), *[(1, _seg((s * 12, 68), (s * 12, 58))) for s in (-1, 1)], (1, _arc(0, 50, 12, 9, 200, 340, 3)), (0, _seg((-14, 28), (-60, 10), (-78, -50))), (0, _seg((14, 28), (60, 10), (78, -50)))]
    for i in range(7):
        a = math.radians(200 + 140 * i / 6)
        x, y, r = 46 * math.cos(a), 6 + 44 * math.sin(a), 11 if i == 3 else 7
        out.append((2, [[x, y + r], [x - r, y], [x, y - r], [x + r, y], [x, y + r]]))
    return out + [(1, _seg((x, y), (x - 5, y - 14), (x + 5, y - 14), (x, y))) for x, y in (((-24, -58), (26, -58)) if k else ((0, -56),))]


def _pondboat(k: int = 0) -> list:
    """A folded paper boat on a small lake, the doll aboard: rocking left, rocking right."""
    s = (1, -1)[k % 2]
    boat = [(0, _seg((-70, 0), (-42, -36), (42, -36), (70, 0), (26, -8), (0, 34), (-26, -8), (-70, 0))), (0, _seg((-26, -8), (26, -8))), (1, _arc(0, 50, 17, 17, 270, 630, 8)), (1, _seg((-6, 54), (-6, 48))), (1, _seg((6, 54), (6, 48)))]
    water = [[-100 + 20 * i, -42 + (7 if (i + k) % 2 else -7)] for i in range(11)]
    return _all(boat, turn=7 * s, dy=10) + [(2, water), (2, _arc(0, -50, 100, 40, 180, 360, 9)), (2, _seg((-40, -70), (20, -70)))]


def _seraph(k: int = 0) -> list:
    """The doll as a paper angel, a ring over its head: wings low, wings high."""
    k %= 2
    wing = ((14, 34), (56, 52), (98, 26), (84, 8), (70, 12), (60, -8), (44, -4), (16, 14)) if not k else ((14, 34), (44, 82), (88, 108), (94, 78), (76, 70), (80, 48), (58, 44), (16, 14))
    frock = _seg((-9, 40), (-22, 10), (-46, -86), (46, -86), (22, 10), (9, 40))
    return [(0, frock), (0, _arc(0, 61, 22, 22, 270, 630, 9)), *[(1, s) for s in _face(1)], *[(1, [[s * x, y] for x, y in wing]) for s in (-1, 1)], (2, _arc(0, 98, 24, 7, 0, 360, 8)), (0, _seg((-16, 12), (0, -4), (16, 12)))]


def _whirly(k: int = 0) -> list:
    """A toy helicopter: 0 flying level, 1 upside down half way round a loop."""
    k %= 2
    heli = [(0, _seg((-24, -28), (30, -28), (54, -8), (50, 16), (26, 32), (-14, 32), (-30, 12), (-92, 18), (-92, 6), (-30, -8), (-24, -28))), (1, _seg((16, 30), (20, 2), (52, 2))), (2, _seg((6, 32), (6, 46))), (2, _seg((-72, 46), (84, 46))),
            (2, _seg((-24, -46), (44, -46))), (2, _seg((-10, -28), (-14, -46))), (2, _seg((24, -28), (28, -46))), (2, _seg((-92, 34), (-92, -10)))]
    if k:
        return _all(heli, scale=0.9, turn=158, dx=4, dy=28) + [(1, _arc(0, -14, 92, 78, a, a + 22, 2)) for a in (200, 240, 280, 320)] + [(1, _seg((78, -22), (84, -2), (98, -16)))]
    return _all(heli, turn=6)


def _skid(k: int = 0) -> list:
    """The doll and a banana skin: 0 about to tread on it, 1 feet in the air."""
    k %= 2
    skin = [(2, _seg((0, 24), (-6, 4), (-34, -12), (-14, -4), (-2, -14), (8, -4), (34, -12), (10, 6), (0, 24)))]
    if k:
        return _all(_doll("up", "up", False, 3), scale=0.76, turn=72, dx=2, dy=22) + _all(skin, dx=54, dy=-70, turn=-24) + [(1, _seg((-100, -88), (100, -88))), (2, _arc(30, -50, 46, 30, 20, 70, 3)), (2, _seg((-70, -60), (-54, -74))), (2, _seg((-44, -52), (-36, -70)))]
    return _all(_doll("out", "up", False), scale=0.8, turn=8, dx=-26, dy=-2) + _all(skin, dx=52, dy=-68) + [(1, _seg((-100, -88), (100, -88)))]


def _zipbubble(k: int = 0) -> list:
    """A speech bubble with a zip across it: 0 half shut, 1 shut tight."""
    k %= 2
    x = (-10, 66)[k]
    out = [(0, _seg((-20, -44), (-88, -40), (-98, 20), (-84, 72), (0, 84), (84, 72), (98, 20), (88, -40), (14, -44), (-34, -92), (-20, -44)))]
    out.append((1, [[-78 + 12 * i, 18 + (8 if i % 2 else -8)] for i in range(int((x + 78) / 12) + 1)]))
    if k:
        return out + [(2, _seg((66, 26), (84, 26), (84, 10), (66, 10), (66, 26))), (2, _seg((75, 10), (82, -16), (68, -16), (75, 10)))]
    return out + [(2, _seg((x, 26), (x + 16, 26), (x + 16, 10), (x, 10), (x, 26))), (2, _seg((x + 8, 10), (x + 14, -14), (x + 2, -14), (x + 8, 10))), (1, _seg((x + 16, 22), (78, 46))), (1, _seg((x + 16, 14), (78, -10)))]


def _cupphone(k: int = 0) -> list:
    """Two paper cups on a string, a doll's head at each; then the string is cut."""
    k %= 2
    out = []
    for s in (-1, 1):
        out += [(0, _arc(s * 74, 22, 25, 25, 270, 630, 9)), (1, _seg((s * 66, 30), (s * 66, 22))), (0, _seg((s * 52, 8), (s * 48, -18), (s * 26, -14), (s * 28, 10), (s * 52, 8))), (0, _seg((s * 74, -3), (s * 74, -40), (s * 46, -14)))]
    if k:
        return out + [(2, _seg((-26, -2), (-14, -16), (-8, -40))), (2, _seg((26, -2), (14, -16), (8, -40))), (1, _seg((-14, 34), (14, 62))), (1, _seg((14, 34), (-14, 62)))]
    return out + [(2, _seg((-26, -2), (0, -8), (26, -2))), *[(1, _arc(0, 24, r, r, 50, 130, 3)) for r in (14, 28, 42)]]


def _beanie(k: int = 0) -> list:
    """A kidney bean with a face: 0 poorly, a plaster on it, 1 better, arms up."""
    k %= 2
    out = [(0, _seg((-20, 84), (-58, 66), (-72, 16), (-56, -44), (-10, -80), (38, -76), (58, -46), (42, -16), (18, -2), (22, 24), (44, 42), (38, 72), (8, 88), (-20, 84)))]
    x, y = -16, 40
    out += [(1, _seg((x - 12, y + 6), (x - 12, y - 4))), (1, _seg((x + 12, y + 6), (x + 12, y - 4))), (1, _arc(x, y - 16 - 8 * (1 - k), 11, 8, *((200, 340) if k else (20, 160)), 3))]
    if k:
        return out + [(1, _seg((-68, 0), (-96, 34))), (1, _seg((36, -14), (76, 18))), (2, _seg((88, 50), (88, 78))), (2, _seg((74, 64), (102, 64)))]
    return out + _all([(2, _box(34, 11)), (2, _box(10, 11))], turn=36, dx=-22, dy=-34) + [(1, _seg((-68, 0), (-92, -26))), (1, _seg((44, -20), (72, -34)))]


def _papercat(k: int = 0) -> list:
    """A folded cat: 0 sitting, tail up, 1 only a doll in cat ears after all."""
    if k % 2:
        return _doll("hold", "up") + [(2, _seg((s * 6, 86), (s * 22, 108), (s * 24, 74))) for s in (-1, 1)] + [(2, _seg((s * 12, 56), (s * 40, 50))) for s in (-1, 1)] + [(2, _seg((s * 12, 60), (s * 40, 62))) for s in (-1, 1)]
    return [(0, _seg((-34, 34), (-34, 92), (-12, 72), (14, 72), (36, 92), (36, 34), (0, 14), (-34, 34))), (1, _seg((-16, 54), (-8, 48))), (1, _seg((18, 54), (10, 48))), (1, _seg((-5, 38), (7, 38), (1, 31), (-5, 38))), (0, _seg((-24, 20), (-48, -84), (46, -84), (26, 20))),
            (0, _seg((-6, -84), (-6, -44))), (0, _seg((10, -84), (10, -44))), (2, _seg((46, -78), (82, -70), (92, -30), (76, 0), (90, 22)))]


def _roofpop(k: int = 0) -> list:
    """The doll going up through the roof: 0 its head out among the tiles, 1 well clear, the house below."""
    k %= 2
    if k:
        return _all(_doll("up", "up", mood=3), scale=0.66, dy=36) + [(1, _seg((-66, -96), (-66, -58), (-22, -34))), (1, _seg((66, -96), (66, -58), (22, -34))), *[(2, _seg((x, -30), (x * 1.3, -56))) for x in (-16, 0, 16)], (2, _box(9, 7, -74, 6)), (2, _box(9, 7, 74, 14))]
    return _all([p for p in _doll("up", "up", mood=3)[1:]], scale=1.0, dy=-12) + [(1, _seg((-92, -92), (-92, -30), (-34, 14), (-22, -4), (-10, 12), (10, 0), (22, 14), (34, 10), (92, -30), (92, -92))), (0, _seg((-16, 22), (-30, 60))), (0, _seg((16, 22), (30, 60))), (2, _box(11, 8, -64, 48)), (2, _box(11, 8, 66, 52)),
                                                                                  (2, _box(14, 16, 0, -62))]


def _eggpan(k: int = 0) -> list:
    """An egg in a pan, smiling; on the second step it is tossed."""
    k %= 2
    white = lambda x, y: [(1, [[x + r * math.cos(a), y + r * 0.62 * math.sin(a)] for a, r in ((2 * math.pi * i / 10, (46, 36, 50, 40, 44)[i % 5]) for i in range(11))]), (2, _arc(x, y, 17, 13, 0, 360, 8))]      # noqa: E731
    pan = [(0, _arc(-22, -30, 74, 44, 0, 360, 13)), (0, _seg((50, -16), (102, 10), (106, 0), (52, -30)))]
    if k:
        return _all(pan, dy=-24) + white(-20, 52) + [(2, _seg((x, 8), (x, -10))) for x in (-46, -20, 6)]
    return pan + white(-22, -30) + [(2, _seg((x, 36), (x + 8, 50), (x - 4, 64), (x + 6, 80))) for x in (-56, -22, 12)]


def _tabsuit(k: int = 0) -> list:
    """Clothes for a paper doll, with the little tabs that fold over: 0 a jacket and trousers, 1 a frock and a bow."""
    tab = lambda x, y, w=8, h=11: (1, _seg((x - w, y), (x - w + 2, y + h), (x + w - 2, y + h), (x + w, y)))      # noqa: E731
    if k % 2:
        return [(0, _seg((-14, 46), (-34, 40), (-30, 14), (-20, 8), (-58, -84), (58, -84), (20, 8), (30, 14), (34, 40), (14, 46), (0, 34), (-14, 46))), tab(-25, 43), tab(25, 43), (2, _seg((-22, 6), (22, 6))), (2, [[-54 + 13.5 * i, -66 + (9 if i % 2 else 0)] for i in range(9)]), *[(2, [[x, y + 0] for x, y in s]) for s in _hat("bow")]]
    return [(0, _seg((-14, 90), (-54, 78), (-74, 14), (-54, 8), (-38, 48), (-38, -6), (38, -6), (38, 48), (54, 8), (74, 14), (54, 78), (14, 90), (0, 60), (-14, 90))), (2, _seg((0, 60), (0, -6))), tab(-34, 86), tab(34, 86), (2, _seg((12, 36), (28, 36))),
            (0, _seg((-30, -18), (-36, -94), (-8, -94), (0, -46), (8, -94), (36, -94), (30, -18), (-30, -18))), tab(-20, -18, 6, 9), tab(20, -18, 6, 9)]


def _tabcoat(k: int = 0) -> list:
    """A long paper coat with tabs: 0 on its own, 1 on the doll."""
    if k % 2:
        return [(0, _arc(0, 66, 22, 22, 270, 630, 9)), *[(1, _seg((s * 9, 72), (s * 9, 65))) for s in (-1, 1)], (1, _arc(0, 59, 9, 7, 200, 340, 3)), (2, _seg((-12, 42), (-52, 28), (-72, -28), (-52, -34), (-34, 2), (-48, -72), (48, -72), (34, 2), (52, -34), (72, -28), (52, 28), (12, 42), (0, 18), (-12, 42))),
                (2, _seg((0, 18), (0, -72))), *[(1, _seg((8, y), (16, y))) for y in (-6, -28, -50)], (0, _seg((-16, -72), (-16, -94))), (0, _seg((16, -72), (16, -94)))]
    return [(0, _seg((-16, 86), (-58, 70), (-84, -8), (-60, -16), (-38, 30), (-56, -88), (56, -88), (38, 30), (60, -16), (84, -8), (58, 70), (16, 86), (0, 48), (-16, 86))), (0, _seg((0, 48), (0, -88))), *[(2, _arc(12, y, 5, 5, 0, 360, 4)) for y in (22, -8, -38)],
            *[(1, _seg((s * 48 - 9, 75), (s * 48 - 7, 88), (s * 48 + 7, 88), (s * 48 + 9, 75))) for s in (-1, 1)], (1, _seg((-40, -34), (-18, -34))), (1, _seg((24, -34), (42, -34)))]


def _hushhush(k: int = 0) -> list:
    """One doll whispers to another; on the second step the other one passes it on, amazed."""
    k %= 2
    a, b = _all(_doll("down", "hold" if not k else "out", mood=None), scale=0.72, dx=-46, dy=-16), _all(_doll("out" if not k else "hold", "down", False, 3 if k else 0), scale=0.72, dx=48, dy=-16)
    return a + b + ([(2, _seg((x, y), (x + 9, y))) for x, y in ((-18, 32), (-2, 34), (14, 32))] if not k else [(2, _ray(48, 28, d, 26, 40)) for d in (40, 90, 140)])


def _callhorn(k: int = 0) -> list:
    """The doll with a rolled-up paper cone to call through: one ring of sound, then three."""
    k %= 2
    out = _all(_doll("down", "hold", mood=None), scale=0.8, dx=-52, dy=-14) + [(1, _seg((-30, 34), (22, 66), (22, 4), (-30, 28), (-30, 34))), (1, _arc(22, 35, 9, 31, 0, 360, 8))]
    return out + [(2, _arc(20, 35, r, r, -38, 38, 4)) for r in ((34, 54, 76) if k else (34,))]


def _bowbox(k: int = 0) -> list:
    """A small box with a big bow; then the lid is off and there is a diamond in it."""
    k %= 2
    box = [(0, _seg((-58, 2), (-52, -86), (52, -86), (58, 2))), (1, _seg((0, 0), (0, -86)))]
    if k:
        return box + [(0, _seg((-58, 2), (58, 2))), (2, _seg((-34, 44), (-20, 62), (20, 62), (34, 44), (0, 6), (-34, 44))), (2, _seg((-34, 44), (34, 44))), *[(2, _ray(0, 40, d, 50, 68)) for d in (35, 90, 145)]] + _all([(0, _box(62, 10)), (1, _seg((0, 10), (-24, 30), (-26, 12), (0, 10), (24, 30), (26, 12), (0, 10)))], turn=-38, dx=78, dy=52, scale=0.6)
    return box + [(0, _box(66, 11, 0, 13)), (1, _seg((0, 24), (-50, 70), (-60, 32), (0, 24), (50, 70), (60, 32), (0, 24))), (1, _seg((0, 24), (-22, 2))), (1, _seg((0, 24), (22, 2)))]


def _bundle(k: int = 0) -> list:
    """Paper notes: a tied bundle, then two, the top one fanning."""
    k %= 2
    out = []
    for i in range(1 + k):
        y = -34 + 62 * i - 20 * k
        out += [(0, _seg((-80, y - 14), (-56, y + 22), (92, y + 22), (68, y - 14), (-80, y - 14))), (0, _seg((-80, y - 14), (-80, y - 38), (68, y - 38), (92, y - 2), (92, y + 22))), (0, _seg((68, y - 14), (68, y - 38))), (2, _seg((-14, y - 38), (-14, y - 14), (10, y + 22))), (2, _seg((8, y - 38), (8, y - 14), (32, y + 22)))]
    return out + ([(1, _all([(0, _box(26, 14))], turn=t, dx=x, dy=y)[0][1]) for t, x, y in ((24, -56, 84), (-18, 40, 92))] if k else [(1, _seg((x, 24), (x, 42))) for x in (-40, 6, 52)] + [(1, _box(34, 18, 6, 64)), (1, _arc(6, 64, 8, 10, 0, 360, 6))])


def _slimy(k: int = 0) -> list:
    """Slime coming down from above with a face in it: 0 the first drips, 1 all the way down, grinning."""
    k %= 2
    low = ((30, -10, 44, -26, 22, 40), (-10, -66, 6, -84, -20, 14))[k]
    pts, xs = [[-100, 92]], (-84, -50, -16, 18, 52, 84)
    for x, y in zip(xs, low):
        pts += [[x - 13, 50 if not k else 34], [x - 9, y], [x, y - 10], [x + 9, y], [x + 13, 50 if not k else 34]]
    pts.append([100, 92])
    y = 72 if not k else 62
    return [(0, pts), (0, _seg((-100, 92), (100, 92)))] + [(1, _arc(s * 24, y, 9, 11, 0, 360, 6)) for s in (-1, 1)] + ([(1, _arc(0, y - 14, 20, 14, 190, 350, 5)), (2, _arc(-16, -96, 40, 6, 0, 360, 7))] if k else [(1, _seg((-8, y - 12), (8, y - 12))), (2, _arc(-50, -58, 7, 11, 90, 450, 6))])


def _springdoll(k: int = 0) -> list:
    """The doll out of a toy box on a spring: 0 leaning left, 1 leaning right and taller."""
    s, h = ((-1, 0), (1, 14))[k % 2]
    out = [(1, _box(46, 30, 0, -66)), (1, _seg((-46, -36), (-82, -18))), (2, _heart(0, -66, 0.2))]
    n = 8
    out.append((2, [[s * 26 * (i / n) ** 1.5 + (15 if i % 2 else -15), -36 + (54 + h) * i / n] for i in range(n + 1)]))
    x, y = s * 26, 44 + h
    return out + [(0, _arc(x, y, 25, 25, 270, 630, 9)), (1, _seg((x - 9, y + 9), (x - 9, y))), (1, _seg((x + 9, y + 9), (x + 9, y))), (1, _arc(x, y - 6, 11, 9, 190, 350, 4)), (0, _seg((x - 24, y - 20), (x - 54, y - 2))), (0, _seg((x + 24, y - 20), (x + 54, y + 4))),
                  *[(2, [[p[0] + x, p[1] - 63 + y] for p in t]) for t in _hat("bow")]]


def _flick(k: int = 0) -> list:
    """A coin flicked up: face on with a doll's head on it, then edge on and higher."""
    if k % 2:
        return [(0, _arc(0, 48, 14, 44, 0, 360, 11)), (0, _seg((14, 48), (24, 48))), (0, _arc(10, 48, 14, 44, -80, 80, 6)), *[(2, _seg((x, -14), (x, -14 - h))) for x, h in ((-22, 40), (0, 62), (22, 40))], (1, _ray(44, 92, 45, 0, 22)), (1, _ray(-40, 88, 135, 0, 22))]
    return [(0, _arc(0, 0, 82, 82, 0, 360, 15)), (2, _arc(0, 0, 68, 68, 12, 372, 13)), (1, _arc(0, 16, 24, 24, 270, 630, 9)), (1, _seg((-8, 22), (-8, 15))), (1, _seg((8, 22), (8, 15))), (1, _seg((-10, -8), (-44, -20), (-40, -40), (40, -40), (44, -20), (10, -8)))]


def _citrus(k: int = 0) -> list:
    """A tall glass of lemon and lime with two straws: full, then nearly gone."""
    k %= 2
    top = (44, -44)[k]
    out = [(0, _seg((-46, 66), (-34, -92), (34, -92), (46, 66))), (0, _seg((-46, 66), (46, 66))), (2, [[-42 + 14 * i, top + (5 if i % 2 else -5)] for i in range(7)]), (1, _seg((-8, -70), (16, 104), (38, 110)))]
    for x, y, r in ((48, 62, 25), (-14, (4, -70)[k], 17)):
        out += [(2, _arc(x, y, r, r, 0, 360, 9)), *[(2, _ray(x, y, d, -r * 0.7, r * 0.7)) for d in (0, 60, 120)]]
    return out + ([] if k else [(1, _arc(x, y, 4, 4, 0, 360, 4)) for x, y in ((18, 20), (10, -44), (22, -16))])


def _bandit(k: int = 0) -> list:
    """A raccoon in its own mask: 0 looking out from behind a sack, 1 caught, paws up."""
    k %= 2
    y = (20, 10)[k]
    out = [(0, _seg((-54, y + 14), (-62, y + 62), (-30, y + 46), (30, y + 46), (62, y + 62), (54, y + 14), (0, y - 40), (-54, y + 14))), (2, _seg((-48, y + 10), (-40, y + 30), (-6, y + 20), (6, y + 20), (40, y + 30), (48, y + 10), (14, y - 6), (0, y + 6), (-14, y - 6), (-48, y + 10))),
           *[(1, _arc(s * 24, y + 12, 5, 6, 0, 360, 5)) for s in (-1, 1)], (1, _seg((-6, y - 28), (6, y - 28), (0, y - 37), (-6, y - 28)))]
    if k:
        return out + [(0, _seg((s * 34, y - 32), (s * 74, y - 20), (s * 82, y + 24))) for s in (-1, 1)] + [(0, _seg((-32, y - 34), (-38, -92), (38, -92), (32, y - 34)))] + [(2, _seg((-34, yy), (34, yy))) for yy in (-50, -70)]
    return out + [(1, _seg((-14, -30), (-56, -52), (-64, -94), (64, -94), (56, -52), (14, -30), (0, -38), (-14, -30))), (1, _seg((-16, -24), (16, -24)))]


def _throwring(k: int = 0) -> list:
    """A lifebelt on a rope; then the doll in it, arms up."""
    if k % 2:
        return _all(_doll("up", "up"), scale=0.92, dy=2) + [(2, _arc(0, -14, 66, 24, 200, 340, 7)), (2, _arc(0, -30, 66, 24, 180, 360, 8)), (2, _seg((-66, -30), (-60, -20))), (2, _seg((66, -30), (60, -20)))]
    return [(0, _arc(-8, -10, 72, 72, 0, 360, 14)), (0, _arc(-8, -10, 38, 38, 0, 360, 10)), *[(2, _ray(-8, -10, d, 38, 72)) for d in (35, 55, 125, 145, 215, 235, 305, 325)], (1, _seg((44, 42), (60, 74), (86, 66), (96, 100)))]


def _growingnose(k: int = 0) -> list:
    """The doll's head from the side, its nose growing: short, then very long with a leaf on it."""
    n = (40, 92)[k % 2]
    return [(0, _seg((-28, -56), (-32, -30), (-66, -14), (-76, 30), (-52, 72), (-8, 82), (24, 60), (26, 34), (26 + n, 30), (26 + n, 18), (26, 14), (24, -10), (4, -26), (0, -56))), (1, _seg((2, 46), (2, 32))), (1, _seg((2, 2), (22, 2))), (2, _seg((-84, -92), (-60, -56), (30, -56), (56, -92)))] + \
        ([(2, _seg((104, 30), (96, 52), (112, 64), (118, 44), (104, 30)))] if k % 2 else [(2, _ray(26 + n, 24, d, 12, 26)) for d in (-40, 0, 40)])


def _dressedup(k: int = 0) -> list:
    """The doll dressed for a party: 0 a top hat and a bow tie, 1 a paper crown and a frock, arms up."""
    if k % 2:
        return _doll("up", "up", True, 0, "crown") + [(2, _seg((-22, -6), (22, -6)))]
    return _doll("hold", "out", False, 0, "top") + [(2, _seg((0, 32), (-14, 40), (-14, 24), (0, 32), (14, 40), (14, 24), (0, 32)))]


MINE = {"doll_lead": (_lead, 4, {8: 160}, "a paper doll: arms out, waving, asleep, in a paper crown", 2, {"party", "playful"}),
        "doll_sheet": (_sheet, 3, {8: 150}, "a sheet of paper, folded, half a doll drawn on the fold", 1, {"story"}),
        "dash_snip": (_snip, 2, {11: 130}, "scissors along a dashed line", 2, {"story"}),
        "doll_dart": (_dart, 2, {11: 150}, "a paper aeroplane with a doll in it", 3, {"travel", "playful"}),
        "balloon_head_doll": (_airy, 2, {11: 130}, "a doll with a balloon for a head", 3, {"playful"}),
        "paper_bunny": (_bunny, 3, {8: 165}, "a paper rabbit, an ear folded, and out of a hat", 3, {"animal", "playful"}),
        "three_carrots": (_carrots, 2, {11: 150}, "three carrots, then nibbled", 2, {"food", "playful"}),
        "moon_on_thread": (_moonstring, 2, {11: 120}, "a cut-out moon on a string", 2, {"calm", "playful"}),
        "doll_surfer": (_surf, 2, {11: 150}, "a paper doll surfing", 3, {"sport", "playful"}),
        "scrawled_badge": (_badge, 2, {11: 130}, "a name badge, then the name changed", 2, {"story"}),
        "doll_twirl": (_twirl, 2, {8: 190}, "a doll twirling in a wide frock", 4, {"dance"}),
        "studded_blocks": (_toyblocks, 2, {8: 165}, "a stack of toy bricks", 3, {"playful"}),
        "doll_facecard": (_facecard, 2, {8: 170}, "a playing card with a doll at each end", 3, {"playful"}),
        "doll_topper": (_topper, 2, {8: 160}, "two dolls on a wedding cake, then one", 2, {"story"}),
        "paper_gem": (_gemcut, 2, {8: 180}, "a diamond cut from paper", 3, {"fashion"}),
        "paper_night_car": (_papercar, 2, {11: 130}, "a paper car under the roofs at night", 2, {"travel"}),
        "folded_snowcut": (_snowcut, 2, {6: 150}, "a snowflake cut from folded paper", 2, {"weather", "calm"}),
        "taped_paper_heart": (_tornheart, 2, {11: 120}, "a torn paper heart, then taped", 2, {"love"}),
        "doll_pockets": (_pockets, 2, {8: 165}, "a doll with paper notes in its pockets", 3, {"playful"}),
        "swaying_watch": (_strapwatch, 2, {8: 160}, "a wrist watch dancing", 3, {"time"}),
        "doll_dunk": (_dunk, 2, {11: 150}, "a paper doll dunking a ball", 4, {"sport"}),
        "doll_windup_teeth": (_windupteeth, 2, {11: 180}, "wind-up teeth and a brush", 3, {"playful"}),
        "doll_beads": (_beads, 2, {8: 160}, "a doll in a big necklace, dripping", 3, {"fashion"}),
        "doll_pondboat": (_pondboat, 2, {11: 140}, "a doll in a folded boat on a lake", 2, {"calm", "travel"}),
        "doll_seraph": (_seraph, 2, {11: 140}, "a paper angel beating its wings", 2, {"calm"}),
        "toy_whirly": (_whirly, 2, {11: 160}, "a toy helicopter looping the loop", 4, {"travel", "playful"}),
        "doll_skid": (_skid, 2, {11: 150}, "a doll and a banana skin", 3, {"playful"}),
        "zipped_speech": (_zipbubble, 2, {11: 140}, "a speech bubble zipped shut", 3, {"story"}),
        "doll_cupphone": (_cupphone, 2, {11: 150}, "two dolls on paper-cup phones, the string cut", 3, {"playful"}),
        "poorly_bean": (_beanie, 2, {11: 150}, "a kidney bean with a plaster, then better", 3, {"playful"}),
        "paper_cat_maybe": (_papercat, 2, {8: 160}, "a cat, or a doll in cat ears", 3, {"animal", "playful"}),
        "doll_roofpop": (_roofpop, 2, {11: 160}, "a doll going up through the roof", 4, {"playful"}),
        "smoky_eggpan": (_eggpan, 2, {11: 170}, "an egg in a hot pan, then tossed", 3, {"food"}),
        "tabbed_suit": (_tabsuit, 2, {8: 165}, "clothes for a paper doll, tabs and all", 3, {"fashion"}),
        "tabbed_coat": (_tabcoat, 2, {8: 165}, "a long paper coat, then on the doll", 3, {"fashion"}),
        "doll_whisper": (_hushhush, 2, {11: 130}, "one doll whispers to another", 2, {"story"}),
        "doll_callhorn": (_callhorn, 2, {11: 170}, "a doll calling through a paper cone", 4, {"music"}),
        "doll_bowbox": (_bowbox, 2, {8: 170}, "a box with a bow, a diamond in it", 3, {"fashion", "festive"}),
        "tied_bundle": (_bundle, 2, {8: 170}, "a tied bundle of paper notes, then two", 3, {"playful"}),
        "grinning_slime": (_slimy, 2, {11: 170}, "slime with a face coming down", 4, {"playful"}),
        "doll_on_a_spring": (_springdoll, 2, {11: 170}, "a doll out of a toy box on a spring", 4, {"playful"}),
        "doll_coinflick": (_flick, 2, {8: 190}, "a coin with a doll's head, flicked", 3, {"playful"}),
        "citrus_glass": (_citrus, 2, {11: 150}, "a glass of lemon and lime with a straw", 3, {"food", "party"}),
        "masked_raccoon": (_bandit, 2, {11: 160}, "a raccoon with a sack, then caught", 3, {"animal", "playful"}),
        "doll_lifebelt": (_throwring, 2, {8: 165}, "a lifebelt, then a doll in it", 3, {"story"}),
        "doll_growing_nose": (_growingnose, 2, {11: 150}, "a doll's nose growing", 3, {"playful", "face"}),
        "doll_partywear": (_dressedup, 2, {8: 175}, "a doll in a top hat, then in a paper crown", 4, {"fashion", "party"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the chain, drawn right across the wall -----------------------------------------------------------------------------------------------

HATS = ("top", "bow", "cap", "crown", "bowler", "phones")


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def chain(n: int, colors: tuple, hats: int | None = None, hop: int = 0, tall: float = 430, y: float = 0, gap: float | None = None, faces: bool | None = None, wave: bool = False, robes: bool = False) -> list[list[int]]:
    """n paper dolls hand in hand, frocks and trousers in turn, each cut in one line. hats: which hat the first one has (None: no hats);
    hop: 1 or 2 lifts every other one; gap: how far apart they stand (a small gap is a chain half folded up); faces: dots and a smile;
    wave: the two on the ends wave their free hand; robes: frocks down to the floor, which saves the feet."""
    gap = min(230, 655 / n) if gap is None else gap
    h = min(tall, max(gap, 60) * 2.75)
    faces = n <= 3 if faces is None else faces
    out = []
    for i in range(n):
        x, dy = (i - (n - 1) / 2) * gap, y + (h * 0.07 * (1 if (i + hop) % 2 else -1) if hop else 0)
        up = lambda v: dy + h * v                                                              # noqa: E731
        hand, arm = y + h * 0.13, gap / 2
        a, b = [x - arm, hand], [x + arm, hand]
        if wave and i == 0:
            a = [x - arm * 0.9, up(0.42)]
        if wave and i == n - 1:
            b = [x + arm * 0.9, up(0.42)]
        waist = [[x - h * 0.045, up(0.2)], [x + h * 0.045, up(0.2)]]
        low = -0.5 if robes else -0.24
        legs = [[x - h * 0.17, up(low)], [x + h * 0.17, up(low)]] if i % 2 == 0 else [[x - h * 0.12, up(-0.5)], [x, up(-0.06)], [x + h * 0.12, up(-0.5)]]
        strokes = [[a, waist[0], *legs, waist[1], b], _arc(x, up(0.33), h * 0.115, h * 0.115, 270, 630, 8 if n < 5 else 6)]
        if i % 2 == 0 and not robes:
            strokes += [[[x + s * h * 0.07, up(-0.24)], [x + s * h * 0.07, up(-0.5)]] for s in (-1, 1)]
        out += _lines(strokes, colors[i % len(colors)])
        if faces:
            c, r = colors[(i + 1) % len(colors)], h * 0.115
            out += _lines([[[x + s * r * 0.4, up(0.33) + r * 0.35], [x + s * r * 0.4, up(0.33)]] for s in (-1, 1)] + [_arc(x, up(0.33) - r * 0.2, r * 0.45, r * 0.35, 200, 340, 3)], c)
        if hats is not None:
            k = h * 0.115 / 23
            out += _lines([[[x + p[0] * k, up(0.33) + (p[1] - 61) * k] for p in s] for s in _hat(HATS[(i + hats) % len(HATS)])], colors[(i + 1) % len(colors)])
    return out


# --- the type: Futural, leaning; and the eight ways the title is printed --------------------------------------------------------------------

LEAN = 0.24


def leaning(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word leaning to the right, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    slanted = [[[[p[0] + LEAN * p[1], p[1]] for p in s] for s in g] for g in glyphs]
    xs = [p[0] for g in slanted for s in g for p in s]
    k, mid = min(1.6, 2 * width / (max(xs) - min(xs))), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in slanted:
        if g:
            out += _lines([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], colors[i % len(colors)])
            i += 1
    return m.hard_fit(out, budget)


def letter(ch: str, x: float, y: float, w: float, h: float, color: str, lean: float = LEAN, slope: float = 0) -> list[list[int]]:
    """One letter in a box of its own (w, h: half its width, its full height); slope: the fold of paper it is printed on runs up or down."""
    strokes = m.glyph_strokes(ch, "Futural", h, 0, 10 ** 6)[0]
    xs = [p[0] for s in strokes for p in s]
    k, mid = 2 * w / max(1, max(xs) - min(xs)) if max(xs) - min(xs) > w * 0.6 else 1, (max(xs) + min(xs)) / 2
    return _lines([[[(p[0] - mid) * k + lean * p[1] + x, p[1] + y + slope * (p[0] - mid) * k] for p in s] for s in strokes], color)


def held(text: str, colors: tuple, first: int = 0, tall: float = 300, size: float = 170) -> list[list[int]]:
    """Dolls hand in hand, each standing on a letter of its own."""
    n = len(text)
    gap = 655 / n
    out = chain(n, colors, tall=tall, y=118, faces=False, robes=n > 4)
    for i, ch in enumerate(text):
        out += letter(ch, (i - (n - 1) / 2) * gap, -190, gap * 0.3, size, colors[(i + first + 1) % len(colors)], 0.1)
    return out


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 8
    if k == 0:          # bunting: a letter to a flag
        out = _lines([[[-334 + 95.4 * i, 130 - 80 * math.sin(math.pi * i / 7)] for i in range(8)]], "green")
        for i, ch in enumerate(LETTERS):
            x = -287 + 82 * i
            y = 130 - 80 * math.sin(math.pi * (x + 334) / 668)
            out += _lines([[[x - 35, y], [x - 35, y - 165], [x + 35, y - 165], [x + 35, y]]], "white") + letter(ch, x, y - 84, 19, 100, "purple", 0.1)
        return m.hard_fit(out, room), {11: 125}, "on bunting, a letter to a flag"
    if k == 1:          # on a sheet folded like a fan
        top = [[-332 + 83 * i, 150 - 50 * (i % 2)] for i in range(9)]
        out = _lines([top, [[x, y - 250] for x, y in top], *[[[x, 150], [x, -100]] for x in (-332, 332)]], "white")
        for i, ch in enumerate(LETTERS):
            out += letter(ch, -290 + 83 * i, 0, 25, 150, ("purple", "green")[i % 2], 0, (-0.6, 0.6)[i % 2])
        return m.hard_fit(out, room), {11: 130}, "on a sheet folded like a fan, a letter to a fold"
    if k == 2:          # cut out along the dashes
        dashes = [[[x, y], [x + 80, y]] for y in (150, -150) for x in range(-320, 300, 190)]
        return leaning(WORD, ("green",), 175, 318, room - 44) + _lines(dashes, "white") + _lines([[[p[0] * 0.7 + 250, p[1] * 0.7 + 150] for p in s] for _, s in _snip(0)[-4:]], "purple"), {11: 115}, "between two dashed lines, scissors on one"
    if k == 3:          # the peak: every colour
        rays = [_ray(0, 0, d, 236, 326) for d in (45, 62, 80, 100, 118, 135)]
        return leaning(WORD, SIX, 210, 326, room - 24) + _lines(rays, "yellow") + _lines([[[x, -y] for x, y in s] for s in rays], "purple"), {11: 130}, "in every colour, rays above and below"
    if k in (4, 5):     # four dolls to a word
        return m.hard_fit(held(("WITH", "THEM")[k - 4], SIX, 3 * (k - 4)), room), {11: (140, 150)[k - 4]}, ("its first word, a doll on every letter", "its second word, a doll on every letter")[k - 4]
    if k == 6:          # all eight
        return m.hard_fit(held(LETTERS, SIX, 2, 250, 150), room), {11: 120}, "all eight dolls, all eight letters"
    tag = [[[-326, 0], [-262, 92], [326, 92], [326, -92], [-262, -92], [-326, 0]], _arc(-268, 0, 13, 13, 0, 360, 6), [[-268, 13], [-300, 130], [-220, 190], [-150, 128]]]
    return leaning(WORD, ("white",), 125, 246, room - 20, 40, 0) + _lines(tag, "purple"), {11: 110}, "on a luggage tag"


# --- the lists: the projector plays the drum part itself --------------------------------------------------------------------------------------

KICKS = (0, 3, 3.5, 5, 5.5, 6.5, 7)           # beats into the two-bar loop, which starts on even bars
SNARES = (2, 6)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, hat, snare, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat, a step on every eighth: `kick(i)` on the low hits, `snare(i)` on the snare, `hat(i)` on the rest."""
    start = 4 * (int(n) % 2) + beat
    hits = [h for h in (i / 2 for i in range(int(2 * beats) + 1)) if h < beats - 0.05]
    specs, i = [], 0
    for h in hits:
        at = (h + start) % 8
        specs.append(snare(i) if at in SNARES else kick(i) if at in KICKS else hat(i))
        i += 1
    return struck(tuple(hits), specs, beats)


SINES = 26                                     # a row of waves, in the arcs group


def scissors(a, b, k):
    """Scissors opening and shutting."""
    return lambda i: m.spec((m.X, m.HOURGLASS)[(i // 2 + k) % 2], color=a, rotate=(238, 172)[i % 2], hmove=(0, 236)[i % 2], zoom=195), lambda i: m.spec(m.VEE, color=b, rotate=(240, 174)[i % 2], hmove=225), \
        lambda i: m.spec(m.CROSS, color=b, rotate=248)


def concertina(a, b, k):
    """Paper folding up like a fan: bars wide, bars narrow."""
    return lambda i: m.spec((m.BARS, m.SIDES)[(i // 2 + k) % 2], color=a, size=(0, 60, 30, 90)[i % 4], hmove=(240, 0)[i % 2], rotate=(0, 238)[i % 2]), lambda i: m.spec(m.ZIGZAG, color=b, hmove=250, rotate=(64, 0)[i % 2]), \
        lambda i: m.spec(m.BARS, color=b, rotate=242)


def unfolding(a, b, k):
    """One crease, then two, then a whole sheet, opening."""
    return lambda i: m.spec((m.VLINE, m.SIDES, m.BOX, m.DIAMOND)[(i + k) % 4], color=a, size=(90, 40, 0, 20)[i % 4], hmove=(0, 236)[i % 2], rotate=(240, 230)[i % 2]), lambda i: m.spec(m.LINE, color=b, rotate=(236, 168)[i % 2], vmove=215), \
        lambda i: m.spec(m.OCTAGON, color=b, rotate=240, zoom=205)


def streamers(a, b, k):
    """Paper streamers thrown across the room."""
    return lambda i: m.spec((SINES, m.SWIRL, m.SPIRAL)[(i + k) % 3], "arcs", color=a, wave=(210, 0)[i % 2], hmove=(240, 222)[i % 2], rotate=(64, 230)[i % 2]), lambda i: m.spec(m.ARCHES, "arcs", color=b, vmove=235, rotate=(64, 0)[i % 2]), \
        lambda i: m.spec(m.IRIS, "arcs", color=b, rotate=246)


def confetti(a, b, k):
    """Scraps of paper coming down."""
    return lambda i: m.spec((m.SHARDS, m.DIAMOND, m.TRIANGLE)[(i + k) % 3], color=a, size=(0, 70, 30)[i % 3], rotate=(244, 172)[i % 2], vmove=(236, 0)[i % 2]), lambda i: m.spec(m.DASH, color=b, vmove=246, rotate=(24, 44, 64)[i % 3]), \
        lambda i: m.spec(m.STAR7, color=b, rotate=238, zoom=200)


def snowcuts(a, b, k):
    """Folded circles cut full of holes, turning."""
    return lambda i: m.spec(*((m.STAR12, "lines"), (m.DASH_RING, "arcs"), (m.PETALS, "arcs"))[(i + k) % 3], color=a, rotate=(240, 170)[i % 2], zoom=190), lambda i: m.spec(m.WAVY_RING, "arcs", color=b, size=(50, 110)[i % 2], rotate=228), \
        lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=205)


def rosettes(a, b, k):
    """Paper rosettes: pleats spread into a wheel."""
    return lambda i: m.spec(*((m.SUN, "arcs"), (m.WEDGES, "lines"), (m.FAN5, "lines"))[(i + k) % 3], color=a, rotate=(236, 168)[i % 2], hmove=(0, 224)[i % 2]), lambda i: m.spec(m.RING, "arcs", color=b, size=(30, 100)[i % 2], hmove=215), \
        lambda i: m.spec(m.STAR8, color=b, rotate=246)


def handstand(a, b, k):
    """Two of everything, hand in hand, going round."""
    return lambda i: m.spec((m.HOURGLASS, m.Y3, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 4 == 3], rotate=(234, 176)[i % 2], hmove=(226, 0)[i % 2], zoom=188), lambda i: m.spec(m.SIDES, color=b, rotate=(244, 176)[i % 2], size=(0, 60)[i % 2]), \
        lambda i: m.spec(m.RAILS, color=b, vmove=246)


def pleats(a, b, k):
    """Steps and zigzags running along the edge of the paper."""
    return lambda i: m.spec((m.STAIRS, m.ZIGZAG, m.DIAG)[(i + k) % 3], color=a, hmove=(248, 236)[i % 2], rotate=(64, 0, 40)[i % 3]), lambda i: m.spec(m.RAILS, color=b, vmove=238, rotate=(60, 64)[i % 2]), \
        lambda i: m.spec(m.X, color=b, rotate=250, zoom=205)


def paperflowers(a, b, k):
    """Tissue flowers opening."""
    return lambda i: m.spec((m.BLOOM, m.FLOWER, m.PETALS)[(i + k) % 3], "arcs", color=a, rotate=(240, 164)[i % 2], size=(0, 40)[i % 2]), lambda i: m.spec(m.RING, "arcs", color=b, size=(120, 40)[i % 2], vmove=222), \
        lambda i: m.spec(m.SUN, "arcs", color=b, rotate=244, zoom=200)


LISTS = {f.__name__: f for f in (scissors, concertina, unfolding, streamers, confetti, snowcuts, rosettes, handstand, pleats, paperflowers)}


# --- the score -----------------------------------------------------------------------------------------------------------------------------

def _framed(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a section with drums never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


W, P, GR, R, CY = m.WHITE, m.VIOLET, m.GREEN, m.RED, m.CYAN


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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 295, motion_: dict | None = None, frame: str = "", word: bool = False):
        """A picture on its line; if WORDS allows a word from that line and `word` is set, it stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.68, 0, 100, **how)
            low = leaning(said, (colors[1],), 130, min(300, 62 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -225)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _framed(icons.icon(name, k, colors, size, **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def pair(self, n: float, beat: float, name: str, steps: tuple, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None):
        """A picture and its double, face to face: in the last refrain everything has found company."""
        points = []
        for i, k in enumerate(steps):
            points += icons.icon(name, k, colors[3 * i:3 * i + 3], 205, (-168, 168)[i], (26, -26)[i], mirror=bool(i))
        self.pic(n, beat, what, points, motion_ or dict(icons.ICONS[name].motion), line, f"pair:{name}")

    def dolls(self, n: float, beat: float, count: int, colors: tuple, what: str, motion_: dict, line: int | None = None, extra: list | None = None, **how):
        """The motif: the chain, `count` dolls long."""
        cue = self.pic(n, beat, what, chain(count, colors, **how) + (extra or []), motion_, line, f"chain:{count}")
        if cue:
            cue.count = count

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2.9, k: int = 0):
        """One of LISTS, on the drums."""
        scenes = groove(*LISTS[name](a, b, k), n, beat, beats)
        if self.rainbow:                       # paper, crayon, paper, crayon
            scenes = [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": W if i % 2 else m.RAINBOW[(i + k) % 7]}) for i, s in enumerate(scenes)]
        self.play(n, beat, scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        self.pic(n, beat, what, cue.points, motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        """The title, printed another way."""
        points, motion_, how = the_title(k, self.room(bar(n, beat)))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", WORD)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def hole(self, n: int, beat: float = 1.6):
        """The bar before a drop: everything stops, and so does the light."""
        self.dark(bar(n, beat), f"dark before bar {n + 1}, where the drums stop")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2.9):
        """A list whole on the downbeat, out of the dark (a drawing would trace itself in early): six steps, the fifth on the snare."""
        self.play(n, 0, struck((0, .5, 1, 1.5, 2, 2.5), specs, beats), what, "drop")


def _opening(s: Score) -> None:
    """Bars 0-3, a voice on its own: paper, folds, a drawing, scissors."""
    s.dark(-1.2, "dark")
    s.icon(0, 0.9, "doll_sheet", 0, ("white", "white", "purple"), "A sheet of paper, its folds marked", None, 300, {8: 140})
    s.icon(0, 3.9, "doll_sheet", 1, PAPER, "Folded like a fan", 0, 300, {11: 140})
    s.icon(1, 2.9, "doll_sheet", 2, PAPER, "Folded up, half a doll drawn on the front", 0, 300, {11: 120})
    s.icon(2, 1.9, "dash_snip", 0, PAPER, "Scissors, open, on the dashes", None, 320, {11: 125})
    s.icon(3, 0.5, "dash_snip", 1, PAPER, "Snip", None, 320, {11: 150})
    s.hole(3)


def _refrain_one(s: Score) -> None:
    """Bars 4-11: four long lines, a picture for each half. White and pink, a little green."""
    s.drop(4, [m.spec(m.VLINE, color=W, rotate=236), m.spec(m.SIDES, color=P, size=60, rotate=232), m.spec(m.BARS, color=W, size=40, hmove=244), m.spec(m.BARS, color=P, hmove=240), m.spec(m.STAR12, color=W, rotate=244),
               m.spec(m.BOX, color=GR, rotate=224, zoom=205)], "DROP: the paper opens: one crease, two, a whole row")
    s.dolls(4, 2.9, 2, PAPER, "It comes out as two, hand in hand", {8: 175}, 3)
    s.icon(5, 1.9, "balloon_head_doll", 0, PAPER, "A doll with a balloon for a head", 3, 300, {8: 186})
    s.icon(6, 0.6, "paper_bunny", 0, ("white", "purple", "purple"), "A paper rabbit", 4, word=True)
    s.beams(6, 3, "scissors", P, W)
    s.icon(7, 1.9, "three_carrots", 0, ("purple", "green"), "Three carrots, pulled up", 4, 300, {8: 175}, "corners")
    s.icon(8, 0.6, "moon_on_thread", 0, ("white", "purple", "green"), "A moon on a string", 5, 290, {8: 165})
    s.beams(8, 3, "unfolding", W, P)
    s.icon(9, 1.9, "doll_surfer", 0, ("white", "purple", "green"), "The doll on a surfboard", 5, 310, {8: 178})
    s.icon(10, 0.6, "scrawled_badge", 0, PAPER, "A name badge", 6, 290, {8: 176})
    s.beams(10, 3, "confetti", P, W)
    s.icon(11, 1.9, "doll_twirl", 0, ("purple", "white", "green"), "The doll twirls", 6, 310, {8: 195})


def _chain_grows(s: Score) -> None:
    """Bars 12-19: eight short lines. One doll, two, bricks, four, the title, six, seven, eight."""
    s.dolls(12, 0.7, 1, PAPER, "One doll", {8: 170}, 7, tall=520, extra=m.posts((-332, 332), "purple"))
    s.beams(12, 3.1, "concertina", W, P, 2.7)
    s.dolls(13, 1.9, 2, PAPER, "Two, a heart between them", {11: 160}, 8, extra=_lines([_heart(0, 215, 0.55)], "purple"), y=-60)
    s.icon(14, 0.6, "studded_blocks", 0, ("white", "purple", "green"), "Toy bricks, stacked up", 9, 300, {8: 180})
    s.beams(14, 3, "handstand", P, W)
    s.dolls(15, 1.9, 4, PAPER, "Four", {8: 180}, 10, hop=1)
    s.title(16, 0.7, 0, 11)
    s.beams(16, 3.1, "pleats", W, P, 2.7, 1)
    s.dolls(17, 1.9, 6, PAPER, "Six", {8: 185}, 12, hop=2)
    s.dolls(18, 1.0, 7, PAPER, "Seven", {8: 160}, 13)
    s.dolls(19, 0.9, 8, PAPER, "Eight, right across the wall, the ends waving", {11: 170}, 14, hop=1, wave=True)


def _night(s: Score) -> None:
    """Bars 20-27: no drums. White and pink: a drive through town, long thin beams between the pictures."""
    c = ("white", "purple", "purple")
    s.icon(20, 1.0, "paper_night_car", 0, c, "A paper car under the roofs", 15, 300, {11: 150}, word=True)
    s.haze(20, 3.7, "gateway", ("purple", "white"), "Haze: street lamps going by", 15, {8: 165})
    s.icon(21, 2.0, "folded_snowcut", 1, c, "Cold air: a cut-out snowflake", 15, 300, {6: 165})
    s.icon(22, 0.8, "taped_paper_heart", 0, ("purple", "white", "white"), "A paper heart, torn", 16, 300, {11: 140})
    s.haze(22, 3.2, "light_sheet_sweep", ("purple", "white"), "Haze: one sheet of light, falling", 16)
    s.icon(23, 1.9, "taped_paper_heart", 1, ("purple", "white", "white"), "Taped together again", 16, 300, {8: 160})
    s.icon(24, 0.8, "doll_pockets", 0, ("white", "white", "purple"), "Paper notes in every pocket", 17, 300, {8: 165})
    s.icon(24, 3.6, "doll_pockets", 1, ("white", "white", "purple"), "Up they go", 17, 300, {11: 190})
    s.icon(25, 3.0, "swaying_watch", 0, c, "A wrist watch, dancing", 18, 300, {8: 170})
    s.builtin(26.35)
    s.hole(27)


def _verse_long(s: Score) -> None:
    """Bars 28-35: the drums are back. Green. Two pictures to a line."""
    s.drop(28, [m.spec(m.STAR8, color=GR, rotate=240), m.spec(m.X, color=W, rotate=226, zoom=200), m.spec(m.WEDGES, color=GR, rotate=234), m.spec(m.BARS, color=P, hmove=244), m.spec(m.STAR12, color=W, rotate=248),
                m.spec(m.FAN5, color=GR, rotate=230, zoom=205)], "DROP: the drums come back, green")
    s.icon(28, 2.9, "doll_dunk", 0, GRASS, "The doll goes up with the ball", 19, 310, {8: 178})
    s.icon(29, 1.9, "doll_dunk", 1, GRASS, "Through the net", 19, 310, {8: 188})
    s.icon(30, 0.6, "doll_windup_teeth", 0, ("green", "white", "purple"), "Wind-up teeth", 20, 300, {8: 180}, "posts")
    s.beams(30, 3, "scissors", GR, W, k=1)
    s.icon(31, 1.9, "doll_windup_teeth", 1, ("green", "white", "purple"), "Wide open, and a brush", 20, 310, {8: 190})
    s.icon(32, 0.6, "doll_beads", 0, ("white", "purple", "green"), "A necklace too big for the doll", 21, 300, {8: 172})
    s.beams(32, 3, "streamers", GR, W)
    s.icon(33, 1.9, "doll_pondboat", 0, ("white", "purple", "green"), "A folded boat on a small lake", 21, 310, {11: 170}, word=True)
    s.icon(34, 0.6, "doll_seraph", 0, ("white", "green", "green"), "A paper angel, wings down", 22, 300, {11: 160})
    s.beams(34, 3, "rosettes", GR, W)


def _verse_quick(s: Score) -> None:
    """Bars 36-43: a line a bar; a picture on the end of each."""
    s.icon(35, 1.9, "doll_seraph", 1, ("white", "green", "green"), "Wings up", 22, 310, {8: 185})
    s.icon(36, 0.6, "toy_whirly", 1, GRASS, "A toy helicopter, looping", 23, 320, {6: 160})
    s.beams(36, 3, "pleats", GR, W)
    s.icon(37, 1.9, "doll_skid", 1, ("white", "purple", "green"), "A banana skin", 24, 310, {6: 150})
    s.icon(38, 0.6, "zipped_speech", 1, ("white", "green", "purple"), "A speech bubble, zipped shut", 25, 310, {8: 175})
    s.beams(38, 3, "concertina", GR, P)
    s.icon(39, 1.9, "doll_cupphone", 1, ("white", "purple", "green"), "Paper-cup phones, the string cut", 26, 325, {8: 188})
    s.icon(40, 0.6, "poorly_bean", 0, ("green", "white", "purple"), "A bean, feeling poorly", 27, 300, {8: 178}, "posts", word=True)
    s.beams(40, 3, "snowcuts", GR, W)
    s.icon(41, 1.9, "paper_cat_maybe", 1, ("white", "purple", "green"), "Not a cat after all", 28, 310, {8: 178}, "corners")
    s.icon(42, 0.6, "doll_roofpop", 1, ("white", "green", "purple"), "Up through the roof", 29, 310, {11: 195}, word=True)
    s.icon(42, 3.5, "smoky_eggpan", 0, ("green", "white", "purple"), "An egg in a hot pan", 30, 310, {8: 190})
    s.hole(43)


def _refrain_two(s: Score) -> None:
    """Bars 44-51: the refrain's things a moment later, in pink."""
    s.drop(44, [m.spec(m.HOURGLASS, color=P, rotate=236), m.spec(m.CROSS, color=W, rotate=246), m.spec(m.SHARDS, color=P, rotate=228, zoom=200), m.spec(m.ZIGZAG, color=GR, hmove=246), m.spec(m.STAR12, color=W, rotate=250),
                m.spec(m.TREFOIL, color=P, rotate=240, zoom=205)], "DROP: pink, scissors and scraps")
    s.icon(44, 2.9, "doll_dart", 0, CRAYON, "The doll in a paper aeroplane", 31, 325, {8: 188})
    s.builtin(45.45)
    s.icon(46, 1.4, "paper_bunny", 2, ("white", "purple", "green"), "The rabbit comes out of a hat", 32, 310, {8: 178}, "posts")
    s.icon(47, 0.6, "three_carrots", 1, ("purple", "green"), "Somebody has been at the carrots", 32, 310, {8: 185}, word=True)
    s.beams(47, 3, "paperflowers", P, W)
    s.icon(48, 1.7, "moon_on_thread", 1, CRAYON, "Somebody is sitting in the moon", 33, 310, {8: 185})
    s.icon(49, 0.7, "doll_surfer", 1, ("white", "purple", "green"), "Under the curl of the wave", 33, 320, {8: 190})
    s.beams(49, 3.1, "streamers", P, W, 2.7, 1)
    s.icon(50, 1.8, "scrawled_badge", 1, ("white", "green", "purple"), "The name on the badge has changed", 34, 310, {8: 182})
    s.icon(51, 0.8, "doll_twirl", 1, CRAYON, "And a twirl the other way", 34, 320, {8: 200})


def _hats(s: Score) -> None:
    """Bars 52-59: the short lines again. Three dolls, and the hats go round."""
    s.dolls(52, 0.7, 3, CRAYON, "Three dolls in a top hat, a bow and a cap", {8: 178}, 35, hats=0)
    s.beams(52, 3.1, "handstand", W, P, 2.7, 1)
    s.title(53, 1.9, 1, 36)
    s.icon(54, 0.6, "studded_blocks", 1, CRAYON, "The bricks again, a head on top", 37, 310, {8: 185})
    s.beams(54, 3, "unfolding", P, GR, k=1)
    s.dolls(55, 1.9, 3, CRAYON, "The hats have gone round one", {8: 180}, 38, hats=2)
    s.title(56, 0.7, 2, 39)
    s.beams(56, 3.1, "confetti", P, GR, 2.7, 1)
    s.icon(57, 1.9, "doll_facecard", 0, CRAYON, "A doll at each end of a playing card", 40, 310, {8: 185})
    s.icon(58, 0.6, "doll_topper", 1, CRAYON, "One left on the cake, and a hat", 41, 300, {8: 185})
    s.icon(58, 3.6, "paper_gem", 1, CRAYON, "A diamond cut out of paper", 42, 310, {8: 190})
    s.hole(59)


def _haze(s: Score) -> None:
    """Bars 60-67: no pictures. The paper is all light now: streamers, blades and fans."""
    s.drop(60, [m.spec(SINES, "arcs", color=GR, wave=210, hmove=235), m.spec(m.LINE, color=W, rotate=240), m.spec(m.FAN5, color=GR, rotate=226), m.spec(m.WEDGES, color=GR, hmove=228), m.spec(m.STAR12, color=W, rotate=246),
                m.spec(m.X, color=P, rotate=240)], "DROP: streamers of light")
    s.beams(60, 3, "streamers", GR, W, 2.9, 2)
    s.haze(61, 2, "scissor_planes", ("green", "white"), "Haze: scissor blades, the length of the room", 43)
    s.beams(62, 0.5, "concertina", GR, W, 2.4, 2)
    s.haze(62, 3, "fan_swing", ("green", "white"), "Haze: a paper fan opens and shuts", 44, {8: 185})
    s.haze(63, 1.5, "three_planes", ("white", "green"), "Haze: three sheets, tilting", 44, {8: 178})
    s.beams(64, 0, "scissors", GR, W, 2.9, 2)
    s.beams(64, 3, "rosettes", GR, W, 2.9, 1)
    s.haze(65, 2, "triangle_corridor", ("purple", "white"), "Haze: a corridor folded out of three sheets", 45)
    s.haze(66, 0, "double_helix", ("purple", "white"), "Haze: two streamers wound together", None, {8: 170, 11: 120})
    s.rise(66, 2.6, 3.2, lambda i: m.spec((m.LINE, m.X, m.STAR8, m.STAR12)[min(3, i)], color=(W, GR, P)[i % 3], rotate=(64 - 9 * i) % 65, zoom=205, hmove=(212, 0)[i % 2]), "RISER: one beam, two, eight, twelve")
    s.hole(67, 1.8)


def _verse_two(s: Score) -> None:
    """Bars 68-75: a bird out of the dark, then doll clothes."""
    s.builtin(68)
    s.icon(69, 0.9, "tabbed_suit", 0, GRASS, "Clothes for a paper doll, tabs and all", 49, 310, {8: 178}, "corners", word=True)
    s.beams(69, 3.4, "unfolding", GR, W, 2.4, 2)
    s.logo(70, 1.9, "knot_hexagon", ("white", "green"), {8: 180})
    s.icon(71, 0.7, "tabbed_coat", 1, ("white", "purple", "green"), "A long coat, and it fits", 51, 310, {8: 180}, "posts")
    s.beams(71, 3.1, "rosettes", P, GR, 2.7, 2)
    s.icon(72, 1.8, "doll_whisper", 1, ("white", "purple", "green"), "One doll whispers it to another", 52, 310, {8: 180})
    s.icon(73, 0.8, "doll_callhorn", 1, GRASS, "And then through a paper cone", 53, 315, {8: 185})
    s.beams(73, 3.2, "snowcuts", W, GR, 2.6, 1)
    s.icon(74, 1.8, "doll_bowbox", 1, ("white", "purple", "green"), "A box with a bow, and what was in it", 54, 310, {8: 182})
    s.icon(75, 0.8, "tied_bundle", 0, GRASS, "A bundle of paper notes", 55, 310, {8: 180}, "corners")
    s.icon(75, 2.9, "tied_bundle", 1, GRASS, "And another on top", 55, 310, {8: 190})


def _verse_slime(s: Score) -> None:
    """Bars 76-83: greener still; a line a bar."""
    s.icon(76, 1.2, "grinning_slime", 1, GRASS, "Slime, grinning, all the way down", 56, 325, {11: 205})
    s.beams(76, 3.6, "streamers", GR, P, 2.2, 1)
    s.icon(77, 2.0, "doll_on_a_spring", 1, GRASS, "Out of the box on a spring", 57, 310, {8: 195})
    s.icon(78, 0.8, "doll_coinflick", 0, GRASS, "A coin, flicked", 58, 300, {8: 200})
    s.beams(78, 3.2, "confetti", GR, W, 2.6, 2)
    s.icon(79, 1.9, "citrus_glass", 0, ("white", "purple", "green"), "Lemon and lime in a tall glass", 59, 310, {11: 185}, word=True)
    s.icon(80, 0.8, "masked_raccoon", 1, ("white", "purple", "green"), "A raccoon in a mask, paws up", 60, 310, {8: 190}, "posts")
    s.beams(80, 3.2, "handstand", GR, W, 2.6, 2)
    s.icon(81, 1.9, "doll_lifebelt", 1, GRASS, "A lifebelt", 61, 310, {8: 182})
    s.icon(82, 0.8, "doll_growing_nose", 1, GRASS, "A nose that keeps growing", 62, 320, {8: 185}, "corners")
    s.icon(82, 3.8, "doll_partywear", 0, ("white", "purple", "green"), "Dressed up to go out", 63, 315, {8: 185}, "posts")
    s.hole(83)


def _refrain_three(s: Score) -> None:
    """Bars 84-91: the peak and the only rainbow: everything in pairs."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(84, [m.spec(m.STAR12, color=six[0], rotate=246), m.spec(m.PETALS, "arcs", color=six[1], rotate=232), m.spec(m.WEDGES, color=six[2], rotate=214, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=248),
                m.spec(m.STAR12, color=six[5], rotate=236), m.spec(m.BLOOM, "arcs", color=six[4], rotate=250)], "DROP: every crayon in the box")
    s.pair(84, 2.9, "doll_dart", (0, 0), SIX, "Two paper aeroplanes", 64, {6: 185})
    s.pair(85, 1.9, "balloon_head_doll", (0, 1), SIX, "Two balloon heads, one coming loose", 64, {8: 178})
    s.pair(86, 0.6, "paper_bunny", (0, 1), SIX, "Two rabbits", 65, {8: 190})
    s.beams(86, 3, "paperflowers", W, W, k=1)
    s.pair(87, 1.9, "three_carrots", (0, 1), ("yellow", "green", "red", "red", "cyan", "purple"), "Six carrots", 65, {8: 192})
    s.title(88, 0.6, 3)
    s.beams(88, 3, "snowcuts", W, W, k=1)
    s.pair(89, 1.9, "doll_surfer", (0, 1), SIX, "Two surfers", 66, {8: 195})
    s.logo(90, 0.6, "knot_rainbow", SIX[:2], {8: 200})
    s.beams(90, 3, "rosettes", W, W)
    s.pair(91, 1.9, "doll_twirl", (0, 0), SIX, "Two dolls twirl", 67, {8: 205})


def _all_eight(s: Score) -> None:
    """Bars 92-99: the chain for the last time, in colour, until it can spell."""
    s.dolls(92, 0.7, 2, SIX, "Two", {8: 195}, 68, tall=520, hats=3)
    s.beams(92, 3.1, "concertina", W, W, 2.7, 1)
    s.dolls(93, 1.9, 4, SIX, "Four, jumping", {8: 200}, 69, hop=1)
    s.dolls(94, 0.7, 5, SIX, "Five, jumping", {8: 205}, 70, hop=2)
    s.beams(94, 3.1, "handstand", W, W, 2.7, 2)
    s.dolls(95, 1.9, 6, SIX, "Six", {8: 185}, 71, hop=1)
    s.title(96, 0.7, 4, 72)
    s.beams(96, 3.1, "snowcuts", W, W, 2.7, 0)
    s.title(97, 1.9, 5, 73)
    s.title(98, 1.9, 6, 74)
    s.hole(99)


def _folded_up(s: Score) -> None:
    """Bars 100-107: the beat with nobody on it. The credits; the chain folds away, and one doll waves."""
    s.rainbow = False
    s.drop(100, [m.spec(m.BARS, color=W, hmove=238), m.spec(m.STAR8, color=P, rotate=236), m.spec(m.BARS, color=W, size=60, rotate=232), m.spec(m.SIDES, color=P, hmove=240), m.spec(m.STAR12, color=W, rotate=244),
                 m.spec(m.LINE, color=GR, rotate=240)], "DROP: only the drums are left")
    s.haze(100, 2.9, "scanning_wall", ("white", "purple"), "Haze: a sheet of paper as wide as the room")
    s.pic(101, 1.9, f"Credit: {MAKER} on a strip of paper", leaning(MAKER, ("white",), 170, 300, 76) + _lines([_box(334, 150)], "purple"), {11: 115}, None, "credit", MAKER)
    s.beams(102, 3, "pleats", W, P, 2.9, 0)
    s.dolls(103, 2.4, 8, PAPER, "Eight again", {8: 168}, hop=1)
    s.logo(104, 0.9, "knot_viewfinder", ("white", "purple"), {8: 172})
    s.beams(104, 3.4, "concertina", W, P, 2.4)
    s.dolls(105, 2.0, 4, PAPER, "Folded once: four", {11: 160}, gap=120, tall=430)
    s.logo(106, 0.5, "knot_diamond", ("white", "green"), {8: 175})
    s.title(106, 2.9, 7)
    s.icon(107, 1.9, "doll_lead", 1, ("white", "purple", "green"), "Folded away to one, and it waves", None, 300, {11: 130})
    s.dark(bar(END), "dark where the loop is cut")


PARTS = (_opening, _refrain_one, _chain_grows, _night, _verse_long, _verse_quick, _refrain_two, _hats, _haze, _verse_two, _verse_slime, _refrain_three, _all_eight, _folded_up)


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
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)      # noqa: E731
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
