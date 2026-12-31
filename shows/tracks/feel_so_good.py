"""Feel So Good, Mase: one night on a music-video set, shot through a fisheye lens, and the man in the shiny suit it is all for.

    .venv/bin/python -m shows.tracks.feel_so_good             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.feel_so_good --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.feel_so_good --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.feel_so_good --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/feel-so-good.mp3, 204.867 s decoded, the row's own length)
  Tempo    Combs over the kick, the snare and the hats each fit 105.11 BPM, a beat at 0.072 s.
  Bar one  0.643 s, one beat after the combs' first tick, so bar n starts at 0.643 + 2.2833 n. Three things say so: the drums come in
           on bar 4 to the tick (9.78 s, out of near silence), the clap then falls on beats 1 and 3 (counting from 0), and the low end is loudest on
           beat 0 of all four bars of the loop. The refrains start on bars 24, 48, 72 and 80.
  Drums    One four-bar loop all the way, read by folding it over itself: KICKS and CLAPS. The lists here change on those hits.
  Holes    None before a refrain: the loop never stops, so the dark before each drop is ours. The low end thins out in bars 56-59 only
           (question and answer) and is whole again on 60. From bar 83 the song fades; it is all but gone by 88.
  Refrain  Folding three of them over each other and taking the loop off shows it plainly. Four sung hits fall ON beats 0, 1, 2 and 3 of its first
           and fifth bars and their answer on beat 3.9. The title's last word lands on the downbeat of the third bar and is held 2.5 beats.
           The seventh bar has a held word in the same place.
  Rap      Line starts come from the page's own timings, each moved to the nearest strong onset left when the loop is taken off (0.1-0.4 of a
           beat away, either side). In bars 56-59 the crowd's answer is on beats 1.1 and 1.6. Not certain: lines 4, 9, 12, 28, 32 and any word
           inside a rapped line (a quarter to half a beat).

  bars     what is heard                      what is seen
  0-3      a voice, no drums                  PURPLE. The set asleep: one work light, a slate, guests, the doors, a dial
  4-23     verse 1                            DROP: house lights. SILVER. He gets ready: shoes, a wall of sequins, a doorway too small, a notice about
                                              clothes, a tailor's tape, hoopla, coins, and a ribbon to cut
  24-31    REFRAIN 1                          DROP. GOLD. Four lamps on four beats, and there he is, in the lens
  32-47    verse 2                            ON LOCATION, gold and sea: a palm beach (built-in), a television with eyes, noses on the glass, a small boy in the
                                              same suit, a clockwork car, a daydream, an empty shelf, a banknote cut short
  48-55    REFRAIN 2                          DROP. PURPLE AND GOLD. The boy dances with him; a dancer (built-in)
  56-59    question and answer                THE FUNFAIR: a picture for each question, YES a new way for each answer
  60-71    verse 3                            DROP. NIGHT: purple and ice. A thumbprint, a see-saw, a halo on a hanger, a jet ski, a cat in shades,
                                              a rock that turns into candyfloss, a house that fills up. RISER
  72-79    REFRAIN 3                          PEAK, THE ONLY RAINBOW. Three shiny suits; a jet with balloons for a tail. RISER
  80-88    REFRAIN 4, fading                  DROP, then HAZE: the set's lights go round once more and out, one by one; the credits; the suit on its hanger

THE MOTIF is the four lamps: `four(k)` strikes on the four sung hits eight times and never with the same lamps; one beam becomes a whole rig.
THE LEAD is the man in the shiny suit. He is only talked about in verse 1, steps into the lens on the first refrain, finds a double, is three at the
peak, and at the end only the suit is left.
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints the title five ways: four on the held downbeat, the last with the credits.
COLOUR: silver white, purple and gold, with sea blue on location and at night. Three at most, but for PEAK to CALM.
TYPE: Futural seen through the fisheye (`bulge`): tall in the middle, small at the ends. Frames with letters only ever bend.
WORDS: the page is optional, read at runtime; WORDS lets a few plain words through by digest. Pictures and times are the same without it.
Lines about sex, drugs, brands or people get the set, the funfair or bread instead. No size pulse anywhere.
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

TITLE = "Feel So Good"
ARTIST = "Mase"
AUDIO = "music/feel-so-good.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "feel-so-good-lyrics.txt"
DURATION = 204.867

BPM = 105.11
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.643
END = 89
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.84                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "the set asleep"), (4, "verse 1: getting ready"), (24, "refrain 1: gold"), (32, "verse 2: on location"), (48, "refrain 2: purple"),
            (56, "question and answer"), (60, "verse 3: night"), (72, "refrain 3: RAINBOW"), (80, "refrain 4: lights out"), (86, "credits"))
DROPS = (4, 24, 48, 60, 72, 80)
PEAK, CALM = 72, 80                           # the rainbow starts on one of these bar lines and is over by the other
REFRAINS = (24, 48, 72, 80)
_seeded = random.Random("feel-so-good")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(31, 0.4): ("prog:animation_a:35", 8), (54, 0): ("prog:animation_b:2", 8)}       # (bar, beat): (a palm beach / a dancer, how many beats)
WORD = TITLE.upper()
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

SILVER, SHOW, SEA, NIGHT, SLEEP = ("white", "purple", "yellow"), ("yellow", "white", "purple"), ("yellow", "white", "cyan"), ("purple", "white", "cyan"), ("purple", "white", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2: on location' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_REFRAIN = ((0, 0.0), (1, 1.7), (2, 0.5), (2, 3.5), (4, 0.0), (5, 0.8), (6, 0.85), (6, 3.9))
_sung = lambda first: tuple((first + n, beat) for n, beat in _REFRAIN)                              # noqa: E731
ONSETS = ((0, 1.3), (0, 3.6), (1, 1.5), (2, 0.3), (2, 3.9),
          (4, 0.6), (4, 3.6), (6, 0.65), (6, 3.7), (8, 0.8), (9, 0.55), (9, 3.7), (10, 3.1), (12, 0.6), (13, 0.65), (14, 0.6), (14, 3.8),
          (16, 0.0), (17, 0.2), (17, 3.9), (18, 3.65), (19, 3.65), (20, 3.9), (22, 0.15), (22, 3.65),
          *_sung(24),
          (31, 3.5), (33, 0.1), (33, 3.4), (34, 3.6), (36, 0.2), (36, 3.65), (37, 3.9), (38, 3.65), (39, 3.65), (41, 0.1), (42, 0.4), (42, 3.85),
          (44, 0.15), (44, 3.65), (46, 1.1), (46, 3.75),
          *_sung(48),
          (56, 0.1), (56, 3.6), (57, 3.5), (58, 3.3),
          (60, 0.4), (60, 3.7), (61, 3.65), (62, 3.15), (63, 3.15), (64, 3.3), (65, 2.9), (67, 0.25), (68, 0.15), (68, 3.6), (69, 3.9), (70, 3.9),
          *_sung(72), *_sung(80), (88, 0.0))
HELD = 2                                      # the bar of a refrain on whose downbeat the title's last word is held
ANSWER = 3.9                                  # the beat on which the four hits are answered

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {3: (-1, "336074805fc8"), 15: (-1, "5694d08a2e53"), 41: (-1, "027dcc20c7ed")}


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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail or its shine, 2 a third colour ------

_arc, _all = icons.arc, icons.arrange


def _o(x: float, y: float, r: float, n: int = 8, ry: float | None = None) -> list:
    return _arc(x, y, r, r if ry is None else ry, 90, 450, n)


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _glint(x: float, y: float, r: float = 14, role: int = 1) -> list:
    """A four-pointed glint, as on polished chrome."""
    q = r * 0.22
    return [(role, [[x, y + r], [x + q, y + q], [x + r, y], [x + q, y - q], [x, y - r], [x - q, y - q], [x - r, y], [x - q, y + q], [x, y + r]])]


def _tube(a: tuple, b: tuple, c: tuple, w: float) -> list:
    """A puffy sleeve or trouser leg: a bent limb a-b-c, w wide each side, drawn round its outline."""
    def off(p, q):
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = math.hypot(dx, dy) or 1
        return -dy / d * w, dx / d * w
    n1, n2 = off(a, b), off(b, c)
    mid = ((n1[0] + n2[0]) / 2, (n1[1] + n2[1]) / 2)
    side = lambda s: [[a[0] + s * n1[0], a[1] + s * n1[1]], [b[0] + s * mid[0] * 1.15, b[1] + s * mid[1] * 1.15], [c[0] + s * n2[0], c[1] + s * n2[1]]]   # noqa: E731
    return [*side(1), *side(-1)[::-1]]


#        left elbow, left hand, right elbow, right hand, left knee, left foot, right knee, right foot, how high he is
_POSES = (((-62, 34), (-92, 62), (62, 34), (92, 62), (-28, -50), (-38, -92), (28, -50), (38, -92), 0),          # here he is: arms wide
          ((-58, 62), (-50, 98), (56, 10), (30, -8), (-34, -46), (-26, -92), (36, -52), (62, -88), 0),           # one arm up, the other on his hip
          ((-60, 60), (-78, 96), (60, 60), (78, 96), (-48, -34), (-84, -58), (48, -34), (84, -58), 6),           # off the floor
          ((-62, 22), (-34, 0), (64, 44), (98, 30), (-40, -48), (-72, -86), (24, -52), (20, -92), 0))             # pointing the way, elbow out


def _suit(k: int = 0) -> list:
    """The man in the shiny suit: 0 here he is, 1 one arm up, 2 off the floor, 3 leaning into it."""
    le, lh, re_, rh, lk, lf, rk, rf, up = _POSES[k % 4]
    out = [(0, _o(0, 74, 15, 8, 17)), (1, [[-14, 78], [14, 78]]), (0, [[-14, 54], [-42, 46], [-40, 6], [-32, -16], [32, -16], [40, 6], [42, 46], [14, 54], [0, 34], [-14, 54]]),
           (0, _tube((-36, 38), le, lh, 10)), (0, _tube((36, 38), re_, rh, 10)), (0, _tube((-17, -18), lk, lf, 13)), (0, _tube((17, -18), rk, rf, 13)),
           (1, [[-34, 24], [-8, -10]]), (1, [[-30, 40], [22, -12]]), (1, [[10, 38], [36, 8]])]
    return _all(out, dy=up)


def _boy(k: int = 0) -> list:
    """A small boy in the same suit, three sizes too big: 0 looking up, 1 dancing in it."""
    k %= 2
    a, b = (((-54, -30), (-60, -66)), ((54, -30), (60, -66))) if k == 0 else (((-60, 20), (-78, 54)), ((56, -16), (84, 4)))
    out = [(0, _o(0, 42, 26, 10)), (1, [[-22, 48], [22, 48]]), (1, _arc(0, 38, 11, 8, 200, 340, 3)), (0, [[-20, 18], [-48, 8], [-46, -48], [46, -48], [48, 8], [20, 18], [0, -4], [-20, 18]]),
           (0, _tube((-42, 0), *a, 11)), (0, _tube((42, 0), *b, 11)), (1, [[-40, -14], [-14, -44]]), (1, [[-30, 6], [18, -46]]), (1, [[14, 6], [42, -24]])]
    legs = [[-40, -48], [-46, -92], [-6, -92], [0, -62], [6, -92], [46, -92], [40, -48]] if k == 0 else [[-40, -48], [-64, -86], [-28, -96], [0, -62], [20, -94], [58, -84], [40, -48]]
    return out + [(0, legs)]


def _slate(k: int = 0) -> list:
    """The slate for take one: 0 open, 1 snapped shut."""
    out = [(0, _rect(80, 48, 0, -38)), (0, [[-80, -8], [80, -8]]), (1, [[-10, -34], [2, -24], [2, -74]]), (2, [[-64, -40], [-30, -40]]), (2, [[-64, -60], [-36, -60]])]
    arm = [(0, [[0, 0], [160, 0], [160, 20], [0, 20], [0, 0]]), *[(1, [[x, 0], [x + 14, 20]]) for x in (22, 58, 94, 130)]]
    out += _all(arm, turn=(26, 0)[k % 2], dx=-80, dy=14)
    return out + ([(1, _ray(0, 34, d, 14, 44)) for d in (45, 90, 135)] if k % 2 else [])


def _guests(k: int = 0) -> list:
    """Three guests in paper crowns, hopping in turn."""
    out = []
    for i, (x, y, r) in enumerate(((-62, -14, 26), (0, 6, 30), (62, -14, 26))):
        hop = 10 if (i + k) % 2 else 0
        out += [(0, _o(x, y + hop, r, 7)), (1, [[x + r * a, y + hop + r * b] for a, b in ((-0.75, 0.7), (-0.95, 1.5), (-0.4, 1.1), (0, 1.6), (0.4, 1.1), (0.95, 1.5), (0.75, 0.7))]), (2, _arc(x, y + hop - 4, r * 0.5, r * 0.44, 200, 340, 3)),
                (0, _arc(x, y - r - 34, r * 1.15, 34, 165, 15, 3))]
    return out


def _stage_door(k: int = 0) -> list:
    """The big doors of a studio: 0 shut, a strip of light under them, 1 open, somebody in a wide jacket standing in the light."""
    frame = [(0, [[-84, -84], [-84, 84], [84, 84], [84, -84]])]
    if k % 2 == 0:
        return frame + [(0, [[0, 84], [0, -72]]), (1, [[-84, -84], [84, -84]]), (1, [[-10, -4], [-10, 12]]), (1, [[10, -4], [10, 12]]), *[(1, _ray(x, -84, d, 6, 20)) for x, d in ((-50, 250), (0, 270), (50, 290))],
                        (0, _rect(26, 10, 0, 98))]
    man = _all([(2, _o(0, 74, 15, 7, 17)), (2, [[-14, 54], [-50, 44], [-56, -10], [-34, -12], [-36, -92], [-6, -92], [0, -40], [6, -92], [36, -92], [34, -12], [56, -10], [50, 44], [14, 54]])], scale=0.62, dy=-26)
    return frame + man + [(0, [[-84, 84], [-46, 66], [-46, -66], [-84, -84]]), (0, [[84, 84], [46, 66], [46, -66], [84, -84]]), *[(1, _ray(0, -14, d, 62, 92)) for d in (60, 90, 120)]]


def _studio_dial(k: int = 0) -> list:
    """A dial on the studio wall: nearly there, then there."""
    a = (60, 90)[k % 2]
    return [(0, _o(0, 0, 92, 16)), (1, _ray(0, 0, a + 30, 0, 44)), (1, _ray(0, 0, a, 0, 72)), *[(2, _ray(0, 0, d, 74, 86)) for d in range(0, 360, 30) if d % 90 == 0 or k % 2], (1, _o(0, 0, 6, 4))]


def _shoes(k: int = 0) -> list:
    """A pair of shoes with a shine on them: 0 side by side, 1 stepping out."""
    shoe = [(0, [[-46, 30], [-50, -14], [46, -14], [50, 0], [40, 12], [8, 18], [-10, 34], [-46, 30]]), (0, [[-50, -14], [-50, -26], [-28, -26], [-24, -18], [46, -18]]), (1, [[-6, 28], [4, 16]]), (1, [[-16, 30], [-4, 14]])]
    if k % 2:
        return _all(shoe, turn=-24, dx=-42, dy=32) + _all(shoe, dx=40, dy=-34) + _glint(84, 2, 18) + [(2, [[-98, y], [-78, y]]) for y in (-20, -40, -60)]
    return _all(shoe, dx=-28, dy=30) + _all(shoe, dx=26, dy=-34) + _glint(28, 62, 20) + _glint(86, 0, 13)


def _westward(k: int = 0) -> list:
    """A compass with its needle hard over to the west."""
    t = (180, 172)[k % 2]
    tip, tail = _ray(0, 0, t, 0, 70)[1], _ray(0, 0, t + 180, 0, 56)[1]
    side = _ray(0, 0, t + 90, 0, 13)[1]
    return [(0, _o(0, 0, 78, 14)), (0, _o(0, 0, 96, 16)), (1, [tip, side, [-side[0], -side[1]], tip]), (2, [tail, side, [-side[0], -side[1]], tail]), (1, [[-10, 96], [0, 100], [10, 96]]), (2, [[0, 78], [0, 62]]), (2, [[0, -78], [0, -62]])]


def _seat_screen(k: int = 0) -> list:
    """A car seat from behind with a screen in its headrest, and something on."""
    out = [(0, [[-60, -96], [-74, -20], [-60, 10], [60, 10], [74, -20], [60, -96]]), (0, [[-46, 22], [-52, 84], [-40, 96], [40, 96], [52, 84], [46, 22], [-46, 22]]), (0, [[-20, 22], [-20, 10]]), (0, [[20, 22], [20, 10]]), (1, _rect(34, 25, 0, 60))]
    if k % 2:
        return out + [(2, _o(0, 60, 12, 7)), *[(2, _ray(0, 60, d, 16, 23)) for d in (0, 90, 180, 270)], (0, _rect(34, 26, 0, -44))]
    return out + [(2, [[-10, 74], [-10, 46], [16, 60], [-10, 74]]), (0, _rect(34, 26, 0, -44))]


def _high_truck(k: int = 0) -> list:
    """A truck on enormous wheels: 0 standing, 1 its nose up."""
    out = [(0, [[-88, 4], [-88, 40], [-20, 40], [-20, 80], [30, 80], [52, 42], [92, 36], [94, 4], [-88, 4]]), (1, [[-6, 44], [-6, 68], [24, 68], [38, 44], [-6, 44]])]
    for x in (-52, 54):
        out += [(0, _o(x, -46, 42, 12)), (2, _o(x, -46, 15, 6)), *[(2, _ray(x, -46, d, 30, 42)) for d in (20, 140, 260)]]
    return _all(out, turn=(0, 12)[k % 2], dy=(0, 6)[k % 2])


def _sequins(k: int = 0) -> list:
    """A wall of sequins on a slant, half of them turned to the light; the other half on the second step."""
    out = []
    for r in range(4):
        for c in range(4):
            x, y = -72 + 44 * c + 12 * (r % 2), 68 - 45 * r
            out.append((1, [[x - 17, y], [x, y + 19], [x + 17, y], [x, y - 19], [x - 17, y]]) if (r + c + k) % 2 else (0, [[x - 6, y - 17], [x + 6, y + 17]]))
    return out


def _clipper(k: int = 0) -> list:
    """A tall ship in full, crisp sail; on the second step she leans."""
    out = [(0, [[-86, -44], [-62, -80], [58, -80], [94, -34], [-86, -44]]), (0, [[-38, -44], [-38, 82]]), (0, [[24, -42], [24, 94]])]
    for x, top in ((-38, 74), (24, 86)):
        out += [(1, [[x - 26, top], [x + 22, top], [x + 32, top - 48], [x - 30, top - 48], [x - 26, top]]), (1, [[x - 32, top - 56], [x + 32, top - 56], [x + 34, top - 108], [x - 34, top - 108], [x - 32, top - 56]])]
    sea = [[-100 + 25 * i, -88 + (8 if (i + k) % 2 else -6)] for i in range(9)]
    return _all(out, turn=(0, -9)[k % 2]) + [(2, sea)]


def _popcorn(k: int = 0) -> list:
    """A striped tub of popcorn, going everywhere on the second step."""
    out = [(0, [[-46, 6], [-34, -92], [34, -92], [46, 6], [-46, 6]]), (1, [[-22, 6], [-16, -92]]), (1, [[22, 6], [16, -92]]), (1, [[0, 6], [0, -92]])]
    for x, y in (((-34, 22), (0, 30), (34, 22), (-16, 48), (18, 50)) if k % 2 == 0 else ((-78, 34), (-36, 66), (2, 28), (40, 88), (78, 40))):
        out.append((2, [[x - 15, y - 6], [x - 14, y + 10], [x, y + 16], [x + 14, y + 8], [x + 13, y - 8], [x, y - 13], [x - 15, y - 6]]))
    return out


def _doorway(k: int = 0) -> list:
    """A very wide man and a narrow doorway: 0 he does not fit, 1 now he does."""
    k %= 2
    w = (40, 96)[k]
    man = [(1, _o(0, 40, 16, 8, 18)), (1, [[-16, 20], [-70, 8], [-78, -56], [-40, -58], [-42, -92], [-8, -92], [0, -62], [8, -92], [42, -92], [40, -58], [78, -56], [70, 8], [16, 20]]), (2, [[-14, 44], [14, 44]]), (2, [[-58, -6], [-26, -46]]), (2, [[10, 8], [50, -46]])]
    gap = [(0, [[s * w, 82], [s * w, -96]]) for s in (-1, 1)] + [(0, [[-w, 82], [w, 82]])]
    if k:
        return _all(man, scale=0.94) + gap + [(0, [[s * 60, 66], [s * 84, 66]]) for s in (-1, 1)] + [(0, [[s * 76, 74], [s * 86, 66], [s * 76, 58]]) for s in (-1, 1)]
    return man + gap + [(2, [[s * 92, 24], [s * 84, 40]]) for s in (-1, 1)]


def _parasol(k: int = 0) -> list:
    """A beach parasol, a towel and the sea; the sun has moved on at the second step."""
    x = (62, 76)[k % 2]
    return [(0, [[-84, 26], [-62, 62], [-22, 80], [18, 72], [48, 44], [-84, 26]]), (0, [[-18, 80], [-46, 32]]), (0, [[-18, 80], [6, 39]]), (0, [[-18, 80], [18, -72]]), (1, [[-86, -84], [-60, -62], [4, -62], [-18, -84], [-86, -84]]),
            (2, [[-100, -30], [-76, -22], [-52, -30], [-28, -22], [-4, -30]]), (2, [[30, -30], [52, -22], [76, -30], [98, -22]]), (1, _o(x, 74, 16, 8)), *[(1, _ray(x, 74, d, 21, 30)) for d in (200, 250, 300)]]


def _mausoleum(k: int = 0) -> list:
    """A domed hall on columns at the top of its steps."""
    out = [(0, [[-86, -92], [-86, -80], [-74, -80], [-74, -66], [74, -66], [74, -80], [86, -80], [86, -92], [-86, -92]]), (0, [[-66, -10], [-66, 4], [66, 4], [66, -10], [-66, -10]]), *[(0, [[x, -66], [x, -10]]) for x in (-56, -34, -12, 12, 34, 56)],
           (1, [[-34, 4], [-34, 34], [34, 34], [34, 4]]), (1, _arc(0, 34, 34, 40, 180, 0, 7)), (1, [[0, 74], [0, 92]])]
    return out + ([(2, _ray(0, 40, d, 52, 78)) for d in (20, 55, 125, 160)] if k % 2 else [(2, [[-90, 50], [-60, 50]]), (2, [[60, 62], [90, 62]])])


def _wallflower(k: int = 0) -> list:
    """A daisy leaning on the wall at a party, arms folded; on the second step it looks up."""
    y = (44, 52)[k % 2]
    petals = [[18 + r * math.cos(math.radians(22.5 * i + 90)), y + r * math.sin(math.radians(22.5 * i + 90))] for i in range(17) for r in ((44, 24)[i % 2],)]
    out = [(0, [[76, 98], [76, -92], [-90, -92]]), *[(0, [[76, a], [96, a - 14]]) for a in (70, 20, -30)], (1, petals), (2, _o(18, y, 15, 7)), (1, [[24, y - 26], [38, -10], [28, -48]]), (1, [[28, -48], [2, -66], [-2, -90]]), (1, [[28, -48], [36, -70], [28, -90]]),
           (1, [[36, 2], [12, -10], [40, -22]])]
    return out + ([(2, _arc(18, y - 2, 7, 6, 200, 340, 3))] if k % 2 else [(2, [[12, y - 6], [24, y - 6]])])


def _pillows(k: int = 0) -> list:
    """A pillow fight: 0 the two of them up, 1 they meet, and feathers fly."""
    k %= 2
    pillow = [(0, [[-40, -26], [-34, 0], [-40, 26], [0, 22], [40, 26], [34, 0], [40, -26], [0, -22], [-40, -26]]), (1, [[-22, 10], [20, 12]])]
    if not k:
        out = _all(pillow, turn=38, dx=-50, dy=18) + _all(pillow, turn=-38, dx=50, dy=18)
        feathers = ((-10, 78), (16, 58), (0, -46))
    else:
        out = _all(pillow, turn=72, dx=-32, dy=-6) + _all(pillow, turn=-72, dx=32, dy=-6)
        feathers = ((-74, 62), (-36, 84), (6, 66), (48, 86), (80, 52), (-70, -58), (74, -62))
    return out + [(2, [[x - 13, y - 5], [x - 2, y + 9], [x + 13, y + 6], [x + 2, y - 7], [x - 13, y - 5]]) for x, y in feathers]


def _notice(k: int = 0) -> list:
    """A notice on the door about clothes: 0 a bow tie, wanted, 1 a trainer, turned away."""
    out = [(0, _rect(78, 80, 0, -10)), (0, [[-30, 70], [0, 96], [30, 70]])]
    if k % 2 == 0:
        return out + [(1, [[-44, 26], [-44, -18], [-8, 0], [8, 0], [44, -18], [44, 26], [8, 10], [-8, 10], [-44, 26]]), (1, [[-8, 10], [-8, 0]]), (1, [[8, 10], [8, 0]]), (2, [[-24, -56], [-6, -74], [30, -40]])]
    return out + [(1, [[-46, 16], [-44, -28], [48, -28], [50, -12], [16, 0], [0, 22], [-20, 12], [-46, 16]]), (1, [[-44, -18], [48, -18]]), (1, [[4, 14], [-6, 4]]), (1, [[14, 4], [6, -6]]), (2, [[-64, 56], [64, -78]]), (2, [[-64, -78], [64, 56]])]


def _beret(k: int = 0) -> list:
    """A shop dummy in a beret, a striped jersey and a thin moustache."""
    tip = (0, 8)[k % 2]
    out = [(0, _arc(0, 36, 30, 36, 150, 390, 10)), (1, [[-44, 60], [-36, 82], [6, 92 + tip], [46, 78], [40, 58], [-44, 60]]), (1, [[4, 92 + tip], [8, 100 + tip]]), (2, [[-20, 20], [-8, 26], [0, 22], [8, 26], [20, 20]]), (0, [[-14, 44], [-8, 44]]), (0, [[8, 44], [14, 44]]),
           (0, [[-12, 2], [-20, -10], [-60, -22], [-68, -96], [68, -96], [60, -22], [20, -10], [12, 2]])]
    return out + [(2, [[-w, y], [w, y]]) for w, y in ((56, -34), (60, -50), (63, -66), (66, -82))]


def _fitting(k: int = 0) -> list:
    """A tailor's dummy and a tape: 0 the tape at the neck, 1 all the way down to the floor."""
    out = [(0, [[-10, 88], [-12, 70], [-44, 58], [-42, 20], [-26, -6], [-40, -36], [40, -36], [26, -6], [42, 20], [44, 58], [12, 70], [10, 88], [-10, 88]]), (0, [[0, -36], [0, -76]]), (0, [[-30, -92], [0, -76], [30, -92]]), (2, [[0, 60], [0, -30]])]
    if k % 2:
        tape = [[62, 90], [62, -92], [78, -92], [78, 90], [62, 90]]
        return out + [(1, tape), *[(1, [[62, y], [71, y]]) for y in (62, 36, 10, -16, -42, -68)], (1, [[14, 76], [62, 84]])]
    return out + [(1, _arc(0, 74, 24, 9, 180, 380, 6)), (1, [[24, 78], [60, 60], [54, 30], [76, 4]]), *[(1, _ray(x, y, 60, 0, 10)) for x, y in ((56, 48), (62, 20))], *[(2, [[x, 34], [x + 10, 44]]) for x in (-30, -14)]]


