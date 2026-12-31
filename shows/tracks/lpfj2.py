"""Lord Pretty Flacko Jodye 2 (LPFJ2), A$AP Rocky: a peacock's portrait, pasted and sprayed on a shop shutter in one night, until it is a coat of arms.

    .venv/bin/python -m shows.tracks.lpfj2             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.lpfj2 --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.lpfj2 --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.lpfj2 --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (126.960 s decoded, the row's own length)
  Tempo    Combs over the kick, the snare and the hats each fit 104.00 BPM. (They also answer at 78, 130 and 65: the kick is dotted, and those
           are 3, 5 and 2.5 to its bar of 4.) Hook 1 laid over hook 2, 24 bars later, matches sample for sample (r 0.97 at a lag of 0.0 ms).
  Bar one  0.241 s, so bar n starts at 0.241 + 2.30769 n. The one snare of each bar sits on beat 3 of it: 48 of them put bar 0 at 0.238-0.242 s
           with no drift, and the drums enter at bar 4 to within 3 ms. It is a half-time beat: it feels like 52.
  Drums    A two-bar pattern. Kicks and 808 on beats 0, .5, 1, 3.5 of an even bar, then 1, 2.75, 3.5 of an odd one; the snare on 2 of both, an open
           hat on 3 of both. That is KICKS, SNARES and HATS, and `groove` changes the lists on those hits.
  Holes    No drums in bars 0-3. The 808 drops out at beat 2.25 of bar 15 and at 1.25 of bar 37, and comes back on the bar lines 16 and 38. In
           bar 36 the 808 is chopped into five short stabs, on 0, .5, 1, 1.5 and 2: `STABS` plays those and the hat after.
  Voice    Its lines start in the last half beat before a bar line. The page's own timings agree with onsets measured on the voice (the loop taken
           away from the song) to about a tenth of a beat. In bars 24-27 and 48-51 there is a chant of two names: the voice jumps on beat 1 and
           on beat 3 of every one of those bars, eight times, and nowhere else. Both are laid out on those hits (CHANT).
           Not certain: where a word falls inside a rapped line (a quarter to half a beat).
  End      The last 808 stops at 121.16 s, beat 1.6 of bar 52. A tail, then nothing from 123 s to the end of the file.

  bars     what is heard                      what is seen
  0-3      two high notes, a semitone apart   HAZE. One violet beam, then two; the whole title, on torn scraps. Dark
  4-7      the drums, and a voice clearing    DROP, HAZE. The shutter: slats of light rattling up and down. RISER: the can is shaken
  8-15     verse 1                            DROP. PASTED, violet and white on torn paper: a chain with the A-Knot on it, a taped snapshot, two dice, a
                                              winged lion (built-in), a corridor, a cut-out question, a knob, a neighbour in curlers, a parcel, tape
  16-19    verse 1, after the hole            DROP. A rocking horse, a wax seal, a chick on a catwalk, a fizzing glass, a gem under a lens
  20-23    hook 1                             DROP. The title as a ransom note; the peacock takes a bow; a sprig in a head; nine out of ten
  24-27    the chant, eight hits              name, shield, name, crown, name, feathers, name, ribbon: THE ARMS go up, one stencil a bar
  28-37    verse 2                            SPRAYED, yellow and white, stencil corners and drips: a horse (built-in), open palms, a tent, a globe, braces, one
                                              peacock among pigeons, a shoe, a winning hand, a skittle down, five stabs, a snail, a coat too big
  38-43    verse 2, after the hole            DROP. A jewelled grin, a long low dog, a muddy print, a loudspeaker, a pager, a phone put to sleep, a helm
  44-47    hook 2                             DROP. The title on the shutter; the peacock and his mirror; the head in flower. RISER
  48-51    the chant                          PEAK, THE ONLY RAINBOW. The tail opens, three feathers, five, then all nine, a colour each
  52       the last 808, then silence         dark as it stops. Then the finished arms, signed A$AP ROCKY, in the quiet, and dark

THE LEAD is the peacock, a vain lord. He bows in hook 1, stands out in verse 2, finds a mirror in hook 2 and opens his tail at the peak.
THE MOTIF is the coat of arms: a shield, then a crown, then feathers, then a ribbon; at the very end all of it, with a name.
HOW THE TWO VERSES DIFFER: verse 1 is paper (every picture on a torn scrap), verse 2 is paint (stencil corners, and drips that run).
THE TITLE is drawn a new way each time: `the_title(k)`; and the two names of the chant are the title's own, in `the_name(k)`.
COLOUR: violet is night and paper, acid yellow is paint, white is light. Nothing else before PEAK or after CALM.
TYPE: Futural. A frame with letters only ever bends: turning, it would read backwards. No size pulse anywhere.
KEPT OFF THE WALL: the page's swearing, drugs, threats and designers' names become dice, a parcel, a skittle, a plain shoe.
WORDS: the page is optional and read at runtime; WORDS lets three plain words through by digest. Pictures and times are the same without it.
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
from ..lyrics import Slot

TITLE = "Lord Pretty Flacko Jodye 2 (LPFJ2)"
ARTIST = "A$AP Rocky"
AUDIO = "music/lpfj2.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "lpfj2-lyrics.txt"
DURATION = 126.96

BPM = 104.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.241
STOP = (52, 1.6)                              # the last 808 is cut off here (121.16 s)
LIGHTS_OUT = 126.2                            # the last blackout, after the signature
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "one beam"), (4, "the shutter"), (8, "verse 1: pasted"), (16, "verse 1: after the hole"), (20, "hook 1"), (24, "the chant: THE ARMS"),
            (28, "verse 2: sprayed"), (38, "verse 2: after the hole"), (44, "hook 2"), (48, "the chant: RAINBOW"), (52, "signed"))
DROPS = (4, 8, 16, 20, 38, 44, 48)
PEAK, CALM = 48, 52                           # the rainbow starts on one of these bar lines and is over by the other
CHANT = tuple((n, beat) for n in range(4) for beat in (1, 3))
_seeded = random.Random("lpfj2")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {10.425: ("prog:animation_a:2", 4.3), 28.25: ("prog:animation_a:7", 4)}       # bar: (a winged lion / a galloping horse, beats)
SHORT, FULL, NAMES = "LPFJ2", ("LORD PRETTY", "FLACKO", "JODYE 2"), ("FLACKO", "JODYE")
MAKER = "A$AP ROCKY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

PASTE, PASTE_WARM, PAINT, PAINT_COOL = ("white", "purple", "yellow"), ("purple", "white", "yellow"), ("yellow", "white", "purple"), ("white", "yellow", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 2.85), (2, 2.4), (4, 3.0), (6, 2.95),
          (7, 4.0), (8, 4.0), (9, 4.0), (11, 0.5), (11, 4.0),
          (12, 3.5), (13, 3.6), (14, 3.8), (15, 3.7), (16, 3.0), (17, 3.8), (18, 1.45), (18, 3.8),
          (19, 4.0), (21, 0.0), (21, 3.0), (22, 3.8), (23, 3.5),
          (27, 4.0), (28, 3.6), (29, 3.7), (30, 3.55), (31, 3.85), (32, 3.75), (33, 3.0), (34, 3.55), (35, 3.65),
          (36, 2.55), (37, 1.1), (37, 3.65), (39, 1.0), (39, 3.65), (40, 4.0), (41, 3.95), (42, 3.2),
          (43, 4.0), (44, 4.0), (45, 2.4), (46, 3.35), (47, 3.0), (51, 3.95))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {11: (4, "1c6e6c4c02e5"), 31: (2, "5e0cf7bd1dfa"), 33: (3, "fa1eadc4c699")}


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


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _gem(x: float, y: float, s: float = 1.0) -> list:
    """A cut gem, side on: its outline, and its facets."""
    p = lambda pts: [[x + s * a, y + s * b] for a, b in pts]                    # noqa: E731
    return [p([(-34, 8), (-18, 28), (18, 28), (34, 8), (0, -32), (-34, 8)]), p([(-34, 8), (34, 8)]), p([(-12, 8), (0, -32), (12, 8)])]


def _links(k: int = 0) -> list:
    """A chain of heavy links with a gem on it, swinging a little."""
    sway = (-7, 7)[k % 2]
    out = []
    for i, a in enumerate((186, 213, 240, 300, 327, 354)):
        x, y = 84 * math.cos(math.radians(a)) + sway * (i in (2, 3)), 84 + 100 * math.sin(math.radians(a))
        out.append((0, [[x + (27 * math.cos(t) * math.cos(b) - 13 * math.sin(t) * math.sin(b)), y + (27 * math.cos(t) * math.sin(b) + 13 * math.sin(t) * math.cos(b))]
                        for b in (math.radians(a + 90),) for t in (2 * math.pi * j / 6 for j in range(7))]))
    return out + [(1 + (j > 0), s) for j, s in enumerate(_gem(sway * 1.6, -56, 1.3))]


def _snapshot(k: int = 0) -> list:
    """An old photograph torn down the middle and taped together again: a house and its sun; a kite on the second step."""
    gap = (9, 3)[k % 2]
    tear = [[0, 82], [-9, 52], [7, 24], [-8, -8], [8, -40], [-2, -82]]
    left = [(0, [[-gap - 78, 82], *[[x - gap, y] for x, y in tear], [-gap - 78, -82], [-gap - 78, 82]]), (1, [[-74, -24], [-74, 10], [-50, 34], [-26, 10], [-26, -24], [-74, -24]]), (1, [[-54, -24], [-54, -4], [-44, -4], [-44, -24]])]
    right = [(0, [[gap + 78, 82], *[[x + gap, y] for x, y in tear], [gap + 78, -82], [gap + 78, 82]])]
    right += [(2, [[50, 62], [66, 40], [50, 12], [36, 40], [50, 62]]), (2, [[50, 12], [40, -10], [54, -28], [42, -46]])] if k % 2 else [(2, _arc(48, 34, 17, 17, 0, 360, 7)), *[(2, _ray(48, 34, d, 23, 33)) for d in (0, 90, 180, 270)]]
    return left + right + [(2, [[-30, 58], [28, 70], [30, 54], [-28, 42], [-30, 58]]), (2, [[-28, -50], [30, -62], [28, -78], [-30, -66], [-28, -50]])]


def _dice(k: int = 0) -> list:
    """Two dice on the table, a three and a six; then the other way up."""
    pip = lambda x, y: [[x - 5, y - 4], [x, y + 6], [x + 5, y - 4], [x - 5, y - 4]]                      # noqa: E731
    three, six = [(-20, 20), (0, 0), (20, -20)], [(sx * 17, y) for sx in (-1, 1) for y in (-22, 0, 22)]
    block = lambda role, dots: [(role, _rect(38, 38)), (role, [[-38, 38], [-24, 54], [52, 54], [38, 38]]), (role, [[52, 54], [52, -22], [38, -38]])] + [(2, pip(x, y)) for x, y in dots]  # noqa: E731
    a, b = (three, six) if not k % 2 else (six, three)
    return _all(block(0, a), scale=0.88, turn=(14, -10)[k % 2], dx=-52, dy=(22, -22)[k % 2]) + _all(block(1, b), scale=0.88, turn=(-12, 12)[k % 2], dx=48, dy=(-24, 20)[k % 2])


def _query(k: int = 0) -> list:
    """A question mark cut out of paper, on its scrap; it tips over at the second step."""
    hook = [[-46, 34], [-42, 66], [-18, 88], [18, 88], [44, 66], [44, 34], [26, 10], [12, -4], [12, -26], [-14, -26], [-14, 6], [4, 24], [18, 40], [16, 58], [0, 64], [-16, 56], [-20, 34], [-46, 34]]
    return _all([(0, hook), (1, [[-16, -46], [14, -42], [12, -72], [-14, -74], [-16, -46]])], turn=(8, -14)[k % 2]) + \
        [(2, [[s * 60, y], [s * 82, y + 14 * d]]) for s in (-1, 1) for y, d in ((52, 1), (0, 0), (-48, -1))]


def _knob(k: int = 0) -> list:
    """A volume knob on its scale: half way, then right down."""
    a = (120, 222)[k % 2]
    out = [(0, _arc(0, -4, 48, 48, 0, 360, 14)), (1, _ray(0, -4, a, 10, 46)), *[(0, _ray(0, -4, d, 58, 72)) for d in (-42, 0, 45, 90, 135, 180, 222)]]
    down = _arc(0, -4, 88, 88, 60, 205, 9)
    return out + [(1, down), (1, [[-94, -26], [down[-1][0], down[-1][1]], [-62, -30]]), (2, [[-84, -72], [-60, -72]]), (2, [[60, -72], [84, -72]]), (2, [[72, -60], [72, -84]])]


def _neighbour(k: int = 0) -> list:
    """The neighbour upstairs, in curlers, at her window with the telephone: listening, then having her say."""
    k %= 2
    out = [(1, [[-78, -84], [-78, 92], [78, 92], [78, -84]]), (1, _rect(96, 6, 0, -90)), (0, [[-34, 26], [-34, -14], [-18, -38], [18, -38], [34, -14], [34, 26]]), (0, [[-14, -40], [-52, -62], [-60, -84]]), (0, [[14, -40], [52, -62], [60, -84]])]
    out += [(2, _arc(x, y, 14, 12, 0, 360, 6)) for x, y in ((-30, 42), (0, 54), (30, 42))]
    out += [(0, [[s * 20, 12 + 4 * k], [s * 8, 10 - 2 * k]]) for s in (-1, 1)] + [(0, _arc(0, -20, 10, 7, 0, 360, 5) if k else [[-9, -20], [9, -20]])]
    phone = [(2, [[44, 34], [60, 30], [56, 14], [56, -12], [60, -26], [44, -32], [42, 0], [44, 34]])]
    return out + phone + ([(1, [[-46, -4], [-66, 4]]), (1, [[-46, -18], [-66, -22]])] if k else [])


def _parachute(k: int = 0) -> list:
    """A parcel under a parachute, blown one way and then the other."""
    out = [(0, _arc(0, 26, 76, 66, 180, 0, 9)), (0, [[-76, 26], [-50, 14], [-26, 26], [0, 14], [26, 26], [50, 14], [76, 26]]), *[(1, [[x, 26 if abs(x) > 50 else 20], [x * 0.24, -40]]) for x in (-76, -26, 26, 76)],
           (0, _rect(24, 20, 0, -60)), (2, [[0, -40], [0, -80]]), (2, [[-24, -60], [24, -60]]), (2, [[0, -40], [-14, -28], [-16, -40], [0, -40], [14, -28], [16, -40], [0, -40]])]
    return _all(out, turn=(12, -12)[k % 2]) + [(1, [[x, y], [x + 4, y + 18]]) for x, y in (((-88, -60), (-70, -30), (78, -70)) if k % 2 else ((88, -60), (68, -34), (-80, -66)))]


def _tape(k: int = 0) -> list:
    """A roll of sticky tape in its dispenser, a strip pulled out, longer at the second step."""
    x = (58, 92)[k % 2]
    out = [(0, [[-92, -52], [-88, -10], [-70, -28], [-54, -28], [10, -28], [34, -10], [44, 4], [54, -12], [62, -52], [-92, -52]]), (1, _arc(-26, 18, 46, 46, 0, 360, 13)), (1, _arc(-26, 18, 22, 22, 0, 360, 8))]
    return out + [(2, [[2, 54], [44, 40], [x, 30], [x - 5, 22], [x + 3, 14], [x - 2, 8], [44, 14], [20, 20]]), (0, [[44, 4], [48, 12]]), (0, [[-96, -60], [66, -60]])]


def _rocker(k: int = 0) -> list:
    """A rocking horse, back on its rockers, then forward."""
    horse = [(0, [[-96, 34], [-84, 52], [-62, 66], [-54, 84], [-46, 64], [-30, 40], [-10, 24], [34, 24], [58, 14], [66, -10], [70, -52], [56, -52], [46, -18], [10, -10], [-24, -14], [-34, -52], [-48, -52], [-46, -4], [-54, 26], [-72, 26], [-88, 20], [-96, 34]]),
             (1, _arc(4, 60, 128, 136, 232, 308, 7)), (2, [[-46, 64], [-24, 62], [-34, 48], [-12, 44], [-22, 34], [0, 26]]), (2, [[58, 14], [84, 20], [94, -8], [82, -36]]), (2, [[-8, 24], [0, 40], [22, 38], [28, 24]]), (1, [[-74, 48], [-68, 48]]), (1, [[-84, 24], [-60, 50]])]
    return _all(horse, turn=(-13, 13)[k % 2], dy=6)


def _seal(k: int = 0) -> list:
    """A rolled letter with a wax seal on two ribbons; at the second step the seal is snapped and the letter opens."""
    k %= 2
    out = [(0, [[-70, 78], [70, 78], [80, 66], [70, 54], [-70, 54], [-80, 66], [-70, 78]]), (0, [[-62, 54], [-62, -58 - 14 * k]]), (0, [[62, 54], [62, -58 - 14 * k]]), (0, [[-62, -58 - 14 * k], [-44, -70 - 14 * k], [44, -46 - 14 * k], [62, -58 - 14 * k]]), *[(1, [[-40, y], [40, y]]) for y in (34, 18)]]
    wavy = [[(29 if i % 2 else 34) * math.cos(math.pi * i / 7), (29 if i % 2 else 34) * math.sin(math.pi * i / 7)] for i in range(15)]
    if not k:
        return out + [(2, [[x, y - 24] for x, y in wavy]), (2, [[-10, -24], [0, -10], [10, -24], [0, -38], [-10, -24]]), (1, [[-12, -56], [-22, -96], [-12, -88], [-4, -96], [-2, -58]]), (1, [[12, -56], [22, -96], [12, -88], [4, -96], [2, -58]])]
    halves = [[[x, y] for x, y in wavy[3:12]] + [[2, -10], [-6, 4], [wavy[3][0], wavy[3][1]]], [[x, y] for x, y in (*wavy[11:], *wavy[1:4])] + [[-2, 6], [6, -8], [wavy[11][0], wavy[11][1]]]]
    return out + [(2, s) for _, s in _all([(2, halves[0])], turn=14, dx=-20, dy=-26) + _all([(2, halves[1])], turn=-14, dx=20, dy=-26)]


def _chick(k: int = 0) -> list:
    """A chick in sunglasses coming down the catwalk: one foot, then the other, flashes going off each side."""
    k %= 2
    fluff = [[(43 if i % 2 else 50) * math.cos(math.pi * i / 9), -6 + (43 if i % 2 else 50) * math.sin(math.pi * i / 9)] for i in range(19)]
    x = (-4, 4)[k]
    out = [(0, [[a + x, b] for a, b in fluff]), (1, [[x - 36, 14], [x - 32, -2], [x - 10, -2], [x - 4, 10], [x + 4, 10], [x + 10, -2], [x + 32, -2], [x + 36, 14], [x - 36, 14]]), (2, [[x - 9, -8], [x + 9, -8], [x, -20], [x - 9, -8]]),
           (0, [[x - 4, 44], [x - 10, 60]]), (0, [[x + 4, 44], [x + 10, 62]])]
    legs = [[[x - 16, -52], [x - 18, -74 + 12 * k], [x - 32, -74 + 12 * k]], [[x + 16, -52], [x + 18, -62 - 12 * k], [x + 32, -62 - 12 * k]]]
    return out + [(2, s) for s in legs] + [(1, [[s * 44, 0 - 40], [s * 98, -98]]) for s in (-1, 1)] + [(2, _ray(s * 78, (50, 64)[(s > 0) == bool(k)], d, -14, 14)) for s in (-1, 1) for d in (0, 60, 120)]


def _fizz(k: int = 0) -> list:
    """A wide glass, its fizz going up; at the second step it is lifted to one side."""
    out = [(0, [[-62, 50], [-52, 20], [-22, 2], [-6, -8], [-6, -70], [-36, -84], [36, -84], [6, -70], [6, -8], [22, 2], [52, 20], [62, 50], [-62, 50]]), (1, [[-56, 32], [56, 32]]), (1, [[18, 14], [42, 92], [58, 96]])]
    bubbles = ((-28, 66), (-6, 84), (12, 62)) if not k % 2 else ((-34, 78), (-14, 62), (4, 94))
    return _all(out, turn=(0, -12)[k % 2]) + [(2, _arc(x, y, 7, 7, 0, 360, 5)) for x, y in bubbles] + [(2, _ray((-78, 78)[k % 2], 10, d, 8, 22)) for d in (0, 90, 180, 270)]


def _loupe(k: int = 0) -> list:
    """A gem under a magnifying glass: small, then the glass over it, and it is real."""
    k %= 2
    x, y = ((26, 22), (-6, 14))[k]
    out = [(0, _arc(x, y, 58, 58, 0, 360, 16)), (0, [[x + 40, y - 42], [x + 84, y - 88], [x + 94, y - 78], [x + 48, y - 34]])]
    out += [(1, s) for s in _gem(-46 if not k else x, -52 if not k else y, 0.9 if not k else 1.35)]
    return out + ([(2, _ray(x, y, d, 66, 84)) for d in (70, 110, 150, 190, 230)] if k else [(2, _ray(-46, -48, d, 38, 50)) for d in (100, 140, 180, 220)] + [(2, _arc(x, y, 44, 44, 110, 160, 3))])


def _bird(k: int = 0) -> list:
    """The peacock from the side, his tail shut: 0 standing, 1 bowing, 2 in front of his mirror."""
    k %= 3
    body = [(0, [[-82, 60], [-66, 74], [-50, 74], [-40, 58], [-38, 32], [-10, 10], [40, -12], [98, -56], [104, -74], [88, -82], [22, -54], [-18, -44], [-50, -24], [-62, 8], [-58, 44], [-66, 54], [-82, 60]]),
            (2, [[-56, 60], [-51, 60]]), *[(1, _ray(-56, 76, d, 0, 24)) for d in (120, 92, 64)], *[(1, _arc(x, y, 10, 7, 0, 360, 4)) for x, y in ((30, -30), (56, -46), (82, -64))], (2, [[-14, 0], [14, -14], [-4, -28], [-32, -22], [-14, 0]])]
    legs = [(1, [[-22, -44], [-20, -84], [-34, -84]]), (1, [[-4, -46], [0, -84], [-14, -84]])]
    if k == 0:
        return body + legs
    if k == 1:
        return _all(body, scale=0.9, turn=46, dx=-4, dy=4) + legs + [(1, [[-100, -84], [30, -84]])]
    small = _all(body + legs, scale=0.8, dx=24, dy=-10)
    face = [[-96, -6], [-94, 22], [-100, 34], [-94, 50], [-80, 52], [-58, 40], [-72, 36], [-78, 20], [-74, -6]]
    return small[:2] + small[3:4] + small[5:] + [(2, _arc(-80, 24, 32, 54, 0, 360, 9)), (2, [[-80, -30], [-80, -84]]), (1, face), (1, [[-84, 43], [-79, 43]])]


def _pride(plumes: int) -> tuple[list, list]:
    """The peacock from the front with that many feathers up: his body, then each feather's strokes."""
    body = [(0, [[0, -96], [-20, -80], [-23, -60], [-8, -34], [-14, -20], [-10, -8], [10, -8], [14, -20], [8, -34], [23, -60], [20, -80], [0, -96]]), (1, [[-6, -18], [0, -28], [6, -18], [-6, -18]]), (1, [[-10, 6], [0, -8], [10, 6]])]
    out = []
    spread = {3: 66, 5: 116, 7: 162, 9: 192}[plumes]
    for i in range(plumes):
        a = 90 + spread * (0.5 - i / (plumes - 1))
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        x, y = 122 * c, -46 + 118 * s
        eye = [[x + u * c - v * s, y + u * s + v * c] for u, v in ((-32, 0), (6, 20), (24, 0), (6, -20), (-32, 0))]
        out.append([_ray(0, -46, a, 62 if abs(a - 90) < 25 else 38, 88), eye])
    return body, out


