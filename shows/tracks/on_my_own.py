"""On My Own by MPH and EVA: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/on-my-own.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/on-my-own-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 140.0 BPM (139.998), the first downbeat at 0.022 s, so bar n starts at 0.022 + 1.7143 n seconds. The
analyser read 140 too; librosa's own tracker said 70 (half). Evidence for 140: the onset autocorrelation peaks at
0.43, 0.86 and 1.72 s (a beat, two and a bar at 140); in the drops the kick sits on every quarter (four on the
floor: the bass is strong on sixteenths 0, 4, 8 and 12 of every bar, weak between); the kick-fitted grid
(tools.beatgrid --bpm 140) gives 139.998 BPM and a first beat at 0.021 s, and that beat is the downbeat: both drops'
bass comes back exactly on its bar lines (58.30 s = bar 34, 106.31 s = bar 62, after bars 30-32 and 58-60 with no
bass at all), and the bass stops on the bar line at 161.17 s (bar 94). The song ends at 189.9 s; bar 110 is 188.6 s.

THE SONG, as whole bars (a UK garage cut: a sung verse over pads, a chopped chant, two drops on the hook):

    bars   0-1   pads
    bars   2-9   the verse, one line a bar (each line starts on the second eighth of its bar)
    bars  10-17  the hats come in; the verse again
    bars  18-25  the build: the verse a third time, the drums up
    bars  26-33  the chopped chant (one bar a line), no bass from bar 30, a riser in bar 33
    bars  34-57  DROP 1: the full beat; the hook (34-41, 50-57) and the verse chopped up (42-49)
    bars  58-61  the break: no bass, the chant again (four bars), a riser in bar 61
    bars  62-77  DROP 2: the hook
    bars  78-93  THE PEAK: the drop's second half, the chopped verse back over it, then the hook to the end
    bars  94-100 the beat gone: a vocal stab on every other bar (on the last beat of bars 95, 97 and 99)
    bars 101-109 a voice note over the pads: someone asking what this tune is (the words stay off the wall)

WHERE THE WORDS GO. Measured on the harmonic part of the mix band-passed to the voice (librosa hpss, 250-3500 Hz):
in bars 2-9 every bar has the same syncopated run of onsets (beats 0.55, 1.5, 2.05, 3.0: six or seven syllables, a
line a bar) whose first strong onset is on beat 0.5 (the analyser's vocal finder agrees: 0.46-0.48 in every bar);
from bar 10 the onsets move earlier (0.1-0.3: beat 0.25 is used). The chroma of each bar repeats in fours (bars 2,
6, 10, 14, 18, 22 alike; 3-5, 7-9, ... alike): the verse sung three times over bars 2-25. Bars 26-32 match bars
58-60 (the chant, both times). In the drops the voice is buried; the analyser's onsets sit on beat 2.25-2.4 of the
hook's bars (34, 39, 44, 46, 62, 63, 65, 67, 70), so the hook's lines land there, a line every two bars; bars 42-49
match bars 79-87 and start on beat 0.25 (the verse, chopped). The outro's stabs come in on the last beat of bars
95, 97 and 99. Lines are good to about a quarter of a beat in the intro and about a beat in the drops. The page's
lines are taken by their place on it (`PHRASES`); `.venv/bin/python -m shows.tracks.on_my_own --slots --no-words`
prints where each lands without its words.

THE STORY the pictures tell: someone learning to stand on their own. They trust their own judgement, walk out of
the door, march to their own drum, grow up and take their own keys, and end the night dancing alone in their own
spotlight, crowned, in every colour. Then a voice note: somebody in the crowd asking what the tune is (a phone, a
question, a record): one person's song, travelling.
  * Intro (bars 0-9), PURPLE: THE MOTIF, small: one figure in a narrow cone of two beams; a cone of light breathing.
    The verse, a picture a line: an ear hearing (listening); two fingers (said twice); a megaphone shouting (being
    told); a box opening into a doorway (walking out); a drummer marching (to their own drum); a flower grown
    (grown up); a hand held up (go away); the figure alone in its cone (the title).
  * Verse again (10-17), BLUE: headphones (advice); a telephone off the hook (being told, the first time);
    drumsticks striking (marching); a door shut (go away); between them a metronome, lissajous figures,
    nested triangles; the projector's own COMET crossing the sky alone.
  * The build (18-25), CYAN, by addition: one beam, two, the A-Knot drawing itself in, a fan building, the A-Knot
    in a viewfinder, a lattice; the odd lines get their own pictures: two arrows chasing (said twice), a figure at a
    fork in the road (their own way), wings (grown up), THE MOTIF a second time (the figure waving, five beams).
  * THE HAZE (26-33), WHITE: the chant gets eight bars of beams in the air and no picture: one beam sweeping the
    room, a sheet of light, a fan swinging, a harp, searchlights, beams sweeping, a lighthouse, a riser.
  * Drop 1 (34-57), RED: THE MOTIF lands, arms up, in a cone of seven beams. The hook's word (the title's last word)
    under one spotlight, then under a key (my own keys), then crowned, then grown in a ring of rays; a lion roaring,
    a doorway into the sun, a rocket, the summit flag; the verse chopped: an ear, a megaphone, the marcher, a hand;
    the projector's own EAGLE flying alone; the A-Knot in a hexagon.
  * The break (58-61), GREEN: the word under a metronome, then a drummer, a riser.
  * Drop 2 (62-77), GOLD: THE MOTIF dancing in a cone of eleven beams, the A-Knot at the cone's lamp; headphones, a
    surfer alone on a wave, the marcher, the word under crossed drumsticks, sunglasses, the moon alone, a mirror
    ball; the A-Knot in a gradient.
  * THE PEAK (78-93), THE RAINBOW from bar 78: THE MOTIF crowned, in fifteen beams of every colour; the word in white
    over a rainbow under a crown; the projector's own DANCER WITH SPARKS; a crown; a haze sweep (this drop's roll);
    the A-Knot in every colour; a record turning; the figure's jump.
  * The end (94-109): the colour drains back to blue: the A-Knot in a ring of the wall; two fingers again (said twice),
    two arrows chasing; THE END OF THE STORY on the last stab: the figure from the intro, crowned and dancing, in a
    cone of every colour (the intro's figure stood small in two purple beams); the voice note (a phone ringing and
    a question; a record turning); the credits.
  * THE MOTIF: THE SPOTLIGHT, one figure in a cone of light from above (our own cone, drawn in `the_spot`): two
    purple beams round a figure standing (bar 0); five cyan, waving (bar 24); seven red, arms up (bar 34); eleven
    gold, dancing, the A-Knot at the lamp (bar 62); fifteen of every colour, crowned (bar 78); every colour again,
    crowned and dancing, at the end (bar 99).
  * The hook's word comes back seven times (`OWN_LOOKS`) and never looks the same: under one beam; under a key; under
    a crown; grown in rays; gold under the dancer; under crossed drumsticks; white over a rainbow under a crown.

WHAT SETS IT APART: ONE COLOUR AT A TIME. Each section is a single colour and white (purple, blue, cyan, white, red,
green, gold): on its own, like the singer; every colour together only at the peak. Words in Roman Duplex (the
double-stroke roman; the plain face where it cannot be read). The signature family is SPOTLIGHTS: cones and fans
of beams from one point (the motif's cone, cone_breath, fan_build, fan_swing, searchlights, a lighthouse, a harp,
the stage fans round every picture). Line looks chosen away from the last songs' roses and spirograph 7:2:
lissajous figures, nested triangles and hexagons, a pentagram, star 8:3, spirograph 8:3, a cube, a horizon grid, an
infinity flipping. Shared looks: six A-Knot forms (drawing itself in, a viewfinder, a hexagon, at the motif's lamp,
a gradient, every colour, a ring of the wall); the projector's comet, eagle and dancer with sparks. A drop gets a
haze sweep between its pictures one time in three by a seeded roll (`haze_drops`): this song's dice gave it to the
peak (bar 78) only.

COLOUR, a plan per section: purple (intro), blue (verse again), cyan (build), white (haze), red (drop 1), green
(break), gold (drop 2); THE WHOLE RAINBOW only from bar 78 (PEAK); blue (the stabs), every colour (the end of the
story), green (the voice note, a phone's glow), white and gold for the credits.

CREDITS: MPH, two bars; EVA, two bars; then the title, two bars; dark as the song stops.
"""

