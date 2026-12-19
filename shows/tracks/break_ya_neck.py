"""Break Ya Neck by MPH and IRAH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/break-ya-neck.mp3, which git ignores), and neither are its words
(a pasted lyrics page at music/break-ya-neck-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 134.999 BPM, the first downbeat at 0.025 s, so bar n starts at 0.025 + 1.7778 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts its first beat at 0.025 s, and the sub bass comes in exactly on its
beats 96, 168, 288 and 352 (bars 24, 42, 72 and 88, to within a frame) after a bar or two with no bass at all; the
bass then plays in 8-bar phrases, six bars on and two thinned (30-31, 38-39, 54-55, 78-79, 86-87, 94-95), which
puts the bar lines where these are. The 2-step snare sits on beats 2 and 4. The analysis agrees (135.0, 0.025). It
is not double or half time: the MC's lines take a bar each at this tempo.

THE SONG, as whole bars (a UK garage / two-step track with a dancehall MC: one four-line hook that keeps coming
round, a chant, a verse):

    bars   0-3    intro: the pad and the 2-step beat, filtered, nobody on the mic
    bars   4-19   the hook four times over, a line a bar (the first pass filtered, the drums in from bar 8)
    bars  20-23   the bass drops out; the MC's call into the drop (bar 22)
    bars  24-39   DROP 1: the hook twice, a line every two bars, over the lead's two-bar riff
    bars  40-41   the beat stops: the chant starts a cappella
    bars  42-55   DROP 2: the chant (a line a bar: the dance, the neck, jump, wild), then the hook twice
    bars  56-63   the breakdown: the intro's filtered pad again, the hook only as a far-off echo
    bars  64-71   the hook twice, building, the drums back in
    bars  72-87   DROP 3: the verse (eight lines a bar each: danger, the house, the bass, the face, the two-step,
                  the drop, the track, the rewind), then the hook twice
    bars  88-101  THE LAST DROP (the peak): no new words, the riff and the beat flat out
    bars 102-103  the last call and the song stops (184.9 s)

THE STORY the pictures tell. A night at the decks: the record goes on, the crowd breaks its neck to it, the DJ
pulls it up and rewinds it (the selector spinning the record back), a bad DJ is shown up by a two-step. So:
  * THE MOTIF is the record. In the intro the A-Knot draws itself in and becomes the label of a record that starts
    to turn. Every drop lands on it, bigger each time: one record in sixteen beams, green and pink (drop 1); two
    records side by side, a pair of decks, gold and red in sixteen beams (drop 2); the record seen double, red and
    white, rewinding (drop 3); at the peak the whole rainbow, the A-Knot for its label, in twenty beams. At the end
    the record slows and the arm lifts off it (the answer to the intro), and then the credits.
  * The hook comes round twelve times, and each of its four lines has its own picture whose step moves on every
    pass (`Score.hook`), so it never looks the same twice: the neck line a head nodding (tumbling forward on the
    projector's own axis, breaking right over by drop 2); the select line the record spinning BACKWARDS (the
    rewind: anticlockwise, the show's signature); the decks line a pair of decks; the two-step line two feet
    stepping across the wall. Which picture a line gets is read from its words at runtime (a hashed key word, so
    the words never sit in this file): if the page and the song disagree on the order, the picture still follows
    the words.
  * The neck word comes back on five passes and never looks the same twice (`the_word`): in green Cursive under a
    nodding head; pink in a ring of green rays; gold and bent over at an angle; white under a turning record; in
    every colour in a burst of rainbow beams at the peak.
  * The chant scored literally: a dancefloor (a cappella; the riser under its second line); drop 2 lands on two
    records and a figure jumping; shades (the badman); the projector's own dancer for two bars; the jump again in
    rays; a stopwatch. The verse: a warning sign; a door opening onto the house; a speaker throwing rings; a face
    that bends; feet stepping; a lightning bolt for the drop, with its word; shades; and the record rewinding.
  * The breakdown is the haze section: eight bars with no picture and no word, only beams in the haze, ice white
    and cyan, a new one every half bar (a harp carried across the room, a fan, a portal, searchlights, a corkscrew,
    a star turning back, three planes, the projector's own hexagon tunnel, a scanning wall, a gateway, the intro's
    cone breathing again, one sheet sweeping up into the rebuild).

ITS OWN LOOK, what sets it apart from the other songs: the lettering is Cursive, a hand no other show uses, always
one solid colour (plain Futural for long words and the credits; a colour a letter only at the peak), and words roll
up the wall instead of warping (cnf 10 keeps them the right way round); the palette is
garage lime and pink; the signature is the REWIND: the select line's record and the drop-3 record spin
anticlockwise, and the beams scratch (lists that throw their spin one way and back on the eighths, `scratch`).
  * the A-Knot in seven forms, never the same twice: drawing itself in (intro); the label of the record (intro and
    the peak, in every colour); printed twice out of register (drop 1); two marks scrolling past like two decks
    (drop 2); in a viewfinder (drop 3); in every colour (the peak); and in a ring over the artists' names;
  * the projector's own animations, full size: its dancer in the chant (drop 2) and its hexagon tunnel in the
    breakdown;
  * line looks from the library that recent songs did not lean on: a breathing cone, a gateway, a ladder of
    beams, a pendulum, a harp, nested squares, corner beams, a nine-point star, a moire, nested triangles (the intro
    and the build); squares dancing, volleys of shells, a star punching, a lissajous, a cube, a pentagram, a horizon
    grid, a gem (the drops); a portal, a corkscrew, searchlights, three planes, a scanning wall (the breakdown);
    fireworks, rainbow chases and shapes morphing (the peak); and this song's own drawn beams: a star of beams
    spinning backwards and a fan swinging from the floor;
  * HAZE: the breakdown is the haze section; each drop gets a haze sweep between its pictures on a 1-in-3 draw
    seeded by song and bar (`hazy`): this time the last drop.

COLOUR, a plan per section: cyan and white for the filtered intro; green and white as the drums come in, pink
creeping in from bar 16; green and pink for drop 1 (the garage colours); gold and red for drop 2 (the chant: the
heat); ice (white, cyan, a little green) for the breakdown, blue and cyan as it builds; red and white for drop 3
(danger); THE WHOLE RAINBOW only from bar 88 (PEAK).

CREDITS: MPH, then IRAH, each a bar and a beat under the A-Knot in a ring of rays, rising slowly up the wall, the
letters always the right way round, a star of beams spinning between them; then the title, two bars, breathing on
the size pulse (up long enough for it on the real laser) as the song stops.

Where the words go: the song is a dense mix and its vocal is hard to separate from the lead, so the lines are placed
from the structure and the clear calls rather than syllable by syllable: the analysis hears a voice start at bar 3,
beat 4 (the hook's first pass, a line a bar, filtered), a call at bar 22 and again before the breakdown and the last
drop (the same recorded shout at bars 39, 55 and 87, which matches the page's asides), and the chant and the verse
starting with the beat after a gap. Good to about a beat; the user's review notes settle the rest.
`.venv/bin/python -m shows.tracks.break_ya_neck --slots --no-words` prints where each line lands without printing it.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from dataclasses import replace
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE, busy, spec)

TITLE = "Break Ya Neck"
ARTIST = "MPH, IRAH"
CREDITS = ("MPH", "IRAH")
AUDIO = "music/break-ya-neck.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "break-ya-neck-lyrics.txt"
DURATION = 184.9

BPM = 134.999
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.025                    # the first downbeat: the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (4, "the hook, filtered"), (8, "the hook: the drums come in"), (20, "the bass drops out"),
    (24, "DROP 1: the hook"), (40, "the chant, a cappella"), (42, "DROP 2: the chant"), (48, "drop 2: the hook"),
    (56, "breakdown: the haze"), (64, "the hook, building"), (72, "DROP 3: the verse"), (80, "drop 3: the hook"),
    (88, "THE LAST DROP: RAINBOW"), (96, "the record stops"), (98, "credits")]
DROPS = (24, 42, 72, 88)                     # bars whose downbeat lands out of the dark
PEAK = 88                                    # the rainbow waits for this bar
BLACKOUT = 0.72
HAZE_ODDS = 1 / 3                            # each drop gets a haze sweep between its pictures on this chance
HAZE_BARS = (56, 64)                         # the haze section: beams in the haze, no picture


def hazy(drop: int) -> bool:
    """Whether drop `drop` (its bar) gets a haze sweep: a 1-in-3 draw, the same every build (seeded by song and bar)."""
    return random.Random(f"{TITLE}:{drop}").random() < HAZE_ODDS


WORD = "NECK"                                 # the hook's word, ours as much as the song's (it is in the title)
TITLE_WORDS = TITLE.upper()
OWN_WORDS = (WORD, TITLE_WORDS)               # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: not spelt out here). The hook's
# last line threatens the bad DJ: it gets feet stepping, never those words.
BLOCKED = {"53473588", "664d242a", "3fe56a0e"}

# The hook's four lines, told apart by their last word (md5, so the words are not in this file): the neck, the
# rewind, the decks, the two-step.
HOOK_KEYS = {"45fe7e55": 0, "99938282": 1, "236c8934": 2, "2764ca9d": 3}
NECK, REWIND, DECKS, STEP = range(4)

# Where the voice is: the page's blocks in its order, (prefix, lines, first bar, bars a line, beats sung).
BLOCKS = [("a", 16, 3.75, 1, 4.0), ("call", 1, 22.25, 1, 3.0), ("b", 8, 24, 2, 7.0), ("c", 8, 40, 1, 4.0),
          ("d", 8, 48, 1, 4.0), ("f", 8, 64, 1, 4.0), ("g", 8, 72, 1, 4.0), ("h", 8, 80, 1, 4.0), ("last", 1, 102.0, 1, 3.0)]
HOOKS = ("a", "b", "d", "f", "h")             # the blocks that are the hook
# The asides, in the page's order: after a line (its bar + beats), and the eight far-off echoes of the breakdown.
ASIDES = [("x0", 15.5), ("x1", 31.5), ("x2", 39.25), ("x3", 51.75), ("x4", 55.75)] + [(f"e{k}", 56 + k) for k in range(8)] + \
         [("x5", 67.75), ("x6", 83.75), ("x7", 87.75), ("x8", 103.0)]


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 2' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _roles(prefix: str, count: int) -> list[str]:
    return [prefix] if count == 1 else [f"{prefix}{k}" for k in range(count)]


def _slots() -> list[Slot]:
    """Every vocal phrase in the order of the lyrics page (no section headers: its sung lines are dealt out in order
    to these line slots, its bracketed asides to the ad-lib slots)."""
    part, out = ("song", 0), []
    for prefix, count, first, step, sung in BLOCKS:
        for k, role in enumerate(_roles(prefix, count)):
            out.append(Slot(first + step * k, sung, "line", part, role=role))
    return out + [Slot(b, 1, "adlib", part, role=role) for role, b in ASIDES]


def lyrics_source() -> str:
    """The pasted lyrics page at music/break-ya-neck-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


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


