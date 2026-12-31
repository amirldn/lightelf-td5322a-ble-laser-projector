"""Gyalchester, Drake: a pigeon in a borrowed fur coat, in a mill town that isn't on any map, where it rains until bar 37.

    .venv/bin/python -m shows.tracks.gyalchester             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.gyalchester --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.gyalchester --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.gyalchester --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/gyalchester.mp3, 189.230 s decoded, the row's own length)
  Tempo    Combs over the low end, the snare band and the hats all fit 131.00 BPM (130.99, 131.00, 131.00), but the snare falls once every
           two of those beats, and a rapped line lasts eight of them. So the show counts it in half-time: 65.5 BPM, a bar of 3.664 s, snare
           on 2 and 4.
  Bar one  Bar n starts at 0.010 + 3.6641 n. The snare is 9 ms after its place on the bare grid at bars 4, 5, 6, 8, 16, 21, 25, 28, 37, 41
           and 47 alike, and the 808 opens on the bar line at 4, 13, 16, 21, 25, 33, 37, 41 and 46 (16-22 ms on its slower slope).
  Drums    One pattern, folded over eleven bars: 808 on beats 0, 1.5, 1.75, 2.25, 2.5, 3.25 and 3.5, and on .25 as well in the odd bars; snare
           on 1 and 3. KICKS and SNARES: the lists here step on those hits.
  Holes    Nothing but a pad in bars 0-3 and 44-45. Everything stops in 14-15; from beat .9 of 20 and 36; from beat 2.6 of 12 and 32. In 24 and
           40 the 808 comes back alone on beat 1.5 and the snare a bar later. In 34-35 the 808 plays with no snare or hats. The beat
           fades from beat 2 of 48; a rumble is left until 186.5 s.
  Voice    The loop repeats exactly, so taking the bare bars 41-43 and 46-47 away from the others leaves the voice. Lines start 0.00-0.30 s after
           the time the page's own timings give (median 0.09); in the hooks they start on beat 1.0 and their second half on beat 3.0, which
           is on both snares. Four shouts at beats 2, 2.5, 3 and 3.5 of bar 3 call the beat in. Not certain, a quarter to half a beat: lines
           5, 7, 10, 16, 25, 32, 37-39 and 44, which run on from the line before with no gap to measure (the page's time plus 0.1 s is used), and
           any word inside a line of the verses.

THE IDEA. In the hooks the voice sits on the two snares and the 808 fills the gaps, so the wall does the same: a picture on each snare, beams on
the 808 between them.

  bars     what is heard                      what is seen
  0-3      a pad, then four shouts            HAZE, night: mist off the canal, the sign at the station, a pigeon asleep on a chimney pot; a floodlight a shout
  4-7      hook 1                             DROP. ICE, white and sky blue: a gold chain's links, the fur coat, a tattoo, a marker pen, shooed off with a
                                              broom, a boot to a ball, buried in snow, back up and bigger; the town's arms, blank but for a chimney
  8-13     verse 1                            CLARET: a calendar (built-in), top of the chimney, a present, church bells, a white suit and a puddle, twins, an alarm
                                              clock; DROP at 13: coins on a magnet
  14-15    the drums stop                     a barbell, three laughs, a deckchair, a suitcase
  16-19    verse 1 again                      DROP. Claret and sky: a pub sign, a mill that prints money, a microphone hung up, a question, a book, a contract, the cup
  20-23    hook 2                             SKY AND CLARET: coat and chain together; DROP at 21: the tattoo again, ink down a shirt, a gap in the team photo, buried
                                              in coal, bigger; the arms, with a ball and the canal
  24-32    verse 2                            SKY: a hot mug, the town clock, a cat among the pigeons, a phone box, a helmet, a high note, a points lever, two clocks,
                                              a fish supper, a milestone, a mansion, a car, a boat into a tunnel
  33-35    drums, then only the 808           DROP. Washing day; then WHITE: the league table, a podium for two, one cup, an empty cabinet
  36-43    hook 3, then the beat alone        DROP at 37, PEAK, THE ONLY RAINBOW: the sun comes out while it is still raining. The same hook in every colour; the arms,
                                              crowned; DROP at 41: the town's name in colours, a ram (built-in)
  44-50    a pad, the beat once more, gone    HAZE again, longer: the floodlights go off; DROP at 46; the two credits; asleep on the chimney, coat on

THE LEAD is the pigeon. THE MOTIF is the arms of a town that does not exist: `_arms` gets more on it each time the hook comes round.
A LINE THAT KEEPS COMING BACK: buried three times (snow, coal, confetti), up again bigger each time (`_pigeon` at 215, 255, 300 units).
THE TITLE is never sung, so the town says it: `the_name(k)` writes it five ways, on things a town writes its name on.
COLOUR: white and sky blue is the cold and the coat, claret (red, a little violet) is the town's own. Three at most, but for PEAK to CALM.
WEATHER: slanting rain round the pictures, until the peak; none after it.
TYPE: Futural capitals, upright, like enamel signs. Frames with letters only ever bend.
WORDS: none from the page are shown. Lines about drink, smoke, bed or the law get a pub sign, a deckchair, a road home and a tall hat. No size
pulse anywhere. `python -m shows.tracks.gyalchester --slots` reads the page only to check its length.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "Gyalchester"
ARTIST = "Drake"
AUDIO = "music/gyalchester.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "gyalchester-lyrics.txt"
DURATION = 189.23

BPM = 65.5                                    # half-time: the hats run at 131
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.010
END = 51                                      # the last rumble has gone by this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.85                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "night"), (4, "hook 1: ice"), (8, "verse 1: claret"), (14, "drums stop"), (16, "verse 1 again"), (20, "hook 2: both"), (24, "verse 2: sky"),
            (33, "washing day"), (34, "808 alone"), (36, "hook 3"), (37, "RAINBOW"), (41, "RAINBOW, no voice"), (44, "after the match"))
DROPS = (4, 13, 16, 21, 33, 37, 41, 46)
PEAK, CALM = 37, 44                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("gyalchester")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # these have a haze sweep between their pictures
BUILTINS = {(8, 1.45): ("prog:animation_a:12", 3.4), (42, 0): ("prog:animation_a:40", 3.2)}     # (bar, beat): (a calendar / a ram, how many beats)
NAME = "GYALCHESTER"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
ICE, CLARET, BOTH, SKY, LAMP = ("white", "cyan", "blue"), ("red", "white", "purple"), ("cyan", "red", "white"), ("cyan", "white", "blue"), ("white",)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 23.2  hook 2: both' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.2f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((3, 2.0),
          (4, 1.0), (5, 1.0), (6, 1.0), (7, 1.0), (7, 2.7),
          (8, 1.5), (9, 0.8), (9, 2.35), (10, 0.3), (10, 1.5), (11, 1.45),
          (12, 2.45), (13, 1.0), (14, 1.4), (15, 0.95), (15, 2.75),
          (16, 1.45), (17, 0.95), (18, 1.2), (19, 1.45),
          (20, 0.95), (21, 1.0), (22, 0.95), (23, 1.0), (23, 2.8),
          (24, 1.95), (25, 1.95), (26, 1.95), (27, 1.95),
          (28, 1.95), (29, 1.4), (30, 1.4), (31, 1.4),
          (32, 1.45), (33, 1.8), (34, 1.25), (34, 3.8), (35, 1.6), (35, 2.7),
          (36, 0.9), (37, 0.9), (38, 0.9), (39, 0.95), (39, 2.6),
          (40, 3.85))


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song, with its words if the page has the right number of lines; and what was wrong if not."""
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


def slot_report(lyrics: str | None = None) -> str:
    """Which bar and beat each line is sung at. The words themselves are never printed."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- the pictures (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour ---------------------------------
# Most stand on a snare for one beat, so they have about 54 points: few strokes, big shapes.

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _at(parts: list, x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, flip: bool = False) -> list:
    return _all(parts, dx=x, dy=y, scale=s, turn=turn, sx=-1 if flip else 1)


def _pigeon(k: int = 0, coat: bool = False, chain: bool = False, cap: bool = False, legs: bool = True, eye: bool = True) -> list:
    """The pigeon, looking right: 0 standing, 1 head forward (it struts), 2 wings up, 3 asleep. The coat is a ruff and a hem of fur."""
    k %= 4
    f = (0, 14, 4, -12)[k]                       # how far the head is pushed forward
    d = (0, -4, 4, -16)[k]
    out = [(0, [[58 + f, 60 + d], [44 + f, 78 + d], [22 + f, 78 + d], [6 + f, 60 + d], [-4, 34], [-44, 10], [-98, -12], [-92, -32], [-50, -34], [-14, -50], [22, -48],
                [48, -26], [56, 4], [50 + f / 2, 28], [58 + f, 60 + d]]),
           (1, [[58 + f, 60 + d], [82 + f, 50 + d], [55 + f, 46 + d]])]
    if eye:
        out.append((1, [[26 + f, 60 + d], [40 + f, 60 + d]] if k == 3 else _arc(34 + f, 61 + d, 6, 6, 0, 360, 4)))
    if k == 2:
        out += [(1, [[0, 26], [-34, 98], [-48, 80], [-64, 92], [-74, 68], [-92, 72], [-66, -4]])]
    elif not coat:
        out += [(1, [[14, 10], [-22, 8], [-72, -22], [-26, -28], [6, -16], [14, 10]])]
    if coat:
        out += [(1, [[-16, 36], [-12, 18], [2, 26], [8, 8], [22, 20], [32, 4], [42, 20], [54, 8], [62, 28]]),
                (1, [[-70, -4], [-76, -40], [-60, -32], [-52, -54], [-36, -44], [-24, -66], [-8, -54], [8, -68], [22, -54], [38, -60], [46, -40], [60, -36], [58, -4]])]
    if chain:
        out += [(2, [[-2, 30], [12, -6], [32, -14], [50, 0], [54, 26]]), (2, [[32, -14], [24, -28], [34, -38], [42, -26], [32, -14]])]
    if cap:
        out += [(2, [[4 + f, 72 + d], [10 + f, 92 + d], [40 + f, 96 + d], [56 + f, 80 + d], [74 + f, 74 + d], [4 + f, 72 + d]])]
    if legs:
        a = (0, 10, 0, 0)[k]
        out += [(1, [[-2 - a, -50], [-4 - a, -88], [14 - a, -88]]), (1, [[18 + a, -48], [18 + a, -88], [36 + a, -88]])]
    return out


def _arms(k: int = 0) -> list:
    """The town's arms: 0 a shield and one chimney, 1 with three chimneys, the canal and a ball, 2 with a pigeon either side and a crown."""
    k %= 3
    s = (1.0, 0.98, 0.74)[k]
    out = [(0, [[-62, 74], [62, 74], [62, -6], [40, -58], [0, -90], [-40, -58], [-62, -6], [-62, 74]]),
           (1, [[-14, -14], [-8, 50], [8, 50], [14, -14]]), (1, [[2, 56], [16, 64], [8, 70]] if k == 0 else [[-8, 36], [8, 36]])]
    if k == 0:
        return out + [(1, [[-62, -14], [62, -14]])]
    out += [(2, [[-58, -18], [-36, -10], [-18, -22], [0, -10], [18, -22], [36, -10], [58, -18]]), (1, _arc(0, -50, 17, 17, 0, 360, 6))]
    if k == 1:
        return out + [(1, [[s_ * 44, -12], [s_ * 40, 28], [s_ * 30, 28], [s_ * 26, -14]]) for s_ in (-1, 1)]
    out = _at(out, 0, -16, s) + [(2, [[-34, 48], [-40, 84], [-18, 66], [0, 92], [18, 66], [40, 84], [34, 48], [-34, 48]])]
    for flip in (False, True):
        side = 1 if flip else -1
        bird = [(0, [[14, 60], [-6, 76], [-26, 54], [-38, 4], [-34, -60], [-20, -92]]), (0, [[14, 60], [30, 50], [12, 44], [14, 10], [22, -20]]), (1, [[-26, 20], [-62, 70], [-50, 0], [-60, -30], [-36, -34]])]
        out += _at(bird, side * 72, -8, 0.8, 0, flip)
    return out


