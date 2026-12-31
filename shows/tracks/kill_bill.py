"""Kill Bill (feat. Doja Cat) by SZA: one clean cut, and everything on the wall falls in two.

The song is NOT in the repo (shows.audio.find("music/kill-bill.mp3") says where it is) and neither are its words (a
pasted page at music/kill-bill-lyrics.txt, git-ignored). What is here is the show.

The grid was measured on this file (175.836 s, the version with Doja Cat's verse): 89.0 BPM, the first downbeat at
0.345 s, so bar n starts at 0.345 + 2.6966 n seconds. Evidence: the low band (under 140 Hz) is silent for four bars
and then attacks at 11.14 s, which is bar 4; the same attack sits within 15 ms of the bar line at bars 8, 12, 20,
28, 40, 48, 56 and 62, so the tempo does not drift. A comb fitted to the kicks alone gives 89.00-89.01.
The backing repeats every four bars (its spectrum correlates best with itself four bars on). The bass is out at
bars 0-3, 32, 36-39, 55 and from 63: those are the song's own silences, and the show goes quiet in every one.

    bars  0-3    the opening titles: a hummed chord, no drums, the first two sung asides
    bars  4-19   verse 1 (the guest): sixteen bars of story, a line every bar
    bars 20-27   the hook: eight short phrases, one a bar, each starting just before beat 3
    bars 28-35   verse 2: the voice low; the drums stop for bar 32 and come back at 33
    bars 36-39   no drums at all: four calm bars
    bars 40-47   the hook again
    bars 48-55   the song's fullest eight bars; the drums stop dead at 55
    bars 56-63   the last hook, reworded; the bass goes at 63
    bars 64-65   the chord dies away

What the show scores. It is a film poster that a sword keeps cutting:

  * THE CUT is the motif and the lead character is the blade. A picture comes up whole on the start of its phrase and
    is sliced on the word that matters: the two halves slide apart along the stroke, the blade is still there as a
    line of light in the black gap, and petals fall through it. Only things are cut (a bouquet, a lemon, a photograph,
    a light bulb, a padlock), never a person: the story's quarrel is told in props, and its one weapon is the sword.
  * The blade opens every return, because a single beam is the one drawing this projector can put exactly on a
    downbeat out of the dark. Each time there is one more: one stroke when the drums arrive (4), two crossed at the
    hook (20), three (40), four in every colour at the peak (48), and one again for the last hook (56).
  * Verse 1 is the storyboard of a film, a prop a line: roses, a row of houses, scent, a lemon that opens into two
    cut faces, a paper door, two profiles in a window, a tap, tiptoes, an eye that will not shut, a television, a face
    hidden behind a fan, two swords crossed, a gate, a flash, a falling rose, a pause sign and a clapperboard.
  * The hook is a sword drill: ready on beat 3, the cut half a beat before the bar line, a whirl of blades on the next
    bar's first beat. Its first phrase comes round six times and is about the same person, so it is always a keepsake
    of two people, never the same one: a photograph, two linked rings, a padlock, a letter, a playing card, a pair of
    keys (`KEEPSAKES`). The heart is the one thing that heals: cut, then whole again; at the end it stays in two.
  * Verse 2 is the cold half: a paper boat, two hearts, a telephone, a fingerprint, scales, hazard tape, a peach just
    out of reach, a stall, the peach cut to its stone, cellar steps, a plan of a house, a card face down, a microphone.
  * Bars 48-55 belong to the haze and not to pictures: sword strokes a room long, stacking up, crossing and raining
    down, a new pattern every half bar, with one blossom in every colour on the word that explains it all (49).

Colour: white for the titles and the calm, yellow for the story, red creeping in from bar 12 and taking the hook, black
for every gap. The whole rainbow happens once, bars 48 to 51 (PEAK), when the song says why. Then the poster again.
The built-in lotus (bars 36-37) is the one picture that keeps the projector's own colours.

Credits: both names and the title as opening titles (bars 1-2, the title is the first thing the voice cuts in two) and
again on the last card, once the small figure is the only thing left.

Where the words go: line starts come from a timed page and were checked against the vocal onsets in this file: they
agree to about 0.1 s in every section, except the very first aside, which is sung about 0.4 s later than the page
says. Words inside a rapped line are placed by syllable count and snapped to the nearest onset: good to about a
quarter of a beat.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import GOLD, OFF, OWN, RED, WHITE, spec

TITLE = "Kill Bill (feat. Doja Cat)"
ARTIST = "SZA, Doja Cat"
CREDITS = ("SZA", "DOJA CAT")
NAME = ("KILL", "BILL")                       # the title as the wall has it
AUDIO = "music/kill-bill.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "kill-bill-lyrics.txt"
DURATION = 175.837

BPM = 89.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.345
G = motion.Grid(BPM)

SECTIONS = [(-1, "opening titles"), (4, "verse 1: the story"), (12, "verse 1: seeing red"), (20, "the hook"),
            (28, "verse 2"), (32, "out of reach"), (33, "verse 2: the plan"), (36, "calm"), (40, "the hook, in red"),
            (48, "THE PEAK: every colour"), (52, "a room full of blades"), (55, "the drums stop"), (56, "the last hook"),
            (63, "after the fire"), (64, "end card")]
DROPS = {4: 1, 20: 2, 40: 3, 48: 4, 56: 1}    # bars that open on the blade out of the dark: how many strokes
PEAK, PEAK_END = 48, 52                       # the rainbow lives between these bars and nowhere else
HAZE = (48, 56)                               # the bars led by beams in the air
SLACK = 0.105                                 # spare seconds kept on every send, on top of the 0.3 s command gap
DARK = 0.72                                   # seconds of black before a stroke
MOST_COLORS = 3

SIX = icons.PALETTE
SUN = ("yellow", "white", "red")              # the story
HOT = ("red", "yellow", "white")              # the hook
SNOW = ("white", "red", "yellow")             # the titles, the calm


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice -----------------------------------------------------------------------------------------------------
# (bar, beat, beats) of every line of the page, in its order. The hook's lines hold two phrases, a bar each.
ONSETS = (
    (2, 3.4, 3.5),
    (4, 0.4, 3.0), (4, 3.6, 3.8), (5, 3.5, 4.3), (7, 0.2, 3.2), (7, 3.7, 3.9), (8, 3.8, 3.7), (9, 3.8, 3.7), (10, 3.75, 3.9),
    (12, 0.1, 3.7), (13, 0.0, 3.8), (14, 0.1, 3.1), (14, 3.4, 3.9), (15, 3.5, 4.1), (16, 4.0, 3.8), (17, 4.0, 3.1), (18, 3.4, 3.4),
    (19, 3.3, 2.0), (20, 1.8, 7.3), (22, 1.9, 6.9), (24, 1.95, 7.0), (26, 1.6, 6.0),
    (28, 1.3, 3.1), (29, 0.8, 3.2), (30, 0.5, 3.0), (30, 3.75, 4.6),
    (32, 1.0, 1.7), (32, 3.0, 3.3), (33, 2.8, 3.8), (34, 2.75, 3.5),
    (35, 2.5, 4.0), (36, 2.6, 4.7), (37, 3.65, 3.6), (38, 3.65, 3.4),
    (39, 3.5, 2.0), (40, 1.85, 7.3), (42, 1.85, 6.9), (44, 1.9, 7.0), (46, 1.85, 6.0),
    (48, 1.0, 3.6), (49, 1.1, 3.6), (50, 1.4, 3.2), (51, 1.1, 3.4), (52, 1.0, 3.6), (53, 1.1, 3.6), (54, 1.2, 2.6), (55, 0.4, 3.2),
    (56, 0.3, 4.8), (57, 2.0, 3.4), (58, 2.0, 7.4), (60, 1.55, 4.0), (61, 2.25, 4.0), (62, 2.05, 6.0),
)
# The few words of the page that may go on the wall: (line, word, sha256 of the lowered word). Neutral ones, picked by
# hand; anything else, an edited page or no page at all gives the show's own picture instead.
WORDS = {
    "phrase 2": (18, -1, "ae0a9ad3227c"), "phrase 4": (19, -1, "fcec91509759"), "phrase 6": (20, -3, "686f746a95b6"),
    "phrase 7": (21, -1, "facf8b54e5c0"),
}


def lyrics_source() -> str:
    """The pasted lyrics page if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def lines(lyrics: str | None = None) -> list[str]:
    """The page's sung lines in order, asides included, without its 'Artist - Title' heading."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    out = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    return out[1:] if out and " - " in out[0] else out


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with the page's words, and a note if the page does not match."""
    page = lines(lyrics)
    table = [Slot(n + b / 4, beats, "line", ("song", 0), text=page[i] if i < len(page) else None, yours=i < len(page), role=f"line {i}")
             for i, (n, b, beats) in enumerate(ONSETS)]
    return table, [f"expected {len(ONSETS)} lines, the page has {len(page)}"] if page and len(page) != len(ONSETS) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where every line is sung. The words themselves are never printed, whatever is asked."""
    table, notes = slots(lyrics)
    return "\n".join([f"  {s.role:8} {bar(s.bar):7.2f}s  {where(bar(s.bar)):34} {len(s.text or ''):3d} letters" for s in table]
                     + [f"  note: {n}" for n in notes])


def tokens(line: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", line.lower().replace("'", ""))


def digest(word: str) -> str:
    return hashlib.sha256(word.encode()).hexdigest()[:12]


# --- the cut ---------------------------------------------------------------------------------------------------------

def strokes(points: list[list[int]]) -> list[list[list[int]]]:
    """A frame's points as its strokes (each starts with its travel point)."""
    out: list[list[list[int]]] = []
    for p in points:
        if not p[2] or not out:
            out.append([])
        out[-1].append(p)
    return out


def halves(points: list[list[int]], angle: float, gap: float = 60, slide: float = 0, tip: float = 0,
           at: tuple[float, float] = (0, 0)) -> list[list[int]]:
    """Any frame cut along the line through `at` that leans `angle` degrees: the upper half moves off by gap/2 one way,
    the lower half the other; `slide` shears them along the blade and `tip` turns them (degrees) as they fall. A
    stroke that crosses the line is parted exactly on it, which costs two points. One half is drawn, then the other."""
    ux, uy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    side = lambda p: (p[1] - at[1]) * ux - (p[0] - at[0]) * uy
    kept: dict[bool, list] = {True: [], False: []}
    for stroke in strokes(points):
        run, up = [stroke[0]], side(stroke[0]) >= 0
        for a, b in zip(stroke, stroke[1:]):
            da, db = side(a), side(b)
            if (db >= 0) != up:
                f = da / (da - db) if da != db else 0
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                kept[up].append(run + [[x, y, b[2], b[3]]])
                run, up = [[x, y, 0, 0]], not up
            run.append(b)
        kept[up].append(run)
    out = []
    for up, sign in ((True, 1), (False, -1)):
        c, s = math.cos(math.radians(sign * tip)), math.sin(math.radians(sign * tip))
        dx, dy = sign * (slide * ux - gap * uy) / 2, sign * (slide * uy + gap * ux) / 2
        for run in kept[up]:
            if math.dist(run[0][:2], run[-1][:2]) < 2 and len(run) < 3:
                continue
            for i, (x, y, color, stop) in enumerate(run):
                x, y = x - at[0], y - at[1]
                out.append([round(x * c - y * s + at[0] + dx), round(x * s + y * c + at[1] + dy), color if i else 0, stop])
    return out


