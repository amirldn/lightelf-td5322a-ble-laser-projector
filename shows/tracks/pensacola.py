"""Pensacola by MPH: a laser show scored to the song, bar by bar.

The recording and checked words are private files in music/ (pensacola.mp3 and pensacola-captions.txt).
The first break at 27.8 s is instrumental. The second break has a spoken pickup at 73.30 s.
The original storyboard below describes the picture sequence and legacy page layout. The old lyric sheet
belongs to a different vocal. Default playback uses only single words pinned to the relevant picture slots.

THE GRID. 140.000 BPM, bar 0 at 0.013 s, so bar n starts at 0.013 + 1.714286 n seconds. The analyser's tempo is
right this time: the kick-fitted grid (tools.beatgrid) reads half of it (69.999, from a first beat at 0.012 s), and
the analyser's next guess, two thirds of it (93.3), is wrong: folded over a 140 BPM bar, the kick band's onsets
peak evenly on the four beats (1.00, 0.89, 0.99, 0.91 on sixteenths 0, 4, 8 and 12), which no tempo of 93.3 could
give, and its autocorrelation at a 93.3 beat (0.643 s) is 0.06 against 0.32 at a 140 beat. The bar line is the bar
0 of the analyser: the bass comes back on it after every gap, measured at 41.157, 80.596, 109.732 and 149.49 s against
bars 24, 47, 64 and 87 at 41.156, 80.584, 109.727 and 149.156 (bar 87 is the pickup bar, the sub alone on even
beats; the whole beat lands a bar later). The song stops at 190.3 s, bar 111.

THE SONG, as whole bars (a UK garage cut of an indie lament: the page is the whole original song; the edit sings
only its refrain about a daughter and its last chant, chopped):

    bars   0-7    INTRO: kick and bass groove, no voice
    bars   8-15   INTRO 2: a chopped voice stab every bar (bars 10-14, beat 2.5), the hats open at 15
    bars  16-23   BREAK 1: the beat out, a sung voice over pads (page lines 22-24); the bass fades out by 23
    bars  24-39   DROP 1: sixteen bars of the full beat
    bars  40-46   BREAK 2: the voice again, denser (page lines 25-27), a noise riser 43-46, silent end of 46
    bars  47-62   DROP 2 (47 a pickup bar, the sub alone); a two-bar chopped voice under it; 63 a one-beat gap
    bars  64-71   DROP 2 comes back
    bars  72-79   BREAK 3: pads only, no voice, no hats
    bars  80-86   BUILD: the chant, three times, one every two bars (page lines 33-35), the riser at 85-86
    bars  87-110  DROP 3, THE PEAK: the chant chopped under it (page lines 36-38 at 89, 91 and 93); ends at 111

THE STORY. The page is a parent's lament: a life spent in the bars of one Florida town while at home a daughter
barely eats, sleeps or speaks. Scored for a party, the show tells it as a day in Pensacola from sunrise to night and
home again: the lead is THE DAUGHTER with her father (`parent_and_child`, hand in hand at the start, the two
of them with their arms up at the end); the town is neon, flamingos, sunglasses, cocktails and motel signs; the
motif is THE PALM AT SUNSET (a new picture, `palm_sunset`: a palm on the sea's horizon as the sun comes up, stands
high, goes down, and the moon comes out), which climbs from a small sunrise to a whole sky in every colour.

  * Intro (0-7), cyan and blue, the Gulf at dawn: father and daughter hand in hand; the sea's waves of light; a
    flamingo; the A-Knot in a gradient; a sweep; ripples.
  * Intro 2 (8-15), cyan and violet, the voice arrives: THE MOTIF first, the sun coming up small behind the palm;
    weaves and rails; the sun rising on a voice stab; the title PENSACOLA on a motel sign; the projector's own
    PALM BEACH for two bars.
  * Break 1 (16-23), blue and white, home: the daughter's three lines, each the thing it names (a plate barely
    touched, a bed she is awake in, an empty speech bubble), two of them with their word on the sign; the riser.
  * Drop 1 (24-39), violet and cyan, the town at night: THE MOTIF, the sun up behind the palm with the A-Knot drawing
    itself in, sixteen beams; sunglasses, a neon road grid, a cocktail, the motel sign, a mirror ball, a surfer,
    the projector's own FLAMINGO for two bars, the A-Knot's halo, a dance floor; tunnels, scissors, curtains.
  * Break 2 (40-46), green and white: the daughter's lines again, worse (the plate pushed away, the Z's of a
    sleep that will not come and the word, a phone ringing out); the riser.
  * Drop 2 (47-71), gold and red, the sun goes down on the bars: THE MOTIF with the sun half under the sea,
    twenty beams; the chopped voice gets the bar's pictures (a cocktail, the sign blinking, the title in gold rays);
    the A-Knot seen double; a pint tipping; the projector's own LEAPING FISH; the sun setting; after the gap, THE
    MOTIF again in gold rays; a flamingo, a mirror ball, a speaker.
  * Break 3 (72-79) is THE HAZE SECTION, blue and cyan, the sea at night: beams in the air and no picture (a
    rolling swell, scissoring planes, one beam, a double helix, a harp sweeping, three planes), with fans,
    sweeps and rippling sheets of beams between them.
  * Build (80-86), red and white, the chant: a cocktail spilling, a handbag swung (the malls), the title on the
    motel sign in red; the riser.
  * Drop 3 (87-104) is THE PEAK and THE RAINBOW: the palm and the sun in every colour in thirty beams; the chant's
    pictures in every colour (a flamingo, the state's name in rainbow rays, the motel sign); the A-Knot in every
    colour; a haze sweep when this drop draws one.
  * Outro (104-110), gold and white, answering the intro: THE MOTIF with the sun going down and the A-Knot drawing
    itself in beside it; father and daughter again, arms up; the credits.
  * THE MOTIF, THE PALM AT SUNSET: sunrise, small, in blue rays (bar 8); the sun up round the knot drawing itself
    in, sixteen violet and cyan beams (24); the sun half set, twenty gold and red beams (47); the sun setting again
    in gold rays (64); the night, the moon over the palm, red fans (81); the sun up in every colour in thirty rainbow
    beams (87); setting beside the knot drawing itself in, gold (104).
  * The title's word comes back four times and never looks the same (`title_word_look`): on a cyan motel sign, in
    gold rays, on a red sign blinking, and as the closing credit.

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is MIAMI NEON (cyan and violet,
gold and red, a blue night sea); the words are plain capitals ON A MOTEL SIGN (`sign`: an arrow-shaped board with
a row of bulbs over it, round the word, never across it), the credits in Roman Duplex; the signature effect family
is THE GULF COAST: the sea as light (waves, ripples, a rolling swell, a liquid sky), a neon road grid, sunbursts,
tunnels of light and the projector's own palm beach, flamingo and leaping fish; geometry the recent songs
did not use (waves, a horizon grid, a torus knot, a trefoil).

COLOUR, a plan per section: cyan and blue (intro); cyan and violet (intro 2); blue and white (break 1); violet and
cyan (drop 1); green and white (break 2); gold and red (drop 2); blue and cyan (the haze); red and white (the
build); THE WHOLE RAINBOW only from bar 87 (PEAK); gold and white (the outro, credits).

CREDITS: MPH (two bars, gold, Roman Duplex, a rule of light under it) at bar 107, then the title PENSACOLA (white
over gold) at bar 109; dark at bar 111, as the song stops.

Where the words go was measured on the song, and only roughly: the voice is chopped and processed (a pitch tracker
finds no steady melody in it), so the lines were placed from the harmonic part's onsets in the voice's band (librosa
hpss, 350-2500 Hz) per sixteenth and the part that does not repeat (librosa's nearest-neighbour filter). The chant
in the build (a two-bar phrase from beat 1 of bars 80, 82 and 84) is good to about a quarter beat; the break lines
to about a beat, and which of the page's lines the edit sings there is a reading, not a certainty (the refrain's
three short lines fit the phrases). Lines of the page the edit does not sing get no slot (`slots` notes them).
`.venv/bin/python -m shows.tracks.pensacola --slots --no-words` prints where each line lands without it.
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
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import pensacola as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Pensacola"
ARTIST = "MPH"
CREDITS = ("MPH",)
CREDIT_TITLE = "PENSACOLA"
AUDIO = "music/pensacola.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "pensacola-captions.txt"
WRONG_PAGE = "40499745fd815fc23750944bb0be18c3bb7092973126f73bda1cbcca3b2b9650"
DURATION = 191.999

BPM = 140.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.013                     # bar 0: the bass's bar line after every gap (bars 24, 47, 64)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (0, "INTRO: the Gulf at dawn"), (8, "INTRO 2: sunrise"), (16, "BREAK 1: home"), (24, "DROP 1: the town at night"),
    (40, "BREAK 2: home again"), (47, "DROP 2: sundown on the bars"), (72, "BREAK 3: beams in the haze"),
    (80, "BUILD: the chant"), (87, "THE PEAK: RAINBOW"), (104, "outro: sunset, credits")]
DROPS = (24, 47, 64, 87)                       # the hits, each out of the dark
RISERS = (24, 47, 87)                          # the drops a riser climbs into
PEAK = 87                                      # the rainbow waits for this bar
MOTIF = (8, 24, 47, 64, 81, 87, 104)           # where THE PALM AT SUNSET comes back
HAZE_BARS = (72, 80)                           # the haze section: beams in the air, no picture
BUILTINS = ((14, 16), (34, 36), (58, 60))      # the projector's own animations (bars): not judged by video
BLACKOUT = 0.72
SHORT_BLACKOUT = 0.25
WORD_FONT = "Futural"                          # the words: plain capitals on a motel sign
CREDIT_FONT = "Roman Duplex"                   # the credits
TITLE_WORDS = ("PENSACOLA",)                   # the title's own word (the only word up without the lyrics page)
OWN_WORDS = TITLE_WORDS + (CREDIT_TITLE,)      # plus CREDITS
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((0, 24, 180), (24, 40, 225), (40, 47, 190), (47, 72, 225), (80, 106, 225))   # where still pictures turn
                                               # like a coin, and how fast (all but the haze break and the credits)
HAZE_SWEEPS = {n: random.Random(f"pensacola:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 160                               # the least sway a frame has anywhere else
WORD_SWAY = 200                                # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 215}                      # the credits sway (no pulse: each lives two bars)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)).
ONSETS = {
    "d": [(16, 0.75, 6.0, 21), (18, 0.75, 6.0, 22), (20, 0.75, 6.0, 23)],          # break 1: the refrain, sung
    "e": [(40, 2.0, 6.0, 24), (42, 0.0, 6.0, 25), (43, 3.0, 4.0, 26)],             # break 2: the refrain again
    "h": [(80, 1.0, 7.0, 32), (82, 1.0, 7.0, 33), (84, 1.0, 7.0, 34)],             # the build: the chant
    "k": [(89, 0.25, 7.0, 35), (91, 0.25, 7.0, 36), (93, 0.25, 7.0, 37)],          # the peak: the chant, chopped
}
PAGE_LINES = 38                                # the page's lines
UNSUNG = tuple(k for k in range(PAGE_LINES) if k not in {row[3] for rows in ONSETS.values() for row in rows})
WORD_AT = {"d0": 4, "d2": 2, "e1": 2, "k1": 4}  # lines whose word goes up, and which word (by place in the line)
HOOK_SPOTS = ("h0", "h1", "h2", "k0", "k1", "k2")   # the chant, in order: a different picture each time


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the town at night' for a time in the song."""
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
    """Private bar-pinned words at music/pensacola-captions.txt if it is there, else nothing."""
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
    notes = [f"line {k + 1} of the page: not sung in this edit, no slot" for k in range(len(lines)) if k not in used]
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
    return [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]


