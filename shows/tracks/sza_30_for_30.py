"""30 For 30 - SZA with Kendrick Lamar. An old sports broadcast, and one player who does not miss.

The file: 278.277 s decoded (the row says 278.277).

Grid, measured on this file: 70.000 BPM; bar n starts at 1.135 + 3.42857 n seconds.
  - The snare and its hat fall on beats 2 and 4 of every bar with drums, 7-13 ms early on this grid in every section from bar 16 to
    bar 79: no drift. The kick is on beat 1 and the bass changes there.
  - tools.beatgrid also says 70 BPM, but puts beat one half a beat early (0.708 s): on that grid every snare is on an "and".
  - Sub-bass energy per half bar gives the form. It comes in at bar 16, stops for the whole of 24 and 48, for all but the
    first kick of 44, and for the second half of 20 and 68; it is out at 34-35 and 58-59 and 74-75; it dies on bar 80.
  - The backing is a loop of four bars. Taking its median away leaves the voice. The first half of the hook comes back almost exactly
    (bars 8, 36, 60: correlation 0.75-0.90) and so does the second (16 and 68: 0.93).

    bars     time     what plays                              what is on the wall
    0-7      0:01     a plucked loop, a voice talking         the set warms up: blue and white, pictures on a television
    8-15     0:29     hook, first half, keys only             HAZE: the floodlights come on, a bank to a line, amber
    16-19    0:56     DROP. hook, second half                 amber: a shot goes in every time the line comes round: 5, 10, 15
    20-23    1:10     the calls (drums drop out in 20)        a feed of messages rolling up between the pictures
    24-35    1:23     verse 1 (no drums in 24: card, DROP 25) ROUND 1, teal, between the ropes; filtered from 32: the beach
    36-43    2:05     DROP. hook, first half, drums           amber and teal: every line its picture; the count says 20
    44-59    2:32     verse 2 (DROPS at 45 and 49)            ROUND 2, the red corner; blue and white for the breakdown at 58
    60-67    3:27     DROP. hook, first half                  hot amber: the same lines, other pictures; 25
    68-71    3:54     hook, second half: PEAK                 the rainbow, the only one: 27, 28, 29, and the title: thirty
    72-75    4:09     the calls, filtered, then no drums      the action replay: slow motion, each step leaving its ghosts, teal
    76-79    4:22     DROP. the calls, drums                  amber: the last pictures and the credits
    80       4:35     everything stops                        the title; the set is switched off: a line, a dot, dark

The motif is the shot. Eight times on a line of the hook, in all three hooks with drums, the ball drops through
the net and the count on the board goes up; it reaches thirty on the line the song is named for, in the rainbow. Between them:
a round of boxing for each verse, and for every quiet part the broadcast itself (the set, the feed, the replay).

Where the voice is (SUNG): steps in the 250-3800 Hz residual, checked against the .lrc line by line. The .lrc is 0.09 s early at the
median, mostly within 0.35 s, and about 0.5 s off at worst (1.9 s for the first line of the first hook); where they differ the audio wins.
Inside a line a word is an estimate, good to about a quarter of a beat. The talking in the intro is the least certain.

Colour: blue and white for the set; amber and white for the court; teal for round 1; red and white for round 2; the rainbow at 68-71
only; amber to go home. Never more than three colours at once outside the peak.

Words: ours are the title, the credits, two round cards, LIVE and REPLAY. Up to eleven single words come from the user's own page,
by line and place, and only if they match a digest (VOCALS). Without the page every one of those pictures stands alone.
Lines that swear, or go for somebody, get the referee, a picture or beams. The board, the set and the player belong to nobody.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from functools import partial
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "30 For 30 (with Kendrick Lamar)"
ARTIST = "SZA, Kendrick Lamar"
AUDIO = "music/sza-30-for-30.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "sza-30-for-30-lyrics.txt"
DURATION = 278.277
BPM = 70.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.135
G = m.Grid(BPM)

SECTIONS = [(-1, "the set warms up"), (8, "hook: floodlights in the haze"), (16, "hook: the count starts"), (20, "the calls"), (24, "round 1"),
            (32, "round 1: filtered"), (36, "hook 2"), (44, "round 2"), (58, "round 2: breakdown"), (60, "hook 3"), (68, "hook 3: RAINBOW"),
            (72, "action replay"), (76, "the calls: credits"), (80, "switched off")]
DROPS = (16, 25, 36, 45, 49, 60, 68, 76)          # bars the drums come (back) in on, each out of the dark
PEAK, PEAK_END = 68, 72                           # the only bars the rainbow is allowed in
BLACKOUT = 0.98                                   # seconds of dark before a drop (what a list needs after a blackout, and a tenth)
BUILTINS = {1: "prog:animation_a:1", 32.925: "prog:animation_a:35"}       # a turning world opens the programme; a beach
HAZE_DROPS = tuple(n for r in [random.Random("sza-30-for-30")] for n in DROPS if r.random() < 1 / 3)
OWN_WORDS = ("30 FOR 30", "SZA", "KENDRICK LAMAR", "ROUND 1", "ROUND 2", "LIVE", "REPLAY")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the words: only ever from the user's own page ------------------------------------------------------------------

# (bar, beat) of every line, in the order of the page, measured (see the docstring).
HOOK_A = ((0, .13), (0, 1.97), (1, 0), (1, 1.85), (2, .22), (3, .46), (4, .51), (5, 1.02), (6, 3.25), (7, 1.74))
HOOK_B = ((0, .1), (0, 1.96), (0, 3.52), (1, 1.96), (2, .15), (2, 1.95), (2, 3.71), (3, 1.92))
CALLS = ((0, .5), (0, 1.7), (1, .53), (1, 1.7), (2, .5), (2, 1.75), (3, .52))


def _sung() -> list[tuple[int, float]]:
    at = lambda first, group: [(first + n, beat) for n, beat in group]
    verse_1 = [(24, .73), (25, .47), (26, .47), (26, 3.93), (28, 2.25), (29, 1.2), (30, 1.2), (31, 1.24), (32, .77), (32, 2.42), (32, 3.7),
               (33, 1.95), (34, 0), (34, 1.75), (34, 3.45), (35, .97)]
    verse_2 = [(44, 1.96), (44, 3.72), (45, 3.73), (46, 3.73), (48, .48), (48, 3.78), (49, 3.79), (50, 3.81), (51, 3.94), (52, 3.69), (53, 3.7),
               (54, 3.98), (56, .16), (56, 3.98), (57, 2.17), (58, .01), (59, .02)]
    intro = [(2, 3.6), (4, 1.0), (5, .4), (5, 3.9), (6, 3.39)]
    return (intro + at(8, HOOK_A) + at(16, HOOK_B) + at(20, CALLS) + verse_1 + at(36, HOOK_A) + verse_2
            + at(60, HOOK_A) + at(68, HOOK_B) + at(72, CALLS) + at(76, CALLS[:6]) + [(79, .52)])


SUNG = _sung()
# The only words of the page that may be shown, with the picture on this bar and beat: (line, place in the line, digest).
VOCALS: dict[tuple[float, float], tuple[int, int, str]] = {
    (27, 1.9): (34, 10, "e0f167bc84b8"), (35, 1.0): (46, -1, "4b3d4a0dd732"), (37, 0.75): (49, -1, "ce7611e7481e"), (38, 0.5): (51, -1, "76f75e6129fe"), (40, 0.9): (53, 6, "c2e10c20bf46"),
    (41, 1.1): (54, -1, "4b3d4a0dd732"), (52, 2.75): (65, -1, "a5e7c0024437"),
    (61, 0.75): (76, -1, "ce7611e7481e"), (62, 0.5): (78, -1, "76f75e6129fe"), (64, 0.9): (80, 6, "c2e10c20bf46"),
    (65, 1.1): (81, -1, "4b3d4a0dd732"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot a sung line, the page's lines dealt out in order whatever headers it has. The page's own
    "Artist - Title" line is not one of them."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and re.match(r"(?i)^\S.* - 30 for 30\b", lines[0]):
        lines = lines[1:]
    rows = [Slot(n + beat / 4, 4, "line", ("song", 0), text=text or None, yours=bool(text), role=f"line {i + 1}")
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


# --- pictures of this song's own (strokes in a box of -100..100, y up) ------------------------------------------------
_arc, _all = icons.arc, icons.arrange


def _ball(x: float, y: float, r: float = 19, role: int = 2) -> list:
    return [(role, _arc(x, y, r, r, 90, 450, 8)), (role, [[x - r, y], [x + r, y]])]


def hoop_shot(k: int = 0) -> list:
    """The shot: 0 the ball leaving the hand, 1 over the rim, 2 in the net, 3 through it, the net kicking."""
    k %= 4
    net = [[[-26, 12], [-15, -36], [0, 12], [15, -36], [26, 12]]] * 2 + [[[-26, 12], [-24, -40], [0, -14], [24, -40], [26, 12]]] + \
        [[[-26, 12], [-34, -22], [-6, 2], [10, -26], [26, 12]]]
    ball = ((-76, -34), (-34, 74), (0, -6), (0, -74))[k]
    out = [(0, [[-48, 14], [-48, 92], [48, 92], [48, 14], [-48, 14]]), (0, [[-17, 26], [-17, 58], [17, 58], [17, 26]]), (1, [[-28, 12], [28, 12]]),
           (1, net[k])] + _ball(*ball)
    return out + ([(1, [[-34, -70], [-60, -58]]), (1, [[34, -70], [60, -58]])] if k == 3 else [])


def sparring_glove(k: int = 0) -> list:
    """A boxing glove: drawn back, then landing."""
    dx = (-6, 8)[k % 2]
    glove = _all([(0, [[-58, 32], [-30, 54], [20, 60], [60, 48], [80, 16], [76, -24], [48, -48], [0, -52], [-58, -36]]),
                  (1, [[-92, -36], [-92, 32], [-58, 34], [-58, -40], [-92, -36]]), (1, [[-36, -4], [-10, 16], [24, 12], [34, -4], [16, -18], [-22, -18]]),
                  (1, [[-82, -30], [-70, 26]])], scale=(1, 0.84)[k % 2], dx=dx - 12 * (k % 2))
    return glove + ([(1, [[74, y], [98, y * 1.6]]) for y in (44, 14, -14, -42)] if k % 2 else [])


def referee_whistle(k: int = 0) -> list:
    """The referee's whistle; on the second step it blows."""
    out = [(0, [[-92, 30], [24, 30]]), (0, [[-92, 30], [-92, -2], [-26, -4]]), (0, _arc(22, -16, 46, 46, 88, -194, 11)),
           (1, [[-34, 30], [-26, 12], [-6, 12], [2, 30]]), (1, _arc((22, 34)[k % 2], (-24, -6)[k % 2], 12, 12, 90, 450, 6))]
    return out + ([(1, [[-20 + d, 44], [-20 + 2.2 * d, 88]]) for d in (-26, 0, 26)] if k % 2 else [])