from __future__ import annotations

import dataclasses
import hashlib
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "On My Own"
ARTIST = "MPH, EVA"
CREDITS = ("MPH", "EVA")
AUDIO = "music/on-my-own.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "on-my-own-lyrics.txt"
DURATION = 189.86

BPM = 139.998
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.022                     # the first downbeat: the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: purple, the verse"), (10, "the verse again: blue"), (18, "the build: cyan"),
    (26, "the haze: white"), (34, "DROP 1: red"), (58, "the break: green"), (62, "DROP 2: gold"),
    (78, "THE PEAK: RAINBOW"), (94, "the stabs"), (101, "the voice note"), (104, "credits")]
DROPS = (34, 62, 78)                         # the hits a drop lands on out of the dark
PEAK = 78                                    # the rainbow waits for this bar
END = 110                                    # the song has all but stopped here
HAZE_BARS = (26, 34)                         # the chant, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 0.65
DROP_DARK = 0.32                             # the dark at the head of a drop's first frame
TITLE_WORD = TITLE.upper()
TITLE_LINES = (TITLE_WORD,)                  # the title, in lights at the start and the end
FONT = "Roman Duplex"                        # the words: a double-stroke roman, one colour
PLAIN = "Futural"                            # for a word too dear for the roman, and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((34, 58), (62, 94))                # bars where every still picture turns like a coin
COIN = 165                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops (at the least)
WORD_PULSE = 110                             # a line's frame breathes in size while it lives a bar and a half or more
WORD_FANS = 230                              # how hard a line's frame sways: its word and the fans of beams round it
SPIN = 160                                   # how fast a line's picture (and its spotlights) turns round
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.4           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 120                          # points for a credit's lettering
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here):
# a swear (the voice note has one), a drug, a coarse word. The show only picks hook and verse words, but the guard
# holds whatever page is pasted.
BLOCKED: set[str] = {"99754106", "e5d14b9f", "e42b93cc", "091e87c7"}

# Where the voice is: (bar, beat, beats sung, the page's line). The page has no headers: lines 0-7 the verse, 8-14
# the chant, 15-22 the hook, 23 a cut-off, 24-31 the verse again, 32-35 the chant, 36-51 the hook four times, 52 a
# cut-off, 53-55 the stabs, 56-60 the voice note (never shown). See the docstring for how each was placed.
PHRASES = {
    "v": [(n, 0.5, 4, i) for i, n in enumerate(range(2, 10))],                     # the verse, bars 2-9
    "u": [(10, 0.25, 4, 0), (12, 0.25, 4, 2), (14, 0.25, 4, 4), (16, 0.25, 4, 6)],  # again: its even lines
    "t": [(18, 0.25, 4, 1), (20, 0.25, 4, 3), (22, 0.25, 4, 5), (24, 0.25, 4, 7)],  # the build: its odd lines
    "o": [(n, 0.25, 4, 8 + i) for i, n in enumerate(range(26, 33))],              # the chant: beams in the haze
    "h": [(34, 2.25, 6, 15), (36, 2.25, 6, 16), (38, 2.25, 6, 17), (40, 2.25, 6, 18)],   # drop 1: the hook
    "c": [(42, 0.25, 4, 24), (44, 0.25, 4, 26), (46, 0.25, 4, 28), (48, 0.25, 4, 30)],   # the verse, chopped
    "j": [(50, 2.25, 6, 19), (52, 2.25, 6, 20), (54, 2.25, 6, 21), (56, 2.25, 6, 22)],   # the hook again
    "b": [(58, 0.25, 4, 32), (60, 0.25, 4, 34)],                                     # the break: the chant
    "k": [(n, 2.25, 6, 36 + i) for i, n in enumerate(range(62, 78, 2))],             # drop 2: the hook
    "q": [(80, 2.25, 6, 44), (84, 2.25, 6, 48), (88, 2.25, 6, 49), (92, 2.25, 6, 51)],   # the peak
    "e": [(95, 3.75, 3, 53), (97, 3.5, 3, 54), (99, 3.75, 3, 55)],                   # the stabs
}
# Lines scored by something other than a frame of their own: the chant's seven bars are beams in the haze.
COVERED = {f"o{i}": "the haze section's beams" for i in range(7)}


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
    """The pasted lyrics page at music/on-my-own-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: v0-v7 the verse, u0-u3
    and t0-t3 its second and third time, o0-o6 the chant, h0-h3 and j0-j3 drop 1's hook, c0-c3 the verse chopped,
    b0-b1 the break, k0-k7 drop 2's hook, q0-q3 the peak's, e0-e2 the stabs. The page's lines are taken by their
    place on it (it has no headers). lyrics: the pasted text ("" = none); None reads lyrics_source()."""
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