def key_word(text: str | None, n: int = 0) -> str | None:
    """Word n of a line, clean, or None. A word with an apostrophe is passed over (it would read wrong without it)."""
    words = words_of(text)
    if not words or not -len(words) <= n < len(words) or "'" in words[n] or "\u2019" in words[n]:
        return None
    return clean(words[n])


def title_word(text: str | None) -> str | None:
    """The title's own word if the line sings it, else None."""
    return next((w for w in map(clean, words_of(text)) if w in TITLE_WORDS), None)


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons.arc


def _r(stroke) -> list:
    return [[round(x), round(y)] for x, y in stroke]


def _palm(x: float, y: float, s: float = 1.0) -> list:
    """A palm tree whose trunk stands on (x, y): a leaning, curving trunk and four fronds drooping from its crown."""
    top = [x + 20 * s, y + 112 * s]
    trunk = (0, _r([[x, y], [x + 2 * s, y + 40 * s], [x + 8 * s, y + 80 * s], top]))
    fronds = []
    for side, length, lift in ((-1, 70, 16), (-1, 48, 28), (1, 48, 28), (1, 70, 16)):
        fronds.append((0, _r([top, [top[0] + side * length * 0.45 * s, top[1] + lift * s],
                               [top[0] + side * length * 0.8 * s, top[1] + lift * 0.5 * s],
                               [top[0] + side * length * s, top[1] - 18 * s]])))
    return [trunk] + fronds


