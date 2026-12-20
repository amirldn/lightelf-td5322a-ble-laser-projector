"""Nancy Junglist by JAEL and Sister Nancy: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/nancy-junglist.mp3, which git ignores), and neither are its words
(a pasted lyrics page at music/nancy-junglist-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the
show.

THE GRID. 175.0 BPM, bar 0 at 0.697 s, so bar n starts at 0.697 + 1.371429 n seconds. The analyser's tempo is
right (jungle at 175, not read double or half; its kick-fitted grid says 174.998 from a first beat at 0.014 s),
but the bar line is two beats into that grid, not on it: folding the low band over the drops puts the kick on
the third beat of the fitted grid (0.61 against 0.11-0.26 everywhere else in the bar), and every change in the
song sits on a bar line counted from 0.697 s: the bass lands on bars 24, 80 and 112 within 2-5 ms (kick onsets
measured at 33.609, 110.409 and 154.298 s), the bass leaves at 56 and 144, and the breaks' sub swell fills bars
8-15 and 64-71. Bar -1 (from 0 s) is the voice alone: the song opens on a sung word at 0.24 s.

THE SONG, as whole bars (a jungle tune built on a 1982 dancehall vocal; the voice is a Jamaican patois sample):

    bars  -1-15   VERSE 1: the sampled voice over pads, eight lines of two bars, each picked up on the last beat
                  of an odd bar (the sub swell comes in at bar 8)
    bars  16-23   THE BUILD: the chant word on every beat, four lines of eight; the gap on beat 3 of bar 23
    bars  24-55   DROP 1: breaks and bass; the chant chopped, a line of seven every two bars (16 lines)
    bars  55-71   VERSE 2: the same verse again, its first word sung over the drop's last bar (the swell at 64)
    bars  72-79   THE SECOND BUILD: the chant on every beat again
    bars  80-111  DROP 2: the chant chopped again (16 lines)
    bars 112-127  THE JUNGLE: the voice gone, breaks and bass alone; a fill in bars 126-127
    bars 128-143  THE PEAK: the same, harder; the producer's tag at bar 143
    bars 144-160  OUTRO: hats alone, fading; the tag's second word at bar 144; the song ends at 220.8 s

THE STORY. The voice is a woman at the microphone asking why people talk about her ambition and ask where she got
it from: it is from creation. The chant word is her answer, and the jungle tune is the SOUND SYSTEM that carries
it. The lead is THE SINGER (a new picture: a woman in a long dress at a hand-held microphone); the motif is THE
SOUND SYSTEM (a new picture: a stack of speaker boxes) which grows from one silent stack to a wall of sound.
The verses trade pictures for large words from the private page on the talk, ambition, questions and creation.
Each bass entrance opens from a full cut. The projector fires a whole graphic before the speaker drawing starts.
First a green cone punches through gold rings. Red teeth and a lion take the second. When the vocal drops away,
claws tear open a violet iris. The last break spins the whole palette out of a white sunburst. Each attack returns as
a reversed reply to the chant or an animal. The stacks land five beats after the attack.

  * Verse 1 (bars -1-15), green and white: the singer at the microphone and her NAME, handwritten; a question
    mark turning (what she cannot understand); lips and speech bubbles (the talk); a megaphone, then a climber
    planting a flag on a summit (her ambition); strangers with question marks for heads (the people asking); a
    compass, then a map pin (where from); a seed growing into a flower (creation); the projector's own GALAXY
    drawing itself (creation); THE MOTIF first drawn, one silent stack, small, in long rays.
  * The build (16-23), red and white: the chant word in a comic burst; a burst; the word under two kick
    drums; beam lists that flash on every beat; the last line is the riser: the flashes faster and faster into
    the dark.
  * Drop 1 (24-55), green, gold and white: THE MOTIF lands with the A-Knot drawing itself in inside it, gold
    rays round it; then a picture on every line of the chopped chant (the word three ways, rings from a
    speaker, the lion, the A-Knot printed twice, a kick drum, a dancer, headphones, the decks, a crowd, palm
    trees, a drum kit, lightning) with beam lists between them that change every two beats.
  * Verse 2 (55-71), blue and violet: the same verse told the second way: the singer's arm up and her voice in
    rings; her NAME again under the A-Knot in a ring; two speech bubbles and an ear; a climber going up, a rocket
    (ambition); a stranger, a tilted question mark; the globe, a pin; the sun coming up and an atom (creation);
    THE MOTIF doubled, cold; the projector's own FLOWERS opening for the last line.
  * The second build (72-79) is THE HAZE SECTION, violet and white: beams in the air and no picture: searchlights,
    scissoring planes, a double helix and beam lists flashing on every beat; the riser into the dark.
  * Drop 2 (80-111), red, gold and green (the sample's own culture's colours): THE MOTIF as a wall of sound in
    a broken red and gold crown; the word three more ways; the lion roaring; the A-Knot in a halo; the projector's own WINGED
    LION for two bars; the microphone, a hand drum, a torch, a crowd, a dancer, lightning.
  * The jungle (112-127), green and violet: the voice gone: THE MOTIF among fans of beams; the projector's own
    BIG CAT PROWLING for two bars; palm trees and a toucan; the A-Knot at the end of a tunnel; a HAZE SWEEP
    (this drop drew one); the lion; a tunnel run; a storm of waves; a riser into the dark.
  * The peak (128-143) is THE RAINBOW: the wall of sound in every colour in twenty-six rainbow rays; the
    A-Knot in every colour; the lion, the dancer, the crowd, the singer, the chant's burst in every colour; a
    haze sweep (this drop drew one too); the title in rainbow rays; the producer's tag gets the microphone.
  * The outro (144-160), gold and white, answers the intro: the singer again in gold on the tag's last word;
    the sun up over the flower (the answer: creation); the credits (JAEL, then SISTER NANCY, then the title);
    the A-Knot in a gradient; THE MOTIF drawing itself in beside the A-Knot drawing itself in; dark.
  * THE MOTIF, THE SOUND SYSTEM: one silent stack, small, in long green rays (bar 15); pumping, the A-Knot
    drawing itself in over it, gold rays (25); the cones pushed out in a ring of gold rays (46); doubled,
    cold blue and violet (68); the wall of sound in red, gold and green rays (81); the wall among green
    and violet fans (113); the wall in every colour in rainbow rays (129); drawing itself in beside the
    knot at the very end (157).
  * The chant word comes back eight times and never looks the same twice (`the_chant`); the name twice (`name`).

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is a jungle at night (green and
white, then UV violet) round a red, gold and green middle and a gold dawn; the chant is set in block capitals
inside a COMIC BURST (a jagged outline round the word, never through it), the singer's name in SCRIPT (her hand,
a signature), the credits and title in plain capitals between rules; the signature effect family is THE SOUND
SYSTEM'S PULSE: rings thrown out of speakers, beams that flash on every beat, bass waves (the projector's own
serpent, a storm of waves, a rose, a torus, a moire, a trefoil, a spiral, an atom, a star of seven) and haze
looks the recent songs did not use (searchlights, scissoring planes, a double helix, a vortex, a laser harp, a
gateway, a three-plane fan, a breathing cone).

COLOUR, a plan per section: green and white (verse 1); red and white (the build); green, gold and white (drop 1);
blue and violet (verse 2); violet and white (the haze build); red, gold and green (drop 2); green and violet (the
jungle); THE WHOLE RAINBOW only from bar 128 (PEAK); gold and white (the outro and the credits).

CREDITS: JAEL, then SISTER NANCY, each two bars in Futural between rules of light, then the title NANCY JUNGLIST
for two bars; the A-Knot; the motif and the knot drawing themselves in; dark before the song ends.

Where the words go was measured on the song: the harmonic part (librosa hpss) in the voice's band (300-2500 Hz)
at 20 ms, read line by line. The verse's lines start after a breath on the last beat of an odd bar and are good
to about a quarter of a beat (the gap before each is plain); the chant on every beat in the builds is exact (a
step on every beat of bars 16-22 and 72-78); the chopped chant in the drops is a loop that repeats every eight
bars and is dealt a line per two bars from the drop's downbeat (good to about a beat); the tag is the one-off
step in bar 143 (beat 2) and the last voice in bar 144 (good to about half a beat).
`.venv/bin/python -m shows.tracks.nancy_junglist --slots --no-words` prints where each line lands without it.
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
    from shows.tracks import nancy_junglist as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Nancy Junglist"
ARTIST = "JAEL, Sister Nancy"
CREDITS = ("JAEL", "SISTER NANCY")
CREDIT_TITLE = "NANCY JUNGLIST"
AUDIO = "music/nancy-junglist.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "nancy-junglist-lyrics.txt"
DURATION = 220.8

BPM = 175.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.697                     # bar 0: the third beat of the kick-fitted grid (the kick sits there in every drop)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "VERSE 1: the singer"), (16, "THE BUILD: the chant"), (24, "DROP 1: the sound system"),
    (56, "VERSE 2: the singer again"), (72, "THE HAZE BUILD"), (80, "DROP 2: the lion"),
    (112, "THE JUNGLE"), (128, "THE PEAK: RAINBOW"), (144, "outro: dawn, credits")]
DROPS = (24, 80, 112, 128)                     # the hits, each out of the dark
PEAK = 128                                     # the rainbow waits for this bar
MOTIF = (15, 25, 46, 68, 81, 113, 129, 157)    # where THE SOUND SYSTEM comes back
HAZE_BARS = (72, 80)                           # the haze section: beams in the air, no picture
BUILTINS = ((69.5625, 72), (88, 90), (114, 116))   # the projector's own animations (bars): not judged by video
BLACKOUT = 1.20
WORD = "NANCY"                                 # the singer's name: the title's own first word
OWN_WORDS = (WORD, CREDIT_TITLE, "JUNGLIST")   # plus CREDITS
CHANT_FONT = "Futural"                         # the chant word: block capitals in a comic burst
NAME_FONT = "Script"                           # the singer's name: her hand
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((16, 56, 190), (72, 144, 215))       # where still pictures turn like a coin, how fast
HAZE_SWEEPS = {n: random.Random(f"nancy-junglist:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 170                               # the least sway a frame has anywhere else
WORD_SWAY = 200                                # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 220}                      # the credits sway (no pulse: each lives two bars, then the next)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)).
VERSE = [(-1, 2.65, 7.0), (1, 3.65, 6.5), (3, 3.1, 7.0), (5, 3.3, 7.0), (7, 2.6, 7.5), (9, 3.55, 7.0), (11, 3.75, 6.0), (13, 2.25, 8.0)]
ONSETS = {
    "v": [(n, beat, beats, k) for k, (n, beat, beats) in enumerate(VERSE)],
    "b": [(16 + 2 * k, 0.0, 8.0, 8 + k) for k in range(4)],
    "d": [(24 + 2 * k, 0.0, 7.0, 12 + k) for k in range(16)],
    "w": [(n + 56, beat if k != 7 else 2.25, beats, 28 + k) for k, (n, beat, beats) in enumerate(VERSE)],
    "h": [(72 + 2 * k, 0.0, 8.0, 36 + k) for k in range(4)],
    "e": [(80 + 2 * k, 0.0, 7.0, 40 + k) for k in range(16)],
    "t": [(143, 2.0, 2.0, 56), (144, 1.25, 2.0, 57)],
}
PAGE_LINES = 58                                # the page's lines
OPENING = "v0"          # the first line is sung from 0.24 s: its picture is whole on the first downbeat (0.70 s), the first the wire allows
RISEN = ("b3", "h3")    # the builds' last lines: the riser itself, the flashes coming faster on every beat into the dark
HAZED = ("h0", "h1", "h2")   # the haze build's lines: a new haze look on each, no picture (the haze section)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the sound system' for a time in the song."""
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
    """The pasted lyrics page at music/nancy-junglist-lyrics.txt if it is there, else nothing."""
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


