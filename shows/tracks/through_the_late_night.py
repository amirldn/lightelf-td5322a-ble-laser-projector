"""through the late night - Travis Scott: a desert highway diner, from nine in the evening to sun-up, and the coyote who works the counter.

WHAT WAS MEASURED (music/through-the-late-night.mp3, 286.24 s)
  Grid       127.00 BPM (played as half time), bar 0 on 0.00 s, a bar 1.890 s. Snare, hat and 808 combs agree within 0.005 BPM; the 808
             lands within 10 ms of bars 16, 32, 56, 80, 112, 128 and 136, and the claps of bars 144-149 are still on the grid: it never slows.
  808        an open four-bar round (16-23, 32-39, 48-55, 80-87, 96-103, 136-143) and a busy eight-bar one (24-31, 40-45, 56-63, 72-79,
             88-93, 104-119, 128-135, 144-149): OPEN_BEAT and BUSY_BEAT below. The clap is on the third beat of every bar.
  No drums   0-15 (a clap joins at 8), 42-43, 46-47, 64-71, 94-95, 120-127. The bass synth's plucks keep time there: PLUCKS.
  Tricks     a chopped voice in bars 20, 68 and 124 (YIPS); a tape stop in bar 87; the last note is cut on bar 151.

  bars     heard                                          seen
  0-7      a hummed line over a bass synth                the highway, the ridge, a howl; the window says nine
  8-15     a clap, once a bar                             each clap strikes a letter of the diner's sign; the coyote trots in and sits; a riser
  16-39    DROP. the hook, then sixteen bars of refrain   by day asleep, by night dancing; the title, each time another way; midnight, two, three
  40-63    DROPS at 44 and 48. verse one, a list of       a picture for every line: a saucer, a malt, soup, pie, a pinball table, a pillow
           things; the beat stops at 42 and 46            fight. In the first hole the wall is dark but for the window: four
  64-71    the hook with no drums                         HAZE: a road made of beams, headlamps, sheets, a harp; the title; a riser
  72-87    DROP. the refrain; the tape stops at 87        rattlesnake, owl, armadillo, jackrabbit; the light sinks with the tape
  88-95    DROP. another voice, faster                    half sun and half moon, a pancake turned over, a head full of string, a dove
  96-119   DROPS at 96 and 112. verse two                 plates on a nose, a cloud, a cactus brushed, a hoop, a jukebox, a big rig; asleep
  120-127  the hook once more, no drums                   everybody at the counter, the window says five; the longest riser
  128-143  DROP. the refrain, the fullest                 PEAK, the only rainbow: everyone who came, a colour a limb
  144-150  the drums alone                                the sign goes out on the claps; the credit, the title, the window with the sun in it

LEAD    the coyote. It sleeps by day and is up all night. PARTNER: the cactus on the next stool.
MOTIF   the diner's window: the moon a step further across it each time, and the hour under it. The last time it is the sun.
COLOUR  cobalt outside, magenta inside, white for whoever is there. Green is only the cactus and yellow only the day, until the peak.
TYPE    Futural, leaning.
WORDS   the lines' words stay on the page. WORDS lets three plain ones out, matched by hash when the page is there; without it the show is whole.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("through-the-late-night")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("saguaro")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("saguaro")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("saguaro")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("saguaro")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {28: (3, 'b4c9e14061c2'), 41: (0, '5751e048eb6f'), 54: (2, 'a9f74d1ec36e')}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("saguaro")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {28: (3, 'b4c9e14061c2'), 41: (0, '5751e048eb6f'), 54: (2, 'a9f74d1ec36e')}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


TITLE = "through the late night"
ARTIST = "Travis Scott"
AUDIO = "music/through-the-late-night.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "through-the-late-night-lyrics.txt"
DURATION = 286.236

BPM = 127.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0
END = 151                                     # the last note is cut on this bar line; the file runs on for 0.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.76                               # at least this long in the dark before a drop
G = m.Grid(BPM)

SECTIONS = ((-1, "hum: the ridge"), (8, "hum: the sign"), (16, "hook 1"), (24, "refrain 1"), (32, "refrain 1: open beat"), (40, "verse 1"), (42, "verse 1: 4 AM, no beat"),
            (44, "verse 1: malt"), (48, "verse 1: soup and fizz"), (56, "no sleep"), (64, "hook 2: HAZE"), (72, "refrain 2"), (80, "refrain 2: open beat"), (88, "guest verse"),
            (94, "guest verse: no beat"), (96, "verse 2"), (112, "verse 2: the scene"), (120, "hook 3: the quiet hour"), (128, "refrain 3: RAINBOW"), (144, "lights out"))
DROPS = (16, 44, 48, 72, 88, 96, 112, 128)
PEAK, CALM = 128, 144                         # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("saguaro")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {6.25: ("prog:animation_a:22", 5), 36: ("prog:animation_a:38", 6), 82: ("prog:animation_a:20", 6)}      # bar: (a lizard / bats / a bird of prey, beats)
TOP, LOW = "THROUGH THE", "LATE NIGHT"
WORD = f"{TOP} {LOW}"
MAKER = "TRAVIS SCOTT"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

DUSK, NEON, CHROME = ("white", "blue", "purple"), ("purple", "white", "blue"), ("white", "purple", "blue")          # out on the road; inside; at the counter
SAGE, BOTH, DAY = ("green", "white", "purple"), ("white", "purple", "green"), ("yellow", "blue", "white")            # green is only ever the cactus, yellow only the day


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 3.0), (2, 0.0), (4, 0.0), (6, 0.0), (8, 0.0), (10, 0.0), (12, 0.0), (14, 0.0),
          (15, 2.4), (18, 0.4), (20, 0.5), (22, 0.5), (25, 0.4), (29, 0.4), (33, 0.4), (37, 0.4),
          (40, 0.9), (42, 0.9), (44, 0.4), (46, 0.9), (48, 0.1), (50, 0.0), (52, 0.0), (54, 0.0),
          (55, 3.9), (57, 2.7), (59, 3.3), (61, 3.0), (63, 1.9),
          (64, 0.4), (66, 0.4), (68, 0.5), (70, 0.5), (73, 0.4), (77, 0.4), (81, 0.4), (85, 0.4),
          (87, 3.4), (89, 2.6), (91, 0.3), (93, 0.4), (95, 1.6),
          (97, 1.9), (98, 1.8), (99, 1.6), (101, 2.7), (103, 2.3), (105, 1.9), (106, 1.9), (107, 1.8), (108, 1.4), (109, 1.9), (110, 2.9), (111, 3.6),
          (114, 2.9), (116, 0.1), (117, 0.1), (118, 0.1), (119, 0.0),
          (120, 0.4), (122, 0.4), (124, 0.5), (126, 0.5), (129, 0.4), (133, 0.4), (137, 0.4), (141, 0.4))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {28: (3, 'b4c9e14061c2'), 41: (0, '5751e048eb6f'), 54: (2, 'a9f74d1ec36e')}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the main thing, 1 its detail, 2 a third colour ----------

_arc, _all = icons.arc, icons.arrange


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _moon(x: float, y: float, r: float, n: int = 7) -> list:
    """A crescent, open to the left."""
    return _arc(x, y, r, r, 125, -125, n) + _arc(x - 0.42 * r, y, 0.78 * r, 0.82 * r, -78, 90, n - 2)


def _face(x: float = 0, y: float = 0, s: float = 1.0, mood: str = "", turn: float = 0, a: int = 0, b: int = 1) -> list:
    """The coyote's face, seen from the front: big ears, cheeks, a long muzzle. mood: "" awake, shut, wide, cross, shades."""
    out = [(a, [[-34, 32], [-62, 96], [-14, 54], [14, 54], [62, 96], [34, 32], [56, -4], [24, -26], [13, -64], [-13, -64], [-24, -26], [-56, -4], [-34, 32]]),
           (b, [[-10, -50], [10, -50], [0, -62], [-10, -50]])]
    if mood == "shut":
        out += [(b, [[q * 32, 6], [q * 21, -2], [q * 10, 6]]) for q in (-1, 1)]
    elif mood == "wide":
        out += [(b, _arc(q * 20, 6, 9, 11, 0, 360, 5)) for q in (-1, 1)]
    elif mood == "cross":
        out += [(b, [[q * 34, 18], [q * 10, 4]]) for q in (-1, 1)]
    elif mood == "shades":
        out += [(b, [[-40, 14], [40, 14], [32, -8], [10, -6], [0, 12], [-10, -6], [-32, -8], [-40, 14]])]
    else:
        out += [(b, [[q * 21, 14], [q * 19, -2]]) for q in (-1, 1)]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _cac(x: float = 0, y: float = 0, s: float = 1.0, pose: int = 0, a: int = 0, b: int = 1, turn: float = 0) -> list:
    """A saguaro with a face: arms 0 one low one high, 1 the other way about, 2 both up, 3 both down."""
    lo, ro = ((34, 62), (62, 34), (66, 66), (-34, -34))[pose % 4]
    left = [[-18, -6], [-46, -6], [-58, 8], [-58, lo], [-42, lo], [-42, 14], [-18, 14]] if lo > 0 else [[-18, 2], [-46, 2], [-46, lo], [-60, lo], [-60, 20], [-18, 20]]
    right = [[18, 20], [42, 20], [42, ro], [58, ro], [58, 12], [46, 0], [18, 0]] if ro > 0 else [[18, 20], [60, 20], [60, ro], [46, ro], [46, 2], [18, 2]]
    out = [(a, [[-18, -92], *left, [-18, 66], [-10, 84], [10, 84], [18, 66], *right, [18, -92]]), (b, [[-8, 52], [-8, 42]]), (b, [[8, 52], [8, 42]]), (b, [[-9, 30], [0, 24], [9, 30]])]
    return _all(out, scale=s, turn=turn, dx=x, dy=y)


def _howl(k: int = 0) -> list:
    """A coyote sitting on a ridge, muzzle to the moon: 0 drawing breath, 1 the howl, 2 the howl going further."""
    k %= 3
    head = [[34, 98], [18, 58], [48, 84], [34, 36]] if k else [[60, 74], [32, 52], [56, 54], [34, 34]]
    body = [*head, [32, -4], [40, -78], [54, -84], [24, -84], [18, -34], [6, -52], [14, -84], [-46, -84], [-60, -54], [-44, 0], [-16, 40], [-30, 78], [2, 72], head[0]]
    out = [(0, [[x - 14, y] for x, y in body]), (0, [[-70, -64], [-98, -58], [-94, -30], [-82, -48], [-72, -46]]), (1, [[-104, -90], [-30, -84], [40, -90], [104, -84]])]
    out += [(2, _moon(74, 62, 24))] if not k else [(2, _arc(16, 88, r, r, 20, 74, 3)) for r in ((40, 60) if k == 1 else (36, 56, 76))] + [(2, _moon(84, -4, 20, 6))]
    return _all(out, scale=0.84, dy=-16)


def _road(k: int = 0) -> list:
    """The highway going to the horizon at night, poles beside it: 0 empty, 1 a sign far off with its light on."""
    k %= 2
    out = [(0, [[-86, -96], [-6, 4]]), (0, [[86, -96], [6, 4]]), (1, [[-104, 4], [-62, 4], [-52, 26], [-30, 26], [-22, 4], [104, 4]])]
    out += [(2, [[0, a], [0, b]]) for a, b in (((-90, -62), (-48, -28), (-20, -8)) if k else ((-76, -50), (-38, -20), (-12, -4)))]
    for x, h, b in ((-92, 84, -40), (-50, 46, -14), (-26, 24, -2)):
        out += [(1, [[x, b], [x, h]]), (1, [[x - 9 * h / 60, h - 8], [x + 9 * h / 60, h - 8]])]
    return out + ([(2, _rect(17, 9, 50, 50)), (2, [[50, 41], [50, 4]]), (2, _ray(50, 50, 40, 26, 38)), (2, _ray(50, 50, 140, 26, 38))] if k else [(2, _moon(48, 62, 22))])


def _trot(k: int = 0) -> list:
    """The coyote trotting along, side on: two strides."""
    k %= 2
    body = [[94, 24], [62, 44], [54, 76], [38, 46], [6, 24], [-50, 22], [-66, 4], [-54, -18], [-10, -14], [28, -20], [44, 4], [66, 12], [94, 24]]
    legs = ((((-54, -18), (-74, -46), (-90, -76)), ((-42, -16), (-32, -48), (-46, -80)), ((24, -20), (46, -48), (62, -78)), ((14, -18), (4, -50), (16, -80))) if not k else
            (((-54, -18), (-58, -48), (-40, -80)), ((-42, -16), (-52, -46), (-78, -70)), ((24, -20), (18, -50), (0, -78)), ((14, -18), (40, -44), (30, -74))))
    tail = [[-64, 12], [-92, (0, 26)[k]], [-104, (-24, 40)[k]], [-82, (-16, 8)[k]], [-64, 0]]
    return [(0, body), (0, tail), *[(0, [list(p) for p in leg]) for leg in legs], (1, [[56, 30], [62, 28]]), (1, [[(-100, -88)[k], -90], [96, -90]]), (2, [[34, 40], [48, 8], [26, 6], [34, 40]])]


def _stool(k: int = 0) -> list:
    """A chrome stool with a neon ring round its seat: 0 still, 1 a third of a turn on, whirling, 2 the coyote's on it."""
    k %= 3
    y = -14 if k == 2 else 40
    out = [(0, _arc(0, y, 58, 15, 0, 360, 11)), (0, [[-58, y], [-54, y - 22], [0, y - 38], [54, y - 22], [58, y]]), (1, [[-7, y - 38], [-7, -74], [7, -74], [7, y - 38]]), (1, _arc(0, -80, 46, 11, 0, 360, 8))]
    if k == 2:
        return out + [(2, _arc(0, 2, 24, 40, 200, -20, 5))] + _face(0, 58, 0.5, a=2)
    return out + [(2, [[x, y - 14], [x + 9, y - 28]]) for x in ((-34, -4, 26) if not k else (-46, -18, 12, 38))] + \
        ([(2, _arc(0, y + 14, r, r * 0.26, a, a + 110, 4)) for r, a in ((84, 10), (84, 190))] if k else [(2, _ray(0, y, d, 66, 84)) for d in (40, 90, 140)])


def _doze(k: int = 0) -> list:
    """The coyote curled up asleep: 0 breathing in, the sun up, 1 breathing out, and a z on its way."""
    k %= 2
    h = (30, 38)[k]
    out = _face(-46, -36, 0.56, "shut", -12) + [(0, [[-26, -4], [6, h - 10], [48, h - 14], [84, -16], [94, -54], [74, -76], [-20, -78], [-34, -66]]), (0, [[88, -66], [40, -58], [8, -66]])]
    if k:
        return out + [(2, [[x, y + r], [x + r, y + r], [x, y], [x + r, y]]) for x, y, r in ((-14, 32, 16), (10, 56, 22), (42, 82, 26))]
    return out + [(2, _arc(52, 66, 18, 18, 0, 360, 8))] + [(2, _ray(52, 66, d, 26, 38)) for d in range(0, 360, 60)]


