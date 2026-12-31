"""Foreigner, Pop Smoke with A Boogie Wit da Hoodie: a foreign car drives across the map in one night, and every border stamps it.

    .venv/bin/python -m shows.tracks.foreigner             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.foreigner --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.foreigner --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.foreigner --sheet out.png   every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/foreigner.mp3, 161.126 s decoded; the playlist row says 161.120)
  Tempo    Combs over the kick, the snare and the hats each fit 143.00 BPM with a beat at 0.02-0.03 s. The beat tracker said 71.5,
           which is the half-time feel. Bar n starts at 0.025 + 1.6783 n and the file is 96 bars long to the tick.
  Bar one  The snare falls on beat 3 of every even bar and beat 4 of every odd one, the drill pattern, and the sub comes in exactly on
           bars 8, 16 (twice as loud), 48, 64 and 88. No other choice of bar line gives both.
  Holes    No drums or 808 in bars 0-7, 23, 39 (nearly), 40-46, 55 (after beat 1), 63, 80-86. Bars 47 and 87 are the 808 alone,
           on beats 1 and 3. So the music falls into bars 8, 16, 48, 64 and 88: those are the drops.
  Voice    A four-bar loop floor was taken off the spectrogram and the rises in what is left are ONSETS. The title is sung once a bar
           through every hook, its vowel on beat 1.8 (0.8 of a beat after the bar line), 24 times. In verse one a line starts on beat
           3.7 and its rhyme falls on 1.8 of the next bar. The page's own line timings run 0.1-0.35 s ahead of the voice.

  bars     what is heard                         what is seen
  0-7      the loop, two spoken tags, a whistle  HAZE ONLY: a lane marking in the dark, then two lamps, far off, coming closer
  8-15     HOOK 1, 808 but no snare              DROP. Border one: the title in an entry stamp and on a number plate; an oval (I);
                                                 the barrier goes up; a sign for Milan. RISER
  16-39    verse 1, full drums; 23 bare          DROP. The car. Each line gets its thing: a crossing, a fuel pump, ice, full beam, a
                                                 wheel, a parking sign, a guard dog, a start button, a siren, long stones, a
                                                 speed camera, a gear gate, a hi-vis jacket, a sharp left
  40-47    the drums stop; 808 on 47             the title on a crooked visa, then a sodium-lit tunnel: overtaking, tail lights, a mirror. RISER
  48-55    HOOK 2, full drums                    DROP. Border two, in orange: a customs hexagon, an oval (F); horsepower (built-in)
  56-63    verse 2 (A Boogie), no snare; 63 bare night: a hood, eyes in the wing mirror, the guest's number plate, luggage, no entry, the
                                                 world map (built-in); a traffic light holds on red, then red and amber
  64-79    verse 2, full drums                   DROP ON GREEN. X-ray, a false passport, a trolley, a scarf in the wind, a helicopter
  80-87    the drums stop; 808 on 87             red: a wristwatch, a nodding toy, a passport photo and its flash, brake lights. RISER
  88-95    HOOK 3, full drums, then nothing      PEAK, THE ONLY RAINBOW. Every stamp at once, the A-Knot, three ovals, the credits on a
                                                 motorway gantry, the title one last time; dark on the last beat

THE MOTIF is the stamp: a toothed ring comes down in the dark on every drop, and the title is printed after it as an entry stamp. It is cyan in hook 1,
orange with a customs hexagon in hook 2, a colour a blow in hook 3. THE LEAD is the car: two lamps, then a side view, tail lights, a gantry.
A WORD THAT KEEPS COMING BACK: `the_title(k)` prints it six ways, and the last bar has a seventh of its own.
COLOUR: petrol (cyan and blue) with white lamps; orange, which this laser makes from red and yellow side by side, for the second border
and the tunnel; violet night for verse 2, green when the light changes, red for brake lights; all six colours only from PEAK.
NOT DIOR (Pop Smoke's other show, a shop window and a runway): the lists here are road things built for this song (LISTS), not the beam
kit, every picture is something you meet on a drive, and the type is Futural squeezed tall and narrow like a number plate.
WORDS: the page is optional and read at runtime. WORDS names a few plain words by digest; the pictures and their times are the same without.
Lines about sex, drugs, guns or a named person get the drive instead: a dial, an overtaking lane, a photo booth. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, illustrate, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "Foreigner (feat. A Boogie Wit da Hoodie)"
ARTIST = "Pop Smoke, A Boogie Wit da Hoodie"
AUDIO = "music/foreigner.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "foreigner-lyrics.txt"
DURATION = 161.126

BPM = 143.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.025
END = 96
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
G = m.Grid(BPM)
SUNG = 0.8                                    # beats after the bar line at which the title's vowel starts, every time

SECTIONS = ((0, "intro: the road at night"), (8, "hook 1: border one"), (16, "verse 1: the car"), (24, "verse 1: ice and lamps"),
            (32, "verse 1: flat out"), (40, "the tunnel"), (47, "riser"), (48, "hook 2: border two"), (56, "verse 2: night"),
            (63, "red and amber"), (64, "verse 2: green"), (72, "verse 2: no end to it"), (80, "brake lights"), (87, "riser"),
            (88, "hook 3: RAINBOW"), (92, "credits"))
DROPS = (8, 16, 48, 64, 88)
PEAK = 88
_seeded = random.Random("foreigner")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # the drops with a haze sweep between the pictures: hook 2
BUILTINS = {52: "prog:animation_a:7", 60.325: "prog:animation_a:1"}       # a galloping horse, the world map: two bars each
WORD = "FOREIGNER"
LEAD, GUEST = "POP SMOKE", "A BOOGIE"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

PETROL, LAMP, AMBER, NIGHT, STOP, GREENS = ("cyan", "blue"), ("cyan", "white"), ("yellow", "red"), ("purple", "white"), ("red", "white"), ("green", "white")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  the tunnel' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((1, 2.81), (3, 0.06), (4, 0.29), (5, 2.94),
          *[(n, SUNG) for n in range(8, 16)],
          (15, 3.31), (17, 3.75), (19, 2.75), (21, 2.94), (23, 1.94), (24, 1.81), (25, 2.75), (26, 2.62), (27, 2.88), (28, 3.19), (29, 2.69),
          (30, 2.69), (31, 2.44), (32, 3.0), (33, 2.69), (34, 2.69), (35, 2.69), (36, 3.31), (37, 3.0), (38, 2.94), (39, 2.62), (40, 2.75),
          (41, 0.81), (42, 2.69), (43, 1.94), (44, 2.81), (45, 2.88),
          *[(n, SUNG) for n in range(48, 56)],
          (55, 2.88), (57, 0.88), (58, 2.88), (59, 2.94), (60, 3.0), (62, 3.0), (64, 1.0), (65, 3.44), (67, 0.94), (68, 2.94), (69, 3.12),
          (71, 2.06), (73, 0.94), (74, 1.81), (75, 2.81), (76, 3.25), (78, 2.81), (79, 2.44), (80, 2.19), (81, 1.25), (82, 0.62), (83, 2.25),
          (84, 1.25), (85, 0.44), (85, 3.62),
          *[(n, SUNG) for n in range(88, 96)])

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {20: (1, "4d3971de6224"), 24: (-1, "0c3e015009e5"), 26: (-1, "c6c1c9a9c854"), 30: (-1, "72dd029baa65"), 52: (-1, "4cd0e21a9a07"), 60: (-1, "187897ce0afc")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, group in sections for line in group]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text or None, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail or its light -----------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _plate_text(text: str, height: float, width: float, x: float = 0, y: float = 0) -> list:
    """Futural squeezed (or stretched) to exactly `width` each side: tall and narrow, like a number plate."""
    strokes = [s for glyph in m.glyph_strokes(text, "Futural", height, 0, 10 ** 6) for s in glyph]
    reach = max(abs(p[0]) for s in strokes for p in s) or 1
    return [[[p[0] * width / reach + x, p[1] + y] for p in s] for s in strokes]


def _wedge(k: int = 0) -> list:
    """A low wedge of a car, from the side: 0 parked, 1 its lamps on, 2 its nose lifting as it goes, 3 flat out."""
    k %= 4
    body = [(0, [[-98, -26], [-96, 8], [-66, 24], [-40, 28], [-6, 52], [24, 50], [58, 16], [98, -6], [102, -26], [84, -26]]),
            (0, [[36, -26], [-34, -26]]), (0, [[-82, -26], [-98, -26]]), (1, [[-28, 28], [-3, 45], [20, 43], [42, 18], [-28, 28]]),
            (0, _arc(-58, -30, 23, 23, 0, 360, 8)), (0, _arc(60, -30, 23, 23, 0, 360, 8))]
    if k == 1:
        return _all(body, scale=0.8, dx=-24) + [(1, [[62, -10], [104, y]]) for y in (10, -10, -30)]
    if k == 2:
        return _all(body, scale=0.86, turn=9, dy=8) + [(1, _arc(-86, -62, 12, 9, 0, 360, 5)), (1, _arc(-60, -72, 9, 7, 0, 360, 5))]
    if k == 3:
        return _all(body, scale=0.78, dx=24) + [(1, [[-104 + d, y], [-62 + d, y]]) for y, d in ((34, 6), (14, -6), (-8, 2), (-30, -8))]
    return body


def _tail(k: int = 0) -> list:
    """The same car from behind: 0 lamps out, 1 brake lights on, 2 flames from both exhausts."""
    k %= 3
    out = [(0, [[-92, -44], [-98, 8], [-70, 20], [-46, 58], [46, 58], [70, 20], [98, 8], [92, -44], [-92, -44]]), (0, [[-70, 20], [70, 20]]),
           (0, [[-84, -44], [-84, -70], [-54, -70], [-54, -44]]), (0, [[84, -44], [84, -70], [54, -70], [54, -44]]), (0, _rect(26, 9, 0, -16))]
    for s in (-1, 1):
        out.append((1, _rect(16, 6, s * 68, 0)))
        if k == 1:
            out += [(1, _ray(s * 68, 0, d if s > 0 else 180 - d, 26, 50)) for d in (60, 100)]
        if k == 2:
            out.append((1, [[s * 34, -44], [s * 42, -92], [s * 30, -72], [s * 22, -96], [s * 20, -44]]))
    return out


def _passport(k: int = 0) -> list:
    """A passport: 0 shut, its globe on the cover, 1 open at the photo, 2 stamped, 3 a false one: glasses and a moustache drawn on."""
    k %= 4
    if k == 0:
        return [(0, _rect(64, 92)), (1, _arc(0, 16, 36, 36, 90, 450, 10)), (1, _arc(0, 16, 14, 36, 90, 450, 8)), (1, [[-36, 16], [36, 16]]), (1, [[-34, -50], [34, -50]])]
    if k == 3:
        return [(0, _rect(74, 94)), (0, _arc(0, 18, 38, 46, 90, 450, 10)), (0, [[-66, -94], [-44, -46], [44, -46], [66, -94]]),
                (1, _arc(-17, 26, 13, 11, 0, 360, 6)), (1, _arc(17, 26, 13, 11, 180, 540, 6)), (1, [[-26, -8], [-12, 2], [0, -4], [12, 2], [26, -8]])]
    out = [(0, _rect(98, 66)), (0, [[0, 66], [0, -66]]), (0, _rect(24, 30, -52, 16)), (0, _arc(-52, 24, 9, 11, 90, 450, 6)), (0, [[-70, -14], [-62, 4], [-42, 4], [-34, -14]]),
           (0, [[-82, -34], [-20, -34]]), (0, [[-82, -48], [-20, -48]])]
    return out + ([(1, _arc(50, 6, 34, 34, 90, 450, 10)), (1, [[34, 6], [46, -8], [68, 22]])] if k == 2 else [(1, [[18, y], [82, y]]) for y in (30, 10, -10)])


def _barrier(k: int = 0) -> list:
    """A border barrier: 0 down, 1 half way, 2 up, 3 driven straight through."""
    k %= 4
    post = [(0, _rect(12, 40, -74, -54)), (0, [[-100, -94], [100, -94]])]
    arm = [(0, _rect(80, 8, 80, 0)), *[(1, [[x, -8], [x + 12, 8]]) for x in (18, 50, 82, 114, 142)]]
    if k < 3:
        return post + _all(arm, scale=(1, 1, 0.76)[k], turn=(0, 32, 68)[k], dx=-74, dy=-2)
    return post + _all([arm[0], *arm[1:3]], scale=0.55, turn=38, dx=-60, dy=0) + _all([arm[0], *arm[1:3]], scale=0.55, turn=-28, dx=22, dy=52) + \
        [(1, _ray(12, 16, d, 18, 40)) for d in (20, 110, 200, 290)]


def _pump(k: int = 0) -> list:
    """A fuel pump: 0 the nozzle hung up, 1 a drop falling."""
    out = [(0, [[-70, -92], [-70, 78], [-56, 92], [10, 92], [24, 78], [24, -92], [-84, -92], [38, -92]]), (1, _rect(32, 22, -23, 52)),
           (0, [[24, -30], [46, -34], [52, -60], [66, -62], [74, -44], [74, 36], [50, 64]]), (0, [[74, 36], [88, 30], [90, 10]])]
    return out + ([(1, [[-23, 4], [-38, -24], [-32, -42], [-14, -42], [-8, -24], [-23, 4]])] if k % 2 else [(1, [[-40, -10], [-23, 14], [-6, -10], [-40, -10]])])


def _alloy(k: int = 0) -> list:
    """An alloy wheel: five split spokes, a tenth of a turn on at the second step."""
    out = [(0, _arc(0, 0, 98, 98, 90, 450, 16)), (0, _arc(0, 0, 72, 72, 90, 450, 12)), (1, _arc(0, 0, 14, 14, 90, 450, 6))]
    for i in range(5):
        d = 90 + 72 * i + 36 * (k % 2)
        out.append((1, [_ray(0, 0, d - 9, 0, 70)[1], _ray(0, 0, d, 0, 16)[1], _ray(0, 0, d + 9, 0, 70)[1]]))
    return out


def _parking(k: int = 0) -> list:
    """A parking sign on its post; the second step points into the bay."""
    out = [(0, _rect(62, 62, 0, 32)), (0, [[0, -30], [0, -98]]), (1, [[-22, -8], [-22, 74], [12, 74], [28, 62], [28, 42], [12, 30], [-22, 30]])]
    return out + ([(1, [[24, -58], [78, -58]]), (1, [[60, -44], [80, -58], [60, -72]])] if k % 2 else [])


def _dog(k: int = 0) -> list:
    """A guard dog's head, from the side: 0 ears up, listening, 1 barking, 2 on a tight lead."""
    k %= 3
    skull = [[-34, -92], [-40, -30], [-52, 14], [-50, 52], [-40, 96], [-20, 62], [12, 56], [30, 34], [82, 24], [92, 8]]
    collar = [(1, [[-38, -50], [-2, -62]]), (1, [[-36, -66], [0, -78]])]
    eye = (1, _arc(4, 34, 6, 5, 90, 450, 4))
    if k == 1:
        return [(0, skull + [[34, -4], [24, -14], [70, -40], [60, -54], [16, -44], [4, -92]]), eye, collar[0]] + [(1, _arc(66, -8, r, r, -28, 28, 3)) for r in (34, 50)]
    out = [(0, skull + [[86, -8], [40, -16], [16, -30], [4, -92]]), (0, [[88, 2], [40, 0]]), eye, *collar]
    return out + ([(1, [[-38, -56], [-98, 40], [-90, 60]])] if k == 2 else [])


