"""Hands on the Wheel, ScHoolboy Q with A$AP Rocky: an octopus is the captain, and will not keep its hands on the helm.

    .venv/bin/python -m shows.tracks.hands_on_the_wheel             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.hands_on_the_wheel --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.hands_on_the_wheel --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.hands_on_the_wheel --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/hands-on-the-wheel.mp3, 197.132 s decoded, the row's own length)
  Tempo    Combs over the low end, the clap and the hats each peak at 128.00, and at 64.00 for the drum loop. (tools.beatgrid said 85.3: two
           thirds of it.) The clap falls on every other beat of the 64, so 64 is what the room nods to: a bar here is 3.750 s, a beat 0.9375 s.
  Bar one  0.022 s, so bar n starts at 0.022 + 3.75 n. The clap's attack sits 0.022 s after beats 1, 1.75, 2.25, 3 and 3.75 (the median over bars 8-51,
           the middle half within 8 ms), the low end lands on the bar line at 4, 8, 12, 20, 24, 36 and 40, and the last chord is cut on bar 52 (195.0 s).
  Drums    One bar, over and over. Low hits on 0, .25, 1.5, 2, 2.5, 2.75, 3 and 3.25; the clap on 1, 1.75, 2.25, 3 and 3.75. The lists step on those.
  Holes    The low end stops just after bar 3 begins: the sample is alone until 4. In 4-6, 20-22 and 36-38 there is bass but no clap; 7, 23 and 39
           end in a drum fill from beat 2.25. The drums stop on beat 3 of 31, and thin out on beat 3 of 47. So the real drops are 4, 8, 24, 32, 40 and 48.
  Voice    The sampled refrain, on spectrograms of 4-7, 21 and 23: its first word on beat 0.05, the last one from 1.1 to 2.0 (its note slides up at 1.55),
           the shouted answer from 2.3 to 3.7. In bars 7, 23 and 39 there is no answer: the last word is held to beat 3. In the verses a line starts by beats
           0 and 2 and its rhyme falls on 1.5 and 3.5 (seen in 8-10, 12, 14, 15, 24-26, 28, 29, 31, 40, 41, 43, 45, 47). The page's own timings are 0.7-0.9 s early.
           Not certain: words inside a rapped line, and the refrain in 16-19, 32-35 and 48-51, sung over itself (a quarter to half a beat).

  bars     what is heard                      what is seen
  0-3      the sample, chanted                HAZE ONLY: fog. Sheets, a lamp turning, a swell; the moon at two in the morning; dark
  4-7      the title, four times, bass        DROP. The Captain at the helm; every time the crowd answers, all its hands come off. FILL
  8-15     Q's verse, full drums              DROP. STARBOARD, green: out of harbour: a lifebuoy, a Q for a helm with gulls round it, a compass, full ahead, a sea dog,
                                              a sail let down, the crow's nest, a flare, a duck, buoys, a crate of fish, the tug, a wall of water, a monster, an iceberg, the anchor
  16-19    the refrain over the drums         White and green: a bell buoy, the lifebuoy, a whale (built-in), the ship's bell struck once and then twice, a shell at the ear
  20-23    the title, four times              The helm comes off: it rolls away, the Captain runs after it, and comes back with it as a hoop. FILL
  24-31    Rocky's verse, full drums          DROP. PORT, red: a bridge goes up, a seahorse, dolphins, a chest, a fish on a bicycle, a submarine, two jellyfish, an eel; one little fish,
                                              then two, four, six, then the big fish they make, and what was inside it; a crab in shades; the Captain rowing after the sun
  32-35    the refrain over the drums         DROP. The octopus (built-in), the buoy again, the bell, the moon
  36-39    the title, four times              HAZE LEADS: the fog is back: the crab steers, a gull steers, everybody lets go; then all hands on. FILL
  40-47    Q again, full drums                DROP. Both lamps, red and green: flags counted up the mast, a hermit crab moves house, a turtle hatches, a clef, hard to starboard, swordfish,
                                              a clown on a drum, eight oars, a diver, the tug aground, paper boats, a pufferfish, a shell telephone, a tug of war
  48-49    the refrain, everything in         PEAK, DROP, THE ONLY RAINBOW: the title and the Captain's dance
  50-52    the refrain, then one last chord   White and green: two credits on two hulls, the tug tied up, eight arms wave, the Captain asleep; dark

THE LEAD is the Captain, a spoked wheel with eight handles in front of eight arms. THE MOTIF is the helm: in its hands, spinning free, rolling, a hoop, the letter Q,
inside the big fish, round the A-Knot, and last with every hand in the crew on it.
A LINE THAT KEEPS COMING BACK: `the_title(k)` prints the title twelve ways (eleven sung, one for the peak). Call and answer: the title lands on its last word, the hands fly on the shout.
COLOUR: fog is white with a little cyan. Red is port and Rocky, green is starboard and Q, as on a ship; both lamps in the last verse. Three at most, but for PEAK to CALM.
TYPE: Futural, upright and set wide like the name on a stern. Its frames only ever bend: a word that turns reads backwards.
NOT the other sea shows: no storm and no lighthouse to save anyone. A comedy, with a crew.
WORDS: the page is optional, read at runtime; WORDS lets six plain words through by digest. Pictures and times are the same without it.
Lines about drink, drugs or bed get the sea instead: buoys, a bell, jellyfish, little fish. Nobody is ill, and nobody but an octopus steers. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m
from ..lyrics import Slot

TITLE = "Hands on the Wheel (feat. Asap Rocky)"
ARTIST = "ScHoolboy Q, A$AP Rocky"
AUDIO = "music/hands-on-the-wheel.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "hands-on-the-wheel-lyrics.txt"
DURATION = 197.132

BPM = 64.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.022
END = 52                                      # the last chord is cut on this bar line; its tail rings for 1.9 s
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop out of a hole in the music
HUSH = 0.4                                    # the dark a drum fill ends on, before a drop out of a fill
G = m.Grid(BPM)

SECTIONS = ((-1, "fog"), (4, "title 1: hands off"), (8, "verse 1: starboard"), (16, "refrain 1"), (20, "title 2: the helm gets away"), (24, "Rocky: port"),
            (32, "refrain 2"), (36, "title 3: all hands"), (40, "verse 3: both lamps"), (48, "RAINBOW"), (50, "tied up"))
HOLES, FILLS = (4, 32, 48), (8, 24, 40)       # the drops: out of a hole in the music, and out of a drum fill
DROPS = tuple(sorted(HOLES + FILLS))
PEAK, CALM = 48, 50                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("hands-on-the-wheel")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(17, 1.25): ("prog:animation_a:32", 3.4), (33, 1.25): ("prog:animation_a:36", 3.4)}       # (bar, beat): (a whale / an octopus, how many beats)
WORDS_OF_TITLE = ("HANDS ON", "THE WHEEL")
MAKER, GUEST = "SCHOOLBOY Q", "A$AP ROCKY"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

FOG, STARBOARD, PORT, LAMPS = ("white", "cyan", "white"), ("green", "white", "red"), ("red", "white", "green"), ("white", "red", "green")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 3: both lamps' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.2f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts -----------------------------------------------------------------

_halves = lambda first, bars: [(n, b) for n in range(first, first + bars) for b in (0.0, 2.0)]       # two rapped lines a bar
_whole = lambda first: [(n, 0.05) for n in range(first, first + 4)]                                   # the sample: a line a bar
ONSETS = (*_whole(0), *_whole(4), *_halves(8, 8), *_halves(16, 4), *_whole(20),
          (24, 0.5), (24, 2.2), (25, 0.3), (25, 2.2), (26, 0.0), (26, 2.0), (27, 0.0), (27, 2.0), (27, 3.8), (28, 1.6), (29, 0.0), (29, 2.0), (30, 0.0), (31, 0.0),
          *_halves(32, 4), *_whole(36), *_halves(40, 8), *_halves(48, 4), (51, 3.7), (52, 1.0))
CALL, ANSWER = 1.15, 2.4                      # the beats the title's last word and the shouted answer are drawn by

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {3: (-2, "e83664255c69"), 23: (-2, "106a5842fc5f"),
         65: (-1, "8b5b9db0c13d"), 67: (-1, "27042f4e6eca"), 73: (-1, "b755cb248c3c"), 74: (-1, "f4debdb7ab7d")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 2, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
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


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail, 2 a third colour --------------

_arc, _all = icons.arc, icons.arrange


def _ring(x: float, y: float, r: float, n: int = 8, ry: float | None = None) -> list:
    return _arc(x, y, r, r if ry is None else ry, 90, 450, n)


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _box(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _sea(y: float, k: int = 0, x0: float = -100, x1: float = 100, n: int = 8, a: float = 7) -> list:
    """A line of choppy water."""
    return [[x0 + (x1 - x0) * i / n, y + (a if (i + k) % 2 else -a)] for i in range(n + 1)]


def _wheel(x: float, y: float, r: float, turn: float = 0, n: int = 12, hub: bool = False) -> list:
    """The helm: a rim and four beams right across it, whose ends are the eight handles."""
    out = [(0, _ring(x, y, r, n)), *[(1, _ray(x, y, turn + 45 * i, -1.36 * r, 1.36 * r)) for i in range(4)]]
    return out + ([(0, _ring(x, y, r * 0.3, 6))] if hub else [])


def _arm(x: float, y: float, a: float, curl: float, reach: float = 88) -> list:
    """One arm, curling as it goes out."""
    return [[x + r * reach * math.cos(math.radians(a + curl * t)), y + r * reach * math.sin(math.radians(a + curl * t))] for r, t in ((0.3, 0), (0.62, 0.15), (0.92, 0.5), (0.86, 0.95))]


def _head(x: float, y: float, s: float = 1.0, mood: str = "smile", cap: float = 0) -> list:
    """The Captain's head: a round dome, two eyes and a flat cap (`cap` lifts it off)."""
    at = lambda pts: [[x + s * a, y + s * b] for a, b in pts]
    out = [(0, at([(-22, -28), (-46, -2), (-48, 26), (-32, 46), (32, 46), (48, 26), (46, -2), (22, -28)])), (2, at([(-34, 50 + cap), (-48, 68 + cap), (48, 68 + cap), (34, 50 + cap)])), (2, at([(-44, 47 + cap), (44, 47 + cap)]))]
    if mood == "sleep":
        return out + [(1, at([(e * 24, 8), (e * 8, 8)])) for e in (-1, 1)]
    out += [(1, _ring(x + s * e * 16, y + s * 10, s * (11 if mood == "oh" else 8), 4)) for e in (-1, 1)]
    return out + [(1, at([(-10, -8), (0, -16), (10, -8)]) if mood == "smile" else at([(-7, -12), (0, -4), (7, -12), (0, -20), (-7, -12)]))]


def _captain(k: int = 0) -> list:
    """The Captain: 0 steering, 1 hands off, 2 and 3 dancing one way and the other, 4 waving goodbye, 5 asleep."""
    k %= 6
    if k == 0:
        arms = [[(-26, 18), (-64, 14), (-84, -14), (-60, -40)], [(-20, 12), (-44, -2), (-42, 4)], [(-32, 26), (-92, 26), (-100, -48), (-66, -88), (-42, -82)]]
        return _wheel(0, -42, 42, 0, 10) + _head(0, 34, 0.86) + [(0, [[s * x, y] for x, y in a]) for a in arms for s in (-1, 1)]
    if k == 1:
        return _head(0, -2, 0.95, "oh", 24) + [(0, _arm(0, -30, a, c, 104)) for a, c in ((4, 34), (30, 20), (176, -34), (150, -20), (-24, 40), (204, -40), (-56, 44), (236, -44))]
    if k in (2, 3):
        s = 1 if k == 2 else -1
        arms = ((28, 26), (0, 40), (184, 44), (158, 50), (-34, -40), (-66, 40), (-108, -36), (-142, -44))
        return _all(_head(0, 4, 0.92), turn=-9 * s) + [(0, [[s * p[0], p[1]] for p in _arm(0, -20, a, c, 98)]) for a, c in arms]
    if k == 4:
        return _head(0, -14, 0.92) + [(0, _arm(0, -34, a, c, 112)) for a, c in ((2, 40), (30, 26), (178, -40), (150, -26), (-26, 40), (206, -40), (-62, 40), (242, -40))]
    return _head(0, 0, 0.92, "sleep") + [(0, _arm(0, -24, a, c, 84)) for a, c in ((-12, -40), (-42, -30), (-70, -30), (192, 40), (222, 30), (250, 30))] + \
        [(1, [[x, y + r], [x + r, y + r], [x, y], [x + r, y]]) for x, y, r in ((52, 40, 14), (72, 64, 20))]


