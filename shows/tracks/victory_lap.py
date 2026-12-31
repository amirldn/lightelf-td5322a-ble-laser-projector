"""Victory Lap, Fred again.. with Skepta and PlaqueBoyMax: one night at the athletics track, seven laps, the counter running down to one.

    .venv/bin/python -m shows.tracks.victory_lap             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.victory_lap --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.victory_lap --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.victory_lap --sheet out.png   every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/victory-lap.mp3, 165.857 s decoded; the playlist row says 165.904)
  Tempo    The beat fit says 140.007; combs over the sub, the kick, the snare band and the hats peak at 140.00-140.02. 140.
  Bar one  The song opens with a ONE-BAR pickup (a shouted three-word chant, once a beat, three times), so the first downbeat is at
           1.742 s and not at 0.028. Two things say so: the sub drops out for beats 1-3 and is back on beat 4 of bars 7, 15, 23, 31, 55,
           71 and 87, with every phrase of eight then opening on the next bar line; and the chant sits in exactly those empty bars, its
           first syllable on beats 1, 2 and 3 (-1, 7, 15, 55 and 87 are the same recording; it also ends the song in bar 95).
  Voice    Rises in the 300-3400 Hz band are ONSETS. Nearly every line starts on beat 4 of the bar before the one it fills, and leans on
           beat 2 and just after beat 3. The page's own line timings run a median 0.13 s ahead of the voice (tenth to ninetieth
           percentile -0.06 to +0.28), so they are used as a guide only.
  Holes    No sub in bars -1 to 6. In 40-46 it only speaks on beat 4, with a stab on beat 3 of every other bar. 48-54 and 80-86 have a
           level hum instead of the hits. In 64-65 it stutters and in 95 it stops with the drums.

  bars     what is heard                        what is seen
  -1       the chant alone                      THE START LAMPS: one, two, three, out
  0-6      the refrain, no sub                  HAZE ONLY: the floodlights come on a tower at a time, then the lanes
  7        chant; sub on beat 4                 lamps
  8-15     refrain, filtered sub                LAP 7, white and red. DROP. Each line is an event of the meet: a teapot that has
                                                handles like a cup, spiked shoes, a javelin, weed in the water jump, a hop, a tannoy, a bar
  16-23    refrain, full sub                    LAP 6, green. DROP. The same events under way: the shoe on its toe, the lance lands, a splash
  24-31    a hook about what might have been    LAP 5, gold. DROP. Fourth place: a medal swings away, a flag goes up, eyes, a plate, a stage
  32-39    verse, the fullest drums             LAP 4, cyan. DROP, with a haze sweep. The copycat: every stride has a double; ice bath,
                                                faders, a stone, a ticket cut in half, the boss's chair
  40-47    the drums thin                       half-light in the infield: plug, balloon, dove, a hare asleep and a tortoise; THE TITLE; a train
  48-55    refrain, level hum                   the tunnel under the stand: the line-up is announced, a name a lane. RISER, lamps
  56-63    refrain, full                        LAP 3, green and white. DROP. The meet at speed; a kangaroo takes the triple jump (built-in)
  64-71    verse                                the field events: a flare, a black swan, a sixteen-pound shot, a camel, a misted stone, rings
  72-79    verse                                LAP 2, red and gold. DROP. The relay: a huddle, the baton, a bird (built-in), a ticket, a pie
  80-87    the hook again, level hum            the photo finish and the stewards; THE BELL, a strobe, chant, lamps
  88-95    refrain, full; chant; stop           LAP 1: THE VICTORY LAP, THE ONLY RAINBOW. The whole meet again in every
                                                colour, a beam list between any two events; the title over the last chant; dark

THE MOTIF is the start: three red lamps on the three shouts, dark on beat 4, a GREEN flash on the bar line. It is the same three lamps each
time and a bigger start each time. After it comes the lap board, which counts DOWN the way a trackside counter does: 7, 6, 5, 4, 3, 2, 1, never
on the same board twice (`lap_board`). THE LEAD is the sprinter: blocks, drive, stride, a copy on their heels, the tape, the podium.
COLOUR: chequer white all through; racing red and white, green, gold for the medals nobody got, cyan for the copy, blue in the half-light; all six
only from PEAK. THE TYPE is Futural leaning forward, over speed lines. THE LISTS are track things built for this song (LISTS): a staggered start,
hurdles, floodlights, a clock hand, a wave round the stand, a hammer, a baton, spikes, steps, chequers.
WORDS: the page is optional and read at runtime. WORDS names a few plain words by digest; pictures and their times are the same without.
Lines about sex, drugs or a named person get the event instead: a lance, a shot, the bar. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, illustrate, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "Victory Lap"
ARTIST = "Fred again.., Skepta, PlaqueBoyMax"
AUDIO = "music/victory-lap.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "victory-lap-lyrics.txt"
DURATION = 165.857

BPM = 140.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.742                                  # the first full bar; the chant before it is bar -1
END = 95.72                                   # where the file stops, in bars
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
G = m.Grid(BPM)

SECTIONS = ((-1, "the lamps"), (0, "floodlights"), (8, "lap 7: the meet"), (16, "lap 6: under way"), (24, "lap 5: fourth place"),
            (32, "lap 4: the copycat"), (40, "infield, half-light"), (48, "under the stand"), (56, "lap 3: at speed"), (64, "field events"),
            (72, "lap 2: the relay"), (80, "photo finish"), (86, "the bell"), (88, "lap 1: VICTORY LAP"))
DROPS = (8, 16, 24, 32, 56, 72, 88)
LAMPS = (-1, 7, 15, 23, 31, 55, 87)           # the bars with the chant: three lamps, then dark on beat 4
PEAK = 88
_seeded = random.Random("victory-lap")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # the drops with a haze sweep among the pictures: lap 4
BUILTINS = {60.25: "prog:animation_a:33", 74.25: "prog:animation_a:20"}         # a kangaroo, a bird of prey swooping: a bar and a half or more each
WORD = "VICTORY LAP"
NAMES = ("FRED AGAIN..", "SKEPTA", "PLAQUEBOYMAX")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

RACE, GRASS, MEDAL, COPY, NIGHT = ("white", "red"), ("green", "white"), ("yellow", "white"), ("cyan", "white"), ("blue", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  infield, half-light' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song (beats count from 0) ----------------------------

ONSETS = ((-1, 0), (-1, 3.5), *[(n, 3) for n in range(6)], (6, 3),                                            # the pickup, the refrain
          (7, 3.5), (9, 0), *[(n, 3) for n in range(9, 15)],
          (15, 3), (17, 0), (17, 3), (18, 2.75), *[(n, 3) for n in range(19, 23)],
          (23, 1.75), (24, 2.75), (25, 2.5), *[(n, 3) for n in range(26, 30)], (31, 0),                          # what might have been
          (31, 3), (32, 3), (33, 3.5), (34, 3.5), (35, 3), (36, 2.75), (38, 0.5), (39, 0),
          (40, 1), (41, 3.75), (42, 3), (43, 3), (44, 3), (45, 3), (46, 2.75),
          (47, 3), (48, 3.5), (49, 3), (50, 2.75), *[(n, 3) for n in range(51, 54)], (55, 0),
          (55, 3), (57, 0), *[(n, 3) for n in range(57, 61)], (61, 2.75), (63, 0),
          (63, 2.75), (64, 3), (65, 2.5), (66, 2.5), (67, 3), (68, 3.5), (69, 3), (70, 1), (70, 3.5),
          (71, 3), (72, 3), (73, 3), (74, 3), (75, 2.75), (76, 2.75), (77, 2), (78, 3),
          (79, 2.75), (80, 2.75), (81, 3), (82, 2.75), (83, 3), (84, 2.5), (85, 3), (87, 0),
          (87, 3), (89, 0), (89, 3), (90, 2.75), (91, 3), (92, 3), (93, 2.75), (95, 0))

# The only words that may leave the page: line -> (which words of it, the start of their sha-256). Anything else stays there.
WORDS = {42: ((0,), "c2e10c20bf46"), 45: ((-1,), "9b4ef3e5b7b4"), 58: ((2,), "86f519b62f87"), 78: ((-2, -1), "dcbe3413cdd2"), 86: ((-1,), "e6ac32cfa83f")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text or None, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {math.floor(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}"
            for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail or its light -----------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _oval(w: float, h: float, n: int = 5) -> list:
    """A running track: two straights and two bends, h its half-height and w its half-length."""
    s = w - h
    return [[s, -h], *_arc(s, 0, h, h, -90, 90, n)[1:], *_arc(-s, 0, h, h, 90, 270, n), [s, -h]]


def _pose(head, neck, hip, le, lh, re_, rh, lk, lf, rk, rf) -> dict:
    return illustrate._pose(head, neck, hip, le, lh, re_, rh, lk, lf, rk, rf)


BODY = {
    "set": _pose((58, 14), (38, 8), (-22, 34), (40, -28), (42, -72), (36, -28), (34, -72), (4, -22), (-34, -72), (-26, -26), (-74, -66)),
    "drive": _pose((52, 58), (36, 42), (-14, -4), (62, 26), (84, 52), (8, 44), (-18, 22), (32, 0), (14, -40), (-42, -42), (-86, -66)),
    "stride": _pose((22, 82), (14, 62), (-4, 2), (42, 38), (62, 62), (-18, 44), (-36, 14), (38, 6), (34, -46), (-22, -46), (-72, -56)),
    "pass": _pose((16, 82), (8, 62), (-2, 2), (36, 42), (52, 70), (-26, 40), (-34, 8), (4, -46), (-10, -94), (48, -6), (36, -52)),
    "tape": _pose((8, 74), (4, 54), (-6, -6), (-34, 74), (-58, 98), (38, 74), (62, 98), (30, -28), (18, -78), (-24, -48), (-64, -72)),
    "back": _pose((-2, 84), (12, 62), (-4, 2), (42, 38), (62, 62), (-18, 44), (-36, 14), (38, 6), (34, -46), (-22, -46), (-72, -56)),
    "throw": _pose((-14, 68), (-8, 48), (-14, -12), (22, 58), (50, 74), (-36, 56), (-58, 40), (22, -44), (46, -94), (-32, -50), (-62, -92)),
    "aim": _pose((-14, 62), (-8, 42), (-14, -12), (22, 54), (52, 58), (-44, 46), (-58, 74), (22, -44), (46, -94), (-32, -50), (-62, -92)),
    "thrown": _pose((22, 62), (12, 44), (-12, -12), (-6, 14), (-28, -4), (40, 54), (70, 62), (18, -46), (16, -94), (-38, -44), (-74, -70)),
    "sit": _pose((-4, 62), (-2, 42), (4, -20), (-26, 22), (-44, 8), (24, 24), (44, 8), (-20, -8), (-26, -20), (30, -8), (34, -20)),
}


def _body(pose: str, scale: float = 1.0, dx: float = 0, dy: float = 0, mirror: bool = False, role: int | None = None, **how) -> list:
    parts = illustrate.place(illustrate.figure(BODY.get(pose, pose), **how), scale, dx, dy, mirror)
    return parts if role is None else [(role, s) for _, s in parts]


def _sprinter(k: int = 0) -> list:
    """The runner: 0 set, in the blocks; 1 driving out of them; 2 a stride; 3 the other; 4 through the tape; 5 a look back."""
    k %= 6
    if k == 0:
        return _body("set") + [(1, [[-92, -92], [-66, -52], [-56, -92]]), (1, [[-52, -92], [-26, -58], [-16, -92]]), (1, [[-100, -92], [100, -92]])]
    if k == 4:
        return _body("tape") + [(1, [[-98, 30], [-40, 14], [2, 26], [40, 8], [98, 34]])]
    trail = [(1, [[-96, y], [-96 + d, y]]) for y, d in ((58, 40), (36, 26))]
    return _body(("", "drive", "stride", "pass", "", "back")[k]) + trail


def _copycat(k: int = 0) -> list:
    """A runner and, right behind, somebody doing exactly the same: nearer on the second step."""
    d = (-52, -26)[k % 2]
    pose = ("stride", "pass")[k % 2]
    return _body(pose, 0.86, 42, 0, role=0) + _body(pose, 0.86, d - 4, 0, role=1)


def _tea_cup(k: int = 0) -> list:
    """A teapot (0 steaming, 1 pouring) that turns out to be the winners' cup (2, 3 with a shine on it)."""
    k %= 4
    if k < 2:
        pot = [(0, [[-30, 34], [-56, 10], [-56, -30], [-34, -62], [34, -62], [56, -30], [56, 10], [30, 34], [-30, 34]]), (0, [[-22, 36], [-10, 50], [10, 50], [22, 36]]),
               (0, _arc(0, 58, 7, 7, 90, 450, 5)), (0, [[56, 4], [74, 14], [82, 40], [98, 46]]), (0, [[54, -28], [84, -8], [98, 46]]), (0, _arc(-58, -12, 34, 28, 80, 280, 6))]
        if k == 0:
            return pot + [(1, [[x, 62], [x - 9, 74], [x + 7, 86], [x, 98]]) for x in (60, 84)]
        return _all(pot, turn=-26, scale=0.88, dx=-10, dy=12) + [(1, [[74, 2], [84, -30], [84, -92]]), (1, [[62, -92], [98, -92]])]
    cup = [(0, [[-46, 84], [-42, 30], [-22, 0], [-8, -10], [-8, -48], [8, -48], [8, -10], [22, 0], [42, 30], [46, 84], [-46, 84]]),
           (0, [[-46, 72], [-84, 72], [-82, 34], [-36, 18]]), (0, [[46, 72], [84, 72], [82, 34], [36, 18]]), (0, [[-34, -48], [-40, -84], [40, -84], [34, -48], [-34, -48]])]
    if k == 2:
        return cup + [(1, _arc(0, 48, 14, 14, 90, 450, 5))]
    return cup + [(1, _ray(0, 48, d, 8, 24)) for d in (90, 210, 330)] + [(1, _ray(0, 40, d, 100, 118)) for d in (20, 160)] + [(1, _ray(s * 60, 84, 90 - s * 40, 4, 20)) for s in (-1, 1)]


