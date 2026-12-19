"""Matilda by Zero: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/matilda.mp3, which git ignores), and neither are its words (a pasted
lyrics page at music/matilda-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 138.0 BPM (137.994), the first downbeat at 1.115 s, so bar n starts at 1.115 + 1.7392 n seconds. The
analyser read the song at 92 BPM, which is two thirds of the real tempo: the vocal and the garage bass line move in
dotted (three-sixteenth) figures, and folded on a 92 grid they line up. Folded on 138 the drums are sharp and the
same in every section (the onset autocorrelation peaks at 0.435, 0.871 and 1.742 s: a beat, two and a bar at 138);
the kick-fitted grid (tools.beatgrid --bpm 138) gives 137.994 BPM and a first beat at 0.245 s. The downbeat is two
beats after that: the kick lands on beat 1 of the bar (every bar from 0.245 + 4k + 2 beats), and every drop's bass
comes back on that bar line after a bar with no bass at all (the bass is gone for bars 23, 39, 55-62, 63, 79 and 95
and back at 42.86, 70.68, 112.42, 140.25 and 168.08 s). The music stops after bar 110 (bar 111 is 194.2 s).

THE SONG, as whole bars (a UK-garage remix of the song: a verse, then the chorus, over and over, building):

    bars   0-15  intro: pads and a chopped, warbling vocal riff; the first verse
    bars  16-22  the build: hats come in, the mids climb
    bar   23     no bass: the chorus opens ("let it go") alone
    bars  24-38  DROP 1: the garage beat and bass, the chorus (bars 24-31 and 64-71 are the same down to the voice)
    bar   39     no bass: the chorus again, alone
    bars  40-54  MAIN DROP 1: the full beat, the chorus a second time
    bars  55-62  the breakdown: no bass, the chopped riff and pads
    bar   63     no bass: the chorus opens again
    bars  64-78  DROP 2: drop 1 again
    bar   79     no bass
    bars  80-94  MAIN DROP 2: the last chorus ("start a family"), the full beat with a lead on top
    bar   95     no bass: the line about seeing the world
    bars  96-110 THE PEAK: the full beat to the end; the song stops after bar 110

WHERE THE WORDS GO. The voice is buried in this mix and no separator is installed, so the lines were placed from the
song's structure and the voice's onsets, and are good to about a beat. Evidence: the harmonic part's pitch track has
a sung phrase on beat 2 of every no-bass bar before a drop (bars 23 and 63 the same phrase, bars 39 and 79 another);
the analyser's vocal finder and a nearest-neighbour foreground (the repeating loop removed) put a strong pickup on
the last sixteenth of every fourth bar in the drops (35, 39, 43, 47, 51; 75, 79, 83, 87, 91; 99, 103, 107) and of
bars 1, 5, 9 and 13 in the intro; drop 1 and drop 2's first halves are identical, and the main drops differ on their
even bars (the chorus's third line changes from the family not invited to a family started). So: the first verse on
the intro's four pickups, the chorus on the drops' four-bar cycle, its first line in the no-bass bar before each drop.
The page has no headers; lines are taken by their place on it (`PHRASES`).
`.venv/bin/python -m shows.tracks.matilda --slots --no-words` prints where each line lands without its words.

THE STORY the pictures tell: a girl who grew up unloved rides off on an old bike. The bike will not leave the ground,
then it lifts, then it flies; she lets go of the past, throws her own party, follows the seasons round the world,
and at the end flies home to a house that is lit, to the family she chose.
  * Intro, winter (blue, white, cyan): THE MOTIF far off, a bike rolling in a ring of ten blue spokes; the first
    verse: the bike riding along (riding); the front wheel rising (leaving the ground); an alarm clock ringing
    (alarming); a face with its hair tied up, smiling (smile). The A-Knot at the end of a tunnel of rings; the
    title, like a book's title page; roses, a spirograph and a ticking star between; then the build by
    addition: one beam, two, a fan, the A-Knot drawing itself in, a lattice, a torus, a riser into the dark.
  * Drop 1, spring (green, white, cyan): a balloon let go (let it go); THE MOTIF lifting off in sixteen spokes;
    a haze sweep (this drop's roll); a party popper (party); a house shut (the family not invited); the projector's
    own FLOWERS (spring); a suitcase picked up (leaving); the A-Knot as a badge; a riser.
  * Main drop 1, summer (gold and white): the knot coming loose and flying free (let it go); THE MOTIF airborne in
    twenty spokes; a champagne cork flying (party); the projector's own SUNBURST; a door shut (family); a flower
    opening (growing up); the A-Knot radiating.
  * The breakdown, night (violet, blue, white): EIGHT BARS of beams in the haze and no picture (a ceiling and a
    floor, a double helix, one sheet turning, scissoring planes, a gateway, a serpent, a corridor, a cone).
  * Drop 2, autumn (red, gold, white): birds flying off (let it go); THE MOTIF airborne in sixteen red and gold
    spokes, then wheeling round beside the A-Knot; the projector's own LEAVES falling (the seasons); a dance floor
    (party); two grids flipping through each other; the house lit, a heart in the window (a family started);
    leaves falling over the floor; a figure, arms up, spinning (on your own); the A-Knot twice, out of register.
  * Main drop 2, love (violet, red, white): balloons floating away (let it go); THE MOTIF airborne in eighteen spokes,
    then flying across the moon; a haze sweep (this drop's roll); a present opening (party); friends waving under a heart
    (love); a heart beating (no need to be sorry); the A-Knot band scrolling past; a riser; a globe with a flight
    path round it (see the world).
  * THE PEAK, THE RAINBOW from bar 96: THE MOTIF in twenty spokes of every colour; the projector's own WORLD MAP;
    a paper plane (anywhere you go); a haze tunnel, every beam another colour (this drop's roll); the A-Knot in every colour; a heart that
    turns into the sun; THE END OF THE STORY: the bike home by the lit house, in every colour (the intro's bike
    rode off alone and small); the credits.
  * The motif: THE BIKE (our own drawing: `bicycle`) in a ring of spokes. Rolling, ten blue spokes (bar 0);
    lifting off, twelve green (bar 24); airborne, fourteen gold (bar 40); sixteen red and gold, then beside the
    A-Knot (bar 64); eighteen violet, then across the moon (bar 80); twenty of every colour (bar 96).
  * The chorus's first line comes four times (`GO_LOOKS`) and never looks the same: its word under a balloon let
    go, cyan; under the knot flying free, gold, in rays; under birds, red; under balloons far off, violet. Its
    second line's word (`PARTY_LOOKS`) gets a popper, a cork, a dance floor and a present.

WHAT SETS IT APART: the seasons as the colour plan (winter, spring, summer, night, autumn, love, then every
colour); words in Times Roman, a library book's title page, one colour (the plain font for words too dear for it
and the credits); the motif is a bike and the signature family is WHEELS: spokes, rings, roses and spirographs
(geo: rose 3, 4 and 5, cinquefoil, trefoil, spirograph 7:2, torus, atom, target; seq: tick-tock, galaxy; logo: the
knot in a tunnel of rings; motion: orbits and pinwheels). Shared looks: seven A-Knot forms (in a tunnel of rings,
drawing itself in, as a badge, radiating, beside the motif, twice out of register, scrolling as a band, in every
colour), four of the projector's own animations (flowers, a sunburst, leaves, the world map). A drop gets a haze
sweep between its pictures one time in three by a seeded roll (`haze_drops`): this song's dice gave it to drops 1,
4 and 5 (bars 24, 80, 96).

COLOUR, a plan per section: blue, white and cyan (intro); green, white and cyan (drop 1); gold and white (main 1);
violet, blue and white (the haze); red and gold (drop 2); violet, red and white (main 2); THE WHOLE RAINBOW only
from bar 96 (PEAK); white and gold for the credits.

CREDITS: ZERO, two bars, then the title, two bars, over the last bars of the peak; dark as the song stops.
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Matilda"
ARTIST = "Zero"
CREDITS = ("ZERO",)
AUDIO = "music/matilda.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "matilda-lyrics.txt"
DURATION = 197.39

BPM = 137.994
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.245 + 2 * BEAT          # the first downbeat: two beats after the kick grid's first beat (0.245 s)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: winter, the bike"), (16, "the build"), (23, "let it go"), (24, "DROP 1: spring"),
    (39, "let it go"), (40, "MAIN DROP 1: summer"), (55, "the haze: night"), (63, "let it go"),
    (64, "DROP 2: autumn"), (79, "let it go"), (80, "MAIN DROP 2: love"), (95, "see the world"),
    (96, "THE PEAK: RAINBOW"), (107, "credits")]
DROPS = (24, 40, 64, 80, 96)                 # the hits a drop lands on out of the dark
PEAK = 96                                    # the rainbow waits for this bar
END = 111                                    # the song has stopped here
HAZE_BARS = (55, 63)                         # the breakdown, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 0.65
DROP_DARK = 0.32                             # the dark at the head of a drop's first frame
TITLE_WORD = TITLE.upper()
TITLE_LINES = (TITLE_WORD,)                  # the title, in lights at the start and the end
OWN_WORDS = TITLE_LINES                      # plus CREDITS
FONT = "Times Roman"                         # every word of the page: a library book's title page, one colour
PLAIN = "Futural"                            # for a word too dear for the roman, two-letter words and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((24, 39), (40, 55), (64, 79), (80, 95), (96, 107))   # bars where every still picture turns like a coin
COIN = 165                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops (at the least)
WORD_PULSE = 110                             # a line's frame breathes in size while it lives a bar and a half or more
WORD_FANS = 230                              # how hard a line's frame sways: its word and the fans of beams round it
SPIN = 190                                   # how fast a line's picture spins in its ring of rays
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.4           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 120                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here):
# a drug, a swear, a coarse word. The song has none; the guard is here so a different page cannot either.
BLOCKED: set[str] = {"e5d14b9f", "e42b93cc", "091e87c7"}

# Where the voice is: (bar, beat, beats sung, the page's line). The page has no headers: lines 0-3 the first verse,
# 4-7 the chorus, 8-11 the second verse, 12-19 the chorus and its second half, 20-27 the bridge, 28-35 the last
# chorus twice. The remix sings the verse over the intro and the chorus over the drops (see the docstring).
PHRASES = {
    "v": [(1, 3.75, 8, 0), (5, 3.75, 8, 1), (9, 3.75, 8, 2), (13, 3.75, 8, 3)],
    "h": [(23, 1.0, 3, 4), (27, 3.75, 6, 5), (31, 3.75, 6, 6), (35, 3.75, 6, 7)],
    "s": [(39, 1.0, 3, 12), (43, 3.75, 6, 13), (47, 3.75, 6, 14), (51, 3.75, 6, 15)],
    "f": [(63, 1.0, 3, 28), (67, 3.75, 6, 29), (71, 3.75, 6, 30), (75, 3.75, 6, 31)],
    "g": [(79, 1.0, 3, 32), (83, 3.75, 6, 33), (87, 3.75, 6, 34), (91, 3.75, 6, 35)],
    "w": [(95, 1.0, 3, 16), (99, 3.75, 6, 17), (103, 3.75, 6, 18)],
}
COVERED: dict[str, str] = {}                 # lines scored by something other than a frame of their own (none)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  MAIN DROP 1: summer' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """The pasted lyrics page at music/matilda-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: v0-v3 the verse, h0-h3
    the first chorus, s0-s3 the second, f0-f3 and g0-g3 the last, w0-w2 the lines about the world. The page's lines
    are taken by their place on the page (it has no headers). lyrics: the pasted text ("" = none); None reads
    lyrics_source()."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    page = [line.text for _, lines in sections for line in lines if line.text]
    out, notes = [], []
    for letter, phrases in PHRASES.items():
        for k, (n, beat, beats, index) in enumerate(phrases):
            slot = Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{letter}{k}")
            if index < len(page):
                slot.text, slot.yours = page[index], True
            elif page:
                notes.append(f"{slot.role}: the page has no line {index + 1} (pictures only)")
            out.append(slot)
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':10} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:10} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation, two letters or more; None if there is none or it is one
    of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if len(w) < 2 or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in re.split(r"[\s,\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def _bike(rider: bool = True) -> list:
    """A bicycle side on, facing right, wheels on y=-40: the frame, fork, handlebar and saddle (role 0), the wheels
    (role 1) and a rider leaning over the bars (role 0)."""
    out = [(1, _arc(-56, -40, 30, 30, 0, 360, 6)), (1, _arc(56, -40, 30, 30, 0, 360, 6)),
           (0, [[-56, -40], [-14, -40], [36, 12], [-24, 14], [-56, -40]]), (0, [[36, 12], [56, -40]]),
           (0, [[26, 30], [36, 12]]), (0, [[-36, 20], [-14, 20]])]
    if rider:
        out += [(0, _arc(8, 72, 11, 11, 0, 360, 5)), (0, [[2, 60], [-24, 24]]), (0, [[-2, 52], [26, 30]]),
                (0, [[-24, 24], [-4, -8], [-14, -40]])]
    return out


def _inside(parts: list, reach: float = 96) -> list:
    """A drawing shrunk about the middle of the box until every point is within `reach` of it."""
    most = max(abs(v) for _, stroke in parts for p in stroke for v in p)
    return parts if most <= reach else _all(parts, scale=reach / most)


def bicycle(k: int = 0) -> list:
    """A bicycle with its rider: 0 riding along the ground; 1 the front wheel lifting off, speed lines behind;
    2 airborne, climbing away, the wheels off the ground and speed lines trailing."""
    k %= 3
    if k == 0:
        return _all(_bike(), dy=-6) + [(1, [[-96, -82], [96, -82]])]
    if k == 1:
        return _inside(_all(_bike(), turn=14, dx=4, dy=-20) +
                       [(1, [[-100, -30], [-74, -30]]), (1, [[-100, 6], [-66, 6]])])
    return _inside(_all(_bike(), turn=24, dx=10, dy=-14, scale=0.86) +
                   [(1, [[-100, -64], [-62, -48]]), (1, [[-96, -24], [-58, -8]])])


def ponytail(k: int = 0) -> list:
    """A face with its hair tied up in a ponytail: 0 smiling, eyes smiling too; 1 the head tipped, winking, the
    ponytail swung the other way."""
    k %= 2
    face = [(0, _arc(0, -4, 60, 68, 0, 360, 14)), (1, _arc(0, -24, 32, 24, 200, 340, 6))]
    tail = [(1, [[30, 56], [58, 90], [88, 78], [96, 40], [84, 8]]), (0, [[36, 50], [48, 66]])]
    if k == 0:
        eyes = [(1, _arc(-24, 10, 11, 9, 20, 160, 3)), (1, _arc(24, 10, 11, 9, 20, 160, 3))]
        return _inside(face + eyes + tail)
    eyes = [(1, _arc(-24, 10, 11, 9, 20, 160, 3)), (1, [[14, 12], [36, 12]])]
    swung = [(1, [[30, 56], [50, 94], [78, 98], [98, 74]]), (0, [[36, 50], [48, 66]])]
    return _inside(_all(face + eyes + swung, turn=-10))


def leaf(k: int = 0) -> list:
    """A leaf: 0 hanging on its stalk, its veins drawn in; 1 falling, turned over in the air, two drift marks."""
    k %= 2
    blade = [[0, -70], [-38, -40], [-50, 4], [-34, 52], [0, 86], [34, 52], [50, 4], [38, -40], [0, -70]]
    veins = [(1, [[0, -98], [0, 74]]), (1, [[0, -24], [-32, 8]]), (1, [[0, -24], [32, 8]]), (1, [[0, 26], [-24, 50]]),
             (1, [[0, 26], [24, 50]])]
    out = [(0, blade)] + veins
    if k == 0:
        return out
    return _all(out, turn=64, scale=0.8, dx=12) + [(1, [[-96, 40], [-70, 52]]), (1, [[-90, -10], [-60, -2]])]


PICTURES = {
    "bicycle": icons.Icon(bicycle, 3, {11: 140}, "a bicycle and its rider: riding along, the front wheel lifting off, then airborne and climbing; a warp"),
    "ponytail": icons.Icon(ponytail, 2, {11: 120}, "a face with its hair tied up in a ponytail: smiling, then tipped and winking; a warp"),
    "leaf": icons.Icon(leaf, 2, {9: 140, 11: 60}, "a leaf on its stalk, then falling, turned over in the air; drift it across"),
}
icons.add(PICTURES, {"bicycle": (3, {"story", "journey", "free"}), "ponytail": (2, {"story", "face", "calm"}),
                     "leaf": (2, {"nature", "seasons", "calm"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"balloon": "sparkles", "loose_knot": "scribble", "house": "room", "confetti": "sparkles",
            "champagne": "sparkles", "suitcase": "arrow", "sprout": "sparkle", "alarm_clock": "stopwatch",
            "gift_box": "sparkles", "globe": "pin", "paper_plane": "arrow", "moon": "sparkle"}


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        _kit()
    if name not in icons.ICONS:
        name = BORROWED.get(name, "sparkle")
        k = k % icons.ICONS[name].steps
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def haze_drops(slug: str = "matilda") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop's sweep goes if it rolls one: (bar, beat, look, its colours); else the beams in the second tuple.
SWEEPS = {24: (25, 2, "haze:searchlights", ("green", "white")),
          40: (45, 2, "haze:breathing_cone", ("yellow", "white")),
          64: (69, 2, "haze:three_planes", ("red", "yellow")),
          80: (81, 2, "haze:helix_storm", ("purple", "white")),
          96: (100, 3, "haze:tunnel", SIX)}

# The breakdown through the haze, bars 55-62: (bar, beat, look, what it does, its colours, beats). No picture.
HAZE_SECTION = (
    (55, 0, "haze:ceiling_and_floor", "a ceiling and a floor of light, swelling", ("purple", "blue"), 4),
    (56, 0, "haze:double_helix", "two beams twisting round each other across the room", ("blue", "white"), 4),
    (57, 0, "reel:one_beam", "one sheet turning a notch a beat", None, 4),
    (58, 0, "haze:scissor_planes", "two planes of light scissoring", ("purple", "white"), 4),
    (59, 0, "haze:gateway", "a gateway of light breathing", ("blue", "purple"), 4),
    (60, 0, "seq:serpent", "a serpent of light winding across the room", None, 4),
    (61, 0, "haze:triangle_corridor", "a corridor of triangles swinging", ("purple", "blue"), 4),
)


def tint(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """A library look in this song's colours: its colours, in the order they first appear, become `colors`."""
    seen: list[int] = []
    for p in points:
        if p[2] and p[2] not in seen:
            seen.append(p[2])
    if len(seen) == 1 and len(colors) > 3:          # a one-colour look in the rainbow: each stroke the next colour
        out, k = [], -1
        for i, p in enumerate(points):
            k += bool(p[2]) and (i == 0 or not points[i - 1][2])
            out.append([p[0], p[1], art.COLORS[colors[k % len(colors)]] if p[2] else 0, *p[3:]])
        return out
    swap = {c: art.COLORS[colors[i % len(colors)]] for i, c in enumerate(seen)}
    return [[p[0], p[1], swap.get(p[2], 0), *p[3:]] for p in points]


def word(text: str, color: str, budget: int, height: float = 150, width: float = 320, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word in one colour, in the roman if it reads in the points there are (else the plain font)."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    if len(text) < 3 or not motion.readable(text, font, budget):
        font = PLAIN
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def fits(text: str, budget: int) -> bool:
    """True if the word can be written readably in `budget` points (in the roman, or else the plain font)."""
    return motion.readable(text, FONT, budget) or motion.readable(text, PLAIN, budget)


def face(text: str, budget: int) -> str:
    """The font a word goes up in: the roman when it reads in `budget` points, else the plain one."""
    return FONT if len(text) >= 3 and motion.readable(text, FONT, budget) else PLAIN


def low_fans(colours: tuple, per: int = 3, top: float = -215) -> list[list[int]]:
    """Beams from the two bottom corners fanning out across the floor, every one ending below `top`: the beams round
    a line's word stay under its letters, never through them."""
    out = []
    for i in range(per):
        reach = -300 + 600 * (i + 1) / (per + 1)
        for sx in (-1, 1):
            out += motion.segs([((sx * 320, -320), (-sx * reach * 0.9, top - 40 * (i % 2)))], colours[i % len(colours)])
    return out


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 0.1                      # a frame is fitted to land this much early: at least a tenth of a second to spare


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing here is timed by blanked waits inside a frame, which the projector does not show on
    cue. A frame is thinned to the room the wire has since the cue before; one with no room at all is left out
    and noted in `missed`."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int) -> str | None:
        """Word n of the line sung at `role`, clean, or None (no lyrics page, or a word that stays off the wall)."""
        return key_word(self.said(role), n)

    def onset(self, role: str) -> tuple[float, float]:
        """(bar, beat) of the phrase sung at `role`."""
        s = self.slots[role]
        return int(s.bar // 1), round((s.bar % 1) * 4, 4)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = self.room(at - SLACK)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def look(self, n: float, beat: float, look_id: str, what: str, beats: float = 4.0, colors: tuple | None = None,
             text: str | None = None) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat for `beats`: a Program list (seq:,
        prog:, reel: lists) only if it can be sent in time, a drawn frame (logo:, geo:, haze:) through `pic`, so it
        is thinned to the room like any picture, and recoloured into `colors` if given (`tint`). The cue carries the
        look's id as `look` (its own motion is left alone by `steady`)."""
        from .. import library  # imported here: the library imports every song, this one too
        step = next(st for st in library.LIBRARY[look_id].steps(grid=G, beats=beats, text=text) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, tint(step.points, colors) if colors else step.points, step.motion)
        else:
            beat = round(beat, 1)
            at = bar(n, beat)
            scenes, last = step.scenes, self.last(at)
            chained = last is not None and show.is_program(last)
            while True:      # too long a list to send in time keeps every other keyframe, each held twice as long
                cue = show.program(at, label, scenes)
                if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + 0.05:
                    break
                if len(scenes) <= 4:
                    self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                    return None
                scenes = [dataclasses.replace(sc, seconds=min(25.5, 2 * sc.seconds)) for sc in scenes[::2]]
            cue = self._add(cue, scenes=scenes)
        if cue is not None:
            cue.look = look_id
        return cue

    def fill(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """motion.Score.fill, with a tenth of a second to spare on every send: beams on bar n + beat if they can be
        sent in time after the cue before; too long a list is thinned to every other step; else nothing."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + 0.05:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 4:
                return None
            specs = specs[::2]

    def lit(self, n: float, label: str, specs, beats: float = 4, beat: float = 0, colors: tuple | None = None) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not. specs:
        a beam pattern (motion's), or the id of a library look (a seq:, reel: or prog: list, or a drawn look)."""
        beat = round(beat, 1)                # a list starts on a tenth of a beat, where the grid's steps fall
        if isinstance(specs, str):
            return self.look(n, beat, specs, label, beats, colors=colors)
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes, beat = G.riser(lit, beats, start, end), round(beat, 1)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP + 0.05:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, names: tuple = (), role: str | None = None) -> show.Cue:
        """The downbeat a drop lands on: the frame is dark first (up to DROP_DARK) and whole exactly on the
        downbeat. A look too big for the room it has is noted in `missed`."""
        room = self.room(bar(n) - SLACK)
        budget = room - round(0.16 * WIRE)           # a sixth of a second of dark at the least, then the look
        if budget < 0.8 * len(points):
            self.missed.append(f"{where(bar(n))}: {label} ({len(points)} points, room for {budget})")
        points = art.fit_point_budget(points, budget) if len(points) > budget else points
        cue = self.slam(n, label, points, motion_, dark=min(DROP_DARK, (room - len(points)) / WIRE))
        cue.lands, cue.names, cue.role = [(bar(n), len(cue.points) - 1, "whole")], names, role
        return cue

    def sung(self, role: str, what: str, index: int | None, pictures, colour: str, motion_: dict, how: str,
             extra=None, spin: bool = False) -> show.Cue | None:
        """A sung line, on its measured onset: its pictures (above) and word `index` of the line (below, one clean
        copy in the show's roman, one colour) over beams fanning across the floor, swaying hard; or, with no lyrics
        page, a word that stays off the wall or no room for a readable word, the pictures alone, bigger, over the
        beams. spin: the pictures alone, big, in a ring of rays, the whole frame spinning (a line that gives its
        moment to motion rather than a word). pictures: [(name, step, colours, size, x, y)]."""
        n, beat = self.onset(role)
        room = self.room(bar(n, beat) - SLACK)
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        hue = pictures[0][2]

        def drawn(scale: float, lift: float) -> list[list[int]]:
            return [q for name, k, cols, size, x, y in pictures
                    for q in P(name, k, cols, size * scale, x=x * scale, y=y * lift, each=cols == SIX)]

        if spin:
            rays = motion.radial(12, hue, 335, 250) if hue == SIX else motion.rays_round(12, hue[-1], 250, 335)
            return self.pic(n, beat, f"{what}: {how}, spinning in a ring of rays", drawn(1.9, 0.0) + rays + (extra or []),
                            {6: SPIN}, role=role, names=names)
        beams = low_fans((colour,) if colour != "white" else (hue[0] if hue != SIX else "white",)) + (extra or [])
        sway = {5: WORD_PULSE, **motion_, 11: max(motion_.get(11, 0), WORD_FANS)}     # steady() drops the pulse on a short-lived frame
        said = self.key(role, index) if index is not None else None
        if said:
            pic = drawn(1.6, 0.8)
            budget = min(room - len(pic) - len(beams), 100)
            if fits(said, budget):
                font = face(said, budget)
                letters = word(said, colour, budget, 130, y=-95, font=font)
                return self.pic(n, beat, f"{what}: the line's word ({font}) {how}", pic + letters + beams, sway,
                                role=role, text=said, names=names)
        return self.pic(n, beat, f"{what}: {how}", drawn(1.8, 0.2) + beams, sway, role=role, names=names)


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone (no word worth showing).

def _p(name, k, cols, size=80, x=0, y=165):
    return (name, k, cols, size, x, y)


VERSE = (        # the intro, the first verse: blue, white and cyan
    ("v0", 4, [_p("bicycle", 0, ("white", "cyan"), 85)], "cyan", {11: 150}, "the bike riding along (riding)"),
    ("v1", -1, [_p("bicycle", 1, ("cyan", "white"), 85)], "white", {11: 160}, "the front wheel rising (leaving the ground)"),
    ("v2", None, [_p("alarm_clock", 1, ("white", "blue"), 80)], "white", {11: 160}, "an alarm clock ringing (alarming)"),
    ("v3", 8, [_p("ponytail", 0, ("white", "cyan"), 80)], "cyan", {11: 160}, "a face, hair tied up, smiling (a smile)"),
)
CHORUS = (       # drop 1, spring: green, white and cyan
    ("h2", None, [_p("house", 0, ("green", "white"), 80)], "white", {11: 170}, "a house shut (the family not invited)"),
    ("h3", None, [_p("suitcase", 1, ("white", "green"), 80)], "white", {11: 170}, "a suitcase picked up (leaving)"),
)
SECOND = (       # main drop 1, summer: gold and white
    ("s2", None, [_p("door", 0, ("yellow", "white"), 80)], "white", {11: 170}, "a door shut (the family not invited)"),
    ("s3", None, [_p("sprout", 2, ("white", "yellow"), 85)], "white", {11: 180}, "a flower opening (growing up)"),
)
LAST = (         # drop 2, autumn: red and gold; then main drop 2, love: violet, red and white
    ("f2", 4, [_p("house", 1, ("yellow", "red"), 80)], "yellow", {11: 180}, "the house lit, a heart in the window (a family started)"),
    ("f3", None, [_p("person", 2, ("red", "yellow"), 80)], "red", {11: 180}, "a figure, both arms up (on your own)"),
    ("g2", -1, [_p("people", 2, ("white", "purple"), 80), _p("heart", 1, ("red",), 30, 0, 300)], "purple", {11: 180},
     "friends waving under a heart (love)"),
    ("g3", None, [_p("heart", 1, ("red", "white"), 85)], "white", {11: 190}, "a heart beating (no need to be sorry)"),
)
WORLD = (        # the peak: every colour
    ("w0", 4, [_p("globe", 2, ("cyan", "white"), 85)], "white", {11: 190}, "a globe, a flight path round it (the world)"),
    ("w1", 0, [_p("paper_plane", 1, SIX, 85)], "white", {11: 200}, "a paper plane in every colour (anywhere you go)"),
    ("w2", None, [_p("heart_to_sun", 4, SIX, 85)], "white", {11: 200}, "a heart that has become the sun, every colour (love)"),
)
# The lines that give their moment to a spinning picture in a ring of rays (no word).
SPINS = {"v2", "h2", "h3", "s2", "s3", "f3", "g3", "w2"}
LINES = {row[0]: row for row in VERSE + CHORUS + SECOND + LAST + WORLD}

# The chorus's first line, four times, never the same: (role, picture(s), word colour, motion, how, word index).
GO_LOOKS = (
    ("h0", [_p("balloon", 1, ("cyan", "white"), 85)], "cyan", {11: 170}, "cyan under a balloon let go", -1),
    ("s0", [_p("loose_knot", 3, ("yellow", "white"), 85)], "yellow", {11: 190, 9: 140}, "gold under the knot flying free", -1),
    ("f0", [_p("birds", 1, ("red", "white"), 85)], "red", {11: 200}, "red under birds flying off", -1),
    ("g0", [_p("balloon", 2, ("purple", "white"), 85)], "purple", {11: 210, 10: 140}, "violet under balloons far off", -1),
)
# Its second line's word, four times: a party each time a different way.
PARTY_LOOKS = (
    ("h1", [_p("confetti", 0, ("green", "white"), 85)], "green", {11: 170}, "green under a party popper bursting", 4),
    ("s1", [_p("champagne", 1, ("yellow", "white"), 85)], "white", {11: 190}, "white under a champagne cork flying", 4),
    ("f1", [_p("dancefloor", 1, ("red", "yellow"), 85)], "yellow", {11: 200}, "gold under a dance floor", 4),
    ("g1", [_p("gift_box", 1, ("purple", "white"), 85)], "white", {11: 210}, "white under a present opening", 4),
)
RETURNS = {row[0]: row for row in GO_LOOKS + PARTY_LOOKS}


def sing(s: Score, role: str, section: str, extra=None) -> show.Cue | None:
    """A sung line from LINES (its picture and word), or one of the chorus lines that come back (GO_LOOKS,
    PARTY_LOOKS)."""
    if role in RETURNS:
        _, pics, colour, motion_, how, index = RETURNS[role]
        return s.sung(role, f"{section}, the line that comes back", index, pics, colour, motion_, how, extra)
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, extra, spin=role in SPINS)


# --- the song ---------------------------------------------------------------------------------------------------

def the_bike(k: int, colours: tuple, spokes: int, rays: tuple, size: float = 150) -> list[list[int]]:
    """THE MOTIF: the bike (step k) in a ring of spokes, as many as the drop has earned."""
    pic = P("bicycle", k, colours, size) if colours != SIX else R("bicycle", k, size)
    return pic + motion.radial(spokes, rays, 335, size + 70)


def title_card(colour: str, budget: int = 100) -> list[list[int]]:
    """The title in the show's roman, like a book's title page, over beams fanning across the floor."""
    return word(TITLE_WORD, colour, budget, 150, 330, y=40) + low_fans((colour,), 2, -200)


def _intro(s: Score) -> None:
    """Bars 0-22: winter, blue, white and cyan: THE MOTIF far off; a picture on every line of the verse; wheels and
    rings between (roses, the A-Knot in a tunnel of rings, a spirograph, a ticking star); the title; then the build
    by addition (one beam, two, a fan, the A-Knot drawing itself in, a lattice, a torus) and a riser."""
    m = motion
    s.pic(0, 0, "Intro: THE MOTIF far off: a bike rolling, in a ring of ten blue spokes",
          the_bike(0, ("white", "cyan"), 10, ("blue",), 110), {6: 90, 11: 60}, names=("bicycle",))
    s.lit(0, "Intro: a spiral drawing itself in, spinning up, shrinking away", "seq:galaxy", 5, beat=3)
    for role, *_ in VERSE:
        sing(s, role, "The verse")
    s.look(2, 3, "geo:rose_3", "Intro: a three-petal rose turning, blue and cyan", colors=("blue", "cyan"))
    s.lit(3, "Intro: two orbits round each other, blue and cyan", busy(m.orbit(BLUE, CYAN, 0), "twist")[:12], 4, beat=3)
    s.lit(4, "Intro: a spiral turning, blue", busy(m.spiral(BLUE, 0), "twist")[:12], 4, beat=3)
    s.look(6, 3, "logo:knot_target", "Intro: the A-Knot at the end of a tunnel of rings", colors=("white", "blue"))
    s.lit(7, "Intro: a ring closing, cyan and white", busy(m.iris(CYAN, WHITE, 0))[:8], 4, beat=3)
    s.lit(8, "Intro: petals opening and closing, blue and white", busy(m.bloom(BLUE, WHITE, 0), "twist")[:12], 4, beat=3)
    s.look(10, 3, "geo:spirograph_7_2", "Intro: a spirograph tumbling, wheel in a wheel", colors=("cyan", "white"))
    s.lit(11, "Intro: a star ticking round like a clock hand", "seq:tick_tock", 4, beat=3)
    s.lit(12, "Intro: pinwheels, blue and cyan", busy(m.pinwheel(BLUE, CYAN, 0))[:12], 4, beat=3)
    s.pic(14, 3, f"Intro: the title, '{TITLE_WORD}', like a book's title page ({FONT}, white)", title_card("white"),
          {11: 150, 5: 110}, text=TITLE_WORD)
    s.lit(16, "The build: ONE beam, turning", busy(m.beam(CYAN, 0), "twist")[:8], 4, beat=0)
    s.lit(17, "The build: TWO beams", busy(m.twin(BLUE, CYAN, 0), "twist")[:8], 4, beat=0)
    s.lit(18, "The build: a fan thrown side to side", busy(m.fan_scan(BLUE, CYAN, 0))[:8], 4, beat=0)
    s.pic(19, 0, "The build: the A-Knot drawing itself in, over beams across the floor",
          brand.knot_partial(0.75, "cyan") + low_fans(("blue",), 3, -260), {11: 200}, names=("knot",))
    s.lit(19, "The build: a lattice of beams flipping", busy(m.lattice(BLUE, WHITE, 0), "flip")[:8], 4, beat=3)
    s.look(20, 3, "geo:torus_3_7", "The build: a torus tumbling, cyan and white", colors=("cyan", "white"))
    s.rise(22, "Riser: four beams strobing faster and faster, blue and white",
           lambda i: spec(motion.STAR4, color=(BLUE, WHITE)[i % 2], rotate=200, zoom=200), 4, 0.25, 0.1)


def _drop1(s: Score) -> None:
    """Bars 23-38: the chorus's first line alone, then drop 1, spring: THE MOTIF lifting off; a picture on every
    line; the haze sweep (if this drop rolled one), a rose, a bloom, the projector's own flowers, the A-Knot as a
    badge, stars chasing, a riser."""
    m = motion
    sing(s, "h0", "Let it go")
    s.hit(24, "DROP 1: THE MOTIF lifting off, green and white, in sixteen spokes",
          the_bike(1, ("white", "green"), 12, ("green", "white")), {6: 200}, names=("bicycle",))
    s.lit(24, "Drop 1: orbits, green and white", busy(m.orbit(GREEN, WHITE, 1), "twist")[:12], 4, beat=3)
    if 24 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[24]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(25, "Drop 1: a fan thrown side to side, green", busy(m.fan_scan(GREEN, WHITE, 1))[:8], 4, beat=2)
    s.look(26, 2, "geo:rose_5", "Drop 1: a five-petal rose zooming, green and cyan", colors=("green", "cyan"))
    sing(s, "h1", "Drop 1")
    s.lit(28, "Drop 1: petals opening and closing, green and cyan", busy(m.bloom(GREEN, CYAN, 1), "twist")[:12], 4, beat=3)
    s.look(29, 2, "geo:cinquefoil", "Drop 1: a cinquefoil turning, green and white", colors=("green", "white"))
    s.lit(30, "Drop 1: a ladder of beams climbing, green and cyan", busy(m.ladder(GREEN, CYAN, 1))[:12], 4, beat=2)
    sing(s, "h2", "Drop 1")
    s.lit(32, "Drop 1: gates rushing in, green and white", busy(m.gate_rush(GREEN, WHITE, 1), "twist")[:12], 4, beat=3)
    s.look(33, 2, "prog:animation_a:42", "Drop 1: FLOWERS (the projector's own: spring)", 8)
    sing(s, "h3", "Drop 1")
    s.look(36, 3, "logo:knot_badge", "Drop 1: the A-Knot as a badge, turning", colors=("green", "white"))
    s.rise(38, "Riser: the star strobing faster and faster, green and gold",
           lambda i: spec(motion.STAR8, color=(GREEN, GOLD)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 4, 0.25, 0.1)


def _main1(s: Score) -> None:
    """Bars 39-54: the chorus's first line alone, then main drop 1, summer, gold and white: THE MOTIF airborne; a
    picture on every line; stars, a trefoil, pinwheels, the projector's own sunburst, the A-Knot radiating, a rose,
    a weave, crosses."""
    m = motion
    sing(s, "s0", "Let it go")
    s.hit(40, "MAIN DROP 1: THE MOTIF airborne, gold and white, in twenty spokes",
          the_bike(2, ("white", "yellow"), 14, ("yellow", "white")), {6: 210}, names=("bicycle",))
    s.lit(40, "Main drop 1: four stars chasing, gold and white", busy(m.star_chase(GOLD, WHITE, 1), "twist")[:12], 4, beat=3)
    s.look(41, 2, "geo:trefoil", "Main drop 1: a trefoil knot swaying, gold and white", colors=("yellow", "white"))
    s.lit(42, "Main drop 1: pinwheels, gold and white", busy(m.pinwheel(GOLD, WHITE, 1))[:12], 4, beat=2)
    sing(s, "s1", "Main drop 1")
    s.lit(44, "Main drop 1: a fan thrown side to side, gold", busy(m.fan_scan(GOLD, WHITE, 1))[:12], 4, beat=3)
    if 40 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[40]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.look(45, 2, "prog:animation_a:39", "Main drop 1: A SUNBURST RING (the projector's own: summer)", 8)
    sing(s, "s2", "Main drop 1")
    s.look(48, 3, "logo:knot_halo", "Main drop 1: the A-Knot radiating, gold", colors=("white", "yellow"))
    s.lit(49, "Main drop 1: crosses clicking round, gold and white", busy(m.cross_click(GOLD, WHITE, 1), "twist")[:12], 4, beat=3)
    s.look(50, 2, "geo:rose_4", "Main drop 1: a four-petal rose turning, gold", colors=("yellow", "white"))
    sing(s, "s3", "Main drop 1")
    s.lit(52, "Main drop 1: a curtain woven into a lattice, gold and white", busy(m.weave(GOLD, WHITE, 1), "twist")[:12], 4, beat=3)
    s.lit(53, "Main drop 1: scissors of light, gold and white", busy(m.scissor(GOLD, WHITE, 1), "twist")[:12], 4, beat=2)
    s.lit(54, "Main drop 1: rings rushing out, gold, the last bar", busy(m.tunnel(GOLD, WHITE, 1), "twist")[:12], 4, beat=2)


def _haze(s: Score) -> None:
    """Bars 55-62: the breakdown, night: violet, blue and white: no picture for eight bars, only beams in the air,
    and a riser into the dark."""
    for n, beat, look_id, what, hue, beats in HAZE_SECTION:
        if look_id.startswith(("seq:", "reel:one")):
            s.lit(n, f"The haze: {what}", look_id, beats, beat=beat, colors=hue)
        else:
            s.look(n, beat, look_id, f"The haze: {what}", beats, colors=hue)
    s.rise(62, "Riser: four beams strobing faster and faster, violet and white",
           lambda i: spec(motion.STAR4, color=(VIOLET, WHITE)[i % 2], rotate=200, zoom=200), 4, 0.25, 0.1)


def _drop2(s: Score) -> None:
    """Bars 63-78: the chorus's first line alone, then drop 2, autumn, red and gold: THE MOTIF beside the A-Knot;
    the projector's own leaves falling; a picture on every line; leaves over the floor; rails, two grids
    flipping, a ladder, a spiral, the A-Knot twice out of register, a riser."""
    m = motion
    sing(s, "f0", "Let it go")
    s.hit(64, "DROP 2: THE MOTIF airborne, gold and white, in sixteen red and gold spokes",
          the_bike(2, ("yellow", "white"), 16, ("red", "yellow")), {6: 220}, names=("bicycle",))
    s.pic(64, 3, "Drop 2: the bike rides beside the A-Knot, red and gold, wheeling round in a ring of rays",
          P("bicycle", 2, ("yellow", "red"), 150, x=-120) + art.shift(brand.knot("yellow", size=210, budget=36), dx=140, dy=10) +
          motion.rays_round(10, "red", 260, 335), {6: 200, 11: 160}, names=("bicycle", "knot"))
    if 64 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[64]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    s.look(65, 2, "prog:animation_a:27", "Drop 2: LEAVES FALLING (the projector's own: autumn)", 8)
    sing(s, "f1", "Drop 2")
    s.lit(68, "Drop 2: rails of beams racing, red and gold", busy(m.rails(GOLD, RED, 1), "twist")[:12], 4, beat=3)
    s.look(69, 2, "geo:moire_flip", "Drop 2: two grids flipping through each other, gold and red", colors=("yellow", "red"))
    s.lit(70, "Drop 2: a ladder of beams, red and white", busy(m.ladder(WHITE, RED, 1), "twist")[:12], 4, beat=2)
    s.lit(71, "Drop 2: a curtain of beams dropping, red and gold", busy(m.curtain(GOLD, RED, 1), "twist")[:12], 4, beat=0)
    sing(s, "f2", "Drop 2")
    s.pic(72, 3, "Drop 2: three leaves falling over beams across the floor (the seasons)",
          P("leaf", 1, ("red", "yellow"), 90, x=-200, y=120) + P("leaf", 0, ("yellow", "red"), 80, x=10, y=170) +
          P("leaf", 1, ("red", "yellow"), 80, x=210, y=60, mirror=True) + low_fans(("red",), 3, -230), {9: 150, 11: 120},
          names=("leaf",))
    s.lit(73, "Drop 2: a ring closing, red and gold", busy(m.iris(GOLD, RED, 1), "twist")[:12], 4, beat=3)
    s.look(74, 2, "geo:spiral", "Drop 2: a spiral turning like a coin, red and gold", colors=("red", "yellow"))
    s.lit(75, "Drop 2: pinwheels, gold and red", busy(m.pinwheel(GOLD, RED, 1), "twist")[:12], 4, beat=1)
    sing(s, "f3", "Drop 2")
    s.look(76, 3, "logo:knot_echo", "Drop 2: the A-Knot twice, out of register", colors=("red", "yellow"))
    s.lit(77, "Drop 2: the star strobing, red and gold", busy(m.star_strobe(GOLD, RED, 1), "twist")[:8], 2, beat=2)
    s.rise(78, "Riser: the star strobing faster and faster, red and white",
           lambda i: spec(motion.STAR8, color=(RED, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 4, 0.25, 0.1)


def _main2(s: Score) -> None:
    """Bars 79-95: the chorus's first line alone, then main drop 2, love, violet, red and white: THE MOTIF across
    the moon; the haze sweep (this drop's roll); a picture on every line; an atom, a bloom, a target, the A-Knot
    band, gates, pinwheels, a star; a riser; the line about the world in the no-bass bar."""
    m = motion
    sing(s, "g0", "Let it go")
    s.hit(80, "MAIN DROP 2: THE MOTIF airborne, violet, white and red, in eighteen spokes",
          the_bike(2, ("white", "purple"), 18, ("purple", "white", "red")), {6: 190}, names=("bicycle",))
    s.pic(80, 3, "Main drop 2: the bike flies across the moon, violet and white",
          P("moon", 0, ("white", "purple"), 130, x=70, y=30) + P("bicycle", 2, ("purple", "white"), 110, x=-90, y=-10),
          {9: 140, 11: 90}, names=("bicycle", "moon"))
    if 80 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[80]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.look(81, 2, "geo:atom", "Main drop 2: an atom turning, violet and white", colors=("purple", "white"))
    s.lit(82, "Main drop 2: petals opening and closing, violet and white", busy(m.bloom(VIOLET, WHITE, 1), "twist")[:12], 4, beat=2)
    s.lit(83, "Main drop 2: liquid light rippling, violet", busy(m.liquid(VIOLET, 1), "twist")[:12], 4, beat=0)
    sing(s, "g1", "Main drop 2")
    s.look(84, 3, "geo:atom", "Main drop 2: an atom turning, violet and white", colors=("purple", "white"))
    s.lit(85, "Main drop 2: orbits, violet and red", busy(m.orbit(VIOLET, RED, 1), "twist")[:12], 4, beat=3)
    s.look(86, 2, "geo:target", "Main drop 2: a target of rings zooming, violet and red", colors=("purple", "red"))
    s.lit(87, "Main drop 2: scissors of light, violet and red", busy(m.scissor(VIOLET, RED, 1), "twist")[:12], 4, beat=1)
    sing(s, "g2", "Main drop 2")
    s.look(88, 3, "logo:knot_pair", "Main drop 2: the A-Knot band scrolling past", colors=("white", "purple"))
    s.lit(89, "Main drop 2: gates rushing in, violet and white", busy(m.gate_rush(VIOLET, WHITE, 1), "twist")[:12], 4, beat=3)
    s.lit(90, "Main drop 2: pinwheels, violet and red", busy(m.pinwheel(VIOLET, RED, 1))[:12], 4, beat=2)
    s.lit(91, "Main drop 2: a curtain woven into a lattice, violet and white", busy(m.weave(VIOLET, WHITE, 1), "twist")[:12], 4, beat=0)
    sing(s, "g3", "Main drop 2")
    s.lit(92, "Main drop 2: crosses clicking round, violet and white", busy(m.cross_click(VIOLET, WHITE, 1), "twist")[:12], 4, beat=3)
    s.look(93, 1, "geo:star_7_3", "Main drop 2: a seven-point star turning fast", colors=("purple", "white"))
    s.rise(94, "Riser: four beams strobing faster and faster, violet and red",
           lambda i: spec(motion.STAR4, color=(VIOLET, RED)[i % 2], rotate=200, zoom=200), 4, 0.25, 0.1)
    sing(s, "w0", "See the world")


def _peak(s: Score) -> None:
    """Bars 96-106: THE RAINBOW: the bike in twenty spokes; the projector's own world map; a paper plane; the haze
    tunnel (this drop's roll); the A-Knot in every colour; a heart become the sun; THE END OF THE STORY: the bike
    home by the lit house, in every colour."""
    m, r = motion, motion.rainbow
    s.hit(96, "THE PEAK: THE MOTIF in every colour, in twenty spokes", the_bike(2, SIX, 20, SIX, 150), {6: 230},
          names=("bicycle",))
    s.lit(96, "Rainbow: four stars chasing in every colour", busy(r(m.star_chase, 1), "twist")[:12], 4, beat=3)
    s.look(97, 2, "prog:animation_a:1", "The peak: THE WORLD MAP (the projector's own: see the world)", 8)
    sing(s, "w1", "The peak")
    if 96 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[96]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(100, "Rainbow: gates rushing in every colour", busy(r(m.gate_rush, 1), "twist")[:8], 4, beat=3)
    s.look(101, 3, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.lit(102, "Rainbow: starbursts and rainbow rings", "seq:supernova", 4, beat=3)
    s.lit(103, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1), "twist")[:12], 4, beat=1)
    sing(s, "w2", "The peak")
    s.pic(104, 3, "THE END OF THE STORY: the bike home by the lit house, in every colour, in a ring of rays",
          R("bicycle", 0, 120, x=-140, y=-30) + R("house", 1, 120, x=150, y=10) + motion.radial(14, SIX, 335, 270),
          {8: 150, 11: 120}, names=("bicycle", "house"))
    s.lit(105, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1), "twist")[:12], 4, beat=3)


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _credits(s: Score) -> None:
    """Bars 107-110: the credits over the peak's last bars, each two bars over beams; dark as the song stops."""
    s.pic(107, 0, f"Credit: '{CREDITS[0]}', gold, over fans of beams ({PLAIN})",
          word(CREDITS[0], "yellow", CREDIT_BUDGET, 170, 330, y=110, font=PLAIN) + credit_fans(("white", "yellow")),
          CREDIT_MOTION, text=CREDITS[0], least=0.5)
    s.pic(109, 0, f"The title: '{TITLE_WORD}', white over a rainbow, in fans of beams ({FONT})",
          word(TITLE_WORD, "white", CREDIT_BUDGET + 10, 160, 330, y=110) + credit_fans(SIX), CREDIT_MOTION,
          text=TITLE_WORD, least=0.5)
    s.dark(bar(END), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: in the drops it
       turns like a coin (sideways and over the top in turn); elsewhere it sways (a warp of at least WARP_FLOOR).
       Words never turn (they must stay readable): they sway harder in the drops instead."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not cue.cnf[11] and not any(v >= 128 for v in cue.cnf[6:11]):
                cue.cnf[11] = WARP_FLOOR             # a gentle warp instead, so it still moves
    turn = 0
    for cue in built:
        if cue.kind != show.FRAME or getattr(cue, "look", None) or getattr(cue, "keep", False):
            continue
        c = list(cue.cnf or [0] * 13)
        lively = any(first <= (cue.at - BAR0) / BAR < last for first, last in LIVELY)
        if not any(v >= 128 for v in c[6:11]):
            if lively and not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = COIN
                turn += 1
            c[11] = max(c[11], WORD_SWAY if lively else WARP_FLOOR)
        cue.cnf = c


SCORE = (_intro, _drop1, _main1, _haze, _drop2, _main2, _peak, _credits)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':10} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:10} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(sheet(arg or "previews/matilda-icons.png"))
        raise SystemExit
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--pictures" in sys.argv:
        print(picture_report(pasted))
    elif "--slots" in sys.argv:
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
