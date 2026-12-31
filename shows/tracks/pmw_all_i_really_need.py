"""PMW (All I Really Need) - A$AP Rocky, ScHoolboy Q. A motel's neon sign, wired up letter by letter.

The file: 234.790 s decoded (the row says 234.773).

Grid, measured on this file: 65.000 BPM, bar n starts at 0.138 + 3.6923 n seconds.
  - The kick's onsets fit 130.00 far better than 129.98 or 130.02, and sit within 5 ms of the grid at bar 4 and at bar 50: no drift.
    130 is double time: the clap is on beats 2 and 4 of a 65 BPM bar, and the bass line is a loop of two such bars.
  - The kicks are on sixteenths 0, 6, 10 and 13 (beats 1, 2.5, 3.5, 4.25).
  - The first downbeat: the bass enters exactly on bar 4 (0.046 to 0.247 on the bass meter), and every section below is whole bars from it.

    bars      time     what plays                                what is on the wall
    0-3       0:00.1   hats, clap and a pad; no bass             night, blue: one searchlight, a bare sign, a cable that sparks
    4-15      0:14.9   DROP. bass; verse 1, two lines a bar      pink and blue: a picture a line, the A-Knot wired in by thirds
    16-19     0:59.2   the voice drops back, then runs           a pair of shades, a runner; then quick pictures on the quick lines
    20-23     1:14.0   bridge, sung far back in the mix          two people drive; the sign comes up the road, bigger every time
    24-27     1:28.8   DROP. the hook, a line every half bar     P, then M, then W, then the whole sign on; pink, red and white
    28-31     1:43.5   the hook, hats and clap gone              the sign on the blink, blue: a letter out on every beat; a comet
    32-37     1:58.3   DROP. verse 2 (the second voice)          red and pink: his lines, literally
    38-39     2:20.5   the bass cuts out three times             the power goes three times
    40-47     2:27.8   verse 2, a line a bar                     HAZE: headlights in fog, blue to pink to red, a few small pictures
    48-51     2:57.4   DROP, out of a dead stop. bridge          the drive again; the projector's own tunnel, two bars
    52-55     3:12.1   DROP AND PEAK. the hook                   the sign in the whole rainbow, the only one
    56-59     3:26.9   the hook, hats and clap gone              the credits, in tubes
    60-63     3:41.7   DROP. drums alone, dying away             the title; then W, M and P go out, one at a time; dark

Where the voice is. The .lrc from the web agrees with the spectrogram to about a quarter of a beat wherever the voice is clear:
  - Verse lines start on beats 0 and 2 (up to 0.15 early), their rhyme on beat 1.6 or 3.6; the very first is picked up on bar 3,
    beat 2.55. From bar 40 a line lasts a bar. The two lines of bars 16 and 17 are too far back to measure: the .lrc alone places them.
  - The hook's three words fall 0, 0.45 and 1.1 beats into each half bar (read off bars 28 and 56, where the hats are out), the answer
    at 1.65; its fourth line has its last word at 1.1 too. That is half a second a word, quicker than one frame can follow another, so:
    the first time round a letter joins the sign on its own word of its own line; the second time one frame wires all three in
    as it arrives, each letter finished on its word (`wired`).

The motif is the sign (`sign`). Bare posts, a spark, a third and two thirds and all of the A-Knot (its own first tube), seen from the
road at every size, lit at 24, failing at 28, dead at 38, in the rainbow at 52, and put out at the end in the opposite order.
It revolves, as motel signs do: M and W are the same from behind, and upside down each is the other, so the hook tumbles them too.
What makes it unlike the others: hollow letters bent from one tube, and a roadside at night. Colours: pink (the projector's purple) and
blue, red for heat, white for sparks; never more than three before or after the rainbow (bars 52-55).

What stays off the wall: whatever a line says about substances, sex, violence or a named person. Those lines get beams, or the sign, or
the harmless thing beside it. The three letters are never explained.

Credits: A$AP ROCKY (bar 56), SCHOOLBOY Q (58), PMW (60). Words from the page: a few plain ones (VOCALS), under their pictures, only if
the user's own page is there and has the very word expected. Without it nothing is missing.

Estimates: where a word falls inside a line (a quarter to half a beat).
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

_arc, _all = icons.arc, icons.arrange


# --- pictures of this song's own (strokes in a box of -100..100, y up) ---------------------------------------------

def ragtop(k: int = 0) -> list:
    """A long convertible: 0 roof up, 1 roof on its way back, 2 roof down, 3 roof down and two people in it."""
    k %= 4
    car = [(0, [[-46, -32], [40, -32]]), (0, [[-76, -32], [-97, -28], [-96, 4], [-46, 10], [34, 10], [88, 0], [97, -28], [76, -32]]),
           (1, _arc(-60, -34, 16, 16, 90, 450, 7)), (1, _arc(58, -34, 16, 16, 90, 450, 7)), (0, [[36, 10], [18, 42]])]
    roof = {0: [[18, 42], [-32, 44], [-46, 10]], 1: [[-46, 10], [-66, 50], [-30, 66], [-8, 60]], 2: [[-46, 10], [-52, 20], [-76, 18], [-80, 7]]}[min(k, 2)]
    heads = [(1, _arc(x, 34, 9, 11, 90, 450, 6)) for x in (-24, 2)] if k == 3 else []
    return car + [(1, roof)] + heads


def motor_lodge(k: int = 0) -> list:
    """A low motel: three doors in a row; a different window is lit on each step."""
    out = [(0, [[-96, -46], [-96, 18], [96, 18], [96, -46], [-96, -46]]), (0, [[-96, 18], [-84, 38], [84, 38], [96, 18]])]
    for i, x in enumerate((-84, -22, 40)):
        out.append((0, [[x, -46], [x, -4], [x + 18, -4], [x + 18, -46]]))
        if i != k % 3:
            out.append((1, [[x + 26, 2], [x + 48, 2], [x + 48, -18], [x + 26, -18], [x + 26, 2]]))
    return out


def wired_plug(k: int = 0) -> list:
    """A plug and its socket: 0 apart, 1 pushed home, sparks flying."""
    dx = (0, 40)[k % 2]
    out = [(0, [[34, 46], [84, 46], [84, -46], [34, -46], [34, 46]]),
           (1, [[-44 + dx, 32], [-44 + dx, -32], [-76 + dx, -20], [-76 + dx, 20], [-44 + dx, 32]]),
           (1, [[-76 + dx, 0], [-90, -10], [-98, -44], [-70, -70], [-20, -76]])]
    if k % 2:
        return out + [(2, [[16 + 14 * math.cos(a), 24 * math.sin(a) + s * 52], [16 + 40 * math.cos(a), s * 52 + 40 * math.sin(a)]])
                      for s in (1, -1) for a in (math.radians(s * d) for d in (40, 90, 140))]
    return out + [(1, [[-44, y], [-10, y]]) for y in (15, -15)] + [(0, [[34, y], [52, y]]) for y in (15, -15)]


def country_loaf(k: int = 0) -> list:
    """A loaf of bread; on the second step a slice has been cut."""
    end = 62 if k % 2 else 90
    loaf = [[-88, -40], [-94, 8], [-72, 40], [-20, 50], [end - 40, 48], [end - 8, 30], [end, 0], [end - 6, -40], [-88, -40]]
    out = [(0, loaf)] + [(1, [[x, 40], [x + 16, 10]]) for x in (-64, -32, 0)]
    return out + ([(1, [[76, -44], [70, 0], [78, 34], [90, 34], [98, 0], [94, -44], [76, -44]])] if k % 2 else [(1, [[32, 40], [48, 10]])])


def basset_pup(k: int = 0) -> list:
    """A puppy with ears far too long for it; on the second step they fly up and its tongue is out."""
    ears = ([[-42, 58], [-82, 40], [-92, -30], [-74, -66], [-54, -40], [-50, 10]], [[-42, 58], [-78, 76], [-98, 50], [-88, 28], [-62, 30], [-50, 14]])[k % 2]
    out = [(0, [[-42, 58], [0, 70], [42, 58], [50, 12], [38, -40], [0, -60], [-38, -40], [-50, 12], [-42, 58]])]
    out += [(1, ears), (1, [[-x, y] for x, y in ears]), (1, [[-13, -10], [13, -10], [0, -26], [-13, -10]]), (0, [[-20, 34], [-20, 20]]), (0, [[20, 34], [20, 20]])]
    return out + ([(1, [[-8, -42], [-8, -72], [8, -72], [8, -42]])] if k % 2 else [(0, [[-16, -42], [0, -36], [16, -42]])])


def bucket_hat(k: int = 0) -> list:
    """A bucket hat: 0 straight, 1 tipped over one eye."""
    hat = [(0, [[-48, 6], [-38, 54], [-14, 62], [14, 62], [38, 54], [48, 6]]), (0, [[-48, 6], [-92, -34], [-40, -46], [40, -46], [92, -34], [48, 6]]),
           (1, [[-48, 6], [0, -4], [48, 6]]), (1, [[-70, -22], [0, -32], [70, -22]])]
    return _all(hat, turn=(0, -16)[k % 2])


def tailed_kite(k: int = 0) -> list:
    """A kite, its tail swinging one way and then the other."""
    s = (1, -1)[k % 2]
    kite = [(0, [[0, 96], [46, 40], [0, -30], [-46, 40], [0, 96]]), (1, [[0, 96], [0, -30]]), (1, [[-46, 40], [46, 40]]),
            (0, [[0, -30], [16 * s, -48], [-12 * s, -66], [14 * s, -84], [-6 * s, -98]])]
    return _all(kite + [(1, [[x - 11, y + 7], [x + 11, y - 7], [x + 11, y + 7], [x - 11, y - 7], [x - 11, y + 7]]) for x, y in ((16 * s, -48), (14 * s, -84))],
                turn=-14 * s)


def winged_trainer(k: int = 0) -> list:
    """A trainer with a wing on its heel, beating."""
    up = (1, 0.35)[k % 2]
    shoe = [(0, [[-46, 30], [-12, 34], [4, 8], [52, -4], [90, -18], [94, -40], [-50, -40], [-46, 30]]), (0, [[-50, -40], [-50, -54], [94, -54], [94, -40]]),
            (1, [[0, 16], [16, 24]]), (1, [[14, 6], [28, 16]])]
    return shoe + [(1, [[-46, 6], [-96, 20 + 62 * up], [-78, 14 + 38 * up], [-92, 6 + 30 * up], [-72, 8 + 14 * up], [-82, -6 + 8 * up], [-48, -8]])]


def bungee_spring(k: int = 0) -> list:
    """A weight on a spring: 0 pulled up, 1 all the way down, 2 half way back."""
    low = (22, -58, -18)[k % 3]
    coil = [[(18 if i % 2 else -18) if 0 < i < 9 else 0, 88 + (low + 24 - 88) * i / 9] for i in range(10)]
    return [(0, [[-60, 88], [60, 88]]), (1, coil), (0, _arc(0, low, 24, 24, 90, 450, 10))] + \
           [(1, [[x, low - 34], [x, low - (34, 34, 52)[k % 3]]]) for x in (-14, 14) if k % 3 == 2]


def daisy_bloom(k: int = 0) -> list:
    """A daisy: 0 upright, 1 leaning, a petal on its way down."""
    ring = [[r * math.cos(math.radians(11.25 * i)), 28 + r * math.sin(math.radians(11.25 * i))] for i in range(33) for r in [(26, 58, 70, 58)[i % 4]]]
    out = [(0, ring), (1, _arc(0, 28, 18, 18, 90, 450, 7)), (2, [[0, -40], [6, -70], [0, -98]])]
    return _all(out, turn=12) + [(0, [[62, -50], [84, -62], [74, -80], [56, -68], [62, -50]])] if k % 2 else out + [(2, [[4, -72], [34, -58], [40, -76], [4, -72]])]


def car_fob(k: int = 0) -> list:
    """A car key: 0 alone, 1 pressed, its signal going out."""
    key = [(0, [[-20, 34], [-64, 34], [-84, 14], [-84, -14], [-64, -34], [-20, -34], [-20, 34]]), (0, [[-20, 12], [60, 12], [72, 0], [60, -10], [48, -4], [36, -12], [24, -4], [-20, -10]]),
           (1, _arc(-52, 14, 9, 9, 90, 450, 5)), (1, _arc(-52, -14, 9, 9, 90, 450, 5)), (1, [[-84, 0], [-98, 0]])]
    return key if not k % 2 else _all(key, turn=24) + [(1, _arc(48, 26, r, r, 10, 80, 3)) for r in (18, 34, 50)]


def route_shield(k: int = 0) -> list:
    """A highway shield on its post; it swings."""
    return _all([(0, [[-56, 78], [0, 90], [56, 78], [66, 30], [44, -10], [0, -38], [-44, -10], [-66, 30], [-56, 78]]), (0, [[-58, 48], [58, 48]]),
                 (1, [[-40, -98], [-10, 30]]), (1, [[40, -98], [10, 30]]), (1, [[0, -98], [0, -78]]), (1, [[0, -62], [0, -40]]), (1, [[0, -22], [0, -4]])], turn=(-6, 7)[k % 2])


MINE = {
    "ragtop": icons.Icon(ragtop, 4, {11: 120}, "a convertible, its roof folding back"),
    "motor_lodge": icons.Icon(motor_lodge, 3, {8: 180}, "a motel, its windows taking turns"),
    "wired_plug": icons.Icon(wired_plug, 2, {11: 150}, "a plug pushed home, sparking"),
    "country_loaf": icons.Icon(country_loaf, 2, {8: 180}, "a loaf, then a slice off it"),
    "basset_pup": icons.Icon(basset_pup, 2, {8: 180}, "a puppy whose ears fly up"),
    "bucket_hat": icons.Icon(bucket_hat, 2, {8: 185}, "a bucket hat, tipped"),
    "tailed_kite": icons.Icon(tailed_kite, 2, {10: 145}, "a kite, its tail swinging"),
    "winged_trainer": icons.Icon(winged_trainer, 2, {9: 150}, "a trainer with a beating wing"),
    "bungee_spring": icons.Icon(bungee_spring, 3, {11: 60}, "a weight bouncing on a spring"),
    "daisy_bloom": icons.Icon(daisy_bloom, 2, {6: 150}, "a daisy that loses a petal"),
    "car_fob": icons.Icon(car_fob, 2, {8: 185}, "a car key, pressed"),
    "route_shield": icons.Icon(route_shield, 2, {8: 175}, "a highway shield, swinging"),
}
icons.add(MINE, {"ragtop": (3, {"travel"}), "motor_lodge": (2, {"place"}), "wired_plug": (3, {"playful"}), "country_loaf": (2, {"playful"}),
                 "basset_pup": (2, {"playful"}), "bucket_hat": (2, {"playful"}), "tailed_kite": (2, {"playful"}), "winged_trainer": (3, {"playful"}),
                 "bungee_spring": (3, {"playful"}), "daisy_bloom": (2, {"playful"}), "car_fob": (2, {"travel"}), "route_shield": (2, {"travel"})})


# --- the song's grid ------------------------------------------------------------------------------------------------

TITLE = "PMW (All I Really Need) (feat. ScHoolboy Q)"
ARTIST = "A$AP Rocky, ScHoolboy Q"
AUDIO = "music/pmw-all-i-really-need.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "pmw-all-i-really-need-lyrics.txt"
DURATION = 234.790
BPM = 65.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.138
G = m.Grid(BPM)

SECTIONS = [(0, "night: a bare sign"), (4, "verse 1: wiring it up"), (16, "verse 1: further off"), (20, "bridge: the drive"), (24, "hook: P, M, W"),
            (28, "hook: on the blink"), (32, "verse 2"), (38, "verse 2: power cuts"), (40, "verse 2: headlights in fog"), (48, "bridge: the drive"),
            (52, "hook: RAINBOW"), (56, "hook: the credits"), (60, "lights out")]
DROPS = (4, 24, 32, 48, 52, 60)              # bars whose downbeat lands out of the dark
PEAK, PEAK_END = 52, 56                      # the only bars the rainbow is allowed in
CUTS = ((14, .5), (38, 0), (38, 2), (39, 0))  # where the bass is pulled out: the power goes
HAZE = (40, 48)
HOOK_WORDS = (0, .45, 1.1)                   # where the hook's three words fall: beats into a half bar
POINT_SECONDS = 5 / 20 * .032                # a point is five bytes; twenty go out every 32 ms
BLACKOUT = 1.00                              # seconds of dark before a drop (what a list needs after a blackout, and a tenth)
BUILTINS = {29: ("prog:animation_a:23", 2.2), 49: ("prog:animation_a:46", 2.0)}      # a comet; a tunnel of hexagons: bar -> (look, beat)
OWN_WORDS = ("PMW", "A$AP ROCKY", "SCHOOLBOY Q", "OPEN")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the words: only ever from the user's own page --------------------------------------------------------------------



def _sung() -> list[tuple[int, float]]:
    """(bar, beat) of every line, in the order of the page."""
    half = lambda first, count: [(first + i // 2, 2.0 * (i % 2)) for i in range(count)]
    return ([(3, 2.55), *half(4, 25)[1:24], (16, 0), (16, 3.5), (17, 2.4), (18, 1.8), (18, 3.4), (19, 1.7),
             (19, 3.7), (21, 0), (22, 0), (23, 0), *half(24, 16),
             *half(32, 16), (40, .4), (41, -.45), (42, -.5), (43, 0), (44, -.3), (45, -.6), (46, -.6), (47, -.9),
             (47, 3.4), (49, 0), (50, 0), (51, 0), *half(52, 16)])


SUNG = _sung()
# The only words of the page that may be shown, under the picture on this bar and beat: (line, place in the line, digest).
VOCALS = {
    (12, 1.8): (17, 0, "f88594fcb8a3"),
    (34, 1.7): (55, -1, "02c97447687b"),
    (36, 1.6): (59, -1, "a87b3e348ccb"),
    (37, 1.45): (61, -1, "03b6b3e9163d"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, with the page's line on it, dealt out in order. The page's own "Artist - Title" line is not one."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and " - pmw" in lines[0].lower():
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 2, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
            for i, ((n, beat), text) in enumerate(zip(SUNG, lines + [""] * len(SUNG)))]
    return rows, [f"{len(lines)} lines on the page for {len(rows)} sung"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def key_word(rows: list[Slot], at: tuple[float, float]) -> str | None:
    """The word for the picture on this bar and beat, in capitals, if the page has the very word expected there."""
    if at not in VOCALS:
        return None
    line, place, digest = VOCALS[at]
    words = re.findall(r"[a-z0-9]+", (rows[line - 1].text or "").lower())
    if not -len(words) <= place < len(words) or hashlib.sha256(words[place].encode()).hexdigest()[:12] != digest:
        return None
    return words[place].upper()


# --- the sign -----------------------------------------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
PINK = "purple"                              # the projector's purple is a hot pink on the wall
_M = [[0, 0], [0, 190], [38, 190], [78, 104], [118, 190], [156, 190], [156, 0], [120, 0], [120, 112], [78, 26], [36, 112], [36, 0], [0, 0]]
TUBES = {                                    # each letter bent from one hollow tube, 190 high, from its own left edge
    "P": [[[0, 0], [0, 190], [82, 190], [116, 162], [116, 106], [82, 78], [36, 78], [36, 0], [0, 0]],
          [[36, 112], [36, 156], [72, 156], [82, 146], [82, 122], [72, 112], [36, 112]]],
    "M": [_M],
    "W": [[[156 - x, 190 - y] for x, y in _M]],
}
WIDE = {"P": 116, "M": 156, "W": 156}
LEFT = {"P": -244, "M": -94, "W": 92}        # where each letter hangs in the sign


def tube(letter: str, color: str, scale: float = 1.0, x: float | None = None, y: float = 20) -> list:
    """One letter as a hollow tube of light. x: its centre (its own place in the sign if None)."""
    cx = (LEFT[letter] + WIDE[letter] / 2) * scale
    place = lambda p: [(p[0] - WIDE[letter] / 2) * scale + (cx if x is None else x), (p[1] - 95) * scale + y]
    return art.to_points([[place(p) for p in stroke] for stroke in TUBES[letter]], art.COLORS[color], steps=2)


def line_(points: list, color: str) -> list:
    return art.to_points([points], art.COLORS[color], steps=2)


def box(color: str) -> list:
    return line_([[-270, 150], [270, 150], [304, 116], [304, -76], [270, -110], [-270, -110], [-304, -76], [-304, 116], [-270, 150]], color)


def posts(color: str, foot: float = -330) -> list:
    return line_([[-120, -110], [-120, foot]], color) + line_([[120, -110], [120, foot]], color)


def spark(x: float, y: float, r: float, color: str, turn: float = 0, n: int = 5) -> list:
    return [p for i in range(n) for a in [math.radians(360 / n * i + turn)]
            for p in line_([[x + r * .35 * math.cos(a), y + r * .35 * math.sin(a)], [x + r * math.cos(a), y + r * math.sin(a)]], color)]


def star(color: str, r: float = 72, y: float = 238, turn: float = 0) -> list:
    return line_([[(r if i % 2 == 0 else r * .42) * math.cos(math.radians(90 + turn + 36 * i)),
                   y + (r if i % 2 == 0 else r * .42) * math.sin(math.radians(90 + turn + 36 * i))] for i in range(11)], color)


def arrow_board(color: str, inside: str | None = None) -> list:
    """The board under the sign that points to the door, with a word on it."""
    out = line_([[-190, -160], [110, -160], [110, -126], [206, -200], [110, -274], [110, -240], [-190, -240], [-190, -160]], color)
    return out + (art.shift(m.lettering("OPEN", "Futural", "white", 46, budget=30, width=110), dx=-18, dy=-200) if inside else [])


def bulbs(color: str, k: int = 0) -> list:
    """Every other bulb round the frame; the others on the next step."""
    spots = [(x, y) for y in (178, -138) for x in (-240, -160, -80, 80, 160, 240)]
    return [p for i, (x, y) in enumerate(spots) if (i + (y > 0)) % 2 == k % 2 for p in line_([[x - 13, y], [x + 13, y]], color)]


def sign(letters: str = "PMW", tubes: tuple = (PINK,) * 3, frame: str | None = "blue", extra: tuple = (), k: int = 0, hot: str = "white") -> list:
    """The sign: which letters are lit, in which colours, and what else is wired up ("posts", "star", "board", "open", "bulbs")."""
    out = [p for letter, c in zip("PMW", tubes) if letter in letters for p in tube(letter, c)]
    if frame:
        out += box(frame)
    if "posts" in extra:
        out += posts(frame or "blue")
    if "board" in extra or "open" in extra:
        out += arrow_board(frame or "blue", "OPEN" if "open" in extra else None)
    if "star" in extra:
        out += star(hot, turn=36 * (k % 2))
    if "bulbs" in extra:
        out += bulbs(hot, k)
    return out


def wired(tubes: tuple, frame: str) -> tuple[list, tuple[int, int, int]]:
    """The sign as one frame that is wired up while it arrives (POINT_SECONDS a point). P comes first; a run of cable, laid at the speed
    of the song, takes as long as the wait for the second word; the box, the star, the board and its word take as long as the wait for the
    third. Returns the points and where each letter is finished. The time between letters is filled with real strokes, never blank ones."""
    gaps = [round((b - a) * BEAT / POINT_SECONDS) for a, b in zip(HOOK_WORDS, HOOK_WORDS[1:])]
    p, mid, w = tube("P", tubes[0]), tube("M", tubes[1]), tube("W", tubes[2])
    n = gaps[0] - len(mid) - 1                    # the frame's own header and its last write take the rest
    first = p + line_([[-334 + 214 * i / (n - 2), -262 + 52 * math.sin(i / 3.2)] for i in range(n - 1)], frame)
    second = first + mid
    third = second + box(frame) + star("white") + posts(frame) + arrow_board(frame, "OPEN") + w
    return third, (len(p), len(second), len(third))


# How near the sign is on the road: its size, where its middle is, where its posts end
MILES = ((.10, 46, 38, -22), (.17, 66, 52, -28), (.30, 122, 84, -46), (.46, 176, 122, -80), (.78, 88, 172, -190))


def drive(k: int, near: int, road: str, tubes: str, sky: str) -> list:
    """The view through the windscreen: the road, its dashes one step further on each k, stars, and the sign `near` steps closer."""
    out = line_([[-330, -20], [330, -20]], sky) + line_([[-330, -330], [-24, -20]], road) + line_([[330, -330], [24, -20]], road)
    for i in range(4):
        z = ((i + (k % 3) / 3) / 4) ** 1.8
        z2 = min(1.0, ((i + .45 + (k % 3) / 3) / 4) ** 1.8)
        out += line_([[0, -24 - 306 * z], [0, -24 - 306 * z2]], "white")
    out += [p for x, y in ((-250, 290), (-290, 110), (-210, 190), (-90, 250))[:2 if near == 4 else 4] for p in line_([[x - 9, y], [x + 9, y]], sky)]
    size, x, y, foot = MILES[near]
    small = [p for letter in "PMW" for p in tube(letter, tubes)] if near >= 2 else line_([[-244, -60], [-244, 110], [244, 110], [244, -60], [-244, -60]], tubes)
    return out + art.shift(small + box(tubes) + posts(road, (foot - y) / size), dx=x, dy=y, scale=size)


# --- the score ------------------------------------------------------------------------------------------------------------

NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}
STEADY = {"moon": {6: 160}, "praying": {8: 180}, "bubble": {8: 185}, "wall_clock": {6: 160}, "cash": {8: 185}, "dice": {7: 160, 8: 190},
          "compass": {6: 150}, "tower_blocks": {8: 165}, "speaker": {7: 170}, "sunglasses": {8: 185}, "runner": {9: 170},
          "telephone": {8: 185}, "heart": {8: 170}, "door": {11: 100}, "gamepad": {8: 150},
          "ice_cube": {8: 165}, "arrow": {11: 170}, "sun": {6: 160}, "airliner": {11: 130}, "exclaim": {11: 200}, "repeat": {6: 200}, "lightbulb": {8: 190}, "basketball": {6: 170},
          "kick_drum": {8: 170}, "mirror_ball": {8: 200}, "gold_bar": {8: 155}, "steering_wheel": {6: 140}, "infinity": {11: 150}, "flip_cassette": {8: 185},
          "flying_bills": {10: 160}, "car_front": {11: 110}, "road": {11: 90}, "lit_house": {8: 155}, "sparkle": {6: 190}}


def P(name: str, k: int = 0, colors: tuple = (PINK, "blue"), size: float = 250, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


def tubes_at_the_side(color: str, k: int = 0) -> list:
    """Two upright tubes either side of a picture; on the next step they stand further out."""
    x = (300, 326)[k % 2]
    return m.segs([((-x, -300), (-x, 300)), ((x, -300), (x, 300))], color)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows = rows
        self.missed: list[str] = []
        self.thinned: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
            self.thinned.append(f"{where(at)} beat {beat}: {label} (to {len(points)} points)")
        return self.picture(label, [(at, points)], NO_PULSE(move), text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, size: float = 270, move: dict | None = None, note: str = "",
             side: str | None = None, least: float = 0.8, **how) -> show.Cue | None:
        """One of the pictures; if the page has the word that belongs to this moment (VOCALS), it goes under it."""
        info = icons.ICONS[name]
        move = NO_PULSE(move or STEADY.get(name) or info.motion) or {11: 110}
        said = key_word(self.rows, (n, beat))
        label = note or info.note
        room = min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET)
        if said:
            pts = m.shape_fit(P(name, k, colors, 125, y=165, **how), 50)
            if m.readable(said, "Futural", room - len(pts)):
                letters = m.lettering(said, "Futural", "violet", 170, y=-150, budget=room - len(pts), width=310)
                return self.pic(n, beat, label + ", over the line's word", pts + letters, {11: 170}, text=said, look=f"icon:{name}")
        pts = P(name, k, colors, size, **how)
        turning = any(move.get(i, 0) >= 128 for i in (6, 7, 8, 9, 10))       # these would carry the tubes round with the picture
        if side and not turning and len(pts) + 4 <= room:
            pts = pts + tubes_at_the_side(side, k)
        return self.pic(n, beat, label, pts, move, least=least, look=f"icon:{name}")

    def sign(self, n: float, beat: float, label: str, points: list, move: dict | None = None, text: str | None = None, **tags) -> show.Cue | None:
        return self.pic(n, beat, f"THE SIGN: {label}", points, move or {11: 110}, text=text, look="sign", **tags)

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 6) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn, k = m.PATTERNS[name], k % 4
        specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "strobe":
            specs = m.strobe(specs)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        note = f"beams in every colour: {name}" if wrap == "rainbow" else f"{a} and {b} beams: {name}"
        return self.specs(n, beat, note, specs[:steps], beats * min(1, steps / len(specs)) if len(specs) > 6 else beats, look=f"beam:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at - 1e-6:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def lib(self, n: float, beat: float, name: str, colors: tuple, beats: float = 4, move: dict | None = None) -> show.Cue | None:
        """A drawn look from the shared library, thinned to the room there is."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        motion_ = NO_PULSE(move or step.motion or {}) or {8: 150}
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[name.split(":")[0]]
        points = m.hard_fit(step.points, min(self.room(bar(n, beat)), 158)) if name.startswith("logo:") else step.points
        return self.pic(n, beat, f"{note}: {name.split(':')[1].replace('_', ' ')}", points, motion_, look=name)

    def builtin(self, n: int, color: int, label: str, **channels) -> None:
        """One of the projector's own animations, in one colour, until the next cue."""
        name, beat = BUILTINS[n]
        _, group, picture = name.split(":")
        self.specs(n, beat, label, [], raw=[Scene(group, int(picture), 25.5, {"color": color, **channels})], look=name)

    def hit(self, n: int, steps: list, label: str, beats: float = 1) -> None:
        """The dark, then a bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, steps, beats, look="hit")

    def cut(self, n: int, beat: float) -> None:
        self.dark(bar(n, beat), "the bass is pulled out: the power goes")


V1 = (PINK, "blue")
V1B = ("blue", PINK)
HOT = ("red", PINK)
HOTB = (PINK, "red")
COOL = ("blue", "cyan")


def _night(s: Score) -> None:
    """Bars 0-3: hats, a clap and a pad. One searchlight in the haze; a bare sign on its posts; somebody finds the cable: it sparks on the clap."""
    s.dark(-0.9, "dark")
    s.lib(0, 0, "reel:single_beam", ("blue",), move={6: 150, 11: 60})
    s.lib(0, 2, "haze:searchlights", COOL)
    s.sign(1, 0, "dark: a frame on two posts, nobody home", box("blue") + posts("blue"), {11: 90})
    s.sign(1, 1.95, "two loose wires", box("blue") + posts("blue") + line_([[-60, 60], [-30, 10], [-52, -30]], "white") + line_([[60, 60], [34, 14], [50, -24]], "white"), {11: 150})
    s.sign(1, 3, "they touch, on the clap", box("blue") + spark(0, 20, 130, "white", 18, 7), {11: 200})
    s.lib(2, 0.4, "haze:light_sheet_sweep", ("blue", PINK))
    s.icon(2, 1.6, "wired_plug", 0, ("blue", PINK, "white"), 290, note="a plug and a socket")
    s.icon(2, 3, "wired_plug", 1, ("blue", PINK, "white"), 300, {11: 210}, note="pushed home, sparks on the clap")
    s.beam(3, 0.2, "beam", "blue", PINK, 1)
    s.sign(3, 1.2, "one letter tries to light", box("blue") + posts("blue") + tube("P", "white"), {11: 220})
    s.dark(bar(4) - BLACKOUT, "dark before bar 4")


def _verse_1(s: Score) -> None:
    """Bars 4-19. Beams on the bar line, pictures on the claps, two lines a bar."""
    s.specs(4, 0, "THE BASS: a pink star, spinning, the instant it lands", [m.spec(m.STAR12, color=m.VIOLET, rotate=225, zoom=205),
                                                                             m.spec(m.STAR8, color=m.WHITE, rotate=235, zoom=215)], 1, look="hit")
    s.icon(4, 1, "moon", 1, ("white", "blue"), 270, note="line 1: a moon")
    s.icon(4, 2, "motor_lodge", 0, V1, 300, note="line 2: the motel", side=None)
    s.icon(4, 2.95, "motor_lodge", 1, V1, 310, {8: 160}, note="line 2: another window lights")
    s.beam(5, 0.15, "fan_scan", PINK, "blue", 0, 1.5)
    s.icon(5, 1.05, "lit_house", 1, V1, 270, note="line 3: a light left on", side="blue")
    s.icon(5, 2, "sparkle", 0, ("white",), 320, note="line 4: a star to wish on")
    s.icon(5, 2.9, "praying", 1, V1, 290, note="line 4: hands together", side="blue")
    s.beam(6, 0.1, "scissor", "blue", PINK, 0, 1.5)
    s.icon(6, 1, "bubble", 1, V1, 290, note="line 5: two speech bubbles")
    s.icon(6, 1.95, "bubble", 2, V1B, 300, {8: 170}, note="line 5: one talks over the other")
    s.beam(6, 3.15, "ladder", PINK, "blue", 1, 1.5, "twist")
    s.icon(7, 0.6, "wall_clock", 0, V1, 280, note="line 7: a clock")
    s.icon(7, 1.55, "wall_clock", 2, V1B, 290, {6: 170}, note="line 7: gone midnight")
    s.pic(7, 2.9, "the A-Knot, its first third wired in", brand.knot_partial(.36), {8: 185}, look="logo:partial 1")
    s.beam(8, 0.1, "iris", PINK, "white", 0, 2)
    s.icon(8, 1, "sparkle", 1, ("white",), 330, {6: 200}, note="line 9: a sparkle")
    s.beam(8, 2.2, "cross_click", "blue", "white", 1, 1.2)
    s.icon(8, 3.5, "ice_cube", 1, ("white", "blue"), 290, note="line 10: a block of ice")
    s.beam(9, 0.7, "weave", PINK, "blue", 0, 1.2)
    s.icon(9, 1.6, "cash", 1, V1, 280, note="line 11: a fan of banknotes", side="blue")
    s.icon(9, 3.3, "dice", 0, V1B, 230, note="line 12: two dice, tumbling")
    s.icon(10, 0.35, "ragtop", 0, V1, 320, note="line 13: a car, its roof up")
    s.icon(10, 1.15, "ragtop", 1, V1, 320, {11: 60}, note="line 13: the roof lifts", least=.6)
    s.icon(10, 2, "ragtop", 2, V1, 320, {9: 145}, note="line 13: all the way back, and off it goes", least=.75)
    s.icon(10, 3, "flip_cassette", 1, V1B, 300, note="line 14: a cassette")
    s.beam(11, 0.2, "rails", "blue", PINK, 0, 1.5)
    s.icon(11, 1.15, "compass", 2, V1, 280, {11: 130}, note="line 15: a compass, pointing west", side="blue")
    s.icon(11, 2.1, "arrow", 1, (PINK,), 310, {11: 180}, note="line 15: that way", mirror=True)
    s.pic(11, 3.15, "the A-Knot, two thirds of it wired in", brand.knot_partial(.68), {8: 185}, look="logo:partial 2", least=.6)
    s.beam(12, 0.35, "gate_rush", PINK, "blue", 0, 1.5)
    s.icon(12, 1.8, "tower_blocks", 0, V1B, 300, note="line 17: a city block")
    s.sign(12, 3.2, "one letter holds", sign("P", frame="blue"), {11: 120})
    s.beam(13, 0.4, "pinwheel", "blue", "white", 1, 2)
    s.icon(13, 1.4, "ragtop", 0, ("white", "blue"), 330, {9: 145}, note="line 19: the car again, white, with its top up")
    s.beam(13, 2.6, "scissor", "white", "blue", 1, 1.5, "flip")
    s.icon(13, 3.55, "sunglasses", 1, V1, 290, note="line 20: a pair of shades")
    s.cut(14, .5)
    s.beam(14, 1.7, "star_strobe", "white", PINK, 1, 2)
    s.icon(14, 2.75, "mirror_ball", 0, V1, 280, note="line 22: a mirror ball", least=.7)
    s.icon(14, 3.75, "mirror_ball", 2, V1B, 290, {8: 175}, note="line 22: it turns", least=.7)
    s.icon(15, 0.7, "speaker", 2, HOTB, 300, note="line 23: a loudspeaker")
    s.icon(15, 1.6, "speaker", 3, HOTB, 330, {7: 200}, note="line 23: louder")
    s.lib(15, 2.95, "logo:knot_hexagon", ("white", PINK), move={8: 160})
    s.beam(16, 0.15, "liquid", PINK, "blue", 1)
    s.icon(16, 1.3, "sunglasses", 0, ("white", "blue"), 300, note="line 25: shades")
    s.icon(16, 2.4, "runner", 0, V1, 280, note="line 25: a runner")
    s.icon(16, 3.3, "runner", 1, V1B, 280, note="line 25: the other stride")
    s.lib(17, 0.5, "geo:waves_flow", V1B)
    s.icon(17, 1.6, "telephone", 0, V1, 280, note="line 26: a telephone")
    s.icon(17, 2.5, "telephone", 2, V1, 290, {8: 195}, note="line 26: it rings")
    s.icon(17, 3.45, "heart", 1, HOT, 290, note="line 27: a heart")
    s.icon(18, 0.4, "heart", 0, HOTB, 240, {11: 190}, note="line 27: it beats")
    s.icon(18, 1.3, "cash", 0, V1, 280, note="line 27: a banknote")
    s.icon(18, 2.25, "gold_bar", 1, ("white", PINK), 280, note="line 28: a stack")
    s.beam(18, 3.45, "ladder", PINK, "blue", 0, 1.2, "twist")
    s.icon(19, 0.35, "repeat", 0, V1, 280, note="line 29: back round")
    s.icon(19, 1.2, "repeat", 2, V1B, 290, {6: 215}, note="line 29: and round again")
    s.icon(19, 2.1, "door", 0, V1, 280, note="line 30: a motel door")
    s.icon(19, 2.95, "door", 2, V1, 290, note="line 30: it opens")


def _bridge_1(s: Score) -> None:
    """Bars 20-23: a voice a long way back. Two people in the car with its top down; then the road, and the sign on the horizon, nearer each
    time. No drums on the wall: beams in the haze, and the dashes going under."""
    s.icon(20, 0.1, "ragtop", 3, V1, 330, {11: 120}, note="bridge, line 1: two of them, top down", least=.75)
    s.lib(20, 1.6, "haze:fan_swing", V1B)
    s.icon(20, 3, "steering_wheel", 1, V1, 290, {6: 150}, note="bridge, line 1: hands on the wheel")
    s.beam(21, 0.2, "beam", "blue", PINK, 2)
    for i, (n, beat) in enumerate(((21, 1.4), (22, 0), (22, 1.5), (23, 0.1), (23, 1.75))):
        s.sign(n, beat, f"seen from the road, {('a dot on the horizon', 'nearer', 'nearer: three letters', 'nearer still', 'filling the windscreen')[i]}",
               drive(i, i, "blue", PINK, "blue"), {11: (90, 100, 110, 125, 145)[i]}, step=i)
        if i == 2:
            s.beam(22, 2.75, "liquid", "blue", PINK, 0)
    s.dark(bar(24) - BLACKOUT, "dark before bar 24")


def _hook_1(s: Score) -> None:
    """Bars 24-27. Three words a half bar, a letter for each. First time round: P on the first word, M joins it on the second line's second,
    W on the third line's third, and on the fourth line's last word the whole thing is on. Second time: wired in one go, on the words."""
    hot = (PINK, "red", PINK)
    word = lambda half, w: 2 * half + HOOK_WORDS[w]
    rays = lambda c, n=8: m.rays_round(n, c, 250, 335)
    s.sign(24, 0, "P, as big as the wall, out of the dark, on its own word", tube("P", PINK, 2.3, 0, 0) + rays("white", 10), {8: 190}, letters="P")
    s.beam(24, 1.25, "star_strobe", "white", PINK, 1, 1.2, "twist")
    s.sign(24, word(1, 1), "M joins it on its word", tube("P", PINK, 1.45, -165, 0) + tube("M", "red", 1.45, 130, 0) + rays("white", 5), {7: 180}, letters="PM")
    s.beam(24, 3.65, "cross_click", PINK, "red", 0, 1, "twist")
    s.sign(25, word(0, 2), "W, on its word: three letters", [p for l, c in zip("PMW", hot) for p in tube(l, c, 1.12)] + m.sheets((-250, 250), "white"),
           {8: 205, 11: 200}, letters="PMW", text="PMW")
    s.sign(25, word(1, 2), "ON: the box, the board, and a word on it", sign("PMW", hot, PINK, ("open", "posts")), {8: 215, 11: 180}, letters="PMW", text="PMW")
    points, _ = wired(hot, PINK)
    s.sign(26, word(0, 2), "wired in one go, a letter on each word", points, {8: 185}, letters="PMW", wiring=True, text="PMW")
    s.beam(26, 2.3, "star_chase", "red", PINK, 1, 1, "twist")
    s.pic(26, 3.35, "three letters tumbling: upside down an M is a W", tube("P", "red", 1.25, -205) + tube("M", PINK, 1.25, 0) + tube("W", "red", 1.25, 215), {7: 225, 11: 180}, look="sign", letters="PMW")
    s.beam(27, 0.55, "lattice", "white", PINK, 0, 1.2, "flip")
    s.lib(27, 1.75, "logo:knot_halo", ("white", PINK), move={6: 170})
    s.sign(27, 3.15, "all of it on, bulbs and star", sign("PMW", hot, PINK, ("board", "star", "bulbs")), {8: 210}, letters="PMW", text="PMW")


# Which letters are alight on each beat of the lights-down hook
BLINK = ("PW", "M", "PMW", "W", "PM", "P")


def _blink(s: Score) -> None:
    """Bars 28-31: the hats and the clap go, and so does the sign: a letter out on every beat, blue. Then a comet over the car park."""
    beats = [(28, .15), (28, 1.1), (28, 2.1), (28, 3.1), (29, .1), (29, 1.1)]
    for i, ((n, beat), letters) in enumerate(zip(beats, BLINK)):
        c = (PINK, "blue", "blue") if i % 3 == 2 else ("blue",) * 3
        s.sign(n, beat, f"on the blink: {len(letters)} of 3 alight", sign(letters, c, "blue" if len(letters) < 3 else None), {11: (150, 215, 120)[i % 3]}, letters=letters)
    s.builtin(29, m.VIOLET, "the projector's own comet, over the roof")


def _verse_2(s: Score) -> None:
    """Bars 32-39: the second voice, line by line. Red and pink. Where the bass is pulled out the power goes."""
    r, q = HOT, HOTB
    s.hit(32, [m.spec(m.WEDGES, color=m.WHITE, rotate=232, zoom=200), m.spec(m.PINWHEEL, color=m.RED, rotate=245, zoom=210)], "VERSE 2: white blades, then red")
    s.icon(32, 1, "country_loaf", 0, q, 290, note="line 1: a loaf")
    s.icon(32, 1.95, "country_loaf", 1, q, 290, {8: 165}, note="line 1: a slice of it")
    s.icon(32, 3, "basset_pup", 0, ("white", PINK), 290, note="line 2: a puppy")
    s.icon(32, 3.9, "basset_pup", 1, ("white", PINK), 300, {8: 160}, note="line 2: its ears fly up", least=.7)
    s.beam(33, 1.1, "fan_scan", "red", PINK, 1, 1.2)
    s.icon(33, 2.2, "sun", 1, r, 290, note="line 4: a hot sun")
    s.icon(33, 3.2, "bucket_hat", 1, q, 290, note="line 4: a bucket hat", side="red")
    s.pic(34, 0.4, "line 5: stop: two bars", m.segs([((x, -190), (x, 190)) for x in (-110, -60, 60, 110)], "white") +
          m.segs([((a, y), (b, y)) for a, b in ((-110, -60), (60, 110)) for y in (-190, 190)], "white"), {11: 60}, look="pause")
    s.icon(34, 1.7, "lightbulb", 1, q, 290, note="line 5: an idea", least=.7)
    s.pic(34, 2.65, "line 6: one beam", m.segs([((-330, 0), (330, 0))], PINK), {6: 200}, look="haze:one")
    s.pic(34, 3.6, "line 6: two", m.segs([((-330, 0), (330, 0))], PINK) + m.segs([((0, -330), (0, 330))], "red"), {6: 215}, look="haze:two")
    s.beam(35, 0.8, "pinwheel", "red", "white", 0, 2)
    s.lib(35, 1.75, "logo:knot_diamond", ("white", "red"), move={8: 165})
    s.icon(35, 2.65, "gamepad", 1, q, 290, note="line 8: a game")
    s.icon(35, 3.45, "arrow", 1, ("red",), 330, {9: 165}, note="line 8: to the right")
    s.icon(36, 0.3, "moon", 0, ("blue", "white"), 290, note="line 9: a moon", side=None)
    s.icon(36, 1.6, "sun", 0, ("white", "red"), 310, {6: 175}, note="line 9: and it is day")
    s.icon(36, 2.65, "tailed_kite", 0, q, 300, note="line 10: a kite")
    s.icon(36, 3.55, "winged_trainer", 0, r, 290, note="line 10: a trainer with a wing", least=.7)
    s.icon(37, 0.5, "cash", 1, q, 290, note="line 11: banknotes", side="red")
    s.icon(37, 1.45, "airliner", 0, ("white", "red"), 320, note="line 11: a plane, taxiing")
    s.icon(37, 2.4, "airliner", 1, ("white", "red"), 330, {9: 155}, note="line 12: and away", side="red")
    s.cut(38, 0)
    s.sign(38, .75, "half dead", sign("W", ("blue",) * 3, None), {11: 225}, letters="W")
    s.icon(38, 1.45, "exclaim", 1, ("white", "red"), 320, note="line 13: an exclamation mark")
    s.cut(38, 2)
    s.icon(38, 2.8, "road", 1, ("blue", "white"), 320, note="line 14: a road")
    s.icon(38, 3.42, "arrow", 0, ("white",), 320, note="line 14: how far", turn=90)
    s.cut(39, 0)
    s.icon(39, .75, "repeat", 1, r, 290, {6: 200}, note="line 15: again")
    s.icon(39, 1.55, "repeat", 3, q, 300, {6: 225}, note="line 15: and again")
    s.icon(39, 2.45, "telephone", 1, q, 290, {8: 185}, note="line 16: a telephone")
    s.icon(39, 3.3, "bubble", 0, r, 290, {8: 185}, note="line 16: a speech bubble, turning")


def _fog(s: Score) -> None:
    """Bars 40-47: eight bars of beams in the haze: headlights, fog, a tunnel, a helix; blue, then pink, then red. A line a bar now, and a
    small picture where one names something that can be drawn. The bass and drums stop dead on beat 3 of bar 47, and so does this."""
    a, b, c = COOL, V1B, HOT
    s.lib(40, 0.4, "haze:searchlights", a, move={8: 175})
    s.lib(40, 2, "haze:ceiling_and_floor", a, move={10: 150})
    s.lib(41, 0, "haze:sunburst_breathe", a, move={6: 165})
    s.icon(41, 1.6, "bungee_spring", 0, ("blue", "white"), 300, note="line 18: a weight on a spring", least=.7)
    s.icon(41, 2.5, "bungee_spring", 1, ("blue", "white"), 300, {11: 100}, note="line 18: down it goes", least=.7)
    s.icon(41, 3.4, "bungee_spring", 2, ("blue", "white"), 300, {11: 160}, note="line 18: and back", least=.7)
    s.icon(42, 0.6, "daisy_bloom", 0, ("white", PINK, "blue"), 300, note="line 19: a daisy", least=.65)
    s.lib(42, 1.9, "haze:scissor_planes", b)
    s.icon(42, 3, "route_shield", 0, b, 290, note="line 19: a road sign", least=.75)
    s.lib(43, 0.3, "haze:laser_harp", b, move={8: 150, 11: 110})
    s.lib(43, 1.6, "haze:liquid_sky", b, move={6: 145})
    s.icon(43, 2.8, "car_fob", 1, ("white", PINK), 290, note="line 20: a car key", least=.7)
    s.lib(44, 0, "haze:three_planes", b, move={6: 165})
    s.lib(44, 1.4, "haze:rolling_swell", V1)
    s.lib(44, 2.8, "haze:double_helix", V1)
    s.icon(45, 0.3, "basketball", 1, V1, 270, note="line 22: a basketball", least=.75)
    s.lib(45, 1.5, "haze:corkscrew", HOTB)
    s.lib(45, 2.8, "haze:breathing_cone", HOTB)
    s.lib(46, 0.1, "haze:gateway", HOTB, move={8: 160})
    s.lib(46, 1.4, "haze:harp_sweep", c)
    s.lib(46, 2.7, "haze:triangle_corridor", c, move={6: 165})
    s.lib(47, 0, "haze:helix_storm", c)
    s.icon(47, 1.2, "kick_drum", 1, HOT, 290, note="line 24: a drum", least=.75)
    s.icon(47, 2.2, "kick_drum", 3, HOT, 300, {11: 220}, note="line 24: hit again", least=.75)


def _bridge_2(s: Score) -> None:
    """Bars 48-51: out of a dead stop. The drive again, shorter: the two of them, the road, then two bars of the
    projector's own tunnel, straight into the peak."""
    s.hit(48, [m.spec(m.PETALS, "arcs", color=m.VIOLET, rotate=220, zoom=195), m.spec(m.IRIS, "arcs", color=m.WHITE, rotate=235, zoom=180)], "OUT OF A DEAD STOP: a pink flower opens")
    s.icon(48, 1.2, "ragtop", 3, ("white", PINK), 330, {9: 145}, note="bridge, line 1: the two of them, driving off", least=.75)
    s.beam(48, 2.4, "pinwheel", PINK, "white", 0, 1.2)
    s.sign(49, 0, "seen from the road again", drive(1, 1, "blue", PINK, "blue"), {11: 170}, step=1)
    s.builtin(49, m.BLUE, "the projector's own tunnel of hexagons, until the dark")


