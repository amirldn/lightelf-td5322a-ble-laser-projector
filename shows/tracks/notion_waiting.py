"""WAITING, NOTION with Willow Kayne: a goldfish in a waiting room that fills with bass.

    .venv/bin/python -m shows.tracks.notion_waiting             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.notion_waiting --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.notion_waiting --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.notion_waiting --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/notion-waiting.mp3, 240.483 s decoded, the row's own length)
  Tempo    137.00 BPM: combs over the kick, the clap and the hats agree, in the whole file and in each drop alone. (The kick fitter said
           91.33, which is two thirds of it: it was counting the dotted kick.)
  Bar one  0.450 s, so bar n starts at 0.450 + 1.7518 n. A first guess of 0.012 s put the claps on 1 and 3 and started every section a beat
           late. On this grid the kick falls on beat 1 and the claps on 2 and 4, the music stops dead on bars 39 and 95 and comes back
           on 40 and 96, and the last note ends on bar 135. Good to about 20 ms.
  Drums    Two parts, read by folding the bars over each other. In the choruses and verses a two-step: kicks on beats 0 and 2.5, claps on 1
           and 3, hats on the eighths. In the drops: kicks on 0, 1, 2, 2.75 and 3.5, and a sixteenth after each the bass and the
           organ swell back up. `bounce` plays that, kick and swell; `twostep` plays the other. No list here runs on even steps.
  Repeats  Bars 88-111 are bars 32-55 again, 112-135 are 56-79 (the best lag between them is 0 ms). The voice is the same take in all seven
           choruses. So the second half has to look different: it does the same things with the water higher.
  Voice    From the bars where three or two choruses agree, which strips the drums out. A chorus line takes a bar and leans on its beats 3
           and 4; the title is sung from about beat 3 of a chorus's last bar. The page's own timings run about half a second early.
           Not certain: words inside a verse line (half a beat), and the chopped voice in the drops.

  bars      what is heard                     what is seen
  0-7       chorus, keys, no drums            Take a ticket. The ring says 1%. Two mugs, the sun behind the blinds, a snail
  8-15      verse, two-step                   A guitar, a castle in the tank, a heart on a yo-yo, an eye test, two fish, a door ajar
  16-23     chorus, no drums, long bass       12%. Now serving 12. An alarm clock, the calendar turning over (built-in)
  24-31     chorus                            HAZE ONLY, cold: the top of the water, a sheet, a fan. On the last bar the walls
  32-38     the walls; the drop's kick        The room gets narrower and wetter. A blank signpost, a badge with no name. RISER
  39        everything stops                  The bowl, full to the brim and cracked; dark
  40-55     DROP 1                            It bursts. Chairs that cannot sit still, a speaker under water, an octopus (built-in), and each
                                              time the voice says it cannot remember: a goldfish with nothing in its thoughts
  56-63     chorus, two-step                  55%. The fish has headphones on. Mugs meet, chairs move closer
  64-71     verse                             A jukebox, a lens, a pinball heart, goggles, a mirror ball
  72-79     chorus, drums out                 70%. A whale goes past (built-in)
  80-87     chorus                            HAZE ONLY, warm this time: helix, cone, corridors. The walls again
  88-95     the walls, the stop               The same room, nearly under: a duck, the castle drowned. The ring sticks at 99%. Dark
  96-103    DROP 2                            The fish leaps, the bell rings, fish leaping (built-in). RISER
  104-111   its second half                   PEAK, THE ONLY RAINBOW: the title in every colour, everybody dancing
  112-127   chorus, verse, two-step           Still 99%. Everything from before, a step further on
  128-134   chorus, drums out; the title      The credits. Now serving 137, which is the ticket from bar 1. The bell, the door, the fish
            is never sung                     swims out of it; the ring closes at last; dark

THE MOTIF is the loading ring: 1, 12, 55, 70, 99, 99 and, on the last bar, closed.
THE LEAD is the goldfish. It waits, it forgets what for, it gets a good night out instead, and when its number comes up it goes.
THE TITLE is sung five times and printed six ways (`the_title`), the sixth for the peak.
COLOUR has a job: orange (yellow or red) is whoever is waiting, ultramarine is the water and the bass, white is the furniture. The blue
rises as the room fills. Three at most in a frame or a list, but for PEAK to CALM.
TYPE: Futural, upright, like a sign. A frame with letters only bends. No size pulse anywhere.
WORDS: the page is optional, read at runtime; WORDS lets a few plain words through by digest. Pictures and times are the same without it.
Lines about bed or drink get the calendar and an eye test.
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

TITLE = "WAITING"
ARTIST = "NOTION, Willow Kayne"
AUDIO = "music/notion-waiting.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "notion-waiting-lyrics.txt"
DURATION = 240.483

BPM = 137.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.450
END = 135                                     # the last note stops on this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.72                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "take a ticket"), (8, "verse 1"), (16, "chorus: 12%"), (24, "chorus: haze"), (32, "the walls"), (39, "the stop"), (40, "drop 1"),
            (56, "chorus: 55%"), (64, "verse 2"), (72, "chorus: 70%"), (80, "chorus: warm haze"), (88, "the walls again"), (95, "stuck at 99%"),
            (96, "drop 2"), (104, "drop 2: RAINBOW"), (112, "chorus: still 99%"), (120, "verse 3"), (128, "your number"))
DROPS = (40, 96, 104)
PEAK, CALM = 104, 112                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("notion-waiting")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
WORD = "WAITING"
MAKER, GUEST = "NOTION", "WILLOW KAYNE"
TICKET = "137"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

ROOM, HOT, DEEP = ("yellow", "blue", "white"), ("red", "blue", "yellow"), ("red", "blue", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

_CHORUS = ((0, 0.15), (2, 0.3), (3, 0.2), (4, 0.2), (5, 0.3), (6, 0.3), (7, 0.5))
_VERSE = ((0, 0.2), (1, 1.2), (2, 2.7), (4, 2.3), (5, 1.4), (6, 2.0))
_WALLS = ((-1, 2.1), (0, 3.2), (2, 3.0), (4, 3.4), (7, 0.8), (11, 2.2), (15, 1.6), (19, 2.2), (22, 2.4))
PASSES = ((0, _CHORUS), (8, _VERSE), (16, _CHORUS), (24, _CHORUS[:6]), (32, _WALLS), (56, _CHORUS), (64, _VERSE), (72, _CHORUS), (80, _CHORUS[:6]),
          (88, _WALLS), (112, _CHORUS), (120, _VERSE), (128, _CHORUS[:6]))
ONSETS = tuple((first + n, beat) for first, table in PASSES for n, beat in table)
SUNG = 2.1                                    # the beat of a chorus's last bar the title starts on


def line(first: int, i: int) -> int:
    """The number of line i of the pass that starts on bar `first`."""
    before = 0
    for start, table in PASSES:
        if start == first:
            return before + i
        before += len(table)
    raise ValueError(first)


# The only words that may leave the page: (the pass's table, line of it) -> (which word, the start of its sha-256). Anything else stays there.
_PICKED = {(_CHORUS, 1): (-1, "c23b31a0179b"), (_CHORUS, 2): (-1, "e9f2a0186210"), (_CHORUS, 3): (-1, "82d048d26ee2"), (_CHORUS, 5): (-1, "2295ff7a8bd8"), (_VERSE, 5): (6, "1d0fea39ec33")}
WORDS = {line(first, i): pick for first, table in PASSES for (of, i), pick in _PICKED.items() if table[0] == of[0] and i < len(table)}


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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 who is waiting, 1 the water, 2 the furniture ------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _hrt(x: float = 0, y: float = 0, s: float = 1.0) -> list:
    return [[x + s * px, y + s * py] for px, py in ((0, -86), (-84, 6), (-88, 48), (-52, 78), (0, 42), (52, 78), (88, 48), (84, 6), (0, -86))]


def _water(y: float, k: int = 0, w: float = 92, n: int = 8, h: float = 9) -> list:
    """The top of the water: small waves, half a wave along on odd steps."""
    return [[-w + 2 * w * i / n, y + (h if (i + k) % 2 else -h)] for i in range(n + 1)]


def _fish(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, flip: bool = False, mouth: bool = False, tail: float = 0) -> list:
    """The goldfish, 27 points, looking right: one outline from tail to tail, a fin, an eye."""
    lips = [[66, 10], [52, 2], [62, -10]] if mouth else [[64, 6], [64, -6]]
    body = [[-38, 4], [-10, 34], [22, 40], [50, 26], *lips, [46, -26], [14, -36], [-14, -26], [-38, -4], [-88, -36 + tail], [-70, 0], [-88, 36 + tail], [-38, 4]]
    parts = [(0, body), (0, [[2, 36], [-8, 62], [30, 40]]), (0, [[8, -6], [-14, -20], [10, -20]]), (2, _arc(36, 12, 6, 7, 0, 360, 4))]
    if flip:
        parts = [(r, [[-px, py] for px, py in st]) for r, st in parts]
    return _all(parts, scale=s, turn=turn, dx=x, dy=y)


def _chair(x: float = 0, y: float = 0, s: float = 1.0, turn: float = 0, role: int = 0) -> list:
    """One waiting-room chair from the side, seven points and a leg."""
    return _all([(role, [[-34, 92], [-28, 0], [34, 0], [40, -78]]), (role, [[-28, 0], [-40, -78]]), (role, [[-34, -38], [36, -38]])], scale=s, turn=turn, dx=x, dy=y)


def _bowl(level: float, k: int = 0) -> list:
    """The glass: a round bowl with a lip, and its water at -60..70."""
    half = 84 * math.sqrt(max(0.05, 1 - (level / 88) ** 2))
    return [(2, [[-44, 80], [-56, 92], [56, 92], [44, 80]]), (2, _arc(0, 0, 90, 88, 118, 422, 14)), (1, _water(level, k, half * 0.94, 6, 6))]


def _tank_mate(k: int = 0) -> list:
    """The goldfish: 0 waiting, 1 a bubble, 2 in headphones, 3 leaping clear of the water, drops flying."""
    k %= 4
    if k == 3:
        return _fish(4, 24, 0.94, 38, tail=10) + [(1, _water(-74, 0, 98, 8, 12)), (1, [[-52, -58], [-66, -20]]), (1, [[-24, -54], [-20, -24]]), *[(1, [[x, y], [x + 8, y + 10]]) for x, y in ((-86, 4), (52, -36), (76, -10))]]
    out = _fish(0, -4, 1.05, (0, 8, -6)[k], mouth=k > 0, tail=(0, 8, -8)[k])
    if k == 1:
        out += [(1, _arc(84, y, r, r, 0, 360, 7)) for y, r in ((36, 9), (66, 14))]
    if k == 2:
        out += [(1, _arc(6, 22, 30, 50, 0, 180, 7)), (1, _rect(9, 17, -4, 10)), (2, [[78, 40], [78, 82], [96, 74]]), (2, _arc(71, 40, 7, 6, 0, 360, 5))]
    return out + [(1, _water(-72, k, 84, 6, 8))]


def _tank(k: int = 0) -> list:
    """The bowl filling: 0 low, 1 high, 2 brim full, the glass cracked, 3 burst: the fish is out."""
    k %= 4
    if k < 3:
        out = _bowl((-34, 26, 62)[k], k) + _fish((-6, 8, 0)[k], (-58, -18, 4)[k], (0.42, 0.56, 0.66)[k], flip=k == 1, mouth=k == 2)
        return out + ([(0, [[60, -62], [40, -40], [52, -28], [34, -10]]), (0, [[-84, 26], [-62, 20], [-66, 4]]), (1, [[-70, 98], [-92, 60]]), (1, [[70, 98], [92, 60]])] if k == 2 else [])
    shards = [(2, [[a * 0.72, b * 0.72], [a, b], [a * 0.9 - b * 0.28, b * 0.9 + a * 0.28], [a * 0.72, b * 0.72]]) for a, b in ((92, 30), (40, 90), (-62, 76), (-96, 6), (-60, -76), (64, -74))]
    return _fish(0, 0, 0.72, 18, mouth=True) + shards + [(1, _ray(0, 0, d, 60, 98)) for d in (45, 95, 155, 200, 265, 340)]


def _forget(k: int = 0) -> list:
    """A goldfish's memory: 0 a thought with nothing in it, 1 the thought popping, the fish turned round."""
    k %= 2
    if k:
        return _fish(-14, -46, 0.86, flip=True, tail=8) + [(1, _ray(14, 58, d, 22, 46)) for d in range(0, 360, 45)] + [(2, _arc(-30, 2, 6, 6, 0, 360, 5))]
    cloud = [[p[0], p[1]] for i in range(6) for p in _arc(16 + 50 * math.cos(math.pi * i / 3), 54 + 26 * math.sin(math.pi * i / 3), 24, 20, 60 * i - 70, 60 * i + 70, 3)]
    return _fish(-14, -46, 0.86) + [(1, [*cloud, cloud[0]]), (2, _arc(28, 2, 6, 6, 0, 360, 5)), (2, [[0, 54], [6, 54]]), (2, [[16, 54], [22, 54]]), (2, [[32, 54], [38, 54]])]


