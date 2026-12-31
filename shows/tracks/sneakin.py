"""Sneakin’ - Drake, 21 Savage. One night, one burglar, one stone in a glass case.

The song is NOT in the repo (shows/audio.py finds the MP3), and neither are its words (a pasted page at
music/sneakin-lyrics.txt, ignored by git). What is here is the show.

THE GRID, measured on this file (251.333 s decoded, the length the row gives): 85.000 BPM, bar n at 0.037 + 2.82353 n seconds.
The kick fit says 170.002 with its first beat at 0.037 s, and a comb over the kicks and snares from 22 to 200 s peaks at
85.000 within 2 ms of the same phase. It is counted at 85, not 170: folded over the bar the snare is on beats 1 and 3
(counting from 0) and nowhere else, and the kicks are all off the beat, on the 16ths 2, 6, 7, 10 and 14. Every change
in the song is on one of these bar lines:

    bars     time      what plays                                  what is on the wall
    0-7      0:00.0    an organ figure fading in, a tape stop on   HAZE, eight bars and not one picture: a torch, a second
                       bar 3 beat 3, then sub bass and a synth     torch, the tape stop drops the beam on the floor; then
                       that wails up and glides down (4, 6)        one red alarm beam that follows the wail's pitch
    8-23     0:22.6    DROP. drums, bass, the first verse          outside, by TORCHLIGHT: things found in a ring of light
    24-31    1:07.8    the hook; a noise swell all through 31      the case: he reaches, he steps on a wire, he calls the crew
    32-35    1:30.4    second voice, the drums out                 a big cat in the dark, red and white
    36-51    1:41.7    DROP. the drums are back                    the crossing: red TRIPWIRES
    52-55    2:26.9    the hook, the drums out                     night-vision goggles and the vault door, very quiet
    56-59    2:38.2    DROP. drums back; a swell, then EVERYTHING  over the wires, hanging from a rope; one of the crew;
                       stops on bar 59 beat 2.4                    then nothing at all
    60-75    2:49.4    DROP. the third verse                       the guard's room: everything on a SECURITY CAMERA
    76-83    3:34.6    the hook, the last time. PEAK               the stone is out and splits the light: the only RAINBOW
    84-87    3:57.2    no voice, hats out, a last swell on 87      the van, the credits, the empty case and the title
    88       4:08.5    silence                                     dark

THE WAIL is this song's own sound: at bars 4, 6, 12, 20, 28, 48, 56, 72, 80 and 84 a synth slides up into the bar line,
holds, and falls. It is the alarm. `wail` keyframes one red beam to its measured shape, and nothing else moves that way.

THE MOTIF is the web of tripwires, edge to edge, with the burglar somewhere in it: three wires at bar 8, five at 36, seven at
56, nine on the third verse, twelve in every colour at 76. He creeps through it, ducks it, hangs in it on a rope and
walks out of it with the stone. Green and white are night vision; red is the alarm, the wires, the crossing between them and the
camera's lamp; violet is only for two lines (16 and 69) that name it.

THE DRUMS ARE IN THE BEAMS. `kit` cuts a bar of beams on the song's own kicks (a new shape each) and snares (a white star).

WHERE THE WORDS ARE. The backing is a four-bar loop, so its spectrum was subtracted and the line starts read off what is
left. The web's line times run a median 0.4 beat ahead of those attacks, so they are not used. Words inside a line
were placed by warping a synthetic reading of the line onto the isolated voice between the line's measured ends: the hook, which comes
three times, agrees to a tenth of a beat, and the verse words agree with plain syllable spacing to about a quarter. So
the lines are sure and a word inside a rapped line is good to about a quarter of a beat.

Lines about sex, weapons, drugs or named people, and the slurs, get a neutral picture or beams. Five harmless words may be shown,
matched by hash against the page at run time. `python -m shows.tracks.sneakin --slots` lists where each line lands.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import GREEN, OFF, OWN, RED, WHITE, spec

TITLE, ARTIST = "Sneakin’", "Drake, 21 Savage"
AUDIO = "music/sneakin.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "sneakin-lyrics.txt"
DURATION, BPM, BAR0 = 251.333, 85.0, 0.037
G = motion.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat

SECTIONS = [(-1, "casing the place"), (8, "torchlight"), (24, "the case"), (32, "the second voice"), (36, "the tripwires"),
            (52, "the vault"), (56, "over the wires"), (59.6, "nothing"), (60, "on camera"), (76, "THE STONE"), (84, "away")]
DROPS = (8, 36, 56, 60, 76)
WEB = {8: 3, 36: 5, 56: 7}                           # tripwires at a drop; nine on camera (62), twelve at the peak (76)
KICKS, SNARES = (2, 6, 7, 10, 14), (4, 12)           # 16ths of the bar
HAZE = (0, 8)
PEAK, PEAK_END = 76, 84
DARK = 1.08                                          # seconds of dark before a drop, the switch to Program mode included
SPARE = 0.105                                        # seconds of slack every send keeps
BUILTINS = {32: "prog:animation_a:34", 60: "prog:animation_a:40", 80: "prog:animation_a:46"}   # a big cat, a ram, a tunnel
HAZE_DROPS = tuple(random.Random("sneakin").sample((8, 36, 56), 1))     # one drop of the three with a web in it is beams only
SIGN = "SNEAKIN'"

NIGHT, TORCH, ALARM, WIRED, SPECTRUM = ("green", "white", "red"), ("white", "green", "red"), ("red", "white"), ("white", "red"), icons.PALETTE


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:6.2f}  " + next((name for first, name in reversed(SECTIONS) if b >= first - 1e-6), "intro")


# --- the page: where its lines start, and the few words that may go on the wall ----------------------------------------------

_HOOK = ((0, 1.0), (1, 1.0), (2, 1.0), (3, .55), (4, 1.0), (5, 1.0))
LINE_STARTS = (  # bar and beat of each line, measured
    (7, 3.4), (8, 3.0), (9, 3.5), (10, 3.5), (11, 3.5), (12, 2.8), (13, 3.4), (14, 3.5), (15, 3.2), (16, 3.5), (17, 3.5), (18, 3.5),
    (20, .9), (21, .5), (22, .5), (22, 3.0), *((24 + n, b) for n, b in _HOOK), (30, .55), (31, 1.0),
    (31, 3.9), (32, 2.7), (33, 2.6), (34, 2.6), (35, 3.1), (36, 3.3), (37, 3.3), (38, 3.3), (40, .7), (41, .9), (41, 3.4), (42, 3.6),
    (44, .9), (45, .8), (46, .8), (47, .9), (48, 1.0), (49, 1.0), (49, 3.8), (51, .3), *((52 + n, b) for n, b in _HOOK), (58, 1.0), (59, 1.0),
    (59, 3.95), (60, 2.4), (61, .5), (62, .5), (63, .4), (64, .4), (65, .5), (66, .3), (67, .5), (68, .5), (69, .5), (70, .5), (71, .3),
    (72, .9), (73, .5), (74, .5), (74, 3.0), *((76 + n, b) for n, b in _HOOK), (82, 1.0), (83, 1.0))

# (bar, beat) it lands on: (line of the page, word in it, digest). A page that differs simply shows no word.
VOCALS: dict[tuple, tuple] = {
    (17, 0.51): (10, 4, "35135aaa6cc2"),
    (30, 1.6): (23, 4, "7edb360f06ac"),
    (41, 1.8): (34, 5, "e4f72e459c68"),
    (49, 3.8): (43, 0, "6f4b6612125f"),
    (70, 2.14): (64, 0, "9ae2bdd7beed"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The page's lines on their measured bars, and a note if the page is not the one that was measured."""
    text = lyrics_source() if lyrics is None else lyrics
    parsed, _ = parse_lyrics(re.sub(r"(?i)\A\s*drake\s*-\s*sneakin.?\s*\n", "", text), tags={})
    lines = [line.text or " ".join(line.asides) for _, group in parsed for line in group]
    rows = []
    for i, (n, beat) in enumerate(LINE_STARTS):
        said = lines[i] if i < len(lines) else None
        rows.append(Slot(n + beat / 4, 4, "line", ("song", 0), text=said, yours=bool(said), role=f"line {i + 1}"))
    return rows, ([f"{len(lines)} lines on the page, {len(LINE_STARTS)} measured"] if lines and len(lines) != len(rows) else [])


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where every line lands, by number and length (never its words)."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def token(rows: list[Slot], key: tuple) -> str | None:
    """The word chosen for this moment, in capitals, if the page has the very word that was chosen."""
    line, pos, digest = VOCALS.get(key, (0, 0, ""))
    words = re.findall("[a-z0-9]+", (rows[line - 1].text or "").lower()) if line else []
    if line and pos < len(words) and hashlib.sha256(words[pos].encode()).hexdigest()[:12] == digest:
        return words[pos].upper()
    return None


# --- the burglar, the job, and the things the words name that nobody had drawn -------------------------------------------------

_arc, _all = icons.arc, icons.arrange

