"""Goldie, A$AP Rocky: one night at a goldsmith's bench, and the goldfish in the water bucket who ends up wearing the crown.

    .venv/bin/python -m shows.tracks.goldie             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.goldie --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.goldie --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.goldie --sheet out.png [first bar, last bar]   every frame, drawn from the cues

WHAT WAS MEASURED, on this file (192.067 s decoded, the same as the row)
  Tempo    Combs over the snare and the hats fit 163.996, which is 82.00 BPM counted in double time. The kick alone fits 102.5, a false
           one: it falls every third sixteenth (below). Hook 1 laid over hooks 2 and 3 is late by 70.243 and 140.486 s: exactly 24 and
           48 bars of 2.92683 s, so there is no drift. The two-bar loop of the outro repeats after 5.8535 s, two bars to the tick.
  Bar one  The snare is on beats 2 and 4, 1 ms from this grid. The sub comes in on bars 8, 32 and 34 and leaves on 24 and 48; every
           section is 8 or 16 bars from those. So bar n starts at 3.017 + 2.92683 n and one bar of intro goes before bar 0.
  Kicks    Verses: sixteenths 0, 3, 6, 9, 12 and 15 of the bar (VERSE). Hooks and outro: 0, 2, 7, 10, 12 and 15 (HOOK). The lists here
           light up on those and go black between them (`struck`): gold, then a gap.
  Holes    Sub out in bars -1 to 7, 23 to 31, 47 to 55 and after; and for the last two beats of bars 19, 33 and 39. The loudest bars
           of the song are 40 to 46, after the last of those holes: that is where the rainbow is, not in the last hook, which has no bass.
  Voice    The loop was taken off the spectrogram (the outro is the hook's loop with nobody on it) and the rises in what is left are the
           syllables. One line a bar all the way: it starts on beat 3.6 to 3.9 of the bar before and its rhyme falls on beat 3.1 (3.2 in
           the hooks), beats counted from 0. The .lrc says the same to about a quarter of a beat. Where a word falls INSIDE a line was
           read off the syllables and is good to about half a beat.

  bars     what is heard                      what is seen
  -1       drums, the slowed voice            a torch is lit
  0-7      HOOK 1, no sub                     THE MELT, gold and red: bread for ingots, a grin of gold teeth, gold leaf, painted toes, a vice, a
                                              polishing wheel, a hat and a guitar, a bar held overhead. The lights go off on the word that says so
  8-23     VERSE 1, sub                       DROP: THE POUR. The title in an ingot. A thing off the bench for every line: a boot with no
                                              laces, a crate, an ace, the scales, a car in its mould, the loupe, rivets, a hallmark, the
                                              hammer, a crew in a ring, a scowling mask, a signet, zigzags. 23, bass out: the broom, then dark
  24-31    HOOK 2, no sub                     THE DRAW BENCH: BEAMS ONLY, for the haze. One gold wire; two; twisted; coiled; linked; beaten into a
                                              sheet; strung; fanned out. No picture and no word. Dark on the same word
  32-39    VERSE 2, sub                       DROP. Fumes, a gold pig, a running tap, THE GOLDFISH in a tank on wheels, a chain with the A-Knot on
                                              it, a red-soled loafer, a mink, a rolling mill, bellows, a goblet. Dark in the hole
  40-47    VERSE 2, loudest                   PEAK (haze sweep), THE ONLY RAINBOW: the stones are set. A street, a tower in space, the title in six
                                              stones, a coin bitten, a brilliant turning, the mask smiling, and she jumps (built-in fish)
  48-55    HOOK 3, no sub                     THE FINISHED PIECE, gold and white: the pictures of hook 1 once more, polished. Dark on the word
  56-62    the hook's loop, a few held notes  THE SHOP WINDOW: polish dust (built-in), the title, A$AP ROCKY, the goldfish in her crown
  63-64    one line left over, then nothing   she blows a bubble; it bursts on the word; dark as the sound stops

THE MOTIF is the pour: a thread of light comes down, a splash opens under it. It is gold in bar 8, white in bar 32, every colour in bar 40.
THE LEAD is the goldfish, whose name is the title. One eye looks back through the loupe in bar 14, then the tank (35), the jump (44), the crown (62).
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints it four ways: an ingot, a row of lamps, six stones, a shop sign.
COLOUR: gold, white, and black gaps. Red is heat, or a sole. All six only in PEAK to PEAK_END.
KEPT OFF THE WALL: the page's drugs, guns, sex and slurs become the bench: a hammer, bellows, a rolling mill, a zigzag cut with a graver, a tank of
the kind that holds water. Makers' names become the things they make. No size pulse anywhere.
WORDS: nothing on the wall comes from the page. The page and its timings are only used to check that a line has its picture, so the show is
the same with and without it. GOLD, 24K and the title are the show's own.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "Goldie"
ARTIST = "A$AP Rocky"
AUDIO = "music/goldie.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "goldie-lyrics.txt"
DURATION = 192.067

BPM = 82.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 3.017
END = 64.2                                    # where the sound stops, in bars
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
POP = 2.62                                    # the beat of a hook's last bar on which the lights go off: the word for it is sung there
RHYME = 3.1                                   # the beat every line's last word falls on
G = m.Grid(BPM)
VERSE = (0, 3, 6, 9, 12, 15)                  # the kick, in sixteenths of a bar
HOOK = (0, 2, 7, 10, 12, 15)

SECTIONS = ((-2, "intro: the torch"), (0, "hook 1: the melt"), (8, "verse 1: the pour"), (16, "verse 1: the hallmark"), (23, "sweeping up"),
            (24, "hook 2: the draw bench"), (32, "verse 2: the goldfish"), (39, "the hole"), (40, "verse 2: RAINBOW, the stones"), (47, "sweeping up"),
            (48, "hook 3: the finished piece"), (56, "outro: the shop window"), (63, "the bubble"))
DROPS = (8, 32, 40)                           # the bars the sub falls into
PEAK, PEAK_END = 40, 48
_seeded = random.Random("goldie")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # the drops with a haze sweep between the pictures: the last
BUILTINS = {44.125: "prog:animation_a:21", 56: "prog:animation_a:0"}       # a leaping fish, a trail of sparkles: two bars each
WORD, LEAD = "GOLDIE", "A$AP ROCKY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
GILT, WHITE_HOT, HEAT, EMBER = ("yellow", "white"), ("white", "yellow"), ("yellow", "red"), ("red", "yellow")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  sweeping up' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((-1, 0.95),
          *[(n - 1, b) for n, b in enumerate((3.38, 3.66, 3.7, 3.66, 3.7, 3.7, 3.7, 3.76))],
          *[(n - 1, b) for n, b in enumerate((3.76, 3.84, 3.84, 3.82, 3.85, 3.77, 3.7, 3.6, 3.59, 3.88, 3.41, 3.56, 3.64, 3.75, 3.55, 3.57), 8)],
          *[(n - 1, b) for n, b in enumerate((3.59, 3.66, 3.7, 3.66, 3.7, 3.7, 3.7, 3.76), 24)],
          *[(n - 1, b) for n, b in enumerate((3.76, 3.8, 3.75, 3.55, 3.54, 3.59, 3.55, 3.56, 3.59, 3.75, 3.75, 3.62, 3.52, 3.55, 3.56, 3.56), 32)],
          *[(n - 1, b) for n, b in enumerate((3.59, 3.66, 3.7, 3.66, 3.7, 3.7, 3.7, 3.76), 48)],
          (56, 1.4), (58, 1.2), (60, 1.3), (62, 1.2), (62, 3.76))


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


def slot_report(lyrics: str | None = None) -> str:
    """Which bar, beat and time each line is sung at, and how long it is. The words are never printed."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {math.floor(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail or its light -----------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rays(x: float, y: float, degs, a: float, b: float) -> list:
    return [(1, _ray(x, y, d, a, b)) for d in degs]


def _glint(x: float, y: float, r: float = 16) -> list:
    return [(1, [[x - r, y], [x + r, y]]), (1, [[x, y - r * 1.4], [x, y + r * 1.4]])]


def _torch(k: int = 0) -> list:
    """A jeweller's torch: 0 a small flame, 1 a long one."""
    flame = ([[-14, 10], [-34, 34], [-30, 56], [-12, 40], [0, 24]], [[-14, 10], [-58, 44], [-84, 92], [-34, 74], [0, 24]])[k % 2]
    return [(0, [[-14, 10], [0, 24], [50, -26], [66, -22], [96, -70], [76, -92], [42, -46], [36, -40], [-14, 10]]), (1, flame),
            (1, [[-22, 24], [-34, 42]] if k % 2 == 0 else [[-24, 28], [-56, 66]])]


def _loaf(k: int = 0) -> list:
    """Dough in a tin: 0 rising, 1 it is an ingot that comes out, 2 three of them stacked and shining."""
    if k % 3 == 2:
        one = lambda x, y: [(0, [[x - 44, y - 22], [x - 32, y + 20], [x + 32, y + 20], [x + 44, y - 22], [x - 44, y - 22]])]
        return one(-48, -50) + one(48, -50) + one(0, 0) + _rays(0, 34, (50, 90, 130), 12, 52)
    tin = [(0, [[-84, -8], [-70, -74], [70, -74], [84, -8], [-84, -8]])]
    if k % 3:
        return tin + [(0, [[-60, 14], [-46, 62], [46, 62], [60, 14], [-60, 14]]), (1, [[-34, 30], [34, 30]]), *_rays(0, 66, (60, 90, 120), 10, 34)]
    return tin + [(0, [[-78, -8], [-90, 26], [-60, 56], [0, 66], [60, 56], [90, 26], [78, -8]]), (1, [[-44, 50], [-34, 20]]), (1, [[0, 58], [6, 26]]), (1, [[42, 54], [46, 24]])]


