"""DAYJOB by SVDKO: a laser show scored to the song, bar by bar.

The recording and checked words are private files in music/ (dayjob.mp3 and dayjob-captions.txt).
The opening is instrumental. Speech at 14.24, 19.61 and 22.30 s repeats about 121.79 s later.
The original storyboard below describes the picture sequence and legacy page layout. The old lyric sheet
belongs to a different vocal. Default playback uses only single words pinned to the relevant picture slots.

THE GRID. 134.0 BPM, the first downbeat at 0.472 s, so bar n starts at 0.472 + 1.79104 n seconds. The kick grid
(tools.beatgrid, told ~134: it guessed 89, two thirds of it) puts the first beat at 0.024 s and the tempo at 134.002;
the analyser agrees (133.996) and starts its bars a beat later, at 0.471. That beat is right: both drops land on it.
The later club and peak returns have a distinct pickup kick one beat BEFORE bars 56 and 64.
The sub bass of drop 1 comes in at 13.01 s and the sub of drop 2 at 88.23 s, exactly on bars 7 and 49 of this grid,
and the bar before drop 2 is silent after its first beat; the outro's sub goes out on bar 71, beat 3. The beat is a
two-step (a kick on beat 4 and the "and" of 2, the clap on 1 and 3 of these bars), so the kick alone would have put
the bar line a beat early. The vocal is a rap sample at two thirds of the tempo (89.3 BPM), so its lines arrive on a
cadence of six beats (one bar of the sample), which the onsets bear out: the self-similarity of the separated voice
peaks at a lag of six beats in bars 7-15 and again in the outro.

THE SONG, as whole bars (a bass-house track built on a rap sample: the hook chopped up, one verse's opening lines):

    bars   0-3   intro: a pad; the hook sung three times, far apart (bar 1, beat 2.67; 2, 3.0; 3, 3.9)
    bars   4-6   the build: drums in, the hook chopped every three beats (4, 2.78; 5, 1.77; 6, 0.54)
    bars   7-14  DROP 1, the verse: the sub on every bar, the verse's first five lines, one each six beats
                 (7, 2.75; 9, 0.75; 10, 2.75; 12, 0.75; 13, 2.75)
    bar   15     a gap: the sub drops out for two beats
    bars  16-31  drop 1, the groove: no voice, a four-bar loop with a gap on bars 17, 21, 25, 29
    bars  32-45  drop 1, the second loop (a stab on the bar before each of 32, 36, 40, 44)
    bars  46-48  the breakdown: the sub thins out; bar 48 silent after its first beat
    bars  49-55  DROP 2, the stutter: the sub stops and starts (gaps in bars 50, 52-53, 54, 55)
    bars  56-63  drop 2, the full groove again
    bars  64-71  drop 2, the last eight: THE PEAK
    bars  72-88  the outro: no sub; the voice again, as in bars 4-15 (the hook four times from bar 71, beat 3.9,
                 then the verse's lines from 75, beat 2.75, one each six beats); the song ends at 159.4 s

THE STORY the pictures tell: a working day, clocking off, the night out, and the alarm at dawn.
  * Intro: the office at nine (the motif reads 09:00 in strip-light white), the hook a knowing look, a light bulb
    coming on, the mask of someone acting; the A-Knot drawing itself in as the clock runs down.
  * Drop 1 is clocking off: the dial flashes first, then 17:00 on the verse pickup; the verse scored literally (the
    clock for the time, a dizzy head, a turbine spinning, a crowd of people, the mask of tragedy).
  * The groove is rush hour and the cubicle: the projector's own 3D cube, a car in the traffic, the turbine again,
    the clock spinning in red rays, a pay packet, an hourglass running out.
  * The second loop is the city at night: the projector's own skyline building itself, a cocktail, the sound system,
    the clock at midnight, a dancer, the mirror ball.
  * The breakdown and drop 2's stutter are the night bus through the haze: TEN BARS (46-55) with no picture at all,
    only beams in the air (a harp sweeping, a cone breathing, a portal turning, a riser into a dark gap, then on
    the drop a windmill splits into blue planes, the haze sweep (a storm of helices), a corridor, searchlights, a corkscrew, a
    gate).
  * Drop 2 is the club: the motif at midnight with the A-Knot at its heart, a star of beams spinning, dancers, the
    A-Knot in a hexagon, the MC on the mic; from bar 64 THE RAINBOW: the motif in every colour in thirty beams, the turbine, the A-Knot.
  * The outro answers the intro: the same lines come back the morning after (the watch at six, the room still
    spinning), the sun coming up, and the alarm clock ringing at 06:00: back to the day job. Then the credits.
  * The motif: THE CLOCK, a digital readout (our own drawing: `digital_clock`). 09:00, small and white in the intro;
    17:00 in gold in sixteen beams on drop 1; spinning in red rays in the groove; 00:00 in green as the city wakes;
    00:00 round the A-Knot, violet, on drop 2; 00:00 in every colour in thirty beams at the peak; 06:00 at dawn.
  * The hook's last word comes back ten times and never the same way (`HOOK_LOOKS`): one clean copy in Futural, one
    colour, a different picture beside it each time. The verse's words come back in the outro on other words of
    the same lines, with the next step of the same picture.

WHAT SETS IT APART: an office palette (strip-light white and cyan) that warms to clock-off gold and burns down to a
red dawn; Futural, the plain sans of a time card, for every word (the other shows letter in Times or Cursive); the
motif is a seven-segment clock, and the signature family is CLOCKWORK: things that tick round like hands (a star
ticking, rays spinning like a second hand, stars of seven, eight and nine points flicking round, a target like a
clock face), on a two-step that never lands where four-to-the-floor would. Shared looks: seven A-Knot forms
(drawing itself in, in a diamond, the roundel, in a viewfinder, inside the motif, in a hexagon, in every colour),
two of the projector's own animations (the 3D cube, the skyline building itself), a seq: list (tick tock), geo:
figures (stars of seven, eight and nine points, a horizon grid, an infinity loop, a target, a trefoil, a gem),
reel: looks (curtain chase, crossing curtains, weave, gate, rails, a ring between posts, a radial star) and haze:
looks (harp sweep, breathing cone, portal, helix storm, triangle corridor, searchlights, corkscrew, ladder climb,
gateway, scanning wall). A drop gets
a haze sweep between its pictures one time in three, by a seeded roll (`haze_drops`): on this song the dice gave it
only to drop 2 at bar 49, which is all haze anyway; drops 56 and 64 rolled no.

COLOUR, a plan per section: white and cyan for the office (intro); gold and white for clocking off (drop 1); red
and gold for rush hour; green and cyan for the city at night; blue and white in the haze; violet, red and white in
the club; THE WHOLE RAINBOW only from bar 64 (PEAK); red, gold and white for the dawn; gold and white for credits.

CREDITS: SVDKO, two bars, then the title, two bars, over the outro's last bars.

Where the words go was measured on the song: the voice separated from the loop (librosa's nearest-neighbour filter),
its onsets matched by template (the intro's hooks recur, a sample unchanged, 68 bars later in the outro), and the
verse's lines found on the six-beat cadence of the sample. The page has no section headers: its first six lines are
the hook (sung in the intro), the next five the verse lines this edit sings (and sings again in the outro); the
rest of the page is not in this edit. `.venv/bin/python -m shows.tracks.dayjob --slots --no-words` prints where each
line lands without printing it.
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
from ..lyrics import Slot, matches_page, parse_lyrics, pin_captions
from ..motion import (BLUE, CYAN, GOLD, GREEN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "DAYJOB"
ARTIST = "SVDKO"
CREDITS = ("SVDKO",)
AUDIO = "music/dayjob.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "dayjob-captions.txt"
WRONG_PAGE = "9bff76fb8c3702221e202b63ffb46975660ae852ea120a6aa0a01f0889b98501"
DURATION = 159.403

BPM = 134.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.472                     # the first downbeat (a beat after the kick grid's first beat at 0.024 s)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: nine o'clock"), (4, "the build: the clock runs down"), (7, "DROP 1: clocking off"),
    (15, "gap"), (16, "drop 1: rush hour"), (32, "drop 1: the city at night"), (46, "the haze: the night bus"),
    (49, "DROP 2 in the haze: the stutter"), (56, "DROP 2: the club"), (64, "DROP 2: RAINBOW"),
    (72, "outro: dawn"), (84, "credits")]
DROPS = (7, 49, 56, 64)                      # the hits a drop lands on out of the dark
PEAK = 64                                    # the rainbow waits for this bar
HAZE_BARS = (46, 56)                         # the breakdown and the stutter, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 0.72
DROP_BEAT = {7: 0, 49: 0, 56: -1, 64: -1}    # the repeated bass pickup precedes the clap
WORD = TITLE                                 # the title, our own word
OWN_WORDS = (WORD,)                          # plus CREDITS
FONT = "Futural"                             # every word of the page: the plain sans of a time card
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((7, 46), (56, 72))                 # bars where every still picture turns like a coin (see `steady`)
COIN = 165                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.7           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 112                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
# This page needs none; the guard is here so a different page cannot put one up.
BLOCKED: set[str] = set()

# Where the voice is, measured on the song: (bar, beat, beats sung, the page's line) of each phrase. The page has no
# headers: lines 0-5 are the hook, 6-10 the verse lines this edit sings; the outro sings both again.
PHRASES = {
    "h": [(1, 2.67, 3.0, 0), (2, 3.0, 3.0, 1), (3, 3.9, 2.5, 2), (4, 2.78, 2.5, 3), (5, 1.77, 2.5, 4), (6, 0.54, 2.5, 5)],
    "v": [(7, 2.75, 5.0, 6), (9, 0.75, 5.0, 7), (10, 2.75, 5.0, 8), (12, 0.75, 5.0, 9), (13, 2.75, 5.0, 10)],
    "r": [(71, 3.9, 2.5, 0), (72, 2.78, 2.5, 1), (73, 1.77, 2.5, 2), (74, 0.54, 2.5, 3)],
    "w": [(75, 2.75, 5.0, 6), (77, 0.75, 5.0, 7), (78, 2.75, 5.0, 8), (80, 0.75, 5.0, 9), (81, 2.75, 5.0, 10)],
}
HOOK = -1                                    # which word of the hook goes up (its last)
VERSE = (-1, 2, 1, 8, 5)                     # which word of each verse line goes up the first time
AGAIN = (3, 2, 1, 8, 5)                      # and in the outro, the morning after


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1: the city at night' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """Private bar-pinned words at music/dayjob-captions.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Use checked bar pins by default. An explicit replacement page uses the original line layout."""
    if lyrics is not None and matches_page(lyrics, WRONG_PAGE):
        raise ValueError("This lyric sheet belongs to a different recording. Omit --lyrics to use checked captions.")
    sections, pinned = parse_lyrics(lyrics or "", tags={})
    page = [] if pinned else [line.text for _, lines in sections for line in lines if line.text]
    out, notes = [], []
    for letter, phrases in PHRASES.items():
        for k, (n, beat, beats, index) in enumerate(phrases):
            slot = Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{letter}{k}")
            if index < len(page):
                slot.text, slot.yours = page[index], True
            elif page:
                notes.append(f"{slot.role}: the page has no line {index + 1} (pictures only)")
            out.append(slot)
    if lyrics is None or pinned:
        return out, pin_captions(out, lyrics_source() if lyrics is None else lyrics)
    return out, notes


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

_arc, _all = icons.arc, icons.arrange

# a seven-segment digit as strokes through its corners: TL TR ML MR BL BR (x -1/1, y 1/0/-1)
_SEG = {"TL": (-1, 1), "TR": (1, 1), "ML": (-1, 0), "MR": (1, 0), "BL": (-1, -1), "BR": (1, -1)}
_DIGIT = {"0": ("TL TR BR BL TL",), "1": ("TR BR",), "2": ("TL TR MR ML BL BR",), "3": ("TL TR BR BL", "ML MR"),
          "4": ("TL ML MR", "TR BR"), "5": ("TR TL ML MR BR BL",), "6": ("TR TL BL BR MR ML",), "7": ("TL TR BR",),
          "8": ("TL TR BR BL TL", "ML MR"), "9": ("BL BR TR TL ML MR",)}
_TIMES = ("0900", "1700", "0000", "0600")


def digital_clock(k: int = 0) -> list:
    """A digital clock, its readout in seven-segment digits inside the case: 0 reads 09:00, 1 17:00, 2 00:00,
    3 06:00 (the working day, clocking off, midnight, dawn)."""
    out = [(1, [[-100, -50], [100, -50], [100, 50], [-100, 50], [-100, -50]])]
    for d, cx in zip(_TIMES[k % 4], (-72, -30, 30, 72)):
        for path in _DIGIT[d]:
            out.append((0, [[cx + 14 * _SEG[c][0], 30 * _SEG[c][1]] for c in path.split()]))
    out += [(0, [[0, 14], [0, 18]]), (0, [[0, -18], [0, -14]])]
    return out


def alarm_clock(k: int = 0) -> list:
    """A twin-bell alarm clock on its feet, the hands at seven: 0 quiet, 1 ringing (the hammer between the bells,
    the case shaking, ring marks either side)."""
    tilt = (0, 8)[k % 2]
    face = _arc(0, -6, 64, 64, 90, 450, 14)
    bells = [(1, _arc(-46, 62, 26, 18, 0, 180, 5)), (1, _arc(46, 62, 26, 18, 0, 180, 5))]
    hands = [(1, [[0, 42], [0, -6], [-22, -44]])]          # seven o'clock: the minute hand up, the hour hand down-left
    feet = [(0, [[-40, -56], [-56, -90]]), (0, [[40, -56], [56, -90]])]
    out = [(0, face)] + bells + hands + feet
    if k % 2:
        out += [(1, [[0, 58], [0, 86]])]
        out += [(0, [[sx * 92, y], [sx * 104, y + 12]]) for sx in (-1, 1) for y in (40, 0)]
    return [(role, [[x * math.cos(math.radians(tilt)) - y * math.sin(math.radians(tilt)),
                     x * math.sin(math.radians(tilt)) + y * math.cos(math.radians(tilt))] for x, y in s]) for role, s in out]


def turbine(k: int = 0) -> list:
    """A turbine wheel in its housing: six curved blades round a hub, a sixth of a turn further each step (it
    spins); the housing's outlet to one side."""
    turn = 30 * (k % 2)
    out = [(0, _arc(0, 0, 92, 92, 0, 330, 14) + [[100, -46], [100, -92]]), (1, _arc(0, 0, 18, 18, 0, 360, 6))]
    for i in range(6):
        a = math.radians(turn + 60 * i)
        blade = [[18 * math.cos(a), 18 * math.sin(a)], [52 * math.cos(a + 0.35), 52 * math.sin(a + 0.35)],
                 [76 * math.cos(a + 0.85), 76 * math.sin(a + 0.85)]]
        out.append((1, blade))
    return out


