"""Just A Lil Bit, 50 Cent: a night bazaar, and one snake in one basket. Everything in it moves a little bit, on the words that say so.

    .venv/bin/python -m shows.tracks.fifty_just_a_lil_bit             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.fifty_just_a_lil_bit --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.fifty_just_a_lil_bit --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.fifty_just_a_lil_bit --sheet out.png    every frame, drawn straight from the cues

WHAT WAS MEASURED, on this file (237.7067 s decoded; the playlist row says 237.707)
  Tempo    Combs over the kick, the clap and the hats each peak at 96.90 BPM with a beat at 0.140 s. Bar n starts at 0.140 + 2.4768 n.
  Bar one  Folded on sixteenths the kick sits on 1, on the last sixteenth of beat 2, on 3 and on the half of 3; the clap on 2 and 4, in
           every block of four bars from 0 to 91. The sub leans on the first bar of each four. No other bar line gives all three.
  Bass     A second bass line fills beats 1 and 3 in bars 16-23, 40-47, 64-71 and 88 to the fade, and nowhere else: the returns at 16, 40
           and 64 are the drops. There is no gap in the record before them, so the dark is ours.
  Reed     One bar, over and over: a note held from beat 1, a dip of a tone at beat 3, back, and a semitone UP at beat 4 and a bit (counted
           from 1). That is the snake's sway (`sway`): upright, left on the dip, right on the rise. Every eighth bar (7, 15 ... 63) adds a
           high flourish on beat 3. The pungi is drawn on the dip of bar 3, the last thing heard before the singing.
  Voice    The loop's own floor was taken off the spectrogram; the rises in the rest are ONSETS, good to about an eighth of a beat in the
           hooks (all four are the same take: they match) and a quarter in the verses. Hook lines start on 0.62 of a beat, and the title's
           last two words fall on beat 4 of EVERY hook bar (3.0 and 3.55 beats after the bar line), 32 times. Verse one starts its lines
           on 2.9 and rhymes on 2.1 of the next bar; in the first half of verse two the rhyme is the long note on 2.9 instead. The page's
           own line times wander from 0.3 s early to 0.3 s late against this.

  bars     what is heard                        what is seen
  0-3      drums, the reed, a spoken tag        dark but for ONE upright blade of light, a door open a crack; it sways with the reed
  4-11     the sung opening, eight lines        turquoise. The basket, shut; two eyes under the lid; spices weighed; lanterns; a bucket up
                                                and down the well; a tambourine; a plate going round on a pole; a lamp that is rubbed
  12-15    verse 1, thin                        slippers on the step, a keyhole, tents, an old lamp, the snake tries some old moves. RISER
  16-23    verse 1, second bass                 DROP. Saffron. The hood goes up; carpet, camel, tea poured from high, stones, a hat
  24-31    HOOK 1                               OUT OF THE DARK. THE DOOR opens an eighth on every "little", and something looks out of it
  32-39    verse 2, thin                        green water: a drum, a fountain that changes its mind, a purse, a necklace, bread, a boat
  40-47    verse 2, second bass                 DROP. A chain snaps, a sign with a 1, one lantern, three snakes dancing, the camel in reverse
  48-55    HOOK 2                               OUT OF THE DARK. THE SNAKE rises an eighth on every "little", to its full height at bar 55
  56-63    four spoken lines, then the reed     HAZE ONLY, eight bars: every light in the market goes out. A beam for each line and a ring that
           alone                                answers each of them; then a rope of light goes up by itself. RISER
  64-71    HOOK 3, second bass                  PEAK, THE ONLY RAINBOW. The two words themselves, larger each time they are lettered (1, 3, 5, 7, 8 eighths)
  72-79    HOOK 4                               eight lanterns on a string, and on every "little" one goes out
  80-87    the reed alone                       a snake slides away (built in), the artist on a shop sign, the A-Knot, a lotus (built in)
  87-92    the title, bass back, the fade       the title; the snake sinks, the lid drops, the door is a crack again, dark

THE MOTIF is an EIGHTH: whatever a hook owns moves one eighth of the way on beat 4, eight bars running (door, snake, words, lanterns). THE LEAD is the
snake: eyes, head, old moves, hood, full height, three of it, asleep. The tile star (two squares, one turned) is the bazaar's floor and frames the drops.
TWO WORDS THAT KEEP COMING BACK: `lil_bit(k)` letters them eleven ways: under a lid, squeezed between arrows, over the door, on a price tag, a letter to a
lantern, stepped, on a ribbon, in lamp smoke, and in the peak larger every time.
COLOUR: turquoise (cyan, white) for the market, saffron (yellow, red) for the second bass and the door's light, green for water in verse two,
blue for the air and for a lantern that is out; all six only in bars 64-71.
UNLIKE THE OTHER RAP SHOWS HERE: nothing in it is a car, a crown or a jewel case. Its lists are its own (LISTS: sway, tiles, scales, awning, jingle ...), its type is
Futural leaning into the reed, and a hook is not louder than the verse, it is one thing opening.
WORDS: the page is optional and read at runtime. WORDS names a few plain words by digest; pictures and times are the same without it. Lines that swear or
are about undressing, a weapon or a substance get the market instead: a curtain, a camel, a pot of tea. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "Just A Lil Bit"
ARTIST = "50 Cent"
AUDIO = "music/fifty-just-a-lil-bit.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "fifty-just-a-lil-bit-lyrics.txt"
DURATION = 237.707

BPM = 96.9
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.140
END = 92
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.90                               # at least this long in the dark before a drop
G = m.Grid(BPM)
LINE, SUNG, ANSWER = 0.62, 3.0, 2.35           # beats after the bar line: a hook line starts, its last two words fall, the answer in the spoken lines

SECTIONS = ((0, "a crack of light"), (4, "the basket"), (12, "verse 1: slippers on the step"), (16, "verse 1: SAFFRON"), (24, "hook 1: the door"),
            (32, "verse 2: water"), (40, "verse 2: the chain snaps"), (48, "hook 2: the snake"), (56, "lights out: haze"), (64, "hook 3: RAINBOW"),
            (72, "hook 4: the lanterns"), (80, "the market shuts"), (87, "the title"), (89, "back in the basket"))
DROPS = (16, 24, 40, 48, 64)
PEAK, PEAK_END = 64, 72
HOOKS = (24, 48, 64, 72)
_seeded = random.Random("fifty-just-a-lil-bit")
HAZE_DROPS = tuple(n for n in (16, 40, 64) if _seeded.random() < 1 / 3)       # the bass returns that get a haze sweep between the pictures
BUILTINS = {80: "prog:animation_a:41", 85: "prog:animation_a:26"}             # a snake, a lotus opening: two bars each
OWN = "LIL BIT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
TURQ, SAFF, TEAL, FIRE, WATER = ("cyan", "white"), ("yellow", "white"), ("white", "cyan"), ("yellow", "red"), ("green", "cyan")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2: the snake' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.04),
          (3, 3.62), (5, 0.9), (6, 0.12), (7, 1.08), (8, 0.08), (9, 0.62), (10, 0.62), (11, 0.08),
          (12, 0.02), (12, 2.95), (13, 2.85), (14, 2.92), (15, 2.88), (16, 2.92), (17, 2.92), (18, 2.92), (19, 2.88), (20, 2.79), (21, 2.79), (22, 2.83),
          *[(n, LINE) for n in range(24, 32)],
          (32, 0.17), (33, 0.17), (33, 3.88), (35, 0.08), (35, 3.88), (37, 0.17), (38, 0.17), (39, 0.08),
          (40, 0.17), (40, 2.88), (41, 2.88), (42, 2.83), (43, 2.83), (44, 2.83), (45, 2.83), (47, 0.12),
          *[(n, LINE) for n in range(48, 56)],
          (56, 0.1), (57, 0.12), (57, 3.38), (58, 3.62),
          *[(n, LINE) for n in range(64, 80)])

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {8: (-1, "a97b0931730e"), 11: (-1, "d64debd942d7"), 18: (2, "d35a247e0749"), 30: (-1, "3b21278178ed"), 33: (-1, "61e6abc619b7"),
         44: (-1, "913a4cb91be2")}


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

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _both(half: list) -> list:
    """A left half, bottom to top, and its mirror image back down: one stroke."""
    return half + [[-x, y] for x, y in reversed(half)][1 if half[-1][0] == 0 else 0:]


def snake(lean: float = 0, base: float = -96, top: float = 62, hood: float = 1, tongue: bool = False, marks: bool = True) -> list:
    """The lead, facing you: a body that winds up from `base` to a head at `top`, leaning by `lean`, its hood spread by `hood` (0-1)."""
    tall, half = top - base, 9 + 3 * min(1.0, (top - base) / 120)
    n = 8 if tall > 70 else 4
    mid, wide = [], []
    for i in range(n + 1):
        u = i / n
        mid.append([14 * min(1, tall / 110) * math.sin(5.4 * u) * (1 - 0.6 * u) + lean * u ** 1.5, base + tall * u])
        wide.append(half + (30 * hood * math.sin(math.pi * ((u - 0.4) / 0.6) ** 1.25) if 0.4 < u < 1 else 0))
    x, y = mid[-1]
    left = [[c[0] - w, c[1]] for c, w in zip(mid, wide)]
    right = [[c[0] + w, c[1]] for c, w in zip(mid, wide)]
    out = [(0, left + [[x - 17, y + 13], [x - 8, y + 30], [x + 8, y + 30], [x + 17, y + 13]] + right[::-1])]
    out += [(1, [[x + s * 4, y + 13], [x + s * 11, y + 19]]) for s in (-1, 1)]
    if marks and tall > 70:
        for i in (1, 2, 3) if n == 8 else (1,):
            out.append((1, [[mid[i][0] - half * 0.7, mid[i][1]], [mid[i][0] + half * 0.7, mid[i][1]]]))
        if hood > 0.5:
            cx, cy = mid[6]
            out.append((1, [[cx - 16, cy + 6], [cx, cy - 10], [cx + 16, cy + 6]]))
    if tongue:
        out += [(1, [[x, y + 4], [x, y - 10], [x - 7, y - 20]]), (1, [[x, y - 10], [x + 7, y - 20]])]
    return out


def basket(weave: bool = True) -> list:
    out = [(0, _arc(0, -38, 50, 9, 0, 360, 8)), (0, [[-50, -38], [-60, -64], [-46, -97], [46, -97], [60, -64], [50, -38]])]
    return out + ([(0, [[-58, -66], [-38, -78], [-19, -60], [0, -78], [19, -60], [38, -78], [58, -66]])] if weave else [])


def charm(rise: float, lean: float = 0, tongue: bool = False) -> list:
    """The basket, and the snake out of it by `rise` (0 shut, 0.12 two eyes under the lid, 1 its full height)."""
    if rise <= 0.2:
        up = 60 * rise + (6 if rise else 0)
        lid = _all([(0, _arc(0, 0, 54, 24, 180, 0, 6) + [[-54, 0]]), (0, [[-6, 24], [-6, 33], [6, 33], [6, 24]])], dy=-36 + 2 * up, turn=40 * rise)
        return basket() + lid + ([(1, [[s * 6, -25], [s * 14, -19 + 30 * rise], [s * 24, -21], [s * 6, -25]]) for s in (-1, 1)] if rise else [])
    return snake(lean, -34, -34 + 100 * rise, 0.55 + 0.45 * min(1.0, max(0.0, (rise - 0.35) / 0.4)), tongue) + basket(rise < 0.6)


CHARM = (0, 0.14, 0.4, 0.7, 1.0)


def _basket(k: int = 0) -> list:
    return charm(CHARM[k % 5], (0, 0, 10, -14, 0)[k % 5])


def _cobra(k: int = 0) -> list:
    k %= 4
    return snake((-34, 34, 0, 0)[k], hood=(0.55, 0.55, 1.15, 1.15)[k], tongue=k == 3, top=(56, 56, 62, 62)[k])


def _pungi(k: int = 0) -> list:
    """A snake charmer's pungi: mouthpiece, gourd, two reeds side by side; it plays on the second step."""
    out = [(0, [[-98, 6], [-60, 9], [-60, -9], [-98, -6], [-98, 6]]), (0, _arc(-32, 0, 31, 27, 180, 540, 10)), (0, [[0, 3], [82, 3], [82, 16], [-4, 16]]), (0, [[0, -3], [82, -3], [82, -16], [-4, -16]]),
           *[(1, [[x, 6], [x, 13]]) for x in (22, 38, 54)]]
    out = _all(out, turn=(-34, -24)[k % 2], dx=-8, dy=6)
    if k % 2:
        out += [(1, [[58, 18], [58, 62], [84, 70], [84, 28]]), (1, _arc(51, 16, 8, 6, 0, 360, 5)), (1, _arc(77, 26, 8, 6, 0, 360, 5))]
    return out