def _bop(k: int = 0, x: float = 0, y: float = 0, s: float = 1.0, mood: str = "") -> list:
    """The coyote dancing on its hind legs: one arm up, the other, a jump with both, a kick."""
    k %= 4
    up = (0, 0, 10, 4)[k]
    arms = (([-16, 8], [-42, 20], [-52, 56]), ([16, 8], [44, -4], [40, -34])), (([-16, 8], [-44, -4], [-40, -34]), ([16, 8], [42, 20], [52, 56])), \
        (([-16, 8], [-46, 24], [-58, 62]), ([16, 8], [46, 24], [58, 62])), (([-16, 8], [-48, 6], [-74, 22]), ([16, 8], [46, 16], [70, 2]))
    legs = (([-14, -32], [-30, -58], [-20, -92]), ([14, -32], [34, -56], [46, -90])), (([-14, -32], [-34, -56], [-46, -90]), ([14, -32], [30, -58], [20, -92])), \
        (([-14, -32], [-48, -46], [-34, -78]), ([14, -32], [48, -46], [34, -78])), (([-14, -32], [-20, -62], [-14, -92]), ([14, -32], [50, -34], [86, -18]))
    lean = (8, -8, 0, 10)[k]
    out = [(0, [[-16, 14], [-20, -32], [20, -32], [16, 14]])] + [(0, [list(p) for p in limb]) for limb in (*arms[k], *legs[k])] + [(0, [[-18, -28], [-46, -34], [-66, (-10, -58, -8, -44)[k]], [-40, -20]])]
    return _all(out + _face(0, 48, 0.52, mood or ("", "", "wide", "shut")[k], lean), scale=s, dx=x, dy=y + up)


def _sway(k: int = 0) -> list:
    """The neon cactus dancing in its pot: four poses, notes in the air on the last two."""
    k %= 4
    out = _cac(0, 14, 0.9, k, turn=(8, -8, 0, 0)[k]) + [(2, [[-34, -68], [34, -68], [26, -100], [-26, -100], [-34, -68]])]
    if k == 2:
        return out + [(2, _ray(0, 30, d, 76, 90)) for d in (45, 90, 135, 0, 180)]
    if k == 3:
        return out + [(2, [[q * 84, 30], [q * 84, 70], [q * 84 + 16, 62]]) for q in (-1, 1)] + [(2, _arc(q * 84 - 7, 28, 8, 6, 0, 360, 5)) for q in (-1, 1)]
    return out


def _pair(k: int = 0) -> list:
    """The coyote and the cactus dancing together: apart, then arm in arm."""
    k %= 2
    if not k:
        return _bop(0, -48, -4, 0.8) + _cac(56, -8, 0.82, 1, 2, 1)
    return _bop(1, -34, 0, 0.84, "shut") + _cac(42, -4, 0.84, 0, 2, 1, -10)


def _bell(k: int = 0) -> list:
    """The bell on the counter, for service: waiting, then rung."""
    out = [(0, _arc(0, -44, 72, 82, 180, 0, 10)), (0, [[-72, -44], [72, -44]]), (1, [[-88, -48], [-88, -68], [88, -68], [88, -48], [-88, -48]])]
    if k % 2:
        return out + [(1, [[-7, 38], [-7, 46], [7, 46], [7, 38]]), (1, _arc(0, 52, 15, 6, 0, 360, 7))] + [(2, _arc(0, -20, r, r, a, a + 34, 3)) for r in (92, 114) for a in (28, 118)] + [(2, _ray(0, 52, d, 24, 42)) for d in (60, 90, 120)]
    return out + [(1, [[-7, 38], [-7, 62], [7, 62], [7, 38]]), (1, _arc(0, 69, 17, 7, 0, 360, 7)), (2, _arc(0, -44, 52, 60, 150, 105, 4))]


def _saucer(k: int = 0) -> list:
    """A flying saucer over the desert: 0 its beam finds the coyote, 1 up it goes."""
    k %= 2
    out = [(2, _arc(0, 58, 72, 17, 0, 360, 12)), (2, _arc(0, 64, 34, 32, 175, 5, 6)), *[(1, [[x, 54], [x + 9, 54]]) for x in (-44, -4, 34)], (1, [[-40, 40], [-74, -92]]), (1, [[40, 40], [74, -92]])]
    if k:
        return out + _face(0, -8, 0.4, "awake", 14) + [(0, [[-8, -34], [-30, -40], [-36, -22]]), (0, [[8, -34], [28, -46], [38, -30]]), (0, [[-8, -34], [-4, -56], [-18, -70]]), (0, [[8, -34], [12, -58], [2, -74]])]
    return out + _face(0, -56, 0.42, "wide") + [(1, [[-104, -92], [104, -92]])]


def _roadhouse(k: int = 0) -> list:
    """The diner from the road: a long low box with a rounded roof and three windows; then the lights are on."""
    out = [(0, [[-94, -60], [-94, 10], [-82, 28], [82, 28], [94, 10], [94, -60], [-94, -60]]), (1, [[-94, -2], [94, -2]]), (0, [[-12, -60], [-12, -12], [12, -12], [12, -60]]),
           *[(2, _rect(24, 14, x, -26)) for x in (-54, 54)], (2, [[-60, 28], [-60, 74], [36, 74], [54, 60], [36, 46], [-60, 46]]), (1, [[-104, -74], [104, -74]])]
    return out + ([(2, _ray(x, y, d, 8, 26)) for x, y, d in ((-70, 74, 120), (-20, 80, 90), (36, 80, 60))] + [(1, [[x, -40], [x, -12]]) for x in (-54, 54)] if k % 2 else [(1, _moon(82, 68, 16, 6))])


def _malt(k: int = 0) -> list:
    """A tall malt with a straw and a swirl on top; on the second step it is half gone, two straws."""
    k %= 2
    out = [(0, [[-40, 34], [-24, -66], [24, -66], [40, 34], [-40, 34]]), (0, [[-8, -66], [-8, -78], [-34, -92], [34, -92], [8, -78], [8, -66]]), (1, [[(14, 10)[k], 34], [36, 98], [54, 92]])]
    if k:
        return out + [(1, [[-10, 34], [-36, 98], [-54, 92]]), (2, [[-33, -14], [-12, -6], [12, -20], [33, -12]]), (2, _arc(-8, -38, 6, 6, 0, 360, 5)), (2, _arc(10, -46, 5, 5, 0, 360, 5))]
    return out + [(2, [[-44, 34], [-52, 48], [-30, 60], [-34, 74], [-8, 84], [2, 72], [26, 62], [24, 50], [46, 44], [40, 34]]), (2, _arc(-10, 92, 8, 8, 0, 360, 6)), (1, [[-26, 14], [-14, -48]]), (1, [[4, 14], [4, -48]])]


def _waiter(k: int = 0) -> list:
    """The coyote running the place: a tray held high, both strides."""
    k %= 2
    legs = ([[-10, -34], [-34, -50], [-60, -44]], [[10, -34], [32, -56], [26, -88], [40, -88]]) if not k else ([[-10, -34], [-20, -62], [-44, -84]], [[10, -34], [42, -40], [52, -72], [66, -70]])
    return _face(0, 38, 0.5, "", -8) + [(0, [[-14, 6], [-18, -34], [18, -34], [14, 6]]), (0, [[14, 2], [44, 6], [58, 40]]), (0, [[-14, 2], [-40, -10], [-30, -26]]), *[(0, leg) for leg in legs],
                                        (2, [[24, 44], [94, 44]]), (2, [[34, 46], [38, 72], [54, 72], [58, 46]]), (2, [[66, 46], [70, 62], [84, 62], [88, 46]]), (1, [[(-94, -84)[k], 10], [-58, 10]]), (1, [[(-80, -98)[k], -16], [-52, -16]])]


def _hunch(k: int = 0) -> list:
    """The coyote thinking, a cloud over its head; then the cloud goes pop."""
    k %= 2
    out = _face(-24, -34, 0.8, ("cross", "wide")[k])
    if k:
        return out + [(2, _ray(46, 60, d, 16, (46, 34)[i % 2])) for i, d in enumerate(range(0, 360, 36))]
    cloud = _arc(46, 50, 16, 15, 200, 340, 3) + _arc(74, 62, 15, 16, 280, 440, 3) + _arc(50, 80, 20, 14, 30, 150, 3) + _arc(22, 64, 15, 15, 100, 250, 3)
    return out + [(2, cloud), (2, _arc(18, 34, 5, 5, 0, 360, 4)), (1, [[36, 72], [40, 78], [52, 76], [52, 68], [46, 62], [46, 58]])]


def _portable(k: int = 0) -> list:
    """A record player in its own little case, lid up: the arm on the edge, then half way in."""
    k %= 2
    out = [(0, [[-84, -70], [-84, -20], [84, -20], [84, -70], [-84, -70]]), (0, [[-84, -20], [-66, 84], [66, 84], [84, -20]]), (1, _arc(-14, 2, 54, 15, 0, 360, 11)), (1, _arc(-14, 2, 16, 5, 0, 360, 6)),
           (2, [[62, 14], [(34, 14)[k], (26, 10)[k]], [(24, 2)[k], (4, 4)[k]]]), (2, _arc(56, -46, 10, 10, 0, 360, 6)), (2, [[-70, -46], [10, -46]])]
    return out + [(2, [[x, y - 14], [x, y + 8], [x + 12, y + 2]]) for x, y in (((-26, 56), (14, 62)) if k else ((-6, 50),))]


def _soup(k: int = 0) -> list:
    """A bowl of alphabet soup, letters floating up out of it; then more of them."""
    k %= 2
    out = [(0, _arc(0, -20, 84, 17, 0, 360, 12)), (0, _arc(0, -20, 84, 66, 180, 360, 9)), (0, [[-26, -84], [26, -84]])]
    letter = {"A": [[[-10, -12], [0, 12], [10, -12]], [[-6, -3], [6, -3]]], "Z": [[[-9, 12], [9, 12], [-9, -12], [9, -12]]], "K": [[[-8, -12], [-8, 12]], [[9, 12], [-8, 0], [9, -12]]],
              "M": [[[-11, -12], [-9, 12], [0, -4], [9, 12], [11, -12]]], "X": [[[-9, -12], [9, 12]], [[-9, 12], [9, -12]]], "T": [[[-10, 12], [10, 12]], [[0, 12], [0, -12]]], "N": [[[-9, -12], [-9, 12], [9, -12], [9, 12]]]}
    afloat = (("A", -52, 18, 12, 1), ("Z", -12, 36, -14, 2), ("K", 32, 14, 10, 1), ("M", 60, 50, -18, 2)) if not k else \
        (("X", -62, 24, -16, 1), ("N", -30, 52, 12, 2), ("T", 4, 26, -8, 1), ("A", 40, 56, 16, 2), ("Z", 66, 22, -12, 1), ("M", -6, 84, 6, 2))
    for ch, x, y, turn, role in afloat:
        out += _all([(role, st) for st in letter[ch]], scale=1.15, turn=turn, dx=x, dy=y)
    return out


def _menu(k: int = 0) -> list:
    """The menu board: far too many letters on it; then they start to fall off."""
    k %= 2
    out = [(0, _rect(92, 60, 0, 28)), (0, [[-70, 88], [-70, 100]]), (0, [[70, 88], [70, 100]])]
    tops = [(x, y) for y in (62, 30) for x in (-70, -42, -14, 14, 42, 70)]
    fall = {2: (0, -52, 24), 5: (2, -34, -20), 7: (-4, -52, 14), 9: (4, -90, -30), 10: (0, -66, 40)} if k else {}
    for i, (x, y) in enumerate(tops):
        dx, dy, t = fall.get(i, (0, 0, 0))
        shape = ([[-8, -9], [-8, 9], [8, -9], [8, 9]], [[-8, 9], [8, 9], [-8, -9], [8, -9]], [[8, 9], [-8, 9], [-8, -9], [8, -9]])[i % 3]
        out += _all([((1, 2)[i in fall], shape)], turn=t, dx=x + dx, dy=y + dy)
    return out


def _fizz(k: int = 0) -> list:
    """A tumbler of something fizzy: bubbles; then it froths right over."""
    k %= 2
    out = [(0, [[-46, 40], [-34, -88], [34, -88], [46, 40]]), (2, [[42, 92], [6, -70]]), (2, [[42, 92], [64, 96]])]
    if not k:
        return out + [(1, [[-44, 18], [-20, 24], [0, 16], [22, 24], [44, 18]])] + [(1, _arc(x, y, r, r, 0, 360, 5)) for x, y, r in ((-20, -62, 7), (-16, -26, 6), (22, -52, 6), (26, -12, 7), (-24, 48, 6), (-2, 66, 8))]
    froth = _arc(-52, 34, 14, 14, 300, 120, 3) + _arc(-30, 56, 18, 14, 180, 40, 3) + _arc(4, 62, 20, 16, 160, 20, 3) + _arc(38, 50, 18, 15, 120, -40, 3) + [[54, 26], [50, 0]]
    return out + [(1, froth), (1, [[-58, 28], [-60, -22], [-52, -34], [-50, 18]])] + [(1, _arc(x, y, 7, 7, 0, 360, 5)) for x, y in ((-72, 72), (-8, 92), (82, 54), (-18, -50), (16, -30))]


def _pie(k: int = 0) -> list:
    """A slice of cherry pie, steam coming off; then a forkful gone."""
    k %= 2
    tip = -84 if not k else -46
    out = [(0, [[tip, 6], [66, 38], [84, 12], [tip, 6]] if not k else [[tip, 12], [66, 38], [84, 12], [tip + 6, 2], [tip - 6, 8], [tip, 12]]), (0, [[tip, (6, 2)[k]], [tip + 4, -34], [84, -30], [84, 12]]), (2, [[tip + 6, -10], [-20, -14], [16, -8], [50, -12], [82, -6]]),
           (1, _arc(0, -44, 100, 14, 180, 360, 8)), *[(2, _arc(x, -22, 7, 7, 0, 360, 5)) for x in (-14, 24, 58)]]
    if k:
        return out + [(1, [[-60, 84], [-70, 52], [-62, 40], [-52, 52], [-60, 84]]), (1, [[-62, 40], [-70, 8]])]
    return out + [(1, [[x, 50], [x + 8, 64], [x - 4, 78], [x + 4, 92]]) for x in (-14, 18, 50)]


def _placed(k: int = 0) -> list:
    """A place laid just so: plate, knife, fork; then a tick on the plate."""
    out = [(0, _arc(0, 0, 54, 54, 0, 360, 14)), (1, [[-84, -72], [-84, 20]]), (1, [[-96, 70], [-96, 34], [-84, 20], [-72, 34], [-72, 70]]), (1, [[-84, 68], [-84, 34]]), (1, [[84, -72], [84, 72], [72, 48], [74, 4], [84, 0]])]
    return out + ([(2, [[-26, 2], [-8, -20], [30, 26]])] if k % 2 else [(0, _arc(0, 0, 36, 36, 0, 360, 12)), (2, _ray(0, 0, 62, 62, 84)), (2, _ray(0, 0, 118, 62, 84))])


def _bedded(k: int = 0) -> list:
    """A motel bed that nobody has slept in, the moon at the window; then a coyote's tail going out of that window."""
    k %= 2
    out = [(0, [[-92, -84], [-92, 10]]), (0, [[-92, -30], [80, -30], [92, -40], [92, -84]]), (0, [[-92, -56], [92, -56]]), (1, [[-84, -28], [-84, -10], [-46, -10], [-42, -28]]), (2, _rect(36, 34, 36, 48))]
    if not k:
        return out + [(2, _moon(40, 48, 20)), (1, [[-30, -30], [-20, -44], [0, -30]])]
    return out + [(1, [[-40, -30], [-26, -14], [-8, -26], [14, -16], [30, -30]]), (0, [[22, 14], [28, 40], [10, 58], [-14, 54], [-4, 40], [12, 42], [10, 14]]), (0, [[52, 14], [58, 38], [72, 44]]), (2, [[36, 14], [36, 82]]), (1, [[-14, 78], [-24, 88]]), (1, [[-20, 66], [-34, 70]])]