def key_word(text: str | None, n: int = 0) -> str | None:
    """Word n of a line (the first by default), clean, or None."""
    words = [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def _r(stroke) -> list:
    return [[round(x), round(y)] for x, y in stroke]


def singer(k: int = 0) -> list:
    """A woman in a long dress singing into a hand-held microphone: 0 her other arm held out low; 1 that arm
    thrown up and her voice going out in two arcs."""
    k %= 2
    head = (0, _r(_arc(0, 70, 16, 18, 90, 450, 7)))
    wrap = (1, [[-16, 74], [-6, 94], [12, 92], [16, 76]])
    dress = (0, [[-10, 50], [-46, -96], [46, -96], [10, 50], [-10, 50]])
    mic_arm = (0, [[10, 44], [42, 26], [28, 56]])
    mic = (1, [[28, 56], [21, 70]] + _r(_arc(18, 76, 7, 7, 250, 610, 5)))
    arm = (0, [[-10, 44], [-44, 18], [-68, 6]]) if k == 0 else (0, [[-10, 44], [-42, 72], [-58, 100]])
    out = [head, wrap, dress, mic_arm, mic, arm]
    if k:
        out += [(1, _r(_arc(20, 76, 32, 32, -40, 40, 3))), (1, _r(_arc(20, 76, 52, 52, -40, 40, 3)))]
    return out


def sound_system(k: int = 0) -> list:
    """A sound system: 0 one stack of two speaker boxes, silent; 1 the cones pushed out and the sound going out
    both sides; 2 the wall of sound: two stacks side by side and a horn on top."""
    k %= 3
    stack = [(0, [[-56, -96], [56, -96], [56, 72], [-56, 72], [-56, -96]]), (0, [[-56, -12], [56, -12]])]
    if k == 0:
        return stack + [(1, _r(_arc(0, -54, 30, 30, 90, 450, 8))), (1, _r(_arc(0, 30, 30, 30, 90, 450, 8))),
                        (1, _r(_arc(0, 30, 9, 9, 90, 450, 4)))]
    if k == 1:
        out = stack + [(1, _r(_arc(0, -54, 37, 37, 90, 450, 8))), (1, _r(_arc(0, 30, 37, 37, 90, 450, 8)))]
        for sx in (-1, 1):
            for r in (78, 98):
                out.append((1, _r([[sx * x, y] for x, y in _arc(0, -12, r, r, -28, 28, 2)])))
        return out
    out = []
    for dx in (-50, 50):
        out += [(0, [[dx - 42, -96], [dx + 42, -96], [dx + 42, 60], [dx - 42, 60], [dx - 42, -96]]), (0, [[dx - 42, -18], [dx + 42, -18]]),
                (1, _r(_arc(dx, -57, 26, 26, 90, 450, 6))), (1, _r(_arc(dx, 21, 26, 26, 90, 450, 6)))]
    return out + [(0, [[-60, 60], [-84, 96], [84, 96], [60, 60]])]


def lion(k: int = 0) -> list:
    """A lion's head, face on, in its mane: 0 calm; 1 roaring, the mane flared."""
    k %= 2
    mane = []
    for i in range(19):
        a = math.radians(90 + 360 * i / 18)
        r = 96 * (1.0 if k == 0 else 1.04) if i % 2 == 0 else (74 if k == 0 else 70)
        mane.append([round(r * math.cos(a) * 0.94), round(r * math.sin(a))])
    face = _r(_arc(0, -2, 50, 58, 90, 450, 10))
    eyes = [(1, [[-30, 20], [-12, 14]]), (1, [[30, 20], [12, 14]])]
    nose = (1, [[-12, -2], [12, -2], [0, -16], [-12, -2]])
    mouth = (1, [[-22, -34], [-10, -38], [0, -28], [10, -38], [22, -34]]) if k == 0 else \
        (1, _r(_arc(0, -38, 20, 14, 90, 450, 7)))
    return [(0, mane), (0, face)] + eyes + [nose, mouth]


PICTURES = {
    "singer": icons.Icon(singer, 2, {11: 90}, "a woman in a long dress singing into a hand-held microphone; then an arm up and her voice going out"),
    "sound_system": icons.Icon(sound_system, 3, {5: 120}, "a stack of speaker boxes, silent; the cones pumping; the wall of sound (pulse it on the bass)"),
    "lion": icons.Icon(lion, 2, {11: 90}, "a lion's head in its mane, calm, then roaring with the mane flared"),
}
icons.add(PICTURES, {"singer": (2, {"music", "party", "person"}), "sound_system": (4, {"music", "party", "bass"}),
                     "lion": (3, {"animal", "safari", "jungle"})})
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


# --- the lettering --------------------------------------------------------------------------------------------

def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


def block(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 290) -> list[list[int]]:
    """Plain capitals, one colour (the chant word, the title, the credits)."""
    return motion.lettering(text, CHANT_FONT, color, height, y=y, budget=budget, width=width)


def comic_burst(color: str, rx: float = 330, ry: float = 235, spikes: int = 14, deep: float = 0.8, turn: float = 0) -> list[list[int]]:
    """A comic-book burst: a jagged outline round the middle of the wall, far enough out that a word inside it is
    never crossed (its innermost points stay outside |x| < 150, |y| < 95)."""
    out = []
    for i in range(2 * spikes + 1):
        a = math.radians(turn + 180 * i / spikes)
        f = 1.0 if i % 2 == 0 else deep
        out.append([round(rx * f * math.cos(a)), round(ry * f * math.sin(a)), C(color), 0])
    return [[out[0][0], out[0][1], 0, 0]] + out


def rules(color: str, y: float = -150, half: float = 220) -> list[list[int]]:
    """A rule of light under (or over) a word."""
    return [[-half, round(y), 0, 0], [half, round(y), C(color), 0]]


def fit(text: str, room: int, extra: list, font: str = CHANT_FONT, most: int = 120) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under its reading floor)."""
    return max(motion.floor_cost(text, font) + 6, min(motion.cost(text, font) + 4, most, room - len(extra)))


def the_chant(k: int, said: str, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The chant word, a different way each time it comes back: (points, motion, how, pictures). Block capitals in
    one colour, whole, with things round it (never across it), so it reads."""
    m = motion
    room = min(room, 158)
    if k == 0:                                           # the build: white in a red comic burst
        b = comic_burst("red")
        return block(said, "white", fit(said, room, b), 160) + b, {11: 200}, "in white inside a red comic burst", ("burst",)
    if k == 1:                                           # the build: red under two kick drums
        drums = P("kick_drum", 3, ("white", "red"), 80, x=-200, y=205) + P("kick_drum", 3, ("white", "red"), 80, x=200, y=205)
        return block(said, "red", fit(said, room, drums), 150, y=-40) + drums, {11: 210}, "in red under two kick drums", ("kick_drum",)
    if k == 2:                                           # drop 1: gold in a ring of green rays
        rays = m.rays_round(10, "green", 280, 335, 0.8)
        return block(said, "gold", fit(said, room, rays), 160, width=260) + rays, {11: 215}, "in gold in a ring of green rays", ()
    if k == 3:                                           # drop 1: white under the sound system
        stack = P("sound_system", 1, ("green", "white"), 105, y=215)
        return block(said, "white", fit(said, room, stack), 140, y=-80) + stack, {11: 205}, "in white under the sound system, green", ("sound_system",)
    if k == 4:                                           # drop 1: green, gold fans in the corners
        fans = m.corner_fans(2, ("yellow", "white"), 0.25)
        return block(said, "green", fit(said, room, fans), 160) + fans, {11: 225}, "in green, gold fans of beams in the corners", ()
    if k == 5:                                           # drop 2: red in a gold comic burst
        b = comic_burst("yellow", 320, 225, 11, 0.78, 8)
        return block(said, "red", fit(said, room, b), 160) + b, {11: 230}, "in red inside a gold comic burst", ("burst",)
    if k == 6:                                           # drop 2: gold under a roaring lion
        head = P("lion", 1, ("red", "yellow"), 105, y=215)
        return block(said, "gold", fit(said, room, head), 140, y=-80) + head, {11: 220}, "in gold under a roaring lion, red", ("lion",)
    floors = m.sheets((-230, 230), "red")                # drop 2: green between a red floor and ceiling of light
    return block(said, "green", fit(said, room, floors), 160) + floors, {11: 235}, "in green between a red floor and ceiling of light", ()


