"""Ups and Downs, Tesla Jnr: two yo-yos in one building, and whenever one goes up the other goes down.

    .venv/bin/python -m shows.tracks.ups_and_downs                 the cue list
    .venv/bin/python -m shows.tracks.ups_and_downs --missed        looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.ups_and_downs --sheet a.png   every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/ups-and-downs.mp3, 180.435 s decoded, the row's own length)
  Tempo    97.00 BPM. Combs over the low end, the clap and the voice all peak at 48.5, 97, 194 and 388. (145.5 scores higher in some bands and
           is wrong: it is the kick's dotted figure, one and a half beats apart.)
  Bar one  0.004 s, so bar n starts at 0.004 + 2.4742 n. The bass attacks 7 ms after that line at bars 12, 24, 28, 36, 48, 52, 60 and 64 and the
           clap sits on it to the millisecond from bar 64 to 71: no drift. The arrangement is whole blocks of four bars from bar 0 to 72.
  Bass     A four-bar round: beats 0, 1.5 and 3 of its first bar, NOTHING in its second, 0 and 1.5 of its third and fourth. BASS, below.
  Stabs    Where the bass is out, a chord is stabbed on its own round instead. STABS, below. Claps on beats 1 and 3 throughout.
  Intro    Bars 0-7 are muffled, as if heard through a wall, with one knock a bar, on beat 2. On beat 2 of bar 7 the wall goes: full range.
  Tune     The backing repeats exactly, so one round of it taken away from another leaves the voice. In the hook the voice goes down on beat 0,
           climbs to its top note on beat 2.25 and falls again by beat 3.75, once in every bar. That is TUNE, in semitones, and the graph in
           this show is a drawing of it. Bars 8-11, 32-35 and 56-59 are the same take; so are 12-15, 36-39 and 60-63.
  Phrases  PHRASES holds where the voice starts after a breath, read off the same isolated voice, good to about an eighth of a beat where it
           stands clear and a quarter under the bass. There is no lyrics page, so nothing here says or guesses what is sung.

  bars     what is heard                       what is seen
  0-7      muffled, one knock a bar            HAZE ONLY, but for the title: inside a dark lift shaft, a floor of light goes by on every knock
  7.5      the wall goes                       DROP. The doors open: floor 0
  8-11     the round's lead-in                 the lobby: Red goes up, Blue comes down, their lifts pass each other
  12-15    HOOK 1, bass                        DROP. The title on a wave; the seesaw; floor 3
  16-23    verse 1, the bass gone, then stabs  a balloon and how it ends, a parachute, a coil down the stairs, escalators, snakes and ladders; floor 1
  24-31    verse 1, bass                       DROP. Floor 5. Trampoline, pogo, high dive, a kangaroo (built-in)
  32-35    lead-in                             the pulley, the crane; floor 2
  36-39    HOOK 2, bass                        DROP. Floor 7; the title on a seesaw; the giraffe
  40-43    nearly nothing                      HAZE: one beam climbs when the voice does; then Blue, at the bottom of a well
  44-47    verse 2, stabs                      the swing, the rollercoaster; floor 4
  48-55    verse 2, bass                       DROP. Floor 8. Bungee, the shaft (built-in), a basket under a balloon; somebody starts a graph
  56-59    lead-in                             floor 6; the cable car; the graph's line turns into mountains
  60-67    HOOK 3, then the bass on its own    PEAK, THE ONLY RAINBOW. Floor 9; the title over the top; both of them on the summit
  68-71    the drums run down                  3, 2, 1: one lift, both in it; the credit; the title, level at last; 0, and the doors shut

THE MOTIF is the lift: 0 3 1 5 2 7 4 8 6 9, every high higher than the last and every low too, then 3 2 1 0.
THE LEADS are Red and Blue, two yo-yos on strings. Red is up when Blue is down. They are level twice: on the summit, and in the last lift.
A PICTURE COMES IN TWO: up, then down (or the other way), the second on the tune's own turn. That is what the song is called.
THE GRAPH is TUNE itself: first a line on two axes, then climbed, then a mountain range, then stood on.
COLOUR has one job: red is up, blue is down, white is the building. Three at most, but for PEAK to CALM.
THE LISTS play BASS or STABS: red on the bass (up), white on the clap, blue in between (down). The bar with no bass in it always gets a picture,
hanging there: that is the top of the ride.
TYPE: Futural, and in the title every letter has its own height. Lettering only ever bends. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m

TITLE = "Ups and Downs"
ARTIST = "Tesla Jnr"
AUDIO = "music/ups-and-downs.mp3"
DURATION = 180.435

BPM = 97.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.004
END = 72                                      # the last block ends on this bar line; only a tail is left after it
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "in the shaft: haze"), (7.5, "the doors open"), (8, "lobby"), (12, "hook 1"), (16, "verse 1: bass out"), (20, "verse 1: stabs"), (24, "verse 1: bass"),
            (32, "lead-in 2"), (36, "hook 2"), (40, "nearly nothing: haze"), (44, "verse 2: stabs"), (48, "verse 2: bass"), (56, "lead-in 3"), (60, "hook 3: RAINBOW"),
            (64, "the summit: RAINBOW"), (68, "going down"))
DROPS = (7.5, 12, 24, 36, 48, 60, 64)
PEAK, CALM = 60, 68                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("ups-and-downs")
HAZE_DROPS = tuple(n for n in DROPS[1:] if _seeded.random() < 1 / 3)
BUILTINS = {29.5: ("prog:animation_a:33", 4), 53: ("prog:animation_a:46", 5)}      # bar: (a kangaroo / a hexagon tunnel, how many beats)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
RBW = ("red", "blue", "white")
MAKER = "TESLA JNR"

BASS = (0, 1.5, 3, 8, 9.5, 12, 13.5)          # beats into the four-bar round
STABS = (.75, 1.5, 2, 3, 4.75, 5.5, 6, 6.25, 8, 8.75, 9.5, 9.75, 10, 12, 12.75, 13.5, 14, 14.25)
CLAPS = (1, 3)                                # beats into every bar
HEAVY = ((12, 16), (24, 32), (36, 40), (48, 56), (60, 72))                        # the bars with the bass in
TUNE = ((0, 12), (.75, 10), (1.5, 14), (2.25, 15), (3, 14), (3.75, 10), (4.25, 12), (4.75, 10), (5.1, 17), (5.75, 14), (6.25, 15), (7, 14), (7.75, 10), (8.25, 12), (8.75, 10),
        (9.1, 17), (9.75, 14), (10.25, 17), (10.75, 19), (11.25, 14), (11.75, 12), (12.75, 10), (13.1, 17), (13.6, 14), (14.6, 10), (15.6, 14))    # hook: (beat, semitones over A2)
TOP = 2.25                                    # the beat of a hook bar on which the tune is highest

# Where the voice starts after a breath: (bar, beat).
PHRASES = ((2, 1.5), (7, 2.0), (8, 0.0), (8, 2.75), (9, 0.25), (9, 2.75), (10, 0.0), (10, 2.75), (11, 0.0), (12, 0.0), (12, TOP), (13, 0.0), (13, TOP), (14, 0.0), (14, TOP), (15, 1.0), (15, TOP),
           (16, 3.0), (17, 2.5), (18, 2.25), (19, 2.25), (20, 0.0), (20, 2.5), (21, 0.0), (21, 2.5), (22, 0.0), (22, 2.75), (23, 0.0), (23, 2.75), (24, 1.5), (24, 2.5), (25, 0.0), (25, 2.25), (26, 0.5), (26, 2.5),
           (27, 0.0), (27, 1.5), (28, 0.25), (28, 2.25), (29, 0.0), (29, 2.25), (30, 0.0), (30, 2.25), (31, 1.0), (31, 1.5),
           (32, 0.0), (32, 2.75), (33, 0.25), (33, 2.75), (34, 0.0), (34, 2.75), (35, 0.0), (36, 0.0), (36, TOP), (37, 0.0), (37, TOP), (38, 0.0), (38, TOP), (39, 0.25), (39, 1.0), (39, 3.0),
           (40, 1.5), (40, 3.0), (41, 1.5), (42, 0.0), (42, 1.0), (43, 1.0), (43, 3.0), (44, 0.25), (44, 2.25), (45, 1.25), (45, 3.0), (46, 1.0), (46, 2.5), (47, 0.0), (47, 2.25),
           (48, 1.0), (49, 1.0), (50, 1.0), (51, 1.0), (52, 2.0), (53, 2.0), (54, 0.25), (54, 2.0), (55, 0.25), (55, 2.5),
           (56, 0.0), (56, 2.75), (57, 0.25), (57, 2.75), (58, 0.0), (58, 2.75), (59, 0.0), (60, 0.0), (60, TOP), (61, 0.0), (61, TOP), (62, 0.0), (62, TOP), (63, 1.0))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2: stabs' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


def heavy(n: float) -> bool:
    return any(a <= n < b for a, b in HEAVY)


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 Red, 1 Blue, 2 the building ----------------------------

_arc, _all = icons.arc, icons.arrange
UP, DOWN = 0, 1


def _yo(who: int, x: float, y: float, r: float = 24, mood: int = 1, legs: str = "", arms: str = "", to: tuple | None = None) -> list:
    """Red (0) or Blue (1): a yo-yo with a face. mood 1 glad, -1 sorry, 0 calm, 2 asleep, 3 a round mouth; legs 'stand', 'run' or 'tuck'; `to` is where its string goes."""
    out = [(who, _arc(x, y, r, r, 90, 450, 9))]
    look = 0.34 if mood in (1, 3) else 0.06
    out += [(who, [[x + s * r * .36, y + r * look], [x + s * r * .36, y + r * (look - .3)]] if mood != 2 else [[x + s * r * .55, y + r * .05], [x + s * r * .2, y + r * .05]]) for s in (-1, 1)]
    mouth = {1: [(-.45, -.22), (0, -.55), (.45, -.22)], -1: [(-.4, -.58), (0, -.34), (.4, -.58)], 0: [(-.35, -.42), (.35, -.42)], 2: [(-.2, -.45), (.2, -.45)], 3: [(-.2, -.25), (.2, -.25), (0, -.6), (-.2, -.25)]}[mood]
    out.append((who, [[x + a * r, y + b * r] for a, b in mouth]))
    for s in (-1, 1):
        if legs:
            knee, foot = {"stand": ((s * .4, -1.6), (s * .8, -1.6)), "run": ((s * .9, -1.35), (s * .9 + .5, -1.75)), "tuck": ((s * .95, -1.15), (s * .5, -1.5))}[legs]
            out.append((who, [[x + s * r * .35, y - r * .93], [x + knee[0] * r, y + knee[1] * r], [x + foot[0] * r, y + foot[1] * r]]))
        if arms:
            a, b = {"up": (s * 1.55, 1.25), "out": (s * 1.75, .1), "down": (s * 1.5, -.85)}[arms]
            out.append((who, [[x + s * r, y], [x + a * r, y + b * r]]))
    return out + ([(who, [[x, y + r], list(to)])] if to else [])


def _tri(x: float, y: float, r: float, up: bool = True) -> list:
    s = 1 if up else -1
    return [[x - r, y - s * r * .7], [x, y + s * r * .9], [x + r, y - s * r * .7], [x - r, y - s * r * .7]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _doors(k: int = 0) -> list:
    """The lift, from the landing: 0 Red in it, 1 Blue in it, 2 both, level, 3 both asleep, the doors nearly shut, 4 shut."""
    k %= 5
    out = [(2, _rect(76, 92)), (2, [[-76, 62], [76, 62]])]
    if k == 4:
        return out + [(2, [[-3, 62], [-3, -92]]), (2, [[3, -92], [3, 62]]), (0, _tri(-20, 76, 9)), (1, _tri(20, 76, 9, False))]
    w = (60, 60, 64, 48, 0)[k]
    out += [(2, [[s * w, 62], [s * w, -92]]) for s in (-1, 1)] + ([(0, _tri(0, 76, 9))] if k == 0 else [(1, _tri(0, 76, 9, False))] if k == 1 else [])
    if k < 2:
        return out + _yo(k, 0, -28, 38, (1, -1)[k], "stand", ("up", "down")[k])
    return out + _yo(0, (-31, -24)[k - 2], -50, (25, 21)[k - 2], (1, 2)[k - 2], "stand") + _yo(1, (31, 24)[k - 2], -50, (25, 21)[k - 2], (1, 2)[k - 2], "stand")


def _shafts(k: int = 0) -> list:
    """Two lifts side by side: 0 Red low and Blue high, 1 passing each other, 2 changed places."""
    k %= 3
    y = (-52, 0, 52)[k]
    out = [(2, [[x, -98], [x, 98]]) for x in (-92, 0, 92)]
    for who, x, h in ((0, -46, y), (1, 46, -y)):
        out += [(2, _rect(36, 34, x, h)), (2, [[x, h + 34], [x, 98]])] + _yo(who, x, h - 2, 23, (-1 if who else 1) if k else 0)
    return out + [(0, _tri(-46, y - 54 if y > 0 else y + 56, 11)), (1, _tri(46, -y + 54 if y > 0 else -y - 56, 11, False))][: 2 if k != 1 else 0]


def _string(k: int = 0) -> list:
    """Red on its string: 0 at the bottom of it, 1 right up under the hand, 2 swung right round, arms out."""
    k %= 3
    x, y = ((0, -58), (0, 22), (52, 10))[k]
    out = [(2, _arc(0, 88, 10, 10, 270, 630, 6)), (2, [[-34, 96], [-10, 92]]), (2, [[34, 96], [10, 92]])]
    out += _yo(0, x, y, (33, 38, 33)[k], (0, 1, 3)[k], ("tuck", "run", "run")[k], ("down", "up", "out")[k], (0, 78))
    if k == 0:
        return out + [(0, [[s * 48, -30], [s * 48, 14]]) for s in (-1, 1)]
    if k == 1:
        return out + [(0, [[a, -52], [a, -92]]) for a in (-40, 0, 40)]
    return out + [(0, _arc(0, 34, 92, 92, a, a + 60, 5)) for a in (150, 225)]


def _seesaw(k: int = 0) -> list:
    """The seesaw: 0 Red up, 1 Blue up, 2 level."""
    k %= 3
    h = (34, -34, 0)[k]
    out = [(2, [[-94, -26 + h], [94, -26 - h]]), (2, [[-94, -34 + h], [94, -34 - h]]), (2, [[-26, -92], [0, -34], [26, -92], [-26, -92]]), (2, [[-90, -92], [90, -92]])]
    return out + _yo(0, -70, 6 + h, 27, (1, -1, 1)[k], "", ("up", "down", "up")[k]) + _yo(1, 70, 6 - h, 27, (-1, 1, 1)[k], "", ("down", "up", "up")[k])


def _escalators(k: int = 0) -> list:
    """Two escalators back to back: Red is carried up one, Blue down the other; on the second step they are further along."""
    k %= 2
    out = []
    for s in (-1, 1):
        steps = [[s * 98, -88]]
        for i in range(4):
            x, y = 76 - 22 * i, -88 + 32 * i
            steps += [[s * x, y], [s * x, y + 32]]
        out.append((2, steps + [[0, 40]]))
    a, b = ((-88, -46), (-34, 72))[k], ((34, 72), (88, -46))[k]
    return out + _yo(0, *a, 23, 1, "stand", "up") + _yo(1, *b, 23, -1, "stand")


def _pulley(k: int = 0) -> list:
    """One rope over one wheel, Red on one end and Blue on the other: 0 Red up, 1 Blue up."""
    k %= 2
    y = (16, -52)[k]
    out = [(2, _arc(0, 72, 24, 24, 0, 360, 9)), (2, [[0, 72], [0, 98]]), (2, [[-60, 98], [60, 98]]), (2, [[-16, 54 + 18 * k], [16, 90 - 18 * k]])]
    out += _yo(0, -24, y, 29, (1, -1)[k], "", "", (-24, 72)) + _yo(1, 24 + 14, -36 - y, 29, (-1, 1)[k], "", "", (24, 72))
    return out + [(0, _tri(-78, y, 12, not k)), (1, _tri(90, -36 - y, 12, bool(k)))]


def _coilstairs(k: int = 0) -> list:
    """A coil spring walking down the stairs: 0 Blue hops ahead of it, 1 it has gone past."""
    k %= 2
    stairs = [[-98, 40], [-52, 40], [-52, 4], [-6, 4], [-6, -32], [40, -32], [40, -68], [98, -68]]
    x, y = ((-74, 44), (18, -28))[k]
    out = [(2, stairs)] + [(0, [[x + 2 * i, y], [x + 4 + 2 * i, y + 40 + 7 * i], [x + 38, y + 54 + 10 * i - 14], [x + 62 - 2 * i, y + 26 + 6 * i], [x + 64 - 3 * i, y - 34]]) for i in range(4)]
    return out + _yo(1, *((44, 28), (-46, 66))[k], 24, 3, "run", "up") + [(1, [[a, b], [a + 14, b + 16]]) for a, b in (((64, 66), (82, 50)) if not k else ((-90, 90), (-74, 100)))]


def _snakes(k: int = 0) -> list:
    """Snakes and ladders: Red up the ladder, Blue down the snake; further on at the second step."""
    k %= 2
    out = [(2, [[-72, -96], [-50, 92]]), (2, [[-34, -96], [-12, 92]]), *[(2, [[-72 + 22 * t, -96 + 188 * t], [-34 + 22 * t, -96 + 188 * t]]) for t in (.14, .5, .86)]]
    body = [[42 + 30 * math.sin(i * 1.15), 70 - 18.5 * i] for i in range(9)]
    out += [(1, body), (1, _arc(42, 82, 15, 12, 270, 630, 7)), (1, [[48, 94], [54, 102]])]
    return out + _yo(0, *((-52, -34), (-34, 46))[k], 25, 1, "run") + _yo(1, *((84, 34), (30, -62))[k], 21, 3)


def _coaster(k: int = 0) -> list:
    """The rollercoaster: 0 the car crawling up, 1 going over and straight down, arms in the air."""
    k %= 2
    track = [[-98, -70], [-74, -60], [-20, 40], [0, 56], [20, 40], [54, -46], [72, -60], [98, -50]]
    out = [(2, track), *[(2, [[x, -92], [x, y]]) for x, y in ((-56, -28), (-20, 40), (20, 40))], (2, [[-98, -92], [98, -92]])]
    x, y, t = ((-52, 6, 62), (44, 8, -68))[k]
    car = [(0, [[-40, 22], [-40, 2], [40, 2], [40, 22], [-40, 22]])] + _yo(0, 18, 42, 19, (0, 3)[k], "", "up" if k else "") + _yo(1, -20, 42, 19, (-1, 3)[k], "", "up" if k else "")
    return out + _all(car, scale=.95, turn=t, dx=x, dy=y)


def _trampoline(k: int = 0) -> list:
    """The trampoline: 0 Red sky-high and Blue sunk in it, 1 the other way about."""
    k %= 2
    a, b = (-38, 38)
    dip = (b, a)[k]
    out = [(2, [[-90, -44], [dip - 26, -52], [dip, -72], [dip + 26, -52], [90, -44]]), *[(2, [[s * 90, -44], [s * 98, -96]]) for s in (-1, 1)], (2, [[-60, -48], [-60, -96]]), (2, [[60, -48], [60, -96]])]
    hi, lo = (0, 1) if not k else (1, 0)
    return out + _yo(hi, (a, b)[k], 58, 27, 1, "run", "up") + _yo(lo, dip, -40, 25, 0, "", "down") + [(hi, [[(a, b)[k] + d, 4], [(a, b)[k] + d, -24]]) for d in (-22, 0, 22)]


def _cradle(k: int = 0) -> list:
    """A window cleaner's cradle on a tower: 0 low down, 1 near the top, the windows under it done."""
    k %= 2
    y = (-50, 34)[k]
    out = [(2, [[-70, -98], [-70, 88], [70, 88], [70, -98]]), (2, [[-46, 88], [-46, y - 22]]), (2, [[46, 88], [46, y - 22]]), (0, [[-60, y - 22], [60, y - 22], [60, y - 36], [-60, y - 36], [-60, y - 22]])]
    out += _yo(0, -20, y, 21, 1, "", "up") + [(1, [[4, y + 26], [26, y + 26]]), (1, [[15, y + 26], [15, y + 6]])]
    return out + ([(1, _rect(13, 13, x, h)) for x in (-38, 0, 38) for h in ((52,), (-32, -72))[k]] if k else [(2, _rect(13, 13, x, h)) for x in (-38, 0, 38) for h in (56, 10)])