def _links(k: int = 0) -> list:
    """A gold rope of links, heavy, hanging as it would round a neck; the shine runs along it."""
    out = []
    for i in range(11):
        d = 162 + 21.6 * i
        x, y = 72 * math.cos(math.radians(d)), 22 + 92 * math.sin(math.radians(d))
        c, s = math.cos(math.radians(d + 90)), math.sin(math.radians(d + 90))
        w = 6 if i % 2 else 13
        out.append((2 if i % 2 else 0, [[x + 19 * p * c - w * q * s, y + 19 * p * s + w * q * c] for p, q in ((-1, 0), (0, 1), (1, 0), (0, -1), (-1, 0))]))
    return out + _glint(*((-64, 78), (66, 78))[k % 2], 20)


def _bread(k: int = 0) -> list:
    """The boot of a grand old car, open, with loaves sticking out of it: funny how that word can be bread."""
    out = [(0, [[-84, -12], [-88, -62], [88, -62], [84, -12], [-84, -12]]), (0, [[-84, -12], [-70, 80 - 10 * (k % 2)], [70, 80 - 10 * (k % 2)], [84, -12]]), (2, _rect(24, 10, 0, -40)), *[(2, _o(s * 66, -36, 10, 6)) for s in (-1, 1)], *[(0, [[s * 70, -62], [s * 70, -84], [s * 44, -84], [s * 44, -62]]) for s in (-1, 1)]]
    for x, t in ((-42, 14), (-6, 4), (30, -12)):
        out += _all([(1, [[-9, -14], [-11, 48], [0, 62], [11, 48], [9, -14]]), (1, [[-7, 22], [7, 32]]), (1, [[-7, 4], [7, 14]])], turn=t, dx=x, dy=0)
    return out


