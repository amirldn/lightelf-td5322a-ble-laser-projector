"""Headsprung, LL COOL J: a jack-in-the-box called Jack, whose spring gets one turn longer every time the hook comes round.

    .venv/bin/python -m shows.tracks.headsprung             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.headsprung --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.headsprung --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.headsprung --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/headsprung.mp3, 267.320 s decoded, the row's own length)
  Tempo    Combs over the kick, the snare and the hats each fit 99.90 BPM. Laying hook 1 over hooks 2 and 3 sample by sample puts a bar at
           2.40244 s, so 99.899, with no drift in 72 bars.
  Bar one  1.250 s: bar n starts at 1.25 + 2.40244 n. The voice comes first, alone, a beat and a half ahead of it. The combs cannot tell
           this bar line from the one two beats later, but the song can: the low end steps up by 1.4 dB exactly on bars 4, 12, 20, 28 and
           so on to 100, and back down on bars 8, 16, 24; and the kick is on beat 0 of all of them.
  Drums    One bar, the same from bar 0 to the fade: kicks on beats 0, .75, 1.5 and 2.5, snares on 1 and 3, a hat on 3.5. That is GROOVE, and
           every list here changes on those hits, not on even eighths.
  Holes    None. The drums never stop, so there is no drop in the music: the sub dips once, in the second half of bar 21. The dark before
           each new section is this show's own doing, and so is its reason: the lid is pushed down before it flies up.
  Voice    The loop was subtracted from the song (the quietest fifth of every eighth bar), which leaves the voice. A rapped line fills one bar:
           in on beat .5, its rhyme on beat 3. A hook line is one bar too, and its last word is on beat 1.5, the third kick; so is the last
           syllable of the title, with its hiss at 1.35, in all 32 bars that have it. The page's own timings run 1 to 4 beats early, by a
           different amount each line; which line is in which bar was settled by its hissing consonants in 14 bars.
           Not certain: the three lines of the outro, which are half buried (to a beat or two), and any word inside a rapped line.

  bars     what is heard                      what is seen
  0-15     verse 1                            WOUND UP, red and white. Jack's box, and a thing with a spring in it, or a jump in it, for every line: a car
                                              on its coils, a toaster, a bee, a boxing glove, drum pads, a cork, a train, a boombox, a tipper, an armchair
  16-31    hook 1, twice                      DROP (haze sweep). The lid flies up. A mirror ball, a dance floor on springs, a slinky; the title in four ways
  32-47    verse 2                            DROP. THE GYM, white and yellow: a coiled straw, a till, a speed bag, a yo-yo, a gecko, a telephone and its
                                              cord, the bell for the next round, a weight that will not stay down, a skipping rope
  48-55    hook 2                             DROP. Yellow and red: pinball, a tin of paper snakes, a kangaroo (built-in), the title twice
  56-63    hook 2 again                       HAZE ONLY, but for the title once: coils of light, sheets that squash and stretch
  64-79    the bridge, to her, then to him    DROP. COLD STEEL, blue and white: a mirror, hair that springs into curls, a dryer packed away; a box in 3D
                                              (built-in), banknotes folded into a glider, a piggy bank left alone. The spring climbs, a turn a bar
  80-95    hook 3, twice                      PEAK, THE ONLY RAINBOW: Jack goes through the roof, and everything in the toy box jumps
  96-110   the beat and a few words, fading   Red and white again: the credits, Jack swaying, the title on his lid, one sheet of light, the box shut. Dark

THE LEAD is Jack, and THE MOTIF is his coil: one turn and then two in hook 1, one to four in the bridge, a turn a bar, and his head off the end of it at the peak.
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints the title twelve ways, each doing what a spring does (bounce, squash, stretch, hop
downstairs), and it is always whole on beat 1.5, where it is sung.
COLOUR: red pushes, white is steel, yellow lets go; blue only in the bridge. Three at most, but for PEAK to CALM.
TYPE: Futural capitals. Its frames only ever bend: a word that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets three plain words through by digest. Pictures and times are the same without it.
Lines about drink, money and women get a cork, a till, a mirror ball and an armchair. No size pulse anywhere.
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

TITLE = "Headsprung"
ARTIST = "LL COOL J"
AUDIO = "music/headsprung.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "headsprung-lyrics.txt"
DURATION = 267.32

BAR = 2.40244
BEAT = BAR / 4
BPM = 60 / BEAT
BAR0 = 1.25
END = 109                                     # the fade is 60 dB down by this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.72                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "pickup"), (0, "verse 1: wound up"), (16, "hook 1: the lid"), (24, "hook 1 again"), (32, "verse 2: the gym"), (48, "hook 2: pinball"),
            (56, "hook 2 again: haze"), (64, "bridge: curls"), (72, "bridge: notes"), (80, "hook 3: RAINBOW"), (88, "hook 3 again: RAINBOW"), (96, "outro: credits"), (105, "the fade"))
DROPS = (16, 32, 48, 64, 80, 96)
PEAK, CALM = 80, 96                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("headsprung")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {50.25: ("prog:animation_a:33", 5), 74: ("prog:animation_b:12", 5)}       # bar: (a kangaroo / a box in 3D, how many beats)
WORD = "HEADSPRUNG"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

RED, STEEL, GYM, PINBALL, COLD = ("red", "white", "yellow"), ("white", "red", "yellow"), ("yellow", "white", "red"), ("red", "yellow", "white"), ("white", "blue", "red")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2: the gym' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

SUNG = 1.5                                    # the beat a hook line's last word is on, and the title's last syllable
ONSETS = ((-1, 2.5), *[(n, 0.5) for n in range(1, 16)], *[(n, 0.0) for n in range(16, 32)], (32, 0.0), *[(n, 0.5) for n in range(33, 47)],
          *[(n, 0.0) for n in range(48, 96)], (96, 1.5), (98, 2.4), (100, 2.0))
_line = {n: i for i, (n, _) in enumerate(ONSETS)}                                   # bar -> its line of the page
CHANTS = tuple(b for first in (20, 28, 52, 60, 68, 76, 84, 92) for b in range(first, first + 4))       # the 32 bars that end on the title

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {10: (-1, "82a3537ff0db"), 40: (-1, "50ac81f97032"), 41: (-1, "a97b0931730e")}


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


def _coil(x0: float, y0: float, x1: float, y1: float, turns: float, w: float) -> list:
    """A spring seen from the side, from one end to the other: every throw straight across, every bend squared off. Four points a turn."""
    d = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    out = []
    for j in range(round(2 * turns) + 1):
        side = w if j % 2 else -w
        for t in (j / 2 - .11, j / 2 + .11):
            if -.01 < t < round(2 * turns) / 2 + .01:
                out.append([x0 + ux * d * t / turns - uy * side, y0 + uy * d * t / turns + ux * side])
    return out


def _face(x: float, y: float, r: float, mood: str = "grin", turn: float = 0) -> list:
    """Jack's face: a round head, two eyes and a mouth."""
    out = [(0, _arc(0, 0, r, r, 90, 450, 10))]
    if mood == "asleep":
        out += [(1, _arc(s * r * .36, r * .16, r * .18, r * .14, 180, 360, 3)) for s in (-1, 1)] + [(1, [[-r * .2, -r * .36], [r * .2, -r * .36]])]
    elif mood == "wow":
        out += [(1, [[s * r * .32, r * .38], [s * r * .32, r * .06]]) for s in (-1, 1)] + [(1, _arc(0, -r * .36, r * .24, r * .28, 90, 450, 6))]
    else:
        out += [(1, [[s * r * .32, r * .38], [s * r * .32, r * .06]]) for s in (-1, 1)] + [(1, _arc(0, -r * .06, r * .58, r * .54, 200, 340, 5) + [[-r * .55, -r * .24]])]
    return _all(out, turn=turn, dx=x, dy=y)


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _wheel(x: float, y: float, r: float, n: int = 7) -> list:
    return _arc(x, y, r, r, 90, 450, n)


def _jack(k: int = 0) -> list:
    """Jack in his box: 0 shut, 1 the lid lifting, 2 up on one turn of spring, 3 on two, 4 leaning left, 5 leaning right, 6 on three, 7 on four,
    8 his head clean off the end of it, 9 asleep on the edge."""
    k %= 10
    box = [(0, _rect(40, 28, 0, -70)), (2, [[-12, -70], [0, -56], [12, -70], [0, -84], [-12, -70]])]
    crank = [(1, [[40, -70], [56, -70], [56, -50], [66, -50]])]
    if k == 0:
        return _all(box + crank + [(1, [[-46, -42], [46, -42], [46, -34], [-46, -34], [-46, -42]])], scale=1.35, dy=52, dx=-8)
    if k == 1:
        return _all(box + [(1, [[40, -70], [56, -70], [56, -90], [66, -90]]), (1, [[-42, -40], [36, -8]]), (1, [[-14, -34], [-14, -26]]), (1, [[4, -34], [4, -22]]),
                           *[(2, _ray(44, -26, d, 10, 34)) for d in (-20, 15, 50)]], scale=1.35, dy=52, dx=-8)
    lid = [(1, [[-40, -42], [-74, -14]])]
    if k == 9:
        return box + lid + [(1, _coil(6, -42, 40, -18, 1, 14))] + _face(58, 12, 30, "asleep", -40) + [(2, [[x, y], [x + s, y], [x, y - s], [x + s, y - s]]) for x, y, s in ((50, 74, 14), (76, 98, 18))]
    if k in (4, 5):
        s = -1 if k == 4 else 1
        return box + [(1, [[-40 * s, -42], [-74 * s, -14]])] + [(1, _coil(0, -42, s * 34, 18, 2.5, 21))] + _face(s * 52, 50, 36, "grin", -s * 28)
    if k == 8:
        return box + lid + [(1, _coil(0, -42, 0, 8, 2.5, 21))] + _face(8, 62, 34, "wow", 14) + [(2, [[x, 14], [x, 26]]) for x in (-34, 40)] + [(2, _ray(8, 62, d, 42, 56)) for d in (30, 150)]
    top, turns, r = {2: (-14, 1, 40), 3: (6, 2, 37), 6: (22, 3, 34), 7: (36, 4, 30)}[k]
    return box + lid + [(1, _coil(0, -42, 0, top, turns, 24))] + _face(0, top + r + 3, r, "grin" if k < 7 else "wow")


def _three_heads(k: int = 0) -> list:
    """Three heads on springs, small, middling and large; on the second step they have changed places in the air."""
    out = [(1, [[-100, -92], [100, -92]])]
    for x, r, y in ((-74, 17, (-34, 4)[k % 2]), (-22, 25, (6, -30)[k % 2]), (54, 40, (-14, 44)[k % 2])):
        out += [(1, _coil(x, -92, x, y - r, 1.5 if y - r > -70 else 1, r * .4)), (0, _wheel(x, y, r, 8)), (2, [[x - r * .4, y - r * .2], [x, y - r * .5], [x + r * .4, y - r * .2]])]
    return out