def _helm(k: int = 0) -> list:
    """The helm by itself: 0 square on, 1 hard over, 2 rolling away, wind behind it."""
    k %= 3
    if k < 2:
        return _wheel(0, 0, 68, (0, 22)[k], 16, True) + [(2, _ring(0, 0, 50, 8))]
    return _wheel(26, 6, 50, 12, 14, True) + [(2, [[x, y], [x + w, y]]) for x, y, w in ((-100, 40, 50), (-92, 10, 34), (-100, -20, 48))] + [(2, [[-100, -64], [100, -64]])]


def _hoop(k: int = 0) -> list:
    """The Captain chasing the helm; then with it round its middle, as a hoop."""
    if k % 2:
        return _head(0, 26, 0.8) + [(0, _arm(0, 0, a, c, 92)) for a, c in ((28, 40), (152, -40), (-55, 30), (-125, -30), (-88, 40))] + \
            [(1, _arc(0, -14, 84, 24, 160, 380, 10)), *[(1, _ray(0, -14, d, 84, 104)) for d in (0, 180)], *[(1, [[x, -36], [x * 1.16, -50]]) for x in (-44, 0, 44)]]
    run = _all(_head(0, 0, 0.62, "oh") + [(0, _arm(0, -18, a, c, 60)) for a, c in ((8, 40), (-20, 40), (-60, 40), (-100, 40), (-140, 40))], dx=-52, dy=-2)
    return run + _wheel(58, -26, 30, 14, 9) + [(2, [[-100, -74], [100, -74]])]


def _relief(k: int = 0) -> list:
    """Somebody else at the helm: 0 a crab, 1 a gull standing on it, 2 the crab, the gull and a fish, everyone at once."""
    k %= 3
    if k == 0:
        claws = [(2, [[s * 34, 36], [s * 74, 26], [s * 60, -6], [s * 48, -28]]) for s in (-1, 1)]
        return _wheel(0, -40, 42) + [(2, _arc(0, 34, 46, 26, 0, 360, 9))] + claws + [(2, [[s * 14, 58], [s * 16, 74]]) for s in (-1, 1)] + [(1, _ring(s * 16, 82, 8, 4)) for s in (-1, 1)] + [(2, [[s * 40, 48], [s * 72, 60], [s * 82, 40]]) for s in (-1, 1)]
    if k == 1:
        gull = [(2, [[-46, 40], [-30, 58], [2, 58], [14, 76], [34, 82], [44, 68], [36, 40], [10, 18], [-20, 20], [-46, 40]]), (1, [[43, 72], [66, 64], [43, 60]]), (2, _ring(30, 70, 3, 3)), (1, [[-6, 20], [-6, 6]]), (1, [[12, 20], [12, 6]])]
        return _wheel(0, -42, 46, 10) + gull + [(2, [[-20, 46], [-4, 34], [14, 46]])]
    return _wheel(0, -8, 44, 0) + [(2, _arc(x, y, 20, 18, a, a + 290, 7) + [[x, y]]) for x, y, a in ((-76, 38, 100), (76, 38, 150))] + [(2, [[s * 60, 24], [s * 44, 12]]) for s in (-1, 1)] + \
        [(2, [[-20, 74], [0, 88], [22, 74], [0, 62], [-20, 74], [-34, 86], [-34, 62], [-20, 74]]), (2, [[0, 62], [0, 50]])] + [(2, [[s * 26, -92], [s * 34, -70], [s * 28, -48]]) for s in (-1, 1)] + [(2, _arc(0, -92, 26, 16, 180, 0, 5))]


def _buoyring(k: int = 0) -> list:
    """A lifebuoy: 0 square on, its line looped round it, 1 floating, someone's cap in the middle."""
    if k % 2:
        return [(0, _arc(0, -20, 84, 38, 0, 360, 14)), (0, _arc(0, -14, 44, 17, 0, 360, 9)), *[(1, [[s * 44, -10], [s * 84, -12]]) for s in (-1, 1)], (2, [[-22, -6], [-26, 18], [26, 18], [22, -6]]), (2, [[-34, -8], [34, -8]]), (1, _sea(-72)), (1, _sea(-92, 1, -70, 70, 6))]
    return [(0, _ring(0, 0, 80, 16)), (0, _ring(0, 0, 44, 10)), *[(1, _ray(0, 0, d, 44, 80)) for d in (35, 55, 125, 145, 215, 235, 305, 325)], *[(2, _arc(0, 0, 98, 98, a, a + 50, 3)) for a in (65, 155, 245, 335)]]


def _queue(k: int = 0) -> list:
    """A capital Q that is a helm, and gulls coming to it from both sides."""
    flap = (10, -8)[k % 2]
    gulls = [(2, [[x - 16, y + flap], [x, y], [x + 16, y + flap]]) for x, y in ((-84, 58), (-92, 4), (-80, -50), (84, 62), (94, 10), (56, 90), (-52, 90))]
    return [(0, _ring(0, 0, 56, 14)), *[(1, _ray(0, 0, d + 11 * (k % 2), -38, 38)) for d in (0, 60, 120)], (0, [[18, -22], [44, -50], [74, -80]])] + gulls


def _rose(k: int = 0) -> list:
    """A compass: 0 its needle swinging about, 1 steady on north."""
    turn = (52, 0)[k % 2]
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    at = lambda pts: [[x * c - y * s, x * s + y * c] for x, y in pts]
    out = [(1, _ring(0, -8, 80, 16)), (0, [[p[0], p[1] - 8] for p in at([(0, 66), (-15, 0), (15, 0), (0, 66)])]), (2, [[p[0], p[1] - 8] for p in at([(-15, 0), (0, -62), (15, 0)])]), *[(1, _ray(0, -8, d, 68, 80)) for d in (0, 45, 135, 180, 225, 270, 315)]]
    return out + ([(0, [[-10, 78], [-10, 100], [10, 78], [10, 100]])] if k % 2 else [(2, _arc(0, -8, 96, 96, a, a + 34, 3)) for a in (20, 200)])


def _telegraph(k: int = 0) -> list:
    """The engine-room telegraph: its lever at stop, then thrown right over to full ahead."""
    a = (90, 22)[k % 2]
    out = [(1, _ring(0, 24, 66, 14)), (1, [[-18, -40], [-26, -92], [26, -92], [18, -40]]), *[(2, _ray(0, 24, d, 44, 66)) for d in (36, 72, 108, 144)], (0, _ray(0, 24, a, 0, 92)), (0, _ring(92 * math.cos(math.radians(a)), 24 + 92 * math.sin(math.radians(a)), 9, 5)), (1, _ring(0, 24, 10, 5))]
    return out + ([(0, _arc(0, 24, 78, 78, 84, 40, 4)), (0, [[74, 74], [58, 76], [60, 60]])] if k % 2 else [])


def _seadog(k: int = 0) -> list:
    """An old sea dog in a flat cap: 0 looking out, 1 barking."""
    out = [(0, [[-46, 34], [-52, -20], [-30, -62], [0, -76], [30, -62], [52, -20], [46, 34]]), *[(0, [[s * 46, 34], [s * 82, 16], [s * 84, -34], [s * 58, -30], [s * 50, 2]]) for s in (-1, 1)], (2, [[-50, 40], [-44, 74], [44, 74], [50, 40]]), (2, [[-62, 38], [62, 38]]),
           *[(1, _ring(s * 22, 12, 7, 4)) for s in (-1, 1)], (1, [[-14, -16], [14, -16], [0, -32], [-14, -16]])]
    return out + ([(1, [[-20, -40], [-12, -64], [12, -64], [20, -40], [-20, -40]]), *[(2, [[s * 92, y], [s * 100, y + 14]]) for s in (-1, 1) for y in (44, 66)]] if k % 2 else [(1, [[-24, -40], [0, -48], [24, -40]])])


def _sail(k: int = 0) -> list:
    """A square sail: 0 rolled up under its yard, 1 let right down and full of wind."""
    hull = [(1, [[-74, -58], [-52, -90], [52, -90], [80, -54], [-74, -58]]), (1, [[0, -56], [0, 98]]), (1, [[-66, 74], [66, 74]])]
    if k % 2:
        return hull + [(0, [[-62, 72], [-50, 20], [-66, -36], [0, -22], [66, -36], [76, 20], [62, 72]]), (0, [[-54, 22], [10, 32], [75, 22]]), (2, [[0, 98], [30, 90], [0, 84]])]
    return hull + [(0, [[-62, 72], [-56, 58], [-36, 64], [-18, 56], [0, 64], [18, 56], [36, 64], [56, 58], [62, 72]]), *[(2, [[x, 74], [x, 56]]) for x in (-36, 36)], (2, [[-62, 58], [-62, 10]]), (2, [[62, 58], [62, 10]])]


def _nest(k: int = 0) -> list:
    """The Captain in the crow's nest: half way up the mast, then right at the top, looking out."""
    y = (-34, 24)[k % 2]
    out = [(1, [[0, -98], [0, y - 28]]), (1, [[-34, -98], [0, y - 28], [34, -98]]), *[(1, [[-w, v], [w, v]]) for w, v in (((25, -76), (17, -50)) if k % 2 else ((17, -82),))], (1, [[-34, y], [-26, y - 28], [26, y - 28], [34, y], [-34, y]])]
    out += _all(_head(0, 0, 0.62), dy=y + 18)
    if k % 2:
        return out + [(2, [[22, 48], [78, 62], [82, 48], [24, 40]]), (0, [[-26, 26], [-60, 40], [-66, 62]]), *[(2, _ray(88, 58, d, 4, 14)) for d in (40, 350)]]
    return out + [(1, [[0, 38], [0, 100]]), (2, [[0, 100], [30, 90], [0, 80]]), (0, [[24, y + 2], [60, y + 16], [70, y + 40]]), (0, [[-24, y + 2], [-60, y + 16], [-70, y + 40]])]


def _flare(k: int = 0) -> list:
    """A flare over the water: a spark going up from a little boat, then the whole sky lit."""
    boat = [(1, [[-30, -74], [-20, -92], [20, -92], [30, -74], [-30, -74]]), (1, _sea(-98, 0, -100, -40, 4, 4)), (1, _sea(-98, 0, 40, 100, 4, 4))]
    if k % 2:
        return boat + [(0, _ray(0, 26, 30 * i, (18, 26)[i % 2], (72, 54)[i % 2])) for i in range(12)] + [(2, [[x, y], [x + 5, y - 8]]) for x, y in ((-66, -28), (-30, -48), (34, -46), (70, -26))]
    return boat + [(2, [[4, -70], [-6, -44], [6, -20], [-4, 4]]), *[(0, _ray(-2, 24, 60 * i, 4, 18)) for i in range(6)]]


def _duck(k: int = 0) -> list:
    """A rubber duck on the swell, tipping one way and then the other."""
    k %= 2
    bird = [(0, [[-66, -4], [-52, -40], [40, -40], [62, -8], [48, 14], [52, 40], [36, 66], [6, 66], [-10, 42], [-2, 16], [-34, 8], [-66, 22], [-66, -4]]), (2, [[50, 44], [80, 36], [50, 28]]), (1, _ring(26, 46, 5, 4)), (1, [[-30, -6], [-10, -22], [20, -18], [26, 0]])]
    return _all(bird, turn=(12, -12)[k], dy=(12, 18)[k]) + [(1, _sea(-44, k, n=10, a=9)), (1, _sea(-72, 1 - k, -80, 80, 8, 8))]


def _buoys(k: int = 0) -> list:
    """Three buoys in a row, bobbing out of step."""
    out = []
    for i, x in enumerate((-64, 0, 64)):
        y, lean = (18, -12)[(i + k) % 2], (9, -9)[(i + k) % 2]
        out += _all([(0, [[-24, -30], [-12, 26], [12, 26], [24, -30], [-24, -30]]), (1, [[-18, -4], [18, -4]]), (2, _ring(0, 38, 9, 5))], turn=lean, dx=x, dy=y)
    return out + [(1, _sea(-46, k, n=12, a=8))]


def _crate(k: int = 0) -> list:
    """A crate of fish coming aboard on a hook; higher on the second step, a fish jumping out."""
    y = (-34, -10)[k % 2]
    fish = lambda x, v, t: _all([(1, [[-20, 0], [0, 12], [18, 0], [0, -12], [-20, 0], [-34, 10], [-34, -10], [-20, 0]])], turn=t, dx=x, dy=v)
    out = [(0, [[-56, y], [-48, y - 50], [48, y - 50], [56, y], [-56, y]]), (0, [[-52, y - 25], [52, y - 25]]), (2, [[-56, y], [0, y + 66], [56, y]]), (2, [[0, 100], [0, y + 76]]), (2, _arc(0, y + 70, 9, 9, 90, 330, 5)), *fish(-20, y + 12, 60), *fish(22, y + 12, 118)]
    return out + (fish(76, 44, 40) if k % 2 else [(1, _sea(-96, 0, -90, 90, 6, 4))])