def blade(angle: float, color: str = "white", reach: float = 332, at: tuple[float, float] = (0, 0), belly: float = 0) -> list[list[int]]:
    """One stroke of the sword: a beam right across the wall. belly: a thin lens of light instead of a line."""
    ux, uy = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    end = lambda s: _edge(at, (s * ux, s * uy), reach)
    a, b = end(-1), end(1)
    if not belly:
        return motion.segs([(a, b)], color)
    mid = lambda s: [(a[0] + b[0]) / 2 - s * belly * uy, (a[1] + b[1]) / 2 + s * belly * ux]
    return art.to_points([[list(a), mid(1), list(b), mid(-1), list(a)]], art.COLORS[color], steps=2)


def _edge(at, way, reach):
    """Where the ray from `at` leaves the square of half-width `reach`."""
    t = min((reach - math.copysign(1, d) * p) / abs(d) for p, d in zip(at, way) if abs(d) > 1e-6)
    return at[0] + way[0] * t, at[1] + way[1] * t


def petals(count: int, seed: int, colors=("red",), angle: float | None = None, size: float = 25, spread: float = 285) -> list[list[int]]:
    """Loose petals: along the gap of a cut that leans `angle`, or all over the wall."""
    rng, out = random.Random(seed), []
    for i in range(count):
        along = spread * (2 * (i + 0.5) / count - 1)
        if angle is None:
            x, y = along, rng.uniform(-spread, spread)
        else:
            u, off = math.radians(angle), rng.uniform(-26, 26)
            x, y = along * math.cos(u) - off * math.sin(u), along * math.sin(u) + off * math.cos(u)
        leaf = [(1, [[0, -100], [-58, 10], [0, 78], [52, 24], [0, -100]])]
        out += icons.render(leaf, (colors[i % len(colors)],) * 2, size * rng.uniform(0.85, 1.2), x, y, turn=rng.uniform(0, 360))
    return out


# --- this song's own props: [(role, stroke)] in a box of -100..100, few points, big plain shapes that survive a cut ------------

_arc, _all = icons.arc, icons.arrange


def _katana(k: int = 0) -> list:
    """The sword lying across the wall: 0 in its sheath, 1 half drawn, 2 drawn."""
    out = (0, 62, 120)[k % 3]
    curve = lambda x: 0.0011 * (x + 10) ** 2 - 6
    xs = (-100, -60, -20, 20, 58)
    sheath = [[x - out * 0.4, curve(x) + 7] for x in xs] + [[x - out * 0.4, curve(x) - 7] for x in reversed(xs)]
    sheath += [sheath[0]]
    sx = out * 0.42
    hilt = [[62 + sx, curve(62) + 6], [100 + sx, curve(100) + 6], [100 + sx, curve(100) - 6], [62 + sx, curve(62) - 6]]
    wrap = [[66 + sx, curve(66) - 5], [76 + sx, curve(76) + 6], [86 + sx, curve(86) - 5], [96 + sx, curve(96) + 6]]
    guard = [[58 + sx, curve(58) + 17], [58 + sx, curve(58) - 17]]
    parts = [(0, sheath), (1, hilt), (1, wrap), (1, guard)]
    if k % 3:
        tip = 58 - out * 1.05
        steel = [[56 + sx, curve(56) + 5], [tip + 30, curve(tip + 30) + 5], [tip + 6, curve(tip) + 2], [tip + 26, curve(tip + 26) - 4], [56 + sx, curve(56) - 5]]
        parts.append((2, steel))
    return _all(parts, scale=(0.84, 0.8, 0.7)[k % 3], dx=(-4, 1, 4)[k % 3])


def _blossom(k: int = 0) -> list:
    """Cherry blossom: 0 open, 1 a tenth of a turn on and wider, 2 a bud half open. Each petal has its notch."""
    r, turn, wide = ((96, 0, 25), (100, 36, 29), (66, 18, 15))[k % 3]
    flower = []
    for i in range(5):
        for a, q in ((-36, 0.34), (-wide * 0.75, 0.92), (0, 0.8), (wide * 0.75, 0.92)):
            t = math.radians(90 + turn + 72 * i + a)
            flower.append([r * q * math.cos(t), r * q * math.sin(t)])
    heart = [(1, [[0.1 * r * math.cos(t), 0.1 * r * math.sin(t)], [0.42 * r * math.cos(t), 0.42 * r * math.sin(t)]])
             for t in (math.radians(90 + turn + 72 * i) for i in range(5))]
    return [(0, flower + [flower[0]])] + heart


def _rose(x: float, y: float, r: float, turn: float = 0) -> list:
    """One rose head: a loose hexagon with its spiral folded in."""
    pts = [[x + r * q * math.cos(math.radians(turn + a)), y + r * q * math.sin(math.radians(turn + a))]
           for a, q in ((0, 1), (60, 0.95), (120, 1), (180, 0.95), (240, 1), (300, 0.9), (360, 0.62), (450, 0.5), (560, 0.32), (690, 0.2))]
    return [(0, pts)]


def _bouquet(k: int = 0) -> list:
    """Three roses in a paper cone, tied: 0 upright, 1 the other way round."""
    cone = [[-62, 6], [-8, -96], [8, -96], [62, 6], [30, -10], [0, 4], [-30, -10], [-62, 6]]
    tie = [[-24, -50], [26, -58], [24, -44], [-24, -62]]
    heads = _rose(-42, 38, 30, 20) + _rose(4, 62, 33, 80) + _rose(46, 34, 28, 150)
    out = heads + [(1, cone), (2, tie)]
    return out if k % 2 == 0 else [(r, [[-x, y] for x, y in s]) for r, s in out]


def _house_row(k: int = 0) -> list:
    """A smart street: three gables in one line, their doors and windows; the lamps come on in the second step."""
    skyline = [[-100, -60], [-100, 12], [-66, 48], [-34, 12], [-34, 40], [0, 82], [34, 40], [34, 12], [66, 48], [100, 12], [100, -60], [-100, -60]]
    doors = [(1, [[x - 9, -60], [x - 9, -24], [x + 9, -24], [x + 9, -60]]) for x in (-67, 0, 67)]
    lamp = [(2, [[-12, 14], [12, 14], [12, 36], [-12, 36], [-12, 14]])]
    more = [(2, [[x - 9, -8], [x + 9, -8], [x + 9, 8], [x - 9, 8], [x - 9, -8]]) for x in (-67, 67)] if k % 2 else []
    return [(0, skyline)] + doors + lamp + more


def _perfume(k: int = 0) -> list:
    """A square scent bottle and its spray: 1 the cloud has spread."""
    flask = [[-52, -88], [44, -88], [44, 8], [14, 22], [14, 40], [-22, 40], [-22, 22], [-52, 8], [-52, -88]]
    cap = [[-22, 44], [-22, 66], [14, 66], [14, 44]]
    label = [[-30, -62], [22, -62], [22, -20], [-30, -20], [-30, -62]]
    reach = (0, 12)[k % 2]
    mist = [(2, [[24, y0], [56 + reach, y1]]) for y0, y1 in ((66, 92), (58, 64), (50, 36))]
    return [(0, flask), (0, cap), (1, label)] + mist


def _lemon(k: int = 0) -> list:
    """0 a lemon with its leaf; 1 opened: two round faces, their segments showing."""
    if k % 2 == 0:
        body = [[-94, 0], [-74, 10], [-44, 44], [0, 56], [44, 44], [74, 10], [94, 0], [74, -12], [44, -44], [0, -56], [-44, -44], [-74, -12], [-94, 0]]
        return _all([(0, body), (1, [[8, 60], [26, 92], [70, 96], [44, 68], [8, 60]])], turn=12)
    out = []
    for x, y in ((-52, 26), (52, -26)):
        out += [(0, _arc(x, y, 47, 47, 45, 405, 10))] + [(1, [[x - 36 * math.cos(a), y - 36 * math.sin(a)], [x + 36 * math.cos(a), y + 36 * math.sin(a)]])
                                                         for a in (0.35, 1.4, 2.45)]
    return out


def _shoji(k: int = 0) -> list:
    """A sliding paper door: 0 shut, 1 thrown open."""
    gap = (0, 46)[k % 2]
    out = [(1, [[-100, 86], [100, 86]]), (1, [[-100, -88], [100, -88]])]
    for s in (-1, 1):
        a, b = s * (2 + gap), s * (52 + gap)
        out += [(0, [[a, -84], [a, 82], [b, 82], [b, -84], [a, -84]]), (2, [[(a + b) / 2, 82], [(a + b) / 2, -84]]), (2, [[a, 26], [b, 26]]),
                (2, [[b, -30], [a, -30]])]
    return out


def _profiles(k: int = 0) -> list:
    """Two faces in profile against a window: 0 looking at each other, 1 nearly touching."""
    gap = (20, 7)[k % 2]
    face = [[70, 92], [28, 84], [14, 56], [16, 38], [0, 14], [11, 6], [6, -8], [13, -16], [8, -28], [20, -46], [44, -48], [50, -92]]
    return [(0, [[-x - gap, y] for x, y in face]), (1, [[x + gap, y] for x, y in face])]


def _tap(k: int = 0) -> list:
    """A kitchen tap: 0 a drop on its lip, 1 the drop has fallen."""
    pipe = [[-70, -88], [-70, 34], [-52, 66], [-14, 78], [28, 64], [40, 34], [40, 14], [18, 14], [18, 32], [-4, 50], [-34, 44], [-46, 22], [-46, -88]]
    y = (-14, -62)[k % 2]
    return [(0, pipe), (1, [[-88, -6], [-28, -6]]), (2, [[29, y + 20], [16, y - 6], [29, y - 20], [42, y - 6], [29, y + 20]])]


def _tiptoe(k: int = 0) -> list:
    """Two feet on the points of their toes over a floor line: the second step has moved along."""
    foot = [[-22, 100], [-30, 44], [-44, 20], [-24, -4], [-6, -46], [30, -62], [36, -46], [18, -20], [10, 20], [6, 48], [8, 100]]
    return [(i, [[0.82 * x + dx, y + dy] for x, y in foot]) for i, (dx, dy) in enumerate(((-42, (0, 14)[k % 2]), (42, (14, 0)[k % 2])))] + [(2, [[-100, -72], [100, -72]])]


def _shut_eye(k: int = 0) -> list:
    """An eye at last shut: a lid and its lashes, longer on the second step."""
    lid, r = _arc(0, 40, 98, 78, 205, 335, 8), (1.26, 1.4)[k % 2]
    return [(0, lid)] + [(1, [[x, y], [x * 1.06, 40 + (y - 40) * r]]) for x, y in lid[1:-1:1]]