def _well(k: int = 0) -> list:
    """The well, cut away: 0 Blue in the bucket at the bottom, 1 wound up to the top, Red at the handle."""
    k %= 2
    y = (-76, -14)[k]
    out = [(2, [[-52, 62], [0, 94], [52, 62], [-52, 62]]), *[(2, [[s * 42, 62], [s * 42, 6]]) for s in (-1, 1)], (2, [[-98, 6], [-34, 6], [-34, -98]]), (2, [[98, 6], [34, 6], [34, -98]]), (2, [[-42, 44], [58, 44], [58, 28 + 32 * k]]), (2, [[0, 44], [0, y + 22]])]
    out += [(2, [[-22, y + 6], [-15, y - 18], [15, y - 18], [22, y + 6], [-22, y + 6]])] + _yo(1, 0, y + 18, 14, (-1, 1)[k])
    return out + _yo(0, 80, 40, 18, (3, 1)[k], "stand") + ([(1, [[-30, -94], [-10, -90], [10, -94], [30, -90]])])


def _balloon(k: int = 0) -> list:
    """Red goes up on a toy balloon; then it goes off, and Red comes down."""
    k %= 2
    if k == 0:
        return [(2, _arc(0, 56, 34, 40, 270, 630, 12)), (2, [[-6, 10], [0, 16], [6, 10], [-6, 10]]), (2, _arc(-12, 66, 12, 16, 110, 170, 3))] + _yo(0, 0, -48, 30, 1, "run", "up", (0, 10)) + [(0, [[s * 66, -80], [s * 66, -40]]) for s in (-1, 1)]
    star = [[(44, 22)[i % 2] * math.cos(math.radians(22.5 * i)), 62 + (34, 17)[i % 2] * math.sin(math.radians(22.5 * i))] for i in range(17)]
    return [(2, star)] + _yo(0, 0, -44, 30, -1, "run", "up", (10, 22)) + [(1, [[x, 16], [x, -22]]) for x in (-66, 66)] + [(1, _tri(x, -34, 9, False)) for x in (-66, 66)]