def _hash(word: str) -> str:
    return hashlib.md5(word.lower().encode()).hexdigest()[:8]


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or _hash(w) in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


def key_pair(text: str | None) -> str | None:
    """The line's last two words, clean, or None if either is not fit for the wall."""
    a, b = key_word(text, -2), key_word(text, -1)
    return f"{a} {b}" if a and b else None


def hook_kind(role: str, text: str | None) -> int | None:
    """Which of the hook's four lines this is (NECK, REWIND, DECKS, STEP): read from its last word when the page has
    given it words, else from its place in its block; None for a line that is not the hook."""
    if text:
        last = re.sub(r"[^a-z0-9]", "", (text.split() or [""])[-1].lower())
        kind = HOOK_KEYS.get(_hash(last)) if last else None
        if kind is not None:
            return kind
        if role.rstrip("0123456789") in HOOKS:
            return None                       # the page put something else here: it gets a picture of its own
    if role.rstrip("0123456789") in HOOKS:
        return int(role.lstrip("abdfh")) % 4
    return None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _move, _all = icons._arc, icons._move, icons._all


def record(k: int = 0) -> list:
    """A vinyl record: 0 the disc, its label and two glints in the grooves; 1 with the tonearm down on it; 2 the
    glints moved on (it is turning); 3 with an arrow running round it backwards (the rewind); 4 the arm lifted off."""
    k %= 5
    turn = (0, 0, 50, 0, 90)[k]
    out = [(0, _arc(0, 0, 92, 92, 0, 360, 16)), (1, _arc(0, 0, 27, 27, 0, 360, 8)),
           (0, _arc(0, 0, 64, 64, 20 + turn, 120 + turn, 4)), (0, _arc(0, 0, 64, 64, 200 + turn, 300 + turn, 4)),
           (1, [[-3, 0], [3, 0]])]
    if k in (1, 2):
        out.append((1, [[96, 92], [92, 36], [58, 8], [50, 14]]))
    if k == 4:
        out.append((1, [[96, 92], [100, 40], [104, 6], [96, 2]]))
    if k == 3:
        a = math.radians(300)
        head = [102 * math.cos(a), 102 * math.sin(a)]
        out += [(1, _arc(0, 0, 102, 102, 30, 300, 9)),
                (1, [[head[0] - 14, head[1] + 22], head, [head[0] + 24, head[1] + 8]])]
    return out


def decks(k: int = 0) -> list:
    """A pair of decks and a mixer: the plinth, two platters with their labels and arms, and two faders. 0 the
    faders down; 1 the left one up and the crossfader over; 2 the right one up and the crossfader back."""
    k %= 3
    out = [(0, [[-100, -46], [100, -46], [100, 46], [-100, 46], [-100, -46]])]
    for x in (-60, 60):
        out += [(0, _arc(x, 0, 34, 34, 0, 360, 10)), (1, _arc(x, 0, 9, 9, 0, 360, 4)),
                (1, [[x + 34, 40], [x + 30, 10], [x + 16, -4]])]
    out.append((0, [[-16, -38], [16, -38], [16, 38], [-16, 38], [-16, -38]]))
    left, right, cross = ((-22, -22, 0), (20, -22, -8), (-22, 20, 8))[k]
    out += [(1, [[-12, left], [-4, left]]), (1, [[4, right], [12, right]]), (1, [[cross - 5, -30], [cross + 5, -30]])]
    return out