def _television(k: int = 0) -> list:
    """An old television: 0 a horizon on it, 1 static."""
    case = [[-90, -58], [90, -58], [90, 58], [-90, 58], [-90, -58]]
    glass = [[-74, -42], [48, -42], [48, 42], [-74, 42], [-74, -42]]
    snow = [[-70, 0], [-52, 30], [-40, -26], [-22, 34], [-8, -32], [8, 22], [22, -20], [44, 8]] if k % 2 else [[-74, -8], [-34, 14], [-4, -12], [48, 6]]
    return [(0, case), (1, glass), (2, snow), (0, [[-36, 94], [0, 58], [40, 98]]), (0, [[62, 24], [78, 24]]), (0, [[62, 4], [78, 4]])]


def _fan_mask(k: int = 0) -> list:
    """Discretion: a pair of eyes over an open fan. The second step looks aside."""
    leaf = _arc(0, -86, 98, 98, 160, 20, 7) + _arc(0, -86, 34, 34, 20, 160, 3)
    ribs = [(1, [[34 * math.cos(a), -86 + 34 * math.sin(a)], [97 * math.cos(a), -86 + 97 * math.sin(a)]]) for a in (math.radians(d) for d in (130, 110, 90, 70, 50))]
    look, out = (0, 13)[k % 2], []
    for x in (-42, 42):
        out += [(2, [[x - 32, 44], [x, 64], [x + 32, 44], [x, 32], [x - 32, 44]]), (2, _arc(x + look, 47, 8, 10, 90, 450, 4))]
    return [(0, leaf + [leaf[0]])] + ribs + out


def _zen_garden(k: int = 0) -> list:
    """Raked sand going round a stone: the rings open on the second step."""
    grow = (0, 7)[k % 2]
    out = [(1, [[-30, -20], [-22, 10], [4, 22], [28, 6], [30, -20], [-30, -20]])]
    return out + [(0, _arc(0, -20, r + grow, 0.8 * (r + grow), 0, 180, 8)) for r in (46, 68, 90)] + [(0, [[-100, y], [100, y]]) for y in (-36, -54, -72)]


def _sword(flip: int) -> list:
    """A sword on the slant, simply: a curved edge, a straight back, guard and hilt."""
    steel = [[-34, -46], [16, 14], [58, 74], [84, 98], [50, 74], [4, 18], [-42, -38], [-34, -46]]
    return [(role, [[flip * x, y] for x, y in s]) for role, s in ((0, steel), (1, [[-54, -40], [-30, -60]]), (1, [[-46, -52], [-82, -96]]))]


def _crossed_katanas(k: int = 0) -> list:
    """Two swords meet: 1 with the spark where they do."""
    spark = [(2, [[0, 6], [0, 40]]), (2, [[-14, 22], [14, 22]])] if k % 2 else []
    return _sword(1) + _sword(-1) + _all(spark, dy=-14, scale=1.3)


def _torii(k: int = 0) -> list:
    """A shrine gate: 0 the sun low between its posts, 1 the sun up behind it."""
    y = (-34, 6)[k % 2]
    beam = [[-100, 92], [-50, 78], [0, 74], [50, 78], [100, 92], [92, 62], [-92, 62], [-100, 92]]
    return [(0, beam), (0, [[-74, 34], [74, 34]]), (0, [[-56, 62], [-64, -94]]), (0, [[56, 62], [64, -94]]), (1, _arc(0, y, 26, 26, 90, 450, 9))]


def _fallen_rose(k: int = 0) -> list:
    """A single long rose: 0 in the air, 1 lying on the floor among its petals."""
    if k % 2 == 0:
        return _all(_rose(0, 60, 36) + [(1, [[0, 28], [6, -20], [-2, -96]]), (1, [[4, -20], [40, 2], [46, -20], [4, -20]])], turn=-34)
    stem = [[-30, -58], [20, -52], [92, -66]]
    out = _rose(-58, -52, 32, 40) + [(1, stem), (1, [[24, -52], [44, -20], [60, -34], [24, -52]]), (2, [[-100, -88], [100, -88]])]
    return out + [(0, _all([(0, [[0, -14], [-9, 2], [0, 12], [9, 2], [0, -14]])], turn=t, dx=x, dy=y)[0][1]) for x, y, t in ((-10, 8, 40), (30, 52, 100), (-52, 74, 200))]


def _pause(k: int = 0) -> list:
    """The pause sign: two bars; the second step holds them wider."""
    x0 = (18, 30)[k % 2]
    return [(i, [[s * x0, -78], [s * x0, 78], [s * (x0 + 38), 78], [s * (x0 + 38), -78], [s * x0, -78]]) for i, s in enumerate((-1, 1))]


def _clapperboard(k: int = 0) -> list:
    """The film clapperboard: 0 open, 1 snapped shut."""
    slate = [[-90, -84], [90, -84], [90, 22], [-90, 22], [-90, -84]]
    arm = [(1, [[-90, 26], [90, 26], [90, 52], [-90, 52], [-90, 26]])] + [(1, [[x, 26], [x + 24, 52]]) for x in (-66, -22, 22, 60)]
    if k % 2 == 0:
        arm = [(r, [[-90 + (x + 90) * 0.94 - (y - 26) * 0.34, 26 + (x + 90) * 0.34 + (y - 26) * 0.94] for x, y in s]) for r, s in arm]
        arm = [(r, [[x, min(y, 108)] for x, y in s]) for r, s in arm]
    return [(0, slate)] + arm + [(2, [[-90, -14], [90, -14]]), (2, [[-20, -14], [-20, -84]]), (2, [[36, -14], [36, -84]])]


def _couple_photo(k: int = 0) -> list:
    """A photograph of two people, shoulder to shoulder, a heart over them: the second step is hung crooked."""
    frame = [[-92, -84], [92, -84], [92, 84], [-92, 84], [-92, -84]]
    out = [(0, frame)]
    for x in (-40, 40):
        out += [(1, _arc(x, 14, 20, 24, -90, 270, 7)), (1, [[x - 38, -84], [x - 28, -30], [x, -18], [x + 28, -30], [x + 38, -84]])]
    out += [(2, [[0, 40], [-15, 58], [-7, 68], [0, 60], [7, 68], [15, 58], [0, 40]])]
    return _all(out, turn=(0, -9)[k % 2])


def _linked_rings(k: int = 0) -> list:
    """Two rings linked, a stone on one; it flashes on the second step."""
    out = [(0, _arc(-34, -14, 54, 54, 90, 450, 12)), (1, _arc(34, -14, 54, 54, 90, 450, 12)), (2, [[-34, 40], [-54, 62], [-44, 76], [-24, 76], [-14, 62], [-34, 40]])]
    return out + ([(2, [[-34, 84], [-34, 100]]), (2, [[-10, 80], [2, 92]]), (2, [[-58, 80], [-70, 92]])] if k % 2 else [])


def _heart(scale: float = 1.0, dx: float = 0, dy: float = 0) -> list:
    """A plain heart in thirteen points."""
    half = [[0, -88], [-44, -42], [-86, 4], [-88, 46], [-60, 74], [-24, 68], [0, 38]]
    return [[x * scale + dx, y * scale + dy] for x, y in half + [[-x, y] for x, y in reversed(half[:-1])]]


def _heart_lock(k: int = 0) -> list:
    """A heart-shaped padlock: 0 shut, 1 sprung."""
    lift, lean = ((0, 0), (12, 16))[k % 2]
    shackle = [[-32, 42 + lift], [-32, 70 + lift], [-16 + lean, 98], [16 + lean, 98], [32 + lean, 70 + lift]] + ([[32, 42]] if k % 2 == 0 else [])
    return [(0, _heart(0.86, 0, -18)), (1, shackle), (2, [[0, -12], [-10, -2], [0, 10], [10, -2], [0, -12], [0, -40]])]


def _sealed_letter(k: int = 0) -> list:
    """A letter sealed with a heart: the second step has been thrown down askew."""
    out = [(0, [[-96, -60], [96, -60], [96, 60], [-96, 60], [-96, -60]]), (1, [[-96, 60], [-18, 0]]), (1, [[96, 60], [18, 0]]), (2, _heart(0.3, 0, -2))]
    return _all(out, turn=(0, 14)[k % 2])


def _heart_card(k: int = 0) -> list:
    """The ace of hearts: turned a little on the second step."""
    card = [[-62, -92], [62, -92], [62, 92], [-62, 92], [-62, -92]]
    return _all([(0, card), (1, _heart(0.4)), (1, _heart(0.13, -46, 74)), (1, [[46, -64], [36, -76], [46, -86], [56, -76], [46, -64]])], turn=(0, 12)[k % 2])


def _twin_keys(k: int = 0) -> list:
    """Two house keys on one ring, swinging."""
    key = [(1, _arc(0, 14, 17, 17, -90, 270, 7)), (1, [[0, -3], [0, -88], [20, -88]]), (1, [[0, -64], [16, -64]])]
    tilt = (24, 32)[k % 2]
    return [(0, _arc(0, 62, 30, 30, 90, 450, 9))] + [(r, s) for t in (-tilt, tilt) for r, s in _all(key, turn=t, dx=0.9 * t, dy=8)]


KEEPSAKES = ("couple_photo", "linked_rings", "heart_lock", "sealed_letter", "heart_card", "twin_keys")


def _light_bulb(k: int = 0) -> list:
    """A light bulb: 0 lit, 1 gone out (the filament has parted)."""
    glass = [[-24, -44], [-30, -18], [-60, 14], [-62, 52], [-34, 88], [0, 98], [34, 88], [62, 52], [60, 14], [30, -18], [24, -44], [-24, -44]]
    wire = [[-14, -44], [-20, 20], [0, 0], [20, 20], [14, -44]] if k % 2 == 0 else [[-14, -44], [-24, 6], [-14, 16]]
    out = [(0, glass), (1, wire), (0, [[-22, -58], [22, -62]]), (0, [[-20, -74], [20, -78]]), (0, [[-10, -90], [10, -90]])]
    return out + ([(1, [[14, -44], [24, 2], [10, 26]])] if k % 2 else [])


def _dominoes(k: int = 0) -> list:
    """Who is next: a row of dominoes, 0 standing, 1 going over one after another."""
    leans = ((0, 0, 0, 0, 0), (62, 46, 30, 12, 0))[k % 2]
    out = []
    for i, (x, lean) in enumerate(zip((-88, -46, -4, 38, 80), leans)):
        box = [[-9, 0], [9, 0], [9, 104], [-9, 104], [-9, 0]]
        out += _all([(i % 2, box)], turn=-lean, dx=x - (12 if lean else 0), dy=-56 + (lean * 0.12))
    return out + [(2, [[-100, -60], [104, -60]])]


def _lipstick(k: int = 0) -> list:
    """A lipstick: wound down, then up."""
    up = (0, 26)[k % 2]
    return [(1, [[-30, -96], [30, -96], [30, -20], [-30, -20], [-30, -96]]), (1, [[-24, -20], [-24, 4], [24, 4], [24, -20]]),
            (0, [[-18, 4], [-18, 44 + up], [-6, 70 + up], [18, 56 + up], [18, 4]])]


