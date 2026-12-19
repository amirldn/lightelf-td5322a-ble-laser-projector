"""On Sum (MPH Remix) by TOKiMONSTA, MPH, Anderson .Paak and Rae Khalil: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/on-sum-mph-remix.mp3, which git ignores), and neither are its words
(a pasted lyrics page at music/on-sum-mph-remix-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 134.999 BPM, bar 0 at 1.010 s, so bar n starts at 1.010 + 1.777791 n seconds. Checked, not trusted: the
analyser's 135 is right here (songs at this tempo have been hip-hop at 90 read two thirds too fast, and this one is a
90-ish R&B song remixed, so it had to be proved). The onset strength's self-similarity in the drops is 0.68 at one
beat of 135 (0.444 s) and 0.21 at one beat of 90 (0.667 s), the hats sit on the off-sixteenths of every 135 beat,
and the vocal chops repeat every two bars of 135. The bar line: the bass comes in at 43.677, 114.788 and 185.899 s,
against bars 24, 64 and 104 at 43.677, 114.789 and 185.900 (the analyser's 1.020 put it 11 ms late).

THE SONG, as whole bars (an MPH garage remix round an R&B love song; the lyrics page is the original's, and the
remix sings every line of it once, in order, which the vocal's own repeats pin down: the intro's vocal comes back
note for note over drop 1's second half, the three pre-drops are one take, and the break's second half is the
outro's):

    bars   0-15   INTRO: verse 1 over keys and a low bass (lines 1-9: floating, flying, bulletproof)
    bars  16-23   BUILD 1, the bass out: the pre-hook (lines 10-14: the jackpot, heaven, closer than ever);
                  the last line is sung in the dark before the drop
    bars  24-39   DROP 1, the hook chopped over the drop (lines 15-18)
    bars  40-55   DROP 1 goes on with verse 2 over it (lines 19-27, the intro's take)
    bars  56-63   BUILD 2, the same take as build 1 (lines 28-32)
    bars  64-79   DROP 2, the hook again (lines 33-36)
    bars  80-95   THE BREAK: half the bass, the hats gone, the hook sung slow (lines 37-43)
    bars  96-103  BUILD 3, the same take (lines 44-48)
    bars 104-119  DROP 3, the hook (lines 49-52): THE PEAK
    bars 120-127  OUTRO, the break's second half again (lines 53-55); the song ends at bar 128 (228.6 s)

THE STORY. Being so in love it feels like being high: no need for plans or a flight away, their home is up in the
clouds and nothing can hurt them; he starts arguments only to provoke her; he wins big, his lifelong search for
paradise is nearly over and within reach; she is the only high he needs, no substance required, he just cruises by. The lead is THE HOUSE IN THE SKY (a new picture, `cloud_house`: a
little house on a cloud), which is also THE MOTIF; the climb is THE STAIRWAY (a new picture, `stairway`: steps up
to a cloud and a halo, then a figure on them, then the figure reaching the halo).

  * The intro (0-15), cyan and white, floating: a cloud drifting (nothing to do); a heart; a jet climbing away; THE
    MOTIF first, small, in long cyan rays (the sky); a shield (bulletproof, a new picture) and its word; cupid's
    arrow; hands reaching; the boxing ring (the fight; no words); the mercury rising and its word; beams of
    spirals, weaves and a lattice of light between.
  * Build 1 (16-23), gold and white, heaven: a coin spinning (the jackpot); a gem glinting; THE STAIRWAY to a halo
    and its word; the A-Knot in a roundel of light; the figure climbing to catch it and its word; a riser.
  * Drop 1 (24-39), violet and gold, the high: THE MOTIF out of the dark round the A-Knot drawing itself in, twenty
    beams; the hook's title, ON SUM, a different way each time (`on_sum`); a spiral melting; a dust devil; the
    A-Knot echoed; no smoking (a new picture: the sign, then the smoke curling into a heart); a car rolling through.
  * Drop 1 goes on (40-55), cyan, violet and white: verse 2, every picture one step on (light falling from the
    cloud, the heart pumping, the projector's own BIRD swooping for "flying", THE MOTIF in cyan rays with its word,
    the shield with a bullet glancing off, the couple twirling, the hands clasped, the ring's ropes bowed, a rocket).
  * Build 2 (56-63) is THE HAZE SECTION, green and white: beams in the air and no picture, a haze look on every line
    (a swell rolling, a double helix, a portal, a gateway), fans and sweeps between, a riser.
  * Drop 2 (64-79), red and gold, hotter: THE MOTIF doubled in twenty-four beams; the title again; no smoking with
    its heart; the car flat out; the projector's own SWIRL for two bars; the A-Knot in a beam of light; infinity.
  * The break (80-95), blue and violet, the slow hook: the couple; the sign; lips and a heart; the cyclist rolling;
    the title rolling up the wall; the projector's own LOTUS; the A-Knot on a badge; a horizon grid, waves.
  * Build 3 (96-103), gold and red: the banknotes fanned; the gem; THE STAIRWAY with the figure on it, then
    reaching the halo, both with their words; a riser.
  * Drop 3 (104-119) is THE RAINBOW: THE MOTIF in every colour in thirty beams of every colour; the title in rainbow
    rays; a HAZE SWEEP (this drop drew one); the A-Knot in every colour; no smoking and the car in every colour;
    then the end of the story: THE MOTIF drawing itself in beside the A-Knot drawing itself in, in gold.
  * The outro (120-127), cyan and gold, answers the intro: the credits, one name a line: TOKIMONSTA, ANDERSON .PAAK,
    RAE KHALIL, MPH, then the title ON SUM; dark as the song stops.
  * THE MOTIF, THE HOUSE IN THE SKY: small in cyan rays (bar 3); round the knot drawing itself in, twenty violet and
    gold beams (24); with its light and its word in cyan rays (43); doubled, twenty-four red and gold beams (64);
    with the moon and stars in blue (88); in every colour in thirty rainbow beams (104); drawing itself in beside the
    knot, gold, at the end (118).
  * The hook's title, ON SUM, comes back four times and never looks the same twice (`on_sum`).

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is SKY AND HIGH (cyan sky, heaven's
gold, the high's violet and gold, a green haze, a red-hot second drop, a blue and violet come-down); the line's words
are written in TIMES ITALIC, leaning like someone floating, one colour, on a WAVY LINE OF LIGHT like heat shimmer
(never crossed by a beam); the credits in ROMAN DUPLEX; the signature effect family is THE TRIP: spirals, waves and
melting geometry (pinwheels, weaves, liquid sheets, spirals, a spiral melting, waves flowing, infinity, a spirograph
of five and two, a horizon grid, a dust devil, stars morphing, rings falling away, a cross of blades turning);
haze looks the recent songs did not use (a rolling swell, a double helix, a portal, a gateway); the projector's own
bird, swirl and lotus.

COLOUR, a plan per section: cyan and white (intro); gold and white (build 1); violet and gold (drop 1); cyan,
violet and white (verse 2 over the drop); green and white (the haze); red, gold and white (drop 2); blue and violet
(the break); gold and red (build 3); THE WHOLE RAINBOW only from bar 104 (PEAK); gold (the end); cyan and gold
(the credits).

CREDITS: TOKIMONSTA (bar 121), ANDERSON .PAAK (122), RAE KHALIL (123, on line 54), MPH (124), each about two
seconds, then the title ON SUM (125, on the last line), in Roman Duplex with a wavy line under it; dark at bar 128.

Where the words go was measured on the song, but only to about a beat: the voice sits in the mix with chords in its
band and a pitch tracker found no steady melody, so each line was placed from the onsets of the part that does not
repeat (librosa's nearest-neighbour filter) in the voice's band, per sixteenth, dealt in order and checked against
the vocal's repeats (bars 0-15 = 40-55, 16-23 = 56-63 = 96-103, 88-95 = 120-127, all the same take). The intro's
and the break's line starts are good to about a quarter beat, the build's and the chopped hook's to about a beat.
`.venv/bin/python -m shows.tracks.on_sum_mph_remix --slots --no-words` prints where each line lands without it.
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
    from shows.tracks import on_sum_mph_remix as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "On Sum - MPH Remix"
ARTIST = "TOKiMONSTA, MPH, Anderson .Paak, Rae Khalil"
CREDITS = ("TOKIMONSTA", "ANDERSON .PAAK", "RAE KHALIL", "MPH")
CREDIT_TITLE = "ON SUM"
AUDIO = "music/on-sum-mph-remix.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "on-sum-mph-remix-lyrics.txt"
DURATION = 232.848

BPM = 134.999
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.010                     # bar 0: the bass lands on bars 24, 64 and 104 (the analyser said 1.020: 11 ms late)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (0, "INTRO: floating"), (16, "BUILD 1: heaven"), (24, "DROP 1: the high"), (40, "DROP 1: verse 2"),
    (56, "BUILD 2: beams in the haze"), (64, "DROP 2: hotter"), (80, "THE BREAK: the slow hook"),
    (96, "BUILD 3: catching it"), (104, "THE PEAK: RAINBOW"), (120, "outro: credits")]
DROPS = (24, 64, 104)                          # the hits, each out of the dark after a riser
RISERS = DROPS
PEAK = 104                                     # the rainbow waits for this bar
MOTIF = (3, 24, 43, 64, 88, 104, 118)          # where THE HOUSE IN THE SKY comes back
HAZE_BARS = (56, 64)                           # the haze section: beams in the air, no picture
BUILTINS = ((41.5, 43.5), (72.5, 74.5), (82, 84))  # the projector's own animations (bars): not judged by video
BLACKOUT = 0.72
SHORT_BLACKOUT = 0.25
WORD_FONT = "Times Italic"                     # the line's word: leaning, like someone floating
CREDIT_FONT = "Roman Duplex"                   # the credits and the title
TITLE_WORDS = ("ON", "SUM")                    # the title's own words (the only words up without the lyrics page)
OWN_WORDS = TITLE_WORDS + (CREDIT_TITLE,)      # plus CREDITS
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((0, 16, 160), (16, 24, 175), (24, 56, 220), (64, 80, 240), (80, 96, 215), (96, 120, 230))   # where still
                                              # pictures turn like a coin, how fast (all but the haze build and the credits)
HAZE_SWEEPS = {n: random.Random(f"on-sum-mph-remix:{n}").random() < 1 / 3 for n in DROPS + (40,)}   # 1 in 3 a drop
WARP_FLOOR = 160                               # the least sway a frame has anywhere else
ROLL = 140                                     # the break's title rolls slowly up the wall (it still reads)
WORD_SWAY = 200                                # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 215}                      # the credits sway (no pulse: each lives about a bar)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung) from the section's first bar.
VERSE = [(0, 0.0, 2.0), (0, 3.0, 2.5), (1, 2.0, 4.5), (3, 2.0, 4.0), (5, 1.25, 5.5), (7, 1.5, 4.0), (9, 0.5, 5.0),
         (11, 1.0, 6.0), (13, 0.0, 7.0)]                                          # from bar 0 / 40
BUILD = [(0, 0.25, 5.0), (2, 1.5, 5.0), (3, 3.5, 6.0), (5, 3.0, 5.0), (7, 2.0, 2.0)]   # from 16 / 56 / 96
HOOK = [(0, 1.0, 5.0), (3, 0.0, 6.0), (7, 2.25, 4.0), (11, 3.0, 4.0)]                # from 24 / 64 / 104
BREAK = [(0, 0.0, 4.0), (1, 1.0, 4.5), (4, 0.0, 4.0), (5, 0.0, 5.5), (8, 0.0, 7.0), (11, 1.0, 4.5), (13, 1.0, 4.5)]  # from 80
OUTRO = [(0, 0.0, 6.0), (3, 1.0, 4.5), (5, 1.0, 4.5)]                                 # from 120
PARTS = (("a", 0, VERSE), ("b", 16, BUILD), ("c", 24, HOOK), ("d", 40, VERSE), ("h", 56, BUILD), ("k", 64, HOOK),
         ("r", 80, BREAK), ("q", 96, BUILD), ("z", 104, HOOK), ("o", 120, OUTRO))


def _onsets() -> dict:
    out, line = {}, 0
    for part, base, rows in PARTS:
        out[part] = [(base + n, beat, beats, line + k) for k, (n, beat, beats) in enumerate(rows)]
        line += len(rows)
    return out


ONSETS = _onsets()
PAGE_LINES = 55                                # the page's lines
DROPPED = {"b4": 24, "h4": 64, "q4": 104}      # lines sung in the dark before a hit: the dark is theirs
HAZED = ("h0", "h1", "h2", "h3")               # the haze build's lines: a haze look on each, no picture
HIT_LINES = {"c0": 24, "k0": 64, "z0": 104}    # the hook's first line, a beat after the drop: the hit is its picture
HOOK_SPOTS = ("c1", "k1", "r4", "z1")          # the hook's title, ON SUM, in order (`on_sum`)
CREDIT_LINES = ("o0", "o1", "o2")              # the outro's lines carry the credits


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the high' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice: where words go ----------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line in time order."""
    return sorted((Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
                   for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)), key=lambda s: s.bar)


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/on-sum-mph-remix-lyrics.txt if it is there, else nothing."""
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
    notes = [f"line {k + 1} of the page: no slot" for k in range(len(lines)) if k not in used]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'line':6} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = math.floor(s.bar), (s.bar % 1) * 4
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


def words_of(text: str | None) -> list[str]:
    """The sung words of a line: the echo in brackets after it is left out."""
    return [w for w in re.split(r"[\s\-\u2014]+", re.sub(r"\(.*?\)", " ", text or "")) if re.sub(r"[^A-Za-z0-9]", "", w)]


def key_word(text: str | None, n: int = 0) -> str | None:
    """Word n of a line (the first by default), clean, or None. A word with an apostrophe is passed over (it
    would read wrong without it)."""
    words = words_of(text)
    if not words or not -len(words) <= n < len(words) or "'" in words[n] or "\u2019" in words[n]:
        return None
    return clean(words[n])


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons.arc


def _r(stroke) -> list:
    return [[round(x), round(y)] for x, y in stroke]


def _cloud(cx: float, cy: float, w: float, n: int = 3) -> list:
    """A cloud as one closed stroke: three bumps over a flat bottom, `w` its half-width."""
    left = _arc(cx - 0.5 * w, cy + 0.2 * w, 0.35 * w, 0.35 * w, 250, 80, n + 1)
    mid = _arc(cx, cy + 0.4 * w, 0.45 * w, 0.45 * w, 150, 30, n + 1)
    right = _arc(cx + 0.5 * w, cy + 0.2 * w, 0.35 * w, 0.35 * w, 100, -70, n + 1)
    return _r(left + mid + right + [left[0]])


def cloud_house(k: int = 0) -> list:
    """A little house sitting on a cloud (a home in the sky): 0 the house on its cloud; 1 a heart in the window and
    warmth rising off the roof; 2 at night, a crescent moon and a star beside it."""
    k %= 3
    out = [(1, _cloud(0, -88, 96)), (0, [[-34, -4], [-34, 38], [0, 72], [34, 38], [34, -4]]),
           (0, [[-10, -4], [-10, 22], [10, 22], [10, -4]])]
    if k == 1:
        out[2] = (1, [[0, 6], [-10, 16], [-6, 24], [0, 20], [6, 24], [10, 16], [0, 6]])
        out += [(1, [[x, 84], [x * 1.4, 98]]) for x in (-30, 30)]
    if k == 2:
        out += [(1, _r(_arc(-66, 66, 20, 20, 60, 300, 4) + _arc(-56, 66, 15, 15, 260, 100, 3))),
                (1, [[62, 60], [70, 72], [78, 60], [70, 48], [62, 60]])]
    return out


def shield(k: int = 0) -> list:
    """A shield (safe, bulletproof): 0 a shield with a chevron; 1 a bullet glancing off it with a spark."""
    k %= 2
    body = [[-66, 78], [0, 90], [66, 78], [64, 20], [48, -32], [24, -70], [0, -94], [-24, -70], [-48, -32], [-64, 20], [-66, 78]]
    out = [(0, body), (1, [[-36, 30], [0, -6], [36, 30]])]
    if k:
        out += [(1, [[70, 40], [92, 52]]), (1, [[72, 30], [96, 26]]), (1, [[70, 20], [88, 2]]),
                (0, [[84, 76], [98, 84], [94, 90], [80, 82], [84, 76]])]
    return out


def stairway(k: int = 0) -> list:
    """A stairway up into a cloud under a halo (heaven): 0 the steps; 1 a figure halfway up; 2 the figure at the
    top reaching up for the halo, light coming off it."""
    k %= 3
    steps = [[-96, -96]]
    for i in range(5):
        x, y = -96 + 22 * i, -96 + 24 * i
        steps += [[x, y + 24], [x + 22, y + 24]]
    out = [(0, steps), (1, _cloud(50, 22, 50, 2)), (1, _r(_arc(52, 86, 26, 8, 0, 360, 6)))]

    def figure(x, y, reach):
        arm = [[x - 10, y + 24], [x, y + 34], [x + 4, y + 60]] if reach else [[x - 10, y + 22], [x, y + 34], [x + 10, y + 22]]
        return [(0, [[x - 8, y], [x, y + 18], [x + 8, y]]), (0, [[x, y + 18], [x, y + 40]]), (0, arm),
                (1, _r(_arc(x, y + 48, 7, 7, 0, 360, 5)))]
    if k == 1:
        out += figure(-50, -48, False)
    if k == 2:
        out += figure(20, 20, True) + [(1, [[30, 72], [16, 80]]), (1, [[80, 82], [96, 90]])]
    return out


def no_smoking(k: int = 0) -> list:
    """The no-smoking sign: 0 a cigarette and its smoke in a ring, struck through; 1 the smoke curling up into a
    little heart instead."""
    k %= 2
    ring = _r(_arc(0, 0, 92, 92, 0, 360, 12))
    cig = [[-58, -22], [44, -22], [44, -6], [-58, -6], [-58, -22]]
    tip = [[22, -22], [22, -6]]
    smoke = [[54, -2], [46, 16], [60, 30], [50, 46]] if k == 0 else \
        [[52, -2], [48, 14], [54, 26], [44, 40], [40, 52], [48, 58], [54, 50], [60, 58], [68, 52], [64, 40], [54, 26]]
    out = [(0, ring), (0, cig), (0, tip), (1, smoke)]
    return out + [(0, [[-65, 65], [65, -65]])] if k == 0 else out + [(1, [[-65, 65], [-40, 40]]), (1, [[40, -40], [65, -65]])]


PICTURES = {
    "cloud_house": icons.Icon(cloud_house, 3, {9: 140, 11: 60},
                              "a little house on a cloud: alone; a heart in the window, warmth rising; at night with the moon and a star"),
    "shield": icons.Icon(shield, 2, {8: 160},
                         "a shield with a chevron, then a bullet glancing off it with a spark; turns like a coin"),
    "stairway": icons.Icon(stairway, 3, {11: 90},
                           "steps up into a cloud under a halo; a figure halfway up; the figure at the top reaching for it"),
    "no_smoking": icons.Icon(no_smoking, 2, {11: 70},
                             "the no-smoking sign, then its smoke curling up into a little heart"),
}
icons.add(PICTURES, {"cloud_house": (2, {"sky", "home", "love", "dream"}), "shield": (2, {"strong", "safe", "hero"}),
                     "stairway": (2, {"heaven", "climb", "hope"}), "no_smoking": (1, {"sign", "rule", "party"})})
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


# --- the lettering and what goes round it ----------------------------------------------------------------------

SCHEME = {"purple": "violet", "yellow": "gold"}     # a frame colour's name as a lettering scheme (motion.SCHEMES)


def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


def italic(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 290) -> list[list[int]]:
    """The line's word in Times Italic capitals, one colour (the plain face if the frame is too small for it)."""
    return motion.lettering(text, WORD_FONT, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def word_font(text: str, budget: int) -> str:
    """The face a word is actually drawn in at `budget` points: Times Italic if it reads in that many, else plain."""
    return WORD_FONT if motion.readable(text, WORD_FONT, budget) else "Futural"


def fit(text: str, room: int, extra: list, font: str = WORD_FONT, most: int = 130) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under the reading floor of
    the plain face, which `motion.lettering` falls back to when the italic would not read)."""
    return max(motion.floor_cost(text, "Futural") + 6, min(motion.cost(text, font) + 4, most, room - len(extra)))


def worded(text: str, color: str, room: int, extra: list, height: float = 150, y: float = 0, width: float = 290) -> tuple[list, str]:
    """A word with `extra` round it, in as many points as there is room for, and the face it came out in."""
    budget = fit(text, room, extra)
    return italic(text, color, budget, height, y=y, width=width) + extra, word_font(text, budget)


def duplex(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 310) -> list[list[int]]:
    """Roman Duplex capitals, one colour (the credits and the title)."""
    return motion.lettering(text, CREDIT_FONT, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def shimmer(color: str, y: float = -150, half: float = 230, waves: float = 2.5, amp: float = 18, n: int = 14) -> list[list[int]]:
    """A wavy line of light under a word, like heat shimmer: this song's underline."""
    pts = [[-half + 2 * half * i / n, y + amp * math.sin(2 * math.pi * waves * i / n)] for i in range(n + 1)]
    return art.to_points([_r(pts)], C(color), steps=2)