_arc, _all = icons._arc, icons._all


def marcher(k: int = 0) -> list:
    """A figure marching to the right with a drum at the hip: 0 the front knee up, both sticks raised; 1 the other
    knee up, the sticks coming down on the drum, two marks where they strike."""
    k %= 2
    head = (1, _arc(-6, 78, 16, 16, 90, 450, 6))
    body = (0, [[-6, 60], [-2, -12]])
    drum = [(1, _arc(34, 12, 26, 8, 0, 360, 8)), (1, [[8, 12], [8, -14], [60, -14], [60, 12]])]
    if k == 0:
        legs = (0, [[-22, -98], [-2, -12], [30, -34], [26, -74], [40, -76]])
        arms = (0, [[-30, 96], [-20, 30], [-6, 48], [16, 30], [26, 96]])
        return [head, body, legs, arms] + drum
    legs = (0, [[16, -98], [-2, -12], [-30, -36], [-36, -74], [-22, -78]])
    arms = (0, [[30, 20], [-2, 24], [-6, 48], [18, 30], [54, 22]])
    marks = [(1, [[24, 32], [18, 46]]), (1, [[58, 34], [68, 46]])]
    return [head, body, legs, arms] + drum + marks


def key(k: int = 0) -> list:
    """A door key: 0 level, its bow on the left and its teeth on the right; 1 tipped up and turning, two glints."""
    k %= 2
    out = [(0, _arc(-60, 0, 30, 30, 0, 360, 10)), (1, _arc(-60, 0, 10, 10, 0, 360, 5)),
           (0, [[-30, 0], [92, 0], [92, -26], [78, -26], [78, -12], [64, -12], [64, -26], [50, -26], [50, 0]])]
    if k == 0:
        return out
    return _all(out, turn=28, scale=0.9, dx=4, dy=-8) + [(1, [[64, 70], [84, 92]]), (1, [[84, 56], [100, 60]])]


def crown(k: int = 0) -> list:
    """A crown: 0 its band and five points, a jewel on each of three; 1 tipped, its jewels glinting in rays."""
    k %= 2
    out = [(0, [[-72, -46], [-84, 40], [-42, 4], [0, 62], [42, 4], [84, 40], [72, -46], [-72, -46]]),
           (0, [[-72, -24], [72, -24]])]
    out += [(1, _arc(x, y, 8, 8, 0, 360, 5)) for x, y in ((-84, 50), (0, 72), (84, 50))]
    if k == 0:
        return out
    rays = [(1, [[0, 86], [0, 100]]), (1, [[-58, 80], [-68, 94]]), (1, [[58, 80], [68, 94]])]
    return _all(out, turn=-8, dy=-12) + rays


PICTURES = {
    "marcher": icons.Icon(marcher, 2, {11: 140}, "a figure marching with a drum at the hip: knee up and sticks raised, then the other knee and the sticks striking; a warp"),
    "key": icons.Icon(key, 2, {8: 150}, "a door key, then tipped and turning with two glints; turn it like a coin"),
    "crown": icons.Icon(crown, 2, {5: 110, 11: 60}, "a crown with three jewels, then tipped with its jewels glinting; it breathes"),
}
icons.add(PICTURES, {"marcher": (3, {"music", "beat", "story", "free"}), "key": (2, {"home", "story", "free"}),
                     "crown": (3, {"party", "win", "story"})})
MINE = tuple(PICTURES)


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"ear": "eye", "megaphone": "speaker", "sprout": "sparkle", "headphones": "speaker", "telephone": "question",
            "drumsticks": "metronome", "repeat": "arrow", "crossroads": "arrow", "wings": "sparkle", "lion": "heart",
            "mountain_climber": "flag", "surfer": "wave", "sunglasses": "eye", "moon": "sparkle",
            "mirror_ball": "sun", "record": "spiral", "smartphone": "question"}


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


def haze_drops(slug: str = "on-my-own") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop's sweep goes if it rolls one: (bar, beat, look, its colours).
SWEEPS = {34: (39, 1, "haze:fan_swing", ("red", "white")),
          62: (67, 1, "haze:searchlights", ("yellow", "white")),
          78: (85, 1, "haze:beam_vortex", SIX)}