def palm_sunset(k: int = 0) -> list:
    """A palm on the sea's horizon: 0 the sun coming up behind it, a sliver with short rays; 1 the sun up, whole,
    three rays; 2 the sun going down, half under the sea, its light on the water; 3 the night: a crescent moon
    and two stars over the palm."""
    k %= 4
    horizon = (1, [[-100, -60], [100, -60]])
    out = [horizon] + _palm(-54, -60, 0.85)
    cx = 38
    if k == 0:
        out.append((1, _r(_arc(cx, -60, 34, 34, 0, 180, 8))))
        out += [(1, _r([[cx + 46 * math.cos(math.radians(a)), -60 + 46 * math.sin(math.radians(a))],
                        [cx + 64 * math.cos(math.radians(a)), -60 + 64 * math.sin(math.radians(a))]])) for a in (40, 90, 140)]
    elif k == 1:
        out.append((1, _r(_arc(cx, 8, 34, 34, 0, 360, 12))))
        out += [(1, _r([[cx + 46 * math.cos(math.radians(a)), 8 + 46 * math.sin(math.radians(a))],
                        [cx + 62 * math.cos(math.radians(a)), 8 + 62 * math.sin(math.radians(a))]])) for a in (20, 90, 160)]
    elif k == 2:
        out.append((1, _r(_arc(cx, -60, 40, 40, 0, 180, 9))))
        out += [(1, [[cx - 30, -76], [cx + 30, -76]]), (1, [[cx - 18, -90], [cx + 18, -90]])]
    else:
        moon_outer = _arc(40, 50, 30, 30, 60, 300, 8)
        moon_inner = _arc(52, 50, 22, 24, 260, 100, 6)
        out.append((1, _r(moon_outer + moon_inner + [moon_outer[0]])))
        out += [(1, [[78, 0], [84, 6], [90, 0], [84, -6], [78, 0]]), (1, [[0, 76], [5, 81], [10, 76], [5, 71], [0, 76]])]
    return out


def flamingo(k: int = 0) -> list:
    """A flamingo in profile, facing right: 0 standing on one leg, the other tucked up, its neck an S; 1 its head
    dipped down to the water, feeding."""
    k %= 2
    body = (0, _r(_arc(-8, 12, 38, 20, -10, 190, 8) + [[-66, 2], [-30, -8], [10, -6], [28, 6]]))
    leg = (1, [[-6, -8], [-4, -60], [-4, -98], [10, -98]])
    tuck = (1, [[-14, -8], [-20, -40], [-2, -30]])
    if k == 0:
        neck = (0, [[24, 22], [40, 46], [28, 66], [18, 82], [32, 96], [50, 92]])
        beak = (1, [[50, 92], [64, 84], [60, 74]])
    else:
        neck = (0, [[24, 22], [52, 34], [66, 10], [70, -24], [66, -48]])
        beak = (1, [[66, -48], [76, -58], [70, -68]])
    return [body, neck, beak, leg, tuck]


def dinner_plate(k: int = 0) -> list:
    """A plate with a fork and a knife either side: 0 the little food left on it lying in a frown, barely touched;
    1 the plate pushed away, the fork laid across it."""
    k %= 2
    rim = (0, _r(_arc(0, 0, 64, 64, 0, 360, 14)))
    well = (0, _r(_arc(0, 0, 40, 40, 0, 360, 10)))
    if k == 0:
        fork = (1, [[-86, -60], [-86, 30], [-94, 40], [-94, 64], [-86, 40], [-86, 64], [-78, 40], [-78, 64], [-78, 40], [-86, 30]])
        knife = (1, [[86, -60], [86, 66], [96, 50], [92, 10], [86, 10]])
        food = (1, _r(_arc(-6, -4, 16, 10, 0, 180, 5) + [[-22, -4]]))
        return [rim, well, fork, knife, food]
    fork = (1, [[-70, -70], [50, 50], [50, 64], [56, 58], [64, 64], [58, 56], [64, 50], [50, 50]])
    return [_all_dx(rim, 20, 10), _all_dx(well, 20, 10), fork]


def _all_dx(part, dx: float, dy: float):
    role, stroke = part
    return role, [[x + dx, y + dy] for x, y in stroke]


def motel_sign(k: int = 0) -> list:
    """A roadside sign on a pole, an arrow of bulbs bending down from it to the door: 0 lit; 1 the bulbs chasing
    (the other half of them lit)."""
    k %= 2
    board = (0, [[-80, 26], [40, 26], [40, 84], [-80, 84], [-80, 26]])
    pole = (0, [[-20, 30], [-20, -100]])
    arrow = (1, [[-80, 62], [-98, 62], [-98, -20], [40, -20], [40, -40], [74, -6], [40, 28], [40, 8]])
    bulbs = [(1, [[x, 92], [x + 4, 96]]) for x in range(-74 + 22 * k, 40, 44)]
    lines = [(0, [[-62, 64], [22, 64]]), (0, [[-62, 46], [6, 46]])]
    return [board, pole, arrow] + lines + bulbs


PICTURES = {
    "palm_sunset": icons.Icon(palm_sunset, 4, {11: 120},
                              "a palm on the sea's horizon: sunrise, the sun up, sunset on the water, the moon at night; a slow sway"),
    "flamingo": icons.Icon(flamingo, 2, {8: 150}, "a flamingo on one leg, then dipping its head to feed; turn it like a coin"),
    "dinner_plate": icons.Icon(dinner_plate, 2, {11: 120},
                               "a plate with a fork and knife, barely touched; then pushed away, the fork across it (not hungry)"),
    "motel_sign": icons.Icon(motel_sign, 2, {11: 140},
                             "a roadside motel or bar sign on a pole, an arrow of bulbs to the door; the bulbs chase"),
}
icons.add(PICTURES, {"palm_sunset": (2, {"beach", "summer", "sun", "night", "travel"}), "flamingo": (2, {"animal", "beach", "summer"}),
                     "dinner_plate": (1, {"food", "home", "story"}), "motel_sign": (2, {"night", "travel", "party", "neon"})})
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


