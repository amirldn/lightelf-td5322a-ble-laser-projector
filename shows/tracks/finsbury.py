"""Finsbury by Harris Thomas and Cave.din: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/finsbury.mp3, which git ignores), and neither are its words (a pasted
lyrics page at music/finsbury-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 160.0 BPM, the first downbeat at 0.014 s, so bar n starts at 0.014 + 1.5 n seconds. The kick grid
(tools.beatgrid, told ~160) gives 160.002 BPM and a first beat at 0.014 s, and the analyser agrees (160.003, bar 0 at
0.014 s, its downbeat score highest on that beat by a clear margin). The tempo is the real one, not a double: the kick
sits on every beat and the bars are a garage-speed four to the floor. The bar lines are checked on the song: the bass of
drop 1 comes in on bar 20 (30.0 s), the stab that opens drop 2 is bar 47 (70.5 s) with bar 48 cut out under the
voice, the bar before drop 3 (bar 75) is nearly silent and the bass is back on bar 76 (114.0 s), and the track stops
dead on bar 91 (136.5 s).

THE SONG, as whole bars (UK garage at 160: a sung chorus naming a girl in every city, a verse, a refrain):

    bars   0-3   intro: a pad, the voice far off
    bars   4-11  the chorus, one line a bar (the voice lands on beat 1 of each bar, its pickup on the "and" of 4)
    bars  12-19  the bridge, one line a bar, the drums building
    bars  20-27  DROP 1: the refrain, twice, a line every four bars
    bars  28-43  drop 1, the verse: a line a bar, the short ones two to a bar from bar 36
    bars  44-46  the break: the bass out
    bars  47-51  DROP 2: a stab, a bar cut out under the refrain (48), the groove back on 49
    bars  52-59  drop 2: the chorus again
    bars  60-67  drop 2: the second verse, a line a bar
    bars  68-75  the wind-down: the voice gone, the drums thinning to a near-silent bar 75
    bars  76-90  DROP 3, THE PEAK: the refrain and the chorus's last lines, then the groove to the end
    bar   91     the song stops

Where the words go was measured on the song: the voice separated from the loop (a nearest-neighbour filter on the mid
channel, minus the side channel, the voice band's energy per sixteenth folded over each section) rises on the "and" of
1 and peaks on beat 1 in every sung section, so each line is placed on beat 0.75 of its bar. The sections were matched
by the voice's chroma bar against bar: the refrain's bars (21, 25, 49, 77, 81) match each other at 0.8-0.93, the
chorus's third and seventh lines (bars 6 and 10) come back at bars 78 and 82, and the verse repeats on a four-bar
cycle (28, 32, 36, 40). The second chorus and second verse (52-67) are under a full drop, where the voice is masked:
they are placed by the page's order and the same one-line-a-bar flow, so they are good to about a beat.
`.venv/bin/python -m shows.tracks.finsbury --slots --no-words` prints where each line lands without printing it.

THE STORY the pictures tell: a man with a girl in every city of Europe, flying from one to the next, and the one girl he
wants is at home in Finsbury and isn't interested.
  * Intro: THE MOTIF far off, a globe, white, in a ring of cyan rays; a galaxy spinning up; the A-Knot drawing itself
    in; an airport beacon turning.
  * The chorus is the tour, one city a bar, each the thing it names: the leaning tower (Pisa), sleep, a
    handbag (fashion), the jet, the sun over a palm (an island), lips, the clock tower (Finsbury, at home), a heart that
    cracks.
  * The bridge is the city at home, red and white: a speech bubble, a pin for the meeting place, an arrow, a sealed letter, the
    clock tower, a house, the jet taking off.
  * Drop 1 is the flight: THE MOTIF with its flight path round it in sixteen gold beams; the refrain's word under the
    jet turning back, then over the house; birds wheeling; the A-Knot in a halo; the haze sweep (this drop's roll);
    a torus like the globe's meridians and a spirograph of flight paths.
  * The verse is the phone at night, violet and cyan: the phone, a record, a letter, cash, headphones, the jet
    climbing, the Eiffel Tower beside a Greek temple (two holidays), the projector's own WORLD MAP for the trip, a
    ballerina, sunglasses, the speaker, round-and-round arrows on the way back; the A-Knot as a badge.
  * The break and drop 2, green: a spiral breathing, a riser, THE MOTIF beside the A-Knot in a ring of green rays, a
    suitcase picked up for the refrain, scissors and a tunnel, the A-Knot in a target.
  * The second chorus is the tour again in the heat (cyan, gold, red), every picture a step on: the tower leaning
    further, the Zs of sleep, the bag swung, the suitcase, the sun turning, the lips puckered, the clock tower ringing,
    the heart falling in two.
  * The second verse is Spain, red and gold: photos fanned out (the past), the projector's own PARROT flying, a pin on Spain's capital, a handshake, a beating heart, a couple twirling, the jet flying away.
  * The wind-down is the night flight through the haze: EIGHT BARS (68-75) with no picture, only beams in the air (an
    airport beacon, a sheet of light sweeping, a liquid sky, contrails twisting, a vortex, a riser into the dark).
  * Drop 3 is THE RAINBOW: the globe with a heart pinned on home in thirty beams of every colour; the jet landing;
    the A-Knot in every colour; the handbag, the couple, the house with a heart, and the clock tower with the heart
    pinned to it as the song names Finsbury: the end answers the intro (the globe far off is now home, close up).
    The heart falls in two on the last line, then the credits.
  * The motif: THE GLOBE (our own drawing: `globe`). Small and white in the intro; with its flight path in sixteen gold
    beams on drop 1; beside the A-Knot in green rays on drop 2; with a heart pinned to it in thirty rainbow beams on
    drop 3.
  * The refrain's word comes back seven times and never the same way (`BACK_LOOKS`): one clean copy in the show's
    hand, one colour, under a different picture each time (the jet taking off, turning round, the house, arrows going
    round, the suitcase, the jet landing, the house with a heart).

WHAT SETS IT APART: a holiday palette (Mediterranean blue and cyan, the home city's red, flight gold, the phone's violet, Spain's
red and gold); words in Script, a postcard hand (sentence case, one colour, the plain font only for words too dear for
it); the motif is a globe, and the signature family is ROUTES: orbits, loops and arcs like flight paths round a globe
(geo: torus, atom, lissajous loops, spirographs; seq: galaxy, flock of birds, lighthouse beacon). Shared looks: five
A-Knot forms (drawing itself in, in a halo, beside the motif, as a badge, in a target, in every colour), two of the
projector's own animations (the world map, the parrot), seq:, geo:, reel: and haze: looks none of the last songs leaned
on. A drop gets a haze sweep between its pictures one time in three, by a seeded roll (`haze_drops`): this song's dice
gave it to drop 1 only.

COLOUR, a plan per section: white and cyan (intro); blue, cyan and gold (the chorus, the Mediterranean); red and white
(the city at home); gold and white (the flight); violet, cyan and white; green, white and cyan (drop 2); cyan, gold and
red (the chorus in the heat); red and gold (Spain); blue and white (the night flight); THE WHOLE RAINBOW only from bar
76 (PEAK); gold and white for the credits.

CREDITS: HARRIS THOMAS, two bars, CAVE.DIN, two bars, then the title, two bars, over the last bars of the peak; dark
as the song stops.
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
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Finsbury"
ARTIST = "Harris Thomas, Cave.din"
CREDITS = ("HARRIS THOMAS", "CAVE.DIN")
AUDIO = "music/finsbury.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "finsbury-lyrics.txt"
DURATION = 141.0

BPM = 160.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.014                     # the first downbeat (the kick grid's first beat)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: departures"), (4, "the chorus: a girl in every city"), (12, "the bridge: the city at home"),
    (20, "DROP 1: the flight"), (28, "drop 1: the phone at night"), (44, "the break"), (47, "DROP 2: the A-Knot"),
    (52, "drop 2: the chorus in the heat"), (60, "drop 2: Spain"), (68, "the haze: the night flight"),
    (76, "DROP 3: RAINBOW, home"), (85, "credits")]
DROPS = (20, 47, 76)                         # the hits a drop lands on out of the dark
DROP_BEATS = {76: 2.0}                       # the peak's low kick enters on beat three of bar 76
PEAK = 76                                    # the rainbow waits for this bar
END = 91                                     # the song stops here
HAZE_BARS = (68, 76)                         # the wind-down, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 0.72
DROP_DARK_BEATS = 3                          # leave time to change mode before the Program impact
WORD = "FINSBURY"                            # the title, our own word
OWN_WORDS = (WORD,)                          # plus CREDITS
FONT = "Script"                              # every word of the page: a postcard hand, one colour, sentence case
PLAIN = "Futural"                            # for a word too dear for the hand, two-letter words and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((20, 44), (47, 68), (76, 85))      # bars where every still picture turns like a coin (see `steady`)
COIN = 165                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops (at the least)
WORD_Y = -100                                # where a line's word sits (its middle), under its picture
WORD_CLEAR = 30                              # how far under a word the beams beneath it stop
E_WALL = motion.E                            # the edge of the wall the beams come from
WORD_FANS = 230                              # how hard a line's frame sways: its word and the fans of beams round it
SPIN = 190                                   # how fast a line's picture spins in its ring of rays
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.7           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 112                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here):
# a drug, a swear, a coarse word. The show never picks them; the guard is here so a different page cannot either.
BLOCKED: set[str] = {"e5d14b9f", "e42b93cc", "091e87c7"}

# Where the voice is, measured on the song: (bar, beat, beats sung, the page's line) of each line. The page has no
# headers: lines 0-7 the chorus, 8-15 the bridge, 16-17 the refrain, 18-36 the verse, 37 the refrain, 38-45 the chorus
# again, 46-53 the second verse, 54-57 the chorus's lines in drop 3 (the refrain sung between them is in brackets on
# the page, an ad-lib the parser drops: those two lines take the refrain's line 16, the same words).
PHRASES = {
    "a": [(n, 0.75, 3.0, i) for i, n in enumerate(range(4, 12))],
    "b": [(n, 0.75, 3.0, 8 + i) for i, n in enumerate(range(12, 20))],
    "c": [(20, 0.75, 6.0, 16), (24, 0.75, 6.0, 17)],
    "d": [(n, 0.75, 3.0, 18 + i) for i, n in enumerate(range(28, 36))] + [
        (36, 0.75, 1.75, 26), (36, 2.75, 1.75, 27), (37, 0.75, 3.0, 28), (38, 0.75, 3.0, 29), (39, 0.75, 3.0, 30),
        (40, 0.75, 1.75, 31), (40, 2.75, 1.75, 32), (41, 0.75, 1.75, 33), (41, 2.75, 1.75, 34), (42, 0.75, 3.0, 35),
        (43, 0.75, 3.0, 36)],
    "r": [(48, 0.75, 6.0, 37)],
    "x": [(n, 0.75, 3.0, 38 + i) for i, n in enumerate(range(52, 60))],
    "e": [(n, 0.75, 3.0, 46 + i) for i, n in enumerate(range(60, 68))],
    "f": [(76, 0.75, 6.0, 16), (78, 0.75, 3.0, 54), (79, 0.75, 3.0, 55), (80, 0.75, 6.0, 16), (82, 0.75, 3.0, 56),
          (83, 0.75, 3.0, 57)],
}
# Lines that get no frame of their own, and what scores them instead (a test holds this list to these reasons).
COVERED = {
    "b7": "the dark before drop 1 (the bridge's last line repeats the one before)",
    "d8": "the projector's own world map (the journey)", "d9": "the projector's own world map (a word kept off the wall)",
    "d10": "the projector's own world map", "d13": "beams", "d14": "beams", "d15": "beams",
    "d16": "beams", "e1": "the projector's own parrot (flying)",
    "e2": "the projector's own parrot (a line with a swear in it)",
    "f0": "drop 3's hit: the globe with a heart pinned on home, in thirty rainbow beams",
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1: the phone at night' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """The pasted lyrics page at music/finsbury-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: a0-a7 the chorus,
    b0-b7 the bridge, c0-c1 the refrain, d0-d18 the verse, r0 the refrain in drop 2, x0-x7 the chorus again, e0-e7
    the second verse, f0-f5 drop 3. The page's lines are taken by their place on the page (it has no headers).
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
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