def _seats(k: int = 0) -> list:
    """A row of waiting-room chairs: 0 all empty, 1 the fish's bowl on the middle one."""
    out = [s for x in (-66, 0, 66) for s in _chair(x, -20, 0.62, role=0 if x or not k % 2 else 2)]
    if k % 2:
        return out + [(1, _arc(2, 16, 26, 26, 120, 420, 9)), (0, [[-14, 22], [-4, 14], [10, 18], [16, 12], [10, 6], [-4, 10], [-14, 2], [-14, 22]])]
    return out + [(1, [[-98, -72], [98, -72]]), (2, _arc(0, 74, 20, 20, 90, 450, 9)), (2, [[0, 86], [0, 74], [9, 70]])]


def _jigging(k: int = 0) -> list:
    """A chair that cannot sit still: 0 up on two legs, 1 on the other two, 2 in the air, legs kicked out."""
    k %= 3
    if k == 2:
        c = [(0, [[-34, 96], [-28, 14], [34, 14], [70, -34], [58, -52]]), (0, [[-28, 14], [-66, -28], [-86, -14]]), (0, [[-36, 74], [-4, 74], [-2, 14]])]
        return c + [(1, [[-50, -86], [50, -86]]), (1, [[-30, -72], [-30, -56]]), (1, [[0, -70], [0, -50]]), (1, [[30, -72], [30, -56]]), (2, _ray(6, 60, 20, 40, 66)), (2, _ray(6, 60, 60, 40, 66))]
    t = (22, -22)[k]
    return _chair(0, 4, 0.98, t) + [(0, [[p[0], p[1]] for p in _all([(0, [[-34, 74], [-4, 74], [-2, 2]])], scale=0.98, turn=t, dy=4)[0][1]]), (1, [[-90, -92], [90, -92]]),
                                    *[(2, _arc(s * 58, -40, r, r, 60 if s > 0 else 180, 0 if s > 0 else 120, 3)) for s in (-1, 1) for r in (22, 36)]]


def _mugs(k: int = 0) -> list:
    """Two mugs side by side, their steam bending one way and then the other; on step 1 they touch."""
    k %= 2
    d, out = (50, 42)[k], []
    for s in (-1, 1):
        out += [(0 if s < 0 else 1, _all([(0, [[-32, 24], [-28, -50], [28, -50], [32, 24], [-32, 24]])], turn=-s * 12 * k, dx=s * d, dy=-22)[0][1]),
                (0 if s < 0 else 1, _arc(s * (d + 30), -34, 20, 20, 90 if s > 0 else 90, -90 if s > 0 else 270, 5)),
                *[(2, [[s * d + x, 16], [s * d + x + (9 if k else -9), 34], [s * d + x + (-9 if k else 9), 54], [s * d + x, 74]]) for x in (-12, 14)]]
    return out + ([(2, _ray(0, 12, a, 14, 30)) for a in (70, 110)] if k else [(2, [[-96, -84], [96, -84]])])


def _alarm(k: int = 0) -> list:
    """An old alarm clock: 0 five to, 1 ringing itself off the shelf."""
    k %= 2
    body = [(0, _arc(0, -8, 60, 60, 90, 450, 16)), *[(0, _arc(s * 42, 58, 24, 18, -30 if s > 0 else 30, 180 - 30 if s > 0 else 210, 5) + [[s * 42 + (21 if s > 0 else -21), 49]]) for s in (-1, 1)],
            (2, [[0, -8], [-4, 34]] if not k else [[0, -8], [0, 34]]), (2, [[0, -8], [26, 8]]), (0, [[-38, -56], [-54, -84]]), (0, [[38, -56], [54, -84]]), (1, [[-8, 70], [0, 58], [8, 70]])]
    return _all(body, turn=10) + [(1, _arc(0, -8, r, r, a, a + 34, 3)) for r in (84, 98) for a in (-17, 163)] if k else body + [(1, [[-90, -86], [90, -86]])]


def _window(k: int = 0) -> list:
    """The waiting-room window, blinds half up: 0 the sun on the sill, 1 a heart of a sun, high."""
    k %= 2
    out = [(1, _rect(88, 92)), (1, [[-88, 62], [88, 62]]), (1, [[88, 76], [-88, 76]])]
    if k:
        return out + [(0, _hrt(0, 0, 0.42))] + [(0, _ray(0, 0, d, 50, 70 if d % 90 else 78)) for d in range(0, 360, 45) if d != 90] + [(2, [[-88, -66], [-30, -58], [24, -68], [88, -60]])]
    return out + [(0, _arc(0, -56, 38, 38, 180, 0, 8))] + [(0, _ray(0, -56, d, 48, 74)) for d in (20, 55, 90, 125, 160)] + [(2, [[-88, -56], [88, -56]]), (1, [[-88, 48], [88, 48]])]


def _tank_dawn(k: int = 0) -> list:
    """The horizon seen from the water, the fish's head out: 0 half a sun, 1 all of it, its light on the waves."""
    k %= 2
    y = (-14, 34)[k]
    sun = [(0, _arc(28, y, 38, 38, 190 if not k else 90, -10 if not k else 450, 8 if not k else 12))] + [(0, _ray(28, y, d, 48, 66)) for d in ((30, 60, 90, 120, 150) if not k else range(0, 360, 45))]
    fish = [(0, [[-92, -26], [-88, 4], [-70, 18], [-50, 8], [-44, -8], [-52, -26]]), (2, _arc(-64, 2, 5, 6, 0, 360, 4))]
    return sun + fish + [(1, _water(-30, k, 100, 10, 7)), (1, [[-40, -56], [-14, -50], [12, -58], [40, -52], [66, -58]]), (1, [[-6, -78], [16, -72], [40, -80]])]


def _week(k: int = 0) -> list:
    """A wall calendar: 0 a heart on a day in the middle of the week, 1 its page tearing off."""
    k %= 2
    out = [(1, [[-82, 60], [-82, 82], [82, 82], [82, 60], [-82, 60]]), *[(2, [[x, 74], [x, 96]]) for x in (-44, 44)]]
    if k:
        return out + [(1, [[-82, 60], [-82, -20], [-40, -44]]), (1, [[82, 60], [70, -70], [18, -92], [-40, -44]]), (1, [[18, -92], [12, -52], [-40, -44]]), (0, _hrt(12, 14, 0.36)), (0, _ray(12, 14, 20, 44, 58)), (0, _ray(12, 14, 160, 44, 58))]
    return out + [(1, [[-82, 60], [-82, -88], [82, -88], [82, 60]]), *[(1, [[-82, y], [82, y]]) for y in (12, -38)], *[(1, [[x, 60], [x, -88]]) for x in (-28, 28)], (0, _hrt(0, -13, 0.29)),
                  (2, [[-68, 48], [-42, 24]]), (2, [[-42, 48], [-68, 24]]), (2, [[-12, 48], [12, 24]]), (2, [[12, 48], [-12, 24]])]


def _side_by_side(k: int = 0) -> list:
    """Two chairs facing: 0 apart, a tick thought up over them, 1 pulled close, a heart over them."""
    k %= 2
    d = (58, 40)[k]
    left = _chair(-d, -28, 0.7)
    pair = left + [(1, [[-px, py] for px, py in st]) for _, st in left]
    return pair + ([(2, _hrt(0, 62, 0.34)), *[(2, _ray(0, 62, a, 42, 56)) for a in (10, 170)]] if k else [(2, [[-24, 60], [-6, 42], [30, 88]]), (2, [[-96, -88], [96, -88]])])


