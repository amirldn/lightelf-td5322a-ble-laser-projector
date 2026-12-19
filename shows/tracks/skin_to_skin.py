"""Skin To Skin by MPH and Megra: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/skin-to-skin.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/skin-to-skin-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 137.0 BPM, the first downbeat at 0.027 s, so bar n starts at 0.027 + 1.7518 n seconds. The analyser read
137.0 and that is right (not a misread by two thirds: its 0.667 candidate, 91 BPM, scored far lower). Evidence: the
onset autocorrelation peaks at 0.441 s (a beat at 137) and 1.753 s (a bar), with 0.221 s (an eighth) between; in the
drops the bass is strong on sixteenths 0, 4, 8 and 12 of every bar and weak between (four on the floor), the hats on
the off-beat eighths; the kick-fitted grid (tools.beatgrid --bpm 137) gives a first beat at 0.027 s, and that beat
is a downbeat: both drops' bass comes back within 25 ms of its bar line (70.10 s = bar 40, 154.19 s = bar 88) after
bars with no bass at all, and the bass stops on the bar line at 126.16 s (bar 72). The song ends at 192.7 s; the
last sound dies at bar 108 (189.2 s).

THE SONG, as whole bars (a UK garage / bassline cut: one chopped vocal hook of three phrases over a rolling beat):

    bars   0-7   pads and a soft bass; the first "control" phrase on bar 7
    bars   8-15  the hats come in; the phrase again (bar 11), then the title phrase (13-14), a fill in bar 15
    bars  16-23  the groove, thinner, no voice
    bars  24-31  the verse: the "control" and "body" phrases in turn, one every two bars
    bars  32-39  the build: the bass falls away in 36-38, a riser in 39
    bars  40-55  DROP 1: the full beat; the title phrase once (47-48)
    bars  56-71  DROP 1, second half: the verse's four phrases over the beat (56-63), then eight bars of beat
    bars  72-79  the break: no bass, no voice, only pads (almost silence)
    bars  80-87  the second build: the verse's four phrases again, a riser in 87
    bars  88-103 DROP 2: the full beat, no voice until the title phrase on its last beat (103-104)
    bars 104-107 the outro: the beat thins; the song is gone by bar 108

WHERE THE WORDS GO. Measured on the song: the repeating background was filtered out (librosa's nearest-neighbour
filter over two bars), the foreground band-passed to the voice (300-3000 Hz) and read per 32nd note; then the
phrases were matched by chroma. The "control" phrase is the same shape every time (bars 7, 11, 24, 28, 56, 60, 80,
84: a pickup on beat 1.5, then beats 2, 2.75 and 3.25); the "body" phrase too (bars 26, 30, 58, 62, 82, 86: on beat
1, peaking on 1.5); the title phrase starts late in the bar before its main word (bar 13 beat 3.25, 47 beat 3.5, 103
beat 3, the main word on the next downbeat; bars 14, 48 and 104 match). The page's seventeen lines fall on those in
order (it has no headers, so they are taken by their place: `PHRASES`). Lines are good to about an eighth of a beat
in the intro and the builds, a quarter in the drops. `.venv/bin/python -m shows.tracks.skin_to_skin --slots
--no-words` prints where each lands without its words.

THE STORY the pictures tell: two people closing the distance, from two beams at opposite ends of the wall to two
hands clasped in every colour. One of them leads: the other gives up control (a puppet on strings, a steering wheel,
a game controller, a needle swinging into the red, DJ decks, a twirl), body and soul (a figure and its spirit, a
dancer, an embrace, wings, two halves of a heart made whole, the spirit and the body leaping together).
  * Intro (bars 0-15), BLUE AND PURPLE, apart: THE MOTIF, small: two beams reaching in from the edges, four rays.
    The title in lights. Ripples, an infinity (two loops that meet), waves, a serpent, a heartbeat, pinwheels,
    petals and scissors. The first "control" line: a puppet hanging on its strings; the second: a steering wheel; the title
    phrase: THE MOTIF again, the beams now hands, nearly touching, eight rays.
  * The groove (16-31), PURPLE AND RED, warming: the projector's own LOTUS opening (the soul); a moire, lips, a
    seven-point star; the verse: a game controller going off, a figure beside its spirit, the puppet pulled into a
    dance, a dancer (the body).
  * The build (32-39), CYAN, by addition: one beam, two, the A-Knot drawing itself in, a fan swinging, beams
    sweeping, the A-Knot in an echo, a lattice, a tunnel rushing, a riser.
  * Drop 1 (40-55), RED: THE MOTIF lands: the hands touch, a spark, twelve rays. A kiss, the heart beating, a flame;
    the A-Knot as A PAIR; the title phrase: THE MOTIF clasped, sixteen rays; the projector's own LIGHTNING (the
    charge between them).
  * Drop 1's second half (56-71), RED AND GOLD, the heat: the needle into the red, an embrace, the steering wheel
    thrown hard, wings; the A-Knot in a halo; a twirl, a face with a heart in its head, hands in the air; a haze
    sweep between the pictures (this phrase's roll).
  * THE BREAK (72-79), WHITE AND BLUE: eight bars of beams in the air and no picture: two strands of a helix winding
    round each other, arcs flipping overhead, a rolling swell, a portal, three planes, a gateway, a sunburst breathing, one
    beam sweeping the room.
  * The second build (80-87), PURPLE AND GOLD: the verse again: DJ decks, a heart made whole, the twirl, the spirit
    and the body leaping; lattices, scissors and gates between the lines; a riser.
  * THE PEAK (88-103), THE RAINBOW: THE MOTIF with the A-Knot as the spark where the hands meet, twenty rays of every
    colour; scissors and stars of every colour, the A-Knot in every colour, the projector's own DANCER, the jump,
    a blaze; THE END OF THE STORY (bar 98): the two hands clasped under a heart in twenty-four rays of every colour (the intro's two
    beams, four rays, answered); the credits.
  * THE MOTIF: THE TOUCH, two hands reaching across the wall and meeting in a burst of rays: two beams, four blue
    rays (bar 0); hands nearly touching, eight purple (13); touching with a spark, twelve red (40); clasped, sixteen
    red (47); touching with the A-Knot for the spark, twenty of every colour (88); clasped under a heart, twenty-four
    of every colour (98); and last, touching over the title as the song fades (105).
  * The "control" line comes back eight times and never looks the same (`CONTROL`): a puppet, a wheel, a controller,
    the puppet dancing, a needle in the red, the wheel thrown, decks, a twirl, each in its section's colours. The
    "body" line six times (`SOUL`), each a different picture of a body and its soul.

WHAT SETS IT APART: THINGS THAT MEET. The palette goes from cold to hot as the two come together (blue and purple,
purple and red, cyan, red, red and gold, a white-blue breath, purple and gold, then every colour). Words in Times
Italic (a slanted serif, like a whisper; the plain face where it cannot be read), one colour, under the picture. The
signature family is CONVERGENCE: beams from the two sides of the wall meeting above and below each picture
(`meet`), bursts of rays from the point where the hands touch, and looks made of two things meeting (a double helix,
an infinity, a moire, scissor planes, a blade duel, crossing curtains, two beams turning round each other). Line looks are chosen away
from the last songs' (spotlight cones, lissajous figures, nested polygons, roses, spirograph 7:2 and 8:3): ripples,
waves, a star 7:3 and 9:4, a flower clock, a galaxy, blade duels, a
tunnel run, a supernova. Six A-Knot forms (drawing itself in, a pair, a halo, an echo, every colour, the spark in the
motif) and the projector's own lotus, lightning and dancer. A drop phrase gets a haze sweep between its pictures one
time in three by a seeded roll (`haze_drops`): this song's dice gave it to drop 1's second half (bar 56) only.

COLOUR, a plan per section: blue and purple (intro), purple and red (groove, verse), cyan (build), red (drop 1), red
and gold (its second half), white and blue (the break), purple and gold (the second build); THE WHOLE RAINBOW only
from bar 88 (PEAK); white and gold for the credits.

CREDITS: MPH (two bars), MEGRA (two bars), then the title on its own last sung line (two bars), and the title once
more under the motif's hands as the song fades; dark as it stops.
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
from ..motion import (BLUE, CYAN, GOLD, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Skin To Skin"
ARTIST = "MPH, Megra"
CREDITS = ("MPH", "MEGRA")
AUDIO = "music/skin-to-skin.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "skin-to-skin-lyrics.txt"
DURATION = 192.70

BPM = 137.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.027                     # the first downbeat: the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: blue and purple"), (16, "the groove: purple and red"), (24, "the verse: purple and red"),
    (32, "the build: cyan"), (40, "DROP 1: red"), (56, "drop 1, the heat: red and gold"),
    (72, "the break: haze"), (80, "the second build: purple and gold"), (88, "THE PEAK: RAINBOW"),
    (100, "credits")]
DROPS = (40, 88)                             # the hits a drop lands on out of the dark
DROP_PHRASES = (40, 56, 88)                  # the drops' sixteen-bar phrases, each rolled for a haze sweep
PEAK = 88                                    # the rainbow waits for this bar
END = 108                                    # the song has all but stopped here
HAZE_BARS = (72, 80)                         # the break, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop phrase gets a haze sweep between its pictures
BLACKOUT = 0.65
DROP_DARK = 0.32                             # the dark at the head of a drop's first frame
TITLE_WORD = TITLE.upper()
FONT = "Times Italic"                        # the words: a slanted serif, one colour
PLAIN = "Futural"                            # for a word too dear for the italic, and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((40, 72), (88, 100))               # bars where every still picture turns like a coin
COIN = 165                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops (at the least)
WORD_PULSE = 110                             # a line's frame breathes in size while it lives a bar and a half or more
WORD_FANS = 230                              # how hard a line's frame sways: its word and the beams round it
SPIN = 160                                   # how fast a line's picture (and the beams meeting round it) turns round
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.4           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 120                          # points for a credit's lettering
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
# The show only picks the hook's words, but the guard holds whatever page is pasted.
BLOCKED: set[str] = {"99754106", "e5d14b9f", "e42b93cc", "091e87c7"}

# Where the voice is: (bar, beat, beats sung, the page's line). The page has no headers: lines 0-1 the "control"
# phrase, 2 the title phrase, 3-6 the verse ("control" and "body" in turn), 7 the title phrase, 8-11 and 12-15 the
# verse again, 16 the title phrase. See the docstring for how each was placed.
PHRASES = {
    "a": [(7, 1.5, 4, 0), (11, 1.5, 4, 1), (13, 3.25, 5, 2)],                     # the intro
    "b": [(24, 1.5, 4, 3), (26, 1.0, 4, 4), (28, 1.5, 4, 5), (30, 1.0, 4, 6)],    # the verse
    "c": [(47, 3.5, 5, 7)],                                                          # drop 1: the title phrase
    "d": [(56, 1.5, 4, 8), (58, 1.0, 4, 9), (60, 1.5, 4, 10), (62, 1.0, 4, 11)],  # drop 1, the heat: the verse
    "e": [(80, 1.5, 4, 12), (82, 1.0, 4, 13), (84, 1.5, 4, 14), (86, 1.0, 4, 15)],  # the second build
    "f": [(103, 3.0, 5, 16)],                                                        # the last line: the title
}
COVERED: dict[str, str] = {}                 # every line gets a frame of its own


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1: red' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """The pasted lyrics page at music/skin-to-skin-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: a0-a2 the intro, b0-b3
    the verse, c0 drop 1's title phrase, d0-d3 the verse in drop 1, e0-e3 the verse in the second build, f0 the last
    line. The page's lines are taken by their place on it (it has no headers). lyrics: the pasted text ("" = none);
    None reads lyrics_source()."""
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
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}"
                    + (f"  [{COVERED[s.role]}]" if s.role in COVERED else ""))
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

_arc, _all, _move = icons._arc, icons._all, icons._move


def marionette(k: int = 0) -> list:
    """A puppet on strings under its wooden control: 0 hanging still, arms held out by the strings; 1 the control
    tipped and the puppet pulled into a dance (one arm up, the other down, a knee lifted)."""
    k %= 2
    if k == 0:
        control = [(0, [[-34, 92], [34, 92]]), (0, [[0, 100], [0, 70]])]
        hands, head = ((-64, -4), (64, -4)), (0, 34)
        body = [(0, _arc(0, 34, 12, 12, 90, 450, 6)), (0, [[0, 22], [0, -38]]),
                (0, [[-64, -4], [-30, 12], [0, 16], [30, 12], [64, -4]]), (0, [[-20, -98], [0, -38], [20, -98]])]
        ends = ((-34, 92), (34, 92), (0, 70))
    else:
        control = [(0, _move([[-34, 0], [34, 0]], turn=-18, dy=88)), (0, _move([[0, 8], [0, -20]], turn=-18, dy=88))]
        hands, head = ((-62, 44), (60, -22)), (-4, 36)
        body = [(0, _arc(-4, 36, 12, 12, 90, 450, 6)), (0, [[-3, 24], [2, -38]]),
                (0, [[-62, 44], [-30, 22], [-2, 16], [30, 2], [60, -22]]),
                (0, [[22, -98], [2, -38], [-26, -58], [-18, -92]])]
        ends = tuple(tuple(p) for p in _move([[-34, 0], [34, 0], [0, -20]], turn=-18, dy=88))
    strings = [(1, [list(ends[0]), list(hands[0])]), (1, [list(ends[1]), list(hands[1])]),
               (1, [list(ends[2]), [head[0], head[1] + 12]])]
    return control + body + strings


def steering_wheel(k: int = 0) -> list:
    """A steering wheel: 0 straight ahead, rim, hub and three spokes; 1 thrown hard round, with two marks of the
    turn outside the rim."""
    k %= 2
    turn = (0, 62)[k]
    parts = [(0, _arc(0, 0, 80, 80, 0, 360, 14)), (1, _arc(0, 0, 18, 18, 0, 360, 6)),
             (0, [[-80, 0], [-18, 0]]), (0, [[18, 0], [80, 0]]), (0, [[0, -18], [0, -80]])]
    out = _all(parts, turn=turn)
    if k:
        out += [(1, _arc(0, 0, 95, 95, 100, 140, 3)), (1, _arc(0, 0, 95, 95, -80, -40, 3))]
    return out


def embrace(k: int = 0) -> list:
    """Two people holding each other close, leaning in, arms round each other: 0 face to face; 1 cheek to cheek,
    swaying, a small heart rising over them."""
    k %= 2
    hx = (22, 15)[k]
    left = [(0, _arc(-hx, 62, 14, 14, 90, 450, 6)), (0, [[-hx + 2, 48], [-34, -30]]),
            (0, [[-56, -98], [-34, -30], [-20, -98]]), (0, [[-26, 34], [6, 20], [34, 22]])]
    right = [(1, _arc(hx, 62, 14, 14, 90, 450, 6)), (1, [[hx - 2, 48], [34, -30]]),
             (1, [[56, -98], [34, -30], [20, -98]]), (1, [[26, 30], [-6, 12], [-34, 16]])]
    if k == 0:
        return left + right
    heart = [(1, _move(icons._heart_outline(8), scale=0.16, dy=84))]
    return _all(left + right, turn=-6, scale=0.95) + heart


PICTURES = {
    "marionette": icons.Icon(marionette, 2, {11: 150}, "a puppet on strings under its control: hanging still, then the control tipped and the puppet pulled into a dance; a warp"),
    "steering_wheel": icons.Icon(steering_wheel, 2, {11: 140}, "a steering wheel straight ahead, then thrown hard round with marks of the turn; spin it"),
    "embrace": icons.Icon(embrace, 2, {11: 120}, "two people holding each other close, then cheek to cheek and swaying, a little heart rising; turn it like a coin"),
}
icons.add(PICTURES, {"marionette": (3, {"story", "control", "dance"}), "steering_wheel": (2, {"travel", "control", "story"}),
                     "embrace": (2, {"love", "story", "party"})})
MINE = tuple(PICTURES)


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"gamepad": "arrow", "speedometer": "stopwatch", "decks": "speaker", "spirit": "sparkle",
            "jigsaw_heart": "heart", "lips": "heart", "flame": "sun", "face_profile": "eye", "wings": "sparkle",
            "handshake": "touch"}


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        _kit()
    if name not in icons.ICONS:
        name = BORROWED.get(name, "sparkle")
        k = k % icons.ICONS[name].steps
    return icons.icon(name, k, colors, size, x, y, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def haze_drops(slug: str = "skin-to-skin") -> tuple[int, ...]:
    """The drop phrases that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the phrase's bar), one chance in three."""
    return tuple(n for n in DROP_PHRASES if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop phrase's sweep goes if it rolls one: (bar, beat, look, its colours).
SWEEPS = {40: (50, 1, "haze:beam_sweep", ("red", "white")),
          56: (66, 0, "haze:scissor_planes", ("yellow", "red")),
          88: (93, 1, "haze:fan_swing", SIX)}

# The break through the haze, bars 72-79: (bar, beat, look, what it does, its colours). No picture.
HAZE_SECTION = (
    (72, 0, "haze:double_helix", "two strands of light winding round each other", ("white", "blue")),
    (73, 0, "reel:arcs", "arcs of light flipping overhead", ("blue", "white")),
    (74, 0, "haze:three_planes", "three planes of light turning", ("white", "blue")),
    (75, 0, "haze:portal", "a portal opening", ("blue", "white")),
    (76, 0, "haze:rolling_swell", "a swell of beams rolling", ("white", "blue")),
    (77, 0, "haze:sunburst_breathe", "a sunburst breathing", ("white", "blue")),
    (78, 0, "haze:gateway", "a gateway of beams", ("blue", "white")),
    (79, 0, "reel:one_beam", "one beam sweeping the room", ("white",)),
)


def tint(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """A drawn look in this song's colours: its colours, in the order they first appear, become `colors`."""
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


def retint(scenes: list, colors: tuple) -> list:
    """A Program list in this song's colours: the colours its steps use, in order of appearance, become `colors`."""
    from .. import library
    palette = library.program_colors(colors)
    seen: list = []
    for sc in scenes:
        c = sc.channels.get("color")
        if c is not None and c not in seen:
            seen.append(c)
    swap = {c: palette[i % len(palette)] for i, c in enumerate(seen)}
    out = []
    for sc in scenes:
        if sc.channels.get("color") in swap:
            sc = dataclasses.replace(sc, channels={**sc.channels, "color": swap[sc.channels["color"]]})
        out.append(sc)
    return out


def word(text: str, color: str, budget: int, height: float = 150, width: float = 320, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word in one colour, in the italic if it reads in the points there are (else the plain font)."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    if len(text) < 3 or not motion.readable(text, font, budget):
        font = PLAIN
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def fits(text: str, budget: int) -> bool:
    """True if the word can be written readably in `budget` points (in the italic, or else the plain font)."""
    return motion.readable(text, FONT, budget) or motion.readable(text, PLAIN, budget)


def face(text: str, budget: int) -> str:
    """The font a word goes up in: the italic when it reads in `budget` points, else the plain one."""
    return FONT if len(text) >= 3 and motion.readable(text, FONT, budget) else PLAIN


# --- the signature: beams from the two sides meeting --------------------------------------------------------

def low_meet(colours: tuple, per: int = 3, top: float = -225) -> list[list[int]]:
    """Beams from the two sides of the floor meeting under a word: each runs from a side wall low down to a point
    on the floor's middle line, every one ending below `top`, so it never crosses the letters."""
    out = []
    for i in range(per):
        y0 = -330 + 32 * i
        meet_y = top - 30 * (per - 1 - i)
        for sx in (-1, 1):
            out += motion.segs([((sx * 330, y0), (sx * 16 * (i + 1), meet_y))], colours[i % len(colours)])
    return out


def meet(colours: tuple, per: int = 2, clear: float = 215) -> list[list[int]]:
    """Beams from both side walls meeting in chevrons above and below a picture: the top ones end above y = clear
    and the bottom ones below -clear, so they frame the picture and never cross it."""
    out = low_meet(colours, per, -clear)
    for i in range(per):
        y0 = 330 - 32 * i
        meet_y = clear + 30 * (per - 1 - i)
        for sx in (-1, 1):
            out += motion.segs([((sx * 330, y0), (sx * 16 * (i + 1), meet_y))], colours[(i + 1) % len(colours)])
    return out


def burst(rays: int, colours: tuple, cy: float = 0, inner: float = 130, spread: float = 48) -> list[list[int]]:
    """A burst of light where the two hands meet: `rays` beams out from (0, cy), half fanning up and half down
    within `spread` degrees of the upright (never sideways, where the arms are), starting `inner` from it and
    running to the wall's edge; the colours take turns."""
    out, half = [], max(1, rays // 2)
    for i in range(half):
        a = math.radians(90 - spread + 2 * spread * (i + 0.5) / half)
        for sy in (1, -1):
            dx, dy = math.cos(a), sy * math.sin(a)
            t = min(330 / max(abs(dx), 1e-6), (330 - sy * cy) / abs(dy))
            out += motion.segs([((inner * dx, cy + inner * dy), (t * dx, cy + t * dy))],
                               colours[(2 * i + (sy < 0)) % len(colours)])
    return out


def the_touch(name: str, k: int, rays: int, colours: tuple, size: float = 300, knot: bool = False,
              heart: bool = False, inner: float = 130) -> list[list[int]]:
    """THE MOTIF: two hands (step k of `name`: `touch` or `handshake`) reaching across the wall and meeting in the
    middle, in a burst of `rays` beams; the A-Knot the spark where they meet, or a heart over them, when they have
    earned it."""
    each = colours == SIX
    hands = P(name, k, colours if not each else ("white", "yellow"), size)
    out = hands + burst(rays, colours, inner=inner)
    if knot:
        mark = brand.knot("white", size=130, budget=34)
        out += art.shift(mark, dy=118 - (max(p[1] for p in mark) + min(p[1] for p in mark)) / 2)
    if heart:
        out += P("heart", 1, ("red", "white") if each else colours, 90, y=130)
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
        prog:, reel: lists) only if it can be sent in time, in `colors` (`retint`), a drawn frame (logo:, geo:,
        haze:) through `pic`, so it is thinned to the room like any picture, and recoloured into `colors` (`tint`).
        The cue carries the look's id as `look` (its own motion is left alone by `steady`)."""
        from .. import library  # imported here: the library imports every song, this one too
        step = next(st for st in library.LIBRARY[look_id].steps(grid=G, beats=beats, text=text) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, tint(step.points, colors) if colors else step.points, step.motion)
        else:
            beat = round(beat, 1)
            at = bar(n, beat)
            scenes, last = step.scenes, self.last(at)
            if colors and not look_id.startswith("prog:"):
                scenes = retint(scenes, colors)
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
             spot: bool = False) -> show.Cue | None:
        """A sung line, on its measured onset: its pictures (above) and word `index` of the line (below, one clean
        copy in the show's italic, one colour) over beams meeting across the floor, swaying hard; or, with no lyrics
        page, a word that stays off the wall or no room for a readable word, the pictures alone, bigger, over the
        beams. spot: the pictures alone, big, between beams meeting above and below, the frame turning about its
        upright (a line that gives its moment to the picture rather than a word). pictures: [(name, step, colours,
        size, x, y)]."""
        n, beat = self.onset(role)
        room = self.room(bar(n, beat) - SLACK)
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        hue = pictures[0][2]

        def drawn(scale: float, lift: float) -> list[list[int]]:
            return [q for name, k, cols, size, x, y in pictures
                    for q in P(name, k, cols, size * scale, x=x * scale, y=y * lift, each=cols == SIX)]

        if spot:
            beams = meet(SIX if hue == SIX else (hue[-1], hue[0]), 2, 225)
            return self.pic(n, beat, f"{what}: {how}, turning between beams that meet", drawn(2.5, 0.0) + beams,
                            {6: SPIN, 11: 60}, role=role, names=names)
        beams = low_meet((colour,) if colour != "white" else (hue[0] if hue != SIX else "white",))
        sway = {5: WORD_PULSE, **motion_, 11: max(motion_.get(11, 0), WORD_FANS)}     # steady() drops the pulse on a short-lived frame
        said = self.key(role, index) if index is not None else None
        if said:
            pic = drawn(1.9, 0.85)
            budget = min(room - len(pic) - len(beams), 100)
            if fits(said, budget):
                font = face(said, budget)
                letters = word(said, colour, budget, 130, y=-95, font=font)
                return self.pic(n, beat, f"{what}: the line's word ({font}) {how}", pic + letters + beams, sway,
                                role=role, text=said, names=names)
        return self.pic(n, beat, f"{what}: {how}", drawn(1.8, 0.2) + beams, sway, role=role, names=names)

    def scene(self, n: float, beat: float, what: str, pictures, colours: tuple, motion_: dict | None = None) -> show.Cue | None:
        """A picture between the lines (no word): big, between beams meeting above and below it."""
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        points = [q for name, k, cols, size, x, y in pictures for q in P(name, k, cols, size, x=x, y=y, each=cols == SIX)]
        return self.pic(n, beat, what, points + meet(colours, 2, 225), motion_ or {11: 160}, names=names)


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone.

def _p(name, k, cols, size=80, x=0, y=165):
    return (name, k, cols, size, x, y)


# The "control" line, eight times, never the same: a puppet, a wheel, a controller, the puppet dancing, a needle in
# the red, the wheel thrown, decks, a twirl (one leads the other).
CONTROL = (
    ("a0", -1, [_p("marionette", 0, ("purple", "white"))], "white", {11: 150}, "a puppet hanging on its strings (taken control of)"),
    ("a1", -1, [_p("steering_wheel", 0, ("blue", "white"))], "purple", {11: 160}, "a steering wheel, someone else's hands on it"),
    ("b0", -1, [_p("gamepad", 1, ("red", "white"))], "white", {11: 160}, "a game controller, its buttons going off"),
    ("b2", -1, [_p("marionette", 1, ("purple", "red"))], "red", {11: 170}, "the puppet pulled into a dance"),
    ("d0", -1, [_p("speedometer", 2, ("yellow", "red"))], "red", {11: 180}, "a needle swung into the red"),
    ("d2", None, [_p("steering_wheel", 1, ("red", "yellow"))], "white", {11: 180}, "the wheel thrown hard round"),
    ("e0", -1, [_p("decks", 1, ("purple", "yellow"))], "yellow", {11: 180}, "DJ decks, the faders moving"),
    ("e2", -1, [_p("couple", 1, ("yellow", "purple"), 85)], "white", {11: 190}, "a twirl: one leads, the other follows"),
)
# The "body" line, six times: a body and its soul, a new picture each time.
SOUL = (
    ("b1", -1, [_p("person", 0, ("purple", "white"), 70, x=-48), _p("spirit", 1, ("red", "white"), 70, x=48)], "white",
     {11: 160}, "a figure and its spirit beside it (body and soul)"),
    ("b3", 1, [_p("dancer", 1, ("red", "purple"))], "purple", {11: 170}, "a dancer (the body)"),
    ("d1", -1, [_p("embrace", 0, ("red", "yellow"), 85)], "yellow", {11: 180}, "two people holding each other close"),
    ("d3", None, [_p("wings", 1, ("yellow", "red"))], "white", {11: 190}, "wings beating (the soul taking flight)"),
    ("e1", -1, [_p("jigsaw_heart", 1, ("purple", "yellow"))], "purple", {11: 180}, "two halves of a heart made whole"),
    ("e3", 1, [_p("spirit", 2, ("yellow", "white"), 70, x=-48), _p("dancer", 3, ("purple", "white"), 70, x=48)],
     "white", {11: 190}, "the spirit and the body leaping together"),
)
SPOTS = {"d2", "d3"}
LINES = {row[0]: row for row in CONTROL + SOUL}


def sing(s: Score, role: str, section: str) -> show.Cue | None:
    """A sung line from LINES: its picture and its word."""
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, spot=role in SPOTS)


# --- the song ---------------------------------------------------------------------------------------------------

def title_lines(colour: str, budget: int = 120, y: float = 115) -> list[list[int]]:
    """The title in the plain face on two lines (its first two words over its last), big enough to read."""
    first, _, last = TITLE_WORD.rpartition(" ")
    scheme = {"yellow": "gold", "purple": "violet"}.get(colour, colour)
    return art.shift(motion.stacked([first, last], PLAIN, scheme, budget=budget), dy=y)


def title_card(colour: str, beams: str, budget: int = 110) -> list[list[int]]:
    """The title over beams meeting across the floor."""
    return title_lines(colour, budget, 60) + low_meet((beams,), 2, -225)


def _intro(s: Score) -> None:
    """Bars 0-15: blue and purple, apart: THE MOTIF small (two beams), the title, ripples, an infinity, waves, a
    serpent, a heartbeat; the two "control" lines; THE MOTIF again on the title phrase (hands nearly touching).
    Beams turn between every frame (a list two and a half beats after each)."""
    m = motion
    s.pic(0, 0, "Intro: THE MOTIF, small: two beams reaching in from the edges, four blue rays",
          the_touch("touch", 0, 4, ("blue", "purple"), 280, inner=110), {11: 150}, names=("touch",))
    s.pic(1, 0, f"Intro: the title, '{TITLE_WORD}', purple ({PLAIN})", title_card("purple", "blue"), {11: 150}, text=TITLE_WORD)
    s.lit(1, "Intro: two beams turning round each other, blue and purple", busy(m.twin(BLUE, VIOLET, 0), "twist")[:8], 4, beat=2.5)
    s.lit(2, "Intro: ripples spreading, blue", "seq:ripple", 4, beat=2, colors=("blue",))
    s.look(3, 1, "geo:infinity", "Intro: an infinity, two loops meeting", colors=("purple", "blue"))
    s.lit(3, "Intro: orbits round each other, blue and purple", m.strobe(busy(m.orbit(BLUE, VIOLET, 0), "twist")[:8]), 4, beat=3.5)
    s.lit(4, "Intro: a serpent of light, purple", "seq:serpent", 4, beat=2, colors=("purple",))
    s.look(5, 0.5, "geo:waves_flow", "Intro: waves flowing, blue and purple", colors=("blue", "purple"))
    s.lit(5, "Intro: scissors of light, blue and purple", busy(m.scissor(BLUE, VIOLET, 0), "twist")[:8], 4, beat=3)
    s.lit(6, "Intro: pinwheels strobing, purple and blue", m.strobe(busy(m.pinwheel(VIOLET, BLUE, 1), "twist")[:12]), 4, beat=2)
    sing(s, "a0", "The intro")
    s.lit(8, "Intro: the hats in: a fan scanning, purple and blue", busy(m.fan_scan(VIOLET, BLUE, 0), "twist")[:8], 4, beat=0)
    s.lit(8, "Intro: a heartbeat (the body), purple", "seq:heartbeat", 4, beat=2, colors=("purple",))
    s.lit(9, "Intro: rings rushing out, purple and blue", busy(m.tunnel(VIOLET, BLUE, 0), "twist")[:8], 4, beat=0.5)
    s.lit(9, "Intro: scissors closing, purple and blue", busy(m.scissor(VIOLET, BLUE, 1), "twist")[:12], 4, beat=3)
    s.lit(10, "Intro: petals opening, strobing, blue and purple", m.strobe(busy(m.bloom(BLUE, VIOLET, 0), "twist")[:12]), 4, beat=2)
    sing(s, "a1", "The intro")
    s.lit(12, "Intro: stars chasing, blue and purple", m.strobe(busy(m.star_chase(BLUE, VIOLET, 0), "twist")[:8]), 4, beat=0)
    s.lit(12, "Intro: a lattice of beams, purple and blue", busy(m.lattice(VIOLET, BLUE, 0), "flip")[:8], 4, beat=2.5)
    s.pic(13, 3.25, "Intro: THE MOTIF again on the title phrase: hands nearly touching, eight purple rays",
          the_touch("touch", 2, 8, ("purple", "white"), 290), {11: 170}, role="a2", names=("touch",))
    s.lit(14, "Intro: gates rushing in, purple and blue", m.strobe(busy(m.gate_rush(VIOLET, BLUE, 0), "twist")[:8]), 4, beat=2)
    s.lit(15, "Intro: the fill: the star strobing, purple and white", m.strobe(busy(m.star_strobe(VIOLET, WHITE, 1), "twist")[:8]), 4, beat=0.5)


def _groove(s: Score) -> None:
    """Bars 16-31: purple and red, warming: the projector's own lotus (the soul); a moire, lips, a star of seven;
    the verse: a picture and a word on every line, beams between."""
    m = motion
    s.look(16, 0, "prog:animation_a:26", "The groove: A LOTUS opening (the projector's own: the soul)", 8)
    s.look(18, 0, "geo:moire_flip", "The groove: a moire flipping, two layers touching", colors=("purple", "red"))
    s.lit(18, "The groove: a curtain woven, purple and red", busy(m.weave(VIOLET, RED, 0), "twist")[:12], 4, beat=2.5)
    s.scene(19, 2, "The groove: lips, then a kiss blown, purple and red", [("lips", 1, ("red", "purple"), 205, 0, 0)],
            ("purple", "red"), {11: 160})
    s.lit(20, "The groove: crosses clicking, purple and red", m.strobe(busy(m.cross_click(VIOLET, RED, 0), "twist")[:8]), 4, beat=0.5)
    s.look(21, 0, "geo:star_7_3", "The groove: a seven-point star tumbling", colors=("red", "purple"))
    s.lit(21, "The groove: petals opening and closing, purple and red", busy(m.bloom(VIOLET, RED, 0), "twist")[:12], 4, beat=2.5)
    s.lit(22, "The groove: a flower opening like a clock, purple", "seq:flower_clock", 4, beat=2, colors=("purple", "red"))
    s.lit(23, "The groove: pinwheels, purple and red", busy(m.pinwheel(VIOLET, RED, 0), "twist")[:12], 4, beat=0)
    sing(s, "b0", "The verse")
    s.lit(25, "The verse: stars chasing, purple and red", m.strobe(busy(m.star_chase(VIOLET, RED, 0), "twist")[:8]), 4, beat=0)
    s.lit(25, "The verse: gates rushing in, purple and red", m.strobe(busy(m.gate_rush(VIOLET, RED, 0), "twist")[:12]), 4, beat=1.5)
    sing(s, "b1", "The verse")
    s.lit(26, "The verse: scissors of light, purple and red", busy(m.scissor(RED, VIOLET, 1), "twist")[:12], 4, beat=3.5)
    s.lit(27, "The verse: pinwheels strobing, purple and red", m.strobe(busy(m.pinwheel(VIOLET, RED, 1), "twist")[:12]), 4, beat=2)
    sing(s, "b2", "The verse")
    s.lit(29, "The verse: gates rushing in, red and purple", m.strobe(busy(m.gate_rush(RED, VIOLET, 1), "twist")[:8]), 4, beat=0)
    s.lit(29, "The verse: rings rushing out, red and purple", m.strobe(busy(m.tunnel(RED, VIOLET, 1), "twist")[:12]), 4, beat=1.5)
    sing(s, "b3", "The verse")
    s.look(30, 3, "geo:star_9_4", "The verse: a nine-point star tumbling", colors=("red", "purple"))
    s.lit(31, "The verse: a fan thrown side to side, purple and red", busy(m.fan_scan(VIOLET, RED, 1))[:12], 4, beat=1.5)


def _build(s: Score) -> None:
    """Bars 32-39: cyan, by addition: one beam, two, the A-Knot drawing itself in, a fan, beams sweeping,
    the A-Knot in an echo, a lattice, a tunnel rushing, a riser into the dark."""
    m = motion
    s.lit(32, "The build: ONE beam, turning, cyan", busy(m.beam(CYAN, 0), "twist")[:8], 4, beat=0)
    s.lit(33, "The build: TWO beams, cyan and white", busy(m.twin(CYAN, WHITE, 0), "twist")[:8], 4, beat=0)
    s.pic(34, 0, "The build: the A-Knot drawing itself in, over beams meeting under it",
          brand.knot_partial(0.7, "cyan") + low_meet(("white",), 3, -250), {11: 200}, names=("knot",))
    s.lit(35, "The build: a fan building, cyan and white", busy(m.fan_scan(CYAN, WHITE, 1))[:12], 4, beat=0)
    s.lit(35, "The build: beams scanning from the corners, cyan", busy(m.sweep(CYAN, WHITE, 1), "twist")[:8], 4, beat=2)
    s.look(36, 1, "logo:knot_echo", "The build: the A-Knot in an echo", colors=("cyan", "white"))
    s.lit(37, "The build: a lattice of beams, cyan and white", busy(m.lattice(CYAN, WHITE, 1), "flip")[:12], 4, beat=0)
    s.lit(38, "The build: a tunnel rushing at you, cyan", "seq:tunnel_run", 4, beat=0, colors=("cyan", "white"))
    s.rise(39, "Riser: four beams strobing faster and faster, cyan and red",
           lambda i: spec(motion.STAR4, color=(CYAN, RED)[i % 2], rotate=200, zoom=200), 3, 0.25, 0.1)


def _drop1(s: Score) -> None:
    """Bars 40-55: red: THE MOTIF lands (the hands touch); a kiss, the heart beating, a flame; the A-Knot as a
    pair; THE MOTIF clasped on the title phrase; the projector's own lightning; beams on every bar."""
    m = motion
    s.hit(40, "DROP 1: THE MOTIF: the hands touch, a spark, twelve red rays",
          the_touch("touch", 3, 12, ("red", "white"), 300), {11: 170}, names=("touch",))
    s.lit(40, "Drop 1: stars chasing, red and white", m.strobe(busy(m.star_chase(RED, WHITE, 1), "twist")[:12]), 4, beat=2.5)
    s.lit(41, "Drop 1: scissors of light, red and white", busy(m.scissor(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(42, 0.5, "logo:knot_pair", "Drop 1: the A-Knot as a pair", colors=("red", "white"))
    s.look(43, 0, "reel:cross_curtain", "Drop 1: curtains crossing", colors=("red", "white"))
    s.lit(43, "Drop 1: gates rushing in, red and white", m.strobe(busy(m.gate_rush(RED, WHITE, 1), "twist")[:12]), 4, beat=2.5)
    s.scene(44, 1, "Drop 1: the kiss", [("lips", 0, ("red", "white"), 205, 0, 0)], ("red", "white"))
    s.lit(45, "Drop 1: two blades duelling, red", "seq:blade_duel", 4, beat=0, colors=("red", "white"))
    s.lit(45, "Drop 1: pinwheels, red and white", m.strobe(busy(m.pinwheel(RED, WHITE, 1), "twist")[:12]), 4, beat=2.5)
    s.lit(46, "Drop 1: crosses clicking round, red and white", busy(m.cross_click(RED, WHITE, 1), "twist")[:12], 4, beat=2)
    s.pic(47, 3.5, "Drop 1: THE MOTIF on the title phrase: the hands clasped, sixteen red rays",
          the_touch("handshake", 1, 16, ("red", "white"), 300, inner=140), {11: 180}, role="c0", names=("handshake",))
    s.lit(48, "Drop 1: orbits strobing, red and white", m.strobe(busy(m.orbit(RED, WHITE, 1), "twist")[:12]), 4, beat=2.5)
    s.scene(49, 1, "Drop 1: the heart beating", [("heart", 1, ("red", "white"), 205, 0, 0)], ("white", "red"))
    if 40 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[40]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(50, "Drop 1: rails of beams racing, red and white", m.strobe(busy(m.rails(RED, WHITE, 1), "twist")[:12]), 4, beat=0)
    s.lit(50, "Drop 1: a star of two layers, red and white", "reel:star_double", 4, beat=2.5, colors=("red", "white"))
    s.lit(51, "Drop 1: a curtain woven into a lattice, red", busy(m.weave(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(52, 0, "prog:animation_a:15", "Drop 1: LIGHTNING, the charge between them (the projector's own)", 8)
    s.scene(54, 0, "Drop 1: a flame, licking up", [("flame", 2, ("red", "white"), 205, 0, 0)], ("red", "white"))
    s.lit(54, "Drop 1: rings rushing out, red", busy(m.tunnel(RED, WHITE, 1), "twist")[:12], 4, beat=2.5)
    s.lit(55, "Drop 1: petals opening, strobing, red and white", m.strobe(busy(m.bloom(RED, WHITE, 1), "twist")[:12]), 4, beat=1)


def _heat(s: Score) -> None:
    """Bars 56-71: red and gold, the heat: the verse's four lines over the beat, the A-Knot in a halo, a twirl, a
    face with a heart in its head, hands in the air; this phrase's haze sweep."""
    m = motion
    sing(s, "d0", "Drop 1, the heat")
    s.lit(57, "The heat: stars chasing, red and gold", m.strobe(busy(m.star_chase(RED, GOLD, 1), "twist")[:12]), 4, beat=0.5)
    sing(s, "d1", "Drop 1, the heat")
    s.lit(59, "The heat: petals opening, red and gold", busy(m.bloom(RED, GOLD, 1), "twist")[:12], 4, beat=0)
    s.lit(59, "The heat: gates rushing, gold and red", m.strobe(busy(m.gate_rush(GOLD, RED, 1), "twist")[:8]), 4, beat=2)
    sing(s, "d2", "Drop 1, the heat")
    s.lit(61, "The heat: a ladder of beams, red and gold", m.strobe(busy(m.ladder(RED, GOLD, 1))[:12]), 4, beat=0.5)
    sing(s, "d3", "Drop 1, the heat")
    s.lit(63, "The heat: scissors of light, gold and red", busy(m.scissor(GOLD, RED, 1), "twist")[:12], 4, beat=0)
    s.look(63, 2.5, "logo:knot_halo", "The heat: the A-Knot in a halo of rays", colors=("white", "yellow"))
    s.lit(64, "The heat: pinwheels strobing, red and gold", m.strobe(busy(m.pinwheel(RED, GOLD, 1), "twist")[:12]), 4, beat=1)
    s.scene(65, 0.5, "The heat: cheek to cheek, swaying, a heart rising", [("embrace", 1, ("red", "yellow"), 205, 0, 0)],
            ("yellow", "red"))
    if 56 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[56]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(66, "The heat: rails racing, red and gold", busy(m.rails(RED, GOLD, 1), "twist")[:12], 4, beat=0)
    s.lit(66, "The heat: a galaxy turning, gold and red", "seq:galaxy", 4, beat=2.5, colors=("yellow", "red"))
    s.scene(67, 1.5, "The heat: a face with a heart in its head", [("face_profile", 2, ("yellow", "red"), 205, 0, 0)],
            ("red", "yellow"))
    s.lit(68, "The heat: a curtain woven, red and gold", busy(m.weave(RED, GOLD, 1), "twist")[:12], 4, beat=0)
    s.lit(68, "The heat: rings closing, red and gold", m.strobe(busy(m.iris(RED, GOLD, 1), "twist")[:8]), 4, beat=2.5)
    s.lit(69, "The heat: crosses clicking, gold and red", m.strobe(busy(m.cross_click(GOLD, RED, 1), "twist")[:12]), 4, beat=1)
    s.scene(70, 0, "The heat: hands in the air", [("hands", 0, ("yellow", "red"), 205, 0, 0)], ("red", "yellow"))
    s.lit(70, "The heat: a fan thrown wide, red and gold", m.strobe(busy(m.fan_scan(RED, GOLD, 2))[:12]), 4, beat=2.5)
    s.lit(71, "The heat: the star strobing as the beat goes, gold", busy(m.star_strobe(GOLD, RED, 1), "twist")[:8], 4, beat=1.5)


def _haze(s: Score) -> None:
    """Bars 72-79: the break, white and blue: no picture for eight bars, only beams in the air."""
    for n, beat, look_id, what, hue in HAZE_SECTION:
        if look_id.startswith(("seq:", "reel:one")):
            s.lit(n, f"The haze: {what}", look_id, 4, beat=beat, colors=hue)
        else:
            s.look(n, beat, look_id, f"The haze: {what}", 4, colors=hue)
        if n in (73, 77):
            s.lit(n, "The haze: two beams turning slowly round each other", busy(motion.twin(BLUE, WHITE, 0), "twist")[:8], 4, beat=2.5)


def _build2(s: Score) -> None:
    """Bars 80-87: purple and gold: the verse again (decks, a heart made whole, the twirl, the spirit and the body
    leaping), beams between every line, a riser into the dark."""
    m = motion
    sing(s, "e0", "The second build")
    s.lit(81, "Second build: rings rushing out, purple and gold", m.strobe(busy(m.tunnel(VIOLET, GOLD, 1), "twist")[:8]), 4, beat=0)
    s.lit(81, "Second build: gates rushing, purple and gold", m.strobe(busy(m.gate_rush(VIOLET, GOLD, 1), "twist")[:8]), 4, beat=1.5)
    sing(s, "e1", "The second build")
    s.lit(82, "Second build: a lattice flipping, purple and gold", busy(m.lattice(VIOLET, GOLD, 1), "flip")[:12], 4, beat=3.5)
    s.lit(83, "Second build: scissors strobing, gold and purple", m.strobe(busy(m.scissor(GOLD, VIOLET, 1), "twist")[:12]), 4, beat=2)
    sing(s, "e2", "The second build")
    s.lit(85, "Second build: pinwheels, purple and gold", m.strobe(busy(m.pinwheel(VIOLET, GOLD, 1), "twist")[:12]), 4, beat=0)
    s.lit(85, "Second build: stars chasing, gold and purple", m.strobe(busy(m.star_chase(GOLD, VIOLET, 1), "twist")[:8]), 4, beat=1.5)
    sing(s, "e3", "The second build")
    s.rise(87, "Riser: the star strobing faster and faster, gold and purple",
           lambda i: spec(motion.STAR8, color=(GOLD, VIOLET)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 3, 0.25, 0.1, beat=0)


def _peak(s: Score) -> None:
    """Bars 88-99: THE RAINBOW: THE MOTIF with the A-Knot for the spark; beams of every colour, the A-Knot in every
    colour, the projector's own dancer, the jump, a blaze; THE END OF THE STORY."""
    m, r = motion, motion.rainbow
    s.hit(88, "THE PEAK: THE MOTIF: the hands touch, the A-Knot the spark, twenty rays of every colour",
          the_touch("touch", 3, 20, SIX, 300, knot=True, inner=190), {11: 180}, names=("touch", "knot"))
    s.lit(88, "Rainbow: stars chasing and strobing in every colour", m.strobe(busy(r(m.star_chase, 1), "twist")[:12]), 4, beat=2.5)
    s.lit(89, "Rainbow: scissors of every colour, strobing", m.strobe(busy(r(m.scissor, 1), "twist")[:12]), 4, beat=1.5)
    s.lit(90, "Rainbow: rings rushing out in every colour, strobing", m.strobe(busy(r(m.tunnel, 1), "twist")[:12]), 4, beat=0.5)
    s.lit(91, "Rainbow: gates rushing in every colour, strobing", m.strobe(busy(r(m.gate_rush, 1), "twist")[:12]), 4, beat=0)
    s.look(91, 2.5, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.look(92, 2, "prog:animation_b:2", "The peak: A DANCER (the projector's own)", 7)
    s.scene(94, 0, "Rainbow: the jump, every colour", [("dancer", 3, SIX, 205, 0, 0)], SIX)
    s.lit(94, "Rainbow: petals opening in every colour, strobing", m.strobe(busy(r(m.bloom, 1), "twist")[:12]), 4, beat=2.5)
    s.look(95, 0.5, "reel:rainbow_star", "Rainbow: a star of every colour spinning")
    s.lit(95, "Rainbow: a curtain woven in every colour, strobing", m.strobe(busy(r(m.weave, 1), "twist")[:12]), 4, beat=3)
    s.scene(96, 2, "Rainbow: a blaze, the soul on fire", [("flame", 3, SIX, 205, 0, 0)], SIX)
    s.lit(97, "Rainbow: a supernova", "seq:supernova", 4, beat=0.5)
    s.pic(98, 0, "THE END OF THE STORY: the hands clasped under a heart, twenty-four rays of every colour",
          the_touch("handshake", 1, 24, SIX, 300, heart=True, inner=200), {11: 160}, names=("handshake", "heart"))
    s.lit(99, "Rainbow: pinwheels of every colour", m.strobe(busy(r(m.pinwheel, 1), "twist")[:12]), 4, beat=0)


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _credits(s: Score) -> None:
    """Bars 100-107: the artists, each two bars over beams; the title on its own last sung line; the title once more
    under the motif's hands as the song fades; dark as it stops."""
    for i, (name, colour, fans) in enumerate(zip(CREDITS, ("yellow", "white"), (("white", "yellow"), SIX))):
        s.pic(100 + 2 * i, 0, f"Credit: '{name}', over fans of beams ({PLAIN})",
              word(name, colour, CREDIT_BUDGET, 170, 330, y=110, font=PLAIN) + credit_fans(fans), CREDIT_MOTION,
              text=name, least=0.5)
    s.pic(103, 3, f"The title: '{TITLE_WORD}' on its own last line, white over a rainbow ({PLAIN})",
          title_lines("white", CREDIT_BUDGET) + credit_fans(SIX), CREDIT_MOTION, text=TITLE_WORD, role="f0",
          names=("title",), least=0.5)
    s.pic(105, 3, f"The last word: '{TITLE_WORD}' under the two hands touching ({PLAIN})",
          title_lines("yellow", 95, -120) + P("touch", 3, ("white", "yellow"), 260, y=130), CREDIT_MOTION,
          text=TITLE_WORD, names=("touch",), least=0.5)
    s.dark(bar(END), "end")


SCORE = (_intro, _groove, _build, _drop1, _heat, _haze, _build2, _peak, _credits)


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
        print(sheet(arg or "previews/skin-to-skin-icons.png"))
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