# --- the lettering: words on a motel sign ------------------------------------------------------------------------

def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


def board(color: str, half: float = 230, top: float = 105, low: float = -105, bulbs: int = 7, lit: int = 0) -> list[list[int]]:
    """The motel sign round a word: a board with an arrow's point on its right, and a row of bulbs over it (every
    other one when `lit` is 1). Drawn outside the letters' box, never across it."""
    edge = [[-half, low], [half, low], [half + 70, (top + low) / 2], [half, top], [-half, top], [-half, low]]
    out = art.to_points([_r(edge)], C(color), steps=2)
    for i in range(bulbs):
        if (i + lit) % 2 and lit:
            continue
        x = -half + 20 + (2 * half - 40) * i / max(1, bulbs - 1)
        out += [[round(x), round(top + 26), 0, 0], [round(x) + 6, round(top + 32), C(color), 0]]
    return out


SCHEME = {"yellow": "gold", "purple": "violet"}          # a colour's name as a lettering scheme (one colour)


def lettered(text: str, color: str, budget: int, height: float = 120, y: float = 0, width: float = 300, font: str = WORD_FONT) -> list[list[int]]:
    """Plain capitals in one colour."""
    return motion.lettering(text, font, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def fit(text: str, room: int, extra: list, font: str = WORD_FONT, most: int = 120) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under its reading floor)."""
    return max(motion.floor_cost(text, font) + 6, min(motion.cost(text, font) + 4, most, room - len(extra)))


def sign(text: str, color: str, frame: str, room: int, lit: int = 0, extra: list | None = None, width: float = 260) -> list[list[int]]:
    """A word on the motel sign: plain capitals in one colour, the board in another round them (sized to the
    letters, so it never crosses one), `extra` outside it."""
    letters = lettered(text, color, motion.cost(text, WORD_FONT) + 4, 110, width=width)
    reach = max(abs(p[0]) for p in letters if p[2])
    around = board(frame, half=reach + 28, lit=lit) + (extra or [])
    return lettered(text, color, fit(text, room, around), 110, width=width) + around


def roman(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 300) -> list[list[int]]:
    """Roman Duplex capitals, one colour (the credits)."""
    return motion.lettering(text, CREDIT_FONT, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def rules(color: str, y: float = -150, half: float = 220) -> list[list[int]]:
    """A rule of light under (or over) a word."""
    return [[-half, round(y), 0, 0], [half, round(y), C(color), 0]]


def title_word_look(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title's word, a different way each time: (points, motion, how)."""
    m, w = motion, TITLE_WORDS[0]
    room = min(room, 158)
    if k == 0:                                            # intro 2: cyan on a violet sign
        return sign(w, "cyan", "purple", room), {11: 180}, "in cyan on a violet motel sign"
    if k == 1:                                            # drop 2: gold, red rays round it
        extra = m.rays_round(10, "red", 270, 335)
        return lettered(w, "yellow", fit(w, room, extra), 120, width=300) + extra, {11: 210}, "in gold in a ring of red rays"
    if k == 2:                                            # the build: white on a red sign, half its bulbs lit
        return sign(w, "white", "red", room, lit=1), {11: 200}, "in white on a red motel sign, its bulbs chasing"
    extra = m.sheets((-240, 240), "yellow")               # spare: between two gold rules
    return lettered(w, "white", fit(w, room, extra), 120, width=300) + extra, {11: 200}, "in white between gold rules"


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
        self.titles = 0

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = 0) -> str | None:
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

    def title(self, n: float, beat: float, what: str, fallback=None, role: str | None = None) -> show.Cue | None:
        """The title's word, its next way (`title_word_look`), whole on bar n + beat; or, with too little room for it
        to read, the `fallback` picture: (label, points, motion, names)."""
        word = TITLE_WORDS[0]
        room = self.room(bar(n, beat)) - SLACK
        if room >= motion.floor_cost(word, WORD_FONT) + 30 or fallback is None:
            points, motion_, how = title_word_look(self.titles, room)
            self.titles += 1
            return self.pic(n, beat, f"{what}: the title's word {how}", points, motion_, role=role, text=word)
        label, points, motion_, names = fallback
        return self.pic(n, beat, f"{what}: {label}", points, motion_, role=role, names=names)

    def word_line(self, role: str, what: str, color: str, frame: str, motion_: dict, fallback, beats: float = 0.0,
                  lit: int = 0, extra: list | None = None) -> show.Cue | None:
        """The line's word (WORD_AT) on the motel sign; or, with no word (no lyrics page, a blocked word, too little
        room for it to read), the `fallback` picture: (label, points, motion, names)."""
        said = self.key(role, WORD_AT[role])
        at = bar(*self.on(role, beats))
        room = self.room(at) - SLACK
        around = board(frame, half=150, lit=lit) + (extra or [])
        if not said or room < motion.floor_cost(said, WORD_FONT) + 6 + len(around):
            label, points, motion_, names = fallback
            return self.line(role, label, points, motion_, names=names, beats=beats)
        points = sign(said, color, frame, room, lit=lit, extra=extra)
        return self.line(role, f"its word {what} ({WORD_FONT}, {color} on a {frame} motel sign)", points, motion_, text=said, beats=beats)


def line_name(role: str) -> str:
    """'Break 1, line 22' for a role: the part of the song and the line's number on the page."""
    part = {"d": "Break 1", "e": "Break 2", "h": "The build", "k": "The peak"}[role[0]]
    return f"{part}, line {PAGE[role] + 1}"


def drawn_knot(fraction: float, budget: int, scale: float = 1.0, dx: float = 0, dy: float = 0, color: str = "white"):
    """The A-Knot drawing itself in (the first `fraction` of its line)."""
    return art.shift(art.fit_point_budget(brand.knot_partial(fraction, color), budget), dx=dx, dy=dy, scale=scale)


# --- beams: the Gulf coast ---------------------------------------------------------------------------------------