def microphone(k: int = 0) -> list:
    """A microphone on a stand: 0 standing, 1 tipped towards the singer with rings of sound coming off it."""
    lean = (0, 18)[k % 2]
    head = _arc(0, 58, 26, 34, 0, 360, 10)
    grille = [[-24, 58], [24, 58]]
    body = [[-14, 26], [-8, -14], [8, -14], [14, 26]]
    out = [(0, head), (1, grille), (0, body), (1, [[0, -14], [0, -86]]), (1, [[-40, -90], [40, -90]])]
    if k % 2:
        out += [(1, _arc(0, 58, r, r, 20, 160, 5)) for r in (52, 74)]
    c, s, f = math.cos(math.radians(lean)), math.sin(math.radians(lean)), (1.0, 0.82)[k % 2]
    return [(role, [[f * (x * c - (y + 86) * s), f * (x * s + (y + 86) * c - 86)] for x, y in st]) for role, st in out]


def lightbulb(k: int = 0) -> list:
    """A light bulb: 0 off (the filament dark), 1 on (the filament lit and rays round it): an idea."""
    glass = _arc(0, 16, 56, 56, -55, 235, 14)
    base = [(0, [[-32, -30], [-24, -52], [24, -52], [32, -30]]), (0, [[-24, -64], [24, -64]]), (0, [[-14, -78], [14, -78]])]
    out = [(0, glass)] + base + [(1, [[-14, -16], [-10, 24], [0, 10], [10, 24], [14, -16]])]
    if k % 2:
        out += [(1, [[68 * math.cos(math.radians(a)), 16 + 68 * math.sin(math.radians(a))],
                     [84 * math.cos(math.radians(a)), 16 + 84 * math.sin(math.radians(a))]]) for a in (0, 40, 90, 140, 180)]
    return out


