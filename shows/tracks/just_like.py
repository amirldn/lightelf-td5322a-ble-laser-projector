"""Just Like by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/just-like.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/just-like-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 131.999 BPM, bar one at 1.839 s, so bar n starts at 1.839 + 1.81819 n seconds; bar -1 (from 0.021 s) is
a pickup bar of kick alone. The analyser's tempo is right this time (a house edit at 132, not double or half): the
kick-fitted grid (tools.beatgrid) holds from the first kick at 0.021 s to the last bar, and every change in the
song sits on a bar line that is a multiple of eight bars from 1.839 s, which is why that is bar 0 and not the
analyser's 0.021 s (its bar 1): the riff comes in at bar 8 (the mids jump from 0.13 to 0.22), the bass leaves at
16 and 64 (0.31 to 0.11), the kick builds back at 24 and 72, the bass drops out for bars 31, 47, 79 and 95 (to
0.01-0.07) and lands again at 32, 48, 80 and 96 (0.35-0.41), and the song stops dead at the end of bar 111.

THE SONG, as whole bars (an MPH house edit of a pop song: a riff, a sung verse in each breakdown, a pre-chorus
over each build, the chorus's wordless hook over the second half of each drop):

    bar   -1      the kick alone
    bars   0-7    the groove: kick and bass, nobody sings
    bars   8-15   THE RIFF comes in over it (the hook's tune, played)
    bars  16-23   VERSE 1 over pads, the bass out (lines 1-4 of the page)
    bars  24-31   PRE-CHORUS 1 over the kick building back (lines 5-9); bar 31 is the gap
    bars  32-47   DROP 1: the riff and the bass; a sung line falls in the gap at bar 47 (line 18)
    bars  48-55   THE CHORUS: the wordless hook sung a line a bar (lines 10-17)
    bars  56-63   the riff again, nobody sings
    bars  64-71   VERSE 2, the bass out (lines 19-22)
    bars  72-79   PRE-CHORUS 2 over the build (lines 23-27); bar 79 is the gap
    bars  80-95   DROP 2: the hook line called every four bars (lines 28, 29, 43, 44); a line in the gap at 95
                  (line 41)
    bars  96-103  THE CHORUS again, the same take: THE PEAK (lines 30-36 and 42)
    bars 104-111  the riff to the end; the song stops at 205.5 s

THE STORY the pictures tell: hero stories set against an ordinary love. The lead is THE
READER and the BOOK OF LEGENDS, which opens at the start and shuts at the end.
  * Bars -1-7 are THE HAZE SECTION, blue and cyan: beams in the air and no picture (a portal breathing, a curtain,
    a swell rolling, scissors, a corkscrew, a ladder of light, the A-Knot framed in a ring of beams, a harp swept).
  * The riff (8-15), gold and white: the book shut, then open; a Greek temple; THE MOTIF is first drawn, an empty
    hero's crest, small, in gold rays; light rising out of the book; the A-Knot in a viewfinder; comic panels.
  * Verse 1 (16-23), red, gold and white: a page turning and the line's word set like a book's title; a Greek
    helmet and a gold coin (the old heroes); a spider's web, a bat, a POW burst (comic-book
    heroes); a figure with a question mark for a head (an ordinary person); the crest with a star on it.
  * Pre-chorus 1 (24-31), violet and white: the globe with a flight path round it, two dice tumbling (travel and
    chance); a present (a plain gift); a hero flying, then a fairy-tale castle; a couple hand in
    hand, then lips (an ordinary love); THE MOTIF with a heart on it instead of a star, and the title for the first
    time; a riser into the dark.
  * Drop 1 (32-47), red, blue and white, a comic book: the A-Knot draws itself in inside the crest in twenty beams;
    the hero flying flat out with speed lines; POW; a bat; the knot in a diamond; the web; the helmet; a cube; the
    crest with its star; the line sung in the gap gets the title.
  * The chorus (48-55), cyan and gold, led in by the title on the line sung in the gap (no blackout: the voice
    leads straight into the hit): THE MOTIF with wings, in rays, a note either side; the wordless hook as call and
    response, a picture on each call (the couple, sparkles, the title, a note, the couple twirling, the dancer,
    the crest) and a frame of beams two beats later for the answer; then (56-63) the projector's own WORLD MAP
    for two bars (travel), a horizon grid with the hero flying over it, the A-Knot in crossed
    beams, the globe with a heart, shapes growing sides, a square dancing on the quarter beats.
  * Verse 2 (64-71), blue and white: one sheet of light turning; the book again, open; the stone tablets and the
    eclipse; the projector's own LIGHTNING for the strong hero; the cape dropped on the floor beside an
    ordinary person (the hero costume put down) and the crest doubled, cold blue.
  * Pre-chorus 2 (72-79), violet and gold: a heart pinned to the globe; the present opened; the castle; the couple
    twirling; the A-Knot turning; the title a third way; a riser.
  * Drop 2 (80-95), green, gold and white: the crest with its heart in thirty beams; the title; the hero flying;
    the projector's own HEXAGON TUNNEL for two bars; a HAZE SWEEP between the pictures (this drop drew one); the
    A-Knot in a hexagon; the couple in rays; the line in the gap.
  * The peak (96-103) is THE RAINBOW: the winged crest in every colour in a burst of thirty beams, out of a riser
    and the line in the gap; the hook as call and response in every colour, the answers drawn beams of every
    colour (rays, stars, crossing fans, floors of light); a haze sweep; the title in ten rainbow rays.
  * The outro (104-111), gold and white, answers the riff: the couple under the heart crest, the book shut; the
    credits (MPH, then the title); THE MOTIF drawing itself in beside the A-Knot drawing itself in. Dark.
  * THE MOTIF: THE HERO'S CREST (a new picture, `hero_crest`): empty and small, gold (bar 12); with a star, in red
    rays (23); with a heart, under the title (30); round the knot in twenty beams (32); winged, in cyan rays (48);
    doubled, cold blue (71); with its heart in thirty beams (80); winged in every colour in thirty rainbow beams
    (96); drawing itself in beside the knot at the very end (110).
  * The title comes back eight times, never the same way (`the_word`).

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the line's words are set like the title of a
chapter in an old book: TIMES ITALIC in one colour between two short rules (`storybook`; the plain face only
where a frame has too little room for the italic to read), the title in plain capitals; the palette is the comic book's (red, blue and gold for the heroes) round a gold storybook and a cold
blue second verse; the signature effect family is THE COMIC PANEL: speed lines, POW bursts, nested squares and
cubes, a horizon grid, stars of nine points, a gem, a lissajous of five and four, beam
lists of ladders, rails, curtains, scissors, gates and crossing clicks (the beam patterns and geometry the recent
songs did not lean on), and haze looks they did not use (a portal, a rolling swell, a corkscrew, a sunburst, a
harp swept). Library looks are placed with `Score.lib`, which tags each cue with its id (`look`). A haze sweep in
a drop is a 1-in-3 draw per drop from a fixed seed (HAZE_SWEEPS): drop 2 and the peak drew one.

COLOUR, a plan per section: blue and cyan (the haze); gold and white (the riff); red, gold and white (verse 1);
violet and white (pre-chorus 1); red, blue and white (drop 1); cyan and gold (the chorus); blue and white (verse 2);
violet and gold (pre-chorus 2); green, gold and white (drop 2); THE WHOLE RAINBOW only from bar 96 (PEAK); gold
and white for the outro and the credits.

CREDITS: MPH, then the title, JUST LIKE, each two bars in Roman Duplex, gold and white, between rules of light; the
crest and the knot drawing themselves in; dark before the song stops.

Where the words go was measured on the song, and it is the weakest part of this show. The voice could not be cut
cleanly out of this mix (the riff sits in the voice's band; a pitch tracker found no steady melody), so the lines
were placed from three readings: the harmonic part's energy in the voice band per sixteenth (librosa hpss), the
part that does not repeat (librosa's nearest-neighbour filter, the looped music taken away), and the bars of the
drops that differ from their copies (drop 2 against drop 1: the hook line is there at beat 1.75 or 1.25 of bars 80,
84, 88 and 92 and nowhere in drop 1). The chorus's line-a-bar shape (two steps a bar, at beats 1.25 and 2.25) and
the sung lines in the gaps at bars 47 and 95 (the voice's harmonics bend with vibrato, plain in a spectrogram) are
good to a sixteenth; the verse and pre-chorus lines are dealt to the strongest steps in those curves by their
order and are good to about a beat. The page's bridge (lines 37-40) is not in this edit.
`.venv/bin/python -m shows.tracks.just_like --slots --no-words` prints where each line lands without it.
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, library, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import just_like as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Just Like"
ARTIST = "MPH"
CREDITS = ("MPH",)
CREDIT_TITLE = "JUST LIKE"
AUDIO = "music/just-like.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "just-like-lyrics.txt"
DURATION = 205.455

BPM = 131.999
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.839                     # bar 0: the fifth beat of the kick-fitted grid (bar -1 is the kick's pickup bar)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: beams in the haze"), (8, "THE RIFF: the book of legends"), (16, "VERSE 1: the heroes"),
    (24, "PRE-CHORUS 1: the wish"), (32, "DROP 1: the comic book"), (48, "THE CHORUS: the hook"),
    (56, "the riff: the world"), (64, "VERSE 2: the eclipse"), (72, "PRE-CHORUS 2"), (80, "DROP 2"),
    (96, "THE PEAK: RAINBOW"), (104, "outro: the book shuts, credits")]
DROPS = (32, 48, 80, 96)                       # the hits: 32 and 80 out of the dark, 48 and 96 out of the gap's line
PEAK = 96                                      # the rainbow waits for this bar
MOTIF = (12, 23, 30, 32, 48, 71, 80, 96, 110)  # where THE CREST comes back
HAZE_BARS = (-1, 8)                            # the haze section: beams in the air, no picture
BUILTINS = ((56, 58), (67.75, 70), (90, 92.3125))   # the projector's own animations (bars): not judged by video
BLACKOUT = 0.72
WORD = TITLE.upper()                           # the title
OWN_WORDS = (WORD, CREDIT_TITLE)               # plus CREDITS
FONT = "Times Italic"                          # the line's words: a chapter title in an old book (`storybook`)
BLOCK = "Futural"                              # the title: plain capitals
CREDIT_FONT = "Roman Duplex"                   # the credits
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((8, 16, 180), (16, 24, 165), (24, 64, 210), (64, 72, 195), (72, 112, 225))   # where still pictures turn like a coin, how fast
HAZE_SWEEPS = {n: random.Random(f"just-like:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 185                               # the least sway a frame has anywhere else
WORD_SWAY = 215                                # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 230}                      # the credits sway (no pulse: each lives two bars, then the next)
CREDIT_BUDGET = 110                            # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)).
ONSETS = {
    "v": [(17, 0.0, 5.0, 0), (18, 1.5, 6.0, 1), (19, 3.0, 8.0, 2), (22, 0.0, 6.0, 3)],
    "p": [(24, 3.0, 5.0, 4), (26, 0.25, 7.0, 5), (28, 0.75, 3.5, 6), (29, 0.75, 4.0, 7), (30, 0.25, 5.0, 8)],
    "c": [(47, 0.0, 2.0, 17), (48, 1.25, 2.0, 9), (49, 1.25, 2.0, 10), (50, 1.25, 2.0, 11), (51, 0.75, 3.0, 12),
          (52, 1.25, 2.0, 13), (53, 1.25, 2.0, 14), (54, 1.25, 2.0, 15), (55, 0.75, 3.0, 16)],
    "w": [(65, 0.0, 5.0, 18), (66, 1.5, 6.0, 19), (67, 3.0, 8.0, 20), (70, 0.0, 6.0, 21)],
    "q": [(72, 2.5, 3.0, 22), (73, 2.25, 3.0, 23), (74, 2.25, 3.0, 24), (75, 0.25, 6.0, 25), (77, 0.0, 5.0, 26)],
    "e": [(80, 1.75, 4.0, 27), (84, 1.75, 4.0, 28), (88, 1.25, 4.0, 42), (92, 1.25, 4.0, 43)],
    "r": [(95, 0.0, 2.0, 40), (96, 1.25, 2.0, 29), (97, 1.25, 2.0, 30), (98, 1.25, 2.0, 31), (99, 0.75, 3.0, 32),
          (100, 1.25, 2.0, 33), (101, 1.25, 2.0, 34), (102, 1.25, 2.0, 35), (103, 0.75, 3.0, 41)],
}
PAGE_LINES = 44                                # the page's lines
NOT_IN_THIS_EDIT = (36, 37, 38, 39)            # the bridge: the edit leaves it out


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the comic book' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice: where words go ----------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line in time order."""
    return [Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
            for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)]


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/just-like-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The line slots with their words, and notes about anything that had no slot. The page has no section
    headers; its lines are dealt by their place on the page (PAGE).
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    used = set(PAGE.values())
    notes = [f"line {k + 1} of the page: " + ("the bridge, which this edit leaves out" if k in NOT_IN_THIS_EDIT else "no slot")
             for k in range(len(lines)) if k not in used]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'line':6} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:6} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   {PAGE[s.role] + 1:4d}  "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default; a hyphenated word counts as two), clean, or None."""
    words = [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def _mv(stroke, dx=0.0, dy=0.0, s=1.0, sx=1.0):
    return [[round(dx + x * s * sx), round(dy + y * s)] for x, y in stroke]


def open_book(k: int = 0) -> list:
    """An old book: 0 shut, seen at an angle; 1 open, lines of text on both pages; 2 open with a page turning
    over; 3 open with light rising out of it (a story coming to life)."""
    k %= 4
    if k == 0:
        return [(0, [[-70, -60], [50, -76], [80, 40], [-40, 56], [-70, -60]]), (0, [[-70, -60], [-74, -46], [44, -62], [50, -76]]),
                (1, [[-36, 0], [36, -10]]), (1, [[-28, 18], [28, 10]])]
    left = [[0, -50], [-40, -40], [-96, -50], [-96, 40], [-40, 50], [0, 40]]
    right = [[0, 40], [40, 50], [96, 40], [96, -50], [40, -40], [0, -50]]
    out = [(0, left + right[1:]), (0, [[0, 40], [0, -50]])]
    text = [(1, [[-80, y], [-16, y + 6]]) for y in (16, -6, -28)] + [(1, [[16, y + 6], [80, y]]) for y in (16, -6, -28)]
    if k == 1:
        return out + text
    if k == 2:
        page = [[0, 40], [30, 84], [64, 96], [74, 60], [44, 50], [4, -42]]
        return out + text[:3] + [(1, page)]
    rays = [(1, [[0, 58], [0, 98]]), (1, [[-22, 54], [-52, 92]]), (1, [[22, 54], [52, 92]])]
    return out + text[:2] + text[3:5] + rays + [(1, _mv([[-8, 78], [0, 90], [8, 78], [0, 66], [-8, 78]], dx=-66))]


def _shield() -> list:
    """A hero's shield: a flat top with notched corners, curved sides down to a point."""
    return [[-70, 80], [-30, 70], [0, 84], [30, 70], [70, 80], [76, 20], [62, -30], [34, -70], [0, -96],
            [-34, -70], [-62, -30], [-76, 20], [-70, 80]]


def _star(r: float = 40, cx: float = 0, cy: float = 0, turn: float = 90) -> list:
    pts = []
    for i in range(11):
        a = math.radians(turn + 144 * i)
        pts.append([round(cx + r * math.cos(a)), round(cy + r * math.sin(a))])
    return pts


def _small_heart(s: float = 0.42, dy: float = 0) -> list:
    out = []
    for i in range(13):
        t = math.pi + 2 * math.pi * i / 12
        out.append([round(16 * math.sin(t) ** 3 * 5.6 * s), round(((13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t)
                                                                    - math.cos(4 * t)) * 5.6 + 12) * s + dy)])
    return out