def head_nod(k: int = 0) -> list:
    """A head and shoulders from the side, nodding to the beat: 0 upright; 1 the head thrown forward; 2 thrown back;
    3 snapped right down (the neck 'broken'), with marks of the jolt."""
    k %= 4
    angle = (0, -30, 16, -48)[k]
    face = [[-24, 4], [-36, 34], [-26, 64], [2, 80], [28, 68], [36, 48], [46, 36], [36, 30], [38, 20], [30, 10], [14, 4], [12, 0]]
    turn = lambda s: _move([[x + 7, y + 22] for x, y in s], turn=angle, dx=-7, dy=-22)
    back, front = turn([[-24, 4]])[0], turn([[12, 0]])[0]
    out = [(0, turn(face)), (0, [back, [-26, -24]]), (0, [front, [10, -22]]), (1, turn([[22, 48], [26, 48]])),
           (0, [[-96, -96], [-74, -50], [-26, -24], [10, -22], [52, -40], [86, -96]])]
    if k in (1, 3):
        out += [(1, _arc(-7, -22, 118, 118, 70, 110, 3)), (1, _arc(-7, -22, 134, 134, 78, 102, 2))]
    if k == 2:
        out.append((1, _arc(-7, -22, 118, 118, 100, 140, 3)))
    return out


def _sole(x: float, y: float, mirror: bool = False) -> list:
    s = [[0, 44], [14, 38], [18, 14], [10, -6], [13, -28], [6, -44], [-6, -44], [-13, -28], [-10, -6], [-18, 14], [-14, 38], [0, 44]]
    return [[(-px if mirror else px) + x, py + y] for px, py in s]


def footsteps(k: int = 0) -> list:
    """Two footprints doing the two-step: 0 the left foot forward; 1 the right forward; 2 the feet apart, a side
    step, with marks where they moved; 3 the left kicked up on its toe."""
    k %= 4
    left, right = ((-34, 30), (-34, -30), (-56, 0), (-34, 40))[k], ((34, -30), (34, 30), (56, 0), (34, -20))[k]
    out = [(0, _sole(*left)), (1, _sole(*right, mirror=True))]
    if k == 2:
        out += [(1, [[-90, 30], [-110, 30]]), (1, [[-90, -10], [-110, -10]]), (1, [[90, 30], [110, 30]]), (1, [[90, -10], [110, -10]])]
    elif k == 3:
        out += [(1, [[-60, 90], [-34, 98], [-8, 90]])]
    else:
        fwd = left if k == 0 else right
        out += [(1, [[fwd[0] - 10, fwd[1] - 58], [fwd[0] - 10, fwd[1] - 76]]), (1, [[fwd[0] + 10, fwd[1] - 58], [fwd[0] + 10, fwd[1] - 76]])]
    return out


def headphones(k: int = 0) -> list:
    """A pair of DJ headphones: 0 on their band; 1 with the sound coming out of both cups."""
    out = [(0, _arc(0, 0, 76, 84, 160, 20, 8)),
           (0, [[-86, 24], [-60, 24], [-56, -10], [-60, -44], [-86, -44], [-92, -10], [-86, 24]]),
           (0, [[86, 24], [60, 24], [56, -10], [60, -44], [86, -44], [92, -10], [86, 24]])]
    if k % 2:
        out += [(1, _arc(-74, -10, r, r, 140, 220, 3)) for r in (34, 52)] + [(1, _arc(74, -10, r, r, -40, 40, 3)) for r in (34, 52)]
    return out


def warning(k: int = 0) -> list:
    """A warning sign, a triangle with an exclamation mark: 0 the sign; 1 flashing, a second triangle round it."""
    tri = lambda r: [[0, r], [r * 0.95, -r * 0.62], [-r * 0.95, -r * 0.62], [0, r]]
    out = [(0, tri(80)), (1, [[0, 42], [0, -22]]), (1, [[-5, -38], [5, -38], [5, -46], [-5, -46], [-5, -38]])]
    if k % 2:
        out.append((1, tri(104)))
    return out


PICTURES = {
    "record": icons.Icon(record, 5, {6: 165}, "a vinyl record with a label: the arm drops on, it turns, an arrow runs round it "
                                               "backwards (the rewind), the arm lifts off; spins"),
    "decks": icons.Icon(decks, 3, {8: 160}, "a pair of DJ decks and a mixer, the faders moving each step; turns like a coin"),
    "head_nod": icons.Icon(head_nod, 4, {7: 160}, "a head nodding to the beat: upright, thrown forward, thrown back, snapped "
                                                  "right down; tumbles forward on the projector's own axis"),
    "footsteps": icons.Icon(footsteps, 4, {9: 150}, "two footprints doing the two-step: left, right, a side step, a kick; "
                                                    "step them across the wall"),
    "headphones": icons.Icon(headphones, 2, {11: 60}, "a pair of DJ headphones, then sound coming out of both cups"),
    "warning": icons.Icon(warning, 2, {11: 80}, "a warning triangle with an exclamation mark, then flashing"),
}
icons.add(PICTURES, {"record": (3, {"music", "party", "dj"}), "decks": (3, {"music", "party", "dj"}),
                     "head_nod": (3, {"music", "party", "dance"}), "footsteps": (3, {"dance", "party"}),
                     "headphones": (2, {"music", "dj"}), "warning": (2, {"story", "danger"})})

# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"sunglasses": "eyes", "megaphone": "speaker", "repeat": "spiral"}
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        name = BORROWED[name]
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (the peak only)."""
    return P(name, k, SIX, size, each=True, **how)


FONT = "Cursive"                              # this song's hand: no other show letters in it; always one colour


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, with whatever points there is room for (long words fall back to the plain hand)."""
    if font == FONT and len(text.replace(" ", "")) > 5:
        font = "Futural"
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def knot(colors: tuple = ("white",)) -> list:
    """The A-Knot mark itself (logo:knot), as points."""
    from .. import library
    return next(st for st in library.get("logo:knot").steps(grid=G, colors=colors) if st.points).points


def labelled(k: int, colors: tuple, size: float = 250, mark: str = "white", each: bool = False) -> list[list[int]]:
    """The record with the A-Knot for its label (the mark is drawn small inside the label ring)."""
    disc = P("record", k, colors, size, each=each) if not each else R("record", k, size)
    return disc + art.shift(knot((mark,)), scale=0.17 * size / 250)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 13                                   # points: a tenth of a second spare on every frame's send