def _ignition(k: int = 0) -> list:
    """An engine start button: 0 waiting, 1 pressed, its ring alight."""
    out = [(0, _arc(0, 0, 66, 66, 90, 450, 14)), (1, _arc(0, 0, 32, 32, 126, 414, 8)), (1, [[0, 8], [0, 42]])]
    return out + ([(1, _ray(0, 0, 45 * i + 22, 76, 98)) for i in range(8)] if k % 2 else [(0, _arc(0, 0, 86, 86, 90, 450, 14))])


def _speed_trap(k: int = 0) -> list:
    """A speed camera on its pole: 0 watching, 1 it flashes."""
    out = [(0, _rect(44, 30, -30, 52)), (0, [[-30, 22], [-30, -98]]), (0, [[-54, -98], [-6, -98]]), (1, _arc(-10, 52, 16, 16, 90, 450, 8)), (0, [[-74, 82], [-60, 94], [0, 94], [14, 82]])]
    return out + ([(1, _ray(18, 48, d, 12, r)) for d, r in ((50, 56), (20, 74), (-10, 82), (-38, 90), (-66, 80))] if k % 2 else [])


def _gear(k: int = 0) -> list:
    """A gear gate: the knob in first, second, third, and then off the end of it."""
    x, y = ((-46, 52), (-46, -52), (0, 52), (46, -52))[k % 4]
    return [(0, [[-46, 52], [-46, -52]]), (0, [[0, 52], [0, -52]]), (0, [[46, 52], [46, -52]]), (0, [[-46, 0], [46, 0]]), (0, _arc(0, 0, 97, 97, 45, 405, 12)),
            (1, _arc(x, y, 19, 19, 90, 450, 8))]


