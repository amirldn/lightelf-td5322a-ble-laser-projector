"""Many Men, 50 Cent: one lighthouse, a storm that wants it out, and the lamp that comes back on every bar.

    .venv/bin/python -m shows.tracks.fifty_many_men             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.fifty_many_men --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.fifty_many_men --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.fifty_many_men --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/fifty-many-men.mp3, 256.240 s decoded, the row's own length)
  Tempo    Combs over the kick, the snare and the hats all peak at 80.65 BPM with the same phase; a straight line through 97 snares gives 80.653, 3 ms
           of spread. One tempo from the first note to the fade.
  Bar one  0.427 s, so bar n starts at 0.427 + 2.9757 n. The bass sits on C for beats 0 and 1 and goes to F on beat 2 of every bar; the snare falls on
           1 and 3; every section changes on that line (bars 6, 14, 18, 30, 38, 50, 58, 70, 78). The other choice, two beats later, has the chords backwards.
  Drums    One bar, looped: kicks on 0, .5, 1.75, 2, 2.5 and 3.75, snares on 1 and 3 with a ghost on 1.75. That is HITS, and every list plays it.
  THE HOLE The bass lets go on beat 1 of EVERY bar and comes back at 2 (45 dB, then 20, then 44), except in the last bar of each refrain (17, 37, 57
           and 77), where it holds on. So the light here goes out in that hole in every list, and in those four bars it does not (`steady`).
  Stops    Bar 5 is one long low roar after the talking. At beat 3.2 of bar 69 the record stops dead for a third of a second: the only true
           drop is bar 70. The other drops are made by going dark. The fade starts in bar 83; nothing can be heard after bar 85 (253.4 s).
  Voice    The outro's bar of loop was taken off the spectrogram; ONSETS are the rises in the rest. Refrains 2, 3 and 4 are the same take: they agree within
           a hundredth of a beat. The title is sung on the downbeat (0.03), the four repeats start on 2.33 and their last word falls on 0.57 of the next
           bar. A rapped line starts on about 3.7 of the bar before its own. Good to an eighth of a beat in the refrains, and to half a beat for a
           word inside a rapped line. The page's own line times run 0.2 s early.

  bars     what is heard                       what is seen
  0-4      talk outside a cafe, then a shout   a calm night, the lamp on; chips; a boat coming in; the barometer falls. RISER
  5        the roar                            DROP: lightning (built-in)
  6-13     the sung opening, eight lines       blue, white, ember: the title on the sea; a porthole, a star to steer by, a candle, an anchor, a harbour wall, a foghorn. RISER
  14-17    REFRAIN 1, the drums in full        DROP. MANY: four WAVES. The sea is at the door
  18-29    verse 1                             a thing for every line: a cap with a price on it, a mole who should be king, a butterfly and a bee, a sailor who
                                               is knocked over and gets up, a kettle, the gull and the chip from bar 0
  30-37    REFRAIN 2                           DROP. MANY: four FINS. The sea is half way up. A heart in ice
  38-49    verse 2                             white, cyan and lamplight: sun and rain, two masks, a boulder, a sail all patches, an old tortoise, a weathercock
  50-57    REFRAIN 3                           DROP into fog. HAZE ONLY, eight bars, but for the title: MANY is four BEAMS. Then the sea is at the gallery
  58-69    verse 3, night                      blue and red: a telephone to a star, the shield, an octopus (built-in), a kite with a letter; the sailor again
  70-77    REFRAIN 4, out of the stop          PEAK, THE ONLY RAINBOW. MANY: four BOATS, and it was the lamp they were looking for all along
  78-84    the loop alone, fading              DROP. Dawn: gold. The sea back down, a whale (built-in), the name, the harbour, the lamp; dark

THE MOTIF is the sea against the tower (`storm_tower`), a step higher on the same sung line in each refrain: door, half way, gallery, over everything but the
lamp; and down again at dawn. THE LEAD is the lamp. It is ember red in the storm and is never drawn unlit.
TWO THINGS THAT KEEP COMING BACK: MANY, four of something every time (`many`), and the title, eight ways (`the_title`).
COLOUR: storm blue, white, ember red. Yellow is lamplight in verse 2 and dawn after the peak. Three at most, but for PEAK to CALM.
TYPE: Times Roman, cut like a name on a stern. Its frames only bend: a word that turns reads backwards.
UNLIKE THE OTHER SEA AND ISLAND SHOWS: the lists are this song's own drum bar with this song's own hole in it, and every picture was drawn for it.
WORDS: none leave the page; only its length is read, for --slots. Lines about weapons, wounds, prison, drugs or faith get weather, animals and
things that hold. Only the first half of the title is ever lettered. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "Many Men (Wish Death)"
ARTIST = "50 Cent"
AUDIO = "music/fifty-many-men.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "fifty-many-men-lyrics.txt"
DURATION = 256.24

BPM = 80.653
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.427
END = 85                                      # the fade has gone by this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.93                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "talk"), (5, "the roar"), (6, "sung opening"), (14, "refrain 1: waves"), (18, "verse 1"), (30, "refrain 2: fins"), (38, "verse 2: lamplight"),
            (50, "refrain 3: fog"), (58, "verse 3: night"), (70, "refrain 4: RAINBOW"), (78, "dawn"))
DROPS = (5, 14, 30, 50, 70, 78)
SUNG_DROPS = (14, 30, 50)                     # the title itself, whole on its first word; the other drops are lists
EARLY = 0.2                                   # beats: a drawing shows whole a moment after its last byte, so a drop's title lands this much early
PEAK, CALM = 70, 78                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("fifty-many-men")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {5: ("prog:animation_a:15", 4), 60.1: ("prog:animation_a:36", 3), 80.75: ("prog:animation_a:32", 3)}       # bar: (lightning / an octopus / a whale, beats)
WORD = "MANY MEN"
MAKER = "50 CENT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

STORM, SEA, EMBER = ("white", "red", "blue"), ("cyan", "white", "blue"), ("red", "white", "blue")
LAMPLIT, NIGHT, DAWN = ("white", "yellow", "cyan"), ("white", "red", "blue"), ("white", "yellow", "blue")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_REFRAIN = ((0, 0.03), (0, 2.33), (1, 2.53), (2, 0.1), (2, 3.59), (3, 2.61), (4, 0.11), (4, 2.85), (5, 2.61), (6, 1.96), (7, 2.56))
ONSETS = ((0, 2.6), (0, 3.84), (1, 2.63), (2, 0.43), (2, 2.6), (3, 2.64), (4, 1.1),
          (6, 0.03), (7, 0.95), (8, 1.03), (9, 0.78), (10, 0.1), (11, 0.78), (12, 0.6), (13, 0.83),
          (14, 0.08), (14, 1.98), (15, 2.0), (16, 0.1), (16, 3.54), (17, 2.6),
          (17, 3.4), (18, 3.59), (19, 3.77), (20, 3.76), (21, 3.73), (22, 3.58), (23, 3.13), (24, 1.08), (24, 3.54), (25, 3.61), (26, 3.69), (27, 3.48), (28, 3.42),
          *((30 + n, b) for n, b in _REFRAIN),
          (37, 3.45), (38, 3.9), (39, 3.95), (40, 3.46), (41, 3.61), (42, 3.81), (43, 3.51), (44, 3.8), (45, 3.85), (46, 3.63), (47, 3.51), (48, 3.86),
          *((50 + n, b) for n, b in _REFRAIN),
          (57, 3.45), (58, 3.71), (59, 3.62), (60, 3.74), (61, 3.55), (62, 3.44), (63, 3.56), (64, 3.12), (65, 3.8), (66, 3.74), (67, 3.76), (68, 3.74),
          *((70 + n, b) for n, b in _REFRAIN))
R1, V1, R2, V2, R3, V3, R4 = 15, 21, 34, 45, 57, 68, 80         # the first line of each part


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
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed or used."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all, _coil = icons.arc, icons.arrange, icons._coil


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _sea(y: float, amp: float = 8, n: int = 8, x0: float = -100, x1: float = 100, flip: int = 0) -> list:
    """The top of the water: a zigzag with rounded shoulders left to the eye."""
    return [[x0 + (x1 - x0) * i / n, y + (amp if (i + flip) % 2 else -amp)] for i in range(n + 1)]


def _crest(x: float, y: float, s: float = 1.0) -> list:
    """One breaking wave, its lip curling over to the right."""
    return [[x + s * a, y + s * b] for a, b in ((-58, -26), (-34, -2), (-8, 24), (18, 28), (34, 14), (30, -2), (18, 2), (22, -14), (44, -26))]


def _hull(x: float, y: float, s: float = 1.0) -> list:
    return [[x - 40 * s, y + 8 * s], [x - 26 * s, y - 14 * s], [x + 26 * s, y - 14 * s], [x + 40 * s, y + 8 * s], [x - 40 * s, y + 8 * s]]


def _tower(k: int = 0) -> list:
    """THE LIGHTHOUSE: 0 a calm night, 1 the sea at its door, 2 half way up, 3 at the gallery, 4 only the lamp out of the water, 5 dawn, boats' height again."""
    k %= 6
    sea = (-70, -44, -8, 24, 48, -70)[k]
    half = lambda y: 27 - 0.1 * (y + 70)                                                 # noqa: E731
    out = [(0, [[-half(sea), sea], [-15, 50], [15, 50], [half(sea), sea]])] if sea < 40 else []
    out += [(0, [[-24, 50], [24, 50]]), (0, [[-11, 50], [-11, 72], [11, 72], [11, 50]]), (0, _arc(0, 72, 16, 15, 180, 0, 5))]
    out += [(0, [[-half(y), y], [half(y), y + 13]]) for y in (-50, -14, 22) if y > sea + 6]
    out.append((2, _sea(sea, (4, 9, 11, 13, 12, 4)[k], (6, 8, 8, 8, 8, 6)[k], flip=k % 2)))
    for y in ((-88,), (-74,), (-42, -78), (-14, -48, -80), (12, -22, -54, -84), (-88,))[k]:                      # and how deep it is under that
        out.append((2, _sea(y, 5, 6, -84, 84, 1)))
    if k == 5:
        return out + [(1, _arc(0, -64, 62, 62, 152, 116, 3)), (1, _arc(0, -64, 62, 62, 64, 28, 3))] + [(1, _ray(0, -64, d, 76, 104)) for d in (160, 138, 116, 64, 42, 20)]
    up = (0, 5, -4, 6, 0)[k]
    out += [(1, [[s * 100, 84 + s * up], [s * 15, 62], [s * 100, 40 + s * up]]) for s in (-1, 1)]
    return out + ([(2, [[x, y], [x + 8, y]]) for x, y in ((-60, 0), (62, -16), (80, 12), (-84, -24))] if k == 0 else
                  [(2, [[x, y], [x - 8, y - 16]]) for x, y in ((-78, 22), (-46, 98), (50, 98), (84, 26))])


def _glass(k: int = 0) -> list:
    """A ship's barometer: the needle at fair, then fallen all the way to storm."""
    k %= 2
    out = [(0, _arc(0, 0, 84, 84, 90, 450, 16)), (0, _arc(0, 96, 12, 12, 180, 0, 4)), (2, _arc(-34, 24, 10, 10, 0, 360, 6) if not k else [[-34, 40], [-46, 22], [-34, 22], [-44, 4]]),
           (2, [[34, 40], [22, 22], [34, 22], [24, 4]] if not k else _arc(34, 24, 10, 10, 0, 360, 6))]
    out += [(2, _ray(0, 0, d, 66, 80)) for d in (210, 150, 90, 30, -30)]
    a = (128, -28)[k]
    return out + [(1, _ray(0, 0, a, -18, 60)), (1, _arc(0, 0, 7, 7, 0, 360, 5))] + ([(1, _arc(0, 0, 50, 50, a + 110, a + 24, 4)), (1, [[64, 8], [44, -2], [38, 18]])] if k else [])


def _chips(k: int = 0) -> list:
    """A paper of chips on the harbour wall; then one of them gone up in the air."""
    k %= 2
    out = [(0, [[-46, 6], [-22, -92], [22, -92], [46, 6], [-46, 6]]), (2, [[-38, -30], [38, -30]]), (2, [[-32, -54], [32, -54]])]
    for x, lean, h in ((-34, -14, 56), (-14, -4, 74), (8, 4, 66), (28, 14, 58)):
        if k and x == 8:
            continue
        out.append((1, [[x - 7, 6], [x - 7 + lean, h], [x + 7 + lean, h], [x + 7, 6]]))
    return out + ([(1, [[20, 80], [30, 92], [70, 62], [60, 50], [20, 80]]), (2, [[14, 60], [8, 48]]), (2, [[78, 88], [90, 96]])] if k else [(2, _arc(x, 92, 7, 8, 200, 20, 3)) for x in (-24, 4, 32)])


def _boat(k: int = 0) -> list:
    """A little boat with a lantern on its mast: far off, then near."""
    k %= 2
    if not k:
        return [(0, _hull(30, -6, 0.7)), (0, [[30, 0], [30, 44]]), (1, _arc(30, 50, 7, 7, 0, 360, 5)), (1, _ray(30, 50, 40, 14, 26)), (1, _ray(30, 50, 140, 14, 26)), (2, _sea(-20, 5, 8)), (2, _sea(-48, 7, 6, -90, 90, 1)), (2, _sea(-78, 9, 4, -80, 80))]
    return [(0, _hull(0, -28, 2.0)), (0, [[-6, -12], [-6, 74]]), (0, [[6, -6], [6, 58], [58, -2], [6, -6]]), (1, _arc(-6, 84, 10, 10, 0, 360, 6)), *[(1, _ray(-6, 84, d, 18, 34)) for d in (20, 160, 200, -20)],
            (2, _sea(-62, 8, 8)), (2, _sea(-86, 7, 6, -84, 84, 1)), (1, [[-50, -34], [50, -34]])]