def _grin(k: int = 0) -> list:
    """A grin with a gold plate over the teeth: 0 the plate, 1 a glint on one side, 2 a glint on the other."""
    lips = [[-98, 24], [-52, 50], [-18, 40], [0, 46], [18, 40], [52, 50], [98, 24], [62, -34], [0, -58], [-62, -34], [-98, 24]]
    out = [(1, lips), (0, [[-72, 20], [0, 26], [72, 20], [48, -20], [0, -36], [-48, -20], [-72, 20]]), (0, [[-62, 0], [0, -4], [62, 0]])]
    out += [(0, [[x, 24], [x * 0.82, -26]]) for x in (-44, -15, 15, 44)]
    return out + (_glint(-58, 58, 22) if k % 3 == 1 else _glint(62, 58, 26) + _glint(-74, -30, 13) if k % 3 == 2 else [])


def _swag(k: int = 0) -> list:
    """The ornament a goldsmith calls a swag: a cloth hung from two rings, its tassels swinging the other way at the second step."""
    s = (-9, 9)[k % 2]
    dip = lambda d: [[-70 + 140 * i / 8, 52 - d * math.sin(math.pi * i / 8)] for i in range(9)]
    return [(0, dip(56)), (0, dip(92)), (1, dip(24)), *[(1, _arc(x, 62, 12, 12, 90, 450, 6)) for x in (-70, 70)],
            *[(0, [[x, 50], [x + s, -30], [x + s - 10, -62], [x + s + 10, -62], [x + s, -30]]) for x in (-80, 80)]]


def _leaf(k: int = 0) -> list:
    """Gold leaf lifting off its booklet: 0 a corner, 1 half way, 2 floating free."""
    book = [(1, _rect(84, 12, 0, -80)), (1, [[-84, -80], [84, -80]])]
    sheet = ([[-70, -62], [60, -62], [88, -20], [60, 20], [30, -36], [-70, -62]], [[-70, -62], [-10, -52], [50, -10], [70, 60], [10, 64], [-30, 10], [-70, -62]],
             [[-62, 2], [-24, 30], [20, 14], [66, 40], [50, 84], [10, 62], [-34, 80], [-76, 50], [-62, 2]])[k % 3]
    fold = ([[30, -36], [88, -20]], [[-30, 10], [50, -10]], [[-24, 30], [-34, 80]])[k % 3]
    return book + [(0, sheet), (0, fold)] + ([(1, [[x, -56], [x + 6, -30]]) for x in (-40, 0, 40)] if k % 3 == 2 else [])


def _toes(k: int = 0) -> list:
    """The sole of a foot, five toes: 0 bare, 1 a signature across it, and a ring on the big one."""
    sole = [[-34, 24], [-44, -6], [-24, -44], [-30, -78], [-8, -96], [18, -88], [26, -60], [28, -20], [44, 8], [36, 32], [-34, 24]]
    out = [(0, sole), *[(0, _arc(x, y, r, r * 1.25, 90, 450, 6)) for x, y, r in ((-34, 58, 17), (-7, 62, 11), (13, 58, 10), (31, 51, 9), (47, 40, 8))]]
    return out + ([(1, [[-24, 0], [-14, 16], [-8, -10], [2, 10], [8, -8], [18, 6], [34, -4]]), (1, [[-54, 44], [-16, 44]])] if k % 2 else [(1, [[-14, -72], [8, -72]])])


def _vice(k: int = 0) -> list:
    """A bench vice from the side, bolted to the bench: 0 jaws open, 1 shut on a ring, 2 shut tight."""
    g = (40, 22, 0)[k % 3]
    out = [(0, [[-70, -70], [-54, -40], [-54, 40], [-14, 40], [-14, 14], [-30, 6], [-30, -14], [30, -14], [30, -40], [16, -70]]), (0, [[-98, -70], [98, -70]]), (0, [[-98, -84], [98, -84]]),
           (0, [[-14 + g, -14], [-14 + g, 40], [18 + g, 40], [32 + g, 10], [32 + g, -14]]), (0, [[30, -27], [56 + g, -27]]),
           (1, [[56 + g, -58], [56 + g, 4]]), (1, [[-14, 40], [-14, 14]]), (1, [[-14 + g, 40], [-14 + g, 14]])]
    return out + ([(1, _arc(-3, 52, 20, 24, 90, 450, 9))] if k % 3 == 1 else _rays(-14, 46, (30, 65, 115, 150), 10, 40) if k % 3 == 2 else [])


def _buffer(k: int = 0) -> list:
    """A polishing wheel on its motor: 0 running, 1 a ring held to it and the sparks coming off."""
    t = 24 * (k % 2)
    out = [(0, _arc(-20, 14, 62, 62, 90, 450, 14)), (0, _arc(-20, 14, 16, 16, 90, 450, 6)), (0, [[-46, -46], [-60, -88], [30, -88], [8, -42]]),
           *[(1, _ray(-20, 14, a + t, 20, 54)) for a in (0, 72, 144, 216, 288)]]
    return out + ([(0, _arc(62, 2, 18, 18, 90, 450, 7)), *[(1, _ray(44, -10, d, 6, r)) for d, r in ((-30, 60), (-48, 74), (-66, 66), (-84, 50))]] if k % 2 else [(1, [[-86, 60], [-66, 78]])])


def _doming(k: int = 0) -> list:
    """A doming block: 0 a flat disc over the hollow, 1 the ball punch comes down and it is a dome."""
    block = [(0, [[-86, -88], [-86, -14], [-44, -14], [-30, -40], [0, -52], [30, -40], [44, -14], [86, -14], [86, -88], [-86, -88]])]
    if k % 2:
        return block + [(1, [[-36, -10], [-24, -30], [0, -40], [24, -30], [36, -10]]), (0, _arc(0, 0, 26, 26, 60, 480, 9)), (0, [[-9, 26], [-9, 92], [9, 92], [9, 26]]), *_rays(0, -6, (20, 160, 40, 140), 46, 82)]
    return block + [(1, [[-44, 2], [44, 2]]), (0, _arc(0, 50, 20, 20, 60, 480, 9)), (0, [[-9, 70], [-9, 100], [9, 100], [9, 70]])]


def _lifter(k: int = 0) -> list:
    """Somebody holding a gold bar over their head: 0 knees bent, 1 all the way up."""
    y = (-14, 8)[k % 2]
    ingot = [(0, [[-84, y + 48], [-70, y + 84], [70, y + 84], [84, y + 48], [-84, y + 48]])]
    legs = ([[-34, -92], [-44, -56], [0, -42], [44, -56], [34, -92]], [[-30, -92], [0, -30], [30, -92]])[k % 2]
    return ingot + [(1, _arc(0, y + 20, 14, 15, 90, 450, 7)), (1, [[-46, y + 48], [-40, y + 8], [0, y - 2], [40, y + 8], [46, y + 48]]), (1, [[0, y - 2], legs[1 if k % 2 else 2]]), (1, legs)] + \
        (_rays(0, 66, (30, 150), 96, 112) if k % 2 else [])


def _slipon(k: int = 0) -> list:
    """A boot with no laces: 0 plain, 1 the tongue flopping open, two empty eyelets."""
    boot = [[-40, 88], [-42, 0], [-58, -44], [-58, -70], [86, -70], [90, -46], [70, -26], [30, -12], [14, 14], [12, 88], [-40, 88]]
    out = [(0, boot), (0, [[-58, -84], [88, -84], [86, -70]]), *[(1, _arc(-6, y, 5, 5, 90, 450, 4)) for y in (56, 30, 4)]]
    return out + ([(1, [[12, 88], [40, 96], [44, 40], [14, 14]])] if k % 2 else [(1, [[-40, 70], [12, 70]])])


def _loafer(k: int = 0) -> list:
    """A loafer with a coloured sole: 0 on the ground, 1 tipped up to show it."""
    shoe = [(0, [[-92, -30], [-88, 26], [-60, 40], [-30, 24], [10, 22], [44, 0], [88, -8], [96, -30], [-92, -30]]), (0, [[-60, 40], [-44, 6], [10, 22]]), (0, [[-2, 24], [10, -2], [36, 4]]),
            (1, [[-92, -36], [96, -36], [92, -48], [-40, -48], [-44, -70], [-92, -70], [-92, -36]]), (1, [[-90, -54], [-44, -54]]), (1, [[-38, -42], [92, -42]])]
    return _all(shoe, scale=(1, 0.95)[k % 2], turn=(0, 26)[k % 2]) + (_glint(-60, 66, 14) if k % 2 else [])


def _crate(k: int = 0) -> list:
    """A wooden case: 0 three bottles standing in it, 1 one of them lifted out."""
    y = (0, 26)[k % 2]
    neck = lambda x, d: (1, [[x - 14, 4], [x - 14, 26 + d], [x - 6, 44 + d], [x - 6, 74 + d], [x + 6, 74 + d], [x + 6, 44 + d], [x + 14, 26 + d], [x + 14, 4]])
    return [(0, _rect(88, 44, 0, -44)), (0, [[-88, -28], [88, -28]]), (0, [[-88, -58], [88, -58]]), (0, [[-60, 0], [-60, -88]]), (0, [[60, 0], [60, -88]]), neck(-46, 0), neck(0, y), neck(46, 0)]


def _ace(k: int = 0) -> list:
    """The ace of diamonds, cast: 0 one card, 1 a second one slides out behind it."""
    card = [(0, _rect(48, 72)), (1, [[0, 34], [24, 0], [0, -34], [-24, 0], [0, 34]]), (1, [[-40, 44], [-33, 64], [-26, 44]]), (1, [[-37, 51], [-29, 51]]), (1, [[40, -44], [33, -64], [26, -44]])]
    if k % 2:
        return _all(card, turn=12, dx=-18) + [(0, [[24, 80], [78, 62], [40, -74], [2, -62]]), (1, [[58, 16], [66, 0], [54, -12]])]
    return card + _rays(0, 0, (30, 150, 210, 330), 62, 92)