def referee_card(k: int = 0) -> list:
    """The referee's hand: a card on its way up, then held high."""
    hand = [(1, [[-26, 0], [-26, 88], [32, 88], [32, 0], [-26, 0]]), (0, [[-32, 6], [36, 6], [42, -26], [28, -50], [-24, -50], [-38, -26], [-32, 6]]),
            (0, [[-12, 6], [-12, -22]]), (0, [[8, 6], [8, -22]]), (0, [[-18, -50], [-24, -98]]), (0, [[22, -50], [26, -98]])]
    return _all(hand, turn=(26, -4)[k % 2], scale=(0.86, 1)[k % 2]) + ([(1, [[s * 48, y], [s * 86, y + d]]) for s in (-1, 1) for y, d in ((80, 14), (44, 0))] if k % 2 else [])


def kit_washer(k: int = 0) -> list:
    """A washing machine, the team's kit going round in it: a third of a turn a step."""
    out = [(0, [[-72, -94], [-72, 92], [72, 92], [72, -94], [-72, -94]]), (0, [[-72, 60], [72, 60]]), (1, [[-56, 76], [-22, 76]]), (1, _arc(48, 76, 8, 8, 90, 450, 4)),
           (0, _arc(0, -18, 56, 56, 90, 450, 14))]
    kit = [(1, [[-14, 34], [-36, 20], [-26, 4], [-18, 10], [-18, -30], [18, -30], [18, 10], [26, 4], [36, 20], [14, 34], [-14, 34]])]
    return out + _all(kit, turn=120 * (k % 3) + 15, dy=-18)


def popcorn_box(k: int = 0) -> list:
    """A box of popcorn at the game; it jumps."""
    out = [(0, [[-44, 0], [-32, -92], [32, -92], [44, 0]]), (1, [[-16, 0], [-12, -92]]), (1, [[16, 0], [12, -92]]),
           (1, [[-48, 0], [-58, 20], [-36, 36], [-16, 26], [0, 42], [18, 26], [38, 36], [58, 20], [48, 0], [-48, 0]])]
    puffs = ((), ((-54, 62), (-10, 82), (36, 66)), ((-76, 78), (-28, 96), (20, 88), (68, 74)))[k % 3]
    return out + [(1, [[x - 9, y], [x, y + 10], [x + 10, y + 2], [x + 4, y - 9], [x - 9, y]]) for x, y in puffs]


def play_diagram(k: int = 0) -> list:
    """A coach's clipboard: crosses and noughts, and the run drawn further on the second step."""
    cross = lambda x, y: [(1, [[x - 9, y - 9], [x + 9, y + 9]]), (1, [[x - 9, y + 9], [x + 9, y - 9]])]
    run = ([[-44, 12], [-36, -26], [-4, -34]], [[-44, 12], [-36, -26], [-4, -34], [16, -6], [46, 2], [46, 46]])[k % 2]
    (x1, y1), (x0, y0) = run[-1], run[-2]
    a = math.atan2(y1 - y0, x1 - x0)
    head = [[x1 - 18 * math.cos(a + d), y1 - 18 * math.sin(a + d)] for d in (0.6, -0.6)]
    return ([(0, [[-78, -94], [-78, 78], [78, 78], [78, -94], [-78, -94]]), (0, [[-26, 78], [-26, 94], [26, 94], [26, 78]])] + cross(-44, 34) + cross(-46, -66)
            + [(1, _arc(8, 26, 10, 10, 90, 450, 6)), (1, _arc(44, -58, 10, 10, 90, 450, 6)), (2, run), (2, [head[0], [x1, y1], head[1]])])


def punch_bag(k: int = 0) -> list:
    """A heavy bag swinging on its chain; hit on the second step."""
    bag = [[0, 98], [0, 66]], [[-24, 50], [0, 68], [24, 50]], [[-27, 50], [27, 50], [31, -62], [18, -80], [-18, -80], [-31, -62], [-27, 50]], [[-29, 16], [29, 16]], [[-30, -30], [30, -30]]
    a = math.radians((-9, 24)[k % 2])
    turn = lambda x, y: [x * math.cos(a) - (y - 98) * math.sin(a), 98 + x * math.sin(a) + (y - 98) * math.cos(a)]
    out = [(i % 2 if i < 3 else 1, [turn(x, y) for x, y in s]) for i, s in enumerate(bag)] + [(0, [[-60, 98], [60, 98]])]
    return _all(out, dx=(0, -26)[k % 2]) + ([(1, [[-50, y], [-88, y + d]]) for y, d in ((0, 18), (-26, 0), (-52, -18))] if k % 2 else [])


def fur_coat(k: int = 0) -> list:
    """A long fur coat, turning its collar up."""
    c = (0, 10)[k % 2]
    out = [(0, [[-20, 82 + c], [-46, 68], [-88, -26], [-62, -42], [-46, 0], [-54, -90], [54, -90], [46, 0], [62, -42], [88, -26], [46, 68], [20, 82 + c],
                [0, 34], [-20, 82 + c]]), (0, [[0, 34], [0, -90]])]
    tufts = ((-30, 40), (30, 44), (-26, -8), (24, -14), (-30, -54), (30, -50), (-64, -8), (64, -8))
    s = (1, -1)[k % 2]
    return out + [(1, [[x - 7, y + 6 * s], [x, y - 7 * s], [x + 7, y + 6 * s]]) for x, y in tufts]


def table_football(k: int = 0) -> list:
    """Table football: three rods of players, kicking one way and then the other."""
    s = (1, -1)[k % 2]
    out = [(0, [[-98, -62], [-70, 60], [70, 60], [98, -62], [-98, -62]])]
    for i, (y, w, xs) in enumerate(((36, 86, (-34, 0, 34)), (0, 94, (-46, 0, 46)), (-38, 100, (-44, 4, 52)))):
        t = s if i % 2 == 0 else -s
        out.append((0, [[-w, y], [w, y]]))
        out += [(1, [[x + 6 * t, y + 15], [x + 6 * t, y - 4], [x + 6 * t + 11 * t, y - 18]]) for x in xs]
    return out + [(2, _arc((-18, 22)[k % 2], (-20, 18)[k % 2], 7, 7, 90, 450, 4))]


def striped_flier(k: int = 0) -> list:
    """A wasp: wings up, wings down."""
    up = (1, 0)[k % 2]
    wing = ([[4, 16], [-34, 88], [-58, 66], [-14, 16]], [[10, 16], [26, 92], [0, 96], [0, 16]]) if up else ([[4, 16], [-72, 48], [-72, 26], [-14, 14]], [[10, 16], [54, 66], [30, 72], [0, 16]])
    return ([(0, _arc(-38, -6, 46, 25, 0, 360, 10)), (0, _arc(48, 14, 17, 16, 0, 360, 6)), (0, [[8, 6], [20, 18], [32, 14]]), (0, [[-84, -8], [-99, -16]])]
            + [(1, [[x, -6 + h], [x, -6 - h]]) for x, h in ((-58, 21), (-38, 24), (-18, 21))] + [(1, w) for w in wing]
            + [(0, [[56, 28], [72, 48]]), (0, [[62, 22], [84, 34]]), (0, [[-4, -18], [6, -50]]), (0, [[-24, -26], [-20, -58]])])


def hovering_saucer(k: int = 0) -> list:
    """A flying saucer over a crater; its beam comes on."""
    ship = [(0, [[-92, 30], [-42, 48], [42, 48], [92, 30], [42, 10], [-42, 10], [-92, 30]]), (1, _arc(0, 48, 34, 36, 0, 180, 6)), *[(1, [[x, 26], [x + 12, 26]]) for x in (-46, -6, 34)]]
    ship = _all(ship, turn=(-7, 6)[k % 2], dy=(0, 12)[k % 2])
    return ship + [(0, _arc(0, -76, 78, 16, 0, 360, 12)), (0, _arc(0, -76, 50, 7, 180, 360, 4))] + ([(1, [[-24, 16], [-58, -70]]), (1, [[24, 16], [58, -70]])] if k % 2 else [])