def _porthole(k: int = 0) -> list:
    """A porthole: blind with fog; then a patch wiped clear and an eye at it."""
    k %= 2
    out = [(0, _arc(0, 0, 92, 92, 90, 450, 16)), (0, _arc(0, 0, 70, 70, 90, 450, 14))] + [(2, _arc(81 * math.cos(a), 81 * math.sin(a), 4, 4, 0, 360, 3)) for a in (0.78, 2.36, 3.93, 5.5)]
    if not k:
        return out + [(2, [[-w, y + 4], [-w / 3, y - 4], [w / 3, y + 4], [w, y - 4]]) for w, y in ((44, 40), (60, 14), (60, -14), (44, -40))]
    return out + [(1, [[-52, 0], [-26, 24], [0, 32], [26, 24], [52, 0], [26, -22], [0, -28], [-26, -22], [-52, 0]]), (1, _arc(6, 2, 16, 16, 0, 360, 8)), (1, _arc(8, 3, 4, 4, 0, 360, 3))]


def _polestar(k: int = 0) -> list:
    """A small boat and the star it steers by; then the star is nearly overhead."""
    k %= 2
    x, y, r = ((52, 58, 24), (20, 56, 42))[k]
    star = [[x, y + r], [x + r * .22, y + r * .22], [x + r, y], [x + r * .22, y - r * .22], [x, y - r], [x - r * .22, y - r * .22], [x - r, y], [x - r * .22, y + r * .22], [x, y + r]]
    bx = (-58, -10)[k]
    out = [(1, star), (0, _hull(bx, -46, 0.9)), (0, [[bx, -38], [bx, 6], [bx + 30, -30], [bx, -30]]), (2, _sea(-62, 6, 8)), (2, _sea(-84, 6, 6, -80, 80, 1))]
    n = 4 if not k else 1
    return out + [(2, [[bx + 24 + (x - bx - 44) * (i + .2) / n, -2 + (y - r) * (i + .2) / n], [bx + 24 + (x - bx - 44) * (i + .65) / n, -2 + (y - r) * (i + .65) / n]]) for i in range(n)] + ([(1, _ray(x, y, d, 40, 54)) for d in (45, 135, 225, 315)] if k else [])


def _candle(k: int = 0) -> list:
    """A candle in a gale: the flame blown flat; then it stands straight up again."""
    k %= 2
    out = [(0, [[-18, -72], [-18, 6], [18, 6], [18, -72]]), (0, [[0, 6], [0, 18]]), (0, [[-52, -60], [-40, -80], [40, -80], [52, -60], [-52, -60]]), (0, _arc(58, -66, 13, 13, 120, -120, 5)), (0, [[10, 6], [10, -14], [4, -20], [4, 6]])]
    if k:
        return out + [(1, [[0, 18], [-18, 36], [-14, 58], [0, 94], [14, 58], [18, 36], [0, 18]]), (1, [[0, 28], [-6, 42], [0, 58], [6, 42], [0, 28]])] + [(1, _ray(0, 50, d, 38, 58)) for d in (0, 35, 145, 180)]
    return out + [(1, [[0, 18], [12, 36], [40, 44], [78, 34], [48, 24], [22, 14], [0, 18]])] + [(2, [[-98, y], [x, y], [x + 12, y + 8], [x + 6, y + 18], [x - 6, y + 14]]) for x, y in ((-34, 58), (-46, 26), (-20, 80))]


def _anchor(k: int = 0) -> list:
    """An anchor going down on its rope; then its flukes in the sea bed, and the rope tight."""
    k %= 2
    y = (12, -14)[k]
    a = [(0, _arc(0, 62 + y, 11, 11, 270, -90, 7)), (0, [[0, 51 + y], [0, -56 + y]]), (0, [[-30, 34 + y], [30, 34 + y]]), (0, _arc(0, -8 + y, 58, 50, 190, 350, 8)), *[(0, [[s * 72, -8 + y], [s * 57, 4 + y], [s * 46, -14 + y]]) for s in (-1, 1)]]
    if k:
        return a + [(1, [[0, 59], [0, 100]]), (2, [[-100, -54], [-70, -62], [-40, -52], [-14, -62], [14, -54], [40, -62], [70, -52], [100, -62]]), *[(2, _ray(s * 58, -46, 90 - s * d, 16, 32)) for s in (-1, 1) for d in (10, 60)]]
    return a + [(1, [[0, 85], [-14, 90], [10, 95], [0, 100]]), *[(2, _arc(x, yy, 6, 6, 0, 360, 5)) for x, yy in ((-62, 48), (64, 60), (-78, 84))]]


def _wall(k: int = 0) -> list:
    """The harbour wall with its back to nothing: a wave rears up at it; then it has broken, and the wall has not."""
    k %= 2
    wall = [(0, [[14, -92], [14, 30], [96, 30], [96, -92], [14, -92]]), *[(0, [[14, y], [96, y]]) for y in (-10, -50)], *[(0, [[x, a], [x, b]]) for x, a, b in ((56, 30, -10), (36, -10, -50), (76, -10, -50), (56, -50, -92))]]
    if not k:
        return wall + [(2, _crest(-36, 54, 1.15)), (2, _crest(-48, -6, 1.0)), (2, _sea(-66, 8, 4, -104, 4)), (1, [[44, 30], [44, 52], [66, 52], [66, 30]])]
    return wall + [(2, _sea(-66, 8, 5, -100, 14)), (2, _sea(-88, 6, 4, -96, 8, 1)), *[(2, _ray(10, 10, d, a, a + 28)) for d, a in ((92, 44), (112, 40), (132, 46), (152, 38), (172, 34))], (1, [[44, 30], [44, 52], [66, 52], [66, 30]]), *[(1, _ray(55, 52, d, 12, 30)) for d in (50, 90, 130)]]


def _horn(k: int = 0) -> list:
    """The foghorn on the roof of its hut, seen from the front: quiet; then it speaks, both ways at once."""
    k %= 2
    hut = [(0, [[-34, -88], [-34, -42], [34, -42], [34, -88], [-34, -88]]), (0, [[-46, -42], [46, -42]]), (0, [[-9, -88], [-9, -62], [9, -62], [9, -88]])]
    horn = [(0, _arc(0, 12, 44, 44, 0, 360, 14)), (1, _arc(0, 12, 17, 17, 0, 360, 6)), *[(0, [[x, -42], [x, -27]]) for x in (-12, 12)]]
    return hut + horn + [(2, _arc(0, 12, r, r, mid + 32, mid - 32, 3)) for r in ((60, 76, 92) if k else (60,)) for mid in (0, 180)]


def _many(k: int = 0) -> list:
    """FOUR OF THEM: 0 waves, 1 fins, 2 boats with their lanterns lit."""
    k %= 3
    if k == 0:
        return [(0, _crest(x, y, 0.86)) for x, y in ((-48, 58), (48, 34))] + [(0, _crest(x, y, 0.98)) for x, y in ((-40, -22), (44, -52))] + [(2, _sea(-90, 6, 8))]
    if k == 1:
        fin = lambda x, y, s: [[x - 34 * s, y], [x - 20 * s, y + 26 * s], [x + 16 * s, y + 52 * s], [x + 12 * s, y + 24 * s], [x + 26 * s, y]]      # noqa: E731
        return [(0, fin(x, y, s)) for x, y, s in ((-54, 34, 0.9), (44, 46, 0.7), (-28, -40, 1.25), (58, -58, 1.05))] + [(2, _sea(y, 4, 4, a, b)) for y, a, b in ((26, -100, -10), (38, 8, 90), (-52, -84, 24), (-72, 12, 100))]
    out = []
    for x, y, s in ((-54, 40, 0.8), (46, 54, 0.62), (-36, -44, 1.12), (56, -34, 0.95)):
        out += [(0, [*_hull(x, y, s), [x, y + 8 * s], [x, y + 36 * s]]), (1, _arc(x, y + 45 * s, 9 * s, 9 * s, 0, 360, 4)), (1, _ray(x, y + 45 * s, 45, 14 * s, 26 * s)), (1, _ray(x, y + 45 * s, 135, 14 * s, 26 * s))]
    return out + [(2, _sea(-78, 6, 4))]


def _brolly(k: int = 0) -> list:
    """An umbrella: 0 the drops bouncing off it, 1 tipped back, the rain over and the sun looking round it."""
    k %= 2
    top = _arc(0, 0, 88, 66, 180, 0, 10)
    hem = [(0, _arc(x, 0, 22, 12, 180, 0, 4)) for x in (-66, -22, 22, 66)]
    own = [(0, top), *hem, (1, [[0, 12], [0, -70]]), (1, _arc(12, -70, 12, 14, 180, 360, 5)), (0, [[0, 66], [0, 80]]), (0, [[0, 66], [-30, 44], [-44, 0]]), (0, [[0, 66], [30, 44], [44, 0]])]
    if k:
        return _all(own, scale=0.82, turn=38, dx=22, dy=-8) + [(2, _arc(-66, 66, 18, 18, 0, 360, 8)), *[(2, _ray(-66, 66, d, 25, 36)) for d in (60, 120, 180, 240)]]
    return own + [(2, [[x, y], [x - 7, y - 16]]) for x, y in ((-84, 78), (-46, 98), (46, 98), (90, 76))]


def _spyglass(k: int = 0) -> list:
    """A telescope tipped up at a star; then what it shows once it is level: a round of sea with a boat in it."""
    k %= 2
    if k:
        return [(0, _arc(0, 0, 90, 90, 90, 450, 16)), (0, _arc(0, 0, 76, 76, 90, 450, 14)), (1, [*_hull(8, -8, 0.8), [8, -2], [8, 48], [38, 4], [8, 4]]), (2, _sea(-24, 5, 6, -70, 70)), (2, _sea(-46, 5, 4, -56, 56, 1))]
    tube = [(0, [[-66, -9], [-66, 9], [-14, 12], [-14, -12], [-66, -9]]), (0, [[-14, -15], [-14, 15], [44, 20], [44, -20], [-14, -15]]), (1, [[-78, -12], [-78, 12]]), (0, [[-78, 0], [-66, 0]])]
    legs = [(0, [[-10, -8], [-10, -34]]), (0, [[-40, -92], [-10, -34], [20, -92]]), (0, [[-10, -34], [-10, -86]])]
    return _all(tube, turn=36, dx=-10, dy=6) + legs + [(2, [[72, 98], [76, 84], [92, 80], [76, 76], [72, 62], [68, 76], [52, 80], [68, 84], [72, 98]]), (2, [[88, 40], [94, 40]]), (2, [[22, 92], [28, 92]])]


def _bell(k: int = 0) -> list:
    """The ship's bell, swung one way and then the other, its rope flying."""
    s = (1, -1)[k % 2]
    bell = [(0, [[-14, 46], [-24, 34], [-32, -14], [-54, -40], [54, -40], [32, -14], [24, 34], [14, 46], [-14, 46]]), (0, [[-45, -28], [45, -28]]), (1, _arc(-10, -52, 11, 11, 0, 360, 6)), (1, [[-10, -62], [2, -78], [-10, -92]])]
    return _all(bell, turn=24 * s, dy=4) + [(0, [[-40, 84], [40, 84]]), (0, [[0, 84], [-s * 20, 48]])] + [(2, _arc(s * 24, -30, r, r, (-70 if s > 0 else 250), (-10 if s > 0 else 190), 4)) for r in (62, 78)] + [(2, _arc(-s * 24, 0, 74, 74, (190 if s > 0 else -10), (150 if s > 0 else 30), 3))]


def _ring(k: int = 0) -> list:
    """A lifebuoy on its line: thrown, then on the water."""
    k %= 2
    if k:
        x, y = 0, 8
        out = [(0, _arc(x, y, 74, 34, 0, 360, 14)), (0, _arc(x, y, 38, 14, 0, 360, 9)), *[(1, [[x + 38 * math.cos(a), y + 14 * math.sin(a)], [x + 74 * math.cos(a), y + 34 * math.sin(a)]]) for a in (0.6, 0.9, 2.2, 2.5, 3.8, 4.1, 5.4, 5.7)]]
        return out + [(2, _sea(-36, 7, 8)), (2, _sea(-62, 7, 6, -84, 84, 1)), (1, [[70, 18], [92, 50], [80, 92]])]
    out = [(0, _arc(14, 12, 72, 72, 0, 360, 15)), (0, _arc(14, 12, 40, 40, 0, 360, 10))]
    out += [(1, [[14 + r0 * math.cos(math.radians(a)), 12 + r0 * math.sin(math.radians(a))] for r0 in (40, 72)]) for c in (45, 135, 225, 315) for a in (c - 11, c + 11)]
    return out + [(2, [[-42, -34], [-70, -52], [-62, -74], [-92, -78], [-98, -98]])]


def _ice(k: int = 0) -> list:
    """A heart in a block of ice: 0 frozen in, 1 the ice cracked, 2 out of it, with a flame of its own."""
    k %= 3
    hrt = lambda s, y: [[s * a, y + s * b] for a, b in ((0, -88), (-80, 2), (-92, 40), (-62, 76), (-26, 72), (0, 42), (26, 72), (62, 76), (92, 40), (80, 2), (0, -88))]     # noqa: E731
    if k == 2:
        return [(1, hrt(0.74, -24)), (0, [[-20, 34], [-28, 58], [-8, 96], [2, 74], [14, 86], [26, 56], [18, 34]]), (0, [[-4, 38], [-6, 54], [4, 66], [8, 50], [4, 38]]), *[(2, [[s * 74, -84], [s * 62, -74], [s * 86, -70], [s * 98, -84], [s * 74, -84]]) for s in (-1, 1)], *[(0, _ray(0, -20, d, 76, 94)) for d in (0, 28, 152, 180)]]
    out = [(0, [[-74, -88], [-74, 58], [46, 58], [46, -88], [-74, -88]]), (0, [[-74, 58], [-42, 88], [78, 88], [46, 58]]), (0, [[78, 88], [78, -56], [46, -88]]), (1, _all([(1, hrt(0.5, 0))], dx=-14, dy=-16)[0][1])]
    if k == 0:
        return out + [(2, [[-62, 40], [-62, 14]]), (2, [[-54, 44], [-54, 30]]), (2, [[58, 40], [68, 50]]), *[(2, _ray(-92, 84, d, -10, 10)) for d in (0, 60, 120)]]
    return out + [(2, [[-20, 58], [-6, 40], [-20, 30], [-2, 16]]), (2, [[46, -30], [30, -36], [36, -52], [20, -58]]), (2, [[-74, -40], [-56, -46], [-60, -60]]), *[(2, _ray(-14, 58, d, 40, 58)) for d in (60, 90, 120)]]