def globe(k: int = 0) -> list:
    """A globe: its rim, the equator, two tropics and two meridians, a twelfth of a turn further round each step
    (it spins); 1 with a map pin on it, 2 with a flight path looping round it, 3 with a heart pinned to it."""
    turn = 30 * (k % 4)
    out = [(0, _arc(0, 0, 90, 90, 0, 360, 12)), (1, _arc(0, 0, 90, 16, 180, 360, 6))]
    if k % 4 != 2:
        out += [(1, _arc(0, y, 78, 12, 180, 360, 4)) for y in (-45, 45)]
    for lon in (20, 80):
        rx = 90 * math.sin(math.radians(lon + turn))
        out.append((1, _arc(0, 0, rx, 90, -90, 90, 5)))
    if k % 4 == 1:
        out.append((0, [[30, 10], [18, 34], [30, 52], [42, 34], [30, 10]]))
    elif k % 4 == 2:
        out.append((0, _arc(0, 0, 100, 40, 200, 520, 10)))
        out.append((0, [[-96, 18], [-84, 6], [-90, 24], [-96, 18]]))
    elif k % 4 == 3:
        out.append((0, [[28, 4], [12, 28], [20, 40], [28, 32], [36, 40], [44, 28], [28, 4]]))
    return out


def clock_tower(k: int = 0) -> list:
    """A clock tower (Big Ben's): the shaft, the clock stage, the face with its hands, the spire; 1 with the bells
    ringing out of it either side."""
    shaft = [[-22, -100], [-22, 20], [-30, 20], [-30, 62], [0, 100], [30, 62], [30, 20], [22, 20], [22, -100], [-22, -100]]
    out = [(0, shaft), (1, _arc(0, 41, 15, 15, 90, 450, 10)), (1, [[0, 51], [0, 41], [8, 36]])]
    out += [(0, [[x, -80], [x, 0]]) for x in (-8, 8)]
    if k % 2:
        out += [(1, _arc(0, 41, r, r, a0, a1, 3)) for r in (44, 62) for a0, a1 in ((-35, 35), (145, 215))]
    return out