# joints of the burglar in a box of -100..100: head, neck, hip, (elbow, hand) twice, (knee, foot) twice
POSES = {
    "creep":  ((2, 66), (0, 42), (-14, -14), ((26, 26), (48, 50)), ((20, 8), (52, 22)), ((26, -18), (30, -62)), ((-26, -52), (-46, -90))),
    "creep2": ((8, 62), (4, 38), (-10, -18), ((30, 20), (54, 38)), ((18, 6), (44, 0)), ((10, -54), (34, -90)), ((-40, -36), (-62, -66))),
    "duck":   ((38, -18), (18, -28), (-30, -44), ((36, -52), (64, -52)), ((2, -62), (24, -88)), ((-2, -60), (-6, -92)), ((-54, -66), (-70, -92))),
    "over":   ((-8, 72), (-8, 48), (-12, -6), ((20, 58), (46, 74)), ((-36, 52), (-60, 70)), ((36, 16), (62, -20)), ((-14, -48), (-22, -92))),
    "reach":  ((-14, 66), (-20, 42), (-30, -14), ((16, 46), (58, 58)), ((-44, 14), (-60, -10)), ((-6, -46), (2, -92)), ((-44, -50), (-62, -92))),
    "freeze": ((0, 62), (0, 38), (0, -18), ((38, 40), (46, 84)), ((-38, 40), (-46, 84)), ((20, -52), (26, -92)), ((-20, -52), (-26, -92))),
    "run":    ((26, 62), (16, 40), (-8, -10), ((42, 14), (66, 30)), ((-8, 34), (-30, 52)), ((36, -22), (26, -64)), ((-30, -40), (-76, -46))),
    "run2":   ((26, 60), (16, 38), (-8, -12), ((36, 10), (58, 18)), ((-8, 34), (-30, 52)), ((12, -54), (-18, -88)), ((22, -40), (58, -78))),
    "hang":   ((0, -46), (0, -24), (0, 30), ((30, -44), (46, -84)), ((-30, -44), (-46, -84)), ((22, 52), (3, 70)), ((-22, 52), (-3, 70))),
    "stand":  ((0, 66), (0, 42), (0, -16), ((28, 18), (34, -14)), ((-28, 18), (-34, -14)), ((14, -54), (20, -92)), ((-14, -54), (-20, -92))),
}


def burglar(pose: str = "creep", sack: bool = False) -> list:
    """The lead: a beanie, a mask, a striped jumper. Role 0 the line of the body, 1 the mask, the stripes and the sack."""
    head, neck, hip, *arms, leg, back = POSES[pose]
    up = 1 if head[1] > hip[1] else -1
    hx, hy = head
    cap = [[hx - 17, hy + 5 * up], [hx - 14, hy + 19 * up], [hx, hy + 27 * up], [hx + 14, hy + 19 * up], [hx + 17, hy + 5 * up]]
    face = [[hx - 17, hy + 5 * up], [hx + 17, hy + 5 * up], [hx + 15, hy - 11 * up], [hx + 3, hy - 19 * up], [hx - 13, hy - 12 * up], [hx - 17, hy + 5 * up]]
    out = [(0, cap), (0, face), (1, [[hx - 15, hy - 3 * up], [hx + 17, hy - 3 * up]])]
    dx, dy = hip[0] - neck[0], hip[1] - neck[1]
    n = math.hypot(dx, dy)
    px, py = -dy / n, dx / n
    side = lambda t, w: [neck[0] + dx * t + px * w, neck[1] + dy * t + py * w]
    out += [(0, [side(0, 11), side(1, 12), side(1, -12), side(0, -11), side(0, 11)])]
    out += [(1, [side(t, 11), side(t, -11)]) for t in (.33, .66)]
    out += [(0, [list(side(.05, 0)), list(e), list(h)]) for e, h in arms]
    toe = lambda f: [f[0] + (14 if up > 0 else 0), f[1]]
    out += [(0, [list(hip), list(k), list(f), toe(f)]) for k, f in (leg, back)]
    if sack:
        out += [(1, _arc(-52, 28, 30, 34, 60, 400, 8)), (1, [[-54, 40], [-46, 34], [-58, 26], [-50, 18]])]
    return out


def _safe(k: int = 0) -> list:
    """The safe: 0 shut, 1 the dial a turn on, 2 the wheel spun, 3 open and shining."""
    if k % 4 == 3:
        door = [[-40, 80], [-96, 96], [-96, -96], [-40, -80]]
        rays = [(1, [[30 + 14 * math.cos(a), 14 * math.sin(a)], [30 + 52 * math.cos(a), 62 * math.sin(a)]]) for a in (0, .9, 1.7, 2.5, 3.14, 3.8, 4.6, 5.4)]
        return [(0, [[-40, 80], [96, 80], [96, -80], [-40, -80], [-40, 80]]), (0, door), *rays]
    a = math.radians((90, -30, 215)[k % 4])
    ticks = [(1, [[34 * math.cos(t), 34 * math.sin(t)], [44 * math.cos(t), 44 * math.sin(t)]]) for t in (math.radians(45 * i) for i in range(8))]
    return [(0, [[-92, 84], [92, 84], [92, -76], [-92, -76], [-92, 84]]), (0, _arc(0, 4, 50, 50, 90, 450, 12)),
            *[(1, [[x, y + 4] for x, y in t]) for _, t in ticks[::1]], (0, [[0, 4], [30 * math.cos(a), 4 + 30 * math.sin(a)]]),
            (0, [[-70, -76], [-70, -94], [-48, -94], [-48, -76]]), (0, [[48, -76], [48, -94], [70, -94], [70, -76]]),
            (0, [[72, 30], [72, -22]])]


def _case(k: int = 0) -> list:
    """The stone in its glass case: 0 shut, 1 the glass lifted, 2 gone: only the dust outline of it."""
    gem = [[-26, 22], [-14, 36], [14, 36], [26, 22], [0, -8], [-26, 22], [26, 22]]
    lift = 26 if k % 3 == 1 else 0
    glass = [(1, [[-46, -22 + lift], [-46, 72 + lift], [46, 72 + lift], [46, -22 + lift]])]
    base = [(0, [[-58, -22], [58, -22], [42, -36], [42, -94], [-42, -94], [-42, -36], [-58, -22]])]
    if k % 3 == 2:
        return glass + base + [(1, [[-16, -8], [-6, -8]]), (1, [[6, -8], [16, -8]])]
    return glass + [(0, gem), (0, [[-10, 22], [0, -8], [10, 22]])] + base


def _plan(k: int = 0) -> list:
    """The floor plan: rooms, a door left open, a dotted way in; the second step marks the spot."""
    walls = [[-96, 80], [96, 80], [96, -80], [20, -80]], [[-14, -80], [-96, -80], [-96, 80]], [[-96, 4], [-34, 4]], [[-4, 4], [24, 4], [24, 80]], [[24, -30], [96, -30]]
    route = [[[3, -92], [3, -62]], [[3, -46], [-10, -22]], [[-16, -8], [-22, 16]], [[-20, 28], [0, 42]]] if k % 2 else [[[3, -92], [3, -62]], [[3, -46], [-10, -22]]]
    spot = [[[44, 62], [76, 26]], [[76, 62], [44, 26]]] if k % 2 else []
    return [(0, w) for w in walls] + [(1, r) for r in route + spot]


def _horns(k: int = 0) -> list:
    """A burglar's mask with a pair of little horns; the second step narrows its eyes."""
    lid = 5 if k % 2 else 13
    mask = [[-92, 18], [-60, 40], [0, 26], [60, 40], [92, 18], [78, -26], [40, -38], [0, -14], [-40, -38], [-78, -26], [-92, 18]]
    eye = lambda s: [[s * 20, 2], [s * 42, lid + 4], [s * 62, 6], [s * 42, -14], [s * 20, 2]]
    horn = lambda s: [[s * 66, 38], [s * 80, 66], [s * 70, 92], [s * 48, 66], [s * 40, 36]]
    return [(0, mask), (1, eye(-1)), (1, eye(1)), (2, horn(-1)), (2, horn(1))]


def _sinking(k: int = 0) -> list:
    """A liner going under: 0 down by the bow, 1 nearly upright."""
    hull = [[-96, 22], [-78, -20], [64, -20], [92, 22], [-96, 22]]
    deck = [[-54, 22], [-54, 42], [48, 42], [48, 22]]
    funnel = lambda x: [[x, 42], [x, 74], [x + 18, 74], [x + 18, 42]]
    ship = [(0, hull), (0, deck), *[(1, funnel(x)) for x in (-34, 0)]]
    sea = [[-100 + 25 * i, -34 + (9 if i % 2 else -9)] for i in range(9)]
    return _all(ship, turn=(-24, -62)[k % 2], scale=0.86, dx=(0, -4)[k % 2], dy=(18, 14)[k % 2]) + [(1, sea), (1, [[x, y - 32] for x, y in sea[2:7]])]


def _goggles(k: int = 0) -> list:
    """Night-vision goggles: 0 dark, 1 lit, the light in each eye looking about."""
    tube = lambda x: [(0, _arc(x, -6, 42, 42, 90, 450, 12)), (1, _arc(x + (10 if k % 2 else -10), -6, 20, 20, 90, 450, 7))]
    return tube(-50) + tube(50) + [(0, [[-10, 2], [10, 2]]), (0, [[-92, 6], [-99, 40], [-60, 62], [60, 62], [99, 40], [92, 6]])]