def _flipper(k: int = 0) -> list:
    """A pinball table: the ball coming down, then flipped back up off a bumper."""
    k %= 2
    out = [(0, [[-70, -94], [-70, 60], [-44, 92], [44, 92], [70, 60], [70, -94]]), *[(1, _arc(x, y, r, r, 0, 360, 7)) for x, y, r in ((-28, 46, 15), (28, 46, 15), (0, 12, 15))]]
    lift = (-86, -52)[k]
    out += [(2, [[q * 58, -60], [q * 14, lift], [q * 56, -70], [q * 58, -60]]) for q in (-1, 1)]
    if k:
        return out + [(0, _arc(50, 80, 7, 7, 0, 360, 5)), (0, [[22, -36], [46, 62]])] + [(2, _ray(28, 46, d, 20, 34)) for d in (20, 80, 140, 200, 320)]
    return out + [(0, _arc(-24, -44, 7, 7, 0, 360, 5)), (0, [[-30, -28], [-44, 8]])]


def _dayup(k: int = 0) -> list:
    """The sun coming up between two mesas: a brow of it, then all of it."""
    k %= 2
    y = (-28, 14)[k]
    r = 40
    out = [(1, [[-104, -48], [-84, -48], [-74, 10], [-46, 10], [-40, -48], [40, -48], [46, -10], [80, -10], [86, -48], [104, -48]]), (1, [[-104, -72], [104, -72]])]
    disc = _arc(0, y, r, r, 210, -30, 9) if not k else _arc(0, y, r, r, 0, 360, 14)
    return [(0, disc)] + [(0, _ray(0, y, d, r + 10, r + (24, 38)[k])) for d in ((30, 60, 90, 120, 150) if not k else (0, 36, 72, 108, 144, 180, 216, 324))] + out


def _feathers(k: int = 0) -> list:
    """A pillow fight: the coyote swings at the cactus; feathers everywhere."""
    k %= 2
    out = _face((-52, -46)[k], (10, 18)[k], 0.5, ("cross", "")[k], (-10, 12)[k]) + _cac(60, -14, 0.72, (0, 2)[k], 2, 1)
    if not k:
        return out + [(1, [[-22, 58], [-26, 92], [22, 98], [28, 62], [-22, 58]]), (0, [[-46, -24], [-52, -62], [-28, -62], [-34, -24]])]
    fly = [(-8, 70, 30), (22, 88, -30), (-84, 74, 60), (-12, -52, -40), (92, 74, 20), (-88, -50, 40)]
    return out + [(1, _all([(0, [[-14, 0], [0, 7], [14, 0]])], turn=t, dx=x, dy=y)[0][1]) for x, y, t in fly]


def _cards(k: int = 0) -> list:
    """A hand of cards at the counter; then it is laid down: four moons."""
    k %= 2
    out = []
    for i, (t, x) in enumerate((((26, -46), (9, -16), (-9, 16), (-26, 46))) if not k else ((0, -72), (0, -24), (0, 24), (0, 72))):
        card = [(0, _rect(21, 34)), (2 if i % 2 else 1, _moon(4, 0, 13, 5) if k else [[0, 14], [11, 0], [0, -14], [-11, 0], [0, 14]])]
        out += _all(card, turn=t, dx=x, dy=(10 - abs(x) * 0.25) if not k else (6, -6)[i % 2], scale=1.15 if not k else 1.0)
    return out + ([(1, [[-60, -66], [60, -66]])] if not k else [(1, [[-100, -62], [100, -62]])])


def _again(k: int = 0) -> list:
    """A road sign: turn round and go back to the start."""
    k %= 2
    s = (1, -1)[k]
    out = [(0, [[0, 96], [72, 24], [0, -48], [-72, 24], [0, 96]]), (1, [[-6, -44], [-6, -98]]), (1, [[6, -44], [6, -98]])]
    return out + [(2, [[s * 22, -4], [s * 22, 32]] + [[s * p[0], p[1]] for p in _arc(0, 32, 22, 22, 0, 180, 6)] + [[-s * 22, 6]]), (2, [[-s * 34, 18], [-s * 22, 2], [-s * 10, 18]])]


def _twohalves(k: int = 0) -> list:
    """Half sun, half moon, on one disc; then the other way up."""
    k %= 2
    out = [(0, _arc(0, 0, 50, 50, 90, 270, 9)), (2, _arc(0, 0, 50, 50, 90, -90, 9)), (1, [[0, 74], [0, -74]]), (0, [[-28, 14], [-20, 6], [-12, 14]]), (2, [[12, 8], [20, 14], [28, 8]]), (1, [[-16, -20], [0, -28], [16, -20]])]
    out += [(0, _ray(0, 0, d, 60, (92, 78)[i % 2])) for i, d in enumerate((110, 135, 160, 185, 210, 235))] + [(2, [[x, y + 9], [x, y - 9]]) for x, y in ((70, 40), (84, -10), (62, -52))] + [(2, [[x - 9, y], [x + 9, y]]) for x, y in ((70, 40), (84, -10), (62, -52))]
    return _all(out, turn=(0, 180)[k])


def _pancake(k: int = 0) -> list:
    """A pancake in the pan, thrown up; then turning over, high up."""
    k %= 2
    pan = [(0, _arc(-14, -52, 58, 15, 0, 360, 11)), (0, [[-72, -52], [-58, -76], [30, -76], [44, -52]]), (0, [[42, -58], [100, -36], [102, -46], [40, -68]])]
    cake = _all([(2, _arc(0, 0, 48, (14, 20)[k], 0, 360, 11)), (2, [[-48, 0], [-44, -13], [0, -24], [44, -13], [48, 0]])], turn=(-16, 160)[k], dx=-14, dy=(14, 52)[k])
    return pan + cake + [(1, [[x, y], [x, y + 26]]) for x, y in (((-52, -26), (-14, -30), (24, -26)) if not k else ((-56, -20), (-30, -12), (2, -12), (28, -20)))] + ([(1, _arc(-14, 52, 72, 40, a, a + 50, 3)) for a in (20, 200)] if k else [])


def _knots(k: int = 0) -> list:
    """The coyote with a head full of string, then a longer tangle."""
    k %= 2
    tangle = [[70 * math.sin(1.9 * t + k) * (0.75 + 0.2 * math.cos(3 * t)), 60 + 34 * math.sin(2.7 * t + 0.6 + k)] for t in (0.5 * i for i in range(20 + 5 * k))]
    return _face(0, -42, 0.76, "cross") + [(2, tangle)] + [(1, _ray(0, -42, d, 74, 90)) for d in (195, 215, 325, 345)]


def _dove(k: int = 0) -> list:
    """A white dove with a sprig, over a quiet mesa: wings up, wings down."""
    k %= 2
    wing = [[-8, 18], [-40, 84], [16, 62], [30, 20]] if not k else [[-8, 14], [-50, -34], [6, -30], [30, 8]]
    body = [[84, 24], [70, 36], [52, 34], [34, 20], [-8, 18], [-54, 14], [-88, 30], [-78, 4], [-40, -8], [10, -12], [46, 4], [60, 20], [84, 24]]
    return [(0, body), (0, wing), (1, [[66, 28], [68, 28]]), (2, [[82, 22], [92, 4]]), (2, [[88, 12], [100, 14]]), (2, [[90, 6], [78, -2]]), (1, [[-104, -72], [-70, -72], [-60, -52], [-24, -52], [-14, -72], [104, -72]])]


def _lasso(k: int = 0) -> list:
    """A lasso over the coyote's ears; then the rope has snapped, and it is off."""
    k %= 2
    if not k:
        return _face(-18, -30, 0.82, "cross") + [(2, _arc(-18, 24, 62, 17, 0, 360, 12)), (2, [[44, 24], [72, 44], [100, 92]]), (2, _arc(-18, 24, 62, 17, 200, 340, 5))]
    return _face(-26, -14, 0.82, "wide", 10) + [(2, [[30, 60], [50, 44], [56, 58], [70, 40]]), (2, [[82, 52], [90, 72], [104, 96]]), (2, _ray(76, 48, -30, 10, 26)), (2, _ray(76, 48, 100, 10, 26)), (2, _ray(76, 48, 230, 10, 26)),
                                                (1, [[-104, -84], [-60, -84]]), (1, [[-96, -66], [-72, -66]])]


def _pack(k: int = 0) -> list:
    """Three of them jumping: the coyote and two cactuses, out of step, then all in the air."""
    k %= 2
    out = _bop((3, 2)[k], 0, (-12, 14)[k], 0.82, "shut" if not k else "awake") + [(1, [[-104, -96], [104, -96]])]
    for q, up in ((-1, k == 0), (1, k == 1)):          # two small cactuses, a line an arm
        x, y = q * 74, (-46, -22)[up]
        out += [(2, [[x - 9, y - 44], [x - 9, y + 36], [x - 4, y + 44], [x + 4, y + 44], [x + 9, y + 36], [x + 9, y - 44]])] + [(2, [[x + j * 9, y], [x + j * 26, y], [x + j * 26, y + (34, 20)[(j > 0) == up]]]) for j in (-1, 1)]
    return out


def _porch(k: int = 0) -> list:
    """A door ajar with the light on, and a coyote looking round it; then wide open."""
    k %= 2
    out = [(0, [[-46, -88], [-46, 78], [46, 78], [46, -88]]), (2, _arc(0, 92, 12, 9, 180, 0, 4)), (1, [[-104, -88], [104, -88]])]
    if not k:
        return out + [(0, [[-46, 78], [10, 62], [10, -98], [-46, -88]]), (0, _arc(0, -14, 5, 5, 0, 360, 5))] + _face(34, 6, 0.42, "", -14, 2, 1)
    return out + [(0, [[-46, 78], [-88, 60], [-88, -104], [-46, -88]])] + _all(_bop(0), scale=0.72, dy=-22) + [(2, [[46, -88], [84, -100]])]


def _steady(k: int = 0) -> list:
    """The coyote with a tower of plates on its nose: leaning; then dead straight, on one leg."""
    k %= 2
    out = _all(_face(0, 0, 0.6, "wide"), dy=-30)
    plates = [(2, [[-w, y], [w, y], [w * 0.6, y - 9], [-w * 0.6, y - 9], [-w, y]]) for w, y in ((40, 58), (34, 72), (38, 86), (28, 100))]
    if not k:
        plates = [(r, [[p[0] + (p[1] - 40) * 0.32 + (0, 6, -4, 8)[i], p[1]] for p in st]) for i, (r, st) in enumerate(plates)]
        return out + plates + [(1, [[0, 30], [0, 46]]), (0, [[-20, -66], [-56, -40], [-84, -62]]), (0, [[20, -66], [60, -58], [84, -26]])]
    return out + plates + [(1, [[0, 30], [0, 48]]), (0, [[-18, -66], [-58, -62], [-94, -62]]), (0, [[18, -66], [58, -62], [94, -62]]), (0, [[0, -66], [0, -100]]), (1, [[-74, 60], [-74, 96]]), (1, [[74, 60], [74, 96]])]


def _blessed(k: int = 0) -> list:
    """A cloud opens and a shaft of light comes down on the coyote; then it takes a bow in it."""
    k %= 2
    cloud = _arc(-46, 66, 20, 18, 270, 90, 4) + _arc(-14, 82, 24, 18, 160, 30, 4) + _arc(30, 76, 24, 18, 110, -40, 4) + [[40, 54], [-46, 48]]
    out = [(1, cloud), (2, [[-24, 44], [-66, -92]]), (2, [[24, 44], [66, -92]])]
    if not k:
        return out + _face(0, -40, 0.62, "wide") + [(2, [[0, 38], [0, 24]])]
    return out + _all(_bop(2, mood="shut"), scale=0.64, dy=-42)


def _seasoned(k: int = 0) -> list:
    """A salad and a salt cellar held over it; then it snows."""
    k %= 2
    out = [(0, _arc(-10, -26, 74, 62, 180, 360, 9)), (0, [[-84, -26], [64, -26]]), (2, _arc(-50, -26, 24, 26, 180, 20, 4) + _arc(-8, -20, 24, 34, 160, 20, 4) + _arc(36, -26, 24, 26, 160, 0, 4)), (0, [[-34, -88], [14, -88]])]
    cellar = _all([(1, [[-16, -20], [-12, 26], [12, 26], [16, -20], [-16, -20]]), (1, _arc(0, 26, 12, 11, 180, 0, 4)), (1, [[-15, -6], [15, -6]])], turn=(80, 128)[k], dx=(56, 44)[k], dy=(58, 62)[k])
    grains = ((8, 40), (-8, 22)) if not k else ((14, 40), (0, 52), (-10, 28), (22, 18), (4, 16), (-28, 44))
    return out + cellar + [(1, [[x, y], [x + 3, y - 7]]) for x, y in grains]


def _plaster(k: int = 0) -> list:
    """A heart with a weight on a chain; then the weight is off, and there is a plaster across it."""
    k %= 2
    hrt = [[0, -52], [-62, 8], [-72, 40], [-48, 70], [-18, 66], [0, 44], [18, 66], [48, 70], [72, 40], [62, 8], [0, -52]]
    if not k:
        return [(0, [[p[0] * 0.8, p[1] * 0.8 + 32] for p in hrt]), (1, [[0, -10], [-6, -22], [6, -34], [0, -46]]), (1, _arc(0, -74, 26, 26, 0, 360, 10)), (1, [[-10, -74], [10, -74]]), (1, [[-22, 40], [-6, 30]]), (1, [[22, 40], [6, 30]])]
    strip = _all([(1, [[-46, -11], [46, -11], [54, 0], [46, 11], [-46, 11], [-54, 0], [-46, -11]]), (1, [[-14, 11], [-14, -11]]), (1, [[14, 11], [14, -11]])], turn=28, dx=0, dy=12)
    return [(0, hrt)] + strip + [(2, _ray(0, 10, d, 84, 102)) for d in (20, 60, 120, 160, 230, 310)]


def _palace(k: int = 0) -> list:
    """A palace on a mesa, its gate shut; then open, the flags the other way."""
    k %= 2
    f = (1, -1)[k]
    wall = [[-80, -50], [-80, 22], [-90, 22], [-66, 66], [-44, 22], [-52, 22], [-52, 0], [-24, 0], [-24, 38], [-34, 38], [0, 88], [34, 38], [24, 38], [24, 0], [52, 0], [52, 22], [44, 22], [66, 66], [90, 22], [80, 22], [80, -50], [-80, -50]]
    out = [(0, wall), (1, [[-104, -84], [-92, -50], [92, -50], [104, -84]]), (2, _arc(0, -26, 14, 14, 180, 0, 5)), (2, [[-14, -26], [-14, -50]]), (2, [[14, -26], [14, -50]])]
    out += [(2, [[x, y], [x, y + 14], [x + f * 16, y + 9], [x, y + 5]]) for x, y in ((-66, 66), (0, 88), (66, 66))]
    return out + ([(2, [[-10, -50], [-22, -84]]), (2, [[10, -50], [22, -84]])] if k else [(1, [[0, -14], [0, -50]])])