ARCH = _both([[-62, -96], [-62, 14], [-70, 34], [-56, 64], [-26, 82], [0, 104]])


def doorway(o: float, sill: bool = True) -> list:
    """A pointed doorway with two leaves, open by `o` (0 a hairline, 1 wide)."""
    e = 2 + 46 * o
    high = 84 - 46 * (e / 50) ** 2
    out = [(0, ARCH), *[(0, [[s * e, -96], [s * e, high]]) for s in (-1, 1)]]
    if o < 0.75:
        out += [(0, _rect(0.28 * (58 - e), 26, s * (58 + e) / 2, -40)) for s in (-1, 1)]
    if sill:
        out += [(1, [[s * e, -96], [s * (e + 14 + 26 * o), -122]]) for s in (-1, 1)]
    return out


def _door(k: int = 0) -> list:
    return doorway((0, 0.25, 0.6, 1)[k % 4])


def _lantern(k: int = 0) -> list:
    """A pierced lantern on its ring: 0 out, 1 lit, 2 lit and swinging the other way."""
    k %= 3
    out = [(0, [[0, 98], [0, 78], [-28, 56], [-46, 12], [-24, -46], [24, -46], [46, 12], [28, 56], [0, 78]]), (0, [[-28, 56], [28, 56]]), (0, [[-16, -46], [-10, -62], [10, -62], [16, -46]]), (0, [[0, -62], [0, -92]])]
    if k == 0:
        return out + [(0, [[-46, 12], [46, 12]])]
    out += [(1, [[0, -26], [-15, 0], [0, 38], [15, 0], [0, -26]]), *[(1, _ray(0, 8, d, 58, 86)) for d in (0, 35, 145, 180, 215, 325)]]
    return _all(out, turn=(0, 9, -9)[k])


def _lantern_row(k: int = 0) -> list:
    """Three lanterns on a sagging string, swinging left and right."""
    out = [(0, [[-100, 72], [-60, 52], [0, 42], [60, 52], [100, 72]])]
    for x, y, s in ((-60, 52, 0.52), (0, 42, 0.66), (60, 52, 0.52)):
        one = [(0, [[0, 0], [-26, -20], [-40, -56], [-20, -96], [20, -96], [40, -56], [26, -20], [0, 0]]), (1, [[0, -86], [-13, -62], [0, -32], [13, -62], [0, -86]])]
        out += _all(one, scale=s, dx=x, dy=y, turn=(10, -10)[k % 2] * (1 if x else -1))
    return out


def _rope(k: int = 0) -> list:
    """The rope trick: a coil, then the end of the rope standing up out of it, higher, and higher."""
    high = (-52, -10, 40, 92)[k % 4]
    coil = [(0, _arc(0, -80 + 14 * i, 52 - 6 * i, 13, 200, 520, 8)) for i in range(3)]
    rope = [[14 * math.sin(1.9 * i), -56 + (high + 56) * i / 6] for i in range(7)]
    return coil + [(1, rope), (1, _arc(rope[-1][0], high + 6, 7, 7, 270, 630, 5))]


def _teapot(k: int = 0) -> list:
    """Tea from a height: the pot tips, then the long stream lands in a glass."""
    pot = [(0, _arc(0, 0, 34, 30, 60, 330, 8)), (0, [[29, -15], [52, 4], [60, 30], [70, 32]]), (0, [[17, 26], [34, 14], [54, 26]]), (0, [[-20, 26], [0, 46], [17, 26], [-20, 26]]), (0, [[-32, 12], [-60, 22], [-58, -14], [-32, -10]])]
    out = _all(pot, turn=(-14, -34)[k % 2], dx=-34, dy=48) + [(0, [[36, -52], [42, -96], [66, -96], [72, -52], [36, -52]])]
    tip = _all([(0, [[70, 32]])], turn=-34, dx=-34, dy=48)[0][1][0]
    return out + ([(1, [tip, [tip[0] + 16, tip[1] - 16], [54, -20], [54, -72]]), (1, [[40, -72], [68, -72]])] if k % 2 else [(1, [[39, -78], [69, -78]])])


def _oil_lamp(k: int = 0) -> list:
    """An old brass lamp: 0 a flame at the spout, 1 smoke, 2 the smoke making a great curl."""
    k %= 3
    out = [(0, [[-96, -28], [-66, -46], [-36, -72], [30, -72], [60, -42], [54, -32], [16, -26], [-34, -28], [-66, -34], [-96, -28]]), (0, [[-22, -72], [-34, -94], [34, -94], [20, -72]]), (0, _arc(68, -36, 20, 20, 120, -130, 6)),
           (0, [[-26, -27], [-10, -10], [0, 0], [10, -10], [16, -26]])]
    if k == 0:
        return out + [(1, [[-96, -22], [-108, 0], [-96, 30], [-86, 0], [-96, -22]])]
    if k == 1:
        return out + [(1, [[-96, -22], [-104, 0], [-84, 18], [-70, 36], [-82, 58], [-60, 78]])]
    return out + [(1, [[-96, -22], [-104, 4], [-78, 24], [-30, 20], [34, 26], [70, 52], [52, 88], [6, 96], [-24, 74], [-8, 50], [24, 54], [26, 70]])]


def _carpet(k: int = 0) -> list:
    """A flying carpet: it ripples one way and then the other."""
    s = (1, -1)[k % 2]
    top = [[-84 + 28 * i, 26 + s * 14 * math.sin(i * 1.15)] for i in range(7)]
    low = [[x - 16, y - 50] for x, y in top]
    mid = lambda i, v: [top[i][0] - 16 * v, top[i][1] - 50 * v]
    return [(0, top + low[::-1] + [top[0]]), (1, [mid(1, 0.5), mid(3, 0.12), mid(5, 0.5), mid(3, 0.88), mid(1, 0.5)]),
            *[(1, [mid(e, v), [mid(e, v)[0] + d * 15, mid(e, v)[1] - 7 * s]]) for e, d in ((0, -1), (6, 1)) for v in (0.1, 0.5, 0.9)]]


def _tambourine(k: int = 0) -> list:
    """A tambourine with its jingles; on the second step it is shaken."""
    out = [(0, _arc(0, 0, 84, 84, 90, 450, 14)), (0, _arc(0, 0, 62, 62, 90, 450, 12))]
    for i in range(6):
        c = _ray(0, 0, 60 * i + 30 * (k % 2), 66, 80)
        out.append((1, [c[0], [c[1][0] - (c[1][1] - c[0][1]) * 0.6, c[1][1] + (c[1][0] - c[0][0]) * 0.6], c[1]]))
    return out + ([(1, _arc(0, 0, 100, 100, a, a + 34, 3)) for a in (28, 118, 208, 298)] if k % 2 else [])


def _goblet_drum(k: int = 0) -> list:
    """A goblet drum; it rings on the second step."""
    y = (0, -16)[k % 2]
    out = [(0, _arc(0, 56 + y, 54, 14, 0, 360, 10)), (0, [[-54, 56 + y], [-48, 18 + y], [-18, -14 + y], [-16, -40 + y], [-34, -78 + y], [34, -78 + y], [16, -40 + y], [18, -14 + y], [48, 18 + y], [54, 56 + y]]),
           (1, [[-51, 34 + y], [-34, 14 + y], [-17, 34 + y], [0, 14 + y], [17, 34 + y], [34, 14 + y], [51, 34 + y]])]
    return out + ([(1, _arc(0, 48, r, r * 0.62, 30, 150, 5)) for r in (46, 72, 98)] if k % 2 else [])


