"""way back, Travis Scott: a home film run backwards, all the way to a kid with a basketball.

    .venv/bin/python -m shows.tracks.way_back             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.way_back --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.way_back --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.way_back --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (272.501 s decoded, the row's own length). It is two songs, so there are two grids.
  Tempo    Up to the beat switch combs over the low end, the claps and the hats all fit 85.5 BPM; after it all of them fit 118.0. (The beat
           tracker said 118.03 for the whole file: true of the second half only.)
  Bar one  0.025 s, so bar n starts at 0.025 + 2.8070 n up to bar 44. The proof: claps on beats 1 and 3 of every verse bar (counting from
           0), the drums and the bass entering on bar 16 (44.94 s), the loop starting over on each bar line of the intro.
  Switch   Bar 44, 123.53 s: the first new bass note falls on the old grid's bar line. From there bar 44 + m starts at 123.53 + 2.0339 m.
  Drums 1  Bars 16-31, the same bar every time: kicks on 0, 1.5, 1.75, 2.5, 3.25, claps on 1 and 3. That is KICKS and CLAPS. In bar 24 they
           stop, and come back a beat EARLY, on beat 3 (69.50 s), not on the bar line: so does the drop.
  Bass 2   Eighteen turns of one four-bar phrase, a note on beats 0, 4, 6, 7, 8, 10, 12 and 14 of the sixteen: BASS. Before bars 60, 68, 84,
           92 and 108 it slides down and leaves a hole of about a beat and a half.
  Loudness Bars 92-99 are the hush of the second half (4 dB down); bar 100 jumps 5 dB, to the loudest bars after the switch: PEAK. The band
           stops dead on bar 116 (269.97 s); one note echoes at 270.4, 270.9 and 271.5 s.
  Voice    Read off spectrograms, line by line; the timings that come with the lyrics page run 0.3-1.2 s early in most places. The sung title in
           the hooks is a glide up to a held note: on beats 1.53, 1.74 and 1.66 of bars 4-6 and 1.58, 1.73 and 1.67 of bars 32-34. In bars
           82-85 it starts on beat 1. A rapped line's first word is good to about half a beat, a word inside it is an estimate.

  bars     what is heard                       what is seen
  0-3      three calls over a loop             the rule: at each call the ball goes back one step, out of the net, off the rim, up
  4-7      the hook, no drums; a whistle       AMBER. The title three ways; the ball nearer the hand; film leader counting UP; the lamp comes on
  8-15     a chant about not sleeping          the kid's bedroom: bed, a rack of balls losing one a line, a desk of drawings. RISER
  16-24    DROP 1, verse 1                     amber and white: whatever is rapped, as its toy: a rocking bull, a wind-up truck
  24-31    DROP, a beat early                  the toys go on: paper plane, piggy bank, wooden train, a cot; then the kid alone
  32-35    the hook again                      the title three more ways, the ball in the hands
  36-43    the chant again                     VIOLET, night: footprints walking backwards between the lines
  44-51    DROP: the beat switch               the film snaps; footprints, one a bass note; then HAZE, a beam a bass note
  52-59    pads, then a synth                  the calendar flips (built-in); a crayon draws by itself. RISER
  60-67    DROP, four calls                    an old television, and what is on it. RISER
  68-75    DROP, verse 2, dry                  violet and white: moon on a string, camera, newspaper boat, a waterfall going up, medals
  76-85    sung, softer; the title four times  a castle that climbs into a tree; the title down a corridor, further back at every call
  86-91    the band alone                      a horse gallops (built-in), the rocking bull wakes up
  92-99    the hush                            HAZE ONLY, eight bars: one sheet, then more, on the bass. RISER
  100-107  DROP, the loudest bars              PEAK, THE ONLY RAINBOW: every crayon in the box, and all the drawings dance
  108-115  DROP, a lead line cries over it     AMBER AND VIOLET: the whole shot, backwards, a step a bass note, into the kid's arms. Credits
  116-117  three echoes of one note            dark; the ball; dark

THE MOTIF is the shot played backwards: `unshot_ball` 0, 1, 2 in the intro, 3 in the first hook, 4 in the second, and all of it in bars 108-111.
THE LEAD is a kid drawn by a kid: round head, flat cap on backwards. Older pictures come first; by the end the kid is hugging the ball.
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints the title twelve ways. In bars 82-85 it stands in a corridor of frames and gets smaller.
COLOUR: amber (yellow, a little red) is now, violet (purple, blue) is then, white is the pencil. Three at most, but for PEAK to CALM: crayons.
TYPE: Futural leaning BACKWARDS by a fifth. Letters only ever bend: a word that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets four plain words through by digest. Pictures and times are the same without it.
Lines about weapons, pills, a scandal or a real person get a rack of balls, a desk, a cup with a straw, a paper boat, a carton of juice. No size
pulse anywhere, nothing scrolls but bare beams.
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

TITLE = "way back"
ARTIST = "Travis Scott"
AUDIO = "music/way-back.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "way-back-lyrics.txt"
DURATION = 272.501

BPM, BAR0 = 85.5, 0.025                       # up to the beat switch
BEAT, BAR = 60 / BPM, 240 / BPM                # for the preview tool, whose bar counter so runs slow after the switch
BPM2, SWITCH = 118.0, 44                      # from that bar on
BAR2 = 123.53
STOP, END = 116, 118                          # the band stops on this bar line; bar 118 is past the end of the file
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop

SECTIONS = ((0, "three calls"), (4, "hook 1"), (8, "chant 1"), (16, "drop 1: verse 1"), (24.75, "drop: the toys go on"), (32, "hook 2"), (36, "chant 2: night"),
            (44, "beat switch"), (48, "haze on the bass"), (52, "the crayon"), (60, "drop: television"), (68, "drop: verse 2"), (76, "sung: the castle"),
            (82, "the title, four times"), (86, "the band alone"), (92, "the hush: haze"), (100, "RAINBOW"), (108, "drop: the shot, backwards"), (112, "credits"), (116, "echoes"))
DROPS = (16, 24.75, 44, 60, 68, 100, 108)
PEAK, CALM = 100, 108                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("way-back")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {52: ("prog:animation_a:12", 7), 88: ("prog:animation_a:7", 7)}         # bar: (a calendar flipping / a galloping horse, how many beats)
WORD, MAKER = "WAY BACK", "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

AMBER, DUSK, NIGHT, PENCIL = ("yellow", "white", "red"), ("yellow", "purple", "white"), ("purple", "white", "yellow"), ("white", "yellow", "purple")


def beat_at(n: float) -> float:
    """Seconds a beat lasts in bar n."""
    return 60 / (BPM if n < SWITCH else BPM2)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return (BAR0 if n < SWITCH else BAR2) + (4 * (n if n < SWITCH else n - SWITCH) + beat) * beat_at(n)


def bar_of(t: float) -> float:
    """The bar (and a fraction) at a time in the song."""
    return (t - BAR0) / (4 * beat_at(0)) if t < BAR2 - 1e-6 else SWITCH + (t - BAR2) / (4 * beat_at(SWITCH))


def where(t: float) -> str:
    """'bar 43.2  chant 2: night' for a time in the song."""
    b = bar_of(t)
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 1.5), (1, 1.5), (2, 1.5), (3, 1.6),
          (3, 3.4), (4, 2.6), (5, 2.8),
          (8, 0.1), (9, 1.0), (10, 0.1), (11, 0.0), (12, 0.0), (13, 1.0), (14, 0.0), (15, 0.0), (15, 3.4),
          (16, 0.5), (17, 0.8), (18, 0.8), (19, 0.8), (20, 0.5), (21, 0.6), (22, 0.6), (23, 0.6), (25, 1.1),
          (26, 0.8), (28, 0.6), (29, 0.6), (30, 0.6), (31, 0.4),
          (31, 3.4), (32, 2.6), (33, 2.8),
          (36, 0.1), (37, 1.0), (38, 0.1), (39, 0.0), (40, 0.0), (41, 1.0), (42, 0.0), (43, 0.0), (43, 2.3),
          (60, 0.45), (62, 0.45), (64, 0.45), (66, 0.45),
          (68, 0.4), (69, 1.0), (70, 0.2), (71, 0.0), (72, 1.0), (73, 0.0), (74, 0.4), (74, 3.4), (75, 1.8),
          (76, 0.5), (77, 0.2), (78, 0.1), (79, 0.1), (80, 0.1),
          (81, 1.0), (82, 1.0), (83, 1.0), (84, 1.0), (85, 1.0))
SUNG = {4: 1.53, 5: 1.74, 6: 1.66, 32: 1.58, 33: 1.73, 34: 1.67, 82: 1.0, 83: 1.0, 84: 2.1, 85: 1.0}     # bar: the beat the title is whole on

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {16: (1, "e83664255c69"), 47: (4, "9e78b43ea00e"), 56: (4, "913a53d7df2f"), 48: (5, "89e8b9518d92")}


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
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(int(s.bar), s.bar % 1 * 4):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _dot(x: float, y: float, r: float = 3) -> list:
    return [[x - r, y], [x, y + r], [x + r, y], [x, y - r], [x - r, y]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _ball(x: float, y: float, r: float, turn: float = 0, role: int = 1) -> list:
    """The basketball: a circle and two seams."""
    a, b = _ray(x, y, turn, -r, r), _ray(x, y, turn + 90, -r, r)
    return [(role, _arc(x, y, r, r, 90, 450, 9)), (role, a), (role, [b[0], [x + r * .35 * math.cos(math.radians(turn)), y + r * .35 * math.sin(math.radians(turn))], b[1]])]


def _back(x: float, y: float, s: float = 12, role: int = 2) -> list:
    """The two chevrons of a rewind button."""
    return [(role, [[x + d + s, y + s], [x + d, y], [x + d + s, y - s]]) for d in (0, s * 1.2)]


def _kid(x: float, y: float, s: float = 1.0, arms: tuple = ((-26, -8), (26, -8)), legs: tuple = ((-14, -58), (14, -58)), face: int = 1, role: int = 0) -> list:
    """The kid, a child's own drawing: a round head, a flat cap on backwards, sticks for the rest. (x, y) is the chest; face 1 looks right."""
    at = lambda pts: [[x + s * px, y + s * py] for px, py in pts]                                   # noqa: E731
    out = [(role, at(_arc(0, 34, 17, 17, 180, 540, 8))), (role, at([(face * 18, 40), (face * 12, 54), (-face * 12, 54), (-face * 18, 40), (-face * 36, 37)])), (role, at([(0, 17), (0, -22)]))]
    out += [(role, at([(0, 10), *(a if isinstance(a[0], tuple) else (a,))])) for a in arms]
    return out + [(role, at([(0, -22), *(a if isinstance(a[0], tuple) else (a,))])) for a in legs]


def _unshot(k: int = 0) -> list:
    """The shot, played backwards: 0 up out of the net, 1 off the rim, 2 the top of its arc, 3 coming down to the fingers, 4 in the hands, 5 under the hand, bouncing."""
    k %= 6
    bx, by = ((66, 0), (66, 64), (8, 96), (-46, 58), (-50, 26), (-34, -76))[k]
    out = [(1, _arc(bx, by, 13, 13, 90, 450, 8)), (1, _ray(bx, by, 40 * k, -13, 13))]          # first, so that it is up the longest
    kid = _kid(-74, -34, 0.92, {4: ((22, 12), (20, 24)), 5: ((26, -22), (-18, -12))}.get(k, ((14, 46), (30, 42))), ((-14, -58), (14, -58)))
    out += kid + [(0, _rect(4, 30, 94, 52)), (0, [[98, 30], [98, -92]]), (2, [[46, 36], [86, 36]]), (2, [[48, 36], [55, 8], [77, 8], [84, 36]])]
    if k < 4:                                      # the way it still has to go, back to the hand
        path = [(-40, 40), (-26, 66), (-4, 86), (22, 92), (46, 82), (62, 62)][:(6, 5, 3, 0)[k]]
        out += [(2, [[a, b], [a + 7, b + 6 - 3 * i]]) for i, (a, b) in enumerate(path[:-1])]
    return out + _back(-14 if k != 5 else 20, -20, 13)


def _filmreel(k: int = 0) -> list:
    """A film reel: 0 full, its tail still out, 1 wound back a third of a turn, the tail nearly in, 2 turning faster."""
    k %= 3
    out = [(0, _arc(-10, 12, 78, 78, 0, 360, 16)), (0, _arc(-10, 12, 12, 12, 0, 360, 6))]
    out += [(1, _arc(-10 + 44 * math.cos(t), 12 + 44 * math.sin(t), 17, 17, 0, 360, 6)) for t in (math.radians(120 * i + 40 * k + 10) for i in range(3))]
    x = (102, 62, 82)[k]
    tail = [(2, [[-10, -66], [x, -66 - 6 * k]]), (2, [[-10, -90], [x, -90 - 6 * k]]), (2, [[x, -66 - 6 * k], [x, -90 - 6 * k]])]
    return out + tail + [(2, [[a, -73], [a, -83]]) for a in range(10, x - 6, 22)]


def _uprain(k: int = 0) -> list:
    """An umbrella and rain that falls upwards; then it blows inside out."""
    k %= 2
    dome = _arc(0, 4, 74, 62, 180, 0, 9) if not k else [[-78, 62], [-52, 28], [-20, 10], [0, 6], [20, 10], [52, 28], [78, 62]]
    rim = [[-74, 4], [-50, 14], [-25, 4], [0, 14], [25, 4], [50, 14], [74, 4]] if not k else [[-78, 62], [-40, 50], [0, 62], [40, 50], [78, 62]]
    out = [(0, dome), (0, rim), (0, [[0, 14 if not k else 6], [0, -74], [-8, -86], [-22, -84], [-24, -72]])]
    for x, y in (((-84, -40), (-48, -62), (40, -58), (80, -34), (-90, 60), (88, 66)) if not k else ((-88, -16), (-50, -40), (36, -36), (78, -8), (-20, 82), (24, 88))):
        out += [(1, [[x, y - 14], [x, y + 10]]), (1, [[x - 6, y + 3], [x, y + 11], [x + 6, y + 3]])]
    return out


def _papermask(k: int = 0) -> list:
    """A smiling paper mask on a stick; then it is taken off, and the kid behind it is not smiling."""
    def mask(x, y, s, turn):
        face = [(1, _arc(0, 0, 46, 58, 0, 360, 12)), (1, _arc(0, -10, 26, 24, 200, 340, 5)), *[(1, _arc(a * 18, 16, 9, 7, 0, 360, 5)) for a in (-1, 1)], (1, [[0, -58], [0, -112]])]
        return _all(face, scale=s, turn=turn, dx=x, dy=y)
    if not k % 2:
        return mask(0, 22, 1.05, 0) + [(0, [[-60, 52], [-48, 94], [48, 94], [60, 52]]), (0, [[-60, 52], [-92, 46]]), (2, [[-14, -86], [-30, -98], [-40, -90]])]
    out = [(0, _arc(-34, 14, 50, 52, 90, 450, 12)), (0, [[-86, 28], [-72, 70], [4, 70], [18, 28]]), (0, [[-84, 26], [-102, 20]]), (0, _arc(-34, -26, 18, 10, 30, 150, 4))]
    return out + [(0, _dot(-34 + a * 18, 20, 4)) for a in (-1, 1)] + mask(66, 0, 0.62, -22)


