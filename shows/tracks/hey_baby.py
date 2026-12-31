"""Hey Baby, Submorphics: a small jellyfish in a tank at night, calling until somebody swims over.

    .venv/bin/python -m shows.tracks.hey_baby                    the cue list
    .venv/bin/python -m shows.tracks.hey_baby --missed           looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.hey_baby --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/hey-baby.mp3, 241.47 s decoded; the row says 241.50)
  Tempo    174.00 BPM. Combs over the snare and over the hats give it to 0.02, in both halves of the song, and the snare is still within
           2 ms of the grid at bar 138. A bar is 1.379 s.
  Bar one  0.098 s. The first kick of the song starts at 44.24 s, which is bar 32; the bass comes back at 88.4 (bar 64) and 154.6 (bar 112).
  Drums    One two-step bar, read by folding the bars over each other: kick on beats 0 and 2.5, snare on 1 and 3, hats on the eighths
           between. That is `groove`: every list in a drop changes on those hits.
  Holes    The hats stop at beat 3 of bar 30 and there is no kick before 32. Drums out for bars 63, 95 and 143. Bars 48, 80 and 128 open
           with one empty beat and start again on the snare, so the lists there go dark for that beat (`breath`).
  Voice    One eight-bar phrase that comes back the same (bars 16-63, 80-95, 112-143; only a trace of it in 64-79). In each turn it calls on
           beat 1 of the first bar, holds a note from bar 2, FALLS in a long slide on bar 3 (the pitch track drops within a beat), chatters
           through 4 and 5, and holds its highest note from bar 6.
  Plucks   Bars 64-79, 96-111 and 144-159: a tune on dotted beats, 1, 2.5, 4, 5.5, 7 and then straight, 8, 9, 11, 12, 13, 14, 15, four bars
           long (every other turn opens .5, 2, 3.5, 5, 7). That is PLUCKS. The last three notes step down home in every four bars of the song.
  The end  The last chord is struck on beat 3 of bar 159 and has faded by 223 s. The file runs on, silent, to 241 s: the show ends with the music.
  No lyrics page exists, so nothing here says what is sung; only the shape of the voice is scored. The title stands on its held notes.

  bars     what is heard                         what is seen
  0-15     pads, one slow tune, no drums         a fish tank at night; its lamp comes on; weed; a jellyfish asleep, then awake; a coral bud
  16-31    the break without its kick, a voice   the jellyfish calls; the title a word at a time; a manta ray dives when the voice falls. RISER
  32-47    DROP, kick and bass                   aqua and white: the coral opens, on the snare; the manta, a turtle, leaping fish (built-in)
  48-63    the same, a breath first              violet: a moon jelly from above, a seahorse, a shoal, a puffer fish losing its temper
  64-79    DROP, the plucks instead of a voice   blue: down in the deep, a ring a pluck: submarine, angler fish, octopus (built-in), a chest;
                                                 and a second jellyfish, far off
  80-95    a breath, the voice is back           violet and coral red: the reef in flower, clownfish, a clam and its pearl; the two see each other
  96-111   no drums: pads and plucks             HAZE ONLY: the lamp is off; one beam a pluck, then rings, then fans. RISER
  112-127  DROP, the whole tune                  PEAK, THE ONLY RAINBOW: the two jellyfish meet and the whole reef lights up
  128-143  a breath, the last drums              aqua and coral red: they dance; the heart is out of its bubble
  144-160  plucks and pads                       the credit, a whale (built-in), the title written out, the tank again, both asleep; dark

THE LEAD is the small jellyfish, aqua. The other one is violet (and coral red once the reef has warmed up).
THE MOTIF is the coral, which opens a little more each time it is seen: a bud, a fan, a reef, a reef in every colour. In the lists it opens on
the snare: `reef_opens`. Three more things keep to one sound each: the manta to the falling voice, rings to the plucks, the title to the held notes.
COLOUR: aqua, violet and white, blue in the deep, coral red as the reef warms. Three at most, but for PEAK to CALM.
TYPE: Script for one short word, else Futural with its letters bobbing on a swell. Its frames only ever bend. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m

TITLE = "Hey Baby"
ARTIST = "Submorphics"
AUDIO = "music/hey-baby.mp3"
DURATION = 241.474

BPM = 174.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.098
END = 161.9                                   # in bars: the last chord has rung out
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.85                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "the tank"), (16, "the call"), (32, "drop 1: aqua"), (48, "drop 1: violet"), (64, "drop 2: the deep"), (80, "the reef warms"),
            (96, "haze: lamp off"), (112, "drop 3: RAINBOW"), (128, "the dance"), (144, "asleep"))
DROPS = (32, 64, 112)
BREATHS = (48, 80, 128)                       # bars whose first beat is empty: the lists start on the snare
PEAK, CALM = 112, 128                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("hey-baby")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {45: ("prog:animation_a:21", 7), 73: ("prog:animation_a:36", 7), 152: ("prog:animation_a:32", 7)}      # bar: (which, how many beats)
WORD, MAKER = "HEY BABY", "SUBMORPHICS"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
AQUA, VIOLET, DEEP, CORAL, NIGHT, DANCE = (("cyan", "white", "purple"), ("purple", "white", "cyan"), ("blue", "white", "cyan"),
                                           ("red", "white", "purple"), ("cyan", "white", "blue"), ("cyan", "white", "red"))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar  43.2  drop 1: aqua' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _ring(x: float, y: float, r: float, n: int = 8) -> list:
    return _arc(x, y, r, r, 90, 450, n)


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _both(stroke: list) -> list:
    """A half outline and its mirror image, as one stroke."""
    return [[-x, y] for x, y in stroke] + [list(p) for p in reversed(stroke)]


def _wavy(x: float, y: float, length: float, amp: float, n: int, phase: int = 0, lean: float = 0) -> list:
    """A line hanging from (x, y) in a zigzag swell, drifting sideways by `lean`."""
    return [[x + lean * i / n + (0 if i == 0 else amp * (1 if (i + phase) % 2 else -1)), y - length * i / n] for i in range(n + 1)]


def _jelly(k: int = 0) -> list:
    """The small jellyfish: 0 drifting, its bell wide, 1 a kick, bell squeezed, arms streaming, 2 calling, 3 asleep."""
    k %= 4
    rx, ry, y = ((76, 62, 14), (54, 82, 10), (76, 66, 14), (72, 52, -4))[k]
    bell = _arc(0, y, rx, ry, 180, 0, 9) + [[rx * a, y + b] for a, b in ((0.66, -14), (0.33, -2), (0, -14), (-0.33, -2), (-0.66, -14), (-1, 0))]
    arms = {0: [_wavy(x, y - 12, 86 - abs(x) * 0.5, 7, 4, i) for i, x in enumerate((-46, -16, 16, 46))],
            1: [_wavy(x, y - 12, 104 - abs(x) * 0.4, 3, 3, i, -x * 0.5) for i, x in enumerate((-32, -11, 11, 32))],
            2: [_wavy(x, y - 12, 80, 9, 4, i, x * 0.4) for i, x in enumerate((-46, -16, 16, 46))],
            3: [_wavy(x, y - 12, 62, 5, 3, i) for i, x in enumerate((-46, -16, 16, 46))]}[k]
    out = [(0, bell)] + [(2, a) for a in arms]
    if k == 3:
        return out + [(1, _arc(s * 24, y + 22, 9, 8, 180, 360, 3)) for s in (-1, 1)] + [(1, [[x, b + r], [x + r, b + r], [x, b], [x + r, b]]) for x, b, r in ((50, 52, 15), (72, 76, 20))]
    if k == 2:
        return out + [(1, [[s * 26, y + 24], [s * 26, y + 38]]) for s in (-1, 1)] + [(1, _arc(0, y + 14, 9, 11, 90, 450, 5))] + \
            [(1, _arc(0, 40, r, r, a, a + 32, 2)) for r in (94, 110) for a in (-8, 156)]
    return out + [(1, _arc(s * 24, y + 24, 5, 7, 90, 450, 4)) for s in (-1, 1)] + [(1, _arc(0, y + 14, 13, 9, 200, 340, 3))]


def _moonjelly(k: int = 0) -> list:
    """A moon jelly from straight above: four horseshoes in a disc, its fringe short, then long."""
    turn, reach = ((0, 90), (45, 104))[k % 2]
    out = [(0, _arc(0, 0, 76, 76, 0, 360, 16))]
    out += [(1, [[36 * math.cos(math.radians(d)) + 20 * math.cos(math.radians(d + a)), 36 * math.sin(math.radians(d)) + 20 * math.sin(math.radians(d + a))] for a in (-140, -80, -20, 20, 80, 140)]) for d in range(turn, 360 + turn, 90)]
    return out + [(2, _ray(0, 0, 45 * i + 22, 78, reach)) for i in range(8)]


def _small(x: float, y: float, s: float, turn: float, role: int, wink: int = 0) -> list:
    """A jellyfish small enough to have company."""
    bell = _arc(0, 0, 76, 74, 180, 0, 6) + [[38, -14], [0, 0], [-38, -14], [-76, 0]]
    parts = [(role, bell)] + [(role, _wavy(a, -14, 84, 9, 3, i + wink)) for i, a in enumerate((-44, 0, 44))] + [(1, [[e * 24, 20], [e * 24, 40]]) for e in (-1, 1)]
    return _all(parts, scale=s, turn=turn, dx=x, dy=y)


def _heart(x: float, y: float, s: float) -> list:
    return [[x + s * a, y + s * b] for a, b in ((0, -88), (-86, 8), (-74, 66), (-30, 72), (0, 38), (30, 72), (74, 66), (86, 8), (0, -88))]


def _pair(k: int = 0) -> list:
    """Two jellyfish: 0 at opposite ends of the water, 1 side by side under a heart, 2 dancing, leaning apart, 3 leaning in."""
    k %= 4
    if k == 0:
        return _small(-56, -38, 0.52, -14, 0) + _small(66, 56, 0.3, 16, 2) + [(1, [[x, y], [x + 9, y + 10]]) for x, y in ((-12, 0), (8, 22), (28, 44))]
    x, y, t = ((46, 0, -10), (54, 6, 24), (42, -4, -26))[k - 1]
    return _small(-x, y, 0.56, -t, 0, k) + _small(x, y, 0.56, t, 2, k + 1) + ([(1, _heart(0, 78, 0.24))] if k != 2 else [(1, _heart(0, -8, 0.2))])


def _manta(k: int = 0) -> list:
    """A manta ray: 0 wings up, 1 wings down, 2 head down in a dive, 3 face on, gliding straight over."""
    k %= 4
    if k == 3:
        half = [[-100, 44], [-72, 14], [-44, 2], [-24, 16], [-16, 34]]
        under = [[-100, 44], [-66, -8], [-34, -26], [-12, -30]]
        return [(0, _both(half)), (0, _both(under)), (1, _arc(0, 2, 20, 12, 190, 350, 4)), *[(1, _ring(s * 26, 4, 5, 4)) for s in (-1, 1)], *[(0, [[s * 16, 34], [s * 22, 52], [s * 12, 50], [s * 8, 32]]) for s in (-1, 1)],
                (2, [[0, -30], [6, -58], [-5, -92]]), *[(2, _arc(0, 60, r, r * 0.4, 150, 30, 3)) for r in (64, 92)]]
    tip = (26, -34, 6)[k]
    half = [[0, 50], [-8, 52], [-12, 72], [-20, 70], [-18, 48], [-46, 34], [-100, tip], [-62, -14 + tip * 0.3], [-32, -28], [-10, -44], [0, -48]]
    out = [(0, [[-x, y] for x, y in half] + half[-2::-1]), (0, [[0, -48], [5, -72], [-4, -104]]), *[(1, [[s * 10, 30 - 9 * i], [s * 24, 26 - 9 * i]]) for s in (-1, 1) for i in range(3)], *[(1, [[s * 22, 46], [s * 28, 40]]) for s in (-1, 1)],
           *[(2, [[s * 40, 16 + tip * 0.3], [s * 74, 2 + tip * 0.8]]) for s in (-1, 1)]]
    return _all(out, turn=148, scale=0.92, dy=-8) + [(2, [[x, y], [x + 16, y + 24]]) for x, y in ((-46, 72), (-14, 84), (74, 34))] if k == 2 else out


def _twigs(x: float, y: float, deg: float, length: float, spread: float, depth: int) -> list:
    """A branch that forks in two `depth` times; every other fork runs on in the same stroke."""
    end = [x + length * math.cos(math.radians(deg)), y + length * math.sin(math.radians(deg))]
    if not depth:
        return [[[x, y], end]]
    left, right = (_twigs(*end, deg + s * spread, length * 0.74, spread * 0.92, depth - 1) for s in (1, -1))
    return [[[x, y], *left[0]], *left[1:], *right]


def _coral(k: int = 0) -> list:
    """The coral: 0 a bud, 1 half open, 2 a fan, wide open, polyps out, 3 a whole reef in flower."""
    k %= 4
    rock = (2, [[-60, -96], [-44, -80], [-14, -72], [22, -74], [48, -84], [62, -96]])
    if k == 3:
        left = [(0, s) for s in _twigs(-50, -78, 98, 46, 30, 2)]
        right = [(2, s) for s in _twigs(54, -78, 82, 38, 32, 2)]
        middle = [(1, _wavy(x, 26, 96, 5, 3, i)) for i, x in enumerate((-10, 6, 22))]
        return left + right + middle + [(1, _ring(x, y, 9, 5)) for x, y in ((-78, 62), (-22, 70), (30, 52), (84, 48))] + [(2, [[-100, -86], [-60, -78], [60, -78], [100, -86]])]
    if k == 0:
        return [rock, (0, [[-8, -73], [-12, -30], [-22, -6], [-14, 14], [0, 20], [14, 14], [22, -6], [12, -30], [8, -73]]), (1, [[-8, 14], [0, -10], [8, 14]]), (1, [[0, 30], [0, 44]]), *[(1, [[s * 18, 24], [s * 28, 36]]) for s in (-1, 1)]]
    tree = [(0, s) for s in _twigs(0, -73, 90, (46, 58)[k - 1], (30, 33)[k - 1], k + 1)]
    tips = [p[1][-1] for p in tree]
    return [rock, *tree] + [(1, _ray(x, y, math.degrees(math.atan2(y + 40, x)) + a, 5, 20)) for x, y in (tips if k == 1 else tips[::2]) for a in (-28, 28)]


def _bubbles(k: int = 0) -> list:
    """A column of bubbles on its way up, a third of the way further each time."""
    k %= 3
    out = []
    for i, (x, r) in enumerate(((-26, 13), (22, 20), (-14, 28), (30, 15), (-44, 18))):
        y = -86 + (i * 40 + 14 * k * (1 + i % 2)) % 172
        out += [(i % 2 * 2, _ring(x + 8 * (k - 1) * (-1) ** i, y, r, 8)), (1, _arc(x + 8 * (k - 1) * (-1) ** i, y, r * 0.6, r * 0.6, 110, 170, 2))]
    return out


def _seahorse(k: int = 0) -> list:
    """A seahorse, upright, then rocking forward with a bubble at its snout."""
    back = [[-62, 50], [-36, 60], [-24, 76], [-10, 94], [0, 78], [20, 70], [26, 48], [16, 28], [28, 4], [30, -22], [18, -46], [8, -64], [14, -82], [30, -82], [34, -68], [24, -62]]
    front = [[-62, 50], [-60, 42], [-32, 42], [-12, 28], [-22, 4], [-18, -22], [-6, -46], [-10, -68], [2, -94], [28, -100], [48, -84], [44, -58]]
    out = [(0, back), (0, front), (1, _ring(-18, 56, 6, 5)), *[(2, [[-20 + a, y], [26 - a * 0.4, y + 4]]) for a, y in ((0, 6), (2, -10), (6, -26), (12, -42))], (1, [[29, 12], [52, 20], [48, 2], [54, -10], [30, -14]])]
    return _all(out, turn=16, dx=4) + [(2, _ring(-88, 52, 9, 6)), (2, _ring(-96, 82, 6, 5))] if k % 2 else out


def _turtle(k: int = 0) -> list:
    """A turtle from above, front flippers forward, then swept back."""
    sweep = (1, -1)[k % 2]
    shell = [[62 * math.cos(math.radians(a)) * (1 if a % 180 else 0.9), 52 * math.sin(math.radians(a))] for a in range(0, 361, 36)]
    plates = [[28 * math.cos(math.radians(a)), 24 * math.sin(math.radians(a))] for a in range(0, 361, 60)]
    out = [(0, shell), (1, plates), *[(1, [[28 * math.cos(math.radians(a)), 24 * math.sin(math.radians(a))], [58 * math.cos(math.radians(a)), 49 * math.sin(math.radians(a))]]) for a in range(0, 360, 60)],
           (2, [[58, 14], [76, 18], [96, 8], [96, -8], [76, -18], [58, -14]])]
    for s in (-1, 1):
        out += [(2, [[40, s * 40], [40 + 30 * sweep, s * 74], [26 + 52 * sweep, s * 98], [8 + 18 * sweep, s * 78], [18, s * 48]]), (2, [[-46, s * 34], [-74 - 8 * sweep, s * 54], [-58, s * 24]])]
    return _all(out, turn=62, scale=0.94)


def _puffer(k: int = 0) -> list:
    """A puffer fish, minding its business; then puffed up, every spine out."""
    if k % 2:
        spines = [[(92 if i % 2 == 0 else 66) * math.cos(math.radians(12 * i)), (92 if i % 2 == 0 else 66) * math.sin(math.radians(12 * i))] for i in range(31)]
        return [(0, spines), *[(1, _ring(s * 26, 20, 14, 6)) for s in (-1, 1)], *[(2, [[s * 26 - 4, 20], [s * 26 + 4, 20]]) for s in (-1, 1)], (2, _ring(0, -20, 10, 6)), *[(1, [[s * 42, 42], [s * 16, 36]]) for s in (-1, 1)]]
    body = [[-58, 0], [-40, 26], [-6, 36], [28, 22], [48, 6], [78, 30], [70, 0], [78, -30], [48, -6], [28, -22], [-6, -32], [-40, -22], [-58, 0]]
    return [(0, body), (1, _ring(-30, 8, 8, 6)), (2, [[-2, 0], [18, 8], [16, -10], [-2, 0]]), (2, [[-10, 36], [6, 52], [20, 28]]), (1, [[-58, 0], [-46, -6]]), *[(2, [[x, y], [x + 8, y - 5]]) for x, y in ((-22, -12), (-4, -18), (14, -18))], (1, _ring(-80, 16, 6, 5)), (1, _ring(-88, 40, 9, 6))]


def _clam(k: int = 0) -> list:
    """A giant clam: 0 only just open, 1 wide open, the pearl shining."""
    low = [[-86, -26], [-70, -62], [-30, -84], [30, -84], [70, -62], [86, -26], [58, -40], [30, -26], [0, -40], [-30, -26], [-58, -40], [-86, -26]]
    out = [(0, low), *[(2, [[x * 0.4, -80], [x, -36]]) for x in (-58, 0, 58)]]
    if not k % 2:
        lid = [[-86, -14], [-74, 24], [-34, 48], [34, 48], [74, 24], [86, -14], [58, -26], [30, -12], [0, -26], [-30, -12], [-58, -26], [-86, -14]]
        return out + [(0, lid), *[(2, [[x * 0.4, 44], [x, -20]]) for x in (-58, 0, 58)]]
    lid = [[-60, -10], [-88, 40], [-56, 76], [-28, 72], [0, 92], [28, 72], [56, 76], [88, 40], [60, -10]]
    return out + [(0, lid), *[(2, [[x * 0.3, 12], [x, 66]]) for x in (-56, 56)], (1, _ring(0, -10, 17, 9)), *[(1, _ray(0, -10, d, 25, 44)) for d in (30, 65, 90, 115, 150)]]


def _clownfish(k: int = 0) -> list:
    """A clownfish in its anemone: looking out on one side, then on the other."""
    s = (1, -1)[k % 2]
    fish = [(0, [[-46, 0], [-26, 22], [6, 26], [30, 8], [52, 24], [48, 0], [52, -24], [30, -8], [6, -22], [-26, -18], [-46, 0]]), (1, [[-18, 24], [-10, 0], [-18, -20]]), (1, [[12, 24], [18, 0], [12, -20]]), (1, _ring(-30, 7, 5, 4))]
    weed = [(2, [[x, -84], [x * 1.1 + 8 * s, -52], [x * 1.3 - 6 * s, -24], [x * 1.42 + 10 * s, -2 - abs(x) * 0.3]]) for x in (-62, -38, -14, 14, 38, 62)]
    return [(r, [[p[0] * s, p[1]] for p in st]) for r, st in _all(fish, dx=-10, dy=44, turn=-8)] + weed + [(0, [[-84, -72], [-62, -90], [62, -90], [84, -72]])]


def _submarine(k: int = 0) -> list:
    """A small submarine, its screw turning over, bubbles behind it on the second step."""
    k %= 2
    out = [(0, _arc(-6, -12, 78, 36, 0, 360, 14)), (0, [[-30, 22], [-24, 48], [16, 48], [22, 22]]), (0, [[-2, 48], [-2, 78], [-22, 78]]), *[(1, _ring(x, -10, 11, 7)) for x in (-42, -8, 26)],
           (2, [[72, -12], [84, -12]]), (2, [[84, 16 - 16 * k], [92, 0 - 6 * k], [84, -12], [76, -24 + 6 * k], [84, -40 + 16 * k]]), (2, [[48, 14], [66, 36], [68, 4]])]
    return out + ([(1, _ring(x, y, r, 5)) for x, y, r in ((98, 22, 5), (96, 48, 8))] if k else [(1, [[-86, 2], [-104, 10]]), (1, [[-88, -16], [-106, -18]])])


def _angler(k: int = 0) -> list:
    """An angler fish: 0 in the dark, mouth open, 1 its lamp lights and it smiles."""
    k %= 2
    out = [(0, [[-60, 22], [-34, 50], [8, 56], [44, 34], [60, 10], [92, 36], [84, 2], [94, -30], [60, -10], [40, -44], [-2, -62], [-44, -52]]), (0, [[-14, 54], [-22, 84], [-52, 96], [-78, 78]]), (2, [[12, -6], [38, 8], [36, -22], [12, -6]]), (1, _ring(-24, 26, 11, 7))]
    if k:
        return out + [(0, [[-60, 22], [-66, -8], [-44, -52]]), (1, [[-64, -4], [-44, -20], [-14, -22]]), (1, _ring(-80, 66, 11, 7)), *[(1, _ray(-80, 66, d, 18, 32)) for d in (30, 100, 160, 220, 290)]]
    return out + [(1, [[-60, 22], [-52, 2], [-44, 14], [-36, -4], [-26, 6], [-18, -10], [-26, -24], [-34, -14], [-40, -34], [-46, -24], [-44, -52]]), (1, _ring(-80, 66, 11, 6))]


def _shoal(k: int = 0) -> list:
    """Seven small fish in an arrowhead; then they turn, all together."""
    one = [[-22, 0], [-6, 11], [10, 0], [22, 10], [22, -10], [10, 0], [-6, -11], [-22, 0]]
    s = (1, -1)[k % 2]
    return [(i % 3, [[s * (x + p[0]), y + p[1] + (12 * s if i % 2 else 0)] for p in one]) for i, (x, y) in enumerate(((-72, 0), (-26, 38), (-26, -38), (18, 72), (22, 0), (18, -72), (68, 34)))]


def _weed(k: int = 0) -> list:
    """Four ribbons of weed leaning with the current, then against it."""
    s = (1, -1)[k % 2]
    out = []
    for i, (x, h) in enumerate(((-64, 146), (-24, 188), (20, 128), (60, 170))):
        at = lambda f, w: [x + s * (30 * f * f + 13 * math.sin(math.pi * (2.2 * f + i / 2))) + w, -92 + h * f]
        out.append((i % 2 * 2, [at(f, -8 - 5 * math.sin(math.pi * f)) for f in (0, 0.22, 0.44, 0.66, 0.85)] + [at(1, 0)] + [at(f, 8 + 5 * math.sin(math.pi * f)) for f in (0.85, 0.66, 0.44, 0.22, 0)]))
    return out + [(1, [[-100, -92], [-50, -96], [50, -96], [100, -92]]), (1, _ring(-92 * s, 40, 7, 6)), (1, _ring(-84 * s, 70, 10, 7))]


def _tank(k: int = 0) -> list:
    """The fish tank: 0 in the dark, 1 its lamp on, 2 lamp off again, two jellyfish asleep in it."""
    k %= 3
    out = [(0, [[-94, 58], [-94, -70], [94, -70], [94, 58]]), (0, [[-104, -70], [104, -70], [104, -84], [-104, -84], [-104, -70]]), (2, [[-94, 38], [-64, 44], [-32, 36], [0, 44], [32, 36], [64, 44], [94, 38]])]
    if k == 2:
        return out + [(2 - 2 * i, _arc(x, -8, 22, 20, 180, 0, 5) + [[x - 22, -8]]) for i, x in enumerate((-28, 28))] + [(1, [[x + a, -8], [x + a * 0.7, -34]]) for x in (-28, 28) for a in (-12, 0, 12)] + [(1, [[x + a - 4, 0], [x + a + 4, 0]]) for x in (-28, 28) for a in (-8, 8)]
    plants = [(2, [[-66, -70], [-72, -44], [-62, -24], [-70, -4]]), (2, [[-52, -70], [-46, -50], [-54, -34]]), (2, [[58, -70], [66, -46], [56, -20]])]
    if not k:
        return out + plants + [(1, [[-16, -70], [-10, -56], [10, -56], [18, -70]])]
    lamp = [(1, [[-46, 84], [46, 84], [54, 68], [-54, 68], [-46, 84]])] + [(1, [[x * 0.5, 62], [x, -40 + abs(x) * 0.5]]) for x in (-72, -36, 0, 36, 72)]
    return out + plants + lamp


def _helmet(k: int = 0) -> list:
    """A brass diving helmet lying on the sea bed; a fish looks out of it on the second step."""
    out = [(0, _arc(0, 12, 66, 70, -50, 230, 12)), (0, [[-50, -42], [-70, -70], [70, -70], [50, -42]]), (0, _ring(0, 14, 36, 12)), (2, _arc(-60, 18, 14, 18, 100, 260, 4)), (2, _arc(60, 18, 14, 18, 80, -80, 4)), *[(2, [[x - 3, -58], [x + 3, -58]]) for x in (-44, -15, 15, 44)]]
    if k % 2:
        return out + [(1, [[-22, 12], [-6, 24], [12, 12], [26, 24], [26, 2], [12, 12], [-6, 2], [-22, 12]]), (2, _ring(-34, 92, 8, 6)), (2, _ring(-52, 74, 5, 5))]
    return out + [*[(1, [[-w, y], [w, y]]) for w, y in ((28, 32), (34, 14), (28, -4))]]


def _chest(k: int = 0) -> list:
    """A sunken chest: 0 shut, 1 the lid up, pearls and bubbles coming out."""
    box = [(0, [[-76, -8], [-70, -78], [70, -78], [76, -8], [-76, -8]]), *[(2, [[s * 46, -8], [s * 42, -78]]) for s in (-1, 1)]]
    if not k % 2:
        return box + [(0, [[-76, -8], [-72, 24], [-46, 44], [46, 44], [72, 24], [76, -8]]), *[(2, [[s * 46, -8], [s * 42, 43]]) for s in (-1, 1)], (1, [[-12, 4], [12, 4], [12, -24], [-12, -24], [-12, 4]]), (1, [[0, -6], [0, -16]])]
    return box + [(0, [[-76, -8], [-88, 40], [-66, 72], [30, 88], [62, 58], [76, -8]]), *[(1, _ring(x, y, r, 6)) for x, y, r in ((-44, 8, 11), (-14, 14, 13), (18, 10, 11), (46, 8, 9))], *[(1, _ring(x, y, r, 5)) for x, y, r in ((-12, 48, 6), (12, 62, 8))]]


def _bubbleheart(k: int = 0) -> list:
    """A heart carried up in one big bubble; then the bubble bursts and the heart is out, bigger, small bubbles all round it."""
    if k % 2:
        return [(2, _heart(0, 0, 0.86)), (1, _arc(-34, 26, 22, 22, 95, 185, 3))] + [(0, _arc(0, 0, 98, 98, d, d + 22, 2)) for d in range(20, 380, 60)] + [(1, _ring(x, y, r, 6)) for x, y, r in ((-80, -62, 9), (82, -56, 11), (0, 92, 8))]
    return [(0, _ring(0, 0, 90, 18)), (2, _heart(0, 0, 0.52)), (1, _arc(0, 0, 74, 74, 120, 160, 3)), (1, _ring(-84, -84, 9, 6)), (1, _ring(80, -90, 12, 7))]


MINE = {"calling_jelly": (_jelly, 4, {11: 150}, "a small jellyfish: drifting, kicking, calling, asleep", 2, {"animal", "story"}),
        "moon_jelly": (_moonjelly, 2, {6: 150}, "a moon jelly from above, its fringe opening", 2, {"animal", "calm"}),
        "meeting_jellies": (_pair, 4, {11: 130}, "two jellyfish: far apart, side by side, dancing", 3, {"love", "animal"}),
        "manta_glide": (_manta, 4, {8: 150}, "a manta ray: wings up, wings down, diving, face on", 3, {"animal"}),
        "opening_coral": (_coral, 4, {11: 130}, "coral: a bud, half open, a fan, a reef in flower", 3, {"nature"}),
        "bubble_column": (_bubbles, 3, {11: 140}, "a column of bubbles going up", 2, {"calm"}),
        "rocking_seahorse": (_seahorse, 2, {11: 130}, "a seahorse, upright and then rocking forward", 2, {"animal"}),
        "paddling_turtle": (_turtle, 2, {11: 140}, "a turtle from above, paddling", 2, {"animal"}),
        "cross_puffer": (_puffer, 2, {11: 150}, "a puffer fish, calm and then puffed up", 3, {"animal", "playful"}),
        "pearl_clam": (_clam, 2, {11: 120}, "a giant clam opening on its pearl", 3, {"nature", "story"}),
        "anemone_fish": (_clownfish, 2, {11: 150}, "a clownfish looking out of its anemone, one side and the other", 2, {"animal", "playful"}),
        "pocket_submarine": (_submarine, 2, {11: 120}, "a small submarine, its screw turning", 3, {"travel", "playful"}),
        "angler_lamp": (_angler, 2, {11: 130}, "an angler fish whose lamp lights", 3, {"animal", "dark"}),
        "turning_shoal": (_shoal, 2, {11: 160}, "seven small fish that turn all together", 3, {"animal"}),
        "leaning_weed": (_weed, 2, {11: 160}, "water weed leaning with the current and against it", 1, {"nature", "calm"}),
        "night_tank": (_tank, 3, {11: 90}, "a fish tank: dark, its lamp on, two jellyfish asleep in it", 1, {"story", "calm"}),
        "brass_helmet": (_helmet, 2, {8: 150}, "a diving helmet, and a fish that lives in it", 2, {"story"}),
        "sunken_chest": (_chest, 2, {11: 130}, "a sunken chest, shut and then open", 3, {"story", "playful"}),
        "bubble_heart": (_bubbleheart, 2, {11: 150}, "a heart in a bubble, then the bubble gone and the heart bigger", 3, {"love"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Script for a short word, bobbing Futural for the rest; and the eight ways the title is printed ----------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def bobbing(text: str, colors: tuple, height: float, width: float, budget: int, y: float = 0, swell: float = 26, font: str = "Futural") -> list[list[int]]:
    """A word `width` either side of the middle, every letter in the next colour, floating a little above or below the last on one long swell."""
    glyphs = m.glyph_strokes(text, font, height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            at = ((sum(p[0] for s in g for p in s) / sum(len(s) for s in g)) - mid) * k / width
            lift = swell * math.sin(math.pi * 1.6 * at)
            out += art.to_points([[[(p[0] - mid) * k, p[1] + y + lift] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 8
    if k == 0:          # one word a time, first the one ...
        return bobbing("Hey", ("cyan",), 250, 250, room - 14, 0, 0, "Script") + _lines([_ring(270, 200, 30, 6), _ring(310, 280, 18, 5)], "white"), {11: 115}, "its first word, in script, two bubbles after it"
    if k == 1:          # ... then the other
        return bobbing("Baby", ("purple",), 230, 300, room, 0, 0, "Script"), {11: 115}, "its second word, in script"
    if k == 2:          # between two swells
        seas = [[[-330 + 66 * i, y + (24 if (i + j) % 2 else -10)] for i in range(11)] for j, y in enumerate((226, -226))]
        return bobbing(WORD, ("white",), 170, 316, room - 24) + _lines(seas, "cyan"), {11: 140}, "between two swells"
    if k == 3:          # each word in a bubble of its own
        words = [art.shift(bobbing(w, ("white",), 104, 104 if w == "HEY" else 122, (room - 34) // 2, 0, 0), dx=dx, dy=dy) for w, dx, dy in (("HEY", -166, 70), ("BABY", 164, -60))]
        rings = [_arc(-166, 70, 158, 158, 40, 400, 14), _arc(164, -60, 170, 170, 40, 400, 14)]
        return words[0] + words[1] + _lines(rings[:1], "purple") + _lines(rings[1:], "cyan"), {11: 125}, "a bubble for each word"
    if k == 4:          # growing between two corals
        reef = [[[s * (p[0] * 1.3 + 262), p[1] * 1.9 - 72] for p in st] for s in (-1, 1) for st in _twigs(0, -100, 96, 66, 26, 1)]
        return bobbing(WORD, ("white",), 150, 246, room - 16, 90) + _lines(reef, "red") + _lines([[[-330, -262], [330, -262]]], "purple"), {11: 120}, "between two corals"
    if k == 5:          # the peak: every colour, light shafts over and under
        shafts = [_ray(0, 0, s * d, 220, 334) for s in (1, -1) for d in (50, 76, 104, 130)]
        return bobbing(WORD, SIX, 200, 328, room - 24, 0, 40) + _lines(shafts[:4], "yellow") + _lines(shafts[4:], "purple"), {11: 130}, "in every colour, between shafts of light"
    if k == 6:          # hanging under the two of them
        two = [(color, stroke) for x, color in ((-96, "cyan"), (96, "red")) for stroke in (_arc(x, 130, 72, 74, 180, 0, 6) + [[x - 72, 130]], *[[[x + a, 130], [x + a * 1.2, 50]] for a in (-36, 0, 36)])]
        return bobbing(WORD, ("white",), 150, 322, room - 48, -150, 18) + [p for color, stroke in two for p in _lines([stroke], color)] + _lines([_heart(0, 268, 0.5)], "white"), {11: 125}, "under the two of them"
    return bobbing("Hey Baby", ("cyan",), 200, 330, room, 0, 0, "Script"), {11: 105}, "written out in script"


# --- the lists: the projector plays the drum part, and the plucks, itself -----------------------------------------------------------------

KICKS, SNARES = (0, 2.5), (1, 3)                                                    # beats of the bar; hats on the other eighths
PLUCKS = ((1, 2.5, 4, 5.5, 7, 8, 9, 11, 12, 13, 14, 15), (.5, 2, 3.5, 5, 7, 8, 9, 11, 12, 13, 14, 15))      # beats of the four bars, two turns


def struck(marks: list[float], specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*marks, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, hat, beat: float, beats: float, drums: bool = True, breath: bool = False) -> list[Scene]:
    """The drum part from `beat` of a bar on, an eighth a step: `kick(i)`, `snare(i)`, `hat(i)`. drums=False: no kick yet.
    breath: the last beat is dark (the one before bars 48, 80 and 128 start again)."""
    marks = [e / 2 for e in range(round(2 * beats))]
    specs = []
    for i, e in enumerate(marks):
        at = (beat + e) % 4
        specs.append(m.OFF if breath and e >= beats - 1 else snare(i) if at in SNARES else kick(i) if drums and at in KICKS else hat(i))
    return struck(marks, specs, beats)


def reef_opens(a, b, k):
    """Coral opening: a bud on the kick, wide open on the snare, closing through the hats."""
    return (lambda i: m.spec((m.BLOOM, m.PETALS)[k % 2], "arcs", color=a, size=150, rotate=232), lambda i: m.spec((m.FLOWER, m.BLOOM, m.PETALS)[(i // 2 + k) % 3], "arcs", color=b, rotate=244, zoom=190),
            lambda i: m.spec((m.PETALS, m.FLOWER)[(i + k) % 2], "arcs", color=a, size=(30, 80)[i % 2], rotate=(238, 160)[i % 2]))


def bubbles_up(a, b, k):
    """Bubbles: rings swelling on their way up, one bursting on the snare."""
    return (lambda i: m.spec(m.RING, "arcs", color=a, size=170, vmove=236, hmove=222), lambda i: m.spec((m.STAR12, m.SUN)[k % 2], ("lines", "arcs")[k % 2], color=b, rotate=246, zoom=205),
            lambda i: m.spec((m.RING, m.DASH_RING, m.WAVY_RING)[(i + k) % 3], "arcs", color=a, size=(110, 20, 60)[i % 3], vmove=242, rotate=228))


def manta_wings(a, b, k):
    """Wings: one wide stroke down on the kick, up on the snare."""
    return (lambda i: m.spec(m.VEE, color=a, rotate=0, hflip=210, vmove=232), lambda i: m.spec((m.VEE, m.WEDGES)[k % 2], color=b, rotate=64, vflip=205, zoom=200),
            lambda i: m.spec((m.HOURGLASS, m.X, m.VEE)[(i + k) % 3], color=a, rotate=(32, 64, 40, 24)[i % 4], hmove=(238, 0)[i % 2], vflip=(0, 215)[i % 2]))


def tentacles(a, b, k):
    """Long arms trailing: a curtain rippling sideways, gathered in on the snare."""
    return (lambda i: m.spec(m.BARS, color=a, hmove=240, wave=170), lambda i: m.spec(m.SIDES, color=b, hmove=247, rotate=(64, 32)[k % 2], zoom=200),
            lambda i: m.spec(*((m.BARS, "lines"), (m.SINE, "arcs"))[(i + k) % 2], color=a, hmove=244, wave=(150, 190)[i % 2], size=(0, 60)[i % 2], rotate=(64, 32)[(i + k) % 2]))


def undertow(a, b, k):
    """The current: swells rolling under and over each other."""
    return (lambda i: m.spec(m.SINE, "arcs", color=a, vmove=246, rotate=64), lambda i: m.spec(m.RAILS, color=b, vmove=248, rotate=(64, 32)[k % 2]),
            lambda i: m.spec((m.ARCHES, m.SINE, m.ARCH)[(i + k) % 3], "arcs", color=a, hmove=(244, 0)[i % 2], vmove=(0, 240)[i % 2], wave=(0, 180)[i % 2]))


def quick_fish(a, b, k):
    """Quick fish: darts and zigzags one way, and all of them turn on the snare."""
    return (lambda i: m.spec(m.ZIGZAG, color=a, hmove=250, rotate=64), lambda i: m.spec(m.SHARDS, color=b, rotate=248, zoom=190),
            lambda i: m.spec((m.DASH, m.STAIRS, m.DIAG)[(i + k) % 3], color=a, hmove=(250, 246)[i % 2], rotate=(64, 0, 44, 20)[i % 4]))


def whirlpool(a, b, k):
    """A whirlpool, tightening, thrown open on the snare."""
    return (lambda i: m.spec(m.SPIRAL, "arcs", color=a, rotate=250, zoom=190), lambda i: m.spec((m.SAW_RING, m.SUN)[k % 2], "arcs", color=b, rotate=246, zoom=205),
            lambda i: m.spec((m.SWIRL, m.IRIS, m.SPIRAL)[(i + k) % 3], "arcs", color=a, rotate=(250, 172)[i % 2], size=(0, 70)[i % 2], hmove=(0, 228)[i % 2]))


def light_shafts(a, b, k):
    """Light through the surface: fans swinging from above."""
    return (lambda i: m.spec(m.FAN5, color=a, rotate=(0, 12)[k % 2], hmove=236, zoom=190), lambda i: m.spec((m.STAR8, m.STAR12)[k % 2], color=b, rotate=246),
            lambda i: m.spec((m.Y3, m.FAN5, m.WEDGES)[(i + k) % 3], color=a, rotate=(8, 56, 16, 48)[i % 4], hmove=(244, 226)[i % 2]))


def the_dive(a, b, k):
    """The falling voice: wide wings dropping out of the top of the wall, again and again, smaller as they go."""
    return (lambda i: m.spec(m.VEE, color=b, rotate=0, vmove=248), lambda i: m.spec(m.LINE, color=b, vmove=250, rotate=(64, 56)[k % 2]),
            lambda i: m.spec((m.VEE, m.ARCH)[i % 2 if k % 2 else 0], ("lines", "arcs")[i % 2 if k % 2 else 0], color=a, rotate=0, vmove=246, size=min(120, 16 * i)))


def sea_urchin(a, b, k):
    """Spines in and out, bristling on the snare."""
    return (lambda i: m.spec(m.STAR8, color=a, size=120, rotate=240), lambda i: m.spec(m.STAR12, color=b, rotate=250, zoom=210),
            lambda i: m.spec(*((m.STAR7, "lines"), (m.SAW_RING, "arcs"), (m.TREFOIL, "lines"))[(i + k) % 3], color=a, rotate=(244, 168)[i % 2], size=(20, 70)[i % 2], hmove=(0, 224)[i % 2]))


LISTS = {f.__name__: f for f in (reef_opens, bubbles_up, manta_wings, tentacles, undertow, quick_fish, whirlpool, light_shafts, the_dive, sea_urchin)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-332, 332), color)
    if frame == "shafts":
        return points + m.segs([((x * 0.72, 336), (x, 150)) for x in (-334, -230, 230, 334)], color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed, self.titles, self.rainbow = [], 0, False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, look: str = "", text: str | None = None, least: float = 0.75):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        self._add(show.frame(at, what, points, motion_), text=text, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, motion_: dict | None = None, size: float = 285, frame: str = "", y: float = 0):
        """A picture; in the peak every stroke has a colour of its own."""
        how = {"each": True} if self.rainbow else {}
        points = icons.icon(name, k, colors, size, 0, y, **how)
        self.pic(n, beat, what, _guarded(points, frame, colors[1]), dict(motion_ or icons.ICONS[name].motion), f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, name: str, a: int, b: int, k: int = 0, beat: float = 0, beats: float = 4, drums: bool = True, breath: bool = False):
        """One of LISTS, on the drums."""
        scenes = groove(*LISTS[name](a, b, k), beat, beats, drums, breath)
        if self.rainbow:
            scenes = [s if s.group == "dots" else Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]
        self.play(n, beat, scenes, LISTS[name].__doc__.split(":")[0].strip().rstrip(".") + (", then one dark beat" if breath else ""), f"list:{name}")

    def plucks(self, n: int, lit, what: str, first: float = 0, beats: float = 8, look: str = "plucks"):
        """One step a pluck, from beat `first` of the four-bar tune that bar n is in: `lit(j)` for the j-th of these notes."""
        turn = n // 4 * 4
        start = 4 * (n - turn) + first
        notes = [b - start for b in PLUCKS[(turn // 4) % 2] if -0.01 <= b - start < beats - 0.05]
        if notes[0] > 0.05:                      # the note before is still ringing: a dim start, so that the first pluck is a change
            notes = [0, *notes]
        self.play(n, first, struck(notes, [lit(j) for j in range(len(notes))], beats), what, f"list:{look}")

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, **motion_):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        own = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_.get("motion_", own), f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float = 0):
        """The title, printed another way."""
        points, motion_, how = the_title(self.titles, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, f"title:{self.titles}", WORD)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), a new look every eighth."""
        scenes = struck([e / 2 for e in range(8)], specs, 4)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