def hero_crest(k: int = 0) -> list:
    """A hero's crest: 0 the shield, empty; 1 a star on it (the heroes of the legends); 2 a heart on it instead
    (love as the power); 3 the heart on it and a wing either side (it takes off)."""
    k %= 4
    out = [(0, _shield())]
    if k == 0:
        return out
    if k == 1:
        return out + [(1, _star(42, 0, 4))]
    heart = [(1, _small_heart(0.46, -6))]
    if k == 2:
        return out + heart
    wing = [[78, 40], [100, 64], [98, 36], [100, 14], [94, -4], [76, -2]]
    return _all(out + heart, scale=0.8) + [(1, _mv(wing, s=0.95, dx=-6)), (1, _mv(wing, s=0.95, sx=-1, dx=6))]


def greek_helmet(k: int = 0) -> list:
    """A crested Greek helmet seen side on, facing right (a hero of the old legends): 0 the bronze helmet, its eye
    slot and cheek guard, the horsehair crest along the top; 1 the crest blown back and a glint on the bronze."""
    shell = [[-62, -76], [-70, -10], [-56, 34], [-20, 56], [24, 54], [56, 30], [66, 0], [36, -4], [34, -16], [66, -20],
             [60, -60], [40, -84], [20, -60], [16, -30], [-20, -40], [-30, -76], [-62, -76]]
    crest = [[-66, 20], [-70, 66], [-40, 88], [0, 96], [40, 84], [58, 50]] if k % 2 == 0 else \
        [[-66, 20], [-96, 56], [-70, 82], [-24, 96], [30, 90], [58, 50]]
    out = [(0, shell), (1, crest), (1, [[-56, 40], [-40, 74]]), (1, [[-20, 58], [-6, 88]]), (1, [[20, 56], [30, 84]])]
    if k % 2:
        out += [(1, [[74, 46], [92, 64]]), (1, [[80, 20], [100, 24]])]
    return out