def _assay(k: int = 0) -> list:
    """The assay scales, an ingot against a brass weight: 0 the weight wins, 1 the ingot does, by a long way."""
    t = (20, -26)[k % 2]
    a, b = _ray(0, 58, 180 + t, 0, 78)[1], _ray(0, 58, t, 0, 78)[1]
    pan = lambda p: [(0, [[p[0], p[1]], [p[0] - 28, p[1] - 56], [p[0] + 28, p[1] - 56], [p[0], p[1]]]), (0, _arc(p[0], p[1] - 56, 28, 15, 180, 360, 5))]
    ingot = (1, [[a[0] - 20, a[1] - 54], [a[0] - 14, a[1] - 34], [a[0] + 14, a[1] - 34], [a[0] + 20, a[1] - 54]])
    weight = (1, [[b[0] - 12, b[1] - 54], [b[0] - 12, b[1] - 36], [b[0] - 4, b[1] - 36], [b[0], b[1] - 24], [b[0] + 4, b[1] - 36], [b[0] + 12, b[1] - 36], [b[0] + 12, b[1] - 54]])
    return [(0, [a, b]), (0, [[0, 74], [0, -92]]), (0, [[-34, -92], [34, -92]]), *pan(a), *pan(b), ingot, weight]


def _cast_car(k: int = 0) -> list:
    """A car cast in a two-part mould: 0 the mould shut round it, 1 the halves apart and the car out."""
    car = [(1, [[-78, -18], [-74, 6], [-40, 12], [-18, 32], [22, 32], [44, 10], [76, 2], [80, -18], [-78, -18]]), (1, _arc(-44, -20, 15, 15, 0, 360, 7)), (1, _arc(46, -20, 15, 15, 0, 360, 7))]
    d = (6, 40)[k % 2]
    top = [(0, [[-98, d + 6], [-98, d + 50], [-14, d + 50], [-8, d + 38], [8, d + 38], [14, d + 50], [98, d + 50], [98, d + 6]])]
    low = [(0, [[-98, -d - 6], [-98, -d - 50], [98, -d - 50], [98, -d - 6]])]
    return top + _all(car, scale=(0.9, 1.0)[k % 2], dy=(4, 0)[k % 2]) + low + ([] if k % 2 else [(0, [[-98, 0], [-84, 0]]), (0, [[84, 0], [98, 0]])])


def _loupe(k: int = 0) -> list:
    """A jeweller's loupe: 0 a stone under it, 1 an eye, 2 a fish's eye that looks back."""
    out = [(0, _arc(-14, 14, 66, 66, 90, 450, 16)), (0, [[32, -34], [84, -86]]), (0, [[42, -26], [92, -76], [84, -86]])]
    if k % 3 == 1:
        return out + [(1, [[-62, 14], [-38, 38], [-14, 44], [10, 38], [34, 14], [10, -8], [-14, -14], [-38, -8], [-62, 14]]), (1, _arc(-14, 15, 15, 15, 90, 450, 8))]
    if k % 3 == 2:
        return out + [(1, _arc(-22, 20, 24, 24, 90, 450, 10)), (1, _arc(-28, 22, 8, 8, 90, 450, 5)), (1, [[18, 58], [6, 14], [22, -30]]), (1, _arc(-66, 78, 8, 8, 90, 450, 6)), (1, _arc(-46, 94, 5, 5, 90, 450, 5))]
    return out + [(1, [[-48, 26], [-32, 42], [4, 42], [20, 26], [-14, -20], [-48, 26], [20, 26]]), (1, [[-26, 26], [-14, -20], [-2, 26]])]


def _rivets(k: int = 0) -> list:
    """A pair of jeans with gold rivets: 0 as they come, 1 the rivets catching the light."""
    out = [(1, [[-46, 86], [46, 86], [50, 40], [56, -90], [14, -90], [0, 16], [-14, -90], [-56, -90], [-50, 40], [-46, 86]]), (1, [[-48, 70], [48, 70]]), (1, [[-46, 52], [-26, 46], [-22, 70]]), (1, [[46, 52], [26, 46], [22, 70]])]
    return out + [(0, _arc(x, y, 6, 6, 90, 450, 5)) for x, y in ((-46, 58), (-22, 60), (22, 60), (46, 58))] + ([(0, _ray(s * 50, 60, d if s > 0 else 180 - d, 12, 40)) for s in (-1, 1) for d in (35, 0, -35)] if k % 2 else [])


def _bands(k: int = 0) -> list:
    """Three rings in a row, only one of them the real thing: 0 a stone on the middle one, 1 the stone shines."""
    out = [(1, _arc(x, -20, 26, 26, 90, 450, 9)) for x in (-72, 72)] + [(0, _arc(0, -20, 40, 40, 90, 450, 13)), (0, _arc(0, -20, 30, 30, 90, 450, 11)), (0, [[0, 20], [-24, 42], [-12, 56], [12, 56], [24, 42], [0, 20]])]
    return out + (_rays(0, 40, (20, 55, 90, 125, 160), 30, 56) if k % 2 else [(0, [[-24, 42], [24, 42]])])


def _hammer(k: int = 0) -> list:
    """A ball hammer over an anvil: 0 raised, 1 it lands."""
    anvil = [(0, [[-96, -14], [-60, -34], [-24, -40], [-30, -70], [-50, -90], [50, -90], [30, -70], [26, -40], [70, -30], [70, -14], [-96, -14]])]
    head = [(1, [[-15, -26], [15, -26], [12, 14], [-12, 14], [-15, -26]]), (1, _arc(0, 24, 13, 11, -40, 220, 6)), (1, [[14, -4], [96, -4], [96, 6], [13, 6]])]
    if k % 2:
        return anvil + _all(head, dx=-8, dy=16) + [(0, _ray(-8, -12, d, 24, 62)) for d in (150, 170, 128)]
    return anvil + _all(head, turn=42, dx=-20, dy=56)


def _crew(k: int = 0) -> list:
    """Inside a wide gold ring: 0 one figure, 1 the same one three times over, 2 a whole crew."""
    out = [(0, _arc(0, 0, 97, 80, 90, 450, 18)), (0, _arc(0, 0, 86, 68, 90, 450, 16))] if k % 3 != 2 else [(0, _arc(0, 0, 98, 86, 90, 450, 14))]
    one = lambda x, s, y=0.0: [(1, _arc(x, y + 34 * s, 11 * s, 12 * s, 90, 450, 6)), (1, [[x - 20 * s, y - 12 * s], [x, y + 16 * s], [x + 20 * s, y - 12 * s]]), (1, [[x - 14 * s, y - 56 * s], [x, y - 14 * s], [x + 14 * s, y - 56 * s]]), (1, [[x, y + 20 * s], [x, y - 14 * s]])]
    if k % 3 == 1:                              # the outer ring alone, so that three whole figures stay under the kit's 70 points
        out = [(0, _arc(0, 0, 97, 80, 90, 450, 16))]
    if k % 3 == 0:
        return out + one(0, 0.95)
    return out + one(0, 0.95) + one(-46, 0.62) + one(46, 0.62) if k % 3 == 1 else out + [p for x, s in ((-62, 0.62), (-32, 0.8), (0, 0.95), (32, 0.8), (62, 0.62)) for p in (one(x, s)[0], (1, [[x - 15 * s, -44 * s], [x - 13 * s, 12 * s], [x + 13 * s, 12 * s], [x + 15 * s, -44 * s]]))]


def _mask(k: int = 0) -> list:
    """A gold mask: 0 it scowls, 1 it scowls harder, 2 it smiles."""
    k %= 3
    face = [(0, [[-66, 70], [-74, 10], [-52, -52], [0, -92], [52, -52], [74, 10], [66, 70], [30, 86], [0, 78], [-30, 86], [-66, 70]])]
    if k == 2:
        return face + [(1, _arc(s * 30, 20, 18, 14, 0, 180, 5)) for s in (-1, 1)] + [(1, [[-40, -20], [-20, -44], [0, -52], [20, -44], [40, -20], [-40, -20]])] + _glint(-86, 78, 15)
    d = 8 * k
    return face + [(1, [[s * 52, 40 + d], [s * 14, 20], [s * 20, 8], [s * 46, 20 + d / 2], [s * 52, 40 + d]]) for s in (-1, 1)] + [(1, [[-34, -52 - d], [-16, -34], [16, -34], [34, -52 - d]]), (1, [[-6, 6], [0, -14], [6, 6]])]


def _signet(k: int = 0) -> list:
    """A signet ring with a letter cut in it: 0 the G, 1 the G struck out."""
    out = [(0, _arc(0, -36, 54, 54, 140, 400, 12)), (0, _arc(0, -36, 42, 42, 128, 412, 11)), (0, [[-58, 70], [-34, 90], [34, 90], [58, 70], [50, 8], [30, -6], [-30, -6], [-50, 8], [-58, 70]]),
           (1, [[24, 64], [10, 76], [-12, 74], [-24, 56], [-24, 32], [-10, 14], [12, 14], [24, 28], [24, 42], [6, 42]])]
    return out + ([(1, [[-76, -4], [80, 92]]), (1, [[-76, 92], [80, -4]])] if k % 2 else [])


def _zigzag(k: int = 0) -> list:
    """A graver cutting a zigzag into a plate: 0 half of it, 1 all the way across, 2 two rows."""
    k %= 3
    n = (4, 8, 8)[k]
    row = lambda y, h: [[-84 + 21 * i, y + (h if i % 2 else -h)] for i in range(n + 1)]
    x, y = row(0, 24)[-1]
    if k == 2:
        return [(0, _rect(98, 72)), (1, row(32, 22)), (1, row(-32, 22))]
    return [(0, _rect(98, 52)), (1, row(0, 24)), (0, [[x, y], [min(x + 16, 98), y + 26], [min(x + 50, 118), y + 88], [min(x + 34, 104), y + 94], [x + 4, y + 30], [x, y]])]


