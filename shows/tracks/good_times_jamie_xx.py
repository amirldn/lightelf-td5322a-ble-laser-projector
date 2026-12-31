"""I Know There's Gonna Be (Good Times) by Jamie xx, with Young Thug and Popcaan: a laser show scored bar by bar.

The song is not in the repo (music/good-times-jamie-xx.mp3) and neither are its words (music/good-times-jamie-xx-lyrics.txt, read when
the show is built, see shows/lyrics.py). Without the page the show is whole; with it four single words stand under their pictures.

THE GRID, measured on the decoded file (213.630 s). 89.50 BPM: the onsets of the low, middle and high bands, folded at every tempo from 80
to 100, all line up best there (89.48 and 89.52 are already worse). The first downbeat is at 2.150 s, so bar n is at 2.150 + 2.68156 n.
What pins it down: the bass comes in at 23.60 s (bar 8.00) and comes back at 141.60 s (bar 52.00). Sections are whole fours of bars:

    -1..3   a sampled choir of voices, nothing under it        36..39  hook 2, the bass back on 36
    4..7    Popcaan's first four lines, a steel pan, no bass   40..47  Young Thug 2, the bass late in bar 40
    8..11   hook 1, the BASS COMES IN on 8                     48..51  the same verse, no bass
    12..21  Young Thug 1                                       52..55  the same verse, the bass back on 52
    22..23  stop-time: one thump a bar                         56..59  the bridge once more
    24..27  the bass back on 24                                60..67  the hook twice over: THE PEAK
    28..31  the bass muffled, hardly there                     68..75  nobody sings, the top filtered away; the bass is back 72-73
    32..35  the bridge (Popcaan), no bass                      76..78  two voices talking, then nothing

THE BASS is the song. It is a dancehall figure two bars long, and `FIGURE` has it in sixteenths as read off the low band; `BREAKS` has the bars
that leave it. `Score.bass` puts one flash of beams on every thump and lets it shrink until the next: no list in a bass section steps on
anything else, so the wall is played by the bass line and not by a metronome.

THE STORY is a block party on a summer street, from the string going up to the last light:

  * The sound system is what grows. Each time the bass returns the stack at the kerb has gained: one box (bar 8), two (25), a tower (36), two
    towers with bunting between them (55), and at the peak the whole wall in every colour, its cones out (62) and in (66).
  * The bunting begins and ends it: the two title words go up on a string while they are held by voices alone, then a bare string
    between two lamp posts, three flags, a full one.
  * The title words hit six more times and never the same way: in the sun's rays, pink over yellow between three beams, under bunting, with
    speaker cones for round letters, a colour a letter, on two strings in every colour.
  * The artists are announced as a sound system announces them, between horns of light, as each steps up: JAMIE XX in bar 2, POPCAAN on 4,
    YOUNG THUG in 11 when the bass drops out. All three come back at the end with the title.
  * Every sung line has a picture where it starts: thirty drawn for this song (`MINE`), some from the shared kit. Lines that are crude, or that
    name anybody, get a neutral thing from the same street or beams, and never a word.
  * The projector's own dancer has the first bridge and its own palm beach the summer line, two bars each.
  * Bars 68 to 75 are dusk: nothing drawn, only planes and fans of light in the haze, violet to blue; the bass comes back for one last look (72).

COLOUR: white and sky for the voices; sun yellow for Popcaan and hook 1; sky and yellow up the street; hot pink from bar 24; pink and yellow for
hook 2; red only for the bottle of pop; white and yellow in the shade; the whole rainbow only in bars 60 to 67; then violet, blue, and out.

DROPS (dark 1.1 s, then the first thump whole on the bar line): 8, 24, 36, 52, 60, 72. Three of them, drawn by the song's own dice
(`HAZE_DROPS`), also get a beam look for the haze within two bars.

HOW SURE: the bass and the sections are clear. The start of each line (`SUNG`) is from the onsets of what is left when the loop is taken away,
checked against timed lyrics: within about a third of a second, except that in bars 40-43 and 48-51 the timed lyrics run 0.6 s late and
the audio was believed. Where a word sits inside a line, and the title words inside the hook's lines, is an estimate (half a beat).
`.venv/bin/python -m shows.tracks.good_times_jamie_xx` prints where every line lands, and never a line.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, illustrate, motion as m
from ..lyrics import Slot, parse_lyrics

# --- pictures of this song's own (strokes in a box of -100..100, y up; roles 0 main, 1 accent, 2 third) ------------

_arc, _all = icons.arc, icons.arrange
_box = lambda x0, y0, x1, y1: [[x0, y0], [x0, y1], [x1, y1], [x1, y0], [x0, y0]]


def _sag(x: float, drop: float = 34, top: float = 78, half: float = 88) -> float:
    """The height of a string hung between two posts, at x."""
    return top - drop * (1 - (x / half) ** 2)


def lamp_bunting(k: int = 0) -> list:
    """A string between two lamp posts: 0 bare, 1 three flags on it, 2 seven, 3 the seven swung the other way, the lamps lit."""
    out = [(0, [[s * 96, -96], [s * 96, 78], [s * 82, 92]]) for s in (-1, 1)]
    out.append((0, [[x, _sag(x)] for x in range(-88, 89, 22)]))
    n = (0, 3, 7, 7)[k % 4]
    for i in range(n):
        x = (i - (n - 1) / 2) * (50 if n == 3 else 24)
        lean, deep = (7, -7, 7, -9)[k % 4], (58 if n == 3 else 40)
        w = 16 if n == 3 else 9
        out.append((1 + i % 2, [[x - w, _sag(x - w)], [x + lean, _sag(x) - deep], [x + w, _sag(x + w)]]))
    if k % 4 == 3:
        out += [(1, _arc(s * 78, 88, 10, 10, 0, 360, 5)) for s in (-1, 1)]
    return out


def tied_ends(k: int = 0) -> list:
    """Two loose ends of string: 0 apart, 1 nearly there, 2 tied in a bow."""
    if k % 3 < 2:
        gap = (30, 6)[k % 3]
        wave = lambda s, up: [[s * (gap + (100 - gap) * t / 8), up * 30 * math.sin(t * 0.95) + 4 * t] for t in range(9)]
        return [(0, wave(-1, 1)), (1, wave(1, -1))] + [(i, _arc(s * gap, 0, 5, 5, 0, 360, 4)) for i, s in ((0, -1), (1, 1))]
    loop = [[0, 0], [-30, 36], [-62, 30], [-60, -4], [-28, -12], [0, 0]]
    return [(0, [[-98, 34], [-50, 52], [0, 0]]), (1, [[98, 34], [50, 52], [0, 0]]), (0, loop), (1, [[-x, y] for x, y in loop]),
            (0, [[0, 0], [-26, -40], [-40, -82]]), (1, [[0, 0], [26, -40], [40, -82]])]


def volume_knob(k: int = 0) -> list:
    """The amplifier's big knob: 0 low, 1 half way, 2 as far as it goes, with the marks lit up to where it points."""
    turn = (210, 120, -30)[k % 3]
    a = math.radians(turn)
    marks = [d for d in range(210, -31, -30) if d >= turn]
    return ([(0, _arc(0, 0, 58, 58, 0, 360, 12)), (1, [[14 * math.cos(a), 14 * math.sin(a)], [52 * math.cos(a), 52 * math.sin(a)]])]
            + [(2 if d < 60 else 1, [[70 * math.cos(math.radians(d)), 70 * math.sin(math.radians(d))],
                                     [96 * math.cos(math.radians(d)), 96 * math.sin(math.radians(d))]]) for d in marks])


def _tumbler(x: float, turn: float) -> list:
    """A tall glass of lemonade with a straw."""
    return _all([(0, [[-24, 44], [-18, -56], [18, -56], [24, 44], [-24, 44]]), (1, [[-21, 14], [21, 14]]), (1, [[-6, -40], [14, 82], [32, 88]])],
                turn=turn, dx=x)


def lemonade_toast(k: int = 0) -> list:
    """Two glasses of lemonade: 0 held apart, 1 clinked, with a splash."""
    if k % 2 == 0:
        return _tumbler(-54, 8) + _all(_tumbler(-54, 8), sx=-1)
    left = _tumbler(-34, -17)
    return left + _all(left, sx=-1) + [(2, [[0, 62], [0, 98]]), (2, [[-14, 62], [-34, 90]]), (2, [[14, 62], [34, 90]])]


def lemonade_jug(k: int = 0) -> list:
    """A jug of lemonade: 0 standing with a slice in it, 1 tipped, pouring into a glass."""
    jug = [(0, [[-34, 62], [-44, -62], [40, -62], [32, 62], [-46, 70], [-34, 50]]), (0, [[34, 40], [74, 34], [70, -30], [38, -36]]),
           (1, [[-37, 26], [35, 26]]), (1, _arc(0, -18, 24, 24, 0, 360, 8)), (1, [[-24, -18], [24, -18]]), (1, [[0, -42], [0, 6]])]
    if k % 2 == 0:
        return jug
    return (_all(jug, turn=42, scale=0.72, dx=30, dy=32)
            + [(1, [[-36, 46], [-56, 24], [-58, -48]]), (0, [[-84, -26], [-78, -96], [-38, -96], [-32, -26]]), (1, [[-80, -56], [-36, -56]])])


def paper_fan(k: int = 0) -> list:
    """A paper fan: 0 shut, 1 a third open, 2 two thirds, 3 right open with its band of colour."""
    half = (5, 28, 54, 82)[k % 4]
    n = (1, 3, 5, 7)[k % 4]
    at = lambda r, d: [r * math.sin(math.radians(d)), -78 + r * math.cos(math.radians(d))]
    ribs = [-half + 2 * half * i / n for i in range(n + 1)]
    rim = [at(166 if i % 2 == 0 else 154, -half + half * i / n) for i in range(2 * n + 1)]
    out = [(0, [at(12, -half)] + rim + [at(12, half)])]
    out += [(1, [at(14, d), at(154, d)]) for d in ribs[1:-1]]
    if k % 4:
        out.append((2, [at(104, d) for d in ribs]))
    return _all(out, scale=0.6, dy=-4)


