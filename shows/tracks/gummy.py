"""GUMMY, BROCKHAMPTON: a gummy bear, a sweet shop, and the bank vault behind it.

    .venv/bin/python -m shows.tracks.gummy             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.gummy --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.gummy --missed    looks there was no room for (should be none)

WHAT WAS MEASURED, on this file (music/gummy.mp3, 261.000 s decoded, the row's own length)
  Tempo    Combs over the kick, the clap and the hats all peak at 160.0, which is the eighth note: the song is 80 BPM. The clap falls on beats
           2 and 4 of a three-second bar and every rapped line is one bar long, so 80 it is, not 160.
  Bar one  0.13 s, so bar n starts at 0.13 + 3 n. Folding bars 6-21 over each other puts the hats at .13, .52, .88, 1.27, 1.64, 2.01, 2.38 and
           2.77 s, eighths to within 15 ms; the bass opens on the first of them in bars 6, 22, 26, 30, 54, 62, 66 and 70.
  Drums    One loop from bar 6 to 77: low hits on beats 0, 1.5, 2.5 and 3.5, claps on 1 and 3, hats between. `groove` plays it: that is where
           the lists here change. The switch at the end has a heavier two-bar bass, the clap still on 1 and 3.
  Holes    The bass stops, and the show with it, at bar 5 beat 1, 25 beat 2, 29 beat 3, 61 beat 2, 65 beat 2 and 77 beat 1. In bar 46 it is held
           back until beat 1.5, and after 77 it does not return until bar 78 beat 1.5 (235.3 s): that is the switch, half as loud again.
  Voice    A verse line starts about half a beat before its bar line and rhymes on beat 3. ONSETS are the page's own line times, checked
           against the voice left over when the loop is taken out (bars 6-77): most sit within 0.2 s of a rise in it. Not certain: the hooks
           and the shouts after bar 78, where a sustained chord covers them, and any word inside a line (a quarter to half a beat).

  bars     what is heard                       what is seen
  0-2      near silence                        an old picture house: searchlights, the credit on a film card, a shop shut for the night
  3-5      a film orchestra, cut off           DROP. The title card, a swirl (built-in); in the silence a dial, and nothing on it
  6-21     verse 1, full drums                 DROP. LIME. The bear, then only its sticky footprints; a jar goes over, a dog, a rocket lolly, a
                                               piggy bank, a split record, a cake, a bear in ice, a nose that grows
  22-29    the hook, and its answer            RASPBERRY. A coin melts, all the bears in one long car, a bubble goes pop; DROP at 26: a cheque torn,
                                               the last tear. The dial clicks on to 31
  30-45    verse 2                             DROP. ORANGE. A crown of brambles, a sunburst (built-in), the stage, joke teeth, then a chase: a lamp on
                                               a roof, a lorry, a poster, the town line, sun. The dial clicks on to 12
  46-61    verse 3, the bass held back         DROP on beat 1.5. GRAPE. A snail, an empty track, rock snaps, a heart in a deposit box, a mirror, a
                                               lobster, a helicopter, one candle, an eye at the keyhole. The dial clicks on to 26
  62-69    the hook twice                      DROPS at 62 and 66. HAZE ONLY, but for the title: the corridor to the vault, and its alarm. RISER
  70-77    the bridge                          DUSK. Chips, the long car at speed, gum, a balloon cut loose, the exit, the low sun, a doughnut and the
                                               car going round one. The whole combination on the dial
  78-84    the switch, the loudest bars        PEAK, THE ONLY RAINBOW. The vault is open, and it is full of bears, not money; the car pulls up
  84-86    a voice alone, one last thud        the credit; the title stretched between two bears

THE LEAD is the bear, pulled tall, squashed, in shades, crowned, in tears, as gummy does.
THE MOTIF is the vault's dial. It only ever clicks in the holes, when the bass stops: 0, 31, 12, 26 (tonight's date), then all three; a ring of
light more each time; and then the door is open. What is behind it is the point of the song's hook: the money melts, the friends stay.
THE TITLE is never sung, so it is the show's own: `the_title(k)`, eight ways, its letters pulled about like gum.
COLOUR: the flavours, one to a section: lime, raspberry, orange, grape. Three at most, but for PEAK to CALM.
WORDS: the page is optional, read at runtime; WORDS lets six plain words through by digest. Pictures and times are the same without it.
Lines about guns, drugs, the police or a named person get sweets, a bubble, a lorry, a candle: never the words. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "GUMMY"
ARTIST = "BROCKHAMPTON"
AUDIO = "music/gummy.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "gummy-lyrics.txt"
DURATION = 261.0

BPM = 80.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.13
END = (86, 2.2)                               # the last thud has rung out here, a second before the file ends
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.9                                # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "the picture house"), (3, "the orchestra"), (6, "verse 1: the shop"), (22, "hook 1: the ride"), (26, "hook 1: small change"), (30, "verse 2: the chase"),
            (46, "verse 3: the vault"), (62, "hook 2: haze"), (70, "bridge: the getaway"), (78.375, "the switch: RAINBOW"), (84.375, "the end card"))
DROPS = (3, 6, 26, 30, 46.375, 62, 66, 78.375)       # in bars; the two fractions are beat 1.5, where the bass really comes back
PEAK, CALM = 78.375, 84.375                   # the rainbow starts on one of these and is over by the other
HAZE_DROPS = (30, 62, 66)                     # a haze sweep among the pictures of the chase; the whole second hook in beams
BUILTINS = {(4, 0.5): ("prog:animation_b:13", 4), (31, 2.4): ("prog:animation_a:39", 3)}       # (a swirl / a sunburst, how many beats)
WORD = TITLE
CODE = ("0", "31", "12", "26")                # the vault's combination, a number at a time: tonight's date
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

FILM, LIME, BERRY, ORANGE, GRAPE, DUSK = ("yellow", "white", "red"), ("green", "white", "yellow"), ("red", "white", "purple"), ("yellow", "red", "white"), ("purple", "green", "white"), ("yellow", "red", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2: the chase' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts ---------------------------------------------------------------

ONSETS = ((5, 3.5), (6, 3.7), (7, 3.5), (8, 3.5), (9, 3.5), (10, 3.3), (11, 3.5), (12, 3.4), (13, 3.4), (14, 3.3), (15, 3.2), (16, 3.3), (17, 3.4), (18, 3.9), (20, 0.0), (20, 3.8),
          (22, 0.2), (22, 3.8), (23, 3.8), (24, 3.9), (26, 0.2), (27, 0.2), (28, 0.0), (29, 0.1),
          (29, 3.8), (30, 3.5), (31, 3.5), (32, 3.5), (33, 3.7), (34, 3.5), (35, 3.5), (36, 3.5), (37, 3.8), (38, 3.7), (39, 3.5), (40, 3.4), (41, 3.5), (42, 3.5), (43, 3.5), (44, 3.6),
          (45, 3.5), (46, 3.2), (47, 3.2), (48, 3.4), (49, 3.4), (50, 3.3), (51, 3.5), (52, 3.2), (53, 1.5), (53, 3.5), (54, 3.3), (55, 3.0), (56, 3.3), (57, 3.5), (58, 1.3), (58, 3.4), (59, 1.4), (59, 3.4), (60, 3.4),
          (61, 3.8), (62, 3.9), (63, 3.6), (64, 3.9), (66, 0.1), (66, 3.9), (67, 3.6), (68, 3.9),
          (70, 0.0), (71, 0.0), (71, 3.8), (73, 0.1), (74, 0.1), (74, 3.8), (76, 0.0), (77, 0.1),
          (78, 1.8), (79, 0.2), (80, 1.5), (81, 0.1), (82, 1.4), (83, 0.2), (84, 1.3))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {0: (-1, "93ce248b8b9c"), 25: (5, "99a7026172d4"), 33: (-1, "b4ce4b23fe50"), 56: (-1, "493162ab86d2"),
         71: (-2, "e596899f114b"), 72: (-1, "0829103205fb")}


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
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only marks the lines that use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange
ARMS = {"down": [[44, -18], [62, -10], [60, 10], [38, 20]], "out": [[40, -12], [78, -2], [76, 16], [38, 20]], "up": [[42, -2], [74, 36], [62, 52], [37, 26]]}


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _heart(x: float, y: float, s: float) -> list:
    return [[x + s * a, y + s * b] for a, b in ((0, -88), (-84, 6), (-86, 50), (-46, 76), (0, 42), (46, 76), (86, 50), (84, 6), (0, -88))]


def _bear(left: str = "down", right: str = "down", face: str = "smile", sx: float = 1, sy: float = 1, x: float = 0, y: float = 0, s: float = 1) -> list:
    """The gummy bear, whole, front on: an arm each side, a face, and pulled to any shape (sx, sy), as gummy goes."""
    side = lambda arm: [[12, -62], [16, -92], [44, -92], [49, -66], [42, -44], *ARMS[arm], [40, 44], [37, 62], [53, 72], [53, 90], [37, 99], [23, 87]]
    body = [[0, -58], *side(right), *[[-a, b] for a, b in reversed(side(left))], [0, -58]]
    out = [(0, body)] + [(1, [[e * 14, 56], [e * 14, 64]]) for e in (-1, 1) if face != "shades"]
    out += {"smile": [(1, _arc(0, 46, 14, 10, 190, 350, 4))], "oh": [(1, _arc(0, 38, 8, 10, 0, 360, 6))], "sad": [(1, _arc(0, 30, 13, 9, 160, 20, 4))], "plain": [],
            "shades": [(1, [[-34, 66], [34, 66], [30, 50], [8, 50], [4, 64], [-4, 64], [-8, 50], [-30, 50], [-34, 66]]), (1, [[-8, 38], [10, 40]])]}[face]
    return [(r, [[x + s * sx * a, y + s * sy * b] for a, b in st]) for r, st in out]


def _cub(x: float = 0, y: float = 0, s: float = 1, up: bool = False) -> list:
    """The bear in few points, for a crowd."""
    arm = [[66, 40], [50, 50]] if up else [[62, -4], [50, 14]]
    side = [[12, -64], [18, -92], [44, -90], [40, -18], *arm, [38, 48], [54, 74], [40, 96], [20, 82]]
    return [[x + s * a, y + s * b] for a, b in [[0, -60], *side, *[[-a, b] for a, b in reversed(side)], [0, -60]]]


def _head(x: float, y: float, s: float) -> list:
    return [[x + s * a, y + s * b] for a, b in ((-32, -32), (-42, 0), (-54, 24), (-40, 46), (-18, 32), (18, 32), (40, 46), (54, 24), (42, 0), (32, -32))]


def _eyes(x: float, y: float, s: float) -> list:
    return [(1, [[x + e * 14 * s, y - 2 * s], [x + e * 14 * s, y + 10 * s]]) for e in (-1, 1)]


def _wheels(xs: tuple, y: float, r: float, role: int = 1) -> list:
    return [(role, _arc(x, y, r, r, 0, 360, 7)) for x in xs]


def _wrapped(x: float, y: float, s: float, turn: float = 0) -> list:
    """One boiled sweet in a twisted wrapper."""
    return _all([(1, _arc(0, 0, 26, 24, 0, 360, 7)), (2, [[-26, 0], [-56, 18], [-56, -18], [-26, 0]]), (2, [[26, 0], [56, 18], [56, -18], [26, 0]])], scale=s, turn=turn, dx=x, dy=y)


def _lead(k: int = 0) -> list:
    """The bear: 0 standing, 1 pulled tall, arms up, 2 squashed flat, 3 in shades, 4 mouth open."""
    return (_bear(), _bear("up", "up", sx=0.72, sy=1.08), _bear("out", "out", sx=1.25, sy=0.7, y=-26), _bear("down", "up", "shades"), _bear("up", "up", "oh"))[k % 5]


def _shop(k: int = 0) -> list:
    """A sweet shop: a striped awning, jars in the window, a door; then the light on and the door open."""
    k %= 2
    out = [(0, [[-92, -88], [-92, 30], [92, 30], [92, -88], [-92, -88]]), (1, [[-100, 30], [-82, 74], [82, 74], [100, 30]]), (1, [[-100, 30], [-75, 16], [-50, 30], [-25, 16], [0, 30], [25, 16], [50, 30], [75, 16], [100, 30]]),
           *[(1, [[x, 30], [x * 0.82, 74]]) for x in (-50, 0, 50)], (0, _rect(46, 32, -32, -24))]
    out += [(2, [[x - 11, -56], [x - 11, -28], [x + 11, -28], [x + 11, -56]]) for x in (-58, -30, -2)]
    return out + ([(0, [[34, -88], [34, -2], [76, -2], [76, -88]]), (2, [[42, -44], [42, -38]])] if not k else [(2, [[34, -88], [34, -2], [58, -14], [58, -98], [34, -88]]), *[(2, _ray(0, 74, d, 14, 28)) for d in (50, 90, 130)]])


def _gumballs(k: int = 0) -> list:
    """A gumball machine: full; then one drops out of it."""
    k %= 2
    out = [(0, _arc(0, 34, 62, 60, -65, 245, 13)), (0, [[-28, -20], [28, -20], [46, -74], [60, -90], [-60, -90], [-46, -74], [-28, -20]]), (0, [[-18, 94], [18, 94]]), (2, _arc(0, -44, 10, 10, 0, 360, 5))]
    balls = ((-30, 10), (2, 2), (34, 12), (-16, 38), (20, 40), (-2, 68)) if not k else ((-32, 8), (0, 6), (32, 14), (-14, 40), (22, 44))
    out += [(1, _arc(x, y, 12, 12, 0, 360, 5)) for x, y in balls]
    return out + ([(1, _arc(78, -78, 14, 14, 0, 360, 6)), (2, [[44, -52], [64, -56]])] if k else [])


def _dial(k: int = 0) -> list:
    """The vault's dial, its pointer a turn further each step."""
    a = (90, 330, 200, 60)[k % 4]
    out = [(0, _arc(0, 0, 92, 92, 0, 360, 18)), (1, _arc(0, 0, 40, 40, 0, 360, 10))] + [(0, _ray(0, 0, 30 * i, 74, 90)) for i in range(12)]
    return out + [(2, [_ray(0, 0, a - 14, 0, 42)[1], _ray(0, 0, a, 0, 70)[1], _ray(0, 0, a + 14, 0, 42)[1]])]