def _rainbow(s: Score) -> None:
    """Bars 52-55: the hook, and every colour at once, the only time. The letters again, quicker: all three from the first word."""
    word = lambda half, w: 2 * half + HOOK_WORDS[w]
    s.hit(52, [m.spec(m.STAR12, color=c, flow=225, rotate=r, zoom=215) for c, r in ((m.OWN, 235), (m.OWN, 160))], "THE RAINBOW: a star in every colour, the instant the kick lands", 1)
    s.sign(52, word(0, 2) + .15, "three letters, three colours, rays behind", tube("P", "red", 1.15) + tube("M", "yellow", 1.15) + tube("W", "green", 1.15) +
           m.rays_round(6, "cyan", 285, 335) + m.sheets((-200, 235), "purple"), {8: 165}, letters="PMW", text="PMW")
    s.beam(52, 2.45, "tunnel", PINK, "blue", 0, 1.2, "rainbow")
    s.pic(52, 3.5, "thirty beams, every colour, spinning", m.radial(30, SIX, 335), {6: 230}, look="star")
    s.beam(53, 0.75, "burst", PINK, "blue", 1, 1.6, steps=8)
    s.sign(53, 1.7, "the letters turn like coins, a colour each", tube("P", "cyan", 1.3, -210) + tube("M", "purple", 1.3, 0) + tube("W", "yellow", 1.3, 220), {8: 185}, letters="PMW")
    s.sign(53, word(1, 2), "ON, every tube a colour", sign("PMW", ("red", "yellow", "cyan"), "purple", ("open", "star"), hot="green"), {8: 185}, letters="PMW", text="PMW")
    points, _ = wired(("red", "green", "yellow"), "blue")
    s.sign(54, word(0, 2), "wired in one go, in colour", recolour(points), {8: 195}, letters="PMW", wiring=True, text="PMW")
    s.beam(54, 2.7, "star_chase", PINK, "blue", 1, 1.2, "rainbow", 8)
    s.pic(54, 3.75, "the A-Knot in every colour", m.hard_fit(brand.knot_rainbow(), 60), {8: 185}, look="logo:knot_rainbow", least=.6)
    s.beam(55, 0.95, "gate_rush", PINK, "blue", 1, 1.2, "rainbow")
    s.pic(55, 1.8, "fans from all four corners, every beam its own colour", art.combine(m.corner_fans(3, SIX[:3]), m.corner_fans(3, SIX[3:], .5, bottom=False)), {7: 200}, look="haze:fans")
    s.sign(55, 3.15, "all of it, bulbs running", sign("PMW", ("yellow", "red", "green"), "blue", ("board", "star", "bulbs", "posts"), 1, "cyan"), {7: 160}, letters="PMW", text="PMW")