def spider_web(k: int = 0) -> list:
    """A spider's web: 0 the web, eight spokes and two rings; 1 a spider dropping on its thread in front of it."""
    spokes = [(0, [[round(96 * math.cos(math.radians(a))), round(96 * math.sin(math.radians(a)))],
                   [round(-96 * math.cos(math.radians(a))), round(-96 * math.sin(math.radians(a)))]]) for a in (0, 45, 90, 135)]
    ring = lambda r: [[round(r * math.cos(math.radians(a))), round(r * math.sin(math.radians(a)))] for a in range(0, 361, 45)]
    out = spokes + [(0, ring(40)), (0, ring(74))]
    if k % 2 == 0:
        return out
    spider = [(1, [[30, 96], [30, 10]]), (1, _arc(30, -2, 12, 14, 90, 450, 6))] + \
             [(1, [[30 + sx * 10, -2 + dy], [30 + sx * 26, 8 + dy * 2]]) for sx in (-1, 1) for dy in (-6, 6)]
    return _all(out, scale=0.9) + spider


def bat_flight(k: int = 0) -> list:
    """A bat in flight: 0 its wings spread up, scalloped; 1 its wings beating down."""
    up = k % 2 == 0
    tip = 70 if up else -20
    wing = [[8, 6], [30, 30], [60, tip - 10 if up else 10], [96, tip], [78, tip - 26 if up else -42], [60, tip - 34 if up else -30],
            [44, tip - 50 if up else -46], [26, -10], [8, -10]]
    body = [[-8, 6], [-10, 22], [-4, 16], [4, 16], [10, 22], [8, 6], [6, -20], [0, -28], [-6, -20], [-8, 6]]
    return [(0, wing), (0, _mv(wing, sx=-1)), (1, body)]


def gift_box(k: int = 0) -> list:
    """A present: 0 a box tied with a ribbon and a bow; 1 the lid lifted off and light coming out."""
    box = [[-70, -90], [70, -90], [70, 10], [-70, 10], [-70, -90]]
    ribbon = [(1, [[0, -90], [0, 10]])]
    lift = 0 if k % 2 == 0 else 40
    lid = [[-80, 10 + lift], [80, 10 + lift], [80, 36 + lift], [-80, 36 + lift], [-80, 10 + lift]]
    bow = [[0, 36 + lift], [-34, 64 + lift], [-40, 40 + lift], [0, 36 + lift], [34, 64 + lift], [40, 40 + lift], [0, 36 + lift]]
    out = [(0, box), (0, lid)] + ribbon + [(1, bow)]
    if k % 2:
        out += [(1, [[-40, 20], [-60, 44]]), (1, [[40, 20], [60, 44]]), (1, [[0, 18], [0, 40]])]
    return out


def caped_hero(k: int = 0) -> list:
    """A hero in a cape: 0 standing, fists on the hips, the cape flying out behind; 1 flying flat out, one arm
    ahead, the cape streaming; 2 an ordinary person, the cape dropped on the floor beside them."""
    k %= 3
    if k == 0:
        body = [(0, [[-26, -96], [0, -20], [26, -96]]), (0, [[0, -20], [0, 44]]),
                (0, [[0, 34], [-30, 16], [-14, -2], [0, 4]]), (0, [[0, 34], [30, 16], [14, -2], [0, 4]]),
                (0, _arc(0, 66, 20, 20, 90, 450, 6))]
        cape = [(1, [[-12, 40], [-70, -56], [-44, -48], [-36, -74], [-8, 26]])]
        return body + cape
    if k == 1:
        body = [(0, [[-96, -4], [-30, 0], [40, 0]]), (0, [[-96, -20], [-30, -6]]), (0, [[40, 0], [96, 10]]),
                (0, _arc(60, 18, 16, 16, 0, 360, 6))]
        cape = [(1, [[40, 8], [0, 46], [-50, 40], [-36, 26], [-84, 24], [-24, 6]])]
        speed = [(1, [[-100, 60], [-60, 60]]), (1, [[-100, -50], [-70, -50]])]
        return body + cape + speed
    person = icons.ICONS["person"].draw(0)
    cape = [(1, [[16, -96], [44, -80], [80, -90], [98, -78], [64, -70], [30, -84]])]
    return _all(person, dx=-26, scale=0.92) + cape


def fairy_castle(k: int = 0) -> list:
    """A fairy-tale castle: two towers with pointed roofs, battlements and a gate between them; 0 still; 1 the
    flag on the tall tower flying and a star over it."""
    left = [[-80, -96], [-80, 30], [-90, 30], [-62, 84], [-34, 30], [-44, 30], [-44, -96]]
    right = [[44, -96], [44, 20], [34, 20], [62, 70], [90, 20], [80, 20], [80, -96]]
    wall = [[-44, 0], [-30, 0], [-30, 16], [-10, 16], [-10, 0], [10, 0], [10, 16], [30, 16], [30, 0], [44, 0]]
    gate = [[-16, -96], [-16, -50]] + _arc(0, -50, 16, 16, 180, 0, 4) + [[16, -96]]
    out = [(0, left), (0, right), (0, wall), (0, [[-44, -96], [44, -96]]), (1, [[round(x), round(y)] for x, y in gate])]
    flag = [[-62, 84], [-62, 100], [-36, 94] if k % 2 else [-40, 90], [-62, 88]]
    out += [(1, flag)]
    if k % 2:
        out += [(1, _star(14, 70, 92))]
    return out


def stone_tablets(k: int = 0) -> list:
    """Two stone tablets, rounded at the top, lines of writing on them; 1 glowing (rays)."""
    def tablet(dx):
        return [[dx - 40, -90], [dx - 40, 40]] + [[round(x), round(y)] for x, y in _arc(dx, 40, 40, 40, 180, 0, 6)] + [[dx + 40, -90], [dx - 40, -90]]
    out = [(0, tablet(-44)), (0, tablet(44))] + [(1, [[x - 26, y], [x + 26, y]]) for x in (-44, 44) for y in (30, 0, -30)]
    if k % 2 == 0:
        return out
    rays = [(1, [[round(98 * math.cos(math.radians(a))), round(98 * math.sin(math.radians(a)))],
                 [round(84 * math.cos(math.radians(a))), round(84 * math.sin(math.radians(a)))]]) for a in (30, 90, 150)]
    return _all(out, scale=0.74) + rays


def eclipse(k: int = 0) -> list:
    """The moon passing over the sun: 0 the sun, rays round it; 1 the moon half across it, a crescent of sun
    left; 2 the total eclipse: a dark disc in a ring of fire, long streamers of corona."""
    k %= 3
    ray = lambda a, r0, r1: [[round(r0 * math.cos(math.radians(a))), round(r0 * math.sin(math.radians(a)))],
                             [round(r1 * math.cos(math.radians(a))), round(r1 * math.sin(math.radians(a)))]]
    if k == 0:
        return [(0, _arc(0, 0, 50, 50, 90, 450, 10))] + [(1, ray(a, 64, 90)) for a in range(0, 360, 45)]
    if k == 1:
        sun = [(0, _arc(0, 0, 50, 50, 90, 450, 10))]
        moon = [(1, _arc(34, 0, 50, 50, 130, 230, 4) + _arc(34, 0, 50, 50, 230, 490, 8)[1:])]
        return sun + moon + [(0, ray(a, 64, 84)) for a in (150, 180, 210)]
    return [(1, _arc(0, 0, 50, 50, 90, 450, 10))] + [(0, ray(a, 56, 96 if i % 2 == 0 else 74)) for i, a in enumerate(range(0, 360, 30))]