def _chute(k: int = 0) -> list:
    """Blue comes down under a parachute, swinging one way and then the other."""
    t = (13, -13)[k % 2]
    out = [(2, _arc(0, 22, 82, 66, 180, 0, 11) + [[54, 34], [27, 22], [0, 34], [-27, 22], [-54, 34], [-82, 22]]), (2, [[-82, 22], [0, -34], [82, 22]]), (2, [[-27, 22], [0, -34], [27, 22]]), (2, [[0, 88], [0, 34]])]
    return _all(out + _yo(1, 0, -58, 24, (1, 3)[k % 2], "run", "up"), turn=t) + [(1, [[x, y + 26], [x, y]]) for x, y in ((-88, -60), (88, -60))]


def _graph(k: int = 0) -> list:
    """The hook's own tune on a pair of axes: 0 the line, Red at its foot, 1 Red high up on it, 2 the line grown into mountains, snow on them, 3 both on the summit, flag up."""
    k %= 4
    at = lambda b, p, tall=1.0: [-86 + b * 11.2, -62 + (p - 10) * 13.2 * tall]
    if k < 2:
        out = [(2, [[-96, 92], [-96, -88], [98, -88]]), (2, [[-102, 80], [-96, 94], [-90, 80]]), (2, [[86, -82], [100, -88], [86, -94]]), (1, [at(b, p) for b, p in TUNE])]
        b, p = ((1.6, 14.4), (10.75, 19))[k]
        x, y = at(b, p)
        return out + _yo(0, x, y + (40, 32)[k], (22, 24)[k], (3, 1)[k], "stand", "up")
    peaks = [[-98, -78], [-74, -28], [-60, -46], [-34, 26], [-16, -4], [22, 72], [48, 14], [60, 30], [98, -78], [-98, -78]] if k == 2 else [[-98, -82], [-62, -26], [-46, -44], [-14, 14], [14, 14], [46, -36], [62, -18], [98, -82], [-98, -82]]
    if k == 2:
        return [(2, peaks), (2, [[7, 42], [14, 30], [22, 44], [30, 32], [36, 42]]), (2, [[-42, 4], [-34, -6], [-26, 10]]), (1, [[-98, -92], [98, -92]]), (1, [at(b, p * .5 + 4.6) for b, p in TUNE[::2]])] + _yo(0, -76, 6, 18, 3, "stand", "up")
    return [(2, peaks), (2, [[0, 14], [0, 98]]), (0, [[0, 98], [36, 86], [0, 72]])] + _yo(0, -30, 50, 24, 1, "stand", "up") + _yo(1, 34, 44, 24, 1, "stand", "up")