def _hoopla(k: int = 0) -> list:
    """Hoopla at the funfair: 0 a ring in the air, 1 three over the peg."""
    out = [(0, [[-60, -72], [60, -72], [72, -92], [-72, -92], [-60, -72]]), (0, [[-7, -72], [-7, 24], [0, 34], [7, 24], [7, -72]])]
    ring = lambda x, y, t=0: _all([(1, _arc(0, 0, 40, 13, 0, 360, 11))], turn=t, dx=x, dy=y)                                                      # noqa: E731
    if k % 2:
        return out + ring(0, -58) + ring(0, -30) + ring(0, -2, 5) + _glint(56, 42, 20, 2) + _glint(-54, 62, 14, 2)
    return out + ring(0, -58) + ring(-34, 66, -24) + [(2, [[-96, 30], [-84, 48]]), (2, [[-82, 18], [-70, 34]])]


def _gold_key(k: int = 0) -> list:
    """A big old key, and the ring it hangs from."""
    return _all([(0, _o(0, 54, 32, 10)), (0, _o(0, 54, 15, 7)), (0, [[-6, 22], [-6, -90], [6, -90], [6, 22]]), (0, [[6, -84], [36, -84], [36, -66], [24, -66], [24, -56], [36, -56], [36, -40], [6, -40]]), (2, _arc(0, 88, 22, 12, 200, 520, 8))], turn=(-18, 16)[k % 2]) + _glint(*((54, 62), (-60, 62))[k % 2], 18)


def _fingerpost(k: int = 0) -> list:
    """A signpost with one arm out to the right and one to the left."""
    d = (0, 6)[k % 2]
    return [(0, [[-5, -94], [-5, 90], [5, 90], [5, -94]]), (1, [[5, 72 + d], [68, 72 + d], [90, 54 + d], [68, 36 + d], [5, 36 + d]]), (1, [[-5, 24 - d], [-68, 24 - d], [-90, 6 - d], [-68, -12 - d], [-5, -12 - d]]), (2, [[20, 54 + d], [62, 54 + d]]), (2, [[50, 64 + d], [62, 54 + d], [50, 44 + d]]),
            (2, [[-20, 6 - d], [-62, 6 - d]]), (2, [[-50, 16 - d], [-62, 6 - d], [-50, -4 - d]]), (0, [[-60, -94], [-20, -84], [20, -84], [60, -94]])]


def _buried(k: int = 0) -> list:
    """A cross face going into the ground, a spade beside it; on the second step a flower stands there."""
    ground = [(0, [[-98, -40], [-54, -40], [-40, -24], [24, -24], [38, -40], [98, -40]])]
    spade = [(0, [[70, -30], [70, 66]]), (0, [[56, 66], [84, 66], [84, 78], [56, 78], [56, 66]]), (0, [[54, -28], [86, -28], [84, -62], [70, -78], [56, -62], [54, -28]])]
    if k % 2:
        petals = [[-8 + r * math.cos(math.radians(30 * i)), 50 + r * math.sin(math.radians(30 * i))] for i in range(13) for r in ((30, 14)[i % 2],)]
        return ground + spade + [(1, [[-8, -24], [-8, 34]]), (1, [[-8, -4], [-34, 14], [-30, -4], [-8, -4]]), (2, petals)]
    return ground + spade + [(1, _arc(-8, -20, 42, 46, 185, -5, 9)), (1, [[-34, 10], [-18, 0]]), (1, [[18, 10], [2, 0]]), (1, _arc(-8, -20, 16, 12, 160, 20, 3)), *[(2, [[-8 + x, 40], [-8 + x, 54]]) for x in (-22, 0, 22)]]


def _coins(k: int = 0) -> list:
    """Stacks of coins, growing in a hurry."""
    heights = ((2, 4, 3), (4, 7, 5))[k % 2]
    out = []
    for x, h in zip((-58, 0, 58), heights):
        out += [(0, _arc(x, -84 + 17 * j, 25, 8, 180, 360, 2)) for j in range(1, h, 2)]
        out += [(1, _arc(x, -84 + 17 * h, 25, 8, 0, 360, 7)), (0, [[x - 25, -84 + 17 * h], [x - 25, -84], [x, -92], [x + 25, -84], [x + 25, -84 + 17 * h]])]
    return out + [(2, _o(*p, 11, 6)) for p in (((-30, 66), (34, 48)) if k % 2 == 0 else ((-60, 76),))]


def _two_up(k: int = 0) -> list:
    """Two friends in an open car, hair in the wind."""
    b = (0, 7)[k % 2]
    out = [(0, [[-94, -30], [-90, 10], [-40, 14], [34, 12], [84, 2], [96, -30], [72, -30]]), (0, [[34, -30], [-38, -30]]), (0, [[-76, -30], [-94, -30]]), *[(0, _o(x, -34, 20, 8)) for x in (-56, 53)], (2, [[32, 12], [18, 46]])]
    for x in (-34, 0):
        out += [(1, _o(x, 34 + (b if x else -b / 2), 14, 7)), (1, [[x - 10, 46 + (b if x else -b / 2)], [x - 34, 54 + b], [x - 28, 42]])]
    return out + [(2, [[-100, y], [-78, y]]) for y in (64, 78)] + [(2, [[100, -14], [108, -14]])]


def _ribbon(k: int = 0) -> list:
    """A ribbon across the way in, and scissors: 0 open, 1 snip."""
    k %= 2
    a = (26, 6)[k]
    blade = lambda s: _all([(0, [[0, 0], [58, 5], [64, 0], [0, -6]]), (0, _o(-36, s * -12, 17, 6, 13)), (0, [[-20, s * -6], [0, 0]])], turn=s * a)                       # noqa: E731
    cut = _all(blade(1) + blade(-1), dx=(-24, -14)[k], dy=0)
    post = [(2, [[s * 94, -88], [s * 94, 56]]) for s in (-1, 1)] + [(2, _o(s * 94, 66, 9, 5)) for s in (-1, 1)]
    if k:
        return cut + post + [(1, [[-94, 36], [-60, 14], [-52, -22], [-34, -52], [-42, -70]]), (1, [[94, 36], [70, 14], [66, -22], [44, -52], [54, -70]])] + _glint(58, 40, 16) + _glint(4, 62, 20)
    return cut + post + [(1, [[-94, 36], [-50, 34], [0, 40], [94, 36]]), (1, [[-94, 22], [-50, 20], [0, 26], [94, 22]])]


def _grin_bulb(k: int = 0) -> list:
    """A light bulb with a smile: 0 pleased, 1 beaming, 2 beside itself."""
    k %= 3
    out = [(0, [*_arc(0, 22, 46, 48, 300, -120, 13)]), (0, [[23, -20], [20, -46], [-20, -46], [-23, -20]]), (2, [[-19, -56], [19, -56]]), (2, [[-15, -66], [15, -66]]), (1, _arc(-16, 30, 7, 10, 180, 0, 4)), (1, _arc(16, 30, 7, 10, 180, 0, 4)),
           (1, _arc(0, 12, 24, (12, 20, 24)[k], 190, 350, 6))]
    return out + [(1, _ray(0, 22, d, 60, (74, 84, 88 if d % 60 else 78)[k])) for d in ((30, 90, 150), (0, 45, 90, 135, 180), (0, 30, 60, 90, 120, 150, 180))[k]]


def _no_swaps(k: int = 0) -> list:
    """Two arrows changing places, with a line through it: no swaps."""
    t = (0, 20)[k % 2]
    arrows = []
    for a in (30, 210):
        end = _arc(0, 0, 44, 44, a + t, a + 128 + t, 6)
        (x, y), h = end[-1], a + 128 + t + 90
        arrows += [(1, end), (1, [_ray(x, y, h + 145, 0, 22)[1], [x, y], _ray(x, y, h - 145, 0, 22)[1]])]
    return [(0, _o(0, 0, 90, 16)), (0, [_ray(0, 0, 135, 0, 90)[1], _ray(0, 0, 315, 0, 90)[1]])] + arrows


def _telly(k: int = 0) -> list:
    """A television set with greedy eyes: 0 looking at your drink, 1 its tongue out for it."""
    x = (6, -6)[k % 2]
    out = [(0, [[-72, -52], [-72, 50], [36, 50], [36, -52], [-72, -52]]), (0, [[-34, 50], [-56, 90]]), (0, [[-10, 50], [14, 90]]), (0, [[-56, -52], [-62, -70]]), (0, [[20, -52], [26, -70]])]
    for cx in (-42, 6):
        out += [(1, _o(cx, 16, 18, 8)), (1, _o(cx + x + 2, 14, 5, 4))]
    glass = [(2, [[56, 26], [62, -66], [88, -66], [94, 26], [56, 26]]), (2, [[60, 4], [90, 4]]), (2, [[74, 4], [84, 56], [98, 60]])]
    mouth = [(1, [[-46, -20], [14, -20], [6, -32], [-4, -48], [-20, -48], [-24, -30], [-46, -20]])] if k % 2 else [(1, _arc(-16, -14, 28, 16, 200, 340, 5))]
    return out + mouth + glass


def _noses(k: int = 0) -> list:
    """Two small children with their noses against a window."""
    out = [(0, _rect(92, 72, 0, 12)), (0, [[-100, -62], [100, -62]])]
    for s in (-1, 1):
        x, y = s * 40, -4 + (8 if (s > 0) == bool(k % 2) else 0)
        out += [(1, _arc(x, y, 30, 34, 215, -35, 9)), (1, [[x - 11, y + 2], [x - 11, y + 14]]), (1, [[x + 11, y + 2], [x + 11, y + 14]]), (2, _o(x, y - 8, 7, 5, 5)), (1, [[x - 26, y + 22], [x, y + 28], [x + 26, y + 22]]), (2, [[x - 38, -40], [x - 34, -26], [x - 22, -26], [x - 18, -40]]), (2, [[x + 18, -40], [x + 22, -26], [x + 34, -26], [x + 38, -40]])]
    return out


def _rotunda(k: int = 0) -> list:
    """A white dome with a wing on either side and a flag."""
    f = (0, 8)[k % 2]
    return [(0, [[-98, -64], [-98, -24], [-46, -24], [-46, -8], [46, -8], [46, -24], [98, -24], [98, -64], [-98, -64]]), (0, [[-34, -8], [-34, 18], [34, 18], [34, -8]]), (0, _arc(0, 18, 34, 44, 180, 0, 8)), (1, [[0, 62], [0, 96]]), (1, [[0, 96], [28, 90 + f], [0, 78]]), *[(1, [[x, -8], [x, 18]]) for x in (-18, 0, 18)],
            *[(2, [[x, -58], [x, -30]]) for x in (-82, -64, 64, 82)], *[(0, [[x, -64], [x, -24]]) for x in (-30, 0, 30)]]


def _runabout(k: int = 0) -> list:
    """A little open two-seater with wire wheels, all chrome."""
    out = [(0, [[-96, -28], [-94, 2], [-60, 14], [-26, 10], [-18, 0], [10, 0], [20, 14], [78, 8], [96, -8], [96, -28], [78, -28]]), (0, [[34, -28], [-36, -28]]), (0, [[-80, -28], [-96, -28]]), (2, [[20, 14], [6, 42], [12, 44], [30, 13]])]
    for x in (-58, 56):
        out += [(0, _o(x, -32, 23, 9)), *[(1, _ray(x, -32, d + 22 * (k % 2), -20, 20)) for d in (0, 45, 90, 135)]]
    return out + _glint(*((62, 28), (-70, 34))[k % 2], 18)