def _lanes(k: int = 0) -> list:
    """Two toy cars on a road, seen from above: side by side, then each in the other's lane."""
    k %= 2
    out = [(0, [[s * 72, -98], [s * 72, 98]]) for s in (-1, 1)] + [(0, [[0, y], [0, y + 26]]) for y in (-96, -46, 4, 54)]

    def car(x, y, turn, role):
        body = [[-19, -36], [-22, 14], [-14, 38], [14, 38], [22, 14], [19, -36], [-19, -36]]
        return _all([(role, body), (role, [[-16, 12], [-10, 22], [10, 22], [16, 12], [-16, 12]]), (role, [[-14, -20], [14, -20]])], turn=turn, dx=x, dy=y)
    if not k:
        return out + car(-36, 34, 0, 1) + car(36, -36, 0, 2) + [(1, [[-36, -18], [-30, -44], [4, -62]]), (1, [[-10, -66], [4, -62], [-4, -50]])]
    return out + car(28, 40, 22, 1) + car(-28, -36, 22, 2) + [(1, [[-6, 84], [-40, 66], [-46, 40]]), (1, [[-54, 52], [-46, 40], [-36, 50]])]


def _pals(k: int = 0) -> list:
    """Two kids hand in hand; then far off down the road, smaller, still hand in hand."""
    if not k % 2:
        return _kid(-40, 8, 1.15, ((-26, 4), (34, -10)), face=1) + _kid(40, 0, 1.0, ((-40, -4), (24, 20)), face=-1, role=1) + [(2, [[-90, -72], [90, -72]]), (2, [[-84, 76], [-74, 86], [-64, 76]])]
    out = _kid(-22, 22, 0.55, ((-22, 8), (38, -8))) + _kid(20, 20, 0.5, ((-42, -8), (22, 22)), face=-1, role=1)
    return out + [(2, [[-96, -92], [-34, -10]]), (2, [[96, -92], [34, -10]]), *[(2, [[0, y], [0, y + h]]) for y, h in ((-90, 26), (-50, 16), (-24, 8))], (2, _arc(0, 58, 60, 34, 150, 30, 5))]


def _bed(k: int = 0) -> list:
    """The kid in bed: 0 wide awake, 1 asleep, arms round the ball, 2 dreaming of a hoop."""
    k %= 3
    out = [(0, [[-96, 40], [-96, -70]]), (0, [[-96, -44], [96, -44], [96, -70]]), (0, [[96, -44], [96, -4]]), (2, [[-44, -44], [-40, -12], [0, 4], [60, -4], [94, -18]]), (2, [[-94, -44], [-90, -24], [-50, -22]]),
           (0, _arc(-66, 0, 21, 21, 270, 630, 9))]
    if k == 0:
        return out + [(1, _arc(-66 + a * 8, 4, 7, 8, 0, 360, 6)) for a in (-1, 1)] + [(1, _dot(-66 + a * 8, 4, 2)) for a in (-1, 1)] + [(1, [[-72, -11], [-60, -11]]), (2, _rect(20, 13, 62, 52)), (2, [[54, 58], [54, 46]]), (2, [[66, 58], [70, 58], [70, 46]])]
    out += [(1, [[-66 + a * 8 - 4, 3], [-66 + a * 8, -1], [-66 + a * 8 + 4, 3]]) for a in (-1, 1)]
    if k == 1:
        return out + _ball(-20, 20, 18, 20) + [(2, [[x, y + r], [x + r, y + r], [x, y], [x + r, y]]) for x, y, r in ((-40, 48, 12), (-20, 66, 16), (6, 86, 20))]
    return out + [(2, _arc(-48, 34, 4, 4, 0, 360, 4)), (2, _arc(-34, 50, 7, 7, 0, 360, 5)), (1, [[14, 40], [-6, 56], [4, 82], [32, 96], [66, 92], [92, 76], [90, 50], [66, 38], [14, 40]]), (1, [[34, 66], [62, 66]]), (1, [[38, 66], [42, 48], [54, 48], [58, 66]]), (1, _arc(48, 80, 7, 7, 0, 360, 5))]


def _house(k: int = 0) -> list:
    """A house the way a child draws it, its smoke curling back down the chimney; then the door is open."""
    k %= 2
    out = [(0, [[-60, -84], [-60, 4], [44, 4], [44, -84], [-60, -84]]), (1, [[-74, 4], [-8, 62], [58, 4], [-74, 4]]), (1, [[18, 40], [18, 66], [34, 66], [34, 26]]), (2, _rect(12, 12, -36, -30)), (2, [[-36, -18], [-36, -42]]), (2, [[-48, -30], [-24, -30]])]
    curl = [[p[0] + 48, p[1] + 86] for p in icons._coil(1.2, 3, 16, 7, 180)]
    if not k:
        return out + [(0, [[2, -84], [2, -36], [28, -36], [28, -84]]), (2, curl), (2, [[34, 78], [26, 70], [20, 80]]), (2, _dot(22, -60, 2))]
    return out + [(0, [[2, -84], [2, -36], [28, -36], [28, -84]]), (0, [[28, -36], [52, -46], [52, -96], [28, -84]]), (1, _arc(-78, 78, 17, 17, 0, 360, 7)), *[(1, _ray(-78, 78, d, 24, 36)) for d in (0, 300, 240)], (2, [[15, -84], [15, -64]]), (2, _arc(15, -56, 7, 7, 0, 360, 5))]


def _rack(k: int = 0) -> list:
    """A rack of basketballs, one fewer on it each time: 0 six, 1 five, 2 four."""
    out = [(0, [[s * 88, 70], [s * 88, -84]]) for s in (-1, 1)] + [(0, [[-88, y], [88, y]]) for y in (0, -66)] + [(0, [[s * 88 - 8, -84], [s * 88 + 8, -84]]) for s in (-1, 1)]
    spots = [(-54, 20), (0, 20), (54, 20), (-54, -46), (0, -46), (54, -46)]
    for i, (x, y) in enumerate(spots[k % 3:]):
        out += [(1, _arc(x, y, 19, 19, 90, 450, 6)), (1, _ray(x, y, 20 + 50 * i, -19, 19))]
    return out + (_back(-60, 56, 11) if k % 3 else [])


def _desk(k: int = 0) -> list:
    """A desk with one drawer out, drawings in it; then the drawings are out and flying."""
    k %= 2
    out = [(0, [[-96, 14], [96, 14], [96, 4], [-96, 4], [-96, 14]]), (0, [[-86, 4], [-86, -88]]), (0, [[86, 4], [86, -88]]), (0, [[18, 4], [18, -52], [86, -52]]), (0, [[18, -24], [86, -24]]), (0, _dot(52, -38, 4))]
    drawer = [(1, [[10, -24], [2, -8], [74, -8], [86, -24]]), (1, [[10, -24], [10, 0]])]

    def sheet(x, y, s, turn, sun):
        inside = [(2, _arc(8, 10, 8, 8, 0, 360, 5)), (2, [[-18, -14], [-6, -2], [6, -14]])] if sun else [(2, [[-14, -12], [-14, 4], [0, 14], [14, 4], [14, -12]])]
        return _all([(1, _rect(24, 30)), *inside], scale=s, turn=turn, dx=x, dy=y)
    if not k:
        return out + drawer + sheet(-40, 48, 0.95, 8, True) + [(2, [[30, -8], [36, 8]]), (2, [[52, -8], [58, 10]])]
    return out + drawer + sheet(-62, 56, 0.9, 24, True) + sheet(2, 62, 0.9, -14, False) + sheet(64, 50, 0.8, 20, True)


def _dolls(k: int = 0) -> list:
    """A chain of paper dolls: three, hand in hand; then half folded away again."""
    def doll(x, s=1.0, w=1.0):
        out = [(0, [[x + w * px, s * py] for px, py in ((-34, 12), (-10, 18), (10, 18), (34, 12))]), (0, [[x + w * px, s * py] for px, py in ((-10, 18), (-22, -46), (22, -46), (10, 18))]), (1, _arc(x, s * 38, 15 * w, 17, 270, 630, 6))]
        return out + [(0, [[x + a * w * 10, -46 * s], [x + a * w * 10, -72 * s]]) for a in (-1, 1)]
    if not k % 2:
        return doll(-66) + doll(2) + doll(70) + [(2, [[x - 8, -4], [x, -14], [x + 8, -4]]) for x in (-66, 2, 70)]
    fold = [(2, [[30 + 12 * i, (50, 42)[i % 2]] for i in range(6)]), (2, [[30 + 12 * i, (-72, -64)[i % 2]] for i in range(6)]), *[(2, [[30 + 12 * i, (50, 42)[i % 2]], [30 + 12 * i, (-72, -64)[i % 2]]]) for i in range(6)]]
    return doll(-62) + doll(6, 1.0, 0.8) + fold


def _sheep(k: int = 0) -> list:
    """Counting sheep, the wrong way: over the fence tail first, then landed on the side it came from."""
    k %= 2
    fence = [(0, [[x, -88], [x, -18]]) for x in (-24, 24)] + [(0, [[-44, y], [44, y]]) for y in (-34, -62)] + [(0, [[-100, -88], [100, -88]])]
    wool = [[-36, 0], [-38, 18], [-22, 28], [-6, 24], [8, 32], [24, 24], [36, 12], [30, -8], [12, -16], [-6, -12], [-22, -16], [-36, 0]]
    sheep = [(1, wool), (1, [[34, 14], [48, 20], [60, 8], [56, -6], [36, -2]]), (1, [[36, 18], [28, 8]]), *[(1, [[x, -14], [x + dx, -34]]) for x, dx in (((-24, -14), (-12, -12), (12, 12), (24, 14)) if not k else ((-24, 0), (-10, 0), (12, 0), (24, 0)))], (2, _dot(48, 8, 2))]
    placed = _all(sheep, dx=0, dy=42, turn=10) if not k else _all(sheep, scale=0.8, dx=-64, dy=-58)
    return fence + placed + (_back(66, 56, 11) if not k else [(2, [[-60, 10], [-40, 30], [-10, 34]]), (2, [[-48, 6], [-60, 10], [-56, 22]])])


def _trike(k: int = 0) -> list:
    """The kid on a tricycle, pedalling backwards."""
    k %= 2
    a = (0, 60)[k]
    out = [(1, _arc(46, -52, 32, 32, 0, 360, 11)), (1, _arc(-46, -66, 18, 18, 0, 360, 8)), (0, [[46, -52], [36, 6], [20, 16]]), (0, [[36, -6], [-10, -34], [-46, -66]]), (0, [[-26, -26], [2, -26]]), (1, _ray(46, -52, 30 + a, -30, 30)), (1, _ray(46, -52, 120 + a, -30, 30))]
    foot = ((52, -44), (42, -62))[k]
    out += _kid(-12, 16, 0.95, (((16, 2), (34, 0)),), (((26, -30), ((foot[0] + 12) / 0.95, (foot[1] - 16) / 0.95)),), face=1)
    return out + [(2, [[72 + 4 * k, y], [98 + 4 * k, y]]) for y in (30, 8, -14)]


def _cup(k: int = 0) -> list:
    """A winner's cup; then the kid holding it up."""
    cup = [(1, [[-40, 60], [-34, 10], [-14, -14], [-6, -20], [-6, -44], [6, -44], [6, -20], [14, -14], [34, 10], [40, 60], [-40, 60]]), (1, [[-38, 46], [-66, 46], [-62, 14], [-30, 2]]), (1, [[38, 46], [66, 46], [62, 14], [30, 2]]), (1, [[-28, -44], [28, -44], [34, -68], [-34, -68], [-28, -44]])]
    if not k % 2:
        star = [[r * math.cos(t), 28 + r * math.sin(t)] for t, r in ((math.pi / 2 + math.pi * i / 5, (18, 8)[i % 2]) for i in range(11))]
        return cup + [(0, star), *[(2, _ray(0, 20, d, 84, 100)) for d in (40, 65, 90, 115, 140)]]
    return _kid(0, -30, 1.05, ((-28, 58), (28, 58)), ((-18, -58), (18, -58))) + _all(cup, scale=0.52, dy=70) + [(2, [[x, y], [x + 7, y + 9]]) for x, y in ((-84, 70), (-60, 34), (54, 36), (80, 66), (-88, 4), (84, 4))]


def _swing(k: int = 0) -> list:
    """The kid on a swing: high at the back, then low and on the way up in front."""
    k %= 2
    a = (-34, 24)[k]
    sx, sy = 104 * math.sin(math.radians(a)), 78 - 104 * math.cos(math.radians(a))
    out = [(0, [[-96, -92], [-70, 78], [70, 78], [96, -92]]), (0, [[-44, -92], [-70, 78], [-70, 78]]), (0, [[44, -92], [70, 78]])]
    out += [(1, [[-9, 78], [sx - 9, sy]]), (1, [[9, 78], [sx + 9, sy]]), (1, [[sx - 16, sy], [sx + 16, sy]])]
    kid = _kid(0, 0, 0.7, ((14, 14),), (((22, -20), ((40, -4), (20, -46))[k]),))
    return out + _all(kid, turn=a * 0.7, dx=sx, dy=sy + 18) + [(2, _arc(0, 78, 122, 122, 270 + a + d, 270 + a + d + 12, 2)) for d in ((22, 44) if not k else (-22, -44))]


def _shade(k: int = 0) -> list:
    """The kid in the shade of a tree; then the sun has gone back the other way, and the shade with it."""
    s = (1, -1)[k % 2]
    crown = [[-44, 6], [-58, 26], [-46, 50], [-22, 56], [-4, 76], [24, 70], [40, 50], [58, 34], [50, 10], [22, 2], [-10, -4], [-44, 6]]
    out = [(0, crown), (0, [[-12, -2], [-8, -40], [-18, -74]]), (0, [[12, 0], [10, -40], [20, -74]]), (1, _arc(s * 80, 78, 17, 17, 0, 360, 8)), *[(1, _ray(s * 80, 78, d + (0 if s > 0 else 60), 24, 38)) for d in (170, 200, 230, 260, 290)]]
    out += [(2, _arc(-s * 56, -76, 42, 11, 0, 360, 9))]
    return out + _kid(-s * 54, -44, 0.6, ((-14, -20), (16, -18)), (((s * 18, -30), (s * 26, -52)),), face=s)