def _spikes(k: int = 0) -> list:
    """A running shoe with spikes under it: 0 flat, 1 up on its toe with speed behind it, 2 a pair, both for the same foot."""
    shoe = [(0, [[-92, 38], [-52, 42], [-30, 24], [10, 6], [70, -8], [94, -24], [92, -40], [-88, -40], [-96, -8], [-92, 38]]),
            (1, [[-28, 20], [-16, -4]]), (1, [[-10, 14], [2, -10]]), (1, [[8, 6], [20, -16]]), *[(1, [[x, -40], [x + 5, -56], [x + 10, -40]]) for x in (10, 36, 62)]]
    k %= 3
    if k == 0:
        return shoe
    if k == 1:
        return _all(shoe, turn=-24, scale=0.88, dx=14, dy=6) + [(0, [[-98, y], [-98 + d, y]]) for y, d in ((-14, 34), (-34, 48), (-54, 62))]
    return _all(shoe[:4], scale=0.68, dx=-26, dy=42) + _all(shoe[:4], scale=0.68, dx=26, dy=-42)


def _lance(k: int = 0) -> list:
    """A javelin, which is a lance that has been let go: 0 drawn back, 1 gone, 2 in the grass."""
    k %= 3
    if k == 0:
        return _body("aim", 0.94, 0, -6) + [(1, [[-100, 54], [84, 96]]), (1, [[68, 100], [86, 96], [74, 84]])]
    if k == 1:
        return _body("thrown", 0.72, -52, -24) + [(1, [[2, 44], [96, 84]]), (1, [[78, 88], [98, 85], [86, 68]]), (1, [[-26, 40], [-10, 46]])]
    return [(1, [[-46, 92], [32, -58]]), (1, [[-8, 38], [8, 8]]), (0, [[-100, -58], [100, -58]]), *[(0, [[x, -58], [x + 5, -34], [x + 10, -58]]) for x in (-70, 0, 60)],
            (0, _arc(32, -58, 60, 26, 180, 360, 6))]


def _water_weed(k: int = 0) -> list:
    """Weed at the bottom of the water jump: three fronds that lean one way, then the other."""
    s = (1, -1)[k % 2]
    out = []
    for x, h in ((-52, 130), (0, 168), (52, 120)):
        stem = [[x + s * 16 * math.sin(i * 1.15), -92 + h * i / 6] for i in range(7)]
        out += [(0, stem), *[(0, [stem[i], [stem[i][0] + d * 26, stem[i][1] + 18]]) for i, d in ((2, 1), (3, -1), (4, 1))]]
    return out + [(1, [[-98, 84 + 6 * s], [-66, 92 - 6 * s], [-34, 84 + 6 * s], [0, 92 - 6 * s], [34, 84 + 6 * s], [66, 92 - 6 * s], [98, 84 + 6 * s]])]


def _water_jump(k: int = 0) -> list:
    """The steeplechase barrier: 0 going over it, 1 in with a splash."""
    fence = [(0, [[-60, -92], [-60, -34], [-8, -34], [-8, -92]]), (0, [[-68, -20], [0, -20], [0, -34], [-68, -34], [-68, -20]])]
    pool = [(1, [[4, -78], [26, -70], [48, -78], [70, -70], [98, -78]])]
    if k % 2 == 0:
        return fence + pool + _body("stride", 0.62, -14, 38, simple=True)
    return fence + pool + _body("tape", 0.6, 48, 0, simple=True) + [(1, _ray(50, -70, d, 24, 58)) for d in (20, 48, 132, 160)]


def _triple(k: int = 0) -> list:
    """The triple jump: 0 the hop, 1 the skip, 2 the jump, the sand flying."""
    k %= 3
    x, y, pose = ((-56, 0, "pass"), (0, 22, "stride"), (40, 14, "tape"))[k]
    arcs = [(1, _arc(-60 + 50 * i, -72, 25, 34, 180, 0, 5)) for i in range(k + 1)]
    out = _body(pose, 0.7, x, y + 8) + arcs + [(0, [[-98, -74], [46, -74]])]
    return out + ([(1, _ray(68, -74, d, 10, 36)) for d in (30, 60, 90, 120, 150)] if k == 2 else [(1, [[46, -74], [52, -86], [98, -86]])])


def _tannoy(k: int = 0) -> list:
    """The stadium tannoy, two horns on a pole: 0 one wave from each, 1 two."""
    out = [(0, [[0, -98], [0, 40]])]
    for s in (-1, 1):
        out += [(0, [[s * 6, 48], [s * 22, 48], [s * 58, 82], [s * 58, 2], [s * 22, 34], [s * 6, 34]]), (1, _arc(s * 46, 42, 32, 40, 40 if s > 0 else 140, -40 if s > 0 else 220, 4))]
        if k % 2:
            out.append((1, _arc(s * 40, 42, 58, 62, 40 if s > 0 else 140, -40 if s > 0 else 220, 5)))
    return out


def _squeezy(k: int = 0) -> list:
    """A runner's water bottle: 0 standing, 1 tipped and squeezed."""
    b = [(0, [[-34, -92], [-34, 6], [-26, 18], [-34, 32], [-26, 48], [26, 48], [34, 32], [26, 18], [34, 6], [34, -92], [-34, -92]]), (0, [[-12, 48], [-9, 78], [9, 78], [12, 48]]), (1, [[-34, -30], [34, -30]]), (1, [[-34, -58], [34, -58]])]
    if k % 2 == 0:
        return b
    return _all(b, turn=-118, scale=0.74, dx=-34, dy=30) + [(1, [[36 + d, -4 - d * 0.4], [66 + d, -34], [78 + d, -84]]) for d in (0, 14)]


def _high_bar(k: int = 0) -> list:
    """The high jump, and somebody growing up under it: 0 small, the bar low; 1 taller, the bar up; 2 over it."""
    k %= 3
    y = (-10, 34, 40)[k]
    stand = [(0, [[-92, -94], [-92, 88]]), (0, [[92, -94], [92, 88]]), (1, [[-92, y], [92, y]])]
    if k == 2:
        return stand + _all(_body("tape", 0.68), turn=78, dx=4, dy=66) + [(1, _rect(70, 12, 0, -80))]
    return stand + _body(("stand", "wave")[k], (0.42, 0.62)[k], 0, (-54, -34)[k])


def _neck_medal(k: int = 0) -> list:
    """A medal on its ribbon: 0 hanging still, 1 swinging away."""
    medal = [(0, [[-46, 98], [-12, 4]]), (0, [[46, 98], [12, 4]]), (0, [[-24, 98], [0, 30], [24, 98]]), (1, _arc(0, -38, 44, 44, 90, 450, 12)), (1, [[-10, -20], [4, -10], [4, -66]]), (1, [[-10, -66], [18, -66]])]
    return _all(medal, turn=26, dx=20, dy=4, scale=0.92) if k % 2 else medal


def _fourth(k: int = 0) -> list:
    """The podium with its three places taken, and somebody left standing beside it: 0 looking on, 1 slumped."""
    steps = [(0, [[-98, -92], [-98, -38], [-58, -38], [-58, -14], [-14, -14], [-14, -52], [28, -52], [28, -92], [-98, -92]])]
    crowd = []
    for x, y in ((-78, 12), (-36, 36), (7, -2)):
        crowd += [(1, _arc(x, y, 9, 9, 90, 450, 4)), (1, [[x - 14, y + 12], [x, y - 14], [x + 14, y + 12]]), (1, [[x, y - 14], [x, y - 40]])]
    return steps + crowd + _body(("stand", "slump")[k % 2], 0.6, (66, 74)[k % 2], (-34, -40)[k % 2], simple=True)


def _judge(k: int = 0) -> list:
    """A line judge: 0 the flag down, 1 the flag up: a foul."""
    who = _body("reach" if k % 2 else "stand", 0.86, -20, -8)
    if k % 2:
        return who + [(1, [[-9, 78], [18, 98], [84, 90], [76, 66], [88, 44], [6, 54]])]
    return who + [(1, [[4, -8], [30, -50], [78, -34], [58, -4], [18, -24]])]


def _watched(k: int = 0) -> list:
    """Somebody walking, and everybody's eyes on them; the eyes follow."""
    d = (-7, 7)[k % 2]
    out = _body(("pass", "stride")[k % 2], 0.56, (-10, 12)[k % 2], -34)
    for x, y in ((-68, 58), (0, 76), (68, 58)):
        out += [(1, [[x - 28, y], [x, y + 15], [x + 28, y], [x, y - 15], [x - 28, y]]), (1, _arc(x + d, y, 7, 7, 90, 450, 4))]
    return out


def _served(k: int = 0) -> list:
    """A plate, with a knife and fork: 0 laid, 1 closing in; there is a runner on the plate."""
    d = (0, 14)[k % 2]
    fork = [(0, [[-86 + d, -92], [-86 + d, 14]]), (0, [[-100 + d, 62], [-100 + d, 24], [-86 + d, 14], [-72 + d, 24], [-72 + d, 62]]), (0, [[-86 + d, 14], [-86 + d, 62]])]
    knife = [(0, [[86 - d, -92], [86 - d, 62], [72 - d, 30], [72 - d, -14], [86 - d, -14]])]
    return fork + knife + [(0, _arc(0, -8, 56 - d, 56 - d, 90, 450, 12))] + _body("stride", 0.42, 0, -10, role=1, simple=True)


