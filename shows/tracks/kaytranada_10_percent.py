"""10%, KAYTRANADA with Kali Uchis: a pie chart with a tenth missing, in an office that turns into a disco.

    .venv/bin/python -m shows.tracks.kaytranada_10_percent             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.kaytranada_10_percent --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.kaytranada_10_percent --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.kaytranada_10_percent --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (186.680 s decoded, the row's own length)
  Tempo    Combs over the low end, the claps and the hats all peak at 108.00 BPM (the claps and hats also at 162, three against two: swing).
  Bar one  The file starts on the downbeat. The kick's attack, averaged over the bars where it plays alone, sits 9-21 ms after the multiples of a
           beat, so bar n starts at 0.015 + 2.2222 n. Bass comes in on the line at bars 4, 16, 20, 36, 52, 60, 68 and 80; the last note is cut
           off on bar 84 to the tick.
  Drums    Four kicks to the bar, all song. An open hat on every off-beat. The snare is what makes it lean: loud on beat 3 and pushed ahead on
           1.75. PULSE is those hits, and the lists here step on them, not on even eighths.
  Holes    No bass in bars 0-3, 12-15, 28-35, 44-51, 64-67 and 76-79. Near silence at 11:3.4, 19:3.6, 35:3.8, 51:2.9 and 67:3.7; the longest is
           59:2 to 60:0, a bar and a half with nothing low in it. Bar 75 is the kick by itself. Bars 68-75 lose everything above 6 kHz.
  Voice    Read off spectrograms, bar by bar. The refrain's question starts at beat 2.45 of the even bars and its answer at 1.5-1.7 of the odd ones;
           the number itself falls on 3.1. The chorus starts its lines at 0.05, 0.6, 0.05, 1.0, 1.0, 0.55, 0.05, 0.1, the same all three times. The
           lyrics page's own timings are 0-0.6 beats out, once 1.7. Not certain: the verse's pickups and bars 45-49 (a quarter to half a beat).

  bars     what is heard                     what is seen
  0-3      chords through a wall, a kick     After hours: the windows go out, a pie chart on a desk, and a slice of it gets up and leaves. RISER
  4-11     refrain, bass in                  DROP. TEAL. Everything takes: a claw, a magnet, a knife through a coin, a moth in a wallet; the number twice
  12-19    chorus 1, the bass waits to 16    DROP. HOT. A nose that grows, a mask, a puppet, a barbell, a swollen head, a megaphone, flowers
  20-27    verse, dry                        DROP. WHITE. Coffee, a mirror, a list ticked off, a break in the clouds, a jigsaw, green eyes, blinds
  28-35    chorus 2, no bass                 HOT. A house of cards, a curtain, a false moustache, a swan paddling like mad, a crown too big, a lamp, a flag
  36-43    refrain                           DROP. GREEN. A till, an invoice that flies off, a LOST poster, a piggy bank, a leaking bag; the number twice
  44-51    the voice held over a kick        The pie goes dizzy; a big cat (built-in); a coin runs; a shredder, a tap, a gem, a till roll with no end; a lift
  52-59    DROP, the loudest bars            PEAK, THE ONLY RAINBOW. The lift opens on the disco: a mirror ball made of the pie, dancing calculators, the slice
  60-67    chorus 3, with the bass at last   DROP. HOT and teal. Every excuse comes undone: a knot in the nose, strings cut, the head pops; a contract, signed
  68-75    no voice, the highs shut off      HAZE ONLY. Ten beams: nine teal and one tangerine, apart, passing, together. One beam on the lone kick
  76-83    drums, then the bass              DROP. Pay day: a calendar (built-in), the pie fills, 40, 70, 100; the two names; the slice comes home

THE MOTIF is the pie with a tenth cut out, and a tenth of a circle is 36 degrees: that is the angle of the gap, of the lead, and of the beams.
THE LEAD is the slice, always yellow. In each palette the third colour is yellow, and only money, the slice and light get it; it
         stays yellow through the rainbow.
A NUMBER THAT KEEPS COMING BACK: `the_number(k)` draws it seven ways, in seven-segment digits like a calculator's.
COLOUR: teal (cyan) and green are the office, red is the argument, yellow is the tenth (the laser has no orange). Three at most, but for the peak.
WORDS: the page is optional, read at runtime; WORDS lets four plain words through by digest. Pictures and times are the same without it.
Lines that swear get a ticked list and window blinds, and the one about running gets a coin with legs. No size pulse anywhere.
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

TITLE = "10% (feat. Kali Uchis)"
ARTIST = "KAYTRANADA, Kali Uchis"
AUDIO = "music/kaytranada-10-percent.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "kaytranada-10-percent-lyrics.txt"
DURATION = 186.68

BPM = 108.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.015
END = 84                                      # the last note is cut off on this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.75                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "after hours"), (4, "refrain 1: teal"), (12, "chorus 1: hot"), (16, "chorus 1: the bass"), (20, "verse: white"), (28, "chorus 2: no bass"),
            (36, "refrain 2: green"), (44, "bridge"), (52, "refrain 3: RAINBOW"), (60, "chorus 3: undone"), (68, "ten beams"), (76, "pay day"))
DROPS = (4, 12, 20, 36, 52, 60, 76)
PEAK, CALM = 52, 60                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("kaytranada-10-percent")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {45: ("prog:animation_a:34", 0.8, 5.6), 77: ("prog:animation_a:12", 0.4, 6)}       # bar: (a big cat / a calendar, its beat, how many beats)
MAKER, GUEST = "KAYTRANADA", "KALI UCHIS"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# main, detail, and the tenth: the third colour is always the slice's
TEAL, HOT, WHITE, GREEN = ("cyan", "white", "yellow"), ("white", "red", "yellow"), ("white", "cyan", "yellow"), ("green", "white", "yellow")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  bridge' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_CHORUS = (0.05, 0.6, 0.05, 1.0, 1.0, 0.55, 0.05, 0.1)


def _refrain(n: int) -> tuple:
    """Question and answer three times over eight bars, then the question alone."""
    return tuple((n + i, (2.45, 1.6)[i % 2]) for i in range(7))


ONSETS = (*_refrain(4), *((12 + i, b) for i, b in enumerate(_CHORUS)),
          (20, 0.3), (21, 0.5), (22, 0.6), (23, 0.5), (24, 0.3), (25, 0.3), (26, 0.4), (27, 0.4), *((28 + i, b) for i, b in enumerate(_CHORUS)),
          *_refrain(36), (43, 2.55), (44, 3.9), (45, 3.2), (46, 3.1), (47, 2.6), (48, 2.2), (49, 2.5),
          *_refrain(52), *((60 + i, b) for i, b in enumerate(_CHORUS)))
NUMBER = 3.1                                  # the beat the number falls on, in the odd bars of a refrain

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {25: (-1, "0c6321751759"), 28: (-1, "c5c4bad89ee4"), 43: (-1, "b8ba2ec7e907"), 57: (-1, "c5c4bad89ee4")}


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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 the tenth, the money, the light ------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ring(x: float, y: float, r: float, n: int = 8) -> list:
    return _arc(x, y, r, r, 90, 450, n)


def _wedge(x: float, y: float, r: float, mid: float, wide: float = 36, n: int = 3) -> list:
    """A slice of a circle: its tip at x, y, pointing `mid` degrees, `wide` degrees across."""
    return [[x, y], *_arc(x, y, r, r, mid - wide / 2, mid + wide / 2, n), [x, y]]


def _pie(k: int = 0) -> list:
    """The pie chart: 0 whole, a tenth marked out; 1 the tenth sliding out; 2 the tenth gone; 3 the tenth home, everything beaming."""
    k %= 4
    if k == 0:
        return [(0, _arc(0, 0, 84, 84, 63, 387, 18)), (1, [[0, 0], [38, 75]]), (1, [[0, 0], [75, 38]]), (2, _arc(0, 0, 84, 84, 27, 63, 3)), (1, [[0, 0], [-84, 0]]), (1, [[0, 0], [26, -80]])]
    if k == 3:
        return [(0, _arc(0, 0, 72, 72, 63, 387, 18)), (2, _wedge(0, 0, 72, 45)), *[(1, _ray(0, 0, 36 * i + 27, 82, 98)) for i in range(10)], (1, [[-34, 14], [-34, 28]]), (1, [[4, 14], [4, 28]]), (1, _arc(-15, -14, 28, 22, 190, 350, 5))]
    body = [(0, [[0, 0], *_arc(0, 0, 84, 84, 63, 387, 18), [0, 0]]), (1, [[0, 0], [-84, 0]]), (1, [[0, 0], [26, -80]])]
    return body + ([(2, _wedge(16, 16, 84, 45))] if k == 1 else [(2, _ray(0, 0, d, 62, 76)) for d in (36, 45, 54)])


def _slice(k: int = 0) -> list:
    """The lead, a tenth of a pie on two legs, crust up: 0 hands on hips, 1 running, 2 dancing, leaning left, 3 leaning right, a leg up, 4 a jump, 5 on tiptoe."""
    k %= 6
    lean, y = (0, -14, 14, -14, 0, -7)[k], (0, 2, 0, 4, 20, 4)[k]
    legs = (([[-6, -30], [-14, -90], [-30, -90]], [[6, -30], [14, -90], [30, -90]]), ([[-5, -32], [-34, -48], [-56, -34]], [[5, -32], [32, -58], [20, -90], [36, -90]]),
            ([[-6, -30], [-32, -58], [-26, -90], [-42, -90]], [[6, -30], [16, -90], [32, -90]]), ([[-6, -30], [-14, -90], [-30, -90]], [[6, -30], [42, -40], [60, -20]]),
            ([[-6, -30], [-38, -44], [-34, -76]], [[6, -30], [38, -44], [34, -76]]), ([[-5, -32], [-20, -70], [-8, -90]], [[5, -32], [28, -58], [32, -90]]))[k]
    arms = (([[-20, 8], [-48, -4], [-24, -18]], [[20, 8], [48, -4], [24, -18]]), ([[-20, 8], [-46, -10], [-58, 12]], [[20, 8], [44, -8], [60, 16]]),
            ([[-20, 8], [-52, 14], [-66, 50]], [[20, 8], [48, -12], [68, 6]]), ([[-20, 8], [-48, -12], [-68, 6]], [[20, 8], [52, 14], [66, 50]]),
            ([[-20, 8], [-54, 22], [-62, 58]], [[20, 8], [54, 22], [62, 58]]), ([[-20, 8], [-44, 6], [-46, 28]], [[20, 8], [44, 6], [46, 28]]))[k]
    out = [(2, [[0, -46], [-38, 58], [-14, 69], [14, 69], [38, 58], [0, -46]]), (1, [[-12, 30], [-12, 43]]), (1, [[12, 30], [12, 43]]), (1, _arc(0, 20, 11, 9, 190, 350, 3) if k != 5 else [[-6, 14], [6, 14]])]
    return _all(out + [(1, s) for s in legs + arms], turn=lean, dy=y)


def _tiny(x: float, y: float, s: float, k: int = 0, face: bool = True) -> list:
    """The slice again, small, in somebody else's picture."""
    return _all([(2, p) for i, (_, p) in enumerate(_slice(k)) if face or i not in (1, 2, 3)], scale=s, dx=x, dy=y)


def _block(k: int = 0) -> list:
    """An office block at night: 0 half the lights still on, 1 one left, on the top floor."""
    out = [(0, [[-52, -96], [-52, 84], [52, 84], [52, -96]]), (0, [[-100, -96], [100, -96]]), (0, [[-52, 20], [-92, 20], [-92, -96]]), (1, [[-14, -96], [-14, -66], [14, -66], [14, -96]]), (1, [[0, 84], [0, 100]])]
    lit = ((-28, 58), (28, 58), (0, 22), (-28, -14), (28, -14), (-28, -46), (-74, -8)) if k % 2 == 0 else ((28, 58),)
    out += [(2, _rect(11, 11, x, y)) for x, y in lit]
    return out + ([(1, _arc(78, 74, 17, 17, 60, 300, 6) + _arc(86, 74, 11, 14, 290, 70, 4))] if k % 2 else [])