def _tug(k: int = 0) -> list:
    """The Captain's tug: 0 under way, puffing, 1 up on a swell, 2 tied up at the quay, lamps lit."""
    k %= 3
    puff = [(2, _ring(x, y, r, 6)) for x, y, r in ((14, 72, 10), (-10, 88, 14))]
    boat = [(0, [[-86, -20], [-70, -58], [66, -58], [94, -10], [-86, -20]]), (0, [[-30, -16], [-30, 24], [42, 24], [42, -13]]), (1, _box(9, 8, -10, 6)), (1, _box(9, 8, 20, 6)), (1, [[2, 24], [2, 54], [24, 54], [24, 24]]), (1, [[2, 40], [24, 40]]), (2, [[62, -12], [62, 24]])]
    if k == 2:
        return boat + [(2, [[-86, -20], [-98, -4], [-100, 14]]), (1, _sea(-72, 0, -76, 100, 8, 5)), (1, [[-100, -90], [-100, 14], [-88, 14]]), *[(2, _ray(62, 32, d, 6, 16)) for d in (0, 60, 120, 180)]]
    return _all(boat + puff, turn=(0, 14)[k], dy=(0, 8)[k]) + [(1, _sea(-68, k, n=10) if k == 0 else [[-100, -92], [-60, -80], [-20, -62], [30, -50], [70, -54], [100, -70]])]


def _wall(k: int = 0) -> list:
    """A wall of water with the tug on top of it; then the same wave breaking, the tug sliding down."""
    k %= 2
    boat = [(0, [[-22, 2], [-16, -10], [16, -10], [24, 4], [-22, 2]]), (0, [[-8, 3], [-8, 14], [8, 14], [8, 3]])]
    crest = [[-100, -90], [-70, -62], [-46, -10], [-20, 40], [14, 66], [50, 66], [74, 46], [76, 22], [58, 10], [44, 20], [46, 34]]
    x, y, t = ((4, 78, 10), (-46, 24, 62))[k]
    out = [(1, crest), (1, [[44, 6], [30, -24], [34, -64], [56, -90]]), (2, [[-52, -70], [-26, -22], [2, 14]]), (2, [[-16, -78], [0, -40], [18, -14]])] + _all(boat, scale=1.2, turn=t, dx=x, dy=y)
    return out + ([(2, [[a, b], [a + 8, b - 8]]) for a, b in ((84, 74), (92, 50), (64, 84))] if k else [])


def _nessie(k: int = 0) -> list:
    """A friendly sea monster, three humps: 0 swimming by, 1 further on, looking round, the Captain's cap on its head."""
    k %= 2
    neck = [[24, -40], [30, 10], [26, 44], [36, 66], [60, 70], [78, 56], [58, 46], [52, 30], [56, 4], [64, -40]]
    out = [(0, neck), (1, _ring(50, 58, 4, 4)), (0, _arc(-14, -40, 26, (34, 24)[k], 180, 0, 6)), (0, _arc(-64, -40, 20, (18, 30)[k], 180, 0, 5)), (0, [[-92, -40], [-98, -8], [-84, -16]]), (1, _sea(-54, k, n=10))]
    return out + ([(2, [[34, 72], [34, 90], [62, 92], [62, 74]]), (2, [[24, 70], [72, 74]])] if k else [(2, [[80, 84], [92, 96]]), (2, [[88, 66], [100, 68]])])


def _berg(k: int = 0) -> list:
    """An iceberg with the sun on its side; then most of it gone, dripping."""
    if k % 2:
        return [(0, [[-46, -40], [-30, -14], [-8, -4], [10, -16], [30, -12], [44, -40]]), (1, _sea(-44, 0, n=10)), (0, [[-34, -52], [-14, -76], [16, -70], [32, -52]]), *[(2, _ray(-4, 58, d, 34, 54)) for d in range(0, 360, 45)], (2, _ring(-4, 58, 24, 9)), *[(1, [[x, y], [x, y - 10]]) for x, y in ((-24, -20), (24, -20))]]
    return [(0, [[-62, -34], [-44, 22], [-20, 34], [2, 78], [22, 40], [40, 28], [58, -34]]), (0, [[-20, 34], [-8, 2], [22, 40]]), (0, [[-8, 2], [6, -34]]), (1, _sea(-38, 0, n=10)), (0, [[-54, -46], [-30, -88], [18, -94], [50, -46]]), (2, _ring(76, 74, 16, 7)), *[(2, _ray(76, 74, d, 22, 34)) for d in (180, 215, 250, 290)]]


def _anchor(k: int = 0) -> list:
    """The anchor hauled up on its chain, weed on it; then higher, two arms helping."""
    y = (-14, 8)[k % 2]
    out = [(0, [[0, y + 36], [0, y - 62]]), (0, [[-28, y + 18], [28, y + 18]]), (0, [[-66, y - 20], [-54, y - 50], [0, y - 66], [54, y - 50], [66, y - 20]]), (0, [[-78, y - 34], [-66, y - 18], [-50, y - 28]]), (0, [[78, y - 34], [66, y - 18], [50, y - 28]]), (0, _ring(0, y + 46, 11, 7))]
    out += [(1, _ring(0, v, 9, 5, 12)) for v in range(y + 68, 100, 20)]
    return out + ([(2, [[-100, 70], [-60, 82], [-28, 60], [-12, 74]]), (2, [[100, 56], [60, 70], [30, 42], [12, 56]])] if k % 2 else [(2, [[-54, y - 50], [-46, y - 70], [-56, y - 84]]), (2, [[26, y - 60], [32, y - 76], [24, y - 86]])])


def _bellbuoy(k: int = 0) -> list:
    """A bell buoy leaning on the swell, ringing to one side and then the other."""
    s = (1, -1)[k % 2]
    buoy = [(0, [[-52, -44], [-40, -66], [40, -66], [52, -44], [-52, -44]]), (0, [[-36, -44], [-14, 52], [14, 52], [36, -44]]), (0, [[-24, 6], [24, 6]]), (2, [[-15, -22], [-10, 0], [10, 0], [15, -22], [-15, -22]]), (2, [[0, -22], [6, -32]]), (0, _ring(0, 64, 11, 6))]
    return _all(buoy, turn=-13 * s, dy=6) + [(1, _sea(-70, k, n=12, a=9)), *[(1, _arc(s * 10, 72, r, r, 60 - 90 * (s < 0) + 50 * (s < 0), 10 + (120 if s < 0 else 0), 3)) for r in (32, 50)]]


def _bell(k: int = 0) -> list:
    """The ship's bell: 0 struck once, 1 struck twice (count the marks), swinging the other way."""
    k %= 2
    s = (1, -1)[k]
    bell = [(0, [[-56, -34], [-40, -18], [-32, 28], [-14, 46], [14, 46], [32, 28], [40, -18], [56, -34], [-56, -34]]), (1, _ring(0, 54, 9, 5)), (1, [[0, -34], [0, -52]]), (1, _ring(0, -60, 9, 5))]
    out = _all(bell, turn=14 * s, dy=10) + [(1, [[-40, 86], [40, 86]])]
    out += [(2, _arc(s * 40, -10, r, r, 90 - 90 * s + 35, 90 - 90 * s - 35, 4)) for r in ((44,) if not k else (44, 60))]
    return out + [(2, [[x, -96], [x, -74]]) for x in ((0,) if not k else (-9, 9))]


def _conch(k: int = 0) -> list:
    """A shell held to an ear, and what it says coming out in rings."""
    ear = [(0, [[34, 60], [62, 72], [88, 52], [90, 16], [70, -14], [62, -46], [42, -52], [36, -34]]), (0, [[50, 40], [70, 48], [74, 22], [56, 4], [58, -16]])]
    shell = [(1, [[-46 + p[0], 6 + p[1]] for p in icons._coil(1.8, 4, 34, 14, 180)] + [[-60, -44], [-20, -40], [2, -14], [-6, 24], [-18, 26]]), (1, [[-80, 6], [-96, -18], [-60, -44]])]
    return ear + _all(shell, turn=(0, 10)[k % 2]) + [(2, _arc(-4, 0, r, r, -34, 34, 3)) for r in ((18, 30) if k % 2 else (18,))]


def _moon(k: int = 0) -> list:
    """The moon over still water at two o'clock: 0 a crescent, the ship's clock beside it, 1 full, on the sea, the tug crossing it."""
    if k % 2:
        return [(0, _ring(0, 22, 64, 16)), (1, _ring(-22, 42, 9, 5)), (1, _ring(24, 28, 12, 6)), (2, [[-24, -30], [-18, -42], [20, -42], [28, -28], [-24, -30]]), (2, [[-6, -29], [-6, -18], [10, -18], [10, -28]]), *[(1, [[-w, y], [w, y]]) for w, y in ((70, -54), (48, -68), (26, -82))], *[(1, _ray(x, y, 45, -7, 7)) for x, y in ((-88, 78), (90, 70))]]
    clock = [(1, _ring(44, -16, 46, 12)), (0, [[44, 14], [44, -16], [62, -6]]), *[(1, _ray(44, -16, d, 38, 46)) for d in (0, 90, 180, 270)]]
    return [(0, _arc(-46, 36, 42, 42, 70, 320, 9) + _arc(-30, 40, 32, 34, 300, 85, 6)), *clock, *[(2, _ray(x, y, d, -9, 9)) for x, y in ((40, 82), (-84, -34)) for d in (0, 60, 120)], (2, _sea(-86, 0, -90, 90, 8, 5))]


def _bridge(k: int = 0) -> list:
    """A swing-up bridge: 0 both halves up, the tug waiting, 1 coming down again."""
    a = (62, 14)[k % 2]
    out = []
    for s in (-1, 1):
        tip = [s * (72 - 66 * math.cos(math.radians(a))), -20 + 66 * math.sin(math.radians(a))]
        out += [(1, [[s * 60, -80], [s * 60, 46], [s * 92, 46], [s * 92, -80]]), (1, [[s * 56, 46], [s * 76, 70], [s * 96, 46]]), (0, [[s * 100, -20], [s * 72, -20], tip]), (2, [[s * 64, 40], tip])]
    return out + [(2, _sea(-86, k, n=8, a=6)), (0, [[-20, -58], [-14, -72], [14, -72], [20, -56], [-20, -58]]), (0, [[-6, -57], [-6, -46], [8, -46], [8, -57]])]


def _seahorse(k: int = 0) -> list:
    """A seahorse with a bow on: dressed up, and bowing."""
    body = [[30, 62], [54, 54], [52, 44], [26, 42], [14, 26], [30, 2], [28, -28], [6, -50], [4, -76], [24, -86], [34, -72], [22, -64]]
    back = [[30, 62], [6, 78], [-18, 66], [-22, 40], [-14, 18], [-22, -8], [-14, -38], [-4, -62]]
    out = [(0, body), (0, back), (1, _ring(12, 58, 5, 4)), (1, [[-18, 14], [-48, 28], [-50, -6], [-20, -8]]), *[(1, [[-16 + 2 * i, y], [18, y - 2]]) for i, y in enumerate((16, -4, -24))], (2, [[0, 78], [-22, 96], [-24, 74], [0, 78], [22, 98], [26, 80], [0, 78]])]
    return _all(out, turn=(0, -16)[k % 2], dx=4) + [(1, _ring(x, y, 5, 4)) for x, y in (((70, 70), (80, 88)) if k % 2 else ((74, 58), (66, 78)))]


def _dolphins(k: int = 0) -> list:
    """Two dolphins leaping together; then crossing over."""
    one = [(0, [[-70, -40], [-52, -2], [-16, 26], [22, 24], [48, 4], [70, -8], [50, -14], [22, -4], [-10, -4], [-42, -22], [-70, -40], [-90, -38], [-72, -56], [-64, -32]]), (0, [[-14, 26], [-22, 46], [4, 27]]), (1, _ring(38, 6, 3, 3))]
    if k % 2:
        two = _all(one, scale=0.8, dx=-14, dy=36) + [(2 if r == 0 else r, [[-p[0], p[1]] for p in s]) for r, s in _all(one, scale=0.8, dx=-14, dy=-10)]
    else:
        two = _all(one, scale=0.86, dx=-6, dy=40) + [(2 if r == 0 else r, s) for r, s in _all(one, scale=0.86, dx=8, dy=-14)]
    return two + [(1, _sea(-78, k, n=10))]


def _chest(k: int = 0) -> list:
    """A sea chest: 0 shut, the lock on it, 1 wide open and blazing."""
    base = [(0, _box(66, 28, 0, -46)), *[(1, [[x, -74], [x, -18]]) for x in (-42, 42)]]
    if k % 2:
        coins = [(2, _ring(x, y, 12, 6)) for x, y in ((-34, -6), (0, 2), (34, -6))]
        return base + [(0, [[-66, -18], [-78, 22], [-62, 46], [62, 46], [78, 22], [66, -18]])] + coins + [(1, _ray(0, 34, d, 26, 60)) for d in (35, 65, 90, 115, 145)]
    return base + [(0, [[-66, -18], [-66, 6], [-44, 32], [44, 32], [66, 6], [66, -18]]), *[(1, [[x, -18], [x, 31]]) for x in (-42, 42)], (2, _box(12, 13, 0, -22)), (2, _arc(0, -9, 9, 14, 180, 0, 4)), (1, _sea(-90, 0, -96, 96, 8, 5))]