def eiffel_tower(k: int = 0) -> list:
    """The Eiffel Tower: two curved legs up to the mast, the arch between its feet, two platforms; 1 sparkling with
    lights."""
    left = [[-70, -100], [-44, -60], [-24, -10], [-12, 40], [-5, 80], [0, 100]]
    out = [(0, left + [[-x, y] for x, y in reversed(left[:-1])]), (1, _arc(0, -100, 42, 38, 0, 180, 6)),
           (1, [[-36, -40], [36, -40]]), (1, [[-16, 25], [16, 25]])]
    if k % 2:
        for x, y in ((-60, 20), (58, -10), (-30, 80), (40, 70)):
            out += [(1, [[x - 8, y], [x + 8, y]]), (1, [[x, y - 8], [x, y + 8]])]
    return out


def leaning_tower(k: int = 0) -> list:
    """The leaning tower of Pisa: a drum of six storeys and a belfry, leaning; 1 leaning further, a tourist's hand
    holding it up."""
    lean = (-9, -14)[k % 2]
    body = [[-30, -95], [-30, 75], [30, 75], [30, -95], [-30, -95]]
    out = [(0, body), (0, [[-20, 75], [-20, 95], [20, 95], [20, 75]])]
    out += [(1, [[-30, y], [30, y]]) for y in (-60, -25, 10, 45)]
    out = [(r, [[x * math.cos(math.radians(lean)) - (y + 95) * math.sin(math.radians(lean)),
                 x * math.sin(math.radians(lean)) + (y + 95) * math.cos(math.radians(lean)) - 95] for x, y in s]) for r, s in out]
    if k % 2:                            # the tourist holding it up: head, body, legs, the arm to the tower
        out += [(1, _arc(82, 6, 9, 9, 0, 360, 6)), (1, [[82, -3], [82, -50], [70, -95]]), (1, [[82, -50], [94, -95]]),
                (1, [[82, -18], [48, 8]])]
    return out


def temple(k: int = 0) -> list:
    """A Greek temple: the pediment, the beam, five columns, two steps; 1 with the sun coming up behind it."""
    out = [(0, [[-90, 40], [0, 80], [90, 40], [-90, 40]]), (0, [[-90, 28], [90, 28]])]
    out += [(1, [[x, 22], [x, -66]]) for x in (-72, -36, 0, 36, 72)]
    out += [(0, [[-95, -72], [95, -72]]), (0, [[-100, -86], [100, -86]])]
    if k % 2:
        out.append((1, _arc(0, 40, 44, 44, 25, 155, 6)))
        out += [(1, [[50 * math.cos(math.radians(a)), 40 + 50 * math.sin(math.radians(a))],
                     [58 * math.cos(math.radians(a)), 40 + 58 * math.sin(math.radians(a))]]) for a in (50, 90, 130)]
    return out