def _prickled(k: int = 0) -> list:
    """The coyote gives the cactus a good brushing; then its paw, full of spines."""
    k %= 2
    if not k:
        brush = [(1, _rect(15, 5, 6, 26)), *[(1, [[x, 21], [x, 10]]) for x in (-4, 6, 16)], (0, [[-46, -36], [-16, -8], [-9, 24]])]
        return _face(-58, 4, 0.56, "shut", -8) + [(0, [[-70, -34], [-80, -88], [-38, -88], [-46, -34]])] + brush + _cac(58, -6, 0.86, 3, 2, 1)
    pad = [(0, [[-24, -66], [-52, -48], [-54, -20], [-30, 8], [30, 8], [54, -20], [52, -48], [24, -66], [0, -58], [-24, -66]]), *[(0, _arc(x, y, 16, 22, 0, 360, 7)) for x, y in ((-62, 26), (-23, 50), (23, 50), (62, 26))]]
    return pad + [(2, _ray(x, y, d, 0, 28)) for x, y, d in ((-68, 46, 125), (-28, 70, 102), (28, 70, 78), (68, 46, 55), (-52, -36, 190), (52, -36, -10), (-8, 6, 96))]


def _timer(k: int = 0) -> list:
    """An egg timer, its time nearly up; then ringing."""
    k %= 2
    out = [(0, [[-56, -78], [-62, -20], [-44, 30], [0, 52], [44, 30], [62, -20], [56, -78], [-56, -78]]), (1, _arc(0, -22, 34, 34, 0, 360, 12)), (1, [[-10, 52], [-10, 66], [10, 66], [10, 52]]), (2, [[0, -22], [(-20, 0)[k], (-2, 8)[k]]])]
    return out + ([(2, _arc(0, -10, r, r, a, a + 30, 3)) for r in (82, 102) for a in (15, 135)] + [(2, _ray(0, 60, d, 20, 36)) for d in (50, 90, 130)] if k else [(1, _ray(0, -22, d, 26, 34)) for d in (0, 90, 180, 270)])


def _halt(k: int = 0) -> list:
    """An eight-sided road sign with an open palm on it; then the coyote looks out from behind."""
    k %= 2
    sign = [(0, _arc(0, 26, 66, 66, 22.5, 382.5, 8)), (1, [[-5, -36], [-5, -98]]), (1, [[5, -36], [5, -98]])]
    palm = [[-16, -14], [-24, 18], [-34, 34], [-26, 40], [-16, 28], [-18, 60], [-10, 60], [-6, 34], [-5, 68], [4, 68], [4, 34], [10, 62], [18, 60], [14, 30], [22, 48], [30, 44], [18, 4], [14, -14], [-16, -14]]
    if not k:
        return sign + [(2, palm)]
    return [(0, _arc(-24, 26, 56, 56, 22.5, 382.5, 8)), (1, [[-24, -26], [-24, -98]]), (2, [[-52, 26], [4, 26]])] + _face(66, -6, 0.42, "wide", -16, 0, 2)


def _hoop(k: int = 0) -> list:
    """A ball on its way to the hoop; then in, and the net jumping."""
    k %= 2
    out = [(1, [[10, 10], [10, 92], [96, 92], [96, 10], [10, 10]]), (1, _rect(17, 13, 53, 46)), (2, _arc(53, 14, 30, 7, 0, 360, 9)), (2, [[23, 14], [36, (-34, -46)[k]], [53, 8], [70, (-34, -46)[k]], [83, 14]]), (2, [[36, (-34, -46)[k]], [70, (-34, -46)[k]]])]
    x, y, r = ((-46, 34, 25), (53, -72, 23))[k]
    ball = [(0, _arc(x, y, r, r, 0, 360, 10)), (0, _arc(x, y, r * 0.35, r, 90, -90, 4)), (0, [[x - r, y], [x + r, y]])]
    return out + ball + ([(0, _arc(-20, -60, 80, 118, a, a + 14, 2)) for a in (168, 146)] if not k else [(0, _ray(53, -72, d, 32, 46)) for d in (200, 340)])


def _tabs(k: int = 0) -> list:
    """Diner checks folded into paper planes: one, then a flight of them."""
    k %= 2

    def plane(x, y, s, t, a):
        return _all([(a, [[-60, 22], [62, 0], [-60, -24], [-40, -2], [-60, 22]]), (1, [[-40, -2], [62, 0]])], scale=s, turn=t, dx=x, dy=y)
    if not k:
        return plane(14, 24, 1.1, 18, 0) + [(2, _rect(34, 44, -50, -46)), *[(1, [[-72, y], [-30, y]]) for y in (-22, -38, -54)], (2, [[-44, -72], [-28, -72]])]
    return plane(-34, 52, 0.7, 14, 0) + plane(40, 14, 0.8, 24, 2) + plane(-40, -40, 0.75, 8, 2) + plane(52, -62, 0.6, 30, 0) + [(1, [[-104, 34], [-88, 38]]), (1, [[-26, -8], [-12, -2]]), (1, [[-106, -52], [-92, -50]])]


def _band(k: int = 0) -> list:
    """A ring with a big stone; then it catches the light."""
    k %= 2
    stone = [[-34, 52], [-18, 76], [18, 76], [34, 52], [0, 18], [-34, 52]]
    out = [(0, _arc(0, -34, 52, 52, 108, 432, 14)), (0, _arc(0, -34, 40, 40, 108, 432, 12)), (2, stone), (2, [[-34, 52], [34, 52]]), (2, [[-10, 52], [0, 18], [10, 52]])]
    return out + ([(1, _ray(0, 52, d, 46, (74, 60)[i % 2])) for i, d in enumerate((10, 40, 70, 110, 140, 170))] if k else [(1, [[66, 70], [66, 96]]), (1, [[53, 83], [79, 83]])])


def _juke(k: int = 0) -> list:
    """The little jukebox on the table: cards behind a dome, two buttons; then it plays, and the dome shakes."""
    k %= 2
    out = [(0, [[-60, -76], [-60, 20]] + _arc(0, 20, 60, 62, 180, 0, 8)[1:] + [[60, -76], [-60, -76]]), (0, [[-60, -26], [60, -26]]), (1, _arc(0, 20, 42, 42, 180, 0, 6)), *[(1, [[x, -14], [x, 20]]) for x in (-42, 0, 42)],
           *[(2, _arc(x, -50, 9, 9, 0, 360, 6)) for x in (-32, 0, 32)]]
    if k:
        return out + [(2, [[q * 84, 20], [q * 84, 62], [q * 84 + 16, 54]]) for q in (-1, 1)] + [(2, _arc(q * 84 - 7, 18, 8, 6, 0, 360, 5)) for q in (-1, 1)]
    return out + [(1, [[-30, 10], [-12, 10]]), (1, [[12, 10], [30, 10]])]


def _marrow(k: int = 0) -> list:
    """A bone; then the coyote has it crossways in its teeth."""
    k %= 2
    end = [[44, 9], [54, 26], [72, 28], [80, 12], [74, 0], [80, -12], [72, -28], [54, -26], [44, -9]]
    bone = [*end, *[[-x, -y] for x, y in end], [44, 9]]
    if not k:
        return _all([(0, bone)], turn=32, scale=1.12) + [(1, _ray(0, 0, d, 50, 72)) for d in (100, 122, 144, 280, 302, 324)]
    return _face(0, 20, 0.98, "shut")[:1] + _face(0, 20, 0.98, "shut")[2:] + [(2, [[x * 0.86, y * 0.7 - 34] for x, y in bone])]


def _bun(k: int = 0) -> list:
    """A burger between its buns; then stacked twice as high."""
    k %= 2
    h = (0, 24)[k]
    out = [(0, _arc(0, 16 + h, 74, 58, 180, 0, 9) + [[-74, 16 + h]]), (0, [[-74, -46], [-64, -70], [64, -70], [74, -46], [-74, -46]]), *[(1, [[x, y + h], [x + 7, y + 5 + h]]) for x, y in ((-34, 46), (-6, 56), (24, 44), (2, 34))]]
    for j in range(1 + k):
        y = -34 + 32 * j
        out += [(2, [[-78, y + 4], [-78, y - 8], [78, y - 8], [78, y + 4], [-78, y + 4]]), (1, [[-80 + 20 * i, y + (12 if i % 2 else 22)] for i in range(9)])]
    return out


def _rig(k: int = 0) -> list:
    """A big rig pulling in, head on: two lamps; then nearer, both beams on."""
    k %= 2
    out = [(0, [[-52, 78], [52, 78], [58, 30], [70, 22], [70, -52], [-70, -52], [-70, 22], [-58, 30], [-52, 78]]), (1, [[-44, 68], [44, 68], [48, 34], [-48, 34], [-44, 68]]), (0, _rect(28, 22, 0, -10)), *[(1, [[x, -30], [x, 10]]) for x in (-10, 10)],
           *[(2, _arc(q * 50, -14, 12, 12, 0, 360, 7)) for q in (-1, 1)], (0, [[-76, -52], [-76, -64], [76, -64], [76, -52]]), *[(0, [[q * 66, -64], [q * 66, -88], [q * 44, -88], [q * 44, -64]]) for q in (-1, 1)], *[(1, [[q * 80, 14], [q * 80, 92]]) for q in (-1, 1)]]
    return out + ([(2, _ray(q * 50, -14, d, 16, 50)) for q in (-1, 1) for d in ((-60, 200, 160) if q < 0 else (240, -20, 20))] if k else [(2, [[x, 86], [x + 8, 86]]) for x in (-34, -4, 26)])


def _teapot(k: int = 0) -> list:
    """A cup of tea with its label hanging out; then the coyote's paws round it and the steam gone up."""
    k %= 2
    out = [(0, [[-56, 18], [-46, -40], [-28, -56], [28, -56], [46, -40], [56, 18], [-56, 18]]), (0, [[54, 6], [82, 4], [84, -24], [50, -28]]), (1, _arc(0, -68, 78, 11, 0, 360, 10)), (2, [[-16, 18], [-24, -14]]), (2, _rect(9, 10, -25, -24))]
    if not k:
        return out + [(1, [[x, 34], [x + 9, 50], [x - 5, 66], [x + 5, 86]]) for x in (-24, 4, 30)]
    return out + [(1, [[x, 30 + b], [x + 11, 46 + b], [x - 8, 64 + b], [x + 8, 82 + b], [x, 98 + b]]) for x, b in ((-34, 0), (2, 6), (36, 0))] + [(2, [[-70, -4], [-60, -10], [-70, -16]])]


def _bend(k: int = 0) -> list:
    """Road signs for the right-hand turn: a chevron; then three in a row, lit."""
    k %= 2
    if not k:
        return [(0, _rect(62, 52, 0, 30)), (2, [[-26, 66], [18, 30], [-26, -6], [-4, -6], [40, 30], [-4, 66], [-26, 66]]), (1, [[-6, -22], [-6, -94]]), (1, [[6, -22], [6, -94]])]
    return [(r, [[x - 24, 46], [x + 10, 6], [x - 24, -34], [x, -34], [x + 34, 6], [x, 46], [x - 24, 46]]) for x, r in ((-66, 0), (-4, 2), (58, 0))] + [(1, [[-104, -58], [104, -58]]), (1, [[-104, 70], [104, 70]]), (1, [[-60, -76], [-24, -76]]), (1, [[24, -76], [60, -76]])]


def _tower(k: int = 0) -> list:
    """A heap of pancakes, butter on top; then so many that they lean."""
    k %= 2
    n = (4, 6)[k]
    out = [(1, _arc(0, -74, 92, 13, 0, 360, 10))]
    for i in range(n):
        x, y = (0 if not k else (0, 3, -2, 6, 12, 20)[i]), -60 + (24, 22)[k] * i
        out.append((0, [[x - 58, y + 5], [x - 64, y - 4], [x - 56, y - 11], [x + 56, y - 11], [x + 64, y - 4], [x + 58, y + 5]]))
    x, y = (0, 24) if not k else (20, 64)
    return out + [(0, _arc(x, y - 6, 60, 13, 0, 360, 9)), (2, [[x - 12, y - 2], [x - 12, y + 10], [x + 12, y + 10], [x + 12, y - 2], [x - 12, y - 2]]), (2, [[x + 30, y - 12], [x + 34, y - 40], [x + 40, y - 46], [x + 44, y - 38], [x + 42, y - 10]])]


def _glitter(k: int = 0) -> list:
    """A mirror ball on its string; then a notch round, throwing sparks."""
    k %= 2
    out = [(0, _arc(0, -4, 60, 60, 0, 360, 16)), (1, [[0, 56], [0, 100]]), *[(0, _arc(0, -4, w, 60, 90, -90, 6)) for w in ((22, -44) if not k else (44, -14))], *[(0, [[-w, y], [w, y]]) for w, y in ((52, 26), (60, -4), (52, -34))]]
    return out + [(2, p) for x, y, r in (((78, 60, 14), (-82, 40, 12), (76, -58, 12)) if not k else ((-74, 68, 18), (86, 20, 16), (-86, -34, 16), (60, -78, 14))) for p in ([[x, y - r], [x, y + r]], [[x - r, y], [x + r, y]])]


def _mesa(k: int = 0) -> list:
    """Night over the mesas: a moon and a cactus; then a star falling."""
    k %= 2
    out = [(1, [[-104, -60], [-84, -60], [-76, -4], [-34, -4], [-26, -60], [104, -60]]), (1, [[-104, -80], [104, -80]])] + _cac(56, -22, 0.46, 0, 2, 1)[:1]
    if not k:
        return out + [(0, _moon(-12, 46, 34, 9))] + [(0, [[x, y - 7], [x, y + 7]]) for x, y in ((-74, 60), (44, 78), (84, 48))]
    return out + [(0, [[80, 88], [66, 80], [58, 86], [60, 74], [48, 68], [62, 66], [64, 54], [72, 64], [84, 62], [76, 72], [80, 88]]), (0, [[52, 78], [-30, 34]]), (0, [[50, 64], [-6, 34]]), (0, [[-84, 60], [-84, 76]]), (0, [[-50, 40], [-50, 54]])]


def _owl(k: int = 0) -> list:
    """The night owl on the wire: looking, then winking, a wing out."""
    k %= 2
    out = [(0, [[-40, 66], [-52, 88], [-18, 74], [18, 74], [52, 88], [40, 66], [48, 10], [30, -46], [0, -60], [-30, -46], [-48, 10], [-40, 66]]), (2, _arc(-20, 44, 16, 16, 0, 360, 8)), (1, [[-6, 28], [6, 28], [0, 14], [-6, 28]]),
           (1, [[-104, -64], [104, -64]]), (1, [[-14, -58], [-14, -72]]), (1, [[14, -58], [14, -72]])]
    if k:
        return out + [(2, [[6, 42], [20, 50], [34, 42]]), (2, _arc(-20, 44, 5, 5, 0, 360, 4)), (0, [[48, 12], [84, 44], [92, 6], [74, -22], [40, -22]]), (1, [[-20, -8], [0, -18], [20, -8]])]
    return out + [(2, _arc(20, 44, 16, 16, 0, 360, 8)), (2, _arc(-20, 44, 5, 5, 0, 360, 4)), (2, _arc(20, 44, 5, 5, 0, 360, 4)), *[(1, [[x - 10, y], [x, y - 8], [x + 10, y]]) for x, y in ((-14, -4), (14, -4), (0, -24))]]