def _bicycle(k: int = 0) -> list:
    """A fish on a bicycle, pedalling."""
    k %= 2
    x = 5 * k
    out = [(1, _ring(-52, -54, 30, 10)), (1, _ring(54, -54, 30, 10)), *[(1, _ray(c, -54, 40 * k + 20 + d, -30, 30)) for c in (-52, 54) for d in (0, 90)], (0, [[-52, -54], [-22, -10], [36, -10], [0, -54], [-52, -54]]), (0, [[54, -54], [34, 6], [52, 10]])]
    fish = [(2, [[-58 + x, 34], [-26 + x, 8], [22 + x, 14], [48 + x, 38], [22 + x, 64], [-26 + x, 64], [-58 + x, 34], [-88 + x, 60], [-84 + x, 10], [-58 + x, 34]]), (0, _ring(26 + x, 44, 5, 4)), (2, [[10 + x, 22], [48, 10]])]
    return out + fish + [(2, [[-12, 10], [(-14, 10)[k], -40 + 20 * k]])]


def _submarine(k: int = 0) -> list:
    """A submarine with a fish at each window: 0 below, 1 its periscope up, bubbles."""
    k %= 2
    y = (-6, 6)[k]
    out = [(0, [[-70, y], [-56, y + 28], [40, y + 28], [78, y + 14], [86, y], [78, y - 14], [40, y - 28], [-56, y - 28], [-70, y]]), (0, [[-20, y + 28], [-14, y + 52], [20, y + 52], [26, y + 28]]), (1, [[4, y + 52], [4, y + 76 + 10 * k], [24, y + 76 + 10 * k]]), *[(1, _ring(cx, y, 15, 8)) for cx in (-26, 22)],
           *[(2, [[cx - 7, y], [cx, y + 5], [cx + 7, y], [cx, y - 5], [cx - 7, y], [cx - 12, y + 4]]) for cx in (-26, 22)], (1, [[-70, y], [-84, y + (20, 8)[k]], [-84, y - (20, 8)[k]], [-70, y]])]
    return out + ([(2, _ring(-94, a, 5, 4)) for a in (44, 64)] + [(1, _sea(74, 0, 34, 100, 4, 4))] if k else [(1, [[-100, -72], [-40, -64], [10, -74], [60, -64], [100, -72]])])


def _jellies(k: int = 0) -> list:
    """Two jellyfish, one of each colour, rising past each other."""
    out = []
    for i, (x, role) in enumerate(((-48, 0), (48, 1))):
        y, w = (30, 0)[(i + k) % 2], (40, 34)[(i + k) % 2]
        out += [(role, _arc(x, y + 8, w, 46, 180, 0, 8) + [[x + w * 0.5, y], [x, y + 8], [x - w * 0.5, y], [x - w, y + 8]])]
        out += [(role, [[x + d, y - 2], [x + d + 9, y - 28], [x + d - 7, y - 52], [x + d + 5, y - 78]]) for d in (-24, 0, 24)]
        out += [(2, [[x + d, y + 22], [x + d, y + 28]]) for d in (-12, 12)]
    return out


def _eel(k: int = 0) -> list:
    """An electric eel: 0 minding its own business, 1 switched on."""
    k %= 2
    s = (1, -1)[k]
    out = [(0, [[-94, -10], [-66, s * 26], [-34, s * 22], [-4, s * -24], [30, s * -26], [58, 6], [84, 14], [96, 2], [82, -8], [62, -14], [34, s * -44], [-8, s * -42], [-38, s * 4], [-64, s * 8], [-94, -10]]), (1, _ring(80, 5, 4, 4))]
    bolt = lambda x, y, z: (2, [[x + 6 * z, y + 22 * z], [x - 8 * z, y + 2 * z], [x + 6 * z, y + 2 * z], [x - 6 * z, y - 22 * z]])
    return out + ([bolt(-60, 66, 1.2), bolt(4, 64, 1.5), bolt(62, 62, 1.2), bolt(-46, -66, 1.3), bolt(30, -10, 0.8), bolt(58, -68, 1.3)] if k else [(1, _ring(x, y, 5, 4)) for x, y in ((92, 36), (84, 56), (-70, -50))])


def _shoal(k: int = 0) -> list:
    """Little fish: 0 one, 1 two, 2 four, 3 six in the shape of something, 4 the big fish they make, 5 its mouth open, 6 what was inside: the helm."""
    k %= 7
    small = lambda x, y, s, r=0: (r, [[x + s * a, y + s * b] for a, b in ((-12, 0), (8, 12), (26, 0), (8, -12), (-12, 0), (-28, 11), (-28, -11), (-12, 0))])
    if k < 4:
        spots = {0: ((0, 0, 1.5),), 1: ((-34, 20, 1.4), (40, -22, 1.4)), 2: ((-52, 26, 1.1), (30, 46, 1.1), (56, -14, 1.1), (-20, -34, 1.1)),
                 3: ((-62, 0, 0.95), (-16, 40, 0.95), (-16, -40, 0.95), (34, 28, 0.95), (34, -28, 0.95), (70, 0, 0.95))}[k]
        return [small(x, y, s, i % 2) for i, (x, y, s) in enumerate(spots)] + [(2, _ring(x, y, 4, 4)) for x, y in ((86, 44), (92, 62))]
    if k == 6:
        return _wheel(36, 0, 40, 10) + [(2, [[-50, 34], [-76, 54], [-100, 40]]), (2, [[-50, -34], [-76, -54], [-100, -40]]), *[(2, [[x, y], [x + 26, y]]) for x, y in ((-54, 14), (-62, -8), (-48, -24))], *[(2, _ray(36, 0, d, 64, 82)) for d in (35, 0, -35, 70, -70)]]
    mouth = [[74, 16], [92, 4], [74, -4]] if k == 4 else [[66, 38], [90, 46], [48, 4], [88, -38], [60, -40]]
    body = [[-54, 0], [-24, 42], [28, 56], *mouth, [28, -56], [-24, -44], [-54, 0], [-94, 42], [-82, 0], [-94, -42], [-54, 0]]
    return [(0, body), (1, _ring(40, 30, 8, 5)), (2, [[-14, 0], [6, 16], [2, -16], [-14, 0]]), (1, [[-4, 50], [10, 76], [32, 56]]), *([small(-20, 18, 0.5, 2), small(8, -30, 0.5, 2)] if k == 4 else [(2, _ray(66, 2, d, 10, 34)) for d in (18, 0, -18)])]


def _shades(k: int = 0) -> list:
    """A crab in dark glasses, claws up, walking one way and then the other."""
    k %= 2
    s0 = (1, -1)[k]
    out = [(0, _arc(0, -20, 60, 34, 0, 360, 12)), (1, [[-44, 2], [44, 2]]), *[(1, [[s * 38, 2], [s * 34, -16], [s * 12, -16], [s * 8, 2]]) for s in (-1, 1)], (1, [[-18, -34], [0, -40], [20, -32]])]
    for s in (-1, 1):
        up = 18 if s == s0 else -16
        out += [(0, [[s * 54, -6], [s * 80, 12], [s * 72, 34 + up]]), (0, _arc(s * 70, 54 + up, 21, 21, 110, 400, 6) + [[s * 70, 52 + up]])]
        out += [(0, [[s * a, -48], [s * (a + 20), -58 - up * (0.5, -0.5)[i]], [s * (a + 26), -86]]) for i, a in enumerate((22, 44))]
    return out


def _chase(k: int = 0) -> list:
    """The Captain rowing after a smiling sun: behind it, then nearly there."""
    k %= 2
    x, sx = ((-52, 52), (-36, 56))[k]
    boat = _all([(0, [[-40, -20], [-26, -44], [26, -44], [42, -18], [-40, -20]]), *_head(0, 12, 0.6), (1, [[(-20, 20)[k], 6], [(16, -16)[k], -36], [(34, -36)[k], -60]])], dx=x, dy=-28)
    return boat + [(2, _ring(sx, 40, 28, 9)), (2, _arc(sx, 38, 14, 12, 200, 340, 3)), *[(2, _ray(sx, 40, 60 * i + 30 * k, 36, 48)) for i in range(6)], (1, _sea(-84, k, n=8))]


def _hoist(k: int = 0) -> list:
    """Flags counted up a mast: 0 one, 1 two, 2 three."""
    k %= 3
    out = [(1, [[-46, -96], [-46, 98]]), (1, [[-66, -96], [-26, -96]]), (1, _ring(-46, 98, 5, 4))]
    kinds = ((0, [[-46, 0], [-46, 44], [58, 40], [40, 22], [58, 2], [-46, 0]]), (2, [[-46, 0], [-46, 44], [66, 22], [-46, 0]]), (0, [[-46, 0], [-46, 44], [54, 40], [54, 4], [-46, 0]]))
    for i in range(k + 1):
        role, cloth = kinds[i]
        y = 46 - 54 * i
        out += [(role, [[a, b + y] for a, b in cloth]), (1, [[-22, y + 11], [-22, y + 32]] if i != 2 else [[-46, y + 22], [54, y + 22]])]
    return out + [(2, [[-46, 90], [-90, -90]])]


def _hermit(k: int = 0) -> list:
    """A hermit crab moving house: out of a small shell, into a big striped one."""
    legs = lambda x: [(0, [[x + a, -46], [x + a + 14, -56], [x + a + 16, -82]]) for a in (0, 18)]
    if k % 2:
        shell = [(1, [[-38 + p[0], 4 + p[1]] for p in icons._coil(2.1, 4, 58, 18, 210)] + [[-60, -62], [14, -58], [24, -10]])]
        body = [(0, _arc(48, -36, 22, 18, 0, 360, 9)), *[(0, [[x, -19], [x + 2, 14]]) for x in (40, 56)], *[(2, _ring(x + 2, 20, 7, 4)) for x in (40, 56)]]
        claw = [(0, [[69, -32], [78, -26]]), (0, _arc(88, -18, 12, 12, 250, 560, 6))]
        return shell + body + claw + [(0, [[x, -52], [x + 4, -80]]) for x in (38, 48, 58)] + [(2, _sea(-90, 0, n=8, a=4))]
    return [(2, _arc(-60, -56, 26, 26, 0, 300, 9) + [[-60, -56]]), *legs(4), (0, [[-10, -34], [0, -58], [36, -56], [46, -34], [34, -12], [6, -10], [-10, -34], [-34, -26], [-44, -40]]), (0, [[12, -10], [8, 20]]), (0, [[28, -12], [30, 22]]), (1, _ring(8, 26, 6, 4)), (1, _ring(31, 28, 6, 4)), (0, _arc(66, -26, 15, 15, 60, 350, 5)), (2, _sea(-90, 0, n=8, a=4)), *[(1, [[x, y], [x + 8, y + 10]]) for x, y in ((-30, 4), (-46, 12))]]


def _hatch(k: int = 0) -> list:
    """An egg on the beach with a crack in it; then a turtle on its way to the sea."""
    if k % 2:
        return [(0, _arc(-6, -34, 54, 58, 180, 0, 9)), (0, [[-60, -34], [48, -34]]), (1, [[-34, 10], [-18, -10], [12, -10], [26, 12]]), (1, [[-18, -10], [-26, -34]]), (1, [[12, -10], [20, -34]]), (0, [[46, -30], [64, 0], [88, 4], [96, -12], [80, -26], [48, -34]]), (1, _ring(82, -8, 4, 4)), *[(0, [[x, -34], [x - 12, -58], [x + 14, -58], [x + 16, -34]]) for x in (-46, 22)], (2, [[-92, -66], [-20, -72], [40, -66], [100, -76]])]
    return [(0, _arc(0, -10, 50, 70, -60, 240, 14)), (1, [[-50, -4], [-28, 14], [-12, -8], [8, 14], [24, -6], [50, 10]]), (2, [[-96, -70], [-50, -74], [0, -66], [50, -74], [96, -70]]), *[(1, _ray(0, 0, d, 78, 94)) for d in (40, 65, 115, 140)], (2, _ring(-72, -56, 8, 5)), (2, _ring(78, -52, 6, 4))]


def _clef(k: int = 0) -> list:
    """A treble clef on five lines of water, the lines rolling the other way on the second step."""
    clef = [[-20, -64], [-26, -80], [-10, -94], [8, -84], [6, -60], [-8, 48], [-2, 82], [12, 96], [20, 76], [10, 48], [-22, 18], [-42, -10], [-36, -38], [-8, -52], [24, -42], [32, -16], [16, 6], [-8, 2], [-16, -18], [-4, -30]]
    s = (1, -1)[k % 2]
    return [(0, clef), *[(1, [[-98, y], [-50, y + 7 * s], [0, y], [50, y - 7 * s], [98, y]]) for y in (44, 22, 0, -22, -44)], (2, _ring(62, (22, -10)[k % 2], 11, 6)), (2, [[73, (22, -10)[k % 2]], [73, (78, 46)[k % 2]], [88, (62, 30)[k % 2]]])]