def _tagged(k: int = 0) -> list:
    """A captain's cap with a price tag on a string, swinging."""
    s = (1, -1)[k % 2]
    cap = [(0, [[-58, 6], [-80, 40], [-54, 66], [0, 74], [54, 66], [80, 40], [58, 6], [-58, 6]]), (0, [[-58, 6], [-58, -14], [58, -14], [58, 6]]), (0, _arc(0, -12, 62, 26, 180, 360, 7)), (1, _arc(0, 36, 13, 13, 0, 360, 6)), (1, [[0, 60], [0, 12]])]
    tag = _all([(2, [[0, 0], [-14, -14], [-14, -52], [14, -52], [14, -14], [0, 0]]), (2, _arc(0, -14, 4, 4, 0, 360, 4)), (1, [[8, -24], [-8, -24], [-8, -33], [8, -33], [8, -42], [-8, -42]]), (1, [[0, -20], [0, -46]])], turn=30 * s, dx=62, dy=-40)
    return cap + [(2, [[58, -4], [66, -24], [62, -44]])] + tag


def _sent_back(k: int = 0) -> list:
    """An envelope turned round and sent back where it came from; then flying."""
    k %= 2
    env = [(0, [[-60, -38], [-60, 38], [60, 38], [60, -38], [-60, -38]]), (0, [[-60, 38], [0, -6], [60, 38]]), (0, [[-60, -38], [-18, 6]]), (0, [[60, -38], [18, 6]])]
    if k:
        return _all(env, scale=0.86, turn=14, dx=-22, dy=8) + [(1, _arc(20, 8, 70, 76, 75, -8, 6)), (1, [[24, 94], [38, 82], [30, 66]]), *[(2, [[x, y], [x + 34, y + 8]]) for x, y in ((46, -4), (38, -28), (28, -52))], (1, [[-92, -30], [-98, -58]])]
    return _all(env, dy=-34) + [(1, [[62, 26], [62, 66], [44, 80], [-44, 80], [-62, 66], [-62, 30]]), (1, [[-80, 48], [-62, 26], [-44, 48]]), (2, [[-14, 56], [14, 56]])]


def _gem(k: int = 0) -> list:
    """A diamond half under the earth; then dug out, and it shines."""
    k %= 2
    cut = [(0, [[-62, 22], [-36, 54], [36, 54], [62, 22], [0, -54], [-62, 22]]), (0, [[-62, 22], [62, 22]]), (0, [[-36, 54], [-22, 22], [0, 54], [22, 22], [36, 54]]), (0, [[-22, 22], [0, -54], [22, 22]])]
    if k:
        return _all(cut, dy=4) + [(1, _ray(0, 8, d, 78, 98)) for d in (20, 55, 90, 125, 160, 205, 335)] + [(2, _sea(-74, 7, 6))]
    top = [(0, [[-50, 2], [-62, 22], [-36, 54], [36, 54], [62, 22], [50, 2]]), (0, [[-62, 22], [62, 22]]), (0, [[-36, 54], [-22, 22], [0, 54], [22, 22], [36, 54]])]
    return _all(top, turn=-12) + [(2, [[-100, -22], [-72, 2], [-40, -8], [-10, 8], [22, -6], [56, 0], [100, -20]]), *[(2, [[x, y], [x + 16, y - 5]]) for x, y in ((-70, -34), (-20, -28), (36, -34), (-46, -62), (10, -58), (62, -60))], (1, _ray(20, 62, 60, 12, 30)), (1, _ray(20, 62, 95, 12, 30))]


def _mole(k: int = 0) -> list:
    """A mole out of his hill: a crown hangs over him; then it is on."""
    k %= 2
    y = (62, 40)[k]
    out = [(0, [[-42, -40], [-42, 2], [-30, 28], [0, 40], [30, 28], [42, 2], [42, -40]]), (0, _arc(0, 0, 13, 9, 0, 360, 7)), *[(0, _arc(s * 18, 18, 3, 3, 0, 360, 3)) for s in (-1, 1)], *[(0, [[s * 16, -4], [s * 36, -10]]) for s in (-1, 1)],
           *[(0, [[s * 42, -20], [s * 62, -14], [s * 66, -26], [s * 56, -36]]) for s in (-1, 1)], (2, [[-100, -84], [-74, -56], [-46, -40], [46, -40], [74, -56], [100, -84]]), (2, [[-40, -66], [-24, -72]]), (2, [[24, -64], [42, -72]])]
    crown = [[-30, y], [-36, y + 32], [-16, y + 16], [0, y + 38], [16, y + 16], [36, y + 32], [30, y], [-30, y]]
    return out + [(1, crown)] + ([(1, _ray(0, y + 14, d, 50, 64)) for d in (10, 45, 135, 170)] if k else [])


def _mic(k: int = 0) -> list:
    """A ribbon microphone; then sparks off it."""
    k %= 2
    out = [(0, [[-30, 20], [-30, 66], [-16, 88], [16, 88], [30, 66], [30, 20], [16, 0], [-16, 0], [-30, 20]]), *[(0, [[-30, y], [30, y]]) for y in (30, 44, 58)], (0, _arc(0, 34, 46, 50, 180, 360, 7)), (0, [[0, -16], [0, -74]]), (0, _arc(0, -84, 36, 11, 180, 0, 6)), (0, [[-36, -84], [36, -84]])]
    return out + ([(1, _ray(0, 44, d, 58, 96)) for d in (8, 32, 148, 172)] + [(1, [[s * 84, 66], [s * 88, 78], [s * 92, 66], [s * 88, 54], [s * 84, 66]]) for s in (-1, 1)] if k else [(1, _arc(0, 44, r, r, a, a + 40, 3)) for r in (62, 80) for a in (-20, 160)])


def _float(k: int = 0) -> list:
    """A butterfly; then a bee."""
    if k % 2:
        return [(0, _arc(0, -8, 48, 30, 0, 360, 12)), (0, _arc(58, 2, 19, 19, -120, 120, 6)), *[(1, _arc(x, -8, 6, 30 * math.sqrt(1 - (x / 48) ** 2), 90, -90, 4)) for x in (-24, -4, 16)], (2, _arc(-8, 46, 20, 28, 250, -70, 8)), (2, _arc(20, 46, 18, 26, 250, -70, 8)),
                (0, [[64, 20], [72, 40], [80, 42]]), (0, [[-48, -8], [-64, -10]]), (2, [[-98, -40], [-86, -26], [-74, -36], [-80, -48], [-90, -42]])]
    out = []
    for s in (-1, 1):
        out += [(0, [[s * 5, 10], [s * 40, 70], [s * 80, 76], [s * 92, 44], [s * 66, 6], [s * 5, -2]]), (0, [[s * 5, -4], [s * 56, -10], [s * 72, -40], [s * 48, -70], [s * 20, -50], [s * 5, -16]]), (1, _arc(s * 62, 46, 12, 12, 0, 360, 6)), (1, _arc(s * 46, -38, 8, 8, 0, 360, 5)), (2, [[0, 26], [s * 10, 52], [s * 22, 60]])]
    return out + [(2, [[0, 26], [0, -48]])]


def _papers(k: int = 0) -> list:
    """Bundles of the morning's papers, tied with string: two; then a third thrown on top."""
    def bundle(x, y, turn=0):
        return _all([(0, _rect(44, 20)), (0, [[-44, -7], [44, -7]]), (0, [[-44, 7], [44, 7]]), (1, [[0, -20], [0, 20]]), (1, [[0, 20], [-12, 30], [0, 20], [12, 30]])], turn=turn, dx=x, dy=y)
    out = bundle(-40, -66) + bundle(50, -66, 0) + [(2, [[-100, -88], [100, -88]])]
    return out + (bundle(6, -16, 0) + bundle(-6, 52, 14) + [(2, [[-66, 70], [-84, 78]]), (2, [[-62, 40], [-82, 40]])] if k % 2 else bundle(14, 26, -16) + [(2, [[-44, 50], [-62, 62]]), (2, [[-40, 26], [-62, 30]])])


def _sailor(k: int = 0) -> list:
    """THE ROLY-POLY SAILOR: 0 knocked right over, 1 straight back up, grinning, 2 rocking the other way."""
    k %= 3
    body = [(0, _arc(0, -40, 58, 48, 158, 382, 12)), (0, [[-54, -22], [-34, 20], [-28, 44]]), (0, [[54, -22], [34, 20], [28, 44]]), (0, [[-34, 44], [34, 44]]), (1, [[-34, 44], [-38, 66], [38, 66], [34, 44]]), (0, [[-34, 14], [0, -14], [34, 14]]), (1, _arc(0, -44, 11, 11, 0, 360, 6)),
            *[(0, [[s * 12, 34], [s * 12, 26]]) for s in (-1, 1)], (0, _arc(0, 18, 13, 9, 200, 340, 4) if k else [[-8, 12], [8, 14]])]
    if k == 0:
        return _all(body, scale=0.9, turn=-82, dx=-14, dy=-30) + [(2, [[-100, -84], [100, -84]]), *[(2, _arc(-30, -40, r, r, 128, 74, 4)) for r in (88, 104)]]
    if k == 1:
        return body + [(2, [[-100, -90], [100, -90]]), *[(2, _ray(0, 40, d, 58, 80)) for d in (30, 65, 115, 150)]]
    return _all(body, scale=0.94, turn=26, dx=4, dy=2) + [(2, [[-100, -90], [100, -90]]), (2, _arc(0, -20, 98, 98, 50, 20, 3))]


def _bull(k: int = 0) -> list:
    """A bull: head up; then head down, steam out of its nose."""
    k %= 2
    y = (0, -14)[k]
    out = [(0, [[-34, 34 + y], [-28, -10 + y], [-20, -50 + y], [20, -50 + y], [28, -10 + y], [34, 34 + y], [-34, 34 + y]]), (0, _arc(0, -44 + y, 25, 19, 0, 360, 9)), *[(1, _arc(s * 9, -44 + y, 4, 5, 0, 360, 4)) for s in (-1, 1)], *[(0, [[s * 32, 24 + y], [s * 60, 14 + y], [s * 34, 6 + y]]) for s in (-1, 1)]]
    out += [(2, [[s * 28, 34 + y], [s * 62, 42 + y], [s * (84, 92)[k], (84, 62)[k] + y], [s * (70, 58)[k], 60 + y], [s * 30, 50 + y], [s * 14, 34 + y]]) for s in (-1, 1)]
    out += [(1, [[s * 24, (14, 18)[k] + y], [s * 10, (14, 8)[k] + y]]) for s in (-1, 1)]
    return out + ([(1, [[s * 22, -66], [s * 44, -78], [s * 54, -66], [s * 74, -82], [s * 88, -72]]) for s in (-1, 1)] if k else [])


def _kettle(k: int = 0) -> list:
    """A kettle coming to the boil; then its lid goes up."""
    k %= 2
    out = [(0, [[-42, -70], [-56, -30], [-44, 12], [-24, 22], [24, 22], [44, 12], [56, -30], [42, -70], [-42, -70]]), (0, [[52, -34], [78, -10], [84, 18], [96, 14]]), (0, [[48, -4], [66, 10], [72, 24], [84, 18]]), (0, _arc(-54, -18, 28, 28, 100, 262, 6)), *[(1, [[x, -96], [x - 5, -86], [x, -76]]) for x in (-30, -10, 10, 30)]]
    lid = [(0, _arc(0, 0, 26, 12, 180, 0, 5)), (0, [[-26, 0], [26, 0]]), (0, _arc(0, 17, 5, 5, 0, 360, 4))]
    if k:
        return out + _all(lid, turn=24, dx=-6, dy=64) + [(2, [[x, 30], [x - 6, 40], [x + 4, 50]]) for x in (-18, 14)] + [(2, _ray(-6, 64, d, 40, 58)) for d in (30, 65, 115, 150)] + [(2, [[88, 30], [96, 48], [84, 62], [94, 80]])]
    return out + _all(lid, dy=22) + [(2, [[88, 30], [94, 42], [86, 52], [92, 64]])]


def _wellies(k: int = 0) -> list:
    """A pair of wellingtons walking off by themselves, a print behind."""
    k %= 2

    def boot(x, y, turn):
        return _all([(0, [[-18, 50], [-16, -10], [-22, -44], [44, -44], [40, -22], [16, -12], [18, 50], [-18, 50]]), (1, [[-17, 34], [17, 34]]), (0, [[-22, -36], [43, -36]])], scale=0.95, turn=turn, dx=x, dy=y)
    prints = [(2, _arc(x, -78, 11, 5, 0, 360, 5)) for x in ((-88, -62) if not k else (-90, -66, -38))]
    return (boot(-34, -14, 0) + boot(48, 14, 18) if not k else boot(-12, 14, -20) + boot(52, -14, 0)) + prints + [(2, [[-60 + 20 * k, 60], [-80 + 20 * k, 60]]), (2, [[-58 + 20 * k, 40], [-84 + 20 * k, 40]])]


