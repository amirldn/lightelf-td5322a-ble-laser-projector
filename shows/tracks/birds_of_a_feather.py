"""BIRDS OF A FEATHER, Billie Eilish: one feather falls in the dark, two birds find it, and from then on it is the pair of them.

    .venv/bin/python -m shows.tracks.birds_of_a_feather              the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.birds_of_a_feather --slots      where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.birds_of_a_feather --missed     looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.birds_of_a_feather --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (210.373 s decoded; the playlist row says 210.373)
  Tempo    Combs over the kick, the snare and the hats each fit 105.0 BPM. Bar n starts at 0.372 + 2.2857 n.
  Bar one  Folded onto one bar, the backbeat (1.5-5 kHz) is strongest on beats 2 and 4, the kick is on 1 and on the "and" of 2 and 3, and
           there is no kick at all on beat 3: that fixes the bar line. The bass comes in on it at bars 10, 26, 34, 66 and 74, and the
           chords go round in eights from bar 10 (D, B minor, E minor, A).
  Holes    No bass in bars 0-9 and 42-57 (one drone, G, under the kick). Bar 25 loses kick and sub: a breath before 26. Bars 58-64 have
           no kick; it is back, without the sub, on 65. The voice stops at bar 80, the band thins at 82 and stops dead on bar 90 (206.1 s).
  Voice    Read off a spectrogram of the harmonic part. In both verses a line starts on beat 2 (counting from 0) of an odd bar and its last
           word falls just after the next bar line; in the other sections it starts on beat 0.6-1.2 of an even bar. The web's line timings
           run 0.05 to 0.7 s ahead of that and wander, so ONSETS holds what was measured. Bars 66-69 are masked by a held high note: those
           two lines are placed where the first chorus has them, 48 bars earlier.

  bars     what is heard                        what is seen
  0-9      drone, kick, a close voice           BLUE HOUR. A feather, twirling down. A bird on a wire; a second, a polite way off; the
                                                tree they grow old in; a ribbon they carry between them
  10-17    the bass comes in                    FIRST FLIGHT, out of the dark: the pair of them, off. The one with a ring of light round
                                                it; puffed up in the cold; an empty nest, then a full one. RISER
  18-25    CHORUS 1                             DROP. Sky blue and soft green: beak to beak, the title, one alone and then not, rain and
                                                one leaf to share, a flight with no end. RISER in the hole
  26-33    the confession                       DROP (haze sweep). An eye and a tear, a feather to wipe it; hearts round hearts; a feather
                                                in an hourglass. RISER: a day passing
  34-41    the promise, sung high               DROP. GOLDEN HOUR, the first warm colour: the sun up, over, down behind two birds; an eye full
                                                of light, shut; the moon; the parrot in flight (built-in)
  42-57    verse 2, the drone again             THE AVIARY, in green: field glasses, a peacock, an owl, a jar of hearts, a heckling parrot
                                                (built-in), a paper hat, an ostrich, a goose
  58-65    no drums, voice alone                HAZE ONLY. One blue beam. Rain. A green beam a room away. They swing closer, cross, wind round
                                                each other, open into wings. RISER
  66-73    CHORUS 2, everything                 PEAK, THE ONLY RAINBOW: after the rain. Wings in six colours, the title, a full wire, the
                                                flock, the bow itself, the endless flight, the A-Knot. RISER
  74-81    the last verse over the chorus       DROP (haze sweep). The same two a very long time ago, long-necked; hearts for eyes; swans; an egg
                                                and an astonished chick; the flock heading home
  82-89    band alone, a guitar phrase          EVENING. Wings folding; the name; the title; the two asleep in the moon; the feather comes to
                                                rest, dark

THE MOTIF is a pair of wings made of long beams (`wings`), and it grows: two feathers a side on the first flight, three in chorus 1, four after
the tear, five in gold, six in six colours at the peak; at the end it folds back to one and then to the feather itself.
THE LEADS are two birds: cyan and green once there is light (blue and cyan before it, gold and red at sunset). Solo pictures are of one of them missing the other.
COLOUR: blue and white before light; cyan and green for the two of them; gold and one red only from bar 34 to 41; six colours from 66 to 73.
WHAT IS ITS OWN: the only strobes are the short risers; everything else flaps, twirls or glides. No picture scrolls (at the edge of the window
a scrolling drawing tears into long lines); only the rain beams do. The lists (LISTS) are feathers, wings, wires, weather. The lines that speak
of dying are answered with what outlasts a day: a tree, a ribbon, the sun going round, sleep. One line swears: it gets the parrot and no words.
WORDS: the page is optional and read at runtime. WORDS names a few plain words by digest; pictures and times are the same without. Script lettering
on short words, Futural on the rest. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "BIRDS OF A FEATHER"
ARTIST = "Billie Eilish"
AUDIO = "music/birds-of-a-feather.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "birds-of-a-feather-lyrics.txt"
DURATION = 210.373

BPM = 105.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.372
END = 90                                      # the band stops dead on this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((0, "blue hour"), (10, "first flight"), (18, "chorus 1"), (26, "the confession"), (34, "golden hour"), (42, "verse 2: the aviary"),
            (58, "two beams"), (66, "chorus 2: RAINBOW"), (74, "long ago"), (82, "evening"))
FLIGHT = 10                                   # lands out of a dark lead inside its own frame: the line before it is too close for a blackout cue
DROPS = (18, 26, 34, 66, 74)
PEAK, PEAK_END = 66, 74
_seeded = random.Random("birds of a feather")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # the drops with a haze sweep between the pictures: 26 and 74
BUILTINS = {40: ("prog:animation_a:10", 2.0), 49.5: ("prog:animation_a:5", 1.5)}       # a parrot in flight, a parrot: bars each
CREDIT = "BILLIE EILISH"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# (one bird, the other, the feather and whatever else is light)
DAWN, SKY, PAIR, GOLDEN, LEAFY = ("blue", "cyan", "white"), ("cyan", "white", "white"), ("cyan", "green", "white"), ("yellow", "white", "red"), ("green", "cyan", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 0.1),
          (1, 2.0), (3, 2.0), (5, 2.0), (7, 2.0), (9, 2.0), (11, 2.0), (13, 1.9), (15, 2.0),
          (18, 0.6), (20, 1.1), (22, 1.0), (23, 3.05),
          (26, 1.1), (28, 1.2), (30, 1.1),
          (32, 3.55), (35, 1.15), (37, 1.15), (39, 1.1),
          (41, 2.0), (43, 2.0), (45, 2.1), (47, 2.05), (49, 2.0), (51, 2.05), (53, 2.1), (55, 2.05),
          (58, 1.05), (60, 1.15), (62, 1.15), (65, 0.6),
          (66, 0.6), (68, 1.1), (70, 1.0), (71, 3.05),
          (74, 1.2), (76, 2.1), (78, 1.6))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {1: (-1, "39be15289c79"), 6: (3, "9cdc6c47aa19"), 9: (7, "0c24734d7bf5"), 12: (3, "2070f725ff1c"), 14: (-1, "187897ce0afc"), 35: (3, "2070f725ff1c")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text(encoding="utf-8") if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [line.strip() for line in (lyrics_source() if lyrics is None else lyrics).splitlines() if line.strip() and not line.startswith("[")]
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
    rows = [f"  {s.role:8} {int(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its mate or its light, 2 the feather --------

_arc, _all = icons.arc, icons.arrange


def _curve(knots: list, eps: float = 1.6) -> list:
    """A smooth line through its knots (Catmull-Rom), with only the points it needs to look smooth."""
    pts = [knots[0], *knots, knots[-1]]
    fine = []
    for p0, p1, p2, p3 in zip(pts, pts[1:], pts[2:], pts[3:]):
        for j in range(8):
            t = j / 8
            fine.append([0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
                         for a, b, c, d in zip(p0, p1, p2, p3)])
    fine.append(list(knots[-1]))
    return _thin(fine, eps)


def _thin(line: list, eps: float) -> list:
    """Ramer-Douglas-Peucker: drop every point the eye would not miss."""
    if len(line) < 3:
        return line
    (ax, ay), (bx, by) = line[0], line[-1]
    span = math.hypot(bx - ax, by - ay)
    off = [abs((by - ay) * (x - ax) - (bx - ax) * (y - ay)) / span if span > 1e-6 else math.hypot(x - ax, y - ay) for x, y in line]
    k = max(range(len(line)), key=off.__getitem__)
    return [line[0], line[-1]] if off[k] <= eps else _thin(line[:k + 1], eps)[:-1] + _thin(line[k:], eps)


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _love(x: float, y: float, r: float, n: int = 12) -> list:
    """A heart of half-width r, as one stroke of about n points: round shoulders, a sharp foot."""
    if n > 14:
        return [[x + r / 90 * a, y + r / 90 * b] for a, b in icons._heart_outline(n)]
    side = [[0, -96], [-52, -44], [-88, 2], [-88, 44], [-62, 74], [-28, 70], [0, 40]]
    if n < 12:
        side = [[0, -96], [-60, -34], [-90, 24], [-62, 72], [-24, 68], [0, 40]]
    if n < 9:
        side = [[0, -96], [-88, 10], [-68, 70], [-26, 70], [0, 38]]
    return [[x + r / 90 * a, y + r / 90 * b] for a, b in side + [[-a, b] for a, b in reversed(side[:-1])]]


def _as(role: int, parts: list) -> list:
    """The same strokes, every one of them in one role: the mate, or somebody in the flock."""
    return [(role, s) for _, s in parts]


def _perched(role: int = 0, wing: bool = True, lean: float = 0, legs: bool = True, eps: float = 2.2) -> list:
    """A small round bird on its feet, side on, looking right."""
    body = _curve([[60, 40], [40, 64], [14, 62], [-6, 40], [-34, 14], [-90, -30]], eps) + _curve([[-78, -46], [-40, -34], [0, -46], [38, -24], [52, 12], [50, 30]], eps)
    out = [(role, [[78, 30], *body, [78, 30]])]
    if wing:
        out.append((role, _curve([[18, 14], [-4, -18], [-52, -20], [-26, 6], [4, 22]], eps)))
    out = _all(out, turn=lean)
    return out + ([(role, [[4, -44], [4, -70]]), (role, [[20, -40], [20, -70]])] if legs else [])


def _soaring(k: int = 0, role: int = 0, eps: float = 2.4) -> list:
    """The same bird in the air, flying right: 0 wings up, 1 level, 2 pulled down."""
    body = [[96, 8], *_curve([[76, 20], [56, 20], [30, 6], [-20, 4], [-92, 14]], eps), *_curve([[-88, -8], [-30, -18], [30, -20], [70, -6], [82, 2]], eps), [96, 8]]
    tip = ((-30, 96), (-58, 52), (-40, -88))[k % 3]
    lead = ((40, 62), (22, 48), (34, -50))[k % 3]
    wing = _curve([[36, 6 if k % 3 < 2 else -18], lead, tip], eps) + _curve([tip, (tip[0] + 4, tip[1] * 0.45), [-20, 4 if k % 3 < 2 else -18]], eps)[1:]
    return [(role, body), (role, wing)]


def _gull(x: float, y: float, r: float, up: float = 0.55) -> list:
    """A bird far off: two arcs. `up`: how high the wings are (negative: pulled down)."""
    return [[x - r, y + r * up * 0.55], [x - r * 0.55, y + r * up], [x, y], [x + r * 0.55, y + r * up], [x + r, y + r * up * 0.55]]


def _plume(k: int = 0) -> list:
    """THE FEATHER: 0 bowed one way, 1 the other (it falls in halves of a swing), 2 lying flat, settled."""
    bow = (1, -1, 0.7)[k % 3]
    spine = lambda t: (bow * 30 * (1 - (2 * t - 1) ** 2) - bow * 15, -98 + 196 * t)
    edge = lambda side, t, w: [spine(t)[0] + side * w, spine(t)[1] + 6]
    left = [spine(0.24), edge(-1, 0.3, 17), edge(-1, 0.46, 25), edge(-1, 0.52, 8), edge(-1, 0.56, 27), edge(-1, 0.72, 27), edge(-1, 0.88, 16), spine(1)]
    right = [spine(1), edge(1, 0.86, 17), edge(1, 0.7, 26), edge(1, 0.66, 9), edge(1, 0.6, 28), edge(1, 0.42, 25), edge(1, 0.32, 16), spine(0.24)]
    out = [(0, [list(q) for q in left + right[1:]]), (1, [list(spine(t)) for t in (0, 0.25, 0.5, 0.75, 0.94)])]
    out += [(1, [list(spine(t)), edge(side, t + 0.1, 17)]) for side, t in ((-1, 0.34), (1, 0.46), (-1, 0.62), (1, 0.74))]
    return _all(out, turn=(-16, 16, 84)[k % 3])


def _wire(k: int = 0) -> list:
    """A wire between two poles: 0 nobody, 1 one bird at the far end, 2 a second one, a polite way off, 3 side by side with their heads touching."""
    sag = [(2 if k else 0, _curve([[-100, -20], [-50, -32], [0, -36], [50, -32], [100, -20]], 1))]
    she, he = _all(_perched(0, eps=3), scale=0.46), _as(1, _all(_perched(0, eps=3), scale=0.46, sx=-1))
    if k % 4 == 0:
        return sag + [(1, _gull(x, y, 16)) for x, y in ((-40, 50), (6, 66), (44, 40))]
    if k % 4 == 1:
        return sag + _all(she, dx=-56, dy=-1)
    if k % 4 == 2:
        return sag + _all(she, dx=-62, dy=1) + _all(he, dx=62, dy=1)
    return sag + _all(she, dx=-36, dy=-4) + _all(he, dx=36, dy=-4) + [(2, _love(0, 62, 22, 8))]


def _beaks(k: int = 0) -> list:
    """The two of them, beak to beak: 0 not quite, 1 touching, 2 touching, with a heart over them."""
    gap = (20, 0, 0)[k % 3]
    she = _all(_perched(0, legs=False, eps=2.6), scale=0.62, dx=-50 - gap / 2, dy=-14)
    he = _as(1, _all(_perched(0, legs=False, eps=2.6), scale=0.62, sx=-1, dx=50 + gap / 2, dy=-14))
    return she + he + ([(2, _love(0, 62, 30, 10))] if k % 3 == 2 else [])


def _side_by_side(k: int = 0) -> list:
    """The two in the air, one a wing's length behind the other: they beat in turn."""
    return _all(_soaring((0, 2, 1)[k % 3], 0, 3), scale=0.62, dx=34, dy=34) + _all(_soaring((2, 0, 1)[k % 3], 1, 3), scale=0.62, dx=-36, dy=-36)