def _starboard(k: int = 0) -> list:
    """The green lamp on the right, and which way that is: the arrow longer on the second step."""
    x = (30, 66)[k % 2]
    return [(0, [[-60, 16], [x, 16], [x, 40], [x + 32, 0], [x, -40], [x, -16], [-60, -16], [-60, 16]]), (1, _box(14, 26, -82, 0)), (1, [[-96, 34], [-82, 48], [-68, 34]]), *[(2, _ray(-82, 0, d, 40, 56)) for d in (120, 90, 60, 240, 270, 300)], *([(2, [[a, y], [a + 26, y]]) for a, y in ((-40, 34), (-10, 34), (-40, -34), (-10, -34))] if k % 2 else [])]


def _duel(k: int = 0) -> list:
    """Two swordfish fencing: on guard, then crossed."""
    k %= 2
    one = [[-56, 0], [-30, 18], [8, 18], [36, 6], [98, 10], [36, -2], [8, -16], [-30, -12], [-56, 0], [-84, 32], [-74, 0], [-84, -30], [-56, 0]]
    out = []
    for s, role in ((-1, 0), (1, 2)):
        fish = _all([(role, one), (role, [[-22, 18], [-16, 46], [6, 18]]), (1, _ring(18, 4, 4, 4))], scale=0.74, turn=(10, 32)[k], dx=(-38, -34)[k], dy=(-20, -22)[k])
        out += [(r, [[-s * p[0], p[1]] for p in st]) for r, st in fish]
    return out + [(1, _ray(0, (26, 40)[k], d, 14, (26, 40)[k])) for d in (40, 90, 140, 0, 180)] + [(1, _sea(-84, k, -90, 90, 8, 6))]


def _clown(k: int = 0) -> list:
    """A clownfish in a ruff beating a drum: one stick down, then the other."""
    k %= 2
    out = [(0, [[-44, 40], [-20, 74], [22, 74], [46, 44], [22, 12], [-20, 12], [-44, 40], [-74, 66], [-72, 18], [-44, 40]]), (1, [[-12, 74], [-6, 44], [-12, 12]]), (1, [[10, 75], [16, 60]]), (1, _ring(26, 50, 6, 4)), (2, _ring(49, 44, 7, 5)), (2, [[-24, 10], [-14, -2], [-4, 9], [6, -2], [16, 9], [26, -2]])]
    drum = [(0, _arc(0, -40, 50, 12, 0, 360, 10)), (0, [[-50, -40], [-46, -86], [46, -86], [50, -40]]), (2, [[-49, -46], [-24, -84], [0, -52], [24, -84], [49, -46]])]
    sticks = [(1, [[s * 34, 10], [s * (24 if (s > 0) == bool(k) else 66), (-36 if (s > 0) == bool(k) else 0)]]) for s in (-1, 1)]
    return out + drum + sticks


def _eight(k: int = 0) -> list:
    """A rowing boat with a crew of one and eight oars."""
    k %= 2
    sweep = (-16, 20)[k]
    out = [(0, [[-98, -14], [-76, -40], [76, -40], [98, -14], [-98, -14]]), *_all(_head(0, 0, 0.8), dy=28)]
    return out + [(1, [[x * 0.7, 4], [x + sweep * 0.4, -44], [x + sweep, -80]]) for x in (-84, -60, -36, -12, 12, 36, 60, 84)] + [(2, _sea(-88, k, n=10, a=6))]


def _diver(k: int = 0) -> list:
    """A brass diving helmet, a fish at the glass: outside, then inside."""
    k %= 2
    out = [(0, _arc(0, 14, 64, 66, -40, 220, 12)), (0, [[-70, -28], [70, -28], [84, -64], [-84, -64], [-70, -28]]), (1, _ring(0, 16, 36, 12)), (1, [[0, 80], [0, 94], [26, 98]]), *[(0, _ring(x, -46, 5, 4)) for x in (-46, 46)]]
    x, y = ((78, 62), (0, 16))[k]
    return out + [(2, [[x - 20, y], [x, y + 11], [x + 18, y], [x, y - 11], [x - 20, y], [x - 30, y + 9], [x - 30, y - 9], [x - 20, y]]), *[(2, _ring(a, b, 5, 4)) for a, b in (((-74, 74), (-86, 92)) if k else ((-80, 66), (-70, 88)))]]


def _aground(k: int = 0) -> list:
    """The tug high and dry on a sandbank, a palm for company; then the tide miles out, a crab looking up."""
    k %= 2
    boat = _all([(0, [[-60, -6], [-48, -36], [44, -36], [64, 0], [-60, -6]]), (0, [[-20, -4], [-20, 24], [28, 24], [28, -2]]), (1, _box(8, 7, 4, 10)), (1, [[4, 24], [4, 44], [18, 44], [18, 24]])], turn=(-16, -22)[k], dx=-22, dy=10)
    bank = [(2, [[-100, -58], [-60, -42], [0, -36], [56, -46], [100, -60]])]
    if k:
        return boat + bank + [(1, _arc(66, -66, 18, 10, 0, 360, 7)), (1, [[60, -56], [60, -44]]), (1, [[72, -56], [72, -44]]), (2, [[-90, -84], [-60, -80], [-30, -86]]), *[(2, _ray(70, 66, d, 20, 34)) for d in range(0, 360, 60)], (2, _ring(70, 66, 14, 7))]
    return boat + bank + [(1, [[62, -46], [72, 0], [66, 40]]), *[(1, [[66, 40], [66 + a, 40 + b], [66 + c, 40 + d]]) for a, b, c, d in ((-20, 24, -44, 14), (-4, 28, -20, 46), (18, 22, 34, 6), (12, 30, 28, 44))], (2, [[-90, -84], [-60, -80], [-30, -86]])]


def _paper(k: int = 0) -> list:
    """A paper boat on the water; then a paper plane over it."""
    boat = [(0, [[-60, -10], [-38, -46], [38, -46], [60, -10], [22, -20], [0, 24], [-22, -20], [-60, -10]]), (1, [[-22, -20], [0, -46], [22, -20]])]
    if k % 2:
        plane = [(0, [[88, 74], [-52, 48], [-8, 32], [88, 74], [2, 2], [-8, 32]]), (0, [[88, 74], [-34, 14], [-8, 32]]), (2, [[-60, 20], [-78, 0], [-66, -16], [-84, -30]])]
        return plane + _all(boat, scale=0.62, dx=34, dy=-40) + [(1, _sea(-74, 0, n=8, a=5))]
    return _all(boat, scale=1.2, dy=22) + [(1, _sea(-44, 0, n=10)), (1, _sea(-68, 1, -70, 70, 6, 5)), (2, [[0, 50], [0, 80], [26, 70], [0, 62]])]


def _puffer(k: int = 0) -> list:
    """A little round fish; then the same fish, surprised."""
    if k % 2:
        return [(0, _ring(0, 0, 62, 14)), *[(2, _ray(0, 0, 30 * i + 15, 64, 88)) for i in range(12)], *[(1, _ring(s * 24, 18, 14, 7)) for s in (-1, 1)], (1, _ring(0, -26, 11, 6)), *[(1, _ring(s * 24, 18, 3, 3)) for s in (-1, 1)]]
    return [(0, _arc(8, 0, 44, 30, 200, 520, 12)), (0, [[-34, 10], [-66, 26], [-60, -4], [-68, -26], [-34, -10]]), (1, _ring(26, 8, 7, 5)), (1, [[36, -10], [48, -8]]), (0, [[0, 30], [10, 46], [22, 28]]), (1, [[-6, 2], [-18, -8], [-2, -10]]), *[(2, _ring(x, y, r, 5)) for x, y, r in ((70, 20, 6), (80, 42, 8), (72, 66, 5))]]


def _shellphone(k: int = 0) -> list:
    """A shell for a telephone: 0 ringing, 1 off the hook, dangling, nobody there."""
    shell = [(0, [[-60, 10], [-50, 46], [-20, 62], [20, 62], [50, 46], [60, 10], [34, 8], [28, 26], [-28, 26], [-34, 8], [-60, 10]]), *[(0, [[x, 62], [x * 0.9, 28]]) for x in (-20, 0, 20)]]
    base = [(1, [[-60, -76], [-44, -22], [44, -22], [60, -76], [-60, -76]]), (1, _ring(0, -50, 17, 9)), (1, _ring(0, -50, 6, 4))]
    if k % 2:
        cord = [[52, -60], [76, -50], [80, -20], [66, 4], [78, 26]]
        return base + [(1, [[-26, -22], [-26, -8], [-40, -2]]), (1, [[26, -22], [26, -8], [40, -2]]), (2, cord), *_all(shell, scale=0.6, turn=-74, dx=56, dy=54), *[(2, [[x, 40], [x + 9, 40]]) for x in (-60, -40, -20)]]
    return base + _all(shell, dy=-22, turn=5) + [(2, _ray(0, 20, d, 66, 84)) for d in (35, 60, 120, 145)] + [(2, _arc(s * 66, 14, 20, 20, 90 - 90 * s + 40, 90 - 90 * s - 40, 3)) for s in (-1, 1)]


def _tugofwar(k: int = 0) -> list:
    """A rope with a crab at one end and a fish at the other, and nobody giving way."""
    d = (-10, 12)[k % 2]
    crab = [(0, _arc(-70, -14, 25, 18, 0, 360, 8)), (0, [[-50, -4], [-34, 6], [-28 + d, 4]]), *[(0, [[x, -28], [x - 12, -52]]) for x in (-82, -68, -56)], *[(1, [[x, 2], [x, 14]]) for x in (-78, -64)]]
    fish = [(2, [[40, 0], [62, 20], [88, 4], [98, 20], [98, -22], [88, -6], [62, -22], [40, 0]]), (1, _ring(56, 5, 3, 3)), *[(2, [[x, -18], [x + 12, -52]]) for x in (58, 72)]]
    return crab + fish + [(1, [[-46, 4], [-20, 0], [10, 5], [42, 1]]), (0, [[d, 24], [d, 4]]), (0, [[d, 24], [d + 20, 18], [d, 12]]), (1, [[-100, -56], [100, -56]]), (2, [[0, -48], [0, -64]]), *[(1, [[x, 40], [x + 6, 52]]) for x in (-88, 78)]]