def _gull(k: int = 0) -> list:
    """A gull with somebody's chip in its beak: on a post, very pleased; then off with it."""
    k %= 2
    if k:
        return [(0, [[-98, 58], [-62, 66], [-30, 44], [-10, 14], [10, 14], [38, 50], [68, 74], [98, 70]]), (0, [[-98, 58], [-60, 40], [-34, 2], [-54, -20], [-30, -22], [4, -18], [34, 0], [98, 70]]), (0, _arc(50, 6, 17, 15, 250, -40, 7)), (0, _arc(54, 9, 3, 3, 0, 360, 3)), (1, [[66, 4], [88, -4], [64, -8]]), (1, [[74, -34], [82, 16], [92, 14], [84, -36], [74, -34]]), *[(2, [[x, y], [x - 24, y - 4]]) for x, y in ((-60, -36), (-30, -50), (0, -40))]]
    return [(0, [[-70, -8], [-40, 14], [0, 20], [16, 40]]), (0, [[-70, -8], [-34, -34], [10, -34], [36, -8], [42, 30]]), (0, _arc(28, 48, 18, 16, 215, -40, 9)), (0, _arc(33, 51, 3, 3, 0, 360, 3)), (0, [[-58, -4], [-20, -14], [14, 0]]), (1, [[45, 52], [70, 44], [44, 38]]), (1, [[56, 12], [64, 76], [76, 74], [68, 10], [56, 12]]),
            (2, [[-6, -34], [-6, -54]]), (2, [[8, -34], [8, -54]]), (2, [[-30, -96], [-30, -54], [32, -54], [32, -96]])]


def _burger(k: int = 0) -> list:
    """A burger; then a bite out of it, and still plenty left."""
    k %= 2
    if not k:
        return [(0, [[-76, 16], [-70, 48], [-40, 72], [0, 78], [40, 72], [70, 48], [76, 16], [-76, 16]]), (1, [[-84, 4], [84, 4], [84, -16], [-84, -16], [-84, 4]]), (2, _sea(-26, 7, 10, -86, 86)), (0, [[-76, -40], [-70, -66], [70, -66], [76, -40], [-76, -40]]), *[(0, [[x, y], [x + 8, y + 3]]) for x, y in ((-40, 48), (-8, 58), (24, 50), (0, 34))]]
    return [(0, [[42, 34], [30, 46], [40, 70], [0, 78], [-40, 72], [-70, 48], [-76, 16], [34, 16], [42, 34]]), (1, [[30, 4], [-84, 4], [-84, -16], [24, -16], [36, -6], [30, 4]]), (2, _sea(-26, 7, 7, -86, 22)), (0, [[30, -40], [-76, -40], [-70, -66], [44, -66], [36, -52], [30, -40]]),
            *[(0, [[x, y], [x + 8, y + 3]]) for x, y in ((-40, 48), (-8, 58), (-10, 34))], *[(1, _arc(x, y, 5, 4, 0, 360, 4)) for x, y in ((62, -50), (76, -66), (64, 6))]]


def _sunrain(k: int = 0) -> list:
    """The sun on its own; then a cloud across it, and rain."""
    if k % 2:
        cloud = [[-70, -10], [-86, 10], [-70, 32], [-46, 32], [-30, 54], [2, 56], [20, 38], [46, 42], [66, 24], [62, 0], [44, -10], [-70, -10]]
        return [(0, cloud), (1, _arc(36, 54, 34, 34, 110, -20, 6)), *[(1, _ray(36, 54, d, 44, 60)) for d in (100, 60, 20)], *[(2, [[x, y], [x - 9, y - 22]]) for x, y in ((-54, -22), (-20, -22), (14, -22), (46, -22), (-40, -58), (-4, -58), (30, -58))]]
    return [(1, _arc(0, 0, 46, 46, 0, 360, 14)), *[(1, _ray(0, 0, 30 * i + 15, 60, (92, 78)[i % 2])) for i in range(12)]]


def _masks(k: int = 0) -> list:
    """Two masks on one stick: the glad one in front; then the sad one."""
    k %= 2

    def mask(x, y, s, glad, turn):
        lips = _arc(0, -16, 28, 20, 190, 350, 5) if glad else _arc(0, -40, 26, 18, 160, 20, 5)
        return _all([(0 if glad else 2, [[-50, 50], [-50, 0], [-34, -44], [0, -66], [34, -44], [50, 0], [50, 50], [0, 38], [-50, 50]]), *[(0 if glad else 2, _arc(e * 21, 14, 11, 7, 180 if glad else 360, 0 if glad else 180, 4)) for e in (-1, 1)], (1, lips)], scale=s, turn=turn, dx=x, dy=y)
    front, back = mask(-14, 8, 1.15, not k, 6), mask(58, 38, 0.62, bool(k), -16)
    return front + back + [(1, [[-20, -68], [-28, -98]])]


def _uphill(k: int = 0) -> list:
    """A boulder and somebody small pushing it uphill; then nearly there."""
    k %= 2
    x, y = ((-14, -14), (34, 30))[k]
    man = [(1, _arc(x - 52, y - 2, 8, 8, 0, 360, 6)), (1, [[x - 56, y - 10], [x - 64, y - 38], [x - 54, y - 54], [x - 62, y - (72, 74)[k]]]), (1, [[x - 64, y - 38], [x - 82, y - 52], [x - 92, y - 80 - 4 * k]]), (1, [[x - 57, y - 16], [x - 38, y - 12]]), (1, [[x - 58, y - 20], [x - 36, y - 26]])]
    return [(0, [[x + 38 * math.cos(math.radians(a)), y + (38, 34)[i % 2] * math.sin(math.radians(a))] for i, a in enumerate(range(0, 361, 40))]), (0, [[x - 10, y + 16], [x + 4, y + 6], [x - 2, y - 8]]), (2, [[-100, -98], [96, 28 - 14]]), *man, (2, [[96, 14], [96, 52], [78, 44], [96, 36]] if k else [[96, 14], [96, 60], [76, 51], [96, 42]])]


def _patched(k: int = 0) -> list:
    """A boat whose sail is all patches; then full of wind."""
    k %= 2
    b = (0, 16)[k]
    return [(0, [[-60, -56], [-44, -84], [44, -84], [62, -56], [-60, -56]]), (0, [[-20, -56], [-20, 92]]), (0, [[-14, 84], [26 + b, 40], [54 + b, -14], [58, -42], [-14, -42], [-14, 84]]), (0, [[-26, 72], [-52 - b, 0], [-64, -42], [-26, -42]]),
            (1, _rect(11, 11, 4, 12)), (1, _rect(10, 9, 30, -20)), *[(1, [[x, y - 5], [x, y + 5]]) for x, y in ((-7, 12), (15, 12), (4, 23))], (1, [[-46, -10], [-36, -20]]), (1, [[-46, -20], [-36, -10]]),
            (2, _sea(-92, 5, 8, flip=k)), *([(2, [[x, y], [x + 26, y]]) for x, y in ((-98, 60), (-92, 40))] if k else [])]


def _block(k: int = 0) -> list:
    """A block of flats at night: three windows lit; then all but one."""
    lit = (1, 5, 6) if k % 2 == 0 else (0, 1, 2, 3, 5, 6, 8)
    out = [(0, [[-56, -92], [-56, 66], [30, 66], [30, -92]]), (0, [[30, 20], [84, 20], [84, -92]]), (0, [[-100, -92], [100, -92]]), (2, [[-44, 66], [-38, 78], [-12, 78], [-6, 66]]), (2, [[-38, 78], [-38, 92], [-12, 92], [-12, 78]])]
    out += [(1, _rect(8, 10, x, y)) for i, (x, y) in enumerate((x, y) for y in (42, 6, -30) for x in (-38, -13, 12)) if i in lit]
    return out + [(1, _rect(8, 9, 57, y)) for y in ((-6,) if k % 2 == 0 else (-6, -40))] + [(2, _arc(72, 72, 16, 16, 60, 300, 6))]


def _padlock(k: int = 0) -> list:
    """A harbour padlock and its key; then it is open, and the key is still in it."""
    k %= 2
    body = [(0, [[-50, -84], [-50, 4], [50, 4], [50, -84], [-50, -84]]), (1, _arc(0, -30, 10, 10, 250, -70, 7)), (1, [[-4, -39], [-8, -62], [8, -62], [4, -39]])]
    if k:
        return body + [(0, [[-32, 4], [-32, 58], [-24, 76], [0, 88], [24, 76], [32, 58], [32, 40]]), *[(2, _ray(0, 40, d, a, a + 20)) for d, a in ((20, 62), (50, 66), (130, 66), (160, 62))]]
    key = _all([(2, _arc(0, 0, 13, 13, 0, 360, 7)), (2, [[-13, 0], [-52, 0], [-52, -11]]), (2, [[-42, 0], [-42, -9]])], dx=88, dy=40, turn=20)
    return body + [(0, [[-32, 4], [-32, 34], [-24, 50], [0, 60], [24, 50], [32, 34], [32, 4]])] + key


def _specs(k: int = 0) -> list:
    """A pair of spectacles: fogged; then clear, with a glint."""
    k %= 2
    out = [*[(0, _arc(s * 46, 0, 38, 34, 0, 360, 12)) for s in (-1, 1)], (0, _arc(0, 2, 9, 9, 180, 0, 4)), *[(0, [[s * 84, 6], [s * 98, 16], [s * 92, 36]]) for s in (-1, 1)]]
    if k:
        return out + [(1, [[x - 14, 2], [x + 4, 20]]) for x in (-46, 46)] + [(1, [[x - 8, -12], [x + 14, 10]]) for x in (-46, 46)] + [(1, [[70, 52], [74, 64], [86, 68], [74, 72], [70, 84], [66, 72], [54, 68], [66, 64], [70, 52]])]
    return out + [(2, [[x - 26, y + 3], [x - 8, y - 3], [x + 8, y + 3], [x + 26, y - 3]]) for x in (-46, 46) for y in (12, -2, -16)]


def _tortoise(k: int = 0) -> list:
    """A very old tortoise; then he puts his neck out."""
    k %= 2
    dx = (0, 12)[k]
    return [(0, [[-68, -28], [-62, 8], [-36, 38], [0, 48], [36, 38], [62, 8], [68, -28], [-68, -28]]), (1, [[-22, -4], [-12, 22], [16, 22], [26, -4], [2, -18], [-22, -4]]), (1, [[-22, -4], [-60, 4]]), (1, [[26, -4], [60, 4]]), (1, [[-12, 22], [-26, 42]]), (1, [[16, 22], [28, 41]]),
            (2, [[66, -20], [72 + dx, (0, 26)[k]], [78 + dx, (14, 42)[k]], [92 + dx / 2, (14, 40)[k]], [98, (2, 26)[k]], [84, (-10, 12)[k]], [68, -28]]), (2, _arc(86 + dx / 3, (6, 32)[k], 2, 2, 0, 360, 3)), *[(2, [[x - 10, -28], [x - 12 + 6 * k, -56], [x + 10 + 6 * k, -56], [x + 10, -28]]) for x in (-42, 40)], (2, [[-68, -24], [-88, -34], [-66, -30]])]


def _bowtie(k: int = 0) -> list:
    """A dinner jacket's bow tie and a rose for the buttonhole; then the rose is in."""
    k %= 2
    tie = [(0, [[-8, 58], [-48, 78], [-48, 30], [-8, 50]]), (0, [[8, 58], [48, 78], [48, 30], [8, 50]]), (0, _rect(8, 9, 0, 54)), (2, [[-30, 84], [-92, 58], [-98, -90]]), (2, [[30, 84], [92, 58], [98, -90]]), (2, [[-48, 40], [-56, 0], [0, -84]]), (2, [[48, 40], [56, 0], [0, -84]]), *[(2, _arc(0, y, 3, 3, 0, 360, 4)) for y in (18, -14)]]
    x, y = ((-2, -52), (66, 14))[k]
    return tie + [(1, [[x + p[0], y + p[1]] for p in _coil(1.6, 2, (20, 17)[k], 10)]), (1, [[x, y - 20], [x + 4, y - 44]]), (1, [[x + 2, y - 30], [x + 16, y - 24]])]


def _knight(k: int = 0) -> list:
    """A chess knight; then over the rest of the board, two up and one across."""
    k %= 2
    horse = [(0, [[-34, -50], [-30, -20], [-6, 6], [-34, -2], [-46, 10], [-40, 26], [-10, 52], [-6, 70], [8, 56], [30, 38], [42, 4], [40, -50], [-34, -50]]), (0, _arc(-8, 32, 3, 3, 0, 360, 4)), (0, [[-46, -50], [-46, -66], [52, -66], [52, -50], [-46, -50]])]
    if k:
        return _all(horse, scale=0.78, dx=34, dy=30) + [(1, [[-72, -84], [-72, 48], [-26, 48]]), (1, [[-44, 62], [-26, 48], [-44, 34]]), (2, _rect(18, 9, -72, -84)), (2, [[0, -40], [90, -40]]), (2, [[0, -62], [90, -62]]), *[(2, [[x, -40], [x, -62]]) for x in (0, 30, 60, 90)]]
    return _all(horse, scale=1.1, dy=16) + [(1, [[24, 58], [42, 44], [54, 14], [54, -24]]), (2, [[-100, -82], [100, -82]]), *[(2, [[x, -82], [x, -98]]) for x in (-80, -40, 0, 40, 80)]]


def _cock(k: int = 0) -> list:
    """A weathercock on the wind; then the wind goes round and so does he."""
    s = (1, -1)[k % 2]
    bird = [(0, [[-46, 20], [-30, 34], [-4, 26], [14, 46], [20, 66], [36, 62], [48, 50], [34, 46], [34, 22], [14, 2], [-14, 0], [-34, 14], [-46, 20]]), (1, [[16, 66], [18, 80], [26, 72], [32, 80], [36, 64]]), (0, [[-46, 20], [-68, 48], [-58, 14], [-78, 18], [-34, 14]])]
    return [(role, [[s * x, y + 8] for x, y in st]) for role, st in bird] + [(2, [[0, 8], [0, -94]]), (2, [[-s * 70, -22], [s * 74, -22]]), (2, [[s * 58, -10], [s * 76, -22], [s * 58, -34]]), (2, [[-s * 70, -10], [-s * 58, -22], [-s * 70, -34]]), (1, _arc(0, -52, 40, 11, 180 if s > 0 else 0, 340 if s > 0 else -160, 6)), (2, [[-24, -94], [24, -94]])]


