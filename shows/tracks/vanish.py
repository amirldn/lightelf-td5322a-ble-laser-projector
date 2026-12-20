"""Vanish by MPH and Nevve: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/vanish.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/vanish-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 135.001 BPM, the first downbeat at 0.018 s, so bar n starts at 0.018 + 1.77776 n seconds. The analyser's
135 is right here (not two thirds or a half of it): the kick-fitted grid (tools.beatgrid) gives 135.001 with its
first beat at 0.018 s, and the bass sits exactly on the bar lines of that grid at every turn of the song: it comes
in on bar 34 (60.46 s) after a bar with none at all (bar 32), drops out on bar 66 (117.35 s), pulses on every other
bar of the build (67, 69, 71, 73: a four-beat period, so the bar lines are right) and comes back on bar 74
(131.57 s). At 90 BPM (two thirds) those turns would fall mid-bar. The song stops at bar 106 (188.4 s), still at full
power.

THE SONG, as whole bars (UK house: a sung verse over pads, a chorus, then two drops that carry the chorus):

    bars   0-15  the verse: four lines over pads and a soft beat (lines at 0, 4, 7.75 and 11.75)
    bars  16-26  the chorus: six lines, then the hook's one word, four times and three times
    bars  27-33  the build: two words of the night and the question, chopped; bar 32 has no bass
    bars  34-49  DROP 1: the lead, no words
    bars  50-65  drop 1 goes on: the chorus again over it, then the question and the night, chopped
    bars  66-73  the build again: no bass, no words, a riser (THE HAZE)
    bars  74-89  DROP 2, the biggest: the lead, no words (THE PEAK)
    bars  90-105 drop 2 goes on: the question chopped on every other bar; the song stops dead at 106

WHERE THE WORDS GO. Measured on the song: the mid channel's harmonic part (librosa HPSS) as a constant-Q picture
from F3 up, and its energy in the voice's band per quarter beat on the grid. The verse lines start on beat 0.75 of
bars 0 and 4 and beat 2.75 of bars 7 and 11 (clear: nothing else in the band). The chorus opens with a falling
glide right on bar 16; its lines follow on 17:0.75, 18:0, 19:2.75, 20:3.75 and 23:3.75, the hook's word on
25:0.75 and 26:0, the night on 27:0. Over drop 1 the same chorus comes back sixteen bars into the drop, its glide on
bar 50 and its lines on the same offsets (51:0.75 ... 57:3.75); there, under the drop's synths, they are good to
about half a beat. The chopped question and the night fall on 29:0.25, 30:0.5 and 31:2.5 in the build, 59:0.75 to
64:1 at the end of drop 1, and on beat 2 of every other bar from bar 90. The page's 31 lines are dealt to those in
order (it has no headers: `PHRASES`). `.venv/bin/python -m shows.tracks.vanish --slots --no-words` prints where
each lands without its words.

THE STORY the pictures tell: someone who stopped answering. Without them heaven is a long way up a stairway; the
heart is a ton weight and a balloon that will not rise; a wide-awake eye on the road at sunset; a hand mirror and a
speaker throbbing. Then THE GHOST: it appears, says no goodbye, vanishes in a puff; the moon, a mask, a thinking
head, eyes peeking from a hiding place, a door left ajar. Drop 1 is the ghosting itself: a phone ringing, a letter
written and never answered, footsteps walking away, an hourglass running out, the phone struck through; the
projector's own BATS. The chorus comes back colder: footprints, smoke rising into thin air, sealed lips. At the peak
the ghosts dance in every colour under the A-Knot (a mirror ball, a crowd with its hands up, the projector's own
HEXAGON TUNNEL and SWIRL). At the end the question is asked into the dark four times, and the ghost vanishes into
thin air for good: only its eyes and a few wisps are left, then the credits.
  * Verse (bars 0-15), BLUE AND WHITE (night), then GOLD, WHITE AND BLUE (the road at sunset): THE MOTIF, faint;
    a stairway into the clouds and the line's word; the title; a ton weight; a balloon tied down; an eye wide open;
    the road to the horizon under the sun; a hand mirror; a speaker; the A-Knot drawing itself in.
  * The chorus (16-26), GHOST GREEN AND WHITE: THE MOTIF whole on the first line; the title word four ways
    (`VANISH`); a puff of smoke; the moon; a theatre mask; a head wondering; eyes peeking; a door ajar.
  * The build (27-33), VIOLET AND WHITE: the night (stars, a bat) and the question (a door, eyes in the dark) in
    turn (`NIGHT`, `WHERE`), beams and a star between, a riser into the dark.
  * Drop 1 (34-49), GREEN AND VIOLET: a starburst on the downbeat; THE MOTIF appears, saying boo; the ghosting
    story; the A-Knot seen twice (an echo); the projector's own BATS; a new look every half bar to a bar.
  * Drop 1 goes on (50-65), CYAN, GREEN AND WHITE: THE MOTIF again on the chorus; the title word; smoke; sealed
    lips; the A-Knot in a halo; the night and the question again, never the same picture twice.
  * THE HAZE (66-73), WHITE AND BLUE: eight bars of beams in the air and no picture: a portal, a gateway, three
    planes, a liquid sky, a rolling swell, a double helix, a harp swept, a riser.
  * THE PEAK (74-89), THE RAINBOW: a rainbow burst on the downbeat; THE MOTIF with the A-Knot for its halo,
    twenty rays of every colour; the A-Knot in every colour; a mirror ball, a crowd, the ghost dancing; a haze
    sweep between the pictures; the projector's own HEXAGON TUNNEL and SWIRL.
  * THE END OF THE STORY (90-105), WHITE, VIOLET AND GREEN: the question and the night four times, the phone
    struck through, footprints leaving; then on bar 98 THE GHOST VANISHES INTO THIN AIR (the intro's faint ghost
    answered: now only its eyes are left, in twenty-four rays); the A-Knot undrawing itself; the credits.
  * THE MOTIF: THE GHOST, a sheet ghost in a ring of rays that break up as they go out, dissolving into thin air:
    fading, four blue rays (bar 0); whole, eight green (16); saying boo, twelve green and violet, whirling round
    on the wall (35); again on the chorus, sixteen cyan and green (50); under the A-Knot, twenty of every colour,
    whirling (75); gone but for its eyes, twenty-four white and violet (98). Elsewhere it turns like a coin.
  * The title word comes back four times and never looks the same (`vanish_word`): over the mist under the ghost
    fading; dissolving into a trail of wisps; under a puff of smoke; under the ghost's eyes, all that is left.
  * The night and the question come back six times each (`NIGHT`, `WHERE`), a new picture in its section's colours
    every time.

WHAT SETS IT APART: VANISHING. Light that breaks up as it goes, into thin air: the motif's rays are dashes that
thin out towards the walls (`fading_rays`); under every word a mist of broken beams lies on the floor and climbs
the side walls (`mist`, never across the letters); beam lists flicker out, their dark steps growing longer
(`fade_out`). The palette is night and ghost light: blue, ghost green, violet and cyan, with gold only for the sun
on the road. Words in SCRIPT (a thin copperplate hand, sentence case, one colour: a note left by someone who has
gone; the plain face where the hand cannot be read in the points there are), credits in the plain face. Line looks
chosen away from the last songs' (trampoline, Smoke): a spiral, a horizon grid running, a star of eight and three,
a torus knot, nested squares, an infinity flipping, a wavy ring, a ring between posts, a warp, an iris, a serpent, a
pulse grid, a square dance, a star pumping, a curtain chase, a supernova, a fan and a star chase in every colour,
and eight looks in the haze (a portal, a gateway, three planes, a liquid sky, a rolling swell, a double helix, a
harp swept, scissor planes). Seven A-Knot forms (drawing itself in, an echo, a halo, every colour, a pair, the halo
of the motif, undrawing itself) and the projector's own bats, hexagon tunnel and swirl. A drop gets a haze sweep
between its pictures one time in three by a seeded roll (`haze_drops`): this song's dice gave it to the peak only.

COLOUR, a plan per section: blue and white (the verse); gold, white and blue (the road); green and white (the
chorus); violet and white (the build); green and violet (drop 1); cyan, green and white (the chorus over the drop);
white and blue (the haze); THE WHOLE RAINBOW only from bar 74 (PEAK) to 90; white, violet and green for the end.

CREDITS: MPH (two bars), NEVVE (two bars), then the title, Vanish, in the hand over the mist; dark just before the
song stops.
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
from ..motion import (BLUE, CYAN, GOLD, GREEN, OFF, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Vanish"
ARTIST = "MPH, Nevve"
CREDITS = ("MPH", "NEVVE")
AUDIO = "music/vanish.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "vanish-lyrics.txt"
DURATION = 188.444

BPM = 135.001
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.018                     # the first downbeat: the kick grid's first beat (the bass lands on bars 34, 66, 74)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "the verse: blue"), (7, "the verse, the road: gold"), (16, "the chorus: ghost green"),
    (27, "the build: violet"), (34, "DROP 1: green and violet"), (50, "the chorus over the drop: cyan and green"),
    (66, "the haze: white and blue"), (74, "THE PEAK: RAINBOW"), (90, "the end of the story: white and violet"),
    (100, "credits")]
DROPS = (34, 74)                             # the hits a drop lands on out of the dark
DROP_PHRASES = (34, 74)                      # each drop rolled for a haze sweep between its pictures
PEAK = 74                                    # the rainbow waits for this bar
AFTER = 90                                   # and stops here: the end is white and violet
END = 105.875                                # dark here, just before the song stops (bar 106)
HAZE_BARS = (66, 74)                         # the second build, given over to beams in the haze
HAZE_ODDS = 1 / 3
BLACKOUT = 0.6
DROP_DARK_BEATS = 2.5                      # room for a real blackout and the Program mode switch before the hit
FONT = "Script"                              # the words: a thin copperplate hand, sentence case, one colour
PLAIN = "Futural"                            # for a word too dear for the hand, and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((34, 66), (74, 98))                # bars where every still picture turns like a coin
COIN = 190                                   # that turn
TURN = 175                                   # how a still picture turns anywhere else
LOOK_TURN = 150                              # a drawn line figure that only sways is set spinning at this
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 190                              # how hard a word sways in the drops (at the least)
WORD_PULSE = 110                             # a line's frame breathes in size while it lives a bar and a half or more
WORD_WIDTH = 230                             # a sung word's half-width at most: the mist's beams stay out beyond 290
WORD_FANS = 255                              # how hard a line's frame sways: its word and the mist under it
SPIN = 190                                   # how fast a line's picture turns round when it has the wall to itself
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_BUDGET = 110                          # points for a credit's lettering
LEAN = 45                                    # the most points a picture between the lines of a drop has
RAY_START = 165                              # the motif's rays start this far from the ghost's middle
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
TITLE_WORD = TITLE

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED: set[str] = {"99754106", "e5d14b9f", "e42b93cc", "091e87c7", "964d72e7", "316928e0"}

# Where the voice is: (bar, beat, beats sung, the page's line). The page has no headers: lines 0-3 the verse, 4-12
# the chorus, 13-15 the build, 16-26 the chorus over drop 1, 27-30 the question over drop 2. See the docstring.
PHRASES = {
    "a": [(0, 0.75, 7, 0), (4, 0.75, 6, 1), (7, 2.75, 10, 2), (11, 2.75, 9, 3)],                  # the verse
    "b": [(16, 0.0, 3, 4), (17, 0.75, 3, 5), (18, 0.0, 5, 6), (19, 2.75, 4, 7), (20, 3.75, 3, 8),
          (23, 3.75, 5, 9), (25, 0.75, 4, 10), (26, 0.0, 3, 11), (27, 0.0, 3, 12)],             # the chorus
    "c": [(29, 0.25, 4, 13), (30, 0.5, 3, 14), (31, 2.5, 4, 15)],                                # the build
    "d": [(50, 0.0, 3, 16), (51, 0.75, 3, 17), (52, 0.0, 5, 18), (53, 2.75, 4, 19), (54, 3.75, 3, 20),
          (57, 3.75, 5, 21), (59, 0.75, 4, 22), (61, 0.0, 3, 23), (62, 2.5, 4, 24), (63, 2.0, 3, 25),
          (64, 1.0, 4, 26)],                                                                       # over drop 1
    "e": [(90, 2.0, 2, 27), (92, 2.0, 2, 28), (94, 2.0, 2, 29), (96, 2.0, 2, 30)],                # over drop 2
}
COVERED: dict[str, str] = {}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1: green and violet' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """The pasted lyrics page at music/vanish-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: a0-a3 the verse, b0-b8
    the chorus, c0-c2 the build, d0-d10 the chorus over drop 1, e0-e3 the question over drop 2. The page's lines
    are taken by their place on it (it has no headers). lyrics: the pasted text ("" = none); None reads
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
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}"
                    + (f"  [{COVERED[s.role]}]" if s.role in COVERED else ""))
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: letters and digits only, sentence case, two letters or more; None if there is none
    or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if len(w) < 2 or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.capitalize()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in re.split(r"[\s,\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all, _move = icons._arc, icons._all, icons._move


def _ghost_outline(n: int = 8, sway: float = 0) -> list:
    """A sheet ghost's outline: up the left side, over the dome of its head, down the right side, then its
    ragged hem back along the bottom (`sway` leans the hem's points one way)."""
    dome = _arc(0, 12, 62, 72, 180, 0, n)
    hem = [[62, -80], [41 + sway, -62], [21, -82], [0 + sway, -62], [-21, -82], [-41 + sway, -62], [-62, -80]]
    return [[-62, -80], [-62, 12]] + dome[1:] + hem


def _eyes(dy: float = 0, tall: float = 15) -> list:
    return [(1, _arc(x, 30 + dy, 9, tall, 90, 450, 6)) for x in (-23, 23)]


def ghost(k: int = 0) -> list:
    """A sheet ghost, floating: 0 whole, its two eyes looking out; 1 arms up and mouth open (boo); 2 fading, its
    outline broken into dashes and its hem gone; 3 vanished into thin air, only its eyes and a few wisps left."""
    k %= 4
    if k == 0:
        return [(0, _ghost_outline())] + _eyes()
    if k == 1:
        arms = [(0, [[-60, -8], [-90, 22], [-84, 42]]), (0, [[60, -8], [90, 22], [84, 42]])]
        return [(0, _ghost_outline(8, 8))] + arms + _eyes(6, 12) + [(1, _arc(0, -10, 11, 16, 90, 450, 6))]
    if k == 2:
        side = lambda x: [[x, -80 + 23 * i] for i in range(5)]          # a side in four pieces
        line = side(-62) + _arc(0, 12, 62, 72, 180, 0, 10)[1:] + side(62)[::-1][1:]       # no hem
        dashes = [(0, line[i:i + 2]) for i in range(0, len(line) - 1, 2)]
        return dashes + _eyes()
    wisps = [(0, [[x, y], [x + 4, y + 14]]) for x, y in ((-44, 66), (-12, 84), (20, 72), (48, 58), (0, 52), (-30, 40))]
    return wisps + _eyes(-6)


def poof(k: int = 0) -> list:
    """A puff of smoke as something vanishes: 0 a round cloud of puffs with lines flying out of it; 1 the cloud
    gone to three little puffs drifting apart and a few specks."""
    k %= 2
    if k == 0:
        cloud = []
        for i in range(5):
            a = 90 + 360 * i / 5
            cx, cy = 38 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a))
            cloud += _arc(cx, cy, 34, 30, a - 95, a + 95, 4)[(1 if cloud else 0):]
        cloud.append(cloud[0])
        lines = [(1, [[84 * math.cos(math.radians(a)), 84 * math.sin(math.radians(a))],
                      [99 * math.cos(math.radians(a)), 99 * math.sin(math.radians(a))]]) for a in (20, 110, 200, 290)]
        return [(0, cloud)] + lines
    puffs = [(0, _arc(x, y, r, r, 0, 360, 6)) for x, y, r in ((-52, 22, 22), (40, 46, 18), (10, -48, 20))]
    specks = [(1, [[x, y], [x + 3, y + 3]]) for x, y in ((-84, -30), (78, -6), (-14, 86), (62, -70))]
    return puffs + specks