def swell(a: int, b: int, k: int = 0) -> list[tuple]:
    """The sea as light: two sheets rippling, the colours trading places each beat."""
    return motion.liquid(a, k) + motion.liquid(b, k + 2)


def flashes(a: int, b: int):
    """A riser's flash: twelve beams, the colour swapping, a notch round each time."""
    return lambda i: spec(motion.STAR12, color=(a, b)[i % 2], rotate=(64 - 7 * i) % 65, zoom=225)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-15, cyan and blue then cyan and violet: father and daughter, the sea, a flamingo, the knot in a
    gradient; THE MOTIF first (sunrise); the sun up on a voice stab; the title on a sign; the projector's palm beach."""
    m = motion
    cb, wc = ("cyan", "blue"), ("white", "cyan")
    s.pic(0, 0, "Intro: father and daughter hand in hand, a sheet of blue light under them", P("parent_and_child", 0, wc, 220) +
          m.sheets((-300,), "blue"), {11: 150}, names=("parent_and_child",))
    s.lib(1, 0, "geo:waves_flow", "Intro: the sea's waves of light rolling, cyan and blue", colors=cb)
    s.lit(2, "Intro: the tide, beams sweeping in and out, blue and cyan", busy(m.sweep(BLUE, CYAN, 1), "twist")[:8], 4)
    s.pic(3, 0, "Intro: a flamingo on one leg in blue rays", P("flamingo", 0, wc, 210) + m.rays_round(8, "blue", 270, 335),
          {11: 150}, names=("flamingo",))
    s.lit(4, "Intro: the sea, two sheets of light rippling, cyan and blue", swell(CYAN, BLUE), 4)
    s.lib(5, 0, "logo:knot_gradient", "Intro: the A-Knot in a gradient, a slow wave through it, cyan and blue", colors=cb, names=("knot",))
    s.lit(6, "Intro: beams sweeping across, cyan and blue", busy(m.sweep(CYAN, BLUE, 0))[:8], 4)
    s.lib(7, 0, "seq:ripple", "Intro: ripples spreading, cyan and blue", beats=4, recolor=(CYAN, BLUE))
    cv, vc = ("cyan", "purple"), ("purple", "cyan")
    s.pic(8, 0, "Intro 2: THE MOTIF is first drawn: the sun coming up behind the palm, small, in long blue rays",
          P("palm_sunset", 0, wc, 150) + m.rays_round(12, "blue", 230, 335), {11: 140}, names=("palm_sunset",))
    s.lit(9, "Intro 2: beams weaving, cyan and violet", busy(m.weave(CYAN, VIOLET, 0))[:8], 4)
    s.pic(10, 2.5, "Intro 2, on the voice: the sun rising, its rays turning, over a violet sheet", P("sun", 0, ("white", "cyan"), 200) +
          m.sheets((-290,), "purple"), {6: 140}, names=("sun",))
    s.lit(11, "Intro 2: rails of light, violet and cyan", busy(m.rails(VIOLET, CYAN, 1), "twist")[:8], 4, beat=2.0)
    s.title(12, 2.5, "Intro 2, on the voice", ("the motel sign lit", P("motel_sign", 0, vc, 210), {11: 150}, ("motel_sign",)))
    s.lit(13, "Intro 2: a ladder of beams climbing, cyan and violet", busy(m.ladder(CYAN, VIOLET, 0))[:8], 2, beat=2.5)
    s.lib(14, 0, "prog:animation_a:35", "Intro 2: a palm beach (the projector's own animation)", beats=8, recolor=(CYAN,),
          names=("palm",))


def _break1(s: Score) -> None:
    """Bars 16-23, blue and white, home: the daughter's three lines (a plate barely touched and its word, a bed she
    is awake in, an empty speech bubble and its word); the riser."""
    m = motion
    wb = ("white", "blue")
    s.line("d0", "a plate barely touched, between sheets of blue light", P("dinner_plate", 0, wb, 200) + m.sheets((-300, 300), "blue"),
           {11: 150}, names=("dinner_plate",))
    s.word_line("d0", "on a blue motel sign", "white", "blue", {11: 190},
                ("the daughter alone, curled up", P("slump", 0, wb, 200) + m.sheets((-300,), "blue"), {11: 150}, ("slump",)), beats=5.25)
    s.line("d1", "a bed she lies awake in, in white rays", P("bed", 1, wb, 210) + m.rays_round(8, "white", 270, 335), {11: 140},
           names=("bed",))
    s.lit(19, "Break 1: two sheets crossing and opening, blue and white", m.twin(BLUE, WHITE, 1), 2.25, beat=2.5)
    s.line("d2", "an empty speech bubble, nothing said, a blue sheet under it", P("bubble", 0, wb, 200) + m.sheets((-300,), "blue"),
           {11: 150}, names=("bubble",))
    s.word_line("d2", "on a white motel sign, half its bulbs out", "blue", "white", {11: 190},
                ("two bubbles, the answer never coming", P("bubble", 1, wb, 210), {11: 150}, ("bubble",)), beats=5.25, lit=1)
    s.rise(22, "Riser: twelve beams flashing faster and faster, blue and white", flashes(BLUE, WHITE), 4.0, 0.3, 0.1, beat=1.0)