def _hivis(k: int = 0) -> list:
    """A high-visibility jacket, as the law abroad requires; on the second step its bands catch the lamps."""
    out = [(0, [[-26, 90], [-60, 84], [-52, 30], [-66, -4], [-66, -90], [66, -90], [66, -4], [52, 30], [60, 84], [26, 90], [0, 34], [-26, 90]]), (0, [[0, 34], [0, -90]]),
           (1, [[-66, -24], [66, -24]]), (1, [[-66, -52], [66, -52]])]
    return out + ([(1, _ray(s * 66, -38, d if s > 0 else 180 - d, 12, 34)) for s in (-1, 1) for d in (25, -25)] if k % 2 else [])


def _mirror(k: int = 0) -> list:
    """A wing mirror, and what is in it: 0 the road behind, 1 a pair of eyes, 2 the eyes narrowed, 3 a heart."""
    k %= 4
    shell = [(0, [[-94, 22], [-84, 58], [60, 70], [92, 40], [84, -34], [52, -52], [-72, -44], [-94, 22]]), (0, [[-60, -44], [-84, -78], [-98, -78]])]
    if k == 0:
        return shell + [(1, [[-40, -36], [2, 34], [44, -36]]), (1, [[2, -36], [2, -14]]), (1, [[2, -2], [2, 12]])]
    if k == 3:
        return shell + [(1, [[0, -34], [-34, 2], [-32, 30], [-14, 36], [0, 20], [14, 36], [32, 30], [34, 2], [0, -34]])]
    lid = (18, 7)[k - 1]
    return shell + [p for x in (-34, 34) for p in ((1, [[x - 26, 6], [x - 10, 6 + lid], [x + 10, 6 + lid], [x + 26, 6], [x, 6 - lid], [x - 26, 6]]), (1, _arc(x, 6, 6, 6, 90, 450, 4)))]


def _light(k: int = 0) -> list:
    """A traffic light: 0 red, 1 red and amber, 2 green. What is lit is the accent colour."""
    out = [(0, _rect(36, 92))]
    for i, y in enumerate((58, 0, -58)):
        lit = (i == 0, i < 2, i == 2)[k % 3]
        out.append((1 if lit else 0, _arc(0, y, 22, 22, 90, 450, 7)))
        if lit:
            out += [(1, _ray(0, y, d, 48, 84)) for d in (0, 180)]
    return out


def _crossing(k: int = 0) -> list:
    """Somebody walking over a zebra crossing: one stride, then the other."""
    bars = [(1, [[x - 10, -60], [x + 10, -60], [x + 16, -96], [x - 16, -96], [x - 10, -60]]) for x in (-72, -24, 24, 72)]
    pose = icons.ICONS["runner"].draw(k)
    return bars + _all(pose, scale=0.72, dx=(-14, 14)[k % 2], dy=24)


def _overtake(k: int = 0) -> list:
    """Two cars from above on a road: 0 one tucked in behind, 1 it pulls out, 2 it is past."""
    car = [(0, [[-13, -28], [-15, 20], [-8, 32], [8, 32], [15, 20], [13, -28], [-13, -28]]), (0, [[-11, 14], [11, 14]])]
    x, y, turn = ((-44, -62, 0), (4, -10, -18), (44, 62, 0))[k % 3]
    return [(1, [[s * 88, -98], [s * 88, 98]]) for s in (-1, 1)] + [(1, [[0, a], [0, a + 26]]) for a in (-96, -40, 16, 72)] + _all(car, dx=-44, dy=16) + \
        [(1, s) for _, s in _all(car, turn=turn, dx=x, dy=y)]


def _xray(k: int = 0) -> list:
    """A suitcase in the scanner: a shoe, a bottle and a hanger; the scanning line has moved on at the second step."""
    x = (-60, 44)[k % 2]
    return [(0, _rect(96, 62, 0, -14)), (0, [[-24, 48], [-24, 72], [24, 72], [24, 48]]), (1, [[-84, -48], [-84, -22], [-68, -26], [-40, -40], [-30, -50], [-84, -48]]),
            (1, [[2, -58], [2, -10], [10, 2], [10, 20], [20, 20], [20, 2], [28, -10], [28, -58], [2, -58]]), (1, [[84, -28], [60, -6], [38, -28], [84, -28]]), (1, [[60, -6], [60, 8], [68, 14]]),
            (0, [[x, -88], [x, 60]])]


def _trolley(k: int = 0) -> list:
    """A luggage trolley: 0 one case on it, 1 piled up."""
    out = [(0, [[-92, 72], [-74, 72], [-60, -56], [84, -56]]), (0, _arc(-38, -76, 15, 15, 90, 450, 6)), (0, _arc(62, -76, 15, 15, 90, 450, 6)), (1, _rect(58, 24, 12, -28)), (1, [[0, -4], [0, 6], [24, 6], [24, -4]])]
    return out + ([(1, _rect(44, 20, 6, 28)), (1, _rect(26, 16, 14, 66)), (1, [[4, 82], [4, 94], [24, 94], [24, 82]])] if k % 2 else [])


def _hood(k: int = 0) -> list:
    """Somebody in a hood: no face, only the eyes; on the second step they are lit up by the lamps."""
    out = [(0, [[-92, -92], [-78, -44], [-52, -24], [-60, 24], [-40, 72], [0, 96], [40, 72], [60, 24], [52, -24], [78, -44], [92, -92]]), (0, [[-34, -18], [-40, 22], [-24, 54], [0, 64], [24, 54], [40, 22], [34, -18], [0, -40], [-34, -18]]),
           (0, [[-14, -44], [-16, -84]]), (0, [[14, -44], [16, -84]])]
    if k % 2:
        return out + [(1, _arc(s * 16, 18, 9, 9, 90, 450, 6)) for s in (-1, 1)]
    return out + [(1, [[s * 8, 14], [s * 26, 24]]) for s in (-1, 1)]


def _fuel_gauge(k: int = 0) -> list:
    """A fuel gauge: 0 nearly empty, 1 the needle twitching on nothing, its warning lit."""
    d = (150, 170)[k % 2]
    out = [(0, _arc(0, -40, 92, 92, 180, 0, 12)), *[(0, _ray(0, -40, a, 72, 92)) for a in (180, 135, 90, 45, 0)], (1, _ray(0, -40, d, 0, 78)), (1, _arc(0, -40, 9, 9, 90, 450, 6))]
    return out + ([(1, _rect(14, 16, 0, -78)), (1, [[14, -72], [24, -78], [24, -94]])] if k % 2 else [])


def _headshot(k: int = 0) -> list:
    """A passport photo: 0 sit still, 1 the flash."""
    out = [(0, _rect(62, 78)), (0, _arc(0, 18, 26, 32, 90, 450, 10)), (0, [[-52, -78], [-38, -40], [-10, -28], [10, -28], [38, -40], [52, -78]])]
    return out + ([(1, _ray(0, 0, d, 104 if d % 90 == 45 else 86, 124 if d % 90 == 45 else 102)) for d in (20, 45, 135, 160, 200, 225, 315, 340)] if k % 2 else [(1, [[-10, 24], [-4, 24]]), (1, [[4, 24], [10, 24]]), (1, [[-8, 2], [8, 2]])])


def _scarf(k: int = 0) -> list:
    """A silk scarf streaming in the wind, one ripple on at the second step."""
    s = (1, -1)[k % 2]
    top = [[-96 + 24 * i, 30 + s * 17 * math.sin(i * 1.05) + 2 * i] for i in range(9)]
    low = [[x, y - 44 - 2 * i] for i, (x, y) in enumerate(top)]
    return [(0, top), (0, low), (0, [top[0], low[0]]), *[(1, [top[i], low[i + 1]]) for i in (1, 3, 5)], *[(1, [[96, top[8][1] - 14 * j], [106, top[8][1] - 14 * j - 6 * s]]) for j in range(5)]]


def _stones(k: int = 0) -> list:
    """Three long-cut stones in a row, a glint moving along them."""
    out = []
    for i, x in enumerate((-66, 0, 66)):
        out += [(0, [[x - 26, -50], [x - 26, 50], [x - 14, 62], [x + 14, 62], [x + 26, 50], [x + 26, -50], [x + 14, -62], [x - 14, -62], [x - 26, -50]]), (1, _rect(12, 40, x))]
    g = (-66, 66)[k % 2]
    return out + [(1, _ray(g, 76, d, 4, 22)) for d in (30, 90, 150)]