def _paws(k: int = 0) -> list:
    """Sticky footprints going away across the floor, a string of gum behind the last one."""
    out = []
    for i, (x, y) in enumerate(((-66, -70), (-14, -46), (-36, -4), (20, 18), (2, 58), (54, 76))[:(4, 6)[k % 2]]):
        s = 1 - 0.09 * i
        out += [(0, _arc(x, y, 17 * s, 13 * s, 0, 360, 6)), (1, [[x - 14 * s, y + 20 * s], [x, y + 26 * s], [x + 14 * s, y + 20 * s]])]
    return out + [(2, [[-66, -84], [-60, -96], [-20, -98], [-14, -60]])]


def _jar(k: int = 0) -> list:
    """A sweet jar: wobbling; then over, sweets everywhere."""
    k %= 2
    jar = [(0, [[-40, -80], [-46, 34], [-28, 52], [28, 52], [46, 34], [40, -80], [-40, -80]]), (0, _rect(32, 9, 0, 62))]
    if not k:
        return _all(jar + [(1, _arc(x, y, 13, 13, 0, 360, 5)) for x, y in ((-20, -60), (14, -58), (-4, -28), (22, -18), (-20, 6))], turn=-14) + [(2, _arc(0, 0, 90, 90, a, a + 24, 2)) for a in (20, 150)]
    return _all(jar, turn=-104, dx=-32, dy=8, scale=0.84) + _wrapped(52, 18, 0.5, 20) + _wrapped(72, -40, 0.55, -30) + [(1, _arc(x, y, 10, 10, 0, 360, 5)) for x, y in ((24, -72), (88, 66), (-4, -84))]


def _dog(k: int = 0) -> list:
    """A gummy dog, a heart on its collar; then its tail up and its ears flying."""
    k %= 2
    ear = ([-58, 40], [-70, 82])[k]
    out = [(0, [[-20, 34], [-28, 66], ear, [-44, 26], [-70, 20], [-82, 2], [-60, -6], [-34, 0], [-30, -24], [-34, -84], [-14, -84], [-8, -44], [40, -44], [44, -84], [64, -84], [64, -6], [30, 8], [-6, 10], [-20, 34]]),
           (0, [[64, -6], [84, 26], [96, 20]] if not k else [[64, -6], [76, 44], [92, 56]]), (1, [[-38, 40], [-38, 48]]), (2, _heart(-22, -22, 0.2)), (1, [[-32, 4], [-8, 14]])]
    return out + ([(1, _arc(84, 40, r, r, 40, 100, 2)) for r in (26, 36)] if k else [])


def _car_body(s: float = 1, x: float = 0, y: float = 0, turn: float = 0) -> list:
    return _all([(0, [[-96, -24], [-96, 4], [-60, 14], [-34, 44], [30, 44], [58, 14], [96, 4], [96, -24], [-96, -24]]), (2, [[-44, 14], [-26, 34], [24, 34], [42, 14], [-44, 14]]), *_wheels((-54, 54), -28, 18)], scale=s, dx=x, dy=y, turn=turn)


def _yardcar(k: int = 0) -> list:
    """A car behind a garden fence; then up on bricks."""
    if k % 2:
        return _all(_car_body(0.94)[:2], dy=16) + [(1, _rect(17, 9, x, y)) for x in (-52, 52) for y in (-24, -46)] + [(2, [[-100, -58], [100, -58]]), (2, _arc(74, -76, 16, 10, 0, 360, 6))]
    pickets = [(1, [[x - 9, -90], [x - 9, -22], [x, -8], [x + 9, -22], [x + 9, -90]]) for x in (-80, -48, -16, 16, 48, 80)]
    return _all(_car_body(0.9)[:2], dy=30) + pickets + [(1, [[-100, -50], [100, -50]])]


def _rocketlolly(k: int = 0) -> list:
    """An ice lolly shaped like a rocket, on its stick; then it has lift-off."""
    k %= 2
    lolly = [(0, [[-28, -30], [-28, 38], [-14, 74], [0, 88], [14, 74], [28, 38], [28, -30], [-28, -30]]), (1, [[-28, 38], [28, 38]]), (1, [[-28, 4], [28, 4]]), (0, [[-28, -4], [-48, -34], [-28, -30]]), (0, [[28, -4], [48, -34], [28, -30]]), (2, [[-7, -30], [-7, -70], [7, -70], [7, -30]])]
    if not k:
        return lolly + [(2, [[-60, -76], [60, -76]])]
    return _all(lolly, turn=-24, dx=12, dy=16, scale=0.86) + [(1, [[-34, -46], [-44, -84], [-26, -68], [-14, -92], [-6, -56]])] + [(2, [[x, y], [x + 12, y + 26]]) for x, y in ((-80, -20), (-66, 34), (52, -60))]


def _melted(k: int = 0) -> list:
    """A dropped ice lolly on the floor, its puddle growing."""
    r = (60, 88)[k % 2]
    out = [(0, [[-34, 20], [-34, 58], [-20, 78], [20, 78], [34, 58], [34, 20], [22, (0, -14)[k % 2]], [8, 14], [-8, (-18, -34)[k % 2]], [-20, 12], [-34, 20]]), (2, [[-7, 78], [-7, 98], [7, 98], [7, 78]]), (1, _arc(0, -62, r, 20, 0, 360, 12))]
    return _all(out[:2], turn=(8, -8)[k % 2]) + out[2:] + [(2, [[-14, 34], [-14, 58]]), (2, [[12, 34], [12, 58]]), (1, _arc(0, -62, r * 0.5, 9, 200, 340, 4))] + [(0, _arc(x, -34, 4, 6, 0, 360, 4)) for x in ((-8,), (-8, 24))[k % 2]]


def _replay(k: int = 0) -> list:
    """A swirl lollipop with a replay arrow going round it."""
    a = (60, 180)[k % 2]
    tip, back = _ray(0, 14, a + 280, 0, 82)[1], [_ray(0, 14, a + 262, 0, r)[1] for r in (66, 98)]
    return [(0, _arc(0, 14, 54, 54, 0, 360, 12)), (1, [[p[0], 14 + p[1]] for p in icons._coil(2, 4, 44, 14, k * 3)]), (0, [[-5, -40], [-5, -100], [5, -100], [5, -40]]), (2, _arc(0, 14, 82, 82, a, a + 280, 12)), (2, [back[0], tip, back[1]])]


def _chart(k: int = 0) -> list:
    """Sticks of rock, each taller than the last, and an arrow going up; then taller still."""
    grow = (0.8, 1.05)[k % 2]
    out = []
    for i, h in enumerate((36, 66, 102, 150)):
        x, h = -72 + 44 * i, h * grow
        out += [(0, [[x - 13, -88], [x - 13, -88 + h], [x + 13, -88 + h], [x + 13, -88]]), *[(1, [[x - 13, -88 + h * f], [x + 13, -80 + h * f]]) for f in ((0.35, 0.7) if i > 1 else (0.45,))]]
    return out + [(2, [[-90, -20 + 24 * k % 48], [-30, 16], [8, 24], [78, 92]]), (2, [[52, 92], [78, 92], [80, 64]]), (0, [[-98, -88], [92, -88]])]


def _bowcup(k: int = 0) -> list:
    """A tall cup with a straw and a big ribbon bow; then it fizzes over."""
    k %= 2
    out = [(0, [[-48, 40], [-34, -90], [34, -90], [48, 40], [-48, 40]]), (0, _arc(0, 40, 50, 34, 0, 180, 7)), (2, [[4, 60], [18, 98], [44, 98]]), (1, [[0, -22], [-40, 2], [-40, -44], [0, -22], [40, 2], [40, -44], [0, -22]]), (1, [[-6, -28], [-16, -62]]), (1, [[6, -28], [16, -62]])]
    return out + [(2, _arc(x, y, 7, 7, 0, 360, 5)) for x, y in (((-70, 50), (-62, 82), (72, 58), (-30, 92)) if k else ((-24, 56), (18, 54)))]


def _piggy(k: int = 0) -> list:
    """A piggy bank; then in pieces, coins flying."""
    k %= 2
    if not k:
        return [(0, _arc(-4, 0, 66, 48, 0, 360, 14)), (0, _rect(10, 14, 66, -2)), (0, [[24, 42], [40, 66], [50, 32]]), (1, [[34, 14], [34, 22]]), *[(0, [[x - 9, -44], [x - 9, -72], [x + 9, -72], [x + 9, -44]]) for x in (-34, 28)], (1, [[-26, 50], [4, 52]]), (2, _arc(-10, 78, 16, 16, 0, 360, 7)), (1, [[-70, 6], [-88, 14], [-80, 24], [-94, 30]])]
    left = [(0, [[-14, 48], [-54, 36], [-70, 0], [-56, -34], [-20, -48], [-4, -20], [-24, 4], [-2, 26], [-14, 48]])]
    right = [(0, [[14, 48], [48, 38], [62, 6], [78, 6], [78, -20], [58, -22], [22, -48], [0, -22], [18, 2], [2, 24], [14, 48]]), (1, [[40, 12], [40, 20]])]
    return _all(left, dx=-16, dy=-22, turn=16) + _all(right, dx=16, dy=-22, turn=-14) + [(2, _arc(x, y, 13, 13, 0, 360, 6)) for x, y in ((0, 46), (-38, 70), (40, 68), (2, 88))]


def _record(k: int = 0) -> list:
    """A record with a crack in it; then in two halves."""
    if not k % 2:
        return [(0, _arc(0, 0, 90, 90, 0, 360, 18)), (0, _arc(0, 0, 62, 62, 20, 160, 7)), (0, _arc(0, 0, 62, 62, 200, 340, 7)), (1, _arc(0, 0, 28, 28, 0, 360, 9)), (2, [[90, 0], [66, 12], [52, -6], [34, 4]])]
    half = [(0, [[-10, 0], [-26, 0], *_arc(0, 0, 88, 88, 180, 0, 9), [28, 0], [16, 14], [2, -4], [-10, 0]]), (0, _arc(0, 0, 60, 60, 165, 20, 6)), (1, _arc(0, 0, 32, 32, 170, 10, 5))]
    return _all(half, turn=10, dy=16, dx=-4) + _all(half, turn=194, dy=-14, dx=6) + [(2, [[x, y], [x + 8, y + 10]]) for x, y in ((-98, -14), (92, 6))]


def _capbear(k: int = 0) -> list:
    """A bear in a flat cap on back to front, sulking; then turned the other way."""
    s = (1, -1)[k % 2]
    return _bear("down", "down", "sad", y=-8, s=0.94) + [(2, [[-34, 70], [-28, 90], [28, 90], [34, 70], [-34, 70]]), (2, [[s * 34, 70], [s * 64, 66], [s * 60, 76], [s * 32, 80]]), (1, [[s * 70, 20], [s * 82, 30], [s * 74, 40], [s * 88, 50]])]


def _twenty(k: int = 0) -> list:
    """A birthday cake with a 2 and a 0 for candles; then blown out."""
    k %= 2
    out = [(0, [[-70, -84], [-70, -16], [70, -16], [70, -84], [-70, -84]]), (1, [[-70, -34], [-52, -50], [-35, -34], [-17, -50], [0, -34], [17, -50], [35, -34], [52, -50], [70, -34]]), (0, [[-96, -88], [96, -88]]),
           (2, [[-42, 30], [-36, 44], [-20, 44], [-14, 30], [-42, -10], [-12, -10]]), (2, _arc(28, 17, 15, 27, 0, 360, 9))]
    return out + [(1, [[x, 56], [x - 9, 68], [x, 90], [x + 9, 68], [x, 56]] if not k else [[x, 56], [x + 8, 68], [x - 6, 80], [x + 6, 94]]) for x in (-26, 28)]


def _icebear(k: int = 0) -> list:
    """The bear in a block of ice; then a corner has melted and it is waving."""
    k %= 2
    cube = [(2, [[-72, -92], [-72, 62], [40, 62], [40, -92], [-72, -92]]), (2, [[-72, 62], [-40, 90], [72, 90], [40, 62]]), (2, [[72, 90], [72, -64], [40, -92]])]
    bear = _bear("down", ("down", "up")[k], ("plain", "smile")[k], x=-16, y=-16, s=0.62)
    return bear + (cube if not k else [(2, [[40, -20], [40, -92], [-72, -92], [-72, 62], [-30, 62]]), (2, [[-72, 62], [-40, 90], [0, 90]]), (1, [[52, -30], [56, -42], [48, -42], [52, -30]]), (1, [[62, 0], [66, -12], [58, -12], [62, 0]])])


def _dummy(k: int = 0) -> list:
    """A baby's dummy made of sugar; then swinging on its ribbon."""
    d = [(0, _arc(0, 48, 28, 32, -50, 230, 9)), (0, [[-18, 22], [-14, 6], [14, 6], [18, 22]]), (1, [[-64, 6], [-54, -14], [54, -14], [64, 6], [-64, 6]]), (2, _arc(0, -44, 30, 30, 90, 450, 10)), (2, _arc(0, -44, 18, 18, 90, 450, 8))]
    return d if not k % 2 else _all(d, turn=26, dx=8, scale=0.94) + [(1, [[38, -64], [70, -74], [84, -40], [98, -60]])]


def _cactus(k: int = 0) -> list:
    """A cactus out west and a boiled-sweet star; then the star is on top of it."""
    k %= 2
    out = [(0, [[-16, -78], [-16, -24], [-46, -24], [-56, -10], [-56, 24], [-36, 24], [-36, -4], [-16, -4], [-16, 46], [0, 60], [16, 46], [16, -14], [36, -14], [36, 14], [56, 14], [56, -22], [46, -34], [16, -34], [16, -78]]), (1, [[-98, -78], [98, -78]]), (1, [[0, -60], [0, 30]])]
    x, y, r = ((66, 66, 26), (0, 82, 22))[k]
    return out + [(2, [_ray(x, y, 90 + 36 * i, 0, r * (1, 0.45)[i % 2])[1] for i in range(11)])] + [(1, [[a, -90], [a + 18, -90]]) for a in (-70, 40)]


