"""Shoulder Lean, Young Dro with T.I.: a town where nothing stands up straight, and the one man who can do something about it.

    .venv/bin/python -m shows.tracks.shoulder_lean             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.shoulder_lean --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.shoulder_lean --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.shoulder_lean --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/shoulder-lean.mp3, 258.692 s decoded, the row's own length)
  Tempo    Straight lines through 223 kicks and through 208 snares each give 75.946 BPM (the kicks sit 5 ms rms off it), with no drift from
           end to end. The beat tracker says 152: it counts double. The words, the snare and the bass all move at 76.
  Bar one  2.402 s, where the bass comes in, so bar n starts at 2.402 + 3.1601 n. The snare then falls on 2 and 4 of every bar.
  Drums    One bar, over and over: bass drum and 808 on beats 0, 1.5 and 2.5, snare on 1 and 3. That is `groove`, and every list here steps on it.
  Fills    Bars 7, 35, 59, 67 and 75: nothing on beat 1, then five bass notes three sixteenths apart (.75, 1.5, 2.25, 3, 3.5).
  Alone    Bars 11, 19, 27, 43 and 51 have no drums, no bass and no organ, only the voice: a picture on its own, dark, and a real drop after it.
  No snare Bars 36-39 (it rolls back in from 39, beat 2.25) and 60-63. No risers anywhere in the record, so none here.
  Voice    The hook is one recording used four times (its spectrum matches at .88-.90 to within 10 ms). Its key word is held, long and flat, on beat
           2 of the even bars and beats 0 and 2 of the odd ones: LEANS. In bars 60-67 it is chanted on .5, 1.5, 2.5 and 3.5: CHANTS.
           A verse line starts within half a beat of its bar line. A word inside a rapped line is placed by counting its syllables against
           the onsets in the voice's band: good to about a quarter to half a beat, no better.

  bars     what is heard                      what is seen
  tag      a stuttered name                   one upright beam, flickering
  0-7      HOOK 1                             DROP. The town is upright until the word is sung. The tower: 6 degrees; a signpost, the man, a jukebox
  8-19     verse 1                            DROP. Lemon and aqua. Soap, a stag, crowns; DROP: beans, wind, a big wheel, a ghost at the wheel, a kangaroo (built-in)
  20-27    verse 1, showing off               DROP. Tin of beans, mirror ball, frozen palm and stone, cars on tilted streets, crayons; he can do one step only
  28-35    HOOK 2                             DROP. Red and lemon. The tower: 12 degrees; a lamp, a boat, three men now, a gumball machine
  36-43    verse 2, bass alone                DROP. Aqua. The wheel, speakers, a bent block, a far tower nodding, a whirlwind, a dry tap, a lizard (built-in)
  44-51    verse 2, warmer                    DROP. A peach, the ghost at school, he gets out of the television, a rocking chair, a monkey, a doughnut, an alligator
  52-59    HOOK 3                             DROP. All three colours. The tower: 20 degrees; dominoes, the houses, a stack of cups
  60-67    the chant: bass, organ, a voice    HAZE ONLY. One beam upright on the beat and over on the voice; then a square, a row, floor and ceiling
  68-75    HOOK 4                             PEAK, THE ONLY RAINBOW. The tower: 32 degrees, and the whole town with it
  76-80    bass and organ, fading             the credits; the man puts his shoulder under the tower, and it stands

THE MOTIF is the angle. The tower has more of it at every hook, and so has the type, the beams and the posts at the edges.
THE LEAD is a man in a long tee and a cap who knows one move. It is the wrong one for dancing and, in the end, the right one for a tower.
THE RULE of the hooks: beams on beat 1 of the even bars; then something goes over on each held word, exactly there.
A WORD THAT KEEPS COMING BACK: `the_word(k)` prints it seven ways, further over each time, and `the_title(k)` the whole title four.
COLOUR: candy red is what leans, lemon the man and his town, aqua the street and the cars; white for the odd one out. Three to a picture until PEAK.
MOTION: the hooks' pictures turn like a coin at half a turn a beat (ROCK), so each one leans one way on the word and the other on the next beat.
TYPE: Futural pushed over from the foot, so that the letters lean as the town does. Its frames only ever bend: a word that turns reads backwards.
Lines about weapons, drugs or women get a stag, a tap, beams. A pun is meant where the drawing is not what the line says.
WORDS: the page is optional and changes nothing on the wall: it is read only to check that the timings belong to it. No size pulse anywhere.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "Shoulder Lean (feat. T.I.)"
ARTIST = "Young Dro, T.I."
AUDIO = "music/shoulder-lean.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "shoulder-lean-lyrics.txt"
DURATION = 258.692

BPM = 75.946
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 2.402
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop that follows a bar without drums
G = m.Grid(BPM)

SECTIONS = ((-1, "the tag"), (0, "hook 1: it tips"), (8, "verse 1: main street"), (20, "verse 1: showing off"), (28, "hook 2: further"), (36, "verse 2: no snare"),
            (40, "verse 2: the snare is back"), (44, "verse 2: peach town"), (52, "hook 3: they all go"), (60, "the chant: haze"), (68, "hook 4: RAINBOW"),
            (76, "credits"), (78, "propped up"))
HOOKS = (0, 28, 52, 68)
ALONE = (11, 19, 27, 43, 51)                  # no drums, no bass, no organ: the voice alone
FILLS = (7, 35, 59, 67, 75)                   # the bass leaves beat 1 and walks down the bar in five steps
DROPS = (0, 8, 12, 20, 28, 36, 44, 52, 60, 68, 76)
PEAK, CALM = 68, 76                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("shoulder_lean")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {18: "prog:animation_a:33", 43: "prog:animation_a:22"}       # a kangaroo for the line that bounces, a lizard for the salamander
WORD, OVER = "LEAN", "SHOULDER"
LEAD, GUEST = "YOUNG DRO", "FT. T.I."
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_hook = lambda h: [(h - 1, 2.8), (h, 3.2), (h + 1, 3.3), (h + 2, 3.2), (h + 3, 2.8), (h + 4, 3.2), (h + 5, 3.3), (h + 6, 3.2)]
ONSETS = ((-1, 1.15), *_hook(0),
          (7, 3.8), (9, 0.0), (9, 3.5), (11, 0.1), (11, 3.7), (12, 3.6), (13, 3.5), (15, 0.0), (15, 3.6), (16, 3.6), (17, 3.6), (19, 0.15), (19, 3.6), (21, 0.0), (21, 3.6),
          (23, 0.0), (23, 3.5), (25, 0.0), (25, 3.6), (27, 0.0), *_hook(28),
          (35, 3.8), (37, 0.0), (38, 0.2), (39, 0.2), (39, 3.4), (41, 0.0), (41, 3.4), (43, 0.0), (43, 3.5), (45, 0.1), (45, 3.5), (46, 3.7), (47, 3.4), (48, 3.6), (49, 3.4),
          (51, 0.1), *_hook(52),
          (60, 0.5), (62, 2.5), (64, 0.5), (66, 2.5), *_hook(68))
# The held word, in every hook: beat 2 of its even bars, beats 0 and 2 of its odd ones.
LEANS = tuple((h + n, beat) for h in HOOKS for n in range(8) for beat in ((2,) if n % 2 == 0 else (0, 2)))
CHANTS = (0.5, 1.5, 2.5, 3.5)                 # and in the chant (bars 60-67) it is always half a beat late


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
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: not this page"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed."""
    table, notes = slots(lyrics)
    return "\n".join([f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table] + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _tip(parts: list, deg: float, px: float = 0, py: float = -88) -> list:
    """The parts leaning over by deg (to the right if positive), their foot staying where it is."""
    return _all(_all(parts, dx=-px, dy=-py), turn=-deg, dx=px, dy=py)


def _body(lean: float = 0, arms: int = 0, feet: int = 0) -> list:
    """The man in the long tee and the cap. lean: degrees his right-hand shoulder (as we see it) drops. arms: 0 hanging, 1 thrown up and open. feet: 0 set, 1 a step to the side."""
    a = math.radians(lean)
    hip, chest = (-lean * 0.45, -26), (lean * 0.55, 34 - abs(lean) * 0.25)
    L, R = [[chest[0] + s * 34 * math.cos(a), chest[1] - s * 34 * math.sin(a)] for s in (-1, 1)]
    hx, hy = chest[0] + 34 * math.sin(a * 0.8), chest[1] + 34 * math.cos(a * 0.8)
    tee = [L, R, [hip[0] + 30, hip[1] - 12], [hip[0] - 30, hip[1] - 12], L]
    out = [(0, tee)]
    for s, p in ((-1, L), (1, R)):
        out.append((0, [p, [p[0] + s * 24, p[1] + 16], [p[0] + s * 18, p[1] + 50]] if arms else [p, [p[0] + s * 16, p[1] - 30], [p[0] + s * 8, p[1] - 58]]))
    for s in (-1, 1):
        foot = s * (22 + (20 if feet else 0)) + (hip[0] * 0.3)
        out.append((0, [[hip[0] + s * 13, hip[1] - 12], [hip[0] * 0.6 + s * (18 + 8 * feet), -64], [foot, -92]]))
        out.append((2, [[foot, -92], [foot + s * 16, -92]]))
    cap = _all([(1, _arc(0, 2, 19, 17, 180, 0, 5) + [[34, 0], [-19, 2]])], turn=-lean * 0.8, dx=hx, dy=hy)
    face = _all([(0, _arc(0, 0, 17, 18, 180, 360, 6))], turn=-lean * 0.8, dx=hx, dy=hy)
    return out + face + cap


def _tall_tee(k: int = 0) -> list:
    """The man in the long tee: 0 standing straight, 1 one shoulder down, 2 the other, 3 arms up, 4 a step to the side."""
    return _body(*((0, 0, 0), (-27, 0, 1), (27, 0, 1), (0, 1, 0), (12, 1, 1))[k % 5])


def _two_left_feet(k: int = 0) -> list:
    """He tries another step: 0 a leg the wrong way, 1 over he goes."""
    man = _body(-14, 1, 1) if k % 2 == 0 else _all(_body(20, 1, 1), scale=0.86, turn=58, dx=10, dy=-24)
    marks = [(2, _arc(x, y, 12, 9, 20, 300, 5)) for x, y in (((-78, 70), (76, 76)) if k % 2 == 0 else ((70, 50), (52, 82)))]
    return man + marks


def _mini(lean: float, x: float, s: float = 0.62, role: int = 0) -> list:
    """The same man, small, for a row of them."""
    a, chest = math.radians(lean), (lean * 0.6, 30)
    L, R = [[chest[0] + t * 34 * math.cos(a), chest[1] - t * 34 * math.sin(a)] for t in (-1, 1)]
    hip = -lean * 0.5
    head = _arc(chest[0] + 34 * math.sin(a), chest[1] + 34 * math.cos(a), 18, 18, 90, 450, 6)
    return _all([(role, [L, R, [hip + 28, -34], [hip - 28, -34], L]), (role, head), (role, [[hip - 14, -34], [-24, -94]]), (role, [[hip + 14, -34], [24, -94]]),
                 (role, [L, [L[0] - 14, L[1] - 44]]), (role, [R, [R[0] + 14, R[1] - 44]])], scale=s, dx=x)


def _dip_row(k: int = 0) -> list:
    """Three of them in a row, the same shoulder down together: 0 one way, 1 the other."""
    return [p for i, x in enumerate((-66, 0, 66)) for p in _mini((-27, 27)[k % 2], x, 0.66, i)]


def _tower_at(deg: float, windows: bool = True) -> list:
    """The town's round tower at any angle."""
    body = [(0, [[-34, -92], [-29, 56], [29, 56], [34, -92], [-34, -92]]), (0, [[-20, 56], [-20, 84], [20, 84], [20, 56]]), *[(0, [[-w, y], [w, y]]) for w, y in ((33, -62), (32, -32), (31, -2), (30, 28))]]
    if windows:
        body += [(1, [[x - 6, y], [x - 6, y + 12], [x + 6, y + 12], [x + 6, y]]) for y, xs in ((-56, (-15, 15)), (-26, (0,)), (4, (-15, 15)), (34, (0,)), (62, (0,))) for x in xs]
    body += [(2, [[0, 84], [0, 104], [18, 97], [0, 90]])]
    return _tip(body, deg, 34 if deg > 0 else -34, -92)


def _tilt_tower(k: int = 0) -> list:
    """The tower, further over each time: straight, 6, 12, 20 and 32 degrees."""
    deg = (0, 6, 12, 20, 32)[k % 5]
    return _all(_all(_tower_at(deg), dx=-34 - deg * 1.0), scale=0.94) + [(2, [[-98, -90], [98, -90]])]


def _shoulder_prop(k: int = 0) -> list:
    """How it ends: the man gets a shoulder under the tower and it stands. 0 pushing, 1 done."""
    lean = (9, 0)[k % 2]
    tower = _all(_tower_at(lean, False), dx=-34)
    man = _all(_mini(-30, 0, 0.62, 1), dx=46 + lean * 1.2, dy=-34)
    return tower + man + [(2, [[-98, -92], [98, -92]])] + ([(2, _ray(0 - 34, 30, d, 58, 74)) for d in (100, 135, 170, 205)] if k % 2 else [])


def _jukebox(k: int = 0) -> list:
    """A jukebox: 0 upright, 1 rocked one way, 2 the other, playing."""
    k %= 3
    box = [(0, [[-56, -90], [-56, 34], *_arc(0, 34, 56, 58, 180, 0, 8)[1:], [56, -90], [-56, -90]]), (1, [[-40, -10], [-40, 32], *_arc(0, 32, 40, 42, 180, 0, 6)[1:], [40, -10], [-40, -10]]),
           (2, _arc(0, 24, 22, 22, 0, 360, 8)), (2, [[-4, 24], [4, 24]]), (0, [[-56, -28], [56, -28]]), *[(1, [[x, -42], [x, -78]]) for x in (-30, -10, 10, 30)]]
    if k == 0:
        return box
    s = (1, -1)[k - 1]
    tune = _all(icons.ICONS["note"].draw(1), scale=0.24, dx=-s * 78, dy=56)
    return _tip(_all(box, scale=0.92, dy=-6), 17 * s, 52 * s, -90) + [(2, p) for _, p in tune]


def _arrow_board(way: int, y: float) -> list:
    return [[-54 * way, y - 15], [-54 * way, y + 15], [44 * way, y + 15], [72 * way, y], [44 * way, y - 15], [-54 * way, y - 15]]


def _both_ways(k: int = 0) -> list:
    """A signpost: 0 leaning to the right with the right-hand board out, 1 to the left with the left-hand one."""
    s = (1, -1)[k % 2]
    post = [(0, [[-5, -92], [-5, 90], [5, 90], [5, -92]]), (1, _arrow_board(s, 56)), (2, _arrow_board(-s, 14)), (1, [[-30 * s, 56], [36 * s, 56], [20 * s, 64]])]
    return _tip(post, 16 * s, 0, -92) + [(0, [[-40, -92], [40, -92]])]


def _street_lamp(k: int = 0) -> list:
    """A street lamp leaning over like somebody late home: one way, the other."""
    s = (1, -1)[k % 2]
    lamp = [(0, [[-4, -92], [-4, 36], [4, 36], [4, -92]]), (0, [[-16, 36], [-24, 74], [24, 74], [16, 36], [-16, 36]]), (0, [[-28, 74], [0, 96], [28, 74], [-28, 74]]), (1, _arc(0, 54, 7, 11, 0, 360, 6)),
            *[(1, _ray(0, 54, d, 34, 56)) for d in (0, 180, -35, 215)], (0, [[-18, -92], [-12, -74], [12, -74], [18, -92]])]
    return _tip(lamp, 21 * s, 0, -92) + [(2, [[-90, -92], [90, -92]])]


def _gumball(k: int = 0) -> list:
    """A gumball machine, tipped until they roll out: 0 straight, 1 over."""
    balls = ((-24, 20), (0, 8), (24, 20), (0, 40))
    body = [(0, _arc(0, 34, 52, 50, -62, 242, 14)), (0, [[-24, -10], [-42, -84], [42, -84], [24, -10], [-24, -10]]), (1, _rect(12, 12, 0, -46)), (0, [[-14, 84], [-14, 96], [14, 96], [14, 84]]),
            *[(1 + i % 2, _arc(x, y, 9, 9, 0, 360, 5)) for i, (x, y) in enumerate(balls)]]
    if k % 2 == 0:
        return body
    return _tip(_all(body, scale=0.92, dy=-6), 22, 40, -84) + [(1, _arc(-40, -80, 9, 9, 0, 360, 5)), (2, _arc(-74, -80, 9, 9, 0, 360, 5))]


def _heeling_boat(k: int = 0) -> list:
    """A little sailing boat, heeled right over: one tack, the other."""
    s = (1, -1)[k % 2]
    boat = [(0, [[-60, -38], [62, -38], [40, -66], [-42, -66], [-60, -38]]), (0, [[0, -38], [0, 88]]), (1, [[-6, -28], [-6, 78], [-52, -28], [-6, -28]]), (1, [[6, -28], [6, 62], [46, -28], [6, -28]]), (2, [[0, 88], [20, 82], [0, 76]])]
    return _tip(boat, 24 * s, 0, -52) + [(2, [[-98 + 28 * i, -72 + (10 if i % 2 else -6)] for i in range(8)])]


def _dominoes(k: int = 0) -> list:
    """Five dominoes: 0 the first one tips, 1 down they all go."""
    angles = ((24, 0, 0, 0, 0), (64, 56, 46, 34, 18))[k % 2]
    out = []
    for i, deg in enumerate(angles):
        x = -84 + 38 * i
        tile = [(i % 3, _rect(8, 52, x, -36))] + [(1 if i % 3 == 0 else 0, [[x - 8, -36], [x + 8, -36]])]
        out += _tip(tile, deg, x + 8, -88)
    return out + [(2, [[-98, -89], [98, -89]])]


def _cup_stack(k: int = 0) -> list:
    """A stack of cups on a tray, on one flat palm: 0 leaning out, 1 leaning back."""
    s = (1, -1)[k % 2]
    out = []
    for i in range(4):
        x, y = s * (3 * i + 4.5 * i * i), -44 + 32 * i
        cup = [(i % 3, [[-24, 0], [-18, -26], [18, -26], [24, 0], [-24, 0]]), (i % 3, [[23, -5], [36, -8], [32, -20], [19, -20]])]
        out += _all(cup, turn=-s * 6 * i, dx=x, dy=y + 14)
    return out + [(0, [[-62, -58], [62, -58]]), (1, [[-20, -60], [-10, -74], [-10, -98]]), (1, [[20, -60], [12, -74], [12, -98]])]


def _skyline(k: int = 0) -> list:
    """The whole street of houses, all leaning the same way: 0 one way, 1 the other."""
    s = (1, -1)[k % 2]
    out = []
    for i, (x, w, h, roof) in enumerate(((-70, 19, 96, 0), (-24, 20, 140, 1), (24, 20, 74, 2), (70, 19, 116, 0))):
        top = {0: [[x - w, h - 90], [x + w, h - 90]], 1: [[x - w, h - 90], [x, h - 62], [x + w, h - 90]], 2: [[x - w, h - 90], [x - w + 10, h - 72], [x + w - 10, h - 72], [x + w, h - 90]]}[roof]
        house = [(i % 3, [[x - w, -90], *top, [x + w, -90]]), *[((i + 1) % 3, _rect(5, 6, x + dx, y)) for y in range(-60, int(h) - 104, 40) for dx in (-8, 9)][:2]]
        out += _tip(house, 15 * s, x, -90)
    return _all(out, scale=0.88) + [(0, [[-98, -80], [98, -80]])]


# the verses

def _coupe(k: int = 0) -> list:
    """A sweet-coloured car on a street that is anything but level: 0 flat, 1 uphill, 2 downhill, 3 its door swung open backwards, 4 talking."""
    k %= 5
    body = [(0, [[-92, -30], [-94, -6], [-62, 4], [-36, 34], [22, 34], [46, 4], [88, -2], [92, -30], [-92, -30]]), (0, [[-46, 4], [-30, 26], [16, 26], [32, 4], [-46, 4]]),
            *[(1, _arc(x, -34, 20, 20, 90, 450, 8)) for x in (-54, 54)], (2, [[-88, -16], [86, -16]])]
    road = [(2, [[-104, -56], [104, -56]])]
    if k == 3:
        return _all(body[:1] + body[2:], dy=-14) + [(1, [[-8, 20], [-8, -40]]), (1, [[-8, 20], [48, 40], [52, -18], [-8, -40]]), (1, [[4, 10], [36, 24]])]
    if k == 4:
        return _all(body, dy=-36) + [(1, [[-10, 20], [6, 34], [-34, 34], [-34, 88], [66, 88], [66, 34], [22, 34], [-10, 20]]), *[(2, _arc(x, 60, 5, 5, 0, 360, 4)) for x in (-10, 16, 42)]]
    return _all(body + road, turn=(0, 19, -19)[k], dy=(8, 0, 0)[k])


def _soap_bar(k: int = 0) -> list:
    """A bar of soap in its suds; more bubbles on the second step."""
    bar_ = [(0, [[-62, -52], [-72, -34], [-72, -14], [-52, 2], [52, 2], [72, -14], [72, -34], [62, -52], [-62, -52]]), (1, [[-44, -18], [-32, -30], [32, -30], [44, -18], [32, -8], [-32, -8], [-44, -18]])]
    suds = ((-44, 26, 18), (0, 44, 26), (44, 22, 14), (62, 60, 12), (-62, 66, 10))[: 3 if k % 2 == 0 else 5]
    return _all(bar_, turn=-8, dy=-10) + [(2 if i % 2 else 1, _arc(x, y, r, r, 0, 360, 8)) for i, (x, y, r) in enumerate(suds)] + ([(0, _ray(-4, 48, 120, 10, 18))])


def _antler_buck(k: int = 0) -> list:
    """A stag, head on, big antlers; he tips his head on the second step."""
    head = [(0, [[-20, 14], [-26, -20], [-14, -66], [0, -78], [14, -66], [26, -20], [20, 14], [-20, 14]]), *[(0, [[s * 22, 8], [s * 56, 20], [s * 50, 0], [s * 25, -8]]) for s in (-1, 1)],
            *[(1, [[s * 12, 14], [s * 26, 44], [s * 60, 58], [s * 70, 92]]) for s in (-1, 1)], *[(1, [[s * 26, 44], [s * 20, 86]]) for s in (-1, 1)], *[(1, [[s * 60, 58], [s * 92, 60]]) for s in (-1, 1)],
            *[(1, [[s * 44, 52], [s * 44, 90]]) for s in (-1, 1)], *[(2, _arc(s * 12, -14, 4, 5, 0, 360, 4)) for s in (-1, 1)], (2, [[-8, -62], [8, -62], [0, -72], [-8, -62]])]
    return _all(head, turn=(0, -16)[k % 2])


def _three_crowns(k: int = 0) -> list:
    """Crowns: 0 one, 1 a team of three, tipped at the same angle."""
    one = [(0, [[-40, -30], [-48, 26], [-22, -2], [0, 40], [22, -2], [48, 26], [40, -30], [-40, -30]]), (1, [[-36, -16], [36, -16]])]
    tops = [(2, _arc(x, y, 5, 5, 0, 360, 4)) for x, y in ((-48, 33), (0, 47), (48, 33))]
    if k % 2 == 0:
        return _all(one + tops, scale=1.8)
    return [p for x, y, t in ((-54, -44, -14), (54, -44, -14), (0, 40, -14)) for p in _all(one, turn=t, dx=x, dy=y, scale=0.95)]


def _bean_pod(k: int = 0) -> list:
    """Six beans in a pod: 0 shut in, 1 the pod wide open."""
    fat = (30, 42)[k % 2]
    pod = [(0, [[-98, 14], *[[-98 + 196 * i / 8, 14 - 26 * math.sin(math.pi * i / 8) - fat * math.sin(math.pi * i / 8) * 0.8] for i in range(1, 8)], [98, 14]]),
           (0, [[-98, 14], *[[-98 + 196 * i / 8, 14 - 26 * math.sin(math.pi * i / 8) + fat * math.sin(math.pi * i / 8) * 0.8] for i in range(1, 8)], [98, 14], [112, 26]])]
    return _all(pod + [(1 + i % 2, _arc(-60 + 24 * i, 14 - 26 * math.sin(math.pi * (38 + 24 * i) / 196), 10, 13, 0, 360, 6)) for i in range(6)], turn=-14, scale=0.94)


def _puff_cloud(k: int = 0) -> list:
    """The wind, as on an old map: a cloud with cheeks, 0 breathing in, 1 blowing."""
    face = [(0, [[-20, -48], [-58, -46], [-84, -20], [-74, 14], [-84, 44], [-50, 66], [-22, 58], [2, 72], [24, 46], [20, 16], [32, 0], [18, -10], [22, -34], [-20, -48]]), (1, _arc(-14, 26, 9, 4, 180, 0, 3)), (1, _arc(-46, 22, 9, 4, 180, 0, 3)), (1, _arc(-22, -14, 16, 12, 130, 330, 5))]
    gusts = [(2, [[40, y], [66, y + 8], [86, y - 6], [104, y + 4]]) for y in ((-6,) if k % 2 == 0 else (18, -6, -30))]
    return face + gusts


def _big_rim(k: int = 0) -> list:
    """A big wheel, its rim all spokes: an eighth of a turn between the steps."""
    t = (0, 30)[k % 2]
    return [(0, _arc(0, 0, 96, 96, 0, 360, 18)), (0, _arc(0, 0, 74, 74, 0, 360, 14)), (2, _arc(0, 0, 14, 14, 0, 360, 6)),
            *[(1, [[74 * math.cos(math.radians(t + 60 * i - 12)), 74 * math.sin(math.radians(t + 60 * i - 12))], [14 * math.cos(math.radians(t + 60 * i)), 14 * math.sin(math.radians(t + 60 * i))],
                   [74 * math.cos(math.radians(t + 60 * i + 12)), 74 * math.sin(math.radians(t + 60 * i + 12))]]) for i in range(6)]]


def _drop_screen(k: int = 0) -> list:
    """A screen that folds down out of the roof of a car: 0 half way, 1 down and playing."""
    roof = [(0, [[-98, 62], [-70, 84], [70, 84], [98, 62]]), (0, [[-40, 84], [-40, 74], [40, 74], [40, 84]])]
    if k % 2 == 0:
        return roof + [(1, [[-60, 74], [60, 74], [84, 30], [-84, 30], [-60, 74]]), (2, [[0, 24], [0, -20], [-14, -4], [0, -20], [14, -4]])]
    return roof + [(1, _rect(80, 60, 0, 8)), (0, _rect(68, 48, 0, 8)), (2, [[-20, -20], [-20, 36], [30, 8], [-20, -20]])]


def _tv_set(k: int = 0) -> list:
    """An old television on splayed legs, rabbit ears up: 0 the picture rolling, 1 the man on it, 2 he climbs out of it."""
    k %= 3
    box = [(0, _rect(84, 56, 0, -10)), (0, _rect(58, 42, -14, -10)), (1, [[-34, 92], [0, 46], [40, 96]]), (0, [[-50, -66], [-64, -94]]), (0, [[50, -66], [64, -94]]), (1, _arc(65, 14, 8, 8, 0, 360, 5)), (1, _arc(65, -10, 8, 8, 0, 360, 5))]
    if k == 0:
        return _tip(box + [(2, [[-66, y], [-40, y + 12], [-14, y], [12, y + 12], [36, y]]) for y in (-34, -8, 12)], 8, 60, -94)
    man = _mini(27, 0, (0.4, 0.66)[k - 1], 2)
    return box + _all(man, dx=(-14, 40)[k - 1], dy=(-12, 20)[k - 1])


def _ghost_saloon(k: int = 0) -> list:
    """A long dark car with a ghost at the wheel: 0 level, 1 up on two wheels."""
    car = [(0, [[-98, -44], [-98, -10], [-48, -6], [-46, 0]]), (0, [[52, 0], [96, -8], [98, -44], [-98, -44]]), (0, [[-46, 0], [52, 0]]), *[(1, _arc(x, -48, 19, 19, 90, 450, 8)) for x in (-60, 60)], (1, [[-92, -26], [92, -26]])]
    ghost = [(2, [[-26, 0], [-26, 46], *_arc(0, 46, 26, 30, 180, 0, 6)[1:], [26, 0]]), *[(2, _arc(x, 46, 5, 8, 0, 360, 5)) for x in (-8, 12)], (2, [[26, 24], [46, 34], [40, 14], [26, 10]])]
    return _tip(car + ghost, (0, 20)[k % 2], 60, -66)


def _charm_bowl(k: int = 0) -> list:
    """Breakfast: a bowl of lucky shapes, a spoon in it; on the second step they jump."""
    up = (0, 22)[k % 2]
    bowl = [(0, [[-70, -4], [-52, -60], [-26, -80], [26, -80], [52, -60], [70, -4], [-70, -4]]), (0, [[36, -4], [84, 66], [98, 62], [90, 48], [50, -4]])]
    heart = _all([(1, icons.heart(0)[0][1][::2])], scale=0.22, dx=-46, dy=24 + up)
    moon = [(2, _arc(-8, 42 + up, 18, 18, 60, 300, 6) + _arc(0, 42 + up, 12, 15, 285, 75, 4))]
    gem = [(1, [[18, 30 + up / 2], [10, 20 + up / 2], [28, 2 + up / 2], [46, 20 + up / 2], [38, 30 + up / 2], [18, 30 + up / 2]]), (1, [[10, 20 + up / 2], [46, 20 + up / 2]])]
    shoe = [(2, _arc(-62, 66 + up / 2, 14, 16, -50, 230, 6))]
    return bowl + heart + moon + gem + shoe


def _bean_tin(k: int = 0) -> list:
    """A tin of beans: 0 shut, 1 tipped, the lid up and the beans out."""
    tin = [(0, _arc(0, 62, 44, 12, 0, 360, 10)), (0, [[-44, 62], [-44, -62], *_arc(0, -62, 44, 12, 180, 360, 6)[1:], [44, 62]]), (1, [[-44, 30], [44, 30]]), (1, [[-44, -34], [44, -34]]), (2, _all([(0, icons.arc(0, 0, 14, 20, 20, 340, 7))], turn=30)[0][1])]
    if k % 2 == 0:
        return tin
    return _all(_tip(tin, 38, 44, -70), dx=-30, dy=8, scale=0.92) + [(2, _arc(x, y, 9, 6, 0, 360, 5)) for x, y in ((62, 4), (84, -26), (66, -52), (92, -66), (44, -80))]


def _mirrorball_tilt(k: int = 0) -> list:
    """A mirror ball swinging on its wire over the floor: one side, the other, throwing light."""
    s = (1, -1)[k % 2]
    ball = [(0, [[0, 100], [0, 44]]), (0, _arc(0, 0, 44, 44, 90, 450, 14)), (1, _arc(0, 0, 18, 44, 90, 450, 8)), *[(1, [[-w, y], [w, y]]) for w, y in ((36, 24), (44, 0), (36, -24))]]
    return _all(_all(ball, dy=-100), turn=22 * s, dy=98) + [(2, _ray(-38 * s * -1 if False else 38 * s, 5, d, 54, 92)) for d in ((200, 225, 250, 275) if s > 0 else (-20, -45, -70, -95))]


def _spyglasses(k: int = 0) -> list:
    """Binoculars looking straight at you; they widen on the second step."""
    r = (30, 38)[k % 2]
    return [p for s in (-1, 1) for p in ((0, _arc(s * 44, -16, r, r, 0, 360, 10)), (1, _arc(s * 44, -16, r - 14, r - 14, 0, 360, 8)), (0, [[s * (44 - r), -6], [s * 22, 54], [s * 56, 54], [s * (44 + r), -6]]))] + [(2, _rect(12, 9, 0, 16)), (2, [[-22, 54], [-22, 66], [-54, 66], [-54, 54]]), (2, [[22, 54], [22, 66], [54, 66], [54, 54]])]


def _ice_palm(k: int = 0) -> list:
    """A palm tree frozen inside a block of ice: 0 solid, 1 beginning to drip."""
    cube = [(0, _rect(62, 62, -12, -18)), (0, [[-74, 44], [-46, 74], [80, 74], [50, 44]]), (0, [[80, 74], [80, -50], [50, -80]])]
    palm = [(1, [[-14, -72], [-6, -30], [-10, 6]]), *[(1, [[-10, 6], [-10 + a, 6 + b], [-10 + c, 6 + d]]) for a, b, c, d in ((20, 20, 42, 6), (26, 4, 40, -20), (-20, 20, -42, 6), (-26, 4, -40, -20))]]
    return _all(cube + palm, turn=-7) + ([(2, [[x, -86], [x - 4, -96], [x + 4, -96], [x, -86]]) for x in (-50, -10, 30)] if k % 2 else [(2, _ray(-52, 22, 60, 0, 20)), (2, _ray(-40, 22, 60, 0, 12))])


def _frozen_gem(k: int = 0) -> list:
    """A cut stone hung with icicles: longer on the second step."""
    d = (18, 40)[k % 2]
    gem = [(0, [[-52, 80], [52, 80], [86, 40], [0, -58], [-86, 40], [-52, 80]]), (1, [[-86, 40], [86, 40]]), (1, [[-30, 40], [0, 80], [30, 40], [0, -58], [-30, 40]])]
    return gem + [(2, [[x - 9, y], [x, y - d - e], [x + 9, y + g]]) for x, y, e, g in ((-62, 12, 6, -10), (-36, -18, 14, -10), (36, -18, 10, 10), (62, 12, 2, 10))]


def _crayons(k: int = 0) -> list:
    """A box of crayons, three of them out: 0 leaning in their box, 1 one has drawn a hill."""
    one = lambda x, t, role: _tip([(role, [[x - 11, -40], [x - 11, 44], [x - 4, 66], [x + 4, 66], [x + 11, 44], [x + 11, -40]]), (role, [[x - 11, 34], [x + 11, 34]])], t, x, -40)
    box = [(0, [[-56, -90], [-56, -10], [56, -24], [56, -90], [-56, -90]]), (0, [[-40, -52], [40, -52]])]
    out = box + _all(one(-32, -14, 0) + one(0, 4, 1) + one(32, 22, 2), dy=26)
    return out if k % 2 == 0 else _all(out, scale=0.78, dx=-16, dy=16) + [(2, [[-98, -84], [-60, -72], [-20, -84], [24, -70], [66, -84], [98, -74]])]


def _boom_trunk(k: int = 0) -> list:
    """The back of a car, the lid up, two loudspeakers in the boot; the cones jump on the second step."""
    r = (17, 24)[k % 2]
    car = [(0, [[-84, -56], [-88, 4], [88, 4], [84, -56], [-84, -56]]), (0, [[-74, 4], [-62, 74], [62, 74], [74, 4]]), (0, _rect(20, 8, 0, -44)), *[(1, _rect(10, 6, s * 66, -36)) for s in (-1, 1)], *[(0, [[s * 70, -56], [s * 70, -78], [s * 46, -78], [s * 46, -56]]) for s in (-1, 1)]]
    return car + [(2, _arc(s * 34, -6 + 24, r, r, 0, 360, 8)) for s in (-1, 1)] + ([(1, _arc(0, 22, 98, 62, a, a + 26, 3)) for a in (28, 126)] if k % 2 else [(1, _arc(s * 34, 18, 6, 6, 0, 360, 5)) for s in (-1, 1)])


def _high_block(k: int = 0) -> list:
    """A block too tall for the frame, bending away at the top: one way, the other."""
    s = (1, -1)[k % 2]
    at = lambda x, y: [x * (1 - (y + 95) / 420) + s * ((y + 95) / 190) ** 2 * 46 - 14 * s, y]
    side = lambda x: [at(x, y) for y in (-95, -45, 5, 50, 95)]
    return [(0, [*side(-40), *side(40)[::-1], at(-40, -95)]), *[(1, [at(-40, y), at(40, y)]) for y in (-62, -30, 2, 34, 66)], (1, side(0)), (2, [at(0, 95), [at(0, 95)[0] + 6 * s, 114]])]


def _needle_tower(k: int = 0) -> list:
    """A television tower with a ball near the top, over the roofs of a city: it nods."""
    t = [(0, [[-14, -90], [-5, 26]]), (0, [[14, -90], [5, 26]]), (1, _arc(0, 42, 20, 18, 0, 360, 10)), (1, [[-20, 42], [20, 42]]), (0, [[-5, 60], [0, 108], [5, 60]]), (0, [[-26, -90], [-14, -70], [14, -70], [26, -90]])]
    city = [(2, [[-98, -90], [-98, -52], [-72, -52], [-72, -66], [-46, -66], [-46, -90]]), (2, [[46, -90], [46, -58], [70, -40], [94, -58], [94, -90]])]
    return _tip(t, (13, -13)[k % 2], 0, -90) + city


def _twister(k: int = 0) -> list:
    """A whirlwind: 0 on its own, 1 with a car up in it."""
    lean = (18, -18)[k % 2]
    rings = [(0 if i % 2 else 1, _arc(math.sin(i * 1.1) * 8, 74 - 30 * i, 62 - 11 * i, 11 - i, 200, 520, 7)) for i in range(5)]
    out = _tip(rings + [(0, [[-8, -62], [6, -80], [0, -96]])], lean, 0, -96)
    return out + ([(2, s) for _, s in _all(_coupe(0)[:1] + [(0, _arc(x, -34, 20, 20, 90, 450, 5)) for x in (-54, 54)], scale=0.36, dx=58, dy=-40, turn=24)] if k % 2 else [(2, [[-90, -90], [-60, -82], [-40, -92]]), (2, [[34, -92], [58, -82], [88, -90]])])


def _dry_tap(k: int = 0) -> list:
    """A garden tap over cracked ground: 0 one last drop, 1 the drop has gone."""
    tap = [(0, [[-92, 48], [-20, 48], [18, 40], [30, 16], [30, -4], [6, -4], [6, 12], [-6, 22], [-92, 22], [-92, 48]]), (1, [[-34, 48], [-34, 70]]), (1, [[-62, 70], [-6, 70], [-6, 80], [-62, 80], [-62, 70]])]
    crack = [(0, [[-98, -70], [98, -70]]), (1, [[-40, -70], [-26, -82], [-34, -98]]), (1, [[14, -70], [26, -84], [48, -98]]), (1, [[26, -84], [10, -98]])]
    y = (-30, -56)[k % 2]
    return tap + crack + ([(2, [[18, y + 22], [8, y], [18, y - 10], [28, y], [18, y + 22]])] if k % 2 == 0 else [(2, _ray(18, -66, d, 10, 24)) for d in (30, 90, 150)])


def _open_oyster(k: int = 0) -> list:
    """An oyster and its pearl: 0 just open, 1 wide, the pearl shining."""
    up = (22, 42)[k % 2]
    ribs = lambda t: [(0, [[-60, -20], [-88, 10], [-70, 46], [-30, 64], [0, 70], [30, 64], [70, 46], [88, 10], [60, -20]]), *[(1, [[x * 0.35, -14], [x, y]]) for x, y in ((-56, 44), (0, 62), (56, 44))]]
    shell = _all(ribs(0), dy=up - 10) + _all([(0, [[-86, 0], [-72, -34], [-30, -54], [30, -54], [72, -34], [86, 0], [-86, 0]])], dy=-32)
    return shell + [(2, _arc(0, -22, 16, 16, 0, 360, 9))] + ([(2, _ray(0, -22, d, 22, 36)) for d in (30, 90, 150)] if k % 2 else [])


def _high_striker(k: int = 0) -> list:
    """The strong-man machine at the fair: 0 the mallet up, 1 down, and the bell rings."""
    post = [(0, [[24, -84], [24, 70], [48, 70], [48, -84]]), (1, _arc(36, 84, 15, 13, 0, 360, 7)), *[(0, [[24, y], [34, y]]) for y in (-50, -20, 10, 40)], (0, [[-30, -84], [80, -84], [80, -96], [-30, -96], [-30, -84]])]
    hammer = _tip([(1, [[0, 0], [0, 78]]), (1, _rect(26, 13, 0, 90))], -30, 0, 0)
    if k % 2 == 0:
        return post + _all(hammer, dx=-34, dy=-34, scale=0.8) + [(2, _rect(10, 6, 36, -70))]
    return post + _all([(1, [[-88, -40], [-22, -56]]), (1, _all([(0, _rect(13, 26))], turn=14, dx=-12, dy=-58)[0][1])]) + [(2, _rect(10, 6, 36, 58)), *[(2, _ray(36, 84, d, 24, 42)) for d in (-10, 30, 150, 190)]]


def _town_peach(k: int = 0) -> list:
    """A ripe peach with its leaf, in the heat: rays on the second step."""
    p = [(0, [[0, 52], [-28, 66], [-62, 52], [-78, 14], [-66, -34], [-28, -70], [0, -78], [28, -70], [66, -34], [78, 14], [62, 52], [28, 66], [0, 52]]), (0, [[0, 52], [-16, 16], [-12, -24], [4, -48]]), (1, [[0, 52], [4, 82]]), (1, [[4, 74], [30, 98], [66, 88], [38, 70], [4, 74]])]
    p = _all(p, turn=-10, scale=0.9)
    return p + ([(2, _ray(0, -4, d, 86, 104)) for d in (150, 180, 210, 240, 300, 330, 0)] if k % 2 else [])


def _rocker(k: int = 0) -> list:
    """A rocking chair with somebody's knitting on it: rocked back, rocked forward."""
    chair = [(0, [[-48, 88], [-34, -20], [40, -20], [44, -68]]), (0, [[-34, -20], [-42, -68]]), (0, _arc(0, 20, 94, 94, 230, 310, 7)), *[(0, [[-48 + 3 * i, 88 - 26 * i], [-66 + 3 * i, 84 - 26 * i]]) for i in range(4)]]
    ball = [(1, _arc(6, 4, 22, 22, 0, 360, 10)), (1, _arc(6, 4, 9, 22, 90, 270, 4)), (2, [[22, 22], [52, 56]]), (2, [[6, 28], [14, 70]]), (1, [[28, 0], [56, -8], [66, -40], [82, -34]])]
    return _all(chair + ball, turn=(17, -15)[k % 2], dy=-4)


def _banana(k: int = 0) -> list:
    """A banana, tipped one way, then the other."""
    one = [(0, [[-66, 62], [-58, 76], [-46, 64], [-38, 22], [-8, -14], [40, -30], [78, -26], [86, -42], [40, -66], [-14, -60], [-58, -20], [-72, 28], [-66, 62]]), (1, [[-56, 42], [-46, 4], [-10, -36], [44, -48]]), (2, [[-66, 62], [-58, 76], [-46, 64], [-66, 62]])]
    return _all(one, turn=(-14, 40)[k % 2], scale=1.1)


def _vine_monkey(k: int = 0) -> list:
    """A monkey hanging by one arm from a branch, swinging: one way, the other."""
    s = (1, -1)[k % 2]
    ape = [(0, [[0, 86], [6, 52], [16, 26]]), (0, _arc(22, 12, 20, 19, 0, 360, 9)), (1, _arc(22, 2, 11, 7, 0, 360, 6)), *[(0, _arc(22 + t * 25, 16, 7, 8, 0, 360, 5)) for t in (-1, 1)], *[(2, [[22 + t * 7, 23], [22 + t * 7, 15]]) for t in (-1, 1)],
           (0, [[12, -6], [2, -30], [10, -54], [32, -54], [40, -30], [32, -6]]), (0, [[12, -52], [-2, -72], [10, -88]]), (0, [[32, -52], [46, -70], [36, -86]]), (0, [[38, -22], [62, -8], [70, 14]]), (0, [[4, -44], [-26, -58], [-36, -34], [-22, -24]])]
    return _all(_all(ape, dy=-86), turn=18 * s, dy=86) + [(1, [[-96, 82], [-30, 90], [40, 84], [96, 92]])]


def _wonky_house(k: int = 0) -> list:
    """A crooked house, not a straight wall in it: 0 dark, 1 a lamp lit and the door ajar."""
    s = (1, -1)[k % 2]
    house = [(0, [[-52, -88], [-60, 6], [54, 14], [46, -88], [-52, -88]]), (0, [[-78, 0], [-12, 82], [72, 12], [-78, 0]]), (1, [[-10, -88], [-12, -34], [16, -32], [18, -88]]), (2, [[-44, -30], [-46, -6], [-24, -4], [-22, -28], [-44, -30]]), (2, [[-34, -30], [-35, -4]]), (0, [[26, 48], [28, 84], [46, 82], [44, 32]])]
    return _tip(house, 9 * s, 0, -88) + ([(2, _ray(-40, -16, d, 24, 40)) for d in (140, 180, 220)] if k % 2 else [(2, _arc(-10, -4, 9, 9, 0, 360, 6))]) + [(0, [[-94, -90], [94, -90]])]


def _dunked_ring(k: int = 0) -> list:
    """A doughnut over a cup of coffee: 0 above it, 1 in it, glaze running."""
    cup = [(0, [[-48, -14], [-40, -88], [40, -88], [48, -14], [-48, -14]]), (0, [[46, -28], [76, -34], [70, -66], [43, -64]])]
    ring = lambda y: [(1, _arc(0, y, 44, 38, 0, 360, 12)), (1, _arc(0, y, 14, 12, 0, 360, 7)), *[(2, _ray(28 * math.cos(math.radians(d)), y + 25 * math.sin(math.radians(d)), d + 50, -6, 6)) for d in (20, 70, 120, 165)]]
    if k % 2 == 0:
        return cup + _all(ring(50), turn=0)
    return cup + [(1, _arc(0, 6, 44, 38, -28, 208, 10)), (1, _arc(0, 10, 14, 12, 0, 360, 7)), (2, [[-40, 18], [-30, 4], [-20, 22], [-6, 30], [8, 24], [22, 28], [30, 6], [40, 20]]), (2, [[-66, 20], [-74, 36]]), (2, [[64, 20], [74, 36]]), (0, [[-22, 58], [-16, 74], [-24, 90]]), (0, [[16, 58], [22, 74], [14, 90]])]


def _gator(k: int = 0) -> list:
    """An alligator: 0 its mouth shut, a toothy smile, 1 wide open."""
    a = (0, 30)[k % 2]
    low = [(0, [[-98, -20], [-66, -34], [96, -34], [98, -20]])]
    teeth = lambda y, d: [(1, [[-6 + 14 * i, y + (0 if i % 2 == 0 else d)] for i in range(8)])]
    top = [(0, [[-30, 2], [-22, 26], [-6, 26], [2, 10], [84, 2], [96, 6], [98, -8], [-10, -14]])] + [(2, _arc(-14, 18, 5, 5, 0, 360, 5))] + teeth(-13, -10)
    back = [(0, [[-98, -20], [-84, 0], *[[-84 + 9 * i, 0 + (10 if i % 2 else 0)] for i in range(1, 7)], [-30, 2]])]
    return _all(low + back + _all(_all(top, dx=22, dy=8), turn=a, dx=-22, dy=-8) + teeth(-32, 11 if a else 8) + [(0, [[-60, -34], [-66, -56], [-48, -56]]), (0, [[10, -34], [4, -56], [22, -56]])], dy=8)


MINE = {  # name: (drawing, steps, a firmware motion that suits it, note, energy 1-5, tags)
        "tilt_tower": (_tilt_tower, 5, {8: 150}, "a round tower leaning further on every step", 3, {"story", "landmark"}),
        "shoulder_prop": (_shoulder_prop, 2, {11: 60}, "a man with his shoulder under a leaning tower, then it stands", 2, {"story", "landmark"}),
        "tall_tee": (_tall_tee, 5, {8: 160}, "a man in a long tee and a cap: straight, one shoulder down, the other, arms up, a side step", 3, {"people", "dance"}),
        "two_left_feet": (_two_left_feet, 2, {11: 150}, "a dancer getting it wrong, then falling over", 3, {"people", "playful"}),
        "dip_row": (_dip_row, 2, {8: 165}, "three dancers with the same shoulder down, then the other", 4, {"people", "dance"}),
        "rocked_jukebox": (_jukebox, 3, {8: 160}, "a jukebox upright, rocked one way, rocked the other", 3, {"music", "party"}),
        "both_ways_sign": (_both_ways, 2, {8: 165}, "a signpost leaning one way, then the other", 3, {"travel"}),
        "late_lamp": (_street_lamp, 2, {8: 160}, "a street lamp leaning one way, then the other", 2, {"night", "story"}),
        "gumball_globe": (_gumball, 2, {8: 165}, "a gumball machine, then tipped so they roll out", 3, {"food", "playful"}),
        "heeling_boat": (_heeling_boat, 2, {8: 160}, "a sailing boat heeled over on one tack, then the other", 3, {"travel", "water"}),
        "domino_fall": (_dominoes, 2, {11: 150}, "five dominoes: the first tips, then all go", 3, {"playful"}),
        "cup_stack": (_cup_stack, 2, {11: 160}, "a wobbling stack of cups, out and back", 3, {"playful"}),
        "leaning_street": (_skyline, 2, {11: 160}, "a row of houses all leaning one way, then the other", 3, {"landmark", "story"}),
        "candy_coupe": (_coupe, 5, {8: 160}, "a car: level, uphill, downhill, a door swung open, talking", 3, {"travel", "party"}),
        "soap_suds": (_soap_bar, 2, {11: 140}, "a bar of soap and its bubbles", 2, {"playful"}),
        "antler_buck": (_antler_buck, 2, {8: 160}, "a stag's head, then tipped", 3, {"animal"}),
        "crown_team": (_three_crowns, 2, {11: 120}, "one crown, then three tipped alike", 3, {"party"}),
        "six_bean_pod": (_bean_pod, 2, {8: 160}, "six beans in a pod, then the pod open", 2, {"food", "playful"}),
        "puffing_cloud": (_puff_cloud, 2, {11: 150}, "a cloud with cheeks, breathing in, then blowing", 2, {"weather", "playful"}),
        "big_rim": (_big_rim, 2, {6: 175}, "a big spoked wheel, turning", 4, {"travel"}),
        "roof_screen": (_drop_screen, 2, {11: 130}, "a screen folding down out of a car roof", 2, {"story"}),
        "rabbit_ear_tv": (_tv_set, 3, {11: 140}, "an old television: rolling, a dancer on it, the dancer climbing out", 3, {"story", "playful"}),
        "ghost_saloon": (_ghost_saloon, 2, {8: 160}, "a ghost driving a long car, then on two wheels", 3, {"playful", "travel"}),
        "charm_bowl": (_charm_bowl, 2, {11: 140}, "a breakfast bowl of lucky shapes, jumping", 3, {"food", "playful"}),
        "spilt_bean_tin": (_bean_tin, 2, {8: 165}, "a tin of beans, then tipped out", 2, {"food", "playful"}),
        "swung_mirrorball": (_mirrorball_tilt, 2, {8: 170}, "a mirror ball swinging and throwing light", 4, {"party"}),
        "spyglasses": (_spyglasses, 2, {11: 150}, "binoculars, widening", 2, {"story"}),
        "ice_palm": (_ice_palm, 2, {8: 165}, "a palm tree frozen in a block of ice, then dripping", 2, {"playful"}),
        "icicle_gem": (_frozen_gem, 2, {8: 170}, "a cut stone hung with icicles", 3, {"fashion"}),
        "crayon_box": (_crayons, 2, {11: 140}, "a box of crayons, then a hill drawn", 2, {"playful"}),
        "boom_trunk": (_boom_trunk, 2, {11: 190}, "loudspeakers in the boot of a car, jumping", 4, {"music", "party"}),
        "bent_block": (_high_block, 2, {8: 160}, "a tall block bending one way, then the other", 3, {"landmark"}),
        "nodding_needle": (_needle_tower, 2, {8: 160}, "a television tower nodding over a city", 2, {"landmark", "travel"}),
        "car_twister": (_twister, 2, {8: 185}, "a whirlwind, then with a car in it", 4, {"weather", "playful"}),
        "dry_tap": (_dry_tap, 2, {11: 130}, "a tap and its last drop over cracked ground", 2, {"weather", "story"}),
        "open_oyster": (_open_oyster, 2, {11: 140}, "an oyster opening on a pearl", 2, {"water", "fashion"}),
        "high_striker": (_high_striker, 2, {11: 150}, "a fairground hammer game: up, then the bell", 4, {"playful", "party"}),
        "town_peach": (_town_peach, 2, {8: 165}, "a peach, then shining", 3, {"food"}),
        "knit_rocker": (_rocker, 2, {11: 110}, "a rocking chair with knitting, back and forward", 1, {"calm", "story"}),
        "tipped_banana": (_banana, 2, {8: 170}, "a banana, tipped one way, then the other", 3, {"food", "playful"}),
        "vine_monkey": (_vine_monkey, 2, {8: 165}, "a monkey swinging from a branch", 3, {"animal", "playful"}),
        "wonky_house": (_wonky_house, 2, {11: 130}, "a crooked house, dark, then a lamp lit", 2, {"story"}),
        "dunked_ring": (_dunked_ring, 2, {11: 140}, "a doughnut over a cup, then dunked", 2, {"food", "playful"}),
        "smiling_gator": (_gator, 2, {8: 165}, "an alligator smiling, then wide open", 4, {"animal", "playful"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, leaning further every time it comes back ---------------------------------------------------------------------------

def leaning(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, lean=0.3) -> list[list[int]]:
    """A word standing on its feet but pushed over sideways: `lean` is how far (0.3: a third of its height), one number, or one for each letter."""
    glyphs = [g for g in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)]
    foot = min(p[1] for g in glyphs for s in g for p in s)
    slant = lambda i: lean[min(i, len(lean) - 1)] if isinstance(lean, (tuple, list)) else lean
    slanted = [[[[p[0] + slant(i) * (p[1] - foot), p[1]] for p in s] for s in g] for i, g in enumerate(glyphs)]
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


def _turned(points: list[list[int]], deg: float, x: float = 0, y: float = 0) -> list[list[int]]:
    """A finished frame hung crooked: turned by deg about (x, y)."""
    c, n = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[round(x + (p[0] - x) * c - (p[1] - y) * n), round(y + (p[0] - x) * n + (p[1] - y) * c), p[2], p[3]] for p in points]


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The held word, another way each time, and further over: (points, motion, how)."""
    k %= 7
    if k == 0:          # the first letter stands, the last is nearly down
        return leaning(WORD, ("red",), 250, 300, room - 4, 0, 10, (0.0, 0.16, 0.36, 0.62)) + _lines([[[-330, -140], [330, -140]]], "cyan"), {11: 130}, "each letter further over than the one before"
    if k == 1:          # a prop under it
        prop = _lines([[[330, -190], [214, 100]], [[190, 112], [240, 92]], [[-330, -190], [334, -190]]], "yellow")
        return leaning(WORD, ("red", "white"), 260, 262, room - len(prop), -50, -40, 0.42) + prop, {11: 130}, "with a prop to hold it up"
    if k == 2:          # a sign on one nail
        board = _lines([_rect(280, 120, 0, -40), [[-280, 80], [-250, 250], [280, 80]]], "cyan")
        return _turned(leaning(WORD, ("yellow",), 170, 232, room - len(board), 0, -40, 0.2) + board, -13), {11: 130}, "on a sign hanging by one nail"
    if k == 3:          # one way and the other
        half = (room - 2) // 2
        return leaning(WORD, ("red",), 170, 250, half, 40, 145, 0.55) + leaning(WORD, ("cyan",), 170, 250, half, -40, -145, -0.55), {11: 130}, "one way, and the other way under it"
    if k == 4:          # on a slope
        hill = _lines([[[-330, -230], [330, 40]], [[-330, -230], [330, -230], [330, 40]]], "yellow")
        return _turned(leaning(WORD, ("white", "red"), 200, 250, room - len(hill), 0, 45, 0.12), 22, 0, 0) + hill, {11: 130}, "parked on a steep street"
    if k == 5:          # the peak: every colour, one after the other going over
        rays = _lines([_ray(0, 0, d, 300, 334) for d in (20, 160, 200, 340)] + [_ray(0, 0, d, 236, 320) for d in (50, 90, 130, 230, 270, 310)], "yellow")
        return leaning(WORD, ("red", "yellow", "green", "cyan"), 270, 292, room - len(rays), 0, 0, (0.1, 0.3, 0.5, 0.7)) + rays, {11: 130}, "in every colour, going over like dominoes"
    under = _lines([[[-330, -190], [-60, -190], [0, -120], [60, -190], [330, -190]]], "purple")
    return leaning(WORD, ("cyan", "green", "yellow", "red"), 260, 296, room - len(under), 0, 30, -0.6) + under, {11: 130}, "in every colour, the other way"


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """Both words of the title, another way each time: (points, motion, how)."""
    k %= 4
    top, low = round((room - 14) * 0.62), room - 14 - round((room - 14) * 0.62)
    if k == 0:          # one shoulder up, one down
        return leaning(OVER, ("cyan",), 120, 300, top, 0, 110, 0.15) + leaning(WORD, ("red",), 190, 230, low, 60, -110, 0.4) + _lines([[[-330, 20], [-40, 20], [40, -10], [330, -10]]], "white"), {11: 130}, "the second word sliding out from under the first"
    if k == 1:          # a street sign on a bent post
        plate = _lines([_rect(322, 82, 0, 120)], "yellow")
        return _turned(leaning(OVER, ("white",), 100, 288, top, 0, 120, 0.1) + plate, 9) + leaning(WORD, ("red",), 190, 210, low, 20, -130, 0.45), {11: 130}, "a street sign knocked crooked over the word"
    if k == 2:          # propping each other up
        return leaning(OVER, ("yellow",), 130, 292, top, 10, 125, 0.45) + leaning(WORD, ("red", "cyan"), 200, 270, low, -10, -115, -0.45) + _lines([[[-330, 0], [330, 0]]], "yellow"), {11: 130}, "the two words leaning against each other"
    return leaning(OVER, SIX, 140, 318, top, 0, 125, 0.6) + leaning(WORD, SIX[::-1], 210, 280, low, 0, -115, -0.6), {11: 130}, "in every colour, both ways at once"


# --- the lists: everything tips on the song's own drum part --------------------------------------------------------------------------------

KICKS, SNARES, HATS = (0, 1.5, 2.5), (1, 3), (.5, 2, 3.5)         # beats into every bar that has drums, read off the low end and the 2-6 kHz band
BASS_WALK = (0, .75, 1.5, 2.25, 3)                                # a fill: silence on beat 1, then four of the five bass notes
ROCK = 189                                                        # cnf 8 (turning like a coin) at a half turn a beat: a picture leans the other way on the next one
UP = 64                                                           # a scene's rotate channel: 64 is upright, one unit is 2.8 degrees


def _lean(units: int, side: int) -> int:
    """The rotate value of a shape tipped by so many units to one side or the other (the shapes used look the same upside down)."""
    return UP - units if side % 2 else units


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth of a second nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, snare, hat, beat: float, beats: float) -> list[Scene]:
    """The drum part from this beat of the bar on: a step on every kick, snare and hat; a kick or a snare rocks back halfway through."""
    hits = [h / 2 for h in range(round(beat * 2), round((beat + beats) * 2 - 0.1) + 1)]
    steps = []
    for i, h in enumerate(hits):
        spec = (kick if h % 4 in KICKS else snare if h % 4 in SNARES else hat)(i)
        steps.append((h - hits[0], spec))
        if h % 4 not in HATS and h - hits[0] + .25 < beats:
            steps.append((h - hits[0] + .25, _rocked(spec)))
    return struck(tuple(at for at, _ in steps), [spec for _, spec in steps], beats)


def _rocked(spec: tuple) -> tuple:
    """The same shape tipped to the other side; one that spins jumps to another size instead."""
    group, picture, ch = spec[0], spec[1], dict(spec[2])
    turn = ch.get("rotate", UP)
    if turn <= UP:
        ch["rotate"] = UP - turn if turn != UP else 58
    else:
        ch["size"] = 70 if ch.get("size", 0) < 40 else 0
    return (group, picture, ch)


def toppling(a, b, k):
    """One sheet of light going over a little further on every hit, then up again"""
    return (lambda i: m.spec(m.LINE, color=a, rotate=_lean(4 + 6 * (i % 5), k), vmove=(222, 0)[i % 2]), lambda i: m.spec(m.CROSS, color=b, rotate=_lean(10, i + k), zoom=205),
            lambda i: m.spec(m.RAILS, color=a, rotate=_lean(8 + 4 * (i % 4), k), hmove=228))


def low_riders(a, b, k):
    """Boxes hopping on their springs, tipped at one corner and then the other"""
    return (lambda i: m.spec(m.BOX, color=a, rotate=_lean(5, i), vmove=246, size=(0, 40)[i % 2]), lambda i: m.spec(m.WEDGES, color=b, rotate=226, zoom=200),
            lambda i: m.spec(m.RAILS, color=b, rotate=_lean(6, i + 1), vmove=236))


def candy_wheels(a, b, k):
    """Wheels: a different rim on every hit, all of them spinning"""
    return (lambda i: m.spec((m.SUN, m.IRIS, m.SAW_RING)[(i + k) % 3], "arcs", color=a, rotate=(240, 172)[i % 2], hmove=(0, 226)[i % 2]), lambda i: m.spec(m.STAR12, color=b, rotate=246, zoom=200),
            lambda i: m.spec(m.RING, "arcs", color=b, size=(30, 110)[i % 2], hmove=236))


def two_step(a, b, k):
    """A hop to one side, a hop to the other: strokes that swap their slant"""
    return (lambda i: m.spec((m.DIAG, m.STAIRS)[(i + k) % 2], color=a, rotate=(UP, 32)[i % 2], hmove=(244, 226)[i % 2]), lambda i: m.spec(m.X, color=b, rotate=_lean(9, i), zoom=205),
            lambda i: m.spec(m.VEE, color=(a, b)[i % 2], rotate=(54, 10)[i % 2], hmove=236))


def tipsy_posts(a, b, k):
    """Window frames and fence posts swaying: nothing agrees with the vertical"""
    return (lambda i: m.spec(m.SIDES, color=a, rotate=_lean(5 + 3 * (i % 3), i), hmove=230), lambda i: m.spec(m.BARS, color=b, rotate=_lean(12, i + k), hmove=246),
            lambda i: m.spec(m.VLINE, color=b, rotate=_lean(9, i + 1), hmove=(222, 240)[i % 2]))


def jukebox_lights(a, b, k):
    """The lights round a jukebox: arches and rings lighting up from the outside in"""
    return (lambda i: m.spec((m.ARCHES, m.RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(0, 60, 120)[i % 3], rotate=(UP, 230, 214)[(i + k) % 3], zoom=190), lambda i: m.spec(m.STAR8, color=b, rotate=248, zoom=205),
            lambda i: m.spec(m.WAVY_RING, "arcs", color=b, size=(90, 20)[i % 2], rotate=236))


def shuffled(a, b, k):
    """Fans dropping one shoulder, then the other"""
    return (lambda i: m.spec(m.FAN5, color=a, rotate=(52, 12)[(i + k) % 2], hmove=(232, 0)[i % 2], zoom=190), lambda i: m.spec(m.HOURGLASS, color=b, rotate=_lean(12, i), hmove=240),
            lambda i: m.spec(m.Y3, color=(a, b)[i % 2], rotate=(228, 160)[i % 2]))


def neon(a, b, k):
    """Neon tubes: diamonds and octagons, one inside the other, flickering on"""
    return (lambda i: m.spec((m.DIAMOND, m.OCTAGON)[(i + k) % 2], color=a, size=(0, 70, 130)[i % 3], rotate=(208, 236)[i % 2], hmove=(0, 224)[i % 2]), lambda i: m.spec(m.STAR7, color=b, rotate=244, zoom=195),
            lambda i: m.spec((m.OCTAGON, m.DIAMOND)[(i + k) % 2], color=b, size=(110, 40)[i % 2], vmove=232))


def whirled(a, b, k):
    """The whirlwind: coils pulled from side to side"""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL)[(i + k) % 2], "arcs", color=a, rotate=(248, 178)[i % 2], hmove=(0, 230)[i % 2]), lambda i: m.spec(m.TREFOIL, color=b, rotate=246, zoom=200),
            lambda i: m.spec(m.IRIS, "arcs", color=b, rotate=240, zoom=(205, 0)[i % 2]))


def scribbled(a, b, k):
    """Crayon strokes: zigzags dashed off at every slant"""
    return (lambda i: m.spec(m.ZIGZAG, color=a, rotate=(56, 40, 8, 24)[(i + k) % 4], hmove=(246, 230)[i % 2]), lambda i: m.spec(m.SHARDS, color=b, rotate=246),
            lambda i: m.spec(m.DASH, color=(b, a)[i % 2], rotate=(50, 14)[i % 2], vmove=240))


def fairground(a, b, k):
    """The fair: blades and flowers going round, tilted"""
    return (lambda i: m.spec(m.BLADES, color=a, rotate=(244, 170)[i % 2], hmove=(0, 220)[i % 2], zoom=(195, 0)[i % 2]), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248),
            lambda i: m.spec((m.BLOOM, m.PETALS)[(i + k) % 2], "arcs", color=b, rotate=232, vmove=(224, 0)[i % 2]))


LISTS = {f.__name__: f for f in (toppling, low_riders, candy_wheels, two_step, tipsy_posts, jukebox_lights, shuffled, neon, whirled, scribbled, fairground)}


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every lit step its own colour."""
    return [s if s.group == "dots" else Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a hook never shrinks to a small drawing in the middle of the wall. The posts lean too."""
    if frame in ("posts", "stoop"):
        s = 1 if frame == "posts" else -1
        return points + m.segs([((x - 22 * s, -320), (x + 22 * s, 320)) for x in (-308, 308)], color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed, self.titles, self.rainbow = [], 0, False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.74):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 290, motion_: dict | None = None,
             frame: str = "", sign: tuple | None = None):
        """A picture on its line. sign: (text, colour, height, half-width, x, y): a number or letters beside it, and then the frame only ever bends."""
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        points = _guarded(icons.icon(name, k, colors, size, **({"each": True} if self.rainbow else {})), frame, colors[1])
        if sign:
            text, color, height, width, x, y = sign
            points = points + leaning(text, (color,), height, width, 40, x, y, 0.25)
            motion_ = {11: 120}
        self.pic(n, beat, what, points, motion_, line, f"icon:{name}", sign[0] if sign else None)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str, line: int | None = None):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look, line=line)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0):
        """One of LISTS, on the drums."""
        scenes = groove(*LISTS[name](a, b, k), beat, beats)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, LISTS[name].__doc__, f"list:{name}")

    def builtin(self, n: float, beats: float, what: str):
        """One of the projector's own animations."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=beats * BEAT):
            cue.label = what
            self._add(cue, look=BUILTINS[n])

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), **({"colors": colors} if colors else {}))[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}")

    def word(self, n: float, beat: float, k: int, line: int | None = None):
        """The held word as it is sung, printed the k-th way."""
        points, motion_, how = the_word(k, min(118, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE WORD, {how}", points, motion_, line, f"word:{k}", WORD)

    def title(self, n: float, beat: float, line: int | None = None):
        """The whole title."""
        points, motion_, how = the_title(self.titles, min(134, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", f"{OVER} {WORD}")
        self.titles += 1

    def drop(self, n: int, specs: list[tuple], what: str):
        """Dark, then a list whole on the downbeat, its steps on the first half bar of the drums. After a fill the dark is already there: the fill's own last step."""
        scenes = struck((0, .25, .5, 1, 1.25, 1.5, 1.75), [specs[0], _rocked(specs[0]), specs[1], specs[2], _rocked(specs[2]), specs[3], _rocked(specs[3])], 2)
        if self.rainbow:
            scenes = _coloured(scenes)
        cue = show.program(bar(n), what, scenes)
        if n - 1 not in FILLS:
            self.dark(bar(n) - max(BLACKOUT, cue.seconds + GAP + 0.02), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")

    def fill(self, n: int, colors: tuple, what: str):
        """The bass walks down the bar: something goes over on every note, and then it is dark until the next downbeat."""
        c = lambda i: colors[i % len(colors)]
        specs = [m.spec(m.VLINE, color=c(0), rotate=UP, hmove=226), m.spec(m.BARS, color=c(1), rotate=_lean(6, 1), hmove=236), m.spec(m.X, color=c(2), rotate=_lean(11, 0), zoom=200),
                 m.spec(m.WEDGES, color=c(3), rotate=236, zoom=205), m.spec(m.STAR12, color=c(4), rotate=248), m.OFF]
        self.play(n, 0, struck((*BASS_WALK, 3.2), specs, 4), what, "fill")

    def chant(self, n: float, beat: float, beats: float, shapes: tuple, colors: tuple, far: int, what: str, line: int | None = None):
        """The chant: upright on the beat, over on the voice, which comes half a beat after it; one side, then the other."""
        steps = []
        for i in range(round(beats * 2)):
            pic, group = shapes[i // 2 % len(shapes)]
            over = i % 2
            steps.append(m.spec(pic, group, color=colors[i // 2 % len(colors)] if over else colors[0], rotate=_lean(far, i // 2) if over else UP, hmove=(0, 240)[over], vmove=(238, 0)[over]))
        self.play(n, beat, G.fit(steps, beats), what, f"list:chant {far}", line)


W, R, Y, C = m.WHITE, m.RED, m.GOLD, m.CYAN
RYC, RCW, YRC, YCR, CYR, CRY, WRC, CWR = (("red", "yellow", "cyan"), ("red", "cyan", "white"), ("yellow", "red", "cyan"), ("yellow", "cyan", "red"), ("cyan", "yellow", "red"),
                                          ("cyan", "red", "yellow"), ("white", "red", "cyan"), ("cyan", "white", "red"))


def _hit(a: int, b: int, c: int, k: int = 0) -> list[tuple]:
    """What a downbeat opens on: a bright wheel, then three things that lean."""
    return [m.spec((m.STAR12, m.WEDGES, m.SUN)[k % 3], ("lines", "lines", "arcs")[k % 3], color=a, rotate=242), m.spec((m.X, m.HOURGLASS)[k % 2], color=b, rotate=_lean(8, k), hmove=238),
            m.spec((m.SAW_RING, m.STAR8, m.STAR12)[k % 3], ("arcs", "lines", "lines")[k % 3], color=c, rotate=230, zoom=205), m.spec((m.FAN5, m.BLADES)[k % 2], color=a, rotate=246)]


def _hook_one(s: Score) -> None:
    """The tag, then bars 0-7. Red and aqua: the town is upright until the word is sung."""
    s.dark(-1.2, "dark")
    s.play(-1, 1.15, struck((0, .25, .5, .8, 1.05), [m.spec(m.VLINE, color=W, rotate=UP, hmove=220), m.OFF, m.spec(m.VLINE, color=R, rotate=_lean(4, 0), hmove=220), m.OFF, m.spec(m.VLINE, color=C, rotate=_lean(4, 1), hmove=220)], 1.35),
           "The tag stutters: one upright beam flickers on", "tag")
    s.drop(0, _hit(R, W, C), "DROP: the bass, and the first thing goes over")
    s.icon(0, 2, "tilt_tower", 1, RCW, "The town's tower, a little out of true: 6 degrees", 1, 300, {8: ROCK})
    s.icon(1, 0, "both_ways_sign", 0, WRC, "A signpost: that way", 2, 300, motion_={8: ROCK})
    s.icon(1, 2, "both_ways_sign", 1, WRC, "And that way", 2, 300, motion_={8: ROCK})
    s.beams(2, 0, "two_step", R, C)
    s.icon(2, 2, "tall_tee", 1, RCW, "The man in the long tee drops a shoulder", 3, 300, frame="posts", motion_={8: ROCK})
    s.icon(3, 0, "tall_tee", 2, RCW, "And the other", 4, 300, frame="stoop", motion_={8: ROCK})
    s.word(3, 2, 0, 4)
    s.beams(4, 0, "toppling", C, R)
    s.icon(4, 2, "rocked_jukebox", 1, RCW, "A jukebox, rocked on one corner", 5, 295, motion_={8: ROCK})
    s.haze(5, 0, "fan_swing", ("red", "cyan"), "Haze: a fan of beams goes over with it", 6)
    s.logo(5, 2, "knot_viewfinder", ("white", "red"), {8: ROCK})
    s.beams(6, 0, "tipsy_posts", R, W)
    s.title(6, 2, 7)
    s.fill(7, (W, C, R, C, R), "The bass walks down the bar and everything goes over with it")


def _main_street(s: Score) -> None:
    """Bars 8-19: verse 1. Lemon and aqua, red for whatever leans; a thing for every line."""
    s.drop(8, _hit(Y, C, W, 1), "DROP: the verse")
    s.icon(8, 1.9, "soap_suds", 1, CYR, "Clean: a bar of soap in its suds", 9, 285, {8: 165})
    s.icon(9, 0, "tall_tee", 0, YCR, "The man in the long tee, standing straight", 10, 290)
    s.icon(9, 1.8, "tall_tee", 2, YCR, "There goes the shoulder", 10, 300, {8: 172}, "stoop")
    s.beams(9, 3.5, "shuffled", Y, C, 1.4)
    s.icon(10, 1, "antler_buck", 0, YCR, "A stag looks up", 11, 290)
    s.icon(10, 2.7, "antler_buck", 1, YCR, "He tips his head", 11, 290, {8: 170})
    s.icon(11, 0.3, "crown_team", 0, ("yellow", "red", "white"), "The drums stop: one crown, on its own", 12, 260, {11: 120})
    s.icon(11, 1.8, "crown_team", 1, ("yellow", "red", "white"), "A team of them, tipped alike", 12, 295, {11: 140})
    s.drop(12, _hit(C, Y, W, 2), "DROP: the drums are back")
    s.icon(12, 2.3, "six_bean_pod", 1, ("cyan", "yellow", "white"), "Six beans in a pod", 13, 320, {8: 172}, "posts")
    s.icon(13, 0.6, "puffing_cloud", 0, ("white", "cyan", "yellow"), "A cloud takes a breath", 14, 285)
    s.icon(13, 2.4, "puffing_cloud", 1, ("white", "cyan", "yellow"), "And blows", 14, 295, {11: 190})
    s.icon(14, 0.6, "big_rim", 0, ("cyan", "yellow", "red"), "A big wheel, going round", 15, 300, {6: 180})
    s.icon(14, 2.7, "roof_screen", 1, YCR, "A screen folds down out of the roof", 15, 290, {8: 165})
    s.icon(15, 1.0, "rabbit_ear_tv", 0, YCR, "The old television, tipping, its picture rolling", 16, 285, {8: 165})
    s.haze(15, 2.6, "ceiling_and_floor", ("cyan", "yellow"), "Haze: a ceiling and a floor of light, neither of them level", 16)
    s.icon(16, 0.8, "ghost_saloon", 0, ("cyan", "yellow", "white"), "A long dark car with a ghost at the wheel", 17, 300)
    s.icon(16, 2.6, "ghost_saloon", 1, ("cyan", "yellow", "white"), "It goes up on two wheels", 17, 300, {8: 172})
    s.icon(17, 0.6, "charm_bowl", 0, ("cyan", "yellow", "red"), "Breakfast: a bowl of lucky shapes", 18, 290, {8: 165})
    s.icon(17, 2.4, "charm_bowl", 1, ("cyan", "yellow", "red"), "They jump", 18, 295, {11: 200})
    s.builtin(18, 4, "A kangaroo, bouncing")
    s.icon(19, 0.9, "candy_coupe", 4, ("red", "white", "cyan"), "The drums stop: a car that talks", 20, 290, {11: 130})


def _showing_off(s: Score) -> None:
    """Bars 20-27: the second half of verse 1, brighter: lemon and red."""
    s.drop(20, _hit(Y, R, W), "DROP: back in")
    s.icon(20, 1.6, "candy_coupe", 3, YRC, "A car with its door on backwards", 21, 295, {8: 168})
    s.icon(20, 3.2, "spilt_bean_tin", 1, RYC, "A tin of beans, tipped out", 21, 290)
    s.icon(21, 1.5, "swung_mirrorball", 0, ("white", "cyan", "yellow"), "A mirror ball swings one way", 22, 310, {8: 165})
    s.icon(21, 3.0, "swung_mirrorball", 1, ("white", "cyan", "yellow"), "And back", 22, 310, {8: 175})
    s.icon(22, 0.7, "spyglasses", 1, YRC, "Binoculars, both eyes on you", 23, 300, {8: 170})
    s.icon(22, 2.5, "ice_palm", 0, ("cyan", "yellow", "white"), "A palm tree frozen in a block of ice", 23, 290, {8: 168})
    s.icon(23, 0.5, "icicle_gem", 0, ("white", "cyan", "cyan"), "A cut stone, a hundred of something", 24, 220, sign=("100", "yellow", 120, 130, 0, -235))
    s.icon(23, 2.3, "icicle_gem", 1, ("white", "yellow", "cyan"), "Frozen, for ages", 24, 295, {8: 175})
    s.icon(24, 0.9, "candy_coupe", 1, ("red", "white", "white"), "A car on a street that is far from level, uphill", 25, 310, {8: 165})
    s.icon(24, 2.8, "candy_coupe", 2, ("red", "white", "white"), "Downhill", 25, 310, {8: 175})
    s.icon(25, 0.8, "big_rim", 1, ("yellow", "red", "white"), "The wheel again, its lights out one by one", 26, 260, {6: 184})
    s.beams(25, 2.5, "neon", R, Y, 2.2, 1)
    s.icon(26, 0.9, "crayon_box", 0, RYC, "A box of crayons, leaning", 27, 290, {8: 168})
    s.beams(26, 2.4, "scribbled", R, Y, 1.7)
    s.icon(27, 0.3, "tall_tee", 1, YRC, "The drums stop: he does the one thing he can", 28, 295, {11: 125})
    s.icon(27, 1.8, "two_left_feet", 1, YRC, "He tries another, and over he goes", 28, 295, {11: 150})


def _hook_two(s: Score) -> None:
    """Bars 28-35. Red and lemon: the same word, and everything twice as far over."""
    s.drop(28, _hit(R, Y, W, 2), "DROP: hook 2")
    s.icon(28, 2, "tilt_tower", 2, ("red", "yellow", "yellow"), "The tower: 12 degrees", 29, 305, {8: ROCK})
    s.icon(29, 0, "late_lamp", 0, ("red", "yellow", "white"), "A street lamp, late home", 30, 305, frame="posts", motion_={8: ROCK})
    s.icon(29, 2, "heeling_boat", 1, ("red", "yellow", "white"), "A little boat, heeled right over", 30, 300, {8: ROCK})
    s.beams(30, 0, "jukebox_lights", R, Y)
    s.icon(30, 2, "dip_row", 0, ("yellow", "red", "yellow"), "Three of them now, the same shoulder down", 31, 330, motion_={8: ROCK})
    s.icon(31, 0, "dip_row", 1, ("yellow", "red", "yellow"), "And the other", 32, 330, motion_={8: ROCK})
    s.word(31, 2, 1, 32)
    s.beams(32, 0, "low_riders", Y, R)
    s.icon(32, 2, "gumball_globe", 1, RYC, "A gumball machine, tipped until they roll out", 33, 295, {8: ROCK})
    s.word(33, 0, 3, 34)
    s.logo(33, 2, "knot_pair", ("white", "yellow"), {8: ROCK})
    s.beams(34, 0, "toppling", Y, R, 2, 1)
    s.title(34, 2, 35)
    s.fill(35, (Y, R, W, Y, R), "The bass walks again: down they go, one by one")


def _no_snare(s: Score) -> None:
    """Bars 36-43: verse 2 over bass and organ; the snare is back at the end of bar 39. Aqua first."""
    s.drop(36, _hit(C, W, C, 1), "DROP: verse 2, all bass")
    s.icon(36, 1.7, "big_rim", 0, ("cyan", "white", "red"), "The wheel, faster", 37, 300, {6: 188})
    s.icon(36, 3.3, "roof_screen", 0, CWR, "A screen on its way down", 37, 290, {11: 140})
    s.icon(37, 0.9, "boom_trunk", 1, ("cyan", "white", "yellow"), "Loudspeakers in the boot", 38, 295, {11: 205})
    s.icon(37, 2.9, "bent_block", 0, ("white", "cyan", "red"), "A block so tall it has to bend", 38, 320, {8: 168})
    s.beams(38, 0.8, "tipsy_posts", C, W, 2.4, 1)
    s.icon(38, 3.3, "nodding_needle", 0, CWR, "A television tower a long way off, nodding", 39, 300, {8: 165})
    s.haze(39, 0.8, "scissor_planes", ("cyan", "white"), "Beams: two sheets of light scissor", 40)
    s.beams(39, 2.5, "two_step", W, C, 1.5)
    s.beams(40, 0, "candy_wheels", C, W, 2)
    s.icon(40, 2, "car_twister", 0, ("cyan", "white", "white"), "A whirlwind", 41, 300)
    s.icon(40, 3.6, "car_twister", 1, ("cyan", "white", "yellow"), "With a car up in it", 41, 300)
    s.icon(41, 1.2, "dry_tap", 0, ("cyan", "yellow", "white"), "A tap, one last drop, cracked ground", 42, 290, {8: 165})
    s.beams(41, 2.6, "whirled", C, W, 1.5)
    s.icon(42, 0.3, "open_oyster", 1, ("cyan", "yellow", "white"), "A pearl in its shell", 43, 295, {8: 168})
    s.icon(42, 1.9, "high_striker", 1, CYR, "The hammer comes down and rings the bell", 43, 300, {11: 190})
    s.builtin(43, 2.8, "The drums stop: a lizard")


def _peach_town(s: Score) -> None:
    """Bars 44-51: the rest of verse 2, warmer: lemon, aqua, red."""
    s.drop(44, _hit(Y, C, R), "DROP: the drums are back")
    s.icon(44, 1.8, "town_peach", 1, ("yellow", "cyan", "red"), "A ripe peach, in the heat", 45, 295)
    s.beams(44, 3.2, "fairground", Y, R, 1.4)
    s.icon(45, 0.7, "ghost_saloon", 0, ("cyan", "yellow", "white"), "The ghost drives by again", 46, 300, {8: 172})
    s.icon(45, 2.8, "ghost_saloon", 1, ("cyan", "yellow", "white"), "It has done its homework", 46, 225, sign=("ABC", "yellow", 120, 150, 0, -235))
    s.icon(46, 1.2, "rabbit_ear_tv", 1, YCR, "The man in the tee, on television", 47, 290, {8: 168})
    s.icon(46, 3.1, "rabbit_ear_tv", 2, YCR, "He climbs out of it", 47, 290, {11: 200})
    s.beams(47, 0.7, "shuffled", C, Y, 1.9, 1)
    s.icon(47, 2.7, "knit_rocker", 0, YCR, "A rocking chair and some knitting: back", 48, 300, {11: 130})
    s.icon(48, 0.2, "knit_rocker", 1, YCR, "And forward", 48, 300, {11: 130})
    s.icon(48, 1.7, "tipped_banana", 0, ("yellow", "white", "cyan"), "A banana", 49, 290)
    s.icon(48, 3.2, "vine_monkey", 0, YCR, "A monkey on a branch, swinging", 49, 310, {8: 168})
    s.icon(49, 1.2, "wonky_house", 0, CYR, "A crooked house, dark", 50, 295, {8: 165})
    s.icon(49, 2.9, "wonky_house", 1, CYR, "A lamp goes on", 50, 295, {8: 172})
    s.icon(50, 0.5, "dunked_ring", 0, ("white", "yellow", "red"), "A doughnut over a cup", 51, 290, {8: 168})
    s.icon(50, 2.2, "dunked_ring", 1, ("white", "yellow", "red"), "Dunked, glaze and all", 51, 290, {11: 190})
    s.icon(51, 0.2, "smiling_gator", 0, ("cyan", "white", "yellow"), "The drums stop: an alligator smiles", 52, 310, {11: 120})
    s.icon(51, 1.8, "smiling_gator", 1, ("cyan", "white", "yellow"), "Snap", 52, 310, {11: 160})


def _hook_three(s: Score) -> None:
    """Bars 52-59. All three colours: the whole street goes."""
    s.drop(52, _hit(R, C, Y, 2), "DROP: hook 3")
    s.icon(52, 2, "tilt_tower", 3, RYC, "The tower: 20 degrees", 53, 310, {8: ROCK})
    s.icon(53, 0, "domino_fall", 0, RYC, "Dominoes: the first one tips", 54, 310, {8: ROCK})
    s.icon(53, 2, "domino_fall", 1, RYC, "And down they all go", 54, 310, {8: ROCK})
    s.beams(54, 0, "candy_wheels", Y, R, 2, 1)
    s.icon(54, 2, "tall_tee", 4, YRC, "The man in the tee has the whole street with him", 55, 300, {8: ROCK}, "posts")
    s.icon(55, 0, "leaning_street", 0, RYC, "The houses drop a shoulder", 56, 320, motion_={8: ROCK})
    s.word(55, 2, 2, 56)
    s.beams(56, 0, "shuffled", R, C, 2, 1)
    s.icon(56, 2, "cup_stack", 0, YRC, "A stack of cups on one flat palm", 57, 300, {8: ROCK})
    s.word(57, 0, 4, 58)
    s.logo(57, 2, "knot_target", ("white", "red"), {8: ROCK})
    s.beams(58, 0, "two_step", Y, C, 2, 1)
    s.title(58, 2, 59)
    s.fill(59, (C, Y, R, Y, C), "The bass walks: the last thing still standing goes")


def _chant(s: Score) -> None:
    """Bars 60-67: bass, organ and one word over and over, half a beat late. Beams only, in the haze: upright on the beat, over on the voice."""
    line, square, row, rails = (m.VLINE, "lines"), (m.SIDES, "lines"), (m.BARS, "lines"), (m.RAILS, "lines")
    s.chant(60, 0, 4, (line,), (R,), 8, "Haze: one beam, upright on the beat, over on the voice", 61)
    s.chant(61, 0, 4, (line, square), (R, R), 11, "Haze: one beam, then a square of them", 61)
    s.chant(62, 0, 4, (square, row), (R, Y), 13, "Haze: the square, then a row", 61)
    s.chant(63, 0, 2, (row,), (Y, R), 16, "Haze: the row, further over", 62)
    s.haze(63, 2, "fan_swing", ("yellow", "red"), "Haze: a fan swings from one side of the room to the other", 62)
    s.chant(64, 0, 2, (rails, square), (Y, C), 13, "Haze: the snare is back: floor and ceiling tip, and the square", 63)
    s.haze(64, 2, "light_sheet_sweep", ("cyan",), "Haze: one sheet of light goes over", 63)
    s.chant(65, 0, 2, (row, rails), (C, Y), 18, "Haze: a row of beams, nearly flat", 63)
    s.haze(65, 2, "searchlights", ("cyan", "yellow"), "Haze: two searchlights lean apart", 63)
    s.chant(66, 0, 2, ((m.X, "lines"), row), (C, R), 14, "Haze: beams crossing, tipping", 63)
    s.haze(66, 2, "three_planes", ("red", "yellow", "cyan"), "Haze: three sheets of light at three slants", 64)
    s.fill(67, (R, Y, C, Y, W), "The bass walks up to the last hook; dark")


def _rainbow(s: Score) -> None:
    """Bars 68-75: the peak and the only rainbow. The whole town at once, as far over as it goes."""
    s.rainbow = True
    s.drop(68, _hit(R, Y, C), "DROP: hook 4, every colour in the shop")
    s.icon(68, 2, "tilt_tower", 4, SIX, "The tower: 32 degrees", 65, 315, {8: ROCK})
    s.word(69, 0, 5, 66)
    s.icon(69, 2, "leaning_street", 1, SIX, "The street, a colour a house", 66, 325, {8: ROCK})
    s.beams(70, 0, "candy_wheels", W, W, 2, 2)
    s.icon(70, 2, "dip_row", 0, SIX, "All three, a colour a limb", 67, 335, {8: ROCK})
    s.icon(71, 0, "dip_row", 1, SIX, "The other shoulder", 68, 335, {8: ROCK})
    s.logo(71, 2, "knot_rainbow", (), {8: ROCK})
    s.beams(72, 0, "fairground", W, W, 2, 1)
    s.icon(72, 2, "rocked_jukebox", 1, SIX, "The jukebox, every light on", 69, 300, {8: ROCK})
    s.icon(73, 0, "candy_coupe", 1, SIX, "The car, as steep as the street gets", 70, 320, {8: ROCK})
    s.word(73, 2, 6, 70)
    s.beams(74, 0, "jukebox_lights", W, W, 2, 1)
    s.title(74, 2, 71)
    s.play(75, 0, _coloured(struck((*BASS_WALK, 3.2), [m.spec(m.BARS, rotate=_lean(5, 0), hmove=240), m.spec(m.SUN, "arcs", rotate=240), m.spec(m.X, rotate=_lean(12, 1), zoom=205), m.spec(m.WEDGES, rotate=240, zoom=205),
           m.spec(m.STAR12, rotate=250), m.OFF], 4), 3), "The bass walks one last time, a colour a note", "fill")
    s.rainbow = False


def _propped(s: Score) -> None:
    """Bars 76-80: the credits; then the man gets his shoulder under the tower, and it stands."""
    s.drop(76, _hit(C, W, C, 1), "DROP, small: only the bass and the organ are left")
    s.pic(76, 2.8, f"Credit: {LEAD}", leaning(LEAD, ("yellow",), 150, 312, 104, 0, 20, 0.35) + _lines([[[-330, -110], [330, -110]]], "cyan"), {11: 110}, None, "credit", LEAD)
    s.pic(77, 2.8, f"Credit: {GUEST}", leaning(GUEST, ("cyan",), 170, 270, 90, 0, 20, -0.35) + _lines([[[-330, -120], [330, -120]]], "yellow"), {11: 110}, None, "credit", GUEST)
    s.icon(78, 2.5, "shoulder_prop", 0, ("cyan", "yellow", "white"), "The man in the tee gets a shoulder under the tower", None, 300, {11: 60})
    s.icon(79, 0.4, "shoulder_prop", 1, ("cyan", "yellow", "white"), "It stands up straight", None, 300, {11: 50})
    s.logo(79, 2.6, "knot_halo", ("white", "cyan"), {8: 145})
    s.dark(bar(80, 1.6), "dark")


PARTS = (_hook_one, _main_street, _showing_off, _hook_two, _no_snare, _peach_town, _hook_three, _chant, _rainbow, _propped)


def score() -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score()
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads the page. The wall is the same either way: no picture uses its words."""
    slots(lyrics)
    return show.build(show.chain(score().cues))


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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
