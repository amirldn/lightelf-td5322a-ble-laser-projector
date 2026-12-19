"""Broken Hearts by Skepta, featuring Central Cee and Jorja Smith: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/broken-hearts.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/broken-hearts-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 135.000 BPM, the first downbeat at 0.080 s, so bar n starts at 0.080 + 1.7778 n seconds. Measured on the
track, not taken from the playlist analysis (which had the tempo right but bar one a beat early, at 1.421 s): a kick
grid fitted on 135 BPM scores higher than the 90 BPM a plain tracker reads (the beat is a 3-3-2 bounce, kicks on
the 1, the and-of-2, the and-of-3 and the 4); the sub bass comes in from nothing exactly on bar 18 (32.08 s) and its
loop repeats every 8 bars from there; the bass cuts out for two beats at the top of bar 97 and comes back on bar
98. The vocal was found by subtracting the repeating 8-bar loop from the track (a REPET filter) and reading what
is left in the voice band, a sixteenth at a time: the three hooks are the same take, sixteenth for sixteenth,
so their line onsets are good to about a sixteenth; Jorja Smith's lines are also found by their pitch (a woman's
voice, 280-500 Hz); the two rap verses are spread by syllables over the vocal activity and snapped to the nearest
onset, good to about half a beat.

THE SONG, in its own terms, as whole bars:

    bars   0-1    nothing: the track opens on three and a half seconds of silence
    bars   2-17   THE HOOK, Skepta, nine lines over the bare loop (no drums, no bass): three short, six of two bars
    bars  18-41   VERSE 1, Central Cee: the drums and the bass come in on bar 18; 22 lines, a line a bar or so;
                  a breath at bar 40 and his tag at 41
    bars  42-57   THE HOOK again, over the beat
    bars  58-73   JORJA SMITH: eight sung lines in pairs (a short line, then a long one)
    bars  74-96   VERSE 2, Skepta: sixteen lines
    bar   97      the beat cuts out for two beats
    bars  98-113  THE HOOK the last time: the peak
    bars 114-129  JORJA SMITH again
    bars 130-145  the loop alone, the drums gone: the fade

WHAT THE SHOW SCORES, and why. Hip-hop, so no risers into drops except the one the song makes itself (bar 97).

  * THE MOTIF: the heart of the title. It is drawn alone in the silence before a word is sung; it cracks in a ring
    of icy rays when the beat comes in (bar 18); on every pass of the hook its title line breaks it, a new way each
    time (cracked under the first word of the title and fallen in two under the second, in white and red; in gold
    and red, seen double, in a burst of rays; in every colour, inside a ring of rays); it is whole again in
    every colour when the beat comes back for the last hook (bar 98, the peak); on Jorja's last goodbye its halves
    drift apart; and at the very end it mends, gold, under the title: the end answers the start.
  * THE HOOK is a small story of making it, told in pictures, and every pass dresses it differently (white and red
    in the dark; gold and red over the beat; every colour at the peak): the party jumping (a dancer, then a whole
    dance floor), together (a couple), gossip (speech bubbles, then a heart), champagne with the old crew (the
    bottle; the cork pops beside the line's word), a friend's family (three friends), a dream come true in sold-out shows
    everywhere (sparkles; map pins beside the word), a refusal (a hand that says no), the title line
    (the motif), and a game played badly (a gamepad).
  * VERSE 1 (Central Cee) is the hustle and a girl on a screen, in ice: praying hands, an eye for the witness, a rocket
    for the rise, a phone for a life on screen, a watch for time bought, a diamond for the ice, a sun for a new day,
    a heart and a question mark, scales with no trial, an arrow pulled down, a runner, cash, a crowd, a burst, the
    diamond glinting.
  * JORJA SMITH answers from the other side, in violet and pink: a heart with a question for a lying face, a
    handsome man, a phone ringing and then struck through (a call promised, then nothing), a watch and a stopwatch
    (taking his time), two hands reaching, and a hand waving goodbye. The second time (bars 114-129, sunset
    colours) the same story ends: the hands don't meet, and the heart's halves drift apart.
  * VERSE 2 (Skepta) is the come-up, in green and gold, then red and white for the race: cash dropped, a laugh, a
    four-leaf clover for the lucky one, a figure slumped for the ex, a jet climbing away from London, a heart for his
    mother, a race car under a chequered flag at Monaco, a door to a hotel room, a map pin for the corner shop, the
    bill in fanned cash, then the riser.
  * Words: one word of a line goes up, beside its picture, where there is time: the hook's rhymes, the verse's
    punchlines, Jorja's last words (from the page at run time, never from this file). Lines that swear or name a
    person get pictures only (a hashed blocklist guards the words).

COLOUR, a plan per section: white, red and violet for the first hook in the dark; cyan, blue and white (ice) for
verse 1; gold, red and white for the second hook; violet, red and white for Jorja; green, gold and white for verse
2, turning red and white for the race; THE WHOLE RAINBOW only from bar 98 (PEAK); sunset (red, gold, violet) for
Jorja's goodbye and the fade.

MOTION, all the way through: every line's picture lands on its words, and every beat between pictures is beams.
A line's picture and its word stand for as long as the line needs; what the line leaves after that goes to a beam
list, its steps on the eighths, on the sixteenths in verse 1 (the drop), verse 2 (the build) and the last hook
(the peak), and a long gap changes pattern half way. No frame only wobbles: pictures turn (figures turn like a
coin), and a word warps but stays level so it reads (see steady); the peak turns faster. Jorja's quieter pictures
stand in rays or seen double, so a single thin line never has the wall to itself.

CREDITS: SKEPTA, CENTRAL CEE, JORJA SMITH, a bar and a quarter each over the loop alone (bars 132-137), warm beams
turning between them; then the heart mends, and the title in lights, beams between its looks, until the song ends.

`.venv/bin/python -m shows.tracks.broken_hearts --slots --no-words` prints where each line lands without its words.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, MAGENTA, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Broken Hearts (feat. Central Cee & Jorja Smith)"
ARTIST = "Skepta, Central Cee, Jorja Smith"
CREDITS = ("SKEPTA", "CENTRAL CEE", "JORJA SMITH")
AUDIO = "music/broken-hearts.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "broken-hearts-lyrics.txt"
DURATION = 260.135

BPM = 135.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.080                     # the first downbeat (the playlist analysis put it at 1.421 s: a beat early)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "silence"), (2, "the hook"), (18, "verse 1: Central Cee"), (42, "the hook again"), (58, "Jorja Smith"),
    (74, "verse 2: Skepta"), (97, "the beat cuts"), (98, "THE LAST HOOK: RAINBOW"), (114, "Jorja Smith: goodbye"),
    (130, "the loop alone: credits"), (140, "the title")]
HOOKS = (2, 42, 98)                          # the hook's first bar, each time
JORJA = (58, 114)
DROPS = (18, 98)                             # bars whose downbeat lands out of a blackout cue
PEAK = 98                                    # the rainbow waits for this bar
BLACKOUT = 0.72
WORDS = ("BROKEN", "HEARTS")                 # the title, the two words the title line breaks the heart under
OWN_WORDS = WORDS + ("2027",)                # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word, not spelt out here): swearing,
# a weapon, insults, and a person's name.
BLOCKED = {"4229d691", "4f7e934f", "55560ac1", "58f7e542", "5b83a5f9", "8aa667a1", "9e458582", "b59b5d79", "d0967d7d",
           "d2a6e194", "e3558552"}

# Where the voice is, measured on the song: (bar, beat, beats sung).
HOOK = [(0, 0.75, 3.0), (1, 1.0, 3.0), (2, 0.5, 6.0), (4, 0.75, 7.0), (6, 0.5, 7.0), (8, 0.5, 7.0), (10, 0.5, 7.5),
        (12, 1.0, 7.0), (14, 1.0, 6.0)]                                           # bars after the hook's first
ASIDE = (15, 2.0)                                                                 # the hook's tag, passes 2 and 3
VERSE1 = [(18, 0.0, 3.0), (18, 3.0, 4.5), (20, 2.0, 1.5), (20, 3.75, 5.0), (22, 2.0, 3.5), (23, 2.0, 3.5), (24, 2.5, 3.5),
          (25, 0.5, 5.0), (26, 2.0, 4.0), (27, 2.25, 3.0), (28, 3.75, 2.0), (29, 1.75, 2.5), (30, 2.0, 3.5), (31, 1.75, 3.5),
          (32, 1.75, 3.5), (33, 2.0, 3.5), (34, 2.0, 2.5), (35, 1.0, 5.0), (36, 0.5, 3.5), (37, 0.0, 5.0), (39, 0.0, 3.0),
          (41, 1.0, 2.0)]
JORJA_LINES = [[(0, 2.5, 5.0), (3, 0.0, 3.5), (4, 0.25, 6.0), (7, 0.0, 3.5), (8, 0.25, 6.0), (11, 0.0, 3.5), (12, 0.25, 6.0),
                (15, 0.0, 3.5)],                                                  # bars after 58
               [(0, 0.75, 5.0), (3, 0.25, 3.5), (4, 1.0, 6.0), (7, 0.0, 3.5), (8, 1.0, 6.0), (11, 0.25, 3.5), (12, 1.0, 6.0),
                (15, 0.0, 3.5)]]                                                  # bars after 114
VERSE2 = [(74, 0.5, 5.0), (75, 2.0, 8.0), (78, 1.0, 7.0), (80, 0.5, 2.5), (81, 0.0, 4.0), (82, 0.5, 8.0), (84, 2.5, 5.0),
          (86, 0.0, 3.0), (86, 3.0, 3.0), (87, 3.5, 3.0), (88, 3.5, 4.0), (90, 0.5, 3.0), (91, 0.0, 7.5), (93, 1.5, 6.5),
          (95, 0.0, 4.0), (96, 1.0, 4.0)]


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  the hook again' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "silence")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the order of the lyrics page (it has no section headers: its sung lines are dealt out
    in order to these line slots, its bracketed asides to the ad-lib slots)."""
    S, part = Slot, ("song", 0)
    line = lambda n, beat, beats, role: S(n + beat / 4, beats, "line", part, role=role)
    hook = lambda h, first: [line(first + n, b, d, f"hook{h}.{i}") for i, (n, b, d) in enumerate(HOOK)]
    jorja = lambda j: [line(JORJA[j] + n, b, d, f"jorja{j}.{i}") for i, (n, b, d) in enumerate(JORJA_LINES[j])]
    out = hook(0, HOOKS[0])
    out += [line(n, b, d, f"cc{i}") for i, (n, b, d) in enumerate(VERSE1)]
    out += hook(1, HOOKS[1]) + jorja(0)
    out += [line(n, b, d, f"sk{i}") for i, (n, b, d) in enumerate(VERSE2)]
    out += hook(2, HOOKS[2]) + jorja(1)
    out += [S(h + ASIDE[0] + ASIDE[1] / 4, 1.5, "adlib", part, role=f"tag{g}") for g, h in enumerate(HOOKS[1:])]
    return sorted(out, key=lambda s: (s.kind == "adlib", s.bar))


