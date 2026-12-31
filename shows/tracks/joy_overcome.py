"""JOY (Overcome) by Joy Anonymous: a laser show scored bar by bar.

The song is not in the repo (music/joy-overcome.mp3) and neither are its words (music/joy-overcome-lyrics.txt, read when the show is
built, see shows/lyrics.py). Without the page the show is whole; with it one word of a line may stand under that line's picture.

THE GRID, measured on the decoded file (216.547 s). 126.00 BPM: the sixteenths of the top band line up best there (125.98 and 126.02 are
already worse), and the beat tracker's 63 is half of it. The first downbeat is at 0.012 s, so bar n is at 0.012 + 1.90476 n. The kick
enters at 7.63 s (bar 4.00), and comes back at 53.35 (28.00), 83.82 (44.00) and 114.30 (60.00): on the bar line every time. The snare is on
beats 2 and 4 of every bar that has one, so the count is not half a bar out.

THE DRUMS are a swung break that takes four bars to come round. `KICKS` and `SNARES` have it in sixteenths, as read off the low and the
high band; the fourth bar is always the fill. `Score.drums` puts a cone of light on every kick and a star on every snare, so the wall is
played by the drummer and not by a metronome.

THE SECTIONS are eights of bars, until one bar goes missing from the count:

    0..3    people talking, a chord, no beat                 60..75  the verse twice, kick and voice nearly alone at first
    4..11   the kick; high wordless voices glide over it     76..83  no kick; one chopped syllable knocks on every beat
    12..19  the snare too: the whole break; a choir from 16  84      ONE EXTRA BAR: the voice alone, then the fill
    20..27  the verse, no drums at all                       85..100 everything at once, the choir over it: THE PEAK
    28..35  the verse again, the drums back                  101     the drums stop dead
    36..43  no kick: snare, pads and chopped voices          101..108  chords and the hats; somebody starts to speak
    44..51  the drums back                                   108..112  the speaker alone, then nothing
    52..59  no kick again, pads

So from bar 85 the four-bar break is counted from 85, not from 84 (`phase`).

THE STORY is one long night by a river, and one hurdler:

  * THE SUN OF RAISED ARMS is what grows. Its rays are arms with open palms. Three of them come over the water when the snare comes in (12),
    five (28), seven (44), nine right round it (60), ten in every colour (85), ten round the A-Knot (93), twelve in gold when the drums stop (101).
  * THE HURDLE is what is overcome. It is only seen (8), then the runner pulls up short of it (9-10); she clears it (14-15); four go down like
    dominoes (46-47); she dances beside one; they all go down again in every colour (92). At the end one lies flat across a gap in the
    bank, and she walks over it: the thing in the way is the bridge (103-104).
  * THE CHOIR is simple mouths, one to a glide of the high voices: one (4), two, four, five, and seven across the last build.
  * The verse is four short lines, and each keeps its own picture while the picture moves on: somebody dancing by the hurdle; one figure
    under one lamp, then alone in a rowing boat; a heart with a door in it, and who comes out; a wave across the water, and the sunrise.
    At the peak the second line's lone figure is lifted up by the crowd instead.
  * JOY is written five ways, never the same twice: its O a sun; its Y a person with both arms up; standing on a hurdle; held up on
    palms; a colour a letter in rays. Then once more, with the other word of the title, at the end.
  * Somebody speaks to a few people on the bank at the end, from an upturned box, as the group began.

COLOUR is the night turning: violet, blue and white before the snare; coral and yellow from bar 12; white and coral for the bare verse; coral
and violet mist for bars 36 to 43; yellow and white from 60; the whole rainbow only in bars 85 to 100; then gold and white, a plain morning.

DROPS (dark 1.1 s, then the first kick whole on the bar line): 4, 12, 28, 44, 60, 85. The song's own dice (`HAZE_DROPS`) give one of them a
beam look for the haze within two bars. Bars 36 to 43 are haze from end to end.

HOW SURE: the drums, sections and the starts of the lines in bars 20 to 84 are clear (the same recording comes back, and matches itself to
a hundredth of a bar). The timed lyrics from the web agree there except where they squeeze four lines into one second (57 s) and for four
single lines they put up to 15 s early; the audio was believed. In the peak the voice is under a choir: lines 25 to 28 match, 29 fairly, and line 30
is an estimate. Lines 9 to 12 and 23 of the page are not sung whole in this file; only chopped syllables are there, so they have no slot.
`.venv/bin/python -m shows.tracks.joy_overcome` prints where every line lands, and never a line.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, illustrate as il, motion as m
from ..lyrics import Slot, parse_lyrics

# --- pictures of this song's own (strokes in a box of -100..100, y up; roles 0 main, 1 accent, 2 third) ------------

_arc, _all = icons.arc, icons.arrange
_polar = lambda r, d, x=0.0, y=0.0: [x + r * math.cos(math.radians(d)), y + r * math.sin(math.radians(d))]


def _palm(x: float, y: float, turn: float, size: float, thumb: int = 1) -> list:
    """An open palm in one stroke, seen from the front: a thumb and four fingers spread, all of them up. turn: the way it points."""
    shape = [(-7, 0), (-22, 17), (-9, 14), (-13, 40), (-5, 24), (-3, 46), (3, 24), (8, 43), (9, 22), (19, 34), (8, 0)]
    c, s = math.cos(math.radians(turn - 90)), math.sin(math.radians(turn - 90))
    return [[x + size * (thumb * u * c - v * s), y + size * (thumb * u * s + v * c)] for u, v in shape]


def _reach(turn: float, r0: float, r1: float, x: float = 0, y: float = 0) -> list:
    """One arm as a ray of the sun, in one stroke: from r0 out to an open hand of four spread fingers whose tips touch r1."""
    hand = [(r1 - 30, -4), (r1 - 6, -14), (r1 - 17, -5), (r1, -5), (r1 - 17, 0), (r1, 5), (r1 - 17, 5), (r1 - 6, 14), (r1 - 30, 4)]
    lean = math.degrees(math.asin((r1 - 30) * math.sin(math.radians(4 * 72 / r1)) / r0))        # the arm runs straight into the hand's edge
    return [_polar(r0, turn - lean, x, y)] + [_polar(r, turn + d * 72 / r1, x, y) for r, d in hand[:-1]]


def _hurdle(x: float, y: float, h: float = 60, tip: float = 0, deep: tuple = (26, 16), feet: bool = True) -> list:
    """A hurdle seen from a corner of the track: tip 0 is standing, 90 is flat on the ground."""
    c, s = math.cos(math.radians(tip)), math.sin(math.radians(tip))
    at = lambda up, far: [x + far * deep[0] + up * h * s, y + far * deep[1] + up * h * c]
    out = [(0, [at(0, 0), at(1, 0), at(1, 1), at(0, 1)]), (1, [at(.68, 0), at(.68, 1)])]
    return out + ([(0, [at(0, 0), [x - 14, y]])] if feet else [])


def hurdle_fall(k: int = 0) -> list:
    """Four hurdles in a lane: 0 all standing, 1 the first knocked into the second, 2 three down, 3 every one flat and the runner stood over them."""
    tips = ((0, 0, 0, 0), (62, 24, 0, 0), (86, 80, 52, 14), (88, 88, 88, 88))[k % 4]
    lane = (-98, -66, -34, -2) if k % 4 == 3 else (-92, -44, 4, 52)
    return [part for x, tip in zip(lane, tips) for part in _hurdle(x, -30, 62, tip, feet=False)] + [(2, [[-98, -46], [98, -46]])] + (
        [(2, s) for _, s in il.place(il.figure("free"), 0.66, 0, 34)] if k % 4 == 3 else [])


LEAPS = (  # up to it, over it, away from it
    dict(head=(-34, 62), neck=(-38, 44), hip=(-48, -8), back=(-43, 18), le=(-18, 34), lh=(-2, 50), re=(-60, 28), rh=(-72, 6), lk=(-20, 0), lf=(-26, -40), rk=(-56, -48), rf=(-74, -92)),
    dict(head=(16, 84), neck=(6, 68), hip=(-18, 26), back=(-6, 47), le=(30, 58), lh=(54, 62), re=(-14, 54), rh=(-36, 44), lk=(18, 32), lf=(66, 28), rk=(-46, 30), rf=(-68, 6)),
    dict(head=(48, 60), neck=(42, 42), hip=(32, -8), back=(37, 17), le=(60, 26), lh=(78, 40), re=(20, 22), rh=(2, 8), lk=(50, -46), lf=(42, -92), rk=(8, -28), rf=(-20, -20)),
)


def hurdle_leap(k: int = 0) -> list:
    """The runner and one hurdle: 0 up on her toes in front of it, 1 over it, 2 landing with it behind her."""
    x = (26, -20, -84)[k % 3]
    return il.figure(LEAPS[k % 3]) + [(2 if r else 1, s) for r, s in _hurdle(x, -92, 78, 0, (40, 20))]


def hurdle_dancer(k: int = 0) -> list:
    """The runner dancing beside her hurdle: 0 one arm up, 1 the other way, 2 both arms up, 3 off the ground."""
    pose = ("dance1", "dance2", "free", "jump")[k % 4]
    x = (32, -84, 36, -88)[k % 4]
    return il.place(il.figure(pose), 0.98, (-26, 26, -24, 20)[k % 4]) + [(2 if r else 1, s) for r, s in _hurdle(x, -94, 62, 0, (40, 20))]


def lamp_solo(k: int = 0) -> list:
    """One figure alone under one lamp: 0 standing, 1 and 2 dancing one way and the other, 3 arms wide."""
    pose = ("stand", "dance1", "dance2", "free")[k % 4]
    lamp = [(1, [[-16, 84], [-8, 98], [8, 98], [16, 84], [-16, 84]]), (2, [[-16, 84], [-66, -84]]), (2, [[16, 84], [66, -84]]), (1, _arc(0, -84, 66, 13, 0, 360, 10))]
    return il.place(il.figure(pose), 0.72, 0, -14) + lamp


def lone_rower(k: int = 0) -> list:
    """Somebody alone in a rowing boat: 0 oars back, 1 oars forward, 2 stood up in it with both arms in the air."""
    boat = [(1, [[-84, -14], [-62, -48], [58, -48], [90, -8], [-84, -14]]), (2, [[-98, -62], [-66, -52], [-33, -64], [0, -52], [33, -64], [66, -52], [98, -62]])]
    if k % 3 == 2:
        return il.place(il.figure("free"), 0.62, 0, 42) + boat
    lean, blade = ((-16, (62, -66)), (14, (-58, -70)))[k % 2]
    head = [lean * 1.4, 60]
    return boat + [(0, [[0, -12], [lean, 40]]), (0, _arc(head[0], head[1], 15, 15, 270, 630, 6)), (0, [[lean * .8, 30], [22, 8], list(blade)])]


def heart_door(k: int = 0) -> list:
    """A heart with a door in it: 0 shut, 1 open with somebody in the doorway, 2 that somebody outside, arms up, the door wide behind."""
    heart = [[x, y] for x, y in icons._heart_outline(16)]
    door = [[-20, -40], [-20, 22], [20, 22], [20, -40]]
    if k % 3 == 0:
        return [(0, heart), (1, door + [[-20, -40]]), (1, _arc(11, -10, 4, 4, 0, 360, 4))]
    if k % 3 == 1:
        return [(0, heart), (1, door), (1, [[20, 22], [44, 34], [44, -54], [20, -40]])] + [(2, s) for _, s in il.place(il.figure("stand", simple=True), 0.3, 0, -10)]
    small = icons.arrange([(0, heart), (1, door), (1, [[-20, 22], [-46, 34], [-46, -54], [-20, -40]])], scale=0.78, dx=-22, dy=8)
    return small + [(2, s) for _, s in il.place(il.figure("free"), 0.62, 62, -34)]


def _rays(x: float, y: float, r0: float, r1: float, angles) -> list:
    return [(1, [_polar(r0, a, x, y), _polar(r1, a, x, y)]) for a in angles]


def river_sunrise(k: int = 0) -> list:
    """The sun coming up over the river: 0 a sliver, 1 half of it, 2 clear of the water, 3 the same with every ray out."""
    k %= 4
    water = [(2, [[-98, -30], [98, -30]]), (2, [[-58, -54], [-14, -54]]), (2, [[10, -54], [56, -54]]), (2, [[-30, -76], [30, -76]])]
    if k == 0:
        return [(0, _arc(0, -62, 56, 56, 145, 35, 6))] + water + _rays(0, -62, 72, 92, (60, 90, 120))
    if k == 1:
        return [(0, _arc(0, -30, 48, 48, 180, 0, 9))] + water + _rays(0, -30, 62, 88, (20, 55, 90, 125, 160))
    turn = 0 if k == 2 else 15
    return [(0, _arc(0, 18, 40, 40, 90, 450, 12))] + water + _rays(0, 18, 52, 70 if k == 2 else 82, range(turn, 360, 45 if k == 2 else 30))


def sun_wave(k: int = 0) -> list:
    """Somebody on the bank waving across the water to the sun: 0 the sun low, 1 higher and the arm the other way, 2 both arms up."""
    k %= 3
    pose = dict(il.POSES["free" if k == 2 else "wave"])
    if k == 1:
        pose["rh"] = (12, 98)
    y = (-46, 0, 28)[k]
    sun = [(1, _arc(50, y, 30, 30, 165, 15, 7) if k == 0 else _arc(50, y, 28, 28, 90, 450, 10))] + _rays(50, y, 37, 50, ((30, 60, 90, 120, 150) if k == 0 else range(0, 360, 60)))
    return il.place(il.figure(pose), 0.86, -48, -8) + sun + [(2, [[-98, -92], [-6, -92], [8, -62], [98, -62]])]


def hand_chain(k: int = 0) -> list:
    """Four people in a row holding hands: 0 arms down, 1 every arm up."""
    xs, up = (-75, -25, 25, 75), k % 2
    top, y = (78 if up else -4), 24        # raised hands pass clear of the heads
    arms = [[-98, top]]
    for x in xs:
        arms += [[x, y], [x + 25 if x < 75 else 98, top]]
    out = [(1, arms)]
    for i, x in enumerate(xs):
        hop = 8 if up and i % 2 else 0
        out += [(0, [[x - 12, -88 + hop], [x, -26], [x, 38]] + _arc(x, 48, 9, 9, 270, 630, 6)[1:]), (0, [[x, -26], [x + 12, -88 + hop]])]
    return out


def clap_palms(k: int = 0) -> list:
    """Two open palms: 0 apart, 1 together, with the clap flying off them."""
    if k % 2 == 0:
        return [(0, _palm(-46, -60, 108, 1.9)), (0, _palm(46, -60, 72, 1.9, -1))]
    return [(0, _palm(-38, -88, 90, 1.9)), (0, _palm(38, -88, 90, 1.9, -1))] + _rays(0, 4, 26, 74, (30, 60, 90, 120, 150))        # edge to edge, never crossing


def crowd_lift(k: int = 0) -> list:
    """A figure carried over the crowd on open palms: 0 lifted at one side, 1 passed along and higher, arms wide."""
    x, y, tilt = ((-14, 30, 6), (12, 44, -8))[k % 2]
    body = [(0, [[-78, 6], [-40, -2], [0, 0], [40, 4]]), (0, _arc(56, 6, 15, 15, 180, 540, 7)), (0, [[14, 40], [28, 6], [2, -14]]), (0, [[-78, -14], [-40, -2]])]
    up = [(1, [[x0, -96], [x0, -52]] + _palm(x0, -52, 90 + (5 if (i + k) % 2 else -5), 1.05, 1 if i < 2 else -1)) for i, x0 in enumerate((-72, -24, 24, 72))]
    return _all(body, turn=tilt, dx=x, dy=y) + up


def box_speaker(k: int = 0) -> list:
    """Somebody speaking from an upturned box, three heads listening: 0 one arm out, 1 both arms up."""
    who = il.place(il.figure("offer" if k % 2 == 0 else "free"), 0.62, -30, 24)
    box = [(1, [[-58, -36], [-4, -36], [-4, -72], [-58, -72], [-58, -36]])]
    heads = [(2, stroke) for x, dy in ((28, 0), (74, 6)) for stroke in (_arc(x, -56 + dy, 13, 14, 90, 450, 6), [[x - 20, -98], [x - 13, -78 + dy], [x + 13, -78 + dy], [x + 20, -98]])]
    return who + box + heads + [(2, [[14, 62 + d], [44, 70 + 2 * d]]) for d in ((0, 14) if k % 2 else (0, 14, -12))]


def flat_bridge(k: int = 0) -> list:
    """A hurdle laid flat over a gap in the bank: 0 she stands in front of it, 1 half way over, 2 across, both arms up."""
    x, pose = ((-66, "stand"), (0, "dance1"), (66, "free"))[k % 3]
    banks = [(2, [[-98, -44], [-36, -44], [-36, -92]]), (2, [[98, -44], [36, -44], [36, -92]]), (2, [[-28, -80], [-10, -72], [10, -82], [28, -74]])]
    plank = [(1, [[-46, -40], [46, -40], [54, -28], [-38, -28], [-46, -40]]), (1, [[18, -40], [26, -28]])]
    return il.place(il.figure(pose), 0.66, x, 26) + plank + banks


def choir_mouth(k: int = 0) -> list:
    """A simple singing mouth: 0 a hum, 1 a round one, 2 wide open, lips round the opening, 3 a held smile."""
    k %= 4
    if k == 0:
        return [(0, [[-70, 0], [-26, 16], [0, 8], [26, 16], [70, 0], [30, -18], [-30, -18], [-70, 0]]), (1, [[-52, 0], [52, 0]])]
    if k == 1:
        return [(0, _arc(0, 0, 44, 56, 90, 450, 10)), (1, _arc(0, 0, 24, 34, 90, 450, 7))]
    if k == 2:
        return [(0, [[-80, 12], [-30, 50], [0, 40], [30, 50], [80, 12], [44, -48], [0, -62], [-44, -48], [-80, 12]]), (1, [[-52, 14], [52, 14], [26, -32], [-26, -32], [-52, 14]])]
    return [(0, [[-92, 30], [0, 18], [92, 30], [52, -40], [0, -56], [-52, -40], [-92, 30]]), (1, [[-74, 6], [74, 6]])]


MINE = {
    "hurdle_fall": icons.Icon(hurdle_fall, 4, {11: 150}, "four hurdles in a lane, going down like dominoes"),
    "hurdle_leap": icons.Icon(hurdle_leap, 3, {11: 150}, "a hurdler: up to it, over it, away from it"),
    "hurdle_dancer": icons.Icon(hurdle_dancer, 4, {8: 165}, "somebody dancing beside a hurdle"),
    "lamp_solo": icons.Icon(lamp_solo, 4, {8: 155}, "one figure alone under one lamp, dancing"),
    "lone_rower": icons.Icon(lone_rower, 3, {11: 160}, "somebody alone in a rowing boat, then stood up in it"),
    "heart_door": icons.Icon(heart_door, 3, {11: 150}, "a heart with a door in it, and who comes out"),
    "river_sunrise": icons.Icon(river_sunrise, 4, {11: 140}, "the sun coming up over a river, a step at a time"),
    "sun_wave": icons.Icon(sun_wave, 3, {11: 150}, "somebody waving across the water to the sun"),
    "hand_chain": icons.Icon(hand_chain, 2, {11: 170}, "four people holding hands, arms down, arms up"),
    "clap_palms": icons.Icon(clap_palms, 2, {11: 130}, "two open palms, then a clap"),
    "crowd_lift": icons.Icon(crowd_lift, 2, {11: 170}, "a figure carried over the crowd on open palms"),
    "box_speaker": icons.Icon(box_speaker, 2, {11: 120}, "somebody speaking from a box to a few heads"),
    "flat_bridge": icons.Icon(flat_bridge, 3, {11: 120}, "a hurdle laid flat as a bridge, and somebody crossing it"),
    "choir_mouth": icons.Icon(choir_mouth, 4, {11: 150}, "a simple singing mouth: a hum, round, wide, a smile"),
}
icons.add(MINE, {
    "hurdle_fall": (4, {"sport"}), "hurdle_leap": (4, {"sport", "people"}), "hurdle_dancer": (4, {"party", "people"}), "lamp_solo": (3, {"people", "story"}),
    "lone_rower": (2, {"people", "story"}), "heart_door": (3, {"love", "story"}), "river_sunrise": (3, {"summer"}), "sun_wave": (3, {"summer", "people"}),
    "hand_chain": (4, {"party", "people"}), "clap_palms": (4, {"party"}), "crowd_lift": (4, {"party", "people"}), "box_speaker": (2, {"people", "story"}),
    "flat_bridge": (2, {"story"}), "choir_mouth": (3, {"music"}),
})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "JOY (Overcome)"
ARTIST = "Joy Anonymous"
AUDIO = "music/joy-overcome.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "joy-overcome-lyrics.txt"
DURATION = 216.547
BPM = 126.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.012
G = m.Grid(BPM)

SECTIONS = [(-1, "people talking"), (4, "the kick, and high voices"), (12, "the whole break: three arms"), (20, "the verse alone"),
            (28, "the verse, drums back: five arms"), (36, "mist: haze"), (44, "drums back: the hurdles fall"), (52, "pads: the choir and the chain"),
            (60, "the verse, bare: nine arms"), (68, "the verse, full"), (76, "one syllable, knocking"), (84, "the extra bar"),
            (85, "THE PEAK: rainbow"), (101, "the drums stop: morning"), (108, "the credits")]
DROPS = (4, 12, 28, 44, 60, 85)              # the bars the kick (or the snare) comes in on: each out of the dark
PEAK, PEAK_END = 85, 101                     # the only bars the rainbow is allowed in
HAZE_FROM, HAZE_END = 36, 42.8               # nothing drawn here: only beams in the air
BLACKOUT = 1.10                              # seconds of dark before a drop: about two beats
BUILTINS = {(56, 1): "prog:animation_a:21", (96, 1): "prog:animation_b:8"}      # a leaping fish, a dancer with sparks: two bars each
HAZE_DROPS = tuple(n for r in [random.Random("joy-overcome")] for n in DROPS if r.random() < 1 / 3)

# The break, in sixteenths of a bar, over its four bars (the last is the fill). The off-beats are swung: 7.5, not 7.
KICKS = ((0, 6, 7.5), (0, 6, 7.5, 10), (0, 6, 7.5), (0, 7.5, 10, 13.5))
SNARES = ((4, 12), (4, 12), (4, 12), (4, 9.2, 11.8, 15.1))
KICK_BARS = ((4, 20), (28, 36), (44, 52), (60, 76), (85, 101))
SNARE_BARS = ((12, 20), (28, 76), (85, 101))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


def phase(n: int) -> int:
    """Which of the break's four bars bar n is: one bar goes missing from the count at 84."""
    return (n - (PEAK if n >= PEAK else 0)) % 4