def _mood(k: int = 0) -> list:
    """One big face: 0 all the way up, 1 all the way down."""
    k %= 2
    out = [(k, _arc(0, 0, 90, 90, 90, 450, 18))]
    out += [(2, _arc(s * 34, 24, 13, 18, 0, 360, 7)) for s in (-1, 1)]
    out.append((k, _arc(0, -8, 52, 46, 200, 340, 8) if k == 0 else _arc(0, -62, 48, 38, 20, 160, 8)))
    return out + ([(k, [[s * 52, 58], [s * 32, 66], [s * 16, 58]]) for s in (-1, 1)] if k == 0 else [(k, [[s * 54, 48], [s * 18, 62]]) for s in (-1, 1)] + [(1, [[36, -4], [28, -22], [36, -30], [44, -22], [36, -4]])])


def _pogo(k: int = 0) -> list:
    """Red on a pogo stick: 0 the spring squashed, 1 off the ground."""
    k %= 2
    y = (-22, 34)[k]
    spring = [[(-9, 9)[i % 2], y - 34 - i * (5, 11)[k]] for i in range(6)]
    out = [(2, [[-96, -92], [96, -92]]), (2, spring), (2, [[-22, y - 34], [22, y - 34]]), (2, [[0, y - 34], [0, y - 20]]), (2, [[-30, y + 40], [30, y + 40]])]
    return out + _yo(0, 0, y + 14, 34, (0, 3)[k], "", "out") + ([(0, [[x, -44], [x, -76]]) for x in (-46, 46)] if k else [(0, [[x - 12, -80], [x + 12, -80 + 8]]) for x in (-50, 50)])


def _crane(k: int = 0) -> list:
    """The crane has Blue on its hook: 0 on the ground, 1 hoisted."""
    k %= 2
    y = (-56, 14)[k]
    out = [(2, [[-72, -96], [-72, 84], [-48, 84], [-48, -96]]), (2, [[-72, -60], [-48, -30], [-72, 0], [-48, 30], [-72, 60], [-48, 84]]), (2, [[-98, 70], [92, 70]]), (2, [[-60, 98], [92, 70]]), (2, [[-60, 98], [-60, 84]]), (2, [[-98, 70], [-98, 48], [-80, 48], [-80, 70]]), (2, [[46, 70], [46, y + 28]])]
    return out + _yo(1, 46, y, 28, (-1, 1)[k], "run", ("down", "out")[k]) + ([(1, [[a, -70], [a, -92]]) for a in (28, 64)] if k else [])


def _dive(k: int = 0) -> list:
    """The high board: 0 Red on the end of it, looking, 1 in, nothing but feet and splash."""
    k %= 2
    sea = [(1, [[-100 + 20 * i, -66 + (9 if (i + k) % 2 else -3)] for i in range(11)]), (1, [[-60 + 20 * i, -86 + (9 if (i + k) % 2 else -3)] for i in range(7)])]
    tower = [(2, [[-92, -66], [-92, 30], [10, 30], [10, 22], [-70, 22], [-70, -66]]), *[(2, [[-92, y], [-70, y]]) for y in (-40, -16, 8)]]
    if k == 0:
        return sea + tower + _yo(0, -8, 68, 24, 3, "stand", "out") + [(0, _arc(18, 40, 36, 40, 80, 10, 4))]
    return sea + tower + [(0, [[44, -58], [40, -26], [28, -22]]), (0, [[60, -58], [64, -26], [76, -22]])] + [(1, [[52 + s * a, -52], [52 + s * b, c]]) for s in (-1, 1) for a, b, c in ((20, 34, -12), (30, 50, -34))] + [(1, _arc(52 + s * 26, 12, 5, 6, 0, 360, 4)) for s in (-1, 1)]


def _giraffe(k: int = 0) -> list:
    """A giraffe: 0 its neck right down, Blue on its head, 1 right up, Red on its head."""
    k %= 2
    body = [(2, [[-78, -96], [-74, -22], [-62, -4], [-6, 0], [4, -20], [8, -96]]), (2, [[-60, -96], [-56, -42], [-14, -42], [-10, -96]]), (2, [[-74, -18], [-90, -46]])]
    body += [(2, _rect(7, 6, x, y)) for x, y in ((-50, -22), (-22, -20))]
    if k == 0:
        return body + [(2, [[-10, 0], [30, 6], [62, -44], [84, -56], [80, -70], [54, -66], [22, -20], [4, -20]])] + _yo(1, 58, -18, 22, -1, "stand", "up") + [(1, [[44, -92], [64, -84], [84, -92]])]
    return body + [(2, [[-12, 0], [22, 62], [30, 74], [62, 64], [62, 54], [40, 48], [6, -14]]), (2, [[40, 64], [44, 64]])] + _yo(0, 28, 100, 20, 1, "stand", "up")


def _swing(k: int = 0) -> list:
    """The playground swing: 0 Blue swept back, 1 thrown forward and high."""
    k %= 2
    a = math.radians((-128, -46)[k])
    x, y = 116 * math.cos(a), 84 + 116 * math.sin(a)
    out = [(2, [[-98, -94], [-58, 88], [58, 88], [98, -94]]), (2, [[-14, 88], [x - 14, y]]), (2, [[14, 88], [x + 14, y]]), (2, [[x - 20, y], [x + 20, y]])]
    return out + _yo(1, x, y + 26, 25, (0, 1)[k], "", "up") + [(1, _arc(0, 84, 116, 116, (-108, -80)[k], (-84, -56)[k], 4))]


def _basket(k: int = 0) -> list:
    """A balloon with a basket, both of them in it: 0 a sandbag goes over the side, 1 higher, a cloud below."""
    k %= 2
    y = (0, 14)[k]
    out = [(2, [[-14, y - 40], [-46, y + 4], [-52, y + 40], [-34, y + 72], [0, y + 84], [34, y + 72], [52, y + 40], [46, y + 4], [14, y - 40], [-14, y - 40]]), (0, [[-14, y - 40], [-20, y + 40], [0, y + 84]]), (0, [[14, y - 40], [20, y + 40], [0, y + 84]]),
           (2, [[-30, y - 76], [-26, y - 98], [26, y - 98], [30, y - 76], [-30, y - 76]]), (2, [[-30, y - 76], [-14, y - 40]]), (2, [[30, y - 76], [14, y - 40]])]
    out += _yo(0, -13, y - 63, 12, 1) + _yo(1, 13, y - 63, 12, (-1, 1)[k])
    return out + ([(1, _rect(8, 10, 58, -76)), (1, [[58, -58], [58, -40]])] if k == 0 else [(1, [[-98, -92], [-84, -72], [-66, -82], [-52, -92], [-98, -92]]), (1, [[52, -92], [66, -76], [84, -70], [98, -92], [52, -92]])])


def _bungee(k: int = 0) -> list:
    """Red off the bridge on a long cord: 0 the bottom of it, upside down, 1 flung back up."""
    k %= 2
    out = [(2, [[-98, 88], [98, 88]]), (2, [[-98, 74], [98, 74]]), *[(2, [[x, 74], [x + 24, 88], [x + 48, 74]]) for x in (-96, -48, 0, 48)]]
    if k == 0:
        return out + [(0, [[0, 74], [0, -14]])] + _all(_yo(0, 0, 0, 30, 3, "stand", "up"), turn=180, dy=-60) + [(1, [[x, 30], [x, -16]]) for x in (-44, 44)] + [(1, _tri(x, -26, 9, False)) for x in (-44, 44)]
    return out + [(0, [[0, 74], [-34, 58], [-58, 26], [-48, -8], [-20, -12], [8, 14]])] + _yo(0, 34, 22, 28, 1, "run", "up") + [(0, [[x, -40], [x, -78]]) for x in (10, 34, 58)]