def _claw(k: int = 0) -> list:
    """The claw from an arcade machine: 0 open over the pile, 1 going up with the slice in it."""
    y, w = (0, 24)[k % 2], (46, 40)[k % 2]
    out = [(0, [[-14, 100], [-14, 44 + y], [14, 44 + y], [14, 100]]), (0, [[-24, 44 + y], [24, 44 + y], [24, 30 + y], [-24, 30 + y], [-24, 44 + y]])]
    out += [(0, [[s * 18, 30 + y], [s * w, 4 + y], [s * (w - 4), -28 + y], [s * (w - 24), -44 + y]]) for s in (-1, 1)]
    if k % 2:
        out += _all(_slice(4)[:6], scale=0.62, dy=-14)
    return out + [(1, _ring(x, yy, 14, 6)) for x, yy in ((-78, -84), (-48, -84), (48, -84), (78, -84))]


def _magnet(k: int = 0) -> list:
    """A horseshoe magnet, coins flying to it, closer on the second step."""
    d = (0, 20)[k % 2]
    out = [(0, [[-84, -26], [-84, 34], *_arc(-24, 34, 60, 60, 180, 0, 8)[1:], [36, -26], [12, -26], [12, 34], *_arc(-24, 34, 36, 36, 0, 180, 6)[1:], [-60, -26], [-84, -26]]), (1, [[-84, -4], [-60, -4]]), (1, [[12, -4], [36, -4]])]
    out = _all(out, turn=-38, dx=-6, dy=20)
    return out + [(2, _ring(x - d, y + d, r, 7)) for x, y, r in ((20, -52, 17), (66, -34, 14), (52, -84, 16))] + [(1, _ray(x - d, y + d, -45, r + 8, r + 24)) for x, y, r in ((20, -52, 17), (66, -34, 14))]


def _coin(k: int = 0) -> list:
    """A coin and a knife: 0 the blade coming down, 1 the coin in quarters, one leaving."""
    if k % 2 == 0:
        return [(2, _ring(0, -26, 62, 16)), (2, _arc(0, -26, 48, 48, 40, 320, 9)), (2, [[0, -4], [0, -48]]), (0, [[-64, 52], [52, 52], [84, 74], [-64, 74], [-64, 52]]), (1, [[-64, 56], [-100, 56], [-100, 70], [-64, 70]]), *[(1, [[x, 44], [x, 34]]) for x in (-40, 0, 40)]]
    out = [(2, _wedge(dx * 8, dy * 8, 70, a, 90, 5)) for a, dx, dy in ((135, -1, 1), (225, -1, -1), (315, 1, -1))]
    return out + [(2, _wedge(28, 28, 70, 45, 90, 5)), (1, _ray(0, 0, 32, 106, 128)), (1, _ray(0, 0, 58, 106, 128)), (0, [[0, -96], [0, -84]]), (0, [[-96, 0], [-84, 0]])]


def _wallet(k: int = 0) -> list:
    """An open wallet with nothing in it but a moth, further off on the second step."""
    x, y = ((18, 44), (44, 70))[k % 2]
    moth = [(1, [[0, -10], [0, 12]]), *[(2, [[0, 6], [s * 26, 24], [s * 30, 4], [0, -2], [s * 20, -18], [0, -8]]) for s in (-1, 1)], (1, [[-7, 24], [0, 12], [7, 24]])]
    return [(0, [[-84, -84], [-84, -6], [84, -6], [84, -84], [-84, -84]]), (0, [[-84, -6], [-72, 26], [-20, 26]]), (0, [[84, -6], [72, 26], [60, 26]]), (1, [[84, -30], [44, -30], [36, -45], [44, -60], [84, -60]]), (1, _ring(56, -45, 5, 5)),
            (1, [[-72, -72], [22, -72]])] + _all(moth, scale=0.95, dx=x, dy=y, turn=-18) + [(1, _arc(-22, 34, 22, 26, 250, 340, 4))]


def _search(k: int = 0) -> list:
    """A magnifying glass going over a trail of footprints."""
    x, y = ((-26, -6), (20, 22))[k % 2]
    prints = ((-84, -76), (-52, -70), (-34, -38), (0, -30), (16, 6), (48, 14), (64, 50), (92, 58))
    out = [(0, _ring(x, y, 44, 14)), (0, [[x - 31, y - 31], [x - 72, y - 72]]), (0, [[x - 26, y - 38], [x - 66, y - 79]]), (1, _arc(x, y, 32, 32, 110, 160, 3))]
    return out + [(2, [[a, b - 6], [a + 5, b + 8]]) for a, b in prints] + _tiny(x, y - 2, 0.36, 5)


def _nose(k: int = 0) -> list:
    """A round face that is not telling the truth: 0 the nose, 1 longer, 2 longer still with a bird on it, 3 tied in a knot."""
    k %= 4
    n = (-2, 40, 98, 0)[k]
    head = [(0, _arc(-52, 0, 46, 46, 10, 350, 14)), (1, [[-62, 12], [-62, 24]]), (1, [[-32, 12], [-32, 24]]), (1, [[-72, 34], [-56, 38]]), (1, [[-38, 38], [-22, 32]]), (1, [[-66, -24], [-34, -20]])]
    if k == 3:
        return head + [(1, [[-7, 8], [28, 10], [54, 30], [70, 8], [48, -12], [32, 10], [52, 32], [68, 36], [88, 16]]), (1, [[-7, -8], [18, -4], [36, -4], [44, 16], [64, 22], [82, 6]]), *[(2, _ray(58, 14, d, 42, 58)) for d in (60, 90, 120)]]
    out = head + [(1, [[-7, 8], [n, 7], [n + 5, 0], [n, -7], [-7, -8]])]
    if k == 2:
        out += [(2, [[30, 20], [24, 40], [36, 60], [56, 60], [70, 44], [92, 54], [66, 30], [46, 22], [30, 40], [24, 40]]), (2, [[24, 50], [12, 46], [26, 42]]), (2, [[44, 22], [44, 8]])]
    return out + ([(2, _ray(n + 4, 0, d, 14, 30)) for d in (-40, 0, 40)] if k < 2 else [])


def _mask(k: int = 0) -> list:
    """A smiling mask on a stick: 0 held up, 1 lowered, the slice behind it, 2 on the floor, the slice walking off."""
    k %= 3
    face = [(0, [[-46, 56], [0, 64], [46, 56], [48, 10], [28, -34], [0, -48], [-28, -34], [-48, 10], [-46, 56]]), (1, _arc(-20, 22, 12, 9, 200, -20, 4)), (1, _arc(20, 22, 12, 9, 200, -20, 4)), (1, [[-28, -6], *_arc(0, -8, 26, 22, 200, 340, 4), [28, -6], [-28, -6]])]
    stick = [(1, [[40, -20], [62, -100]])]
    if k == 0:
        return _all(face, scale=1.2, dy=22) + [(1, [[46, -4], [66, -100]]), (2, [[-84, 74], [-70, 60]]), (2, [[84, 74], [72, 60]]), (2, [[-92, 30], [-76, 26]]), (2, [[92, 30], [78, 26]])]
    if k == 1:
        return _all(face + stick, scale=0.72, turn=18, dx=54, dy=-30) + _all(_slice(5), scale=0.88, dx=-36, dy=10)
    return _all(face, scale=0.72, turn=78, dx=-44, dy=-56) + _all(_slice(1), scale=0.8, dx=48, dy=12)


def _puppet(k: int = 0) -> list:
    """The slice on strings: 0 one leg up, 1 the other, 2 the strings cut, and it is off."""
    k %= 3
    tilt = (12, -12, 26)[k]
    bar_ = _all([(0, [[-56, 0], [56, 0]]), (0, [[0, -14], [0, 14]])], turn=tilt, dy=86)
    if k == 2:
        return bar_ + [(1, [[x, y], [x + 6, y - 16], [x - 4, y - 30]]) for x, y in ((-48, 62), (0, 74), (46, 104))] + _all(_slice(4), scale=0.8, dx=4, dy=-30)
    ends = _all([(0, [[-56, 0], [56, 0]])], turn=tilt, dy=86)[0][1]
    body = _all(_slice((3, 2)[k]), scale=0.78, dy=-26)
    hands = [body[6][1][-1], body[7][1][-1]]
    return bar_ + body + [(0, [ends[0], hands[0]]), (0, [ends[1], hands[1]]), (0, [[0, 80], [(a + b) / 2 for a, b in zip(body[0][1][2], body[0][1][3])]])]


def _barbell(k: int = 0) -> list:
    """The slice and a barbell: 0 it will not move, 1 up, knees shaking, 2 let go."""
    k %= 3
    y, bow = (-62, 74, -64)[k], (0, -6, 0)[k]
    out = [(0, [[-60, y], [0, y - bow], [60, y]])] + [(0, _rect(7, 32, s * 67, y)) for s in (-1, 1)] + [(0, _rect(5, 20, s * 86, y)) for s in (-1, 1)]
    if k == 2:
        return out + _all(_slice(4), scale=0.78, dy=20) + [(1, [[s * 66, -26], [s * 74, -12]]) for s in (-1, 1)] + [(1, [[-100, -98], [100, -98]])]
    body = [(2, [[0, -36], [-32, 48], [-12, 57], [12, 57], [32, 48], [0, -36]]), (1, [[-14, 32], [-5, 27]]), (1, [[14, 32], [5, 27]]), (1, [[-9, 12], [-3, 17], [3, 12], [9, 17]])]
    if k == 0:
        return out + _all(body, dy=14) + [(1, [[s * 16, 20], [s * 42, -14], [s * 34, -60]]) for s in (-1, 1)] + [(1, [[s * 5, -8], [s * 18, -92]]) for s in (-1, 1)] + [(1, _ray(s * 30, 74, 90 - s * 40, 6, 22)) for s in (-1, 1)]
    return out + _all(body, dy=-18, scale=0.9) + [(1, [[s * 16, -12], [s * 46, 14], [s * 42, 70]]) for s in (-1, 1)] + [(1, [[s * 5, -36], [s * 30, -62], [s * 18, -94], [s * 32, -94]]) for s in (-1, 1)]


def _ego(k: int = 0) -> list:
    """A head that swells like a balloon: 0 pleased with itself, 1 enormous, a pin on its way, 2 bang."""
    k %= 3
    if k == 2:
        spikes = [p for i in range(10) for p in (_ray(0, 14, 36 * i, 0, 84)[1], _ray(0, 14, 36 * i + 18, 0, 48)[1])]
        return [(1, spikes + spikes[:1]), (0, [[0, -36], [-8, -60], [8, -78], [0, -100]]), (2, [[-14, 24], [-4, 4]]), (2, [[-14, 4], [-4, 24]]), (2, [[6, 24], [16, 4]]), (2, [[6, 4], [16, 24]]), (0, [[98, 60], [60, 40]]), (0, _ring(100, 62, 6, 5))]
    r = (44, 74)[k]
    out = [(0, _arc(0, 18, r, r, -84, 264, 16)), (0, [[-8, 18 - r], [-12, 6 - r], [12, 6 - r], [8, 18 - r]]), (0, [[0, 6 - r], [-7, -18 - r], [6, -28 - r]]), (1, _arc(-r * 0.36, 26, 10, 7, 180, 0, 3)), (1, _arc(r * 0.36, 26, 10, 7, 180, 0, 3)),
           (1, _arc(0, 4, r * 0.4, r * 0.28, 190, 350, 5)), (2, [[-24, 14 + r], [-28, 38 + r], [-12, 26 + r], [0, 42 + r], [12, 26 + r], [28, 38 + r], [24, 14 + r]] if k == 0 else [[-26, 84], [-34, 100], [-14, 94], [0, 108], [14, 94], [34, 100], [26, 84]])]
    return _all(out, scale=0.92) + ([(1, [[74, -44], [100, -62]]), (1, _ring(100, -68, 7, 5))] if k else [])


def _megaphone(k: int = 0) -> list:
    """A megaphone; on the second step the sound comes out."""
    out = [(0, [[-46, 18], [36, 62], [36, -62], [-46, -18], [-46, 18]]), (0, [[-46, 18], [-72, 14], [-72, -14], [-46, -18]]), (0, _arc(36, 0, 15, 62, 90, -90, 7)), (1, [[-30, -26], [-22, -68], [-4, -68], [-10, -37]]), (1, [[-26, 0], [16, 0]])]
    out = _all(out, turn=14, dx=-20, dy=-8)
    return out + ([(2, _arc(4, 0, r, r, -22 + 14, 22 + 14, 4)) for r in (68, 88, 106)] if k % 2 else [(2, _ray(-10, 0, d, 74, 98)) for d in (-14, 14, 42)])