def _tally_board(k: int = 0) -> list:
    """A scoreboard for a game: 1-0, then 2-1, two teams in lamps."""
    one = lambda x: [[x - 8, 24], [x + 4, 34], [x + 4, -26]]
    two = lambda x: [[x - 16, 24], [x, 34], [x + 16, 22], [x + 12, 4], [x - 16, -26], [x + 18, -26]]
    left, right = (one(-46), _arc(46, 4, 18, 30, 90, 450, 8)) if k % 2 == 0 else (two(-46), one(46))
    return [(0, _rect(96, 56, 0, 4)), (0, [[0, 60], [0, -52]]), (1, left), (1, right), (0, [[-56, -52], [-56, -96]]), (0, [[56, -52], [56, -96]])]


def _mascot(k: int = 0) -> list:
    """The meet's mascot: 0 standing on its hands, being silly; 1 to attention, behaving."""
    ears = [(1, _arc(s * 27, 86, 13, 13, 90 - s * 130, 90 + s * 130, 6)) for s in (-1, 1)] + [(1, _arc(0, 58, 9, 6, 90, 450, 5))]
    who = _body("stand", 0.9, 0, -6, head=26) + ears
    if k % 2:
        return who
    return _all(_body("free", 0.86, 0, 0, head=26) + ears, turn=168) + [(1, _arc(x, -40, 14, 14, a, a + 220, 4)) for x, a in ((-80, 60), (80, -100))]


def _spot_stage(k: int = 0) -> list:
    """Somebody on a stage in a cone of light: 0 the light finds them, 1 coins come down."""
    out = [(0, [[-98, -92], [-98, -66], [98, -66], [98, -92]]), (1, [[-16, 98], [-62, -64]]), (1, [[16, 98], [62, -64]]), *_body(("stand", "free")[k % 2], 0.62, 0, -4)]
    return out + [(1, _arc(x, y, 11, 11, 90, 450, 5)) for x, y in ((-78, 40), (82, 20), (-76, -22), (78, 70))] if k % 2 else out


def _sorry(k: int = 0) -> list:
    """A sorry face: 0 its mouth down, 1 a tear on its cheek, its head on one side."""
    f = [(0, _arc(0, 0, 92, 92, 90, 450, 14)), (0, [[-50, 40], [-20, 52]]), (0, [[50, 40], [20, 52]]), (0, _arc(-32, 18, 8, 10, 90, 450, 5)), (0, _arc(32, 18, 8, 10, 90, 450, 5)), (0, _arc(0, -62, 38, 28, 160, 20, 5))]
    return _all(f + [(1, [[38, -2], [26, -26], [38, -40], [50, -26], [38, -2]])], turn=-12) if k % 2 else f


def _ice_bath(k: int = 0) -> list:
    """An ice bath after the race: 0 in up to the neck, 1 the cubes bob."""
    d = (0, 9)[k % 2]
    cube = lambda x, y: _all([(1, _rect(12, 12))], turn=(12, -16)[k % 2], dx=x, dy=y)
    return [(0, [[-92, 4], [-76, -78], [76, -78], [92, 4], [-92, 4]]), (0, [[-96, 14], [96, 14]]), (0, _arc(0, 58, 20, 22, 90, 450, 8)), (0, [[-34, 16], [-20, 32], [20, 32], [34, 16]]),
            *cube(-62, 30 + d), *cube(64, 34 - d), (1, [[-50, -20], [-20, -28], [10, -20], [40, -28]])]


def _faders(k: int = 0) -> list:
    """A mixing desk's faders: two mixes of the same five."""
    ys = ((40, -10, 20, -40, 50), (-30, 44, -50, 26, -6))[k % 2]
    out = [(0, _rect(98, 78))]
    for x, y in zip((-72, -36, 0, 36, 72), ys):
        out += [(0, [[x, -60], [x, 60]]), (1, _rect(13, 8, x, y))]
    return out


def _flower_stone(k: int = 0) -> list:
    """A headstone: 0 plain, 1 with a flower laid at its foot."""
    out = [(0, [[-54, -78], [-54, 40], [-38, 74], [0, 90], [38, 74], [54, 40], [54, -78]]), (0, [[-92, -78], [92, -78]]), (1, [[-22, 44], [22, 44]]), (1, [[-28, 22], [28, 22]])]
    return out + ([(1, [[22, -76], [44, -46]]), (1, _arc(50, -36, 12, 12, 0, 360, 5)), (1, [[34, -60], [48, -66]])] if k % 2 else [(1, [[-16, 0], [16, 0]])])


def _half_ticket(k: int = 0) -> list:
    """A ticket with a perforation down the middle: 0 whole, 1 torn: half of it."""
    if k % 2 == 0:
        return [(0, [[-96, 46], [96, 46], [96, 14], [84, 0], [96, -14], [96, -46], [-96, -46], [-96, -14], [-84, 0], [-96, 14], [-96, 46]]), *[(1, [[0, y], [0, y - 14]]) for y in (42, 16, -10, -30)],
                (1, [[-66, 18], [-24, 18]]), (1, [[-66, -10], [-24, -10]]), (1, _arc(46, 0, 20, 20, 90, 450, 7))]
    half = lambda s: [(0, [[s * 4, 46], [s * 14, 26], [s * 4, 6], [s * 14, -16], [s * 4, -46], [s * 84, -46], [s * 84, 46], [s * 4, 46]])]
    return _all(half(-1), turn=12, dx=-12, dy=-14) + _all(half(1) + [(1, _arc(48, 0, 18, 18, 90, 450, 7))], turn=-10, dx=12, dy=18)


def _boss_chair(k: int = 0) -> list:
    """The big chair: 0 its back to you, 1 swung round, with somebody in it."""
    base = [(0, [[0, -34], [0, -68]]), (0, [[-48, -92], [0, -68], [48, -92]]), (0, [[-60, -34], [60, -34]])]
    back = [(0, [[-46, -34], [-56, 50], [-36, 92], [36, 92], [56, 50], [46, -34]])]
    arms = [(1, [[s * 52, 4], [s * 80, 4], [s * 80, -34], [s * 60, -34]]) for s in (-1, 1)]
    if k % 2 == 0:
        return base + back + arms + [(1, [[-26, 60], [26, 60]]), (1, [[-28, 30], [28, 30]])]
    return base + back + arms + _body("sit", 0.8, 0, 14, role=1)


def _loose_plug(k: int = 0) -> list:
    """A plug and its socket: 0 just out of reach, 1 sparks."""
    d = (0, -10)[k % 2]
    plug = [(0, [[-98, -6], [-80, 6], [-66, 0], [-56, 0]]), (0, [[-56, -28], [-56, 28], [-26, 28], [-16, 14], [-16, -14], [-26, -28], [-56, -28]]), (0, [[-16, 10], [4, 10]]), (0, [[-16, -10], [4, -10]])]
    socket = [(0, _rect(30, 44, 64, 0)), (0, [[48, 14], [48, 6]]), (0, [[48, -6], [48, -14]])]
    return _all(plug, dx=-d) + socket + ([(1, _ray(22, 0, a, 8, r)) for a, r in ((60, 60), (95, 78), (130, 50), (-60, 60), (-95, 78), (-130, 50))] if k % 2 else [(1, [[12, 24], [22, 34]]), (1, [[12, -24], [22, -34]])])


def _blown_up(k: int = 0) -> list:
    """Something being inflated: 0 small, 1 huge, 2 gone."""
    k %= 3
    if k == 2:
        return [(1, _ray(0, 10, 20 + 40 * i, 34, (92, 70)[i % 2])) for i in range(9)] + [(0, [[-10, -40], [2, -58], [-8, -76], [4, -96]])] + [(0, _arc(0, 10, 22, 22, 20, 200, 4))]
    r = (30, 70)[k]
    return [(0, _arc(0, 98 - r - 4, r, r * 1.02, 270, 630, 12)), (0, [[0, 94 - 2 * r - 2], [-9, 80 - 2 * r], [9, 80 - 2 * r], [0, 94 - 2 * r - 2]]), (1, [[0, 80 - 2 * r], [8, 62 - 2 * r], [-6, 44 - 2 * r], [0, -98]]),
            (1, _arc(-r * 0.36, 98 - r + r * 0.3, r * 0.3, r * 0.3, 100, 190, 3))]


def _dove(k: int = 0) -> list:
    """A dove with a sprig: wings up, wings down."""
    up = k % 2 == 0
    wing = [[14, -4], [6, 40], [-22, 92], [-40, 74], [-52, 30], [-44, -14]] if up else [[14, -20], [0, -62], [-30, -96], [-44, -72], [-48, -26]]
    far = [[30, 2], [44, 44], [36, 82], [18, 66], [8, 36]] if up else [[-30, -14], [-58, 24], [-34, 26], [-2, -6]]
    return [(0, [[92, 24], [74, 38], [54, 30], [24, 0], [-44, -16], [-98, 2], [-84, -22], [-50, -36], [0, -44], [44, -30], [68, 4], [92, 24]]), (0, wing), (0, far),
            (1, [[92, 24], [100, 6], [94, -18]]), (1, [[100, 6], [112, 0]]), (1, [[97, -4], [82, -12]])]


def _hare(k: int = 0) -> list:
    """The hare, asleep on the track: 0, and dreaming on the second step."""
    z = lambda x, y, r: (1, [[x - r, y + r], [x + r, y + r], [x - r, y - r], [x + r, y - r]])
    out = [(0, [[-92, -52], [-88, -14], [-52, 12], [0, 8], [34, -14], [52, 0], [78, -4], [92, -26], [78, -46], [44, -52], [-92, -52]]), (0, [[52, 0], [22, 30], [-10, 34], [6, 18], [38, -8]]), (0, [[62, -20], [76, -20]]), (0, _arc(-92, -36, 9, 9, 40, 320, 4)), (0, [[-100, -58], [100, -58]])]
    return out + ([z(56, 34, 9), z(78, 62, 13)] if k % 2 else [z(60, 40, 10)])


def _tortoise(k: int = 0) -> list:
    """The tortoise, going by: one foot, then the other, its head further out."""
    s = (0, 10)[k % 2]
    return [(0, _arc(-12, -22, 62, 62, 180, 0, 9)), (0, [[-78, -22], [56, -22]]), (0, [[48, -12], [72, 14 + s], [92, 16 + s], [96, 2 + s], [76, -8], [54, -22]]), (1, [[-44, -22], [-26, 14], [2, 14], [20, -22]]), (1, [[-26, 14], [-36, 32]]), (1, [[2, 14], [12, 32]]),
            (0, [[-56, -22], [-60 - s, -52], [-42 - s, -52], [-34, -22]]), (0, [[14, -22], [18 + s, -52], [36 + s, -52], [36, -22]]), (0, [[-100, -58], [100, -58]])]


def _legs(k: int = 0) -> list:
    """Only the legs, running on the pavement: four strides."""
    k %= 4
    knee1, foot1, knee2, foot2 = (((52, 20), (44, -46), (-30, -10), (-86, -36)), ((30, 6), (6, -70), (-6, -14), (-62, -14)), ((8, -4), (-22, -72), (34, 12), (-6, -26)), ((-22, -8), (-74, -44), (48, 18), (56, -48)))[k]
    leg = lambda kn, ft: [[0, 78], [*kn], [*ft], [ft[0] + 26, ft[1] - 6]]
    return [(0, leg(knee1, foot1)), (0, [[-24, 96], [24, 96], [0, 78], [-24, 96]]), (0, leg(knee2, foot2)), (1, [[-98, -82], [-30, -82]]), (1, [[-10, -82], [58, -82]]), (1, [[78, -82], [98, -82]])]


def _platform(k: int = 0) -> list:
    """A train coming into the station: 0 far down the line, 1 here, its lamps on."""
    r = (0.42, 0.95)[k % 2]
    y = (24, 2)[k % 2]
    train = _all([(0, [[-56, -62], [-60, 36], [-40, 78], [40, 78], [60, 36], [56, -62], [-56, -62]]), (0, [[-44, 14], [-38, 54], [38, 54], [44, 14], [-44, 14]]), (1, _arc(-36, -28, 11, 11, 90, 450, 5)), (1, _arc(36, -28, 11, 11, 90, 450, 5))], scale=r, dy=y)
    return train + [(0, [[-98, -98], [-24 * (1 + r), y - 62 * r]]), (0, [[98, -98], [24 * (1 + r), y - 62 * r]])] + ([(1, _ray(s * 34, -26, d if s > 0 else 180 - d, 20, 60)) for s in (-1, 1) for d in (10, -20)] if k % 2 else [(1, [[-90, -40], [-90, 60]]), (1, [[90, -40], [90, 60]])])