def _display(k: int = 0) -> list:
    """The peacock opens his tail: three feathers, five, seven."""
    body, feathers = _pride((3, 5, 7)[k % 3])
    return _all(body + [(1 + i % 2, s) for i, f in enumerate(feathers) for s in f], scale=0.84)


def _mind(k: int = 0) -> list:
    """A head in profile with its lid up: a sprig of leaves in it, then the whole head in flower."""
    k %= 2
    head = [(0, [[-58, 34], [-60, 14], [-76, -10], [-62, -16], [-64, -32], [-58, -40], [-60, -56], [-28, -60], [-24, -92], [38, -92], [42, -50], [60, -10], [62, 34], [-58, 34]]), (1, [[-44, 6], [-34, 6]])]
    lid = [(0, _all([(0, _arc(0, 0, 60, 40, 180, 0, 6))], turn=-34, dx=52, dy=60)[0][1])]
    leaf = lambda x, y, t: _all([(2, [[0, 0], [14, 11], [32, 0], [14, -11], [0, 0]])], turn=t, dx=x, dy=y)                      # noqa: E731
    if not k:
        return head + lid + [(1, [[-16, 34], [-18, 90]])] + leaf(-18, 54, 150) + leaf(-17, 54, 34) + leaf(-18, 84, 110)
    bloom = lambda x, y, r: [(2, [[x + (r if i % 2 == 0 else r * 0.5) * math.cos(math.pi * i / 5), y + (r if i % 2 == 0 else r * 0.5) * math.sin(math.pi * i / 5)] for i in range(11)])]     # noqa: E731
    return head + [(1, [[x * 0.6, 34], [x, y]]) for x, y in ((-46, 60), (0, 68), (44, 58))] + bloom(-50, 74, 22) + bloom(0, 88, 24) + bloom(50, 72, 22)