def _skein(k: int = 0) -> list:
    """Seven of them in a V; wings up, then down."""
    up = (0.75, -0.55)[k % 2]
    return [(i % 2 if i else 2, _gull(x, y, r, up if i % 2 else -up * 0.8)) for i, (x, y, r) in
            enumerate(((70, 0, 24), (30, 32, 21), (30, -32, 21), (-12, 60, 19), (-12, -60, 19), (-56, 86, 17), (-56, -86, 17)))]


def _family_tree(k: int = 0) -> list:
    """Years going by: 0 a sapling, 1 a young tree, 2 an old one with a heart cut in the trunk."""
    if k % 3 == 0:
        return [(0, _curve([[0, -90], [3, -50], [-2, -10]], 1)), (1, _curve([[-2, -10], [-34, 4], [-40, 30], [-12, 20], [-2, -10]], 2)), (1, _curve([[-2, -10], [26, 8], [34, 40], [6, 24], [-2, -10]], 2)), (0, [[-70, -90], [70, -90]])]
    crown = [[-20, -14], [-62, -22], [-88, 10], [-70, 44], [-44, 76], [0, 92], [44, 76], [72, 46], [88, 10], [62, -22], [20, -14]]
    w = (9, 20)[k % 3 - 1]
    scale = (0.72, 1)[k % 3 - 1]
    out = [(1, _curve([[x * scale, y * scale - (0 if k % 3 == 2 else 8)] for x, y in crown], 2.4)), (0, _curve([[-w - 14, -92], [-w, -70], [-w, -16]], 1.5)), (0, _curve([[w + 14, -92], [w, -70], [w, -16]], 1.5)), (0, [[-90, -92], [90, -92]])]
    return out + ([(2, _love(0, -48, 13, 8)), (1, _arc(-30, 34, 20, 16, 200, 20, 4)), (1, _arc(30, 34, 20, 16, 160, 340, 4))] if k % 3 == 2 else [])


def _garland(k: int = 0) -> list:
    """The two carrying one ribbon between their beaks: 0 low, 1 higher, a heart hung on it."""
    y = (-6, 22)[k % 2]
    she = _all(_soaring((0, 2)[k % 2], 0, 3.4), scale=0.46, dx=-56, dy=y)
    he = _as(1, _all(_soaring((2, 0)[k % 2], 0, 3.4), scale=0.46, sx=-1, dx=56, dy=y))
    return she + he + [(2, _curve([[-12, y + 4], [-10, y - 34], [0, y - 48], [10, y - 34], [12, y + 4]], 1.5))] + ([(2, _love(0, y - 66, 20, 8))] if k % 2 else [])


def _the_one(k: int = 0) -> list:
    """A row of small birds, all alike; on the second step one has a ring of light round it."""
    birds = [(1 if x == 0 else 0, s) for x in (-70, 0, 70) for _, s in _all(_perched(0, wing=False, legs=False, eps=5), scale=0.36, dx=x + 2, dy=0)]
    return birds + [(0, [[-100, -17], [100, -17]])] + ([(2, _arc(0, 4, 36, 42, 90, 450, 12)), *[(2, _ray(0, 4, d, 52, 72)) for d in (30, 60, 90, 120, 150)]] if k % 2 else [])


def _puffed(k: int = 0) -> list:
    """A bird puffed up against the cold: 0 on its own, a ball, 1 shivering, 2 its mate up against it."""
    ball = lambda role, r: [(role, [*_arc(0, 0, r, r * 0.94, 18, 354, 12), [r * 1.26, 7], [r * 0.95, r * 0.29]]), (role, _arc(r * 0.5, r * 0.36, 5, 6, 90, 450, 4)),
                            (role, _curve([[r * 0.1, r * 0.1], [-r * 0.1, -r * 0.42], [-r * 0.62, -r * 0.3], [-r * 0.4, r * 0.05]], 2)), (role, [[-6, -r * 0.94], [-6, -r * 1.2]]), (role, [[12, -r * 0.94], [12, -r * 1.2]])]
    if k % 3 == 0:
        return _all(ball(0, 74), dy=8)
    if k % 3 == 1:
        return _all(ball(0, 68), dy=8, turn=6) + [(1, _curve([[s * 88, 60], [s * 98, 40], [s * 88, 20], [s * 98, 0]], 1.5)) for s in (-1, 1)]
    return _all(ball(0, 42), dx=-54, dy=-10) + _as(1, _all(ball(1, 42), dx=54, dy=-10, sx=-1)) + [(2, _love(0, 62, 22, 8))]