def _bear(k: int = 0) -> list:
    """A polar bear in dark glasses; then they slip, and he looks over them."""
    k %= 2
    y = (22, 2)[k]
    out = [(0, [[-58, -8], [-60, 26], [-48, 52], [-20, 66], [20, 66], [48, 52], [60, 26], [58, -8], [36, -44], [0, -56], [-36, -44], [-58, -8]]), *[(0, _arc(s * 50, 66, 16, 16, -60 if s > 0 else 0, 150 if s > 0 else 240, 5)) for s in (-1, 1)], (0, _arc(0, -16, 12, 8, 0, 360, 6)), (0, [[-14, -40], [0, -32], [14, -40]])]
    out += [(1, [[s * 8, y + 10], [s * 48, y + 12], [s * 42, y - 10], [s * 16, y - 12], [s * 8, y + 10]]) for s in (-1, 1)] + [(1, [[-8, y + 8], [8, y + 8]])]
    return out + ([(2, _arc(s * 24, 28, 4, 4, 0, 360, 4)) for s in (-1, 1)] if k else [(1, [[s * 18, y + 4], [s * 28, y - 6]]) for s in (-1, 1)]) + [(2, _ray(x, yy, d, -9, 9)) for x, yy in ((-88, 30), (90, 6)) for d in (30, 90, 150)]


def _starphone(k: int = 0) -> list:
    """A tin can on a string, and a star on the other end; then the string goes slack, nobody there."""
    k %= 2
    can = _all([(0, [[-24, 26], [-24, -26], [24, -26], [24, 26]]), (0, _arc(0, 26, 24, 8, 0, 360, 8)), (0, [[-24, 8], [24, 8]])], turn=(-38, 8)[k], dx=-58, dy=-56)
    star = [(1, [[66, 98], [73, 73], [98, 66], [73, 59], [66, 34], [59, 59], [34, 66], [59, 73], [66, 98]])]
    if k:
        return can + star + [(2, [[-54, -28], [-20, -70], [20, -84], [52, -60], [60, -10], [66, 32]])] + [(2, _arc(x, 20, 4, 4, 0, 360, 4)) for x in (-52, -30, -8)]
    return can + star + [(2, [[-40, -36], [52, 54]]), *[(2, _arc(-30 + 38 * i, -26 + 38 * i, 15, 15, a, a + 90, 3)) for i in (0, 1) for a in (90, 270)], (1, _ray(66, 66, 45, 38, 46)), (1, _ray(66, 66, -45, 30, 44))]


def _shield(k: int = 0) -> list:
    """A shield with the lighthouse on it, and the sea on the wrong side; then a bigger sea, and the same shield."""
    k %= 2
    out = [(0, [[-10, 76], [-10, 0], [2, -40], [36, -78], [70, -40], [82, 0], [82, 76], [36, 88], [-10, 76]]), (1, [[18, -36], [27, 26], [45, 26], [54, -36]]), (1, [[18, 26], [54, 26]]), (1, [[29, 26], [29, 44], [43, 44], [43, 26]]), (1, _arc(36, 44, 12, 10, 180, 0, 4)), *[(1, [[36 + s * 40, 56], [36 + s * 12, 36], [36 + s * 40, 18]]) for s in (-1, 1)]]
    if k:
        return out + [(2, _crest(-62, y, 0.85)) for y in (56, 6, -44)] + [(2, _sea(-84, 5, 4, -104, 0))]
    return out + [(2, _crest(-62, 10, 0.9)), (2, _crest(-62, -48, 0.9))]


def _crystal(k: int = 0) -> list:
    """A crystal ball with something turning in it; then what it sees: a cat, arching its back at the moon."""
    if k % 2:
        return [(0, [[-62, -72], [-54, -20], [-34, 20], [0, 32], [26, 14], [34, 26], [36, 48], [48, 34], [60, 34], [72, 46], [70, 20], [58, 6], [44, -8], [46, -72]]), (0, [[-62, -72], [-48, -72], [-40, -30], [-10, -16], [22, -28], [30, -72], [46, -72]]), (0, [[-54, -20], [-82, 0], [-88, 40], [-74, 62]]), *[(2, _arc(x, 24, 3, 4, 0, 360, 4)) for x in (52, 64)], (1, _arc(-14, 72, 24, 24, 0, 360, 10)), (1, [[-100, -74], [100, -74]])]
    return [(0, _arc(0, 16, 66, 66, 250, -70, 16)), (0, [[-46, -46], [46, -46], [60, -84], [-60, -84], [-46, -46]]), (1, _coil(1.8, 4, 40, 14)), *[(2, [[x, y + 9], [x, y - 9]]) for x, y in ((-86, 74), (88, 66))], *[(2, [[x - 9, y], [x + 9, y]]) for x, y in ((-86, 74), (88, 66))], (2, _arc(0, 16, 54, 54, 150, 110, 3))]


def _lens(k: int = 0) -> list:
    """A magnifying glass over a trail of prints, moving along it."""
    k %= 2
    x = (-26, 26)[k]
    foot = lambda a, b, s: [(1, _arc(a, b, 9 * s, 14 * s, 0, 360, 7)), (1, _arc(a, b - 22 * s, 6 * s, 6 * s, 0, 360, 5))]                      # noqa: E731
    out = [(0, _arc(x, 14, 46, 46, 0, 360, 14)), (0, [[x + 32, -20], [x + 64, -60], [x + 74, -52], [x + 40, -12]]), *foot(x, 24, 1.35)]
    for a, b in ((-86, -30), (-60, 72)) if k else ((44, 64), (84, 40)):
        out += foot(a, b, 0.7)
    return out + [(2, _arc(x, 14, 34, 34, 150, 110, 3))]


def _postkite(k: int = 0) -> list:
    """A kite with a letter tied to its tail; then it dives, and climbs again."""
    k %= 2
    kite = [(0, [[0, 58], [34, 14], [0, -46], [-34, 14], [0, 58]]), (1, [[0, 58], [0, -46]]), (1, [[-34, 14], [34, 14]])]
    note = _all([(1, _rect(17, 11)), (1, [[-17, 11], [0, -2], [17, 11]])], dx=(-60, 34)[k], dy=(-62, -70)[k], turn=(20, -14)[k])
    tail = [(2, [[4, -8], [-14, -26], [-4, -40], [-34, -46], [-46, -54]]), (2, [[-10, -30], [-22, -20]])] if not k else [(2, [[-52, 6], [-70, -26], [-36, -40], [-26, -70], [16, -72]]), (2, [[-62, -30], [-76, -40]])]
    return _all(kite, scale=0.9, turn=(-34, 30)[k], dx=(34, -30)[k], dy=(42, 48)[k]) + tail + note + [(2, _arc(x, y, 18, 10, 180, 0, 4)) for x, y in (((-66, 60), (-80, 16)) if not k else ((62, 62), (76, 16)))]


def _abc(k: int = 0) -> list:
    """Three nursery blocks, A, B and C, stacked; then in a row."""
    k %= 2
    at = ((-38, -50), (38, -50), (0, 26)) if not k else ((-68, -10), (0, -10), (68, -10))
    s = (34, 31)[k]
    a = [[[-16, -20], [0, 20], [16, -20]], [[-10, -5], [10, -5]]]
    b = [[[-12, -20], [-12, 20], [8, 18], [10, 6], [-12, 1], [12, -4], [12, -16], [-12, -20]]]
    c = [_arc(3, 0, 17, 20, 50, 310, 7)]
    out = []
    for (x, y), glyph in zip(at, (a, b, c)):
        out += [(0, _rect(s, s, x, y))] + [(1, [[x + p[0], y + p[1]] for p in st]) for st in glyph]
    return out + ([(2, [[-100, -88], [100, -88]])] if not k else [(2, [[-100, -50], [100, -50]]), (2, [[-90, 40], [90, 40]])])


def _lines(k: int = 0) -> list:
    """An open book; then an eye looks out from between its lines."""
    k %= 2
    out = [(0, [[0, -56], [-28, -46], [-92, -56], [-92, 50], [-28, 60], [0, 48], [28, 60], [92, 50], [92, -56], [28, -46], [0, -56]]), (0, [[0, -56], [0, 48]])]
    rows = (32, 14, -4, -22) if not k else (40, -34)
    out += [(2, [[s * 78, y - 3], [s * 14, y + 1]]) for s in (-1, 1) for y in rows]
    return out + ([(1, _all([(1, [[-30, 0], [-14, 15], [6, 17], [22, 9], [32, 0], [18, -12], [0, -16], [-16, -12], [-30, 0]])], dx=s * 48, dy=4)[0][1]) for s in (-1, 1)] + [(1, _arc(s * 49, 4, 8, 8, 0, 360, 6)) for s in (-1, 1)] if k else [(1, [[60, 90], [60, 56], [68, 64], [76, 54], [76, 88]])])


def _boomerang(k: int = 0) -> list:
    """A boomerang on its way out; then on its way back, all the way round."""
    k %= 2
    b = [(0, [[-62, -30], [-50, 4], [-26, 28], [0, 36], [26, 28], [50, 4], [62, -30], [50, -40], [36, -34], [24, -8], [0, 4], [-24, -8], [-36, -34], [-50, -40], [-62, -30]]), (1, [[-48, -14], [-32, -20]]), (1, [[48, -14], [32, -20]]), (1, [[0, 36], [0, 4]])]
    if k:
        return _all(b, scale=0.95, turn=150, dx=-34, dy=-36) + [(2, _arc(8, 12, 80, 74, 212, -70, 14)), (2, [[-40, -6], [-60, -28], [-72, 2]])]
    return _all(b, scale=1.05, turn=-20, dx=34, dy=34) + [(2, _arc(-10, -4, 84, 78, 262, 175, 6)), (2, _arc(-10, -4, 84, 78, 165, 105, 5)), (2, _arc(34, 34, 62, 62, -70, -20, 4))]


def _dominoes(k: int = 0) -> list:
    """Dominoes going down one after another; then all of them but the last."""
    k %= 2
    tilt = (-58, -42, -22, 0, 0) if not k else (-72, -64, -56, -48, 0)
    out = []
    for i, t in enumerate(tilt):
        out += _all([(1 if i == 4 else 0, [[-7, 0], [-7, 74], [7, 74], [7, 0], [-7, 0]]), (2, [[-7, 37], [7, 37]])], turn=t, dx=-78 + 34 * i + (22 if k and i == 4 else 0), dy=-52)
    return out + [(2, [[-100, -54], [100, -54]])] + ([(1, _ray(80, 0, d, 50, 64)) for d in (55, 90, 125)] if k else [(2, _arc(-60, -40, 104, 104, 100, 70, 4))])


def _chart(k: int = 0) -> list:
    """A sea chart with a pin going into it; then the pin is the lighthouse."""
    k %= 2
    out = [(2, [[-96, -78], [-36, -92], [32, -78], [96, -92], [96, 4], [32, 18], [-36, 4], [-96, 18], [-96, -78]]), (2, [[-36, -92], [-36, 4]]), (2, [[32, -78], [32, 18]]), (2, [[-84, -50], [-66, -40], [-50, -52]]), (2, [[50, -20], [66, -32], [84, -22]])]
    if k:
        return out + [(0, [[-15, -50], [-9, 48], [9, 48], [15, -50]]), (0, [[-16, 48], [16, 48]]), (0, [[-9, 48], [-9, 66], [9, 66], [9, 48]]), (0, _arc(0, 66, 14, 11, 180, 0, 4)), (0, _arc(0, -50, 30, 9, 180, 360, 6)), *[(1, [[s * 80, 82], [s * 13, 58], [s * 80, 42]]) for s in (-1, 1)]]
    return out + [(0, [[0, -44], [-28, 22], [-34, 48], [-20, 76], [0, 84], [20, 76], [34, 48], [28, 22], [0, -44]]), (1, _arc(0, 48, 14, 14, 0, 360, 8)), (1, _arc(0, -46, 28, 9, 150, 390, 7))]


def _bow(k: int = 0) -> list:
    """The bow in the sky after rain, out of one cloud and into another; then with the tower under it."""
    k %= 2
    out = [(i % 3, _arc(0, -44, r, r * 1.1, 172, 8, 9)) for i, r in enumerate((96, 82, 68))]
    puff = lambda x, y: [[x - 24, y - 14], [x - 28, y + 2], [x - 10, y + 14], [x + 10, y + 12], [x + 26, y + 2], [x + 22, y - 14], [x - 24, y - 14]]       # noqa: E731
    out += [(1, puff(s * 74, -56)) for s in (-1, 1)]
    if k:
        return out + [(0, [[-20, -84], [-12, -20], [12, -20], [20, -84]]), (0, [[-20, -20], [20, -20]]), (0, [[-9, -20], [-9, -4], [9, -4], [9, -20]]), (0, _arc(0, -4, 14, 11, 180, 0, 4)), (2, _sea(-88, 4, 6, -90, 90))]
    return out + [(2, _sea(-88, 4, 6, -90, 90))]


def _harbour(k: int = 0) -> list:
    """The boats tied up under the wall, lanterns on; then the gull has the pier to itself."""
    k %= 2
    out = [(0, [[-100, 8], [-20, 8], [-20, -20], [-100, -20]]), *[(0, [[x, -20], [x, -72]]) for x in (-88, -60, -32)], (2, _sea(-74, 5, 8)), (2, _sea(-92, 4, 6, -80, 80, 1))]
    boats = ((22, -50, 0.75), (72, -48, 0.6)) if not k else ((46, -48, 1.05),)
    for x, y, s in boats:
        out += [(0, [*_hull(x, y, s), [x, y + 8 * s], [x, y + 66 * s]]), (1, _arc(x, y + 75 * s, 9 * s, 9 * s, 0, 360, 4))]
    return out + ([(1, _arc(-10, 60, 26, 26, 0, 360, 10))] + [(1, _ray(-10, 60, d, 34, 46)) for d in (0, 45, 135, 180)] if not k else
                  [(1, [[-86, 24], [-70, 34], [-48, 32], [-40, 46], [-30, 44], [-20, 38], [-32, 34], [-40, 18], [-62, 14], [-86, 24]]), (1, [[-56, 14], [-56, 8]]), (1, _arc(30, 60, 22, 22, 0, 360, 9))])


