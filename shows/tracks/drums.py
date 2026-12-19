"""Drums by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/drums.mp3, which git ignores), and neither are its words (a pasted
lyrics page at music/drums-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 131.999 BPM, the first downbeat at 0.018 s, so bar n starts at 0.018 + 1.81819 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts its first beat at 0.018 s and finds the downbeat on that beat
(its downbeat score 4.8 against 0.5 for any other beat of the four); the sub bass comes in exactly on the bar lines
of bars 32 and 104 (58.20 s and 189.11 s) after two bars with no bass at all (30-31 and 102-103), and drops out
exactly on bar 78 and bar 150. It is not double or half time: a house kick on every beat, four to the bar, and the
vocal tag lands once a bar. The analysis agrees (131.999, 0.018).

THE SONG, as whole bars (a house track built on a sampled Colombian reggaeton record: the producer's spoken tag,
chopped, in the builds; the record's four-line hook, slowed into four-bar phrases, over the first half of each
big drop; a two-bar riff for the second half). The track is two halves, the second a near copy of the first:

    bars   0-7    intro: a stab every other bar in the dark, nothing else
    bars   8-15   the pad and the hats come in
    bars  16-22   BUILD 1: the producer's tag, chopped, once a bar (on beat 3)
    bar   23      the bass drops out for a bar
    bars  24-29   the riff, the bass held back
    bars  30-31   no bass: the roll into the drop
    bars  32-47   DROP 1: the hook, a line every four bars (each starting on beat 4 of its bar)
    bars  48-63   DROP 2: the two-bar riff, no words
    bars  64-77   drop 2 flat out (a fill at 62-63 lifts it)
    bars  78-79   the bass drops out: the drop's tail
    bars  80-87   BREAKDOWN: the pad alone
    bars  88-94   BUILD 2: the tag again
    bars  95-101  the riff again (a bar's gap first)
    bars 102-103  no bass: the roll
    bars 104-119  DROP 3: the hook again
    bars 120-133  DROP 4: the riff (a fill at 134-135)
    bars 136-149  THE PEAK: the riff flat out after the fill (the biggest moment)
    bars 150-159  the bass drops out and the song fades away (290.9 s)

THE STORY the pictures tell. The record the track samples is a night out: she tells her boyfriend she is going to
sleep, does her make-up at half past midnight, turns her phone off and goes out; she has someone, but she goes out
when she likes; the night heats up and she dances; asked if she has a boyfriend, she says: it depends. And the
track is named for the producer's tag: the drums. The words are Spanish, so (the user's rule for songs not sung in
English) no lyric words go on the wall: the story is told in pictures, beams and the motif, and the only words are
the title's, DRUMS, which the tag says, and the credits.
  * THE MOTIF is a KICK DRUM with the A-Knot on its front skin, like a band's name on a bass drum. The intro's one
    beam becomes the A-Knot, which becomes the drum's skin (bar 6). Every drop lands on it, bigger each time: the
    kick drum in twelve beams, gold and blue (drop 1); the whole kit in sixteen, red and gold (drop 2); the kick
    throwing rings of sound in sixteen, blue and red (drop 3); the whole kit in the three colours of the flag in
    twenty (drop 4); at the peak the kick drum in every colour, the A-Knot on its skin, in twenty-four beams. At
    the end the sticks are laid crossed on the drum, the A-Knot comes off it and unwinds (the answer to the intro),
    one beam from the corner again, and the credits.
  * The intro's second half tells the start of the record's story in pictures (no words are sung there): the moon
    (bedtime), the clock at half past twelve, the mirror, the phone switched off.
  * The tag, chopped once a bar in both builds, is scored as drumming: two sticks crossed, raised, striking; the
    kick struck; the kit; a hand drum; a speaker throwing rings; then the word DRUMS on the last chop.
  * The hook, scored literally, two pictures a line (the line's first picture on its first word, the second a bar
    later on its second half), and a step on in its second pass: she has someone (two rings linked; then the stone
    glinting), she goes out when she likes (a door ajar; wide open with light in it); the night heating up (a
    thermometer climbing; boiling over) and her dancing (a figure jumping; a carnival dancer); the party lit (lips,
    a kiss; a heart floating up) and on fire (a fire leaning; throwing sparks); asked about a boyfriend (a couple
    hand in hand; twirling) it depends (the scales tipped one way, then the other).
  * DRUMS, the title word, comes back five times and never looks the same twice (`the_word`): white, shaken like a
    struck skin; gold on a drum's rim; violet over two crossed sticks; red in a ring of gold rays rolling up the
    wall; in every colour in a burst of rainbow beams at the peak.
  * The breakdown is the haze section: eight bars with no picture and no word, only beams in the haze (one sheet
    of light rippling, a corner beam, a double helix, fans, a vortex, crossing sticks of light, scissor planes,
    sheets above and below, a helix storm, a sunburst, a corkscrew, a harp, one sheet sweeping up into the build).

ITS OWN LOOK, what sets it apart from the other songs: the palette is the Colombian flag (gold, blue and red, the
record's own colours), kept apart a section at a time and only all three together in drop 4; the lettering is Times
Italic where the wire has room for it, always one colour (plain Futural where it hasn't, and for the credit); the
signature is THE KICK: beam lists that punch on every beat like a kick drum, full size on the beat and smaller in
the other colour on the off-beat (`kick`), drum ROLLS (lists that rattle on the sixteenths, `roll`), and rings
thrown off the drum (`skins`).
  * the A-Knot in many forms, never the same twice: drawing itself in (intro); on the kick drum's skin (intro, drop 1,
    drop 3, the peak, the end); at the end of a tunnel of rings, a drum seen down its shell (drop 1); in a hexagon
    (build 1); in a diamond, tumbling (drop 2); in a badge (build 2); in a gradient and framed by corner beams
    (drop 4); in every colour (the peak); unwinding (the end); over the artist's name;
  * the projector's own animations, full size: its dancer with sparks in drop 2 (she dances) and its lightning as
    build 2's big moment (the storm before drop 3);
  * line looks from the library that recent songs did not lean on (a ceiling and floor of light, a rolling swell, a
    sunburst, a lighthouse sheet, a galaxy, a clock hand ticking, a clock face, an iris, a curtain chase, rings
    falling away, blades, fans, scissor planes, rails, a triangle corridor, a seven-point star, a crackle, octagons, a
    gate rush, a weave, an X scissoring, a tunnel run, a cross turning into a star, a grid pulsing, a rotor,
    spirographs, a torus, a trefoil, an atom, roses, a target, waves in a storm, a star bursting, a warp, a
    double helix, a vortex, a helix storm; at the peak only, the many-coloured ones: rainbow crosses, fans and
    curtains, strobe cuts, a kaleidoscope, a supernova);
  * HAZE: the breakdown is the haze section; each drop gets a haze sweep between its pictures on a 1-in-3 draw
    seeded by the song and the drop's bar (`hazy`): this time drop 2.

COLOUR, a plan per section: deep blue and white for the intro (night); blue with gold creeping in through build 1;
gold and blue for drop 1; red and gold for drop 2, red and white as it goes flat out; ice blue, violet and white for
the breakdown; violet and gold for build 2; blue and red for drop 3; gold, blue and red, the flag, for drop 4;
THE WHOLE RAINBOW only from bar 136 (PEAK); gold and white for the end.

CREDITS: MPH under the A-Knot in a ring of rays, rising slowly up the wall; beams between; then the title, DRUMS, in
Times Italic for two bars; one beam from the corner, the intro's first look, as it fades out.

Where the words go: the vocal is a sample buried in a dense house mix, so its phrases were measured from the
harmonic part of the audio band-passed to the voice (350-2500 Hz) per half beat on the grid: the tag is a short
burst on beat 3 of every bar 16-22 and 88-94, and the hook's four phrases start on beat 4 of bars 32, 36, 40, 44
(and 104, 108, 112, 116), each running about three bars. The lyrics page is the whole sampled record (about a
hundred lines); this track sings only its tag and its hook, so those lines are taken by their place on the page
(PAGE) and the rest are noted as not sung here. Good to about a quarter of a beat; the user's review notes settle
the rest. `.venv/bin/python -m shows.tracks.drums --slots --no-words` prints where each line lands without its words.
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
from ..motion import (BLUE, GOLD, RED, VIOLET, WHITE, spec)

TITLE = "Drums"
ARTIST = "MPH"
CREDITS = ("MPH",)
AUDIO = "music/drums.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "drums-lyrics.txt"
DURATION = 290.9

BPM = 131.999
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.018                    # the first downbeat: the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: the night"), (8, "intro: the pad and the hats"), (16, "build 1: the tag, chopped"),
    (23, "build 1: the bass drops out"), (24, "build 1: the riff"), (30, "build 1: the roll"),
    (32, "DROP 1: the hook"), (48, "DROP 2: the riff"), (64, "drop 2: flat out"), (78, "the drop's tail"),
    (80, "breakdown: the haze"), (88, "build 2: the tag again"), (95, "build 2: the riff"), (102, "build 2: the roll"),
    (104, "DROP 3: the hook again"), (120, "DROP 4: the flag"), (136, "THE PEAK: RAINBOW"), (150, "the drums stop"),
    (154, "credits")]
DROPS = (32, 48, 104, 120, 136)              # bars whose downbeat lands out of the dark
PEAK = 136                                   # the rainbow waits for this bar
BLACKOUT = 0.72
HAZE_ODDS = 1 / 3                            # each drop gets a haze sweep between its pictures on this chance
HAZE_BARS = (80, 88)                         # the haze section: beams in the haze, no picture


def hazy(drop: int) -> bool:
    """Whether drop `drop` (its bar) gets a haze sweep: a 1-in-3 draw, the same every build (seeded by song and bar)."""
    return random.Random(f"{TITLE}:{drop}").random() < HAZE_ODDS


WORD = TITLE.upper()                          # the title word: the tag says it too
TITLE_WORDS = WORD
OWN_WORDS = (WORD,)                           # plus CREDITS: the only words that go on the wall (the song is in Spanish)
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word, first 8 hex: not spelt out
# here). The house guard against swearing and slurs, plus this record's words for bodies, sex, drink and drugs.
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc",
           "1223b8c3", "0cf7824f", "0d7dd9f4", "12c6f30b", "1c99c5a7", "1dd0e5bf", "281ffbf5", "39a54025", "3c9d2f09",
           "3ddbf460", "4924efac", "51baa9b9", "58421df0", "67ec34b9", "69bc185c", "72751eff", "7a46aa76", "7c53a26a",
           "7ef8aeff", "8096b51e", "81b2d6d1", "82edd314", "922af14a", "9bd2a94b", "a04f9640", "aca10ece", "ad7a5ca4",
           "b0e56bfd", "ba239d05", "c91949b6", "d527d5cc", "dcddffb2", "de2d4dba", "eda54815", "ef9e01bd", "f21742eb"}

# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)) of each phrase.
ONSETS = {
    "t": [(16 + i, 2.75, 1.25, 1) for i in range(7)],                 # build 1: the producer's tag, chopped
    "a": [(32 + 4 * k, 3.0, 13.0, 9 + k) for k in range(4)],          # drop 1: the hook (the page's first)
    "u": [(88 + i, 2.75, 1.25, 92) for i in range(7)],                # build 2: the tag (the page's last)
    "b": [(104 + 4 * k, 3.0, 13.0, 76 + k) for k in range(4)],        # drop 3: the hook (the page's last)
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1: the hook' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung phrase in time order: the tag, the hook, the tag, the hook."""
    return [Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
            for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)]


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/drums-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about the page. The page has no section headers and is the whole
    sampled record; its lines are dealt by their place on the page (PAGE), and the lines this track does not sing
    are noted (as one note). lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    rest = [k for k in range(len(lines)) if k not in set(PAGE.values())]
    notes = [f"{len(rest)} line(s) of the page are not sung in this track (not shown)"] if rest else []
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


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons._arc