class Score(motion.Score):
    """The cue list being written (motion.Score), plus Famous's four moves: every picture is ONE frame, whole on its
    moment (`pic`), thinned to the room the wire has since the cue before; beams (`lit`) and risers (`rise`) only
    if they can be sent in time; a drop's downbeat (`hit`) out of a blackout cue, or a frame dark first when there
    is no room for one. Anything left out for want of time is noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.seen: dict[int, int] = {}            # how often each hook line has been drawn (its picture's next step)

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[int, float]:
        """(bar, beat) of a phrase's measured onset, plus `beats`."""
        b = self.slots[role].bar
        n = math.floor(b + 1e-9)
        return n, (b - n) * 4 + beats

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        at = bar(n, beat)
        room = max(0, self.room(at) - SLACK)      # a tenth of a second of slack on every send
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = motion.shape_fit(points, room)       # drops the points that matter least, so letters stay letters
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def look(self, n: float, beat: float, look_id: str, what: str, beats: float = 4.0, role: str | None = None,
             motion_: dict | None = None, names: tuple = (), **how) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat for `beats`: a Program list (a seq:,
        reel: or prog: look) only if it can be sent in time, a drawn frame (logo:, haze:, geo:) through `pic`, so
        it is thinned to the room like any picture. The cue carries the look's id as `look`."""
        from .. import library
        step = next(st for st in library.get(look_id).steps(grid=G, beats=beats, **how) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, step.points, motion_ or step.motion, role=role, names=names)
        else:
            scenes, last = step.scenes, self.last(at)
            while True:            # too long to send in time: every other step, each held twice as long (as `fill`)
                cue = show.program(at, label, scenes)
                chained = last is not None and show.is_program(last)
                if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP:
                    break
                if len(scenes) <= 4:
                    self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                    return None
                scenes = [replace(a, seconds=min(25.5, round(a.seconds + (b.seconds if b else 0), 1)))
                          for a, b in zip(scenes[::2], scenes[1::2] + [None])]
            cue = self._add(cue, scenes=scenes, role=role, names=names)
        if cue is not None:
            cue.look = look_id
        return cue

    def run(self, n: float, label: str, specs, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat: `specs` a beam pattern (motion's), or (look id, colours[, motion]) for a library look."""
        if isinstance(specs, tuple) and specs[0] == "points":
            return self.pic(n, beat, label, specs[1], specs[2])
        if isinstance(specs, tuple) and isinstance(specs[0], str):
            return self.look(n, beat, specs[0], label, beats, motion_=specs[2] if len(specs) > 2 else None, colors=specs[1])
        return self.lit(n, label, specs, beats, beat)

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:                                       # dark lead inside the frame, keeping a tenth of a second spare
            points = motion.hard_fit(points, self.room(at) - 5)
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (self.room(at) - 5 - len(points)) / motion.WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def unit(self, role: str, first: tuple, beams: tuple | None, after: float = 2.0) -> None:
        """One sung line a bar long: `first` (what, points, motion, names[, text]) whole on its onset, then `beams`
        (label, a drawn look: (look id, colours[, motion]) or ("points", points, motion)) `after` beats later: a
        frame of light a bar apart from the next line's leaves that one room for a picture of about 45 points (a
        Program list would need two and a half beats after a frame, and leave the next picture no room at all)."""
        n, b = self.on(role)
        self.pic(n, b, first[0], first[1], first[2], role=role, names=first[3], text=first[4] if len(first) > 4 else None)
        if beams:
            start = b + after
            self.run(n + int(start // 4), beams[0], beams[1], 4 - after, beat=round(start % 4, 2))

    def dense(self, role: str, first: tuple, beams: tuple, more: tuple | None = None, second: tuple | None = None) -> None:
        """One sung line two bars long: ONE frame whole on its onset, then beams until the next line: `beams`
        (label, specs) 2.8 beats on, and `more` chained after it on the half; or `second`, a frame 3 beats on (the
        line's word), and then `beams` from 5.8 beats."""
        n, b = self.on(role)
        self.pic(n, b, first[0], first[1], first[2], role=role, names=first[3], text=first[4] if len(first) > 4 else None)
        start = b + 2.8
        if second:
            self.pic(n, b + 3, second[0], second[1], second[2], role=role, names=second[3], text=second[4] if len(second) > 4 else None)
            start = b + 5.8
        nb, bb = n + int(start // 4), round(start % 4, 1)
        self.run(nb, beams[0], beams[1], 2.6 if more else round(8 - (start - b), 1), beat=bb)
        if more:
            start += 2.6
            self.run(n + int(start // 4), more[0], more[1], 2.6, beat=round(start % 4, 1))

    def hook(self, role: str, hue: tuple, size: float = 210, with_rays: str | None = None, rays: int = 8,
             said: str | None = None, scheme: str = "white") -> tuple:
        """The hook line's picture, its step moved on from the last time it was drawn: (what, points, motion, names
        [, the word]). said: a word of the line to put under the picture."""
        kind = hook_kind(role, self.said(role))
        if kind is None:
            return ("A line of its own: a pair of headphones, the sound coming out", P("headphones", 1, hue, size), {11: 80}, ("headphones",))
        k = self.seen.get(kind, 0)
        self.seen[kind] = k + 1
        name, step, mo, how = ((("head_nod", k % 4, {7: 160 + 6 * (k % 3)}, "a head nodding, tumbling forward to the beat"),
                                ("record", (1, 3, 2, 3)[k % 4], {6: 205 + 8 * (k % 3), 7: 150}, "the record spinning BACKWARDS: the rewind"),
                                ("decks", k % 3, {8: 185 + 5 * (k % 3), 6: 150}, "a pair of decks, the faders moving, turning like a coin"),
                                ("footsteps", k % 4, {9: 180 + 5 * (k % 3), 7: 150}, "two feet doing the two-step across the wall"))[kind])
        label = f"{('Neck', 'Rewind', 'Decks', 'Two-step')[kind]} line: {how}"
        if said:
            return (label + f", over the line's word ({FONT if len(said) <= 5 else 'Futural'}, {scheme})",
                    with_word(P(name, step, hue, 200), said, scheme, 70), {10: ROLL}, (name,), said)
        pts = P(name, step, hue, size)
        if with_rays:
            pts = pts + motion.rays_round(rays, with_rays, 255, 335)
            label += ", in a ring of rays"
        return (label, pts, mo, (name,))


def haze(look_id: str, colors: tuple) -> tuple[list, dict]:
    """A haze look from the shared library as (points, motion): long lines and few points, made to be seen in the
    haze rather than as a picture on the wall."""
    from .. import library
    step = next(st for st in library.get(look_id).steps(grid=G, colors=colors) if st.points)
    return step.points, step.motion


def halo(points: list, color: str, count: int = 8) -> list[list[int]]:
    """A picture in a ring of short rays (a quiet moment still moves: the ring turns and warps with it)."""
    return points + motion.rays_round(count, color, 255, 335)


def with_word(picture: list, said: str | None, scheme: str, budget: int = 64, height: float = 140, font: str = FONT) -> list[list[int]]:
    """A picture with a word of the line under it (or the picture alone, bigger, when there is no word)."""
    if not said:
        return picture
    return art.shift(picture, scale=0.5, dy=165) + word(said, scheme, budget, height, 300, y=-140, font=font)


def scratch(shape: int, a: int, b: int, beats: int = 8) -> list[tuple]:
    """The signature: beams that scratch, their spin thrown one way and back on the eighths, as a record is
    scratched (clockwise is 128-191 on the rotate channel, anticlockwise 192-255)."""
    return [spec(shape, color=(a, b)[i % 2], rotate=(175, 235)[i % 2], zoom=150 if i % 4 == 3 else 0) for i in range(beats)]


# Words roll slowly up the wall (cnf 10 keeps left and right as drawn). Slowly: about 160 units a second, so in the
# bar or so a word is up it travels under 300 units and never wraps round the edge of the scroll (at 150 and above a
# word caught half at the top and half at the bottom of the wall stops reading).
ROLL = 140


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The neck word, a different way each time, and always clean enough to read: (points, motion, how). Cursive is
    only ever one colour; a colour a letter is the plain hand, and only at the peak."""
    if k == 0:
        return art.shift(P("head_nod", 1, ("green", "white"), 100), dy=190) + word(WORD, "green", max(40, min(80, room - 40)), 160, 290, y=-90), \
            {10: ROLL}, "in green Cursive under a nodding head, rolling up the wall"
    if k == 1:
        rays = motion.rays_round(12, "green", 255, 335)
        return word(WORD, "violet", max(40, min(90, room - len(rays))), 170, 300) + rays, {10: ROLL}, \
            "in pink Cursive in a ring of twelve green rays, rolling up the wall"
    if k == 2:
        return word(WORD, "gold", max(40, min(95, room - 10)), 180, 310, font="Futural") + motion.segs([((-300, -150), (300, -150))], "red"), \
            {6: 54, 10: ROLL}, "in gold, bent over at an angle on a red line, sliding along it (Futural)"
    if k == 3:
        return P("record", 2, ("cyan", "white"), 105, y=180) + word(WORD, "white", min(90, room - 45), 160, 300, y=-110), \
            {10: ROLL - 2}, "in white Cursive under a record, rolling up the wall"
    burst = motion.radial(12, SIX, 330, 250)
    return motion.lettering(WORD, "Futural", "rainbow", 190, budget=max(40, min(100, room - len(burst))), width=300) + burst, \
        {10: ROLL + 2}, "a colour a letter in a burst of twelve rainbow beams, rolling up the wall (Futural)"


# --- the song ---------------------------------------------------------------------------------------------------

def spin_star(count: int, colors: tuple, turn: str = "cw", inner: float = 0, outer: float = 335) -> tuple:
    """A star of beams drawn as a frame, spinning one way or (the rewind) the other: ("points", points, motion)."""
    return "points", motion.radial(count, colors, outer, inner), {6: 175 if turn == "cw" else 230}


def fan(count: int, colors: tuple, spread: float = 70) -> tuple:
    """A fan of beams from the bottom of the wall, swinging (on the h-flip): ("points", points, motion)."""
    lines = []
    for i in range(count):
        a = math.radians(90 - spread + 2 * spread * i / max(1, count - 1))
        lines.append(((0, -330), (330 * math.cos(a), -330 + 640 * math.sin(a))))
    pts = []
    for i, ln in enumerate(lines):
        pts += motion.segs([ln], colors[i % len(colors)])
    return "points", [[max(-335, min(335, p[0])), max(-335, min(335, p[1])), *p[2:]] for p in pts], {8: 170}


def _intro(s: Score) -> None:
    """Bars 0-3: the filtered pad and beat, nobody on the mic. A cone of light breathing in the haze, six beams; the
    A-Knot draws itself in; it becomes the label of a record that starts to turn; a pendulum of light swings."""
    s.dark(-0.8, "dark")
    s.look(0, 0, "haze:breathing_cone", "Intro: a cone of light breathing in the haze, cyan and white", 4, colors=("cyan", "white"))
    s.run(0, "Intro: six beams turning slowly in the haze, cyan", spin_star(6, ("cyan", "white")), 2.0, beat=2)
    s.pic(1, 0, "Intro: the A-Knot draws itself in, half of it (brand.knot_partial)", brand.knot_partial(0.55, "white"), {6: 170},
          names=("knot",))
    s.pic(2, 0, "Intro: the A-Knot becomes the label of a record that starts to turn, cyan and white",
          labelled(0, ("cyan", "white"), 240), {6: 180}, names=("record", "knot"))
    s.run(2, "Intro: a pendulum of light swinging, cyan", ("seq:metronome", ("cyan", "white")), 5.0, beat=2.6)


def _hook_bars(s: Score, prefix: str, first: int, hue: tuple, beams: list, rays: str | None = None, skip: tuple = ()) -> None:
    """Four lines of the hook a bar each: each line's picture whole on its onset and `beams[i]` (label, a drawn look)
    on its half bar; None leaves the bar to the picture, so the frame after it has room for a word or a logo."""
    for i in range(4):
        role = f"{prefix}{first + i}"
        if role in skip:
            continue
        s.unit(role, s.hook(role, hue, 205 if not rays else 190, rays), beams[i])


def _build(s: Score) -> None:
    """Bars 4-19: the hook four times over, a line a bar: each line's picture on its onset and a frame of beams on
    the half bar. The first pass filtered (cyan and white, haze beams); the drums in from bar 8 (green and white);
    then white and green; then pink creeping in. The neck word's first look on the last pass."""
    _hook_bars(s, "a", 0, ("cyan", "white"),
               [("Intro: a gateway of beams in the haze, breathing", ("haze:gateway", ("cyan", "white"))),
                ("Intro: an X of beams behind two curtains, turning like a coin", ("reel:cross_curtain", ("cyan", "white"))),
                ("Intro: a laser harp rippling in the haze", ("haze:laser_harp", ("white", "cyan"))),
                ("Intro: a star of beams, turning, cyan", ("reel:radial_star", ("cyan", "white")))])
    _hook_bars(s, "a", 4, ("green", "white"),
               [("Build: squares nested inside squares, flipping, green", ("geo:nested_squares", ("green", "white"))),
                ("Build: beams rising from both corners, tumbling", ("reel:corner_beams", ("green", "white"))),
                ("Build: a nine-point star of light, chaos", ("geo:star_9_4", ("green", "white"))),
                ("Build: a star of beams spinning BACKWARDS, green and white", spin_star(10, ("green", "white"), "ccw"))])
    _hook_bars(s, "a", 8, ("white", "green"),
               [("Build: a dense lattice of beams, tumbling, green", ("reel:lattice_dense", ("green", "white"))),
                ("Build: a ladder of beams climbing in the haze", ("haze:ladder_climb", ("green", "white"))),
                ("Build: a moire of lines flipping, green and white", ("geo:moire_flip", ("green", "white"))),
                None])
    n, b = s.on("a12")
    pts, mo, how = the_word(0, s.room(bar(n, b)) - SLACK)
    s.pic(n, b, f"Build: '{WORD}' {how}", pts, mo, role="a12", names=("head_nod",), text=WORD)
    s.seen[NECK] = s.seen.get(NECK, 0) + 1
    n, b = s.on("a12", 2)
    s.run(n, "Build: a fan of beams swinging, green and pink", fan(7, ("green", "purple")), 2.0, beat=b)
    _hook_bars(s, "a", 12, ("green", "purple"),
               [None, ("Build: a star of beams, turning, pink", ("reel:radial_star", ("purple", "green"))),
                ("Build: beams sweeping across the room, green", ("haze:beam_sweep", ("green", "white"), {9: 200, 6: 160})),
                ("Build: triangles inside triangles, spinning, pink and green", ("geo:nested_triangles", ("purple", "green")))],
               skip=("a12",))


def _call(s: Score) -> None:
    """Bars 20-23: the bass drops out. A ladder of beams climbing in the haze; a cone breathing; the riser; the MC's
    call (a megaphone, its sound going out); dark; the drop."""
    s.look(20, 0, "haze:ladder_climb", "The bass drops out: a ladder of beams climbing in the haze, green", 4, colors=("green", "white"))
    s.run(20, "The bass drops out: a cone breathing, pink and green", ("seq:cone_breath", ("purple", "green")), 2.0, beat=2.5)
    _riser(s, 21, (GREEN, MAGENTA, WHITE), "green, pink and white", 4.5, 0.5, k=0)
    n, b = s.on("call")
    s.pic(n, b, "The MC's call: a megaphone, its sound going out, spinning", P("megaphone", 1, ("white", "green"), 230), {6: 170},
          role="call", names=("megaphone",))


def _riser(s: Score, n: int, colours: tuple, named: str, beats: float = 4.4, beat: float = 2.0, k: int = 0) -> None:
    """A riser into the drop: strobes accelerating from beat `beat` of bar n."""
    m = motion
    shape = (m.STAR12, m.STAR8, m.STAR5, m.STAR7)[k % 4]
    s.rise(n, f"Riser: the star strobes faster and faster, {named}",
           lambda i: spec(shape, color=colours[i % len(colours)], rotate=(64 - 7 * i) % 65, zoom=230), beats, 0.3, 0.1, beat=beat)


def _drop1(s: Score) -> None:
    """Bars 24-39: the hook twice, a line every two bars. Green and pink. THE RECORD in sixteen beams on the
    downbeat; then each line's picture spinning in rays, beams between; the neck word in a ring of rays."""
    m = motion
    hue = ("green", "purple")
    s.hit(24, "DROP 1: THE RECORD, its arm down, turning in sixteen beams, green and pink",
          P("record", 1, hue, 190) + m.radial(16, ("green", "purple"), 335, 230), {6: 175}, role="b0", names=("record",))
    s.seen[NECK] = s.seen.get(NECK, 0) + 1
    n, b = s.on("b0", 3)
    pts, mo, how = the_word(1, s.room(bar(n, b)) - SLACK)
    s.pic(n, b, f"Drop 1, neck line: '{WORD}' {how}", pts, mo, role="b0", names=(), text=WORD)
    s.run(n + 1, "Drop 1: squares dancing, green and pink", ("seq:square_dance", ("green", "purple")), 2.2, beat=1.8)
    s.dense("b1", s.hook("b1", hue, 200, "green", 10),
            ("Drop 1: the beams scratch, green and pink", scratch(m.STAR8, GREEN, MAGENTA)),
            ("Drop 1: sixteen beams spinning BACKWARDS, pink and green", spin_star(16, ("purple", "green"), "ccw")))
    s.dense("b2", s.hook("b2", hue, 210),
            ("Drop 1: the A-Knot printed twice, out of register, pink and green", ("logo:knot_echo", ("purple", "green"))),
            ("Drop 1: the lattice chase, flickering, green and pink", m.strobe(busy(m.lattice(GREEN, MAGENTA, 0), "twist"))[:8]))
    s.dense("b3", s.hook("b3", hue, 210, "purple"),
            ("Drop 1, the bass thins: a star punching on the beat, green and white", ("reel:star_pump", ("green", "white"))),
            ("Drop 1, the bass thins: a lissajous figure of light, warping, green and white", ("geo:lissajous_3_2", ("green", "white"), {11: 120, 6: 150})))
    s.dense("b4", s.hook("b4", ("purple", "green"), 200, "green", 12),
            ("Drop 1: a gate rushing at you, green and pink", busy(m.gate_rush(GREEN, MAGENTA, 0), "twist")[:8]),
            ("Drop 1: the star strobes, pink", m.strobe(busy(m.star_strobe(MAGENTA, GREEN, 1)))[:8]))
    what, pts, mo, names = s.hook("b5", hue, 170)
    s.dense("b5", (what + ", seen double, green and pink", icons.double_vision(pts, 26, ("green", "purple"), rise=8, back=pts[::2]), mo, names),
            ("Drop 1: a fan of beams swinging, pink and green", fan(9, ("purple", "green"))),
            ("Drop 1: curtains scanning, green and pink", busy(m.curtain(GREEN, MAGENTA, 1), "flip")[:8]))
    first = s.hook("b6", hue, 210)
    deck = s.key("b6")
    s.dense("b6", first, ("Drop 1: the beams scratch, pink and white", scratch(m.STAR12, MAGENTA, WHITE)),
            second=s.hook("b6", hue, said=deck, scheme="green") if deck else None)
    s.dense("b7", s.hook("b7", hue, 210, "green"),
            ("Drop 1 thins: the star, a cross, a V, one sheet", m.take_away(GREEN, MAGENTA)))


def _chant(s: Score) -> None:
    """Bars 40-55: the chant starts a cappella (a dancefloor; the riser), DROP 2 lands on two records (the decks) in
    twenty beams, gold and red, and the jump; shades; the projector's own dancer; the jump again; a stopwatch; then
    the hook twice in gold and red, the A-Knot twice as the two decks, the neck word bent over."""
    m = motion
    hue = ("yellow", "red")
    s.unit("c0", ("Chant, line 1, a cappella: a dancefloor, three dancers, turning", P("dancefloor", 0, ("white", "yellow"), 240), {8: 160}, ("dancefloor",)),
           None)
    _riser(s, 40, (GOLD, RED, WHITE), "gold, red and white", 5.0, 3.0, k=1)
    two = P("record", 1, hue, 120, x=-150) + P("record", 2, ("red", "yellow"), 120, x=150)
    s.hit(42, "DROP 2: TWO RECORDS, a pair of decks, gold and red, in sixteen beams, spinning",
          two + m.radial(16, hue, 335, 250), {6: 185}, role="c2", names=("record",))
    s.pic(42, 2, "Chant, line 3: a figure jumping, gold", P("dancer", 3, hue, 240), {6: 170}, role="c2", names=("dancer",))
    s.unit("c3", ("Chant, line 4: the badman's shades, glinting, turning like a coin", P("sunglasses", 1, hue, 230), {8: 170}, ("sunglasses",)),
           ("Drop 2: two shells, gold then red", ("seq:volley_gold", ("yellow", "red"))), after=2.5)
    s.look(44, 0, "prog:animation_b:2", "Chant, lines 5 and 6: the projector's own dancer, full size", 8, role="c4", names=("dancer",),
           colors=("yellow", "red"))
    s.unit("c6", ("Chant, line 7: the jump again, in a ring of rays, spinning", halo(P("dancer", 2, ("red", "yellow"), 200), "yellow"), {6: 175}, ("dancer",)),
           ("Drop 2: a star of beams spinning, gold and red", spin_star(12, ("yellow", "red"))))
    s.unit("c7", ("Chant, line 8: a stopwatch, the hand jumping, spinning", P("stopwatch", 3, hue, 230), {6: 180}, ("stopwatch",)),
           ("Drop 2: a dense lattice of beams, tumbling, gold", ("reel:lattice_dense", ("yellow", "red"))))
    s.unit("d0", s.hook("d0", hue, 210), ("Drop 2: a fan of beams swinging, gold and red", fan(7, ("yellow", "red"))))
    s.unit("d1", s.hook("d1", hue, 210), None)
    s.look(*s.on("d2"), "logo:knot_pair", "Decks line: the A-Knot twice, scrolling past like the two decks, gold and red", 4, role="d2",
           names=("knot",), colors=("yellow", "red"))
    n, b = s.on("d2", 2)
    s.run(n, "Drop 2: a nine-point star of light, chaos, red", ("geo:star_9_4", ("red", "yellow")), 2.0, beat=b)
    s.unit("d3", s.hook("d3", hue, 210), None)
    n, b = s.on("d4")
    pts, mo, how = the_word(2, s.room(bar(n, b)) - SLACK)
    s.pic(n, b, f"Drop 2, neck line: '{WORD}' {how}", pts, mo, role="d4", names=(), text=WORD)
    s.seen[NECK] = s.seen.get(NECK, 0) + 1
    s.run(n, "Drop 2: a star of beams spinning BACKWARDS, red and white", spin_star(14, ("red", "white"), "ccw"), 2.0, beat=b + 2)
    _hook_bars(s, "d", 4, ("red", "yellow"), [None, ("Drop 2: a cube of light tumbling, gold", ("geo:cube", ("yellow", "red"))),
                                              ("Drop 2: beams sweeping across the room, gold", ("haze:beam_sweep", ("yellow", "white"), {9: 200, 6: 160})),
                                              ("Drop 2: a star of beams spinning, gold and white", spin_star(16, ("yellow", "white")))], skip=("d4",))


def _breakdown(s: Score) -> None:
    """Bars 56-63: THE HAZE SECTION. The hook only a far-off echo: no picture and no word, only beams in the haze,
    ice white, cyan and green, a new one every half bar: a harp carried across the room, a fan, a portal, searchlights,
    a corkscrew, a star of beams turning back, three planes; the projector's own animation; a wall scanning, a
    gateway, the intro's cone breathing again, one sheet sweeping up into the rebuild."""
    ice = ("white", "cyan")
    s.look(56, 0, "haze:laser_harp", "Breakdown, in the haze: a laser harp carried across the room, white and cyan", 2, colors=ice,
           motion_={9: 175, 11: 110})
    s.run(56, "Breakdown, in the haze: a fan of beams swinging, cyan", fan(9, ("cyan", "white")), 2.0, beat=2)
    s.look(57, 0, "haze:portal", "Breakdown, in the haze: a portal of beams tumbling, green and white", 2, colors=("green", "white"),
           motion_={7: 190, 8: 200})
    s.look(57, 2, "haze:searchlights", "Breakdown, in the haze: searchlights crossing, white", 2, colors=ice, motion_={8: 210, 6: 170})
    s.look(58, 0, "haze:corkscrew", "Breakdown, in the haze: a corkscrew of beams swinging, cyan and white", 2, colors=("cyan", "white"),
           motion_={8: 190, 6: 175})
    s.run(58, "Breakdown, in the haze: a star of beams turning BACKWARDS, green", spin_star(10, ("green", "white"), "ccw"), 2.0, beat=2)
    s.look(59, 0, "haze:three_planes", "Breakdown, in the haze: three planes of light turning, white and cyan", 2, colors=ice,
           motion_={8: 200, 6: 180})
    s.look(60, 0, "prog:animation_a:46", "Breakdown, in the haze: the projector's own hexagon tunnel, full size", 8, colors=("cyan", "white"))
    s.look(62, 0, "haze:scanning_wall", "Breakdown, in the haze: a wall of light scanning across, white", 2, colors=ice, motion_={9: 200})
    s.look(62, 2, "haze:gateway", "Breakdown, in the haze: a gateway of beams opening, green and white", 2, colors=("green", "white"),
           motion_={7: 190, 8: 190})
    s.look(63, 0, "haze:breathing_cone", "Breakdown, in the haze: the intro's cone of light breathing again, cyan", 2, colors=ice,
           motion_={7: 190, 8: 190, 6: 160})
    s.look(63, 2, "haze:light_sheet_sweep", "Breakdown, in the haze: one sheet of light sweeping up into the rebuild, cyan", 2,
           colors=("cyan", "white"), motion_={10: 210})


def _rebuild(s: Score) -> None:
    """Bars 64-71: the hook twice, building, the drums back in. Blue and cyan, then white; the neck word under a
    turning record; the riser into drop 3."""
    _hook_bars(s, "f", 0, ("blue", "cyan"),
               [("Building: a fan of beams swinging, blue and cyan", fan(7, ("blue", "cyan"))),
                ("Building: beams spinning BACKWARDS, cyan", spin_star(12, ("cyan", "blue"), "ccw")),
                ("Building: a portal of beams breathing, blue and cyan", ("haze:portal", ("blue", "cyan"))),
                None])
    n, b = s.on("f4")
    pts, mo, how = the_word(3, s.room(bar(n, b)) - SLACK)
    s.pic(n, b, f"Building, neck line: '{WORD}' {how}", pts, mo, role="f4", names=("record",), text=WORD)
    s.seen[NECK] = s.seen.get(NECK, 0) + 1
    s.run(n, "Building: a gem of light turning, cyan and white", ("geo:gem", ("cyan", "white")), 2.0, beat=b + 2)
    _hook_bars(s, "f", 4, ("white", "cyan"), [None, ("Building: an eight-point star of light, flipping, white", ("geo:star_8_3", ("white", "cyan"))),
                                              None, None], skip=("f4", "f7"))
    _riser(s, 70, (RED, WHITE, CYAN), "red, white and cyan", 4.6, 3.0, k=2)


def _verse(s: Score) -> None:
    """Bars 72-87: DROP 3 lands on the record seen double, rewinding, red and white; the verse a line a bar, scored
    literally (danger, the house, the bass, the face, the two-step, the drop, the track, the rewind); then the hook
    twice in red and white, the A-Knot in a viewfinder on the decks; the longest riser over its last two lines."""
    m = motion
    hue = ("red", "white")
    rec = P("record", 3, ("white",), 175)
    s.hit(72, "DROP 3: THE RECORD seen double, red and white, rewinding (anticlockwise) in twelve beams",
          icons.double_vision(rec, 24, ("red", "white"), rise=8, back=rec[::2]) + m.radial(12, ("red", "white"), 335, 250),
          {6: 225}, role="g0", names=("record",))
    s.pic(72, 2, "Verse, line 1: danger: a warning sign, flashing, red", P("warning", 1, hue, 220), {6: 160, 11: 40}, role="g0", names=("warning",))
    s.unit("g1", ("Verse, line 2: a door opening onto the house, light in it, turning like a coin", P("door", 2, hue, 230), {8: 165}, ("door",)),
           ("Drop 3: a star of beams spinning BACKWARDS, red and white", spin_star(12, ("red", "white"), "ccw")))
    s.unit("g2", ("Verse, line 3: the bass: a speaker throwing rings, spinning", P("speaker", 3, hue, 230), {6: 190}, ("speaker",)),
           ("Drop 3: a moire of lines flipping, red and white", ("geo:moire_flip", ("red", "white"), {7: 175, 6: 150})))
    s.unit("g3", ("Verse, line 4: a face that bends, tipping, spinning", P("dizzy", 2, hue, 230), {6: 200}, ("dizzy",)),
           ("Drop 3: a pentagram of light, flipping, red", ("geo:pentagram", ("red", "white"), {7: 175, 6: 160})))
    s.unit("g4", ("Verse, line 5: two feet doing the two-step, side to side", P("footsteps", 2, hue, 230), {9: 160, 11: 40}, ("footsteps",)), None)
    drop = s.key("g5")
    s.unit("g5", ("Verse, line 6: the drop: a lightning bolt" + (" over the line's word (Cursive, red)" if drop else ", tumbling"),
                  with_word(P("bolt", 1, hue, 200), drop, "red", 64) if drop else P("bolt", 1, hue, 240),
                  {11: 90} if drop else {7: 160, 8: 230}, ("bolt",), *((drop,) if drop else ())),
           ("Drop 3: a grid of light rushing up at you, red", ("geo:horizon_grid_run", ("red", "white"), {10: 160, 11: 60})))
    s.unit("g6", ("Verse, line 7: the badman's shades, glinting, spinning", P("sunglasses", 1, hue, 230), {6: 185}, ("sunglasses",)),
           ("Drop 3: a fan of beams swinging, red and white", fan(9, ("red", "white"))))
    s.unit("g7", ("Verse, line 8: the rewind: the record spinning backwards, an arrow round it", P("record", 3, ("white", "red"), 220), {6: 230}, ("record",)),
           ("Drop 3: a dense lattice of beams, tumbling, red", ("reel:lattice_dense", ("red", "white"))))
    _hook_bars(s, "h", 0, hue, [("Drop 3: a star of beams spinning, white and red", spin_star(16, ("white", "red"))), None, None,
                                ("Drop 3: beams rising from both corners, tumbling", ("reel:corner_beams", ("white", "red")))], skip=("h2",))
    s.look(*s.on("h2"), "logo:knot_viewfinder", "Decks line: the A-Knot on the decks, in a viewfinder, red and white", 4, role="h2",
           names=("knot",), colors=("white", "red"))
    n, b = s.on("h2", 2)
    s.run(n, "Drop 3: a cube of light tumbling, red", ("geo:cube", ("red", "white")), 2.0, beat=b)
    _hook_bars(s, "h", 4, ("white", "red"), [("Drop 3: an X of beams behind two curtains, turning", ("reel:cross_curtain", ("red", "white"))),
                                             None, None, None], skip=("h6", "h7"))
    _riser(s, 85, (WHITE, RED, GOLD, CYAN), "white, red, gold and cyan: the longest", 6.0, 3.0, k=3)


def _peak(s: Score) -> None:
    """Bars 88-97: THE RAINBOW AT LAST. The record in every colour with the A-Knot for its label inside beams; rainbow
    chases; the neck word in every colour; the A-Knot in every colour; fireworks; the head nodding, the decks, the
    feet, every colour; a haze sweep in the bass's dip (this drop's draw); then the record slows and its arm lifts
    off (the answer to the intro)."""
    m, r = motion, motion.rainbow
    s.hit(88, "THE RAINBOW AT LAST: THE RECORD in every colour, the A-Knot its label, inside twenty beams",
          labelled(0, SIX, 200, each=True) + m.radial(20, SIX, 335, 235), {6: 210}, names=("record", "knot"))
    s.run(88, "Peak: stars taking turns on the eighths, every colour", ("reel:rainbow_star_chase", SIX), 2.5, beat=2.5)
    pts, mo, how = the_word(4, s.room(bar(89, 1)) - SLACK)
    s.pic(89, 1, f"Peak: '{WORD}' {how}", pts, mo, names=(), text=WORD)
    s.look(90, 0, "logo:knot_rainbow", "Peak: the A-Knot in every colour, turning", 2, colors=SIX)
    s.run(90, "Peak: sixteen beams spinning, every colour", spin_star(16, SIX), 2.0, beat=2)
    s.run(91, "Peak: fireworks, every colour", ("seq:firework", SIX), 4.0, beat=1)
    s.pic(92, 0, "Peak: the head nodding, snapped right down, every colour, in rays", R("head_nod", 3, 200) + m.rays_round(8, "cyan", 255, 335),
          {7: 175, 6: 160}, names=("head_nod",))
    s.run(92, "Peak: a fan of beams swinging, every colour", fan(12, SIX), 2.0, beat=2)
    s.pic(93, 1, "Peak: the decks in every colour, turning like a coin", R("decks", 1, 230), {8: 190, 6: 150}, names=("decks",))
    s.look(94, 0, "haze:beam_sweep", "Peak, in the haze: beams sweeping across the room, white and cyan (the drop's haze draw)", 4,
           colors=("white", "cyan"), motion_={9: 200, 6: 165})
    s.run(94, "Peak: beams spinning BACKWARDS, every colour: the rewind", spin_star(12, SIX, "ccw"), 2.0, beat=2)
    s.pic(95, 1, "Peak: two feet doing the two-step in every colour", R("footsteps", 3, 230), {9: 190, 6: 160}, names=("footsteps",))
    s.pic(96, 0, "The end of the night: the record slows, its arm lifts off, the A-Knot on its label, rays round it",
          labelled(4, SIX, 220, each=True) + motion.rays_round(8, "white", 260, 335), {6: 150, 7: 150}, names=("record", "knot"))
    s.run(96, "The end of the night: shapes morphing one into the next, every colour", ("seq:polygon_morph", SIX), 1.5, beat=2.5)
    s.pic(97, 0.5, "The end of the night: the record turning down to a stop, its arm up, every colour", R("record", 4, 200), {6: 140, 11: 60},
          names=("record",))


def _credits(s: Score) -> None:
    """Bars 98-103: the artists, each a bar and a beat under the A-Knot in a ring of rays, rising slowly (the vertical
    scroll: the letters stay the right way round, and a name drawn low on the wall never reaches the wrap), a star
    of beams spinning between them; then the title, breathing and rising, as the song stops."""
    badge = lambda rays: art.shift(knot(("white",)), scale=0.36) + motion.rays_round(10, rays, 60, 90)
    for i, (name, n) in enumerate(zip(CREDITS, (98, 100))):
        scheme, rays = (("rainbow", "yellow"), ("champagne", "cyan"))[i]
        credit = motion.lettering(name, "Futural", scheme, 190, budget=80, width=300)
        s.pic(n, 0, f"Credit: '{name}' under the A-Knot in a ring of rays, rising slowly (Futural, {scheme}; logo:knot)",
              badge(rays) + art.shift(credit, dy=-230), {10: 138}, names=("knot",), text=name, least=0.6)
        s.run(n + 1, f"Credits: a star of beams spinning {('', 'BACKWARDS, ')[i]}every colour, between the names",
              spin_star(12, SIX, ("cw", "ccw")[i]), 3.5, beat=0.5)
    n, b = s.on("last")
    *first, last = TITLE_WORDS.split()
    title = motion.stacked([" ".join(first), last], "Futural", "rainbow", budget=140)
    s.pic(n, b, f"The title: '{TITLE_WORDS}' on two lines, a colour a word, breathing (Futural)", title, {5: 110, 11: 60},
          role="last", names=(), text=TITLE_WORDS)
    s.dark(DURATION - 0.25, "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame replaced within a bar and a half (it is caught mid-pulse on the
    real laser, as a dot); if that leaves it still, it gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


SCORE = (_intro, _build, _call, _drop1, _chant, _breakdown, _rebuild, _verse, _peak, _credits)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    _kit()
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


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--slots" in sys.argv:
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