def _pennant(k: int = 0) -> list:
    """A school pennant with a star on it, blowing one way and then the other."""
    s = (1, -1)[k % 2]
    star = [[s * (-34 + r * math.cos(t)), 26 + r * math.sin(t)] for t, r in ((math.pi / 2 + math.pi * i / 5, (24, 10)[i % 2]) for i in range(11))]
    return [(0, [[-s * 78, 82], [-s * 78, -94]]), (0, _arc(-s * 78, 88, 6, 6, 0, 360, 5)), (0, [[-s * 78, 74], [-s * 20, 62], [s * 30, 44], [s * 96, 24], [s * 30, 6], [-s * 20, -8], [-s * 78, -20], [-s * 78, 74]]), (1, star),
            (2, [[s * 14, 40], [s * 52, 28]]), (2, [[s * 14, 14], [s * 52, 22]]), (2, [[-s * 64, 70], [-s * 64, -16]]), *[(2, [[-s * 100 + s * d, y], [-s * 88 + s * d, y - 4]]) for d, y in ((40, -44), (80, -56), (130, -34))]]


def _oldclock(k: int = 0) -> list:
    """A clock running backwards: 0 five past, 1 five to, 2 twenty to."""
    k %= 3
    out = [(0, _arc(0, 0, 62, 62, 0, 360, 16)), *[(0, _ray(0, 0, d, 50, 60)) for d in (0, 90, 180, 270)], (1, _ray(0, 0, (60, 120, 210)[k], 0, 46)), (1, _ray(0, 0, (92, 86, 78)[k], 0, 30)), (0, _dot(0, 0, 4))]
    a = 60 + 40 * k
    end = _ray(0, 0, a + 200, 0, 84)[1]
    barbs = [_ray(*end, a + 110 + d, 0, 18)[1] for d in (-32, 32)]
    return out + [(2, _arc(0, 0, 84, 84, a, a + 200, 11)), (2, [barbs[0], end, barbs[1]])]


def _bell(k: int = 0) -> list:
    """The bell at the side of the ring: the hammer back, then the ding."""
    k %= 2
    out = [(1, _arc(-14, -10, 54, 54, 0, 360, 14)), (1, _arc(-14, -10, 16, 16, 0, 360, 7)), (0, [[-86, -72], [58, -72], [58, -88], [-86, -88], [-86, -72]])]
    hammer = _all([(0, [[0, -46], [0, 10]]), (0, _rect(17, 10, 0, 20))], turn=(-38, 8)[k], dx=(84, 62)[k], dy=(20, 0)[k])
    return out + hammer + ([(2, _ray(-14, -10, d, 66, 92)) for d in (40, 70, 100, 130, 160)] if k else [(2, _arc(70, 24, 44, 44, 60, 110, 4)), (2, [[40, 58], [54, 66], [58, 54]])])


def _treasure(k: int = 0) -> list:
    """A treasure map, its trail read from the cross back to the start; then most of the trail is gone."""
    k %= 2
    out = [(0, [[-92, 60], [-60, 70], [-30, 60], [0, 70], [30, 60], [60, 70], [92, 60], [92, -64], [60, -74], [30, -64], [0, -74], [-30, -64], [-60, -74], [-92, -64], [-92, 60]]), (1, [[48, 40], [70, 18]]), (1, [[70, 40], [48, 18]])]
    trail = [(36, 18), (18, 4), (-2, 8), (-20, -6), (-34, -26), (-52, -36)]
    out += [(2, [[x, y], [x - 9, y - 7]]) for x, y in (trail if not k else trail[4:])]
    if k:
        return out + _back(-6, 8, 15) + [(2, _arc(-70, -42, 9, 9, 0, 360, 6))]
    return out + [(2, _arc(-70, -42, 9, 9, 0, 360, 6)), (0, [[-66, 20], [-50, 48], [-34, 20], [-66, 20]]), (0, [[-50, 20], [-50, 8]]), (0, [[22, -40], [32, -30], [42, -40], [52, -30], [62, -40]])]


def _valentine(k: int = 0) -> list:
    """A heart going into an envelope; then the heart coming back out, on wings."""
    k %= 2
    heart = [(1, [[0, -30], [-30, 2], [-32, 18], [-18, 30], [0, 18], [18, 30], [32, 18], [30, 2], [0, -30]])]
    env = [(0, [[-70, 0], [-70, -86], [70, -86], [70, 0]]), (0, [[-70, 0], [0, -48], [70, 0]])]
    if not k:
        return env + [(0, [[-70, 0], [-24, 24]]), (0, [[70, 0], [24, 24]])] + _all(heart, dy=8) + [(2, [[0, 88], [0, 56]]), (2, [[-10, 66], [0, 54], [10, 66]])]
    wing = [[34, 10], [62, 34], [88, 32], [74, 18], [82, 8], [62, 6], [58, -6], [34, -4]]
    return [(r, [[x * 0.8 + 16, y * 0.8 - 24] for x, y in s]) for r, s in env] + [(0, [[-40, -24], [16, 8], [72, -24]])] + _all(heart, dx=-12, dy=62, turn=10) + [(2, [[a * x * 0.9 - 12, y * 0.9 + 62] for x, y in wing]) for a in (-1, 1)]


def _twoways(k: int = 0) -> list:
    """A signpost pointing both ways; then both of its arms point back."""
    arm = [[-10, 16], [58, 16], [82, 0], [58, -16], [-10, -16], [-10, 16]]
    s = (1, -1)[k % 2]
    out = [(0, [[-6, 86], [-6, -92]]), (0, [[6, 86], [6, -92]]), (0, [[-6, 86], [0, 94], [6, 86]]), (0, [[-46, -92], [46, -92]]), (1, [[s * x, y + 50] for x, y in arm]), (2, [[-x, y + 4] for x, y in arm])]
    return out + [(1, [[s * 14, 50], [s * 44, 50]]), (2, [[-14, 4], [-44, 4]]), (0, [[-34, -92], [-40, -74]]), (0, [[-28, -92], [-26, -72]]), (0, [[30, -92], [36, -76]])]


def _rockbull(k: int = 0) -> list:
    """The kid on a rocking bull: thrown back, then forwards, hanging on."""
    k %= 2
    bull = [(1, [[-54, 14], [-20, 6], [18, 8], [44, 26], [62, 26], [80, 6], [72, -8], [50, -4], [36, -22], [30, -30], [-40, -30], [-54, 14]]), (1, [[46, 26], [40, 46], [54, 40]]), (1, [[60, 26], [74, 46], [80, 34]]), (1, [[-54, 12], [-74, 2], [-72, -18]]),
            (1, [[-36, -30], [-46, -62]]), (1, [[28, -30], [36, -62]]), (0, _arc(-4, 30, 104, 104, 244, 296, 6)), (1, _dot(62, 10, 2))]
    kid = _kid(-8, 34, 0.75, ((26, -2), ((-28, 28), (-30, 4))[k]), (((20, -30), (14, -56)),))
    return _all(bull + kid, scale=0.95, turn=(18, -16)[k], dy=-2) + [(2, _arc(0, 0, 104, 104, a, a + 16, 3)) for a in ((200, 330) if k else (190, 340))]


def _pullback(k: int = 0) -> list:
    """A wind-up pick-up truck: pulled back, its key turning, then off it goes, tail first."""
    k %= 2
    truck = [(0, [[-88, -34], [-88, 4], [-18, 4], [-10, 42], [32, 42], [48, 6], [84, 0], [88, -34], [-88, -34]]), (0, [[-2, 6], [2, 32], [26, 32], [36, 6], [-2, 6]]), (1, _arc(-50, -38, 19, 19, 0, 360, 8)), (1, _arc(52, -38, 19, 19, 0, 360, 8)), (0, [[-18, 4], [-18, -34]])]
    key = [(2, [[-58, 4], [-58, 22]]), (2, [[-58, 22], [-76, 40], [-58, 48], [-40, 40], [-58, 22]] if not k else [[-58, 22], [-66, 42], [-58, 52], [-50, 42], [-58, 22]])]
    out = _all(truck + key, scale=0.94, turn=(0, -8)[k], dy=(0, 6)[k])
    return out + ([(1, _ray(-47, -36, 30, -17, 17)), (1, _ray(49, -36, 30, -17, 17)), (2, [[-90, -66], [90, -66]])] if not k else [(1, _ray(-47, -26, 80, -17, 17)), (1, _ray(49, -36, 80, -17, 17)), *[(2, [[74, y], [100, y]]) for y in (30, 46, 62)]])


def _juice(k: int = 0) -> list:
    """A carton of juice and half an orange; then a glass of it, being filled from the straw down."""
    if not k % 2:
        return [(0, [[-72, -84], [-72, 34], [-8, 34], [-8, -84], [-72, -84]]), (0, [[-72, 34], [-60, 66], [-20, 66], [-8, 34]]), (0, [[-60, 66], [-60, 80], [-20, 80], [-20, 66]]), (2, [[-30, 74], [-18, 98], [4, 100]]), (1, _arc(-40, -20, 20, 20, 0, 360, 8)), (1, [[-40, 0], [-34, 10], [-24, 8]]),
                (1, _arc(50, -46, 38, 38, 0, 360, 12)), *[(1, _ray(50, -46, d, -30, 30)) for d in (0, 60, 120)]]
    return [(0, [[-44, 40], [-34, -84], [34, -84], [44, 40]]), (0, _arc(0, 40, 44, 9, 0, 360, 9)), (1, [[-40, 6], [-20, 12], [0, 4], [20, 12], [40, 6]]), (2, [[-6, -60], [18, 66], [46, 80]]), (1, _arc(48, 44, 24, 24, -120, 160, 8)), (1, _ray(48, 44, 30, -22, 22)), (1, _ray(48, 44, 110, -22, 22)),
            *[(1, _dot(x, y, 4)) for x, y in ((-18, -20), (6, -44), (16, -8), (-8, -62))], (2, [[-78, -20], [-78, 30]]), (2, [[-88, 18], [-78, 32], [-68, 18]])]


def _dart(k: int = 0) -> list:
    """A paper plane looping the loop, tail first."""
    k %= 2
    plane = [(0, [[52, 0], [-44, 26], [-24, 0], [-44, -26], [52, 0]]), (0, [[52, 0], [-24, 0]]), (1, [[-24, 0], [-30, -18], [-10, -17]])]
    x, y, t = ((52, -40, 24), (-46, 52, 196))[k]
    trail = [(2, _arc(-4, 14, 56, 54, a, a + 18, 2)) for a in ((330, 0, 30, 60, 90, 120, 150, 180, 210, 240) if k else (0, 40, 80, 120, 160, 200, 240, 280))][:8]
    return _all(plane, scale=0.9, turn=t, dx=x, dy=y) + trail + [(2, [[-98, -52], [-80, -48]]), (2, [[-66, -44], [-50, -42]])] + (_back(40, -72, 11) if k else [])


def _snowman(k: int = 0) -> list:
    """A snowman in headphones, keeping time: arms down, then up."""
    k %= 2
    out = [(0, _arc(0, -52, 42, 38, 0, 360, 11)), (0, _arc(0, 16 + 2 * k, 28, 27, 270, 630, 9)), (1, _arc(0, 20 + 2 * k, 38, 38, 165, 15, 7)), *[(1, _rect(6, 12, s * 36, 18 + 2 * k)) for s in (-1, 1)], (2, [[-4, 16], [20, 10], [-2, 8]]), *[(0, [[x, y], [x, y - 7]]) for x, y in ((-10, 30), (10, 30), (0, -32), (0, -54))]]
    y = (-66, 6)[k]
    out += [(1, [[s * 38, -34], [s * 84, y]]) for s in (-1, 1)]
    return out + [(2, [[s * 74, 48], [s * 74, 80], [s * 74 + 14, 74]]) for s in ((-1, 1) if k else (1,))]


def _piggy(k: int = 0) -> list:
    """A piggy bank; then the coin jumps back out of it."""
    k %= 2
    out = [(0, _arc(-6, -8, 64, 44, 60, 400, 14)), (0, [[-62, 14], [-78, 20], [-84, 10], [-76, 4]]), (0, [[48, 22], [62, 40], [66, 14]]), (0, [[56, 4], [80, 4], [80, -20], [54, -22]]), *[(0, [[x, -48], [x, -74], [x + 16, -74], [x + 16, -50]]) for x in (-40, 14)], (0, _dot(40, 6, 3)), (1, [[-14, 36], [14, 36]])]
    y = (52, 80)[k]
    out += [(1, _arc(0, y, 17, 17, 0, 360, 8)), (1, [[0, y + 8], [0, y - 8]])]
    return out + ([(2, _ray(0, 40, d, 14, 34)) for d in (30, 150)] + [(2, [[a * 36, 62], [a * 30, 84]]) for a in (-1, 1)] if k else [(2, [[34, 84], [34, 56]]), (2, [[26, 64], [34, 54], [42, 64]])])


def _toytrain(k: int = 0) -> list:
    """A wooden train going backwards, its smoke running into the chimney."""
    k %= 2
    x = -8 * k
    out = [(0, [[x + a, b] for a, b in ((10, -44), (10, 36), (48, 36), (48, 0), (88, 0), (88, -44), (10, -44))]), (0, [[x + a, b] for a, b in ((68, 0), (64, 26), (84, 26), (80, 0))]), (0, _rect(10, 9, x + 29, 16)), (1, _rect(40, 20, x - 52, -24)), (1, [[x - 12, -34], [x + 10, -34]])]
    out += [(1, _arc(x + a, -56, 12, 12, 0, 360, 6)) for a in (-76, -30, 28, 72)] + [(2, [[-100, -72], [100, -72]])] + [(1, _ray(x + a, -56, 30 + 60 * k, -12, 12)) for a in (-76, 72)]
    puffs = ((66, 46, 8), (44, 66, 12), (8, 82, 15)) if not k else ((68, 40, 6), (54, 58, 10), (26, 76, 14))
    return out + [(2, _arc(a + x, b, r, r, 0, 360, 5)) for a, b, r in puffs[1:]]


def _cot(k: int = 0) -> list:
    """A baby's cot with a mobile turning over it."""
    k %= 2
    out = [(0, [[-84, 0], [-84, -90]]), (0, [[84, 0], [84, -90]]), (0, [[-84, -8], [84, -8]]), (0, [[-84, -70], [84, -70]]), *[(0, [[x, -8], [x, -70]]) for x in (-56, -28, 0, 28, 56)]]
    out += [(1, [[-84, 0], [-84, 90], [0, 90], [0, 76]]), (1, [[-44, 76], [44, 76]])]
    x1, x2, x3 = ((-44, 0, 44), (-34, 14, 34))[k]
    star = lambda x, y, r: [[x + q * math.cos(t), y + q * math.sin(t)] for t, q in ((math.pi / 2 + math.pi * i / 5, (r, r * .45)[i % 2]) for i in range(11))]      # noqa: E731
    return out + [(1, [[x, 76], [x, y]]) for x, y in ((x1, 52), (x2, 44), (x3, 52))] + [(2, star(x1, 38, 13)), (2, _arc(x2, 30, 12, 12, 0, 360, 7)), (2, [[x3 - 12, 46], [x3 + 8, 50], [x3 + 12, 32], [x3 - 10, 28], [x3 - 12, 46]] if not k else [[x3 - 10, 28], [x3 + 2, 50], [x3 + 14, 28], [x3 - 10, 28]])]