W, R, V, B, CY = m.WHITE, m.RED, m.VIOLET, m.BLUE, m.CYAN


def _three_notes(s: Score, n: int, a: int, b: int, what: str) -> None:
    """The tune's way home, in the last bar of every four: a step lower each time, then the chord."""
    looks = [m.spec(m.LINE, color=a, rotate=(64, 56, 48)[i], vmove=(210, 220, 230)[i]) for i in range(3)] + [m.spec(m.RAILS, color=b, vmove=226)]
    s.play(n, 0, struck([0, 1, 2, 3], looks, 5), what, "list:way_home")


def _night(s: Score) -> None:
    """Bars 0-15: pads and one slow tune. The tank, its lamp, what is in it."""
    s.dark(-1.2, "dark")
    s.icon(0, 2, "night_tank", 0, NIGHT, "A fish tank at night", {11: 100})
    s.icon(2, 0, "night_tank", 1, NIGHT, "Its lamp comes on", {11: 110}, 290)
    s.haze(3, 3, "ceiling_and_floor", ("cyan", "blue"), "the surface and the sand, two sheets of light", motion_={11: 130})
    s.icon(6, 0, "leaning_weed", 0, NIGHT, "Weed in the current", {11: 165}, 290)
    _three_notes(s, 7, CY, W, "The tune steps down home: one sheet of light, lower and lower")
    s.haze(8, 2, "rolling_swell", ("blue",), "a slow swell, rising and falling", motion_={7: 150})
    s.icon(10, 0, "calling_jelly", 3, NIGHT, "A small jellyfish, asleep", {11: 120}, 250)
    s.icon(11, 3, "calling_jelly", 0, NIGHT, "It wakes up", {11: 155}, 275)
    s.haze(13, 0, "light_sheet_sweep", ("cyan",), "a shaft of light sweeps down through the water")
    s.icon(14, 0, "opening_coral", 0, NIGHT, "A coral, still a bud", {11: 120}, 260)
    _three_notes(s, 15, CY, W, "The tune steps down home, and the drums are close")