def _bouquet(k: int = 0) -> list:
    """Flowers, to say sorry with; in the second step they have opened."""
    k %= 2
    out = [(1, [[-34, 0], [0, -92], [34, 0], [14, -8], [0, 0], [-14, -8], [-34, 0]]), (1, [[-24, -98], [0, -76], [24, -98]])]
    lip = 30 if k else 17                                           # tulips: a cup with three points, wider once it opens
    for x, y in ((-62, 44), (0, 78), (62, 44)):
        cup = [[x - 14, y - 26], [x - 25, y - 4], [x - lip, y + 26], [x - 10, y + 8], [x, y + 30], [x + 10, y + 8], [x + lip, y + 26], [x + 25, y - 4], [x + 14, y - 26], [x - 14, y - 26]]
        out += [(1, [[x * 0.25, 0], [x * 0.85, y - 28]]), (0 if x else 2, cup)]
    return out


def _mug(k: int = 0) -> list:
    """The first coffee, pleased with itself; the steam goes the other way on the second step."""
    s = (1, -1)[k % 2]
    out = [(0, [[-56, 22], [-50, -70], [-36, -84], [36, -84], [50, -70], [56, 22], [-56, 22]]), (0, _arc(52, -26, 34, 30, 78, -86, 6)), (1, _arc(-18, -18, 8, 7, 180, 0, 3)), (1, _arc(18, -18, 8, 7, 180, 0, 3)), (1, _arc(0, -36, 24, 20, 195, 345, 5))]
    return out + [(2, [[x, 36], [x + 9 * s, 50], [x - 9 * s, 68], [x, 84]]) for x in (-28, 0, 28)] + [(1, [[-86, -92], [86, -92]])]


def _mirror(k: int = 0) -> list:
    """The slice and a tall mirror: 0 looking, 1 the reflection waves back, bigger."""
    k %= 2
    out = [(0, _arc(38, 8, 48, 84, 90, 450, 16)), (0, [[8, -60], [-2, -98]]), (0, [[68, -60], [78, -98]]), (1, [[62, 62], [74, 40]])]
    you = _all(_slice(0)[:1] + _slice(0)[4:6], scale=0.62, dx=-68, dy=-34)
    return out + you + _all(_slice((0, 4)[k]), scale=(0.56, 0.68)[k], dx=38, dy=(2, 0)[k])


def _checklist(k: int = 0) -> list:
    """A clipboard: 0 nothing done, 1 ticked, all of it."""
    out = [(0, _rect(58, 78, 0, -14)), (0, [[-24, 64], [-20, 84], [20, 84], [24, 64]]), (0, _ring(0, 88, 7, 5))]
    for y in (34, -2, -38, -70):
        out += [(1, [[-10, y], [42, y]]), (2, [[-46, y + 2], [-36, y - 9], [-20, y + 14]]) if k % 2 else (1, _rect(9, 9, -34, y))]
    return out


def _cloud(k: int = 0) -> list:
    """A cloud: 0 shut, 1 the sun breaking through it."""
    c = [[-70, -6], *_arc(-56, 20, 28, 28, 230, 60, 5), *_arc(-6, 38, 40, 38, 160, 20, 6), *_arc(52, 16, 34, 32, 90, -60, 5), [64, -14], [-62, -14]]
    if k % 2 == 0:
        return [(0, c), (1, [[-40, -40], [40, -40]]), (1, [[-56, -62], [20, -62]]), (1, [[-20, -84], [52, -84]])]
    return [(0, c)] + [(2, _ray(0, 10, d, 34, 108)) for d in (218, 238, 257, 283, 302, 322)] + [(2, _arc(40, 58, 34, 34, -10, 150, 6))] + [(2, _ray(40, 58, d, 44, 60)) for d in (20, 70, 120)]


def _jigsaw(k: int = 0) -> list:
    """The last piece of a jigsaw: 0 it is the slice, 1 it does not go in, whichever way it is turned."""
    hole = [(0, [[-98, -84], [-98, 84], [44, 84], [44, 30], [30, 36], [10, 26], [10, -10], [30, -20], [44, -14], [44, -84], [-98, -84]]), (1, [[-50, 84], [-50, 52], [-62, 42], [-50, 28], [-50, -84]]), (1, [[-98, -4], [-72, -4], [-60, 8], [-50, -4], [10, 8]])]
    piece = _all([(2, _slice(0)[0][1])], scale=0.62, turn=(-90, -32)[k % 2], dx=(76, 70)[k % 2], dy=(8, 14)[k % 2])
    return hole + piece + [(1, _ray(66, 10, d, 44, 60)) for d in ((60, 90, -60, -90) if k % 2 else (80, -80))]


def _envy(k: int = 0) -> list:
    """Two narrowed eyes, sliding left, then right."""
    x = (-14, 14)[k % 2]
    out = []
    for s in (-1, 1):
        out += [(0, [[s * 92, 8], [s * 70, 26], [s * 14, 4], [s * 22, -16], [s * 50, -28], [s * 80, -16], [s * 92, 8]]), (0, [[s * 98, 58], [s * 12, 22]]), (1, _arc(s * 52 + x, -2, 13, 15, 0, 360, 7)), (1, [[s * 52 + x, -8], [s * 52 + x, 4]])]
    return out + [(2, [[-26, -70], [-12, -62], [0, -70], [12, -62], [26, -70]])]


def _blinds(k: int = 0) -> list:
    """A window blind: 0 open, the city behind it, 1 shut."""
    out = [(0, _rect(82, 84)), (0, [[-92, 84], [92, 84]]), (2, [[66, 84], [66, -30], [61, -42], [71, -42], [66, -30]])]
    if k % 2:
        return out + [(1, [[-82, y], [56, y]]) for y in range(66, -84, -19)]
    return out + [(1, [[-82, 62], [56, 62]]), (1, [[-82, 48], [56, 48]]), (1, [[-82, -40], [-60, -40], [-60, 6], [-32, 6], [-32, -22], [-8, -22], [-8, 26], [20, 26], [20, -34], [48, -34], [48, -8], [56, -8]]), (2, _ring(32, 22, 9, 6))]


def _scales(k: int = 0) -> list:
    """Scales: 0 the slice outweighs a pile of coins, 1 level."""
    t = (13, 0)[k % 2]
    a, b = 70 * math.cos(math.radians(t)), 70 * math.sin(math.radians(t))
    out = [(0, [[0, 74], [0, -84]]), (0, [[-36, -92], [36, -92], [0, -76], [-36, -92]]), (0, [[-a, 56 - b], [a, 56 + b]]), (0, _ring(0, 80, 7, 5))]
    for s, y in ((-1, 56 - b), (1, 56 + b)):
        out += [(1, [[s * a, y], [s * a - 28, y - 62], [s * a + 28, y - 62], [s * a, y]]), (1, _arc(s * a, y - 62, 28, 14, 180, 360, 4))]
    return out + _all([(2, _slice(0)[0][1])], scale=0.4, dx=-a, dy=56 - b - 44) + [(2, _arc(a, 56 + b - 58 + 9 * i, 14, 5, 0, 360, 5)) for i in range(3)]


def _cards(k: int = 0) -> list:
    """A house of cards: 0 standing, 1 coming down."""
    if k % 2 == 0:
        out = [(0, [[x - 20, y], [x, y + 54], [x + 20, y]]) for x, y in ((-46, -90), (0, -90), (46, -90), (-23, -32), (23, -32), (0, 26))]
        return out + [(1, [[-46, -34], [46, -34]]), (1, [[-23, 24], [23, 24]]), (2, [[0, 98], [-8, 88], [0, 78], [8, 88], [0, 98]])]
    out = _all([(0, _rect(15, 25))], turn=30, dx=-62, dy=-44) + _all([(0, _rect(15, 25))], turn=-52, dx=-6, dy=-8) + _all([(0, _rect(15, 25))], turn=74, dx=54, dy=-52) + _all([(0, _rect(15, 25))], turn=14, dx=48, dy=36) + _all([(0, _rect(15, 25))], turn=-24, dx=-46, dy=52)
    return out + [(2, [[-6, 4], [-14, -8], [-6, -20], [2, -8], [-6, 4]]), (2, _ring(48, 36, 7, 4)), (1, [[-96, -92], [96, -92]]), *[(1, [[x, y], [x, y + 18]]) for x, y in ((-86, 40), (0, 40), (88, 30), (20, 70))]]


def _curtain(k: int = 0) -> list:
    """A stage curtain: 0 shut, 1 pulled back, and only the slice there, in a spotlight."""
    out = [(0, [[-98, 88], [98, 88]]), (0, [p for i in range(6) for p in ([-98 + 33 * i, 88], [-81 + 33 * i, 70])] + [[98, 88]]), (0, [[-98, -92], [98, -92]])]
    if k % 2 == 0:
        return out + [(1, [[x, 68], [x + 6, -20], [x, -90]]) for x in (-84, -56, -28)] + [(1, [[x, 68], [x - 6, -20], [x, -90]]) for x in (28, 56, 84)] + [(2, [[0, 70], [0, -90]])]
    return out + [(1, [[s * 58, 70], [s * 66, 0], [s * 90, -16], [s * 80, -90]]) for s in (-1, 1)] + [(1, [[s * 78, 70], [s * 84, 4]]) for s in (-1, 1)] + _tiny(0, -26, 0.68, 5) + [(1, _arc(0, -84, 40, 7, 0, 360, 8))]


def _moustache(k: int = 0) -> list:
    """The slice, close up: 0 as it is, 1 behind round glasses and a curled moustache, in a bow tie."""
    out = [(2, [[0, -100], [-66, 74], [-26, 92], [26, 92], [66, 74], [0, -100]])]
    if k % 2 == 0:
        return out + [(1, [[-22, 36], [-22, 56]]), (1, [[22, 36], [22, 56]]), (1, _arc(0, 12, 18, 12, 190, 350, 4)), (0, _arc(86, 20, 12, 12, 160, -20, 5) + [[90, -2], [90, -12]]), (0, [[90, -22], [90, -26]])]
    return out + [(0, _ring(-25, 44, 20, 9)), (0, _ring(25, 44, 20, 9)), (0, [[-5, 44], [5, 44]]), (0, [[-45, 48], [-72, 54]]), (0, [[45, 48], [72, 54]]), (1, [[0, 10], [-18, 16], [-36, 4], [-52, 16], [-46, 0], [-24, -6], [0, 4], [24, -6], [46, 0], [52, 16], [36, 4], [18, 16], [0, 10]]),
                  (1, [[-22, 40], [-22, 48]]), (1, [[22, 40], [22, 48]]), (0, [[0, -44], [-30, -30], [-30, -58], [30, -30], [30, -58], [0, -44]])]


def _swan(k: int = 0) -> list:
    """A swan, perfectly calm above the water; below it the feet are going like mad."""
    k %= 2
    out = [(0, [[-34, -4], [-24, 22], [-46, 52], [-42, 80], [-20, 88], [-4, 74], [-8, 62], [-24, 66], [-10, 40], [4, 24], [40, 30], [88, 44], [74, 6], [52, -10]]), (2, [[-4, 74], [16, 64], [-8, 62]]), (0, [[20, 16], [44, 20], [66, 12]]), (1, [[-26, 78], [-22, 78]]),
           (1, [[-100, -10], [-80, -4], [-60, -10], [-40, -4], [-20, -10], [0, -4], [20, -10], [40, -4], [60, -10], [80, -4], [100, -10]])]
    for x, a in ((-6, (1, -1)[k]), (34, (-1, 1)[k])):
        out += [(2, [[x, -14], [x + 14 * a, -44], [x - 4 + 22 * a, -66], [x + 20 + 22 * a, -70], [x + 14 * a, -44]]), (1, _arc(x + 10 * a, -52, 42, 34, 200 if a > 0 else 340, 250 if a > 0 else 290, 3))]
    return out


def _crown(k: int = 0) -> list:
    """The slice in a crown: 0 it fits, 1 it has got far too big and come down over the eyes."""
    body = _all(_slice(0), scale=0.9, dy=-14)
    if k % 2 == 0:
        return body + [(0, [[-34, 42], [-44, 86], [-20, 64], [0, 94], [20, 64], [44, 86], [34, 42], [-34, 42]])]
    return body[:1] + body[3:] + [(0, [[-60, 6], [-80, 78], [-36, 48], [0, 92], [36, 48], [80, 78], [60, 6], [-60, 6]]), (0, [[-64, 20], [64, 20]]), *[(1, _ring(x, y, 6, 4)) for x, y in ((-80, 86), (0, 100), (80, 86))]]