def _gondola(k: int = 0) -> list:
    """The cable car: both of them in it, up the wire; higher on the second step, the peak in sight."""
    k %= 2
    x, y = ((-42, -14), (14, 22))[k]
    wire = [(2, [[-100, 4], [100, 92]])]
    car = [(2, [[x, y + 44], [x, y + 26]]), (2, [[x - 46, y - 34], [x - 50, y + 14], [x - 40, y + 26], [x + 40, y + 26], [x + 50, y + 14], [x + 46, y - 34], [x - 46, y - 34]])]
    hills = [(1, [[-100, -92], [-60, -70], [-30, -84], [30, -50], [52, -66], [100, -18 + 0]])] if k == 0 else [(1, [[-100, -92], [-50, -80], [0, -58], [44, -62], [78, 16], [86, 4], [100, 30]]), (1, [[68, -6], [76, -14], [86, -4]])]
    return wire + hills + car + _yo(0, x - 22, y - 4, 19, 1, "", "") + _yo(1, x + 22, y - 4, 19, (0, 1)[k], "", "") + [(0, [[-92, 40], [-70, 50]]), (0, _tri(-60, 62, 9))][: 2 * (1 - k)]


def _buttons(k: int = 0) -> list:
    """The two call buttons: 0 up is lit, 1 down is lit."""
    k %= 2
    out = [(2, [[-44, -96], [-56, -84], [-56, 84], [-44, 96], [44, 96], [56, 84], [56, -84], [44, -96], [-44, -96]])]
    for who, y in ((0, 44), (1, -44)):
        lit = who == k
        out += [(who if lit else 2, _arc(0, y, 36, 36, 0, 360, 12)), (who if lit else 2, _tri(0, y, 19, who == 0))]
        if lit:
            out += [(who, [[s * 66, y], [s * 96, y]]) for s in (-1, 1)] + [(who, [[s * 66, y + d], [s * 90, y + d * 2]]) for s in (-1, 1) for d in (18, -18)]
    return out