def record_bag(k: int = 0) -> list:
    """A DJ's record bag: 0 shut, 1 a record half out of it, 2 the record up in the air, spinning."""
    bag = [(0, _box(-66, -94, 66, -6)), (0, [[-66, -40], [0, -56], [66, -40]]), (0, _arc(0, -56, 9, 9, 0, 360, 5))]
    if k % 3 == 0:
        return bag + [(1, [[-60, -6], [-66, 60], [0, 92], [66, 60], [60, -6]])]
    if k % 3 == 1:
        return bag + [(1, _arc(0, -6, 52, 52, 180, 0, 9)), (2, _arc(0, -6, 18, 18, 180, 0, 5))]
    return bag + [(1, _arc(0, 48, 50, 50, 0, 360, 12)), (2, _arc(0, 48, 17, 17, 0, 360, 6)), (1, [[24, 72], [34, 82]])]


def quiz_sheet(k: int = 0) -> list:
    """A quiz paper: 0 with a question on it, 1 marked, three ticks and a star."""
    out = [(0, [[-62, -94], [-62, 94], [38, 94], [62, 68], [62, -94], [-62, -94]])]
    if k % 2 == 0:
        return out + [(1, [[-26, 34], [-14, 60], [14, 60], [26, 34], [0, 4], [0, -22]]), (1, [[0, -44], [0, -56]])]
    for y in (52, 6, -40):
        out += [(1, [[-46, y], [-36, y - 14], [-18, y + 16]]), (0, [[0, y], [42, y]])]
    return out


def pop_balloon(k: int = 0) -> list:
    """A balloon: 0 on its string beside a pin, 1 popped, its pieces flying."""
    if k % 2 == 0:
        return [(0, _arc(-16, 26, 50, 62, -90, 270, 12)), (0, [[-16, -36], [-24, -48], [-8, -48], [-16, -36]]),
                (1, [[-16, -48], [-4, -72], [-20, -96]]), (2, [[94, 26], [44, 26]]), (2, _arc(96, 26, 5, 5, 0, 360, 4))]
    out = []
    for i in range(9):
        a = math.radians(40 * i + 12)
        c, s = math.cos(a), math.sin(a)
        r0, r1 = ((30, 74), (44, 98))[i % 2]
        out.append((i % 3, [[r0 * c - 8 * s, r0 * s + 8 * c], [r1 * c, r1 * s], [r0 * c + 8 * s, r0 * s - 8 * c]]))
    return out


def wash_line(k: int = 0) -> list:
    """Banknotes pegged out to dry on a washing line across the street; they swing the other way on the second step."""
    out = [(0, [[-98, 66], [-50, 50], [0, 45], [50, 50], [98, 66]])]
    for i, x in enumerate((-62, 0, 62)):
        lean = (12, -12)[(k + i) % 2]
        top = 45 + abs(x) * 0.13
        out += [(1, [[x - 24, top], [x - 24 + lean, top - 86], [x + 24 + lean, top - 86], [x + 24, top], [x - 24, top]]),
                (1, _arc(x + lean / 2, top - 43, 11, 15, 0, 360, 6)), (2, [[x, top - 6], [x, top + 14]])]
    return out


def key_in_lock(k: int = 0) -> list:
    """A padlock and its key: 0 locked, the key on its way, 1 sprung open."""
    body = [(0, _box(-10, -78, 88, 10)), (1, _arc(39, -26, 11, 11, 0, 360, 6)), (1, [[39, -37], [39, -58]])]
    key = [(2, _arc(-76, 0, 20, 20, 0, 360, 7)), (2, [[-56, 0], [20, 0], [20, -16]]), (2, [[4, 0], [4, -16]])]
    if k % 2 == 0:
        return body + [(0, [[10, 10], [10, 50]] + _arc(39, 50, 29, 34, 180, 0, 5) + [[68, 10]])] + _all(key, scale=0.72, dx=-30, dy=-18)
    return body + [(0, [[68, 10], [68, 58]] + _arc(39, 58, 29, 34, 0, 180, 5) + [[10, 38]])] + _all(key, scale=0.7, dx=-38, dy=68, turn=30)


def lamplit_reindeer(k: int = 0) -> list:
    """A reindeer's head, face on: 0 with a round nose, 1 its nose shining."""
    side = [[-14, 34], [-30, 58], [-26, 92]]
    out = []
    for s in (-1, 1):
        out += [(1, [[s * -x, y] for x, y in side]), (1, [[s * 30, 58], [s * 62, 70], [s * 70, 96]]), (1, [[s * 56, 68], [s * 84, 60]]),
                (0, [[s * 26, 26], [s * 62, 34], [s * 32, 8]]), (0, [[s * 13, 2], [s * 13, -8]])]
    out += [(0, [[-26, 34], [26, 34], [32, 0], [22, -56], [0, -74], [-22, -56], [-32, 0], [-26, 34]]), (2, _arc(0, -46, 13, 12, 0, 360, 7))]
    if k % 2:
        out += [(2, [[24 * math.cos(math.radians(a)), -46 + 24 * math.sin(math.radians(a))],
                     [52 * math.cos(math.radians(a)), -46 + 52 * math.sin(math.radians(a))]]) for a in (-150, -90, -30, 10, 170)]
    return out


def shades_pair(k: int = 0) -> list:
    """Two friends in sunglasses, nodding together: heads one way, then the other."""
    tip = (10, -10)[k % 2]
    face = [(0, _arc(0, 0, 44, 50, 0, 360, 10)), (1, [[-42, 12], [-4, 12], [-8, -8], [-30, -8], [-36, 12]]), (1, [[42, 12], [4, 12], [8, -8], [30, -8], [36, 12]]),
            (0, [[-16, -28], [0, -34], [18, -24]])]
    return _all(face, dx=-50, turn=tip, dy=8) + _all([(2 if r == 0 else r, s) for r, s in face], dx=50, turn=tip, dy=-8)


def hoop_dancer(k: int = 0) -> list:
    """Somebody winding a hoop round their waist: hips left, through the middle, right."""
    d = (-18, 0, 18)[k % 3]
    body = illustrate.POSES["free"]
    pose = {**body, "hip": (d, -6), "back": (d * 0.7, 20), "head": (-d * 0.4, 72), "neck": (-d * 0.3, 52)}
    return illustrate.figure(pose) + [(2, _arc(-d * 0.7, 6, 82, 24, 0, 360, 14))]


def road_drill(k: int = 0) -> list:
    """A road drill breaking up the street: 0 biting, 1 the street cracked open under it."""
    hop = (0, 10)[k % 2]
    out = [(0, [[-46, 84 + hop], [46, 84 + hop]]), (0, _box(-20, 0 + hop, 20, 84 + hop)), (0, [[-9, hop], [0, -58 + hop], [9, hop]]),
           (1, [[-34, 34 + hop], [-48, 34 + hop]]), (1, [[34, 34 + hop], [48, 34 + hop]]), (1, [[-34, 54 + hop], [-54, 60 + hop]]), (1, [[34, 54 + hop], [54, 60 + hop]])]
    if k % 2 == 0:
        return out + [(2, [[-98, -60], [98, -60]])]
    return out + [(2, [[-98, -52], [-34, -60], [-14, -86], [0, -64], [18, -88], [36, -60], [98, -50]]), (2, [[-44, -46], [-62, -22]]), (2, [[46, -46], [64, -20]])]


def pushchair(k: int = 0) -> list:
    """A pushchair with its hood up: the wheels turn an eighth on the second step."""
    out = [(0, [[-50, 12]] + _arc(-4, 12, 46, 58, 180, 60, 5) + [[-4, 12]]), (0, [[-50, 12], [-38, -34], [42, -34], [54, 12], [-50, 12]]),
           (0, [[54, 12], [84, 66], [98, 62]]), (1, [[-26, -34], [-34, -62]]), (1, [[34, -34], [40, -62]])]
    a = math.radians(45 * (k % 2))
    for x in (-34, 40):
        out += [(1, _arc(x, -74, 20, 20, 0, 360, 8)), (2, [[x - 18 * math.cos(a), -74 - 18 * math.sin(a)], [x + 18 * math.cos(a), -74 + 18 * math.sin(a)]])]
    return out


def kerb_drain(k: int = 0) -> list:
    """A drain in the gutter: 0 its bars, 1 a flower growing out of it."""
    out = [(0, [[-98, -30], [98, -30]]), (0, [[-60, -44], [60, -44], [74, -92], [-74, -92], [-60, -44]])]
    out += [(0, [[x, -44], [x * 1.22, -92]]) for x in (-30, 0, 30)]
    if k % 2 == 0:
        return out
    petals = [[(30 if i % 2 else 14) * math.cos(math.pi * i / 6) + 8, (30 if i % 2 else 14) * math.sin(math.pi * i / 6) + 62] for i in range(13)]
    return out + [(2, [[0, -44], [-6, 0], [6, 34]]), (2, [[-5, -8], [-34, 10], [-28, -10], [-5, -8]]), (1, petals), (1, _arc(8, 62, 7, 7, 0, 360, 5))]