def _nest(k: int = 0) -> list:
    """A nest in a fork: 0 empty, 1 two eggs, 2 the two of them in it."""
    bowl = [(2, _curve([[-74, -14], [-58, -58], [0, -76], [58, -58], [74, -14]], 2)), (2, [[-74, -14], [-36, -26], [0, -12], [36, -26], [74, -14]]), (2, [[-60, -38], [-10, -50], [30, -36], [64, -44]]), (2, [[-100, -92], [-30, -72]]), (2, [[100, -92], [30, -72]])]
    if k % 3 == 1:
        return bowl + [(0, _arc(-22, 6, 20, 26, -40, 220, 7)), (1, _arc(24, 6, 20, 26, -40, 220, 7))]
    if k % 3 == 2:
        bird = lambda role, s: [(role, [[s * x, y] for x, y in ([4, 38], *_curve([[14, 52], [32, 62], [52, 48], [58, 20], [56, -16]], 2.4))]), (role, [[s * 4, 38], [s * 16, 30], [s * 12, -14]]), (role, _arc(s * 32, 42, 4, 5, 90, 450, 4))]
        return bowl[:3] + bird(0, -1) + bird(1, 1) + [(2, _love(0, 82, 15, 8))]
    return bowl


def _under_leaf(k: int = 0) -> list:
    """Rain, and the two of them under one leaf: 0 it starts, 1 it pours."""
    leaf = [(1, _curve([[-92, 22], [-50, 62], [10, 74], [66, 48], [94, 10]], 2) + _curve([[94, 10], [40, 22], [-20, 26], [-92, 22]], 2)[1:]), (1, _curve([[94, 10], [30, 42], [-40, 48]], 2))]
    pair = _all(_perched(0, legs=False, eps=4), scale=0.4, dx=-30, dy=-32) + _as(2, _all(_perched(0, legs=False, eps=4), scale=0.4, sx=-1, dx=32, dy=-32))
    d = (0, -14)[k % 2]
    return leaf + pair + [(1, [[x, y + d], [x - 5, y + d - 18]]) for x, y in ((-94, 98), (-56, 92), (-14, 100), (30, 96), (72, 86), (-98, -10), (98, -16))]


def _loop(k: int = 0) -> list:
    """The way they fly, with no end to it: a figure of eight on its side and a bird on each wing of it; they have moved on at the second step."""
    path = [(2, _thin([[96 * math.cos(t) / (1 + math.sin(t) ** 2), 150 * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2)] for t in (math.tau * i / 48 for i in range(49))], 1.6))]
    x = (-52, 52)[k % 2]
    return path + [(0, _gull(x, 0, 25, 0.8)), (1, _gull(-x, 0, 25, -0.7))]


def _wet_eye(k: int = 0) -> list:
    """An eye with feathers for lashes: 0 a tear gathering, 1 it falls, 2 a feather wipes it away."""
    out = [(0, icons._almond(90, 48, 6)), (0, _arc(0, 2, 24, 26, 90, 450, 8)), *[(0, _curve([[x, y], [x * 1.12, y + 14], [x * 1.36, y + 24]], 1.5)) for x, y in ((-56, 38), (0, 50), (56, 38))]]
    drop = lambda x, y, r: (1, [[x, y + r * 1.8], *_arc(x, y, r, r, 40, -220, 7), [x, y + r * 1.8]])
    if k % 3 == 2:
        return out + _as(1, _all(_plume(0), scale=0.5, turn=-60, dx=44, dy=-52))
    return out + ([drop(34, -58, 11)] if k % 3 == 0 else [drop(34, -82, 13), drop(-30, -62, 8)])


def _hearts(k: int = 0) -> list:
    """One heart, a second round it, a third round both."""
    return [(i % 2, _love(0, 0, r, n)) for i, (r, n) in enumerate(((28, 12), (60, 16), (96, 18))[:k % 3 + 1])]


def _feather_glass(k: int = 0) -> list:
    """An hourglass with a feather in it instead of sand: 0 it is still up there, 1 in the neck, 2 come to rest."""
    glass = [(0, [[-52, 92], [52, 92]]), (0, [[-52, -92], [52, -92]]), *[(0, _curve([[s * 44, 92], [s * 42, 52], [s * 7, 4], [s * 7, -4], [s * 42, -52], [s * 44, -92]], 1.8)) for s in (-1, 1)]]
    small = ((0.34, 20, 0, 52), (0.3, 4, 0, -4), (0.36, 82, 0, -76))[k % 3]
    return glass + _as(1, _all(_plume(0)[:2], scale=small[0], turn=small[1], dx=small[2], dy=small[3]))


def _daylight(k: int = 0) -> list:
    """One whole day over the sea: 0 the sun half up, 1 high, 2 half down, two birds going home across it."""
    y, half = ((-30, True), (34, False), (-30, True))[k % 3]
    disc = _arc(0, y, 50, 50, 0, 180, 9) if half else _arc(0, y, 40, 40, 90, 450, 10)
    rays = [(1, _ray(0, y, d, 62 if half else 50, (92, 66, 80)[k % 3])) for d in ((20, 55, 90, 125, 160) if half else range(0, 360, 45))]
    sea = [(0, [[-98, -30], [98, -30]])] if half else [(0, [[-98, -58], [98, -58]])]
    waves = [(1, [[x - 24, yy], [x - 8, yy + 7], [x + 8, yy], [x + 24, yy + 7]]) for x, yy in ((-46, -56 - 20 * (not half)), (30, -74))]
    return [(1, disc)] + rays + sea + waves + ([(0, _gull(-50, 66, 20)), (0, _gull(-16, 84, 16))] if k % 3 == 2 else [])


def _moonroost(k: int = 0) -> list:
    """The two of them asleep in the curve of the moon: 0 with stars, 1 the stars have moved, 2 a feather comes loose."""
    moon = [(2, _curve([[24, 92], [-46, 78], [-88, 12], [-62, -64], [6, -94], [70, -66]], 2.4) + _curve([[70, -66], [14, -52], [-30, -16], [-30, 40], [24, 92]], 2.4)[1:])]
    pair = _all(_perched(0, wing=False, legs=False, eps=4), scale=0.3, dx=0, dy=-26) + _as(1, _all(_perched(0, wing=False, legs=False, eps=4), scale=0.3, sx=-1, dx=42, dy=-28))
    star = lambda x, y, r: (2, [[x, y + r], [x + r * 0.3, y], [x, y - r], [x - r * 0.3, y], [x, y + r]])
    if k % 3 == 2:
        return moon + pair + _as(2, _all(_plume(1)[:2], scale=0.3, turn=30, dx=74, dy=34))
    return moon + pair + [star(x, y, r) for x, y, r in (((64, 62, 14), (92, 20, 9), (32, 34, 9)), ((70, 74, 9), (88, 30, 14), (40, 44, 11)))[k % 2]]


def _bright_eye(k: int = 0) -> list:
    """An eye with the sun in it: 0 wide open, 1 half shut, still shining, 2 shut, only the lashes."""
    if k % 3 == 2:
        return [(0, _arc(0, 20, 88, 50, 200, 340, 8)), *[(1, _ray(0, 20, d, 68 if d != 270 else 60, 96)) for d in (215, 243, 270, 297, 325)]]
    lid = (50, 26)[k % 3]
    return [(0, icons._almond(74, lid, 6)), (1, _arc(0, 0, min(22, lid), min(22, lid), 90, 450, 8)), *[(1, _ray(0, 0, d, r, 98)) for d, r in ((90, lid + 14), (50, lid + 22), (130, lid + 22), (18, 84), (162, 84), (270, lid + 10), (310, lid + 22), (230, lid + 22))]]


def _field_glasses(k: int = 0) -> list:
    """What you see through a pair of field glasses: 0 one bird in one lens, 1 one in each."""
    lens = [(0, _arc(s * 48, 0, 50, 50, 90 - s * 40, 90 - s * 40 + s * 360, 14)) for s in (-1, 1)] + [(0, _curve([[-14, 36], [0, 44], [14, 36]], 1)), (0, [[-84, 38], [-74, 62], [-30, 62], [-22, 46]]), (0, [[84, 38], [74, 62], [30, 62], [22, 46]])]
    she = _all(_perched(1, wing=False, legs=False, eps=5), scale=0.36, dx=-50, dy=-4)
    return lens + she + (_as(2, _all(_perched(1, wing=False, legs=False, eps=5), scale=0.36, sx=-1, dx=50, dy=-4)) if k % 2 else [])


def _peacock(k: int = 0) -> list:
    """A peacock: 0 its tail shut behind it, 1 half open, 2 the whole fan, an eye on every feather."""
    body = [(0, _curve([[-16, -88], [-24, -56], [-10, -26], [-8, 8], [0, 24], [8, 8], [10, -26], [24, -56], [16, -88]], 2)), (0, [[-5, 14], [0, 4], [5, 14]]), *[(0, [[0, 24], [x, 40]]) for x in (-8, 0, 8)]]
    if k % 3 == 0:
        return _all(body, dx=40) + [(1, _curve([[24, -50], [-30, -62], [-98, -84]], 2)), (1, _curve([[30, -66], [-30, -80], [-98, -84]], 2)), (1, _arc(-70, -76, 8, 5, 90, 450, 4))]
    angles = (50, 70, 90, 110, 130) if k % 3 == 1 else (6, 34, 62, 90, 118, 146, 174)
    fan = []
    for d in angles:
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
        at = lambda r, w: [c * r - s * w, -50 + s * r + c * w]
        fan += [(1, [at(38, 0), at(112, 17), at(138, 10), at(148, 0), at(138, -10), at(112, -17), at(38, 0)]), (2, [at(118, 0), at(128, 6), at(138, 0), at(128, -6), at(118, 0)])]
    return _all(fan, scale=0.94) + _all(body, scale=0.8, dy=-14)


