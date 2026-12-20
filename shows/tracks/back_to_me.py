"""BACK TO ME by ¥$ (Kanye West and Ty Dolla $ign, with Freddie Gibbs): a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/back-to-me.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/back-to-me-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 95.651 BPM, bar 0 at 1.2896 s, so bar n starts at 1.2896 + 2.50912 n seconds. A kick fit of the local
audio returned 95.650 BPM and beat phase 0.033 s, within 3 ms of the score's grid. The
evidence, folded over the bar on the kick-fitted grid: the kick lands on beat 1, on the "a" of 1 and on beat 3, the
snare on 2 and 4, a hat on the "and" of 4: a boom-bap pattern that only fits with the bar starting at 1.29 s, not at
0.035 s (the snare would then sit on 1 and 3). The bass comes in exactly on bar 2 (6.31 s), and it drops out for
whole bars, always on the bar line: bars 25, 33, 41 and 49 (one bar each), 80-81 (two). A hip-hop track at a slow
tempo: there is no build-and-drop; its big moments are the beat coming back after those holes.

THE SONG, as whole bars (the page has no section headers; its 90 lines are dealt to these slots in order):

    bars  -1-1   INTRO: the sampled voice over the keys, no drums (page lines 1-2)
    bars   2-9   HOOK 1: the beat comes in; the sung hook, a line a bar (lines 3-10)
    bars  10-21  VERSE 1, the first rapper, a line every two bars, then four short lines with their echoes
    bars  22-25  the sung line about the sky over half-time drums; the beat drops out for bar 25
    bars  26-57  THE SKY CHANT, four eight-bar turns, each ending in a bar with no beat (33, 41, 49) and back in
                 on the next downbeat: the line about the sky, a question and its answer, three greetings
    bars  58-65  BREAKDOWN: the drums stop; keys and a held breath (no words from bar 60 to 63)
    bars  66-73  HOOK 2 (the same eight lines)
    bars  74-89  VERSE 2, the first rapper again over a breakdown (74-79), two bars with no beat (80-81), the beat
                 back on 82, half-time 86-89
    bars  90-101 VERSE 3, the guest: denser, harder
    bars 102-111 THE PEAK: the beat at full weight to the end of the verse
    bars 112-116 the outro: the beat stops; credits

How the voice was placed: the harmonic part (librosa HPSS) in the voice's band (500-2500 Hz), per sixteenth, against
the same position of the four-bar loop elsewhere in the song. The hook is clear: bars 2-5 and 6-9 are the same
melody, and bars 66-73 match them; verse 2 opens on the same rapped line as verse 1 (bars 74-81 match bars 10-17).
In the chant the short lines are a beat of voice and three of silence (34-36, 38-39, 46-47, 50-51, 54-55), the long
ones fill the bar (37, 40, 45, 53, 56). Sung lines are good to about half a beat; rapped lines in verses 2 and 3
are dealt about one a bar (good to about half a bar); say so, and let the review notes settle them.
`.venv/bin/python -m shows.tracks.back_to_me --slots --no-words` prints where each line lands without its words.

THE STORY. Night turns to morning as the song moves between longing and wonder. The lead is THE FALLING STAR
(`shooting_star`, a new picture): it descends from the top of the wall in the
intro, and every turn of the chant it comes back bigger (one star; the projector's own comet; a star in rays; a
shower of three; the A-Knot in a ring of falling stars; a meteor shower; in every colour at the peak). At the end
it rises back up into the sky: back to me. The hook's title line gets the BOOMERANG (new: thrown, turning, back).
Every sung or rapped line gets the thing it names, drawn literally: a moon, a balloon floating, an alarm clock and
the sunrise, a heart that cracks, an ice cube, a light bulb glowing, a stopwatch; a microphone, sunglasses, cash, a
map pin, a question mark; angel wings, a paper plane gliding down, a cloud, the moon, a constellation, one finger,
a magnifying glass (new), a gem; a rocket, a car, a cruise liner (new), a cage, a tear, a candle, a record; a
graduation cap (new), champagne, chili, a crown, a bat and a ball and a catcher's mitt (new), a shield, a helmet.
The only lyric text comes from vetted single-word accents read from the private local page at build time.
The rest of the vocal score uses pictures, including the personal and explicit lines.

  * Intro (-1-1), night blue and white: a heart, a couple; THE MOTIF falls for the first time, small; the A-Knot
    draws itself in after the gold burst and the moon in bar 2.
  * Hook 1 (2-9), violet and gold, dusk to dawn: a moon, a balloon, the word for not over under three stars, an
    alarm clock and the title with the boomerang, a heart cracking and an ice cube, a light bulb, the word for the
    moment, the sunrise and the title over it; horizon grids, a ticking star, the knot in a hexagon between.
  * Verse 1 (10-21), cyan and white: microphone, sunglasses, lips, cash, a map pin, the word for the map beside a
    pin, a laughing face, a question mark and a comic-book burst; a moire, rails of light, the knot in a gradient.
  * The sky (22-25): the projector's own COMET for two bars, the word for the sky under falling stars, then the
    beat falls out and so does a star, into the dark.
  * The drum returns open with whole stars and orbits loaded in darkness. The illustrated shooting stars
    follow the kick. In chant three the paired words arrive first, with the A-Knot answering at bar 44.
  * The chant (26-57), four turns, each hotter, each out of the dark: blue and gold, gold and white, cyan and
    violet, white, blue and gold. A star or orbit opens each return. Searchlights in the haze
    for the line about searching, the word for one beside one finger, angel wings, a waving hand, a paper plane
    gliding down, the knot in a diamond, the words for high and low with arrows, a gem and its word, eyes looking
    about, a star caught in two hands.
  * THE HAZE (58-65), blue and cyan, the night searched: no picture, only beams in the air (a fan swinging, one
    beam, a sheet of light sweeping, a corkscrew, a triangle corridor), then a riser.
  * Hook 2 (66-73), violet, red and gold, hotter: the moon in rays out of the dark, a cloud, the word for not over
    in red, a runner and the title between arrows that come back, the heart falling in two and a thermometer, a
    heart turning into the sun, the word for the moment in gold over rising rays, the boomerang back and the title
    under a star rising.
  * Verse 2 (74-89), green and white, then green and gold: a megaphone, a dancer, a leaf, a boxing ring, the
    projector's own WORLD MAP for two bars, a rocket launching through the two bars with no beat, cash, a riser;
    eyes in twenty beams as the beat comes back, scales, a car and a cruise liner, a cage, a tear, a candle, a
    microphone, a record, praying hands; the knot in a halo.
  * Verse 3 (90-101), red and gold: a map pin in sixteen beams, a graduation cap, champagne and a handbag, chili,
    the word for facts beside a magnifying glass, an hourglass, a crown, a bat and a ball, a shield, a helmet; a
    riser into
  * THE PEAK (102-111): THE RAINBOW. A Program burst sends the whole palette across the wall on the downbeat.
    The burst becomes the motif again, a meteor shower ringed by twelve beams; an open book follows,
    the falling star in every colour, notes, the word for facts on rainbow rays, a clock tower, a runner, the mitt,
    the knot in every colour; then THE MOTIF at the end, the star rising back up beside a heart, the knot drawing
    itself in (the intro's star fell; this one goes back).
  * Credits (112-116): ¥$, then KANYE WEST and TY DOLLA $IGN, then FT. FREDDIE GIBBS, then the title BACK TO ME under
    the rising star; dark as the song ends.

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is A NIGHT SKY TURNING TO MORNING
(midnight blue, violet and white, the gold of stars and sunrise; red and gold only for the guest verse); the sung
words are SKYWRITING, a joined hand (Cursive) for the short ones and plain capitals for the long ones, always
hanging under small stars, never crossed by a beam; the signature effect family is FALLING AND SEARCHING: star rain
(short beams falling from the ceiling), searchlights sweeping the sky, star geometry (a pentagram, stars of seven
and nine points, a galaxy) and the projector's own comet.

COLOUR, a plan per section: blue and white (intro); violet and gold (hook 1); cyan and white (verse 1); blue and
gold, gold and white, cyan and violet, white, blue and gold (the four turns of the chant); blue and cyan (the haze);
violet, red and gold (hook 2); green and white, then green and gold (verse 2); red and gold (verse 3); THE WHOLE
RAINBOW only from bar 102 (PEAK); gold, white and blue for the credits.

CREDITS: ¥$ (drawn: a Y with its two bars and a dollar sign, gold) at bar 112; KANYE WEST over TY DOLLA $IGN at
113.25; FT. FREDDIE GIBBS at 114.5; the title BACK TO ME under the rising star at 115.75; dark at bar 117.
"""

from __future__ import annotations

import copy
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
    from shows.tracks import back_to_me as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "BACK TO ME"
ARTIST = "Kanye West, Ty Dolla $ign, ¥$"
CREDITS = ("¥$", "KANYE WEST / TY DOLLA $IGN", "FT. FREDDIE GIBBS")
CREDIT_TITLE = "BACK TO ME"
AUDIO = "music/back-to-me.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "back-to-me-lyrics.txt"
DURATION = 295.47

BPM = 95.651
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.2896                    # bar 0: the bass comes in on bar 2 of this grid (6.31 s)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "INTRO: a star falls"), (2, "HOOK 1: dusk to dawn"), (10, "VERSE 1: on the map"), (22, "THE SKY: the comet"),
    (26, "CHANT 1: blue and gold"), (34, "CHANT 2: gold and white"), (42, "CHANT 3: searching"), (50, "CHANT 4: the shower"),
    (58, "THE HAZE: the night searched"), (66, "HOOK 2: hotter"), (74, "VERSE 2: the world"), (82, "VERSE 2: the beat back"),
    (90, "VERSE 3: red and gold"), (102, "THE PEAK: RAINBOW"), (112, "credits")]