def _claws(k: int = 0) -> list:
    """Four claw marks down the wall; the second step slashes back the other way."""
    s = -1 if k % 2 else 1
    cut = lambda x, h: [[s * (x + 26), h], [s * (x + 8), h * .3], [s * (x - 12), -h * .5], [s * (x - 34), -h]]
    return [(i % 2, cut(x, h)) for i, (x, h) in enumerate(((-66, 74), (-22, 96), (22, 96), (66, 74)))]


def _van(k: int = 0) -> list:
    """The getaway van: 0 waiting, its back door open; 1 away, lines of speed behind it."""
    body = [[-88, -46], [-88, 50], [34, 50], [66, 8], [92, 0], [92, -46], [-88, -46]]
    out = [(0, body), (1, [[32, 38], [32, 8], [56, 8], [32, 38]]), *[(1, _arc(x, -50, 19, 19, 90, 450, 7)) for x in (-50, 54)]]
    return out + ([(1, [[-99, y], [-93, y]]) for y in (30, 4, -22)] if k % 2 else [(0, [[-88, 50], [-99, 40], [-99, -40], [-88, -46]])])


def _arena(k: int = 0) -> list:
    """An arena from above the back row: tiers, a stage, light on it; the second step swings the lights."""
    s = 24 if k % 2 else -24
    return [(0, _arc(0, -20, 98, 56, 0, 360, 16)), (0, _arc(0, -24, 66, 34, 0, 360, 12)), (1, [[-20, -30], [20, -30], [14, -14], [-14, -14], [-20, -30]]),
            (1, [[-70, 84], [s - 10, -14]]), (1, [[70, 84], [s + 10, -14]]), (1, [[0, 92], [-s, -14]])]


def _spray(k: int = 0) -> list:
    """A spray can: 0 shaken, 1 spraying a cloud of dashes."""
    can = [[-34, -92], [-34, 34], [-14, 54], [14, 54], [34, 34], [34, -92], [-34, -92]]
    out = [(0, can), (0, [[-9, 54], [-9, 76], [9, 76], [9, 54]]), (1, [[-34, 14], [34, 14]]), (1, [[-34, -60], [34, -60]])]
    mist = [(1, [[-22, 66], [-52, 66 + d]]) for d in (-16, 0, 16)] + [(1, [[-66, 66 + d * 1.7], [-96, 66 + d * 2.6]]) for d in (-16, 0, 16)]
    return _all(out + (mist if k % 2 else []), turn=0 if k % 2 else 14, dx=20 if k % 2 else 0)


def _tag(k: int = 0) -> list:
    """A price tag on its string: 0 whole, 1 cut right down (a slash through the price)."""
    tag = [[-86, 0], [-46, 44], [88, 44], [88, -44], [-46, -44], [-86, 0]]
    out = [(0, tag), (1, _arc(-46, 0, 9, 9, 0, 360, 5)), (1, [[-54, 4], [-80, 40], [-98, 34]]), (1, [[0, 14], [60, 14]]), (1, [[0, -14], [44, -14]])]
    return _all(out + ([(2, [[-10, -34], [72, 34]])] if k % 2 else []), turn=(-12, 10)[k % 2])


def _queue(k: int = 0) -> list:
    """A queue shuffling up to a box with a bow on it; on the second step everybody is a place further on."""
    s = 12 if k % 2 else 0
    one = lambda x: [(0, _arc(x, 26, 9, 9, 90, 450, 6)), (0, [[x, 17], [x, -30], [x - 9 + s / 2, -70]]), (0, [[x, -30], [x + 11 - s / 2, -70]])]
    box = [(1, [[58, -70], [58, -20], [98, -20], [98, -70], [58, -70]]), (1, [[78, -70], [78, -20], [66, -4], [78, -20], [90, -4]])]
    return [p for x in (-88, -54, -20, 14) for p in one(x + s)] + box + [(1, [[-99, -74], [99, -74]])]


def _hoodie(k: int = 0) -> list:
    """A hooded figure with a scythe, all cloak; the second step swings it."""
    cloak = [[0, 84], [-28, 62], [-30, 34], [-52, 8], [-66, -92], [56, -92], [42, 8], [28, 34], [26, 62], [0, 84]]
    hood = [[0, 68], [-16, 52], [-12, 30], [0, 22], [12, 30], [16, 52], [0, 68]]
    blade = _all([(1, [[58, -92], [66, 84]]), (1, [[66, 84], [30, 96], [-8, 90], [-40, 70], [6, 78], [64, 66]])], turn=12 if k % 2 else 0)
    return [(0, cloak), (0, hood), (1, [[-7, 48], [-3, 46]]), (1, [[3, 46], [7, 48]]), *blade]


def _screen(k: int = 0) -> list:
    """A screen as wide as the room, a tiny sofa in front of it; the second step has a play sign on it."""
    out = [(0, [[-99, 74], [99, 74], [99, -38], [-99, -38], [-99, 74]]), (1, [[-30, -92], [-30, -66], [-20, -66], [-20, -78], [20, -78], [20, -66], [30, -66], [30, -92], [-30, -92]])]
    return out + ([(1, [[-22, 48], [-22, -10], [30, 19], [-22, 48]])] if k % 2 else [(1, [[-80, 0], [-40, 40], [-10, 8], [26, 52], [80, -10]])])


def _legs(k: int = 0) -> list:
    """A pair of legs far too long for the bed they are in; the second step wiggles the feet."""
    d = 8 if k % 2 else 0
    bed = [(0, [[-96, 60], [-96, -60]]), (0, [[-96, -26], [26, -26], [26, -60]]), (0, [[26, -26], [26, 4]])]
    man = [(1, _arc(-74, 0, 14, 14, 90, 450, 7)), (1, [[-60, -6], [-30, -6], [10, 22], [54, 2], [84, 2 + d], [88, 28 + d]]), (1, [[10, 22], [54, -14], [82, -14 - d], [90, 8 - d]])]
    return bed + man


def _wire_foot(k: int = 0) -> list:
    """One careful foot over a tripwire: 0 clear of it, 1 on it (the wire bends)."""
    y = -46 if k % 2 else 0
    shoe = [[-34, 90], [-34, 26 + y], [-58, 6 + y], [-52, -14 + y], [66, -14 + y], [62, 8 + y], [12, 26 + y], [12, 90]]
    wire = [[-99, -44], [-30, -44], [6, -66], [46, -44], [99, -44]] if k % 2 else [[-99, -44], [99, -44]]
    return [(0, shoe), (1, wire)] + ([(1, [[x, -78], [1.4 * x, -96]]) for x in (-50, 0, 50)] if k % 2 else [])


def _handset(k: int = 0) -> list:
    """A walkie-talkie: 0 quiet, 1 and 2 calling, more rings each time."""
    out = [(0, [[-32, -94], [-32, 40], [32, 40], [32, -94], [-32, -94]]), (0, [[20, 40], [20, 96]]), (1, [[-18, 24], [18, 24]]), (1, [[-18, 10], [18, 10]]),
           (1, [[-16, -20], [16, -20], [16, -44], [-16, -44], [-16, -20]])]
    return _all(out, dx=-14) + [(1, _arc(8, 84, 22 + 22 * i, 22 + 22 * i, -46, 46, 4)) for i in range(k % 3)]


def _crew(k: int = 0) -> list:
    """Two of the crew tiptoeing in step; the second step swaps their feet."""
    return [part for x, s, p in ((-48, .78, k), (46, .92, k + 1)) for part in _all(burglar(("creep", "creep2")[p % 2]), scale=s, dx=x)]


def _town(k: int = 0) -> list:
    """The city from the river; the second step has different lights on."""
    sky = [[-99, -40], [-99, 6], [-72, 6], [-72, 42], [-44, 42], [-44, -4], [-22, -4], [-22, 66], [-8, 88], [6, 66], [6, 10], [30, 10], [30, 50], [58, 50], [58, -10], [99, -10], [99, -40], [-99, -40]]
    lit = ((-60, 24), (-14, 48), (44, 32), (-14, 10), (76, -26), (-84, -14)) if k % 2 else ((-60, 4), (-6, 30), (44, 12), (-56, -20), (20, -18), (84, -24))
    return [(0, sky)] + [(1, [[x - 4, y], [x + 4, y]]) for x, y in lit] + [(1, [[-80, -62], [-20, -62]]), (1, [[10, -74], [84, -74]])]


def _hat(k: int = 0) -> list:
    """A top hat: 0 a wand over it, 1 upside down and nothing in it but sparks."""
    hat = [[-88, -50], [-46, -50], [-40, 46], [40, 46], [46, -50], [88, -50], [70, -64], [-70, -64], [-88, -50]]
    if k % 2:
        return _all([(0, hat), (1, [[-45, -28], [45, -28]])], turn=180, dy=-26) + [(1, [[x, y - 9], [x, y + 9]]) for x, y in ((-50, 72), (0, 88), (48, 66))] + [(1, [[x - 9, y], [x + 9, y]]) for x, y in ((-50, 72), (0, 88), (48, 66))]
    return [(0, hat), (1, [[-45, -28], [45, -28]]), (1, [[-10, 62], [70, 92]])]


def _burglar_step(k: int = 0) -> list:
    pose = tuple(POSES)[k % len(POSES)]
    return burglar(pose, pose.startswith("run"))