def _drum(k: int = 0) -> list:
    """A toy drum and two sticks, one down, then the other."""
    k %= 2
    out = [(0, _arc(0, 14, 68, 20, 0, 360, 12)), (0, [[-68, 14], [-68, -60], [-34, -78], [0, -82], [34, -78], [68, -60], [68, 14]]), (1, [[-68, -56], [-44, -6], [-22, -76], [0, -8], [22, -76], [44, -6], [68, -56]])]
    for s in (-1, 1):
        low = (s < 0) == (k == 0)
        x, y = s * 24, 22 if low else 56
        out += [(2, [[x, y], [s * 82, y + 42]]), (2, _arc(x, y, 6, 6, 0, 360, 4))]
    return out + [(1, _ray((-24, 24)[k], 22, d, 16, 34)) for d in (70, 110)]


def _slate(k: int = 0) -> list:
    """A school blackboard with an apple by it; then two apples, and the letters underlined."""
    k %= 2
    out = [(0, _rect(84, 50, 0, 32)), (0, [[-50, -18], [-66, -90]]), (0, [[50, -18], [66, -90]]), (1, [[-62, 14], [-50, 56], [-38, 14]]), (1, [[-57, 30], [-43, 30]]),
           (1, [[-16, 14], [-16, 56], [4, 52], [4, 40], [-16, 36], [8, 32], [8, 18], [-16, 14]]), (1, _arc(48, 35, 17, 21, 50, 310, 6))]
    apple = [[0, -46], [-14, -40], [-24, -52], [-18, -78], [0, -84], [18, -78], [24, -52], [14, -40], [0, -46]]
    return out + ([(2, apple), (2, [[0, -46], [6, -32]])] if not k else [(2, [[a + d, b] for a, b in apple]) for d in (-28, 28)] + [(1, [[-62, -4], [62, -4]])])


def _fib(k: int = 0) -> list:
    """The bear telling a story, its nose growing; then longer, with a leaf on it."""
    end = (56, 98)[k % 2]
    out = [(r, st) for r, st in _bear("down", "out", "plain", x=-30, y=-6, s=0.92)] + [(2, [[-26, 48], [end, 54], [end, 42], [-26, 38]]), (1, _arc(-30, 26, 9, 5, 180, 360, 3))]
    return out + ([(0, [[74, 54], [70, 76], [88, 84], [84, 64], [74, 54]])] if k % 2 else [])


def _coin(k: int = 0) -> list:
    """A chocolate coin; then it melts away."""
    if k % 2:
        return [(0, [[-60, 22], [-48, 62], [0, 82], [48, 62], [60, 22], [54, -20], [40, -44], [34, -14], [22, -58], [8, -28], [-8, -70], [-22, -24], [-38, -48], [-52, -16], [-60, 22]]), (1, _arc(0, 24, 38, 38, -20, 200, 9)), (2, [[14, 40], [-12, 42], [-14, 26], [12, 20], [12, 2], [-16, 4]]), (2, [[0, 52], [0, -8]]), (0, _arc(0, -88, 74, 9, 0, 360, 10))]
    return [(0, _arc(0, 0, 80, 80, 0, 360, 18)), (1, _arc(0, 0, 62, 62, 0, 360, 14)), (2, [[24, 26], [8, 36], [-20, 30], [-22, 10], [22, -8], [22, -28], [-6, -36], [-26, -24]]), (2, [[0, 50], [0, -50]])]


def _limo(k: int = 0) -> list:
    """A stretch limousine with bears out of the roof; then higher, at speed."""
    k %= 2
    out = [(0, [[-100, -36], [-100, -6], [-84, 0], [-68, 22], [58, 22], [74, 0], [100, -8], [100, -36], [-100, -36]]), (2, [[-60, 2], [-48, 14], [40, 14], [54, 2], [-60, 2]]), *_wheels((-68, 66), -38, 14)]
    out += [(1, _head(x, 38 + (0, 11)[k], 0.44)) for x in (-44, -4, 36)]
    return out + ([(2, _ray(102, -14, 10, 0, 20))] if not k else [(2, [[-122, y], [-106, y]]) for y in (-6, -28)])


def _bearbag(k: int = 0) -> list:
    """A paper bag with bears looking over the top; then climbing out."""
    k %= 2
    y = (34, 52)[k]
    out = [(0, [[-60, 20], [-50, 8], [-40, 20], [-30, 8], [-20, 20], [-10, 8], [0, 20], [10, 8], [20, 20], [30, 8], [40, 20], [50, 8], [60, 20], [54, -92], [-54, -92], [-60, 20]]), (2, _heart(0, -42, 0.24)),
           (1, _head(-28, y, 0.62)), (1, _head(30, y + 6, 0.62)), *_eyes(-28, y, 0.62), *_eyes(30, y + 6, 0.62)]
    return out + ([(1, [[-62, 26], [-78, 66]]), (1, [[64, 26], [80, 70]])] if k else [])


def _bubblegum(k: int = 0) -> list:
    """The bear blows a bubble; then it goes pop."""
    if k % 2:
        burst = [_ray(24, 34, 22.5 * i, 0, (70, 38)[i % 2])[1] for i in range(17)]
        return [(2, burst), *_all(_bear("out", "out", "plain")[:1], scale=0.5, dx=-50, dy=-46), *[(1, _ray(24, 34, d, 78, 96)) for d in (20, 65, 110, 155)]]
    return _bear("down", "down", "plain", x=-34, y=-6, s=0.9) + [(2, _arc(40, 40, 46, 46, 180, 540, 13)), (2, [[-24, 34], [-6, 40]]), (1, _arc(40, 40, 32, 32, 40, 80, 3))]


def _uphill(k: int = 0) -> list:
    """The bear pushing a huge gumball up a slope; then it is nearly squashed under it."""
    k %= 2
    slope = [(2, [[-100, -92], [100, -40]])]
    bear = _bear("out", "out", ("plain", "oh")[k], sx=(1, 1.2)[k], sy=(1, 0.72)[k], x=-56, y=(-34, -50)[k], s=0.5)
    ball = (30, 8, 58) if not k else (14, 12, 64)
    return slope + bear + [(1, _arc(*ball[:2], ball[2], ball[2], 0, 360, 13)), (1, _arc(*ball[:2], ball[2] * 0.7, ball[2] * 0.7, 40, 90, 3))] + ([(2, [[84, 40], [98, 60]]), (2, [[74, 62], [84, 82]])] if k else [])


def _tears(k: int = 0) -> list:
    """The bear in tears; then the last one falls and it dries its eyes."""
    k %= 2
    drop = lambda x, y, s: (2, [[x, y + 14 * s], [x - 8 * s, y - 2 * s], [x, y - 10 * s], [x + 8 * s, y - 2 * s], [x, y + 14 * s]])           # noqa: E731
    return _bear("down", ("down", "up")[k], ("sad", "smile")[k], s=0.96) + ([drop(-60, 44, 1), drop(60, 44, 1), drop(-74, 10, 1.2), drop(74, 14, 1.2)] if not k else [drop(-66, -40, 1.6)])


def _cheque(k: int = 0) -> list:
    """A cheque; then torn in two."""
    sig = [[14, -20], [26, -8], [34, -26], [46, -8], [56, -24], [72, -16]]
    if not k % 2:
        return [(0, _rect(92, 50)), (1, [[-76, 26], [-14, 26]]), (1, [[-76, 6], [36, 6]]), (2, _rect(20, 9, 60, 26)), (2, sig), (1, [[10, -32], [78, -32]]), (1, [[-76, -26], [-44, -26]])]
    left = [(0, [[-8, 50], [-92, 50], [-92, -50], [-14, -50], [-2, -22], [-16, 2], [0, 24], [-8, 50]]), (1, [[-76, 26], [-20, 26]]), (1, [[-76, 4], [-30, 4]])]
    right = [(0, [[8, 50], [92, 50], [92, -50], [2, -50], [14, -22], [0, 2], [16, 24], [8, 50]]), (2, sig), (2, _rect(18, 9, 62, 26))]
    return _all(left, turn=14, dx=-8, dy=-6, scale=0.92) + _all(right, turn=-12, dx=10, dy=-4, scale=0.92)


def _crowned(k: int = 0) -> list:
    """The bear in a paper crown wound with brambles; then its arms up, the berries out."""
    k %= 2
    thorns = [[-36, 66], [-24, 76], [-14, 64], [0, 76], [14, 64], [24, 76], [36, 66]]
    out = _bear(*(("down", "down"), ("up", "up"))[k], ("smile", "oh")[k], y=-16, s=0.9) + [(2, [[-34, 64], [-40, 96], [-18, 82], [0, 98], [18, 82], [40, 96], [34, 64]]), (1, thorns)]
    return out + ([(1, _arc(x, y, 6, 6, 0, 360, 4)) for x, y in ((-62, 82), (64, 84))] if k else [])


def _bulb(k: int = 0) -> list:
    """A light bulb with a bear in it, off; then on."""
    k %= 2
    out = [(0, [[-20, -50], [-24, -26], [-52, 4], [-58, 38], [-40, 70], [0, 84], [40, 70], [58, 38], [52, 4], [24, -26], [20, -50], [-20, -50]]), (0, [[-20, -50], [-18, -74], [18, -74], [20, -50]]), (0, [[-18, -62], [18, -62]]), (0, [[-8, -84], [8, -84]]), (1, _cub(0, 24, 0.4, bool(k)))]
    return out + ([(2, _ray(0, 26, d, 74, 98)) for d in (-10, 20, 50, 130, 160, 190)] if k else [])


def _stage(k: int = 0) -> list:
    """Curtains, a spotlight, the bear at a microphone; then its arms go up."""
    k %= 2
    out = [(0, [[-100, 84], [-60, 80], [-74, 10], [-100, -40]]), (0, [[100, 84], [60, 80], [74, 10], [100, -40]]), (0, [[-100, 88], [100, 88]]), (0, [[-100, -84], [100, -84]]), (2, [[-14, 84], [-52, -72], [52, -72], [14, 84]])]
    return out + _bear("up" if k else "down", "up", "smile", y=-26, s=0.5) + ([(1, [[34, -72], [34, 0]]), (1, _arc(34, 6, 6, 6, 0, 360, 5))] if not k else [(1, _ray(0, 40, d, 0, 14)) for d in (45, 90, 135)])


def _necklace(k: int = 0) -> list:
    """A necklace of round sweets with a heart on it; then with a bear on it."""
    out = [(0, [[-70, 90], [-66, 40], [-40, 0], [0, -18], [40, 0], [66, 40], [70, 90]])]
    out += [(1, _arc(s * x, y, 11, 11, 0, 360, 5)) for x, y in ((68, 58), (40, 2)) for s in (-1, 1)]
    return out + ([(2, _heart(0, -56, 0.4)), (0, [[0, -18], [0, -38]])] if not k % 2 else [(2, _cub(0, -58, 0.42)), (0, [[0, -18], [0, -24]]), *[(2, _ray(0, -56, d, 44, 58)) for d in (20, 160)]])


def _padlock(k: int = 0) -> list:
    """A padlock with one eye open; then two eyes, looking the other way."""
    k %= 2
    out = [(0, _rect(56, 44, 0, -40)), (0, [[-36, 4], [-36, 40], [-24, 68], [0, 78], [24, 68], [36, 40], [36, 4]]), (0, [[-20, 4], [-20, 38], [0, 56], [20, 38], [20, 4]])]
    for x in ((0,), (-24, 24))[k]:
        out += [(1, [[x - 22, -34], [x, -18], [x + 22, -34], [x, -50], [x - 22, -34]]), (2, _arc(x + (7, -7)[k], -34, 6, 7, 0, 360, 5))]
    return out + [(1, [[-14, -68], [14, -68]])]


def _teeth(k: int = 0) -> list:
    """Wind-up joke-shop teeth on little feet: shut, then wide open."""
    gap = (4, 26)[k % 2]
    out = [(0, [[-66, gap], [-70, gap + 24], [-44, gap + 46], [0, gap + 54], [44, gap + 46], [70, gap + 24], [66, gap], [-66, gap]]), (0, [[-66, -gap], [-64, -gap - 26], [0, -gap - 40], [64, -gap - 26], [66, -gap], [-66, -gap]])]
    out += [(1, [[x, gap], [x, gap + 20]]) for x in (-40, -14, 14, 40)] + [(1, [[x, -gap], [x, -gap - 16]]) for x in (-40, -14, 14, 40)]
    return out + [(2, [[x, -gap - 36], [x, -86], [x - 18, -86]]) for x in (-22, 26)] + [(2, [[70, 0], [84, 0]]), (2, _rect(7, 14, 91, 0) if k % 2 else _rect(9, 4, 91, 0))]


def _house(k: int = 0) -> list:
    """A gingerbread house, iced; then its lights on and a key to it."""
    k %= 2
    out = [(0, [[-64, -88], [-64, 6], [64, 6], [64, -88], [-64, -88]]), (1, [[-84, 2], [0, 88], [84, 2], [66, -10], [48, 4], [30, -10], [12, 4], [-6, -10], [-24, 4], [-44, -10], [-62, 4], [-84, 2]]), (0, [[-16, -88], [-16, -48], [0, -36], [16, -48], [16, -88]]), (2, _rect(11, 11, -40, -34)), (2, _rect(11, 11, 40, -34)), (2, _arc(0, 34, 12, 12, 0, 360, 6))]
    return out if not k else out[:-1] + [(2, _arc(0, 48, 11, 11, 0, 360, 6)), (2, [[0, 37], [0, 8]]), (2, [[0, 12], [10, 12]]), (2, [[0, 20], [10, 20]])]


def _zipbag(k: int = 0) -> list:
    """A purse of sweets with a zip across it: shut; then open."""
    k %= 2
    bag = [(0, [[-88, 26], [-94, -60], [-74, -82], [74, -82], [94, -60], [88, 26]])]
    if not k:
        return bag + [(1, [[-88 + 16 * i, 26 + (8 if i % 2 else -4)] for i in range(12)]), (2, [[78, 26], [92, 10], [100, -14], [84, -10], [78, 26]]), (0, [[-60, 38], [-40, 84], [40, 84], [60, 38]]), (2, _heart(0, -34, 0.3))]
    return bag + [(1, [[-88, 26], [-50, 48], [0, 56], [50, 48], [88, 26], [50, 6], [0, -2], [-50, 6], [-88, 26]])] + _wrapped(-34, 78, 0.5, 25) + _wrapped(38, 80, 0.5, -30) + [(2, _arc(0, 30, 13, 13, 0, 360, 6))]