def house(k: int = 0) -> list:
    """A house, home: the walls and roof, the door, a window, the chimney; 1 lit, a heart in the window and smoke
    curling out of the chimney."""
    out = [(0, [[-70, -90], [-70, 20], [0, 85], [70, 20], [70, -90], [-70, -90]]),
           (0, [[-16, -90], [-16, -30], [16, -30], [16, -90]]), (0, [[36, 52], [36, 80], [52, 80], [52, 38]])]
    if k % 2:
        out.append((1, [[42, -36], [30, -20], [34, -10], [42, -16], [50, -10], [54, -20], [42, -36]]))
        out.append((1, [[44, 88], [36, 96], [48, 104], [40, 112]]))
    else:
        out.append((1, [[30, -10], [56, -10], [56, -36], [30, -36], [30, -10]]))
    return out


def ballerina(k: int = 0) -> list:
    """A ballerina en pointe: arms in a ring over her head, the tutu, the standing leg; 0 the other leg crossed in
    front, 1 in an arabesque (the leg out behind, the arms open)."""
    out = [(0, _arc(0, 58, 12, 12, 0, 360, 8)), (0, [[0, 46], [0, -5]]),
           (1, [[-42, -5], [-30, 4], [-15, -6], [0, 4], [15, -6], [30, 4], [42, -5], [0, -12], [-42, -5]]),
           (0, [[0, -10], [2, -98]])]
    if k % 2:
        out += [(0, [[0, 40], [-50, 60], [-80, 70]]), (0, [[0, 40], [48, 58], [78, 62]]), (0, [[0, -10], [70, -32]])]
    else:
        out += [(0, [[0, 36], [-34, 66], [-24, 92], [0, 100], [24, 92], [34, 66], [0, 36]]), (0, [[0, -10], [-18, -54], [4, -96]])]
    return out