def _links(k: int = 0) -> list:
    """Three links of a heavy chain, pulled one way and then the other."""
    t = (16, -16)[k % 2]
    link = lambda x, y, a: _all([(0, [[-34, 12], [-24, 22], [24, 22], [34, 12], [34, -12], [24, -22], [-24, -22], [-34, -12], [-34, 12]])], dx=x, dy=y, turn=a)   # noqa: E731
    return link(-60, -t, t) + [(1, s) for _, s in link(0, 0, -t)] + link(60, t, t) + [(2, [[x, y - 12], [x, y + 12]]) for x, y in ((-80, 62), (80, -62))] + [(2, [[x - 12, y], [x + 12, y]]) for x, y in ((-80, 62), (80, -62))]


def _tattoo(k: int = 0) -> list:
    """A chest with a tattoo: 0 a heart and a scroll, 1 the machine still at it, 2 the whole back done."""
    k %= 3
    heart = [[0, -34], [-34, 4], [-30, 30], [-12, 32], [0, 18], [12, 32], [30, 30], [34, 4], [0, -34]]
    scroll = [[-66, -30], [-52, -18], [-52, -44], [-26, -36], [0, -48], [26, -36], [52, -44], [52, -18], [66, -30]]
    out = [(0, [[-60, 96], [-92, 70], [-74, 20], [-70, -90]]), (0, [[60, 96], [92, 70], [74, 20], [70, -90]]), (1, heart), (2, scroll)]
    if k == 1:
        return out[:3] + [(2, [[4, -6], [50, 44], [62, 34], [94, 66], [74, 86], [42, 54], [50, 44]]), (2, [[82, 76], [100, 96]])]
    if k == 2:
        return out + [(2, [[-56, 66], [-20, 48], [0, 62], [20, 48], [56, 66]]), (1, [[-40, -84], [-20, -60], [0, -84], [20, -60], [40, -84]])]
    return out


def _marker(k: int = 0) -> list:
    """A marker pen: 0 writing a line it can't take back, 1 the ink gone down a shirt, 2 drawing the rainbow."""
    k %= 3
    pen = [(0, [[-14, -34], [-20, -14], [36, 62], [62, 42], [6, -34], [-14, -34]]), (0, [[-20, -14], [6, -34]]), (1, [[36, 62], [50, 80], [76, 60], [62, 42]])]
    if k == 0:
        return _at(pen, 20, 8) + [(2, [[6, -28], [-20, -46], [-40, -28], [-56, -52], [-76, -34], [-92, -58]]), (2, [[-92, -76], [40, -76]])]
    if k == 1:
        return [(0, [[-30, 80], [-54, 72], [-92, 36], [-70, 14], [-52, 30], [-52, -88], [52, -88], [52, 30], [70, 14], [92, 36], [54, 72], [30, 80], [0, 60], [-30, 80]]),
                (1, [[-26, 24], [26, 24], [26, 0], [20, -20], [14, 0], [6, 0], [2, -52], [-6, -52], [-10, 0], [-26, 0], [-26, 24]])]
    return _at(pen, 58, -36, 0.8) + [(i, _arc(-30, -50, 78 - 18 * i, 118 - 20 * i, 0, 180, 7)) for i in range(4)]


def _broom(k: int = 0) -> list:
    """Shown the door: 0 and 1 a broom sweeping the pigeon off, 2 the pigeon has the broom."""
    k %= 3
    broom = [(1, [[-4, 96], [-4, -30]]), (0, [[-22, -30], [14, -30], [30, -88], [-40, -88], [-22, -30]]), (0, [[-10, -44], [-16, -84]]), (0, [[4, -44], [10, -84]])]
    if k == 2:
        return _at(_pigeon(0, eye=False), -26, -6, 0.78) + _at(broom, 62, 0, 0.92, 8)
    return _at(broom, -58 + 10 * k, 0, 0.95, (-20, 22)[k]) + _at(_pigeon(2, legs=False, eye=False), 44 + 8 * k, (0, 24)[k], 0.52, (6, 24)[k]) + [(2, [[2, y], [22, y + 4]]) for y in (-50, -66)]


def _boot(k: int = 0) -> list:
    """A football boot and a ball: 0 drawn back, 1 struck, 2 in the top corner of the net."""
    k %= 3
    if k == 2:
        net = [(0, [[-96, -80], [-96, 78], [96, 78], [96, -80]])] + [(1, [[x, 78], [x * 0.8, -60]]) for x in (-64, -32, 0, 32)] + [(1, [[-92, y], [92, y]]) for y in (40, 0, -40)]
        return net + [(2, _arc(62, 46, 25, 25, 0, 360, 8)), (2, [[50, 46], [62, 56], [74, 46], [68, 34], [56, 34], [50, 46]])]
    boot = [(0, [[-44, 74], [-40, 0], [-52, -34], [40, -34], [58, -24], [54, -6], [10, 12], [-2, 74]]), (1, [[-6, 14], [10, 4]]), (1, [[-4, 30], [10, 22]]), *[(1, [[x, -34], [x, -50]]) for x in (-38, -10, 20, 42)]]
    b = (62, 74)[k]
    ball = [(2, _arc(b, (-52, 44)[k], 25, 25, 0, 360, 8)), (2, [[b - 10, (-52, 44)[k]], [b, (-42, 54)[k]], [b + 10, (-52, 44)[k]]])]
    return _at(boot, (-36, -28)[k], (16, -8)[k], 0.92, (-24, 26)[k]) + ball + ([(2, [[40, 8], [52, 20]]), (2, [[52, -8], [64, 6]])] if k else [])


def _buried(k: int = 0) -> list:
    """Head first in a heap, tail and feet out: 0 snow, 1 coal, 2 confetti."""
    k %= 3
    heap = ([[-98, -84], [-80, -40], [-44, -10], [0, 0], [44, -10], [80, -40], [98, -84], [-98, -84]], [[-98, -84], [-74, -36], [-46, -44], [-30, -4], [4, -14], [30, 2], [50, -36], [76, -30], [98, -84], [-98, -84]],
            [[-98, -84], [-70, -44], [-36, -14], [0, -4], [36, -14], [70, -44], [98, -84], [-98, -84]])[k]
    tail = [(1, [[-22, -4], [-30, 52], [-12, 44], [0, 58], [12, 44], [30, 52], [22, -4]]), (1, [[-36, 0], [-60, 44], [-74, 40]]), (1, [[-60, 44], [-56, 60]]), (1, [[36, 0], [60, 44], [74, 40]]), (1, [[60, 44], [56, 60]])]
    bits = {0: [[[x - 8, y], [x + 8, y]] for x, y in ((-50, -50), (10, -40), (50, -62), (-10, -66))] + [[[x, y - 8], [x, y + 8]] for x, y in ((-84, 76), (0, 88), (86, 74))],
            1: [[[-50, -64], [-34, -48], [-16, -66]], [[10, -44], [26, -30], [42, -52]], [[4, -72], [40, -72]]],
            2: [[[x, y], [x + 12, y + 10]] for x, y in ((-56, -56), (-20, -40), (20, -56), (48, -44), (-88, 74), (-46, 88), (34, 86), (82, 70), (0, 74))]}[k]
    return [(0, heap)] + tail + [(2, b) for b in bits]


def _chimney(k: int = 0) -> list:
    """The top of the mill chimney with the pigeon on it: 0 awake, 1 asleep in its coat."""
    asleep = k % 2
    stack = [(0, [[-34, -96], [-24, -26], [-34, -26], [-34, -12], [34, -12], [34, -26], [24, -26], [34, -96]]), (0, [[-28, -60], [28, -60]])]
    bird = _pigeon(3 if asleep else 1, coat=bool(asleep), legs=False)
    return stack + _at([(1 if r == 0 else 2, s) for r, s in bird], 2, 28, 0.62) + [(0, [[-98, -96], [-98, -70], [-76, -52], [-54, -70], [-54, -96]]), (0, [[54, -96], [54, -70], [76, -52], [98, -70], [98, -96]])]