def _lamp(k: int = 0) -> list:
    """A desk lamp: 0 off, 1 on, the slice caught in the light."""
    out = [(0, [[-92, -90], [-36, -90], [-42, -78], [-86, -78], [-92, -90]]), (0, [[-64, -78], [-84, -2], [-30, 56]]), (0, [[-38, 74], [-14, 44], [28, 38], [-20, 92], [-38, 74]]), (1, _ring(-84, -2, 6, 5)), (1, _arc(10, 44, 11, 11, 200, 20, 4))]
    if k % 2 == 0:
        return out + [(1, [[-100, -92], [100, -92]])]
    return out + [(2, [[-14, 44], [-6, -90]]), (2, [[28, 38], [98, -72]])] + _all(_slice(4), scale=0.5, dx=46, dy=-46)


def _truce(k: int = 0) -> list:
    """The slice with a white flag, waving it one way and then the other."""
    s = (1, -1)[k % 2]
    out = [(1, [[34, -30], [34, 96]]), (0, [[34, 94], [58, 94 + 8 * s], [80, 94 - 8 * s], [100, 94], [100, 44], [80, 44 - 8 * s], [58, 44 + 8 * s], [34, 44]])]
    body = _all(_slice(0), scale=0.86, dx=-24, dy=-14)
    return out + body[:7] + [(1, [[-3, -10], [20, -18], [34, 4]])]


def _chart(k: int = 0) -> list:
    """A line on a chart: 0 going up, 1 straight through the floor."""
    out = [(0, [[-88, 88], [-88, -60], [92, -60]]), *[(0, [[-88, y], [-78, y]]) for y in (-20, 20, 60)]]
    if k % 2 == 0:
        return out + [(2, [[-80, -48], [-48, -20], [-24, -34], [8, 14], [30, 0], [74, 62]]), (2, [[50, 62], [76, 64], [76, 38]])]
    return out + [(1, [[-80, 40], [-52, 66], [-30, 46], [-6, 62], [22, 0], [36, 14], [62, -98]]), (1, [[44, -78], [62, -100], [76, -74]]), (1, [[30, -52], [40, -66], [24, -72]]), (1, [[84, -52], [80, -70], [94, -74]])] + _tiny(-62, 92 - 18, 0.2, 4)


def _till(k: int = 0) -> list:
    """A cash register: 0 shut, 1 the drawer out, and nothing in it."""
    k %= 2
    out = [(0, [[-60, -34], [-60, 6], [-34, 34], [44, 34], [60, 6], [60, -34], [-60, -34]]), (0, _rect(24, 14, 20, 62)), (0, [[20, 48], [20, 34]]), (0, [[-60, 6], [60, 6]]), *[(1, [[x, 14], [x + 10, 14]]) for x in (-34, -12, 10, 32)], *[(1, [[x, 24], [x + 10, 24]]) for x in (-28, -8, 12)]]
    if not k:
        return out + [(0, _rect(72, 20, 0, -56)), (1, [[-10, -56], [10, -56]]), (2, [[10, 56], [10, 68]]), (2, _rect(6, 6, 26, 62))]
    return out + [(1, [[-72, -36], [-94, -84], [94, -84], [72, -36]]), (1, [[-94, -84], [-94, -98], [94, -98], [94, -84]]), (1, [[-28, -40], [-36, -80]]), (1, [[28, -40], [36, -80]]), (2, [[60, 66], [78, 82]]), (2, [[62, 54], [86, 56]]), (2, [[40, 84], [46, 100]])]


def _flyaway(k: int = 0) -> list:
    """An invoice: 0 on the desk, 1 folded into a paper plane, looping away."""
    if k % 2 == 0:
        return [(0, [[-54, -94], [-54, 94], [34, 94], [54, 72], [54, -94], [-54, -94]]), (0, [[34, 94], [34, 72], [54, 72]]), *[(1, [[-38, y], [r, y]]) for y, r in ((58, 10), (34, 38), (14, 38), (-6, 38))], (2, [[4, -44], [40, -44]]), (2, [[4, -54], [40, -54]]), (2, _ring(20, -24, 9, 6))]
    return _all([(0, [[96, 34], [-10, 74], [8, 24], [96, 34]]), (0, [[96, 34], [-24, -4], [8, 24]]), (0, [[8, 24], [2, -16], [22, 11]]), (1, [[20, 58], [40, 42]])], dx=0, dy=16) + [(2, _arc(-40, -44, 30, 26, 60, -230, 9) + [[-84, -80], [-98, -92]])]


def _piggy(k: int = 0) -> list:
    """A piggy bank: 0 on its feet, a coin going in, 1 upside down, being shaken."""
    pig = [(0, _arc(0, 0, 62, 44, 200, 520, 14)), (0, [[-58, -14], [-78, -16], [-82, 14], [-60, 16]]), (0, [[-34, 36], [-46, 62], [-14, 44]]), *[(0, [[x, -36], [x, -62], [x + 18, -62], [x + 18, -40]]) for x in (-36, 16)], (0, [[62, 8], [78, 20], [70, 32], [82, 40]]), (1, _ring(-38, 10, 4, 3)), (1, [[-6, 34], [24, 34]]), (1, [[-74, -4], [-74, 4]])]
    if k % 2 == 0:
        return _all(pig, dy=-26) + [(2, _ring(9, 58, 22, 10)), (2, [[9, 48], [9, 68]])]
    return _all(pig, turn=192, dy=28) + [(2, _ring(x, y, r, 6)) for x, y, r in ((-12, -44, 11), (6, -80, 13))] + [(1, _arc(0, 28, r, r * 0.8, a, a + 34, 3)) for r, a in ((98, -14), (98, 160))]


def _leak(k: int = 0) -> list:
    """A money bag with a hole in it, a trail of coins under it."""
    n = (3, 5)[k % 2]
    out = [(0, [[-18, 54], [-62, 6], [-66, -34], [-40, -56], [34, -56], [64, -34], [60, 6], [18, 54], [-18, 54]]), (0, [[-18, 54], [-32, 84], [-8, 76], [8, 88], [30, 82], [18, 54]]), (1, [[-22, 60], [22, 60]]), *[(1, p) for p in ([[22, 12], [-20, -34]], _ring(-14, 6, 7, 4), _ring(16, -28, 7, 4))], (1, [[34, -56], [42, -44], [48, -54], [56, -40]])]
    return _all(out, dy=12, dx=-10) + [(2, _arc(46 + (0, 12, -4, 18, 34)[i], -62 - 11 * i, 9, 6, 0, 360, 5)) for i in range(n)]


def _dizzy_pie(k: int = 0) -> list:
    """The pie with a tenth missing has lost its mind: coils for eyes, going round."""
    coil = icons._coil
    out = [(0, [[0, 0], *_arc(0, 0, 90, 90, 63, 387, 18), [0, 0]])]
    out += [(1, [[-34 + p[0], 26 + p[1]] for p in coil(1.8, 3, 21, 10, 90 * k)]), (1, [[30 + p[0], -14 + p[1]] for p in coil(1.8, 3, 19, 10, 90 * k + 180)])]
    return out + [(1, [[-56, -34], [-42, -44], [-30, -34], [-16, -46], [-4, -40], [10, -54]]), (2, _all([(2, _wedge(0, 0, 60, 45))], dx=(42, 56)[k % 2], dy=(42, 34)[k % 2], turn=(0, 30)[k % 2])[0][1])]


def _coinrun(k: int = 0) -> list:
    """A coin with legs, running flat out."""
    legs = (([[-10, -36], [-40, -52], [-66, -36]], [[14, -36], [46, -54], [34, -88], [50, -88]]), ([[-6, -38], [-18, -66], [-44, -84], [-50, -70]], [[14, -36], [30, -64], [18, -90], [36, -92]]))[k % 2]
    arms = (([[-46, 14], [-66, -6], [-84, 12]], [[48, 10], [70, -8], [86, 14]]), ([[-46, 10], [-60, -16], [-40, -26]], [[48, 14], [62, 34], [82, 26]]))[k % 2]
    return [(2, _ring(0, 16, 54, 14)), (2, _arc(0, 16, 42, 42, 60, 300, 8)), (0, [[8, 22], [8, 34]]), (0, [[28, 22], [28, 34]]), (0, _arc(18, 6, 14, 12, 190, 350, 4)), *[(0, s) for s in legs + arms], *[(1, [[x, y], [x + 22, y]]) for x, y in ((-100, 46), (-94, -18), (-104, 24))]]


def _shredder(k: int = 0) -> list:
    """A paper shredder: 0 the sheet going in, 1 the strips coming out."""
    out = [(0, [[-66, -18], [-66, 22], [66, 22], [66, -18], [-66, -18]]), (0, [[-54, -18], [-48, -96], [48, -96], [54, -18]]), (2, _ring(50, 2, 5, 4))]
    if k % 2 == 0:
        return out + [(1, [[-38, 22], [-38, 98], [38, 98], [38, 22]]), *[(1, [[-24, y], [24, y]]) for y in (82, 64, 46)]]
    return out + [(1, [[-38, 22], [-38, 44], [38, 44], [38, 22]])] + [(1, [[x, -18], [x + 4, -44], [x - 4, -66], [x + 2, -88]]) for x in (-34, -20, -6, 8, 22, 36)]


def _tap(k: int = 0) -> list:
    """A tap over a glass: 0 drip, drip, 1 it runs over the top."""
    out = [(0, [[-98, 74], [-24, 74], [4, 62], [6, 34], [-14, 34], [-18, 50], [-98, 50]]), (0, [[-52, 74], [-52, 92]]), (0, [[-72, 92], [-32, 92]]), (0, [[-42, -10], [-34, -92], [28, -92], [36, -10]])]
    if k % 2 == 0:
        return out + [(1, [[-39, -52], [-20, -48], [0, -54], [32, -50]]), *[(1, [[-4, y + 12], [-10, y - 2], [-4, y - 8], [2, y - 2], [-4, y + 12]]) for y in (16, -18)], (2, _ring(-6, -74, 8, 5))]
    return out + [(1, [[-10, 34], [-10, -14]]), (1, [[2, 34], [2, -14]]), (1, _arc(-3, -10, 42, 12, 180, 0, 6)), (1, [[-45, -10], [-54, -34], [-50, -88]]), (1, [[39, -10], [48, -36], [44, -88]]), (1, [[-84, -92], [78, -92]]), (2, _ring(-6, -70, 8, 5))]


def _gem(k: int = 0) -> list:
    """A drop, and then the drop is a cut diamond."""
    if k % 2 == 0:
        return [(0, [[0, 92], [-46, 4], [-44, -36], [-20, -64], [0, -70], [20, -64], [44, -36], [46, 4], [0, 92]]), (1, _arc(0, -20, 28, 32, 190, 260, 4)), (2, [[-84, 40], [-72, 52]]), (2, [[84, 40], [72, 52]])]
    out = [(0, [[-76, 26], [-44, 66], [44, 66], [76, 26], [0, -80], [-76, 26]]), (0, [[-76, 26], [76, 26]]), (0, [[-44, 66], [-26, 26], [0, 66], [26, 26], [44, 66]]), (0, [[-26, 26], [0, -80], [26, 26]])]
    return out + [(2, [[x, y + r], [x, y - r]]) for x, y, r in ((-82, 78, 15), (86, 70, 13), (68, -48, 12))] + [(2, [[x - r, y], [x + r, y]]) for x, y, r in ((-82, 78, 15), (86, 70, 13), (68, -48, 12))]


def _roll(k: int = 0) -> list:
    """An adding machine, and what it has added up: 0 a till roll, 1 a till roll out of the door."""
    out = [(0, [[-92, -92], [-80, -8], [-8, -8], [4, -92], [-92, -92]]), (1, _rect(28, 10, -44, -28)), *[(1, [[x, y], [x + 10, y]]) for y in (-54, -72) for x in (-74, -50, -26)]]
    if k % 2 == 0:
        return out + [(0, [[-70, -8], [-70, 60], [-56, 84], [-20, 84], [-32, 60], [-32, -8]]), *[(2, [[-62, y], [-40, y]]) for y in (44, 26, 8)]]
    return out + [(0, [[-70, -8], [-70, 56], [-40, 92], [30, 92], [66, 60], [62, 10], [30, -14], [34, -56], [96, -84]]), (0, [[-32, -8], [-32, 38], [-20, 54], [12, 56], [26, 44], [22, 24], [-2, -4], [6, -80], [76, -98]]),
                  *[(2, s) for s in ([[-62, 20], [-40, 20]], [[-56, 54], [-38, 40]], [[-12, 84], [-6, 64]], [[34, 72], [48, 50]], [[26, 2], [40, -8]], [[14, -44], [26, -46]])]]