def _car(k: int = 0) -> list:
    """A low sports car on its suspension: 0 down, 1 thrown up on two coils."""
    y = (0, 34)[k % 2]
    body = [[-98, -26 + y], [-96, 0 + y], [-54, 10 + y], [-22, 38 + y], [24, 38 + y], [54, 10 + y], [96, 2 + y], [98, -26 + y], [-98, -26 + y]]
    out = [(0, body), (1, [[-34, 12 + y], [-14, 30 + y], [18, 30 + y], [36, 12 + y], [-34, 12 + y]])]
    for x in (-58, 58):
        out += [(1, _wheel(x, -46, 20)), *([(2, _coil(x, -26, x, 8, 1.5, 11))] if k % 2 else [])]
    return out + [(2, [[-100, -70], [100, -70]])] + ([] if k % 2 else [(2, [[-100, 30], [-72, 30]]), (2, [[-94, 48], [-62, 48]])])


def _toaster(k: int = 0) -> list:
    """A toaster: 0 two slices down, 1 both of them up in the air."""
    y = (0, 62)[k % 2]
    slice_ = lambda x: [[x - 24, -2 + y], [x - 24, 26 + y], [x - 28, 38 + y], [x, 46 + y], [x + 28, 38 + y], [x + 24, 26 + y], [x + 24, -2 + y]]
    out = [(0, [[-78, -80], [-84, -10], [-70, 2], [70, 2], [84, -10], [78, -80], [-78, -80]]), (1, slice_(-32) + ([slice_(-32)[0]] if k % 2 else [])), (1, slice_(32) + ([slice_(32)[0]] if k % 2 else [])),
           (0, [[84, -40 - y * .3], [98, -40 - y * .3]])]
    return out + ([(2, _coil(x, 2, x, 52, 2, 9)) for x in (-32, 32)] if k % 2 else [(2, _coil(-40, -44, 40, -44, 3, 10))])


def _torn(k: int = 0) -> list:
    """A sheet of paper: 0 a rip starting down the middle, 1 in two."""
    rip = [[0, 84], [-12, 52], [10, 24], [-10, -8], [12, -38], [-6, -84]]
    if k % 2 == 0:
        return [(0, [[0, 84], [-62, 84], [-62, -84], [62, -84], [62, 84], [0, 84]]), (1, rip[:4])] + [(2, [[-44, y], [-22, y]]) for y in (44, 14, -46)] + [(2, [[22, y], [44, y]]) for y in (44, 14, -46)]
    left = [[-62, 84], *rip, [-62, -84], [-62, 84]]
    right = [[62, 84], *rip, [62, -84], [62, 84]]
    return _all([(0, left)], turn=14, dx=-30) + _all([(1, right)], turn=-14, dx=30) + [(2, [[-6, 92], [6, 70]]), (2, [[8, -20], [-8, -34]])]


def _bee(k: int = 0) -> list:
    """A bee: 0 at the end of one loop, 1 on its way through the next."""
    s = (1, -1)[k % 2]
    body = _all([(0, _arc(0, 0, 40, 26, 0, 360, 10)), *[(1, [[x, -h], [x, h]]) for x, h in ((-14, 24), (4, 25), (20, 21))], (0, _arc(-8, 40, 14, 24, 280, 610, 6)), (0, _arc(16, 40, 14, 24, 250, 580, 6)),
                 (1, [[-40, 0], [-54, -4]]), (0, [[38, 10], [54, 26]])], sx=s, dx=44 * s, dy=22, turn=(0, 12)[k % 2])
    trail = [(2, [[x * s, y] for x, y in ((-100, -52), (-62, -66), (-30, -60), (-10, -36), (-22, -10), (-46, -12), (-54, -36), (-34, -62), (6, -56), (34, -20))])]
    return body + trail


def _glove(k: int = 0) -> list:
    """A boxing glove in a box: 0 waiting, 1 out on the end of its spring."""
    x = (-22, 34)[k % 2]
    glove = [[x - 20, -20], [x - 22, 18], [x + 2, 36], [x + 30, 30], [x + 42, 6], [x + 34, -22], [x + 4, -30], [x - 20, -20]]
    out = [(1, _rect(24, 46, -76, 0)), (0, glove), (0, [[x - 8, 30], [x + 4, 6], [x + 24, 10]]), (2, _coil(-52, 0, x - 20, 0, (.8, 3)[k % 2], 16))]
    return out + ([(2, _ray(x + 14, 2, d, 46, 60)) for d in (-60, -30, 30, 60)] if k % 2 else [(1, [[-76, -46], [-76, -70]]), (1, [[-98, -70], [-52, -70]])])


PADS = tuple((-60 + 40 * i, 36 - 40 * j) for j in range(2) for i in range(4))


def _pads(k: int = 0) -> list:
    """A drum machine, eight pads: the ones that are down are this song's own kick, then its snare."""
    on = ((0, 3, 6), (2, 5))[k % 2]
    out = [(0, [[-92, -62], [-92, 82], [92, 82], [92, -62], [-92, -62]]), (0, [[-76, 68], [76, 68]])]
    for i, (x, y) in enumerate(PADS):
        out.append((1 if i in on else 0, _rect(14, 14, x, y)))
        if i in on:
            out.append((2, [[x - 8, y - 8], [x + 8, y + 8]]))
    return out + [(1, [[-60 + 40 * k, -42], [-20 + 40 * k, -42]])]


def _cork(k: int = 0) -> list:
    """A bottle of something fizzy: 0 two blocks of ice beside it, 1 the cork gone."""
    bottle = [[-20, -92], [-20, -6], [-8, 22], [-8, 52], [8, 52], [8, 22], [20, -6], [20, -92], [-20, -92]]
    if k % 2 == 0:
        return [(0, _all([(0, bottle)], dx=-36)[0][1]), (2, _rect(8, 7, -36, 62)), (1, [[-56, -40], [-16, -40]]),
                *[(1, s) for x, y in ((38, -66), (62, -14)) for s in ([[x - 24, y - 22], [x - 24, y + 18], [x + 14, y + 18], [x + 14, y - 22], [x - 24, y - 22]], [[x - 24, y + 18], [x - 12, y + 30], [x + 26, y + 30], [x + 14, y + 18]], [[x + 26, y + 30], [x + 26, y - 10], [x + 14, y - 22]])]]
    return _all([(0, bottle), (1, [[-20, -40], [20, -40]])], turn=-18, dx=-14) + [(2, _all([(2, _rect(8, 8))], dx=76, dy=88, turn=30)[0][1]), (1, _coil(18, 58, 60, 80, 1.5, 9)),
           *[(2, _ray(4, 50, d, 18, l)) for d, l in ((100, 48), (130, 40), (160, 48), (20, 42), (-10, 40))]]


def _subway(k: int = 0) -> list:
    """An underground carriage from the side, on springs: 0 rolling, 1 bouncing over a joint."""
    y = (0, 10)[k % 2]
    out = [(0, _all([(0, [[-96, -34], [-96, 40], [-84, 52], [84, 52], [96, 40], [96, -34], [-96, -34]])], dy=y, turn=(0, 4)[k % 2])[0][1])]
    for x in (-66, -22, 22, 66):
        out.append((1, _rect(14, 15, x, 18 + y)))
    for x in (-56, 56):
        out += [(2, _coil(x, -58, x, -34 + y, 1.5, 9)), (1, _wheel(x, -68, 11, 6))]
    return out + [(0, [[-100, -80], [100, -80]])]


def _boombox(k: int = 0) -> list:
    """A big radio: 0 its two cones in, 1 the cones thumping out on springs."""
    r = (24, 33)[k % 2]
    out = [(0, _rect(98, 48, 0, -14)), (0, [[-70, 34], [-70, 66], [70, 66], [70, 34]]), (1, _wheel(-56, -20, r, 9)), (1, _wheel(56, -20, r, 9)), (2, _wheel(-56, -20, 9, 5)), (2, _wheel(56, -20, 9, 5)),
           (2, _rect(16, 12, 0, -28)), (1, [[-20, 16], [20, 16]])]
    return out + ([(2, _ray(0, 66, d, 8, 30)) for d in (50, 90, 130)] if k % 2 else [])


def _trolley(k: int = 0) -> list:
    """A shopping trolley: 0 full, 1 everything in it in the air."""
    y = (0, 22)[k % 2]
    out = [(0, [[-98, 46], [-76, 46], [-52, -36], [58, -36], [84, 28], [-70, 28]]), (0, [[-62, 0], [72, 0]]), (0, [[-20, 28], [-14, -36]]), (0, [[34, 28], [26, -36]]), (1, _wheel(-34, -62, 12, 6)), (1, _wheel(42, -62, 12, 6))]
    return out + [(1, _all([(0, [[-20, 34], [-24, 74], [14, 74], [10, 34]])], dy=y, turn=(0, 10)[k % 2])[0][1]), (2, _arc(-4, 74 + y * 1.1, 10, 14, 180, 0, 4)), (2, _wheel(48, 48 + y * 1.3, 16, 7))] + \
        ([(1, _coil(30, -30, 42, 60, 2, 9)), (2, _wheel(-60, 72, 11, 6))] if k % 2 else [])


def _tipper(k: int = 0) -> list:
    """A tipper lorry: 0 loaded, 1 the back thrown up and the load sliding off."""
    cab = [(0, [[36, -46], [36, 34], [70, 34], [94, 0], [94, -46], [-94, -46]]), (1, [[48, 4], [48, 22], [66, 22], [80, 4], [48, 4]]), *[(1, _wheel(x, -60, 17, 7)) for x in (-60, 62)]]
    if k % 2 == 0:
        return cab + [(0, [[-94, -34], [-98, 24], [28, 24], [24, -34], [-94, -34]]), (2, [[-86, 24], [-56, 52], [-28, 42], [0, 56], [22, 24]])]
    return cab + [(0, [[p[0] - 4, p[1] + 26] for p in _all([(0, [[-60, -56], [-84, 0], [28, 48], [44, 6], [-60, -56]])], dy=8, dx=-14)[0][1]])] + [(1, _coil(-2, -44, 0, 26, 3, 9))] + \
        [(2, _rect(8, 8, x, y)) for x, y in ((-92, -32), (-98, -66), (-74, -82))]


def _armchair(k: int = 0) -> list:
    """An armchair: 0 comfortable, 1 a spring straight up through the seat."""
    out = [(0, [[-58, -20], [-58, 62], [-40, 78], [40, 78], [58, 62], [58, -20]]), (0, [[-58, 8], [-88, 12], [-92, -58], [92, -58], [88, 12], [58, 8]]), (1, [[-58, -20], [58, -20]]), (1, [[-70, -58], [-74, -82]]), (1, [[70, -58], [74, -82]])]
    if k % 2:
        return out + [(2, _coil(6, -20, 22, 64, 3.5, 16)), *[(2, _ray(24, 74, d, 8, 26)) for d in (20, 80, 140)]]
    return out + [(2, _wheel(x, y, 5, 4)) for x, y in ((-24, 50), (24, 50), (0, 24))] + [(1, [[-30, -40], [30, -40]])]


def _palm_stop(k: int = 0) -> list:
    """An open palm in an octagon: no further; on the second step it pushes back."""
    s = (.8, 1.0)[k % 2]
    ring = [[98 * math.cos(math.radians(22.5 + 45 * i)), 98 * math.sin(math.radians(22.5 + 45 * i))] for i in range(9)]
    return [(0, ring)] + _all([(1, stroke) for _, stroke in icons.ICONS["hand"].draw(0)], scale=.68 * s, dy=-4) + ([(0, [[p[0] * .84, p[1] * .84] for p in ring])] if k % 2 else [])