def _armadillo(k: int = 0) -> list:
    """An armadillo walking in; then rolled up and bowling along."""
    k %= 2
    if k:
        return [(0, _arc(8, -14, 62, 62, 0, 360, 15)), *[(1, _arc(8, -14, 62 * w, 62, 90, -90, 5)) for w in (0.62, 0.1, -0.5)], (0, [[-34, 28], [-52, 40], [-44, 16]]), *[(2, [[x, y], [x + 26, y]]) for x, y in ((-104, 18), (-98, -14), (-104, -46))], (2, [[-104, -80], [104, -80]])]
    shell = _arc(-10, -44, 66, 74, 180, 0, 9)
    return [(0, [*shell, [-76, -44]]), *[(1, _arc(-10, -44, 66 * w, 74, 90, 0, 4)) for w in (0.6, 0.18, -0.25, -0.62)], (0, [[54, -14], [70, 8], [74, -6], [102, -34], [100, -42], [56, -44]]), (1, [[78, -22], [82, -22]]),
            (0, [[-74, -40], [-94, -52], [-106, -70]]), *[(0, [[x, -44], [x - 4, -66], [x + 10, -66]]) for x in (-50, -24, 14, 38)], (2, [[-104, -70], [104, -70]])]


def _rattler(k: int = 0) -> list:
    """A rattlesnake in a coil, keeping time with its tail: on the left, then on the right."""
    k %= 2
    q = (1, -1)[k]
    coil = [(0, _arc(0, -66, 74, 20, -200, 160, 12)), (0, _arc(0, -42, 54, 15, -200, 160, 10))]
    head = [[14, -30], [30, -4], [10, 24], [16, 54], [40, 68], [66, 58], [68, 48], [44, 42], [32, 26], [50, -4], [32, -32]]
    tail = [[-66, -56], [-84, -26], [-76, 4]]
    rattle = [[-84, 6], [-68, 6], [-70, 20], [-82, 20], [-82, 34], [-70, 34], [-72, 48], [-80, 48], [-76, 60]]
    out = coil + [(0, head), (0, tail), (2, rattle), (1, [[44, 58], [49, 56]]), (2, [[67, 53], [84, 52], [92, 58]]), (2, [[84, 52], [92, 45]])] + [(2, _arc(-76, 32, r, r, a, a + 36, 2)) for r in (26, 40) for a in (-18, 162)]
    return [(role, [[q * x, y + (0, 6)[k and y > -30]] for x, y in st]) for role, st in out]


def _hare(k: int = 0) -> list:
    """A jackrabbit: ears up; then ears flat, going like the wind."""
    k %= 2
    if not k:
        return [(0, [[-10, 30], [-34, 96], [-20, 100], [2, 38], [14, 40], [30, 98], [42, 90], [26, 30], [36, 6], [20, -14], [34, -52], [22, -86], [-34, -86], [-50, -54], [-24, -10], [-22, 14], [-10, 30]]), (1, [[-2, 14], [-2, 4]]), (1, [[16, 14], [16, 4]]),
                (1, [[2, -4], [7, -9], [12, -4]]), *[(1, [[x, y], [x + d, y + e]]) for x, y, d, e in ((22, -4, 28, 4), (22, -8, 26, -6), (-10, -4, -28, 4), (-10, -8, -26, -6))], (2, _arc(-54, -70, 12, 12, 60, 300, 5)), (1, [[-104, -90], [104, -90]])]
    return [(0, [[96, 18], [80, 36], [60, 36], [4, 58], [2, 48], [44, 26], [14, 14], [-34, 18], [-66, -4], [-104, -30], [-62, -26], [-30, -14], [20, -16], [56, -40], [88, -46], [60, -20], [60, 2], [96, 18]]), (1, [[74, 24], [78, 24]]), (2, _arc(-72, 12, 10, 10, 0, 360, 6)),
            *[(1, [[x, y], [x + 34, y]]) for x, y in ((-104, 50), (-90, 34), (-104, -60))], (1, [[-104, -80], [104, -80]])]