def _scales(k: int = 0) -> list:
    """Shop scales with sweets in the pan: light; then heavy, the needle right round."""
    k %= 2
    y = (46, 34)[k]
    out = [(0, [[-50, -90], [-36, 4], [36, 4], [50, -90], [-50, -90]]), (0, _arc(0, -40, 28, 28, 0, 360, 10)), (2, _ray(0, -40, (130, 20)[k], 0, 22)), (0, [[-84, y], [-64, y - 18], [64, y - 18], [84, y], [-84, y]]), (0, [[0, y - 18], [0, 4]])]
    return out + _wrapped(0, y + 16, 0.55) + ([] if not k else _wrapped(-44, y + 18, 0.5, 30) + [(1, _arc(4, y + 42, 12, 12, 0, 360, 5))])


def _onfilm(k: int = 0) -> list:
    """A film camera on its stand; then the bear in its frame, recording."""
    if k % 2:
        return _bear("down", "up", "shades", y=-4, s=0.72) + [(2, [[s * 92, t * 60], [s * 92, t * 86], [s * 62, t * 86]]) for s in (-1, 1) for t in (-1, 1)] + [(1, _arc(-72, 66, 7, 7, 0, 360, 5))]
    return [(0, _rect(50, 30, -10, 10)), (1, [[40, 18], [80, 38], [80, -18], [40, 2]]), (0, _arc(-38, 62, 22, 22, 0, 360, 8)), (0, _arc(12, 62, 22, 22, 0, 360, 8)), (2, [[-10, -20], [-50, -92]]), (2, [[-10, -20], [30, -92]]), (2, [[-10, -20], [-10, -80]]), (1, _arc(-30, 12, 6, 6, 0, 360, 5))]


def _chase(k: int = 0) -> list:
    """The bear's car and the one behind it, its lamp flashing; then closer, the lamp the other way."""
    k %= 2
    small = lambda x, y: _all(_car_body()[:1] + [(1, _arc(a, -28, 20, 20, 0, 360, 5)) for a in (-54, 54)], scale=0.46, dx=x, dy=y)                                # noqa: E731
    x = (-54, -44)[k]
    lamp = [(2, [[x - 6, 6], [x - 4, 18], [x + 4, 18], [x + 6, 6]])] + [(2, _ray(x, 16, d, 14, 34)) for d in ((130, 160), (50, 20))[k]]
    return small(x, -14) + lamp + small(54, (-8, 2)[k]) + [(1, _head(52, (30, 40)[k], 0.44)), (1, [[-100, -44], [100, -44]]), *[(2, [[a + 14 * k, -62], [a + 26 + 14 * k, -62]]) for a in (-60, 20)]]


def _truck(k: int = 0) -> list:
    """A sweet lorry with a lollipop on its side; then leaning on its horn."""
    k %= 2
    out = [(0, [[-98, -46], [-98, 62], [34, 62], [34, -46], [-98, -46]]), (0, [[34, 32], [66, 32], [92, -2], [96, -46], [34, -46]]), (2, [[46, 22], [62, 22], [78, -2], [46, -2], [46, 22]]), *_wheels((-62, 58), -54, 19), (1, _arc(-34, 20, 26, 26, 0, 360, 9)), (1, [[-34, -6], [-34, -38]]), (2, [[p[0] - 34, p[1] + 20] for p in icons._coil(1.3, 3, 18, 7)])]
    return out + ([(2, _arc(92, 14, r, r, -30, 50, 3)) for r in (16, 28)] if k else [])


def _wanted(k: int = 0) -> list:
    """A poster with the bear's face on it; then a corner has come loose."""
    k %= 2
    paper = [[-62, -92], [-62, 92], [62, 92], [62, -92], [-62, -92]] if not k else [[-62, -92], [-62, 92], [30, 92], [62, 58], [62, -92], [-62, -92]]
    out = [(0, paper), (1, _head(0, 2, 1.0) + [_head(0, 2, 1.0)[0]]), *_eyes(0, 4, 1.0), (1, _arc(0, -12, 10, 6, 180, 360, 3)), (2, [[-44, 72], [(44, 18)[k], 72]]), (2, [[-44, 60], [(44, 34)[k], 60]]), (2, [[-40, -56], [40, -56]]), (2, [[-24, -72], [24, -72]])]
    return out + ([(0, [[30, 92], [28, 60], [62, 58]])] if k else [(2, [[0, 86], [0, 80]])])


def _border(k: int = 0) -> list:
    """A road out of town past a sign, footprints on it; then further along."""
    k %= 2
    out = [(0, [[-90, -92], [-8, 24]]), (0, [[70, -92], [10, 24]]), (0, [[-100, 24], [100, 24]]), *[(2, [[-8 + 3 * i, -84 + 36 * i + 14 * k], [-6 + 3 * i, -66 + 34 * i + 12 * k]]) for i in range(3)], (1, [[60, -16], [60, 44]]), (1, _rect(32, 18, 60, 62)), (1, [[42, 62], [78, 62], [66, 72], [78, 62], [66, 52]])]
    return out + [(1, _cub((-30, -12)[k], (-40, -6)[k], (0.36, 0.24)[k])), (2, _arc(-50, 24, 20, 20, 180, 0, 6))]


def _sunny(k: int = 0) -> list:
    """The bear in shades with the sun over its shoulder; then its arms up, the sun higher."""
    k %= 2
    return _bear("down", ("down", "up")[k], "shades", x=-20, y=-14, s=0.84) + [(2, _arc(62, (52, 66)[k], 22, 22, 0, 360, 9)), *[(2, _ray(62, (52, 66)[k], d + 15 * k, 28, 42)) for d in range(0, 360, 60)]]


def _fizz(k: int = 0) -> list:
    """A shaken can; then it goes off."""
    k %= 2
    can = [(0, [[-34, -76], [-34, 44], [-24, 58], [24, 58], [34, 44], [34, -76], [-34, -76]]), (0, [[-34, 40], [34, 40]]), (1, _heart(0, -18, 0.28))]
    if not k:
        return _all(can, turn=12) + [(2, _arc(0, -10, r, r, a, a + 30, 2)) for a in (-12, 160) for r in (64, 82)]
    return _all(can, dy=-18, scale=0.8) + [(2, [[0, 30], [-8, 58], [-40, 88], [-70, 74]]), (2, [[0, 30], [8, 60], [40, 90], [72, 72]]), (2, [[0, 30], [0, 96]]), *[(1, _arc(x, y, 7, 7, 0, 360, 5)) for x, y in ((-60, 40), (62, 40), (-22, 78), (24, 74))]]


def _snail(k: int = 0) -> list:
    """A snail with a liquorice wheel for a shell; then half an inch further."""
    k %= 2
    d = (-6, 8)[k]
    return [(0, _arc(-12 + d, 2, 52, 52, -60, 250, 13)), (1, [[p[0] - 12 + d, p[1] + 2] for p in icons._coil(2.2, 4, 40, 16, k)]), (0, [[-86 + d, -58], [-30 + d, -46], [36 + d, -44], [52 + d, -8], [48 + d, 20], [64 + d, 34], [80 + d, 22], [82 + d, -8], [70 + d, -50], [52 + d, -62], [-86 + d, -58]]), (0, [[58 + d, 32], [(48, 56)[k] + d, 62]]), (0, [[72 + d, 30], [(84, 78)[k] + d, 60]]), (2, [[-100, -70], [100, -70]]), (2, [[-100, -58], [(-92, -76)[k], -58]])]


def _lanes(k: int = 0) -> list:
    """A running track in perspective, a single bear on it; then further ahead."""
    k %= 2
    out = [(0, [[x, -92], [x * 0.2, 60]]) for x in (-100, -36, 36, 100)] + [(2, [[-20, 60], [20, 60]]), (2, [[-28, 72], [-28, 94], [28, 94], [28, 72]])]
    return out + _bear(("up", "down")[k], ("down", "up")[k], "plain", y=(-34, -4)[k], s=(0.52, 0.4)[k]) + [(2, [[s * 60, -60], [s * 52, -36]]) for s in (-1, 1)]


def _brothers(k: int = 0) -> list:
    """Three bears in a row; then their arms up."""
    k %= 2
    return [(0, _cub(-62, -8, 0.56, bool(k))), (1, _cub(0, (4, 16)[k], 0.66, bool(k))), (2, _cub(62, -8, 0.56, bool(k)))] + ([(1, [[-90, -72], [90, -72]])] if not k else [])