def recolour(points: list) -> list:
    """The sign's plain strokes in turning colours: every stroke the next of the six."""
    out, i = [], -1
    for x, y, c, last in points:
        i += c == 0
        out.append([x, y, art.COLORS[SIX[i % 6]] if c else 0, last])
    return out


def credit(lines: tuple[str, str], schemes: tuple[str, str], frame: str) -> list:
    """A credit in tubes: two lines, a box round them, a board's worth of light under."""
    top = m.lettering(lines[0], "Futural", schemes[0], 110, y=88, budget=66, width=262)
    low = m.lettering(lines[1], "Futural", schemes[1], 110, y=-82, budget=60, width=262)
    ring = line_([[-280, 200], [280, 200], [320, 160], [320, -160], [280, -200], [-280, -200], [-320, -160], [-320, 160], [-280, 200]], frame)
    return top + low + ring


def _credits(s: Score) -> None:
    """Bars 56-59: the hats and clap gone again. Who it is by, two bars each, the tubes changing colour half way."""
    s.beam(56, 0.25, "liquid", PINK, "blue", 0)
    first, second = ("A$AP", "ROCKY"), ("SCHOOLBOY", "Q")
    for n, lines, looks in ((56, first, ((("violet", "white"), "blue"), (("white", "violet"), "purple"))),
                            (58, second, ((("violet", "white"), "blue"), (("white", "violet"), "purple")))):
        for i, (schemes, frame) in enumerate(looks):
            s.pic(n + i, 1.9 if i == 0 else 1.6, f"credit: {' '.join(lines)}" + ("" if i == 0 else ", the colours change places"),
                  credit(lines, schemes, frame), {11: (70, 95)[i]}, text=" ".join(lines), look="credit")
    s.dark(bar(60) - BLACKOUT, "dark before bar 60")