def _call(s: Score) -> None:
    """Bars 16-31: the break without its kick, and the voice. Aqua and violet."""
    s.icon(16, 1, "calling_jelly", 2, AQUA, "It calls", {11: 165}, 285)
    s.beams(17, "undertow", CY, W, 0, 1, 3, drums=False)
    s.title(18)
    s.icon(19, 0, "manta_glide", 0, VIOLET, "The voice falls: a manta ray overhead", {7: 165}, 300, y=20)
    s.icon(20, 0, "manta_glide", 2, VIOLET, "It dives", {11: 170}, 300)
    s.beams(21, "tentacles", V, CY, 0, drums=False)
    s.title(22)
    s.beams(23, "light_shafts", CY, W, 0, drums=False)
    s.icon(24, 1, "moon_jelly", 0, VIOLET, "A moon jelly, from above", {6: 165}, 290)
    s.beams(25, "bubbles_up", CY, W, 0, 1, 3, drums=False)
    s.icon(26, 0, "rocking_seahorse", 0, AQUA, "A seahorse, listening", {11: 140}, 285)
    s.icon(27, 0, "manta_glide", 1, VIOLET, "The voice falls again, and so does the manta", {7: 175}, 305)
    s.beams(28, "undertow", V, W, 1, drums=False)
    s.rise(29, 0, 7, lambda i: m.spec(*((m.LINE, "lines"), (m.X, "lines"), (m.STAR8, "lines"))[min(2, i // 2)], color=(CY, W, V)[i % 3], rotate=(64 - 9 * i) % 65, zoom=205, vmove=(230, 0)[i % 2]),
           "RISER: one shaft of light, two, eight, until the hats stop")
    s.pic(30, 3, "Haze: only the voice, and one sheet of light", m.segs([((-335, -40), (335, 40))], "cyan"), {11: 150}, "haze:one_sheet")


def _aqua(s: Score) -> None:
    """Bars 32-47: kick and bass. The coral opens."""
    s.drop(32, [m.spec(m.BLOOM, "arcs", color=CY, size=130, rotate=236), m.spec(m.PETALS, "arcs", color=CY, size=60, rotate=244), m.spec(m.STAR12, color=W, rotate=248, zoom=200), m.spec(m.FLOWER, "arcs", color=CY, rotate=240),
                m.spec(m.RING, "arcs", color=V, vmove=242, size=50), m.spec(m.BLOOM, "arcs", color=CY, size=90, rotate=244), m.spec(m.STAR8, color=W, rotate=250), m.spec(m.SUN, "arcs", color=V, rotate=246)], "DROP: the coral opens")
    s.icon(33, 0, "opening_coral", 1, AQUA, "The coral, half open", {8: 180}, 290, "corners")
    s.beams(34, "reef_opens", CY, W, 0)
    s.icon(35, 0, "manta_glide", 0, AQUA, "The manta, over the drop", {8: 190}, 325)
    s.beams(36, "manta_wings", CY, W, 0)
    s.icon(37, 0, "calling_jelly", 1, AQUA, "The jellyfish kicks off", {8: 175}, 290, "shafts")
    s.title(38)
    s.beams(39, "bubbles_up", CY, W, 1)
    s.beams(40, "light_shafts", CY, W, 1)
    s.logo(41, 0, "knot_badge", ("cyan", "white"), {8: 190})
    s.beams(42, "undertow", CY, V, 0)
    s.icon(43, 0, "manta_glide", 2, AQUA, "The manta dives through", {7: 185}, 320)
    s.icon(44, 0, "paddling_turtle", 0, AQUA, "A turtle paddles by", {6: 160}, 290)
    s.builtin(45)
    s.beams(47, "whirlpool", CY, W, 0, beats=5, breath=True)


def _violet(s: Score) -> None:
    """Bars 48-63: a breath, and on again in violet."""
    s.beams(48, "whirlpool", V, W, 1, 1, 3)
    s.icon(49, 0, "moon_jelly", 1, VIOLET, "The moon jelly, spinning", {6: 185}, 310)
    s.beams(50, "tentacles", V, W, 1)
    s.icon(51, 0, "manta_glide", 3, VIOLET, "The manta, straight over your head", {8: 172}, 320)
    s.beams(52, "quick_fish", V, CY, 0)
    s.icon(53, 0, "rocking_seahorse", 1, VIOLET, "The seahorse rocks to it", {8: 180}, 290, "posts")
    s.title(54)
    s.beams(55, "reef_opens", V, W, 1)
    s.beams(56, "sea_urchin", V, W, 0)
    s.icon(57, 0, "paddling_turtle", 1, VIOLET, "The turtle, flippers back", {6: 215}, 300)
    s.icon(58, 0, "turning_shoal", 0, VIOLET, "A shoal, one way", {8: 190}, 310)
    s.beams(59, "the_dive", V, W, 0)
    s.icon(60, 0, "cross_puffer", 0, VIOLET, "A puffer fish, minding its business", {11: 175}, 270, "corners")
    s.icon(61, 0, "cross_puffer", 1, VIOLET, "Puffed up, every spine out", {6: 175}, 320)
    s.icon(62, 0, "calling_jelly", 2, VIOLET, "The jellyfish calls, on the voice's highest note", {8: 170}, 290, "posts")


def _deep(s: Score) -> None:
    """Bars 64-79: the plucks have the tune. Blue: a ring for every note of it."""
    s.drop(64, [m.spec(m.RING, "arcs", color=B, vmove=244), m.spec(m.RING, "arcs", color=CY, size=60, rotate=240, hmove=236), m.spec(m.STAR12, color=W, rotate=250), m.spec(m.DASH_RING, "arcs", color=B, rotate=246), m.spec(m.SPIRAL, "arcs", color=CY, rotate=250),
                m.spec(m.RING, "arcs", color=B, size=110, vmove=246), m.spec(m.SUN, "arcs", color=W, rotate=248), m.spec(m.SWIRL, "arcs", color=B, rotate=248)], "DROP: straight down, into the deep")
    s.icon(65, 0, "pocket_submarine", 0, DEEP, "A small submarine", {8: 170}, 290, "corners")
    ring = lambda j: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[j % 3], "arcs", color=(B, CY, W)[j % 3], size=(100, 40, 0)[j % 3], rotate=(244, 170)[j % 2], zoom=205, hmove=(248, 0)[j % 2], vmove=(0, 248)[j % 2])
    s.plucks(66, ring, "A ring a pluck", 0, 4)
    s.logo(67, 0, "knot_target", ("blue", "cyan"), {8: 180})
    s.beams(68, "bubbles_up", B, W, 2)
    s.icon(69, 0, "angler_lamp", 0, DEEP, "Something with teeth, in the dark", {8: 172}, 300)
    s.icon(70, 0, "angler_lamp", 1, DEEP, "Its lamp lights: it only wanted to say hello", {11: 185}, 305)
    s.haze(71, 0, "scissor_planes", ("blue", "cyan"), "two sheets of light cutting across the room", motion_={7: 205})
    s.beams(72, "whirlpool", B, W, 2)
    s.builtin(73)
    s.icon(75, 0, "brass_helmet", 1, DEEP, "A diving helmet, and who lives in it", {8: 175}, 290, "posts")
    star = lambda j: m.spec(*((m.STAR8, "lines"), (m.RING, "arcs"), (m.STAR12, "lines"), (m.SUN, "arcs"))[j % 4], color=(CY, B, W)[j % 3], rotate=(248, 236)[j % 2], zoom=(0, 200)[j % 2], vmove=(0, 236)[j % 2])
    s.plucks(76, star, "A spark a pluck", 0, 4)
    s.icon(77, 0, "sunken_chest", 1, DEEP, "A sunken chest, full of bubbles", {8: 172}, 290, "corners")
    s.icon(78, 0, "meeting_jellies", 0, ("cyan", "white", "blue"), "And far off, another jellyfish", {8: 165}, 315)
    s.beams(79, "quick_fish", B, W, 1, beats=5, breath=True)


def _warm(s: Score) -> None:
    """Bars 80-95: the voice is back, and the reef flowers in coral red."""
    s.beams(80, "reef_opens", R, W, 2, 1, 3)
    s.icon(81, 0, "opening_coral", 2, CORAL, "The coral, wide open", {8: 185}, 310)
    s.beams(82, "light_shafts", R, W, 2)
    s.icon(83, 0, "manta_glide", 1, CORAL, "The manta, lit from below", {8: 195}, 325)
    s.beams(84, "manta_wings", V, R, 1)
    s.icon(85, 0, "anemone_fish", 0, CORAL, "A clownfish, at home", {8: 170}, 295, "shafts")
    s.titles = 4
    s.title(86)
    s.beams(87, "tentacles", R, W, 2)
    s.beams(88, "undertow", V, R, 2)
    s.icon(89, 0, "pearl_clam", 0, CORAL, "A giant clam, only just open", {8: 168}, 290, "corners")
    s.icon(90, 0, "pearl_clam", 1, CORAL, "Its pearl", {8: 180}, 310)
    s.beams(91, "the_dive", R, W, 1)
    s.logo(92, 0, "knot_hexagon", ("white", "red"), {8: 195})
    s.beams(93, "sea_urchin", V, R, 2)
    s.icon(94, 0, "meeting_jellies", 3, ("purple", "white", "red"), "The two of them have seen each other", {11: 170}, 310)
    s.play(95, 2, struck([0, 1], [m.spec(m.LINE, color=V, rotate=150), m.spec(m.LINE, color=W, rotate=222)], 6), "Haze: the lamp goes out; two notes, one beam", "list:lamp_out")


def _haze(s: Score) -> None:
    """Bars 96-111: no drums. Beams only: one for each pluck, then rings, then fans; a riser."""
    one = lambda j: m.spec(m.LINE, color=(V, B, W)[j % 3], rotate=(64, 50, 36, 22, 8)[j % 5], vmove=(236, 0)[j % 2], hmove=(0, 236)[j % 2])
    s.plucks(97, one, "Haze: one beam a pluck, tilting further round", 0, 4, "haze_beam")
    s.haze(98, 0, "laser_harp", ("purple", "blue"), "a harp of beams, somebody playing it", motion_={8: 168})
    s.plucks(99, one, "Haze: down home, a beam a note", 0, 5, "haze_beam")
    ring = lambda j: m.spec((m.RING, m.DASH_RING)[j % 2], "arcs", color=(B, V, W)[j % 3], size=(170, 120, 70, 20)[j % 4], rotate=180, vmove=(234, 0)[j % 2], hmove=(0, 238)[j % 2])
    s.plucks(100, ring, "Haze: a cone of light a pluck, wider and wider", 1, 7, "haze_cone")
    s.haze(102, 0, "searchlights", ("purple", "white"), "two beams looking for each other")
    s.plucks(103, ring, "Haze: down home, a cone a note", 0, 5, "haze_cone")
    fan = lambda j: m.spec((m.FAN5, m.Y3, m.WEDGES, m.STAR8)[j % 4], color=(V, W, B)[j % 3], rotate=(0, 20, 44, 60)[j % 4], hmove=(232, 222)[j % 2], zoom=(0, 170)[j % 2])
    s.plucks(104, fan, "Haze: a fan a pluck", 1, 7, "haze_fan")
    s.haze(106, 0, "double_helix", ("purple", "blue"), "two waves winding round each other", motion_={7: 168})
    s.plucks(107, fan, "Haze: down home, a fan a note", 0, 4, "haze_fan")
    s.haze(108, 1, "portal", ("purple", "white", "blue"), "a corridor of light, and something at the end of it", motion_={8: 175})
    s.rise(109, 1, 6.6, lambda i: m.spec(*((m.LINE, "lines"), (m.CROSS, "lines"), (m.STAR8, "lines"), (m.STAR12, "lines"))[min(3, i // 2)], color=(V, W, B)[i % 3], rotate=(64 - 7 * i) % 65, zoom=212, hmove=(226, 0)[i % 2]),
           "RISER: closer, closer")


def _together(s: Score) -> None:
    """Bars 112-127: the peak and the only rainbow: they meet, and every light in the reef comes on."""
    s.rainbow = True
    c = m.RAINBOW
    s.drop(112, [m.spec(m.BLOOM, "arcs", color=c[0], rotate=246), m.spec(m.STAR12, color=c[1], rotate=250, zoom=205), m.spec(m.FLOWER, "arcs", color=c[2], rotate=246), m.spec(m.SUN, "arcs", color=c[3], rotate=250),
                 m.spec(m.PETALS, "arcs", color=c[4], rotate=244), m.spec(m.WEDGES, color=c[5], rotate=248, zoom=200), m.spec(m.RING, "arcs", color=c[2], vmove=246), m.spec(m.STAR8, color=c[0], rotate=250)], "DROP: every light in the reef")
    s.icon(113, 0, "meeting_jellies", 1, SIX[:5], "They meet, every arm another colour", {8: 172}, 320)
    s.beams(114, "reef_opens", W, W, 0)
    s.icon(115, 0, "manta_glide", 0, SIX, "The manta, in every colour", {8: 200}, 325)
    s.beams(116, "bubbles_up", W, W, 1)
    s.icon(117, 0, "opening_coral", 3, SIX, "The whole reef in flower", {8: 190}, 325)
    s.logo(118, 0, "knot_rainbow", SIX[:2], {8: 205})
    s.beams(119, "whirlpool", W, W, 3)
    s.titles = 5
    s.title(120)
    s.beams(121, "light_shafts", W, W, 0)
    s.icon(122, 0, "turning_shoal", 1, SIX, "The shoal turns, a colour a fish", {8: 200}, 325)
    s.beams(123, "the_dive", W, W, 1)
    s.icon(124, 0, "bubble_heart", 0, SIX, "A heart in a bubble", {8: 195}, 330)
    s.beams(125, "sea_urchin", W, W, 1)
    s.icon(126, 0, "meeting_jellies", 2, SIX[1:], "They dance", {8: 195}, 325)
    s.beams(127, "quick_fish", W, W, 2, beats=5, breath=True)


def _dance(s: Score) -> None:
    """Bars 128-143: the last of the drums. Aqua and coral red, one colour each."""
    s.rainbow = False
    s.beams(128, "manta_wings", CY, R, 2, 1, 3)
    s.icon(129, 0, "meeting_jellies", 3, DANCE, "Closer", {8: 175}, 315)
    s.beams(130, "reef_opens", R, CY, 1)
    s.icon(131, 0, "manta_glide", 2, DANCE, "The manta dives past them", {7: 195}, 325)
    s.beams(132, "tentacles", CY, R, 0)
    s.icon(133, 0, "anemone_fish", 1, DANCE, "The clownfish wants to see", {8: 175}, 295, "corners")
    s.logo(134, 0, "knot_pair", ("cyan", "red"), {8: 190})
    s.beams(135, "whirlpool", CY, R, 1)
    s.beams(136, "light_shafts", CY, R, 1)
    s.icon(137, 0, "calling_jelly", 1, DANCE, "One more kick", {8: 185}, 290, "shafts")
    s.titles = 6
    s.title(138)
    s.beams(139, "the_dive", CY, R, 0)
    s.icon(140, 0, "bubble_heart", 1, DANCE, "The bubble bursts, the heart is bigger", {8: 185}, 325)
    s.beams(141, "bubbles_up", CY, R, 0)
    s.icon(142, 0, "opening_coral", 2, DANCE, "The coral, at its widest", {8: 182}, 315)
    s.dark(bar(143), "dark: the drums stop")


def _asleep(s: Score) -> None:
    """Bars 144-160: plucks and pads. The credit, a whale, the title written out, and the lamp off."""
    ring = lambda j: m.spec((m.RING, m.WAVY_RING, m.DASH_RING)[j % 3], "arcs", color=(CY, V, W)[j % 3], size=(20, 120, 60, 150, 0)[j % 5], rotate=(222, 160)[j % 2], hmove=(226, 0)[j % 2], vmove=(0, 226)[j % 2])
    s.plucks(144, ring, "The plucks again, a ring a note", 0, 8)
    s.icon(146, 0, "bubble_column", 0, AQUA, "Bubbles going up", {11: 165}, 300)
    s.plucks(147, ring, "Down home, a ring a note", 0, 4)
    seas = [[[-330 + 66 * i, y + (20 if (i + j) % 2 else -8)] for i in range(11)] for j, y in enumerate((170,))]
    s.pic(148, 2, f"Credit: {MAKER}, on the swell", bobbing(MAKER, ("white",), 130, 326, 126, -10, 34) + _lines(seas, "cyan"), {11: 110}, "credit", MAKER)
    s.haze(151, 0, "rolling_swell", ("purple",), "the swell, going out", motion_={7: 145})
    s.builtin(152)
    s.icon(154, 0, "leaning_weed", 1, AQUA, "The weed settles", {11: 140}, 290)
    s.plucks(155, ring, "The plucks, nearly home", 0, 5)
    s.titles = 7
    s.title(157)
    s.icon(159, 3, "night_tank", 2, ("cyan", "white", "purple"), "The tank, its lamp off, both of them asleep", {11: 90}, 285)
    s.dark(bar(END), "dark: the last chord has gone")


PARTS = (_night, _call, _aqua, _violet, _deep, _warm, _haze, _together, _dance, _asleep)


def score() -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score()
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. There is no lyrics page for this song: `lyrics` is taken and ignored, so that it can be asked for like any other."""
    return show.build(show.chain(score().cues))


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
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues()))
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