MINE = {
    "heist_burglar": icons.Icon(_burglar_step, len(POSES), {11: 80}, "a burglar: two tiptoes, ducks, steps over, reaches, freezes, runs with the sack, hangs, stands"),
    "heist_safe": icons.Icon(_safe, 4, {11: 60}, "a safe: its dial turns, then the door swings open on light"),
    "heist_display_case": icons.Icon(_case, 3, {11: 60}, "a stone in a glass case: shut, lifted, gone"),
    "heist_floor_plan": icons.Icon(_plan, 2, {11: 70}, "a floor plan: the way in, then the spot marked"),
    "heist_horned_mask": icons.Icon(_horns, 2, {11: 110}, "a burglar's mask with little horns, its eyes narrowing"),
    "heist_sinking_liner": icons.Icon(_sinking, 2, {11: 150}, "a liner going down by the bow"),
    "heist_night_goggles": icons.Icon(_goggles, 2, {11: 60}, "night-vision goggles looking about"),
    "heist_claw_marks": icons.Icon(_claws, 2, {11: 90}, "four claw marks, one way and then the other"),
    "heist_getaway_van": icons.Icon(_van, 2, {11: 90}, "a van waiting, then away"),
    "heist_arena_lights": icons.Icon(_arena, 2, {11: 70}, "an arena, its lights swinging over the stage"),
    "heist_spray_can": icons.Icon(_spray, 2, {11: 90}, "a spray can shaken, then spraying"),
    "heist_price_tag": icons.Icon(_tag, 2, {11: 80}, "a price tag swinging, then slashed"),
    "heist_gift_queue": icons.Icon(_queue, 2, {11: 60}, "a queue shuffling up to a present"),
    "heist_hooded_scythe": icons.Icon(_hoodie, 2, {11: 90}, "a hooded cloak and a scythe that swings"),
    "heist_wide_screen": icons.Icon(_screen, 2, {11: 60}, "a screen far too big for its sofa"),
    "heist_long_legs": icons.Icon(_legs, 2, {11: 60}, "legs too long for the bed"),
    "heist_tripwire_step": icons.Icon(_wire_foot, 2, {11: 60}, "a foot over a tripwire, then on it"),
    "heist_walkie_talkie": icons.Icon(_handset, 3, {11: 70}, "a walkie-talkie calling, a ring more each step"),
    "heist_river_town": icons.Icon(_town, 2, {11: 80}, "a town from across the river, its lights changing"),
    "heist_top_hat": icons.Icon(_hat, 2, {8: 150}, "a top hat and wand, then the hat empty but for sparks"),
}
icons.add(MINE, {name: (energy, tags) for name, energy, tags in (
    ("heist_burglar", 3, {"night", "heist", "person"}), ("heist_safe", 2, {"heist", "lock"}), ("heist_display_case", 2, {"heist", "gem"}),
    ("heist_floor_plan", 2, {"heist", "plan"}), ("heist_horned_mask", 3, {"night", "mask"}), ("heist_sinking_liner", 3, {"sea", "travel"}),
    ("heist_night_goggles", 2, {"night", "heist"}), ("heist_claw_marks", 4, {"animal"}), ("heist_getaway_van", 3, {"heist", "travel"}),
    ("heist_arena_lights", 4, {"party", "music"}), ("heist_spray_can", 3, {"paint"}), ("heist_price_tag", 2, {"money"}), ("heist_gift_queue", 2, {"people"}),
    ("heist_hooded_scythe", 3, {"night"}), ("heist_wide_screen", 2, {"home"}), ("heist_long_legs", 2, {"home"}), ("heist_tripwire_step", 3, {"heist"}),
    ("heist_walkie_talkie", 3, {"heist", "call"}), ("heist_river_town", 2, {"city", "night"}), ("heist_top_hat", 3, {"magic"}))})