def sizzling_steak(k: int = 0) -> list:
    """A T-bone on the grill, steam leaning one way and the other."""
    s = (1, -1)[k % 2]
    return [(0, [[-10, 24], [38, 34], [82, 14], [88, -26], [50, -60], [-10, -72], [-62, -66], [-90, -36], [-76, 2], [-44, 24], [-10, 24]]), (1, [[-20, 6], [44, 10]]),
            (1, [[10, 8], [-4, -52]]), *[(0, [[x, -14], [x + 12, -40]]) for x in (-66, -44, 34, 56)],
            *[(1, [[x, 44], [x + 9 * s, 58], [x - 9 * s, 74], [x, 90]]) for x in (-36, 4, 44)]]


def mascot_head(k: int = 0) -> list:
    """The team's bear; on the second step the head comes off and there is somebody in there."""
    up = (0, 44)[k % 2]
    head = [(0, _arc(0, 28, 44, 40, 0, 360, 12)), (0, _arc(-36, 62, 14, 14, -20, 240, 5)), (0, _arc(36, 62, 14, 14, -60, 200, 5)), (1, [[-20, 40], [-12, 40]]), (1, [[12, 40], [20, 40]]),
            (1, _arc(0, 16, 16, 12, 0, 360, 6))]
    head = _all(head, scale=(1, 0.72)[k % 2], dy=up)
    body = [(0, [[-26, -10], [-62, -34], [-66, -94], [66, -94], [62, -34], [26, -10]])]
    if k % 2:
        return head + body + [(0, [[-60, -40], [-84, 30], [-34, 62]]), (0, [[60, -40], [84, 30], [34, 62]]), (1, _arc(0, 10, 15, 18, 0, 360, 8)), (1, [[-6, 6], [0, 2], [6, 6]])]
    return head + body + [(1, _arc(0, -60, 26, 24, 0, 360, 8))]


def folding_chair(k: int = 0) -> list:
    """A ringside chair: open, half shut, folded flat."""
    k %= 3
    foot, seat = ((-62, 26), (-34, 4), (-2, -32))[k]
    out = []
    for dx, dy in ((-16, -8), (22, 8)):
        out += [(0, [[-26 + dx, 90 + dy], [44 + dx, -88 + dy]]), (0, [[foot + dx, -88 + dy], [8 + dx, 2 + dy]])]
    hinge = [8, 2]
    far = [[hinge[0] - 60, seat - 22]] if k < 2 else [[-4, 40]]
    out += [(1, [[hinge[0] - 16, hinge[1] - 8], [far[0][0] - 16, far[0][1] - 8], [far[0][0] + 22, far[0][1] + 8], [hinge[0] + 22, hinge[1] + 8], [hinge[0] - 16, hinge[1] - 8]]),
            (1, [[-42, 82], [-4, 98], [12, 60], [-28, 44], [-42, 82]])]
    return out


def court_mop(k: int = 0) -> list:
    """The wide mop that dries the court between plays: one way, then the other, the floor shining behind it."""
    s = (1, -1)[k % 2]
    out = [(0, [[-10, 92], [-34, -46]]), (0, [[-96, -46], [28, -46], [34, -62], [-90, -62], [-96, -46]]), *[(1, [[x, -62], [x - 6, -80]]) for x in (-80, -58, -36, -14, 8, 26)],
           (1, [[50, -80], [96, -80]]), *[(1, [[x, y + 12], [x, y - 12]]) for x, y in ((58, -44), (84, -22))], *[(1, [[x - 11, y], [x + 11, y]]) for x, y in ((58, -44), (84, -22))]]
    return [(role, [[s * x, y] for x, y in stroke]) for role, stroke in out]


def capped_figure(k: int = 0) -> list:
    """Somebody in a cap saluting; then an about-face, an arrow round their heels."""
    s = (1, -1)[k % 2]
    out = [(0, _arc(0, 60, 15, 16, 0, 360, 8)), (1, [[-20, 70], [-14, 90], [16, 88], [20, 70], [34, 66]]), (0, [[0, 44], [0, -18]]), (0, [[-14, -90], [0, -18], [(14, 34)[k % 2], (-90, -78)[k % 2]]]),
           (0, [[0, 34], [40, 30], [20, 66]]), (0, [[0, 34], [-14, -10]])]
    out = [(role, [[s * x, y] for x, y in stroke]) for role, stroke in out]
    return out + ([(1, _arc(0, -80, 66, 16, 200, 350, 7)), (1, [[50, -98], [66, -82], [80, -96]])] if k % 2 else [])


def eighties_coupe(k: int = 0) -> list:
    """A square-shouldered coupe; on the second step its back tyres smoke."""
    out = [(0, [[-98, -28], [-98, 4], [-56, 12], [-38, 44], [28, 44], [50, 12], [96, 6], [98, -28], [-98, -28]]), (1, [[-34, 14], [-24, 36], [22, 36], [36, 14], [-34, 14]]), (1, [[2, 14], [2, 36]]),
           (0, _arc(-58, -32, 19, 19, 0, 360, 8)), (0, _arc(58, -32, 19, 19, 0, 360, 8)), (1, [[82, 0], [96, 0]])]
    return _all(out, turn=(0, 5)[k % 2], scale=(1, 0.88)[k % 2], dx=(0, 10)[k % 2]) + ([(1, _arc(-78, -62, 17, 15, 0, 360, 6)), (1, _arc(-52, -80, 12, 11, 0, 360, 5)), (1, _arc(-92, -34, 10, 9, 0, 360, 5))] if k % 2 else [])


def sky_twins(k: int = 0) -> list:
    """Two stars' twins hand in hand under an arch; a crescent moon rises between them."""
    one = lambda x: [(0, _arc(x, 34, 12, 13, 0, 360, 6)), (0, [[x, 20], [x, -26], [x - 14, -74]]), (0, [[x, -26], [x + 14, -74]])]
    out = one(-46) + one(46) + [(1, [[-46, 8], [0, -10 + 14 * (k % 2)], [46, 8]]), (1, [[-92, 82], [-46, 62], [46, 62], [92, 82]]), (1, [[-92, -96], [-46, -82], [46, -82], [92, -96]])]
    return out + ([(1, _arc(0, 34, 18, 20, 60, 300, 7)), (1, _arc(8, 34, 12, 15, 70, 290, 5))] if k % 2 else [])


def slate_clap(k: int = 0) -> list:
    """A film slate, open, then clapped shut."""
    a = (24, 0)[k % 2]
    arm = _all([(0, [[0, 0], [168, 0], [168, 20], [0, 20], [0, 0]]), *[(1, [[x, 0], [x + 16, 20]]) for x in (22, 62, 102, 138)]], turn=a * 0.7, dx=-84, dy=32)
    return arm + [(0, [[-84, -84], [-84, 28], [84, 28], [84, -84], [-84, -84]]), (1, [[-84, -6], [84, -6]]), (1, [[-84, -44], [84, -44]]), (1, [[-10, -6], [-10, -84]])] + \
        ([(1, [[x, 62], [x * 1.3, 90]]) for x in (-50, 0, 50)] if k % 2 else [])


def cut_heart(k: int = 0) -> list:
    """A heart cut like a stone, all facets; it catches the light."""
    s = [(0, icons.ICONS["heart"].draw(1)[0][1]), (1, [[0, 44], [-42, 16], [0, -84], [42, 16], [0, 44]]), (1, [[-42, 16], [42, 16]]), (1, [[-90, 24], [-42, 16], [-46, 72]]), (1, [[90, 24], [42, 16], [46, 72]])]
    return _all(s, scale=(0.94, 1)[k % 2]) + ([(1, [[x - 14, y], [x + 14, y]]) for x, y in ((-84, 88), (86, -46))] + [(1, [[x, y - 14], [x, y + 14]]) for x, y in ((-84, 88), (86, -46))] if k % 2 else [])


def halved_ball(k: int = 0) -> list:
    """A basketball cut clean in two, the halves coming apart."""
    d = (8, 30)[k % 2]
    half = lambda s: [(0, [[s * (x + d), y] for x, y in [[0, 72], *_arc(0, 0, 68, 72, 90, -90, 9), [0, 72]]]), (1, [[s * d, 0], [s * (68 + d), 0]]), (1, [[s * (x + d), y] for x, y in ((46, 52), (28, 20), (28, -20), (46, -52))])]
    return half(1) + half(-1)