def kick_drum(k: int = 0) -> list:
    """A kick (bass) drum seen from the front: its rim, the tension lugs round it and its two spurs, the skin left
    clear for a name or a mark. 0 the drum; 1 struck, the skin ringing (marks either side); 2 a pair of sticks laid
    crossed on top (the end of the night); 3 throwing rings of sound."""
    k %= 4
    out = [(0, _arc(0, 0, 84, 84, 0, 360, 14))]
    for i in range(6):
        a = math.radians(30 + 60 * i)
        out.append((1, [[84 * math.cos(a), 84 * math.sin(a)], [98 * math.cos(a), 98 * math.sin(a)]]))
    out += [(0, [[-52, -66], [-86, -100]]), (0, [[52, -66], [86, -100]])]
    if k == 1:
        out += [(1, _arc(0, 0, 112, 112, a0, a0 + 50, 3)) for a0 in (-25, 155)]
    elif k == 2:
        out += [(1, [[-96, 66], [90, 112]]), (1, [[96, 66], [-90, 112]])]
    elif k == 3:
        out += [(1, _arc(0, 0, r, r, 25, 155, 6)) for r in (110, 124)]
    return out


def drum_kit(k: int = 0) -> list:
    """A drum kit: the kick in the middle, a snare and a tom either side, the hi-hat on its stand and a crash
    cymbal. 0 at rest; 1 the snare struck and the crash hit (tipped, with marks); 2 the hats closed and the tom hit."""
    k %= 3
    out = [(0, _arc(0, -18, 25, 25, 0, 360, 12)),
           (0, _arc(-43, 6, 15, 4, 0, 360, 6)), (0, [[-58, 6], [-58, -12], [-28, -12], [-28, 6]]),
           (0, _arc(43, 2, 14, 4, 0, 360, 6)), (0, [[29, 2], [29, -20], [57, -20], [57, 2]]),
           (1, [[-76, -48], [-76, 28]])]
    gap = (6, 6, 1)[k]
    out += [(1, _arc(-76, 28, 15, 2.5, 0, 360, 6)), (1, [[-91, 28 + gap], [-61, 28 + gap]])]
    tip = (0, 9, 0)[k]
    out += [(1, [[75, -48], [75, 42]]), (1, [[55, 46 - tip], [95, 38 + tip]])]
    if k == 1:
        out += [(1, [[-43, 17], [-48, 28]]), (1, [[-37, 17], [-31, 28]]), (1, [[88, 51], [98, 58]])]
    if k == 2:
        out += [(1, [[43, 12], [43, 22]]), (1, [[35, 11], [31, 20]]), (1, [[51, 11], [55, 20]])]
    return out


def drumsticks(k: int = 0) -> list:
    """A pair of drumsticks: 0 crossed; 1 raised in a V; 2 brought down together, the marks of the strike where
    they meet; 3 a roll, each stick in two places at once."""
    k %= 4
    stick = lambda a, b: [(0, [a, b]), (1, _arc(b[0], b[1], 7, 7, 0, 360, 4))]
    if k == 0:
        return stick([-80, -90], [76, 86]) + stick([80, -90], [-76, 86])
    if k == 1:
        return stick([-20, -90], [-96, 80]) + stick([20, -90], [96, 80])
    if k == 2:
        return stick([-110, 70], [-10, -60]) + stick([110, 70], [10, -60]) + \
            [(1, [[-30, -80], [-50, -100]]), (1, [[0, -82], [0, -110]]), (1, [[30, -80], [50, -100]])]
    return stick([-100, 60], [-8, -50]) + [(0, [[-100, 90], [-30, -40]])] + stick([100, 60], [8, -50]) + [(0, [[100, 90], [30, -40]])]