def _card(k: int = 0) -> list:
    """An identity card with Jack's face on it: 0 held up, 1 the face has sprung off it."""
    out = [(0, _rect(98, 62)), (1, _rect(30, 40, -56, 2)), *[(2, [[-8, y], [x, y]]) for y, x in ((30, 80), (6, 60), (-18, 74))], (1, [[-8, -42], [84, -42]])]
    if k % 2:
        return out + [(2, _coil(-56, -36, -40, 46, 2.5, 13))] + _face(-34, 74, 26, "wow", -10)
    return out + _face(-56, 8, 22)


def _ball(k: int = 0) -> list:
    """A mirror ball: 0 hung on a short spring, 1 dropped down on a long one, flashing."""
    y, turns = ((14, 1.5), (-18, 3))[k % 2]
    out = [(1, _coil(0, 98, 0, y + 58, turns, 12)), (0, _wheel(0, y, 58, 12)), (0, _arc(0, y, 24, 58, 90, 450, 8)), *[(0, [[-w, y + h], [w, y + h]]) for w, h in ((50, 28), (58, 0), (50, -28))]]
    return out + [(2, _ray(0, y, d, 68, (84, 100)[k % 2])) for d in ((-30, 30, 150, 210), (-60, -20, 20, 160, 200, 240))[k % 2]]


def _leaner(k: int = 0) -> list:
    """Somebody leaning at the far wall, one foot up: 0 still, 1 the head nodding on a spring."""
    x, y = ((-44, 66), (-14, 80))[k % 2]
    out = [(0, [[-70, 98], [-70, -92], [98, -92]]), *[(0, [[-98, h], [-70, h]]) for h in (66, 22, -22, -66)], (1, [[-50, 40], [-38, -20], [-4, -92], [10, -92]]), (1, [[-38, -20], [-2, -32], [-68, -56]]),
           (1, [[-48, 32], [-14, 14], [-42, 4]]), (2, _wheel(x, y, 19, 9))]
    return out + ([(2, _coil(-50, 40, -26, 66, 1.5, 9))] if k % 2 else []) + [(2, [[30, -92], [30, -30], [70, -30], [70, -92]]), (2, [[42, -48], [58, -48]])]


def _floor(k: int = 0) -> list:
    """A dance floor on four coils: 0 squashed under a dancer, 1 the dancer thrown up."""
    top = (-52, -20)[k % 2]
    who = _all([(1, s) for _, s in icons.ICONS["dancer"].draw((2, 3)[k % 2])], scale=.58, dy=(10, 44)[k % 2])
    return [(0, _rect(96, 6, 0, top)), (0, [[-100, -92], [100, -92]])] + [(2, _coil(x, -92, x, top - 6, (1, 2)[k % 2], 11)) for x in (-74, 0, 74)] + who


def _slinky(k: int = 0) -> list:
    """A slinky going downstairs: 0 arching over the first step, 1 over the next."""
    stairs = [(0, [[-100, 30], [-34, 30], [-34, -28], [32, -28], [32, -86], [100, -86]])]
    x0, y0 = ((-66, 30), (0, -28))[k % 2]
    out = []
    for i in range(7):                      # the coils, fanned round an arch from one step down to the next
        a = math.radians(180 - 30 * i)
        cx, cy = x0 + 33 + 33 * math.cos(a), y0 + 46 * math.sin(a) - (58 * i / 6 if i > 3 else 0) + 6
        nx, ny = math.cos(a) * 26, math.sin(a) * 26
        out.append((1 if i % 2 else 2, [[cx - nx * .5, cy - ny * .5], [cx + nx, cy + ny]]))
    arch = lambda r: [[x0 + 33 + r * math.cos(math.radians(180 - 22.5 * i)), y0 + 6 + (r + 14) * math.sin(math.radians(180 - 22.5 * i)) - (0 if i < 5 else 58 * (i - 4) / 4)] for i in range(9)]
    return stairs + [(1, arch(58)), (1, arch(18))] + out


def _straw(k: int = 0) -> list:
    """A tall cold glass and a coiled straw: 0 full, 1 nearly drained."""
    level = (34, -52)[k % 2]
    w = 36 + (level + 90) * .1
    return [(0, [[-46, 56], [-34, -92], [34, -92], [46, 56]]), (1, [[-w, level], [-w * .4, level + 7], [w * .3, level - 5], [w, level]]), (2, _coil(4, -76, 20, 62, 3.5, 15)), (2, [[36, 66], [52, 92], [78, 92]]),
            *([(1, _rect(11, 11, x, y)) for x, y in ((-18, 12), (-10, -22))] if k % 2 == 0 else [(1, _wheel(x, y, 5, 4)) for x, y in ((-16, -66), (12, -74))])]


def _till(k: int = 0) -> list:
    """A cash register: 0 shut, 1 the drawer out on its spring and the bell ringing."""
    out = [(0, [[-60, -34], [-48, 44], [48, 44], [60, -34], [-60, -34]]), (0, _rect(34, 14, 0, 62)), *[(1, [[x, y], [x + 12, y]]) for y in (24, 4, -16) for x in (-32, -6, 20)], (0, _rect(72, 16, 0, -52))]
    if k % 2:
        return out + [(2, _coil(-20, -68, -20, -88, 1, 14)), (1, [[-88, -98], [-72, -68], [72, -68], [88, -98], [-88, -98]]), *[(2, _ray(0, 80, d, 4, 22)) for d in (20, 90, 160)], (2, _wheel(56, -84, 6, 5))]
    return out + [(2, [[-14, -52], [14, -52]]), (2, [[60, -4], [82, 10], [82, 30]])]


def _speedbag(k: int = 0) -> list:
    """A speed bag under its board: 0 hanging, a glove coming, 1 knocked flat against the board."""
    bag = [(0, [[0, 0], [-14, -22], [-28, -58], [-20, -82], [0, -90], [20, -82], [28, -58], [14, -22], [0, 0]]), (1, [[-24, -44], [24, -44]])]
    out = [(1, _arc(0, 76, 92, 14, 0, 360, 10)), (2, _coil(0, 64, 0, 44, 1, 9))] + _all(bag, dy=44, turn=(0, 64)[k % 2])
    glove = [[-24, -16], [-26, 12], [-6, 26], [18, 20], [26, 0], [16, -20], [-24, -16]]
    x, y = ((-74, -30), (-22, -20))[k % 2]
    return out + _all([(2, glove), (2, [[-24, -16], [-44, -22]]), (2, [[-26, 12], [-46, 6]])], dx=x, dy=y) + ([(1, _ray(16, 14, d, 30, 52)) for d in (-100, -70, -130)] if k % 2 else [])


def _yoyo(k: int = 0) -> list:
    """A yo-yo: 0 at the bottom of its string, 1 snapped back up."""
    y = (-52, 16)[k % 2]
    return [(1, [[-34, 98], [-30, 72], [0, 62], [30, 72], [34, 98]]), (1, [[0, 62], [0, y + 34]] if k % 2 == 0 else _coil(0, 62, 0, y + 34, 1, 7)), (0, _wheel(0, y, 40, 12)), (2, _wheel(0, y, 16, 7)),
            *[(2, _arc(0, y, 54, 54, a, a + 40, 3)) for a in ((-20, 160), (20, 120, 220, 320))[k % 2]]] + ([(1, [[x, -98], [x, -50]]) for x in (-24, 0, 24)] if k % 2 else [])


def _gecko(k: int = 0) -> list:
    """A gecko flat on a wall, its tail a coil: 0 one way, 1 a step higher the other way."""
    s = (1, -1)[k % 2]
    y = (-8, 8)[k % 2]
    out = [(0, [[0, 92 + y], [-16, 76 + y], [-10, 58 + y], [-18, 26 + y], [-8, -14 + y], [8, -14 + y], [18, 26 + y], [10, 58 + y], [16, 76 + y], [0, 92 + y]]), (2, _coil(0, -14 + y, 26 * s, -84 + y, 2.5, 10))]
    for side, (dy, up) in ((-1, (44, 1)), (1, (44, -1)), (-1, (6, -1)), (1, (6, 1))):
        lift = up * s * 16
        x1, y1 = side * 56, dy + y + lift
        out.append((0, [[side * 15, dy + y], [side * 38, dy + y - 4], [x1, y1]]))
        out.append((1, [[x1 - 8, y1 + 9], [x1, y1], [x1 + side * 11, y1 + 2]]))
    return out + [(1, [[-7, 78 + y], [-7, 72 + y]]), (1, [[7, 78 + y], [7, 72 + y]])]


def _door(k: int = 0) -> list:
    """A back door: 0 a crack of light, 1 Jack's head round it, on its spring."""
    frame = [(0, [[-60, -92], [-60, 92], [40, 92], [40, -92]]), (0, [[-98, -92], [98, -92]])]
    if k % 2 == 0:
        return frame + [(1, [[-60, 92], [22, 76], [22, -98], [-60, -92]]), (1, _wheel(10, -6, 5, 4)), (2, [[30, 88], [30, -90]]), *[(2, [[50, y], [50 + l, y + d]]) for y, l, d in ((40, 34, 14), (0, 44, 0), (-40, 34, -14))]]
    return frame + [(1, [[-60, 92], [-18, 66], [-18, -110 + 12], [-60, -92]]), (1, _wheel(-28, -10, 5, 4)), (2, _coil(-12, -20, 44, 20, 2.5, 13))] + _face(66, 36, 28, "wow", -12)


def _jug(k: int = 0) -> list:
    """A jug and a paper cup: 0 pouring, 1 over the brim."""
    jug = _all([(0, [[-26, -40], [-34, 30], [-44, 44], [24, 38], [28, -40], [-26, -40]]), (0, [[26, 26], [52, 20], [48, -20], [28, -26]]), (1, [[-30, 8], [27, 8]])], turn=52, dx=38, dy=50)
    cup = [(0, [[-76, -16], [-66, -92], [-14, -92], [-4, -16]])]
    pour = [(1, [[-10, 58], [-34, 40], [-40, 0], [-40, -30 if k % 2 else -76]])]
    if k % 2:
        return jug + cup + pour + [(1, [[-92, -40], [-80, -8], [-62, -2], [-40, -8], [-18, -2], [0, -8], [12, -40]]), (2, _wheel(-90, -64, 6, 5)), (2, _wheel(12, -62, 6, 5))]
    return jug + cup + pour + [(1, [[-70, -60], [-56, -54], [-24, -64], [-10, -56]])]


def _row(k: int = 0) -> list:
    """The front row: three heads on springs behind the rail, bobbing in turn."""
    out = [(0, [[-100, -34], [100, -34]]), *[(0, [[x, -34], [x, -92]]) for x in (-80, 80)]]
    for i, x in enumerate((-64, 0, 64)):
        y = 42 if (i + k) % 2 else 10
        out += [(2, _coil(x, -34, x, y - 24, 1.4 if y > 20 else .6, 9)), (1, _wheel(x, y, 24, 7)), (1, [[x - 14, y + 4], [x + 14, y + 4]]), (2, [[x - 8, y - 10], [x, y - 14], [x + 8, y - 10]])]
    return out