PICTURES = {
    "digital_clock": icons.Icon(digital_clock, 4, {6: 150}, "a digital clock: 09:00, 17:00, 00:00, 06:00; spin it"),
    "alarm_clock": icons.Icon(alarm_clock, 2, {11: 200}, "a twin-bell alarm clock, quiet, then ringing and shaking; a hard warp"),
    "turbine": icons.Icon(turbine, 2, {6: 220}, "a turbine wheel, its blades a sixth further round each step; spin it fast"),
    "microphone": icons.Icon(microphone, 2, {11: 150}, "a microphone on its stand, then tipped to the singer with rings of sound"),
    "lightbulb": icons.Icon(lightbulb, 2, {5: 110}, "a light bulb, off, then on with rays: an idea; a pulse"),
}
icons.add(PICTURES, {"digital_clock": (3, {"time", "geometry", "party"}), "alarm_clock": (3, {"time", "story"}),
                     "turbine": (4, {"machine", "geometry"}), "microphone": (3, {"music", "party", "story"}),
                     "lightbulb": (2, {"story", "calm"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def haze_drops(slug: str = "dayjob") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
SWEEPS = {7: ("haze:beam_sweep", ("yellow", "white")), 49: ("haze:helix_storm", ("blue", "white")),
          56: ("haze:scissor_planes", ("purple", "red", "white")), 64: ("haze:fan_swing", SIX[:3])}

# The night bus through the haze, bars 46-55: (bar, beat, look, what it does, its colours, beats). No picture.
HAZE_SECTION = (
    (46, 0, "haze:harp_sweep", "a harp of beams sweeping side to side", ("blue", "cyan"), 4),
    (47, 0, "haze:breathing_cone", "a cone of light breathing", ("blue", "white"), 3),
    (47, 1.5, "haze:portal", "a portal turning, the bar falling silent", ("white", "blue"), 3),
    (49, 3, "haze:helix_storm", "THE HAZE SWEEP: a storm of helices, the stutter", ("blue", "white"), 5),
    (51, 0, "haze:triangle_corridor", "a corridor of light swinging", ("blue", "white", "cyan"), 4),
    (52, 0, "haze:searchlights", "searchlights crossing through the gap", ("white", "cyan"), 4),
    (53, 0, "haze:corkscrew", "a corkscrew of beams", ("cyan", "white"), 4),
    (54, 0, "reel:gate", "a gateway of beams", None, 4),
)


def tint(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """A library look in this song's colours: its colours, in the order they first appear, become `colors`."""
    seen: list[int] = []
    for p in points:
        if p[2] and p[2] not in seen:
            seen.append(p[2])
    swap = {c: art.COLORS[colors[i % len(colors)]] for i, c in enumerate(seen)}
    return [[p[0], p[1], swap.get(p[2], 0), *p[3:]] for p in points]


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def word(text: str, color: str, budget: int, height: float = 170, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, in one colour, with whatever points there is room for."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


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
        self.hooks = 0                       # how many times the hook's word has been up

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int) -> str | None:
        """Word n of the line sung at `role`, clean, or None (no lyrics page, or a word that stays off the wall)."""
        return key_word(self.said(role), 0 if self.slots[role].kind == "caption" else n)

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
        prog:, reel: lists) only if it can be sent in time, a drawn frame (logo:, geo:, haze:) through `pic`, so it
        is thinned to the room like any picture, and recoloured into `colors` if given (`tint`). The cue carries the
        look's id as `look` (its own motion is left alone by `steady`)."""
        from .. import library  # imported here: the library imports every song, this one too
        step = next(st for st in library.LIBRARY[look_id].steps(grid=G, beats=beats, text=text) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, tint(step.points, colors) if colors else step.points, step.motion)
        else:
            beat = round(beat, 1)
            at = bar(n, beat)
            scenes, last = step.scenes, self.last(at)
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

    def lit(self, n: float, label: str, specs, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not. specs:
        a beam pattern (motion's), or the id of a library look (a seq: or prog: list)."""
        beat = round(beat, 1)                # a list starts on a tenth of a beat, where the grid's steps fall
        if isinstance(specs, str):
            return self.look(n, beat, specs, label, beats)
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def after(self, n: float, label: str, specs, beats: float = 5, beat: float = 3) -> show.Cue | None:
        """Beams under the end of a picture bar: from beat 4 of bar n (a list needs three beats after a frame)."""
        return self.lit(n, label, specs, beats, beat=beat)

    def between(self, n: float, label: str, specs, label2: str | None = None, specs2=None, then: float = 1.5,
                sweep: tuple | None = None) -> None:
        """The five beats between two pictures two bars apart (on bars n and n + 2): one list from beat 4 of bar n,
        and the configuration changing again on beat `then` of bar n + 1 (the second pattern, or the first one
        mirrored and turned round). sweep: (haze look id, colours) to put a haze sweep, a drawn frame of a few long
        lines, in place of the second list (the drops that `haze_drops` picks)."""
        self.lit(n, label, specs, 1 + then, beat=3)
        if sweep:
            self.look(n + 1, then, sweep[0], "A haze sweep between the pictures", 4 - then, colors=sweep[1])
            return
        if specs2 is None:
            half = len(specs) // 2
            label2, specs2 = f"{label}, mirrored", motion.also(specs[half:] + specs[:half], vflip=150)
        self.lit(n + 1, label2, specs2, 4 - then, beat=then)

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes, beat = G.riser(lit, beats, start, end), round(beat, 1)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP + 0.05:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, steps: list[tuple], beats: float) -> None:
        """Load the clockwork in darkness, then switch on at the kick. Keep the rap on its own grid."""
        at = bar(n, DROP_BEAT[n])
        self.dark(at - (1.06 if n == 7 else 1.16), f"Blackout before bar {n}")
        scenes = G.fit(steps, beats)
        self._add(show.program(at, label, scenes), scenes=scenes)

    def say(self, role: str, index: int, what: str, treat, fallback) -> show.Cue | None:
        """Word `index` of the line sung at `role`, on its measured onset, dressed by `treat(word, room)` ->
        (points, motion, how, names); or, with no lyrics page (or a word that stays off the wall), the `fallback`:
        (label, points, motion, names), the picture alone."""
        n, beat = self.onset(role)
        said = self.key(role, index)
        dressed_ = treat(said, self.room(bar(n, beat) - SLACK)) if said else None
        if dressed_:
            points, motion_, how, names = dressed_
            return self.pic(n, beat, f"{what}: the line's word ({FONT}) {how}", points, motion_, role=role, text=said, names=names)
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


# The hook's word, up to ten times, never the same: (colour, picture, its step, colours, size, x, y, word y, motion, how)
HOOK_LOOKS = (
    ("white", "eye", 0, ("cyan", "white"), 80, 0, 180, -60, {11: 150}, "white under a knowing eye"),
    ("cyan", "lightbulb", 0, ("white", "cyan"), 80, 0, 180, -60, {11: 160}, "cyan under a light bulb, still off"),
    ("white", "mask", 0, ("cyan", "white"), 80, 0, 185, -60, {11: 170}, "white under the mask of someone acting"),
    ("cyan", "eyes", 1, ("white", "cyan"), 70, 0, 190, -60, {11: 210}, "cyan under two eyes looking away"),
    ("white", "lightbulb", 1, ("yellow", "white"), 80, 0, 180, -60, {11: 225}, "white under the light bulb coming on"),
    ("yellow", "knot", 0, ("white",), 0, 0, 0, -150, {11: 240}, "gold under the A-Knot drawing itself in"),
    ("red", "sun", 0, ("yellow", "red"), 70, 0, 190, -60, {11: 150}, "red under the sun coming up"),
    ("yellow", "eye", 2, ("red", "yellow"), 80, 0, 180, -60, {11: 160}, "gold under an eye, narrowed, the morning after"),
    ("white", "lightbulb", 1, ("red", "yellow"), 80, 0, 180, -60, {11: 170}, "white under the light bulb, still burning"),
    ("yellow", "mask", 1, ("white", "red"), 80, 0, 185, -60, {11: 180}, "gold under the mask, turned"),
)

# The verse: (picture, step, colours, size, motion, what) the first time; and in the outro, the morning after.
VERSE_PICS = (
    ("digital_clock", 1, ("yellow", "white"), "THE MOTIF: the clock hits 17:00, about that time"),
    ("dizzy", 0, ("white", "yellow"), "a dizzy head"),
    ("turbine", 0, ("yellow", "white"), "a turbine spinning"),
    ("people", 1, ("yellow", "white"), "the people, waving"),
    ("mask", 0, ("white", "yellow"), "the mask of tragedy"),
)
AGAIN_PICS = (
    ("wristwatch", 3, ("red", "white"), "the wristwatch at six in the morning"),
    ("dizzy", 2, ("yellow", "red"), "the room still spinning"),
    ("turbine", 1, ("red", "yellow"), "the turbine spinning down"),
    ("people", 2, ("white", "red"), "the people, arms up still"),
    ("mask", 1, ("red", "white"), "the mask turned to laughter"),
)


def hook_picture(k: int) -> list[list[int]]:
    """The picture beside the hook's word, treatment k."""
    colour, name, step, colours, size, x, y, *_ = HOOK_LOOKS[k]
    if name == "knot":
        return brand.knot_partial(0.6, colours[0])[:60]
    return P(name, step, colours, size, x=x, y=y)


def hooked(k: int):
    """Treatment k of the hook's word: a function (word, room) -> (points, motion, how, names). The word is one
    clean copy in the show's font in one colour, under its picture."""
    colour, name, _, _, _, _, _, wy, motion_, how = HOOK_LOOKS[k]

    def treat(said: str, room: int):
        pic = hook_picture(k)
        if name == "knot":
            pic = art.shift(brand.knot("white", size=260, budget=40), dy=120)
        need = motion.cost(said, FONT)
        if room - len(pic) < need:
            return None
        letters = word(said, colour, min(room - len(pic), 100), 150, 300, y=wy)
        return letters + pic, motion_, how, (name,)
    return treat


def versed(name: str, step: int, colours: tuple, colour: str, how: str, motion_: dict, size: float = 90):
    """A verse line's word under (or beside) its picture: one clean copy, one colour."""
    def treat(said: str, room: int):
        pic = P(name, step, colours, size, y=170)
        need = motion.cost(said, FONT)
        if room - len(pic) < need:
            return None
        letters = word(said, colour, min(room - len(pic), 100), 150, 320, y=-70)
        return letters + pic, motion_, how, (name,)
    return treat


# --- the song ---------------------------------------------------------------------------------------------------

# The clock's hands after the first hook, the one with room after it (the others come three beats apart, too close
# for a second frame to be sent): (rays, colours, spin, what), a beat and a half after the hook's word lands.
TICKS = {
    "h0": (6, ("cyan", "white"), 215, "the second hand: six rays sweeping round, cyan and white"),
}


def _hook(s: Score, role: str, what: str) -> None:
    """A hook: its word under the next of HOOK_LOOKS (or, with no page, the picture alone), on its onset; then,
    for the hooks in TICKS, the clock's hands spinning a beat and a half later, until the next one."""
    k = s.hooks % len(HOOK_LOOKS)
    _, name, step, colours, size, *_rest = HOOK_LOOKS[k]
    pic = (brand.knot_partial(0.6, "yellow") if name == "knot" else P(name, step, colours, size * 2.6))
    s.say(role, HOOK, what, hooked(k), (f"{what}: {HOOK_LOOKS[k][-1].split(' under ', 1)[1]}", pic,
                                         HOOK_LOOKS[k][8], (name,)))
    s.hooks += 1
    if role in TICKS:
        rays, hue, spin, how = TICKS[role]
        n, beat = s.onset(role)
        beat = round(beat + 1.5, 1)
        s.pic(n + beat // 4, beat % 4, f"{what.split(',')[0]}, the clock's hands: {how}",
              motion.radial(rays, hue, 330, 190), {6: spin})


def _intro(s: Score) -> None:
    """Bars 0-6: the office at nine, white and cyan. The motif reads 09:00; a star ticks round like a clock hand;
    the hook's six phrases each get a picture (a knowing eye, a bulb, a mask...), with the word when there's a
    page; the A-Knot draws itself in on the last of them, into the drop."""
    s.pic(0, 1, "Intro: THE MOTIF far off: the clock at 09:00, strip-light white, in a ring of cyan rays",
          P("digital_clock", 0, ("white", "cyan"), 110) + motion.rays_round(8, "cyan", 200, 300), {6: 130, 11: 60},
          names=("digital_clock",))
    s.lit(1, "Intro: a star ticking round like a clock hand, white and cyan", "seq:tick_tock", 2.6)
    _hook(s, "h0", "Intro, the hook")
    _hook(s, "h1", "Intro, the hook")
    s.look(3, 1.25, "geo:star_7_3", "Intro: a seven-point star flicking round like the marks of a clock face", 2.6, colors=("cyan", "white"))
    _hook(s, "h2", "Intro, the hook")
    _hook(s, "h3", "Build, the hook")
    _hook(s, "h4", "Build, the hook")
    _hook(s, "h5", "Build, the hook")


def beams_after(s: Score, n: int, at: float, beats: float, label: str, specs, colours: tuple | None = None) -> None:
    """Beams after a verse line's word, `at` beats from bar n: a list, or a library look (recoloured into colours)."""
    at = round(at, 1)
    if colours:
        s.look(n + at // 4, at % 4, specs, label, beats, colors=colours)
    else:
        s.lit(n + at // 4, label, specs, beats, beat=at % 4)


def _drop1(s: Score) -> None:
    """Bars 7-15: drop 1, clocking off: gold and white. The dial opens on the downbeat; each verse line gets
    its picture (and its word) on its onset, six beats apart, beams in the three beats between."""
    m = motion
    s.hit(7, "DROP 1: clock face to spinning hands, gold and white",
          [spec(m.STAR_RING, "arcs", color=WHITE, rotate=204), spec(m.CROSS, color=GOLD, rotate=232),
           spec(m.STAR12, color=WHITE, rotate=215), spec(m.PINWHEEL, color=GOLD, rotate=227)], 1.5)
    beams = (
        ("Drop 1: an eight-point star flipping over, gold and white", "geo:star_8_3", ("yellow", "white")),
        ("Drop 1: the clock's hands: a cross clicking round, gold and white", busy(m.cross_click(GOLD, WHITE, 1))[:12]),
        ("Drop 1: curtains crossing, gold and white", "reel:cross_curtain", ("yellow", "white")),
        ("Drop 1: pinwheels, gold and white", busy(m.pinwheel(GOLD, WHITE, 1))[:12]),
        ("Drop 1: four stars chasing into the gap, gold and white", busy(m.star_chase(GOLD, WHITE, 1))[:12]),
    )
    for i in range(5):
        name, step, colours, how = VERSE_PICS[i]
        role = f"v{i}"
        s.say(role, VERSE[i], f"Drop 1, verse line {i + 1}", versed(name, step, colours, ("yellow", "cyan", "white", "red", "yellow")[i], how, {11: 150}),
              (f"Drop 1, verse line {i + 1}: {how}", P(name, step, colours, 240), {11: 150}, (name,)))
        n, beat = s.onset(role)
        beams_after(s, n, beat + 2.5, 2.75 if i == 4 else 3.5, *beams[i])   # the next picture and its word need the room
    s.look(15, 0, "logo:knot_diamond", "The gap: the A-Knot in a diamond, turning, gold", colors=("white", "yellow"))


def _groove(s: Score) -> None:
    """Bars 16-31: rush hour and the cubicle, red and gold: the projector's own 3D cube, a car in traffic, the
    turbine, the motif spinning in red rays, a pay packet, an hourglass running out; beams between every picture."""
    m = motion
    s.look(16, 0, "prog:animation_b:12", "Rush hour: the cubicle, a 3D cube turning (the projector's own)", 8)
    s.pic(18, 0, "Rush hour: a car in the traffic, the road's lines under it",
          P("race_car", 1, ("red", "yellow"), 220) + m.sheets((-280,), "yellow"), {11: 150}, names=("race_car",))
    s.between(18, "Rush hour: headlights, rails above and below, red and gold", busy(m.rails(RED, GOLD, 1))[:12],
              "Rush hour: the road ahead, a horizon grid", "geo:horizon_grid")
    s.pic(20, 0, "Rush hour: the turbine, spinning hard, red and gold", P("turbine", 1, ("red", "yellow"), 240), {6: 230},
          names=("turbine",))
    s.between(20, "Rush hour: the scissor, red and gold", busy(m.scissor(RED, GOLD, 1), "twist")[:12], then=1.0)
    s.look(22, 0, "logo:knot_roundel", "Rush hour: the A-Knot as a roundel, the year over it", colors=("white", "red"))
    s.between(22, "Rush hour: curtains chasing, red and gold", "reel:curtain_chase",
              "Rush hour: rings rushing out, gold and red", busy(m.tunnel(GOLD, RED, 1), "twist")[:12])
    s.pic(24, 0, "Rush hour: THE MOTIF spinning, 17:00, red, in gold rays",
          P("digital_clock", 1, ("red", "yellow"), 190) + m.rays_round(12, "yellow", 250, 335), {6: 220}, names=("digital_clock",))
    s.between(24, "Rush hour: the weave, red and gold", "reel:weave", "Rush hour: four stars chasing, gold and red",
              busy(m.star_chase(GOLD, RED, 1), "twist")[:12])
    s.pic(26, 0, "Rush hour: pay day, the cash coming out", P("cash", 1, ("yellow", "red"), 230), {11: 170}, names=("cash",))
    s.between(26, "Rush hour: orbits, red and gold", busy(m.orbit(RED, GOLD, 1), "twist")[:12],
              "Rush hour: an infinity loop turning", "geo:infinity")
    s.pic(28, 0, "Rush hour: an hourglass running out", P("hourglass", 1, ("yellow", "red"), 230), {7: 160}, names=("hourglass",))
    s.between(28, "Rush hour: a target, the clock face as a dartboard", "geo:target",
              "Rush hour: rings rushing out, red and gold", busy(m.tunnel(RED, GOLD, 1), "flip")[:12])
    s.pic(30, 0, "Rush hour: the wristwatch again, the hands racing", P("wristwatch", 2, ("red", "yellow"), 240), {6: 200},
          names=("wristwatch",))
    s.after(30, "Rush hour: star strobing into the city, gold and red", m.strobe(m.star_strobe(GOLD, RED, 1))[:12], 5)


def _city(s: Score) -> None:
    """Bars 32-45: the city at night, green and cyan: the projector's skyline building itself, a cocktail, the
    sound system, the motif at midnight, a dancer, the mirror ball."""
    m = motion
    s.look(32, 0, "prog:animation_b:1", "The city: the skyline building itself (the projector's own)", 8)
    s.pic(34, 0, "The city: a cocktail, a night out", P("cocktail", 0, ("green", "cyan"), 230), {11: 170}, names=("cocktail",))
    s.between(34, "The city: neon ladders, green and cyan", busy(m.ladder(GREEN, CYAN, 1))[:12], then=1.0)
    s.look(36, 0, "logo:knot_viewfinder", "The city: the A-Knot in a viewfinder, like a neon sign", colors=("cyan", "green"))
    s.between(36, "The city: curtains of light, green and cyan", busy(m.curtain(GREEN, CYAN, 1), "flip")[:12],
              "The city: gates rushing, cyan and green", busy(m.gate_rush(CYAN, GREEN, 1))[:12])
    s.pic(38, 0, "The city: the sound system throwing rings", P("speaker", 3, ("cyan", "green"), 230), {11: 180}, names=("speaker",))
    s.between(38, "The city: the iris closing, green and cyan", busy(m.iris(GREEN, CYAN, 1))[:12],
              "The city: a nine-point star of neon, turning", "geo:star_9_4")
    s.pic(40, 0, "The city: THE MOTIF at midnight, 00:00, green, in cyan beams",
          P("digital_clock", 2, ("green", "cyan"), 190) + m.radial(12, ("cyan",), 335, 250), {6: 200}, names=("digital_clock",))
    s.between(40, "The city: the weave in neon, green and white", busy(m.weave(GREEN, WHITE, 1), "flip")[:12])
    s.pic(42, 0, "The city: a dancer, out on the town", P("dancer", 3, ("cyan", "green"), 240), {11: 180}, names=("dancer",))
    s.between(42, "The city: pinwheels, cyan and green", busy(m.pinwheel(CYAN, GREEN, 0))[:12],
              "The city: a trefoil knot turning", "geo:trefoil")
    s.pic(44, 0, "The city: the mirror ball, glinting", P("mirror_ball", 1, ("white", "cyan"), 230), {6: 160}, names=("mirror_ball",))
    s.after(44, "The city: the star chase thinning into the haze", busy(m.star_chase(CYAN, GREEN, 0))[:12], 5)


def _haze(s: Score) -> None:
    """Bars 46-55: the night bus through the haze, blue and white: no picture for ten bars, only beams in the air:
    the breakdown slow, a riser into a dark gap, drop 2 landing as a windmill of white blades, the stutter."""
    for n, beat, look_id, what, hue, beats in HAZE_SECTION[:3]:
        s.look(n, beat, look_id, f"The haze: {what}", beats, colors=hue)
    s.rise(48, "Riser: four beams strobing faster and faster, blue and white",
           lambda i: spec(motion.STAR4, color=(BLUE, WHITE)[i % 2], rotate=200, zoom=200), 1.8, 0.2, 0.1, beat=0.3)
    s.hit(49, "DROP 2: white blades into crossing blue planes",
          [spec(pic, color=hue, rotate=210 + k * 6) for k, (pic, hue) in enumerate(
              ((motion.WEDGES, WHITE), (motion.FAN5, BLUE), (motion.X, CYAN),
               (motion.RAILS, WHITE), (motion.FAN5, CYAN), (motion.BLADES, BLUE)))], 2)
    for n, beat, look_id, what, hue, beats in HAZE_SECTION[3:]:
        s.look(n, beat, look_id, f"The haze, the stutter: {what}", beats, colors=hue)
    s.rise(55, "Riser: the star strobing, faster, violet and white",
           lambda i: spec(motion.STAR8, color=(VIOLET, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 3, 0.25, 0.1, beat=-1)


def knot_in_clock(colours=("purple", "white", "red")) -> list[list[int]]:
    """The motif round the A-Knot: the clock at midnight over the mark, in a ring of beams."""
    return (P("digital_clock", 2, (colours[0], colours[2]), 120, y=180) + brand.knot(colours[1], size=230, y=-90, budget=46) +
            motion.radial(12, (colours[2],), 335, 270))


def _club(s: Score) -> None:
    """Bars 56-63: drop 2 in the club, violet, red and white: the motif at midnight round the A-Knot, a flower
    clock, dancers, the A-Knot in a hexagon, the MC on the mic; a riser into the peak."""
    m = motion
    s.hit(56, "Club pickup: the dial fractures into violet and red",
          [spec(pic, group, color=hue, rotate=225) for pic, group, hue in (
              (m.SAW_RING, "arcs", WHITE), (m.CROSS, "lines", VIOLET), (m.IRIS, "arcs", RED),
              (m.SHARDS, "lines", WHITE), (m.BLADES, "lines", RED), (m.STAR12, "lines", VIOLET))], 1.5)
    s.pic(56, 2.5, "DROP 2: THE MOTIF at midnight round the A-Knot, violet and red", knot_in_clock(), {6: 190},
          names=("digital_clock", "knot"))
    s.look(56, 5, "reel:radial_star", "The club: a star of beams spinning", 4, colors=("purple", "red"))
    s.pic(58, 0, "The club: two dancers, side by side",
          P("dancer", 1, ("purple", "white"), 200, x=-150) + P("dancer", 2, ("red", "white"), 200, x=150), {11: 180}, names=("dancer",))
    s.between(58, "The club: the cross clicking round, violet and red", busy(m.cross_click(VIOLET, RED, 1))[:12],
              "The club: fans thrown, red and violet", m.fan_scan(RED, VIOLET, 1)[:8],
              sweep=SWEEPS[56] if 56 in HAZE_DROPS else None)
    s.look(60, 0, "logo:knot_hexagon", "The club: the A-Knot in a hexagon, turning", colors=("white", "purple"))
    s.between(60, "The club: petals of light, violet and white", busy(m.bloom(VIOLET, WHITE, 1))[:12])
    s.pic(62, 0, "The club: the MC on the mic, rings of sound", P("microphone", 1, ("white", "purple"), 240), {11: 170},
          names=("microphone",))
    s.rise(63, "Riser: the star strobing, faster and faster, violet and white",
           lambda i: spec(motion.STAR12, color=(VIOLET, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 3, 0.25, 0.1, beat=-1)


def _peak(s: Score) -> None:
    """Bars 64-71: THE RAINBOW: the motif in every colour in thirty beams, the turbine, the A-Knot in every colour,
    the mirror ball, the dancers; colour cuts into the outro."""
    m, r = motion, motion.rainbow
    s.hit(64, "Peak pickup: white turbine to a violet and red countdown",
          [spec(pic, group, color=hue, rotate=246) for pic, group, hue in (
              (m.PETALS, "arcs", WHITE), (m.PINWHEEL, "lines", RED), (m.SUN, "arcs", VIOLET),
              (m.STAR12, "lines", WHITE), (m.WEDGES, "lines", VIOLET), (m.SAW_RING, "arcs", RED))], 1.5)
    s.pic(64, 2.5, "THE PEAK: THE MOTIF in every colour, midnight, in thirty beams", R("digital_clock", 2, 150) + m.radial(30, SIX, 335, 240),
          {6: 220}, names=("digital_clock",))
    s.lit(64, "Rainbow: four stars chasing in every colour", busy(r(m.star_chase, 1), "twist")[:12], 3, beat=5.3)
    s.pic(66, 0, "Rainbow: the turbine in every colour, spinning", R("turbine", 0, 260), {6: 235}, names=("turbine",))
    s.between(66, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12],
              "Rainbow: a gem of light turning", "geo:gem", sweep=SWEEPS[64] if 64 in HAZE_DROPS else None)
    s.look(68, 0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.between(68, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1), "twist")[:12],
              "Rainbow: colour cuts", m.burst(RAINBOW, 1)[:8], then=1.0)
    s.pic(70, 0, "Rainbow: the mirror ball in every colour, the room dancing", R("mirror_ball", 1, 220, y=60) + R("dancefloor", 1, 110, y=-200),
          {6: 180}, names=("mirror_ball", "dancefloor"))
    s.lit(70, "Rainbow: starbursts strobing to the last beat", m.strobe(m.burst(RAINBOW, 2))[:12], 4.9, beat=3)


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _outro(s: Score) -> None:
    """Bars 71-88: dawn, red, gold and white. The hook four times, then the verse again on other words of the same
    lines with the next step of each picture; the alarm clock rings at 06:00 (the motif answers the intro's
    09:00); the credits, gold and white, each two bars in fans of beams; dark before the song runs out."""
    m = motion
    for k in range(4):
        _hook(s, f"r{k}", "Outro, the hook")
    s.look(74, 3.5, "haze:ladder_climb", "Dawn: a ladder of light climbing, red and gold", 3.25, colors=("red", "yellow"))
    beams = (
        ("Dawn: a gateway of light opening, red and gold", "haze:gateway", ("red", "yellow")),
        ("Dawn: a ceiling and a floor of light", "reel:rails"),
        ("Dawn: a wall of light scanning the morning", "haze:scanning_wall", ("yellow", "red")),
        ("Dawn: a ring between posts of light", "reel:ring_and_posts"),
        ("Dawn: the sun's rays turning, gold and red", busy(m.orbit(GOLD, RED, 0))[:8]),
    )
    for i in range(5):
        name, step, colours, how = AGAIN_PICS[i]
        role = f"w{i}"
        s.say(role, AGAIN[i], f"Outro, verse line {i + 1} again", versed(name, step, colours, ("red", "yellow", "white", "yellow", "red")[i], how, {11: 160}),
              (f"Outro, verse line {i + 1} again: {how}", P(name, step, colours, 240), {11: 160}, (name,)))
        n, beat = s.onset(role)
        beams_after(s, n, beat + 2.5, 3.5, *beams[i])
    s.pic(83, 0, "Dawn: the alarm clock rings, and THE MOTIF reads 06:00: back to the day job",
          P("alarm_clock", 1, ("red", "yellow"), 150, x=-150, y=-20) + P("digital_clock", 3, ("yellow", "red"), 90, x=170, y=-20) +
          m.sheets((-250,), "red"), {11: 200}, names=("alarm_clock", "digital_clock"))
    s.pic(84, 0, f"Credit: '{CREDITS[0]}', gold and white, in fans of beams ({FONT})",
          word(CREDITS[0], "yellow", CREDIT_BUDGET, 130, 330, y=225) + credit_fans(("yellow", "white")),
          CREDIT_MOTION, text=CREDITS[0], least=0.5)
    s.pic(86, 0, f"The title: '{WORD}', white over a red dawn, in fans of beams ({FONT})",
          word(WORD, "white", CREDIT_BUDGET, 120, 330, y=210) + credit_fans(("red", "yellow")),
          CREDIT_MOTION, text=WORD, least=0.5)
    s.dark(bar(88), "end")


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


SCORE = (_intro, _drop1, _groove, _city, _haze, _club, _peak, _outro)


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
        print(sheet(arg or "previews/dayjob-icons.png"))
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