def _hourglass(k: int = 0) -> list:
    """An hourglass: 0 with sand to run, 1 run out."""
    body = [[-58, 88], [58, 88], [46, 44], [7, 2], [46, -44], [58, -88], [-58, -88], [-46, -44], [-7, 2], [-46, 44], [-58, 88]]
    sand = [(1, [[-34, 36], [34, 36], [0, 4], [-34, 36]]), (1, [[0, 4], [0, -84]])] if k % 2 == 0 else [(1, [[-46, -84], [0, -34], [46, -84], [-46, -84]])]
    return [(0, body), (2, [[-76, 94], [76, 94]]), (2, [[-76, -94], [76, -94]])] + sand


def _signpost(k: int = 0) -> list:
    """A signpost with an arm each way, and then more ways than it had."""
    arm = lambda y, s, w: [[-8 * s, y - 14], [w * s, y - 14], [(w + 24) * s, y], [w * s, y + 14], [-8 * s, y + 14], [-8 * s, y - 14]]
    out = [(0, [[0, 96], [0, -96]]), (1, arm(66, 1, 62)), (2, arm(26, -1, 58))]
    return out + ([(1, arm(-14, 1, 44)), (0, [[-34, -96], [34, -96]])] if k % 2 else [(0, [[-34, -96], [34, -96]])])


def _barred_window(k: int = 0) -> list:
    """Somebody behind bars: 0 the bars shut, 1 pushed apart in the middle."""
    push = (0, 17)[k % 2]
    out = [(0, [[-96, 88], [96, 88]]), (0, [[96, -88], [-96, -88]])]
    for x in (-80, -48, -16, 16, 48, 80):
        bow = push * (1 if x > 0 else -1) * (1.0 if abs(x) < 20 else 0.45 if abs(x) < 50 else 0)
        out.append((0, [[x, 88], [x + bow, 0], [x, -88]] if bow else [[x, 88], [x, -88]]))
    return out + [(1, _arc(0, 34, 17, 20, -90, 270, 7)), (1, [[-34, -86], [-26, 0], [0, 14], [26, 0], [34, -86]])]


def _lone_figure(k: int = 0) -> list:
    """One small figure on a wide empty floor under a thin moon; on the second step one petal has come down."""
    figure = [(1, _arc(-40, 6, 9, 10, -90, 270, 6)), (1, [[-54, -72], [-40, -34], [-26, -72]]), (1, [[-40, -34], [-40, -4]]), (1, [[-56, -28], [-40, -10], [-24, -28]])]
    moon = _arc(52, 58, 34, 34, 60, 280, 8) + _arc(66, 58, 28, 30, 262, 78, 6)
    out = figure + [(0, moon + [moon[0]]), (0, [[-100, -74], [100, -74]])]
    return out + ([(2, [[16, -58], [6, -42], [20, -30], [30, -44], [16, -58]])] if k % 2 else [])


def _paper_boat(k: int = 0) -> list:
    """A paper boat: 0 afloat, 1 with its bow under."""
    lean, sink = ((0, 0), (-24, -14))[k % 2]
    boat = _all([(0, [[-92, 12], [-54, -46], [54, -46], [92, 12], [34, 12], [0, 80], [-34, 12], [-92, 12]]), (0, [[-34, 12], [34, 12]])], scale=0.92, turn=lean, dy=sink)
    sea = lambda y: [[-100, y], [-60, y + 12], [-20, y], [20, y + 12], [60, y], [100, y + 12]]
    return boat + [(1, sea((-54, -48)[k % 2])), (1, sea((-84, -80)[k % 2]))]


def _two_hearts(k: int = 0) -> list:
    """Two hearts: 0 overlapping, 1 drawn closer, the small one inside."""
    if k % 2 == 0:
        return [(0, _heart(0.62, -34, 14)), (1, _heart(0.62, 34, -14))]
    return [(0, _heart(1.0)), (1, _heart(0.5, 0, 0))]


def _text_message(k: int = 0) -> list:
    """A telephone with a message on it: another has come in on the second step."""
    out = [(0, [[-46, -96], [46, -96], [46, 96], [-46, 96], [-46, -96]]), (0, [[-12, 84], [12, 84]]),
           (1, [[-34, 62], [22, 62], [22, 34], [-20, 34], [-34, 20], [-34, 62]])]
    return out + [(2, [[34, 4], [-22, 4], [-22, -26], [20, -26], [34, -40], [34, 4]])] * (k % 2)


def _fingerprint(k: int = 0) -> list:
    """Evidence: a print under a magnifying glass."""
    ridges = [(1, _arc(-16, 14 - i * 4, r, r * 1.25, (200, 215, 160)[i], (-20, -35, 20)[i], 6)) for i, r in enumerate((40, 27, 13))]
    return _all([(0, _arc(-16, 16, 70, 70, -45, 315, 14)), (0, [[34, -34], [92, -92]])] + ridges + [(1, [[-16, 4], [-14, -40]])], dx=(0, 7)[k % 2], dy=(0, 6)[k % 2])


def _balance(k: int = 0) -> list:
    """Scales, weighing it up: they go down one side, then the other."""
    t = (-15, 15)[k % 2]
    y = lambda x: 62 + x * math.tan(math.radians(t))
    out = [(0, [[0, 84], [0, -86]]), (0, [[-40, -90], [40, -90]]), (0, [[-74, y(-74)], [74, y(74)]])]
    return out + [(1, [[x, y(x)], [x - 26, y(x) - 62], [x - 12, y(x) - 78], [x + 12, y(x) - 78], [x + 26, y(x) - 62], [x, y(x)]]) for x in (-74, 74)] + \
        [(1, [[x - 26, y(x) - 62], [x + 26, y(x) - 62]]) for x in (-74, 74)]


def _awning(k: int = 0) -> list:
    """A market stall: a striped awning with a scalloped edge over a full table."""
    edge = [[-96, 28], [-84, 12], [-64, 12], [-48, 28], [-36, 12], [-14, 12], [0, 28], [14, 12], [36, 12], [48, 28], [64, 12], [84, 12], [96, 28]]
    out = [(0, [[-96, 28], [-78, 84], [78, 84], [96, 28]]), (1, edge)] + [(1, [[x, 28], [x * 0.81, 84]]) for x in (-48, 0, 48)]
    out += [(0, [[-84, 10], [-84, -90]]), (0, [[84, 10], [84, -90]]), (0, [[-92, -40], [92, -40]])]
    return out + [(2, _arc(x, -27, 13, 13, -90, 270, 5)) for x in ((-52, -18, 18, 52), (-36, 0, 36))[k % 2]]


def _peach(k: int = 0) -> list:
    """A peach: 0 whole, with its leaf, 1 opened: the stone in one half, the hollow in the other."""
    body = [[4, 62], [-34, 74], [-74, 50], [-86, 4], [-64, -50], [-20, -82], [6, -88], [40, -74], [76, -34], [86, 12], [66, 56], [30, 74], [4, 62]]
    if k % 2 == 0:
        return [(0, body), (1, [[4, 62], [-12, 20], [-6, -30]]), (2, [[4, 62], [22, 98], [74, 100], [44, 74], [4, 62]])]
    out = []
    for x, y in ((-50, 16), (50, -16)):
        out.append((0, [[p * 0.56 + x, q * 0.56 + y] for p, q in body]))
    return out + [(1, [[-50, 36], [-66, 14], [-50, -14], [-36, 12], [-50, 36], [-52, 4]]), (2, _arc(50, -20, 17, 22, 90, 450, 7))]


def _cellar_steps(k: int = 0) -> list:
    """Steps going down into the dark, and a bare bulb over them that swings."""
    steps = [[-100, 40]]
    for i in range(5):
        steps += [[-60 + 34 * i, 40 - 26 * i], [-60 + 34 * i, 14 - 26 * i]]
    x = (26, 44)[k % 2]
    return [(0, steps + [[100, -90]]), (1, [[36, 100], [x, 58]]), (1, _arc(x, 42, 14, 16, 90, 450, 6)), (0, [[-100, 92], [-100, 40]])]


def _floor_plan(k: int = 0) -> list:
    """The plan of a house with a way in marked on it: on the second step the way has reached the cross."""
    walls = [[-20, -88], [-92, -88], [-92, 88], [92, 88], [92, -88], [16, -88]]
    rooms = [(0, [[-92, 10], [-30, 10]]), (0, [[6, 10], [92, 10]]), (0, [[24, 88], [24, 44]])]
    way = [[-2, -100], [-2, -48], [-10, -18], [-12, 28]] + ([[-54, 48]] if k % 2 else [])
    return [(0, walls)] + rooms + [(1, way), (2, [[-70, 66], [-42, 34]]), (2, [[-42, 66], [-70, 34]])]


def _card_back(k: int = 0) -> list:
    """A playing card lying face down: a lattice, no name on it."""
    out = [(0, [[-62, -92], [62, -92], [62, 92], [-62, 92], [-62, -92]]), (1, [[-46, 0], [0, 74], [46, 0], [0, -74], [-46, 0]]),
           (1, [[-46, 74], [46, -74]]), (1, [[46, 74], [-46, -74]])]
    return _all(out, turn=(-12, 14)[k % 2])


def _stage_mic(k: int = 0) -> list:
    """An old square stage microphone; it sings on the second step."""
    head = [[-34, 8], [-34, 72], [-18, 92], [18, 92], [34, 72], [34, 8], [18, -6], [-18, -6], [-34, 8]]
    out = [(0, head), (1, [[-34, 58], [34, 58]]), (1, [[34, 40], [-34, 40]]), (1, [[-34, 22], [34, 22]]), (0, [[0, -6], [0, -88]]), (0, [[-36, -92], [36, -92]])]
    return out + [(2, _arc(0, 42, r, r, a - 26, a + 26, 3)) for r in (62, 86) for a in (0, 180)] * (k % 2)


def _bowler_hats(k: int = 0) -> list:
    """The others: a row of bowler hats, all alike. The second step is one hat with a heart under it."""
    hat = [[-34, 0], [-22, -6], [22, -6], [34, 0], [20, 0], [20, 22], [10, 34], [-10, 34], [-20, 22], [-20, 0], [-34, 0]]
    if k % 2 == 0:
        return [(i % 2, [[x + p, y + q] for p, q in hat]) for i, (x, y) in enumerate(((-66, 26), (0, 26), (66, 26), (-34, -44), (34, -44)))]
    return [(0, [[1.9 * p, 1.9 * q + 26] for p, q in hat]), (1, _heart(0.46, 0, -44))]


def _flame_gate(k: int = 0) -> list:
    """The gate again with fire along its foot; the tongues change places."""
    ys = ((-30, -62, -14, -62, -30), (-54, -34, -44, -34, -54))[k % 2]
    fire = [[-88, -96]]
    for i, y in enumerate(ys):
        x = -70 + 35 * i
        fire += [[x - 8, y - 20], [x, y], [x + 8, y - 22], [x + 17, -88]]
    return [p for p in _torii(1) if p[0] == 0] + [(1, fire)]