def strokes(n: int) -> list[tuple[float, str]]:
    """What the drummer hits in bar n: [(sixteenth, "kick" or "snare")]."""
    played = lambda spans: any(a <= n < b for a, b in spans)
    return sorted([(h, "kick") for h in KICKS[phase(n)] if played(KICK_BARS)] + [(h, "snare") for h in SNARES[phase(n)] if played(SNARE_BARS)])


# Where each line of the page starts: {line: (bar, beat)}. The lines that are missing are not sung whole in this file (see the docstring).
_VERSE = ((0, 3), (2, 3.5), (4, 3), (6, 3.1))
SUNG = {**{1 + i: (20 + n, b) for i, (n, b) in enumerate(_VERSE)}, **{5 + i: (28 + n, b) for i, (n, b) in enumerate(_VERSE)},
        13: (42, 3.5), 14: (50, 3.5), **{15 + i: (60 + n, b) for i, (n, b) in enumerate(_VERSE)}, **{19 + i: (68 + n, b) for i, (n, b) in enumerate(_VERSE)},
        24: (83, 3.1), **{25 + i: (85 + n, b) for i, (n, b) in enumerate(_VERSE)}, 29: (94, 3.5), 30: (98, 3.1)}
OWN_WORDS = ("JOY", "OVERCOME", "JOY ANONYMOUS")
# The only other words that may be shown, under the picture on this bar and beat: (line, place in the line, digest).
# Another page, or none, and the picture is there alone.
VOCALS = {(21, 2.05): (1, -1, "68d6641ff942"), (23, 2.12): (2, -2, "5b3975651c3c"), (25, 2): (3, -1, "13d6db0292e9"), (35, 2.33): (8, -1, "c23b31a0179b"),
          (61, 2.05): (15, -1, "68d6641ff942"), (65, 2): (17, -1, "13d6db0292e9"), (67, 2.33): (18, -1, "c23b31a0179b"), (86, 2.05): (25, -1, "68d6641ff942")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, whatever headers the page has."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and " - " in lines[0] and TITLE.split(" (")[0].lower() in lines[0].lower():      # the page's own heading
        lines = lines[1:]
    text = dict(enumerate(lines, 1))
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=text.get(i) or None, yours=bool(text.get(i)), role=f"line {i}") for i, (n, beat) in SUNG.items()]
    return rows, [f"{len(lines)} lines on the page, 30 expected"] if lines and len(lines) != 30 else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, in capitals, if the page has the very word expected there."""
    if at not in VOCALS:
        return None
    line, place, digest = VOCALS[at]
    words = re.findall(r"[a-z0-9]+", (next(r for r in rows if r.role == f"line {line}").text or "").lower())
    if not -len(words) <= place < len(words) or hashlib.sha256(words[place].encode()).hexdigest()[:12] != digest:
        return None
    return words[place].upper()


# --- the sun of raised arms: the show's motif -----------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
STAGES = (3, 5, 7, 9, 10, 10, 12)            # how many arms it has, each time it comes


def sun_of_arms(stage: int, colors: tuple, knot: bool = False) -> list:
    """The sun whose rays are arms. Up to seven arms it is still coming over the water; after that it is whole."""
    n = STAGES[stage]
    if n <= 7:
        spread = (100, 136, 156)[stage]
        parts = [(0, _arc(0, -58, 40, 40, 180, 0, 8)), (2, [[-100, -58], [100, -58]]), (2, [[-54, -78], [54, -78]])]
        parts += [(i % 2, _reach(90 - spread / 2 + spread * i / (n - 1), 52, 152, 0, -58)) for i in range(n)]
        return icons.render(parts, colors, 325)
    arms = [_reach(90 + 360 * i / n, 34 if not knot else 46, 100) for i in range(n)]
    if len(colors) > 3:
        out = [p for i, arm in enumerate(arms) for p in icons.render([(0, arm)], (colors[i % len(colors)],), 335)]
    else:
        out = icons.render([(i % 2, arm) for i, arm in enumerate(arms)], colors, 335)
    if knot:
        return out + brand.knot("white", size=235, y=22, budget=30)
    return out + icons.render([(0, _arc(0, 0, 24, 24, 0, 360, 8))], (colors[1],), 335)


def choir(mouths: tuple, colors: tuple, size: float = 150) -> list:
    """Mouths side by side, each on its own step of the song, never touching; from four up they stand in two rows."""
    rows = [mouths] if len(mouths) < 4 else [mouths[:len(mouths) // 2], mouths[len(mouths) // 2:]]
    half = {0: .70, 1: .44, 2: .80, 3: .92}
    out, i = [], 0
    for j, row in enumerate(rows):
        room, widths = 640 - 24 * (len(row) - 1), [2 * half[k] for k in row]
        scale = min(size, room / sum(widths))
        gap = min(60, (640 - scale * sum(widths)) / max(1, len(row) - 1))
        x = -(scale * sum(widths) + gap * (len(row) - 1)) / 2
        for k, w in zip(row, widths):
            out += icons.icon("choir_mouth", k, colors if i % 2 == 0 else colors[1:] + colors[:1], scale, x + scale * w / 2, 0 if len(rows) == 1 else (150, -140)[j])
            x += scale * w + gap
            i += 1
    return out


# --- the title word, a different way each time ------------------------------------------------------------------------

def _letter(ch: str, color: str, x: float, y: float, height: float) -> list:
    """One capital, centred on (x, y)."""
    pieces = m.glyph_strokes(ch, "Futural", height, 0)[0]
    xs, ys = zip(*(p for stroke in pieces for p in stroke))
    dx, dy = x - (min(xs) + max(xs)) / 2, y - (min(ys) + max(ys)) / 2
    return art.to_points([[[px + dx, py + dy] for px, py in stroke] for stroke in pieces], art.COLORS[color], steps=2)


def joy(k: int) -> tuple[list, dict, str]:
    """(points, motion, how) of the k-th time the word goes up."""
    if k == 0:
        o = icons.render([(0, _arc(0, 0, 62, 62, 90, 450, 12))] + _rays(0, 0, 76, 100, range(0, 360, 45)), ("yellow", "red"), 150)
        return _letter("J", "white", -240, 0, 300) + o + _letter("Y", "white", 240, 0, 300), {11: 118}, "its O the sun"
    if k == 1:
        y = icons.render(il.figure("free", head=17), ("yellow", "white"), 185, 215, 0)
        return _letter("J", "red", -230, 0, 330) + _letter("O", "red", -10, 0, 330) + y, {11: 122}, "its Y somebody with both arms up"
    if k == 2:
        hurdle = icons.render([(0, [[-98, -100], [-98, -20], [98, -20], [98, -100]]), (1, [[-98, -46], [98, -46]])], ("red", "yellow"), 330)
        return [p for ch, x, c in (("J", -190, "yellow"), ("O", 0, "white"), ("Y", 190, "yellow")) for p in _letter(ch, c, x, 110, 270)] + hurdle, {11: 120}, "standing on a hurdle"
    if k == 3:
        palms = icons.render([(0, [[x, -100]] + _palm(x, -84, 90, 0.95, 1 if x < 0 else -1)) for x in (-62, 0, 62)], ("white",), 330)
        return [p for ch, x, y in (("J", -205, 70), ("O", 0, 110), ("Y", 205, 70)) for p in _letter(ch, "yellow", x, y, 260)] + palms, {11: 124}, "held up on open palms"
    rays = m.radial(12, SIX, 335, 290, 15)
    return [p for ch, x, c in (("J", -185, "red"), ("O", 0, "yellow"), ("Y", 185, "cyan")) for p in _letter(ch, c, x, 0, 280)] + rays, {11: 128}, "a colour a letter, rays round it"


def artist_card() -> list:
    """The artist over the river, the sun behind the second word."""
    return (m.lettering("JOY", "Futural", "gold", 190, y=150, budget=46, width=200) + m.lettering("ANONYMOUS", "Futural", "white", 130, y=-110, budget=92, width=325)
            + m.sheets((-270,), "red"))


def title_card() -> list:
    """The title: one word standing on a hurdle's bar, the other written along the ground under it."""
    bar_ = m.segs([((-280, 20), (280, 20))], "red")
    return m.lettering("JOY", "Futural", "gold", 230, y=165, budget=50, width=230) + bar_ + m.lettering("OVERCOME", "Futural", "white", 140, y=-120, budget=92, width=325)