CHANT_SPOTS = ("b0", "b2", "d1", "d6", "d10", "e1", "e5", "e13")   # the lines whose chant word goes up, in order (k = place here)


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

    def accent(self, role, n, beat, index, color, border, fallback):
        """A late syllable answers its picture. Keep the illustration for missing or oversized words."""
        word = self.key(role, index)
        room = self.room(bar(n, beat)) - SLACK - len(border)
        if word and len(word) <= 10 and motion.readable(word, CHANT_FONT, room):
            self.pic(n, beat, f"{line_name(role)}: vocal answer in {color}",
                     block(word, color, room, 190) + border, {11: 170}, text=word, role=role)
        else:
            label, points, movement, names = fallback
            self.pic(n, beat, label, points, movement, role=role, names=names)

    def chant(self, role: str, fallback, beat: float = 0.0) -> show.Cue | None:
        """The chant word of the line sung at `role`, its k-th treatment (`the_chant`), whole on the line's onset; or,
        with no lyrics page (or a word kept off the wall), the `fallback` picture: (label, points, motion, names)."""
        n, b = self.on(role, beat)
        said = self.key(role, 0)
        k = CHANT_SPOTS.index(role)
        room = self.room(bar(n, b)) - SLACK
        if said and room >= motion.floor_cost(said, CHANT_FONT) + 10:
            points, motion_, how, names = the_chant(k, said, room)
            return self.pic(n, b, f"{line_name(role)}: the chant word {how} ({CHANT_FONT})", points, motion_, role=role,
                            names=names, text=said)
        label, points, motion_, names = fallback
        return self.pic(n, b, label, points, motion_, role=role, names=names)


def line_name(role: str) -> str:
    """'Drop 1, line 14' for a role: the part of the song and the line's number on the page."""
    part = {"v": "Verse 1", "b": "The build", "d": "Drop 1", "w": "Verse 2", "h": "The haze build", "e": "Drop 2", "t": "The tag"}[role[0]]
    return f"{part}, line {PAGE[role] + 1}"


def knot(budget: int = 60, size: int = 300, y: int = 40, color: str = "white"):
    """The A-Knot, upright (the brand's rule)."""
    return brand.knot(color, size=size, y=y, budget=budget)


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


# --- beams: the sound system's pulse ----------------------------------------------------------------------------

def flashes(a: int, b: int, pic: int = motion.STAR8, beats: int = 4, **ch) -> list[tuple]:
    """A flash on every beat: lit half a beat, dark half a beat, the colour swapping each time."""
    out = []
    for i in range(beats):
        out += [spec(pic, color=(a, b)[i % 2], rotate=(64 - 9 * i) % 65, zoom=200, **ch), motion.OFF]
    return out


def rings_out(a: int, b: int, k: int = 0) -> list[tuple]:
    """Rings thrown out of the speakers on the eighths (the tunnel, busier)."""
    return busy(motion.tunnel(a, b, k), "pump")[:8]


# --- the song ---------------------------------------------------------------------------------------------------