def _lift(k: int = 0) -> list:
    """The lift: 0 shut, the arrow going up, 1 the doors open on a mirror ball."""
    out = [(0, [[-70, -96], [-70, 60], [70, 60], [70, -96]]), (0, [[-98, -96], [98, -96]]), (1, _rect(26, 13, 0, 82)), (1, _ring(88, -16, 6, 5))]
    if k % 2 == 0:
        return out + [(0, [[0, 60], [0, -96]]), (2, [[-14, 78], [-6, 90], [2, 78]]), (0, [[-54, 40], [-54, -76]]), (0, [[54, 40], [54, -76]]), (2, [[10, 76], [10, 90]])]
    return out + [(0, [[-50, 60], [-50, -96]]), (0, [[50, 60], [50, -96]]), (2, [[-14, 78], [-6, 90], [2, 78]]), (1, [[0, 60], [0, 38]]), (1, _ring(0, 12, 26, 10)), (1, _arc(0, 12, 10, 26, 90, 450, 8)), (1, [[-25, 12], [25, 12]])] + [(2, _ray(0, 12, d, 34, 100 if abs(d) > 90 else 34 + 40)) for d in (215, 250, 290, 325)]


def _ball(k: int = 0) -> list:
    """The mirror ball, which is the pie: 0 hanging, 1 its tiles a step round, the tenth glinting."""
    k %= 2
    out = [(0, [[0, 100], [0, 72]]), (0, _ring(0, 0, 72, 16)), (0, _arc(0, 0, (26, 44)[k], 72, 90, 270, 8)), (0, _arc(0, 0, (26, 44)[k], 72, 90, -90, 8)), (0, [[-72, 0], [72, 0]]), (0, [[-62, 36], [62, 36]]), (0, [[-62, -36], [62, -36]])]
    return out + [(2, _wedge(0, 0, 72, 45, 36, 3))] + [(1, _ray(0, 0, d + 18 * k, 82, 104)) for d in (10, 80, 115, 155, 200, 235, 320)]


def _adder(k: int = 0) -> list:
    """A calculator that can dance."""
    s = (1, -1)[k % 2]
    body = [(0, _rect(40, 60)), (1, _rect(30, 13, 0, 38)), *[(1, _rect(7, 6, x, y)) for y in (8, -14) for x in (-22, 0, 22)], (1, _arc(0, -38, 18, 9, 190, 350, 4))]
    out = _all(body, turn=12 * s, dy=14)
    return out + [(2, p) for p in ([[-44, 18], [-74, 18 + 26 * s], [-88, 18 + 50 * s]], [[44, 18], [74, 18 - 26 * s], [88, 18 - 50 * s]], [[-20, -44], [-24 - 10 * s, -70], [-20, -96], [-36, -96]], [[20, -44], [24 - 10 * s, -70], [20 + 14 * (s < 0), -96], [36 + 14 * (s < 0), -96]])]


def _copier(k: int = 0) -> list:
    """A photocopier making more slices."""
    out = [(0, [[-92, -90], [-92, -6], [6, -6], [6, -90], [-92, -90]]), (0, _all([(0, [[-92, 0], [6, 0], [6, 10], [-92, 10], [-92, 0]])], dx=0)[0][1]), (1, [[-80, -30], [-30, -30]]), (1, [[6, -50], [30, -58]])]
    place = (((-44, 50, 2), (52, -38, 3)), ((-44, 50, 3), (38, -48, 2), (76, 26, 4)))[k % 2]
    return out + [p for x, y, pose in place for p in _tiny(x, y, 0.44, pose, False)] + ([] if k % 2 else [(1, _ray(-43, 8, d, 40, 56)) for d in (20, 160)])


def _chair(k: int = 0) -> list:
    """The slice, spinning on an office chair."""
    out = [(0, [[-40, -34], [40, -34]]), (0, [[-46, -28], [-54, 40]]), (0, [[0, -34], [0, -70]]), (0, [[-44, -92], [0, -70], [44, -92]]), (0, [[0, -70], [0, -94]]), *[(1, _ring(x, -96, 5, 4)) for x in (-44, 0, 44)]]
    who = _all([p for i, p in enumerate(_slice((4, 2)[k % 2])) if i not in (4, 5)], scale=0.86, dy=6)
    return out + who + [(1, [[-14, -30], [-44, -44], [-58, -20]]), (1, [[14, -30], [44, -44], [58, -20]])] + [(1, _arc(0, -54, 88, 18, a, a + 50, 3)) for a in ((-10, 150), (30, 190))[k % 2]]


def _settle(k: int = 0) -> list:
    """The pie and its slice: 0 not speaking, a gap between them, 1 the slice taking a run at it."""
    k %= 2
    pie = [(0, [[-26, -22], *_arc(-26, -22, 66, 66, 63, 387, 16), [-26, -22]]), (1, [[-62, -12], [-62, 4]]), (1, [[-38, -12], [-38, 4]]), (1, _arc(-46, -42, 22, 16, 190, 350, 4) if k else [[-62, -48], [-34, -48]])]
    return pie + _all(_slice((0, 4)[k]), scale=0.5, dx=(74, 44)[k], dy=(-42, 58)[k])


def _contract(k: int = 0) -> list:
    """A contract: 0 a line to sign on, 1 signed, and a seal."""
    out = [(0, [[-66, -94], [-66, 94], [66, 94], [66, -94], [-66, -94]]), (0, [[-34, 74], [34, 74]]), *[(1, [[-48, y], [r, y]]) for y, r in ((50, 48), (32, 48), (14, 20))], (1, [[-48, -52], [24, -52]])]
    if k % 2 == 0:
        return out + [(2, [[-48, -40], [-38, -30]]), (2, [[-48, -30], [-38, -40]]), (0, [[30, -44], [84, 24], [94, 16], [40, -52], [28, -56], [30, -44]])]
    return out + [(2, [[-46, -46], [-34, -18], [-26, -46], [-14, -24], [-6, -46], [6, -28], [14, -44], [28, -36]]), (2, _wedge(34, -78 + 4, 30, 90)), (2, _ring(42, -70, 17, 8))]


def _filling(k: int = 0) -> list:
    """The pie filling up with rings of light: 0 four tenths, 1 seven, 2 all ten."""
    n = (4, 7, 10)[k % 3]
    out = [(0, _ring(0, 0, 90, 18))]
    return out + [(2, _wedge(0, 0, 78, 90 - 36 * i - 18, 28, 2)) for i in range(n)]