MINE = {name: icons.Icon(draw, steps, move, note) for name, draw, steps, move, note in (
    ("katana", _katana, 3, {11: 60}, "a sword in its sheath, half drawn, drawn"),
    ("cherry_blossom", _blossom, 3, {6: 145}, "a notched five-petal blossom, turning and opening"),
    ("bouquet", _bouquet, 2, {11: 80}, "three roses in a paper cone; sways"),
    ("house_row", _house_row, 2, {11: 50}, "three gables; the lamps come on"),
    ("perfume_bottle", _perfume, 2, {11: 70}, "a square bottle and its spray"),
    ("cut_lemon", _lemon, 2, {6: 140}, "a lemon, then its two cut faces"),
    ("shoji", _shoji, 2, {11: 40}, "a sliding paper door, shut then thrown open"),
    ("profiles", _profiles, 2, {11: 50}, "two faces in profile, closer on the second step"),
    ("kitchen_tap", _tap, 2, {11: 60}, "a drop hangs on the tap, then falls"),
    ("tiptoe", _tiptoe, 2, {11: 60}, "two feet on their toes, stepping"),
    ("shut_eye", _shut_eye, 2, {11: 70}, "a closed lid, the lashes longer on the second step"),
    ("tv_static", _television, 2, {11: 90}, "an old television, then static"),
    ("fan_mask", _fan_mask, 2, {11: 50}, "eyes over an open fan; they look aside"),
    ("zen_garden", _zen_garden, 2, {11: 60}, "raked sand opening round a stone"),
    ("crossed_katanas", _crossed_katanas, 2, {8: 145}, "two swords cross, then the spark"),
    ("torii", _torii, 2, {11: 40}, "a shrine gate, the sun rising behind it"),
    ("fallen_rose", _fallen_rose, 2, {11: 50}, "a long rose in the air, then lying among its petals"),
    ("pause_sign", _pause, 2, {11: 40}, "the pause sign, held wider"),
    ("clapperboard", _clapperboard, 2, {11: 50}, "a clapperboard, open then shut"),
    ("couple_photo", _couple_photo, 2, {11: 50}, "a photograph of two people, then hung crooked"),
    ("linked_rings", _linked_rings, 2, {8: 145}, "two rings linked; the stone flashes"),
    ("heart_lock", _heart_lock, 2, {11: 60}, "a heart padlock, shut then sprung"),
    ("sealed_letter", _sealed_letter, 2, {11: 60}, "a letter sealed with a heart, then thrown askew"),
    ("heart_card", _heart_card, 2, {8: 150}, "the ace of hearts, turned"),
    ("twin_keys", _twin_keys, 2, {11: 80}, "two keys on one ring, swinging"),
    ("light_bulb", _light_bulb, 2, {11: 60}, "a bulb lit, then out"),
    ("domino_row", _dominoes, 2, {11: 40}, "a row of dominoes, then toppling"),
    ("lipstick_twist", _lipstick, 2, {11: 50}, "a lipstick wound down, then up"),
    ("sand_timer", _hourglass, 2, {6: 135}, "sand to run, then run out"),
    ("signpost", _signpost, 2, {11: 60}, "a signpost that grows another arm"),
    ("barred_window", _barred_window, 2, {11: 40}, "a figure behind bars, then the bars pushed apart"),
    ("lone_figure", _lone_figure, 2, {11: 40}, "a small figure under a thin moon; a petal comes down"),
    ("paper_boat", _paper_boat, 2, {11: 110}, "a paper boat afloat, then going down"),
    ("two_hearts", _two_hearts, 2, {11: 60}, "two hearts overlapping, then one inside the other"),
    ("text_message", _text_message, 2, {11: 60}, "a message on a phone, then the reply"),
    ("fingerprint", _fingerprint, 2, {11: 60}, "a print under a glass that moves over it"),
    ("weighing_up", _balance, 2, {11: 40}, "scales going down one side, then the other"),
    ("market_stall", _awning, 2, {11: 60}, "a striped stall, its fruit rearranged"),
    ("cut_peach", _peach, 2, {6: 140}, "a peach, then its halves and the stone"),
    ("cellar_steps", _cellar_steps, 2, {11: 60}, "steps down under a swinging bulb"),
    ("house_plan", _floor_plan, 2, {11: 40}, "a house plan; the way in reaches the cross"),
    ("card_back", _card_back, 2, {11: 50}, "a card face down, turned the other way"),
    ("stage_mic", _stage_mic, 2, {11: 70}, "an old stage microphone; it sings"),
    ("bowler_hats", _bowler_hats, 2, {11: 60}, "a row of the same hat, then one with a heart"),
    ("flame_gate", _flame_gate, 2, {11: 110}, "a shrine gate with fire along its foot"),
)}
icons.add(MINE, {name: (3, {"story"}) for name in MINE})