def _verse1(s: Score) -> None:
    """Bars -1-15, green and white: the singer and her name; a question; the talk; ambition; the people asking;
    where from; creation; THE MOTIF first drawn."""
    m = motion
    gw, wg, gc = ("green", "white"), ("white", "green"), ("green", "cyan")
    s.pic(0, 0, "Verse 1, line 1: the singer at her microphone, two sheets of green light over and under her",
          P("singer", 0, wg, 230) + m.sheets((-300, 300), "green"), {11: 140}, role="v0", names=("singer",))
    s.pic(1, 0, f"Verse 1, line 1: her name, '{WORD}', handwritten ({NAME_FONT}, green), a rule of white light under it",
          motion.lettering(WORD, NAME_FONT, "green", 190, budget=86, width=300) + rules("white", -150), {11: 190}, text=WORD, role="v0")
    s.pic(*s.on("v1"), "Verse 1, line 2: a question mark turning like a coin, in long white rays",
          P("question", 0, wg, 220) + m.rays_round(8, "white", 260, 335), {8: 170}, role="v1", names=("question",))
    s.lit(2, "Verse 1: one green sheet rippling like water", m.liquid(GREEN, 1), 2.6, beat=2.5)
    s.pic(*s.on("v2"), "Verse 1, line 3: lips, talking", P("lips", 0, wg, 200) + m.rays_round(6, "green", 270, 335), {11: 150},
          role="v2", names=("lips",))
    s.pic(4, 2.25, "Verse 1, line 3: two speech bubbles, the talk going round", P("bubble", 2, gw, 220), {6: 150},
          role="v2", names=("bubble",))
    s.lit(5, "Verse 1: a serpent of light slithering, green and white", [spec(motion.SINE, "arcs", color=GREEN, wave=160, hmove=170, rotate=132),
                                                                         spec(motion.SINE, "arcs", color=WHITE, wave=180, hmove=190, rotate=140)], 2.0, beat=1.25)
    s.pic(*s.on("v3"), "Verse 1, line 4: a megaphone, the talk louder", P("megaphone", 1, wg, 210) + m.sheets((-280,), "green"), {9: 160, 11: 80},
          role="v3", names=("megaphone",))
    s.accent("v3", 6, 3.25, -1, "white", rules("green"),
             ("Verse 1, line 4: her ambition: a climber plants a flag on the summit", P("mountain_climber", 1, gw, 240), {11: 150}, ("mountain_climber",)))
    s.pic(*s.on("v4"), "Verse 1, line 5: strangers with question marks for heads, asking", P("stranger", 2, wg, 240) +
          m.sheets((-290,), "white"), {11: 140}, role="v4", names=("stranger",))
    s.lib(8, 2.5, "geo:rose_3", "Verse 1: a rose of three petals swaying, green and cyan", colors=gc)
    s.pic(*s.on("v5"), "Verse 1, line 6: a compass, its needle swinging: where from", P("compass", 1, ("white", "cyan"), 230), {6: 140},
          role="v5", names=("compass",))
    s.pic(10, 2.5, "Verse 1, line 6: a map pin dropping in, in cyan rays", P("pin", 0, gc, 200) + m.rays_round(8, "cyan", 270, 335), {10: 150},
          role="v5", names=("pin",))
    s.lit(11, "Verse 1: rings of light rushing out of the dark, green and cyan", rings_out(GREEN, CYAN, 1)[:6], 2.25, beat=1.5)
    s.pic(*s.on("v6"), "Verse 1, line 7: creation: a seed sprouting", P("sprout", 1, gc, 230) + m.sheets((-300,), "green"), {11: 150},
          role="v6", names=("sprout",))
    s.accent("v6", 12, 3.25, -1, "green", m.sheets((-175, 175), "white"),
             ("Verse 1, line 7: the sprout grown into a flower", P("sprout", 2, ("green", "white"), 240), {11: 170}, ("sprout",)))
    s.lib(*s.on("v7"), "seq:galaxy", "Verse 1, line 8: creation: a galaxy drawing itself, spinning up (the projector's own)",
          beats=6, recolor=(GREEN, CYAN), names=("galaxy",), role="v7")
    s.pic(15, 0, "Verse 1: THE MOTIF is first drawn: one sound system, silent, small, in long green rays",
          P("sound_system", 0, ("white", "green"), 120) + m.rays_round(12, "green", 230, 335), {6: 140}, names=("sound_system",))