def _owl(k: int = 0) -> list:
    """An owl: 0 taking it in, 1 eyes like saucers, 2 a slow blink."""
    head = [[-58, 92], [-40, 70], [0, 62], [40, 70], [58, 92], [66, 40], [62, -20], [40, -76], [0, -90], [-40, -76], [-62, -20], [-66, 40], [-58, 92]]
    out = [(0, head), (1, [[-8, 22], [0, 6], [8, 22]]), *[(0, [[x - 11, y + 5], [x, y - 7], [x + 11, y + 5]]) for x, y in ((-20, -34), (20, -34), (0, -52))]]
    r = (17, 26, 20)[k % 3]
    for x in (-29, 29):
        out += [(1, _arc(x, 34, r, r, 180, 360, 5))] if k % 3 == 2 else [(1, _arc(x, 34, r, r, 90, 450, 8)), (1, _arc(x, 34, (7, 4)[k % 3], (7, 4)[k % 3], 90, 450, 4))]
    return out


def _heart_jar(k: int = 0) -> list:
    """A jar for keeping them in: 0 the first heart falls in, 1 three, 2 it is full and the lid will not go on."""
    jar = [(0, _curve([[-34, 56], [-56, 40], [-60, 0], [-58, -80], [-40, -92], [40, -92], [58, -80], [60, 0], [56, 40], [34, 56]], 2)), (0, [[-38, 56], [38, 56]])]
    at = ((0, 86, 14),), ((0, 90, 13), (-22, -62, 19), (24, -66, 17)), ((-26, -66, 19), (24, -68, 18), (0, -28, 19), (-30, 14, 16), (32, 16, 16), (4, 82, 17))
    return jar + [(1 if i % 2 == 0 else 2, _love(x, y, r, 8)) for i, (x, y, r) in enumerate(at[k % 3])]


def _party_bird(k: int = 0) -> list:
    """A bird in a paper hat, being funny: 0 deadpan, 1 a blower and confetti."""
    out = _all(_perched(0, eps=2.6), scale=0.92, dx=-10, dy=-16) + [(1, [[-6, 38], [14, 92], [36, 40]]), (1, [[4, 58], [28, 58]])]
    if k % 2:
        return out + [(1, _curve([[62, 12], [84, 16], [98, 26], [96, 38], [86, 36]], 1.5)), *[(2, [[x, y], [x + 8, y + 8]]) for x, y in ((62, 70), (84, 60), (-44, 74), (-70, 50), (56, 92))]]
    return out + [(2, _arc(22, 24, 4, 5, 90, 450, 4))]


def _ostrich(k: int = 0) -> list:
    """An ostrich: 0 head in the sand, 1 up again, looking the other way."""
    body = [(0, _curve([[24, 34], [-20, 46], [-62, 26], [-60, -4], [-16, -16], [28, -2], [24, 34]], 2.4)), (1, _curve([[-58, 28], [-88, 40], [-96, 18], [-84, 16], [-92, -4], [-62, -2]], 2.4)), (0, [[-26, -16], [-20, -54], [-26, -90], [-10, -90]]), (0, [[0, -12], [8, -54], [2, -90], [18, -90]])]
    if k % 2 == 0:
        return body + [(0, _curve([[24, 26], [60, 14], [72, -40], [70, -88]], 2)), (0, _curve([[28, 4], [48, -10], [56, -50], [54, -88]], 2)), (2, [[36, -90], [46, -78], [54, -86], [62, -76], [72, -86], [82, -78], [94, -90]]), (2, [[-98, -92], [36, -92]])]
    return body + [(0, _curve([[24, 30], [44, 44], [44, 76], [52, 92], [66, 90], [72, 78]], 2)), (0, [[72, 78], [96, 72], [70, 70]]), (0, _curve([[70, 70], [58, 66], [56, 36], [28, 2]], 2)), (1, _arc(61, 80, 4, 4, 90, 450, 4)), (2, [[-98, -92], [98, -92]])]


def _goose(k: int = 0) -> list:
    """A silly goose: 0 about to say something, 1 saying it."""
    out = [(0, _curve([[30, 60], [24, 82], [2, 88], [-14, 70], [-8, 36], [-20, 10], [-60, 6], [-98, 24]], 2.2) + _curve([[-90, -8], [-60, -46], [-8, -56], [34, -38], [38, -2], [16, 28], [14, 50]], 2.2)),
           (0, _curve([[4, -10], [-30, -30], [-66, -12], [-30, 0], [4, -10]], 2.4)), (0, _arc(8, 72, 4, 5, 90, 450, 4)), (1, [[-14, -56], [-14, -88], [2, -92]]), (1, [[8, -54], [8, -88], [24, -92]])]
    if k % 2:
        return out + [(1, [[28, 72], [60, 84], [34, 64], [58, 44], [16, 52]]), *[(2, _ray(52, 64, d, 30, 46)) for d in (-28, 0, 28)]]
    return out + [(1, [[30, 70], [62, 60], [16, 52]])]


def _bow(k: int = 0) -> list:
    """A cloud with the sun behind it, and what comes of the two: 0 rain, 1 the bow comes out, 2 the whole bow and the two flying over it."""
    cloud = [(0, _curve([[-34, -6], [-54, 10], [-34, 28], [-14, 24], [2, 42], [30, 36], [38, 18], [56, 8], [40, -8], [-34, -6]], 2.2))]
    if k % 3 == 0:
        return _all(cloud, scale=1.5, dy=20) + [(1, [[x, -8], [x - 10, -56]]) for x in (-50, -18, 14, 46)]
    bow = [(1 + i % 2, _arc(0, -70, r, r * 1.2, 180, 0, 12)) for i, r in enumerate((92, 76, 60))]
    if k % 3 == 1:
        return bow + _all(cloud, scale=0.7, dx=-70, dy=-62)
    return bow + [(0, [[s * 98, -88], [s * 104, -70], [s * 86, -56], [s * 66, -60], [s * 52, -76], [s * 58, -88], [s * 98, -88]]) for s in (-1, 1)] + [(0, _gull(-26, 76, 20)), (0, _gull(20, 86, 20))]


def _longnecks(k: int = 0) -> list:
    """Two of their great-great-grandparents, long-necked and a long time ago: 0 meeting, 1 their necks make a heart."""
    if k % 2 == 0:
        half = [(0, _curve([[14, 62], [24, 76], [40, 70], [44, 30], [54, 4], [70, 6], [84, -16], [100, -58]], 2)), (0, _curve([[14, 62], [32, 58], [34, 10], [38, -34]], 2)), (0, [[38, -34], [38, -64], [49, -64], [52, -44], [68, -44], [70, -64], [81, -64], [84, -18]])]
    else:
        half = [(0, _curve([[3, 34], [6, 54], [22, 74], [46, 68], [54, 42], [50, 12], [64, 6], [80, -8], [100, -58]], 2)), (0, _curve([[3, 34], [16, 36], [24, 52], [36, 46], [32, 20], [4, -26]], 2)), (0, [[32, -8], [38, -64], [49, -64], [52, -44], [68, -44], [70, -64], [81, -64], [82, -14]])]
    return half + _as(1, _all(half, sx=-1)) + [(2, [[-98, -66], [98, -66]])]


def _love_eyes(k: int = 0) -> list:
    """A pair of eyes with a heart in each: 0 wide, 1 the hearts bigger, 2 one of them winks."""
    out = []
    for i, x in enumerate((-50, 50)):
        if k % 3 == 2 and i:
            out += [(0, _arc(x, 6, 42, 28, 200, 340, 6)), *[(0, _ray(x, 6, d, 38, 54)) for d in (225, 270, 315)]]
        else:
            out += [(0, _arc(x, 0, 45, (46, 56, 50)[k % 3], 90, 450, 12)), (1, _love(x, 0, (20, 32, 26)[k % 3], 12))]
    return out


def _swans(k: int = 0) -> list:
    """Two swans: 0 breast to breast, their necks a heart, 1 the same, wings lifted."""
    half = [(0, _curve([[4, -4], [10, 20], [2, 34], [10, 58], [32, 62], [46, 40], [36, 10], [16, -20], [14, -48], [40, -64], [84, -58], [98, -30]], 2)), (0, [[4, -4], [2, 14], [2, 34]])]
    wing = _curve([[98, -30], [70, -22], [44, -28], [30, -44]], 2) if k % 2 == 0 else _curve([[98, -30], [96, 6], [84, 34], [62, 4], [34, -36]], 2)
    half.append((0, wing))
    return half + _as(1, _all(half, sx=-1)) + [(2, _curve([[-96, -76], [-50, -82], [0, -76], [50, -82], [96, -76]], 1.5))]


def _hatch(k: int = 0) -> list:
    """An egg: 0 a crack in it, 1 a chick looks out, astonished."""
    if k % 2 == 0:
        return [(0, _curve([[0, 94], [-44, 56], [-62, -8], [-44, -68], [0, -90], [44, -68], [62, -8], [44, 56], [0, 94]], 2)), (1, [[-58, 14], [-34, 0], [-16, 20], [4, -2], [24, 18], [40, 2], [59, 14]])]
    shell = [(0, [[-64, -18], [-44, -32], [-24, -12], [0, -34], [24, -12], [44, -32], [64, -18], *_curve([[56, -54], [34, -84], [0, -94], [-34, -84], [-56, -54]], 2.4), [-64, -18]])]
    chick = [(1, _arc(0, 16, 42, 42, 230, -50, 11)), (1, _arc(-16, 26, 9, 11, 90, 450, 6)), (1, _arc(16, 26, 9, 11, 90, 450, 6)), (2, [[-9, 8], [0, 14], [9, 8], [0, -6], [-9, 8]])]
    return shell + chick + _all([(0, [[-44, 0], [-30, 22], [0, 34], [30, 22], [44, 0], [24, -12], [4, 4], [-20, -12], [-44, 0]])], scale=0.7, turn=14, dx=8, dy=74)