def sparkles_round(count: int, color: str, rx: float = 300, ry: float = 230, turn: float = 20, r: float = 14) -> list[list[int]]:
    """Little four-pointed sparkles on an ellipse round the middle, far enough out that a word inside is never crossed."""
    out = []
    for i in range(count):
        a = math.radians(turn + 360 * i / count)
        x, y = rx * math.cos(a), ry * math.sin(a)
        out += art.to_points([_r([[x - r, y], [x, y + r], [x + r, y], [x, y - r], [x - r, y]])], C(color), steps=2)
    return out


def on_sum(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The hook's title, ON SUM, a different way each of its four times: (points, motion, how). One colour for the
    word, things round it and under it, never across it."""
    m = motion
    room = min(room, 158)
    word = CREDIT_TITLE
    if k == 0:                                            # drop 1: gold on a violet shimmer, violet sparkles round
        extra = shimmer("purple", -120) + sparkles_round(4, "purple", 300, 220, 45)
        points, face = worded(word, "gold", room, extra, 170, y=20)
        return points, {11: 200}, f"in gold on a violet shimmer, sparkles round ({face})"
    if k == 1:                                            # drop 2: red inside a ring of gold rays
        extra = m.rays_round(10, "yellow", 290, 335)
        points, face = worded(word, "red", room, extra, 170)
        return points, {11: 215}, f"in red inside a ring of gold rays ({face})"
    if k == 2:                                            # the break: white between two violet sheets, rolling up the wall
        extra = m.sheets((-230, 230), "purple")
        points, face = worded(word, "white", room, extra, 160)
        return points, {10: ROLL, 11: 190}, f"in white between a floor and a ceiling of violet light, rolling up the wall ({face})"
    extra = m.radial(10, SIX, 335, 290, 18)              # the peak: white in ten rays of every colour
    points, face = worded(word, "white", room, extra, 170)
    return points, {11: 225}, f"in white in ten rays of every colour ({face})"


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

    def key(self, role: str, n: int = 0) -> str | None:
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

    def line(self, role: str, what: str, points, motion_, names: tuple = (), text: str | None = None, beats: float = 0.0,
             least: float = 0.7) -> show.Cue | None:
        """A picture on the line sung at `role`, whole on its onset (plus `beats`)."""
        return self.pic(*self.on(role, beats), f"{line_name(role)}: {what}", points, motion_, role=role, names=names, text=text, least=least)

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
            if len(specs) <= 2:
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
            if last is None or at - show.cue_seconds(made.commands[:1] if chained else made.commands) - last.at >= SEND_GAP + SPARE:
                return self._add(made, scenes=scenes, **tags)
            if len(scenes) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            scenes = [dataclasses.replace(x, seconds=min(25.5, round(x.seconds + y.seconds, 1))) for x, y in zip(scenes[::2], scenes[1::2])] + \
                     (scenes[-1:] if len(scenes) % 2 else [])

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0,
             **tags) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP + SPARE:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes, **tags)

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
            points = motion.hard_fit(points, min(len(points), room - round(SHORT_BLACKOUT * WIRE)))
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (room - len(points)) / WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def hook(self, role: str) -> show.Cue | None:
        """The hook's title, its k-th way (`on_sum`), whole on the line's onset."""
        k = HOOK_SPOTS.index(role)
        n, b = self.on(role)
        points, motion_, how = on_sum(k, self.room(bar(n, b)) - SLACK)
        return self.line(role, f"the hook's title {how}", points, motion_, text=CREDIT_TITLE)

    def word_line(self, role: str, n: int, what: str, color: str, extra: list, motion_: dict, fallback, beats: float = 0.0,
                  height: float = 150, y: float = 0, names: tuple = ()) -> show.Cue | None:
        """Word n of the line at `role` in Times Italic, one colour, with `extra` round it; or, with no word (no lyrics
        page, a blocked word, too little room for it to read), the `fallback` picture: (label, points, motion, names)."""
        said = self.key(role, n)
        at = bar(*self.on(role, beats))
        room = self.room(at) - SLACK
        if not said or room < motion.floor_cost(said, "Futural") + 12 + len(extra):
            label, points, motion_, names = fallback
            return self.line(role, label, points, motion_, names=names, beats=beats)
        points, face = worded(said, color, room, extra, height, y=y)
        return self.line(role, f"its word {what} ({face}, {color})", points, motion_, names=names, text=said, beats=beats)

    def credit(self, n: float, beat: float, text: str, color: str, under: str, role: str | None = None,
               budget: int = 120) -> show.Cue | None:
        """A name (or the title) in Roman Duplex, one colour, a wavy line of light under it."""
        face = CREDIT_FONT if motion.readable(text, CREDIT_FONT, budget) else "Futural"
        what = f"the credit: '{text}' in {face}, {color}, a {under} shimmer under it"
        points = duplex(text, color, budget, 140 if len(text) < 11 else 115) + shimmer(under, -150, 240)
        return self.pic(n, beat, what if role is None else f"{line_name(role)}: {what}", points, CREDIT_MOTION, role=role,
                        text=text, least=0.5)


def line_name(role: str) -> str:
    """'Drop 1, line 16' for a role: the part of the song and the line's number on the page."""
    part = {"a": "Intro", "b": "Build 1", "c": "Drop 1", "d": "Drop 1, verse 2", "h": "The haze build", "k": "Drop 2",
            "r": "The break", "q": "Build 3", "z": "The peak", "o": "Outro"}[role[0]]
    return f"{part}, line {PAGE[role] + 1}"


def rainbow_knot(budget: int = 70, size: int = 420, y: int = 30) -> list[list[int]]:
    """The A-Knot, upright, each of its strokes in the next colour of the rainbow (only from the PEAK)."""
    out, stroke = [], -1
    for x, y_, c, *rest in brand.knot("white", size=size, y=y, budget=budget):
        if c and (not out or not out[-1][2]):
            stroke += 1
        out.append([x, y_, C(SIX[stroke % 6]) if c else 0, *rest])
    return out


def drawn_knot(fraction: float, budget: int, scale: float = 1.0, dx: float = 0, dy: float = 0, color: str = "white"):
    """The A-Knot drawing itself in (the first `fraction` of its line)."""
    return art.shift(art.fit_point_budget(brand.knot_partial(fraction, color), budget), dx=dx, dy=dy, scale=scale)


# --- beams: the trip -------------------------------------------------------------------------------------------

def swirl(a: int, b: int, k: int = 0) -> list[tuple]:
    """A pinwheel turning while it pumps, the colours swapping on the beat: a head spinning."""
    return busy(motion.pinwheel(a, b, k), "twist")[:8]


def melt(a: int, k: int = 0) -> list[tuple]:
    """A liquid sheet and a spiral taking turns on the eighths: the room going soft."""
    return [x for pair in zip(motion.liquid(a, k), motion.spiral(a, k)) for x in pair][:8]


def weave_pump(a: int, b: int, k: int = 0) -> list[tuple]:
    """A weave of beams pumping on the eighths."""
    return busy(motion.weave(a, b, k), "pump")[:8]


def flashes(a: int, b: int):
    """The riser's look: twelve beams flashing, a notch round each time."""
    return lambda i: spec(motion.STAR12, color=(a, b)[i % 2], rotate=(64 - 7 * i) % 65, zoom=225)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-15, cyan and white, floating: a cloud; a heart; a jet; THE MOTIF small; a shield and its word;
    cupid's arrow; hands reaching; the ring; the mercury rising and its word."""
    m = motion
    cw, wc = ("cyan", "white"), ("white", "cyan")
    s.line("a0", "a cloud drifting across, nothing to do, two cyan sheets", P("cloud", 0, wc, 220) + m.sheets((-300, 300), "cyan"),
           {9: 120, 11: 60}, names=("cloud",))
    s.line("a1", "a heart beating, in cyan rays", P("heart", 0, wc, 180) + m.rays_round(8, "cyan", 270, 335), {11: 150}, names=("heart",))
    s.line("a2", "a jet climbing away across the sky", P("airliner", 1, wc, 200) + m.sheets((-290,), "cyan"), {9: 150, 11: 40},
           names=("airliner",))
    s.lit(2, "Intro: a weave of beams breathing, cyan and white", weave_pump(CYAN, WHITE, 0), 4, beat=2.0)
    s.line("a3", "THE MOTIF is first drawn: the house in the sky, small, in long cyan rays",
           P("cloud_house", 0, wc, 150) + m.rays_round(12, "cyan", 230, 335), {9: 120, 11: 60}, names=("cloud_house",))
    s.lit(4, "Intro: a pinwheel turning, cyan and white", swirl(CYAN, WHITE, 0), 4, beat=2.0)
    s.line("a4", "a shield, turning like a coin", P("shield", 0, wc, 200) + m.sheets((-300,), "cyan"), {8: 160}, names=("shield",))
    s.word_line("a4", 4, "on a cyan shimmer", "white", shimmer("cyan", -150), {11: 190},
                ("the shield, a bullet glancing off", P("shield", 1, wc, 200), {8: 160}, ("shield",)), beats=3.0)
    s.lib(6, 3.0, "geo:spirograph_5_2", "Intro: a spirograph of five and two turning, cyan and white", colors=cw)
    s.line("a5", "cupid's arrow flying at a heart", P("heart_arrow", 0, ("white", "cyan"), 200) + m.rays_round(8, "white", 280, 335),
           {11: 80}, names=("heart_arrow",))
    s.lit(8, "Intro: a liquid sheet and a spiral taking turns, cyan", melt(CYAN, 0), 4, beat=2.0)
    s.line("a6", "two hands reaching for each other", P("handshake", 0, wc, 220) + m.sheets((-290, 290), "cyan"), {11: 90},
           names=("handshake",))
    s.lit(10, "Intro: rails of light running, white and cyan", busy(m.rails(WHITE, CYAN, 0))[:8], 3, beat=1.0)
    s.line("a7", "the boxing ring, the ropes bowed (a fight picked)", P("boxing_ring", 1, wc, 220) + m.rays_round(8, "cyan", 280, 335),
           {11: 90}, names=("boxing_ring",))
    s.lit(12, "Intro: a lattice of light scanning, cyan and white", busy(m.lattice(CYAN, WHITE, 1), "scan")[:8], 4, beat=1.0)
    s.line("a8", "the mercury climbing", P("thermometer", 2, ("white", "red"), 210) + m.sheets((-300,), "cyan"), {11: 60, 5: 110},
           names=("thermometer",))
    s.word_line("a8", 4, "over a cyan shimmer, rays above", "cyan", shimmer("white", -150) + m.rays_round(5, "white", 290, 335, 0.8),
                {11: 190}, ("the mercury boiling over", P("thermometer", 3, ("white", "red"), 210), {11: 60}, ("thermometer",)),
                beats=2.5, y=10)
    s.lit(14, "Intro: a pinwheel turning faster, white and cyan", swirl(WHITE, CYAN, 1), 4, beat=2.0)
    s.lib(15, 2.0, "logo:knot_roundel", "Intro: the A-Knot in a roundel of light, cyan and gold (heaven coming)", colors=("cyan", "yellow"),
          names=("knot",), least=0.5)


def _build(s: Score, base: int, tag: str, cols: tuple[str, str], pcols: tuple[int, int], third: bool) -> None:
    """A build (bars base..base+7): the jackpot; a gem; THE STAIRWAY and its word; the climb to catch it and its
    word; the riser (the fifth line is sung in the dark before the drop)."""
    m = motion
    a, b = cols
    pa, pb = pcols
    r = tag
    s.line(f"{r}0", "a coin spinning (the jackpot)" if not third else "banknotes fanned out (the jackpot)",
           P("coin" if not third else "cash", 0 if not third else 1, (a, b), 200) + m.sheets((-300,), a),
           {8: 200} if not third else {11: 110}, names=("coin" if not third else "cash",))
    s.lit(base + 1, f"{line_name(r + '0').split(',')[0]}: " + ("a weave of beams, " if not third else "a ladder of light climbing, ") + f"{a} and {b}",
          weave_pump(pa, pb, 1) if not third else busy(m.ladder(pa, pb, 1))[:8], 4, beat=2.0)
    s.line(f"{r}1", "a gem glinting, in long rays", P("gem", 1, (b, a), 180) + m.rays_round(10, a, 260, 335), {6: 160}, names=("gem",))
    s.line(f"{r}2", "THE STAIRWAY up to a halo" if not third else "THE STAIRWAY with the figure climbing it",
           P("stairway", 0 if not third else 1, (b, a), 220) + m.sheets((-300,), a), {11: 90}, names=("stairway",))
    s.word_line(f"{r}2", -1, f"on a {a} shimmer" if not third else f"in {a} rays", b if not third else a,
                shimmer(a, -150) if not third else m.rays_round(8, b, 290, 335), {11: 200},
                ("light coming off the halo", P("stairway", 2, (b, a), 220), {11: 90}, ("stairway",)),
                beats=2.5)
    s.word_line(f"{r}3", 8, "under " + ("a white shimmer" if not third else "a red shimmer") + ", rays round it", a if not third else "white",
                shimmer("white" if not third else "red", -150) + m.rays_round(6, b, 290, 335, 0.8), {11: 200},
                ("the figure at the top reaching for the halo, catching it",
                 P("stairway", 2, (b, a), 220) + m.rays_round(8, a, 280, 335), {11: 90}, ("stairway",)))
    s.rise(base + 6, f"Riser: twelve beams flashing faster and faster, {a} and {b}", flashes(pa, pb), 3.5, 0.3, 0.1, beat=2.25)


def _haze(s: Score) -> None:
    """Bars 56-63, THE HAZE SECTION, green and white: beams in the air and no picture; a haze look on every line,
    fans and sweeps between; the riser."""
    m = motion
    gw, wg = ("green", "white"), ("white", "green")
    s.lib(*s.on("h0"), "haze:rolling_swell", "The haze build, line 28: a swell of light rolling across the room, green and white",
          colors=gw, role="h0", beats=6)
    s.lit(57, "The haze build: a sheet sweeping, white and green", m.sweep(WHITE, GREEN, 1)[:8], 3, beat=2.0)
    s.lib(*s.on("h1"), "haze:double_helix", "The haze build, line 29: a double helix of beams sweeping, green and white",
          colors=gw, role="h1", beats=5)
    s.lib(*s.on("h2"), "haze:portal", "The haze build, line 30: a portal of light breathing (heaven), white and green",
          colors=wg, role="h2", beats=6)
    s.lit(60, "The haze build: two blades of light turning, green and white", m.scissor(GREEN, WHITE, 1), 4, beat=3.0)
    s.lib(*s.on("h3"), "haze:gateway", "The haze build, line 31: a gateway breathing slowly (closer than ever), green",
          colors=gw, role="h3", beats=6)
    s.rise(62, "Riser: twelve beams flashing faster and faster, green and white", flashes(GREEN, WHITE), 3.5, 0.3, 0.1, beat=2.25)


def _hook_drop(s: Score, base: int, tag: str, which: int) -> None:
    """A drop on the hook (bars base..base+15): THE MOTIF out of the dark (the hook's first line); the title; beams;
    the no-smoking sign; the car rolling through. which: 0 drop 1 (violet and gold), 1 drop 2 (red and gold)."""
    m = motion
    r = tag
    if which == 0:
        a, b, pa, pb = "purple", "yellow", VIOLET, GOLD
        s.hit(base, "DROP 1: THE MOTIF: the house in the sky round the A-Knot drawing itself in, twenty beams, violet and gold",
              drawn_knot(0.6, 30, 0.42, dy=-10) + P("cloud_house", 0, ("yellow", "white"), 230) + m.radial(20, ("purple", "yellow")),
              {6: 200}, names=("cloud_house", "knot"), role=f"{r}0")
    else:
        a, b, pa, pb = "red", "yellow", RED, GOLD
        s.hit(base, "DROP 2: THE MOTIF doubled: the house in the sky inside a bigger one, twenty-four beams, red, gold and white",
              P("cloud_house", 1, ("white", "red"), 240) + P("cloud_house", 0, ("yellow",), 100, y=-10) + m.radial(24, ("red", "yellow")),
              {6: 215}, names=("cloud_house",), role=f"{r}0")
    s.lit(base, f"Drop: a pinwheel turning, {a} and {b}", swirl(pa, pb, which), 4, beat=3.0)
    s.lit(base + 1, f"Drop: blades crossing, strobing, {b} and {a}", m.strobe(m.scissor(pb, pa, which)[:8], 2), 5, beat=3.0)
    s.hook(f"{r}1")
    s.lit(base + 3, f"Drop: a weave of beams pumping, {b} and {a}", weave_pump(pb, pa, which), 4, beat=3.0)
    if which == 0:
        s.lib(base + 4, 3.0, "geo:spiral_melt", "Drop 1: a spiral melting, violet and gold", colors=(a, b))
        s.lib(base + 5, 3.0, "seq:dust_devil", "Drop 1: a dust devil whirling across, violet and gold", beats=4, recolor=(VIOLET, GOLD))
    else:
        s.lib(base + 4, 3.0, "geo:infinity", "Drop 2: infinity warping, red and gold", colors=(a, b))
        s.lit(base + 5, "Drop 2: clicks crossing, red and white", busy(m.cross_click(RED, WHITE, 1))[:8], 4, beat=3.0)
    s.lit(base + 6, f"Drop: gates of light rushing, {a} and {b}", busy(m.gate_rush(pa, pb, which))[:8], 3.25, beat=3.0)
    s.line(f"{r}2", "the no-smoking sign" if which == 0 else "the no-smoking sign, its smoke curling into a heart",
           P("no_smoking", which, ("white", b), 200) + m.rays_round(8, a, 280, 335), {11: 70}, names=("no_smoking",))
    if which == 0:
        s.lib(base + 8, 2.0, "logo:knot_echo", "Drop 1: the A-Knot and its echo, violet and gold", colors=(a, b), names=("knot",), least=0.5)
        s.lit(base + 9, f"Drop: rails of light running, {b} and {a}", busy(m.rails(pb, pa, which))[:8], 3, beat=1.0)
        s.lit(base + 10, f"Drop: stars taking turns, {a} and {b}", m.star_chase(pa, pb, which)[:12], 3, beat=0.0)
        s.lib(base + 10, 3.0, "seq:star_morph", "Drop 1: stars morphing into stars, violet and gold", beats=4, recolor=(VIOLET, GOLD, WHITE))
    else:                                           # bars 72.5-74.5 are the projector's own swirl (`_drop2_extra`)
        s.lib(base + 10, 2.0, "logo:wall_beam", "Drop 2: the A-Knot in a beam of light, red and gold", colors=(a, b), names=("knot",), least=0.5)
    s.line(f"{r}3", "a racing car rolling through, flat out" if which == 0 else "the racing car flat out, speed lines, in red rays",
           P("race_car", which, ("white", b), 210) + (m.sheets((-300,), a) if which == 0 else m.rays_round(8, a, 280, 335)),
           {9: 160, 11: 40}, names=("race_car",))
    s.lit(base + 12, f"Drop: a pinwheel turning, strobing, {b} and {a}", m.strobe(swirl(pb, pa, 1), 2), 4, beat=2.0)
    s.lit(base + 13, f"Drop: a weave of beams pumping, {a} and white", weave_pump(pa, WHITE, 2), 4, beat=2.0)
    s.lib(base + 14, 1.5, "seq:tunnel_fall" if which == 0 else "seq:blade_duel",
          "Drop 1: rings falling away into the distance, violet" if which == 0 else "Drop 2: a cross of blades turning, red and gold",
          beats=4, recolor=(pa, pb))
    s.lit(base + 15, f"Drop: a liquid sheet and a spiral taking turns, {a}", melt(pa, which), 2.5, beat=1.5)


def _verse2(s: Score) -> None:
    """Bars 40-55, cyan, violet and white, drop 1 going on with verse 2 over it: every picture of the intro one step
    on; the projector's own bird for flying; THE MOTIF with its word."""
    m = motion
    cv, vc, wv = ("cyan", "purple"), ("purple", "cyan"), ("white", "purple")
    s.line("d0", "the cloud with light falling from it, in violet rays", P("cloud", 1, ("white", "cyan"), 220) + m.rays_round(10, "purple", 270, 335),
           {9: 140, 11: 40}, names=("cloud",))
    s.line("d1", "the heart pumping, big", P("heart", 2, ("white", "purple"), 200) + m.radial(8, ("cyan",), 335, 270), {11: 150},
           names=("heart",))
    s.lib(*s.on("d2"), "prog:animation_a:20", "Drop 1, line 21: a bird of prey swooping (the projector's own animation)", beats=8,
          recolor=(CYAN,), names=("bird",), role="d2")
    s.line("d3", "THE MOTIF: the house in the sky, a heart in its window, in cyan rays",
           P("cloud_house", 1, ("white", "purple"), 230) + m.rays_round(12, "cyan", 270, 335), {9: 150, 11: 60}, names=("cloud_house",))
    s.word_line("d3", 5, "on a violet shimmer, cyan rays", "white", shimmer("purple", -150) + m.rays_round(6, "cyan", 290, 335, 0.8),
                {11: 200}, ("the cloud drifting", P("cloud", 0, ("white", "cyan"), 200), {9: 140}, ("cloud",)), beats=2.5)
    s.lit(44, "Drop 1: a pinwheel turning, cyan and violet", swirl(CYAN, VIOLET, 2), 2, beat=3.0)
    s.line("d4", "the shield with a bullet glancing off, turning", P("shield", 1, ("white", "cyan"), 200) + m.rays_round(8, "purple", 280, 335),
           {8: 180}, names=("shield",))
    s.lit(46, "Drop 1: blades crossing, violet and white", busy(m.scissor(VIOLET, WHITE, 0), "twist")[:8], 4, beat=0.5)
    s.line("d5", "two figures twirling", P("couple", 1, ("white", "purple"), 220) + m.sheets((-300,), "cyan"), {8: 170}, names=("couple",))
    s.lit(48, "Drop 1: a liquid sheet and a spiral taking turns, violet", melt(VIOLET, 1), 4, beat=1.0)
    s.line("d6", "two hands clasped", P("handshake", 1, ("white", "cyan"), 220) + m.rays_round(8, "purple", 280, 335), {11: 90},
           names=("handshake",))
    s.word_line("d6", -1, "in a ring of cyan sparkles", "purple", sparkles_round(5, "cyan", 300, 225, 30), {11: 200},
                ("hands tipping in", P("hands", 0, ("white", "purple"), 220), {11: 200}, ("hands",)), beats=2.5)
    s.lit(50, "Drop 1: rails of light running, white and violet", busy(m.rails(WHITE, VIOLET, 2))[:8], 3, beat=2.5)
    s.line("d7", "the boxing ring, the ropes taut, in violet rays", P("boxing_ring", 0, ("white", "purple"), 220) + m.rays_round(8, "purple", 280, 335),
           {11: 120}, names=("boxing_ring",))
    s.lit(52, "Drop 1: gates of light rushing, cyan and white", busy(m.gate_rush(CYAN, WHITE, 1))[:8], 3, beat=0.0)
    s.line("d8", "a rocket rising, its flame flaring", P("rocket", 0, ("white", "purple"), 210) + m.sheets((-300,), "cyan"),
           {7: 160, 11: 60}, names=("rocket",))
    s.lit(54, "Drop 1: rings falling away, cyan and violet", busy(m.tunnel(CYAN, VIOLET, 2))[:8], 3, beat=1.0)
    s.lit(55, "Drop 1: the beams thinning out, cyan and white", m.take_away(CYAN, WHITE), 4, beat=1.0)


def _drop2_extra(s: Score) -> None:
    """Drop 2's own big moment: the projector's own swirl for two bars (on something)."""
    s.lib(72, 2.0, "prog:animation_b:13", "Drop 2: a swirl turning (the projector's own animation)", beats=8, recolor=(RED,), names=("swirl",))


def _break(s: Score) -> None:
    """Bars 80-95, blue and violet, the slow hook: the couple; the sign; lips; the cyclist; the title rolling up the
    wall; the projector's own lotus; the A-Knot on a badge; THE MOTIF at night; a horizon grid, waves."""
    m = motion
    bv, vb, wb = ("blue", "purple"), ("purple", "blue"), ("white", "blue")
    s.line("r0", "two figures hand in hand, turning like a coin", P("couple", 0, ("white", "purple"), 220) + m.sheets((-300, 300), "blue"),
           {8: 150, 11: 60}, names=("couple",))
    s.word_line("r0", -1, "on a blue shimmer", "purple", shimmer("blue", -150), {11: 190},
                ("a heart", P("heart", 0, ("purple", "white"), 190), {11: 150}, ("heart",)), beats=2.5)
    s.line("r1", "the no-smoking sign, its smoke a heart, in blue rays", P("no_smoking", 1, ("white", "purple"), 200) + m.rays_round(8, "blue", 280, 335),
           {11: 70}, names=("no_smoking",))
    s.lib(82, 0, "prog:animation_a:26", "The break: a lotus opening (the projector's own animation)", beats=8, recolor=(VIOLET,), names=("lotus",))
    s.line("r2", "lips puckered, a little heart floating up", P("lips", 1, ("white", "purple"), 200) + m.rays_round(8, "blue", 280, 335),
           {11: 70}, names=("lips",))
    s.line("r3", "a cyclist rolling through, the front wheel up", P("bicycle", 1, ("white", "blue"), 210) + m.sheets((-300,), "purple"),
           {11: 140}, names=("bicycle",))
    s.lib(86, 2.0, "geo:horizon_grid", "The break: a horizon grid warping, blue and violet", colors=bv)
    s.lit(87, "The break: a liquid sheet and a spiral taking turns, blue", melt(BLUE, 2), 3, beat=1.0)
    s.hook("r4")
    s.line("r4", "THE MOTIF at night: the house in the sky under the moon and a star, in violet rays",
           P("cloud_house", 2, ("white", "blue"), 230) + m.rays_round(12, "purple", 270, 335), {9: 120, 11: 60}, names=("cloud_house",), beats=2.5)
    s.lit(90, "The break: a pinwheel turning slowly, blue and violet", swirl(BLUE, VIOLET, 3), 4, beat=0.0)
    s.line("r5", "the no-smoking sign, turning", P("no_smoking", 0, ("white", "blue"), 200) + m.sheets((-300, 300), "purple"),
           {11: 70}, names=("no_smoking",))
    s.lib(92, 1.0, "logo:knot_badge", "The break: the A-Knot on a badge, blue and violet", colors=bv, names=("knot",), least=0.5)
    s.line("r6", "the cyclist airborne", P("bicycle", 2, ("white", "purple"), 210) + m.rays_round(8, "blue", 280, 335), {11: 140},
           names=("bicycle",))
    s.lib(94, 1.0, "geo:waves_flow", "The break: waves flowing, violet and blue", colors=vb)
    s.lit(95, "The break: a weave of beams breathing, blue and white", weave_pump(BLUE, WHITE, 3), 2, beat=0.0)


def _peak(s: Score) -> None:
    """Bars 104-119: THE RAINBOW. THE MOTIF in every colour; the title; a haze sweep; the knot in every colour; the
    sign and the car in every colour; then the end of the story in gold."""
    m, rb = motion, motion.rainbow
    s.hit(104, "THE PEAK: THE MOTIF: the house in the sky in every colour in a burst of thirty beams: THE RAINBOW AT LAST",
          R("cloud_house", 1, 230) + m.radial(30, SIX), {6: 230}, names=("cloud_house",), role="z0")
    s.lit(104, "Rainbow: starbursts and rings, a colour an eighth", m.burst(m.RAINBOW, 0)[:12], 4, beat=3.0)
    s.lit(105, "Rainbow: a pinwheel in every colour", busy(rb(m.pinwheel, 1), "twist")[:8], 5, beat=3.0)
    s.hook("z1")
    s.lit(107, "Rainbow: a weave in every colour, strobing", m.strobe(busy(rb(m.weave, 2))[:8], 2), 3, beat=3.0)
    s.lib(108, 2.0, "haze:beam_sweep" if HAZE_SWEEPS[104] else "haze:fan_swing",
          "Rainbow, haze sweep: one beam swept across the room, white and cyan" if HAZE_SWEEPS[104] else "Rainbow: fans swinging",
          colors=("white", "cyan"), beats=6)
    s.lib(109, 3.0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour", names=("knot",), least=0.5)
    s.lit(110, "Rainbow: gates of light rushing, every colour", busy(rb(m.gate_rush, 0))[:8], 2.25, beat=3.0)
    s.line("z2", "the no-smoking sign in every colour, its smoke a heart", R("no_smoking", 1, 200) + m.radial(8, SIX, 335, 280), {11: 80},
           names=("no_smoking",))
    s.lit(112, "Rainbow: rails in every colour", busy(rb(m.rails, 1))[:8], 4, beat=1.0)
    s.lib(113, 1.0, "geo:spiral_melt", "Rainbow: a spiral melting, red, gold and green", colors=SIX[:3], least=0.5)
    s.lit(114, "Rainbow: rings falling away in every colour", busy(rb(m.tunnel, 1))[:8], 3, beat=1.0)
    s.lit(115, "Rainbow: blades crossing in every colour, strobing", m.strobe(busy(rb(m.scissor, 1), "twist")[:8], 2), 3, beat=0.0)
    s.line("z3", "the racing car in every colour, flat out", R("race_car", 1, 210) + m.corner_fans(2, SIX, 0.35), {9: 170, 11: 40},
           names=("race_car",))
    s.lit(116, "Rainbow: a pinwheel in every colour, strobing", m.strobe(busy(rb(m.pinwheel, 0), "twist")[:8], 2), 4, beat=2.0)
    s.lit(117, "Rainbow: stars taking turns in every colour", rb(m.star_chase, 1)[:12], 3, beat=2.0)
    s.pic(118, 1.0, "The end of the story: THE MOTIF and the A-Knot both drawing themselves in, gold and white",
          P("cloud_house", 0, ("yellow", "white"), 160, x=-150) + drawn_knot(0.9, 60, 0.8, dx=150, color="yellow"), {12: 140, 11: 120},
          names=("cloud_house", "knot"))
    s.lit(119, "The end: a weave breathing, gold and white", weave_pump(GOLD, WHITE, 0), 3, beat=1.0)


def _outro(s: Score) -> None:
    """Bars 120-127, cyan and gold: the credits, a name a line, then the title; dark as the song stops."""
    s.credit(120, 0, CREDITS[0], "cyan", "yellow", role="o0")
    s.credit(122, 0, CREDITS[1], "yellow", "cyan", budget=130)
    s.credit(*ONSETS["o"][1][:2], CREDITS[2], "cyan", "yellow", role="o1")
    s.credit(124, 1.25, CREDITS[3], "yellow", "cyan")
    s.credit(*ONSETS["o"][2][:2], CREDIT_TITLE, "white", "yellow", role="o2")
    s.dark(bar(128, 0), "end")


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
            if coin and not getattr(cue, "text", None) and not getattr(cue, "look", "").startswith("haze:"):
                c[(8, 7)[turn % 2]] = coin
                turn += 1
            c[11] = max(c[11], WORD_SWAY if coin or getattr(cue, "text", None) else WARP_FLOOR)
        cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _build(s, 16, "b", ("yellow", "white"), (GOLD, WHITE), False)
    _hook_drop(s, 24, "c", 0)
    _verse2(s)
    _haze(s)
    _drop2_extra(s)
    _hook_drop(s, 64, "k", 1)
    _break(s)
    _build(s, 96, "q", ("yellow", "red"), (GOLD, RED), True)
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
            rows_.append(f"  {cue.role:6} {math.floor(b):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.on_sum_mph_remix [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/on-sum-mph-remix-icons.png"))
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