def _blocktown(k: int = 0) -> list:
    """A city of building blocks and a toy plane: coming in over it, then landed."""
    k %= 2
    out = [(0, [[-98, -80], [-98, -20], [-66, -20], [-66, 24], [-34, 24], [-34, -34], [-6, -34], [-6, 6], [22, 6], [22, -80], [-98, -80]]), *[(2, _rect(5, 6, x, y)) for x, y in ((-50, 6), (-50, -20), (8, -14), (-82, -40), (-20, -54))], (1, [[22, -80], [100, -80]])]
    plane = [(1, [[-40, 8], [-48, 26], [-36, 26], [-24, 10], [24, 10], [38, 0], [28, -8], [-36, -8], [-40, 8]]), (1, [[-6, 0], [-20, -20], [-8, -20], [8, 0]])]
    x, y, t = ((36, 62, -14), (62, -56, 0))[k]
    return out + _all(plane, scale=0.85, turn=t, dx=x, dy=y) + ([(2, [[x, y], [x + 16, y + 4]]) for x, y in ((-60, 84), (-36, 78), (-12, 72))] if not k else [(2, [[40 + 20 * i, -92], [50 + 20 * i, -92]]) for i in range(3)] + [(2, _arc(-82, 70, 14, 14, 0, 360, 7))])


def _toybox(k: int = 0) -> list:
    """A toy box so full its lid won't shut; then everything is on its way out."""
    k %= 2
    out = [(0, [[-70, -4], [-70, -84], [70, -84], [70, -4], [-70, -4]]), (0, [[-70, -4], [-92, 54], [-86, 58], [-62, -4]]), (2, [[-20, -30], [-20, -58], [20, -58], [20, -30], [-20, -30]]), (2, [[-20, -30], [20, -58]])]
    b = (22, 56)[k]
    out += _ball((-30, -44)[k], (16, 48)[k], 19, 30)
    bear = [(2, _arc(0, 0, 17, 16, 0, 360, 8)), (2, _arc(-14, 15, 7, 7, 0, 300, 4)), (2, _arc(14, 15, 7, 7, 240, -60, 4)), (2, _dot(-6, 3, 2)), (2, _dot(6, 3, 2))]
    out += _all(bear, dx=(16, 8)[k], dy=b, turn=(0, 14)[k]) + _all([(1, _rect(13, 13))], turn=(20, 50)[k], dx=(54, 66)[k], dy=(12, 36)[k])
    return out + ([(1, _ray(0, 0, d, 84, 100)) for d in (72, 108)] if k else [])


def _alone(k: int = 0) -> list:
    """The kid alone with the ball, and a shadow much taller than the kid; then walking off backwards, small."""
    if not k % 2:
        kid = _kid(-52, -28, 0.95, ((-26, -8), (24, -16)))
        shadow = [(2, [[-46, -84], [6, -58], [40, -34]]), (2, [[-30, -88], [18, -64]]), (2, _arc(66, -14, 24, 17, 200, 560, 8)), (2, [[12, -60], [14, -30]]), (2, [[16, -58], [56, -56]])]
        return kid + shadow + _ball(-16, -70, 13, 20) + [(0, [[-100, -84], [-66, -84]])]
    return _kid(0, 12, 0.5, ((-22, -10), (20, -18))) + _ball(18, -10, 7) + [(2, [[-90, -92], [-22, -18]]), (2, [[90, -92], [22, -18]]), (0, [[-100, -18], [-24, -18]]), (0, [[24, -18], [100, -18]]), (2, _arc(0, -18, 78, 78, 160, 20, 9)), *[(2, _arc(x, y, w, h, 0, 360, 5)) for x, y, w, h in ((9, -42, 6, 4), (-12, -76, 10, 6))]]


def _bendy(k: int = 0) -> list:
    """A paper cup with a bendy straw: 0 full, 1 nearly nothing left, a rattle of ice."""
    k %= 2
    out = [(0, [[-46, 34], [-32, -88], [32, -88], [46, 34]]), (0, [[-54, 34], [54, 34], [50, 48], [-50, 48], [-54, 34]]), (1, [[0, 48], [10, 84], [22, 92], [54, 86]]), (1, [[10, 48], [19, 80], [26, 84], [52, 78]])]
    if not k:
        return out + [(2, [[-42, 10], [-22, 16], [0, 8], [22, 16], [42, 10]]), *[(2, _arc(x, y, 6, 6, 0, 360, 5)) for x, y in ((-14, -18), (12, -36), (-6, -60))]]
    return out + [(2, [[-34, -66], [-12, -62], [12, -68], [34, -64]]), *_all([(2, _rect(9, 9))], turn=20, dx=-10, dy=-52), *_all([(2, _rect(9, 9))], turn=-14, dx=14, dy=-46), *[(1, [[x, y], [x + 8, y + 12]]) for x, y in ((62, 60), (76, 74), (-80, 56), (-92, 70))]]


def _prints(k: int = 0) -> list:
    """The prints of somebody's trainers walking backwards, away from us: toes this way, every one smaller. A longer trail each step."""
    out = []
    for i in range(2 + k % 4):
        s, y, side = 1.45 * 0.78 ** i, -52 + 168 * (1 - 0.78 ** i), (-1, 1)[(i + k) % 2]
        x = side * 42 * s
        at = lambda pts: [[x + s * side * px, y + s * py] for px, py in pts]                        # noqa: E731, B023
        out += [(i % 2, at([(-11, 10), (-17, -10), (-10, -30), (8, -32), (16, -14), (10, 10), (-11, 10)])), (i % 2, at([(-13, -10), (13, -12)])), (i % 2, at([(-11, 18), (-10, 34), (8, 34), (10, 18), (-11, 18)]))]
    return out


def _telly(k: int = 0) -> list:
    """An old television: 0 snow on it, 1 the kid far too close to it, 2 an eye looking out, 3 shrunk to a dot."""
    k %= 4
    out = [(0, [[-92, -62], [-96, 44], [-88, 52], [88, 52], [96, 44], [92, -62], [-92, -62]]), (0, [[-6, 52], [-40, 96]]), (0, [[6, 52], [44, 92]]), (0, [[-60, -62], [-70, -90]]), (0, [[60, -62], [70, -90]]), (0, _rect(62, 44, -20, -4)), (0, _dot(68, 24, 6)), (0, _dot(68, 0, 6))]
    if k == 0:
        return out + [(1, [[-76 + 14 * i, y + (9 if (i + j) % 2 else -7)] for i in range(9)]) for j, y in enumerate((20, -4, -28))]
    if k == 1:
        return out + _all(_kid(0, 0, 1.0, ((-26, 8), (24, 8)), ((-12, -40), (12, -40)), role=1), scale=1.0, dx=-20, dy=-44) + [(2, _ray(-20, 0, d, 44, 58)) for d in (0, 30, 150, 180)]
    if k == 2:
        return out + [(1, [[-72, -4], [-48, 18], [-20, 26], [8, 18], [32, -4], [8, -24], [-20, -32], [-48, -24], [-72, -4]]), (2, _arc(-20, -3, 17, 17, 0, 360, 9)), (2, _dot(-20, -3, 5))]
    return out + [(1, [[-74, -4], [-34, -4]]), (1, [[-6, -4], [34, -4]]), (2, _dot(-20, -4, 7)), (2, [[-20, 12], [-20, 30]]), (2, [[-20, -20], [-20, -38]])]


def _hattrick(k: int = 0) -> list:
    """A magician's top hat on a table: two ears, then the whole rabbit."""
    k %= 2
    out = [(0, [[-40, -12], [-34, -78], [34, -78], [40, -12]]), (0, _arc(0, -12, 64, 13, 0, 360, 13)), (0, [[-100, -80], [100, -80]]), (1, [[-37, -40], [37, -40]])]
    if not k:
        return out + [(2, [[s * 8, -12], [s * 6, 26], [s * 16, 46], [s * 24, 26], [s * 22, -12]]) for s in (-1, 1)] + [(1, [[56, 20], [92, 56]]), (1, _dot(52, 16, 5)), *[(1, _ray(52, 16, d, 12, 24)) for d in (120, 180, 240)]]
    out += [(2, _arc(0, 24, 25, 23, 0, 360, 10)), *[(2, [[s * 6, 46], [s * 6, 80], [s * 14, 98], [s * 20, 80], [s * 18, 40]]) for s in (-1, 1)], (2, _dot(-9, 28, 3)), (2, _dot(9, 28, 3)), (2, [[-4, 18], [0, 13], [4, 18]])]
    return out + [(1, _ray(0, 24, d, 50, 72)) for d in (0, 35, 145, 180)]


def _gavel(k: int = 0) -> list:
    """A judge's hammer: up, then down, bang."""
    k %= 2
    hammer = [(0, _rect(34, 19, 0, 0)), (0, [[-24, 19], [-24, -19]]), (0, [[24, 19], [24, -19]]), (0, [[4, -19], [4, -96], [-4, -96], [-4, -19]])]
    out = [(1, [[-86, -66], [6, -66], [14, -84], [-94, -84], [-86, -66]])]
    if not k:
        return out + _all(hammer, scale=0.95, turn=52, dx=-22, dy=40) + [(2, _arc(40, -40, 112, 112, a, a + 12, 2)) for a in (150, 172)]
    return out + _all(hammer, scale=0.95, turn=88, dx=-38, dy=-30) + [(2, _ray(-40, -62, d, 62, 88)) for d in (60, 90, 120, 150)]


def _hungmoon(k: int = 0) -> list:
    """A cardboard moon on a string, asleep, and stars on strings beside it."""
    k %= 2
    lean = (-8, 10)[k]
    moon = [(0, _arc(0, 0, 50, 50, 60, 300, 12) + _arc(16, 0, 45, 43, 288, 72, 9)[1:]), (1, [[-34, 8], [-26, 2], [-18, 8]]), (1, [[-30, -20], [-20, -24], [-12, -18]])]
    star = lambda x, y, r: [[x + q * math.cos(t), y + q * math.sin(t)] for t, q in ((math.pi / 2 + math.pi * i / 5, (r, r * .42)[i % 2]) for i in range(11))]      # noqa: E731
    a, b = ((58, 34), (52, -14))[k], ((82, -30), (84, 40))[k]
    return _all(moon, turn=lean, dx=-20, dy=-14) + [(2, [[-22, 98], [-20, 36]]), (2, [[a[0], 98], [a[0], a[1] + 15]]), (2, [[b[0], 98], [b[0], b[1] + 13]]), (2, star(*a, 15)), (2, star(*b, 13)), (2, [[-100, 98], [100, 98]])]


def _instant(k: int = 0) -> list:
    """An instant camera: the flash; then the picture going back in at the slot."""
    k %= 2
    y = 14
    out = [(0, [[-68, -40 + y], [-68, 20 + y], [-46, 52 + y], [46, 52 + y], [68, 20 + y], [68, -40 + y], [-68, -40 + y]]), (0, [[-68, 20 + y], [68, 20 + y]]), (0, _arc(0, -2 + y, 27, 27, 0, 360, 11)), (0, _arc(0, -2 + y, 12, 12, 0, 360, 6)), (1, _rect(14, 8, -28, 37 + y)), (0, _rect(8, 7, 30, 37 + y))]
    if not k:
        return out + [(1, _ray(-28, 37 + y, d, 24, 44)) for d in (60, 90, 120, 150, 180)] + [(2, [[-44, -32 + y], [44, -32 + y]])]
    return out + [(2, [[-36, -40 + y], [-36, -96], [36, -96], [36, -40 + y]]), (2, _rect(24, 18, 0, -56 + 4)), (1, [[-14, -64], [0, -44], [14, -64]]), (1, [[84, -88], [84, -50]]), (1, [[74, -60], [84, -48], [94, -60]])]


def _paperboat(k: int = 0) -> list:
    """The front page; then the front page folded into a boat."""
    if not k % 2:
        return [(0, [[-70, -88], [-70, 86], [62, 86], [62, -88], [-70, -88]]), (0, [[62, 74], [76, 68], [76, -96], [-56, -96], [-56, -88]]), (1, [[-56, 66], [48, 66]]), (1, [[-56, 54], [48, 54]]), (2, _rect(24, 22, -32, 12)), (2, [[-54, -6], [-36, 14], [-24, 2], [-10, 18]]), *[(0, [[a, y], [48, y]]) for a, y in ((4, 30), (4, 12), (4, -6), (-56, -30), (-56, -48), (-56, -66))]]
    return [(0, [[-92, -4], [-52, -54], [52, -54], [92, -4], [36, -22], [0, 62], [-36, -22], [-92, -4]]), (0, [[-36, -22], [0, -54], [36, -22]]), (1, [[0, 62], [0, -54]]), (2, [[-24, -34], [-44, -40]]), (2, [[24, -34], [44, -40]]), (1, [[-100 + 20 * i, -68 + (10 if i % 2 else -4)] for i in range(11)]), (1, [[-70 + 20 * i, -90 + (8 if i % 2 else -2)] for i in range(8)]), (2, [[0, 62], [0, 90], [24, 82], [0, 74]])]


def _meadow(k: int = 0) -> list:
    """Three flowers in long grass and a butterfly; then the butterfly is on another."""
    k %= 2
    out = []
    for x, y, r, n, sway in ((-56, 6, 17, 5, 6), (4, 34, 21, 6, -6), (62, -2, 16, 5, 6)):
        s = sway * (1, -1)[k]
        petals = [[x + s + q * math.cos(t), y + q * math.sin(t)] for t, q in ((2 * math.pi * i / (2 * n) + k * .3, (r, r * .42)[i % 2]) for i in range(2 * n + 1))]
        out += [(1, petals), (0, [[x, -80], [x - s * .4, (y - 80) / 2], [x + s, y - r * .5]])]
    grass = [[-100, -80], [-90, -46], [-80, -80], [-40, -80], [-32, -50], [-24, -80], [24, -80], [34, -44], [42, -80], [82, -80], [92, -50], [100, -80]]
    x, y = ((46, 66), (-46, 58))[k]
    wing = [(2, [[x, y - 10], [x - 24, y + 14], [x - 18, y - 14], [x, y - 2], [x + 24, y + 14], [x + 18, y - 14], [x, y - 10]]), (2, [[x, y + 6], [x, y - 14]])]
    return out + [(0, grass)] + wing