def _phone(k: int = 0) -> list:
    """An old telephone and its coiled cord: 0 ringing, 1 the receiver off."""
    base = [(0, [[-60, -84], [-52, -30], [-30, -10], [30, -10], [52, -30], [60, -84], [-60, -84]]), (1, _wheel(0, -50, 22, 9)), (1, _wheel(0, -50, 7, 5))]
    ear = [(0, [[-66, -14], [-72, 12], [-44, 30], [44, 30], [72, 12], [66, -14], [42, -10], [36, 6], [-36, 6], [-42, -10], [-66, -14]])]
    if k % 2:
        return base + _all(ear, dy=52, dx=8, turn=24) + [(2, _coil(60, -70, 84, 44, 5, 10))]
    return base + _all(ear, dy=14) + [(2, _coil(-60, -76, -94, -10, 2.5, 8))] + [(2, _arc(0, 20, r, r, a, a + 40, 3)) for r, a in ((62, 40), (62, 100), (82, 40), (82, 100))]


def _bell(k: int = 0) -> list:
    """The bell at a ringside: 0 the hammer back, 1 struck."""
    out = [(0, _arc(-10, 10, 62, 62, 90, 450, 14)), (0, _wheel(-10, 10, 12, 6)), (1, _rect(84, 10, 0, -84)), (1, [[-10, -52], [-10, -74]]), (1, [[74, -74], [74, -20]])]
    if k % 2:
        return out + [(2, [[74, -20], [58, 10]]), (2, _wheel(54, 18, 9, 5)), *[(2, _ray(-10, 10, d, 72, 94)) for d in (20, 50, 80, 110, 140, 170)]]
    return out + [(2, _coil(74, -20, 92, 24, 2, 8)), (2, _wheel(94, 34, 9, 5))]


def _weight(k: int = 0) -> list:
    """A weight on Jack: 0 it holds him down, 1 it does not."""
    kettle = lambda y: [(0, [[-40, y - 26], [-32, y + 22], [32, y + 22], [40, y - 26], [-40, y - 26]]), (0, _arc(0, y + 24, 20, 20, 180, 0, 5))]
    ground = [(1, [[-98, -92], [98, -92]])]
    if k % 2:
        return ground + [(2, _coil(0, -92, 0, -20, 3.5, 20))] + _face(0, 8, 27, "grin") + _all(kettle(0), dx=30, dy=70, turn=-34, scale=.62) + [(2, [[x, 40], [x - 6, 62]]) for x in (-48, -28)]
    return ground + [(2, _coil(0, -92, 0, -66, 2.5, 34)), (1, _arc(0, -44, 46, 21, 90, 450, 10)), (1, [[-22, -40], [-10, -46]]), (1, [[22, -40], [10, -46]])] + _all(kettle(0), dy=6, scale=1.05)


def _pogo(k: int = 0) -> list:
    """Somebody on a pogo stick: 0 the spring squashed, 1 up in the air."""
    y = (0, 34)[k % 2]
    spring = _coil(0, -92, 0, -46, 3, 12) if k % 2 == 0 else _coil(0, -72, 0, -14, 3, 12)
    foot = (-46, -14)[k % 2]
    return [(2, spring), (0, [[0, foot], [0, 40 + y]]), (0, [[-26, 40 + y], [26, 40 + y]]), (0, [[-20, foot], [20, foot]]), (1, _wheel(-12, 74 + y * .7 - (6 if k % 2 else 0), 16, 8)),
            (1, [[-14, 54 + y * .8], [-24, 6 + y], [6, -16 + y if k % 2 == 0 else foot + 34], [-10, foot]]), (1, [[-14, 46 + y * .8], [4, 28 + y], [20, 40 + y]]), (0, [[-90, -98 + 4], [90, -98 + 4]])] + \
        ([(2, [[s * 30, -86], [s * 54, -70]]) for s in (-1, 1)] if k % 2 else [])


def _alarm(k: int = 0) -> list:
    """An alarm clock on two springs: 0 waiting, 1 jumping, both bells going."""
    y, tip = ((-6, 0), (22, 12))[k % 2]
    clock = _all([(0, _wheel(0, 0, 52, 12)), (1, [[0, 32], [0, 0], [(24, -20)[k % 2], (10, 14)[k % 2]]]), (0, _arc(-38, 52, 20, 16, 30, 210, 4)), (0, _arc(38, 52, 20, 16, -30, 150, 4)), (1, [[0, 54], [0, 72]])], dy=y, turn=tip)
    legs = [(2, _coil(s * 34, -92, s * 30, y - 42, (1.2, 2.5)[k % 2], 10)) for s in (-1, 1)]
    return clock + legs + ([(2, _ray(0, 40, d, 62, 80)) for d in (20, 45, 135, 160)] if k % 2 else [])


def _skipper(k: int = 0) -> list:
    """Somebody skipping: 0 the rope overhead, 1 underfoot."""
    y = (-6, 14)[k % 2]
    body = [(0, _wheel(0, 58 + y, 15, 8)), (0, [[0, 42 + y], [0, -10 + y]]), (0, [[-16, -52 + y], [-14, -30 + y], [0, -10 + y], [14, -30 + y], [16, -52 + y] if k % 2 == 0 else [30, -46 + y]]), (0, [[-46, 0 + y], [-24, 16 + y], [0, 34 + y], [24, 16 + y], [46, 0 + y]])]
    rope = _arc(0, 0 + y, 78, 94 - y, 200, -20, 10) if k % 2 == 0 else _arc(0, 0 + y, 78, 84, 170, 370, 10)
    return body + [(2, [[-46, y], *rope, [46, y]]), (1, [[-60, -92], [60, -92]])]


def _mic(k: int = 0) -> list:
    """A studio microphone in its cradle of springs, a curtain either side: 0 waiting, 1 shaken by the voice."""
    dx = (0, 8)[k % 2]
    out = [(0, [[-22 + dx, -30], [-22 + dx, 40], [-10 + dx, 58], [10 + dx, 58], [22 + dx, 40], [22 + dx, -30], [-22 + dx, -30]]), (0, [[-22 + dx, 8], [22 + dx, 8]]), (1, _arc(0, 12, 52, 56, 35, -215, 10)), (1, [[0, -44], [0, -92]]), (1, [[-28, -92], [28, -92]])]
    out += [(2, _coil(s * 22 + dx, 14, s * 52, 14, 1.5, 9)) for s in (-1, 1)]
    return out + ([(2, _arc(0, 14, r, r, a, a + 44, 3)) for r in (72, 92) for a in (-22, 158)] if k % 2 else [(0, [[s * 96, 92], [s * 72, 40], [s * 88, -20], [s * 80, -92]]) for s in (-1, 1)])


def _pinball(k: int = 0) -> list:
    """A pinball table: 0 the plunger back, 1 the ball among the bumpers and the flippers up."""
    out = [(0, [[-70, -96], [-70, 60], [-40, 92], [50, 92], [84, 60], [84, -96]]), (0, [[58, -96], [58, 40]])]
    lift = (-14, 16)[k % 2]
    out += [(1, [[-60, -56], [-16, -72 + lift]]), (1, [[50, -56], [6, -72 + lift]]), *[(2, _wheel(x, y, r + 3 * (k % 2), 7)) for x, y, r in ((-34, 34, 14), (22, 48, 14), (-6, 0, 14))]]
    if k % 2:
        return out + [(1, _wheel(28, 6, 8, 6)), (2, _coil(71, -92, 71, -10, 2, 8)), *[(1, _ray(-6, 0, d, 22, 34)) for d in (-60, 200, 250)]]
    return out + [(1, _wheel(71, -38, 8, 6)), (2, _coil(71, -92, 71, -50, 3, 8))]


def _tin(k: int = 0) -> list:
    """A tin marked nuts, as it might be: 0 the lid on, 1 paper snakes out of it."""
    tin = [(0, [[-34, -92], [-34, -20], [34, -20], [34, -92], [-34, -92]]), (1, [[-34, -40], [34, -40]]), (2, _wheel(0, -64, 10, 5))]
    if k % 2 == 0:
        return _all(tin + [(1, _rect(38, 7, 0, -12)), *[(2, _ray(s * 40, -10, 90 - s * d, 12, 30)) for s in (-1, 1) for d in (30, 70)]], scale=1.4, dy=70)
    out = list(tin)
    for x, y in ((-70, 44), (4, 86), (76, 36)):
        out += [(1 if x == 4 else 2, _coil(x * .15, -20, x * .9, y - 12, 2, 12)), (0, _wheel(x, y, 11, 6))]
    return out + [(1, _all([(1, [[-34, 0], [34, 0]])], dx=74, dy=88, turn=36)[0][1])]


def _vanity(k: int = 0) -> list:
    """A hand mirror: 0 a glint, 1 Jack in it, pleased with himself."""
    out = [(0, _arc(0, 26, 52, 64, 90, 450, 14)), (1, _arc(0, 26, 42, 53, 90, 450, 12)), (0, [[-8, -38], [-10, -92], [10, -92], [8, -38]])]
    return out + (_face(0, 24, 29) if k % 2 else [(2, [[-20, 12], [8, 56]]), (2, [[-4, 2], [22, 42]]), *[(2, _ray(64, 82, d, 6, 24)) for d in (0, 90, 180, 270)]])


def _curls(k: int = 0) -> list:
    """A head of hair: 0 combed straight, 1 every lock sprung into a coil."""
    out = [(0, _arc(0, 10, 38, 44, 90, 450, 10)), (1, [[-14, 14], [-14, 4]]), (1, [[14, 14], [14, 4]]), (1, _arc(0, -8, 14, 10, 200, 340, 4))]
    if k % 2:
        locks = ((-36, 30, -92, 58), (-38, -4, -92, -34), (-16, 50, -40, 98), (16, 50, 40, 98), (36, 30, 92, 58), (38, -4, 92, -34))
        return out + [(2 if i % 2 else 1, _coil(a, b, c, d, 1.5, 12)) for i, (a, b, c, d) in enumerate(locks)]
    return out + [(0, _arc(0, 24, 48, 48, 0, 180, 7)), *[(2, [[s * x, 30], [s * (x + 6), -30], [s * (x + 4), -84]]) for s in (-1, 1) for x in (44, 56, 68)]]


def _dryer(k: int = 0) -> list:
    """A hair dryer on a coiled flex: 0 blowing, 1 unplugged, the plug swinging."""
    gun = [(0, [[-40, 60], [-52, 34], [-40, 8], [34, 18], [34, 50], [-40, 60]]), (0, [[-34, 10], [-22, -44], [0, -44], [-6, 12]]), (1, _wheel(-26, 34, 12, 7))]
    if k % 2:
        return gun + [(2, _coil(-12, -44, 40, -62, 3, 11)), (1, [[44, -76], [44, -48], [64, -48], [64, -76], [44, -76]]), (1, [[64, -54], [80, -54]]), (1, [[64, -70], [80, -70]])]
    return gun + [(2, _coil(-12, -44, -60, -92, 3, 11)), *[(1, [[46, y], [62, y + 6], [78, y - 4], [96, y + 2]]) for y in (52, 34, 16)]]


