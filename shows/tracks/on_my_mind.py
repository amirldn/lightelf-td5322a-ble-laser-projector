"""On My Mind by Shift K3Y: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/on-my-mind.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/on-my-mind-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 135.008 BPM, the first downbeat at 0.140 s, so bar n starts at 0.140 + 1.77767 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid --bpm 135) puts its first beat at 0.140 s; the bass comes in exactly on
the bar line of bar 16 (28.58 s) and of bar 48 (85.47 s) after none at all, and leaves on bars 40 and 72; in the drops
the kick is strongest on the first sixteenth of every bar (1.00 against 0.73, 0.67 and 0.72 for the other beats, with
a garage skip on the last eighth of beat 2). The analysis agrees (135.0, 0.135); the plain tracker read it at 90 (two
thirds) because of the skip. The chords go round every four bars (their chroma correlates 0.7 at a lag of four bars,
-0.1 at two), and the voice sits on that loop: a line a bar, the lines on odd bars from their first sixteenth, the
lines on even bars from a pickup on the last sixteenth of the bar before (the strongest onsets: bars 1, 3, 17, 19,
21, 27, 29, 49, 51, 53, 55, 57, 59, 61 and 63 at beat 0.25; bars 1, 5, 15, 21 and 53 at beat 3.75).

THE SONG, as whole bars (a short edit, 137 s): a UK house record built on ONE sung quatrain, four short lines going
round and round (the lines are: what is on the mind; not getting it right; all the time; and who it is), the same
four lines every four bars, and a fifth that says who again.

    bars   0-8   SUNG INTRO: the quatrain twice over the chords, no beat, and the last line once more (bar 8)
    bars   9-15  the build: the vocal loop filtered away under rising chords; a riser on bars 14-15
    bars  16-31  DROP 1: the bass in on bar 16; the quatrain four times, a line a bar
    bars  32-39  drop 1 goes on: the last line chopped on beat 1.5 of every bar ("it's you")
    bars  40-47  BREAKDOWN: no bass, the chords alone: THE HAZE SECTION; a riser on bars 46-47
    bars  48-63  DROP 2, THE PEAK: the bass back on bar 48; the quatrain four times again
    bars  64-71  drop 2 goes on: the last line chopped again; the answer
    bars  72-76  outro: the bass gone, the chords fading; the credits; the song stops at 137.0 s

THE STORY the pictures tell: someone who can't stop thinking about someone, and keeps missing, until at the end
the two of them face each other.
  * THE LEAD AND THE MOTIF is A HEAD IN PROFILE (`thinking_head`, new to the kit), and what is on its mind: thought
    bubbles rising, alone, in eight violet rays (the first line); a spiral going round inside it (the line's second
    time); the heart inside it, the A-Knot under it, in twelve green and white beams (drop 1's first hit); the heart
    inside, in sixteen beams (drop 1's third quatrain); in every colour in twenty-four beams, the A-Knot under it
    (the peak); in twenty-eight beams of neon (drop 2's third quatrain); and at the end THE ANSWER: two heads facing
    each other with the heart between them, in thirty-two beams of every colour.
  * Each of the four lines is a small story that moves on every time it comes round (`LINES_TOLD`, a rotator per
    line: ten to fifteen treatments each, never the same twice): the mind (the head; a light bulb; a spiral; a dizzy
    head; the eye; arrows going round), not getting it right (a dart that misses the board, again, then lands in the
    outer ring, then the BULLSEYE at the peak; a question mark; a tangle; a hand shaken), the time (a wall clock, an
    hourglass running out, an alarm ringing, a stopwatch, a digital clock at midnight, a wristwatch), and who it is
    (a heart beating, lips with a heart, cupid's arrow flying then striking (`heart_arrow`, new), a heart that
    cracks, a phone ringing, a couple twirling, rings).
  * THE WORDS: each line's last word (the word it rhymes on) is on the wall about once a quatrain, always a thought:
    big in Script, one colour, with a trail of three thought bubbles rising from it and its picture small above it.
  * The projector's own animations, full size: its green 3D cube (the build: the thought turning over); its calendar
    flipping (drop 1's chop: all the time); its dancer with sparks (drop 2's chop: it's you).
  * Bars 40-48 are THE HAZE SECTION: eight bars with no picture and no word, only beams in the air, blue and cyan.

ITS OWN LOOK, what sets it apart from the other songs: the palette is MINT AND VIOLET (violet night thoughts, green
when the beat brings the obsession on, red when it is you; blue and cyan for the haze); the lettering is Script in
sentence case with a trail of thought bubbles (`thought`); the signature effect family is THOUGHT LOOPS: beams that go
round in circles (`loops`: a shape orbiting the room on both axes at once while it turns), lissajous and spirograph
loops of light, an eight-cornered star and a pentagram drawn in one line, rings of markers ticking round.
  * the A-Knot in many forms, never the same look twice: drawing itself in (the build); in a viewfinder (the build);
    under the head on both hits; in a hexagon (drop 1's chop); in every colour (the peak); in a diamond,
    tumbling (drop 2's chop); radiating short rays (the end).
  * MOTION: every picture fills the wall and never sits still (`fill_wall`; it turns if nothing else moves it, and a
    barrel wave breathes through it); only the words hold still, so that they read.
  * HAZE: the breakdown is the haze section; each drop gets a haze sweep between its pictures on a 1-in-3 draw seeded
    by the song and the drop's bar (`hazy`): this time drop 2.

COLOUR, a plan per section: violet and cyan (the sung intro: night thoughts); violet, blue and white (the build);
green and white (drop 1, first half); green and gold (its second half); red and white (drop 1's chop: it's you); blue
and cyan (the haze); THE WHOLE RAINBOW only from bar 48 (PEAK), first in every colour (bars 48-55), then neon violet,
red and gold (56-63), then red, white and gold (the chop and the answer); white and gold for the credits.

CREDITS: SHIFT K3Y, then the title, ON MY MIND on two lines, two bars each; dark before the song stops.

Where the words go was measured on the song: the harmonic part of the mix, band-passed to the voice (350-2500 Hz), per
quarter beat on the grid, and the analysis's vocal onsets (music/analysis/on-my-mind.json); a line is placed on its
first clear onset (good to about a quarter of a beat). The page's lines are dealt by their place on the page (PAGE): 9
lines for the intro, 17 for each drop (the quatrain four times and the last line once more, which the edit chops
into the drop's last eight bars). In the dense drops the voice band is shared with the chords, so the drop lines are
placed by the pattern measured where it is clear (the uncertain part; the user's review notes settle it).
`.venv/bin/python -m shows.tracks.on_my_mind --slots --no-words` prints where each line lands without its words.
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
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys
    from shows.tracks import on_my_mind as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "On My Mind"
ARTIST = "Shift K3Y"
CREDITS = ("SHIFT K3Y",)
CREDIT_TITLE = "ON MY MIND"
AUDIO = "music/on-my-mind.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "on-my-mind-lyrics.txt"
DURATION = 137.0

BPM = 135.008
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.140                    # the first downbeat: the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "sung intro: night thoughts, the head alone"), (8.875, "the build: the thought turning over"),
    (15.875, "DROP 1: the heart on the mind"), (31.875, "drop 1, the chop: it's you, all the time"),
    (39.75, "breakdown: THE HAZE SECTION"), (48, "THE PEAK: RAINBOW, the bullseye"),
    (55.875, "drop 2: neon, the thought going round"), (63.875, "drop 2, the chop: it's you, the answer"),
    (72, "credits")]
DROPS = (16, 48)                             # bars whose downbeat lands out of the dark
PEAK = 48                                    # the rainbow waits for this bar
BLACKOUT = 0.72
HAZE_ODDS = 1 / 3                            # each drop gets a haze sweep between its pictures on this chance
HAZE_BARS = (39.75, 48)                       # the haze section: beams in the haze, no picture, no word
PROGS = ((12, 1.0), (33, 0.0), (65, 0.0))    # where the projector's own animations play (two bars each)
LINE_DENSE = ((16, 31), (48, 63))            # the drops' quatrains: a line a bar


def hazy(drop: int) -> bool:
    """Whether drop `drop` (its bar) gets a haze sweep: a 1-in-3 draw, the same every build (seeded by song and bar)."""
    return random.Random(f"{TITLE}:{drop}").random() < HAZE_ODDS


SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word, first 8 hex: not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc",
           "1223b8c3"}

# The four lines of the quatrain, by what they are about (a line's kind), and the fifth that says who again.
KINDS = ("mind", "right", "time", "you")


def _onset(n: int) -> tuple[int, float]:
    """Where the line sung over bar n starts: odd bars from their first sixteenth, even bars from a pickup on the last
    sixteenth of the bar before (measured; see the docstring)."""
    return (n, 0.25) if n % 2 else (n - 1, 3.75)


# Every scored line: role -> (bar, beat, beats sung, line of the page (0-based), kind).
ROWS: dict[str, tuple] = {"i.0": (0, 1.0, 3.0, 0, "mind")}
ROWS.update({f"i.{k}": (*_onset(k), 3.0, k, KINDS[k % 4]) for k in range(1, 8)})
ROWS["i.8"] = (*_onset(8), 3.0, 8, "you")
for _part, _first, _page in (("a", 16, 9), ("b", 48, 26)):
    ROWS.update({f"{_part}.{k}": (*_onset(_first + k), 3.0, _page + k, KINDS[k % 4]) for k in range(16)})
    ROWS.update({f"{_part}y.{j}": (_first + 16 + 4 * j, 1.5, 2.0, _page + 16, "you") for j in range(2)})
UNDER = ("the filtered vocal loop under the build (bars 9-15) is scored as beams",
         "the chopped last line on the other bars of each chop (two in four) is scored as beams")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  breakdown: THE HAZE SECTION' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal lines: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line the show scores, in time order."""
    out = [Slot(n + beat / 4, beats, "line", ("song", 0), role=role) for role, (n, beat, beats, _, _) in ROWS.items()]
    return sorted(out, key=lambda s: s.bar)