def _teeth(k: int = 0) -> list:
    """Clockwork teeth on two feet: 0 open, 1 shut, still talking."""
    gap = (18, 0)[k % 2]
    out = []
    for s in (1, -1):
        y = s * (gap / 2 + 2)
        out += [(0, [[-60, y + s * 34], [-66, y], [66, y], [60, y + s * 34], [0, y + s * 44], [-60, y + s * 34]]), *[(1, [[x, y], [x, y + s * 24]]) for x in (-44, -22, 0, 22, 44)]]
    low = -(gap / 2 + 40)
    return _all(out, dy=8) + [(2, [[s * 30, low], [s * 34, -78], [s * 62, -78], [s * 58, -66], [s * 40, -64]]) for s in (-1, 1)] + [(2, [[66, 8], [82, 8]]), (2, _o(92, 8, 10, 6, 16))]


def _quarter(k: int = 0) -> list:
    """A pie, and a quarter of it on its way out."""
    d = (16, 34)[k % 2]
    out = [(0, _arc(-8, -8, 78, 78, 90, 360, 14)), (0, [[70, -8], [-8, -8], [-8, 70]]), (1, _arc(-8, -8, 62, 62, 100, 350, 11)), (0, [[-8 + d, -8 + d], [-8 + d, 70 + d]]), (0, [*_arc(-8 + d, -8 + d, 78, 78, 90, 0, 6), [-8 + d, -8 + d]])]
    return out + [(2, [[x, y], [x + 8, y + 12]]) for x, y in ((-50, 8), (-30, -44), (18, -50), (-58, -32), (10 + d, 14 + d))]


def _boot(k: int = 0) -> list:
    """A worn-out boot, its sole flapping as if it had something to say."""
    a = (0, 16)[k % 2]
    out = [(0, [[-52, 84], [-46, -6], [-50, -40], [66, -34], [84, -16], [70, 6], [20, 16], [2, 38], [6, 86], [-52, 84]]), (1, _all([(0, [[-50, -46], [84, -38], [88, -52], [-20, -62], [-50, -62], [-50, -46]])], turn=-a, dy=-a * 0.8)[0][1]), *[(1, [[-4, y], [16, y + 5]]) for y in (62, 46, 30)], (2, [[36, 6], [44, -8], [56, -2]])]
    return out + [(2, [[74, -44], [76, -36]]), (2, [[60, -46], [62, -38]])] + ([(2, [[92, -30], [100, -20]]), (2, [[96, -46], [108, -44]])] if k % 2 else [])


def _clockwork_car(k: int = 0) -> list:
    """A clockwork car, the key in its roof a quarter round on the second step."""
    out = [(0, [[-90, -30], [-90, 2], [-54, 10], [-34, 42], [30, 42], [52, 10], [90, 2], [90, -30], [-90, -30]]), (2, [[-26, 12], [-18, 32], [-2, 32], [-2, 12], [-26, 12]]), (2, [[8, 12], [8, 32], [22, 32], [36, 12], [8, 12]]), *[(0, _o(x, -36, 20, 8)) for x in (-52, 52)], (1, [[0, 42], [0, 62]])]
    w = (30, 12)[k % 2]
    return out + [(1, [[0, 62], [-w, 90], [-w * 1.2, 72], [0, 62], [w, 90], [w * 1.2, 72], [0, 62]]), *[(1, [[-104, y], [-96 + 8 * (k % 2), y]]) for y in (-6, -22)]]


def _daydream(k: int = 0) -> list:
    """A cloud of a thought with a car in it; on the second step the car shines."""
    cloud = [[-60, -14], [-88, 0], [-90, 34], [-66, 46], [-58, 74], [-22, 78], [0, 94], [34, 80], [60, 82], [78, 54], [94, 36], [84, 2], [54, -10], [20, -22], [-22, -22], [-60, -14]]
    car = _all([(1, [[-90, -26], [-88, 4], [-50, 12], [-28, 44], [30, 44], [50, 12], [90, 0], [90, -26], [-90, -26]]), (1, _o(-50, -30, 20, 6)), (1, _o(50, -30, 20, 6))], scale=0.52, dy=28)
    out = [(0, cloud), *car, (0, _o(-34, -48, 13, 6, 9)), (0, _o(-56, -74, 8, 5, 6))]
    return out + (_glint(38, 62, 20, 2) + _glint(-46, 52, 13, 2) if k % 2 else [(2, _o(-74, -92, 5, 4, 4))])


def _compact(k: int = 0) -> list:
    """A powder compact, open, and a lipstick beside it."""
    return [(0, _arc(-28, -34, 52, 20, 0, 360, 12)), (0, _o(-28, 40, 48, 13)), (1, _o(-28, 40, 36, 11)), (0, [[-34, -14], [-34, -8]]), (0, [[-22, -14], [-22, -8]]), (1, [[-48, 32], [-24, 60]]), (1, [[-34, 26], [-14, 48]]), (2, [[52, -70], [52, -16], [84, -16], [84, -70], [52, -70]]), (2, [[57, -16], [57, 6], [79, 6], [79, -16]]), (1, [[60, 6], [60, 30 + 14 * (k % 2)], [76, 42 + 14 * (k % 2)], [76, 6]])] + _glint(20, 82, 14, 2)


def _shelf(k: int = 0) -> list:
    """A shelf of prizes; on the second step there is nothing on it but a cobweb."""
    out = [(0, [[-94, -40], [94, -40], [94, -54], [-94, -54], [-94, -40]]), *[(0, [[x, -54], [x, -84], [x + s * 22, -54]]) for x, s in ((-70, 1), (70, -1))]]
    if k % 2:
        web = [_ray(-94, 70, d, 0, 70) for d in (0, -30, -60, -90)]
        return out + [(1, w) for w in web] + [(1, [_ray(-94, 70, d, 0, r)[1] for d in (0, -30, -60, -90)]) for r in (30, 54)] + [(2, _o(20, 0, 9, 6)), (2, [[20, 9], [20, 70]]), *[(2, [[20 + s * 8, y], [20 + s * 20, y + 7]]) for s in (-1, 1) for y in (4, -4)]]
    cup = [(1, [[-22, 44], [-18, 6], [-6, -6], [-6, -22], [-18, -32], [18, -32], [6, -22], [6, -6], [18, 6], [22, 44], [-22, 44]]), (1, _arc(-22, 26, 13, 13, 100, 270, 4)), (1, _arc(22, 26, 13, 13, 80, -90, 4))]
    return out + _all(cup, scale=1.25, dy=0) + [(2, _o(-62, -2, 20, 8)), (2, [[-72, -20], [-76, -40]]), (2, [[-52, -20], [-48, -40]]), (2, [[48, -40], [48, 20], [80, 20], [80, -40]]), (2, _o(64, 2, 9, 5))]


def _mail_order(k: int = 0) -> list:
    """A mail-order book, open: a car, a clock, a shirt, a ring; a page turning on the second step."""
    out = [(0, [[0, -50], [-40, -40], [-94, -50], [-94, 50], [-40, 60], [0, 50], [40, 60], [94, 50], [94, -50], [40, -40], [0, -50]]), (0, [[0, 50], [0, -50]])]
    things = [(1, [[-78, 18], [-78, 28], [-66, 38], [-40, 38], [-30, 28], [-30, 18], [-78, 18]]), (1, _o(-54, -16, 16, 7)), (1, [[-54, -8], [-54, -16], [-46, -16]]), (2, [[34, 40], [22, 32], [28, 24], [32, 28], [32, 10], [60, 10], [60, 28], [64, 24], [70, 32], [58, 40], [34, 40]]), (2, _o(46, -20, 13, 7)), (2, [[40, -8], [46, 2], [52, -8]])]
    return out + things + ([(0, [[0, 50], [26, 88], [66, 92], [50, 58]])] if k % 2 else [])