MINE = {  # name: (how it is drawn, its steps, the motion that suits it, what it does, energy, tags)
    "plume": (_plume, 3, {8: 165}, "a feather bowing one way, then the other, then lying flat; it twirls as it falls", 2, {"bird", "calm"}),
    "bird_wire": (_wire, 4, {11: 110}, "a wire with nobody on it, one bird, two apart, two side by side", 2, {"bird", "love"}),
    "beak_to_beak": (_beaks, 3, {8: 165}, "two birds beak to beak, then a heart", 3, {"bird", "love"}),
    "two_in_flight": (_side_by_side, 3, {11: 180}, "two birds in flight, beating their wings in turn", 4, {"bird", "love"}),
    "skein": (_skein, 2, {11: 180}, "seven birds flying in a V, wings up, wings down", 4, {"bird"}),
    "heart_tree": (_family_tree, 3, {11: 130}, "a sapling, a young tree, an old tree with a heart cut in it", 2, {"love", "nature"}),
    "garland": (_garland, 2, {11: 150}, "two birds carrying one ribbon, a heart hung on it", 3, {"bird", "love"}),
    "the_one_bird": (_the_one, 2, {11: 120}, "a row of birds; one gets a ring of light", 2, {"bird", "love"}),
    "puffed_bird": (_puffed, 3, {11: 150}, "a bird puffed up in the cold, shivering, then its mate beside it", 2, {"bird", "love"}),
    "nest": (_nest, 3, {11: 120}, "an empty nest, two eggs, two birds", 2, {"bird", "love", "nature"}),
    "under_a_leaf": (_under_leaf, 2, {11: 150}, "two birds sheltering from the rain under one leaf", 3, {"bird", "love", "weather"}),
    "endless_flight": (_loop, 2, {8: 170}, "two birds flying a figure of eight that has no end", 3, {"bird", "love"}),
    "wet_eye": (_wet_eye, 3, {11: 150}, "an eye, a tear that falls, a feather that wipes it", 2, {"feeling"}),
    "nested_hearts": (_hearts, 3, {8: 170}, "one heart, two, three, each round the last", 3, {"love"}),
    "feather_glass": (_feather_glass, 3, {8: 165}, "a feather falling through an hourglass", 2, {"time"}),
    "whole_day": (_daylight, 3, {11: 150}, "the sun coming up, high, going down behind two birds", 3, {"sun", "nature"}),
    "moon_roost": (_moonroost, 3, {11: 110}, "two birds asleep in the crescent of the moon", 1, {"bird", "love", "calm"}),
    "bright_eye": (_bright_eye, 3, {11: 140}, "an eye full of light, half shut, shut", 3, {"feeling"}),
    "field_glasses": (_field_glasses, 2, {11: 120}, "a bird in one lens of the field glasses, then one in each", 2, {"bird"}),
    "owl": (_owl, 3, {11: 120}, "an owl listening, astonished, blinking", 3, {"bird"}),
    "heart_jar": (_heart_jar, 3, {11: 130}, "a jar filling up with hearts", 2, {"love"}),
    "party_bird": (_party_bird, 2, {11: 160}, "a bird in a paper hat; a blower and confetti", 3, {"bird", "party"}),
    "ostrich": (_ostrich, 2, {11: 130}, "an ostrich with its head in the sand, then up", 3, {"bird"}),
    "goose": (_goose, 2, {11: 160}, "a goose, then a goose honking", 3, {"bird"}),
    "rain_and_bow": (_bow, 3, {11: 130}, "a rain cloud, a rainbow, two birds over it", 3, {"weather"}),
    "longnecks": (_longnecks, 2, {11: 130}, "two long-necked dinosaurs; their necks make a heart", 3, {"love", "animal"}),
    "love_eyes": (_love_eyes, 3, {11: 140}, "eyes with hearts in them; one winks", 3, {"love", "feeling"}),
    "swans": (_swans, 2, {11: 120}, "two swans, their necks a heart, wings down and up", 2, {"bird", "love"}),
    "hatch": (_hatch, 2, {11: 170}, "an egg cracks and a chick looks out", 3, {"bird"}),
}