DROPS = (2, 26, 34, 42, 50, 66, 82, 90, 102)    # the hits: the beat comes (back) in, each out of the dark
RISERS = (66, 82, 102)                          # the hits a riser climbs into
PEAK = 102                                      # the rainbow waits for this bar
PEAK_BLACKOUT = 1.15                            # room to enter Program mode before the downbeat
MOTIF = (0, 26, 34, 44, 50, 102, 111)           # where THE FALLING STAR is drawn, bigger each time
HAZE_BARS = (58, 66)                            # the haze section: beams in the air, no picture
BUILTINS = ((22, 24), (78, 80))                 # the projector's own animations (bars): not judged by video
CREDIT_BAR = 112
BLACKOUT = 1.08
SMALL_FONT = "Cursive"                          # short sung words: skywriting, a joined hand
WORD_FONT = "Futural"                           # longer words, the title and the credits: plain capitals
SIZE = 5                                        # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                         # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((-1, 2, 175), (2, 10, 196), (26, 58, 200),
          (66, 78, 204), (82, 112, 215))        # where still pictures turn like a coin, and how fast
HAZE_SWEEPS = {n: random.Random(f"back_to_me:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 150                                # the least sway a frame has anywhere else
WORD_SWAY = 190                                 # how hard a word sways
CREDIT_MOTION = {11: 205}

# Where the voice is: page line (0-based) -> (bar, beat, beats sung). Lines not here have no slot of their own:
# COVERED is sung inside the projector's own world map (it is that line's picture), UNDER_CREDITS under the credits.
ONSETS = {
    0: (0, 0.75, 2.5), 1: (0, 3.5, 4.0),
    2: (2, 1.5, 2.5), 3: (3, 0.0, 4.0), 4: (4, 0.0, 4.0), 5: (5, 0.0, 4.0),
    6: (6, 1.5, 2.5), 7: (7, 0.0, 4.0), 8: (8, 0.0, 4.0), 9: (9, 0.0, 4.0),
    10: (10, 1.5, 6.0), 11: (12, 0.0, 6.0), 12: (14, 0.0, 6.0), 13: (16, 0.0, 6.0),
    14: (18, 0.0, 2.0), 15: (19, 0.0, 2.0), 16: (20, 0.0, 2.5), 17: (21, 0.0, 3.0),
    18: (22, 0.0, 9.0), 19: (24, 0.0, 4.0),
    20: (26, 0.0, 7.0), 21: (28, 0.0, 2.0), 22: (29, 0.0, 2.0), 23: (29, 2.5, 1.5), 24: (30, 0.0, 10.0),
    25: (34, 0.0, 1.0), 26: (35, 0.0, 1.0), 27: (36, 0.0, 1.0), 28: (37, 0.0, 4.0), 29: (38, 0.0, 2.0), 30: (39, 0.0, 2.0),
    31: (40, 0.0, 4.0),
    32: (42, 0.0, 1.5), 33: (42, 2.0, 2.0), 34: (43, 2.0, 2.0), 35: (44, 2.0, 6.0), 36: (46, 0.0, 1.0), 37: (46, 2.5, 1.5),
    38: (47, 2.5, 1.5), 39: (48, 0.0, 4.0),
    40: (50, 0.0, 2.0), 41: (51, 0.0, 2.0), 42: (52, 0.0, 4.0), 43: (53, 0.0, 3.0), 44: (54, 0.0, 2.0), 45: (55, 0.0, 2.0),
    46: (56, 0.0, 8.0),
    47: (66, 0.0, 3.0), 48: (67, 0.0, 4.0), 49: (68, 0.0, 4.0), 50: (69, 0.0, 4.0),
    51: (70, 0.0, 3.0), 52: (71, 0.0, 4.0), 53: (72, 0.0, 4.0), 54: (73, 0.0, 4.0),
    55: (74, 2.0, 4.0), 56: (75, 0.0, 4.0), 57: (76, 0.0, 4.0), 58: (77, 0.0, 4.0), 59: (78, 0.0, 2.0),
    61: (80, 0.0, 4.0), 62: (81, 0.0, 3.0), 63: (82, 0.0, 4.0), 64: (83, 0.0, 3.0), 65: (84, 0.0, 4.0), 66: (85, 0.0, 4.0),
    67: (86, 0.0, 4.0), 68: (87, 0.0, 4.0), 69: (88, 0.0, 2.0), 70: (88, 2.0, 2.0), 71: (89, 0.0, 2.5),
    72: (90, 0.0, 4.0), 73: (91, 1.0, 4.0), 74: (92, 2.0, 4.0), 75: (93, 3.0, 4.0), 76: (95, 0.0, 3.0), 77: (96, 1.0, 2.0),
    78: (97, 2.0, 4.0), 79: (98, 3.0, 4.0), 80: (99, 3.0, 3.0), 81: (100, 2.0, 3.0),
    82: (102, 0.0, 4.0), 83: (103, 1.0, 4.0), 84: (104, 2.0, 2.0), 85: (105, 3.0, 3.0), 86: (107, 0.0, 2.0), 87: (108, 1.0, 4.0),
    88: (109, 2.0, 4.0),
}
PAGE_LINES = 90
COVERED = (60,)                                 # sung inside the projector's world map (bars 78-80)
UNDER_CREDITS = (89,)
UNSUNG = COVERED + UNDER_CREDITS
# The words taken from the page: role -> which word of its line (0-based). Everything else is a picture.
# Accents approved for a specific line and word position. Fingerprints keep the lyrics in the private page.
WORD_AT = {"L4": 6, "L8": 6, "L15": 5, "L19": 0, "L23": 5, "L33": 3, "L38": 5, "L41": 0, "L43": 2, "L49": 6,
           "L53": 6, "L76": 2, "L85": 4}
LOW_AT = ("L33", 5)                             # the second accent of the searching line
APPROVED_ACCENTS = {
    ("L4", 6): "5fb6a47e368e12e5",
    ("L8", 6): "72110207b6499adb",
    ("L15", 5): "60be9861750facbf",
    ("L19", 0): "05f514fae7ca5710",
    ("L23", 5): "7692c3ad3540bb80",
    ("L33", 3): "6ef7c9b15ecdd690",
    ("L33", 5): "6c1ff09db3a73dc4",
    ("L38", 5): "7692c3ad3540bb80",
    ("L41", 0): "05f514fae7ca5710",
    ("L43", 2): "8b6e13fa6c31087c",
    ("L49", 6): "5fb6a47e368e12e5",
    ("L53", 6): "72110207b6499adb",
    ("L76", 2): "0694aacb66d62e74",
    ("L85", 4): "0694aacb66d62e74",
}
TITLE_SPOTS = ("L5", "L9", "L50", "L54")        # the hook's last line: the title, a different way each time


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  CHANT 3: searching' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice: where words go ----------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line with a slot, in time order."""
    return sorted((Slot(n + beat / 4, beats, "line", ("song", 0), role=f"L{k}") for k, (n, beat, beats) in ONSETS.items()),
                  key=lambda s: s.bar)


LINES = tuple(s.role for s in _slots())


def lyrics_source() -> str:
    """The pasted lyrics page at music/back-to-me-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def page_lines(lyrics: str) -> list[str]:
    """The page's lines in order, a bracketed line (an ad-lib sung on its own) by its bracketed words."""
    sections, _ = parse_lyrics(lyrics, tags={})
    return [line.text or " ".join(line.asides) for _, part in sections for line in part if line.text or line.asides]


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The line slots with their words, and notes about the page's lines that have no slot (UNSUNG).
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    lines = page_lines(lyrics_source() if lyrics is None else lyrics)
    for s in out:
        k = int(s.role[1:])
        if k < len(lines):
            s.text, s.yours = lines[k], True
    notes = [f"line {k + 1} of the page: " + ("sung inside the world map" if k in COVERED else "sung under the credits")
             for k in UNSUNG if k < len(lines)]
    notes += [f"line {k + 1} of the page: no slot" for k in range(PAGE_LINES, len(lines))]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'line':5} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = math.floor(s.bar), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:5} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def words_of(text: str | None) -> list[str]:
    return [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]


def key_word(text: str | None, role: str, n: int) -> str | None:
    """Read a vetted accent from its own place in the private page, or use the picture fallback."""
    approved = APPROVED_ACCENTS.get((role, n))
    words = words_of(text)
    if approved is None or not 0 <= n < len(words):
        return None
    word = words[n].strip(',.!?:;()[]"“”')
    if not re.fullmatch("[A-Za-z]+", word):
        return None
    digest = hashlib.sha256(word.lower().encode("ascii")).hexdigest()[:16]
    return word.upper() if digest == approved else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons.arc


def _r(stroke) -> list:
    return [[round(x), round(y)] for x, y in stroke]


def _star5(cx: float, cy: float, r: float, turn: float = 0.0) -> list:
    """A five-pointed star outline, closed (11 points)."""
    return _r([[cx + (r if i % 2 == 0 else r * 0.42) * math.cos(math.radians(90 + turn + 36 * i)),
                cy + (r if i % 2 == 0 else r * 0.42) * math.sin(math.radians(90 + turn + 36 * i))] for i in range(11)])


def shooting_star(k: int = 0) -> list:
    """A star falling out of the sky: 0 high up, a short trail; 1 lower, falling fast, a long trail; 2 landed,
    sparks round it on the ground; 3 a shower of three; 4 rising back up into the sky, its trail below it."""
    k %= 5
    if k == 0:
        return [(0, _star5(30, 40, 30)), (1, [[52, 62], [96, 96]]), (1, [[58, 44], [92, 58]]), (1, [[40, 70], [56, 98]])]
    if k == 1:
        return [(0, _star5(-20, -10, 34, 12)), (1, [[6, 16], [98, 96]]), (1, [[14, -4], [98, 54]]), (1, [[-6, 22], [52, 98]])]
    if k == 2:
        sparks = [(1, _r([[-30 + 42 * math.cos(math.radians(a)), -40 + 42 * math.sin(math.radians(a))],
                          [-30 + 62 * math.cos(math.radians(a)), -40 + 62 * math.sin(math.radians(a))]])) for a in (20, 60, 100, 140, 175)]
        return [(0, _star5(-30, -40, 28, 18))] + sparks + [(1, [[-100, -96], [100, -96]])]
    if k == 3:
        out = []
        for cx, cy, r in ((-58, 52, 20), (8, -4, 24), (48, -70, 18)):
            out += [(0, _star5(cx, cy, r)), (1, _r([[cx + 0.8 * r, cy + 0.8 * r], [cx + 2.4 * r, cy + 2.4 * r]]))]
        return out
    return [(0, _star5(30, 50, 32, 36)), (1, [[8, 24], [-80, -96]]), (1, [[26, 18], [-38, -98]]), (1, [[4, 44], [-98, -50]])]