LINES = tuple(s.role for s in _slots())
PAGE = {role: row[3] for role, row in ROWS.items()}
KIND = {role: row[4] for role, row in ROWS.items()}


def lyrics_source() -> str:
    """The pasted lyrics page at music/on-my-mind-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The line slots with their words, and notes about the page. The page has no section headers; its lines are
    dealt by their place on the page (PAGE). lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    rest = [k for k in range(len(lines)) if k not in set(PAGE.values())]
    notes = [f"{len(rest)} line(s) of the page are not scored as lines here (not shown)"] if rest else []
    return out, notes + list(UNDER)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'line':6} {'kind':5} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in table:
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:6} {KIND[s.role]:5} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{PAGE[s.role] + 1:4d}  {'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def _hash(word: str) -> str:
    return hashlib.md5(word.lower().encode()).hexdigest()[:8]


def clean(word: str | None) -> str | None:
    """A word fit for the wall: sentence case, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or _hash(w) in BLOCKED:
        return None
    return w[0].upper() + w[1:].lower()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default: the word it rhymes on), clean, or None."""
    words = [w for w in re.split(r"[\s\-]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons._arc


def _boxed(parts: list) -> list:
    """A drawing centred and scaled into the kit's box (-100..100 both ways), as every shared picture is."""
    xs = [x for _, st in parts for x, _ in st]
    ys = [y for _, st in parts for _, y in st]
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    scale = min(1.0, 98 / max(max(xs) - cx, max(ys) - cy))
    return [(r, [[round((x - cx) * scale, 1), round((y - cy) * scale, 1)] for x, y in st]) for r, st in parts]


def _heart(cx: float, cy: float, s: float, n: int = 12) -> list:
    """A heart of half-width s about (cx, cy), as one closed stroke."""
    out = []
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        out.append([cx + s * math.sin(t) ** 3,
                    cy + s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16])
    return out


def _profile(dx: float = 0.0, s: float = 1.0, flip: bool = False) -> list:
    """A head in profile facing right (left if flip): neck, skull, brow, nose, lips, chin."""
    pts = ([[-30, -98], [-28, -58]] + _arc(-5, 22, 52, 56, 212, 38, 9) +
           [[46, 36], [62, 12], [48, 4], [53, -6], [46, -12], [50, -20], [42, -34], [26, -42], [22, -98]])
    return [[dx + (-x if flip else x) * s, y * s] for x, y in pts]