MINE = {                                       # name: (drawing, steps, motion, note, energy, tags); words never go on a frame that turns over
    "tenth_pie": (_pie, 4, {6: 140}, "a pie chart, a tenth of it leaving, then home", 3, {"office", "story"}),
    "pie_slice": (_slice, 6, {11: 150}, "a slice of pie on two legs: standing, running, dancing, jumping", 4, {"character", "party", "playful"}),
    "night_office": (_block, 2, {11: 110}, "an office block, the lights going out", 1, {"office", "city"}),
    "prize_claw": (_claw, 2, {8: 160}, "an arcade claw taking a slice", 3, {"playful"}),
    "coin_magnet": (_magnet, 2, {11: 170}, "a magnet pulling coins", 3, {"money"}),
    "cut_coin": (_coin, 2, {8: 165}, "a coin cut into quarters", 3, {"money"}),
    "moth_wallet": (_wallet, 2, {11: 150}, "an empty wallet and a moth", 2, {"money", "playful"}),
    "footprint_glass": (_search, 2, {11: 150}, "a magnifying glass over footprints", 2, {"story"}),
    "long_nose": (_nose, 4, {11: 150}, "a nose that grows, then ties itself in a knot", 3, {"playful", "story"}),
    "smile_on_a_stick": (_mask, 3, {8: 150}, "a smiling mask on a stick, lowered, dropped", 3, {"theatre"}),
    "slice_puppet": (_puppet, 3, {11: 170}, "a puppet, then the strings cut", 3, {"theatre"}),
    "slice_barbell": (_barbell, 3, {11: 160}, "a barbell too heavy for a slice", 3, {"sport", "playful"}),
    "big_head": (_ego, 3, {11: 160}, "a head swelling like a balloon until it pops", 4, {"playful"}),
    "office_megaphone": (_megaphone, 2, {11: 170}, "a megaphone", 4, {"party"}),
    "sorry_flowers": (_bouquet, 2, {8: 155}, "a bunch of flowers opening", 2, {"love"}),
    "happy_mug": (_mug, 2, {8: 160}, "a pleased cup of coffee", 2, {"office", "food"}),
    "slice_mirror": (_mirror, 2, {11: 140}, "a slice looking in a tall mirror", 2, {"playful"}),
    "ticked_board": (_checklist, 2, {8: 155}, "a clipboard, then every box ticked", 2, {"office"}),
    "parting_cloud": (_cloud, 2, {11: 150}, "the sun breaking through a cloud", 2, {"nature", "calm"}),
    "wrong_piece": (_jigsaw, 2, {11: 150}, "a jigsaw piece that does not fit", 2, {"playful"}),
    "narrow_eyes": (_envy, 2, {11: 190}, "two narrowed eyes looking sideways", 3, {"playful"}),
    "office_blinds": (_blinds, 2, {11: 160}, "window blinds, open and shut", 2, {"office"}),
    "coin_scales": (_scales, 2, {8: 155}, "a pair of scales, coins against a slice", 2, {"money", "story"}),
    "falling_card_house": (_cards, 2, {8: 160}, "a house of cards, then falling", 3, {"playful"}),
    "slice_curtain": (_curtain, 2, {11: 150}, "a stage curtain, a tiny star behind it", 3, {"theatre"}),
    "false_moustache": (_moustache, 2, {8: 160}, "a slice in joke glasses and a moustache", 3, {"playful"}),
    "paddling_swan": (_swan, 2, {11: 170}, "a calm swan with frantic feet", 3, {"animal", "playful"}),
    "slipped_crown": (_crown, 2, {8: 160}, "a crown that is far too big", 3, {"playful"}),
    "slice_lamp": (_lamp, 2, {11: 140}, "a desk lamp turned on a slice", 3, {"office"}),
    "slice_truce": (_truce, 2, {11: 180}, "a slice waving a white flag", 3, {"playful"}),
    "falling_chart": (_chart, 2, {11: 150}, "a chart going up, then through the floor", 3, {"office"}),
    "empty_till": (_till, 2, {8: 160}, "a cash register, its drawer flying out empty", 3, {"money"}),
    "invoice_plane": (_flyaway, 2, {11: 170}, "an invoice folded into a paper plane", 3, {"office", "playful"}),
    "shaken_piggy": (_piggy, 2, {11: 190}, "a piggy bank turned over and shaken", 3, {"money", "animal"}),
    "leaky_bag": (_leak, 2, {11: 170}, "a money bag with a hole in it", 3, {"money"}),
    "dizzy_pie": (_dizzy_pie, 2, {6: 150}, "a pie chart with coils for eyes", 4, {"playful"}),
    "running_coin": (_coinrun, 2, {11: 190}, "a coin with legs, running", 4, {"money", "playful"}),
    "paper_shredder": (_shredder, 2, {11: 170}, "a shredder eating a sheet of paper", 3, {"office"}),
    "dripping_tap": (_tap, 2, {11: 160}, "a tap watering a glass down", 2, {"water"}),
    "drop_gem": (_gem, 2, {8: 165}, "a drop that turns into a cut diamond", 3, {"glitter"}),
    "endless_roll": (_roll, 2, {11: 160}, "an adding machine and an endless till roll", 3, {"office", "money"}),
    "disco_lift": (_lift, 2, {11: 120}, "lift doors opening on a mirror ball", 4, {"office", "party"}),
    "pie_ball": (_ball, 2, {8: 180}, "a mirror ball made of a pie chart", 5, {"party", "disco"}),
    "dancing_adder": (_adder, 2, {8: 175}, "a dancing calculator", 4, {"office", "party"}),
    "slice_copier": (_copier, 2, {11: 180}, "a photocopier turning out dancing slices", 4, {"office", "party"}),
    "slice_chair": (_chair, 2, {8: 190}, "a slice spinning on an office chair", 4, {"office", "party"}),
    "pie_meets_slice": (_settle, 2, {11: 150}, "a pie and its missing slice, face to face", 3, {"story"}),
    "signed_paper": (_contract, 2, {11: 140}, "a contract, then signed and sealed", 2, {"office"}),
    "filling_pie": (_filling, 3, {6: 150}, "a pie filling up a tenth at a time", 4, {"office", "countdown"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the number: seven-segment digits, and the seven ways it is drawn --------------------------------------------------------------------

def _digit(d: str, x: float, y: float, h: float) -> list:
    """A calculator's 0 or 1, h high, its middle at x, y."""
    w = h * 0.27
    return [_rect(w, h / 2, x, y)] if d == "0" else [[[x - w * 0.6, y + h * 0.36], [x, y + h / 2], [x, y - h / 2]]]


def _percent(x: float, y: float, h: float, n: int = 6) -> list:
    """A percent sign: the bar, then its two rings."""
    r = h * 0.17
    return [[[x - h * 0.27, y - h / 2], [x + h * 0.27, y + h / 2]], _ring(x - h * 0.22, y + h * 0.3, r, n), _ring(x + h * 0.22, y - h * 0.3, r, n)]


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _parts(parts: list, colors: tuple, size: float, x: float = 0, y: float = 0) -> list[list[int]]:
    return icons.render(parts, colors, size, x, y)


def the_number(k: int, c: tuple) -> tuple[list[list[int]], dict, str]:
    """The number, another way each time: (points, motion, how). c: the section's palette, its third colour the tenth's."""
    if k == 0:          # on the calculator
        keys = [_rect(26, 15, x, -190) for x in (-210, -105, 0, 105, 210)]
        return _lines([_rect(320, 120, 0, 60)], c[0]) + _lines(keys, c[1]) + _lines([*_digit("1", -190, 60, 170), *_digit("0", -60, 60, 170), *_percent(140, 60, 170)], c[2]), {11: 115}, "on a calculator"
    if k == 1:          # the rings of the sign are coins
        big = _percent(0, 0, 560, 12)
        return _lines(big[:1], c[0]) + _lines(big[1:], c[2]) + _lines([*_digit("1", -148, 168, 90), *_digit("0", -98, 168, 90)], c[1]) + _lines([[[123, -130], [123, -206]], _arc(123, -168, 60, 60, 40, 320, 7)], c[2]), {11: 130}, "a huge percent sign, its rings two coins"
    if k == 2:          # the nought is the pie
        pie = [[[0, 0], *_arc(0, 0, 105, 105, 63, 387, 14), [0, 0]]]
        return _lines(_digit("1", -190, 0, 260), c[0]) + _lines(pie, c[0]) + _lines([_wedge(26, 26, 105, 45)], c[2]) + _lines(_percent(230, 0, 220), c[1]) + _lines([[[-320, -200], [320, -200]]], c[1]), {11: 125}, "the nought is the pie"
    if k == 3:          # the bottom line of an invoice, underlined twice
        torn = [[-330 + 60 * i, -250 + (24 if i % 2 else 0)] for i in range(12)]
        return _lines([[[-330, -250], [-330, 250], [330, 250], [330, -226]], torn], c[0]) + _lines([[[-270, 180], [120, 180]], [[-270, 130], [40, 130]]], c[1]) + _lines([*_digit("1", -130, -10, 180), *_digit("0", 0, -10, 180), *_percent(190, -10, 180)], c[2]) + _lines([[[-200, -140], [290, -140]], [[-200, -168], [290, -168]]], c[1]), {11: 115}, "the bottom line of an invoice"
    if k == 4:          # the peak: every colour, the nought a mirror ball
        ball = [_ring(-30, 0, 120, 14), _arc(-30, 0, 48, 120, 90, 450, 10), [[-150, 0], [90, 0]], [[-30, 120], [-30, 330]]]
        rays = [_ray(-30, 0, d, 215, 330) for d in (52, 68, 112, 128, 236, 262, 278, 304)]
        return _lines(_digit("1", -230, 0, 300), "red") + _lines(ball, "white") + _lines(_percent(220, 0, 240), "yellow") + _lines(rays[:2], "green") + _lines(rays[2:4], "purple") + _lines(rays[4:], "cyan"), {11: 125}, "in every colour, the nought a mirror ball"
    if k == 5:          # the peak again: in neon, bulbs and an arrow
        bulbs = [[[x - 10, y], [x + 10, y]] for y in (230, -230) for x in (-240, -120, 0, 120, 240)]
        arrow = [[-330, 170], [-330, -170], [220, -170], [220, -240], [335, 0], [220, 240], [220, 170], [-330, 170]]
        return _lines([arrow], "purple") + _lines(bulbs[:5], "red") + _lines(bulbs[5:], "green") + _lines([*_digit("1", -220, 0, 210), *_digit("0", -90, 0, 210)], "yellow") + _lines(_percent(90, 0, 210), "cyan"), {11: 135}, "a neon arrow, all its bulbs lit"
    paid = [*_digit("1", -230, 0, 230), *_digit("0", -110, 0, 230), *_digit("0", 50, 0, 230), *_percent(230, 0, 230, 7)]      # the last: another nought has turned up
    return _lines(paid[:2], c[2]) + _lines(paid[2:3], c[1]) + _lines(paid[3:], c[2]) + _lines([[[-320, -190], [320, -190]], [[-320, 190], [320, 190]]], c[0]) + _lines([[[x, y], [x * 1.1, y * 1.3]] for x in (-240, 0, 240) for y in (225, -225)], c[0]), {11: 115}, "with another nought"


# --- the lists: the projector plays the drum part itself -------------------------------------------------------------------------------

PULSE = (0, .5, 1, 1.75, 2.5, 3, 3.5)         # kick, hat, kick, the pushed snare, hat, snare, hat: the beats of every bar where a step may begin
SNARES = (1.75, 3)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, beat: float, beats: float) -> list[Scene]:
    """The drum part from `beat` of a bar on: `kick(i)` on kicks and hats, `snare(i)` on the two snares."""
    hits = sorted({round((b + 4 * j) - beat, 3) for b in PULSE for j in (0, 1) if -0.05 < b + 4 * j - beat < beats - 0.2})
    if hits[0] > 0.05:
        hits = [0, *hits]
    specs = [snare(i) if any(abs((h + beat) % 4 - c) < 0.05 for c in SNARES) else kick(i) for i, h in enumerate(hits)]
    return struck((0, *hits[1:]), specs, beats)


COINS, PILE, COIN_RING, DUMBBELL, PERF, KEYS, STEPS, TILE = 5, 7, 35, 4, 11, 46, 15, 32     # more of the projector's own: rows and rings of coins, a perforation...


def slices(a, b, k):
    """Three slices of light, spinning, thrown open on the snare."""
    return (lambda i: m.spec((m.TREFOIL, m.WEDGES, m.FAN5)[(i + k) % 3], color=a, rotate=(236, 168)[i % 2], hmove=(0, 224)[i % 2], zoom=190)), lambda i: m.spec(m.TREFOIL, color=b, rotate=248, zoom=205)


def coin_toss(a, b, k):
    """Coins turning over in the air."""
    return (lambda i: m.spec((m.RING, COINS, m.FOUR_RINGS)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], vflip=(215, 190)[i % 2], vmove=(236, 0)[i % 2], hmove=(0, 230)[i % 2])), lambda i: m.spec(COIN_RING, "arcs", color=b, rotate=246)


def venetian(a, b, k):
    """The blinds, snapped open and shut."""
    return (lambda i: m.spec((m.BARS, m.RAILS, m.BARS)[(i + k) % 3], color=a, rotate=(0, 64, 32)[i % 3], vmove=(244, 236)[i % 2], size=(0, 40)[i % 2])), lambda i: m.spec(m.SIDES, color=b, rotate=240, zoom=205)


def strip_lights(a, b, k):
    """The strip lights stuttering on along the corridor."""
    return (lambda i: m.spec((m.LINE, PERF, m.DASH)[(i + k) % 3], color=(a, b)[i % 4 == 3], vmove=(248, 232)[i % 2], rotate=(64, 56, 8)[i % 3])), lambda i: m.spec(m.STAR8, color=b, rotate=247)


def photocopy(a, b, k):
    """A bar of light passing under the glass, there and back."""
    return (lambda i: m.spec((m.VLINE, m.BOX, m.VLINE)[(i + k) % 3], color=(b, a)[i % 2], hmove=(248, 0)[i % 2], rotate=(64, 212)[i % 2], zoom=(0, 200)[i % 2])), lambda i: m.spec(m.BOX, color=a, rotate=242, zoom=205)


def spreadsheet(a, b, k):
    """Rows, columns, a cell."""
    return (lambda i: m.spec((m.RAILS, m.CROSS, TILE)[(i + k) % 3], color=a, rotate=(64, 32, 226)[i % 3], vmove=(240, 0)[i % 2], hmove=(0, 240)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=246, zoom=195)


def lift_doors(a, b, k):
    """Doors of light sliding apart."""
    return (lambda i: m.spec((m.VLINE, m.SIDES, m.BOX)[(i + k) % 3], color=(a, b)[i % 2], size=(150, 60, 0)[i % 3], hmove=(238, 222)[i % 2], rotate=(64, 0)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=240, zoom=205)


def swivel(a, b, k):
    """An office chair, going round and round."""
    return (lambda i: m.spec((m.Y3, m.FAN5, m.BLADES)[(i + k) % 3], color=(a, b)[i % 3 == 1], rotate=(250, 172)[i % 2], vmove=(0, 218)[i % 2], zoom=(0, 190)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=246, zoom=200)


def tannoy(a, b, k):
    """Somebody on the tannoy: arches and waves coming out of a corner."""
    return (lambda i: m.spec((m.ARCHES, m.SINE, m.WAVY_RING)[(i + k) % 3], "arcs", color=a, rotate=(232, 150)[i % 2], vmove=(242, 0)[i % 2], size=(90, 0)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246)


def plane_fold(a, b, k):
    """Paper folded, folded again, thrown."""
    return (lambda i: m.spec((m.VEE, m.TRIANGLE, m.DIAG)[(i + k) % 3], color=(a, b)[i % 2], hmove=(246, 236)[i % 2], rotate=(20, 230, 44)[i % 3])), lambda i: m.spec(m.HOURGLASS, color=b, rotate=248)


def ledger(a, b, k):
    """The figures climbing the stairs."""
    return (lambda i: m.spec((m.STAIRS, STEPS, m.ZIGZAG)[(i + k) % 3], color=(a, b)[i % 4 == 2], hmove=(244, 230)[i % 2], vmove=(230, 0)[i % 2], rotate=(64, 0)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=250, zoom=200)


def vertigo(a, b, k):
    """The room going round, and the floor with it."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(247, 172)[i % 2], zoom=(200, 0)[i % 2], hmove=(0, 220)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=250)


def mirrorball(a, b, k):
    """Spots of light going round a room."""
    return (lambda i: m.spec(*((m.DASH_RING, "arcs"), (m.STAR12, "lines"), (COIN_RING, "arcs"))[(i + k) % 3], color=(a, b)[i % 2], rotate=(249, 236)[i % 2], hmove=(0, 226)[i % 2], zoom=(205, 0)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=249, zoom=205)


LISTS = {f.__name__: f for f in (slices, coin_toss, venetian, strip_lights, photocopy, spreadsheet, lift_doors, swivel, tannoy, plane_fold, ledger, vertigo, mirrorball)}
W, R, T, GR, Y = m.WHITE, m.RED, m.CYAN, m.GREEN, m.GOLD                                     # the same five colours in the lists


# --- the ten beams, for the air: nine alike and one that is not -------------------------------------------------------------------------

def ten_beams(kind: str, which: tuple = (), rest: str = "cyan", tenth: str = "yellow", missing: tuple = ()) -> list[list[int]]:
    """Ten beams, 36 degrees or a tenth of the wall apart: a fan off the floor or the ceiling, a row of posts, the spokes of a wheel, a fence
    from the side. `which` are the tenth's colour, `missing` are not there."""
    out = []
    for i in range(10):
        if i in missing:
            continue
        if kind in ("floor", "ceiling"):
            s = 1 if kind == "floor" else -1
            a = math.radians(27 + 14 * i)
            r = min(330 / max(abs(math.cos(a)), 1e-6), 650 / math.sin(a))
            line = ((0, -325 * s), (r * math.cos(a), s * (-325 + r * math.sin(a))))
        elif kind == "posts":
            line = ((-324 + 72 * i, -325), (-324 + 72 * i, 325))
        elif kind == "spokes":
            line = tuple(tuple(p) for p in _ray(0, 0, 36 * i + 9, 30, 330))
        else:
            line = ((-330, 0), (330, -324 + 72 * i))
        out += m.segs([line], tenth if i in which else rest)
    return out


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _framed(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "shelves":
        return points + m.sheets((-332, 332), color)
    if frame == "posts":
        return points + m.posts((-334, 334), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 280, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


def _dressed(name: str, k: int, size: float) -> list[list[int]]:
    """A picture for the peak: every stroke takes the next of the other five colours, and the tenth stays yellow even here."""
    others, out = [c for c in SIX if c != "yellow"], []
    for i, part in enumerate(icons.ICONS[name].draw(k)):
        out += icons.render([part], (others[i % 5], others[i % 5], "yellow"), size)
    return out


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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.8):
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
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 118)
            low = m.lettering(said, "Futural", "white", 130, -215, max(12, self.room(bar(n, beat)) - len(top)))
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            size *= 0.86 if frame in ("rays", "shelves") else 1
            points = _dressed(name, k, size) if self.rainbow else icons.icon(name, k, colors, size)
            self.pic(n, beat, what, _framed(points, frame, colors[1]), dict(motion_ or icons.ICONS[name].motion), line, f"icon:{name}")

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
        scenes = groove(*LISTS[name](a, b, k), beat, beats)
        if self.rainbow:
            scenes = [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: int):
        """One of the projector's own animations."""
        from ..library import get
        look, beat, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        self.pic(n, beat, what, cue.points, motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}, line, f"haze:{name}")

    def ten(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None):
        """The ten beams."""
        self.pic(n, beat, f"Haze: ten beams: {what}", points, motion_, line, "haze:ten_beams")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict, line: int | None = None):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, line, f"logo:{name}", least=0.85)

    def number(self, n: float, k: int, colors: tuple, line: int | None = None, beat: float = NUMBER):
        """The number as it is sung, drawn another way."""
        points, motion_, how = the_number(k, colors)
        self.pic(n, beat, f"THE NUMBER, {how}", points, motion_, line, f"number:{k}", "10%")

    def rise(self, n: float, beat: float, beats: float, lit, what: str, start: float = 0.2):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, start, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, dark: float = BLACKOUT, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drums' first two beats."""
        scenes = struck((0, .5, 1, 1.4, 1.75)[:len(specs)], specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(dark, cue.seconds + m.SEND_GAP + 0.06), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _after_hours(s: Score) -> None:
    """Bars 0-3: the office empties; the pie on the desk loses a tenth."""
    s.dark(-1.5, "dark")
    s.icon(0, 0, "night_office", 0, TEAL, "An office block, half its lights on", None, 300, {11: 120})
    s.icon(0, 2, "night_office", 1, TEAL, "One light left, on the top floor", None, 300, {11: 120})
    s.icon(1, 0, "tenth_pie", 0, TEAL, "A pie chart on a desk, a tenth of it marked", None, 290, {6: 140})
    s.icon(1, 2, "tenth_pie", 1, TEAL, "The tenth slides out", None, 300, {11: 165})
    s.icon(2, 0, "pie_slice", 0, TEAL, "The slice stands up: hello", None, 300, {8: 160})
    s.icon(2, 2, "pie_slice", 5, TEAL, "And leaves, on tiptoe", None, 300, {11: 185})
    s.rise(3, 0.3, 2.2, lambda i: m.spec((m.VLINE, m.TREFOIL, m.STAR12)[min(2, i // 2)], color=(T, Y, W)[i % 3], rotate=(64, 212, 236)[min(2, i // 2)], zoom=205, hmove=(222, 0)[i % 2]), "RISER: the bass is on the stairs")


def _refrain_teal(s: Score) -> None:
    """Bars 4-11: teal. Everything takes; the number twice; a search."""
    s.drop(4, [m.spec(m.TREFOIL, color=T, rotate=240), m.spec(m.STAR12, color=W, rotate=226, zoom=200), m.spec(m.WEDGES, color=T, rotate=244), m.spec(m.RING, "arcs", color=Y, vflip=210), m.spec(m.STAR8, color=W, rotate=248)],
           "DROP: the bass; the pie flies apart")
    s.icon(4, 2.5, "prize_claw", 1, TEAL, "A claw comes down and goes up with the slice", 0, 300, {8: 175})
    s.beams(5, 0.5, "coin_toss", T, W, 2.5)
    s.number(5, 0, TEAL, 1)
    s.beams(6, 1.0, "venetian", T, W, 2)
    s.icon(6, 2.9, "coin_magnet", 1, TEAL, "A magnet, coins flying to it", 2, 290, {8: 180})
    s.beams(7, 0.9, "strip_lights", T, W, 2)
    s.icon(7, 3.1, "footprint_glass", 0, TEAL, "A magnifying glass over a trail of footprints", 3, 290, {11: 175}, "posts")
    s.ten(8, 1.0, "nine, and a gap swinging over the room", ten_beams("floor", missing=(7,)), {8: 185})
    s.icon(8, 2.9, "cut_coin", 1, TEAL, "A coin in quarters, one of them leaving", 4, 290, {6: 185}, "posts")
    s.beams(9, 0.9, "spreadsheet", T, W, 2)
    s.number(9, 1, TEAL, 5)
    s.beams(10, 1.0, "slices", T, Y, 2)
    s.icon(10, 2.9, "moth_wallet", 1, TEAL, "A wallet, and the moth that lived in it", 6, 290, {8: 178})
    s.rise(11, 0.9, 1.5, lambda i: m.spec((m.RAILS, m.BOX, m.STAR8)[min(2, i)], color=(T, W, Y)[i % 3], rotate=(64, 224, 244)[min(2, i)], zoom=210), "RISER: up to the edge of the gap")


def _chorus_hot(s: Score) -> None:
    """Bars 12-19: white, red and the tenth. A picture for every accusation, and what it turns into."""
    s.drop(12, [m.spec(m.X, color=R, rotate=236), m.spec(m.SAW_RING, "arcs", color=W, rotate=226), m.spec(m.SHARDS, color=R, rotate=244, zoom=200), m.spec(m.STAR8, color=W, rotate=214, zoom=205)], "DROP: the music stops dead and the voice comes in")
    s.icon(12, 2.1, "long_nose", 1, HOT, "A face, and its nose is growing", 7, 300, {8: 176}, "shelves")
    s.icon(13, 0.6, "smile_on_a_stick", 0, HOT, "A smiling mask on a stick", 8, 280, {8: 165}, "corners")
    s.icon(13, 2.6, "smile_on_a_stick", 1, HOT, "And who was behind it", 8, 295, {8: 172})
    s.icon(14, 0.6, "slice_puppet", 0, HOT, "The slice on strings", 9, 300, {11: 190})
    s.icon(14, 2.5, "slice_puppet", 1, HOT, "Dance, puppet", 9, 300, {8: 170}, "posts")
    s.icon(15, 0.6, "slice_barbell", 0, HOT, "A barbell that will not move", 10, 295, {11: 170})
    s.icon(15, 2.2, "slice_barbell", 1, HOT, "Up, knees shaking", 10, 300, {8: 180})
    s.beams(16, 0.1, "tannoy", R, W, 2, 0, "The bass comes back in: arches off the floor")
    s.icon(16, 2.1, "big_head", 1, HOT, "A head swelling like a balloon, a pin on its way", 11, 300, {8: 184}, "corners")
    s.beams(17, 0.1, "plane_fold", R, W, 2)
    s.icon(17, 2.1, "office_megaphone", 1, HOT, "A megaphone", 12, 300, {8: 184}, "shelves")
    s.beams(18, 0.1, "swivel", W, R, 2)
    s.icon(18, 2.1, "sorry_flowers", 1, HOT, "A bunch of flowers, no hard feelings", 13, 295, {8: 186})
    s.icon(19, 0.4, "long_nose", 2, HOT, "The nose again, long enough for a bird", 14, 315, {8: 178})


def _verse_white(s: Score) -> None:
    """Bars 20-27: a dry verse in white. The slice has a very good morning."""
    s.drop(20, [m.spec(m.STAR8, color=W, rotate=236), m.spec(m.SUN, "arcs", color=Y, rotate=228, zoom=200), m.spec(m.BARS, color=W, vmove=240), m.spec(m.STAR12, color=T, rotate=246), m.spec(m.X, color=W, rotate=246)], "DROP: only the drums and the bass", 0.72)
    s.icon(20, 2.1, "happy_mug", 0, WHITE, "The first coffee, pleased with itself", 15, 285, {8: 182}, "posts")
    s.icon(21, 0.3, "slice_mirror", 0, WHITE, "The slice looks in the mirror", 16, 300, {11: 160})
    s.icon(21, 2.3, "slice_mirror", 1, WHITE, "The mirror likes it too", 16, 300, {8: 172})
    s.beams(22, 0.2, "ledger", T, W, 2)
    s.icon(22, 2.1, "ticked_board", 1, WHITE, "A list, every box ticked", 17, 290, {8: 185}, "corners")
    s.icon(23, 0.5, "parting_cloud", 0, WHITE, "A cloud", 18, 290, {11: 170})
    s.icon(23, 2.1, "parting_cloud", 1, WHITE, "The light breaks through it", 18, 305, {8: 172})
    s.ten(24, 0.1, "off the ceiling, the tenth out on its own", ten_beams("ceiling", (8,), "white"), {8: 180})
    s.icon(24, 2.1, "wrong_piece", 1, WHITE, "The last piece of the jigsaw does not fit", 19, 300, {6: 170})
    s.icon(25, 0.6, "narrow_eyes", 0, GREEN, "Two green eyes look one way", 20, 315, {11: 185})
    s.icon(25, 2.4, "narrow_eyes", 1, GREEN, "And the other", 20, 325, {11: 205}, "shelves")
    s.beams(26, 0.3, "venetian", W, T, 2, 1)
    s.icon(26, 2.2, "office_blinds", 1, WHITE, "The blinds go down", 21, 290, {8: 178})
    s.icon(27, 0.4, "coin_scales", 0, WHITE, "A pair of scales, tipping", 22, 295, {11: 165})
    s.icon(27, 2.2, "coin_scales", 1, WHITE, "Level", 22, 300, {8: 182})


def _chorus_house_of_cards(s: Score) -> None:
    """Bars 28-35: the same eight lines with the bass out, and eight other pictures: the act wears thin."""
    s.icon(28, 0.2, "falling_card_house", 0, HOT, "A house of cards", 23, 305, {8: 165})
    s.icon(28, 2.1, "falling_card_house", 1, HOT, "Coming down", 23, 310, {6: 180})
    s.icon(29, 0.4, "slice_curtain", 0, HOT, "A stage curtain", 24, 305, {11: 170})
    s.icon(29, 2.3, "slice_curtain", 1, HOT, "And there is only the slice", 24, 305, {8: 172})
    s.beams(30, 0.3, "photocopy", R, W, 2, 1)
    s.icon(30, 2.9, "false_moustache", 1, HOT, "The slice behind glasses and a moustache", 25, 285, {8: 170}, "corners", word=True)
    s.icon(31, 0.7, "paddling_swan", 0, HOT, "A swan, perfectly calm", 26, 310, {11: 180})
    s.icon(31, 2.6, "paddling_swan", 1, HOT, "Its feet going like mad", 26, 325, {8: 178})
    s.icon(32, 0.7, "slipped_crown", 0, HOT, "A crown", 27, 290, {8: 170}, "posts")
    s.icon(32, 2.4, "slipped_crown", 1, HOT, "A crown far too big for it", 27, 300, {8: 186})
    s.beams(33, 0.3, "lift_doors", W, R, 2)
    s.icon(33, 2.4, "slice_lamp", 1, HOT, "A desk lamp turned full on the slice", 28, 300, {11: 175}, word=True)
    s.icon(34, 0.5, "slice_truce", 0, HOT, "A white flag", 29, 300, {11: 190})
    s.icon(34, 2.2, "slice_truce", 1, HOT, "Waved the other way", 29, 310, {8: 176})
    s.icon(35, 0.3, "falling_chart", 1, HOT, "The chart goes through the floor", 30, 310, {8: 172})


def _refrain_green(s: Score) -> None:
    """Bars 36-43: green. The money again, faster; the number twice; the poster."""
    s.drop(36, [m.spec(m.RING, "arcs", color=GR, vflip=214, size=20), m.spec(m.STAR12, color=W, rotate=240), m.spec(m.TREFOIL, color=GR, rotate=248), m.spec(COIN_RING, "arcs", color=Y, rotate=244), m.spec(m.SUN, "arcs", color=GR, rotate=246, zoom=205)],
           "DROP: the bass again, in green")
    s.icon(36, 2.5, "empty_till", 1, GREEN, "The drawer of the till flies out, empty", 31, 290, {8: 186}, "posts")
    s.beams(37, 0.5, "coin_toss", GR, Y, 2.5, 1)
    s.number(37, 2, GREEN, 32)
    s.beams(38, 1.0, "plane_fold", GR, W, 2, 1)
    s.icon(38, 2.9, "invoice_plane", 1, GREEN, "The invoice has made itself into a plane", 33, 310, {6: 185}, "corners")
    s.beams(39, 0.9, "strip_lights", GR, W, 2, 1)
    lost = m.lettering("LOST", "Futural", "white", 120, 190, 50, 190) + _lines([_rect(230, 300)], "green") + icons.render(_slice(0), GREEN, 150, 0, -70)
    s.pic(39, 3.1, "A poster: LOST, and a drawing of the slice", lost, {11: 130}, 34, "icon:poster", "LOST")
    s.ten(40, 1.0, "a wheel with a spoke missing", ten_beams("spokes", rest="green", missing=(1,)), {6: 182})
    s.icon(40, 2.9, "shaken_piggy", 1, GREEN, "A piggy bank, upside down, shaken", 35, 300, {6: 178})
    s.beams(41, 0.9, "ledger", GR, Y, 2, 1)
    s.number(41, 3, GREEN, 36)
    s.beams(42, 1.0, "slices", GR, W, 2, 2)
    s.icon(42, 2.9, "leaky_bag", 1, GREEN, "A bag with a hole in it", 37, 290, {8: 182})
    s.logo(43, 0.9, "knot_hexagon", ("green", "white"), {8: 185})


def _bridge(s: Score) -> None:
    """Bars 43:2-51: the voice held over a bare kick. The pie loses its mind; then, line by line, where the money went."""
    s.icon(43, 2.9, "dizzy_pie", 0, GREEN, "The pie, coils for eyes", 38, 300, {6: 160})
    s.beams(44, 0.9, "vertigo", GR, W, 2)
    s.icon(44, 2.9, "dizzy_pie", 1, GREEN, "Round and round", 38, 315, {6: 172})
    s.builtin(45)
    s.icon(46, 2.4, "running_coin", 0, GREEN, "A coin on the run", 40, 300, {8: 180})
    s.icon(47, 0.3, "paper_shredder", 1, GREEN, "A shredder, eating the evidence", 41, 290, {8: 174})
    s.icon(47, 2.9, "dripping_tap", 0, GREEN, "A tap, dripping into a glass", 42, 290, {11: 170})
    s.icon(48, 0.8, "dripping_tap", 1, GREEN, "Over the top", 42, 300, {8: 174})
    s.icon(48, 2.9, "drop_gem", 1, GREEN, "One drop, cut like a diamond", 43, 290, {8: 175}, "corners", word=True)
    s.beams(49, 0.8, "photocopy", GR, W, 2, 2)
    s.icon(49, 2.9, "endless_roll", 0, GREEN, "An adding machine adds it up", 44, 290, {11: 165})
    s.icon(50, 0.8, "endless_roll", 1, GREEN, "And up, out of the door", 44, 310, {8: 176})
    s.icon(50, 2.8, "disco_lift", 0, GREEN, "The lift. Going up", None, 300, {11: 130})
    s.rise(51, 0.8, 1.5, lambda i: m.spec((m.VLINE, m.SIDES, m.STAR12)[min(2, i)], color=(GR, W, Y)[i % 3], size=(60, 30, 0)[min(2, i)], rotate=(64, 64, 236)[min(2, i)], vmove=240), "RISER: floor eight, nine, ten")


def _disco(s: Score) -> None:
    """Bars 52-59: the peak and the only rainbow. The doors open: the whole office is dancing, and there is the slice."""
    s.rainbow = True
    c = m.RAINBOW
    s.drop(52, [m.spec(m.STAR12, color=c[0], rotate=246), m.spec(m.PETALS, "arcs", color=c[1], rotate=234), m.spec(m.TREFOIL, color=c[2], rotate=248, zoom=205), m.spec(m.SUN, "arcs", color=c[3], rotate=248), m.spec(m.STAR8, color=c[5], rotate=250)],
           "DROP: the doors open: every colour at once")
    s.icon(52, 2.5, "pie_ball", 0, SIX, "A mirror ball, made of the pie", 45, 290, {8: 200}, "corners")
    s.beams(53, 0.5, "mirrorball", W, W, 2.5)
    s.number(53, 4, TEAL, 46)
    s.beams(54, 1.0, "swivel", W, W, 2, 2)
    s.icon(54, 2.9, "dancing_adder", 0, SIX, "The calculator can dance", 47, 310, {8: 204})
    s.beams(55, 0.9, "slices", W, W, 2, 1)
    s.icon(55, 3.1, "slice_chair", 1, SIX, "Found: the slice, spinning on an office chair", 48, 300, {8: 205}, "corners")
    s.ten(56, 1.0, "every colour, all ten", [p for i, c in enumerate((*SIX, *SIX[:4])) for p in ten_beams("spokes", rest=c, missing=tuple(j for j in range(10) if j != i))], {6: 185})
    s.logo(56, 2.9, "knot_rainbow", SIX[:2], {8: 200}, 49)
    s.beams(57, 0.9, "coin_toss", W, W, 2, 2)
    s.number(57, 5, TEAL, 50)
    s.beams(58, 1.0, "vertigo", W, W, 2, 1)
    s.icon(58, 2.9, "slice_copier", 1, SIX, "The photocopier is turning out dancers", 51, 310, {8: 196})
    s.beams(59, 0.8, "mirrorball", W, W, 1.2, 2, "The ball at full tilt, until the plug is pulled")
    s.rainbow = False


def _chorus_undone(s: Score) -> None:
    """Bars 60-67: the chorus with the bass under it at last. Every picture from the first one comes undone; then a contract."""
    s.drop(60, [m.spec(m.STAR12, color=W, rotate=248), m.spec(m.SAW_RING, "arcs", color=R, rotate=240), m.spec(m.TREFOIL, color=Y, rotate=246), m.spec(m.X, color=R, rotate=248), m.spec(m.STAR8, color=W, rotate=250)], "DROP: out of the longest silence", 1.05)
    s.icon(60, 2.1, "long_nose", 3, HOT, "The nose has tied itself in a knot", 52, 305, {8: 184}, "shelves")
    s.beams(61, 0.1, "tannoy", R, W, 2, 1)
    s.icon(61, 2.1, "smile_on_a_stick", 2, HOT, "The mask on the floor, the slice walking off", 53, 305, {8: 182})
    s.beams(62, 0.1, "strip_lights", W, R, 2, 2)
    s.icon(62, 2.1, "slice_puppet", 2, HOT, "The strings are cut", 54, 305, {8: 190}, "corners")
    s.beams(63, 0.1, "swivel", R, W, 2, 1)
    s.icon(63, 2.1, "slice_barbell", 2, HOT, "The barbell, let go", 55, 305, {8: 186})
    s.icon(64, 0.5, "big_head", 2, HOT, "Bang", 56, 320, {6: 195})
    s.logo(64, 2.4, "knot_viewfinder", ("white", "red"), {8: 180})
    s.icon(65, 0.6, "office_megaphone", 1, HOT, "The megaphone, louder", 57, 300, {11: 205}, "rays", word=True)
    s.haze(65, 2.6, "scissor_planes", ("red", "white"), "Haze: two blades of light", 57)
    s.icon(66, 0.5, "pie_meets_slice", 0, HOT, "The pie and the slice, not speaking", 58, 305, {8: 168})
    s.icon(66, 2.4, "signed_paper", 0, HOT, "A contract", 58, 290, {8: 165})
    s.icon(67, 0.4, "signed_paper", 1, HOT, "Signed", 59, 290, {8: 180}, "corners")
    s.logo(67, 2.4, "knot_diamond", ("white", "yellow"), {8: 170})


def _ten_beams(s: Score) -> None:
    """Bars 68-75, haze: ten beams and no pictures. The tenth is away, comes past, joins in. Then one beam on the kick."""
    nine = ten_beams("floor", missing=(7,))
    s.ten(68, 0.3, "nine off the floor and a gap", nine, {8: 150})
    s.ten(68, 2.4, "the tenth by itself, right across the room", m.segs([((-335, -200), (335, 200))], "yellow"), {6: 160})
    s.haze(69, 0.4, "light_sheet_sweep", ("cyan",), "Haze: one sheet of light, floor to ceiling")
    s.ten(69, 2.4, "ten posts, the tenth among them", ten_beams("posts", (2,)), {11: 190})
    s.haze(70, 0.4, "searchlights", ("cyan", "yellow"), "Haze: two beams looking for each other")
    s.ten(70, 2.4, "a wheel, a tenth of a turn between the spokes", ten_beams("spokes", (1,)), {6: 165})
    s.beams(71, 0.5, "lift_doors", T, W, 3.5, 1, "Haze: the lift doors, all light")
    s.ten(72, 0.4, "nine off the ceiling and a gap", ten_beams("ceiling", missing=(3,)), {8: 160})
    s.haze(72, 2.4, "triangle_corridor", ("cyan", "yellow"), "Haze: a corridor of triangles")
    s.ten(73, 0.4, "thrown across from the side", ten_beams("side", (4,)), {8: 165})
    s.haze(73, 2.4, "double_helix", ("cyan", "yellow"), "Haze: two strands winding round each other")
    s.ten(74, 0.4, "all ten off the floor, the gap filled", ten_beams("floor", (7,)), {8: 175})
    s.ten(74, 2.4, "all ten, all the tenth's colour", ten_beams("spokes", tuple(range(10))), {6: 178})
    s.play(75, 0.4, G.fit([m.spec(m.VLINE, color=(Y, W)[i % 2], hmove=(238, 0)[i % 2]) if i % 2 == 0 else m.OFF for i in range(4)], 2), "Haze: one beam, on the lone kick", "list:lone_kick")


def _pay_day(s: Score) -> None:
    """Bars 76-83: drums, then the bass. The pie fills up, a tenth at a time; the two names; the slice comes home."""
    s.drop(76, [m.spec(m.STAR8, color=Y, rotate=246), m.spec(COIN_RING, "arcs", color=W, rotate=240), m.spec(m.TREFOIL, color=T, rotate=248), m.spec(m.RING, "arcs", color=Y, vflip=214), m.spec(m.STAR12, color=W, rotate=248)], "DROP: pay day")
    s.icon(76, 2.1, "filling_pie", 0, TEAL, "Four tenths", None, 300, {6: 165})
    s.builtin(77)
    s.ten(78, 2.4, "side by side, the tenth in its place", ten_beams("floor", (7,)), {8: 178})
    s.icon(79, 0.4, "filling_pie", 1, TEAL, "Seven tenths", None, 310, {6: 172})
    s.pic(79, 2.9, f"Credit: {MAKER}", m.lettering(MAKER, "Futural", "white", 150, 30, 84, 300) + _lines([[[-320, -90], [320, -90]], [[-320, -112], [320, -112]]], "cyan") + _lines(_percent(0, 200, 110), "yellow"), {11: 115}, None, "credit", MAKER)
    s.beams(81, 0, "mirrorball", T, Y, 2, 0, "The bass, one more time: spots of light")
    s.pic(81, 2.4, f"Credit: {GUEST}", m.lettering(GUEST, "Futural", "gold", 150, 30, 88, 300) + _lines([[[-320, -90], [320, -90]], [[-320, -112], [320, -112]]], "cyan") + _lines(_percent(0, 200, 110), "white"), {11: 115}, None, "credit", GUEST)
    s.number(82, 6, TEAL, None, 3.0)
    s.icon(83, 1.2, "tenth_pie", 3, TEAL, "The slice is home, and the pie is whole", None, 310, {6: 160})
    s.dark(bar(END) - 0.25, "dark on the last note")                  # the file ends on this bar line: be dark before it does


PARTS = (_after_hours, _refrain_teal, _chorus_hot, _verse_white, _chorus_house_of_cards, _refrain_green, _bridge, _disco, _chorus_undone, _ten_beams, _pay_day)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 9) -> str:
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