MINE = {
    "hoop_shot": icons.Icon(hoop_shot, 4, {8: 160}, "a basketball shot: up, over the rim, in the net, through"),
    "sparring_glove": icons.Icon(sparring_glove, 2, {11: 110}, "a boxing glove, then the punch landing"),
    "referee_whistle": icons.Icon(referee_whistle, 2, {11: 150}, "a referee's whistle, blown on the second step"),
    "referee_card": icons.Icon(referee_card, 2, {11: 90}, "a referee's card going up"),
    "kit_washer": icons.Icon(kit_washer, 3, {11: 130}, "a team shirt going round in a washing machine"),
    "popcorn_box": icons.Icon(popcorn_box, 3, {11: 110}, "popcorn jumping out of its box"),
    "play_diagram": icons.Icon(play_diagram, 2, {11: 60}, "a coach's clipboard, the run drawn on"),
    "punch_bag": icons.Icon(punch_bag, 2, {11: 90}, "a heavy bag swinging, hit"),
    "fur_coat": icons.Icon(fur_coat, 2, {8: 160}, "a long fur coat, its collar turned up"),
    "table_football": icons.Icon(table_football, 2, {11: 60}, "table football, the rods kicking in turn"),
    "striped_flier": icons.Icon(striped_flier, 2, {11: 190}, "a wasp beating its wings"),
    "hovering_saucer": icons.Icon(hovering_saucer, 2, {11: 90}, "a flying saucer over a crater, its beam coming on"),
    "sizzling_steak": icons.Icon(sizzling_steak, 2, {11: 110}, "a steak, its steam swaying"),
    "mascot_head": icons.Icon(mascot_head, 2, {11: 60}, "a bear mascot, then its head off and somebody inside"),
    "folding_chair": icons.Icon(folding_chair, 3, {11: 60}, "a folding chair shutting"),
    "court_mop": icons.Icon(court_mop, 2, {11: 90}, "a wide mop crossing a court"),
    "capped_figure": icons.Icon(capped_figure, 2, {8: 150}, "a salute, then an about-face"),
    "eighties_coupe": icons.Icon(eighties_coupe, 2, {11: 110}, "a square coupe, then its tyres smoking"),
    "sky_twins": icons.Icon(sky_twins, 2, {11: 60}, "the twins of the zodiac, a moon rising between them"),
    "slate_clap": icons.Icon(slate_clap, 2, {11: 60}, "a film slate clapping shut"),
    "cut_heart": icons.Icon(cut_heart, 2, {8: 160}, "a heart cut like a stone, glinting"),
    "halved_ball": icons.Icon(halved_ball, 2, {8: 160}, "a basketball in two halves, coming apart"),
}
icons.add(MINE, {**{name: (3, {"sport"}) for name in ("hoop_shot", "sparring_glove", "referee_whistle", "referee_card", "play_diagram", "punch_bag", "table_football", "mascot_head",
                                                      "folding_chair", "court_mop", "halved_ball")},
                 "kit_washer": (3, {"playful"}), "popcorn_box": (3, {"playful", "festive"}), "fur_coat": (2, {"playful"}), "striped_flier": (3, {"animal"}), "hovering_saucer": (3, {"playful"}),
                 "sizzling_steak": (2, {"playful"}), "capped_figure": (2, {"playful"}), "eighties_coupe": (3, {"travel"}), "sky_twins": (2, {"calm"}), "slate_clap": (2, {"playful"}), "cut_heart": (3, {"love"})})


# --- the furniture of the broadcast -------------------------------------------------------------------------------------
C = art.COLORS
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def ink(color: str, *strokes) -> list:
    return art.to_points([list(map(list, s)) for s in strokes], C[color], steps=2)


# Scoreboard digits and letters on seven segments: strokes in a box 0..1 wide, 0..2 high.
SEGMENTS = {"0": ["0002121000"], "1": ["1012"], "2": ["021211010010"], "3": ["02121000", "0111"], "4": ["020111", "1210"], "5": ["120201111000"], "6": ["120200101101"],
            "7": ["021210"], "8": ["0002121000", "0111"], "9": ["110102121000"], "F": ["000212", "0111"], "O": ["0002121000"], "R": ["0002121101", "0110"], "-": ["0111"]}


def board(text: str, colors: tuple, x: float = 0, y: float = 0, height: float = 200, pitch: float = 1.45) -> list:
    """Text in lamps on a scoreboard, one of `colors` a word, leaning like the real thing."""
    h, out, word = height / 2, [], 0
    w = h * 0.86
    left = x - (len(text) * pitch - (pitch - 1)) * w / 2
    for i, ch in enumerate(text):
        if ch == " ":
            word += 1
            continue
        for path in SEGMENTS[ch]:
            pts = [(int(path[j]), int(path[j + 1])) for j in range(0, len(path), 2)]
            out += ink(colors[word % len(colors)], [[left + (i * pitch + a) * w + (b - 1) * h * 0.12, y + (b - 1) * h] for a, b in pts])
    return out


def count_board(n: int, color: str, x: float = -232, y: float = 110) -> list:
    """How many have gone in, in the corner of the board."""
    return board(f"{n:02d}", (color,), x, y, 110)


def title_board(colors: tuple, full: bool = True, frame: str | None = None) -> list:
    """The title on three lines of the scoreboard; not full: only its first number."""
    pts = board("30", (colors[0],), -165 if full else 0, 185 if full else 0, 225 if full else 420)
    if full:
        pts += board("FOR", (colors[1],), 0, 0, 88, 1.6) + board("30", (colors[2 % len(colors)],), 165, -185, 225)
    return pts + (ink(frame, [[-325, -310], [-325, 310], [325, 310], [325, -310], [-325, -310]]) if frame else [])


def in_set(points: list, color: str, k: int = 0) -> list:
    """A picture on an old television: the set, its aerial, its feet, one knob turning."""
    a = 0.8 + 0.9 * k
    return ink(color, [[-262, -210], [-290, -180], [-290, 150], [-262, 180], [262, 180], [290, 150], [290, -180], [262, -210], [-262, -210]],
               [[-120, 300], [0, 180], [150, 310]], [[-190, -210], [-215, -262]], [[190, -210], [215, -262]],
               [[232, -150], [232 + 26 * math.cos(a), -150 + 26 * math.sin(a)]]) + points


def ropes(color: str, k: int = 0) -> list:
    """The ring: three ropes across the foot of the wall between two posts, bowed one way and then the other."""
    d = (-18, 16)[k % 2]
    return ink(color, *[[[-320, y], [0, y + d], [320, y]] for y in (-318 + 26, -262)], [[-320, -325], [-320, -215]], [[320, -325], [320, -215]])


def court(color: str, k: int = 0) -> list:
    """The floor under the hoop, in perspective."""
    s = (110, 128)[k % 2]
    return ink(color, [[-330, -300], [-s, -200], [s, -200], [330, -300]], [[-330, -200], [330, -200]])


def shafts(color: str, k: int = 0) -> list:
    """Two pairs of floodlight beams crossing behind a picture's shoulders."""
    a, b = ((330, 232), (268, 330))[k % 2]
    return m.segs([((-a, 330), (-b, -330)), ((a, 330), (b, -330))], color)


def floodlights(n: int, color: str, other: str) -> list:
    """The towers either side of the ground: n beams each, thrown across the pitch."""
    out = []
    for i in range(n):
        x = -250 + 500 * (i + 0.5) / n
        out += m.segs([((-330, 325), (x + 60, -330))], color) + m.segs([((330, 325), (-x - 60, -330))], other)
    return out


def feed(n: int, colors: tuple, k: int = 0) -> list:
    """The live feed: n bubbles, one side and then the other, each with a line or two in it."""
    out = []
    for i in range(n):
        side = 1 if (i + k) % 2 else -1
        y, w = 238 - i * (560 / max(n, 3)), (330, 250, 380, 290, 350)[(i + k) % 5]
        x0 = -300 if side < 0 else 300 - w
        x1, h, tail = x0 + w, 72, (x0 + 36 if side < 0 else x0 + w - 36)
        out += ink(colors[i % len(colors)], [[x0, y], [x1, y], [x1, y - h], [tail + 14, y - h], [tail - side * -4, y - h - 26], [tail - 14, y - h], [x0, y - h], [x0, y]])
        out += ink(colors[(i + 1) % len(colors)], [[x0 + 34, y - 36], [x1 - 34 - 40 * (i % 2), y - 36]])
    return out


def slow_motion(name: str, steps: tuple, colors: tuple, size: float = 170, spread: float = 150, rise: float = 0) -> list:
    """Three moments of one picture at once, the earlier ones in darker lamps behind: the replay."""
    out = []
    for i, k in enumerate(steps):
        out += icons.icon(name, k, (colors[i],), size, x=spread * (i - (len(steps) - 1) / 2), y=rise * i)
    return out


def flight(upto: int, colors: tuple) -> list:
    """The winning shot again: the ball on its arc, `upto` of 6 moments of it, and the hoop it is going to."""
    out = [p for p in icons.render([part for part in hoop_shot(3 if upto > 5 else 0) if part[0] < 2], (colors[0], colors[1]), 215, x=175, y=60)]
    for i in range(upto):
        t = i / 5
        x, y = -285 + 460 * t, -230 + 1488 * t - 1178 * t * t
        r = 38 if i == upto - 1 else 20
        out += ink(colors[2] if i == upto - 1 else colors[1], [*_arc(x, y, r, r, 90, 450, 8 if i == upto - 1 else 5)])
    return out


def test_card(color: str) -> list:
    """The card before the programme starts: a ring, a grid behind it, the A-Knot in the middle."""
    return ink(color, _arc(0, 0, 250, 250, 90, 450, 20), [[-325, 0], [-250, 0]], [[250, 0], [325, 0]], [[0, 250], [0, 325]], [[0, -250], [0, -325]],
               [[-325, 325], [-325, -325], [325, -325], [325, 325], [-325, 325]]) + brand.knot("white", size=300, budget=60)


def letters(text: str, scheme: str, budget: int, y: float = 0, height: float = 150, width: float = 300, font: str = "Roman Duplex") -> list:
    return m.lettering(text, font, scheme, height, y=y, budget=budget, width=width)


# --- the score ------------------------------------------------------------------------------------------------------------

PAN = {10: 138}          # the camera following the ball down: a slow roll, never a coin turn, which would show the count backwards