def _glider(k: int = 0) -> list:
    """Banknotes: 0 three of them fluttering, 1 one folded into a glider and gone."""
    if k % 2:
        return [(0, [[-84, 20], [96, 58], [-30, -34], [-34, 0], [96, 58]]), (0, [[-84, 20], [-34, 0]]), (1, [[-34, 0], [-14, -20]]), (2, _coil(-98, -72, -44, -28, 2, 10)), (2, [[-6, -52], [18, -34]]), (2, [[20, -62], [44, -40]])]
    out = []
    for x, y, t in ((-42, 50, 18), (40, 24, -14), (-22, -46, -24)):
        out += _all([(0, [[-44, -22], [-16, -16], [16, -26], [44, -20], [44, 22], [16, 16], [-16, 26], [-44, 20], [-44, -22]]), (1, _wheel(0, 0, 10, 6))], dx=x, dy=y, turn=t)
    return out + [(2, [[70, -40], [82, -64], [70, -84]]), (2, [[-92, 6], [-84, -16]])]


def _piggy(k: int = 0) -> list:
    """A piggy bank: 0 a coin over the slot, 1 the coin bounced off again."""
    out = [(0, _arc(-4, -8, 66, 46, 150, 510, 14)), (0, [[62, 4], [82, 8], [82, -20], [60, -22]]), (0, [[20, 34], [34, 58], [46, 24]]), (1, [[-18, 38], [8, 38]]), (1, _wheel(38, 6, 4, 4)),
           *[(0, [[x, y], [x, -80], [x + 18, -80], [x + 18, y]]) for x, y in ((-44, -44), (22, -46))], (2, _coil(-70, 0, -98, 14, 1.5, 8))]
    return out + ([(1, _wheel(66, 78, 15, 7)), (2, _arc(26, 44, 34, 44, 170, 60, 5))] if k % 2 else [(1, _wheel(-5, 74, 15, 7)), (2, [[-26, 60], [-26, 48]]), (2, [[16, 60], [16, 48]])])


def _nodders(k: int = 0) -> list:
    """Two nodding heads on their shoulders, one each way; they swap."""
    out = [(0, [[-100, -92], [100, -92]])]
    for i, x in enumerate((-50, 50)):
        t = (14, -14)[(i + k) % 2]
        out += [(0, [[x - 34, -92], [x, -50], [x + 34, -92]]), (2, _coil(x, -50, x - t * .6, -6, 1.6, 12))] + _face(x - t, 28, 32, "grin", t)
    return out