def _snail(k: int = 0) -> list:
    """The snail on the glass: at the start of its trail, and later at the end of it, no hurry at all."""
    k %= 2
    x = (-26, 26)[k]
    shell = [[x + p[0], 6 + p[1]] for p in icons._coil(2.2, 5, 46, 18)]
    body = [[x - 74, -48], [x - 40, -40], [x + 40, -40], [x + 58, -8], [x + 74, -8], [x + 74, -28], [x + 58, -52], [x - 74, -48]]
    return [(0, shell), (2, body), (2, [[x + 64, -8], [x + 58, 24]]), (2, [[x + 72, -8], [x + 78, 22]]), (1, [[-100, -64], [100, -64]]),
            *([(1, [[a, -76], [a + 14, -76]]) for a in ((-94,), (-94, -68, -42, -16))[k]])]


def _guitar(k: int = 0) -> list:
    """An electric guitar, tipped one way and then the other, a chord coming off it."""
    k %= 2
    body = [[-18, -4], [-36, 18], [-44, 0], [-34, -28], [-52, -58], [-34, -88], [0, -76], [32, -90], [50, -60], [34, -28], [44, 6], [34, 16], [18, -4]]
    g = [(0, body), (2, [[-7, -4], [-7, 74], [-14, 96], [12, 100], [7, 74], [7, -4]]), (2, [[-16, -52], [16, -52]]), (2, [[-14, -30], [14, -30]]), (1, [[-2, -52], [-2, 78]]), (1, [[3, 78], [3, -52]])]
    t = (-38, 34)[k]
    return _all(g, scale=0.94, turn=t, dx=(-8, 8)[k]) + [(1, [[s * 62 * (1 if k == 0 else -1) + a, b], [s * 62 * (1 if k == 0 else -1) + a + 10, b + 14], [s * 62 * (1 if k == 0 else -1) + a + 2, b + 16], [s * 62 * (1 if k == 0 else -1) + a + 12, b + 32]]) for s, a, b in ((-1, -14, 20), (1, 8, -62), (-1, 14, 58))]


def _jukebox(k: int = 0) -> list:
    """A jukebox: its arch, its record, its buttons; the record a notch round and two notes out on step 1."""
    k %= 2
    out = [(0, [[-56, -92], [-56, 30], *_arc(0, 30, 56, 62, 180, 0, 8), [56, -92], [-56, -92]]), (1, [[-40, -14], [-40, 28], *_arc(0, 28, 40, 44, 180, 0, 6), [40, -14], [-40, -14]]), (2, _arc(0, 24, 25, 25, 0, 360, 9)), (2, _ray(0, 24, (30, 120)[k], -8, 8)),
           *[(1, [[x, -34], [x, -80]]) for x in (-30, -10, 10, 30)]]
    return out + ([(2, [[s * 78, 40], [s * 78, 74], [s * 94, 66]]) for s in (-1, 1)] if k else [])


def _hideout(k: int = 0) -> list:
    """The castle on the tank floor: 0 nobody to be seen, bubbles from a window, 1 a tail in one door, an eye in the other."""
    k %= 2
    wall = [[-70, -80], [-70, 34], [-58, 34], [-58, 22], [-44, 22], [-44, 34], [-30, 34], [-30, 0], [-14, 0], [-14, 58], [0, 86], [14, 58], [14, 0], [30, 0], [30, 34], [44, 34], [44, 22], [58, 22], [58, 34], [70, 34], [70, -80], [-70, -80]]
    door = lambda x: [[x - 16, -80], [x - 16, -46], [x, -30], [x + 16, -46], [x + 16, -80]]                      # noqa: E731
    out = [(1, wall), (2, door(0) if not k else door(-36)), (1, [[-100, -88], [100, -88]])]
    if k:
        return out + [(2, door(36)), (0, [[-52, -56], [-76, -50], [-98, -30], [-92, -56], [-98, -80], [-76, -62], [-52, -56]]), (0, _arc(38, -58, 9, 10, 0, 360, 7)), (0, [[38, -56], [41, -60]])]
    return out + [(2, _arc(0, 40, 5, 7, 0, 360, 5)), *[(2, _arc(x, y, r, r, 0, 360, 6)) for x, y, r in ((26, 62, 6), (38, 84, 9))], (0, [[-86, 60], [-80, 74], [-66, 72], [-64, 60], [-74, 52], [-74, 44]]), (0, [[-74, 34], [-73, 30]])]


def _lens(k: int = 0) -> list:
    """A magnifying glass over the tank: 0 only weed under it, 1 a very large eye."""
    k %= 2
    x = (14, -14)[k]
    out = [(2, _arc(x, 18, 58, 58, -45, 315, 16)), (2, [[x + 41, -23], [x + 82, -74], [x + 72, -84], [x + 34, -31]])]
    if k:
        return out + [(0, [[x - 44, 18], [x - 20, 40], [x + 20, 40], [x + 44, 18], [x + 20, -4], [x - 20, -4], [x - 44, 18]]), (1, _arc(x, 18, 16, 17, 0, 360, 9)), (0, _arc(x, 18, 5, 6, 0, 360, 5)), (0, _arc(x, 30, 46, 34, 140, 40, 5))]
    return out + [(1, [[x + a, -26], [x + a - 9, -4], [x + a + 9, 18], [x + a - 6, 40 + b]]) for a, b in ((-24, 0), (0, 14), (24, -4))] + [(1, _water(-90, 0, 60, 6, 5))]


def _yoyo(k: int = 0) -> list:
    """A heart for a yo-yo: 0 up at the top of its string, 1 all the way down and swinging."""
    k %= 2
    x, y = ((0, 16), (34, -52))[k]
    return [(1, _arc(0, 92, 9, 8, 90, 450, 7)), (1, [[0, 84], [x * 0.4, (y + 84) / 2], [x, y + 26]]), (0, _hrt(x, y - 4, 0.56)), (2, _hrt(x, y - 4, 0.24)),
            *[(2, _arc(x, y, r, r, a, a + 50, 4)) for r, a in ((60, 200), (60, 290), (72, 210), (72, 280))]]


def _bumper(k: int = 0) -> list:
    """A heart in a pinball table: 0 coming down on the flippers, 1 knocked up between the bumpers."""
    k %= 2
    out = [(1, [[-78, -60], [-78, 60], *_arc(0, 60, 78, 36, 180, 0, 6), [78, -60]]), *[(2, _arc(x, y, 16, 16, 0, 360, 7)) for x, y in ((-42, 18), (30, 44))], (2, [[56, -60], [56, 40]])]
    a = (-22, 26)[k]
    out += [(2, _ray(-10 + s * 58, -56, a if s < 0 else 180 - a, 0, 46)) for s in (-1, 1)]
    return out + ([(0, _hrt(-16, 58, 0.28)), *[(0, _ray(30, 44, d, 22, 34)) for d in (150, 200, 330)], (0, [[-10, -50], [-14, 8]]), (0, [[2, -44], [0, 0]])] if k else [(0, _hrt(-10, -26, 0.3)), (0, [[-16, 8], [-24, 56]]), (0, [[0, 8], [-6, 66]])])


def _blur(k: int = 0) -> list:
    """The eye test on the wall: 0 in straight rows, 1 the rows gone to waves."""
    k %= 2
    bend = (lambda x, y: [x + 12 * math.sin(y / 20), y + 12 * math.sin(x / 17)]) if k else (lambda x, y: [x, y])
    out = [(1, [bend(*p) for p in ([-70, -92], [-70, 0], [-70, 92], [0, 92], [70, 92], [70, 0], [70, -92], [0, -92], [-70, -92])])]
    for i, (y, h, xs) in enumerate(((58, 22, (0,)), (4, 15, (-26, 26)), (-44, 10, (-40, 0, 40)))):
        for j, x in enumerate(xs):
            e = [[h, h], [-h, h], [-h, -h], [h, -h]]
            c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[(i + 2 * j + k) % 4]
            turned = lambda st: [bend(x + a * c - b * s, y + a * s + b * c) for a, b in st]              # noqa: E731, B023
            out += [(0 if i % 2 == 0 else 2, turned(e)), (0 if i % 2 == 0 else 2, turned([[-h, 0], [h * 0.8, 0]]))]
    return out


def _goggles(k: int = 0) -> list:
    """The fish in goggles, coils in them: 0 and 1 turning."""
    k %= 2
    out = [(0, [[-92, -30], [-72, 30], [-20, 66], [40, 60], [84, 20], [98, -4], [84, -30], [36, -66], [-28, -64], [-92, -30]]), (0, [[52, -36], [72, -28], [88, -34]]), (0, [[-34, 60], [-10, 92], [18, 64]])]
    for x in (-30, 40):
        out += [(1, _arc(x, 8, 33, 33, 0, 360, 10)), (2, [[x + (-p[0] if k else p[0]), 8 + p[1]] for p in icons._coil(1.7, 3, 25, 9)])]
    return out + [(1, [[3, 8], [7, 8]]), (1, [[-63, 10], [-84, 6]])]


def _noses(k: int = 0) -> list:
    """Two fish: 0 swimming up to each other, 1 nose to nose, a heart over them."""
    k %= 2
    d = (54, 44)[k]
    other = [(1 if r == 0 else r, st) for r, st in _fish(d, -14, 0.58, flip=True, mouth=not k)]
    return _fish(-d, -14, 0.58, mouth=not k, tail=6 * k) + other + ([(2, _hrt(0, 58, 0.3))] if k else [(2, _arc(0, 34, 6, 6, 0, 360, 6)), (2, _arc(8, 58, 9, 9, 0, 360, 7))])