PICTURES = {
    "open_book": icons.Icon(open_book, 4, {11: 90}, "an old book: shut, open with writing, a page turning, light rising out of it"),
    "hero_crest": icons.Icon(hero_crest, 4, {8: 170}, "a hero's shield: empty, a star on it, a heart on it, the heart with wings; turn it like a coin"),
    "greek_helmet": icons.Icon(greek_helmet, 2, {11: 100}, "a crested Greek helmet side on, then its plume blown back and a glint"),
    "spider_web": icons.Icon(spider_web, 2, {11: 90}, "a spider's web, then a spider dropping on its thread; turn it slowly"),
    "bat_flight": icons.Icon(bat_flight, 2, {11: 80, 5: 110}, "a bat, wings up then beating down"),
    "gift_box": icons.Icon(gift_box, 2, {11: 90}, "a present tied with a bow, then the lid lifted and light coming out"),
    "caped_hero": icons.Icon(caped_hero, 3, {11: 80}, "a hero in a cape standing, flying flat out, then an ordinary person with the cape dropped"),
    "fairy_castle": icons.Icon(fairy_castle, 2, {11: 90}, "a fairy-tale castle with two towers; the flag flies and a star comes out"),
    "stone_tablets": icons.Icon(stone_tablets, 2, {11: 80}, "two stone tablets with writing, then glowing"),
    "eclipse": icons.Icon(eclipse, 3, {11: 70}, "the sun, the moon half over it, the total eclipse in a ring of fire"),
}
icons.add(PICTURES, {"open_book": (1, {"story", "calm", "time"}), "hero_crest": (3, {"story", "hero", "love"}),
                     "greek_helmet": (2, {"story", "hero", "history"}), "spider_web": (2, {"story", "hero", "nature"}),
                     "bat_flight": (3, {"animal", "night", "hero"}), "gift_box": (2, {"party", "love", "festive"}), "caped_hero": (3, {"hero", "story", "travel"}),
                     "fairy_castle": (2, {"story", "love", "calm"}), "stone_tablets": (1, {"story", "history", "calm"}),
                     "eclipse": (3, {"sky", "night", "story", "time"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def storybook(text: str, color: str, budget: int, height: float = 140, width: float = 290, y: float = 0,
              rule: str | None = None) -> list[list[int]]:
    """One word set like a chapter title in an old book: Times Italic (the plain face if the room is too small for
    it to read) in one colour, a short rule either side of it at its middle, in `rule` (else the word's colour)."""
    letters = motion.lettering(text, FONT, color, height, y=y, budget=max(8, budget - 4), width=width)
    xs = [p[0] for p in letters if p[2]] or [0]
    lo, hi = min(xs), max(xs)
    c = art.COLORS[{"gold": "yellow", "violet": "purple"}.get(rule or color, rule or color)]
    mid = round(y)
    return letters + [[round(lo - 70), mid, 0, 0], [round(lo - 24), mid, c, 0], [round(hi + 24), mid, 0, 0], [round(hi + 70), mid, c, 0]]


def word_room(text: str, room: int) -> int:
    """Points for a storybook word: all its italic needs, or what there is room for."""
    return max(motion.floor_cost(text, BLOCK) + 8, min(motion.cost(text, FONT) + 4, room))


def italic(text: str, room: int) -> bool:
    """True if the italic face reads in this room (else the plain face is used)."""
    return motion.readable(text, FONT, word_room(text, room) - 4)


def readable(text: str | None, room: int) -> bool:
    return bool(text) and room >= motion.floor_cost(text, BLOCK) + 10


def block(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 300) -> list[list[int]]:
    """The title in plain capitals, one colour."""
    return motion.lettering(text, BLOCK, color, height, y=y, budget=budget, width=width)


def credit(text: str, color: str, budget: int, height: float = 170, y: float = 20) -> list[list[int]]:
    """A credit in Roman Duplex (the plain face if it would not read)."""
    return motion.lettering(text, CREDIT_FONT, color, height, y=y, budget=budget, width=300)


SPEED = lambda colors, x0=-338, x1=-262: [q for i, y in enumerate((-70, 0, 70)) for q in [[x0, y, 0, 0], [x1, y, art.COLORS[colors[i % len(colors)]], 0]]]


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 14                                   # points kept back from the room a frame has: about a tenth of a second
SPARE = 0.05                                 # seconds a beam list keeps in hand past the command gap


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

    def key(self, role: str, n: int = -1) -> str | None:
        """Word n of the line sung at `role`, clean, or None (no lyrics page, or a word that stays off the wall)."""
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[float, float]:
        """(bar, beat) of the line `role`'s onset, plus `beats`."""
        n, beat, _, _ = ONSETS[role[0]][int(role[1:])]
        return n, beat + beats

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = max(0, self.room(at) - SLACK)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time with a little to spare (too long a list is thinned to
        every other step), noted in `missed` if not."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + SPARE:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            specs = specs[::2]

    def lib(self, n: float, beat: float, look_id: str, label: str, beats: float = 4, names: tuple = (), recolor: tuple = (),
            least: float = 0.7, role: str | None = None, **how) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat, as one cue: a drawn frame thinned to the
        room it has, or a Program list (the projector's own animations included) with its steps merged in pairs
        until it can be sent in time. recolor: Program colours to cycle through instead of the look's own (a
        built-in animation is tinted by the first). Noted in `missed` if it cannot be sent at all."""
        at = bar(n, beat)
        cue = library.get(look_id).cues(at, grid=G, beats=beats, label=label, **how)[0]
        tags = dict(names=names, look=look_id, role=role, lands=[])
        if cue.kind == "frame":
            room = max(0, self.room(at) - SLACK)
            if len(cue.points) > room:
                if room < max(6, least * len(cue.points)):
                    self.missed.append(f"{where(at)}: {label} ({len(cue.points)} points, room for {room})")
                    return None
                cue.points = art.fit_point_budget(cue.points, room)
            return self._add(cue, text=None, **tags)
        scenes = [dataclasses.replace(sc, channels={**sc.channels, "color": recolor[i % len(recolor)]}) if recolor else sc
                  for i, sc in enumerate(cue.scenes)]
        last = self.last(at)
        while True:
            made = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(made.commands[:1] if chained else made.commands) - last.at >= SEND_GAP:
                return self._add(made, scenes=scenes, **tags)
            if len(scenes) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            scenes = [dataclasses.replace(x, seconds=min(25.5, round(x.seconds + y.seconds, 1))) for x, y in zip(scenes[::2], scenes[1::2])] + \
                     (scenes[-1:] if len(scenes) % 2 else [])

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        """The look on a downbeat that the music drops into: a blackout cue and then the frame where there is time
        for both, else one frame that is dark first (a dark lead before a single shape is fine on the projector)."""
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:
            room = self.room(at) - SLACK
            points = motion.hard_fit(points, room)
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (room - len(points)) / WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def say(self, n: float, beat: float, role: str, index: int, what: str, color: str, fallback, motion_=None,
            beside=None, beside_names: tuple = (), height: float = 140, rule: str | None = None) -> show.Cue | None:
        """Word `index` of the line sung at `role` set like a chapter title (`storybook`), with `beside` (a picture,
        points) above it if there is room for both; or, with no lyrics page (or a word that stays off the wall),
        the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        room = min(150, self.room(bar(n, beat)) - SLACK)
        more = beside or []
        if said and (not readable(said, room - len(more)) or (italic(said, room) and not italic(said, room - len(more)))):
            more, beside = [], None          # no room for the picture (or for it and the italic): the word alone
        if readable(said, room - len(more)):
            y = -100 if beside else 0
            budget = word_room(said, room - len(more))
            points = storybook(said, color, budget, height * (0.8 if beside else 1), y=y, rule=rule) + more
            how = f" under {', '.join(beside_names)}" if beside else ""
            face = "in italic (Times Italic" if motion.readable(said, FONT, budget - 4) else "in plain capitals (Futural"
            return self.pic(n, beat, f"{what}: the line's word {face}, {color}) between two rules{how}", points,
                            motion_ or {11: 200}, role=role, text=said, names=beside_names if beside else ())
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)

    def title(self, n: float, beat: float, k: int, where_: str, role: str | None = None) -> show.Cue | None:
        """The title, its k-th treatment (`the_word`), whole on bar n + beat."""
        points, motion_, how, names = the_word(k, self.room(bar(n, beat)) - SLACK)
        return self.pic(n, beat, f"{where_}: '{WORD}' {how}", points, motion_, role=role, names=names, text=WORD)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title, a different way each time it comes back: (points, motion, how, pictures). Always plain capitals
    in one colour, whole, with only a few lines round it (never across it), so it reads."""
    m = motion
    room = min(room, 150)
    fit = lambda extra: max(motion.floor_cost(WORD, BLOCK) + 6, min(motion.cost(WORD, BLOCK), room - len(extra)))
    if k == 0:                                           # pre-chorus 1: white over a violet rule, the crest above
        line, crest = m.sheets((-120,), "purple"), P("hero_crest", 2, ("white", "purple"), 55, y=210)
        return block(WORD, "white", fit(line + crest), 140) + line + crest, {11: 170}, \
            "in white over a violet rule, the crest with its heart small above it, the first time", ("hero_crest",)
    if k == 1:                                           # the gap before the chorus: red, speed lines behind it
        return block(WORD, "red", fit(SPEED(("blue", "white"))), 140, width=250) + SPEED(("blue", "white")), {9: 170, 11: 200}, \
            "in red, blue speed lines streaming behind it", ()
    if k == 2:                                           # the chorus: gold in a ring of cyan rays
        rays = m.rays_round(10, "cyan", 285, 335, 0.8)
        return block(WORD, "gold", fit(rays), 140, width=260) + rays, {11: 215}, "in gold in a ring of cyan rays", ()
    if k == 3:                                           # pre-chorus 2: violet between two gold rules
        sheets = m.sheets((-180, 180), "yellow")
        return block(WORD, "violet", fit(sheets), 150) + sheets, {11: 220}, "in violet between two gold rules", ()
    if k == 4:                                           # drop 2: white under the crest, green
        crest = P("hero_crest", 2, ("green", "white"), 70, y=200)
        return block(WORD, "white", fit(crest), 140, y=-60) + crest, {11: 210}, "in white under the crest, green", ("hero_crest",)
    if k == 5:                                           # drop 2, the third call: green, gold fans in the corners
        fans = m.corner_fans(2, ("yellow", "white"), 0.4)
        return block(WORD, "green", fit(fans), 150) + fans, {11: 225}, "in green, gold fans of beams in the corners", ()
    if k == 6:                                           # the gap before the peak: gold, a POW burst over it
        pow_ = P("shock", 1, ("yellow", "red"), 60, y=210)
        return block(WORD, "gold", fit(pow_), 140, y=-50) + pow_, {11: 220}, "in gold under a red POW", ("shock",)
    burst = m.radial(10, SIX, 335, 285)                  # the peak: one colour, every colour round it
    return block(WORD, "white", fit(burst), 140, width=250) + burst, {11: 240}, "in white in ten rays of every colour", ()


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars -1-7: THE HAZE SECTION. The kick, then the groove, nobody singing: beams in the air and no picture,
    blue and cyan, built up by addition: one beam, a portal, a curtain, a swell, scissors, a corkscrew, a ladder,
    the A-Knot framed in a ring of beams, a harp swept."""
    m = motion
    bc, cb = ("blue", "cyan"), ("cyan", "blue")
    s.lit(-1, "Intro, haze: one beam turning a notch a beat, blue", m.beam(BLUE, 0) + m.beam(CYAN, 1), 4)
    s.lib(0, 0, "haze:portal", "Intro, haze: a portal of light breathing, blue and cyan", colors=bc)
    s.lit(1, "Intro, haze: a curtain of beams drawn across, cyan and blue", m.curtain(CYAN, BLUE, 0)[:8], 4)
    s.lib(2, 0, "haze:rolling_swell", "Intro, haze: a sheet rolling like a swell, blue", colors=bc)
    s.lit(3, "Intro, haze: two sheets scissoring, blue and cyan", m.scissor(BLUE, CYAN, 0)[:8], 4)
    s.lib(4, 0, "haze:corkscrew", "Intro, haze: a corkscrew of beams swinging, cyan and blue", colors=cb)
    s.lit(5, "Intro, haze: a ladder of light climbing, blue and white", m.ladder(BLUE, WHITE, 0)[:8], 4)
    s.lib(6, 0, "logo:wall_ring", "Intro: the A-Knot framed in a ring of beams, breathing, cyan and blue", colors=cb, names=("knot",))
    s.lib(7, 0, "haze:harp_sweep", "Intro, haze: a laser harp swept fast across the room, blue and cyan", colors=bc)


def _riff(s: Score) -> None:
    """Bars 8-15, the riff: gold and white. The book of legends opens; a temple; THE MOTIF first drawn, an empty
    crest; light rising from the book; the knot in a viewfinder; comic panels."""
    m = motion
    gw, wg = ("yellow", "white"), ("white", "yellow")
    s.pic(8, 0, "Riff: the book of legends, shut", P("open_book", 0, gw, 200), {11: 150}, names=("open_book",))
    s.pic(8, 2, "Riff: the book of legends falls open", P("open_book", 1, wg, 230), {11: 150}, names=("open_book",))
    s.lit(9, "Riff: rails of light, a ceiling and a floor, gold and white", m.rails(GOLD, WHITE, 0)[:8], 3.25, beat=0.75)
    s.pic(10, 0, "Riff: a Greek temple, the sun coming up behind it", P("temple", 1, wg, 230), {11: 120}, names=("temple",))
    s.lib(10, 2, "geo:gem", "Riff: a cut gem turning like a coin, gold and white", colors=gw)
    s.lit(11, "Riff: a pinwheel of beams turning, gold and white", m.pinwheel(GOLD, WHITE, 0)[:8], 3.25, beat=0.75)
    s.pic(12, 0, "Riff: THE MOTIF is first drawn: an empty hero's crest, small, in long gold rays", P("hero_crest", 0, wg, 120) +
          m.rays_round(10, "yellow", 250, 330), {11: 130}, names=("hero_crest",))
    s.pic(12, 2, "Riff: light rising out of the open book", P("open_book", 3, wg, 230), {11: 150}, names=("open_book",))
    s.lit(13, "Riff: a gate of beams opening, gold and white", m.gate_rush(GOLD, WHITE, 0)[:8], 3.25, beat=0.75)
    s.lib(14, 0, "logo:knot_viewfinder", "Riff: the A-Knot in a viewfinder, gold and white", colors=gw, names=("knot",))
    s.lib(14, 2, "geo:nested_squares", "Riff: comic panels, nested squares zooming, gold and white", colors=wg)
    s.lit(15, "Riff: crossing beams clicking, gold and white, into the verse", m.cross_click(GOLD, WHITE, 0)[:8], 3.25, beat=0.75)


def _verse1(s: Score) -> None:
    """Bars 16-23, the bass out: red, gold and white. A page turning and the word; the helmet and a gold coin;
    the web, a bat, POW; the stranger with a question mark; the crest with its star."""
    m = motion
    rg, gr, wr = ("red", "yellow"), ("yellow", "red"), ("white", "red")
    s.lib(16, 0, "haze:sunburst_breathe", "Verse: a sunburst of beams breathing slowly, gold and red", colors=gr)
    s.pic(*s.on("v0"), "Verse 1, line 1: the old book, a page turning over", P("open_book", 2, ("yellow", "white"), 230), {11: 140},
          role="v0", names=("open_book",))
    s.say(17, 2.75, "v0", -1, "Verse 1, line 1", "gold",
          ("Verse 1, line 1: light rising out of the book", P("open_book", 3, ("white", "yellow"), 230), {11: 150}, ("open_book",)), {11: 200},
          rule="red", beside=P("open_book", 1, ("white", "yellow"), 60, y=200), beside_names=("open_book",))
    s.pic(*s.on("v1"), "Verse 1, line 2: a crested Greek helmet", P("greek_helmet", 0, gr, 220), {11: 120},
          role="v1", names=("greek_helmet",))
    s.say(19, 0.5, "v1", 3, "Verse 1, line 2", "gold",
          ("Verse 1, line 2: a gold coin spinning", P("coin", 0, ("yellow", "white"), 200), {8: 200}, ("coin",)), {11: 205},
          rule="red", beside=P("coin", 0, ("yellow", "white"), 60, y=200), beside_names=("coin",))
    s.pic(*s.on("v2"), "Verse 1, line 3: a spider's web, the spider dropping on its thread", P("spider_web", 1, wr, 230), {6: 120},
          role="v2", names=("spider_web",))
    s.pic(20, 1.0, "Verse 1, line 3: a bat, its wings beating", P("bat_flight", 0, ("white", "red"), 220), {11: 90},
          role="v2", names=("bat_flight",))
    s.say(20, 3.0, "v2", -1, "Verse 1, line 3", "red",
          ("Verse 1, line 3: POW: a comic burst", P("shock", 1, ("red", "yellow"), 220), {5: 30}, ("shock",)), {11: 205},
          rule="yellow", beside=P("shock", 0, ("red", "yellow"), 60, y=200), beside_names=("shock",))
    s.lib(21, 1.0, "reel:curtain", "Verse: a curtain of beams, red and gold", colors=("red", "yellow"))
    s.pic(*s.on("v3"), "Verse 1, line 4: a figure with a question mark for a head", P("stranger", 1, ("white", "yellow"), 220),
          {11: 120}, role="v3", names=("stranger",))
    s.say(22, 2.5, "v3", -1, "Verse 1, line 4", "white",
          ("Verse 1, line 4: three strangers, none of them him", P("stranger", 2, ("white", "yellow"), 220), {11: 120}, ("stranger",)),
          {11: 205}, rule="yellow")
    s.pic(23, 1.0, "Verse 1: THE MOTIF: the crest with a star on it (the heroes), in long red rays", P("hero_crest", 1, ("yellow", "red"), 170) +
          m.rays_round(10, "red", 260, 335), {11: 140}, names=("hero_crest",))


def _pre1(s: Score) -> None:
    """Bars 24-31, violet and white: the globe, the dice; the present; the hero flying, the castle; the couple, the
    lips; THE MOTIF with its heart and the title; a riser into the dark."""
    m = motion
    vw, wv = ("purple", "white"), ("white", "purple")
    s.lit(24, "Pre-chorus: a lattice of beams breathing, violet and white", m.lattice(VIOLET, WHITE, 0)[:8], 2.5, beat=0)
    s.pic(*s.on("p0"), "Pre-chorus 1, line 5: the globe, a flight path round it", P("globe", 2, wv, 220), {8: 160},
          role="p0", names=("globe",))
    s.pic(25, 1.0, "Pre-chorus 1, line 5: two dice tumbling", P("dice", 1, wv, 210), {7: 170, 8: 200},
          role="p0", names=("dice",))
    s.pic(*s.on("p1"), "Pre-chorus 1, line 6: a present tied with a bow", P("gift_box", 0, wv, 210), {11: 90},
          role="p1", names=("gift_box",))
    s.say(26, 3.0, "p1", -1, "Pre-chorus 1, line 6", "white",
          ("Pre-chorus 1, line 6: the present, its lid lifted", P("gift_box", 1, wv, 220), {11: 90}, ("gift_box",)), {11: 210},
          rule="purple", beside=P("gift_box", 0, wv, 60, y=200), beside_names=("gift_box",))
    s.lib(27, 2.0, "geo:lissajous_5_4", "Pre-chorus: a lissajous of five and four turning like a coin, violet and white", colors=vw,
          least=0.6)
    s.pic(*s.on("p2"), "Pre-chorus 1, line 7: a hero flying flat out, cape streaming", P("caped_hero", 1, wv, 230), {11: 60},
          role="p2", names=("caped_hero",))
    s.pic(28, 2.75, "Pre-chorus 1, line 7: a fairy-tale castle, its flag flying, a star over it", P("fairy_castle", 1, wv, 220), {11: 90},
          role="p2", names=("fairy_castle",))
    s.pic(*s.on("p3"), "Pre-chorus 1, line 8: a couple hand in hand", P("couple", 0, wv, 220), {8: 160},
          role="p3", names=("couple",))
    s.pic(29, 2.25, "Pre-chorus 1, line 8: lips, puckered, a heart floating up", P("lips", 1, ("white", "red"), 200), {11: 70},
          role="p3", names=("lips",))
    s.title(*s.on("p4"), 0, "Pre-chorus 1, line 9 (THE MOTIF above it, a heart on the crest)", role="p4")
    s.rise(30, "Riser: twelve beams strobing faster and faster, violet and white", lambda i: spec(m.STAR12, color=(VIOLET, WHITE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 4.0, 0.3, 0.1, beat=3.0)


def _pair(s: Score, n: int, first, second, beams, beat: float = 0.0) -> None:
    """A picture bar and a beam bar (n, n+1): a frame on bar n + beat, a second frame two beats later, then a beam
    list from 2.75 beats after the second frame to the next picture bar. first/second: (label, points, motion,
    names, role) or a library look (look_id, label, how); beams: (label, specs[, the beat it starts on])."""
    for at, what in ((beat, first), (beat + 2, second)):
        if what is None:
            continue
        if what[0].startswith(("geo:", "logo:", "haze:", "reel:", "seq:")):
            look, label, how = what
            s.lib(n, at, look, label, **how)
        else:
            label, points, motion_, names, role = what
            s.pic(n, at, label, points, motion_, role=role, names=names)
    if beams:
        start = beams[2] if len(beams) > 2 else beat + 4.75 - 4 if second is not None else beat + 2.75 - 4
        s.lit(n + 1, beams[0], beams[1], 4 - start, beat=start)


def _drop1(s: Score) -> None:
    """Bars 32-47, a comic book, red, blue and white: the knot drawing itself in inside the crest in twenty beams;
    the hero, POW, a bat, the knot in a diamond, the web, the helmet, a cube, the crest with its star; the line in
    the gap gets the title."""
    m = motion
    rb, br, wr = ("red", "blue"), ("blue", "red"), ("white", "red")
    s.hit(32, "DROP 1: THE MOTIF: the A-Knot draws itself in inside the crest, twenty beams, red, blue and white",
          art.fit_point_budget(brand.knot_partial(0.75, "white"), 36) + P("hero_crest", 2, ("red", "white"), 300) +
          m.radial(20, ("red", "blue")), {6: 215}, names=("hero_crest", "knot"))
    s.pic(32, 2.0, "Drop 1: the hero flying flat out, speed lines", P("caped_hero", 1, ("white", "red"), 210) + SPEED(("blue", "white")),
          {9: 200, 11: 50}, names=("caped_hero",))
    s.lit(33, "Drop 1: a ladder of beams climbing, red and white", busy(m.ladder(RED, WHITE, 1), "twist")[:8], 3.25, beat=0.75)
    _pair(s, 34, ("Drop 1: POW, a comic burst", P("shock", 1, ("yellow", "red"), 230), {5: 30}, ("shock",), None),
          ("Drop 1: a bat, its wings beating", P("bat_flight", 1, wr, 220), {11: 90}, ("bat_flight",), None),
          ("Drop 1: scissors of light strobing, blue and red", m.strobe(m.scissor(BLUE, RED, 1)[:8])))
    _pair(s, 36, ("logo:knot_diamond", "Drop 1: the A-Knot in a diamond, tumbling, red and blue", dict(colors=rb, names=("knot",))),
          ("Drop 1: the hero standing, fists on the hips, cape flying, in rays", P("caped_hero", 0, ("white", "red"), 190) +
           m.rays_round(8, "blue", 270, 335), {11: 80}, ("caped_hero",), None),
          ("Drop 1: rails of beams pumping, red and white", busy(m.rails(RED, WHITE, 1))[:8]))
    _pair(s, 38, ("Drop 1: the spider's web, the spider dropping", P("spider_web", 1, ("white", "red"), 240), {6: 160}, ("spider_web",), None),
          ("Drop 1: the Greek helmet, its crest blown back", P("greek_helmet", 1, br, 230), {11: 100}, ("greek_helmet",), None),
          ("Drop 1: gates of light rushing, red and blue", busy(m.gate_rush(RED, BLUE, 1), "flip")[:8]))
    _pair(s, 40, ("geo:cube", "Drop 1: a cube tumbling, red and white", dict(colors=wr)),
          ("Drop 1: POW again, bigger", P("shock", 0, ("red", "white"), 240), {5: 30}, ("shock",), None),
          ("Drop 1: crossing beams clicking, red and blue", busy(m.cross_click(RED, BLUE, 1), "twist")[:8]))
    _pair(s, 42, ("Drop 1: the crest with its star, in a wheel of blue beams", P("hero_crest", 1, ("white", "red"), 180) +
                  m.radial(10, ("blue",), 335, 250), {11: 150}, ("hero_crest",), None),
          ("geo:star_9_4", "Drop 1: a star of nine points, red and blue", dict(colors=rb)),
          ("Drop 1: a curtain of beams strobing, white and red", m.strobe(m.curtain(WHITE, RED, 2)[:8])))
    _pair(s, 44, ("Drop 1: the hero flying the other way, speed lines", P("caped_hero", 1, ("white", "blue"), 210, mirror=True) +
                  [[-x, y, c, d] for x, y, c, d in SPEED(("red", "white"))], {9: 200, 11: 50}, ("caped_hero",), None),
          ("Drop 1: the bat, wings up", P("bat_flight", 0, ("white", "blue"), 230), {11: 90}, ("bat_flight",), None), None)
    s.rise(45, "Riser: twelve beams strobing faster and faster, red and blue", lambda i: spec(m.STAR12, color=(RED, BLUE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 7.0, 0.3, 0.1, beat=1.0)
    s.title(*s.on("c0"), 1, "The gap, line 18", role="c0")


DOO = (("note", 0, "two notes"), ("couple", 0, "the couple hand in hand"), ("sparkles", 0, "three sparkles"), None,
       ("note", 1, "a note"), ("couple", 1, "the couple twirling"), ("dancer", 3, "the dancer jumping"), None)


RAINBOW_ANSWERS = {
    0: lambda: ("fourteen rays round an empty middle, spinning", motion.radial(14, SIX, motion.E, 240), {6: 220}),
    1: lambda: ("a star of ten beams spinning", motion.radial(10, SIX), {6: 210}),
    2: lambda: ("fans from the bottom corners crossing", motion.corner_fans(6, SIX), {8: 170}),
    3: lambda: ("twelve rays round an empty middle, turning", motion.radial(12, SIX, motion.E, 190), {6: 150}),
    4: lambda: ("fans from the top corners crossing", motion.corner_fans(6, SIX[::-1], bottom=False), {8: 170}),
    5: lambda: ("floors and ceilings of light, a colour each", [p for y, c in zip((-300, -180, -60, 60, 180, 300), SIX)
                                                                for p in motion.sheets((y,), c)], {9: 200}),
    6: lambda: ("a star of eight beams spinning the other way", motion.radial(8, SIX[::-1]), {7: 200}),
}
ANSWERS = ("reel:radial_star", "reel:lattice", "reel:cross_curtain", "reel:corner_beams", "reel:arcs", "reel:gate", "reel:curtain",
           "reel:rails")


def _chorus(s: Score, first: int, roles: str, colors: tuple, rainbow: bool, words: tuple) -> None:
    """Eight bars of the wordless hook, a line a bar, as call and response: the picture on each call (DOO), the
    title or the winged crest on the two lines that have words, a frame of beams on each answer two beats later.
    The first call is carried by the drop's hit (whole on the downbeat, before the call and through it).
    first: the bar the drop lands on; roles: the part of ONSETS (its line 0 is the one sung in the gap before); words: the title's treatments for
    the 4th and 8th lines (None: the winged crest instead)."""
    m = motion
    a, b = colors
    head = "Peak" if rainbow else "Chorus"
    for k in range(8):
        role = f"{roles}{k + 1}"
        n, beat = s.on(role)
        if k == 0:
            pass
        elif DOO[k] is None:
            t = words[0] if k == 3 else words[1]
            if t is not None:
                s.title(n, beat, t, f"{head}, line {PAGE[role] + 1}", role=role)
            else:
                pts = (R("hero_crest", 3, 200) if rainbow else P("hero_crest", 3, colors, 200)) + m.rays_round(8, b, 270, 335)
                s.pic(n, beat, f"{head}, line {PAGE[role] + 1}: the winged crest in rays", pts, {11: 160}, role=role, names=("hero_crest",))
        else:
            name, step, what = DOO[k]
            if rainbow:                      # every stroke the next colour, six short rays of every colour at the edge
                pts = R(name, step, 210) + motion.radial(6, SIX, motion.E, 300)
            else:
                pts = P(name, step, colors if k % 2 == 0 else colors[::-1], 210)
            s.pic(n, beat, f"{head}, line {PAGE[role] + 1}: the hook's call: {what}" + (", every colour" if rainbow else ""),
                  pts, dict(ICON_MOTION.get(name, {11: 120})), role=role, names=(name,))
        if k == 7:
            continue                      # the last line holds into what follows (a built-in, or the outro)
        look = ANSWERS[k]
        tint = SIX[k % 6:] + SIX[:k % 6] if rainbow else ((a, b) if k % 2 else (b, a))
        what = f"the answer, {library.get(look).note.replace('drawn beams: ', '')}"
        if k == 4 and HAZE_SWEEPS[first]:     # this drop drew a haze sweep: a sheet of light swept through the room
            look, what = "haze:light_sheet_sweep", "haze sweep: a sheet of light swept up and down the room"
        elif rainbow:                         # the peak's answers: beams drawn in every colour
            label, pts, how = RAINBOW_ANSWERS[k]()
            s.pic(n, beat + (1.5 if k in (2, 6) else 2), f"Rainbow: the answer, {label}, every colour", pts, how)
            continue
        s.lib(n, beat + (1.5 if k in (2, 6) else 2), look, f"{'Rainbow' if rainbow else 'Chorus'}: {what}, {tint[0]} and {tint[1]}",
              colors=tint)


ICON_MOTION = {"note": {11: 110}, "couple": {8: 160}, "sparkles": {11: 60}, "dancer": {9: 200, 11: 60}}


def _drop1b(s: Score) -> None:
    """Bars 48-63: THE MOTIF winged in cyan rays on the downbeat; the hook a line a bar in cyan and gold; then the
    riff: the projector's own world map, a horizon grid, the knot in crossed beams."""
    m = motion
    cg = ("cyan", "yellow")
    s.hit(48, "THE CHORUS: THE MOTIF: the crest with wings, in long cyan and gold rays, a note either side (the first call)",
          P("hero_crest", 3, ("white", "yellow"), 230) + P("note", 0, cg, 55, x=-250, y=-150) + P("note", 0, cg[::-1], 55, x=250, y=-150) +
          m.rays_round(14, "cyan", 250, 335), {6: 200}, names=("hero_crest", "note"), role="c1")
    _chorus(s, 48, "c", cg, False, (2, None))
    s.lib(56, 0, "prog:animation_a:1", "Riff: the world map (the projector's own animation)", beats=8,
          recolor=(CYAN,), names=("world_map",))
    _pair(s, 58, ("geo:horizon_grid", "Riff: a horizon grid running away, cyan and gold", dict(colors=cg)),
          ("Riff: the hero flying over it, speed lines", P("caped_hero", 1, ("white", "cyan"), 200) + SPEED(("yellow", "white")),
           {9: 200, 11: 50}, ("caped_hero",), None),
          ("Riff: a weave of beams, gold and cyan", busy(m.weave(GOLD, CYAN, 1), "twist")[:8]))
    _pair(s, 60, ("logo:wall_cross", "Riff: the A-Knot framed in crossed beams, cyan and gold", dict(colors=cg, names=("knot",))),
          ("Riff: the globe turning, a heart pinned to it", P("globe", 3, ("white", "cyan"), 220), {8: 170}, ("globe",), None),
          ("Riff: tunnels of light, cyan and white", busy(m.tunnel(CYAN, WHITE, 1))[:8]))
    _pair(s, 62, ("seq:polygon_morph", "Riff: shapes growing extra sides, cyan", dict(beats=4, recolor=(CYAN, GOLD))), None, None)
    s.lib(63, 0, "seq:square_dance", "Riff: a square turning in quarter beats, gold and cyan", beats=4, recolor=(GOLD, CYAN))


def _verse2(s: Score) -> None:
    """Bars 64-71, the bass out: blue and white. One sheet turning; the book open again and its word; the tablets
    and the eclipse; the projector's own lightning; the cape dropped; the crest doubled, cold."""
    m = motion
    bw, wb = ("blue", "white"), ("white", "blue")
    s.lib(64, 0, "seq:lighthouse", "Verse 2: one white sheet turning slowly, like a lighthouse", beats=4, recolor=(WHITE, BLUE))
    s.pic(*s.on("w0"), "Verse 2, line 19: the old book again, open, blue", P("open_book", 1, wb, 240), {11: 140},
          role="w0", names=("open_book",))
    s.say(65, 2.75, "w0", -1, "Verse 2, line 19", "cyan",
          ("Verse 2, line 19: a page of the book turning", P("open_book", 2, wb, 230), {11: 150}, ("open_book",)), {11: 200},
          rule="blue", beside=P("open_book", 2, wb, 60, y=200), beside_names=("open_book",))
    s.pic(*s.on("w1"), "Verse 2, line 20: two stone tablets with writing", P("stone_tablets", 0, wb, 220), {11: 90},
          role="w1", names=("stone_tablets",))
    s.pic(66, 3.5, "Verse 2, line 20: the moon passing over the sun", P("eclipse", 1, ("yellow", "white"), 220), {6: 60},
          role="w1", names=("eclipse",))
    s.lib(*s.on("w2"), "prog:animation_a:15", "Verse 2, line 21: lightning (the projector's own animation)",
          beats=9, recolor=(BLUE,), names=("lightning",), role="w2")
    s.pic(*s.on("w3"), "Verse 2, line 22: an ordinary person, the cape dropped on the floor", P("caped_hero", 2, wb, 230),
          {11: 100}, role="w3", names=("caped_hero",))
    s.say(70, 2.5, "w3", -1, "Verse 2, line 22", "white",
          ("Verse 2, line 22: the figure with the question mark again", P("stranger", 0, wb, 220), {11: 100}, ("stranger",)), {11: 205},
          rule="cyan")
    s.pic(71, 0.5, "Verse 2: THE MOTIF doubled, cold blue: the empty crest inside the starred one", P("hero_crest", 1, bw, 230) +
          P("hero_crest", 0, ("white",), 120), {11: 120}, names=("hero_crest",))


def _pre2(s: Score) -> None:
    """Bars 72-79, violet and gold: the globe with a heart pinned to it; the present opened; the castle; the
    couple twirling; the knot; the title; a riser into the dark."""
    m = motion
    vg, gv = ("purple", "yellow"), ("yellow", "purple")
    s.lib(72, 0, "haze:corkscrew", "Pre-chorus 2, haze: a corkscrew of beams swinging, violet and gold", colors=vg)
    s.pic(*s.on("q0"), "Pre-chorus 2, line 23: the globe, a heart pinned to it", P("globe", 3, ("white", "purple"), 220), {8: 170},
          role="q0", names=("globe",))
    s.pic(*s.on("q1"), "Pre-chorus 2, line 24: the present opened, light coming out", P("gift_box", 1, gv, 220), {11: 90},
          role="q1", names=("gift_box",))
    s.pic(*s.on("q2"), "Pre-chorus 2, line 25: the fairy-tale castle, a star over it", P("fairy_castle", 1, ("white", "yellow"), 230), {11: 90},
          role="q2", names=("fairy_castle",))
    s.pic(*s.on("q3"), "Pre-chorus 2, line 26: the couple twirling", P("couple", 1, vg, 220), {8: 160}, role="q3", names=("couple",))
    s.say(75, 2.75, "q3", -1, "Pre-chorus 2, line 26", "gold",
          ("Pre-chorus 2, line 26: lips, a heart floating up", P("lips", 1, ("yellow", "red"), 200), {11: 70}, ("lips",)), {11: 210},
          rule="purple", beside=P("lips", 1, ("yellow", "red"), 50, y=200), beside_names=("lips",))
    s.lib(76, 1.0, "logo:knot", "Pre-chorus 2: the A-Knot turning like a coin, gold", colors=("yellow",), names=("knot",))
    s.title(*s.on("q4"), 3, "Pre-chorus 2, line 27", role="q4")
    s.lit(77, "Pre-chorus 2: lattice of beams, violet and gold", busy(m.lattice(VIOLET, GOLD, 1), "twist")[:4], 1.5, beat=2.5)
    s.rise(78, "Riser: twelve beams strobing faster and faster, violet and gold", lambda i: spec(m.STAR12, color=(VIOLET, GOLD)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 6, 0.3, 0.1, beat=0.5)


def _drop2(s: Score) -> None:
    """Bars 80-95, green, gold and white: the crest with its heart in thirty beams; a heart beating on the first
    call; the hero; the title on the second and third calls; the knot in a hexagon; the projector's own hexagon
    tunnel; the couple; a haze sweep; the line in the gap gets the title."""
    m = motion
    gw, wg = ("green", "white"), ("white", "green")
    s.hit(80, "DROP 2: THE MOTIF: the crest with its heart in thirty beams, green, gold and white",
          P("hero_crest", 2, ("white", "green"), 260) + m.radial(30, ("green", "yellow", "white")), {6: 220}, names=("hero_crest",))
    s.pic(*s.on("e0"), "Drop 2, call 1: a heart beating", P("heart", 1, ("green", "white"), 200), {11: 120},
          role="e0", names=("heart",))
    s.lit(81, "Drop 2: rails of beams thrown over, green and gold", busy(m.rails(GREEN, GOLD, 0), "flip")[:8], 3.0, beat=1.0)
    _pair(s, 82, ("geo:spirograph_5_2", "Drop 2: a spirograph turning, green and white", dict(colors=gw)),
          ("Drop 2: the hero flying flat out, gold speed lines", P("caped_hero", 1, wg, 210) + SPEED(("yellow", "white")),
           {9: 210, 11: 50}, ("caped_hero",), None),
          ("Drop 2: scissors of light, gold and green", busy(m.scissor(GOLD, GREEN, 2), "twist")[:8], 2.0))
    s.title(*s.on("e1"), 4, "Drop 2, call 2", role="e1")
    s.pic(84, 3.75, "Drop 2, call 2: the hero standing in green rays", P("caped_hero", 0, wg, 190) + m.rays_round(8, "green", 270, 335),
          {11: 80}, role="e1", names=("caped_hero",))
    s.lib(85, 2.0, "reel:arcs", "Drop 2: arcs of light, green and white", colors=gw)
    _pair(s, 86, ("logo:knot_hexagon", "Drop 2: the A-Knot in a hexagon, turning, green and gold", dict(colors=("green", "yellow"), names=("knot",))),
          ("Drop 2: POW, gold", P("shock", 1, ("yellow", "green"), 230), {5: 30}, ("shock",), None),
          ("Drop 2: gates of light rushing, green and gold", busy(m.gate_rush(GREEN, GOLD, 0), "flip")[:8], 1.5), beat=0.0)
    s.title(*s.on("e2"), 5, "Drop 2, call 3", role="e2")
    s.lit(89, "Drop 2: a pinwheel of beams, gold and green", busy(m.pinwheel(GOLD, GREEN, 2), "twist")[:8], 4.0, beat=0)
    s.lib(90, 0, "prog:animation_a:46", "Drop 2: a hexagon tunnel (the projector's own animation)", beats=8, recolor=(GREEN,),
          names=("hexagon_tunnel",))
    s.pic(*s.on("e3"), "Drop 2, call 4: the couple hand in hand in a ring of gold rays", P("couple", 0, wg, 200) +
          m.rays_round(10, "yellow", 270, 335), {8: 170}, role="e3", names=("couple",))
    sweep = "haze sweep: " if HAZE_SWEEPS[80] else ""
    s.lib(92, 3.25, "haze:harp_sweep" if HAZE_SWEEPS[80] else "geo:waves_flow",
          f"Drop 2, {sweep}a laser harp swept across the room, green and white", colors=gw)
    s.pic(93, 1.25, "Drop 2: the crest with wings, green", P("hero_crest", 3, wg, 220), {11: 150}, names=("hero_crest",))
    s.rise(94, "Riser: twelve beams strobing faster and faster, green and gold", lambda i: spec(m.STAR12, color=(GREEN, GOLD)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 4.0, 0.3, 0.1, beat=0.5)
    s.title(*s.on("r0"), 6, "The gap, line 41", role="r0")


def _peak(s: Score) -> None:
    """Bars 96-103: THE RAINBOW. The winged crest in every colour in a burst of thirty beams, the hook in every
    colour, a haze sweep, the title in every colour's rays."""
    m = motion
    s.hit(96, "THE PEAK: THE MOTIF: the winged crest in every colour in a burst of thirty beams, notes either side: THE RAINBOW AT LAST",
          R("hero_crest", 3, 230) + R("note", 0, 55, x=-250, y=-150) + R("note", 0, 55, x=250, y=-150) + m.radial(30, SIX),
          {6: 235}, names=("hero_crest", "note"), role="r1")
    _chorus(s, 96, "r", ("white", "yellow"), True, (7, None))


def _outro(s: Score) -> None:
    """Bars 104-111, gold and white, answering the riff: the couple under the heart crest, the book shut, the
    credits between rules of light, then THE MOTIF drawing itself in beside the knot drawing itself in; dark."""
    m = motion
    gw = ("yellow", "white")
    s.pic(104, 0, "Outro: the couple hand in hand under the crest with its heart, gold", P("couple", 0, ("white", "yellow"), 150, y=-70) +
          P("hero_crest", 2, gw, 70, y=200), {8: 170}, names=("couple", "hero_crest"))
    s.lib(104, 2, "reel:ring_and_posts", "Outro: a ring of light on four posts, gold and white", colors=gw)
    s.pic(105, 0, "Outro: the book of legends, shut", P("open_book", 0, gw, 220), {11: 150}, names=("open_book",))
    s.pic(106, 0, f"Credit: '{CREDITS[0]}' in Roman Duplex, gold, between two rules of white light",
          credit(CREDITS[0], "gold", CREDIT_BUDGET, 190) + m.sheets((-200, 230), "white"), CREDIT_MOTION, names=(), text=CREDITS[0],
          least=0.5)
    s.pic(108, 0, f"The title: '{CREDIT_TITLE}' in Roman Duplex, white over a gold rule",
          credit(CREDIT_TITLE, "white", CREDIT_BUDGET + 30, 150) + m.sheets((-180,), "yellow"), CREDIT_MOTION, text=CREDIT_TITLE, least=0.5)
    s.pic(110, 0, "Outro: THE MOTIF at the end: the crest and the A-Knot both drawing themselves in, gold and white",
          P("hero_crest", 0, gw, 120, x=-150) + art.shift(art.fit_point_budget(brand.knot_partial(0.9, "white"), 50), dx=150, scale=0.5),
          {12: 140, 11: 120}, names=("hero_crest", "knot"))
    s.dark(bar(111, 1.5), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: where the song
       moves (LIVELY) it turns like a coin (sideways and over the top in turn); elsewhere it sways (a warp of at
       least WARP_FLOOR). Words never turn (they must stay readable): they sway harder instead."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == "frame" and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
    turn = 0
    for cue in built:
        if cue.kind != "frame":
            continue
        c = list(cue.cnf or [0] * 13)
        b = (cue.at - BAR0) / BAR
        coin = next((speed for first, last, speed in LIVELY if first <= b < last), 0)
        if not any(v >= 128 for v in c[6:11]):
            if coin and not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = coin
                turn += 1
            c[11] = max(c[11], WORD_SWAY if coin else WARP_FLOOR)
        cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _riff(s)
    _verse1(s)
    _pre1(s)
    _drop1(s)
    _drop1b(s)
    _verse2(s)
    _pre2(s)
    _drop2(s)
    _peak(s)
    _outro(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':6} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:6} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.just_like [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/just-like-icons.png"))
        return
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in argv else None)
    if "--pictures" in argv:
        print(picture_report(pasted))
    elif "--slots" in argv:
        print(slot_report(pasted, words="--no-words" not in argv))
    elif "--missed" in argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