def _calling_card(k: int = 0) -> list:
    """A very neat visiting card: 0 square on, 1 tilted so that its edge catches the light."""
    card = [(0, _rect(94, 54)), (1, [[-40, 14], [40, 14]]), (1, [[-26, -4], [26, -4]]), (0, [[-80, -36], [-50, -36]]), (0, [[50, -36], [80, -36]]), (1, _arc(0, 34, 7, 7, 90, 450, 5))]
    return _all(card, turn=16) + [(1, _ray(74, 78, d, 6, 24)) for d in (20, 90, 160, 250)] if k % 2 else card


def _taken_ring(k: int = 0) -> list:
    """A ring in its box: 0 shut, 1 open."""
    if k % 2 == 0:
        return [(0, _rect(56, 34, 0, -34)), (0, [[-56, 0], [-50, 24], [50, 24], [56, 0]]), (1, _rect(8, 6, 0, -2))]
    return [(0, _rect(56, 28, 0, -58)), (0, [[-56, -30], [-66, 10], [-52, 24]]), (0, [[56, -30], [66, 10], [52, 24]]), (1, _arc(0, 0, 32, 32, 100, 440, 10)), (1, [[0, 34], [-20, 58], [-10, 74], [10, 74], [20, 58], [0, 34]]), *[(1, _ray(0, 58, d, 30, 44)) for d in (30, 90, 150)]]


def _flare(k: int = 0) -> list:
    """A smoke flare in the stand: 0 lit, 1 billowing."""
    base = [(0, [[-10, -98], [-10, -44], [10, -44], [10, -98], [-10, -98]])]
    puff = [(1, _arc(x, y, r, r * 0.86, a, a + 250, 6)) for x, y, r, a in (((0, -18, 20, 150), (12, 22, 26, 200), (-10, 62, 28, 20)) if k % 2 == 0 else ((-4, -14, 24, 150), (26, 20, 32, 210), (-26, 34, 32, 80), (12, 70, 30, 0)))]
    return base + puff + [(0, _ray(0, -40, d, 8, 26)) for d in (30, 150)]


def _dark_swan(k: int = 0) -> list:
    """A swan: 0 gliding, 1 its wings going up."""
    neck = [[96, 46], [76, 60], [56, 56], [48, 38], [58, 12], [52, -14], [30, -34], [-40, -40], [-84, -14], [-98, 14], [-66, 4]]
    if k % 2 == 0:
        return [(0, neck), (0, [[-66, 4], [-30, 16], [14, 4], [40, -20]]), (0, [[-50, -8], [-10, -4], [20, -20]]), (1, [[76, 60], [70, 48]]), (1, [[-98, -58], [-60, -66], [-20, -58], [20, -66], [60, -58], [98, -66]])]
    return [(0, neck), (0, [[34, -12], [20, 50], [-20, 98], [-22, 62], [-54, 76], [-46, 42], [-80, 46], [-60, 8]]), (1, [[76, 60], [70, 48]]), (1, [[-98, -66], [-60, -58], [-20, -66], [20, -58], [60, -66], [98, -58]])]


def _shot(k: int = 0) -> list:
    """The shot, sixteen pounds of it: 0 at the neck, 1 on its way."""
    if k % 2 == 0:
        return _body("throw", 0.9, -8, -6) + [(1, _arc(20, 66, 19, 19, 90, 450, 8)), (0, _arc(-10, -94, 78, 10, 200, 340, 5))]
    return _body("thrown", 0.72, -46, -26) + [(1, _arc(66, 58, 26, 26, 90, 450, 9)), (1, [[12, 30], [30, 44]]), (1, [[24, 18], [42, 30]])]


def _dune_camel(k: int = 0) -> list:
    """A camel on a dune: one pair of legs, then the other."""
    s = (8, -8)[k % 2]
    return [(0, [[96, 58], [82, 72], [66, 66], [58, 38], [46, 14], [30, 16], [18, 52], [2, 20], [-14, 20], [-30, 50], [-48, 12], [-62, 0], [-66, -24]]), (0, [[96, 58], [78, 52], [70, 24], [52, -10], [34, -16], [-44, -16], [-62, 0]]),
            (0, [[40, -14], [40 + s, -70]]), (0, [[28, -16], [26 - s, -70]]), (0, [[-38, -16], [-36 + s, -70]]), (0, [[-50, -12], [-54 - s, -70]]), (1, [[-98, -84], [-50, -68], [0, -76], [50, -66], [98, -82]]), (1, _arc(-70, 72, 16, 16, 90, 450, 7))]


def _misted_gem(k: int = 0) -> list:
    """A cut stone with cloud across it, the cloud drifting."""
    d = (-16, 20)[k % 2]
    gem = [(0, [[-60, 62], [60, 62], [92, 24], [0, -92], [-92, 24], [-60, 62]]), (0, [[-92, 24], [92, 24]]), (0, [[-32, 24], [0, 62], [32, 24], [0, -92], [-32, 24]])]
    return gem + [(1, [[x + d, y - 28] for x, y in ((-70, 0), (-78, 16), (-60, 28), (-46, 24), (-30, 42), (-4, 40), (8, 24), (28, 30), (44, 14), (36, 0), (-70, 0))])]


def _four_rings(k: int = 0) -> list:
    """Four finger rings, set apart, each with its own stone; they glint in turn."""
    out = []
    for i, (x, y) in enumerate(((-54, 40), (54, 40), (-54, -60), (54, -60))):
        out += [(0, _arc(x, y, 26, 24, 110, 430, 7)), (1, [[x, y + 24], [x - 14, y + 38], [x, y + 50], [x + 14, y + 38], [x, y + 24]])]
        if i % 2 == k % 2:
            out.append((1, [[x + 20, y + 50], [x + 32, y + 60]]))
    return out


def _hot_grill(k: int = 0) -> list:
    """A barbecue: 0 smoking, 1 flames through the bars."""
    out = [(0, [[-80, 10], [-66, -32], [66, -32], [80, 10], [-80, 10]]), *[(0, [[x, 10], [x, 22]]) for x in (-50, 0, 50)], (0, [[-40, -32], [-62, -96]]), (0, [[40, -32], [62, -96]]), (0, [[-90, 22], [90, 22]])]
    if k % 2:
        return out + [(1, [[x - 18, 26], [x - 20, 48], [x - 4, 88], [x + 6, 60], [x + 18, 46], [x + 14, 26]]) for x in (-50, 4, 56)]
    return out + [(1, [[x, 32], [x - 10, 50], [x + 8, 68], [x - 4, 90]]) for x in (-46, 0, 46)]


def _coin_bite(k: int = 0) -> list:
    """A coin and a mouth: 0 on its way, 1 bitten, as winners do."""
    d = (-28, 6)[k % 2]
    lips = [(0, [[-22, 0], [8, 36], [30, 28], [52, 36], [94, 0], [52, -36], [8, -36], [-22, 0]]), (0, [[-22, 0], [16, 12 + 3 * (k % 2)], [58, 12], [94, 0]]), (0, [[-22, 0], [16, -12], [58, -12], [94, 0]])]
    return lips + [(1, _arc(-52 + d, 0, 38, 38, 30 if k % 2 else 90, 330 if k % 2 else 450, 10)), (1, [[-62 + d, 8], [-50 + d, 18], [-50 + d, -18]]), (1, [[-62 + d, -18], [-38 + d, -18]])]


def _set_jaw(k: int = 0) -> list:
    """A face that won't smile: 0 flat, 1 one corner gives it away, a glint on the teeth."""
    f = [(0, _arc(0, 0, 92, 92, 90, 450, 14)), (0, [[-52, 34], [-18, 34]]), (0, [[52, 34], [18, 34]]), (0, _arc(-34, 18, 7, 9, 90, 450, 5)), (0, _arc(34, 18, 7, 9, 90, 450, 5))]
    if k % 2 == 0:
        return f + [(1, [[-38, -36], [38, -36]])]
    return f + [(1, [[-38, -36], [10, -38], [40, -18], [34, -44], [0, -56], [-38, -36]]), (1, [[-10, -38], [-10, -54]]), (1, [[12, -38], [12, -52]]), (1, _ray(62, -8, 45, 6, 26)), (1, _ray(62, -8, -20, 6, 26))]


def _huddle(k: int = 0) -> list:
    """A team huddle, from above: heads together, arms round each other, no way in."""
    t = 36 * (k % 2)
    out = []
    for i in range(5):
        c, s = math.cos(math.radians(t + 72 * i)), math.sin(math.radians(t + 72 * i))
        out.append((0, _arc(34 * c, 34 * s, 16, 16, 90, 450, 5)))
        out.append((1, _arc(66 * c, 66 * s, 32, 32, t + 72 * i - 100, t + 72 * i + 100, 5)))
    return out