def _slippers(k: int = 0) -> list:
    """A pair of curl-toed slippers on a step, one foot up and then the other."""
    shoe = [(0, [[-46, -20], [-48, 6], [-26, 10], [-6, -6], [30, -4], [46, 10], [44, 28], [54, 12], [44, -20], [-46, -20]]), (1, [[-26, 10], [-22, -8], [-6, -6]])]
    a, b = ((-46, -62), (44, 14)), ((-46, 14), (44, -62))
    (x0, y0), (x1, y1) = (a, b)[k % 2]
    return _all(shoe, scale=1.02, dx=x0, dy=y0) + _all(shoe, scale=1.02, dx=x1, dy=y1) + [(0, [[-100, -86], [0, -86], [0, -8], [100, -8]] if k % 2 == 0 else [[-100, -8], [0, -8], [0, -86], [100, -86]])]


def _tarboosh(k: int = 0) -> list:
    """A tarboosh, its tassel swinging from one side to the other."""
    s = (1, -1)[k % 2]
    return [(0, [[-60, -58], [-44, 52], [44, 52], [60, -58]]), (0, _arc(0, -58, 60, 16, 180, 360, 7)), (0, _arc(0, 52, 44, 10, 0, 360, 8)), (1, [[0, 54], [s * 40, 66], [s * 70, 34], [s * 76, 0]]),
            *[(1, [[s * 76, 0], [s * 76 + d, -36]]) for d in (-10, 0, 10)], (1, [[-57, -40], [-20, -54], [20, -54], [57, -40]])]


def _spice_scales(k: int = 0) -> list:
    """Two little heaps of spice on a pair of scales: a little of this, then a little of that."""
    t = (13, -13)[k % 2]
    d = 72 * math.sin(math.radians(t))
    out = [(0, [[-34, -96], [34, -96]]), (0, [[0, -96], [0, 72]]), (0, [[-72, 62 - d], [72, 62 + d]])]
    for s in (-1, 1):
        x, y = s * 72, 62 + s * d
        out += [(0, [[x - 28, y - 66], [x, y], [x + 28, y - 66]]), (0, _arc(x, y - 66, 28, 18, 180, 360, 5) + [[x - 28, y - 66]]), (1, [[x - 20, y - 64], [x - 2, y - 38], [x + 20, y - 64]])]
    return out


def _well(k: int = 0) -> list:
    """A well with a bucket on a rope: up, then down."""
    y = (6, -72)[k % 2]
    return [(0, [[-60, -34], [-60, -97], [60, -97], [60, -34]]), (0, _arc(0, -34, 60, 12, 0, 360, 10)), (0, [[-52, -34], [-52, 62]]), (0, [[52, -34], [52, 62]]), (0, [[-76, 58], [0, 98], [76, 58], [-76, 58]]),
            (1, [[0, 58], [0, y + 24]]), (1, [[-20, y + 6], [0, y + 24], [20, y + 6], [15, y - 20], [-15, y - 20], [-20, y + 6], [20, y + 6]])]


def _plate(k: int = 0) -> list:
    """A plate going round on the top of a pole, dipping one way and then the other."""
    t = (12, -12)[k % 2]
    return [(0, [[0, -98], [0, 30]]), *_all([(0, _arc(0, 0, 88, 22, 0, 360, 14)), (1, _arc(0, 0, 46, 11, 0, 360, 9)), (0, [[-30, -20], [-22, -32], [22, -32], [30, -20]])], turn=t, dy=54),
            (1, _arc(0, 54, 100, 42, 200, 250, 3)), (1, _arc(0, 54, 100, 42, 20, 70, 3)), (0, [[-24, -98], [24, -98]])]


def _camel(k: int = 0) -> list:
    """A camel with a saddle cloth: one stride, then the other."""
    a, b = ((12, -8), (-10, 12))[k % 2]
    out = [(0, [[98, 58], [92, 46], [74, 44], [64, 10], [44, -16], [-50, -16], [-62, 4], [-52, 22], [-26, 24], [-6, 62], [18, 24], [42, 20], [54, 48], [64, 70], [84, 70], [98, 58]]),
           (0, [[44, -16], [40 + a, -54], [36 + 2 * a, -94]]), (0, [[30, -16], [30 + b, -54], [24 + 2 * b, -94]]), (0, [[-36, -16], [-34 + b, -54], [-40 + 2 * b, -94]]), (0, [[-52, -14], [-50 + a, -54], [-54 + 2 * a, -94]]),
           (1, [[-24, 24], [-30, -4], [18, -4], [16, 24]]), (1, [[-30, -4], [-22, -14], [-14, -4], [-6, -14], [2, -4], [10, -14], [18, -4]]), (0, [[-62, 4], [-76, -20]])]
    return _all(out, dy=(0, 5)[k % 2])


def _domes(k: int = 0) -> list:
    """Rooftops at night under a new moon; the windows light on the second step."""
    dome = lambda x, w, y: [[x - w, -92], [x - w, y], [x - 1.25 * w, y + 0.6 * w], [x - 0.7 * w, y + 1.3 * w], [x, y + 2.1 * w], [x + 0.7 * w, y + 1.3 * w], [x + 1.25 * w, y + 0.6 * w], [x + w, y], [x + w, -92]]
    out = [(0, dome(0, 32, -28)), (0, dome(-68, 18, -48)), (0, dome(68, 18, -48)), (0, [[-100, -92], [100, -92]]), (0, [[-32, -28], [32, -28]])]
    out.append((1, [[72, 92], [54, 82], [50, 62], [62, 46], [80, 46], [66, 58], [64, 76], [72, 92]]))
    return out + ([(1, [[x - 8, -84], [x - 8, -58], [x, -46], [x + 8, -58], [x + 8, -84]]) for x in (-16, 16)] + [(1, _ray(-60, 60, d, -8, 8)) for d in (0, 90)] if k % 2 else [])


def _tents(k: int = 0) -> list:
    """Three striped tents pitched together, their flags blowing one way and then the other."""
    s = (1, -1)[k % 2]
    one = [(0, [[-38, -56], [-44, 0], [0, 46], [44, 0], [38, -56], [-38, -56]]), (1, [[-12, -56], [0, 46], [12, -56]]), (1, [[0, 46], [0, 70], [s * 22, 62], [0, 54]])]
    return _all(one, scale=0.8, dx=-62, dy=-30) + _all(one, scale=0.8, dx=62, dy=-30) + _all(one, scale=1.05, dy=22)


def _purse(k: int = 0) -> list:
    """A drawstring purse; on the second step it has swollen and is spilling."""
    w = (1, 1.35)[k % 2]
    out = [(0, [[-22, 64], [-12, 42], [-46 * w, 6], [-56 * w, -44], [-34 * w, -90], [34 * w, -90], [56 * w, -44], [46 * w, 6], [12, 42], [22, 64], [0, 56], [-22, 64]]), (1, [[-14, 42], [14, 42], [34, 26]]), (1, [[14, 42], [38, 48]])]
    return out + [(1, _arc(x, y, 12, 14, 90, 450, 6)) for x, y in (((-18, -36), (20, -44), (0, -66), (-62, 60), (66, 74)) if k % 2 else ((0, -44),))]


def _necklace(k: int = 0) -> list:
    """A string of stones, a glint running along it."""
    out = [(0, _arc(0, 74, 76, 126, 180, 360, 12))]
    for i, d in enumerate((216, 243, 270, 297, 324)):
        x, y = 76 * math.cos(math.radians(d)), 74 + 126 * math.sin(math.radians(d))
        r = (11, 14, 19, 14, 11)[i]
        out.append((1, [[x, y + r * 0.3], [x - r * 0.7, y - r * 0.6], [x, y - 2 * r], [x + r * 0.7, y - r * 0.6], [x, y + r * 0.3]]))
    x, y = ((-78, -14), (70, -44))[k % 2]
    return out + [(1, _ray(x, y, d, 6, 24)) for d in range(20 + 25 * (k % 2), 380, 72)][:5]


def _dhow(k: int = 0) -> list:
    """A dhow under one slanting sail, rolling on the swell."""
    boat = [(0, [[-88, -36], [-60, -68], [58, -68], [94, -28], [-88, -36]]), (0, [[-8, -34], [6, 78]]), (1, [[-66, -22], [46, 96], [58, -14], [-66, -22]]), (1, [[-16, -18], [50, 40]])]
    swell = [[-100 + 25 * i, -86 + (7, -7)[(i + k) % 2]] for i in range(9)]
    return _all(boat, turn=(7, -7)[k % 2]) + [(0, swell)]


def _honey(k: int = 0) -> list:
    """A honey pot and its dipper, a thread of honey coming down."""
    out = [(0, [[-40, -20], [-60, -46], [-48, -96], [48, -96], [60, -46], [40, -20], [-40, -20]]), (0, [[-46, -20], [-46, -8], [46, -8], [46, -20]]), (0, [[26, 66], [78, 100]]),
           (1, _arc(2, 50, 27, 20, 35, 395, 9)), (1, [[-14, 34], [8, 66]]), (1, [[4, 32], [24, 60]])]
    return out + ([(1, [[-6, 30], [-4, 8], [-8, -8]]), (1, [[-34, -40], [-20, -54], [-6, -40], [8, -54], [22, -40], [34, -54]])] if k % 2 else [(1, [[-6, 30], [-6, 14]])])


def _two_snakes(k: int = 0) -> list:
    """Two snakes: apart, then nose to nose, and the shape they make is a heart."""
    half = [[0, -92], [-34, -60], [-72, -18], [-84, 22], [-68, 56], [-38, 66], [-14, 48]]
    head = [[-14, 48], [-22, 32], [-12, 16], [-2, 14], [2, 26], [-4, 42], [-14, 48]]
    d = (17, 0)[k % 2]
    out = []
    for s in (-1, 1):
        out += [(0, [[-s * (x - d), y] for x, y in half]), (0, [[-s * (x - d), y] for x, y in head])]
        out += [(1, [[-s * (x * 0.86 - d), y * 0.86 + 1] for x, y in half[1:5]])]
    return out + ([(1, [[0, 74], [-11, 87], [-6, 97], [0, 91], [6, 97], [11, 87], [0, 74]])] if k % 2 else [(1, [[-10, 2], [0, 10], [10, 2]])])


