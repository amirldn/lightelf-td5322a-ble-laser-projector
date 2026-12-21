"""Didn't Wanna Know by Luke Gomm and LZee: a laser show scored to the song, bar by bar.

The recording and checked words are private files in music/ (didn-t-wanna-know.mp3 and didn-t-wanna-know-captions.txt).
The hook at 11.6 s and rap differ from the old page. Checked signs at 41.76, 46.94 and 84.44 s.
The original storyboard below describes the picture sequence and legacy page layout. The old lyric sheet
belongs to a different vocal. Default playback uses only single words pinned to the relevant picture slots.

THE GRID. 84.002 BPM, the first downbeat at 0.155 s, so bar n starts at 0.155 + 2.85707 n seconds. The playlist
analysis read the song in double time (168 BPM, 97 bars); the kick-fitted grid (tools.beatgrid) says 84.002, and the
song's own repeats agree: the beat comes in on beat 16 of the kick grid (11.58 s), the bass drops out for one bar at
31.6, 54.4, 77.3 and 100.2 s (beats 44, 76, 108 and 140), and every one of those is a multiple of four beats from the
first kick, so the first kick (0.155 s) is a downbeat. At 84 the hook is an eight-bar phrase that comes back three
times note for note (the centre channel of bars 4-11, 20-27 and 36-43 matches at 0.92-0.96 bar for bar), and the two
verses are rapped in sixteenths over seven bars each (bars 12-18 and 28-34: about 110 syllables in 112 sixteenths).

THE SONG, as whole bars (UK rap over a two-step beat: a hook, a verse, the hook, a verse, the hook):

    bars  0-3    intro: pads and a pitched vocal sample, no bass, a riser in bar 3
    bars  4-11   HOOK 1: the beat comes in; six lines, one a bar from bar 4 (the line in bar 6 runs two bars and
                 ends on four held shouts in bar 7); bar 11 is the turnaround, the bass out
    bars 12-18   VERSE 1: eight rapped lines; bar 19 is a breakdown, the bass out
    bars 20-27   HOOK 2 (the same eight bars); bar 27 the turnaround
    bars 28-34   VERSE 2: ten rapped lines; bar 35 a breakdown
    bars 36-43   HOOK 3, the last and biggest
    bars 44-47   outro: the hook's first lines again over the beat with the bass gone; the song ends at 137.3 s

The lyrics page has three verses and a closing hook; this edit of the song has two verses. The page's first two verses
both end on a pickup into the hook, and the two verses here each run straight into a hook, so they are the page's
first and second verses (lines 1-8 and 15-24); the third verse and the closing block are not sung in this edit and are
left out (the slot report says so). The three hooks are one recording, so all three are dealt the page's hook lines.

THE STORY the pictures tell: the come-up. A runner on the road to the money; a month ago nobody wanted to know (the
phone dark, struck through), now the dough is in and the phone will not stop ringing, and the road applauds.
  * The intro (0-3) is THE HAZE SECTION: no picture, only beams in the air over a night road, blue and white: a
    rolling swell, a harp swept across the room, a corridor of light, a vortex, the riser.
  * Hook 1 (4-11), money green and gold: the dial flashes on the kick, the A-Knot answers in rays. THE RUNNER
    sprints for a stack of notes; four comic-book shouts on the four held shouts; the phone dark and struck through
    for the line that says nobody wanted to know, the title word on a road sign; the notes fanned out, THE PHONE
    ringing; hands clapping on the road.
  * Verse 1 (12-18), envy green and violet: an arrow aimed in a ring of rays; a green eye for envy and the word on a
    sign; arrows chasing round (it comes back round); a head nodding, the word for the mind; an ear (our own) that
    hears everything; a handshake (our own) for trust; a boxing ring (our own) for the wrestling line; the road
    (our own) for the streets.
  * Hook 2 (20-27), gold and red: a gold dial and the sung word, then the runner and the notes; the projector's own galloping
    horse for the line of held shouts (that is what you shout at a horse); THE PHONE ringing harder in a ring of
    rays; the A-Knot in a frame of corner beams.
  * Verse 2 (28-34), cold: cyan, white and blue: a handshake inside rays (the bro); speech bubbles, low; three
    friends waving; the boxing ring with the ropes bowed; a map pin on the road; for the two lines about a fight, a
    comic-book burst and a bolt and beams, never the words; a zip-up jacket (our own) and a snowflake (our own) for
    looking cold; a laughing face, and the phone again for the title word.
  * Hook 3 (36-43) is THE RAINBOW: the dial, the notes and the runner in every colour; a stampede (the
    runner became a horse and now a herd); THE PHONE in every colour, ringing in thirty beams; the A-Knot in a
    diamond, tumbling; the projector's own eagle soaring for the applause.
  * The outro (44-47), gold and white, answers the intro: the beams of the night road come back under the credits,
    then the title over the road, and THE PHONE, picked up at last, beside the A-Knot drawing itself in.
  * THE MOTIF: THE PHONE (the shared smartphone and desk telephone). Dark and struck through (bars 8, 24, 40: nobody
    wanted to know), then ringing: small in a ring of green rays (bar 9), harder in gold rays (bar 25), off the hook
    in thirty beams of every colour (bar 41); picked up at the very end (bar 47).
  * THE RUNNER, the lead: a runner sprinting for the money (hook 1), a galloping horse (hook 2), a stampede (hook 3).
  * The title word (our own: the title's last) comes back four times, never the same way, always ONE colour on a
    road sign (`the_word`): white over the struck-out phone; gold in a ring of rays; cyan beside the dark phone; white
    between fans of beams in every colour.

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the words are ROAD SIGNS: the plain sans (Futural)
in one colour inside a rectangular plate, like a street sign or a number plate (no other show frames its words);
the palette is money green and gold, envy violet, ice cyan for the cold verse; the signature effect family is
SPEED ON THE ROAD: rails and gates rushing past, a corridor of light, a stampede, rings rushing out, the horizon
grid, plus the geometry no recent song leaned on (a torus, a spirograph, a storm of waves) and the haze looks the
last two songs did not use (a rolling swell, a harp sweep, a triangle corridor, a helix storm, a beam vortex, a
sunburst, a ceiling and floor). Library looks are placed with `Score.lib`, which tags each cue with its id
(`look`). A haze sweep in a drop is a 1-in-3 draw per drop from a fixed seed (HAZE_SWEEPS): none of the three hooks
drew one, so the haze moments are the intro and the beams in the air in every breakdown bar (11, 19, 27, 35).

COLOUR, a plan per section: blue and white for the night road (intro); green and gold for the money (hook 1); green
and violet for envy (verse 1); gold and red (hook 2); cyan, white and blue for the cold (verse 2); THE WHOLE RAINBOW
only from bar 36 (PEAK); gold and white for the outro; the credits in gold and white.

CREDITS: LUKE GOMM, then LZEE, each on its own sign with the runner beside it, then the title, DIDN'T WANNA KNOW,
over the road; the phone and the A-Knot; dark before the song stops.

Where the words go was measured on the song: the centre channel (mid minus sides) in the voice band, on the grid a
sixteenth at a time. The hook's lines start on the bar (the centre channel rises from each bar line; good to about
a quarter of a beat). The verses are rapped in unbroken sixteenths: each line is placed by its syllable count from
the verse's first onset and checked against the breaths (the dips in the centre channel at 15:4, 16:0.5, 29:4 and
30:0), so they are good to about half a beat.
`.venv/bin/python -m shows.tracks.didn_t_wanna_know --slots --no-words` prints where each line lands without it.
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
from ..lyrics import Slot, matches_page, parse_lyrics, pin_captions
from ..motion import (BLUE, CYAN, GOLD, GREEN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import didn_t_wanna_know as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Didn't Wanna Know"
ARTIST = "Luke Gomm, LZee"
CREDITS = ("LUKE GOMM", "LZEE")
CREDIT_TITLE = "DIDN'T WANNA KNOW"
AUDIO = "music/didn-t-wanna-know.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "didn-t-wanna-know-captions.txt"
WRONG_PAGE = "3686fd66c211ccb0c1a5bfe0702b0bb0e9f1c57e9d93f9eff92086e3a3005526"
DURATION = 139.706

BPM = 84.002
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.155                     # the first downbeat: the first kick of the kick-fitted grid
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: the night road (haze)"), (4, "HOOK 1: the chase for cash"), (11, "the turnaround"),
    (12, "VERSE 1: envy"), (19, "the breakdown"), (20, "HOOK 2: the phone rings"), (27, "the turnaround"),
    (28, "VERSE 2: cold"), (35, "the breakdown"), (36, "HOOK 3: RAINBOW"), (44, "outro: credits")]
DROPS = (4, 20, 36)                          # the hooks: bars the music drops into, out of the dark
VERSES = (12, 28)                            # the verses land out of a bar with the bass gone: a hit too
PEAK = 36                                    # the rainbow waits for this bar
MOTIF = (8, 9, 24, 25, 40, 41, 47)           # where THE PHONE comes back
HAZE_BARS = (0, 4)                           # the haze section: beams in the air, no picture
BLACKOUT = 0.72
VERSE_BLACKOUT = 0.45                        # a verse lands out of a shorter dark (the bar before is the hook's tail)
WORD = TITLE.split()[-1].upper()             # the title word
OWN_WORDS = (WORD, CREDIT_TITLE)             # plus CREDITS
FONT = "Futural"                             # this song's lettering, always on a road sign (`sign`)
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((4, 12, 200), (12, 19, 185), (19, 28, 210), (28, 35, 200), (35, 44, 230))   # bars where every still picture
                                             # turns like a coin, and how fast (fastest in the last hook)
HAZE_SWEEPS = {n: random.Random(f"didn-t-wanna-know:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 185                             # the least sway a frame has anywhere else
WORD_SWAY = 215                              # how hard a word sways in the hooks and verses
CREDIT_MOTION = {5: 110, 11: 255}            # the credits breathe and sway
CREDIT_BUDGET = 100                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
# The house guard against swearing and slurs, plus this page's words for weapons and blows.
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3",
           "b063c1b9", "5f3f4681", "8ebcf604", "c548ea99"}

# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)) of each phrase.
HOOK_LINES = ((0, 0.0, 4.0), (1, 0.0, 4.0), (2, 0.0, 8.0), (4, 0.0, 4.0), (5, 0.0, 4.0), (6, 0.0, 6.0))   # from the hook's bar
ONSETS = {
    "h": [(4 + n, b, s, 8 + i) for i, (n, b, s) in enumerate(HOOK_LINES)],
    "a": [(12, 0.0, 2.0, 0), (12, 2.0, 6.25, 1), (13, 2.25, 2.25, 2), (14, 0.5, 3.25, 3), (14, 3.75, 4.25, 4),
          (16, 0.0, 3.25, 5), (16, 3.25, 4.25, 6), (17, 3.5, 4.5, 7)],
    "c": [(20 + n, b, s, 24 + i) for i, (n, b, s) in enumerate(HOOK_LINES)],
    "b": [(28, 0.0, 2.0, 14), (28, 2.0, 2.25, 15), (29, 0.25, 3.75, 16), (30, 0.0, 2.25, 17), (30, 2.25, 3.0, 18),
          (31, 1.25, 1.75, 19), (31, 3.0, 4.0, 20), (32, 3.0, 2.75, 21), (33, 1.75, 2.75, 22), (34, 0.5, 3.0, 23)],
    "e": [(36 + n, b, s, 24 + i) for i, (n, b, s) in enumerate(HOOK_LINES)],
    "o": [(44, 0.0, 4.0, 24), (45, 0.0, 4.0, 25), (46, 0.0, 8.0, 26)],
}
PAGE_LINES = 52                              # the page's sung lines (three verses, three hooks)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 23.2  HOOK 2: the phone rings' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung phrase in time order: hook, verse 1, hook, verse 2, hook, the outro."""
    return [Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
            for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)]


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """Private bar-pinned words at music/didn-t-wanna-know-captions.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Use checked bar pins by default. An explicit replacement page uses the original line layout."""
    out = _slots()
    if lyrics is not None and matches_page(lyrics, WRONG_PAGE):
        raise ValueError("This lyric sheet belongs to a different recording. Omit --lyrics to use checked captions.")
    sections, pinned = parse_lyrics(lyrics or "", tags={})
    if lyrics is None or pinned:
        return out, pin_captions(out, lyrics_source() if lyrics is None else lyrics)
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    used = set(PAGE.values())
    notes = [f"line {k + 1} of the page: not sung in this edit of the song (not shown)" for k in range(len(lines)) if k not in used]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':8} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:8} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   {PAGE[s.role] + 1:4d}  "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation, accents gone; None if there is none or it is BLOCKED."""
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