def _sweep(k: int = 0) -> list:
    """A bench broom and the filings: 0 before the stroke, 1 after it, the dust flying."""
    broom = [(0, [[10, 100], [0, 6]]), (0, [[-26, 6], [26, 6], [36, -48], [-36, -48], [-26, 6]]), (0, [[-14, 4], [-18, -48]]), (0, [[14, 4], [18, -48]])]
    s = (1, -1)[k % 2]
    dust = [(1, [[s * x, y], [s * (x + 10), y + 8]]) for x, y in ((48, -48), (66, -56), (58, -30), (82, -40), (76, -16), (94, -22))]
    return _all(broom, turn=(14, -16)[k % 2], dx=(-16, 16)[k % 2]) + dust + [(1, [[-98, -64], [98, -64]])]


def _pickle(k: int = 0) -> list:
    """The pot of acid the work is cleaned in, and the smell of it: 0 three wisps, 1 leaning the other way."""
    s = (1, -1)[k % 2]
    wisp = lambda x: (1, [[x + s * 12 * math.sin(i * 1.3), 4 + 15 * i] for i in range(7)])
    return [(0, [[-62, -10], [-54, -78], [-36, -92], [36, -92], [54, -78], [62, -10], [-62, -10]]), (0, _arc(-76, -36, 14, 16, 60, 300, 5)), (0, _arc(76, -36, 14, 16, 120, -120, 5)), (1, [[-54, -28], [-26, -22], [0, -30], [26, -22], [54, -28]]), wisp(-34), wisp(0), wisp(34)]


def _pig(k: int = 0) -> list:
    """A gold pig to save in: 0 a coin over the slot, 1 it is in."""
    out = [(0, [[-76, 8], [-62, 36], [-26, 52], [24, 50], [44, 70], [54, 40], [72, 20], [92, 18], [92, -14], [70, -18], [50, -44], [48, -80], [22, -80], [20, -54], [-24, -54], [-26, -80], [-52, -80], [-54, -42], [-74, -18], [-76, 8]]),
           (0, [[-76, 4], [-92, 14], [-84, 26]]), (1, [[-18, 42], [14, 42]]), (1, _arc(56, 14, 5, 5, 90, 450, 4))]
    return out + ([(1, _arc(-2, 86, 18, 18, 90, 450, 8))] if k % 2 == 0 else [(1, [[-2, 44], [-2, 62]]), *_rays(-2, 62, (30, 60, 120, 150), 10, 34)])


def _tap(k: int = 0) -> list:
    """A tap over a basin: 0 it drips, 1 it runs gold."""
    out = [(1, [[-90, 30], [-20, 30], [6, 18], [10, -4], [-12, -4], [-18, 8], [-90, 8]]), (1, [[-48, 30], [-48, 52]]), (1, [[-74, 56], [-22, 56]]), (0, [[-60, -56], [-46, -92], [66, -92], [80, -56], [-60, -56]])]
    return out + ([(0, [[-8, -8], [-10, -56]]), (0, [[6, -8], [8, -56]]), (0, [[-34, -56], [-20, -40], [-8, -52]]), (0, [[6, -52], [20, -38], [36, -56]])] if k % 2 else [(0, [[-1, -12], [-10, -30], [-1, -38], [8, -30], [-1, -12]])])


def _fish(k: int = 0) -> list:
    """Goldie, a goldfish, swimming to the right: 0 and 1 a flick of the tail, 2 up on her tail, leaping, 3 in a crown."""
    f = (10, -12, 14, 4)[k % 4]
    body = [(0, [[88, 2], [66, 28], [28, 44], [-14, 34], [-40, 8], [-68, 34 + f], [-96, 48 + f], [-82, 4 + f / 2], [-96, -42 + f], [-66, -28 + f], [-40, -4], [-14, -30], [28, -38], [66, -24], [88, 2]]),
            (0, [[36, 43], [10, 70], [-22, 58], [-14, 34]]), (0, [[10, -34], [-8, -56], [-24, -48]]), (1, _arc(58, 10, 8, 8, 90, 450, 6)), (1, [[38, 28], [30, 2], [38, -24]]), (1, [[12, 2], [-12, 12 + f / 2]]), (1, [[12, -6], [-14, -8 + f / 2]])]
    if k % 4 == 2:
        return _all(body, scale=0.86, turn=52, dy=14) + [(1, [[-70, -88], [-52, -66]]), (1, [[-44, -94], [-36, -72]]), (1, [[-94, -70], [-76, -54]])]
    if k % 4 == 3:
        return _all(body, scale=0.9, dy=-18) + [(1, [[38, 20], [32, 62], [48, 46], [60, 70], [70, 42], [86, 52], [74, 10]])]
    return body + [(1, _arc(98, 40 + 12 * (k % 2), 7, 7, 90, 450, 5))]


def _tank(k: int = 0) -> list:
    """A tank on wheels, the kind that holds water: 0 empty, rolling in, 1 the goldfish in it, 2 she looks the other way."""
    k %= 3
    out = [(1, [[-86, 62], [-86, -52], [86, -52], [86, 62]]), (1, [[-86, 40], [-43, 48], [0, 38], [43, 48], [86, 40]]), (0, _arc(-52, -72, 18, 18, 90, 450, 8)), (0, _arc(52, -72, 18, 18, 90, 450, 8))]
    if k == 0:
        return out + [(0, [[-104, y], [-92, y]]) for y in (30, 0, -30)] + [(1, _arc(x, y, 6, 6, 90, 450, 5)) for x, y in ((20, 0), (34, 20))]
    small = [(0, [[44, 0], [18, 20], [-14, 6], [-42, 24], [-42, -22], [-14, -4], [18, -18], [44, 0]]), (0, _arc(24, 5, 4, 4, 90, 450, 4))]
    return out + ([(r, [[-x, y - 6] for x, y in s]) for r, s in small] if k == 2 else _all(small, dy=-6))


def _links(k: int = 0) -> list:
    """Three heavy links, each through the next: 0 lying flat, 1 pulled tight, a glint."""
    d = (50, 56)[k % 2]
    link = lambda x, r: [(r, _arc(x, 0, 42, 30, 90, 450, 12)), (r, _arc(x, 0, 28, 17, 90, 450, 10))]
    return link(-d, 0) + link(d, 0) + [(1, _arc(0, 0, 36, 12, 90, 450, 10))] + (_glint(-d, 48, 14) + _glint(d, -48, 14) if k % 2 else [])


def _mink(k: int = 0) -> list:
    """A mink, long and low: 0 stretched out, 1 up in an arch."""
    if k % 2:
        back = [[96, 34], [84, 52], [66, 58], [44, 44], [30, 30], [6, 46], [-22, 42], [-42, 14], [-48, -20], [-70, -40], [-98, -30], [-72, -58], [-36, -52], [-34, -72], [-22, -72], [-18, -36], [4, 0], [26, -14], [34, -70], [46, -70], [46, -6], [66, 22], [96, 34]]
        return [(0, back), (1, _arc(76, 42, 4, 4, 90, 450, 4)), (1, [[58, 56], [58, 68], [68, 58]]), (1, [[96, 34], [104, 40]])]
    back = [[98, 8], [84, 26], [64, 30], [44, 18], [-30, 20], [-56, 6], [-98, 24], [-66, -16], [-44, -20], [-46, -52], [-34, -52], [-28, -20], [34, -20], [38, -52], [50, -52], [52, -12], [72, -2], [98, 8]]
    return [(0, back), (1, _arc(78, 16, 4, 4, 90, 450, 4)), (1, [[58, 28], [58, 42], [70, 30]]), (1, [[-20, 8], [30, 8]])]


def _mill(k: int = 0) -> list:
    """A rolling mill: a thick bar goes in, a long strip comes out; the rollers have turned at the second step."""
    t = (0, 45)[k % 2]
    wheel = lambda y: [(0, _arc(0, y, 34, 34, 90, 450, 12)), (0, _ray(0, y, t, -34, 34)), (0, _ray(0, y, t + 90, -34, 34))]
    return wheel(44) + wheel(-44) + [(1, _rect(24, 16, -70, 0)), (1, [[-34, 3], [96, 3]]), (1, [[96, -3], [-34, -3]]), (0, [[-46, -92], [46, -92]])] + ([(1, [[96, 3], [104, 14], [92, 18]])] if k % 2 else [])


def _bellows(k: int = 0) -> list:
    """Bellows at the forge: 0 drawn open, 1 squeezed shut, and the breath of it."""
    h = (58, 20)[k % 2]
    out = [(0, [[-60, h], [38, 8], [38, -8], [-60, -h], [-60, h]]), (0, [[-60, h], [-98, h + 6]]), (0, [[-60, -h], [-98, -h - 6]]), (0, [[38, 6], [62, 3], [62, -3], [38, -6]]), *[(0, [[x, h * (38 - x) / 98 + 4], [x - 8, 0], [x, -h * (38 - x) / 98 - 4]]) for x in (-36, -10)]]
    return out + ([(1, [[70, 0], [104, 0]]), (1, [[70, 8], [98, 30]]), (1, [[70, -8], [98, -30]]), (1, [[74, 4], [106, 16]]), (1, [[74, -4], [106, -16]])] if k % 2 else [(1, [[70, 0], [84, 0]])])