def boomerang(k: int = 0) -> list:
    """A boomerang that goes out and comes back: 0 thrown, its path curving away; 1 turning at the far end; 2 back
    again, its path a whole loop."""
    k %= 3
    blade = [[-44, -14], [0, 20], [44, -14], [34, -22], [0, 4], [-34, -22], [-44, -14]]

    def placed(dx: float, dy: float, turn: float) -> list:
        c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        return _r([[dx + x * c - y * s, dy + x * s + y * c] for x, y in blade])
    if k == 0:
        return [(0, placed(-56, -40, 20)), (1, _r(_arc(10, -10, 80, 50, 200, 300, 5)))]
    if k == 1:
        return [(0, placed(48, 30, 160)), (1, _r(_arc(0, 0, 86, 56, 200, 380, 7)))]
    return [(0, placed(-54, 6, 300)), (1, _r(_arc(8, 0, 84, 60, 180, 520, 10)))]


def magnifier(k: int = 0) -> list:
    """A magnifying glass, searching: 0 the glass, a glint in the lens; 1 a tick in the lens (checked)."""
    lens = (0, _r(_arc(-22, 22, 54, 54, 0, 360, 12)))
    handle = (0, [[18, -18], [26, -26], [86, -86], [72, -96], [12, -36], [18, -18]])
    if k % 2:
        return [lens, handle, (1, [[-48, 24], [-28, 2], [8, 50]])]
    return [lens, handle, (1, _r(_arc(-22, 22, 36, 36, 100, 160, 3)))]


def cruise_ship(k: int = 0) -> list:
    """A cruise liner side on: 0 sailing; 1 its funnel smoking, a swell under it."""
    out = [(0, [[-98, -24], [98, -24], [76, -62], [-82, -62], [-98, -24]]), (0, [[-62, -24], [-62, 4], [56, 4], [56, -24]]),
           (0, [[-34, 4], [-34, 28], [28, 28], [28, 4]]), (1, [[-4, 28], [-4, 56], [16, 56], [16, 28]]), (1, [[-46, -10], [40, -10]])]
    if k % 2:
        out += [(1, _r(_arc(14, 72, 12, 10, 200, 520, 5))), (1, _r(_arc(38, 90, 14, 8, 200, 520, 5))),
                (1, [[-100, -84], [-60, -74], [-20, -86], [20, -74], [60, -86], [100, -76]])]
    return out


def baseball(k: int = 0) -> list:
    """Baseball: 0 a bat swinging at the ball; 1 the ball caught in a catcher's mitt."""
    if k % 2 == 0:
        return [(0, [[-92, -70], [-82, -82], [40, 24], [56, 52], [44, 62], [22, 44], [-92, -70]]),
                (1, _r(_arc(60, -30, 24, 24, 0, 360, 10))), (1, _r(_arc(46, -30, 14, 16, -60, 60, 3)))]
    mitt = [[-70, -80], [-84, -10], [-70, 50], [-40, 76], [-10, 72], [10, 90], [40, 84], [56, 60], [80, 40], [84, 10], [60, -30],
            [40, -80], [-70, -80]]
    return [(0, mitt), (1, _r(_arc(6, 22, 26, 26, 0, 360, 10))), (1, [[-50, -56], [24, -56]])]


def mortarboard(k: int = 0) -> list:
    """A graduation cap: 0 on its own, its tassel hanging; 1 thrown up in the air, turning, with motion lines."""
    parts = [(0, [[-94, 30], [0, 66], [94, 30], [0, -4], [-94, 30]]),
             (0, _r([[-52, 14], [-52, -34]] + _arc(0, -34, 52, 18, 180, 360, 5) + [[52, 14]])), (1, [[0, 31], [66, 18], [66, -40]])]
    if k % 2 == 0:
        return parts
    return icons.arrange(parts, scale=0.82, turn=-22, dy=22) + [(1, [[-70, -66], [-56, -96]]), (1, [[-20, -70], [-14, -98]]),
                                                                (1, [[30, -72], [26, -98]])]