def P(name: str, k: int = 0, colors: tuple = SUN, size: float = 270, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    return icons.icon(name, k, colors, size, x, y, **how)


# --- blades in the air -------------------------------------------------------------------------------------------------

def whirl(count: int, colors, lean: float = 48, inner: float = 70, outer: float = 330) -> list[list[int]]:
    """A ring of blades, each leaning off the radius: a turbine of strokes round an empty middle."""
    out = []
    for i in range(count):
        a, b = 2 * math.pi * i / count, 2 * math.pi * i / count + math.radians(lean)
        out += motion.segs([((inner * math.cos(a), inner * math.sin(a)), (outer * math.cos(b), outer * math.sin(b)))], colors[i % len(colors)])
    return out


def slant(count: int, colors, angle: float = 58, width: float = 300) -> list[list[int]]:
    """Parallel strokes across the whole wall, like a page of cuts."""
    out = []
    for i in range(count):
        off = width * (2 * i / (count - 1) - 1)
        u = math.radians(angle)
        out += blade(angle, colors[i % len(colors)], at=(-off * math.sin(u), off * math.cos(u)))
    return out


def crescents(colors, k: int = 0) -> list[list[int]]:
    """The trail a sword leaves: three crescents, one inside the other."""
    parts = []
    for i, r in enumerate((98, 70, 42)):
        a0 = 40 + 120 * i + 60 * k
        parts.append((i, _arc(0, 0, r, r, a0, a0 + 170, 8) + _arc(0, 0, r * 0.9, r * 0.82, a0 + 150, a0 + 20, 5)))
    return icons.render(parts, colors, 330)


def throwing_star(colors, points: int = 4) -> list[list[int]]:
    """A four-pointed star with a hole, thrown."""
    n = points * 2
    rim = [[(100 if i % 2 == 0 else 30) * math.cos(math.pi * i / points + (0 if i % 2 == 0 else 0.35)), (100 if i % 2 == 0 else 30) * math.sin(math.pi * i / points + (0 if i % 2 == 0 else 0.35))]
           for i in range(n + 1)]
    return icons.render([(0, rim), (1, _arc(0, 0, 13, 13, 0, 360, 6))], colors, 325)


def iaido(a=WHITE, b=GOLD, k=0):
    """Eight strokes, each from another angle and every second one doubled; the room is dark for one step in four."""
    angles = ((56, 20, 44, 8, 62, 32), (12, 46, 28, 60, 4, 38))[k % 2]
    out = []
    for i, angle in enumerate(angles):
        out.append(spec((motion.DASH, motion.X)[i % 2], color=(a, b)[i % 2], rotate=(angle, (216, 236)[k % 2])[i % 2], vmove=(236, 0)[i % 2]))
        if i % 3 == 2:
            out.append(OFF)
    return out


def storm(a=WHITE, b=RED, k=0):
    """The whole room turning: five loose blades, shards, the full star, wedges, each against the one before."""
    pics = (motion.BLADES, motion.SHARDS, motion.STAR8, motion.WEDGES, motion.BLADES, motion.PINWHEEL, motion.STAR8, motion.SHARDS)
    return [spec(pics[(i + 3 * k) % 8], color=(a, b)[i % 2], rotate=(184, 250)[(i + k) % 2], hflip=(0, 0, 178, 0)[i % 4]) for i in range(8)]


def stack(a=WHITE, b=RED, k=0):
    """The strokes add up: one, two, four, eight, twelve, then the turbine."""
    pics = (motion.LINE, motion.X, motion.STAR4, motion.STAR8, motion.STAR12, motion.WEDGES, motion.PINWHEEL, motion.SHARDS)
    return [spec(p, color=(a, b)[i // 2 % 2], rotate=(64 - 7 * i) % 65 if i < 4 else (226, 246)[(i + k) % 2], zoom=(0, 0, 0, 200)[i % 4],
                 hmove=(214, 0)[(i + k) % 2]) for i, p in enumerate(pics)]


def steel_rain(a=WHITE, b=GOLD, k=0):
    """Two strokes at a time, side by side on the slant, falling through; a cross where they meet."""
    lean = (54, 12)[k % 2]
    return [spec((motion.RAILS, motion.RAILS, motion.X, motion.SIDES)[i % 4], color=b if i % 4 > 1 else a, rotate=(lean, 200, 226, 240)[i % 4], size=(44, 44, 0, 44)[i % 4], vmove=(242, 0)[i % 2],
                 hmove=(0, 212)[i % 2]) for i in range(8)]


def parry(a=WHITE, b=RED, k=0):
    """Two blades meet and part: an X, flat, a cross, flat, with a flash of the star when they strike."""
    return [spec((motion.X, motion.LINE, motion.CROSS, motion.STAR12)[i % 4], color=b if i % 4 == 3 else a, rotate=(64 - 9 * i + 5 * k) % 65,
                 zoom=(0, 0, 0, 236)[i % 4], vflip=(0, 172, 0, 0)[i % 4], vmove=(0, 210)[k % 2]) for i in range(8)]


def shuriken(a=GOLD, b=WHITE, k=0):
    """Throwing stars: a four-point star flat out, crossing the room."""
    return [spec((motion.STAR4, motion.STAR5)[(i // 2 + k) % 2], color=(a, b)[i % 2], size=(40, 90)[i % 2], rotate=(244, 252)[i % 2], hmove=(226, 0)[k % 2],
                 vmove=(0, 226)[k % 2]) for i in range(6)]


def in_colour(specs: list[tuple], k: int = 0) -> list[tuple]:
    """A pattern with a new colour on every lit step."""
    out, i = [], k
    for s in specs:
        if s is OFF:
            out.append(s)
        else:
            out.append((s[0], s[1], {**s[2], "color": motion.RAINBOW[i % 7]}))
            i += 1
    return out


def mark(kind: str, colors=SUN) -> tuple[list[list[int]], dict]:
    """The A-Knot in this film: never the same way twice."""
    knot = lambda size, y=0, budget=42: brand.knot("white", size=size, y=y, budget=budget)
    if kind == "moon":          # behind it a full disc, like a poster's sun
        return art.combine(icons.render([(0, _arc(0, 0, 100, 100, 90, 450, 16))], colors, 320), knot(370)), {8: 150}
    if kind == "blossom":       # sitting in the flower
        return art.combine(icons.render([_blossom(1)[0]], ("red",), 335), knot(210)), {6: 0, 11: 70}
    if kind == "blades":        # inside the turbine
        return art.combine(whirl(9, colors, 40, 215, 330), knot(330)), {8: 158}
    if kind == "crossed":       # over two strokes that stop short of it
        rays = [((s * 332, t * 332), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)]
        return art.combine(motion.segs(rays, colors[0]), knot(400, budget=50)), {7: 160}
    raise ValueError(kind)


# --- the score ------------------------------------------------------------------------------------------------------------

class Score(motion.Score):
    """The cue list being written, plus this song's moves. Anything there is no time to send is noted in `missed`."""

    def __init__(self, page: list[str]) -> None:
        super().__init__(G, bar, DARK)
        self.page, self.missed, self.cuts = page, [], 0

    def word(self, name: str) -> str | None:
        """One of WORDS from the page if it is exactly the word that was chosen, else None."""
        at, pos, want = WORDS[name]
        said = tokens(self.page[at]) if len(self.page) == len(ONSETS) else []
        found = said[pos] if -len(said) <= pos < len(said) else ""
        return found.upper() if digest(found) == want else None

    def room(self, at: float) -> int:
        """The most points a frame landing at `at` may have with SLACK to spare after the cue before it."""
        last = self.last(at)
        if last is None:
            return art.DRAW_POINT_BUDGET
        writes = int((at - last.at - show.COMMAND_GAP_SECONDS - SLACK) / show.command_seconds("00") + 1e-6)
        return max(0, min(art.DRAW_POINT_BUDGET, (writes * motion.WRITE_BYTES - motion.FRAME_BYTES) // motion.POINT_BYTES))

    def pic(self, n: float, beat: float, label: str, points, move: dict, least: float = 0.8, **tags):
        """One frame, whole on bar n + beat; thinned a little if the wire is short, left out (and noted) if very."""
        at, points = bar(n, beat), fit(points)
        room = self.room(at)
        if len(points) > room:
            if room < max(4, least * len(points)):
                self.missed.append(f"{where(at)}: {label} ({len(points)} points, room for {room})")
                return None
            points = motion.shape_fit(points, room)
        return self._add(show.frame(at, label, points, move), **{"text": None, **tags})

    def lit(self, n: float, beat: float, label: str, specs: list[tuple], beats: float = 4, **tags):
        """Beams on bar n + beat as a list locked to `beats`; thinned to every other step if the wire is short."""
        while True:
            scenes = G.fit(specs, beats)
            if self._sendable(cue := show.program(bar(n, beat), label, scenes)):
                return self._add(cue, scenes=scenes, **tags)
            if len(specs) <= 4:
                self.missed.append(f"{where(cue.at)}: {label} (no time to send the list)")
                return None
            specs = specs[::2]

    def _sendable(self, cue: show.Cue) -> bool:
        """Is there time for this list? One that follows another list is a single command (show.chain)."""
        last = self.last(cue.at)
        if last is None:
            return True
        commands = cue.commands[:1] if show.is_program(last) else cue.commands
        return cue.at - show.cue_seconds(commands) - last.at >= show.COMMAND_GAP_SECONDS + SLACK

    def lib(self, n: float, beat: float, name: str, colors=SUN, beats: float = 4, k: int = 0, move: dict | None = None):
        """A look from the shared library."""
        from .. import library                  # it loads every song, so not at the top
        step = library.get(name).steps(grid=G, beats=beats, colors=colors, k=k)[0]
        if step.scenes is None:
            still = {i: v for i, v in (step.motion or {}).items() if i != 5}
            return self.pic(n, beat, name, step.points, move or still or {11: 70}, look=name)
        cue = show.program(bar(n, beat), name, step.scenes)
        if self._sendable(cue):
            return self._add(cue, scenes=step.scenes, look=name)
        self.missed.append(f"{where(cue.at)}: {name} (no time to send it)")
        return None

    FALLS = ({6: 164}, {8: 176}, {6: 230}, {7: 176})         # how the two halves go: turning, or tumbling over

    def cut(self, n: float, beat: float, label: str, points, angle: float, gap: float = 124, slide: float = 90, tip: float = 7,
            move: dict | None = None, edge: str = "white", leaves=("red",), at: tuple[float, float] = (0, 0), **tags):
        """The stroke lands: the picture in two along `angle`, the blade alight in the gap, and as many petals falling
        through as there is still room for (up to four)."""
        self.cuts += 1
        frame = blade(angle, edge, at=at) + halves(points, angle, gap, slide, tip, at)
        frame += petals(min(4, max(0, self.room(bar(n, beat)) - len(frame)) // 5), self.cuts, leaves, angle)
        return self.pic(n, beat, f"{label}, cut in two", frame, move or self.FALLS[self.cuts % len(self.FALLS)], cut=True, **tags)

    def stroke(self, n: int, colors=("white",), spin: int = 0) -> None:
        """A return: black, then nothing but the blade, exactly on the downbeat; DROPS says how many strokes."""
        count = DROPS[n]
        frame = [p for i in range(count) for p in blade(58 + (180 / count) * i, colors[i % len(colors)])]
        cue = show.encode(show.frame(bar(n), f"THE BLADE: {count} stroke{'s' * (count > 1)} out of the dark", frame, {6: spin} if spin else {11: 30}))
        self.dark(bar(n) - cue.seconds - DARK, f"black before bar {n}")
        self._add(cue, text=None, strokes=count)


def fit(points: list[list[int]], reach: float = 336) -> list[list[int]]:
    """Shrink a frame about the centre until it is inside the wall."""
    most = art.frame_bounds(points)
    return points if most <= reach else art.shift(points, scale=reach / most)


def title(scheme: str = "white", height: float = 150, budget: int = 90) -> list[list[int]]:
    return motion.lettering(NAME[0], "Futural", scheme, height, y=112, budget=budget // 2, width=300) + \
        motion.lettering(NAME[1], "Futural", scheme, height, y=-112, budget=budget // 2, width=300)


def big(text: str, scheme: str, height: float = 190, budget: int = 60, y: float = 0, width: float = 300) -> list[list[int]]:
    return motion.lettering(text, "Futural", scheme, height, y=y, budget=budget, width=width)


def _titles(s: Score) -> None:
    """Bars 0-3. The sword comes out of its sheath, two names, the title; the first word anybody sings cuts it in two."""
    s.dark(-1.0, "dark")
    s.pic(0, 0, "Titles: a sword in its sheath", P("katana", 0, SNOW, 320), {11: 40}, names=("katana",))
    s.pic(0, 2, "Titles: it is drawn", P("katana", 2, SNOW, 320), {11: 60}, names=("katana",))
    s.pic(1, 0, "Titles: the singer", big(CREDITS[0], "white", 230) + blade(0, "red", at=(0, -210)), {11: 40}, text=CREDITS[0])
    s.pic(1, 2, "Titles: the guest", big(CREDITS[1], "white", 150, 80) + blade(0, "red", at=(0, 170)), {11: 40}, text=CREDITS[1])
    s.pic(2, 0, "Titles: the film", title("gold", 175), {11: 50}, text=" ".join(NAME))
    s.cut(2, 3.4, "Titles: the first voice: the title", title("gold", 175), 24, 130, 90, 0, {11: 150}, text=" ".join(NAME), role=0)
    s.pic(3, 1.0, "Titles: a blossom in its place, turning", P("cherry_blossom", 0, ("red", "white"), 250), {6: 142}, names=("blossom",))
    s.pic(3, 2.1, "Titles: the second aside: a heart", icons.render([(0, _heart(1.0))], ("red",), 250), {11: 60}, role=0, names=("heart",))


def _verse1(s: Score) -> None:
    """Bars 4-19: the storyboard. Yellow and white; red comes in with the scream at bar 12."""
    y, r = SUN, HOT
    s.stroke(4, spin=226)
    s.pic(4, 1.05, "Verse 1: a second stroke across the first", whirl(6, ("yellow", "white"), 30), {6: 206})
    s.pic(4, 2.55, "Line 1: a bouquet", P("bouquet", 0, ("red", "yellow", "white"), 300), {8: 142}, role=1, names=("bouquet",))
    s.cut(5, 0.15, "Line 2: the bouquet", P("bouquet", 0, ("red", "yellow", "white"), 250), 14, role=2)
    s.pic(5, 1.95, "Line 2: a smart row of houses", P("house_row", 1, y, 300), {11: 120}, role=2, names=("houses",))
    s.lit(5, 3.6, "Verse 1: strokes from every side", iaido(WHITE, GOLD, 0), 2)
    s.pic(6, 1.5, "Line 3: a bottle of scent", P("perfume_bottle", 0, y, 280), {8: 144}, role=3, names=("perfume",))
    s.cut(6, 3.3, "Line 3: the bottle", P("perfume_bottle", 1, y, 250), 38, role=3)
    s.pic(7, 1.3, "Line 4: a lemon", P("cut_lemon", 0, y, 270), {6: 138}, role=4, names=("lemon",))
    s.pic(7, 2.6, "Line 4: and its two halves, blade between", blade(64) + P("cut_lemon", 1, y, 300), {6: 150}, role=4, names=("lemon halves",), cut=True)
    pts, move = mark("crossed", y)
    s.pic(8, 0.4, "The A-Knot between four blades", pts, move, look="mark:crossed")
    s.pic(8, 2.4, "Line 5: a paper door, shut", P("shoji", 0, y, 270), {11: 40}, role=5, names=("door",))
    s.pic(9, 0.2, "Line 6: two faces in profile, at a window", P("profiles", 0, y, 280), {11: 40}, role=6, names=("profiles",))
    s.pic(9, 1.6, "Line 6: closer", P("profiles", 1, ("white", "red"), 290), {11: 120}, role=6, names=("profiles",))
    s.pic(9, 3.0, "Line 6: a tap, dripping", P("kitchen_tap", 0, y, 270), {11: 130}, role=6, names=("tap",))
    s.pic(10, 0.9, "Line 7: the door thrown open", P("shoji", 1, ("white", "yellow", "yellow"), 320), {8: 140}, role=7, names=("door",))
    s.pic(10, 2.3, "Line 7: tiptoes", P("tiptoe", 0, y, 300), {11: 140}, role=7, names=("tiptoe",))
    s.pic(11, 0.0, "Line 8: an eye, looking away", icons.icon("eye", 1, ("white", "yellow"), 280), {11: 110}, role=8, names=("eye",))
    s.pic(11, 1.4, "Line 8: it stares", icons.icon("eye", 0, ("yellow", "white"), 330), {11: 30}, role=8, names=("eye",))
    s.pic(11, 3.4, "Line 8: and shuts", P("shut_eye", 0, y, 310), {11: 50}, role=8, names=("shut eye",))
    # red comes in
    s.pic(12, 0.7, "Line 9: a figure in the doorway, a stroke either side", icons.icon("person", 0, ("red", "white"), 220) + motion.posts((-240, 240), "yellow"),
          {8: 146}, role=9, names=("figure",), least=0.7)
    s.pic(12, 2.1, "Line 9: a television", P("tv_static", 0, y, 280), {8: 140}, role=9, names=("television",))
    s.cut(12, 3.6, "Line 9: the noise: static, the set", P("tv_static", 1, r, 250), 32, move={11: 230}, role=9)
    s.pic(13, 1.5, "Line 10: a pair of eyes over a fan", P("fan_mask", 0, ("yellow", "red", "white"), 300), {11: 110}, role=10, names=("fan",))
    s.pic(13, 3.1, "Line 10: calm: raked sand round a stone", P("zen_garden", 0, y, 290), {11: 50}, role=10, names=("sand garden",))
    s.pic(14, 1.1, "Line 11: a sword half out of its sheath", P("katana", 1, r, 330), {6: 136}, role=11, names=("katana",))
    s.pic(14, 2.6, "Line 11: another answers it: crossed, and the spark", P("crossed_katanas", 1, ("white", "red", "yellow"), 310), {8: 150}, role=11, names=("crossed swords",))
    s.pic(15, 0.4, "Line 12: an hourglass", P("sand_timer", 0, y, 270), {6: 140}, role=12, names=("hourglass",))
    s.pic(15, 1.9, "Line 12: a shrine gate, the sun coming up in it", P("torii", 0, ("red", "yellow"), 300), {11: 40}, role=12, names=("gate",))
    s.pic(16, 1.05, "Line 13: a red stare across a blade", icons.icon("eyes", 3, ("red", "yellow"), 320, y=60) + blade(0, at=(0, -90), belly=9), {11: 110}, role=13, names=("eyes",))
    s.pic(16, 3.2, "Line 13: a heart in the pupil of an eye", icons.render([icons.ICONS["eye"].draw(0)[0], (1, _heart(0.36, 0, 2))], ("white", "red"), 325), {8: 142},
          role=13, names=("heart", "eye"))
    s.pic(17, 1.7, "Line 14: a flash", whirl(16, ("white", "yellow"), 0, 60), {6: 238}, role=14, names=("flash",))
    s.pic(17, 3.1, "Line 14: a throwing star", throwing_star(("red", "white")), {6: 250}, role=14)
    s.pic(18, 0.6, "Line 15: blades criss-crossed", slant(5, ("white", "yellow"), 45, 200) + slant(5, ("red", "yellow"), 135, 200), {8: 160}, role=15, names=("crossed blades",))
    s.pic(18, 2.2, "Line 15: a rose, falling", P("fallen_rose", 0, ("red", "yellow", "white"), 270), {6: 196}, role=15, names=("rose",))
    s.pic(18, 3.85, "Line 16: everything stops: the pause sign", P("pause_sign", 0, ("yellow", "yellow"), 280), {11: 20}, role=16, names=("pause",))
    s.pic(19, 1.6, "Line 16: a clapperboard", P("clapperboard", 0, ("white", "yellow", "red"), 270), {8: 140}, role=16, names=("clapperboard",))




def _whirls(s: Score, n: int, k: int, colors) -> None:
    """Beat 1 of a hook bar, straight after the cut: blades in the air, another shape each time."""
    looks = (("a turbine of blades", whirl(14, colors), {6: 236}), ("the trail of the sword", crescents(colors, k), {6: 246}),
             ("a page of strokes, turning over", slant(8, colors, 58), {7: 214}), ("a throwing star", throwing_star(colors), {6: 252}),
             ("a turbine the other way", whirl(16, colors, -52), {6: 170}), ("strokes both ways", slant(5, colors[:2], 40) + slant(5, colors[1:], 130), {8: 216}))
    what, points, move = looks[k % len(looks)]
    s.pic(n, 0.85, f"The hook: {what}", points, move, whirl=k)


def _phrase(s: Score, n: int, label: str, whole, angle: float, tip: float = 7, role: int | None = None, beat: float = 2.0, on: float = 3.5,
            move: dict | None = None, after: dict | None = None, broken=None, **tags) -> None:
    """Ready on beat 3, the cut on the held word half a beat before the bar line."""
    s.pic(n, beat, f"{label}: ready", whole, move or {8: 154}, role=role, **tags)
    s.cut(n, on, label, broken or whole, angle, tip=tip, move=after, role=role, **tags)


def _keepsake(s: Score, n: int, k: int, colors, role: int) -> None:
    """The first phrase of the hook, about the one it is sung to: a keepsake of two people, a different one each time."""
    name = KEEPSAKES[k]
    _phrase(s, n, f"The hook, keepsake {k + 1} of {len(KEEPSAKES)}: {name.replace('_', ' ')}", P(name, 0, colors, 262), (90, 62, 118, 28, 146, 78)[k], role=role,
            keepsake=name, broken=P(name, 1, colors, 246))


def _hook1(s: Score) -> None:
    """Bars 20-27: the hook. Yellow and red."""
    c, w = HOT, ("yellow", "white", "red")
    s.stroke(20, ("red", "white"), spin=244)
    _keepsake(s, 20, 0, w, 18)
    _whirls(s, 21, 0, c)
    _phrase(s, 21, "The hook, phrase 2: a light bulb", P("light_bulb", 0, w, 270), 28, role=18, names=("bulb",))
    _whirls(s, 22, 1, c)
    _phrase(s, 22, "The hook, phrase 3: a row of dominoes, going over", P("domino_row", 0, w, 290), 12, role=19, broken=P("domino_row", 1, w, 270), names=("dominoes",))
    _whirls(s, 23, 2, c)
    _phrase(s, 23, "The hook, phrase 4: a signpost with too many arms", P("signpost", 0, w, 270), 56, role=19, broken=P("signpost", 1, w, 250), names=("signpost",))
    _whirls(s, 24, 3, c)
    _keepsake(s, 24, 1, w, 20)
    _whirls(s, 25, 4, c)
    heart = icons.render([(0, _heart(1.0))], ("red",), 260)
    _phrase(s, 25, "The hook, phrase 6: a heart", heart, 62, role=20, on=3.25, names=("heart",))
    s.pic(26, 0.6, "The hook, phrase 6: the heart closes up again, whole", heart + petals(4, 9, ("white",), 62, spread=300), {8: 150}, role=20, names=("healed heart",))
    s.pic(26, 2.0, "The hook, phrase 7: somebody behind bars", P("barred_window", 0, w, 300), {11: 150}, role=21, names=("bars",))
    s.cut(26, 3.6, "The hook, phrase 7: nobody there any more, only the bars", icons.render([p for p in _barred_window(0) if p[0] == 0], w, 260), 8, tip=3, move={7: 150}, role=21)
    pts, move = mark("moon", ("yellow",))
    s.pic(27, 1.0, "The A-Knot against a full moon", pts, {8: 158}, look="mark:moon", least=0.7)
    s.pic(27, 2.6, "The hook, phrase 7: one small figure under a thin moon", P("lone_figure", 0, ("white", "yellow", "red"), 320), {11: 30}, role=21, names=("lone figure",))


def _verse2(s: Score) -> None:
    """Bars 28-35: white and red, colder. The drums drop out for bar 32 and the peach stays out of reach."""
    c = ("white", "red", "yellow")
    s.lit(28, 0.4, "Verse 2: two blades meet and part", parry(WHITE, RED, 0), 3)
    s.pic(28, 3.4, "Verse 2, line 1: a paper boat, going down", P("paper_boat", 1, c, 300), {11: 170}, role=22, names=("boat",))
    s.lib(29, 0.9, "haze:three_planes", ("white", "red"), move={7: 200})
    s.pic(29, 2.4, "Verse 2, line 2: two hearts", P("two_hearts", 0, ("white", "red"), 280), {8: 150}, role=23, names=("two hearts",))
    s.cut(29, 3.6, "Verse 2, line 2: the hearts", P("two_hearts", 0, ("white", "red"), 260), 118, role=23)
    s.pic(30, 0.7, "Verse 2, line 3: a message on a phone", P("text_message", 0, c, 270), {8: 146}, role=24, names=("phone",))
    s.pic(30, 1.9, "Verse 2, line 3: a print under a glass", P("fingerprint", 0, c, 290), {11: 130}, role=24, names=("fingerprint",))
    s.pic(30, 3.15, "Verse 2, line 3: the glass moves over it", P("fingerprint", 1, ("yellow", "red"), 310), {11: 150}, role=24, names=("fingerprint",), least=0.7)
    s.pic(31, 0.7, "Verse 2, line 4: scales", P("weighing_up", 0, c, 280), {11: 140}, role=25, names=("scales",), least=0.7)
    s.pic(31, 2.1, "Verse 2, line 4: hazard tape across the wall", _tape(), {7: 140}, role=25, names=("tape",))
    s.dark(bar(32, -0.02), "the drums stop: black")
    s.pic(32, 1.75, "Verse 2, line 5: a hand, and a peach just past it", icons.icon("hand", 0, ("white",), 170, x=-90, y=-150) + P("cut_peach", 0, ("yellow", "red", "white"), 105, x=130, y=190),
          {11: 40}, role=26, names=("hand", "peach"))
    s.pic(33, 0.0, "Verse 2, line 6: the drums are back: a market stall", P("market_stall", 0, ("white", "red", "yellow"), 310), {11: 140}, role=27, names=("stall",))
    s.pic(33, 2.0, "Verse 2, line 6: the peach", P("cut_peach", 0, ("yellow", "red", "white"), 280), {6: 138}, role=27, names=("peach",))
    s.pic(33, 3.3, "Verse 2, line 6: down to the stone", blade(64) + P("cut_peach", 1, ("yellow", "red", "white"), 310), {6: 146}, role=27, names=("peach halves",), cut=True)
    s.pic(34, 0.5, "Verse 2, line 7: cellar steps, a bare bulb", P("cellar_steps", 0, ("white", "yellow"), 300), {11: 130}, role=28, names=("steps",), least=0.75)
    s.pic(34, 1.7, "Verse 2, line 7: the plan of a house", P("house_plan", 1, c, 290), {8: 138}, role=28, names=("plan",))
    s.pic(34, 3.3, "Verse 2, line 8: a card lying face down", P("card_back", 0, c, 290), {8: 150}, role=29, names=("card",))
    s.pic(35, 0.7, "Verse 2, line 8: a stage microphone", P("stage_mic", 1, c, 280), {11: 150}, role=29, names=("microphone",), least=0.75)
    s.pic(35, 2.1, "Verse 2, line 8: a loudspeaker, on the beat", icons.icon("speaker", 3, ("white", "red"), 280), {11: 180}, role=29, names=("speaker",))


def _tape() -> list[list[int]]:
    """Two bands of hazard tape, crossed."""
    out = []
    for angle in (18, -22):
        u, w = math.radians(angle), 34
        nx, ny = -math.sin(u) * w, math.cos(u) * w
        out += blade(angle, "yellow", at=(nx, ny)) + blade(angle, "yellow", at=(-nx, -ny))
        for i in range(-4, 5):
            x, y = 72 * i * math.cos(u), 72 * i * math.sin(u)
            out += motion.segs([((x - nx - 14, y - ny), (x + nx + 14, y + ny))], ("red", "white")[angle < 0])
    return out


def _calm(s: Score) -> None:
    """Bars 36-39: no drums. A built-in lotus opens; the others, and the one; a lock; strokes gather, then black."""
    s.lib(35, 3.9, "prog:animation_a:26", ("white",), 8)
    s.pic(38, 0.0, "Calm, line 2: the others: a row of the same hat", P("bowler_hats", 0, ("white", "yellow"), 300), {11: 50}, role=31, names=("hats",))
    s.cut(38, 1.5, "Calm, line 3: the row", P("bowler_hats", 0, ("white", "yellow"), 280), 0, 120, 90, 4, role=32)
    s.pic(38, 3.0, "Calm, line 3: one hat, one heart", P("bowler_hats", 1, ("white", "red"), 290), {11: 40}, role=32, names=("hat", "heart"))
    strokes_ = lambda i: spec((motion.DASH, motion.X, motion.STAR8, motion.BLADES)[min(i, 3)], color=(WHITE, RED)[i % 2], rotate=(56, 200, 226, 246)[min(i, 3)])
    scenes = G.riser(strokes_, 2.0, 0.3, 0.1)
    s._add(show.program(bar(39, 0.75), "Calm, line 4: strokes gathering, faster and faster", scenes), scenes=scenes)


def _hook2(s: Score) -> None:
    """Bars 40-47: the hook in red. Its words are cut now, where the page has them."""
    c, w = ("red", "white", "yellow"), ("red", "yellow", "white")
    s.stroke(40, ("red", "white", "yellow"), spin=248)
    _keepsake(s, 40, 2, w, 35)
    _whirls(s, 41, 4, c)
    said = s.word("phrase 2")
    if said:
        _phrase(s, 41, "The hook again, phrase 2: its word", big(said, "fire", 230, 44), 20, role=35, text=said, move={11: 130}, tip=3, after={6: 162})
    else:
        _phrase(s, 41, "The hook again, phrase 2: the bulb, out", P("light_bulb", 1, w, 270), 152, role=35, names=("bulb",))
    _whirls(s, 42, 5, c)
    _phrase(s, 42, "The hook again, phrase 3: a lipstick", P("lipstick_twist", 1, w, 290), 152, role=36, names=("lipstick",))
    pts, move = mark("blossom")
    s.pic(43, 1.0, "The A-Knot in a blossom", pts, move, look="mark:blossom", least=0.7)
    said = s.word("phrase 4")
    if said:
        _phrase(s, 43, "The hook again, phrase 4: its word", big(said, "alarm", 230, 48), 160, role=36, text=said, move={11: 130}, tip=3, after={6: 226}, beat=2.2)
    else:
        _phrase(s, 43, "The hook again, phrase 4: a map pin", icons.icon("pin", 0, w, 270), 34, role=36, names=("pin",), beat=2.2)
    _whirls(s, 44, 1, c)
    _keepsake(s, 44, 3, w, 37)
    _whirls(s, 45, 3, c)
    said = s.word("phrase 6")
    if said:
        _phrase(s, 45, "The hook again, phrase 6: its word", big(said, "white", 240, 44), 62, role=37, on=3.25, text=said, move={11: 130}, tip=0, after={7: 172})
        s.pic(46, 0.6, "The hook again, phrase 6: the word closes up again, a heart round it",
              big(said, "white", 110, 40, y=10, width=180) + icons.render([(0, _heart(1.0))], ("red",), 330), {11: 160}, role=37, text=said, least=0.7)
    else:
        _phrase(s, 45, "The hook again, phrase 6: a heart in a heart", P("two_hearts", 1, ("red", "yellow"), 280), 62, role=37, on=3.25, names=("heart",))
        s.pic(46, 0.6, "The hook again, phrase 6: whole again", P("two_hearts", 1, ("red", "white"), 310), {8: 150}, role=37, names=("healed heart",))
    s.pic(46, 2.0, "The hook again, phrase 7: behind bars", P("barred_window", 0, w, 300), {11: 150}, role=38, names=("bars",))
    s.pic(46, 3.6, "The hook again, phrase 7: the bars pushed apart", P("barred_window", 1, ("yellow", "red"), 320), {11: 190}, role=38, names=("bars",), least=0.75)
    said = s.word("phrase 7")
    if said:
        s.pic(47, 1.95, "The hook again, phrase 7: its word, over a wide floor", big(said, "white", 150, 56, y=-10, width=250) + blade(0, "red", at=(0, -170)), {11: 90}, role=38, text=said)
    else:
        s.pic(47, 1.95, "The hook again, phrase 7: one small figure, a petal", P("lone_figure", 1, ("yellow", "white", "red"), 320), {11: 30}, role=38, names=("lone figure",), least=0.75)


def _peak(s: Score) -> None:
    """Bars 48-55: the room full of blades, for the haze. Every colour to bar 52, then yellow, white and red; bar 55
    is the drums stopping dead: petals come down, one stroke at floor level, black."""
    six = lambda i=0: SIX[i:] + SIX[:i]
    s.stroke(48, six(), spin=240)
    s.pic(48, 1.05, "Every colour: thirteen blades", whirl(13, six()), {6: 176})
    s.lit(48, 2.6, "Every colour: the strokes stack up", in_colour(stack()), 2)
    said = s.word("phrase 6")
    flower = _spectrum(icons.render([_blossom(1)[0]], ("red",), 335))
    if said:
        s.pic(49, 0.4, "Every colour: why: a word in a blossom", flower + big(said, "rainbow", 115, 40, width=170), {11: 60}, role=39, text=said, names=("blossom",))
    else:
        s.pic(49, 0.4, "Every colour: a blossom in a blossom", flower + art.shift(flower, scale=0.5), {6: 160}, role=39, names=("blossom",))
    s.lit(49, 2.0, "Every colour: the room turns", in_colour(storm()), 2)
    s.lib(50, 0, "prog:arcs:46:spin")
    s.lit(50, 2, "Every colour: blades meet and part", in_colour(parry(), 3), 2)
    s.lib(51, 0.2, "logo:knot_rainbow", SIX, move={8: 200})
    s.lit(51, 2.0, "Every colour: throwing stars", in_colour(shuriken(), 4), 2)
    y = ("yellow", "white")
    s.lib(52, 0.0, "haze:scissor_planes", y, move={7: 226})
    s.pic(52, 1.2, "A room of blades: a page of strokes, turning over", slant(10, y, 58), {7: 208})
    s.lit(52, 3.0, "A room of blades: steel rain", steel_rain(WHITE, GOLD, 1), 1)
    s.lit(53, 0.0, "A room of blades: the room turns", storm(GOLD, WHITE, 1), 2)
    s.lit(53, 2.0, "A room of blades: steel rain, the other way", steel_rain(GOLD, WHITE, 0), 2)
    s.lit(54, 0.0, "A room of blades: strokes from every side, red", iaido(WHITE, RED, 1), 2)
    s.lit(54, 2.0, "A room of blades: the room turns, red", storm(RED, WHITE, 2), 1.9)
    s.pic(55, 0.5, "The drums stop: petals coming down", petals(11, 3, ("red", "white"), size=34, spread=300), {10: 0, 11: 90}, role=46, names=("petals",))
    s.pic(55, 2.1, "The drums stop: one stroke, at floor level", blade(0, "white", at=(0, -120), belly=7) + petals(3, 5, ("red",), 0, spread=200), {11: 30}, role=46)


def _spectrum(points: list[list[int]]) -> list[list[int]]:
    """A stroke that changes colour as it goes, four points at a time."""
    return [[p[0], p[1], art.COLORS[SIX[(i // 4) % 6]] if p[2] else 0, p[3]] for i, p in enumerate(points)]


def _hook3(s: Score) -> None:
    """Bars 56-63: the last hook. The same drill, but nothing closes up again. Then the fire, and the floor."""
    c, w = ("yellow", "white", "red"), ("yellow", "red", "white")
    s.stroke(56, ("red",), spin=236)
    _keepsake(s, 56, 4, ("white", "red"), 47)
    _whirls(s, 57, 2, c)
    _phrase(s, 57, "The last hook, phrase 2: the bulb, gone out", P("light_bulb", 1, w, 270), 28, role=48, names=("bulb",))
    _whirls(s, 58, 3, c)
    _phrase(s, 58, "The last hook, phrase 3: an hourglass, run out", P("sand_timer", 1, w, 270), 100, role=49, names=("hourglass",))
    pts, move = mark("blades", c)
    s.pic(59, 0.9, "The A-Knot in a ring of blades", pts, move, look="mark:blades", least=0.7)
    _phrase(s, 59, "The last hook, phrase 4: a compass that will not settle", icons.icon("compass", 1, w, 270), 56, role=49, names=("compass",), beat=2.3)
    _whirls(s, 60, 1, c)
    _keepsake(s, 60, 5, w, 50)
    _whirls(s, 61, 0, c)
    _phrase(s, 61, "The last hook, phrase 6: the heart", icons.render([(0, _heart(1.0))], ("red",), 260), 62, role=51, on=3.4, names=("heart",))
    s.pic(62, 0.75, "The last hook, phrase 6: and this time the halves fall away", halves(icons.render([(0, _heart(1.0))], ("red",), 230), 62, 190, 90, 16)
          + petals(3, 21, ("white",), 62), {6: 148}, role=51, names=("broken heart",))
    s.pic(62, 2.1, "The last hook, phrase 7: the gate", P("torii", 1, ("yellow", "red"), 300), {11: 140}, role=52, names=("gate",))
    s.pic(62, 3.5, "The last hook, phrase 7: fire along its foot", P("flame_gate", 0, ("red", "yellow"), 310), {11: 200}, role=52, names=("fire", "gate"))
    s.pic(63, 1.0, "The last hook, phrase 7: the flames change places", P("flame_gate", 1, ("red", "yellow"), 310), {11: 190}, role=52, names=("fire", "gate"))
    s.pic(63, 2.5, "The last hook, phrase 7: one small figure; the last petal", P("lone_figure", 1, ("white", "white", "red"), 325), {11: 25}, role=52, names=("lone figure",))


def _end_card(s: Score) -> None:
    """Bars 63.9-65: both names and the title on one card, until the chord has gone."""
    card = (motion.lettering(CREDITS[0], "Futural", "gold", 130, y=205, budget=30, width=200) + motion.lettering(CREDITS[1], "Futural", "gold", 105, y=30, budget=60, width=290)
            + motion.lettering(" ".join(NAME), "Futural", "white", 80, y=-205, budget=50, width=290) + blade(0, "red", at=(0, -95)))
    s.pic(64, 0.7, "End card: both names, the blade, the title", card, {11: 25}, text=" ".join((*CREDITS, *NAME)))
    s.dark(175.6, "end")


SCORE = (_titles, _verse1, _hook1, _verse2, _calm, _hook2, _peak, _hook3, _end_card)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded (`missed` lists anything there was no time to send)."""
    s = Score(lines(lyrics))
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    if "--slots" in sys.argv:
        print(slot_report())
    elif "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack or 0:+.2f}  {cue.label}")