def _drape(k: int = 0) -> list:
    """A curtain across a stall: shut, drawn a little, drawn right back on a lit lamp."""
    e = (2, 26, 62)[k % 3]
    out = [(0, [[-100, 88], [100, 88]])]
    for s in (-1, 1):
        out += [(0, [[s * 2, 88], [s * (2 + 0.5 * e), 24], [s * (2 + e), -20], [s * (4 + 0.7 * e), -92], [s * 90, -92], [s * 92, 88]]), (0, [[s * 56, 88], [s * (56 + 0.3 * e), -20], [s * 58, -92]])]
    if k % 3:
        out += [(1, [[0, -40], [-12, -16], [0, 18], [12, -16], [0, -40]]), (1, [[-14, -50], [14, -50]])]
    if k % 3 == 2:
        out += [(1, _ray(0, -10, d, 34, 54)) for d in (30, 90, 150)]
    return out


def _fountain(k: int = 0) -> list:
    """A courtyard fountain whose water leans one way, then changes to the other."""
    s = (-1, 1)[k % 2]
    jet = lambda w, h: [[0, 6], [s * w * 0.3, h], [s * w * 0.7, h - 8], [s * w, -44]]
    return [(0, _arc(0, -56, 94, 18, 0, 360, 12)), (0, [[-94, -56], [-70, -94], [70, -94], [94, -56]]), (0, [[-9, -48], [-9, -4], [-26, 6], [26, 6], [9, -4], [9, -48]]), (1, jet(84, 74)), (1, jet(56, 96)), (1, jet(28, 60)),
            (1, [[0, 6], [-s * 14, 46], [-s * 30, 30], [-s * 36, -44]])]


def _brazier(k: int = 0) -> list:
    """A bowl of hot coals on three legs, the flames leaning about."""
    s = (1, -1)[k % 2]
    return [(0, [[-62, -10], [-44, -44], [44, -44], [62, -10], [-62, -10]]), (0, [[-34, -44], [-50, -97]]), (0, [[34, -44], [50, -97]]), (0, [[0, -44], [0, -92]]),
            (1, [[-44, -8], [-56 + 6 * s, 22], [-34, 50 + 8 * s], [-26, 26], [-6 + 12 * s, 96], [16, 34], [30, 58 - 8 * s], [54 + 6 * s, 20], [42, -8]]), (1, [[-14, -6], [-12, 16], [2 + 5 * s, 42], [14, 14], [12, -6]])]


def _keyhole(k: int = 0) -> list:
    """A keyhole: somebody's eye at it, and then the lit room beyond."""
    out = [(0, _both([[-46, -92], [-24, 4], [-46, 24], [-52, 52], [-36, 82], [0, 96]]) + [[-46, -92]])]
    if k % 2 == 0:
        return out + [(1, [[-38, 48], [-18, 64], [18, 64], [38, 48], [18, 34], [-18, 34], [-38, 48]]), (1, _arc(4, 49, 11, 11, 90, 450, 6))]
    return out + [(1, [[0, 96], [0, 62]]), (1, [[0, 62], [-15, 46], [-9, 24], [9, 24], [15, 46], [0, 62]]), (1, [[-30, -40], [30, -40]]), (1, [[-14, -40], [-18, -64]]), (1, [[14, -40], [18, -64]]), (1, _arc(0, -40, 15, 15, 0, 180, 4))]


def _chain(k: int = 0) -> list:
    """A chain pulled tight; on the second step a link lets go."""
    link = lambda x, y, t: _all([(0, _arc(0, 0, 29, 15, 0, 360, 9))], turn=t, dx=x, dy=y)
    if k % 2 == 0:
        return [p for x in (-72, -24, 24, 72) for p in link(x, 0, 0)] + [(1, [[x - 11, 0], [x + 11, 0]]) for x in (-48, 0, 48)]
    return link(-78, -14, 14) + link(-38, 8, 40) + link(78, -14, -14) + link(38, 8, -40) + [(1, _ray(0, 30, d, 14, 60)) for d in (20, 65, 115, 160, 270)]


def _bread(k: int = 0) -> list:
    """A tray of round loaves, warm; on the second step the pile has grown."""
    loaf = lambda x, y, r: [(0, _arc(x, y, r, 0.62 * r, 0, 180, 6) + [[x + r, y]]), (1, [[x - 0.4 * r, y + 0.14 * r], [x - 0.1 * r, y + 0.42 * r]]), (1, [[x + 0.1 * r, y + 0.14 * r], [x + 0.4 * r, y + 0.42 * r]])]
    out = [(0, _arc(0, -52, 98, 16, 180, 360, 9) + [[-98, -52]])] + loaf(-46, -48, 38) + loaf(46, -48, 38)
    return out + (loaf(0, -20, 40) + [(1, [[x, 22], [x - 8, 40], [x + 6, 58], [x, 78]]) for x in (-24, 24)] if k % 2 else [(1, [[0, -14], [-8, 4], [6, 22], [0, 40]])])


def tile(r: float = 96, turn: float = 0) -> list:
    """The bazaar's floor tile: two squares, one turned an eighth: an eight-pointed star."""
    return [(0, [_ray(0, 0, turn + 45 * q + 90 * i, 0, r)[1] for i in range(5)]) for q in (0, 1)]


def _first(k: int = 0) -> list:
    """Number one, on a tile star."""
    return tile(98, 11 * (k % 2)) + [(1, [[-16, 26], [4, 44], [4, -40]]), (1, [[-18, -40], [26, -40]])] + ([(1, _arc(0, 0, 60, 60, 0, 360, 12))] if k % 2 else [])


MINE = {"souk_basket": icons.Icon(_basket, 5, {11: 110}, "a snake charmer's basket: shut, two eyes under the lid, and the snake a little higher each step"),
        "souk_cobra": icons.Icon(_cobra, 4, {11: 150}, "a cobra swaying left and right, then its hood spread, then its tongue"),
        "souk_pungi": icons.Icon(_pungi, 2, {11: 120}, "a snake charmer's pungi, then the notes coming out"),
        "souk_door": icons.Icon(_door, 4, {11: 90}, "a pointed doorway: a hairline, a quarter, half and wide open"),
        "souk_lantern": icons.Icon(_lantern, 3, {8: 165}, "a pierced lantern: out, lit, swinging"),
        "souk_lantern_row": icons.Icon(_lantern_row, 2, {11: 150}, "three lanterns on a string, swinging"),
        "souk_rope": icons.Icon(_rope, 4, {11: 130}, "the rope trick: a coil, and the rope standing up out of it"),
        "souk_teapot": icons.Icon(_teapot, 2, {11: 100}, "a teapot tips, then pours from a height"),
        "souk_oil_lamp": icons.Icon(_oil_lamp, 3, {11: 130}, "an old brass lamp: a flame, smoke, a great curl of smoke"),
        "souk_carpet": icons.Icon(_carpet, 2, {11: 190}, "a flying carpet rippling"),
        "souk_tambourine": icons.Icon(_tambourine, 2, {6: 190}, "a tambourine, then shaken"),
        "souk_goblet_drum": icons.Icon(_goblet_drum, 2, {11: 140}, "a goblet drum, then ringing"),
        "souk_slippers": icons.Icon(_slippers, 2, {11: 100}, "curl-toed slippers going up a step"),
        "souk_tarboosh": icons.Icon(_tarboosh, 2, {8: 165}, "a tarboosh, its tassel swinging"),
        "souk_spice_scales": icons.Icon(_spice_scales, 2, {11: 100}, "two heaps of spice on a pair of scales, tipping"),
        "souk_well": icons.Icon(_well, 2, {11: 90}, "a bucket up out of the well, then down"),
        "souk_plate": icons.Icon(_plate, 2, {8: 190}, "a plate going round on a pole"),
        "souk_camel": icons.Icon(_camel, 2, {11: 120}, "a camel, one stride and the other"),
        "souk_rooftops": icons.Icon(_domes, 2, {11: 80}, "domed rooftops under a new moon, then their windows lit"),
        "souk_tents": icons.Icon(_tents, 2, {11: 110}, "three striped tents, flags blowing"),
        "souk_purse": icons.Icon(_purse, 2, {11: 120}, "a drawstring purse, then swollen and spilling"),
        "souk_necklace": icons.Icon(_necklace, 2, {8: 160}, "a string of stones, a glint running along it"),
        "souk_dhow": icons.Icon(_dhow, 2, {11: 150}, "a dhow rolling on the swell"),
        "souk_honey": icons.Icon(_honey, 2, {11: 100}, "a honey pot and dipper, then the honey runs"),
        "souk_two_snakes": icons.Icon(_two_snakes, 2, {11: 120}, "two snakes, then nose to nose in the shape of a heart"),
        "souk_drape": icons.Icon(_drape, 3, {11: 110}, "a stall's curtain: shut, drawn a little, drawn back on a lamp"),
        "souk_fountain": icons.Icon(_fountain, 2, {11: 140}, "a fountain whose water leans one way and then the other"),
        "souk_brazier": icons.Icon(_brazier, 2, {11: 180}, "a bowl of hot coals, flames leaning about"),
        "souk_keyhole": icons.Icon(_keyhole, 2, {11: 90}, "an eye at a keyhole, then the lit room behind it"),
        "souk_chain": icons.Icon(_chain, 2, {11: 120}, "a chain pulled tight, then snapped"),
        "souk_bread": icons.Icon(_bread, 2, {11: 110}, "warm loaves on a tray, then more of them"),
        "souk_first": icons.Icon(_first, 2, {11: 110}, "number one on a tile star")}
icons.add(MINE, {name: (energy, {"story", *tags}) for name, energy, tags in (
    ("souk_basket", 3, ("animal",)), ("souk_cobra", 4, ("animal",)), ("souk_pungi", 2, ("music",)), ("souk_door", 2, ()), ("souk_lantern", 2, ("festive",)), ("souk_lantern_row", 3, ("festive",)),
    ("souk_rope", 2, ()), ("souk_teapot", 2, ()), ("souk_oil_lamp", 3, ()), ("souk_carpet", 4, ("travel",)), ("souk_tambourine", 4, ("music", "spin")), ("souk_goblet_drum", 4, ("music",)),
    ("souk_slippers", 2, ("fashion",)), ("souk_tarboosh", 2, ("fashion",)), ("souk_spice_scales", 2, ()), ("souk_well", 2, ()), ("souk_plate", 3, ("spin",)), ("souk_camel", 3, ("animal", "travel")),
    ("souk_rooftops", 2, ("travel",)), ("souk_tents", 2, ("travel",)), ("souk_purse", 3, ()), ("souk_necklace", 3, ("fashion",)), ("souk_dhow", 2, ("travel",)), ("souk_honey", 2, ()),
    ("souk_two_snakes", 3, ("animal",)), ("souk_drape", 2, ()), ("souk_fountain", 3, ()), ("souk_brazier", 4, ()), ("souk_keyhole", 2, ()), ("souk_chain", 4, ()), ("souk_bread", 2, ()), ("souk_first", 4, ()))})