def thinking_head(k: int = 0) -> list:
    """A head in profile with what is on its mind: 0 thought bubbles rising from it; 1 a spiral going round inside
    it; 2 a heart inside it; 3 two heads facing each other, a heart between them."""
    k %= 4
    if k == 3:
        return _boxed([(0, _profile(-62, 0.62)), (0, _profile(62, 0.62, flip=True)), (1, _heart(0, 30, 22, 10))])
    head = [(0, _profile())]
    if k == 0:
        return _boxed(head + [(1, _arc(52, 72, 6, 6, 90, 450, 5)), (1, _arc(70, 92, 9, 9, 90, 450, 6)),
                              (1, _arc(-6, 30, 12, 12, 90, 450, 6))])
    if k == 1:
        spiral = [[-6 + (4 + 3.2 * i) * math.cos(0.9 * i), 26 + (4 + 3.2 * i) * math.sin(0.9 * i)] for i in range(12)]
        return _boxed(head + [(1, spiral)])
    return _boxed(head + [(1, _heart(-6, 26, 30, 12))])


def _dart(tx: float, ty: float, ang: float = 35, length: float = 58) -> tuple:
    """A dart stuck at (tx, ty), its flight `ang` degrees up from the tip, feathers at the tail."""
    a = math.radians(ang)
    ex, ey = tx + length * math.cos(a), ty + length * math.sin(a)
    feather = lambda d: [[ex - 10 * math.cos(a), ey - 10 * math.sin(a)], [ex + 8 * math.cos(a + d), ey + 8 * math.sin(a + d)]]
    return [[tx, ty], [ex, ey]], feather(1.1), feather(-1.1)


def dartboard(k: int = 0) -> list:
    """A dartboard and a dart: 0 the dart missed, stuck in the wall beside the board; 1 the dart in the outer ring;
    2 a bullseye, the board flashing."""
    k %= 3
    board = [(0, _arc(-14, -8, 74, 74, 90, 450, 14)), (0, _arc(-14, -8, 44, 44, 90, 450, 10)), (1, _arc(-14, -8, 13, 13, 90, 450, 6))]
    tip = [(86, 62), (24, 30), (-14, -8)][k]
    shaft, f1, f2 = _dart(*tip, ang=(10, 38, 42)[k])
    out = board + [(1, shaft), (1, f1), (1, f2)]
    if k == 0:
        out += [(0, [[66, 84], [58, 92]]), (0, [[100, 50], [108, 42]])]
    if k == 2:
        out += [(1, [[-14 + 84 * math.cos(math.radians(a)), -8 + 84 * math.sin(math.radians(a))],
                     [-14 + 100 * math.cos(math.radians(a)), -8 + 100 * math.sin(math.radians(a))]]) for a in (120, 180, 240, 300)]
    return _boxed(out)


def heart_arrow(k: int = 0) -> list:
    """Cupid's arrow: 0 the arrow flying at a heart; 1 the arrow through the heart."""
    k %= 2
    heart = (0, _heart(28 if k == 0 else 0, 0, 62, 12))
    if k == 0:
        return _boxed([heart, (1, [[-100, -10], [-40, 4]]), (1, [[-40, 4], [-54, 12]]), (1, [[-40, 4], [-50, -8]]),
                       (1, [[-100, -10], [-110, -2]]), (1, [[-100, -10], [-108, -20]])])
    return _boxed([heart, (1, [[-96, -40], [96, 40]]), (1, [[96, 40], [80, 44]]), (1, [[96, 40], [86, 28]]),
                   (1, [[-96, -40], [-106, -30]]), (1, [[-96, -40], [-102, -52]])])