MINE = {"lift_landing": (_doors, 5, {11: 120}, "a lift at a landing: one yo-yo in it, the other, both, both asleep, shut", 2, {"story"}),
        "passing_lifts": (_shafts, 3, {11: 125}, "two lifts passing each other, a yo-yo in each", 3, {"story"}),
        "yoyo_on_string": (_string, 3, {11: 150}, "a yo-yo with a face, down, up and right round", 3, {"playful"}),
        "yoyo_seesaw": (_seesaw, 3, {11: 130}, "two yo-yos on a seesaw, and level", 3, {"playful"}),
        "crossed_escalators": (_escalators, 2, {11: 125}, "two escalators back to back, one up and one down", 3, {"story"}),
        "pulley_pals": (_pulley, 2, {11: 130}, "one rope over a wheel, a yo-yo on each end", 3, {"playful"}),
        "coil_down_stairs": (_coilstairs, 2, {11: 150}, "a coil spring walking downstairs", 3, {"playful"}),
        "ladder_and_snake": (_snakes, 2, {11: 140}, "one up the ladder, one down the snake", 3, {"playful", "animal"}),
        "yoyo_coaster": (_coaster, 2, {11: 140}, "a rollercoaster car, up and then down", 4, {"playful", "party"}),
        "trampoline_pals": (_trampoline, 2, {11: 150}, "two yo-yos on a trampoline", 4, {"playful", "sport"}),
        "window_cradle": (_cradle, 2, {11: 120}, "a window cleaner's cradle, low and high", 2, {"story"}),
        "well_bucket": (_well, 2, {11: 115}, "a yo-yo in a well bucket, wound up", 2, {"story"}),
        "burst_toy_balloon": (_balloon, 2, {11: 140}, "a toy balloon going up, and going off", 3, {"playful"}),
        "chute_yoyo": (_chute, 2, {11: 130}, "a yo-yo under a parachute", 2, {"playful"}),
        "tune_mountains": (_graph, 4, {11: 120}, "a tune on a graph, climbed, turned into mountains, and stood on", 3, {"music", "story"}),
        "turned_smile": (_mood, 2, {11: 140}, "one face, up and down", 3, {"face"}),
        "pogo_yoyo": (_pogo, 2, {11: 150}, "a yo-yo on a pogo stick", 4, {"playful", "sport"}),
        "crane_yoyo": (_crane, 2, {11: 120}, "a crane hoisting a yo-yo", 3, {"story"}),
        "high_board": (_dive, 2, {11: 140}, "the high board, and the splash", 3, {"sport", "playful"}),
        "tall_giraffe": (_giraffe, 2, {11: 120}, "a giraffe, neck down and neck up", 2, {"animal", "playful"}),
        "park_swing": (_swing, 2, {11: 125}, "a playground swing, back and forth", 2, {"playful"}),
        "basket_balloon": (_basket, 2, {11: 125}, "a hot-air balloon and its sandbag", 2, {"travel"}),
        "bridge_bungee": (_bungee, 2, {11: 145}, "a bungee jump, down and back up", 4, {"sport", "playful"}),
        "wire_gondola": (_gondola, 2, {11: 120}, "a cable car going up the wire", 2, {"travel"}),
        "call_buttons": (_buttons, 2, {11: 125}, "a lift's two call buttons, one lit", 2, {"story"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: every letter at its own height ------------------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def letters(text: str, height: float, width: float, budget: int, colors, lift=lambda x: 0.0, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word or line as wide as `width` either side of x, each letter raised by lift(where it is, -1 to 1); colors(i, raised) names its colour."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            own = [p[0] for s in g for p in s]
            up = lift(((max(own) + min(own)) / 2 - mid) * k / width)
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y + up] for p in s] for s in g], art.COLORS[colors(i, up)], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _by_height(i: int, up: float) -> str:
    return "red" if up > 0 else "blue"


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 6
    solid = lambda c: lambda i, up: c                                                  # noqa: E731
    if k == 0:          # in the shaft: one half thrown up, the other let down, a floor of light between
        half = (room - 6) // 2
        return letters("UPS", 170, 170, half, solid("red"), y=170) + letters("AND DOWNS", 130, 300, room - 4 - half, solid("blue"), y=-180) + m.sheets((0,), "white"), {11: 110}, "one half up, the other down, a floor of light between"
    if k == 1:          # on a wave
        return letters("UPS AND DOWNS", 150, 326, room, _by_height, lambda x: 120 * math.sin(math.pi * 2.0 * x + .5)), {11: 145}, "on a wave, red at the top of it and blue at the bottom"
    if k == 2:          # on a seesaw
        slope = lambda x: 105 * -x                                                     # noqa: E731
        plank = [[[-325, 62], [325, -148]], [[-60, -270], [0, -46], [60, -270], [-60, -270]]]
        return letters("UPS AND DOWNS", 140, 320, room - 6, _by_height, slope, y=62) + _lines(plank, "white"), {11: 145}, "sliding down a seesaw"
    if k == 3:          # up one flight and down the other
        step = lambda x: 115 - 55 * round(abs(x) * 4)                                  # noqa: E731
        stairs = [[-326, -178], [-240, -178], [-240, -123], [-160, -123], [-160, -68], [-80, -68], [-80, -13], [80, -13], [80, -68], [160, -68], [160, -123], [240, -123], [240, -178], [326, -178]]
        return letters("UPS AND DOWNS", 130, 320, room - 14, _by_height, step, y=20) + _lines([stairs], "white"), {11: 115}, "up one flight of stairs and down the other"
    if k == 4:          # the peak: over the top, every colour
        ridge = [[-330, -200], [-190, -60], [-120, -120], [0, 40], [110, -110], [180, -50], [330, -200]]
        return letters("UPS AND DOWNS", 160, 326, room - 7, lambda i, up: SIX[i % 6], lambda x: 175 * math.cos(math.pi * x * .8), y=40) + _lines([ridge], "white"), {11: 145}, "over the top of the mountains, in every colour"
    return letters("UPS AND DOWNS", 150, 322, room - 4, lambda i, up: "red" if i < 3 else "white" if i < 6 else "blue", y=20) + m.sheets((-110, 150), "white"), {11: 110}, "level"


# --- the lists: the projector plays the bass, or the stabs, itself ------------------------------------------------------------------------

LOW, STAB, CLAP, BETWEEN = "bass", "stab", "clap", "between"


def hits(n: float, beat: float, beats: float) -> list[tuple[float, str]]:
    """What the band plays in `beats` from bar n + beat: [(beats after the start, bass / stab / clap / between)], always something on 0."""
    big, start = heavy(n), int(n) % 4 * 4 + beat
    found = {}
    for turn in (0, 16):
        for b in (BASS if big else STABS):
            found[round(b + turn - start, 3)] = LOW if big else STAB
        for c in range(4):
            for b in CLAPS:
                found.setdefault(round(4 * c + b + turn - start, 3), CLAP)
        if big:                                                                       # the hats keep the eighths going where the bass leaves holes
            for i in range(32):
                found.setdefault(round(i / 2 + turn - start, 3), BETWEEN)
    out = sorted((b, w) for b, w in found.items() if -1e-6 <= b < beats - 0.05)
    return out if out and out[0][0] < 0.05 else [(0.0, BETWEEN), *out]


def struck(onsets: list[float], specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def pumped(onsets: list[float], specs: list[tuple], beats: float) -> list[Scene]:
    """`struck`, but every step of a third of a beat or more gives half way through: the same look, let down a size."""
    times, looks = [], []
    for (a, b), (g, p, ch) in zip(zip(onsets, [*onsets[1:], beats]), specs):
        times.append(a)
        looks.append((g, p, ch))
        if b - a > .33:
            times.append((a + b) / 2)
            looks.append((g, p, {**ch, "size": min(200, ch.get("size", 0) + 70)}))
    return struck(times, looks, beats)


W, R, B = m.WHITE, m.RED, m.BLUE


def cables(i):
    """The lift cables: posts and bars shooting up, a floor on the clap."""
    return m.spec((m.SIDES, m.BARS, m.VLINE)[i % 3], vmove=(247, 238)[i % 2], hmove=(232, 217)[i % 2], size=(0, 60)[i % 2]), m.spec(m.RAILS, vmove=249, rotate=(64, 58)[i % 2])


def flights(i):
    """Flights of stairs, one up and one down, crossed on the clap."""
    return m.spec((m.STAIRS, m.DIAG, m.ZIGZAG)[i % 3], rotate=(64, 0, 40)[i % 3], hmove=(247, 236)[i % 2], vmove=(222, 0)[i % 2]), m.spec(m.X, rotate=246, zoom=200)


def planks(i):
    """A plank tipping one way and then the other."""
    return m.spec((m.LINE, m.DASH, m.LINE)[i % 3], rotate=(54, 10, 46, 18)[i % 4], vmove=(245, 232)[i % 2], hmove=(0, 222)[i % 2]), m.spec(m.VEE, rotate=(244, 170)[i % 2], hmove=227)


def summits(i):
    """Peaks thrown up from the floor."""
    return m.spec((m.TRIANGLE, m.ZIGZAG, m.VEE)[i % 3], rotate=(64, 64, 0)[i % 3], vmove=(246, 234)[i % 2], size=(0, 70)[i % 2], hmove=(222, 0)[i % 2]), m.spec(m.STAR8, rotate=247, zoom=200)


def drums(i):
    """The winding drums: rings large and small, turning, a toothed wheel on the clap."""
    return m.spec((m.RING, m.DASH_RING, m.WAVY_RING)[i % 3], "arcs", size=(0, 120, 50, 160)[i % 4], rotate=232, hmove=(237, 0)[i % 2], vmove=(0, 240)[i % 2]), m.spec(m.SAW_RING, "arcs", rotate=250, zoom=190)


def springs(i):
    """Springs squashed and let go."""
    return m.spec(*((m.SPIRAL, "arcs"), (m.SINE, "arcs"), (m.ARCHES, "arcs"))[i % 3], rotate=(248, 64, 60)[i % 3], vmove=(0, 247, 240)[i % 3], zoom=(200, 0)[i % 2]), m.spec(m.SUN, "arcs", rotate=247, zoom=205)


def gears(i):
    """The motor room: blades and cogs turning against each other."""
    return m.spec((m.BLADES, m.TREFOIL, m.SHARDS)[i % 3], rotate=(248, 172)[i % 2], hmove=(0, 227)[i % 2], zoom=190), m.spec(m.STAR12, rotate=(245, 175)[i % 2])


def openings(i):
    """Doors: a crack of light, a doorway, a hall."""
    return m.spec((m.VLINE, m.SIDES, m.BOX)[i % 3], size=(120, 50, 0)[i % 3], hmove=(247, 236)[i % 2], rotate=(64, 64, 236)[i % 3]), m.spec(m.CROSS, rotate=248, zoom=200)


def fairground(i):
    """The rides: wedges and fans swung right over."""
    return m.spec((m.WEDGES, m.FAN5, m.Y3)[i % 3], rotate=(242, 164)[i % 2], vmove=(0, 237)[i % 2], zoom=195), m.spec(m.STAR12, rotate=248, zoom=205)


def big_wheel(i):
    """A big wheel going round, its lamps on the clap."""
    return m.spec((m.STAR8, m.OCTAGON, m.STAR7)[i % 3], rotate=(236, 246)[i % 2], size=(0, 60)[i % 2], vmove=(0, 227)[i % 2]), m.spec(m.FOUR_RINGS, "arcs", rotate=246)


LISTS = {f.__name__: f for f in (cables, flights, planks, summits, drums, springs, gears, openings, fairground, big_wheel)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed, self.rainbow = [], False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, look: str = "", text: str | None = None, least: float = 0.72, sung: bool = False):
        """One frame, whole on bar n + beat, thinned to the room since the cue before. sung: it belongs to the phrase that starts there."""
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
        return self._add(show.frame(at, what, points, motion_), text=text, look=look, sung=sung)

    def icon(self, n: float, beat: float, name: str, k: int, what: str, motion_: dict | None = None, frame: str = "", size: float = 300, sung: bool = True):
        """A picture on its phrase; `frame` puts beams round it, so that a drop never shrinks to a small drawing in the middle of the wall."""
        colors = SIX if self.rainbow else RBW
        points = icons.icon(name, k, colors, size, each=self.rainbow)
        if frame == "posts":
            points += m.posts((-332, 332), "white")
        elif frame == "corners":
            points += m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], "white")
        self.pic(n, beat, what, points, dict(motion_ or icons.ICONS[name].motion), f"icon:{name}:{k}", sung=sung)

    def floor(self, n: float, beat: float, number: int, up: bool, k: int | None = None, sung: bool = False):
        """The motif: the lift, who is in it, and what the panel says."""
        k = (0 if up else 1) if k is None else k
        color = "red" if up else "blue"
        points = icons.icon("lift_landing", k, SIX if self.rainbow else RBW, 285, -130, 0, each=self.rainbow)
        points += letters(str(number), 300, 76 if number != 1 else 26, 30, lambda i, _: "yellow" if self.rainbow else color, x=205, y=-60)
        points += _lines([[[205 + 3 * p[0], 215 + 3 * p[1]] for p in _tri(0, 0, 20, up)]], color)
        self.pic(n, beat, f"The lift: floor {number}, going {'up' if up else 'down'}", points, {11: 175 if heavy(n) and n < CALM else 140}, f"floor:{number}", str(number), sung=sung)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str, shorter: list[Scene] | None = None):
        """A Program list, if it can be sent in time; or the shorter one, if that can."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            if shorter:
                return self.play(n, beat, shorter, what, look)
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, beats: float = 2, k: int = 0):
        """One of LISTS, on what the band is playing: red on the bass or the stab, white on the clap, blue in between."""
        found = hits(n, beat, beats)
        specs = []
        for i, (_, who) in enumerate(found):
            g, p, ch = LISTS[name](i + k)[who == CLAP]
            specs.append((g, p, {**ch, "color": m.RAINBOW[(2 * i + k) % 7] if self.rainbow else {LOW: R, STAB: (R, B)[i % 2], CLAP: W, BETWEEN: B}[who]}))
        onsets = [b for b, _ in found]
        self.play(n, beat, pumped(onsets, specs, beats), LISTS[name].__doc__.strip().rstrip("."), f"list:{name}", struck(onsets, specs, beats))

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, turn: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air. Turned or bent, never slid: a sliding frame tears where it wraps."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = turn or {i: v for i, v in enumerate(cue.cnf or []) if v and i in (6, 7, 8, 11)} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, f"haze:{name}")

    def level(self, n: float, beat: float, ys: tuple, color: str, what: str, tilt: float = 0, motion_: dict | None = None):
        """Floors of light going by, right across the room: turned about the middle of the wall, they rise and sink."""
        self.pic(n, beat, f"Haze: {what}", m.segs([((-335, y - tilt), (335, y + tilt)) for y in ys], color), motion_ or {7: 150}, "haze:floor")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int):
        points, motion_, how = the_title(k, min(136, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, f"title:{k}", TITLE.upper())

    def climb(self, n: float, beat: float, beats: float, k: int = 0):
        """The riser of this show: up, down, up, down, faster and faster, into the dark."""
        high, low = ((m.LINE, m.LINE), (m.SIDES, m.RAILS), (m.STAIRS, m.ZIGZAG))[k % 3]
        scenes = G.riser(lambda i: m.spec(high, color=R, vmove=248, rotate=(64, 56)[i % 2], hmove=(0, 238)[i % 2]), beats, 0.2, 0.1, lambda i: m.spec(low, color=(B, W)[i % 2], vmove=240, rotate=(40, 24)[i % 2]))
        self.play(n, beat, scenes, "RISER: up, down, up, down, faster and faster", "riser")

    def drop(self, n: float, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the bass, the clap and between."""
        scenes = pumped([0, .5, 1, 1.5, 1.75][:len(specs)], specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.06), f"dark before bar {n:g}")
        self._add(cue, scenes=scenes, look="drop")