def _present(k: int = 0) -> list:
    """A present, its lid off."""
    lift = (24, 40)[k % 2]
    return [(0, _rect(56, 38, 0, -50)), (1, [[0, -88], [0, -12]]), *_all([(0, _rect(66, 12)), (1, [[0, 12], [-34, 40], [-40, 18], [0, 12], [40, 18], [34, 40], [0, 12]])], dy=lift, dx=20, turn=-14), (2, [[-62, 10], [-78, 30]]), (2, [[-40, 14], [-46, 38]]), (2, [[78, -4], [94, 6]])]


def _bells(k: int = 0) -> list:
    """Two church bells and a ribbon, one swung in, one out."""
    bell = [(0, [[-46, -44], [-34, -28], [-28, 20], [-12, 40], [12, 40], [28, 20], [34, -28], [46, -44], [-46, -44]]), (1, _arc(0, -54, 10, 10, 180, 360, 3))]
    a = (22, -10)[k % 2]
    return _at(bell, -46, -10, 0.95, -a) + _at(bell, 46, -10, 0.95, a) + [(2, [[0, 58], [-40, 86], [-46, 54], [0, 58], [46, 54], [40, 86], [0, 58]])]


def _suit(k: int = 0) -> list:
    """All in white and minding the puddle: 0 a jacket and bow tie, 1 a drop in the puddle."""
    if k % 2:
        rings = [(1, _arc(0, -60, r, r * 0.3, 0, 360, 10)) for r in (44, 92)]
        return rings + [(0, [[0, 40], [-22, -2], [-16, -24], [0, -32], [16, -24], [22, -2], [0, 40]]), (2, [[-40, -40], [-56, -8]]), (2, [[40, -40], [56, -8]])]
    return [(0, [[-26, 78], [-66, 58], [-84, -20], [-62, -26], [-52, 10], [-54, -88], [54, -88], [52, 10], [62, -26], [84, -20], [66, 58], [26, 78]]), (0, [[-26, 78], [0, 4], [26, 78]]), (0, [[0, 4], [0, -88]]),
            (1, [[0, 62], [-22, 74], [-22, 50], [22, 74], [22, 50], [0, 62]]), (1, [[-2, -26], [6, -26]]), (1, [[-2, -54], [6, -54]]), (2, [[26, 18], [44, 18]])]


def _twins(k: int = 0) -> list:
    """Two brothers, back to back and nothing alike: one round, one a beanpole; then they swap sides."""
    fat = _at([p for p in _pigeon(0, eye=True) if True], 46, -14, 0.62)
    thin = [(2, [[-40, 88], [-54, 94], [-64, 82], [-60, 20], [-78, -40], [-56, -34], [-44, -44], [-34, -20], [-42, 30], [-40, 88]]), (1, [[-64, 84], [-90, 76], [-62, 72]]), (1, _arc(-54, 82, 4, 4, 0, 360, 4)), (1, [[-50, -42], [-50, -82], [-64, -82]]), (1, [[-40, -34], [-40, -82], [-54, -82]])]
    return _at(fat + thin, flip=bool(k % 2))


def _alarm(k: int = 0) -> list:
    """An alarm clock, going off."""
    t = (-8, 8)[k % 2]
    return _at([(0, _arc(0, -8, 62, 62, 0, 360, 14)), (1, [[0, 34], [0, -8], [28, -8]]), (0, [[-62, 52], [-44, 82], [-14, 74], [-62, 52]]), (0, [[62, 52], [44, 82], [14, 74], [62, 52]]), (0, [[-40, -58], [-56, -88]]), (0, [[40, -58], [56, -88]])], turn=t) + \
        [(2, [[s * 78, y], [s * 98, y + d]]) for s in (-1, 1) for y, d in ((20, 8), (-10, -4))]


def _magnet(k: int = 0) -> list:
    """Coins that will not let go: 0 a magnet pulling them in, 1 the pigeon hugging one."""
    if k % 2:
        coin = [(1, _arc(0, 0, 46, 46, 0, 360, 10)), (1, _arc(0, 0, 32, 32, 90, 450, 8))]
        return _at(_pigeon(1, eye=True), -26, 0, 0.82) + _at(coin, 60, -18, 0.8)
    arch = [(0, [[-62, -30], [-62, 30], *_arc(0, 30, 62, 58, 180, 0, 6), [62, 30], [62, -30], [30, -30], [30, 28], *_arc(0, 28, 30, 28, 0, 180, 4), [-30, 28], [-30, -30], [-62, -30]]), (1, [[-62, -8], [-30, -8]]), (1, [[30, -8], [62, -8]])]
    return arch + [(2, _arc(x, y, 16, 16, 0, 360, 6)) for x, y in ((-46, -52), (46, -52), (0, -80))]


def _barbell(k: int = 0) -> list:
    """The pigeon holding a barbell over its head."""
    y = (70, 80)[k % 2]
    plates = [(2, _rect(7, 26, s * 74, y)) for s in (-1, 1)] + [(2, _rect(5, 16, s * 90, y)) for s in (-1, 1)]
    return _at(_pigeon(0), -8, -34, 0.68) + [(1, [[-67, y], [67, y]]), (1, [[-14, 0], [-26, 40], [-22, y]]), (1, [[24, -10], [40, 34], [36, y]])] + plates


def _deckchair(k: int = 0) -> list:
    """The pigeon flat on its back in a deckchair, one leg swinging."""
    leg = (0, 12)[k % 2]
    chair = [(1, [[-92, 58], [40, -80]]), (1, [[-50, -80], [66, -8]]), (0, [[-88, 54], [-40, -14], [10, -32], [62, -10]]), (1, [[-86, -80], [92, -80]])]
    bird = [(0, [[-52, 62], [-70, 60], [-78, 44], [-66, 28], [-38, 8], [0, -10], [36, -8], [58, 8], [34, 26], [0, 30], [-34, 48], [-52, 62]]), (2, [[-52, 62], [-44, 82], [-40, 56]]), (2, [[30, 22], [52, 50 + leg], [66, 46 + leg]]), (2, [[42, 14], [70, 34], [84, 28]]), (2, [[-72, 48], [-56, 54]])]
    return chair + bird


def _suitcase(k: int = 0) -> list:
    """A suitcase thrown open, a sleeve and a scarf hanging out."""
    return [(0, _rect(78, 26, 0, -56)), (0, [[-78, -30], [-60, 50], [84, 50], [78, -30]]), (1, [[-64, -30], [-46, 2], [-30, -18], [-12, 14], [6, -16], [24, 10], [38, -14], [56, 4], [66, -30]]),
            (2, [[52, -30], [92, -36], [92, -84]]), (1, [[-14, -56], [-14, -66], [14, -66], [14, -56]]), (2, [[-60, 70], [-52, 90]]), (2, [[0, 68], [0, 92]]), (2, [[60, 70], [70, 90]])]


def _pub(k: int = 0) -> list:
    """A pub sign swinging on its bracket, a bottle and a glass painted on it."""
    a = (-9, 9)[k % 2]
    board = [(0, [[-56, 20], [-56, -84], [56, -84], [56, 20], [0, 36], [-56, 20]]), (2, [[-34, -70], [-34, -30], [-26, -18], [-26, 4], [-14, 4], [-14, -18], [-6, -30], [-6, -70], [-34, -70]]), (2, [[12, -34], [16, -70], [36, -70], [40, -34], [12, -34]])]
    return [(1, [[-90, 96], [-90, -96]]), (1, [[-90, 72], [66, 72]]), (1, [[-90, 30], [-40, 72]]), (1, [[-26, 72], [-26 + a / 2, 28]]), (1, [[26, 72], [26 + a / 2, 28]])] + _at(board, 0, 0, 1, a / 2)


def _mint(k: int = 0) -> list:
    """The mill prints money: notes come out of its chimneys."""
    up = (0, 14)[k % 2]
    mill = [(0, [[-94, -90], [-94, -20], [-60, 6], [-60, -20], [-26, 6], [-26, -20], [8, 6], [8, -20], [24, -20], [30, 40], [46, 40], [52, -20], [92, -20], [92, -90], [-94, -90]]), (0, [[-70, -90], [-70, -56], [-46, -56], [-46, -90]])]
    note = lambda x, y, t: _all([(1, _rect(24, 13)), (2, _arc(0, 0, 6, 6, 0, 360, 4))], dx=x, dy=y, turn=t)                                      # noqa: E731
    return mill + note(24, 62 + up, 18) + note(-24, 80 - up / 2, -16) + note(76, 78 - up, -24)


def _mic(k: int = 0) -> list:
    """A microphone hung up by its lead."""
    a = (-12, 12)[k % 2]
    return [(1, [[-70, 88], [70, 88]]), (2, [[0, 88], [0, 70], [10, 60], [0, 48], [-10, 58], [2, 66]])] + _at([(2, [[0, 48], [0, 24]]), (0, [[-12, 24], [12, 24], [18, -36], [-18, -36], [-12, 24]]), (0, _arc(0, -56, 28, 28, 130, 410, 8)), (1, [[-28, -52], [28, -52]]), (1, [[-22, -72], [22, -72]])], 0, 0, 1, a)


def _asked(k: int = 0) -> list:
    """The pigeon scratching its head under a question mark."""
    mark = [(2, [[-18, 20], [-14, 38], [6, 44], [22, 32], [18, 14], [2, 4], [2, -12]]), (2, [[2, -26], [2, -34]])]
    return _at(_pigeon(k % 2), -16, -16, 0.82) + _at(mark, 72, 58, 0.95, (8, -8)[k % 2])


def _facts(k: int = 0) -> list:
    """An encyclopaedia open at a tick."""
    return [(0, [[0, 40], [-40, 56], [-92, 46], [-92, -52], [-40, -42], [0, -58], [40, -42], [92, -52], [92, 46], [40, 56], [0, 40], [0, -58]]), *[(1, [[-76, y], [-18, y + 2]]) for y in (24, 2, -20)], (2, [[24, 0], [42, -22], [76, 28]]), (2, [[-10, 72], [0, 92], [10, 72]])]