def _drop1(s: Score) -> None:
    """Bars 24-39, violet and cyan, the town at night: THE MOTIF; sunglasses, a road grid, a cocktail, the sign, a
    mirror ball, a surfer, the projector's own flamingo, the knot's halo, a dance floor."""
    m = motion
    vc, cv, wv = ("purple", "cyan"), ("cyan", "purple"), ("white", "purple")
    s.hit(24, "DROP 1: THE MOTIF: the sun up behind the palm round the A-Knot drawing itself in, sixteen beams, violet and cyan",
          drawn_knot(0.6, 30, 0.42, dx=90, dy=40) + P("palm_sunset", 1, ("white", "purple"), 230) + m.radial(16, ("purple", "cyan"), 335, 250),
          {6: 200}, names=("palm_sunset", "knot"))
    s.lit(24, "Drop 1: scissors of beams, violet and cyan", busy(m.scissor(VIOLET, CYAN, 0))[:8], 1.5, beat=2.5)
    s.lib(25, 0, "seq:tunnel_run", "Drop 1: a tunnel of light rushing at the room, violet and cyan", beats=4, recolor=(VIOLET, CYAN))
    s.pic(26, 0, "Drop 1: sunglasses glinting, cyan fans from the corners", P("sunglasses", 1, wv, 200) + m.corner_fans(2, ("cyan",), 0.35),
          {11: 160}, names=("sunglasses",))
    s.lit(26, "Drop 1: a pinwheel of beams turning, violet and cyan", busy(m.pinwheel(VIOLET, CYAN, 1))[:8], 3.5, beat=2.5)
    s.lib(27, 2, "geo:horizon_grid", "Drop 1: a neon road grid running to the horizon, violet and cyan", colors=vc)
    s.pic(28, 2, "Drop 1: a cocktail with its umbrella, in cyan rays", P("cocktail", 0, vc, 200) + m.rays_round(8, "cyan", 270, 335),
          {11: 160}, names=("cocktail",))
    s.lit(29, "Drop 1: curtains of beams, cyan and violet", busy(m.curtain(CYAN, VIOLET, 0))[:8], 3, beat=1.0)
    s.pic(30, 0, "Drop 1: the motel sign lit, a violet sheet under it", P("motel_sign", 0, cv, 210) + m.sheets((-300,), "purple"),
          {11: 160}, names=("motel_sign",))
    s.lit(30, "Drop 1: gates rushing, violet and cyan", busy(m.gate_rush(VIOLET, CYAN, 0))[:8], 2, beat=2.5)
    s.pic(31, 1, "Drop 1: a mirror ball turning, eight beams", P("mirror_ball", 1, wv, 190) + m.radial(8, ("cyan",), 335, 250),
          {8: 160}, names=("mirror_ball",))
    s.lib(32, 0, "haze:beam_sweep" if HAZE_SWEEPS[24] else "haze:scissor_planes",
          "Drop 1, haze sweep: one beam swept across the room, violet and cyan" if HAZE_SWEEPS[24] else "Drop 1: planes of light scissoring",
          colors=vc)
    s.pic(33, 0, "Drop 1: a surfer on a wave, violet sheets", P("surfer", 0, ("white", "cyan"), 210) + m.sheets((-300, 300), "purple"),
          {11: 160}, names=("surfer",))
    s.lib(34, 0, "prog:animation_a:3", "Drop 1: a flamingo (the projector's own animation)", beats=8, recolor=(VIOLET,),
          names=("flamingo",))
    s.lib(36, 0, "logo:knot_halo", "Drop 1: the A-Knot radiating rays, violet and cyan", colors=vc, names=("knot",))
    s.lit(36, "Drop 1: a lattice of beams, cyan and violet", busy(m.lattice(CYAN, VIOLET, 0))[:8], 2.5, beat=2.5)
    s.pic(37, 1, "Drop 1: dancers on the floor, cyan fans", P("dancefloor", 1, wv, 220) + m.corner_fans(2, ("cyan",), 0.3),
          {11: 160}, names=("dancefloor",))
    s.lit(38, "Drop 1: stars strobing, violet and cyan", m.strobe(busy(m.star_strobe(VIOLET, CYAN, 1), "twist")[:8], 2), 4, beat=0)
    s.lit(39, "Drop 1: the beams thinning out into the break, violet and white", m.take_away(VIOLET, WHITE), 3, beat=1.0)


def _break2(s: Score) -> None:
    """Bars 40-46, green and white: the daughter's lines again, worse (the plate pushed away, the Z's and the word,
    a phone ringing out); the riser."""
    m = motion
    gw, wg = ("green", "white"), ("white", "green")
    s.lit(40, "Break 2: one green sheet rippling", swell(GREEN, WHITE, 1), 2)
    s.line("e0", "the plate pushed away, the fork across it, green sheets", P("dinner_plate", 1, wg, 200) + m.sheets((-300, 300), "green"),
           {11: 150}, names=("dinner_plate",))
    s.lit(41, "Break 2: petals of light opening and closing, green and white", busy(m.bloom(GREEN, WHITE, 0))[:8], 2, beat=2.0)
    s.line("e1", "the Z's of a sleep that will not come, in green rays", P("snooze", 2, wg, 200) + m.rays_round(8, "green", 270, 335),
           {11: 150}, names=("snooze",))
    s.word_line("e1", "on a green motel sign, a white sheet under it", "white", "green", {11: 190},
                ("a bed, empty, in green rays", P("bed", 2, wg, 200) + m.rays_round(6, "green", 280, 335), {11: 150}, ("bed",)), beats=3.0,
                extra=m.sheets((-300,), "white"))
    s.line("e2", "a phone ringing out, unanswered, in white rays", P("telephone", 2, wg, 200) + m.rays_round(8, "white", 270, 335),
           {11: 160}, names=("telephone",))
    s.lit(44, "Break 2: a fan scanning, green and white", busy(m.fan_scan(GREEN, WHITE, 0))[:8], 2, beat=2.5)
    s.rise(45, "Riser: twelve beams flashing faster and faster, green and white", flashes(GREEN, WHITE), 4.0, 0.3, 0.1, beat=0.5)