PICTURES = {
    "thinking_head": icons.Icon(thinking_head, 4, {11: 90}, "a head in profile: thought bubbles rising, a spiral going "
                                                             "round inside, a heart inside, then two heads facing with "
                                                             "a heart between; sways on a warp"),
    "dartboard": icons.Icon(dartboard, 3, {11: 70}, "a dartboard: the dart misses and sticks in the wall, lands in the "
                                                    "outer ring, then hits the bullseye; a warp"),
    "heart_arrow": icons.Icon(heart_arrow, 2, {11: 80}, "cupid's arrow flying at a heart, then through it; a warp"),
}
icons.add(PICTURES, {"thinking_head": (2, {"story", "love", "thought", "people"}), "dartboard": (3, {"party", "game", "aim"}),
                     "heart_arrow": (3, {"love", "party"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (from the peak only)."""
    return P(name, k, SIX, size, each=True, **how)


def knot(colors: tuple = ("white",), scale: float = 0.3, dx: float = 0, dy: float = 0, most: int = 40) -> list[list[int]]:
    """The A-Knot mark itself (logo:knot), placed and thinned to `most` points."""
    from .. import library
    pts = next(st for st in library.get("logo:knot").steps(grid=G, colors=colors) if st.points).points
    return motion.shape_fit(art.shift(pts, dx=dx, dy=dy, scale=scale), most)


def fill_wall(points: list, reach: float = 325, most: float = 1.5) -> list[list[int]]:
    """A picture scaled up about the centre until it fills the wall (at most `most` times its size)."""
    far = max((max(abs(p[0]), abs(p[1])) for p in points if p[2]), default=0)
    return art.shift(points, scale=min(most, reach / far)) if far else points


def halo(points: list, color: str, count: int = 8) -> list[list[int]]:
    """A picture in a ring of short rays (a quiet moment still moves: the ring turns and warps with it)."""
    return points + motion.rays_round(count, color, 255, 335)


def beams_round(points: list, colors: tuple, count: int = 12, inner: float = 255) -> list[list[int]]:
    """A picture inside a ring of long beams."""
    return points + motion.radial(count, colors, 335, inner)


def minded(k: int, colors: tuple, size: float, count: int, beams: tuple, mark: str | None = "white",
           each: bool = False) -> list[list[int]]:
    """THE MOTIF: the head, step k, in a ring of `count` long beams, the A-Knot under it (mark=None: none)."""
    head = R("thinking_head", k, size) if each else P("thinking_head", k, colors, size, y=20)
    under = knot((mark,), 0.13 * size / 100, 0, -0.95 * size) if mark else []
    return head + under + motion.radial(count, beams, 335, 265)


FONT = "Script"                               # this song's hand: a love note, sentence case, one colour


def thought(color: str, x: float = -190, y: float = -150) -> list[list[int]]:
    """Three thought bubbles trailing up from the lower left: what every word of this song rises out of."""
    out = []
    for i, r in enumerate((7, 11, 16)):
        out += art.to_points([_arc(x + 34 * i, y + 30 * i, r, r, 90, 450, 6)], art.COLORS[color], steps=2)
    return out


def word(text: str, color: str, budget: int, height: float = 170, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, with whatever points there is room for (a word too heavy for its room in Script falls back
    to the plain hand: `motion.lettering` checks it stays readable)."""
    scheme = {"purple": "violet", "yellow": "gold"}.get(color, color)         # a wire colour's lettering scheme
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def hand(text: str, budget: int) -> str:
    """Which hand a word gets at this budget (for its label)."""
    return FONT if motion.readable(text, FONT, budget) else "Futural"


# --- the signature: THOUGHT LOOPS ---------------------------------------------------------------------------------

def loops(shape: int, a: int, b: int, k: int = 0) -> list[tuple]:
    """THOUGHT LOOPS: a shape going round in circles, orbiting the room on both axes at once (two scan speeds make
    a loop) while it turns, the colours swapping on the eighths, a size kick on the off-beat (8 steps: a bar)."""
    h, v = ((200, 214), (214, 200), (196, 226), (226, 196))[k % 4]
    return [spec(shape, color=(a, b)[i % 2], hmove=h, vmove=v, rotate=(175, 60, 185, 45)[(i + k) % 4],
                 size=(0, 50)[i % 2]) for i in range(8)]


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 13                                   # points: a tenth of a second spare on every frame's send
DARK_LEAD = 0.36                             # a drop's dark lead when there is no room for a blackout cue


class Score(motion.Score):
    """The cue list being written (motion.Score), plus Famous's four moves: every picture is ONE frame, whole on its
    moment (`pic`), thinned to the room the wire has since the cue before; beams (`lit`) and risers (`rise`) only
    if they can be sent in time; a drop's downbeat (`hit`) out of a blackout cue, or a frame dark first when there
    is no room for one. Anything left out for want of time is noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.told = {k: 0 for k in KINDS}

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[int, float]:
        """(bar, beat) of a line's measured onset, plus `beats`."""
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
            points = motion.shape_fit(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def look(self, n: float, beat: float, look_id: str, what: str, beats: float = 4.0, role: str | None = None,
             motion_: dict | None = None, names: tuple = (), **how) -> show.Cue | None:
        """A look from the shared library on bar n + beat for `beats`: a Program list (seq:, reel:, prog:) only if it
        can be sent in time, a drawn frame (logo:, haze:, geo:) through `pic`. The cue carries the look's id."""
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
            cue = self._add(cue, scenes=scenes, role=role, names=names, lands=[])
        if cue is not None:
            cue.look = look_id
        return cue

    def run(self, n: float, label: str, specs, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat: `specs` a beam pattern (motion's), ("points", points, motion) for drawn beams, or
        (look id, colours[, motion]) for a library look."""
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
        """The downbeat of a drop: a blackout cue then the frame when there is time for both; otherwise the frame
        thinned so that it keeps a dark lead of at least DARK_LEAD seconds."""
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:
            room = self.room(at) - 5
            points = motion.hard_fit(points, min(len(points), room - int(DARK_LEAD * motion.WIRE) - 1))
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (room - len(points)) / motion.WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def line(self, role: str, pal: tuple, beat: float | None = None) -> show.Cue | None:
        """The line sung at `role`: its kind's next treatment (`told`), whole as the line's word arrives: on the
        line's onset, or on the bar line just after a pickup."""
        kind = KIND[role]
        n, b = self.on(role)
        if b >= 3.5:                  # a pickup: its picture on the bar line after it
            n, b = n + 1, 0.0
        if beat is not None:
            b = beat
        j = self.told[kind]
        self.told[kind] += 1
        room = min(150, self.room(bar(n, b)) - SLACK)
        what, pts, mo, names, text = told(kind, j, pal, room, self.key(role))
        if text is None:              # a picture fills the wall and never sits still: it turns if nothing else moves it
            pts = fill_wall(pts)
            if not any(v >= 128 for k, v in mo.items() if 6 <= k <= 10):
                mo = {**mo, 6: 165}
            mo = {11: 90, **mo}       # and the barrel wave breathes through it
        return self.pic(n, b, what, pts, mo, role=role, names=names, text=text)


def _word_frame(said: str, color: str, room: int, above: list, above_names: tuple, bubbles: str) -> tuple | None:
    """The line's word as a thought: big, one colour, Script where it fits, three bubbles trailing up to it and its
    picture small above. None if it would not read in the room."""
    trail = thought(bubbles, -210, -190)
    more = above + trail
    if not motion.readable(said, "Futural", room - len(more)):
        more, above, above_names = trail, [], ()
    if not motion.readable(said, "Futural", room - len(more)):
        return None
    budget = room - len(more)
    pts = word(said, color, budget, 150 if above else 175, 280, y=-40 if above else 0) + more
    how = f" under {', '.join(above_names)}" if above_names else ""
    return (f"the line's word in {color} {hand(said, budget)}, rising out of three thought bubbles{how}", pts,
            {11: 120}, above_names, said)


def told(kind: str, j: int, pal: tuple, room: int, said: str | None) -> tuple:
    """LINES_TOLD: treatment j of a line of `kind` in this section's colours `pal` (2-3 colours, or SIX from the
    peak): (what, points, motion, picture names, text). Never the same twice: each kind has its own list, walked
    in order through the song. A word treatment falls back to its picture with no page (or a word kept off the
    wall)."""
    a, b = pal[0], pal[1]
    c = pal[2] if len(pal) > 2 else pal[0]
    rainbow = pal == SIX
    T = TOLD[kind]
    entry = T[min(j, len(T) - 1)]
    out = entry(a, b, c, rainbow)
    if out[0] == "word":
        _, wcolor, above, above_names, fallback = out
        if said:
            got = _word_frame(said, wcolor, room, above, above_names, b if wcolor != b else a)
            if got:
                what, pts, mo, names, text = got
                return f"{kind.upper()}, the line's word: {what}", pts, mo, names, text
        out = fallback
    what, pts, mo, names = out
    return f"{kind.upper()}: {what}", pts, mo, names, None


def _r(name, k, size, a, b, rainbow, **how):
    return R(name, k, size, **how) if rainbow else P(name, k, (a, b), size, **how)


TOLD = {
    "mind": [
        lambda a, b, c, r: ("the head alone, thought bubbles rising from it, in a ring of eight violet rays",
                            halo(P("thinking_head", 0, ("white", b), 190), a, 8), {11: 70, 6: 185}, ("thinking_head",)),
        lambda a, b, c, r: ("the head, a spiral going round inside it", P("thinking_head", 1, ("white", b), 220), {11: 100, 8: 150},
                            ("thinking_head",)),
        lambda a, b, c, r: ("THE HEAD, the heart on its mind, the A-Knot under it, in twelve beams",
                            minded(2, ("white", "green"), 200, 12, (a, b)), {6: 170, 11: 60}, ("thinking_head", "knot")),
        lambda a, b, c, r: ("a light bulb coming on, rays round it", halo(P("lightbulb", 1, (b, a), 190), a, 6), {11: 80},
                            ("lightbulb",)),
        lambda a, b, c, r: ("THE HEAD, the heart on its mind, in sixteen beams", minded(2, ("white", c), 190, 16, (a, b), None),
                            {6: 175, 11: 70}, ("thinking_head",)),
        lambda a, b, c, r: ("word", b, P("spiral", 1, (a,), 70, y=215), ("spiral",),
                            ("a head going dizzy, the face spinning", P("dizzy", 2, (b, a), 210), {6: 160}, ("dizzy",))),
        lambda a, b, c, r: ("THE HEAD IN EVERY COLOUR, the heart on its mind, the A-Knot under it, in twenty-four beams",
                            minded(2, SIX, 190, 24, SIX, "white", each=True), {6: 200, 11: 60}, ("thinking_head", "knot")),
        lambda a, b, c, r: ("a spiral spinning in every colour", _r("spiral", 2, 210, a, b, r), {6: 205, 11: 60}, ("spiral",)),
        lambda a, b, c, r: ("THE HEAD, the spiral going round inside it, in twenty-eight beams of neon",
                            minded(1, ("white", a), 180, 28, (a, b, c), None), {6: 190, 11: 80}, ("thinking_head",)),
        lambda a, b, c, r: ("two arrows chasing each other round a circle, round and round", P("repeat", 2, (b, c), 210),
                            {6: 170, 11: 60}, ("repeat",)),
        lambda a, b, c, r: ("the eye looking about", P("eye", 1, (a, b), 220), {11: 150}, ("eye",)),
    ],
    "right": [
        lambda a, b, c, r: ("a dart misses the board and sticks in the wall", P("dartboard", 0, ("white", b), 210), {11: 70, 8: 140},
                            ("dartboard",)),
        lambda a, b, c, r: ("a question mark tipping one way and the other, in a ring of rays",
                            halo(P("question", 1, (b, a), 180), a, 8), {8: 165}, ("question",)),
        lambda a, b, c, r: ("a dart misses the board again, on the other side", P("dartboard", 0, (a, b), 220, mirror=True),
                            {11: 80, 6: 170}, ("dartboard",)),
        lambda a, b, c, r: ("a tangle, tumbling", P("scribble", 1, (a, b), 220), {7: 150, 8: 205}, ("scribble",)),
        lambda a, b, c, r: ("the dart lands in the outer ring: closer", P("dartboard", 1, (a, c), 210), {11: 80, 6: 180},
                            ("dartboard",)),
        lambda a, b, c, r: ("a hand thrown side to side", P("hand", 1, (a, b), 210), {11: 200, 6: 170}, ("hand",)),
        lambda a, b, c, r: ("A BULLSEYE at last, in every colour, the board flashing", R("dartboard", 2, 230), {6: 200, 11: 60},
                            ("dartboard",)),
        lambda a, b, c, r: ("a new tangle in every colour, tumbling", R("scribble", 2, 220), {7: 150, 8: 205}, ("scribble",)),
        lambda a, b, c, r: ("the dart in the ring again, from the other side", P("dartboard", 1, (a, c), 220, mirror=True),
                            {11: 80, 6: 190}, ("dartboard",)),
        lambda a, b, c, r: ("a question mark turning like a coin", P("question", 2, (a, b), 210), {8: 170}, ("question",)),
    ],
    "time": [
        lambda a, b, c, r: ("a wall clock, its hand jumping round", halo(P("wall_clock", 0, ("white", b), 180), a, 8),
                            {11: 60, 6: 180}, ("wall_clock",)),
        lambda a, b, c, r: ("an hourglass, the sand running, turning like a coin", P("hourglass", 1, (b, a), 220), {8: 150},
                            ("hourglass",)),
        lambda a, b, c, r: ("an alarm clock ringing and shaking", P("alarm_clock", 1, ("white", a), 220), {11: 200}, ("alarm_clock",)),
        lambda a, b, c, r: ("a stopwatch, its hand jumping round, in a ring of rays", halo(P("stopwatch", 2, (a, b), 180), b, 10),
                            {11: 60, 6: 180}, ("stopwatch",)),
        lambda a, b, c, r: ("word", a, P("wall_clock", 2, (b,), 70, y=215), ("wall_clock",),
                            ("a wristwatch turning like a coin", P("wristwatch", 1, (a, b), 210), {8: 150}, ("wristwatch",))),
        lambda a, b, c, r: ("a digital clock at midnight, spinning", P("digital_clock", 2, (a, b), 210), {6: 150}, ("digital_clock",)),
        lambda a, b, c, r: ("a wall clock in every colour, a minute to twelve", R("wall_clock", 3, 210), {11: 60, 6: 190},
                            ("wall_clock",)),
        lambda a, b, c, r: ("the hourglass run out, turning like a coin and spinning", _r("hourglass", 3, 210, a, b, r), {8: 160, 6: 190, 11: 60},
                            ("hourglass",)),
        lambda a, b, c, r: ("word", b, P("alarm_clock", 0, (a,), 70, y=215), ("alarm_clock",),
                            ("the sign for infinity, arrows running round it", P("infinity", 3, (a, b), 220), {11: 120}, ("infinity",))),
        lambda a, b, c, r: ("a wristwatch, its hand jumping round, turning like a coin", P("wristwatch", 3, (a, c), 210),
                            {8: 150, 11: 60}, ("wristwatch",)),
    ],
    "you": [
        lambda a, b, c, r: ("a small heart beating", P("heart", 0, (b, a), 200), {11: 80, 5: 110}, ("heart",)),
        lambda a, b, c, r: ("lips puckered, a little heart floating up", P("lips", 1, (a, b), 210), {11: 70}, ("lips",)),
        lambda a, b, c, r: ("word", b, P("heart", 0, (a,), 60, y=215), ("heart",),
                            ("a desk phone ringing", P("telephone", 1, (a, b), 210), {11: 70}, ("telephone",))),
        lambda a, b, c, r: ("a heart beating big, in a ring of rays", halo(P("heart", 1, ("white", a), 190), b, 10), {11: 60, 6: 180},
                            ("heart",)),
        lambda a, b, c, r: ("cupid's arrow flying at a heart", P("heart_arrow", 0, (a, b), 220), {11: 80, 10: 0}, ("heart_arrow",)),
        lambda a, b, c, r: ("a couple hand in hand", P("couple", 0, (a, b), 210), {8: 160}, ("couple",)),
        lambda a, b, c, r: ("cupid's arrow through the heart, in six rays", halo(P("heart_arrow", 1, ("white", c), 190), a, 6),
                            {11: 80, 6: 180}, ("heart_arrow",)),
        lambda a, b, c, r: ("the heart cracks, in a ring of rays", halo(P("heart", 2, (a, b), 190), b, 10), {11: 90, 6: 175}, ("heart",)),
        lambda a, b, c, r: ("word", b, P("telephone", 4, (a,), 70, y=215), ("telephone",),
                            ("a phone off the hook, picked up", P("telephone", 4, (a, b), 210), {11: 60, 8: 140}, ("telephone",))),
        lambda a, b, c, r: ("a couple twirling in every colour", R("couple", 1, 220), {8: 160, 11: 60}, ("couple",)),
        lambda a, b, c, r: ("word", "yellow", R("heart", 0, 60, y=215) if r else P("heart", 0, (a,), 60, y=215), ("heart",),
                            ("two wedding rings linked, the stone glinting", _r("rings", 1, 210, a, b, r), {8: 160}, ("rings",))),
        lambda a, b, c, r: ("cupid's arrow striking the heart, in neon", P("heart_arrow", 1, (a, c), 210), {11: 80, 6: 185},
                            ("heart_arrow",)),
        lambda a, b, c, r: ("two hands reaching to meet, a spark between them", P("touch", 3, (a, b), 220), {11: 36}, ("touch",)),
        lambda a, b, c, r: ("two wedding rings linked, turning like a coin, in a ring of rays", halo(P("rings", 0, (a, b), 180), c, 10),
                            {8: 160}, ("rings",)),
        lambda a, b, c, r: ("word", "red", P("heart_arrow", 1, (b,), 70, y=215), ("heart_arrow",),
                            ("a heart beating big, then bigger", P("heart", 1, (a, b), 220), {11: 60, 5: 110}, ("heart",))),
    ],
}


def _riser(s: Score, n: int, colours: tuple, named: str, beats: float = 4.0, beat: float = 2.0, k: int = 0) -> None:
    """A riser into the drop: a star going round in circles, strobing faster and faster."""
    shape = (motion.STAR12, motion.STAR8, motion.STAR7)[k % 3]
    s.rise(n, f"Riser: the thought going round faster and faster, a star strobing, {named}",
           lambda i: spec(shape, color=colours[i % len(colours)], rotate=(64 - 7 * i) % 65, zoom=230, hmove=200), beats, 0.3, 0.1, beat=beat)


def quatrains(s: Score, part: str, first: int, pals: list[tuple], fills: list, upto: int = 16) -> None:
    """The quatrain over bars first..first+upto-1, a line a bar (the line's treatment from `told`): an even bar's
    line on its bar line, then beams from beat 2.25 (`fills`, one per even bar: a beam pattern, a ("points", ...)
    or a (look id, colours[, motion]) tuple, with its label); an odd bar's line on its first sixteenth, held (a
    Program list needs about two and a half beats after a frame, so one list per two bars is what fits here)."""
    for k in range(upto):
        n = first + k
        if k > 0:            # the drop's first line is its hit
            s.line(f"{part}.{k}", pals[k // 4])
        if k % 2 == 0 and fills[k // 2] is not None:
            label, specs = fills[k // 2]
            s.run(n, label, specs, 2.0, beat=2.25)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-8: the sung intro, violet and cyan, night thoughts: the quatrain twice and its last line again, a
    picture on every line and beams in the haze between (one beam, a sweep, a cone, loops)."""
    vc = ("purple", "cyan")
    m = motion
    s.dark(-1.4, "dark")
    for k in range(9):
        s.line(f"i.{k}", vc, beat=0.0 if k == 0 else None)
        fill = {0: ("Intro, in the haze: a beam sweeping the room, violet", ("haze:beam_sweep", vc, {9: 170, 11: 60})),
                2: ("Intro, THOUGHT LOOPS: a line going round in circles, violet and cyan", loops(m.LINE, VIOLET, CYAN, 0)),
                4: ("Intro: the A-Knot in a gradient, violet and cyan, a slow wave through it", ("logo:knot_gradient", vc)),
                6: ("Intro: a ring closing faster and faster, violet and cyan", ("seq:iris", vc))}.get(k)
        if fill is not None:
            s.run(k, fill[0], fill[1], 2.0, beat=2.25)


def _build(s: Score) -> None:
    """Bars 8-15: the build, violet, blue and white, the thought turning over: loops; the A-Knot drawing itself in;
    twelve markers ticking round; a spirograph; the A-Knot in a viewfinder; the projector's own green cube turning;
    the riser into drop 1."""
    vb = ("purple", "blue")
    m = motion
    s.run(8, "Build, THOUGHT LOOPS: a pentagon going round in circles, violet and blue", loops(m.PENTAGON, VIOLET, BLUE, 2), 2.5, beat=2.5)
    s.pic(9, 1.0, "Build: the A-Knot draws itself in, white (brand.knot_partial)", brand.knot_partial(0.6, "white"), {6: 190, 11: 90},
          names=("knot",))
    s.look(9, 3.5, "seq:seconds_ring", "Build: twelve markers ticking round, violet and blue", 2.5, colors=vb)
    s.look(10, 3.0, "geo:spirograph_8_3", "Build, THOUGHT LOOPS: a spirograph of light turning, violet", 3.0, colors=vb,
           motion_={6: 190, 11: 100})
    s.look(11, 2.0, "logo:knot_viewfinder", "Build: the A-Knot in a viewfinder, white and violet", 2.5, colors=("white", "purple"),
           names=("knot",))
    s.look(*PROGS[0], "prog:animation_b:11", "Build, the thought turning over: the projector's own green 3D cube, full size", 8,
           names=("cube",), colors=("green", "white"))
    _riser(s, 14, (VIOLET, WHITE, GREEN), "violet, white and green", 6.0, 1.0, k=0)


def _drop1(s: Score) -> None:
    """Bars 16-31: DROP 1, green and white, then green and gold: the quatrain four times, a line a bar, the heart on
    the head's mind on the hit; beams after every other line."""
    m = motion
    gw, gy = ("green", "white", "cyan"), ("green", "yellow", "white")
    s.hit(16, "DROP 1: THE HEAD, the heart on its mind, the A-Knot under it, in twelve beams, green and white",
          minded(2, ("white", "green"), 200, 12, ("green", "white")), {6: 170, 11: 60}, names=("thinking_head", "knot"), role="a.0")
    s.told["mind"] += 1
    fills = [
        ("Drop 1, THOUGHT LOOPS: a star going round in circles, green and white", loops(m.STAR8, GREEN, WHITE, 0)),
        ("Drop 1: a kaleidoscope of flowers stepping round, green", ("seq:kaleidoscope", ("green", "white"))),
        ("Drop 1: a lattice of beams flipping, green and white", m.busy(m.lattice(GREEN, WHITE, 1), "flip")),
        ("Drop 1, THOUGHT LOOPS: a cross going round in circles, green and cyan", loops(m.CROSS, GREEN, CYAN, 1)),
    ]
    fills += [
        ("Drop 1: flying down a tunnel of beams, green and gold", ("reel:tunnel", ("green", "yellow"))),
        ("Drop 1: a star pumping, green and gold", ("reel:star_pump", ("green", "yellow"))),
        ("Drop 1: gates rushing at you, green and gold", m.busy(m.gate_rush(GREEN, GOLD, 1))),
        ("Drop 1, THOUGHT LOOPS: seven beams going round in circles, gold and green", loops(m.STAR7, GOLD, GREEN, 3)),
    ]
    quatrains(s, "a", 16, [gw, gw, gy, gy], fills)


def _chop1(s: Score) -> None:
    """Bars 32-39: drop 1 goes on, red and white, it's you: the last line chopped on the off-beat; the projector's
    own calendar flipping (all the time); the A-Knot in a hexagon; the beams taken away into the haze."""
    m = motion
    rw = ("red", "white")
    s.line("ay.0", rw)
    s.look(*PROGS[1], "prog:animation_a:12", "Chop, all the time: the projector's own calendar flipping, full size", 8,
           names=("calendar",), colors=rw)
    s.look(35, 0.0, "logo:knot_hexagon", "Chop: the A-Knot in a hexagon, red and white, turning", 2.5, colors=rw, names=("knot",))
    s.lit(35, "Chop, THOUGHT LOOPS: twelve beams going round in circles, red and white", loops(m.STAR12, RED, WHITE, 0), 3.0, beat=2.5)
    s.line("ay.1", rw)
    s.lit(37, "Chop: a curtain of beams, red and white, flipping", m.busy(m.curtain(RED, WHITE, 1), "flip"), 2.0, beat=0.0)
    if hazy(16):
        s.look(37, 2.0, "haze:light_sheet_sweep", "Chop, in the haze: a sheet of light sweeping up the room, white (the drop's haze draw)",
               3, colors=("white", "red"), motion_={10: 200})
    else:
        s.look(37, 2.0, "geo:pentagram", "Chop, THOUGHT LOOPS: a pentagram drawn in one line, turning, red", 3, colors=rw,
               motion_={6: 190, 7: 165, 11: 100})
    s.look(38, 1.0, "seq:fan_build", "Chop: beams multiplying into a spinning star, red and white", 3.0, colors=rw)
    s.lit(39, "Chop thins, THOUGHT LOOPS: one sheet going round in circles, white and red", loops(m.LINE, WHITE, RED, 3), 3.0, beat=0.0)


def _haze(s: Score) -> None:
    """Bars 39.75-48: THE HAZE SECTION. No bass, the chords alone: blue and cyan; no picture and no word, only beams
    in the haze, a new one every bar or so, slow sweeps, long lines, few points; the riser into the peak."""
    ice, blu = ("cyan", "white"), ("blue", "cyan")
    m = motion
    s.look(39, 3.0, "reel:one_beam", "Breakdown, in the haze: one beam sweeping across the room, cyan", 4, colors=ice)
    s.look(40, 3.0, "haze:laser_harp", "Breakdown, in the haze: a harp of beams, cyan", 3, colors=ice)
    s.look(41, 2.0, "haze:searchlights", "Breakdown, in the haze: searchlights crossing the room, blue", 3, colors=blu)
    s.look(42, 1.0, "haze:corkscrew", "Breakdown, in the haze: a corkscrew of light turning, cyan", 2.5, colors=ice)
    s.look(42, 3.5, "reel:scissor", "Breakdown, in the haze: beams scissoring, blue and cyan", 3.0, colors=blu)
    s.look(43, 2.5, "haze:fan_swing", "Breakdown, in the haze: a fan swinging open and shut, cyan", 3, colors=ice)
    s.look(44, 1.5, "haze:ladder_climb", "Breakdown, in the haze: a ladder of light climbing, blue", 2.5, colors=blu)
    s.lit(45, "Breakdown, in the haze, THOUGHT LOOPS: one sheet going round in circles, cyan and blue", loops(m.LINE, CYAN, BLUE, 1), 2.0,
          beat=0.0)
    s.look(45, 2.0, "haze:breathing_cone", "Breakdown, in the haze: a cone of light breathing, cyan", 4, colors=ice)
    _riser(s, 46, (BLUE, CYAN, WHITE), "blue, cyan and white", 6.0, 2.0, k=1)


def _drop2(s: Score) -> None:
    """Bars 48-63: DROP 2, THE PEAK: the head in every colour on the hit; the bullseye; the quatrain four times, a
    line a bar, every colour for two quatrains, then neon violet, red and gold; the drop's haze draw."""
    m = motion
    neon = ("purple", "red", "yellow")
    s.hit(48, "THE RAINBOW AT LAST: THE HEAD IN EVERY COLOUR, the heart on its mind, the A-Knot under it, in twenty-four beams",
          minded(2, SIX, 190, 24, SIX, "white", each=True), {6: 200, 11: 60}, names=("thinking_head", "knot"), role="b.0")
    s.told["mind"] += 1
    quatrains(s, "b", 48, [SIX, SIX, neon, neon], [
        ("Peak: the star strobing and pumping, every colour", m.strobe(m.busy(m.rainbow(m.star_strobe, 1)))),
        ("Peak: the A-Knot in every colour, turning", ("logo:knot_rainbow", SIX, {8: 185, 11: 80})),
        ("Peak, THOUGHT LOOPS: twelve beams going round in circles, every colour, the colour chase running",
         m.rainbow(lambda a, b, k: loops(m.STAR12, a, b, k), 1)),
        None,                # the next line's word gets the room
        ("Drop 2: a star bursting, violet and gold", ("reel:star_burst", ("purple", "yellow"))),
        ("Drop 2: stars chasing, violet and gold, twisting", m.busy(m.star_chase(VIOLET, GOLD, 1), "twist")),
        ("Drop 2, in the haze: a harp of beams sweeping the room, gold and violet (the drop's haze draw)",
         ("haze:harp_sweep", ("yellow", "purple"), {9: 210, 11: 120}))
        if hazy(48) else ("Drop 2: nested hexagons turning, gold", ("geo:nested_hexagons", ("yellow", "red"), {6: 190, 11: 100})),
        ("Drop 2: a twisting tunnel of polygons, red and gold", ("seq:octagon_gate", ("red", "yellow"))),
    ])


def _chop2(s: Score) -> None:
    """Bars 64-71: drop 2 goes on, red, white and gold, it's you: the last line chopped on the off-beat; the
    projector's own dancer with sparks; the A-Knot framed by a ring; a heart beating; THE ANSWER: two heads facing,
    the heart between them, in thirty-two beams of every colour; the A-Knot radiating rays."""
    m = motion
    rwg = ("red", "white", "yellow")
    s.line("by.0", rwg)
    s.look(*PROGS[2], "prog:animation_b:8", "Chop, it's you: the projector's own dancer with sparks, full size", 8,
           names=("dancer",), colors=("red", "yellow"))
    s.look(67, 0.0, "logo:knot_diamond", "Chop: the A-Knot in a diamond, red and white, tumbling", 2.5, colors=("red", "white"), names=("knot",))
    s.lit(67, "Chop, THOUGHT LOOPS: seven beams going round in circles, every colour, the colour chase running",
          m.rainbow(lambda a, b, k: loops(m.STAR7, a, b, k), 1), 3.0, beat=2.5)
    s.line("by.1", rwg)
    s.lit(69, "Chop, it's you, THOUGHT LOOPS: a star going round in circles, every colour, twisting",
          m.busy(m.rainbow(lambda a, b, k: loops(m.STAR5, a, b, k), 3), "twist"), 4.0)
    s.pic(70, 0.0, "THE ANSWER: TWO HEADS FACING EACH OTHER, the heart between them, in thirty-two beams of every colour",
          R("thinking_head", 3, 200) + m.radial(32, SIX, 335, 270), {6: 185, 11: 70}, names=("thinking_head",))
    s.look(71, 0.0, "logo:knot_halo", "The end: the A-Knot radiating rays, white and gold", 5, colors=("white", "yellow"), names=("knot",))


def _end(s: Score) -> None:
    """Bars 72-76: the credits, white and gold: SHIFT K3Y, then the title on two lines; dark before the song stops."""
    credit = motion.lettering(CREDITS[0], "Futural", "white", 170, budget=96, width=330)
    s.pic(72, 1.0, f"Credit: '{CREDITS[0]}' rising out of three thought bubbles (Futural, white)",
          art.shift(credit, dy=30) + thought("yellow", -230, -200), {11: 90}, text=CREDITS[0], names=(), least=0.6)
    top, low = CREDIT_TITLE.rsplit(" ", 1)               # two lines, so the title reads as big as the artist
    title = (motion.lettering(top, "Futural", "champagne", 150, budget=56, width=300, y=125)
             + motion.lettering(low, "Futural", "champagne", 150, budget=56, width=300, y=-55))
    s.pic(74, 1.0, f"The title: '{CREDIT_TITLE}' on two lines (Futural, champagne)", title, {11: 90}, text=CREDIT_TITLE,
          names=(), least=0.6)
    s.dark(DURATION - 0.75, "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame replaced within a bar and a half (it is caught mid-pulse on the
    real laser, as a dot); a frame that would be left still gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
    for cue in built:
        if cue.kind == show.FRAME:
            c = list(cue.cnf or [0] * 13)
            if not (c[SIZE] or c[11] or any(v >= 128 for v in c[6:11])):
                c[11] = 60
            cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    _kit()
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _build(s)
    _drop1(s)
    _chop1(s)
    _haze(s)
    _drop2(s)
    _chop2(s)
    _end(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def main(argv: list[str]) -> None:
    """python -m shows.tracks.on_my_mind [page] [--sheet|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/on-my-mind-icons.png"))
        return
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in argv else None)
    if "--slots" in argv:
        print(slot_report(pasted, words="--no-words" not in argv))
    elif "--missed" in argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