def _contract(k: int = 0) -> list:
    """A long contract and the pen that signs it."""
    return [(0, [[-60, 88], [44, 88], [56, 76], [56, -64], [44, -86], [-72, -86], [-60, -66], [-60, 88]]), *[(1, [[-42, y], [36, y]]) for y in (62, 40, 18)], (2, [[-42, -36], [-28, -14], [-22, -42], [-8, -24], [0, -38], [14, -30]]), (2, [[14, -30], [26, -4], [82, 60], [96, 46], [38, -14], [14, -30]])]


def _cup(k: int = 0) -> list:
    """The cup, ribbons on, brought back."""
    r = (0, 10)[k % 2]
    return [(0, [[-46, 74], [-42, 16], [-20, -16], [-8, -24], [-8, -52], [8, -52], [8, -24], [20, -16], [42, 16], [46, 74], [-46, 74]]), (0, _rect(34, 12, 0, -66)), (1, [[-46, 60], [-78, 58], [-78, 22], [-38, 4]]), (1, [[46, 60], [78, 58], [78, 22], [38, 4]]),
            (2, [[-72, 22], [-88 - r, -20], [-70, -40]]), (2, [[72, 22], [88 + r, -20], [70, -40]]), (1, [[-14, 40], [0, 54], [14, 40]])]


def _photo(k: int = 0) -> list:
    """The team photograph: 0 a gap where one was cut out, 1 the one who left, flying off out of the frame."""
    head = lambda x: [(1, _arc(x, 14, 14, 16, -60, 240, 6)), (1, [[x - 24, -46], [x - 20, -10], [x + 20, -10], [x + 24, -46]])]                      # noqa: E731
    if k % 2:
        return [(0, [[-10, 70], [-96, 70], [-96, -70], [30, -70], [30, -36]])] + head(-64) + _at(_pigeon(2, legs=False), 44, 26, 0.6, 18)
    gap = [(2, _arc(38, 14, 14, 16, a, a + 70, 2)) for a in (-30, 90, 190)] + [(2, [[14, -46], [16, -30]]), (2, [[18, -12], [32, -10]]), (2, [[44, -10], [58, -12]]), (2, [[60, -30], [62, -46]])]
    return [(0, _rect(98, 70))] + head(-66) + head(-14) + gap + [(1, [[-90, -58], [90, -58]])]


def _mug(k: int = 0) -> list:
    """A mug of tea, steaming."""
    w = (8, -8)[k % 2]
    return [(0, [[-56, 20], [-50, -76], [38, -76], [44, 20], [-56, 20]]), (0, [[44, 4], [78, 0], [82, -40], [40, -50]]), (1, [[-54, -16], [42, -16]]), (1, [[-52, -40], [40, -40]]), *[(2, [[x, 34], [x + w, 52], [x - w, 70], [x + w, 92]]) for x in (-36, -6, 24)]]


def _townclock(k: int = 0) -> list:
    """The town hall clock, on the hour."""
    a = (0, 30)[k % 2]
    hand = [32 * math.sin(math.radians(a)), 32 * math.cos(math.radians(a))]
    return [(0, [[-48, -98], [-48, 48], [0, 98], [48, 48], [48, -98]]), (0, [[-60, 48], [60, 48]]), (1, _arc(0, 6, 38, 38, 0, 360, 12)), (2, [[hand[0], 6 + hand[1]], [0, 6], [0, 26]]), (0, [[-18, -98], [-18, -60], [0, -48], [18, -60], [18, -98]]), *[(2, [[s * 66, y], [s * 90, y * 1.2]]) for s in (-1, 1) for y in (30, -10)]]


def _cat(k: int = 0) -> list:
    """A cat among the pigeons: three on a wall, and one of them has ears; then it looks round."""
    bird = [(0, [[-20, -40], [-22, 4], [-8, 30], [8, 30], [22, 4], [20, -40]]), (0, [[20, 18], [34, 12], [21, 6]])]
    d = (0, 8)[k % 2]
    cat = [(2, [[-26, -40], [-30, 0], [-26, 24], [-28, 54], [-10, 42], [10, 42], [28, 54], [26, 24], [30, 0], [26, -40]]), (2, [[-14 + d, 24], [-8 + d, 24]]), (2, [[8 + d, 24], [14 + d, 24]]), (2, [[-6 + d, 12], [d, 6], [6 + d, 12]]), (2, [[26, -30], [44, -64], [32, -86]])]
    return _at(bird, -72, 0) + _at(bird, -20, 0) + _at(cat, 36, 0) + [(1, [[-98, -42], [98, -42]]), (1, [[-98, -64], [98, -64]]), (0, [[76, -40], [74, 4], [86, 28], [98, 20]])]


def _magnify(k: int = 0) -> list:
    """A magnifying glass with a very big eye in it."""
    d = (-9, 9)[k % 2]
    return [(0, _arc(-14, 14, 66, 66, 0, 360, 14)), (0, [[34, -34], [86, -88]]), (0, [[42, -28], [94, -80]]), (1, [[-58, 14], [-36, 34], [-14, 40], [8, 34], [30, 14], [8, -6], [-14, -12], [-36, -6], [-58, 14]]), (2, _arc(-14 + d, 14, 15, 15, 0, 360, 6))]


def _phonebox(k: int = 0) -> list:
    """A phone box in the rain, its light on."""
    return [(0, [[-46, -92], [-46, 70], [-30, 90], [30, 90], [46, 70], [46, -92], [-46, -92]]), (0, [[-46, 62], [46, 62]]), (1, _rect(32, 66, 0, -14)), (1, [[0, -80], [0, 52]]), *[(1, [[-32, y], [32, y]]) for y in (24, -8, -40)], *[(2, [[s * 62, y], [s * 84, y + 12]]) for s in (-1, 1) for y in ((60, 20), (40, 0))[k % 2]]]


def _handset(k: int = 0) -> list:
    """A receiver off the hook, clicking at both ends."""
    a = (26, -26)[k % 2]
    return _at([(0, [[-76, 22], [-84, -14], [-44, -18], [-40, 2], [40, 2], [44, -18], [84, -14], [76, 22], [50, 34], [-50, 34], [-76, 22]])], 0, 18, 1, a) + \
        [(2, [[x, -40], [x + 14, -52], [x, -64], [x + 14, -76]]) for x in (-14, 10)] + [(1, _arc(s * 72, 18 + s * math.sin(math.radians(a)) * 76, r, r, 60 if s > 0 else 120, -60 if s > 0 else 240, 3)) for s in (-1, 1) for r in (34,)]


def _helmet(k: int = 0) -> list:
    """A tall northern helmet with its badge, and a lamp going round."""
    beam = ((-94, 40), (-86, 84)) if k % 2 else ((94, 40), (86, 84))
    return [(0, [[-60, -40], [-54, 10], [-34, 56], [0, 74], [34, 56], [54, 10], [60, -40]]), (0, [[-86, -56], [-60, -40], [60, -40], [86, -56], [-86, -56]]), (0, _arc(0, 82, 9, 9, 0, 360, 4)), (1, [[0, 30], [-8, 12], [-26, 10], [-14, -4], [-18, -22], [0, -12], [18, -22], [14, -4], [26, 10], [8, 12], [0, 30]]),
            *[(2, [[x * 0.72, y * 0.8], [x, y]]) for x, y in beam], (1, [[-58, -28], [58, -28]])]


def _highnote(k: int = 0) -> list:
    """The pigeon reaching for a note a long way up."""
    y = (52, 66)[k % 2]
    return _at(_pigeon(2, legs=True), -30, -30, 0.7) + [(2, _arc(58, y - 30, 13, 9, 0, 360, 6)), (2, [[71, y - 30], [71, y + 30], [94, y + 18]]), (1, [[24, 14], [38, 22]]), (1, [[26, -2], [42, 0]])]


def _lever(k: int = 0) -> list:
    """The points on the line, and the lever thrown over."""
    s = (-1, 1)[k % 2]
    return [(0, [[-60, -96], [-60, 96]]), (0, [[-20, -96], [-20, 96]]), (1, [[-60, -70], [-44, 0], [10, 92]]), (1, [[-20, -70], [-6, -10], [44, 80]]), *[(0, [[-74, y], [-6, y]]) for y in (-84, -48, 60, 88)], (2, [[72, -70], [72 + s * 22, 20]]), (2, _arc(72 + s * 24, 30, 10, 10, 0, 360, 5)), (2, _rect(20, 10, 72, -78))]


def _zones(k: int = 0) -> list:
    """Two clocks that do not agree."""
    out = []
    for x, y, (a, b) in ((-50, 18, ((0, 90), (30, 120))[k % 2]), (50, -18, ((180, 60), (210, 300))[k % 2])):
        tip = lambda d, r: [x + r * math.sin(math.radians(d)), y + r * math.cos(math.radians(d))]                                               # noqa: E731,B023
        out += [(0, _arc(x, y, 46, 46, 0, 360, 12)), (1, [tip(a, 36), [x, y], tip(b, 22)]), (0, [[x, y + 46], [x, y + 60]])]
    return out + [(2, [[-20, 78], [20, 78], [8, 88]]), (2, [[20, -78], [-20, -78], [-8, -88]])]


def _supper(k: int = 0) -> list:
    """The table is taken, so: a fish supper in paper, steaming."""
    w = (8, -8)[k % 2]
    return [(1, [[-90, -10], [-56, -84], [56, -84], [90, -10], [60, 6], [-60, 6], [-90, -10]]), (0, [[-62, 14], [-30, 40], [20, 40], [48, 20], [74, 42], [74, -2], [48, 16], [20, 4], [-30, 4], [-62, 14]]), (0, _arc(-38, 24, 4, 4, 0, 360, 4)), *[(2, [[x, -14], [x + 8, -60]]) for x in (-44, -20, 6, 30)], *[(2, [[x, 54], [x + w, 70], [x - w, 88]]) for x in (-24, 14)]]