def _rock(k: int = 0) -> list:
    """A stick of seaside rock; then snapped, a crumb falling."""
    k %= 2
    half = lambda s: [(0, [[s * 6, 16], [s * 92, 16], [s * 100, 0], [s * 92, -16], [s * 6, -16], [s * 14, -4], [s * 2, 4], [s * 6, 16]]), *[(1, [[s * x, 16], [s * (x + 10), -16]]) for x in (28, 50, 72)]]        # noqa: E731
    if k:
        return _all(half(-1), turn=22, dy=6, dx=-6) + _all(half(1), turn=-22, dy=6, dx=6) + [(2, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((0, -26), (-12, -52), (10, -74))]
    return _all([(0, [[-92, 16], [92, 16], [100, 0], [92, -16], [-92, -16], [-100, 0], [-92, 16]]), *[(1, [[x, 16], [x + 14, -16]]) for x in range(-80, 80, 26)]], turn=24) + [(2, [[-6, 34], [2, 50], [-8, 62]])]


def _zen(k: int = 0) -> list:
    """The bear sitting with its legs crossed, seven sweets floating in a line over it; then higher, humming."""
    k %= 2
    y = (-8, 10)[k]
    body = [[-70, -58], [-40, -78], [40, -78], [70, -58], [38, -48], [34, -6], [60, -34], [50, -44], [34, -20], [32, 24], [42, 40], [32, 54], [16, 48], [-16, 48], [-32, 54], [-42, 40], [-32, 24], [-34, -20], [-50, -44], [-60, -34], [-34, -6], [-38, -48], [-70, -58]]
    return [(0, [[a, b + y] for a, b in body]), *[(1, [[s * 18, 24 + y], [s * 7, 24 + y]]) for s in (-1, 1)], (1, _arc(0, 12 + y, 8, 5, 180, 360, 3)), *[(2, _arc(_ray(0, y, d, 0, 86)[1][0], _ray(0, y, d, 0, 82)[1][1], 5, 5, 0, 360, 4)) for d in (30, 60, 90, 120, 150)]] + ([(2, _arc(0, -92, 40, 6, 0, 360, 8))] if k else [(2, [[-84, -92], [84, -92]])])


def _locker(k: int = 0) -> list:
    """A row of deposit boxes; then one is open and a heart is in it."""
    k %= 2
    out = [(0, _rect(92, 80)), (0, [[-31, -80], [-31, 80]]), (0, [[31, -80], [31, 80]]), (0, [[-92, 27], [-31, 27]]), (0, [[-92, -27], [92, -27]]), (0, [[31, 27], [92, 27]])]
    knobs = [(1, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((-46, 54), (-46, 0), (78, 0), (0, -54), (78, 54))]
    if not k:
        return out + knobs + [(2, _heart(0, 26, 0.2))]
    return out + knobs[:4] + [(2, _heart(0, 26, 0.36)), (1, [[31, 80], [58, 92], [58, -12], [31, -27]])]


def _mirror(k: int = 0) -> list:
    """The bear at a mirror; then the one in the mirror waves first."""
    k %= 2
    return [(0, _cub(-56, -14, 0.62)), (2, _arc(46, 6, 48, 80, 0, 360, 13)), (2, [[20, -68], [6, -94], [86, -94], [72, -68]]), (1, _cub(46, 6, 0.54, bool(k))), *([(1, [[40, 32], [40, 38]]), (1, [[52, 32], [52, 38]])] if k else [])]


def _brush(k: int = 0) -> list:
    """A tooth with something stuck to it, and a brush; then the brush across, the tooth shining."""
    k %= 2
    tooth = [(0, [[-46, 50], [-22, 58], [0, 48], [22, 58], [46, 50], [54, 20], [40, -20], [32, -66], [18, -70], [8, -30], [-8, -30], [-18, -70], [-32, -66], [-40, -20], [-54, 20], [-46, 50]])]
    brush = [(1, [[-90, 0], [30, 0], [30, 12], [90, 12], [90, -2], [30, -12], [-90, -12], [-90, 0]]), (2, [[36, 12], [36, 30], [84, 30], [84, 12]]), (2, [[60, 12], [60, 30]])]
    if not k:
        return _all(tooth, dx=20, dy=14) + _all(brush, turn=60, dx=-62, dy=-10, scale=0.74) + [(2, _arc(x, y, 8, 7, 0, 360, 5)) for x, y in ((8, 40), (40, 24))]
    return _all(tooth, dy=-14) + _all(brush, turn=-6, dx=-14, dy=24, scale=0.9) + [(2, [[70, y - 14], [70, y + 14]]) for y in (72,)] + [(2, [[56, 72], [84, 72]]), (1, _ray(-60, 70, 120, 0, 24))]


def _plaque(k: int = 0) -> list:
    """A gold disc in a frame; then two of them, one tipped."""
    k %= 2
    one = [(0, _rect(56, 74)), (1, _arc(0, 16, 42, 42, 0, 360, 14)), (1, _arc(0, 16, 13, 13, 0, 360, 6)), (2, _rect(26, 9, 0, -52))]
    return one + [(2, _arc(0, 16, 30, 30, a, a + 40, 3)) for a in (30, 210)] if not k else _all(one, scale=0.76, dx=-42, turn=8, dy=8) + _all(one, scale=0.76, dx=46, turn=-10, dy=-8)


def _lobster(k: int = 0) -> list:
    """A lobster: claws open; then shut."""
    k %= 2
    out = [(0, [[-18, 34], [-24, 0], [-14, -44], [0, -58], [14, -44], [24, 0], [18, 34], [0, 48], [-18, 34]]), (0, [[0, -58], [-24, -90], [0, -80], [24, -90], [0, -58]]), (1, [[-20, -8], [20, -8]]), (1, [[-16, -30], [16, -30]])]
    for s in (-1, 1):
        claw = [[s * 40, 58], [s * 26, 80], [s * 40, 98], [s * (54, 50)[k], 78], [s * (76, 58)[k], 94], [s * 72, 66], [s * 40, 58]]
        out += [(0, [[s * 18, 24], [s * 48, 34], [s * 54, 60]]), (2, claw), (1, [[s * 6, 46], [s * 16, 84]]), *[(0, [[s * 22, y], [s * 48, y - 4], [s * 58, y - 20]]) for y in (4, -18)]]
    return out


def _chopper(k: int = 0) -> list:
    """A helicopter, its blades one way and then the other."""
    k %= 2
    r = (90, 34)[k]
    return _all([(0, [[-14, 30], [-44, 18], [-56, -10], [-40, -34], [22, -34], [40, -8], [94, 6], [94, 18], [36, 22], [10, 32], [-14, 30]]), (1, [[-20, 26], [-20, -4], [-54, -4]]), (0, [[-46, -56], [36, -56]]), (0, [[-24, -34], [-28, -56]]), (0, [[12, -34], [16, -56]]), (0, [[-4, 32], [-4, 50]]),
                 (2, [[-4 - r, 50 - (0, 10)[k]], [-4 + r, 50 + (0, 10)[k]]]), (2, _ray(94, 12, (40, 130)[k], -20, 20)), (2, _ray(94, 12, (130, 40)[k], -10, 10)), (1, _head(-30, 4, 0.3))], turn=(-6, 6)[k])


def _listen(k: int = 0) -> list:
    """A stethoscope round a heart; then the heart answers."""
    k %= 2
    out = [(0, [[-62, 90], [-60, 40], [-34, 16], [-34, -20], [-20, -62], [16, -74], [44, -58], [52, -30]]), (0, [[-6, 90], [-8, 40], [-34, 16]]), (1, [[-72, 92], [-56, 92]]), (1, [[-14, 92], [2, 92]]), (0, _arc(52, -12, 18, 18, 0, 360, 8))]
    return out + [(2, _heart(48, 46, (0.36, 0.46)[k]))] + ([(1, _arc(48, 46, r, r, 50, 90, 2)) for r in (48, 60)] if k else [(1, _arc(52, -12, 8, 8, 0, 360, 5))])


def _scholar(k: int = 0) -> list:
    """The bear in a scholar's flat cap with a book; then with a thought."""
    k %= 2
    out = _bear("down", "down", "smile", x=-10, y=-20, s=0.86) + [(2, [[-72, 66], [-10, 86], [52, 66], [-10, 48], [-72, 66]]), (2, [[52, 66], [56, 34]])]
    return out + ([(1, [[-34, -46], [-10, -52], [14, -46], [14, -18], [-10, -24], [-34, -18], [-34, -46]]), (1, [[-10, -52], [-10, -24]])] if not k else [(1, _arc(76, 72, 20, 16, 0, 360, 8)), (1, _arc(56, 44, 5, 5, 0, 360, 4))])


def _signs(k: int = 0) -> list:
    """A signpost pointing every way at once; then all of them turned round."""
    s = (1, -1)[k % 2]
    out = [(0, [[-5, -92], [-5, 92], [5, 92], [5, -92]]), (0, [[-40, -92], [40, -92]])]
    for i, (y, d) in enumerate(((62, 1), (24, -1), (-14, 1))):
        d *= s
        out.append((1 + i % 2, [[d * 8, y - 14], [d * 8, y + 14], [d * 66, y + 14], [d * 88, y], [d * 66, y - 14], [d * 8, y - 14]]))
    return out + [(0, _arc(s * -46, -72, 14, 10, 0, 360, 6))]


def _candle(k: int = 0) -> list:
    """One candle; its flame leans the other way."""
    d = (-8, 8)[k % 2]
    return [(0, [[-22, -84], [-22, 10], [22, 10], [22, -84], [-22, -84]]), (0, [[0, 10], [0, 26]]), (1, [[0, 24], [-18, 44], [d, 92], [18, 44], [0, 24]]), (2, [[0, 32], [-6, 44], [d * 0.4, 62], [6, 44], [0, 32]]), (2, _arc(0, -88, 62, 10, 0, 360, 10)), *[(1, _ray(0, 50, a, 46, 64)) for a in ((20, 90, 160), (0, 45, 135, 180))[k % 2]]]


def _globe(k: int = 0) -> list:
    """The world on a sweet stick, then it has turned."""
    w = (26, 48)[k % 2]
    return [(0, _arc(0, 20, 66, 66, 0, 360, 16)), (1, _arc(0, 20, w, 66, 0, 360, 12)), (1, [[-66, 20], [66, 20]]), (1, [[-56, 54], [56, 54]]), (1, [[-56, -14], [56, -14]]), (2, [[-6, -46], [-6, -98], [6, -98], [6, -46]])]


def _idea(k: int = 0) -> list:
    """The bear with an idea over its head; then a bigger one."""
    k %= 2
    x, y, r = 58, (58, 60)[k], (18, 25)[k]
    return _bear("down", ("down", "up")[k], ("plain", "oh")[k], x=-24, y=-14, s=0.86) + [(2, _arc(x, y, r, r, -60, 240, 8)), (2, [[x - r * 0.5, y - r * 0.86], [x - r * 0.4, y - r * 1.4], [x + r * 0.4, y - r * 1.4], [x + r * 0.5, y - r * 0.86]]), *[(1, _ray(x, y, d, r + 6, r + 16)) for d in ((30, 90, 150) if not k else (0, 45, 90, 135))]]


def _keyhole(k: int = 0) -> list:
    """A keyhole with an eye at it, looking one way, then the other."""
    x = (-10, 10)[k % 2]
    return [(0, _arc(0, 34, 52, 52, -58, 238, 13) + [[-44, -90], [44, -90], [28, -10]]), (1, [[-40, 34], [-16, 52], [16, 52], [40, 34], [16, 16], [-16, 16], [-40, 34]]), (2, _arc(x, 34, 12, 14, 0, 360, 8)), (0, _rect(74, 98)[:0] or [[-78, 98], [78, 98]]), (0, [[-78, -98], [78, -98]])]


def _surf(k: int = 0) -> list:
    """A cup with two handles; then the wave that takes it."""
    if k % 2:
        return [(0, [[-100, -70], [-70, 0], [-20, 50], [34, 58], [70, 30], [66, 2], [46, -4], [36, 12], [44, 26]]), (0, [[-20, -70], [-2, -20], [20, 0], [38, -2]]), (1, [[-100, -84], [-60, -74], [-20, -84], [20, -74], [60, -84], [100, -74]]), *_all(_surf(0)[:3], scale=0.34, dx=-42, dy=64, turn=24)]
    return [(0, [[-44, 78], [-38, 20], [-14, -8], [-10, -48], [-34, -66], [34, -66], [10, -48], [14, -8], [38, 20], [44, 78], [-44, 78]]), (1, [[-44, 62], [-74, 58], [-68, 22], [-38, 16]]), (1, [[44, 62], [74, 58], [68, 22], [38, 16]]), (2, [_ray(0, 42, 90 + 36 * i, 0, 18 * (1, 0.45)[i % 2])[1] for i in range(11)]), (1, _rect(44, 10, 0, -78))]


def _chips(k: int = 0) -> list:
    """Two stacks of chips; then one more on each."""
    out = []
    for x, n in ((-40, 3 + k % 2), (42, 2 + k % 2)):
        out += [(0, _arc(x, -60 + 26 * n, 36, 13, 0, 360, 8)), (0, [[x - 36, -60 + 26 * n], [x - 36, -72]]), (0, [[x + 36, -60 + 26 * n], [x + 36, -72]]), *[(1, _arc(x, -60 + 26 * i, 36, 13, 180, 360, 4)) for i in range(n)]]
    return out + [(2, _arc((0, 30)[k % 2], (72, 84)[k % 2], 24, 10, 0, 360, 6))]


def _stuck(k: int = 0) -> list:
    """The bear with a foot stuck in gum; then pulled long, the gum stretching."""
    k %= 2
    out = _bear("up", "up", ("sad", "oh")[k], sx=(0.8, 0.66)[k], sy=(0.8, 0.94)[k], y=(6, 12)[k])
    return out + [(2, _arc(0, -88, (56, 72)[k], 10, 0, 360, 9)), *[(2, [[x, (-68, -74)[k]], [x * 0.7, -80], [x * 1.3, -86]]) for x in ((-26, 26) if not k else (-30, -14, 14, 30))]]


def _tube(k: int = 0) -> list:
    """An underground train coming out of its tunnel; then nearer, lamps on."""
    s = (0.62, 0.92)[k % 2]
    out = [(0, [[-96, -88], [-96, 20], [-60, 74], [0, 94], [60, 74], [96, 20], [96, -88]])]
    train = [(1, [[-60, -80], [-64, 20], [-40, 60], [40, 60], [64, 20], [60, -80], [-60, -80]]), (2, [[-48, 4], [-32, 42], [-6, 42], [-6, 4], [-48, 4]]), (2, [[48, 4], [32, 42], [6, 42], [6, 4], [48, 4]]), (2, _arc(-40, -44, 9, 9, 0, 360, 5)), (2, _arc(40, -44, 9, 9, 0, 360, 5))]
    return out + _all(train, scale=s, dy=-88 + 80 * s) + [(0, [[-20, -88], [-60, -100]]), (0, [[20, -88], [60, -100]])]


def _balloon(k: int = 0) -> list:
    """A bear under a gum balloon with a weight on its foot; then the string is cut and it goes up."""
    k %= 2
    y = (0, 22)[k]
    out = [(1, _arc(0, 50 + y, 36, 38, -90, 270, 11)), (2, [[0, 12 + y], [0, -6 + y]]), (0, _cub(0, -34 + y, 0.34, True))]
    if not k:
        return out + [(2, [[4, -66], [10, -76]]), (0, [[-14, -98], [-6, -76], [26, -76], [34, -98], [-14, -98]]), (2, [[10, -84], [10, -92]]), *[(1, [[x, 50], [x, 26], [x - 6, 34]]) for x in (-66, 66)]]
    return out + [(0, [[-14, -98], [-6, -78], [26, -78], [34, -98], [-14, -98]]), (2, [[8, -78], [2, -62], [12, -54]]), *[(1, [[x, 20], [x, 60], [x - 8, 48]]) for x in (-66, 66)], *[(2, [[s * 22, -40], [s * 34, -56]]) for s in (-1, 1)]]


def _exit(k: int = 0) -> list:
    """An exit sign over the road; then it is behind."""
    k %= 2
    x = (0, -30)[k]
    out = [(0, _rect(80, 34, x * 0.6, 50)), (1, [[x - 50, 50], [x + 20, 50]]), (1, [[x - 4, 70], [x + 22, 50], [x - 4, 30]]), (0, [[x - 48, 16], [x - 48, -30]]), (0, [[x + 48, 16], [x + 48, -30]])]
    return out + _all(_car_body()[:2] + _wheels((-54, 54), -28, 20), scale=(0.46, 0.56)[k], dx=(-46, 44)[k], dy=-52) + ([(2, [[-96, y], [-30, y]]) for y in (-44, -62)] if k else [(2, [[-100, -76], [100, -76]])])


def _dusk(k: int = 0) -> list:
    """A road that swerves into a low sun; then it swerves the other way, the sun lower."""
    k %= 2
    s = (1, -1)[k]
    y = (10, 2)[k]
    at = [(-96 + (y + 96) * i / 7, 1 - i / 7) for i in range(8)]
    edge = lambda side: [[s * 46 * math.sin(5.2 * u) * u + side * (4 + 48 * u), h] for h, u in at]                                    # noqa: E731
    mid = edge(0)
    return [(0, edge(-1)), (0, edge(1)), (1, [mid[1], mid[2]]), (1, [mid[3], mid[4]]), (1, [[-100, y], [100, y]]), (2, _arc(0, y, 44, 44 - 6 * k, 180, 0, 9)), *[(2, _ray(0, y, d, 54, 84)) for d in (20, 48, 76, 104, 132, 160)]]


def _jet(k: int = 0) -> list:
    """A little jet with a bear in every window; then climbing, a loop behind it."""
    k %= 2
    jet = [(0, [[-88, 6], [-98, 46], [-76, 46], [-54, 16], [54, 16], [88, 2], [94, -8], [80, -18], [-70, -18], [-88, 6]]), (0, [[-6, -6], [-36, -52], [-14, -52], [30, -6]]), *[(1, _arc(x, 4, 7, 7, 0, 360, 5)) for x in (-34, -10, 14, 38)], (2, [[60, 14], [66, 2], [86, 2]])]
    return _all(jet, turn=(6, 26)[k], scale=(0.98, 0.8)[k], dx=(0, 14)[k], dy=(0, 16)[k]) + ([(2, _arc(-56, -52, 26, 22, 60, 380, 9))] if k else [(2, [[-100, y], [-70, y]]) for y in (-40, -56)])


def _doughnut(k: int = 0) -> list:
    """A ring doughnut, iced, with sprinkles; then the car going round it instead."""
    k %= 2
    ice = [[(58 + (10 if i % 2 else -4)) * math.cos(math.pi * i / 8), 6 + (58 + (10 if i % 2 else -4)) * 0.92 * math.sin(math.pi * i / 8)] for i in range(17)]
    out = [(0, _arc(0, 0, 90, 84, 0, 360, 16)), (0, _arc(0, 6, 24, 20, 0, 360, 8))]
    if not k:
        return out + [(1, ice), *[(2, _ray(_ray(0, 6, d, 0, 42)[1][0], _ray(0, 6, d, 0, 40)[1][1], d * 2.3, -7, 7)) for d in (20, 80, 140, 200, 260, 320)]]
    return [(0, _arc(0, -6, 66, 60, 30, 330, 13)), (0, _arc(0, -6, 48, 42, 50, 310, 10)), (0, _arc(0, -6, 18, 15, 0, 360, 7))] + _all(_car_body()[:1] + _wheels((-54, 54), -28, 20), scale=0.42, turn=68, dx=66, dy=4)


def _vault(k: int = 0) -> list:
    """The vault door, shut; then open, and the bears come out."""
    k %= 2
    if not k:
        return [(0, _arc(0, 0, 94, 94, 0, 360, 18)), (0, _arc(0, 0, 74, 74, 0, 360, 14)), (1, _arc(0, 0, 24, 24, 0, 360, 8)), *[(1, _ray(0, 0, d, 24, 52)) for d in range(0, 360, 72)], *[(2, _ray(0, 0, d, 76, 92)) for d in range(20, 360, 60)]]
    return [(0, _arc(-22, 0, 76, 88, 40, 320, 13)), (0, [[36, 57], [72, 84], [98, 60], [98, -60], [72, -84], [36, -57]]), (0, [[72, 84], [72, -84]]), (1, _cub(-46, -34, 0.44, True)), (2, _cub(4, -18, 0.5, True))]


MINE = {"gum_bear": (_lead, 5, {11: 150}, "the gummy bear: standing, pulled tall, squashed, in shades, astonished", 3, {"playful", "face"}),
        "sweet_shop": (_shop, 2, {8: 160}, "a sweet shop, shut and then lit", 2, {"food", "story"}),
        "gumball_machine": (_gumballs, 2, {11: 150}, "a gumball machine, one dropping out", 3, {"food", "playful"}),
        "vault_dial": (_dial, 4, {6: 150}, "the dial of a vault, its pointer going round", 3, {"story"}),
        "sticky_steps": (_paws, 2, {11: 150}, "sticky footprints going away", 2, {"story", "playful"}),
        "tipped_jar": (_jar, 2, {11: 160}, "a sweet jar wobbling, then spilt", 3, {"food"}),
        "gummy_dog": (_dog, 2, {8: 165}, "a dog with a heart on its collar", 3, {"animal", "love"}),
        "fenced_car": (_yardcar, 2, {11: 140}, "a car behind a fence, then on bricks", 2, {"story"}),
        "rocket_lolly": (_rocketlolly, 2, {11: 160}, "a rocket ice lolly, then lift-off", 4, {"food", "playful"}),
        "melted_lolly": (_melted, 2, {11: 150}, "a dropped lolly and its puddle", 2, {"food"}),
        "replay_lolly": (_replay, 2, {6: 150}, "a swirl lollipop, a replay arrow round it", 3, {"food", "music"}),
        "rock_chart": (_chart, 2, {11: 140}, "sticks of rock going up like a chart", 3, {"story"}),
        "ribbon_cup": (_bowcup, 2, {8: 165}, "a cup with a ribbon bow and a straw", 2, {"food", "party"}),
        "piggy_burst": (_piggy, 2, {11: 160}, "a piggy bank, then in pieces", 4, {"playful"}),
        "split_record": (_record, 2, {11: 160}, "a record with a crack, then in halves", 3, {"music"}),
        "cap_bear": (_capbear, 2, {8: 160}, "a sulky bear in a cap", 2, {"face"}),
        "twenty_cake": (_twenty, 2, {11: 150}, "a cake with a 2 and a 0 on it", 3, {"party", "food"}),
        "iced_bear": (_icebear, 2, {11: 140}, "a bear in a block of ice, thawing", 2, {"weather", "playful"}),
        "sugar_dummy": (_dummy, 2, {8: 165}, "a baby's dummy made of sugar", 2, {"food", "playful"}),
        "star_cactus": (_cactus, 2, {8: 165}, "a cactus and a star", 2, {"travel"}),
        "toy_drum": (_drum, 2, {11: 160}, "a toy drum, one stick and then the other", 3, {"music"}),
        "abc_slate": (_slate, 2, {11: 140}, "a school blackboard and an apple", 2, {"story"}),
        "fibbing_bear": (_fib, 2, {11: 140}, "a bear whose nose is growing", 2, {"face", "playful"}),
        "choc_coin": (_coin, 2, {11: 165}, "a chocolate coin, then melting", 3, {"food"}),
        "bear_limo": (_limo, 2, {11: 150}, "a stretch limousine full of bears", 4, {"party", "travel"}),
        "bear_bag": (_bearbag, 2, {8: 165}, "a paper bag of bears, climbing out", 3, {"food", "playful"}),
        "bubble_pop": (_bubblegum, 2, {11: 170}, "a bear blowing a gum bubble, then pop", 4, {"playful"}),
        "uphill_gumball": (_uphill, 2, {11: 140}, "a bear pushing a huge gumball uphill", 3, {"story"}),
        "tearful_bear": (_tears, 2, {11: 150}, "a bear in tears, then the last one", 2, {"face"}),
        "torn_cheque": (_cheque, 2, {11: 160}, "a cheque, then torn in two", 3, {"story"}),
        "bramble_crown": (_crowned, 2, {8: 170}, "a bear in a paper crown and brambles", 3, {"face"}),
        "bear_bulb": (_bulb, 2, {8: 170}, "a light bulb with a bear in it", 3, {"playful"}),
        "bear_stage": (_stage, 2, {11: 140}, "a bear on a stage under a spotlight", 3, {"music", "party"}),
        "sweet_necklace": (_necklace, 2, {11: 170}, "a necklace of sweets", 2, {"fashion", "food"}),
        "eyed_padlock": (_padlock, 2, {11: 150}, "a padlock with eyes", 2, {"story"}),
        "joke_teeth": (_teeth, 2, {11: 190}, "wind-up teeth chattering", 4, {"playful"}),
        "ginger_house": (_house, 2, {8: 165}, "a gingerbread house, then its key", 2, {"food", "story"}),
        "zip_purse": (_zipbag, 2, {11: 150}, "a zipped purse of sweets, then open", 3, {"food"}),
        "sweet_scales": (_scales, 2, {11: 150}, "shop scales with sweets in the pan", 2, {"food"}),
        "bear_on_film": (_onfilm, 2, {11: 140}, "a film camera, then the bear in frame", 3, {"story"}),
        "bear_chase": (_chase, 2, {11: 180}, "two cars, a lamp flashing on the one behind", 4, {"travel"}),
        "sweet_lorry": (_truck, 2, {11: 170}, "a sweet lorry on its horn", 4, {"travel", "food"}),
        "bear_poster": (_wanted, 2, {8: 165}, "a poster with the bear's face", 2, {"story"}),
        "town_limit": (_border, 2, {11: 140}, "a road out of town and a bear on it", 2, {"travel"}),
        "sunny_bear": (_sunny, 2, {11: 160}, "the bear in shades under the sun", 3, {"weather", "face"}),
        "shaken_can": (_fizz, 2, {11: 180}, "a shaken can, then it goes off", 4, {"party"}),
        "wheel_snail": (_snail, 2, {11: 130}, "a snail with a liquorice wheel for a shell", 1, {"animal", "playful"}),
        "own_lane": (_lanes, 2, {11: 140}, "a running track with a single bear on it", 3, {"sport"}),
        "bear_brothers": (_brothers, 2, {11: 160}, "three bears in a row, then arms up", 3, {"party"}),
        "snapped_rock": (_rock, 2, {11: 150}, "a stick of seaside rock, then snapped", 3, {"food"}),
        "zen_bear": (_zen, 2, {11: 130}, "a bear sitting cross-legged under a row of sweets", 1, {"calm"}),
        "boxed_heart": (_locker, 2, {11: 130}, "deposit boxes, a heart in one", 2, {"love", "story"}),
        "mirror_bear": (_mirror, 2, {11: 140}, "a bear at a mirror, whose reflection waves", 2, {"story"}),
        "brushed_tooth": (_brush, 2, {11: 170}, "a tooth and a brush, then shining", 3, {"playful"}),
        "gold_plaque": (_plaque, 2, {8: 170}, "a gold disc in a frame, then two", 3, {"music"}),
        "red_lobster_claws": (_lobster, 2, {11: 170}, "a lobster snapping", 4, {"animal", "food"}),
        "bear_chopper": (_chopper, 2, {11: 150}, "a helicopter with a bear at the stick", 4, {"travel"}),
        "heart_listener": (_listen, 2, {11: 150}, "a stethoscope and a heart that answers", 2, {"love"}),
        "scholar_bear": (_scholar, 2, {8: 165}, "a bear in a scholar's flat cap, then with a thought", 2, {"face"}),
        "every_way_post": (_signs, 2, {8: 160}, "a signpost pointing every way", 2, {"travel"}),
        "one_candle": (_candle, 2, {11: 120}, "one candle, its flame leaning", 1, {"calm"}),
        "globe_lolly": (_globe, 2, {8: 175}, "the world on a stick", 2, {"travel"}),
        "idea_bear": (_idea, 2, {11: 150}, "a bear with an idea", 3, {"face"}),
        "keyhole_eye": (_keyhole, 2, {11: 140}, "an eye at a keyhole, looking about", 3, {"story"}),
        "cup_and_wave": (_surf, 2, {11: 170}, "a cup, then the wave that takes it", 4, {"sport", "story"}),
        "chip_stacks": (_chips, 2, {11: 150}, "stacks of chips, one more on each", 3, {"party"}),
        "gum_stuck_bear": (_stuck, 2, {11: 150}, "a bear with its feet stuck in gum", 3, {"playful"}),
        "tube_train": (_tube, 2, {11: 150}, "an underground train coming out of its tunnel", 4, {"travel"}),
        "gum_balloon": (_balloon, 2, {11: 160}, "a bear under a gum balloon, then cut loose", 3, {"playful"}),
        "exit_board": (_exit, 2, {11: 180}, "an exit sign over the road, then behind", 4, {"travel"}),
        "dusk_road": (_dusk, 2, {11: 160}, "a road bending into a low sun", 3, {"weather", "travel"}),
        "bear_jet": (_jet, 2, {11: 160}, "a little jet with a bear in every window", 4, {"travel"}),
        "iced_doughnut": (_doughnut, 2, {6: 160}, "a doughnut, then a car going round one", 4, {"food", "travel"}),
        "bear_vault": (_vault, 2, {11: 140}, "a vault door, then open, bears coming out", 5, {"story", "party"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural made of gum -----------------------------------------------------------------------------------------------------

def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def gum(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, pull=None) -> list[list[int]]:
    """A word whose letters can be pulled about: `pull(u)`, u from -1 at its left to 1 at its right, gives (how many times as tall, how far up)."""
    glyphs = [g for g in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6) if g]
    xs = [p[0] for g in glyphs for s in g for p in s]
    mid, half = (max(xs) + min(xs)) / 2, (max(xs) - min(xs)) / 2
    out = []
    for i, g in enumerate(glyphs):
        placed = []
        for s in g:
            row = []
            for px, py in s:
                u = (px - mid) / half
                tall, up = pull(u) if pull else (1, 0)
                row.append([x + u * width, y + py * tall + up])
            placed.append(row)
        out += art.to_points(placed, art.COLORS[colors[i % len(colors)]], steps=2)
    return m.hard_fit(out, budget)


def the_title(k: int, c: tuple, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed, in the colours c: (points, motion, how)."""
    k %= 8
    if k == 0:          # an old film's title card
        card = [_rect(334, 200), [[-250, 160], [250, 160]], [[-250, -160], [250, -160]]]
        return gum(WORD, c[1:2], 190, 280, room - 12) + _lines(card, c[0]), {11: 110}, "on a film's title card"
    if k == 1:          # strings of gum hanging off it
        drips = [[[x, -60], [x + d, -170 - h], [x + d + 8, -186 - h], [x + d + 14, -168 - h], [x + 10, -60]] for x, d, h in ((-240, -4, 60), (-70, 4, 20), (90, -4, 90), (230, 2, 40))]
        return gum(WORD, c[:2], 200, 310, room - 24, 0, 60) + _lines(drips, c[2]), {11: 125}, "dripping strings of gum"
    if k == 2:          # in a twisted wrapper
        wrap = [[[-236, 90], [236, 90]], [[-236, -90], [236, -90]], *[[[s * 236, 90], [s * 236, -90]] for s in (-1, 1)], *[[[s * 236, 20], [s * 334, 120], [s * 306, 0], [s * 334, -120], [s * 236, -20]] for s in (-1, 1)]]
        return gum(WORD, c[1:2], 120, 200, room - 20) + _lines(wrap, c[0]), {11: 125}, "in a twisted wrapper"
    if k == 3:          # the limousine's number plate
        plate = [_rect(330, 130), _arc(-296, 0, 12, 12, 0, 360, 5), _arc(296, 0, 12, 12, 0, 360, 5)]
        return gum(WORD, c[1:2], 170, 256, room - 18) + _lines(plate, c[0]), {11: 120}, "on a number plate"
    if k == 4:          # blown up in the middle, like a bubble
        beams = m.sheets((-250, 250), c[2])
        return gum(WORD, c[1:2], 150, 320, room - 4, 0, 0, lambda u: (1 + 1.1 * math.cos(u * math.pi / 2), 0)) + beams, {11: 125}, "blown up like a bubble between two long beams"
    if k == 5:          # the peak: every colour
        rays = _lines([_ray(0, 0, d, 250, 334) for d in (50, 70, 90, 110, 130)], "yellow") + _lines([_ray(0, 0, -d, 250, 334) for d in (50, 70, 90, 110, 130)], "purple")
        return gum(WORD, SIX, 190, 326, room - 20, 0, 0, lambda u: (1 + 0.5 * abs(u), 0)) + rays, {11: 120}, "in every colour, pulled at both ends"
    if k == 6:          # going away fast
        dashes = [[[-330, y], [-330 + w, y]] for y, w in ((-150, 260), (-190, 420), (-230, 180))]
        return gum(WORD, c[1:2], 130, 316, room - 6, 0, 30, lambda u: (1.35 + 0.75 * u, 0)) + _lines(dashes, c[0]), {11: 130}, "going past, speed lines under it"
    ends = [_lines([[[s * 238 + 1.5 * a, 1.5 * b] for a, b in _cub(up=True)]], c[0]) for s in (-1, 1)]           # the last: a bear at each end
    return ends[0] + gum(WORD, c[1:2], 150, 150, room - 48, 0, 0, lambda u: (0.8 + 0.8 * abs(u), 0)) + ends[1], {11: 115}, "stretched between two bears"


# --- the lists: the projector plays the drum loop itself ---------------------------------------------------------------------------------

KICKS, HATS, CLAPS = (0, 1.5, 2.5, 3.5), (0.5, 2), (1, 3)          # beats of the bar: the one loop under the whole song


def groove(kick, hat, clap, beat: float, beats: float) -> list[Scene]:
    """The drum loop from `beat` of a bar: a look on every kick, hat and clap, each boundary on the tenth nearest its true time, step 0 first."""
    marks = [i * 0.5 for i in range(round(beats * 2))]
    specs = []
    for i, b in enumerate(marks):
        at = (b + beat) % 4
        near = lambda hits: any(abs(at - h) < 0.26 for h in hits)                                                                    # noqa: E731
        specs.append((clap if near(CLAPS) and at % 1 < 0.26 else hat if near(HATS) and not any(abs(at - h) < 0.1 for h in KICKS) else kick)(i))
    edges = [round(10 * b * BEAT) for b in (*marks, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def gumballs(a, b, k):
    """Gumballs bouncing: a ring a kick, small, big, small."""
    return (lambda i: m.spec(m.RING, "arcs", color=(a, b)[i % 3 == 2], size=(0, 130, 50, 170)[(i + k) % 4], hmove=(232, 0)[i % 2], vmove=(217, 242)[i % 2])), \
        lambda i: m.spec(m.FOUR_RINGS, "arcs", color=a, rotate=246), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=246, zoom=200)


def candy_canes(a, b, k):
    """Stripes of a stick of rock, sliding, leaning one way and then the other."""
    return (lambda i: m.spec((m.RAILS, m.BARS)[(i + k) % 2], color=(a, b)[i % 2], rotate=(20, 44)[i % 2], hmove=(247, 239)[i % 2])), \
        lambda i: m.spec(m.DIAG, color=b, hmove=245, rotate=(64, 32)[i % 2]), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def lollipops(a, b, k):
    """Swirl lollipops spinning."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL)[(i + k) % 2], "arcs", color=a, rotate=(249, 175)[i % 2], zoom=(0, 195)[i % 2], hmove=(0, 222)[i % 2])), \
        lambda i: m.spec(m.IRIS, "arcs", color=b, rotate=244), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=205)


def wrappers(a, b, k):
    """Sweets twisted out of their wrappers."""
    return (lambda i: m.spec((m.HOURGLASS, m.X, m.DIAMOND)[(i + k) % 3], color=(a, b)[i % 2], rotate=(246, 236, 180)[i % 3], hflip=(0, 215)[i % 2], hmove=(232, 0)[i % 2])), \
        lambda i: m.spec(m.BOX, color=a, rotate=242, zoom=200), lambda i: m.spec(m.SHARDS, color=b, rotate=247)


def dial_clicks(a, b, k):
    """The vault's hand-wheel and its dial, spun a notch a hit."""
    return (lambda i: m.spec((m.CROSS, m.WEDGES)[(i + k) % 2], color=a, rotate=(249, 180)[i % 2], zoom=(0, 190)[i % 2], hmove=(240, 232)[i % 2])), \
        lambda i: m.spec(m.DASH_RING, "arcs", color=b, rotate=250, hmove=(236, 0)[i % 2], vmove=(0, 236)[i % 2]), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=(249, 178)[i % 2], zoom=205)


def alarm_beams(a, b, k):
    """The alarm: a cage of beams that keeps changing its bars."""
    return (lambda i: m.spec((m.BARS, m.RAILS, m.X, m.CROSS)[(i + k) % 4], color=(a, b)[i % 3 == 1], hmove=(242, 0)[i % 2], vmove=(0, 245)[i % 2], rotate=(64, 210)[i % 4 == 3])), \
        lambda i: m.spec(m.SIDES, color=b, hmove=245), lambda i: m.spec(m.STAR12, color=b, rotate=242)


def popping(a, b, k):
    """Popping candy: a star out of nothing, bigger, gone."""
    return (lambda i: m.spec((m.STAR12, m.STAR8, m.WEDGES)[(i + k) % 3], color=(a, b)[i % 2], size=(60, 0, 25)[i % 3], rotate=(249, 180)[i % 2], hmove=(0, 240)[i % 2])), \
        lambda i: m.spec(m.SPARK, "arcs", color=b, rotate=248, zoom=205), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=250, zoom=205)


def laces(a, b, k):
    """Liquorice laces, whipped."""
    return (lambda i: m.spec(*((m.SINE, "arcs"), (m.ZIGZAG, "lines"), (m.WAVY_RING, "arcs"))[(i + k) % 3], color=(a, b)[i % 2], vmove=(240, 232)[i % 2], hmove=(0, 236)[i % 2], rotate=(64, 40)[i % 2])), \
        lambda i: m.spec(m.LINE, color=b, rotate=240), lambda i: m.spec(m.FAN5, color=b, rotate=246)


def sirens(a, b, k):
    """A lamp on a car roof going round, one colour and then the other."""
    return (lambda i: m.spec((m.WEDGES, m.FAN5)[(i + k) % 2], color=(a, b)[i % 2], rotate=(248, 178)[i % 2], hmove=(0, 230)[i % 2])), \
        lambda i: m.spec(m.TREFOIL, color=b, rotate=246), lambda i: m.spec(m.STAR8, color=a, rotate=250, zoom=200)


def headlights(a, b, k):
    """Headlights coming round a bend."""
    return (lambda i: m.spec((m.VEE, m.Y3, m.FAN5)[(i + k) % 3], color=a, hmove=(246, 236)[i % 2], rotate=(64, 48, 16)[i % 3], zoom=(0, 190)[i % 2])), \
        lambda i: m.spec(m.LINE, color=b, vmove=245, rotate=64), lambda i: m.spec(m.RAILS, color=b, vmove=247, rotate=64)


def skids(a, b, k):
    """Tyre marks going round and round."""
    return (lambda i: m.spec((m.RING, m.SWIRL, m.DASH_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 1], size=(0, 70, 30)[i % 3], rotate=(249, 178)[i % 2], hmove=(236, 0)[i % 2], vmove=(0, 236)[i % 2])), \
        lambda i: m.spec(m.SAW_RING, "arcs", color=a, rotate=250), lambda i: m.spec(m.BLADES, color=b, rotate=248, zoom=200)


def sprinkles(a, b, k):
    """Sprinkles: short strokes thrown every way."""
    return (lambda i: m.spec((m.DASH, m.STAIRS, m.DIAG)[(i + k) % 3], color=(a, b)[i % 2], rotate=(240, 20, 176, 52)[i % 4], hmove=(242, 0)[i % 2], vmove=(0, 242)[i % 2])), \
        lambda i: m.spec(m.ZIGZAG, color=b, hmove=247), lambda i: m.spec(m.PETALS, "arcs", color=b, rotate=246)


LISTS = {f.__name__: f for f in (gumballs, candy_canes, lollipops, wrappers, dial_clicks, alarm_beams, popping, laces, sirens, headlights, skids, sprinkles)}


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
        self.lines, self.missed, self.rainbow, self.colors = table, [], False, FILM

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

    def icon(self, n: float, beat: float, name: str, k: int, what: str, line: int | None = None, motion_: dict | None = None, colors: tuple | None = None, size: float = 290, frame: str = "", word: bool = False):
        """A picture on its line, in the section's colours; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        c, how = (SIX, {"each": True}) if self.rainbow else (colors or self.colors, {})
        if said:
            top = icons.icon(name, k, c, size * 0.62, 0, 112, **how)
            low = gum(said, (c[1],), 120, min(300, 50 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -215)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, c, size * (0.86 if frame == "rays" else 1), **how), frame, c[1]), dict(motion_ or icons.ICONS[name].motion), line, f"icon:{name}")

    def dial(self, n: float, beat: float, level: int, number: str, what: str):
        """The motif: the vault's dial and the number it has just clicked on to; a ring, then a ring more every time."""
        c = self.colors
        pts = _lines([_arc(0, 0, 300, 300, 0, 360, 20)], c[0]) + _lines([_ray(0, 0, 90 - 45 * i, 262, 300) for i in range(8)], c[1])
        turn = (90, 30, 330, 210, 90)[level]
        pts += _lines([[_ray(0, 0, turn - 7, 0, 196)[1], _ray(0, 0, turn, 0, 250)[1], _ray(0, 0, turn + 7, 0, 196)[1]]], c[2])
        pts += gum(number, (c[1],), 170 if len(number) < 4 else 90, 62 * len(number) if len(number) < 4 else 200, 48)
        for i in range(min(level, 3)):
            pts += _lines([_arc(0, 0, 334, 334, 30 + 120 * i, 90 + 120 * i, 4)], c[2])
        self.pic(n, beat, what, pts, {11: 105 + 5 * level}, None, f"dial:{level}", number)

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
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, turn: dict | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = turn or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 160}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}")

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        """The title, printed the k-th way."""
        points, motion_, how = the_title(k, self.colors, min(136, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", WORD)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), f"RISER: {what}", "riser")

    def drop(self, n: float, name: str, a: int, b: int, what: str, beats: float = 1.5, k: int = 0):
        """Dark, then a list whole on the hit (a drawing would trace itself in early)."""
        scenes = groove(*LISTS[name](a, b, k), n % 1 * 4, beats)
        scenes = _coloured(scenes, k) if self.rainbow else scenes
        cue = show.program(bar(n), f"DROP: {what}", scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before the drop at bar {n:g}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, V, L, Y = m.WHITE, m.RED, m.VIOLET, m.GREEN, m.GOLD
TURN, FLIP, SWAY, SHAKE, BEND = {8: 175}, {8: 192}, {8: 166}, {8: 186, 11: 140}, {11: 190}      # BEND: whatever would tell its story backwards if it turned


def _picture_house(s: Score) -> None:
    """Bars 0-5: near silence, then an old film's orchestra. A sweet shop by night, the title card, and the dial with nothing on it."""
    s.colors = FILM
    s.dark(-1.2, "dark")
    s.haze(0, 0.8, "searchlights", ("yellow", "white"), "two searchlights over a picture house")
    s.pic(0, 3.4, f"Credit: {ARTIST} on a film card", gum(ARTIST, ("white",), 105, 318, 130) + _lines([[[-320, y], [320, y]] for y in (-120, 120)], "yellow"), {11: 105}, None, "credit", ARTIST)
    s.icon(1, 3.4, "sweet_shop", 0, "A sweet shop, shut for the night", None, {11: 110})
    s.icon(2, 1.1, "sweet_shop", 1, "Its door opens by itself", None, {11: 130})
    s.drop(3, "lollipops", Y, W, "the orchestra: lollipops the size of the wall", 2)
    s.title(3, 2.1, 0)
    s.builtin(4, 0.5)
    s.dial(5, 0.9, 0, CODE[0], "The orchestra stops dead: a dial, nothing on it yet")


def _by_day(s: Score) -> None:
    """Bars 6-21: verse 1, full drums. Lime. The bear in its shop, a thing for every line."""
    s.colors = LIME
    s.drop(6, "gumballs", L, W, "the drums: gumballs bouncing off the walls")
    s.icon(6, 1.6, "gum_bear", 0, "The bear", 0, TURN, frame="corners")
    s.icon(6, 3.2, "sticky_steps", 0, "And then only its sticky footprints", 0, SWAY, word=True)
    s.icon(7, 0.8, "tipped_jar", 0, "A jar on the edge of a shelf", 1, BEND)
    s.icon(7, 2.4, "tipped_jar", 1, "It goes over", 1, SWAY)
    s.icon(8, 0.4, "gummy_dog", 1, "A dog with a heart on its collar", 2, TURN)
    s.icon(8, 2, "fenced_car", 0, "A car behind a garden fence", 2, SWAY)
    s.beams(9, 0, "candy_canes", L, W)
    s.icon(9, 2, "rocket_lolly", 1, "A rocket lolly takes off", 3, SHAKE, ("green", "yellow", "white"))
    s.icon(10, 0.4, "melted_lolly", 0, "A dropped lolly", 4, SWAY)
    s.icon(10, 2, "melted_lolly", 1, "It is not getting any warmer, only wetter", 4, SHAKE)
    s.beams(11, 0, "lollipops", L, W)
    s.icon(11, 2, "replay_lolly", 1, "Round again", 5, {6: 175})
    s.icon(12, 0.4, "rock_chart", 1, "Sticks of rock going up like a chart", 6, BEND)
    s.icon(12, 2, "ribbon_cup", 1, "A cup with a ribbon bow", 6, TURN)
    s.beams(13, 0, "gumballs", L, Y, 2, 1)
    s.icon(13, 2, "piggy_burst", 1, "The piggy bank, burst", 7, SHAKE)
    s.icon(14, 0.4, "split_record", 0, "A record with a crack in it", 8, {6: 165})
    s.icon(14, 2, "split_record", 1, "In two halves", 8, SWAY)
    s.beams(15, 0, "wrappers", L, W)
    s.icon(15, 2, "cap_bear", 0, "A bear in a cap, sulking", 9, TURN)
    s.icon(16, 0.4, "twenty_cake", 0, "A cake with its candles lit", 10, {11: 125})
    s.icon(16, 2, "twenty_cake", 1, "Blown out", 10, {11: 125})
    s.beams(17, 0, "sprinkles", L, W)
    s.icon(17, 2, "iced_bear", 1, "A bear thawing out of a block of ice", 11, SWAY)
    s.icon(18, 0.4, "sugar_dummy", 1, "A baby's dummy made of sugar", 12, TURN)
    s.logo(18, 2, "knot_gradient", ("green", "white"), {8: 180})
    s.icon(19, 0.4, "star_cactus", 1, "A cactus with a star on it", 13, TURN)
    s.icon(19, 2, "toy_drum", 0, "A toy drum", 13, SHAKE)
    s.title(20, 0, 1)
    s.icon(20, 2, "abc_slate", 0, "A blackboard and an apple", 14, {11: 125})
    s.icon(21, 0.4, "fibbing_bear", 0, "Its nose is growing", 15, BEND)
    s.icon(21, 2, "fibbing_bear", 1, "And there is a leaf on it", 15, SWAY)


def _ride(s: Score) -> None:
    """Bars 22-29: the hook, then its answer. Raspberry. Coins melt, the bears all fit in one long car; the dial clicks on 31."""
    s.colors = BERRY
    s.beams(22, 0, "headlights", R, W, 2)
    s.icon(22, 2, "choc_coin", 1, "A chocolate coin, melting", 16, BEND)
    s.icon(23, 0.6, "bear_bag", 1, "A bag of bears", 17, TURN)
    s.icon(23, 2.4, "bear_limo", 0, "A very long car, all of them in it", 17, SWAY)
    s.icon(24, 0.4, "bubble_pop", 0, "A bubble, bigger and bigger", 18, SWAY)
    s.icon(24, 2, "bubble_pop", 1, "Pop", 18, SHAKE)
    s.icon(25, 0.2, "uphill_gumball", 0, "The bear against a very big gumball", 19, BEND)
    s.icon(25, 1.7, "uphill_gumball", 1, "The gumball is winning", 19, SHAKE)
    s.colors = ("red", "yellow", "white")
    s.drop(26, "wrappers", R, Y, "wrappers flying")
    s.icon(26, 1.6, "choc_coin", 0, "A chocolate coin", 20, BEND)
    s.icon(26, 3.1, "tearful_bear", 0, "The bear in tears", 20, SWAY)
    s.icon(27, 0.8, "torn_cheque", 0, "A cheque", 21, SWAY)
    s.icon(27, 2.2, "torn_cheque", 1, "Torn in two", 21, SHAKE)
    s.beams(28, 0, "popping", R, Y, 2)
    s.icon(28, 2, "tearful_bear", 1, "The last tear", 22, TURN)
    s.logo(28, 3.7, "knot_hexagon", ("red", "yellow"), {8: 190})
    s.dial(29, 1.4, 1, CODE[1], "The dial clicks on to 31")


def _chased(s: Score) -> None:
    """Bars 30-45: verse 2. Orange. A crown, a stage, then somebody is after the bear; the dial clicks on 12."""
    s.colors = ORANGE
    s.drop(30, "sirens", Y, R, "a lamp going round")
    s.icon(30, 1.6, "bramble_crown", 0, "A paper crown wound with brambles", 24, TURN, frame="corners")
    s.icon(30, 3.2, "bramble_crown", 1, "Long live the bear", 24, FLIP)
    s.icon(31, 0.9, "bear_bulb", 1, "A light goes on, a bear in it", 25, TURN, word=True)
    s.builtin(31, 2.4)
    s.icon(32, 2, "bear_stage", 1, "On stage, in the spotlight", 26, SWAY)
    s.beams(33, 0, "candy_canes", Y, R, 2, 2)
    s.icon(33, 2, "sweet_necklace", 0, "A necklace of sweets", 27, TURN)
    s.icon(34, 0.4, "eyed_padlock", 0, "A padlock with one eye open", 28, SWAY)
    s.icon(34, 2, "eyed_padlock", 1, "Two eyes", 28, SWAY)
    s.icon(35, 0.3, "joke_teeth", 0, "Joke teeth, wound up", 29, SHAKE)
    s.icon(35, 1.7, "joke_teeth", 1, "They do not stop", 29, {11: 220})
    s.title(35, 3.5, 3)
    s.icon(36, 1.5, "bear_brothers", 1, "Three bears, best of friends", 30, SHAKE)
    s.haze(37, 0, "three_planes", ("yellow", "red"), "three searchlights over the roofs", 31)
    s.icon(37, 2, "ginger_house", 1, "A gingerbread house and the key to it", 31, TURN)
    s.icon(38, 0.4, "zip_purse", 0, "A purse of sweets, zipped up", 32, SWAY)
    s.icon(38, 2, "zip_purse", 1, "Unzipped", 32, SHAKE)
    s.beams(39, 0, "popping", Y, W, 2, 1)
    s.icon(39, 2, "gum_bear", 3, "The bear in shades", 33, TURN, word=True)
    s.icon(40, 0.4, "sweet_scales", 1, "Sweets, weighed out", 34, SWAY)
    s.icon(40, 2, "bear_on_film", 1, "The bear on film", 34, SHAKE)
    s.beams(41, 0, "sirens", R, W, 2, 1)
    s.icon(41, 2, "bear_chase", 1, "Somebody is after it", 35, BEND)
    s.icon(42, 0.4, "sweet_lorry", 1, "A sweet lorry on its horn", 36, SHAKE)
    s.beams(42, 2.3, "headlights", Y, R, 1.7, 1)
    s.icon(43, 0.4, "bear_poster", 1, "Its face is on a poster", 37, TURN)
    s.icon(43, 2, "town_limit", 1, "Over the town line", 37, BEND)
    s.beams(44, 0, "laces", Y, R, 2)
    s.icon(44, 2, "sunny_bear", 1, "Shades on, sun out", 38, SHAKE)
    s.icon(45, 0.4, "shaken_can", 1, "A shaken can goes off", 39, SHAKE)
    s.dial(45, 2.2, 2, CODE[2], "The dial clicks on to 12")


def _inside(s: Score) -> None:
    """Bars 46-61: verse 3, the bass held back a beat and a half. Grape and lime. What is in the vault is a heart; the dial clicks on 26."""
    s.colors = GRAPE
    s.drop(46.375, "dial_clicks", V, L, "the bass is back: the vault's wheel, a notch a hit", 1.5)
    s.icon(46, 3.1, "wheel_snail", 1, "A snail with a liquorice shell", 40, {11: 150})
    s.icon(47, 0.7, "own_lane", 0, "A track, and one lane", 41, BEND)
    s.icon(47, 2.2, "own_lane", 1, "Nobody in the others", 41, SWAY)
    s.beams(48, 0, "laces", V, L, 2, 1)
    s.icon(48, 2, "bear_brothers", 0, "Three brothers in a row", 42, SWAY)
    s.icon(49, 0.4, "snapped_rock", 0, "A stick of rock begins to give", 43, SWAY)
    s.icon(49, 2, "snapped_rock", 1, "Snap", 43, SHAKE)
    s.beams(50, 0, "lollipops", V, L, 2, 1)
    s.icon(50, 2, "zen_bear", 1, "The bear sits it out, a few inches off the floor", 44, {11: 150})
    s.icon(51, 0.4, "boxed_heart", 0, "A wall of deposit boxes", 45, {11: 140})
    s.icon(51, 2, "boxed_heart", 1, "In one of them, a heart", 45, SWAY, ("purple", "green", "red"))
    s.title(52, 0, 2)
    s.icon(52, 2, "mirror_bear", 1, "The bear in the mirror waves first", 46, SWAY)
    s.logo(53, 0.4, "knot_target", ("purple", "white"), {8: 175})
    s.icon(53, 2.3, "brushed_tooth", 1, "A tooth, and a brush for it", 48, SHAKE)
    s.icon(54, 0.4, "gold_plaque", 0, "A disc in a frame", 49, TURN)
    s.icon(54, 1.9, "red_lobster_claws", 1, "A lobster", 49, SHAKE, ("red", "white", "green"))
    s.icon(54, 3.4, "bear_chopper", 0, "A helicopter, a bear at the stick", 49, SHAKE)
    s.icon(55, 1.2, "heart_listener", 1, "A stethoscope, and a heart that answers", 50, SWAY, ("purple", "green", "red"))
    s.beams(55, 3, "dial_clicks", V, L, 1.4, 1)
    s.icon(56, 0.4, "scholar_bear", 0, "The bear in a scholar's cap", 51, TURN)
    s.icon(56, 2, "scholar_bear", 1, "It has a thought", 51, TURN)
    s.beams(57, 0, "candy_canes", V, L, 2, 3)
    s.icon(57, 2, "every_way_post", 1, "A signpost pointing everywhere", 52, TURN)
    s.icon(58, 0.4, "one_candle", 0, "One candle", 53, {11: 120}, ("white", "purple", "green"))
    s.icon(58, 2.4, "globe_lolly", 1, "The world on a stick", 54, FLIP)
    s.icon(59, 0.2, "abc_slate", 1, "The same old blackboard", 55, {11: 130})
    s.icon(59, 2.2, "idea_bear", 1, "The bear has an idea", 56, SWAY, word=True)
    s.icon(60, 0.4, "keyhole_eye", 0, "An eye at the keyhole", 57, BEND)
    s.icon(60, 2, "keyhole_eye", 1, "It looks the other way", 57, BEND)
    s.icon(60, 3.7, "cup_and_wave", 1, "A wave takes the cup", 58, BEND)
    s.dial(61, 1.5, 3, CODE[3], "The bass stops; the dial clicks on to 26")


def _corridor(s: Score) -> None:
    """Bars 62-69: the hook twice, told in beams only: the corridor to the vault, and its alarm. The title once."""
    s.colors = BERRY
    s.drop(62, "alarm_beams", R, W, "the alarm: a cage of beams", 2)
    s.haze(62, 2, "triangle_corridor", ("red", "purple"), "a corridor, corner after corner", 59)
    s.haze(63, 0.4, "scissor_planes", ("red", "white"), "two blades of light to get between", 60)
    s.haze(63, 2, "double_helix", ("purple", "red"), "a twist of beams", 60, {8: 205})            # the library slides this one, and it tears where it wraps
    s.beams(64, 0, "popping", R, V, 2, 2, "Popping candy, in the dark")
    s.haze(64, 2, "sunburst_breathe", ("red", "white"), "a burst with nobody under it", 61)
    s.haze(65, 0.2, "ladder_climb", ("purple", "red"), "a ladder of light", 62)
    s.haze(65, 1.6, "gateway", ("white", "red"), "a doorway, as the bass stops", 62)
    s.drop(66, "alarm_beams", V, W, "the alarm again, faster", 2, 2)
    s.title(66, 2, 4)
    s.haze(67, 0.4, "corkscrew", ("red", "purple"), "a corkscrew of beams", 64)
    s.haze(67, 2, "fan_swing", ("white", "red"), "a fan swings open", 64)
    s.beams(68, 0, "dial_clicks", R, W, 2, 2, "The dial, spun")
    s.haze(68, 2, "portal", ("red", "purple"), "doors inside doors, at the end of the corridor", 65, {8: 200})
    s.haze(69, 0.4, "helix_storm", ("purple", "white"), "a storm of beams", 66)
    s.rise(69, 2.3, 1.7, lambda i: m.spec((m.LINE, m.X, m.STAR8)[min(2, i)], color=(R, W, V)[i % 3], rotate=(64, 40, 214)[min(2, i)], zoom=205), "one beam, two, eight")


def _getaway(s: Score) -> None:
    """Bars 70-77: the bridge. Orange into dusk. All of them in the long car, past the exit, into the sun, round and round; and the whole code."""
    s.colors = DUSK
    s.beams(70, 0, "headlights", Y, R, 2, 2)
    s.icon(70, 2, "chip_stacks", 1, "Chips, one more on each stack", 67, SHAKE)
    s.icon(70, 3.5, "bear_limo", 1, "The long car, at speed", 67, SHAKE)
    s.icon(71, 1.2, "gum_stuck_bear", 1, "Both feet stuck in gum", 68, SWAY)
    s.icon(71, 2.8, "tube_train", 1, "An underground train", 68, SHAKE)
    s.icon(72, 0.5, "gum_balloon", 0, "A balloon with a weight on it", 69, SWAY)
    s.title(72, 2.2, 6)
    s.beams(73, 0, "sprinkles", Y, V, 2, 2)
    s.icon(73, 2, "gum_balloon", 1, "The string is cut", 70, SHAKE)
    s.beams(74, 0, "sirens", Y, R, 2, 0)
    s.icon(74, 2, "exit_board", 1, "The way out, behind them already", 71, BEND, word=True)
    s.icon(75, 0.4, "dusk_road", 0, "A road bending into a low sun", 72, SWAY)
    s.icon(75, 2, "dusk_road", 1, "It bends the other way", 72, SWAY, word=True)
    s.beams(76, 0, "skids", Y, R, 2)
    s.icon(76, 1.9, "bear_jet", 1, "A bear in every window", 73, SHAKE)
    s.icon(76, 3.4, "iced_doughnut", 0, "A doughnut", 73, {6: 178})
    s.icon(77, 0.9, "iced_doughnut", 1, "The car goes round one", 74, {6: 185})
    s.dial(77, 2.6, 4, "31 12 26", "The bass stops; the whole combination")


def _wide_open(s: Score) -> None:
    """Bars 78.4-84.4: the switch, the loudest bars, the only rainbow. The vault opens and it is full of friends, not money."""
    s.rainbow, s.colors = True, SIX
    s.drop(78.375, "popping", W, W, "the vault bursts open: every flavour at once", 2.5)
    s.icon(79, 0, "bear_vault", 1, "The door is open, and it is full of bears", 75, FLIP, frame="corners")
    s.beams(79, 2, "gumballs", W, W, 2, 2)
    s.beams(80, 0, "sirens", W, W, 2, 2)
    s.title(80, 2, 5)
    s.beams(81, 0, "wrappers", W, W, 2, 2)
    s.icon(81, 2, "bear_limo", 1, "The long car pulls up", 78, FLIP, frame="corners")
    s.beams(82, 0, "skids", W, W, 2, 1)
    s.logo(82, 2, "knot_rainbow", SIX[:2], {8: 200})
    s.beams(83, 0, "sprinkles", W, W, 2, 0)
    s.icon(83, 2, "bear_brothers", 1, "All out, arms up", 80, FLIP, frame="posts")
    s.beams(84, 0, "popping", W, W, 1.5, 3)


def _end_card(s: Score) -> None:
    """Bars 84.4-86: the drums are gone, a voice, then one last thud. The credit; and the title, stretched between two bears."""
    s.rainbow, s.colors = False, ("red", "white", "green")
    s.pic(84, 2.2, f"Credit: {ARTIST}, on a strip of gum", gum(ARTIST, ("white",), 120, 322, 110) + _lines([[[-330, y], [0, y * 1.25], [330, y]] for y in (-130, 130)], "red"), {11: 115}, None, "credit", ARTIST)
    s.title(86, 0, 7)
    s.dark(bar(*END), "dark")


PARTS = (_picture_house, _by_day, _ride, _chased, _inside, _corridor, _getaway, _wide_open, _end_card)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    page = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