def P(name: str, k: int = 0, colors: tuple = ("white", "yellow"), size: float = 262, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed = rows, []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, extra: list | None = None, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is; `extra` (ropes, light) only if it fits as well."""
        at = bar(n, beat)
        room = min(self.room(at), art.DRAW_POINT_BUDGET)
        if len(points) > room:
            if room < least * len(points):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        elif extra and len(points) + len(extra) <= room:
            points = points + extra
        return self.picture(label, [(at, points)], move, text=text, **tags)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, move: dict, note: str, extra: list | None = None, size: float = 262, least: float = 0.8, **how) -> show.Cue | None:
        """One of the pictures. If the page has the word that belongs to this moment (VOCALS), it goes under the picture."""
        said = key_word(self.rows, (n, beat))
        if said:
            pts, room = P(name, k, colors, 128, y=165, **how), min(self.room(bar(n, beat)), 158)
            if m.readable(said, "Futural", room - len(pts)):
                word = letters(said, {"yellow": "gold", "purple": "violet"}.get(colors[0], colors[0]), room - len(pts), -140, 170, font="Futural")
                return self.pic(n, beat, f"{note}, and the line's word", pts + word, {11: 120}, text=said, look=f"icon:{name}")
        return self.pic(n, beat, note, P(name, k, colors, size, **how), move, extra, least=least, look=f"icon:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = show.opens_on_time(raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    @staticmethod
    def fits(specs: list, beats: float, gap: float) -> bool:
        """Whether a list of these can be sent in `gap` seconds after a drawing, a tenth to spare."""
        cue = show.program(0, "", show.opens_on_time(G.fit(specs, beats)))
        return show.cue_seconds(cue.commands) + show.COMMAND_GAP_SECONDS + 0.1 <= gap

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn = m.PATTERNS[name]
        specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        last = self.last(bar(n, beat))
        if last is not None and not show.is_program(last):          # after a drawing the list goes out twice: as many steps as there is time for
            while len(specs[:steps]) > 4 and not self.fits(specs[:steps], beats, bar(n, beat) - last.at):
                steps -= 1
        return self.specs(n, beat, f"{a} and {b} beams: {name}" if wrap != "rainbow" else f"beams in every colour: {name}", specs[:steps], beats, look=f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple | None, move: dict | None = None, beats: float = 4, **how) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors, **how)[0]
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams", "prog": "the projector's own picture"}[name.split(":")[0]]
        if step.scenes:
            return self.specs(n, beat, f"{note}: {library.get(name).note}", [], look=name, raw=step.scenes)
        motion_ = move or {i: v for i, v in (step.motion or {}).items() if i != 5} or {8: 150}
        points = m.hard_fit(step.points, min(self.room(bar(n, beat)), 158)) if name.startswith("logo:") else step.points
        return self.pic(n, beat, f"{note}: {name.split(':')[1].replace('_', ' ')}", points, motion_, look=name)

    def hit(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The dark, then one bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="hit")

    def rise(self, n: int, beat: float, lit, label: str) -> None:
        """An accelerating strobe from bar n + beat to the dark before the next bar."""
        self.specs(n, beat, label, [], raw=G.riser(lit, 4 - BLACKOUT / BEAT - beat, 0.2, 0.1), look="riser")

    def shot(self, n: float, beat: float, made: int, colors: tuple, move: dict, k: int = 2, **how) -> None:
        """The motif: the ball drops through on the line, and the count goes up."""
        ring = how.pop("ring", None)
        cue = self.pic(n, beat, f"THE SHOT: in. The board says {made}", P("hoop_shot", k, colors, how.pop("size", 255), y=how.pop("y", -65), **how) + count_board(made, colors[-1]), move,
                       ring or court(colors[0], made), look="shot")
        if cue:
            cue.made = made


SET = ("white", "blue")
AMBER = ("white", "yellow", "red")
HOT = ("yellow", "red", "white")
TEAL = ("cyan", "white", "green")
MIXED = ("white", "yellow", "cyan")
CORNER = ("white", "red", "yellow")
COLD = ("white", "blue", "cyan")


def _warm_up(s: Score) -> None:
    """Bars 0-7: a loop of plucks and somebody talking. The set is switched on; a world turns; then every line's picture is on the
    television, small and blue, until the light over the camera says LIVE."""
    on = lambda points, k=0: in_set(points, "blue", k)
    s.dark(-0.9, "dark")
    s.specs(0, 0, "the set is switched on: one line of light, then the picture opens", [m.spec(m.LINE, color=m.WHITE, rotate=32, size=z, vmove=v) for z, v in ((200, 0), (120, 0), (40, 0), (0, 150))]
            + [m.spec(m.RAILS, color=m.BLUE, size=z, zoom=150) for z in (200, 130, 70, 0)], 2.6, look="set")
    s.pic(0, 2.6, "the test card, the A-Knot in the middle of it", test_card("blue"), {11: 90}, look="logo:test_card")
    s.lib(1, 0, BUILTINS[1], ("cyan", "white"), beats=8)
    s.pic(3, 0, "on the set, line 1: a paper plane", on(P("paper_plane", 0, ("white",), 150, x=-60, y=-20)), {11: 90}, look="icon:paper_plane")
    s.pic(3, 1.4, "on the set, line 1: it flies", on(P("paper_plane", 1, ("cyan",), 150, x=70, y=20), 1), {11: 130}, look="icon:paper_plane")
    s.beam(3, 2.9, "liquid", "blue", "white", 0)
    s.pic(4, 1, "on the set, line 2: a speech bubble", on(P("bubble", 0, ("white", "cyan"), 150, y=-10), 2), {11: 110}, look="icon:bubble")
    s.pic(4, 2.5, "on the set, line 2: one that answers", on(P("bubble", 1, ("white", "cyan"), 165, y=-10), 3), {11: 110}, look="icon:bubble")
    s.pic(5, .4, "on the set, line 3: a heart", on(P("heart", 0, ("cyan",), 150, y=-10), 4), {11: 130}, look="icon:heart")
    s.pic(5, 1.9, "on the set, line 3: a question mark", on(P("question", 0, ("white", "cyan"), 140, y=-15), 5), {11: 130}, look="icon:question")
    s.pic(5, 3.6, "on the set, line 4: a telephone, ringing", on(P("smartphone", 1, ("white", "cyan"), 150, y=-15), 6), {11: 180}, look="icon:smartphone")
    s.beam(6, 1, "twin", "blue", "white", 0)
    s.pic(6, 2.1, "on the set, line 4: it rings again", on(P("smartphone", 1, ("cyan", "white"), 165, y=-15), 1), {11: 220}, look="icon:smartphone")
    s.pic(6, 3.4, "on the set, line 5: a number", on(board("30-30", ("white",), 0, -15, 130, 1.4), 2), {11: 60}, look="number")
    s.pic(7, .7, "on the set, line 5: another number", on(board("03-30", ("cyan",), 0, -15, 130, 1.4), 3), {11: 110}, look="number")
    s.pic(7, 2.1, "the light over the camera comes on: LIVE", ink("red", _arc(-205, 0, 38, 38, 90, 450, 10), _arc(-205, 0, 14, 14, 90, 450, 6)) + letters("LIVE", "white", 50, 0, 150, 200)
          and ink("red", _arc(-225, 0, 42, 42, 90, 450, 10), _arc(-225, 0, 16, 16, 90, 450, 6)) + art.shift(letters("LIVE", "white", 60, 0, 170, 200), dx=85), {11: 90}, text="LIVE", look="live")


def _floodlights(s: Score) -> None:
    """Bars 8-15: the first half of the hook over keys, no drums. Nothing is drawn: this is the haze's section. The towers come on,
    a beam more on each line (they swing), and between them the big sheets of light."""
    move = ({8: 146}, {7: 146}, {8: 158}, {7: 156}, {8: 166}, {7: 168}, {8: 176}, {8: 184})
    tower = lambda n, beat, i: s.pic(n, beat, f"the floodlights: {i + 1} beam{'s' if i else ''} from each tower", floodlights(i + 1, "yellow", "white"), move[i], look="haze:floodlights")
    a, b = ("yellow", "white"), ("white", "yellow")
    tower(8, .13, 0)
    s.lib(8, 1.97, "haze:beam_sweep", a)
    tower(9, 0, 1)
    s.lib(9, 1.85, "haze:scissor_planes", b)
    tower(10, .22, 2)
    s.lib(10, 2.2, "haze:ceiling_and_floor", a, {10: 150})
    tower(11, .46, 3)
    s.lib(11, 2.05, "haze:three_planes", a)
    s.lib(12, .51, "haze:sunburst_breathe", b, {8: 160, 7: 150})
    tower(12, 2.55, 4)
    s.lib(13, 1.02, "haze:harp_sweep", a, {9: 170})
    tower(13, 2.8, 5)
    s.lib(14, .5, "haze:beam_vortex", b)
    s.lib(14, 1.9, "haze:light_sheet_sweep", a, {10: 175})
    tower(14, 3.25, 6)
    s.rise(15, .8, lambda i: m.spec((m.FAN5, m.WEDGES)[i % 2], color=(m.GOLD, m.WHITE)[i % 2], rotate=(64 - 9 * i) % 65, zoom=215), "every lamp in the ground flickering on, faster")


def _hook_b(s: Score) -> None:
    """Bars 16-19. The drums. The line that keeps coming back is a shot that goes in; what it says between is a picture; and then the
    line the song is named for, up on the board."""
    s.hit(16, m.SAW_RING, "arcs", m.WHITE, "THE DRUMS: tip-off, a white ring of teeth spinning, the instant the kick lands", rotate=220, zoom=205)
    s.icon(16, 1.03, "hoop_shot", 1, AMBER, {8: 170}, "the ball over the rim", size=290, y=-35)
    s.shot(16, 2.0, 5, AMBER, PAN)
    s.beam(16, 3.25, "cross_click", "yellow", "white", 0, 1.6)
    s.icon(17, .2, "handshake", 0, HOT, {8: 168}, "hook, line 3: two hands that do not shake", shafts("red"), 290)
    s.icon(17, 1.1, "two_faces", 0, HOT, {8: 185}, "hook, line 3: not a smile")
    s.shot(17, 2.05, 10, HOT, PAN, 3)
    s.beam(17, 3.25, "gate_rush", "yellow", "red", 1, 1.6)
    s.icon(18, .15, "court_mop", 0, AMBER, {9: 142}, "hook, line 5: the mop across the court", court("white"))
    s.icon(18, 1.08, "court_mop", 1, HOT, {9: 146}, "hook, line 5: and back")
    s.shot(18, 2.02, 15, AMBER, PAN)
    s.pic(18, 3.8, "THE TITLE, its first number, a whole wall high", title_board(("yellow",), False), PAN, look="title")
    s.pic(19, .94, "THE TITLE, on the board, as it is sung", title_board(("yellow", "white", "yellow")), {11: 160}, text="30 FOR 30", look="title")
    s.pic(19, 1.92, "THE TITLE again, its lamps swapped", title_board(("white", "red", "yellow")), {10: 130}, text="30 FOR 30", look="title")
    s.beam(19, 3.15, "star_strobe", "white", "yellow", 0, 1.4)


def _calls_1(s: Score) -> None:
    """Bars 20-23: one word called out, then a question to everybody; four times. The call is the feed of messages, a bubble longer each time
    and rolling up the wall; the question is a picture."""
    c = ("yellow", "white")
    roll = {10: 136}
    s.pic(20, .5, "the first call: one bubble in the feed", feed(2, c), roll, look="feed")
    s.icon(20, 1.68, "folding_chair", 0, AMBER, {8: 164}, "the calls, line 1: a ringside chair", shafts("yellow"))
    s.icon(20, 2.75, "folding_chair", 2, AMBER, {8: 176}, "the calls, line 1: folded flat, as the drums drop out")
    s.pic(21, .5, "the second call: three bubbles", feed(3, c, 1), {10: 140}, look="feed")
    s.icon(21, 1.75, "smartphone", 2, AMBER, {8: 176}, "the calls, line 2: a phone nobody is to ring", shafts("red", 1))
    s.beam(21, 3.0, "fan_scan", "yellow", "white", 0, 1.6)
    s.pic(22, .5, "the third call: four bubbles", feed(4, c), {10: 144}, look="feed")
    s.icon(22, 1.7, "runner", 0, HOT, {9: 142}, "the calls, line 3: a runner", size=280)
    s.icon(22, 2.6, "runner", 1, AMBER, {9: 144}, "the calls, line 3: flat out", size=280)
    s.pic(23, .5, "the fourth call: everybody at once", feed(5, c, 1), {10: 142}, look="feed")
    s.icon(23, 1.65, "laugh", 1, AMBER, {8: 185}, "the calls, line 4: a mouth going", shafts("yellow"))


def card(k: str, scheme: str, rope: str) -> list:
    number = ink(rope, [[-38, -62], [0, -22], [0, -210]], [[-44, -210], [44, -210]]) if k == "1" else board(k, (rope,), 0, -115, 190)
    return letters("ROUND", scheme, 122, 135, 130, 300) + number + ropes(rope)


def _round_1(s: Score) -> None:
    """Bars 24-35: verse 1. Teal, between the ropes. No drums for the first bar: the card, and a sun going down into the dark they come
    back out of. From 32 it is all heard through a wall, and she is on a beach."""
    a, b = "cyan", "white"
    s.pic(24, 0, "ROUND 1 (Roman Duplex), between the ropes", card("1", "aqua", "cyan"), {11: 70}, text="ROUND 1", look="round")
    s.icon(24, 1.7, "sunset", 1, TEAL, {11: 150}, "verse 1, line 1: evening, over water", size=300)
    s.hit(25, m.STAR8, "lines", m.WHITE, "THE DRUMS COME BACK: eight white beams, spinning", rotate=222, zoom=200)
    s.icon(25, 1.0, "people", 0, TEAL, {8: 160}, "verse 1, line 2: friends, no more than that")
    s.icon(25, 2.1, "handshake", 1, TEAL, {8: 168}, "verse 1, line 2: a handshake", ropes(a), 290)
    s.beam(25, 3.3, "rails", a, b, 0, 1.6)
    s.icon(26, .55, "person", 2, TEAL, {8: 172}, "verse 1, line 3: arms held out", shafts(a), 270)
    s.icon(26, 1.75, "heart", 2, TEAL, {8: 176}, "verse 1, line 3: a heart with a crack in it", ropes(a, 1), 250)
    s.beam(26, 3.0, "iris", b, a, 0, 1.6)
    s.icon(27, .1, "play_diagram", 0, ("white", "cyan", "green"), {11: 90}, "verse 1, line 4: a clipboard", size=290)
    s.icon(27, 1.9, "play_diagram", 1, ("cyan", "white", "green"), {11: 130}, "verse 1, line 4: the play, drawn on", size=300)
    s.beam(27, 3.1, "weave", a, b, 0, 1.6)
    s.lib(28, .1, "logo:knot_hexagon", (a, b), {8: 172})
    s.beam(28, 1.3, "pinwheel", a, b, 0, 1.6)
    s.icon(28, 2.25, "punch_bag", 0, TEAL, {8: 160}, "verse 1, line 5: the heavy bag", ropes(a), 290)
    s.icon(28, 3.2, "punch_bag", 1, TEAL, {8: 178}, "verse 1, line 5: a punch lands", ropes(a, 1), 290)
    s.beam(29, .4, "scissor", a, b, 0, 1.6, "twist")
    s.icon(29, 1.3, "jacket", 1, TEAL, {8: 168}, "verse 1, line 6: a jacket coming off")
    s.icon(29, 2.4, "hand_mirror", 1, TEAL, {8: 180}, "verse 1, line 6: a look in the mirror", shafts(a))
    s.lib(29, 3.45, "geo:star_7_3", ("cyan", "white"), {8: 205})
    s.icon(30, 1.2, "chip_stack", 2, TEAL, {8: 164}, "verse 1, line 7: a stack of chips", ropes(a))
    s.icon(30, 2.35, "chip_stack", 4, TEAL, {8: 172}, "verse 1, line 7: all of it", size=280)
    s.icon(30, 3.5, "dice", 0, TEAL, {8: 170}, "verse 1, line 7: two cubes")
    s.icon(31, .5, "dice", 1, TEAL, {7: 170, 8: 200}, "verse 1, line 7: thrown")
    s.icon(31, 1.75, "gamepad", 1, ("white", "cyan"), {8: 160}, "verse 1, line 8: one more go", ropes(a, 1), 280)
    s.pic(31, 2.85, "verse 1, line 8: two hearts left", P("heart", 1, ("cyan",), 120, x=-150) + P("heart", 1, ("white",), 120, x=150), {8: 186}, ropes(a), look="icon:heart")
    s.beam(32, 0, "liquid", a, b, 1)
    s.icon(32, .95, "person", 2, TEAL, {8: 150}, "verse 1, line 9: one figure, in the light", m.segs([((0, 330), (-190, -270)), ((0, 330), (190, -270)), ((-190, -270), (190, -270))], a), 210)
    s.icon(32, 2.35, "eighties_coupe", 0, TEAL, {11: 90}, "verse 1, line 10: a car, parked", size=290)
    s.lib(32, 3.7, BUILTINS[32.925], ("cyan", "white"), beats=8)
    s.icon(34, 1.75, "fur_coat", 0, TEAL, {8: 158}, "verse 1, line 14: a coat", size=290)
    s.pic(34, 3.45, "verse 1, line 15: three coats", [p for i, x in enumerate((-215, 0, 215)) for p in P("fur_coat", i % 2, ((TEAL + TEAL)[i], b if i != 1 else a), 108, x=x)], {11: 170}, least=0.7, look="icon:fur_coat")
    s.icon(35, 1.0, "cut_heart", 1, TEAL, {8: 164}, "verse 1, line 16: a heart cut like a stone")


def _hook_a(s: Score, first: int, words: dict, c: tuple, d: tuple, pair: tuple, beams: tuple, logo: str) -> None:
    """The first half of the hook over drums (36 and 60): ten lines in eight bars, not one a bar. Each its picture and an answer: `words` has
    them, line by line, as (bar, beat, icon, step, move, note)."""
    a, b = pair
    todo = [(first + 2, 3.3, lambda: s.lib(first + 2, 3.3, logo, (b, a), {8: 178}))]
    for i, (n, beat, name, k, move, note) in enumerate(words):
        extra = (shafts(a, i), court(b, i), shafts(b, i), None)[i % 4]
        todo.append((first + n, beat, partial(s.icon, first + n, beat, name, k, (c, d)[i % 2], move, f"hook, {note}", extra, 270)))
    for i, (n, beat, name, beats, wrap) in enumerate(beams):
        todo.append((first + n, beat, partial(s.beam, first + n, beat, name, (a, b)[i % 2], (b, a)[i % 2], i % 3, beats, wrap)))
    for _, _, look in sorted(todo, key=lambda x: x[:2]):        # in order: each has to leave room for the one before it
        look()


def _hook_2(s: Score) -> None:
    """Bars 36-43: amber and teal. The kit goes round in the wash, the popcorn jumps, somebody has a megaphone; empty pockets; a compass;
    a heart on the monitor; birds; a heart cut like a stone; the whistle; and a shot. Twenty."""
    s.hit(36, m.SUN, "arcs", m.WHITE, "THE DRUMS: a white sun, spinning", rotate=212, zoom=200)
    _hook_a(s, 36, (
        (0, 1.05, "kit_washer", 0, {8: 170}, "line 1: the kit in the wash"), (0, 2.25, "popcorn_box", 0, {8: 162}, "line 2: popcorn"), (0, 3.2, "popcorn_box", 2, {10: 138}, "line 2: it jumps"),
        (1, .75, "loudhailer", 1, {11: 200}, "line 3: a megaphone"), (1, 1.95, "turned_pockets", 0, {8: 164}, "line 4: empty pockets"), (1, 3.0, "turned_pockets", 1, {8: 176}, "line 4: a moth"),
        (2, .5, "compass", 1, {6: 172}, "line 5: a compass that will not settle"),
        (3, .5, "ecg", 1, {9: 142}, "line 6: a heartbeat"), (3, 1.55, "winged_heart", 0, {8: 156}, "line 6: something new"), (3, 2.6, "winged_heart", 1, {8: 184}, "line 6: its wings beat"),
        (4, .9, "birds", 0, {11: 200}, "line 7: birds"), (4, 2.0, "birds", 1, {9: 144}, "line 7: they go"),
        (5, 1.1, "cut_heart", 0, {8: 166}, "line 8: a heart cut like a stone"), (5, 2.9, "cut_heart", 1, {8: 176}, "line 8: it catches the light"),
        (6, 3.0, "referee_whistle", 1, {8: 172}, "line 9: the referee's whistle"), (7, .25, "referee_card", 1, {8: 182}, "line 9: a card"),
    ), MIXED, ("yellow", "white", "cyan"), ("yellow", "cyan"),
        ((2, 1.75, "orbit", 1.6, None), (4, 3.2, "star_chase", 1.6, "twist"), (6, .1, "ladder", 1.6, None), (6, 1.6, "lattice", 2, None)), "logo:knot_badge")
    s.shot(43, 1.76, 20, MIXED, PAN)


def _round_2(s: Score) -> None:
    """Bars 44-59: verse 2. The red corner. One kick, then nothing: the card. The drums at 45; nothing at 48; the drums at 49. A line a bar,
    each picked up a quarter of a beat before its bar line, so its picture is on the downbeat and the answer on the snare."""
    a, b = "red", "white"
    s.pic(44, 0, "ROUND 2 (Roman Duplex), between the ropes", card("2", "alarm", "red"), {11: 90}, text="ROUND 2", look="round")
    s.icon(44, 1.75, "thumbs_up", 1, CORNER, {11: 150}, "verse 2, line 1: all good", least=0.7)
    s.hit(45, m.SHARDS, "lines", m.WHITE, "THE DRUMS: white shards, spinning", rotate=228, zoom=210)
    s.icon(45, .98, "capped_figure", 0, CORNER, {8: 158}, "verse 2, line 2: a hand to a cap", size=290)
    s.icon(45, 2.1, "capped_figure", 1, CORNER, {8: 190}, "verse 2, line 2: a turn on the heel", ropes(a), 270)
    s.beam(45, 3.3, "cross_click", a, b, 1, 1.6)
    s.icon(46, .25, "slate_clap", 0, CORNER, {11: 90}, "verse 2, line 3: a slate, open", size=280)
    s.icon(46, 1.4, "slate_clap", 1, CORNER, {8: 172}, "verse 2, line 3: clapped shut", size=280)
    s.icon(46, 2.5, "suitcase", 1, CORNER, {8: 186}, "verse 2, line 3: a suitcase", ropes(a, 1))
    s.beam(46, 3.7, "gate_rush", b, a, 0, 1.2)
    s.icon(47, .7, "eighties_coupe", 0, CORNER, {9: 138}, "verse 2, line 4: a car from another decade", size=280)
    s.icon(47, 1.75, "eighties_coupe", 1, CORNER, {9: 132}, "verse 2, line 4: its tyres smoke", size=300)
    s.icon(47, 2.95, "road", 1, CORNER, {8: 170}, "verse 2, line 4: the coast road", size=310)
    s.dark(bar(48), "the drums stop dead: dark")
    s.icon(48, .97, "hand_mirror", 0, CORNER, {8: 165}, "verse 2, line 5: a mirror", ropes(a), 290)
    s.icon(48, 2.0, "hand_mirror", 1, CORNER, {8: 185}, "verse 2, line 5: it glints", shafts(a), 290)
    s.hit(49, m.STAR12, "lines", m.WHITE, "THE DRUMS AGAIN: a white star of twelve", rotate=230, zoom=205)
    s.icon(49, 1.0, "bicycle", 0, CORNER, {9: 138}, "verse 2, line 6: two wheels", size=280)
    s.icon(49, 2.05, "bicycle", 1, CORNER, {9: 132}, "verse 2, line 6: faster", size=280)
    s.beam(49, 3.25, "pinwheel", a, b, 1, 1.2)
    s.icon(50, .5, "table_football", 0, ("white", "red", "yellow"), {8: 160}, "verse 2, line 7: a game of rods", size=310)
    s.icon(50, 1.65, "table_football", 1, ("white", "red", "yellow"), {8: 174}, "verse 2, line 7: they kick", size=310)
    s.icon(50, 2.8, "table_football", 0, ("red", "white", "yellow"), {6: 168}, "verse 2, line 7: round it goes", size=280)
    s.icon(51, .2, "sizzling_steak", 0, CORNER, {8: 162}, "verse 2, line 8: a steak", size=280)
    s.icon(51, 1.3, "sizzling_steak", 1, CORNER, {8: 178}, "verse 2, line 8: it sizzles", ropes(a), 280)
    s.beam(51, 2.5, "weave", a, b, 1, 1.4, "pump")
    s.icon(52, .1, "footsteps", 0, CORNER, {10: 144}, "verse 2, line 9: footsteps", size=290)
    s.icon(52, 1.15, "loudhailer", 0, CORNER, {8: 172}, "verse 2, line 9: a megaphone", ropes(a), 270)
    s.icon(52, 2.75, "crown", 1, CORNER, {8: 170}, "verse 2, line 9: a crown", ropes(a, 1), 260)
    s.icon(53, .1, "sun", 1, CORNER, {6: 190}, "verse 2, line 10: rays", size=290)
    s.icon(53, 1.3, "striped_flier", 0, ("yellow", "white"), {9: 140}, "verse 2, line 10: something with stripes", size=270)
    s.icon(53, 2.5, "striped_flier", 1, ("yellow", "red"), {6: 172}, "verse 2, line 10: its wings going", size=280)
    s.icon(53, 3.75, "hovering_saucer", 0, CORNER, {9: 136}, "verse 2, line 11: a saucer, hovering", size=290)
    s.icon(54, 1.0, "hovering_saucer", 1, ("white", "yellow"), {8: 164}, "verse 2, line 11: its beam comes on", size=290)
    s.beam(54, 2.2, "tunnel", b, a, 1, 1.4)
    s.lib(54, 3.2, "logo:knot_viewfinder", ("red", "white"), {8: 180})
    s.icon(55, .4, "poker_chip", 0, CORNER, {8: 176}, "verse 2, line 12: a chip", size=270)
    s.icon(55, 1.5, "poker_chip", 1, HOT, {6: 190}, "verse 2, line 12: played", size=270)
    s.icon(55, 2.75, "basketball", 1, HOT, {6: 205}, "verse 2, line 12: orange and spinning", shafts("red"), 260)
    s.icon(56, .3, "handbag", 0, CORNER, {8: 160}, "verse 2, line 13: a tidy handbag", ropes(a), 250)
    s.icon(56, 1.35, "sparring_glove", 0, CORNER, {9: 138}, "verse 2, line 13: a glove", ropes(a, 1), 270)
    s.icon(56, 2.4, "sparring_glove", 1, HOT, {8: 178}, "verse 2, line 13: it lands", size=300)
    s.icon(57, .1, "magnifier", 1, CORNER, {8: 168}, "verse 2, line 14: checked twice", ropes(a))
    s.beam(57, 1.3, "ladder", a, b, 1, 1.4)
    s.icon(57, 2.25, "crystal_ball", 0, ("white", "red"), {8: 162}, "verse 2, line 15: a crystal ball", size=290)
    s.icon(57, 3.25, "crystal_ball", 1, ("red", "white"), {8: 178}, "verse 2, line 15: it clears", size=290)
    s.icon(58, .6, "sky_twins", 0, COLD, {8: 150}, "verse 2, line 16: two figures, hand in hand", size=290)
    s.icon(58, 1.85, "sky_twins", 1, COLD, {8: 158}, "verse 2, line 16: a crescent between them", size=290)
    s.icon(58, 3.0, "halved_ball", 1, COLD, {8: 168}, "verse 2, line 16: down the middle", size=280)
    s.icon(59, .3, "handbag", 1, COLD, {8: 168}, "verse 2, line 17: what she carries", shafts("blue"))
    s.icon(59, 1.5, "tally", 4, COLD, {8: 178}, "verse 2, line 17: somebody has been counting", shafts("blue", 1), 290)


def _hook_3(s: Score) -> None:
    """Bars 60-67: hot. The same ten lines, other pictures: a wave breaks over it, a cork goes, a microphone; an empty board; a fork in the
    road; a light comes on; still water; the stone heart; the referee again. The shot goes up, and the lights go out."""
    s.hit(60, m.IRIS, "arcs", m.WHITE, "THE DRUMS: a white iris opening, spinning", rotate=226, zoom=205)
    _hook_a(s, 60, (
        (0, 1.0, "breaker", 1, {8: 176}, "line 1: a wave breaks over it"), (0, 2.0, "champagne", 0, {8: 172}, "line 2: a bottle"), (0, 2.95, "champagne", 1, {6: 180}, "line 2: the cork goes"),
        (1, .75, "microphone", 1, {11: 180}, "line 3: a microphone"),
        (2, .5, "path_fork", 3, {8: 158}, "line 5: which way"),
        (3, .5, "lightbulb", 0, {8: 172}, "line 6: something new"), (3, 1.55, "lightbulb", 1, {8: 178}, "line 6: it comes on"), (3, 2.6, "heart", 1, {8: 190}, "line 6: a heart"),
        (4, .9, "wave", 0, {11: 210}, "line 7: water"), (4, 2.0, "wave", 2, {11: 160, 8: 150}, "line 7: calmer"),
        (5, 1.1, "cut_heart", 1, {8: 172}, "line 8: the stone heart"), (5, 2.9, "cut_heart", 0, {8: 182}, "line 8: it turns"),
        (6, 3.0, "referee_card", 0, {8: 172}, "line 9: the referee reaches"), (7, .25, "referee_whistle", 1, {8: 184}, "line 9: and blows"),
    ), HOT, AMBER, ("yellow", "red"),
        ((2, 1.75, "scissor", 1.6, "twist"), (4, 3.2, "weave", 1.6, "pump"), (6, .1, "rails", 1.6, None), (6, 1.6, "iris", 2, "twist")), "logo:knot_halo")
    s.pic(61, 1.95, "hook, line 4: nothing on the board", board("00", ("yellow",), 0, 0, 330), {8: 176}, shafts("red"), look="number")
    s.pic(61, 2.95, "hook, line 4: still nothing", board("00", ("red",), 0, 0, 380), {8: 190}, shafts("yellow", 1), look="number")
    s.shot(67, 1.76, 25, HOT, PAN, 3)


def _rainbow(s: Score) -> None:
    """Bars 68-71: the peak, and the only rainbow. Each time the line comes round it is in: 27, 28, 29; and then the title, thirty."""
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    six = lambda k, n=10: m.radial(n, SIX[k % 6:] + SIX[:k % 6], 335, 285, turn=9 * k)
    s.hit(68, m.PETALS, "arcs", m.OWN, "THE RAINBOW: it goes in, and the whole ground is on its feet", rotate=235, zoom=200, flow=220)
    s.shot(68, 1.05, 27, SIX, PAN, 3, each=True)
    s.pic(68, 2.1, "the rainbow: thirty beams for thirty shots, spinning", m.radial(30, SIX, 335), {6: 232}, look="star")
    s.pic(68, 3.55, "the rainbow: hook, line 3: hands up, and none of them shaking", R("crowd", 1, 280), {8: 182}, six(1), look="icon:crowd")
    s.beam(69, .8, "iris", "white", "white", 0, 1.6, "rainbow")
    s.shot(69, 1.97, 28, SIX, PAN, 2, each=True)
    s.beam(69, 3.2, "pinwheel", "white", "white", 0, 1.6, "rainbow")
    s.pic(70, .15, "the rainbow: hook, line 5: the mop crosses the court", R("court_mop", 0, 290), {9: 144}, look="icon:court_mop")
    s.lib(70, 1.0, "logo:knot_rainbow", None, {8: 204})
    s.shot(70, 2.0, 29, SIX, PAN, 3, each=True)
    s.pic(70, 3.75, "THE TITLE: thirty, a whole wall high", title_board(("yellow",), False)[:6] + [[x, y, C["cyan"] if lit else 0, e] for x, y, lit, e in title_board(("yellow",), False)[6:]], PAN, look="title")
    s.pic(71, .94, "THE TITLE, every word another colour, as it is sung", title_board(("red", "yellow", "cyan")), {11: 200}, text="30 FOR 30", look="title")
    s.pic(71, 1.92, "THE TITLE again, the colours moved along", title_board(("green", "purple", "yellow")), {10: 130}, text="30 FOR 30", look="title")
    s.beam(71, 3.15, "burst", "white", "white", 0, 1.4, "rainbow")


def _replay(s: Score) -> None:
    """Bars 72-75: the calls again, heard through a wall, then without drums: the action replay. Everything leaves its ghosts behind it."""
    c, trail = ("cyan", "white"), ("blue", "cyan", "white")
    s.pic(72, .5, "the first call: the feed, in blue", feed(3, c), {10: 132}, look="feed")
    s.pic(72, 1.7, "in slow motion: the chair folds, three moments of it", slow_motion("folding_chair", (0, 1, 2), trail, 175, 190), {11: 70}, look="icon:folding_chair", least=0.7)
    s.pic(72, 3.0, "REPLAY (Roman Duplex)", ink("cyan", [[-250, 205], [-250, 95], [-160, 150], [-250, 205]], [[-140, 205], [-140, 95], [-50, 150], [-140, 205]]) +
          letters("REPLAY", "white", 88, -70, 150, 305), {11: 80}, text="REPLAY", look="replay")
    s.pic(73, .53, "the second call: four bubbles", feed(4, c, 1), {10: 136}, look="feed")
    s.icon(73, 1.8, "scissors", 0, COLD, {11: 110}, "the calls, line 2: a pair of scissors", shafts("blue"))
    s.icon(73, 2.75, "balloon", 1, COLD, {10: 136}, "the calls, line 2: a string cut, and the balloon goes", size=280)
    s.pic(74, .5, "the third call: the feed", feed(4, ("white", "blue")), {10: 132}, look="feed")
    s.pic(74, 1.8, "in slow motion: the runner, and where they were", slow_motion("runner", (0, 1, 0), trail, 200, 200), {11: 90}, look="icon:runner")
    s.pic(74, 3.1, "in slow motion: the winning shot, leaving the hand", flight(2, ("white", "cyan", "yellow")), {11: 60}, look="flight")
    s.pic(75, .5, "in slow motion: up", flight(4, ("white", "cyan", "yellow")), {11: 70}, look="flight")
    s.pic(75, 1.85, "in slow motion: and in", flight(6, ("white", "cyan", "yellow")), {11: 110}, look="flight")


def _credits(s: Score) -> None:
    """Bars 76-80: the drums once more. Gum that bursts; a mascot with its head off; then who it was. On bar 80 it all stops: the title on
    the board, and the set is switched off."""
    a, b = "yellow", "white"
    s.hit(76, m.WAVY_RING, "arcs", m.WHITE, "THE DRUMS, one last time: a white ring, rippling", rotate=218, zoom=205)
    s.icon(76, 1.2, "bubblegum", 2, AMBER, {8: 166}, "the calls, line 5: gum, chewed", size=280)
    s.icon(76, 2.25, "bubblegum", 3, HOT, {8: 180}, "the calls, line 5: it bursts", size=290)
    s.beam(76, 3.45, "lattice", a, b, 1, 1.4)
    s.pic(77, .53, "the sixth call: the feed", feed(4, (a, b), 1), {10: 140}, look="feed")
    s.icon(77, 1.75, "mascot_head", 0, AMBER, {8: 168}, "the calls, line 6: the team's bear", size=280)
    s.icon(77, 2.85, "mascot_head", 1, AMBER, {8: 178}, "the calls, line 6: its head comes off, to be worn", size=290)
    dial = [x for i in range(11) for x in m.segs([((262 * math.cos(math.pi * i / 10), 60 + 220 * math.sin(math.pi * i / 10)), (318 * math.cos(math.pi * i / 10), 60 + 268 * math.sin(math.pi * i / 10)))], "red" if i < 3 else "yellow")]
    s.pic(78, .52, "credits: SZA (Roman Duplex), the needle at its limit", letters("SZA", "white", 84, 0, 235, 270) + dial + ink("yellow", [[-300, -215], [300, -215]]), {11: 100}, text="SZA", look="credit")
    s.pic(79, .5, "credits: KENDRICK LAMAR", m.stacked(["KENDRICK", "LAMAR"], "Futural", "champagne", 128), {11: 100}, ink("yellow", [[-300, -260], [300, -260]], [[-300, 260], [300, 260]]), text="KENDRICK LAMAR", look="credit")
    s.pic(80, 0, "everything stops: the title on the board (its middle word in Roman Duplex)", board("30", ("yellow",), -165, 185, 225) + letters("FOR", "white", 81, 0, 90, 200) + board("30", ("yellow",), 165, -185, 225),
          {11: 80}, text="30 FOR 30", look="title")
    s.pic(80, 1.65, "the set is switched off: the picture falls to a line", ink("white", [[-320, 0], [320, 0]], [[-250, 10], [250, 10]], [[-250, -10], [250, -10]]), {11: 60}, look="off")
    s.pic(80, 2.3, "to a dot", ink("white", _arc(0, 0, 12, 12, 90, 450, 8)), {6: 200}, look="off")
    s.dark(bar(80, 2.9), "dark")


PARTS = (_warm_up, _floodlights, _hook_b, _calls_1, _round_1, _hook_2, _round_2, _hook_3, _rainbow, _replay, _credits)


def score(lyrics: str | None = None) -> Score:
    from .. import library  # noqa: F401  (loads every song's pictures, which some of these are)
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show, checked and timed."""
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    print(slot_report())