PICTURES = {
    "ghost": icons.Icon(ghost, 4, {11: 120}, "a sheet ghost floating: whole, saying boo with its arms up, fading to dashes, then gone but for its eyes; a sway"),
    "poof": icons.Icon(poof, 2, {6: 140, 11: 60}, "a puff of smoke as something vanishes, then three little puffs drifting apart; turn it slowly"),
}
icons.add(PICTURES, {"ghost": (3, {"night", "spooky", "story", "gone", "party"}),
                     "poof": (3, {"magic", "gone", "smoke", "story"})})
MINE = tuple(PICTURES)


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"stairway": "cloud", "ton_weight": "room", "balloon": "sparkle", "road": "arrow", "hand_mirror": "eye",
            "mask": "eyes", "thinking_head": "question", "peek": "eyes", "door": "room", "constellation": "sparkles",
            "bat_flight": "sparkle", "smartphone": "speaker", "envelope": "heart", "footsteps": "runner",
            "hourglass": "stopwatch", "spirit": "person", "smoke_plume": "spiral", "lips": "heart",
            "clock_tower": "stopwatch", "spider_web": "spiral", "mirror_ball": "sparkles", "crowd": "people",
            "sunset": "sun", "moon": "sparkle"}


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


def haze_drops(slug: str = "vanish") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROP_PHRASES if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop's sweep goes if it rolls one: (bar, beat, look, its colours).
SWEEPS = {34: (44, 2, "haze:rolling_swell", ("green", "purple")),
          74: (78, 2, "haze:scissor_planes", SIX)}