def _bend(k: int = 0) -> list:
    """A left-bend sign: 0 the bend, 1 a hairpin."""
    ring = [(0, _arc(0, 0, 94, 94, 90, 450, 16))]
    if k % 2:
        return ring + [(1, [[34, -54], [34, 20], [20, 40], [-18, 40], [-32, 20], [-32, -34]]), (1, [[-54, -14], [-32, -40], [-10, -14]])]
    return ring + [(1, [[34, -54], [34, 4], [20, 20], [-46, 20]]), (1, [[-22, 46], [-50, 20], [-22, -6]])]


def _nodder(k: int = 0) -> list:
    """A nodding toy for the dashboard, its head far too big: nose down, nose up."""
    t = (-16, 14)[k % 2]
    head = _all([(0, _arc(0, 0, 54, 46, 90, 450, 12)), (1, _arc(-18, 6, 6, 7, 90, 450, 4)), (1, _arc(18, 6, 6, 7, 90, 450, 4)), (1, _arc(0, -14, 22, 14, 200, 340, 4))], turn=t, dx=t * 0.6, dy=42)
    return head + [(1, [[0, -6], [10, -12], [-10, -18], [10, -24], [0, -30]]), (0, [[-24, -30], [24, -30], [32, -78], [-32, -78], [-24, -30]]), (0, [[-60, -80], [60, -80]])]


CODES = ("I", "D", "F", "GB", "J", "CH")


def _oval(k: int = 0) -> list:
    """The oval sticker a car wears abroad: I, D, F, GB, J, CH."""
    code = CODES[k % len(CODES)]
    return [(0, _arc(0, 0, 98, 66, 90, 450, 16)), *[(1, s) for s in _plate_text(code, 72, 12 if code == "I" else 24 if len(code) == 1 else 52)]] if code != "I" else \
        [(0, _arc(0, 0, 98, 66, 90, 450, 16)), (1, [[0, -36], [0, 36]]), (1, [[-14, 36], [14, 36]]), (1, [[-14, -36], [14, -36]])]


MINE = {"wedge_car": icons.Icon(_wedge, 4, {9: 165, 11: 40}, "a low wedge of a car: parked, lamps on, its nose lifting, flat out; drive it across"),
        "tail_lights": icons.Icon(_tail, 3, {11: 120}, "a car from behind: lamps out, brake lights on, flames from the exhausts"),
        "passport": icons.Icon(_passport, 4, {8: 160}, "a passport: shut, open, stamped, and a false one"),
        "border_barrier": icons.Icon(_barrier, 4, {11: 110}, "a border barrier: down, half way, up, and driven through"),
        "fuel_pump": icons.Icon(_pump, 2, {11: 120}, "a fuel pump, then a drop falling"),
        "alloy_wheel": icons.Icon(_alloy, 2, {6: 220}, "an alloy wheel with five split spokes; spin it"),
        "square_p_sign": icons.Icon(_parking, 2, {8: 160}, "a square P sign on its post, then pointing into the bay"),
        "guard_dog": icons.Icon(_dog, 3, {11: 140}, "a guard dog: listening, barking, on a tight lead"),
        "start_button": icons.Icon(_ignition, 2, {11: 130}, "an engine start button, then pressed"),
        "speed_trap": icons.Icon(_speed_trap, 2, {11: 110}, "a speed camera, then its flash"),
        "gear_gate": icons.Icon(_gear, 4, {11: 120}, "a gear gate, the knob moving through the gears"),
        "hivis_jacket": icons.Icon(_hivis, 2, {8: 160}, "a high-visibility jacket, then catching the light"),
        "wing_mirror": icons.Icon(_mirror, 4, {11: 120}, "a wing mirror: the road, eyes, eyes narrowed, a heart"),
        "stop_go_light": icons.Icon(_light, 3, {11: 90}, "a traffic light: red, red and amber, green"),
        "zebra_crossing": icons.Icon(_crossing, 2, {11: 100}, "somebody walking over a zebra crossing"),
        "overtaking": icons.Icon(_overtake, 3, {10: 160}, "two cars from above: one tucks in, pulls out, is past"),
        "case_xray": icons.Icon(_xray, 2, {11: 90}, "a suitcase in the scanner"),
        "luggage_trolley": icons.Icon(_trolley, 2, {11: 110}, "a luggage trolley, then piled up"),
        "hooded_stranger": icons.Icon(_hood, 2, {11: 110}, "somebody in a hood, then their eyes lit"),
        "fuel_gauge": icons.Icon(_fuel_gauge, 2, {11: 100}, "a fuel gauge, nearly empty, then its warning"),
        "photo_booth": icons.Icon(_headshot, 2, {11: 90}, "a passport photo, then the flash"),
        "silk_scarf": icons.Icon(_scarf, 2, {11: 170}, "a scarf streaming in the wind"),
        "long_stones": icons.Icon(_stones, 2, {8: 170}, "three long-cut stones, a glint moving along"),
        "bend_sign": icons.Icon(_bend, 2, {11: 110}, "a left-bend sign, then a hairpin"),
        "nodding_toy": icons.Icon(_nodder, 2, {11: 160}, "a nodding toy for the dashboard"),
        "country_oval": icons.Icon(_oval, 6, {8: 170}, "the oval country sticker a car wears abroad")}
icons.add(MINE, {name: (energy, {"travel", *tags}) for name, energy, tags in (
    ("wedge_car", 4, ("peak",)), ("tail_lights", 3, ()), ("passport", 2, ()), ("border_barrier", 3, ()), ("fuel_pump", 2, ()), ("alloy_wheel", 4, ("spin",)),
    ("square_p_sign", 2, ()), ("guard_dog", 4, ("animal",)), ("start_button", 3, ()), ("speed_trap", 4, ()), ("gear_gate", 3, ()), ("hivis_jacket", 2, ("playful",)),
    ("wing_mirror", 2, ("story",)), ("stop_go_light", 3, ()), ("zebra_crossing", 2, ("people",)), ("overtaking", 3, ()), ("case_xray", 2, ("playful",)),
    ("luggage_trolley", 2, ()), ("hooded_stranger", 2, ("people",)), ("fuel_gauge", 2, ()), ("photo_booth", 3, ("people",)), ("silk_scarf", 2, ("fashion",)),
    ("long_stones", 3, ("fashion",)), ("bend_sign", 2, ()), ("nodding_toy", 2, ("playful",)), ("country_oval", 2, ()))})


# --- the type: Futural, tall and narrow, and the seven ways the title is printed ------------------------------------------------------