def _upfall(k: int = 0) -> list:
    """A waterfall pouring upwards, the kid riding it in a tub."""
    k %= 2
    out = [(0, [[-98, 50], [-40, 50], [-40, -60], [-98, -60]]), (0, [[98, 50], [40, 50], [40, -60], [98, -60]]), (2, [[-100 + 20 * i, -78 + (9 if (i + k) % 2 else -5)] for i in range(11)])]
    out += [(1, [[x, -56 + d], [x, -12 + d]]) for x, d in ((-28, 0), (28, 10), (-28, 58), (28, 62))]
    y = (-30, 26)[k]
    out += [(0, [[-22, y], [-17, y - 26], [17, y - 26], [22, y], [-22, y]])] + _kid(0, y + 12, 0.55, ((-26, 26), (26, 26)), ((0, -22),))
    return out + [(1, [[x - 10, 62 + d], [x, 76 + d], [x + 10, 62 + d]]) for x, d in ((-28, 0), (28, 0), (-28, 18), (28, 18))]


def _bay(k: int = 0) -> list:
    """The bay with its sugar-loaf mountain and the cable car going up; then coming back down, the sun lower."""
    k %= 2
    out = [(0, [[-100, -44], [-84, -20], [-62, -12], [-46, -26], [-34, -44]]), (0, [[-10, -44], [0, 4], [14, 44], [34, 62], [54, 50], [66, 14], [76, -20], [82, -44]]), (1, [[-62, -12], [34, 62]]), (0, [[-100, -44], [100, -44]])]
    x = (6, -32)[k]
    y = -12 + 74 * (x + 62) / 96
    out += [(1, [[x, y], [x, y - 8]]), (1, _rect(11, 7, x, y - 15)), (2, _arc(-58, (66, 30)[k], 18, 18, 0, 360, 9)), *[(2, _ray(-58, (66, 30)[k], d, 25, 36)) for d in ((20, 70, 120, 170, 220, 270) if not k else (0, 45, 90, 135, 180))]]
    return out + [(2, [[-90 + 20 * i, w + (8 if (i + k) % 2 else -4)] for i in range(10)][j:10 - j]) for j, w in ((0, -62), (2, -84))]


def _lengths(k: int = 0) -> list:
    """The kid swimming, on the back, between two ropes: one arm over, then the other."""
    k %= 2
    out = [(0, _arc(48, 4, 21, 21, 180, 540, 8)), (0, [[70, 2], [64, 24], [44, 28]]), (0, [[28, -2], [-36, -8]]), (0, [[38, 10], [46, 4], [54, 10]])]
    out += [(0, [[18, -4], [34, 40], [74, 50]] if not k else [[18, -4], [-2, 38], [-36, 46]]), (0, [[-36, -8], [-62, (14, -14)[k]], [-86, -2]]), (0, [[-36, -8], [-60, (-16, 10)[k]], [-84, -12]])]
    out += [(1, [[-100 + 25 * i, -34 + (10 if (i + k) % 2 else -6)] for i in range(9)])]
    return out + [(2, [[x + 12 * k, y], [x + 24 + 12 * k, y]]) for y in (76, -72) for x in (-94, -46, 2, 50)] + [(1, [[x, 14], [x - 6, 30]]) for x in (-94, -78)]


def _medals(k: int = 0) -> list:
    """Three medals on ribbons; then the kid with all of them on."""
    if not k % 2:
        out = []
        for x, y, r in ((-62, -30, 24), (0, -46, 30), (62, -30, 24)):
            out += [(0, [[x - r * .8, 92], [x, y + r], [x + r * .8, 92]]), (1, _arc(x, y, r, r, 90, 450, 10)), (2, _arc(x, y, r * .55, r * .55, 90, 450, 5))]
        return out + [(0, [[-100, 92], [100, 92]])]
    out = [(0, _arc(0, 58, 27, 27, 180, 540, 9)), (0, [[28, 66], [19, 90], [-19, 90], [-28, 66], [-54, 62]]), (0, [[-20, 26], [-58, 14], [-66, -90]]), (0, [[20, 26], [58, 14], [66, -90]]), (0, [[-10, 48], [0, 42], [10, 48]]), (0, _dot(-9, 62, 3)), (0, _dot(9, 62, 3))]
    for x, y, r in ((-28, -34, 14), (4, -56, 18), (34, -26, 14)):
        out += [(2, [[-16, 26], [x, y + r], [16, 26]]), (1, _arc(x, y, r, r, 90, 450, 7))]
    return out


def _treecastle(k: int = 0) -> list:
    """A castle: 0 on the ground, 1 up in a tree, 2 up in the tree with its ladder down and the kid at the window."""
    k %= 3
    wall = [[-62, -50], [-62, 34], [-48, 34], [-48, 24], [-34, 24], [-34, 34], [-20, 34], [-20, 10], [20, 10], [20, 34], [34, 34], [34, 24], [48, 24], [48, 34], [62, 34], [62, -50], [-62, -50]]
    flag = lambda x, y: [[x, y], [x, y + 28], [x + 18, y + 20], [x, y + 12]]                       # noqa: E731
    if k == 0:
        return [(0, [[x * 1.35, y * 1.35 - 14] for x, y in wall]), (1, [[-18, -82], [-18, -44], [0, -28], [18, -44], [18, -82]]), (2, flag(-54, 32)), (2, flag(54, 32)), *[(1, _rect(6, 9, s * 54, -20)) for s in (-1, 1)], (2, [[-100, -82], [100, -82]])]
    small = [(0, [[x * 0.72, y * 0.72 + 34] for x, y in wall]), (2, flag(-28, 58))]
    tree = [(1, [[-60, -2], [60, -2]]), (1, [[-14, -2], [-10, -50], [-24, -92]]), (1, [[14, -2], [12, -50], [26, -92]]), (1, [[-54, -2], [-80, 14], [-90, 44], [-70, 60]]), (1, [[54, -2], [82, 14], [92, 46], [70, 64]]), (1, [[-10, -40], [-46, -22], [-54, -2]]), (1, [[12, -40], [46, -22], [54, -2]])]
    if k == 1:
        return small + tree + [(2, flag(30, 58)), (0, [[-8, -2], [-8, 16], [8, 16], [8, -2]])]
    ladder = [(2, [[52, -2], [66, -92]]), (2, [[68, -2], [82, -92]]), *[(2, [[52 + 2.4 * i, -2 - 16 * i - 10], [68 + 2.4 * i, -2 - 16 * i - 10]]) for i in range(5)]]
    return small + tree + ladder + [(2, _arc(0, 24, 9, 9, 0, 360, 6)), (2, [[9, 27], [6, 35], [-6, 35], [-9, 27], [-19, 26]])]


def _camp(k: int = 0) -> list:
    """A tent and a camp fire under the trees; the sparks come back down."""
    k %= 2
    out = [(0, [[-92, -70], [-46, 22], [6, -70], [-92, -70]]), (0, [[-46, 22], [-58, -70]]), (0, [[-46, 22], [-34, -70]]), (2, [[30, -76], [70, -62]]), (2, [[70, -76], [30, -62]])]
    f = (0, 6)[k]
    out += [(1, [[34, -60], [30 - f, -36], [42, -44], [50 + f, -8 + f], [58, -40], [70 + f, -34], [66, -60]])]
    out += [(2, [[x - 20, y], [x, y + 34], [x + 20, y], [x - 20, y]]) for x, y in ((-4, 30), (84, 20))]
    out += [(2, [[-4, 30], [-4, 16]]), (2, [[84, 20], [84, 0]]), (1, _arc(-70, 72, 18, 18, 60, 300, 8) + _arc(-62, 72, 14, 14, 290, 70, 4)[1:])]
    return out + [(1, [[x, y], [x + 3, y - 9]]) for x, y in (((40, 20), (56, 34), (62, 12)) if not k else ((44, 40), (52, 16), (66, 30), (38, 60)))]


