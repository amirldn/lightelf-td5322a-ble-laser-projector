"""Curaçao Blue by Drinks On Me: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/cura-ao-blue.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/cura-ao-blue-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 140.001 BPM, the first downbeat at 0.020 s, so bar n starts at 0.020 + 1.71427 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts the first beat at 0.020 s and the kick sits on it from the first
second to the last; the sub bass cuts out on the bar line at 25.73 s (bar 15) and at 96.02 s (bar 56), and comes back
exactly on the bar line at 54.88 s (bar 32, beat 128 of the kick grid) and 123.45 s (bar 72, beat 288). Both are
multiples of four beats from the first kick, so the first kick is a downbeat: bar one is 0.020 s. The playlist
analysis agrees (140.0 BPM, 0.020 s); the tempo is not doubled or halved (the snare is on 2 and 4 at 140).

THE SONG, as whole bars (a 140 BPM garage-house cut of an indie ballad: a sung verse in a breakdown, the second verse
over the first drop, the bridge in the second breakdown, a last drop and a long drum tail):

    bars   0-7    intro: the beat and pads, one vocal chop (bars 4-5), no lines
    bars   8-14   the riff comes in over the beat (it comes back, note for note, at bars 48-55 and 88-95)
    bars  15-31   the breakdown: no sub; the first verse, eight lines, two bars a line from bar 16 (the melody
                  climbs to C#5 and falls to C#4 every two bars: measured with pyin on the centre channel)
    bars  32-47   DROP 1: the second verse sung over the drop, five lines (32-39); the chopped vocal riff (40-47)
    bars  48-55   the groove: the riff again, lighter
    bars  56-71   the second breakdown: the bridge, four long lines, then a long rising sweep (64-71)
    bars  72-87   DROP 2, the peak: the drop again, with the chopped vocal answering
    bars  88-95   the groove again (the riff)
    bars  96-101  drums and bass alone
    bars 102-103  the riff, two bars; the song stops on bar 104 (178.3 s; the file runs on to 185.1 s)

THE STORY the pictures tell: a summer by the sea, years ago, remembered. A night of blue light (the sea air in the
haze, then the bar's neon), a room lit by a television, a door that shuts and opens, the sun coming up; then the
night at the beach bar: a blue cocktail, a mask for the lie, a pint and the swell; the morning after: a heart that
cracks, a mirror, a mask that frowns, a comet falling; then all of it again in every colour; and at the end the
daylight: the television switched off, the glass empty on the sand, the sun over the sea.
  * Intro (0-7) is THE HAZE SECTION: no picture, only beams in the air over the night sea, blue and cyan: one beam
    sweeping the room, a cone breathing, a harp of beams, a corkscrew, a tunnel and a gateway of light.
  * Intro (8-14), the bar by the sea, cyan and violet: the A-Knot draws itself in over the sea line, then THE MOTIF
    far off (the glass, small, the A-Knot beside it in a ring of rays), the title as a neon sign over the bar.
  * The first verse (15-31), the television's light, violet and white with cyan: a shirt; the television glowing in
    a ring of light, then a heart on its screen; a door shut for the first question, wide open for the second; an
    eye opening; the A-Knot in a viewfinder between the lines; the sun coming up, a step at a time; two people
    twirling; a heart beating (not scared); a riser into the drop.
  * Drop 1 (32-47), curaçao blue, blue, cyan and white: the motif inside thirty beams; a mask for the lie; the sea
    and a pint, then the title word over the glass; the door again (the other way round); a palm for the place;
    two eyes looking; a haze sweep straight after the hit (this drop drew one); then the chopped riff: the A-Knot
    seen in echo, the glass half drunk in a ring of rays.
  * The groove (48-55), the beach bar, gold and cyan: the projector's own palm beach; the A-Knot in arcs of beams;
    the title word over a sea line at sunset.
  * The second breakdown (56-71), heartache, red and violet: a heart that cracks, the glass tipped over, a heart
    fallen in two; a hand mirror and its glint; a mask smiling, then frowning; a comet falling (the projector's
    own); a rising sweep of beams in the haze (a ladder of light climbing, a cone opening), a riser.
  * Drop 2 (72-87) is the rainbow: the motif in every colour inside thirty beams, a toast (the pint and the glass
    leaning together), the television with its heart, the title word between fans of beams, the projector's own
    hexagon tunnel, the A-Knot in a roundel, a twirl, a spirograph rose, the sun.
  * The daylight (88-95), gold and white, answers the night of the intro: the sun over the sea, the television
    switched off, the empty glass on the sand, the A-Knot in a gradient of light.
  * THE MOTIF: THE GLASS OF CURAÇAO (our own picture: a cocktail glass with a straw and a paper umbrella). Far off
    and small beside the A-Knot (bar 10); full, inside thirty beams (bar 32); under the title word (bar 36); half
    drunk in a ring of rays (bar 46); tipped over and spilt in red (bar 57); full again in every colour inside
    thirty beams at the peak (bar 72); clinking a pint in every colour (bar 74); empty on the sand in the daylight
    (bar 90); empty, beside the title, at the very end (bar 102).
  * The title word (our own word: the title's last) comes back five times, never the same way and always ONE colour
    a word, so it reads (`the_word`): a cyan neon sign over the bar; frost over the full glass in a ring of rays;
    gold over a sea line at sunset; white between fans of rainbow beams; the whole title in the credits.
  * The two questions of the first verse come back in the second, the door the other way (`door_word`).

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is curaçao: blue, cyan and white,
with the television's violet, a red heartache and a gold daylight; the words are in the CURSIVE font (a neon bar
sign: no other song uses it), one colour a word, falling back to the plain font for a long word; the signature
effects are LIGHT IN THE AIR and DRINKS: the haze library's long-beam looks (one beam, a cone, a harp, a
corkscrew, a ladder, a gateway), wavy rings and arcs, the knot and rose curves of the geometry library, and our
own drinks and room (a cocktail glass, a pint, a television, a shirt, a hand mirror). Library looks are placed with
`Score.lib`, which tags each cue with its id (`look`). A haze sweep in a drop is a 1-in-3 draw per drop from a
fixed seed (HAZE_SWEEPS): drop 1 drew one, drop 2 did not.

COLOUR, a plan per section: blue and cyan for the night sea (intro); cyan and violet for the neon of the bar;
violet and white with a little cyan for the television's light (verse); blue, cyan and white for drop 1; gold and
cyan for the beach bar (groove); red and violet for the heartache; violet and white for the rising sweep; THE
WHOLE RAINBOW only from bar 72 (PEAK); gold and white for the daylight; the credits in cyan and blue, the title in
gold and cyan.

CREDITS: DRINKS ON ME (two bars, then again on two lines as the drums run on), then the title, CURAÇAO BLUE, over
the empty glass; dark before the song stops on bar 104.

Where the words go was measured on the song: the pitch (pyin) and the onsets of the harmonic part of the centre
channel with the sides taken off, in the voice band, on the grid, a quarter of a beat at a time. The first verse is
in a breakdown and its melody is plain, so its lines are good to about a quarter of a beat. The second verse is
sung under the drop to the first verse's two-bar melody, a bar later in its phrase: its lines start just after the
odd bar lines (voiced onsets in the centre channel at bars 33, 35 and 37, the playlist analysis's strongest at 37:3.2
and 39:0). The bridge is under a rising sweep: its lines are anchored on the first clear onset of each phrase (the
playlist analysis found the same phrases). Both are good to about half a beat. The chopped vocal riff of
bars 40-47 and 80-87 is not a line and gets beams.
`.venv/bin/python -m shows.tracks.cura_ao_blue --slots --no-words` prints where each line lands without printing it.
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
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import cura_ao_blue as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Curaçao Blue"
ARTIST = "Drinks On Me"
CREDITS = ("DRINKS ON ME",)
CREDIT_TITLE = "CURACAO BLUE"                # the title as it reads on the wall (the font has no cedilla)
AUDIO = "music/cura-ao-blue.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "cura-ao-blue-lyrics.txt"
DURATION = 185.143

BPM = 140.001
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.020                     # the first downbeat: the first kick of the kick-fitted grid
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: the sea air at night (haze)"), (8, "intro: the bar by the sea"), (15, "verse: the television's light"),
    (30, "the riser"), (32, "DROP 1: curacao blue"), (40, "drop 1: the chopped riff"), (48, "the groove: the beach bar"),
    (56, "the bridge: heartache"), (64, "the rising sweep"), (72, "DROP 2: RAINBOW"), (88, "daylight"),
    (96, "credits"), (100, "the title")]
DROPS = (32, 72)                             # bars the music drops into, out of the dark
PEAK = 72                                    # the rainbow waits for this bar
MOTIF = (10, 32, 36, 46, 57, 72, 74, 90, 102)   # where THE GLASS comes back
HAZE_BARS = (0, 8)                           # the haze section: beams in the air, no picture
BLACKOUT = 0.72
WORD = TITLE.split()[-1].upper()             # the title word
OWN_WORDS = (WORD, CREDIT_TITLE)             # plus CREDITS
FONT = "Cursive"                             # this song's lettering: a neon bar sign (the plain font for long words)
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((0, 15, 155), (15, 32, 150), (32, 56, 210), (56, 72, 160), (72, 88, 210), (88, 96, 165))   # bars where every
                                             # still picture turns like a coin, and how fast (fastest in the drops)
HAZE_SWEEPS = {n: random.Random(f"cura-ao-blue:{n}").random() < 1 / 3 for n in DROPS}   # a haze sweep in a drop: 1 in 3
WARP_FLOOR = 185                             # the least sway a frame has anywhere else
WORD_SWAY = 215                              # how hard a word sways in the drops
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_BUDGET = 112                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
# This page is clean; the list is the house guard against swearing and slurs.
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
ONSETS = {
    "verse": [(16, 0.75, 7.0), (18, 0.5, 7.0), (20, 0.5, 2.5), (20, 3.25, 3.0), (22, 0.75, 7.0), (26, 1.5, 9.0),
              (29, 2.25, 5.0), (31, 0.5, 3.0)],
    "drop": [(33, 0.5, 6.0), (35, 0.25, 6.0), (37, 0.25, 2.5), (37, 3.25, 3.0), (39, 0.0, 6.0)],
    "bridge": [(56, 2.5, 10.0), (60, 3.0, 9.5), (63, 3.25, 6.0), (67, 2.5, 8.0)],
}
ROLE = {"verse": "v", "drop": "d", "bridge": "b"}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1: the chopped riff' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line, in the order of the lyrics page (which has no section headers: its lines are dealt out in
    order): the first verse in the breakdown, the second over drop 1, the bridge in the second breakdown."""
    out = []
    for part, rows in ONSETS.items():
        out += [Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{ROLE[part]}{k}") for k, (n, beat, beats) in enumerate(rows)]
    return out


LINES = tuple(s.role for s in _slots())


def lyrics_source() -> str:
    """The pasted lyrics page at music/cura-ao-blue-lyrics.txt if it is there, else nothing."""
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


def cocktail(k: int = 0) -> list:
    """A cocktail glass (a coupe on a stem) with a straw: 0 full to the brim, a paper umbrella in it; 1 half drunk,
    bubbles rising; 2 tipped over, spilling; 3 empty, only the straw left."""
    k %= 4
    bowl = [[-74, 70], [-56, 30], [-26, 6], [0, 0], [26, 6], [56, 30], [74, 70], [-74, 70]]
    stem = [[0, 0], [0, -74], [-40, -84], [40, -84], [0, -74]]
    out = [(0, bowl), (0, stem)]
    if k == 0:
        return out + [(1, [[-66, 54], [-40, 28], [0, 16], [40, 28], [66, 54], [-66, 54]]), (1, [[18, 50], [52, 100]]),
                      (0, [[-64, 70], [-50, 96], [-20, 100], [-6, 80], [-64, 70]]), (0, [[-34, 92], [-26, 52]])]
    if k == 1:
        return out + [(1, [[-46, 30], [0, 16], [46, 30], [-46, 30]]), (1, [[18, 50], [52, 100]]),
                      (1, [[-14, 44], [-10, 50]]), (1, [[8, 56], [12, 62]]), (1, [[-4, 66], [0, 72]])]
    if k == 2:
        return _all(out, turn=-38, dx=-10, dy=-6) + [(1, [[52, 30], [76, 6], [84, -30]]), (1, [[66, 44], [96, 20]]),
                                                   (1, [[76, -54], [80, -60]]), (1, [[90, -70], [94, -76]])]
    return out + [(1, [[18, 50], [40, 92]])]


def television(k: int = 0) -> list:
    """An old television with rabbit-ear aerials: 0 the screen's lines glowing; 1 snow; 2 a heart on the screen;
    3 switched off, a dot dying in the middle."""
    k %= 4
    box = [[-92, -62], [92, -62], [92, 58], [-92, 58], [-92, -62]]
    screen = [[-72, -44], [44, -44], [50, -38], [50, 40], [44, 46], [-72, 46], [-78, 40], [-78, -38], [-72, -44]]
    knobs = [(1, [[70, y + 4], [74, y], [70, y - 4], [66, y], [70, y + 4]]) for y in (26, -10)]
    out = [(0, box), (0, screen), (0, [[-48, 98], [0, 58], [44, 100]])] + knobs + \
          [(0, [[-62, -62], [-74, -84]]), (0, [[62, -62], [74, -84]])]
    if k == 0:
        return out + [(1, [[-64, y], [36, y]]) for y in (24, 0, -24)]
    if k == 1:
        return out + [(1, [[-66, 30], [-44, 8], [-30, 30], [-10, -10], [6, 24], [20, -28], [36, 14]]),
                      (1, [[-64, -26], [-40, -14], [-20, -34]])]
    if k == 2:
        return out + [(1, [[-14, -28], [-44, 0], [-44, 20], [-30, 30], [-14, 20], [2, 30], [16, 20], [16, 0], [-14, -28]])]
    return out + [(1, [[-16, 0], [-12, 2], [-12, -2], [-16, 0]])]


def shirt(k: int = 0) -> list:
    """A short-sleeved shirt with a collar and buttons: 0 laid flat; 1 on a hanger, swinging."""
    body = [[-30, 80], [-96, 40], [-74, 6], [-50, 22], [-50, -90], [50, -90], [50, 22], [74, 6], [96, 40], [30, 80]]
    parts = [(0, body), (0, [[-30, 80], [-14, 56], [0, 72], [14, 56], [30, 80]]), (1, [[0, 72], [0, -84]])] + \
            [(1, [[-6, y], [6, y]]) for y in (40, 4, -32)]
    if k % 2:
        parts = _all(parts, scale=0.86, dy=-14, turn=8) + [(1, [[0, 76], [0, 92], [10, 100], [18, 92]])]
    return parts


def pint(k: int = 0) -> list:
    """A pint of beer with a head of foam: 0 standing, bubbles rising; 1 raised and tipped, the foam slopping over."""
    foam = [[-50, 62], [-50, 78], [-34, 92], [-14, 86], [4, 98], [24, 88], [42, 94], [52, 76], [50, 62]]
    parts = [(0, [[-46, 70], [-36, -92], [36, -92], [46, 70]]), (1, foam), (0, [[-46, 60], [46, 60]])] + \
            [(1, [[x, y], [x + 3, y + 6]]) for x, y in ((-14, -50), (10, -16), (-6, 20))]
    if k % 2:
        parts = _all(parts, turn=-22, dy=-8) + [(1, [[64, 72], [74, 50], [70, 30]]), (1, [[82, 20], [86, 12]])]
    return parts


def hand_mirror(k: int = 0) -> list:
    """A hand mirror: 0 the glass with a sheen on it; 1 a glint across it and a twinkle off its rim."""
    out = [(0, _arc(0, 30, 56, 66, 270, 630, 14)), (0, [[-10, -36], [-12, -96], [12, -96], [10, -36]]),
           (1, _arc(0, 30, 44, 54, 100, 160, 3))]
    if k % 2:
        out += [(1, [[-30, 0], [22, 62]]), (1, [[-14, -14], [36, 46]]), (1, [[70, 80], [70, 100]]), (1, [[60, 90], [80, 90]])]
    return out


PICTURES = {
    "cocktail": icons.Icon(cocktail, 4, {11: 90}, "a cocktail glass: full with an umbrella, half drunk, tipped over spilling, empty"),
    "television": icons.Icon(television, 4, {11: 60}, "an old television: lines glowing, snow, a heart on the screen, switched off"),
    "shirt": icons.Icon(shirt, 2, {11: 90}, "a shirt laid flat, then on a hanger, swinging"),
    "pint": icons.Icon(pint, 2, {11: 90}, "a pint of beer with a head of foam, then raised and tipped, the foam slopping over"),
    "hand_mirror": icons.Icon(hand_mirror, 2, {8: 150}, "a hand mirror, then a glint across it; turns like a coin"),
}
icons.add(PICTURES, {"cocktail": (3, {"party", "drink", "story"}), "television": (2, {"home", "story", "calm"}),
                     "shirt": (2, {"story", "clothes", "calm"}), "pint": (3, {"party", "drink"}),
                     "hand_mirror": (2, {"story", "calm", "self"})})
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


def word(text: str, scheme: str, budget: int, height: float = 180, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, one colour (or a colour a letter, in the plain font only), with what points there is room for.
    The Cursive face writes a short word as a neon sign; a long one, or one with too few points, falls back to the
    plain face."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def word_room(text: str, room: int, font: str = FONT) -> int:
    """Points for a word: all it needs to read whole, or what there is room for (never under its floor)."""
    return max(motion.floor_cost(text, font) + 8, min(motion.cost(text, font), room))


def sea(color: str = "blue", y: float = -290) -> list[list[int]]:
    """The horizon: one sheet of light low across the wall."""
    return motion.sheets((y,), color)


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
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[float, float]:
        """(bar, beat) of the line `role`'s onset, plus `beats`."""
        part = next(p for p, r in ROLE.items() if role.startswith(r))
        n, beat, _ = ONSETS[part][int(role[1:])]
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
        """Beams on bar n + beat if they can be sent in time with a tenth of a second to spare (as motion.Score.fill:
        too long a list is thinned to every other step), noted in `missed` if not."""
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

    def say(self, n: float, beat: float, role: str, index: int, what: str, scheme: str, fallback, motion_=None,
            beside=None, height: float = 180, beside_names: tuple = (), extra=None, font: str = FONT) -> show.Cue | None:
        """Word `index` of the line sung at `role`, big and one colour, with `beside` (a picture, points) above it, or
        with `extra` (beams, points) round it, if there is room for both; or, with no lyrics page (or a word that
        stays off the wall), the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        room = min(150, self.room(bar(n, beat)) - SLACK)
        more = beside or extra or []
        if said and room - len(more) < motion.floor_cost(said, font) + 8:
            more, beside, extra = [], None, None                     # no room for the rest: the word alone, whole
        if said and room - len(more) >= max(24, motion.floor_cost(said, font) + 8):
            y = -80 if beside else 0
            points = word(said, scheme, min(motion.cost(said, font), room - len(more)), height if not beside else height * 0.85,
                          310, y=y, font=font) + more
            how = f" under {', '.join(beside_names)}" if beside else " in beams" if extra else ""
            return self.pic(n, beat, f"{what}: the line's word ({font}, {scheme}){how}", points, motion_ or {11: 80}, role=role,
                            text=said, names=beside_names if beside else ())
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title word, a different way each time it comes back: (points, motion, how, pictures). Always one colour
    for the whole word (the Cursive face is a neon sign; colour a letter would break it), whole, with only a few
    lines round it, so it reads."""
    m = motion
    room = min(room, 150)
    if k == 0:
        glass = P("cocktail", 0, ("cyan", "blue"), 70, x=230, y=-190)
        return (word(WORD, "cyan", word_room(WORD, room - len(glass)), 200, 300, y=40) + glass, {11: 90},
                "a neon sign over the bar, the glass under it (Cursive, cyan)", ("cocktail",))
    if k == 1:
        glass = P("cocktail", 0, ("white", "blue"), 80, y=-215)
        rays = m.rays_round(8, "blue", 280, 335, 0.8)
        return (word(WORD, "white", word_room(WORD, room - len(glass) - len(rays)), 190, 300, y=60) + glass + rays, {11: 150},
                "over the full glass in a ring of rays (Cursive, white)", ("cocktail",))
    if k == 2:
        line = sea("cyan", -200) + P("sun", 0, ("yellow", "red"), 60, x=230, y=-150)
        return (word(WORD, "gold", word_room(WORD, room - len(line)), 190, 300, y=40) + line, {11: 140},
                "gold over a sea line at sunset (Cursive, gold)", ("sun",))
    fans = m.corner_fans(3, ("red", "green", "purple"), 0.45)
    return (word(WORD, "white", word_room(WORD, room - len(fans)), 190, 300, y=110) + fans, {11: 200},
            "white between fans of beams in every colour (Cursive, white)", ())


def door_word(k: int, said: str | None, room: int, shut: bool) -> tuple[list[list[int]], dict, str, tuple]:
    """A door for each of the two questions: the picture alone the first time; the second time (the second verse)
    the same door the other way round, in blue, with the line's word beside it if there is room."""
    colors = (("white", "purple"), ("cyan", "blue"))[k]
    door = P("door", 0 if shut else 2, colors, 190 if not said else 150, x=0 if not said else -190, mirror=bool(k))
    how = f"a door {'shut' if shut else 'wide open'}" + ("" if k == 0 else " again, the other way round, in blue")
    if said and room - len(door) >= motion.floor_cost(said, FONT) + 8:
        text = word(said, ("violet", "cyan")[k], min(motion.cost(said, FONT), room - len(door)), 170, 260, x=110)
        return (door + text, {11: 120}, how + ", the line's word beside it", ("door",))
    return (door, {11: 120}, how, ("door",))


def sweep(s: Score, drop: int, n: float, beat: float, look_id: str, label: str, colors: tuple, specs: list[tuple],
          beats: float, plain: str) -> None:
    """One slot between pictures in a drop: a haze sweep (a frame of long beams moving through the air, `label`) if
    this drop drew one (HAZE_SWEEPS), else the beam list `specs` (`plain`)."""
    if HAZE_SWEEPS[drop]:
        s.lib(n, beat, look_id, f"{label}, haze sweep", colors=colors)
    else:
        s.lit(n, plain, specs, beats, beat=beat)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-7: THE HAZE SECTION. No picture on the wall: beams in the air over the night sea, blue and cyan, few
    points and long lines: one beam sweeping the room, a cone breathing, a harp, a corkscrew, a tunnel, a gateway."""
    m = motion
    bc = ("blue", "cyan")
    s.lib(0, 0, "reel:one_beam", "Intro, haze: one beam sweeping slowly round the room, cyan", beats=6, recolor=(CYAN,))
    s.lit(1, "Intro, haze: two sheets of light scissoring, blue and cyan", m.twin(BLUE, CYAN, 0), 2.5, beat=2.5)
    s.lib(2, 1, "haze:breathing_cone", "Intro, haze: a cone of light breathing, cyan", colors=("cyan", "white"))
    s.lit(2, "Intro, haze: a sheet of light swept across the room, cyan", m.sweep(CYAN, WHITE, 0), 2.5, beat=3.5)
    s.lib(3, 2, "haze:laser_harp", "Intro, haze: a harp of beams swaying, cyan and blue", colors=("cyan", "blue"))
    s.lib(4, 1, "haze:corkscrew", "Intro, haze: a corkscrew of beams turning, blue", colors=bc)
    s.lit(4, "Intro, haze: a fan thrown slowly side to side, cyan and blue", m.fan_scan(CYAN, BLUE, 1), 2.5, beat=3.5)
    s.lib(5, 2, "haze:tunnel", "Intro, haze: a tunnel of light breathing, blue and cyan", colors=bc)
    s.lit(6, "Intro, haze: rails of light rolling past, blue and white", m.rails(BLUE, WHITE, 0), 2.5, beat=1)
    s.lib(6, 3.5, "haze:gateway", "Intro, haze: a gateway of light opening, cyan", colors=("cyan", "white"))
    s.lit(7, "Intro, haze: the cone again, blue, turning", busy(m.iris(BLUE, CYAN, 0))[:12], 2.5, beat=2)


def _bar(s: Score) -> None:
    """Bars 8-14: the bar by the sea, cyan and violet. The A-Knot draws itself in over the sea line, the motif far
    off beside the A-Knot in a ring of rays, the title as a neon sign."""
    m = motion
    cv = ("cyan", "purple")
    s.pic(8, 0, "Intro: the A-Knot draws itself in over the sea, cyan", art.fit_point_budget(brand.knot_partial(0.6, "cyan"), 64) + sea("blue"),
          {11: 120}, names=("knot",))
    s.lit(8, "Intro: waves of light rolling, cyan and blue", busy(m.liquid(CYAN, 0))[:12], 2.5, beat=2.5)
    s.lib(9, 1.5, "reel:wavy_ring", "Intro: a ring of light rippling like water, violet", colors=("purple", "cyan"))
    s.pic(10, 0, "Intro: THE MOTIF far off: the glass, small, the A-Knot beside it, in a ring of cyan rays",
          P("cocktail", 0, ("white", "cyan"), 90, x=-140, y=-10) + art.shift(brand.knot("white", size=240, budget=44), dx=120) +
          m.rays_round(10, "cyan", 270, 335),
          {11: 120}, names=("cocktail", "knot"))
    s.lib(11, 0, "geo:lissajous_knot", "Intro: a knot of light turning over, violet and cyan", colors=cv)
    points, motion_, how, names = the_word(0, s.room(bar(12, 1)) - SLACK)
    s.pic(12, 1, f"Intro: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.lit(13, "Intro: a ladder of beams climbing, cyan and violet", busy(m.ladder(CYAN, VIOLET, 0))[:12], 2.5, beat=0)
    s.lib(13, 2.5, "logo:knot_viewfinder", "Intro: the A-Knot in a viewfinder, cyan and violet", colors=cv, names=("knot",))
    s.lit(14, "Intro: the beams thin out, a star, a cross, a V, one sheet", m.take_away(VIOLET, WHITE), 4, beat=1.5)


def _verse(s: Score) -> None:
    """Bars 15-31: the first verse, the television's light (violet and white, a little cyan): a picture on each line,
    its word or its next picture on the line's second half, beams between."""
    m = motion
    vw = ("purple", "white")
    s.lib(15, 1.5, "seq:ripple", "Verse: ripples spreading, violet", beats=4, recolor=(VIOLET, WHITE))
    s.pic(*s.on("v0"), "Verse, line 1: a shirt, laid out", P("shirt", 0, ("white", "purple"), 220), {11: 90}, role="v0", names=("shirt",))
    s.say(*s.on("v0", 4.75), "v0", -1, "Verse, line 1", "violet",
          ("Verse, line 1: the shirt on a hanger, swinging", P("shirt", 1, ("white", "purple"), 240), {11: 140}, ("shirt",)), {11: 110})
    s.pic(*s.on("v1"), "Verse, line 2: a television glowing in a ring of violet light", P("television", 0, ("white", "purple"), 190) +
          m.rays_round(12, "purple", 250, 335), {11: 70}, role="v1", names=("television",))
    s.pic(*s.on("v1", 4.75), "Verse, line 2: a heart on the television's screen", P("television", 2, ("white", "red"), 230), {11: 110},
          role="v1", names=("television", "heart"))
    points, motion_, how, names = door_word(0, None, 0, True)
    s.pic(*s.on("v2"), f"Verse, line 3: {how}", points, motion_, role="v2", names=names)
    points, motion_, how, names = door_word(0, s.key("v3"), s.room(bar(*s.on("v3"))) - SLACK, False)
    s.pic(*s.on("v3"), f"Verse, line 4: {how}", points, motion_, role="v3", names=names, text=s.key("v3") if "word" in how else None)
    s.lit(21, "Verse: light blooming open, violet and white", m.bloom(VIOLET, WHITE, 1), 2.5, beat=2.0)
    s.pic(*s.on("v4"), "Verse, line 5: an eye opens", P("eye", 0, vw, 240), {11: 150}, role="v4", names=("eye",))
    s.pic(*s.on("v4", 3.5), "Verse, line 5: the eye looks about, in a ring of violet rays", P("eye", 1, vw, 180) +
          m.rays_round(8, "purple", 240, 320), {11: 150}, role="v4", names=("eye",))
    s.lit(23, "Verse: a cross clicking round, violet and cyan", m.cross_click(VIOLET, CYAN, 0), 1.25, beat=2.75)
    s.lib(24, 2, "geo:rose_5", "Verse: a rose of light breathing, violet and white", colors=vw)
    s.lit(25, "Verse: orbits, violet and cyan", busy(m.orbit(VIOLET, CYAN, 1))[:12], 4, beat=0.5)
    s.pic(*s.on("v5"), "Verse, line 6: the sun, a sliver on the sea line", P("sunset", 2, ("yellow", "purple"), 240), {11: 90},
          role="v5", names=("sunset",))
    s.say(*s.on("v5", 4.5), "v5", 6, "Verse, line 6", "gold",
          ("Verse, line 6: the sun up over the sea line, its rays out", P("sunset", 0, ("yellow", "purple"), 250), {11: 100}, ("sunset",)), {11: 110},
          beside=P("sunset", 1, ("yellow", "purple"), 90, y=200), beside_names=("sunset",))
    s.lit(28, "Verse: petals of light opening, violet and white", busy(m.bloom(VIOLET, WHITE, 0))[:12], 2.5, beat=1.5)
    s.pic(*s.on("v6"), "Verse, line 7: two people twirl, hand in hand", P("couple", 1, ("white", "purple"), 240) +
          m.rays_round(10, "cyan", 270, 335), {8: 160, 11: 60}, role="v6", names=("couple",))
    s.rise(30, "Riser: twelve beams strobing faster and faster, violet and white", lambda i: spec(m.STAR12, color=(VIOLET, WHITE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 3.5, 0.3, 0.1, beat=1.0)
    s.pic(*s.on("v7"), "Verse, line 8: a heart beating hard, in a ring of white rays", P("heart", 1, ("red", "white"), 200) +
          m.rays_round(12, "white", 250, 335), {11: 60}, role="v7", names=("heart",))


def _drop1(s: Score) -> None:
    """Bars 32-47: drop 1, curaçao blue (blue, cyan, white): the motif inside thirty beams; a picture on each line of the
    second verse and the title word; then a haze sweep straight after the drop hits; then the chopped riff: the A-Knot in echo, the glass half drunk."""
    m = motion
    cb, bw = ("cyan", "blue"), ("blue", "white")
    s.hit(32, "DROP 1: THE MOTIF: the glass full, inside thirty beams, white, cyan and blue",
          m.radial(30, ("white", "cyan", "white", "blue")) + P("cocktail", 0, ("white", "cyan"), 130), {6: 215}, names=("cocktail",))
    s.lit(32, "Drop 1: the lattice chase, cyan and white", busy(m.lattice(CYAN, WHITE, 1))[:12], 2, beat=2.5)
    s.pic(*s.on("d0"), "Drop 1, line 1: a mask smiling: the lie", P("mask", 0, ("white", "cyan"), 230), {11: 120}, role="d0", names=("mask",))
    s.lit(33, "Drop 1: gates rushing past, blue and cyan", busy(m.gate_rush(BLUE, CYAN, 0), "twist")[:12], 2, beat=3.0)
    sweep(s, 32, 34, 1, "haze:scanning_wall", "Drop 1: a wall of light scanning the room, cyan", ("cyan", "white"),
          m.weave(CYAN, WHITE, 1)[:8], 3.25, "Drop 1: beams weaving, cyan and white")
    s.pic(*s.on("d1"), "Drop 1, line 2: the sea air and a pint: two lines of swell, a pint of beer",
          P("pint", 0, ("white", "cyan"), 130, x=150, y=10) + P("wave", 1, cb, 150, x=-120, y=-40), {11: 140}, role="d1", names=("pint", "wave"))
    points, motion_, how, names = the_word(1, s.room(bar(*s.on("d1", 4.5))) - SLACK)
    s.pic(*s.on("d1", 4.5), f"Drop 1, line 2: '{WORD}' {how}", points, motion_, role="d1", names=names, text=WORD)
    points, motion_, how, names = door_word(1, s.key("d2"), s.room(bar(*s.on("d2"))) - SLACK, False)
    s.pic(*s.on("d2"), f"Drop 1, line 3: {how}", points, motion_, role="d2", names=names, text=s.key("d2") if "word" in how else None)
    s.pic(*s.on("d3"), "Drop 1, line 4: a palm tree swaying: the place", P("palm", 0, ("white", "cyan"), 250), {11: 150},
          role="d3", names=("palm",))
    s.lit(38, "Drop 1: four stars chasing, blue and white", busy(m.star_chase(BLUE, WHITE, 0))[:12], 2, beat=2)
    s.pic(*s.on("d4"), "Drop 1, line 5: two eyes looking", P("eyes", 0, ("white", "cyan"), 250), {11: 110}, role="d4", names=("eyes",))
    s.say(*s.on("d4", 2.5), "d4", 7, "Drop 1, line 5", "cyan",
          ("Drop 1, line 5: the eyes look the other way", P("eyes", 2, ("cyan", "white"), 260), {11: 150}, ("eyes",)), {11: 200})
    # bars 40-47: the chopped riff
    s.lib(40, 1.5, "geo:lissajous_5_4", "Drop 1: a lissajous of light turning, blue and cyan", colors=cb)
    s.lit(41, "Drop 1: rails rushing, cyan and white", busy(m.rails(CYAN, WHITE, 1), "twist")[:12], 2.5, beat=0)
    s.lit(41, "Drop 1: beams weaving, cyan and white", m.weave(CYAN, WHITE, 1)[:8], 2.5, beat=2.5)
    s.lib(42, 3, "logo:knot_echo", "Drop 1: the A-Knot seen in echo, zooming, cyan and blue", colors=cb, names=("knot",))
    s.lit(43, "Drop 1: curtains of beams scanning, blue and white", busy(m.curtain(BLUE, WHITE, 0), "flip")[:12], 3, beat=2)
    s.lib(44, 3, "geo:moire_flip", "Drop 1: moire of light flipping, blue and cyan", colors=bw)
    s.lit(45, "Drop 1: spirals of light, cyan", busy(m.spiral(CYAN, 0))[:12], 2.5, beat=1.5)
    s.pic(46, 0, "Drop 1: THE MOTIF: the glass half drunk, in a ring of blue rays", P("cocktail", 1, ("white", "cyan"), 220) +
          m.rays_round(10, "blue", 270, 335), {11: 150}, names=("cocktail",))
    s.lit(46, "Drop 1: the scissor, blue and cyan", busy(m.scissor(BLUE, CYAN, 0), "twist")[:12], 2.5, beat=2.5)
    s.lib(47, 1.5, "seq:star_morph", "Drop 1: a star morphing, cyan and white", beats=2.5, recolor=(CYAN, WHITE, BLUE))


def _groove(s: Score) -> None:
    """Bars 48-55: the groove, the beach bar (gold and cyan): the projector's own palm beach, the A-Knot in arcs of
    beams, the title word over the sea at sunset, a pint raised."""
    m = motion
    gc = ("yellow", "cyan")
    s.lib(48, 0, "prog:animation_a:35", "Groove: a palm beach (the projector's own animation), gold", beats=8, recolor=(GOLD,),
          names=("palm beach",))
    s.lib(50, 0, "logo:wall_arcs", "Groove: the A-Knot in arcs of beams, gold and cyan", colors=gc, names=("knot",))
    s.lit(50, "Groove: rails of light rolling, gold and cyan", busy(m.rails(GOLD, CYAN, 0))[:12], 2.5, beat=3)
    s.lit(51, "Groove: orbits, cyan and gold", busy(m.orbit(CYAN, GOLD, 1))[:12], 2.5, beat=1)
    points, motion_, how, names = the_word(2, s.room(bar(52, 0.5)) - SLACK)
    s.pic(52, 0.5, f"Groove: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.lit(53, "Groove: a woven lattice, gold and white", busy(m.weave(GOLD, WHITE, 0))[:12], 2.5, beat=0)
    s.pic(53, 2.5, "Groove: a pint raised, the foam slopping over", P("pint", 1, ("yellow", "white"), 230), {11: 150}, names=("pint",))
    s.lib(54, 1, "geo:horizon_grid_run", "Groove: a grid of light running to the horizon, gold and cyan", colors=gc)
    s.lit(54, "Groove: steps of light running, cyan and gold", busy(m.ladder(CYAN, GOLD, 1))[:12], 2.5, beat=3.5)
    s.lib(55, 2, "geo:nested_hexagons", "Groove: hexagons nested and swaying, gold and cyan", colors=gc)


def _bridge(s: Score) -> None:
    """Bars 56-71: the bridge, heartache (red and violet): a heart cracking, the glass spilt, a heart in two; a mirror
    and its glint; a mask smiling then frowning; a comet falling (the projector's own); then the rising sweep, beams
    in the haze climbing (violet and white), and the riser."""
    m = motion
    rv = ("red", "purple")
    s.pic(*s.on("b0"), "Bridge, line 1: a heart cracks down the middle", P("heart", 2, ("red", "white"), 220), {11: 90},
          role="b0", names=("heart",))
    s.lit(57, "Bridge: an iris of beams opening and closing, red and white", busy(m.iris(RED, WHITE, 1))[:12], 2, beat=1)
    s.pic(57, 3, "Bridge: THE MOTIF tipped over: the glass spilt, red", P("cocktail", 2, ("red", "white"), 230), {11: 120},
          role="b0", names=("cocktail",))
    s.say(*s.on("b0", 8.5), "b0", -1, "Bridge, line 1", "red",
          ("Bridge, line 1: the heart fallen in two", P("heart", 3, ("red", "purple"), 240), {11: 90}, ("heart",)), {11: 110},
          font="Futural")
    s.lit(59, "Bridge: a slow fan thrown side to side, violet and red", m.fan_scan(VIOLET, RED, 0), 2.5, beat=2.5)
    s.pic(*s.on("b1"), "Bridge, line 2: a hand mirror", P("hand_mirror", 0, ("white", "purple"), 230), {8: 150}, role="b1",
          names=("hand_mirror",))
    s.pic(*s.on("b1", 4.0), "Bridge, line 2: a glint across the mirror", P("hand_mirror", 1, ("white", "red"), 240), {8: 150},
          role="b1", names=("hand_mirror",))
    s.lib(62, 1.5, "seq:polygon_morph", "Bridge: a polygon morphing, violet and red", beats=4, recolor=(VIOLET, RED))
    s.pic(*s.on("b2"), "Bridge, line 3: a mask, smiling", P("mask", 0, ("white", "purple"), 230), {8: 150}, role="b2", names=("mask",))
    s.say(*s.on("b2", 4.25), "b2", -1, "Bridge, line 3", "violet",
          ("Bridge, line 3: the mask frowns", P("mask", 1, ("purple", "white"), 240), {8: 150}, ("mask",)), {11: 120},
          beside=P("mask", 1, ("purple", "white"), 80, y=210), beside_names=("mask",))
    # bars 64-71: the rising sweep, beams in the haze climbing
    vw = ("purple", "white")
    s.lib(65, 3, "reel:arcs", "Rise, haze: arcs of light rocking, violet and white", colors=vw)
    s.lib(66, 2, "haze:ladder_climb", "Rise, haze: a ladder of light climbing the room, violet and white", colors=vw)
    s.lib(*s.on("b3"), "prog:animation_a:23", "Bridge, line 4: a comet falling (the projector's own animation), white",
          beats=6, recolor=(WHITE,), names=("comet",), role="b3")
    s.say(69, 2.5, "b3", 6, "Bridge, line 4", "white",
          ("Bridge, line 4: a figure falling through rays", P("slump", 0, ("white", "purple"), 200) +
           m.rays_round(10, "purple", 250, 335), {11: 90}, ("slump",)), {11: 150},
          extra=m.rays_round(10, "purple", 280, 335))
    s.rise(70, "Riser: twelve beams strobing faster and faster, violet and white", lambda i: spec(m.STAR12, color=(VIOLET, WHITE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=230), 4.5, 0.3, 0.1, beat=1.5)


def _drop2(s: Score) -> None:
    """Bars 72-87: drop 2, the peak, in every colour: the motif in thirty beams of every colour, a toast, the
    television, the title word, the projector's hexagon tunnel, the A-Knot in a roundel, a twirl, a rose, the sun."""
    m, r = motion, motion.rainbow
    s.hit(72, "DROP 2, THE RAINBOW AT LAST: THE MOTIF: the glass full inside thirty beams in every colour",
          m.radial(30, SIX) + R("cocktail", 0, 130), {6: 230}, names=("cocktail",))
    s.lit(72, "Rainbow: the lattice in every colour", busy(r(m.lattice, 0))[:12], 2.5, beat=3)
    s.pic(74, 0, "Rainbow: THE MOTIF in a toast: the glass and a pint leaning together, every colour",
          R("cocktail", 0, 140, x=-110, turn=-14) + R("pint", 0, 130, x=120, turn=14), {11: 150}, names=("cocktail", "pint"))
    s.lit(74, "Rainbow: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8], 2.5, beat=2.5)
    points, motion_, how, names = the_word(3, s.room(bar(75, 2)) - SLACK)
    s.pic(75, 2, f"Rainbow: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.lib(76, 2, "prog:animation_a:46", "Rainbow: a flight down a hexagon tunnel (the projector's own animation)", beats=7,
          recolor=(CYAN,), names=("hexagon tunnel",))
    s.lit(78, "Rainbow: gates rushing past in every colour", busy(r(m.gate_rush, 0), "twist")[:12], 2, beat=2)
    s.pic(79, 0, "Rainbow: the television, a heart on its screen, every colour", R("television", 2, 230), {11: 120}, names=("television",))
    s.lib(80, 0, "logo:wall_ring", "Rainbow: the A-Knot in a ring of beams, every colour", colors=SIX, names=("knot",))
    sweep(s, 72, 80, 2.5, "haze:corkscrew", "Rainbow: a corkscrew of beams turning through the room, every colour",
          ("red", "gold", "green", "cyan", "blue", "violet"), busy(r(m.tunnel, 1), "twist")[:12], 4,
          "Rainbow: rings rushing out in every colour")
    s.pic(81, 2.5, "Rainbow: two people twirling, every colour", R("couple", 1, 250), {8: 170}, names=("couple",))
    s.lit(82, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12], 2, beat=1)
    s.lib(83, 0, "geo:cinquefoil", "Rainbow: a knot of five loops turning, every colour", colors=SIX)
    s.lit(83, "Rainbow: four stars chasing in every colour", busy(r(m.star_chase, 0))[:12], 2.5, beat=2.5)
    s.lib(84, 1, "seq:firework", "Rainbow: fireworks bursting, every colour", beats=4)
    s.pic(85, 2, "Rainbow: the shirt swinging on its hanger, every colour", R("shirt", 1, 240), {11: 150}, names=("shirt",))
    s.lit(86, "Rainbow: the woven lattice in every colour", busy(r(m.weave, 1))[:12], 2.5, beat=0.5)
    s.lib(86, 3, "geo:spiral_melt", "Rainbow: a spiral melting, every colour", colors=SIX)
    s.lit(87, "Rainbow: starbursts strobing, a colour a flash", m.strobe(m.burst(RAINBOW, 2))[:8], 2.5, beat=1.5)


def _daylight(s: Score) -> None:
    """Bars 88-95: the daylight, gold and white, answering the night of the intro: the sun up over the sea, the
    television switched off, the empty glass on the sand, the A-Knot in a gradient; one beam sweeping, gold."""
    m = motion
    gw = ("yellow", "white")
    s.pic(88, 0, "Daylight: the sun up over the sea, its rays turning", P("sun", 1, gw, 150, y=60) + sea("yellow", -230), {11: 120},
          names=("sun",))
    s.lit(88, "Daylight: rays of light turning, gold and white", m.orbit(GOLD, WHITE, 1), 2.5, beat=2.5)
    s.pic(89, 2, "Daylight: the television switched off, a dot dying on its screen", P("television", 3, gw, 220), {11: 110},
          names=("television",))
    s.pic(90, 2, "Daylight: THE MOTIF empty on the sand, the sun over it", P("cocktail", 3, gw, 170, y=-40) +
          P("sun", 0, ("yellow", "red"), 60, x=210, y=200) + sea("yellow", -250), {11: 120}, names=("cocktail", "sun"))
    s.lit(91, "Daylight: a slow fan thrown side to side, gold and white", m.fan_scan(GOLD, WHITE, 0), 2.5, beat=2)
    s.lib(92, 1, "logo:knot_gradient", "Daylight: the A-Knot in a gradient of light, gold and white", colors=gw, names=("knot",))
    s.lit(93, "Daylight: rails of light rolling, gold and white", m.rails(GOLD, WHITE, 1), 2.5, beat=0)
    s.lib(93, 2.5, "reel:single_beam", "Daylight, haze: one beam sweeping the room, gold", colors=("yellow",))
    s.lit(94, "Daylight: petals of light opening, gold and white", busy(m.bloom(GOLD, WHITE, 1))[:12], 2.5, beat=2)
    s.lib(95, 1, "reel:cross_curtain", "Daylight, haze: a cross of curtains turning, gold and white", colors=gw)


def _credits(s: Score) -> None:
    """Bars 96-103: the artist (two bars, then again on two lines), each breathing and swaying in fans of beams from
    the corners, then the title over the empty glass; dark before the song stops on bar 104."""
    m = motion
    s.pic(96, 0, f"Credit: '{CREDITS[0]}', cyan and white, in fans of beams (Futural, aqua)",
          m.lettering(CREDITS[0], "Futural", "aqua", 120, y=210, budget=CREDIT_BUDGET, width=330) + credit_fans(("blue", "cyan")),
          CREDIT_MOTION, text=CREDITS[0], names=(), least=0.5)
    s.lit(98, "Credits: rays of light turning, cyan and blue", busy(m.orbit(CYAN, BLUE, 0))[:12], 2.5, beat=0)
    s.pic(98, 3, "Credits: the A-Knot drawing itself in again, cyan", art.fit_point_budget(brand.knot_partial(0.9, "cyan"), 70) +
          m.rays_round(8, "blue", 270, 335), {11: 120}, names=("knot",))
    points = m.lettering(CREDIT_TITLE, "Futural", "champagne", 110, y=170, budget=CREDIT_BUDGET, width=330)
    s.pic(100, 0, f"The title: '{CREDIT_TITLE}' over the empty glass (Futural, gold and white)",
          points + P("cocktail", 3, ("cyan", "white"), 80, y=-170), CREDIT_MOTION, text=CREDIT_TITLE, names=("cocktail",), least=0.5)
    s.lit(102, "Title: the last fan of beams, gold and cyan", m.fan_scan(GOLD, CYAN, 1), 3, beat=0)
    s.pic(102, 3, "THE MOTIF at the end: the empty glass and the A-Knot, cyan", P("cocktail", 3, ("cyan", "white"), 160, x=-140) +
          art.shift(brand.knot("white", size=230, budget=40), dx=130), {11: 120}, names=("cocktail", "knot"))
    s.dark(bar(103, 3.5), "end")


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(5, colors, 0.7)


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: in the drops it
       turns like a coin (sideways and over the top in turn; gently in the bar of the intro) so the wall never stops
       between beam lists; elsewhere it sways (a warp of at least WARP_FLOOR). Words never turn (they must stay
       readable): they sway harder in the drops instead."""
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
        drop = coin and b >= DROPS[0]
        if not any(v >= 128 for v in c[6:11]):
            if coin and not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = coin
                turn += 1
            c[11] = max(c[11], WORD_SWAY if drop else WARP_FLOOR)
        cue.cnf = c


SCORE = (_intro, _bar, _verse, _drop1, _groove, _bridge, _drop2, _daylight, _credits)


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


def main(argv: list[str]) -> None:
    """python -m shows.tracks.cura_ao_blue [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/cura-ao-blue-icons.png"))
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