def _six_cars(k: int = 0) -> list:
    """Six cars, parked in two rows of three; they pull out on the second step."""
    out = []
    for i in range(6):
        x, y = (-64, 0, 64)[i % 3] + ((6, -6)[i // 3] if k % 2 else 0), (38, -40)[i // 3]
        out += [(i % 3, [[x - 28, y - 10], [x - 28, y + 6], [x - 16, y + 9], [x - 8, y + 24], [x + 12, y + 24], [x + 18, y + 9], [x + 28, y + 4], [x + 28, y - 10], [x - 28, y - 10]])]
    return out + [(1, [[-98, y], [98, y]]) for y in (12, -66)]


def _star_switch(k: int = 0) -> list:
    """A big switch on the wall marked with a star: 0 off, 1 on, and the star lights."""
    k %= 2
    star = [[r * math.cos(math.radians(90 + 45 * i)), 34 + r * math.sin(math.radians(90 + 45 * i))] for i in range(9) for r in ((38, 14)[i % 2],)]
    lever = [(1, [[-7, -52], [-10, (-88, -20)[k]], [10, (-88, -20)[k]], [7, -52]])]
    return [(0, _rect(64, 96)), (2 if not k else 1, star), (0, _rect(16, 34, 0, -54)), *lever] + ([(1, _ray(0, 34, d, 74, 98)) for d in (20, 160, 0, 180)] if k else [])


def _big_chair(k: int = 0) -> list:
    """An office chair with a back like a throne; it swivels."""
    s = (1, -1)[k % 2]
    out = [(0, [[-34, -14], [-44, 60], [-30, 92], [30, 92], [44, 60], [34, -14], [-34, -14]]), *[(1, _arc(x, y, 3, 3, 0, 360, 3)) for x, y in ((-16, 62), (16, 62), (0, 40), (-16, 18), (16, 18))], (0, [[-46, -14], [46, -14], [50, -32], [-50, -32], [-46, -14]]),
           (0, [[-58, -20], [-60, 14], [-36, 16]]), (0, [[58, -20], [60, 14], [36, 16]]), (0, [[0, -32], [0, -62]]), (0, [[-50, -84], [0, -62], [50, -84]]), *[(2, _o(x, -90, 6, 4)) for x in (-50, 0, 50)]]
    return _all(out, dx=4 * s) + [(2, _arc(0, -62, 78, 18, (200, 290)[k % 2], (250, 340)[k % 2], 4))]


def _garbled(k: int = 0) -> list:
    """A speech bubble full of scribble."""
    s = (1, -1)[k % 2]
    wave = [[-66 + 11 * i, 26 + s * (20 if i % 2 else -16) * (0.6 + 0.4 * math.sin(i))] for i in range(13)]
    return [(0, [[-92, -30], [-92, 78], [-78, 92], [78, 92], [92, 78], [92, -30], [78, -44], [-14, -44], [-56, -88], [-46, -44], [-78, -44], [-92, -30]]), (1, wave), (2, icons._coil(1.6, 3, 17, 8, 90 * k)), (1, [[-60, -16], [-30, -16]]), (1, [[34, -18], [40, -8], [48, -24], [56, -10]])]


def _short_note(k: int = 0) -> list:
    """A banknote that has been cut very short, and a ruler to prove it."""
    x = (10, -16)[k % 2]
    return [(0, [[-84, 52], [x, 52], [x - 10, 34], [x + 4, 18], [x - 10, 2], [x, -14], [-84, -14], [-84, 52]]), (2, _o(-50, 19, 17, 8)), (2, [[-74, 42], [-66, 42]]), (2, [[-74, -4], [-66, -4]]), (1, [[-92, -40], [92, -40], [92, -72], [-92, -72], [-92, -40]]), *[(1, [[a, -40], [a, -52 - 6 * (i % 2)]]) for i, a in enumerate((-66, -40, -14, 12, 38, 64))],
            *[(0, [[a, 52], [a + 14, 52]]) for a in (28, 56)], *[(0, [[a, -14], [a + 14, -14]]) for a in (28, 56)], (0, [[84, 30], [84, 8]])]


def _sun_hats(k: int = 0) -> list:
    """Three ladies in very wide hats."""
    out = []
    for i, (x, y) in enumerate(((-62, -14), (0, 14), (62, -14))):
        t = (10, -10)[(i + k) % 2]
        out += _all([(1, [[-36, 0], [-16, 8], [-14, 26], [14, 26], [16, 8], [36, 0], [0, -7], [-36, 0]]), (2, [[-15, 13], [15, 13]])], turn=t, dx=x, dy=y + 26) + [(0, _arc(x, y + 16, 16, 24, 200, 340, 5)), (0, _arc(x, y - 58, 30, 42, 160, 20, 4)), (2, [[x - 5, y + 2], [x + 5, y + 2]])]
    return out


def _peaked_cap(k: int = 0) -> list:
    """A driver's peaked cap over a steering wheel."""
    out = [(0, [[-52, 40], [-66, 66], [-40, 90], [40, 90], [66, 66], [52, 40], [-52, 40]]), (0, [[-52, 40], [-60, 26], [0, 14], [60, 26], [52, 40]]), (1, _o(0, 66, 10, 6)), (1, [[-54, 50], [54, 50]])]
    return out + _all([(0, _o(0, 0, 46, 12)), (2, _o(0, 0, 12, 6)), *[(2, _ray(0, 0, d, 12, 46)) for d in (90, 210, 330)]], turn=(-20, 25)[k % 2], dy=-46)


def _mixtape(k: int = 0) -> list:
    """A cassette whose tape has got out."""
    out = [(0, [[-88, -22], [-88, 78], [88, 78], [88, -22], [-88, -22]]), (1, _rect(64, 24, 0, 36)), *[(2, _o(s * 34, 34, 13, 7)) for s in (-1, 1)], (0, [[-46, -22], [-38, 0], [38, 0], [46, -22]])]
    s = (1, -1)[k % 2]
    return out + [(2, [[-30, -22], [-44, -46], [-20 * s, -58], [20, -44], [44 * s, -62], [10, -84], [-30, -74], [-62, -90]]), (2, [[30, -22], [58, -46], [74, -74], [60, -92]]), *[(2, _ray(s_ * 34, 34, d, 0, 13)) for s_ in (-1, 1) for d in (30 + 60 * (k % 2),)]]


def _jack(k: int = 0) -> list:
    """A jack-in-the-box: 0 the lid shut, the handle turning, 1 out he comes."""
    k %= 2
    box = [(0, _rect(46, 34, 0, -58)), (2, [[-24, -42], [0, -74], [24, -42]]), (1, [[46, -58], [66, -58], [66, (-34, -82)[k]], [80, (-34, -82)[k]]])]
    if not k:
        return box + [(0, [[-50, -24], [50, -24], [44, -10], [-44, -10], [-50, -24]]), *[(1, [[x, 6 + a], [x, 26 + a]]) for x, a in ((-26, 0), (0, 10), (26, 0))]]
    spring = [[(-20, 20)[i % 2], -24 + 10 * i] for i in range(6)]
    return box + [(0, [[-46, -24], [-90, 4]]), (1, spring), (0, _o(4, 54, 24, 10)), (1, _arc(4, 50, 13, 12, 190, 350, 4)), (1, [[-6, 62], [-3, 62]]), (1, [[11, 62], [14, 62]]), (2, [[-18, 66], [-52, 78], [-34, 96], [-4, 78], [4, 102], [14, 78], [44, 96], [60, 76], [27, 66]]), (2, _o(4, 53, 4, 4))]


def _own_print(k: int = 0) -> list:
    """A thumbprint: on the second step its ridges run on further down."""
    low = 8 * (k % 2)
    out = [(0, _arc(0, 0, 66, 92, 90, 450, 16))]
    for i, r in enumerate((14, 28, 42, 54)):
        out.append((1 if (i + k) % 2 else 2, [*_arc(0, 12, r, r * 1.2, 200, -20, 6), [r * 0.96, -20 - r * 0.7 - low]]))
    return out + [(1, [[0, 12], [0, -34]]), (1, [[-16, -10], [-16, -58]]), (2, [[16, -44], [14, -70]])]


def _see_saw(k: int = 0) -> list:
    """Two people on a see-saw, one up and one down, then the other way about."""
    t = (14, -14)[k % 2]
    plank = [(0, [[-96, 0], [96, 0]])]
    for s in (-1, 1):
        plank += [(1 if s < 0 else 2, _o(s * 76, 54, 14, 7)), (1 if s < 0 else 2, [[s * 76, 40], [s * 78, 6], [s * 54, 2], [s * 50, -20]]), (1 if s < 0 else 2, [[s * 76, 30], [s * 52, 20], [s * 50, 0]])]
    return _all(plank, turn=t, dy=-18) + [(0, [[-24, -80], [0, -18], [24, -80], [-24, -80]]), (0, [[-96, -80], [96, -80]])]


def _hanger(k: int = 0) -> list:
    """The suit on its hanger: 0 a halo over it, 1 under one lamp, the set empty."""
    k %= 2
    out = [(0, [[-14, 50], [-50, 34], [-62, -24], [-42, -28], [-36, 2], [-36, -40], [36, -40], [36, 2], [42, -28], [62, -24], [50, 34], [14, 50], [0, 18], [-14, 50]]), (0, [[-28, -40], [-32, -96], [-4, -96], [0, -56], [4, -96], [32, -96], [28, -40]]), (2, [[-34, 42], [0, 60], [34, 42]]), (2, [[0, 60], [0, 70], [10, 76], [4, 86], [-6, 80]]),
           (1, [[-34, 20], [-10, -14]]), (1, [[-34, -8], [-8, -38]]), (1, [[12, 12], [34, -18]])]
    if k:
        return out + [(1, [[-14, 98], [-96, -98]]), (1, [[14, 98], [96, -98]]), (1, [[-14, 98], [14, 98]])]
    return out + [(1, _arc(0, 88, 34, 9, 100, 440, 9)), *[(1, _ray(0, 20, d, 78, 96)) for d in (10, 40, 140, 170)]]


def _good_report(k: int = 0) -> list:
    """A clean report with a rosette on it."""
    out = [(0, [[-62, -92], [-62, 92], [36, 92], [62, 66], [62, -92], [-62, -92]]), (0, [[36, 92], [36, 66], [62, 66]]), *[(2, [[-40, y], [(16, 34, 20)[i], y]]) for i, y in enumerate((62, 40, 18))]]
    scallop = [[14 + r * math.cos(math.radians(22.5 * i)), -32 + r * math.sin(math.radians(22.5 * i))] for i in range(17) for r in ((30, 22)[(i + k) % 2],)]
    return out + [(1, scallop), (1, _o(14, -32, 13, 7)), (1, [[0, -56], [-8, -84], [6, -76], [14, -60], [24, -78], [36, -84], [28, -56]]), (2, [[-42, -22], [-34, -32], [-22, -12]])]


def _ice_lolly(k: int = 0) -> list:
    """An ice lolly: 0 whole, 1 with a bite out of it, dripping."""
    if k % 2:
        body = [[-36, -34], [-36, 58], [-22, 82], [-4, 88], [-2, 72], [12, 70], [14, 54], [30, 54], [36, 40], [36, -34], [-36, -34]]
    else:
        body = [[-36, -34], [-36, 58], [-22, 82], [0, 90], [22, 82], [36, 58], [36, -34], [-36, -34]]
    out = [(0, body), (1, [[-16, -20], [-16, 50]]), (1, [[14, -20], [14, 46]]), (2, [[-9, -34], [-9, -88], [0, -96], [9, -88], [9, -34]])]
    return out + ([(1, _o(-28, -52, 6, 5, 9)), (1, _o(26, -66, 5, 5, 8))] if k % 2 else _glint(64, 62, 18) + _glint(-62, 24, 13) + _glint(66, -14, 11))


def _jet_ski(k: int = 0) -> list:
    """A jet ski: 0 over a wave with somebody on it, 1 on its trailer behind a car."""
    ski = [(0, [[-70, -6], [-58, -26], [48, -26], [86, 6], [40, 10], [24, 26], [12, 24], [4, 6], [-54, 10], [-70, -6]]), (2, [[16, 26], [2, 38]])]
    if k % 2 == 0:
        rider = [(1, _o(-16, 76, 13, 7)), (1, [[-20, 62], [-32, 14], [-4, 8], [-10, -10]]), (1, [[-22, 50], [4, 38]])]
        return _all(ski + rider, turn=14, dy=4) + [(2, [[-100, -58], [-74, -40], [-48, -58], [-22, -40], [4, -58], [30, -40], [56, -58], [82, -40], [100, -54]]), *[(2, _ray(-76, -30, d, 6, 30)) for d in (120, 150, 180)]]
    car = _all([(1, [[-90, -26], [-88, 14], [-46, 20], [-30, 52], [44, 52], [58, 16], [90, 8], [90, -26], [-90, -26]]), (1, _o(-50, -30, 20, 6)), (1, _o(50, -30, 20, 6))], scale=0.46, dx=54, dy=-22)
    return _all(ski, scale=0.5, dx=-54, dy=4) + car + [(2, [[-94, -14], [-14, -14], [12, -30]]), (2, _o(-56, -34, 12, 7)), (0, [[-100, -48], [100, -48]])]


def _cool_cat(k: int = 0) -> list:
    """A cat in shades: 0 cool, 1 the shades slip, 2 behind a rope, not to be disturbed."""
    k %= 3
    dy = (0, -12, 0)[k]
    out = [(0, [[-52, -8], [-60, 34], [-58, 84], [-28, 60], [28, 60], [58, 84], [60, 34], [52, -8], [24, -36], [-24, -36], [-52, -8]]), (1, [[-54, 30 + dy], [54, 30 + dy]]), *[(1, [[s * 44, 30 + dy], [s * 38, 8 + dy], [s * 14, 8 + dy], [s * 8, 30 + dy]]) for s in (-1, 1)], (0, [[-7, -6], [7, -6], [0, -14], [-7, -6]]), (0, [[-14, -22], [0, -14], [14, -22]])]
    whisk = [(2, [[s * 34, y], [s * 84, y + s2]]) for s in (-1, 1) for y, s2 in ((-8, 6), (-18, -8))]
    if k == 2:
        return _all(out + whisk, scale=0.9, dy=22) + [(1, [[s * 88, -96], [s * 88, -22]]) for s in (-1, 1)] + [(1, _o(s * 88, -14, 8, 5)) for s in (-1, 1)] + [(1, _arc(0, -28, 88, 40, 180, 360, 7))]
    return out + whisk + [(0, _arc(0, -96, 50, 56, 150, 30, 5))] + (_glint(30, 26 + dy, 12, 2) if k == 0 else [(2, [[-30, 42], [-18, 42]]), (2, [[18, 42], [30, 42]])])


def _cheque(k: int = 0) -> list:
    """One of those enormous cheques, held up by somebody who can only just manage it."""
    t = (0, 5)[k % 2]
    paper = [(0, _rect(94, 40, 0, 20)), (1, [[-78, 40], [-20, 40]]), (1, _rect(24, 10, 60, 24)), (1, [[-78, 18], [22, 18]]), (2, [[14, -8], [26, 4], [34, -10], [46, 2], [56, -8], [76, -4]]), (1, [[-78, -6], [-40, -6]])]
    return _all(paper, turn=t) + [(2, _o(0, 78, 15, 8)), (2, [[-24, -22], [-28, -92]]), (2, [[24, -22], [28, -92]]), (2, [[-40, -92], [-26, -92]]), (2, [[26, -92], [40, -92]]), *[(2, _o(s * 80, 62 + s * t, 6, 5)) for s in (-1, 1)]]


def _straight_talk(k: int = 0) -> list:
    """A loudhailer, and what comes out of it goes straight."""
    out = [(0, [[-60, -12], [-60, 14], [2, 44], [2, -42], [-60, -12]]), (0, _arc(2, 1, 11, 43, 90, 450, 9)), (0, [[-60, 10], [-76, 8], [-76, -6], [-60, -8]]), (2, [[-46, -18], [-38, -58], [-22, -58], [-26, -28]])]
    n = (62, 92)[k % 2]
    return _all(out, dx=-18) + [(1, [[14, 1], [n, 1]]), (1, [[n - 18, 17], [n, 1], [n - 18, -15]]), *[(1, [[18, y], [n - 24, y * 1.25]]) for y in (36, -34)]]


def _floss(k: int = 0) -> list:
    """A lump of rock on a stick; on the second step it is candyfloss."""
    if k % 2 == 0:
        return [(0, [[-44, 8], [-52, 42], [-24, 78], [18, 86], [50, 56], [46, 18], [10, -6], [-44, 8]]), (1, [[-24, 78], [-10, 40], [46, 18]]), (1, [[-10, 40], [-44, 8]]), (1, [[18, 86], [-10, 40]]), (2, [[-5, 0], [-2, -94], [4, -94], [6, -4]]), (2, [[60, 20], [74, 8]]), (2, [[-64, 14], [-76, 0]])]
    puff = [[r * math.cos(math.radians(20 * i - 80)) * 1.0, 38 + r * math.sin(math.radians(20 * i - 80))] for i in range(17) for r in ((56, 47)[i % 2],)]
    return [(0, [*puff, puff[0]]), (1, [[p[0], p[1] + 38] for p in icons._coil(1.7, 6, 38, 13)]), (2, [[-9, -14], [0, -96], [9, -14]])] + _glint(74, 78, 13) + _glint(-74, 72, 13)


def _house_full(k: int = 0) -> list:
    """Rows of seats in front of a stage: 0 nobody, 1 every one taken, arms up."""
    out = [(0, [[-70, 24], [-54, 92], [54, 92], [70, 24], [-70, 24]]), (2, _o(0, 66, 10, 6)), (2, [[0, 56], [0, 34]])]
    for r, (y, n, gap) in enumerate(((-14, 4, 42), (-66, 5, 42))):
        for i in range(n):
            x = (i - (n - 1) / 2) * gap
            out.append((0, [[x - 14, y - 22], [x - 14, y + 2], [x + 14, y + 2], [x + 14, y - 22]]) if k % 2 == 0 else (1 + (i + r) % 2, [[x - 16, y + 22], [x - 9, y - 6], [x, y + 8], [x + 9, y - 6], [x + 16, y + 22]]))
    return out


def _balloon_jet(k: int = 0) -> list:
    """A little jet with a bunch of balloons for a tail; higher, and more of them, on the second step."""
    jet = [(0, [[-34, 12], [-52, 46], [-34, 46], [-12, 16], [48, 16], [66, 10], [78, -2], [66, -12], [-28, -12], [-46, 0], [-34, 12]]), (1, [[26, -2], [-14, -44], [2, -44], [48, -2], [26, -2]]), (1, [[52, 14], [54, 4], [73, 4]]), *[(1, [[x, 6], [x + 7, 6]]) for x in (-16, 2, 20, 36)]]
    spots = ((-70, 38), (-84, 2), (-70, -34)) if k % 2 == 0 else ((-50, 62), (-84, 36), (-86, -4), (-62, -38))
    out = _all(jet, turn=(8, 20)[k % 2], dx=22, dy=(0, 14)[k % 2])
    return out + [p for i, (x, y) in enumerate(spots) for p in ((1 + i % 2, _o(x, y, 14, 7, 17)), (2, [[x + 14, y], [-24, 0]]))]


def _three_suits(k: int = 0) -> list:
    """Three shiny suits in a row, all doing the same step."""
    k %= 2
    out = []
    for i, x in enumerate((-64, 0, 64)):
        s = -1 if k else 1
        up = 8 if i == 1 else 0
        out += [(i, _o(x, 58 + up, 11, 7, 13)), (i, [[x - 26 * s, 74 + up], [x - 22 * s, 38 + up], [x - 18, -4 + up], [x + 18, -4 + up], [x + 18 * s, 38 + up], [x + 30 * s, 6 + up]]), (i, [[x - 18, -4 + up], [x - 26, -84 + up], [x - 6, -84 + up], [x, -32 + up], [x + 6, -84 + up], [x + 26, -84 + up], [x + 18, -4 + up]]), (1, [[x - 14, 30 + up], [x + 10, 4 + up]])]
    return out


MINE = {"shiny_man": (_suit, 4, {8: 165}, "the man in the shiny suit: arms wide, one up, off the floor, leaning into it", 4, {"people", "dance", "fashion"}),
        "suit_too_big": (_boy, 2, {11: 140}, "a small boy in a suit three sizes too big, then dancing in it", 3, {"people", "playful"}),
        "take_one_slate": (_slate, 2, {11: 120}, "a film slate, open and then snapped", 3, {"film"}),
        "paper_crown_guests": (_guests, 2, {11: 140}, "three guests in paper crowns", 3, {"party", "people"}),
        "studio_doors": (_stage_door, 2, {8: 150}, "studio doors, shut and then open on somebody", 2, {"film", "story"}),
        "studio_dial": (_studio_dial, 2, {11: 110}, "the dial on the studio wall", 2, {"film"}),
        "shone_shoes": (_shoes, 2, {8: 165}, "a pair of shiny shoes, then stepping out", 3, {"fashion"}),
        "westward_compass": (_westward, 2, {11: 130}, "a compass pointing west", 2, {"travel"}),
        "headrest_screen": (_seat_screen, 2, {8: 160}, "a car seat with a screen in its headrest", 2, {"travel"}),
        "high_truck": (_high_truck, 2, {11: 150}, "a truck on enormous wheels", 4, {"travel"}),
        "sequin_wall": (_sequins, 2, {8: 175}, "a wall of sequins turning over", 4, {"party", "fashion"}),
        "crisp_clipper": (_clipper, 2, {11: 150}, "a tall ship in full sail", 2, {"travel"}),
        "striped_popcorn": (_popcorn, 2, {11: 150}, "a tub of popcorn, then everywhere", 3, {"food", "film"}),
        "narrow_doorway": (_doorway, 2, {11: 130}, "a wide man and a narrow doorway", 3, {"people", "playful"}),
        "beach_parasol": (_parasol, 2, {8: 160}, "a beach parasol and a towel", 2, {"travel", "weather"}),
        "hall_on_columns": (_mausoleum, 2, {8: 155}, "a domed hall on columns", 2, {"travel"}),
        "folded_daisy": (_wallflower, 2, {11: 130}, "a daisy leaning on the wall at a party", 2, {"playful", "party"}),
        "pillow_fight": (_pillows, 2, {11: 180}, "a pillow fight, feathers flying", 4, {"playful"}),
        "bow_tie_notice": (_notice, 2, {11: 130}, "a notice about clothes: a bow tie, not a trainer", 2, {"fashion"}),
        "beret_dummy": (_beret, 2, {8: 160}, "a shop dummy in a beret and a striped jersey", 2, {"fashion"}),
        "fitting_tape": (_fitting, 2, {8: 160}, "a tailor's dummy and a tape measure", 2, {"fashion"}),
        "rope_of_links": (_links, 2, {11: 150}, "a rope of gold links", 3, {"fashion"}),
        "bread_in_the_boot": (_bread, 2, {11: 130}, "a car boot full of long loaves", 2, {"food", "playful"}),
        "hoopla_peg": (_hoopla, 2, {11: 140}, "hoopla: a ring in the air, then three on the peg", 3, {"party", "playful"}),
        "ringed_gold_key": (_gold_key, 2, {8: 170}, "a big old key on a ring", 2, {"story"}),
        "two_way_post": (_fingerpost, 2, {8: 160}, "a signpost pointing both ways", 2, {"travel"}),
        "planted_frown": (_buried, 2, {11: 120}, "a cross face being buried, and the flower that comes up", 2, {"story"}),
        "racing_coins": (_coins, 2, {11: 150}, "stacks of coins growing", 3, {"money"}),
        "open_top_pair": (_two_up, 2, {11: 160}, "two friends in an open car", 3, {"travel", "people"}),
        "opening_ribbon": (_ribbon, 2, {11: 130}, "a ribbon, and scissors to open with", 3, {"party"}),
        "beaming_bulb": (_grin_bulb, 3, {11: 150}, "a light bulb with a smile, brighter each step", 4, {"party", "face"}),
        "no_swaps": (_no_swaps, 2, {6: 165}, "two arrows changing places, struck out", 3, {"love"}),
        "greedy_telly": (_telly, 2, {11: 140}, "a television set eyeing a drink", 3, {"playful", "face"}),
        "noses_on_glass": (_noses, 2, {11: 140}, "two children with their noses on a window", 2, {"people", "playful"}),
        "winged_rotunda": (_rotunda, 2, {8: 160}, "a white dome with two wings and a flag", 2, {"travel"}),
        "wire_wheeler": (_runabout, 2, {11: 160}, "an open two-seater on wire wheels", 3, {"travel"}),
        "clacking_teeth": (_teeth, 2, {11: 180}, "clockwork teeth, open and shut", 4, {"playful"}),
        "quarter_out": (_quarter, 2, {6: 150}, "a pie with a quarter on its way out", 2, {"food"}),
        "flapping_boot": (_boot, 2, {11: 150}, "a worn-out boot, its sole flapping", 2, {"playful"}),
        "clockwork_car": (_clockwork_car, 2, {11: 160}, "a clockwork car with a key in its roof", 3, {"playful", "travel"}),
        "daydream_car": (_daydream, 2, {11: 130}, "a car in a thought, then it shines", 2, {"travel", "story"}),
        "powder_compact": (_compact, 2, {8: 165}, "a powder compact and a lipstick", 2, {"fashion"}),
        "bare_shelf": (_shelf, 2, {11: 120}, "a shelf of prizes, then nothing but a cobweb", 2, {"story"}),
        "mail_order_book": (_mail_order, 2, {11: 130}, "a mail-order book, a page turning", 2, {"story"}),
        "six_parked": (_six_cars, 2, {11: 160}, "six cars in two rows", 3, {"travel"}),
        "star_switch": (_star_switch, 2, {11: 150}, "a switch that lights a star", 4, {"party", "film"}),
        "throne_on_castors": (_big_chair, 2, {8: 175}, "an office chair like a throne", 2, {"playful"}),
        "garbled_bubble": (_garbled, 2, {11: 170}, "a speech bubble full of scribble", 3, {"story"}),
        "shorn_banknote": (_short_note, 2, {11: 130}, "a banknote cut short, and a ruler", 2, {"money", "playful"}),
        "wide_sun_hats": (_sun_hats, 2, {11: 150}, "three ladies in very wide hats", 3, {"people", "fashion"}),
        "cap_and_wheel": (_peaked_cap, 2, {8: 165}, "a driver's cap over a steering wheel", 2, {"travel"}),
        "escaped_tape": (_mixtape, 2, {11: 160}, "a cassette whose tape has got out", 3, {"music"}),
        "jack_in_the_box": (_jack, 2, {11: 180}, "a jack-in-the-box, shut and then out", 4, {"playful", "party"}),
        "own_thumbprint": (_own_print, 2, {11: 140}, "a thumbprint", 2, {"story"}),
        "see_saw_pair": (_see_saw, 2, {11: 130}, "two people on a see-saw", 2, {"people", "playful"}),
        "suit_on_a_hanger": (_hanger, 2, {8: 160}, "a shiny suit on its hanger: a halo, then one lamp", 2, {"fashion", "story"}),
        "rosette_report": (_good_report, 2, {11: 130}, "a clean report with a rosette", 2, {"story"}),
        "bitten_ice_lolly": (_ice_lolly, 2, {8: 165}, "an ice lolly, then a bite out of it", 2, {"food"}),
        "towed_jet_ski": (_jet_ski, 2, {11: 160}, "a jet ski over a wave, then on its trailer", 4, {"travel", "sport"}),
        "cat_in_shades": (_cool_cat, 3, {11: 140}, "a cat in shades, cool, less cool, behind a rope", 3, {"animal", "playful"}),
        "enormous_cheque": (_cheque, 2, {11: 140}, "an enormous cheque and somebody under it", 2, {"money", "playful"}),
        "straight_talker": (_straight_talk, 2, {11: 150}, "a loudhailer with a straight arrow out of it", 3, {"story"}),
        "rock_to_floss": (_floss, 2, {8: 165}, "a lump of rock on a stick, then candyfloss", 3, {"food", "party"}),
        "seats_filled": (_house_full, 2, {11: 150}, "rows of empty seats, then a full house", 3, {"film", "people"}),
        "balloon_jet": (_balloon_jet, 2, {11: 160}, "a little jet with balloons for a tail", 4, {"travel", "party"}),
        "three_shiny_suits": (_three_suits, 2, {11: 160}, "three shiny suits doing one step", 5, {"people", "dance"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural through a fisheye lens; and the ways the title is printed ---------------------------------------------------------

def bulge(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, small: float = 0.5) -> list[list[int]]:
    """A word seen through the lens: tall in the middle, `small` of that height at its ends, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    mid, half = (max(xs) + min(xs)) / 2, (max(xs) - min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if not g:
            continue
        place = lambda p: ((p[0] - mid) / half, p[1])                                                   # noqa: E731
        seen = [[(math.sin(u * 1.15) / math.sin(1.15) * width + x, v * (1 - (1 - small) * u * u) + y) for u, v in map(place, s)] for s in g]
        out += art.to_points(seen, art.COLORS[colors[i % len(colors)]], steps=2)
        i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def lens(points: list[list[int]], color: str, r: float = 326, bend: float = 0.24) -> list[list[int]]:
    """A picture inside the fisheye: its middle swollen, its edges squeezed, the rim of the glass round it and one highlight on it."""
    out = []
    for px, py, *rest in points:
        k = (1 + bend) / (1 + bend * (math.hypot(px, py) / 250) ** 2)
        out.append([round(px * k * 0.86), round(py * k * 0.86), *rest])
    return out + _lines([_arc(0, 0, r, r, 20, 160, 9), _arc(0, 0, r, r, 200, 340, 9), _arc(0, 0, r - 40, r - 40, 118, 146, 3)], color)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 5
    if k == 0:          # the glass itself: a rim above and below
        rim = _lines([_arc(0, -60, 330, 300, 35, 145, 7), _arc(0, 60, 330, 300, 215, 325, 7)], "white")
        return bulge(WORD, ("yellow",), 220, 326, room - len(rim)) + rim, {11: 120}, "through the fisheye"
    if k == 1:          # two lines, on a marquee, its bulbs lit
        bulbs = _lines([[[x, y], [x + 26, y]] for y in (-262, 262) for x in (-290, -110, 84, 264)], "yellow")
        left = room - len(bulbs)
        return bulge("FEEL SO", ("purple",), 190, 280, left // 2 + 2, 0, 118, 0.7) + bulge("GOOD", ("white",), 210, 230, left // 2 - 2, 0, -118, 0.7) + bulbs, {11: 125}, "on a marquee, in two lines"
    if k == 2:          # the peak: every colour
        rays = [_ray(0, 0, d, 246, 330) for d in (55, 90, 125, 235, 270, 305)]
        return bulge(WORD, SIX, 250, 330, room - 12) + _lines(rays[:3], "yellow") + _lines(rays[3:], "purple"), {11: 130}, "in every colour, rays above and below"
    if k == 3:          # in the haze, between two sheets
        return bulge(WORD, ("white",), 190, 320, room - 4) + m.sheets((-200, 200), "purple"), {11: 110}, "between two sheets of light"
    slate = [_rect(334, 150, 0, -40), [[-334, 110], [300, 214], [306, 174], [-334, 110]]]          # the last: chalked on the slate
    return bulge(WORD, ("yellow",), 150, 300, room - 9, 0, -40, 0.7) + _lines(slate, "white"), {11: 110}, "chalked on the slate"


def yes(k: int, colors: tuple) -> tuple[list[list[int]], dict, str]:
    """The crowd's answer, a new way each time: (points, motion, how)."""
    a, b = colors[:2]
    if k == 0:
        return bulge("YES", (a,), 330, 290, 34), {11: 130}, "YES, as big as the wall"
    if k == 1:
        return _lines([[[-250, -10], [-90, -190], [280, 220], [280, 150], [-90, -260], [-300, -30], [-250, -10]], [[-320, 120], [-250, 80]], [[-250, 220], [-200, 150]]], a), {11: 185}, "a tick"
    return bulge("YES", (a, b, a), 210, 200, 34, 0, 40, 0.8) + _lines([[[-290, -110], [-290, 210], [290, 210], [290, -110], [-90, -110], [-190, -250], [-180, -110], [-290, -110]]], b), {11: 130}, "YES, shouted back"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

LOOP = 4                                                                          # bars; it starts on bars that 4 divides
KICKS = (0, 2, 3.75, 4, 6.5, 7.75, 8, 9.75, 10, 11.75, 12, 14)                     # beats into the loop
CLAPS = tuple(range(1, 16, 2))
HITS = (0, 1, 2, 3)                                                                # the refrain's four sung hits


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, n: float, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat: `kick(i)` on every kick, `clap(i)` on every clap."""
    start, span = (int(n) % LOOP) * 4 + beat, 4 * LOOP
    hits = sorted({round((b - start) % span, 4) for b in (*KICKS, *CLAPS) if (b - start) % span < beats - 0.15})
    if not hits or hits[0] > 0.2:
        hits = [0, *hits]
    specs = [clap(i) if any(abs((h + start) % span - c) < 0.05 for c in CLAPS) else kick(i) for i, h in enumerate(hits)]
    return struck((0, *hits[1:]), specs, beats)


def flashbulbs(a, b, k):
    """Flashbulbs: a star goes off on every kick, a bigger one on the clap."""
    return (lambda i: m.spec((m.STAR4, m.STAR7, m.STAR8)[(i + k) % 3], color=a, rotate=(230, 170)[i % 2], hmove=(217, 0)[i % 2], size=(90, 40)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=242, zoom=205)


def dolly_track(a, b, k):
    """The camera's rails, running at you; the clap is a gate."""
    return (lambda i: m.spec((m.RAILS, m.BARS, m.SIDES)[(i + k) % 3], color=(a, b)[i % 2], vmove=(247, 227)[i % 2], rotate=(64, 40, 16)[i % 3])), lambda i: m.spec(m.BOX, color=b, rotate=236, zoom=208)


def mirror_tiles(a, b, k):
    """Sequins turning over: diamonds and boxes flipping."""
    return (lambda i: m.spec((m.DIAMOND, m.BOX, m.HOURGLASS)[(i + k) % 3], color=a, hflip=(200, 0)[i % 2], vflip=(0, 200)[i % 2], rotate=(210, 240)[i % 2])), lambda i: m.spec(m.SHARDS, color=b, rotate=246)


def follow_spots(a, b, k):
    """Two follow spots looking for him."""
    return (lambda i: m.spec((m.VEE, m.X, m.LINE)[(i + k) % 3], color=(a, b)[i % 2], hmove=(245, 230)[i % 2], rotate=(64, 50, 12)[i % 3])), lambda i: m.spec(m.FAN5, color=b, rotate=240, zoom=195)


def iris_out(a, b, k):
    """The lens opening and shutting."""
    return (lambda i: m.spec((m.IRIS, m.RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(0, 120, 50)[i % 3], rotate=(236, 160)[i % 2], zoom=(200, 0)[i % 2], hmove=(0, 222)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=248)


def big_wheel(a, b, k):
    """The big wheel, going round with its lights on."""
    return (lambda i: m.spec(*((m.OCTAGON, "lines"), (m.WAVY_RING, "arcs"), (m.WEDGES, "lines"))[(i + k) % 3], color=(a, b)[i % 3 == 2], rotate=(238, 170)[i % 2], vmove=(0, 220)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=248)


def dodgems(a, b, k):
    """Dodgems: side to side, a bang, back again."""
    return (lambda i: m.spec((m.DASH, m.DIAG, m.ZIGZAG)[(i + k) % 3], color=(a, b)[i % 2], hmove=(248, 240)[i % 2], rotate=(8, 56, 32)[i % 3])), lambda i: m.spec(m.CROSS, color=b, rotate=250, zoom=205)


def helter_skelter(a, b, k):
    """Down the helter-skelter: coils."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL)[(i + k) % 2], "arcs", color=a, rotate=(248, 172)[i % 2], vmove=(230, 0)[i % 2], zoom=(0, 195)[i % 2])), lambda i: m.spec(m.PETALS, "arcs", color=b, rotate=244)


def waltzer(a, b, k):
    """The waltzer: blades and trefoils flung round."""
    return (lambda i: m.spec((m.TREFOIL, m.BLADES, m.Y3)[(i + k) % 3], color=(a, b)[i % 2], rotate=(250, 168)[i % 2], hmove=(225, 0)[i % 2])), lambda i: m.spec(m.WEDGES, color=b, rotate=240, zoom=205)


def wake(a, b, k):
    """The wake of a jet ski: a row of waves rolling up the wall."""
    return (lambda i: m.spec(*((26, "arcs"), (m.RAILS, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=(a, b)[i % 3 == 1], vmove=(242, 232)[i % 2], wave=(0, 190)[i % 2], rotate=64)), lambda i: m.spec(m.STAR8, color=b, rotate=246, zoom=200)


LISTS = {f.__name__: f for f in (flashbulbs, dolly_track, mirror_tiles, follow_spots, iris_out, big_wheel, dodgems, helter_skelter, waltzer, wake)}

# The four lamps: what each of the four hits throws, the eight times the refrain comes round. From one beam to a whole rig, then down to one again.
RIG = (((m.LINE, "lines"), (m.X, "lines"), (m.FAN5, "lines"), (m.STAR8, "lines")),
       ((m.RING, "arcs"), (m.WAVY_RING, "arcs"), (m.SAW_RING, "arcs"), (m.SUN, "arcs")),
       ((m.DIAMOND, "lines"), (m.HOURGLASS, "lines"), (m.SHARDS, "lines"), (m.STAR12, "lines")),
       ((m.TREFOIL, "lines"), (m.BLADES, "lines"), (m.WEDGES, "lines"), (m.PETALS, "arcs")),
       ((m.STAR12, "lines"), (m.SUN, "arcs"), (m.WEDGES, "lines"), (m.BLOOM, "arcs")),
       ((m.SAW_RING, "arcs"), (m.STAR8, "lines"), (m.FLOWER, "arcs"), (m.STAR12, "lines")),
       ((m.WEDGES, "lines"), (m.FAN5, "lines"), (m.Y3, "lines"), (m.X, "lines")),
       ((m.STAR8, "lines"), (m.FAN5, "lines"), (m.X, "lines"), (m.LINE, "lines")))


def four(k: int, colors: tuple) -> list[Scene]:
    """The motif: a lamp struck on each of the four sung hits, thrown wide and then swinging away on the half beat."""
    specs = []
    for i, (picture, group) in enumerate(RIG[k]):
        color = colors[i % len(colors)]
        specs += [m.spec(picture, group, color=color, rotate=(246, 214)[i % 2], zoom=210), m.spec(picture, group, color=color, rotate=(168, 238)[i % 2], size=60, hmove=(227, 0)[i % 2], vmove=(0, 227)[i % 2])]
    return struck(tuple(h + half for h in HITS for half in (0, 0.5)), specs, 3.9)


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "lens":
        return lens(points, color)
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 285, motion_: dict | None = None, frame: str = ""):
        """A picture on its line; under it the word WORDS allows from that line, when the page is there."""
        said = self.said(line)
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        top = icons.icon(name, k, colors, size * 0.62, 0, 112, **how)
        if said and self.room(bar(n, beat)) >= len(top) + m.cost(said, "Futural"):          # a word with strokes missing is worse than no word
            low = bulge(said, (colors[1],), 130, min(300, 60 * len(said)), 60, 0, -205, 0.8)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size, **how), frame, colors[1]), motion_, line, f"icon:{name}")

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
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, n, beat, beats)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def four(self, n: int, k: int, colors: tuple, what: str):
        """The motif, on the four sung hits: out of the dark on a drop, straight on in the refrain's second half."""
        scenes, line = four(k, colors), ONSETS.index((n, 0.0))
        if n not in DROPS:
            return self.play(n, 0, scenes, f"FOUR LAMPS: {what}", f"four:{k}", line)
        cue = show.program(bar(n), f"DROP: FOUR LAMPS: {what}", scenes)
        self._out_of_the_dark(n, cue, scenes, f"four:{k}", line)

    def _out_of_the_dark(self, n: int, cue: show.Cue, scenes: list[Scene], look: str, line: int | None = None):
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look=look, line=line)

    def drop(self, n: int, name: str, a: int, b: int, what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drums."""
        kick, clap = LISTS[name](a, b, 0)
        scenes = groove(kick, clap, n, 0, beats)
        self._out_of_the_dark(n, show.program(bar(n), f"DROP: {what}", scenes), scenes, f"list:{name}")

    def builtin(self, n: int, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[(n, beat)]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float = 0, line: int | None = None):
        """The title whole on its last, held word, printed another way."""
        points, motion_, how = the_title(self.titles, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def yes(self, n: int, beat: float, k: int, colors: tuple):
        points, motion_, how = yes(k, colors)
        self.pic(n, beat, f"The answer: {how}", points, motion_, None, f"yes:{k}", "YES" if k != 1 else None)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), f"RISER: {what}", "riser")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, V, Y, CY = m.WHITE, m.VIOLET, m.GOLD, m.CYAN


def _asleep(s: Score) -> None:
    """Bars 0-3: no drums. One work light, a slate, guests, the doors, the dial, and the slate snaps shut."""
    s.haze(0, 0, "searchlights", ("purple", "white"), "one work light left on")
    s.icon(0, 1.5, "take_one_slate", 0, SLEEP, "A slate, held open", 0)
    s.icon(0, 3.8, "paper_crown_guests", 0, SLEEP, "Guests in paper crowns", 1, 290)
    s.icon(1, 1.6, "studio_doors", 0, SLEEP, "The studio doors, light under them", 2, 280)
    s.icon(1, 3.4, "studio_doors", 1, SLEEP, "They open on somebody in a very wide jacket", 2, 280)
    s.icon(2, 1.3, "studio_dial", 0, SLEEP, "The dial on the wall", 3)
    s.icon(2, 3.9, "take_one_slate", 1, SLEEP, "The slate snaps shut", 4, 290)


def _dressing(s: Score) -> None:
    """Bars 4-23: verse 1, silver. He gets ready: a thing for every line, the drums in between."""
    c, alt = SILVER, ("purple", "white", "yellow")
    s.drop(4, "flashbulbs", W, V, "the house lights and every flashbulb")
    s.icon(4, 2, "shone_shoes", 0, c, "Shiny shoes", 5, 290, {8: 195})
    s.icon(4, 3.9, "westward_compass", 0, c, "A compass, hard over to the west", 6, 290)
    s.icon(5, 1.7, "headrest_screen", 1, c, "A screen in the headrest", 6, 285, {8: 190})
    s.beams(5, 3.8, "dolly_track", W, V, 1.9)
    s.icon(6, 1.7, "high_truck", 1, c, "A truck on enormous wheels", 7, 300)
    s.icon(6, 3.8, "sequin_wall", 0, alt, "A wall of sequins", 8, 300)
    s.haze(7, 1.8, "scissor_planes", ("white", "purple"), "blades of light off the sequins")
    s.icon(7, 3.6, "sequin_wall", 1, alt, "The sequins turn over", 8, 300)
    s.icon(8, 1.6, "crisp_clipper", 1, c, "A tall ship, everything crisp", 9, 290)
    s.beams(8, 3.7, "follow_spots", W, Y, 1.9)
    s.icon(9, 1.6, "striped_popcorn", 1, alt, "Popcorn, everywhere", 10, 290)
    s.icon(9, 3.9, "narrow_doorway", 0, ("white", "purple", "yellow"), "The jacket will not go through the door", 11, 290)
    s.icon(10, 1.7, "narrow_doorway", 1, ("white", "purple", "yellow"), "So the door gives way", 11, 300)
    s.icon(10, 3.7, "beach_parasol", 0, ("yellow", "white", "purple"), "A parasol on a beach", 12, 290)
    s.icon(11, 1.4, "hall_on_columns", 1, c, "A domed hall on columns", 12, 290)
    s.beams(11, 3.5, "mirror_tiles", W, V, 2)
    s.icon(12, 1.4, "folded_daisy", 0, ("white", "yellow", "purple"), "A daisy keeping to the wall, arms folded", 13, 290)
    s.beams(12, 3.5, "iris_out", V, W, 2)
    s.icon(13, 1.4, "pillow_fight", 0, c, "Two pillows", 14, 290)
    s.icon(13, 3.2, "pillow_fight", 1, c, "Feathers", 14, 300)
    s.icon(14, 1.1, "bow_tie_notice", 0, c, "A notice: this, please", 15, 280)
    s.icon(14, 3.0, "bow_tie_notice", 1, c, "And not this", 15, 280)
    s.icon(15, 0.6, "beret_dummy", 0, c, "A beret, a striped jersey, a thin moustache", 16, 290)
    s.beams(15, 2.7, "dolly_track", V, W, 2, 1)
    s.icon(16, 0.8, "fitting_tape", 0, c, "The tailor's tape, at the neck", 17, 290)
    s.icon(16, 2.6, "fitting_tape", 1, c, "And right down to the floor", 17, 290)
    s.icon(17, 0.8, "rope_of_links", 0, ("yellow", "white", "purple"), "A rope of gold links", 18, 290)
    s.icon(17, 2.8, "bread_in_the_boot", 0, ("white", "yellow", "purple"), "A boot full of loaves", 18, 290)
    s.icon(18, 0.8, "hoopla_peg", 0, ("white", "yellow", "purple"), "Hoopla: a ring in the air", 19, 290)
    s.icon(18, 2.6, "hoopla_peg", 1, ("white", "yellow", "purple"), "Three on the peg", 19, 290)
    s.icon(19, 0.3, "ringed_gold_key", 1, ("yellow", "white", "white"), "A key on a ring", 20, 290)
    s.beams(19, 2.4, "waltzer", W, Y, 1.9)
    s.icon(20, 0.3, "two_way_post", 0, c, "One arm east, one arm west", 21, 290)
    s.icon(20, 2.1, "planted_frown", 1, ("white", "purple", "yellow"), "A frown went in, a flower came up", 21, 290)
    s.icon(20, 3.9, "racing_coins", 1, ("yellow", "white", "purple"), "Coins, growing in a hurry", 22, 290)
    s.beams(21, 2.0, "flashbulbs", Y, W, 2, 1)
    s.icon(22, 0.2, "open_top_pair", 0, c, "Two friends in an open car", 23, 300)
    s.icon(22, 2.8, "opening_ribbon", 0, ("white", "yellow", "purple"), "A ribbon across the way in", 24, 300)
    s.icon(23, 0.9, "opening_ribbon", 1, ("white", "yellow", "purple"), "Snip", 24, 300)


def _gold(s: Score) -> None:
    """Bars 24-31: refrain 1. Four lamps, and there he is; the title through the lens; the beach set (built-in)."""
    s.four(24, 0, (Y, W), "one beam, two, five, eight")
    s.icon(24, 3.9, "shiny_man", 0, SHOW, "HERE HE IS: the man in the shiny suit, in the lens", 25, 285, {11: 165}, "lens")
    s.icon(25, 1.7, "beaming_bulb", 0, SHOW, "A light bulb, pleased", 26, 285)
    s.title(26, 0, 27)
    s.beams(26, 2.3, "big_wheel", Y, W, 3)
    s.logo(27, 1.4, "knot_viewfinder", ("yellow", "white"), {8: 175})
    s.four(28, 1, (Y, W), "four rings")
    s.icon(28, 3.9, "shiny_man", 1, SHOW, "One arm up", 29, 285, {8: 170}, "lens")
    s.icon(29, 1.7, "no_swaps", 0, SHOW, "No swaps", 30, 290)
    s.haze(30, 0, "breathing_cone", ("yellow", "white"), "a cone of gold", 31)
    s.beams(30, 2, "dodgems", Y, W, 2.4)
    s.builtin(31, 0.4)


def _location(s: Score) -> None:
    """Bars 32-47: verse 2, on location. Gold and sea."""
    c = SEA
    s.icon(33, 0.4, "greedy_telly", 0, ("white", "cyan", "yellow"), "A television eyeing somebody's drink", 34, 285)
    s.icon(33, 2.2, "greedy_telly", 1, ("white", "cyan", "yellow"), "Its tongue is out", 34, 290)
    s.icon(34, 0.1, "noses_on_glass", 0, ("white", "yellow", "cyan"), "Two noses on the glass", 35, 290)
    s.icon(34, 2.0, "winged_rotunda", 0, ("white", "cyan", "yellow"), "A white dome and two wings", 35, 290)
    s.icon(34, 3.9, "wire_wheeler", 0, c, "A little car, all chrome", 36, 310)
    s.icon(35, 1.7, "suit_too_big", 0, ("yellow", "white", "cyan"), "A small boy in the same suit", 36, 285)
    s.icon(35, 3.5, "suit_too_big", 1, ("yellow", "white", "cyan"), "It does not stop him", 36, 290)
    s.icon(36, 1.2, "clacking_teeth", 0, ("white", "cyan", "yellow"), "Clockwork teeth", 37, 285)
    s.beams(36, 3.2, "wake", CY, W, 1.6)
    s.icon(37, 0.7, "quarter_out", 1, c, "A quarter of the pie, gone", 38, 290)
    s.beams(37, 2.7, "helter_skelter", Y, CY, 2)
    s.icon(38, 0.6, "flapping_boot", 1, ("white", "yellow", "cyan"), "A boot with too much to say", 39, 290)
    s.beams(38, 2.6, "dodgems", CY, Y, 2, 1)
    s.icon(39, 0.5, "clockwork_car", 0, c, "A clockwork car", 40, 300)
    s.icon(39, 2.3, "clockwork_car", 1, c, "Wound up", 40, 310)
    s.icon(40, 0.7, "daydream_car", 0, ("white", "cyan", "yellow"), "A car in a thought", 41, 295)
    s.icon(40, 2.6, "daydream_car", 1, ("white", "cyan", "yellow"), "It has been polished", 41, 300)
    s.icon(41, 0.6, "powder_compact", 0, ("yellow", "white", "cyan"), "A powder compact", 42, 290)
    s.beams(41, 2.7, "iris_out", Y, W, 1.8, 1)
    s.icon(42, 0.6, "bare_shelf", 0, ("white", "yellow", "cyan"), "A shelf of prizes", 43, 290)
    s.icon(42, 2.4, "bare_shelf", 1, ("white", "cyan", "yellow"), "An empty shelf", 43, 290)
    s.icon(43, 0.2, "mail_order_book", 1, c, "A mail-order book, a page turning", 44, 300)
    s.beams(43, 2.3, "dolly_track", CY, W, 1.9, 2)
    s.icon(44, 0.3, "six_parked", 1, c, "Six cars, two rows", 45, 310)
    s.icon(44, 2.2, "star_switch", 1, ("white", "yellow", "cyan"), "The switch that lights the star", 45, 285)
    s.icon(45, 0.2, "throne_on_castors", 0, c, "A chair like a throne", 46, 285)
    s.beams(45, 2.7, "waltzer", CY, Y, 2, 1)
    s.icon(46, 1.2, "garbled_bubble", 0, ("white", "cyan", "yellow"), "A bubble full of scribble", 47, 300)
    s.icon(46, 3.8, "shorn_banknote", 1, ("cyan", "white", "yellow"), "A banknote, cut short", 48, 300)


def _double(s: Score) -> None:
    """Bars 48-55: refrain 2, purple and gold. The boy dances with him; then a dancer (built-in)."""
    c = ("purple", "yellow", "white")
    s.four(48, 2, (V, Y), "the sequins catch it")
    s.icon(48, 3.9, "suit_too_big", 1, c, "The boy, in the lens", 49, 285, {8: 172}, "lens")
    s.icon(49, 1.7, "beaming_bulb", 1, ("yellow", "white", "purple"), "The bulb, beaming", 50, 285)
    s.title(50, 0, 51)
    s.beams(50, 2.3, "helter_skelter", V, Y, 3, 1)
    s.logo(51, 1.4, "knot_target", ("purple", "yellow"), {8: 180})
    s.four(52, 3, (Y, V), "the fairground starts up")
    s.icon(52, 3.9, "shiny_man", 2, c, "He is off the floor", 53, 285, {8: 178}, "lens")
    s.icon(53, 1.7, "no_swaps", 1, c, "No swaps, and that is final", 54, 290)
    s.builtin(54, 0)


def _questions(s: Score) -> None:
    """Bars 56-59: a picture for each question on its beat, the crowd's answer on theirs."""
    s.icon(56, 0, "wide_sun_hats", 0, ("purple", "yellow", "white"), "Very wide hats", 57, 300)
    s.yes(56, 1.6, 0, ("yellow", "white"))
    s.icon(57, 0, "cap_and_wheel", 0, ("purple", "yellow", "white"), "A driver's cap, and the wheel", 58, 285)
    s.yes(57, 1.6, 1, ("white", "yellow"))
    s.icon(58, 0, "escaped_tape", 0, ("purple", "yellow", "white"), "A tape that has got out", 59, 290)
    s.yes(58, 1.6, 2, ("yellow", "purple"))
    s.icon(58, 3.5, "jack_in_the_box", 0, ("purple", "yellow", "white"), "A box, its handle turning", 60, 290)
    s.icon(59, 1.1, "jack_in_the_box", 1, ("purple", "yellow", "white"), "The answer: out he comes", 60, 290)


def _night(s: Score) -> None:
    """Bars 60-71: verse 3, purple and ice. A thing for every line; then the riser."""
    c = NIGHT
    s.drop(60, "waltzer", V, CY, "the whole fair at night")
    s.icon(60, 2, "own_thumbprint", 0, ("purple", "white", "cyan"), "A thumbprint, one of a kind", 61, 290, {8: 195})
    s.icon(60, 3.9, "see_saw_pair", 0, c, "A see-saw, one up", 62, 300, {8: 185})
    s.beams(61, 1.9, "follow_spots", V, CY, 1.9, 1)
    s.icon(61, 3.8, "suit_on_a_hanger", 0, ("white", "cyan", "purple"), "His suit on a hanger, a halo over it", 63, 290)
    s.icon(62, 1.7, "see_saw_pair", 1, c, "And the other one up", None, 300)
    s.icon(62, 3.6, "rosette_report", 0, ("white", "cyan", "purple"), "A clean report", 64, 285)
    s.beams(63, 1.6, "mirror_tiles", CY, V, 1.9, 1)
    s.icon(63, 3.5, "bitten_ice_lolly", 0, ("cyan", "white", "purple"), "Something cold", 65, 290)
    s.icon(64, 1.2, "bitten_ice_lolly", 1, ("cyan", "white", "purple"), "A bite out of it", 65, 290)
    s.icon(64, 3.3, "towed_jet_ski", 0, ("white", "purple", "cyan"), "A jet ski, over the wave", 66, 300)
    s.icon(65, 1.0, "towed_jet_ski", 1, ("white", "purple", "cyan"), "And home on its trailer", 66, 310)
    s.icon(65, 3.1, "cat_in_shades", 0, c, "The coolest cat on the set", 67, 290)
    s.icon(66, 1.0, "enormous_cheque", 1, ("white", "purple", "cyan"), "An enormous cheque", 67, 300)
    s.beams(66, 3.1, "wake", CY, V, 1.9, 1)
    s.icon(67, 1.0, "straight_talker", 1, ("white", "cyan", "purple"), "Straight out of the loudhailer", 68, 300)
    s.haze(67, 2.8, "triangle_corridor", ("cyan", "purple"), "a corridor of light, turning over")
    s.icon(68, 0.5, "rock_to_floss", 0, c, "A lump of rock on a stick", 69, 290)
    s.icon(68, 2.1, "rock_to_floss", 1, c, "It is candyfloss", 69, 290)
    s.icon(68, 3.9, "seats_filled", 0, ("white", "purple", "cyan"), "An empty house", 70, 300)
    s.icon(69, 1.7, "seats_filled", 1, ("white", "purple", "cyan"), "A full one", 70, 300)
    s.icon(69, 3.8, "cat_in_shades", 2, c, "The cat behind a rope, not to be disturbed", 71, 300)
    s.beams(70, 2, "big_wheel", V, CY, 2, 1)
    s.rise(71, 0, 1.9, lambda i: m.spec((m.LINE, m.X, m.STAR12)[min(2, i)], color=(V, CY, W)[i % 3], rotate=(64, 210, 240)[min(2, i)], zoom=205), "one beam, two, twelve, and the plug is pulled")


def _peak(s: Score) -> None:
    """Bars 72-79: refrain 3, the only rainbow. Three suits; the jet and its balloons; every colour."""
    s.rainbow, six = True, m.RAINBOW
    s.four(72, 4, six[:4], "every lamp on the set, every colour")
    s.icon(72, 3.9, "three_shiny_suits", 0, SIX, "THREE shiny suits, one step", 73, 300, {8: 200})
    s.icon(73, 1.7, "beaming_bulb", 2, SIX, "The bulb, beside itself", 74, 290, {8: 205})
    s.title(74, 0, 75)
    s.beams(74, 2.3, "waltzer", W, W, 3, 2)
    s.logo(75, 1.4, "knot_rainbow", SIX, {8: 210})
    s.four(76, 5, six[3:7], "and again")
    s.icon(76, 3.9, "balloon_jet", 0, SIX, "A jet, with balloons for a tail", 77, 310, {8: 185})
    s.icon(77, 1.7, "balloon_jet", 1, SIX, "It climbs", 78, 310, {8: 200})
    s.pic(78, 0, "Haze: a sunburst, a colour a beam", m.radial(18, SIX, 332, 50), {6: 215, 8: 190}, 79, "haze:sunburst")
    s.icon(78, 1.8, "three_shiny_suits", 1, SIX, "Three suits, the other way", 79, 300, {8: 205})
    s.rise(79, 0, 1.9, lambda i: m.spec((m.SUN, m.WAVY_RING, m.SAW_RING)[i % 3], "arcs", color=six[(2 * i) % 7], rotate=240, zoom=210), "sparks off the big wheel")
    s.rainbow = False


def _lights_out(s: Score) -> None:
    """Bars 80-88, haze: the song fades and the lamps go out one by one; the credits; the suit on its hanger; dark."""
    a, b = ("purple", "white"), ("white", "purple")
    s.four(80, 6, (V, W), "in the haze now")
    s.haze(80, 3.9, "tunnel", a, "down the lens itself", 81)
    s.haze(81, 1.8, "fan_swing", b, "a fan opens and shuts", 82)
    s.titles = 3
    s.title(82, 0, 83)
    s.haze(82, 2.4, "ladder_climb", b, "a ladder of sheets")
    s.haze(83, 1.2, "harp_sweep", a, "a harp of beams, swept", 84)
    s.four(84, 7, (W, V), "eight, five, two, one: they go out")
    s.haze(84, 3.9, "gateway", a, "a doorway, nobody in it", 85)
    s.haze(85, 2.0, "searchlights", b, "two beams, looking for him", 86)
    s.pic(86, 0, f"Credit: {ARTIST.upper()}, between two sheets", bulge(ARTIST.upper(), ("yellow",), 260, 290, 60) + m.sheets((-210, 210), "white"), {11: 115}, None, "credit", ARTIST.upper())
    s.logo(86, 3.0, "knot_halo", ("white", "purple"), {8: 160})
    s.title(87, 1.0)
    s.icon(88, 0, "suit_on_a_hanger", 1, ("white", "yellow", "purple"), "The suit on its hanger, one lamp left", 89, 290, {11: 100})
    s.dark(bar(88, 3), "dark: that was the last lamp")


PARTS = (_asleep, _dressing, _gold, _location, _double, _questions, _night, _peak, _lights_out)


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
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)                # noqa: E731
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