def _handover(k: int = 0) -> list:
    """The relay: 0 the baton held out, 1 it changes hands."""
    d = (0, 12)[k % 2]
    return _body(("drive", "stride")[k % 2], 0.66, -54 + d, 0) + _body("stride", 0.66, 60 - d // 2, 0, simple=True) + [(1, [[2 + d / 2, 34 - d / 3], [28 + d / 2, 26 - d / 3], [30 + d / 2, 33 - d / 3], [4 + d / 2, 41 - d / 3], [2 + d / 2, 34 - d / 3]])]


def _pie_dish(k: int = 0) -> list:
    """A pie, from above: 0 whole, 1 cut, 2 a slice taken out of it."""
    k %= 3
    vent = [(1, _ray(0, 0, d, 14, 34)) for d in (60, 150, 240, 330)]
    if k == 0:
        return [(0, _arc(0, 0, 94, 94, 90, 450, 16)), (0, _arc(0, 0, 76, 76, 90, 450, 14)), *vent]
    if k == 1:
        return [(0, _arc(0, 0, 94, 94, 90, 450, 16)), (1, [[60, 72], [0, 0], [92, 14]]), (1, [[60, 72], [0, 0]]), *vent[1:3], (0, _arc(0, 0, 76, 76, 60, 365, 11))]
    away = [(1, [[0, 0], [60, 72], [82, 46], [93, 12], [0, 0]])]
    return [(0, [[0, 0], *_arc(0, 0, 90, 90, 52, 368, 14), [0, 0]]), (0, _arc(0, 0, 72, 72, 56, 364, 11)), *_all(away, scale=0.92, dx=26, dy=20), *vent[1:3]]


def _photo_line(k: int = 0) -> list:
    """A photo finish: two of them and one line. 0 level, 1 a chest in front."""
    d = (0, 14)[k % 2]
    return [(1, [[52, -98], [52, 98]]), *_body("tape", 0.6, 16 + d, 46, simple=True), *_body("stride", 0.62, -8 - d, -42, simple=True, role=1), *[(0, [[-98, y], [-70, y]]) for y in (72, 40, -20, -52)], (0, [[-98, -98], [98, -98]])]


def _last_bell(k: int = 0) -> list:
    """The bell for the last lap: swung one way, then the other, ringing."""
    t = (-20, 20)[k % 2]
    bell = _all([(0, [[-66, -46], [-46, -26], [-40, 28], [-20, 58], [20, 58], [40, 28], [46, -26], [66, -46], [-66, -46]]), (0, _arc(0, 66, 10, 10, 90, 450, 5)), (1, _arc(-10 if k % 2 else 10, -58, 13, 13, 90, 450, 6))], turn=t)
    return bell + [(1, _arc(0, 0, r, r, a - 18, a + 18, 3)) for r in (84, 98) for a in (180, 0)]


def _laurels(k: int = 0) -> list:
    """A laurel wreath, open at the top; its leaves ripple."""
    out = []
    for s in (-1, 1):
        stem = [[s * p[0], p[1]] for p in _arc(0, 0, 72, 78, -86, 62, 7)]
        out.append((0, stem))
        for i in (1, 2, 3, 4, 5, 6):
            x, y = stem[i]
            a = math.radians(-86 + 148 * i / 7 + (52 if i % 2 == k % 2 else 28))
            out.append((1, [[x, y], [x + s * 26 * math.cos(a), y + 26 * math.sin(a)]]))
    return out


def _crowned(k: int = 0) -> list:
    """The top of the podium: 0 up on it, arms up; 1 a leap off it."""
    block = [(1, [[-94, -96], [-94, -66], [-34, -66], [-34, -44], [34, -44], [34, -74], [94, -74], [94, -96]]), (1, [[-7, -62], [2, -54], [2, -84]])]
    return block + _body(("free", "jump")[k % 2], 0.7, 0, (24, 38)[k % 2])


_ICONS = (  # name, drawing, steps, motion, note, energy, more tags
    ("track_sprinter", _sprinter, 6, {8: 160}, "a sprinter: set, driving, two strides, through the tape, a look back", 4, ("people",)),
    ("copycat_runner", _copycat, 2, {11: 130}, "a runner and somebody doing exactly the same right behind", 3, ("people", "playful")),
    ("tea_trophy", _tea_cup, 4, {8: 165}, "a teapot steaming, pouring, then the winners' cup, then shining", 3, ("playful",)),
    ("spiked_shoe", _spikes, 3, {11: 130}, "a running shoe with spikes, up on its toe, then two for the same foot", 3, ()),
    ("javelin_throw", _lance, 3, {11: 110}, "a javelin drawn back, gone, and in the grass", 4, ("people",)),
    ("water_weed", _water_weed, 2, {11: 150}, "weed in the water, leaning one way and the other", 2, ()),
    ("water_jump", _water_jump, 2, {11: 120}, "a steeplechaser over the barrier, then in with a splash", 4, ("people",)),
    ("triple_jump", _triple, 3, {11: 120}, "the triple jump: hop, skip, jump", 4, ("people",)),
    ("twin_tannoy", _tannoy, 2, {11: 150}, "two stadium horns on a pole, louder on the second step", 4, ("music",)),
    ("squeezy_bottle", _squeezy, 2, {8: 170}, "a runner's bottle, then tipped and squeezed", 2, ()),
    ("high_jump_bar", _high_bar, 3, {11: 110}, "the high jump: small under a low bar, taller, over it", 3, ("people",)),
    ("neck_medal", _neck_medal, 2, {8: 170}, "a medal on its ribbon, then swinging away", 3, ()),
    ("fourth_place", _fourth, 2, {11: 100}, "a full podium and somebody beside it, then slumped", 2, ("people", "story")),
    ("line_judge", _judge, 2, {11: 120}, "a line judge, then the flag goes up", 3, ("people",)),
    ("watched_walker", _watched, 2, {11: 110}, "somebody walking with every eye on them", 3, ("people", "story")),
    ("served_up", _served, 2, {11: 110}, "a knife and fork closing in on a runner", 3, ("playful",)),
    ("match_board", _tally_board, 2, {11: 150}, "a scoreboard: 1-0, then 2-1", 2, ()),
    ("silly_mascot", _mascot, 2, {11: 140}, "a mascot on its hands, then to attention", 3, ("playful",)),
    ("spot_stage", _spot_stage, 2, {11: 100}, "somebody on a stage in a cone of light, then coins", 3, ("people",)),
    ("sorry_face", _sorry, 2, {8: 160}, "a sorry face, then a tear", 2, ("face",)),
    ("ice_bath", _ice_bath, 2, {11: 130}, "somebody in an ice bath, the cubes bobbing", 2, ("playful",)),
    ("desk_faders", _faders, 2, {11: 110}, "five faders on a mixing desk, then another mix", 3, ("music",)),
    ("flower_stone", _flower_stone, 2, {8: 160}, "a headstone, then a flower laid by it", 2, ()),
    ("half_ticket", _half_ticket, 2, {8: 170}, "a ticket, then torn in half", 2, ()),
    ("boss_chair", _boss_chair, 2, {8: 160}, "a big chair from behind, then somebody in it", 2, ()),
    ("loose_plug", _loose_plug, 2, {11: 130}, "a plug just out of its socket, then sparks", 3, ()),
    ("blown_up", _blown_up, 3, {11: 110}, "something inflated: small, huge, gone", 3, ("playful",)),
    ("sprig_dove", _dove, 2, {11: 130}, "a dove with a sprig, wings up, wings down", 2, ("animal",)),
    ("napping_hare", _hare, 2, {11: 80}, "a hare asleep on the track", 1, ("animal", "playful")),
    ("passing_tortoise", _tortoise, 2, {11: 90}, "a tortoise walking past", 1, ("animal", "playful")),
    ("running_legs", _legs, 4, {11: 110}, "only the legs, four strides", 4, ()),
    ("platform_train", _platform, 2, {11: 90}, "a train far down the line, then here", 3, ("travel",)),
    ("calling_card", _calling_card, 2, {8: 160}, "a very neat visiting card, then tilted", 2, ()),
    ("boxed_ring", _taken_ring, 2, {8: 160}, "a ring box shut, then open", 2, ()),
    ("stand_flare", _flare, 2, {11: 160}, "a smoke flare in the stand, then billowing", 3, ()),
    ("dark_swan", _dark_swan, 2, {11: 120}, "a swan gliding, then its wings going up", 3, ("animal",)),
    ("shot_put", _shot, 2, {11: 110}, "the shot at the neck, then on its way", 4, ("people",)),
    ("dune_camel", _dune_camel, 2, {11: 110}, "a camel on a dune, walking", 2, ("animal",)),
    ("misted_gem", _misted_gem, 2, {8: 160}, "a cut stone with cloud drifting across it", 3, ()),
    ("four_stones", _four_rings, 2, {8: 160}, "four finger rings set apart, glinting in turn", 3, ()),
    ("hot_grill", _hot_grill, 2, {11: 140}, "a barbecue smoking, then flames through the bars", 3, ("playful",)),
    ("coin_bite", _coin_bite, 2, {11: 110}, "a coin on its way to a mouth, then bitten", 3, ("playful",)),
    ("set_jaw", _set_jaw, 2, {8: 150}, "a face that won't smile, then nearly", 2, ("face",)),
    ("team_huddle", _huddle, 2, {6: 160}, "a team huddle from above, turning", 3, ("people",)),
    ("baton_handover", _handover, 2, {11: 120}, "the relay: the baton held out, then taken", 4, ("people",)),
    ("sliced_pie", _pie_dish, 3, {6: 150}, "a pie from above: whole, cut, a slice out", 2, ("playful",)),
    ("photo_line", _photo_line, 2, {11: 100}, "a photo finish: level, then a chest in front", 4, ("people",)),
    ("last_lap_bell", _last_bell, 2, {11: 140}, "the bell for the last lap, swinging", 4, ()),
    ("laurel_ring", _laurels, 2, {6: 150}, "a laurel wreath, its leaves rippling", 3, ()),
    ("podium_leap", _crowned, 2, {11: 110}, "arms up on the top step, then a leap off it", 5, ("people",)),
)
MINE = {name: icons.Icon(draw, steps, motion_, note) for name, draw, steps, motion_, note, _, _ in _ICONS}
icons.add(MINE, {name: (energy, {"sport", *tags}) for name, *_, energy, tags in _ICONS})


# --- the type: Futural leaning into the bend, over speed lines -------------------------------------------------------------------------

LEAN = 0.24


def speed_type(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word leaning forward, its letters taking the colours in turn, thinned so that every letter keeps its shape."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    reach = max(abs(p[0]) for g in glyphs for s in g for p in s) or 1
    squeeze = min(width / reach, 1.25)
    out, i = [], 0
    for glyph in glyphs:
        if glyph:
            strokes = [[[q[0] * squeeze + LEAN * q[1] + x, q[1] + y] for q in s] for s in glyph]
            out += art.to_points(strokes, art.COLORS[colors[i % len(colors)]], steps=2, budget=10 ** 6)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def speed_lines(y: float, color: str, k: int = 0, reach: float = 300) -> list[list[int]]:
    """Two lane lines under (or over) a word, the lower one running further."""
    s = 1 if y > 0 else -1
    return _lines([[[-reach, y], [reach * (0.62, 0.9)[k % 2], y]], [[-reach * (0.7, 0.5)[k % 2], y + s * 30], [reach, y + s * 30]]], color)


def lap_board(k: int) -> tuple[list[list[int]], dict, str]:
    """How many laps are left, 7 down to 1, each on another board: (points, motion, how). The start moves on; the board counts down."""
    left = 7 - k
    figure = lambda colors, h, w, x=0, y=0: speed_type(str(left), colors, h, w, 60, x, y)
    if k == 0:          # inside the track itself
        return figure(("red",), 190, 60) + _lines([[[x * 3.2, y * 3.2] for x, y in _oval(100, 62)]], "white"), {11: 120}, "in a one-lane track"
    if k == 1:          # a flip board on two rings
        rings = [_arc(x, 226, 26, 40, -60, 240, 5) for x in (-90, 90)]
        return figure(("white",), 260, 90, 0, -40) + _lines([_rect(200, 226, 0, -40), *rings], "green"), {11: 125}, "on a flip board"
    if k == 2:          # a number bib with its four pins
        pins = [[[x, y], [x + 26, y + 10]] for x in (-230, 200) for y in (150, -170)]
        return figure(("yellow",), 230, 80, 0, -10) + _lines([_rect(270, 200, 0, -10), [[-150, 140], [150, 140]]], "white") + _lines(pins, "yellow"), {11: 130}, "on a number bib"
    if k == 3:          # painted on the lane, running away from you
        lanes = [[[x * 0.25, 230], [x, -320]] for x in (-320, -150, 150, 320)]
        return [[round(p[0] * (0.86 - p[1] / 900)), p[1], p[2], p[3]] for p in figure(("white",), 250, 64, 0, -60)] + _lines(lanes, "cyan") + _lines([[[-70, 230], [70, 230]]], "white"), {11: 120}, "painted on the lane"
    if k == 4:          # two lanes round it
        rings = [[[x * z, y * z] for x, y in _oval(100, 66)] for z in (3.25, 2.5)]
        return figure(("white",), 170, 60) + _lines(rings, "green"), {11: 135}, "in a two-lane track"
    if k == 5:          # in a laurel
        return figure(("yellow",), 220, 80, 0, 10) + icons.icon("laurel_ring", 0, ("red", "yellow"), 320), {11: 120}, "in a laurel"
    rings = [_lines([[[x * z, y * z] for x, y in _oval(100, 66)]], c) for z, c in ((3.3, "red"), (2.86, "yellow"), (2.42, "green"), (1.98, "cyan"))]
    return figure(("white",), 150, 50) + [p for r in rings for p in r], {11: 130}, "in a four-lane track, a colour a lane"


# --- this song's own lists: what there is round a track, as beams (each the steps of one pattern, for Grid.fit) --------------------------

STAGGER, SQUARES, FULL_DASH, HALF_BAR, STEPS_UP = 15, 46, 13, 48, 50                   # lines group
ONE, TWO, THREE, SIX_LAMPS, HAMMER, BEND, DOUBLE_BEND, TEETH, EIGHT, WAVY = 49, 3, 5, 7, 1, 17, 18, 33, 35, 37      # arcs group


def stagger(a, b, k=0):
    """The staggered start: the lines step across the lanes, and across again the other way."""
    return [m.spec(STAGGER, color=(a, b)[i % 2], rotate=(64, 0, 56, 8)[i % 4], hmove=(225, 205)[k % 2], vmove=(0, 210)[i // 2 % 2]) for i in range(8)]


def hurdles(a, b, k=0):
    """Hurdles: a rank of them coming at you, getting bigger, then the jump."""
    return [m.spec(m.BARS if i % 4 < 3 else m.SIDES, color=b if i % 4 == 3 else a, size=(150, 80, 0, 0)[i % 4], rotate=(64, 64, 64, 48)[i % 4], vmove=(215, 190)[k % 2], zoom=(0, 0, 0, 210)[i % 4])
            for i in range(8)]


def floodlights(a, b, k=0):
    """Floodlight towers: fans thrown from side to side, one bank and then the other."""
    pics = (m.FAN5, m.BLADES, m.WEDGES)
    return [m.spec(pics[(i // 2 + k) % 3], color=(a, b)[i // 3 % 2], rotate=(64, 50, 36, 22, 36, 50)[i % 6], hmove=(230, 210)[i % 2], zoom=(0, 190)[i % 2]) for i in range(6)]


def clock_hand(a, b, k=0):
    """The race clock: a hand jumping round, its ring flashing between."""
    return [m.spec(m.LINE, color=a, rotate=(64 - 6 * i) % 65, vmove=(0, 180)[k % 2]) if i % 2 == 0 else m.spec((EIGHT, m.DASH_RING)[i // 2 % 2], "arcs", color=b, rotate=232, zoom=190) for i in range(12)]


def stand_wave(a, b, k=0):
    """A wave going round the stand."""
    return [m.spec(*((m.SINE, "arcs"), (WAVY, "arcs"), (m.ARCHES, "arcs"), (WAVY, "arcs"))[(i + k) % 4], color=(a, b)[i % 2], vmove=(230, 200)[i % 2], wave=(180, 0)[i % 2], rotate=(64, 215, 0, 235)[i % 4]) for i in range(6)]


def hammer(a, b, k=0):
    """The hammer: a ball going round on its wire, and round, and let go."""
    return [m.spec(HAMMER, "arcs", color=a, rotate=240), m.spec(3, color=b, rotate=244), m.spec(2, "arcs", color=a, rotate=248), m.spec(m.DIAG, color=b, rotate=236, hmove=(0, 210)[k % 2]),
            m.spec(m.SWIRL, "arcs", color=a, rotate=250), m.spec(HAMMER, "arcs", color=b, hmove=240, vmove=225)]


def twirl(a, b, k=0):
    """A baton, thrown up and spinning."""
    return [m.spec(HALF_BAR if i % 3 else 4, *(() if i % 3 else ("arcs",)), color=(a, b)[i % 2], rotate=(64 - 11 * i) % 65, vmove=(235, 215)[k % 2], hmove=(0, 195)[i % 2]) for i in range(9)]


def spike_plate(a, b, k=0):
    """Spikes: saw teeth and sharp stars, biting on the eighths."""
    pics = ((TEETH, "arcs"), (m.STAR12, "lines"), (m.SUN, "arcs"), (m.STAR7, "lines"))
    return [m.spec(*pics[(i + k) % 4], color=(a, b)[i % 2], rotate=(240, 222)[i % 2], size=(0, 60)[i // 2 % 2], zoom=(0, 205)[i % 2]) for i in range(8)]


def rostrum(a, b, k=0):
    """The podium: steps up, steps down, over and over."""
    return [m.spec((STEPS_UP, m.ZIGZAG, m.STAIRS, m.VEE)[(i + k) % 4], color=(a, b)[i % 2], rotate=(64, 64, 0, 32)[i % 4], hmove=(220, 240)[i % 2], vmove=(0, 200)[i // 2 % 2]) for i in range(8)]


def chequers(a, b, k=0):
    """The chequered flag: squares swapping with the gaps between them."""
    return [m.spec((SQUARES, m.BOX, SQUARES, 44)[i % 4], color=(a, b)[i // 2 % 2], size=(0, 70, 90, 20)[i % 4], rotate=(64, 32, 48, 16)[(i + k) % 4], hmove=(210, 0)[i % 2], vmove=(0, 210)[i % 2]) for i in range(8)]


def sprint(a, b, k=0):
    """Lane markings under your feet, faster and faster."""
    return [m.spec((9, 10, 12, FULL_DASH)[i % 4], color=(a, b)[i % 2], rotate=(32, 32, 64, 0)[(i // 2 + k) % 4], vmove=(240, 225)[i % 2], hmove=(0, 230)[i // 2 % 2]) for i in range(8)]


FIGURES = {"match_board"}                    # pictures with figures on them: these only bend
LISTS = {f.__name__: f for f in (stagger, hurdles, floodlights, clock_hand, stand_wave, hammer, twirl, spike_plate, rostrum, chequers, sprint)}


def _air(name: str, colors: tuple) -> tuple[list[list[int]], dict]:
    """A handful of long straight beams with nothing on the wall but their ends: cheap to send, and made for haze."""
    a, b = colors[0], colors[-1]
    if name == "west tower":        # one bank of floodlights comes on
        return m.segs([((-320, 320), (x, -320)) for x in (-260, -60, 160)], a), {8: 150}
    if name == "east tower":
        return m.segs([((320, 320), (x, -320)) for x in (260, 60, -160)], a), {7: 150}
    if name == "both towers":
        return m.segs([((s * 320, 320), (s * x, -320)) for s in (-1, 1) for x in (260, 0, -240)], a) + m.segs([((-320, 320), (320, 320))], b), {8: 175}
    if name == "home straight":     # the lanes, running away from you
        return m.segs([((x * 0.12, 40), (x, -330)) for x in (-330, -165, 0, 165, 330)], a) + m.segs([((-330, 40), (330, 40))], b), {8: 180}
    if name == "crossing":          # two sheets through each other
        return m.segs([((-330, -90), (330, 90)), ((-330, 90), (330, -90))], a) + m.segs([((0, -330), (0, 330))], b), {6: 205}
    if name == "tunnel":            # the way out under the stand
        return m.segs([p for r in (325, 210, 100) for p in (((-r, -r), (-r, r * 0.5)), ((-r, r * 0.5), (0, r)), ((0, r), (r, r * 0.5)), ((r, r * 0.5), (r, -r)))], a), {8: 195}
    if name == "tape":              # the finishing tape, and what is held up either side
        return m.segs([((-330, y), (330, y)) for y in (-24, 24)], a) + m.segs([((x, -330), (x, 330)) for x in (-300, 300)], b), {7: 215}
    return m.segs([((330 * math.cos(math.radians(d)), 330 * math.sin(math.radians(d))), (-330 * math.cos(math.radians(d)), -330 * math.sin(math.radians(d)))) for d in (15, 75, 135)], a), {6: 190, 8: 170}     # "roof"


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, 0.75)
        self.lines, self.missed, self.laps, self.drive, self.swayed = table, [], 0, 0, 0

    def said(self, i: int | None) -> str | None:
        """What WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        picks, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        if any(not -len(words) <= n < len(words) for n in picks):
            return None
        text = " ".join(re.sub(r"[^A-Z0-9]", "", words[n].upper()) for n in picks)
        return text if hashlib.sha256(text.lower().encode()).hexdigest()[:12] == digest else None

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
        reach = max(max(abs(p[0]), abs(p[1])) for p in points)
        if reach > 336:
            points = art.shift(points, scale=335 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, line=line, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 300, motion_: dict | None = None,
             word: bool = False, frame: list | None = None, **how):
        """A picture on its line. `word`: what WORDS allows from that line stands under it when the page is there. `frame`: beams round it."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if self.drive and set(motion_) == {11}:      # a sway looks parked with drums under it: two in three turn like a coin instead
            self.swayed += 1
            turn = name not in FIGURES and self.swayed % 3
            motion_ = {8: 162 + self.drive, **({11: 120} if turn == 2 else {})} if turn else {11: 170}
        if said:
            top, room = icons.icon(name, k, colors, size * 0.56, 0, 130), self.room(bar(n, beat))
            if room - len(top) < 0.7 * m.cost(said, "Futural"):
                self.missed.append(f"{where(bar(n, beat))}: no room for the word of line {line} to stay legible")
            low = speed_type(said, (colors[-1],), 135, min(270, 52 * len(said)), max(12, room - len(top)), 0, -190)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 130}, line, f"icon:{name}", said)
        else:
            self.pic(n, beat, what, icons.icon(name, k, colors, size, **how) + (frame or []), motion_, line, f"icon:{name}")

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None):
        """One of LISTS, if it can be sent in time."""
        self.run(n, beat, name, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), LISTS[name](a, b, k), beats)

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, if it can be sent in time: the end of the pattern goes, not its rhythm."""
        at, last, full = bar(n, beat), self.last(bar(n, beat)), len(specs)
        while True:
            scenes = G.fit(specs, beats * len(specs) / full) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, what, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                self._add(cue, scenes=scenes, look=f"list:{name}")
                return
            if len(specs) <= 3:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
                return
            specs = specs[:-1]

    def builtin(self, n: float, bars: float):
        """One of the projector's own animations."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=bars * BAR):
            self._add(cue, look=BUILTINS[n])

    def haze(self, n: float, beat: float, name: str, colors: tuple, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        for cue in self.look(n, f"haze:{name}", beat, 4, colors=colors, **how):
            cue.look = f"haze:{name}"

    def air(self, n: float, beat: float, name: str, colors: tuple):
        """A few long beams of the stadium's own."""
        points, motion_ = _air(name, colors)
        self.pic(n, beat, f"Beams: {name}", points, motion_, look=f"air:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", text="2027" if name == "knot_roundel" else None, least=0.8)

    def lamps(self, n: int, k: int = 0):
        """THE MOTIF. One lamp, two, three on the three shouts, then dark on beat 4: one list, so the projector keeps the time itself."""
        R, W = m.RED, m.WHITE
        lit = (m.spec(ONE, "arcs", color=R, vmove=150), m.spec(TWO, "arcs", color=R, vmove=150), m.spec(THREE, "arcs", color=R, vmove=150))
        if k == 0:
            steps = [*lit, m.OFF]
        elif k == 1:            # each lamp comes on with a flash
            steps = [m.spec(m.RING, "arcs", color=W, size=150, zoom=200), lit[0], m.spec(m.LINE, color=W, rotate=210), lit[1], m.spec(m.SIDES, color=W, rotate=215), lit[2], m.OFF, m.OFF]
        else:                   # the whole gantry shakes
            steps = [m.spec(m.STAR8, color=W, size=120, rotate=230), lit[0], m.spec(m.STAR8, color=W, size=60, rotate=236), lit[1], m.spec(m.STAR8, color=W, rotate=242), m.spec(SIX_LAMPS, "arcs", color=R, vmove=170), m.OFF, m.OFF]
        self.beams_at(n, 0, steps, 4, "THE START LAMPS: one, two, three on the shouts, then dark", "lamps")

    def beams_at(self, n: float, beat: float, steps: list[tuple], beats: float, what: str, look: str):
        scenes = G.fit(steps, beats)
        return self._add(show.program(bar(n, beat), what, scenes), scenes=scenes, look=look)

    def credit(self, n: float, beat: float, i: int, colors: tuple, height: float, width: float):
        """The line-up is announced: a name in its lane, the long one on two rows so that its letters keep their shape."""
        name = NAMES[i]
        rows = [(name, 0)] if len(name) <= 12 and i < 2 else [(name[:6], 95), (name[6:], -85)]
        points = [p for text, y in rows for p in speed_type(text, colors, height, width, 72 // len(rows), 0, y)]
        self.pic(n, beat, f"Credit: {name}, in lane {i + 1}", points + speed_lines(-200, "blue", i, 310), {11: 130}, None, f"credit:{i}", name, least=0.93)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        scenes = G.riser(lit, beats, 0.3, 0.1)
        self._add(show.program(bar(n, beat), what, scenes), scenes=scenes, look="riser")

    def go(self, n: int, steps: list[tuple], beats: float, what: str):
        """The start itself, whole on the bar line, green first. The lamps' list has just gone dark; where there was no chant there is a real blackout."""
        cue = show.program(bar(n), what, G.fit(steps, beats))
        if n - 1 not in LAMPS:
            self.dark(bar(n) - max(0.95, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=G.fit(steps, beats), look="go")

    def board(self, n: float, beat: float):
        """The lap board, one lap fewer."""
        points, motion_, how = lap_board(self.laps)
        self.pic(n, beat, f"THE LAP BOARD: {7 - self.laps} to go, {how}", points, motion_, None, f"board:{self.laps}", str(7 - self.laps))
        self.laps += 1


W, R, V, Y, C, B = m.WHITE, m.RED, m.GREEN, m.GOLD, m.CYAN, m.BLUE          # Program colours; V is the green of the grass


def _floodlights(s: Score) -> None:
    """Bars -1 to 7, haze and nothing else: the lamps, and the stadium's lights come on a tower at a time."""
    s.dark(-1.0, "dark")
    s.lamps(-1)
    s.air(0, 0.75, "west tower", ("white",))
    s.air(0, 3, "east tower", ("white",))
    s.air(1, 2, "both towers", ("white", "red"))
    s.haze(2, 1, "beam_sweep", ("white", "red"))
    s.air(3, 0, "crossing", ("red", "white"))
    s.haze(3, 3, "corkscrew", ("white",))
    s.air(4, 2, "home straight", ("white", "red"))
    s.haze(5, 0.75, "rolling_swell", ("red", "white"))
    s.air(6, 0, "roof", ("white",))
    s.air(6, 1.5, "tape", ("red", "white"))
    s.lamps(7)


def _lap7(s: Score) -> None:
    """Bars 8-15: the meet, white and red. Every line is one of its events."""
    s.go(8, [m.spec(m.STAR12, color=V, rotate=236), m.spec(BEND, "arcs", color=W, rotate=240), m.spec(m.WEDGES, color=W, rotate=238), m.spec(STAGGER, color=R, hmove=230),
             m.spec(DOUBLE_BEND, "arcs", color=W, rotate=226)], 2.6, "DROP: green, and the first lap is away")
    s.icon(8, 2.9, "tea_trophy", 0, RACE, "A teapot, steaming; its handle is a clue", 9, 290)
    s.board(9, 1)
    s.icon(9, 3, "spiked_shoe", 2, RACE, "Two running shoes, both for the same foot", 10, 300, {11: 130})
    s.icon(10, 1, "javelin_throw", 0, RACE, "Somebody with a lance", 11, 310, {11: 120})
    s.beams(10, 3.4, "hurdles", W, R, 3)
    s.icon(11, 2.6, "water_weed", 0, ("green", "white"), "Weed at the bottom of the water jump", 12, 300, {11: 150})
    s.icon(12, 1, "triple_jump", 0, RACE, "The triple jump: the hop", 13, 310)
    s.icon(12, 3, "triple_jump", 1, RACE, "The skip", 13, 310, {11: 130})
    s.icon(13, 1, "squeezy_bottle", 0, RACE, "A water bottle, turning", 14, 280, {8: 185})
    s.icon(13, 3, "twin_tannoy", 1, ("red", "white"), "The tannoy", 14, 310, {11: 160})
    s.icon(14, 1, "high_jump_bar", 0, RACE, "The high jump, and somebody too small for it", 15, 300, {11: 120})
    s.lamps(15, 1)


def _lap6(s: Score) -> None:
    """Bars 16-23: the full sub. Green. The same events, under way."""
    s.go(16, [m.spec(m.STAR12, color=V, rotate=240), m.spec(TEETH, "arcs", color=W, rotate=250), m.spec(m.FAN5, color=V, rotate=226, zoom=200), m.spec(DOUBLE_BEND, "arcs", color=W, rotate=240),
              m.spec(m.WEDGES, color=V, rotate=248), m.spec(STAGGER, color=W, hmove=240)], 2.8, "DROP: green again, with everything under it")
    s.board(16, 3)
    s.icon(17, 1, "spiked_shoe", 1, GRASS, "The shoe, up on its toe", 18, 300, {11: 140})
    s.beams(17, 3.7, "spike_plate", V, W, 2.4)
    s.icon(18, 2.5, "javelin_throw", 1, GRASS, "The lance is away", 19, 320, {11: 150})
    s.icon(19, 0.75, "javelin_throw", 2, ("white", "green"), "And lands in the grass", 19, 300, {8: 190})
    s.icon(19, 2.75, "water_jump", 1, ("green", "cyan"), "Over the barrier and into the water", 20, 310, {11: 160})
    s.icon(20, 1, "triple_jump", 2, GRASS, "The jump, and the sand flies", 21, 310, {11: 150})
    s.beams(20, 3.7, "rostrum", V, W, 2.4)
    s.icon(21, 2.6, "squeezy_bottle", 1, GRASS, "The bottle, squeezed", 22, 300, {8: 195})
    s.icon(22, 1, "high_jump_bar", 1, GRASS, "Taller now, and the bar is up", 23, 300, {11: 130})
    s.lamps(23, 1)


def _lap5(s: Score) -> None:
    """Bars 24-31: what might have been. Gold, for a medal somebody else has."""
    s.go(24, [m.spec(m.STAR12, color=V, rotate=240), m.spec(m.RING, "arcs", color=Y, zoom=210, vmove=220), m.spec(m.STAR5, color=Y, rotate=244), m.spec(m.SUN, "arcs", color=W, rotate=236),
              m.spec(m.WEDGES, color=Y, rotate=250), m.spec(m.STAR7, color=W, rotate=224)], 2.8, "DROP: green, and a medal in every light")
    s.icon(24, 3, "neck_medal", 0, ("white", "yellow"), "A medal", 25, 300, {8: 185})
    s.board(25, 1)
    s.icon(25, 3, "line_judge", 1, ("white", "red"), "The judge's flag goes up", 26, 310, {11: 140})
    s.icon(26, 1, "watched_walker", 0, MEDAL, "A long walk back, and everybody looking", 27, 310, {11: 120})
    s.beams(26, 3.7, "clock_hand", Y, W, 3)
    s.icon(27, 2.5, "served_up", 1, ("white", "yellow"), "On a plate", 28, 300, {8: 175})
    s.beams(28, 1.2, "chequers", W, Y, 2.2, 0)
    s.icon(28, 3.4, "match_board", 0, MEDAL, "The score", 29, 290, {11: 150})
    s.icon(29, 1.4, "silly_mascot", 0, ("white", "yellow"), "The mascot on its hands", 30, 310, {11: 160})
    s.icon(29, 3.25, "silly_mascot", 1, ("yellow", "white"), "To attention", 30, 300, {8: 175})
    s.icon(30, 1.25, "spot_stage", 1, MEDAL, "A stage, a light, and coins coming down", 31, 310, {11: 150})
    s.lamps(31, 1)


def _lap4(s: Score) -> None:
    """Bars 32-39: the copycat. Cyan: every stride has a double."""
    s.go(32, [m.spec(m.STAR12, color=V, rotate=240), m.spec(m.PINWHEEL, color=C, rotate=246), m.spec(m.PINWHEEL, color=W, rotate=180), m.spec(TWO, "arcs", color=C, rotate=236, zoom=200),
              m.spec(m.IRIS, "arcs", color=W, rotate=248), m.spec(m.STAR8, color=C, rotate=240, zoom=205)], 2.8, "DROP: green, and everything comes in twos")
    s.icon(32, 3, "sorry_face", 1, COPY, "A sorry face", 33, 290, {8: 180})
    s.icon(33, 1, "copycat_runner", 0, ("white", "cyan"), "A runner, and somebody doing just the same", 34, 320, {11: 140})
    s.icon(33, 3, "copycat_runner", 1, ("cyan", "white"), "Closer", 34, 320, {8: 175})
    s.board(34, 1)
    s.icon(34, 3, "ice_bath", 1, ("white", "cyan"), "An ice bath", 35, 300, {11: 150})
    if 32 in HAZE_DROPS:
        s.haze(35, 0.8, "fan_swing", ("cyan", "white"))
    s.icon(35, 2.75, "desk_faders", 1, COPY, "Somebody else's hands on the desk", 36, 290, {11: 160})
    s.icon(36, 0.9, "flower_stone", 1, ("white", "cyan"), "A stone, and a flower for it", 37, 290, {8: 170})
    s.beams(36, 3.35, "twirl", C, W, 2)
    s.icon(37, 1.2, "half_ticket", 0, COPY, "A ticket", 38, 290, {8: 190})
    s.icon(37, 3.2, "half_ticket", 1, ("white", "cyan"), "Half of it", 38, 310, {11: 150})
    s.icon(38, 1.3, "boss_chair", 1, COPY, "The big chair, swinging round", 39, 300, {8: 185})
    s.beams(39, 0, "clock_hand", C, W, 2.6, 1)
    s.logo(39, 3.1, "knot_target", ("white", "cyan"), {7: 170, 8: 170})


def _infield(s: Score) -> None:
    """Bars 40-47: the drums thin; the sub only speaks on beat 4. Half-light, a line at a time, and the title as it is sung."""
    s.icon(40, 1, "loose_plug", 0, NIGHT, "A plug, just out of its socket", 41, 300, {11: 110})
    s.icon(40, 3, "loose_plug", 1, ("white", "yellow"), "Sparks, on the sub", 41, 310, {11: 170})
    s.icon(41, 0.7, "blown_up", 1, ("white", "red"), "Something being inflated", 41, 310, {11: 120})
    s.icon(41, 2.5, "blown_up", 2, ("red", "white"), "Gone, on the stab", 41, 330, {6: 215})
    s.icon(42, 1.1, "sprig_dove", 0, ("white", "green"), "A dove with a sprig", 42, 290, {11: 140}, word=True)
    s.icon(42, 3.3, "stopwatch", 1, ("white", "red"), "A stopwatch that can't wait", 42, 280, {6: 200})
    s.icon(43, 1.2, "napping_hare", 1, NIGHT, "The hare, asleep", 43, 310, {11: 100})
    s.icon(43, 3.2, "passing_tortoise", 1, ("white", "green"), "The tortoise, going by", 43, 310, {11: 130})
    s.icon(44, 0.75, "running_legs", 0, NIGHT, "Legs, only legs", 44, 310, {11: 130})
    title = speed_type("VICTORY", ("white",), 150, 285, 46, 0, 88) + speed_type("LAP", ("white", "red", "white"), 150, 170, 20, 0, -100) + speed_lines(-215, "red")
    s.pic(44, 3.1, "THE TITLE, leaning into the bend, over two lanes", title, {11: 130}, 45, "title:1", WORD)
    s.icon(45, 2, "platform_train", 1, ("white", "yellow"), "A train, here, its lamps on", 45, 300, {11: 120}, word=True)
    s.icon(46, 0.7, "calling_card", 1, ("white", "red"), "A very neat visiting card", 46, 300, {8: 165})
    s.beams(46, 3.4, "floodlights", B, W, 2)
    s.icon(47, 1.3, "boxed_ring", 1, NIGHT, "A ring in its box: spoken for", 47, 300, {8: 170})


def _under_the_stand(s: Score) -> None:
    """Bars 48-55: a level hum. The tunnel under the stand: haze, with an event going by in every gap; then the lamps."""
    s.air(47, 3.4, "tunnel", ("blue", "white"))
    s.icon(48, 1.3, "tea_trophy", 1, NIGHT, "The teapot again, pouring", 48, 290, {8: 175})
    s.credit(49, 0, 0, ("cyan", "white"), 140, 290)
    s.icon(49, 2.2, "track_sprinter", 0, NIGHT, "The sprinter tries the blocks", 49, 310, {11: 110})
    s.air(49, 3.9, "home straight", ("blue", "white"))
    s.icon(50, 1.6, "javelin_throw", 0, NIGHT, "The lance, drawn back", 50, 310, {8: 165})
    s.credit(51, 0.2, 1, ("white", "cyan"), 190, 270)
    s.icon(51, 2.2, "water_weed", 1, ("cyan", "blue"), "Weed, leaning the other way", 51, 300, {11: 150})
    s.haze(52, 0, "portal", ("blue", "cyan"))
    s.credit(52, 3, 2, ("cyan", "white"), 150, 270)
    s.icon(53, 1, "twin_tannoy", 0, ("cyan", "white"), "The tannoy, through a wall", 53, 310, {11: 160})
    s.icon(53, 2.8, "high_jump_bar", 0, ("cyan", "white"), "A bar in the half-light, far too high", 54, 300, {8: 165})
    s.rise(54, 2, 1.95, lambda i: m.spec((m.SIDES, m.BOX, m.OCTAGON)[i % 3], color=(B, W, C)[i % 3], rotate=(210, 236)[i % 2], size=(140, 70, 0)[min(2, i)]), "RISER: the mouth of the tunnel, rushing up")
    s.lamps(55, 2)


def _lap3(s: Score) -> None:
    """Bars 56-63: out into the light. Green and white, the meet at speed."""
    s.go(56, [m.spec(m.STAR12, color=V, rotate=244), m.spec(m.FAN5, color=W, rotate=230, zoom=210), m.spec(TEETH, "arcs", color=V, rotate=252), m.spec(m.STAR8, color=W, rotate=240), m.spec(DOUBLE_BEND, "arcs", color=V, rotate=246),
              m.spec(m.PETALS, "arcs", color=W, rotate=250), m.spec(m.WEDGES, color=V, rotate=236)], 2.8, "DROP: GREEN, out of the tunnel and into the noise")
    s.icon(56, 3, "tea_trophy", 2, GRASS, "It was the winners' cup all along", 56, 300, {8: 190})
    s.board(57, 1)
    s.icon(57, 2.8, "track_sprinter", 1, ("white", "green"), "The sprinter drives out of the blocks", 57, 320, {11: 150})
    s.icon(58, 1.6, "javelin_throw", 1, GRASS, "A longer throw", 58, 320, {11: 150}, word=True)
    s.beams(59, 0.3, "hammer", V, W, 2.4)
    s.icon(59, 2.6, "water_jump", 1, ("white", "green"), "Straight through the water", 59, 310, {8: 180})
    s.builtin(60.25, 1.5)
    s.icon(61, 3, "twin_tannoy", 1, GRASS, "The tannoy, flat out", 61, 320, {8: 195})
    s.icon(62, 1, "high_jump_bar", 2, ("white", "green"), "Clean over the bar", 62, 310, {8: 200})
    s.beams(62, 3.4, "stagger", V, W, 2.4)
    s.logo(63, 2, "knot_halo", ("white", "green"), {8: 185})


def _field(s: Score) -> None:
    """Bars 64-71: the sub stutters, then runs. The field events and what is sold behind the stand."""
    s.beams(64, 0.8, "sprint", R, W, 2.2)
    s.icon(64, 3, "stand_flare", 1, ("white", "red"), "A flare in the stand", 64, 310, {11: 170})
    s.icon(65, 1, "dark_swan", 0, ("purple", "white"), "A swan, dark", 65, 310, {11: 120})
    s.icon(65, 3, "dark_swan", 1, ("purple", "white"), "Its wings go up", 65, 310, {11: 160})
    s.icon(66, 1, "shot_put", 0, RACE, "The shot, all sixteen pounds of it", 66, 310, {8: 170})
    s.icon(66, 3, "shot_put", 1, ("white", "red"), "On its way", 66, 320, {11: 160})
    s.icon(67, 1.2, "dune_camel", 0, ("yellow", "white"), "A camel on a dune", 67, 310, {11: 130})
    s.air(67, 3, "crossing", ("yellow", "white"))
    s.icon(68, 0.9, "stopwatch", 0, ("white", "red"), "A watch, frosted", 68, 290, {6: 190})
    s.icon(68, 3, "misted_gem", 1, ("white", "blue"), "A stone with cloud across it", 68, 300, {8: 180})
    s.icon(69, 1.4, "four_stones", 0, ("white", "yellow"), "Four rings, no two touching", 69, 300, {8: 190})
    s.icon(69, 3.6, "hot_grill", 1, ("white", "red"), "The barbecue behind the stand", 70, 300, {11: 160})
    s.icon(70, 1.6, "coin_bite", 1, ("white", "yellow"), "A coin, bitten, as winners do", 71, 310, {11: 150})
    s.icon(71, 0, "set_jaw", 0, RACE, "A face that won't smile", 72, 300, {8: 165})


def _lap2(s: Score) -> None:
    """Bars 72-79: the relay. Red and gold: nobody runs this one alone."""
    s.go(72, [m.spec(m.STAR12, color=V, rotate=244), m.spec(HALF_BAR, color=Y, rotate=250), m.spec(4, "arcs", color=R, rotate=244), m.spec(m.TREFOIL, color=Y, rotate=240), m.spec(HALF_BAR, color=R, rotate=236, vmove=230),
              m.spec(m.SWIRL, "arcs", color=Y, rotate=250)][:6], 2.6, "DROP: green, and the baton is up")
    s.icon(72, 3, "team_huddle", 0, ("yellow", "red"), "A huddle, and no way in", 73, 300, {6: 185})
    s.board(73, 1)
    s.icon(73, 2.75, "baton_handover", 1, ("white", "yellow"), "The baton changes hands", 74, 330, {11: 150})
    s.builtin(74.25, 1)
    s.icon(75, 1.3, "laugh", 0, ("yellow", "white"), "Laughing", 76, 280, {6: 190})
    s.icon(75, 3.2, "laugh", 1, ("yellow", "white"), "Laughing until it hurts", 76, 300, {8: 190})
    s.beams(76, 1.8, "stand_wave", Y, R, 3, 1)
    s.icon(77, 1, "half_ticket", 0, ("white", "yellow"), "The last ticket", 78, 310, {8: 180}, word=True)
    s.icon(77, 3, "sliced_pie", 0, ("yellow", "white"), "A pie", 79, 290, {8: 205})
    s.icon(78, 1, "sliced_pie", 1, ("yellow", "red"), "Cut", 79, 300, {6: 215})
    s.icon(78, 3.4, "sliced_pie", 2, ("yellow", "red"), "One slice out", 80, 310, {6: 225})
    s.logo(79, 2.6, "knot_roundel", ("white", "yellow"), {11: 130})


def _photo_finish(s: Score) -> None:
    """Bars 80-87: a level hum. The same regrets, now at the stewards' table; the bell; the lamps."""
    s.icon(80, 0.9, "photo_line", 1, ("red", "white"), "A photo finish: a chest in front", 81, 310, {8: 175})
    s.icon(80, 3.5, "fourth_place", 0, ("white", "red"), "The podium is full", 81, 310, {11: 130})
    s.icon(81, 1.5, "line_judge", 0, RACE, "The judge, the flag still down", 82, 300, {11: 120})
    s.icon(81, 3.3, "line_judge", 1, ("red", "white"), "And up", 82, 320, {8: 175})
    s.icon(82, 1.6, "watched_walker", 1, ("white", "red"), "The eyes follow", 83, 310, {11: 150})
    s.haze(82, 3.2, "scanning_wall", ("red",))
    s.icon(83, 1.1, "served_up", 0, RACE, "A place laid", 84, 300, {11: 130})
    s.icon(83, 3, "match_board", 1, ("white", "red"), "The score has changed", 85, 300, {11: 160})
    s.beams(84, 1.8, "chequers", R, W, 2.8, 1)
    s.icon(85, 0.7, "silly_mascot", 1, RACE, "The mascot, on its best behaviour", 86, 300, {11: 140}, word=True)
    s.icon(85, 2.4, "last_lap_bell", 0, ("yellow", "white"), "THE BELL", None, 320, {11: 160})
    s.icon(86, 0.1, "last_lap_bell", 1, ("yellow", "white"), "THE BELL, swinging back: the last lap", None, 330, {11: 170})
    s.rise(86, 2.5, 1.4, lambda i: m.spec((m.STAR8, m.SUN, m.STAR12)[i % 3], ("lines", "arcs", "lines")[i % 3], color=(Y, W)[i % 2], rotate=(230, 244)[i % 2]), "STROBE: the bell goes on ringing")
    s.lamps(87, 2)


def _victory_lap(s: Score) -> None:
    """Bars 88-95: the victory lap, the only rainbow; three names in their lanes, the title over the last chant, dark."""
    six = m.RAINBOW

    def coloured(steps: list[tuple], stride: int = 1) -> list[tuple]:
        return [x if x is m.OFF else (x[0], x[1], {**x[2], "color": six[i * stride % 7]}) for i, x in enumerate(steps)]

    first = m.spec(m.STAR12, color=V, rotate=246)
    s.go(88, [first, *coloured([m.spec(m.PETALS, "arcs", rotate=250), m.spec(TEETH, "arcs", rotate=244), m.spec(m.STAR12, rotate=238), m.spec(DOUBLE_BEND, "arcs", rotate=250), m.spec(m.WEDGES, rotate=244, zoom=210),
                                m.spec(m.BLOOM, "arcs", rotate=236), m.spec(m.STAR8, rotate=250)])], 2.8, "DROP: green, then every colour there is: THE VICTORY LAP")
    def lap(n: float, beat: float, name: str, k: int, line: int | None, what: str, size: float = 235, spin: dict | None = None) -> None:
        """An event of the meet once more, each stroke its own colour, in a ring of rays, and it turns."""
        s.pic(n, beat, f"{what}, every colour", icons.icon(name, k, SIX, size, each=True) + m.radial(9, SIX, 332, 262), spin or {8: 238}, line, f"icon:{name}")

    def shell(n: float, beat: float, name: str, stride: int, beats: float, k: int = 0) -> None:
        s.run(n, beat, name, f"{name.replace('_', ' ')}, a colour a beam".capitalize(), coloured(LISTS[name](0, 0, k), stride), beats)

    lap(88, 2.9, "tea_trophy", 2, 89, "The winners' cup")
    s.board(89, 1)
    lap(89, 2.95, "spiked_shoe", 1, 90, "The shoe, flying", 235, {6: 236})
    lap(90, 0.85, "javelin_throw", 1, 91, "The longest throw")
    shell(90, 3.2, "spike_plate", 3, 1.2)
    lap(91, 1.2, "water_jump", 1, 92, "Into the water")
    s.logo(91, 3.4, "knot_rainbow", SIX[:2], {8: 236})
    lap(92, 1.6, "triple_jump", 2, 93, "The jump of the night", 235)
    lap(92, 3.4, "track_sprinter", 4, None, "Through the tape")
    shell(93, 1.8, "spike_plate", 2, 1.4, 2)
    lap(94, 0.1, "podium_leap", 0, 95, "The top step, arms up", 250)
    title = speed_type("VICTORY", SIX, 165, 290, 60, 0, 92) + speed_type("LAP", SIX[3:], 165, 190, 24, 0, -92) + speed_lines(-222, "red") + speed_lines(222, "green", 1)
    s.pic(95, 0, "THE TITLE, every colour, over the last three shouts", title, {11: 150}, 96, "title:last", WORD)
    s.dark(bar(95, 2.85), "dark as the drums stop")


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score(slots(lyrics)[0])
    for section, drive in ((_floodlights, 0), (_lap7, 35), (_lap6, 35), (_lap5, 35), (_lap4, 35), (_infield, 0), (_under_the_stand, 0), (_lap3, 38), (_field, 28), (_lap2, 38), (_photo_finish, 5), (_victory_lap, 20)):
        s.drive = drive
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 190, cols: int = 9) -> str:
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
        print(slot_report(page, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