def _drop2(s: Score) -> None:
    """Bars 47-71, gold and red, sundown on the bars: THE MOTIF half set; cocktail, the sign, the title in gold; the
    knot seen double; a pint; the projector's own leaping fish; the sun setting; THE MOTIF again after the gap."""
    m = motion
    gr, rg, wr = ("yellow", "red"), ("red", "yellow"), ("white", "red")
    s.hit(47, "DROP 2: THE MOTIF: the sun going down behind the palm, half under the sea, twenty beams, gold and red",
          P("palm_sunset", 2, ("white", "yellow"), 230) + m.radial(20, ("yellow", "red"), 335, 250), {6: 205}, names=("palm_sunset",))
    s.lit(47, "Drop 2: stars taking turns on the sixteenths, gold and red", m.star_chase(GOLD, RED, 1)[:12], 1.5, beat=2.5)
    s.lit(48, "Drop 2: beams sweeping, red and gold", busy(m.sweep(RED, GOLD, 1))[:8], 4.25)
    s.pic(49, 0.25, "Drop 2, on the voice: a cocktail half drunk, bubbles rising, red rays", P("cocktail", 1, gr, 200) +
          m.rays_round(8, "red", 270, 335), {11: 160}, names=("cocktail",))
    s.lit(50, "Drop 2: rails of light, gold and red", busy(m.rails(GOLD, RED, 0))[:8], 4)
    s.pic(51, 0.25, "Drop 2, on the voice: the motel sign, its bulbs chasing, gold fans", P("motel_sign", 1, rg, 210) +
          m.corner_fans(2, ("yellow",), 0.32), {11: 160}, names=("motel_sign",))
    s.lit(52, "Drop 2: stars strobing and twisting, gold and red", m.strobe(busy(m.star_strobe(GOLD, RED, 1), "twist")[:8], 2), 4)
    s.title(53, 0.25, "Drop 2, on the voice", ("the sun in red rays", P("sun", 1, gr, 190) + m.rays_round(8, "red", 270, 335), {6: 150}, ("sun",)))
    s.lit(54, "Drop 2: beams clicking across, red and gold", busy(m.cross_click(RED, GOLD, 0))[:8], 4)
    s.lib(55, 0, "logo:knot_echo", "Drop 2: the A-Knot seen double, gold and red", colors=gr, names=("knot",))
    s.lit(55, "Drop 2: scissors of beams, gold and red", busy(m.scissor(GOLD, RED, 1), "twist")[:8], 2.5, beat=2.5)
    s.pic(56, 1, "Drop 2: a pint tipping, red rays", P("pint", 1, ("yellow", "white"), 200) + m.rays_round(8, "red", 270, 335),
          {11: 160}, names=("pint",))
    s.lit(57, "Drop 2: a curtain of beams, gold and white", busy(m.curtain(GOLD, WHITE, 1))[:8], 4)
    s.lib(58, 0, "prog:animation_a:21", "Drop 2: a fish leaping from the Gulf (the projector's own animation)", beats=8,
          recolor=(GOLD,), names=("fish",))
    s.pic(60, 0, "Drop 2: the sun going down over the sea, red sheets", P("sunset", 1, gr, 200) + m.sheets((-300, 300), "red"),
          {11: 160}, names=("sunset",))
    s.lit(60, "Drop 2: a ladder of beams, red and gold", busy(m.ladder(RED, GOLD, 1))[:8], 2.5, beat=2.5)
    s.lib(61, 1, "seq:warp", "Drop 2: a warp of light, gold and red", beats=4, recolor=(GOLD, RED))
    s.lit(62, "Drop 2: stars strobing into the gap, gold and red", m.star_strobe(GOLD, RED, 0)[:8], 4)
    s.hit(64, "Drop 2 comes back: THE MOTIF: the sun going down again, in long gold rays",
          P("palm_sunset", 2, ("yellow", "white"), 230) + m.rays_round(14, "yellow", 260, 335), {6: 200}, names=("palm_sunset",))
    s.lit(64, "Drop 2: rings rushing out, gold and red", busy(m.tunnel(GOLD, RED, 1))[:8], 2.5, beat=2.5)
    s.pic(65, 1, "Drop 2: a flamingo feeding, eight red beams", P("flamingo", 1, ("white", "red"), 210) + m.radial(8, ("red",), 335, 250),
          {11: 160}, names=("flamingo",))
    s.lit(66, "Drop 2: a pinwheel, gold and red", busy(m.pinwheel(GOLD, RED, 0), "twist")[:8], 4)
    s.pic(67, 0, "Drop 2: the mirror ball sparkling, gold fans", P("mirror_ball", 2, ("white", "yellow"), 190) +
          m.corner_fans(2, ("red",), 0.32), {8: 170}, names=("mirror_ball",))
    s.lib(68, 0, "reel:curtain_chase", "Drop 2: curtains chasing, gold and red", colors=gr)
    s.pic(69, 0, "Drop 2: a speaker throwing rings of sound, red sheets", P("speaker", 3, ("white", "yellow"), 200) +
          m.sheets((-300, 300), "red"), {11: 170}, names=("speaker",))
    s.lit(70, "Drop 2: beams weaving, red and gold", busy(m.weave(RED, GOLD, 0), "twist")[:8], 4)
    s.lit(71, "Drop 2: the beams thinning out into the quiet, gold and white", m.take_away(GOLD, WHITE), 4)


def _haze(s: Score) -> None:
    """Bars 72-79, THE HAZE SECTION, blue and cyan, the sea at night: beams in the air and no picture; a haze look
    every other bar, beam lists sweeping between them."""
    m = motion
    bc, cb = ("blue", "cyan"), ("cyan", "blue")
    s.lib(72, 0, "haze:rolling_swell", "The haze: a rolling swell of light, blue and cyan", colors=bc)
    s.lit(72, "The haze: beams sweeping, cyan and blue", busy(m.sweep(CYAN, BLUE, 1))[:6], 1.5, beat=2.5)
    s.lib(73, 0, "haze:scissor_planes", "The haze: planes of light scissoring, cyan and blue", colors=cb)
    s.lit(73, "The haze: a fan scanning, blue and cyan", busy(m.fan_scan(BLUE, CYAN, 1))[:8], 5.5, beat=2.5)
    s.lib(75, 0, "haze:double_helix", "The haze: a double helix of beams turning, blue and cyan", colors=bc)
    s.lib(75, 2.5, "reel:one_beam", "The haze: ONE beam sweeping slowly across the room, cyan", beats=5.5, colors=("cyan",))
    s.lib(77, 0, "haze:harp_sweep", "The haze: a harp of beams sweeping fast across the room, cyan and blue", colors=cb)
    s.lit(77, "The haze: the sea, sheets of light rippling, blue and cyan", busy(swell(BLUE, CYAN, 0))[:8], 5.5, beat=2.5)
    s.lib(79, 0, "haze:three_planes", "The haze: three planes of light swinging, blue and cyan", colors=bc)
    s.lit(79, "The haze: fans opening into the chant, cyan and blue", m.strobe(busy(m.fan_scan(CYAN, BLUE, 0))[:8], 2), 2.5, beat=2.5)