# --- the type: Futural, leaning into the reed; and the title's two words, never lettered twice alike ----------------------------------

LEAN = 0.2


def slant(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, arch: float = 0, wave: float = 0, grow: float = 0) -> list[list[int]]:
    """A word leaning right, its letters taking the colours in turn. arch: how far its ends hang below its middle. wave: how far it ripples.
    grow: how much taller its last letter is than its first (0.5 = half as tall again)."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    reach = max(abs(p[0]) for g in glyphs for q in g for p in q) or 1
    k = min(1.6, width / reach)
    out, i = [], 0
    for glyph in glyphs:
        if not glyph:
            continue
        cx = sum(p[0] for q in glyph for p in q) / sum(len(q) for q in glyph) * k
        lift, tall = -arch * (cx / width) ** 2 + wave * math.sin(cx / 48), 1 + grow * (cx / width)
        place = lambda p: [p[0] * k + LEAN * p[1] * tall + x, p[1] * tall + lift + y + grow * cx * 0.5]
        out += art.to_points([[place(p) for p in q] for q in glyph], art.COLORS[colors[i % len(colors)]], steps=2)
        i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _draw(parts: list, colors: tuple, size: float, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    return icons.render(parts, colors, size, x, y, **how)


def lil_bit(k: int, step: float = 0) -> tuple[list[list[int]], dict, str]:
    """The title's last two words, another way each time: (points, motion, how). step: how far the thing beside them has moved (0-1)."""
    if k == 0:          # small, over two eyes under a lid
        return _draw(charm(0.14), ("cyan", "white"), 200, 0, -40) + slant(OWN, ("white",), 70, 120, 48, 0, 150), {11: 120}, "small, over two eyes under a lid"
    if k == 1:          # squeezed, over a door open by a hair
        door = _draw(doorway(step), ("white", "yellow"), 175, 0, -85)
        arrows = [q for s in (-1, 1) for q in ([[s * 325, 205], [s * 200, 205]], [[s * 226, 228], [s * 198, 205], [s * 226, 182]])]
        return slant(OWN, ("yellow",), 90, 140, 48, 0, 205) + door + _lines(arrows, "red"), {11: 110}, "squeezed between two arrows, over the door"
    if k == 2:          # bent over the arch of the door
        return slant(OWN, ("yellow", "white"), 105, 235, 48, 0, 235, arch=70) + _draw(doorway(step), ("white", "yellow"), 185, 0, -100), {11: 115}, "bent over the arch of the door"
    if k == 3:          # on a price tag hanging from the door
        tag = [[[-320, 0], [-235, 105], [315, 105], [315, -105], [-235, -105], [-320, 0]], _arc(-255, 0, 16, 16, 0, 360, 6), [[-255, 16], [-215, 180], [-120, 320]]]
        return slant(OWN, ("yellow",), 140, 225, 60, 30, 0) + _lines(tag, "white") + _lines([[[-150, -78], [280, -78]]], "red"), {11: 125}, "on a price tag"
    if k == 4:          # a letter to a lantern
        out = _lines([[[-335, 157], [-170, 112], [0, 97], [170, 112], [335, 157]]], "white")
        for i, (ch, x) in enumerate(zip("LILBIT", (-278, -176, -74, 74, 176, 278))):
            top = 100 + abs(x) * 0.12
            out += _lines([[[x, top], [x - 34, top - 40], [x - 46, top - 120], [x - 26, top - 200], [x + 26, top - 200], [x + 46, top - 120], [x + 34, top - 40], [x, top]]], "white")
            out += slant(ch, ("yellow",), 84, 21, 18, x, top - 118)
        return out, {11: 125}, "a letter to a lantern"
    if k == 5:          # climbing, each letter taller than the one before, beside the snake
        return _draw(charm(step, 8, True), ("cyan", "white"), 230, -165, -40) + slant(OWN, ("white", "cyan"), 120, 150, 48, 165, 0, grow=0.42), {11: 115}, "climbing beside the snake"
    if k == 6:          # on a ribbon across the basket
        ribbon = [[[-320, -160], [-280, -205], [-320, -250], [-215, -250], [-215, -160], [-320, -160]], [[-215, -160], [215, -160], [215, -250], [-215, -250]], [[215, -160], [320, -160], [280, -205], [320, -250], [215, -250]]]
        return slant(OWN, ("white",), 62, 165, 44, 0, -205) + _draw(charm(step, -8), ("cyan", "white"), 215, 0, 95) + _lines(ribbon, "green"), {11: 115}, "on a ribbon under the snake"
    if k == 7:          # in the smoke of the lamp
        return slant(OWN, ("white", "cyan"), 135, 250, 48, 20, 170, wave=26) + _draw(_oil_lamp(1), ("yellow", "white"), 200, 20, -130), {11: 130}, "in the smoke of the old lamp"
    if k == 8:          # on the carpet
        return slant(OWN, ("yellow",), 120, 215, 48, 0, 0, wave=10) + _lines(_woven(), "cyan"), {11: 130}, "woven in the carpet"
    if k == 9:          # smaller, under the last lanterns
        return slant(OWN, ("yellow",), 150 - 90 * step, 220 - 110 * step, 46, 0, -140), {11: 120}, "smaller than last time"
    # larger every time, a colour a letter: inside the tile star until they outgrow it, then light above and below
    h, colors = 90 + 200 * step, SIX[k % 6:] + SIX[:k % 6]
    if step < 0.6:
        round_it = _lines([s for _, s in tile(332, 11 * k)], SIX[(k + 3) % 6])
    else:
        round_it = [p for i in range(6) for s in (-1, 1) for p in _lines([[[(i - 2.5) * 70, s * 205], [(i - 2.5) * 112, s * 315]]], SIX[(i + k) % 6])]
    return slant(OWN, colors, h, 130 + 145 * step, 60) + round_it, {11: 130}, f"{round(8 * step)} eighths of its full size, a colour a letter"


def _woven() -> list:
    top = [[-300 + 100 * i, 125 + 26 * math.sin(i * 1.1)] for i in range(7)]
    low = [[x, y - 250] for x, y in top]
    return [top + low[::-1] + [top[0]], *[[[s * 300, y], [s * 334, y - 8]] for s in (-1, 1) for y in (90, 0, -80)]]


def lantern_string(lit: int, long: float = 1) -> list[list[int]]:
    """Eight lanterns on one string, the first `lit` of them alight. long: how far they hang (2 fills the wall)."""
    out = _lines([[[-335 + 84 * i, 210 - 95 * math.sin(math.pi * i / 8)] for i in range(9)]], "white")
    for i in range(8):
        x, y = -294 + 84 * i, 210 - 95 * math.sin(math.pi * (i + 0.5) / 8)
        on = i < lit
        out += _lines([[[x, y], [x - 34, y - 48 * long], [x, y - 122 * long], [x + 34, y - 48 * long], [x, y]]], "yellow" if on else "blue")
        if on:
            out += _lines([[[x, y - 34 * long], [x, y - 82 * long]]], "white")
    return out


# --- the lists: bazaar things the projector runs on its own clock ---------------------------------------------------------------------

UP, LEFT, RIGHT = 64, 54, 10                  # an upright line; the same leaning left; leaning right
ROW6, WHEEL8, SPIRALS, CHAPLET = 7, 35, 24, 43


def sway(a, b, k=0):
    """The snake and the reed: upright, left on the dip, right on the rise. Lay it on a bar line, four beats."""
    pic = (m.VLINE, m.FAN5, m.VEE)[k % 3]
    turn = (UP, UP, UP, UP, LEFT, UP, RIGHT, RIGHT)
    return [m.spec(pic, color=b if t != UP else a, rotate=t, hmove=(190, 0, 205)[k % 3], vmove=(0, 180, 0)[k % 3], wave=(150, 0, 160)[k % 3]) for t in turn]


def tiles(a, b, k=0):
    """The tiled floor: a square, the square turned, both at once as a star, then the star spinning off."""
    return [m.spec(p, color=c, rotate=r, zoom=z, hmove=h) for p, c, r, z, h in
            ((m.BOX, a, 64, 180, 0), (m.DIAMOND, b, 64, 180, 0), (m.STAR8, a, 205, 0, 200), (m.OCTAGON, b, 214, 200, 0), (m.DIAMOND, a, 48, 180, 200), (m.BOX, b, 48, 190, 0), (m.STAR8, b, 236, 0, 0), (m.STAR12, a, 224, 200, 190))]


def scales(a, b, k=0):
    """Snakeskin: zigzags and diamonds sliding past each other."""
    return [m.spec(p, color=(a, b)[i % 2], rotate=r, size=(0, 34)[i % 2], hmove=(225, 205)[i % 2], vmove=(0, 205)[k % 2], zoom=(0, 170)[i % 2]) for i, (p, r) in
            enumerate(((m.ZIGZAG, 64), (m.DIAMOND, 64), (m.ZIGZAG, 32), (m.HOURGLASS, 64), (m.ZIGZAG, 0), (m.DIAMOND, 48), (m.ZIGZAG, 32), (m.HOURGLASS, 32)))]


def awning(a, b, k=0):
    """A striped awning in the wind: the stripes tip, snap and settle."""
    turn = ((64, 58, 50, 58, 64, 6, 14, 6), (32, 38, 46, 38, 32, 26, 18, 26))[k % 2]
    return [m.spec(m.BARS, color=b if i % 4 == 2 else a, rotate=t, size=(0, 0, 40, 0)[i % 4], vmove=215, hmove=(0, 200)[k % 2], wave=(170, 0)[i % 2]) for i, t in enumerate(turn)]


def jingle(a, b, k=0):
    """The jingles of a tambourine: a ring, its eight discs, the ring broken up, all shaken."""
    return [m.spec(p, "arcs", color=c, rotate=r, zoom=z, hmove=h) for p, c, r, z, h in
            ((m.RING, a, 200, 220, 0), (WHEEL8, b, 236, 0, 220), (m.DASH_RING, a, 246, 0, 0), (WHEEL8, a, 214, 200, 230), (m.SAW_RING, b, 240, 0, 0), (WHEEL8, b, 250, 0, 220), (m.DASH_RING, b, 226, 210, 0), (CHAPLET, a, 240, 0, 210))]