PICTURES = {
    "globe": icons.Icon(globe, 4, {8: 160}, "a globe turning a twelfth a step; then a pin on it, a flight path round it, a heart pinned to it; turn it like a coin"),
    "clock_tower": icons.Icon(clock_tower, 2, {11: 150}, "Big Ben's clock tower, then its bells ringing out either side; a warp"),
    "eiffel_tower": icons.Icon(eiffel_tower, 2, {8: 150}, "the Eiffel Tower, then sparkling with lights; turn it like a coin"),
    "leaning_tower": icons.Icon(leaning_tower, 2, {11: 160}, "the leaning tower of Pisa, then leaning further with a hand holding it up; a warp"),
    "temple": icons.Icon(temple, 2, {11: 140}, "a Greek temple of five columns, then the sun coming up behind it; a warp"),
    "house": icons.Icon(house, 2, {5: 110}, "a house, then lit: a heart in the window, smoke from the chimney; home; a pulse"),
    "ballerina": icons.Icon(ballerina, 2, {8: 170}, "a ballerina en pointe, then in an arabesque; turn her like a coin"),
}
icons.add(PICTURES, {"globe": (3, {"travel", "geometry", "party"}), "clock_tower": (2, {"travel", "city", "time"}),
                     "eiffel_tower": (2, {"travel", "city"}), "leaning_tower": (2, {"travel", "city"}),
                     "temple": (2, {"travel", "city", "calm"}), "house": (2, {"story", "calm", "home"}),
                     "ballerina": (3, {"dance", "party", "story"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def haze_drops(slug: str = "finsbury") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop's sweep goes if it rolls one: (bar, beat, look, its colours).
SWEEPS = {20: (22, 2.0, "haze:beam_vortex", ("yellow", "white")),
          47: (50, 2.0, "haze:three_planes", ("green", "white")),
          76: (77, 2.0, "haze:fan_swing", SIX[:3])}

# The night flight through the haze, bars 68-75: (bar, beat, look, what it does, its colours, beats). No picture.
HAZE_SECTION = (
    (68, 2, "haze:scissor_planes", "two planes of light scissoring through the room", ("blue", "white"), 4),
    (69, 2, "beams:scissor", "scissor beams opening and closing, twisting", None, 4),
    (70, 2, "haze:three_planes", "three planes of light swinging", ("blue", "white"), 4),
    (71, 2, "haze:double_helix", "two contrails twisting round each other", ("white", "blue"), 4),
    (72, 2, "haze:triangle_corridor", "a corridor of light swinging fast", ("blue", "cyan"), 4),
    (73, 2, "beams:fan_scan", "fans of beams scanning the room", None, 4),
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


def word(text: str, color: str, budget: int, height: float = 150, width: float = 320, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word in one colour, in the postcard hand if it reads in the points there are (else the plain font)."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    if len(text) < 3:
        font = PLAIN
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def fits(text: str, budget: int) -> bool:
    """True if the word can be written readably in `budget` points (in the hand, or else the plain font)."""
    return motion.readable(motion.dress(text, FONT), FONT, budget) or motion.readable(text, PLAIN, budget)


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
        self.backs = 0                       # how many times the refrain's word has been up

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

    def strike(self, n: int, label: str, specs: list[tuple]) -> None:
        """Hold darkness until the full-wall Program hit. The detailed globe follows in the phrase."""
        beat = DROP_BEATS.get(n, 0.0)
        self.dark(bar(n, beat - DROP_DARK_BEATS), f"Blackout before drop {n}")
        self.lit(n, label, specs, 4, beat=beat)

    def sung(self, role: str, what: str, index: int | None, pictures, colour: str, motion_: dict, how: str,
             extra=None, at: tuple | None = None, spin: bool = False) -> show.Cue | None:
        """A sung line, on its measured onset: its pictures (above) and word `index` of the line (below, one clean
        copy in the show's hand, one colour) over fans of beams from the bottom corners that stop short of it
        (nothing crosses a word), swaying hard; or, with no lyrics
        page, a word that stays off the wall or no room for a readable word, the pictures alone, bigger, in the
        fans. spin: the pictures alone, big, in a ring of rays, the whole frame spinning (a line that
        gives its moment to motion rather than a word). pictures: [(name, step, colours, size, x, y)]. at: (bar,
        beat) to put it on the word itself, sung later in the line, instead."""
        n, beat = at or self.onset(role)
        room = self.room(bar(n, beat) - SLACK)
        names = tuple(dict.fromkeys(p[0] for p in pictures))
        hue = pictures[0][2]

        def drawn(scale: float, lift: float) -> list[list[int]]:
            return [q for name, k, cols, size, x, y in pictures
                    for q in P(name, k, cols, size * scale, x=x * scale, y=y * lift, each=cols == SIX)]

        if spin:
            rays = motion.radial(12, hue[1:] or hue, 335, 250) if hue == SIX else motion.rays_round(12, hue[-1], 250, 335)
            return self.pic(n, beat, f"{what}: {how}, spinning in a ring of rays", drawn(1.9, 0.0) + rays + (extra or []),
                            {6: SPIN}, role=role, names=names)
        beam = (colour,) if colour != "white" else (hue[0] if hue != SIX else "white",)
        beams = fans(beam, 4, 0.8) + (extra or [])
        sway = {**motion_, 11: max(motion_.get(11, 0), WORD_FANS)}
        said = self.key(role, index) if index is not None else None
        if said:
            pic = drawn(1.25, 1.0)
            under = len(beneath(beam, -WORD_Y)) + len(extra or [])
            budget = min(room - len(pic) - under, 100)
            if fits(said, budget):
                letters = word(said, colour, budget, y=WORD_Y)
                floor = min(p[1] for p in letters) - WORD_CLEAR
                return self.pic(n, beat, f"{what}: the line's word ({FONT}) {how}",
                                letters + pic + beneath(beam, floor) + (extra or []), sway,
                                role=role, text=said, names=names)
        return self.pic(n, beat, f"{what}: {how}", drawn(1.8, 0.2) + beams, sway, role=role, names=names)


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone (no word worth showing).

def _p(name, k, cols, size=80, x=0, y=165):
    return (name, k, cols, size, x, y)


CHORUS = (       # bars 4-11: the tour, blue, cyan and gold
    ("a0", 4, [_p("leaning_tower", 0, ("cyan", "white"), 85)], "cyan", {11: 160}, "the leaning tower (Pisa)"),
    ("a1", 4, [_p("snooze", 1, ("blue", "cyan"), 75)], "white", {11: 150}, "two Zs of sleep drifting up"),
    ("a2", 1, [_p("handbag", 0, ("yellow", "cyan"), 75)], "cyan", {11: 160}, "a handbag (fashion)"),
    ("a3", None, [_p("airliner", 0, ("white", "cyan"), 90)], "white", {10: 160, 11: 120}, "the jet, flying across"),
    ("a4", 4, [_p("sun", 0, ("yellow", "white"), 55, -60, 175), _p("palm", 0, ("cyan", "yellow"), 70, 60, 160)],
     "yellow", {11: 160}, "the sun over a palm (an island)"),
    ("a5", 4, [_p("lips", 1, ("cyan", "white"), 70)], "white", {11: 170}, "lips puckered, a heart floating up"),
    ("a6", 4, [_p("clock_tower", 0, ("white", "cyan"), 85)], "cyan", {11: 170}, "the clock tower (Finsbury, at home)"),
    ("a7", 4, [_p("heart", 2, ("blue", "white"), 75)], "white", {11: 190}, "a heart that cracks (she isn't keen)"),
)
BRIDGE = (       # bars 12-18: the city at home, red and white
    ("b0", 4, [_p("bubble", 0, ("white", "red"), 75)], "red", {11: 160}, "a speech bubble"),
    ("b1", 4, [_p("pin", 0, ("red", "white"), 75)], "white", {5: 0, 11: 170}, "a pin on the meeting place"),
    ("b2", None, [_p("arrow", 1, ("red", "white"), 90)], "white", {11: 150}, "an arrow, off somewhere"),
    ("b3", None, [_p("envelope", 4, ("white", "red"), 90)], "white", {11: 160}, "a letter sealed with a heart (making up)"),
    ("b4", 3, [_p("clock_tower", 1, ("red", "white"), 90)], "white", {11: 170}, "the clock tower, its bells ringing"),
    ("b5", 5, [_p("house", 0, ("white", "red"), 80)], "red", {11: 180}, "a house"),
)
VERSE = (        # bars 28-43: the phone at night, violet, cyan and white
    ("d0", 5, [_p("smartphone", 0, ("purple", "cyan"), 80)], "cyan", {11: 160}, "the phone"),
    ("d1", 5, [_p("record", 1, ("cyan", "purple"), 80)], "white", {11: 170}, "a record turning"),
    ("d2", 6, [_p("envelope", 3, ("white", "purple"), 80)], "purple", {11: 170}, "a written letter"),
    ("d3", 5, [_p("cash", 1, ("cyan", "white"), 75)], "cyan", {11: 170}, "cash fanned out"),
    ("d4", 6, [_p("smartphone", 1, ("cyan", "purple"), 80)], "purple", {11: 180}, "the phone ringing again"),
    ("d5", 5, [_p("headphones", 1, ("purple", "white"), 80)], "white", {11: 180}, "headphones playing"),
    ("d6", 5, [_p("airliner", 1, ("white", "cyan"), 85)], "cyan", {11: 170}, "the jet climbing"),
    ("d7", None, [_p("eiffel_tower", 1, ("cyan", "white"), 75, -80, 150), _p("temple", 1, ("purple", "white"), 70, 85, 150)],
     "white", {11: 180}, "the Eiffel Tower beside a Greek temple (two holidays)"),
    ("d11", 3, [_p("ballerina", 0, ("white", "purple"), 85)], "purple", {11: 190}, "a ballerina en pointe"),
    ("d12", 4, [_p("sunglasses", 1, ("cyan", "white"), 70)], "white", {11: 190}, "sunglasses, a glint across them"),
    ("d17", 4, [_p("speaker", 3, ("purple", "cyan"), 80)], "cyan", {11: 200}, "the speaker throwing rings of sound"),
)
CHORUS_AGAIN = (  # bars 52-59: the tour in the heat, cyan, gold and red, every picture a step on
    ("x0", 4, [_p("leaning_tower", 1, ("yellow", "red"), 90)], "yellow", {11: 160}, "the tower leaning further, held up"),
    ("x1", 5, [_p("snooze", 2, ("cyan", "yellow"), 75)], "cyan", {11: 160}, "three Zs of sleep"),
    ("x2", 1, [_p("handbag", 1, ("red", "yellow"), 80)], "yellow", {11: 170}, "the handbag swung"),
    ("x3", None, [_p("suitcase", 1, ("cyan", "yellow"), 90)], "white", {11: 170}, "a suitcase picked up and swinging"),
    ("x4", 4, [_p("sun", 1, ("yellow", "red"), 60, -55, 175), _p("palm", 1, ("cyan", "yellow"), 75, 60, 160)],
     "red", {11: 170}, "the sun turning over the palm"),
    ("x5", 4, [_p("lips", 0, ("red", "yellow"), 70)], "yellow", {11: 180}, "lips"),
    ("x6", 4, [_p("clock_tower", 1, ("yellow", "cyan"), 85, -70, 150), _p("pin", 1, ("red", "yellow"), 55, 85, 175)],
     "cyan", {11: 180}, "the clock tower ringing, a pin dropping on it"),
    ("x7", 4, [_p("heart", 3, ("red", "yellow"), 75)], "red", {11: 200}, "the heart falling in two"),
)
MADRID = (        # bars 60-67: the second verse, red and gold
    ("e0", 3, [_p("polaroid", 2, ("yellow", "red"), 80)], "yellow", {11: 160}, "photos fanned out (the past)"),
    ("e3", 3, [_p("pin", 1, ("red", "yellow"), 70, -70, 165), _p("sun", 0, ("yellow", "red"), 55, 70, 170)],
     "red", {11: 170}, "a pin dropping on Spain's capital under the sun"),
    ("e4", None, [_p("handshake", 1, ("yellow", "red"), 90)], "white", {11: 170}, "two hands clasped (making up)"),
    ("e5", 3, [_p("heart", 1, ("red", "yellow"), 70)], "yellow", {11: 180}, "a heart beating (desire)"),
    ("e6", 3, [_p("couple", 1, ("yellow", "red"), 80)], "red", {11: 190}, "a couple twirling (together again)"),
    ("e7", 5, [_p("airliner", 1, ("white", "yellow"), 85)], "yellow", {11: 160}, "the jet flying away into the night"),
)
FINALE = (        # bars 78-83: the rainbow (a picture's strokes take the six colours in turn)
    ("f1", 1, [_p("handbag", 1, SIX, 85)], "white", {11: 190}, "the handbag in every colour (fashion)"),
    ("f2", None, [_p("couple", 0, SIX, 95)], "white", {8: 170}, "the couple hand in hand, coming back together"),
    ("f4", 4, [_p("clock_tower", 1, SIX, 95, -70, 140), _p("heart", 1, ("red", "white"), 50, 80, 175)],
     "white", {11: 200}, "THE END OF THE STORY: the clock tower in every colour, a heart beside it (Finsbury)"),
    ("f5", 4, [_p("heart", 3, ("red", "purple"), 80)], "purple", {11: 220}, "the heart falls in two"),
)
# The lines in the drops that give their moment to a spinning picture in a ring of rays (no word): about half.
SPINS = {"a3", "a5", "b1", "b2", "b3", "d1", "d2", "d4", "d5", "d7", "d11", "d12", "d17", "x1", "x3", "x5", "x7", "e4", "e5", "e6", "e7", "f1", "f2", "f5"}
LINES = {row[0]: row for row in CHORUS + BRIDGE + VERSE + CHORUS_AGAIN + MADRID + FINALE}

# The refrain's word, seven times, never the same: (role, picture(s), word colour, motion, how). One clean copy in
# the show's hand, in one colour, under its picture.
BACK_LOOKS = (
    ("b6", [_p("airliner", 1, ("red", "white"), 90)], "white", {11: 190}, "white under the jet taking off, red"),
    ("c0", [_p("airliner", 0, ("yellow", "white"), 95)], "yellow", {11: 160, 8: 0}, "gold under the jet turning back"),
    ("c1", [_p("house", 0, ("yellow", "white"), 80)], "white", {11: 170}, "white under the house, gold"),
    ("d18", [_p("repeat", 0, ("purple", "cyan"), 75)], "cyan", {11: 200}, "cyan under arrows going round, violet"),
    ("r0", [_p("suitcase", 0, ("white", "green"), 80)], "green", {11: 180}, "green under a suitcase standing ready"),
    ("f3", [_p("house", 1, SIX, 85)], "yellow", {11: 200}, "gold under the house in every colour, a heart in the window"),
)
BACK = {row[0]: row for row in BACK_LOOKS}
WORD_AT = {"c0": (21, 0.0)}    # the refrains on a drop: the picture on the word itself (the hit has the onset)
BACK_WORD = {"b6": 4, "c0": 7, "c1": 7, "d18": 4, "r0": 7, "f3": 7}     # where the refrain's word is in each line


def sing(s: Score, role: str, section: str, extra=None, at: tuple | None = None) -> show.Cue | None:
    """A sung line from LINES (its picture and word), or from BACK_LOOKS (the refrain's word)."""
    if role in BACK:
        _, pics, colour, motion_, how = BACK[role]
        return s.sung(role, f"{section}, the refrain's word", BACK_WORD[role], pics, colour, motion_, how, extra, at=at)
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, extra, at=at, spin=role in SPINS)


def fans(colours: tuple, per: int = 2, reach: float = 0.55, bottom: bool = True) -> list[list[int]]:
    """A few beams from two corners, crossing under (or over) a picture: the beams round a line in a drop."""
    return motion.corner_fans(per, colours, reach, bottom=bottom)


def beneath(colours: tuple, floor: float, per: int = 4) -> list[list[int]]:
    """Fans of beams from the two bottom corners, crossing each other under a word and stopping at `floor` (just
    below its lowest point), so no beam ever runs through the letters."""
    top = min(floor, -E_WALL + 60)
    reach = [(i + 1) / (per + 1) for i in range(per)]
    lines = [((sx * E_WALL, -E_WALL), (-sx * E_WALL * (2 * r - 0.4), top)) for r in reach for sx in (-1, 1)]
    return [q for i, ln in enumerate(lines) for q in motion.segs([ln], colours[(i // 2) % len(colours)])]


# --- the song ---------------------------------------------------------------------------------------------------

def the_globe(k: int, colours: tuple, beams: int, rays: tuple, size: float = 150, knot: bool = False) -> list[list[int]]:
    """THE MOTIF: the globe (step k) in a ring of beams; with the A-Knot beside it on drop 2."""
    if knot:
        return (P("globe", k, colours, 120, x=-140, y=10) + art.shift(brand.knot(colours[1], size=200, budget=44), dx=150) +
                motion.rays_round(beams, rays[0], 260, 335))
    pic = P("globe", k, colours, size) if colours != SIX else R("globe", k, size)
    return pic + motion.radial(beams, rays, 335, size + 60)


def _intro(s: Score) -> None:
    """Bars 0-3: departures, white and cyan: THE MOTIF far off; a galaxy spinning up; the A-Knot drawing itself in;
    an airport beacon turning, into the chorus."""
    s.pic(0, 2, "Intro: THE MOTIF far off: the globe, white, in a ring of cyan rays",
          P("globe", 0, ("white", "cyan"), 100) + motion.rays_round(10, "cyan", 200, 300), {6: 150, 11: 60}, names=("globe",))
    s.lit(1, "Intro: a galaxy drawing itself and spinning up", "seq:galaxy", 5, beat=1)
    s.pic(2, 2, "Intro: the A-Knot drawing itself in, white, in fans of cyan beams",
          brand.knot_partial(0.7, "white") + fans(("cyan",), 3, 0.7), {11: 200}, names=("knot",))
    s.lit(3, "Intro: a cross opening into a star as it turns, the runway lights", "seq:cross_to_star", 5, beat=1)


def _chorus(s: Score) -> None:
    """Bars 4-11: the tour, blue, cyan and gold: one city a bar, each its picture and its word in fans of beams."""
    for role, *_ in CHORUS:
        sing(s, role, "The chorus")


def _bridge(s: Score) -> None:
    """Bars 12-19: the city at home, red and white, the drums building: a picture and a word a bar in fans of red
    beams, a floor of light under the clock tower and the house; the jet taking off under the refrain's word; then
    dark into the drop."""
    for role, *_ in BRIDGE:
        sing(s, role, "The bridge", motion.sheets((-300,), "red") if role in ("b4", "b5") else None)
    sing(s, "b6", "The bridge", motion.sheets((-300, 300), "red"))


def _drop1(s: Score) -> None:
    """Bars 20-27: drop 1, the flight, gold and white: the motif with its flight path in sixteen beams; the refrain's
    word under the jet turning back; pinwheels; the haze sweep (if this drop rolled one); the A-Knot in a halo; the
    house; birds wheeling; a torus like the globe's meridians and a spirograph of flight paths."""
    m = motion
    s.strike(20, "Drop 1 downbeat: gold contrails fan into white",
             [spec(m.WEDGES, color=GOLD, rotate=200, zoom=210),
              spec(m.STAR12, color=WHITE, rotate=220),
              spec(m.STAR8, color=GOLD, rotate=214, zoom=230)])
    sing(s, "c0", "Drop 1", at=WORD_AT["c0"])
    s.pic(22, 0, "Drop 1: the globe and its gold flight path",
          the_globe(2, ("yellow", "white"), 16, ("yellow", "white")), {6: 200}, names=("globe",), least=0.6)
    if 20 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[20]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    s.look(23, 1, "logo:knot_halo", "Drop 1: the A-Knot in a halo of gold rays", colors=("white", "yellow"))
    sing(s, "c1", "Drop 1")
    s.lit(25, "Drop 1: birds wheeling overhead, the flock of the flight", "seq:flock", 4)
    s.look(26, 0, "geo:torus_3_7", "Drop 1: a torus tumbling, the globe's meridians", colors=("yellow", "white"))
    s.look(27, 0, "geo:spirograph_7_2", "Drop 1: a spirograph tumbling, flight paths looping", colors=("white", "yellow"))


def _phone(s: Score) -> None:
    """Bars 28-43: drop 1, the phone at night, violet, cyan and white: a line a bar, every other one its word in fans
    of beams and the rest a picture spinning in a ring of rays; the projector's own world map for the journey; a
    ballerina in a pirouette; a star of beams; the A-Knot as a badge; the speaker; arrows going round."""
    for role in ("d0", "d1", "d2", "d3", "d4", "d5", "d6", "d7"):
        sing(s, role, "The phone")
    s.look(36, 0.8, "prog:animation_a:1", "The phone: THE WORLD MAP, the journey (the projector's own)", 7.6)
    sing(s, "d11", "The phone")
    sing(s, "d12", "The phone")
    s.lit(40, "The phone: four stars chasing, violet and cyan", busy(motion.star_chase(VIOLET, CYAN, 1), "twist")[:12], 4)
    s.lit(41, "The phone: pinwheels, cyan and violet", busy(motion.pinwheel(CYAN, VIOLET, 1), "twist")[:12], 4.75)
    sing(s, "d17", "The phone")
    sing(s, "d18", "The phone")


def _break(s: Score) -> None:
    """Bars 44-51: the break and drop 2, green, white and cyan: a spiral breathing, a riser, the motif beside the
    A-Knot in a ring of green rays, the refrain over a suitcase in the cut-out bar, scissors and a tunnel, the
    A-Knot in a target."""
    m = motion
    s.look(44, 0, "logo:knot_badge", "The break: the A-Knot as a badge, turning", colors=("green", "white"))
    s.lit(45, "The break: a ring closing faster and faster", "seq:iris", 3)
    s.rise(45, "Riser: four beams strobing faster and faster, green and white",
           lambda i: spec(motion.STAR4, color=(GREEN, WHITE)[i % 2], rotate=200, zoom=200), 5, 0.25, 0.1, beat=3)
    s.strike(47, "Drop 2 downbeat: a green ring breaks into white planes",
             [spec(m.DASH_RING, "arcs", color=GREEN, rotate=220, zoom=210),
              spec(m.X, color=WHITE, rotate=230),
              spec(m.WEDGES, color=GREEN, rotate=200, zoom=235)])
    sing(s, "r0", "Drop 2, the cut-out bar")
    s.pic(49, 0, "Drop 2: the globe beside the A-Knot in green rays",
          the_globe(1, ("green", "white"), 12, ("green",), knot=True), {6: 170}, names=("globe", "knot"), least=0.6)
    if 47 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[47]
        s.look(n, beat, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(50, "Drop 2: rings rushing past, green and cyan", busy(m.tunnel(GREEN, CYAN, 1), "twist")[:12], 4)
    s.look(51, 0, "logo:knot_target", "Drop 2: the A-Knot in a target, turning", colors=("white", "green", "cyan"))


def _heat(s: Score) -> None:
    """Bars 52-67: drop 2, the chorus in the heat (cyan, gold, red), every picture a step on, every other line
    spinning in a ring of rays; then Spain, red and gold: photos, the projector's own parrot, a pin on Spain's capital,
    a handshake, a heart, a couple twirling, the jet flying away."""
    for role, *_ in CHORUS_AGAIN:
        sing(s, role, "The chorus in the heat")
    sing(s, "e0", "Spain")
    s.look(61, 0.8, "prog:animation_a:10", "Spain: A PARROT FLYING (the projector's own)", 7.6)
    for role in ("e3", "e4", "e5", "e6", "e7"):
        sing(s, role, "Spain")


def _haze(s: Score) -> None:
    """Bars 68-75: the night flight through the haze, blue and white: no picture for eight bars, only beams in the
    air (a beacon, two sheets crossing and turning, three planes of light, contrails, a fan building), then a riser
    into the dark before the peak."""
    for n, beat, look_id, what, hue, beats in HAZE_SECTION:
        if look_id == "beams:scissor":
            s.lit(n, f"The haze: {what}", busy(motion.scissor(BLUE, WHITE, 1), "twist")[:12], beats, beat=beat)
        elif look_id == "beams:fan_scan":
            s.lit(n, f"The haze: {what}", busy(motion.fan_scan(BLUE, CYAN, 1))[:12], beats, beat=beat)
        elif look_id.startswith(("seq:", "reel:")):
            s.lit(n, f"The haze: {what}", look_id, beats, beat=beat, colors=hue)
        else:
            s.look(n, beat, look_id, f"The haze: {what}", beats, colors=hue)
    s.rise(74, "Riser: the star strobing faster and faster, blue and white",
           lambda i: spec(motion.STAR8, color=(BLUE, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 5, 0.25, 0.1, beat=2)


def _peak(s: Score) -> None:
    """Bars 76-84: THE RAINBOW: the globe with a heart pinned on it in thirty beams (on the refrain); stars and
    rings of every colour; the handbag and the couple spinning; the house with a heart under the refrain's word;
    the clock tower with the heart beside it as the song names Finsbury; the heart falls in two; the A-Knot in every
    colour."""
    m, r = motion, motion.rainbow
    s.strike(76, "Peak downbeat: a wide rainbow star breaks into crossing rays",
             [spec(m.STAR12, flow=235, rotate=220, zoom=240),
              spec(m.WEDGES, flow=220, rotate=225),
              spec(m.STAR8, flow=245, rotate=235),
              spec(m.CROSS, flow=224, rotate=220, zoom=230)])
    s.pic(77, 1.25, "The peak: the globe and a heart pinned on home in rainbow rays",
          the_globe(3, SIX, 30, SIX, 150), {6: 180}, names=("globe",), least=0.6)
    sing(s, "f1", "The peak")
    sing(s, "f2", "The peak")
    sing(s, "f3", "The peak")
    s.lit(81, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12], 4.75)
    sing(s, "f4", "The peak")
    sing(s, "f5", "The peak")
    s.look(84, 0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _credits(s: Score) -> None:
    """Bars 85-90: the credits over the peak's last bars, gold and white, each two bars in fans of beams; dark as
    the song stops."""
    for k, name in enumerate(CREDITS):
        s.pic(85 + 2 * k, 0, f"Credit: '{name}', {('gold', 'white')[k]}, in fans of beams ({PLAIN})",
              word(name, ("yellow", "white")[k], CREDIT_BUDGET, 120, 330, y=225, font=PLAIN) +
              credit_fans((("white", "yellow"), ("yellow", "red"))[k]), CREDIT_MOTION, text=name, least=0.5)
    s.pic(89, 0, f"The title: '{WORD}', white over a rainbow, in fans of beams ({PLAIN})",
          word(WORD, "white", CREDIT_BUDGET, 120, 330, y=225, font=PLAIN) + credit_fans(SIX), CREDIT_MOTION, text=WORD, least=0.5)
    s.dark(bar(END), "end")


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


SCORE = (_intro, _chorus, _bridge, _drop1, _phone, _break, _heat, _haze, _peak, _credits)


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
        print(sheet(arg or "previews/finsbury-icons.png"))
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