def _lights_out(s: Score) -> None:
    """Bars 60-62: the drums come back with nobody over them, and die away. The title; then its letters go out in the opposite order."""
    s.specs(60, 0, "THE DRUMS, ALONE: a white star, one spin", [m.spec(m.STAR8, color=m.WHITE, rotate=225, zoom=200), m.spec(m.STAR12, color=m.VIOLET, rotate=235, zoom=200)], 1, look="hit")
    lit = (PINK, "white", PINK)
    s.sign(60, 1.55, "the title, everything on", sign("PMW", lit, "blue", ("open", "star", "posts")), {11: 110}, letters="PMW", text="PMW")
    s.sign(60, 3.1, "the star goes", sign("PMW", lit, "blue", ("board", "posts")), {11: 100}, letters="PMW", text="PMW")
    s.sign(61, 0.5, "W goes out", sign("PM", lit, "blue", ("posts",)), {11: 120}, letters="PM")
    s.sign(61, 1.7, "M goes out", sign("P", lit, "blue", ("posts",)), {11: 150}, letters="P")
    s.sign(61, 3, "P goes out", box("blue") + posts("blue"), {11: 90}, letters="")
    s.pic(62, 0.5, "one spark left on the cable", spark(-200, -40, 70, "white", 20, 5) + line_([[-304, -80], [-250, -60], [-215, -45]], "blue"), {11: 200}, look="spark")
    s.dark(bar(62, 2.5), "end")


SCORE = (_night, _verse_1, _bridge_1, _hook_1, _blink, _verse_2, _fog, _bridge_2, _rainbow, _credits, _lights_out)


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--slots" in sys.argv:
        print(slot_report())
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