def P(name: str, k: int = 0, colors: tuple = NIGHT, size: float = 210, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points: one of the burglary's own, or any the library knows."""
    if name not in icons.ICONS:
        from .. import library                       # it loads the pictures other songs have added
        assert f"icon:{name}" in library.LIBRARY, name
    return icons.icon(name, k, colors, size, x, y, **how)


def B(pose: str, colors: tuple = TORCH, size: float = 210, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """The burglar in a pose (POSES)."""
    return icons.render(burglar(pose, pose.startswith("run")), colors, size, x, y, **how)


# --- the three ways of seeing: a torch, the wires, the camera; and a word under a picture ----------------------------------------

def torch(k: int = 0, color: str = "white", r: float = 215) -> tuple[list[list[int]], float, float]:
    """A ring of torchlight thrown from a corner of the room (another each k): its points, and the middle of the ring."""
    cx, cy = ((62, 62), (-62, 62), (62, -40), (-62, -40))[k % 4]
    lx, ly = ((-325, -325), (325, -325), (-325, 325), (325, 325))[k % 4]
    d, a = math.hypot(cx - lx, cy - ly), math.atan2(ly - cy, lx - cx)
    b = math.acos(r / d)
    edge = lambda t: (cx + r * math.cos(t), cy + r * math.sin(t))
    ring = [[(0, [list(edge(a + b + (2 * math.pi - 2 * b) * i / 12)) for i in range(13)])], [(0, [[lx, ly], list(edge(a + b))]), (0, [[lx, ly], list(edge(a - b))])]]
    return icons.render(ring[1] + ring[0], (color,), 100), cx, cy


def lit_by(k: int, name: str, step: int = 0, colors: tuple = NIGHT, size: float = 138, **how) -> list[list[int]]:
    """A picture found by the torch."""
    ring, x, y = torch(k)
    return P(name, step, colors, size, x, y, **how) + ring


def web(n: int, colors: tuple = ("red",), k: int = 0) -> list[list[int]]:
    """n tripwires from wall to wall. The far end of each is shuffled, so they cross; k shuffles them again."""
    step = next(s for s in range(n // 2 + k % 3, 3 * n) if math.gcd(s, n) == 1)
    y = lambda i: round(-312 + 624 * i / (n - 1))
    return [p for i in range(n) for p in motion.segs([((-326, y(i)), (326, y((i * step + k) % n)))], colors[i % len(colors)])]


def rails(k: int = 0, color: str = "red") -> list[list[int]]:
    """A pair of wires above and a pair below, closing to one side: the room left for a picture in the crossing."""
    s = -1 if k % 2 else 1
    return motion.segs([((-326 * s, 318), (326 * s, 246)), ((-326 * s, 246), (326 * s, 318)), ((-326 * s, -318), (326 * s, -256)), ((-326 * s, -256), (326 * s, -318))], color)


def camera(k: int = 0) -> list[list[int]]:
    """A security camera's picture: four corners, its red lamp, and a scan line that is somewhere else each time."""
    r, arm = 318, 80
    corners = [(1, [[sx * (r - arm), sy * r], [sx * r, sy * r], [sx * r, sy * (r - arm)]]) for sx in (-1, 1) for sy in (-1, 1)]
    lamp = [(2, [[-272, 262], [-254, 280], [-236, 262], [-254, 244], [-272, 262]])]
    y = (-262, 286, -286, 262)[k % 4]
    return icons.render(corners + lamp + [(0, [[-200, y], [230, y]])], NIGHT, 100)


def letters(text: str, scheme: str = "white", budget: int = 60, height: float = 130, y: float = -190, width: float = 290, x: float = 0) -> list[list[int]]:
    return art.shift(motion.lettering(text, "Futural", scheme, height, budget=budget, width=width), dx=x, dy=y)


def crossing(points: list[list[int]], beats: float) -> tuple[list[list[int]], dict]:
    """A picture that travels, for the beats it is up: from the left edge, as fast as reaches the right edge at the end. The scroll
    folds a frame at the edge, so a picture still up when it gets there would be bent back over itself."""
    xs = [p[0] for p in points]
    room = 390 - (max(xs) - min(xs) - 330)
    turn = room / (beats * BEAT) / 140               # 128 scrolls about 84 units a second, 255 about 1060 (tools/render_video.py)
    return art.shift(points, dx=-330 - min(xs)), {9: max(128, min(255, int(128 + 127 * (turn - .6) / 7)))}


# --- the score -------------------------------------------------------------------------------------------------------------------

class Score(motion.Score):
    """The cue list, plus this song's moves. A frame that has no room, or a list that has no time, is left out and noted in
    `missed`, which a test keeps empty."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, DARK)
        self.rows, self.missed = rows, []

    def space(self, at: float) -> int:
        """The most points a frame landing then may have and still leave SPARE seconds."""
        last = self.last(at)
        if last is None:
            return motion.POINT_LIMIT
        writes = int((at - last.at - show.COMMAND_GAP_SECONDS - SPARE) / motion.WRITE_SECONDS + 1e-6)
        return max(0, min(motion.POINT_LIMIT, (writes * motion.WRITE_BYTES - motion.FRAME_BYTES) // motion.POINT_BYTES))

    def pic(self, n: float, beat: float, label: str, points, move: dict | None = None, text: str | None = None, least: float = 1.0, **tags):
        """One picture, whole on bar n + beat."""
        at, room = bar(n, beat), self.space(bar(n, beat))
        if len(points) > room:
            if room < least * len(points):
                self.missed.append(f"{where(at)}: {label} ({len(points)} points, room for {room})")
                return None
            points = motion.hard_fit(points, room)
        return self._add(show.frame(at, label, points, move or {8: 146, 11: 80}), text=text, **tags)

    def said(self, n: int, beat: float) -> str | None:
        return token(self.rows, (n, beat))

    def named(self, n: int, beat: float, label: str, name: str, k: int = 0, colors: tuple = NIGHT, frame: list | None = None,
              scheme: str = "white", move: dict | None = None):
        """A picture with the word that is sung under it, if the page has that word; else the picture alone, bigger."""
        word, extra = self.said(n, beat), frame or []
        if word:
            small = P(name, k, colors, 130, y=96) + extra
            room = self.space(bar(n, beat)) - len(small)
            if room >= motion.floor_cost(word, "Futural") * 1.15:
                return self.pic(n, beat, f"{label}, and its word", small + letters(word, scheme, min(room, 76), 150, -165, 270), {11: 116}, text=word)
        return self.pic(n, beat, label, P(name, k, colors, 215) + extra, move)

    def steps(self, n: float, beat: float, label: str, events: list[tuple], beats: float, **tags):
        """A Program list from [(16th it starts on, spec)], every cut on the tenth of a second nearest its own time. Slot one is
        a tenth of the last step, since a list opens on its second."""
        edges = [round(10 * s * BEAT / 4) for s, _ in events] + [round(10 * beats * BEAT)]
        made = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (_, (g, p, ch)), a, b in zip(events, edges, edges[1:])]
        g, p, t, ch = made[-1].group, made[-1].picture, made[-1].seconds, made[-1].channels
        made = [Scene(g, p, .1, dict(ch)), *made[:-1]] + ([Scene(g, p, round(t - .1, 1), dict(ch))] if t > .15 else [])
        return self.list(n, beat, label, made, **tags)

    def list(self, n: float, beat: float, label: str, scenes: list[Scene], **tags):
        at = bar(n, beat)
        cue, last = show.program(at, label, scenes), self.last(at)
        chained = last is not None and show.is_program(last)
        if last is not None and at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < show.COMMAND_GAP_SECONDS + SPARE:
            self.missed.append(f"{where(at)}: {label} (no time to send the list)")
            return None
        return self._add(cue, scenes=scenes, **tags)

    def kit(self, n: int, label: str, shapes: tuple, colors: tuple = (GREEN, WHITE), beats: float = 4, beat: float = 0, snare=None, **more):
        """Beams cut on the drums: the next shape on every kick of the bar, a star in the accent colour on every snare."""
        first, last = round(4 * beat), round(4 * (beat + beats))
        star, events, i = snare or spec(motion.STAR12, size=0), [], 0
        for s in sorted({first, *KICKS, *SNARES}):
            if not first <= s < last:
                continue
            if s % 16 in SNARES:
                g, p, ch = star
                events.append((s - first, (g, p, {"rotate": 236, "zoom": 190, **ch, "color": colors[1]})))
            else:
                g, p, ch = shapes[i % len(shapes)]
                events.append((s - first, (g, p, {"color": colors[0], **more, **ch})))
                i += 1
        return self.steps(n, beat, label, events, beats, kit=True)

    def wail(self, n: int, beats: float = 1.5, k: int = 0, color: int = RED):
        """The alarm: one beam that goes up as the synth slides up, holds as it holds, and falls when it falls."""
        turn = (lambda a: a) if k % 2 == 0 else (lambda a: 64 - a)
        one = lambda a, **ch: spec(motion.LINE, color=color, rotate=turn(a), **ch)
        glide = [(0, one(62)), (.6, one(52)), (1.2, one(42)), (1.8, one(32, zoom=205))]
        if beats > 2:         # the whole gesture, alone in the intro: a hold, a fall, another hold, another fall
            glide += [(4.2, one(40)), (4.8, one(48, vmove=170)), (12.2, one(56)), (12.8, one(64, vmove=150))]
        else:
            glide += [(3, one(44)), (3.7, one(56)), (4.4, one(64, vmove=190))]
        return self.steps(n, 0, f"the wail: the alarm beam rises, holds and falls ({n})", glide, beats, wail=True)

    def swell(self, n: int, beats: float = 1.5, colors: tuple = (GREEN, WHITE), beat: float = 0):
        """The noise that rises through the last bar of a section: a cone that opens faster and faster."""
        sizes = (190, 130, 70, 0)
        return self.steps(n, beat, f"the swell: a cone opening ({n})", [(4 * beats * (i / 4) ** .8, spec(motion.RING if i % 2 else motion.SAW_RING, "arcs",
                          size=z, color=colors[i % len(colors)], rotate=200 + 8 * i)) for i, z in enumerate(sizes)], beats)

    def look(self, n: float, beat: float, name: str, colors: tuple = NIGHT, beats: float = 2, k: int = 0, move: dict | None = None):
        """A look from the shared library: its first step."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors, k=k)[0]
        if step.scenes:
            return self.list(n, beat, name, step.scenes, look=name)
        got = {i: v for i, v in step.motion.items() if i != 5} if move is None else move
        if not any(got.get(i, 0) >= 128 for i in range(6, 12)):
            got = {**got, 11: 140}
        points = motion.hard_fit(step.points, self.space(bar(n, beat))) if name.startswith("logo:") else step.points
        return self.pic(n, beat, name, points, got, look=name)

    def strike(self, n: int, label: str, shapes: tuple, colors: tuple, beats: float, dark: float | None = None, **more) -> None:
        """A drop: dark, then the whole graphic at once on the downbeat, cut on the drums."""
        self.dark(bar(n) - (DARK if dark is None else dark), f"blackout before bar {n}")
        self.kit(n, label, shapes, colors, beats, **more)


# --- the song -------------------------------------------------------------------------------------------------------------------

X, Y3, BARS, FAN, VEE, SIDES, RAIL = (spec(p, zoom=175, rotate=r) for p, r in (
    (motion.X, 158), (motion.Y3, 210), (motion.BARS, 64), (motion.FAN5, 52), (motion.VEE, 64), (motion.SIDES, 170), (motion.RAILS, 64)))
SCAN = spec(motion.BARS, rotate=64, hmove=220)
FLOOR = spec(motion.BARS, rotate=32, vmove=220)
HOUR = spec(motion.HOURGLASS, rotate=196, zoom=170)
BOX = spec(motion.BOX, rotate=214, zoom=200)
WHEEL = spec(motion.PINWHEEL, rotate=232, zoom=180)
DIAL = spec(motion.SAW_RING, "arcs", rotate=226, zoom=170)
EYE = spec(motion.IRIS, "arcs", rotate=222, zoom=165)
RING = spec(motion.RING, "arcs", hmove=190, vmove=215, rotate=180)


def _casing(s: Score) -> None:
    """Bars 0-7, all haze. A torch, then two; the light spreads with the organ; the tape stop drops it. Then the wail, twice, with
    the first wires between, and a crackle of radio before the drums."""
    s.dark(-1.0, "dark")
    s.steps(0, 0, "haze: one torch beam comes on and looks round the room", [(0, spec(motion.LINE, color=GREEN, rotate=140, hmove=150))], 4)
    s.look(1, 0, "haze:searchlights", ("white", "green"))
    s.look(2, 0, "reel:corner_beams", NIGHT)
    s.look(2, 2, "haze:three_planes", ("white", "green"))
    s.steps(3, 0, "haze: the organ figure climbs, a blade a step", [(i * 1.5, spec((motion.VEE, motion.Y3, motion.FAN5, motion.STAR8)[i // 2], color=(GREEN, WHITE)[i % 2],
            rotate=(64, 52)[i % 2], zoom=170, hmove=170)) for i in range(8)], 3)
    s.steps(3, 3, "haze: the tape stops: the beam sinks and is gone", [(0, spec(motion.X, color=WHITE, rotate=48)), (.7, spec(motion.X, color=GREEN, rotate=40, size=60)),
            (1.3, spec(motion.LINE, color=GREEN, rotate=20, size=110)), (1.9, spec(motion.LINE, color=GREEN, rotate=6, size=180)), (2.5, OFF)], 1)
    s.wail(4, 4)
    s.pic(5, 0, "haze: three wires, wall to wall", web(3, ("green",)), {7: 146})
    s.look(5, 2, "haze:harp_sweep", NIGHT)
    s.wail(6, 4, k=1)
    s.steps(7, 0, "haze: a ceiling and a floor of light", [(0, spec(motion.RAILS, color=GREEN, rotate=64, vmove=180)), (3, spec(motion.SIDES, color=GREEN, rotate=64, hmove=180))], 1.4)
    s.steps(7, 1.4, "haze: a radio crackles", [(.7 * i, OFF if i % 3 == 2 else spec((motion.ZIGZAG, motion.BARS)[i % 2], color=(WHITE, GREEN)[i % 2], rotate=(64, 50, 40, 58)[i % 4],
            hmove=235, wave=160)) for i in range(7)], 1.2)


def _torchlight(s: Score) -> None:
    """Bars 8-23, verse one: what each line names, found by a torch."""
    s.strike(8, "THE DRUMS: a white star kicks the dark open", (Y3, X, SCAN), (GREEN, WHITE), 1.35)
    _web(s, 8, "creep", 1.4)
    s.pic(8, 2.54, "line 1: the floor plan, the spot marked", P("heist_floor_plan", 1, TORCH, 250), {11: 90})
    s.pic(9, .05, "line 2: a burglar's mask with horns", lit_by(0, "heist_horned_mask"), {11: 130})
    s.pic(9, 1.04, "line 2: a magnifying glass over the small print", P("magnifier", 0, TORCH, 230), {6: 150, 11: 70})
    ring, x, y = torch(1)
    s.pic(9, 2.4, "the mark, found by the torch", art.shift(brand.knot("green", size=210, budget=34), dx=x, dy=y) + ring, {11: 110}, look="logo:knot_torchlit")
    s.kit(10, "beams on the drums: blades and a scan", (FAN, SCAN, Y3), beats=1.3)
    s.pic(10, 1.35, "line 3: the town across the river", P("heist_river_town", 1, TORCH, 280), {11: 130})
    s.look(10, 2.56, "haze:scissor_planes", NIGHT)
    s.pic(11, 1.1, "line 4: a liner starts to go down", lit_by(2, "heist_sinking_liner", 0, TORCH, 150), {11: 150})
    s.pic(11, 2.3, "line 4: nearly gone", P("heist_sinking_liner", 1, TORCH, 270), {11: 160})
    s.wail(12, 1.3)
    s.pic(12, 1.4, "line 5: a top hat and a wand", P("heist_top_hat", 0, TORCH, 230), {8: 158})
    s.named(12, 2.53, "line 5: the hat empty, sparks", "heist_top_hat", 1, TORCH)
    s.pic(12, 3.6, "line 5: a puff of smoke where he was", P("poof", 1, TORCH, 300), {6: 160, 11: 120})
    s.pic(13, 1.42, "line 6: the pitch: bat and ball", lit_by(1, "baseball", 0, TORCH, 150), {11: 110})
    s.look(13, 2.6, "geo:star_9_4", NIGHT)
    bubble = P("bubble", 0, TORCH, 180) + icons.icon("question", 0, NIGHT, 88, y=30, turn=180)
    s.pic(14, .1, "line 7: a speech bubble, its question mark upside down", bubble, {11: 100})
    s.look(14, 1.2, "haze:laser_harp", NIGHT)
    s.pic(14, 2.4, "line 7: a Spanish guitar", P("spanish_guitar", 1, TORCH, 270), {8: 152, 11: 80})
    s.kit(15, "beams on the drums: hourglasses", (HOUR, X, BOX), beats=1.1)
    s.pic(15, 1.2, "line 8: two of them talking", P("bubble", 1, TORCH, 260), {11: 120})
    s.pic(15, 2.22, "line 8: all of it a tangle", P("scribble", 0, ("green",), 250), {6: 176, 11: 90})
    s.look(15, 3.2, "haze:gateway", ("white", "green"))
    s.pic(16, .92, "line 9: sand running", lit_by(3, "hourglass", 0, TORCH, 150), {8: 150, 11: 70})
    s.pic(16, 2.24, "line 9: and run out", P("hourglass", 2, TORCH, 270), {8: 162, 11: 60})
    _dial(s, 17, .51)
    s.pic(17, 2.1, "line 10: the dial, a click further round", P("heist_safe", 2, TORCH, 250), {8: 148, 11: 60})
    s.look(17, 3.3, "haze:beam_sweep", NIGHT)
    s.pic(18, .75, "line 11: three strangers with question marks for heads", P("stranger", 2, TORCH, 280), {8: 158})
    s.named(18, 2.12, "line 11: the record goes round", "record", 1, TORCH, move={6: 190})
    s.pic(19, .15, "line 12: up he pops in the torchlight", lit_by(0, "peek", 0, TORCH, 160), {8: 156})
    s.pic(19, 1.15, "line 12: a note", P("note", 1, TORCH, 260), {8: 172, 11: 90})
    s.pic(19, 2.17, "line 12: the takings", P("cash", 1, TORCH, 260), {6: 160, 11: 90})
    s.wail(20, 1.9)
    s.pic(20, 2.03, "line 13: two portraits: spot the difference", P("spot_the_difference", 0, TORCH, 280), {8: 148})
    s.kit(21, "beams on the drums: a slow wheel", (WHEEL, HOUR, FAN), beats=1.2)
    s.pic(21, 1.25, "line 14: a heart, small", P("heart", 0, ("red", "white"), 190), {8: 165})
    s.pic(21, 2.8, "line 14: the heart as it used to be: twice the size, in rays", P("heart", 1, ("red", "white"), 230) + motion.rays_round(8, "white", 262, 325), {8: 150, 11: 90})
    s.pic(22, .55, "line 15: a face on a phone", P("smartphone", 1, TORCH, 280) + P("laugh", 0, ("green", "white"), 88, y=14), {8: 152})
    s.look(22, 1.7, "haze:triangle_corridor", NIGHT)
    s.pic(22, 2.7, "line 15: a plane, going the long way", *crossing(P("airliner", 1, TORCH, 270), 2.14))
    s.pic(23, .84, "line 16: hearts in the one colour the line names", _hearts(0), {8: 150, 11: 70})
    s.pic(23, 2.5, "line 16: a helmet", P("greek_helmet", 1, TORCH, 250), {8: 158, 11: 80})


def _web(s: Score, n: int, pose: str, beat: float, colors: tuple = ("red",)) -> None:
    """The motif: this drop's wires with the burglar in them (wires alone, sweeping, at a drop drawn for haze)."""
    wires = web(WEB[n], colors, n)
    if n in HAZE_DROPS:
        s.pic(n, beat, f"the web: {WEB[n]} wires, sweeping in the haze", wires, {8: 176}, web=WEB[n])
    else:
        s.pic(n, beat, f"the web: {WEB[n]} wires, the burglar in them ({pose})", wires + B(pose, size=230), {8: 148, 11: 60}, web=WEB[n])


def _dial(s: Score, n: int, beat: float) -> None:
    """The safe's dial, over a word if the page has it."""
    number = s.said(n, beat)
    points = P("heist_safe", 1, TORCH, 270)
    if number:
        points = P("heist_safe", 1, TORCH, 170, y=110) + letters(number, "green", 44, 180, -195)
    s.pic(n, beat, "line 10: the safe, its dial turning", points, {11: 112}, text=number)


def _hearts(k: int) -> list[list[int]]:
    """Violet hearts out of a phone (the show's only violet): 0 three round it, 1 rising out of an envelope."""
    some = [P("heart", 1, ("purple",), z, x, y) for x, y, z in (((-210, 150, 80), (205, 190, 95), (215, -120, 70)), ((-150, 200, 85), (30, 235, 70), (190, 180, 95)))[k % 2]]
    base = P("smartphone", 0, TORCH, 250) if k % 2 == 0 else P("envelope", 1, TORCH, 210, y=-110)
    return [p for part in (base, *some) for p in part]


def _the_case(s: Score) -> None:
    """Bars 24-31, the hook, the first time: he reaches; a foot finds a wire; he calls; two of them come."""
    s.pic(24, 0, "five wires, bare, on the downbeat", web(5, ("red", "white")), {7: 168})
    s.pic(24, 1.9, "hook, line 1: he reaches for the stone in its case", B("reach", size=235, x=-120) + P("heist_display_case", 0, NIGHT, 200, x=185, y=-30), {11: 130})
    s.kit(25, "beams on the drums: bars and blades", (SCAN, VEE, FLOOR), beats=1.7)
    s.pic(25, 1.8, "hook, line 2: a foot over a wire", P("heist_tripwire_step", 0, WIRED, 270), {11: 125})
    s.pic(25, 2.8, "hook, line 2: and on it", P("heist_tripwire_step", 1, ("white", "red"), 290), {11: 170})
    s.look(26, .1, "reel:gate", ("red", "white"))
    s.pic(26, 1.59, "hook, line 3: the walkie-talkie", P("heist_walkie_talkie", 1, TORCH, 260), {8: 156})
    s.pic(26, 3.1, "hook, line 3: calling, two rings", P("heist_walkie_talkie", 2, NIGHT, 290), {11: 175})
    s.look(27, .1, "haze:searchlights", NIGHT)
    s.pic(27, 2.1, "hook, line 4: two of the crew, on tiptoe", *crossing(_pair(0, size=270), 1.9))
    s.wail(28, 1.8)
    s.pic(28, 1.9, "hook, line 5: he reaches again: the glass comes up", B("reach", size=235, x=-120) + P("heist_display_case", 1, NIGHT, 200, x=185, y=-30) + rails(0), {11: 135})
    s.kit(29, "beams on the drums: the box he is in", (BOX, SIDES, RAIL), beats=2.3)
    s.pic(29, 2.4, "hook, line 6: a tight spot: down among five wires", B("duck", size=250, y=-20) + web(5, ("red",), 1), {8: 146, 11: 60})
    s.kit(30, "beams on the drums: fans", (FAN, Y3, X), beats=1.5)
    s.named(30, 1.6, "hook, line 7: a telephone", "telephone", 1, TORCH, move={11: 150})
    s.look(30, 2.45, "haze:ceiling_and_floor", NIGHT)
    s.swell(31, 1.5)
    ring, x, y = torch(1)
    s.pic(31, 1.65, "hook, line 8: one of them, alone in the light", B("stand", size=165, x=x, y=y) + ring, {8: 150})


def _pair(k: int, colors: tuple = TORCH, size: float = 290) -> list[list[int]]:
    return icons.render(_crew(k), colors, size)


def _second_voice(s: Score) -> None:
    """Bars 32-35, the drums out: a cat burglar in the other sense. Red and white from here."""
    s.dark(bar(31, 2.75), "dark as the second voice comes in")
    s.look(32, .3, BUILTINS[32], TORCH)
    s.pic(33, 2.37, "line 26: eyes, wide", P("eyes", 0, ("white", "red"), 310), {11: 190})
    s.pic(34, .4, "line 27: pockets inside out", P("turned_pockets", 0, WIRED, 250), {8: 150, 11: 60})
    s.pic(34, 1.45, "line 27: the liner again, bow first", P("heist_sinking_liner", 1, WIRED, 280), {11: 160})
    s.look(34, 2.8, "logo:wall_beam", ("red", "white"), move={7: 150})
    s.pic(35, 1.2, "line 28: a night sky", P("moon", 0, WIRED, 250), {11: 90})


def _tripwires(s: Score) -> None:
    """Bars 36-51, the drums back: the crossing. What each line names, between red wires."""
    s.strike(36, "THE DRUMS BACK: red bars, a white star on the snare", (FLOOR, X, SCAN), (RED, WHITE), 1.35)
    _web(s, 36, "duck", 1.4)
    s.pic(36, 2.6, "line 29: a cross face", P("mood_face", 0, WIRED, 240), {8: 162})
    s.pic(37, .35, "line 30: a throw of the dice", P("dice", 0, WIRED, 230) + rails(0), {6: 165})
    s.pic(37, 1.77, "line 30: a stopwatch, waiting", P("stopwatch", 1, WIRED, 230) + rails(1), {6: 150})
    s.look(37, 2.85, "haze:portal", ("red", "white"))
    s.pic(38, .2, "line 31: asleep in a small bed", P("bed", 0, WIRED, 230), {11: 125})
    s.pic(38, 2.06, "line 31: a house, and land to the horizon", _acres(), {11: 145})
    s.kit(39, "beams on the drums: red fans", (FAN, WHEEL, VEE), (RED, WHITE), 1.1)
    s.pic(39, 1.2, "line 32: a boxing ring, ropes shaking", P("boxing_ring", 1, WIRED, 270), {11: 160})
    s.pic(39, 2.22, "line 32: a spray can, spraying", P("heist_spray_can", 1, WIRED, 260), {8: 156})
    s.kit(40, "beams on the drums: bars closing", (SIDES, RAIL, SCAN), (RED, WHITE), 1.8)
    s.pic(40, 1.9, "line 33: ears shut", P("ear", 1, WIRED, 250), {8: 152})
    s.pic(40, 3.05, "line 33: he tiptoes past", B("creep2", size=300), {9: 130, 11: 70})
    s.look(41, .4, "haze:helix_storm", ("red", "white"))
    s.named(41, 1.8, "line 34: a coin, spinning", "coin", 0, WIRED, move={8: 200})
    s.kit(42, "beams on the drums: sawteeth", (DIAL, Y3), (RED, WHITE), 1.4)
    s.pic(42, 1.55, "line 35: a price tag", P("heist_price_tag", 0, WIRED, 260), {8: 150, 11: 80})
    s.pic(42, 2.9, "line 35: slashed", P("heist_price_tag", 1, ("white", "red"), 280) + rails(1), {11: 150})
    s.look(43, .3, "haze:ladder_climb", ("red", "white"))
    s.pic(43, 1.96, "line 36: a queue", P("heist_gift_queue", 0, WIRED, 310), {11: 155})
    s.pic(43, 3.05, "line 36: the box it is for", P("gift_box", 1, WIRED, 240), {8: 162})
    s.kit(44, "beams on the drums, from the snare", (X, WHEEL, FLOOR), (RED, WHITE), 1.9, beat=1)
    s.named(44, 3.19, "line 37: a padlock", "padlock", 0, WIRED, move={11: 80})
    s.kit(45, "beams on the drums, from the snare", (EYE, Y3, SCAN), (RED, WHITE), 1.6, beat=1)
    s.pic(45, 2.8, "line 38: a phone, struck through", P("smartphone", 2, WIRED, 270), {8: 165})
    s.look(46, .7, "logo:wall_corners", ("red", "white"), move={7: 160})
    s.pic(46, 2.1, "line 39: a cork goes", P("champagne", 1, WIRED, 260), {8: 150, 11: 110})
    s.pic(46, 3.27, "line 39: a bag, swinging", P("handbag", 1, WIRED, 240) + rails(0), {8: 160, 11: 60})
    s.look(47, .6, "reel:cross_curtain", ("red", "white"))
    s.pic(47, 1.92, "line 40: a record, spinning", P("record", 0, WIRED, 230), {6: 190})
    s.pic(47, 2.95, "line 40: a crown", P("crown", 0, WIRED, 230), {8: 172})
    s.pic(48, .05, "line 40: the crown lights up", P("crown", 1, ("red", "white"), 260), {11: 160}, least=.8)
    s.pic(48, 2.14, "line 41: he ducks under the wires", B("duck", size=250, y=-90) + web(5, ("red",), 2), {8: 148, 11: 60})
    s.pic(48, 3.1, "line 41: the heat comes up", P("flame", 1, ("red", "white"), 260), {11: 190})
    s.look(49, .4, "haze:light_sheet_sweep", ("red", "white"))
    s.pic(49, 1.83, "line 42: an ear to the wall", P("ear", 1, WIRED, 280) + rails(0), {8: 150})
    s.named(49, 3.8, "line 43: claw marks", "heist_claw_marks", 0, WIRED, scheme="red", move={11: 120})
    s.look(50, .9, "haze:beam_sweep", ("red", "white"))
    s.pic(50, 2.17, "line 43: a hood and a scythe", P("heist_hooded_scythe", 0, WIRED, 290), {8: 148})
    s.pic(50, 3.2, "line 43: it swings", P("heist_hooded_scythe", 1, WIRED, 300), {8: 172})
    s.kit(51, "beams on the drums, from the snare", (X, BOX, DIAL), (RED, WHITE), 1.3, beat=1)
    s.pic(51, 2.4, "line 44: a hand held up: far enough", P("hand", 1, WIRED, 270) + rails(1), {8: 152})


def _acres() -> list[list[int]]:
    """A small house on a very wide lawn, the rows of it running to the horizon."""
    rows = [(1, [[-330, -40], [330, -40]])] + [(1, [[x * .3, -40], [x, -320]]) for x in (-320, -160, 0, 160, 320)] + [(1, [[-330, -120], [330, -120]])]
    return P("lit_house", 0, WIRED, 105, y=50) + icons.render(rows, WIRED, 100)


def _the_vault(s: Score) -> None:
    """Bars 52-59, the hook again. Four bars with no drums, in goggles, at the vault; then over the wires and down a rope; the
    song stops dead, and so does the light."""
    s.steps(52, .2, "one green sheet, hardly moving", [(0, spec(motion.LINE, color=GREEN, rotate=136, vmove=140))], 2)
    s.pic(52, 1.9, "hook, line 1: he reaches for the dial", B("reach", size=235, x=-130) + P("heist_safe", 0, NIGHT, 165, x=165, y=10), {11: 60})
    s.look(53, .1, "logo:knot_target", ("green", "white"), move={6: 150})
    s.pic(53, 1.8, "hook, line 2: footprints left behind", P("footsteps", 0, TORCH, 280), {11: 60})
    s.pic(53, 2.9, "hook, line 2: in the light", P("footsteps", 1, ("green", "red"), 300), {11: 110})
    s.pic(54, .3, "goggles down", P("heist_night_goggles", 0, NIGHT, 300), {11: 70})
    s.pic(54, 1.6, "hook, line 3: the phone off its hook", P("telephone", 1, NIGHT, 260), {11: 130})
    s.pic(54, 3.1, "hook, line 3: goggles: they look the other way", P("heist_night_goggles", 1, ("green", "white"), 310), {11: 90})
    s.pic(55, 1.55, "hook, line 4: the crew again, the other foot", _pair(1, NIGHT), {11: 90})
    s.strike(56, "THE DRUMS BACK, and the wail over them", (spec(motion.LINE, rotate=42, zoom=190), X, spec(motion.LINE, rotate=22, zoom=190)), (RED, WHITE), 1.7)
    _web(s, 56, "over", 1.85)
    s.kit(57, "beams on the drums: the wires swing", (HOUR, FLOOR, X), (RED, WHITE), 2.3)
    rope = motion.segs([((0, 325), (0, 170))], "green")
    s.pic(57, 2.4, "hook, line 6: a tight spot: upside down on a rope", B("hang", size=230, y=0) + rope + web(7, ("red",), 1), {8: 148, 11: 60})
    s.kit(58, "beams on the drums: fans", (FAN, SIDES, WHEEL), (GREEN, WHITE), 1.4)
    s.pic(58, 1.55, "hook, line 7: ringing", P("smartphone", 1, NIGHT, 290), {11: 160})
    s.pic(58, 2.45, "hook, line 7: the call is answered", P("heist_walkie_talkie", 1, TORCH, 280), {11: 120})
    s.swell(59, 1.4)
    ring, x, y = torch(0)
    s.pic(59, 1.5, "hook, line 8: one of them, caught in the light", B("freeze", size=165, x=x, y=y) + ring, {11: 80})
    s.dark(bar(59, 2.42), "the song stops: nothing")


def _on_camera(s: Score) -> None:
    """Bars 60-75, verse three: the same trick again, now on the guard's screen."""
    cam = camera
    s.kit(60, "EVERYTHING BACK: nine wires' worth of beams", (X, FAN, HOUR), (GREEN, WHITE), 1.9)
    s.look(60, 2.04, BUILTINS[60], NIGHT)
    s.pic(61, 3.69, "line 55: an arena, its lights swinging", P("heist_arena_lights", 0, TORCH, 270) + cam(0), {11: 150})
    s.pic(62, 1.5, "line 56: everything turns round", P("repeat", 0, NIGHT, 270) + web(9, ("red",)), {6: 160}, web=9)
    s.pic(62, 3.0, "line 56: everyone he knows", P("people", 1, TORCH, 280) + cam(1), {11: 150})
    s.look(63, .1, "geo:horizon_grid_run", NIGHT)
    s.pic(63, 1.97, "line 57: the stone, cut three ways", [p for x in (-200, 0, 200) for p in P("gem", 0, TORCH, 98, x=x)] + cam(2), {8: 150})
    s.pic(63, 3.7, "line 57: something growing", P("sprout", 2, NIGHT, 270) + cam(3), {11: 135})
    s.pic(64, 1.26, "line 58: a head in a spin", P("thinking_head", 1, TORCH, 280), {8: 160})
    s.pic(64, 2.93, "line 58: a small house", P("lit_house", 0, TORCH, 240) + cam(0), {10: 140})
    s.look(65, .6, "logo:knot_viewfinder", ("white", "green"), move={8: 150})
    s.pic(65, 1.97, "line 59: its door open", P("lit_house", 1, NIGHT, 250), {8: 156})
    s.named(65, 3.14, "line 59: a breath in", "lungs", 1, NIGHT, move={11: 150})
    s.look(66, .6, "haze:light_sheet_sweep", NIGHT)
    s.pic(66, 2.0, "line 60: a shirt on the line", P("shirt", 0, TORCH, 250) + cam(1), {11: 155})
    s.pic(66, 3.0, "line 60: sprayed fresh", P("heist_spray_can", 1, NIGHT, 250), {8: 160}, least=.9)
    s.pic(67, .45, "line 61: a high top", P("high_top", 0, TORCH, 240) + cam(2), {11: 150})
    s.look(67, 1.5, "haze:harp_sweep", NIGHT)
    s.pic(67, 2.75, "line 61: a wedge of cheese", P("cheese_wedge", 0, TORCH, 270), {8: 158})
    s.pic(68, .3, "line 62: a car, small, passing", *crossing(P("lowrider", 0, TORCH, 210), 1.25))
    s.pic(68, 1.55, "line 62: revving", P("lowrider", 1, TORCH, 260), {11: 190}, least=.9)
    s.pic(68, 2.95, "line 62: a bigger one, its lights on", P("car_front", 1, TORCH, 300) + cam(3), {11: 155})
    s.look(69, .5, "reel:corner_beams", NIGHT)
    s.pic(69, 1.94, "line 63: hands together, light over them", P("praying", 1, TORCH, 270) + cam(0), {11: 145})
    s.pic(69, 3.15, "line 63: friends", P("people", 2, NIGHT, 290), {8: 152})
    s.look(70, .5, "haze:scissor_planes", NIGHT)
    s.named(70, 2.14, "line 64: a screen as wide as the wall", "heist_wide_screen", 0, NIGHT, move={11: 60})
    s.pic(70, 3.3, "line 64: the film starts", P("heist_wide_screen", 1, TORCH, 320), {11: 155})
    s.look(71, .4, "geo:nested_squares", NIGHT)
    s.pic(71, 2.1, "line 65: a bed too short", P("heist_long_legs", 0, TORCH, 300) + cam(1), {10: 140})
    s.wail(72, 1.9, k=1)
    s.pic(72, 2.04, "line 66: the two portraits: one has changed", P("spot_the_difference", 1, TORCH, 280), {8: 150})
    s.kit(73, "beams on the drums, from the snare", (WHEEL, SCAN, FAN), (GREEN, WHITE), 1, beat=1)
    s.pic(73, 2.1, "line 67: eyes, looking up", P("eyes", 0, TORCH, 270, y=-60) , {11: 155}, least=.9)
    s.pic(73, 3.1, "line 67: a crown out of reach", P("crown", 0, NIGHT, 200, y=120), {8: 170}, least=.8)
    s.pic(74, .55, "line 68: the face on the phone again", P("smartphone", 1, NIGHT, 280) + P("laugh", 1, ("white", "green"), 88, y=14), {8: 156}, least=.9)
    s.pic(74, 2.3, "line 68: the plane, over again", *crossing(P("airliner", 0, TORCH, 270), 2.51))
    s.pic(75, .81, "line 69: hearts out of an envelope", _hearts(1), {8: 150, 11: 70})


def _the_stone(s: Score) -> None:
    """Bars 76-83, the hook for the last time: he has it, and it splits the light."""
    six = lambda name, k, size, **how: P(name, k, SPECTRUM, size, each=True, **how)
    prism = lambda *g: tuple((a, b, {**ch, "color": OWN, "flow": 225}) for a, b, ch in g)
    s.dark(bar(76) - 1.12, "blackout before bar 76")
    s.kit(76, "THE STONE: every colour at once, cut on the drums", prism(WHEEL, FAN, EYE), (OWN, OWN), 1.7, snare=spec(motion.STAR12, flow=240))
    s.pic(76, 1.9, "hook, line 1: the stone in his hand, twelve wires of colour out of it", B("reach", size=230, x=-110, y=-20) + P("gem", 0, ("white", "cyan"), 74, x=128, y=112)
          + web(12, SPECTRUM, 1), {11: 135}, web=12)
    s.kit(77, "rainbow: rings and wheels on the drums", prism(RING, WHEEL, DIAL), (OWN, OWN), 1.7, snare=spec(motion.STAR8, flow=240))
    s.pic(77, 1.8, "hook, line 2: twelve wires, and nobody in them", web(12, SPECTRUM, 2) + motion.radial(12, SPECTRUM), {6: 170})
    s.look(77, 3.2, "logo:knot_rainbow", SPECTRUM, move={8: 150})
    s.pic(78, 1.0, "rainbow: a star of thirty beams", motion.radial(30, SPECTRUM), {6: 215})
    s.pic(78, 2.0, "hook, line 3: calling, in every colour", six("heist_walkie_talkie", 2, 290), {8: 156})
    s.pic(78, 3.1, "hook, line 3: a phone, ringing off the wall", six("smartphone", 1, 290), {8: 160, 11: 90}, least=.9)
    s.pic(79, .75, "rainbow: fans from the corners", motion.corner_fans(4, SPECTRUM), {7: 185})
    s.pic(79, 2.2, "hook, line 4: the crew, dancing off with it", *crossing(icons.render(_crew(0), SPECTRUM, 270, each=True), 1.8), least=.85)
    s.wail(80, 1.2, k=1)
    s.look(80, 1.3, BUILTINS[80], SPECTRUM)
    s.kit(82, "rainbow: the way out, on the drums", prism(HOUR, WHEEL, X), (OWN, OWN), 1.4, snare=spec(motion.STAR12, flow=240))
    s.pic(82, 1.45, "hook, line 7: the van, its door open", *crossing(six("heist_getaway_van", 0, 250), .95))
    s.pic(82, 2.4, "hook, line 7: rays off the stone", P("gem", 0, ("white", "cyan"), 170) + motion.rays_round(4, "yellow", 250, 325), {8: 170})
    s.swell(83, 1.4, (RED, motion.GOLD, GREEN, motion.CYAN, motion.BLUE, motion.VIOLET))
    s.pic(83, 1.5, "hook, line 8: he runs, the sack full of light", *crossing(icons.render(burglar("run", True), SPECTRUM, 270, each=True), 2.5))


def _away(s: Score) -> None:
    """Bars 84-88, nobody singing. The alarm once more behind them, the van, the credits, the empty case, dark."""
    s.wail(84, 1.4)
    s.pic(84, 1.5, "the van, gone", *crossing(P("heist_getaway_van", 1, TORCH, 250), 2.5))
    first, second = (name.strip().upper() for name in ARTIST.split(","))
    credit = letters(first, "white", 70, 135, 105) + letters(second, "green", 84, 120, -105)
    s.pic(85, 0, "credit: the artists, two bars", credit, {11: 110}, text=f"{first} {second}")
    s.pic(87, 0, "the title over an empty case", P("heist_display_case", 2, NIGHT, 125, y=-165) + letters(SIGN, "white", 100, 170, 125, 300), {11: 112}, text=SIGN)
    s.dark(bar(88), "end")


SCORE = (_casing, _torchlight, _the_case, _second_voice, _tripwires, _the_vault, _on_camera, _the_stone, _away)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded (`missed` lists anything there was no time to send)."""
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda cue: cue.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    if "--slots" in sys.argv:
        print(slot_report())
    elif "--missed" in sys.argv:
        print("\n".join(score().missed + score("").missed) or "nothing was left out")
    else:
        for cue in cues("" if "--ours" in sys.argv else None):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack or 0:+.2f}  {cue.label}")