def _tower(k: int = 0) -> list:
    """A block of flats out in space, a ringed planet beside it: 0 its lights on one side, 1 on the other."""
    out = [(0, [[-88, -92], [-88, 56], [-60, 56], [-60, 78], [-14, 78], [-14, 56], [14, 56], [14, -92], [-88, -92]]), (0, [[-37, 78], [-37, 98]]), (0, _arc(64, 34, 24, 24, 90, 450, 9)),
           (1, [[28, 16], [44, 20], [84, 42], [102, 54], [88, 52]])]
    lit = [(x, y) for i, y in enumerate((34, 2, -30, -62)) for j, x in enumerate((-68, -37, -6)) if (i + j + k) % 2]
    return out + [(1, _rect(7, 8, x, y)) for x, y in lit[:5]] + _glint((66, 40)[k % 2], -40, 12)


def _brilliant(k: int = 0) -> list:
    """A brilliant from above: 0 its eight facets, 1 a sixteenth of a turn on."""
    t = 22.5 * (k % 2)
    at = lambda r, a: [r * math.cos(math.radians(a + t)), r * math.sin(math.radians(a + t))]
    star = [at((44, 70)[i % 2], 22.5 * i) for i in range(17)]
    return [(0, [at(98, 45 * i) for i in range(9)]), (1, [at(44, 45 * i) for i in range(9)]), (1, star), *[(0, [at(98, 45 * i), at(70, 45 * i + 22.5), at(98, 45 * i + 45)]) for i in range(8)]]


def _bubble(k: int = 0) -> list:
    """The goldfish and a bubble: 0 a small one, 1 a big one, 2 it has burst."""
    k %= 3
    her = _all(_fish(1)[:5], scale=0.62, dx=-38, dy=-26)
    x, y = 48, 38
    if k == 2:
        return her + [(1, _ray(x, y, d, 22, 48)) for d in range(0, 360, 45)]
    r = (16, 40)[k]
    return her + [(1, _arc(x, y, r, r, 90, 450, 7 + 6 * k)), (1, _arc(x, y, r * 0.65, r * 0.65, 100, 160, 3))]


MINE = {"bench_torch": icons.Icon(_torch, 2, {11: 150}, "a jeweller's torch: a small flame, a long one"),
        "dough_ingot": icons.Icon(_loaf, 3, {8: 160}, "dough rising in a tin, an ingot out of the tin, three ingots"),
        "gilt_grin": icons.Icon(_grin, 3, {11: 120}, "a grin with a gold plate over the teeth, a glint moving along"),
        "hung_swag": icons.Icon(_swag, 2, {11: 150}, "a swag of cloth between two rings, its tassels swinging"),
        "gold_leaf": icons.Icon(_leaf, 3, {11: 150}, "gold leaf lifting off its booklet, then floating"),
        "ringed_toes": icons.Icon(_toes, 2, {11: 120}, "the sole of a foot, then signed and ringed"),
        "bench_vice": icons.Icon(_vice, 3, {11: 90}, "a bench vice: open, shut on a ring, shut tight"),
        "buffing_wheel": icons.Icon(_buffer, 2, {11: 140}, "a polishing wheel, then a ring held to it"),
        "doming_block": icons.Icon(_doming, 2, {11: 120}, "a disc over a doming block, then the ball punch comes down"),
        "bar_lifter": icons.Icon(_lifter, 2, {11: 120}, "somebody lifting a gold bar over their head"),
        "laceless_boot": icons.Icon(_slipon, 2, {8: 160}, "a boot with no laces, then its tongue out"),
        "red_sole_loafer": icons.Icon(_loafer, 2, {8: 160}, "a loafer, then tipped up to show its sole"),
        "bottle_case": icons.Icon(_crate, 2, {11: 110}, "a case of bottles, then one lifted out"),
        "cast_ace": icons.Icon(_ace, 2, {8: 170}, "an ace of diamonds, then another behind it"),
        "assay_scales": icons.Icon(_assay, 2, {11: 120}, "an ingot weighed against a brass weight, both ways"),
        "cast_car": icons.Icon(_cast_car, 2, {11: 120}, "a car in its mould, then the mould open"),
        "bench_loupe": icons.Icon(_loupe, 3, {11: 130}, "a loupe: a stone, an eye, a fish's eye"),
        "gold_rivets": icons.Icon(_rivets, 2, {8: 160}, "jeans with gold rivets, then the rivets shining"),
        "one_true_band": icons.Icon(_bands, 2, {11: 120}, "three rings, only one of them real"),
        "anvil_hammer": icons.Icon(_hammer, 2, {11: 110}, "a hammer over an anvil, then the blow"),
        "ringed_crew": icons.Icon(_crew, 3, {8: 150}, "inside a wide ring: one figure, three, a crew"),
        "gilt_mask": icons.Icon(_mask, 3, {8: 160}, "a gold mask: scowling, worse, smiling"),
        "cut_signet": icons.Icon(_signet, 2, {8: 160}, "a signet ring with a G cut in it, then struck out"),
        "graver_zigzag": icons.Icon(_zigzag, 3, {11: 140}, "a graver cutting a zigzag: half, whole, two rows"),
        "bench_broom": icons.Icon(_sweep, 2, {11: 150}, "a broom and gold filings, one stroke then the other"),
        "pickle_pot": icons.Icon(_pickle, 2, {11: 150}, "a pot of acid and its fumes"),
        "gilt_pig": icons.Icon(_pig, 2, {8: 150}, "a gold pig, a coin over the slot, then in it"),
        "golden_tap": icons.Icon(_tap, 2, {11: 130}, "a tap that drips, then runs gold"),
        "goldie_fish": icons.Icon(_fish, 4, {11: 150}, "a goldfish: two flicks of the tail, a leap, a crown"),
        "rolling_tank": icons.Icon(_tank, 3, {11: 130}, "a fish tank on wheels: empty, the goldfish in it, looking back"),
        "heavy_links": icons.Icon(_links, 2, {8: 170}, "three heavy chain links, then pulled tight"),
        "long_mink": icons.Icon(_mink, 2, {11: 150}, "a mink stretched out, then up in an arch"),
        "rolling_mill": icons.Icon(_mill, 2, {11: 110}, "a rolling mill, its rollers turning"),
        "forge_bellows": icons.Icon(_bellows, 2, {11: 130}, "bellows open, then squeezed"),
        "orbit_tower": icons.Icon(_tower, 2, {11: 120}, "a block of flats on its own planet, the lights changing sides"),
        "cut_brilliant": icons.Icon(_brilliant, 2, {6: 220}, "a brilliant from above, turning"),
        "goldie_bubble": icons.Icon(_bubble, 3, {11: 140}, "the goldfish blows a bubble, bigger, and it bursts")}
icons.add(MINE, {name: (energy, {"gold", *tags}) for name, energy, tags in (
    ("bench_torch", 3, ("fire",)), ("dough_ingot", 2, ("playful",)), ("gilt_grin", 4, ("party",)), ("hung_swag", 2, ()), ("gold_leaf", 2, ()), ("ringed_toes", 2, ("playful",)),
    ("bench_vice", 3, ()), ("buffing_wheel", 4, ("spin",)), ("doming_block", 3, ()), ("bar_lifter", 3, ("people",)), ("laceless_boot", 2, ("fashion",)),
    ("red_sole_loafer", 2, ("fashion",)), ("bottle_case", 2, ("party",)), ("cast_ace", 3, ()), ("assay_scales", 2, ()), ("cast_car", 3, ()), ("bench_loupe", 2, ()),
    ("gold_rivets", 2, ("fashion",)), ("one_true_band", 2, ()), ("anvil_hammer", 4, ()), ("ringed_crew", 2, ("people",)), ("gilt_mask", 3, ("story",)), ("cut_signet", 3, ()),
    ("graver_zigzag", 3, ()), ("bench_broom", 2, ()), ("pickle_pot", 2, ("playful",)), ("gilt_pig", 2, ("animal",)), ("golden_tap", 2, ()), ("goldie_fish", 3, ("animal",)),
    ("rolling_tank", 3, ("animal", "playful")), ("heavy_links", 3, ()), ("long_mink", 2, ("animal",)), ("rolling_mill", 3, ()), ("forge_bellows", 3, ("fire",)),
    ("orbit_tower", 3, ("space",)), ("cut_brilliant", 4, ("spin",)), ("goldie_bubble", 2, ("animal",)))})


# --- the type: Roman Duplex, cut like an engraver's capitals, and the ways the title is printed --------------------------------------