PICTURES = {
    "shooting_star": icons.Icon(shooting_star, 5, {11: 150},
                                "a star falling out of the sky: high, falling with a long trail, landed in sparks, a shower of three, "
                                "rising back up; a sway"),
    "boomerang": icons.Icon(boomerang, 3, {6: 170}, "a boomerang thrown, turning at the far end, back again; it spins"),
    "magnifier": icons.Icon(magnifier, 2, {11: 150}, "a magnifying glass searching, then a tick in its lens; a sway"),
    "cruise_ship": icons.Icon(cruise_ship, 2, {11: 160}, "a cruise liner sailing, then smoking on a swell; it rides a warp"),
    "baseball": icons.Icon(baseball, 2, {11: 150}, "a bat swinging at the ball, then the ball caught in a mitt; a sway"),
    "mortarboard": icons.Icon(mortarboard, 2, {8: 160}, "a graduation cap, then thrown up turning; turn it like a coin"),
}
icons.add(PICTURES, {"shooting_star": (3, {"sky", "star", "night", "wish", "fall"}),
                     "boomerang": (3, {"return", "back", "throw", "sport"}),
                     "magnifier": (2, {"search", "look", "check", "detective"}),
                     "cruise_ship": (2, {"sea", "travel", "holiday", "boat"}),
                     "baseball": (3, {"sport", "ball", "catch", "game"}),
                     "mortarboard": (2, {"school", "graduate", "celebrate", "study"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "blue"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


# --- drawn light: star rain, searchlights, twinkles -------------------------------------------------------------

def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


def segs(lines, colors) -> list[list[int]]:
    """Straight beams [((x0, y0), (x1, y1))], each in the next colour."""
    colors = colors if isinstance(colors, (tuple, list)) else (colors,)
    out = []
    for i, ((x0, y0), (x1, y1)) in enumerate(lines):
        clip = lambda v: max(-335, min(335, round(v)))
        out += [[clip(x0), clip(y0), 0, 0], [clip(x1), clip(y1), C(colors[i % len(colors)]), 0]]
    return out


def star_rain(colors, n: int = 7, low: float = 150, slant: float = -50, seed: int = 0) -> list[list[int]]:
    """THE SIGNATURE: short beams falling from the ceiling like shooting stars, slanting, none below `low`."""
    rnd = random.Random(seed)
    lines = []
    for i in range(n):
        x = -310 + 620 * (i + 0.5) / n + rnd.uniform(-20, 20)
        top = 335 - rnd.uniform(0, 30)
        length = rnd.uniform(70, 335 - low)
        lines.append(((x, top), (x + slant * length / 150, max(low, top - length))))
    return segs(lines, colors)


def searchlights(colors, n: int = 2, high: float = 335, spread: float = 260) -> list[list[int]]:
    """Beams rising from the floor and crossing in the sky, like searchlights."""
    lines = []
    for i in range(n):
        x = -300 + 600 * i / max(1, n - 1)
        lines.append(((x * 0.6, -335), (-x * spread / 300, high)))
    return segs(lines, colors)


def twinkles(color: str, xs=(-220, 0, 220), y: float = 200, r: float = 24) -> list[list[int]]:
    """Small four-pointed stars in a row (they twinkle as the frame sways)."""
    out = []
    for i, x in enumerate(xs):
        yy = y + (18 if i % 2 else 0)
        pts = icons._spark(r, x, yy)
        out += [[round(pts[0][0]), round(pts[0][1]), 0, 0]] + [[round(px), round(py), C(color), 0] for px, py in pts]
    return out


def rays_below(colors, n: int = 6, high: float = -150) -> list[list[int]]:
    """Beams rising from the floor towards the word, every one stopping under it."""
    lines = [((x * 0.4, -335), (x, high)) for x in (-300 + 600 * i / max(1, n - 1) for i in range(n))]
    return segs(lines, colors)


def horizon(color: str, y: float = -250, half: float = 300) -> list[list[int]]:
    return segs([((-half, y), (half, y))], color)


# --- the lettering: skywriting under the stars ----------------------------------------------------------------

SCHEME = {"yellow": "gold", "purple": "violet"}
WIDTH = 300


def font_for(text: str) -> str:
    """The joined hand for a short word, plain capitals for a long one (Cursive cannot carry a long word)."""
    return SMALL_FONT if len(text) <= 4 and motion.readable(text, SMALL_FONT, 104) else WORD_FONT


def lettered(text: str, color: str, budget: int, height: float = 140, y: float = 0, width: float = WIDTH,
             font: str | None = None) -> list[list[int]]:
    return motion.lettering(text, font or font_for(text), SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def fit(text: str, room: int, extra: list, font: str | None = None, most: int = 118) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under its reading floor)."""
    font = font or font_for(text)
    need = motion.cost(text, font) * (0.8 if font == SMALL_FONT else 1) + 4
    return int(max(motion.floor_cost(text, font) + 8, min(need, most, room - len(extra))))


def box_of(letters: list[list[int]]) -> tuple[int, int, int, int]:
    """(left, right, bottom, top) of the lit points of a word: what nothing else in its frame may cross."""
    lit = [p for p in letters if p[2]]
    return min(p[0] for p in lit), max(p[0] for p in lit), min(p[1] for p in lit), max(p[1] for p in lit)


def dressed(text: str, color: str, room: int, extra: list, y: float = -20, height: float = 140, font: str | None = None,
            width: float = WIDTH) -> tuple[list[list[int]], tuple]:
    """A word and what dresses it, as one frame, with the box its letters fill."""
    letters = lettered(text, color, fit(text, room, extra, font), height, y=y, width=width, font=font)
    return letters + extra, box_of(letters)


def word_look(role: str, word: str, room: int) -> tuple[tuple, dict, str]:
    """Each word from the page, dressed its own way (under stars, beside its picture, never crossed)."""
    room = min(room, 158)
    looks = {
        "L4": (lambda: dressed(word, "yellow", room, twinkles("white")), "in gold under three white stars"),
        "L8": (lambda: dressed(word, "white", room, P("stopwatch", 1, ("yellow",), 90, y=210) + horizon("purple", -170)),
               "in white under a gold stopwatch, a violet horizon below"),
        "L15": (lambda: dressed(word, "cyan", room, P("pin", 0, ("white",), 95, x=-270, y=-10), y=-10, width=190),
                "in cyan beside a white map pin"),
        "L19": (lambda: dressed(word, "white", room, P("shooting_star", 0, ("white", "blue"), 120, y=220)), "in white under a falling star"),
        "L23": (lambda: dressed(word, "yellow", room, P("fingers", 0, ("white",), 120, x=-250, y=-10), y=-10, width=200),
                "in gold beside one finger raised"),
        "L33": (lambda: dressed(word, "cyan", room, P("arrow", 0, ("white",), 110, y=215, turn=90)), "in cyan under an arrow pointing up"),
        "L38": (lambda: dressed(word, "purple", room, motion.rays_round(10, "cyan", 250, 335)), "in violet in a ring of cyan rays"),
        "L41": (lambda: dressed(word, "white", room, P("moon", 0, ("cyan",), 110, y=215) + horizon("blue", -190)),
                "in white under a cyan moon, a blue horizon"),
        "L43": (lambda: dressed(word, "yellow", room, P("gem", 0, ("white", "blue"), 120, y=210)), "in gold under a white gem"),
        "L49": (lambda: dressed(word, "red", room, twinkles("yellow", (-240, 240), 160) + rays_below(("purple",), 4)),
                "in red between two gold stars, violet rays rising under it"),
        "L53": (lambda: dressed(word, "yellow", room, rays_below(("red", "purple"), 6) + twinkles("yellow", (-200, 200), 200)),
                "in gold over rising red and violet rays, two gold stars above"),
        "L76": (lambda: dressed(word, "yellow", room, P("magnifier", 1, ("white", "red"), 98, x=-270, y=-10), y=-10, width=190),
                "in gold beside a magnifying glass with a tick in it"),
        "L85": (lambda: dressed(word, "white", room, rays_below(SIX, 6) + twinkles("yellow", (-230, 0, 230), 210)),
                "in white over rays of every colour, gold stars above"),
    }
    make, how = looks[role]
    points, box = make()
    return (points, box), {11: WORD_SWAY}, how


def low_look(word: str, room: int) -> tuple[tuple, dict, str]:
    extra = P("arrow", 0, ("white",), 110, y=-230, turn=-90)
    return dressed(word, "purple", min(room, 158), extra, y=40), {11: WORD_SWAY}, "in violet over an arrow pointing down"


def title_look(k: int, room: int) -> tuple[tuple, dict, str]:
    """The title, sung at the end of the hook, a different way each of the four times."""
    room = min(room, 158)
    word = TITLE
    if k == 0:
        return dressed(word, "white", room, P("boomerang", 0, ("yellow", "purple"), 130, y=210), font=WORD_FONT), {11: 200}, \
            "in white under a gold boomerang, thrown"
    if k == 1:
        sun = segs([((x, -335), (x * 1.6, -230)) for x in (-150, -75, 0, 75, 150)], "yellow") + horizon("purple", -230)
        return dressed(word, "yellow", room, sun, y=20, font=WORD_FONT), {11: 200}, "in gold over the sunrise's rays"
    if k == 2:
        extra = P("repeat", 0, ("yellow",), 90, x=-275, y=-20) + P("repeat", 1, ("yellow",), 90, x=275, y=-20)
        return dressed(word, "red", room, extra, width=185, font=WORD_FONT), {11: 205}, "in red between two gold arrows coming back"
    return dressed(word, "white", room, P("shooting_star", 4, ("yellow",), 130, y=210) + horizon("red", -170), font=WORD_FONT), \
        {11: 205}, "in white under a gold star rising, a red horizon"


def yen_dollar(color: str, height: float = 230) -> list[list[int]]:
    """¥$ drawn: a Y with its two bars, and a dollar sign beside it."""
    s = height / 2
    y = [[[-150 - 0.6 * s, s], [-150, 0.1 * s]], [[-150 + 0.6 * s, s], [-150, 0.1 * s], [-150, -s]],
         [[-150 - 0.45 * s, -0.05 * s], [-150 + 0.45 * s, -0.05 * s]], [[-150 - 0.45 * s, -0.4 * s], [-150 + 0.45 * s, -0.4 * s]]]
    out = art.to_points(y, C(color), steps=2)
    return out + art.shift(motion.lettering("$", WORD_FONT, SCHEME.get(color, color), height * 1.15, budget=40), dx=110)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 14                                   # points kept back from the room a frame has: about a tenth of a second
SPARE = 0.05                                 # seconds a beam list keeps in hand past the command gap


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing here is timed by blanked waits inside a frame. A frame is thinned to the room the wire
    has since the cue before; one with no room at all is left out and noted in `missed`."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.skipped: list[str] = []          # beams between pictures left out to keep the next picture on time
        self.titles = 0

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int) -> str | None:
        return key_word(self.said(role), role, n)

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

    def line(self, k: int, what: str, points, motion_=None, names: tuple = (), beats: float = 0.0, text: str | None = None,
             least: float = 0.7) -> show.Cue | None:
        """A picture on page line k, whole on its onset (plus `beats`)."""
        n, beat, _ = ONSETS[k]
        motion_ = motion_ or {11: WARP_FLOOR}
        return self.pic(n, beat + beats, f"Line {k + 1}: {what}", points, motion_, role=f"L{k}", names=names, text=text, least=least)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0, role: str | None = None) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time with a little to spare (too long a list is thinned to
        every other step), noted in `missed` if not."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + SPARE:
                return self._add(cue, scenes=scenes, role=role)
            if len(specs) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            specs = specs[::2]

    def lib(self, n: float, beat: float, look_id: str, label: str, beats: float = 4, names: tuple = (), recolor: tuple = (),
            least: float = 0.7, role: str | None = None, **how) -> show.Cue | None:
        """A look from the shared library on bar n + beat, as one cue (a drawn frame thinned to its room, or a Program
        list with its steps merged in pairs until it can be sent in time). recolor: Program colours to cycle through
        instead of the look's own. Noted in `missed` if it cannot be sent at all."""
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

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP + SPARE:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, shape, colors, role=None) -> None:
        """The first light is a complete star or orbit. The illustrated answer comes after the beat."""
        self.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
        a, b = colors
        steps = [spec(*shape, color=a, rotate=228), spec(motion.STAR5, color=b, rotate=215),
                 spec(motion.STAR_RING, "arcs", color=WHITE, rotate=205),
                 spec(motion.STAR12, color=a, rotate=248)]
        scenes = G.fit(steps, 1)
        self._add(show.program(bar(n), label, scenes), scenes=scenes, role=role)

    def word_line(self, k: int, fallback: tuple, beats: float = 0.0) -> show.Cue | None:
        """The line's word (WORD_AT), dressed by `word_look`; or, with no word (no page, a blocked word, too little
        room for it to read), the `fallback` picture: (label, points, motion, names)."""
        role = f"L{k}"
        said = self.key(role, WORD_AT[role])
        n, beat, _ = ONSETS[k]
        room = self.room(bar(n, beat + beats)) - SLACK
        if not said or room < motion.floor_cost(said, font_for(said)) + 30:
            label, points, motion_, names = fallback
            return self.line(k, label, points, motion_, names=names, beats=beats)
        (points, box), motion_, how = word_look(role, said, room)
        cue = self.line(k, f"its word {how} ({font_for(said)})", points, motion_, text=said, beats=beats)
        if cue is not None:
            cue.box = box
        return cue

    def title(self, k: int, beats: float) -> show.Cue | None:
        """The title on the hook's last line, its next way."""
        j = self.titles
        self.titles += 1
        n, beat, _ = ONSETS[k]
        room = self.room(bar(n, beat + beats)) - SLACK
        (points, box), motion_, how = title_look(j, room)
        cue = self.line(k, f"the title {how} ({WORD_FONT})", points, motion_, text=TITLE, beats=beats)
        if cue is not None:
            cue.box = box
        return cue


def drawn_knot(fraction: float, budget: int, scale: float = 1.0, dx: float = 0, dy: float = 0, color: str = "white"):
    """The A-Knot drawing itself in (the first `fraction` of its line)."""
    return art.shift(art.fit_point_budget(brand.knot_partial(fraction, color), budget), dx=dx, dy=dy, scale=scale)


PROGRAM = {"red": RED, "white": WHITE, "yellow": GOLD, "green": GREEN, "cyan": CYAN, "blue": BLUE, "purple": VIOLET}


def beam_frame(s: Score, n: float, beat: float, what: str, kind: str, colors: tuple, k: int = 0, role: str | None = None) -> show.Cue | None:
    """Beams between the pictures, drawn as a small frame with a firmware motion of its own: 'rain' (THE
    SIGNATURE: stars falling from the ceiling), 'search' (searchlights crossing), 'radial', 'fans', 'rays'."""
    m = motion
    points, motion_ = {
        "rain": (lambda: (star_rain(colors, 9, 120, -60, k) + star_rain(colors[::-1], 5, -40, -40, k + 7), {11: 210})),
        "search": (lambda: (searchlights(colors, 2) + searchlights(colors[::-1], 4, 300, 160), {6: 140})),
        "radial": (lambda: (m.radial(16, colors, 335, 0, 11 * k), {6: 205})),
        "fans": (lambda: (m.corner_fans(3, colors, 0.4, bottom=k % 2 == 0), {7: 180})),
        "rays": (lambda: (m.rays_round(12, colors[0], 120, 335) if len(colors) < 3 else m.radial(12, colors, 335, 120), {6: 220})),
    }[kind]()
    return s.pic(n, beat, what, points, motion_, role=role)


def room_after(s: Score, at: float) -> bool:
    """True if a cue landing at `at` leaves the next cue already written its time to send."""
    later = [c for c in s.cues if c.at > at + 1e-6]
    if not later:
        return True
    nxt = min(later, key=lambda c: c.at)
    return at + SEND_GAP + 0.1 <= nxt.at - show.encode(copy.deepcopy(nxt)).seconds


def between(s: Score, n: float, beat: float, head: str, item, colors: tuple, k: int = 0, role: str | None = None) -> None:
    """What runs between two pictures: ('list', what, specs-maker), ('look', what, library id), or ('draw', what, kind).
    Left out (and noted in `skipped`) if the picture after it would then have no time to be sent."""
    how, what, thing = item
    if not room_after(s, bar(n, beat)):
        s.skipped.append(f"{where(bar(n, beat))}: {head}: {what}")
        return
    label = f"{head}: {what}"
    if how == "list":
        s.lit(n, label, thing(), 3 if beat else 4, beat=beat, role=role)
    elif how == "draw":
        beam_frame(s, n, beat, label, thing, colors, k, role=role)
    elif thing.startswith("seq:"):
        s.lib(n, beat, thing, label, recolor=tuple(PROGRAM[c] for c in colors[:2]), role=role)
    else:
        s.lib(n, beat, thing, label, colors=colors[:2], role=role, names=("knot",) if thing.startswith("logo:") else ())


def X(name: str, k: int, colors: tuple, extra: str = "", size: float = 190, x: float = 0, y: float = 0, seed: int = 0):
    """A picture with what dresses it: '' nothing, 'rain' star rain above it, 'rays' a ring of rays, 'fans' corner
    fans, 'sheets' a floor and a ceiling of light, 'stars' twinkles over it, 'radial' sixteen beams round it."""
    pic = P(name, k, colors[:2], size, x, y)
    c3 = colors[2] if len(colors) > 2 else colors[0]
    extras = {
        "": lambda: [],
        "rain": lambda: star_rain((c3,), 6, 230, -50, seed),
        "rays": lambda: motion.rays_round(8, c3, 265, 335),
        "fans": lambda: motion.corner_fans(1, (c3,), 0.3),
        "sheets": lambda: motion.sheets((-310, 310), c3),
        "stars": lambda: twinkles(c3, (-260, 260), 150, 22),
        "radial": lambda: motion.radial(16, (c3,), 335, 250),
    }
    return pic + extras[extra]()


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars -1-1, blue and white: a heart, a couple; THE MOTIF falls for the first time; the beat comes in on bar 2
    with the A-Knot drawing itself in."""
    wb = ("white", "blue")
    s.lib(-1, 0, "haze:ceiling_and_floor", "Intro: a ceiling and a floor of light, swelling, blue and white", colors=("blue", "white"))
    s.lib(-1, 2.5, "seq:galaxy", "Intro: a galaxy drawing itself in and spinning up, blue and white", recolor=(BLUE, WHITE))
    s.line(0, "a heart, falling in love, a floor of blue light", X("heart", 0, ("white", "blue", "blue"), "", 160) +
           motion.sheets((-310,), "blue"), {11: 160}, names=("heart",))
    s.line(0, "two people hand in hand: they both fell", X("couple", 0, wb, "stars", 190), {8: 150}, names=("couple",), beats=1.5)
    s.line(1, "THE MOTIF is first drawn: a star falls out of the sky, small and white", P("shooting_star", 0, wb, 140, y=60) +
           star_rain(("blue",), 4, 230, -50, 1), {11: 150}, names=("shooting_star",))
    s.line(1, "the star falls further, its trail long", P("shooting_star", 1, wb, 170), {11: 170}, names=("shooting_star",), beats=2.0)
    s.hit(2, "THE BEAT COMES IN: a gold star falls through a violet orbit", (motion.STAR12,), (GOLD, VIOLET))


HOOK_COLOURS = {1: ("purple", "yellow", "white"), 2: ("purple", "red", "yellow")}


def _hook(s: Score, n: int) -> None:
    """A hook (bars 2-9 or 66-73), a line a bar: a picture on each line, the title on the fourth and eighth, a look
    from the library between. The second time round every picture is another one, hotter."""
    a, b, c = HOOK_COLOURS[n]
    pair, pair2 = (a, b), (b, a)
    L = lambda i: i + 2 + (0 if n == 1 else 45)    # the hook's i-th line on the page
    head = f"Hook {n}"
    if n == 1:
        s.line(L(0), "a crescent moon, zoned out, the z's of sleep", P("moon", 0, pair, 150, x=-60) + P("snooze", 0, (c,), 100, x=170, y=110),
               {11: 160}, names=("moon", "snooze"))
        s.pic(2, 2.7, "Hook 1: the A-Knot drawing itself in under falling stars",
              drawn_knot(0.75, 24, 0.55, dy=-20) + star_rain(("yellow", "purple"), 4, 140, -60, 2),
              {11: 170}, names=("knot",))
        s.line(L(1), "a balloon floating up", X("balloon", 0, pair2, "stars", 200), {10: 150, 11: 60}, names=("balloon",))
        s.word_line(L(2), ("an hourglass still running: not over", X("hourglass", 0, pair, "rain", 180), {8: 150}, ("hourglass",)))
        s.line(L(3), "an alarm clock ringing in the morning", X("alarm_clock", 1, pair2, "", 180), {11: 180}, names=("alarm_clock",))
        s.title(L(3), 2.0)
        s.line(L(4), "a heart with a crack down it", X("heart", 2, ("red", "white"), "", 180), {11: 150}, names=("heart",))
        s.line(L(4), "frozen: an ice cube", X("ice_cube", 0, ("white", "cyan"), "", 170), {11: 160}, names=("ice_cube",), beats=1.0)
        s.line(L(5), "now glowing: a light bulb, gold rays round it", X("lightbulb", 1, ("yellow", "white", "yellow"), "rays", 180), {11: 170},
               names=("lightbulb",))
        s.word_line(L(6), ("a stopwatch: just a moment", X("stopwatch", 0, pair, "", 190), {11: 160}, ("stopwatch",)))
        s.line(L(7), "the sun coming up over the horizon", X("sunset", 0, ("yellow", "red"), "", 200), {11: 170}, names=("sunset",))
        s.title(L(7), 2.0)
    else:
        s.hit(66, "Hook 2: a lunar flare", (motion.SUN, "arcs"), (RED, VIOLET), role=f"L{L(0)}")
        s.pic(66, 1.65, "HOOK 2 COMES IN: a crescent moon in sixteen beams, violet and red", P("moon", 1, pair, 170) +
              motion.radial(16, pair, 335, 240), {6: 200}, role=f"L{L(0)}", names=("moon",))
        if HAZE_SWEEPS[66]:
            s.lib(66, 2.65, "haze:light_sheet_sweep", "Hook 2: a haze sweep: a sheet of light sweeping the room, violet and red", colors=pair)
        s.line(L(1), "a cloud, floating", X("cloud", 1, pair2, "rain", 200), {10: 160, 11: 60}, names=("cloud",))
        s.word_line(L(2), ("infinity: it is not over", X("infinity", 0, pair, "", 220), {6: 150}, ("infinity",)))
        s.line(L(3), "a runner coming back in the morning", X("runner", 0, pair2, "", 190), {9: 150, 11: 60}, names=("runner",))
        s.title(L(3), 2.0)
        s.line(L(4), "the heart falls in two", X("heart", 3, ("red", "white"), "", 190), {11: 150}, names=("heart",))
        s.line(L(4), "frozen: a thermometer at the bottom", X("thermometer", 0, ("white", "cyan"), "", 180), {11: 160},
               names=("thermometer",), beats=1.75)
        s.line(L(5), "now glowing: a heart turning into the sun", X("heart_to_sun", 1, ("yellow", "red"), "", 200), {11: 180},
               names=("heart_to_sun",))
        s.word_line(L(6), ("an hourglass turning: a moment", X("hourglass", 1, pair, "", 190), {8: 160}, ("hourglass",)))
        s.line(L(7), "the boomerang comes back", X("boomerang", 2, ("yellow", "purple"), "", 200), {6: 170}, names=("boomerang",))
        s.title(L(7), 2.0)
    # between the lines: a look or beams on the half bar after each (the lines that carry two frames are skipped)
    looks = {1: [("look", "a horizon grid at dawn, violet and gold", "geo:horizon_grid"),
                 ("draw", "stars falling from the ceiling, violet and gold", "rain"),
                 ("list", "petals opening and closing, violet and gold", lambda: busy(motion.bloom(VIOLET, GOLD, 0))),
                 None,
                 None,
                 ("look", "the A-Knot in a hexagon, turning, violet and gold", "logo:knot_hexagon"),
                 ("look", "a star ticking round like a clock hand, gold and violet", "seq:tick_tock"),
                 None],
             2: [None,
                 ("draw", "stars falling from the ceiling, red and gold", "rain"),
                 ("list", "a woven lattice of beams, violet and red", lambda: motion.weave(VIOLET, RED, 1)),
                 None,
                 None,
                 ("draw", "searchlights crossing in the sky, red and violet", "search"),
                 ("look", "a target of cool rings, violet and red", "geo:target_cool"),
                 None]}[n]
    for i, item in enumerate(looks):
        if item is None:
            continue
        bar_, beat, _ = ONSETS[L(i)]
        if beat == 0:
            between(s, bar_, 1.5 if item[0] == "draw" else 2.0, head, item, pair if i % 2 == 0 else pair2, i)


VERSE1 = [  # (page line, label, picture, step, colours, extra, motion)
    (10, "a microphone: the rap", "microphone", 0, "rays", {11: 170}),
    (11, "they think they are cool: sunglasses", "sunglasses", 0, "stars", {8: 160}),
    (12, "a pair of lips", "lips", 1, "", {11: 170}),
    (13, "bought: banknotes", "cash", 0, "rain", {11: 170}),
    (14, "where are we: a map pin dropping", "pin", 1, "", {11: 160}),
    (16, "a face laughing out loud", "laugh", 0, "", {11: 170}),
    (17, "a question mark hovering", "question", 0, "", {8: 170}),
]


def _verse1(s: Score) -> None:
    """Bars 10-21, cyan and white: a picture on every line, beams or a look on the half bar."""
    cw, wc = ("cyan", "white"), ("white", "cyan")
    for i, (k, what, name, step, extra, mo) in enumerate(VERSE1):
        s.line(k, what, X(name, step, (cw, wc)[i % 2] + ("white",), extra, 190, seed=k), mo, names=(name,))
    s.word_line(15, ("the globe turning: put on the map", X("globe", 0, cw, "", 200), {8: 150}, ("globe",)))
    s.line(17, "a comic-book burst: oops", X("shock", 1, ("white", "cyan"), "", 220), {6: 170}, names=("shock",), beats=2.0)
    items = [(10, 3.5, ("look", "a moire of rings flipping, cyan and white", "geo:moire_flip")),
             (11, 2.0, ("list", "a cross clicking round, cyan and white", lambda: busy(motion.cross_click(CYAN, WHITE, 0)))),
             (12, 2.5, ("look", "rails of light: a ceiling and a floor, cyan", "reel:rails")),
             (13, 2.0, ("list", "dots of light in orbit, cyan and white", lambda: busy(motion.orbit(CYAN, WHITE, 1)))),
             (14, 2.5, ("look", "the A-Knot in a gradient, cyan and white", "logo:knot_gradient")),
             (15, 2.0, ("list", "a ladder of beams climbing, white and cyan", lambda: motion.ladder(WHITE, CYAN, 0))),
             (16, 2.5, ("draw", "stars falling from the ceiling, cyan and white", "rain")),
             (17, 2.0, ("list", "rings of twelve markers ticking round, cyan", lambda: busy(motion.iris(CYAN, WHITE, 0)))),
             (18, 1.5, ("draw", "searchlights crossing in the sky, cyan and white", "search")),
             (19, 2.0, ("list", "a fan thrown side to side, cyan and white", lambda: motion.fan_scan(CYAN, WHITE, 1))),
             (20, 2.5, ("draw", "sixteen beams spinning, white and cyan", "radial"))]
    for i, (n, beat, item) in enumerate(items):
        between(s, n, beat, "Verse 1", item, (cw, wc)[i % 2], i)


def _sky(s: Score) -> None:
    """Bars 22-25: the projector's own COMET for two bars (the line about the sky); the word for the sky under a
    falling star; the beat falls out of bar 25 and so does a star, then the dark before the chant."""
    s.lib(22, 0, "prog:animation_a:23", "The sky: THE MOTIF as the projector's own comet, crossing the sky", beats=8, recolor=(WHITE,),
          names=("comet",), role="L18")
    s.word_line(19, ("the falling star seen from below: a shower of three", X("shooting_star", 3, ("white", "blue"), "", 210), {11: 170},
                     ("shooting_star",)))
    s.lit(24, "The sky: one sheet of light turning slowly, blue", motion.beam(BLUE, 0), 2, beat=2.0)
    s.pic(25, 0, "The beat falls out: the star lands, sparks on the ground, star rain", P("shooting_star", 2, ("white", "yellow"), 190) +
          star_rain(("blue",), 6, 200, -60, 25), {11: 170}, names=("shooting_star",))


# The chant: four eight-bar turns. Each: its colours, its hit (THE MOTIF), then (line, label, picture) per line.
CHANT = {
    26: (("blue", "yellow", "white"), "a star falls into a ring of twelve rays, blue and gold",
         lambda c: P("shooting_star", 1, c[:2], 190) + motion.rays_round(12, "yellow", 240, 335)),
    34: (("yellow", "white", "blue"), "a shower of three stars in sixteen beams, gold and white",
         lambda c: P("shooting_star", 3, c[:2], 210) + motion.radial(16, c[:2], 335, 250)),
    42: (("cyan", "purple", "white"), "the A-Knot in a ring of falling stars, cyan and violet",
         lambda c: drawn_knot(1.0, 60, 0.42) + star_rain(("cyan", "purple"), 10, 150, -60, 42) + star_rain(("white",), 4, 60, 40, 43)),
    50: (("white", "blue", "yellow"), "a meteor shower: the star in twenty-four beams, white, blue and gold",
         lambda c: P("shooting_star", 1, ("white", "yellow"), 180) + motion.radial(24, ("white", "blue", "yellow"), 335, 240)),
}


def _chant(s: Score, first: int) -> None:
    """One turn of the chant (26-33, 34-41, 42-49, 50-57): THE MOTIF on the downbeat out of the dark, a picture on
    every line, beams between; the bar with no beat at its end lets a star fall."""
    colors, what, motif = CHANT[first]
    a, b, c = colors
    head = {26: "Chant 1", 34: "Chant 2", 42: "Chant 3", 50: "Chant 4"}[first]
    hit_line = next(k for k, (n, beat, _) in ONSETS.items() if n == first and beat == 0)
    shapes = {26: ((motion.STAR_RING, "arcs"), (GOLD, BLUE)), 34: ((motion.WEDGES,), (WHITE, GOLD)),
              42: ((motion.SWIRL, "arcs"), (CYAN, VIOLET)), 50: ((motion.PETALS, "arcs"), (WHITE, BLUE))}
    s.hit(first, f"{head.upper()}: the sky flashes on the kick", *shapes[first], role=f"L{hit_line}")
    # Leave the two consecutive word cues in chant three intact. Its illustration answers them.
    n, beat = (44, 0) if first == 42 else (first, 1.6 if first == 34 else 1.75)
    s.pic(n, beat, f"{head.upper()}: THE MOTIF: {what}", motif(colors), {6: 200} if first != 42 else {11: 200},
          names=("shooting_star", "knot") if first == 42 else ("shooting_star",))
    ab, ba = (a, b), (b, a)
    if first == 26:
        s.line(21, "how do you know: a head, thinking", X("thinking_head", 0, ab, "stars", 190), {11: 180}, names=("thinking_head",))
        s.lib(29, 0, "haze:searchlights", "Line 23: searching high and low: searchlights in the haze, blue and gold", colors=ab,
              role="L22", names=("searchlights",))
        s.word_line(23, ("one finger raised: one thing", X("fingers", 0, ba, "rays", 190), {11: 170}, ("fingers",)))
        s.line(24, "angel wings in falling starlight", X("wings", 0, ab, "rain", 210, seed=24), {11: 180}, names=("wings",))
        s.line(24, "a cloud with star rain falling from it", X("cloud", 0, ba, "rain", 200, seed=31), {11: 180}, names=("cloud",), beats=4.0)
        items = [(27, 0.0, ("look", "a pentagram flipping, blue and gold", "geo:pentagram")),
                 (27, 2.0, ("draw", "stars falling from the ceiling, gold and blue", "rain")),
                 (28, 2.0, ("list", "a rotor blade sweeping, blue and gold", lambda: motion.sweep(BLUE, GOLD, 1)[:8])),
                 (30, 2.5, ("draw", "searchlights crossing in the sky, blue and gold", "search")),
                 (31, 2.5, ("look", "a galaxy drawing itself in, blue and gold", "seq:galaxy")),
                 (32, 2.0, ("list", "sixteen beams spinning and pumping, gold and blue", lambda: busy(motion.star_strobe(GOLD, BLUE, 0))))]
    elif first == 34:
        s.line(26, "how are you doing: a hand waving", X("hand", 1, ab, "stars", 200), {11: 200}, names=("hand",))
        s.line(27, "two hands waving back", X("hands", 0, ba, "rays", 200), {11: 200}, names=("hands",))
        s.line(28, "a paper plane gliding down out of the sky", X("paper_plane", 0, ab, "rain", 200, seed=28), {9: 150, 11: 60},
               names=("paper_plane",))
        s.line(29, "a cloud: they do not fall out of it", X("cloud", 1, ba, "stars", 200), {11: 180}, names=("cloud",))
        s.line(30, "the moon: nor out of the sky", X("moon", 1, ab, "rain", 190, seed=30), {6: 140}, names=("moon",))
        s.line(31, "a constellation, star by star", X("constellation", 1, ba, "", 220), {6: 120, 11: 80}, names=("constellation",))
        items = [(34, 2.55, ("list", "a fan thrown side to side, gold and white", lambda: motion.fan_scan(GOLD, WHITE, 0)[:8])),
                 (35, 2.0, ("look", "eight beams doubled to sixteen on the off-beat, gold and white", "reel:star_double")),
                 (36, 2.0, ("look", "the A-Knot in a diamond, tumbling, gold and white", "logo:knot_diamond")),
                 (37, 2.5, ("draw", "stars falling from the ceiling, gold and white", "rain")),
                 (38, 2.0, ("list", "an iris of beams opening, white and gold", lambda: busy(motion.iris(WHITE, GOLD, 1))[:8])),
                 (39, 2.0, ("look", "a gem of light turning like a coin, gold and white", "geo:gem")),
                 (40, 2.5, ("list", "the beams thinning out, gold and white", lambda: motion.take_away(GOLD, WHITE)))]
    elif first == 42:
        s.word_line(33, ("a magnifying glass, searching", X("magnifier", 0, ab, "", 200), {11: 170}, ("magnifier",)))
        low = s.key("L33", LOW_AT[1])
        if low:
            n, beat, _ = ONSETS[33]
            room = s.room(bar(n, beat + 2)) - SLACK
            (points, box), mo, how = low_look(low, room)
            cue = s.line(33, f"its second word {how} ({font_for(low)})", points, mo, text=low, beats=2.0)
            if cue is not None:
                cue.box = box
        else:
            s.line(33, "searchlights from the floor, crossing", searchlights(("cyan", "purple"), 4) + P("eye", 0, ab, 120, y=-30), {6: 140},
                   names=("eye",), beats=2.0)
        s.line(34, "one finger raised in a ring of rays", X("fingers", 0, ba, "rays", 180), {11: 180}, names=("fingers",))
        s.line(35, "angel wings, folded, falling", X("wings", 1, ab, "rain", 210, seed=35), {11: 190}, names=("wings",))
        s.line(36, "an eye looking about", X("eye", 1, ba, "stars", 200), {11: 180}, names=("eye",))
        s.line(37, "a magnifying glass sweeping high and low", X("magnifier", 0, ba, "rain", 190, seed=37), {11: 200}, names=("magnifier",))
        s.word_line(38, ("one finger raised, white", X("fingers", 0, ("white", "purple"), "", 190), {11: 190}, ("fingers",)))
        s.line(39, "sparkles raining down", X("sparkles", 1, ab, "rain", 220, seed=39), {11: 190}, names=("sparkles",))
        items = [(43, 0.0, None),
                 (45, 2.0, ("look", "a star of nine points tumbling, cyan and violet", "geo:star_9_4")),
                 (47, 0.5, ("draw", "searchlights crossing in the sky, violet and cyan", "search")),
                 (48, 2.0, ("list", "the scissor opening and closing, cyan and violet", lambda: motion.scissor(CYAN, VIOLET, 0)[:8]))]
    else:
        s.word_line(41, ("the moon over a blue horizon", X("moon", 0, ab, "", 180) + horizon("blue", -200), {11: 180}, ("moon",)))
        s.line(42, "a constellation holding in the sky", X("constellation", 0, ba, "rain", 220, seed=42), {6: 130, 11: 80},
               names=("constellation",))
        s.word_line(43, ("a gem, glinting: valuable", X("gem", 1, ab, "rays", 190), {8: 170}, ("gem",)))
        s.line(44, "eyes looking high and low", X("eyes", 1, ba, "rain", 220, seed=44), {11: 190}, names=("eyes",))
        s.line(45, "one stroke of a tally: one thing", X("tally", 0, ab, "rays", 180), {11: 190}, names=("tally",))
        s.line(46, "a star caught in two hands", P("hands", 1, ba, 200, y=-40) + P("shooting_star", 0, ab, 120, y=170), {11: 190},
               names=("hands", "shooting_star"))
        s.line(46, "the star lands, sparks on the ground", P("shooting_star", 2, ("yellow", "white"), 200) + star_rain(("blue",), 7, 180, -60, 57),
               {11: 180}, names=("shooting_star",), beats=4.0)
        items = [(51, 2.0, ("look", "a spirograph of eight and three, white and gold", "geo:spirograph_8_3")),
                 (52, 2.0, ("draw", "stars falling from the ceiling, white and gold", "rain")),
                 (53, 2.5, ("look", "an X from the corners behind curtains of beams, blue and white", "reel:cross_curtain")),
                 (54, 2.0, ("list", "a lattice of beams flickering, white and gold", lambda: motion.lattice(WHITE, GOLD, 0)[:8])),
                 (55, 2.0, ("draw", "searchlights crossing in the sky, gold and blue", "search")),
                 (56, 2.5, ("list", "rings of light rushing out, white and blue", lambda: busy(motion.tunnel(WHITE, BLUE, 1))[:8]))]
    if HAZE_SWEEPS[first]:       # one drop in three: a haze sweep under the first beams
        items[0] = (items[0][0], items[0][1], ("look", "a haze sweep: a sheet of light sweeping the room", "haze:light_sheet_sweep"))
    for i, (n, beat, item) in enumerate(items):
        if item is not None:
            between(s, n, beat, head, item, (ab, ba)[i % 2], i)
    if first in (26, 34, 42):        # the bar with no beat: a star falls into the dark
        hole = first + 7
        s.pic(hole, 0, f"{head}: the beat falls out: a star falling, star rain", P("shooting_star", 1, (a, "white"), 180) +
              star_rain((b,), 6, 180, -60, hole), {11: 170}, names=("shooting_star",))


def _haze(s: Score) -> None:
    """Bars 58-65, THE HAZE SECTION, blue and cyan, the night searched: beams in the air and no picture."""
    bc, cb = ("blue", "cyan"), ("cyan", "blue")
    s.lib(58, 0, "haze:fan_swing", "The haze: a fan of beams swinging slowly, blue and cyan", colors=bc)
    s.lit(59, "The haze: ONE sheet of light turning and scanning, cyan", motion.beam(CYAN, 0), 4)
    s.lib(60, 0, "haze:light_sheet_sweep", "The haze: a sheet of light sweeping the room, blue and cyan", colors=bc)
    s.lib(61, 0, "reel:one_beam", "The haze: one beam turning a notch a beat, blue", recolor=(BLUE,))
    s.lib(62, 0, "haze:corkscrew", "The haze: a corkscrew of beams swinging, cyan and blue", colors=cb)
    s.lit(63, "The haze: two sheets crossing slowly, blue and white", motion.twin(BLUE, WHITE, 1), 4)
    s.lib(64, 0, "haze:triangle_corridor", "The haze: a corridor of triangles swinging, blue and cyan", colors=bc)
    s.rise(65, "Riser: eight beams flashing faster and faster, violet and red",
           lambda i: spec(motion.STAR8, color=(VIOLET, RED)[i % 2], rotate=(64 - 5 * i) % 65, zoom=225), 2.5, 0.3, 0.08, beat=0.0)


VERSE2 = [  # (page line, label, picture, step, extra, motion)
    (55, "the same rap again: a megaphone", "megaphone", 0, "rays", {11: 180}),
    (56, "two of them: a dancer", "dancer", 1, "stars", {11: 180}),
    (57, "kept it natural: a leaf", "leaf", 0, "rain", {11: 170}),
    (58, "knock it down: a boxing ring", "boxing_ring", 0, "", {11: 180}),
    (61, "like the rocket man: a rocket launching", "rocket", 1, "rain", {7: 160, 8: 230, 11: 60}),
    (62, "counting hundreds: banknotes", "cash", 1, "stars", {11: 190}),
    (64, "two sides: a pair of scales", "scales", 1, "", {8: 180}),
    (65, "the car with the double R", "car_front", 1, "", {11: 190}),
    (66, "a trap: a cage", "cage", 0, "radial", {11: 190}),
    (67, "tears: a teardrop", "teardrop", 1, "rain", {11: 190}),
    (68, "a memorial: a candle", "candle", 0, "stars", {11: 190}),
    (69, "the interview: a microphone", "microphone", 1, "", {11: 200}),
    (70, "a track: a record spinning", "record", 0, "", {6: 200}),
    (71, "a blessing: hands joined in prayer", "praying", 1, "rays", {11: 200}),
]


def _verse2(s: Score) -> None:
    """Bars 74-89, green and white, then green and gold from the beat's return on 82."""
    gw, wg, gy = ("green", "white"), ("white", "green"), ("green", "yellow")
    for i, (k, what, name, step, extra, mo) in enumerate(VERSE2):
        colors = ((gw, wg)[i % 2] if k < 63 else (gy, gy[::-1])[i % 2]) + ("yellow" if k >= 63 else "white",)
        s.line(k, what, X(name, step, colors, extra, 190, seed=k), mo, names=(name,))
    s.line(65, "floating like a cruise liner", X("cruise_ship", 1, ("white", "green"), "", 210), {11: 190}, names=("cruise_ship",), beats=2.0)
    s.lib(78, 0, "prog:animation_a:1", "Verse 2: where are we: the projector's own WORLD MAP, the cities on it", beats=8,
          recolor=(GREEN,), names=("world map",), role="L59")
    s.rise(80, "Riser: the rocket's countdown: sixteen beams flashing faster, green and white",
           lambda i: spec(motion.STAR12, color=(GREEN, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=230), 1.7, 0.25, 0.08, beat=2.0)
    s.hit(82, "Verse return: the orbit snaps open", (motion.IRIS, "arcs"), (GREEN, GOLD), role="L63")
    s.pic(82, 1.75, "THE BEAT IS BACK: eyes wide in twenty beams, green and gold", P("eyes", 0, gy, 200) + motion.radial(20, gy, 335, 260),
          {6: 205}, role="L63", names=("eyes",))
    if HAZE_SWEEPS[82]:
        s.lib(82, 2.8, "haze:fan_swing", "Verse 2: a haze sweep: a fan of beams swinging, green and gold", colors=gy)
    items = [(75, 2.0, ("list", "a curtain of beams breathing, green and white", lambda: motion.curtain(GREEN, WHITE, 0)[:8])),
             (76, 2.0, ("look", "a lissajous of three and two turning, green and white", "geo:lissajous_3_2")),
             (77, 2.0, ("draw", "stars falling from the ceiling, green and white", "rain")),
             (83, 2.0, ("look", "the A-Knot radiating short rays, green and gold", "logo:knot_halo")),
             (84, 3.2, None),
             (85, 2.0, ("list", "gates rushing past, green and gold", lambda: busy(motion.gate_rush(GREEN, GOLD, 1), "twist")[:8])),
             (86, 2.0, ("look", "a gate of beams, green and gold", "reel:gate")),
             (87, 2.0, ("look", "rings drawn as a tunnel running, gold and green", "seq:tunnel_run")),
             (89, 1.0, None)]
    for i, (n, beat, item) in enumerate(items):
        if item is not None:
            between(s, n, beat, "Verse 2", item, (gw, wg)[i % 2] if n < 82 else (gy, gy[::-1])[i % 2], i)


VERSE3 = [  # (page line, label, picture, step, extra, motion)
    (73, "the tuition: a graduation cap, thrown", "mortarboard", 1, "stars", {8: 190}),
    (74, "wining and dining: champagne", "champagne", 0, "rain", {11: 190}),
    (75, "chili", "chili", 0, "rays", {11: 200}),
    (77, "an era: an hourglass", "hourglass", 0, "rain", {8: 190}),
    (78, "king me: a crown", "crown", 1, "radial", {11: 200}),
    (79, "standing at the plate: a bat and a ball", "baseball", 0, "stars", {11: 200}),
    (80, "survival: a shield", "shield", 0, "rays", {11: 200}),
    (81, "rivals: a warrior's helmet", "greek_helmet", 0, "rain", {11: 210}),
]


def _verse3(s: Score) -> None:
    """Bars 90-101, red and gold: harder, a picture a line, beams on every half bar, a riser into the peak."""
    ry, yr = ("red", "yellow"), ("yellow", "red")
    s.hit(90, "Verse return: the orbit snaps open", (motion.SAW_RING, "arcs"), (GOLD, RED), role="L72")
    s.pic(90, 1.75, "VERSE 3 COMES IN: a map pin in sixteen beams, red and gold", P("pin", 1, ry, 190) + motion.radial(16, ry, 335, 250),
          {6: 210}, role="L72", names=("pin",))
    if HAZE_SWEEPS[90]:
        s.lib(90, 2.8, "haze:scissor_planes", "Verse 3: a haze sweep: planes of light scissoring, red and gold", colors=ry)
    for i, (k, what, name, step, extra, mo) in enumerate(VERSE3):
        s.line(k, what, X(name, step, (ry, yr)[i % 2] + ("white",), extra, 190, seed=k), mo, names=(name,))
    s.line(74, "to the shops: a handbag", X("handbag", 0, yr, "", 190), {11: 200}, names=("handbag",), beats=2.0)
    s.word_line(76, ("a magnifying glass with a tick in it: checked", X("magnifier", 1, ry, "rays", 190), {11: 200}, ("magnifier",)))
    items = [(90, 3.6, ("list", "rails of beams racing, red and gold", lambda: busy(motion.rails(RED, GOLD, 0))[:8])),
             (93, 1.0, ("look", "a 3D cube of light turning, red and gold", "geo:cube")),
             (94, 1.5, ("draw", "stars falling from the ceiling, red and gold", "rain")),
             (95, 2.5, ("list", "starbursts and rings, red and gold", lambda: motion.burst((RED, GOLD), 0)[:8])),
             (96, 3.0, ("draw", "searchlights crossing in the sky, gold and red", "search")),
             (98, 1.0, ("list", "a cross clicking round, red and gold", lambda: busy(motion.cross_click(RED, GOLD, 1))[:8])),
             (99, 1.0, ("look", "volleys of gold beams", "seq:volley_gold")),
             (100, 0.0, ("draw", "sixteen beams spinning, red and gold", "radial"))]
    for i, (n, beat, item) in enumerate(items):
        between(s, n, beat, "Verse 3", item, (ry, yr)[i % 2], i)
    s.rise(101, "Riser: twelve beams flashing faster and faster, red and gold, every colour held back",
           lambda i: spec(motion.STAR12, color=(RED, GOLD, WHITE)[i % 3], rotate=(64 - 7 * i) % 65, zoom=230), 2.4, 0.28, 0.08, beat=0.3)


PEAK_LINES = [  # (page line, beats after its onset, label, picture, step, extra)
    (82, 3.75, "an open book in rainbow rays", "open_book", 1, "radial"),
    (83, 0.0, "THE MOTIF again: a falling star ringed by rays of every colour", "shooting_star", 1, "rays"),
    (84, 0.0, "keep vibing: notes, every colour", "note", 1, "rain"),
    (86, 0.0, "an era: a clock tower, every colour", "clock_tower", 0, "stars"),
    (87, 0.0, "running off: a runner, every colour", "runner", 1, "rain"),
    (88, 0.0, "caught: the ball in the mitt, every colour", "baseball", 1, "radial"),
]


def _peak(s: Score) -> None:
    """Bars 102-111: a full-wall rainbow on the downbeat, then the meteor shower and pictures in every colour.
    The A-Knot carries the last colours before the star rises back into the night."""
    m = motion
    s.dark(bar(PEAK) - PEAK_BLACKOUT, "Blackout before the meteor shower")
    burst = m.also(m.burst(m.RAINBOW, 0)[:6], flow=225)
    s.lit(PEAK, "THE PEAK: a full-wall burst of every colour on the downbeat", burst, 1.75, role="L82")
    s.pic(PEAK, 1.75, "THE MOTIF: a rainbow meteor shower in twelve beams",
          R("shooting_star", 3, 210) + m.radial(12, SIX, 335, 240), {6: 230}, names=("shooting_star",), least=0.55)
    if HAZE_SWEEPS[102]:
        s.lib(103, 3.0, "haze:fan_swing", "Rainbow: a haze sweep: a fan of beams swinging, every colour", colors=("red", "cyan"))
    for k, beats, what, name, step, extra in PEAK_LINES:
        pic = R(name, step, 190)
        more = {"radial": lambda: m.radial(16, SIX, 335, 250), "rays": lambda: m.radial(12, SIX, 335, 260),
                "rain": lambda: star_rain(SIX, 8, 200, -60, k), "stars": lambda: twinkles("yellow", (-260, 260), 150)}[extra]()
        s.line(k, what, pic + more, {11: 215}, names=(name,), beats=beats)
    s.word_line(85, ("checked: the magnifying glass, every colour", R("magnifier", 1, 190) + m.radial(12, SIX, 335, 260), {11: 215},
                     ("magnifier",)))
    items = [(103, 3.0, ("list", "an iris of beams spinning, every colour", lambda: busy(m.rainbow(m.iris, 0))[:8])),
             (105, 0.5, ("look", "rainbow rings blooming outwards", "seq:ripple")),
             (106, 1.5, ("list", "starbursts and rings in every colour", lambda: m.burst(m.RAINBOW, 1)[:8])),
             (107, 2.0, ("list", "a pinwheel spinning, every colour", lambda: busy(m.rainbow(m.pinwheel, 1), "twist")[:8])),
             (108, 3.0, ("list", "curtains of beams in every colour", lambda: busy(m.rainbow(m.curtain, 0), "flip")[:8]))]
    for i, (n, beat, item) in enumerate(items):
        between(s, n, beat, "Rainbow", item, ("red", "cyan"), i)
    s.lib(110, 0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning", names=("knot",))
    s.pic(111, 0, "THE MOTIF at the end: the star rises back up into the sky beside a heart, the A-Knot drawing itself in",
          P("shooting_star", 4, ("yellow", "white"), 170, x=150, y=40) + P("heart", 0, ("red", "white"), 100, x=-200, y=-120) +
          drawn_knot(0.9, 50, 0.4, dx=-190, dy=130), {11: 170}, names=("shooting_star", "heart", "knot"))


def _credits(s: Score) -> None:
    """Bars 112-116: ¥$; KANYE WEST over TY DOLLA $IGN; FT. FREDDIE GIBBS; the title under the rising star; dark."""
    s.pic(CREDIT_BAR, 0, "the credit: '¥$' drawn big in gold, star rain above it", yen_dollar("yellow") + star_rain(("white",), 5, 210, -50, 112),
          CREDIT_MOTION, text=CREDITS[0], least=0.5)
    two = (motion.lettering("KANYE WEST", WORD_FONT, "white", 120, y=90, budget=78, width=300) +
           motion.lettering("TY DOLLA $IGN", WORD_FONT, "gold", 110, y=-90, budget=78, width=310))
    s.pic(CREDIT_BAR + 1, 1.0, f"the credit: '{CREDITS[1]}', white over gold ({WORD_FONT})", two, CREDIT_MOTION, text=CREDITS[1], least=0.5)
    feat = motion.stacked(["FT. FREDDIE", "GIBBS"], WORD_FONT, "cyan", 130)
    s.pic(CREDIT_BAR + 2, 2.0, f"the credit: '{CREDITS[2]}', cyan ({WORD_FONT})", feat, CREDIT_MOTION, text=CREDITS[2], least=0.5)
    word = lettered(CREDIT_TITLE, "white", 100, 150, y=-40, font=WORD_FONT)
    cue = s.pic(CREDIT_BAR + 3, 3.0, f"the title: '{CREDIT_TITLE}' in white under a gold star rising ({WORD_FONT})",
                word + P("shooting_star", 4, ("yellow", "blue"), 120, y=200), CREDIT_MOTION, text=CREDIT_TITLE, least=0.5)
    if cue is not None:
        cue.box = box_of(word)
    s.dark(bar(117, 0), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: where the song is
       hottest (LIVELY) it turns like a coin; elsewhere it sways (a warp of at least WARP_FLOOR). Words never turn
       (they must stay readable): they sway harder instead."""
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
            c[11] = max(c[11], WORD_SWAY if coin or getattr(cue, "text", None) else WARP_FLOOR)
        cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _hook(s, 1)
    _verse1(s)
    _sky(s)
    for first in (26, 34, 42, 50):
        _chant(s, first)
    _haze(s)
    _hook(s, 2)
    _verse2(s)
    _verse3(s)
    _peak(s)
    _credits(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':5} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:5} {math.floor(b):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.back_to_me [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/back-to-me-icons.png"))
        return
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in argv else None)
    if "--pictures" in argv:
        print(picture_report(pasted))
    elif "--slots" in argv:
        print(slot_report(pasted, words="--words" in argv))
    elif "--missed" in argv:
        made = score(pasted)
        print("\n".join(made.missed) or "nothing was left out")
        print("\n".join("skipped " + x for x in made.skipped))
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