def plate_type(text: str, colors: tuple, height: float, width: float, budget: int, x: float = 0, y: float = 0) -> list[list[int]]:
    """A word in number-plate type, its letters taking the colours in turn, thinned so that every letter keeps its shape."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    reach = max(abs(p[0]) for g in glyphs for s in g for p in s)
    out, i = [], 0
    for glyph in glyphs:
        if glyph:
            out += [p for p in art.to_points([[[q[0] * width / reach + x, q[1] + y] for q in s] for s in glyph], art.COLORS[colors[i % len(colors)]], steps=2)]
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _chevrons(y: float, color: str, count: int = 3) -> list[list[int]]:
    return _lines([[[s * (60 + 74 * i) + 14, y + 22], [s * (60 + 74 * i) - 14, y], [s * (60 + 74 * i) + 14, y - 22]] for i in range(count) for s in (-1, 1)], color)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 6
    if k == 0:          # a round entry stamp, broken where the word crosses it
        ring = [_arc(0, 0, 326, 326, a, a + 116, 7) for a in (32, 212)]
        return plate_type(WORD, ("white",), 180, 316, room - 16) + _lines(ring, "cyan"), {11: 90}, "in a round entry stamp"
    if k == 1:          # a number plate, its blue band at the left
        frame = [_rect(330, 128), _rect(18, 108, -296)]
        return plate_type(WORD, ("yellow",), 176, 286, room - 24, 30) + _lines(frame, "blue") + _lines([_ray(-296, 56, 90 * i, 6, 13) for i in range(4)], "white"), {11: 130}, "on a number plate"
    if k == 2:          # a visa, stamped crooked
        frame = [_rect(318, 118), _rect(300, 98), [[-190, 150], [190, 150]], [[-150, -150], [150, -150]]]
        flat = plate_type(WORD, ("white", "cyan"), 140, 268, room - 14) + _lines(frame, "cyan")
        a = math.radians(11)
        return [[round(p[0] * math.cos(a) - p[1] * math.sin(a)), round(p[0] * math.sin(a) + p[1] * math.cos(a)), p[2], p[3]] for p in flat], {11: 130}, "on a visa, stamped crooked"
    if k == 3:          # a customs hexagon
        hexagon = [[[-322, s * 118], [-190, s * 268], [190, s * 268], [322, s * 118]] for s in (-1, 1)]
        return plate_type(WORD, ("yellow", "red"), 180, 312, room - 12) + _lines(hexagon, "red") + _lines([[[-90, s * 190], [90, s * 190]] for s in (-1, 1)], "white"), {11: 120}, "in a customs hexagon"
    if k == 4:          # a motorway sign, straight on
        frame = [_rect(332, 210)]
        arrow = [[[0, 40], [0, 176]], [[-46, 130], [0, 178], [46, 130]]]
        return plate_type(WORD, ("white",), 150, 296, room - 12, 0, -86) + _lines(frame, "yellow") + _lines(arrow, "red"), {11: 125}, "on a motorway sign, straight on"
    # every colour, a toothed ring round it
    teeth = [[r * math.cos(math.radians(9 * i)), r * math.sin(math.radians(9 * i))] for i in range(4, 17) for r in ((336, 296)[i % 2],)]
    return (plate_type(WORD, SIX, 210, 326, min(room, 140) - 34) + _lines([teeth], "yellow") + _lines([[[-x, -y] for x, y in teeth]], "purple")), {11: 120}, "in every colour, the stamp's teeth round it"


def road_sign(text: str, room: int, colors: tuple = ("white", "cyan", "blue")) -> list[list[int]]:
    """A direction sign: a place and an arrow, in a double frame."""
    return plate_type(text, (colors[0],), 150, 210, room - 18, -76) + _lines([_rect(332, 122), _rect(316, 106)], colors[1]) + _lines([[[206, -62], [270, 0], [206, 62]]], colors[-1])


# --- the lists: road things the projector runs on its own clock ----------------------------------------------------------------------

LAMPS, AXLE, WHEEL, SCANNER, HALF, ARM, TEETH, COILS, ARROWS = 3, 4, 31, 32, 2, 48, m.SAW_RING, 20, 43
ROW3, ROW4, ROW6 = 5, 6, 7


def lamps(a, b, k=0):
    """Two headlights out of the distance: small, larger, on top of you; then the beams."""
    return [m.spec(LAMPS, "arcs", size=z, color=b if i % 4 == 3 else a, vmove=(160, 190)[k % 2], zoom=(0, 170)[i % 2]) for i, z in enumerate((200, 160, 120, 80, 40, 0))] + \
        [m.spec(m.WEDGES, color=b, rotate=(150, 200)[k % 2]), m.spec(m.X, color=a, rotate=150, hmove=190)]


def lanes(a, b, k=0):
    """Lane markings running under the car: the dashes change length on every step, the road tips from upright to flat."""
    return [m.spec((8, 10, 12, 9)[(i + k) % 4], color=b if i % 4 == 0 else a, rotate=(32, 32, 64, 32, 44, 32, 20, 32)[i], hmove=(225, 205)[i % 2], vmove=(0, 215)[k % 2]) for i in range(8)]


def wipers(a, b, k=0):
    """One wiper blade across the glass and back, a flash of rain at each end."""
    turn = (64, 48, 32, 16, 0, 16, 32, 48)
    return [m.spec(HALF, color=b if t in (0, 64) else a, rotate=t, hmove=(0, 180)[k % 2], vmove=(190, 0)[k % 2]) for t in turn for _ in (0,)] + \
        [m.spec((m.VEE, m.CROSS)[k % 2], color=b, rotate=170, zoom=200)]


def alloy(a, b, k=0):
    """The wheel, spinning: spokes, tyre, axle."""
    return [m.spec(p, "arcs", color=c, rotate=r, zoom=z, hmove=(0, 185)[k % 2]) for p, c, r, z in
            ((WHEEL, a, 232, 0), (TEETH, b, 214, 180), (WHEEL, b, 250, 170), (AXLE, a, 240, 0), (WHEEL, a, 224, 190), (TEETH, a, 246, 0))]


def boom(a, b, k=0):
    """The barrier: an arm going up in five clicks, then dropping."""
    turn = ((64, 56, 48, 40, 32, 32, 64, 60), (0, 8, 16, 24, 32, 32, 0, 4))[k % 2]
    return [m.spec(ARM if i % 3 else m.LINE, color=b if i in (4, 6) else a, rotate=t, vmove=(200, 215)[i % 2], hmove=(0, 200)[k % 2]) for i, t in enumerate(turn)]


def stamping(a, b, k=0):
    """The stamp coming down, twice: a far-off ring, nearer, the teeth, the ink."""
    return [m.spec(p, "arcs", size=z, color=c, rotate=r) for p, z, c, r in
            ((m.RING, 200, a, 200), (m.DASH_RING, 110, a, 210), (TEETH, 0, b, 236), (ARROWS, 0, a, 226), (m.RING, 150, a, 200), (m.DASH_RING, 60, b, 214), (TEETH, 0, a, 248), (m.STAR_RING, 20, b, 240))]


def indicator(a, b, k=0):
    """Chevrons at a sharp bend, pointing the way, jumping along and then the other way."""
    return [m.OFF if i % 4 == 3 else m.spec((m.VEE, m.HOURGLASS)[i % 8 > 4], size=(120, 60, 0, 0)[i % 4], color=(a, b)[i % 2], rotate=(32, 96)[0] if k % 2 else (32, 34)[i % 2], hmove=(210, 230)[i % 2], zoom=160) for i in range(12)]


def scanner(a, b, k=0):
    """The passport scanner: corners closing on the page, a line running down it."""
    return [m.spec(p, color=c, size=z, rotate=r, vmove=v, zoom=0) for p, c, z, r, v in
            ((SCANNER, a, 0, 64, 0), (m.LINE, b, 0, 64, 230), (SCANNER, a, 50, 60, 205), (m.LINE, b, 0, 58, 240), (SCANNER, b, 100, 68 - 10, 0), (m.RAILS, a, 0, 64, 215), (m.LINE, b, 0, 32, 210), (SCANNER, a, 20, 48, 190))]


def underpass(a, b, k=0):
    """Tunnel lamps going over, ring after ring, one in four the accent."""
    pics = ((m.OCTAGON, "lines"), (m.DASH_RING, "arcs"), (m.OCTAGON, "lines"), (m.RING, "arcs"))
    return [m.spec(*pics[(i // 4 + k) % 4], size=(210, 140, 70, 0)[i % 4], color=b if i % 4 == 3 else a, rotate=(64 - 4 * i) % 65, vmove=(150, 170)[k % 2], hmove=(170, 0)[k % 2]) for i in range(8)]


def convoy(a, b, k=0):
    """Oncoming traffic: three lamps, four, six, sweeping past."""
    return [m.spec(p, "arcs", color=(a, b)[i % 2], rotate=r, hmove=(235, 215)[i % 2], vmove=(0, 190)[k % 2], zoom=(0, 180)[i % 2]) for i, (p, r) in
            enumerate(((LAMPS, 64), (ROW3, 60), (ROW4, 64), (ROW6, 56), (ROW4, 32), (LAMPS, 48)))]


def skid(a, b, k=0):
    """Rubber on the road: a coil winding, a swirl throwing it off."""
    return [m.spec(p, "arcs", color=c, rotate=r, zoom=z, hmove=h) for p, c, r, z, h in
            ((m.SPIRAL, a, 236, 0, 190), (m.SWIRL, b, 250, 180, 0), (COILS, a, 244, 0, 200), (m.SPIRAL, b, 226, 190, 0), (m.IRIS, a, 250, 0, 190), (m.SWIRL, a, 238, 200, 0))]


def full_beam(a, b, k=0):
    """Dipped, dipped, full: a fan from each side, then everything, then dark for a sixth of a beat."""
    pics = ((m.Y3, m.FAN5, m.WEDGES, None), (m.VEE, m.X, m.STAR8, None))[k % 2]
    return [m.OFF if p is None else m.spec(p, color=b if p in (m.WEDGES, m.STAR8) else a, rotate=(64 - 6 * i) % 65, hmove=(210, 0)[k % 2], vmove=(0, 210)[k % 2], zoom=190)
            for i, p in enumerate(pics * 3)]


def pursuit(a, b, k=0):
    """Blue lights in the mirror: coils swapping sides on the thirds."""
    return [m.spec(COILS if i % 2 else LAMPS, "arcs", color=(a, b)[i % 2], rotate=(64, 32, 48, 16)[i % 4], hmove=(230, 200)[i % 2], vmove=(200, 230)[i % 2]) for i in range(8)]


def rubble(a, b, k=0):
    """The barrier in bits: bars and shards going everywhere."""
    return [m.spec(p, color=(a, b)[i % 2], rotate=r, zoom=z) for i, (p, r, z) in
            enumerate(((m.SHARDS, 242, 200), (42, 230, 0), (43, 250, 190), (m.BLADES, 236, 0), (m.SHARDS, 250, 0), (m.WEDGES, 226, 210)))]


LISTS = {f.__name__: f for f in (lamps, lanes, wipers, alloy, boom, stamping, indicator, scanner, underpass, convoy, skid, full_beam, pursuit, rubble)}


def _air(name: str, colors: tuple) -> tuple[list[list[int]], dict]:
    """A handful of long straight beams with nothing on the wall but their ends: cheap to send, so they fit between two pictures."""
    a, b = colors[0], colors[-1]
    if name == "cones":         # both headlights, swinging
        return m.segs([((x, 0), (x + dx, y)) for x in (-90, 90) for dx, y in ((-220, -190), (220, 190))], a) + m.segs([((-90, 0), (90, 0))], b), {8: 200, 11: 60}
    if name == "kerbs":         # the road, straight at you
        return m.segs([((-40, 40), (-330, -330)), ((40, 40), (330, -330))], a) + m.segs([((0, 20), (0, -330)), ((-330, 60), (330, 60))], b), {8: 215}
    if name == "lampposts":     # street lamps going by
        return m.segs([((x, -330), (x, 330)) for x in (-300, -100, 100, 300)], a), {9: 215}
    if name == "flyover":       # two roads crossing overhead
        return m.segs([((-330, -120), (330, 120)), ((-330, 120), (330, -120))], a) + m.segs([((0, -330), (0, 330))], b), {6: 225}
    return m.segs([p for r in (320, 170) for p in (((-r, -r), (-r, r)), ((-r, r), (r, r)), ((r, r), (r, -r)), ((r, -r), (-r, -r)))], a), {7: 190, 8: 205}      # "gates"


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, 0.75)
        self.lines, self.missed, self.titles, self.drive = table, [], 0, 0

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.72):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 270, motion_: dict | None = None,
             word: bool = False, **how):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        if motion_.get(11):                     # a sway is a drawing wobbling in place: with drums under it, it has to work harder
            motion_[11] = min(215, motion_[11] + self.drive)
        if said:
            top = icons.icon(name, k, colors, size * 0.62, 0, 118)
            room = self.room(bar(n, beat))
            if room - len(top) < 0.55 * m.cost(said, "Futural"):
                self.missed.append(f"{where(bar(n, beat))}: no room for the word of line {line} to stay legible")
            low = plate_type(said, (colors[-1],), 140, min(300, 62 * len(said)), max(12, room - len(top)), 0, -190)
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, icons.icon(name, k, colors, size, **how), motion_, line, f"icon:{name}")

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2, k: int = 0, what: str | None = None):
        """One of LISTS, if it can be sent in time."""
        self.run(n, beat, name, what or LISTS[name].__doc__.split(":")[0].strip(), LISTS[name](a, b, k), beats)

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list written out for one place, if it can be sent in time."""
        at, last, specs = bar(n, beat), self.last(bar(n, beat)), specs[:14]
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, what, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                self._add(cue, scenes=scenes, look=f"list:{name}")
                return
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
                return
            specs = specs[:-1]                  # the end of the pattern goes, not its rhythm

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def builtin(self, n: float):
        """One of the projector's own animations, two bars long."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=2 * BAR):
            self._add(cue, look=BUILTINS[n])

    def haze(self, n: float, beat: float, name: str, colors: tuple, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        for cue in self.look(n, f"haze:{name}", beat, 4, colors=colors, **how):
            cue.look = f"haze:{name}"

    def air(self, n: float, beat: float, name: str, colors: tuple):
        """A few long beams between two pictures."""
        points, motion_ = _air(name, colors)
        self.pic(n, beat, f"Beams: {name}", points, motion_, look=f"air:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, n: float, beat: float = SUNG, line: int | None = None):
        """The title as it is sung, printed another way."""
        points, motion_, how = the_title(self.titles, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", WORD)
        self.titles += 1

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        scenes = G.riser(lit, beats, 0.3, 0.1)
        self._add(show.program(bar(n, beat), what, scenes), scenes=scenes, look="riser")

    def drop(self, n: int, steps: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early). As dark as the list's own send allows, or longer."""
        cue = show.program(bar(n), what, G.fit(steps, beats))
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=G.fit(steps, beats), look="drop")




