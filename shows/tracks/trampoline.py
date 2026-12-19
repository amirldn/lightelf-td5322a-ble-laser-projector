"""trampoline by piri and t.o: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/trampoline.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/trampoline-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 168.0 BPM, the first downbeat at 0.009 s, so bar n starts at 0.009 + 1.42855 n seconds. The analyser read
112 BPM: that is two thirds of the tempo (its own "1" candidate was 168.3), the gap between the kicks of a
half-time drum and bass beat, not the beat. Measured on the track: the kick-fitted grid (tools.beatgrid --bpm 170)
gives 168.002 BPM with a beat at 0.188 s; folded over two bars, the snare is on one place only, every four beats,
half a beat after a grid beat, so the bar starts half a beat before that grid beat (the snare on beat 3: half-time
drum and bass). That downbeat is right: the beat comes in on bar 2's line (the kick and sub at 2.87 s; the bar
line is 2.866 s), drop 1's kick and sub land on bar 34's line after a bar with no kick at all (48.58 s), the beat
stops on bar 78's line (111.44 s) and comes back on bar 86 (122.87 s) after a pickup kick on its last half bar. The
song stops at bar 118 (168.6 s).

THE SONG, as whole bars (melodic drum and bass: two verses of four couplets, a four-line hook, an instrumental drop
with a lead line and "la" chops, a beatless break with the hook sung over it):

    bars   0-1   chord stabs, no beat: the dream starts
    bars   2-17  verse 1: the beat in; four couplets (lines at 2, 6, 9 and 14, each answered three beats on)
    bars  18-25  the hook, first time (a line every two bars)
    bars  26-33  the climb: the hook's chords again, no words of the page; the beat drops out in bar 33
    bars  34-49  DROP 1: the lead line with its vibrato, "la" chops
    bars  50-53  a breath: no beat in bar 50, the beat thin
    bars  54-69  verse 2: the same four couplets on new words
    bars  70-77  the hook, second time
    bars  78-85  THE BREAK: no drums, the hook sung over pads, its last line twice, the second into the drop
    bars  86-101 DROP 2: the drop again, the "la" lines chanted over it (88, 92, 96, 100)
    bars 102-117 the hook twice more over the beat; the song stops dead at 118

WHERE THE WORDS GO. Measured on the song: the mid (left plus right) channel's harmonic part (librosa HPSS) as a
constant-Q picture from F3 up, where the voice shows as gliding, scooping lines, and its spectral flux searched near
each phrase for the onset. Each verse couplet starts a quarter beat after a bar line (2, 6, 9, 14; 54, 58, 61, 66:
the second verse lines up with the first 52 bars on) and its answer lands on beat 3.25 of the same bar (beat 3.25
of the next bar for the long fourth couplet); the hook lines fall a quarter to half a beat after the bar line, two
bars apart, some a beat early (beat 3.25 of the bar before). The page's 41 lines fall on those in order (it has no
headers, so they are taken by their place: `PHRASES`). Lines are good to about a quarter of a beat in the verses
and the break, half a beat in the hooks over the beat. `.venv/bin/python -m shows.tracks.trampoline --slots
--no-words` prints where each lands without its words.

THE STORY the pictures tell: a dream of bouncing and never coming down. A sleeper dreams; on a trampoline they
crouch, spring, flip and float; looking up, the sky bursts, the trees catch fire and the fire comes for them, yet
they are on fire with love. Second dream: a summer stream, a fall into the water, a body turned to ice, paradise
pressing down, a bar of gold in the cold, and home. At the peak they float in every colour under the A-Knot's sun;
at the end they land at last, in gold.
  * Intro (bars 0-1), BLUE AND WHITE: THE MOTIF, small: the jumper crouched on the trampoline, four blue rays
    springing up from its ends. The title in lights.
  * Verse 1 (2-17), CYAN AND BLUE, then PURPLE AND RED as the sky bursts, then RED AND GOLD for the fire: asleep in
    bed; THE MOTIF on the title line (sprung up, eight rays); the flip; the float; the stars looked up at; a storm
    cloud splitting with lightning; a tree on fire; the tree burning, leaves falling.
  * The hook (18-25), RED AND GOLD: a flame, a heart beating, a candle, a heart shot through.
  * THE CLIMB (26-33), PURPLE AND WHITE: eight bars of beams in the air and no picture: a sheet of light, a ladder
    climbing, the ceiling and the floor, a corkscrew, a cone breathing, a wall scanning, a vortex, a riser.
  * Drop 1 (34-49), RED AND GOLD: THE MOTIF lands: the flip, twelve red and gold rays. Fireworks, crackling, the
    A-Knot in a target, the projector's own COMET (the sky bursting), a bonfire, a cube, a blaze, the A-Knot in a
    diamond; a new look every half bar to a bar.
  * The breath (50-53), BLUE AND CYAN: the projector's own LEAVES falling (after the fire); the A-Knot drawing
    itself in over a bed of light; an iris of beams.
  * Verse 2 (54-69), BLUE AND CYAN (water), CYAN AND WHITE (ice), GOLD AND WHITE (gold): dreaming Zs; a wave in the
    sun, the stream rising into a stormy sea; a diver going in; deep down in bubbles; an ice cube; a palm in the sun
    (paradise); the A-Knot in an icy gradient; the ice cracking; a bar of gold, a stack of them; a house lit with a
    heart in the window.
  * The hook again (70-77), GOLD AND PURPLE: a torch, a heart made whole, an eclipse's ring of fire, the stars
    joined into a heart; the A-Knot in a hexagon.
  * THE BREAK (78-85), WHITE AND BLUE, calm, no drums: embers, a house on a cloud, the sun setting and the stars
    out, a halo and wings; then a riser into the dark and the drop (the last sung line is under it).
  * THE PEAK (86-101), THE RAINBOW: THE MOTIF with the A-Knot for the sun: the jumper floating, twenty rays of
    every colour; on the chanted lines music notes and sparkles spinning, the word once, balloons floating away;
    the A-Knot in every colour, the projector's own DOVE, a dancer's jump; a haze sweep between the pictures.
  * THE END OF THE STORY (102-117), GOLD, WHITE AND RED: the hook a last time (the sun, a heart, a spirit rising,
    the A-Knot in a roundel, the sunrise); then on bar 110 the jumper LANDS at last, in gold, under the sun in
    twenty-four rays (the intro's four blue rays answered); the credits.
  * THE MOTIF: THE JUMP, a figure on a trampoline with rays springing up from the frame's ends: crouched, four blue
    rays (bar 0); sprung up on the title line, eight cyan (2); flipping, twelve red and gold (34); floating with the
    A-Knot for the sun, twenty of every colour (86); landed at last under the sun, twenty-four gold (110).
  * The hook comes back four times and never looks the same (`HOOK`): each of its four lines gets a new picture
    and its section's colours every time (fire, love, a dream, being loved: flame, torch, embers, sun; a heart
    beating, made whole, a house on a cloud, a heart in gold; a candle, an eclipse, a sunset, a spirit; a heart shot
    through, stars in a heart, wings, the sunrise).

WHAT SETS IT APART: BOUNCE. Things spring up and fall back: rays launched from the trampoline's ends, beams fanning
up from a bed of light across the floor under every word (`bed`, never through the letters), fireworks, ladders,
rails and the ceiling and floor, the jumper in four poses. The palette runs night blue, fire red and gold, water
cyan, ice white, gold, then every colour. Words in Roman Duplex (a heavy double-stroke serif, one colour, under the
picture; Futural where it cannot be read). Line looks chosen away from the last songs' (ripples, waves flowing,
star 7:3 and 9:4, flower clock, galaxy, blade duels, tunnel run, supernova, horizon grid, torus, trefoil, warp):
spirograph 5:2, a cube, an atom, a stormy sea, fireworks, crackle, a kaleidoscope, a tunnel fall, a star morphing, a
cross into a star, a gold volley, an octagon gate, a polygon morphing, a lighthouse, star bursts, radial stars, a
rainbow cross, a single beam, a dense lattice, and eight looks in the haze (a light sheet, a ladder, the ceiling and
floor, a corkscrew, a breathing cone, a scanning wall, a vortex, a helix storm). Figures that would only sway are set
spinning (the A-Knot turns like a coin, never round). Eight A-Knot forms (a target, a diamond, drawing itself in, a
gradient, a hexagon, every colour, a roundel, the sun in the motif) and the projector's own comet, leaves and dove.
A drop phrase gets a haze sweep between its pictures one time in three by a seeded roll (`haze_drops`): this song's
dice gave it to the peak's second half (bar 94) only.

COLOUR, a plan per section: blue and white (intro); cyan and blue (verse 1), purple and red (the sky bursts), red
and gold (the fire, the hook, drop 1); purple and white (the climb); blue and cyan (the breath); blue and cyan, cyan and
white, gold and white (verse 2); gold and purple (the hook again); white and blue (the break); THE WHOLE RAINBOW
only from bar 86 (PEAK) to 102; gold, white and red for the end.

CREDITS: PIRI (two bars), T.O (two bars), then the title on its own last sung line (bar 116), dark as the song stops.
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
from .. import illustrate as il
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "trampoline"
ARTIST = "piri, t.o"
CREDITS = ("PIRI", "T.O")
AUDIO = "music/trampoline.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "trampoline-lyrics.txt"
DURATION = 169.64

BPM = 168.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0094                    # the first downbeat: half a beat before the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: blue"), (2, "verse 1: cyan and blue"), (9, "verse 1, the sky bursts: purple and red"),
    (14, "verse 1, the fire: red and gold"), (18, "the hook: red and gold"), (26, "the climb: haze"),
    (34, "DROP 1: red and gold"), (50, "the breath: blue and cyan"), (54, "verse 2, the water: blue and cyan"),
    (61, "verse 2, the ice: cyan and white"), (66, "verse 2, the gold: gold"), (70, "the hook again: gold and purple"),
    (78, "the break: white and blue"), (86, "THE PEAK: RAINBOW"), (102, "the end of the story: gold"),
    (112, "credits")]
DROPS = (34, 86)                             # the hits a drop lands on out of the dark
DROP_PHRASES = (34, 42, 86, 94)              # the drops' eight-bar phrases, each rolled for a haze sweep
PEAK = 86                                    # the rainbow waits for this bar
AFTER = 102                                  # and stops here: the end is gold
END = 118                                    # the song stops dead here
HAZE_BARS = (26, 34)                         # the climb, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop phrase gets a haze sweep between its pictures
BLACKOUT = 0.6
DROP_DARK = 0.3                              # the dark at the head of a drop's first frame
TITLE_WORD = TITLE.upper()
FONT = "Roman Duplex"                        # the words: a heavy serif, one colour
PLAIN = "Futural"                            # for a word too dear for the serif, and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((34, 50), (86, 102))               # bars where every still picture turns like a coin
COIN = 165                                   # that turn
TURN = 150                                   # how a still picture turns anywhere else (and the words sway)
LOOK_TURN = 150                              # a drawn line figure that only sways is set spinning at this
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops (at the least)
WORD_PULSE = 110                             # a line's frame breathes in size while it lives a bar and a half or more
WORD_WIDTH = 230                             # a sung word's half-width at most: the bed's beams stay out beyond 290
WORD_FANS = 255                              # how hard a line's frame sways: its word and the bed of beams under it
SPIN = 160                                   # how fast a line's picture turns round when it has the wall to itself
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.4           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 120                          # points for a credit's lettering
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED: set[str] = {"99754106", "e5d14b9f", "e42b93cc", "091e87c7"}

# Where the voice is: (bar, beat, beats sung, the page's line). The page has no headers: lines 0-7 verse 1, 8-11 the
# hook, 12-19 verse 2, 20-23 the hook, 24-28 the hook in the break (its last line twice), 29-32 the chant over drop
# 2, 33-40 the hook twice more. See the docstring for how each was placed.
PHRASES = {
    "a": [(2, 0.25, 3, 0), (2, 3.25, 5, 1), (6, 0.25, 3, 2), (6, 3.25, 5, 3),
          (9, 0.5, 3, 4), (9, 3.25, 5, 5), (14, 0.25, 6, 6), (15, 3.25, 4, 7)],          # verse 1
    "b": [(18, 0.5, 6, 8), (20, 0.5, 6, 9), (22, 0.5, 5, 10), (23, 3.25, 6, 11)],         # the hook
    "c": [(54, 0.25, 3, 12), (54, 3.25, 5, 13), (58, 0.25, 3, 14), (58, 3.25, 5, 15),
          (61, 0.25, 3, 16), (61, 3.25, 5, 17), (66, 0.25, 6, 18), (67, 3.25, 4, 19)],    # verse 2
    "d": [(69, 3.25, 6, 20), (72, 0.25, 6, 21), (73, 3.25, 6, 22), (75, 3.5, 6, 23)],     # the hook again
    "e": [(78, 0.25, 6, 24), (79, 3.0, 6, 25), (81, 3.5, 6, 26), (84, 0.25, 4, 27), (85, 0.0, 4, 28)],  # the break
    "f": [(88, 0.25, 4, 29), (92, 0.5, 4, 30), (95, 3.5, 4, 31), (100, 0.25, 4, 32)],     # the chant over drop 2
    "g": [(102, 0.0, 6, 33), (104, 0.25, 6, 34), (106, 1.0, 5, 35), (108, 0.25, 6, 36),
          (110, 0.0, 6, 37), (112, 0.25, 6, 38), (113, 3.0, 5, 39), (116, 0.25, 6, 40)],  # the hook twice more
}
COVERED = {"e4": "the riser into the peak", "g5": "the first credit", "g6": "the first credit, still up"}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1: red and gold' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """The pasted lyrics page at music/trampoline-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: a0-a7 verse 1, b0-b3
    the hook, c0-c7 verse 2, d0-d3 the hook again, e0-e4 the break, f0-f3 the chant, g0-g7 the last hooks. The
    page's lines are taken by their place on it (it has no headers). lyrics: the pasted text ("" = none); None
    reads lyrics_source()."""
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


def _bed(sag: float = 0) -> list:
    """A trampoline seen from the front and a little above: its frame (an ellipse) and two legs; the bed sagging
    by `sag` in the middle when someone lands on it."""
    rim = _arc(0, -64, 78, 16, 180, 540, 10)
    out = [(0, rim), (0, [[-66, -72], [-60, -100]]), (0, [[66, -72], [60, -100]])]
    if sag:
        out.append((1, [[-62, -64], [-30, -64 - sag * 0.7], [0, -64 - sag], [30, -64 - sag * 0.7], [62, -64]]))
    return out


def trampoline(k: int = 0) -> list:
    """A figure on a trampoline: 0 crouched on the bed as it gives (the bounce, or a landing); 1 sprung up into the
    air, arms high; 2 flipping over at the top, upside down, an arc of the turn; 3 floating, arms and legs out."""
    k %= 4
    if k == 0:
        return _bed(14) + il.place(il.figure("crouch", head=14), 0.5, dy=-14)
    if k == 1:
        return (_bed() + il.place(il.figure("jump", head=14), 0.52, dy=22)
                + [(1, [[-8, -40], [-8, -52]]), (1, [[8, -40], [8, -52]])])
    if k == 2:
        body = [(r, _move(s, turn=180)) for r, s in il.place(il.figure("jump", head=14), 0.5, dy=-40)]
        return _bed() + _all(body, dy=28) + [(1, _arc(0, 50, 70, 46, 125, 235, 4))]
    return _bed() + il.place(il.figure("free", head=14), 0.5, dy=46)


def burning_tree(k: int = 0) -> list:
    """A tree on fire: 0 flames licking up out of its crown; 1 the flames tall, burning leaves falling from it."""
    k %= 2
    trunk = [(0, [[-10, -100], [-8, -4]]), (0, [[10, -100], [8, -4]]), (0, [[0, -40], [-26, -14]])]
    crown = [(0, [[-40, -4], [-62, 8], [-66, 28], [-50, 46], [-26, 50], [-10, 60], [10, 60], [26, 50], [50, 46],
                  [66, 28], [62, 8], [40, -4], [-40, -4]])]
    flames = []
    for x, base, h in (((-38, 46, 22), (0, 60, 26), (38, 46, 20)), ((-38, 46, 42), (0, 60, 40), (38, 46, 38)))[k]:
        flames.append((1, [[x - 13, base], [x - 9, base + h * 0.55], [x + 2, base + h], [x + 6, base + h * 0.4],
                           [x + 13, base]]))
    out = trunk + crown + flames
    if k:
        out += [(1, _move([[0, 8], [7, 0], [0, -8], [-7, 0], [0, 8]], dx=x, dy=y, turn=t))
                for x, y, t in ((-74, -40, 30), (70, -64, -20))]
    return out


def ice_cube(k: int = 0) -> list:
    """An ice cube in three-quarter view with a glint: 0 whole; 1 frozen hard, cracked down a face, frost at its
    foot."""
    k %= 2
    s = 62
    hexagon = [[0, s], [s * 0.87, s * 0.5], [s * 0.87, -s * 0.5], [0, -s], [-s * 0.87, -s * 0.5], [-s * 0.87, s * 0.5], [0, s]]
    inner = [[-s * 0.87, s * 0.5], [0, 0], [s * 0.87, s * 0.5]]
    out = [(0, _move(hexagon, dy=-10)), (0, _move(inner, dy=-10)), (0, [[0, -10], [0, -72]]),
           (1, [[-34, 26], [-20, 34]]), (1, [[-34, 8], [-38, 16]])]
    if k:
        out += [(1, [[18, 6], [30, -14], [24, -30], [40, -50]]), (1, [[-80, -88], [-40, -92], [0, -86], [40, -92], [80, -88]])]
    return out


def gold_bar(k: int = 0) -> list:
    """A bar of gold in perspective, its top face and its front: 0 one bar with a glint; 1 a stack of three,
    glinting."""
    k %= 2

    def ingot(dx: float, dy: float, w: float = 1.0) -> list:
        top = [[-46 * w, 14], [46 * w, 14], [34 * w, 34], [-34 * w, 34], [-46 * w, 14]]
        front = [[-46 * w, 14], [-56 * w, -20], [56 * w, -20], [46 * w, 14]]
        return [(0, _move(top, dx=dx, dy=dy)), (0, _move(front, dx=dx, dy=dy))]

    glint = lambda x, y, r: [(1, [[x - r, y], [x + r, y]]), (1, [[x, y - r], [x, y + r]])]
    if k == 0:
        return ingot(0, -10, 1.4) + glint(46, 60, 16)
    return ingot(-46, -56, 0.82) + ingot(46, -56, 0.82) + ingot(0, -2, 0.82) + glint(56, 52, 14) + glint(-62, 2, 10)


PICTURES = {
    "trampoline": icons.Icon(trampoline, 4, {11: 120}, "a figure on a trampoline: crouched as the bed gives, sprung up, flipping over at the top, floating; a sway"),
    "burning_tree": icons.Icon(burning_tree, 2, {11: 140}, "a tree with flames licking out of its crown, then tall flames and burning leaves falling; a warp"),
    "ice_cube": icons.Icon(ice_cube, 2, {6: 140, 11: 40}, "an ice cube with a glint, then cracked with frost at its foot; turn it slowly"),
    "gold_bar": icons.Icon(gold_bar, 2, {8: 160}, "a bar of gold glinting, then a stack of three; turn it like a coin"),
}
icons.add(PICTURES, {"trampoline": (3, {"party", "jump", "dream", "play", "story"}),
                     "burning_tree": (3, {"fire", "nature", "story"}),
                     "ice_cube": (2, {"cold", "drink", "story"}),
                     "gold_bar": (2, {"money", "gold", "luxury"})})
MINE = tuple(PICTURES)


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"bed": "person", "snooze": "spiral", "constellation": "sparkles", "storm_cloud": "bolt",
            "flame": "sun", "candle": "sun", "heart_arrow": "heart", "bonfire": "sun", "swimmer": "wave",
            "air_bubbles": "wave", "palm_sunset": "sun", "house": "room", "torch": "sun", "jigsaw_heart": "heart",
            "eclipse": "sun", "cloud_house": "room", "sunset": "sun", "wings": "sparkle", "spirit": "person",
            "balloon": "sparkle", "moon": "sparkle"}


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


def haze_drops(slug: str = "trampoline") -> tuple[int, ...]:
    """The drop phrases that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the phrase's bar), one chance in three."""
    return tuple(n for n in DROP_PHRASES if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop phrase's sweep goes if it rolls one: (bar, beat, look, its colours).
SWEEPS = {34: (39, 2, "haze:sunburst_breathe", ("red", "yellow")),
          42: (45, 2, "haze:triangle_corridor", ("yellow", "red")),
          86: (91, 2, "haze:tunnel", SIX),
          94: (98, 2, "haze:helix_storm", SIX)}

# The climb through the haze, bars 26-33: (bar, beat, look, what it does, its colours). No picture.
HAZE_SECTION = (
    (26, 0, "haze:light_sheet_sweep", "a sheet of light sweeping the room", ("purple", "white")),
    (27, 0, "haze:ladder_climb", "a ladder of beams climbing", ("white", "purple")),
    (28, 0, "haze:ceiling_and_floor", "beams bouncing between the ceiling and the floor", ("purple", "white")),
    (29, 0, "haze:corkscrew", "a corkscrew of light turning", ("white", "purple")),
    (30, 0, "haze:breathing_cone", "a cone of light breathing", ("purple", "white")),
    (31, 0, "haze:scanning_wall", "a wall of light scanning", ("white", "purple")),
    (32, 0, "haze:beam_vortex", "a vortex of beams", ("purple", "white")),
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


def word(text: str, color: str, budget: int, height: float = 150, width: float = 320, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word in one colour, in the serif if it reads in the points there are (else the plain font)."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    if len(text) < 3 or not motion.readable(text, font, budget):
        font = PLAIN
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def fits(text: str, budget: int) -> bool:
    """True if the word can be written readably in `budget` points (in the serif, or else the plain font)."""
    return motion.readable(text, FONT, budget) or motion.readable(text, PLAIN, budget)


def face(text: str, budget: int) -> str:
    """The font a word goes up in: the serif when it reads in `budget` points, else the plain one."""
    return FONT if len(text) >= 3 and motion.readable(text, FONT, budget) else PLAIN


# --- the signature: a bed of light on the floor, beams springing up from it -------------------------------------

def bed(colours: tuple, top: float = -235) -> list[list[int]]:
    """A trampoline of light across the floor under a word: a bed sagging between two frame posts, and from each
    post a pair of beams springing up along the side walls. Every point is below `top` or out beyond x = 290,
    so nothing crosses the letters (no wider than WORD_WIDTH either side, plus the sway)."""
    a, b = colours[0], colours[-1]
    out = motion.segs([((-300, top - 50), (-150, top - 80)), ((-150, top - 80), (0, top - 92)), ((0, top - 92), (150, top - 80)),
                       ((150, top - 80), (300, top - 50))], a)
    for sx in (-1, 1):
        out += motion.segs([((sx * 300, top - 50), (sx * 300, -335))], a)
        out += motion.segs([((sx * 300, top - 50), (sx * 335, top + 120)), ((sx * 300, top - 50), (sx * 292, top + 220))], b)
    return out


def springs(rays: int, colours: tuple, y0: float = -195, spread: float = 62) -> list[list[int]]:
    """THE MOTIF's light: `rays` beams springing up from the trampoline's two ends (half each side), fanning out
    and up to the wall's edge, away from the figure in the middle; the colours take turns."""
    out, half = [], max(1, rays // 2)
    for i in range(half):
        a = math.radians(90 + 12 + spread * (i + 0.5) / half)          # from just off upright out towards the side
        dx, dy = math.cos(a), math.sin(a)
        for sx in (-1, 1):
            x0 = sx * 215
            t = min((335 - abs(x0)) / max(abs(dx), 1e-6), (335 - y0) / dy)
            out += motion.segs([((x0, y0), (x0 + sx * abs(dx) * t, y0 + dy * t))],
                               colours[(2 * i + (sx < 0)) % len(colours)])
    return out


def the_jump(k: int, rays: int, colours: tuple, size: float = 270, knot: bool = False, sun: bool = False) -> list[list[int]]:
    """THE MOTIF: the jumper on the trampoline (step k: crouched, sprung, flipping, floating) with `rays` beams
    springing up from its frame's ends; the A-Knot for a sun over it, or the sun itself, when it has earned it."""
    each = colours == SIX
    figure = P("trampoline", k, colours if not each else ("white", "yellow"), size, y=-30)
    out = figure + springs(rays, colours)
    if knot:
        mark = brand.knot("white", size=120, budget=34)
        out += art.shift(mark, dy=255 - (max(p[1] for p in mark) + min(p[1] for p in mark)) / 2)
    if sun:
        out += P("sun", 1, ("yellow", "white"), 62, y=262)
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

    def lit(self, n: float, label: str, specs, beats: float = 4, beat: float = 0, colors: tuple | None = None,
            slip: float = 1.0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not. specs:
        a beam pattern (motion's), or the id of a library look (a seq:, reel: or prog: list, or a drawn look).
        A pattern that cannot be sent in time on its beat slips half a beat at a time, by up to `slip` beats (a
        list after a frame needs about three beats: the frame's moment, then the list's own sending)."""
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
        copy in the show's serif, one colour) over a bed of light on the floor, swaying hard; or, with no lyrics
        page, a word that stays off the wall or no room for a readable word, the pictures alone, bigger, over the
        bed. spot: the pictures alone, big, turning about their upright over the bed (a line that gives its moment
        to the picture rather than a word). pictures: [(name, step, colours, size, x, y)]."""
        n, beat = self.onset(role)
        room = self.room(bar(n, beat) - SLACK)
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        hue = pictures[0][2]

        def drawn(scale: float, lift: float) -> list[list[int]]:
            return [q for name, k, cols, size, x, y in pictures
                    for q in P(name, k, cols, size * scale, x=x * scale, y=y * lift, each=cols == SIX)]

        under = bed(SIX[:3] if hue == SIX else (colour if colour != "white" else hue[0], hue[-1]))
        if spot:
            return self.pic(n, beat, f"{what}: {how}, turning over a bed of light", drawn(2.4, 0.1) + under,
                            {8: SPIN, 11: 60}, role=role, names=names)
        sway = {5: WORD_PULSE, **motion_, 11: max(motion_.get(11, 0), WORD_FANS)}     # steady() drops the pulse on a short-lived frame
        said = self.key(role, index) if index is not None else None
        if said:
            pic = drawn(1.75, 0.85)
            budget = min(room - len(pic) - len(under), 100)
            if fits(said, budget):
                font = face(said, budget)
                letters = word(said, colour, budget, 120, WORD_WIDTH, y=-110, font=font)
                return self.pic(n, beat, f"{what}: the line's word ({font}) {how}", pic + letters + under, sway,
                                role=role, text=said, names=names)
        return self.pic(n, beat, f"{what}: {how}", drawn(1.8, 0.2) + under, sway, role=role, names=names)

    def scene(self, n: float, beat: float, what: str, pictures, colours: tuple, motion_: dict | None = None) -> show.Cue | None:
        """A picture between the lines (no word): big, over a bed of light."""
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        points = [q for name, k, cols, size, x, y in pictures for q in P(name, k, cols, size, x=x, y=y, each=cols == SIX)]
        return self.pic(n, beat, what, points + bed(colours), motion_ or {11: 160}, names=names)


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone.

def _p(name, k, cols, size=80, x=0, y=150):
    return (name, k, cols, size, x, y)


VERSE1 = (
    ("a0", -1, [_p("bed", 0, ("blue", "cyan"))], "cyan", {11: 140}, "asleep under the blanket, dreaming"),
    ("a2", 0, [_p("trampoline", 2, ("cyan", "white"))], "white", {11: 150}, "the jumper flipping over at the top"),
    ("a3", 4, [_p("trampoline", 3, ("blue", "cyan"))], "cyan", {11: 150}, "the jumper floating, arms and legs out"),
    ("a4", -1, [_p("constellation", 0, ("purple", "white"))], "white", {11: 150}, "the stars, looked up at"),
    ("a5", -1, [_p("storm_cloud", 1, ("red", "purple"))], "red", {11: 170}, "the sky splitting: a storm cloud and its bolt"),
    ("a6", 0, [_p("burning_tree", 0, ("yellow", "red"))], "yellow", {11: 160}, "a tree catching fire"),
    ("a7", None, [_p("burning_tree", 1, ("red", "yellow"))], "white", {11: 170}, "the tree ablaze, burning leaves falling"),
)
VERSE2 = (
    ("c0", -1, [_p("snooze", 2, ("blue", "white"))], "white", {11: 140}, "dreaming again: three Zs rising"),
    ("c1", -1, [_p("wave", 1, ("cyan", "blue"), 70, x=-10), _p("sun", 0, ("cyan", "white"), 30, x=70, y=235)], "cyan",
     {11: 150}, "a wave rolling in the summer sun"),
    ("c2", 3, [_p("swimmer", 0, ("blue", "cyan"))], "white", {11: 150}, "a diver going into the water"),
    ("c3", None, [_p("swimmer", 1, ("cyan", "white"))], "white", {11: 160}, "deep down in a trail of bubbles"),
    ("c4", -1, [_p("ice_cube", 0, ("white", "cyan"))], "cyan", {11: 150}, "an ice cube"),
    ("c5", None, [_p("palm_sunset", 1, ("cyan", "white"))], "white", {11: 160}, "a palm and the sun up over the sea (paradise)"),
    ("c6", 3, [_p("gold_bar", 0, ("yellow", "white"))], "yellow", {11: 160}, "a bar of gold glinting"),
    ("c7", -1, [_p("house", 1, ("yellow", "white"))], "white", {11: 150}, "home: a house lit, a heart in its window"),
)
# The hook, four times, never the same: (fire, love, a dream, being loved) in new pictures and colours each time.
HOOK = (
    ("b0", -1, [_p("flame", 1, ("red", "yellow"))], "yellow", {11: 170}, "a flame licking up"),
    ("b1", -1, [_p("heart", 1, ("red", "white"))], "red", {11: 170}, "a heart beating"),
    ("b2", 2, [_p("candle", 0, ("yellow", "red"))], "white", {11: 160}, "a candle, its flame leaning"),
    ("b3", None, [_p("heart_arrow", 1, ("red", "yellow"))], "white", {11: 180}, "a heart shot through by cupid's arrow"),
    ("d0", -1, [_p("torch", 1, ("yellow", "purple"))], "yellow", {11: 170}, "a torch held high"),
    ("d1", -1, [_p("jigsaw_heart", 1, ("purple", "yellow"))], "purple", {11: 170}, "a heart made whole, two halves meeting"),
    ("d2", None, [_p("eclipse", 2, ("yellow", "purple"))], "white", {11: 170}, "an eclipse: a ring of fire round the dark"),
    ("d3", -1, [_p("constellation", 2, ("purple", "yellow"))], "yellow", {11: 170}, "the stars joined into a heart, a star shooting"),
    ("e0", -1, [_p("bonfire", 0, ("white", "blue"))], "white", {11: 140}, "embers on crossed logs, burning low"),
    ("e1", -1, [_p("cloud_house", 1, ("blue", "white"))], "blue", {11: 140}, "a house on a cloud, a heart in its window"),
    ("e2", 2, [_p("sunset", 3, ("white", "blue"))], "white", {11: 140}, "the sun gone down, two stars out"),
    ("e3", -1, [_p("wings", 0, ("white", "blue"))], "blue", {11: 150}, "a halo over wings"),
    ("g0", -1, [_p("sun", 1, ("yellow", "red"))], "yellow", {11: 160}, "the sun blazing"),
    ("g1", -1, [_p("heart", 0, ("yellow", "white"))], "red", {11: 160}, "a heart in gold"),
    ("g2", 2, [_p("spirit", 2, ("white", "yellow"))], "yellow", {11: 160}, "a spirit rising, arms up"),
    ("g3", -1, [_p("palm_sunset", 0, ("yellow", "red"))], "white", {11: 160}, "the sunrise over the sea"),
)
# The chant over drop 2: notes and the word, in every colour.
CHANT = (
    ("f0", 0, [_p("note", 0, SIX)], "yellow", {11: 180}, "two notes"),
    ("f1", 0, [_p("note", 1, SIX)], "cyan", {11: 180}, "a note tipping"),
    ("f2", 0, [_p("sparkles", 0, SIX)], "green", {11: 180}, "three sparkles"),
    ("f3", 0, [_p("balloon", 2, SIX)], "white", {11: 180}, "three balloons floating away"),
)
SPOTS = {"a7", "b3", "c3", "c5", "d2", "f0", "f2", "f3"}         # lines that give their moment to the picture
LINES = {row[0]: row for row in VERSE1 + VERSE2 + HOOK + CHANT}


def sing(s: Score, role: str, section: str) -> show.Cue | None:
    """A sung line from LINES: its picture and its word."""
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, spot=role in SPOTS)


# --- the song ---------------------------------------------------------------------------------------------------

def title_card(colour: str, beams: tuple, budget: int = 100, y: float = 40) -> list[list[int]]:
    """The title in the plain face over a bed of light."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(colour, colour)
    return art.shift(motion.lettering(TITLE_WORD, PLAIN, scheme, 120, budget=budget, width=330), dy=y) + bed(beams)


def _intro(s: Score) -> None:
    """Bars 0-1: blue and white: THE MOTIF small (crouched, four rays), the title in lights."""
    s.pic(0, 0, "Intro: THE MOTIF, small: the jumper crouched on the trampoline, four blue rays springing up",
          the_jump(0, 4, ("blue", "white"), 250), {8: COIN, 11: 160}, names=("trampoline",))
    s.pic(1, 0, f"Intro: the title, '{TITLE_WORD}', white ({PLAIN})", title_card("white", ("blue", "white")),
          {11: WORD_FANS}, text=TITLE_WORD)


def _verse1(s: Score) -> None:
    """Bars 2-17: the couplets, a picture and a word on every line; beams and line figures turning between them,
    cyan and blue, then purple and red as the sky bursts, then red and gold for the fire. At this tempo a list
    goes up two or three beats after a word (the word has had its moment), and the next word needs the bar after."""
    m = motion
    sing(s, "a0", "Verse 1")
    s.pic(2, 3.25, "Verse 1: THE MOTIF on the title line: the jumper sprung up, eight cyan rays",
          the_jump(1, 8, ("cyan", "white"), 260), {8: TURN, 11: 150}, role="a1", names=("trampoline",))
    s.lit(3, "Verse 1: beams springing up a ladder, cyan and blue", busy(m.ladder(CYAN, BLUE, 0), "twist")[:8], 4, beat=2)
    s.look(4, 1.5, "geo:spirograph_5_2", "Verse 1: a spirograph looping, cyan and blue", colors=("cyan", "blue"))
    s.lit(5, "Verse 1: rails of beams racing, blue and cyan", m.strobe(busy(m.rails(BLUE, CYAN, 0), "twist")[:8]), 4, beat=0.5)
    sing(s, "a2", "Verse 1")
    sing(s, "a3", "Verse 1")
    s.lit(7, "Verse 1: a fan thrown up and over, cyan and blue", busy(m.fan_scan(CYAN, BLUE, 0))[:12], 4, beat=1.5)
    s.lit(8, "Verse 1: a cross turning into a star, blue and purple", "seq:cross_to_star", 4, beat=1, colors=("blue", "purple"))
    sing(s, "a4", "Verse 1")
    sing(s, "a5", "Verse 1")
    s.lit(10, "Verse 1: the sky bursting: fireworks, purple and red", "seq:firework", 4, beat=3, colors=("purple", "red"))
    s.look(11, 2.5, "geo:atom", "Verse 1: an atom spinning, purple and red", colors=("purple", "red"))
    s.lit(12, "Verse 1: gates rushing in, red and purple", m.strobe(busy(m.gate_rush(RED, VIOLET, 0), "twist")[:8]), 4, beat=1.5)
    s.lit(13, "Verse 1: a star morphing, red and purple", "seq:star_morph", 4, beat=0.5, colors=("red", "purple"))
    sing(s, "a6", "Verse 1")
    s.lit(15, "Verse 1: the fire crackling, red and gold", "seq:crackle", 4, beat=0, colors=("red", "yellow"))
    sing(s, "a7", "Verse 1")
    s.lit(16, "Verse 1: flames of beams leaping, gold and red", m.strobe(busy(m.star_chase(GOLD, RED, 0), "twist")[:8]), 4, beat=2.5)
    s.lit(17, "Verse 1: rings rushing out, red and gold", busy(m.tunnel(RED, GOLD, 0), "twist")[:8], 4, beat=0.5)


def _hook1(s: Score) -> None:
    """Bars 18-25: the hook, red and gold: a flame, a heart beating, a candle, a heart shot through; beams between."""
    m = motion
    sing(s, "b0", "The hook")
    s.lit(19, "The hook: petals of fire opening, red and gold", m.strobe(busy(m.bloom(RED, GOLD, 0), "twist")[:12]), 4, beat=0)
    sing(s, "b1", "The hook")
    s.lit(21, "The hook: orbits of fire, gold and red", busy(m.orbit(GOLD, RED, 0), "twist")[:8], 4, beat=0)
    sing(s, "b2", "The hook")
    s.lit(23, "The hook: scissors of light, red and gold", m.strobe(busy(m.scissor(RED, GOLD, 0), "twist")[:8]), 4, beat=0)
    sing(s, "b3", "The hook")
    s.lit(24, "The hook: pinwheels of beams, red and gold", m.strobe(busy(m.pinwheel(RED, GOLD, 0), "twist")[:12]), 4, beat=2.5)
    s.lit(25, "The hook: a volley of gold beams, red and gold", "seq:volley_gold", 4, beat=0.5, colors=("yellow", "red"))


def _climb(s: Score) -> None:
    """Bars 26-33: the climb, purple and white: no picture for eight bars, only beams in the air, a new one on
    every bar; a riser into the bar with no beat."""
    for n, beat, look_id, what, hue in HAZE_SECTION:
        s.look(n, beat, look_id, f"The climb: {what}", 4, colors=hue)
    s.rise(33, "Riser: the star strobing faster and faster, purple and white",
           lambda i: spec(motion.STAR8, color=(VIOLET, WHITE)[i % 2], rotate=200, zoom=225), 3, 0.25, 0.1)


def _drop1(s: Score) -> None:
    """Bars 34-49: red and gold: THE MOTIF lands (the flip, twelve rays); stars bursting, the A-Knot in a target,
    fireworks, the projector's own comet, a bonfire, a cube, a blaze, the A-Knot in a diamond; a new look every
    half bar to a bar."""
    m = motion
    s.hit(34, "DROP 1: THE MOTIF: the jumper flipping, twelve red and gold rays",
          the_jump(2, 12, ("red", "yellow"), 270), {8: COIN, 11: 170}, names=("trampoline",))
    s.lit(35, "Drop 1: stars chasing, red and gold", m.strobe(busy(m.star_chase(RED, GOLD, 1), "twist")[:12]), 4, beat=0)
    s.lit(35, "Drop 1: a burst of stars, red and gold", "reel:star_burst", 4, beat=2, colors=("red", "yellow"))
    s.look(36, 2, "logo:knot_target", "Drop 1: the A-Knot in a target", colors=("red", "yellow"))
    s.lit(37, "Drop 1: rails racing, red and gold", m.strobe(busy(m.rails(RED, GOLD, 1), "twist")[:12]), 4, beat=1)
    s.lit(37, "Drop 1: beams bursting like fireworks, gold and red", busy(m.burst((GOLD, RED), 1), "twist")[:8], 4, beat=3)
    s.look(38, 2, "prog:animation_a:23", "Drop 1: A COMET, the sky bursting (the projector's own)", 8)
    s.lit(40, "Drop 1: crosses clicking, red and gold", m.strobe(busy(m.cross_click(RED, GOLD, 1), "twist")[:12]), 4, beat=2)
    s.lit(41, "Drop 1: a kaleidoscope, red and gold", "seq:kaleidoscope", 4, beat=0, colors=("red", "yellow"))
    s.scene(41, 3, "Drop 1: a bonfire leaning, sparks", [("bonfire", 2, ("red", "yellow"), 200, 0, 30)], ("red", "yellow"))
    s.lit(42, "Drop 1: scissors of light, red and gold", m.strobe(busy(m.scissor(RED, GOLD, 1), "twist")[:12]), 4, beat=3)
    if 42 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[42]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(43, "Drop 1: a dense lattice, red and gold", "reel:lattice_dense", 4, beat=1, colors=("red", "yellow"))
    s.look(44, 0, "geo:cube", "Drop 1: a cube tumbling, gold and red", colors=("yellow", "red"))
    s.lit(45, "Drop 1: gates rushing, gold and red", m.strobe(busy(m.gate_rush(GOLD, RED, 1), "twist")[:12]), 4, beat=0)
    s.lit(45, "Drop 1: radial stars, red and gold", "reel:radial_star", 4, beat=2, colors=("red", "yellow"))
    s.scene(46, 1, "Drop 1: a blaze of three flames", [("flame", 3, ("yellow", "red"), 200, 0, 30)], ("yellow", "red"))
    s.lit(47, "Drop 1: petals opening, strobing, red and gold", m.strobe(busy(m.bloom(RED, GOLD, 1), "twist")[:12]), 4, beat=1)
    s.lit(47, "Drop 1: the star strobing, gold and red", m.strobe(busy(m.star_strobe(GOLD, RED, 1), "twist")[:8]), 4, beat=3)
    s.look(48, 2, "logo:knot_diamond", "Drop 1: the A-Knot in a diamond", colors=("yellow", "red"))
    s.lit(49, "Drop 1: rings rushing out as the beat goes, red and gold", busy(m.tunnel(RED, GOLD, 1), "twist")[:12], 4, beat=2)


def _breath(s: Score) -> None:
    """Bars 50-53: blue and cyan: the projector's own leaves falling after the fire; the A-Knot drawing itself in;
    an iris of beams."""
    m = motion
    s.look(50, 0, "prog:animation_a:27", "The breath: LEAVES FALLING (the projector's own)", 8)
    s.pic(52, 0, "The breath: the A-Knot drawing itself in, over a bed of light",
          brand.knot_partial(0.7, "cyan") + bed(("blue", "cyan")), {11: 200}, names=("knot",))
    s.lit(52, "The breath: an iris opening and closing, cyan and blue", m.strobe(busy(m.iris(CYAN, BLUE, 0), "twist")[:8]), 4, beat=3)


def _verse2(s: Score) -> None:
    """Bars 54-69: the couplets again: water (blue and cyan), ice (cyan and white), gold (gold and white)."""
    m = motion
    sing(s, "c0", "Verse 2")
    sing(s, "c1", "Verse 2")
    s.look(55, 3.25, "geo:waves_storm", "Verse 2: the stream rising into a stormy sea, blue and cyan", colors=("blue", "cyan"))
    s.lit(56, "Verse 2: liquid beams rippling, cyan", busy(m.liquid(CYAN, 0), "twist")[:8], 4, beat=2.5)
    s.lit(57, "Verse 2: a fan scanning the water, cyan and blue", busy(m.fan_scan(CYAN, BLUE, 1))[:12], 4, beat=0.5)
    sing(s, "c2", "Verse 2")
    sing(s, "c3", "Verse 2")
    s.lit(59, "Verse 2: a tunnel falling away, blue and cyan", "seq:tunnel_fall", 4, beat=2.5, colors=("blue", "cyan"))
    s.lit(60, "Verse 2: rails of light running, cyan and blue", m.strobe(busy(m.rails(CYAN, BLUE, 0), "twist")[:8]), 4, beat=1)
    sing(s, "c4", "Verse 2")
    sing(s, "c5", "Verse 2")
    s.look(62, 3.25, "logo:knot_gradient", "Verse 2: the A-Knot in a gradient, ice", colors=("cyan", "white"))
    s.lit(63, "Verse 2: an iris closing, white and cyan", m.strobe(busy(m.iris(WHITE, CYAN, 0), "twist")[:8]), 4, beat=2.5)
    s.lit(64, "Verse 2: an octagon gate, white and cyan", "seq:octagon_gate", 4, beat=0.5, colors=("white", "cyan"))
    s.scene(65, 0, "Verse 2: the ice cracking, frost at its foot", [("ice_cube", 1, ("white", "cyan"), 200, 0, 30)],
            ("cyan", "white"), {6: 140, 11: 40})
    sing(s, "c6", "Verse 2")
    s.lit(67, "Verse 2: rails of gold racing, gold and white", m.strobe(busy(m.rails(GOLD, WHITE, 1), "twist")[:8]), 4, beat=0)
    sing(s, "c7", "Verse 2")
    s.lit(68, "Verse 2: a lighthouse turning, gold", "seq:lighthouse", 4, beat=3, colors=("yellow", "white"))


def _hook2(s: Score) -> None:
    """Bars 70-77: the hook again, gold and purple: a torch, a heart made whole, an eclipse, stars in a heart; the
    A-Knot in a hexagon."""
    m = motion
    sing(s, "d0", "The hook again")
    s.lit(70, "The hook again: pinwheels, gold and purple", m.strobe(busy(m.pinwheel(GOLD, VIOLET, 1), "twist")[:12]), 4, beat=2)
    s.lit(71, "The hook again: a polygon morphing, purple and gold", "seq:polygon_morph", 4, beat=0.5, colors=("purple", "yellow"))
    sing(s, "d1", "The hook again")
    s.lit(73, "The hook again: gates rushing, purple and gold", m.strobe(busy(m.gate_rush(VIOLET, GOLD, 1), "twist")[:8]), 4, beat=0)
    sing(s, "d2", "The hook again")
    s.lit(74, "The hook again: a curtain woven, purple and gold", busy(m.weave(VIOLET, GOLD, 1), "twist")[:12], 4, beat=3)
    sing(s, "d3", "The hook again")
    s.look(76, 3.5, "logo:knot_hexagon", "The hook again: the A-Knot in a hexagon", colors=("yellow", "purple"))


def _break(s: Score) -> None:
    """Bars 78-85: the break, white and blue, no drums: the hook sung over pads; beams turning slowly between the
    lines; a riser into the dark."""
    m = motion
    sing(s, "e0", "The break")
    s.lit(78, "The break: two beams turning slowly, white and blue", busy(m.twin(WHITE, BLUE, 0), "twist")[:8], 4, beat=3.5)
    sing(s, "e1", "The break")
    s.lit(80, "The break: orbits turning, white and blue", busy(m.orbit(WHITE, BLUE, 0), "twist")[:8], 4, beat=2.5)
    sing(s, "e2", "The break")
    s.lit(82, "The break: one beam sweeping the room, white", "reel:single_beam", 4, beat=2.5, colors=("white",))
    s.lit(83, "The break: petals opening, blue and white", busy(m.bloom(BLUE, WHITE, 0), "twist")[:12], 4, beat=0.5)
    sing(s, "e3", "The break")
    s.rise(84, "Riser: four beams strobing faster and faster, white and blue",
           lambda i: spec(motion.STAR4, color=(WHITE, BLUE)[i % 2], rotate=200, zoom=200), 4, 0.3, 0.1, beat=3.5)


def _peak(s: Score) -> None:
    """Bars 86-101: THE RAINBOW: THE MOTIF floating under the A-Knot's sun; the chant's notes and word; beams of
    every colour, the A-Knot in every colour, the jump, a haze sweep, the projector's own dove, balloons."""
    m, r = motion, motion.rainbow
    s.hit(86, "THE PEAK: THE MOTIF: the jumper floating under the A-Knot for a sun, twenty rays of every colour",
          the_jump(3, 20, SIX, 260, knot=True), {8: COIN, 11: 180}, names=("trampoline", "knot"))
    s.lit(86, "Rainbow: stars chasing and strobing in every colour", m.strobe(busy(r(m.star_chase, 1), "twist")[:12]), 4, beat=3.5)
    s.lit(87, "Rainbow: a rainbow cross turning", "reel:rainbow_cross", 4, beat=1.5)
    sing(s, "f0", "The peak")
    s.lit(88, "Rainbow: an iris of every colour, strobing", m.strobe(busy(r(m.iris, 1), "twist")[:12]), 4, beat=2.5)
    s.lit(89, "Rainbow: rings rushing out in every colour, strobing", m.strobe(busy(r(m.tunnel, 1), "twist")[:12]), 4, beat=0.5)
    s.lit(89, "Rainbow: scissors of every colour, strobing", m.strobe(busy(r(m.scissor, 1), "twist")[:12]), 4, beat=2.5)
    s.look(90, 1.5, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.lit(91, "Rainbow: gates rushing in every colour, strobing", m.strobe(busy(r(m.gate_rush, 1), "twist")[:12]), 4, beat=0.5)
    sing(s, "f1", "The peak")
    s.lit(92, "Rainbow: orbits of every colour", m.strobe(busy(r(m.orbit, 1), "twist")[:12]), 4, beat=3)
    s.lit(93, "Rainbow: petals opening in every colour, strobing", m.strobe(busy(r(m.bloom, 1), "twist")[:12]), 4, beat=1)
    if 86 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[86]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    s.scene(94, 0, "Rainbow: the jump, every colour", [("dancer", 3, SIX, 200, 0, 30)], SIX[:3])
    s.lit(94, "Rainbow: fans of every colour scanning, strobing", m.strobe(busy(r(m.fan_scan, 1), "twist")[:12]), 4, beat=3)
    sing(s, "f2", "The peak")
    s.lit(96, "Rainbow: a curtain woven in every colour, strobing", m.strobe(busy(r(m.weave, 1), "twist")[:12]), 4, beat=2)
    s.look(97, 1, "prog:animation_a:37", "The peak: A DOVE (the projector's own: love, floating)", 8)
    if 94 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[94]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    s.lit(99, "Rainbow: pinwheels of every colour", m.strobe(busy(r(m.pinwheel, 1), "twist")[:12]), 4, beat=1)
    sing(s, "f3", "The peak")
    s.lit(100, "Rainbow: rails of every colour, strobing", m.strobe(busy(r(m.rails, 1), "twist")[:12]), 4, beat=3.5)


def _end(s: Score) -> None:
    """Bars 102-111: gold, white and red: the hook a last time; THE END OF THE STORY: the jumper lands at last."""
    m = motion
    sing(s, "g0", "The end")
    s.lit(102, "The end: rays of gold breathing, gold and white", busy(m.star_strobe(GOLD, WHITE, 0), "twist")[:8], 4, beat=2.5)
    s.lit(103, "The end: a fan opening, gold and white", busy(m.fan_scan(GOLD, WHITE, 0))[:12], 4, beat=1)
    sing(s, "g1", "The end")
    s.look(105, 0.25, "logo:knot_roundel", "The end: the A-Knot in a roundel", colors=("yellow", "white"))
    sing(s, "g2", "The end")
    s.lit(107, "The end: a ladder of light climbing, gold and red", busy(m.ladder(GOLD, RED, 1), "twist")[:12], 4, beat=0)
    sing(s, "g3", "The end")
    s.lit(109, "The end: orbits turning, gold and white", busy(m.orbit(GOLD, WHITE, 1), "twist")[:8], 4, beat=0)
    s.pic(110, 0, "THE END OF THE STORY: the jumper lands at last, in gold, under the sun, twenty-four rays",
          the_jump(0, 24, ("yellow", "white"), 260, sun=True), {8: TURN, 11: 160}, role="g4", names=("trampoline", "sun"))
    s.lit(111, "The end: rails of gold racing, gold and red", m.strobe(busy(m.rails(GOLD, RED, 1), "twist")[:8]), 4, beat=0)


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _credits(s: Score) -> None:
    """Bars 112-117: the artists, each two bars over beams; the title on its own last sung line; dark as the song
    stops."""
    for i, (name, colour, fans) in enumerate(zip(CREDITS, ("yellow", "white"), (("white", "yellow"), ("yellow", "red")))):
        s.pic(112 + 2 * i, 0.25, f"Credit: '{name}', over fans of beams ({PLAIN})",
              word(name, colour, CREDIT_BUDGET, 170, 330, y=110, font=PLAIN) + credit_fans(fans), CREDIT_MOTION,
              text=name, least=0.5)
    s.pic(116, 0.25, f"The title: '{TITLE_WORD}' on its own last line, gold over a bed of light ({PLAIN})",
          art.shift(motion.lettering(TITLE_WORD, PLAIN, "gold", 130, budget=CREDIT_BUDGET, width=330), dy=110)
          + credit_fans(("white", "yellow")), CREDIT_MOTION, text=TITLE_WORD, role="g7", names=("title",), least=0.5)
    s.dark(bar(END), "end")


SCORE = (_intro, _verse1, _hook1, _climb, _drop1, _breath, _verse2, _hook2, _break, _peak, _end, _credits)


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
        print(sheet(arg or "previews/trampoline-icons.png"))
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