def _build(s: Score) -> None:
    """Bars 80-86, red and white, the chant: THE MOTIF at night; a cocktail spilling, a handbag swung, the title on
    the red sign; the riser."""
    m = motion
    rw, wr = ("red", "white"), ("white", "red")
    s.pic(81, 1, "The build: THE MOTIF at night: the moon over the palm, fans of red beams from the corners",
          P("palm_sunset", 3, wr, 210) + m.corner_fans(3, ("red",), 0.35), {11: 170}, names=("palm_sunset",))
    s.line("h0", "a cocktail tipped over and spilling, in red rays", P("cocktail", 2, wr, 200) + m.rays_round(8, "red", 270, 335),
           {11: 210}, names=("cocktail",))
    s.line("h1", "a handbag swung (the malls), white sheets", P("handbag", 1, wr, 200) + m.sheets((-300, 300), "white"),
           {11: 225}, names=("handbag",))
    s.lit(83, "The build: beams weaving, red and white", busy(m.weave(RED, WHITE, 1))[:8], 4, beat=1.0)
    s.title(*s.on("h2"), line_name("h2"), ("the motel sign, its bulbs chasing", P("motel_sign", 1, rw, 210), {11: 160}, ("motel_sign",)),
            role="h2")
    s.rise(85, "Riser: twelve beams flashing faster and faster, red and white", flashes(RED, WHITE), 4.5, 0.3, 0.1, beat=0)


def _peak(s: Score) -> None:
    """Bars 87-103: THE RAINBOW. The palm and the sun in every colour in thirty beams; the chant's pictures in every
    colour; the state's name; the knot in every colour; a haze sweep when this drop draws one."""
    m, r = motion, motion.rainbow
    s.hit(87, "THE PEAK: THE MOTIF: the sun up behind the palm in every colour in a burst of thirty beams: THE RAINBOW AT LAST",
          R("palm_sunset", 1, 230) + m.radial(30, SIX, 335, 245), {6: 230}, names=("palm_sunset",))
    s.lit(87, "Rainbow: starbursts and rings, a colour an eighth", m.burst(m.RAINBOW, 0)[:12], 1.5, beat=2.5)
    s.lit(88, "Rainbow: stars taking turns in every colour", r(m.star_chase, 1)[:12], 4.25)
    s.line("k0", "a flamingo, every colour, six rays of every colour", R("flamingo", 0, 210) + m.radial(6, SIX, 335, 270),
           {11: 205}, names=("flamingo",))
    s.lit(90, "Rainbow: orbiting rings in every colour", busy(r(m.orbit, 0))[:8], 4.25)
    rays = m.radial(10, SIX, 335, 300, 18)
    s.word_line("k1", "in rainbow rays", "white", "yellow", {11: 215},
                ("a palm in every colour, ten rays", R("palm_sunset", 3, 200) + rays, {11: 170}, ("palm_sunset",)), extra=rays)
    s.lit(92, "Rainbow: a pinwheel in every colour", busy(r(m.pinwheel, 1), "twist")[:8], 4.25)
    s.line("k2", "the motel sign in every colour, its bulbs chasing, fans from the corners", R("motel_sign", 1, 210) +
           m.corner_fans(2, SIX[::2], 0.35), {11: 220}, names=("motel_sign",))
    s.lib(94, 0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning", names=("knot",))
    s.lib(95, 0, "haze:beam_sweep" if HAZE_SWEEPS[87] else "haze:fan_swing",
          "Rainbow, haze sweep: one beam swept across the room, white and cyan" if HAZE_SWEEPS[87] else "Rainbow: fans swinging, white and cyan",
          colors=("white", "cyan"))
    s.lit(96, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1))[:8], 4)
    s.pic(97, 0, "Rainbow: dancers on the floor, every colour", R("dancefloor", 2, 220) + m.corner_fans(2, SIX[1::2], 0.3), {11: 170},
          names=("dancefloor",))
    s.lib(98, 0, "geo:torus_3_7", "Rainbow: a torus knot of light turning, cyan and red", colors=("cyan", "red"))
    s.pic(99, 0, "Rainbow: the mirror ball, every colour, twelve beams", R("mirror_ball", 0, 190) + m.radial(12, SIX, 335, 250),
          {8: 200}, names=("mirror_ball",))
    s.lit(100, "Rainbow: curtains in every colour", busy(r(m.curtain, 0))[:8], 4)
    s.pic(101, 0, "Rainbow: sunglasses, every colour, fans", R("sunglasses", 1, 200) + m.corner_fans(3, SIX, 0.3), {11: 180},
          names=("sunglasses",))
    s.lib(102, 0, "geo:trefoil", "Rainbow: a trefoil knot of light turning, gold and violet", colors=("yellow", "purple"))
    s.lit(103, "Rainbow: starbursts, a colour an eighth", m.burst(m.RAINBOW, 1)[:12], 4)


def _outro(s: Score) -> None:
    """Bars 104-111, gold and white, answering the intro: THE MOTIF setting beside the knot drawing itself in;
    father and daughter, arms up; the credits; dark."""
    m = motion
    gw, wg = ("yellow", "white"), ("white", "yellow")
    s.pic(104, 0, "Outro: THE MOTIF at the end: the sun going down behind the palm, the A-Knot drawing itself in beside it, gold",
          P("palm_sunset", 2, wg, 150, x=-140) + drawn_knot(0.9, 60, 0.8, dx=150), {12: 140, 11: 120}, names=("palm_sunset", "knot"))
    s.lit(105, "Outro: the sea at sunset, gold and white", swell(GOLD, WHITE, 0), 4)
    s.pic(106, 0, "Outro: father and daughter again, arms up, the answer to the intro, gold sheets", P("parent_and_child", 2, wg, 220) +
          m.sheets((-300, 300), "yellow"), {11: 170}, names=("parent_and_child",))
    s.pic(107, 0, f"the credit: '{CREDITS[0]}' in {CREDIT_FONT}, gold, a rule of white light under it",
          roman(CREDITS[0], "yellow", 110, 190, width=300) + rules("white", -160, 240), CREDIT_MOTION, text=CREDITS[0], least=0.5)
    s.pic(109, 0, f"the title: '{CREDIT_TITLE}' in {CREDIT_FONT}, white over gold",
          roman(CREDIT_TITLE, "white", 120, 120, width=320) + rules("yellow", -130, 220), CREDIT_MOTION, text=CREDIT_TITLE, least=0.5)
    s.dark(bar(111, 0), "end")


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
    _break1(s)
    _drop1(s)
    _break2(s)
    _drop2(s)
    _haze(s)
    _build(s)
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
    """python -m shows.tracks.pensacola [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/pensacola-icons.png"))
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