def _hit(a: int, b: int, c: int) -> list[tuple]:
    """The hit of a drop: full beam on the downbeat, then the stamp: its teeth come down as the title is sung, its ink, dark."""
    return [m.spec(m.STAR12, color=b, rotate=236), m.spec(m.WEDGES, color=a, rotate=214, zoom=200), m.spec(TEETH, "arcs", color=c, rotate=240),
            m.spec(ARROWS, "arcs", color=b, rotate=226), m.spec(TEETH, "arcs", color=a, rotate=250, zoom=190), m.OFF]


def _intro(s: Score) -> None:
    """Bars 0-7, haze and nothing else: a road at night."""
    W, C, B = m.WHITE, m.CYAN, m.BLUE
    s.dark(-1.0, "dark")
    s.run(0, 0, "lane", "A lane marking in the dark, turning", [m.spec(9, color=B, rotate=138, vmove=140)], 4)
    s.haze(1, 2.5, "light_sheet_sweep", ("blue",))
    s.haze(3, 0, "searchlights", ("cyan", "white"))
    s.haze(4, 0, "gateway", ("blue", "cyan"))
    s.haze(5, 0, "ceiling_and_floor", ("blue", "cyan"))
    s.beams(5, 2.94, "lamps", C, W, 4, 0, "Two lamps, far off, coming closer as the whistle falls")
    s.beams(6, 3, "lamps", W, C, 2.4, 1, "Closer: the beams swing out")