def whirl(a, b, k=0):
    """Round and faster round: a coil, arms, petals."""
    return [m.spec(p, "arcs", color=c, rotate=r, zoom=z, vmove=v) for p, c, r, z, v in
            ((m.SPIRAL, a, 226, 180, 0), (m.SWIRL, b, 240, 0, 190), (m.PETALS, a, 218, 190, 0), (m.SWIRL, a, 250, 0, 0), (m.BLOOM, b, 232, 200, 190), (m.SPIRAL, b, 250, 0, 0))]


def pendulum(a, b, k=0):
    """Lamps on long chains, swinging: out to one side, through, out to the other."""
    pic = (4, 23)[k % 2]
    return [m.spec(pic, "arcs", color=b if i in (0, 4) else a, rotate=t, zoom=(170, 0)[i % 2], hmove=(200, 215)[i % 2]) for i, t in enumerate((44, 50, 64, 14, 20, 14, 64, 50))]


def arcade(a, b, k=0):
    """Arches going by, one behind another, and a lamp in every fourth."""
    pics = ((m.ARCHES, m.ARCH, m.ARCHES, m.SUN), (m.ARCH, m.ARCHES, m.SINE, m.PETALS))[k % 2]
    return [m.spec(pics[i % 4], "arcs", color=b if i % 4 == 3 else a, size=(120, 60, 0, 30)[i % 4], rotate=220 if i % 4 == 3 else 64, hmove=(195, 220)[i % 2], vmove=(180, 0)[k % 2]) for i in range(8)]


def strike(a, b, k=0):
    """The snake strikes: fangs shut, open, dark, and through."""
    pics = (m.VEE, m.HOURGLASS, None, m.SHARDS, m.X, None, m.WEDGES, m.VEE)
    return [m.OFF if p is None else m.spec(p, color=(a, b)[i // 3 % 2], rotate=(32, 0, 0, 236, 210, 0, 242, 64)[i], size=(90, 30, 0, 0, 0, 0, 0, 0)[i], zoom=(0, 200)[i % 2], hmove=(230, 0)[k % 2], vmove=(0, 230)[k % 2]) for i, p in enumerate(pics)]


def caravan(a, b, k=0):
    """Six lamps in a row, going over the dunes."""
    return [m.spec(ROW6 if i % 4 < 3 else SPIRALS, "arcs", color=(a, a, b, b)[i % 4], rotate=(64, 58, 64, 6)[i % 4], hmove=(215, 230)[i % 2], vmove=(190, 215)[i % 2], wave=(0, 170)[i % 2]) for i in range(8)]


def ajar(a, b, k=0):
    """Two door leaves of light standing apart, an eighth wider on every step."""
    return [m.spec(m.RAILS, color=b if i == 7 else a, size=200 - 28 * i if k % 2 == 0 else 28 * i, rotate=32, vmove=200, wave=(0, 150)[i % 2]) for i in range(8)]


def ripple(a, b, k=0):
    """Water in a basin: rings that wobble, and a line of ripples running through them."""
    return [m.spec(p, "arcs", color=c, size=z, rotate=r, wave=w, vmove=v) for p, c, z, r, w, v in
            ((m.WAVY_RING, a, 150, 190, 0, 200), (m.SINE, b, 0, 64, 200, 215), (m.WAVY_RING, a, 70, 200, 0, 200), (m.RING, a, 0, 64, 190, 0), (m.SINE, a, 0, 32, 200, 215), (m.WAVY_RING, b, 0, 212, 0, 200))]


def uncoil(a, b, k=0):
    """The rope trick: a coil, then the rope standing up out of it."""
    return [m.spec(m.SPIRAL, "arcs", color=a, size=60, rotate=200, zoom=170), m.spec(m.SINE, "arcs", color=a, size=130, rotate=32, wave=160, vmove=170), m.spec(m.SINE, "arcs", color=a, size=60, rotate=32, wave=190, hmove=180),
            m.spec(m.VLINE, color=b, rotate=64, wave=200, hmove=190), m.spec(m.SINE, "arcs", color=a, rotate=32, wave=170, hmove=200), m.spec(m.VLINE, color=b, rotate=UP - 6, vmove=200, wave=170)]


def answer(a, b, k=0):
    """A shout answered: one ring thrown wide, and its echo."""
    return [m.spec(m.RING, "arcs", color=b, size=170, zoom=200), m.spec(m.RING, "arcs", color=a, size=80, hmove=190), m.spec(m.RING, "arcs", color=b, size=0, vmove=200), m.spec((m.DASH_RING, m.WAVY_RING, m.SAW_RING)[k % 3], "arcs", color=a, rotate=(200, 215, 230)[k % 3])]


LISTS = {f.__name__: f for f in (sway, tiles, scales, awning, jingle, whirl, pendulum, arcade, strike, caravan, ajar, ripple, uncoil, answer)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.drive = table, [], 0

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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.75):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 285, motion_: dict | None = None, **how):
        """A picture on its line; the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if how.pop("word", False) else None
        name = name if name in icons.ICONS else f"souk_{name}"
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if motion_.get(11):                     # a sway is a drawing wobbling in place: with drums under it, it has to work harder
            motion_[11] = min(225, motion_[11] + self.drive)
        if said:
            top = icons.icon(name, k, colors, size * 0.68, 0, 95)
            word = slant(said, (colors[-1],), 120, min(290, 46 * len(said)), 60, 0, -215)
            self.pic(n, beat, f"{what}, and its word", top + word, {11: 125}, line, f"icon:{name}", said, least=0.7)
        else:
            self.pic(n, beat, what, icons.icon(name, k, colors, size, **how), motion_, line, f"icon:{name}")

    def lil_bit(self, n: float, k: int, step: float = 0, line: int | None = None, beat: float = SUNG):
        """The title's last two words as they are sung."""
        points, motion_, how = lil_bit(k, step)
        self.pic(n, beat, f"THE TITLE'S TWO WORDS, {how}", points, motion_, line, f"words:{k}", OWN)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2.4, k: int = 0, what: str | None = None):
        """One of LISTS, if it can be sent in time."""
        self.run(n, beat, name, what or LISTS[name].__doc__.split(". ")[0].strip().rstrip("."), LISTS[name](a, b, k), beats)

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, if it can be sent in time."""
        at, last, specs = bar(n, beat), self.last(bar(n, beat)), specs[:14]
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, what, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                self._add(cue, scenes=scenes, look=f"list:{name}")
                return
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
                return
            specs = specs[:-1]                  # the end of the pattern goes, not its rhythm

    def builtin(self, n: int, beat: float = 0):
        """One of the projector's own animations, two bars long."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n, beat), hold=2 * BAR):
            self._add(cue, look=BUILTINS[n])

    def haze(self, n: float, beat: float, name: str, colors: tuple, motion_: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"Haze: {name.replace('_', ' ')}", cue.points, motion_ or {i: v for i, v in enumerate(cue.cnf) if v}, look=f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '').replace('_', ' ')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        scenes = G.riser(lit, beats, 0.3, 0.1)
        self._add(show.program(bar(n, beat), what, scenes), scenes=scenes, look="riser")

    def drop(self, n: int, steps: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early). As dark as the list's own send allows, or longer."""
        cue = show.program(bar(n), what, G.fit(steps, beats))
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=G.fit(steps, beats), look="drop")


def _hit(a: int, b: int, c: int) -> list[tuple]:
    """The hit of a drop: a burst on the downbeat, then the tile star laid square by square and set spinning."""
    return [m.spec(m.STAR12, color=b, rotate=238), m.spec(m.WEDGES, color=a, rotate=216, zoom=205), m.spec(m.BOX, color=c, rotate=230), m.spec(m.DIAMOND, color=b, rotate=246, zoom=190),
            m.spec(m.STAR8, color=a, rotate=250, hmove=200), m.spec(m.SUN, "arcs", color=b, rotate=246), m.spec(m.STAR12, color=c, rotate=252)]


def _opening(s: Score) -> None:
    """Bars 0-3: dark but for one blade of light."""
    W, C, Y = m.WHITE, m.CYAN, m.GOLD
    s.dark(-1.0, "dark")
    s.run(0, 0, "crack", "ONE upright blade of light: a door open a crack", [m.spec(m.VLINE, color=C, rotate=64, wave=140, hmove=150)], 4)
    s.beams(1, 0, "sway", C, W, 4, 0, "The blade sways: left where the reed dips, right where it rises")
    s.beams(2, 0, "ajar", C, W, 4, 0, "Two blades: the door gives, an eighth at a time")
    s.beams(3, 0, "arcade", C, W, 2, 0)
    s.icon(3, 2.1, "pungi", 1, TURQ, "A pungi, as the reed dips", None, 270)


def _sung_opening(s: Score) -> None:
    """Bars 4-11: the first sung lines. Turquoise and white."""
    W, C, Y = m.WHITE, m.CYAN, m.GOLD
    s.icon(4, 0.62, "basket", 0, TURQ, "The basket, shut", 1, 290, {11: 90})
    s.lil_bit(4, 0, 0, 1)
    s.icon(5, 1.0, "spice_scales", 0, ("white", "yellow"), "Spices on the scales: a little of one", 2)
    s.icon(5, 3.0, "spice_scales", 1, ("white", "yellow"), "And a little of the other", 2)
    s.icon(6, 0.9, "lantern_row", 0, ("cyan", "yellow"), "Lanterns strung over the lane", 3, 300, {11: 170})
    s.beams(6, 2.75, "pendulum", C, Y, 2.3)
    s.icon(7, 1.1, "brazier", 0, ("white", "red"), "Hot coals", 4, 280, {11: 200})
    s.icon(7, 3.1, "well", 1, TURQ, "A bucket dropped down the well", 4, 280, {11: 110})
    s.icon(8, 0.75, "tambourine", 1, TURQ, "A tambourine", 5, 290, {6: 215})
    s.beams(8, 2.65, "jingle", C, W, 2)
    s.icon(9, 0.62, "keyhole", 0, TURQ, "An eye at the keyhole", 6, 280, {11: 100})
    s.icon(9, 2.1, "well", 0, ("white", "cyan"), "The bucket up", 6, 290, {11: 130})
    s.icon(9, 3.5, "well", 1, ("cyan", "white"), "The bucket back in the dark", 6, 290, {11: 130})
    s.icon(10, 1.0, "plate", 0, ("white", "yellow"), "A plate turning on a pole", 7, 285, {8: 205})
    s.icon(10, 3.0, "oil_lamp", 2, ("yellow", "white"), "An old lamp is rubbed: smoke", 7, 285, {11: 170})
    s.icon(11, 1.0, "plate", 1, ("yellow", "white"), "The plate again, faster", 8, 285, {8: 235}, word=True)
    s.beams(11, 2.75, "whirl", C, W, 1.6)