def lyrics_source() -> str:
    """The pasted lyrics page at music/broken-hearts-lyrics.txt if it is there, else nothing."""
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
    rows = [f"  {'phrase':9} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:9} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, plain letters and digits; None if there is none or it is BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or not (word or "").isascii() or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def smartphone(k: int = 0) -> list:
    """A phone, face on: 0 dark, 1 ringing (arcs either side), 2 silent (struck through)."""
    out = [(0, [[-46, -96], [46, -96], [46, 96], [-46, 96], [-46, -96]]), (1, [[-36, -70], [36, -70], [36, 78], [-36, 78], [-36, -70]]),
           (0, _arc(0, -84, 7, 7, 90, 450, 4))]
    if k % 3 == 1:
        out += [(1, _arc(0, 10, r, r * 0.9, -32, 32, 3)) for r in (66, 88)]
        out += [(1, _arc(0, 10, r, r * 0.9, 148, 212, 3)) for r in (66, 88)]
    elif k % 3 == 2:
        out.append((1, [[-78, -88], [78, 88]]))
    return out


def wristwatch(k: int = 0) -> list:
    """A wristwatch: strap, face and two hands; the minute hand jumps a quarter round each step."""
    m, h = math.radians(90 - 90 * (k % 4)), math.radians(90 - 90 * (k % 4) / 12 - 60)
    return [(0, [[-28, 44], [-28, 98], [28, 98], [28, 44]]), (0, [[-28, -44], [-28, -98], [28, -98], [28, -44]]),
            (0, _arc(0, 0, 52, 52, 90, 450, 12)), (0, [[52, 0], [64, 0]]),
            (1, [[26 * math.cos(h), 26 * math.sin(h)], [0, 0], [42 * math.cos(m), 42 * math.sin(m)]])]


def gem(k: int = 0) -> list:
    """A cut diamond: 0 as it is, 1 glinting (two four-pointed glints)."""
    out = [(0, [[-40, 50], [-92, 12], [0, -92], [92, 12], [40, 50], [-40, 50]]), (0, [[-92, 12], [92, 12]]),
           (1, [[-40, 50], [-20, 12], [0, 50], [20, 12], [40, 50]]), (1, [[-20, 12], [0, -92], [20, 12]])]
    if k % 2:
        for x, y, r in ((70, 74, 22), (-78, -46, 16)):
            out += [(1, [[x - r, y], [x + r, y]]), (1, [[x, y - r], [x, y + r]])]
    return out


def champagne(k: int = 0) -> list:
    """A champagne bottle: 0 corked, 1 tipped, the cork flying off in a spray."""
    bottle = [(0, [[-22, -96], [-22, 8], [-9, 40], [-9, 76], [9, 76], [9, 40], [22, 8], [22, -96], [-22, -96]]),
              (1, [[-22, -40], [22, -40]]), (1, [[-9, 58], [9, 58]])]
    if not k % 2:
        return bottle + [(1, [[-7, 76], [-7, 90], [7, 90], [7, 76]])]
    spray = [(1, [[0, 80], [-34, 100]]), (1, [[0, 82], [2, 104]]), (1, [[0, 80], [36, 98]])]
    return _all(bottle + spray, turn=-18, dx=-10, dy=-4) + [(0, [[46, 88], [58, 98], [66, 88], [54, 78], [46, 88]])]


def clover(k: int = 0) -> list:
    """A four-leaf clover, its leaves little hearts pointing in to the middle, on a curled stem; the second step a
    sixteenth of a turn on."""
    leaf = [[16 * math.sin(t) ** 3 * 2.1, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * 2.1 + 44]
            for t in (math.pi + 2 * math.pi * i / 10 for i in range(11))]
    turn = 45 + 22.5 * (k % 2)
    out = [(0, icons._move(leaf, turn=turn + a, dy=8)) for a in (0, 90, 180, 270)]
    return out + [(1, icons._move([[0, 0], [10, -40], [30, -70], [52, -86]], turn=22.5 * (k % 2), dy=8))]


def race_car(k: int = 0) -> list:
    """A racing car from the side, nose to the right, the driver's helmet showing: 0 standing, 1 flat out, speed
    lines behind it."""
    body = [[-72, -14], [-72, 8], [-36, 12], [-24, 28], [2, 28], [10, 10], [70, 2], [98, -6], [98, -14], [-72, -14]]
    wings = [(0, [[-98, -8], [-98, 40], [-72, 40]]), (0, [[78, -22], [100, -22]])]
    wheel = lambda x: _arc(x, -16, 24, 24, 90, 450, 8)
    out = [(0, body)] + wings + [(1, _arc(-10, 30, 11, 11, 0, 180, 4)), (1, wheel(-50)), (1, wheel(62))]
    if k % 2:
        out = _all(out, scale=0.9, dx=8) + [(1, [[-100 + 6 * i, y], [-84 + 6 * i, y]]) for i, y in enumerate((-30, -6, 18))]
    return out


def cash(k: int = 0) -> list:
    """Banknotes: 0 a stack, 1 fanned out."""
    note = [[-78, -40], [78, -40], [78, 34], [-78, 34], [-78, -40]]
    if not k % 2:
        return [(1, icons._move(note, dx=-12, dy=-16)), (1, icons._move(note, dx=-6, dy=-8)), (0, note), (0, _arc(0, -3, 20, 22, 90, 450, 8))]
    return [(1, icons._move(note, turn=24, dx=-20)), (1, icons._move(note, turn=-24, dx=20)), (0, icons._move(note, dy=8)),
            (0, _arc(0, 5, 20, 22, 90, 450, 8))]


def scales(k: int = 0) -> list:
    """The scales of justice: 0 level, 1 tipped."""
    t = math.radians((0, 14)[k % 2])
    out = [(0, [[0, -90], [0, 70]]), (0, [[-44, -90], [44, -90]])]
    ends = [(-80 * math.cos(t), 60 - 80 * math.sin(t)), (80 * math.cos(t), 60 + 80 * math.sin(t))]
    out.append((0, [list(ends[0]), list(ends[1])]))
    for x, y in ends:
        out += [(1, [[x - 26, y - 44], [x, y], [x + 26, y - 44]]), (1, _arc(x, y - 44, 26, 14, 180, 360, 4))]
    return out


def gamepad(k: int = 0) -> list:
    """A game controller: 0 idle, 1 its buttons going off."""
    pad = [[-58, 30], [58, 30], [88, -8], [96, -50], [70, -62], [40, -30], [-40, -30], [-70, -62], [-96, -50], [-88, -8], [-58, 30]]
    out = [(0, pad), (1, [[-64, -2], [-36, -2]]), (1, [[-50, 12], [-50, -16]]), (1, _arc(44, 4, 6, 6, 90, 450, 4)),
           (1, _arc(62, -12, 6, 6, 90, 450, 4))]
    if k % 2:
        out += [(1, [[52 + 30 * math.cos(math.radians(a)), 30 + 30 * math.sin(math.radians(a))],
                     [52 + 52 * math.cos(math.radians(a)), 30 + 52 * math.sin(math.radians(a))]]) for a in (40, 90, 140)]
    return out


def airliner(k: int = 0) -> list:
    """A jet airliner from the side, nose to the right: 0 level, 1 climbing away with a trail behind it."""
    out = [(0, [[-92, 4], [-74, 16], [76, 16], [98, 2], [78, -10], [-74, -10], [-92, 4]]), (0, [[-74, 16], [-94, 58], [-78, 58], [-52, 16]]),
           (1, [[10, 2], [-26, -48], [-8, -48], [34, 2]])]
    if k % 2:
        out = _all(out, turn=16, scale=0.9, dx=12, dy=8) + [(1, [[-100, -40], [-70, -30]])]
    return out


PICTURES = {
    "smartphone": icons.Icon(smartphone, 3, {11: 60, 5: 110}, "a phone: dark, ringing, then struck through (silent)"),
    "wristwatch": icons.Icon(wristwatch, 4, {8: 150}, "a wristwatch whose minute hand jumps a quarter round each step; turns like a coin"),
    "gem": icons.Icon(gem, 2, {6: 160, 5: 110}, "a cut diamond, then glinting; spins"),
    "champagne": icons.Icon(champagne, 2, {11: 90}, "a champagne bottle, then tipped with the cork flying off in a spray"),
    "clover": icons.Icon(clover, 2, {6: 140, 5: 110}, "a four-leaf clover of little hearts, turning"),
    "race_car": icons.Icon(race_car, 2, {9: 160, 11: 40}, "a racing car from the side, then flat out with speed lines; drive it across"),
    "cash": icons.Icon(cash, 2, {11: 110}, "a stack of banknotes, then fanned out"),
    "scales": icons.Icon(scales, 2, {11: 60, 5: 110}, "the scales of justice, level then tipped"),
    "gamepad": icons.Icon(gamepad, 2, {11: 150}, "a game controller, then its buttons going off; shaken"),
    "airliner": icons.Icon(airliner, 2, {9: 150, 11: 40}, "a jet airliner, level, then climbing away; fly it across"),
}
icons.add(PICTURES, {"smartphone": (2, {"tech", "story"}), "wristwatch": (2, {"time", "luxury"}), "gem": (3, {"luxury", "party"}),
                     "champagne": (4, {"party", "celebrate"}), "clover": (2, {"luck", "nature"}), "race_car": (4, {"speed", "sport"}),
                     "cash": (3, {"money", "luxury"}), "scales": (2, {"story"}), "gamepad": (3, {"game", "fun"}),
                     "airliner": (3, {"travel", "story"})})


SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit (this song's own are registered in it above) as points."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (from the peak only)."""
    return icons.icon(name, k, SIX, size, x, y, each=True, **how)


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(points: list[list[int]], gap: float, colors: tuple, rise: float = 0) -> list[list[int]]:
    """Any frame seen double: two copies out of register (the ghost rougher)."""
    return icons.double_vision(points, gap, colors, rise=rise, back=motion.hard_fit(points, max(6, int(len(points) * 0.7))))


def pins(colors: tuple, size: float = 110, k: int = 0) -> list[list[int]]:
    """Three map pins across the wall, the middle one higher: sold-out dates across the land."""
    return P("pin", k, colors, size, x=-210, y=-40) + P("pin", 1 - k, colors, size * 1.15, y=40) + P("pin", k, colors, size, x=210, y=-40)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP


class Score(motion.Score):
    """The cue list being written (motion.Score), plus Famous's moves: every picture is ONE frame, whole on its
    moment (`pic`), thinned to the room the wire has since the cue before; beams (`lit`) and risers (`rise`) only
    if they can be sent in time; a drop's downbeat (`hit`) out of a blackout cue. Anything left out for want of
    time is noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.step = 0.5                           # beats per beam step: eighths; the drops and the peak go to sixteenths

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[float, float]:
        """(bar, beat) of a phrase's measured onset, plus `beats`."""
        b = self.slots[role].bar
        n = math.floor(b + 1e-9)
        return n, (b - n) * 4 + beats

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        at = bar(n, beat)
        room = max(0, self.room(at) - 8)          # a little slack on every send (over a tenth of a second)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams from bar n + beat until the next cue: the steps go by at the section's pace (self.step beats each)
        and loop, however long the list stays up."""
        cue = self.fill(n, label, specs, min(beats, len(specs) * self.step) if len(specs) > 1 else beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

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
        else:
            cue = self.slam(n, label, points, motion_)
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def line(self, role: str, what: str, points, motion_, names: tuple, beat: float = 0.0, text: str | None = None,
             least: float = 0.7) -> show.Cue | None:
        """A picture for the line sung at `role`, whole on its onset (+ `beat` beats)."""
        return self.pic(*self.on(role, beat), what, points, motion_, role=role, names=names, text=text, least=least)

    def gap(self, role: str, label: str, specs: list[tuple], after: float, until: str | tuple | None,
            more: tuple | None = None) -> show.Cue | None:
        """Beams from `after` beats past a line's onset (put on the next tenth of a beat, where a list can start) to
        the next line's onset (a role) or (bar, beat). A gap longer than six beats changes pattern half way, to
        `more` (label, specs) if given, else to the same steps backwards (a list after a list is quick to send)."""
        n, b = self.on(role, after)
        b = math.ceil(b * 10 + 1 - 1e-6) / 10            # and a tenth of a beat later: slack on the send
        end = self.on(until) if isinstance(until, str) else until
        beats = round(((end[0] - n) * 4 + end[1] - b) * 10) / 10
        if beats <= 6:
            return self.lit(n, label, specs, beats, beat=b)
        half = math.floor(beats * 5) / 10
        cue = self.lit(n, label, specs, half, beat=b)
        label2, specs2 = more or (f"{label}, turned back", specs[::-1])
        self.lit(n, label2, specs2, beats - half, beat=b + half)
        return cue

    def worded(self, role: str, beat: float, what: str, pic: list, said: str | None, scheme: str, motion_: dict, names: tuple,
               alt: tuple | None, height: float = 150, width: float = 300, x: float = 0, y: float = -140, font: str = "Futural") -> show.Cue | None:
        """A small picture and the line's word (`said`), the word given whatever points the wire has room for; if there
        is no word, or not room enough for it to read, `alt` instead: (what, points, motion, names)."""
        room = self.room(bar(*self.on(role, beat))) - 8
        budget = min(84, room - len(pic))
        if said and budget > 20 and motion.readable(said, font, budget):
            return self.line(role, f"{what}, and the line's word ({font}, {scheme})", pic + word(said, scheme, budget, height, width, x, y, font),
                             motion_, names, beat, text=said)
        if alt is None:
            return None
        label, points, mo, nm = alt
        return self.line(role, label, points, mo, nm, beat)


def ahead(s: Score, roles: list[str], end: tuple) -> dict[str, float]:
    """Beats from each line's onset to the next one's (the last one's to `end`, a (bar, beat))."""
    at = lambda b: b[0] * 4 + b[1]
    ons = [at(s.on(r)) for r in roles] + [at(end)]
    return {r: ons[i + 1] - ons[i] for i, r in enumerate(roles)}


def run(s: Score, plan: list[tuple], end: tuple, spare: list[tuple], delays: dict | None = None) -> None:
    """A verse, a line at a time: plan = [(role, first, second, beams)]. `first` (what, points, motion, names) lands
    on the line's onset (plus delays[role] beats); `second(beat)` may place the line's word beside a small picture
    (s.worded), if the line leaves at least four beats; whatever time is left goes to beams: the line's own
    (label, specs), or the next of the verse's `spare` patterns, so the verse never stands on one picture."""
    span = ahead(s, [p[0] for p in plan], end)
    k = 0
    for role, first, second, beams in plan:
        d = (delays or {}).get(role, 0.0)
        what, points, mo, names = first
        s.line(role, what, points, mo, names, beat=d)
        last = d
        if second and span[role] - d >= 4.0:
            t = d + min(2.75, span[role] - d - 2.0)
            if t - d >= 1.75 and second(t) is not None:
                last = t
        if span[role] - last - 2.5 >= 1.5:
            if beams is None:
                beams, k = spare[k % len(spare)], k + 1
            s.gap(role, beams[0], beams[1], last + 2.4, (lambda n, b: (n, b))(*s.on(role, span[role])))


def knot(budget: int = 60, size: int = 300, y: int = 40):
    from .. import brand
    return brand.knot("white", size=size, y=y, budget=budget)


# --- the motif: the heart of the title ------------------------------------------------------------------------

def the_heart(k: int, half: int, room: int) -> tuple[list, dict, str, tuple, str | None]:
    """The title line breaking the heart, pass k of the hook: half 0 lands on the line (the heart cracks), half 1
    two beats on (it falls in two, under the title's words): (points, motion, how, names, text)."""
    first, second = WORDS
    if k == 0:
        if half == 0:
            pts = P("heart", 2, ("red", "white"), 120, y=150)
            return (pts + word(first, "white", min(72, room - len(pts)), 150, 300, y=-130),
                    {11: 50}, "the heart cracks over the title's first word, white", ("heart",), first)
        pts = P("heart", 3, ("red", "white"), 120, y=150)
        return (pts + word(second, "red", min(72, room - len(pts)), 150, 300, y=-130),
                {11: 80}, "the heart falls in two over the second word, red", ("broken heart",), second)
    if k == 1:
        if half == 0:
            rays = motion.rays_round(10, "yellow", 250, motion.E, 0.85)
            return (P("heart", 2, ("red", "yellow"), 170) + rays, {11: 120},
                    "the heart cracks in a burst of gold rays", ("heart",), None)
        pts = seen_double(P("heart", 3, ("red",), 120, y=150), 24, ("red", "yellow"), 8)
        return (pts + word(second, "fire", min(72, room - len(pts)), 140, 300, y=-150), {11: 90},
                "the halves seen double, red and gold, over the second word", ("broken heart", "double vision"), second)
    if half == 0:
        return (R("heart", 2, 170) + motion.radial(16, SIX, 330, 230), {6: 150},
                "the heart cracks in every colour inside a ring of rays", ("heart",), None)
    pts = R("heart", 3, 120, y=150)
    return (pts + motion.lettering(second, "Roman Duplex", "rainbow", 150, y=-140, budget=min(72, room - len(pts)), width=300),
            {11: 110}, "the halves fall in every colour over the second word", ("broken heart",), second)


# --- the song ---------------------------------------------------------------------------------------------------

def _silence(s: Score) -> None:
    """Bars 0-1: the track opens silent. One white beam turning; then the heart, drawn alone, turning like a coin."""
    s.dark(-1.0, "dark")
    s.beams(0, "Silence: ONE white beam, turning, thrown to a new angle every beat", motion.beam(WHITE, 0) + motion.beam(WHITE, 2), 2)
    s.frame(1, "Silence: THE MOTIF: a heart drawn alone in the dark, white, turning like a coin", P("heart", 0, ("white", "red"), 230), {8: 150, 11: 40})


HUES = (("white", "red"), ("yellow", "red"), None)          # the first two hooks; the third is every colour
SCHEME = ("champagne", "fire", "rainbow")
BEAMS_NAME = ("white and red", "gold and red", "every colour")


def _hook(s: Score, h: int) -> None:
    """One pass of the hook (bars 2-17, 42-57, 98-113): nine lines, a picture each and a second picture or a word
    two and three quarter beats on where the line's word goes up, beams for the rest. Pass 0 is white and red in the dark, pass 1 gold and red over the
    beat, pass 2 every colour (the peak)."""
    m = motion
    first = HOOKS[h]
    r = f"hook{h}."
    peak = h == 2
    a, b = HUES[h] or ("white", "yellow")
    if peak:
        C = lambda name, k, size, cols=None, **how: R(name, k, size, **how)
    else:
        C = lambda name, k, size, cols=(a, b), **how: P(name, k, cols, size, **how)
    name = lambda i: f"Hook {h + 1}, line {i + 1}"
    key = lambda i, n=-1: s.key(r + str(i), n)
    sch = SCHEME[h]
    lit = lambda i, label, specs, after: s.gap(r + str(i), f"Hook {h + 1}: {label}, {BEAMS_NAME[h]}", specs, after, r + str(i + 1))
    then = lambda cue: 5.25 if cue is not None else 2.4      # beams after the word, or straight after the picture
    s.step = 0.25 if peak else 0.5
    BEAMS = (
        (m.twin(RED, WHITE, 0), busy(m.iris(WHITE, RED, 0), "twist"), m.bloom(VIOLET, WHITE, 0), m.orbit(RED, WHITE, 0),
         m.star_chase(WHITE, VIOLET, 0), m.fan_scan(RED, WHITE, 0)),
        (busy(m.lattice(GOLD, RED, 0), "twist")[:8], m.tunnel(GOLD, WHITE, 0), busy(m.star_chase(GOLD, RED, 1))[:8], m.pinwheel(RED, GOLD, 0),
         busy(m.curtain(GOLD, WHITE, 0), "flip")[:8], m.scissor(RED, GOLD, 1)),
        (busy(m.rainbow(m.curtain, 0), "flip")[:8], m.burst(RAINBOW, 0)[:8], busy(m.rainbow(m.tunnel, 1), "twist")[:8], m.rainbow(m.weave, 1)[:8],
         busy(m.rainbow(m.lattice, 0))[:8], m.burst(RAINBOW, 1)[:8]),
    )[h]
    pattern = ("twin beams / a cross of light", "a cross of light pulsing", "petals turning", "rings circling", "stars chasing",
               "fans thrown side to side")

    # lines 1-3: short
    if peak:
        s.line(r + "0", f"{name(0)}: the party jumping: a whole dance floor in every colour", R("dancefloor", (0, 1)[0], 250), {11: 40}, ("dancefloor",),
               beat=1.25)
    else:
        s.line(r + "0", f"{name(0)}: the party jumping: a dancer, {('an arm thrown up', 'crouched to jump')[h]}", C("dancer", 2 * h, 240), {11: 60},
               ("dancer",))
        s.line(r + "0", f"{name(0)}: {('and up the other side', 'the jump')[h]}", C("dancer", 1 + 2 * h, 255), {11: 140}, ("dancer",), beat=2.25)
    s.line(r + "1", f"{name(1)}: together: two people, hand in hand, turning like a coin", C("couple", 0, 240), {8: 150}, ("couple",))
    s.line(r + "1", f"{name(1)}: they twirl", C("couple", 1, 250, cols=(b, a)), {8: 175}, ("couple",), beat=2.0)
    s.line(r + "2", f"{name(2)}: gossip: {('a speech bubble', 'a bubble and its answer', 'the answer grows')[h]}",
           C("bubble", h, 230), {11: 40}, ("bubble",))
    s.line(r + "2", f"{name(2)}: loved anyway: a heart beating", C("heart", 1, 230, cols=("red", b)), {11: 70}, ("heart",), beat=2.25)
    lit(2, pattern[0], BEAMS[0], 4.5)

    # lines 4-9: two bars each
    s.line(r + "3", f"{name(3)}: a champagne bottle, corked", C("champagne", 0, 240), {8: 160}, ("champagne",))
    w = s.worded(r + "3", 2.75, f"{name(3)}: the cork pops", C("champagne", 1, 110, y=170), key(3) if h else None, sch, {11: 90}, ("champagne",), None)
    lit(3, pattern[1], BEAMS[1], then(w))

    s.line(r + "4", f"{name(4)}: the crew: three friends, waving", C("people", h, 250), {11: 40}, ("people",))
    w = s.worded(r + "4", 2.75, f"{name(4)}: a heart", C("heart", 0, 70, cols=("red",), y=200), key(4) if h != 1 else None, sch, {11: 60}, ("heart",),
                 None, height=170, y=-80, font="Script")
    lit(4, pattern[2], BEAMS[2], then(w))

    s.line(r + "5", f"{name(5)}: a dream: sparkles, turning", C("sparkles", 0, 250), {6: 140}, ("sparkles",))
    w = s.worded(r + "5", 2.75, f"{name(5)}: sold-out shows everywhere: three map pins", pins((b, a) if not peak else ("cyan", "green"), 70, 0),
                 key(5) if h else None, sch, {11: 60}, ("pin", "pin", "pin"), None, y=-170)
    lit(5, pattern[3], BEAMS[3], then(w))

    s.line(r + "6", f"{name(6)}: a refusal: a hand thrown up, shaking", C("hand", 1, 240), {11: 200}, ("hand",))
    lit(6, pattern[4], BEAMS[4], 2.4)

    for half, beat in ((0, 0.0), (1, 2.75)):
        room = s.room(bar(*s.on(r + "7", beat))) - 5
        pts, mo, how, nm, txt = the_heart(h, half, room)
        s.line(r + "7", f"{name(7)}: {'THE TITLE LINE: ' if not half else ''}{how}", pts, mo, nm, beat=beat, text=txt)
    lit(7, pattern[5], BEAMS[5], 5.25)

    s.line(r + "8", f"{name(8)}: the game: a gamepad", C("gamepad", 0, 230), {11: 60}, ("gamepad",))
    s.worded(r + "8", (2.0, 2.75, 2.75)[h], f"{name(8)}: played badly: its buttons going off", C("gamepad", 1, 110, y=170), key(8),
             ("alarm", "fire", "rainbow")[h], {11: 120}, ("gamepad",), (f"{name(8)}: its buttons going off", C("gamepad", 1, 260), {11: 170}, ("gamepad",)))
    if h:
        s.pic(first + ASIDE[0], ASIDE[1], f"Hook {h + 1}: the tag: sparkles spinning", C("sparkles", 1, 270), {6: 200}, role=f"tag{h - 1}",
              names=("sparkles",))


def _verse1(s: Score) -> None:
    """Bars 18-41: Central Cee, in ice (cyan, blue, white). The beat comes in on the cracked heart; then a picture on
    every line, his punchline words beside some, and beams wherever a line leaves room."""
    m = motion
    ice, cold = ("cyan", "white"), ("white", "blue")
    s.hit(18, "THE BEAT COMES IN: THE MOTIF: the heart cracked, in a ring of icy rays, turning",
          P("heart", 2, ("white", "cyan"), 150) + m.radial(14, ("cyan", "white"), 330, 225), {6: 150}, role="cc0", names=("heart",))
    s.step = 0.25                                  # the drop: the beams change on the sixteenths
    W = lambda role, what, pic, scheme, mo, names, **how: (lambda t: s.worded(role, t, what, pic, s.key(role), scheme, mo, names, None, **how))
    spare = [("Verse 1: a cross of light clicking round, cyan and white", busy(m.cross_click(CYAN, WHITE, 0))[:8]),
             ("Verse 1: stars chasing, blue and white", busy(m.star_chase(BLUE, WHITE, 0), "twist")[:8]),
             ("Verse 1: a rotor blade, cyan and blue", busy(m.sweep(CYAN, BLUE, 1))[:8]),
             ("Verse 1: rails of light, white and cyan", busy(m.rails(WHITE, CYAN, 1), "twist")[:8])]
    plan = [
        ("cc0", ("Verse 1, line 1: praying hands", P("hands", 0, cold, 260), {11: 90}, ("hands",)), None,
         ("Verse 1: the lattice chase, cyan and white", busy(m.lattice(CYAN, WHITE, 0), "twist")[:8])),
        ("cc1", ("Verse 1, line 2: an eye: a witness", P("eye", 0, ice, 250), {11: 150}, ("eye",)), None,
         ("Verse 1: gates rush past, blue and cyan", busy(m.gate_rush(BLUE, CYAN, 0), "twist")[:8])),
        ("cc2", ("Verse 1, line 3: idle: a hand pushed out", P("hand", 0, cold, 240), {11: 200}, ("hand",)), None, None),
        ("cc3", ("Verse 1, line 4: out of place: three strangers", P("stranger", 2, ice, 260), {11: 60}, ("stranger",)), None,
         ("Verse 1: the star strobes at a third of a beat, white and cyan", m.star_strobe(WHITE, CYAN, 1)[:8])),
        ("cc4", ("Verse 1, line 5: the hustle: a rocket, tumbling up", P("rocket", 1, ("white", "cyan"), 250), {7: 160, 11: 60}, ("rocket",)),
         None, None),
        ("cc5", ("Verse 1, line 6: life on a screen: a phone", P("smartphone", 0, ice, 240), {11: 60}, ("smartphone",)),
         W("cc5", "Verse 1, line 6: the phone lights up", P("smartphone", 1, cold, 110, y=175), "ice", {11: 110}, ("smartphone",)), None),
        ("cc6", ("Verse 1, line 7: wanting attention: a pair of eyes, looking about", P("eyes", 1, ice, 270), {11: 110}, ("eyes",)), None, None),
        ("cc7", ("Verse 1, line 8: time bought with a watch: a wristwatch, turning", P("wristwatch", 0, cold, 240), {8: 150}, ("wristwatch",)),
         W("cc7", "Verse 1, line 8: the hand jumps on", P("wristwatch", 1, ice, 100, y=180), "frost", {11: 60}, ("wristwatch",)),
         ("Verse 1: curtains of beams scanning, blue and white", busy(m.curtain(BLUE, WHITE, 0), "flip")[:8])),
        ("cc8", ("Verse 1, line 9: pride: a figure with both arms up", P("person", 2, cold, 240), {11: 60}, ("person",)), None,
         ("Verse 1: rings rushing out, cyan and blue", busy(m.tunnel(CYAN, BLUE, 0), "twist")[:8])),
        ("cc9", ("Verse 1, line 10: ice: a diamond, spinning", P("gem", 0, ("white", "cyan"), 230), {6: 170}, ("gem",)),
         W("cc9", "Verse 1, line 10: the diamond glints", P("gem", 1, ice, 100, y=180), "frost", {11: 90}, ("gem",)), None),
        ("cc10", ("Verse 1, line 11: blessed: three sparkles", P("sparkles", 0, ice, 260), {11: 40}, ("sparkles",)), None, None),
        ("cc11", ("Verse 1, line 12: a new day: the sun, turning", P("sun", 0, ("white", "cyan"), 240), {6: 140}, ("sun",)),
         W("cc11", "Verse 1, line 12: the sun's rays lengthen", P("sun", 1, ice, 90, y=190), "aqua", {11: 150}, ("sun",)), None),
        ("cc12", ("Verse 1, line 13: is it real: a heart and a question mark", P("heart", 0, ("white", "cyan"), 140, x=-120) +
                  P("question", 0, ("cyan",), 140, x=170), {11: 60}, ("heart", "question")), None, None),
        ("cc13", ("Verse 1, line 14: judged without a trial: the scales, level", P("scales", 0, cold, 240), {11: 60}, ("scales",)),
         W("cc13", "Verse 1, line 14: the scales tip", P("scales", 1, ice, 100, y=180), "frost", {11: 90}, ("scales",)), None),
        ("cc14", ("Verse 1, line 15: dragged down: an arrow, pointing down", P("arrow", 0, cold, 250, turn=-90), {10: 0, 11: 60}, ("arrow down",)),
         None, None),
        ("cc15", ("Verse 1, line 16: tears: an eye, narrowed", P("eye", 2, ice, 250), {11: 150}, ("eye",)), None,
         ("Verse 1: fans thrown side to side, blue and cyan", m.fan_scan(BLUE, CYAN, 1)[:6])),
        ("cc16", ("Verse 1, line 17: free to please himself: a runner, running", P("runner", 0, ("white", "cyan"), 240), {9: 160}, ("runner",)), None,
         None),
        ("cc17", ("Verse 1, line 18: paid: a stack of cash", P("cash", 0, ice, 230), {11: 110}, ("cash",)),
         W("cc17", "Verse 1, line 18: the cash fanned out", P("cash", 1, cold, 100, y=180), "ice", {11: 70}, ("cash",)), None),
        ("cc18", ("Verse 1, line 19: love shown: three friends and a heart", P("people", 1, ice, 200, y=-40) + P("heart", 1, ("white",), 60, y=200),
                  {11: 40}, ("people", "heart")), None, None),
        ("cc19", ("Verse 1, line 20: unruly: a comic-book burst", P("shock", 0, ("cyan", "white"), 260), {6: 150}, ("shock",)), None,
         ("Verse 1: the scissor opens and closes, blue and white", m.scissor(BLUE, WHITE, 0)[:6])),
        ("cc20", ("Verse 1, line 21: look away from the ice: the diamond glinting", P("gem", 1, ("white", "cyan"), 250), {6: 200}, ("gem",)),
         W("cc20", "Verse 1, line 21: a sparkle", P("sparkle", 1, ("white",), 50, x=280, y=150), "frost", {11: 60}, ("sparkle",), y=0, height=170, width=320),
         ("Verse 1: a breath: petals of cyan opening", busy(m.bloom(CYAN, WHITE, 1), "twist")[:8])),
        ("cc21", ("Verse 1, his tag: a sparkle, spinning", P("sparkle", 1, ("cyan", "white"), 290), {6: 230}, ("sparkle",)), None, None),
    ]
    run(s, plan, (HOOKS[1], HOOK[0][1]), spare, delays={"cc0": 2.0, "cc1": 1.0})
    s.step = 0.5


def halo(points: list[list[int]], color: str, count: int = 10, inner: float = 250, outer: float = 320) -> list[list[int]]:
    """A picture with short rays all round it: a quiet line still fills the wall with light."""
    return points + motion.rays_round(count, color, inner, outer)


def _jorja(s: Score, j: int) -> None:
    """Jorja Smith (bars 58-73 in violet, red and white; 114-129 at sunset after the peak): eight lines in pairs. The
    first time the story is told; the second time it ends. Her pictures stand in rays or seen double, and beams turn
    under her long notes."""
    m = motion
    r = f"jorja{j}."
    if j == 0:
        v, w = ("purple", "red"), ("white", "purple")
        beams = [("petals opening, violet and red", busy(m.bloom(VIOLET, RED, 0), "twist")[:8]),
                 ("fans thrown side to side, violet and white", busy(m.fan_scan(VIOLET, WHITE, 0))[:8]),
                 ("the orbit, red and violet", busy(m.orbit(RED, VIOLET, 1))[:8]),
                 ("stars chasing, violet and white", busy(m.star_chase(VIOLET, WHITE, 0), "twist")[:8])]
        hue, name = "dusk", lambda i: f"Jorja, line {i + 1}"
    else:
        v, w = ("red", "yellow"), ("yellow", "purple")
        beams = [("petals opening, red and gold", busy(m.bloom(RED, GOLD, 1), "twist")[:8]),
                 ("a ring of light circling, gold and violet", busy(m.orbit(GOLD, VIOLET, 0), "twist")[:8]),
                 ("curtains of beams scanning, magenta and gold", busy(m.curtain(MAGENTA, GOLD, 0), "flip")[:8]),
                 ("stars chasing, red and gold", busy(m.star_chase(RED, GOLD, 1))[:8])]
        hue, name = "sunset", lambda i: f"Jorja again, line {i + 1}"
    key = lambda i: s.key(r + str(i))
    k = 0

    def under(i: int, word_cue) -> None:
        """Beams from after the line's word (or straight after its picture) to the next line."""
        nonlocal k
        label, specs = beams[k % len(beams)]
        k += 1
        more = beams[k % len(beams)]
        s.gap(r + str(i), f"Jorja: {label}", specs, 5.25 if word_cue is not None else 2.4, r + str(i + 1), (f"Jorja: {more[0]}", more[1]))

    s.line(r + "0", f"{name(0)}: a heart, {('violet', 'red')[j]}, turning like a coin, in rays", halo(P("heart", 0, v, 200), w[0]), {8: 140},
           ("heart",))
    c = s.worded(r + "0", 2.75, f"{name(0)}: a liar: the heart and a question mark", P("heart", 2 * j, v, 70, x=-80, y=200) +
                 P("question", j, (w[0],), 70, x=80, y=200), key(0), hue, {11: 60}, ("heart", "question"), None, height=170, y=-80, font="Script")
    if c is None:
        s.line(r + "0", f"{name(0)}: a liar: the heart and a question mark, seen double",
               seen_double(P("heart", 2 * j, v, 130, x=-110) + P("question", j, (w[0],), 130, x=150), 22, (v[0], w[0])), {11: 60},
               ("heart", "question", "double vision"), beat=2.75)
        c = True
    under(0, c)
    s.line(r + "1", f"{name(1)}: a handsome man, turning, {('sparkles round him', 'waving')[j]}",
           P("person", j, w, 220, x=-50) + P("sparkle", 1, (v[1],), 60, x=160, y=140) + P("sparkle", 0, (v[0],), 40, x=-200, y=-120), {8: 150},
           ("person", "sparkle"))
    under(1, None)
    s.line(r + "2", f"{name(2)}: a call promised: a phone ringing", P("smartphone", 1, w, 250), {11: 160}, ("smartphone",))
    c = s.worded(r + "2", 2.75, f"{name(2)}: now the phone is struck through", P("smartphone", 2, (w[0], "red"), 100, y=180), key(2), hue, {11: 60},
                 ("smartphone",), None)
    under(2, c)
    s.line(r + "3", f"{name(3)}: proof: an exclamation mark, seen double", seen_double(P("exclaim", j, v, 250), 26, (v[0], w[0])), {11: 60},
           ("exclaim", "double vision"))
    c = s.worded(r + "3", 2.0, f"{name(3)}: a small exclamation mark", P("exclaim", 1, (w[0],), 60, x=270, y=120), key(3), hue, {11: 140},
                 ("exclaim",), None, y=0, height=180, width=260, x=-40)
    if c is None:
        under(3, None)
    s.line(r + "4", f"{name(4)}: the watch beside a diamond, glinting", P("wristwatch", 2 * j + 1, w, 160, x=-140) + P("gem", 1, v, 140, x=160),
           {11: 60}, ("wristwatch", "gem"))
    under(4, None)
    s.line(r + "5", f"{name(5)}: taking his time: a stopwatch, in rays", halo(P("stopwatch", 2 * j, v, 220), w[0]), {11: 40}, ("stopwatch",))
    c = s.worded(r + "5", 2.0, f"{name(5)}: its hand round", P("stopwatch", 2 * j + 1, v, 80, y=200), key(5), hue, {11: 60}, ("stopwatch",),
                 None, height=170, y=-80, font="Script")
    if c is None:
        under(5, None)
    if j == 0:
        s.line(r + "6", f"{name(6)}: getting close: two hands reaching, seen double", seen_double(P("touch", 1, w, 250), 20, (w[0], v[0])), {11: 36},
               ("touch", "double vision"))
        s.line(r + "6", f"{name(6)}: they meet, with a spark, in rays", halo(P("touch", 3, (w[0], "red"), 250), "red", 12), {11: 60}, ("touch",),
               beat=2.75)
    else:
        s.line(r + "6", f"{name(6)}: two hands reaching, seen double", seen_double(P("touch", 2, w, 250), 20, (w[0], v[0])), {11: 36},
               ("touch", "double vision"))
        s.line(r + "6", f"{name(6)}: this time they don't meet: they pull apart", seen_double(P("touch", 0, ("red", "purple"), 270), 24, ("red", "purple")),
               {11: 60}, ("touch", "double vision"), beat=2.75)
    under(6, True)
    if j == 0:
        s.line(r + "7", f"{name(7)}: goodbye: a hand, waving, in rays", halo(P("hand", 1, w, 230), v[0]), {11: 200}, ("hand",))
        s.worded(r + "7", 2.0, f"{name(7)}: birds flying off", P("birds", 1, ("white",), 90, y=200), key(7), hue, {11: 60}, ("birds",),
                 (f"{name(7)}: birds fly off", P("birds", 1, w, 260), {11: 60}, ("birds",)), y=-110, height=160)
    else:
        s.line(r + "7", f"{name(7)}: goodbye: THE MOTIF: the heart's halves drift apart, in rays", halo(P("heart", 3, ("red", "yellow"), 240), "yellow", 12),
               {9: 140, 11: 50}, ("broken heart",))
        s.worded(r + "7", 2.0, f"{name(7)}: birds into the sunset", P("birds", 0, ("yellow",), 80, y=210), key(7), "sunset", {11: 60}, ("birds",),
                 (f"{name(7)}: birds fly off into the sunset", P("birds", 0, ("yellow", "red"), 260), {11: 60}, ("birds",)), y=-80, height=170,
                 font="Script")


def _verse2(s: Score) -> None:
    """Bars 74-97: Skepta, in green, gold and white; red and white for the race. A picture a line, his words beside
    some, beams wherever a line leaves room; then the beat cuts and a riser runs into the dark."""
    m = motion
    g, gg = ("green", "yellow"), ("yellow", "green")
    W = lambda role, what, pic, scheme, mo, names, n=-1, **how: (
        lambda t: s.worded(role, t, what, pic, s.key(role, n), scheme, mo, names, None, **how))
    spare = [("Verse 2: petals turning, green and gold", busy(m.bloom(GREEN, GOLD, 1), "twist")[:8]),
             ("Verse 2: stars chasing, gold and white", busy(m.star_chase(GOLD, WHITE, 1))[:8]),
             ("Verse 2: a lattice chase, green and white", busy(m.lattice(GREEN, WHITE, 1), "twist")[:8]),
             ("Verse 2: rings rushing out, gold and green", busy(m.tunnel(GOLD, GREEN, 1), "twist")[:8])]
    race = [("Verse 2: the race: gates rushing past, red and white", busy(m.gate_rush(RED, WHITE, 1), "twist")[:8]),
            ("Verse 2: the race: fans thrown side to side, red and white", busy(m.fan_scan(RED, WHITE, 0))[:8])]
    plan = [
        ("sk0", ("Verse 2, line 1: a dropped bag: cash, a stack", P("cash", 0, g, 240), {11: 110}, ("cash",)),
         W("sk0", "Verse 2, line 1: the cash flies out", P("cash", 1, gg, 100, y=180), "lime", {11: 160}, ("cash",)), None),
        ("sk1", ("Verse 2, line 2: no joke: a face laughing, the head thrown back", P("laugh", 1, gg, 260), {11: 120}, ("laugh",)), None,
         ("Verse 2: steps and zigzags running, green and gold", busy(m.ladder(GREEN, GOLD, 0))[:8])),
        ("sk2", ("Verse 2, line 3: luck: a four-leaf clover, turning", P("clover", 0, ("green", "white"), 240), {6: 140}, ("clover",)),
         W("sk2", "Verse 2, line 3: the clover", P("clover", 1, ("green",), 90, y=190), "lime", {11: 60}, ("clover",)),
         ("Verse 2: gates rush past, green and white", busy(m.gate_rush(GREEN, WHITE, 0), "twist")[:8])),
        ("sk3", ("Verse 2, line 4: the ex: a figure slumped on the floor", P("slump", 0, ("white", "green"), 230), {11: 30}, ("slump",)), None, None),
        ("sk4", ("Verse 2, line 5: flying out every month: a jet climbing away", P("airliner", 1, ("white", "green"), 250), {9: 150, 11: 40}, ("airliner",)),
         W("sk4", "Verse 2, line 5: a jet, small", P("airliner", 0, ("yellow",), 60, x=-250, y=170), "champagne", {9: 120, 11: 40}, ("airliner",),
           y=-20, height=170), None),
        ("sk5", ("Verse 2, line 6: for his mother: a heart, gold, beating", P("heart", 1, ("yellow", "green"), 250), {11: 60}, ("heart",)), None,
         ("Verse 2: a rotor blade on the sixteenths, gold and green", busy(m.sweep(GOLD, GREEN, 0))[:8])),
        ("sk6", ("Verse 2, line 7: winning: sparkles", P("sparkles", 1, gg, 260), {11: 40}, ("sparkles",)), None,
         ("Verse 2: rails of light, green and gold", busy(m.rails(GREEN, GOLD, 0), "twist")[:8])),
        ("sk7", ("Verse 2, line 8: a comfy seat: a figure, arms up", P("person", 2, g, 240), {11: 60}, ("person",)), None, None),
        ("sk8", ("Verse 2, line 9: grumpy faces: a face spinning", P("dizzy", 0, ("green", "white"), 240), {6: 150}, ("dizzy",)), None, None),
        ("sk9", ("Verse 2, line 10: the grand prix: a racing car, flat out across the wall", P("race_car", 1, ("red", "white"), 250), {9: 170, 11: 40},
                 ("race_car",)), None, race[0]),
        ("sk10", ("Verse 2, line 11: under a chequered flag", P("flag", 0, ("white", "red"), 250), {11: 140}, ("flag",)), None,
         ("Verse 2: the cross clicking round, red and white", busy(m.cross_click(RED, WHITE, 0))[:8])),
        ("sk11", ("Verse 2, line 12: from the streets: a question mark", P("question", 2, ("white", "red"), 240), {8: 170}, ("question",)), None, race[1]),
        ("sk12", ("Verse 2, line 13: a room of his own: the door wide open, light inside", P("door", 2, ("yellow", "white"), 260), {11: 60}, ("door",)),
         None, ("Verse 2: steps and zigzags running, gold and white", busy(m.ladder(GOLD, WHITE, 1))[:8])),
        ("sk13", ("Verse 2, line 14: the corner shop: a map pin", P("pin", 0, ("green", "white"), 240), {11: 60}, ("pin",)), None,
         ("Verse 2: fans thrown side to side, green and gold", busy(m.fan_scan(GREEN, GOLD, 1))[:8])),
        ("sk14", ("Verse 2, line 15: brothers: three friends, waving", P("people", 0, g, 260), {11: 90}, ("people",)), None, None),
        ("sk15", ("Verse 2, line 16: the bill: cash, fanned out, gold", P("cash", 1, ("yellow", "white"), 250), {11: 150}, ("cash",)), None, None),
    ]
    s.step = 0.25                                  # the build to the peak: the beams change on the sixteenths
    run(s, plan, (96, 3.3), spare)
    s.step = 0.5
    s.rise(96, "THE BEAT CUTS: a riser, the star strobing faster and faster, white, gold and green",
           lambda i: spec(m.STAR12, color=(WHITE, GOLD, GREEN)[i % 3], rotate=(64 - 7 * i) % 65, zoom=230), 1.7, 0.25, 0.1, beat=3.3)


def _peak(s: Score) -> None:
    """Bar 98: the beat comes back for the last hook: THE MOTIF whole again, in every colour, in a ring of rays."""
    s.hit(98, "THE PEAK: THE MOTIF: the heart whole again in every colour, in a ring of twenty-four rays in every colour, spinning",
          R("heart", 1, 150) + motion.radial(24, SIX, 335, 205), {6: 180}, names=("heart",))
    _hook(s, 2)


def _outro(s: Score) -> None:
    """Bars 130-145: the loop alone, the drums gone. The credits, each held a bar and a quarter with warm beams
    turning between them; the heart mends, gold, answering the start; the title in lights until the end."""
    m = motion
    s.lit(130, "The loop alone: rings of gold rushing out", busy(m.tunnel(GOLD, RED, 0), "twist")[:8], 3.7, beat=0.3)
    s.frame(131, "The loop alone: the heart's halves, far apart, drifting, in rays", halo(P("heart", 3, ("red", "purple"), 240), "yellow", 12),
            {9: 120, 11: 40})
    credits = [motion.lettering(CREDITS[0], "Roman Duplex", "sunset", 170, budget=100, width=320),
               motion.stacked(CREDITS[1].split(), "Roman Duplex", "fire", 100),
               motion.stacked(CREDITS[2].split(), "Roman Duplex", "dusk", 100)]
    between = [("stars chasing, gold and red", busy(m.star_chase(GOLD, RED, 1))[:8]),
               ("fans thrown side to side, red and violet", busy(m.fan_scan(RED, VIOLET, 1))[:8]),
               ("stars chasing, violet and gold", busy(m.star_chase(VIOLET, GOLD, 0))[:8])]
    s.step = 0.25                                  # the beams between the names flicker on the sixteenths
    for i, (n, pts) in enumerate(zip((132, 134, 136), credits)):
        s.frame(n, f"Credit: '{CREDITS[i]}', a bar and a quarter, rippling (Roman Duplex)", pts, {11: 110}, text=CREDITS[i])
        s.lit(n + 1, f"The loop alone: {between[i][0]}", between[i][1], 3, beat=1.0)
    s.step = 0.5
    s.frame(138, "THE MOTIF, the end answering the start: the heart mends, whole, gold, turning like a coin, in rays",
            halo(P("heart", 0, ("yellow", "white"), 220), "red", 12), {8: 185, 11: 40})
    s.lit(139, "The heart: a cross of gold light clicking round it", busy(m.cross_click(GOLD, WHITE, 1))[:8], 4)
    title = (P("heart", 0, ("red",), 70, y=250) + motion.lettering(WORDS[0], "Roman Duplex", "champagne", 130, y=95, budget=62, width=300) +
             motion.lettering(WORDS[1], "Roman Duplex", "sunset", 130, y=-110, budget=62, width=300, shift=len(WORDS[0])))
    title2 = (P("heart", 1, ("red",), 80, y=250) + motion.lettering(WORDS[0], "Roman Duplex", "sunset", 130, y=95, budget=62, width=300, shift=1) +
              motion.lettering(WORDS[1], "Roman Duplex", "champagne", 130, y=-110, budget=62, width=300, shift=1))
    s.frame(140, f"The title: '{' '.join(WORDS)}' under a small red heart (Roman Duplex, champagne and sunset)", title, {11: 110},
            text=" ".join(WORDS))
    s.lit(141, "The title: curtains of red and gold scanning", busy(m.curtain(RED, GOLD, 1), "flip")[:8], 4)
    s.frame(142, f"The title: the colours move along a letter (Roman Duplex)", title2, {11: 90}, text=" ".join(WORDS))
    s.lit(143, "The title: stars chasing, red and gold, the last beams", busy(m.star_chase(RED, GOLD, 1), "twist")[:8], 5)
    s.frame(144.25, f"The title, the last look: the heart beating over the two words (Roman Duplex)", title, {11: 90, 5: 110}, text=" ".join(WORDS))
    s.dark(bar(145, 3.4), "end")


FIGURES = {"person", "people", "dancer", "couple", "runner", "stranger", "slump", "hands", "touch", "laugh", "dancefloor", "hand"}
TURNS = (160, 175, 150, 185)          # rotation speeds, taken in turn so no two pictures in a row turn alike
COINS = (160, 175, 150)               # coin-turn speeds, for figures and words
PAGE = 128                            # the slowest coin turn (about 0.6 radians a second): words turn away like a page


def steady(built: list[show.Cue]) -> None:
    """Two rules over the finished list. (1) Take the size pulse (cnf 5) off every frame replaced within a bar and a
    half: on the real laser a short-lived frame is caught mid-pulse, as a dot. (2) Nothing on the wall only wobbles:
    a frame whose sole motion is the barrel warp gets a real movement as well: a picture turns (a figure turns like a
    coin instead, upside down reads badly), and a frame with words on it (a line's word, a credit, the title) turns
    away slowly like a page, a quarter turn at most while it stands, so it reads all the time it is up (a sideways
    drift would wrap round the edge of the wall)."""
    turn = coin = 0
    for cue, nxt in zip(built, built[1:]):
        fast = 30 if bar(PEAK) <= cue.at < bar(JORJA[1]) else 0           # the peak turns faster
        if cue.kind != show.FRAME or not cue.cnf:
            continue
        cue.cnf = list(cue.cnf)
        if cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf[SIZE] = 0
        if cue.cnf[SIZE] or any(v >= 128 for v in cue.cnf[6:11]):
            continue
        if getattr(cue, "text", None):
            cue.cnf[8] = PAGE
        elif FIGURES & set(getattr(cue, "names", ()) or ()):
            cue.cnf[8], coin = COINS[coin % len(COINS)] + fast, coin + 1
        else:
            cue.cnf[6], turn = TURNS[turn % len(TURNS)] + fast, turn + 1
        cue.cnf[11] = cue.cnf[11] or 40
        cue.motion = show.motion_values({i: v for i, v in enumerate(cue.cnf) if v})[1]


SCORE = (_silence, lambda s: _hook(s, 0), _verse1, lambda s: _hook(s, 1), lambda s: _jorja(s, 0), _verse2, _peak,
         lambda s: _jorja(s, 1), _outro)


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
    rows_ = [f"  {'line':9} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:9} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(icons.sheet(arg or "previews/broken-hearts-icons.png", names=list(PICTURES)))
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