MINE = {"jack_spring": (_jack, 10, {8: 160}, "Jack in his box, his spring longer and longer, and at last asleep", 4, {"face", "playful", "story"}),
        "three_bobbers": (_three_heads, 2, {11: 150}, "three heads on springs, small to large", 3, {"playful"}),
        "coilover_car": (_car, 2, {11: 150}, "a low car thrown up on its suspension", 3, {"travel"}),
        "toaster_pop": (_toaster, 2, {11: 150}, "a toaster, the toast flying up", 3, {"food", "playful"}),
        "torn_page": (_torn, 2, {11: 160}, "a page torn in two", 3, {"story"}),
        "loop_bee": (_bee, 2, {11: 180}, "a bee flying loops", 3, {"animal", "playful"}),
        "box_glove": (_glove, 2, {11: 170}, "a boxing glove on a spring", 5, {"sport", "playful"}),
        "drum_pads": (_pads, 2, {8: 165}, "a drum machine, pads down", 4, {"music"}),
        "cork_flight": (_cork, 2, {11: 150}, "ice, then a cork flying off a bottle", 4, {"party"}),
        "sprung_carriage": (_subway, 2, {11: 150}, "an underground carriage bouncing on springs", 3, {"travel"}),
        "coil_boombox": (_boombox, 2, {8: 165}, "a big radio, its cones thumping", 4, {"music"}),
        "trolley_leap": (_trolley, 2, {11: 160}, "a shopping trolley, the shopping in the air", 3, {"playful"}),
        "tipper_lorry": (_tipper, 2, {11: 150}, "a tipper lorry letting go of its load", 3, {"travel"}),
        "sprung_armchair": (_armchair, 2, {11: 140}, "an armchair, a spring through the seat", 2, {"playful"}),
        "octagon_palm": (_palm_stop, 2, {11: 150}, "an open palm in an octagon", 3, {"story"}),
        "jack_pass": (_card, 2, {8: 165}, "an identity card whose face springs off it", 3, {"face", "playful"}),
        "spring_mirrorball": (_ball, 2, {8: 170}, "a mirror ball on a spring", 4, {"party", "dance"}),
        "wall_leaner": (_leaner, 2, {11: 150}, "somebody leaning at the far wall", 2, {"party", "people"}),
        "sprung_floor": (_floor, 2, {11: 160}, "a dance floor on coils", 4, {"dance", "party"}),
        "stair_slinky": (_slinky, 2, {11: 150}, "a slinky going downstairs", 3, {"playful"}),
        "coiled_straw": (_straw, 2, {8: 160}, "a tall glass and a coiled straw", 2, {"food"}),
        "spring_till": (_till, 2, {11: 150}, "a cash register, the drawer springing out", 3, {"story"}),
        "speed_bag": (_speedbag, 2, {11: 190}, "a speed bag knocked against its board", 5, {"sport"}),
        "snap_yoyo": (_yoyo, 2, {8: 175}, "a yo-yo snapping back up", 3, {"playful"}),
        "coil_gecko": (_gecko, 2, {11: 160}, "a gecko going up a wall", 3, {"animal"}),
        "back_door": (_door, 2, {11: 130}, "a door ajar, and a head round it", 3, {"story"}),
        "jug_pour": (_jug, 2, {11: 150}, "a jug filling a cup too far", 2, {"food"}),
        "front_rail": (_row, 2, {11: 160}, "the front row bobbing behind its rail", 4, {"people", "party"}),
        "cord_phone": (_phone, 2, {11: 190}, "an old telephone and its coiled cord", 3, {"story"}),
        "ringside_bell": (_bell, 2, {11: 170}, "a ringside bell, struck", 4, {"sport"}),
        "lifted_weight": (_weight, 2, {11: 150}, "a weight that will not stay down", 4, {"sport", "playful"}),
        "pogo_rider": (_pogo, 2, {8: 165}, "somebody on a pogo stick", 4, {"people", "playful"}),
        "leaping_alarm": (_alarm, 2, {11: 200}, "an alarm clock jumping on springs", 4, {"time"}),
        "rope_skipper": (_skipper, 2, {8: 175}, "somebody skipping", 4, {"sport", "people"}),
        "cradle_mic": (_mic, 2, {11: 160}, "a microphone in a cradle of springs", 3, {"music"}),
        "pinball_table": (_pinball, 2, {11: 170}, "a pinball table, plunger and flippers", 5, {"playful"}),
        "snake_tin": (_tin, 2, {11: 180}, "a joke tin of paper snakes", 4, {"playful"}),
        "jack_mirror": (_vanity, 2, {8: 160}, "a hand mirror, a face in it", 2, {"fashion", "face"}),
        "sprung_curls": (_curls, 2, {11: 150}, "straight hair springing into curls", 3, {"fashion", "face"}),
        "flex_dryer": (_dryer, 2, {11: 160}, "a hair dryer, then its plug out", 3, {"fashion"}),
        "note_glider": (_glider, 2, {11: 160}, "banknotes, one folded into a glider", 3, {"story"}),
        "bounced_coin": (_piggy, 2, {8: 160}, "a piggy bank and a coin that bounces off", 2, {"animal", "playful"}),
        "nodding_pair": (_nodders, 2, {11: 160}, "two heads nodding on their springs", 4, {"face", "playful"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural capitals, each letter free to jump; and the twelve ways the title is printed -----------------------------------------

def row(text: str, colors: tuple, width: float, height: float, budget: int, y: float = 0, x: float = 0, lift=lambda i, u: 0, tall=lambda i, u: 1, tilt=lambda i, u: 0) -> list[list[int]]:
    """A word 2 x width across. Letter i, which stands at u (-1 at the left end to 1 at the right), is raised by lift(i, u), stretched upwards from its
    foot by tall(i, u) and tipped by tilt(i, u) degrees. Every letter is drawn a little narrow in its place: a tall P and R would touch."""
    glyphs = [g for g in m.glyph_strokes(text, "Futural", 100, 0, 10 ** 6)]
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    foot = min(p[1] for g in glyphs for s in g for p in s)
    rise = height / (max(p[1] for g in glyphs for s in g for p in s) - foot)
    out, i = [], 0
    for g in glyphs:
        if not g:
            continue
        own = [p[0] for s in g for p in s]
        cx = ((max(own) + min(own)) / 2 - mid) * k
        u, a = cx / width, math.radians(tilt(i, cx / width))
        placed = []
        for s in g:
            stroke = []
            for px, py in s:
                dx, dy = ((px - mid) * k - cx) * .86, (py - foot) * rise * tall(i, u)
                stroke.append([x + cx + dx * math.cos(a) - dy * math.sin(a), y - height / 2 + lift(i, u) + dx * math.sin(a) + dy * math.cos(a)])
            placed.append(stroke)
        out += art.to_points(placed, art.COLORS[colors[i % len(colors)]], steps=2)
        i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def zigzag(x0: float, y0: float, x1: float, y1: float, w: float, n: int) -> list:
    """A spring in as few points as it can be had: n straight throws of half-width w, from one end to the other."""
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return [[x0 + ux * d * i / n - uy * w * (1 if i % 2 else -1), y0 + uy * d * i / n + ux * w * (1 if i % 2 else -1)] for i in range(n + 1)]


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 12
    if k == 0:          # one half on the other, a spring between them
        spring = _lines([zigzag(-300, 0, 300, 0, 24, 12)], "yellow")
        rest = room - len(spring)
        return row("HEAD", ("white",), 200, 170, rest * 4 // 10, 160) + spring + row("SPRUNG", ("red",), 300, 170, rest * 6 // 10, -160), {11: 115}, "in two halves, a spring between them"
    if k == 1:          # every other letter in the air, on a coil of its own
        up = [-226, -92, 34, 164, 292]
        return row(WORD, ("white", "yellow"), 322, 200, room - 25, 80, lift=lambda i, u: 40 if i % 2 else -40) + _lines([zigzag(a, -250, a, -75, 26, 4) for a in up], "red"), {11: 110}, "every other letter thrown up on a coil"
    if k == 2:          # squashed
        push = [[[s * 200, t * 330], [s * 200, t * 130]] for s in (-1, 1) for t in (-1, 1)]
        return row(WORD, ("yellow",), 325, 90, room - 12) + _lines([[[-332, 100], [332, 100]], [[-332, -100], [332, -100]]], "red") + _lines(push, "white"), {11: 120}, "squashed flat between two plates"
    if k == 3:          # and let go
        return row(WORD, ("red", "white"), 322, 360, room - 4) + _lines([[[-332, 245], [332, 245]], [[-332, -245], [332, -245]]], "yellow"), {11: 125}, "stretched from floor to ceiling"
    if k == 4:          # going downstairs
        stairs = [[-335, 60]]
        for i in range(5):
            stairs += [[-205 + 134 * i, 60 - 85 * i], [-205 + 134 * i, -25 - 85 * i]][:2 if i < 4 else 1]
        return row(WORD, ("yellow", "yellow", "white", "white"), 322, 170, room - len(stairs) - 1, 150, lift=lambda i, u: -85 * (i // 2)) + _lines([stairs], "red"), {11: 115}, "going downstairs two letters at a time"
    if k == 5:          # thrown across the room
        track = [[-320 + 80 * i, -290 + 190 * (1 - ((i - 4) / 4) ** 2)] for i in range(9)]
        return row(WORD, ("red", "yellow"), 312, 150, room - 10, -60, lift=lambda i, u: 200 * (1 - u * u), tilt=lambda i, u: -24 * u) + _lines([track], "white"), {11: 110}, "thrown over in an arc"
    if k == 6:          # one half shot off the other
        spring = _lines([zigzag(0, -70, 0, 130, 60, 7)], "blue")
        rest = room - len(spring)
        return row("HEAD", ("white",), 170, 140, rest * 4 // 10, 225, tilt=lambda i, u: 0) + spring + row("SPRUNG", ("white",), 310, 190, rest * 6 // 10, -190), {11: 125}, "one half shot up off the other"
    if k == 7:          # in the haze, growing
        return row(WORD, ("white",), 325, 130, room - 2, -100, tall=lambda i, u: 1 + .2 * i), {11: 110}, "growing as it goes, alone in the haze"
    if k == 8:          # a bulge going through it
        return row(WORD, ("blue", "white"), 325, 150, room - 4, -60, tall=lambda i, u: 1 + 1.1 * math.cos(u * math.pi / 2), lift=lambda i, u: -70 * math.cos(u * math.pi / 2)) + \
            _lines([[[-332, -240], [332, -240]]], "white"), {11: 120}, "swelling in the middle"
    if k == 9:          # the peak: every colour
        rays = [(_ray(0, 0, s * d, 255, 335), c) for d, c in ((50, "red"), (77, "yellow"), (103, "green"), (130, "cyan")) for s in (-1, 1)]
        return row(WORD, SIX, 328, 250, room - 24) + [p for r, c in rays for p in _lines([r], c)], {11: 125}, "in every colour, rays above and below"
    if k == 10:         # the peak again, on a wave of coils
        return row(WORD, SIX, 325, 210, room - 14, 40, lift=lambda i, u: 70 * math.sin(i * math.pi / 2.25)) + _lines([zigzag(-325, -245, 325, -245, 40, 12)], "white"), {11: 130}, "in every colour, riding on one long spring"
    lid = [_rect(330, 95, 0, -60), [[-330, 45], [-120, 190]]]                     # the last: painted on the front of the box
    return row(WORD, ("white",), 290, 110, room - 17, -60) + _lines(lid, "red") + _lines([zigzag(60, 45, 60, 200, 34, 6)], "yellow"), {11: 110}, "painted on the front of Jack's box"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .75, 1.5, 2.5, 3.5)                # beats of the bar (3.5 is the hat)
SNARES = (1, 3)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, beat: float, beats: float) -> list[Scene]:
    """The drum part from a beat of the bar on: `kick(i)` on every kick, `snare(i)` on every snare."""
    hits = [(h + 4 * r - beat, h) for r in range(3) for h in sorted((*KICKS, *SNARES)) if -.05 < h + 4 * r - beat < beats - .05]
    if hits[0][0] > .05:
        hits = [(0, KICKS[0]), *hits]
    return struck(tuple(at for at, _ in hits), [(snare if h in SNARES else kick)(i) for i, (_, h) in enumerate(hits)], beats)


def coil_end_on(a, b, k):
    """A spring seen end on, squashed and let go: the snare is a star."""
    return (lambda i: m.spec(m.SPIRAL, "arcs", color=a, size=(0, 120, 40, 150)[(i + k) % 4], rotate=(248, 200)[i % 2], hmove=(0, 226)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=246, zoom=200)


def mattress(a, b, k):
    """A mattress: rows of light pushed down and springing back."""
    return (lambda i: m.spec((m.BARS, m.RAILS, m.BARS)[(i + k) % 3], color=a, rotate=(32, 64, 32)[(i + k) % 3], vmove=(246, 230)[i % 2], size=(0, 90)[i % 2])), lambda i: m.spec(m.ZIGZAG, color=b, hmove=246, rotate=64)


def pogo(a, b, k):
    """A pogo stick: a zigzag on its end, hopping; the snare is the floor and the ceiling."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS)[(i + k) % 2], color=a, rotate=32, vmove=(248, 236)[i % 2], size=(0, 70, 30)[i % 3], hmove=(0, 215)[i % 2])), lambda i: m.spec(m.RAILS, color=b, rotate=64, vmove=246)


def ropes(a, b, k):
    """Leaning back on the ropes of a boxing ring and coming off them."""
    return (lambda i: m.spec(m.BARS, color=(a, b)[i % 2], rotate=(32, 24, 32, 40)[(i + k) % 4], wave=(200, 0)[i % 2], vmove=(236, 246)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=248, zoom=205)


def left_right(a, b, k):
    """A speed bag: left, right, left, and a flash off the board."""
    return (lambda i: m.spec((m.TRIANGLE, m.HOURGLASS, m.STAR4)[(i + k) % 3], color=a, rotate=(44, 20)[i % 2], hmove=(248, 238)[i % 2], size=(0, 24)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248, zoom=200)


def bumpers(a, b, k):
    """Pinball bumpers, a new one lit on every kick."""
    return (lambda i: m.spec(*((m.RING, "arcs"), (m.OCTAGON, "lines"), (m.DASH_RING, "arcs"), (m.DIAMOND, "lines"))[(i + k) % 4], color=(a, b)[i % 2], size=(40, 0, 110, 20)[i % 4], hmove=(242, 0)[i % 2], vmove=(0, 242)[i % 2],
                             rotate=230)), lambda i: m.spec(m.STAR8, color=b, rotate=250, zoom=210)


def crank(a, b, k):
    """The handle going round, a notch a kick."""
    return (lambda i: m.spec((m.CROSS, m.X, m.SIDES)[(i // 2 + k) % 3], color=a, rotate=(64 - 11 * i) % 65, hmove=(232, 0)[i % 2], zoom=205)), lambda i: m.spec(m.BLADES, color=b, rotate=248)


def chrome(a, b, k):
    """Polished steel turning in the light."""
    return (lambda i: m.spec((m.IRIS, m.SWIRL, m.SAW_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(250, 170)[i % 2], hmove=(0, 224)[i % 2], zoom=(200, 0)[i % 2])), lambda i: m.spec(m.STAR4, color=b, rotate=246, zoom=210)


def ricochet(a, b, k):
    """Something loose, off every wall."""
    return (lambda i: m.spec((m.HOURGLASS, m.SIDES, m.FAN5)[(i + k) % 3], color=(a, b)[i % 2], hmove=(250, 240)[i % 2], vmove=(0, 236)[i % 2], rotate=(64, 40, 16, 52)[i % 4])), lambda i: m.spec(m.SHARDS, color=b, rotate=248, zoom=200)


def boing(a, b, k):
    """Rings let go one after another, wobbling."""
    return (lambda i: m.spec((m.WAVY_RING, m.RING, m.FOUR_RINGS)[(i + k) % 3], "arcs", color=a, size=(170, 90, 20, 0)[i % 4], vmove=(244, 226)[i % 2], wave=(190, 0)[i % 2], rotate=222)), lambda i: m.spec(m.WEDGES, color=b, rotate=246, zoom=205)


def flippers(a, b, k):
    """Two flippers, up on the kick and down again."""
    return (lambda i: m.spec((m.FAN5, m.TREFOIL, m.HOURGLASS)[(i + k) % 3], color=a, rotate=(52, 12)[i % 2], vmove=(240, 0)[i % 2], hmove=(0, 236)[i % 2], zoom=190)), lambda i: m.spec(m.STAR7, color=b, rotate=250, zoom=205)


def headspin(a, b, k):
    """Round and round, a new blade a kick."""
    return (lambda i: m.spec((m.TREFOIL, m.WEDGES, m.BLADES, m.SHARDS)[(i + k) % 4], color=(a, b)[i % 4 == 3], rotate=(250, 176)[i % 2], hmove=(0, 218)[i % 2], zoom=190)), lambda i: m.spec(m.PETALS, "arcs", color=b, rotate=244)


LISTS = {f.__name__: f for f in (coil_end_on, mattress, pogo, ropes, left_right, bumpers, crank, chrome, ricochet, boing, flippers, headspin)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a hook never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 280, 335)
    if frame == "floor":
        return points + m.sheets((-325, 325), color)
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, motion_: dict | None = None, frame: str = "", word: bool = False, size: float = 300, line: bool = True):
        """A picture in the bar its line is in; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        i = _line.get(int(n)) if line else None
        said = self.said(i) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.66, 0, 118, **how)
            low = row(said, (colors[2 % len(colors)],), min(280, 62 * len(said)), 150, max(12, self.room(bar(n, beat)) - len(top)), -210)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, i, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), motion_, i, f"icon:{name}")

    def jack(self, n: float, beat: float, k: int, colors: tuple, what: str, motion_: dict | None = None, frame: str = ""):
        """The lead."""
        self.icon(n, beat, "jack_spring", k, colors, f"Jack: {what}", motion_, frame, size=325)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list, {at - seconds - last.at - GAP:.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None):
        """One of LISTS, on the drums."""
        scenes = groove(*LISTS[name](a, b, k), beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}, _line.get(int(n)), f"haze:{name}")

    def air(self, n: float, beat: float, name: str, strokes: list, colors: tuple, motion_: dict, what: str):
        """Long beams of this song's own, for the air."""
        points = [p for i, s in enumerate(strokes) for p in _lines([s], colors[i % len(colors)])]
        self.pic(n, beat, f"Haze: {what}", points, motion_, _line.get(int(n)), f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, k: int, beat: float = SUNG):
        """The title, whole as its last syllable is sung, printed another way."""
        points, motion_, how = the_title(k, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, _line.get(int(n)), f"title:{k}", WORD)

    def squash(self, n: float, beat: float, beats: float, a: int, b: int, what: str = "PUSHED DOWN: rows of light squeezed flatter and flatter"):
        """The lid going down: an accelerating strobe whose looks get smaller, ending dark."""
        self.play(n, beat, G.riser(lambda i: m.spec((m.BARS, m.RAILS, m.ZIGZAG)[i % 3], color=(a, b)[i % 2], rotate=(32, 64, 64)[i % 3], size=min(170, 34 * i), vmove=236), beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kicks and the snare."""
        if self.rainbow:
            specs = [(g, p, {**ch, "color": m.RAINBOW[(2 * i) % 7]}) for i, (g, p, ch) in enumerate(specs)]
        scenes = struck((0, .375, .75, 1, 1.25, 1.5)[:len(specs)], specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, Y, B = m.WHITE, m.RED, m.GOLD, m.BLUE


def _lid(a: int, b: int, c: int, k: int = 0) -> list[tuple]:
    """The lid flying up: a coil let go, then everything that was under it."""
    return [m.spec(m.SPIRAL, "arcs", color=a, size=60, rotate=246), m.spec(m.STAR12, color=b, rotate=248, zoom=205), m.spec((m.WEDGES, m.FAN5, m.SHARDS)[k % 3], color=a, rotate=216, vmove=240),
            m.spec(m.STAR8, color=c, rotate=250), m.spec((m.SUN, m.SAW_RING, m.PETALS)[k % 3], "arcs", color=b, rotate=236, zoom=205), m.spec((m.STAR12, m.WEDGES, m.STAR7)[k % 3], color=a, rotate=250, hmove=232)]


def _wound_up(s: Score) -> None:
    """Bars 0-15: verse 1. Something with a spring in it, or a jump in it, for every line; pictures on the snares, lists on the kick."""
    s.dark(-1.2, "dark")
    s.beams(0, 0, "crank", W, R, 2, 0, "The beat comes in: the handle goes round, a notch a kick")
    s.jack(0, 3, 0, STEEL, "his box, shut", {8: 150})
    s.icon(1, 1, "three_bobbers", 0, STEEL, "Three heads on springs: small, middling, large", {11: 150}, "posts")
    s.icon(1, 3, "three_bobbers", 1, STEEL, "They change places in the air", {11: 190}, "posts")
    s.icon(2, 1, "coilover_car", 1, STEEL, "A low car, thrown up on its coils", {11: 170})
    s.beams(2, 3, "mattress", R, W, 2, 0)
    s.icon(3, 1, "toaster_pop", 0, STEEL, "A toaster, two slices down", {11: 130})
    s.icon(3, 3, "toaster_pop", 1, RED, "Up they come", {11: 200})
    s.icon(4, 1, "torn_page", 1, STEEL, "A page torn in two", {11: 190})
    s.beams(4, 3, "ricochet", W, R, 2, 0)
    s.icon(5, 1, "loop_bee", 0, ("yellow", "red", "white"), "A bee, flying a loop", {11: 190})
    s.icon(5, 3, "loop_bee", 1, ("yellow", "red", "white"), "And another, the other way", {11: 210})
    s.icon(6, 1, "box_glove", 0, ("red", "white", "yellow"), "A boxing glove in a box", {11: 130})
    s.icon(6, 3, "box_glove", 1, ("red", "white", "yellow"), "Out it comes, on a spring", {11: 220})
    s.icon(7, 1, "drum_pads", 0, STEEL, "A drum machine, this song's kick held down", {8: 165})
    s.beams(7, 3, "coil_end_on", R, W, 2, 0)
    s.icon(8, 1, "cork_flight", 0, STEEL, "Two blocks of ice, and a bottle of something fizzy", {8: 155})
    s.icon(8, 3, "cork_flight", 1, STEEL, "The cork goes", {11: 210}, "posts")
    s.icon(9, 1, "sprung_carriage", 1, STEEL, "An underground carriage bouncing over a joint", {11: 180})
    s.beams(9, 3, "pogo", W, R, 2, 0)
    s.icon(10, 1, "coil_boombox", 0, STEEL, "A big radio", {11: 140}, word=True)
    s.icon(10, 3, "coil_boombox", 1, RED, "Its cones jump out", {8: 180})
    s.icon(11, 1, "trolley_leap", 0, STEEL, "A shopping trolley, full", {11: 140})
    s.icon(11, 3, "trolley_leap", 1, STEEL, "The shopping takes off", {11: 200})
    s.icon(12, 1, "tipper_lorry", 1, STEEL, "A tipper lorry, letting go of its load", {11: 170})
    s.beams(12, 3, "boing", R, W, 2, 0)
    s.icon(13, 1, "sprung_armchair", 0, RED, "An armchair", {8: 150})
    s.icon(13, 3, "sprung_armchair", 1, RED, "The spring comes through the seat", {11: 190})
    s.icon(14, 1, "octagon_palm", 1, RED, "An open palm: no further", {11: 180})
    s.beams(14, 3, "crank", R, W, 2, 1)
    s.icon(15, .5, "jack_pass", 1, STEEL, "An identity card, and the face springs off it", {8: 165})


def _lid_up(s: Score) -> None:
    """Bars 16-31: hook 1, twice. The lid flies up; the title in four ways; Jack on one turn of spring."""
    s.drop(16, _lid(R, W, Y, 0), "DROP: the lid flies up")
    s.jack(16, 2.2, 2, RED, "up, on one turn of spring", {8: 175}, "posts")
    s.beams(17, 0, "mattress", Y, R, 1.5, 1)
    s.icon(17, SUNG, "wall_leaner", 1, STEEL, "Somebody leaning at the far wall, nodding", {11: 170})
    s.beams(17, 3.5, "bumpers", R, W, 2, 0)
    s.haze(18, SUNG, "scissor_planes", ("red", "white"), "two blades of light, opening and closing")
    s.haze(18, 3, "fan_swing", ("yellow", "red"), "a fan thrown right across the room")
    s.icon(19, 1, "stair_slinky", 0, ("white", "red", "yellow"), "A slinky at the top of the stairs", {11: 150})
    s.icon(19, 2.6, "stair_slinky", 1, ("white", "red", "yellow"), "One step down", {11: 190})
    s.title(20, 0, SUNG)
    s.beams(21, 0, "coil_end_on", R, Y, 1.5, 1)
    s.jack(21, SUNG, 4, RED, "leans one way", {11: 170})
    s.jack(21, 3, 5, RED, "and the other", {11: 200})
    s.title(22, 1, SUNG)
    s.beams(23, 0, "flippers", Y, W, 1.5, 0)
    s.logo(23, 2, "knot_badge", ("white", "red"), {8: 185})
    s.beams(24, 0, "boing", R, Y, 1.5, 1)
    s.icon(24, SUNG, "spring_mirrorball", 1, STEEL, "A mirror ball, dropped on its spring", {8: 205})
    s.beams(24, 3.5, "chrome", W, R, 2, 0)
    s.icon(25, SUNG, "sprung_floor", 0, ("white", "yellow", "red"), "A dance floor, its coils squashed", {11: 180})
    s.icon(25, 3.5, "sprung_floor", 1, ("white", "yellow", "red"), "And the dancer in the air", {11: 228})
    s.icon(26, SUNG, "nodding_pair", 0, ("white", "red", "yellow"), "Two heads nodding", {11: 200})
    s.icon(27, 0, "nodding_pair", 1, ("yellow", "red", "white"), "The other way", {11: 228})
    s.beams(27, 2, "ricochet", Y, R, 3.5, 1)
    s.title(28, 2)
    s.jack(29, 1, 3, RED, "two turns now", {8: 205})
    s.logo(29, 3, "knot_hexagon", ("white", "yellow"), {8: 190})
    s.title(30, 3)
    s.squash(31, 0, 2.5, W, Y)


def _gym(s: Score) -> None:
    """Bars 32-47: verse 2. White and yellow, ring ropes and coils; a thing for every line, on the snares."""
    s.drop(32, _lid(Y, W, R, 1), "DROP: off the ropes", 1.6)
    s.icon(32, 2, "coiled_straw", 0, ("white", "yellow", "red"), "A tall glass and a coiled straw", {8: 165})
    s.icon(32, 3.5, "coiled_straw", 1, ("white", "yellow", "red"), "Drained", {11: 170})
    s.icon(33, 1.2, "spring_till", 0, GYM, "A cash register", {11: 130})
    s.icon(33, 3, "spring_till", 1, GYM, "The drawer springs out", {11: 200})
    s.icon(34, 1, "speed_bag", 0, ("white", "yellow", "red"), "A speed bag, and a glove on its way", {11: 150})
    s.icon(34, 2.5, "speed_bag", 1, ("white", "yellow", "red"), "Bang, against the board", {11: 220})
    s.icon(35, 1, "snap_yoyo", 1, GYM, "A yo-yo, snapped back up its string", {8: 190})
    s.beams(35, 3, "left_right", Y, W, 2, 1)
    s.icon(36, 1, "coil_gecko", 0, ("yellow", "white", "red"), "A gecko, flat on the wall", {11: 160})
    s.icon(36, 2.6, "coil_gecko", 1, ("yellow", "white", "red"), "A step higher", {11: 190})
    s.icon(37, 1, "back_door", 0, GYM, "A back door, ajar", {11: 120})
    s.icon(37, 3, "back_door", 1, ("white", "yellow", "red"), "A head round it", {11: 170})
    s.icon(38, 1, "jug_pour", 1, ("white", "yellow", "red"), "A jug and a paper cup, over the brim", {11: 180})
    s.beams(38, 3, "chrome", Y, W, 2, 1)
    s.icon(39, 1, "front_rail", 0, ("white", "yellow", "red"), "The front row, bobbing", {11: 170})
    s.icon(39, 3, "front_rail", 1, ("white", "yellow", "red"), "And bobbing", {11: 200})
    s.icon(40, 1, "cord_phone", 0, ("yellow", "white", "red"), "An old telephone, ringing", {11: 215}, word=True)
    s.icon(40, 3, "cord_phone", 1, ("yellow", "white", "red"), "The receiver on its coiled cord", {11: 160})
    s.icon(41, 1, "ringside_bell", 0, GYM, "The ringside bell", {11: 130}, word=True)
    s.icon(41, 3, "ringside_bell", 1, GYM, "Struck", {11: 230})
    s.icon(42, 1, "lifted_weight", 0, ("white", "yellow", "red"), "A weight, holding Jack down", {11: 120})
    s.icon(42, 3, "lifted_weight", 1, ("white", "yellow", "red"), "Not for long", {11: 200})
    s.icon(43, 1, "pogo_rider", 1, ("yellow", "white", "red"), "Somebody on a pogo stick", {8: 170})
    s.beams(43, 3, "pogo", Y, W, 2, 0)
    s.icon(44, 1, "leaping_alarm", 0, ("white", "red", "yellow"), "An alarm clock on two springs", {11: 140})
    s.icon(44, 3, "leaping_alarm", 1, ("white", "red", "yellow"), "It goes off", {11: 230})
    s.icon(45, 1, "rope_skipper", 0, ("white", "red", "yellow"), "Somebody skipping: the rope overhead", {8: 165})
    s.icon(45, 2.5, "rope_skipper", 1, ("white", "red", "yellow"), "And under", {8: 185})
    s.icon(46, 1, "cradle_mic", 0, GYM, "A microphone in a cradle of springs", {11: 130})
    s.icon(46, 2.5, "cradle_mic", 1, GYM, "It shakes", {11: 210})
    s.squash(47, .5, 2, Y, W)


def _pinballs(s: Score) -> None:
    """Bars 48-55: hook 2. Yellow and red; a kangaroo; two titles; Jack on two turns."""
    s.drop(48, _lid(Y, R, W, 2), "DROP: the plunger let go")
    s.icon(48, 2.2, "pinball_table", 1, PINBALL, "A pinball table, the ball among the bumpers", {11: 190}, "posts")
    s.beams(49, 0, "bumpers", Y, R, 1.5, 1)
    s.icon(49, SUNG, "snake_tin", 0, PINBALL, "A tin of nuts, it says", {11: 140})
    s.icon(49, 3, "snake_tin", 1, PINBALL, "Paper snakes", {11: 220})
    s.builtin(50.25)
    s.beams(51, 2.5, "headspin", Y, R, 3, 1)
    s.title(52, 4)
    s.beams(53, 0, "ricochet", R, W, 1.5, 2)
    s.jack(53, SUNG, 4, PINBALL, "leans one way, further", {11: 180})
    s.jack(53, 3, 5, PINBALL, "and the other", {11: 215})
    s.title(54, 5)
    s.beams(55, 0, "flippers", R, Y, 1.5, 2)
    s.logo(55, 2, "knot_diamond", ("white", "yellow"), {8: 190})


def _spring(half: float, tall: float, n: int = 7) -> list:
    """The coil as wide as the wall: n long throws of one beam, `tall` high in all."""
    return [zigzag(0, -tall / 2, 0, tall / 2, half, n)]


def _coils_of_light(s: Score) -> None:
    """Bars 56-63, haze: hook 2 again with no picture. One beam bends into a spring as wide as the room; it squashes, stretches, turns; the title once."""
    s.air(56, 0, "one_beam", [[[-335, 0], [335, 0]]], ("white",), {11: 150}, "one beam, wobbling like a plucked spring")
    s.air(56, SUNG, "two_beams", [[[-335, 60], [335, -60]], [[-335, -60], [335, 60]]], ("white", "red"), {7: 170}, "two, crossing")
    s.air(56, 3, "coil_short", _spring(330, 150, 3), ("red",), {7: 165}, "it bends: three throws of a coil, wall to wall")
    s.air(57, SUNG, "coil_long", _spring(330, 420, 6), ("red",), {7: 180}, "six throws, squashing and stretching")
    s.haze(57, 3, "corkscrew", ("white", "red"), "a corkscrew through the middle of the room", {8: 175})
    s.air(58, SUNG, "plates", [[[-335, y], [335, y]] for y in (-300, -210, 210, 300)], ("white", "red", "red", "white"), {7: 175}, "a ceiling and a floor closing on each other")
    s.haze(58, 3, "breathing_cone", ("red", "white"), "a cone, breathing", {7: 170, 8: 170})
    s.air(59, 1, "coil_upright", [[[p[1], p[0]] for p in _spring(330, 560, 9)[0]]], ("yellow",), {8: 180}, "the coil on its side, ten sheets deep")
    s.haze(59, 2.5, "harp_sweep", ("white", "yellow"), "a harp, plucked")
    s.title(60, 7, SUNG)
    s.air(61, 0, "coil_two", [_spring(330, 260, 5)[0], [[p[0], p[1] + 40] for p in _spring(330, 260, 5)[0]]], ("yellow", "red"), {7: 185}, "two coils, one inside the other")
    s.haze(61, SUNG, "helix_storm", ("yellow", "white"), "the helix winds up", {8: 205, 11: 130})
    s.air(61, 3.2, "fans", [[[-330, -330], [x, 330]] for x in (-200, 60, 320)] + [[[330, -330], [-x, 330]] for x in (-200, 60, 320)], ("red", "yellow", "white"), {7: 180}, "a fan from each corner, crossing")
    s.air(62, SUNG, "spokes", [_ray(0, 0, 45 * i, 40, 335) for i in range(8)], ("red", "white"), {6: 200}, "eight blades, going round")
    s.air(62, 3, "coil_tight", _spring(330, 620, 13), ("red",), {7: 195}, "thirteen throws, floor to ceiling")
    s.squash(63, 1, 1.5, R, W)


def _bridge(s: Score) -> None:
    """Bars 64-79: cold steel, blue and white. To her for eight bars, to him for eight; and the spring climbs a turn at a time."""
    s.drop(64, _lid(B, W, B, 0), "DROP: the lights go cold")
    s.icon(64, 2.2, "jack_mirror", 1, COLD, "A hand mirror, and Jack in it", {11: 150}, "posts")
    s.icon(65, 0.5, "sprung_curls", 0, ("white", "red", "blue"), "Hair combed straight", {11: 120})
    s.icon(65, 2.5, "sprung_curls", 1, ("white", "red", "blue"), "Every lock springs into a coil", {11: 200})
    s.icon(66, 1, "flex_dryer", 0, COLD, "A hair dryer", {11: 170})
    s.icon(66, 3, "flex_dryer", 1, COLD, "Its plug out: not needed", {11: 180})
    s.beams(67, 1, "ropes", W, B, 4, 2)
    s.jack(68, 1, 2, COLD, "up again, one turn", {8: 175}, "posts")
    s.beams(68, 3, "coil_end_on", B, W, 2, 2)
    s.jack(69, 1, 3, COLD, "two turns", {8: 180}, "posts")
    s.beams(69, 3, "boing", W, B, 2, 2)
    s.jack(70, 1, 6, COLD, "three turns", {8: 185}, "posts")
    s.beams(70, 3, "pogo", B, W, 2, 0)
    s.title(71, 6)
    s.beams(72, 0, "left_right", W, B, 1.5, 2)
    s.icon(72, SUNG, "nodding_pair", 0, COLD, "Two heads, nodding", {11: 215})
    s.icon(73, 0, "note_glider", 0, COLD, "Banknotes, fluttering", {11: 205})
    s.icon(73, SUNG, "note_glider", 1, COLD, "One folded into a glider and gone", {11: 228})
    s.builtin(74)
    s.icon(75, SUNG, "bounced_coin", 1, COLD, "A piggy bank: the coin bounces off", {11: 205})
    s.beams(75, 3.5, "bumpers", B, W, 2, 2)
    s.jack(76, 1, 6, COLD, "three turns again", {11: 225}, "floor")
    s.beams(76, 3, "headspin", W, B, 2, 2)
    s.title(77, 8)
    s.beams(78, 0, "mattress", B, W, 1.5, 2)
    s.jack(78, SUNG, 7, COLD, "four turns, and his mouth open", {11: 228})
    s.squash(79, 0, 2.7, B, W, "PUSHED DOWN: all the way this time, a whole bar of it")


def _through_the_roof(s: Score) -> None:
    """Bars 80-95: the peak and the only rainbow. Jack's head comes off, and everything in the toy box jumps."""
    s.rainbow = True
    s.drop(80, _lid(W, W, W, 0), "DROP: every colour at once")
    s.jack(80, 2.2, 8, SIX, "clean off the end of his spring, a colour a line", {8: 195}, "rays")
    s.icon(81, 1, "spring_mirrorball", 1, SIX, "The mirror ball, every facet a colour", {8: 200})
    s.beams(81, 3, "headspin", W, W, 2, 0)
    s.icon(82, 1, "sprung_floor", 1, SIX, "The dance floor throws the dancer up", {8: 185}, "posts")
    s.beams(82, 3, "bumpers", W, W, 2, 2)
    s.logo(83, 1, "knot_rainbow", SIX[:2], {8: 205})
    s.beams(83, 3, "ricochet", W, W, 2, 0)
    s.title(84, 9)
    s.beams(85, 0, "coil_end_on", W, W, 1.5, 3)
    s.jack(85, SUNG, 4, SIX, "back on, leaning", {11: 200})
    s.jack(85, 3, 5, SIX, "and over", {11: 225})
    s.beams(86, SUNG, "flippers", W, W, 2, 0)
    s.icon(86, 3.5, "snake_tin", 1, SIX, "The tin again, a colour a snake", {11: 220})
    s.beams(87, SUNG, "chrome", W, W, 2.5, 2)
    s.air(88, 1, "coil_six", [[[-335, -300 + 50 * i], [335, -250 + 50 * i]] if i % 2 == 0 else [[335, -300 + 50 * i], [-335, -250 + 50 * i]] for i in range(12)], SIX, {7: 200}, "the coil as wide as the room, a colour a throw")
    s.beams(88, 3, "mattress", W, W, 2, 1)
    s.icon(89, 1, "pinball_table", 1, SIX, "The pinball table, every bumper lit", {11: 215}, "posts")
    s.beams(89, 3, "left_right", W, W, 2, 1)
    s.icon(90, 1, "pogo_rider", 1, SIX, "The pogo stick", {8: 200}, "posts")
    s.beams(90, 3, "pogo", W, W, 2, 1)
    s.icon(91, 1, "leaping_alarm", 1, SIX, "The alarm clock, both bells going", {8: 195})
    s.beams(91, 3, "ropes", W, W, 2, 0)
    s.title(92, 10)
    s.beams(93, 0, "headspin", W, W, 1.5, 3)
    s.jack(93, SUNG, 7, SIX, "four turns", {8: 200})
    s.beams(93, 3.5, "boing", W, W, 2, 0)
    s.jack(94, SUNG, 8, SIX, "off he goes again", {11: 220}, "rays")
    s.play(95, 0, _coloured(G.riser(lambda i: m.spec((m.STAR12, m.WEDGES, m.STAR8)[i % 3], rotate=(246, 214)[i % 2], size=min(150, 25 * i), zoom=210), 2.7, 0.3, 0.1)), "PUSHED DOWN: every colour, folded away", "riser")


def _back_in_the_box(s: Score) -> None:
    """Bars 96-110: the beat and a few words, and from bar 105 a long fade. The credits, the title on his box, one sheet of light, the lid down."""
    s.rainbow = False
    s.drop(96, _lid(R, W, R, 1), "DROP: only the beat is left")
    s.jack(96, 3, 4, RED, "swaying", {11: 150})
    s.jack(97, 1, 5, RED, "swaying back", {11: 170})
    s.beams(97, 3, "coil_end_on", W, R, 2, 0)
    s.pic(98, 3, f"Credit: {ARTIST}, between two coils", row(ARTIST, ("white",), 320, 190, 90) + _lines([zigzag(-320, y, 320, y, 26, 10) for y in (-215, 215)], "red"), {11: 115}, None, "credit", ARTIST)
    s.beams(100, 0, "chrome", R, W, 2, 0)
    s.icon(100, 2.5, "front_rail", 0, ("white", "red", "yellow"), "The front row, still bobbing", {11: 170})
    s.icon(101, .5, "front_rail", 1, ("white", "red", "yellow"), "And bobbing", {11: 180})
    s.logo(101, 2.5, "knot_viewfinder", ("white", "red"), {8: 165})
    s.beams(102, .75, "crank", W, R, 2.75, 2, "The handle goes round, the other way")
    s.title(102, 11, 3.5)
    s.jack(104, 0, 9, STEEL, "asleep on the edge of his box", {11: 115})
    s.haze(105, 0, "light_sheet_sweep", ("red",), "one sheet of light, going down with the sound", {7: 145})
    s.air(106, 0, "coil_long", _spring(330, 300, 5), ("red",), {7: 140}, "the coil, slower")
    s.air(107, 0, "one_beam", [[[-335, 0], [335, 0]]], ("white",), {11: 130}, "one beam again")
    s.jack(107, 3, 0, STEEL, "his box, shut", {11: 105})
    s.dark(bar(END), "dark as the fade runs out")


PARTS = (_wound_up, _lid_up, _gym, _pinballs, _coils_of_light, _bridge, _through_the_roof, _back_in_the_box)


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