MINE = {"ridge_howler": (_howl, 3, {11: 130}, "a coyote howling at the moon from a ridge", 2, {"animal", "night"}),
        "pole_highway": (_road, 2, {11: 120}, "a desert highway at night, poles beside it", 2, {"travel", "night"}),
        "trotting_coyote": (_trot, 2, {11: 160}, "a coyote trotting along", 3, {"animal"}),
        "chrome_stool": (_stool, 3, {8: 170}, "a diner stool: still, whirling, sat on by a coyote", 3, {"food", "playful"}),
        "curled_coyote": (_doze, 2, {11: 110}, "a coyote curled up asleep", 1, {"animal", "calm"}),
        "bopping_coyote": (_bop, 4, {8: 175}, "a coyote dancing on its hind legs", 4, {"animal", "dance"}),
        "potted_saguaro": (_sway, 4, {8: 170}, "a cactus dancing in its pot", 4, {"dance", "playful"}),
        "coyote_and_cactus": (_pair, 2, {8: 160}, "a coyote and a cactus dancing together", 4, {"dance", "love"}),
        "counter_bell": (_bell, 2, {11: 170}, "a counter bell, waiting and then rung", 3, {"food"}),
        "mesa_saucer": (_saucer, 2, {8: 160}, "a flying saucer picking up a coyote", 4, {"space", "playful"}),
        "roadside_diner": (_roadhouse, 2, {11: 120}, "a diner on the highway", 2, {"food", "travel"}),
        "tall_malt": (_malt, 2, {8: 170}, "a malted milkshake, full and then half gone", 3, {"food"}),
        "tray_runner": (_waiter, 2, {11: 170}, "a coyote running with a tray", 4, {"food", "playful"}),
        "popped_thought": (_hunch, 2, {11: 140}, "a coyote thinking, then done thinking", 2, {"animal", "story"}),
        "record_case": (_portable, 2, {11: 140}, "a record player in its case", 3, {"music"}),
        "letter_soup": (_soup, 2, {11: 160}, "a bowl of alphabet soup", 3, {"food", "playful"}),
        "falling_menu": (_menu, 2, {11: 150}, "a menu board, its letters falling off", 3, {"food", "playful"}),
        "frothing_tumbler": (_fizz, 2, {8: 170}, "a fizzy drink, then all over the place", 4, {"food", "party"}),
        "pie_wedge": (_pie, 2, {11: 150}, "a slice of cherry pie", 2, {"food"}),
        "laid_place": (_placed, 2, {8: 165}, "a plate, a knife and a fork, just so", 2, {"food"}),
        "slipped_bed": (_bedded, 2, {11: 130}, "an empty motel bed, and who slipped out of it", 2, {"story", "night"}),
        "flipper_table": (_flipper, 2, {8: 175}, "a pinball table", 4, {"playful", "party"}),
        "mesa_sunup": (_dayup, 2, {11: 130}, "the sun coming up between two mesas", 2, {"weather"}),
        "pillow_feathers": (_feathers, 2, {11: 180}, "a pillow fight with a cactus", 4, {"playful"}),
        "four_moons": (_cards, 2, {11: 150}, "a hand of cards, then four moons laid down", 3, {"playful"}),
        "turnaround_sign": (_again, 2, {8: 160}, "a road sign: turn round", 3, {"travel"}),
        "sunmoon_disc": (_twohalves, 2, {6: 160}, "half sun, half moon", 3, {"weather", "night"}),
        "turning_pancake": (_pancake, 2, {11: 170}, "a pancake tossed and turning over", 4, {"food", "playful"}),
        "string_head": (_knots, 2, {11: 190}, "a coyote with a head full of string", 3, {"story"}),
        "mesa_dove": (_dove, 2, {11: 150}, "a dove with a sprig over a mesa", 2, {"animal", "calm"}),
        "snapped_lasso": (_lasso, 2, {11: 170}, "a lasso, then a snapped one", 4, {"animal", "story"}),
        "jumping_trio": (_pack, 2, {8: 180}, "a coyote and two cactuses jumping", 5, {"dance", "party"}),
        "porch_door": (_porch, 2, {11: 130}, "a door ajar and a coyote looking round it", 2, {"story", "night"}),
        "nose_plates": (_steady, 2, {11: 150}, "a coyote balancing plates on its nose", 3, {"playful", "food"}),
        "cloud_shaft": (_blessed, 2, {11: 140}, "a shaft of light on a coyote", 3, {"story"}),
        "salted_salad": (_seasoned, 2, {11: 150}, "a salad being salted", 3, {"food"}),
        "weighted_heart": (_plaster, 2, {8: 170}, "a heart let off its weight, a plaster on it", 3, {"love"}),
        "mesa_palace": (_palace, 2, {8: 165}, "a palace on a mesa", 3, {"story"}),
        "prickled_paw": (_prickled, 2, {11: 160}, "a paw that stroked a cactus", 3, {"playful"}),
        "egg_ringer": (_timer, 2, {11: 180}, "an egg timer, then ringing", 3, {"time", "food"}),
        "palm_octagon": (_halt, 2, {8: 160}, "a stop sign with an open palm on it", 3, {"travel"}),
        "netted_ball": (_hoop, 2, {11: 170}, "a basketball on its way in, then in", 4, {"sport"}),
        "check_planes": (_tabs, 2, {11: 180}, "diner checks folded into paper planes", 4, {"playful", "food"}),
        "stone_band": (_band, 2, {8: 170}, "a ring with a big stone", 3, {"love"}),
        "table_juke": (_juke, 2, {11: 180}, "a little table jukebox", 4, {"music"}),
        "coyote_bone": (_marrow, 2, {11: 150}, "a bone, then a coyote with it", 3, {"animal"}),
        "stacked_bun": (_bun, 2, {8: 170}, "a burger, then a double", 3, {"food"}),
        "lit_rig": (_rig, 2, {11: 170}, "a big rig pulling in, lamps on", 4, {"travel"}),
        "labelled_cup": (_teapot, 2, {11: 130}, "a cup of tea", 2, {"food", "calm"}),
        "bend_chevrons": (_bend, 2, {11: 170}, "chevrons on a right-hand bend", 3, {"travel"}),
        "pancake_heap": (_tower, 2, {8: 170}, "a heap of pancakes", 3, {"food"}),
        "string_glitterball": (_glitter, 2, {8: 180}, "a mirror ball", 4, {"party", "dance"}),
        "mesa_moon": (_mesa, 2, {11: 120}, "night over the mesas, a star falling", 2, {"night"}),
        "wire_owl": (_owl, 2, {8: 165}, "an owl on a wire", 3, {"animal", "night"}),
        "bowling_armadillo": (_armadillo, 2, {11: 180}, "an armadillo walking, then rolled up", 3, {"animal", "playful"}),
        "maraca_rattler": (_rattler, 2, {11: 180}, "a rattlesnake keeping time", 4, {"animal", "music"}),
        "wind_jackrabbit": (_hare, 2, {11: 170}, "a jackrabbit, still and then flat out", 4, {"animal"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, leaning; the diner's sign, its window, and the ways the title is printed -------------------------------------------

LEAN = 0.24


def leaning(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0, upto: int | None = None, hop: float = 0) -> list[list[int]]:
    """A word leaning to the right, its letters taking the colours in turn; `upto` draws only its first letters, each in its place; `hop` lifts every other one."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    slanted = [[[[p[0] + LEAN * p[1], p[1]] for p in s] for s in g] for g in glyphs]
    xs = [p[0] for g in slanted for s in g for p in s]
    k, mid = min(2 * width / (max(xs) - min(xs)), 1.9), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in slanted[:upto]:
        if g:
            up = hop * (1 if i % 2 else -1)
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y + up] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def diner_sign(lit: int, colors: tuple = ("white",), tube: str = "purple") -> list[list[int]]:
    """The sign over the diner with its first `lit` letters on, and the arrow that says where."""
    frame = [[[-300, 150], [-330, 120], [-330, -120], [-300, -150], [170, -150], [330, 0], [170, 150], [-300, 150]]]
    return leaning("DINER", colors, 170, 215, 60, -62, 0, lit) + _lines(frame, tube)


HOURS = ("9 PM", "12 AM", "2 AM", "3 AM", "4 AM", "5 AM", "6 AM")


def night_window(k: int, colors: tuple = ("purple", "white", "blue"), day: str = "yellow") -> list[list[int]]:
    """The motif: the diner's window, the moon a step further across it, and the hour. On the last step it is the sun."""
    a = math.pi * (0.9 - 0.8 * k / (len(HOURS) - 1))
    x, y, r = 235 * math.cos(a), 40 + 130 * math.sin(a), 44 + 22 * math.sin(a)
    pane = [[[-330, -90], [-330, 230], [-290, 280], [290, 280], [330, 230], [330, -90], [-330, -90]], [[-110, 280], [-110, -90]], [[110, 280], [110, -90]]]
    last = k == len(HOURS) - 1
    light = [_arc(x, y, 50, 50, 0, 360, 12), *[_ray(x, y, d, 64, 88) for d in range(0, 360, 60)]] if last else [_moon(x, y, r, 8)]
    return _lines(pane, colors[0]) + _lines(light, day if last else colors[1]) + leaning(HOURS[k], (colors[1],), 130, 190, 40, 0, -210)


def _both(top: tuple, low: tuple, room: int, y: float = 0, size: float = 1.0, width: float = 312, x: float = 0) -> list[list[int]]:
    """The whole title on two lines."""
    one = min(88, round(room * 0.6))
    return leaning(TOP, top, 118 * size, width * 0.94, one, x, y + 88 * size) + leaning(LOW, low, 158 * size, width, room - one, x, y - 88 * size)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how). Every other one is its last two words alone."""
    k %= 15
    if k == 0:
        return _both(("white",), ("purple",), room - 8) + _lines([[[-334, 215], [334, 215], [334, -215], [-334, -215], [-334, 215]]], "blue"), {11: 118}, "in a square of blue tube"
    if k == 1:
        return leaning(LOW, ("white",), 170, 318, room - 14, 0, -90) + _lines([_moon(20, 170, 105, 9)], "purple"), {11: 122}, "its last two words, under the moon"
    if k == 2:
        post = [[[-334, 235], [334, 235], [334, -150], [-334, -150], [-334, 235]], [[-200, -150], [-200, -330]], [[200, -150], [200, -330]]]
        return _both(("white",), ("white",), room - 11, 42, 0.86, 296) + _lines(post, "purple"), {11: 114}, "on a highway sign"
    if k == 3:
        bill = [[[-250, 300], [250, 300], [250, -250]] + [[250 - 50 * i, -250 - (40 if i % 2 else 0)] for i in range(1, 11)] + [[-250, 300]]]
        return leaning(LOW, ("purple",), 130, 222, room - 24, 0, 20) + _lines(bill, "white") + _lines([[[-190, 210], [60, 210]], [[-190, -130], [190, -130]], [[90, -190], [190, -190]]], "blue"), {11: 128}, "its last two words, written on the bill"
    if k == 4:
        return _both(("purple",), ("white",), room - 12, 0, 0.92) + _lines([[[-334, y], [334, y]] for y in (252, 0, -262)], "blue"), {11: 125}, "between the slats of a blind"
    if k == 5:
        return _both(("white",), ("purple",), room - 6, 110, 0.8, 300) + m.segs([((-334, -330), (-30, -60)), ((334, -330), (30, -60))], "blue"), {11: 110}, "over the road, in the haze"
    if k == 6:
        return leaning(LOW, ("white",), 190, 316, room - 6) + m.sheets((-230, 230), "purple"), {11: 112}, "its last two words, between two sheets of light"
    if k == 7:
        out = leaning(LOW, ("purple", "white"), 170, 190, room - 52)
        return out + icons.render([p for q in (-1, 1) for p in _cac(q * 81, 0, 0.36, 2)[:1]], ("green",), 336), {11: 130}, "its last two words, a cactus at each end"
    if k == 8:
        return _both(("blue", "white"), ("purple", "white"), room - 10) + m.segs([((s * 335, t * 335), (s * 250, t * 335)) for s in (-1, 1) for t in (-1, 1)], "purple"), {11: 135}, "two colours to a tube, corners lit"
    if k == 9:
        return icons.render(_face(0, 0, 1, ""), ("white", "purple"), 150, 0, 170) + leaning(LOW, ("purple",), 160, 316, room - 26, 0, -120), {11: 120}, "its last two words, the coyote looking over them"
    if k == 10:
        seats = [s for x in (-210, 0, 210) for s in ([[x - 55, -215], [x + 55, -215], [x + 40, -245], [x - 40, -245], [x - 55, -215]], [[x, -245], [x, -330]])]
        return _both(("white",), ("purple",), room - 21, 85, 0.84) + _lines(seats, "blue"), {11: 112}, "over three empty stools"
    if k == 11:
        tag = [[[-330, 0], [-230, 170], [330, 170], [330, -170], [-230, -170], [-330, 0]], _arc(-262, 0, 20, 20, 0, 360, 6)]
        return leaning(LOW, ("white",), 140, 250, room - 15, 50) + _lines(tag, "purple"), {11: 122}, "its last two words, on a motel key"
    if k == 12:
        return _both(SIX, SIX[::-1], room - 16, 0, 1.0, 318) + _lines([_ray(0, 0, d, 262, 334) for d in (62, 90, 118)], "yellow") + _lines([_ray(0, 0, -d, 262, 334) for d in (62, 90, 118)], "cyan"), {11: 124}, "in every colour, rays above and below"
    if k == 13:
        return leaning(LOW, SIX, 180, 316, room, hop=45), {11: 135}, "its last two words, every letter jumping"
    disc = [_arc(0, -170, 130, 130, 180, 0, 9), *[_ray(0, -170, d, 160, 215) for d in (30, 150)], [[-334, -170], [334, -170]]]
    return _both(("white",), ("purple",), room - 18, 130, 0.86, 306) + _lines(disc, "yellow"), {11: 110}, "over the sun coming up"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

OPEN_BEAT = {0: (0,), 1: (1,), 2: (0,), 3: (1, 2.5)}                                                              # the 808 in each bar of the four-bar round
BUSY_BEAT = {0: (0, 1.5, 3.5), 1: (1,), 2: (0, 3), 3: (1, 2.5), 4: (0, 1.5), 5: (1, 3.5), 6: (0, 3.5), 7: (1, 2.5)}    # and in each bar of the eight-bar one
BUSY = ((24, 32), (40, 48), (56, 64), (72, 80), (88, 96), (104, 120), (128, 136), (144, 151))                      # bars that play the busy round
SILENT = ((0, 16), (42, 44), (46, 48), (64, 72), (94, 96), (120, 128))                                            # bars with no 808 at all
PLUCKS = {0: (0, 2, 3), 1: (2, 3)}                                                                                # there the bass synth keeps time, a two-bar round
CLAP = 2                                                                                                          # the clap: once a bar, on the third beat
LOUD = ((17, 40), (72, 88), (128, 144))                                                                         # the refrains, where the pictures dance hardest
YIPS = (0, .5, 1.5, 2.5, 3, 3.5)                                                                                  # the chopped voice of bars 20, 68 and 124


def _within(n: float, spans: tuple) -> bool:
    return any(a <= n < b for a, b in spans)


def drums(n: int) -> dict[float, str]:
    """What is struck in bar n: {beat: "kick" or "clap"}."""
    if _within(n, SILENT):
        out = {float(b): "kick" for b in PLUCKS[n % 2]}
        return {**out, 2.0: "clap"} if 8 <= n < 16 else out
    beats = BUSY_BEAT[n % 8] if _within(n, BUSY) else OPEN_BEAT[n % 4]
    return {**{float(b): "kick" for b in beats}, float(CLAP): "clap"}


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats, each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(look: tuple, n: int, beat: float, beats: float) -> list[Scene]:
    """The drum part from bar n + beat, a step an eighth: look = (kick, clap, hat), each a function of the step's number."""
    marks, specs, i = [], [], 0
    first = math.ceil(beat * 2 - 1e-6) / 2
    for j in range(int(beats * 2) + 2):
        at = first + j / 2
        if at - beat > beats - 0.2:
            break
        hit = drums(n + int(at // 4)).get(at % 4)
        marks.append(max(0.0, at - beat) if j else 0.0)
        specs.append(look[{"kick": 0, "clap": 1}.get(hit, 2)](i))
        i += 1
    return struck(tuple(marks), specs, beats)


def stool_top(a, b, k):
    """The seat going round: rings a size a hit, a star on the clap"""
    return lambda i: m.spec(m.RING, "arcs", color=a, size=(0, 60)[i % 2], rotate=222, hmove=227), lambda i: m.spec((m.STAR8, m.STAR12)[k % 2], color=b, rotate=248, zoom=200), \
        lambda i: m.spec((m.DASH_RING, m.FOUR_RINGS, m.WAVY_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 4 == 3], size=(110, 30)[i % 2], rotate=(248, 170)[i % 2], hmove=(0, 234)[i % 2])


def tube_buzz(a, b, k):
    """Neon tubes warming up: boxes and bars that flicker"""
    return lambda i: m.spec((m.BOX, m.DIAMOND, m.OCTAGON)[(i + k) % 3], color=a, rotate=(230, 160)[i % 2], zoom=205), lambda i: m.spec(m.SIDES, color=b, hmove=245, zoom=200), \
        lambda i: m.spec((m.BOX, m.RAILS, m.DIAMOND)[(i + k) % 3], color=(b, a)[i % 2], size=(40, 0, 90)[i % 3], rotate=(236, 64)[i % 2], vmove=(0, 240)[i % 2])


def white_lines(a, b, k):
    """The road coming at you, and its white lines"""
    return lambda i: m.spec((m.VEE, m.HOURGLASS)[(i + k) % 2], color=a, rotate=(0, 64)[(i + k) % 2], vmove=240, zoom=200), lambda i: m.spec(m.X, color=b, rotate=242, zoom=205), \
        lambda i: m.spec((m.DASH, m.VLINE, m.VEE)[(i + k) % 3], color=(b, a)[i % 2], rotate=(32, 64, 0)[i % 3], vmove=247, hmove=(0, 222)[i % 2])


def lamps_passing(a, b, k):
    """Headlamps going past the window: fans thrown from one side to the other"""
    return lambda i: m.spec((m.FAN5, m.WEDGES)[(i + k) % 2], color=a, rotate=(64, 0)[i % 2], hmove=245), lambda i: m.spec(m.STAR12, color=b, rotate=244, zoom=195), \
        lambda i: m.spec((m.Y3, m.FAN5, m.SIDES)[(i + k) % 3], color=(a, b)[i % 2], rotate=(48, 16)[i % 2], hmove=(250, 236)[i % 2])


def tumbleweeds(a, b, k):
    """Tumbleweeds bowling across"""
    return lambda i: m.spec((m.SAW_RING, m.SPIRAL)[(i + k) % 2], "arcs", color=a, rotate=250, hmove=238), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=247), \
        lambda i: m.spec((m.WAVY_RING, m.SWIRL, m.SAW_RING)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], size=(80, 20, 130)[i % 3], rotate=(248, 176)[i % 2], hmove=(243, 228)[i % 2])


def cactus_arms(a, b, k):
    """Arms up, arms out: forks and crosses thrown to a new angle"""
    return lambda i: m.spec((m.Y3, m.STAR4)[(i + k) % 2], color=a, rotate=(64, 0)[i % 2], hmove=232, zoom=190), lambda i: m.spec(m.CROSS, color=b, rotate=246, zoom=200), \
        lambda i: m.spec((m.CROSS, m.Y3, m.STAR4)[(i + k) % 3], color=(a, b)[i % 2], rotate=(54, 10, 42, 22)[i % 4], hmove=(240, 0)[i % 2], vmove=(0, 236)[i % 2])


def moon_climb(a, b, k):
    """Something round climbing: arches and rings, higher each time"""
    return lambda i: m.spec((m.ARCHES, m.ARCH)[(i + k) % 2], "arcs", color=a, vmove=242, rotate=(64, 0)[i % 2]), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=244), \
        lambda i: m.spec((m.RING, m.ARCH, m.ARCHES)[(i + k) % 3], "arcs", color=(b, a)[i % 2], size=(150, 90, 30)[i % 3], vmove=(246, 230)[i % 2], hmove=(222, 0)[i % 2])


def blinds(a, b, k):
    """A blind pulled up and let down: slats, then slats the other way"""
    return lambda i: m.spec((m.RAILS, m.BARS)[(i + k) % 2], color=a, vmove=246, rotate=64), lambda i: m.spec(m.WEDGES, color=b, rotate=242, zoom=200), \
        lambda i: m.spec((m.BARS, m.RAILS)[(i + k) % 2], color=(a, b)[i % 4 == 2], rotate=(32, 64, 48, 16)[i % 4], vmove=(243, 0)[i % 2], hmove=(0, 243)[i % 2], size=(0, 40)[i % 2])


def dust_devils(a, b, k):
    """Dust devils: swirls winding up and letting go"""
    return lambda i: m.spec((m.SWIRL, m.IRIS)[(i + k) % 2], "arcs", color=a, rotate=250, zoom=195), lambda i: m.spec(m.TREFOIL, color=b, rotate=250, zoom=200), \
        lambda i: m.spec((m.IRIS, m.SPIRAL, m.SWIRL)[(i + k) % 3], "arcs", color=(a, b)[i % 2], size=(0, 70, 30)[i % 3], rotate=(170, 248)[i % 2], hmove=(232, 0)[i % 2])


def rattles(a, b, k):
    """A rattle shaken: zigzags jumping from side to side"""
    return lambda i: m.spec((m.ZIGZAG, m.STAIRS)[(i + k) % 2], color=a, hmove=250, rotate=(64, 0)[i % 2]), lambda i: m.spec(m.SHARDS, color=b, rotate=247), \
        lambda i: m.spec((m.STAIRS, m.DIAG, m.ZIGZAG)[(i + k) % 3], color=(b, a)[i % 2], hmove=(246, 236)[i % 2], rotate=(0, 40, 64, 24)[i % 4], size=(0, 50)[i % 2])


def arrow_chase(a, b, k):
    """The arrow on a sign, lights chasing along it"""
    return lambda i: m.spec((m.TRIANGLE, m.VEE)[(i + k) % 2], color=a, rotate=(32, 48)[i % 2], hmove=240, zoom=195), lambda i: m.spec(m.FAN5, color=b, rotate=246, zoom=200), \
        lambda i: m.spec((m.VEE, m.TRIANGLE, m.DASH)[(i + k) % 3], color=(a, b)[i % 2], rotate=(32, 32, 64)[i % 3], hmove=(248, 238)[i % 2], size=(110, 60, 0)[i % 3])


def cactus_flower(a, b, k):
    """A cactus flower, open for one night"""
    return lambda i: m.spec((m.BLOOM, m.FLOWER)[(i + k) % 2], "arcs", color=a, rotate=240, zoom=195), lambda i: m.spec(m.STAR8, color=b, rotate=247), \
        lambda i: m.spec((m.PETALS, m.BLOOM, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(244, 166)[i % 2], size=(20, 0, 60)[i % 3], vmove=(0, 230)[i % 2])


LISTS = {f.__name__: f for f in (stool_top, tube_buzz, white_lines, lamps_passing, tumbleweeds, cactus_arms, moon_climb, blinds, dust_devils, rattles, arrow_chase, cactus_flower)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guard(frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    return m.posts((-332, 332), color) if frame == "posts" else m.segs([((s * 335, t * 335), (s * 225, t * 225)) for s in (-1, 1) for t in (-1, 1)], color)


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.titles, self.rainbow = table, [], 0, False

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.78):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, line=line, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 300, motion_: dict | None = None,
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said, room = self.said(line) if word else None, self.room(bar(n, beat))
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if _within(n, LOUD):                       # under the full drums a picture turns and bends at once, and at the peak it rolls as well
            motion_ = {8: 188, 11: 165, **({6: 150} if self.rainbow else {}), **motion_}
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.64, 0, 116, **how)
            low = leaning(said, (colors[0],), 130, min(300, 55 * len(said)), max(12, room - len(top)), 0, -215)
            return self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        points = icons.icon(name, k, colors, size, **how)
        extra = _guard(frame, colors[1]) if frame else []
        return self.pic(n, beat, what, points + (extra if len(points) + len(extra) <= room else []), motion_, line, f"icon:{name}")

    def hour(self, n: float, beat: float, k: int, line: int | None = None, colors: tuple = ("purple", "white", "blue")):
        """The motif: how far the moon has got across the window, and the hour."""
        self.pic(n, beat, f"The window: {HOURS[k]}", night_window(k, colors), {11: 116 + 3 * k}, line, f"window:{k}", HOURS[k])

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str, line: int | None = None):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list: {at - seconds - last.at:.2f})")
            return
        self._add(cue, scenes=scenes, look=look, line=line)

    def beams(self, n: int, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0):
        """One of LISTS, on the drums."""
        scenes = groove(LISTS[name](a, b, k), n, beat, beats)
        self.play(n, beat, _coloured(scenes, k) if self.rainbow else scenes, LISTS[name].__doc__.split(":")[0].strip(), f"list:{name}")

    def yips(self, n: int, colors: tuple, line: int):
        """The chopped voice: a new shape on every chop."""
        shapes = (m.spec(m.RING, "arcs", size=170, vmove=236), m.spec(m.TRIANGLE, rotate=236), m.spec(m.RING, "arcs", size=90, hmove=240), m.spec(m.DIAMOND, rotate=244, zoom=200), m.spec(m.WAVY_RING, "arcs", rotate=246), m.spec(m.STAR8, rotate=250))
        self.play(n, 0, struck(YIPS, [(g, p, {**ch, "color": colors[i % len(colors)]}) for i, (g, p, ch) in enumerate(shapes)], 4), "Yips: a new shape on every chop of the voice", "list:yips", line)

    def builtin(self, n: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n]
        for cue in get(look).cues(bar(n), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, f"Haze: {what}", cue.points, motion_, line, f"haze:{name}")

    def air(self, n: float, beat: float, beams: list, motion_: dict, what: str, look: str, line: int | None = None):
        """Long beams of this song's own for the haze: [(from, to, colour)]."""
        self.pic(n, beat, f"Haze: {what}", [p for a, b, color in beams for p in m.segs([(a, b)], color)], motion_, line, f"haze:{look}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict, line: int | None = None):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, line, f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float = 1.1, line: int | None = None):
        """The title as it is sung, printed another way."""
        points, motion_, how = the_title(self.titles, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD if self.titles in FULL else LOW)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str, line: int | None = None):
        """An accelerating strobe, ending dark."""
        self.play(n, beat, G.riser(lit, beats, 0.3, 0.1), what, "riser", line)

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 2):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        scenes = struck((0, .25, .5, 1, 1.5, 1.75), specs, beats)
        cue = show.program(bar(n), what, _coloured(scenes) if self.rainbow else scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


FULL = (0, 2, 4, 5, 8, 10, 12, 14)             # the titles that print all four words


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, V, B = m.WHITE, m.VIOLET, m.BLUE


def _ridge(s: Score) -> None:
    """Bars 0-7: a hummed line and a bass synth. The highway, the ridge, the coyote; a lamp goes by."""
    s.dark(-1.2, "dark")
    s.icon(0, 1.3, "pole_highway", 0, DUSK, "The highway at night, nobody on it", None, 320)
    s.icon(1, 0.0, "ridge_howler", 0, DUSK, "On the ridge a coyote draws breath", 0, 320)
    s.icon(2, 0.4, "ridge_howler", 1, DUSK, "It howls", 1, 330)
    s.haze(3, 0.6, "beam_sweep", ("white", "blue"), "a far-off lamp swings round")
    s.hour(4, 0.4, 0, 2)
    s.icon(5, 0.2, "ridge_howler", 2, DUSK, "It howls again, and it carries", 2, 330, {11: 150})
    s.builtin(6.25)
    s.haze(7, 2.6, "searchlights", ("blue", "purple"), "two lamps coming up the road")


def _sign(s: Score) -> None:
    """Bars 8-15: a clap joins, once a bar. Every clap strikes a letter of the sign; between them the coyote gets nearer."""
    names = ("trotting_coyote", "potted_saguaro", "trotting_coyote", "pole_highway", "chrome_stool")
    for i in range(5):
        s.pic(8 + i, CLAP, f"The sign: letter {i + 1} of 5 strikes on the clap", diner_sign(i + 1), {11: 118 + 4 * i}, 4 + i // 2, "sign", "DINER"[:i + 1])
        s.icon(9 + i, 0, names[i], (0, 1, 1, 1, 0)[i], (DUSK, SAGE, DUSK, DUSK, CHROME)[i], ("The coyote trots over", "A cactus in a pot by the door", "Nearer", "Its light, from down the road", "An empty stool")[i], 4 + i // 2, 310)
    s.pic(13, CLAP, "The sign: open", leaning("OPEN", ("white",), 200, 250, 44) + _lines([[[-334, 170], [334, 170], [334, -170], [-334, -170], [-334, 170]]], "purple"), {11: 145}, 6, "sign", "OPEN")
    s.icon(14, 0.4, "chrome_stool", 2, CHROME, "The coyote sits down at the counter", 7, 320)
    s.rise(14, 2.8, 2.7, lambda i: m.spec((m.LINE, m.X, m.STAR8)[min(2, i // 2)], color=(B, V, W)[i % 3], rotate=(64 - 9 * i) % 65, zoom=200, hmove=(210, 0)[i % 2]), "RISER: one tube, two, eight, faster and faster", 7)


def _hook(s: Score) -> None:
    """Bars 16-23: the 808 comes in under the hook. By day it sleeps, by night it is up."""
    s.drop(16, [m.spec(m.STAR12, color=V, rotate=240), m.spec(m.BOX, color=W, rotate=236, zoom=200), m.spec(m.STAR8, color=B, rotate=246), m.spec(m.WEDGES, color=V, rotate=238, zoom=205), m.spec(m.RING, "arcs", color=W, hmove=234),
                m.spec(m.STAR12, color=B, rotate=248)], "DROP: the whole sign comes on")
    s.icon(16, 2.1, "curled_coyote", 0, ("white", "blue", "yellow"), "Asleep, with the sun up", 8)
    s.title(17, 1.3, 8)
    s.beams(18, 0, "stool_top", V, W, 2.4)
    s.icon(18, 2.5, "bopping_coyote", 0, CHROME, "Up, and dancing", 9, 310)
    s.hour(19, 1.0, 1, 9)
    s.yips(20, (V, W, B), 10)
    s.icon(21, 0.6, "coyote_and_cactus", 0, BOTH, "The cactus on the next stool gets up too", 10, 320)
    s.beams(21, 3.0, "tube_buzz", B, V, 2.6, 1)
    s.icon(22, 1.6, "counter_bell", 0, NEON, "A bell on the counter, for asking nicely", 11, 310)
    s.icon(23, 0.0, "counter_bell", 1, NEON, "Ding", 11, 320, {11: 200})
    s.beams(23, 2.3, "blinds", V, W, 1.7)


def _refrain(s: Score) -> None:
    """Bars 24-39: the title, over the busy round and then the open one. The night fills up."""
    s.beams(24, 0, "stool_top", V, B, 2, 1)
    s.icon(24, 2, "chrome_stool", 1, CHROME, "The stool goes round", None, 320, {8: 190}, "corners")
    s.title(25, 1.1, 12)
    s.beams(26, 0, "white_lines", W, B, 2)
    s.icon(26, 2, "potted_saguaro", 0, SAGE, "The cactus dances: one arm up", None, 320, {8: 178}, "posts")
    s.icon(27, 0, "potted_saguaro", 1, SAGE, "The other arm", None, 320, {8: 185}, "posts")
    s.beams(27, 2.3, "cactus_arms", V, W, 1.7)
    s.beams(28, 0, "lamps_passing", W, V, 2)
    s.beams(28, 2, "arrow_chase", V, B, 2.6)
    s.title(29, 1.4, 13)
    s.beams(30, 0, "blinds", B, W, 2, 1)
    s.icon(30, 2, "wire_owl", 0, DUSK, "An owl on the wire", None, 310, {8: 172})
    s.hour(31, 0.9, 2, 13)
    s.beams(32, 0, "moon_climb", V, W, 2)
    s.icon(32, 2, "bopping_coyote", 1, CHROME, "The coyote again, the other arm", None, 320, {8: 190}, "corners")
    s.logo(33, 1.1, "knot_badge", ("white", "purple"), {8: 172}, 14)
    s.beams(34, 0, "tumbleweeds", B, W, 2)
    s.icon(34, 2, "bowling_armadillo", 1, DUSK, "An armadillo bowls through", None, 320, {11: 205})
    s.icon(35, 0.2, "coyote_and_cactus", 1, BOTH, "Arm in arm", 14, 320, {8: 168})
    s.beams(35, 2.5, "dust_devils", V, B, 1.5)
    s.builtin(36)
    s.beams(37, 2.6, "rattles", V, W, 2.4)
    s.icon(38, 1.2, "maraca_rattler", 0, CHROME, "A rattlesnake keeps time", 15, 320, {11: 205})
    s.hour(39, 0.2, 3, 15)
    s.beams(39, 2.5, "lamps_passing", B, W, 1.5, 1)


def _verse_one(s: Score) -> None:
    """Bars 40-55: a thing for every line. The beat stops at 42 for the hour, and at 46 for a thought."""
    s.beams(40, 0, "dust_devils", B, V, 1.8, 1)
    s.icon(40, 2.0, "mesa_saucer", 0, DUSK, "A beam finds the coyote", 16, 320, {11: 150})
    s.icon(41, 0.4, "mesa_saucer", 1, DUSK, "And up it goes", 16, 330, {8: 165})
    s.dark(bar(41, 3.4), "dark: the beat has stopped")
    s.hour(42, 1.6, 4, 17, ("blue", "white", "purple"))
    s.icon(43, 0.4, "roadside_diner", 1, ("white", "blue", "purple"), "The place it ended up in", 17, 320)
    s.drop(44, [m.spec(m.STAR8, color=V, rotate=240), m.spec(m.RING, "arcs", color=W, size=60, rotate=230), m.spec(m.WEDGES, color=V, rotate=240, zoom=205), m.spec(m.X, color=W, rotate=246), m.spec(m.SUN, "arcs", color=B, rotate=246),
                m.spec(m.STAR12, color=W, rotate=248)], "DROP: the beat is back")
    s.icon(44, 2.1, "tall_malt", 0, NEON, "A tall malt", 18, 320, {8: 178}, "posts")
    s.icon(45, 0.1, "tray_runner", 0, CHROME, "The coyote runs the place, a tray up high", 18, 320, {11: 205})
    s.beams(45, 2.4, "tube_buzz", V, W, 1.7, 2)
    s.icon(46, 0.6, "popped_thought", 0, NEON, "Thinking about it", 19, 310)
    s.icon(46, 2.5, "popped_thought", 1, NEON, "Done thinking", 19, 330, {11: 190})
    s.icon(47, 0.5, "record_case", 0, CHROME, "A record player in its own case", 19, 310)
    s.drop(48, [m.spec(m.STAR12, color=W, rotate=244), m.spec(m.SAW_RING, "arcs", color=V, rotate=240), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.FAN5, color=V, rotate=246, zoom=200), m.spec(m.RING, "arcs", color=B, vmove=236),
                m.spec(m.STAR12, color=V, rotate=250)], "DROP: soup's up")
    s.icon(48, 2.1, "letter_soup", 0, CHROME, "Alphabet soup, for the very long words", 20, 310, {11: 175})
    s.icon(49, 0.1, "letter_soup", 1, CHROME, "More letters", 20, 320, {11: 205})
    s.beams(49, 2.4, "arrow_chase", B, V, 1.8, 1)
    s.icon(50, 0.4, "frothing_tumbler", 0, NEON, "Something fizzy", 21, 320, {8: 172})
    s.icon(50, 2.8, "pie_wedge", 0, ("white", "blue", "purple"), "A slice of cherry pie", 21, 310, {11: 180})
    s.icon(51, 1.0, "laid_place", 0, CHROME, "A place laid just so", 21, 310, {8: 168})
    s.beams(51, 3.3, "blinds", V, B, 1.9, 1)
    s.icon(52, 1.3, "falling_menu", 0, CHROME, "The menu board, too many letters on it", 22, 310, {11: 150})
    s.icon(52, 3.6, "falling_menu", 1, CHROME, "Down they come", 22, 320, {11: 205})
    s.beams(53, 1.9, "rattles", W, V, 1.9, 1)
    s.icon(54, 0.0, "frothing_tumbler", 1, NEON, "It froths right over", 23, 330, {8: 182})
    s.icon(54, 2.4, "pie_wedge", 1, ("white", "blue", "purple"), "A forkful gone", 23, 320, {11: 190})
    s.beams(55, 0.7, "stool_top", B, W, 1.8, 2)
    s.icon(55, 2.6, "laid_place", 1, CHROME, "Just so", 23, 310, {8: 178})


def _awake(s: Score) -> None:
    """Bars 56-63: nobody in the bed. Games, feathers, the sun, and round again."""
    s.icon(56, 0.8, "slipped_bed", 0, ("white", "blue", "purple"), "A motel bed with nobody in it", 24, 320)
    s.beams(56, 3.1, "moon_climb", B, V, 1.7, 1)
    s.icon(57, 0.8, "slipped_bed", 1, ("white", "blue", "purple"), "A tail going out of the window", 24, 330, {11: 175})
    s.beams(57, 3.1, "lamps_passing", V, W, 1.7, 2)
    s.icon(58, 0.9, "flipper_table", 0, CHROME, "A pinball table", 25, 320, {8: 172})
    s.icon(58, 3.2, "flipper_table", 1, CHROME, "Flipped back up", 25, 330, {11: 205})
    s.icon(59, 1.6, "mesa_sunup", 0, DAY, "The brow of the sun", 25, 320)
    s.beams(59, 3.9, "tumbleweeds", V, W, 1.9, 1)
    s.icon(60, 1.9, "pillow_feathers", 0, BOTH, "The pillow has a better use", 26, 320, {11: 180})
    s.icon(61, 0.3, "pillow_feathers", 1, BOTH, "Feathers everywhere", 26, 330, {11: 210})
    s.beams(61, 2.6, "rattles", B, V, 1.9, 2)
    s.icon(62, 0.6, "four_moons", 0, CHROME, "A hand of cards", 27, 310, {11: 170})
    s.icon(62, 2.7, "four_moons", 1, CHROME, "Four moons", 27, 330, {11: 200})
    s.icon(63, 0.9, "mesa_sunup", 1, DAY, "The whole sun", 27, 320, {11: 150})
    s.icon(63, 3.0, "turnaround_sign", 0, CHROME, "A sign for a U-turn", 28, 310, {8: 170}, word=True)


def _in_the_air(s: Score) -> None:
    """Bars 64-71, haze: no drums, the bass synth and the hook. The road by night, made of beams; the title twice as it is sung; a riser."""
    s.air(64, 1.0, [((q * 334, -334), (q * 24, 40), "white") for q in (-1, 1)] + [((-334, 40), (334, 40), "blue")], {11: 130}, "the road, running off to the horizon", "road", 29)
    s.air(64, 3.0, [((q * 120, -40), (x, 334), c) for q in (-1, 1) for x, c in ((q * 334, "purple"), (q * 200, "white"), (q * 60, "purple"))], {8: 165}, "headlamps, both of them up into the air", "headlamps", 29)
    s.title(65, 1.8, 29)
    s.haze(66, 0.2, "light_sheet_sweep", ("purple", "white"), "one sheet of light goes over", 30)
    s.haze(66, 2.0, "fan_swing", ("blue", "white"), "a fan opens and shuts", 30)
    s.haze(66, 3.9, "gateway", ("white", "purple"), "a doorway, lit", 30)
    s.haze(67, 1.6, "three_planes", ("purple", "blue"), "three sheets tilting", 30)
    s.yips(68, (V, W, B), 31)
    s.title(69, 1.1, 31)
    s.haze(69, 3.2, "laser_harp", ("blue", "purple"), "a harp of beams", 31)
    s.haze(70, 0.8, "scissor_planes", ("white", "purple"), "blades of light", 32)
    s.rise(70, 3.5, 2.1, lambda i: m.spec((m.VLINE, m.BARS, m.STAR12)[min(2, i // 2)], color=(V, B, W)[i % 3], rotate=(64, 40, 210)[min(2, i // 2)], zoom=215, vmove=225), "RISER: tube after tube", 32)


def _refrain_two(s: Score) -> None:
    """Bars 72-87: the drums again, more of the desert on the floor; at 87 the tape stops."""
    s.titles = 7
    s.drop(72, [m.spec(m.STAR12, color=W, rotate=246), m.spec(m.TREFOIL, color=V, rotate=246), m.spec(m.BOX, color=B, rotate=248, zoom=205), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.FAN5, color=V, rotate=248, zoom=200),
                m.spec(m.SUN, "arcs", color=W, rotate=248)], "DROP: everybody up")
    s.icon(72, 2.1, "jumping_trio", 0, BOTH, "The coyote kicks, a cactus either side", None, 320, {8: 182})
    s.title(73, 1.3, 33)
    s.beams(74, 0, "rattles", V, W, 2, 0)
    s.icon(74, 2, "maraca_rattler", 1, CHROME, "The rattlesnake, on the other side", None, 320, {11: 210})
    s.icon(75, 0, "bopping_coyote", 2, CHROME, "A jump", 33, 330, {8: 190}, "corners")
    s.beams(75, 2.3, "stool_top", W, V, 1.7, 0)
    s.beams(76, 0, "cactus_flower", V, B, 2)
    s.icon(76, 2, "potted_saguaro", 2, SAGE, "The cactus, both arms up", None, 320, {8: 190}, "posts")
    s.logo(77, 1.1, "knot_target", ("white", "purple"), {8: 178}, 34)
    s.beams(78, 0, "white_lines", V, W, 2, 1)
    s.beams(78, 2, "lamps_passing", B, W, 2.6, 1)
    s.title(79, 1.4, 34)
    s.beams(80, 0.4, "cactus_arms", W, V, 1.7, 1)
    s.icon(80, 2.2, "wire_owl", 1, DUSK, "The owl winks", None, 320, {8: 178})
    s.haze(81, 0.2, "corkscrew", ("purple", "white"), "a corkscrew through the room", 35)
    s.beams(81, 2.5, "dust_devils", V, W, 1.5, 2)
    s.builtin(82)
    s.beams(83, 2.6, "arrow_chase", W, V, 2.4, 2)
    s.icon(84, 1.2, "wind_jackrabbit", 0, DUSK, "A jackrabbit at the door", None, 310, {11: 175})
    s.icon(84, 3.4, "wind_jackrabbit", 1, DUSK, "Gone again", None, 330, {11: 215})
    s.title(85, 2.2, 36)
    s.icon(86, 0.5, "bopping_coyote", 3, CHROME, "A kick", 36, 330, {8: 190})
    s.beams(86, 2.8, "stool_top", V, W, 1.6, 1)
    s.play(87, 0.4, struck((0, .4, .8), [m.spec(m.STAR12, color=V, rotate=236), m.spec(m.STAR8, color=B, size=90, rotate=150, vmove=150), m.spec(m.LINE, color=B, size=150, rotate=134)], 1.2), "The tape stops: the light sinks with it", "sag", 36)


def _guest(s: Score) -> None:
    """Bars 88-95: the guest's verse. Turning over, a full head, some peace, then the door."""
    s.drop(88, [m.spec(m.SHARDS, color=B, rotate=240), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.IRIS, "arcs", color=V, rotate=246), m.spec(m.X, color=W, rotate=246, zoom=205), m.spec(m.WEDGES, color=B, rotate=244),
                m.spec(m.STAR12, color=W, rotate=248)], "DROP: another voice")
    s.icon(88, 2.1, "sunmoon_disc", 0, ("yellow", "white", "purple"), "Half sun, half moon", 37, 320, {6: 172})
    s.icon(89, 0.4, "turning_pancake", 0, ("white", "blue", "purple"), "A pancake goes up", 37, 310, {11: 180})
    s.icon(89, 2.6, "turning_pancake", 1, ("white", "blue", "purple"), "And over", 37, 330, {11: 200})
    s.icon(90, 0.9, "string_head", 0, NEON, "A head full of string", 38, 320, {11: 195})
    s.beams(90, 3.2, "tumbleweeds", V, B, 1.8, 2)
    s.icon(91, 1.0, "mesa_dove", 0, DUSK, "A dove, a sprig, a quiet mesa", 39, 320)
    s.icon(91, 3.0, "mesa_dove", 1, DUSK, "Its wings come down", 39, 330)
    s.icon(92, 1.1, "snapped_lasso", 0, CHROME, "A lasso over both ears", 39, 310, {11: 170})
    s.icon(92, 3.3, "snapped_lasso", 1, CHROME, "It does not hold", 39, 330, {11: 205})
    s.beams(93, 1.6, "rattles", W, V, 1.9, 1)
    s.icon(93, 3.7, "jumping_trio", 1, BOTH, "All in the air", 40, 330, {8: 190})
    s.icon(94, 1.8, "porch_door", 0, CHROME, "Somebody at the door", 40, 320)
    s.icon(95, 0.5, "nose_plates", 0, CHROME, "A tower of plates on its nose, leaning", 41, 320, {11: 165})


def _verse_two(s: Score) -> None:
    """Bars 96-111: a thing for every line again, some of them jokes about the diner."""
    s.drop(96, [m.spec(m.STAR12, color=W, rotate=246), m.spec(m.RAILS, color=V, vmove=246), m.spec(m.STAR8, color=B, rotate=248), m.spec(m.FAN5, color=W, rotate=246, zoom=200), m.spec(m.SAW_RING, "arcs", color=V, rotate=248),
                m.spec(m.WEDGES, color=W, rotate=246)], "DROP: verse two")
    said = s.said(41)
    if said:
        level = [[[-334, -50], [334, -50]], [[0, -50], [-90, -230], [90, -230], [0, -50]]]
        s.pic(96, 2.1, "Its word, level on a point", leaning(said, ("white",), 150, 310, 48, 0, 50) + _lines(level, "purple"), {11: 122}, 41, "word", said)
    else:
        s.icon(96, 2.1, "nose_plates", 1, CHROME, "Dead straight", 41, 330, {11: 170})
    s.haze(97, 0.2, "beam_vortex", ("white", "purple"), "a fan spun like a plate")
    s.icon(97, 2.2, "cloud_shaft", 0, ("white", "blue", "purple"), "A cloud opens, and it is meant for the coyote", 42, 320)
    s.icon(98, 0.4, "cloud_shaft", 1, ("white", "blue", "purple"), "It takes a bow in the light", 42, 330, {11: 180})
    s.icon(98, 2.5, "salted_salad", 0, CHROME, "A salad", 43, 310, {11: 170})
    s.icon(99, 0.6, "salted_salad", 1, CHROME, "It snows", 43, 320, {11: 205})
    s.icon(99, 2.7, "weighted_heart", 0, NEON, "A heart with a weight on it", 44, 320, {8: 160})
    s.icon(100, 0.6, "weighted_heart", 1, NEON, "The weight is off", 44, 330, {8: 180})
    s.icon(100, 2.8, "mesa_palace", 0, CHROME, "A palace on the mesa", 44, 320, {8: 168})
    s.logo(101, 1.1, "knot_hexagon", ("white", "purple"), {8: 180})
    s.icon(101, 3.4, "prickled_paw", 0, BOTH, "The cactus likes a good brushing", 45, 320, {11: 160}, word=True)
    s.icon(102, 1.7, "prickled_paw", 1, ("white", "purple", "green"), "The paw does not", 45, 320, {11: 200})
    s.icon(103, 0.0, "egg_ringer", 1, CHROME, "The egg timer goes off", 45, 320, {11: 215})
    s.beams(103, 2.3, "arrow_chase", V, W, 1.7, 0)
    s.icon(104, 0, "palm_octagon", 0, CHROME, "A stop sign, an open palm on it", 46, 320, {8: 165})
    s.beams(104, 2.3, "lamps_passing", V, B, 2.4, 0)
    s.icon(105, 0.8, "palm_octagon", 1, ("white", "purple", "purple"), "Somebody behind it", 46, 320, {11: 185})
    s.icon(105, 3.0, "netted_ball", 0, CHROME, "A ball on its way", 47, 320, {11: 185})
    s.beams(106, 1.3, "white_lines", W, V, 1.7, 1)
    s.icon(106, 3.0, "check_planes", 1, CHROME, "Diner checks, thrown", 48, 330, {11: 210})
    s.haze(107, 0.7, "ladder_climb", ("purple", "white"), "a ladder of light going up")
    s.icon(107, 2.7, "stone_band", 0, CHROME, "A ring", 49, 320, {8: 172})
    s.icon(108, 0.6, "stone_band", 1, CHROME, "It catches the light", 49, 330, {8: 185})
    s.icon(108, 2.7, "netted_ball", 1, CHROME, "In, and the net jumps", 50, 320, {11: 205})
    s.haze(109, 0.6, "harp_sweep", ("white", "purple"), "a harp, swept once")
    s.icon(109, 2.8, "table_juke", 0, CHROME, "The little jukebox on the table", 51, 310, {11: 175})
    s.icon(110, 0.8, "table_juke", 1, CHROME, "It plays", 51, 330, {11: 210})
    s.icon(110, 2.6, "coyote_bone", 1, CHROME, "A bone", 52, 320, {11: 160})
    s.icon(111, 0.5, "stacked_bun", 1, CHROME, "A bun, stacked", 52, 310, {8: 178})


def _scene(s: Score) -> None:
    """Bars 112-119: a rig pulls in, a hot cup, a bend, a heap, a ball, a night; and it is asleep."""
    s.drop(112, [m.spec(m.WEDGES, color=W, rotate=246), m.spec(m.SIDES, color=V, hmove=247), m.spec(m.STAR12, color=W, rotate=248), m.spec(m.SUN, "arcs", color=B, rotate=248), m.spec(m.STAR8, color=V, rotate=248, zoom=200),
                 m.spec(m.STAR12, color=W, rotate=250)], "DROP: headlamps")
    s.icon(112, 2.1, "lit_rig", 0, CHROME, "A big rig pulls in", 53, 310, {11: 165})
    s.beams(113, 0.4, "lamps_passing", W, V, 1.8, 1)
    s.icon(113, 2.5, "lit_rig", 1, CHROME, "Right up to the window", 53, 335, {11: 200})
    s.haze(114, 0.5, "liquid_sky", ("purple", "blue"), "the exhaust, a sheet of it", 53)
    s.icon(114, 2.9, "labelled_cup", 0, CHROME, "Just a cup of something, honestly", 54, 310, word=True)
    s.beams(115, 1.2, "stool_top", V, W, 1.9, 0)
    s.icon(115, 3.1, "bend_chevrons", 0, CHROME, "A sign for the bend", 55, 310, {11: 170})
    s.icon(116, 1.0, "bend_chevrons", 1, NEON, "Right, right, right", 55, 335, {11: 210})
    s.beams(116, 3.3, "arrow_chase", W, V, 1.8, 1)
    s.icon(117, 1.3, "pancake_heap", 0, CHROME, "A heap of pancakes", 56, 310, {8: 170})
    s.icon(117, 3.4, "pancake_heap", 1, CHROME, "All of them", 56, 330, {11: 185})
    s.icon(118, 1.5, "string_glitterball", 0, CHROME, "A mirror ball", 57, 320, {8: 178})
    s.icon(118, 3.5, "mesa_moon", 1, DUSK, "A star falls over the mesa", 57, 330, {11: 160})
    s.icon(119, 2.0, "curled_coyote", 1, DUSK, "Asleep, well fed", 58, 320)


def _quiet(s: Score) -> None:
    """Bars 120-127: no drums; the hook once more, softly, with everybody at the counter; then the longest riser."""
    s.titles = 10
    s.icon(120, 0.2, "mesa_sunup", 0, DAY, "It could be day by now", 59, 310)
    s.icon(120, 2.4, "coyote_and_cactus", 0, BOTH, "One slow dance", 59, 320, {11: 120})
    s.title(121, 1.9, 59)
    s.icon(122, 0.6, "ridge_howler", 2, DUSK, "The howl from the ridge", 60, 330)
    s.icon(122, 2.8, "chrome_stool", 2, CHROME, "On its own stool", 60, 320, {11: 125})
    s.hour(123, 1.4, 5, 60)
    s.yips(124, (W, V, B), 61)
    s.title(125, 1.1, 61)
    s.icon(125, 3.4, "counter_bell", 1, NEON, "One more, please", 62, 320, {11: 175})
    s.rise(126, 2.2, 3.3, lambda i: m.spec((m.LINE, m.X, m.STAR8, m.STAR12)[min(3, i // 2)], color=(B, V, W)[i % 3], rotate=(230, 64 - 7 * i)[i % 2], zoom=205, hmove=(0, 225)[i % 2]), "RISER: every tube on the highway, one by one", 62)


def _peak(s: Score) -> None:
    """Bars 128-143: the only rainbow. Every sign on the highway, and everyone who came."""
    s.rainbow = True
    s.drop(128, [m.spec(m.STAR12, rotate=248), m.spec(m.PETALS, "arcs", rotate=240), m.spec(m.WEDGES, rotate=244, zoom=205), m.spec(m.SUN, "arcs", rotate=248), m.spec(m.STAR8, rotate=250), m.spec(m.SUN, "arcs", rotate=250)], "DROP: every colour at once")
    s.beams(128, 2, "cactus_flower", W, W, 2.6, 0)
    s.title(129, 1.3, 63)
    s.beams(130, 0.2, "stool_top", W, W, 1.8, 0)
    s.icon(130, 2, "bopping_coyote", 2, SIX, "The coyote jumps, a colour a limb", 63, 335, {8: 195}, "corners")
    s.icon(131, 0, "potted_saguaro", 3, ("green", "yellow", "cyan", "blue", "purple", "red"), "The cactus and two notes", None, 330, {8: 195}, "posts")
    s.beams(131, 2.3, "dust_devils", W, W, 1.7, 1)
    s.beams(132, 0, "rattles", W, W, 2, 2)
    s.icon(132, 2.1, "maraca_rattler", 0, SIX, "The rattlesnake, every colour", None, 330, {11: 215})
    s.logo(133, 1, "knot_rainbow", SIX[:2], {8: 195}, 64)
    s.beams(134, 0, "lamps_passing", W, W, 2, 0)
    s.icon(134, 2, "bowling_armadillo", 1, SIX, "The armadillo, all stripes", 64, 330, {11: 215})
    s.icon(135, 0, "string_glitterball", 1, SIX, "The mirror ball throws it all back", None, 335, {8: 195})
    s.beams(135, 2.3, "tube_buzz", W, W, 1.7, 1)
    s.beams(136, 0, "arrow_chase", W, W, 2, 2)
    s.icon(136, 2, "chrome_stool", 1, SIX, "The stool, flat out", None, 330, {8: 200}, "corners")
    s.title(137, 1.1, 65)
    s.beams(138, 0, "tumbleweeds", W, W, 2, 0)
    s.icon(138, 2.1, "mesa_saucer", 1, SIX, "Even the saucer is back", 65, 330, {8: 185})
    s.icon(139, 0.1, "wire_owl", 1, SIX, "The owl has seen it all", None, 330, {8: 190})
    s.beams(139, 2.4, "moon_climb", W, W, 1.6, 2)
    s.beams(140, 0, "cactus_arms", W, W, 2, 0)
    s.icon(140, 2.2, "coyote_and_cactus", 1, ("yellow", "red", "cyan", "purple", "green", "blue"), "The two of them, arm in arm", None, 330, {8: 185})
    s.logo(141, 1.2, "wall_outline", SIX[:2], {8: 190}, 66)
    s.beams(142, 0, "blinds", W, W, 2, 0)
    s.icon(142, 2.1, "jumping_trio", 1, SIX, "All in the air", 66, 335, {8: 195})
    s.icon(143, 0.2, "frothing_tumbler", 1, SIX, "Everything froths over", None, 330, {8: 190})
    s.beams(143, 2.5, "cactus_flower", W, W, 1.5, 1)
    s.rainbow = False


def _lights_out(s: Score) -> None:
    """Bars 144-150: the drums alone. The sign goes out two letters at a time, on the clap; the credit, the title, the sun, asleep."""
    s.beams(144, 0, "white_lines", B, V, 2, 0)
    s.pic(144, CLAP, "The sign: all five, one last time", diner_sign(5), {11: 130}, None, "sign", "DINER")
    s.beams(145, 0.3, "tube_buzz", V, B, 1.7, 0)
    s.pic(145, CLAP, "The sign: three left", diner_sign(3), {11: 140}, None, "sign", "DIN")
    s.pic(146, CLAP, "The sign: one left", diner_sign(1, tube="blue"), {11: 125}, None, "sign", "D")
    s.pic(147, 1.6, f"Credit: {MAKER}, on the bill", leaning(MAKER, ("white",), 130, 300, 96) + _lines([[[-334, 120], [334, 120], [334, -120], [-334, -120], [-334, 120]]], "purple"), {11: 112}, None, "credit", MAKER)
    s.titles = 14
    s.title(148, 2.4)
    s.hour(149, 1.8, 6, None, ("purple", "white", "blue"))
    s.icon(150, 1.0, "curled_coyote", 0, ("white", "purple", "yellow"), "Asleep, with the sun up", None, 310)
    s.dark(bar(END), "dark on the last note")


PARTS = (_ridge, _sign, _hook, _refrain, _verse_one, _awake, _in_the_air, _refrain_two, _guest, _verse_two, _scene, _quiet, _peak, _lights_out)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 8) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    page = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