def engraved(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word in Roman Duplex, its letters taking the colours in turn; plain capitals when there is no room for the double strokes."""
    font = "Roman Duplex" if budget >= 0.8 * m.cost(text, "Roman Duplex") else "Futural"      # thinned further, its double strokes wobble
    glyphs = [g for g in m.glyph_strokes(text, font, height, 0, 10 ** 6) if g]
    reach = max(abs(p[0]) for g in glyphs for s in g for p in s)
    k = min(1.25, width / reach)
    out = []
    for i, glyph in enumerate(glyphs):
        out += art.to_points([[[q[0] * k + x, q[1] + y] for q in s] for s in glyph], art.COLORS[colors[i % len(colors)]], steps=2)
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _wide(cx: float, cy: float, rx: float, ry: float, n: int = 16) -> list:
    return _arc(cx, cy, rx, ry, 90, 450, n)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    if k == 0:          # cast in an ingot, seen from a little above
        bar_ = [[[-332, -150], [-270, 120], [270, 120], [332, -150], [-332, -150]], [[-270, 120], [-236, 190], [236, 190], [270, 120]]]
        return engraved(WORD, ("white",), 170, 240, room - 16, 0, -20) + _lines(bar_, "yellow"), {11: 110}, "cast in an ingot"
    if k == 1:          # on a show's marquee, lamps above and below
        lamps = [[[x - 9, y], [x + 9, y]] for y in (166, -166) for x in range(-300, 301, 100)]
        return engraved(WORD, ("yellow",), 210, 300, room - 34) + _lines(lamps, "white") + _lines([_rect(332, 200)], "yellow"), {11: 130}, "in lights, a row of lamps above and below"
    if k == 2:          # a stone a letter
        stones = [p for i, x in enumerate((-250, -150, -50, 50, 150, 250)) for y in ((190, -190)[i % 2],) for p in _lines([[[x - 30, y], [x, y + 34], [x + 30, y], [x, y - 34], [x - 30, y]]], SIX[::-1][i])]
        return engraved(WORD, SIX, 210, 320, room - len(stones)) + stones, {11: 140}, "a stone a letter"
    # the shop sign: hung from a bracket on two chains
    sign = [_rect(320, 118, 0, -40), [[-330, 250], [330, 250]], [[-240, 250], [-240, 78]], [[240, 250], [240, 78]]]
    return engraved(WORD, GILT, 190, 280, room - 14, 0, -40) + _lines(sign, "yellow"), {11: 110}, "on the shop sign"


# --- the lists: tools the projector works on its own clock ---------------------------------------------------------------------------

BULB, TWO, THREE, FOUR, SIX_ROW, SLAB, FALL = 4, 3, 5, 6, 7, 48, 15


def pour(a, b, k=0):
    """The pour: a thread of light comes down, and a splash opens under it."""
    return [m.spec(m.VLINE, color=b, vmove=235), m.spec(m.STAR12, color=a, rotate=246, zoom=210), m.spec(m.WAVY_RING, "arcs", color=b, rotate=240, zoom=225), m.spec(m.SAW_RING, "arcs", color=a, rotate=246, zoom=(0, 200)[k % 2]),
            m.spec(m.DASH_RING, "arcs", color=b, rotate=214), m.spec(m.STAR8, color=a, rotate=246, zoom=200)]


def blows(a, b, k=0):
    """The hammer: a cross of light a blow, and the ring of the anvil after it."""
    return [m.spec(p, g, color=c, rotate=r, zoom=z) for p, g, c, r, z in
            ((m.STAR4, "lines", b, 226, 0), (m.RING, "arcs", a, 200, 230), (m.STAR4, "lines", a, 32, 215), (m.WAVY_RING, "arcs", b, 220, 230), ((m.CROSS, m.X)[k % 2], "lines", b, 240, 0), (m.SHARDS, "lines", a, 236, 200))]


def filings(a, b, k=0):
    """Sparks off the file: fans thrown from side to side."""
    return [m.spec(p, color=(a, b)[i % 2], rotate=r, hmove=h, zoom=z) for i, (p, r, h, z) in
            enumerate(((m.FAN5, 236, 225, 0), (m.Y3, 214, 0, 220), (m.WEDGES, 244, 205, 0), (m.FAN5, 210, 235, 200), (m.STAR8, 232, 0, 215), (m.Y3, 248, 220, 0)))]


def buff(a, b, k=0):
    """The polishing wheel: teeth and rings, spinning."""
    return [m.spec(p, "arcs", color=(a, b)[(i + k) % 2], rotate=r, zoom=z, hmove=h) for i, (p, r, z, h) in
            enumerate(((m.SAW_RING, 240, 0, 0), (m.IRIS, 250, 190, 0), (m.SUN, 224, 0, 190), (m.SAW_RING, 212, 210, 0), (m.SWIRL, 246, 0, 0), (m.IRIS, 230, 0, 200)))]


def chain(a, b, k=0):
    """The chain: two links, three, four, six, swinging."""
    return [m.spec(p, "arcs", color=(a, b)[i % 2], rotate=r, hmove=h, vmove=v) for i, (p, r, h, v) in
            enumerate(((TWO, 214, 0, 200), (THREE, 240, 225, 0), (FOUR, 246, 0, 0), (SIX_ROW, 236, 205, 215), (m.FOUR_RINGS, 222, 0, 0), (SIX_ROW, 244, 0, 190)))]


def facets(a, b, k=0):
    """Facets cut one after the other: a diamond, an octagon, a star between them."""
    return [m.spec(p, color=(a, b)[(i + k) % 2], rotate=r, zoom=z, size=s) for i, (p, r, z, s) in
            enumerate(((m.DIAMOND, 240, 200, 0), (m.STAR7, 246, 0, 0), (m.OCTAGON, 236, 215, 0), (m.BOX, 246, 0, 30), (m.STAR8, 244, 200, 0), (m.TRIANGLE, 232, 190, 0)))]


def rollers(a, b, k=0):
    """The rolling mill: two rollers, and the strip shooting out between them."""
    return [m.spec(p, g, color=c, rotate=r, hmove=h, vmove=v) for p, g, c, r, h, v in
            ((BULB, "arcs", a, 212, 0, 0), (SLAB, "lines", b, 64, 0, 235), (m.RAILS, "lines", a, 64, 0, 225), (SLAB, "lines", b, 236, 0, 0), (BULB, "arcs", a, 236, 0, 0), (m.DASH, "lines", b, 32, 240, 0))]


def flakes(a, b, k=0):
    """Gold leaf coming down: petals and shards, turning as they fall."""
    return [m.spec(p, g, color=(a, b)[i % 2], rotate=r, vmove=v, zoom=z) for i, (p, g, r, v, z) in
            enumerate(((m.PETALS, "arcs", 214, 205, 0), (42, "lines", 232, 225, 0), (m.FLOWER, "arcs", 206, 0, 215), (FALL, "lines", 48, 235, 0), (m.SHARDS, "lines", 238, 200, 0), (m.BLOOM, "arcs", 226, 0, 205)))]


def melt(a, b, k=0):
    """The furnace: a swirl of heat, tightening."""
    return [m.spec(p, "arcs", color=(a, b)[i % 2], rotate=r, zoom=z, wave=w) for i, (p, r, z, w) in
            enumerate(((m.SPIRAL, 236, 0, 0), (m.SWIRL, 244, 210, 0), (m.SUN, 226, 220, 0), (m.WAVY_RING, 206, 230, 0), (m.SPIRAL, 220, 215, 0), (m.SUN, 246, 0, 0)))]


LISTS = {f.__name__: f for f in (pour, blows, filings, buff, chain, facets, rollers, flakes, melt)}


def struck(specs: list[tuple], beat: float, beats: float, kicks: tuple) -> list[Scene]:
    """The steps of a pattern on the song's own kick drum, from `beat` for `beats`: a step lights up on every kick and goes out before the
    next, so that the black between them is part of the rhythm. Every edge is on the tenth of a second nearest its true time."""
    first, last = 4 * beat, 4 * (beat + beats)
    hits = sorted({first} | {16 * w + k for w in (0, 1) for k in kicks if first + 0.9 < 16 * w + k < last - 0.9})
    edge = lambda s: round(10 * (s - first) * BEAT / 4)
    scenes = []
    for i, (a, b) in enumerate(zip(hits, hits[1:] + [last])):
        g, p, ch = specs[i % len(specs)]
        long = max(1, edge(b) - edge(a))
        gap = 0 if long < 3 else 1 if long < 5 else 2
        scenes.append(Scene(g, p, (long - gap) / 10, dict(ch)))
        if gap:
            scenes.append(Scene(m.OFF[0], m.OFF[1], gap / 10, dict(m.OFF[2])))
    return scenes[-1:] + scenes[:-1]


# --- the wire: hook 2 is beams and nothing else --------------------------------------------------------------------------------------

def _curl(turns: float, r: float, squash: float, n: int, phase: float = 0) -> list:
    """A coil of wire along the width of the room."""
    return [[-325 + 650 * i / n + r * squash * math.cos(phase + 2 * math.pi * turns * i / n), r * math.sin(phase + 2 * math.pi * turns * i / n)] for i in range(n + 1)]


def wire(name: str) -> tuple[list[list[int]], dict]:
    """What the draw bench makes of one gold wire: long lines and few points, for the air."""
    if name == "one":           # one wire across the whole room
        return m.segs([((-330, -90), (330, 90))], "yellow"), {8: 165, 11: 40}
    if name == "plate":         # the holes in the drawplate, and the wire through each
        return m.segs([((-330, y), (330, y * 0.12)) for y in (-280, -140, 0, 140, 280)], "yellow"), {7: 165}
    if name == "two":           # two of them, crossing
        return m.segs([((-330, -230), (330, 230))], "yellow") + m.segs([((-330, 230), (330, -230))], "white"), {7: 185}
    if name == "twist":         # twisted together
        return _lines([_curl(2, 170, 0, 24)], "yellow") + _lines([_curl(2, 170, 0, 24, math.pi)], "white"), {7: 175}
    if name == "coil":          # coiled round a rod
        return _lines([_curl(5, 210, 0.45, 50)], "yellow") + m.segs([((-330, 0), (330, 0))], "white"), {7: 160}
    if name == "links":         # cut and closed: links, edge on and face on
        return _lines([_wide(x, 0, 92, 128, 12) for x in (-228, 0, 228)], "yellow") + _lines([_wide(x, 0, 70, 24, 8) for x in (-114, 114)], "white"), {7: 180}
    if name == "sheet":         # beaten into sheets
        return m.segs([((-330, y), (330, y)) for y in (-300, -100, 100, 300)], "yellow"), {7: 205}
    if name == "strings":       # strung upright
        return m.segs([((x, -330), (x, 330)) for x in (-300, -180, -60, 60, 180, 300)], "yellow"), {8: 195}
    if name == "cage":          # bent into a cage
        return m.segs([((x, -320), (x * 0.25, 320)) for x in (-320, -160, 160, 320)], "yellow") + m.segs([((-320, -320), (320, -320))], "white"), {8: 205}
    # "fan": let go, it springs open
    return m.segs([((0, -330), (330 * math.sin(math.radians(a)), -330 + 640 * math.cos(math.radians(a)) ** 0.5)) for a in (-80, -56, -34, -12, 12, 34, 56, 80)], "yellow"), {8: 200}


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, 0.75)
        self.lines, self.missed, self.titles = table, [], 0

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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 285, motion_: dict | None = None, extra=(), **how):
        """A picture on its line. extra: points to add round it."""
        self.pic(n, beat, what, icons.icon(name, k, colors, size, **how) + list(extra), dict(motion_ or icons.ICONS[name].motion), line, f"icon:{name}")

    def tool(self, n: float, beat: float, name: str, a: int, b: int, beats: float, k: int = 0, what: str | None = None, kicks: tuple = VERSE):
        """One of LISTS on the kick drum, if it can be sent in time."""
        self.run(n, beat, name, what or LISTS[name].__doc__.split(":")[0].strip(), LISTS[name](a, b, k), beats, kicks)

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float, kicks: tuple = VERSE):
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = struck(specs, beat, beats, kicks)
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=f"list:{name}")

    def wire(self, n: float, beat: float, name: str, what: str):
        points, motion_ = wire(name)
        self.pic(n, beat, f"Beams: {what}", points, motion_, look=f"haze:wire {name}")

    def haze(self, n: float, beat: float, name: str, colors: tuple, beats: float = 4):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        for cue in self.look(n, f"haze:{name}", beat, beats, colors=colors):
            cue.look = f"haze:{name}"

    def builtin(self, n: float):
        """One of the projector's own animations, two bars long."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=2 * BAR):
            self._add(cue, look=BUILTINS[n])

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict, line: int | None = None):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, line, f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, line: int | None = None):
        """The title, printed another way."""
        points, motion_, how = the_title(self.titles, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def drop(self, n: int, specs: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        scenes = struck(specs, 0, beats, VERSE)
        cue = show.program(bar(n), what, scenes)
        self.lights_off(n - 1, min(POP, 4 - (cue.seconds + m.SEND_GAP + 0.13) / BEAT))
        self._add(cue, scenes=scenes, look="drop")

    def lights_off(self, n: int, beat: float = POP):
        self.dark(bar(n, beat), f"the lights go off, bar {n}")


def coloured(steps: list[tuple], stride: int = 1) -> list[tuple]:
    """A pattern with another stone's colour on every step."""
    return [x if x is m.OFF else (x[0], x[1], {**x[2], "color": m.RAINBOW[i * stride % 7]}) for i, x in enumerate(steps)]


W, Y, R = m.WHITE, m.GOLD, m.RED


def _intro(s: Score) -> None:
    """The bar before the first hook: somebody lights the torch."""
    s.dark(-1.0, "dark")
    s.icon(-1, 1.0, "bench_torch", 0, ("yellow", "red"), "A torch is lit", 0, 250)
    s.tool(-1, 3.38, "melt", Y, R, 3.4, 0, "The furnace takes", HOOK)


def _hook_one(s: Score) -> None:
    """Bars 0-7: the melt. Gold and red, a picture on the noun and one on the rhyme."""
    s.icon(0, 3.19, "dough_ingot", 0, HEAT, "Dough, rising in a tin", 1, 270)
    s.icon(1, 1.2, "hung_swag", 0, ("yellow", "white"), "A swag, the ornament, hung from two rings", 2, 290, {8: 170})
    s.icon(1, 3.19, "gilt_grin", 1, GILT, "A grin with a gold plate over the teeth", 2, 320, {11: 150})
    s.tool(2, 0.9, "flakes", Y, W, 2.2, 0, None, HOOK)
    s.icon(2, 3.16, "gold_leaf", 1, GILT, "Gold leaf peels off its booklet", 3, 290, {8: 200})
    s.icon(3, 1.15, "mortarboard", 0, ("white", "yellow"), "A graduate's cap", 4, 270, {8: 190})
    s.icon(3, 3.18, "ringed_toes", 1, GILT, "A foot, signed, a ring on its big toe", 4, 300, {11: 150})
    s.icon(4, 1.18, "bench_vice", 0, GILT, "A vice, its jaws open", 5, 290, {11: 150})
    s.icon(4, 3.25, "bench_vice", 2, WHITE_HOT, "The jaws shut", 5, 300, {8: 200})
    s.icon(5, 1.2, "buffing_wheel", 1, ("yellow", "red"), "The polishing wheel, sparks off a ring", 6, 290, {11: 150})
    s.icon(5, 3.24, "doming_block", 1, ("yellow", "white"), "The punch comes down: a flat disc is a dome", 6, 290, {11: 150})
    s.icon(6, 1.17, "ten_gallon", 1, GILT, "A cowboy hat", 7, 300, {8: 190})
    s.icon(6, 2.63, "electric_guitar", 1, ("yellow", "red"), "A guitar", 7, 300, {8: 200})
    s.icon(7, 0.55, "bar_lifter", 0, GILT, "Somebody tough gets under a gold bar", 8, 280, {11: 120})


def _verse_one(s: Score) -> None:
    """Bars 8-23: the pour, and a thing off the bench for every line."""
    s.drop(8, pour(Y, W), 2.9, "DROP: THE POUR, a thread of gold comes down and splashes")
    s.title(9, 1.2, 10)
    s.icon(9, 2.77, "laceless_boot", 1, GILT, "A boot with no laces", 10, 290, {8: 212})
    s.icon(10, 0.58, "bottle_case", 1, GILT, "A case of bottles, one coming out", 11, 290, {8: 206})
    s.icon(10, 2.0, "hand", 0, ("white", "yellow"), "An open palm: wait", 11, 290, {11: 150})
    s.tool(10, 3.7, "filings", Y, W, 1.4)
    s.icon(11, 1.06, "cast_ace", 1, GILT, "Two aces, cast", 12, 290, {8: 190})
    s.icon(11, 3.04, "goblet", 1, WHITE_HOT, "A goblet", 12, 280, {8: 175})
    s.icon(12, 0.55, "assay_scales", 0, GILT, "The scales: an ingot against a brass weight", 13, 300, {11: 150})
    s.icon(12, 2.8, "assay_scales", 1, WHITE_HOT, "They tip right over", 13, 300, {8: 200})
    s.icon(13, 0.6, "alarm_clock", 1, GILT, "A clock, early", 14, 280, {11: 150})
    s.icon(13, 2.08, "cast_car", 0, ("yellow", "white"), "A car in its mould", 14, 300, {11: 150})
    s.icon(13, 3.8, "cast_car", 1, ("yellow", "red"), "The mould opens, the car still hot", 14, 320, {8: 200})
    s.icon(14, 1.16, "bench_loupe", 1, GILT, "An eye in the loupe", 15, 290, {11: 150})
    s.icon(14, 3.16, "bench_loupe", 2, WHITE_HOT, "And another looks back: somebody lives in the water bucket", 15, 300, {8: 200})
    s.icon(15, 1.6, "gold_rivets", 1, GILT, "Jeans with gold rivets", 16, 290, {8: 185})
    s.icon(15, 3.04, "five_stars", 0, ("yellow", "white"), "Stars", 16, 290, {11: 150})
    s.tool(16, 0.6, "facets", Y, W, 2.4)
    s.icon(16, RHYME, "one_true_band", 1, GILT, "Three rings, and only one of them real", 17, 300, {11: 150})
    s.logo(17, 1.05, "knot_badge", ("yellow", "white"), {8: 175}, 18)
    s.pic(17, RHYME, "The hallmark: 24K, in its punched shield", engraved("24K", ("white",), 200, 170, 60, 0, 10) + _lines([[[-250, 170], [-190, 230], [190, 230], [250, 170], [250, -150], [0, -300], [-250, -150], [-250, 170]]], "yellow"),
          {11: 130}, 18, "hallmark", "24K")
    s.icon(18, 0.4, "anvil_hammer", 0, GILT, "The hammer goes up", 19, 300, {11: 120})
    s.tool(18, 2.05, "blows", Y, W, 2.0, 0, "The hammer comes down")
    s.icon(19, 0.55, "ringed_crew", 0, GILT, "One figure inside a wide gold ring", 20, 300, {11: 130})
    s.icon(19, 2.8, "ringed_crew", 2, GILT, "And everybody who came along", 20, 320, {11: 150})
    s.tool(20, 0.6, "buff", Y, W, 2.4)
    s.icon(20, RHYME, "gilt_mask", 0, ("yellow", "red"), "A gold mask, scowling", 21, 290, {8: 175})
    s.icon(21, 1.52, "gilt_mask", 1, ("red", "yellow"), "The mask scowls harder", 22, 310, {8: 200})
    s.icon(21, RHYME, "cut_signet", 1, GILT, "A signet with a G in it, struck out", 22, 290, {11: 150})
    s.icon(22, 0.8, "key", 1, GILT, "A key", 23, 290, {8: 195})
    s.icon(22, 2.84, "graver_zigzag", 1, GILT, "A graver cuts a zigzag", 23, 310, {8: 200})
    s.icon(23, 0.8, "bench_broom", 0, GILT, "The filings get swept up", 24, 290, {11: 150})
    s.icon(23, 2.05, "bench_broom", 1, WHITE_HOT, "And swept the other way", 24, 290, {8: 200})
    s.lights_off(23, 3.0)


def _hook_two(s: Score) -> None:
    """Bars 24-31: the draw bench. No picture, no word: one gold wire, and what becomes of it."""
    s.wire(24, 0.1, "one", "one gold wire across the room")
    s.run(24, 2.0, "wire", "Beams: the wire swings round on the drum", [m.spec(m.LINE, color=Y, rotate=r, hmove=h, vmove=v) for r, h, v in ((236, 0, 0), (32, 225, 0), (210, 0, 215), (64, 0, 235))], 2.0, HOOK)
    s.wire(25, 0.1, "plate", "pulled through the plate, five at once")
    s.wire(25, 2.15, "two", "two of them, crossing")
    s.wire(26, 1.16, "twist", "twisted together")
    s.haze(27, 0.12, "fan_swing", ("yellow",))
    s.wire(27, 2.15, "coil", "coiled round a rod")
    s.wire(28, 1.2, "links", "cut, and closed into links")
    s.run(28, 2.75, "wire", "Beams: crossed wires, clicking round", [m.spec(p, color=c, rotate=r, hmove=h) for p, c, r, h in ((m.X, Y, 230, 0), (m.CROSS, W, 212, 215), (m.VEE, Y, 240, 0), (m.X, W, 204, 225))], 1.4, HOOK)
    s.haze(29, 0.2, "ladder_climb", ("yellow", "white"))
    s.wire(29, 2.2, "sheet", "beaten into sheets")
    s.wire(30, 0.17, "strings", "strung upright")
    s.wire(30, 2.16, "cage", "bent into a cage")
    s.wire(31, 0.57, "fan", "let go, and it springs open")


def _verse_two(s: Score) -> None:
    """Bars 32-39: the goldfish turns up. White heat first, then everything on the way to the hole."""
    s.drop(32, pour(W, Y, 1), 2.8, "DROP: the second pour, white hot")
    s.icon(32, RHYME, "pickle_pot", 0, GILT, "Something in the acid pot smells", 33, 290, {8: 212})
    s.icon(33, 1.3, "alarm_clock", 0, WHITE_HOT, "A clock: time to get up", 34, 280, {8: 212})
    s.icon(33, RHYME, "gilt_pig", 1, GILT, "A coin into a gold pig", 34, 300, {8: 212})
    s.icon(34, 1.1, "one_true_band", 0, GILT, "Three rings on show", 35, 290, {8: 212})
    s.icon(34, RHYME, "golden_tap", 1, GILT, "The tap runs gold into the sink", 35, 300, {8: 212})
    s.icon(35, 1.05, "rolling_tank", 0, GILT, "A tank rolls in: the kind that holds water", 36, 280, {11: 140})
    s.icon(35, 2.97, "rolling_tank", 1, GILT, "AND THERE SHE IS, the goldfish, in the tank", 36, 310, {11: 150})
    s.icon(36, 0.7, "heavy_links", 0, GILT, "A heavy chain", 37, 310, {8: 200})
    pendant = brand.knot("white", size=230, y=-70, budget=50) + _lines([[[-320, 320], [-150, 120], [0, 70], [150, 120], [320, 320]], _wide(0, 62, 22, 22, 8)], "yellow")
    s.pic(36, 2.7, "The A-Knot, hung on the chain", pendant, {8: 170}, 37, "logo:pendant")
    s.icon(37, 1.6, "red_sole_loafer", 1, ("yellow", "red"), "A loafer tips up: its sole is red", 38, 300, {8: 180})
    s.icon(37, 3.14, "long_mink", 1, GILT, "A mink, arching its back", 38, 290, {8: 200})
    s.tool(38, 0.9, "rollers", Y, W, 2.1)
    s.icon(38, 3.05, "forge_bellows", 1, ("yellow", "red"), "The bellows, blowing", 39, 310, {8: 200})
    s.icon(39, 0.59, "question", 1, GILT, "A question mark, bent out of wire", 40, 280, {8: 195})
    s.icon(39, 1.65, "goblet", 0, WHITE_HOT, "The goblet again", 40, 280, {11: 150})


def _rainbow(s: Score) -> None:
    """Bars 40-47: the loudest bars of the song. The stones are set, and she jumps."""
    s.drop(40, coloured(pour(0, 0)), 2.8, "DROP: the third pour, every colour")
    s.icon(40, 3.15, "house_row", 1, SIX, "A street of houses, a colour each", 41, 290, {8: 222}, each=True)
    s.run(41, 0.75, "rainbow", "Facets, a colour a cut", coloured(facets(0, 0), 2), 2.0)
    s.icon(41, 2.98, "orbit_tower", 0, SIX, "A block of flats out in space", 42, 310, {8: 222}, each=True)
    s.haze(42, 0.5, "three_planes", ("red", "cyan", "yellow"))
    s.titles = 2
    s.title(42, 1.9, 43)
    s.icon(42, 3.7, "coin_bite", 1, SIX, "A coin, bitten: the taste of the real thing", 43, 300, {8: 222}, each=True)
    s.pic(43, 1.2, "A brilliant, every facet its own colour, turning", icons.icon("cut_brilliant", 0, SIX, 325, each=True), {6: 246}, 44, "icon:cut_brilliant")
    s.icon(43, RHYME, "gilt_mask", 2, ("yellow", "cyan"), "The mask, face on, smiling now", 44, 310, {8: 222}, extra=_lines([_ray(0, 0, d, 300, 335) for d in (30, 150)], "red") + _lines([_ray(0, 0, d, 300, 335) for d in (210, 330)], "purple"))
    s.builtin(44.125)
    s.icon(46, 0.25, "goldie_fish", 2, SIX, "Goldie, up on her tail", 47, 310, {8: 222}, each=True)
    s.run(46, 1.9, "rainbow", "The chain, a colour a link", coloured(chain(0, 0), 3), 1.2)
    s.icon(46, RHYME, "graver_zigzag", 2, SIX, "Zigzags, in every colour", 47, 320, {8: 222}, each=True)
    s.logo(47, 0.6, "knot_rainbow", SIX, {8: 222}, 48)
    s.icon(47, 1.85, "bench_broom", 0, ("yellow", "cyan"), "The stones' dust gets swept up", 48, 290, {8: 222})
    s.lights_off(47, 2.55)


def _hook_three(s: Score) -> None:
    """Bars 48-55: the finished piece. The pictures of hook 1 again, all of them polished: gold and white, no fire left."""
    s.run(48, 0.1, "buff", "The wheel again: one last polish", buff(Y, W, 1), 2.6, HOOK)
    s.icon(48, 3.19, "dough_ingot", 2, GILT, "What was dough is three gold bars", 49, 290, {8: 175})
    s.icon(49, 1.2, "hung_swag", 1, WHITE_HOT, "The swag, engraved", 50, 300, {8: 200})
    s.pic(49, 3.19, "The word GOLD, on the teeth of a grin", engraved("GOLD", ("yellow",), 130, 165, 98) + _lines([[[-330, 80], [-175, 170], [-60, 138], [0, 156], [60, 138], [175, 170], [330, 80], [210, -120], [0, -200], [-210, -120], [-330, 80]]], "white"),
          {11: 130}, 50, "title:gold", "GOLD")
    s.titles = 1
    s.title(50, 1.16, 51)
    s.icon(50, 3.16, "gold_leaf", 2, GILT, "The leaf floats free", 51, 300, {8: 200})
    s.icon(51, 1.15, "mortarboard", 1, GILT, "The cap goes up in the air", 52, 290, {8: 200})
    s.icon(51, 3.18, "ringed_toes", 0, WHITE_HOT, "Five toes, painted", 52, 300, {8: 170})
    s.icon(52, 1.18, "bench_vice", 1, WHITE_HOT, "The vice closes on a ring", 53, 290, {11: 150})
    s.logo(52, 3.2, "knot_halo", ("yellow", "white"), {8: 185}, 53)
    s.icon(53, 1.2, "buffing_wheel", 0, WHITE_HOT, "The wheel, running clean", 54, 290, {6: 215})
    s.icon(53, 3.24, "gilt_mask", 2, GILT, "The mask, finished", 54, 300, {8: 175})
    s.icon(54, 1.17, "ten_gallon", 0, WHITE_HOT, "The hat", 55, 310, {8: 200})
    s.icon(54, 2.63, "electric_guitar", 0, GILT, "The guitar, all gold", 55, 310, {8: 185})
    s.icon(55, 0.55, "bar_lifter", 1, GILT, "The gold bar goes all the way up", 56, 300, {11: 150})
    s.lights_off(55)


def _window(s: Score) -> None:
    """Bars 56-64: the shop window at night. Dust, the sign, the credit, and the goldfish in what they have been making."""
    s.builtin(56)
    s.titles = 3
    s.title(58, 1.2, 58)
    s.tool(59, 1.1, "flakes", Y, W, 2.4, 0, "Gold leaf coming down past the window", HOOK)
    plate = engraved("A$AP", ("yellow",), 150, 215, 62, 0, 105) + engraved("ROCKY", ("white",), 150, 270, 68, 0, -105) + _lines([_rect(332, 214)], "yellow")
    s.pic(60, 0.0, f"Credit: {LEAD}, on a brass plate", plate, {11: 80}, None, "credit", LEAD)
    s.icon(61, 2.4, "goldie_fish", 0, GILT, "She swims past the window", None, 300, {11: 140})
    s.icon(62, 1.2, "goldie_fish", 3, GILT, "Goldie, in the crown they were making", 60, 320, {11: 150})
    s.icon(63, 0.0, "goldie_bubble", 0, GILT, "She blows a bubble", 61, 300, {11: 140})
    s.icon(63, 1.4, "goldie_bubble", 1, GILT, "Bigger", 61, 310, {11: 150})
    s.icon(63, POP, "goldie_bubble", 2, GILT, "It bursts", 61, 320, {11: 140})
    s.dark(bar(END, -0.2), "dark as the sound stops")


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score(slots(lyrics)[0])
    for section in (_intro, _hook_one, _verse_one, _hook_two, _verse_two, _rainbow, _hook_three, _window):
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], first: float = -9, last: float = 99, tile: int = 190, cols: int = 9) -> str:
    """Every frame from bar `first` to bar `last`, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME and bar(first) <= c.at < bar(last)]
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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        rest = sys.argv[sys.argv.index("--sheet") + 1:]
        print(sheet(rest[0], cues(page), *(float(x) for x in rest[1:3])))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