def _milestone(k: int = 0) -> list:
    """A milestone in the grass, one line cut into it."""
    return [(0, [[-46, -70], [-46, 40], *_arc(0, 40, 46, 42, 180, 0, 6), [46, 40], [46, -70]]), (1, [[-22, 34], [22, 34]]), (1, [[-10, 16], [0, 28], [0, -20]]), (1, [[-14, -20], [14, -20]]), (2, [[-98, -70], [-84, -50], [-76, -70], [-62, -52], [-54, -70], [54, -70], [62, -52], [76, -70], [84, -50], [98, -70]])]


def _mansion(k: int = 0) -> list:
    """0 the big house on the hill, every window lit; 1 the pigeon has outgrown its loft and wears it as a hat."""
    if k % 2:
        loft = [(1, [[-40, 0], [-40, 40], [0, 66], [40, 40], [40, 0]]), (1, [[-48, 36], [0, 70], [48, 36]]), (1, _arc(0, 26, 11, 11, 0, 360, 6))]
        return _at(_pigeon(0), -14, -20, 0.9) + _at(loft, 20, 34, 0.72, -10) + [(2, [[-60, 60], [-78, 76]]), (2, [[84, 60], [98, 74]])]
    return [(0, [[-94, -70], [-94, 14], [-70, 34], [-46, 14], [-46, 24], [0, 60], [46, 24], [46, 14], [70, 34], [94, 14], [94, -70], [-94, -70]]), (1, [[-12, -70], [-12, -30], [0, -20], [12, -30], [12, -70]]), *[(2, _rect(9, 11, x, y)) for x, y in ((-70, -10), (-70, -44), (70, -10), (70, -44), (-26, 8), (26, 8))], (0, [[24, 42], [24, 70], [36, 70], [36, 34]])]


def _saloon(k: int = 0) -> list:
    """0 a long saloon with its lamp on; 1 the road home, a street lamp either side."""
    if k % 2:
        return [(0, [[-78, -90], [-10, 40]]), (0, [[78, -90], [10, 40]]), *[(1, [[0, y], [0, y + h]]) for y, h in ((-86, 26), (-44, 18), (-12, 12), (12, 8))], (0, [[-98, 40], [98, 40]]), *[(2, [[s * 88, -60], [s * 88, 70], [s * 62, 78], [s * 58, 66]]) for s in (-1, 1)], *[(2, [[s * 44, 40], [s * 44, 78], [s * 32, 82]]) for s in (-1, 1)]]
    return [(0, [[-96, -36], [-96, -6], [-60, 2], [-40, 38], [24, 38], [46, 4], [92, -4], [96, -36], [70, -36]]), (0, [[42, -36], [-42, -36]]), (0, [[-72, -36], [-96, -36]]), (1, _arc(-57, -40, 17, 17, 0, 360, 7)), (1, _arc(56, -40, 17, 17, 0, 360, 7)), (1, [[-48, 4], [-32, 30], [18, 30], [34, 4], [-48, 4]]), (1, [[-8, 30], [-8, 4]]), (2, [[100, 0], [100, 0]][:1] + [[100, 14]]), (2, [[-98, -62], [98, -62]])]


def _boat(k: int = 0) -> list:
    """A narrowboat going into the tunnel: 0 its nose in, 1 light at the other end."""
    mouth = [(0, [[-92, -60], [-92, 10], *_arc(0, 10, 92, 80, 180, 0, 9), [92, 10], [92, -60]]), (2, [[-98, -60], [-60, -52], [-30, -64], [0, -52], [30, -64], [60, -52], [98, -60]])]
    if k % 2:
        return mouth + [(1, _arc(0, 4, 26, 26, -20, 200, 6)), *[(1, [[34 * math.cos(math.radians(a)), 4 + 34 * math.sin(math.radians(a))], [56 * math.cos(math.radians(a)), 4 + 56 * math.sin(math.radians(a))]]) for a in (10, 50, 90, 130, 170)], (1, [[-30, -34], [-24, -8], [24, -8], [30, -34], [-30, -34]])]
    return mouth + [(1, [[-40, -44], [-52, -8], [0, 4], [52, -8], [40, -44], [-40, -44]]), (1, [[-26, 0], [-22, 34], [22, 34], [26, 0]]), (1, _arc(0, 18, 8, 8, 0, 360, 5)), (0, [[0, 4], [0, -44]])]


def _washing(k: int = 0) -> list:
    """Kit day: 0 a shirt and shorts on the line across the street, 1 the machine going round."""
    if k % 2:
        a = 40
        blade = [(2, [[0, 0], [26 * math.cos(math.radians(t)), -14 * 0 + 26 * math.sin(math.radians(t))]]) for t in (a, a + 120, a + 240)]
        return [(0, _rect(70, 88)), (0, [[-70, 52], [70, 52]]), (1, _arc(0, -20, 48, 48, 0, 360, 12)), *_at(blade, 0, -20, 1.3), (1, _arc(-46, 70, 7, 7, 0, 360, 4)), (1, [[0, 70], [50, 70]])]
    b = (0, 9)[0]
    shirt = [(1, [[-22, 40], [-46, 26], [-40, 8], [-26, 14], [-26, -44 + b], [26, -44 + b], [26, 14], [40, 8], [46, 26], [22, 40], [0, 30], [-22, 40]]), (2, [[-26, -6], [26, -6]])]
    return [(0, [[-98, 66], [0, 50], [98, 66]]), (0, [[-98, 92], [-98, -92]]), (0, [[98, 92], [98, -92]])] + _at(shirt, -44, 8, 0.95) + [(1, [[18, 50], [12, 4], [34, 2], [42, 24], [52, 2], [74, 4], [68, 52]]), (2, [[-98, -92], [98, -92]])]


def _table(k: int = 0) -> list:
    """The league table: five rows, and the pigeon next to the second."""
    rows = [(0, [[-92, y], [-92, y + 22], [w, y + 22], [w, y], [-92, y]]) for y, w in ((66, 60), (32, 44))] + [(0, [[-92, y], [w, y]]) for y, w in ((14, 26), (-14, 8), (-42, -10))]
    return rows + _at([(1 if r == 0 else 2, s) for r, s in _pigeon(0, eye=False)], 54, -38, 0.5) + [(1, [[84, 43], [56, 43], [66, 52]]), (1, [[56, 43], [66, 34]])]


def _podium(k: int = 0) -> list:
    """A podium with room for two."""
    small = lambda x, y, f: _at([p for p in _pigeon(0, legs=False, eye=False)], x, y, 0.44, 0, f)                                                         # noqa: E731
    return [(0, [[-84, -88], [-84, -26], [-4, -26], [-4, 0], [84, 0], [84, -88], [-84, -88]]), (0, [[-4, -26], [-4, -88]])] + [(1 if r == 0 else 2, s) for r, s in small(40, 24, True) + small(-46, -2, False)]


def _cabinet(k: int = 0) -> list:
    """Somebody else's trophy cabinet: a cobweb and one ring in the dust."""
    return [(0, _rect(76, 90)), (0, [[-76, -20], [76, -20]]), (0, [[-92, 90], [-76, 100], [76, 100], [92, 90]]), (1, [[-76, 90], [-26, 40]]), (1, [[-76, 34], [-50, 50], [-20, 90]]), (1, [[-76, 60], [-60, 66], [-48, 90]]), (2, _arc(20, 0, 26, 7, 0, 360, 8)), (2, _arc(-10, -78, 30, 8, 0, 360, 8))]


def _one(k: int = 0) -> list:
    """A number one: 0 on a rosette, 1 struck out."""
    one = [(0, [[-16, 22], [4, 40], [4, -34]]), (0, [[-16, -34], [24, -34]])]
    if k % 2:
        return _at(one, 0, 0, 1.9) + [(1, [[-90, -70], [90, 70]]), (1, [[-90, 70], [90, -70]])]
    frill = [[(72 if i % 2 else 56) * math.cos(math.pi * i / 9), 24 + (72 if i % 2 else 56) * math.sin(math.pi * i / 9)] for i in range(19)]
    return _at(one, -2, 24) + [(1, frill), (2, [[-30, -34], [-44, -96], [-22, -80], [-8, -92], [-4, -44]]), (2, [[30, -34], [44, -96], [22, -80], [8, -92], [4, -44]])]


def _sunshower(k: int = 0) -> list:
    """The sun over the rooftops with the rain still coming down."""
    rays = [(1, [[34 * math.cos(math.radians(a)), 34 + 34 * math.sin(math.radians(a))], [60 * math.cos(math.radians(a)), 34 + 60 * math.sin(math.radians(a))]]) for a in range(0 + 15 * (k % 2), 360, 45)]
    return rays + [(1, _arc(0, 34, 25, 25, 0, 360, 8)), (0, [[-98, -90], [-98, -54], [-66, -28], [-34, -54], [-2, -28], [30, -54], [62, -28], [98, -54], [98, -90]]), *[(2, [[x, -8], [x - 8, -26]]) for x in (-84, -44, 46, 86)]]


# --- the town's name -------------------------------------------------------------------------------------------------------------------