PICTURES = {
    "kick_drum": icons.Icon(kick_drum, 4, {5: 215}, "a kick drum from the front, its skin clear for a mark: struck and "
                                                    "ringing, sticks laid on it, throwing rings of sound; pumps"),
    "drum_kit": icons.Icon(drum_kit, 3, {8: 160}, "a drum kit, kick, snare, tom, hi-hat and crash: the snare and crash hit, "
                                                  "then the hats closed and the tom; turns like a coin"),
    "drumsticks": icons.Icon(drumsticks, 4, {6: 170}, "a pair of drumsticks: crossed, raised, striking with marks, a roll; spins"),
}
icons.add(PICTURES, {"kick_drum": (4, {"music", "party", "beat"}), "drum_kit": (3, {"music", "party", "beat"}),
                     "drumsticks": (3, {"music", "party", "beat"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"hand_drum": "speaker", "samba_dancer": "dancer", "hand_mirror": "eye", "wall_clock": "stopwatch",
            "bonfire": "sparkle", "rings": "heart", "thermometer": "arrow", "lips": "heart", "scales": "question",
            "smartphone": "exclaim", "moon": "sparkles", "couple": "people"}


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        name = BORROWED[name]
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (the peak only)."""
    return P(name, k, SIX, size, each=True, **how)


def knot(colors: tuple = ("white",)) -> list:
    """The A-Knot mark itself (logo:knot), as points."""
    from .. import library
    return next(st for st in library.get("logo:knot").steps(grid=G, colors=colors) if st.points).points


def branded(k: int, colors: tuple, size: float = 200, mark: str = "white", each: bool = False) -> list[list[int]]:
    """The kick drum with the A-Knot on its front skin."""
    drum = R("kick_drum", k, size) if each else P("kick_drum", k, colors, size)
    return drum + art.shift(knot((mark,)), scale=0.42 * size / 200)


FONT = "Times Italic"                         # this song's hand where it fits; always one colour


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, with whatever points there is room for (a word too heavy for its room in the italic falls back
    to the plain hand: `motion.lettering` checks it stays readable)."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def hand(budget: int) -> str:
    """Which hand a word gets at this budget (for its label)."""
    return FONT if motion.readable(WORD, FONT, budget) else "Futural"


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

    def said(self, role: str) -> str | None:
        return self.slots[role].text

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

    def chop(self, role: str, what: str, points, motion_, names: tuple, beams: tuple | None) -> None:
        """A chop of the tag: its picture whole on the chop, then `beams` (label, a drawn look) two beats later, which
        leaves the next chop a bar on room for about sixty points."""
        n, b = self.on(role)
        self.pic(n, b, what, points, motion_, role=role, names=names)
        if beams:
            self.run(n + 1, beams[0], beams[1], 2.0, beat=round(b - 2, 2))

    def line(self, role: str, first: tuple, second: tuple, beams: tuple, more: tuple, last: tuple | None) -> None:
        """One hook line, four bars from beat 4 of its first: `first` (what, points, motion, names) whole on its first
        word, `second` a bar later on its second half, then two beam lists (label, specs) three and six beats after
        that, and `last` (label, drawn look) on the downbeat before the next line (None for the last line: the riser
        takes over)."""
        n, b = self.on(role)
        self.pic(n, b, first[0], first[1], first[2], role=role, names=first[3])
        self.pic(n + 1, b, second[0], second[1], second[2], role=role, names=second[3])
        if beams:
            self.run(n + 2, beams[0], beams[1], 3.0, beat=b - 1)
        if more:
            self.run(n + 3, more[0], more[1], 3.0, beat=b - 2)
        if last:
            self.run(n + 4, last[0], last[1], 3.0)

    def groove(self, n: int, frame: tuple, beams: tuple, more: tuple) -> show.Cue | None:
        """Two bars of the riff: a frame (label, points, motion[, names]) or a drawn look (label, (id, colours)) on
        the downbeat, a beam list (label, specs) on beat 4 and another chained on beat 2 of the next bar. Returns
        the frame's cue."""
        if isinstance(frame[1], list):
            cue = self.pic(n, 0, frame[0], frame[1], frame[2], names=frame[3] if len(frame) > 3 else ())
        else:
            cue = self.run(n, frame[0], frame[1], 3.0)
        self.run(n, beams[0], beams[1], 2.0, beat=3)
        self.run(n + 1, more[0], more[1], 3.0, beat=1)
        return cue


def halo(points: list, color: str, count: int = 8) -> list[list[int]]:
    """A picture in a ring of short rays (a quiet moment still moves: the ring turns and warps with it)."""
    return points + motion.rays_round(count, color, 255, 335)


# --- the signature: the kick, the roll and the skins --------------------------------------------------------------

def kick(shape: int, a: int, b: int, k: int = 0, group: str = "lines") -> list[tuple]:
    """THE KICK: beams that punch on every beat, full size in colour a on the beat and smaller in colour b on the
    off-beat, spinning one way or the other (8 steps: a bar of eighths)."""
    turn = (175, 230, 160, 215)[k % 4]
    return [spec(shape, group, color=(a, b)[i % 2], rotate=turn, size=(0, 120)[i % 2], zoom=(0, 150)[i % 2]) for i in range(8)]


def roll(shape: int, a: int, b: int, k: int = 0) -> list[tuple]:
    """A drum ROLL: the beams rattle on the sixteenths, lit and dark, the colour swapping (16 steps: a bar)."""
    out = []
    for i in range(8):
        out += [spec(shape, color=(a, b)[i % 2], rotate=(170, 225)[k % 2], size=4 * i), motion.OFF]
    return out


def skins(colors: tuple, rings: int = 3) -> tuple:
    """Rings thrown off a struck drum, drawn: ("points", points, motion), tumbling."""
    pts = []
    for i in range(rings):
        r = 110 + 95 * i
        pts += art.to_points([_arc(0, 0, r, r, 0, 360, 12)], art.COLORS[colors[i % len(colors)]], steps=2)
    return "points", pts, {7: 165, 8: 165}


def spin_star(count: int, colors: tuple, turn: str = "cw", inner: float = 0, outer: float = 335) -> tuple:
    """A star of beams drawn as a frame, spinning: ("points", points, motion)."""
    return "points", motion.radial(count, colors, outer, inner), {6: 175 if turn == "cw" else 230}


def fan(count: int, colors: tuple, spread: float = 70) -> tuple:
    """A fan of beams from the bottom of the wall, swinging (on the h-flip): ("points", points, motion)."""
    pts = []
    for i in range(count):
        a = math.radians(90 - spread + 2 * spread * i / max(1, count - 1))
        end = (330 * math.cos(a), -330 + 640 * math.sin(a))
        pts += motion.segs([((0, -330), (max(-335, min(335, end[0])), max(-335, min(335, end[1]))))], colors[i % len(colors)])
    return "points", pts, {8: 170}


def sticks_of_light(colors: tuple) -> tuple:
    """Two beams crossing from the bottom corners like a pair of sticks, scissoring: ("points", points, motion)."""
    return "points", motion.segs([((-330, -330), (330, 330))], colors[0]) + motion.segs([((330, -330), (-330, 330))], colors[-1]), {7: 170}


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """DRUMS, a different way each time, always one colour (a colour a letter only at the peak, in the plain hand):
    (points, motion, how)."""
    if k == 0:
        budget = max(50, min(150, room))
        return word(WORD, "white", budget, 200, 320), {11: 90}, f"in white {hand(budget)}, shaken like a struck skin"
    if k == 1:
        rim = art.to_points([_arc(0, 0, 320, 150, 0, 360, 14)], art.COLORS["blue"], steps=2)
        budget = max(50, min(140, room - len(rim)))
        return word(WORD, "gold", budget, 170, 300) + rim, {11: 150}, f"in gold {hand(budget)} on a drum's blue rim, rippling"
    if k == 2:
        sticks = P("drumsticks", 0, ("yellow", "white"), 150)
        budget = max(50, min(140, room - len(sticks)))
        return sticks + word(WORD, "violet", budget, 170, 300), {11: 110}, \
            f"in violet {hand(budget)} over two crossed sticks, gold"
    if k == 3:
        rays = motion.rays_round(12, "yellow", 255, 335)
        budget = max(50, min(140, room - len(rays)))
        return word(WORD, "red", budget, 160, 300, y=-40) + rays, {10: 140}, \
            f"in red {hand(budget)} in a ring of twelve gold rays, rolling up the wall"
    burst = motion.radial(12, SIX, 330, 250)
    return motion.lettering(WORD, "Futural", "rainbow", 190, budget=max(40, min(100, room - len(burst))), width=300) + burst, \
        {6: 150}, "a colour a letter in a burst of twelve rainbow beams, turning (Futural)"


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-15: the night. A stab every other bar in the dark: one sheet of light, a ceiling and floor of light, a
    swell; the A-Knot draws itself in and becomes the skin of a kick drum. Then the pad and the hats: the start of the
    record's story told in pictures (the moon, the clock at half past twelve, the mirror, the phone switched off),
    beams between them. Deep blue and white."""
    night = ("blue", "white")
    s.dark(-1.6, "dark")
    s.look(0, 0, "reel:one_beam", "Intro: one sheet of light turning a notch a beat, blue", 4, colors=night)
    s.look(1, 0, "reel:single_beam", "Intro: one beam from the corner, sweeping across the haze", 4, colors=night, motion_={9: 185, 11: 80})
    s.look(2, 0, "haze:ceiling_and_floor", "Intro: a ceiling and a floor of light, swelling, blue", 4, colors=night,
           motion_={11: 130, 9: 165})
    s.look(3, 0, "haze:rolling_swell", "Intro: a swell of beams rolling across the haze, blue and white", 4, colors=night,
           motion_={9: 185, 11: 90})
    s.pic(4, 0, "Intro: the A-Knot draws itself in, half of it, white (brand.knot_partial)", brand.knot_partial(0.55, "white"),
          {6: 160}, names=("knot",))
    s.look(5, 0, "haze:sunburst_breathe", "Intro: a sunburst of beams breathing, turning, blue", 4, colors=night,
           motion_={6: 175, 7: 150})
    s.pic(6, 0, "Intro: the A-Knot becomes the skin of a KICK DRUM, blue and white", branded(0, night, 190), {11: 60, 6: 170},
          names=("kick_drum", "knot"))
    s.look(7, 0, "seq:lighthouse", "Intro: one white sheet turning slowly like a lighthouse", 4, colors=night)
    story = [("the moon and two stars twinkling: bedtime, she says", P("moon", 1, ("white", "blue"), 180), {11: 60, 6: 160}, ("moon",)),
             ("a clock at half past twelve", P("wall_clock", 2, ("white", "blue"), 180), {8: 170}, ("wall_clock",)),
             ("a hand mirror: the make-up goes on", P("hand_mirror", 1, ("white", "blue"), 180), {11: 90, 6: 160}, ("hand_mirror",)),
             ("the phone, struck through: switched off", P("smartphone", 2, ("white", "blue"), 180), {11: 80, 6: 160}, ("smartphone",))]
    lists = [("Intro: a galaxy drawing itself, spinning up, blue", ("seq:galaxy", night)),
             ("Intro: a star ticking round like a clock hand, white", ("seq:tick_tock", ("white", "blue"))),
             ("Intro: rings collapsing into the distance, blue", ("seq:tunnel_fall", night)),
             ("Intro: a ring closing faster and faster, an iris, blue", ("seq:iris", night))]
    more = [("Intro: a curtain of beams, the colour stepping on the beat", ("reel:curtain_chase", night)),
            ("Intro: twelve markers ticking round, a clock face", ("seq:seconds_ring", night)),
            ("Intro: a cross of two sheets turning, blades", ("seq:blade_duel", night)),
            ("Intro: the beams rattle, a roll, blue and white", roll(motion.STAR8, BLUE, WHITE))]
    for i, (what, pts, mo, names) in enumerate(story):
        n = 8 + 2 * i
        s.pic(n, 0, f"Intro, the story: {what}, in a ring of blue rays, turning", halo(pts, "blue", 8), mo, names=names)
        s.run(n, lists[i][0], lists[i][1], 2.0, beat=3)
        s.run(n + 1, more[i][0], more[i][1], 3.0 if i < 3 else 2.0, beat=1)


def _riser(s: Score, n: int, colours: tuple, named: str, beats: float = 4.4, beat: float = 2.0, k: int = 0) -> None:
    """A riser into the drop: a drum roll that tightens, strobes accelerating from beat `beat` of bar n."""
    shape = (motion.STAR12, motion.STAR8, motion.STAR5, motion.STAR7, motion.STAR12)[k % 5]
    s.rise(n, f"Riser: the roll, the star strobing faster and faster, {named}",
           lambda i: spec(shape, color=colours[i % len(colours)], rotate=(64 - 7 * i) % 65, zoom=230), beats, 0.3, 0.1, beat=beat)


def _build1(s: Score) -> None:
    """Bars 16-31: the tag, chopped once a bar: drumming (two sticks crossed, raised, striking; the kick struck; the
    kit; a hand drum), a drawn beam look in the haze two beats after each; DRUMS on the last chop. The bass drops out
    for a bar; the riff, the A-Knot in a hexagon, beams; the roll into drop 1. Blue, gold creeping in."""
    hue = ("blue", "yellow")
    chops = [("The tag: two drumsticks crossed, spinning, blue", P("drumsticks", 0, ("blue", "white"), 220), {6: 170}, ("drumsticks",),
              ("Build: a fan of beams swinging in the haze, blue", ("haze:fan_swing", ("blue", "white")))),
             ("The tag: the sticks raised, spinning", P("drumsticks", 1, ("blue", "white"), 220), {6: 185}, ("drumsticks",),
              ("Build: scissor planes of light, blue", ("haze:scissor_planes", ("blue", "white")))),
             ("The tag: the sticks strike, the marks of the hit", P("drumsticks", 2, ("white", "yellow"), 220), {11: 60, 6: 150}, ("drumsticks",),
              ("Build: rails, sheets above and below", ("reel:rails", ("blue", "yellow")))),
             ("The tag: the kick drum struck, its skin ringing", P("kick_drum", 1, hue, 200), {11: 40, 6: 150}, ("kick_drum",),
              ("Build: a corridor of triangles swinging in the haze", ("haze:triangle_corridor", ("blue", "white")))),
             ("The tag: the whole kit, turning like a coin", P("drum_kit", 0, hue, 320), {8: 160}, ("drum_kit",),
              ("Build: a seven-point star of light, turning like a coin, gold", ("geo:star_7_3", ("yellow", "blue")))),
             ("The tag: a hand drum, the hand striking the skin", P("hand_drum", 1, ("yellow", "blue"), 200), {11: 140}, ("hand_drum",), None)]
    for i, (what, pts, mo, names, beams) in enumerate(chops):
        s.chop(f"t{i}", what, pts, mo, names, beams)
    n, b = s.on("t6")
    pts, mo, how = the_word(0, s.room(bar(n, b)) - SLACK)
    s.pic(n, b, f"The tag, its last chop: '{WORD}' {how}", pts, mo, role="t6", names=(), text=WORD)
    s.run(23, "The bass drops out: white starbursts popping, a crackle", ("seq:crackle", ("white", "yellow")), 2.0, beat=1.8)
    s.groove(24, ("The riff: the kit, the snare and the crash hit, in a ring of gold rays", halo(P("drum_kit", 1, hue, 240), "yellow"), {8: 165}, ("drum_kit",)),
             ("Build: octagons rushing at you on the eighths, blue", ("reel:gate_rush", hue)),
             ("Build: a twisting polygon tunnel", ("seq:octagon_gate", hue)))
    s.groove(26, ("The riff: the A-Knot in a hexagon, turning, gold", ("logo:knot_hexagon", ("yellow", "blue"))),
             ("Build: a curtain woven into a lattice, blue and gold", ("reel:weave", hue)),
             ("Build: THE KICK, a star punching on every beat, blue and gold", kick(motion.STAR8, BLUE, GOLD, 0)))
    s.groove(28, ("The riff: a speaker throwing rings of sound", P("speaker", 2, hue, 200), {11: 40, 6: 160}, ("speaker",)),
             ("Build: an X opening and closing on the beat", ("reel:scissor", hue)),
             ("Build: rings rushing past, a tunnel run", ("seq:tunnel_run", ("yellow", "blue"))))
    _riser(s, 30, (BLUE, GOLD, WHITE), "blue, gold and white", 6.0, 0.5, k=0)


def _hook(s: Score, prefix: str, hue: tuple, again: bool, beams: list, more: list, lasts: list) -> None:
    """The hook's four lines, four bars each, two pictures a line (a step on in the second pass). No lyric words go
    up: the song is in Spanish, so the pictures tell it."""
    a = int(again)
    pics = [(("She has someone: two rings, " + ("the stone glinting" if again else "linked") + ", turning like a coin",
              P("rings", a, hue, 200), {8: 165 + 30 * a}, ("rings",)),
             ("She goes out when she likes: the door " + ("wide open, light in it" if again else "ajar") + ", in a ring of rays",
              halo(P("door", 1 + a, hue, 200), hue[0]), {11: 60, 6: 140}, ("door",))),
            (("The night heats up: a thermometer " + ("boiling over" if again else "climbing") + ", in a ring of rays",
              halo(P("thermometer", 3 if again else 1, hue, 200), hue[1]), {11: 60, 6: 150}, ("thermometer",)),
             ("She dances: a carnival dancer, hips swung out, warping", P("samba_dancer", 1, hue, 220), {11: 150}, ("samba_dancer",))
             if again else ("She dances: a figure jumping, spinning", P("dancer", 3, hue, 230), {6: 170}, ("dancer",))),
            (("The party: lips, " + ("puckered, a heart floating up" if again else "a kiss") + ", warping",
              P("lips", a, hue, 210), {11: 90 + 50 * a}, ("lips",)),
             ("The party is lit: a fire" + (" throwing sparks" if again else ", tall and leaning") + ", in sixteen beams",
              P("bonfire", 1 + a, hue, 180) + motion.radial(16, hue, 335, 250), {6: 160, 11: 50}, ("bonfire",))),
            (("Asked if she has a boyfriend: a couple " + ("twirling" if again else "hand in hand") + ", turning like a coin",
              P("couple", a, hue, 210), {8: 165 + 30 * a}, ("couple",)),
             ("It depends: the scales tipped " + ("the other way" if again else "one way") + ", in a ring of rays, warping",
              halo(P("scales", 1, hue, 210, mirror=again), hue[1], 10), {11: 70, 6: 140}, ("scales",)))]
    pics = [tuple(_spun(p, hue) for p in pair) for pair in pics]
    for k, (first, second) in enumerate(pics):
        s.line(f"{prefix}{k}", first, second, *((beams[k], more[k], lasts[k]) if k < 3 else (None, None, None)))


def _spun(pic: tuple, hue: tuple) -> tuple:
    """A hook picture made to move in a drop: spinning, inside a ring of ten beams (a picture already in rays or
    beams keeps those)."""
    what, pts, mo, names = pic
    if "rays" not in what and "beams" not in what:
        what, pts = what + ", in a ring of ten beams", pts + motion.radial(10, hue, 335, 268)
    return what + ", spinning", pts, {**mo, 6: max(mo.get(6, 0), 175)}, names


def _drop1(s: Score) -> None:
    """Bars 32-47: DROP 1, the hook, gold and blue. THE KICK DRUM, the A-Knot on its skin, in twelve beams on the
    downbeat; two pictures a line; the kick's punching beams and library looks between; the A-Knot down a tunnel of
    rings (a drum seen down its shell); DRUMS on a drum's rim; the roll into drop 2."""
    m = motion
    hue = ("yellow", "blue")
    s.hit(32, "DROP 1: THE KICK DRUM, the A-Knot on its skin, in twelve beams, gold and blue",
          branded(1, hue, 170, "white") + m.radial(12, hue, 335, 235), {6: 170}, names=("kick_drum", "knot"))
    beams = [("Drop 1: THE KICK, a twelve-point star punching on every beat, gold and blue", kick(m.STAR12, GOLD, BLUE, 1)),
             ("Drop 1: a star exploding from a point, then clicking round", ("reel:star_burst", hue)),
             ("Drop 1: a cross turning into a star, gold and blue", ("seq:cross_to_star", hue))]
    more = [("Drop 1: a spirograph of light tumbling, gold", ("geo:spirograph_7_2", ("yellow", "blue"))),
            ("Drop 1: THE KICK, an eight-point star punching, blue and gold", kick(m.STAR8, BLUE, GOLD, 2)),
            ("Drop 1: an atom of light turning like a coin, blue", ("geo:atom", ("blue", "yellow")))]
    rim = the_word(1, 118)
    lasts = [("Drop 1: the A-Knot at the end of a tunnel of rings, a drum seen down its shell", ("logo:knot_target", ("yellow", "blue"))),
             ("Drop 1: rings thrown off the drum, tumbling, gold and blue", skins(("yellow", "blue", "white"))),
             (f"Drop 1: '{WORD}' {rim[2]}", ("points", rim[0], rim[1]))]
    _hook(s, "a", hue, False, beams, more, lasts)
    word_cue = next(c for c in s.cues if abs(c.at - bar(44)) < 1e-6)
    word_cue.text = WORD
    _riser(s, 46, (GOLD, RED, WHITE), "gold, red and white", 5.0, 2.0, k=1)


def _drop2(s: Score) -> None:
    """Bars 48-79: DROP 2, the riff, red and gold. THE KIT in sixteen beams; the kick's beams; the A-Knot in a diamond;
    the projector's own dancer with sparks for two bars (she dances); this drop's haze draw: beams sweeping across the
    room between the pictures; flat out from bar 64 in red and white; the tail as the bass goes."""
    m = motion
    hue = ("red", "yellow")
    s.hit(48, "DROP 2: THE KIT, the snare and crash hit, in sixteen beams, red and gold",
          P("drum_kit", 1, hue, 260) + m.radial(16, hue, 335, 250), {8: 170}, names=("drum_kit",))
    s.run(48, "Drop 2: THE KICK, a seven-point star punching on every beat, red and gold", kick(m.STAR7, RED, GOLD, 0), 2.0, beat=3)
    s.run(49, "Drop 2: a starburst rushing at you, hyperspace", ("seq:warp", hue), 3.0, beat=1)
    s.groove(50, ("Drop 2: the sticks strike, the marks of the hit, in a ring of rays", halo(P("drumsticks", 2, hue, 190), "yellow"), {6: 175}, ("drumsticks",)),
             ("Drop 2: rings rushing outwards, two a beat", ("reel:tunnel", hue)),
             ("Drop 2: THE KICK, a pentagon punching, gold and red", kick(m.PENTAGON, GOLD, RED, 1)))
    s.groove(52, ("Drop 2: the A-Knot in a diamond, tumbling, red", ("logo:knot_diamond", ("red", "yellow"))),
             ("Drop 2: a curtain of beams, the colour stepping on the beat", ("reel:curtain_chase", hue)),
             ("Drop 2: the roll, the stars rattling on the sixteenths", roll(m.STAR12, RED, GOLD, 0)))
    s.groove(54, ("Drop 2: a rose of light turning like a coin, red", ("geo:rose_4", ("red", "yellow"))),
             ("Drop 2: a grid of beams pulsing, gold and red", ("seq:pulse_grid", ("yellow", "red"))),
             ("Drop 2: THE KICK, a star punching, red and gold", kick(m.STAR8, RED, GOLD, 3)))
    s.look(56, 0, "prog:animation_b:8", "Drop 2: she dances: the projector's own dancer with sparks, full size", 8, names=("dancer",),
           colors=hue)
    s.pic(58, 0, "Drop 2: the kick drum struck, the skin ringing, in a ring of gold rays", halo(P("kick_drum", 1, hue, 190), "yellow"),
          {11: 50, 6: 160}, names=("kick_drum",))
    s.run(58, "Drop 2: a star of beams spinning backwards, gold and red", spin_star(10, ("yellow", "red"), "ccw"), 2.0, beat=2)
    s.run(59, "Drop 2: THE KICK, a twelve-point star punching", kick(m.STAR12, GOLD, RED, 2), 3.0, beat=1)
    if hazy(48):
        s.look(60, 0, "haze:beam_sweep", "Drop 2, in the haze: beams sweeping across the room, white and gold (the drop's haze draw)", 3,
               colors=("white", "yellow"), motion_={9: 200, 6: 165})
    else:
        s.pic(60, 0, "Drop 2: the kit turning, red", P("drum_kit", 2, hue, 340), {8: 170}, names=("drum_kit",))
    s.run(60, "Drop 2: a star exploding from a point, red", ("reel:star_burst", ("red", "yellow")), 2.0, beat=3)
    s.run(61, "Drop 2: the roll, the fill, rattling", roll(m.STAR7, GOLD, RED, 1), 3.0, beat=1)
    s.pic(62, 0, "Drop 2, the fill: the sticks in a roll, spinning", P("drumsticks", 3, ("white", "red"), 220), {6: 200},
          names=("drumsticks",))
    s.run(62, "Drop 2, the fill: rings rushing past", ("seq:tunnel_run", ("red", "white")), 2.0, beat=3)
    s.run(63, "Drop 2, the fill: the roll, white and red", roll(m.STAR12, WHITE, RED, 0), 3.0, beat=1)
    hot = ("red", "white")
    s.groove(64, ("Drop 2, flat out: the kit, the hats closed and the tom hit, in sixteen beams", P("drum_kit", 2, hot, 250) + m.radial(16, hot, 335, 260), {8: 175}, ("drum_kit",)),
             ("Drop 2: THE KICK, a twelve-point star punching, red and white", kick(m.STAR12, RED, WHITE, 1)),
             ("Drop 2: octagons twisting, a polygon tunnel, red", ("seq:octagon_gate", hot)))
    s.groove(66, ("Drop 2: a trefoil of light, warping, white", ("geo:trefoil", ("white", "red"))),
             ("Drop 2: a curtain woven into a lattice, red", ("reel:weave", hot)),
             ("Drop 2: the roll, red and white", roll(m.STAR8, RED, WHITE, 1)))
    s.groove(68, ("Drop 2: a dancer jumping in a ring of red rays, spinning", halo(P("dancer", 3, hot, 210), "red"), {6: 175}, ("dancer",)),
             ("Drop 2: white starbursts popping", ("seq:crackle", hot)),
             ("Drop 2: THE KICK, a pentagon punching, white and red", kick(m.PENTAGON, WHITE, RED, 2)))
    s.groove(70, ("Drop 2: a target of rings zooming, red", ("geo:target", ("red", "white"))),
             ("Drop 2: a star exploding from a point", ("reel:star_burst", hot)),
             ("Drop 2: a starburst rushing at you", ("seq:warp", hot)))
    s.groove(72, ("Drop 2: the kick drum throwing rings of sound, in twelve beams", P("kick_drum", 3, hot, 170) + m.radial(12, hot, 335, 270), {6: 170, 11: 40}, ("kick_drum",)),
             ("Drop 2: an X opening and closing on the beat", ("reel:scissor", hot)),
             ("Drop 2: THE KICK, a seven-point star punching", kick(m.STAR7, RED, WHITE, 3)))
    s.groove(74, ("Drop 2: waves in a storm, melting, white", ("geo:waves_storm", ("white", "red"))),
             ("Drop 2: rings rushing outwards, red", ("reel:tunnel", hot)),
             ("Drop 2: the roll, rattling, white", roll(m.STAR12, WHITE, RED, 1)))
    s.pic(76, 0, "Drop 2: the sticks strike, red and white, spinning", P("drumsticks", 2, hot, 220), {6: 185, 11: 40}, names=("drumsticks",))
    s.run(76, "Drop 2: rings thrown off the drum, tumbling", skins(("red", "white", "red")), 2.0, beat=2)
    s.run(77, "Drop 2 thins: the star, a cross, a V, one sheet", m.take_away(RED, WHITE), 3.0, beat=1)
    s.pic(78, 0, "The bass drops out: the kick drum alone, its skin ringing, in eight beams, spinning",
          P("kick_drum", 1, ("white", "red"), 190) + motion.radial(8, ("white", "red"), 335, 270), {11: 80, 6: 175},
          names=("kick_drum",))
    s.run(78, "The tail: a white sheet spinning like a rotor, a blade", ("seq:blade", ("white", "blue")), 5.0, beat=3)


def _breakdown(s: Score) -> None:
    """Bars 80-87: THE HAZE SECTION. The pad alone: no picture and no word, only beams in the haze, ice blue, violet
    and white, a new one every half bar."""
    ice, vio = ("cyan", "white"), ("purple", "white")
    s.look(80, 0, "haze:liquid_sky", "Breakdown, in the haze: one sheet of light rippling like a liquid sky, cyan", 2, colors=ice,
           motion_={11: 110, 9: 150})
    s.look(80, 2, "reel:single_beam", "Breakdown, in the haze: one beam from the corner, swaying", 2, colors=("white", "cyan"),
           motion_={11: 60, 8: 150})
    s.look(81, 0, "haze:double_helix", "Breakdown, in the haze: a double helix of beams sweeping across, violet", 2, colors=vio)
    s.run(81, "Breakdown, in the haze: a fan of beams swinging from the floor, cyan", fan(7, ice), 2.0, beat=2)
    s.look(82, 0, "haze:beam_vortex", "Breakdown, in the haze: a vortex of beams swinging, violet and white", 2, colors=vio,
           motion_={8: 175})
    s.run(82, "Breakdown, in the haze: two sticks of light crossing, scissoring", sticks_of_light(("cyan", "purple")), 2.0, beat=2)
    s.look(83, 0, "haze:scissor_planes", "Breakdown, in the haze: scissor planes, white and cyan", 2, colors=ice, motion_={7: 160})
    s.run(83, "Breakdown, in the haze: sheets above and below, violet", ("points", motion.sheets((-300, 300), "purple"), {11: 90, 9: 150}), 2.0, beat=2)
    s.look(84, 0, "haze:helix_storm", "Breakdown, in the haze: a helix storm, cyan and violet", 2, colors=("cyan", "purple"),
           motion_={8: 180, 11: 100})
    s.run(84, "Breakdown, in the haze: a wide fan of beams swinging, white", fan(9, ("white", "cyan"), 80), 2.0, beat=2)
    s.look(85, 0, "haze:sunburst_breathe", "Breakdown, in the haze: a sunburst of beams breathing, violet", 2, colors=vio)
    s.look(85, 2, "haze:corkscrew", "Breakdown, in the haze: a corkscrew of beams swinging, cyan", 2, colors=ice, motion_={8: 180})
    s.look(86, 0, "haze:harp_sweep", "Breakdown, in the haze: a harp of beams carried across the room, white", 2, colors=("white", "purple"))
    s.run(86, "Breakdown, in the haze: a star of beams turning slowly, violet", spin_star(8, vio), 2.0, beat=2)
    s.look(87, 0, "haze:light_sheet_sweep", "Breakdown, in the haze: one sheet of light sweeping up into the build, cyan", 2,
           colors=ice, motion_={10: 200})
    s.look(87, 2, "haze:fan_swing", "Breakdown, in the haze: a fan swinging open, violet", 2, colors=vio, motion_={8: 175})


def _build2(s: Score) -> None:
    """Bars 88-103: the tag again, violet and gold: a speaker throwing rings, the sticks in a roll, the kick throwing
    rings, the kit, the hand drum, a metronome; DRUMS over two crossed sticks; the projector's own lightning for two
    bars (the storm before the drop); the A-Knot in a badge; the roll into drop 3."""
    hue = ("purple", "yellow")
    chops = [("The tag again: a speaker throwing rings of sound", P("speaker", 3, hue, 210), {11: 40, 6: 150}, ("speaker",),
              ("Build 2: an infinity of light, flipping, violet", ("geo:infinity_flip", ("purple", "yellow")))),
             ("The tag again: the sticks in a roll, spinning", P("drumsticks", 3, hue, 220), {6: 200}, ("drumsticks",),
              ("Build 2: a ring of light between posts", ("reel:ring_and_posts", hue))),
             ("The tag again: the kick drum throwing rings, warping", P("kick_drum", 3, hue, 180), {11: 60, 6: 150}, ("kick_drum",),
              ("Build 2: a gate of beams turning like a coin, gold", ("reel:gate", ("yellow", "purple")))),
             ("The tag again: the kit, the snare and crash hit, turning", P("drum_kit", 1, hue, 320), {8: 170}, ("drum_kit",),
              ("Build 2: a lattice of beams, flipping, violet", ("reel:lattice", hue))),
             ("The tag again: the hand drum, the hand raised", P("hand_drum", 0, ("yellow", "purple"), 200), {11: 150}, ("hand_drum",),
              ("Build 2: a seven-point star of light, gold", ("geo:star_7_3", ("yellow", "purple")))),
             ("The tag again: a metronome, the arm swinging wide", P("metronome", 3, hue, 210), {11: 40, 6: 140}, ("metronome",), None)]
    for i, (what, pts, mo, names, beams) in enumerate(chops):
        s.chop(f"u{i}", what, pts, mo, names, beams)
    n, b = s.on("u6")
    pts, mo, how = the_word(2, s.room(bar(n, b)) - SLACK)
    s.pic(n, b, f"The tag's last chop: '{WORD}' {how}", pts, mo, role="u6", names=("drumsticks",), text=WORD)
    s.run(95, "Build 2, the bass drops out: a spiral breathing", ("seq:spiral_breath", ("purple", "yellow")), 2.0, beat=1.8)
    s.look(96, 0, "prog:animation_a:15", "Build 2: the storm before the drop: the projector's own lightning, full size", 8,
           colors=("white", "purple"))
    s.groove(98, ("Build 2: the A-Knot in a badge, turning like a coin, gold", ("logo:knot_badge", ("yellow", "purple"))),
             ("Build 2: a galaxy drawing itself, violet", ("seq:galaxy", hue)),
             ("Build 2: THE KICK, an eight-point star punching, violet and gold", kick(motion.STAR8, VIOLET, GOLD, 1)))
    s.groove(100, ("Build 2: a spirograph of light, turning like a coin, violet", ("geo:spirograph_8_3", ("purple", "yellow"))),
             ("Build 2: an iris closing faster and faster", ("seq:iris", hue)),
             ("Build 2: the roll, violet and gold", roll(motion.STAR7, VIOLET, GOLD, 1)))
    _riser(s, 102, (VIOLET, BLUE, RED), "violet, blue and red", 6.0, 0.5, k=2)


def _drop3(s: Score) -> None:
    """Bars 104-119: DROP 3, the hook again, blue and red: THE KICK DRUM throwing rings of sound, the A-Knot on its
    skin, in sixteen beams; the hook's pictures a step on; the roll into drop 4."""
    m = motion
    hue = ("blue", "red")
    s.hit(104, "DROP 3: THE KICK DRUM throwing rings of sound, the A-Knot on its skin, in sixteen beams, blue and red",
          branded(3, hue, 150, "white") + m.radial(16, hue, 335, 255), {6: 180}, names=("kick_drum", "knot"))
    beams = [("Drop 3: THE KICK, a star punching on every beat, blue and red", kick(m.STAR12, BLUE, RED, 2)),
             ("Drop 3: the roll, the stars rattling on the sixteenths, blue and red", roll(m.STAR12, BLUE, RED, 1)),
             ("Drop 3: THE KICK, a seven-point star punching, red and blue", kick(m.STAR7, RED, BLUE, 1))]
    more = [("Drop 3: a rose of light, tumbling, blue", ("geo:rose_3", ("blue", "red"), {7: 160, 8: 205})),
            ("Drop 3: the roll, red and blue", roll(m.STAR8, RED, BLUE, 0)),
            ("Drop 3: a spirograph of light, tumbling, red", ("geo:spirograph_5_2", ("red", "blue"), {7: 160, 8: 205}))]
    lasts = [("Drop 3: rings thrown off the drum, blue and red", skins(("blue", "red", "white"))),
             ("Drop 3: a fan of beams swinging from the floor, blue and red", fan(9, hue)),
             ("Drop 3: the sticks of light crossing, red and blue", sticks_of_light(("red", "blue")))]
    _hook(s, "b", hue, True, beams, more, lasts)
    _riser(s, 118, (BLUE, GOLD, RED), "the flag's gold, blue and red", 5.0, 2.0, k=3)


def _drop4(s: Score) -> None:
    """Bars 120-135: DROP 4, the riff, the flag's gold, blue and red all together at last: THE KIT in twenty beams;
    the A-Knot in a gradient and framed by corner beams; DRUMS in a ring of gold rays rolling up the wall; the roll
    into the peak."""
    m = motion
    flag = ("yellow", "blue", "red")
    s.hit(120, "DROP 4: THE KIT in twenty beams, the flag's gold, blue and red",
          P("drum_kit", 1, ("yellow", "red"), 260) + m.radial(20, flag, 335, 255), {8: 175}, names=("drum_kit",))
    s.run(120, "Drop 4: THE KICK, a twelve-point star punching, gold and blue", kick(m.STAR12, GOLD, BLUE, 0), 2.0, beat=3)
    s.run(121, "Drop 4: a starburst rushing at you, gold", ("seq:warp", ("yellow", "red")), 3.0, beat=1)
    s.groove(122, ("Drop 4: the A-Knot in a gradient, a wave through it, spinning", ("logo:knot_gradient", ("yellow", "red"), {11: 120, 6: 175})),
             ("Drop 4: octagons rushing at you, blue and red", ("reel:gate_rush", ("blue", "red"))),
             ("Drop 4: THE KICK, a pentagon punching, red and gold", kick(m.PENTAGON, RED, GOLD, 2)))
    s.groove(124, ("Drop 4: the sticks raised, blue, in a ring of gold rays, spinning", halo(P("drumsticks", 1, ("blue", "red"), 190), "yellow"), {6: 180}, ("drumsticks",)),
             ("Drop 4: rings rushing outwards, gold and blue", ("reel:tunnel", ("yellow", "blue"))),
             ("Drop 4: the roll, red and blue", roll(m.STAR8, RED, BLUE, 1)))
    s.groove(126, ("Drop 4: a torus of light tumbling, red and gold", ("geo:torus_3_7", ("red", "yellow"))),
             ("Drop 4: a curtain woven into a lattice, gold and blue", ("reel:weave", ("yellow", "blue"))),
             ("Drop 4: THE KICK, a seven-point star punching, blue and red", kick(m.STAR7, BLUE, RED, 1)))
    pts, mo, how = the_word(3, s.room(bar(128)) - SLACK)
    cue = s.groove(128, (f"Drop 4: '{WORD}' {how}", pts, mo, ()),
                   ("Drop 4: an X opening and closing, gold and red", ("reel:scissor", ("yellow", "red"))),
                   ("Drop 4: octagons twisting, blue and gold", ("seq:octagon_gate", ("blue", "yellow"))))
    if cue is not None:
        cue.text = WORD
    s.groove(130, ("Drop 4: the A-Knot framed by beams from the corners, spinning, gold", ("logo:wall_corners", ("yellow", "blue"), {6: 180, 11: 60})),
             ("Drop 4: a blue sheet spinning like a rotor, a blade", ("seq:blade", ("blue", "red"))),
             ("Drop 4: THE KICK, a twelve-point star punching, red and gold", kick(m.STAR12, RED, GOLD, 3)))
    s.pic(132, 0, "Drop 4: a dancer jumping, gold, in a ring of blue rays, spinning", halo(P("dancer", 2, ("yellow", "red"), 210), "blue"),
          {6: 175}, names=("dancer",))
    s.run(132, "Drop 4: a star exploding from a point, gold and blue", ("reel:star_burst", ("yellow", "blue")), 2.0, beat=3)
    s.run(133, "Drop 4: rings rushing past, red", ("seq:tunnel_run", ("red", "yellow")), 3.0, beat=1)
    _riser(s, 134, (GOLD, BLUE, RED), "the flag: the longest roll", 6.0, 0.5, k=4)


def _peak(s: Score) -> None:
    """Bars 136-149: THE RAINBOW AT LAST. The kick drum in every colour, the A-Knot on its skin, in twenty-four beams;
    rainbow crosses, fans and curtains; DRUMS in every colour; the A-Knot in every colour; the kit, the sticks and
    the dancer in every colour; then it thins."""
    m = motion
    s.hit(136, "THE RAINBOW AT LAST: THE KICK DRUM in every colour, the A-Knot on its skin, in twenty-four beams",
          branded(1, SIX, 150, "white", each=True) + m.radial(24, SIX, 335, 250), {6: 200}, names=("kick_drum", "knot"))
    s.run(136, "Peak: a cross in a new colour every beat", ("reel:rainbow_cross", SIX), 2.0, beat=3)
    s.run(137, "Peak: THE KICK, every colour, the colour chase running", m.rainbow(lambda a, b, k: kick(m.STAR12, a, b, k), 1), 3.0, beat=1)
    pts, mo, how = the_word(4, s.room(bar(138)) - SLACK)
    cue = s.groove(138, (f"Peak: '{WORD}' {how}", pts, mo, ()),
                   ("Peak: the fan thrown over on the beat, every colour", ("reel:rainbow_fan", SIX)),
                   ("Peak: starbursts then rings blooming, a supernova, every colour", ("seq:supernova", SIX)))
    if cue is not None:
        cue.text = WORD
    s.groove(140, ("Peak: the A-Knot in every colour, turning", ("logo:knot_rainbow", SIX)),
             ("Peak: the curtain in every colour", ("reel:rainbow_curtain", SIX)),
             ("Peak: the roll, every colour", m.rainbow(lambda a, b, k: roll(m.STAR8, a, b, k), 0)))
    s.groove(142, ("Peak: the kit in every colour, turning like a coin", R("drum_kit", 2, 340), {8: 180}, ("drum_kit",)),
             ("Peak: sixteen shapes cut on the beat, every colour", ("seq:strobe_cuts", SIX)),
             ("Peak: the star strobing, every colour", m.rainbow(m.star_strobe, 0)))
    s.groove(144, ("Peak: the sticks striking in every colour, in rays, spinning", R("drumsticks", 2, 200) + m.rays_round(10, "white", 260, 335), {6: 190}, ("drumsticks",)),
             ("Peak: the fan thrown over, every colour", ("reel:rainbow_fan", SIX)),
             ("Peak: THE KICK, every colour", m.rainbow(lambda a, b, k: kick(m.STAR7, a, b, k), 0)))
    s.groove(146, ("Peak: the dancer jumping in every colour, in a burst of beams", R("dancer", 3, 200) + m.radial(12, SIX, 335, 260), {6: 180}, ("dancer",)),
             ("Peak: flowers stepping round, a kaleidoscope, every colour", ("seq:kaleidoscope", SIX)),
             ("Peak: the roll, every colour", m.rainbow(lambda a, b, k: roll(m.STAR12, a, b, k), 1)))
    s.pic(148, 0, "Peak: the kick drum struck in every colour, the A-Knot on its skin, warping", branded(1, SIX, 180, "white", each=True),
          {11: 70, 6: 150}, names=("kick_drum", "knot"))
    s.run(148, "Peak thins: shapes morphing, every colour", ("seq:star_morph", SIX), 2.0, beat=3)
    s.run(149, "Peak thins: the star, a cross, a V, one sheet", m.take_away(GOLD, WHITE), 3.0, beat=1)


def _end(s: Score) -> None:
    """Bars 150-159: the bass drops out and the song fades. The sticks laid crossed on the kick drum, gold and white;
    the A-Knot comes off the drum and unwinds (the answer to the intro); one beam from the corner; MPH under the
    A-Knot in a ring of rays, rising slowly; the title in Times Italic; one beam from the corner as it fades out."""
    s.pic(150, 0, "The drums stop: the sticks laid crossed on the kick drum, the A-Knot on its skin, gold and white",
          branded(2, ("yellow", "white"), 180, "yellow"), {11: 50, 6: 140}, names=("kick_drum", "knot"))
    s.run(150, "The end: one sheet of light turning slowly, gold", ("seq:lighthouse", ("yellow", "white")), 5.0, beat=3)
    s.pic(152, 0, "The end: the A-Knot comes off the drum and unwinds, half of it left (brand.knot_partial)",
          brand.knot_partial(0.5, "yellow"), {6: 150, 11: 40}, names=("knot",))
    s.look(153, 0, "reel:single_beam", "The end: one beam from the corner again, the intro's first look, gold", 4,
           colors=("yellow", "white"), motion_={11: 60, 8: 150})
    badge = art.shift(knot(("white",)), scale=0.36) + motion.rays_round(10, "yellow", 60, 90)
    credit = motion.lettering(CREDITS[0], "Futural", "white", 200, budget=80, width=300)
    s.pic(154, 0, f"Credit: '{CREDITS[0]}' under the A-Knot in a ring of gold rays, rising slowly (Futural, white; logo:knot)",
          badge + art.shift(credit, dy=-230), {10: 138}, names=("knot",), text=CREDITS[0], least=0.6)
    s.run(155, "Credits: a star of beams turning slowly, gold and white", spin_star(12, ("yellow", "white")), 3.5, beat=2)
    title = word(TITLE_WORDS, "champagne", 150, 210, 320)
    s.pic(157, 0, f"The title: '{TITLE_WORDS}' in {hand(150)}, champagne, breathing", title, {5: 110, 11: 60}, names=(), text=TITLE_WORDS)
    s.run(159, "The end: one beam from the corner, fading out", ("points", motion.segs([((-330, -330), (0, 0))], "yellow"), {11: 60}), 2.0)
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


SCORE = (_intro, _build1, _drop1, _drop2, _breakdown, _build2, _drop3, _drop4, _peak, _end)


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