def register() -> None:
    icons.add({name: icons.Icon(draw, steps, motion_, note) for name, (draw, steps, motion_, note, _, _) in MINE.items()},
              {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


register()


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def wings(n: int, colors: tuple, spread: float = 1.0, rise: float = 0) -> list[list[int]]:
    """THE MOTIF: a pair of wings, n long feathers a side, each one a beam that bends at the wrist. `spread` folds them (0.3) or opens them (1).
    Turned about the level axis (cnf 7) they beat."""
    out = []
    for i in range(n):
        d = 74 - (78 * i / max(1, n - 1) if n > 1 else 34)
        d = 74 - (74 - d) * spread
        long = 330 - 14 * abs(i - n * 0.35)
        for s in (-1, 1):
            at = lambda r, deg: [s * (14 + r * math.cos(math.radians(deg))), -70 + rise + r * math.sin(math.radians(deg))]
            tip = at(long, d - 9)
            k = min(1.0, 326 / max(abs(tip[0]), abs(tip[1])))
            out += _lines([[[s * 14, -70 + rise], at(long * 0.55, d + 5), [tip[0] * k, tip[1] * k]]], colors[i % len(colors)])
    return out


def through(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """The same drawing, its line running through the colours from one end to the other."""
    n = -(-len(points) // len(colors))
    return [[x, y, art.COLORS[colors[i // n]] if c else 0, e] for i, (x, y, c, e) in enumerate(points)]


def the_title(k: int, room: int) -> tuple[list[list[int]], str]:
    """The title, another way each time it is printed: (points, how)."""
    if k == 0:
        top = m.lettering("Birds", "Cursive", "cyan", 230, y=95, budget=75, width=300)
        return top + m.lettering("OF A FEATHER", "Futural", "green", 100, y=-150, budget=room - len(top), width=318), "its first word in script, sky blue over green"
    if k == 1:
        top = m.lettering("BIRDS OF", "Futural", "rainbow", 170, y=120, budget=round(room * 0.5), width=320)
        return top + m.lettering("A FEATHER", "Futural", "rainbow", 170, y=-120, budget=room - len(top), width=320, shift=3), "a colour a letter"
    word = m.lettering("BIRDS OF A", "Futural", "white", 105, y=215, budget=round(room * 0.38), width=250) + m.lettering("FEATHER", "Futural", "aqua", 175, y=30, budget=round(room * 0.4), width=320)
    return word + icons.icon("plume", 2, ("cyan", "white"), 170, 0, -205)[:max(0, room - len(word))], "over a feather lying down"


# --- the lists: feathers, wings, wires and weather, a, b = main colour and accent, k = a variation ------------------------------------------

TWO_FEATHERS, PETAL5, HALF, BOWS, LINK, PAIR_RINGS, RING6, RING8, HEART, DAISY, TWISTER = 47, 45, 17, 18, 4, 3, 38, 35, 39, 40, 41
S = m.spec


def one_feather(a, b, k=0):
    """Two curved vanes of light turning round each other."""
    return [S(TWO_FEATHERS, "arcs", color=(a, b)[i % 2], rotate=(150, 158)[k % 2], size=(20, 60, 100, 60)[i], vmove=(140, 0)[k % 2]) for i in range(4)]


def wingbeat(a, b, k=0):
    """Wings up, level, down, level, crossing the room."""
    beat = ((m.VEE, 64), (m.LINE, 64), (m.VEE, 0), (m.LINE, 64))
    return [S(beat[i % 4][0], color=b if i % 4 == 0 else a, rotate=beat[i % 4][1], hmove=(200, 215)[k % 2], vmove=(0, 185)[k % 2]) for i in range(8)]


def plumage(a, b, k=0):
    """A fan of feathers opening from a point: five, then seven."""
    pics = ((PETAL5, m.PETALS), (m.PETALS, DAISY))[k % 2]
    return [S(pics[i // 4], "arcs", color=b if i % 4 == 3 else a, size=(170, 100, 40, 0)[i % 4], rotate=(205, 225)[i % 2], zoom=(0, 180)[i % 2]) for i in range(8)]


def pinions(a, b, k=0):
    """Long narrow feathers spinning, a set of three, five, eight."""
    pics = ((m.BLADES, m.WEDGES, m.STAR8), (m.WEDGES, m.SHARDS, m.BLADES))[k % 2]
    return [S(pics[i % 3], color=(a, b, a)[i % 3], rotate=(214, 236)[i % 2], hmove=(0, 190)[k % 2], zoom=(190, 0)[i % 2]) for i in range(6)]


def wires(a, b, k=0):
    """Telegraph wires going by, two at a time."""
    return [S((m.RAILS, 14)[i % 2], color=b if i % 2 else a, rotate=((64, 60, 4, 0), (150, 32, 170, 64))[k % 2][i % 4], zoom=(200, 220)[i % 2], hmove=(0, 180)[k % 2]) for i in range(8)]


def shower(a, b, k=0):
    """Rain: curtains of short strokes falling, and a ripple where they land."""
    return [S(m.RING, "arcs", color=b, size=(150, 90)[i // 4 % 2], rotate=170, zoom=170) if i % 4 == 3 else S(m.BARS, color=a, vmove=(225, 240)[i % 2], hmove=(0, 165)[k % 2], rotate=(64, 60)[i % 2]) for i in range(8)]


def gust(a, b, k=0):
    """Wind: a swirl throws off a whirl of air."""
    pics = ((m.SWIRL, 235), (TWISTER, 64), (m.IRIS, 230), (m.SWIRL, 250))
    return [S(p, "arcs", color=(a, b)[i % 2], rotate=r, hmove=(0, 220, 0, 190)[i], zoom=(180, 0)[k % 2]) for i, (p, r) in enumerate(pics)]


def wheeling(a, b, k=0):
    """The flock wheeling overhead: rings of them, drifting on both axes."""
    return [S((RING6, RING8, m.FOUR_RINGS)[(i + k) % 3], "arcs", color=(a, b)[i % 2], rotate=(196, 178)[k % 2], hmove=200, vmove=(215, 190)[i % 2], size=(0, 40)[i % 2]) for i in range(6)]


def murmuration(a, b, k=0):
    """Hundreds of them turning at once: a ribbon that folds over itself."""
    return [S((33, 26, 37)[i % 3], "arcs", color=(a, b)[i % 2], rotate=(196, 214, 230)[(i + k) % 3], wave=(215, 235)[i % 2], hmove=(205, 0)[i % 2], vmove=(0, 205)[i % 2]) for i in range(6)]


def hand_in_hand(a, b, k=0):
    """Two rings of light swinging round each other on one string."""
    return [S((LINK, PAIR_RINGS)[i % 2], "arcs", color=(a, b)[i % 2], rotate=(202, 222)[k % 2], size=(0, 50, 90, 50)[i % 4], zoom=(0, 160)[i % 2]) for i in range(4)]


def heartbeat(a, b, k=0):
    """A heart going lub-dub."""
    return [S(HEART, "arcs", color=b if z == 0 else a, size=z, rotate=64, wave=(140, 0)[k % 2], vflip=(0, 165)[k % 2]) for z in (110, 0, 90, 30, 110, 110)]


def sunrise(a, b, k=0):
    """The sun coming up: a low arch, a higher one, rays."""
    return [S(HALF, "arcs", color=a, size=90, rotate=64), S(BOWS, "arcs", color=b, rotate=64),
            S(m.SUN, "arcs", color=a, size=60, rotate=200), S(m.SUN, "arcs", color=b, rotate=216, zoom=190), S(m.STAR12, color=a, rotate=226, zoom=205)]


def far_hills(a, b, k=0):
    """Bows of light one behind another, rolling."""
    return [S((HALF, BOWS)[i % 2], "arcs", color=(a, b)[i % 2], size=(120, 60, 0, 60)[i % 4], rotate=(64, 64, 0, 0)[(i + 2 * k) % 4], hmove=(190, 205)[i % 2], vmove=(180, 0)[k % 2]) for i in range(8)]


LISTS = {f.__name__: f for f in (one_feather, wingbeat, plumage, pinions, wires, shower, gust, wheeling, murmuration, hand_in_hand, heartbeat, sunrise, far_hills)}


def _air(name: str, a: str, b: str) -> tuple[list[list[int]], dict]:
    """Long straight beams and nothing on the wall but their ends: the whole of the breakdown is made of these."""
    seg = m.segs
    if name == "one":           # one of them, alone, looking round the room
        return seg([((-300, -200), (300, 160))], a), {6: 146}
    if name == "rain":          # it rains
        return seg([((x, 320 - abs(x) * 0.4), (x - 30, -120 - abs(x) * 0.5)) for x in (-290, -170, -60, 60, 170, 290)], a), {10: 165}
    if name == "apart":         # the other one, a room away
        return seg([((-320, -300), (-190, 300))], a) + seg([((320, -300), (190, 300))], b), {11: 170}
    if name == "nearer":        # they lean in
        return seg([((-320, -300), (-20, 300))], a) + seg([((320, -300), (20, 300))], b), {8: 152}
    if name == "cross":         # they meet
        return seg([((-300, -260), (300, 260))], a) + seg([((300, -260), (-300, 260))], b), {8: 172}
    if name == "wound":         # they wind round each other
        braid = lambda s: [[40 * i, s * 170 * math.sin(math.tau * i / 8)] for i in range(-8, 9)]
        return _lines([braid(1)], a) + _lines([braid(-1)], b), {7: 165}
    if name == "cone":          # one cone of light, half and half
        return _lines([_arc(0, 0, 300, 300, 0, 180, 14)], a) + _lines([_arc(0, 0, 300, 300, 180, 360, 14)], b), {7: 158, 8: 146}
    raise KeyError(name)


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, 0.75)
        self.lines, self.missed = table, []

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^a-z0-9]", "", words[n].lower()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.encode()).hexdigest()[:12] == digest else None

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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 285, motion_: dict | None = None,
             scheme: str | None = None, **how):
        """A picture on its line; with a `scheme`, the word WORDS allows from that line stands under it when the page is there."""
        said, motion_ = self.said(line) if scheme else None, dict(motion_ or icons.ICONS[name].motion)
        if said is None:
            self.pic(n, beat, what, icons.icon(name, k, colors, size, **how), motion_, line, f"icon:{name}")
            return
        top, room = icons.icon(name, k, colors, size * 0.62, 0, 128), self.room(bar(n, beat))
        low = m.lettering(said, "Cursive" if len(said) < 7 else "Futural", scheme, 210, y=-170, budget=max(12, room - len(top)), width=min(310, 62 * len(said)))
        if len(low) < 0.66 * m.cost(said, "Futural"):
            self.missed.append(f"{where(bar(n, beat))}: no room for the word of line {line} to be legible")
        self.pic(n, beat, f"{what}, and its word", top + low, {11: 120}, line, f"icon:{name}", said)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None):
        """One of LISTS, if it can be sent in time."""
        self.run(n, beat, name, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), LISTS[name](a, b, k), beats)

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, if it can be sent in time."""
        at, last, specs = bar(n, beat), self.last(bar(n, beat)), specs[:14]
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, what, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                self._add(cue, scenes=scenes, look=f"list:{name}")
                return
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
                return
            specs = specs[:-1]                  # the end of the pattern goes, not its rhythm

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        name, bars = BUILTINS[n]
        for cue in get(name).cues(bar(n), hold=bars * BAR):
            self._add(cue, look=name)

    def haze(self, n: float, beat: float, name: str, colors: tuple, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        for cue in self.look(n, f"haze:{name}", beat, 4, colors=colors, **how):
            cue.look = f"haze:{name}"

    def air(self, n: float, beat: float, name: str, what: str, a: str = "blue", b: str = "green", line: int | None = None):
        """Two or three long beams, for the breakdown."""
        points, motion_ = _air(name, a, b)
        self.pic(n, beat, what, points, motion_, line, f"air:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks: the line that ties two ends."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}")

    def wings(self, n: float, beat: float, feathers: int, colors: tuple, motion_: dict | None = None, what: str = "", **how):
        """The motif."""
        self.pic(n, beat, f"WINGS, {feathers} feathers a side{what}", wings(feathers, colors, **how), motion_ or {7: 185}, look="wings")

    def title(self, n: float, beat: float, k: int, line: int | None = None):
        points, how = the_title(k, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, {11: 120}, line, f"title:{k}", TITLE)

    def rise(self, n: float, beat: float, beats: float, lit, what: str, start: float = 0.2):
        """Quicker and quicker cuts, ending dark."""
        at, last, scenes = bar(n, beat), self.last(bar(n, beat)), G.riser(lit, beats, start, 0.1)
        cue = show.program(at, what, scenes)
        if at - show.cue_seconds(cue.commands[:1] if show.is_program(last) else cue.commands) - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the riser)")
        self._add(cue, scenes=scenes, look="riser")

    def drop(self, n: int, steps: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early). As dark as the list's own send needs, or longer."""
        cue = show.program(bar(n), what, G.fit(steps, beats))
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=G.fit(steps, beats), look="drop")


W, C, V, B, Y, R = m.WHITE, m.CYAN, m.GREEN, m.BLUE, m.GOLD, m.RED


def _opening(a: int, b: int, c: int) -> list[tuple]:
    """What a drop opens on: feathers bursting from a point, wings, wings the other way up, a wheel of them."""
    return [S(m.PETALS, "arcs", color=b, rotate=232), S(m.VEE, color=a, rotate=64, zoom=200), S(m.VEE, color=c, rotate=0, zoom=200),
            S(m.WEDGES, color=a, rotate=226), S(PETAL5, "arcs", color=b, rotate=240, zoom=190), S(m.STAR8, color=c, rotate=218)]


def _blue_hour(s: Score) -> None:
    """Bars 0-9: a feather, two birds, blue before light."""
    s.dark(-0.6, "dark")
    s.run(0, 0, "one_feather", "A sheet of blue light, tipping over", [S(m.LINE, color=B, rotate=142, vmove=150)], 4)
    s.icon(0, 2.4, "plume", 0, ("white", "cyan"), "One feather, twirling as it falls", 0, 300, {8: 165}, y=30)
    s.icon(1, 1.9, "bird_wire", 0, DAWN, "A wire, and nobody on it", 1, 300)
    s.icon(2, 0.1, "bird_wire", 1, DAWN, "A bird comes down on the wire", 1, 300, scheme="white")
    s.beams(2, 3.2, "one_feather", B, C, 3, 0)
    s.icon(3, 2.0, "plume", 1, ("cyan", "white"), "The feather again, bowed the other way", 2, 300, {8: 172})
    s.icon(4, 0.1, "bird_wire", 2, DAWN, "A second bird, a polite way off", 2, 310, {11: 130})
    s.beams(4, 2.6, "wires", B, C, 3, 0)
    s.icon(5, 2.0, "heart_tree", 0, ("blue", "cyan", "white"), "A sapling", 3, 280, {11: 150})
    s.icon(6, 0.0, "heart_tree", 1, ("blue", "cyan", "white"), "Years: a young tree", 3, 290, {11: 150})
    s.icon(6, 2.4, "heart_tree", 2, ("blue", "cyan", "white"), "Years and years: an old one, a heart cut in it", 3, 310, {11: 130})
    s.beams(7, 0.6, "far_hills", B, C, 2.4, 0)
    s.icon(7, 3.0, "garland", 0, ("cyan", "blue", "white"), "The two of them pick up one ribbon", 4, 320, {11: 150})
    s.icon(8, 1.2, "garland", 1, ("cyan", "blue", "white"), "They carry it up, a heart hung on it", 4, 330, {11: 170})
    s.beams(8, 3.4, "wingbeat", B, W, 2.4, 0)
    s.pic(9, 1.8, "One of them is off", icons.render(_soaring(0), ("cyan",), 290), {11: 180}, 5, "icon:two_in_flight")


def _first_flight(s: Score) -> None:
    """Bars 10-17: the bass comes in and the pair of them leave."""
    s.slam(FLIGHT, "FIRST FLIGHT: dark, then both of them", icons.icon("two_in_flight", 0, ("cyan", "white"), 320), {11: 190}).look = "drop"
    s.wings(10, 2.0, 2, ("cyan", "white"), {7: 176}, ": their first")
    s.beams(10, 3.9, "wingbeat", C, W, 4, 1)
    s.icon(11, 2.0, "the_one_bird", 0, SKY, "A row of birds, all alike", 6, 330, {11: 150})
    s.icon(12, 0.7, "the_one_bird", 1, ("blue", "cyan", "white"), "One of them has a ring of light round it", 6, 330, {11: 130}, scheme="aqua")
    s.beams(12, 3.0, "plumage", C, W, 2.6, 0)
    s.icon(13, 2.0, "puffed_bird", 0, ("blue", "cyan", "white"), "A bird puffed up against the cold", 7, 260, {11: 150})
    s.icon(13, 3.9, "puffed_bird", 1, ("blue", "white", "white"), "It shivers", 7, 280, {11: 215})
    s.icon(14, 2.4, "puffed_bird", 2, ("blue", "cyan", "white"), "Its mate, close up", 7, 320, {11: 130})
    s.beams(15, 0.4, "gust", B, C, 2, 0)
    s.icon(15, 2.4, "nest", 0, ("cyan", "white", "blue"), "An empty nest", 8, 280, {11: 150})
    s.icon(16, 0.6, "nest", 2, ("cyan", "white", "blue"), "And the two of them in it", 8, 310, {11: 140})
    s.rise(16, 3.0, 3.1, lambda i: S((TWO_FEATHERS, PETAL5, m.PETALS)[min(2, i // 2)], "arcs", color=(B, C, W)[i % 3], rotate=(190, 220)[i % 2], size=(70, 30, 0)[min(2, i // 2)]),
           "RISER: two vanes, five, seven")


def _chorus_one(s: Score) -> None:
    """Bars 18-25: sky blue and soft green."""
    s.drop(18, _opening(C, W, V), 2.2, "DROP: feathers everywhere, sky blue and green")
    s.icon(18, 2.6, "beak_to_beak", 1, PAIR, "Beak to beak", 9, 330, {11: 175}, scheme="mint")
    s.title(19, 1.6, 0)
    s.beams(19, 3.6, "pinions", C, V, 1.5, 0)
    s.icon(20, 1.1, "bird_wire", 1, PAIR, "One on the wire by itself", 10, 320, {8: 183})
    s.beams(20, 3.0, "wires", C, V, 2.4, 1)
    s.icon(21, 1.6, "bird_wire", 3, PAIR, "And not by itself, a heart over them", 10, 330, {11: 175})
    s.beams(21, 3.8, "gust", V, C, 1.8, 1)
    s.icon(22, 2.0, "under_a_leaf", 0, PAIR, "Rain, and one leaf to share", 11, 310, {11: 175})
    s.icon(22, 3.9, "under_a_leaf", 1, ("cyan", "green", "white"), "It pours; not a drop on them", 11, 325, {11: 225})
    s.icon(23, 2.0, "endless_flight", 0, PAIR, "A flight with no end to it", 11, 330, {8: 197})
    s.wings(23, 3.4, 3, ("cyan", "green", "white"), {7: 225})
    s.icon(24, 1.7, "endless_flight", 1, ("green", "cyan", "white"), "Round again, places changed", 12, 330, {7: 201}, scheme="mint")
    s.rise(24, 3.8, 2.3, lambda i: S((m.VEE, m.VEE, m.WEDGES)[i % 3], color=(C, V, W)[i % 3], rotate=(64, 0, 230)[i % 3]), "RISER: wings beating faster in the hole")


def _confession(s: Score) -> None:
    """Bars 26-33: rain again, and hearts."""
    s.drop(26, [S(m.BARS, color=B, vmove=240), S(m.STAR12, color=W, rotate=232), S(m.BARS, color=C, vmove=225, hmove=200), S(m.SUN, "arcs", color=W, rotate=214, zoom=200),
                S(m.BARS, color=B, vmove=245), S(m.WEDGES, color=C, rotate=236)], 2, "DROP: a cloudburst")
    s.icon(26, 2.0, "wet_eye", 0, SKY, "An eye, and a tear in it", 13, 310, {11: 175})
    s.icon(26, 3.8, "wet_eye", 1, ("cyan", "blue"), "It falls, and another", 13, 320, {11: 215})
    s.beams(27, 2.0, "shower", B, W, 2, 0)
    s.icon(27, 3.9, "wet_eye", 2, ("cyan", "white"), "A feather wipes it away", 13, 320, {11: 165})
    s.icon(28, 1.7, "nested_hearts", 0, ("white", "cyan"), "A heart", 14, 300, {8: 201}, scheme="aqua")
    s.icon(28, 3.4, "nested_hearts", 1, ("white", "cyan"), "A heart round it", 14, 310, {8: 215})
    s.icon(29, 1.2, "nested_hearts", 2, ("white", "cyan"), "And round that", 14, 330, {8: 229})
    s.beams(29, 3.2, "heartbeat", C, W, 2, 0)
    s.icon(30, 1.1, "feather_glass", 0, SKY, "An hourglass with a feather in it", 15, 310, {8: 183})
    s.icon(30, 3.0, "feather_glass", 1, SKY, "The feather in the neck of it", 15, 315, {8: 197})
    s.haze(31, 0.6, "fan_swing", ("cyan", "white"))
    s.wings(31, 2.6, 4, ("cyan", "white", "blue"), {7: 225})
    s.logo(32, 0.8, "knot_halo", ("white", "cyan"), {8: 210})
    s.beams(32, 2.8, "murmuration", C, W, 2, 0)
    s.rise(33, 0.2, 1.9, lambda i: S((HALF, BOWS, m.SUN)[min(2, i)], "arcs", color=(C, W, C, W)[i % 4], size=(80, 30, 40, 20, 0)[min(4, i)], rotate=(64, 64, 220)[min(2, i)]),
           "RISER: a day coming up over the edge")


def _golden_hour(s: Score) -> None:
    """Bars 34-41: gold, and the only red outside the rainbow."""
    gold = ("yellow", "white", "red")
    s.drop(34, [S(m.SUN, "arcs", color=Y, rotate=224), S(m.STAR12, color=W, rotate=238, zoom=200), S(m.PETALS, "arcs", color=Y, rotate=228), S(m.VEE, color=R, rotate=64, zoom=205),
                S(m.VEE, color=Y, rotate=0, zoom=205), S(m.SUN, "arcs", color=W, rotate=242, zoom=190)], 2.2, "DROP: GOLDEN HOUR")
    s.icon(34, 2.2, "whole_day", 0, ("white", "yellow"), "The sun comes up", 16, 320, {11: 175})
    s.wings(35, 0.0, 5, gold, {7: 225})
    s.icon(35, 1.8, "whole_day", 1, ("white", "yellow"), "It stands at noon", 17, 320, {11: 195})
    s.beams(35, 3.7, "sunrise", Y, W, 2.2, 0)
    s.icon(36, 1.7, "whole_day", 2, ("white", "yellow"), "It goes down behind two birds", 17, 325, {11: 175})
    s.beams(36, 3.7, "wingbeat", Y, R, 2, 0)
    s.icon(37, 1.6, "bright_eye", 0, ("white", "yellow"), "An eye full of light", 18, 320, {11: 175})
    s.icon(37, 3.2, "bright_eye", 1, ("white", "yellow"), "Heavy-lidded, still shining", 18, 325, {11: 215})
    s.icon(38, 0.6, "bright_eye", 2, ("white", "yellow"), "Shut: only the lashes", 18, 310, {11: 165})
    s.logo(38, 2.7, "knot_diamond", ("yellow", "white"), {7: 150, 8: 205})
    s.icon(39, 1.2, "moon_roost", 0, ("yellow", "red", "white"), "The two of them in the curve of the moon", 19, 320, {11: 120})
    s.builtin(40)


def _aviary(s: Score) -> None:
    """Bars 42-57: verse 2. Green, a bird for every line, the drone and the kick."""
    s.icon(42, 0.1, "field_glasses", 0, ("green", "cyan", "white"), "Field glasses, a bird in one lens", 20, 310, {11: 120})
    s.icon(42, 2.0, "field_glasses", 1, ("green", "cyan", "white"), "And one in the other", 20, 320, {11: 150})
    s.beams(43, 0.0, "wheeling", V, C, 2, 1)
    s.pic(43, 2.0, "A peacock with its tail shut", icons.render(_peacock(0), ("cyan", "green", "white"), 290), {11: 120}, 21, "peacock")
    s.pic(44, 0.1, "The tail comes up", icons.render(_peacock(1), ("cyan", "green", "white"), 270, y=-20), {11: 140}, 21, "peacock")
    s.pic(44, 2.6, "The whole fan, an eye on every feather", icons.render(_peacock(2), ("cyan", "green", "white"), 250, y=-60), {11: 190}, 21, "peacock")
    s.beams(45, 0.4, "plumage", V, C, 1.8, 1)
    s.icon(45, 2.3, "owl", 0, LEAFY, "An owl, listening", 22, 290, {11: 110})
    s.icon(46, 0.1, "owl", 1, ("green", "white"), "Eyes like saucers", 22, 310, {11: 160})
    s.icon(46, 1.7, "owl", 2, LEAFY, "A slow blink", 22, 290, {11: 120})
    s.beams(46, 3.7, "hand_in_hand", V, W, 2.2, 0)
    s.icon(47, 2.1, "heart_jar", 0, ("green", "white", "cyan"), "A jar; a heart falls in", 23, 290, {11: 140})
    s.icon(48, 0.1, "heart_jar", 1, ("green", "white", "cyan"), "Another, another", 23, 300, {11: 150})
    s.icon(48, 2.6, "heart_jar", 2, ("green", "white", "cyan"), "Full: the lid will not go on", 23, 310, {11: 170})
    s.beams(49, 0.4, "pinions", V, W, 1.6, 1)
    s.builtin(49.5)
    s.icon(51, 2.0, "party_bird", 0, ("green", "white", "cyan"), "A bird in a paper hat, deadpan", 25, 290, {11: 110})
    s.icon(52, 0.1, "party_bird", 1, ("green", "white", "cyan"), "A blower, and confetti", 25, 310, {11: 190})
    s.beams(52, 2.4, "murmuration", V, C, 3, 1)
    s.icon(53, 2.1, "ostrich", 0, ("green", "white", "cyan"), "An ostrich, head in the sand", 26, 300, {11: 120})
    s.icon(54, 0.4, "ostrich", 1, ("green", "white", "cyan"), "Up again, looking the other way", 26, 310, {11: 140})
    s.logo(54, 2.8, "knot_hexagon", ("white", "green"), {8: 180})
    s.beams(55, 0.6, "wires", V, W, 1.5, 0)
    s.icon(55, 2.3, "goose", 0, ("green", "white", "cyan"), "A goose, about to say something", 27, 300, {11: 120})
    s.icon(56, 0.1, "goose", 1, ("green", "white", "cyan"), "It says it", 27, 320, {11: 200})
    s.beams(56, 2.4, "far_hills", V, C, 3, 1)
    s.icon(57, 1.4, "plume", 0, ("green", "white"), "A feather comes loose", 27, 300, {8: 172})
    s.dark(bar(57, 3.0), "dark: the drums are gone")


def _two_beams(s: Score) -> None:
    """Bars 58-65: haze and nothing else. The two of them as two beams that find each other."""
    s.air(58, 0.6, "one", "ONE BLUE BEAM, looking round the room", line=28)
    s.haze(59, 0.6, "liquid_sky", ("blue",))
    s.air(59, 2.8, "rain", "It rains: six thin beams, drifting", line=28)
    s.air(60, 1.2, "apart", "A green beam, a room away from the blue one", line=29)
    s.air(61, 0.0, "nearer", "They lean in", line=29)
    s.air(62, 1.2, "cross", "They meet", line=30)
    s.haze(62, 3.4, "three_planes", ("blue", "green"))
    s.air(63, 1.4, "wound", "They wind round each other", "cyan", "green", 30)
    s.air(63, 3.6, "cone", "One cone of light, half and half", "cyan", "green", 30)
    s.pic(64, 1.8, "It opens: two wings, folded", wings(3, ("cyan", "green", "white"), 0.45), {8: 158}, look="wings")
    s.rise(65, 0.0, 2.1, lambda i: S((m.LINE, m.X, m.FAN5, m.STAR8)[min(3, i)], color=(C, V, W)[i % 3], rotate=(200, 226)[i % 2], hmove=200), "RISER: one beam, two, five, eight")


def _rainbow(s: Score) -> None:
    """Bars 66-73: everything at once, in every colour, once."""
    from ..library import get
    six = m.RAINBOW

    def coloured(steps: list[tuple], stride: int = 1) -> list[tuple]:
        return [(x[0], x[1], {**x[2], "color": six[i * stride % 7]}) for i, x in enumerate(steps)]

    s.drop(66, coloured(_opening(0, 0, 0)), 2.2, "PEAK: the sky after the rain, feathers in every colour")
    s.wings(66, 2.2, 6, SIX, {7: 235}, ", a colour each")
    s.title(67, 1.0, 1, 32)
    s.run(67, 3.2, "plumage", "Fans of feathers, a colour a step", coloured(plumage(0, 0, 0)), 2)
    small = lambda i: _all(_perched(0, wing=False, legs=False, eps=4), scale=0.33, sx=(1, -1)[i % 2], dx=(-64, 0, 64)[i % 3], dy=(46, -40)[i // 3])
    row = [p for i, c in enumerate(SIX) for p in icons.render(small(i), (c,), 330)]
    s.pic(68, 1.5, "The wires are full: six of them, six colours", row + _lines([[[-330, y], [330, y]] for y in (96, -188)], "white"), {11: 220}, 33, "icon:bird_wire")
    s.run(68, 3.6, "pinions", "Long feathers spinning, a colour a set", coloured(pinions(0, 0, 0) + pinions(0, 0, 1)[:2], 2), 1.8)
    s.icon(69, 1.3, "skein", 0, SIX, "The flock in a V, every one a colour, turning", 33, 330, {8: 215}, each=True)
    s.run(69, 3.1, "wheeling", "And hundreds overhead, a colour a ring", coloured(wheeling(0, 0, 0)), 1.6)
    s.pic(70, 1.0, "The bow itself, and two birds over it", icons.render([(0, _arc(0, -70, r, r * 1.3, 180, 0, 12)) for r in (99, 88, 77, 66, 55, 44)] + [(0, _gull(-26, 84, 20)), (0, _gull(20, 94, 20))], SIX, 325, each=True), {11: 200}, 34, "icon:rain_and_bow")
    s.run(70, 3.2, "far_hills", "Bow behind bow, a colour each", coloured(far_hills(0, 0, 0)), 2)
    loop = through(icons.icon("endless_flight", 0, ("white",) * 3, 335), SIX)
    s.icon(71, 0.9, "beak_to_beak", 2, ("cyan", "green", "red"), "Beak to beak, the heart over them red", 34, 330, {8: 200})
    said, room = s.said(35), s.room(bar(71, 3.2))
    if said:
        loop = art.shift(loop, scale=0.68, dy=130)
        loop += m.lettering(said, "Futural", "rainbow", 170, y=-160, budget=room - len(loop), width=315)
    s.pic(71, 3.2, "The flight with no end, through every colour", loop, {11: 125} if said else {8: 220}, 35, "icon:endless_flight", said)
    knot = through(get("logo:knot_rainbow").cues(0)[0].points, SIX)
    s.pic(72, 1.6, "The A-Knot: rainbow", knot, {8: 235}, look="logo:knot_rainbow")
    s.rise(72, 3.8, 2.3, lambda i: S((m.PETALS, m.SUN)[i % 2], "arcs", color=six[i % 7], rotate=(224, 246)[i % 2], zoom=200), "RISER: feathers, sun, feathers, a colour a flash")


def _long_ago(s: Score) -> None:
    """Bars 74-81: the chorus band under a new tune; the same two, long before."""
    s.drop(74, _opening(V, W, C)[::-1], 2, "DROP: the wheel of feathers again, white, green and blue")
    s.icon(74, 2.0, "longnecks", 0, PAIR, "Two of their ancestors, long-necked", 36, 320, {11: 130})
    s.haze(74, 3.6, "scissor_planes", ("cyan", "green"))
    s.icon(75, 1.4, "longnecks", 1, PAIR, "Their necks make a heart", 36, 330, {11: 190})
    s.beams(75, 3.6, "hand_in_hand", C, V, 2, 1)
    s.icon(76, 1.8, "love_eyes", 0, ("cyan", "white"), "A pair of eyes, a heart in each", 37, 310, {11: 180})
    s.icon(76, 3.6, "love_eyes", 1, ("cyan", "white"), "Wider", 37, 325, {11: 230})
    s.icon(77, 1.1, "love_eyes", 2, ("cyan", "white"), "One of them winks", 37, 320, {11: 180})
    s.beams(77, 3.1, "heartbeat", V, W, 2, 1)
    s.icon(78, 1.6, "swans", 0, PAIR, "Two swans, their necks a heart", 38, 325, {11: 130})
    s.icon(78, 3.2, "hatch", 0, ("white", "green", "cyan"), "An egg with a crack in it", 38, 290, {11: 235})
    s.icon(79, 1.2, "hatch", 1, ("white", "green", "cyan"), "A chick looks out, astonished", 38, 310, {11: 200})
    s.beams(79, 3.2, "wheeling", C, V, 2.4, 0)
    s.icon(80, 1.6, "skein", 0, PAIR, "The flock heads off", None, 325, {11: 235})
    s.beams(80, 3.6, "wingbeat", C, V, 2.4, 0)
    s.wings(81, 2.0, 5, ("cyan", "green", "white"), {7: 220})


def _evening(s: Score) -> None:
    """Bars 82-89: the band thins out. Wings fold, the name, the title, the two asleep, the feather."""
    s.beams(82, 0.0, "one_feather", C, V, 4, 1)
    s.wings(82, 2.4, 3, ("cyan", "green", "white"), {7: 165}, ": folding", spread=0.7)
    s.pic(83, 2.0, f"Credit: {CREDIT}, over a feather", m.lettering("BILLIE", "Futural", "white", 165, y=170, budget=48, width=300) + m.lettering("EILISH", "Futural", "aqua", 165, y=-40, budget=48, width=300) +
          icons.icon("plume", 2, ("green", "white"), 150, 0, -230), {11: 115}, None, "credit", CREDIT)
    s.title(85, 2.0, 2)
    s.wings(87, 0.6, 1, ("blue", "white"), {7: 150}, ": one, and still")
    s.icon(87, 2.4, "moon_roost", 1, ("cyan", "green", "white"), "The two of them asleep in the moon", None, 320, {11: 110})
    s.icon(88, 3.5, "plume", 0, ("white", "cyan"), "One feather, twirling down", None, 300, {8: 158})
    s.icon(89, 1.8, "plume", 2, ("white", "cyan"), "It comes to rest", None, 280, {11: 120}, y=-150)
    s.dark(bar(END), "dark on the last note")


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score(slots(lyrics)[0])
    for section in (_blue_hour, _first_flight, _chorus_one, _confession, _golden_hour, _aviary, _two_beams, _rainbow, _long_ago, _evening):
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