# The build through the haze, bars 66-72: (bar, beat, look, what it does, its colours). No picture.
HAZE_SECTION = (
    (66, 0, "haze:portal", "a portal of light breathing", ("white", "blue")),
    (67, 0, "haze:gateway", "a gateway opening slowly", ("blue", "white")),
    (68, 0, "haze:three_planes", "three planes of light swinging", ("white", "blue")),
    (69, 0, "haze:liquid_sky", "a liquid sky rippling overhead", ("blue", "white")),
    (70, 0, "haze:rolling_swell", "a swell of light rolling across", ("white", "blue")),
    (71, 0, "haze:double_helix", "a double helix sweeping", ("blue", "white")),
    (72, 0, "haze:harp_sweep", "a harp of beams swept fast", ("white", "blue")),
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
    """A Program list in this song's colours: the colours its steps use, in order of appearance, become `colors`;
    and with three colours or fewer, a step's colour chase (every colour flowing through it) is taken off, since
    the rainbow waits for the peak."""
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
        channels = dict(sc.channels)
        if channels.get("color") in swap:
            channels["color"] = swap[channels["color"]]
        if len(colors) <= 3 and channels.get("flow", 0) >= 128:
            channels.pop("flow")
        out.append(dataclasses.replace(sc, channels=channels))
    return out


def word(text: str, color: str, budget: int, height: float = 130, width: float = WORD_WIDTH, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word in one colour, in the hand if it reads in the points there are (else the plain font)."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    if len(text) < 3 or not motion.readable(text, font, budget):
        font = PLAIN
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def fits(text: str, budget: int) -> bool:
    """True if the word can be written readably in `budget` points (in the hand, or else the plain font)."""
    return motion.readable(text, FONT, budget) or motion.readable(text, PLAIN, budget)


def face(text: str, budget: int) -> str:
    """The font a word goes up in: the hand when it reads in `budget` points, else the plain one."""
    return FONT if len(text) >= 3 and motion.readable(text, FONT, budget) else PLAIN


# --- the signature: light that breaks up as it goes, into thin air ---------------------------------------------

def mist(colours: tuple, top: float = -235) -> list[list[int]]:
    """A mist of broken beams under a word: two rows of dashes lying on the floor and a dashed beam climbing each
    side wall. Every point is below `top` or out beyond x = 300, so nothing crosses the letters."""
    a, b = colours[0], colours[-1]
    rows = [((x0, top - 52), (x1, top - 52)) for x0, x1 in ((-300, -200), (-150, -40), (40, 150), (200, 300))]
    rows += [((x0, top - 90), (x1, top - 90)) for x0, x1 in ((-250, -110), (-50, 50), (110, 250))]
    sides = [((sx * 312, y0), (sx * 318, y1)) for sx in (-1, 1) for y0, y1 in ((top - 52, top + 70), (top + 120, top + 210))]
    return motion.segs(rows, a) + motion.segs(sides, b)


def fading_rays(count: int, colours: tuple, cy: float = 0, start: float = RAY_START) -> list[list[int]]:
    """THE MOTIF's light: `count` rays out from the ghost to the edge of the wall, each broken into dashes that get
    shorter and further apart as they go, so the light thins into thin air; the colours take turns. Three dashes
    a ray up to twelve rays, two beyond."""
    pieces = ((0.0, 0.42), (0.56, 0.78), (0.88, 0.97)) if count <= 12 else ((0.0, 0.5), (0.68, 0.92))
    out = []
    for i in range(count):
        a = math.radians(90 + 360 * (i + 0.5) / count)
        dx, dy = math.cos(a), math.sin(a)
        reach = min((330 - 0) / max(abs(dx), 1e-6), (330 - (cy if dy > 0 else -cy)) / max(abs(dy), 1e-6))
        span = reach - start
        lines = [((dx * (start + span * f0), cy + dy * (start + span * f0)), (dx * (start + span * f1), cy + dy * (start + span * f1)))
                 for f0, f1 in pieces]
        out += motion.segs(lines, colours[i % len(colours)])
    return out


def the_ghost(k: int, rays: int, colours: tuple, size: float = 118, knot: bool = False) -> list[list[int]]:
    """THE MOTIF: the ghost (step k: whole, boo, fading, gone but for its eyes) in `rays` rays of light that break
    up as they go; the A-Knot over it for a halo when it has earned it."""
    each = colours == SIX
    figure = P("ghost", k, ("white", "yellow") if each else colours[:2], size)
    out = figure + fading_rays(rays, colours)
    if knot:
        mark = brand.knot("white", size=110, budget=30)
        out += art.shift(mark, dy=RAY_START + 10 - min(p[1] for p in mark))
    return out


def fade_out(specs: list[tuple]) -> list[tuple]:
    """A beam list that flickers out like a ghost: its lit steps come further and further apart, the dark steps
    between them growing (1, 1, 2, 3)."""
    lit = [s for s in specs if s is not OFF and s[0] != "dots"][:6]
    out = []
    for s, gap in zip(lit, (0, 1, 1, 2, 3, 3)):
        out += [s] + [OFF] * gap
    return out[:motion.MAX_SCENES - 4]


def more(pattern, a=None, b=None, k: int = 1) -> list[tuple]:
    """A beam pattern and its next variant with the colours swapped, back to back: twice the steps, so a drop's list
    keeps cutting through its whole bar (Score.fill thins it again where there is no time to send it all).
    With no colours: the rainbow version of the pattern (motion.rainbow) twice over."""
    if a is None:
        return motion.rainbow(pattern, k) + motion.rainbow(pattern, k + 1)
    return pattern(a, b, k) + pattern(b, a, k + 1)


def drop_chase(specs: list[tuple], *, accent: bool = False) -> list[tuple]:
    """Sweep full-width beams across alternating sides, with a dark third step to articulate the chase."""
    sweeps = [(group, picture, {**channels, "size": min(channels.get("size", 0) // 2, 72),
                               "hmove": 240, "vmove": 235 if i % 2 else 0,
                               "rotate": 230 if i % 2 else 250})
              for i, (group, picture, channels) in enumerate(specs[:12])]
    return sweeps if accent else motion.strobe(sweeps, every=3)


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
            logo = look_id.startswith("logo:")
            how = dict(step.motion or {})
            if not any(v >= 128 for k, v in how.items() if 6 <= k <= 10):
                how[8 if logo else 6] = LOOK_TURN       # a figure that only sways turns too (the A-Knot like a coin)
            cue = self.pic(n, beat, label, tint(step.points, colors) if colors else step.points, how,
                           names=("knot",) if logo else ())
        else:
            beat = round(beat, 1)
            at = bar(n, beat)
            scenes, last = step.scenes, self.last(at)
            if colors and not look_id.startswith("prog:"):
                scenes = retint(scenes, colors)
            chained = last is not None and show.is_program(last)
            while True:      # too long a list to send in time keeps its first half at the same pace: the list
                cue = show.program(at, label, scenes)     # loops, so it still cuts as often, on the same beats
                if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + 0.05:
                    break
                if len(scenes) <= 4:
                    self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                    return None
                if len(scenes) % 2 or look_id.startswith("prog:"):
                    scenes = [dataclasses.replace(sc, seconds=min(25.5, 2 * sc.seconds)) for sc in scenes[::2]]
                else:
                    scenes = scenes[:len(scenes) // 2]
            cue = self._add(cue, scenes=scenes)
        if cue is not None:
            cue.look = look_id
        return cue

    def fill(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """motion.Score.fill, with a tenth of a second to spare on every send: beams on bar n + beat if they can be
        sent in time after the cue before. Too long a list loses two steps at a time from its end (its on/off order
        kept), not half of them, so a drop's list keeps as many cuts as the wire allows; under four, nothing."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        for k in range(len(specs), 3, -2) if len(specs) > 4 else [len(specs)]:
            scenes = G.fit(specs[:k], beats) if k > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + 0.05:
                return self._add(cue, scenes=scenes)
        return None

    def lit(self, n: float, label: str, specs, beats: float = 4, beat: float = 0, colors: tuple | None = None,
            slip: float = 1.0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not. specs:
        a beam pattern (motion's), or the id of a library look (a seq:, reel: or prog: list, or a drawn look).
        A pattern that cannot be sent in time on its beat slips half a beat at a time, by up to `slip` beats."""
        beat = round(beat, 1)                # a list starts on a tenth of a beat, where the grid's steps fall
        if isinstance(specs, str):
            return self.look(n, beat, specs, label, beats, colors=colors)
        for late in [k / 2 for k in range(int(2 * slip) + 1)]:
            whole, part = divmod(n * 4 + beat + late, 4)
            cue = self.fill(whole, label, specs, beats, round(part, 1))
            if cue is not None:
                return cue
        self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return None

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes, beat = G.riser(lit, beats, start, end), round(beat, 1)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP + 0.05:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def drop_accent(self, n: int, label: str, burst: list[tuple]) -> None:
        """A dark lead into a Program burst, then the custom ghost can draw in during the opening bar."""
        self.dark(bar(n, -DROP_DARK_BEATS), f"Blackout before drop at bar {n}")
        self.lit(n, label, burst, beats=1.5, slip=0)

    def sung(self, role: str, what: str, index: int | None, pictures, colour: str, motion_: dict, how: str,
             spot: bool = False) -> show.Cue | None:
        """A sung line, on its measured onset: its pictures (above) and word `index` of the line (below, one clean
        copy in the show's hand, one colour) over a mist of broken beams on the floor, swaying; the mist goes
        first when the room is short, then the word. With no lyrics page, a word that stays off the wall or no room
        for a readable word: the pictures alone, bigger. spot: the pictures alone, big, turning about their upright
        (a line that gives its moment to the picture). pictures: [(name, step, colours, size, x, y)]."""
        n, beat = self.onset(role)
        room = self.room(bar(n, beat) - SLACK)
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        hue = pictures[0][2]

        def drawn(scale: float, lift: float) -> list[list[int]]:
            return [q for name, k, cols, size, x, y in pictures
                    for q in P(name, k, cols, size * scale, x=x * scale, y=y * lift, each=cols == SIX)]

        under = mist(SIX[:3] if hue == SIX else (colour if colour != "white" else hue[0], hue[-1]))
        if spot:
            big = drawn(2.4, 0.1)
            return self.pic(n, beat, f"{what}: {how}, turning" + (" over a mist of light" if len(big) + len(under) <= room else ""),
                            big + (under if len(big) + len(under) <= room else []), {8: SPIN, 11: 60}, role=role, names=names)
        sway = {5: WORD_PULSE, **motion_, 11: max(motion_.get(11, 0), WORD_FANS)}     # steady() drops the pulse on a short-lived frame
        said = self.key(role, index) if index is not None else None
        if said:
            pic = drawn(1.6, 0.85)
            for floor in (under, []):
                budget = min(room - len(pic) - len(floor), 100)
                if fits(said, budget):
                    font = face(said, budget)
                    letters = word(said, colour, budget, 130, WORD_WIDTH, y=-110, font=font)
                    return self.pic(n, beat, f"{what}: the line's word ({font}) {how}" + (" over a mist of light" if floor else ""),
                                    pic + letters + floor, sway, role=role, text=said, names=names)
        big = drawn(1.8, 0.2)
        floor = under if len(big) + len(under) <= room else []
        return self.pic(n, beat, f"{what}: {how}", big + floor, sway, role=role, names=names)

    def scene(self, n: float, beat: float, what: str, pictures, motion_: dict | None = None,
              floor: tuple | None = None) -> show.Cue | None:
        """A picture between the lines (no word): lean in the drops (the picture alone, spinning), over a mist of
        light elsewhere (`floor`: its colours)."""
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        points = [q for name, k, cols, size, x, y in pictures for q in P(name, k, cols, size, x=x, y=y, each=cols == SIX)]
        if not floor:
            points = motion.hard_fit(points, LEAN)
        return self.pic(n, beat, what, points + (mist(floor) if floor else []), motion_ or {6: SPIN, 11: 60}, names=names)


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone.

def _p(name, k, cols, size=80, x=0, y=150):
    return (name, k, cols, size, x, y)


VERSE = (
    ("a0", 2, [_p("stairway", 0, ("white", "blue"))], "white", {11: 140}, "a stairway up into the clouds under a halo"),
    ("a1", 1, [_p("ton_weight", 0, ("blue", "white"))], "white", {11: 150}, "a ton weight hanging on its rope"),
    ("a2", None, [_p("eye", 0, ("yellow", "white"))], "white", {11: 150}, "an eye, wide open"),
    ("a3", 0, [_p("hand_mirror", 0, ("yellow", "white"))], "yellow", {11: 150}, "a hand mirror"),
)
CHORUS = (
    ("b2", None, [_p("poof", 0, ("green", "white"))], "white", {11: 150}, "a puff of smoke"),
    ("b3", -1, [_p("mask", 1, ("green", "white"))], "green", {11: 160}, "a theatre mask, frowning"),
    ("b5", None, [_p("thinking_head", 0, ("white", "green"))], "white", {11: 150}, "a head in profile, wondering"),
    ("b6", 0, [_p("peek", 0, ("green", "white"))], "white", {11: 150}, "eyes peeking over a ledge"),
    ("b7", None, [_p("peek", 2, ("white", "green"))], "white", {11: 160}, "the eyes ducked down out of sight"),
    ("d2", None, [_p("smoke_plume", 3, ("cyan", "white"))], "white", {11: 160}, "a smoke ring floating up"),
    ("d3", -1, [_p("lips", 0, ("white", "cyan"))], "cyan", {11: 170}, "lips, sealed"),
    ("d5", None, [_p("thinking_head", 1, ("cyan", "green"))], "white", {11: 160}, "a head with a spiral going round inside"),
    ("d6", None, [_p("peek", 1, ("green", "cyan"))], "white", {11: 170}, "eyes peeking the other way"),
)
# The night, six times, never the same picture twice.
NIGHT = (
    ("b8", -1, [_p("constellation", 0, ("purple", "white"))], "white", {11: 150}, "the stars of the night"),
    ("c1", None, [_p("bat_flight", 0, ("white", "purple"))], "white", {11: 160}, "a bat flying in the night"),
    ("d7", -1, [_p("clock_tower", 0, ("green", "white"))], "cyan", {11: 170}, "a clock tower at midnight"),
    ("d9", None, [_p("spider_web", 0, ("white", "cyan"))], "white", {11: 170}, "a spider's web in the dark"),
    ("e1", -1, [_p("moon", 0, ("purple", "white"))], "white", {11: 170}, "a crescent moon and two stars"),
    ("e3", None, [_p("sunset", 3, ("white", "green"))], "white", {11: 170}, "the sun gone down, two stars out"),
)
# The question, six times, never the same picture twice: where they hide.
WHERE = (
    ("c0", -1, [_p("door", 1, ("purple", "white"))], "purple", {11: 150}, "a door left ajar"),
    ("c2", None, [_p("eyes", 1, ("white", "purple"))], "white", {11: 160}, "a pair of eyes in the dark, looking about"),
    ("d8", None, [_p("eyes", 3, ("green", "cyan"))], "white", {11: 170}, "eyes in the dark, narrowed"),
    ("d10", -1, [_p("door", 2, ("cyan", "white"))], "green", {11: 170}, "a door wide open, light in it"),
    ("e0", 0, [_p("stranger", 0, ("white", "purple"))], "purple", {11: 170}, "a figure with a question mark for a head"),
    ("e2", None, [_p("stranger", 2, ("purple", "green"))], "white", {11: 170}, "three figures with question marks for heads"),
)
SPOTS = {"a2", "b2", "b5", "b7", "c1", "c2", "d2", "d5", "d6", "d8", "d9", "e2", "e3"}   # lines that give their moment to the picture
LINES = {row[0]: row for row in VERSE + CHORUS + NIGHT + WHERE}
ROAD = ("a2", -1, [_p("road", 0, ("yellow", "white"), 80, 0, 40), _p("sun", 1, ("yellow", "white"), 34, 0, 250)], "yellow", {11: 150},
        "the road to the horizon under the sun")      # the third line's end, on its last word


def sing(s: Score, role: str, section: str) -> show.Cue | None:
    """A sung line from LINES: its picture and its word."""
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, spot=role in SPOTS)


def vanish_word(s: Score, k: int, role: str, colours: tuple) -> show.Cue | None:
    """The title word, sung in the chorus: four times, never the same way twice."""
    n, beat = s.onset(role)
    room = s.room(bar(n, beat) - SLACK)
    a, b = colours
    if k == 0:
        pic, how, names = P("ghost", 2, (b, a), 70, y=165), "under the ghost fading to dashes", ("ghost",)
    elif k == 1:
        pic = motion.segs([((150 + 34 * i, 40 + 30 * i), (162 + 34 * i, 52 + 30 * i)) for i in range(5)], b)
        how, names = "dissolving: a trail of wisps drifting up off its end", ("wisps",)
    elif k == 2:
        pic, how, names = P("poof", 1, (b, a), 75, y=170), "under a puff of smoke drifting apart", ("poof",)
    else:
        pic, how, names = P("ghost", 3, (a, b), 80, y=175), "under the ghost's eyes, all that is left of it", ("ghost",)
    floor = mist((a, b))
    budget = min(110, room - len(pic) - len(floor))
    if not fits(TITLE_WORD, budget):
        floor, budget = [], min(110, room - len(pic))
    font = face(TITLE_WORD, budget)
    letters = word(TITLE_WORD, a, budget, 135, 250, x=-40 if k == 1 else 0, y=-95, font=font)
    return s.pic(n, beat, f"The title word, {how} ({font})", pic + letters + floor, {11: WORD_FANS, 5: WORD_PULSE},
                 role=role, text=TITLE_WORD, names=names)


# --- the song ---------------------------------------------------------------------------------------------------

def title_card(colour: str, floor: tuple, budget: int = 100, y: float = 30) -> list[list[int]]:
    """The title in the hand over a mist of light."""
    return word(TITLE_WORD, colour, budget, 170, 300, y=y) + mist(floor)


def _verse(s: Score) -> None:
    """Bars 0-15: blue and white, then gold for the road: THE MOTIF faint; the four lines, a picture each and a
    second picture on its last words; the title; beams turning between."""
    m = motion
    s.pic(0, 0.75, "The verse: THE MOTIF, faint: the ghost fading in, four blue rays breaking up",
          the_ghost(2, 4, ("blue", "white"), 112), {8: TURN, 11: 120}, role="a0", names=("ghost",))
    _line(s, "a0", 1, 0.5, "The verse, line 1")
    s.pic(2, 0, f"The title, '{TITLE_WORD}', white ({FONT})", title_card("white", ("blue", "white")), {11: WORD_FANS},
          text=TITLE_WORD)
    s.look(3, 0, "logo:knot_pair", "The verse: two A-Knots passing like a band, blue and white", colors=("blue", "white"))
    _line(s, "a1", 4, 0.75, "The verse, line 2")
    s.pic(5, 1.5, "The verse, line 2: a balloon tied down on its string, turning", P("balloon", 0, ("blue", "white"), 200),
          {8: SPIN, 11: 60}, role="a1", names=("balloon",))
    s.look(6, 2, "geo:torus_3_7", "The verse: a torus knot tumbling in the dark, blue and white", colors=("blue", "white"))
    _line(s, "a2", 7, 2.75, "The verse, line 3")
    s.lit(8, "The verse: rails of light running, gold and blue", busy(m.rails(GOLD, BLUE, 0), "twist")[:8], 4, beat=1)
    _line(s, "a2", 9, 0.5, "The verse, line 3", ROAD)
    s.look(10, 1, "geo:horizon_grid_run", "The verse: the highway's grid running at you, gold and blue", colors=("yellow", "blue"))
    s.lit(10, "The verse: a fan scanning the road, gold and white", busy(m.fan_scan(GOLD, WHITE, 0))[:8], 3, beat=3.5)
    _line(s, "a3", 11, 2.75, "The verse, line 4")
    s.lit(12, "The verse: gates rushing past, gold and blue", busy(m.gate_rush(GOLD, BLUE, 0), "twist")[:8], 4, beat=1.5)
    s.pic(13, 1, "The verse, line 4: a speaker throbbing, three rings", P("speaker", 3, ("yellow", "white"), 230), {5: 160, 11: 60},
          role="a3", names=("speaker",))
    s.lit(13, "The verse: a ladder of beams, blue and gold", busy(m.ladder(BLUE, GOLD, 0), "twist")[:8], 4, beat=3.5)
    s.pic(14, 2, "The verse: the A-Knot drawing itself in, over a mist of light", brand.knot_partial(0.7, "white") + mist(("blue", "yellow")),
          {11: 200}, names=("knot",))
    s.lit(15, "The verse: a tunnel of rings, blue and white", busy(m.tunnel(BLUE, WHITE, 0), "twist")[:8], 4, beat=0.5)


def _line(s: Score, role: str, n: float, beat: float, section: str, row: tuple | None = None) -> show.Cue | None:
    """A sung line's picture and word (LINES, or `row` in its form), landing on (n, beat) rather than the phrase's
    onset: a second picture later in the line, on the word it shows."""
    _, index, pics, colour, motion_, how = row or LINES[role]
    slot = s.slots[role]
    keep = slot.bar
    slot.bar = n + beat / 4
    try:
        return s.sung(role, section, index, pics, colour, motion_, how, spot=role in SPOTS)
    finally:
        slot.bar = keep


def _chorus(s: Score) -> None:
    """Bars 16-26: green and white: THE MOTIF whole on the first line; the title word; a puff of smoke; the moon;
    a mask; a head wondering; eyes peeking, a door ajar, the eyes ducked down."""
    m = motion
    s.pic(16, 0, "The chorus: THE MOTIF: the ghost whole, eight green rays breaking up as they go",
          the_ghost(0, 8, ("green", "white")), {8: TURN, 11: 140}, role="b0", names=("ghost",))
    vanish_word(s, 0, "b1", ("white", "green"))
    sing(s, "b2", "The chorus")
    s.pic(18, 2.75, "The chorus, line 3: a crescent moon at its end, turning", P("moon", 1, ("green", "white"), 220), {8: SPIN, 11: 60},
          role="b2", names=("moon",))
    sing(s, "b3", "The chorus")
    s.lit(20, "The chorus: curtains of beams, green and white", busy(m.curtain(GREEN, WHITE, 0), "flip")[:8], 3, beat=1.0)
    vanish_word(s, 1, "b4", ("green", "white"))
    s.lit(21, "The chorus: a serpent of light slithering, green", "seq:serpent", 4, beat=2.5, colors=("green", "white"))
    s.look(22, 2, "geo:infinity_flip", "The chorus: an infinity flipping, green and white", colors=("green", "white"))
    s.lit(23, "The chorus: beams in pairs, green and white", busy(m.twin(GREEN, WHITE, 1), "twist")[:8], 3, beat=0.5)
    sing(s, "b5", "The chorus")
    s.pic(24, 2.25, "The chorus, line 6: a question mark, turning like a coin", P("question", 0, ("white", "green"), 230), {8: COIN, 11: 60},
          role="b5", names=("question",))
    sing(s, "b6", "The chorus")
    s.pic(25, 2.25, "The chorus: a door left ajar, turning", P("door", 1, ("green", "white"), 230), {8: SPIN, 11: 60},
          role="b6", names=("door",))
    sing(s, "b7", "The chorus")


def _build(s: Score) -> None:
    """Bars 27-33: violet and white: the night and the question in turn, beams and a star between; a riser into
    the dark (bar 32 has no bass)."""
    m = motion
    sing(s, "b8", "The build")
    s.lit(27, "The build: a fan thrown over, violet and white", busy(m.fan_scan(VIOLET, WHITE, 0))[:8], 3, beat=2.5)
    s.look(28, 1.5, "geo:star_8_3", "The build: a star of eight and three, violet", colors=("purple", "white"))
    sing(s, "c0", "The build")
    s.lit(29, "The build: a wavy ring breathing, violet and white", "reel:wavy_ring", 4, beat=2.5, colors=("purple", "white"))
    sing(s, "c1", "The build")
    s.lit(30, "The build: gates rushing in, violet and white", m.strobe(busy(m.gate_rush(VIOLET, WHITE, 0), "twist")[:8]), 3, beat=2.5)
    sing(s, "c2", "The build")
    s.rise(32, "Riser: the star strobing faster and faster, violet and white",
           lambda i: spec(motion.STAR8, color=(VIOLET, WHITE)[i % 2], rotate=200, zoom=225), 3.5, 0.3, 0.1, beat=2)


def _drop1(s: Score) -> None:
    """Bars 34-49: green and violet: THE MOTIF lands, saying boo; the ghosting: a phone ringing, the A-Knot seen
    twice, a letter written and never answered, the projector's own bats, footsteps walking away, an hourglass
    running out, the phone struck through, a spirit rising; a new look every half bar to a bar."""
    m = motion
    s.drop_accent(34, "Drop 1 downbeat: green starburst, violet sheets",
                  drop_chase([spec(m.STAR12, color=GREEN), spec(m.CROSS, color=VIOLET), spec(m.WEDGES, color=GREEN)], accent=True))
    s.pic(35, 0, "DROP 1: THE MOTIF: the ghost saying boo, twelve green and violet rays breaking up",
          the_ghost(1, 12, ("green", "purple")), {6: SPIN, 11: 160}, names=("ghost",))     # whirling: the drop
    s.lit(35, "Drop 1: a warp, stars rushing at you, green and violet", "seq:warp", 2.5, beat=2.5, colors=("green", "purple"))
    s.scene(36, 2, "Drop 1: a phone ringing, spinning", [("smartphone", 1, ("green", "purple"), 210, 0, 0)])
    s.lit(37, "Drop 1: rings rushing out, green and violet", drop_chase(more(m.tunnel, GREEN, VIOLET)), 2, beat=0.5)
    s.look(38, 0, "logo:knot_echo", "Drop 1: the A-Knot seen twice, an echo", colors=("green", "purple"))
    s.lit(38, "Drop 1: scissors of light, violet and green", drop_chase(more(m.scissor, VIOLET, GREEN)), 2, beat=2.5)
    s.scene(39, 2, "Drop 1: a letter written, never answered, spinning", [("envelope", 3, ("purple", "green"), 220, 0, 0)])
    s.look(40, 0.5, "prog:animation_a:38", "Drop 1: BATS (the projector's own), the night", 8)
    s.lit(42, "Drop 1: gates rushing, green and violet", drop_chase(more(m.gate_rush, GREEN, VIOLET)), 2, beat=0.5)
    s.scene(43, 0, "Drop 1: footsteps walking away", [("footsteps", 0, ("green", "purple"), 230, 0, 0)], {9: COIN, 11: 120})
    s.lit(43, "Drop 1: crosses clicking, violet and green", drop_chase(more(m.cross_click, VIOLET, GREEN)), 2, beat=2.5)
    if 34 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[34]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(44, "Drop 1: an iris closing faster and faster, green and violet", "seq:iris", 2.5, beat=1.5, colors=("green", "purple"))
    s.scene(45, 1, "Drop 1: an hourglass running out, turning", [("hourglass", 2, ("purple", "green"), 220, 0, 0)], {8: COIN, 11: 60})
    s.lit(45, "Drop 1: rails racing, green and violet", drop_chase(more(m.rails, GREEN, VIOLET)), 2, beat=3.5)
    s.scene(46, 3, "Drop 1: the phone struck through: no answer", [("smartphone", 2, ("green", "purple"), 210, 0, 0)])
    s.lit(47, "Drop 1: pinwheels, violet and green", drop_chase(more(m.pinwheel, VIOLET, GREEN)), 2, beat=1.5)
    s.look(48, 0.5, "geo:nested_squares", "Drop 1: squares nested down a corridor, green and violet", colors=("green", "purple"))
    s.lit(48, "Drop 1: the star flickering out, green and violet", fade_out(busy(m.star_strobe(GREEN, VIOLET, 1), "twist")), 4, beat=3)
    s.lit(49, "Drop 1: a fan thrown over, violet and green", drop_chase(m.fan_scan(VIOLET, GREEN, 1)), 2, beat=1)


def _chorus2(s: Score) -> None:
    """Bars 50-65: cyan, green and white: THE MOTIF again on the chorus; the title word; smoke into thin air;
    sealed lips; the A-Knot in a halo; the night and the question in new pictures."""
    m = motion
    s.pic(50, 0, "The chorus over the drop: THE MOTIF: the ghost whole again, sixteen cyan and green rays",
          the_ghost(0, 16, ("cyan", "green")), {8: COIN, 11: 160}, role="d0", names=("ghost",))
    vanish_word(s, 2, "d1", ("cyan", "white"))
    sing(s, "d2", "The chorus over the drop")
    s.lit(52, "The chorus over the drop: rails of light, cyan and green", drop_chase(m.rails(CYAN, GREEN, 0)), 2, beat=2.5)
    sing(s, "d3", "The chorus over the drop")
    s.lit(54, "The chorus over the drop: a pulse grid of dots multiplying, cyan", "seq:pulse_grid", 2, beat=1.0, colors=("cyan", "white"))
    vanish_word(s, 3, "d4", ("green", "cyan"))
    s.lit(55, "The chorus over the drop: orbits, cyan and green", drop_chase(more(m.orbit, CYAN, GREEN)), 2, beat=2.5)
    s.look(56, 1.5, "logo:knot_halo", "The chorus over the drop: the A-Knot in a halo", colors=("cyan", "white"))
    s.lit(57, "The chorus over the drop: a square turning on the beat, green and cyan", "seq:square_dance", 2, beat=0.0, colors=("green", "cyan"))
    sing(s, "d5", "The chorus over the drop")
    s.pic(58, 2.5, "The chorus over the drop, line 6: a question mark" + (f" and the line's word ({PLAIN})" if s.key("d5", -1) else ""),
          (P("question", 1, ("cyan", "white"), 85, y=165) + word(s.key("d5", -1), "white", 70, 120, WORD_WIDTH, y=-100, font=PLAIN))
          if s.key("d5", -1) else P("question", 1, ("cyan", "white"), 230), {11: WORD_FANS},
          role="d5", names=("question",), text=s.key("d5", -1))
    sing(s, "d6", "The chorus over the drop")
    s.lit(59, "The chorus over the drop: a curtain chasing, cyan and green", "reel:curtain_chase", 2.5, beat=3.5, colors=("cyan", "green"))
    sing(s, "d7", "The chorus over the drop")
    s.lit(61, "The chorus over the drop: scissors, green and cyan", drop_chase(m.scissor(GREEN, CYAN, 0)), 2, beat=2.5)
    sing(s, "d8", "The chorus over the drop")
    sing(s, "d9", "The chorus over the drop")
    sing(s, "d10", "The chorus over the drop")
    s.lit(64, "The chorus over the drop: a star pumping, cyan and white", "reel:star_pump", 2.5, beat=3.5, colors=("cyan", "white"))
    s.lit(65, "The chorus over the drop: the beams flickering out into the haze, cyan and green",
          fade_out(busy(m.bloom(CYAN, GREEN, 0), "twist")), 4, beat=2.0)


def _haze(s: Score) -> None:
    """Bars 66-73: white and blue, no bass and no words: eight bars of beams in the air and no picture; a riser
    into the dark."""
    for n, beat, look_id, what, hue in HAZE_SECTION:
        s.look(n, beat, look_id, f"The haze: {what}", 4, colors=hue)
    s.rise(72, "Riser: four beams strobing faster and faster, white and blue",
           lambda i: spec(motion.STAR4, color=(WHITE, BLUE)[i % 2], rotate=200, zoom=200), 2.5, 0.3, 0.1, beat=3)


def _peak(s: Score) -> None:
    """Bars 74-89: THE RAINBOW: THE MOTIF under the A-Knot; the A-Knot in every colour; a mirror ball, a crowd, the
    ghost dancing; a haze sweep between the pictures; the projector's own hexagon tunnel and swirl."""
    m = motion
    s.drop_accent(74, "Peak downbeat: a starburst breaking into every colour",
                  drop_chase([spec(m.STAR12, flow=200), spec(m.WEDGES, flow=220), spec(m.STAR7, flow=240)], accent=True))
    s.pic(75, 0, "THE PEAK: THE MOTIF: the ghost under the A-Knot for a halo, twenty rays of every colour",
          the_ghost(0, 20, SIX, 112, knot=True), {6: SPIN, 11: 170}, names=("ghost", "knot"))
    s.lit(75, "Rainbow: stars taking turns on the eighths", "reel:rainbow_star_chase", 2.5, beat=2.5)
    s.look(76, 3, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.lit(77, "Rainbow: rings rushing out in every colour", drop_chase(more(m.tunnel)), 2, beat=1.5)
    if 74 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[74]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    s.lit(79, "Rainbow: gates rushing in every colour", drop_chase(more(m.gate_rush)), 2, beat=0)
    s.scene(79, 2.5, "Rainbow: a mirror ball, every facet a colour, spinning", [("mirror_ball", 0, SIX, 250, 0, 0)], {6: SPIN, 11: 120})
    s.look(80, 3, "prog:animation_a:46", "The peak: A HEXAGON TUNNEL (the projector's own): flying through the night", 8)
    s.lit(82, "Rainbow: a fan thrown over in every colour", "reel:rainbow_fan", 2.5, beat=3)
    s.scene(83, 2, "Rainbow: the ghost saying boo, every stroke a colour", [("ghost", 1, SIX, 250, 0, 0)], {6: SPIN, 11: 160})
    s.lit(84, "Rainbow: starbursts and rings", "reel:supernova", 2.5, beat=0.5)
    s.scene(85, 0, "Rainbow: a crowd with its hands up", [("crowd", 1, SIX, 250, 0, 0)], {8: COIN, 11: 200})
    s.lit(85, "Rainbow: petals opening in every colour", drop_chase(more(m.bloom)), 2, beat=2.5)
    s.look(86, 2, "prog:animation_b:13", "The peak: A SWIRL (the projector's own): into thin air", 8)
    s.lit(88, "Rainbow: scissors of every colour", drop_chase(more(m.scissor)), 2, beat=2)
    s.scene(89, 0.5, "Rainbow: sparkles, every one a colour", [("sparkles", 1, SIX, 220, 0, 0)], {6: SPIN, 11: 60})
    s.lit(89, "Rainbow: rails of every colour", drop_chase(more(m.rails)), 2, beat=3)


def _end(s: Score) -> None:
    """Bars 90-99: white, violet and green: the question and the night four times; the phone struck through,
    footprints leaving; THE END OF THE STORY: the ghost vanishes into thin air; the A-Knot undrawing itself."""
    m = motion
    sing(s, "e0", "The end")
    s.lit(91, "The end: a ring between posts, white and violet", "reel:ring_and_posts", 4, beat=1, colors=("white", "purple"))
    sing(s, "e1", "The end")
    s.lit(93, "The end: crosses clicking, violet and white", m.strobe(busy(more(m.cross_click, VIOLET, WHITE), "twist")[:16]), 4, beat=0.5)
    sing(s, "e2", "The end")
    s.lit(95, "The end: orbits, green and white", m.strobe(busy(more(m.orbit, GREEN, WHITE), "twist")[:16]), 4, beat=0.5)
    sing(s, "e3", "The end")
    s.look(93, 3, "geo:spiral", "The end: a spiral turning into the dark, white and violet", colors=("white", "purple"))
    s.lit(97, "The end: the star flickering out, white and violet", fade_out(busy(m.star_strobe(WHITE, VIOLET, 1), "twist")), 4, beat=0.5)
    s.pic(98, 0, "THE END OF THE STORY: the ghost vanishes into thin air: only its eyes are left, in twenty-four rays",
          the_ghost(3, 24, ("white", "purple"), 118), {8: TURN, 11: 160}, names=("ghost",))
    s.pic(99, 0.5, "The end: the A-Knot undrawing itself, over a mist of light", brand.knot_partial(0.45, "white") + mist(("purple", "white")),
          {11: 200}, names=("knot",))


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(4, colors, 0.4, bottom=True)


def _credits(s: Score) -> None:
    """Bars 100-105: the artists, each two bars over beams; the title in the hand over the mist; dark just before
    the song stops."""
    for i, (name, colour, fans) in enumerate(zip(CREDITS, ("white", "green"), (("purple", "white"), ("green", "purple")))):
        s.pic(100 + 2 * i, 0.25, f"Credit: '{name}', over fans of beams ({PLAIN})",
              word(name, colour, CREDIT_BUDGET, 170, 330, y=110, font=PLAIN) + credit_fans(fans), CREDIT_MOTION,
              text=name, least=0.5)
    s.pic(104, 0.25, f"The title: '{TITLE_WORD}' in the hand, white over a mist of light ({FONT})",
          title_card("white", ("purple", "green"), 110, 40), CREDIT_MOTION, text=TITLE_WORD, names=("title",), least=0.5)
    s.dark(bar(END), "end")


SCORE = (_verse, _chorus, _build, _drop1, _chorus2, _haze, _peak, _end, _credits)


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll turns like a coin (sideways and over
       the top in turn), faster in the drops, and sways (a warp of at least WARP_FLOOR). Words never turn (they
       must stay readable): they sway, harder in the drops."""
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
            if not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = COIN if lively else TURN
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
        print(sheet(arg or "previews/vanish-icons.png"))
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