def sign(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, bend: float = 0) -> list[list[int]]:
    """Capitals, 2 x width across, the colours taking turns; `bend` lifts the middle of the word that far (an arch)."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out = []
    for i, g in enumerate(g for g in glyphs if g):
        c = sum((p[0] - mid) * k for s in g for p in s) / sum(len(s) for s in g)
        up, lean = bend * (1 - (c / width) ** 2), -2 * bend * c / width ** 2
        out += art.to_points([[[(p[0] - mid) * k + x - lean * p[1] * 0.8, p[1] + y + up + lean * ((p[0] - mid) * k - c)] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def the_name(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time: (points, motion, how)."""
    k %= 5
    if k == 0:          # the board at the station
        board = [[[-334, -92], [-334, 92], [334, 92], [334, -92], [-334, -92]], [[-240, -92], [-240, -300]], [[240, -92], [240, -300]]]
        return sign(NAME, ("white",), 120, 300, room - 9) + _lines(board, "blue"), {11: 110}, "on the board at the station"
    if k == 1:          # a scarf held up in the stand
        scarf = [[[-300, 84], [300, 84]], [[-300, -84], [300, -84]]] + [[[s * 300, y], [s * 334, y - 10]] for s in (-1, 1) for y in (84, 28, -28, -84)]
        return sign(NAME, ("white",), 118, 280, room - 20) + _lines(scarf, "red"), {11: 165}, "on a scarf held up in the stand"
    if k == 2:          # over the mill gates
        gate = [_arc(0, -30, 330, 260, 0, 180, 10), [[-326, -30], [-326, -300]], [[326, -30], [326, -300]], *[[[x, -300], [x, -60]] for x in (-220, -110, 0, 110, 220)], [[-326, -60], [326, -60]]]
        return sign(NAME, ("cyan",), 104, 268, room - 26, 0, 0, 90) + _lines(gate, "white"), {11: 115}, "in iron over the mill gates"
    if k == 3:          # the peak: every colour, under the rainbow
        bow = [(i, _arc(0, -40, 332 - 38 * i, 300 - 38 * i, 12, 168, 8)) for i in range(4)]
        return [p for i, a in bow for p in _lines([a], ("red", "yellow", "green", "purple")[i])] + sign(NAME, SIX, 150, 326, room - 36, 0, -150), {11: 130}, "in every colour, under the rainbow"
    lamp = [[[-330, 120], [330, 120]], [[-330, -120], [330, -120]], *[[[x, 120], [x, 190]] for x in (-220, 0, 220)]]
    return sign(NAME, ("white", "cyan"), 140, 322, room - 10) + _lines(lamp, "red"), {11: 110}, "on the enamel sign, one last time"


# --- the lists: the projector plays the 808 itself --------------------------------------------------------------------------------------

KICKS = (0, .25, 1.5, 1.75, 2.25, 2.5, 3.25, 3.5)         # beats into the bar (.25 only sounds in odd bars; a hat has it in the others)
SNARES = (1, 3)
ONE, THREE = 0.91, 2.91                             # a picture is whole just ahead of its snare, which leaves a list after it the time to land on 2 or on the bar line
HATS = (.5, .75, 1.25, 2.0, 2.75, 3.75)                   # where a list may turn over between hits


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(low, snare, beat: float, beats: float, most: int = 9) -> list[Scene]:
    """The drum part from a beat of the bar on: `low(i)` on the 808 and the hats, `snare(i)` on every snare. With no time to send
    more than `most` steps, the hats go first, from the end."""
    near = lambda h, hits: any(abs((h + beat) % 4 - b) < 0.05 for b in hits)                      # noqa: E731
    hits = sorted({0.0} | {round((b - beat) % 4, 3) for b in (*KICKS, *SNARES, *HATS) if 0.05 < (b - beat) % 4 < beats - 0.1})
    while len(hits) > most:
        hits.remove(next((h for h in reversed(hits[1:]) if near(h, HATS)), hits[-1]))
    return struck(tuple(hits), [snare(i) if near(h, SNARES) else low(i) for i, h in enumerate(hits)], beats)


SWELLS = 26                                    # a row of waves, in the arcs group