def _shaft(s: Score) -> None:
    """Bars 0-7, in the dark, haze only: a floor goes by on every knock (beat 2), and the title where the voice is out."""
    s.dark(bar(-0.5), "dark")
    s.level(0, 2, (-150,), "blue", "a knock: one floor of light, low down")
    s.haze(1, 0, "searchlights", ("blue", "white"), "two beams feel their way up the shaft")
    s.level(1, 2, (-150, 0), "blue", "a knock: two floors", 25)
    s.haze(2, 0.4, "gateway", ("blue", "white"), "a doorway, a long way off")
    s.pic(2, 2.25, "Haze: the voice slides up, and a fan of beams with it", m.segs([((0, -330), (330 * math.sin(a), -330 + 640 * math.cos(a))) for a in (-.5, -.3, -.1, .1, .3, .5)], "red"), {8: 150}, "haze:fan_up")
    s.haze(3, 0.4, "three_planes", ("white", "blue"), "three sheets tilt")
    s.level(3, 2, (-150, 0, 150), "red", "a knock: three floors", -25)
    s.title(4, 2, 0)
    s.level(5, 2, (-220, -75, 75, 220), "blue", "a knock: four floors", 25)
    s.haze(6, 0, "liquid_sky", ("blue", "white"), "a ceiling like water")
    s.haze(6, 2, "scissor_planes", ("red", "white"), "a knock: the cables cross")


def _lobby(s: Score) -> None:
    """Bar 7, beat 2, to bar 11: the wall goes and the doors open. Red up, Blue down, passing."""
    s.drop(7.5, [m.spec(m.VLINE, color=W, hmove=247), m.spec(m.SIDES, color=R, size=120, hmove=236), m.spec(m.SIDES, color=W, size=50, hmove=247), m.spec(m.BOX, color=R, rotate=236), m.spec(m.STAR12, color=W, rotate=248)],
           "DROP: the doors open: a crack of light, a doorway, a hall")
    s.floor(8, 0.1, 0, True, sung=True)
    s.icon(8, 2.75, "yoyo_on_string", 1, "Red, right up under the hand", {8: 165})
    s.beams(9, 0.75, "openings", 2)
    s.icon(9, 2.75, "passing_lifts", 0, "Two lifts: Red at the bottom, Blue at the top")
    s.icon(10, 0.75, "passing_lifts", 1, "They pass", sung=False)
    s.icon(10, 2.75, "passing_lifts", 2, "Red is up, Blue is down")
    s.climb(11, 0.7, 1.7, 0)


def _hook_1(s: Score) -> None:
    """Bars 12-15: the bass. The picture lands on the tune's top note, beat 2.25."""
    s.drop(12, [m.spec(m.STAR12, color=R, rotate=246), m.spec(m.RAILS, color=B, vmove=248), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.SIDES, color=R, hmove=248, vmove=240), m.spec(m.WEDGES, color=B, rotate=244)], "DROP: the bass comes up through the floor")
    s.icon(12, TOP, "yoyo_on_string", 2, "Red goes right round", {8: 195}, "posts")
    s.title(13, 0.9, 1)
    s.beams(14, 0, "planks", 2)
    s.icon(14, TOP, "yoyo_seesaw", 0, "The seesaw: Red up", {8: 195}, "corners")
    s.beams(15, 0, "cables", 2)
    s.floor(15, TOP, 3, True, sung=True)


def _stairs(s: Score) -> None:
    """Bars 16-23: the bass gone. Each phrase starts high and tumbles: a picture for the way up, another for the way down."""
    s.beams(16, 0.75, "drums", 2)
    s.icon(16, 3, "burst_toy_balloon", 0, "Red goes up on a balloon", {8: 150})
    s.icon(17, 0.75, "burst_toy_balloon", 1, "It goes off", {11: 190}, sung=False)
    s.icon(17, 2.6, "chute_yoyo", 0, "Blue comes down on a parachute", {8: 155})
    s.icon(18, 0.5, "chute_yoyo", 1, "It swings the other way", {8: 160}, sung=False)
    s.icon(18, 2.4, "coil_down_stairs", 0, "A coil sets off down the stairs", {11: 180})
    s.icon(19, 0.3, "coil_down_stairs", 1, "Down it goes", {11: 180}, sung=False)
    s.icon(19, 2.3, "crossed_escalators", 0, "Two escalators, back to back", {8: 150})
    s.icon(20, 0.2, "crossed_escalators", 1, "One up, one down", {8: 160})
    s.icon(20, 2.6, "ladder_and_snake", 0, "Up the ladder, down the snake", {8: 155})
    s.beams(21, 0.6, "flights", 1.9)
    s.icon(21, 2.6, "ladder_and_snake", 1, "Nearly there; nearly at the bottom", {8: 160})
    s.icon(22, 0.5, "window_cradle", 1, "The window cleaner, high up", {8: 150}, sung=False)
    s.floor(22, 2.8, 1, False, sung=True)
    s.climb(23, 0.7, 1.7, 1)


def _playground(s: Score) -> None:
    """Bars 24-31: the bass is back. The rides."""
    s.drop(24, [m.spec(m.WEDGES, color=R, rotate=246, zoom=200), m.spec(m.VEE, color=B, rotate=0, vmove=248), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.TRIANGLE, color=R, rotate=236, zoom=200), m.spec(m.X, color=B, rotate=248)], "DROP: up it all goes again")
    s.floor(24, 2.5, 5, True, sung=True)
    s.icon(25, 0.4, "trampoline_pals", 0, "The trampoline: Red up, Blue down", {11: 190}, "corners")
    s.icon(25, 2.35, "trampoline_pals", 1, "And the other way about", {8: 175}, "corners")
    s.beams(26, 0.5, "springs", 2)
    s.logo(26, 2.5, "knot_pair", ("red", "blue"), {8: 185})
    s.haze(27, 0.5, "scissor_planes", ("red", "white"), "blades of light through the rides", {8: 200})
    s.icon(27, 2.3, "pogo_yoyo", 1, "Red on a pogo stick", {8: 180}, "posts", sung=False)
    s.beams(28, 0, "gears", 2)
    s.icon(28, 2.3, "high_board", 0, "Red on the high board", {8: 160}, "posts")
    s.icon(29, 0.2, "high_board", 1, "Splash", {11: 200}, "posts")
    s.builtin(29.5)
    s.icon(30, 2.4, "pogo_yoyo", 0, "Down on the spring", {11: 200}, "corners")
    s.beams(31, 0.5, "summits", 1.5)
    s.icon(31, 2.3, "turned_smile", 1, "One big face, right down", {8: 170}, "posts", sung=False)


def _lead_2(s: Score) -> None:
    """Bars 32-35: the same take as bars 8-11, the ropes instead of the lifts."""
    s.icon(32, 0.4, "pulley_pals", 0, "One rope: Red up, Blue down", {11: 150})
    s.icon(32, 2.75, "pulley_pals", 1, "Blue up, Red down", {11: 170})
    s.beams(33, 0.75, "drums", 2, 1)
    s.icon(33, 2.75, "crane_yoyo", 0, "The crane has Blue on its hook", {11: 125})
    s.icon(34, 0.75, "crane_yoyo", 1, "Up", {11: 150}, sung=False)
    s.floor(34, 2.75, 2, False, sung=True)
    s.climb(35, 0.7, 1.7, 2)