MINE = {"octo_captain": (_captain, 6, {11: 150}, "an octopus captain: steering, hands off, dancing both ways, waving, asleep", 4, {"animal", "sea", "story"}),
        "ship_helm": (_helm, 3, {6: 150}, "a ship's helm, square on, hard over, rolling away", 4, {"sea"}),
        "helm_hoop": (_hoop, 2, {11: 150}, "the octopus chasing its helm, then using it as a hoop", 4, {"sea", "playful"}),
        "relief_crew": (_relief, 3, {11: 150}, "a crab, a gull and then everyone at the helm", 3, {"sea", "playful"}),
        "looped_lifebuoy": (_buoyring, 2, {8: 160}, "a lifebuoy, then one afloat with a cap in it", 2, {"sea"}),
        "q_helm": (_queue, 2, {11: 150}, "a letter Q for a helm, gulls coming to it", 3, {"sea"}),
        "ship_compass": (_rose, 2, {8: 160}, "a compass swinging, then steady on north", 2, {"sea", "travel"}),
        "engine_telegraph": (_telegraph, 2, {11: 150}, "an engine telegraph, stop to full ahead", 4, {"sea"}),
        "sea_dog": (_seadog, 2, {11: 150}, "an old sea dog in a flat cap, barking", 3, {"sea", "animal"}),
        "square_sail": (_sail, 2, {11: 150}, "a square sail, rolled up and then let down", 3, {"sea"}),
        "crows_nest": (_nest, 2, {11: 120}, "the octopus going up to the crow's nest", 3, {"sea"}),
        "boat_flare": (_flare, 2, {11: 150}, "a flare going up from a boat, then the sky lit", 4, {"sea", "festive"}),
        "swell_duck": (_duck, 2, {11: 150}, "a rubber duck tipping on the swell", 2, {"playful"}),
        "three_buoys": (_buoys, 2, {11: 150}, "three buoys bobbing out of step", 3, {"sea"}),
        "fish_crate": (_crate, 2, {11: 140}, "a crate of fish on a hook", 2, {"sea", "food"}),
        "little_tug": (_tug, 3, {11: 140}, "a tug under way, on a swell, tied up", 3, {"sea", "travel"}),
        "wave_wall": (_wall, 2, {11: 160}, "a tug on top of a very big wave", 4, {"sea"}),
        "humped_monster": (_nessie, 2, {11: 150}, "a friendly sea monster going by", 3, {"sea", "playful"}),
        "melting_berg": (_berg, 2, {8: 160}, "an iceberg in the sun, then most of it gone", 2, {"sea", "weather"}),
        "hauled_anchor": (_anchor, 2, {8: 160}, "an anchor coming up with help", 3, {"sea"}),
        "bell_buoy": (_bellbuoy, 2, {11: 160}, "a bell buoy leaning both ways", 3, {"sea", "music"}),
        "struck_bell": (_bell, 2, {11: 160}, "a ship's bell struck once, then twice", 3, {"sea", "music"}),
        "ear_conch": (_conch, 2, {11: 140}, "a shell held to an ear", 2, {"sea", "music"}),
        "two_oclock_moon": (_moon, 2, {8: 150}, "the moon and a ship's clock at two, then a full moon on the sea", 2, {"calm", "time"}),
        "lifting_bridge": (_bridge, 2, {11: 130}, "a lifting bridge, up and then coming down", 3, {"travel", "sea"}),
        "bow_seahorse": (_seahorse, 2, {8: 160}, "a seahorse with a bow on", 2, {"animal", "sea"}),
        "leaping_pair": (_dolphins, 2, {11: 160}, "two dolphins leaping, then crossing", 4, {"animal", "sea"}),
        "coin_chest": (_chest, 2, {8: 160}, "a sea chest, shut and then blazing", 3, {"sea", "story"}),
        "cycling_fish": (_bicycle, 2, {11: 150}, "a fish on a bicycle", 3, {"animal", "playful"}),
        "fish_submarine": (_submarine, 2, {11: 150}, "a submarine with a fish at each window", 3, {"sea", "travel"}),
        "jelly_pair": (_jellies, 2, {11: 170}, "two jellyfish rising past each other", 3, {"animal", "sea"}),
        "switched_eel": (_eel, 2, {11: 170}, "an electric eel, off and on", 4, {"animal", "sea"}),
        "growing_shoal": (_shoal, 7, {11: 150}, "one fish, two, four, six, the big fish they make, and the helm inside it", 4, {"animal", "sea", "story"}),
        "cool_crab": (_shades, 2, {11: 160}, "a crab in dark glasses", 4, {"animal", "playful"}),
        "sun_rower": (_chase, 2, {11: 140}, "an octopus rowing after the sun", 3, {"sea", "story"}),
        "flag_hoist": (_hoist, 3, {11: 170}, "one, two, three flags up a mast", 3, {"sea"}),
        "hermit_move": (_hermit, 2, {11: 150}, "a hermit crab moving house", 2, {"animal", "story"}),
        "beach_hatchling": (_hatch, 2, {11: 140}, "an egg cracking, then a turtle", 2, {"animal", "story"}),
        "sea_clef": (_clef, 2, {11: 160}, "a treble clef on lines of water", 3, {"music", "sea"}),
        "starboard_lamp": (_starboard, 2, {11: 140}, "a lamp and an arrow to the right", 3, {"sea", "travel"}),
        "fencing_fish": (_duel, 2, {11: 170}, "two swordfish fencing", 4, {"animal", "sport"}),
        "clown_drummer": (_clown, 2, {11: 160}, "a clownfish beating a drum", 4, {"animal", "music", "playful"}),
        "eight_oars": (_eight, 2, {11: 150}, "an octopus rowing with eight oars", 4, {"animal", "sport", "sea"}),
        "brass_diver": (_diver, 2, {11: 215}, "a diving helmet, a fish outside and then inside", 2, {"sea", "playful"}),
        "dry_tug": (_aground, 2, {11: 120}, "a tug high and dry", 2, {"sea", "story"}),
        "paper_fleet": (_paper, 2, {11: 160}, "a paper boat, then a paper plane", 3, {"playful", "travel"}),
        "startled_puffer": (_puffer, 2, {8: 170}, "a pufferfish, then surprised", 4, {"animal", "playful"}),
        "shell_phone": (_shellphone, 2, {11: 170}, "a shell telephone ringing, then off the hook", 3, {"sea", "playful"}),
        "rope_pull": (_tugofwar, 2, {11: 160}, "a crab and a fish at tug of war", 3, {"animal", "sport"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the type: Futural, set wide like the name on a stern; and the twelve ways the title is printed ----------------------------------

def plate(text: str, colors: tuple, height: float, width: float, x: float = 0, y: float = 0, turn: float = 0) -> list[list[int]]:
    """A line of capitals `width` to either side of x, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    c, s0 = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    out, i = [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k * c - p[1] * s0 + x, (p[0] - mid) * k * s0 + p[1] * c + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return out


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _two(top: tuple, low: tuple, room: int, height: float = 135, width: float = 300, x: float = 0, y: float = 0, gap: float = 200) -> list[list[int]]:
    """The title on two lines."""
    a, b = WORDS_OF_TITLE
    return m.hard_fit(plate(a, top, height, width * 0.94, x, y + gap / 2) + plate(b, low, height, width, x, y - gap / 2), room)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 12
    if k == 0:          # the eight handles of the helm round it
        return _two(("white",), ("white",), room - 16, 120, 225, gap=170) + m.rays_round(8, "cyan", 290, 336), {11: 115}, "the helm's eight handles round it"
    if k == 1:          # on the stern of a boat
        hull = [[[-334, 190], [-300, -230], [300, -230], [334, 190], [-334, 190]], [[-40, -230], [-30, -320], [30, -320], [40, -230]]]
        return _two(("white",), ("white",), room - 9, 118, 262, gap=165) + _lines(hull, "cyan"), {11: 125}, "on the stern of a boat"
    if k == 2:          # riding on three swells
        return _two(("cyan",), ("white",), room - 21, 130, 310, y=70) + _lines([_sea(y, i, -330, 330, 6, 22) for i, y in enumerate((-190, -250, -310))], "white"), {11: 150}, "riding on three swells"
    if k == 3:          # one big word, the others over it
        return m.hard_fit(plate("HANDS ON THE", ("white",), 92, 240, 0, 180) + plate("WHEEL", ("green",), 270, 322, 0, -80), room), {11: 120}, "its last word as wide as the wall"
    if k == 4:          # running away downhill
        words = m.hard_fit(plate("HANDS ON", ("white",), 125, 250, 40, 150, -14) + plate("THE WHEEL", ("green",), 125, 262, -10, -40, -14), room - 7)
        return words + _lines([[[-330, -70], [330, -235]], [[-300, 250], [-236, 234]], [[-318, 190], [-254, 174]]], "red"), {11: 140}, "running away downhill"
    if k == 5:          # port and starboard
        lamps = _lines([_arc(-290, 100, 34, 34, 0, 360, 7)], "red") + _lines([_arc(290, -100, 34, 34, 0, 360, 7)], "green")
        return m.hard_fit(plate("HANDS ON", ("red",), 135, 245, 50, 100) + plate("THE WHEEL", ("green",), 135, 245, -50, -100), room - 16) + lamps, {11: 120}, "a red lamp and a green one"
    if k == 6:          # down the ship's steps
        words = plate("HANDS", ("white",), 100, 130, -190, 240) + plate("ON", ("green",), 100, 58, -50, 85) + plate("THE", ("white",), 100, 84, 60, -70) + plate("WHEEL", ("green",), 100, 140, 180, -225)
        return m.hard_fit(words, room - 9) + _lines([[[-334, 160], [-130, 160], [-130, 5], [-40, 5], [-40, -150], [30, -150], [30, -300], [334, -300]]], "red"), {11: 125}, "down the ship's steps"
    if k == 7:          # between two long sheets of fog
        return _two(("white",), ("white",), room - 8, 130, 318, gap=180) + m.sheets((-318, -240, 240, 318), "cyan"), {11: 112}, "between long sheets of fog"
    if k == 8:          # hung up on two ropes
        ropes = [[[-334, -204], [-334, 170], [334, 170], [334, -204], [-334, -204]], [[-220, 170], [0, 322], [220, 170]]]
        return _two(("white",), ("green",), room - 8, 125, 285, y=-18, gap=170) + _lines(ropes, "cyan"), {11: 122}, "on a board hung up on ropes"
    if k == 9:          # seen through a porthole
        rim = _lines([_arc(0, 0, 334, 334, 0, 360, 18)], "cyan") + _lines([_ray(0, 0, d, 292, 330) for d in (45, 135, 225, 315)], "red")
        return _two(("white",), ("white",), room - 27, 115, 232, gap=160) + rim, {11: 118}, "through a porthole"
    if k == 10:         # every arm there is, reaching for it
        arms = [[[s * 334, y], [s * 270, y * 0.86], [s * 236, y * 0.98 + (30 if y < 0 else -30)]] for s in (-1, 1) for y in (320, 215, -215, -320)]
        return _two(("white",), ("green",), room - 24, 125, 300, gap=165) + _lines(arms, "red"), {11: 130}, "eight arms reaching for it"
    rays = _lines([_ray(0, 0, d, 236, 326) for d in (50, 77, 103, 130)], "yellow") + _lines([_ray(0, 0, -d, 236, 326) for d in (50, 77, 103, 130)], "purple")
    return _two(SIX, SIX[3:] + SIX[:3], room - 16, 150, 326, gap=205) + rays, {11: 125}, "in every colour, rays above and below"


# --- the lists: the projector plays the drum loop itself --------------------------------------------------------------------------------

KICKS, CLAPS = (0, .25, 1.5, 2, 2.5, 2.75, 3.25), (1, 1.75, 2.25, 3, 3.75)      # beats into the one-bar loop
W, R, V, MG, CY = m.WHITE, m.RED, m.VIOLET, m.GREEN, m.CYAN


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum loop), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, beat: float, beats: float) -> list[Scene]:
    """The drum loop from `beat` of a bar: `kick(i)` on every low hit, `clap(i)` on every clap."""
    hits = sorted(h for c in (0, 4) for h in (b + c - beat for b in (*KICKS, *CLAPS)) if -0.05 < h < beats - 0.05)
    if hits[0] > 0.05:
        hits = [0, *hits]
    is_clap = lambda h: any(abs((h + beat) % 4 - c) < 0.05 for c in CLAPS)
    return struck(tuple(max(0, h) for h in hits), [clap(i) if is_clap(h) else kick(i) for i, h in enumerate(hits)], beats)


SWELLS = 26                                    # a row of waves, in the arcs group


def hard_over(a, b, k):
    """The helm hard over one way, then the other."""
    return (lambda i: m.spec(*((m.STAR8, "lines"), (m.SUN, "arcs"), (m.STAR12, "lines"))[(i + k) % 3], color=a, rotate=(248, 172)[i % 2], hmove=(0, 222)[i % 2])), \
        lambda i: m.spec(m.RING, "arcs", color=b, size=(0, 60)[i % 2], hmove=(232, 0)[i % 2], vmove=(0, 232)[i % 2])


def bow_wave(a, b, k):
    """The bow cutting through, water thrown off both sides."""
    return (lambda i: m.spec((m.VEE, m.TRIANGLE, m.Y3)[(i + k) % 3], color=a, vmove=(246, 232)[i % 2], rotate=(64, 0, 64)[i % 3], zoom=(0, 200)[i % 2])), lambda i: m.spec(m.FAN5, color=b, rotate=240)


def both_lamps(a, b, k):
    """A red sheet to port, a green one to starboard."""
    return (lambda i: m.spec((m.DIAG, m.SIDES, m.VLINE)[(i + k) % 3], color=(a, b)[i % 2], hmove=(247, 239)[i % 2], rotate=(64, 24, 50)[i % 3])), lambda i: m.spec(m.X, color=W, rotate=248)


def propeller(a, b, k):
    """The screw turning, faster on the clap."""
    return (lambda i: m.spec((m.TREFOIL, m.BLADES, m.WEDGES)[(i + k) % 3], color=a, rotate=(238, 246)[i % 2], hmove=(0, 217)[i % 2], zoom=190)), lambda i: m.spec(m.STAR7, color=b, rotate=251)


def rigging(a, b, k):
    """Ropes crossing overhead."""
    return (lambda i: m.spec((m.HOURGLASS, m.X, m.TRIANGLE, m.BARS)[(i + k) % 4], color=(a, b)[i % 3 == 2], rotate=(20, 48, 64, 40)[i % 4], hmove=(244, 226)[i % 2], vmove=(0, 214)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=249)


def sounding(a, b, k):
    """Rings going down to find the bottom, and one coming back."""
    return (lambda i: m.spec((m.RING, m.DASH_RING, m.WAVY_RING)[(i + k) % 3], "arcs", color=a, size=(0, 50, 100, 150)[i % 4], hmove=(228, 0)[i % 2], vmove=(0, 236)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=246, zoom=205)


def spray(a, b, k):
    """Spray over the rail."""
    return (lambda i: m.spec((m.FAN5, m.SHARDS, m.WEDGES)[(i + k) % 3], color=a, rotate=(216, 244)[i % 2], vmove=(236, 0)[i % 2], zoom=195)), lambda i: m.spec(m.STAR12, color=b, rotate=247, zoom=210)


def breakers(a, b, k):
    """Breakers rolling in under each other."""
    return (lambda i: m.spec(*((SWELLS, "arcs"), (m.RAILS, "lines"), (m.ARCHES, "arcs"))[(i + k) % 3], color=(a, b)[i % 3 == 1], vmove=(246, 240)[i % 2], hmove=(0, 218)[i % 2], wave=(0, 185)[i % 2])), lambda i: m.spec(m.RAILS, color=b, rotate=246)


def capstan(a, b, k):
    """The capstan going round, the crew leaning on the bars."""
    return (lambda i: m.spec((m.OCTAGON, m.CROSS, m.DIAMOND, m.BOX)[(i + k) % 4], color=a, rotate=(242, 166)[i % 2], size=(0, 36)[i % 2], vmove=(0, 224)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=248)


def whirlpool(a, b, k):
    """Down the whirlpool."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(249, 236)[i % 2], zoom=(190, 0)[i % 2], hmove=(0, 226)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=250)


def gangway(a, b, k):
    """Everybody running up the gangway."""
    return (lambda i: m.spec((m.STAIRS, m.ZIGZAG, m.DASH)[(i + k) % 3], color=(a, b)[i % 2], hmove=(249, 243)[i % 2], rotate=(64, 44, 20)[i % 3])), lambda i: m.spec(m.LINE, color=b, rotate=247, vmove=228)


def anemone(a, b, k):
    """Something opening on the sea bed."""
    return (lambda i: m.spec((m.BLOOM, m.PETALS, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(243, 164)[i % 2], vmove=(0, 220)[i % 2])), lambda i: m.spec(m.WAVY_RING, "arcs", color=b, rotate=244, zoom=200)


LISTS = {f.__name__: f for f in (hard_over, bow_wave, both_lamps, propeller, rigging, sounding, spray, breakers, capstan, whirlpool, gangway, anemone)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 276, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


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

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.74):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, size: float = 295, frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.64, 0, 108, **how)
            low, left = plate(said, (colors[1],), 130, min(300, 58 * len(said)), 0, -215), self.room(bar(n, beat)) - len(top)
            if left < 0.62 * len(low):                     # a word that loses strokes is another word
                self.missed.append(f"{where(bar(n, beat))}: a word ({len(low)} points, room for {left})")
                return
            low = m.hard_fit(low, left)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, k: int = 0, beats: float = 2):
        """One of LISTS, on the drums."""
        scenes = groove(*LISTS[name](a, b, k), beat, beats)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, LISTS[name].__doc__.strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float, beat: float):
        """One of the projector's own animations."""
        from ..library import get
        look, beats = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        if self.rainbow:
            k, points = -1, []
            for p in cue.points:
                k += not p[2]
                points.append([p[0], p[1], p[2] and art.COLORS[colors[k % len(colors)]], *p[3:]])
            cue.points = points
        motion_ = motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def helm_knot(self, n: float, beat: float, line: int):
        """The A-Knot for the hub of the helm."""
        rim = _lines([_arc(0, 0, 236, 236, 0, 360, 16)], "red") + _lines([_ray(0, 0, 45 * i, 236, 330) for i in range(8)], "white")
        self.pic(n, beat, "The A-Knot in the middle of the helm", rim + brand.knot("white", size=300, budget=52), {8: 176}, line, "logo:helm", least=0.8)

    def title(self, n: float, beat: float = CALL, line: int | None = None):
        """The title as its last word is sung, printed another way."""
        points, motion_, how = the_title(self.titles, min(134, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", " ".join(WORDS_OF_TITLE))
        self.titles += 1

    def drop(self, n: int, specs: list[tuple], what: str):
        """Out of a hole: dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drums."""
        scenes = struck((0, .25, 1, 1.5, 1.75), specs, 2)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + GAP + 0.06), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")

    def fill_and_drop(self, n: int, lit: list[tuple], specs: list[tuple], what: str):
        """Out of a drum fill: four flashes, each shorter, half a beat of dark, and the same kind of list on the downbeat."""
        marks = (0, .4, .6, .85, .95, 1.1)                                    # beats after ANSWER: on, off, on, off, on, dark
        flash = [lit[0], m.OFF, lit[1], m.OFF, lit[2], m.OFF]
        self.play(n - 1, ANSWER, struck(marks, flash, 4 - ANSWER), "FILL: flashes on the drums, then dark", "fill")
        self.play(n, 0, struck((0, .25, 1, 1.5, 1.75), specs, 2), what, "drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


LOOSE = 3.6                                   # in the title sections the lists run from the end of the shout over the next bar line


def _fog(s: Score) -> None:
    """Bars 0-3: nothing but fog and beams, and the time."""
    s.dark(-1.2, "dark")
    s.haze(0, 0.05, "light_sheet_sweep", ("white",), "Haze: one sheet of light, looking for something", 0)
    s.haze(0, 2.05, "rolling_swell", ("cyan", "white"), "Haze: a swell under the fog", 0)
    s.haze(1, 0.05, "beam_sweep", ("white", "cyan"), "Haze: a lamp going round", 1)
    s.haze(1, 2.05, "three_planes", ("cyan", "white"), "Haze: three banks of fog, tilting", 1)
    s.haze(2, 0.05, "searchlights", ("white", "cyan"), "Haze: two lamps look for each other", 2)
    s.haze(2, 2.05, "ceiling_and_floor", ("cyan", "white"), "Haze: sea and sky, two sheets", 2)
    s.haze(3, 0.05, "gateway", ("white", "cyan"), "Haze: the harbour mouth", 3)
    s.icon(3, 1.7, "two_oclock_moon", 0, ("white", "cyan", "white"), "The moon, and the ship's clock at two", 3, {11: 120}, word=True)


def _hands_off(s: Score) -> None:
    """Bars 4-7: the Captain takes the helm, and lets go of it whenever the crowd says so."""
    s.drop(4, [m.spec(m.STAR8, color=W, rotate=240), m.spec(m.RING, "arcs", color=CY, rotate=222), m.spec(m.SUN, "arcs", color=W, rotate=246), m.spec(m.STAR12, color=CY, rotate=170), m.spec(m.RING, "arcs", size=70, color=W, hmove=230)],
           "DROP: the bass: a helm spinning in the fog")
    s.icon(4, 1.25, "octo_captain", 0, FOG, "The Captain at the helm, every hand on it", 4, {11: 130}, 300)
    s.icon(4, 2.45, "octo_captain", 1, FOG, "Hands off! The cap jumps", 4, {8: 191}, 300, "corners")
    s.beams(4, 3.7, "hard_over", W, CY, 0)
    s.title(5, CALL + 0.05, 5)
    s.icon(5, ANSWER, "ship_helm", 0, FOG, "Hands off: the helm spins by itself", 5, {6: 178}, 305)
    s.beams(5, LOOSE, "breakers", CY, W, 0)
    s.title(6, CALL, 6)
    s.icon(6, ANSWER, "octo_captain", 2, FOG, "Hands off: the Captain is dancing", 6, {8: 190}, 300, "posts")
    s.beams(6, LOOSE, "sounding", W, CY, 1)
    s.title(7, CALL, 7)
    s.fill_and_drop(8, [m.spec(m.X, color=W, rotate=236), m.spec(m.STAR8, color=MG, rotate=246), m.spec(m.STAR12, color=W, rotate=250)],
                    [m.spec(m.STAR12, color=MG, rotate=246), m.spec(m.FAN5, color=W, rotate=230, zoom=205), m.spec(m.SUN, "arcs", color=MG, rotate=250), m.spec(m.WEDGES, color=W, rotate=214, zoom=205), m.spec(m.STAR8, color=R, rotate=246)],
                    "DROP: full drums: hard to starboard")


def _to_sea(s: Score) -> None:
    """Bars 8-15: verse 1. Green, starboard, going out: a thing for every line."""
    c = STARBOARD
    s.icon(8, 1.35, "looped_lifebuoy", 0, ("white", "red", "green"), "A lifebuoy", 8, {8: 182})
    s.icon(8, 2.7, "q_helm", 0, c, "A capital Q for a helm, and the gulls coming to it", 9, {11: 205}, 300)
    s.beams(9, 0, "bow_wave", MG, W, 0)
    s.icon(9, 1.4, "ship_compass", 1, c, "The compass, steady on north", 10, {11: 190})
    s.icon(9, 2.7, "engine_telegraph", 1, c, "Full ahead", 11, {8: 189})
    s.icon(10, 0.5, "sea_dog", 0, c, "An old sea dog", 12, {8: 182})
    s.icon(10, 1.55, "sea_dog", 1, c, "It barks", 12, {8: 191}, 300)
    s.icon(10, 2.5, "square_sail", 0, c, "The sail, rolled up", 13, {8: 182})
    s.icon(10, 3.5, "square_sail", 1, c, "The sail let down", 13, {8: 189}, 300, "posts")
    s.icon(11, 0.55, "crows_nest", 0, c, "Up the mast", 14, {8: 182})
    s.icon(11, 1.65, "crows_nest", 1, c, "Right up in the crow's nest", 14, {8: 182})
    s.icon(11, 2.7, "boat_flare", 0, ("red", "green", "white"), "A flare goes up", 15, {8: 182})
    s.icon(11, 3.65, "boat_flare", 1, ("red", "green", "white"), "The whole sky lit", 15, {8: 182}, 305)
    s.icon(12, 0.75, "swell_duck", 0, c, "A rubber duck, all over the place", 16, {11: 250})
    s.beams(12, 2, "breakers", MG, W, 1)
    s.icon(12, 3.25, "three_buoys", 0, c, "Three buoys, none of them steady", 17, {11: 247}, 300)
    s.icon(13, 0.5, "fish_crate", 1, c, "Another crate comes aboard", 18, {8: 182})
    s.beams(13, 1.75, "rigging", MG, W, 0)
    s.icon(13, 3.0, "little_tug", 0, c, "The tug, puffing", 19, {8: 186}, 300)
    s.beams(14, 0.2, "propeller", MG, W, 0)
    s.icon(14, 1.45, "wave_wall", 0, c, "Much too high up", 20, {11: 240}, 300)
    s.icon(14, 2.7, "humped_monster", 1, c, "Something else", 21, {8: 186}, 300, "corners")
    s.icon(15, 0.35, "melting_berg", 0, ("white", "green", "red"), "An iceberg, the sun on its side", 22, {8: 182})
    s.icon(15, 1.6, "melting_berg", 1, ("white", "green", "red"), "What is left of it", 22, {8: 186})
    s.icon(15, 2.8, "hauled_anchor", 1, c, "Two more arms on the anchor", 23, {8: 172}, 300, word=True)


def _bells(s: Score) -> None:
    """Bars 16-19: the refrain. The buoy's own bell, the lifebuoy, a whale; once, twice; a shell to hear it by."""
    c = ("white", "green", "red")
    s.beams(16, 0, "sounding", W, MG, 0)
    s.icon(16, 1.3, "bell_buoy", 0, c, "A bell buoy", 24, {8: 192}, 300, "posts")
    s.icon(16, 2.6, "looped_lifebuoy", 1, c, "The lifebuoy, with a cap in it", 25, {8: 189}, 300)
    s.beams(17, 0, "capstan", MG, W, 0)
    s.builtin(17, 1.25)
    s.icon(18, 0.7, "struck_bell", 0, c, "The ship's bell, once", 28, {8: 191}, 300)
    s.icon(18, 1.7, "struck_bell", 1, c, "The ship's bell, twice", 28, {8: 196}, 300)
    s.icon(18, 2.8, "ear_conch", 1, c, "A shell to the ear", 29, {8: 182}, 300)
    s.beams(19, 0, "anemone", W, MG, 0)
    s.logo(19, 1.35, "knot_viewfinder", ("white", "green"), {8: 180})
    s.icon(19, 2.55, "little_tug", 1, c, "The tug, up on a swell", 31, {8: 190}, 300)
    s.beams(19, 3.7, "hard_over", W, MG, 1)


def _runaway(s: Score) -> None:
    """Bars 20-23: the title again. This time the helm comes right off."""
    c = ("white", "green", "red")
    s.title(20, CALL, 32)
    s.icon(20, ANSWER, "ship_helm", 2, c, "The helm comes off and rolls away", 32, {8: 191}, 305)
    s.beams(20, LOOSE, "gangway", W, MG, 0)
    s.title(21, CALL, 33)
    s.icon(21, ANSWER, "helm_hoop", 0, c, "The Captain runs after it", 33, {8: 189}, 305)
    s.beams(21, LOOSE, "whirlpool", MG, W, 0)
    s.title(22, CALL, 34)
    s.icon(22, ANSWER, "helm_hoop", 1, c, "And comes back with it as a hoop", 34, {8: 186}, 300)
    s.beams(22, LOOSE, "hard_over", MG, W, 2)
    s.title(23, CALL, 35)
    s.fill_and_drop(24, [m.spec(m.X, color=W, rotate=236), m.spec(m.WEDGES, color=R, rotate=246), m.spec(m.STAR12, color=W, rotate=250)],
                    [m.spec(m.SUN, "arcs", color=R, rotate=248), m.spec(m.X, color=W, rotate=236), m.spec(m.STAR12, color=R, rotate=248), m.spec(m.SAW_RING, "arcs", color=W, rotate=240), m.spec(m.FAN5, color=R, rotate=246)],
                    "DROP: Rocky: hard to port")


def _port(s: Score) -> None:
    """Bars 24-31: Rocky's verse. Red, port. A list of little things that turns into a very big fish."""
    c = PORT
    s.icon(24, 1.3, "lifting_bridge", 0, ("red", "white", "white"), "Wait: the bridge is up", 36, {8: 182}, 300)
    s.icon(24, 2.7, "bow_seahorse", 0, c, "A seahorse with a bow on", 37, {8: 182}, 295)
    s.beams(25, 0, "both_lamps", R, W, 0)
    s.icon(25, 1.3, "leaping_pair", 0, c, "Two dolphins, side by side", 38, {8: 190}, 300)
    s.icon(25, 2.6, "coin_chest", 1, c, "The chest, wide open", 39, {8: 182}, 295)
    s.icon(26, 0.4, "cycling_fish", 0, c, "A fish on a bicycle", 40, {8: 182}, 300)
    s.icon(26, 1.45, "cycling_fish", 1, c, "It really is", 40, {8: 191}, 300)
    s.icon(26, 2.6, "fish_submarine", 1, c, "A submarine, a passenger at each window", 41, {8: 186}, 300)
    s.beams(27, 0, "rigging", R, W, 1)
    s.icon(27, 1.3, "jelly_pair", 0, ("purple", "yellow", "white"), "Two jellyfish, a purple and a yellow", 42, {11: 250}, 300)
    s.icon(27, 2.5, "switched_eel", 1, ("yellow", "white", "yellow"), "An electric eel, switched on", 43, {11: 250}, 300, "corners")
    s.icon(28, 0.2, "growing_shoal", 0, c, "One little fish", 44, {8: 188}, 300, "corners")
    s.icon(28, 1.2, "growing_shoal", 1, c, "Two", 44, {8: 188}, 300)
    s.icon(28, 2.2, "growing_shoal", 2, c, "Four", 45, {8: 188}, 300)
    s.icon(28, 3.3, "growing_shoal", 3, c, "Six, and they have an idea", 45, {8: 188}, 300)
    s.icon(29, 0.5, "growing_shoal", 4, c, "The big fish they make", 46, {8: 182}, 305, "corners")
    s.icon(29, 1.9, "growing_shoal", 5, c, "It opens its mouth", 47, {8: 188}, 305, "posts")
    s.icon(29, 3.3, "growing_shoal", 6, c, "And there is the helm", 47, {8: 188}, 300)
    s.icon(30, 0.6, "cool_crab", 0, c, "A crab in dark glasses", 48, {8: 187}, 300, "posts")
    s.beams(30, 1.85, "gangway", R, W, 1)
    s.helm_knot(30, 3.0, 48)
    s.icon(31, 0.35, "sun_rower", 0, ("red", "white", "green"), "The Captain rows after the sun", 49, {11: 235}, 300)
    s.icon(31, 1.55, "sun_rower", 1, ("red", "white", "green"), "Nearly", 49, {11: 247}, 300)


def _octopus(s: Score) -> None:
    """Bars 32-35: the refrain again, out of the hole where the drums stop."""
    c = ("white", "red", "green")
    s.drop(32, [m.spec(m.STAR12, color=W, rotate=244), m.spec(m.WAVY_RING, "arcs", color=R, rotate=236), m.spec(m.SUN, "arcs", color=W, rotate=249), m.spec(m.TREFOIL, color=MG, rotate=246), m.spec(m.STAR8, color=W, rotate=248)],
           "DROP: the refrain: every bell in the harbour")
    s.icon(32, 1.3, "bell_buoy", 1, c, "The bell buoy, over the other way", 50, {8: 192}, 300, "posts")
    s.icon(32, 2.6, "looped_lifebuoy", 0, ("red", "white", "green"), "The lifebuoy, coming in", 51, {8: 182}, 295)
    s.beams(33, 0, "spray", W, R, 0)
    s.builtin(33, 1.25)
    s.icon(34, 0.7, "struck_bell", 0, ("red", "white", "green"), "The bell, once", 54, {8: 192}, 300)
    s.icon(34, 1.7, "struck_bell", 1, ("red", "white", "green"), "The bell, twice", 54, {8: 196}, 300)
    s.icon(34, 2.8, "ear_conch", 0, ("red", "white", "green"), "The shell again", 55, {8: 182}, 300)
    s.beams(35, 0, "whirlpool", W, R, 1)
    s.logo(35, 1.3, "knot_hexagon", ("white", "red"), {8: 182})
    s.icon(35, 2.5, "two_oclock_moon", 1, ("white", "white", "green"), "A full moon, the tug crossing it", 57, {8: 182}, 295)
    s.haze(35, 3.7, "scissor_planes", ("white", "cyan"), "Haze: the fog is back")


def _all_hands(s: Score) -> None:
    """Bars 36-39: the title once more, in the fog. Beams where the lists were; one after another the crew has a go."""
    c = ("white", "cyan", "green")
    s.titles = 7
    s.title(36, CALL, 58)
    s.icon(36, ANSWER, "relief_crew", 0, c, "The crab has a go at the helm", 58, {8: 187}, 300)
    s.haze(36, LOOSE, "fan_swing", ("cyan", "white"), "Haze: a fan of light opens over the bow")
    s.title(37, CALL, 59)
    s.icon(37, ANSWER, "relief_crew", 1, c, "Then a gull", 59, {8: 187}, 300)
    s.haze(37, LOOSE, "beam_vortex", ("white", "cyan"), "Haze: beams wound round each other")
    s.title(38, CALL, 60)
    s.icon(38, ANSWER, "relief_crew", 2, c, "Then everybody", 60, {8: 192}, 305)
    s.haze(38, LOOSE, "triangle_corridor", ("cyan", "white"), "Haze: a corridor through the fog")
    s.title(39, CALL, 61)
    s.fill_and_drop(40, [m.spec(m.X, color=W, rotate=236), m.spec(m.STAR8, color=R, rotate=246), m.spec(m.STAR12, color=MG, rotate=250)],
                    [m.spec(m.STAR12, color=R, rotate=248), m.spec(m.X, color=MG, rotate=240), m.spec(m.SUN, "arcs", color=W, rotate=250), m.spec(m.WEDGES, color=R, rotate=214, zoom=205), m.spec(m.SUN, "arcs", color=MG, rotate=246)],
                    "DROP: both lamps, red and green")


def _regatta(s: Score) -> None:
    """Bars 40-47: verse 3, both lamps lit. Everybody in the sea has something on."""
    c, g = LAMPS, ("green", "white", "red")
    s.icon(40, 1.3, "flag_hoist", 1, c, "One flag, two flags", 62, {8: 208}, 300, "corners")
    s.icon(40, 2.6, "hermit_move", 1, c, "A hermit crab in a much bigger house", 63, {8: 196}, 300)
    s.icon(41, 0.5, "beach_hatchling", 0, g, "An egg on the beach, cracking", 64, {8: 204}, 300)
    s.icon(41, 1.5, "beach_hatchling", 1, g, "A turtle", 64, {8: 196}, 300)
    s.icon(41, 3.1, "flag_hoist", 2, c, "Three flags", 65, {11: 225}, 300, word=True)
    s.beams(42, 0.25, "both_lamps", R, MG, 1)
    s.icon(42, 1.45, "sea_clef", 0, c, "A clef, on five lines of water", 66, {8: 208}, 300)
    s.icon(42, 2.7, "starboard_lamp", 1, g, "The green lamp, and which way that is", 67, {11: 205}, 300, word=True)
    s.haze(43, 0, "helix_storm", ("red", "green"), "Haze: a red beam and a green one, plaited")
    s.icon(43, 1.3, "two_oclock_moon", 0, ("white", "green", "red"), "The moon, and two o'clock again", 68, {8: 196}, 300)
    s.icon(43, 2.6, "fencing_fish", 1, ("red", "white", "green"), "Two swordfish, crossed", 69, {8: 208}, 305)
    s.icon(44, 0.45, "clown_drummer", 0, c, "A clownfish on the drum", 70, {8: 205}, 300)
    s.icon(44, 1.5, "clown_drummer", 1, c, "The other stick", 70, {8: 208}, 300)
    s.icon(44, 2.6, "eight_oars", 0, c, "A crew of one, and eight oars", 71, {8: 201}, 300)
    s.icon(44, 3.75, "eight_oars", 1, c, "Pull", 71, {8: 206}, 300)
    s.icon(45, 0.85, "brass_diver", 1, g, "A diver, and a visitor", 72, {11: 215}, 295)
    s.beams(45, 2.1, "propeller", R, MG, 1)
    s.icon(45, 3.25, "dry_tug", 0, c, "The tug, aground", 73, {11: 190}, 300, word=True)
    s.icon(46, 0.45, "paper_fleet", 0, g, "A paper boat", 74, {11: 250}, 300)
    s.icon(46, 1.45, "paper_fleet", 1, g, "A paper plane", 74, {11: 205}, 300, word=True)
    s.icon(46, 2.5, "startled_puffer", 0, c, "A little round fish", 75, {8: 200}, 300)
    s.icon(46, 3.65, "startled_puffer", 1, c, "Surprise", 75, {8: 200}, 300)
    s.icon(47, 0.7, "shell_phone", 1, c, "A shell telephone, off the hook", 76, {8: 205}, 300)
    s.icon(47, 1.75, "rope_pull", 0, c, "Tug of war: nobody gives way", 77, {8: 207}, 305)


def _peak(s: Score) -> None:
    """Bars 48-49: everything at once, and the only rainbow."""
    six = m.RAINBOW
    s.drop(48, [m.spec(m.STAR12, color=six[0], rotate=248), m.spec(m.PETALS, "arcs", color=six[1], rotate=240), m.spec(m.SUN, "arcs", color=six[2], rotate=250), m.spec(m.WEDGES, color=six[4], rotate=214, zoom=205), m.spec(m.STAR8, color=six[5], rotate=248)],
           "DROP: every colour at once")
    s.rainbow = True
    s.titles = 11
    s.title(48, 1.45, 78)
    s.icon(48, 2.6, "octo_captain", 2, SIX, "The Captain dances, an arm of every colour", 79, {8: 205}, 295, "posts")
    s.haze(49, 0, "sunburst_breathe", SIX, "Haze: every beam in the harbour", 80, {6: 200})
    s.icon(49, 1.2, "octo_captain", 3, SIX, "The other way", 80, {8: 210}, 295, "rays")
    s.logo(49, 2.5, "knot_rainbow", SIX, {8: 206})
    s.rainbow = False


def _home(s: Score) -> None:
    """Bars 50-52: home. Two names on two hulls, a tug tied up, eight arms waving."""
    s.beams(50, 0, "anemone", W, MG, 1)
    hull = [[[-334, 120], [-280, -150], [280, -150], [334, 120], [-334, 120]]]
    s.pic(50, 1.6, f"Credit: {MAKER} on a stern", m.hard_fit(plate(MAKER, ("white",), 145, 262, 0, -14), 104) + _lines([*hull, _sea(-210, 0, -334, 334, 8, 20)], "green"), {11: 120}, 82, "credit", MAKER)
    s.pic(50, 3.6, f"Credit: {GUEST} on a stern", m.hard_fit(plate(GUEST, ("white",), 145, 252, 0, -14), 104) + _lines([*hull, _sea(-210, 1, -334, 334, 8, 20)], "red"), {11: 120}, 83, "credit", GUEST)
    s.icon(51, 1.6, "little_tug", 2, ("white", "green", "red"), "The tug tied up, its lamps lit", 84, {11: 150}, 300)
    s.icon(51, 2.7, "octo_captain", 4, ("white", "green", "green"), "Eight arms wave good night", 85, {11: 200}, 300)
    s.icon(51, 3.85, "octo_captain", 5, ("white", "green", "green"), "The Captain, asleep", 86, {11: 110}, 290)
    s.dark(bar(END, 0.9), "dark, as the last chord dies away")


PARTS = (_fog, _hands_off, _to_sea, _bells, _runaway, _port, _octopus, _all_hands, _regatta, _peak, _home)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 10) -> str:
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
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.2f} {len(cue.points)}p {cue.label[:22]}", fill=(200, 200, 200))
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