MINE = {"storm_tower": (_tower, 6, {11: 130}, "a lighthouse: calm, the sea climbing it step by step, then dawn", 4, {"story", "sea"}),
        "storm_glass": (_glass, 2, {11: 130}, "a barometer, its needle falling from fair to storm", 2, {"weather"}),
        "chip_cone": (_chips, 2, {8: 160}, "a paper of chips, then one stolen", 2, {"food", "playful"}),
        "lantern_boat": (_boat, 2, {11: 150}, "a little boat with a lantern, far and then near", 2, {"sea", "story"}),
        "fog_porthole": (_porthole, 2, {11: 150}, "a fogged porthole, then an eye at it", 2, {"sea", "face"}),
        "pole_star": (_polestar, 2, {11: 140}, "a small boat steering by a star", 2, {"sea", "story"}),
        "gale_candle": (_candle, 2, {11: 170}, "a candle in a gale that will not go out", 3, {"story", "weather"}),
        "holding_anchor": (_anchor, 2, {8: 165}, "an anchor going down, then holding", 3, {"sea"}),
        "sea_wall": (_wall, 2, {11: 160}, "a harbour wall and the wave that breaks on it", 4, {"sea", "story"}),
        "fog_horn": (_horn, 2, {11: 170}, "a foghorn, quiet and then loud", 3, {"sea", "music"}),
        "four_of_them": (_many, 3, {11: 170}, "four waves, four fins, then four boats with lanterns", 4, {"sea", "story"}),
        "sea_brolly": (_brolly, 2, {8: 160}, "an umbrella in the rain, then shaken out", 2, {"weather"}),
        "spy_glass": (_spyglass, 2, {11: 140}, "a telescope on a star, then level with the sea", 2, {"sea", "story"}),
        "deck_bell": (_bell, 2, {11: 160}, "a ship's bell swinging both ways", 3, {"sea", "music"}),
        "life_ring": (_ring, 2, {8: 160}, "a lifebuoy thrown, then on the water", 3, {"sea"}),
        "iced_heart": (_ice, 3, {8: 160}, "a heart in ice, the ice cracked, then on fire", 3, {"love", "story"}),
        "tagged_cap": (_tagged, 2, {11: 150}, "a captain's cap with a price tag swinging", 2, {"fashion", "playful"}),
        "sent_back": (_sent_back, 2, {11: 150}, "an envelope sent back where it came from", 2, {"story"}),
        "buried_gem": (_gem, 2, {8: 165}, "a diamond half buried, then shining", 3, {"money", "story"}),
        "mole_king": (_mole, 2, {11: 140}, "a mole under a crown, then in it", 3, {"animal", "playful"}),
        "ribbon_mic": (_mic, 2, {8: 170}, "a ribbon microphone, then sparks off it", 3, {"music"}),
        "flutter_and_bee": (_float, 2, {11: 180}, "a butterfly, then a bee", 3, {"animal"}),
        "tied_papers": (_papers, 2, {11: 140}, "bundles of newspapers, tied and thrown", 2, {"story"}),
        "roly_sailor": (_sailor, 3, {11: 140}, "a roly-poly sailor knocked over who gets straight up", 4, {"playful", "story"}),
        "snorting_bull": (_bull, 2, {11: 160}, "a bull, head up and then down", 4, {"animal"}),
        "lid_kettle": (_kettle, 2, {11: 180}, "a kettle boiling until its lid goes up", 4, {"playful"}),
        "walking_wellies": (_wellies, 2, {11: 150}, "wellingtons walking off by themselves", 2, {"playful"}),
        "chip_gull": (_gull, 2, {11: 160}, "a gull with a stolen chip", 3, {"animal", "food", "playful"}),
        "stacked_burger": (_burger, 2, {8: 160}, "a burger, then one bite down", 3, {"food"}),
        "half_sun_rain": (_sunrain, 2, {11: 140}, "the sun, then a cloud and rain", 2, {"weather"}),
        "two_masks": (_masks, 2, {11: 140}, "a glad mask and a sad one, changing places", 2, {"face", "story"}),
        "uphill_boulder": (_uphill, 2, {11: 140}, "a boulder pushed uphill, then nearly there", 3, {"story"}),
        "patched_sail": (_patched, 2, {11: 160}, "a sail full of patches, then full of wind", 3, {"sea", "story"}),
        "lit_block": (_block, 2, {8: 155}, "a block of flats, its windows coming on", 2, {"city"}),
        "harbour_padlock": (_padlock, 2, {8: 165}, "a padlock and its key, then open", 3, {"story"}),
        "wiped_specs": (_specs, 2, {11: 140}, "spectacles, fogged and then clear", 2, {"face"}),
        "old_tortoise": (_tortoise, 2, {11: 120}, "a very old tortoise", 1, {"animal", "time"}),
        "bow_and_rose": (_bowtie, 2, {8: 155}, "a dinner jacket, a bow tie and a rose", 2, {"fashion"}),
        "hopping_knight": (_knight, 2, {8: 160}, "a chess knight, then its move", 3, {"playful", "story"}),
        "weather_cock": (_cock, 2, {11: 150}, "a weathercock turning round", 3, {"weather", "animal"}),
        "cool_bear": (_bear, 2, {11: 140}, "a polar bear in dark glasses, looking over them", 2, {"animal", "playful"}),
        "star_phone": (_starphone, 2, {11: 140}, "a tin can telephone to a star, then a slack string", 2, {"story"}),
        "sea_shield": (_shield, 2, {11: 150}, "a shield against the sea", 4, {"sea", "story"}),
        "crystal_cat": (_crystal, 2, {11: 160}, "a crystal ball, then the cat it sees", 3, {"animal", "story"}),
        "print_lens": (_lens, 2, {11: 130}, "a magnifying glass along a trail of prints", 2, {"story"}),
        "post_kite": (_postkite, 2, {11: 180}, "a kite with a letter on its tail", 3, {"playful"}),
        "letter_blocks": (_abc, 2, {11: 120}, "three alphabet blocks", 2, {"playful"}),
        "between_lines": (_lines, 2, {11: 130}, "a book, then eyes between its lines", 2, {"story", "face"}),
        "round_boomerang": (_boomerang, 2, {6: 160}, "a boomerang out, then back", 4, {"playful"}),
        "last_domino": (_dominoes, 2, {11: 130}, "dominoes falling, all but the last", 3, {"playful", "story"}),
        "chart_pin": (_chart, 2, {8: 155}, "a pin in a sea chart, then a lighthouse there", 3, {"sea", "travel"}),
        "storm_bow": (_bow, 2, {11: 140}, "the bow in the sky after a storm", 4, {"weather"}),
        "calm_harbour": (_harbour, 2, {11: 120}, "boats tied up in a harbour", 1, {"sea", "calm"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Times Roman; and the eight ways the title is printed ------------------------------------------------------------------

def carved(text: str, colors: tuple, height: float, width: float, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word in Times Roman, 2 * width across and `height` high about (x, y), its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Times Roman", 100, 0, 10 ** 6)
    xs, ys = [p[0] for g in glyphs for s in g for p in s], [p[1] for g in glyphs for s in g for p in s]
    kx, ky = 2 * width / (max(xs) - min(xs)), height / (max(ys) - min(ys))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - cx) * kx + x, (p[1] - cy) * ky + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return out


def _drawn(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def the_title(k: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 8
    if k == 0:          # standing on the sea
        return carved(WORD, ("white",), 170, 322, 0, 40) + _drawn([_sea(-120, 22, 8, -334, 334), _sea(-200, 22, 6, -280, 280, 1)], "blue"), {11: 125}, "standing on the sea"
    if k == 1:          # in the lamp's own beam
        lamp = [[[-334, -30], [-334, 30], [-300, 30], [-300, -30], [-334, -30]], [[330, 290], [-296, 16]], [[330, -290], [-296, -16]]]
        return carved(WORD, ("white",), 132, 214, 116) + _drawn(lamp, "red"), {11: 120}, "in the lamp's own beam"
    if k == 2:          # round a lifebuoy
        return carved("MANY", ("white",), 130, 205, 0, 78) + carved("MEN", ("white",), 130, 170, 0, -82) + _drawn([_arc(0, 0, 330, 330, 0, 360, 20)], "red") + \
            _drawn([_ray(0, 0, a, 268, 326) for a in (0, 180, 60, 120, 240, 300)], "blue"), {11: 118}, "in a lifebuoy"
    if k == 3:          # between sheets of fog
        return carved(WORD, ("white",), 160, 318) + m.sheets((-250, -160, 160, 250), "blue"), {11: 112}, "between sheets of fog"
    if k == 4:          # a name board on two ropes
        return carved(WORD, ("red",), 150, 290, 0, -40) + _drawn([_rect(334, 118, 0, -40), [[-240, 78], [0, 300], [240, 78]]], "white"), {11: 122}, "on a name board, hung up"
    if k == 5:          # a flag in the wind
        cloth = [[-250, 230], [-90, 262], [90, 220], [334, 250], [334, -170], [90, -200], [-90, -158], [-250, -190]]
        return carved("MANY", ("white",), 150, 235, 40, 118) + carved("MEN", ("white",), 150, 200, 40, -66) + _drawn([cloth], "red") + _drawn([[[-262, 300], [-262, -334]]], "yellow"), {11: 135}, "on a flag"
    if k == 6:          # the peak: every colour, the sun coming up under it
        rays = [_ray(0, -240, d, 160, 326) for d in (0, 180)] + [_ray(0, 60, d, 200, 330) for d in (50, 70, 90, 110, 130)]
        return carved(WORD, SIX, 210, 330, 0, 0) + _drawn([_arc(0, -240, 130, 100, 180, 0, 8), *rays], "yellow"), {11: 120}, "in every colour, the sun coming up under it"
    wall = [[[-334, y], [334, y]] for y in (110, -110, -200)] + [[[x, -110], [x, -200]] for x in (-220, -80, 80, 220)]
    return carved(WORD, ("yellow",), 160, 316) + _drawn(wall, "white"), {11: 112}, "cut in the harbour wall"


# --- the lists: the projector plays the song's own bar, hole and all --------------------------------------------------------------------

KICKS = (0, .5, 1.75, 2, 2.5, 3.75)
CLAPS = (1, 3)
HOLE = 1.35                                    # the bass has gone and the snare has rung: the light goes out until 1.75
STEADY = (17, 37, 57, 77)                          # the bars where the bass does not let go, and neither does the light
SWELL = m.SINE


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, beat: float = 0, steady: bool = False) -> list[Scene]:
    """One whole bar of the drums from `beat` on, so that it loops in time however long it is left up: `kick(i)` on every kick, `clap(i)` on
    every snare, and the dark in the bass's hole (unless `steady`)."""
    look = {b: ("kick",) for b in KICKS} | {b: ("clap",) for b in CLAPS} | ({} if steady else {HOLE: ("hole",)})
    hits = sorted(((b - beat) % 4, what) for b, (what,) in look.items())
    if hits[0][0] > 0.05:                      # it starts between two hits: whatever was sounding
        hits.insert(0, (0.0, hits[-1][1]))
    kicks, claps, specs = 0, 0, []
    for _, what in hits:
        specs.append(kick(kicks) if what == "kick" else clap(claps) if what == "clap" else m.OFF)
        kicks, claps = kicks + (what == "kick"), claps + (what == "clap")
    return struck(tuple(b for b, _ in hits), specs, 4)


def lamp(a, b, k):
    """The lamp going round: one long beam, a new bearing on every kick."""
    return (lambda i: m.spec((m.LINE, m.LINE, m.X)[(i + k) % 3], color=a, rotate=(238, 230)[i % 2], hmove=(0, 220)[i % 2], vmove=(215, 0)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=252)


def swell(a, b, k):
    """A swell under the boat: rows of sea lifting and dropping."""
    return (lambda i: m.spec(*((SWELL, "arcs"), (m.RAILS, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=a, vmove=(248, 254)[i % 2], wave=(190, 0)[i % 2])), lambda i: m.spec(m.WAVY_RING, "arcs", color=b, rotate=248, zoom=200)


def breakers(a, b, k):
    """Waves breaking: arches thrown from the side, white on the snare."""
    return (lambda i: m.spec((m.ARCH, m.ARCHES, m.SWIRL)[(i + k) % 3], "arcs", color=a, hmove=(252, 244)[i % 2], rotate=(64, 40, 20)[i % 3], size=(0, 40)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=254, zoom=213)


def squall(a, b, k):
    """Rain driven across: slanting strokes, faster than they can fall."""
    return (lambda i: m.spec((m.DIAG, m.DASH, m.BARS)[(i + k) % 3], color=a, hmove=(254, 248)[i % 2], vmove=(0, 244)[i % 2], rotate=(56, 48)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=254)


def rigging(a, b, k):
    """Ropes and spars swinging."""
    return (lambda i: m.spec((m.VEE, m.TRIANGLE, m.Y3)[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(60, 4, 48, 16)[i % 4], hmove=(246, 234)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=254, rotate=(64, 32)[i % 2])


def maelstrom(a, b, k):
    """A whirlpool: coils and swirls pulling in."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(254, 175)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=254, zoom=213)


def horns(a, b, k):
    """The foghorn's rings, one size a kick."""
    return (lambda i: m.spec((m.RING, m.DASH_RING)[(i + k) % 2], "arcs", color=a, size=(170, 110, 50, 0)[i % 4], hmove=(236, 0)[i % 2], vmove=(0, 236)[i % 2], rotate=238)), lambda i: m.spec(m.STAR12, color=b, rotate=252, zoom=200)


def girders(a, b, k):
    """The tower going up: posts, boxes, a gallery."""
    return (lambda i: m.spec((m.SIDES, m.BOX, m.BARS, m.OCTAGON)[(i + k) % 4], color=(a, b)[i % 4 == 3], size=(120, 60, 0)[i % 3], vmove=(248, 0)[i % 2], hmove=(0, 238)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=254, zoom=200)


def needle(a, b, k):
    """A compass that cannot settle."""
    return (lambda i: m.spec((m.STAR4, m.DIAMOND, m.LINE)[(i + k) % 3], color=(a, b)[i % 2], rotate=(244, 164)[i % 2], hmove=(0, 226)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=254, zoom=213)


def forks(a, b, k):
    """Forked lightning, jumping about the sky."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS)[(i + k) % 2], color=a, rotate=(20, 44, 8, 56)[i % 4], hmove=(254, 246)[i % 2], size=(0, 50)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=250, zoom=213)


def embers(a, b, k):
    """The lamp thrown wide open: stars and suns."""
    return (lambda i: m.spec(*((m.STAR12, "lines"), (m.SUN, "arcs"), (m.WEDGES, "lines"))[(i + k) % 3], color=(a, b)[i % 3 == 1], rotate=(248, 230)[i % 2], zoom=(190, 0)[i % 2], vmove=(0, 222)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=254)


def fathoms(a, b, k):
    """Going down: gates one inside another."""
    return (lambda i: m.spec((m.OCTAGON, m.HOURGLASS, m.PENTAGON)[(i + k) % 3], color=a, size=(0, 50, 110, 160)[i % 4], rotate=(244, 150)[i % 2], vmove=(238, 0)[i % 2])), lambda i: m.spec(m.TREFOIL, color=b, rotate=252)


LISTS = {f.__name__: f for f in (lamp, swell, breakers, squall, rigging, maelstrom, horns, girders, needle, forks, embers, fathoms)}

MANY = (0, .5, 1, 1.5, 2.24)                   # beats: the word four times, then what there are many of


def many(k: int, a: int, b: int, slower: float = 1) -> list[Scene]:
    """ONE, TWO, THREE, FOUR of it, a step a word: 0 waves, 1 fins, 2 beams, 3 the boats' lanterns."""
    pics = (((m.ARCH, "arcs"), (m.ARCHES, "arcs"), (SWELL, "arcs"), (m.SWIRL, "arcs"), (m.WAVY_RING, "arcs")), ((m.VEE, "lines"), (m.TRIANGLE, "lines"), (m.HOURGLASS, "lines"), (m.ZIGZAG, "lines"), (m.STAR12, "lines")),
            ((m.LINE, "lines"), (m.X, "lines"), (m.Y3, "lines"), (m.STAR8, "lines"), (m.STAR12, "lines")), ((m.RING, "arcs"), (m.DIAMOND, "lines"), (m.FOUR_RINGS, "arcs"), (m.SUN, "arcs"), (m.STAR12, "lines")))[k % 4]
    size = (150, 100, 50, 0, 0)
    return struck(tuple(b * slower for b in MANY), [m.spec(p, g, color=(a, b)[i == 4], size=size[i] if k % 4 != 2 else 0, rotate=(250, 160)[i % 2] if k % 4 != 1 else (64, 248)[i == 4], hmove=(244, 0)[i % 2], vmove=(0, 240)[i % 2] if k % 4 != 2 else 0)
                         for i, (p, g) in enumerate(pics)], 4)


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
        self.lines, self.missed, self.rainbow = table, [], False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.85):
        """One frame, whole on bar n + beat, thinned a little if it must be to the room since the cue before."""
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, frame: str = "", size: float = 300, text: str | None = None):
        """A picture on its line."""
        how = {"each": True} if self.rainbow else {}
        points = icons.icon(name, k, colors, size * (0.84 if frame == "rays" else 1), **how)
        self.pic(n, beat, what, _guarded(points, frame, colors[1]), dict(motion_ or icons.ICONS[name].motion), line, f"icon:{name}", text)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str, line: int | None = None):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        for most in (14, 12, 10, 0) if self.rainbow else (0,):           # in the peak, as many halves as there is time to send
            steps = _coloured(scenes, most) if self.rainbow else scenes
            cue = show.program(at, what, steps)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                break
        else:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=steps, look=look, line=line)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, k: int = 0):
        """One of LISTS, on the drums."""
        self.play(n, beat, groove(*LISTS[name](a, b, k), beat), LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def steady(self, n: float, beat: float, a: int, b: int, k: int = 0):
        """The bar where the bass does not let go: the lamp, all the way through."""
        self.play(n, beat, groove(*embers(a, b, k), beat, steady=True), "THE LAMP HOLDS: no dark in this bar", "steady")

    def four(self, n: float, k: int, a: int, b: int, line: int, beat: float = 2.33, slower: float = 1):
        """The word four times, and there are four."""
        self.play(n, beat, many(k, a, b, slower), "MANY: one, two, three, four", f"many:{k}", line)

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

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict, text: str | None = None):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", text=text, least=0.8)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        """The title as it is sung, printed another way."""
        points, motion_, how = the_title(k)
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", WORD, least=0.97)

    def sung_drop(self, n: int, k: int, line: int):
        """Dark, then the title, whole as its first word is sung."""
        cue = show.encode(show.frame(bar(n, -EARLY), "", the_title(k)[0], the_title(k)[1]))
        self.dark(cue.at - cue.seconds - GAP, f"dark before bar {n}")
        self.title(n, -EARLY, k, line)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kicks and the snare."""
        scenes = struck((0, .5, 1, HOLE, 1.75, 2, 2.5, 3), specs, 4)
        scenes = _coloured(scenes) if self.rainbow else scenes
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + GAP + 0.1), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], most: int = 14) -> list[Scene]:
    """The peak's lists: every lit step cut in two where there is room, one half a colour of its own, the other all the colours running."""
    out, spare = [], most - len(scenes)
    for i, s in enumerate(scenes[1:] + scenes[:1]):                     # in the order they are seen
        tenths = round(10 * s.seconds)
        one = Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i) % 7]})
        if s.group == "dots" or tenths < 3 or not spare:
            out.append(s if s.group == "dots" else one)
            continue
        spare -= 1
        half = tenths // 2
        out += [Scene(s.group, s.picture, (tenths - half) / 10, dict(one.channels)), Scene(s.group, s.picture, half / 10, {**s.channels, "color": m.OWN, "flow": 235, "zoom": 215, "size": min(200, s.channels.get("size", 0) + 45)})]
    return out[-1:] + out[:-1]


W, R, B, GD, CY = m.WHITE, m.RED, m.BLUE, m.GOLD, m.CYAN


def _talk(s: Score) -> None:
    """Bars 0-5: a calm night, small talk, a shout; then the roar."""
    s.dark(-1.4, "dark")
    s.icon(0, 0.8, "storm_tower", 0, STORM, "A calm night, the lamp on", None, {11: 118}, size=320)
    s.icon(0, 3.1, "chip_cone", 0, ("white", "yellow", "red"), "Chips, on the harbour wall", 0, {11: 150})
    s.icon(1, 1.3, "chip_cone", 1, ("white", "yellow", "red"), "One of them has gone", 1, {11: 170})
    s.beams(1, 3, "lamp", W, B)
    s.icon(2, 1.0, "lantern_boat", 0, STORM, "A boat, a long way out", 3, {11: 150})
    s.icon(2, 3.0, "lantern_boat", 1, STORM, "It is coming in", 4, {11: 165})
    s.icon(3, 1.0, "storm_glass", 0, STORM, "The barometer says fair", None, {11: 120})
    s.icon(3, 2.7, "storm_glass", 1, STORM, "It falls", 5, {11: 185})
    s.rise(4, 0.4, 2.3, lambda i: m.spec((m.LINE, m.ZIGZAG, m.STAR8)[min(2, i // 2)], color=(B, W, R)[i % 3], rotate=(64 - 9 * i) % 65, zoom=200, hmove=(220, 0)[i % 2]), "RISER: the wind gets up")
    s.dark(bar(5) - 1.0, "dark before bar 5")
    s.builtin(5)


def _sung_opening(s: Score) -> None:
    """Bars 6-13: eight lines, a drawing and what becomes of it for each. Nothing here goes out."""
    s.title(6, 0.05, 0, 7)
    s.beams(6, 2.3, "swell", B, W)
    s.icon(7, 0.9, "fog_porthole", 0, STORM, "A porthole, blind with fog", 8)
    s.icon(7, 2.8, "fog_porthole", 1, STORM, "An eye at it", 8, {11: 165})
    s.icon(8, 1.0, "pole_star", 0, STORM, "A star to steer by", 9)
    s.icon(8, 2.9, "pole_star", 1, STORM, "Nearly under it", 9, {11: 165})
    s.icon(9, 0.8, "gale_candle", 0, ("white", "red", "cyan"), "A candle in a gale", 10, {11: 195})
    s.icon(9, 2.6, "gale_candle", 1, ("white", "red", "cyan"), "It stands up again", 10, {11: 130})
    s.icon(10, 0.5, "holding_anchor", 0, STORM, "The anchor goes down", 11, {11: 160})
    s.icon(10, 2.3, "holding_anchor", 1, STORM, "It holds", 11, {8: 165})
    s.icon(11, 0.9, "sea_wall", 0, ("white", "red", "cyan"), "The harbour wall, and a wave over it", 12, {11: 175})
    s.icon(11, 2.7, "sea_wall", 1, ("white", "red", "cyan"), "The wave has broken; the wall has not", 12, {11: 145})
    s.icon(12, 0.6, "fog_horn", 0, STORM, "The foghorn clears its throat", 13, {11: 150})
    s.icon(12, 2.3, "fog_horn", 1, STORM, "And says it", 13, {11: 205})
    s.rise(13, 0.1, 1.9, lambda i: m.spec((m.ARCH, m.SINE, m.SUN)[min(2, i // 2)], "arcs", color=(B, CY, W)[i % 3], rotate=(210, 236)[i % 2], zoom=210, vmove=(230, 0)[i % 2]), "RISER: the sea gets up")


def _refrain_one(s: Score) -> None:
    """Bars 14-17: four waves; the sea at the door."""
    s.sung_drop(14, 1, R1)
    s.four(14, 0, B, W, R1 + 1, 1.98, 1.16)              # the first time round it is sung earlier and slower
    s.icon(15, 0.57, "four_of_them", 0, ("cyan", "white", "blue"), "Four waves", R1 + 1, {11: 215}, "corners")
    s.icon(15, 2.6, "storm_tower", 1, STORM, "THE SEA IS AT THE DOOR", R1 + 2, {11: 190}, size=325)
    s.icon(16, 0.6, "sea_brolly", 0, ("white", "red", "cyan"), "An umbrella, the rain bouncing off it", R1 + 3, {8: 210})
    s.beams(16, 2.2, "squall", CY, W)
    s.steady(17, 0.6, R, W, 2)
    s.icon(17, 2.6, "deck_bell", 0, ("white", "red", "cyan"), "The bell", R1 + 5, {11: 215})


def _verse_one(s: Score) -> None:
    """Bars 18-29: white, ember and blue; a thing for every line, the drums between."""
    v = V1
    s.icon(18, 0.8, "tagged_cap", 0, STORM, "A cap with a price on it", v, {11: 170})
    s.beams(18, 2.4, "girders", W, R)
    s.icon(19, 0.6, "sent_back", 0, ("white", "red", "cyan"), "An envelope, returned", v + 1, {8: 165})
    s.icon(19, 2.2, "sent_back", 1, ("white", "red", "cyan"), "Off it goes", v + 1, {11: 185})
    s.icon(20, 0.4, "buried_gem", 0, ("cyan", "white", "red"), "Something in the earth", v + 2, {11: 150})
    s.icon(20, 2.1, "buried_gem", 1, ("cyan", "white", "red"), "A diamond", v + 2, {8: 175}, "corners")
    s.icon(21, 0.5, "mole_king", 0, ("white", "red", "blue"), "A mole, a crown hanging over him", v + 3, {11: 140})
    s.icon(21, 2.5, "mole_king", 1, ("white", "red", "blue"), "It fits", v + 3, {11: 165})
    s.icon(22, 0.4, "ribbon_mic", 1, STORM, "A microphone, sparks off it", v + 4, {8: 175})
    s.beams(22, 2, "horns", R, W)
    s.icon(23, 0.5, "flutter_and_bee", 0, ("cyan", "red", "white"), "A butterfly", v + 5, {8: 195})
    s.icon(23, 2.4, "flutter_and_bee", 1, ("white", "red", "cyan"), "A bee", v + 5, {11: 215})
    s.icon(24, 0.3, "tied_papers", 1, STORM, "The morning's papers, tied and thrown", v + 6, {11: 150})
    s.icon(24, 1.9, "roly_sailor", 0, STORM, "The roly-poly sailor, knocked over", v + 7, {11: 120})
    s.icon(24, 3.6, "roly_sailor", 1, STORM, "Straight back up", v + 7, {11: 160})
    s.icon(25, 1.3, "snorting_bull", 1, ("white", "red", "blue"), "A bull, head down", v + 8, {11: 190}, "posts")
    s.beams(25, 3.0, "forks", R, W)
    s.icon(26, 0.8, "lid_kettle", 0, STORM, "A kettle, coming to the boil", v + 9, {11: 160})
    s.icon(26, 2.4, "lid_kettle", 1, STORM, "Its lid goes up", v + 9, {11: 215})
    s.icon(27, 0.7, "walking_wellies", 1, ("white", "red", "cyan"), "Wellingtons, walking off by themselves", v + 10, {11: 165})
    s.beams(27, 2.4, "rigging", W, B)
    s.icon(28, 0.6, "chip_gull", 0, ("white", "yellow", "blue"), "The gull that took the chip", v + 11, {11: 130})
    s.icon(28, 2.4, "chip_gull", 1, ("white", "yellow", "blue"), "And it is off", v + 11, {11: 205})
    s.icon(29, 0.4, "stacked_burger", 1, ("white", "red", "yellow"), "A burger, one bite down", v + 12, {8: 165})


def _refrain_two(s: Score) -> None:
    """Bars 30-37: four fins; the sea half way up the tower; the heart in ice; and the first bar when the lamp holds."""
    r = R2
    s.sung_drop(30, 2, r)
    s.four(30, 1, CY, W, r + 1)
    s.icon(31, 0.57, "four_of_them", 1, ("white", "red", "blue"), "Four fins", r + 1, {11: 222}, "corners")
    s.icon(31, 2.6, "storm_tower", 2, STORM, "THE SEA IS HALF WAY UP", r + 2, {11: 205}, size=325)
    s.beams(32, 0.4, "breakers", B, W)
    s.logo(32, 2.2, "knot_roundel", ("white", "red"), {11: 128}, "2027")
    s.icon(33, 0.4, "spy_glass", 1, ("white", "red", "cyan"), "Level with the sea: a boat, still out there", r + 4, {11: 210}, "corners")
    s.icon(33, 2.6, "deck_bell", 1, ("red", "white", "blue"), "The bell, the other way", r + 5, {11: 220})
    s.icon(34, 0.5, "life_ring", 0, ("white", "red", "cyan"), "A lifebuoy, thrown", r + 6, {8: 222})
    s.beams(34, 2.1, "maelstrom", B, CY)
    s.icon(35, 0.5, "iced_heart", 0, ("cyan", "red", "white"), "A heart in a block of ice", r + 7, {8: 215}, "posts")
    s.beams(35, 2.1, "horns", CY, W, 1)
    s.title(36, 0.2, 4, r + 8)
    s.four(36, 1, W, R, r + 9, 1.96)
    s.steady(37, 0.6, R, W)


def _verse_two(s: Score) -> None:
    """Bars 38-49: lamplight: white, yellow, cyan."""
    v = V2
    s.icon(38, 0.2, "half_sun_rain", 0, ("white", "yellow", "cyan"), "The sun", v, {6: 140})
    s.icon(38, 2.4, "half_sun_rain", 1, ("white", "yellow", "cyan"), "And the rain that makes it worth having", v, {11: 170})
    s.icon(39, 0.4, "two_masks", 0, LAMPLIT, "The glad mask in front", v + 1, {11: 135})
    s.icon(39, 2.4, "two_masks", 1, LAMPLIT, "Now the sad one", v + 1, {11: 165})
    s.icon(40, 0.6, "uphill_boulder", 0, LAMPLIT, "A boulder, and somebody pushing it", v + 2, {11: 140})
    s.icon(40, 2.5, "uphill_boulder", 1, LAMPLIT, "Nearly there", v + 2, {11: 175})
    s.icon(41, 0.8, "patched_sail", 0, LAMPLIT, "A sail that is mostly patches", v + 3, {11: 150})
    s.icon(41, 2.6, "patched_sail", 1, LAMPLIT, "It still fills", v + 3, {11: 185})
    s.icon(42, 0.7, "lit_block", 1, LAMPLIT, "The block, its windows lit", v + 4, {11: 130}, "posts")
    s.beams(42, 2.4, "girders", W, GD, 1)
    s.icon(43, 0.3, "harbour_padlock", 0, LAMPLIT, "A padlock and its key", v + 5, {11: 150})
    s.icon(43, 2.0, "harbour_padlock", 1, LAMPLIT, "Open", v + 5, {8: 175}, "corners")
    s.icon(44, 0.4, "wiped_specs", 0, LAMPLIT, "Spectacles, fogged", v + 6, {11: 150})
    s.icon(44, 2.2, "wiped_specs", 1, LAMPLIT, "Wiped", v + 6, {11: 130})
    s.beams(44, 3.8, "needle", CY, W)
    s.icon(45, 1.8, "old_tortoise", 1, ("white", "yellow", "cyan"), "A very old tortoise puts his neck out", v + 7, {11: 165})
    s.beams(45, 3.6, "fathoms", CY, GD)
    s.icon(46, 1.6, "bow_and_rose", 1, ("white", "yellow", "cyan"), "Black tie, a rose in it", v + 8, {8: 160})
    s.logo(46, 3.4, "knot_hexagon", ("yellow", "white"), {8: 175})
    s.icon(47, 1.0, "hopping_knight", 0, LAMPLIT, "A chess knight", v + 9, {8: 170})
    s.icon(47, 2.6, "hopping_knight", 1, LAMPLIT, "Over the rest of the board", v + 9, {11: 180})
    s.icon(48, 0.3, "weather_cock", 0, LAMPLIT, "The weathercock points one way", v + 10, {11: 150})
    s.icon(48, 2.0, "weather_cock", 1, LAMPLIT, "And then the other", v + 10, {11: 195})
    s.icon(49, 0.3, "cool_bear", 1, LAMPLIT, "A polar bear looks over his dark glasses", v + 11, {11: 150})


def _fog(s: Score) -> None:
    """Bars 50-57: the fog comes down: nothing but beams in the air, the title in the middle of them; at the end the tower, up to its gallery."""
    r = R3
    s.sung_drop(50, 3, r)
    s.four(50, 2, W, R, r + 1)
    s.haze(51, 0.57, "searchlights", ("white", "blue"), "they are out there, looking", r + 1)
    s.haze(51, 2.6, "rolling_swell", ("blue", "cyan"), "a swell the size of the room", r + 2)
    s.haze(52, 0.5, "light_sheet_sweep", ("white",), "the lamp goes over your head", r + 3)
    s.haze(52, 2.2, "harp_sweep", ("blue", "white"), "rain, held still", r + 3)
    s.haze(53, 0.3, "beam_sweep", ("red", "white"), "one beam, going round", r + 4)
    s.haze(53, 2.6, "breathing_cone", ("blue", "white"), "the foghorn opens", r + 5)
    s.haze(54, 0.4, "portal", ("red", "white"), "a way through", r + 6)
    s.haze(54, 2.2, "corkscrew", ("blue", "cyan"), "the water turning over", r + 6)
    s.haze(55, 0.3, "triangle_corridor", ("white", "blue"), "ice, on both sides", r + 7)
    s.haze(55, 2.5, "ceiling_and_floor", ("blue", "cyan"), "the sea underneath, and the sea on top", r + 8)
    s.haze(56, 0.2, "fan_swing", ("red", "white"), "the lamp again", r + 8)
    s.four(56, 2, R, W, r + 9, 1.96)
    s.steady(57, 0.6, W, R, 1)
    s.icon(57, 2.6, "storm_tower", 3, STORM, "THE SEA IS AT THE GALLERY", r + 10, {11: 175}, size=325)


def _verse_three(s: Score) -> None:
    """Bars 58-69: night. Blue, white, ember; the sailor goes over once more, and the record stops."""
    v = V3
    s.icon(58, 0.6, "star_phone", 0, NIGHT, "A tin telephone to a star", v, {11: 140})
    s.icon(58, 2.4, "star_phone", 1, NIGHT, "Nobody on the line", v, {11: 120})
    s.icon(59, 0.5, "sea_shield", 0, ("white", "red", "cyan"), "A shield, the sea on the wrong side of it", v + 1, {11: 150})
    s.icon(59, 2.2, "sea_shield", 1, ("white", "red", "cyan"), "More sea, same shield", v + 1, {11: 190})
    s.builtin(60.1)
    s.icon(61, 0.6, "crystal_cat", 0, NIGHT, "A crystal ball", v + 3, {11: 165})
    s.icon(61, 2.5, "crystal_cat", 1, NIGHT, "It sees a cat", v + 3, {11: 150})
    s.icon(62, 0.5, "print_lens", 1, NIGHT, "A trail of prints under a glass", v + 4, {11: 140})
    s.beams(62, 2.1, "squall", B, W, 1)
    s.icon(63, 0.2, "post_kite", 0, ("red", "white", "cyan"), "A kite with a letter on its tail", v + 5, {11: 190})
    s.icon(63, 1.9, "post_kite", 1, ("red", "white", "cyan"), "Round it goes", v + 5, {11: 215})
    s.icon(64, 0.4, "letter_blocks", 0, NIGHT, "Three letter blocks", v + 6, {11: 125}, text="ABC")
    s.logo(64, 2.4, "knot_viewfinder", ("white", "red"), {8: 180})
    s.icon(65, 0.4, "between_lines", 0, NIGHT, "A book", v + 7, {11: 130})
    s.icon(65, 2.2, "between_lines", 1, NIGHT, "Eyes between its lines", v + 7, {11: 160})
    s.icon(66, 0.8, "round_boomerang", 0, ("red", "white", "blue"), "A boomerang, thrown", v + 8, {6: 165})
    s.icon(66, 2.6, "round_boomerang", 1, ("red", "white", "blue"), "All the way round", v + 8, {6: 185})
    s.icon(67, 0.8, "last_domino", 0, NIGHT, "Dominoes going down", v + 9, {11: 130})
    s.icon(67, 2.4, "last_domino", 1, NIGHT, "All but one", v + 9, {11: 160})
    s.icon(68, 0.4, "chart_pin", 0, NIGHT, "A pin in the chart", v + 10, {8: 160})
    s.icon(68, 2.2, "chart_pin", 1, NIGHT, "It is the lighthouse", v + 10, {11: 140}, "corners")
    s.icon(68, 3.95, "roly_sailor", 0, NIGHT, "The sailor goes over again", v + 11, {11: 120})
    s.icon(69, 1.45, "roly_sailor", 1, NIGHT, "And is up before the record stops", v + 11, {11: 175})


def _boats(s: Score) -> None:
    """Bars 70-77: the peak and the only rainbow: the many were boats, and they came to the light."""
    r, six = R4, m.RAINBOW
    s.rainbow = True
    s.drop(70, [m.spec(m.STAR12, color=six[0], rotate=254), m.spec(m.SUN, "arcs", color=six[1], rotate=242, zoom=200), m.spec(m.WEDGES, color=six[2], rotate=222, zoom=205), m.spec(m.PETALS, "arcs", color=six[3], rotate=248),
                m.spec(m.STAR8, color=six[4], rotate=254), m.spec(m.HOURGLASS, color=six[5], rotate=244), m.spec(m.SUN, "arcs", color=six[6], rotate=254), m.spec(m.STAR12, color=six[7], rotate=254, zoom=200)],
           "DROP, out of the record's own stop: every colour at once")
    s.four(70, 3, W, W, r + 1)
    s.icon(71, 0.57, "four_of_them", 2, SIX, "FOUR BOATS, their lanterns lit", r + 1, {11: 244}, "corners")
    s.icon(71, 2.6, "storm_tower", 4, SIX, "ONLY THE LAMP IS OUT OF THE WATER, and it is lit", r + 2, {11: 244}, "posts", size=325)
    s.icon(72, 0.5, "sea_brolly", 1, SIX, "The umbrella tipped back: sun", r + 3, {8: 222}, "corners")
    s.beams(72, 2.1, "maelstrom", W, W, 1)
    s.icon(73, 0.4, "storm_bow", 1, SIX, "The bow in the sky, the tower under it", r + 4, {11: 244}, "corners")
    s.icon(73, 2.6, "deck_bell", 0, SIX, "The bell, for joy", r + 5, {11: 244}, "rays")
    s.icon(74, 0.4, "life_ring", 1, SIX, "The lifebuoy on the water", r + 6, {8: 222}, "corners")
    s.logo(74, 2.2, "knot_rainbow", SIX, {8: 218})
    s.icon(75, 0.4, "iced_heart", 2, SIX, "The heart out of the ice, a flame of its own", r + 7, {8: 222}, "rays")
    s.beams(75, 2.1, "embers", W, W, 1)
    s.title(76, 0.2, 6, r + 8)
    s.four(76, 3, W, W, r + 9, 1.96)
    s.steady(77, 0.5, W, W, 2)


def _dawn(s: Score) -> None:
    """Bars 78-84: the loop on its own, fading: gold. The sea goes down, the boats are in, the lamp is still lit."""
    s.rainbow = False
    s.drop(78, [m.spec(m.SUN, "arcs", color=GD, rotate=238), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.FAN5, color=GD, rotate=254), m.OFF, m.spec(m.SUN, "arcs", color=R, rotate=244, zoom=200),
                m.spec(m.STAR8, color=GD, rotate=254), m.spec(m.WEDGES, color=W, rotate=230), m.spec(m.SAW_RING, "arcs", color=GD, rotate=252)], "DROP: the sun comes up")
    s.icon(78, 2.2, "storm_tower", 5, DAWN, "DAWN: THE SEA IS BACK WHERE IT WAS", None, {11: 150}, size=325)
    s.beams(79, 0, "lamp", GD, W, 1)
    s.icon(79, 1.9, "chip_gull", 1, DAWN, "The gull, with another one", None, {11: 200})
    s.title(80, 0.1, 5)
    s.builtin(80.75)
    s.pic(82, 0.0, f"Credit: {MAKER} on the stern of a boat", carved(MAKER, ("white",), 170, 250, 0, 40) + _drawn([[[-334, 190], [-270, -130], [270, -130], [334, 190], [-334, 190]]], "yellow") + _drawn([_sea(-190, 20, 6, -334, 334)], "blue"), {11: 118}, None, "credit", MAKER, 0.6)
    s.beams(82, 2.6, "swell", GD, W, 1)
    s.title(83, 0.8, 7)
    s.logo(83, 3.0, "knot_diamond", ("yellow", "white"), {8: 165})
    s.icon(84, 0.9, "calm_harbour", 0, DAWN, "The boats tied up, their lanterns on", None, {11: 118})
    s.icon(84, 2.7, "storm_tower", 0, STORM, "The lamp, still lit", None, {11: 112}, size=320)
    s.dark(bar(END), "dark as the fade ends")


PARTS = (_talk, _sung_opening, _refrain_one, _verse_one, _refrain_two, _verse_two, _fog, _verse_three, _boats, _dawn)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source(). The pictures are the same either way."""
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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