# The chant through the haze, bars 26-32: (bar, beat, look, what it does, its colours, beats). No picture.
HAZE_SECTION = (
    (26, 0, "reel:single_beam", "one beam sweeping the room", ("white",), 4),
    (27, 0, "haze:light_sheet_sweep", "a sheet of light sweeping down and up", ("white",), 4),
    (28, 0, "haze:fan_swing", "a fan of beams swinging, opening and closing", ("white",), 4),
    (29, 0, "haze:laser_harp", "a harp of beams across the room", ("white", "cyan"), 4),
    (30, 0, "haze:searchlights", "searchlights crossing", ("white",), 4),
    (31, 0, "haze:beam_sweep", "beams sweeping side to side", ("white", "cyan"), 4),
    (32, 0, "seq:lighthouse", "one beam turning, a lighthouse", ("white",), 4),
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
    """A Program list in this song's colours: the colours its steps use, in order of appearance, become `colors`
    (the library's sequences mostly keep their own)."""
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


def stage(colours: tuple, per: int = 2, clear: float = 215) -> list[list[int]]:
    """Spotlights round a picture: beams from the four corners, the top ones ending above y = clear and the bottom
    ones below -clear, so they frame the picture and never cross it."""
    out = low_fans(colours, per, -clear)
    for i in range(per):
        reach = -300 + 600 * (i + 1) / (per + 1)
        for sx in (-1, 1):
            out += motion.segs([((sx * 320, 320), (-sx * reach * 0.9, clear + 40 * (i % 2)))], colours[(i + 1) % len(colours)])
    return out


def cone(beams: int, colours: tuple, apex: tuple = (0, 330), floor: float = -330, clear: float = 170,
         head: float = -60) -> list[list[int]]:
    """A spotlight's cone: `beams` lines from one lamp at the top down to the floor, none within `clear` of the
    middle (the figure stands there); with an odd count, the middle beam stops on the figure's head."""
    side = beams // 2
    lines = []
    for i in range(side):
        x = clear + (335 - clear) * (i / max(1, side - 1) if side > 1 else 1)
        lines += [((apex[0], apex[1]), (-x, floor)), ((apex[0], apex[1]), (x, floor))]
    out = []
    for i, line in enumerate(lines):
        out += motion.segs([line], colours[(i // 2) % len(colours)])
    if beams % 2:
        out += motion.segs([((apex[0], apex[1]), (apex[0], head))], colours[-1])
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
             extra=None, spot: bool = False) -> show.Cue | None:
        """A sung line, on its measured onset: its pictures (above) and word `index` of the line (below, one clean
        copy in the show's roman, one colour) over beams fanning across the floor, swaying hard; or, with no lyrics
        page, a word that stays off the wall or no room for a readable word, the pictures alone, bigger, over the
        beams. spot: the pictures alone, big, between spotlights from the four corners, the frame turning about its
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
            beams = stage(SIX if hue == SIX else (hue[-1], hue[0]), 2, 225)
            return self.pic(n, beat, f"{what}: {how}, turning between spotlights", drawn(2.5, 0.0) + beams + (extra or []),
                            {6: SPIN, 11: 60}, role=role, names=names)
        beams = low_fans((colour,) if colour != "white" else (hue[0] if hue != SIX else "white",)) + (extra or [])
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


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone (no word worth showing).

def _p(name, k, cols, size=80, x=0, y=165):
    return (name, k, cols, size, x, y)


PURPLE = ("purple", "white")
VERSE = (        # the intro, the verse: purple and white
    ("v0", 0, [_p("ear", 1, PURPLE)], "white", {11: 150}, "an ear, sound coming in (listening)"),
    ("v1", -1, [_p("fingers", 1, ("white", "purple"))], "purple", {11: 160}, "two fingers up (said twice)"),
    ("v2", None, [_p("megaphone", 1, PURPLE)], "white", {11: 160}, "a megaphone shouting (being told)"),
    ("v3", -1, [_p("way_out", 1, ("white", "purple"))], "purple", {11: 160}, "a box opening into a doorway (walking out)"),
    ("v4", 4, [_p("marcher", 0, PURPLE)], "white", {11: 160}, "a drummer marching (to their own drum)"),
    ("v5", None, [_p("sprout", 2, ("white", "purple"), 85)], "white", {11: 160}, "a flower grown (grown up)"),
    ("v6", -1, [_p("hand", 0, PURPLE)], "purple", {11: 170}, "a hand held up (go away)"),
    ("v7", None, [_p("person", 0, ("white", "purple"), 85)], "white", {11: 170}, "the figure on its own"),
)
BLUES = ("blue", "white")
AGAIN = (        # the verse again: blue and white; then the build: cyan and white
    ("u0", -1, [_p("headphones", 1, BLUES)], "blue", {11: 160}, "headphones, sound out (advice)"),
    ("u1", None, [_p("telephone", 3, ("white", "blue"))], "white", {11: 160}, "a telephone off the hook (being told)"),
    ("u2", 1, [_p("drumsticks", 2, BLUES)], "white", {11: 170}, "drumsticks striking (marching)"),
    ("u3", None, [_p("door", 0, ("white", "blue"))], "white", {11: 170}, "a door shut (go away)"),
    ("t0", None, [_p("repeat", 1, ("cyan", "white"))], "white", {11: 170}, "two arrows chasing round (said twice)"),
    ("t1", None, [_p("crossroads", 1, ("white", "cyan"))], "white", {11: 170}, "a figure at a fork in the road (their own way)"),
    ("t2", -1, [_p("wings", 1, ("cyan", "white"))], "cyan", {11: 180}, "wings beating (grown)"),
)
REDS = ("red", "white")
DROP1 = (        # drop 1: red and white
    ("h1", None, [_p("lion", 1, REDS, 85)], "white", {11: 180}, "a lion roaring, proud and alone"),
    ("h3", None, [_p("way_out", 4, ("white", "red"), 85)], "white", {11: 180}, "a doorway opening into the sun (out on their own)"),
    ("c0", 0, [_p("ear", 1, ("white", "red"))], "red", {11: 180}, "an ear, sound coming in (listening, chopped)"),
    ("c1", None, [_p("megaphone", 1, REDS)], "white", {11: 180}, "a megaphone shouting (being told, chopped)"),
    ("c2", 4, [_p("marcher", 1, ("white", "red"))], "red", {11: 190}, "the drummer striking (their own drum, chopped)"),
    ("c3", None, [_p("hand", 1, REDS)], "white", {11: 190}, "a hand shaken off (go away, chopped)"),
    ("j1", None, [_p("rocket", 0, ("white", "red"), 85)], "white", {11: 190}, "a rocket taking off alone"),
    ("j3", None, [_p("mountain_climber", 1, REDS, 85)], "white", {11: 190}, "on the summit, the flag up, alone"),
)
GREENS = ("green", "white")
GOLDS = ("yellow", "white")
DROP2 = (        # the break: green; drop 2: gold and white
    ("b1", None, [_p("marcher", 0, GREENS, 85)], "white", {11: 170}, "the drummer marching on (the chant)"),
    ("k1", None, [_p("headphones", 1, GOLDS, 85)], "white", {11: 190}, "headphones on, in my own world"),
    ("k2", None, [_p("surfer", 0, ("white", "yellow"), 85)], "white", {11: 190}, "a surfer alone on a wave"),
    ("k3", None, [_p("marcher", 1, GOLDS, 85)], "white", {11: 190}, "the drummer striking, marching on"),
    ("k5", None, [_p("sunglasses", 1, ("white", "yellow"), 85)], "white", {11: 200}, "sunglasses, a glint"),
    ("k6", None, [_p("moon", 0, GOLDS, 85)], "white", {11: 200}, "the moon on its own"),
    ("k7", None, [_p("mirror_ball", 1, ("white", "yellow"), 85)], "white", {11: 200}, "a mirror ball turning"),
)
PEAKS = (        # the peak: every colour
    ("q1", None, [_p("crown", 1, SIX, 85)], "white", {11: 200}, "a crown in every colour"),
    ("q2", None, [_p("record", 1, SIX, 85)], "white", {11: 200}, "a record turning in every colour"),
    ("q3", None, [_p("dancer", 3, SIX, 85)], "white", {11: 210}, "the figure's jump, every colour"),
    ("e0", -1, [_p("fingers", 1, BLUES)], "blue", {11: 180}, "two fingers up again (said twice)"),
    ("e1", None, [_p("repeat", 2, ("white", "blue"), 85)], "white", {11: 180}, "two arrows chasing round again"),
)
# The lines that give their moment to a picture between spotlights (no word).
SPOTS = {"v2", "v5", "v7", "u1", "u3", "t0", "t1", "h1", "h3", "c1", "c3", "j1", "j3", "b1", "k1", "k2", "k3",
         "k5", "k6", "k7", "q1", "q2", "q3", "e1"}
LINES = {row[0]: row for row in VERSE + AGAIN + DROP1 + DROP2 + PEAKS}

# The hook's word, seven times, never the same: (role, picture(s), word colour, motion, how, word index).
OWN_LOOKS = (
    ("h0", [_p("person", 0, ("white", "red"), 70)], "white", {11: 170}, "white under the figure, standing alone", 2),
    ("h2", [_p("key", 0, ("red", "white"), 80)], "red", {11: 180}, "red under a key", -1),
    ("j0", [_p("crown", 0, ("red", "white"), 80)], "white", {11: 190}, "white under a red crown", 2),
    ("j2", [_p("sun", 1, ("red", "white"), 80)], "red", {11: 200}, "red, grown, under a sun", -1),
    ("b0", [_p("metronome", 2, GREENS, 80)], "green", {11: 180}, "green under a metronome", -1),
    ("k0", [_p("dancer", 0, GOLDS, 80)], "yellow", {11: 200}, "gold under the dancer", 2),
    ("k4", [_p("drumsticks", 0, ("yellow", "white"), 80)], "white", {11: 200}, "white under crossed drumsticks", -1),
    ("q0", [_p("crown", 1, SIX, 80)], "white", {11: 210}, "white over every colour, under a crown", 2),
)
RETURNS = {row[0]: row for row in OWN_LOOKS}


def sing(s: Score, role: str, section: str, extra=None) -> show.Cue | None:
    """A sung line from LINES (its picture and word), or one of the hook's lines that bring its word back
    (OWN_LOOKS)."""
    if role in RETURNS:
        _, pics, colour, motion_, how, index = RETURNS[role]
        return s.sung(role, f"{section}, the word that comes back", index, pics, colour, motion_, how, extra)
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, extra, spot=role in SPOTS)


# --- the song ---------------------------------------------------------------------------------------------------

def the_spot(figure: tuple, beams: int, colours: tuple, size: float = 120, lamp: bool = False,
             crowned: bool = False) -> list[list[int]]:
    """THE MOTIF: one figure (name, step) standing at the bottom of a spotlight's cone of `beams` beams from a lamp
    at the top; the A-Knot as the lamp, and a crown on the figure, when it has earned them."""
    name, k = figure
    y = -330 + size
    each = colours == SIX
    pic = P(name, k, colours if not each else SIX, size, y=y, each=each)
    out = pic + cone(beams, colours, apex=(0, 300 if lamp else 330), head=y + size + (60 if crowned else 20))
    if crowned:
        out += P("crown", 0, ("yellow", "white") if not each else SIX, 42, y=y + size + 30, each=each)
    if lamp:
        mark = brand.knot(colours[0] if not each else "white", size=150, budget=30)
        out += art.shift(mark, dy=330 - max(p[1] for p in mark))
    return out


def title_lines(colour: str, budget: int = 120, y: float = 115) -> list[list[int]]:
    """The title in the plain face on two lines (its first two words over its last), big enough to read."""
    first, _, last = TITLE_WORD.rpartition(" ")
    scheme = {"yellow": "gold", "purple": "violet"}.get(colour, colour)
    return art.shift(motion.stacked([first, last], PLAIN, scheme, budget=budget), dy=y)


def title_card(colour: str, budget: int = 110) -> list[list[int]]:
    """The title over beams fanning across the floor."""
    return title_lines(colour, budget, 60) + low_fans((colour,), 2, -215)


def _intro(s: Score) -> None:
    """Bars 0-9: purple: THE MOTIF, small; a cone breathing; a picture on every line of the verse."""
    s.pic(0, 0, "Intro: THE MOTIF, small: one figure in a narrow cone of two purple beams",
          the_spot(("person", 0), 2, ("purple", "white"), 90), {8: 140, 11: 150}, names=("person",))
    for role, *_ in VERSE:
        sing(s, role, "The verse")


def _again(s: Score) -> None:
    """Bars 10-17: blue: the even lines again, with new pictures; a metronome, lissajous figures, triangles; the
    projector's own comet."""
    m = motion
    sing(s, "u0", "The verse again")
    s.lit(10, "Verse again: a metronome swinging, blue", "seq:metronome", 4, beat=3, colors=("blue",))
    s.look(11, 1.5, "geo:lissajous_3_2", "Verse again: a lissajous figure turning, blue and white", colors=("blue", "white"))
    sing(s, "u1", "The verse again")
    s.lit(12, "Verse again: rings closing, blue and white", busy(m.iris(BLUE, WHITE, 0), "twist")[:12], 4, beat=3)
    s.look(13, 1.5, "geo:nested_triangles", "Verse again: triangles nested, turning", colors=("blue", "white"))
    sing(s, "u2", "The verse again")
    s.lit(14, "Verse again: a grid pulsing, blue and white", "seq:pulse_grid", 4, beat=3, colors=("blue", "white"))
    s.look(15, 1.5, "geo:infinity_flip", "Verse again: an infinity flipping, blue and white", colors=("blue", "white"))
    sing(s, "u3", "The verse again")
    s.look(16, 3, "prog:animation_a:23", "Verse again: A COMET crossing the sky alone (the projector's own)", 7)


def _build(s: Score) -> None:
    """Bars 18-25: cyan: the build by addition (one beam, two, the A-Knot drawing itself in, a fan building, the
    A-Knot in a viewfinder, a lattice, a ring); the odd lines, and THE MOTIF a second time."""
    m = motion
    sing(s, "t0", "The build")
    s.lit(18, "The build: ONE beam, turning, cyan", busy(m.beam(CYAN, 0), "twist")[:8], 4, beat=3)
    s.lit(19, "The build: TWO beams, cyan and white", busy(m.twin(CYAN, WHITE, 0), "twist")[:8], 4, beat=1.5)
    sing(s, "t1", "The build")
    s.pic(21, 0, "The build: the A-Knot drawing itself in, over beams across the floor",
          brand.knot_partial(0.7, "cyan") + low_fans(("white",), 3, -260), {11: 200}, names=("knot",))
    sing(s, "t2", "The build")
    s.lit(22, "The build: a fan building beam by beam, cyan", "seq:fan_build", 4, beat=3, colors=("cyan",))
    s.look(23, 1.5, "logo:knot_viewfinder", "The build: the A-Knot in a viewfinder, focusing", colors=("white", "cyan"))
    s.pic(24, 0.25, "The build: THE MOTIF again: the figure waving, in a cone of five cyan beams",
          the_spot(("person", 1), 5, ("cyan", "white"), 110), {8: 120, 11: 100}, role="t3", names=("person",))
    s.lit(24, "The build: a ring closing, cyan", "seq:iris", 4, beat=3, colors=("cyan",))
    s.lit(25, "The build: two orbits round each other, cyan and white", busy(m.orbit(CYAN, WHITE, 0), "twist")[:12], 4, beat=1.5)


def _haze(s: Score) -> None:
    """Bars 26-33: the chant, white: no picture for eight bars, only beams in the air, and a riser into the dark."""
    for n, beat, look_id, what, hue, beats in HAZE_SECTION:
        if look_id.startswith(("seq:", "reel:one")):
            s.lit(n, f"The haze: {what}", look_id, beats, beat=beat, colors=hue)
        else:
            s.look(n, beat, look_id, f"The haze: {what}", beats, colors=hue)
    s.rise(33, "Riser: four beams strobing faster and faster, white and red",
           lambda i: spec(motion.STAR4, color=(WHITE, RED)[i % 2], rotate=200, zoom=200), 4, 0.25, 0.1)


def _drop1(s: Score) -> None:
    """Bars 34-57: red: THE MOTIF lands, arms up; the hook's word four ways; a picture on every line; beams on
    every bar between; the projector's own eagle; the A-Knot in a hexagon."""
    m = motion
    s.hit(34, "DROP 1: THE MOTIF, arms up, in a cone of seven red beams",
          the_spot(("person", 2), 7, ("red", "white"), 120), {8: 170, 11: 160}, names=("person",))
    sing(s, "h0", "Drop 1")
    s.lit(35, "Drop 1: a fan thrown side to side, red", m.strobe(busy(m.fan_scan(RED, WHITE, 1))[:8]), 4, beat=1)
    s.lit(35, "Drop 1: stars chasing, red and white", m.strobe(busy(m.star_chase(RED, WHITE, 1), "twist")[:12]), 4, beat=3)
    sing(s, "h1", "Drop 1")
    s.lit(37, "Drop 1: scissors of light, red and white", busy(m.scissor(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(37, 3, "geo:pentagram", "Drop 1: a pentagram flipping, red", colors=("red", "white"))
    sing(s, "h2", "Drop 1")
    if 34 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[34]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(39, "Drop 1: rails of beams racing, red and white", m.strobe(busy(m.rails(RED, WHITE, 1), "twist")[:12]), 4, beat=1)
    s.lit(39, "Drop 1: orbits strobing, red and white", m.strobe(busy(m.orbit(RED, WHITE, 1), "twist")[:12]), 4, beat=3)
    sing(s, "h3", "Drop 1")
    s.look(41, 1, "logo:knot_hexagon", "Drop 1: the A-Knot in a hexagon, turning", colors=("white", "red"))
    sing(s, "c0", "Drop 1, the verse chopped")
    s.lit(42, "Drop 1: gates rushing in, red and white", m.strobe(busy(m.gate_rush(RED, WHITE, 1), "twist")[:12]), 4, beat=3)
    s.look(43, 1.5, "geo:star_8_3", "Drop 1: an eight-point star turning", colors=("red", "white"))
    sing(s, "c1", "Drop 1, the verse chopped")
    s.lit(44, "Drop 1: a lattice of beams flipping, red", busy(m.lattice(RED, WHITE, 1), "flip")[:12], 4, beat=3)
    s.lit(45, "Drop 1: crosses clicking round, red and white", m.strobe(busy(m.cross_click(RED, WHITE, 1), "twist")[:12]), 4, beat=1.5)
    sing(s, "c2", "Drop 1, the verse chopped")
    s.lit(46, "Drop 1: a ladder of beams climbing, red and white", m.strobe(busy(m.ladder(RED, WHITE, 1))[:12]), 4, beat=3)
    s.look(47, 1.5, "reel:lattice_dense", "Drop 1: a dense lattice flipping, red and white", colors=("red", "white"))
    sing(s, "c3", "Drop 1, the verse chopped")
    s.look(48, 3, "prog:animation_a:6", "Drop 1: AN EAGLE flying alone (the projector's own)", 8)
    sing(s, "j0", "Drop 1")
    s.lit(51, "Drop 1: a curtain woven into a lattice, red", busy(m.weave(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.lit(51, "Drop 1: pinwheels, red and white", m.strobe(busy(m.pinwheel(RED, WHITE, 1), "twist")[:12]), 4, beat=3)
    sing(s, "j1", "Drop 1")
    s.lit(53, "Drop 1: a curtain of beams dropping, red", busy(m.curtain(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(53, 3, "geo:cube", "Drop 1: a cube tumbling, red and white", colors=("red", "white"))
    sing(s, "j2", "Drop 1")
    s.lit(55, "Drop 1: rings rushing out, red", busy(m.tunnel(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.lit(55, "Drop 1: the star strobing, red and white", busy(m.star_strobe(RED, WHITE, 1), "twist")[:8], 4, beat=3)
    sing(s, "j3", "Drop 1")
    s.lit(57, "Drop 1: a fan thrown wide, the last bar, red", busy(m.fan_scan(RED, WHITE, 2), "twist")[:12], 4, beat=1)


def _break(s: Score) -> None:
    """Bars 58-61: green: the chant again: the word under a metronome, a wall of light scanning, the drummer
    marching on, a riser into the dark."""
    sing(s, "b0", "The break")
    s.look(58, 2.5, "haze:scanning_wall", "The break: a wall of light scanning, green", colors=("green",))
    s.look(59, 1.5, "geo:lissajous_knot", "The break: a lissajous knot tumbling, green and white", colors=("green", "white"))
    sing(s, "b1", "The break")
    s.rise(61, "Riser: the star strobing faster and faster, green and gold",
           lambda i: spec(motion.STAR8, color=(GREEN, GOLD)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 4, 0.25, 0.1)


def _drop2(s: Score) -> None:
    """Bars 62-77: gold: THE MOTIF dancing under the A-Knot's lamp; the word under the dancer and under drumsticks;
    a picture on every line; beams on every bar; the A-Knot in a gradient; a riser."""
    m = motion
    s.hit(62, "DROP 2: THE MOTIF dancing in a cone of eleven gold beams, the A-Knot the lamp",
          the_spot(("dancer", 0), 11, ("yellow", "white"), 115, lamp=True), {8: 170, 11: 170}, names=("dancer", "knot"))
    sing(s, "k0", "Drop 2")
    s.lit(63, "Drop 2: pinwheels, gold and white", m.strobe(busy(m.pinwheel(GOLD, WHITE, 1), "twist")[:12]), 4, beat=1)
    s.lit(63, "Drop 2: a cone of light breathing, gold", "seq:cone_breath", 4, beat=3, colors=("yellow",))
    sing(s, "k1", "Drop 2")
    s.lit(65, "Drop 2: orbits, gold and white", busy(m.orbit(GOLD, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(65, 3, "geo:horizon_grid_run", "Drop 2: a horizon grid rushing at you", colors=("yellow", "white"))
    sing(s, "k2", "Drop 2")
    if 62 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[62]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(67, "Drop 2: a ladder of beams, gold and white", busy(m.ladder(GOLD, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(67, 3, "haze:harp_sweep", "Drop 2: a harp of beams sweeping, gold", colors=("yellow", "white"))
    sing(s, "k3", "Drop 2")
    s.look(69, 1, "logo:knot_gradient", "Drop 2: the A-Knot in a gradient, gold to white", colors=("yellow", "white"))
    s.lit(69, "Drop 2: crosses clicking, gold and white", busy(m.cross_click(GOLD, WHITE, 1), "twist")[:12], 4, beat=3.5)
    sing(s, "k4", "Drop 2")
    s.lit(71, "Drop 2: a curtain woven into a lattice, gold", m.strobe(busy(m.weave(GOLD, WHITE, 1), "twist")[:12]), 4, beat=1)
    s.lit(71, "Drop 2: squares dancing, gold and white", "seq:square_dance", 4, beat=3, colors=("yellow", "white"))
    sing(s, "k5", "Drop 2")
    s.lit(73, "Drop 2: petals opening and closing, gold", busy(m.bloom(GOLD, WHITE, 1), "twist")[:12], 4, beat=1)
    s.look(73, 3, "geo:nested_hexagons", "Drop 2: hexagons nested, breathing", colors=("yellow", "white"))
    sing(s, "k6", "Drop 2")
    s.lit(75, "Drop 2: gates rushing in, gold and white", busy(m.gate_rush(GOLD, WHITE, 1), "twist")[:12], 4, beat=1)
    s.lit(75, "Drop 2: scissors of light, gold", m.strobe(busy(m.scissor(GOLD, WHITE, 1), "twist")[:12]), 4, beat=3)
    sing(s, "k7", "Drop 2")
    s.rise(77, "Riser: the star strobing faster and faster, gold and white",
           lambda i: spec(motion.STAR8, color=(GOLD, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 3, 0.25, 0.1, beat=1)


def _peak(s: Score) -> None:
    """Bars 78-93: THE RAINBOW: the motif crowned in fifteen beams of every colour; the word over every colour; the
    projector's own dancer with sparks; a crown; the haze sweep (this drop's roll); the A-Knot in every colour; a
    record; the figure's jump."""
    m, r = motion, motion.rainbow
    s.hit(78, "THE PEAK: THE MOTIF crowned, dancing, in a cone of fifteen beams of every colour",
          the_spot(("dancer", 1), 15, SIX, 115, crowned=True), {8: 175, 11: 180}, names=("dancer", "crown"))
    s.lit(78, "Rainbow: stars chasing and strobing in every colour", m.strobe(busy(r(m.star_chase, 1), "twist")[:12]), 4, beat=2.5)
    s.lit(79, "Rainbow: gates rushing in every colour, strobing", m.strobe(busy(r(m.gate_rush, 1), "twist")[:12]), 4, beat=1.5)
    sing(s, "q0", "The peak")
    s.look(81, 1, "prog:animation_b:8", "The peak: A DANCER WITH SPARKS (the projector's own)", 8)
    s.lit(83, "Rainbow: petals opening and closing in every colour, strobing", m.strobe(busy(r(m.bloom, 1), "twist")[:12]), 4, beat=1)
    sing(s, "q1", "The peak")
    if 78 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[78]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(85, "Rainbow: gates rushing in every colour", busy(r(m.gate_rush, 1), "twist")[:8], 4, beat=1)
    s.lit(86, "Rainbow: scissors of every colour, strobing", m.strobe(busy(r(m.scissor, 1), "twist")[:12]), 4, beat=0.5)
    s.lit(86, "Rainbow: pinwheels in every colour", m.strobe(busy(r(m.pinwheel, 1), "twist")[:12]), 4, beat=2.5)
    s.look(87, 1, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    sing(s, "q2", "The peak")
    s.lit(89, "Rainbow: a fan of every colour", "reel:rainbow_fan", 4, beat=1)
    s.lit(89, "Rainbow: stars chasing round in every colour", "reel:rainbow_star_chase", 4, beat=3)
    s.look(90, 2, "geo:lissajous_5_4", "Rainbow: a lissajous figure in every colour", colors=SIX)
    s.lit(91, "Rainbow: rings rushing out in every colour", m.strobe(busy(r(m.tunnel, 1), "twist")[:12]), 4, beat=1)
    s.lit(91, "Rainbow: cuts of every colour", "seq:strobe_cuts", 4, beat=3)
    sing(s, "q3", "The peak")
    s.lit(93, "Rainbow: a firework, the drop's last bar", "seq:firework", 3, beat=1)


def _outro(s: Score) -> None:
    """Bars 94-103: the colour drains back to blue: the A-Knot in a ring of the wall, the stabs (two fingers, two
    arrows), THE END OF THE STORY on the last stab, then the voice note (a phone and a question, a record)."""
    s.look(94, 0, "logo:wall_ring", "The stabs: the A-Knot in a ring of the wall, blue", colors=("blue", "white"))
    sing(s, "e0", "The stabs")
    s.lit(96, "The stabs: a fan thrown wide, strobing, blue", motion.strobe(busy(motion.fan_scan(BLUE, WHITE, 2))[:8]), 4, beat=3)
    sing(s, "e1", "The stabs")
    s.look(98, 2.5, "haze:corkscrew", "The stabs: a corkscrew of light, blue", colors=("blue",))
    s.pic(99, 3.75, "THE END OF THE STORY: the figure from the intro, crowned, dancing in a cone of every colour",
          the_spot(("dancer", 3), 13, SIX, 120, crowned=True), {8: 150, 11: 120}, role="e2", names=("dancer", "crown"))
    s.pic(101, 2.75, "The voice note: a phone ringing, a question beside it (what is this tune?), green",
          P("smartphone", 1, ("green", "white"), 150, x=-90) + P("question", 0, ("white", "green"), 120, x=140, y=20) +
          stage(("green", "white"), 2, 230), {11: 160, 8: 120}, names=("smartphone", "question"))
    s.pic(103, 0, "The voice note: a record turning, the tune found, green and white",
          P("record", 2, ("white", "green"), 190) + stage(("green", "white"), 2, 240), {6: 160, 11: 80}, names=("record",))


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _credits(s: Score) -> None:
    """Bars 104-109: the credits over the voice note, each two bars over beams; dark as the song stops."""
    for i, (name, colour, fans) in enumerate(zip(CREDITS, ("yellow", "white"), (("white", "yellow"), ("yellow", "white")))):
        s.pic(104 + 2 * i, 0, f"Credit: '{name}', over fans of beams ({PLAIN})",
              word(name, colour, CREDIT_BUDGET, 170, 330, y=110, font=PLAIN) + credit_fans(fans), CREDIT_MOTION,
              text=name, least=0.5)
    s.pic(108, 0, f"The title: '{TITLE_WORD}', white over a rainbow, in fans of beams ({PLAIN})",
          title_lines("white", CREDIT_BUDGET) + credit_fans(SIX), CREDIT_MOTION,
          text=TITLE_WORD, least=0.5)
    s.dark(bar(END), "end")


def _title(s: Score) -> None:
    """The title in lights once at the start, in the bar before the verse (bar 1)."""
    s.pic(1, 0, f"Intro: the title, '{TITLE_WORD}', purple ({PLAIN})", title_card("purple"), {11: 150}, text=TITLE_WORD)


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


SCORE = (_intro, _title, _again, _build, _haze, _drop1, _break, _drop2, _peak, _outro, _credits)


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
        print(sheet(arg or "previews/on-my-own-icons.png"))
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