def loom(a, b, k):
    """The loom: threads, and the shuttle thrown across."""
    return (lambda i: m.spec((m.BARS, m.STAR4, m.HOURGLASS, m.WEDGES)[(i + k) % 4], color=(a, b)[i % 2], rotate=(64, 40, 0, 20)[i % 4], hmove=(246, 232)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248, hmove=240)


def slates(a, b, k):
    """Rain on slate: slanting strokes driven down the wall."""
    return (lambda i: m.spec((m.BARS, m.STAIRS, m.BARS)[(i + k) % 3], color=(a, b)[i % 3 == 2], vmove=(250, 242)[i % 2], rotate=(54, 48, 46)[i % 3], hmove=(0, 222)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=246)


def stacks(a, b, k):
    """Chimneys shooting up, one more each hit."""
    return (lambda i: m.spec((m.SIDES, m.BARS, m.BOX)[(i + k) % 3], color=(a, b)[i % 2], size=(70, 30, 0)[i % 3], hmove=(242, 228)[i % 2], vmove=238)), lambda i: m.spec(m.WEDGES, color=b, rotate=244, zoom=205)


def cogs(a, b, k):
    """The mill wheels, meshing."""
    return (lambda i: m.spec((m.SAW_RING, m.SUN, m.IRIS)[(i + k) % 3], "arcs", color=(a, b)[i % 2], rotate=(250, 172)[i % 2], hmove=(0, 230)[i % 2], size=(0, 70)[i % 2])), lambda i: m.spec(m.BLADES, color=b, rotate=248)


def lamps(a, b, k):
    """Floodlights: fans swung across the ground."""
    return (lambda i: m.spec((m.FAN5, m.WEDGES, m.Y3)[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(238, 168)[i % 2], hmove=(236, 0)[i % 2], zoom=190)), lambda i: m.spec(m.STAR12, color=b, rotate=246)


def canal(a, b, k):
    """The canal, slopping up the wall."""
    return (lambda i: m.spec(*((SWELLS, "arcs"), (m.RAILS, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=(a, b)[i % 2], vmove=(246, 240)[i % 2], wave=(180, 0)[i % 2], rotate=(64, 56)[i % 2])), lambda i: m.spec(m.WAVY_RING, "arcs", color=b, rotate=248)


def rooftops(a, b, k):
    """Rows of roofs running by."""
    return (lambda i: m.spec((m.ZIGZAG, m.HOURGLASS, m.STAIRS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(252, 244)[i % 2], rotate=(64, 0, 48)[i % 3], size=(0, 40)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=248)


def stand(a, b, k):
    """The stand, arms up: a wall of light rocking side to side."""
    return (lambda i: m.spec((m.BARS, m.HOURGLASS, m.BARS, m.X)[(i + k) % 4], color=(a, b)[i % 2], rotate=(54, 10, 74 % 65, 44)[i % 4], hmove=(238, 246)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=240, zoom=205)


def turnstile(a, b, k):
    """Through the turnstile: crosses, spinning."""
    return (lambda i: m.spec((m.STAR4, m.TREFOIL, m.WEDGES)[(i + k) % 3], color=a, rotate=(248, 170)[i % 2], hmove=(0, 232)[i % 2], size=(0, 50)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=250, zoom=205)


def woodwork(a, b, k):
    """A ball off the post, the bar and the other post."""
    return (lambda i: m.spec(*((m.RING, "arcs"), (m.OCTAGON, "lines"), (m.PENTAGON, "lines"), (m.DASH_RING, "arcs"))[(i + k) % 4], color=(a, b)[i % 2], size=(130, 60, 100, 0)[i % 4], hmove=(248, 236)[i % 2], vmove=(236, 0)[i % 2], rotate=240)), \
        lambda i: m.spec(m.BOX, color=b, zoom=215, rotate=244)


def flock(a, b, k):
    """The whole flock going up at once."""
    return (lambda i: m.spec((m.HOURGLASS, m.SHARDS, m.STAR4)[(i + k) % 3], color=(a, b)[i % 3 == 1], vflip=(220, 0)[i % 2], hmove=(240, 248)[i % 2], vmove=(230, 0)[i % 2], rotate=(64, 0)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=248)


LISTS = {f.__name__: f for f in (loom, slates, stacks, cogs, lamps, canal, rooftops, stand, turnstile, woodwork, flock)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _round(frame: str, color: str) -> list[list[int]]:
    """What stands round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "rain":
        return m.segs([((x, y), (x - 34, y - 88)) for x, y in ((-262, 330), (-300, 40), (-250, -200), (322, 300), (296, 10), (330, -190))], color)
    if frame == "posts":
        return m.posts((-330, 330), color)
    if frame == "rays":
        return m.rays_round(8, color, 270, 335)
    if frame == "corners":
        return m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return []


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.names, self.rainbow, self.swing, self.drawn = table, [], 0, False, False, 0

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

    def draw(self, n: float, beat: float, parts: list, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, size: float = 285,
             frame: str = "", text: str | None = None, look: str = ""):
        """A picture on its line. What stands round it (`frame`) comes along when the wire has room for it. While the drums are in
        (`swing`) it also turns about its upright axis, like a pub sign in the wind; without them it only bends."""
        motion_ = dict(motion_ or {11: 175})
        if self.swing and not text and not {6, 8} & motion_.keys():
            motion_[8] = (172, 184, 166)[self.drawn % 3] + (14 if self.rainbow else 0)
        self.drawn += 1
        points = icons.render(parts, colors, size * (0.88 if frame == "rays" else 1), each=self.rainbow)
        extra = _round(frame, colors[1 % len(colors)])
        if len(points) + len(extra) <= self.room(bar(n, beat)):
            points += extra
        self.pic(n, beat, what, points, motion_, line, look or "picture", text)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (the list needs {seconds + GAP - (at - last.at):.2f} s more)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 1, k: int = 0):
        """One of LISTS, on the drums, with as many steps as there is time to send."""
        low, snare = LISTS[name](a, b, k)
        at, last = bar(n, beat), self.last(bar(n, beat))
        for most in range(9, 1, -1):
            scenes = groove(low, snare, beat, beats, most)
            if self.rainbow:
                scenes = _coloured(scenes, int(2 * n + beat))
            sent = show.program(at, "", scenes).commands
            if last is None or at - show.cue_seconds(sent[:1] if show.is_program(last) else sent) - last.at >= GAP:
                break
        self.play(n, beat, scenes, LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def name(self, n: float, beat: float):
        """The town's name, written another way."""
        points, motion_, how = the_name(self.names, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, None, f"name:{self.names}", NAME)
        self.names += 1

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 1):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the hits."""
        hits = [0, .25, .5, .75, 1, 1.25, 1.5, 1.75]
        hits = tuple(h for h in hits if h < beats - 0.1)
        scenes = struck(hits, [specs[i % len(specs)] for i in range(len(hits))], beats)
        if self.rainbow:
            scenes = _coloured(scenes, n)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + GAP + 0.02), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


BRIGHT = (m.RED, m.GREEN, m.VIOLET, m.CYAN, m.WHITE, m.BLUE)       # the solid colours, neighbours far apart


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour, starting `k` colours along."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": BRIGHT[(i + k) % 6]}) for i, s in enumerate(scenes)]


W, R, V, B, CY = m.WHITE, m.RED, m.VIOLET, m.BLUE, m.CYAN


def _blast(a: int, b: int, k: int = 0) -> list[tuple]:
    """The hits of a drop: the densest stars and wheels, a new one each."""
    every = [m.spec(m.STAR12, color=a, rotate=244), m.spec(m.SAW_RING, "arcs", color=b, rotate=248), m.spec(m.WEDGES, color=a, rotate=236, zoom=205), m.spec(m.STAR8, color=b, rotate=248, hmove=230),
             m.spec(m.SUN, "arcs", color=a, rotate=240), m.spec(m.FAN5, color=b, rotate=246, zoom=200), m.spec(m.SHARDS, color=a, rotate=244)]
    return every[k:] + every[:k]


def _night(s: Score) -> None:
    """Bars 0-3: nothing but a pad. Haze, the station sign, the pigeon asleep; then a floodlight for each shout."""
    s.dark(-1.2, "dark")
    s.haze(0, 0.4, "rolling_swell", ("blue", "cyan"), "mist coming off the canal")
    s.haze(0, 2.4, "beam_sweep", ("cyan", "white"), "one lamp looking down the street")
    s.haze(1, 0.4, "ceiling_and_floor", ("blue", "white"), "the water and the cloud, two sheets")
    s.name(1, 2.0)
    s.haze(2, 0, "searchlights", ("white", "cyan"), "two beams over the rooftops")
    s.draw(2, 2.0, _chimney(1), ("blue", "white", "cyan"), "A pigeon asleep on a chimney pot", None, {11: 120})
    s.haze(3, 0, "light_sheet_sweep", ("cyan",), "a sheet of light goes over, and wakes it")
    flash = []
    for i in range(4):
        flash += [m.spec((m.VLINE, m.VEE, m.FAN5, m.STAR12)[i], color=W, rotate=(64, 64, 236, 244)[i], hmove=(236, 236, 0, 0)[i], zoom=200), m.OFF]
    s.play(3, 2.0, struck((0, .25, .5, .75, 1, 1.25, 1.5, 1.65), flash, 2.1), "Four shouts, four floodlights; dark", "shouts")


def _hook_one(s: Score) -> None:
    """Bars 4-7. Ice: white and sky blue. A picture on each snare, the 808 between."""
    s.swing = True
    scenes = struck((0, .25, .5, .75), _blast(W, CY), 1)
    s.play(4, 0, scenes, "DROP: the beat lands, every floodlight on", "drop")
    s.draw(4, ONE, _links(0), ICE, "Links of a heavy chain", 1, {11: 190}, 300)
    s.beams(4, 2.0, "flock", CY, W)
    s.draw(4, THREE, _pigeon(0, coat=True), ICE, "The pigeon in an ice-blue fur coat", 1, {11: 185}, 300)
    s.beams(5, 0, "loom", W, CY)
    s.draw(5, ONE, _tattoo(0), ICE, "A chest with a tattoo", 2, {8: 158})
    s.beams(5, 2.0, "slates", CY, W)
    s.draw(5, THREE, _marker(0), ICE, "A marker pen, the kind that stays", 2, {11: 200}, 300)
    s.beams(6, 0, "rooftops", W, CY, 1, 1)
    s.draw(6, ONE, _broom(0), ICE, "Shooed off with a broom", 3, {11: 190}, 300)
    s.haze(6, 1.95, "fan_swing", ("cyan", "white"), "a fan of light swung across the ground")
    s.draw(6, THREE, _boot(1), ICE, "A boot to a ball", 3, {11: 195}, 300)
    s.beams(7, 0, "stacks", W, CY)
    s.draw(7, ONE, _buried(0), ICE, "Buried in the snow", 4, {11: 180}, 295)
    s.draw(7, 2.2, _pigeon(2), ICE, "Up again, and bigger", 4, {11: 205}, 230, "rays")
    s.draw(7, 3.3, _arms(0), ("cyan", "white", "white"), "The town's arms: a shield with one chimney", 5, {8: 160}, 285, look="arms:0")


def _verse_one(s: Score) -> None:
    """Bars 8-15. Claret. Then the drums stop."""
    s.swing = True
    s.beams(8, 0.45, "cogs", R, W, 1.0)
    s.builtin(8, 1.45)
    s.draw(9, 0.9, _chimney(0), ("red", "white", "purple"), "The pigeon at the top of the tallest chimney", 7, {11: 170}, 290, "rain")
    s.draw(9, 2.4, _present(1), CLARET, "A present, its lid off", 8, {8: 172}, 280, "corners")
    s.beams(9, 3.5, "loom", R, W, .9, 1)
    s.draw(10, 0.4, _bells(0), ("white", "red", "purple"), "Church bells", 9, {11: 200}, 285)
    s.draw(10, 1.6, _suit(0), ("white", "red", "purple"), "All in white", 10, {8: 168}, 285)
    s.draw(10, 2.9, _suit(1), ("white", "purple", "red"), "Mind the puddle", 10, {11: 200}, 300)
    s.beams(11, 0, "slates", V, W, 1.45)
    s.draw(11, 1.45, _twins(0), ("red", "white", "purple"), "Two brothers, nothing alike", 11, {11: 180}, 290)
    s.draw(11, 2.9, _twins(1), ("red", "white", "purple"), "Round the other way", 11, {11: 195}, 290)
    s.beams(12, 0, "stand", R, W, 1.2)
    s.logo(12, 1.2, "knot_hexagon", ("white", "red"), {8: 185})
    s.draw(12, 2.33, _alarm(0), CLARET, "An alarm clock, going off", 12, {11: 215}, 290)
    s.drop(13, _blast(R, W, 2), "DROP: wide awake")
    s.draw(13, 1.0, _magnet(0), ("red", "white", "white"), "Coins jump to a magnet", 13, {11: 185}, 295)
    s.beams(13, 2.1, "turnstile", R, W, .9)
    s.draw(13, 3.0, _magnet(1), ("white", "red", "purple"), "The pigeon hugs a coin", 13, {11: 190}, 300)
    s.swing = False
    s.haze(14, 0.1, "breathing_cone", ("purple", "red"), "the drums stop: one cone, breathing")
    s.draw(14, 1.4, _barbell(0), ("white", "purple", "red"), "The pigeon lifts a barbell", 14, {11: 180}, 290)
    laugh = [m.spec((m.STAR8, m.STAR12, m.WEDGES)[i // 2], color=(W, R, W)[i // 2], rotate=246, zoom=215) if i % 2 == 0 else m.OFF for i in range(6)]
    s.play(14, 2.85, struck((0, .25, .55, .8, 1.1, 1.4), laugh, 1.7), "Three laughs, three flashes", "shouts")
    s.draw(15, 0.95, _deckchair(0), ("white", "red", "purple"), "Flat on its back in a deckchair", 15, {11: 170}, 295)
    s.draw(15, 2.25, _suitcase(0), CLARET, "A suitcase, thrown open", 16, {11: 185}, 285)


def _verse_one_again(s: Score) -> None:
    """Bars 16-19: the drums are back; sky blue joins the claret."""
    s.swing = True
    s.drop(16, _blast(R, CY, 1), "DROP: full time in the pub", 1.45)
    s.draw(16, 1.45, _pub(0), ("red", "white", "cyan"), "A pub sign, swinging", 17, {11: 185}, 290)
    s.beams(16, 2.6, "woodwork", R, CY, 1.4)
    s.haze(17, 0.02, "scissor_planes", ("red", "cyan"), "two sheets crossing over the stand")
    s.draw(17, 0.95, _mint(0), ("red", "white", "cyan"), "The mill prints money", 18, {11: 175}, 300)
    s.draw(17, 2.0, _mint(1), ("red", "white", "cyan"), "And more of it", 18, {11: 200}, 300)
    s.draw(17, 3.0, _mic(0), ("white", "red", "cyan"), "The microphone hung up", 18, {11: 200}, 300)
    s.beams(18, 0.1, "canal", R, CY, 1.1, 1)
    s.draw(18, 1.2, _asked(0), ("cyan", "white", "red"), "The pigeon has a question", 19, {11: 185}, 290)
    s.draw(18, 2.3, _facts(0), ("white", "cyan", "red"), "It's in the book", 19, {11: 205}, 300)
    s.logo(18, 3.7, "knot_target", ("white", "red"), {6: 180})
    s.draw(19, 1.45, _contract(0), ("white", "cyan", "red"), "A contract, signed", 20, {11: 185}, 290)
    s.draw(19, 2.8, _cup(0), ("cyan", "white", "red"), "The cup comes home", 20, {8: 176}, 285, "rays")
    s.beams(20, 0, "stacks", R, CY, .95, 1)


def _hook_two(s: Score) -> None:
    """Bars 20-23. Sky blue and claret. The coat and the chain in one; the same hook another way round."""
    s.draw(20, 1.15, _pigeon(1, coat=True, chain=True), BOTH, "The coat and the chain", 21, {11: 165}, 300)
    s.drop(21, _blast(CY, R, 3), "DROP: claret and sky blue")
    s.draw(21, ONE, _tattoo(1), BOTH, "The needle at work", 22, {11: 200})
    s.beams(21, 2.0, "loom", R, CY, 1, 2)
    s.draw(21, THREE, _marker(1), ("white", "cyan", "red"), "Ink down a white shirt", 22, {8: 165}, 290)
    s.beams(22, 0, "flock", CY, R, .95, 1)
    s.draw(22, ONE, _photo(0), BOTH, "The team photograph, one cut out", 23, {11: 190}, 300)
    s.beams(22, 2.0, "slates", CY, R, 1, 1)
    s.draw(22, THREE, _photo(1), ("white", "red", "cyan"), "Off, out of the frame", 23, {11: 200}, 300)
    s.beams(23, 0, "cogs", R, CY, 1, 1)
    s.draw(23, ONE, _buried(1), ("white", "cyan", "red"), "Buried in coal", 24, {11: 185}, 295)
    s.draw(23, 2.2, _pigeon(2), ("cyan", "white", "red"), "Up again, bigger still", 24, {11: 210}, 280, "rays")
    s.draw(23, 3.3, _arms(1), ("red", "cyan", "white"), "The arms again: the canal, and a ball", 25, {8: 165}, 290, look="arms:1")


def _verse_two(s: Score) -> None:
    """Bars 24-32. Sky blue at night; a thing for every line."""
    s.beams(24, 0.45, "lamps", CY, W, 1.4, 1)
    s.draw(24, 1.95, _mug(0), SKY, "A mug, too hot to hold", 26, {11: 195}, 285)
    s.draw(24, 3.1, _townclock(0), SKY, "The town clock, on the hour", 26, {8: 172}, 285)
    s.beams(25, 0.2, "woodwork", CY, W, 1.8, 1)
    s.draw(25, 1.95, _cat(0), ("cyan", "blue", "white"), "A cat among the pigeons", 27, {11: 180}, 300)
    s.draw(25, 3.1, _magnify(0), ("white", "cyan", "blue"), "A closer look", 27, {11: 200}, 290)
    s.beams(26, 0.2, "rooftops", B, W, 1.7)
    s.draw(26, 1.95, _phonebox(0), ("red", "white", "cyan"), "A phone box", 28, {8: 170}, 290)
    s.draw(26, 3.1, _handset(0), ("white", "cyan", "red"), "Clicks on the line", 28, {11: 215}, 290)
    s.beams(27, 0.2, "turnstile", CY, W, 1.8, 1)
    s.draw(27, 1.95, _helmet(0), SKY, "A tall helmet", 29, {8: 172}, 290)
    s.draw(27, 3.03, _highnote(0), ("cyan", "blue", "white"), "The note at the very top", 29, {11: 200}, 300)
    s.beams(28, 0.2, "loom", CY, W, 1, 3)
    s.logo(28, 1.32, "knot_diamond", ("white", "cyan"), {8: 190})
    s.draw(28, 2.27, _lever(0), ("white", "blue", "cyan"), "The points, thrown over", 30, {11: 180}, 295)
    s.draw(28, 3.3, _zones(0), SKY, "Two clocks that don't agree", 30, {11: 200}, 300)
    s.beams(29, 0.4, "canal", CY, W, 1.0, 2)
    s.draw(29, 1.4, _supper(0), ("white", "cyan", "blue"), "A fish supper instead", 31, {11: 190}, 295)
    s.draw(29, 2.9, _milestone(0), SKY, "A milestone", 31, {8: 172}, 290, "rain")
    s.beams(30, 0, "stacks", B, W, 1.4, 2)
    s.draw(30, 1.4, _mansion(0), ("white", "cyan", "blue"), "A big house, every window lit", 32, {11: 185}, 300)
    s.draw(30, 2.9, _mansion(1), ("cyan", "white", "blue"), "The old loft doesn't fit any more", 32, {11: 200}, 300)
    s.beams(31, 0, "flock", CY, W, 1.4, 2)
    s.draw(31, 1.4, _saloon(0), ("white", "cyan", "blue"), "A very long car", 33, {11: 190}, 310)
    s.draw(31, 2.8, _saloon(1), ("white", "cyan", "blue"), "The road home", 33, {11: 205}, 300)
    s.beams(32, 0, "slates", CY, W, 1.4, 2)
    s.draw(32, 1.45, _boat(0), SKY, "A narrowboat, into the tunnel", 34, {11: 170}, 290)


def _one_and_two(s: Score) -> None:
    """Bar 33, full drums; bars 34-35, the 808 on its own, in white; bar 36, the hook with nothing under it."""
    s.drop(33, _blast(CY, W, 4), "DROP: out of the tunnel", 1.75)
    s.draw(33, 1.8, _washing(0), ("white", "cyan", "blue"), "Washing day", 35, {11: 205}, 300)
    s.draw(33, 3.0, _washing(1), SKY, "Round it goes", 35, {11: 195}, 285)
    s.swing = False
    s.haze(34, 0.1, "three_planes", ("white",), "the snare has gone: three white sheets")
    s.draw(34, 1.3, _table(0), LAMP, "The league table, the pigeon second", 36, {11: 180}, 300)
    s.draw(34, 2.9, _podium(0), LAMP, "A podium with room for two", 36, {8: 168}, 295)
    s.draw(35, 0.3, _one(0), LAMP, "One", 37, {11: 190}, 290, "rays", "1")
    s.draw(35, 1.7, _cabinet(0), LAMP, "Somebody else's cabinet, a cobweb in it", 38, {8: 170}, 290)
    s.draw(35, 2.8, _one(1), ("white", "red"), "Struck off", 39, {11: 210}, 290, "", "1")
    s.beams(36, 0, "lamps", W, W, .9, 2)
    s.draw(36, 1.15, _pigeon(0, coat=True, chain=True, cap=True), ("white", "cyan", "red"), "Coat, chain and flat cap", 40, {11: 170}, 300)


def _rainbow(s: Score) -> None:
    """Bars 37-43: the peak and the only rainbow. The sun comes out while it is still raining."""
    s.swing = True
    s.rainbow = True
    s.drop(37, _blast(W, W), "DROP: the sun comes out in the rain")
    s.draw(37, ONE, _tattoo(2), SIX, "The whole back tattooed", 41, {11: 210}, 295)
    s.beams(37, 2.0, "lamps", W, W, 1, 0)
    s.rainbow = False
    s.draw(37, THREE, _recoloured(_marker(2)), SIX, "The pen draws a rainbow", 41, {11: 195}, 300)
    s.rainbow = True
    s.beams(38, 0, "flock", W, W, .95, 0)
    s.draw(38, ONE, _broom(2), SIX, "Now the pigeon has the broom", 42, {11: 205}, 300)
    s.beams(38, 2.0, "woodwork", W, W, 1, 0)
    s.draw(38, THREE, _boot(2), SIX, "In off the post", 42, {11: 205}, 310)
    s.beams(39, 0, "cogs", W, W, 1, 2)
    s.draw(39, ONE, _buried(2), SIX, "Buried in confetti", 43, {11: 200}, 300)
    s.draw(39, 2.2, _pigeon(2), SIX, "The biggest yet", 43, {11: 215}, 320, "corners")
    s.draw(39, 3.4, _arms(2), SIX, "The arms, crowned, a pigeon either side", 44, {8: 168}, 310, look="arms:2")
    rise = lambda i: m.spec((m.X, m.STAR4, m.STAR8, m.STAR12)[min(3, i)], color=BRIGHT[i % 6], rotate=(246, 244, 240, 246)[min(3, i)], zoom=215)      # noqa: E731
    s.play(40, 1.0, G.riser(rise, 1.95, 0.3, 0.1), "RISER: two beams, four, eight, twelve", "riser")
    s.drop(41, _blast(W, W, 3), "DROP: nobody rapping now, the whole town dancing", 1.5)
    s.names = 3
    s.name(41, 1.5)
    s.beams(41, 2.9, "stand", W, W, 1.1, 0)
    s.builtin(42, 0)
    s.draw(42, 3.2, _sunshower(0), SIX, "Sun and rain over the rooftops", None, {11: 205}, 310)
    s.beams(43, 0.4, "turnstile", W, W, .9, 0)
    s.logo(43, 1.4, "knot_rainbow", SIX[:2], {8: 195})
    s.draw(43, 2.6, _pigeon(1, coat=True, chain=True, cap=True), SIX, "The pigeon struts, a colour a stroke", None, {8: 192, 11: 150}, 305)
    s.rainbow = False


def _recoloured(parts: list) -> list:
    """The pen white-hot and its four bows in the first four colours (roles count straight into SIX)."""
    pen, bows = parts[:3], parts[3:]
    return [(3, s) for _, s in pen] + [(i if i < 3 else 5, s) for i, s in bows]


def _after(s: Score) -> None:
    """Bars 44-50: haze again. The floodlights go off, the beat comes round once more, the credits; asleep on the chimney."""
    s.swing = False
    s.haze(44, 0.2, "light_sheet_sweep", ("white",), "one sheet of light, and nobody rapping")
    s.haze(44, 1.8, "gateway", ("cyan", "white"), "the players' tunnel")
    s.haze(44, 3.4, "laser_harp", ("cyan",), "the lamps along the canal")
    s.names = 1
    s.name(45, 1.3)
    s.drop(46, _blast(CY, W, 2), "DROP: once more round the ground", 2)
    s.haze(46, 2.0, "fan_swing", ("cyan", "red"), "a fan swung over the stand")
    s.beams(46, 3.3, "lamps", CY, R, 1.7, 0)
    shirt = [(0, [[-30, 86], [-58, 76], [-98, 34], [-74, 10], [-56, 28], [-56, -92], [56, -92], [56, 28], [74, 10], [98, 34], [58, 76], [30, 86], [0, 76], [-30, 86]])]
    s.pic(47, 1.6, "Credit: DRAKE on the back of a shirt", icons.render(shirt, ("red",), 336) + sign("DRAKE", ("white",), 92, 158, 60, 0, 60) + sign("1", ("cyan",), 190, 24, 12, 0, -140), {11: 120}, None, "credit", "DRAKE")
    s.haze(47, 3.2, "scissor_planes", ("cyan", "white"), "blades of light, slower")
    s.beams(48, 0.4, "stand", CY, W, 1.5, 2)
    s.names = 2
    s.name(48, 2.4)
    s.logo(49, 0.1, "knot_halo", ("white", "cyan"), {8: 160})
    s.haze(49, 1.4, "liquid_sky", ("blue", "cyan"), "the mist comes back")
    s.draw(49, 3.0, _chimney(1), ("blue", "white", "cyan"), "Asleep on the chimney, coat on", None, {11: 115}, 290)
    s.names = 4
    s.name(50, 1.2)
    s.dark(bar(END), "dark: the last lamp is out")


PARTS = (_night, _hook_one, _verse_one, _verse_one_again, _hook_two, _verse_two, _one_and_two, _rainbow, _after)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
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
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)      # noqa: E731,B023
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
