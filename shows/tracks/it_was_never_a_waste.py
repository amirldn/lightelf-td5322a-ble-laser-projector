"""it was never a waste by MAPLO: a laser show scored to the song, bar by bar.

The recording and checked highlights are private files in music/ (it-was-never-a-waste.mp3
and it-was-never-a-waste-captions.txt). The original storyboard below used a different song's lyrics.
Its scene names and phrase slots describe the artwork, not a verified transcript. Only the checked
highlights supply default lyric words. A pin names the slot bar, and its word may appear later in that slot.

THE GRID. 136.0 BPM, the first downbeat at 0.017 s, so bar n starts at 0.017 + 1.7647 n seconds. The kick grid
(tools.beatgrid) gives 136.001 BPM and a first beat at 0.017 s and the analyser agrees (136.001, bar 0 at 0.017 s,
its downbeat score on that beat 4.96 against 0.39 for the next best). The tempo is the real one, not a double: the
kick is four to the floor on every beat, melodic house. The bar lines are checked on the song: the bass comes in on
bar 16 (28.25 s), dips for bars 22-23 and is back on 24; the drop thins on bar 38 and the break (no bass) runs from
bar 39; the bass is back on bar 56 (98.84 s); bars 64-71 are near silence; it is back on bar 80 (141.19 s) for four
bars, thins for 84-87, and the long drop runs from bar 88 (155.31 s), with the bass cut out for bar 95 and again for
bar 103; the last drop lands on bar 104 (183.54 s) and the track stops dead after bar 127 (the music is gone by bar
128, 225.9 s).

THE SONG, as whole bars (a parent's voice to a child, sung over melodic house: two verses and a bridge, twice):

    bars   0-15  intro: the first verse (the child's life is theirs to choose), over pads and stabs
    bars  16-31  DROP 1: the second verse (errors made, nothing lost, keeping on, bad weather, a purpose)
    bars  32-39  drop 1, the hook: a chopped vocal on a two-bar cycle, no lines
    bars  40-55  the break and build: the bridge (the parent's effort, their own fire dying, their body, warmth, the child's fire, the spark it gave)
    bars  56-63  DROP 2: the hook again
    bars  64-71  the near-silent break: no voice at all
    bars  72-79  the build: the first verse again
    bars  80-87  DROP 3 (four bars) and a build: the verse ends, the second verse begins
    bars  88-95  DROP 4: the second verse goes on
    bars  96-103 drop 4: the bridge again
    bars 104-127 DROP 5, THE PEAK: the bridge's last lines, then the hook to the end
    bar  128     the song has stopped

Where the words go was measured on the song, but the voice is buried in this mix, so treat it as good to about a beat
(a quarter beat in the sparse intro and break). The voice was separated from the loop (a nearest-neighbour filter
on the mid channel, then the harmonic part, the 250-3000 Hz band), its onsets taken per section and the sections
matched by the voice's chroma bar against bar. The intro's lines start at 0:2, 2:0, 3:2.25, 5:2.75, 6:2.25, 8:0.25 and
9:3 (bar:beat), every one an onset of the separated voice or of the analyser's vocal finder. The second verse sits on
the same melody sixteen bars later (its onsets at 21:2.75, 24:0.25 and 25:3 fall on the intro's plus sixteen). The
bridge starts its four phrases at 40:2, 42:2.25, 44:1.5, 48:1 with the short lines between, and comes back fifty-six
bars later on the same onsets (the second time at 95.6, 98.1, 101.5 and 105.6 bars by the analyser, against 96:2,
98:2.25, 101:2.25 and 106:0.25 here). The second time through the verses the voice is in the build from bar 72 (its
onsets at 72:2.5, 75:1.25, 77:2.5 and 80:1) and then over drops 3 and 4 (82:1.75, 85:1.25, 88:0, 89:2, 91:2.2, 93:2.2);
those in a full drop are placed by the page's order and that flow. The bars where the hook is chopped (32-39, 56-63,
112-127) carry no line of the page.
`.venv/bin/python -m shows.tracks.it_was_never_a_waste --slots --no-words` prints where each line lands without its
words.

THE STORY the pictures tell: a parent hands a child a torch. The child takes it, climbs, falls, gets up; the parent's
own fire burns low; at the end the child, grown, holds the torch up high.
  * Intro, the first verse, blue and white with a small gold flame: THE MOTIF far off, a small flame on a torch in a
    ring of blue rays; an eye (face to face); a sun (all will be well); a fork in the road (the choice is theirs);
    a road to the horizon (a life ahead); the scales (the weight is theirs); a heart (a feeling); the fork again, the chosen way
    lit, under the first word of the line that comes back four times. The A-Knot in a viewfinder (looking); a
    lissajous figure, a bloom, a riser.
  * Drop 1, the second verse, gold, white and red: THE MOTIF lit, a tall flame in sixteen gold beams; a tangle
    (errors); an hourglass run out with its word (the title line: nothing lost); parent and child hand in hand (close by); a
    climber on the mountain (keeping on); a storm cloud with lightning (bad weather); a flower opening
    (a purpose); the road with a runner on it under the line that comes back. Then a haze sweep (this drop's roll),
    fans, flame-shaped nested triangles, the A-Knot in a hexagon, star chases.
  * The hook, gold and red: a beam look a bar, never the same twice (pinwheels, a gem, a star of beams building up, a
    pentagram, a weave, the A-Knot in a diamond, a bloom, a curtain swaying).
  * The bridge, violet, cyan and white: hands in prayer (the effort); a candle (a light going out); A SKELETON
    (the parent's body); a letter (a message); the sun (warmth); THE TORCH blazing (the child's fire); a dancer
    (dancing); a light bulb on (a spark of an idea); a cone, arcs, a ring between posts, a flower clock between.
  * Drop 2, red and white: THE MOTIF handed on, the torch tipped, beside the A-Knot in twenty red rays; a wheel shatters
    into white, a lissajous knot, the projector's own EAGLE soaring (free to choose its course), clicking crosses, a star strobing, rails racing.
  * The near silence, bars 64-71, blue and white: EIGHT BARS of beams in the haze and no picture (a ladder climbing,
    beams rising from the corners, a portal breathing, a liquid sky, an X behind curtains, a harp sweep, a sheet
    rocking, a sunburst breathing).
  * The first verse again, green, white and cyan, every picture a new one for the same line: two eyes, a figure
    with both arms up (all well), a coin spinning (a choice), a seedling (growing), two hands (the weight is theirs), DROP 3: a
    heart beating in a ring of green rays (a feeling), footsteps walking on (the line that comes back).
  * The second verse again, cyan to gold, red and white: the tangle again, the hourglass turning, the child walking
    on alone while the parent waves; DROP 4 out of the dark: THE MOTIF on the summit, the climber with the torch and
    the flag (keeping on); the storm passing, the sun breaking out (bad weather); the projector's own LOTUS opening
    (a purpose); the torch tipped in a ring of rays under the line that comes back; the A-Knot drawing
    itself in.
  * The bridge again, violet, red and white: praying hands, a bonfire burning low (a fire dying), the skeleton dancing,
    the letter sealed with a heart.
  * THE PEAK, THE RAINBOW from bar 104: the torch blazing in thirty beams of every colour (warmth); a heart in
    every colour (the child's passion); the projector's own DANCER (dancing); the light bulb in every colour
    (a spark of an idea); fireworks, scissors, orbits, a cube and star figures; THE END OF THE STORY: the child, grown, holding the
    torch up high beside the parent, in every colour (the end answers the intro, where the flame was small and far
    off); the A-Knot in every colour; the credits.
  * The motif: THE TORCH (our own drawing: `torch`). A small flame in blue rays (bar 0); lit tall in sixteen gold beams
    (bar 16); tipped as it is handed on, beside the A-Knot, in twenty red rays (bar 56); carried to the summit by the
    climber in twenty-four gold and red beams (bar 88); blazing in thirty rainbow beams (bar 104).
  * The line that comes back four times (`WAY_LOOKS`) never looks the same: a word of it under the fork in the road,
    blue; under the road with a runner, gold and red; under footsteps walking on, cyan; under the torch tipped in a
    ring of rays, gold and red.

WHAT SETS IT APART: a fire palette that warms up as the story goes (blue night, gold flame, violet prayer, red fire,
green growth) with the rainbow kept for the last drop; words in Roman Duplex, Hershey's bold double-stroke roman, one
colour (the plain font for long words and the credits); the motif is a torch, and the signature family is RISING LIGHT: things
that climb, open or breathe upward (seq: fan build, cone breath, flower clock, firework; geo:
lissajous 5:4, nested triangles, pentagram, gem, horizon grid run, star 9:4, cube; haze: ladder climb,
portal, harp sweep; reel: corner beams, cross curtain, arcs, ring and posts, wavy ring, curtain). Shared looks: six
A-Knot forms (in a viewfinder, in a hexagon, in a diamond, beside the motif, drawing itself in, in every
colour), three of the projector's own animations (an eagle, a lotus, a dancer). A drop gets a haze sweep
between its pictures one time in three, by a seeded roll (`haze_drops`): this song's dice gave it to drops 1 and 3.

COLOUR, a plan per section: blue, white and gold (intro); gold, white and red (drop 1 and the hook); violet, cyan and
white (the bridge); red and white (drop 2); blue and white (the haze); green, white and cyan (the verse again);
cyan, then gold, red and white (drop 4); violet, red and white (the bridge again); THE WHOLE RAINBOW only from bar 104
(PEAK); gold and white for the credits.

CREDITS: MAPLO, two bars, then the title in two lines, two bars, over the last bars of the hook; dark as the song
stops.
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
from ..lyrics import Slot, matches_page, pin_captions, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "it was never a waste"
ARTIST = "MAPLO"
CREDITS = ("MAPLO",)
AUDIO = "music/it-was-never-a-waste.mp3"
# Reject the previously misidentified song even when supplied as an explicit page.
WRONG_PAGE = "0011e7e2c080bca0bda3fc7b6ea9c5770feb0c356055ab3af3cc1eb76866a61e"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "it-was-never-a-waste-captions.txt"
DURATION = 229.4

BPM = 136.001
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.017                     # the first downbeat (the kick grid's first beat)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: your life, your choice"), (16, "DROP 1: the torch is lit"), (32, "drop 1: the hook"),
    (40, "the bridge: the pyre"), (56, "DROP 2: the torch handed on"), (64, "the haze: the night between"),
    (72, "the verse again: growing"), (80, "DROP 3: the heart"), (84, "the build: nothing lost"),
    (88, "DROP 4: the summit"), (96, "the bridge again"), (104, "DROP 5: RAINBOW, the fire passed on"),
    (124, "credits")]
DROPS = (16, 56, 80, 88, 104)                # the hits a drop lands on out of the dark
PEAK = 104                                   # the rainbow waits for this bar
END = 128                                    # the song has stopped here
HAZE_BARS = (64, 72)                         # the near silence, given over to beams in the haze
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 1.00                              # enough for three Program steps after the mode switch
TITLE_LINES = ("IT WAS", "NEVER A WASTE")    # the title, our own words, in two lines
OWN_WORDS = TITLE_LINES                      # plus CREDITS
FONT = "Roman Duplex"                        # every word of the page: a bold double-stroke roman, one colour
PLAIN = "Futural"                            # for a word too dear for the roman, two-letter words and the credits
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((16, 40), (56, 64), (80, 84), (88, 124))   # bars where every still picture turns like a coin
COIN = 165                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops (at the least)
WORD_PULSE = 110                             # a line's frame breathes in size while it lives a bar and a half or more
WORD_FANS = 230                              # how hard a line's frame sways: its word and the fans of beams round it
SPIN = 190                                   # how fast a line's picture spins in its ring of rays
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.4           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 120                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here):
# a drug, a swear, a coarse word. The song has none; the guard is here so a different page cannot either.
BLOCKED: set[str] = {"e5d14b9f", "e42b93cc", "091e87c7"}

# Where the voice is, measured on the song: (bar, beat, beats sung, the page's line). The page has no headers: lines
# 0-6 the first verse, 7-13 the second, 14-21 the bridge, then the same again (22-43) with asides the parser drops.
PHRASES = {
    "a": [(0, 2.0, 5, 0), (2, 0.0, 5, 1), (3, 2.25, 5, 2), (5, 2.75, 3, 3), (6, 2.25, 6, 4), (8, 0.25, 6, 5), (9, 3.0, 8, 6)],
    "b": [(16, 2.0, 5, 7), (18, 0.0, 5, 8), (19, 2.25, 5, 9), (21, 2.75, 3, 10), (22, 2.25, 6, 11), (24, 0.25, 6, 12),
          (25, 3.0, 8, 13)],
    "c": [(40, 2.0, 7, 14), (42, 2.25, 6, 15), (44, 1.5, 3, 16), (45, 2.25, 5, 17), (48, 1.0, 6, 18), (50, 0.25, 5, 19),
          (51, 2.25, 6, 20), (53, 2.25, 6, 21)],
    "x": [(72, 2.0, 5, 22), (74, 0.0, 5, 23), (75, 2.25, 5, 24), (77, 2.75, 3, 25), (78, 2.25, 5, 26), (80, 0.0, 6, 27),
          (81, 3.0, 3, 28)],
    "y": [(82, 1.75, 5, 29), (84, 0.0, 5, 30), (85, 2.25, 5, 31), (88, 0.0, 5, 32), (89, 2.0, 5, 33), (91, 2.25, 6, 34),
          (93, 2.25, 8, 35)],
    "z": [(96, 2.0, 7, 36), (98, 2.25, 6, 37), (100, 1.5, 3, 38), (101, 2.25, 5, 39), (104, 1.0, 6, 40), (106, 0.25, 5, 41),
          (107, 2.25, 6, 42), (109, 2.25, 6, 43)],
}
# Lines that get no frame of their own, and what scores them instead (a test holds this list to these reasons).
COVERED = {
    "y5": "the projector's own lotus opening (a purpose)",
    "z4": "the peak's hit: the torch blazing in thirty rainbow beams (warmth)",
    "z6": "the projector's own dancer (dancing)",
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  the bridge: the pyre' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def lyrics_source() -> str:
    """The bar-pinned caption file at music/it-was-never-a-waste-captions.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room. Roles: a0-a6 the first verse,
    b0-b6 the second, c0-c7 the bridge, x0-x6, y0-y6 and z0-z7 the same the second time. The page's lines are taken
    by their place on the page (it has no headers). lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    indexed = [(Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{letter}{k}"), index)
               for letter, phrases in PHRASES.items()
               for k, (n, beat, beats, index) in enumerate(phrases)]
    out = [slot for slot, _ in indexed]
    sections, pinned = parse_lyrics(lyrics or "", tags={})
    if lyrics is None or pinned:
        return out, pin_captions(out, lyrics_source() if lyrics is None else lyrics)
    if matches_page(lyrics, WRONG_PAGE):
        return out, ["Ignored lyrics from a different recording"]
    page = [line.text for _, lines in sections for line in lines if line.text]
    notes = []
    for slot, index in indexed:
        if index < len(page):
            slot.text, slot.yours = page[index], True
        elif page:
            notes.append(f"{slot.role}: the page has no line {index + 1} (pictures only)")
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


def _flame(h: float, lean: float = 0.0, base: float = 32) -> list:
    """A two-tongued flame from y=base up to y=h, its tip `lean` to the side: the outer tongue and an inner one."""
    d = h - base
    outer = [[-22, base], [-30, base + .35 * d], [-16 + .4 * lean, base + .7 * d], [lean, h], [8 + .6 * lean, base + .62 * d],
             [18 + .5 * lean, base + .82 * d], [28 + .2 * lean, base + .4 * d], [22, base], [-22, base]]
    inner = [[-8, base + 2], [-12, base + .3 * d], [.5 * lean, base + .62 * d], [11, base + .3 * d], [8, base + 2]]
    return [(1, outer), (0, inner)]


def torch(k: int = 0) -> list:
    """A torch held up: the handle, its grip band, the cup and the flame. 0 a small flame, 1 tall, 2 tipped over as
    it is handed on (the flame still rising), 3 blazing, sparks flying off it."""
    body = [(0, [[-6, -100], [-14, 6], [14, 6], [6, -100], [-6, -100]]), (1, [[-11, -40], [11, -40]]),
            (0, [[-26, 32], [-16, 6], [16, 6], [26, 32], [-26, 32]])]
    h = (64, 98, 92, 100)[k % 4]
    if k % 4 == 2:
        tipped = _all(body, turn=-24)
        return tipped + _all(_flame(h - 10, 22), dx=14, dy=-6)
    out = body + _flame(h)
    if k % 4 == 3:
        out += [(1, [[x0, y0], [x1, y1]]) for x0, y0, x1, y1 in ((-44, 70, -62, 86), (44, 66, 64, 80), (-50, 40, -72, 40), (50, 36, 72, 34))]
    return out


def storm_cloud(k: int = 0) -> list:
    """A storm cloud: 0 rain slanting out of it, 1 a bolt of lightning through the rain, 2 the sun breaking out
    behind it as the storm passes."""
    cloud = ([[-70, 10], [70, 10]] + _arc(52, 30, 24, 22, -70, 110, 5)[1:] + _arc(4, 44, 40, 36, 15, 165, 6)[1:] +
             _arc(-50, 28, 26, 20, 60, 250, 5)[1:] + [[-70, 10]])
    if k % 3 == 2:
        sun = [(1, _arc(36, 50, 28, 28, -20, 150, 6))]
        sun += [(1, [[36 + 36 * math.cos(math.radians(a)), 50 + 36 * math.sin(math.radians(a))],
                     [36 + 50 * math.cos(math.radians(a)), 50 + 50 * math.sin(math.radians(a))]]) for a in (0, 45, 90, 135)]
        return sun + [(0, cloud)]
    rain = [(1, [[x, -4], [x - 16, -56]]) for x in (-48, -16, 16, 48)]
    if k % 3 == 1:
        return [(0, cloud), (0, [[14, 6], [-12, -34], [8, -34], [-14, -96]])] + rain[::2]
    return [(0, cloud)] + rain


def skeleton(k: int = 0) -> list:
    """A skeleton, every bone of it: the skull, the spine, three pairs of ribs, the hips, arms and legs; 0 standing,
    1 dancing, an arm up and a knee lifted."""
    out = [(0, _arc(0, 80, 15, 17, 0, 360, 8)), (0, [[0, 62], [0, -14]])]
    out += [(1, [[-24, y - 10], [-20, y], [0, y + 3], [20, y], [24, y - 10]]) for y in (46, 32, 18)]
    out.append((1, [[-20, -8], [0, -20], [20, -8]]))
    if k % 2:
        out += [(0, [[0, 54], [-32, 66], [-46, 96]]), (0, [[0, 54], [34, 42], [44, 12]]),
                (0, [[-10, -18], [-18, -58], [-20, -100]]), (0, [[10, -18], [34, -44], [16, -70]])]
    else:
        out += [(0, [[0, 54], [-36, 50], [-48, 10], [-46, -26]]), (0, [[0, 54], [36, 50], [48, 10], [46, -26]]),
                (0, [[-10, -18], [-16, -60], [-18, -100]]), (0, [[10, -18], [16, -60], [18, -100]])]
    return out


def mountain_climber(k: int = 0) -> list:
    """A mountain with snow on its peak and a climber: 0 half way up the slope, reaching for the next hold; 1 on the
    summit, a flag planted and both arms up."""
    out = [(0, [[-100, -96], [-36, 0], [-18, -14], [20, 48], [100, -96]]), (1, [[4, 22], [12, 30], [20, 22], [28, 32], [34, 24]])]
    if k % 2:
        fx, fy = 20, 48
        out += [(1, _arc(fx, fy + 30, 7, 7, 0, 360, 6)), (1, [[fx, fy + 23], [fx, fy + 6], [fx - 8, fy]]), (1, [[fx, fy + 6], [fx + 8, fy]]),
                (1, [[fx - 18, fy + 38], [fx, fy + 18], [fx + 18, fy + 38]]), (0, [[fx + 18, fy + 38], [fx + 18, 100], [fx + 46, 90], [fx + 18, 80]])]
    else:
        fx, fy = -62, -40          # on the left slope, leaning in, reaching up it
        out += [(1, _arc(fx + 14, fy + 50, 10, 10, 0, 360, 6)), (1, [[fx + 9, fy + 40], [fx - 4, fy + 6], [fx - 22, fy - 12]]),
                (1, [[fx - 4, fy + 6], [fx + 12, fy - 4]]), (1, [[fx + 6, fy + 32], [fx + 34, fy + 58]])]
    return out


def _figure(x: float, size: float, arms: str = "down", y0: float = -100) -> list:
    """A stick figure standing on y0, `size` tall at x: arms 'down', 'out' (to the right), 'wave' (left up) or 'up'
    (the right arm raised high)."""
    s = size / 200
    head, neck, hip = y0 + 182 * s, y0 + 164 * s, y0 + 80 * s
    out = [(0, _arc(x, head, 18 * s, 18 * s, 0, 360, 7)), (0, [[x, neck], [x, hip]]),
           (0, [[x - 26 * s, y0], [x, hip], [x + 26 * s, y0]])]
    sh = neck - 14 * s
    left = {"wave": [[x, sh], [x - 34 * s, sh + 30 * s], [x - 40 * s, sh + 64 * s]]}.get(arms, [[x, sh], [x - 30 * s, sh - 60 * s]])
    right = {"out": [[x, sh], [x + 50 * s, sh - 40 * s]], "up": [[x, sh], [x + 24 * s, sh + 44 * s], [x + 30 * s, sh + 84 * s]]
             }.get(arms, [[x, sh], [x + 30 * s, sh - 60 * s]])
    return out + [(0, left), (0, right)]


def parent_and_child(k: int = 0) -> list:
    """A parent and a child: 0 hand in hand; 1 the child walking on alone, the parent waving; 2 the child grown to
    the parent's height, holding a torch up high."""
    if k % 3 == 0:
        return _figure(-34, 190, "out") + [(1, part) for _, part in _figure(36, 110, "wave")]
    if k % 3 == 1:
        return _figure(-52, 190, "wave") + [(1, part) for _, part in _figure(52, 120)]
    out = _figure(-42, 180, "down") + [(1, part) for _, part in _figure(40, 180, "up")]
    return out + [(1, [[64, 52], [64, 72]]), (0, [[58, 72], [54, 84], [64, 100], [74, 84], [70, 72], [58, 72]])]


PICTURES = {
    "torch": icons.Icon(torch, 4, {8: 150}, "a torch held up: a small flame, tall, tipped as it is handed on, blazing with sparks; turn it like a coin"),
    "storm_cloud": icons.Icon(storm_cloud, 3, {11: 150}, "a storm cloud: rain, a bolt of lightning, then the sun breaking out behind it; a warp"),
    "skeleton": icons.Icon(skeleton, 2, {8: 160}, "a skeleton standing, then dancing (an arm up, a knee lifted); turn it like a coin"),
    "mountain_climber": icons.Icon(mountain_climber, 2, {11: 140}, "a climber half way up a mountain, then on the summit with a flag; a warp"),
    "parent_and_child": icons.Icon(parent_and_child, 3, {8: 150}, "a parent and child hand in hand, the child walking on alone, then grown and holding a torch up high; turn it like a coin"),
}
icons.add(PICTURES, {"torch": (3, {"fire", "story", "party"}), "storm_cloud": (3, {"weather", "story"}),
                     "skeleton": (3, {"story", "dance", "halloween"}), "mountain_climber": (3, {"story", "journey"}),
                     "parent_and_child": (2, {"story", "family", "calm"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"crossroads": "arrow", "road": "arrow", "scales": "question", "sprout": "sparkle", "hourglass": "stopwatch",
            "praying": "hands", "candle": "sparkle", "envelope": "heart", "lightbulb": "sparkles", "coin": "question",
            "footsteps": "runner", "bonfire": "sparkle"}


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        _kit()
    if name not in icons.ICONS:
        name = BORROWED.get(name, "sparkle")
        k = k % icons.ICONS[name].steps
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def haze_drops(slug: str = "it-was-never-a-waste") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
# Where each drop's sweep goes if it rolls one: (bar, beat, look, its colours).
SWEEPS = {16: (28, 0.0, "haze:beam_sweep", ("yellow", "white")),
          56: (60, 0.0, "haze:harp_sweep", ("red", "white")),
          80: (83, 0.0, "haze:scanning_wall", ("cyan", "green")),
          88: (95, 0.0, "haze:fan_swing", ("yellow", "red")),
          104: (111, 0.0, "haze:fan_swing", SIX[:3])}

# The near silence through the haze, bars 64-71: (bar, beat, look, what it does, its colours, beats). No picture.
HAZE_SECTION = (
    (64, 0, "haze:ladder_climb", "a ladder of light climbing the room", ("blue", "white"), 4),
    (65, 0, "reel:corner_beams", "beams rising from both bottom corners", ("blue", "white"), 4),
    (66, 0, "haze:portal", "a portal of light breathing", ("blue", "cyan"), 4),
    (67, 0, "seq:liquid_sky", "a sheet overhead swelling like water", None, 4),
    (68, 0, "reel:cross_curtain", "an X from the corners behind two curtains", ("white", "blue"), 4),
    (69, 0, "haze:harp_sweep", "a harp of beams sweeping", ("blue", "white"), 4),
    (70, 0, "seq:metronome", "a sheet rocking left and right", None, 4),
    (71, 0, "haze:sunburst_breathe", "a sunburst breathing, the light coming back", ("white", "blue"), 4),
)


def tint(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """A library look in this song's colours: its colours, in the order they first appear, become `colors`."""
    seen: list[int] = []
    for p in points:
        if p[2] and p[2] not in seen:
            seen.append(p[2])
    swap = {c: art.COLORS[colors[i % len(colors)]] for i, c in enumerate(seen)}
    return [[p[0], p[1], swap.get(p[2], 0), *p[3:]] for p in points]


def word(text: str, color: str, budget: int, height: float = 150, width: float = 320, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word in one colour, in the roman if it reads in the points there are (else the plain font)."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    if len(text) < 3 or not motion.readable(text, font, budget):
        font = PLAIN
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def fits(text: str, budget: int) -> bool:
    """True if the word can be written readably in `budget` points (in the roman, or else the plain font)."""
    return motion.readable(text, FONT, budget) or motion.readable(text, PLAIN, budget)


def fans(colours: tuple, per: int = 2, reach: float = 0.55, bottom: bool = True) -> list[list[int]]:
    """A few beams from two corners, crossing under a picture and its word (never through the letters)."""
    return motion.corner_fans(per, colours, reach, bottom=bottom)


def low_fans(colours: tuple, per: int = 3, top: float = -215) -> list[list[int]]:
    """Beams from the two bottom corners fanning out across the floor, every one ending below `top`: the beams round
    a line's word stay under its letters, never through them."""
    out = []
    for i in range(per):
        reach = -300 + 600 * (i + 1) / (per + 1)
        for sx in (-1, 1):
            out += motion.segs([((sx * 320, -320), (-sx * reach * 0.9, top - 40 * (i % 2)))], colours[i % len(colours)])
    return out


def face(text: str, budget: int) -> str:
    """The font a word goes up in: the roman when it reads in `budget` points, else the plain one."""
    return FONT if len(text) >= 3 and motion.readable(text, FONT, budget) else PLAIN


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

    def hit(self, n: int, label: str, specs: list[tuple], role: str | None = None) -> None:
        """The beam attack scores the first syllable. The torch or heart follows within the line."""
        self.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
        cue = self.beams(n, label, specs[:3], 1.5)
        cue.role, cue.names, cue.lands, cue.text = role, ("beams",), [], None

    def sung(self, role: str, what: str, index: int | None, pictures, colour: str, motion_: dict, how: str,
             extra=None, spin: bool = False) -> show.Cue | None:
        """A sung line, on its measured onset: its pictures (above) and word `index` of the line (below, one clean
        copy in the show's roman, one colour) over beams fanning across the floor, swaying hard; or, with no lyrics
        page, a word that stays off the wall or no room for a readable word, the pictures alone, bigger, over the
        beams. spin: the pictures alone, big, in a ring of rays, the whole frame spinning (a line that gives its
        moment to motion rather than a word). pictures: [(name, step, colours, size, x, y)]."""
        n, beat = self.onset(role)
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
        beams = low_fans((colour,) if colour != "white" else (hue[0] if hue != SIX else "white",)) + (extra or [])
        sway = {5: WORD_PULSE, **motion_, 11: max(motion_.get(11, 0), WORD_FANS)}     # steady() drops the pulse on a short-lived frame
        said = self.key(role, index) if index is not None else None
        if said:
            pic = drawn(1.6, 0.8)
            budget = min(room - len(pic) - len(beams), 100)
            if fits(said, budget):
                font = face(said, budget)
                letters = word(said, colour, budget, 130, y=-95, font=font)
                return self.pic(n, beat, f"{what}: the line's word ({font}) {how}", pic + letters + beams, sway,
                                role=role, text=said, names=names)
        return self.pic(n, beat, f"{what}: {how}", drawn(1.8, 0.2) + beams, sway, role=role, names=names)


# --- the lines: (role, word index or None, [(picture, step, colours, size, x, y)], word colour, motion, what) -----
# The word index is a place in the line (never its text); None: the line's picture alone (no word worth showing).

def _p(name, k, cols, size=80, x=0, y=165):
    return (name, k, cols, size, x, y)


VERSE = (        # bars 0-9: the first verse, blue and white, a gold flame
    ("a0", -1, [_p("eye", 0, ("white", "blue"), 75)], "white", {11: 150}, "an eye, looking (face to face)"),
    ("a1", -1, [_p("sun", 0, ("yellow", "white"), 70)], "blue", {11: 150}, "the sun coming out (all will be well)"),
    ("a2", None, [_p("crossroads", 0, ("white", "blue"), 80)], "white", {11: 150}, "a fork in the road (the choice is theirs)"),
    ("a3", -1, [_p("road", 1, ("blue", "white"), 80)], "yellow", {11: 160}, "a road to the horizon (a life ahead)"),
    ("a4", None, [_p("scales", 1, ("white", "yellow"), 80)], "white", {11: 160}, "the scales tipped (the weight is theirs)"),
    ("a5", 1, [_p("heart", 0, ("yellow", "white"), 70)], "white", {11: 170}, "a heart beating (a feeling)"),
)
SECOND = (       # bars 16-25: drop 1, the second verse, gold, white and red
    ("b0", None, [_p("scribble", 1, ("white", "red"), 80)], "white", {11: 170}, "a tangle (errors)"),
    ("b1", 3, [_p("hourglass", 3, ("yellow", "white"), 75)], "yellow", {11: 170}, "an hourglass run out (the title line: nothing lost)"),
    ("b2", -1, [_p("parent_and_child", 0, ("white", "yellow"), 85)], "yellow", {11: 170}, "a parent and child hand in hand (close by)"),
    ("b3", None, [_p("mountain_climber", 0, ("white", "red"), 85)], "white", {11: 170}, "a climber on the mountain (keeping on)"),
    ("b4", -1, [_p("storm_cloud", 1, ("white", "red"), 80)], "white", {11: 180}, "a storm cloud, lightning in the rain (bad weather)"),
    ("b5", None, [_p("sprout", 2, ("yellow", "red"), 85)], "white", {11: 180}, "a flower opening (a purpose)"),
)
BRIDGE = (       # bars 40-53: the bridge, violet, cyan and white
    ("c0", 3, [_p("praying", 1, ("white", "cyan"), 80)], "purple", {11: 160}, "hands in prayer, light rising off them (the effort)"),
    ("c1", 3, [_p("candle", 1, ("white", "purple"), 85)], "cyan", {11: 150}, "a candle burning down (a light going out)"),
    ("c2", -1, [_p("skeleton", 0, ("white", "cyan"), 85)], "purple", {11: 160}, "a skeleton (the parent's body)"),
    ("c3", None, [_p("envelope", 3, ("cyan", "white"), 80)], "white", {11: 160}, "a written letter (a message)"),
    ("c4", -1, [_p("sun", 1, ("white", "purple"), 70)], "cyan", {11: 160}, "the sun, its warmth"),
    ("c5", -1, [_p("torch", 3, ("white", "purple"), 85)], "white", {11: 170}, "THE TORCH blazing (the child's fire)"),
    ("c6", None, [_p("dancer", 2, ("cyan", "purple"), 85)], "white", {11: 170}, "a dancer (dancing)"),
    ("c7", -1, [_p("lightbulb", 1, ("white", "cyan"), 80)], "purple", {11: 170}, "a light bulb switched on (a spark of an idea)"),
)
AGAIN = (        # bars 72-81: the first verse again, green, white and cyan, every picture a new one
    ("x0", None, [_p("eyes", 1, ("white", "green"), 85)], "white", {11: 150}, "two eyes looking (face to face)"),
    ("x1", -1, [_p("person", 2, ("white", "green"), 80)], "green", {11: 160}, "a figure with both arms up (all well)"),
    ("x2", None, [_p("coin", 1, ("green", "white"), 75)], "white", {11: 160}, "a coin spinning (the choice is theirs)"),
    ("x3", -1, [_p("sprout", 1, ("green", "white"), 80)], "white", {11: 160}, "a seedling (a life ahead)"),
    ("x4", None, [_p("hands", 1, ("white", "cyan"), 85)], "white", {11: 170}, "two open hands (the weight is theirs)"),
)
SECOND_AGAIN = (  # bars 82-93: the second verse again, cyan, then gold, red and white
    ("y0", None, [_p("scribble", 2, ("cyan", "white"), 80)], "white", {11: 170}, "the tangle again (errors)"),
    ("y1", 3, [_p("hourglass", 1, ("white", "cyan"), 80)], "cyan", {11: 170}, "the hourglass turning (the title line: nothing lost)"),
    ("y2", -1, [_p("parent_and_child", 1, ("white", "cyan"), 85)], "white", {11: 170}, "the child walking on, the parent waving (close by)"),
    ("y4", -1, [_p("storm_cloud", 2, ("white", "yellow"), 85)], "red", {11: 180}, "the storm passing, the sun breaking out (bad weather)"),
)
BRIDGE_AGAIN = (  # bars 96-109: the bridge again, violet, red and white; then the rainbow
    ("z0", 3, [_p("praying", 0, ("purple", "white"), 80)], "white", {11: 170}, "hands pressed together (the effort)"),
    ("z1", None, [_p("bonfire", 0, ("red", "purple"), 85)], "white", {11: 170}, "a bonfire burning low (a fire dying)"),
    ("z2", None, [_p("skeleton", 1, ("white", "purple"), 90)], "white", {11: 180}, "the skeleton dancing (the body)"),
    ("z3", -1, [_p("envelope", 4, ("red", "white"), 80)], "purple", {11: 180}, "a letter sealed with a heart (a message)"),
    ("z5", 1, [_p("heart", 1, SIX, 85)], "white", {11: 200}, "a heart in every colour (the child's passion)"),
    ("z7", -1, [_p("lightbulb", 1, SIX, 85)], "white", {11: 200}, "the light bulb in every colour (a spark of an idea)"),
)
# The lines that give their moment to a spinning picture in a ring of rays (no word).
SPINS = {"a2", "a4", "b0", "b3", "b5", "c3", "c6", "x0", "x2", "x4", "y0", "y1", "z1", "z2", "z5"}
LINES = {row[0]: row for row in VERSE + SECOND + BRIDGE + AGAIN + SECOND_AGAIN + BRIDGE_AGAIN}

# The line that comes back four times, never the same: (role, picture(s), word colour, motion, how, word index). One
# clean copy in the show's roman, in one colour, under its picture.
WAY_LOOKS = (
    ("a6", [_p("crossroads", 2, ("yellow", "white"), 85)], "white", {11: 170}, "white under the fork, the chosen way lit", 0),
    ("b6", [_p("road", 2, ("yellow", "white"), 85)], "red", {11: 190}, "red under the road with a runner on it, gold", 3),
    ("x6", [_p("footsteps", 3, ("cyan", "white"), 80)], "cyan", {11: 200}, "cyan under footsteps walking on", 1),
    ("y6", [_p("torch", 2, ("yellow", "red"), 85)], "white", {11: 210, 9: 150}, "white under the torch handed on, gold and red", -1),
)
WAY = {row[0]: row for row in WAY_LOOKS}


def sing(s: Score, role: str, section: str, extra=None) -> show.Cue | None:
    """A sung line from LINES (its picture and word), or from WAY_LOOKS (the line that comes back)."""
    if role in WAY:
        _, pics, colour, motion_, how, index = WAY[role]
        return s.sung(role, f"{section}, the line that comes back", index, pics, colour, motion_, how, extra)
    _, index, pics, colour, motion_, how = LINES[role]
    return s.sung(role, section, index, pics, colour, motion_, how, extra, spin=role in SPINS)


# --- the song ---------------------------------------------------------------------------------------------------

def the_torch(k: int, colours: tuple, beams: int, rays: tuple, size: float = 150, knot: bool = False) -> list[list[int]]:
    """THE MOTIF: the torch (step k) in a ring of beams; beside the A-Knot on drop 2."""
    if knot:
        return (P("torch", k, colours, 125, x=-130) + art.shift(brand.knot(colours[1], size=200, budget=44), dx=150) +
                motion.rays_round(beams, rays[0], 260, 335))
    pic = P("torch", k, colours, size) if colours != SIX else R("torch", k, size)
    return pic + motion.radial(beams, rays, 335, size + 70)


def _intro(s: Score) -> None:
    """Bars 0-15: the first verse, blue and white with a gold flame: THE MOTIF far off; a picture on every line; the
    A-Knot in a viewfinder (looking); a lissajous figure; shapes growing sides; a riser into the dark."""
    s.pic(0, 0, "Intro: THE MOTIF far off: a small flame on a torch, in a ring of blue rays",
          P("torch", 0, ("white", "yellow"), 95) + motion.rays_round(10, "blue", 200, 300), {6: 150, 11: 60}, names=("torch",))
    for role, *_ in VERSE:
        sing(s, role, "The first verse")
    sing(s, "a6", "The first verse", motion.sheets((-300,), "blue"))
    s.lit(4, "Intro: a cone of light breathing", "seq:cone_breath", 4, beat=3)
    s.look(11, 0, "logo:knot_viewfinder", "Intro: the A-Knot in a viewfinder (looking)", colors=("white", "blue"))
    s.look(12, 0, "geo:lissajous_5_4", "Intro: a lissajous figure turning, blue and gold", colors=("blue", "yellow"))
    s.lit(13, "Intro: a bloom opening, blue and gold", busy(motion.bloom(BLUE, GOLD, 1), "twist")[:12], 4)
    s.rise(14, "Riser: four beams strobing faster and faster, blue and gold",
           lambda i: spec(motion.STAR4, color=(BLUE, GOLD)[i % 2], rotate=200, zoom=200), 6, 0.25, 0.1)


def _drop1(s: Score) -> None:
    """Bars 16-31: drop 1, the second verse, gold, white and red: the torch lit in sixteen beams; a picture on every
    line; then the haze sweep (if this drop rolled one), fans, nested triangles like flames, the A-Knot in a hexagon,
    stars chasing."""
    m = motion
    s.hit(16, "Drop 1: torchlight opens, gold and white", m.burst((GOLD, WHITE)))
    for role, *_ in SECOND:
        sing(s, role, "Drop 1")
    s.pic(16, 4.5, "DROP 1: THE MOTIF lit, a tall flame, gold and white, in sixteen beams",
          the_torch(1, ("white", "yellow"), 16, ("yellow", "white")), {6: 200}, names=("torch",))
    sing(s, "b6", "Drop 1")
    s.lit(24, "Drop 1: a lattice of beams flipping, gold and red", busy(m.lattice(GOLD, RED, 1), "flip")[:8], 3, beat=3)
    s.lit(20, "Drop 1: crosses clicking round, gold and white", busy(m.cross_click(GOLD, WHITE, 1), "twist")[:12], 4, beat=2)
    s.lit(26, "Drop 1: fans scanning, gold and red", busy(m.fan_scan(GOLD, RED, 1))[:12], 4, beat=3)
    s.look(27, 3, "geo:nested_triangles", "Drop 1: nested triangles turning, like flames", colors=("yellow", "red"))
    if 16 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[16]
        s.look(n, beat + 3, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(28, "Drop 1: two shells bursting, gold then red", "seq:volley_gold", 4, beat=3)
    s.look(29, 3, "logo:knot_hexagon", "Drop 1: the A-Knot in a hexagon, turning", colors=("yellow", "white"))
    s.lit(30, "Drop 1: four stars chasing, gold and white", busy(m.star_chase(GOLD, WHITE, 1), "twist")[:12], 4, beat=3)
    s.look(31, 1, "geo:star_9_4", "Drop 1: a nine-point star tumbling", colors=("red", "yellow"))


def _hook(s: Score) -> None:
    """Bars 32-39: the hook, gold and red: a beam look a bar, never the same twice."""
    m = motion
    s.lit(32, "The hook: pinwheels, gold and red", busy(m.pinwheel(GOLD, RED, 1))[:12], 4)
    s.look(33, 0, "geo:gem", "The hook: a cut gem turning", colors=("yellow", "red"))
    s.lit(34, "The hook: beams multiplying into a spinning star", "seq:fan_build", 4)
    s.look(35, 0, "geo:pentagram", "The hook: a pentagram flipping", colors=("red", "yellow"))
    s.lit(36, "The hook: a curtain woven into a lattice, red and gold", busy(m.weave(RED, GOLD, 1), "twist")[:12], 4)
    s.look(37, 0, "logo:knot_diamond", "The hook: the A-Knot in a diamond, tumbling", colors=("yellow", "red"))
    s.lit(38, "The hook: a bloom opening, gold and white", busy(m.bloom(GOLD, WHITE, 1), "twist")[:12], 4)
    s.look(39, 0, "reel:curtain", "The break: a curtain of beams swaying, violet and cyan", colors=("purple", "cyan"))


def _bridge(s: Score) -> None:
    """Bars 40-55: the bridge, violet, cyan and white: a picture on every line, beams between (scissors, arcs, a
    ring between posts, a flower clock, orbits, a wavy ring), a riser into the dark."""
    m = motion
    for role in ("c0", "c1", "c2", "c3", "c4", "c5", "c6", "c7"):
        sing(s, role, "The bridge")
    s.lit(41, "The bridge: scissors of light, violet and cyan", busy(m.scissor(VIOLET, CYAN, 1), "twist")[:12], 4, beat=1)
    s.look(43, 2, "reel:arcs", "The bridge: arcs of beams flipping", colors=("purple", "cyan"))
    s.look(46, 2, "reel:ring_and_posts", "The bridge: a ring between posts", colors=("cyan", "purple"))
    s.lit(47, "The bridge: petals opening and closing", "seq:flower_clock", 4, beat=1)
    s.lit(49, "The bridge: orbits, violet and white", busy(m.orbit(VIOLET, WHITE, 1), "twist")[:12], 4)
    s.look(52, 2, "reel:wavy_ring", "The bridge: a wavy ring", colors=("purple", "cyan"))
    s.rise(54, "Riser: the star strobing faster and faster, violet and white",
           lambda i: spec(motion.STAR8, color=(VIOLET, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 6, 0.25, 0.1, beat=2)


def _drop2(s: Score) -> None:
    """Bars 56-63: drop 2, red and white: the torch tipped as it is handed on, beside the A-Knot; a wheel shatters
    into white; a lissajous knot; the projector's own eagle soaring; clicking crosses; a star strobing; rails racing."""
    m = motion
    s.hit(56, "Drop 2: a red wheel shatters into white", m.pinwheel(RED, WHITE, 0))
    s.pic(56, 3.5, "DROP 2: THE MOTIF handed on, the torch tipped, beside the A-Knot, in twenty red rays",
          the_torch(2, ("white", "red"), 20, ("red",), knot=True), {6: 170}, names=("torch", "knot"))
    s.look(57, 3, "geo:lissajous_knot", "Drop 2: a lissajous knot swirling", colors=("red", "white"))
    s.look(58, 3, "prog:animation_a:6", "Drop 2: AN EAGLE SOARING, free to fly its own way (the projector's own)", 8.2)
    if 56 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[56]
        s.look(n + 1, beat + 3, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(61, "Drop 2: crosses clicking round, red and white", busy(m.cross_click(RED, WHITE, 1), "twist")[:12], 4, beat=1)
    s.lit(62, "Drop 2: a star strobing, red and white", busy(m.star_strobe(RED, WHITE, 1), "twist")[:12], 4)
    s.lit(63, "Drop 2: rails of beams racing, red and white", busy(m.rails(RED, WHITE, 1), "twist")[:12], 4)


def _haze(s: Score) -> None:
    """Bars 64-71: the near silence, blue and white: no picture for eight bars, only beams in the air."""
    for n, beat, look_id, what, hue, beats in HAZE_SECTION:
        if look_id.startswith(("seq:", "reel:")) and not look_id.startswith("reel:c"):
            s.lit(n, f"The haze: {what}", look_id, beats, beat=beat, colors=hue)
        else:
            s.look(n, beat, look_id, f"The haze: {what}", beats, colors=hue)


def _again(s: Score) -> None:
    """Bars 72-87: the first verse again (green, white, cyan), every line a new picture; drop 3: a heart beating
    in a ring of green rays; footsteps walking on; the second verse begins (the tangle, the hourglass turning, the
    child walking on); a horizon running; the haze sweep (this drop's roll); a riser into the dark."""
    m = motion
    for role, *_ in AGAIN:
        sing(s, role, "The verse again")
    s.look(76, 2, "geo:horizon_grid_run", "The verse again: a grid running to the horizon", colors=("green", "white"))
    s.rise(79, "Riser: four beams strobing faster and faster, green and white",
           lambda i: spec(motion.STAR4, color=(GREEN, WHITE)[i % 2], rotate=200, zoom=200), 1.0, 0.2, 0.1, beat=0.6)
    s.hit(80, "Drop 3: a pulse in green and white", motion.burst((GREEN, WHITE))[2:], "x5")
    s.pic(80, 3, "DROP 3: a heart beating, white and green, in a ring of green rays (a feeling)",
          P("heart", 1, ("white", "green"), 150) + motion.radial(18, ("green", "white"), 335, 200), {6: 160},
          names=("heart",), role="x5")
    sing(s, "x6", "Drop 3")
    sing(s, "y0", "Drop 3")
    if 80 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[80]
        s.look(n, beat + 1, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(83, "Drop 3: a ladder of beams, green and cyan", busy(m.ladder(GREEN, CYAN, 1))[:12], 3, beat=1)
    sing(s, "y1", "The build")
    s.lit(84, "The build: gates rushing in, cyan and white", busy(m.gate_rush(CYAN, WHITE, 1), "twist")[:12], 4, beat=3)
    sing(s, "y2", "The build")
    s.rise(86, "Riser: the star strobing faster and faster, cyan and gold",
           lambda i: spec(motion.STAR8, color=(CYAN, GOLD)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 6, 0.25, 0.1, beat=2)


def _drop4(s: Score) -> None:
    """Bars 88-103: drop 4, gold, red and white: THE MOTIF on the summit; the storm passing; the projector's own
    lotus opening; the torch tipped under the line that comes back; the A-Knot drawing itself in; then the bridge
    again in violet, red and white, beams between; a riser into the dark before the peak."""
    m = motion
    s.hit(88, "Drop 4: summit flares, gold and red", m.star_chase(GOLD, RED, 1), "y3")
    s.pic(88, 3.25, "DROP 4: THE MOTIF on the summit, the climber with the flag, the torch held up, in twenty-four beams",
          P("mountain_climber", 1, ("white", "red"), 130, x=-60) + P("torch", 1, ("white", "yellow"), 95, x=150, y=40) +
          motion.radial(24, ("yellow", "red", "white"), 335, 230), {6: 190},
          names=("mountain_climber", "torch"), role="y3")
    sing(s, "y4", "Drop 4")
    s.lit(90, "Drop 4: four stars chasing, gold and red", busy(m.star_chase(GOLD, RED, 1), "twist")[:12], 4, beat=1)
    s.look(91, 2.2, "prog:animation_a:26", "Drop 4: A LOTUS OPENING (the projector's own: a purpose)", 7.4)
    sing(s, "y6", "Drop 4")
    s.pic(94, 2, "Drop 4: the A-Knot drawing itself in, gold, over beams across the floor",
          brand.knot_partial(0.7, "yellow") + low_fans(("red",), 3, -260), {11: 200}, names=("knot",))
    if 88 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[88]
        s.look(n, beat + 1, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(95, "Drop 4: a ring closing, red and white", busy(m.iris(RED, WHITE, 1))[:8], 2.5, beat=1)
    for role in ("z0", "z1", "z2", "z3"):
        sing(s, role, "The bridge again")
    s.lit(97, "The bridge again: a spiral turning, violet", busy(m.spiral(VIOLET, 1), "twist")[:12], 4, beat=1)
    s.look(99, 2, "geo:nested_hexagons", "The bridge again: nested hexagons", colors=("purple", "red"))
    s.rise(102, "Riser: four beams strobing faster and faster, red and violet",
           lambda i: spec(motion.STAR4, color=(RED, VIOLET)[i % 2], rotate=200, zoom=200), 6, 0.25, 0.1, beat=2)


def _peak(s: Score) -> None:
    """Bars 104-123: THE RAINBOW: the torch blazing in thirty beams; a heart in every colour; the projector's own
    dancer; the light bulb; stars, gates, scissors, fireworks, orbits and a cube; THE END OF THE STORY: the child,
    grown, holding the torch up high; the A-Knot in every colour."""
    m, r = motion, motion.rainbow
    s.hit(104, "Peak: stars chasing in every colour", r(m.pinwheel, 1))
    s.pic(104, 3.5, "THE PEAK: THE MOTIF blazing in every colour, in thirty beams", the_torch(3, SIX, 30, SIX, 150), {6: 180},
          names=("torch",))
    sing(s, "z5", "The peak")
    s.lit(106, "Rainbow: gates rushing in every colour", busy(r(m.gate_rush, 1), "twist")[:8], 2.2, beat=3)
    s.look(107, 2.2, "prog:animation_b:2", "The peak: A DANCER (the projector's own: dancing)", 7.4)
    sing(s, "z7", "The peak")
    s.lit(110, "Rainbow: crosses clicking round in every colour", busy(r(m.cross_click, 1), "twist")[:12], 4, beat=2)
    if 104 in HAZE_DROPS:
        n, beat, look_id, colours = SWEEPS[104]
        s.look(n, beat + 2, look_id, "A haze sweep between the pictures", 4, colors=colours)
    else:
        s.lit(111, "Rainbow: scissors of light in every colour", busy(r(m.scissor, 1), "twist")[:12], 4, beat=2)
    s.lit(112, "Rainbow: fireworks, launch, burst and sparkle", "seq:firework", 4, beat=2)
    s.lit(113, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12], 4, beat=2)
    s.lit(114, "Rainbow: orbits in every colour", busy(r(m.orbit, 1), "twist")[:12], 4, beat=2)
    s.look(115, 2, "geo:cube", "Rainbow: a cube tumbling", colors=SIX[3:])
    s.pic(116, 2, "THE END OF THE STORY: the child, grown, holding the torch up high beside the parent, in every colour",
          R("parent_and_child", 2, 210) + motion.radial(12, SIX, 335, 260), {8: 150, 11: 120}, names=("parent_and_child",))
    s.lit(117, "Rainbow: a lattice flipping in every colour", busy(r(m.lattice, 1), "flip")[:8], 2, beat=2)
    s.lit(118, "Rainbow: a ring closing in every colour", busy(r(m.iris, 1), "twist")[:12], 4)
    s.look(119, 0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.lit(120, "Rainbow: fans scanning in every colour", busy(r(m.fan_scan, 1))[:12], 4)
    s.look(121, 0, "geo:star_8_3", "Rainbow: an eight-point star zooming", colors=SIX[:3])
    s.lit(122, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1), "twist")[:12], 4)
    s.look(123, 0, "geo:spirograph_8_3", "Rainbow: a spirograph turning", colors=SIX[2:5])


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _credits(s: Score) -> None:
    """Bars 124-127: the credits over the hook's last bars, each two bars over beams; dark as the song stops."""
    s.pic(124, 0, f"Credit: '{CREDITS[0]}', gold, over fans of beams ({PLAIN})",
          word(CREDITS[0], "yellow", CREDIT_BUDGET, 160, 330, y=110, font=PLAIN) + credit_fans(("white", "yellow")),
          CREDIT_MOTION, text=CREDITS[0], least=0.5)
    title = art.shift(motion.stacked(list(TITLE_LINES), PLAIN, "white", budget=CREDIT_BUDGET + 10, scale=0.9), dy=110)
    s.pic(126, 0, f"The title: '{' '.join(TITLE_LINES)}', white over a rainbow, in fans of beams ({PLAIN})",
          title + credit_fans(SIX), CREDIT_MOTION, text=" ".join(TITLE_LINES), least=0.5)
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


SCORE = (_intro, _drop1, _hook, _bridge, _drop2, _haze, _again, _drop4, _peak, _credits)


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
        print(sheet(arg or "previews/it-was-never-a-waste-icons.png"))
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