def _verse_one(s: Score) -> None:
    """Bars 12-23: into the market; the second bass comes in at 16 and turns it saffron."""
    W, C, Y, R = m.WHITE, m.CYAN, m.GOLD, m.RED
    s.icon(12, 0.15, "slippers", 0, TURQ, "Curl-toed slippers on the step", 9, 290, {11: 110})
    s.icon(12, 1.6, "keyhole", 0, ("white", "cyan"), "An eye at the keyhole: who is it", 9, 280, {11: 130})
    s.icon(12, 3.1, "tents", 0, ("cyan", "yellow"), "Three tents, pitched together", 10, 290, {11: 120})
    s.icon(13, 0.9, "tents", 1, ("yellow", "cyan"), "Their flags blow the other way", 10, 300, {11: 170})
    s.icon(13, 3.0, "tarboosh", 0, ("white", "cyan"), "A tarboosh, its tassel swinging", 11, 270, {8: 165})
    s.icon(14, 1.0, "oil_lamp", 1, ("yellow", "white"), "A lamp older than the stall", 11, 285, {11: 150}, word=True)
    s.icon(14, 2.8, "cobra", 0, TURQ, "The snake tries an old move", 12, 290, {11: 190})
    s.rise(15, 0.7, 1.3, lambda i: m.spec((m.VLINE, m.VEE, m.STAR8)[i % 3], color=(C, W, Y)[i % 3], rotate=(LEFT, RIGHT, 220)[i % 3], zoom=200), "RISER: the snake's sway, faster and faster")
    # the second bass: saffron
    s.drop(16, _hit(Y, W, R), 1.5, "DROP: the second bass. The floor turns saffron")
    s.icon(16, 1.5, "carpet", 0, FIRE, "A carpet off the floor, going where it likes", 13, 290, {7: 160, 11: 200})
    s.icon(16, 3.0, "cobra", 3, FIRE, "The hood goes up: a warning", 14, 300, {11: 215})
    s.beams(17, 1.0, "strike", Y, W, 2.4)
    s.icon(17, 3.0, "pungi", 1, SAFF, "The pungi speaks; the snake listens", 15, 290, {11: 190})
    s.haze(18, 0.7, "fan_swing", ("yellow", "red"), {8: 215})
    s.icon(18, 3.0, "camel", 0, SAFF, "A camel, parked in the sun", 16, 290, {11: 170})
    s.beams(19, 1.0, "caravan", Y, W, 2.4)
    s.icon(19, 3.0, "teapot", 0, ("yellow", "white"), "The teapot tips", 17, 285, {11: 110})
    s.icon(20, 0.8, "teapot", 1, ("yellow", "white"), "Tea, poured from a height", 17, 295, {11: 170})
    s.icon(20, 2.9, "necklace", 0, ("white", "yellow"), "A string of stones", 18, 280, {8: 195}, word=True)
    s.icon(21, 0.6, "tarboosh", 1, ("red", "yellow"), "The tarboosh again, in red", 18, 285, {8: 195})
    s.icon(21, 2.9, "sand_timer", 0, ("yellow", "white"), "Sand running through a glass", 19, 280, {8: 175})
    s.logo(22, 0.8, "knot_halo", ("yellow", "white"), {8: 200})
    s.icon(22, 2.9, "ear", 0, ("white", "yellow"), "An ear, close by", 20, 280, {11: 150})
    s.rise(23, 0.75, 1.25, lambda i: m.spec((m.BOX, m.DIAMOND, m.STAR8)[i % 3], color=(Y, R, W)[i % 3], rotate=(64, 232, 216)[i % 3], size=(110, 60, 0)[min(2, i // 2)]), "RISER: tiles laid faster and faster")


def _hook_one(s: Score) -> None:
    """Bars 24-31: the door, an eighth wider on every "little"."""
    W, Y, R = m.WHITE, m.GOLD, m.RED

    def door(n: int, line: int, inside: list, what: str, colors=("white", "yellow")):
        o = (n - 23) / 8
        s.pic(n, SUNG, f"The door, {n - 23} eighths open: {what}", inside + _draw(doorway(o), colors, 262, 0, -10), {11: 105}, line, "door")

    s.drop(24, ajar(Y, W, 0), 2.6, "OUT OF THE DARK: two leaves of light part in the middle of the room")
    s.lil_bit(24, 1, 1 / 8, 21)
    s.icon(25, LINE, "spice_scales", 0, SAFF, "Not much on the scales", 22, 285, {11: 150})
    door(25, 22, _lines([[[-15, 40], [0, 66], [15, 40], [0, 14], [-15, 40]]], "red"), "one eye in the gap")
    s.beams(26, 1.0, "awning", Y, W, 2.4)
    s.lil_bit(26, 2, 3 / 8, 23)
    s.icon(27, LINE, "rooftops", 1, SAFF, "Rooftops, the windows lit", 24, 295, {11: 130})
    door(27, 24, _draw(snake(0, -90, 20, 0.6, True, False), ("yellow", "red"), 175, 0, -60), "the snake looks out")
    s.icon(28, 0.7, "drape", 1, SAFF, "A curtain, drawn a little", 25, 290, {11: 150})
    s.lil_bit(28, 3, 5 / 8, 25)
    s.beams(29, 1.0, "scales", Y, R, 2.4)
    door(29, 26, _draw(_lantern(1), ("yellow", "red"), 105, 0, -20), "a lit lantern")
    s.icon(30, LINE, "two_snakes", 0, ("yellow", "red"), "Two snakes, not quite touching", 27, 280, {11: 150})
    s.lil_bit(30, 4, 7 / 8, 27)
    s.icon(31, 0.7, "honey", 1, SAFF, "Honey off the dipper", 28, 280, {11: 130})
    door(31, 28, brand.knot("yellow", size=150, y=-30, budget=46), "wide open, and the A-Knot inside")


def _verse_two(s: Score) -> None:
    """Bars 32-47: water and green; a picture as the line starts and its next step on the long rhyme. The second bass at 40."""
    W, C, V, Y = m.WHITE, m.CYAN, m.GREEN, m.GOLD
    s.icon(32, 0.8, "goblet_drum", 0, WATER, "A goblet drum", 29, 280, {11: 150})
    s.icon(32, 2.9, "goblet_drum", 1, ("green", "white"), "It rings", 29, 295, {11: 200})
    s.icon(33, 0.8, "fountain", 0, ("white", "green"), "A fountain, its water leaning one way", 30, 285, {11: 160})
    s.icon(33, 2.9, "fountain", 1, ("white", "cyan"), "And now the other way", 30, 295, {11: 170}, word=True)
    s.icon(34, 0.4, "basket", 1, WATER, "Two eyes, low under the lid", 31, 300, {11: 120})
    s.beams(34, 2.2, "ripple", V, C, 2.2)
    s.icon(35, 0.4, "purse", 0, ("green", "yellow"), "A purse on a string", 32, 270, {8: 170})
    s.icon(35, 2.9, "purse", 1, ("green", "yellow"), "It has swollen, and spills", 32, 300, {11: 170})
    s.icon(36, 0.6, "necklace", 1, ("white", "cyan"), "Cold stones on a string", 33, 285, {8: 165})
    s.icon(36, 2.9, "snowflake", 1, ("white", "cyan"), "Frost", 33, 285, {6: 185}, word=True)
    s.icon(37, 0.6, "camel", 1, ("green", "white"), "The camel trots over", 34, 290, {11: 160})
    s.beams(37, 2.45, "caravan", V, W, 2, 1)
    s.icon(38, 0.4, "bread", 0, ("white", "green"), "Warm loaves on a tray", 35, 285, {11: 130})
    s.icon(38, 2.7, "bread", 1, ("white", "yellow"), "More loaves; word gets about", 35, 295, {11: 150})
    s.icon(39, 0.6, "dhow", 0, WATER, "A boat, and nobody it needs to save", 36, 285, {11: 180})
    # the second bass
    s.drop(40, _hit(V, W, C), 1.5, "DROP: the second bass again, green")
    s.icon(40, 1.5, "chain", 1, ("white", "green"), "A chain lets go", 37, 300, {7: 190, 11: 130})
    s.icon(40, 3.0, "first", 0, ("green", "white"), "Number one, on a tile", 38, 290, {11: 150})
    s.haze(41, 0.7, "three_planes", ("green", "white"), {8: 220})
    s.icon(41, 3.0, "lantern", 0, ("cyan", "white"), "A lantern, turned down", 39, 280, {8: 160})
    s.icon(42, 0.8, "lantern", 1, ("white", "yellow"), "Turned up", 39, 300, {8: 200})
    dancers = [p for x, k, c in ((-205, 0, ("green", "white")), (0, 2, ("white", "green")), (205, 1, ("green", "white"))) for p in icons.icon("souk_cobra", k, c, 215, x, -20)]
    s.pic(42, 2.9, "Three snakes: the floor is full", dancers, {11: 215}, 40, "icon:souk_cobra")
    s.beams(43, 1.0, "tiles", V, W, 1.9)
    s.icon(43, 2.9, "tambourine", 1, ("green", "white"), "The tambourine, harder", 41, 300, {6: 235})
    s.beams(44, 1.0, "jingle", V, W, 1.9, 1)
    s.icon(44, 2.9, "camel", 0, ("white", "green"), "The camel, walking backwards", 42, 290, {11: 170}, mirror=True)
    s.logo(45, 0.8, "knot_target", ("green", "white"), {8: 205})
    s.icon(45, 2.9, "ear", 0, ("green", "white"), "The ear, closer still", 43, 300, {11: 170})
    s.beams(46, 0.6, "sway", V, W, 3, 1, "A fan of light sways with the reed")
    s.icon(47, 0.1, "goblet_drum", 1, ("green", "white"), "The drum, as loud as it goes", 44, 310, {11: 215}, word=True)


def _hook_two(s: Score) -> None:
    """Bars 48-55: the snake, an eighth taller on every "little"."""
    W, C, V = m.WHITE, m.CYAN, m.GREEN

    def rise(n: int, line: int, extra: tuple = (), what: str = "", colors=("cyan", "white"), motion_=None):
        r = (n - 47) / 8
        s.pic(n, SUNG, f"The snake, {n - 47} eighths of its height{what}", _draw(charm(r, (0, 12, -12)[n % 3], r > 0.3), colors, 320, 0, 10) + list(extra), motion_ or {11: 160}, line, "snake")

    s.drop(48, uncoil(C, W, 0), 2.6, "OUT OF THE DARK: a coil, and something standing up out of it")
    rise(48, 45, what=": two eyes under the lid", motion_={11: 130})
    s.icon(49, LINE, "spice_scales", 1, TURQ, "Not much on the scales, this side either", 46, 285, {11: 150})
    s.lil_bit(49, 5, 2 / 8 + 0.06, 46)
    s.beams(50, 1.0, "arcade", C, W, 2.4, 1)
    rise(50, 47)
    s.icon(51, LINE, "keyhole", 1, TURQ, "Through the keyhole: a lamp and a table", 48, 290, {11: 130})
    s.lil_bit(51, 6, 4 / 8, 48)
    s.beams(52, 1.0, "awning", C, W, 2.4, 1)
    rise(52, 49)
    s.icon(53, LINE, "drape", 0, TURQ, "The curtain, shut again", 50, 285, {11: 130})
    s.lil_bit(53, 7, 6 / 8, 50)
    s.icon(54, LINE, "two_snakes", 1, TURQ, "Two snakes nose to nose", 51, 285, {11: 150})
    rise(54, 51)
    s.icon(55, 0.7, "honey", 1, TURQ, "Honey off the dipper", 52, 280, {11: 130})
    rise(55, 52, m.rays_round(10, "green", 262, 330), ": all of it, hood spread, in a ring of rays")


def _lights_out(s: Score) -> None:
    """Bars 56-63, haze and nothing else: a beam for each spoken line, a ring for each answer; then a rope of light."""
    W, C, B = m.WHITE, m.CYAN, m.BLUE
    s.haze(56, 0.6, "light_sheet_sweep", ("cyan",))
    s.beams(56, ANSWER, "answer", C, W, 1.8, 0)
    s.haze(57, 0.3, "gateway", ("blue", "cyan"))
    s.beams(57, ANSWER, "answer", C, W, 1.8, 1)
    s.haze(58, 0.3, "ladder_climb", ("blue", "cyan"), {8: 175, 11: 70})
    s.beams(58, ANSWER, "answer", C, W, 1.8, 2)
    s.haze(59, 0.3, "scissor_planes", ("cyan", "white"))
    s.beams(59, 2.4, "strike", C, W, 1.5, 1, "A laugh: fangs, shut and open")
    s.beams(60, 0, "uncoil", B, W, 4, 0, "The rope of light goes up by itself")
    s.haze(61, 0, "double_helix", ("blue", "cyan"), {8: 165})
    s.haze(61, 2.6, "searchlights", ("cyan", "white"), {8: 175})
    s.haze(62, 0.0, "corkscrew", ("cyan", "white"), {8: 195})
    s.rise(62, 2.4, 3.5, lambda i: m.spec((m.VLINE, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(C, B, W)[i % 3], rotate=(64, 226)[i % 2], zoom=(0, 200)[i % 2]), "RISER: one blade, a cross, a star, every colour held back")


def coloured(steps: list[tuple], stride: int = 1) -> list[tuple]:
    """A list with a colour a step: the peak only."""
    return [x if x is m.OFF else (x[0], x[1], {**x[2], "color": m.RAINBOW[i * stride % 7]}) for i, x in enumerate(steps)]


def _rainbow(s: Score) -> None:
    """Bars 64-71: the peak and the only rainbow. The words themselves, larger every time they are lettered."""
    s.drop(64, coloured(_hit(0, 0, 0) + [m.spec(m.PETALS, "arcs", rotate=240)]), 2.6, "DROP: the whole bazaar lights at once, every colour")
    grown = lambda n, line: s.lil_bit(n, 10 + (n - 64), (n - 63) / 8, line)
    grown(64, 57)
    s.run(65, 0.85, "rainbow", "The tiled floor, a colour a tile", coloured(tiles(0, 0), 2), 1.8)
    s.run(65, SUNG, "rainbow", "The jingles, a colour a disc", coloured(jingle(0, 0), 3), 2)
    s.run(66, 0.85, "rainbow", "Round and faster round, a colour a turn", coloured(whirl(0, 0), 3), 1.8)
    grown(66, 59)
    s.run(67, 0.85, "rainbow", "Snakeskin in every colour", coloured(scales(0, 0), 2), 1.8)
    trio = [p for x, k, i in ((-205, 0, 0), (0, 3, 2), (205, 1, 4)) for p in icons.icon("souk_cobra", k, (SIX[i], SIX[i + 1]), 225, x, -10)]
    s.pic(67, SUNG, "Three snakes dancing, every colour", trio, {11: 225}, 60, "icon:souk_cobra")
    s.logo(68, 0.85, "knot_rainbow", SIX, {7: 175, 8: 230})
    grown(68, 61)
    s.run(69, 0.85, "rainbow", "The awning in every colour", coloured(awning(0, 0, 1), 2), 1.8)
    door = icons.render(doorway(1), SIX, 235, 0, -30, each=True) + m.radial(16, SIX, 330, 262) + _draw(_two_snakes(1), ("red", "yellow"), 92, 0, -40)
    s.pic(69, SUNG, "The door wide open, a heart of snakes in it, light pouring out", door, {8: 225}, 62, "door")
    s.run(70, 0.85, "rainbow", "The snake strikes, a colour a strike", coloured(strike(0, 0), 3), 1.8)
    grown(70, 63)
    s.run(71, 0.85, "rainbow", "The whole floor turning, a colour a star", coloured(tiles(0, 0)[2:] + whirl(0, 0)[1:4], 3), 1.8)
    grown(71, 64)


def _hook_four(s: Score) -> None:
    """Bars 72-79: eight lanterns, and on every "little" one goes out."""
    W, C, Y = m.WHITE, m.CYAN, m.GOLD

    def string(n: int, line: int, words: bool = False):
        lit = 79 - n
        extra = lil_bit(9, (n - 72) / 7)[0] if words else []
        s.pic(n, SUNG, f"Eight lanterns on a string, {lit} still lit" + (", and THE TITLE'S TWO WORDS, smaller than last time" if words else ""), lantern_string(lit, 1 if words else 1.9) + extra, {11: 125 if words else 160}, line,
              "words:9" if words else "lanterns", OWN if words else None)

    s.beams(72, 1.0, "pendulum", Y, C, 2.4, 0)
    string(72, 65, True)
    s.icon(73, LINE, "spice_scales", 0, ("cyan", "yellow"), "The scales, put away", 66, 280, {11: 130})
    string(73, 66)
    s.beams(74, 1.0, "caravan", C, Y, 2.4, 0)
    string(74, 67, True)
    s.lil_bit(75, 8, 0, 68, LINE)
    string(75, 68)
    s.icon(76, LINE, "drape", 2, ("cyan", "yellow"), "The curtain tied back, a lamp behind it", 69, 285, {11: 130})
    string(76, 69)
    s.beams(77, 1.0, "arcade", C, Y, 2.4, 0)
    string(77, 70, True)
    s.icon(78, LINE, "two_snakes", 0, ("cyan", "white"), "Two snakes, saying good night", 71, 280, {11: 130})
    string(78, 71)
    s.icon(79, 0.7, "lantern", 1, ("cyan", "yellow"), "The last lantern", 72, 290, {11: 130})
    string(79, 72)


def _shutting(s: Score) -> None:
    """Bars 80-92: the reed alone, the thanks, then the bass once more under the fade."""
    W, C, Y = m.WHITE, m.CYAN, m.GOLD
    s.builtin(80, 1)
    board = _lines([_rect(332, 150), [[-250, 150], [-250, 300]], [[250, 150], [250, 300]], [[-330, 300], [330, 300]]], "cyan")
    s.pic(82, 1.0, f"Credit: {ARTIST.upper()} on a shop sign", slant(ARTIST.upper(), ("yellow", "white"), 190, 285, 74) + board, {11: 115}, None, "credit", ARTIST.upper())
    s.logo(84, 0, "knot_gradient", ("yellow", "white"), {11: 150})
    s.builtin(85)
    title = slant("JUST A", ("white",), 130, 215, 56, 0, 112) + slant(OWN, ("yellow",), 170, 285, 48, 0, -88) + _lines([[[-300, -215], [-200, -232], [-100, -215], [0, -232], [100, -215], [200, -232], [300, -215]]], "cyan")
    s.pic(87, 0.6, f"The title: {TITLE.upper()}", title, {11: 118}, None, "title", TITLE.upper())
    s.pic(89, 0.0, "The snake sinks, half its height", _draw(charm(0.55, -10, True), ("cyan", "white"), 300, 0, 10), {11: 130}, None, "snake")
    s.pic(89, 2.4, "Two eyes, and the lid", _draw(charm(0.14), ("cyan", "white"), 300, 0, 10), {11: 110}, None, "snake")
    s.icon(90, 0.8, "basket", 0, ("cyan", "white"), "The basket, shut", None, 290, {11: 80})
    s.run(90, 3.0, "crack", "ONE upright blade of light: the door, open a crack", [m.spec(m.VLINE, color=C, rotate=64, wave=140, hmove=150)], 4)
    s.dark(bar(END), "dark")


SCORE = ((_opening, 0), (_sung_opening, 20), (_verse_one, 30), (_hook_one, 20), (_verse_two, 30), (_hook_two, 20), (_lights_out, 0), (_rainbow, 0), (_hook_four, 0), (_shutting, 0))


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score(slots(lyrics)[0])
    for section, drive in SCORE:
        s.drive = drive
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 190, cols: int = 10) -> str:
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