def road(k: int = 0) -> list:
    """A road running away to the horizon, its centre line dashed: 0 and 1 the dashes a half-dash further along (it
    rushes towards you); 2 a figure running up the middle of it."""
    k %= 3
    out = [(0, [[-100, -96], [-10, 54]]), (0, [[100, -96], [10, 54]]), (1, [[-96, 54], [96, 54]])]
    phase = 0.5 if k == 1 else 0.0
    for i in range(4):
        a, b = (i + phase) / 4, (i + phase + 0.45) / 4
        y0, y1 = -96 + 150 * (1 - (1 - a) ** 1.6), -96 + 150 * (1 - (1 - min(b, 0.98)) ** 1.6)
        out.append((1, [[0, round(y0)], [0, round(y1)]]))
    if k == 2:
        out += [(1, [[-30, 20], [-22, 26], [-14, 20], [-22, 14], [-30, 20]]), (1, [[-22, 14], [-24, -10], [-36, -26]]),
                (1, [[-24, -10], [-10, -22]]), (1, [[-36, 6], [-22, 8], [-10, 0]])]
    return out


def handshake(k: int = 0) -> list:
    """Two hands meeting: 0 reaching for each other, open; 1 clasped, three knuckles showing."""
    if k % 2 == 0:
        left = [(0, [[-100, -30], [-62, -18], [-50, -22], [-30, -8], [-34, 6], [-56, 10], [-100, 20]]),
                (1, [[-62, -18], [-62, 12]])]
        return left + [(r, [[-x, y] for x, y in s]) for r, s in left]
    arm = lambda sx: [(0, [[sx * 100, -40], [sx * 40, -24]]), (0, [[sx * 100, -4], [sx * 40, 12]]), (1, [[sx * 40, -30], [sx * 40, 18]])]
    clasp = [(0, [[-40, 12], [-10, 30], [24, 26], [40, 12], [40, -24], [10, -36], [-24, -30], [-40, -24]]),
             (1, [[-14, 26], [-12, 2]]), (1, [[2, 28], [2, 0]]), (1, [[18, 26], [16, 0]]), (1, [[-30, 14], [-12, 42], [6, 40]])]
    return arm(-1) + arm(1) + clasp