def _hook_one(s: Score) -> None:
    """Bars 8-15: border one, petrol and white."""
    W, C, B = m.WHITE, m.CYAN, m.BLUE
    s.drop(8, _hit(C, W, B), 2, "DROP: full beam, and the first stamp comes down")
    s.beams(8, 2, "stamping", C, W, 2.6)
    s.title(9, line=5)
    s.beams(9, 3.3, "lanes", C, W, 1.6)
    s.icon(10, 1.4, "country_oval", 0, ("cyan", "white"), "An oval on the boot: I", 6, 290, {8: 185})
    s.title(11, line=7)
    s.beams(11, 3.3, "boom", B, W, 1.8)
    s.icon(12, 1.1, "border_barrier", 1, ("white", "cyan"), "The barrier goes up", 8, 260, {8: 175})
    s.pic(13, SUNG, "A road sign: MILANO, straight on", road_sign("MILANO", 95), {11: 130}, 9, "sign", "MILANO")
    s.rise(14, 0, 5.1, lambda i: m.spec((TEETH, m.RING, ARROWS)[i % 3], "arcs", color=(C, W, B)[i % 3], rotate=(200, 230)[i % 2], size=(120, 60, 0)[min(2, i // 2)]),
           "RISER: the stamp hammering, faster and faster")


def _verse_one(s: Score) -> None:
    """Bars 16-39: the car, and a thing for every line."""
    W, C, Y = m.WHITE, m.CYAN, m.GOLD
    s.drop(16, [m.spec(LAMPS, "arcs", color=W, zoom=200, vmove=210), m.spec(m.WEDGES, color=C, rotate=226), m.spec(TEETH, "arcs", color=W, rotate=244), m.spec(m.X, color=C, rotate=232, zoom=200),
                m.OFF, m.spec(m.STAR12, color=W, rotate=240)], 2.8, "DROP: the drums; two headlights in your face")
    s.icon(16, 2.9, "wedge_car", 1, ("cyan", "white"), "Here is the car, lamps on, driving across", 12, 280, {9: 160})
    s.icon(17, SUNG, "tail_lights", 1, ("cyan", "red"), "And away: its tail lights", 12, 280, {11: 150})
    s.beams(17, 3.4, "lanes", C, W, 3.5, 1)
    s.pic(19, SUNG, "A heart on a number plate", icons.icon("heart", 0, ("red",), 170) + _lines([_rect(325, 176), _rect(308, 160)], "white"), {8: 165}, 13, "icon:heart")
    s.icon(19, 2.9, "speedometer", 0, LAMP, "The needle low", 14, 270, {11: 120})
    s.icon(20, SUNG, "speedometer", 2, ("white", "red"), "The needle in the red", 14, 290, {8: 215})
    s.beams(20, 3.3, "wipers", C, W, 3.6, 0)
    s.icon(21, 2.94, "zebra_crossing", 0, LAMP, "Somebody crosses the road in front", 15, 290, {11: 70})
    s.icon(22, 1.1, "zebra_crossing", 1, ("white", "cyan"), "The other stride", 15, 290, {11: 130})
    s.icon(23, 0.2, "people", 1, LAMP, "Now there are three", 15, 270, {8: 190})
    # ice and lamps
    s.icon(23, 2.6, "fuel_pump", 1, ("cyan", "yellow"), "A fuel pump", 16, 280, {8: 180})
    s.icon(24, 1.0, "smoke_plume", 2, ("white", "cyan"), "Exhaust, hanging in the cold", 16, 290, {11: 160})
    s.icon(24, 3.2, "long_stones", 0, ("white", "cyan"), "Long-cut stones, cold as anything", 17, 270, {8: 170})
    s.icon(25, 1.2, "snowflake", 1, ("white",), "A snowflake, turning", 17, 290, {6: 190})
    s.icon(25, 3.2, "car_front", 0, ("blue", "cyan"), "The car head-on, dark", 18, 290, {11: 90})
    s.icon(26, 1.1, "car_front", 2, ("white", "yellow"), "Full beam", 18, 300, {11: 160})
    s.icon(27, 0.2, "alloy_wheel", 0, ("white", "cyan"), "The wheel, spinning", 19, 300, {6: 235})
    s.icon(27, 2.9, "key", 1, ("yellow", "white"), "The key, tossed over", 20, 260, {8: 200})
    s.icon(28, 1.3, "square_p_sign", 1, ("cyan", "white"), "A square sign, an arrow into the bay", 20, 280, {8: 160}, word=True)
    s.air(28, 3.3, "cones", ("white", "cyan"))
    s.icon(29, 1.1, "guard_dog", 1, ("white", "yellow"), "A guard dog", 21, 300, {11: 170})
    s.icon(29, 3.3, "start_button", 0, LAMP, "A start button", 22, 260, {11: 110})
    s.icon(30, 1.2, "start_button", 1, ("white", "red"), "Pressed", 22, 290, {6: 170})
    s.beams(30, 3.7, "skid", C, W, 3, 0)
    s.icon(31, 2.1, "siren", 0, ("cyan", "red"), "The shout: a siren", 23, 280, {11: 170})
    # flat out
    s.icon(32, 1.0, "border_barrier", 2, ("white", "yellow"), "The barrier lifts", 24, 290, {11: 120}, word=True)
    s.beams(32, 3.6, "pursuit", Y, W, 2, 0)
    s.icon(33, 1.8, "long_stones", 1, ("yellow", "white"), "The stones again, turning", 25, 290, {8: 195})
    said = s.said(26)
    if said:
        s.pic(34, SUNG, "A sign: straight up, and a word", _lines([[[0, 20], [0, 250]], [[-110, 150], [0, 262], [110, 150]]], "yellow") + plate_type(said, ("white",), 170, 230, 34, 0, -170), {11: 150}, 26, "sign", said)
    else:
        s.pic(34, SUNG, "A sign: straight up", _lines([[[0, -230], [0, 220]], [[-150, 80], [0, 236], [150, 80]], _rect(290, 300)], "yellow"), {10: 180}, 26, "sign")
    s.icon(34, 2.8, "speed_trap", 0, ("white", "yellow"), "A speed camera", 27, 280, {8: 175})
    s.icon(35, 1.0, "speed_trap", 1, ("yellow", "white"), "It flashes", 27, 300, {8: 180})
    s.beams(35, 3.6, "full_beam", Y, W, 2.6, 0)
    s.logo(36, 2.4, "knot_viewfinder", ("white", "yellow"), {8: 170})
    s.icon(37, 0.4, "gear_gate", 1, ("white", "yellow"), "Down a gear", 29, 270, {8: 190})
    s.icon(37, 2.2, "gear_gate", 2, ("yellow", "white"), "Up a gear", 29, 290, {7: 200})
    s.icon(38, 0.7, "hivis_jacket", 1, ("yellow", "white"), "A roadside jacket, catching the light", 30, 280, {8: 175}, word=True)
    s.icon(38, 3.0, "bend_sign", 0, ("white", "red"), "A bend", 31, 280, {7: 180})
    s.icon(39, 1.1, "bend_sign", 1, ("red", "yellow"), "A hairpin", 31, 300, {11: 170})


def _tunnel(s: Score) -> None:
    """Bars 40-47: the drums stop. Sodium lamps, haze between the lines, then the 808 and a riser."""
    W, Y, R = m.WHITE, m.GOLD, m.RED
    s.title(40, 0.1, line=32)
    s.beams(40, 2.7, "underpass", Y, R, 2, 0)
    s.icon(41, 0.8, "overtaking", 1, ("yellow", "red"), "Pulling out", 33, 290, {10: 165})
    s.icon(41, 2.8, "guard_dog", 0, ("yellow", "white"), "The dog, listening", 34, 270, {11: 100})
    s.icon(42, 0.8, "guard_dog", 2, ("white", "yellow"), "And on a tight lead", 34, 290, {11: 130})
    s.icon(42, 2.8, "wedge_car", 2, ("yellow", "red"), "The car's nose lifts", 35, 290, {11: 130})
    s.icon(43, 0.9, "wedge_car", 3, ("yellow", "red"), "Flat out through the tunnel", 35, 290, {11: 160})
    s.beams(43, 3.5, "underpass", R, Y, 1.8, 1)
    s.icon(44, 1.4, "tail_lights", 2, ("yellow", "red"), "From behind: flames", 36, 290, {11: 170})
    s.haze(44, 3.0, "triangle_corridor", ("red", "yellow"))
    s.icon(45, 1.0, "wing_mirror", 3, ("yellow", "red"), "A heart in the wing mirror", 37, 290, {11: 130})
    s.icon(45, 3.2, "warning", 0, ("red", "yellow"), "A warning triangle", 38, 260, {8: 190})
    s.rise(46, 1.9, 3.2, lambda i: m.spec((LAMPS, m.WEDGES, COILS)[i % 3], ("arcs", "lines", "arcs")[i % 3], color=(Y, R, W)[i % 3], rotate=(210, 236)[i % 2], zoom=200),
           "RISER: the end of the tunnel, flashing nearer")


def _hook_two(s: Score) -> None:
    """Bars 48-55: border two, in orange."""
    W, Y, R = m.WHITE, m.GOLD, m.RED
    s.drop(48, _hit(R, Y, W), 2, "DROP: out of the tunnel, and a bigger stamp comes down")
    s.beams(48, 2, "stamping", R, Y, 2.6, 1)
    s.title(49, line=40)
    s.haze(49, 2.8, "three_planes", ("red", "yellow"))
    s.icon(50, SUNG, "country_oval", 2, ("yellow", "white"), "An oval on the boot: F", 41, 290, {8: 200})
    s.logo(51, SUNG, "knot_hexagon", ("white", "yellow"), {8: 185})
    s.builtin(52)
    s.title(54, line=45)
    s.icon(55, 0.9, "border_barrier", 3, ("yellow", "red"), "Straight through the barrier", 46, 300, {8: 170})


def _night(s: Score) -> None:
    """Bars 56-63: A Boogie. Violet, no snare; the light turns red, then amber."""
    s.icon(56, 0.2, "hooded_stranger", 1, NIGHT, "Somebody in a hood, eyes lit", 47, 290, {11: 100})
    s.icon(57, 0.9, "wing_mirror", 1, NIGHT, "Eyes in the wing mirror", 48, 290, {11: 120})
    s.icon(57, 3.0, "wing_mirror", 2, ("white", "purple"), "The eyes again, narrowed", 48, 300, {11: 160})
    s.pic(58, 1.6, f"Credit: {GUEST} on a number plate", plate_type(GUEST, ("white",), 170, 262, 54, 26) + _lines([_rect(330, 122), [[-268, -122], [-268, 122]]], "purple"), {11: 70}, None, "credit", GUEST)
    s.icon(59, 1.0, "luggage_trolley", 1, NIGHT, "Bags piled up at customs", 49, 290, {11: 120})
    s.pic(59, 3.0, "A bag struck out", icons.icon("handbag", 0, ("white",), 170) + _lines([_arc(0, 0, 290, 290, 45, 405, 14), [[-205, -205], [205, 205]]], "red"), {8: 150}, 50, "icon:handbag")
    s.builtin(60.325)
    s.icon(62, 1.7, "stop_go_light", 0, ("white", "red"), "A traffic light: red", 52, 300, {11: 70})
    s.icon(63, 0.0, "stop_go_light", 1, ("white", "yellow"), "Red and amber", 52, 300, {11: 120}, word=True)


def _green(s: Score) -> None:
    """Bars 64-79: green. The drive at full speed."""
    W, V, C, Y = m.WHITE, m.GREEN, m.CYAN, m.GOLD
    s.drop(64, [m.spec(m.STAR12, color=V, rotate=240), m.spec(TEETH, "arcs", color=W, rotate=226), m.spec(m.FAN5, color=V, rotate=214, zoom=200), m.spec(LAMPS, "arcs", color=W, hmove=220, vmove=200),
                m.OFF, m.spec(m.WEDGES, color=V, rotate=244)], 2.8, "DROP: GREEN")
    s.icon(64, 2.9, "wedge_car", 2, GREENS, "The car leaps off the line", 53, 280, {9: 165})
    s.icon(65, 1.1, "case_xray", 1, ("green", "white"), "A suitcase in the scanner", 53, 290, {8: 180})
    s.beams(65, 3.6, "scanner", V, W, 1.8)
    s.icon(66, 1.4, "guard_dog", 1, ("green", "white"), "The dog again, louder", 54, 300, {11: 200})
    s.beams(66, 3.95, "lanes", V, W, 2, 0)
    s.icon(67, 1.9, "passport", 3, ("green", "white"), "A false passport: glasses and a moustache", 55, 290, {8: 180})
    s.beams(68, 0.5, "convoy", V, W, 2.4, 0)
    s.icon(68, 3.0, "luggage_trolley", 0, GREENS, "A trolley", 56, 270, {8: 180})
    s.icon(69, 1.1, "luggage_trolley", 1, ("white", "green"), "A trolley, piled up", 56, 290, {8: 180})
    s.beams(69, 3.6, "indicator", V, W, 1.8, 0)
    s.icon(70, 1.7, "silk_scarf", 0, ("yellow", "white"), "Silk, out of the window", 57, 300, {10: 150, 11: 150})
    s.beams(71, 0.2, "wipers", Y, W, 1.8, 1)
    s.icon(71, 2.2, "hand", 1, ("white", "yellow"), "A hand out of the window", 58, 280, {11: 180})
    s.logo(72, 0.9, "knot_diamond", ("white", "yellow"), {7: 150, 8: 205})
    # no end to it
    s.beams(72, 3.4, "alloy", Y, W, 3, 1)
    s.icon(73, 3.1, "stitched_denim", 0, ("cyan", "white"), "Denim, hung up", 59, 260, {11: 150})
    s.pic(74, 1.1, "And another, and another", icons.icon("stitched_denim", 0, ("cyan", "white"), 165, -165) + icons.icon("stitched_denim", 1, ("white", "cyan"), 165, 165), {11: 190}, 59, "icon:stitched_denim")
    s.icon(75, 1.4, "fuel_gauge", 1, ("white", "yellow"), "The fuel gauge, nearly empty", 60, 290, {11: 130}, word=True)
    s.icon(75, 3.4, "road", 0, LAMP, "The road ahead", 61, 300, {8: 200})
    s.icon(76, 1.3, "infinity", 1, ("cyan", "white"), "A road that is a loop", 61, 310, {11: 150})
    s.beams(76, 3.8, "full_beam", C, W, 1.8, 1)
    s.icon(77, 1.6, "hush_face", 0, ("white", "cyan"), "A finger to the lips", 62, 280, {11: 90})
    s.beams(78, 0.1, "convoy", C, W, 2.6, 1)
    s.icon(78, 2.8, "helicopter", 0, ("cyan", "white"), "A helicopter", 63, 290, {11: 110})
    lamp = _lines([[[0, 60], [x, -330]] for x in (-230, -80, 80, 230)], "white")
    s.pic(79, 0.9, "Its searchlight comes down", icons.icon("helicopter", 1, ("cyan", "white"), 150, 0, 190) + lamp, {8: 170}, 63, "icon:helicopter")


def _brakes(s: Score) -> None:
    """Bars 80-87: the drums stop again. Red, and every light a brake light."""
    W, R, V = m.WHITE, m.RED, m.VIOLET
    s.icon(80, 0.1, "hooded_stranger", 0, STOP, "The hood again", 64, 300, {11: 110})
    s.icon(80, 2.4, "wristwatch", 1, STOP, "A wristwatch", 65, 270, {8: 170})
    s.icon(81, 1.2, "wristwatch", 2, ("white", "red"), "And again, later", 66, 290, {8: 195})
    s.beams(81, 3.7, "pursuit", R, W, 2, 1)
    s.icon(82, 1.7, "nodding_toy", 0, STOP, "A nodding toy on the dashboard", 67, 290, {11: 130})
    s.icon(82, 3.7, "nodding_toy", 1, ("white", "red"), "It nods", 67, 300, {11: 180})
    s.icon(83, 2.4, "photo_booth", 0, STOP, "A passport photo: sit still", 68, 270, {11: 60})
    s.icon(84, 0.5, "photo_booth", 1, ("red", "white"), "The flash", 68, 300, {11: 170})
    big = icons.icon("guard_dog", 0, ("red", "white"), 175, 0, 110) + icons.icon("tower_blocks", 0, ("white", "red"), 150, 0, -190)
    s.pic(84, 3.4, "The dog, over the rooftops", big, {11: 90}, 69, "icon:guard_dog", least=0.65)
    s.haze(85, 1.6, "scissor_planes", ("red", "white"))
    s.icon(85, 3.7, "tail_lights", 1, ("white", "red"), "Brake lights", 71, 300, {11: 110})
    s.rise(86, 2.4, 2.8, lambda i: m.spec((TEETH, m.STAR8, ARROWS)[i % 3], ("arcs", "lines", "arcs")[i % 3], color=(R, W, V)[i % 3], rotate=(220, 244)[i % 2], size=(90, 40, 0)[min(2, i // 2)]),
           "RISER: the stamp again, every colour held back")


def _rainbow(s: Score) -> None:
    """Bars 88-95: the peak, the only rainbow; the credits, the title, dark."""
    six = m.RAINBOW

    def coloured(steps: list[tuple], stride: int = 1) -> list[tuple]:
        return [x if x is m.OFF else (x[0], x[1], {**x[2], "color": six[i * stride % 7]}) for i, x in enumerate(steps)]

    s.drop(88, coloured([m.spec(m.STAR12, rotate=240), m.spec(m.WEDGES, rotate=226, zoom=200), m.spec(TEETH, "arcs", rotate=250), m.spec(ARROWS, "arcs", rotate=232), m.spec(WHEEL, "arcs", rotate=246),
                         m.spec(m.STAR8, rotate=238, zoom=210)]), 2, "DROP: every border at once, every colour")
    s.run(88, 2, "rainbow", "The stamps, a colour a blow", coloured(stamping(0, 0)), 2.6)
    s.titles = 5
    s.title(89, line=73)
    s.run(89, 3.4, "rainbow", "The wheel, a colour a spoke", coloured(alloy(0, 0), 2), 1.5)
    s.run(90, SUNG, "rainbow", "The barrier in bits, in every colour", coloured(rubble(0, 0) + full_beam(0, 0)[:3], 3), 3)
    ovals = [icons.icon("country_oval", k, (c, c), 118, x, y) for k, c, x, y in ((0, "green", -200, 120), (2, "cyan", 200, 120), (1, "yellow", 0, -140))]
    s.pic(91, SUNG, "Three ovals: every border crossed", [p for o in ovals for p in o], {8: 222}, 75, "icon:country_oval")
    s.run(91, 3.3, "rainbow", "Tunnel lamps, a colour a ring", coloured(underpass(0, 0), 2), 2)
    s.logo(92, 1.6, "knot_rainbow", SIX[:2], {8: 205})
    gantry = plate_type(LEAD, SIX, 128, 296, 66, 0, 92) + plate_type(f"FT {GUEST}", SIX[::-1], 104, 262, 56, 0, -92) + _lines([_rect(334, 196)], "white")
    s.pic(93, 1.2, f"Credits on a motorway gantry: {LEAD}, FT {GUEST}", gantry, {11: 125}, 77, "credit", f"{LEAD} FT {GUEST}")
    s.run(94, 1.35, "rainbow", "Lane markings, a colour a dash", coloured(lanes(0, 0), 3), 2.6)
    s.pic(95, SUNG, "THE TITLE, one last time, in every colour", plate_type(WORD, SIX, 210, 326, 78) + _chevrons(190, "yellow") + _chevrons(-190, "cyan"), {11: 150}, 79, "title:last", WORD)
    s.dark(bar(95, 3.7), "dark on the last beat")


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score(slots(lyrics)[0])
    for section, drive in ((_intro, 0), (_hook_one, 60), (_verse_one, 60), (_tunnel, 40), (_hook_two, 60), (_night, 30), (_green, 65), (_brakes, 45), (_rainbow, 60)):
        s.drive = drive
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 190, cols: int = 9) -> str:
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