def pop_bottle(k: int = 0) -> list:
    """A plain bottle of red pop: 0 shut, 1 fizzing over, its cap in the air."""
    glass = [[-14, 62], [-14, 34], [-32, 6], [-32, -92], [32, -92], [32, 6], [14, 34], [14, 62]]
    out = [(0, glass), (1, [[-32, -18], [32, -18]]), (1, [[-32, -60], [32, -60]])]
    if k % 2 == 0:
        return out + [(1, _box(-17, 62, 17, 76))]
    return (_all(out, dy=-6) + [(1, [[24, 84], [54, 96]]), (1, [[-6, 60], [-20, 88], [-40, 74]]), (1, [[6, 60], [14, 82], [34, 60]]), (1, [[0, 62], [0, 98]])]
            + [(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((-12, -34), (10, -46))])


def touchline(k: int = 0) -> list:
    """A ball and the edge of a street pitch: 0 rolling for the line, 1 kept in, with the corner flag up."""
    x, turn = ((-34, 0), (6, 40))[k % 2]
    ball = _all([(0, _arc(0, 0, 40, 40, 0, 360, 12)), (1, _arc(0, 0, 15, 15, 90, 450, 5))] +
                [(1, [[15 * math.cos(math.radians(a)), 15 * math.sin(math.radians(a))], [39 * math.cos(math.radians(a)), 39 * math.sin(math.radians(a))]])
                 for a in (90, 162, 234, 306, 18)], turn=turn, dx=x, dy=-38)
    return ball + [(2, [[-98, -84], [66, -84], [96, -24]]), (0, [[66, -84], [66, 84]]), (1, [[66, 84], [(20, 26)[k % 2], 64], [66, 44]])]


def rhyme_book(k: int = 0) -> list:
    """A notebook of rhymes: 0 with a pencil on its first line, 1 further down, the lines filled in."""
    out = [(0, _box(-70, -92, 44, 84))] + [(0, [[-80, y], [-60, y]]) for y in (56, 16, -24, -64)]
    n = (1, 4)[k % 2]
    for i in range(n):
        y = 50 - 34 * i
        out.append((1, [[-46, y], [-28, y + 9], [-10, y - 3], [6, y + 9], [26, y]]))
    y = 50 - 34 * (n - 1)
    return out + [(2, [[28, y], [38, y + 20], [84, y + 62], [96, y + 48], [50, y + 6], [28, y]])] if k % 2 else out + [
        (2, [[28, y], [36, y + 14], [74, y + 46], [86, y + 32], [46, y], [28, y]])]


def kerb_phone(k: int = 0) -> list:
    """A phone: 0 dark, 1 ringing, shaken one way, 2 the other."""
    body = [(0, _box(-34, -72, 34, 72)), (0, [[-12, 60], [12, 60]]), (0, _box(-27, -52, 27, 48))]
    if k % 3 == 0:
        return body
    turn = (12, -12)[k % 3 - 1]
    face = [(1, _arc(0, 6, 15, 15, 0, 360, 7)), (1, [[-14, -34], [14, -34]])]
    rings = [(2, _arc(0, 0, r, r, a - 22, a + 22, 2)) for r in (74, 96) for a in (0, 180)]
    return _all(body + face, turn=turn) + rings


def ball_pass(k: int = 0) -> list:
    """A beach ball passed between two friends: 0 leaving, 1 at the top, 2 caught."""
    x, y = ((-46, 34), (0, 78), (46, 34))[k % 3]
    left = [(0, s) for _, s in illustrate.place(illustrate.figure("offer" if k % 3 else "wave", simple=True), 0.72, -74, -30)]
    right = [(1, s) for _, s in illustrate.place(illustrate.figure("offer" if k % 3 != 2 else "wave", simple=True), 0.72, 74, -30, True)]
    return left + right + [(2, _arc(x, y, 20, 20, 0, 360, 8)), (2, [[x - 19, y - 5], [x, y + 5], [x + 19, y - 5]])]


def tip_jar(k: int = 0) -> list:
    """A jar for tips: 0 a coin on its way in, 1 half full, another on its way."""
    out = [(0, [[-44, 44], [-54, 24], [-54, -82], [-42, -94], [42, -94], [54, -82], [54, 24], [44, 44], [-44, 44]])]
    coins = [(-28, -78), (6, -78), (36, -78)] + ([(-14, -50), (20, -50), (-32, -24)] if k % 2 else [])
    out += [(1, _arc(x, y, 13, 13, 0, 360, 6)) for x, y in coins]
    y = (78, 68)[k % 2]
    return out + [(2, _arc(0, y, 17, 17, 0, 360, 8)), (2, [[0, y - 8], [0, y + 8]])]


def deckchair(k: int = 0) -> list:
    """A striped deckchair in the sun: 0 empty, 1 the sun higher, somebody's hat left on it."""
    out = [(0, [[-84, 74], [54, -92]]), (0, [[-62, -92], [40, 8]]), (0, [[-46, -92], [70, -92]])]
    cloth = [[-80, 70], [-46, 8], [-6, -30], [38, 6]]
    out += [(1, cloth), (1, [[x + 14, y + 10] for x, y in cloth])]
    out += [(1, [[x, y], [x + 14, y + 10]]) for x, y in cloth[:1] + cloth[-1:]]
    cy = (40, 58)[k % 2]
    out += [(2, _arc(62, cy, 18, 18, 0, 360, 8))]
    out += [(2, [[62 + 24 * math.cos(math.radians(a)), cy + 24 * math.sin(math.radians(a))], [62 + 36 * math.cos(math.radians(a)), cy + 36 * math.sin(math.radians(a))]])
            for a in range(22 * (k % 2), 360, 60)]
    return out


def windup_teeth(k: int = 0) -> list:
    """Clockwork teeth on two feet: 0 shut, 1 wide open."""
    gap = (4, 34)[k % 2]
    row = lambda y, s: [[-64, y], [-64, y + 34 * s], [64, y + 34 * s], [64, y]]
    out = [(0, row(gap, 1)), (0, row(-gap, -1)), (1, [[-64, gap], [64, gap]]), (1, [[-64, -gap], [64, -gap]])]
    out += [(1, [[x, s * gap], [x, s * (gap + 24)]]) for x in (-32, 0, 32) for s in (-1, 1)]
    foot = -gap - 34
    out += [(2, [[x, foot], [x, foot - 18], [x + 22, foot - 18]]) for x in (-34, 18)]
    turn = 16 - 8 * (k % 2)
    return out + [(0, [[-64, gap], [-84, 0], [-64, -gap]]), (2, [[64, foot + 17], [78, foot + 17], [98, foot + 17 + turn], [98, foot + 17 - turn], [78, foot + 17]])]


def string_puppet(k: int = 0) -> list:
    """A puppet on strings: an arm up, then the other arm and a leg."""
    s = (1, -1)[k % 2]
    body = illustrate.place(illustrate.figure("dance1", simple=True), 0.62, 0, -34, s < 0)
    hand, other = (s * -24, 24), (s * 31, -6)
    return ([(2, [[-62, 92 + 5 * s], [62, 92 - 5 * s]])] + body
            + [(1, [[s * -58, 92 + 5], list(hand)]), (1, [[s * 58, 92 - 5], list(other)]), (1, [[0, 92], [-3 * s, 18]])])


def open_cage(k: int = 0) -> list:
    """A birdcage: 0 shut with a bird inside, 1 the door open and the bird away."""
    out = [(0, [[-60, -86], [-60, 14]] + _arc(-14, 14, 46, 52, 180, 0, 7) + [[32, -86], [-60, -86]]), (0, _arc(-14, 76, 9, 9, 270, -90, 5))]
    out += [(0, [[x, -86], [x, y]]) for x, y in ((-38, 58), (-14, 66))]
    bird = lambda x, y, z: [(1, [[x - 24 * z, y + 14 * z], [x - 8 * z, y + 10 * z], [x, y], [x + 8 * z, y + 10 * z], [x + 24 * z, y + 14 * z]])]
    if k % 2 == 0:
        return out + [(0, [[10, -86], [10, 58]])] + bird(-14, -30, 0.9)
    return out + [(2, [[32, -50], [70, -62], [70, -10], [32, 2]])] + bird(68, 52, 1.25) + [(1, [[40, 20], [48, 30]])]


def soapbox_cart(k: int = 0) -> list:
    """A home-made go-kart with its driver: 0 set off, 1 flat out, streaks behind it."""
    a = 40 * (k % 2)
    out = [(0, [[-70, -46], [-70, -14], [-30, -14], [-22, -30], [70, -30], [90, -46], [-70, -46]]), (0, [[-46, -14], [-34, 24], [2, -4], [22, 4], [22, -28]]),
           (1, _arc(-34, 44, 18, 18, 0, 360, 7)), (1, [[-34, 62], [-14, 60]])]
    for x, r in ((-48, 24), (60, 20)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        out += [(1, _arc(x, -60, r, r, 0, 360, 8)), (1, [[x - r * c, -60 - r * s], [x + r * c, -60 + r * s]])]
    if k % 2:
        out = _all(out, dx=8, turn=4) + [(2, [[-98, y], [-98 + w, y]]) for y, w in ((36, 34), (8, 20), (-24, 16))]
    return out


def spiral_ball(k: int = 0) -> list:
    """An American football in flight: its laces up, then rolled round."""
    top = [[-92, 0], [-58, 34], [0, 48], [58, 34], [92, 0]]
    y = (12, -14)[k % 2]
    out = [(0, top + [[-x, -v] for x, v in top[1:]]), (1, [[-34, y], [34, y]]), (2, [[-64, 30], [-58, 0], [-64, -30]]), (2, [[64, 30], [58, 0], [64, -30]])]
    return _all(out + [(1, [[x, y - 9], [x, y + 9]]) for x in (-22, 0, 22)], turn=(18, 26)[k % 2])


def bend_back(k: int = 0) -> list:
    """An arrow that goes off, turns round and comes home: 0 setting off, 1 all the way back to a front door."""
    if k % 2 == 0:
        return [(0, [[-90, -40], [10, -40]] + _arc(10, 10, 50, 50, -90, 60, 6)), (0, [[14, 74], [36, 52], [48, 82]])]
    return [(0, [[-20, -40], [30, -40]] + _arc(30, 10, 50, 50, -90, 90, 7) + [[-22, 60]]), (0, [[2, 80], [-22, 60], [2, 40]]),
            (1, [[-88, -70], [-88, 30], [-62, 62], [-36, 30], [-36, -70], [-88, -70]]), (1, [[-72, -70], [-72, -26], [-52, -26], [-52, -70]])]


MINE = {
    "lamp_bunting": icons.Icon(lamp_bunting, 4, {11: 130}, "a string between two lamp posts: bare, three flags, seven, swinging with the lamps lit"),
    "tied_ends": icons.Icon(tied_ends, 3, {11: 130}, "two loose ends of string, nearer, tied in a bow"),
    "volume_knob": icons.Icon(volume_knob, 3, {11: 110}, "an amplifier's knob: low, half way, full"),
    "lemonade_toast": icons.Icon(lemonade_toast, 2, {11: 130}, "two glasses of lemonade, then clinked"),
    "lemonade_jug": icons.Icon(lemonade_jug, 2, {11: 110}, "a jug of lemonade, then pouring"),
    "paper_fan": icons.Icon(paper_fan, 4, {8: 146}, "a paper fan opening a third at a time"),
    "record_bag": icons.Icon(record_bag, 3, {11: 130}, "a record bag; a record half out; the record in the air"),
    "quiz_sheet": icons.Icon(quiz_sheet, 2, {11: 110}, "a quiz paper, then marked"),
    "pop_balloon": icons.Icon(pop_balloon, 2, {11: 130}, "a balloon and a pin, then the pieces"),
    "wash_line": icons.Icon(wash_line, 2, {11: 150}, "banknotes pegged out on a washing line, swinging"),
    "key_in_lock": icons.Icon(key_in_lock, 2, {11: 110}, "a padlock and its key, then sprung open"),
    "lamplit_reindeer": icons.Icon(lamplit_reindeer, 2, {11: 130}, "a reindeer's head, then its nose shining"),
    "shades_pair": icons.Icon(shades_pair, 2, {11: 150}, "two friends in sunglasses nodding together"),
    "hoop_dancer": icons.Icon(hoop_dancer, 3, {11: 150}, "somebody winding a hoop round their waist"),
    "road_drill": icons.Icon(road_drill, 2, {11: 200}, "a road drill, then the street cracked open"),
    "pushchair": icons.Icon(pushchair, 2, {11: 130}, "a pushchair rolling"),
    "kerb_drain": icons.Icon(kerb_drain, 2, {11: 110}, "a drain in the gutter, then a flower growing out of it"),
    "pop_bottle": icons.Icon(pop_bottle, 2, {11: 130}, "a plain bottle of pop, then fizzing over"),
    "touchline": icons.Icon(touchline, 2, {11: 130}, "a ball rolling for the edge of the pitch, then kept in"),
    "rhyme_book": icons.Icon(rhyme_book, 2, {11: 110}, "a notebook and pencil, the page filling up"),
    "kerb_phone": icons.Icon(kerb_phone, 3, {11: 170}, "a phone, then ringing"),
    "ball_pass": icons.Icon(ball_pass, 3, {11: 130}, "a beach ball passed from one friend to another"),
    "tip_jar": icons.Icon(tip_jar, 2, {11: 110}, "a tip jar filling with coins"),
    "deckchair": icons.Icon(deckchair, 2, {11: 110}, "a striped deckchair in the sun"),
    "windup_teeth": icons.Icon(windup_teeth, 2, {11: 150}, "clockwork teeth, shut then open"),
    "string_puppet": icons.Icon(string_puppet, 2, {11: 150}, "a puppet dancing on its strings"),
    "open_cage": icons.Icon(open_cage, 2, {11: 110}, "a bird in a cage, then the door open and the bird away"),
    "soapbox_cart": icons.Icon(soapbox_cart, 2, {11: 150}, "a home-made go-kart, then flat out"),
    "spiral_ball": icons.Icon(spiral_ball, 2, {6: 165}, "an American football in flight"),
    "bend_back": icons.Icon(bend_back, 2, {11: 130}, "an arrow setting off, then turning for home"),
}
icons.add(MINE, {
    "lamp_bunting": (3, {"party", "summer"}), "tied_ends": (2, {"story"}), "volume_knob": (3, {"music"}), "lemonade_toast": (3, {"party", "summer"}),
    "lemonade_jug": (2, {"summer"}), "paper_fan": (3, {"party", "summer"}), "record_bag": (3, {"music"}), "quiz_sheet": (2, {"story"}),
    "pop_balloon": (4, {"party"}), "wash_line": (3, {"story"}), "key_in_lock": (2, {"story"}), "lamplit_reindeer": (3, {"animal"}),
    "shades_pair": (3, {"party", "people"}), "hoop_dancer": (4, {"party", "people"}), "road_drill": (4, {"story"}), "pushchair": (2, {"story"}),
    "kerb_drain": (2, {"story"}), "pop_bottle": (3, {"party", "summer"}), "touchline": (3, {"sport"}), "rhyme_book": (2, {"music"}),
    "kerb_phone": (3, {"story"}), "ball_pass": (3, {"summer", "people"}), "tip_jar": (2, {"story"}), "deckchair": (2, {"summer"}),
    "windup_teeth": (3, {"story"}), "string_puppet": (3, {"story"}), "open_cage": (2, {"animal"}), "soapbox_cart": (4, {"story"}),
    "spiral_ball": (4, {"sport"}), "bend_back": (2, {"story"}),
})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "I Know There's Gonna Be (Good Times)"
ARTIST = "Jamie xx, Young Thug, Popcaan"
AUDIO = "music/good-times-jamie-xx.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "good-times-jamie-xx-lyrics.txt"
DURATION = 213.630
BPM = 89.5
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 2.150
G = m.Grid(BPM)

SECTIONS = [(-1, "the voices alone"), (4, "Popcaan: setting up"), (8, "hook 1: the first box"), (12, "Young Thug 1: up the street"),
            (22, "Young Thug 1: stop-time"), (24, "Young Thug 1: the quiz"), (28, "Young Thug 1: bass under a blanket"), (32, "Popcaan: the wine"),
            (36, "hook 2: the tower"), (40, "Young Thug 2: the kerb"), (48, "Young Thug 2: shade, no bass"), (52, "Young Thug 2: bass back"),
            (56, "Popcaan: the wine again"), (60, "hook 3: RAINBOW"), (68, "dusk: haze"), (75.7, "the credits")]
DROPS = (8, 24, 36, 52, 60, 72)              # the bars the bass comes (back) in on: each out of the dark
PEAK, PEAK_END = 60, 68                      # the only bars the rainbow is allowed in
HAZE_FROM, HAZE_END = 68, 75.7               # nothing drawn here: only beams in the air
BLACKOUT = 1.10                              # seconds of dark before a drop: about a beat and a half
BUILTINS = {(32, 0): "prog:animation_b:3", (48, 1.4): "prog:animation_a:35"}      # a dancer; a palm beach: two bars each
HAZE_DROPS = tuple(n for r in [random.Random("good-times-jamie-xx")] for n in DROPS if r.random() < 1 / 3)

# The bass, in sixteenths of a bar: a two-bar figure (three, three, and a long one with a pickup; then the answer, with two
# more). Every list of beams in the bass sections steps on these and on nothing else. The bars that break the figure are named.
FIGURE = ((0, 3, 6, 14), (0, 3, 6, 10, 12))
BREAKS = {11: (0, 3, 6), 18: (4, 6, 14), 21: (0, 3, 6, 10, 12, 14), 22: (0, 14), 23: (0, 12, 14), 40: (14,), 53: (0, 3, 6, 12, 14), 55: (0, 3, 6)}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


def thumps(n: int) -> tuple:
    """The sixteenths of bar n the bass hits on."""
    return BREAKS.get(n, FIGURE[n % 2])


# Where each line of the page starts (bar, beat). See the docstring for how it was measured.
SUNG = ((-1, 2.05), (1, 1.1), (3, 1.1),
        (4, .75), (5, 1.1), (6, 1.1), (7, 1.1),
        (8, 0), (9, 1.1), (10, 1.2),
        (12, 0), (12, 2.7), (13, 2.6), (14, 2.55), (16, 2), (17, 1.4), (18, 1), (18, 3), (20, 1.4), (21, 1.6), (22, 1.2), (23, 1.4),
        (24, 1.3), (24, 3.6), (25, 3.7), (26, 3.6), (28, 1.6), (29, 1.55), (30, 1.3), (31, 1.15),
        (31, 3.7), (32, 3.1), (33, 3.1), (34, 3.1), (36, 0), (37, 1.1), (38, 1.15), (39, .9),
        (39, 3.5), (40, 2.1), (41, 2.2), (42, 2.6), (44, .2), (44, 3.7), (45, 3.1), (46, 3.6), (47, 3.5), (48, 1.4), (49, 2.1), (50, 2.7),
        (51, 3.2), (52, 3), (53, 2.65), (54, 2.65), (55, 3.7), (56, 3.1), (57, 3.1), (58, 3.1),
        (60, 0), (61, 1.1), (62, 1.15), (63, .9), (64, 0), (65, 1.1), (66, 1.2), (67, 1.1),
        (73, 2), (75, 3), (77, 1.55), (77, 3.05))
OWN_WORDS = ("GOOD", "GOOD TIMES", "JAMIE XX", "POPCAAN", "YOUNG THUG", "YOUNG THUG POPCAAN")
# The only other words that may be shown, under the picture on this bar and beat: (line, place in the line, digest).
# Another page, or none, and the picture is there alone.
VOCALS = {(5, 3.05): (5, 5, "e8e08d27db8e"), (17, 1.4): (16, 4, "96d61fe343dd"), (22, 1.5): (21, 5, "6f8860eb5103"), (44, 3.9): (44, 8, "67ac0d4a598e")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, dealt out in order whatever headers the page has."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and " - " in lines[0] and TITLE.split(" (")[0].lower() in lines[0].lower():      # the page's own heading
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
            for i, ((n, beat), text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]
    return rows, [f"{len(lines)} lines on the page for {len(rows)} sung"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, in capitals, if the page has the very word expected there."""
    if at not in VOCALS:
        return None
    line, place, digest = VOCALS[at]
    words = re.findall(r"[a-z0-9]+", (rows[line - 1].text or "").lower())
    if not -len(words) <= place < len(words) or hashlib.sha256(words[place].encode()).hexdigest()[:12] != digest:
        return None
    return words[place].upper()


# --- the sound system: the show's motif ----------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
STAGES = ("one box", "two boxes", "a tower", "two towers", "the wall")


def _cabinet(x: float, y: float, w: float, h: float, kick: int, small: bool = False) -> list:
    """One speaker cabinet, its cone pushed out on a kick."""
    r = min(w, h) * (0.40 if kick else 0.31)
    out = [(0, _box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)), (1, _arc(x, y, r, r, 90, 450, 8 if small else 12))]
    return out if small else out + [(2, _arc(x, y, r * 0.42, r * 0.42, 90, 450, 6))]


def sound_system(stage: int, kick: int = 0) -> list:
    """The stack at the kerb. It gains a box each time the bass comes back: one, two, a tower of three, two towers with bunting
    strung between them, then the whole wall."""
    if stage == 0:
        out = _cabinet(0, -10, 130, 150, kick)
        return out + ([(2, _arc(0, -10, 92, 92, a - 20, a + 20, 3)) for a in (0, 180)] if kick else [])
    if stage == 1:
        return _cabinet(0, -48, 118, 92, kick) + _cabinet(0, 46, 100, 84, 1 - kick)
    if stage == 2:
        return _cabinet(0, -62, 124, 70, kick) + _cabinet(0, 6, 104, 58, 1 - kick) + _cabinet(0, 62, 82, 46, kick, True)
    flags = []
    if stage == 3:
        for s in (-1, 1):
            flags += _cabinet(s * 66, -56, 60, 76, kick, True) + _cabinet(s * 66, 18, 50, 62, 1 - kick, True)
        string = [[x, 50 + 22 * (x / 66) ** 2] for x in (-66, -33, 0, 33, 66)]
        tri = [(-44, 60), (-15, 52), (15, 52), (44, 60)]
    else:
        for s in (-1, 1):
            flags += _cabinet(s * 72, -66, 52, 58, kick, True) + _cabinet(s * 72, -8, 46, 50, 1 - kick, True) + _cabinet(s * 72, 38, 40, 38, kick, True)
        flags += _cabinet(0, -58, 74, 74, 1 - kick, True)
        string = [[x, 62 + 26 * (x / 72) ** 2] for x in (-72, -36, 0, 36, 72)]
        tri = [(-48, 72), (-16, 64), (16, 64), (48, 72)]
    lean = (6, -6)[kick]
    return flags + [(2, string)] + [(1, [[x - 11, y], [x + lean, y - 28], [x + 11, y]]) for x, y in tri]


# --- the title words, a different way each time ---------------------------------------------------------------------

def on_a_string(text: str, scheme: str, budget: int, y: float = 190, drop: float = 70, height: float = 150, half: float = 300, shift: int = 0) -> list:
    """Letters hung along a string like bunting, each tipped to the slope of the string where it hangs."""
    colors, letters, n = m.SCHEMES[scheme], [], shift
    line = lambda x: y - drop * (1 - (x / 330) ** 2)
    for strokes in m.glyph_strokes(text, "Futural", height, 0, half):
        if not strokes:
            continue
        xs = [p[0] for stroke in strokes for p in stroke]
        cx, top = (min(xs) + max(xs)) / 2, max(p[1] for stroke in strokes for p in stroke)
        tilt = math.atan(1.6 * drop * cx / 330 ** 2)
        c, d = math.cos(tilt), math.sin(tilt)
        letters += art.to_points([[[cx + (x - cx) * c - (v - top) * d, line(cx) - 14 + (x - cx) * d + (v - top) * c] for x, v in stroke]
                                  for stroke in strokes], art.COLORS[colors[n % len(colors)]], steps=2)
        n += 1
    string = art.to_points([[[x, line(x)] for x in range(-330, 331, 110)]], art.COLORS["white"], steps=2)
    return m.shape_fit(letters, budget - len(string)) + string


def two_strings(scheme: str, budget: int) -> list:
    """The two title words, one to a string, one string above the other."""
    first = round(budget * .52)
    return on_a_string("GOOD", scheme, first, 320, 60, 150, 215) + on_a_string("TIMES", scheme, budget - first, 40, 60, 160, 255, shift=4)


def cones(front: str, cone: str, dust: str, budget: int) -> list:
    """GOOD TIMES with the two round letters of its first word as speaker cones."""
    letters, rings = [], []
    for word, y in (("GOOD", 100), ("TIMES", -110)):
        for ch, strokes in zip(word, m.glyph_strokes(word, "Futural", 165, y, 285)):
            if ch != "O":
                letters += art.to_points(strokes, art.COLORS[front], steps=2)
                continue
            xs, ys = zip(*(p for stroke in strokes for p in stroke))
            cx, cy, r = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(ys) - min(ys)) / 2
            rx = (max(xs) - min(xs)) / 2
            rings += art.to_points([_arc(cx, cy, rx, r, 90, 450, 10)], art.COLORS[cone], steps=2)
            rings += art.to_points([_arc(cx, cy, rx * .42, r * .42, 90, 450, 6)], art.COLORS[dust], steps=2)
    return m.shape_fit(letters, budget - len(rings)) + rings


def good_times(k: int, room: int) -> tuple[list, dict, str]:
    """(points, motion, how) of the k-th time the title words go up."""
    room = min(room, 150)
    two = lambda a, b, budget, h=150: (m.lettering("GOOD", "Futural", a, h, y=98, budget=round(budget * .46), width=250) +
                                       m.lettering("TIMES", "Futural", b, h, y=-98, budget=budget - round(budget * .46), width=280))
    if k == 0:
        rays = m.rays_round(8, "cyan", 268, 330)
        return two("gold", "white", room - len(rays), 135) + rays, {11: 118}, "with the sun's rays round them"
    if k == 1:
        return two_strings("aqua", room), {11: 122}, "hung on two strings"
    if k == 2:
        lines = m.sheets((-318, 0, 318), "white")
        return two("violet", "gold", room - len(lines), 160) + lines, {11: 124}, "pink over yellow, between three beams"
    if k == 3:
        bunting = icons.render([(0, [[-100, 100], [0, 72], [100, 100]])] + [(1, [[x - 9, 82 + abs(x) * .16], [x, 58 + abs(x) * .16], [x + 9, 82 + abs(x) * .16]]) for x in (-60, -20, 20, 60)],
                               ("yellow", "purple"), 330)
        return bunting + m.lettering("GOOD TIMES", "Futural", "champagne", 170, y=-60, budget=room - len(bunting), width=315), {11: 126}, "under the bunting"
    if k == 4:
        return cones("purple", "yellow", "white", room), {11: 128}, "with speaker cones for its round letters"
    if k == 5:
        return two("rainbow", "rainbow", room, 170), {11: 128}, "a colour a letter"
    return two_strings("rainbow", room), {11: 130}, "hung on two strings, every colour"


def announce(name: str, a: str, b: str, budget: int) -> list:
    """A deejay announced over the sound system: the name between two horns of light."""
    fans = m.segs([((s * 330, y), (s * 250, y * .35)) for s in (-1, 1) for y in (-250, 250)], b)
    return (m.stacked(name.split(), "Futural", a, budget - len(fans), scale=0.8) if " " in name else m.lettering(name, "Futural", a, 150, budget=budget - len(fans), width=315)) + fans


def credit_card() -> list:
    """The three names, one under the other."""
    return (m.lettering("JAMIE XX", "Futural", "white", 125, y=205, budget=42, width=250) + m.lettering("YOUNG THUG", "Futural", "gold", 125, y=0, budget=66, width=320)
            + m.lettering("POPCAAN", "Futural", "cyan", 125, y=-205, budget=50, width=280))


def title_card() -> list:
    """The whole title in three lines."""
    return m.stacked(["I KNOW THERE'S", "GONNA BE", "GOOD TIMES"], "Futural", "champagne", 158)


# --- the score ------------------------------------------------------------------------------------------------------

NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}
# What a thump of the bass throws up: a graphic and what it shrinks to until the next one
CONE = ((m.SAW_RING, "arcs"), (m.RING, "arcs"), (m.IRIS, "arcs"), (m.DASH_RING, "arcs"))
FLAGS = ((m.WEDGES, "lines"), (m.VEE, "lines"), (m.TRIANGLE, "lines"), (m.FAN5, "lines"))
SUNS = ((m.STAR12, "lines"), (m.SUN, "arcs"), (m.STAR8, "lines"), (m.SAW_RING, "arcs"))
CRATES = ((m.BOX, "lines"), (m.X, "lines"), (m.DIAMOND, "lines"), (m.CROSS, "lines"))
WHEELS = ((m.PINWHEEL, "lines"), (m.PETALS, "arcs"), (m.BLADES, "lines"), (m.SWIRL, "arcs"))
BEAMS = ((m.BARS, "lines"), (m.FAN5, "lines"), (m.X, "lines"), (m.Y3, "lines"))


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 285, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows = rows
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], NO_PULSE(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, note: str, size: float = 285, move: dict | None = None, extra: list | None = None,
             **how) -> show.Cue | None:
        """One of the pictures; if the page has the word that belongs to this moment (VOCALS), it goes under it."""
        move = NO_PULSE(move or icons.ICONS[name].motion) or {11: 130}
        said = key_word(self.rows, (n, beat))
        if said:
            pts, room = P(name, k, colors, 150, y=160, **how), min(self.room(bar(n, beat)), 150)
            if m.readable(said, "Futural", room - len(pts)):
                letters = m.lettering(said, "Futural", {"yellow": "gold", "purple": "violet"}.get(colors[1], colors[1]), 150, y=-165, budget=room - len(pts), width=305)
                return self.pic(n, beat, note + ", and the line's word", pts + letters, {11: 118}, text=said, look=f"icon:{name}")
        return self.pic(n, beat, note, P(name, k, colors, size, **how) + (extra or []), move, look=f"icon:{name}")

    def stack(self, n: float, beat: float, stage: int, kick: int, colors: tuple, move: dict | None = None, **how) -> show.Cue | None:
        cue = self.pic(n, beat, f"THE SOUND SYSTEM: {STAGES[stage]}{', the cones out' if kick else ''}",
                       icons.render(sound_system(stage, kick), colors, 325, **how), move or {11: 140}, look="stack")
        if cue:
            cue.stage = stage
        return cue

    def words(self, n: float, beat: float, k: int) -> show.Cue | None:
        """The title words, the k-th way."""
        points, move, how = good_times(k, room := self.room(bar(n, beat)))
        if room < 72:                                      # fewer than this and a round letter is a diamond
            self.missed.append(f"{where(bar(n, beat))} beat {beat}: GOOD TIMES (room for {room})")
            return None
        return self.pic(n, beat, f"GOOD TIMES, {how}", points, move, text="GOOD TIMES", look=f"title:{k}")

    def specs(self, n: float, beat: float, label: str, scenes: list, look: str) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.105
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def bass(self, n: int, beat: float, beats: float, looks: tuple, colors: tuple, label: str, k: int = 0, own: bool = False, late: float = 0.4) -> show.Cue | None:
        """Beams on the bass: from bar n + beat, for `beats`, one flash on every thump (FIGURE, BREAKS), shrinking away until
        the next. own: every colour (the peak only). The thumps keep their places whatever beat the list starts on, so where the wire
        needs it the list starts a little later (up to `late` beats) and nothing slips."""
        for i in range(round(late / .05) + 1):
            cue = self._thumps(n, round(beat + .05 * i, 2), round(beats - .05 * i, 2), looks, colors, label, k, own)
            if cue or i == round(late / .05):
                return cue
            self.missed.pop()

    def _thumps(self, n: int, beat: float, beats: float, looks: tuple, colors: tuple, label: str, k: int, own: bool) -> show.Cue | None:
        from .. import library
        tones = library.program_colors(colors)
        start, end = beat * 4, (beat + beats) * 4
        hits = [16 * j + h for j in range(int(end // 16) + 1) for h in thumps(n + j) if start - .01 <= 16 * j + h < end - .01]
        steps = []                                                     # (sixteenth it starts on, spec)
        lead = not hits or hits[0] - start > .6                        # less than a tenth of a second: open on the thump
        if lead:
            steps.append((start, m.spec(looks[k % 4][0], looks[k % 4][1], color=tones[-1], size=60, rotate=240, zoom=215)))
        for i, h in enumerate(hits):
            picture, group = looks[(i + k) % len(looks)]
            until = hits[i + 1] if i + 1 < len(hits) else end
            light = {"color": m.OWN, "flow": 215} if own else {"color": tones[i % len(tones)]}
            steps.append((h if i or lead else start, m.spec(picture, group, **light, rotate=(250, 205)[i % 2], hmove=(215, 0)[(i + k) % 2], vmove=(0, 215)[(i + k) % 2])))
            if until - h >= 3 and len(steps) < 9:
                steps.append((h + 1.5, m.spec(picture, group, **light, size=70, rotate=(250, 225)[i % 2], zoom=225)))
        edges = [round((at - start) * BEAT / 4 * 10) for at, _ in steps] + [round((end - start) * BEAT / 4 * 10)]
        scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (_, (g, p, ch)), a, b in zip(steps, edges, edges[1:])]
        cue = self.specs(n, beat, label, scenes[-1:] + scenes[:-1], "bass")
        if cue:
            cue.hits = hits
        return cue

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn, k = m.PATTERNS[name], k % 4
        looks = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            looks = m.busy(looks, wrap)
        elif wrap == "rainbow":
            looks = m.also(m.tint(looks, m.OWN), flow=(200, 250)[k % 2])
        looks = looks[:steps]
        return self.specs(n, beat, f"{a} and {b} beams: {name}" if wrap != "rainbow" else f"beams in every colour: {name}",
                          G.fit(looks, beats) if len(looks) > 1 else G.hold(looks[0]), f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple | None, move: dict | None = None, beats: float = 4) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        kind, _, what = name.partition(":")
        if step.scenes:
            return self.specs(n, beat, "the projector's own drawing: " + library.get(name).note if kind == "prog" else f"{kind}: {what.replace('_', ' ')}", step.scenes, name)
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[kind]
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if kind == "logo" else step.points
        return self.pic(n, beat, f"{note}: {what.replace('_', ' ')}", points, move or NO_PULSE(step.motion or {}) or {8: 150}, look=name)

    def hit(self, n: int, beats: float, looks: tuple, colors: tuple, label: str, k: int = 0, own: bool = False) -> None:
        """The dark, then the first thump exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.bass(n, 0, beats, looks, colors, label, k, own, late=0)

    def rise(self, n: int, beat: float, colors: tuple, label: str) -> None:
        """Stars flashing faster and faster, from bar n + beat to the dark before the next bar."""
        from .. import library
        tones = library.program_colors(colors)
        lit = lambda i: m.spec((m.STAR8, m.STAR12)[i % 2], color=tones[i % len(tones)], rotate=(64 - 7 * i) % 65, zoom=225)
        self.specs(n, beat, label, G.riser(lit, 4 - BLACKOUT / BEAT - beat, 0.3, 0.1), "riser")


SKY = ("cyan", "white")
SUN = ("yellow", "white", "cyan")
STREET = ("cyan", "yellow", "white")
PINK = ("purple", "cyan", "white")
WINE = ("purple", "yellow", "white")
SHADE = ("yellow", "white", "cyan")


def _voices(s: Score) -> None:
    """Bars -1 to 3, voices and nothing else. The two title words go up on a string as they are held, the sun over the roofs, then a
    street gets ready: a bare string between two lamp posts, three flags, seven. The deejays are announced as they step up."""
    s.pic(-1, 2.05, "GOOD, hung on a string, as it is held", on_a_string("GOOD", "aqua", 76, 170, 70, 210, 235), {11: 116}, text="GOOD", look="title:first")
    s.words(0, .3, 1)
    roofs = m.segs([((-330, -190), (330, -190))], "white") + icons.render([(0, _arc(0, -60, 58, 58, 0, 180, 9))] + [
        (1, [[74 * math.cos(math.radians(a)), -60 + 74 * math.sin(math.radians(a))], [104 * math.cos(math.radians(a)), -60 + 104 * math.sin(math.radians(a))]])
        for a in range(0, 181, 30)], ("yellow", "yellow"), 300)
    s.pic(0, 1.95, "the voices again: the sun coming up at the end of the street", roofs, {11: 124}, look="sunrise")
    s.lib(0, 3.4, "haze:searchlights", SKY)
    s.icon(1, 1.1, "lamp_bunting", 0, ("white", "cyan", "yellow"), "line 2: two lamp posts and a bare string", 320)
    s.icon(1, 2.7, "lamp_bunting", 1, ("white", "cyan", "yellow"), "line 2, the held word: the first three flags", 320)
    s.icon(2, .8, "lamp_bunting", 3, ("white", "cyan", "yellow"), "line 2, the next: the string full, the lamps lit", 320)
    s.pic(2, 2.6, "announced: JAMIE XX", announce("JAMIE XX", "white", "cyan", 95), {11: 116}, text="JAMIE XX", look="credit")
    s.icon(3, 1.1, "record_bag", 0, ("cyan", "white", "yellow"), "line 3, the slide down: a record bag")
    s.icon(3, 2.45, "record_bag", 2, ("cyan", "yellow", "white"), "line 3, the leap up: a record out of the bag")
    s.pic(4, 0, "announced: POPCAAN", announce("POPCAAN", "gold", "white", 70), {11: 118}, text="POPCAAN", look="credit")


def _setting_up(s: Score) -> None:
    """Bars 4-7: the first verse, a steel pan and no bass. Lemonade colours."""
    s.icon(4, 1.75, "tied_ends", 0, SUN, "Popcaan, line 1: two loose ends of string", 310)
    s.icon(4, 3, "tied_ends", 2, SUN, "Popcaan, line 1: tied in a bow", 310)
    s.icon(5, 1.1, "volume_knob", 0, SUN, "Popcaan, line 2: the amplifier's knob, low")
    s.icon(5, 3.05, "volume_knob", 2, SUN, "Popcaan, line 2: as far as it goes", 310, {11: 170})
    s.icon(6, 1.2, "lemonade_toast", 0, SUN, "Popcaan, line 3: two glasses of lemonade")
    s.icon(6, 2.7, "lemonade_toast", 1, SUN, "Popcaan, line 3: clinked", 310)
    s.icon(7, .3, "lemonade_jug", 0, SUN, "Popcaan, line 4: a jug with a slice in it")
    s.icon(7, 1.6, "lemonade_jug", 1, SUN, "Popcaan, line 4: and one poured", 310)


def _hook_1(s: Score) -> None:
    """Bars 8-11: the bass at last. One speaker box at the kerb, its cone out; the title words in the sun's rays; a paper fan."""
    s.hit(8, 1.4, CONE, SUN, "THE BASS COMES IN: a cone kicks on every thump, yellow and white")
    s.stack(8, 1.5, 0, 1, ("yellow", "white", "cyan"), {11: 235})
    s.words(8, 3.1, 0)
    s.bass(9, .5, 2.4, SUNS, SUN, "hook: suns on the bass, yellow, white and blue", 1)
    s.icon(9, 1.9, "paper_fan", 1, ("yellow", "cyan", "white"), "hook, line 2: a paper fan, a third open", 480, {8: 185})
    s.icon(9, 3.2, "paper_fan", 3, ("yellow", "cyan", "white"), "hook, line 2: the fan right open", 500, {8: 205})
    s.bass(10, .85, 1.85, CONE, ("cyan", "yellow"), "hook: cones, blue and yellow", 2)
    s.lib(10, 2.4, "logo:knot_halo", ("yellow", "white"), {8: 195})
    s.bass(11, 0, 1.5, FLAGS, SUN, "hook: flags on the last three thumps before the bass drops out", 0)
    s.pic(11, 2, "announced: YOUNG THUG", announce("YOUNG THUG", "cyan", "yellow", 110), {11: 120}, text="YOUNG THUG", look="credit")


def _up_the_street(s: Score) -> None:
    """Bars 12-23: his first verse. Bass beams on the bar line, the line's picture where the line starts."""
    a, b = STREET, ("yellow", "cyan", "white")
    s.bass(12, 0, 1.5, FLAGS, a, "verse: flags on the bass", 1)
    s.icon(12, 1.5, "lemonade_toast", 1, b, "Thug, line 1: glasses up")
    s.icon(12, 2.8, "lowrider", 1, a, "Thug, line 2: a car pulls up", 300, {11: 150})
    s.bass(13, .1, 1.4, CRATES, a, "verse: crates on the bass", 0)
    s.icon(13, 1.45, "house_row", 1, ("cyan", "yellow", "white"), "Thug, line 2: the houses, their lamps on", 310, {11: 130})
    s.beam(13, 3, "lattice", "yellow", "cyan", 0, 1, steps=4)
    s.bass(14, 0, 1.4, WHEELS, a, "verse: wheels on the bass", 0)
    s.icon(14, 1.45, "needle_down", 0, b, "Thug, line 3: a record, turning", 300, {6: 170})
    s.beam(14, 3, "ladder", "cyan", "white", 1, 1, steps=4)
    s.bass(15, 0, 1.4, CONE, b, "verse: cones on the bass", 1)
    s.lib(15, 1.6, "logo:knot_diamond", ("cyan", "yellow"), {8: 165})
    s.beam(15, 3.15, "gate_rush", "cyan", "yellow", 1, 1, steps=4)
    s.bass(16, 0, 1.6, SUNS, a, "verse: suns on the bass", 0)
    s.icon(16, 1.95, "stopwatch", 0, b, "Thug, line 5: a stopwatch", 290, {11: 150})
    s.icon(16, 3.1, "stopwatch", 2, ("white", "yellow"), "Thug, line 5: again, its hand half way round", 310, {11: 170})
    s.icon(17, 1.4, "sand_timer", 0, a, "Thug, line 6: sand running out", 290, {11: 150})
    s.bass(17, 3, 1.45, BEAMS, a, "verse: fingers of light on the bass", 0)
    s.bass(18, 1, 2, BEAMS, b, "verse: the bass a beat late", 1)
    s.icon(18, 2.9, "soapbox_cart", 0, a, "Thug, line 8: a home-made kart sets off", 300)
    s.lib(19, .2, "geo:horizon_grid_run", ("yellow", "cyan"))
    s.icon(19, 1.6, "soapbox_cart", 1, b, "Thug, line 8: flat out", 315, {11: 190})
    s.bass(19, 2.9, 1.2, WHEELS, a, "verse: wheels on the bass", 2)
    s.icon(20, .3, "soapbox_cart", 0, ("white", "cyan", "yellow"), "Thug, line 8: over the line", 290, {8: 165})
    s.icon(20, 1.6, "spiral_ball", 0, b, "Thug, line 9: a ball thrown", 300)
    s.icon(20, 2.7, "spiral_ball", 1, ("white", "yellow", "cyan"), "Thug, line 9: spinning down the street", 325, {6: 205})
    s.bass(21, 0, 1.4, FLAGS, a, "verse: flags on the bass", 3)
    s.icon(21, 1.4, "crown", 1, b, "Thug, line 10: a crown", 290, {8: 160})
    s.bass(21, 2.75, 1.2, CONE, ("white", "yellow"), "verse: three thumps together", 0)
    s.bass(22, 0, 1, SUNS, ("white",), "STOP-TIME: one thump, and nothing under him", 0)
    s.icon(22, 1.5, "headphones", 0, a, "Thug, line 11: headphones", 290)
    s.bass(23, 0, 1, SUNS, ("white",), "STOP-TIME: one thump again", 2)
    s.icon(23, 1.3, "signature", 2, b, "Thug, line 12: a pen going over the page", 290, {11: 130})


def _the_quiz(s: Score) -> None:
    """Bars 24-31: the bass back and the box doubled; then the bass goes under a blanket and the beams go soft. Pink comes in."""
    a, b = PINK, ("cyan", "purple", "white")
    s.hit(24, 1.3, CONE, a, "THE BASS BACK: cones, pink, blue and white", 2)
    s.icon(24, 1.4, "quiz_sheet", 0, b, "Thug, line 13: a quiz paper")
    s.icon(24, 2.7, "pop_balloon", 1, a, "Thug, line 13: a balloon goes pop", 325, {6: 190})
    s.icon(25, 0, "wash_line", 0, ("white", "cyan", "purple"), "Thug, line 14: banknotes on a washing line", 325)
    s.stack(25, 1.5, 1, 1, ("purple", "cyan", "white"), {11: 170})
    s.bass(25, 2.95, 1.45, FLAGS, a, "verse: flags on the bass", 0)
    s.icon(26, .4, "key_in_lock", 0, ("purple", "white", "cyan"), "Thug, line 15: a padlock and its key")
    s.icon(26, 1.65, "key_in_lock", 1, ("purple", "white", "cyan"), "Thug, line 15: sprung open", 300, {11: 160})
    s.bass(26, 3.15, 1.3, CRATES, b, "verse: crates on the bass", 1)
    s.icon(27, .5, "lamplit_reindeer", 0, b, "Thug, line 16: a reindeer")
    s.icon(27, 1.85, "lamplit_reindeer", 1, ("cyan", "purple", "yellow"), "Thug, line 16: its nose lit", 310, {11: 170})
    s.bass(27, 3.3, .8, SUNS, b, "verse: suns on the bass", 1)
    s.lib(28, .45, "haze:fan_swing", ("purple", "cyan"))
    s.icon(28, 1.75, "shades_pair", 0, a, "Thug, line 17: two friends in sunglasses", 325)
    s.icon(28, 3, "shades_pair", 1, a, "Thug, line 17: nodding", 325, {11: 180})
    s.lib(29, .3, "haze:three_planes", ("cyan", "purple"))
    s.pic(29, 1.55, "Thug, line 18: three cut stones", P("gem", 0, ("cyan", "white"), 130, -200, -60) + P("gem", 1, ("white", "purple"), 150, 0, 90) + P("gem", 0, ("purple", "white"), 130, 200, -60),
          {11: 200}, look="icon:gem")
    s.pic(29, 2.95, "Thug, line 18: they change places", P("gem", 1, ("white", "cyan"), 140, -200, 70) + P("gem", 0, ("purple", "white"), 140, 0, -90) + P("gem", 1, ("cyan", "white"), 140, 200, 70),
          {11: 215}, look="icon:gem")
    s.icon(30, .1, "signpost", 0, b, "Thug, line 19: a signpost", 290, {11: 130})
    s.icon(30, 1.4, "signpost", 1, b, "Thug, line 19: another arm on it", 290, {11: 150})
    s.icon(30, 2.7, "people", 1, a, "Thug, line 19: friends waving them over", 310, {11: 160})
    s.lib(31, .1, "logo:knot_viewfinder", ("purple", "white"), {8: 160})
    s.icon(31, 1.4, "bend_back", 0, b, "Thug, line 20: an arrow setting off", 290)
    s.icon(31, 2.55, "bend_back", 1, b, "Thug, line 20: and home again", 310)


def _bridge(s: Score, first: int) -> None:
    """Popcaan's four lines, no bass. The first time the projector's own dancer has two of them; the second time it is the
    hoop's, and the street under the drill has cracked right open."""
    again = first == 56
    a, b = (PINK, ("cyan", "purple", "white")) if again else (WINE, ("yellow", "purple", "white"))
    if again:
        s.icon(first, 0, "hoop_dancer", 0, a, "bridge, line 1: a hoop round the waist, hips left", 320)
        s.icon(first, 1.2, "hoop_dancer", 2, b, "bridge, line 1: hips right", 325, {11: 170})
        s.icon(first, 2.3, "hoop_dancer", 0, ("white", "cyan", "purple"), "bridge, line 1: and left", 330, {11: 190})
        s.icon(first, 3.4, "sand_timer", 0, b, "bridge, line 2: sand to run", 290, {11: 130})
        s.lib(57, .8, "haze:gateway", ("purple", "cyan"), {8: 150})
        s.icon(57, 2, "sand_timer", 1, a, "bridge, line 2: the last of it", 310, {8: 150})
    else:
        s.lib(first, 0, BUILTINS[(first, 0)], None)
    s.icon(first + (1 if again else 2), 3.2 if again else 0, "road_drill", 0, b, "bridge, line 3: a road drill", 310)
    s.icon(first + 2, .6 if again else 1.3, "road_drill", 1, a, "bridge, line 3: the street cracks open", 325, {11: 220})
    if again:
        s.pic(first + 2, 3.1, "bridge, line 4: everybody at the microphone", P("people", 2, a, 300, y=-20), {11: 150}, look="icon:people")
    else:
        s.icon(first + 2, 3.1, "stage_mic", 1, b, "bridge, line 4: an old microphone, and it sings", 310, {11: 170})
    s.rise(first + 3, .75, a[:2], "the bass is coming: stars, faster and faster")


def _hook_2(s: Score) -> None:
    """Bars 36-39: the hook, and the boxes are a tower now. Pink and yellow."""
    a, b = WINE, ("yellow", "purple", "white")
    s.hit(36, 1.6, CONE, a, "THE BASS AGAIN: cones, pink, yellow and white", 0)
    s.stack(36, 1.7, 2, 1, b, {11: 235})
    s.words(36, 3.4, 2)
    s.bass(37, .8, 1.5, WHEELS, a, "hook: wheels on the bass, pink and yellow", 1)
    s.icon(37, 2.2, "hoop_dancer", 2, a, "hook, line 2: the hoop again", 325, {8: 195})
    s.lib(37, 3.5, "haze:scissor_planes", ("purple", "yellow"))      # this drop's haze
    s.bass(38, 1, 1.5, SUNS, b, "hook: suns on the bass", 2)
    s.lib(38, 2.5, "logo:knot_hexagon", ("purple", "yellow"), {8: 200})
    s.icon(39, .35, "lamp_bunting", 3, b, "hook, line 4: the bunting, swinging", 325, {11: 225})
    s.bass(39, 1.75, 1.85, FLAGS, a, "hook: flags on the bass", 0)


def _the_kerb(s: Score) -> None:
    """Bars 40-47: his second verse, along the kerb. The bass misses bar 40 and is back on its last half beat."""
    a, b = PINK, ("cyan", "white", "purple")
    s.icon(39, 3.6, "pushchair", 0, b, "Thug, line 21: a pushchair", 290)
    s.icon(40, 1, "pushchair", 1, b, "Thug, line 21: rolling", 300, {11: 160})
    s.icon(40, 2.2, "kerb_drain", 0, ("white", "purple", "cyan"), "Thug, line 22: a drain in the gutter", 310)
    s.bass(40, 3.5, 1.8, CONE, a, "verse: the bass is back, half a beat early", 1)
    s.icon(41, 1.2, "kerb_drain", 1, ("white", "purple", "cyan"), "Thug, line 22: a flower grows out of it", 320, {11: 140})
    s.icon(41, 2.4, "handshake", 1, b, "Thug, line 23: two hands meet", 300, {11: 140})
    s.bass(41, 3.7, 1.3, FLAGS, b, "verse: flags on the bass", 2)
    s.icon(42, 1.2, "people", 0, a, "Thug, line 23: the whole crew", 310, {11: 150})
    s.icon(42, 2.7, "pop_bottle", 0, ("white", "red"), "Thug, line 24: a bottle of red pop", 300)
    s.bass(43, .1, 1.2, WHEELS, ("red", "white"), "verse: wheels on the bass, red and white", 0)
    s.icon(43, 1.4, "pop_bottle", 1, ("white", "red"), "Thug, line 24: it fizzes over", 320, {11: 170})
    s.bass(43, 2.8, 1.75, CONE, ("red", "white"), "verse: cones on the bass, red and white", 1)
    s.words(44, .62, 3)
    s.icon(44, 1.95, "dancer", 3, ("yellow", "purple"), "Thug, line 25: somebody jumps for it", 310, {8: 165})
    s.icon(44, 3.9, "touchline", 0, ("white", "yellow", "purple"), "Thug, line 26: a ball rolling for the line", 310)
    s.icon(45, 1.4, "touchline", 1, ("white", "yellow", "purple"), "Thug, line 26: kept in", 320, {11: 160})
    s.icon(45, 2.9, "rhyme_book", 0, ("yellow", "white", "purple"), "Thug, line 27: a notebook")
    s.bass(46, .3, 1.4, CRATES, WINE, "verse: crates on the bass", 0)
    s.icon(46, 1.7, "rhyme_book", 1, ("yellow", "purple", "white"), "Thug, line 27: the page fills up", 300, {11: 150})
    s.icon(46, 3.3, "kerb_phone", 0, ("yellow", "white", "purple"), "Thug, line 28: a phone, dark", 290, {11: 110})
    s.icon(47, .4, "kerb_phone", 1, ("yellow", "white", "purple"), "Thug, line 28: it rings", 310, {11: 200})
    s.bass(47, 2, 1.7, BEAMS, WINE, "verse: fingers of light on the bass", 2)


def _shade(s: Score) -> None:
    """Bars 48-51: no bass. Shade: yellow, white and sky. The projector's own beach for the summer line."""
    a, b = SHADE, ("white", "yellow", "cyan")
    s.icon(47, 3.7, "ball_pass", 0, a, "Thug, line 29: a beach ball, passed", 320, {11: 120})
    s.lib(48, 1.4, BUILTINS[(48, 1.4)], None)
    s.icon(49, 3.4, "tip_jar", 0, ("white", "yellow", "yellow"), "Thug, line 31: a jar for tips", 290)
    s.icon(50, 1.1, "tip_jar", 1, ("white", "yellow", "yellow"), "Thug, line 31: filling up", 300, {11: 140})
    s.icon(50, 2.7, "deckchair", 1, b, "Thug, line 32: a deckchair, and the sun high", 315)
    s.rise(51, .35, ("yellow", "white"), "the bass is coming: stars, faster and faster")


def _bass_back(s: Score) -> None:
    """Bars 52-55: the bass back, two towers with bunting between them. Pink and white."""
    a, b = ("purple", "white", "yellow"), ("white", "purple", "yellow")
    s.hit(52, 1.2, FLAGS, a, "THE BASS BACK: flags, pink, white and yellow", 0)
    s.icon(52, 1.3, "windup_teeth", 1, b, "Thug, line 33: clockwork teeth, snapping", 300, {11: 235})
    s.icon(52, 2.9, "string_puppet", 0, a, "Thug, line 34: a puppet on its strings", 325, {8: 190})
    s.icon(53, 0, "string_puppet", 1, b, "Thug, line 34: the other arm", 325, {8: 185})
    s.bass(53, 1.45, 1.3, CONE, a, "verse: cones on the bass", 0)
    s.icon(53, 2.75, "open_cage", 0, b, "Thug, line 35: a bird in a cage", 300, {8: 175})
    s.icon(54, 0, "open_cage", 1, b, "Thug, line 35: the door open and the bird away", 320, {11: 140})
    s.bass(54, 1.45, 2.05, SUNS, b, "verse: suns on the bass", 1)
    s.words(54, 3.5, 4)
    s.stack(55, 1.3, 3, 1, ("purple", "yellow", "white"), {11: 235})
    s.lib(55, 2.7, "reel:lattice_dense", ("purple", "white"), {7: 210})


def _rainbow(s: Score) -> None:
    """Bars 60-67: the hook twice over and the only rainbow: the whole wall of sound, the bunting, the fan, thirty beams and the
    record bag in every colour."""
    s.hit(60, 1.4, CONE, SIX, "THE RAINBOW: every cone in every colour", 0, own=True)
    s.pic(60, 1.5, "rainbow: thirty beams, spinning", m.radial(30, SIX, 335), {6: 215}, look="star")
    s.words(60, 3.2, 5)
    s.bass(61, .7, 1.4, FLAGS, SIX, "rainbow: flags on the bass, every colour", 1, own=True)
    s.icon(61, 1.9, "paper_fan", 3, SIX, "rainbow: hook, line 2: the paper fan right open", 520, {8: 205}, each=True)
    fan = [p for i, x in enumerate(range(-330, 331, 60)) for p in m.segs([((0, -330), (x, 330))], SIX[i % 6])]
    s.pic(61, 3.2, "rainbow: a fan of beams in the haze, swinging right round", fan, {8: 205}, look="haze:fan")      # this drop's haze
    s.bass(62, .5, 1.5, WHEELS, SIX, "rainbow: wheels on the bass, every colour", 0, own=True)
    s.stack(62, 2.7, 4, 1, SIX, {11: 240}, each=True)
    s.lib(63, .3, "logo:knot_rainbow", None, {8: 215})
    s.beam(63, 2, "star_chase", "white", "white", 0, 1, "rainbow", 6)
    s.bass(63, 3, 1.25, SUNS, SIX, "rainbow: suns on the bass, every colour", 0, own=True)
    s.pic(64, .25, "rainbow: once more: fans crossing from every corner", m.corner_fans(4, SIX), {7: 225}, look="reel:lattice")
    s.icon(64, 1.5, "lamp_bunting", 3, SIX, "rainbow: hook, line 1: the bunting, every flag its own colour", 325, {11: 240}, each=True)
    s.pic(64, 2.8, "rainbow: hook, line 1: thirty beams, spinning the other way", m.radial(30, SIX[::-1], 335, turn=6), {6: 215}, look="star")
    s.bass(65, 0, 1.4, CONE, SIX, "rainbow: cones on the bass, every colour", 2, own=True)
    s.icon(65, 1.4, "record_bag", 2, SIX, "rainbow: hook, line 2: a record out of the bag", 320, {8: 185}, each=True)
    s.bass(65, 2.9, 2.2, WHEELS, SIX, "rainbow: wheels on the bass, every colour", 2, own=True)
    s.stack(66, 1.1, 4, 0, SIX[1:] + SIX[:1], {11: 240}, each=True)
    s.bass(66, 2.6, 2.4, FLAGS, SIX, "rainbow: flags on the bass, every colour", 3, own=True)
    s.words(67, .8, 6)
    s.beam(67, 2.7, "star_chase", "white", "white", 2, 1.4, "rainbow", 8)


def _dusk(s: Score) -> None:
    """Bars 68 to 75: the singing stops, the bass goes under the blanket: eight bars of beams in the air and nothing drawn. Pink goes to violet
    and blue. The bass comes back for two bars (72), and that is the last of it."""
    p, d, n = ("purple", "cyan"), ("cyan", "blue"), ("blue", "purple")
    for bar_, beat, name, colors, move in (
            (68, .2, "haze:light_sheet_sweep", p, None), (68, 2, "haze:harp_sweep", p, None), (69, 0, "haze:scissor_planes", p, None), (69, 2, "haze:searchlights", d, {8: 165}),
            (70, 0, "haze:double_helix", n, None), (70, 2, "haze:triangle_corridor", d, None)):
        s.lib(bar_, beat, name, colors, move)
    s.rise(71, .2, ("purple", "blue"), "one more: stars, faster and faster")
    s.hit(72, 2.4, BEAMS, ("blue", "purple", "cyan"), "THE LAST OF THE BASS: fingers of light, blue, violet and sky", 0)
    s.lib(72, 2.5, "haze:fan_swing", n)
    s.bass(73, 0, 2, BEAMS, ("cyan", "blue", "purple"), "the last of the bass: fans", 1)
    s.lib(73, 2.2, "haze:laser_harp", d)
    s.lib(74, .2, "haze:ladder_climb", n)
    s.lib(74, 2.2, "reel:gate", d, {8: 155})
    s.lib(75, .3, "haze:ceiling_and_floor", ("blue", "cyan"))


def _credits(s: Score) -> None:
    """The last voices, talking: the three names, the title, dark."""
    s.pic(75, 3, "credits: JAMIE XX, YOUNG THUG, POPCAAN", credit_card(), {11: 112}, text="JAMIE XX YOUNG THUG POPCAAN", look="credit")
    s.pic(77, 1.55, "credits: the title", title_card(), {11: 112}, text=TITLE.upper(), look="credit")
    s.dark(bar(78, 2.7), "dark")


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures, which some of these are)
    s = Score(slots(lyrics)[0])
    for part in (_voices, _setting_up, _hook_1, _up_the_street, _the_quiz, lambda s: _bridge(s, 32), _hook_2, _the_kerb, _shade, _bass_back,
                 lambda s: _bridge(s, 56), _rainbow, _dusk, _credits):
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show, checked and timed."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    print(slot_report())