def boxing_ring(k: int = 0) -> list:
    """A boxing ring, seen from the front: posts, three ropes and the apron; 0 the ropes taut, 1 bowed in the middle
    where someone is thrown against them (on the ropes)."""
    sag = 0 if k % 2 == 0 else 1
    out = [(0, [[-96, -50], [-96, 70]]), (0, [[96, -50], [96, 70]]), (1, [[-60, -30], [-60, 82]]), (1, [[60, -30], [60, 82]]),
           (0, [[-100, -50], [100, -50], [100, -74], [-100, -74], [-100, -50]])]
    for y in (60, 30, 0):
        out.append((1, [[-96, y], [0, y - sag * (34 - y // 3)], [96, y]]))
    return out


def jacket(k: int = 0) -> list:
    """A zip-up jacket with a high collar: 0 zipped to the chin; 1 the collar turned up and cold air puffing out."""
    body = [[-34, 82], [-88, 58], [-100, -66], [-76, -70], [-62, 14], [-58, -92], [58, -92], [62, 14], [76, -70], [100, -66],
            [88, 58], [34, 82]]
    out = [(0, body), (0, [[-34, 82], [-30, 100], [30, 100], [34, 82]]), (1, [[0, 100], [0, -92]]),
           (1, [[-48, -40], [-24, -40]]), (1, [[24, -40], [48, -40]])]
    if k % 2:
        out = _all(out, scale=0.9, dy=-8) + [(1, _arc(-56, 104, 14, 10, 200, 340, 4)), (1, _arc(56, 104, 14, 10, 200, 340, 4)),
                                             (1, _arc(0, 112, 18, 10, 200, 340, 4))]
    return out


def snowflake(k: int = 0) -> list:
    """A snowflake of six arms, each with a pair of twigs: 0 small; 1 turned a twelfth and grown (it twinkles)."""
    turn, r = (0, 76) if k % 2 == 0 else (30, 100)
    out = []
    for i in range(6):
        a = math.radians(turn + 60 * i)
        c, s = math.cos(a), math.sin(a)
        p = lambda d, w: [round(d * c - w * s), round(d * s + w * c)]
        out.append((0, [[0, 0], p(r, 0)]))
        out.append((1, [p(0.82 * r, -0.2 * r), p(0.6 * r, 0), p(0.82 * r, 0.2 * r)]))
    return out


def ear(k: int = 0) -> list:
    """An ear: 0 alone; 1 with three arcs of sound coming in to it (it hears everything)."""
    out = [(0, [[10, -70], [-6, -86], [-30, -80], [-40, -56], [-28, -30], [-40, 0], [-44, 40], [-30, 76], [0, 92], [30, 80], [44, 50],
                [40, 10], [24, -14], [10, -40], [10, -70]]),
           (1, [[-14, 40], [-6, 62], [14, 64], [22, 40], [8, 20], [-2, 0]])]
    if k % 2:
        out += [(1, _arc(0, 4, 70 + 22 * i, 60 + 22 * i, 135, 225, 4)) for i in range(3)]
        out = _all(out, dx=30)
    return out


PICTURES = {
    "road": icons.Icon(road, 3, {11: 60}, "a road running to the horizon: the centre dashes rush at you, then a runner up the middle"),
    "handshake": icons.Icon(handshake, 2, {11: 90}, "two hands reaching for each other, then clasped: a deal, a friend"),
    "boxing_ring": icons.Icon(boxing_ring, 2, {11: 90}, "a boxing ring: the ropes taut, then bowed in the middle (thrown on the ropes)"),
    "jacket": icons.Icon(jacket, 2, {11: 90}, "a zip-up jacket, then the collar up and cold air puffing out"),
    "snowflake": icons.Icon(snowflake, 2, {6: 150, 5: 110}, "a snowflake, then turned and grown: it twinkles; spin it slowly"),
    "ear": icons.Icon(ear, 2, {11: 70}, "an ear, then sound coming in to it in three arcs: listening, hearing it all"),
}
icons.add(PICTURES, {"road": (3, {"travel", "story", "speed"}), "handshake": (2, {"story", "friends", "deal"}),
                     "boxing_ring": (3, {"sport", "story", "fight"}), "jacket": (2, {"clothes", "story", "cold"}),
                     "snowflake": (2, {"weather", "cold", "calm"}), "ear": (2, {"story", "music", "calm"})})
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


def sign(text: str, color: str, budget: int, height: float = 120, width: float = 260, x: float = 0, y: float = 0,
         plate: str | None = None) -> list[list[int]]:
    """One word on a road sign: the plain face in one colour, inside a rectangular plate (in `plate`, else the
    word's colour), with what points there is room for (the plate takes five)."""
    letters = art.shift(motion.lettering(text, FONT, color, height, budget=max(8, budget - 5), width=width), dx=x, dy=y)
    xs = [p[0] for p in letters if p[2]] or [x]
    w, h = min(336, max(abs(v - x) for v in xs) + 34), height / 2 + 30
    c = art.COLORS[plate or ("yellow" if color == "gold" else "purple" if color == "violet" else color)]
    box = [[round(x - w), round(y - h), 0, 0], [round(x + w), round(y - h), c, 0], [round(x + w), round(y + h), c, 0],
           [round(x - w), round(y + h), c, 0], [round(x - w), round(y - h), c, 0]]
    return box + letters


def sign_room(text: str, room: int) -> int:
    """Points for a sign: all its word needs to read whole, or what there is room for (never under its floor)."""
    return max(motion.floor_cost(text, FONT) + 13, min(motion.cost(text, FONT) + 5, room))


def readable(text: str | None, room: int) -> bool:
    return bool(text) and room >= motion.floor_cost(text, FONT) + 13


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 12                                   # points kept back from the room a frame has: about a tenth of a second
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
        return key_word(self.said(role), 0 if self.slots[role].kind == "caption" else n)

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
            beside=None, beside_names: tuple = (), height: float = 120, plate: str | None = None) -> show.Cue | None:
        """Word `index` of the line sung at `role` on a road sign, one colour, with `beside` (a picture, points) above
        it if there is room for both; or, with no lyrics page (or a word that stays off the wall), the `fallback`:
        (label, points, motion, names)."""
        said = self.key(role, index)
        room = min(150, self.room(bar(n, beat)) - SLACK)
        more = beside or []
        ring = motion.rays_round(8, plate or {"gold": "yellow", "violet": "purple"}.get(color, color), 285, 335)
        whole = motion.cost(said, FONT) + 5 if said else 0
        if said and (not readable(said, room - len(more)) or room - len(more) - len(ring) < whole <= room - len(ring)):
            more, beside = [], None          # no room for the picture (or for it and the rays): the word alone, whole
        if readable(said, room - len(more)):
            y = -90 if beside else 0
            ringed = room - len(more) - len(ring) >= whole      # long rays that sway, round the sign, if the word stays whole
            points = sign(said, color, min(motion.cost(said, FONT) + 5, room - len(more)), height * (0.85 if beside else 1),
                          y=y, plate=plate) + more + (ring if ringed else [])
            how = (f" under {', '.join(beside_names)}" if beside else "") + (" in a ring of rays" if ringed else "")
            return self.pic(n, beat, f"{what}: the line's word on a road sign ({color}){how}", points, motion_ or {11: 80}, role=role,
                            text=said, names=beside_names if beside else ())
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title word, a different way each time it comes back: (points, motion, how, pictures). Always one colour
    on a road sign, whole, with only a few lines round it, so it reads."""
    m = motion
    room = min(room, 150)
    if k == 0:
        phone = P("smartphone", 2, ("white", "red"), 70, x=0, y=-200)
        return (sign(WORD, "white", sign_room(WORD, room - len(phone)), 130, y=50) + phone, {11: 90},
                "on a white sign over the phone struck through", ("smartphone",))
    if k == 1:
        rays = m.rays_round(10, "red", 285, 335, 0.8)
        return (sign(WORD, "gold", sign_room(WORD, room - len(rays)), 140, y=0) + rays, {11: 150},
                "on a gold sign in a ring of red rays", ())
    if k == 2:
        phone = P("smartphone", 0, ("white", "cyan"), 80, x=-230, y=0)
        return (sign(WORD, "cyan", sign_room(WORD, room - len(phone)), 120, 200, x=70) + phone, {11: 140},
                "on a cyan sign beside the dark phone", ("smartphone",))
    fans = m.corner_fans(3, ("red", "green", "purple"), 0.45)
    return (sign(WORD, "white", sign_room(WORD, room - len(fans)), 130, y=110) + fans, {11: 200},
            "on a white sign between fans of beams in every colour", ())


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-3: THE HAZE SECTION. No picture on the wall: beams in the air over a night road, blue and white, few
    points and long lines: a rolling swell, a harp swept across the room, a corridor of light, a vortex, then the
    riser into the dark before the beat."""
    m = motion
    bw = ("blue", "white")
    s.lib(0, 0, "haze:rolling_swell", "Intro, haze: a swell of light rolling over the room, blue", colors=bw)
    s.lit(0, "Intro, haze: two sheets of light scissoring, blue and white", m.twin(BLUE, WHITE, 1), 1.75, beat=2.25)
    s.lib(1, 0, "haze:harp_sweep", "Intro, haze: a harp of beams swept across the room, white and blue", colors=("white", "blue"))
    s.lit(1, "Intro, haze: a fan thrown slowly side to side, blue and white", m.fan_scan(BLUE, WHITE, 0), 1.75, beat=2.25)
    s.lib(2, 0, "haze:triangle_corridor", "Intro, haze: a corridor of light, the road ahead, blue", colors=bw)
    s.lib(2, 2.25, "haze:beam_vortex", "Intro, haze: a vortex of beams turning, white and blue", colors=("white", "blue"))
    s.rise(3, "Riser: twelve beams strobing faster and faster, blue and white", lambda i: spec(m.STAR12, color=(BLUE, WHITE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 1.75, 0.3, 0.1, beat=0.25)


def _hook(s: Score, k: int) -> None:
    """One hook (bars H to H+7): k 0 money green and gold, 1 gold and red, 2 the rainbow. Each sung line gets its
    picture on its first syllable; the runner (then a horse, then a stampede), four bursts on the held shouts, the
    phone dark and struck through then ringing (THE MOTIF), the title word and the line's words on road signs."""
    m = motion
    H = DROPS[k]
    p = ("h", "c", "e")[k]
    role = lambda i: f"{p}{i}"
    name = lambda i: f"Hook {k + 1}, line {i + 1}"
    hue = (("green", "yellow"), ("yellow", "red"), None)[k]
    A, B = ((GREEN, GOLD), (GOLD, RED), (None, None))[k]
    pic = (lambda nm, st, size, **how: P(nm, st, hue, size, **how)) if k < 2 else (lambda nm, st, size, **how: R(nm, st, size, **how))
    r = m.rainbow
    every = "" if k < 2 else ", every colour"

    # The phone rings on the first syllable. Keep the word at 1.75 beats and the next stride on H+1.
    s.dark(bar(H) - 1.24, f"blackout before bar {H}")
    colors = ((WHITE, GREEN, GOLD, WHITE, GREEN), (GOLD, RED, WHITE, RED, GOLD), (WHITE, *RAINBOW[:-1]))[k]
    dial = ((m.STAR_RING, "arcs"), (m.SAW_RING, "arcs"), (m.PETALS, "arcs"))[k]
    shapes = [dial, (m.DASH_RING, "arcs"), (m.WEDGES,), (m.PINWHEEL,), (m.SUN, "arcs"),
              (m.STAR12,), (m.IRIS, "arcs"), (m.PETALS, "arcs")]
    steps = [spec(*shape, color=hue, rotate=206 + i * 7) for i, (shape, hue) in enumerate(zip(shapes, colors))]
    scenes = G.fit(steps, 1.25)
    s._add(show.program(bar(H), f"{name(0)}: the dial rings{every}", scenes),
           scenes=scenes, role=role(0), names=("dial",), lands=[])
    if k == 0:
        s.pic(H, 1.75, f"{name(0)}: THE RUNNER sprints for a stack of notes", P("runner", 0, ("white", "green"), 150, x=-120) +
              P("cash", 0, ("yellow", "green"), 110, x=150), {9: 150, 11: 40}, role=role(0), names=("runner", "cash"))
        s.pic(H, 3, "Hook 1: the A-Knot draws itself in inside green rays",
              art.fit_point_budget(brand.knot_partial(0.75, "yellow"), 30) + m.rays_round(8, "green", 260, 335),
              {6: 215}, names=("knot",))
    else:
        if k == 1:
            s.say(H, 1.75, role(0), -1, name(0), "gold",
                  (f"{name(0)}: the notes fanned out", pic("cash", 1, 220), {11: 110}, ("cash",)), {11: 200},
                  beside=pic("cash", 0, 70, y=200), beside_names=("cash",))
        else:
            s.pic(H, 1.75, f"{name(0)}: the notes fanned out in a wheel of beams of every colour, turning",
                  pic("cash", 1, 160) + m.radial(12, SIX, 335, 210), {6: 175}, role=role(0), names=("cash",))
        s.pic(H, 3, f"{name(0)}: the runner lunges for the notes{every}",
              pic("runner", 0, 165, x=-110) + pic("cash", 0, 100, x=140), {9: 175, 11: 40},
              role=role(0), names=("runner", "cash"))

    # line 2 (H+1): running, four sung notes
    tones = hue or SIX[::2]
    speed = [q for i, y in enumerate((-50, 10, 70)) for q in [[-330, y, 0, 0], [-170, y, art.COLORS[tones[i % len(tones)]], 0]]]
    s.pic(H + 1, 0, f"{name(1)}: the runner's other stride, speed lines behind, running across the wall" + every, pic("runner", 1, 200, x=40) + speed, {9: 175, 11: 60},
          role=role(1), names=("runner",))
    if k < 2:
        s.lit(H + 1, f"Hook {k + 1}: the star strobing on the four sung notes", m.star_strobe(A, B, 1)[:8], 2.25, beat=1.75)
    else:
        s.lib(H + 1, 1.75, "logo:knot_diamond", "Rainbow: the A-Knot in a diamond, tumbling, every colour", colors=SIX, names=("knot",))

    # line 3 (H+2, H+3): the road, then four held shouts
    if k == 1:
        s.lib(H + 2, 0, "prog:animation_a:7", f"{name(2)}: a galloping horse (the projector's own animation): the held shouts are what you shout at a horse",
              beats=8, recolor=(GOLD,), names=("horse",), role=role(2))
    else:
        if k == 0:
            s.pic(H + 2, 0, f"{name(2)}: the runner on the road, the dashes rushing", P("road", 2, ("white", "green"), 250), {11: 60},
                  role=role(2), names=("road", "runner"))
            s.say(H + 2, 1.5, role(2), 11, name(2), "green",
                  (f"{name(2)}: the road rushing at you", P("road", 1, ("yellow", "green"), 260), {11: 90}, ("road",)), {11: 200},
                  beside=P("road", 1, ("yellow", "green"), 80, y=210), beside_names=("road",))
            s.lit(H + 2, "Hook 1: gates rushing past, green and gold", busy(m.gate_rush(GREEN, GOLD, 0), "twist")[:4], 1.0, beat=3.0)
        else:
            s.lib(H + 2, 0, "seq:stampede", f"{name(2)}: the herd gallops past: the runner became a horse, now a stampede", beats=4,
                  names=("stampede",), role=role(2))
            s.pic(H + 2, 1.5, f"{name(2)}: the road rushing at you, every colour", R("road", 1, 260), {11: 90}, role=role(2), names=("road",))
            s.lit(H + 2, "Rainbow: gates rushing past in every colour", busy(r(m.gate_rush, 0), "twist")[:4], 1.0, beat=3.0)
        shouts = (("red", "yellow"), ("yellow", "white"), ("green", "yellow"), ("white", "red")) if k == 0 else None
        for i in range(4):
            colors = shouts[i] if shouts else (SIX[i], SIX[(i + 3) % 6])
            s.pic(H + 3, i, f"{name(2)}: held shout {i + 1}: a comic-book burst" + every,
                  P("shock", i % 2, colors, 170 + 30 * i), {6: 140 + 10 * i}, role=role(2), names=("shock",))

    # line 4 (H+4): a month ago nobody wanted to know: the phone dark and struck through, then the title word
    s.pic(H + 4, 0, f"{name(3)}: THE MOTIF: the phone dark, struck through" + every, pic("smartphone", 2, 230), {11: 90}, role=role(3),
          names=("smartphone",))
    points, motion_, how, names = the_word((0, 1, 3)[k], s.room(bar(H + 4, 1.5)) - SLACK)
    s.pic(H + 4, 1.5, f"{name(3)}: '{WORD}' {how}", points, motion_, role=role(3), names=names, text=WORD)
    s.lit(H + 4, f"Hook {k + 1}: four stars chasing" + every, busy(m.star_chase(A, B, 0) if k < 2 else r(m.star_chase, 0))[:4], 1.0, beat=3.0)

    # line 5 (H+5): the dough, then THE PHONE ringing
    s.pic(H + 5, 0, f"{name(4)}: the dough: a stack of notes, fanned out", pic("cash", 1, 240), {11: 110}, role=role(4), names=("cash",))
    if k == 0:
        ring, how, phone = P("smartphone", 1, ("white", "green"), 170) + m.rays_round(10, "green", 260, 335), "ringing, small, in a ring of green rays", "smartphone"
    elif k == 1:
        ring, how, phone = P("telephone", 2, ("yellow", "red"), 190) + m.rays_round(14, "yellow", 250, 335), "ringing harder, in a ring of gold rays", "telephone"
    else:
        ring, how, phone = m.radial(18, SIX, 335, 230) + R("telephone", 3, 170), "off the hook, in a burst of beams of every colour", "telephone"
    s.pic(H + 5, 1.25, f"{name(4)}: THE MOTIF: the phone {how}", ring, {11: 120}, role=role(4), names=(phone,))
    s.lit(H + 5, f"Hook {k + 1}: a ladder of beams climbing" + every, busy(m.ladder(A, B, 1) if k < 2 else r(m.ladder, 1))[:4], 1.25, beat=2.75)

    # line 6 (H+6, H+7): the road applauds
    if k == 2:
        s.lib(H + 6, 0, "prog:animation_a:6", f"{name(5)}: an eagle soaring (the projector's own animation): the applause, made it",
              beats=8, recolor=(GOLD,), names=("eagle",), role=role(5))
        return
    s.pic(H + 6, 0, f"{name(5)}: hands clapping", P("hands", k, hue, 220), {11: 200}, role=role(5), names=("hands",))
    if k == 0:
        s.lit(H + 6, "Hook 1: curtains of beams scanning, green and gold", busy(m.curtain(GREEN, GOLD, 0), "flip")[:8], 2.5, beat=1.5)
    else:
        s.lib(H + 6, 1.75, "logo:wall_corners", "Hook 2: the A-Knot in a frame of corner beams, gold and red", colors=("yellow", "red"),
              names=("knot",))
    s.say(H + 7, 0, role(5), -1, name(5), ("gold", "red")[k],
          (f"{name(5)}: three friends waving", P("people", 1, hue, 240), {11: 60}, ("people",)), {11: 200},
          beside=P("road", 0, hue, 90, y=200), beside_names=("road",))


def _turnaround(s: Score, n: int, look: str, label: str, colors: tuple, names: tuple = ()) -> None:
    """The bar with the bass gone before a verse (11, 27): a look in the air, then the verse hits out of the dark.
    Beams with no A-Knot in them spin, sweeping the room (the mark itself is never rotated)."""
    cue = s.lib(n, 1.5, look, label, colors=colors, names=names)
    if cue is not None and cue.kind == "frame" and not names:
        cue.cnf = [0] * 13
        cue.cnf[6], cue.cnf[11] = 165, 120


def _verse1(s: Score) -> None:
    """Bars 12-18: verse 1, envy (green and violet): a picture on each line, a word on a road sign where there is
    room, beams and the A-Knot between."""
    m = motion
    gv = ("green", "purple")
    s.hit(12, "VERSE 1, line 1: an arrow aimed, in a ring of violet rays (they come for him)", P("arrow", 0, ("green", "white"), 150) +
          m.rays_round(12, "purple", 220, 335), {11: 90}, blackout=VERSE_BLACKOUT, role="a0", names=("arrow",))
    s.pic(*s.on("a1"), "Verse 1, line 2: a green eye: envy", P("eye", 0, ("green", "white"), 240), {11: 150}, role="a1", names=("eye",))
    s.lit(12, "Verse 1: rails rushing past, green and violet", busy(m.rails(GREEN, VIOLET, 1), "twist")[:4], 1.0, beat=3.5)
    s.say(*s.on("a1", 2.5), "a1", 0, "Verse 1, line 2", "green",
          ("Verse 1, line 2: the eye narrows", P("eye", 3, ("green", "purple"), 250), {11: 150}, ("eye",)), {11: 200})
    s.pic(*s.on("a2"), "Verse 1, line 3: two arrows chasing round: it comes back round", P("repeat", 0, gv, 240), {6: 170}, role="a2",
          names=("repeat",))
    s.pic(*s.on("a3"), "Verse 1, line 4: a head nodding, thinking", P("head_nod", 0, ("purple", "white"), 220), {7: 160}, role="a3",
          names=("head_nod",))
    s.say(*s.on("a3", 1.75), "a3", 2, "Verse 1, line 4", "violet",
          ("Verse 1, line 4: a spiral turning in the head", P("spiral", 1, gv, 230), {6: 200}, ("spiral",)), {11: 200})
    s.pic(*s.on("a4"), "Verse 1, line 5: an ear", P("ear", 0, ("white", "green"), 220), {11: 70}, role="a4", names=("ear",))
    s.lit(15, "Verse 1: rings rushing out, green and violet", busy(m.tunnel(GREEN, VIOLET, 0), "twist")[:4], 1.25, beat=1.25)
    s.pic(*s.on("a4", 2.75), "Verse 1, line 5: sound coming in to the ear from every side", P("ear", 1, ("white", "green"), 240), {11: 90},
          role="a4", names=("ear",))
    s.pic(*s.on("a5"), "Verse 1, line 6: two hands reaching for each other", P("handshake", 0, gv, 250), {11: 90}, role="a5",
          names=("handshake",))
    s.say(*s.on("a5", 1.5), "a5", 0, "Verse 1, line 6", "white",
          ("Verse 1, line 6: the hands clasped", P("handshake", 1, gv, 260), {11: 120}, ("handshake",)), {11: 200}, plate="green")
    s.pic(*s.on("a6"), "Verse 1, line 7: a boxing ring, the ropes taut", P("boxing_ring", 0, ("white", "purple"), 240), {11: 90}, role="a6",
          names=("boxing_ring",))
    s.lib(17, 1.0, "logo:knot_hexagon", "Verse 1: the A-Knot in a hexagon, turning, green and violet", colors=gv, names=("knot",))
    s.lit(17, "Verse 1: orbits of light, green and violet", busy(m.orbit(GREEN, VIOLET, 0))[:4], 1.0, beat=2.5)
    s.pic(*s.on("a7"), "Verse 1, line 8: the road, the dashes rushing at you", P("road", 1, ("white", "green"), 250), {11: 60}, role="a7",
          names=("road",))
    s.say(*s.on("a7", 1.25), "a7", 0, "Verse 1, line 8", "violet",
          ("Verse 1, line 8: a runner up the middle of the road", P("road", 2, gv, 260), {11: 90}, ("road",)), {11: 200})


def _breakdown(s: Score, n: int, look: str, label: str, colors: tuple, hue: tuple, rise_label: str, beat: float = 2.75) -> None:
    """The bass gone before a hook (bar 19, 35): beams in the haze from the bar before's last beats, then a riser
    into the dark."""
    m = motion
    s.lib(n - 1, beat, look, label, colors=colors)
    s.rise(n, rise_label, lambda i: spec(m.STAR12, color=hue[i % 2], rotate=(64 - 7 * i) % 65, zoom=225), 1.25, 0.3, 0.1, beat=beat - 2.5)


def _verse2(s: Score) -> None:
    """Bars 28-34: verse 2, the cold (cyan, white and blue): friends, talk kept low, the ropes, the road; the two
    lines about a fight get a burst, a bolt and beams, never the words; the jacket and the snowflake; the phone."""
    m = motion
    cw = ("cyan", "white")
    s.hit(28, "VERSE 2, line 1: two hands clasped inside rays, cyan: the bro", P("handshake", 1, ("white", "cyan"), 170) +
          m.rays_round(12, "blue", 230, 335), {11: 90}, blackout=VERSE_BLACKOUT, role="b0", names=("handshake",))
    s.pic(*s.on("b1"), "Verse 2, line 2: a speech bubble, small: talk kept low", P("bubble", 0, cw, 150, y=-80), {11: 60}, role="b1",
          names=("bubble",))
    s.pic(*s.on("b2"), "Verse 2, line 3: a bubble answering, still low", P("bubble", 1, ("white", "blue"), 180, y=-60), {11: 60}, role="b2",
          names=("bubble",))
    s.say(*s.on("b2", 1.75), "b2", 7, "Verse 2, line 3", "cyan",
          ("Verse 2, line 3: the answer grows", P("bubble", 2, cw, 240), {11: 90}, ("bubble",)), {11: 200})
    s.pic(*s.on("b3"), "Verse 2, line 4: three friends, waving", P("people", 1, cw, 250), {11: 60}, role="b3", names=("people",))
    s.pic(*s.on("b4"), "Verse 2, line 5: the boxing ring, the ropes bowed", P("boxing_ring", 1, ("white", "cyan"), 250), {11: 120}, role="b4",
          names=("boxing_ring",))
    s.lit(30, "Verse 2: a fan thrown side to side, cyan and white", m.fan_scan(CYAN, WHITE, 1)[:4], 1.5, beat=3.75)
    s.pic(*s.on("b5"), "Verse 2, line 6: a map pin on the road", P("pin", 0, ("cyan", "white"), 110, y=120) + P("road", 0, ("white", "blue"), 160, y=-130),
          {11: 60}, role="b5", names=("pin", "road"))
    s.pic(*s.on("b6"), "Verse 2, line 7: a comic-book burst (no words for the fight)", P("shock", 0, ("white", "blue"), 230), {6: 150},
          role="b6", names=("shock",))
    s.lit(32, "Verse 2: the star strobing, white and cyan", m.star_strobe(WHITE, CYAN, 0)[:8], 2.25, beat=0.75)
    s.pic(*s.on("b7"), "Verse 2, line 8: a bolt tumbling (no words for the blow)", P("bolt", 1, ("white", "cyan"), 250), {7: 160, 8: 230},
          role="b7", names=("bolt",))
    s.lit(33, "Verse 2: rings rushing out, blue and white", busy(m.tunnel(BLUE, WHITE, 1), "twist")[:4], 1.25, beat=0.5)
    s.pic(*s.on("b8"), "Verse 2, line 9: a zip-up jacket", P("jacket", 0, ("white", "cyan"), 240), {11: 90}, role="b8", names=("jacket",))
    s.say(*s.on("b8", 1.5), "b8", -1, "Verse 2, line 9", "cyan",
          ("Verse 2, line 9: the collar up, cold air puffing", P("jacket", 1, ("white", "cyan"), 250), {11: 90}, ("jacket",)), {11: 200},
          beside=P("snowflake", 1, ("white", "cyan"), 80, y=210), beside_names=("snowflake",), plate="blue")
    s.pic(*s.on("b9"), "Verse 2, line 10: a face laughing", P("laugh", 1, ("white", "blue"), 230), {11: 60}, role="b9", names=("laugh",))
    points, motion_, how, names = the_word(2, s.room(bar(*s.on("b9", 1.75))) - SLACK)
    s.pic(*s.on("b9", 1.75), f"Verse 2, line 10: '{WORD}' {how}", points, motion_, role="b9", names=names, text=WORD)


def _outro(s: Score) -> None:
    """Bars 44-47: the hook's first lines again with the bass gone, gold and white: the credits, each on its own sign
    with the runner beside it, the title over the road, then THE PHONE picked up beside the A-Knot drawing itself in;
    dark before the song stops."""
    m = motion
    gw = ("yellow", "white")
    for i, credit in enumerate(CREDITS):
        s.pic(44 + i, 0, f"Credit: '{credit}' on a gold sign, the runner beside it, in fans of beams (Futural)",
              sign(credit, ("gold", "white")[i], CREDIT_BUDGET, 110, 250, x=60, y=40, plate=("white", "yellow")[i]) +
              P("runner", i, gw, 90, x=-260, y=40) + m.corner_fans(4, gw, 0.38), CREDIT_MOTION, role=f"o{i}", names=("runner",),
              text=credit, least=0.5)
    s.pic(46, 0, f"The title: '{CREDIT_TITLE}' over the road (Futural, gold and white)",
          m.lettering(CREDIT_TITLE, FONT, "champagne", 90, y=150, budget=96, width=330) + P("road", 1, gw, 150, y=-160),
          CREDIT_MOTION, role="o2", names=("road",), text=CREDIT_TITLE, least=0.5)
    s.lit(46, "Outro: fans of beams from the corners, gold and white", busy(m.fan_scan(GOLD, WHITE, 1))[:8], 2.0, beat=3.25)
    s.pic(47, 1.25, "THE MOTIF at the end: the phone picked up, the A-Knot drawing itself in beside it, gold",
          P("telephone", 4, gw, 150, x=-160) + art.shift(art.fit_point_budget(brand.knot_partial(0.9, "white"), 50), dx=150, scale=0.5),
          {12: 140, 11: 120}, names=("telephone", "knot"))                # drawing itself in, again and again
    s.dark(bar(47, 3.6), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: in the hooks and
       verses it turns like a coin (sideways and over the top in turn) so the wall never stops between beam lists;
       elsewhere it sways (a warp of at least WARP_FLOOR). Words never turn (they must stay readable): they sway
       harder instead."""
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
    _hook(s, 0)
    _turnaround(s, 11, "haze:sunburst_breathe", "Turnaround, haze: a sunburst breathing in the air, green and gold", ("green", "yellow"))
    _verse1(s)
    _breakdown(s, 19, "haze:helix_storm", "Breakdown, haze: a storm of helices turning through the room, violet and gold",
               ("purple", "yellow"), (GOLD, RED), "Riser: twelve beams strobing faster and faster, gold and red")
    _hook(s, 1)
    _turnaround(s, 27, "logo:wall_cross", "Turnaround: the A-Knot behind crossed curtains of beams, cyan and white", ("cyan", "white"),
                names=("knot",))
    _verse2(s)
    _breakdown(s, 35, "haze:portal", "Breakdown, haze: a portal of light opening, cyan and white", ("cyan", "white"),
               (WHITE, CYAN), "Riser: twelve beams strobing faster and faster, white and cyan", beat=3.25)
    _hook(s, 2)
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
    rows_ = [f"  {'line':8} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:8} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.didn_t_wanna_know [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/didn-t-wanna-know-icons.png"))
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