def _build1(s: Score) -> None:
    """Bars 16-23, red and white: the chant word on every beat. The word in a comic burst; a burst; the word
    between kick drums; flashes on every beat between; the last line is the riser into the dark."""
    m = motion
    rw, wr = ("red", "white"), ("white", "red")
    s.chant("b0", ("The build, line 9: a comic burst", P("shock", 1, rw, 240), {5: 40}, ("shock",)))
    s.lit(16, "The build: a star flashing on every beat, red and white", flashes(RED, WHITE), 5, beat=3)
    s.pic(*s.on("b1"), "The build, line 10: a comic burst, spinning", P("shock", 0, wr, 250) + m.rays_round(10, "red", 280, 335), {6: 190},
          role="b1", names=("shock",))
    s.lit(18, "The build: rings thrown out on every beat, red and white", flashes(RED, WHITE, motion.STAR12, hmove=190), 5, beat=3)
    s.chant("b2", ("The build, line 11: a kick drum hit, red", P("kick_drum", 3, wr, 250), {5: 40}, ("kick_drum",)))
    s.lit(20, "The build: a fan thrown on every beat, red and white", [spec(motion.FAN5, color=(RED, WHITE)[i % 2], rotate=(20, 44)[i % 2],
                                                                            hmove=200) if i % 2 == 0 else motion.OFF for i in range(8)] + flashes(WHITE, RED, motion.STAR12, 1), 5, beat=3)
    s.rise(22, "Riser, line 12: the flashes on every beat coming faster and faster, red and white",
           lambda i: spec(m.STAR12, color=(RED, WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=225), 3.6, 0.3, 0.1,
           role="b3", names=("flashes",))


def _line(s: Score, n: int, pic, beams, second=None, role: str | None = None, single: bool = False, reply_beat: float = 3) -> None:
    """One two-bar line of a drop, a change every two or three beats: its picture on bar n (pic: (label, points,
    motion, names), a library look (look_id, label, how) or a callable that places it); then either two beam
    lists (beams: two (label, specs), on beat 3 and on beat 1 of the next bar), or one list on reply_beat
    (single: the reverse answers need an extra half-beat to upload), or a second picture or library look on beat 3
    (second: (label, points, motion, names) or (look_id, label, how)) held into the next line."""
    if callable(pic):
        pic()
    elif pic is not None:
        if pic[0].startswith(("geo:", "logo:", "haze:", "reel:", "seq:", "prog:")):
            look, label, how = pic
            s.lib(n, 0, look, label, role=role, **{"least": 0.45, **how})
        else:
            label, points, motion_, names = pic
            s.pic(n, 0, label, points, motion_, role=role, names=names)
    if second is not None:
        if second[0].startswith(("geo:", "logo:", "haze:", "reel:", "seq:")):
            look, label, how = second
            s.lib(n, 3, look, label, **{"least": 0.45, **how})
        else:
            label, points, motion_, names = second
            s.pic(n, 3, label, points, motion_, role=role, names=names)
    elif single:
        l1, sp1 = beams[0]
        s.lit(n, l1, sp1, 8 - reply_beat, beat=reply_beat)
    else:
        (l1, sp1), (l2, sp2) = beams
        s.lit(n, l1, sp1, 2, beat=3)
        s.lit(n + 1, l2, sp2, 3, beat=1)


def _break(n: int, reply: bool = False) -> list[tuple]:
    """Three beats on the native clock, stretched backwards over the answer."""
    m = motion
    if n == 24:
        # White kick, two expanding cones, then the snare snaps the rings back into spokes.
        steps = [spec(m.STAR12, color=WHITE, rotate=217),
                 spec(m.RING, "arcs", color=GREEN, size=48, wave=160),
                 spec(m.FOUR_RINGS, "arcs", color=GOLD, rotate=200),
                 spec(m.STAR8, color=GREEN, rotate=215), spec(m.SUN, "arcs", color=WHITE, rotate=220),
                 spec(m.STAR_RING, "arcs", color=GOLD, rotate=233),
                 spec(m.DASH_RING, "arcs", color=GREEN, rotate=212),
                 spec(m.STAR12, color=GOLD, rotate=243)]
    elif n == 80:
        # Two jaws close, cross and split back out in the colours of the second verse's answer.
        steps = [spec(m.SAW_RING, "arcs", color=GOLD, rotate=240),
                 spec(m.WEDGES, color=RED, rotate=211),
                 spec(m.HOURGLASS, color=GREEN, hflip=190),
                 spec(m.ZIGZAG, color=RED, rotate=180),
                 spec(m.BLADES, color=GOLD, rotate=230),
                 spec(m.WEDGES, color=GREEN, rotate=224),
                 spec(m.SHARDS, color=RED, wave=178),
                 spec(m.STAR12, color=GOLD, rotate=245)]
    elif n == 112:
        steps = [spec(m.SWIRL, "arcs", color=WHITE, rotate=244),
                 spec(m.IRIS, "arcs", color=VIOLET, rotate=195),
                 spec(m.BLADES, color=GREEN, rotate=223),
                 spec(m.RAILS, color=WHITE, rotate=48),
                 spec(m.SHARDS, color=GREEN, rotate=225),
                 spec(m.RAILS, color=VIOLET, rotate=16),
                 spec(m.SWIRL, "arcs", color=GREEN, rotate=203),
                 spec(m.SPIRAL, "arcs", color=VIOLET, rotate=250)]
    else:
        spectrum = [(m.STAR12, "lines"), (m.STAR_RING, "arcs"), (m.WEDGES, "lines"), (m.FOUR_RINGS, "arcs"),
                    (m.PINWHEEL, "lines"), (m.SAW_RING, "arcs"), (m.STAR8, "lines"), (m.PETALS, "arcs")]
        steps = [spec(m.PETALS, "arcs", color=WHITE, rotate=239)]
        steps.extend(spec(pic, group, color=c, rotate=245, wave=150)
                     for (pic, group), c in zip(spectrum, m.RAINBOW))
        steps.append(spec(m.SUN, "arcs", color=m.CYCLE, rotate=255))
    return steps[::-1] if reply else steps


def _attack(s: Score, n: int, label: str, points, names=("sound_system",), role=None):
    """Send the list while blanked. No part of the following illustration can arrive on the pickup."""
    s.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
    scenes = G.fit(_break(n), 3)
    s._add(show.program(bar(n), label, scenes), scenes=scenes, role=role, names=("burst",), lands=[])
    s.pic(n + 1, 1, f"THE MOTIF: {label} / speaker response", points, {6: 146}, names=names, role=role)


def _drop1(s: Score) -> None:
    """Bars 24-55, green, gold and white: THE MOTIF with the A-Knot drawing itself in, in twelve rays; a picture on
    every line of the chopped chant; beam lists between that change every two beats."""
    m = motion
    gw, wg, gg = ("green", "white"), ("white", "green"), ("yellow", "green")
    _attack(s, 24, "DROP 1: white spokes to pumping cones, the A-Knot drawing itself in",
            drawn_knot(0.7, 34, 0.5, dy=210) + P("sound_system", 1, wg, 169, y=-58)
            + m.radial(12, ("green", "yellow"), 335, 255), ("sound_system", "knot"), "d0")
    _line(s, 26, lambda: s.chant("d1", ("Drop 1, line 14: a comic burst, gold", P("shock", 1, gg, 250), {6: 200}, ("shock",))),
          (("Break response: cones in reverse", _break(24, reply=True)),), single=True, reply_beat=3.5)
    _line(s, 28, ("Drop 1, line 15: a loudspeaker throwing three rings, in green rays", P("speaker", 3, wg, 220) +
                  m.rays_round(8, "green", 280, 335), {11: 150}, ("speaker",)),
          (("Drop 1: a star flashing on every beat, gold and white", flashes(GOLD, WHITE)[:4]),
           ("Drop 1: scissors of light, green and gold", busy(m.scissor(GREEN, GOLD, 0), "twist")[:8])), role="d2")
    _line(s, 30, ("Drop 1, line 16: the lion, calm, in a wheel of gold beams", P("lion", 0, ("yellow", "white"), 190) +
                  m.radial(12, ("green",), 335, 250), {11: 150}, ("lion",)),
          (("Drop 1: rails of light, a ceiling and a floor, green and white", busy(m.rails(GREEN, WHITE, 0))[:6]),
           ("Drop 1: orbiting rings, gold and green", m.orbit(GOLD, GREEN, 1))), role="d3", single=True)
    _line(s, 32, ("logo:knot_echo", "Drop 1, line 17: the A-Knot printed twice, a little apart, on a zoom pulse, green and white",
                  dict(colors=("green", "white"), names=("knot",))),
          (("Drop 1: a pinwheel of beams, gold and white", busy(m.pinwheel(GOLD, WHITE, 0), "twist")[:6]),
           ("Drop 1: gates of light rushing, green and gold", busy(m.gate_rush(GREEN, GOLD, 0), "flip")[:8])), role="d4")
    _line(s, 34, ("Drop 1, line 18: a kick drum, hit, in green rays", P("kick_drum", 3, wg, 230) + m.rays_round(8, "yellow", 280, 335),
                  {6: 170}, ("kick_drum",)),
          (("Drop 1: weave of beams, green and white", busy(m.weave(GREEN, WHITE, 0))[:6]),
           ("Drop 1: the star strobing, gold", m.star_strobe(GOLD, WHITE, 0)[:8])), role="d5")
    _line(s, 36, lambda: s.chant("d6", ("Drop 1, line 19: a comic burst, green", P("shock", 0, gw, 250), {6: 200}, ("shock",))),
          (("Drop 1: a curtain of beams scanning, gold and green", busy(m.curtain(GOLD, GREEN, 0), "flip")[:6]),
           ("Drop 1: ladders of light running, green and white", busy(m.ladder(GREEN, WHITE, 1))[:8])))
    _line(s, 38, ("Drop 1, line 20: a dancer throwing an arm up", P("dancer", 0, wg, 230), {9: 170, 11: 60}, ("dancer",)),
          (("Drop 1: tunnels of light, gold and white", rings_out(GOLD, WHITE, 2)),),
          second=("Drop 1, line 20: the dancer jumps", P("dancer", 3, gw, 250) + m.sheets((-300,), "yellow"), {11: 140}, ("dancer",)), role="d7")
    _line(s, 40, ("Drop 1, line 21: headphones, the sound going out of them", P("headphones", 1, ("white", "yellow"), 230), {11: 150}, ("headphones",)),
          (("Drop 1: a fan thrown over, gold and green", m.fan_scan(GOLD, GREEN, 1)[:6]),
           ("Drop 1: the lattice, green and white, flipping", busy(m.lattice(GREEN, WHITE, 1), "flip")[:8])), role="d8")
    _line(s, 42, ("Drop 1, line 22: the decks spinning", P("decks", 1, ("white", "green"), 240), {8: 180}, ("decks",)),
          (("Drop 1: rings thrown out of the speakers, green and white", rings_out(GREEN, WHITE, 2)),), role="d9",
          second=("geo:torus_3_7", "Drop 1: a torus tumbling, green and gold", dict(colors=("green", "yellow"))))
    _line(s, 44, lambda: s.chant("d10", ("Drop 1, line 23: a comic burst, gold and white", P("shock", 1, ("white", "yellow"), 250), {6: 200}, ("shock",))),
          (("Drop 1: scissors strobing, white and green", m.strobe(busy(m.scissor(WHITE, GREEN, 1))[:8])),
           ("Drop 1: rings thrown out, green and gold", rings_out(GREEN, GOLD, 1))))
    s.pic(46, 0, "Drop 1, line 24: THE MOTIF: the cones pushed out, the sound going out both sides, in a ring of gold rays",
          P("sound_system", 1, ("white", "green"), 200) + m.rays_round(14, "yellow", 250, 335), {6: 170}, role="d11", names=("sound_system",))
    s.lit(46, "Drop 1: a star flashing on every beat, green and gold", flashes(GREEN, GOLD)[:6], 2, beat=3)
    s.lit(47, "Drop 1: a cross clicking round, white and gold", busy(m.cross_click(WHITE, GOLD, 0))[:8], 3, beat=1)
    _line(s, 48, ("Drop 1, line 25: a crowd with its hands up", P("people", 2, wg, 240), {11: 160}, ("people",)),
          (("Drop 1: gates of light rushing, gold and white", busy(m.gate_rush(GOLD, WHITE, 1), "twist")[:6]),
           ("Drop 1: weave of beams strobing, green and gold", m.strobe(busy(m.weave(GREEN, GOLD, 1))[:8]))), role="d12")
    _line(s, 50, ("Drop 1, line 26: palm trees in the wind", P("palm", 1, ("green", "yellow"), 230) + m.sheets((-300,), "green"),
                  {11: 170}, ("palm",)),
          (("Drop 1: a fan thrown side to side, green and gold", m.fan_scan(GREEN, GOLD, 2)[:6]),
           ("Drop 1: pinwheels, white and green", busy(m.pinwheel(WHITE, GREEN, 1), "twist")[:8])), role="d13")
    _line(s, 52, ("Drop 1, line 27: a drum kit, the sticks coming down", P("drum_kit", 1, ("white", "yellow"), 230), {11: 160}, ("drum_kit",)),
          (("Drop 1: the star strobing, green and white", m.star_strobe(GREEN, WHITE, 1)[:6]),
           ("Drop 1: tunnels of light, gold and green", rings_out(GOLD, GREEN, 0))), role="d14")
    s.pic(54, 0, "Drop 1, line 28: lightning striking, in a wheel of green beams", P("bolt", 0, ("yellow", "white"), 230) +
          m.radial(10, ("green",), 335, 250), {11: 180}, role="d15", names=("bolt",))
    s.lit(54, "Drop 1: ladders of light, gold and white, winding down", busy(m.ladder(GOLD, WHITE, 0))[:6], 2.66, beat=3)


def _verse2(s: Score) -> None:
    """Bars 55-71, blue and violet: the verse told the second way; THE MOTIF doubled, cold; the projector's own
    flowers opening."""
    m = motion
    vb, bv, wv = ("purple", "blue"), ("blue", "purple"), ("white", "purple")
    s.pic(*s.on("w0"), "Verse 2, line 29: the singer, her arm up, her voice going out, in violet rays", P("singer", 1, wv, 230) +
          m.rays_round(8, "purple", 280, 335), {11: 150}, role="w0", names=("singer",))
    s.lib(56, 2.5, "haze:liquid_sky", "Verse 2, haze: a sheet overhead swelling like water, blue and violet", colors=bv)
    s.lib(*s.on("w1"), "logo:knot_badge", "Verse 2, line 30: the A-Knot in a ring like an enamel pin, turning, violet and blue",
          colors=("purple", "blue"), names=("knot",), role="w1")
    s.pic(58, 2.5, f"Verse 2, line 30: her name, '{WORD}', handwritten ({NAME_FONT}, violet), a blue rule over it",
          motion.lettering(WORD, NAME_FONT, "violet", 190, budget=86, width=300, y=-20) + rules("blue", 170), {11: 200}, text=WORD, role="w1")
    s.pic(*s.on("w2"), "Verse 2, line 31: two speech bubbles", P("bubble", 1, wv, 220), {6: 150}, role="w2", names=("bubble",))
    s.accent("w2", 60, 2.75, -4, "white", m.corner_fans(3, ("purple", "blue"), 0.26),
             ("Verse 2, line 31: an ear, hearing the talk", P("ear", 1, ("white", "blue"), 230), {11: 150}, ("ear",)))
    s.pic(*s.on("w3"), "Verse 2, line 32: a climber going up the mountain", P("mountain_climber", 0, bv, 240), {11: 150},
          role="w3", names=("mountain_climber",))
    s.pic(62, 3.0, "Verse 2, line 32: her ambition: a rocket taking off, in violet rays", P("rocket", 1, ("white", "purple"), 220) +
          m.rays_round(6, "blue", 280, 335), {10: 175}, role="w3", names=("rocket",))
    s.pic(*s.on("w4"), "Verse 2, line 33: a stranger with a question mark for a head", P("stranger", 1, wv, 240) +
          m.sheets((-300,), "blue"), {11: 150}, role="w4", names=("stranger",))
    s.accent("w4", 64, 3, -7, "violet", rules("white", 170),
             ("Verse 2, line 33: a question mark, tilted, turning", P("question", 3, ("purple", "white"), 230), {8: 180}, ("question",)))
    s.pic(*s.on("w5"), "Verse 2, line 34: the globe turning: where from", P("globe", 0, ("white", "blue"), 230), {8: 170},
          role="w5", names=("globe",))
    s.accent("w5", 66, 3, -1, "white", m.sheets((-200, 200), "purple"),
             ("Verse 2, line 34: a pin dropped on it, violet", P("pin", 1, vb, 210) + m.rays_round(8, "purple", 270, 335), {10: 160}, ("pin",)))
    s.pic(*s.on("w6"), "Verse 2, line 35: creation: the sun coming up", P("sun", 0, ("white", "blue"), 230) + m.sheets((-300,), "purple"),
          {6: 140}, role="w6", names=("sun",))
    s.pic(68, 3.0, "Verse 2: THE MOTIF doubled, cold: the silent stack inside the pumping one, blue and violet",
          P("sound_system", 1, bv, 230) + P("sound_system", 0, ("white",), 110), {11: 150}, role="w6", names=("sound_system",))
    s.lib(*s.on("w7"), "prog:animation_a:42", "Verse 2, line 36: creation: flowers opening (the projector's own animation)",
          beats=10, recolor=(VIOLET,), names=("flowers",), role="w7")


def _build2(s: Score) -> None:
    """Bars 72-79, THE HAZE SECTION, violet and white: beams in the air and no picture; a new haze look on every line
    of the chant, lists flashing on every beat between; the riser into the dark."""
    m = motion
    vw, wv = ("purple", "white"), ("white", "purple")
    s.lib(*s.on("h0"), "haze:searchlights", "The haze build, line 37: searchlights swinging through the room, violet and white", colors=vw,
          names=(), role="h0")
    s.lit(73, "The haze build: a fan thrown on every beat, violet and white", [spec(motion.FAN5, color=(VIOLET, WHITE)[i % 2], rotate=(16, 48)[i % 2],
                                                                                    hmove=190) if i % 2 == 0 else motion.OFF for i in range(8)], 4)
    s.lib(*s.on("h1"), "haze:scissor_planes", "The haze build, line 38: two planes of light scissoring, white and violet", colors=wv,
          names=(), role="h1")
    s.lit(75, "The haze build: a star flashing on every beat, violet and white", flashes(VIOLET, WHITE, motion.STAR12), 4)
    s.lib(*s.on("h2"), "haze:double_helix", "The haze build, line 39: a double helix of beams sweeping across, violet and white", colors=vw,
          names=(), role="h2")
    s.lit(77, "The haze build: the beams' vortex flashing on every beat, white and violet", flashes(WHITE, VIOLET, motion.WEDGES, hmove=200), 4)
    s.rise(78, "Riser, line 40: the flashes on every beat coming faster and faster, violet and white",
           lambda i: spec(m.STAR12, color=(VIOLET, WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=225), 3.6, 0.3, 0.1,
           role="h3", names=("flashes",))


def _drop2(s: Score) -> None:
    """Bars 80-111, red, gold and green: THE MOTIF as a wall of sound in twenty-four rays; the lion; the word; the
    knot in a halo; the projector's own winged lion; a picture on every line."""
    m = motion
    ry, yr, gr = ("red", "yellow"), ("yellow", "red"), ("green", "red")
    _attack(s, 80, "DROP 2: gold teeth to snapping jaws, a double stack in a crown",
            P("sound_system", 2, yr, 208) + m.radial(24, ("red", "yellow", "green"), 335, 255), role="e0")
    _line(s, 82, lambda: s.chant("e1", ("Drop 2, line 42: a comic burst, red and gold", P("shock", 1, ry, 250), {6: 210}, ("shock",))),
          (("Break response: jaws in reverse", _break(80, reply=True)),), single=True, reply_beat=3.5)
    _line(s, 84, ("Drop 2, line 43: the lion roaring, in a wheel of red beams", P("lion", 1, yr, 200) + m.radial(12, ("red",), 335, 250),
                  {11: 170}, ("lion",)),
          (("Drop 2: scissors of light, gold and red", busy(m.scissor(GOLD, RED, 1), "twist")[:6]),
           ("Drop 2: tunnels of light, red and green", rings_out(RED, GREEN, 2))), role="e2")
    _line(s, 86, ("logo:knot_halo", "Drop 2, line 44: the A-Knot radiating short rays, pulsing, gold and red", dict(colors=("yellow", "red"), names=("knot",))),
          (("Drop 2: the star strobing, red and gold", m.star_strobe(RED, GOLD, 2)[:6]),), role="e3",
          second=("Drop 2, line 44: a microphone, its voice going out", P("microphone", 1, ("white", "red"), 220), {11: 160}, ("microphone",)))
    s.lib(*s.on("e4"), "prog:animation_a:2", "Drop 2, line 45: a winged lion (the projector's own animation)", beats=8,
          recolor=(GOLD,), names=("winged_lion",), role="e4")
    _line(s, 90, lambda: s.chant("e5", ("Drop 2, line 46: a comic burst, gold", P("shock", 0, yr, 250), {6: 210}, ("shock",))),
          (("Drop 2: gates of light rushing, red and gold", busy(m.gate_rush(RED, GOLD, 1), "twist")[:6]),
           ("Drop 2: orbiting rings, green and gold", m.orbit(GREEN, GOLD, 0))))
    _line(s, 92, ("Drop 2, line 47: a hand drum, slapped", P("hand_drum", 1, ("yellow", "red"), 230), {11: 170}, ("hand_drum",)),
          (("Drop 2: curtains of beams scanning, red and gold", busy(m.curtain(RED, GOLD, 1), "flip")[:6]),
           ("Drop 2: a cross clicking round, green and red", busy(m.cross_click(GREEN, RED, 0), "twist")[:8])), role="e6")
    _line(s, 94, ("Drop 2, line 48: a torch held up, burning", P("torch", 3, ry, 230), {11: 170}, ("torch",)),
          (("Drop 2: pinwheels, gold and green", busy(m.pinwheel(GOLD, GREEN, 2), "twist")[:6]),
           ("Drop 2: weave of beams strobing, red and gold", m.strobe(busy(m.weave(RED, GOLD, 0))[:8]))), role="e7")
    _line(s, 96, ("Drop 2, line 49: the sound system pumping, red", P("sound_system", 1, ("yellow", "red"), 220) + m.sheets((-300, 300), "green"),
                  {6: 170}, ("sound_system",)),
          (("Drop 2: tunnels of light, green and gold", rings_out(GREEN, GOLD, 2)),), role="e8",
          second=("geo:rose_4", "Drop 2: a rose of four petals turning like a coin, red and gold", dict(colors=("red", "yellow"))))
    _line(s, 98, ("Drop 2, line 50: a dancer, crouching", P("dancer", 2, ("yellow", "red"), 230), {9: 170, 11: 60}, ("dancer",)),
          (("Drop 2: a fan thrown over, green and gold", m.fan_scan(GREEN, GOLD, 0)[:6]),
           ("Drop 2: rails of light pumping, red and gold", busy(m.rails(RED, GOLD, 1))[:8])), role="e9")
    _line(s, 100, ("Drop 2, line 51: the lion roaring, gold, in red rays", P("lion", 1, ("yellow", "red"), 210) + m.rays_round(10, "red", 270, 335),
                   {11: 170}, ("lion",)),
          (("Drop 2: the star flashing on every beat, red and gold", flashes(RED, GOLD)[:4]),
           ("Drop 2: scissors strobing, green and red", m.strobe(busy(m.scissor(GREEN, RED, 0))[:8]))), role="e10")
    _line(s, 102, ("Drop 2, line 52: a crowd with its hands up", P("people", 0, ry, 240), {11: 160}, ("people",)),
          (("Drop 2: tunnels of light, gold and red", rings_out(GOLD, RED, 1)),
           ("Drop 2: a lattice flipping, red and green", busy(m.lattice(RED, GREEN, 2), "flip")[:8])), role="e11")
    _line(s, 104, ("Drop 2, line 53: the record spinning", P("record", 3, ("yellow", "red"), 230), {6: 200}, ("record",)),
          (("Drop 2: a fan thrown over, red and gold", m.fan_scan(RED, GOLD, 2)[:6]),), role="e12",
          second=("geo:star_7_3", "Drop 2: a star of seven turning fast, red and gold", dict(colors=("red", "yellow"))))
    _line(s, 106, lambda: s.chant("e13", ("Drop 2, line 54: a comic burst, green", P("shock", 1, gr, 250), {6: 210}, ("shock",))),
          (("Drop 2: gates of light rushing, gold and green", busy(m.gate_rush(GOLD, GREEN, 2), "flip")[:6]),
           ("Drop 2: ladders of light, red and gold", busy(m.ladder(RED, GOLD, 1))[:8])))
    _line(s, 108, ("Drop 2, line 55: the dancer jumping", P("dancer", 3, ("yellow", "red"), 250), {9: 170, 11: 60}, ("dancer",)),
          (("Drop 2: the star strobing, gold and red", m.star_strobe(GOLD, RED, 0)[:6]),
           ("Drop 2: rings thrown out, red and green", rings_out(RED, GREEN, 0))), role="e14")
    s.pic(110, 0, "Drop 2, line 56: lightning striking, in a wheel of red and gold beams", P("bolt", 1, ("yellow", "white"), 230) +
          m.radial(12, ("red", "yellow"), 335, 250), {11: 180}, role="e15", names=("bolt",))
    s.lit(110, "Drop 2: a cross clicking round, red and gold, the voice going", busy(m.cross_click(RED, GOLD, 1))[:6], 4, beat=3)


def _jungle(s: Score) -> None:
    """Bars 112-127, green and violet: the voice gone: THE MOTIF among fans of beams; the projector's own big cat;
    palms and a toucan; the knot at the end of a tunnel; a haze sweep; the lion; a tunnel run; waves; a riser."""
    m = motion
    gv, vg = ("green", "purple"), ("purple", "green")
    _attack(s, 112, "THE JUNGLE: the eye opens, crossed claws from four corners",
            P("sound_system", 2, ("white", "green"), 204)
            + m.corner_fans(5, vg, 0.31) + m.corner_fans(5, gv, 0.31, bottom=False))
    s.lib(114, 0, "prog:animation_a:34", "The jungle: a big cat prowling (the projector's own animation)", beats=8, recolor=(GREEN,),
          names=("big_cat",))
    _line(s, 116, ("The jungle: palm trees in the wind and a toucan on a branch", P("palm", 0, gv, 150, x=-150) +
                   P("toucan", 1, vg, 150, x=150), {11: 170}, ("palm", "toucan")),
          (("Break response: claws in reverse", _break(112, reply=True)),), single=True, reply_beat=3.5)
    _line(s, 118, ("logo:knot_target", "The jungle: the A-Knot at the end of a tunnel of rings, green and violet",
                   dict(colors=("green", "purple"), names=("knot",))), (("The jungle: rings thrown out, violet and green", rings_out(VIOLET, GREEN, 0)),),
          second=("haze:light_sheet_sweep" if HAZE_SWEEPS[112] else "haze:laser_harp",
                  ("The jungle, haze sweep: a sheet of light swept up and down the room, violet" if HAZE_SWEEPS[112] else
                   "The jungle: a laser harp, violet and green"), dict(colors=vg)))
    _line(s, 120, ("The jungle: the lion, calm, in violet rays", P("lion", 0, ("green", "white"), 200) + m.rays_round(10, "purple", 270, 335),
                   {11: 160}, ("lion",)),
          (("The jungle: a cross clicking round, green and violet", busy(m.cross_click(GREEN, VIOLET, 1), "twist")[:8]),),
          second=("seq:tunnel_run", "The jungle: a tunnel run: rings rushing past, green and violet", dict(beats=6, recolor=(GREEN, VIOLET))))
    _line(s, 122, ("geo:waves_storm", "The jungle: a storm of waves, green and violet", dict(colors=gv)),
          (("The jungle: scissors of light, violet and green", busy(m.scissor(VIOLET, GREEN, 2), "twist")[:6]),
           ("The jungle: the star strobing, green and violet", m.star_strobe(GREEN, VIOLET, 1)[:8])))
    _line(s, 124, ("The jungle: a dancer, an arm thrown up, in a wheel of green beams", P("dancer", 1, ("white", "purple"), 220) +
                   m.radial(10, ("green",), 335, 250), {9: 170, 11: 60}, ("dancer",)),
          (("The jungle: a fan thrown over, green and violet", m.fan_scan(GREEN, VIOLET, 2)[:6]),),
          second=("geo:trefoil", "The jungle: a trefoil swaying, violet and green", dict(colors=vg)))
    s.rise(126, "Riser: twelve beams strobing faster and faster, green and violet", lambda i: spec(m.STAR12, color=(GREEN, VIOLET)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 3.6, 0.3, 0.1)


def _peak(s: Score) -> None:
    """Bars 128-143: THE RAINBOW. The wall of sound in every colour in twenty-six rainbow rays; the knot in
    every colour; the lion, the dancer, the crowd, the singer in every colour; a haze sweep; the title in rays;
    the producer's tag gets the microphone."""
    m, r = motion, motion.rainbow
    _attack(s, 128, "THE PEAK: white sunburst splitting into the full spectrum",
            R("sound_system", 2, 210) + m.radial(26, SIX, 335, 259))
    _line(s, 130, ("Rainbow: the A-Knot, upright, a colour a stroke, in six beams of every colour",
                   rainbow_knot(44) + m.radial(6, SIX, 335, 260), {11: 200}, ("knot",)),
          (("Break response: spectrum in reverse", _break(128, reply=True)),), single=True, reply_beat=3.5)
    _line(s, 132, ("Rainbow: the lion roaring, every colour, in six rays of every colour", R("lion", 1, 210) + m.radial(6, SIX, m.E, 300),
                   {11: 170}, ("lion",)),
          (("Rainbow: the woven lattice in every colour", busy(r(m.weave, 0), "twist")[:8]),),
          second=("haze:beam_sweep" if HAZE_SWEEPS[128] else "haze:three_planes",
                  ("Rainbow, haze sweep: one beam swept across the room, white" if HAZE_SWEEPS[128] else "Rainbow: three planes of light swinging"),
                  dict(colors=("white", "cyan"))))
    _line(s, 134, ("Rainbow: the dancer jumping, every colour, fans of every colour from the corners", R("dancer", 3, 230) + m.corner_fans(3, SIX),
                   {9: 170, 11: 60}, ("dancer",)),
          (("Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 0), "twist")[:6]),
           ("Rainbow: starbursts and rings", m.burst(m.RAINBOW, 1)[:8])))
    _line(s, 136, ("Rainbow: a crowd with its hands up, every colour, under the A-Knot, white", R("people", 2, 200, y=-60) +
                   knot(22, 150, 230), {11: 170}, ("people", "knot")),
          (("Rainbow: scissors in every colour", busy(r(m.scissor, 1), "twist")[:6]),
           ("Rainbow: the lattice in every colour, flipping", busy(r(m.lattice, 0), "flip")[:8])))
    _line(s, 138, ("Rainbow: the singer, her arm up, every colour, in six rays", R("singer", 1, 230) + m.radial(6, SIX[::-1], m.E, 300),
                   {11: 170}, ("singer",)),
          (("Rainbow: rings thrown out in every colour", busy(r(m.tunnel, 2))[:8]),),
          second=("Rainbow: a comic burst in every colour, spinning", R("shock", 1, 250), {6: 220}, ("shock",)))
    title = block("JUNGLIST", "white", 110, 120, width=280)
    s.pic(140, 0, "Rainbow: the title's word, 'JUNGLIST', white, in ten rays of every colour", title + m.radial(10, SIX, 335, 285),
          {11: 230}, text="JUNGLIST", names=())
    s.lit(140, "Rainbow: curtains in every colour", busy(r(m.curtain, 1), "flip")[:6], 2, beat=3)
    s.lit(141, "Rainbow: rings thrown out in every colour", busy(r(m.tunnel, 0))[:8], 3, beat=1)
    s.lib(142, 0, "geo:spirograph_7_2", "Rainbow: a spirograph of seven tumbling, gold and white, winding down", colors=("yellow", "white"), least=0.5)
    s.pic(*s.on("t0"), "The tag, line 57: a microphone, the voice going out, every colour", R("microphone", 1, 230), {11: 170},
          role="t0", names=("microphone",))


def _outro(s: Score) -> None:
    """Bars 144-160, gold and white, answering the intro: the singer in gold on the tag's last word; the sun up over
    the flower; the credits; the knot in a gradient; THE MOTIF drawing itself in beside the knot; dark."""
    m = motion
    gw, wg = ("yellow", "white"), ("white", "yellow")
    s.pic(*s.on("t1"), "The tag, line 58: the singer again, in gold, two rules of light", P("singer", 0, wg, 230) + m.sheets((-300, 300), "yellow"),
          {9: 150, 11: 120}, role="t1", names=("singer",))
    s.lib(145, 2.0, "haze:gateway", "Outro, haze: a gateway of light breathing slowly, gold and white", colors=gw)
    s.pic(146, 2.0, "Outro: the answer: the sun up over the flower, gold", P("sun", 1, gw, 110, y=170) + P("sprout", 2, ("white", "yellow"), 150, y=-110),
          {8: 175, 11: 120}, names=("sun", "sprout"))
    s.pic(148, 0, f"Credit: '{CREDITS[0]}' in {CHANT_FONT}, gold, between two rules of white light",
          block(CREDITS[0], "gold", 100, 200) + m.sheets((-200, 230), "white"), CREDIT_MOTION, names=(), text=CREDITS[0], least=0.5)
    s.pic(150, 0, f"Credit: '{CREDITS[1]}' in {CHANT_FONT}, white over a gold rule",
          motion.stacked(CREDITS[1].split(), CHANT_FONT, "white", 140) + m.sheets((-250,), "yellow"), CREDIT_MOTION, names=(),
          text=CREDITS[1], least=0.5)
    s.pic(152, 0, f"The title: '{CREDIT_TITLE}' in {CHANT_FONT}, gold over white",
          motion.stacked(CREDIT_TITLE.split(), CHANT_FONT, "gold", 128), CREDIT_MOTION, text=CREDIT_TITLE, least=0.5)
    s.lib(154, 0, "logo:knot_gradient", "Outro: the A-Knot in a gradient, a slow wave through it, gold", colors=gw, names=("knot",))
    s.lib(155, 2.0, "haze:breathing_cone", "Outro, haze: a cone of light breathing, gold and white", colors=wg)
    s.pic(157, 0, "Outro: THE MOTIF at the end: the sound system and the A-Knot both drawing themselves in, gold and white",
          P("sound_system", 0, gw, 165, x=-140) + drawn_knot(0.9, 60, 0.8, dx=150),
          {12: 140, 11: 120}, names=("sound_system", "knot"))
    s.dark(bar(159, 0), "end")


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
    for part in (_verse1, _build1, _drop1, _verse2, _build2, _drop2, _jungle, _peak, _outro):
        part(s)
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
    """python -m shows.tracks.nancy_junglist [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/nancy-junglist-icons.png"))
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