# --- the score ------------------------------------------------------------------------------------------------------

NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}
# What the drummer throws up: (kicks, snares). A kick is something round that shrinks away; a snare is all points.
HEADS = (((m.SAW_RING, "arcs"), (m.RING, "arcs"), (m.IRIS, "arcs"), (m.DASH_RING, "arcs")), ((m.STAR8, "lines"), (m.STAR12, "lines")))
LANES = (((m.BARS, "lines"), (m.RAILS, "lines"), (m.LINE, "lines"), (m.SIDES, "lines")), ((m.CROSS, "lines"), (m.X, "lines")))
ARMS = (((m.FAN5, "lines"), (m.Y3, "lines"), (m.WEDGES, "lines"), (m.VEE, "lines")), ((m.STAR12, "lines"), (m.SUN, "arcs")))
PETALS = (((m.FLOWER, "arcs"), (m.BLOOM, "arcs"), (m.PETALS, "arcs"), (m.WAVY_RING, "arcs")), ((m.STAR_RING, "arcs"), (m.STAR7, "lines")))
WHEELS = (((m.WEDGES, "lines"), (m.BLADES, "lines"), (m.SWIRL, "arcs"), (m.TREFOIL, "lines")), ((m.SHARDS, "lines"), (m.STAR8, "lines")))


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows = rows
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.85, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], NO_PULSE(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, note: str, size: float = 320, move: dict | None = None, extra: list | None = None,
             **how) -> show.Cue | None:
        """One of the pictures; if the page has the word that belongs to this moment (VOCALS), it goes under it."""
        move = NO_PULSE(move or icons.ICONS[name].motion) or {11: 150}
        said = key_word(self.rows, (n, beat))
        if said:
            pts, room = icons.icon(name, k, colors, 185, y=140, **how), min(self.room(bar(n, beat)), 150)
            if m.readable(said, "Futural", room - len(pts)):
                letters = m.lettering(said, "Futural", {"yellow": "gold", "purple": "violet"}.get(colors[1], colors[1]), 150, y=-190, budget=room - len(pts), width=305)
                return self.pic(n, beat, note + ", and the line's word", pts + letters, {11: 118}, text=said, look=f"icon:{name}")
        return self.pic(n, beat, note, icons.icon(name, k, colors, size, **how) + (extra or []), move, look=f"icon:{name}")

    def sun(self, n: float, beat: float, stage: int, colors: tuple, move: dict, knot: bool = False, extra: list | None = None, note: str = "") -> show.Cue | None:
        cue = self.pic(n, beat, f"THE SUN OF RAISED ARMS: {STAGES[stage]} arms{note}", sun_of_arms(stage, colors, knot) + (extra or []), move, look="sun")
        if cue:
            cue.stage = stage
        return cue

    def joy(self, n: float, beat: float, k: int) -> show.Cue | None:
        points, move, how = joy(k)
        return self.pic(n, beat, f"JOY, {how}", points, move, text="JOY", look=f"title:{k}")

    def sing(self, n: float, beat: float, mouths: tuple, colors: tuple, note: str, size: float = 170, move: dict | None = None) -> show.Cue | None:
        return self.pic(n, beat, f"the choir, {len(mouths)}: {note}", choir(mouths, colors, size), move or {11: 165}, look="choir")

    def specs(self, n: float, beat: float, label: str, scenes: list, look: str) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.105
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def drums(self, n: int, beat: float, beats: float, looks: tuple, colors: tuple, label: str, k: int = 0, own: bool = False, late: float = 0.5) -> show.Cue | None:
        """Beams on the break: from bar n + beat, for `beats`, a cone on every kick and a star on every snare. The strokes keep their places
        whatever beat the list starts on, so where the wire needs it the list starts a little later (up to `late` beats) and nothing slips.
        own: every colour (the peak only)."""
        for i in range(round(late / .05) + 1):
            cue = self._strokes(n, round(beat + .05 * i, 2), round(beats - .05 * i, 2), looks, colors, label, k, own)
            if cue or i == round(late / .05):
                return cue
            self.missed.pop()

    def _strokes(self, n: int, beat: float, beats: float, looks: tuple, colors: tuple, label: str, k: int, own: bool) -> show.Cue | None:
        from .. import library
        tones = library.program_colors(colors)
        start, end = beat * 4, (beat + beats) * 4
        hits = [(16 * j + h, what) for j in range(int(end // 16) + 1) for h, what in strokes(n + j) if start - .01 <= 16 * j + h < end - .6]
        steps = []                                                     # (sixteenth it starts on, spec)
        lead = not hits or hits[0][0] - start > .6                     # less than a tenth of a second: open on the stroke
        if lead:
            steps.append((start, m.spec(*looks[0][k % 4], color=tones[-1], size=120, rotate=215)))
        for i, (h, what) in enumerate(hits):
            until = hits[i + 1][0] if i + 1 < len(hits) else end
            kick = what == "kick"
            picture, group = looks[0][(i + k) % 4] if kick else looks[1][(i + k) % 2]
            light = {"color": m.OWN, "flow": 215} if own else {"color": tones[(i % (len(tones) - 1)) if kick else -1]}
            drift = {"hmove": 215} if (i + k) % 2 else {"vmove": 215}
            steps.append((h if i or lead else start, m.spec(picture, group, **light, rotate=(250, 205)[i % 2], **drift)))
            if until - h >= 3 and len(steps) < 7:
                steps.append((h + 1.7, m.spec(picture, group, **light, size=80 if kick else 40, rotate=(250, 225)[i % 2], zoom=225)))
        edges = [round((at - start) * BEAT / 4 * 10) for at, _ in steps] + [round((end - start) * BEAT / 4 * 10)]
        scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (_, (g, p, ch)), a, b in zip(steps, edges, edges[1:])]
        cue = self.specs(n, beat, label, scenes[-1:] + scenes[:-1], "drums")
        if cue:
            cue.hits = [h for h, _ in hits]
        return cue

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn = m.PATTERNS[name]
        looks = [("lines", m.TREFOIL, x[2]) if x[:2] == ("lines", m.PINWHEEL) else x for x in fn(k=k)] if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            looks = m.busy(looks, wrap)
        elif wrap == "rainbow":
            looks = m.also(m.tint(looks, m.OWN), flow=(200, 250)[k % 2])
        looks = looks[:steps]
        return self.specs(n, beat, f"{a} and {b} beams: {name}" if wrap != "rainbow" and name != "burst" else f"beams in every colour: {name}",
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
        """The dark, then the first kick exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.drums(n, 0, beats, looks, colors, label, k, own, late=0)

    def rise(self, n: int, beat: float, beats: float, colors: tuple, label: str, shapes: tuple = (m.STAR8, m.STAR12)) -> None:
        """Flashes, faster and faster, for `beats` from bar n + beat."""
        from .. import library
        tones = library.program_colors(colors)
        lit = lambda i: m.spec(shapes[i % len(shapes)], color=tones[i % len(tones)], rotate=(64 - 7 * i) % 65, zoom=225)
        self.specs(n, beat, label, G.riser(lit, beats, 0.3, 0.1), "riser")


NIGHT = ("purple", "white", "blue")
CORAL = ("red", "yellow", "white")
BARE = ("white", "red", "yellow")
MIST = ("red", "purple", "white")
DAY = ("yellow", "white", "red")


def _talking(s: Score) -> None:
    """Bars 0-3, no beat: the river, and people talking on the bank."""
    river = icons.render([(0, [[-100 + 20 * i, (8, -8)[i % 2]] for i in range(11)])], ("purple",), 330)
    s.pic(0, 1.6, "before daylight: the river, one violet line", river, {11: 200}, look="river")
    s.lib(0, 3, "haze:light_sheet_sweep", ("purple", "blue"), {10: 150, 11: 90})
    s.sing(1, 1, (0, 1), NIGHT, "two people talking", 230)
    s.sing(1, 3, (1, 0), NIGHT, "the other one answers", 230)
    s.sing(2, 1.2, (0, 1, 3), NIGHT, "and a third", 190)
    s.sing(2, 3.4, (3, 0, 1), NIGHT, "all at once", 190)


def _voices(s: Score) -> None:
    """Bars 4-11: the kick, and high voices with no words, a mouth to each glide. A hurdle is seen, and the runner pulls up short of it."""
    s.hit(4, 2.4, HEADS, ("purple", "white"), "THE KICK COMES IN: cones, violet and white")
    s.sing(4, 2.5, (2,), NIGHT, "one high voice, wide open", 300, {11: 170})
    s.drums(5, 1.4, 2, HEADS, ("purple", "blue", "white"), "cones on the kick, violet and blue", 1)
    s.sing(5, 3.6, (1, 2), NIGHT, "two of them, on the long glide", 230, {11: 170})
    s.beam(6, 2, "orbit", "blue", "purple", 0, 2.8)
    s.sing(7, .9, (2, 1, 1, 2), NIGHT, "four, answering", 180, {11: 175})
    s.drums(7, 3.3, 3, LANES, ("purple", "blue", "white"), "lanes on the kick, turning", 2)
    s.icon(8, 2.5, "hurdle_leap", 0, ("white", "purple", "blue"), "the runner pulls up in front of a hurdle", 325, {11: 140})
    s.lib(9, 0.4, "haze:ceiling_and_floor", ("purple", "blue"), {7: 165})
    s.drums(9, 2.8, 2.6, HEADS, ("blue", "white", "purple"), "cones on the kick", 2)
    s.icon(10, 1.9, "hurdle_fall", 0, ("white", "purple", "blue"), "and there are more behind it, all standing", 330, {8: 165})
    s.rise(11, .2, 1.6, ("purple", "white"), "flashes, faster")


def _three_arms(s: Score) -> None:
    """Bars 12-19: the snare. The first three arms come over the water; she clears the hurdle; a choir from bar 16."""
    s.hit(12, 2.9, HEADS, CORAL, "THE WHOLE BREAK: a cone on every kick, a star on every snare, coral and yellow")
    s.sun(12, 3, 0, ("yellow", "red", "white"), {8: 190, 11: 150})
    s.lib(13, .6, "haze:fan_swing", ("red", "yellow"), {8: 200})
    s.drums(13, 3, 2.4, ARMS, CORAL, "fans on the kick", 1)
    s.joy(14, 1.4, 0)
    s.icon(14, 3.9, "hurdle_leap", 0, ("yellow", "red", "white"), "up to the hurdle again", 325, {8: 175, 11: 150})
    s.icon(15, 1.9, "hurdle_leap", 1, ("yellow", "red", "white"), "AND OVER IT", 330, {8: 185, 11: 150})
    s.drums(16, .3, 2.2, HEADS, CORAL, "cones and stars: she is over", 2)
    s.sing(16, 2.5, (2, 3, 1, 3, 2), CORAL, "a real choir now, five of them", 180, {8: 190, 11: 150})
    s.drums(17, .9, 2, WHEELS, CORAL, "wheels on the break", 0)
    s.lib(17, 3, "logo:knot_halo", ("yellow", "red"), {8: 190})
    s.drums(18, 1.4, 2, ARMS, CORAL, "fans on the break", 2)
    s.icon(18, 3.5, "hurdle_leap", 2, ("yellow", "red", "white"), "landed, and the hurdle is behind her", 325, {8: 180, 11: 150})
    s.beam(19, 1.9, "curtain", "red", "yellow", 1, 2)


def _verse(s: Score, first: int, looks: list) -> None:
    """The four lines of a verse. looks: for each line, its (beat offset, picture, step, colours, note, how) where it starts and where its last word falls."""
    for n, beat, name, k, colors, note, how in looks:
        s.icon(first + n, beat, name, k, colors, note, **how)


def _alone(s: Score) -> None:
    """Bars 20-27: the voice with no drums. White and coral, one picture at a time, a thin sheet of light between."""
    s.beam(20, 0, "beam", "white", "white", 0)
    a, b = BARE, ("white", "yellow", "red")
    _verse(s, 20, [(0, 3, "hurdle_dancer", 0, a, "line 1: somebody dancing by the hurdle", dict(move={8: 150})),
                   (1, 2.05, "hurdle_dancer", 1, a, "line 1, its last word: and the other way", dict(move={8: 155}))])
    s.lib(22, .5, "haze:searchlights", ("white", "red"), {8: 160})
    _verse(s, 22, [(0, 3.5, "lamp_solo", 0, b, "line 2: one figure under one lamp", dict(move={11: 130})),
                   (1, 2.12, "lone_rower", 0, a, "line 2, its last word: alone on the river", {})])
    s.lib(24, .5, "haze:light_sheet_sweep", ("red", "white"), {10: 160})
    _verse(s, 24, [(0, 3, "heart_door", 0, ("red", "white", "yellow"), "line 3: a heart with a door in it", {}),
                   (1, 2, "heart_door", 2, ("red", "white", "yellow"), "line 3, its last word: out through the door", {})])
    s.lib(26, .5, "haze:three_planes", ("white", "red", "yellow"), {8: 165})
    s.icon(26, 3.1, "sun_wave", 0, b, "line 4: a wave to the far bank, the sun just showing")


def _five_arms(s: Score) -> None:
    """Bars 28-35: the same four lines with the break under them."""
    s.hit(28, 2.9, HEADS, CORAL, "THE DRUMS ARE BACK: cones and stars, coral and yellow", 1)
    s.sun(28, 3, 1, ("yellow", "red", "white"), {8: 200, 11: 150}, note=", and line 1")
    s.icon(29, 2.05, "hurdle_dancer", 2, ("yellow", "red", "white"), "line 1, its last word: both arms up", move={8: 200})
    s.drums(30, .4, 3, WHEELS, CORAL, "wheels on the break", 1)
    s.icon(30, 3.5, "lamp_solo", 1, ("yellow", "white", "red"), "line 2: under the lamp, dancing now", move={8: 185})
    s.icon(31, 2.12, "lone_rower", 1, ("yellow", "red", "white"), "line 2, its last word: rowing", move={8: 180, 11: 150})
    s.drums(32, .5, 2.4, LANES, CORAL, "lanes on the break", 1)
    s.icon(32, 3, "heart_door", 0, ("red", "yellow", "white"), "line 3: the door in the heart", move={8: 180, 11: 150})
    s.icon(33, 2, "heart_door", 1, ("red", "yellow", "white"), "line 3, its last word: it opens", move={8: 180, 11: 150})
    s.drums(34, .4, 2.6, ARMS, CORAL, "fans on the break", 0)
    s.icon(34, 3.1, "sun_wave", 1, ("white", "yellow", "red"), "line 4: a wave to the sun", move={8: 175, 11: 150})
    s.icon(35, 2.33, "river_sunrise", 1, ("yellow", "red", "white"), "line 4, its last word: half the sun is up", move={8: 175, 11: 150})


def _mist(s: Score) -> None:
    """Bars 36-43: no kick. Morning mist: nothing drawn, eight bars of planes, fans and cones in the air, coral and violet."""
    p, w = ("red", "purple"), ("purple", "white")
    for n, beat, name, colors, move in (
            (36, .7, "haze:sunburst_breathe", p, {7: 165, 8: 170}), (36, 2.7, "haze:harp_sweep", MIST, {9: 205}), (37, 2.6, "haze:scissor_planes", p, {7: 190})):
        s.lib(n, beat, name, colors, move)
    s.beam(38, 1.2, "liquid", "red", "purple", 0)
    s.lib(38, 3, "haze:searchlights", w, {8: 185})
    s.lib(39, 1, "haze:fan_swing", p, {8: 180})
    s.beam(39, 3.6, "scissor", "purple", "red", 1, 3)
    s.lib(40, 2.6, "haze:double_helix", MIST, {7: 175})
    s.lib(41, .8, "haze:gateway", w, {7: 175, 8: 165})
    s.beam(41, 3.4, "tunnel", "red", "purple", 0, 2.6)
    s.lib(42, 1.6, "haze:three_planes", MIST, {8: 195})
    s.icon(42, 3.5, "lone_rower", 0, ("white", "red", "purple"), "line 13: a rower comes out of the mist", move={11: 160})


def _hurdles_fall(s: Score) -> None:
    """Bars 44-51: the drums back. Seven arms, and four hurdles go down, one every half bar."""
    s.hit(44, 2.9, LANES, CORAL, "THE DRUMS ARE BACK: lanes and crosses, coral and yellow", 0)
    s.sun(44, 3, 2, ("yellow", "red", "white"), {8: 205, 11: 150})
    s.drums(45, 1.4, 2.4, HEADS, CORAL, "cones and stars", 3)
    for k, (n, beat) in enumerate(((46, 0), (46, 2), (47, 0), (47, 2))):
        s.icon(n, beat, "hurdle_fall", k, ("yellow", "red", "white"), ("four hurdles in the lane", "the first goes over", "three down", "EVERY ONE FLAT")[k], 330, {11: 190})
    s.drums(48, .4, 2.2, WHEELS, CORAL, "wheels on the break", 2)
    s.joy(48, 2.7, 2)
    s.icon(49, 1, "clap_palms", 0, ("yellow", "white", "red"), "two open palms", 320, {11: 160})
    s.icon(49, 3, "clap_palms", 1, ("yellow", "red", "white"), "CLAP, on the snare", 325, {8: 200, 11: 150})
    s.drums(50, 1.4, 2, ARMS, CORAL, "fans on the break", 3)
    s.icon(50, 3.5, "lamp_solo", 2, ("yellow", "red", "white"), "line 14: alone under the lamp, and dancing", move={8: 200})
    s.icon(51, 2.12, "lone_rower", 2, ("yellow", "red", "white"), "line 14, its last word: stood up in the boat", move={8: 190, 11: 150})


def _chain(s: Score) -> None:
    """Bars 52-59: pads, a snare, no kick. The choir and a line of people; the projector's own leaping fish; then the climb."""
    s.sing(52, .5, (0, 1, 0), ("white", "red", "yellow"), "humming over the pads", 220)
    s.sing(52, 3, (2, 1, 2), ("white", "red", "yellow"), "and opening", 220, {11: 180})
    s.icon(53, 1, "hand_chain", 0, BARE, "four people, hand in hand", move={11: 160})
    s.icon(53, 3, "hand_chain", 1, BARE, "every arm up, on the snare", move={11: 190})
    s.beam(54, 1.6, "bloom", "red", "yellow", 0, 2.4)
    s.icon(55, .5, "crowd_lift", 0, ("yellow", "white", "red"), "somebody lifted on open palms", move={11: 165})
    s.icon(55, 2.6, "crowd_lift", 1, ("yellow", "white", "red"), "and passed along", move={11: 185})
    s.lib(56, 1, BUILTINS[(56, 1)], None)
    s.lib(58, .5, "logo:knot_hexagon", ("red", "yellow"), {8: 185})
    s.rise(58, 3.2, 2.5, ("red", "white", "yellow"), "flashes, faster and faster")


def _nine_arms(s: Score) -> None:
    """Bars 60-67: the kick and the voice nearly alone. Daylight: yellow and white. The sun is clear of the water."""
    a, b = DAY, ("yellow", "red", "white")
    s.hit(60, 2.9, HEADS, ("yellow", "white"), "THE KICK, BARE: cones, yellow and white", 2)
    s.sun(60, 3, 3, a, {6: 165}, note=", clear of the water, and line 1")
    s.icon(61, 2.05, "hurdle_dancer", 3, a, "line 1, its last word: off the ground", move={8: 200})
    s.drums(62, .4, 3, LANES, ("yellow", "white"), "lanes on the break", 3)
    s.icon(62, 3.5, "lamp_solo", 3, a, "line 2: arms wide under the lamp", move={8: 190})
    s.icon(63, 2.12, "lone_rower", 0, a, "line 2, its last word: out on the river", move={8: 185, 11: 150})
    s.drums(64, .5, 2.4, HEADS, ("yellow", "red", "white"), "cones and stars", 0)
    s.icon(64, 3, "heart_door", 1, ("red", "white", "yellow"), "line 3: the door is open", move={8: 185, 11: 150})
    s.icon(65, 2, "heart_door", 2, ("red", "white", "yellow"), "line 3, its last word: and out", move={8: 185, 11: 150})
    s.drums(66, .4, 2.6, WHEELS, b, "wheels on the break", 3)
    s.icon(66, 3.1, "sun_wave", 1, a, "line 4: a wave across the water", move={8: 180, 11: 150})
    s.icon(67, 2.33, "river_sunrise", 2, a, "line 4, its last word: the whole sun, clear of the river", move={8: 175, 11: 150})


def _full(s: Score) -> None:
    """Bars 68-75: the verse once more, everything playing. JOY with somebody for its Y; a line of dancers; the heart flies."""
    a, b = CORAL, DAY
    s.drums(68, .7, 2.2, ARMS, a, "fans on the break", 1)
    s.icon(68, 3, "hand_chain", 1, b, "line 1: now there are four of them", move={8: 200, 11: 150})
    s.icon(69, 2.05, "hurdle_dancer", 0, b, "line 1, its last word: the dance by the hurdle", move={8: 215})
    s.joy(70, 1, 1)
    s.icon(70, 3.5, "lamp_solo", 1, b, "line 2: the lamp again, brighter", move={8: 210})
    s.icon(71, 2.12, "lone_rower", 2, b, "line 2, its last word: stood up in the boat, arms up", move={8: 195, 11: 150})
    s.drums(72, .5, 2.4, HEADS, a, "cones and stars", 2)
    s.icon(72, 3, "heart_door", 2, ("red", "yellow", "white"), "line 3: straight out of the door", move={8: 195, 11: 150})
    s.lib(73, 2, "logo:knot_echo", ("yellow", "red"), {8: 195})
    s.drums(74, .5, 2.5, WHEELS, a, "wheels on the break", 0)
    s.icon(74, 3.1, "sun_wave", 2, b, "line 4: both arms up to the sun", move={8: 185, 11: 150})
    s.icon(75, 2.33, "river_sunrise", 3, b, "line 4, its last word: every ray out", move={8: 190, 11: 150})


def _knocking(s: Score) -> None:
    """Bars 76-84: one chopped syllable on every beat: a mouth of light opens on each. More mouths, then flashes, then the voice alone
    over a bare wall, and the dark while the drummer plays the fill."""
    s.lib(76, .7, "haze:rolling_swell", ("white", "red"), {7: 170, 11: 130})
    from .. import library
    red, white, gold = library.program_colors(("red", "white", "yellow"))
    knock = lambda per, a, b: [m.spec(m.RING, "arcs", color=(a, b)[i // 2 % 2], size=(20, 150)[i % 2], hflip=(0, 150)[i % 2], hmove=(0, 200)[i // 2 % 2], rotate=170) for i in range(2 * per)]
    s.specs(77, 0, "a mouth of light on every beat, one syllable each", G.fit(knock(4, white, red), 4), "knock")
    s.sing(78, 1, (1, 0, 1), BARE, "the syllable, three of them", 220, {11: 180})
    s.sing(78, 3, (0, 1, 0), BARE, "and back", 220, {11: 180})
    s.sing(79, 1, (1, 0, 1, 0), BARE, "four", 180, {11: 185})
    s.sing(79, 3, (0, 1, 0, 1), BARE, "and back", 180, {11: 185})
    s.specs(80, 1.4, "a mouth of light on every beat, gold now", G.fit(knock(4, gold, white), 4), "knock")
    s.sing(81, 2, (1, 2, 1, 2, 1, 2, 1), ("yellow", "white", "red"), "seven, wide open", 170, {11: 190})
    s.rise(82, 1, 5.6, ("white", "yellow", "red"), "flashes, faster and faster", (m.CROSS, m.STAR8, m.STAR12))
    s.icon(83, 3.1, "sun_wave", 1, ("white", "yellow", "red"), "line 24, the voice alone: a wave, and the sun waiting", move={11: 130})


def _peak(s: Score) -> None:
    """Bars 85-100: everything, and the only rainbow. Whoever was alone is carried by the crowd now."""
    s.hit(85, 2.9, HEADS, SIX, "THE PEAK: a cone on every kick, a star on every snare, every colour", 0, own=True)
    s.sun(85, 3, 4, SIX, {6: 175}, note=" in every colour, and line 25")
    s.icon(86, 2.05, "hurdle_dancer", 3, SIX, "line 25, its last word: off the ground, every colour", 335, {8: 215}, each=True)
    s.drums(87, .5, 2.9, WHEELS, SIX, "wheels on the break, every colour", 0, own=True)
    s.icon(87, 3.5, "crowd_lift", 0, SIX, "line 26: nobody is alone: the crowd has got them", 330, {8: 220, 11: 150}, each=True)
    s.icon(88, 2.12, "crowd_lift", 1, SIX, "line 26, its last word: passed along on open palms", 330, {8: 225, 11: 150}, each=True)
    s.drums(89, .5, 2.4, ARMS, SIX, "fans on the break, every colour", 1, own=True)
    s.icon(89, 3, "heart_door", 2, SIX, "line 27: out of the heart", 330, {8: 220, 11: 150}, each=True)
    s.joy(90, 2, 4)
    s.drums(91, .5, 2.5, HEADS, SIX, "cones and stars, every colour", 2, own=True)
    s.icon(91, 3.1, "river_sunrise", 3, SIX, "line 28: the sun, every ray its own colour", 335, {8: 215, 11: 150}, each=True)
    s.icon(92, 1.5, "hurdle_fall", 3, SIX, "line 28, its last word: every hurdle flat", 330, {8: 210, 11: 150}, each=True)
    s.drums(93, 0, 2.9, PETALS, SIX, "THE CHOIR COMES IN OVER IT: flowers and stars, every colour", 0, own=True, late=0)
    s.sun(93, 3, 5, SIX, {8: 215, 11: 150}, knot=True, note=" round the A-Knot")
    s.beam(94, 1.4, "burst", "white", "white", 0, 2, steps=8)
    s.icon(94, 3.5, "hand_chain", 1, SIX, "line 29: hand in hand", 330, {8: 225, 11: 150}, each=True)
    s.sing(95, 2.5, (2, 3, 1, 3, 2), SIX, "every mouth its own colour", 180, {8: 225, 11: 150})
    s.lib(96, 1, BUILTINS[(96, 1)], None)
    s.drums(98, .6, 2.4, WHEELS, SIX, "wheels on the break, every colour", 2, own=True)
    s.icon(98, 3.1, "sun_wave", 2, SIX, "line 30: both arms up to the sun", 330, {8: 220, 11: 150}, each=True)
    s.lib(99, 1.4, "logo:knot_rainbow", None, {8: 215})
    s.drums(99, 3.9, 4, HEADS, SIX, "the last of the break, every colour", 3, own=True)


def _morning(s: Score) -> None:
    """Bars 101-107: the drums stop dead. A plain gold morning: the hurdle is a bridge now, and somebody speaks to a few people."""
    s.sun(101, 0, 6, ("yellow", "white", "red"), {6: 140}, note=" in gold, as the drums stop")
    s.lib(102, .5, "haze:rolling_swell", ("yellow", "white"), {7: 150, 11: 110})
    s.icon(103, 0, "flat_bridge", 0, DAY, "the hurdle lies flat over a gap in the bank: a bridge", move={11: 110})
    s.icon(103, 3, "flat_bridge", 1, DAY, "she steps on to it", move={11: 115})
    s.icon(104, 2, "flat_bridge", 2, DAY, "AND SHE IS ACROSS", move={11: 120})
    s.joy(105, 1.4, 3)
    s.icon(106, 1.7, "river_sunrise", 3, DAY, "the last chord but one: broad daylight on the river", move={11: 120})
    s.icon(107, 0, "box_speaker", 0, DAY, "somebody speaks from an upturned box", move={11: 110})
    s.icon(107, 2.6, "box_speaker", 1, DAY, "and both arms go up", move={11: 120})


def _credits(s: Score) -> None:
    """The speaker goes on alone: the mark, the artist, the title, dark."""
    s.lib(108, 1, "logo:knot_badge", ("yellow", "white"), {8: 150})
    s.pic(109, .6, "credits: JOY ANONYMOUS", artist_card(), {11: 110}, text="JOY ANONYMOUS", look="credit")
    s.pic(110, 3.4, "credits: the title", title_card(), {11: 110}, text="JOY OVERCOME", look="credit")
    s.dark(bar(112, 3), "dark")


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures)
    s = Score(slots(lyrics)[0])
    for part in (_talking, _voices, _three_arms, _alone, _five_arms, _mist, _hurdles_fall, _chain, _nine_arms, _full, _knocking, _peak, _morning, _credits):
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