def _hook_2(s: Score) -> None:
    """Bars 36-39."""
    s.drop(36, [m.spec(m.STAR8, color=R, rotate=248, zoom=200), m.spec(m.STAIRS, color=B, hmove=248), m.spec(m.CROSS, color=W, rotate=248), m.spec(m.STAR12, color=R, rotate=240), m.spec(m.RAILS, color=B, vmove=249)], "DROP: the bass again, two floors higher")
    s.floor(36, TOP, 7, True, sung=True)
    s.title(37, 0.9, 2)
    s.beams(38, 0, "cables", 2, 1)
    s.icon(38, TOP, "tall_giraffe", 0, "A giraffe, neck down, Blue on its head", {8: 195}, "posts")
    s.icon(39, 0.4, "tall_giraffe", 1, "Neck up, Red on its head", {8: 198}, "posts")
    s.logo(39, 2.4, "knot_badge", ("white", "red"), {8: 200})


def _alone(s: Score) -> None:
    """Bars 40-43: nearly nothing but the voice. Beams that climb when it climbs; then the well."""
    s.level(40, 0.1, (-250,), "blue", "the bottom of the shaft, and it starts to rise")
    s.pic(40, 1.75, "Haze: the voice goes up, and one tall beam with it", m.segs([((-40, -335), (0, 335)), ((40, -335), (0, 335))], "red"), {8: 150}, "haze:beam_up", sung=True)
    s.haze(40, 3.4, "searchlights", ("blue", "white"), "two beams lean and miss")
    s.haze(41, 1.6, "fan_swing", ("red", "white"), "it climbs again: a fan opens", {8: 160})
    s.haze(41, 3.3, "ceiling_and_floor", ("blue", "white"), "a ceiling and a floor", {11: 130})
    s.haze(42, 1.0, "corkscrew", ("blue", "white"), "a spiral stair, going down")
    s.icon(42, 3.0, "well_bucket", 0, "Blue, at the bottom of a well", {11: 115}, sung=False)
    s.icon(43, 1.0, "well_bucket", 1, "Red winds it up", {11: 125})
    s.icon(43, 3.1, "park_swing", 0, "Blue on the swing, right back", {11: 165})


def _fair(s: Score) -> None:
    """Bars 44-47: the stabs."""
    s.icon(44, 0.9, "park_swing", 1, "And up", {11: 190}, sung=False)
    s.beams(44, 2.9, "big_wheel", 1.9)
    s.icon(45, 1.2, "yoyo_coaster", 0, "The rollercoaster, crawling up", {8: 160})
    s.icon(45, 3.1, "yoyo_coaster", 1, "Over the top", {11: 200})
    s.beams(46, 0.9, "flights", 1.8, 1)
    s.floor(46, 2.75, 4, False, sung=True)
    s.climb(47, 0.7, 1.7, 1)


def _heights(s: Score) -> None:
    """Bars 48-55: the bass; the phrases start on beat 1, then on beat 2. Red in high places; the graph is begun."""
    s.drop(48, [m.spec(m.STAR12, color=R, rotate=248, zoom=200), m.spec(m.ZIGZAG, color=B, hmove=248), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.TREFOIL, color=R, rotate=248), m.spec(m.HOURGLASS, color=B, rotate=246)], "DROP: the highest floor yet", 1.9)
    s.floor(48, 1.9, 8, True)
    s.icon(49, 0.2, "bridge_bungee", 0, "Off the bridge, all the way down", {11: 190}, "corners", sung=False)
    s.icon(49, 2.1, "bridge_bungee", 1, "And back up", {8: 180}, "corners", sung=False)
    s.beams(50, 0, "springs", 1.9, 1)
    s.haze(50, 1.9, "triangle_corridor", ("red", "white"), "a corridor of light, turning over", {8: 195})
    s.beams(51, 0, "summits", 2, 1)
    s.icon(51, 2, "call_buttons", 0, "The call button: up", {8: 175}, "corners", sung=False)
    s.beams(52, 0, "planks", 2, 1)
    s.icon(52, 2.1, "basket_balloon", 0, "A balloon with a basket; a sandbag goes over", {8: 160}, "posts")
    s.builtin(53)
    s.icon(54, 2.1, "tune_mountains", 0, "The tune, on a graph, Red at the foot of it", {8: 170}, "posts")
    s.icon(55, 0.2, "tune_mountains", 1, "Red climbs it", {11: 200}, "posts")
    s.beams(55, 2.2, "gears", 1.8, 1)


def _lead_3(s: Score) -> None:
    """Bars 56-59: the same take once more; the way up to the peak."""
    s.floor(56, 0.4, 6, False, sung=True)
    s.icon(56, 2.75, "wire_gondola", 0, "The cable car, both of them in it", {11: 125})
    s.beams(57, 0.75, "openings", 2, 1)
    s.icon(57, 2.75, "wire_gondola", 1, "Higher; the peak is in sight", {11: 140})
    s.icon(58, 0.75, "turned_smile", 0, "The big face, right up", {8: 160}, sung=False)
    s.icon(58, 2.75, "tune_mountains", 2, "The graph's line turns into mountains", {11: 130})
    s.climb(59, 0.7, 1.7, 0)


def _over_the_top(s: Score) -> None:
    """Bars 60-67: the peak and the only rainbow. The hook, and then the bass alone: both of them up at once."""
    s.rainbow = True
    c = m.RAINBOW
    s.drop(60, [m.spec(m.STAR12, color=c[0], rotate=248), m.spec(m.PETALS, "arcs", color=c[1], rotate=236), m.spec(m.WEDGES, color=c[2], rotate=246, zoom=205), m.spec(m.SUN, "arcs", color=c[3], rotate=249), m.spec(m.STAR8, color=c[5], rotate=248)], "DROP: every colour at once")
    s.floor(60, TOP, 9, True, sung=True)
    s.title(61, 0.9, 4)
    s.beams(62, 0, "fairground", 2, 1)
    s.logo(62, TOP, "knot_rainbow", SIX[:2], {8: 212})
    s.beams(63, 0, "big_wheel", 1.9, 2)
    s.drop(64, [m.spec(m.TRIANGLE, color=c[0], rotate=64, vmove=248), m.spec(m.STAR8, color=c[2], rotate=248), m.spec(m.SUN, "arcs", color=c[1], rotate=249), m.spec(m.STAR12, color=c[4], rotate=250), m.spec(m.BLOOM, "arcs", color=c[5], rotate=244)], "DROP: the summit: the bass on its own")
    s.icon(64, 2.2, "tune_mountains", 3, "Both of them on the summit, flag up", {8: 200}, "corners", sung=False)
    s.icon(65, 0.2, "trampoline_pals", 0, "The trampoline, in every colour", {8: 185}, "posts", sung=False)
    s.icon(65, 2.2, "basket_balloon", 1, "The balloon, over the clouds", {8: 180}, "corners", sung=False)
    s.beams(66, 0, "summits", 2, 3)
    s.icon(66, 2.2, "yoyo_coaster", 1, "The rollercoaster, flat out", {8: 208}, "corners", sung=False)
    s.beams(67, 0, "fairground", 2, 2)
    s.icon(67, 2.2, "yoyo_seesaw", 2, "The seesaw, level", {8: 190}, "posts", sung=False)


def _home(s: Score) -> None:
    """Bars 68-71: going down, both in one lift; the credit; the title, level; the doors shut."""
    s.rainbow = False
    s.beams(68, 0.2, "cables", 1.8, 2)
    s.floor(68, 2.1, 3, False, 2)
    s.pic(69, 0.4, f"Credit: {MAKER} on the lift's panel", letters(MAKER, 170, 300, 90, lambda i, up: "white") + _lines([_rect(332, 150)], "blue"), {11: 115}, "credit", MAKER)
    s.floor(69, 3.1, 2, False, 2)
    s.logo(70, 0.9, "knot_halo", ("white", "blue"), {8: 160})
    s.title(70, 2.9, 5)
    s.floor(71, 1.1, 1, False, 2)
    s.floor(71, 2.8, 0, False, 3)
    s.dark(bar(END), "dark: the light in the lift goes out")


PARTS = (_shaft, _lobby, _hook_1, _stairs, _playground, _lead_2, _hook_2, _alone, _fair, _heights, _lead_3, _over_the_top, _home)


def score() -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score()
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. There is no lyrics page for this song; `lyrics` is taken, and ignored, so that it is called like the others."""
    return show.build(show.chain(score().cues))


def sheet(path: str, every: list[show.Cue], tile: int = 230, cols: int = 8) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)          # noqa: E731
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:26]}", fill=(200, 200, 200))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues()))
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