def _nine(k: int = 0) -> list:
    """Ten lozenges in two rows, one of them struck out; it moves along at the second step."""
    miss = (9, 5)[k % 2]
    at = [(-80 + 40 * (i % 5), 34 - 68 * (i // 5)) for i in range(10)]
    return [(i // 5, [[x, y - 26], [x - 15, y], [x, y + 26], [x + 15, y], [x, y - 26]]) for i, (x, y) in enumerate(at) if i != miss] + \
        [(2, [[at[miss][0] - 15, at[miss][1] - 20], [at[miss][0] + 15, at[miss][1] + 20]]), (2, [[at[miss][0] - 15, at[miss][1] + 20], [at[miss][0] + 15, at[miss][1] - 20]])]


def _palms(k: int = 0) -> list:
    """Two open hands held up, side by side, asking; the higher one changes over."""
    k %= 2
    hand = icons._hand()
    out = []
    for s in (-1, 1):
        up = (10 if (s > 0) == bool(k) else -12)
        out += [(0 if s < 0 else 1, [[s * (50 - p[0] * 0.52), p[1] * 0.74 + up] for p in hand]), (2, [[s * 50 + d, y + up] for d, y in ((-20, -72), (-22, -92), (22, -92), (20, -72), (-20, -72))])]
    return out + [(2, _ray(0, 40, d, 20, 40)) for d in (70, 90, 110)]


def _camp(k: int = 0) -> list:
    """A tent under the moon with a fire outside: the flames lean over at the second step."""
    lean = (-6, 8)[k % 2]
    out = [(0, [[-96, -62], [-34, 44], [34, -62], [-96, -62]]), (0, [[-34, 44], [30, 34], [70, -46], [34, -62]]), (1, [[-34, 26], [-48, -62]]), (1, [[-34, 26], [-16, -62]]), (0, [[-34, 44], [-34, 58]]),
           (2, [[70, -80], [54, -62], [60 + lean / 2, -40], [70 + lean, -14], [78 + lean / 2, -38], [88, -60], [70, -80]]), (1, [[48, -88], [94, -78]]), (1, [[48, -78], [94, -88]])]
    out += [(1, _arc(58, 72, 22, 22, 40, 320, 8) + _arc(66, 72, 14, 17, 300, 60, 4))]
    return out + [(2, _ray(x, y, d, -7, 7)) for x, y in (((-78, 74), (4, 86)) if not k % 2 else ((-70, 84), (10, 74))) for d in (0, 90)]


def _globe(k: int = 0) -> list:
    """The whole world hearing about it: a globe and a loudhailer, two rings of noise, then three."""
    k %= 2
    out = [(0, _arc(26, 6, 58, 58, 0, 360, 15)), (0, _arc(26, 6, 24, 58, 90, 450, 10)), (0, [[-32, 6], [84, 6]]), (0, [[-4, -78], [26, -66], [56, -78], [-4, -78]])]
    horn = [(1, [[-100, 34], [-100, 54], [-84, 54], [-58, 74], [-58, 14], [-84, 34], [-100, 34]]), (1, [[-92, 34], [-92, 16], [-82, 16], [-82, 34]])]
    return out + _all(horn, dy=4 * k) + [(2, _arc(-58, 44, r, r, -26, 26, 3)) for r in ((18, 34) if not k else (14, 28, 42))]


def _braces(k: int = 0) -> list:
    """Trousers held up by a belt and braces, both; the wind gets into them at the second step."""
    b = (0, 12)[k % 2]
    out = [(0, [[-46, 34], [46, 34], [56 + b, -88], [16 + b, -92], [0 + b / 2, -14], [-16 + b, -92], [-56 + b, -88], [-46, 34]]), (1, [[-46, 20], [46, 20]]), (2, _rect(11, 10, 0, 27)), (2, [[-2, 27], [8, 27]])]
    for s in (-1, 1):
        out += [(1, [[s * 34, 34], [s * 26, 66], [s * 12, 94]]), (1, [[s * 24, 34], [s * 16, 66], [s * 2, 94]]), (2, _rect(7, 6, s * 29, 40))]
    return out + [(2, [[-24 + b / 2, 8], [-34 + b / 2, -10]]), (2, [[24 + b / 2, 8], [34 + b / 2, -10]])]


def _wire_birds(k: int = 0) -> list:
    """Three plain pigeons on a wire, and next to them a peacock with his tail up; the pigeons turn round to look."""
    k %= 2
    pigeon = [[-28, 14], [-16, 28], [-2, 16], [10, -2], [34, -16], [2, -22], [-14, -8], [-16, 12], [-28, 14]]
    out = [(1, [[-108, -46], [-40, -56], [50, -56], [108, -46]])]
    for x, s in ((-86, 1), (-46, 1), (92, -1)):
        out.append((1, [[x + 0.76 * (s if k else -s) * px * -1, -34 + 0.76 * py] for px, py in pigeon]))
    out.append((0, [[16, -56], [12, -34], [21, -8], [26, 6], [31, -8], [40, -34], [36, -56], [16, -56]]))
    for i in range(5):
        x, y = _ray(26, -20, 26 + 32 * i + (6 if k else 0), 0, 92)[1]
        out.append((0 if i % 2 else 2, [[26 + 0.36 * (x - 26), -20 + 0.36 * (y + 20)], [x, y], [x + 10, y + 18], [x - 10, y + 18], [x, y]]))
    return out


def _trainer(k: int = 0) -> list:
    """A plain high shoe with two broad straps, undone at the second step."""
    k %= 2
    out = [(0, [[-70, 74], [-66, 10], [-78, -34], [86, -34], [92, -14], [70, 4], [30, 14], [6, 40], [2, 74], [-34, 66], [-70, 74]]), (1, [[-82, -34], [-84, -58], [-20, -54], [70, -58], [94, -50], [92, -34], [-82, -34]]), (0, [[58, -34], [66, -14], [84, -4]]), *[(1, [[x, -58], [x + 4, -46]]) for x in (-60, -30, 0, 30)]]
    for y, x in ((44, 4), (18, 24)):
        out.append((2, [[x, y + 8], [-44, y + 6], [-46, y - 8], [x + 4, y - 7], [x, y + 8]] if not k else [[-44, y - 4], [x, y + 6], [x + 34, y + 30], [x + 42, y + 18], [x + 6, y - 8], [-44, y - 14]]))
    return out + [(1, [[-104, y], [-90, y]]) for y in (-10, 14, 38)]


def _cards(k: int = 0) -> list:
    """The winning hand laid down: four cards in a row, then fanned wider with a crown over them."""
    k %= 2
    marks = ([[0, -14], [-14, 4], [-7, 14], [0, 7], [7, 14], [14, 4], [0, -14]], [[0, -16], [-12, 0], [0, 16], [12, 0], [0, -16]], [[-12, -8], [0, 16], [12, -8], [3, -6], [6, -16], [-6, -16], [-3, -6], [-12, -8]], [[-12, -10], [-14, 10], [-5, 0], [0, 14], [5, 0], [14, 10], [12, -10], [-12, -10]])
    out = []
    for i in range(4):
        x = (-63 + 42 * i) * (1 if not k else 1.1)
        card = [(0, _rect(24, 38)), (1 + i % 2, marks[i])]
        out += _all(card, turn=(9 - 6 * i) * (1 if not k else 2.2), dx=x, dy=(-4, -20)[k] - (abs(i - 1.5) - 0.5) * (0, 14)[k])
    return out + ([(2, [[-30, 46], [-36, 80], [-15, 62], [0, 90], [15, 62], [36, 80], [30, 46], [-30, 46]])] if k else [(2, [[-100, -58], [100, -58]]), (2, [[-84, -70], [84, -70]])])


def _skittles(k: int = 0) -> list:
    """Three skittles and a ball: one is hit, then it is flat on its back."""
    k %= 2
    pin = [(0, [[-15, -50], [-20, -14], [-8, 16], [-10, 36], [0, 48], [10, 36], [8, 16], [20, -14], [15, -50], [-15, -50]]), (1, [[-8, 20], [8, 20]])]
    out = _all(pin, scale=0.86, dx=-72, dy=8) + _all(pin, scale=0.86, dx=72, dy=8)
    out += _all(pin, scale=1.1, turn=(-32, -90)[k], dx=(6, 4)[k], dy=(14, -56)[k])
    return out + [(2, _arc((-22, -34)[k], -52 + 74 * k, 22, 22, 0, 360, 10)), (1, [[-100, -80], [100, -80]])] + ([(2, _ray(4, -34, d, 30, 48)) for d in (50, 90, 130)] if k else [(2, [[-100, y], [-58, y]]) for y in (-60, -46)])


def _snail(k: int = 0) -> list:
    """A snail taking its time; one length further on at the second step."""
    x = (-6, 8)[k % 2]
    shell = [[x + 12 + p[0], 14 + p[1]] for p in icons._coil(2.2, 5, 46, 18, 200)]
    return [(1, shell), (0, [[x + 60, -36], [x - 62, -36], [x - 78, -22], [x - 76, 8], [x - 62, 16], [x - 50, 4], [x - 44, -18], [x - 18, -22]]), (0, [[x + 60, -36], [x + 84, -44], [x + 40, -22]]),
            *[(0, [[x + a, 14], [x + b, 44 - 6 * (k % 2)]]) for a, b in ((-72, -84), (-62, -58))], *[(2, _arc(x + b, 50 - 6 * (k % 2), 6, 6, 0, 360, 4)) for b in (-84, -58)], (2, [[-104, -48], [104, -48]]), (2, [[x + 88, -58], [x + 104, -58]]), (0, [[x - 70, -14], [x - 58, -18]])]


def _hand_me_down(k: int = 0) -> list:
    """Somebody running off in a coat three sizes too big, its label still on: one stride, then the other."""
    k %= 2
    legs = ([[-6, -34], [-34, -52], [-62, -40]], [[8, -34], [34, -60], [30, -90], [46, -90]]) if not k else ([[-6, -34], [-22, -64], [-50, -84]], [[8, -34], [42, -44], [48, -74], [64, -72]])
    out = [(0, [[-20, 46], [-60, 14], [-92, 22], [-88, -2], [-56, -12], [-70, -40], [40, -34], [28, 0], [66, 18 - 10 * k], [78, 38 - 10 * k], [56, 42 - 6 * k], [22, 46], [-20, 46]]), (1, _arc(8, 66, 17, 18, 0, 360, 9)), (1, [[14, 68], [18, 68]]), (0, [[4, 46], [-6, 10], [-10, -36]]),
           *[(1, s) for s in legs], (2, [[-88, -2], [-100, -18]]), (2, [[-100, -18], [-112, -30], [-104, -46], [-90, -34], [-100, -18]]), *[(2, _arc(4, y, 4, 4, 0, 360, 4)) for y in (22, -4)]]
    return out + [(2, [[-108, y], [-84, y]]) for y in ((62, 44) if not k else (70, 52))]


def _grin(k: int = 0) -> list:
    """A grin torn out of a magazine, one tooth a gem; then it catches the light."""
    k %= 2
    y = (0, 5)[k]
    lips = [[-96, 22 + y], [-50, 46], [-16, 52], [0, 44], [16, 52], [50, 46], [96, 22 + y], [56, -34], [0, -54 - y], [-56, -34], [-96, 22 + y]]
    mouth = [[-78, 18], [-40, 26], [0, 24], [40, 26], [78, 18], [44, -20], [0, -34 - y], [-44, -20], [-78, 18]]
    out = [(0, lips), (0, mouth), *[(1, [[x, 25], [x * 0.94, -22 - (8 - abs(x) / 5)]]) for x in (-46, -16, 14, 46)], (1, [[-62, 0], [14, -4]]), (2, [[16, 12], [22, 22], [38, 22], [44, 12], [30, -14], [16, 12]]), (2, [[16, 12], [44, 12]])]
    return out + [(2, _ray(58, 66, d, 7, (17, 26)[k])) for d in (0, 45, 90, 135, 180, 225, 270, 315)]


def _low_dog(k: int = 0) -> list:
    """A very long, very low dog, its tail one way and then the other."""
    k %= 2
    out = [(0, [[-104, 6], [-98, 18], [-78, 24], [-70, 36], [-52, 38], [-40, 22], [-34, 8], [64, 8], [84, -2], [86, -26], [80, -44], [66, -44], [64, -26], [-26, -28], [-28, -44], [-42, -44], [-46, -24], [-58, -8], [-90, -4], [-104, 6]]), (1, [[-58, 34], [-44, 30], [-38, 2], [-52, -4], [-60, 16], [-58, 34]]), (1, [[-80, 14], [-75, 14]]),
           (0, [[84, -2], [96, 12 + 12 * k], [(110, 96)[k], 34]]), (2, [[-36, 6], [-46, -22]]), (2, _arc(-48, -30, 6, 6, 0, 360, 5)), (2, [[-108, -52], [108, -52]])]
    return out + [(2, [[-108, 66], [108, 66]]), (2, [[-108, 56], [-108, 76]]), (2, [[108, 56], [108, 76]]), *[(1, [[x, -30], [x, -44]]) for x in (-14, 50)]]


def _tread(k: int = 0) -> list:
    """The print of a muddy sole, and what splashed off it; the other foot at the second step."""
    s = (1, -1)[k % 2]
    sole = [[-24, -26], [-30, 10], [-36, 44], [-24, 78], [4, 90], [28, 74], [32, 40], [22, 6], [20, -26], [-24, -26]]
    out = [(0, sole), (0, [[-22, -40], [20, -40], [22, -72], [0, -88], [-20, -74], [-22, -40]]), *[(1, [[-24, y], [-4, y + 10], [22, y]]) for y in (56, 34, 12, -10)], (1, [[-14, -56], [14, -56]]), (1, [[-12, -68], [12, -68]])]
    out = [(r, [[s * x, y] for x, y in p]) for r, p in _all(out, turn=-12)]
    return out + [(2, _arc(s * x, y, r, r * 0.8, 0, 360, 5)) for x, y, r in ((66, 54, 11), (78, 10, 7), (-68, -34, 12), (-62, 66, 8))]


def _stack(k: int = 0) -> list:
    """A loudspeaker, its big cone in and then out, the noise coming off it."""
    r = (28, 36)[k % 2]
    out = [(0, _rect(48, 90)), (1, _arc(0, -32, 38, 38, 0, 360, 12)), (2, _arc(0, -32, r * 0.5, r * 0.5, 0, 360, 7)), (1, _arc(0, 46, 22, 22, 0, 360, 9)), (2, _arc(0, 46, 7, 7, 0, 360, 4))]
    return out + [(2, _arc(0, -32, q, q, a, a + 44, 3)) for q in ((66, 84) if not k % 2 else (74, 96)) for a in (-22, 158)]


def _pager(k: int = 0) -> list:
    """An old pager on a belt clip, buzzing: its little screen says there is something."""
    k %= 2
    out = _all([(0, [[-66, -36], [-74, -24], [-74, 34], [-62, 44], [62, 44], [74, 34], [74, -24], [66, -36], [-66, -36]]), (1, _rect(50, 15, 0, 18)), *[(2, _rect(9, 6, x, -18)) for x in (-38, 38)], (0, [[-18, 44], [-14, 58], [14, 58], [18, 44]]), (2, _rect(18, 6, 0, -18))], turn=(-9, 9)[k])
    dash = [(1, [[x, 18], [x + 12, 18]]) for x in ((-34, -8, 18) if not k else (-24, 4))]
    return out + _all(dash, turn=(-9, 9)[k]) + [(2, [[s * 88, y], [s * 98, y + 12], [s * 88, y + 24], [s * 98, y + 36]]) for s in (-1, 1) for y in ((-20,) if not k else (-14,))]


def _asleep(k: int = 0) -> list:
    """A telephone put to sleep: its power sign, then a moon and its dark screen."""
    out = [(0, [[-44, -92], [-52, -82], [-52, 82], [-44, 92], [44, 92], [52, 82], [52, -82], [44, -92], [-44, -92]]), (0, [[-52, 66], [52, 66]]), (0, [[-52, -66], [52, -66]]), (1, [[-10, 79], [10, 79]]), (1, _arc(0, -79, 6, 6, 0, 360, 5))]
    if k % 2:
        return out + [(2, _arc(-4, 6, 32, 32, 50, 310, 9) + _arc(8, 6, 20, 25, 290, 70, 5)), (1, [[70, 40], [90, 40], [70, 16], [90, 16]]), (1, [[78, 86], [92, 86], [78, 68], [92, 68]])]
    return out + [(2, _arc(0, -2, 32, 32, 125, 415, 11)), (2, [[0, 6], [0, 42]]), (1, [[-88, 20], [-70, 10]]), (1, [[-90, -14], [-70, -14]]), (1, [[88, 20], [70, 10]]), (1, [[90, -14], [70, -14]])]


def _helm(k: int = 0) -> list:
    """A knight's helm for the top of a coat of arms, a feather on it: visor down, then up, and there is a beak inside."""
    k %= 2
    out = [(0, [[-50, -58], [-54, -8], [-44, 34], [-18, 54], [18, 54], [44, 34], [54, -8], [50, -58], [24, -70], [-24, -70], [-50, -58]]), (0, [[-58, -58], [-66, -84], [66, -84], [58, -58]]), (2, [[4, 54], [16, 80], [46, 94], [80, 84], [92, 58], [84, 30], [70, 54], [48, 64], [18, 54]]), (2, [[8, 56], [40, 80], [74, 70]])]
    if not k:
        return out + [(1, [[-52, 4], [0, -8], [52, 4]]), (1, [[-44, 20], [0, 10], [44, 20]]), *[(1, [[x, -24], [x * 0.9, -52]]) for x in (-28, -14, 0, 14, 28)]]
    return out + [(1, [[-52, 12], [-30, 46], [30, 46], [52, 12], [0, 24], [-52, 12]]), (1, [[-20, -8], [-10, -8]]), (1, [[10, -8], [20, -8]]), (2, [[-10, -22], [10, -22], [0, -44], [-10, -22]])]


def _shield(k: int = 0) -> list:
    """The coat of arms going up: 0 the shield, 1 and its crown, 2 and feathers either side, 3 and a ribbon under it."""
    k %= 4
    d = (0, -10, -10, 4)[k]
    out = [(0, [[-46, 46 + d], [46, 46 + d], [46, 2 + d], [36, -32 + d], [0, -62 + d], [-36, -32 + d], [-46, 2 + d], [-46, 46 + d]]), (1, [[-44, -8 + d], [0, 24 + d], [44, -8 + d]]), (1, [[-40, -24 + d], [0, 6 + d], [40, -24 + d]])]
    out += [(2, [[x, y - 7 + d], [x - 6, y + d], [x, y + 7 + d], [x + 6, y + d], [x, y - 7 + d]]) for x, y in ((-24, 32), (24, 32), (0, -28))]
    if k == 0:
        return out + [(1, [[s * 62, 62], [s * 84, 62], [s * 84, 40]]) for s in (-1, 1)] + [(1, [[s * 62, -74], [s * 84, -74], [s * 84, -52]]) for s in (-1, 1)]
    out.append((2, [[-34, 50 + d], [-44, 84 + d], [-20, 68 + d], [0, 94 + d], [20, 68 + d], [44, 84 + d], [34, 50 + d], [-34, 50 + d]]))
    if k == 1:
        return out + [(1, _ray(0, 60, a, 48, 62)) for a in (20, 55, 125, 160)]
    for s in (-1, 1):
        for a, b in (((58, -50), (72, 34)), ((58, -64), (98, -26))) if k == 2 else (((60, -40), (86, 40)),):
            out += [(1, [[s * a[0], a[1]], [s * b[0], b[1]]]), (2, [[s * (b[0] + x), b[1] + y] for x, y in ((-3, 0), (-14, 20), (3, 38), (16, 18), (-3, 0))])]
    if k == 3:
        out.append((1, [[-96, -58], [-80, -72], [-96, -86], [-60, -80], [0, -96], [60, -80], [96, -86], [80, -72], [96, -58], [60, -56], [0, -72], [-60, -56], [-96, -58]]))
    return out


MINE = {"linked_gem": (_links, 2, {11: 150}, "a chain of heavy links with a gem on it", 3, {"fashion", "gold"}),
        "taped_snapshot": (_snapshot, 2, {11: 120}, "an old photograph, torn and taped together", 2, {"story"}),
        "three_and_six": (_dice, 2, {11: 170}, "two dice, a three and a six", 3, {"playful"}),
        "paper_query": (_query, 2, {11: 130}, "a question mark cut out of paper", 3, {"question"}),
        "low_knob": (_knob, 2, {11: 130}, "a volume knob being turned right down", 2, {"music"}),
        "curler_neighbour": (_neighbour, 2, {11: 130}, "a neighbour in curlers at her window with the telephone", 3, {"playful", "story"}),
        "chute_parcel": (_parachute, 2, {11: 140}, "a parcel under a parachute", 3, {"playful"}),
        "tape_dispenser": (_tape, 2, {11: 140}, "a roll of sticky tape in its dispenser", 2, {"playful"}),
        "rocking_charger": (_rocker, 2, {11: 130}, "a rocking horse, back and forward", 3, {"playful", "animal"}),
        "ribbon_seal": (_seal, 2, {11: 130}, "a letter with a wax seal, then the seal snapped", 2, {"story"}),
        "catwalk_chick": (_chick, 2, {8: 160}, "a chick in sunglasses on a catwalk", 4, {"playful", "fashion", "animal"}),
        "fizzing_coupe": (_fizz, 2, {8: 165}, "a wide glass and its fizz", 3, {"party"}),
        "gem_loupe": (_loupe, 2, {8: 165}, "a gem under a magnifying glass", 3, {"gold"}),
        "shut_peacock": (_bird, 3, {11: 130}, "a peacock with his tail shut: standing, bowing, at his mirror", 3, {"animal", "fashion"}),
        "peacock_in_pride": (_display, 3, {8: 175}, "a peacock opening his tail", 5, {"animal", "party"}),
        "open_lid_mind": (_mind, 2, {11: 130}, "a head with its lid up: a sprig in it, then flowers", 3, {"story", "face"}),
        "nine_of_ten": (_nine, 2, {11: 150}, "ten lozenges, one of them struck out", 3, {"count"}),
        "asking_palms": (_palms, 2, {11: 150}, "two open hands held up", 3, {"people"}),
        "moonlit_camp": (_camp, 2, {11: 130}, "a tent, a fire and the moon", 2, {"calm", "story"}),
        "loudhailed_globe": (_globe, 2, {8: 165}, "a globe being shouted at through a loudhailer", 4, {"travel"}),
        "belt_and_braces": (_braces, 2, {11: 160}, "trousers with a belt and braces", 3, {"fashion", "playful"}),
        "pigeons_and_peacock": (_wire_birds, 2, {11: 130}, "pigeons on a wire, and a peacock among them", 4, {"animal", "story"}),
        "strapped_high_shoe": (_trainer, 2, {8: 170}, "a plain high shoe with two straps", 3, {"fashion"}),
        "laid_down_hand": (_cards, 2, {11: 150}, "four cards laid down, then a crown over them", 3, {"playful"}),
        "felled_skittle": (_skittles, 2, {11: 160}, "three skittles, the middle one going over", 4, {"playful", "sport"}),
        "unhurried_snail": (_snail, 2, {11: 120}, "a snail taking its time", 1, {"animal", "playful"}),
        "borrowed_coat": (_hand_me_down, 2, {11: 170}, "somebody running in a coat much too big", 4, {"people", "fashion"}),
        "jewel_grin": (_grin, 2, {11: 150}, "a grin with a gem for a tooth", 4, {"face", "gold"}),
        "long_low_dog": (_low_dog, 2, {11: 140}, "a long low dog", 3, {"animal", "playful"}),
        "muddy_tread": (_tread, 2, {8: 170}, "the print of a muddy sole", 3, {"fashion"}),
        "single_stack": (_stack, 2, {8: 180}, "a loudspeaker, its cone in and out", 4, {"music"}),
        "belt_pager": (_pager, 2, {11: 180}, "a pager buzzing", 3, {"story"}),
        "sleeping_handset": (_asleep, 2, {11: 125}, "a telephone switched off, then asleep", 2, {"calm"}),
        "beaked_helm": (_helm, 2, {8: 160}, "a knight's helm, visor down and then up", 4, {"story"}),
        "stencil_arms": (_shield, 4, {8: 165}, "a coat of arms going up a stencil at a time", 4, {"story", "gold"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the lettering: scraps of paper, spray paint, the shutter ----------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def letters(text: str, colors: tuple, height: float, width: float, x: float = 0, y: float = 0) -> list[tuple[str, list]]:
    """A word stretched to `width` either side: [(colour, strokes of one letter)]."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    kept = [g for g in glyphs if g]
    return [(colors[i % len(colors)], [[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g]) for i, g in enumerate(kept)]


def lettered(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    return m.hard_fit([p for color, strokes in letters(text, colors, height, width, x, y) for p in _lines(strokes, color)], budget)


SCRAPS = ((7, (-3, 5, 4, -5)), (-6, (4, -4, 5, 3)), (5, (-5, 3, -4, 5)), (-8, (5, 4, -3, -4)), (6, (3, -5, 4, 4)), (-4, (-4, 4, 5, -3)))      # (tilt, how the corners stray)


def ransom(text: str, inks: tuple, papers: tuple, height: float, budget: int, y: float = 0, width: float = 322) -> list[list[int]]:
    """A word as a ransom note: every letter on a torn scrap of its own, no two at the same angle."""
    n, out = len(text), []
    cell = 2 * width / n
    for i, ch in enumerate(text):
        tilt, stray = SCRAPS[i % len(SCRAPS)]
        cx, cy, h = -width + cell * (i + 0.5), y + (16, -14, 6, -18, 12, -4)[i % 6], height * (1, 0.86, 0.94, 1.04, 0.88, 0.98)[i % 6]
        c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        turned = lambda p: [cx + p[0] * c - p[1] * s, cy + p[0] * s + p[1] * c]                               # noqa: E731
        strokes = m.glyph_strokes(ch, "Futural", h, 0, 10 ** 6)[0]
        xs, ys = [p[0] for st in strokes for p in st], [p[1] for st in strokes for p in st]
        mx, my, k = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, min(1.0, cell * 0.56 / max(1, max(xs) - min(xs)))
        w, t = cell * 0.44, h * 0.5 + 34
        corners = [(-w + stray[0], -t), (-w, t + stray[1] * 2), (w + stray[2], t), (w, -t + stray[3] * 2)]
        out += _lines([[turned(p) for p in (*corners, corners[0])]], papers[i % len(papers)])
        out += _lines([[turned(((p[0] - mx) * k, p[1] - my)) for p in st] for st in strokes], inks[i % len(inks)])
    return m.hard_fit(out, budget)


def torn_across(text: str, top: str, low: str, budget: int, height: float = 210, width: float = 296) -> list[list[int]]:
    """A word torn along its middle, the top half slid a little to the right, the tear showing."""
    out = []
    for upper, color, dx, dy in ((True, top, 9, 13), (False, low, -7, -9)):
        halves = []
        for _, strokes in letters(text, ("white",), height, width):
            for st in strokes:
                run = []
                for a, b in zip(st, st[1:]):
                    ina, inb = (a[1] >= 0) == upper, (b[1] >= 0) == upper
                    if ina and not run:
                        run = [a]
                    if ina and inb:
                        run.append(b)
                    elif ina or inb:
                        t = a[1] / (a[1] - b[1])
                        cut = [a[0] + t * (b[0] - a[0]), 0]
                        run = run + [cut] if ina else [cut, b]
                        if ina:
                            halves.append(run)
                            run = []
                if len(run) > 1:
                    halves.append(run)
        out += _lines([[[p[0] + dx, p[1] + dy] for p in st] for st in halves if len(st) > 1], color)
    return m.hard_fit(out, budget)


def drips(xs: tuple, y: float, color: str, k: int = 0) -> list[list[int]]:
    """Paint running down from a line of letters or a picture."""
    return _lines([[[x, y], [x, y - (46, 84, 30, 64)[(i + k) % 4]]] for i, x in enumerate(xs)], color)


def slats(ys: tuple, color: str, reach: float = 334) -> list[list[int]]:
    """Slats of the shutter: two points each."""
    return m.segs([((-reach, y), (reach, y)) for y in ys], color)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 3
    if k == 0:          # all of it, on three torn strips
        out = []
        for i, (line, w, ink) in enumerate(zip(FULL, (300, 210, 240), ("white", "yellow", "white"))):
            out += lettered(line, (ink,), 120, w, 62, (0, -36, 30)[i], 196 - 196 * i)
        for y, a, b in ((98, -330, 330), (-98, -330, 330)):
            out += _lines([[[a, y - 8], [a / 2, y + 10], [0, y - 10], [b / 2, y + 8], [b, y - 6]]], "purple")
        return m.hard_fit(out, room), {11: 110}, "in full, on three torn strips"
    if k == 1:          # a ransom note
        return ransom(SHORT, ("yellow", "white"), ("purple",), 210, room), {11: 130}, "a ransom note, a scrap to a letter"
    return lettered(SHORT, ("yellow",), 230, 286, room - 22) + slats((-300, -232, 232, 300), "white") + drips((-250, -90, 74, 226), -128, "purple"), {11: 120}, "sprayed on the shutter, running"


def the_name(k: int, room: int) -> tuple[list[list[int]], dict, str, str]:
    """One of the chant's two names, five ways: (points, motion, how, which)."""
    one, two = NAMES
    if k == 0:
        return ransom(one, ("white", "yellow"), ("purple",), 170, room), {11: 140}, "a scrap to a letter", one
    if k == 1:
        return lettered(one, ("yellow",), 250, 316, room - 12, 0, 40) + drips((-262, -110, 40, 150), -100, "yellow", 1) + slats((-240,), "purple"), {11: 150}, "in wet paint", one
    if k == 2:
        return torn_across(one, "white", "purple", room), {11: 125}, "torn across the middle", one
    if k == 3:
        ribbon = [[-330, 120], [-296, 0], [-330, -120], [-240, -104], [0, -140], [240, -104], [330, -120], [296, 0], [330, 120], [240, 136], [0, 100], [-240, 136], [-330, 120]]
        return _lines([ribbon], "yellow") + lettered(one, ("white",), 126, 246, room - 14, 0, 6), {11: 160}, "on a ribbon", one
    return lettered(two, SIX, 250, 312, room - 12) + _lines([_ray(0, 0, d, 250, 332) for d in (62, 90, 118)], "cyan") + _lines([_ray(0, 0, -d, 250, 332) for d in (62, 90, 118)], "purple"), {11: 150}, "in every colour", two


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS = (0, .5, 1, 3.5, 5, 6.75, 7.5)         # beats into the two-bar loop, which starts on an even bar
SNARES = (2, 6)
HATS = (3, 7)
STABS = (0, .5, 1, 1.5, 2, 3)                 # bar 36: the 808 chopped up


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick and open hat, `snare(i)` on every snare."""
    start = (4 if int(n) % 2 else 0) + beat
    hits = sorted({(b - start) % 8 for b in (*KICKS, *SNARES, *HATS) if (b - start) % 8 < beats - 0.05})
    if not hits or hits[0] > 0.05:
        hits = [0, *hits]
    specs = [snare(i) if any(abs((h + start) % 8 - c) < 0.05 for c in SNARES) else kick(i) for i, h in enumerate(hits)]
    return struck(tuple(hits), specs, beats)


def slat_rattle(a, b, k):
    """The shutter: slats rattling up and down; the snare is one long sheet."""
    return (lambda i: m.spec((m.RAILS, m.BARS, m.RAILS)[(i + k) % 3], color=a, rotate=(64, 32, 60)[(i + k) % 3], vmove=(245, 238)[i % 2], size=(0, 40)[i % 2])), lambda i: m.spec(m.LINE, color=b, rotate=242, vmove=225)


def heraldry(a, b, k):
    """The plain shapes of a shield, one a kick: chevron, saltire, bend, cross."""
    return (lambda i: m.spec((m.VEE, m.X, m.DIAG, m.CROSS)[(i + k) % 4], color=(a, b)[i % 2], rotate=(64, 234, 48, 240)[i % 4], hmove=(238, 0)[i % 2], zoom=195)), lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=200)


def aerosol(a, b, k):
    """Paint out of a can: a cone of spray swung across, and a splash on the snare."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=a, rotate=(20, 44, 236)[(i + k) % 3], hmove=(246, 228)[i % 2], zoom=190)), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=246, zoom=210)


def tail_eyes(a, b, k):
    """The eyes in the tail: rings inside rings, drifting, a size a kick."""
    return (lambda i: m.spec((m.FOUR_RINGS, m.WAVY_RING, m.IRIS)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 1], size=(20, 90, 0, 110)[i % 4], zoom=205, rotate=244, hmove=(238, 0)[i % 2], vmove=(0, 238)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=250)


def paper_tear(a, b, k):
    """Paper torn from side to side: zigzags and steps, flat out."""
    return (lambda i: m.spec((m.ZIGZAG, m.STAIRS, m.DASH)[(i + k) % 3], color=(a, b)[i % 2], hmove=(249, 243)[i % 2], rotate=(64, 24, 44)[i % 3])), lambda i: m.spec(m.SHARDS, color=b, rotate=248, zoom=200)


def feathers(a, b, k):
    """Feathers thrown open and shaken."""
    return (lambda i: m.spec(*((m.STAR12, "lines"), (m.BLOOM, "arcs"), (m.WEDGES, "lines"), (m.PETALS, "arcs"))[(i + k) % 4], color=(a, b)[i % 2], rotate=(242, 170)[i % 2], zoom=205)), lambda i: m.spec(m.STAR12, color=b, rotate=250, vmove=220)


def mirrors(a, b, k):
    """A cracked looking glass: diamonds and hourglasses flipping over."""
    return (lambda i: m.spec((m.DIAMOND, m.HOURGLASS, m.BOX, m.STAR4)[(i + k) % 4], color=(a, b)[i % 2], vflip=(215, 0)[i % 2], rotate=(64, 240)[i % 2], hmove=(230, 215)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=244, zoom=205)


def cut_outs(a, b, k):
    """Stencils: a triangle, a box, an octagon, rushing up and turning."""
    return (lambda i: m.spec((m.TRIANGLE, m.OCTAGON, m.BOX, m.PENTAGON)[(i + k) % 4], color=(a, b)[i % 2], size=(150, 70, 0, 110)[i % 4], rotate=(238, 168)[i % 2], hmove=(0, 236)[i % 2], zoom=200)), lambda i: m.spec(m.X, color=b, rotate=250, zoom=205)


def rolling_links(a, b, k):
    """Links of a chain rolling across the wall."""
    return (lambda i: m.spec((m.DASH_RING, m.RING, m.IRIS)[(i + k) % 3], "arcs", color=a, hmove=(247, 240)[i % 2], size=(90, 40, 0)[i % 3], rotate=(245, 165)[i % 2])), lambda i: m.spec(m.STAR5, color=b, rotate=246, hmove=222)


def corridor(a, b, k):
    """A corridor: one doorway after another, coming at you."""
    return (lambda i: m.spec(m.BOX, color=(a, b)[i % 2], size=(190, 120, 60, 0)[(i + k) % 4], zoom=225, rotate=64, vmove=(0, 205)[i % 2])), lambda i: m.spec(m.SIDES, color=b, rotate=64, hmove=246)


LISTS = {f.__name__: f for f in (slat_rattle, heraldry, aerosol, tail_eyes, paper_tear, feathers, mirrors, cut_outs, rolling_links, corridor)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _framed(points: list[list[int]], frame: str, color: str, k: int = 0) -> list[list[int]]:
    """What a picture is stuck or sprayed on: a torn scrap (verse 1); stencil corners, or paint that runs (verse 2); beams (a hook)."""
    if frame == "scrap":
        edges = ([[-318, -262], [-330, 40], [-300, 286], [40, 270], [322, 298], [306, 60], [330, -276], [250, -292], [170, -266], [90, -294], [0, -270], [-318, -262]],
                 [[-300, 280], [330, 262], [306, 150], [330, 60], [302, -40], [326, -150], [300, -290], [-326, -268], [-300, 280]],
                 [[-330, -280], [-296, 256], [-200, 290], [-110, 258], [-10, 292], [90, 262], [200, 292], [318, 270], [298, -262], [-330, -280]])
        return points + _lines([edges[k % 3]], color)
    if frame == "stencil":
        return points + _lines([[[sx * 236, sy * 326], [sx * 328, sy * 326], [sx * 328, sy * 236]] for sx in (-1, 1) for sy in (-1, 1)], color)
    if frame == "drips":
        return points + _lines([[[-330, 312], [330, 312]]], color) + drips((-300, -238, 214, 296), 312, color, k)
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 282, 336)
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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.78):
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
        size *= {"scrap": 0.84, "stencil": 0.92, "drips": 0.9, "rays": 0.88}.get(frame, 1)
        if said:
            top = icons.icon(name, k, colors, size * 0.68, 0, 104, **how)
            low = lettered(said, (colors[1],), 130, min(300, 62 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -214)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _framed(icons.icon(name, k, colors, size, **how), frame, colors[1 if frame != "scrap" else 0], int(n)), motion_, line, f"icon:{name}")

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
        kick, snare = LISTS[name](a, b, k)
        scenes = groove(kick, snare, n, beat, beats)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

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
        own = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_ or own, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.75)

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        points, motion_, how = the_title(k, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", SHORT if k else " ".join(FULL))

    def name(self, n: float, beat: float, k: int, line: int):
        points, motion_, how, which = the_name(k, self.room(bar(n, beat)))
        self.pic(n, beat, f"The chant: a name, {how}", points, motion_, line, f"name:{k}", which)

    def tail(self, n: float, beat: float, plumes: int) -> None:
        """The peacock from the front, that many feathers up, a colour each."""
        body, feathers = _pride(plumes)
        points = icons.render(body, ("white", "yellow"), 300, 0, -30)
        for i, f in enumerate(feathers):
            points += icons.render([(0, st) for st in f], (SIX[i % 6],), 300, 0, -30)
        self.pic(n, beat, f"The chant: the tail opens: {plumes} feathers", points, {8: 195 + 2 * plumes}, 43, f"tail:{plumes}")

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the kicks."""
        onsets = (0, .5, .75, 1, 1.5) if beats <= 2 else (0, .5, 1, 1.5, 2)
        scenes = struck(onsets, specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, V, Y = m.WHITE, m.VIOLET, m.GOLD


def _night(s: Score) -> None:
    """Bars 0-7, haze: a beam, two, the title; the drums come in and the shutter rattles; a can is shaken."""
    s.dark(-1.2, "dark")
    s.play(0, 0, [Scene("lines", m.LINE, 25.5, {"color": V, "rotate": 150, "vmove": 170})], "Haze: one violet beam, looking for a wall", "list:one_beam")
    s.play(1, 0, G.fit([m.spec(m.X, color=V, rotate=165, zoom=170), m.spec(m.X, color=W, rotate=160, zoom=170, vmove=170)], 4), "Haze: the note goes up: two beams, crossing", "list:two_beams")
    s.title(2, 2.4, 0, 1)
    s.drop(4, [m.spec(m.RAILS, color=W, vmove=246), m.spec(m.BARS, color=V, rotate=32, vmove=240), m.spec(m.RAILS, color=W, rotate=60, vmove=248), m.spec(m.BARS, color=V, rotate=32, size=50, vmove=244), m.spec(m.LINE, color=W, rotate=240)],
           "DROP: the drums: the shutter comes down")
    s.haze(4, 2, "ladder_climb", ("purple", "white"), "Haze: slats of light, rolling", None, {11: 200})
    s.beams(5, 0, "slat_rattle", V, W, 2, 1)
    s.haze(5, 2, "light_sheet_sweep", ("white", "purple"), "Haze: a sheet lifted and dropped", None)
    s.beams(6, 0, "aerosol", V, W, 2, 0)
    s.haze(6, 2, "laser_harp", ("purple", "white"), "Haze: bars of light in a window", None, {8: 175})
    s.rise(7, 0.6, 1.6, lambda i: m.spec((m.FAN5, m.WEDGES, m.STAR12)[min(2, i)], color=(V, W, Y)[i % 3], rotate=(20, 44, 240)[min(2, i)], hmove=(248, 236)[i % 2], zoom=210), "RISER: a can of paint, shaken")


def _pasted(s: Score) -> None:
    """Bars 8-15: verse 1. Paper: violet and white, each picture on a scrap."""
    s.drop(8, [m.spec(m.STAR12, color=W, rotate=242), m.spec(m.SHARDS, color=V, rotate=236, zoom=205), m.spec(m.ZIGZAG, color=W, hmove=248), m.spec(m.STAR8, color=V, rotate=246), m.spec(m.WEDGES, color=W, rotate=238, zoom=200)], "DROP: verse 1: paper torn off the wall")
    chain = icons.icon("linked_gem", 0, ("yellow", "white", "white"), 285)[:42] + art.shift(brand.knot("white", size=250, budget=42), dy=-140)
    s.pic(8, 2, "A chain of heavy links, the A-Knot hanging on it", chain, {8: 180}, 4, "logo:pendant")
    s.beams(9, 0, "paper_tear", V, W, 2, 0)
    s.icon(9, 2, "taped_snapshot", 0, PASTE, "A snapshot from years ago, torn and taped", 5, 285, {8: 178})
    s.icon(10, 0, "three_and_six", 0, PASTE, "Two dice: a three and a six", 6, 300, {7: 185}, "scrap")
    s.builtin(10.425)
    s.beams(11, 2, "corridor", V, W, 2, 0)
    s.icon(12, 0, "paper_query", 0, ("yellow", "white", "purple"), "A question mark, cut out", 8, 290, {11: 130}, "scrap")
    s.haze(12, 2, "searchlights", ("purple", "white"), "Haze: two beams look for the answer", 8, {8: 190})
    s.icon(13, 0, "low_knob", 1, PASTE, "The knob goes right down", 9, 290, {11: 150}, "scrap")
    s.icon(13, 2, "curler_neighbour", 1, PASTE_WARM, "The neighbour, in curlers, on the telephone", 9, 300, {11: 160})
    s.beams(14, 0, "mirrors", W, V, 2, 0)
    s.icon(14, 2, "chute_parcel", 0, PASTE_WARM, "A parcel comes down on a parachute", 10, 300, {8: 175})
    s.icon(15, 0.4, "tape_dispenser", 0, PASTE, "Sticky tape: that will hold it", 11, 290, {11: 150}, "scrap", word=True)


def _after_the_hole(s: Score) -> None:
    """Bars 16-19."""
    s.drop(16, [m.spec(m.VEE, color=W, hmove=248), m.spec(m.STAR5, color=V, rotate=246), m.spec(m.VEE, color=W, rotate=8, hmove=246), m.spec(m.BLADES, color=V, rotate=240, zoom=205), m.spec(m.STAR12, color=W, rotate=248)], "DROP: the 808 is back")
    s.icon(16, 2, "rocking_charger", 0, PASTE, "Back on the rocking horse", 12, 300, {11: 170})
    s.beams(17, 0, "rolling_links", V, W, 2, 0)
    s.icon(17, 2, "ribbon_seal", 1, ("white", "purple", "yellow"), "A letter, its wax seal snapped", 13, 290, {8: 185})
    s.icon(18, 0.3, "catwalk_chick", 0, ("yellow", "white", "purple"), "A chick in sunglasses on the catwalk", 14, 300, {8: 185})
    s.icon(18, 2.3, "fizzing_coupe", 1, PASTE_WARM, "A wide glass, fizzing", 15, 290, {8: 190}, "scrap")
    s.icon(19, 0.3, "gem_loupe", 1, PASTE, "A gem under the lens: the real thing", 16, 300, {8: 192})


def _first_hook(s: Score) -> None:
    """Bars 20-27: hook 1, and the arms go up on the chant."""
    s.drop(20, [m.spec(m.STAR12, color=Y, rotate=246), m.spec(m.X, color=V, rotate=240, zoom=205), m.spec(m.SUN, "arcs", color=Y, rotate=248), m.spec(m.CROSS, color=V, rotate=246, zoom=200), m.spec(m.WEDGES, color=W, rotate=242)], "DROP: hook 1: violet and acid yellow")
    s.title(20, 2, 1, 17)
    s.beams(21, 0, "tail_eyes", V, Y, 2, 0)
    s.icon(21, 2, "shut_peacock", 1, ("purple", "yellow", "white"), "The peacock takes a bow", 18, 300, {11: 185})
    s.icon(22, 0, "open_lid_mind", 0, ("white", "purple", "yellow"), "A head with its lid up, a sprig growing in it", 19, 295, {8: 180})
    s.logo(22, 2, "knot_viewfinder", ("white", "yellow"), {8: 190})
    s.haze(23, 0, "fan_swing", ("purple", "yellow"), "Haze: a fan thrown open", 20, {8: 200})
    s.icon(23, 2, "nine_of_ten", 0, ("yellow", "white", "purple"), "Ten lozenges, and one struck out", 20, 310, {7: 190})
    arms = ("the shield", "the shield gets its crown", "a feather each side, twice", "and a ribbon: the arms are up")
    for i in range(4):
        s.name(24 + i, 1, i, 21)
        s.icon(24 + i, 3, "stencil_arms", i, (("white", "yellow", "purple"), ("purple", "white", "yellow"), ("white", "purple", "yellow"), ("purple", "white", "yellow"))[i], f"The chant: {arms[i]}", 21, 300, {8: 176 + 5 * i})


def _sprayed(s: Score) -> None:
    """Bars 28-37: verse 2. Paint: yellow and white, stencil corners and drips."""
    s.builtin(28.25)
    s.beams(29, 1, "aerosol", Y, W, 1.7, 1)
    s.icon(29, 2.8, "asking_palms", 1, PAINT, "Two open palms, asking", 23, 290, {11: 200}, "drips")
    s.beams(30, 0.7, "heraldry", Y, W, 1.6, 0)
    s.icon(30, 2.5, "moonlit_camp", 0, PAINT_COOL, "A tent, a fire, a moon", 24, 290, {11: 165}, "stencil")
    s.icon(31, 0.4, "loudhailed_globe", 1, PAINT, "Telling the whole world", 25, 300, {8: 175})
    s.icon(31, 2.4, "belt_and_braces", 1, PAINT, "A belt and braces, to be safe", 25, 290, {11: 205}, "stencil")
    s.beams(32, 0.4, "cut_outs", W, Y, 1.8, 0)
    s.icon(32, 2.4, "pigeons_and_peacock", 0, PAINT, "Pigeons on a wire, and one of them is not", 26, 310, {11: 175})
    s.icon(33, 0.5, "strapped_high_shoe", 1, PAINT, "A high shoe, its straps undone", 27, 295, {8: 178})
    s.beams(33, 2.3, "paper_tear", Y, W, 1.6, 1)
    s.logo(34, 0, "knot_diamond", ("white", "yellow"), {8: 195})
    s.icon(34, 2, "laid_down_hand", 1, PAINT_COOL, "The winning hand, laid down", 28, 300, {8: 190})
    s.beams(35, 0, "mirrors", Y, W, 2, 1)
    s.icon(35, 2, "felled_skittle", 1, PAINT_COOL, "One skittle down", 29, 300, {8: 190})
    chevrons = [m.spec((m.VEE, m.VEE, m.STAIRS)[i % 3], color=(Y, W)[i % 2], rotate=(64, 0)[i % 2], vmove=(246, 0)[i == 4], zoom=(0, 215)[i == 4]) for i in range(4)] + [m.spec(m.STAR12, color=W, rotate=248), m.spec(m.VEE, color=Y, rotate=0, vmove=246)]
    s.play(36, 0, struck(STABS, chevrons, 4), "The 808 in five stabs: chevrons up, chevrons down", "list:stencil_stutter")
    s.icon(36, 2.8, "unhurried_snail", 0, PAINT, "A snail, taking its time", 31, 300, {11: 150}, word=True)
    s.icon(37, 0.7, "borrowed_coat", 0, PAINT_COOL, "Off they run, in a coat too big for them", 32, 310, {11: 210})


def _wet_paint(s: Score) -> None:
    """Bars 38-43: verse 2 after the hole."""
    s.drop(38, [m.spec(m.STAR12, color=Y, rotate=248), m.spec(m.SAW_RING, "arcs", color=W, rotate=246, zoom=205), m.spec(m.FAN5, color=Y, rotate=242, hmove=230), m.spec(m.SHARDS, color=W, rotate=248), m.spec(m.X, color=Y, rotate=250, zoom=205)], "DROP: the 808 is back again")
    s.icon(38, 2, "jewel_grin", 1, PAINT, "A grin with a gem in it", 33, 310, {11: 190}, word=True)
    s.beams(39, 0, "feathers", Y, W, 2, 0)
    s.icon(39, 2, "long_low_dog", 0, PAINT_COOL, "A long, low dog", 34, 310, {8: 190})
    s.haze(40, 0, "scissor_planes", ("yellow", "white"), "Haze: sheets of light like shears", 35, {8: 205})
    s.icon(40, 2, "muddy_tread", 0, PAINT, "A muddy footprint", 35, 300, {8: 180}, "drips")
    s.icon(41, 0.4, "single_stack", 1, PAINT, "A loudspeaker, its cone right out", 36, 300, {8: 190})
    s.icon(41, 2.4, "belt_pager", 0, PAINT_COOL, "A pager, buzzing", 36, 310, {7: 200})
    s.icon(42, 0.4, "sleeping_handset", 1, PAINT_COOL, "The telephone, put to sleep", 37, 290, {11: 125}, "stencil")
    s.beams(42, 2.3, "heraldry", W, Y, 1.7, 2)
    s.icon(43, 0.2, "beaked_helm", 0, ("white", "yellow", "purple"), "A helm with a feather in it, for a lord", 38, 300, {8: 172})


def _second_hook(s: Score) -> None:
    """Bars 44-47: hook 2: the title on the shutter; the mirror; a riser."""
    s.drop(44, [m.spec(m.RAILS, color=Y, vmove=249), m.spec(m.STAR12, color=V, rotate=246), m.spec(m.BARS, color=Y, rotate=32, vmove=247), m.spec(m.WEDGES, color=W, rotate=244, zoom=205), m.spec(m.STAR8, color=V, rotate=250)], "DROP: hook 2: the shutter comes down in yellow")
    s.title(44, 2, 2, 39)
    s.beams(45, 0, "tail_eyes", Y, V, 2, 1)
    s.icon(45, 2, "shut_peacock", 2, ("purple", "yellow", "white"), "The peacock finds a mirror", 40, 310, {8: 185})
    s.icon(46, 0, "open_lid_mind", 1, ("white", "purple", "yellow"), "The same head, in flower", 41, 295, {8: 195})
    s.haze(46, 2, "sunburst_breathe", ("yellow", "purple"), "Haze: a sunburst", 41, {8: 205})
    s.rise(47, 0.5, 1.7, lambda i: m.spec((m.STAR8, m.STAR12, m.WEDGES)[min(2, i)], color=(V, Y, W)[i % 3], rotate=(236, 246, 250)[min(2, i)], zoom=215), "RISER: feathers, shaken")


def _the_tail(s: Score) -> None:
    """Bars 48-51: the peak and the only rainbow. The tail opens on the chant."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(48, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[1], rotate=240, zoom=205), m.spec(m.WEDGES, color=six[2], rotate=246), m.spec(m.SUN, "arcs", color=six[3], rotate=250), m.spec(m.STAR8, color=six[5], rotate=248, zoom=205)],
           "PEAK: every colour at once", 2.6)
    s.tail(48, 3, 3)
    s.name(49, 1, 4, 43)
    s.beams(49, 3, "feathers", W, W, 2, 1)
    s.tail(50, 1, 5)
    s.logo(50, 3, "knot_rainbow", SIX, {8: 205})
    s.beams(51, 1, "mirrors", W, W, 2, 2)
    s.tail(51, 3, 9)


def _signed(s: Score) -> None:
    """Bar 52: dark as the last 808 is cut; then, in the quiet, the finished arms and the name."""
    s.rainbow = False
    s.dark(bar(*STOP), "dark as the last note is cut")
    arms = icons.icon("stencil_arms", 3, ("purple", "white", "yellow"), 205, 0, 118)
    s.pic(53, 1.2, f"Credit: the finished arms, signed {MAKER}", arms + lettered(MAKER, ("yellow",), 120, 316, 150 - len(arms), 0, -226), {11: 105}, None, "credit", f"{MAKER}", least=0.7)
    s.dark(LIGHTS_OUT, "dark")


PARTS = (_night, _pasted, _after_the_hole, _first_hook, _sprayed, _wet_paint, _second_hook, _the_tail, _signed)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 230, cols: int = 7) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)                       # noqa: E731
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:28]}", fill=(200, 200, 200))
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