def _wildthing(k: int = 0) -> list:
    """A dinosaur in felt pen: tiptoeing, then roaring, its foot down."""
    k %= 2
    j = (0, 14)[k]
    out = [(0, [[-96, -40], [-60, -30], [-34, 6], [0, 26], [18, 54], [30, 80], [62, 84], [86, 70], [84, 60 + j // 3], [56, 52]]), (0, [[56, 52], [80, 44 - j], [54, 36 - j], [44, 20], [40, -20], [22, -44]]), (0, [[-96, -40], [-50, -52], [-22, -44]]),
           (0, [[-22, -44], [-30, -66], [-26, -88], [-6, -88]]), (0, [[22, -44], [26, (-60, -66)[k]], [(40, 22)[k], (-70, -88)[k]], [(58, 44)[k], (-66, -88)[k]]]), (0, [[40, 14], [58, 8 + j], [66, 16 + j]]), (2, _dot(48, 70, 3))]
    out += [(1, [[x - 9, y - 6], [x - 8, y + 13], [x + 8, y + 6]]) for x, y in ((-66, -22), (-42, 4), (-14, 26), (8, 50), (20, 76))]
    return out + ([(2, _ray(84, 54, d, 12, 30)) for d in (-25, 0, 25)] if k else [(2, [[-100, -90], [-44, -90]])])


def _bridge(k: int = 0) -> list:
    """The kid bent over backwards, hands and feet on the grass; then a leg goes over."""
    k %= 2
    out = [(0, [[-66, -78], [-60, -40], [-42, 0], [-6, 22], [26, 14], [44, -14]]), (0, [[44, -14], [62, -44], [58, -80]]), (0, [[34, 0], [38, -40], [48, -80]]), (1, _arc(24, -26, 18, 18, 60, 420, 9)), (1, [[8, -34], [12, -50], [36, -50], [40, -34], [58, -32]]), (1, [[-100, -84], [100, -84]])]
    out += [(0, [[-42, 0], [-46, -40], [-40, -78]] if not k else [[-28, 10], [-22, 50], [8, 84]])]
    return out + [(2, _arc(-10, -30, 96, 96, a, a + 14, 3)) for a in ((60, 90, 120) if not k else (50, 20))] + [(2, [[-20, 84], [-34, 74], [-20, 62]] if not k else [[62, 52], [62, 36], [78, 36]])] + [(1, [[x, -84], [x + 5, -68]]) for x in (-90, -16, 84)]


def _crayon(k: int = 0) -> list:
    """A crayon with nobody holding it, drawing a sun; then a tree."""
    k %= 2
    stick = [(0, [[0, 0], [10, 22], [-10, 22], [0, 0]]), (0, [[-13, 22], [-13, 92], [13, 92], [13, 22], [-13, 22]]), (0, [[-13, 34], [13, 34]]), (0, [[-13, 80], [13, 80]])]
    if not k:
        sun = _arc(-40, 6, 34, 34, 20, 330, 11)
        return [(1, sun), *[(1, _ray(-40, 6, d, 44, 62)) for d in (60, 105, 150, 195, 240, 285)]] + _all(stick, scale=0.95, turn=-34, dx=sun[-1][0], dy=sun[-1][1]) + [(2, [[-100, -80], [-60, -74], [-20, -84], [20, -76], [60, -84]])]
    tree = [[-50, -78], [-46, -30], [-74, -20], [-80, 10], [-58, 30], [-30, 32], [-10, 12], [-12, -14], [-30, -30], [-30, -52]]
    return [(1, tree), (1, _arc(-84, 78, 13, 13, 0, 360, 7))] + _all(stick, scale=0.95, turn=-40, dx=-30, dy=-52) + [(2, [[-100, -80], [-70, -76], [-50, -78]]), (2, [[-30, -80], [10, -84], [60, -76]]), *[(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((-60, 4), (-36, 14), (-34, -8))]]


def _ballhome(k: int = 0) -> list:
    """The end of the film, which is the start: the kid with both arms round the ball; then only the ball."""
    if not k % 2:
        return [(0, _arc(0, 52, 30, 30, 180, 540, 11)), (0, [[31, 60], [22, 86], [-22, 86], [-31, 60], [-60, 56]]), (0, [[-13, 54], [-8, 50], [-3, 54]]), (0, [[5, 54], [10, 50], [15, 54]]), (0, _arc(1, 42, 12, 8, 200, 340, 4)), *_ball(0, -14, 34, 20), (0, [[-22, 24], [-48, 4], [-40, -28], [-12, -24]]), (0, [[22, 24], [48, 4], [40, -28], [12, -6]]),
                (0, [[-16, -48], [-20, -90], [-36, -90]]), (0, [[16, -48], [20, -90], [36, -90]])]
    return _ball(0, 0, 58, 12) + [(1, _arc(-62, -14, 44, 44, -48, 72, 5)), (1, _arc(62, 14, 44, 44, 132, 252, 5)), (2, _arc(0, -78, 50, 8, 0, 360, 9))]


MINE = {"unshot_ball": (_unshot, 6, {11: 150}, "a basketball shot played backwards, out of the net and into the hand", 3, {"sport", "story"}),
        "rewound_reel": (_filmreel, 3, {11: 150}, "a film reel winding itself back", 3, {"story", "time"}),
        "upward_rain": (_uprain, 2, {11: 150}, "an umbrella and rain falling upwards", 2, {"weather", "playful"}),
        "paper_smile_mask": (_papermask, 2, {11: 130}, "a smiling paper mask, then who is behind it", 3, {"face", "story"}),
        "lane_swap_cars": (_lanes, 2, {11: 150}, "two toy cars swapping lanes", 3, {"travel", "playful"}),
        "old_pals": (_pals, 2, {11: 130}, "two kids hand in hand, near and then far", 2, {"people", "story"}),
        "bedtime_ball": (_bed, 3, {11: 120}, "a kid in bed: awake, asleep with a ball, dreaming of a hoop", 1, {"calm", "story"}),
        "pencil_house": (_house, 2, {11: 130}, "a child's drawing of a house, its smoke going down", 2, {"story", "playful"}),
        "six_ball_rack": (_rack, 3, {11: 150}, "a rack of basketballs, one fewer each time", 3, {"sport"}),
        "drawer_of_drawings": (_desk, 2, {11: 130}, "a desk with drawings in its drawer, then flying", 2, {"story"}),
        "paper_doll_chain": (_dolls, 2, {11: 150}, "a chain of paper dolls, half folded away", 2, {"playful"}),
        "uncounted_sheep": (_sheep, 2, {11: 140}, "a sheep going back over its fence", 2, {"animal", "playful"}),
        "reverse_trike": (_trike, 2, {8: 160}, "a kid pedalling a tricycle backwards", 3, {"playful", "people"}),
        "raised_cup": (_cup, 2, {8: 165}, "a winner's cup, then held up", 4, {"sport", "party"}),
        "chain_swing": (_swing, 2, {11: 150}, "a kid on a swing", 3, {"playful", "people"}),
        "moving_shade": (_shade, 2, {11: 130}, "a tree, a kid in its shade, the sun going back", 2, {"weather", "story"}),
        "star_pennant": (_pennant, 2, {11: 180}, "a school pennant with a star", 3, {"sport"}),
        "unwound_clock": (_oldclock, 3, {11: 150}, "a clock running backwards", 3, {"time"}),
        "ringside_ding": (_bell, 2, {11: 170}, "the bell at the ringside, struck", 4, {"sport"}),
        "trail_home_map": (_treasure, 2, {8: 160}, "a treasure map whose trail runs back to the start", 2, {"travel", "story"}),
        "returned_valentine": (_valentine, 2, {11: 160}, "a heart in an envelope, then sent back", 3, {"love"}),
        "both_ways_post": (_twoways, 2, {11: 140}, "a signpost pointing both ways", 2, {"travel"}),
        "rocking_bull": (_rockbull, 2, {11: 170}, "a kid on a rocking bull", 4, {"playful", "animal"}),
        "windup_pickup": (_pullback, 2, {11: 160}, "a wind-up pick-up truck going off backwards", 4, {"playful", "travel"}),
        "carton_and_orange": (_juice, 2, {8: 165}, "a carton of juice, then a glass of it", 2, {"food"}),
        "tail_first_dart": (_dart, 2, {6: 215}, "a paper plane looping the loop", 3, {"playful", "travel"}),
        "headphone_snowman": (_snowman, 2, {11: 170}, "a snowman in headphones", 3, {"music", "playful"}),
        "refund_piggy": (_piggy, 2, {11: 160}, "a piggy bank, its coin jumping back out", 3, {"playful"}),
        "backing_train": (_toytrain, 2, {11: 150}, "a wooden train going backwards", 3, {"playful", "travel"}),
        "mobile_cot": (_cot, 2, {8: 150}, "a cot with a mobile over it", 1, {"calm"}),
        "block_town": (_blocktown, 2, {11: 140}, "a city of building blocks and a toy plane", 3, {"travel", "playful"}),
        "bursting_toybox": (_toybox, 2, {11: 170}, "a toy box too full to shut", 3, {"playful"}),
        "long_shadow_kid": (_alone, 2, {11: 130}, "a kid alone with a ball and a long shadow", 2, {"people", "story"}),
        "bendy_straw_cup": (_bendy, 2, {8: 160}, "a paper cup and a bendy straw", 2, {"food"}),
        "backward_prints": (_prints, 4, {11: 120}, "footprints walking away backwards", 2, {"story", "travel"}),
        "aerial_telly": (_telly, 4, {11: 160}, "an old television and what is on it", 3, {"story"}),
        "top_hat_rabbit": (_hattrick, 2, {8: 160}, "a rabbit out of a top hat", 3, {"playful", "animal"}),
        "falling_gavel": (_gavel, 2, {11: 160}, "a judge's hammer, up and down", 3, {"story"}),
        "string_hung_moon": (_hungmoon, 2, {11: 130}, "a cardboard moon and stars on strings", 1, {"calm"}),
        "unprinted_camera": (_instant, 2, {8: 160}, "an instant camera taking its picture back", 3, {"story"}),
        "headline_boat": (_paperboat, 2, {11: 150}, "a front page, folded into a boat", 2, {"story", "playful"}),
        "swaying_meadow": (_meadow, 2, {11: 160}, "flowers in long grass and a butterfly", 2, {"calm"}),
        "tub_up_a_fall": (_upfall, 2, {11: 150}, "a waterfall going up, a kid riding it in a tub", 4, {"playful", "story"}),
        "sugarloaf_cable": (_bay, 2, {11: 130}, "a bay, a sugar-loaf mountain and its cable car", 2, {"travel"}),
        "backstroke_kid": (_lengths, 2, {11: 160}, "a kid swimming on their back", 3, {"sport"}),
        "ribbon_medals": (_medals, 2, {8: 170}, "three medals, then all of them on the kid", 3, {"sport"}),
        "climbing_castle": (_treecastle, 3, {11: 130}, "a castle that ends up in a tree", 3, {"story", "playful"}),
        "falling_spark_camp": (_camp, 2, {11: 160}, "a tent, a fire, sparks coming back down", 2, {"calm", "travel"}),
        "felt_pen_dino": (_wildthing, 2, {11: 180}, "a felt-pen dinosaur, then roaring", 4, {"animal", "playful"}),
        "bent_back_kid": (_bridge, 2, {11: 160}, "a kid bent over backwards, then kicking over", 3, {"people", "playful"}),
        "lone_crayon": (_crayon, 2, {11: 150}, "a crayon drawing by itself", 2, {"playful"}),
        "ball_come_home": (_ballhome, 2, {11: 110}, "a kid hugging a ball, then only the ball", 2, {"sport", "calm"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, leaning backwards; and the twelve ways the title is printed -----------------------------------------------------

LEAN = -0.2


def lettered(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word leaning back to the left, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    slanted = [[[[p[0] + LEAN * p[1], p[1]] for p in s] for s in g] for g in glyphs]
    xs = [p[0] for g in slanted for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in slanted:
        if g:
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _corridor(k: int) -> tuple[list, float]:
    """A corridor of frames, one more at every call; and how big the word at the end of it is."""
    scale = (0.94, 0.76, 0.6, 0.47)[k]
    sizes = [(334, 210), (334 * .8, 210 * .8), (334 * .64, 210 * .64), (334 * .51, 210 * .51)][:k + 1]
    out = [_rect(w, h) for w, h in sizes]
    if k:
        w, h = sizes[-1]
        out += [[[sx * 334, sy * 210], [sx * w, sy * h]] for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1))[:4 if k < 3 else 2]]
    return out, scale


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 12
    if k == 0:          # one frame of film
        holes = [[[x - 14, y], [x + 14, y]] for y in (-168, 168) for x in (-270, -135, 0, 135, 270)]
        return lettered(WORD, ("yellow",), 170, 300, room - 24) + m.sheets((-200, 200), "white") + _lines(holes, "white"), {11: 120}, "on one frame of film"
    if k == 1:          # over a rewind button
        arrows = [[[x + 90, -120], [x, -190], [x + 90, -260]] for x in (-170, -60, 50)]
        return lettered(WORD, ("white",), 180, 316, room - 9, 0, 50) + _lines(arrows, "yellow"), {11: 135}, "over the rewind button"
    if k == 2:          # on the backboard
        board = [_rect(330, 190, 0, 40), [[-90, -150], [90, -150]], [[-84, -150], [-50, -270], [50, -270], [84, -150]], [[-60, -230], [0, -150], [60, -230]]]
        return lettered(WORD, ("yellow",), 170, 280, room - 14, 0, 50) + _lines(board, "white"), {11: 115}, "on the backboard, the net below it"
    if k == 3:          # footprints going off under it
        prints = [s for i, x in enumerate((230, 90, -50, -190)) for s in ([[x + 40, -170 - 50 * (i % 2)], [x, -156 - 50 * (i % 2)], [x - 26, -170 - 50 * (i % 2)], [x, -186 - 50 * (i % 2)], [x + 40, -170 - 50 * (i % 2)]],)]
        return lettered(WORD, ("yellow", "white"), 180, 316, room - 20, 0, 60) + _lines(prints, "purple"), {11: 140}, "footprints going off under it"
    if k == 4:          # a page of a school exercise book
        page = [_rect(334, 220), [[-262, 220], [-262, -220]], [[-334, 110], [334, 110]], [[-334, -110], [334, -110]]]
        return lettered(WORD, ("white",), 160, 268, room - 11, 32, 0) + _lines(page[:1] + page[2:], "purple") + _lines(page[1:2], "yellow"), {11: 115}, "in a school exercise book"
    if k == 5:          # on a television
        case = [_rect(334, 190, 0, -40), [[-30, 150], [-130, 300]], [[30, 150], [140, 280]], [[-200, -230], [-230, -300]], [[200, -230], [230, -300]]]
        return lettered(WORD, ("yellow",), 170, 286, room - 13, 0, -40) + _lines(case, "white"), {11: 145}, "on an old television"
    if k < 10:          # down a corridor, further off at every call
        frames, scale = _corridor(k - 6)
        return lettered(WORD, ("yellow",), 190 * scale, 296 * scale, room - sum(map(len, frames))) + _lines(frames, "purple"), {11: 120 + 6 * (k - 6)}, f"{('at the front', 'further', 'further still', 'at the far end')[k - 6]} of a corridor of frames"
    if k == 10:         # the peak: every crayon in the box
        tips = [[[x - 26, y], [x, y + s * 62], [x + 26, y]] for i, x in enumerate((-250, -84, 84, 250)) for y, s in ((190, 1), (-190, -1))]
        return lettered(WORD, SIX, 210, 326, room - 24) + [p for i, t in enumerate(tips) for p in _lines([t], SIX[(i * 5 + 1) % 6])], {11: 135}, "in every crayon in the box"
    tail = [[[-330, -150], [330, -150]], [[-330, -210], [330, -210]], *[[[x, -168], [x, -192]] for x in (-280, -140, 0, 140, 280)]]      # the last: the end of the film
    return lettered(WORD, ("yellow",), 180, 310, room - 14, 0, 40) + _lines(tail, "purple"), {11: 115}, "over the end of the film"


# --- the lists: the projector plays the drum part and the bass line itself -----------------------------------------------------------------

KICKS, CLAPS = (0, 1.5, 1.75, 2.5, 3.25), (1, 3)          # every bar of the verse, bars 16-31
BASS = (0, 4, 6, 7, 8, 10, 12, 14)                        # beats into the four-bar phrase, from bar 44 to the end


def struck(onsets, specs: list[tuple], beats: float, beat_s: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * beat_s) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(low, high, n: int, beat: float, beats: float) -> list[Scene]:
    """The beat from bar n + beat. Before the switch: `low(i)` on every kick, `high(i)` on every clap. After it: `high(i)` on
    every bass note, `low(i)` on the half beats between."""
    if n < SWITCH:
        cycle, marks, accents = 4, (*KICKS, *CLAPS), CLAPS
        start = beat
    else:
        cycle, marks, accents = 16, tuple(i / 2 for i in range(32)), BASS
        start = 4 * ((n - SWITCH) % 4) + beat
    hits = sorted({round((b + cycle * r) - start, 3) for r in range(3) for b in marks if -0.05 < (b + cycle * r) - start < beats - 0.12})
    if not hits or hits[0] > 0.15:
        hits = [0, *hits]
    hits[0] = 0
    specs = [high(i) if any(min((h + start - a) % cycle, (a - h - start) % cycle) < 0.12 for a in accents) else low(i) for i, h in enumerate(hits)]
    return struck(hits, specs, beats, beat_at(n))


def shutter(a, b, k):
    """The film jumping in its gate: boxes and rails, a frame a kick"""
    return (lambda i: m.spec((m.BOX, m.RAILS, m.SIDES)[(i + k) % 3], color=a, vmove=(245, 228)[i % 2], size=(0, 50)[i % 2], rotate=64)), lambda i: m.spec(m.X, color=b, rotate=248, zoom=200)


def spool(a, b, k):
    """The reels winding back: swirl, iris, spiral"""
    return (lambda i: m.spec((m.IRIS, m.SWIRL, m.SPIRAL)[(i + k) % 3], "arcs", color=a, rotate=(250, 238)[i % 2], hmove=(0, 220)[i % 2], size=(0, 60)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246)


def lamp(a, b, k):
    """The projector's lamp: cones of light thrown from side to side"""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=a, rotate=(236, 162)[i % 2], hmove=(226, 0)[i % 2], zoom=190)), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def unbounce(a, b, k):
    """A ball un-bouncing: rings that shrink and jump"""
    return (lambda i: m.spec((m.RING, m.DASH_RING, m.RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], size=(150, 90, 30, 0)[i % 4], vmove=(245, 230)[i % 2], rotate=222)), lambda i: m.spec(m.CROSS, color=b, rotate=250, zoom=205)


def scrub(a, b, k):
    """Rewinding fast: slashes and steps tearing across"""
    return (lambda i: m.spec((m.VEE, m.DIAG, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(250, 243)[i % 2], rotate=(32, 48, 16)[i % 3])), lambda i: m.spec(m.BARS, color=b, hmove=246, rotate=64)


def seesaw(a, b, k):
    """A playground: a plank tipping one way and the other"""
    return (lambda i: m.spec((m.HOURGLASS, m.LINE, m.VEE)[(i + k) % 3], color=(a, b)[i % 2], rotate=(20, 44)[i % 2], hmove=(238, 220)[i % 2], vmove=(0, 232)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def bunting(a, b, k):
    """Paper flags on a string: zigzags and triangles"""
    return (lambda i: m.spec((m.ZIGZAG, m.TRIANGLE, m.SHARDS)[(i + k) % 3], color=(a, b)[i % 3 == 1], hmove=(243, 222)[i % 2], rotate=(64, 240, 246)[i % 3])), lambda i: m.spec(m.STAR5, color=b, rotate=244, zoom=205)


def whirligig(a, b, k):
    """A paper windmill: blades going round the wrong way"""
    return (lambda i: m.spec((m.TREFOIL, m.BLADES, m.WEDGES)[(i + k) % 3], color=a, rotate=(250, 242)[i % 2], hmove=(0, 218)[i % 2], zoom=(190, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=248)


def skipping(a, b, k):
    """A skipping rope: arches going over and under"""
    return (lambda i: m.spec((m.ARCHES, m.SINE, m.ARCH)[(i + k) % 3], "arcs", color=a, rotate=(64, 246, 0)[i % 3], vmove=(244, 0)[i % 2], hmove=(0, 232)[i % 2])), lambda i: m.spec(m.RAILS, color=b, vmove=246, rotate=64)


def daisies(a, b, k):
    """Flowers opening and shutting: petals in a new size each time"""
    return (lambda i: m.spec((m.PETALS, m.BLOOM, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(244, 160)[i % 2], size=(0, 70, 30)[i % 3], vmove=(0, 220)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=242)


def sheets_of_light(a, b, k):
    """Haze: single sheets of light, a new angle on every bass note"""
    return (lambda i: m.spec((m.LINE, m.SIDES)[(i // 2 + k) % 2], color=a, rotate=(238, 156)[(i // 2 + k) % 2], vmove=(0, 226)[(i // 2) % 2])), lambda i: m.spec((m.X, m.FAN5, m.RAILS)[k % 3], color=b, rotate=236, hmove=222)


LISTS = {f.__name__: f for f in (shutter, spool, lamp, unbounce, scrub, seesaw, bunting, whirligig, skipping, daisies, sheets_of_light)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 280, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(m.Grid(BPM), bar, BLACKOUT)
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 295, motion_: dict | None = None,
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.66, 0, 100, **how)
            low = lettered(said, (colors[1],), 130, min(300, 56 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -215)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.9 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at:.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: int, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0):
        """One of LISTS, on the drums or the bass."""
        low, high = LISTS[name](a, b, k)
        scenes = groove(low, high, n, beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__, f"list:{name}")

    def builtin(self, n: int):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * beat_at(n)):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=m.Grid(60 / beat_at(n)), beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: int, line: int | None = None, beat: float | None = None):
        """The title as it is sung, printed another way."""
        beat = SUNG[n] if beat is None else beat
        points, motion_, how = the_title(self.titles, min(132, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def leader(self, n: int, beat: float, number: int, color: str):
        """Film leader: a number in a ring, crossed. It counts up, because the film is running backwards."""
        points = lettered(str(number), ("white",), 190, 40 if number > 1 else 14, 9) + _lines([_arc(0, 0, 230, 230, 0, 360, 10)], color)
        self.pic(n, beat, f"Film leader, running backwards: {number}", points + _lines([[[-330, 0], [-90, 0]], [[90, 0], [330, 0]]], color), {11: 150}, look="leader", text=str(number), least=0.9)

    def lamp_on(self, n: int, beat: float, color: str):
        """The whistle in bars 7 and 35: the projector's lamp comes on, one cone of light from the left."""
        self.pic(n, beat, "Haze: the whistle: the lamp comes on, a cone of light", m.segs([((-335, 0), (335, y)) for y in (-250, -90, 90, 250)] + [((335, -250), (335, 250))], color), {7: 165}, look="haze:lamp")

    def rise(self, n: int, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, m.Grid(60 / beat_at(n)).riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: float, specs: list[tuple], what: str, onsets: tuple = (0, .5, 1, 1.5, 1.75), beats: float = 2):
        """Dark, then a list whole on the hit (a drawing would trace itself in early), its steps on the beat."""
        at = bar(n)
        scenes = struck(onsets, specs, beats, beat_at(n))
        cue = show.program(at, what, scenes)
        self.dark(at - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n:g}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, V, BL, Y = m.WHITE, m.RED, m.VIOLET, m.BLUE, m.GOLD


def _calls(s: Score) -> None:
    """Bars 0-3: at each call the ball goes back a step."""
    s.dark(-1.5, "dark")
    for n, what in enumerate(("The ball comes up out of the net", "back over the rim", "back up to the top of its arc")):
        s.icon(n, 1.5, "unshot_ball", n, ("white", "yellow", "purple"), what, n, 300, {11: 140 + 10 * n})
        s.beams(n, 3.2, "spool", Y, W, 2.3, n)
    s.icon(3, 1.65, "upward_rain", 0, ("yellow", "white", "purple"), "Rain falling upwards", 3)


def _hook(s: Score, n: int, k: int) -> None:
    """Bars 4-7 and 32-35: a line, the title at the end of it, three times; then silence, the leader and the whistle."""
    first = (4, 30)[k]
    s.icon(n - 1, 3.6, "paper_smile_mask", k, (AMBER, NIGHT)[k], ("A paper mask, smiling", "Behind the mask")[k], first, 290, {11: 150})
    s.title(n, first)
    s.icon(n, 3.4, "unshot_ball", 3 + k, ("white", "yellow", "purple"), ("Back down, to the fingers", "Back in the hands")[k], first + 1, 300, {11: 160})
    s.title(n + 1, first + 1)
    s.icon(n + 1, 3.5, "lane_swap_cars", k, (AMBER, DUSK)[k], ("Two toy cars in their lanes", "each in the other's lane")[k], first + 2, 290, {11: 170})
    s.title(n + 2, first + 2)
    s.icon(n + 2, 3.1, "old_pals", k, ("yellow", "white", "purple"), ("Two kids, hand in hand", "the two of them, a long way off")[k], first + 2, 290, {11: 120})
    s.leader(n + 3, 0.3, 1 + 2 * k, ("yellow", "purple")[k])
    s.leader(n + 3, 1.3, 2 + 2 * k, ("yellow", "purple")[k])
    s.lamp_on(n + 3, 2.65, ("white", "white")[k])


def _chant(s: Score) -> None:
    """Bars 8-15: the bedroom. No drums; the bass creeps in at 12; the riser is a swing."""
    s.icon(8, 0.9, "bedtime_ball", 0, ("white", "yellow", "purple"), "In bed, wide awake", 7, 295, {11: 130})
    s.icon(8, 3.1, "pencil_house", 0, ("white", "yellow", "purple"), "The house, its smoke going down the chimney", 7, 290, {11: 140})
    s.icon(9, 1.4, "bedtime_ball", 1, ("white", "yellow", "purple"), "Asleep, arms round the ball", 8, 295, {11: 115})
    s.icon(9, 3.4, "six_ball_rack", 0, ("white", "yellow", "red"), "A rack of six balls", 8, 295, {11: 165})
    s.icon(10, 1.2, "drawer_of_drawings", 0, ("white", "yellow", "purple"), "A desk, drawings in the drawer", 9, 295, {11: 130})
    s.icon(10, 3.4, "six_ball_rack", 1, ("white", "yellow", "red"), "Five balls", 9, 295, {11: 165})
    s.icon(11, 1.2, "paper_doll_chain", 0, ("yellow", "white", "purple"), "A chain of paper dolls", 10, 295, {11: 160})
    s.icon(11, 3.0, "pencil_house", 1, ("white", "yellow", "purple"), "The house again, the door open", 10, 290, {11: 140})
    s.icon(12, 0.9, "uncounted_sheep", 0, ("white", "yellow", "purple"), "A sheep goes back over the fence", 11, 295, {11: 150})
    s.logo(12, 2.9, "knot_viewfinder", ("yellow", "white"), {8: 160})
    s.icon(13, 1.3, "reverse_trike", 0, ("white", "yellow", "purple"), "A tricycle, pedalled backwards", 12, 295, {8: 160})
    s.icon(13, 3.3, "raised_cup", 0, ("white", "yellow", "red"), "A winner's cup", 12, 290, {8: 165})
    s.icon(14, 1.0, "drawer_of_drawings", 1, ("white", "yellow", "purple"), "The drawings are out of the drawer", 13, 295, {11: 170})
    s.icon(14, 2.4, "raised_cup", 1, ("white", "yellow", "red"), "The kid lifts the cup", 13, 295, {8: 165})
    s.rise(15, 0.25, 2.05, lambda i: m.spec((m.LINE, m.VEE, m.STAR8)[min(2, i // 2)], color=(Y, W, R)[i % 3], rotate=(48, 16)[i % 2], hmove=(235, 0)[i % 2], zoom=200), "RISER: a swing going higher and higher")


def _toys(s: Score) -> None:
    """Bars 16-24: drop 1. Amber and white; every line as its toy, between the drums."""
    s.drop(16, [m.spec(m.IRIS, "arcs", color=Y, rotate=250), m.spec(m.STAR12, color=W, rotate=244), m.spec(m.WEDGES, color=R, rotate=236, zoom=205), m.spec(m.BOX, color=Y, vmove=246), m.spec(m.STAR8, color=W, rotate=248)],
           "DROP 1: the reel lets go")
    s.icon(16, 2.3, "moving_shade", 0, ("white", "yellow", "purple"), "A tree, a kid in its shade", 16, 290, {11: 160}, word=True)
    s.beams(17, 0, "lamp", Y, W, 2.3, 0)
    s.icon(17, 2.4, "star_pennant", 0, ("white", "yellow", "red"), "A school pennant, a star on it", 17, 295, {11: 200}, "posts")
    s.icon(18, 0.8, "ringside_ding", 1, ("white", "yellow", "red"), "The bell at the ringside: ding", 18, 295, {11: 210})
    s.icon(18, 2.6, "unwound_clock", 0, ("white", "yellow", "red"), "A clock running backwards", 18, 290, {8: 170})
    s.beams(19, 0.1, "scrub", Y, W, 2.2, 0)
    s.icon(19, 2.4, "trail_home_map", 0, ("white", "red", "yellow"), "A treasure map, its trail read backwards", 19, 295, {8: 172})
    s.icon(20, 0.6, "returned_valentine", 0, ("white", "red", "yellow"), "A heart goes into an envelope", 20, 290, {11: 170})
    s.icon(20, 2.5, "returned_valentine", 1, ("white", "red", "yellow"), "and flies straight back out", 20, 300, {11: 210})
    s.beams(21, 0, "unbounce", Y, W, 2.2, 0)
    s.icon(21, 2.3, "both_ways_post", 0, ("white", "yellow", "red"), "A signpost, both ways at once", 21, 295, {8: 170}, "corners")
    s.icon(22, 0.6, "rocking_bull", 0, ("white", "yellow", "red"), "A rocking bull, the kid thrown back", 22, 300, {11: 190})
    s.icon(22, 2.4, "rocking_bull", 1, ("white", "yellow", "red"), "and forwards, hanging on", 22, 305, {11: 210})
    s.beams(23, 0, "seesaw", Y, W, 1.7, 0)
    s.icon(23, 1.8, "windup_pickup", 1, ("white", "yellow", "red"), "A wind-up truck, off it goes tail first", 23, 300, {11: 200})
    s.icon(23, 3.4, "carton_and_orange", 0, ("white", "yellow", "red"), "A carton of juice, half an orange", 23, 290, {8: 165})


def _more_toys(s: Score) -> None:
    """Bars 24-31: the drums come back a beat early. Violet creeps in; at the end the kid is alone."""
    s.drop(24.75, [m.spec(m.STAR12, color=W, rotate=248), m.spec(m.SHARDS, color=Y, rotate=240, zoom=200), m.spec(m.RING, "arcs", color=V, size=40, vmove=244), m.spec(m.FAN5, color=Y, rotate=246)], "DROP: the drums are back, a beat early", (0, .25, 1, 1.5))
    s.icon(25, 1.3, "tail_first_dart", 0, ("white", "yellow", "purple"), "A paper plane loops the loop", 24, 300, {6: 222})
    s.icon(25, 3.0, "headphone_snowman", 1, ("white", "yellow", "purple"), "A snowman in headphones", 24, 290, {11: 200}, "posts")
    s.beams(26, 0.6, "bunting", Y, V, 2.1, 0)
    s.logo(26, 2.8, "knot_hexagon", ("yellow", "white"), {8: 185})
    s.icon(27, 0.7, "refund_piggy", 1, ("white", "yellow", "purple"), "The coin jumps back out of the piggy bank", 25, 295, {11: 200})
    s.icon(27, 2.7, "backing_train", 0, ("white", "yellow", "purple"), "A wooden train, going backwards", 25, 300, {11: 180}, "corners")
    s.beams(28, 0.2, "whirligig", Y, V, 1.9, 0)
    s.icon(28, 2.2, "mobile_cot", 0, ("white", "yellow", "purple"), "A cot, a mobile turning over it", 26, 290, {8: 168}, "posts")
    s.beams(29, 0, "shutter", W, Y, 1.5, 0)
    s.icon(29, 1.6, "block_town", 0, ("white", "yellow", "purple"), "A city of blocks, a toy plane coming in", 27, 295, {11: 185})
    s.icon(29, 3.3, "block_town", 1, ("white", "yellow", "purple"), "Landed", 27, 300, {11: 150})
    s.beams(30, 0.8, "daisies", V, Y, 1.6, 0)
    s.icon(30, 2.4, "bursting_toybox", 1, ("white", "yellow", "purple"), "Everything leaps out of the toy box", 28, 300, {11: 205}, "posts")
    s.beams(31, 0, "lamp", V, W, 2, 1)
    s.icon(31, 2.0, "long_shadow_kid", 0, ("white", "yellow", "purple"), "The kid alone, the shadow much bigger", 29, 295, {11: 130})


def _night(s: Score) -> None:
    """Bars 36-43: the chant again, at night. Footprints walk backwards between the lines, a longer trail each time."""
    s.icon(36, 0.9, "unwound_clock", 2, ("purple", "white", "yellow"), "The bedroom clock, still going back", 33, 290, {8: 160})
    s.icon(36, 3.1, "backward_prints", 0, ("white", "purple"), "Two footprints, toes this way", 33, 300, {11: 120})
    s.icon(37, 1.4, "bedtime_ball", 2, ("purple", "yellow", "white"), "Asleep, dreaming of a hoop", 34, 295, {11: 115})
    s.icon(37, 3.4, "backward_prints", 1, ("white", "purple"), "Three", 34, 300, {11: 120})
    s.icon(38, 1.2, "bendy_straw_cup", 0, ("purple", "yellow", "white"), "A paper cup, a bendy straw", 35, 290, {8: 155})
    s.icon(38, 3.4, "backward_prints", 2, ("white", "purple"), "Four", 35, 300, {11: 120})
    s.icon(39, 1.2, "paper_doll_chain", 1, ("purple", "white", "yellow"), "The paper dolls folding themselves away", 36, 295, {11: 170})
    s.icon(39, 3.0, "backward_prints", 3, ("white", "purple"), "Five, a long way off", 36, 300, {11: 120})
    s.beams(40, 0.7, "skipping", V, W, 1.8, 0)
    s.icon(40, 2.6, "uncounted_sheep", 1, ("purple", "white", "yellow"), "The sheep, back where it began", 37, 295, {11: 150})
    s.icon(41, 1.2, "reverse_trike", 1, ("purple", "white", "yellow"), "Still pedalling backwards", 38, 300, {8: 170})
    s.beams(41, 2.9, "spool", V, W, 2.2, 1)
    s.icon(42, 1.2, "tail_first_dart", 1, ("white", "purple", "yellow"), "The drawing folded into a plane, going back up", 39, 300, {6: 215})
    s.logo(42, 3.0, "knot_gradient", ("purple", "white"), {11: 160})
    s.icon(43, 0.7, "chain_swing", 1, ("white", "purple", "yellow"), "The kid on a swing, a last push", 40, 300, {11: 170})


def _switch(s: Score) -> None:
    """Bars 44-59: the beat switch. The film snaps; a step on every bass note; beams; then a crayon starts to draw."""
    s.drop(44, [m.spec(m.ZIGZAG, color=W, rotate=246), m.spec(m.SHARDS, color=V, rotate=238, zoom=205), m.spec(m.DIAG, color=W, hmove=250), m.spec(m.X, color=V, rotate=248)], "DROP: the film snaps", (0, .5, 1, 2), 4)
    s.icon(45, 0, "backward_prints", 0, ("purple", "yellow"), "A bass note, a step back", None, 305, {11: 130})
    s.icon(45, 1.95, "backward_prints", 1, ("purple", "yellow"), "another", None, 305, {11: 130})
    s.icon(46, 0, "backward_prints", 2, ("purple", "yellow"), "another", None, 305, {11: 130})
    s.icon(46, 1.9, "backward_prints", 3, ("purple", "yellow"), "and out of sight", None, 305, {11: 130})
    s.beams(47, 0.2, "sheets_of_light", V, W, 3.8, 0)
    s.haze(48, 0, "searchlights", ("purple", "blue"), "two beams looking for each other")
    s.haze(48, 3, "harp_sweep", ("blue", "purple"), "strings of light, swept")
    s.beams(49, 1.2, "sheets_of_light", BL, W, 2.8, 1)
    s.haze(50, 0, "corkscrew", ("purple", "white"), "a corkscrew, unwinding")
    s.haze(50, 2, "three_planes", ("blue", "purple"), "three sheets tilting")
    s.beams(51, 0.4, "sheets_of_light", V, BL, 3.6, 2)
    s.builtin(52)
    s.icon(54, 0, "lone_crayon", 0, ("white", "yellow", "purple"), "A crayon draws a sun, nobody holding it", None, 300, {11: 160})
    s.icon(54, 2.4, "lone_crayon", 1, ("white", "yellow", "purple"), "and starts on a tree", None, 300, {11: 170})
    s.beams(55, 1, "daisies", V, Y, 3, 1)
    s.icon(56, 0, "rewound_reel", 0, ("white", "purple", "yellow"), "The reel, nearly full again", None, 300, {6: 225})
    s.icon(56, 2, "rewound_reel", 1, ("white", "purple", "yellow"), "a turn less", None, 300, {6: 235})
    s.beams(57, 0.2, "spool", V, Y, 1.8, 2)
    s.icon(57, 2, "chain_swing", 0, ("white", "yellow", "purple"), "The swing, high at the back", None, 300, {11: 180})
    s.beams(58, 0.2, "skipping", Y, V, 1.8, 1)
    s.rise(58, 2, 3.6, lambda i: m.spec((m.LINE, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(V, W, Y)[i % 3], rotate=(64 - 9 * i) % 65, zoom=205, hmove=(230, 0)[i % 2]), "RISER: one line, two, four, six")


def _telly_time(s: Score) -> None:
    """Bars 60-67: four calls, two bars apart, each answered by the television."""
    s.drop(60, [m.spec(m.BOX, color=W, vmove=248), m.spec(m.STAR12, color=V, rotate=246), m.spec(m.RAILS, color=W, vmove=246, rotate=64), m.spec(m.IRIS, "arcs", color=V, rotate=250)], "DROP: the set comes on", (0, .5, 1, 1.5))
    s.icon(60, 2.1, "aerial_telly", 0, ("white", "purple", "yellow"), "An old television, snow on it", 42, 300, {11: 205})
    s.beams(61, 0.4, "shutter", V, W, 2.8, 1)
    s.icon(62, 0.7, "aerial_telly", 1, ("white", "yellow", "purple"), "The kid, far too close to it", 43, 300, {11: 170})
    s.haze(62, 2.9, "rolling_swell", ("purple", "yellow"), "the light of the screen, rolling over the room")
    s.beams(63, 2, "whirligig", V, W, 2.4, 1)
    s.icon(64, 0.8, "aerial_telly", 2, ("white", "yellow", "purple"), "An eye, looking out of it", 44, 300, {11: 190})
    s.icon(65, 0, "top_hat_rabbit", 0, ("white", "purple", "yellow"), "A top hat, two ears", 44, 290, {8: 165})
    s.icon(65, 2, "top_hat_rabbit", 1, ("white", "purple", "yellow"), "The rabbit", 44, 295, {8: 175})
    s.icon(66, 0.7, "aerial_telly", 3, ("white", "purple", "yellow"), "The picture shrinks to a dot", 45, 300, {11: 150})
    s.rise(66, 3.1, 2.5, lambda i: m.spec((m.RING, m.IRIS, m.SUN)[min(2, i // 2)], "arcs", color=(V, W, Y)[i % 3], rotate=(236, 250)[i % 2], size=(120, 60, 0)[min(2, i // 2)]), "RISER: the dot opens again")


def _verse(s: Score) -> None:
    """Bars 68-75: the dry verse. Violet and white, a half-bar a picture."""
    s.drop(68, [m.spec(m.STAR8, color=W, rotate=248), m.spec(m.X, color=V, rotate=240, zoom=200), m.spec(m.STAR12, color=W, rotate=244), m.spec(m.WEDGES, color=V, rotate=248)], "DROP: only the drums and the voice", (0, .5, 1, 1.5))
    s.icon(68, 2.1, "falling_gavel", 0, ("white", "purple", "yellow"), "A judge's hammer, up", 46, 290, {11: 160})
    s.icon(69, 0.1, "falling_gavel", 1, ("white", "purple", "yellow"), "Bang", 46, 300, {11: 215})
    s.icon(69, 2.1, "string_hung_moon", 0, ("yellow", "white", "purple"), "A cardboard moon on a string", 47, 295, {11: 150})
    s.haze(70, 0.2, "ladder_climb", ("purple", "white"), "rungs of light, going up to the moon")
    s.icon(70, 2.2, "unprinted_camera", 0, ("white", "yellow", "purple"), "An instant camera, the flash", 48, 290, {8: 175})
    s.icon(71, 0.2, "unprinted_camera", 1, ("white", "yellow", "purple"), "The picture goes back in", 48, 290, {11: 165})
    s.icon(71, 2.4, "headline_boat", 0, ("white", "purple", "yellow"), "The front page", 49, 290, {11: 150})
    s.icon(72, 0.4, "headline_boat", 1, ("white", "purple", "yellow"), "folded into a boat", 49, 300, {11: 190})
    s.icon(72, 2.4, "swaying_meadow", 0, ("purple", "yellow", "white"), "Flowers in long grass", 50, 295, {11: 185})
    s.beams(73, 0.5, "scrub", V, W, 1.9, 1)
    s.icon(73, 2.5, "tub_up_a_fall", 0, ("white", "purple", "yellow"), "A waterfall going up, the kid in a tub on it", 51, 300, {11: 170})
    s.icon(74, 0.5, "tub_up_a_fall", 1, ("white", "purple", "yellow"), "higher", 51, 300, {11: 190})
    s.icon(74, 2.4, "sugarloaf_cable", 0, ("white", "purple", "yellow"), "The bay, its mountain, a cable car", 52, 300, {11: 150})
    s.icon(75, 0.6, "backstroke_kid", 1, ("white", "purple", "yellow"), "The kid swims it on their back", 53, 300, {11: 200})
    s.icon(75, 2.7, "ribbon_medals", 0, ("white", "yellow", "purple"), "Three medals", 54, 295, {8: 178})


def _castle(s: Score) -> None:
    """Bars 76-85: sung. The castle climbs into a tree; then the title, four times, further back each time."""
    s.beams(76, 0.9, "daisies", V, Y, 1.8, 2)
    s.icon(76, 2.8, "pencil_house", 1, ("purple", "yellow", "white"), "The door is open", 55, 295, {11: 150})
    s.icon(77, 1.0, "climbing_castle", 0, ("white", "yellow", "purple"), "A castle", 56, 290, {11: 140}, word=True)
    s.beams(77, 3.1, "skipping", V, W, 1, 2)
    s.icon(78, 1.2, "climbing_castle", 1, ("yellow", "purple", "white"), "The castle is up a tree", 57, 295, {11: 150})
    s.icon(78, 3.2, "climbing_castle", 2, ("yellow", "purple", "white"), "Its ladder down, somebody in", 57, 300, {11: 160})
    s.icon(79, 1.2, "falling_spark_camp", 1, ("white", "yellow", "purple"), "A tent, a fire, its sparks coming down", 58, 295, {11: 170})
    s.beams(79, 3.3, "seesaw", V, Y, 1.7, 1)
    s.icon(80, 1.1, "felt_pen_dino", 0, ("purple", "yellow", "white"), "A felt-pen dinosaur on tiptoe", 59, 295, {11: 180})
    s.icon(80, 3.1, "felt_pen_dino", 1, ("purple", "yellow", "white"), "It roars", 59, 300, {11: 215})
    s.icon(81, 1.2, "bent_back_kid", 0, ("white", "purple", "yellow"), "The kid bends over backwards", 60, 300, {11: 160})
    for i, n in enumerate((82, 83)):
        s.title(n, 61 + i)
    s.beams(84, 0, "lamp", V, Y, 2, 2)
    for i, n in enumerate((84, 85)):
        s.title(n, 63 + i)


def _band(s: Score) -> None:
    """Bars 85-91: the voice has gone. A real horse, then the rocking one; and down to one beam."""
    s.beams(85, 3.2, "spool", V, Y, 1.8, 0)
    s.logo(86, 2, "knot_target", ("yellow", "purple"), {8: 170})
    s.beams(87, 0.2, "bunting", Y, V, 2, 2)
    s.icon(87, 2, "old_pals", 0, ("yellow", "white", "purple"), "The two kids again, near", None, 295, {8: 165})
    s.builtin(88)
    s.icon(90, 0.2, "rocking_bull", 0, ("white", "yellow", "purple"), "The rocking bull heard that", None, 300, {11: 200})
    s.icon(90, 2.2, "rocking_bull", 1, ("white", "yellow", "purple"), "and rocks", None, 305, {11: 220})
    s.beams(91, 0.5, "sheets_of_light", V, W, 2, 1)


def _hush(s: Score) -> None:
    """Bars 92-99: haze only, moving with the bass: one sheet, two, three, a tunnel; then the riser."""
    s.haze(92, 0, "light_sheet_sweep", ("purple",), "one sheet of light, coming down")
    s.haze(93, 0, "liquid_sky", ("yellow", "purple"), "the sheet ripples, like water overhead")
    s.haze(93, 2, "scissor_planes", ("purple", "blue"), "two sheets, shutting like scissors")
    s.beams(94, 1, "sheets_of_light", BL, W, 3, 2)
    s.haze(95, 0, "double_helix", ("purple", "yellow"), "two strands wound round each other")
    s.haze(95, 2, "fan_swing", ("blue", "purple"), "a fan, swinging")
    s.haze(96, 0, "triangle_corridor", ("purple", "yellow"), "a corridor to look back down")
    s.beams(97, 0, "sheets_of_light", V, Y, 3, 1)
    s.haze(97, 3, "helix_storm", ("yellow", "purple"), "the strands come apart")
    s.rise(98, 1.6, 4, lambda i: m.spec((m.LINE, m.VEE, m.X, m.FAN5, m.STAR8, m.STAR12)[min(5, i)], color=(V, BL, W)[i % 3], rotate=(236, 164)[i % 2], zoom=210), "RISER: a line more with every flash")


def _crayons(s: Score) -> None:
    """Bars 100-107: the peak and the only rainbow: every crayon in the box."""
    s.rainbow, six = True, m.RAINBOW
    s.drop(100, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[1], rotate=240), m.spec(m.WEDGES, color=six[2], rotate=246, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250), m.spec(m.STAR8, color=six[5], rotate=236)],
           "DROP: every crayon in the box at once")
    s.icon(100, 1.9, "felt_pen_dino", 1, SIX, "The dinosaur dances, a colour a line", None, 300, {8: 215, 11: 225})
    s.beams(101, 0, "whirligig", W, W, 2, 0)
    s.icon(101, 1.9, "aerial_telly", 2, SIX, "The television, in colour at last", None, 300, {11: 235})
    s.beams(102, 0, "daisies", W, W, 2, 1)
    s.logo(102, 1.9, "knot_rainbow", SIX[:2], {8: 215, 11: 220})
    s.beams(103, 0, "bunting", W, W, 2, 0)
    s.icon(103, 2, "rocking_bull", 1, SIX, "The bull, every colour", None, 305, {11: 238})
    s.titles = 10
    s.title(104, None, 1)
    s.beams(104, 3.1, "lamp", W, W, 2, 2)
    s.icon(105, 1.4, "climbing_castle", 2, SIX, "The castle in its tree", None, 300, {11: 232})
    s.beams(105, 3.5, "scrub", W, W, 2, 2)
    s.icon(106, 1.8, "raised_cup", 1, SIX, "The kid with the cup, every colour", None, 300, {8: 215, 11: 225})
    s.rise(107, 0, 1.6, lambda i: m.spec((m.STAR12, m.WEDGES, m.STAR8)[i % 3], color=six[(2 * i) % 7], rotate=(246, 238)[i % 2], zoom=215), "RISER: sparks")
    s.rainbow = False


def _home(s: Score) -> None:
    """Bars 108-117: the whole shot, backwards, a step a bass note, into the kid's arms; the credits; the ball."""
    s.drop(108, [m.spec(m.IRIS, "arcs", color=Y, rotate=250), m.spec(m.STAR12, color=V, rotate=246), m.spec(m.SWIRL, "arcs", color=Y, rotate=248), m.spec(m.SUN, "arcs", color=W, rotate=246)], "DROP: the reel, one last time", (0, .5, 1, 1.5))
    amber = ("white", "yellow", "purple")
    for k, (n, beat, what) in enumerate(((108, 2, "Out of the net"), (109, 0, "off the rim"), (109, 2, "the top"), (110, 0, "down to the fingers"), (110, 2, "the hands"), (111, 0, "and one bounce, a kid again"))):
        s.icon(n, beat, "unshot_ball", k, amber, what, None, 305, {11: 190 + 8 * k})
    s.icon(111, 2, "ball_come_home", 0, amber, "Both arms round the ball", None, 300, {11: 120})
    s.beams(112, 0.1, "spool", Y, V, 2, 1)
    holes = [[[x - 14, y], [x + 14, y]] for y in (-168, 168) for x in (-270, -135, 0, 135, 270)]
    s.pic(112, 3, f"Credit: {MAKER} on a strip of film", lettered(MAKER, ("yellow",), 160, 316, 104) + m.sheets((-200, 200), "purple") + _lines(holes, "purple"), {11: 115}, None, "credit", MAKER)
    s.titles = 11
    s.title(114, None, 1.2)
    s.logo(115, 1, "knot_halo", ("yellow", "purple"), {8: 160})
    s.haze(115, 3, "sunburst_breathe", ("yellow", "purple"), "the lamp, one last time")
    s.dark(bar(STOP), "dark: the band stops dead")
    s.icon(STOP, 2, "ball_come_home", 1, ("yellow", "yellow", "purple"), "One note, echoing: the ball", None, 260, {11: 110})
    s.dark(bar(STOP, 4.3), "dark")


PARTS = (_calls, lambda s: _hook(s, 4, 0), _chant, _toys, _more_toys, lambda s: _hook(s, 32, 1), _night, _switch, _telly_time, _verse, _castle, _band, _hush, _crayons, _home)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    s.cues.sort(key=lambda c: c.at)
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
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)            # noqa: E731
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{bar_of(cue.at):.1f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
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
