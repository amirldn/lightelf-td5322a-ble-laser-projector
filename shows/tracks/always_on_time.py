"""Always On Time, Ja Rule with Ashanti: a railway station where the phone is never answered and the train is never late.

    .venv/bin/python -m shows.tracks.always_on_time             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.always_on_time --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.always_on_time --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.always_on_time --sheet out.png   every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/always-on-time.mp3, 245.917 s decoded, as the playlist row says)
  Tempo    The beat tracker and separate combs over kick, snare and hats all say 96.69 BPM, with a beat at 0.36-0.385 s, and the grid
           does not drift between bars 4 and 88. Bar n starts at 0.376 + 2.48216 n.
  Bar one  An 808 falls on beat 1 of every bar, a long one on beat 3, a pickup on the last quarter; the snare is on 2 and 4.
  Voice    Every hook line starts late in its bar and its last word lands exactly on beat 1 of the next. So the title's last word falls on
           the downbeats of bars 2, 6, 10, 14, 34, 38, 58, 62, 82, 86, 90 and 94: that is when the train comes in.
  Holes    No drums in bars 0-3, 40-43, 55 (first half), 71:3-72:2 and 79:1-79:3. No risers anywhere in the record.

  bars     what is heard                         what is seen
  0-3      the hook over a guitar, no drums      a lamp far off in the dark, a phone ringing, the title over the rails
  4-7      the beat comes in                     DROP. Two people on two platforms; the station clock strikes with the title
  8-15     HOOK 1                                DROP. Phone; split-flap board; a present; the train under its sign
  16-31    verse 1                               night: a picture a line, from the endless timetable to a ticket torn in two
  32-39    HOOK 2                                DROP. Phone; a hanging sign; the clock face; they stand closer
  40-43    verse 2, the drums stop               inside the carriage: straps, sun and rain, a key along a car door
  44-51    verse 2, drums and bass back          DROP. THE EXPRESS: eight bars led by beams in the haze, with a built-in tunnel
  52-55    verse 2                               scales, a crystal eye, the torn ticket, a question; dark
  56-63    HOOK 3                                DROP. The phone off its hook; a punched ticket; the destination blind; a hand held out
  64-67    Ashanti alone                         purple: one bench, a reflection, one lit window, a lantern; a pocket watch
  68-79    verse 3, black at 71:3                carriages coupled, a cold coat, a case packed, an alarm clock, a bishop, a ticket made whole
  80-87    HOOK 4                                PEAK, THE ONLY RAINBOW. The phone is answered; the whole station lights up; they meet
  88-95    the hook again, fading from 92        credits on the departures board; the title down the line; the train leaves
  96-98    a spoken tag over a hum               two red lamps far off, the clock, dark

THE MOTIF is the train head on: a far lamp (0), nearer (hook 1), at the platform under steam (40), every colour (86), its tail lamps (93-96).
EVERY HOOK HAS FOUR STOPS, one a downbeat: the phone, THE ARRIVAL (the title, another way each time: `the_arrival`), a present, the pair.
COLOUR: white is the train, red his platform, blue hers; purple when they share one. Three colours at most until PEAK.
WORDS: the page is optional and changes nothing on the wall: it is read only to check that the timings belong to it.
Lines about sex, money or fights get the station instead. No size pulse anywhere, and nothing with letters on it ever turns over.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show

from .. import icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "Always On Time"
ARTIST = "Ja Rule, Ashanti"
AUDIO = "music/always-on-time.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "always-on-time-lyrics.txt"
DURATION = 245.917

BPM = 96.69
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.376
END = 98
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                               # at least this long in the dark before a drop
FULL = 60                                     # a section driven this hard turns its pictures over instead of swaying them
G = m.Grid(BPM)

SECTIONS = ((0, "intro: a lamp far off"), (4, "intro: the beat"), (8, "hook 1"), (16, "verse 1: night"), (24, "verse 1: down the line"), (32, "hook 2"),
            (40, "verse 2: inside the carriage"), (44, "the express"), (52, "verse 2: scales"), (56, "hook 3"), (64, "bridge: her platform"),
            (68, "verse 3: cold"), (72, "verse 3: packed"), (80, "hook 4: RAINBOW"), (88, "outro: credits"), (96, "tail lamps"))
DROPS = (4, 8, 32, 44, 56, 80)
PEAK = 80
ARRIVALS = (2, 6, 10, 14, 34, 38, 58, 62, 82, 86, 90, 94)       # bars whose downbeat the title's last word falls on
_seeded = random.Random("always-on-time")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)       # the drops with a haze sweep between the pictures: hooks 1 and 3
BUILTINS = {48.5: "prog:animation_a:46", 92: "prog:christmas:70"}      # a hexagon tunnel, and the words Time Flies: a bar and a half each
LEAD, GUEST = "JA RULE", "ASHANTI"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
LAMPS_LIT = (m.GOLD, m.WHITE, m.CYAN, m.RED, m.GREEN, m.BLUE, m.MAGENTA)      # the rainbow of the lists, bright colours between the dark ones


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  the express' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song; hook lines end on the next bar's beat 1 ------

ONSETS = (*[(n, 2) for n in range(7)], *[(n, 2) for n in range(8, 16)],
          (16, 2.0), (17, 0.7), (18, 0.65), (19, 0.6), (20, 0.3), (21, 0.4), (22, 1.0), (23, 0.0), (23, 2.55), (24, 1.45), (24, 3.0), (25, 3.5),
          (27, 0.5), (28, 1.3), (29, 0.3), (30, 1.4), (31, 0.3),
          *[(n, 2) for n in range(32, 40)],
          (40, 1.5), (41, 1.0), (41, 3.7), (43, 0.2), (44, 0.0), (44, 3.95), (45, 3.5), (46, 3.6), (47, 3.45), (48, 3.5), (49, 3.4), (50, 3.5), (51, 3.5),
          (52, 3.5), (53, 3.9), (55, 0.2),
          *[(n, 2) for n in range(56, 64)],
          (64, 2.0), (65, 2.0), (66, 2.0), (67, 1.7), (68, 1.0), (69, 0.66), (70, 0.5), (71, 0.5), (72, 1.5), (73, 2.5), (74, 2.5), (75, 0.8), (76, 2.4),
          (77, 0.8), (78, 0.4), (79, 0.2),
          *[(n, 2) for n in range(80, 96)])


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics, tags={})
    lines = [line.text for _, group in sections for line in group]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: not this page"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text or None, True
    return table, []


def slot_report(lyrics: str | None = None) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed."""
    table, notes = slots(lyrics)
    return "\n".join([f"  {s.role:8} {int(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters" for s in table] + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail or its light -----------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _hand(hours: float, length: float, x: float = 0, y: float = 0) -> list:
    """A clock hand: `hours` of twelve round the dial."""
    return _ray(x, y, 90 - 30 * hours, 0, length)


def _express(k: int = 0) -> list:
    """The train, head on, on its rails: 0 far down the line, 1 nearer, 2 at the platform, its lamps lit, 3 letting its steam go."""
    k %= 4
    body = [(0, [[-56, -62], [-62, 10], [-50, 66], [-24, 88], [24, 88], [50, 66], [62, 10], [56, -62], [-56, -62]]),
            (0, [[-46, 14], [-38, 54], [38, 54], [46, 14], [-46, 14]]), (0, [[0, 14], [0, 54]]), (0, [[-26, 66], [26, 66]]),
            *[(1, _arc(s * 34, -26, 13, 13, 90, 450, 7)) for s in (-1, 1)], (0, [[-18, -62], [-18, -42], [18, -42], [18, -62]])]
    rails = lambda y: [(0, [[-30, y], [-88, -98]]), (0, [[30, y], [88, -98]])]
    if k < 2:
        s = (0.34, 0.66)[k]
        return _all(body, scale=s, dy=(30, 12)[k]) + rails((8, -30)[k]) + [(0, [[-w, y], [w, y]]) for w, y in (((44, -20), (60, -48), (76, -78)) if k == 0 else ((62, -52), (78, -80)))]
    out = _all(body, scale=0.98, dy=8) + rails(-54)
    if k == 2:
        return out + [(1, _ray(s * 34, -18, d if s > 0 else 180 - d, 20, 62)) for s in (-1, 1) for d in (-8, -38)]
    return out + [(1, [[s * x, y] for x, y in ((66, -58), (90, -66), (104, -48), (92, -32), (106, -14), (90, 0), (74, -10))]) for s in (-1, 1)]


def _tunnel_mouth(k: int = 0) -> list:
    """A tunnel mouth, a light in it: 0 a pinprick, 1 a lamp, 2 the lamp filling it."""
    k %= 3
    out = [(0, [[-88, -92], [-88, 6], *_arc(0, 6, 88, 86, 180, 0, 10)[1:], [88, -92]]), (0, [[-10, 0], [-58, -92]]), (0, [[10, 0], [58, -92]]),
           *[(0, [[-w, y], [w, y]]) for w, y in ((24, -26), (40, -58))]]
    r = (5, 15, 34)[k]
    return out + [(1, _arc(0, 14, r, r, 90, 450, 8))] + ([(1, _ray(0, 14, d, r + 8, r + 24)) for d in range(0, 360, 60 if k == 1 else 45)] if k else [])


def _platform_clock(k: int = 0) -> list:
    """The station clock on its bracket: 0 a minute to, 1 on the hour, striking, 2 at 3:15, 3 twenty to eight."""
    k %= 4
    big, small = ((11.8, 11.98), (0, 0), (3, 3.25), (8, 7.67))[k]
    out = [(0, _arc(0, -10, 84, 84, 90, 450, 16)), (0, _arc(0, -10, 74, 74, 90, 450, 14)), (0, [[-16, 74], [-16, 98], [16, 98], [16, 74]]),
           *[(0, _ray(0, -10, d, 56, 68)) for d in (0, 90, 180, 270)], (1, _hand(big, 58, 0, -10)), (1, _hand(small, 36, 0, -10))]
    return out + ([(1, _ray(0, -10, d, 90, 106)) for d in (0, 30, 150, 180, 210, 330)] if k == 1 else [])


def _call_box(k: int = 0) -> list:
    """A platform payphone: 0 on the hook, 1 ringing, 2 off the hook, the handset hanging by its cord."""
    k %= 3
    box = [(0, _rect(54, 84, 14)), (0, _rect(26, 14, 26, 52)), *[(0, [[x, y], [x + 8, y]]) for y in (18, -2, -22) for x in (4, 22, 40)], (0, _rect(18, 9, 26, -56))]
    grip = [[-10, 46], [10, 46], [10, 26], [2, 20], [2, -20], [10, -26], [10, -46], [-10, -46], [-14, 0], [-10, 46]]
    if k == 2:
        return box + [(1, _all([(0, grip)], scale=0.9, dx=-68, dy=-52, turn=14)[0][1]), (1, [[-62, -8], [-54, 12], [-68, 26], [-52, 40], [-40, 30]])]
    out = box + [(1, _all([(0, grip)], dx=-28, dy=8)[0][1])]
    return out + ([(1, _arc(-34, 14, r, r, 140, 220, 4)) for r in (38, 56)] + [(1, _arc(60, 14, r, r, -40, 40, 4)) for r in (26, 42)] if k == 1 else [])


def _flip_phone(k: int = 0) -> list:
    """A little flip phone with its aerial out: 0 shut and buzzing, 1 open, a call nobody took, 2 open, a heart on the screen."""
    k %= 3
    if k == 0:
        return [(0, [[-32, -58], [-36, 40], [-26, 54], [26, 54], [36, 40], [32, -58], [-32, -58]]), (0, _rect(18, 12, 0, 26)), (0, [[24, 54], [24, 92]]),
                *[(1, _arc(s * 30, 0, r, r * 1.4, -34 if s > 0 else 146, 34 if s > 0 else 214, 4)) for s in (-1, 1) for r in (30, 50)]]
    out = [(0, [[-34, -4], [-40, 74], [-30, 86], [30, 86], [40, 74], [34, -4], [-34, -4]]), (0, [[-34, -4], [-42, -84], [42, -84], [34, -4]]), (0, _rect(24, 26, 0, 44)),
           (0, [[30, 86], [30, 104]]), *[(0, [[x, y], [x + 10, y]]) for y in (-24, -44, -64) for x in (-26, -5, 16)]]
    if k == 1:
        return out + [(1, [[-14, 52], [0, 36], [18, 56]]), (1, [[-14, 40], [-14, 52], [-2, 52]])]
    return out + [(1, _all([(0, icons.heart(0)[0][1])], scale=0.24, dy=42)[0][1])]


def _split_flaps(k: int = 0) -> list:
    """A departure board with nothing on it yet: two rows of flaps, half of them turning."""
    out = [(0, _rect(98, 58)), (0, [[-60, 58], [-60, 92]]), (0, [[60, 58], [60, 92]])]
    for row, y in enumerate((26, -26)):
        for i in range(5):
            x = -72 + 36 * i
            if (i + row + k) % 2:
                out.append((1, [[x - 14, y], [x - 9, y + 12], [x + 9, y + 12], [x + 14, y]]))
            else:
                out.append((0, _rect(14, 20, x, y)))
    return out


def _rail_ticket(k: int = 0) -> list:
    """A ticket: 0 whole, 1 punched, 2 torn, a half each."""
    k %= 3
    edge = [[-98, -46], [-98, -12], *_arc(-98, 0, 12, 12, -90, 90, 4)[1:-1], [-98, 12], [-98, 46], [98, 46], [98, 12], *_arc(98, 0, 12, 12, 90, 270, 4)[1:-1], [98, -12], [98, -46], [-98, -46]]
    lines = [(1, [[-66, 22], [10, 22]]), (1, [[-66, 0], [-6, 0]]), (1, [[-66, -22], [14, -22]])]
    if k == 2:
        tear = [[2, 46], [-10, 24], [8, 6], [-8, -14], [6, -30], [-4, -46]]
        left = [(0, edge[:9][-4:-3] and [[-4, -46], [-98, -46], [-98, 46], [2, 46], *tear[1:]]), (0, [[-72, 22], [-30, 22]]), (0, [[-72, -8], [-38, -8]])]
        right = [(1, [[2, 46], [98, 46], [98, -46], [-4, -46], *tear[::-1][1:]]), (1, [[34, 22], [74, 22]]), (1, [[34, -8], [64, -8]])]
        return _all(left, turn=8, dx=-12, dy=-6, scale=0.88) + _all(right, turn=-8, dx=12, dy=-6, scale=0.88)
    out = [(0, edge), *lines, (0, [[36, 46], [36, -46]])]
    return out + ([(1, _all([(0, icons.heart(0)[0][1])], scale=0.26, dx=66)[0][1])] if k else [(1, _ray(66, 0, 45, -16, 16)), (1, _ray(66, 0, 135, -16, 16))])


def _hanging_strap(k: int = 0) -> list:
    """Straps for standing passengers, swinging with the carriage: one way, then the other."""
    out = [(0, [[-98, 84], [98, 84]]), (0, [[-98, 92], [98, 92]])]
    for x in (-52, 0, 52):
        one = [(0, [[-5, 0], [-5, -78]]), (0, [[5, 0], [5, -78]]), (1, [[0, -78], [-24, -116], [-18, -126], [18, -126], [24, -116], [0, -78]])]
        out += _all(one, dx=x, dy=84, turn=(-13, 13)[k % 2])
    return out


def _coupling(k: int = 0) -> list:
    """Two carriages end to end: 0 a gap between them, 1 coupled, buffers touching."""
    gap = (36, 13)[k % 2]
    out = []
    for s in (-1, 1):
        X = lambda *p: [[s * (x + gap), y] for x, y in p]
        out += [(0 if s < 0 else 1, X((60, 78), (12, 78), (12, -40), (60, -40))), (0 if s < 0 else 1, X((60, 52), (30, 52), (30, 8), (60, 8))),
                (0 if s < 0 else 1, X((12, -14), (-8, -14))), (0 if s < 0 else 1, X((-10, -2), (-10, -26))),
                (0 if s < 0 else 1, [[s * (46 + gap) + 18 * math.cos(a), -60 + 18 * math.sin(a)] for a in (i * math.pi / 4 for i in range(9))])]
    return out + [(0, [[-98, -80], [98, -80]])] + ([(1, _ray(0, -14, d, 22, 44)) for d in (60, 90, 120, 240, 270, 300)] if k % 2 else [])


def _semaphore(k: int = 0) -> list:
    """A signal on its post: 0 its arm level: stop; 1 the arm up: go."""
    arm = _all([(1, [[0, -9], [84, -11], [84, 11], [0, 9], [0, -9]]), (1, [[62, -10], [62, 10]])], turn=(0, 44)[k % 2], dx=-30, dy=44)
    return [(0, [[-36, -96], [-36, 84], [-30, 96], [-24, 84], [-24, -96]]), (0, [[-56, -96], [-4, -96]]), *arm, (0, _arc(-52, 44, 13, 13, 90, 450, 7)),
            *[(0, [[-36, y], [-24, y]]) for y in (-70, -44, -18)]]


def _waiting_bench(k: int = 0) -> list:
    """A platform bench: 0 empty, 1 somebody waiting on it, chin in hand, 2 two, side by side."""
    k %= 3
    out = [(0, [[-94, -34], [94, -34]]), (0, [[-94, 6], [94, 6]]), (0, [[-78, 6], [-78, -84]]), (0, [[78, 6], [78, -84]]), (0, [[-94, -10], [94, -10]])]
    sit = [(0, _arc(0, 74, 14, 14, 270, 630, 8)), (0, [[0, 60], [-4, 8], [2, -30], [40, -32], [42, -86], [54, -86]]), (0, [[-1, 44], [24, 6], [14, 58]])]
    if k == 0:
        return out + [(1, _rect(17, 14, 44, -18)), (1, _arc(44, -4, 8, 8, 180, 0, 3))]
    if k == 1:
        return out + [(1, s) for _, s in _all(sit, dx=-22)]
    return out + _all(sit, dx=-52) + [(1, s) for _, s in _all(sit, dx=46, sx=-1)]


def _river_bridge(k: int = 0) -> list:
    """A suspension bridge from the cliffs to the city, the river under it; on the second step it is lit."""
    cable = [[-98, 0], *[[-52 + 104 * i / 8, 74 - 74 * (1 - ((i - 4) / 4) ** 2) + 4] for i in range(9)], [98, 0]]
    out = [(0, [[-98, -20], [98, -20]]), (0, cable), *[(0, [[x, -52], [x, 82]]) for x in (-52, 52)], *[(0, [[x, y], [x, -20]]) for x, y in ((-26, 22), (0, 4), (26, 22))],
           (1, [[-98, -52], [-84, -36], [-70, -58], [-60, -72]]), (1, [[-40, -68], [-20, -60], [0, -68], [20, -60], [40, -68]]), (1, [[-30, -88], [-10, -80], [10, -88], [30, -80], [50, -88]])]
    return out + ([(1, _ray(x, 90, d, 4, 22)) for x in (-52, 52) for d in (30, 90, 150)] if k % 2 else [])


def _boots_and_shades(k: int = 0) -> list:
    """Tall boots, and over them a pair of dark glasses; on the second step a glint on the glass."""
    boot = [[-14, 20], [-16, -64], [-22, -92], [-8, -92], [-4, -74], [12, -92], [40, -92], [40, -80], [16, -62], [14, 20], [-14, 20]]
    out = [(0, _all([(0, boot)], dx=-42)[0][1]), (0, _all([(0, boot)], dx=26)[0][1]), (1, [[-74, 84], [-68, 54], [-54, 44], [-30, 44], [-16, 54], [-10, 84], [-74, 84]]),
           (1, [[74, 84], [68, 54], [54, 44], [30, 44], [16, 54], [10, 84], [74, 84]]), (1, [[-10, 78], [0, 84], [10, 78]]), (1, [[-74, 82], [-96, 74]]), (1, [[74, 82], [96, 74]])]
    return out + ([(0, [[-54, 74], [-40, 56]]), (0, [[30, 74], [44, 56]])] if k % 2 else [])


def _mended_heart(k: int = 0) -> list:
    """A sore heart: 0 with a crack in it, 1 with a plaster over the crack."""
    whole = [(0, icons.heart(1)[0][1])]
    if k % 2 == 0:
        return whole + [(1, [[0, 40], [-18, 14], [14, -6], [-10, -34], [2, -58]])]
    strip = _all([(1, [[-52, -15], [-58, 0], [-52, 15], [52, 15], [58, 0], [52, -15], [-52, -15]]), (1, _rect(15, 15)), (1, [[-34, 0], [-28, 0]]), (1, [[28, 0], [34, 0]])], turn=32)
    return whole + strip


def _broadsheet_spy(k: int = 0) -> list:
    """Somebody behind an open newspaper: 0 hidden but for a hat, 1 two eyes over the top of it."""
    lift = (0, 22)[k % 2]
    out = [(0, [[0, 24], [-88, 34], [-88, -62], [0, -72], [88, -62], [88, 34], [0, 24]]), (0, [[0, 24], [0, -72]]), *[(0, [[s * 18, y], [s * 72, y + 6]]) for s in (-1, 1) for y in (0, -22, -44)],
           (1, [[-60, 46 + lift], [60, 46 + lift]]), (1, [[-34, 46 + lift], [-28, 80 + lift * .8], [28, 80 + lift * .8], [34, 46 + lift]])]
    return out + ([(1, _arc(s * 16, 44, 8, 9, 0, 360, 6)) for s in (-1, 1)] if k % 2 else [])


def _heart_parcel(k: int = 0) -> list:
    """A parcel tied with string: 0 shut, 1 open, a heart coming out of it, 2 empty and upside down."""
    k %= 3
    if k == 0:
        return [(0, _rect(66, 52, 0, -30)), (1, [[0, 22], [0, -82]]), (1, [[-66, -30], [66, -30]]), (1, [[0, 22], [-30, 56], [-48, 40], [0, 22], [48, 40], [30, 56], [0, 22]])]
    if k == 1:
        return [(0, [[-60, 0], [-60, -90], [60, -90], [60, 0]]), (0, [[-60, 0], [-96, 26], [-36, 16], [0, 0], [36, 16], [96, 26], [60, 0], [-60, 0]]), (1, _all([(0, icons.heart(0)[0][1])], scale=0.62, dy=52)[0][1])]
    return [(0, [[-60, 10], [-60, 88], [60, 88], [60, 10]]), (0, [[-60, 10], [-94, -18]]), (0, [[60, 10], [94, -18]]), (1, _all([(0, icons.heart(0)[0][1])], scale=0.34, dy=-52)[0][1]), (1, [[0, 0], [0, -16]])]


def _sun_shower(k: int = 0) -> list:
    """The sun behind a cloud and rain all the same: the drops fall a little further on the second step."""
    d = (0, -14)[k % 2]
    cloud = [[-70, -6], [-92, 10], [-82, 36], [-56, 38], [-42, 62], [-8, 62], [6, 42], [38, 42], [46, 14], [28, -6], [-70, -6]]
    rim = _arc(44, 48, 32, 32, 150, -62, 8)
    return [(0, cloud), (1, rim), *[(1, _ray(44, 48, a, 40, 58)) for a in (110, 70, 30, -10, -50)],
            *[(0, [[x, -22 + d], [x - 12, -50 + d]]) for x in (-58, -26, 6, 38)], *[(0, [[x, -58 + d], [x - 8, -78 + d]]) for x in (-44, -12, 20)]]


def _keyed_door(k: int = 0) -> list:
    """A car door with a key scoring a line along it; the line is longer on the second step."""
    x = (-10, 58)[k % 2]
    out = [(0, [[-92, -84], [-96, 6], [-54, 74], [50, 78], [84, 6], [88, -84], [-92, -84]]), (0, [[-78, 6], [-46, 60], [44, 64], [68, 6], [-78, 6]]), (0, _rect(14, 5, 58, -12)),
           (1, [[-84, -38], [-60, -30], [-40, -42], [-18, -32], *([[x, -40]] if k % 2 == 0 else [[6, -44], [30, -32], [x, -42]])])]
    return out + [(1, [[x, -40], [x + 20, -54], [x + 26, -46]]), (1, _arc(x + 36, -66, 14, 14, 0, 360, 7))]


def _cold_bomber(k: int = 0) -> list:
    """A quilted bomber jacket, zipped to the chin; snow on it at the second step."""
    out = [(0, [[-22, 78], [-52, 62], [-88, -40], [-66, -50], [-48, -2], [-46, -74], [46, -74], [48, -2], [66, -50], [88, -40], [52, 62], [22, 78], [-22, 78]]),
           (0, [[-20, 78], [-16, 92], [16, 92], [20, 78]]), (0, [[0, 92], [0, -74]]), *[(1, [[-47, y], [-24, y - 7], [0, y]]) for y in (34, 6, -22, -50)], *[(1, [[0, y], [24, y - 7], [47, y]]) for y in (34, 6, -22, -50)]]
    return out + ([(1, _ray(x, y, d, -9, 9)) for x, y in ((-84, 74), (84, 82), (-92, -78)) for d in (0, 60, 120)] if k % 2 else [])


def _briefcase(k: int = 0) -> list:
    """A briefcase: 0 locked, 1 swinging open on papers."""
    if k % 2 == 0:
        return [(0, _rect(90, 56, 0, -20)), (0, [[-26, 36], [-26, 60], [26, 60], [26, 36]]), (1, [[-90, -10], [90, -10]]), *[(1, _rect(9, 9, x, -10)) for x in (-46, 46)]]
    return [(0, _rect(90, 34, 0, -52)), (0, [[-90, -18], [-74, 66], [74, 66], [90, -18]]), (1, [[-50, -18], [-42, 34], [10, 34], [6, -18]]), *[(1, [[-36, y], [0, y]]) for y in (18, 2)], (0, [[-22, 66], [-20, 82], [20, 82], [22, 66]])]


def _chess_bishop(k: int = 0) -> list:
    """A chess bishop, its slot cut in the mitre: 0 on its square, 1 gone along its diagonal."""
    man = [(0, [[-46, -92], [-46, -74], [-28, -66], [-16, -10], [-30, 0], [-16, 8], [-32, 34], [-22, 62], [0, 84], [22, 62], [32, 34], [16, 8], [30, 0], [16, -10], [28, -66], [46, -74], [46, -92], [-46, -92]]),
           (1, _arc(0, 93, 8, 8, 270, 630, 6)), (1, [[2, 38], [22, 60]]), (0, [[-28, -66], [28, -66]])]
    return man if k % 2 == 0 else _all(man, scale=0.7, dx=34, dy=22) + [(1, [[-92 + 30 * i, -92 + 30 * i], [-78 + 30 * i, -78 + 30 * i]]) for i in range(3)]


def _long_saloon(k: int = 0) -> list:
    """A long saloon car outside the station: 0 parked, 1 its lamps lit."""
    body = [(0, [[-100, -26], [-98, 2], [-62, 10], [-42, 44], [22, 44], [44, 10], [90, 4], [98, -26], [-100, -26]]), (0, [[-46, 10], [-32, 34], [14, 34], [28, 10], [-46, 10]]), (0, [[-10, 34], [-10, -20]]),
            *[(1, _arc(x, -30, 18, 18, 90, 450, 8)) for x in (-58, 58)]]
    return body + ([(1, _ray(96, -8, d, 4, 16)) for d in (30, -4, -38)] if k % 2 else [(1, [[-2, 0], [10, 0]])])


def _leaving_traveller(k: int = 0) -> list:
    """Somebody walking off with a suitcase, coat-tails flying: one stride, then the other."""
    s = (1, -1)[k % 2]
    return [(0, _arc(6, 76, 16, 16, 270, 630, 8)), (0, [[-10, 84], [28, 84]]), (0, [[4, 60], [-22, -14], [26, -18], [14, 58], [4, 60]]), (0, [[-4, -16], [s * 30 - 4, -52], [s * 26 - 12, -94], [s * 26 + 4, -94]]),
            (0, [[6, -16], [-s * 22 + 4, -54], [-s * 44, -90], [-s * 44 + 14, -92]]), (0, [[10, 44], [34, 20], [46, -10]]), (1, _rect(28, 22, 48, -40)), (1, [[38, -18], [38, -10], [56, -10], [56, -18]])]


def _guards_lantern(k: int = 0) -> list:
    """A guard's lantern swinging: one way, then the other."""
    one = [(0, _arc(0, 0, 26, 30, 0, 180, 6)), (0, [[-34, 0], [34, 0], [26, -16], [-26, -16], [-34, 0]]), (0, [[-24, -16], [-30, -70], [30, -70], [24, -16]]), (0, [[-36, -70], [36, -70], [36, -84], [-36, -84], [-36, -70]]),
           (1, [[0, -64], [-13, -50], [0, -24], [13, -50], [0, -64]]), *[(1, _ray(0, -46, d, 44, 66)) for d in (180, 155, 25, 0)]]
    return _all(one, turn=(-18, 18)[k % 2], dy=48)


def _glass_eye(k: int = 0) -> list:
    """An eye cut from crystal: facets round it; on the second step they catch the light."""
    out = [(0, [[-98, 0], [-54, 54], [54, 54], [98, 0], [0, -92], [-98, 0]]), (0, [[-98, 0], [98, 0]]), (0, [[-54, 54], [-30, 0], [0, 54], [30, 0], [54, 54]]), (0, [[-30, 0], [0, -92], [30, 0]]), (1, _arc(0, 6, 22, 22, 90, 450, 9)), (1, _arc(0, 6, 8, 8, 90, 450, 6))]
    return out + ([(1, _ray(0, 0, d, 76 if d == 90 else 92, 98 if d == 90 else 112)) for d in (40, 90, 140)] if k % 2 else [])


def _long_timetable(k: int = 0) -> list:
    """A timetable that goes on and on, down to the floor and along it; a finger of light moves down the lines."""
    out = [(0, [[-40, 92], [40, 92], [40, -60], [60, -84], [98, -84]]), (0, [[-40, 92], [-40, -64], [-16, -96], [98, -96]]), *[(0, [[-26, y], [-8, y]]) for y in (74, 52, 30, 8, -14, -36)], *[(0, [[4, y], [28, y]]) for y in (74, 52, 30, 8, -14, -36)]]
    y = (30, -14)[k % 2]
    return out + [(1, _rect(48, 11, 0, y)), (1, [[-84, y + 12], [-60, y], [-84, y - 12]])]


def _slow_smile(k: int = 0) -> list:
    """A face that did not mean to: 0 a straight mouth, 1 the smile getting out, 2 a grin."""
    k %= 3
    out = [(0, _arc(0, 0, 92, 92, 90, 450, 16)), *[(1, _arc(x, 24, 9, 13, 90, 450, 6)) for x in (-32, 32)]]
    if k == 0:
        return out + [(1, [[-36, -34], [36, -34]])]
    if k == 1:
        return out + [(1, [[-44, -26], [-20, -40], [14, -40], [40, -22], [52, -10]])]
    return out + [(1, [[-54, -14], *_arc(0, -14, 54, 48, 180, 360, 8)[1:], [-54, -14]])]


def _last_carriage(k: int = 0) -> list:
    """The back of the train going away: 0 at the platform, 1 smaller, 2 two red lamps far off."""
    k %= 3
    back = [(0, [[-56, -56], [-56, 62], [-34, 84], [34, 84], [56, 62], [56, -56], [-56, -56]]), (0, _rect(18, 56, 0, 0)), (0, _rect(10, 18, 0, 28)), *[(1, _arc(s * 38, -36, 10, 10, 90, 450, 7)) for s in (-1, 1)]]
    s, dy = ((0.96, 6), (0.58, 14), (0.28, 24))[k]
    low = -56 * s + dy
    return _all(back, scale=s, dy=dy) + [(0, [[sx * 38 * s, low], [sx * 92, -98]]) for sx in (-1, 1)] + [(0, [[-w, y], [w, y]]) for w, y in (((82, -80),) if k == 0 else ((60, -44), (76, -72)) if k == 1 else ((36, -18), (54, -44), (74, -72)))]


def _half_lit_house(k: int = 0) -> list:
    """A house at night: 0 one window lit, somebody waiting up, 1 the bed with nobody on one side of it."""
    if k % 2 == 0:
        return [(0, [[-70, -84], [-70, 14], [-90, 14], [0, 90], [90, 14], [70, 14], [70, -84], [-70, -84]]), (0, [[-16, -84], [-16, -34], [16, -34], [16, -84]]), (1, _rect(16, 16, 40, -8)), (1, [[40, 8], [40, -24]]), (1, [[24, -8], [56, -8]]), (0, _rect(16, 16, -40, -8)), *[(1, _ray(40, -8, d, 26, 40)) for d in (30, 0, -30)]]
    return [(0, [[-94, 60], [-94, -72]]), (0, [[94, 60], [94, -72]]), (0, [[-94, 40], [94, 40]]), (0, [[-94, -46], [94, -46]]), (0, _rect(34, 14, -46, 12)), (1, _rect(34, 14, 46, 12)), (0, _arc(-46, 20, 13, 13, 90, 450, 7)), (0, [[-94, -8], [-10, -4], [10, -10], [94, -8]]), (1, _ray(46, 12, 45, -9, 9)), (1, _ray(46, 12, 135, -9, 9))]


def _two_doubles(k: int = 0) -> list:
    """One person and the other one in the window: the reflection looks the other way."""
    man = lambda sx: _all([(0, _arc(0, 56, 24, 28, 90, 450, 9)), (0, [[sx * 24, 56], [sx * 33, 48], [sx * 22, 44]]), (0, [[-10, 30], [-12, 18], [-44, 4], [-50, -60], [50, -60], [44, 4], [12, 18], [10, 30]])], scale=0.86)
    turn = (1, -1)[k % 2]
    return _all(man(-turn), dx=-52, dy=-8) + [(1, s) for _, s in _all(man(turn), dx=52, dy=-8)] + [(1, [[0, 92], [0, -92]])]


def _playground_ball(k: int = 0) -> list:
    """A hoop on a playground fence: 0 the ball going up, 1 the ball dropping through."""
    hoop = [(0, [[-66, 20], [-66, 92], [30, 92], [30, 20], [-66, 20]]), (0, _rect(20, 16, -18, 48)), (1, _arc(-18, 14, 30, 8, 0, 360, 8)), (0, [[-46, 12], [-34, -30], [-2, -30], [10, 12]]), (0, [[-34, 8], [-14, -30]]), (0, [[-2, 8], [-22, -30]])]
    x, y = ((66, 26), (-18, -62))[k % 2]
    ball = [(1, _arc(x, y, 24, 24, 90, 450, 10)), (1, [[x - 24, y], [x + 24, y]]), (1, [[x, y + 24], [x, y - 24]])]
    trail = [(1, _arc(66, -96, 60, 90, 60, 82, 3)), (1, [[84, -52], [80, -20]])][1:] if k % 2 == 0 else [(1, [[-50, -84], [-60, -66]]), (1, [[14, -84], [24, -66]])]
    return hoop + ball + trail


MINE = {
    "express_front": icons.Icon(_express, 4, {11: 110}, "a train head on: far off, nearer, at the platform with its lamps lit, letting off steam"),
    "tunnel_mouth": icons.Icon(_tunnel_mouth, 3, {11: 100}, "a tunnel mouth, a lamp coming down it"),
    "platform_clock": icons.Icon(_platform_clock, 4, {11: 60}, "a station clock on its bracket: a minute to, the hour, at 3:15, twenty to eight"),
    "call_box": icons.Icon(_call_box, 3, {11: 130}, "a platform payphone: on the hook, ringing, hanging by its cord"),
    "flip_phone": icons.Icon(_flip_phone, 3, {11: 150}, "a flip phone: buzzing, a missed call, a heart"),
    "split_flaps": icons.Icon(_split_flaps, 2, {7: 170}, "a departure board with its flaps turning"),
    "rail_ticket": icons.Icon(_rail_ticket, 3, {8: 165}, "a ticket: whole, punched with a heart, torn in two"),
    "hanging_strap": icons.Icon(_hanging_strap, 2, {11: 120}, "straps swinging in a carriage"),
    "carriage_coupling": icons.Icon(_coupling, 2, {11: 90}, "two carriages: a gap, then coupled"),
    "semaphore_arm": icons.Icon(_semaphore, 2, {8: 160}, "a railway signal: stop, then go"),
    "waiting_bench": icons.Icon(_waiting_bench, 3, {11: 80}, "a platform bench: a bag on it, somebody waiting, two together"),
    "river_bridge": icons.Icon(_river_bridge, 2, {11: 90}, "a suspension bridge over a river, then lit"),
    "boots_and_shades": icons.Icon(_boots_and_shades, 2, {8: 165}, "tall boots and dark glasses"),
    "mended_heart": icons.Icon(_mended_heart, 2, {11: 90}, "a cracked heart, then a plaster on it"),
    "broadsheet_spy": icons.Icon(_broadsheet_spy, 2, {11: 90}, "somebody behind a newspaper, then their eyes over it"),
    "heart_out_of_box": icons.Icon(_heart_parcel, 3, {11: 100}, "a parcel: tied, a heart coming out, tipped up empty"),
    "sun_shower": icons.Icon(_sun_shower, 2, {11: 110}, "sun and rain at once"),
    "keyed_door": icons.Icon(_keyed_door, 2, {11: 90}, "a key scoring a line along a car door"),
    "cold_bomber": icons.Icon(_cold_bomber, 2, {8: 165}, "a quilted bomber jacket, then snow round it"),
    "briefcase": icons.Icon(_briefcase, 2, {8: 160}, "a briefcase: locked, open"),
    "chess_bishop": icons.Icon(_chess_bishop, 2, {8: 170}, "a chess bishop, then gone along its diagonal"),
    "long_saloon": icons.Icon(_long_saloon, 2, {11: 80}, "a long saloon car, then its lamps lit"),
    "leaving_traveller": icons.Icon(_leaving_traveller, 2, {11: 110}, "somebody walking off with a suitcase"),
    "guards_lantern": icons.Icon(_guards_lantern, 2, {11: 110}, "a guard's lantern swinging"),
    "glass_eye": icons.Icon(_glass_eye, 2, {8: 170}, "an eye cut from crystal"),
    "long_timetable": icons.Icon(_long_timetable, 2, {11: 90}, "a timetable that runs on across the floor"),
    "slow_smile": icons.Icon(_slow_smile, 3, {11: 80}, "a straight face, a smile getting out, a grin"),
    "last_carriage": icons.Icon(_last_carriage, 3, {11: 90}, "the back of a train going away"),
    "half_lit_house": icons.Icon(_half_lit_house, 2, {11: 80}, "a house with one window lit, then half a bed empty"),
    "window_double": icons.Icon(_two_doubles, 2, {11: 110}, "somebody and their reflection, looking different ways"),
    "fence_hoop": icons.Icon(_playground_ball, 2, {11: 110}, "a hoop on a playground, the ball up, then in"),
}

icons.add(MINE, {name: (2, {"object"}) for name in MINE})


# --- the type, the twelve arrivals, the two people --------------------------------------------------------------------------------------

def sign(text: str, colors: tuple, height: float, width: float, budget: int, y: float = 0, font: str = "Roman Duplex", x: float = 0) -> list[list[int]]:
    """A word in station lettering, its letters taking the colours in turn. Too heavy for the budget, it falls back to the plain face."""
    if not m.readable(text, font, budget):
        font = "Futural"
    out, i = [], 0
    for glyph in m.glyph_strokes(text, font, height, 0, width):
        if glyph:
            out += art.to_points([[[p[0] + x, p[1] + y] for p in s] for s in glyph], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return m.hard_fit(out, budget)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


BEND = {11: 120}
ON, ALL = "ON TIME", "ALWAYS ON TIME"


def the_arrival(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title pulling in, another way each time: (points, motion, how)."""
    icon = icons.icon
    fit = lambda art_: max(12, room - len(art_))                                                                    # noqa: E731
    if k == 0:          # down the line, in the dark
        rails = _lines([[[-60, 20], [-330, -300]], [[60, 20], [330, -300]], [[-130, -70], [130, -70]], [[-220, -180], [220, -180]]], "blue")
        return sign(ALL, ("white",), 120, 325, fit(rails), 130, "Futural") + rails, BEND, "over the rails, far off"
    if k == 1:          # the clock strikes
        top = icon("platform_clock", 1, ("white", "blue"), 175, 0, 115)
        return top + sign(ON, ("white",), 130, 300, fit(top), -215, "Futural"), {11: 110}, "and the station clock strikes"
    if k == 2:          # the departures board: two rows of flaps, the hinge across the middle of each
        frame = _lines([_rect(332, 205), [[-332, 0], [332, 0]], [[-200, 205], [-200, 320]], [[200, 205], [200, 320]]], "blue")
        half = (room - len(frame)) // 2
        return sign("ALWAYS", ("white",), 135, 300, half, 100, "Futural") + sign(ON, ("red",), 135, 300, half, -100, "Futural") + frame, BEND, "on the departures board"
    if k == 3:          # the train under its sign
        low = icon("express_front", 2, ("white", "red"), 185, 0, -115)
        return low + sign(ON, ("red",), 125, 300, fit(low), 230, "Futural"), {11: 115}, "and the train stands under it"
    if k == 4:          # a sign hanging over the platform
        frame = _lines([_rect(332, 110, 0, 20), [[-220, 130], [-220, 320]], [[220, 130], [220, 320]]], "blue") + _lines([[[-110, -210], [110, -210]], [[60, -250], [110, -210], [60, -170]]], "red")
        return sign(ON, ("white",), 170, 300, fit(frame), 20) + frame, BEND, "on a hanging sign, this way"
    if k == 5:          # the clock face, the word across it
        ring = _lines([_arc(0, 0, 330, 330, 90, 450, 18)] + [_ray(0, 0, d, 262, 312) for d in range(0, 360, 30) if d not in (0, 180)], "blue")
        hands = _lines([_ray(0, 0, 90, 92, 235), _ray(0, 0, 60, 105, 190)], "red")
        return sign("TIME", ("white",), 170, 262, fit(ring + hands)) + ring + hands, BEND, "across the clock face"
    if k == 6:          # a ticket, clipped
        edge = _lines([[[-335, -150], [-335, -40], [-298, 0], [-335, 40], [-335, 150], [335, 150], [335, 40], [298, 0], [335, -40], [335, -150], [-335, -150]]], "red")
        return sign(ON, ("white",), 175, 272, fit(edge)) + edge, {11: 130}, "printed on a ticket"
    if k == 7:          # the blind on the side of the train
        car = _lines([_rect(338, 190, 0, 10), _rect(300, 72, 0, 90), [[-338, -30], [338, -30]]], "white") + _lines([_arc(x, -215, 44, 44, 90, 450, 8) for x in (-190, 190)], "blue")
        return sign(ON, ("red",), 110, 270, fit(car), 90, "Futural") + car, BEND, "on the blind of the train"
    if k == 8:          # a pocket watch
        case = _lines([_arc(0, -40, 275, 275, 90, 450, 18), _arc(0, 262, 30, 30, 270, 630, 6), [[28, 280], [110, 330], [210, 300], [330, 330]]], "purple")
        return sign("TIME", ("white",), 160, 220, fit(case), -40) + case, {11: 125}, "in a pocket watch"
    if k == 9:          # the board again, every flap another colour
        frame = _lines([_rect(332, 205), [[-332, 0], [332, 0]]], "white")
        half = (room - len(frame)) // 2
        return sign("ALWAYS", SIX, 145, 305, half, 100, "Futural") + sign(ON, SIX[::-1], 145, 305, half, -100, "Futural") + frame, BEND, "on the board, in every colour"
    if k == 10:         # the train, every colour
        low = icon("express_front", 2, ("yellow", "red"), 185, 0, -115)
        return low + sign(ON, SIX, 140, 315, fit(low), 230, "Futural"), {11: 130}, "and the train comes in, in every colour"
    if k == 11:         # one line of type along the track
        rails = _lines([[[-335, y], [335, y]] for y in (-90, 90)], "blue") + _lines([[[x, -90], [x, -150]] for x in (-240, -80, 80, 240)], "red")
        return sign(ALL, ("white", "cyan"), 130, 325, fit(rails), 0, "Futural") + rails, {11: 130}, "along the track"
    lamps = _lines([_arc(x, -190, 34, 34, 90, 450, 8) for x in (-130, 130)], "red") + _lines([[[-95, -190], [95, -190]], [[-330, 120], [-240, 120]], [[240, 120], [330, 120]]], "blue")
    return sign(ON, ("white",), 170, 300, fit(lamps), 20) + lamps, {11: 115}, "over two tail lamps"


def the_pair(k: int) -> tuple[list[list[int]], str]:
    """The two of them, nearer every time: 0 a platform each, 1 calling across, 2 one platform, 3 a hand held out, 4 together under the clock."""
    pose = icons.pose
    if k == 4:
        return icons.icon("embrace", 0, ("yellow", "red"), 215, 0, -90) + icons.icon("platform_clock", 1, ("cyan", "white"), 100, 0, 225), "Together, under the clock"
    his, hers, apart, y = (("stand", "stand", 225, 30), ("wave", "wave", 205, 30), ("reach", "stand", 130, 20), ("offer", "reach", 105, 20))[k]
    two = pose(his, ("red",), 200, -apart, y, simple=False) + [[-p[0], *p[1:]] for p in pose(hers, ("blue",), 200, -apart, y, simple=False)]
    floor = [[[-330, -190], [-120, -190], [-120, -300]], [[330, -190], [120, -190], [120, -300]], [[-90, -300], [90, -300]]] if k < 2 else [[[-330, -190], [330, -190]], [[-330, -230], [330, -230]]]
    return two + _lines(floor, "white"), ("One on each platform, the track between them", "Calling across the track", "On the same platform now", "A hand held out")[k]


# --- the lists: station things the projector runs on its own clock ---------------------------------------------------------------------

AXLE, HAND, FACE, ROWS, SQUARES = 4, 50, 51, 14, 47


def second_hand(a, b, k=0):
    """The second hand: it jumps round the dial, the whole face on the beat"""
    return [m.spec(FACE, "arcs", color=b, hflip=(230, 215)[k % 2], zoom=200) if i % 4 == 0 else m.spec(HAND, "arcs", color=a, rotate=250, zoom=205) if i % 4 == 2 else
            m.spec((m.STAR12, m.WEDGES)[(i // 2 + k) % 2], color=a, rotate=(240, 226)[i % 4 // 2], zoom=205) for i in range(8)]


def sleepers(a, b, k=0):
    """Sleepers going by under the train, quicker and quicker"""
    return [m.spec((m.BARS, m.RAILS, m.BARS, m.SIDES)[(i + k) % 4], color=b if i % 4 == 0 else a, rotate=(236, 224, 248, 230)[i % 4], hflip=(0, 230)[i % 2], zoom=(200, 0)[i % 2]) for i in range(8)]


def split_flap(a, b, k=0):
    """Flaps turning over on the board: rows tip edge-on and back"""
    return [m.spec((SQUARES, m.RAILS, m.BARS, ROWS)[(i + k) % 4], color=(a, a, b)[i % 3], vflip=(230, 0, 245)[i % 3], hflip=(0, 235, 0)[i % 3], rotate=(64, 228, 64, 240)[i % 4]) for i in range(8)]


def carriages(a, b, k=0):
    """Carriages rushing past: a side, an end, a gap"""
    return [m.OFF if i % 4 == 3 else m.spec((m.BOX, m.SIDES, m.BOX)[i % 4], color=(a, b, a)[i % 4], hflip=(240, 0, 226)[i % 4], rotate=(64, 238, 32)[i % 4], hmove=(0, 190)[k % 2], zoom=205) for i in range(12)]


def pistons(a, b, k=0):
    """The rods and wheels turning over"""
    return [m.spec(p, "arcs", color=c, rotate=r, hmove=(0, 210)[k % 2], zoom=z) for p, c, r, z in ((AXLE, a, 240, 0), (m.SUN, b, 226, 180), (AXLE, a, 252, 180), (m.SAW_RING, b, 214, 0), (AXLE, b, 236, 0), (m.SUN, a, 246, 190))]


def headlamp(a, b, k=0):
    """The headlamp out of the tunnel: small, larger, then the beams"""
    return [m.spec((m.RING, m.DASH_RING, m.SAW_RING, m.SUN)[(i + k) % 4], "arcs", size=z, color=(a, b)[i % 2], rotate=(226, 244)[i % 2], zoom=(180, 210)[k % 2]) for i, z in enumerate((120, 70, 30, 0))] + [m.spec(m.WEDGES, color=b, rotate=220, zoom=200), m.spec(m.STAR12, color=a, rotate=236)]


def points(a, b, k=0):
    """The points change: one track, the other, both at once"""
    return [m.spec((m.VEE, m.DIAG, m.X, m.Y3)[(i + k) % 4], color=b if i % 4 == 2 else a, rotate=(64, 0, 200, 32)[i % 4], hmove=(230, 210)[i % 2], hflip=(0, 200)[k % 2]) for i in range(8)]


def signal_arm(a, b, k=0):
    """The signal arm: down, down, up"""
    return [m.spec((m.LINE, 48)[i % 2], color=b if i in (3, 7) else a, rotate=t, vmove=(225, 205)[i % 2], hmove=(0, 215)[k % 2]) for i, t in enumerate((0, 8, 16, 32, 64, 56, 48, 32))]


def steam(a, b, k=0):
    """Steam rolling along the platform"""
    return [m.spec(p, "arcs", color=c, rotate=r, zoom=z, vmove=(200, 0)[k % 2], hmove=(0, 210)[k % 2]) for p, c, r, z in ((m.WAVY_RING, a, 220, 200), (m.SWIRL, b, 246, 0), (m.IRIS, a, 236, 190), (m.WAVY_RING, b, 250, 170), (m.SWIRL, a, 228, 200))]


def concourse(a, b, k=0):
    """The arches of the station roof, one behind another"""
    return [m.spec((m.ARCH, m.ARCHES)[(i + k) % 2], "arcs", size=(90, 40, 0, 0)[i % 4], color=b if i % 4 == 3 else a, rotate=(64, 240)[i % 2], hflip=(238, 0)[i % 2], zoom=200) for i in range(8)]


def sparks(a, b, k=0):
    """Sparks off the overhead wire"""
    return [m.OFF if i % 3 == 2 else m.spec((m.STAR4, m.SHARDS, m.STAR8, m.WEDGES)[(i + k) % 4], color=(a, b)[i % 2], rotate=(235, 250)[i % 2], zoom=210, vmove=(0, 210)[k % 2]) for i in range(12)]


def doors(a, b, k=0):
    """The doors slide apart, and to again"""
    return [m.spec((m.BOX, m.SIDES, m.RAILS, m.DIAMOND)[(i + k) % 4], color=(a, a, b, a)[i % 4], hflip=(215, 240)[i % 2], rotate=(32, 64)[i % 2], size=(120, 0)[i % 2], zoom=180) for i in range(8)]


LISTS = {f.__name__: f for f in (second_hand, sleepers, split_flap, carriages, pistons, headlamp, points, signal_arm, steam, concourse, sparks, doors)}


def _air(name: str, colors: tuple) -> tuple[list[list[int]], dict]:
    """A handful of long straight beams, cheap enough to send between two pictures."""
    a, b = colors[0], colors[-1]
    if name == "track":         # two rails to the horizon
        return m.segs([((-30, 90), (-330, -330)), ((30, 90), (330, -330))], a) + m.segs([((-330, 90), (330, 90))], b), {8: 215}
    if name == "crossing":      # two lines over each other
        return m.segs([((-330, -200), (330, 200)), ((-330, 200), (330, -200))], a) + m.segs([((0, -330), (0, 330))], b), {6: 225}
    if name == "canopy":        # the platform roof overhead, folding
        return m.segs([((-330, 60), (0, 300)), ((0, 300), (330, 60))], a) + m.segs([((-330, -240), (330, -240))], b), {8: 205}
    return m.segs([((x, -320), (x, 320)) for x in (-250, 250)], a) + m.segs([((-250, 0), (250, 0))], b), {7: 210}      # "buffers"


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`."""

    def __init__(self) -> None:
        super().__init__(G, bar, 0.75)
        self.missed, self.titles, self.turns, self.drive = [], 0, 0, 0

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
                return
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        self._add(show.frame(at, what, points, motion_), text=text, line=line, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 290, motion_: dict | None = None, **how):
        motion_ = {c: v for c, v in (motion_ or icons.ICONS[name].motion).items() if c != 5}      # never a size pulse
        if not motion_ or set(motion_) == {11}:
            motion_ = self.sway(motion_.get(11, 100))
        self.pic(n, beat, what, icons.icon(name, k, colors, size, **how), motion_, line, f"icon:{name}")

    def sway(self, bend: int) -> dict:
        """A bend is a drawing wobbling in place (measured: 2-6 of lit motion). Under full drums the picture turns like a coin instead (20-30)."""
        if self.drive < FULL:
            return {11: min(215, bend + self.drive)}
        self.turns += 1
        return {8: (172, 186, 178)[self.turns % 3]}

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list, if it can be sent in time; too long a one loses its end, not its rhythm."""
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
            specs = specs[:-1]

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 2.2, k: int = 0, what: str | None = None):
        self.run(n, beat, name, what or LISTS[name].__doc__, LISTS[name](a, b, k), beats)

    def colours(self, n: float, beat: float, name: str, beats: float = 2.2, k: int = 0, stride: int = 1):
        """One of LISTS with a new colour on every step: only from PEAK."""
        steps = LISTS[name](0, 0, k)
        self.run(n, beat, "rainbow", f"{LISTS[name].__doc__}, a colour a step", [x if x is m.OFF else (x[0], x[1], {**x[2], "color": LAMPS_LIT[i * stride % 7]}) for i, x in enumerate(steps)], beats)

    def builtin(self, n: float, hold: float):
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=hold * BAR):
            self._add(cue, look=BUILTINS[n])

    def haze(self, n: float, beat: float, name: str, colors: tuple):
        """A sheet, fan or tunnel of beams from the library, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), colors=colors)[0]
        at, room = bar(n, beat), self.room(bar(n, beat))
        if len(cue.points) > room:
            self.missed.append(f"{where(at)}: haze {name} ({len(cue.points)} points, room for {room})")
            return
        self._add(cue, look=f"haze:{name}")

    def air(self, n: float, beat: float, name: str, colors: tuple):
        points, motion_ = _air(name, colors)
        self.pic(n, beat, f"Beams: {name}", points, motion_, look=f"air:{name}")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), **({"colors": colors} if colors else {}))[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.7)

    def arrive(self, n: float, beat: float = 0, line: int | None = None):
        """The title, whole as its last word lands, another way each time."""
        points, motion_, how = the_arrival(self.titles, min(150, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{self.titles}", ON)
        self.titles += 1

    def pair(self, n: float, beat: float, k: int, line: int | None = None):
        points, what = the_pair(k)
        self.pic(n, beat, what, points, self.sway(110), line, f"pair:{k}")

    def drop(self, n: int, steps: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        cue = show.program(bar(n), what, G.fit(steps, beats))
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13), f"dark before bar {n}")
        self._add(cue, scenes=G.fit(steps, beats), look="drop")


def _pull_in(a: int, b: int, c: int, k: int = 0) -> list[tuple]:
    """The hit of a drop: the lamp full in your face, the wheels, the brakes."""
    return [m.spec(m.STAR12, color=a, rotate=(236, 250)[k % 2]), m.spec(m.WEDGES, color=b, rotate=216, zoom=205), m.spec((m.SAW_RING, m.SUN)[k % 2], "arcs", color=c, rotate=240),
            m.spec((m.X, m.BLADES)[k % 2], color=a, rotate=226, zoom=200), m.spec(m.STAR8, color=b, rotate=246), m.OFF]


W, R, B, V, C, Y, N = m.WHITE, m.RED, m.BLUE, m.VIOLET, m.CYAN, m.GOLD, m.GREEN
WR, RW, WB, BW, RB = ("white", "red"), ("red", "white"), ("white", "blue"), ("blue", "white"), ("red", "blue")


def _intro(s: Score) -> None:
    """Bars 0-3: a lamp far off, a phone, the title."""
    s.dark(-1.0, "dark")
    s.run(0, 0, "far lamp", "A lamp, far off in the dark", [m.spec(m.RING, "arcs", color=W, size=z, hmove=150, vmove=165) for z in (225, 215, 205, 190)], 4)
    s.icon(1, 0, "call_box", 1, WR, "A payphone on the platform, ringing", 0)
    s.haze(1, 2, "gateway", BW)
    s.arrive(2, 0, 1)
    s.icon(3, 0, "heart_out_of_box", 1, RW, "A parcel, and a heart coming out of it", 2)


def _beat_in(s: Score) -> None:
    """Bars 4-7: the drums."""
    s.drop(4, _pull_in(W, B, R), 2, "DROP: the beat; the lamp full in your face")
    s.pair(4, 2.6, 0, 3)
    s.icon(5, 0, "flip_phone", 0, BW, "A flip phone, buzzing", 4)
    s.beams(5, 1.8, "second_hand", W, B)
    s.arrive(6, 0, 5)
    s.beams(6, 1.9, "signal_arm", W, R)
    s.icon(7, 0, "heart_out_of_box", 2, WR, "A box tipped up: this is all of it", 6)


def _hook_one(s: Score) -> None:
    """Bars 8-15: white, red and blue."""
    s.drop(8, _pull_in(R, W, B, 1), 2, "DROP: hook 1, the wheels and the brakes")
    s.beams(8, 2, "headlamp", W, R, 2.2)
    s.icon(9, 0, "call_box", 1, RW, "The payphone rings and rings", 7)
    s.beams(9, 1.8, "sleepers", W, B)
    s.arrive(10, 0, 8)
    s.beams(10, 1.9, "split_flap", W, B)
    s.icon(11, 0, "heart_out_of_box", 0, BW, "A present, tied up", 9, motion_={8: 175})
    s.haze(11, 2, "fan_swing", ("red", "white"))
    s.pair(12, 0, 0, 10)
    s.beams(12, 1.9, "pistons", R, W)
    s.icon(13, 0, "flip_phone", 1, WR, "One missed call", 11)
    s.beams(13, 1.8, "carriages", W, R)
    s.arrive(14, 0, 12)
    s.beams(14, 1.9, "steam", W, B)
    s.icon(15, 0, "bouquet", 0, RW, "Flowers", 13)
    s.beams(15, 1.8, "points", W, R)


def _verse_one(s: Score) -> None:
    """Bars 16-31: night, a picture for every line."""
    s.pair(16, 0, 1, 14)
    s.icon(16, 2.6, "moon", 0, WB, "The moon over the station", 15, motion_={7: 170})
    s.haze(17, 0.7, "searchlights", BW)
    s.beams(17, 2.5, "concourse", B, W)
    s.icon(18, 0.7, "long_timetable", 0, WB, "A timetable that goes on for ever", 17)
    s.icon(18, 2.7, "long_timetable", 1, WR, "Further down it", 17)
    s.icon(19, 0.7, "mended_heart", 0, RW, "A sore heart", 18)
    s.icon(19, 2.6, "mended_heart", 1, RW, "And a plaster on it", 18, motion_={8: 170})
    s.icon(20, 0.5, "semaphore_arm", 0, WR, "The signal: stop", 19)
    s.beams(20, 2.4, "signal_arm", R, W, 2)
    s.icon(21, 0.5, "fence_hoop", 0, WB, "A hoop: the ball goes up", 20)
    s.icon(21, 2.5, "fence_hoop", 1, WR, "And in", 20, motion_={7: 165})
    s.icon(22, 1.0, "waiting_bench", 1, WB, "Somebody waiting on a bench", 21)
    s.icon(23, 0.0, "platform_clock", 2, WR, "The station clock says 3:15", 22)
    s.icon(23, 2.5, "broadsheet_spy", 0, WB, "A hat behind a newspaper", 23)
    s.icon(24, 0.4, "broadsheet_spy", 1, WR, "Two eyes over the top of it", 23, motion_={8: 165})
    s.icon(24, 2.4, "long_saloon", 1, WR, "A long car outside, lamps on", 24, motion_={11: 130, 8: 160})
    s.beams(25, 0.3, "points", B, W, 3, 1)
    s.icon(25, 3.5, "river_bridge", 0, WB, "Over the river, from the cliffs to the city", 26)
    s.icon(26, 1.5, "river_bridge", 1, ("blue", "white"), "The bridge lit up", 26)
    s.beams(26, 3.3, "sleepers", W, B, 1.2)
    s.icon(27, 1.0, "boots_and_shades", 0, WR, "Tall boots and dark glasses", 27)
    s.icon(27, 3.0, "boots_and_shades", 1, ("blue", "white"), "A glint on the glass", 27, motion_={7: 180})
    s.icon(28, 1.1, "slow_smile", 0, WB, "A straight face", 28)
    s.icon(28, 3.1, "slow_smile", 1, WR, "And the smile gets out", 28)
    s.logo(29, 1.2, "knot_viewfinder", ("white", "red"), {8: 180})
    s.beams(29, 3.2, "doors", W, B, 2.2)
    s.icon(30, 1.5, "rail_ticket", 2, RB, "One ticket, torn in two", 30)
    s.icon(31, 0.0, "question", 1, WR, "A question", 31, motion_={8: 190})


def _hook_two(s: Score) -> None:
    """Bars 32-40."""
    s.drop(32, _pull_in(B, W, R), 2, "DROP: hook 2")
    s.beams(32, 2, "pistons", W, B, 2.2, 1)
    s.icon(33, 0, "flip_phone", 0, RW, "The little phone again", 32, motion_={11: 190})
    s.beams(33, 1.8, "steam", W, B, 2.2, 1)
    s.arrive(34, 0, 33)
    s.beams(34, 1.9, "headlamp", R, W, 2.2, 1)
    s.icon(35, 0, "heart_out_of_box", 1, WR, "The heart out of its box", 34, motion_={8: 165})
    s.logo(35, 2.2, "knot_target", ("white", "blue"), {7: 180})
    s.pair(36, 0.4, 2, 35)
    s.beams(36, 2.2, "carriages", B, W, 1.8, 1)
    s.icon(37, 0, "call_box", 1, BW, "The payphone: still ringing", 36)
    s.beams(37, 1.8, "second_hand", W, R, 2.2, 1)
    s.arrive(38, 0, 37)
    s.beams(38, 1.9, "split_flap", R, W, 2.2, 1)
    s.icon(39, 0, "bouquet", 1, WR, "Flowers, held out", 38)
    s.beams(39, 1.8, "sparks", W, B)


def _carriage(s: Score) -> None:
    """Bars 40-43: the drums stop."""
    s.icon(40, 0, "express_front", 3, WB, "The train stands there, letting off steam", 39)
    s.icon(40, 2.2, "hanging_strap", 0, WB, "Straps, swinging one way", 40)
    s.icon(41, 0, "hanging_strap", 1, BW, "And the other", 40)
    s.icon(41, 2, "sun_shower", 0, WB, "Sun and rain at once", 41)
    s.icon(42, 0, "sun_shower", 1, BW, "It keeps coming down", 42)
    s.icon(42, 2, "storm_cloud", 1, WB, "A storm cloud", 42)
    s.icon(43, 0.3, "keyed_door", 1, WR, "A key, all along a car door", 43)


def _express(s: Score) -> None:
    """Bars 44-51: non-stop. Beams in the haze, a picture only where the train goes through a station."""
    s.drop(44, _pull_in(W, R, B, 1), 2, "DROP: the express, non-stop")
    s.haze(44, 2.4, "fan_swing", RW)
    s.beams(45, 0.4, "sleepers", W, R, 1.8)
    s.haze(45, 2.4, "tunnel", WR)
    s.haze(46, 0.4, "scissor_planes", RW)
    s.beams(46, 2.4, "carriages", W, R, 1.8)
    s.beams(47, 0.4, "sparks", W, R, 1.8)
    s.haze(47, 2.4, "three_planes", ("red", "white"))
    s.icon(48, 0, "fence_hoop", 1, WR, "A hoop goes by the window", 48)
    s.builtin(48.5, 1.5)
    s.haze(50, 0, "double_helix", RW)
    s.haze(50, 2, "corkscrew", ("white", "red"))
    s.beams(51, 0, "headlamp", W, R, 2, 1)
    s.haze(51, 2, "triangle_corridor", ("red", "white"))


def _scales(s: Score) -> None:
    """Bars 52-55."""
    s.icon(52, 0, "scales", 0, WB, "Scales, level", 52, motion_={8: 160})
    s.icon(52, 2, "scales", 1, WR, "Tipped", 52, motion_={8: 175})
    s.icon(53, 0, "glass_eye", 0, WB, "An eye cut from crystal", 53)
    s.icon(53, 2, "glass_eye", 1, ("blue", "white"), "It catches the light", 53, motion_={7: 180})
    s.beams(53, 3.9, "points", R, W, 1.8)
    s.icon(54, 2, "rail_ticket", 2, BW, "The torn ticket", 54)
    s.icon(55, 0.3, "question", 3, WR, "The question again", 55, motion_={7: 190})


def _hook_three(s: Score) -> None:
    """Bars 56-63."""
    s.drop(56, _pull_in(R, B, W), 2, "DROP: hook 3")
    s.beams(56, 2, "sparks", W, R, 2.2, 1)
    s.icon(57, 0, "call_box", 2, WR, "The payphone, hanging by its cord", 56, motion_={11: 150})
    s.beams(57, 1.8, "sleepers", W, R, 2.2, 1)
    s.arrive(58, 0, 57)
    s.beams(58, 1.9, "pistons", B, W)
    s.icon(59, 0, "rail_ticket", 1, WR, "A ticket with a heart punched in it", 58, motion_={8: 170})
    s.haze(59, 2, "rolling_swell", ("blue", "white"))
    s.pair(60, 0, 3, 59)
    s.beams(60, 1.9, "doors", W, R, 2.2, 1)
    s.icon(61, 0, "flip_phone", 1, BW, "Another missed call", 60)
    s.beams(61, 1.8, "concourse", W, B, 2.2, 1)
    s.arrive(62, 0, 61)
    s.beams(62, 1.9, "carriages", R, W)
    s.icon(63, 0, "heart_out_of_box", 2, WR, "The box, tipped up: the last of it", 62)
    s.beams(63, 1.8, "steam", R, B)


def _bridge(s: Score) -> None:
    """Bars 64-67: Ashanti alone. Purple."""
    PW, WP = ("purple", "white"), ("white", "purple")
    s.icon(64, 0, "waiting_bench", 2, RB, "Two on one bench", 63)
    s.icon(64, 2.4, "window_double", 0, WP, "Somebody and their reflection", 64)
    s.icon(65, 0.4, "window_double", 1, PW, "It looks the other way", 64)
    s.icon(65, 2.4, "half_lit_house", 0, PW, "One window still lit", 65)
    s.icon(66, 0.4, "half_lit_house", 1, WP, "Half the bed empty", 65)
    s.icon(66, 2.4, "guards_lantern", 0, WP, "The guard's lantern", 66)
    s.arrive(67, 0.9, 66)


def _cold(s: Score) -> None:
    """Bars 68-71: the drums again; then black in the middle of a bar."""
    s.beams(67, 2.8, "second_hand", W, V, 2)
    s.icon(68, 1.2, "carriage_coupling", 0, WB, "Two carriages, a gap between them", 68)
    s.icon(68, 3.0, "carriage_coupling", 1, WB, "Coupled", 68)
    s.icon(69, 1.0, "cold_bomber", 0, BW, "A quilted jacket", 69)
    s.icon(69, 3.0, "cold_bomber", 1, WB, "Snow on it", 69, motion_={7: 175})
    s.icon(70, 1.0, "dealt_card", 0, WR, "A card dealt", 70)
    s.beams(70, 2.8, "split_flap", B, W, 2)
    s.icon(71, 1.0, "guards_lantern", 1, WR, "The lantern swings: all change", 71)
    s.dark(bar(71, 3.5), "black, with the drums")


def _packed(s: Score) -> None:
    """Bars 72-79: the drums come back in the middle of a bar."""
    s.run(72, 2, "return", "The drums: the wheels bite", _pull_in(W, B, W, 1)[:5], 1.8)
    s.icon(73, 0, "leaving_traveller", 0, WR, "Somebody walks off with a suitcase", 72)
    s.icon(73, 2.5, "alarm_clock", 0, WB, "An alarm clock", 73)
    s.icon(74, 0.4, "alarm_clock", 1, WR, "It goes off", 73)
    s.icon(74, 2.5, "briefcase", 0, WB, "A briefcase, locked", 74)
    s.haze(75, 0.8, "ceiling_and_floor", BW)
    s.logo(75, 3.0, "knot_diamond", ("white", "blue"), {7: 170})
    s.beams(76, 0.9, "signal_arm", B, W, 1.8, 1)
    s.icon(76, 2.8, "chess_bishop", 0, WB, "A bishop on its square", 76)
    s.icon(77, 0.8, "chess_bishop", 1, WR, "Gone, along its diagonal", 76)
    s.icon(77, 2.6, "long_saloon", 1, ("green", "white"), "The long car, in green", 77, motion_={11: 130, 8: 165})
    s.icon(78, 0.5, "rail_ticket", 1, WR, "The ticket, whole again", 78)
    s.beams(78, 2.3, "doors", W, B, 1.8)
    s.icon(79, 0.3, "question", 1, WR, "And the question, a last time", 79, motion_={8: 200})


def _rainbow(s: Score) -> None:
    """Bars 80-87: the peak, the only rainbow."""
    six = m.RAINBOW
    s.drop(80, [x if x is m.OFF else (x[0], x[1], {**x[2], "color": six[i % 7]}) for i, x in enumerate(_pull_in(0, 0, 0)[:5] + [m.spec(m.WEDGES, rotate=250)])], 2, "DROP: every lamp in the station at once")
    s.colours(80, 2, "headlamp")
    s.icon(81, 0, "flip_phone", 2, ("yellow", "white"), "THE PHONE IS ANSWERED: a heart on it", 80, motion_={8: 175})
    s.colours(81, 1.8, "sparks", stride=2)
    s.arrive(82, 0, 81)
    s.colours(82, 1.9, "doors", stride=2)
    boxes = [p for k, c, x in ((1, ("green", "red"), -165), (1, ("cyan", "yellow"), 165)) for p in icons.icon("heart_out_of_box", k, c, 155, x, 0)]
    s.pic(83, 0, "Every parcel open", boxes, {8: 200}, 82, "icon:heart_out_of_box")
    s.colours(83, 1.8, "pistons", stride=2)
    s.pair(84, 0, 4, 83)
    s.colours(84, 2.0, "carriages", stride=2)
    s.logo(85, 0, "knot_rainbow", (), {8: 205})
    s.colours(85, 2.0, "steam", stride=3)
    s.arrive(86, 0, 85)
    s.colours(86, 1.9, "sparks", k=1, stride=2)
    three = [p for c, x, y in (("red", -190, -110), ("yellow", 0, 130), ("cyan", 190, -110)) for p in icons.icon("heart", 0, (c,), 150, x, y)]
    s.pic(87, 0, "Hearts on every platform", three, {7: 215}, 86, "icon:heart")
    s.colours(87, 1.8, "pistons", k=1, stride=1)


def _credits(s: Score) -> None:
    """Bars 88-98: the board, the title, the train leaves; dark."""
    board = _lines([_rect(334, 200), [[-334, 0], [334, 0]], [[-200, 200], [-200, 325]], [[200, 200], [200, 325]]], "blue")
    s.pic(88, 0, f"Credit on the departures board: {LEAD}", sign(LEAD, ("white",), 145, 300, 70, 100, "Futural") + board, {11: 115}, 87, "credit", LEAD)
    s.pic(89, 0.4, f"And on the row below: {GUEST}", sign(LEAD, ("white",), 145, 300, 54, 100, "Futural") + sign(GUEST, ("red",), 145, 300, 54, -100, "Futural") + board, {11: 115}, 88, "credit", f"{LEAD} {GUEST}")
    s.arrive(90, 0, 89)
    s.beams(90, 2.4, "sleepers", B, W, 1.6)
    s.icon(91, 0, "express_front", 2, WR, "The train, ready to leave", 90)
    s.haze(91, 2, "light_sheet_sweep", ("blue",))
    s.builtin(92, 1.3)
    s.icon(93, 1.4, "last_carriage", 0, WR, "The back of the train, still at the platform", 92, motion_={11: 110})
    s.arrive(94, 0, 93)
    s.beams(94, 2.4, "second_hand", W, B, 2, 1)
    s.icon(95, 1, "last_carriage", 1, WR, "Going", 94, motion_={11: 110})
    s.icon(96, 0, "last_carriage", 2, ("blue", "red"), "Two red lamps, far down the line", 95, motion_={11: 100})
    s.logo(96, 2.6, "knot_badge", ("white", "blue"), {11: 90})
    s.icon(97, 1.4, "platform_clock", 1, WB, "The station clock, on the hour", None, 250, {11: 60})
    s.dark(bar(98, 0.4), "dark")


def score() -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score()
    for section, drive in ((_intro, 30), (_beat_in, 60), (_hook_one, 60), (_verse_one, 55), (_hook_two, 60), (_carriage, 30), (_express, 60), (_scales, 50), (_hook_three, 60),
                           (_bridge, 30), (_cold, 55), (_packed, 55), (_rainbow, 65), (_credits, 0)):
        s.drive = drive
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads LYRICS_FILE. The wall is the same either way: no picture uses the words."""
    slots(lyrics)
    return show.build(show.chain(score().cues))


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
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues(page)))
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