def _way_in(k: int = 0) -> list:
    """The door across the corridor: 0 ajar, light and a tune coming out, 1 wide open and nobody standing in it."""
    k %= 2
    if k:
        return [(1, [[-44, -84], [-44, 84], [44, 84], [44, -84]]), (1, [[-44, 84], [-92, 66], [-92, -98], [-44, -84]]), (1, _arc(-82, -14, 4, 5, 0, 360, 5)),
                (0, [[-44, -84], [-24, -102], [96, -102], [44, -84]]), (2, [[-30, -70], [-30, 70], [30, 70], [30, -70]]), *[(0, _ray(0, 0, d, 58, 98)) for d in (-26, 0, 26)]]
    return [(1, [[-60, -84], [-60, 84], [40, 84], [40, -84]]), (1, [[-60, 84], [6, 64], [6, -98], [-60, -84]]), (1, _arc(-4, -14, 4, 5, 0, 360, 5)), *[(0, [[10, y], [36, y]]) for y in (56, 28, 0, -28, -56)],
            (0, [[10, -96], [62, -88]]), (2, [[62, 10], [62, 50], [86, 42], [86, 2]]), (2, _arc(55, 10, 7, 6, 0, 360, 5)), (2, _arc(79, 2, 7, 6, 0, 360, 5))]


def _glitter(k: int = 0) -> list:
    """The bowl hung up for a mirror ball: its tiles a notch round, the light thrown the other way."""
    k %= 2
    out = [(2, [[0, 100], [0, 62]]), (0, _arc(0, 8, 54, 54, 90, 450, 12)), *[(0, _arc(0, 8 + y, w, 7, 180, 360, 5)) for y, w in ((26, 47), (0, 54), (-26, 47))],
           *[(0, _arc(0, 8, 54 * w, 54, 90, -90, 6)) for w in ((-0.55, 0.1, 0.7) if k else (-0.75, -0.1, 0.55))]]
    return out + [(1, _ray(0, 8, d + 18 * k, 66, 100)) for d in (-62, -26, 10, 46, 134, 170, 206, 242)]


def _room_closing(k: int = 0) -> list:
    """The waiting room, seen down its length: its walls a step nearer each time, the water a step higher."""
    k %= 4
    w, y = (98, 76, 56, 38)[k], (-70, -46, -10, 22)[k]
    out = [(2, _rect(w, 88)), (2, _rect(w * 0.42, 36)), *[(2, [[sx * w, sy * 88], [sx * w * 0.42, sy * 36]]) for sx in (-1, 1) for sy in (-1, 1)], (1, _water(y, k, w * 0.96, 6, 6))]
    out += [(1, [[s * 100, 20], [s * (w + 6), 20]]) for s in (-1, 1)] if k else []
    return out + [(r, st) for r, st in _fish(0, y - 16 if k else -58, 0.3 + 0.02 * k, mouth=True)]


def _signpost(k: int = 0) -> list:
    """A signpost with nothing written on it: 0 three ways to go, 1 the boards spun round, up to its neck in water."""
    k %= 2
    out = [(2, [[-4, -94], [-4, 92], [4, 92], [4, -94]])]
    for i, y in enumerate((64, 26, -12)):
        s, r = (1, -1)[(i + k) % 2], (0, 0, 0)[i]
        out.append((r, [[s * a, y + b + (0 if not k else s * a * (0.16, -0.12, 0.2)[i])] for a, b in ((-34, 14), (56, 14), (82, 0), (56, -14), (-34, -14), (-34, 14))]))
    return out + ([(1, _water(-44, 1, 98, 8, 9)), (1, _water(-72, 0, 80, 6, 7))] if k else [(1, [[-60, -94], [60, -94]]), (2, _arc(74, -50, 11, 13, 160, -80, 5) + [[70, -76]]), (2, [[70, -86], [71, -90]])])


def _name_tag(k: int = 0) -> list:
    """A sticky name badge: 0 only a scribble where the name goes, 1 the ink running off it in the water."""
    k %= 2
    out = [(0, [[-92, -50], [-92, 44], [-80, 56], [80, 56], [92, 44], [92, -50], [80, -62], [-80, -62], [-92, -50]]), (0, [[-92, 22], [92, 22]]), (2, [[-40, 40], [-14, 40]]), (2, [[0, 40], [40, 40]])]
    ink = [[-66 + 12 * i, -18 + (16, -12, 10, -16)[i % 4]] for i in range(12)]
    if k:
        out = _all(out, turn=-10) + [(2, [[p[0], p[1] - 4 * abs(i - 5)] for i, p in enumerate(ink)]), *[(2, [[x, -34], [x + 4, -80]]) for x in (-30, 6, 38)], (1, _water(-84, 1, 98, 8, 8))]
        return out
    return out + [(2, ink), (1, _arc(0, 74, 12, 12, 180, 0, 4))]


def _why_hook(k: int = 0) -> list:
    """A fish hook bent into a question, and the goldfish: 0 looking at it, 1 asking it."""
    k %= 2
    hook = [(2, [[-8, 62], [-4, 82], [18, 94], [42, 84], [46, 62], [32, 46], [20, 36], [20, 24]]), (2, [[-8, 62], [-22, 74]]), (2, [[-8, 62], [2, 74]]), (2, _arc(20, 8, 5, 6, 0, 360, 5)), (1, [[18, 94], [22, 112]])]
    return hook + _fish(-34, (-34, -30)[k], 0.7, (10, 26)[k], mouth=bool(k)) + [(1, _water(-84, k, 96, 8, 8))] + ([(1, _arc(52, -20, 8, 8, 0, 360, 6)), (1, _arc(68, 4, 5, 5, 0, 360, 5))] if k else [])


def _under_bass(k: int = 0) -> list:
    """A speaker at the bottom of the tank: 0 at rest, 1 its cone pushed out, the whole tank ringing."""
    k %= 2
    out = [(2, _rect(46, 78, -30, -10)), (0, _arc(-30, -36, 34, 34, 0, 360, 12)), (0, _arc(-30, -36, (12, 20)[k], (12, 20)[k], 0, 360, 7)), (0, _arc(-30, 36, 15, 15, 0, 360, 8))]
    return out + [(1, _arc(-30, -20, r, r, -34, 34, 5)) for r in ((70,), (66, 92, 118))[k]] + [(1, _water(92, k, 98, 8, 7))]


def _bell(k: int = 0) -> list:
    """The bell on the desk: 0 waiting to be rung, 1 rung."""
    k %= 2
    out = [(0, _arc(0, -36, 70, 66, 180, 0, 12)), (0, [[-86, -36], [86, -36], [86, -54], [-86, -54], [-86, -36]]), (0, [[0, 30], [0, (44, 36)[k]]]), (2, _arc(0, (54, 46)[k], 14, 9, 0, 360, 7)), (2, _arc(0, -36, 50, 46, 160, 110, 4))]
    return out + ([(1, _arc(0, -6, r, r, a, a + 40, 4)) for r in (88, 102) for a in (20, 120)] if k else [(1, [[-100, -70], [100, -70]])])


def _duck(k: int = 0) -> list:
    """Somebody's rubber duck, floating past: riding up one side of the wave, down the other."""
    k %= 2
    d = [(0, [[-70, 10], [-56, -40], [40, -40], [62, -6], [42, 14], [34, 26], [52, 44], [44, 72], [16, 80], [-8, 66], [-10, 40], [2, 22], [-30, 14], [-70, 34], [-70, 10]]), (2, [[50, 58], [74, 50], [52, 40]]), (2, _arc(24, 56, 4, 5, 0, 360, 4)),
         (0, [[-26, -4], [4, -24], [30, -6]])]
    return _all(d, turn=(12, -12)[k], dy=6) + [(1, _water(-42, k, 100, 8, 14)), (1, _water(-74, k + 1, 80, 6, 8))]


def _swim_out(k: int = 0) -> list:
    """The door at last: 0 the fish swimming for it, 1 through it, only its tail to be seen."""
    k %= 2
    frame = [(1, [[14, -88], [14, 84], [84, 84], [84, -88]]), (1, [[14, 84], [-6, 70], [-6, -98], [14, -88]])]
    light = [(2, [[24, y], [74, y]]) for y in (64, -64)]
    if k:
        return frame + light + [(0, [[30, 14], [4, 4], [-36, 34], [-24, 0], [-36, -34], [4, -4], [30, -14]]), *[(1, _arc(x, y, r, r, 0, 360, 6)) for x, y, r in ((-60, 30, 9), (-82, 6, 6), (-64, -24, 7))]]
    return frame + light + _fish(-48, -4, 0.56, mouth=True) + [(1, _water(-92, 0, 60, 4, 5))]


MINE = {"tank_mate": (_tank_mate, 4, {11: 150}, "a goldfish: waiting, blowing a bubble, in headphones, leaping", 3, {"animal", "playful"}),
        "filling_bowl": (_tank, 4, {11: 140}, "a goldfish bowl filling, cracking, bursting", 4, {"animal", "story"}),
        "fish_memory": (_forget, 2, {11: 140}, "a goldfish with an empty thought, then the thought popped", 3, {"animal", "playful"}),
        "seat_row": (_seats, 2, {11: 110}, "a row of waiting-room chairs", 1, {"story"}),
        "jigging_chair": (_jigging, 3, {8: 170}, "a chair that cannot sit still", 4, {"dance", "playful"}),
        "two_mugs": (_mugs, 2, {11: 140}, "two mugs steaming, then touching", 2, {"playful"}),
        "shelf_alarm": (_alarm, 2, {11: 170}, "an alarm clock, then ringing", 3, {"time"}),
        "blind_window": (_window, 2, {11: 110}, "the sun coming up in a window with blinds", 2, {"weather", "love"}),
        "sun_on_water": (_tank_dawn, 2, {11: 140}, "the sun coming up, seen from the water", 2, {"weather", "animal"}),
        "heart_calendar": (_week, 2, {8: 150}, "a calendar with a heart in the middle of the week", 2, {"time", "love"}),
        "facing_chairs": (_side_by_side, 2, {11: 120}, "two chairs facing, then close", 2, {"love", "story"}),
        "glass_snail": (_snail, 2, {11: 120}, "a snail in no hurry", 1, {"animal", "calm"}),
        "tipped_guitar": (_guitar, 2, {8: 160}, "an electric guitar, swung", 4, {"music", "party"}),
        "arch_jukebox": (_jukebox, 2, {8: 160}, "a jukebox, its record turning", 3, {"music", "party"}),
        "tank_castle": (_hideout, 2, {11: 130}, "a castle in a fish tank, somebody hiding in it", 2, {"animal", "playful"}),
        "tank_lens": (_lens, 2, {11: 130}, "a magnifying glass, then an eye in it", 3, {"playful"}),
        "heart_yoyo": (_yoyo, 2, {8: 170}, "a heart on a yo-yo string", 3, {"love", "playful"}),
        "heart_pinball": (_bumper, 2, {8: 165}, "a heart in a pinball table", 4, {"love", "playful"}),
        "eye_test": (_blur, 2, {11: 150}, "an eye test, then gone to waves", 3, {"playful"}),
        "coil_goggles": (_goggles, 2, {11: 170}, "a fish in goggles, seeing coils", 4, {"animal", "playful"}),
        "fish_noses": (_noses, 2, {11: 140}, "two fish meeting nose to nose", 3, {"animal", "love"}),
        "lit_doorway": (_way_in, 2, {11: 120}, "a door ajar with music behind it, then open and empty", 3, {"story", "party"}),
        "bowl_mirrorball": (_glitter, 2, {8: 175}, "a mirror ball throwing light", 5, {"party"}),
        "closing_room": (_room_closing, 4, {11: 110}, "a room whose walls step in as it fills with water", 3, {"story", "dark"}),
        "blank_signpost": (_signpost, 2, {8: 150}, "a signpost with nothing on it", 2, {"story"}),
        "inky_badge": (_name_tag, 2, {11: 130}, "a name badge with no name on it", 2, {"story"}),
        "question_hook": (_why_hook, 2, {11: 140}, "a fish hook like a question mark, and a fish", 3, {"animal", "story"}),
        "tank_speaker": (_under_bass, 2, {8: 165}, "a speaker under water, then pushing", 4, {"music", "party"}),
        "desk_bell": (_bell, 2, {11: 160}, "the bell on a reception desk, then rung", 3, {"playful"}),
        "bath_duck": (_duck, 2, {11: 160}, "a rubber duck on the waves", 3, {"playful", "animal"}),
        "door_fish": (_swim_out, 2, {11: 130}, "a fish swimming out of a door", 3, {"story", "animal"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the signs: letters, the loading ring, the number display; and the six ways the title is printed --------------------------------------

def lettering(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, lift=None) -> list[list[int]]:
    """A sign's worth of Futural, `width` either side of x, the letters taking the colours in turn; lift(i) raises letter i."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = min(2 * width / (max(xs) - min(xs)), 1.9), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            up = lift(i) if lift else 0
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y + up] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def loading(percent: int, hot: str, cold: str, ink: str) -> list[list[int]]:
    """The motif: a ring that closes clockwise from the top, its number in the middle. At 100 it is whole, with a tick in it."""
    if percent >= 100:
        return _lines([_arc(0, 0, r, r, 90, 450, 28) for r in (326, 282)], hot) + _lines([[[-130, 0], [-40, -100], [150, 120]], [[-130, -34], [-40, -134], [150, 86]]], ink)
    sweep = 3.6 * percent
    n = max(1, round(sweep / 27))
    out = _lines([_arc(0, 0, 326, 326, 90, 90 - sweep, n) + _arc(0, 0, 282, 282, 90 - sweep, 90, n) + [[0, 326]]], hot)
    out += _lines([_arc(0, 0, 304, 304, 90 - a, 90 - a - 10, 1) for a in range(int(sweep) + 14, 348, 30)], cold)
    return out + lettering(f"{percent}%", (ink,), 170, (110 if percent < 10 else 185), 60)


def serving(number: str, hot: str, cold: str, ink: str) -> list[list[int]]:
    """The display over the desk: a box on two rods, a number in it, an arrow each side of the bell push."""
    box = [_rect(300, 170, 0, -20), [[-180, 150], [-180, 320]], [[180, 150], [180, 320]]]
    return _lines(box, cold) + _lines([_rect(270, 140, 0, -20)], cold) + lettering(number, (hot,), 220, 88 * len(number), 60, 0, -20) + _lines([[[-60, -240], [0, -300], [60, -240]]], ink)


def ticket(number: str, hot: str, cold: str, ink: str) -> list[list[int]]:
    """A paper ticket with a torn top."""
    top = [[-190 + 38 * i, 230 + (22 if i % 2 else -10)] for i in range(11)]
    return _lines([[*top, [190, -230], [-190, -230], top[0]]], ink) + _lines([[[-120, 140], [120, 140]], [[-120, -150], [120, -150]], [[-80, -185], [80, -185]]], cold) + lettering(number, (hot,), 200, 140, 60)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 6
    if k == 0:          # on a ticket, its edges notched
        edge = [[-330, 130], [-330, 40], [-296, 0], [-330, -40], [-330, -130], [330, -130], [330, -40], [296, 0], [330, 40], [330, 130], [-330, 130]]
        return lettering(WORD, ("yellow",), 150, 262, room - 21) + _lines([edge], "white") + _lines([[[x, y], [x + 60, y]] for x in (-220, -30, 160) for y in (-168,)], "blue"), {11: 115}, "on a ticket"
    if k == 1:          # on the board over the desk, lamps along it
        lamps = [[[x, y - 9], [x, y + 9]] for x in (-240, -80, 80, 240) for y in (178, -178)]
        return lettering(WORD, ("white",), 170, 286, room - 21) + _lines([_rect(334, 148)], "blue") + _lines(lamps, "yellow"), {11: 110}, "on the board over the desk"
    if k == 2:          # bobbing in the water
        sea = [[[p[0] * 3.3, p[1] * 3.3] for p in _water(y, j, 100, 8, 7)] for j, y in enumerate((-26, -56))]
        return lettering(WORD, ("yellow",), 190, 316, room - 18, 0, 50, lambda i: (26, -26)[i % 2]) + _lines(sea, "blue"), {11: 150}, "bobbing in the water"
    if k == 3:          # sat on a bench of seats
        bench = [[[-330, -96], [330, -96]], [[-330, -130], [330, -130]], *[[[x, -130], [x, -270]] for x in (-280, 0, 280)], *[[[x, -96], [x, -20]] for x in (-330, 330)]]
        return lettering(WORD, ("yellow", "red"), 210, 300, room - 14, 0, 40) + _lines(bench, "white"), {11: 120}, "sat along a bench"
    if k == 4:          # the peak: every colour
        rays = [_ray(0, 0, d, 236, 330) for d in (45, 62, 80, 100, 118, 135)]
        return lettering(WORD, SIX, 210, 326, room - 24) + _lines(rays, "yellow") + _lines([_ray(0, 0, -d, 236, 330) for d in (45, 62, 80, 100, 118, 135)], "purple"), {11: 130}, "in every colour, rays above and below"
    gauge = [_rect(330, 40, 0, -190), [[-314, -190], [286, -190]], [[-314, -176], [286, -176]], [[-314, -204], [286, -204]]]          # over a bar that is nearly full
    return lettering(WORD, ("red", "yellow"), 230, 326, room - 11, 0, 50) + _lines(gauge[:1], "blue") + _lines(gauge[1:], "yellow"), {11: 125}, "over a loading bar with a sliver to go"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS, SWELLS = (0, 1, 2, 2.75, 3.5), (.25, 1.25, 2.25, 3, 3.75)                  # the drops: a kick, and the bass coming back a sixteenth behind it
STEPS, CLAPS, HATS = (0, 2.5), (1, 3), (.5, 1.5, 2, 3.5)                           # the two-step
DOTS, SEATS, CORNERS, BARGE, FINS = 35, 46, 32, 48, 47                             # a ring of dots, four boxes, a frame's corners, a bar; two fins (arcs)


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def _played(low, high, lows: tuple, highs: tuple, start: float, beats: float, most: int) -> list[Scene]:
    """At most `most` steps, the last of them held: a list has to be short to follow a picture closely."""
    hits = sorted((b + 4 * k - start, b in highs) for k in range(3) for b in (*lows, *highs) if -0.01 < b + 4 * k - start < beats - 0.05)
    if not hits or hits[0][0] > 0.05:
        hits = [(0.0, False), *hits]
    hits = hits[:most]
    return struck(tuple(h for h, _ in hits), [(high if up else low)(i) for i, (_, up) in enumerate(hits)], beats)


def bounce(low, high, start: float, beats: float, most: int = 8) -> list[Scene]:
    """The drops' part from beat `start`: low(i) is squashed small on a kick, high(i) opens as the bass comes back."""
    return _played(low, high, KICKS, SWELLS, start, beats, most)


def twostep(low, high, start: float, beats: float, most: int = 8) -> list[Scene]:
    """The choruses' part: low(i) on kicks and hats, high(i) on the claps."""
    return _played(low, high, (*STEPS, *HATS), CLAPS, start, beats, most)


def spinner(a, b, k):
    """The loading ring's dots: a notch round at a time, then flung open."""
    return lambda i: m.spec(DOTS, "arcs", color=a, size=90, rotate=(64 - 11 * i) % 65), lambda i: m.spec((DOTS, m.DASH_RING)[(i + k) % 2], "arcs", color=b, rotate=244, zoom=205)


def ripples(a, b, k):
    """Rings going out from where something fell in."""
    return lambda i: m.spec(m.RING, "arcs", color=b, size=(190, 150, 110)[i % 3], hmove=210), lambda i: m.spec((m.WAVY_RING, m.RING, m.SAW_RING)[(i + k) % 3], "arcs", color=a, rotate=242, vmove=(0, 230)[i % 2], hmove=(230, 0)[i % 2])


def plughole(a, b, k):
    """The water going round: a spiral, a swirl, an iris."""
    return lambda i: m.spec(m.SPIRAL, "arcs", color=b, size=(120, 60)[i % 2], rotate=250), lambda i: m.spec((m.SWIRL, m.IRIS)[(i + k) % 2], "arcs", color=a, rotate=(248, 172)[i % 2], hmove=(0, 224)[i % 2])


def blinds(a, b, k):
    """The window blinds: slats snapped flat, then rattling up and down."""
    return lambda i: m.spec(m.BARS, color=a, rotate=(32, 64)[(i + k) % 2], hmove=235), lambda i: m.spec(m.RAILS, color=b, vmove=246, rotate=(64, 56, 8)[i % 3])


def musical_chairs(a, b, k):
    """Four seats changing places."""
    return lambda i: m.spec(SEATS, color=a, size=(70, 0)[i % 2], rotate=(64 - 16 * i) % 65), lambda i: m.spec((SEATS, m.STAIRS)[(i + k) % 2], color=b, rotate=246, hmove=(0, 228)[i % 2])


def shoal(a, b, k):
    """Fins going by, very fast."""
    return lambda i: m.spec(FINS, "arcs", color=a, hmove=(246, 232)[i % 2], rotate=(64, 0)[i % 2]), lambda i: m.spec((m.VEE, m.ZIGZAG)[(i + k) % 2], color=b, hmove=250, rotate=(48, 16)[i % 2])


def clock_hands(a, b, k):
    """Two hands jumping round a dial."""
    return lambda i: m.spec((m.Y3, m.CROSS)[k % 2], color=a, rotate=(64 - 9 * i) % 65, vmove=220), lambda i: m.spec((m.STAR8, m.CROSS)[(i + k) % 2], color=b, rotate=248)


def strip_light(a, b, k):
    """The strip light that has needed changing for years."""
    return lambda i: m.spec(BARGE, color=a, vmove=(244, 0)[i % 2], rotate=(64, 60)[i % 2]), lambda i: m.spec((m.X, m.SIDES)[(i + k) % 2], color=b, rotate=(240, 250)[i % 2], zoom=200)


def bubbles(a, b, k):
    """Bubbles going up."""
    return lambda i: m.spec(m.FOUR_RINGS, "arcs", color=a, vmove=(236, 244)[i % 2], rotate=(64, 40)[i % 2]), lambda i: m.spec((DOTS, m.FLOWER)[(i + k) % 2], "arcs", color=b, vmove=230, rotate=238)


def doors(a, b, k):
    """Every door in the corridor, slammed and thrown open."""
    return lambda i: m.spec(m.BOX, color=a, size=(150, 90)[i % 2], rotate=64), lambda i: m.spec((CORNERS, m.SIDES, m.DIAMOND)[(i + k) % 3], color=b, zoom=215, rotate=(240, 64)[i % 2], hmove=(0, 236)[i % 2])


def undertow(a, b, k):
    """Long waves crossing: a sheet that ripples, arches rolling over it."""
    return lambda i: m.spec((m.LINE, m.RAILS)[(i + k) % 2], color=a, wave=205, vmove=(236, 226)[i % 2]), lambda i: m.spec((m.ARCHES, m.SINE)[(i + k) % 2], "arcs", color=b, vmove=240, rotate=(60, 4)[i % 2])


def spray(a, b, k):
    """Water thrown in every direction."""
    return lambda i: m.spec((m.STAR12, m.WEDGES)[(i + k) % 2], color=a, size=60, rotate=236), lambda i: m.spec(*((m.SUN, "arcs"), (m.STAR12, "lines"), (m.PETALS, "arcs"))[(i + k) % 3], color=b, rotate=(250, 170)[i % 2], zoom=205)


LISTS = {f.__name__: f for f in (spinner, ripples, plughole, blinds, musical_chairs, shoal, clock_hands, strip_light, bubbles, doors, undertow, spray)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "sheets":
        return points + m.sheets((-326, 326), color)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.rainbow = table, [], False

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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line_: int | None = None, look: str = "", text: str | None = None, least: float = 0.8):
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
        return self._add(show.frame(at, what, points, motion_), text=text, line=line_, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line_: int | None = None, motion_: dict | None = None, size: float = 300,
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line_) if word else None
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.68, 0, 100, **how)
            low = lettering(said, (colors[2],), 130, min(300, 52 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), 0, -225)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line_, f"icon:{name}", said, least=0.7)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size, **how), frame, colors[1]), dict(motion_ or icons.ICONS[name].motion), line_, f"icon:{name}")

    def ring(self, n: float, beat: float, percent: int, colors: tuple = ROOM, line_: int | None = None):
        """The motif."""
        hot, cold, ink = colors
        self.pic(n, beat, f"The loading ring: {percent}%" if percent < 100 else "The loading ring closes", loading(percent, hot, cold, ink),
                 {11: 115 + percent // 4}, line_, f"ring:{percent}", f"{percent}%" if percent < 100 else None, least=0.9)

    def sign(self, n: float, beat: float, draw, number: str, what: str, colors: tuple = ROOM, line_: int | None = None):
        """A number on a sign: `ticket` or `serving`."""
        self.pic(n, beat, f"{what} {number}", draw(number, *colors), {11: 115}, line_, f"sign:{number}", number)

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at - GAP:+.2f} s)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2.5, k: int = 0, part=twostep):
        """One of LISTS, on the drums."""
        scenes = part(*LISTS[name](a, b, k), beat, beats, 6 if self.lead(bar(n, beat)) < 2.6 else 8)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float, beat: float, look: str, beats: float, what: str):
        """One of the projector's own animations."""
        from ..library import get
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            cue.label = what
            self._add(cue, look=look, seconds_held=beats * BEAT)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line_: int | None = None):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line_, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float, k: int, line_: int | None = None):
        """The title, printed another way."""
        points, motion_, how = the_title(k, min(126, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line_, f"title:{k}", WORD)

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2.75):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), on the kicks and the swells behind them."""
        scenes = struck((0, .25, 1, 1.25, 2, 2.25), specs, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, R, V, B, Y = m.WHITE, m.RED, m.VIOLET, m.BLUE, m.GOLD


def _walls(s: Score, n: int, color: str, gap: int, line_: int) -> None:
    """The first words of the walls: two sheets of light standing up in a silent room."""
    out = m.posts((-330, 330), color) + m.posts((-gap, gap), color) + m.segs([((-330, -320), (-gap, -200)), ((330, -320), (gap, -200))], color)
    s.pic(n, 2.1, "Haze: two walls of light, standing up", out, {8: 140}, line_, "haze:walls")


def _ticket(s: Score) -> None:
    """Bars 0-7: a voice, keys. Take a ticket and sit down."""
    s.dark(-1.2, "dark")
    s.ring(0, 0.15, 1, ROOM, line(0, 0))
    s.sign(1, 2.6, ticket, TICKET, "Take a ticket: number", ROOM, line(0, 0))
    s.icon(2, 2.1, "two_mugs", 0, ROOM, "Two mugs", line(0, 1), word=True)
    s.icon(3, 0.6, "blind_window", 0, ROOM, "The sun on the window sill", line(0, 2))
    s.icon(3, 3.1, "blind_window", 1, ROOM, "It is up, and it is a heart", line(0, 2), {11: 150})
    s.icon(4, 2.1, "heart_calendar", 0, ROOM, "A heart on the calendar", line(0, 3), word=True)
    s.icon(5, 1.0, "facing_chairs", 0, ROOM, "Two chairs, and a tick", line(0, 4))
    s.icon(5, 3.4, "seat_row", 1, ROOM, "The goldfish has a seat", line(0, 4))
    s.icon(6, 2.1, "glass_snail", 0, ROOM, "A snail", line(0, 5), word=True)
    s.title(7, 1.5, 0, line(0, 6))


def _verse_one(s: Score) -> None:
    """Bars 8-15: the two-step comes in."""
    s.beams(8, 0, "spinner", Y, W, 2.5, 0)
    s.icon(8, 2.5, "tipped_guitar", 0, HOT, "A guitar", line(8, 0))
    s.icon(9, 1.0, "tipped_guitar", 1, HOT, "The guitar swung over", line(8, 0), {8: 178})
    s.icon(10, 0.15, "tank_castle", 0, ROOM, "A castle in the tank, nobody about", line(8, 1))
    s.icon(10, 2.5, "tank_castle", 1, ROOM, "A tail in one door and an eye in the other", line(8, 1))
    s.beams(11, 1, "clock_hands", Y, B, 3.1, 0)
    s.icon(12, 0.1, "heart_yoyo", 0, DEEP, "A heart on a string", line(8, 2))
    s.icon(12, 2.6, "heart_yoyo", 1, DEEP, "Down it goes", line(8, 2), {8: 185})
    s.icon(13, 1.0, "eye_test", 1, ROOM, "The eye test, swimming", line(8, 3), {11: 205})
    s.icon(14, 0.2, "fish_noses", 0, ROOM, "Two fish coming together", line(8, 4))
    s.icon(14, 3.3, "lit_doorway", 0, ROOM, "A door ajar, and a tune", line(8, 5), {8: 145}, word=True)
    s.icon(15, 2.7, "lit_doorway", 1, ROOM, "The door wide open, nobody in it", line(8, 5))


def _chorus_two(s: Score) -> None:
    """Bars 16-23: no drums, one long bass note under everything."""
    s.ring(16, 1.6, 12, ROOM, line(16, 0))
    s.icon(17, 0.1, "seat_row", 0, ROOM, "Three empty chairs and a clock", line(16, 0))
    s.sign(17, 2.5, serving, "12", "Now serving", ROOM)
    s.icon(18, 0.9, "shelf_alarm", 0, ROOM, "An alarm clock", line(16, 1))
    s.icon(18, 3.2, "shelf_alarm", 1, ROOM, "It goes off", line(16, 1), {11: 215})
    s.icon(19, 3.1, "sun_on_water", 1, ROOM, "The sun over the water, the fish looking on", line(16, 2), word=True)
    s.builtin(20, 1.8, "prog:animation_a:12", 7.4, "A calendar, turning over")
    s.icon(22, 2.1, "glass_snail", 1, ROOM, "The snail, some way on", line(16, 5), word=True)
    s.title(23, 1.5, 1, line(16, 6))


def _cold_haze(s: Score) -> None:
    """Bars 24-31, haze: we are under water now, looking up. Nothing but beams."""
    s.haze(24, 0, "ceiling_and_floor", ("blue", "white"), "the top of the water, and the bottom", line(24, 0))
    s.haze(24, 3, "liquid_sky", ("blue",), "it moves", line(24, 0))
    s.haze(25, 2.1, "light_sheet_sweep", ("white",), "one sheet of light, going over", line(24, 0))
    s.haze(26, 1.1, "fan_swing", ("blue", "white"), "a fan opens", line(24, 1))
    s.haze(26, 3.1, "searchlights", ("yellow", "blue"), "two lamps looking for each other", line(24, 1))
    s.haze(27, 3.1, "sunburst_breathe", ("yellow", "white"), "the sun, from underneath", line(24, 2))
    s.haze(28, 2.1, "laser_harp", ("blue", "yellow"), "a harp of beams", line(24, 3))
    s.haze(29, 1.1, "three_planes", ("blue", "white"), "three planes tilting", line(24, 4))
    s.haze(29, 3.1, "gateway", ("white", "yellow"), "a doorway of light", line(24, 4))
    s.haze(30, 2.1, "breathing_cone", ("blue",), "a cone, breathing", line(24, 5))
    s.haze(31, 0.6, "liquid_sky", ("blue",), "the top of the water, lower")
    _walls(s, 31, "blue", 200, line(32, 0))


def _walls_one(s: Score) -> None:
    """Bars 32-39: the drop's kick with nothing on top. The room closes, the water climbs, the names go."""
    s.icon(32, 0.6, "closing_room", 0, ROOM, "The waiting room, from the door", line(32, 0))
    s.icon(32, 3.2, "closing_room", 1, ROOM, "The walls step in", line(32, 1), {11: 140})
    s.beams(33, 2, "doors", W, B, 2.6, 0, bounce)
    s.icon(34, 0.6, "closing_room", 2, ROOM, "And again", line(32, 1), {11: 165})
    s.icon(34, 3.1, "blank_signpost", 0, ROOM, "A signpost with nothing written on it", line(32, 2))
    s.icon(35, 1.4, "blank_signpost", 1, ROOM, "The boards have turned round", line(32, 2), {8: 172})
    s.beams(36, 0, "ripples", W, B, 3.3, 0, bounce)
    s.icon(36, 3.4, "inky_badge", 0, ROOM, "A name badge, no name", line(32, 3))
    s.icon(37, 2.0, "inky_badge", 1, ROOM, "The ink runs", line(32, 3), {11: 190})
    s.rise(38, 0.75, 3.25, lambda i: m.spec((m.SIDES, m.BOX, m.STAR8)[min(2, i // 2)], color=(W, B, Y)[i % 3], rotate=(64, 40, 236)[i % 3], zoom=205), "RISER: the walls, faster and faster, until the music stops")
    s.icon(39, 0.1, "filling_bowl", 2, DEEP, "Everything stops: the bowl, brim full, cracked", line(32, 4), {11: 185})


def _drop_one(s: Score) -> None:
    """Bars 40-55: it bursts."""
    s.drop(40, [m.spec(m.STAR12, color=W, size=60, rotate=236), m.spec(m.SUN, "arcs", color=B, rotate=250, zoom=205), m.spec(m.RING, "arcs", color=Y, size=120, hmove=226), m.spec(m.WAVY_RING, "arcs", color=B, rotate=244),
                m.spec(m.WEDGES, color=W, size=40, rotate=240), m.spec(m.SAW_RING, "arcs", color=B, rotate=250)], "DROP 1: the splash")
    s.icon(40, 2.75, "filling_bowl", 3, DEEP, "The bowl has burst, the fish is out", None, {8: 194}, 315)
    s.icon(41, 1.0, "tank_mate", 3, DEEP, "It leaps", None, {8: 195}, 320)
    s.beams(41, 3.5, "spray", B, W, 2.5, 0, bounce)
    s.icon(42, 2.0, "jigging_chair", 0, HOT, "A chair gets up on two legs", None, {8: 194}, 320, "posts")
    s.haze(43, 0, "scissor_planes", ("blue", "yellow"), "blades of light across the room")
    s.icon(43, 2.2, "fish_memory", 0, ROOM, "A goldfish, and nothing in its thoughts", line(32, 5), {8: 190}, 310)
    s.beams(44, 1, "plughole", B, Y, 2.5, 0, bounce)
    s.icon(44, 3.5, "tank_speaker", 0, HOT, "A speaker on the tank floor", None, {8: 194}, 310)
    s.icon(45, 2.0, "tank_speaker", 1, HOT, "It pushes", None, {8: 205}, 310)
    s.beams(46, 1, "musical_chairs", Y, B, 2.5, 0, bounce)
    s.logo(46, 3.5, "knot", ("yellow",), {8: 192})
    s.icon(47, 2.0, "question_hook", 0, ROOM, "A hook that asks a question", line(32, 6), {8: 190}, 310)
    s.beams(48, 1, "shoal", Y, B, 2.5, 0, bounce)
    s.sign(48, 3.5, serving, "64", "Now serving", ROOM)
    s.builtin(49, 2.25, "prog:animation_a:36", 8, "An octopus")
    s.icon(51, 2.2, "fish_memory", 1, HOT, "The thought pops; the fish has turned round", line(32, 7), {8: 195}, 310)
    s.beams(52, 1, "bubbles", B, W, 2.5, 0, bounce)
    s.icon(52, 3.5, "jigging_chair", 2, HOT, "The chair kicks its legs out", None, {8: 194}, 320, "posts")
    s.logo(53, 2.0, "knot_diamond", ("blue", "yellow"), {8: 195})
    s.beams(54, 0.75, "strip_light", W, B, 2.75, 0, bounce)
    s.icon(54, 3.5, "bowl_mirrorball", 0, ROOM, "The bowl hung up for a mirror ball", line(32, 8), {8: 194}, 320)
    s.icon(55, 1.5, "lit_doorway", 1, HOT, "The open door, nobody in it", line(32, 8), {8: 194})


def _chorus_three(s: Score) -> None:
    """Bars 56-63: the chorus with drums."""
    s.beams(56, 0, "blinds", B, Y, 2.5, 0)
    s.icon(56, 2.5, "tank_mate", 2, ROOM, "The fish has headphones on", line(56, 0), {11: 200}, 315)
    s.ring(57, 1.2, 55, ROOM, line(56, 0))
    s.beams(57, 3.75, "spinner", B, Y, 2.5, 1)
    s.icon(58, 2.1, "two_mugs", 1, HOT, "The mugs meet", line(56, 1), {11: 205})
    s.icon(59, 0.5, "blind_window", 0, HOT, "The sun on the sill again", line(56, 2), {11: 170})
    s.icon(59, 3.1, "blind_window", 1, HOT, "Up it comes", line(56, 2), {8: 172}, 310, "posts")
    s.icon(60, 2.1, "heart_calendar", 1, HOT, "The page tears off", line(56, 3), {8: 176})
    s.beams(61, 0.6, "clock_hands", B, W, 2.5, 1)
    s.icon(61, 3.1, "facing_chairs", 1, HOT, "The two chairs have moved closer", line(56, 4), {11: 195})
    s.icon(62, 2.1, "glass_snail", 1, HOT, "The snail, still going", line(56, 5), {11: 170}, word=True)
    s.title(63, 1.5, 2, line(56, 6))


def _verse_two(s: Score) -> None:
    """Bars 64-71: the same lines, other pictures."""
    s.beams(64, 0, "undertow", B, Y, 2.5, 0)
    s.icon(64, 2.5, "arch_jukebox", 0, HOT, "A jukebox", line(64, 0), {8: 176}, 310)
    s.icon(65, 1.0, "arch_jukebox", 1, HOT, "It plays", line(64, 0), {11: 205}, 310)
    s.icon(66, 0.15, "tank_lens", 0, ROOM, "A magnifying glass, and only weed", line(64, 1), {11: 190})
    s.icon(66, 2.6, "tank_lens", 1, ROOM, "A very large eye", line(64, 1), {11: 200}, 310)
    s.beams(67, 1.1, "doors", Y, W, 3, 1)
    s.icon(68, 0.1, "heart_pinball", 0, HOT, "A heart comes down the pinball table", line(64, 2), {8: 178}, 310)
    s.icon(68, 2.5, "heart_pinball", 1, HOT, "Knocked back up", line(64, 2), {8: 186}, 310)
    s.icon(69, 1.0, "coil_goggles", 0, ROOM, "The fish in goggles, all coils", line(64, 3), {11: 210}, 310)
    s.icon(70, 0.2, "fish_noses", 1, ROOM, "Nose to nose", line(64, 4), {11: 185})
    s.icon(70, 2.9, "bowl_mirrorball", 0, HOT, "The mirror ball", line(64, 5), {8: 185}, 320)
    s.icon(71, 1.5, "bowl_mirrorball", 1, HOT, "It turns", line(64, 5), {8: 192}, 320)


def _chorus_four(s: Score) -> None:
    """Bars 72-79: the drums drop out again; something large goes past."""
    s.beams(72, 0, "undertow", B, W, 3, 1)
    s.ring(72, 3.0, 70, DEEP, line(72, 0))
    s.builtin(73, 2.0, "prog:animation_a:32", 6.4, "A whale goes past")
    s.icon(75, 0.5, "sun_on_water", 0, HOT, "Half a sun, seen from the water", line(72, 2))
    s.icon(75, 3.1, "sun_on_water", 1, HOT, "All of it", line(72, 2), {11: 175})
    s.icon(76, 2.1, "heart_calendar", 0, HOT, "The next page has a heart on it as well", line(72, 3), word=True)
    s.icon(77, 1.0, "facing_chairs", 1, ROOM, "The two chairs, a heart over them", line(72, 4), {11: 150})
    s.icon(77, 3.4, "seat_row", 1, HOT, "The fish back in its seat", line(72, 4), {11: 140})
    s.icon(78, 2.1, "blind_window", 0, DEEP, "The sun going down again", line(72, 5), word=True)
    s.title(79, 1.5, 3, line(72, 6))


def _warm_haze(s: Score) -> None:
    """Bars 80-87, haze again, warm and thicker: the room is under water and nobody minds."""
    s.haze(80, 0, "rolling_swell", ("red", "blue"), "a swell coming in", line(80, 0))
    s.haze(81, 0, "double_helix", ("red", "blue"), "two waves wound round each other", line(80, 0))
    s.haze(82, 0.5, "scissor_planes", ("yellow", "red"), "two planes shutting", line(80, 1))
    s.haze(82, 3.1, "breathing_cone", ("yellow", "red"), "a cone, closing", line(80, 1))
    s.haze(83, 3.1, "sunburst_breathe", ("red", "yellow"), "the sun, close to", line(80, 2))
    s.haze(84, 2.1, "harp_sweep", ("yellow", "blue"), "a harp, swept", line(80, 3))
    s.haze(85, 1.1, "triangle_corridor", ("red", "blue"), "a corridor of triangles", line(80, 4))
    s.haze(85, 3.1, "portal", ("yellow", "red", "blue"), "a corridor of squares", line(80, 4))
    s.haze(86, 2.1, "helix_storm", ("blue", "red"), "the waves again, gone wild", line(80, 5))
    s.haze(87, 0.6, "liquid_sky", ("red",), "the top of the water, a long way up")
    _walls(s, 87, "red", 110, line(88, 0))


def _walls_two(s: Score) -> None:
    """Bars 88-95: the same music, the room nearly under."""
    s.icon(88, 0.6, "closing_room", 2, DEEP, "The room, half its width", line(88, 0), {11: 140})
    s.icon(88, 3.2, "closing_room", 3, DEEP, "Not much of it left", line(88, 1), {11: 175})
    s.beams(89, 2, "plughole", W, B, 2.6, 1, bounce)
    s.icon(90, 0.6, "bath_duck", 0, HOT, "Somebody's duck floats by", line(88, 1))
    s.icon(90, 3.1, "blank_signpost", 1, DEEP, "The signpost, up to its neck", line(88, 2), {8: 160})
    s.icon(91, 1.4, "tank_castle", 0, DEEP, "The castle: where was this", line(88, 2), {11: 170})
    s.beams(92, 0, "doors", W, B, 3.3, 1, bounce)
    s.icon(92, 3.4, "inky_badge", 1, DEEP, "The badge, washed clean", line(88, 3), {11: 165})
    s.icon(93, 2.0, "fish_memory", 0, DEEP, "The fish thinks it over: nothing", line(88, 3), {11: 180})
    s.rise(94, 0.75, 3.25, lambda i: m.spec((DOTS, m.RING, m.SUN)[min(2, i // 2)], "arcs", color=(R, W, B)[i % 3], rotate=(64, 30, 240)[i % 3], zoom=210), "RISER: the ring's dots, faster and faster, until the music stops")
    s.ring(95, 0.1, 99, DEEP, line(88, 4))


def _drop_two(s: Score) -> None:
    """Bars 96-103: hotter, and the fish runs it."""
    s.drop(96, [m.spec(m.WEDGES, color=W, size=50, rotate=240), m.spec(m.PETALS, "arcs", color=R, rotate=250, zoom=205), m.spec(m.STAR12, color=B, size=60, rotate=236), m.spec(m.SUN, "arcs", color=R, rotate=248),
                m.spec(m.SAW_RING, "arcs", color=W, size=80, rotate=244), m.spec(m.IRIS, "arcs", color=R, rotate=250)], "DROP 2: the whole tank goes up")
    s.icon(96, 2.75, "tank_mate", 3, HOT, "The fish leaps, bigger", None, {8: 194}, 335)
    s.icon(97, 1.0, "desk_bell", 1, DEEP, "The bell on the desk, rung", None, {11: 215}, 315)
    s.beams(97, 3.5, "strip_light", R, W, 2.5, 0, bounce)
    s.icon(98, 2.0, "jigging_chair", 1, HOT, "The chair again", None, {8: 190}, 325, "sheets")
    s.haze(99, 0, "triangle_corridor", ("red", "white"), "triangles, swinging")
    s.icon(99, 2.2, "fish_memory", 1, DEEP, "The goldfish has forgotten again", line(88, 5), {8: 200}, 315)
    s.beams(100, 1, "spray", R, W, 2.5, 1, bounce)
    s.builtin(100, 3.5, "prog:animation_a:21", 5.5, "A fish, leaping")
    s.rise(102, 1, 5, lambda i: m.spec(*((DOTS, "arcs"), (m.STAR8, "lines"), (m.SUN, "arcs"))[min(2, i // 2)], color=(W, R, B)[i % 3], rotate=(236, 214)[i % 2], zoom=215), "RISER: dots, spokes, a sun")


def _peak(s: Score) -> None:
    """Bars 104-111: the only rainbow."""
    s.rainbow, six = True, m.RAINBOW
    s.drop(104, [m.spec(m.STAR12, color=six[0], rotate=246), m.spec(m.PETALS, "arcs", color=six[1], rotate=248), m.spec(m.WEDGES, color=six[2], rotate=236, zoom=205), m.spec(m.SUN, "arcs", color=six[3], rotate=250),
                 m.spec(m.TREFOIL, color=six[4], rotate=244), m.spec(m.FLOWER, "arcs", color=six[5], rotate=248)], "DROP: every colour at once")
    s.title(104, 2.75, 4)
    s.beams(105, 1.25, "spinner", W, W, 2.75, 0, bounce)
    s.icon(106, 0, "tank_mate", 2, SIX, "The fish in its headphones, a colour a stroke", None, {8: 195}, 330)
    s.icon(106, 2.0, "jigging_chair", 0, SIX, "The chair", None, {8: 200}, 325, "sheets")
    s.beams(107, 0.5, "spray", W, W, 2.5, 2, bounce)
    s.logo(107, 3.0, "knot_rainbow", SIX, {8: 200})
    s.beams(108, 1.5, "bubbles", W, W, 2.5, 1, bounce)
    s.icon(109, 0, "bowl_mirrorball", 0, SIX, "The mirror ball throws every colour", None, {8: 195}, 330)
    s.icon(109, 2.5, "bowl_mirrorball", 1, SIX, "It turns", None, {8: 200}, 330)
    s.beams(110, 1.0, "plughole", W, W, 2.5, 2, bounce)
    s.icon(110, 3.5, "bath_duck", 0, SIX, "The duck, up one side of a wave", line(88, 8), {8: 205}, 330)
    s.icon(111, 1.5, "bath_duck", 1, SIX, "And down the other", line(88, 8), {8: 205}, 330)


def _chorus_five(s: Score) -> None:
    """Bars 112-119: back to orange and blue, and to the ring."""
    s.rainbow = False
    s.beams(112, 0, "spinner", R, B, 2.5, 0)
    s.ring(112, 3, 99, HOT, line(112, 0))
    s.icon(113, 1.1, "seat_row", 0, HOT, "The three chairs, and the clock", line(112, 0), {11: 180})
    s.beams(113, 3.6, "blinds", R, B, 2.5, 1)
    s.icon(114, 2.1, "shelf_alarm", 1, HOT, "The alarm goes off", line(112, 1), {11: 220})
    s.icon(115, 0.7, "sun_on_water", 0, DEEP, "Half a sun", line(112, 2), {11: 170})
    s.icon(115, 3.3, "blind_window", 1, DEEP, "The heart of a sun", line(112, 2), {8: 176}, 310, "posts")
    s.icon(116, 2.1, "heart_calendar", 1, DEEP, "Another page gone", line(112, 3), {8: 180})
    s.beams(117, 0.6, "musical_chairs", R, B, 2.5, 1)
    s.icon(117, 3.1, "facing_chairs", 1, DEEP, "The two chairs", line(112, 4), {8: 178}, 310, "posts")
    s.icon(118, 2.1, "tank_mate", 0, DEEP, "The fish, waiting its turn", line(112, 5), {11: 165}, word=True)
    s.title(119, 1.5, 5, line(112, 6))


def _verse_three(s: Score) -> None:
    """Bars 120-127: the verse a third time, everything a step further on."""
    s.beams(120, 0, "shoal", R, B, 2.5, 1)
    s.icon(120, 2.5, "tank_speaker", 1, HOT, "The speaker, pushing", line(120, 0), {11: 215}, 310)
    s.icon(121, 1.0, "tipped_guitar", 0, DEEP, "The guitar", line(120, 0), {8: 186}, 310)
    s.icon(122, 0.15, "tank_lens", 1, HOT, "The eye in the glass", line(120, 1), {11: 205}, 310)
    s.icon(122, 2.5, "tank_castle", 1, HOT, "There it is, in the castle", line(120, 1), {11: 195}, 310)
    s.beams(123, 1, "clock_hands", R, W, 3.1, 0)
    s.icon(124, 0.1, "heart_yoyo", 1, HOT, "The yo-yo heart, all the way down", line(120, 2), {8: 188}, 310)
    s.icon(124, 2.5, "heart_yoyo", 0, HOT, "And back", line(120, 2), {8: 192}, 310)
    s.icon(125, 1.0, "coil_goggles", 1, DEEP, "Goggles, the coils the other way", line(120, 3), {11: 215}, 310)
    s.icon(126, 0.2, "fish_noses", 1, HOT, "Nose to nose", line(120, 4), {11: 195}, 310)
    s.logo(126, 2.9, "knot_hexagon", ("red", "blue"), {8: 190})
    s.icon(127, 1.5, "lit_doorway", 0, HOT, "The door again, still ajar", line(120, 5), {8: 165}, 310)


def _your_number(s: Score) -> None:
    """Bars 128-134: the drums go home. Credits, the number, the door, the ring."""
    s.beams(128, 0, "undertow", B, W, 2.9, 0)
    s.logo(128, 3.0, "knot_halo", ("yellow", "blue"), {8: 160})
    s.pic(129, 2.1, f"Credit: {MAKER}", lettering(MAKER, ("yellow",), 190, 300, 90) + _lines([[[p[0] * 3.3, p[1] * 3.3] for p in _water(-56, 0, 100, 8, 6)]], "blue"), {11: 125}, None, "credit", MAKER)
    s.pic(131, 0.1, f"Credit: {GUEST}", lettering("WILLOW", ("white",), 150, 250, 70, 0, 110) + lettering("KAYNE", ("yellow",), 150, 220, 70, 0, -110) + _lines([[[-320, 0], [320, 0]]], "blue"), {11: 120}, None, "credit", GUEST)
    s.sign(132, 1.6, serving, TICKET, "Now serving", ROOM)
    s.icon(133, 0.2, "desk_bell", 1, ROOM, "The bell", line(128, 4), {11: 200})
    s.icon(133, 2.6, "door_fish", 0, ROOM, "The goldfish makes for the door", line(128, 4), {11: 150})
    s.icon(134, 0.8, "door_fish", 1, ROOM, "And is gone", line(128, 5), {11: 150})
    s.ring(134, 2.9, 100, ROOM, line(128, 5))
    s.dark(bar(END, 0.6), "dark, once the last note has stopped")


PARTS = (_ticket, _verse_one, _chorus_two, _cold_haze, _walls_one, _drop_one, _chorus_three, _verse_two, _chorus_four, _warm_haze, _walls_two, _drop_two, _peak, _chorus_five, _verse_three, _your_number)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 9) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)          # noqa: E731, B023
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
