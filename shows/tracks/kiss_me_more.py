"""Kiss Me More - Doja Cat, SZA. Two small planets fall for each other.

The file: 208.613 s decoded (the row says 208.666), the single version.

Grid, measured on this file. 111.000 BPM; bar n starts at 0.394 + 2.1622 n seconds.
  - Tempo: folding the kick, snare and hat onsets of the whole song, the peak is at 111.00 and 110.98 / 111.02 are both worse.
  - Phase: the high-band attack of the drums sits at 0.395 s into the beat in bars 12-27, 28-43, 44-59, 64-75 and 76-91 alike
    (0.3946 to 0.3954): no drift over 170 s.
  - Downbeat: the bass plays a four-bar loop whose root returns on the same beat from bar 0 to bar 91, the snare is on beats 2 and
    4, and the full drums and bass enter exactly on bars 12, 28, 44, 64 and 76. In the last bar of a section (27, 43, 59, 75
    and 91) the bass drops out for two beats. That is this song's version of a riser.
  - The song is all eight-bar halves. Bars 12-19, 44-51 and 76-83 are one chorus (their voices correlate 0.64-0.95 with one
    another, at offsets of exactly 32 and 64 bars), and so are 20-27, 52-59 and 84-91.

    bars     time      what plays                             what is on the wall
    0-3      0:00.4    guitar alone                           aqua: one beam, a ring in orbit, a comet (built-in)
    4-11     0:09.0    first voice over the guitar            two planets far apart; what they do on their dates
    12-19    0:26.3    DROP. chorus 1, first half             pink and white. The gap is wide: KISS
    20-27    0:43.6    chorus 1, second half                  the A-Knot signs itself, then a second one the same
    28-43    1:00.9    verse 1                                pink and aqua: a shop window of sweets and silly things
    44-51    1:35.5    DROP. chorus 2, first half             aqua and white. The gap has halved: KISS ME
    52-59    1:52.8    chorus 2, second half                  HAZE: beams sign, copy, ripple, sing; a tunnel (built-in)
    60-63    2:10.1    verse 2 (second voice), bass thinned   the night side: violet and blue
    64-75    2:18.8    DROP (small). verse 2, bass back       gold comes in with the money and the grail
    76-83    2:44.7    DROP AND PEAK. chorus 3, first half    THEY TOUCH. The rainbow, the only one: KISS ME MORE
    84-91    3:02.0    chorus 3, second half                  pink, aqua and gold: the two of them, settled
    92-96    3:19.3    guitar alone                           DOJA CAT, SZA, KISS ME MORE under the two planets, dark

The motif is the pair of planets (`kissing_planets`: a pink one with a ring, a smaller aqua one). It begins the song far apart and
comes back at every call before a chorus as two tiny circles, asking, with a gap that shrinks each time (GAPS); then a breath of
dark, then the hit. They get their faces when they are close, and touch once, on bar 76. The title grows with them, a word a
chorus (`_title`). Every sung line gets the thing it names, whole on its measured onset. Nothing is drawn that you
would not put on a birthday card: lines that flirt or curse get a sweet, a star or a beam.

What is its own: candy colours (the laser's purple is the pink), round things (planets, rings, sweets), sheets and posts of light
as a frame round small pictures, and a whole chorus half (bars 52-59) acted by beams in the haze, one move for each line.

Credits: DOJA CAT (bar 92), SZA (bar 93), the title (bar 95).

Where the words go: the median of the four-bar loop was taken away from the spectrogram and the onsets of what is left were read
off (AT). The synced page from the web runs loose against this file (about 1.1 s early to 2.1 s late), so it was used for the order
of the lines only. The rapped lines are one to a bar, starting half a beat in: checked in bars 66, 67, 69 and 70, which end on the
same tail at the same beat. Pictures on a second word inside a line sit on a strong measured onset, but WHICH word that is, is an
estimate (good to about half a beat). The words themselves stay on the user's page (music/kiss-me-more-lyrics.txt); a
few harmless ones are recognised by fingerprint and join their picture. Without the page every picture is still there.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, library, motion as m
from ..lyrics import parse_lyrics
from ..motion import BLUE, CYAN, GOLD, RAINBOW, VIOLET, WHITE, spec

TITLE = "Kiss Me More (feat. SZA)"
ARTIST = "Doja Cat, SZA"
CREDITS = ("DOJA CAT", "SZA", "KISS ME MORE")
AUDIO = "music/kiss-me-more.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "kiss-me-more-lyrics.txt"
DURATION = 208.613

BPM = 111.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.394
G = m.Grid(BPM)

SECTIONS = [(-1, "guitar"), (4, "first voice"), (12, "chorus 1"), (20, "chorus 1: signed"), (28, "verse 1"), (44, "chorus 2"),
            (52, "chorus 2: haze"), (60, "verse 2: night side"), (64, "verse 2: bass back"), (76, "chorus 3: THEY TOUCH"),
            (84, "chorus 3: settled"), (92, "credits")]
CHORUS = (12, 44, 76)
DROPS = (12, 44, 64, 76)
PEAK, PEAK_END = 76, 84                       # the rainbow lives here and nowhere else
DRUMS = (12, 92)                              # the band plays
HAZE = (52, 60)                               # eight bars led by beams
BUILTINS = ((2, 4, "prog:animation_a:23"), (58, 59.8, "prog:animation_a:46"))      # comet, hexagon tunnel
GAPS = (150, 88, 34)                          # between the two tiny circles at each call
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
PINK, AQUA = "purple", "cyan"


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR + 1e-6
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first), 'guitar')}"


# --- where the voice is: (bar, beat) of each line's onset, measured ---------------------------------------------------
# Roles in the page's own order. call: the bracketed question before a chorus. a: first half of a chorus (two sung lines and the
# bracketed answer between them). b: second half. v1, v2: the rapped lines, one to a bar.

def _positions() -> dict[str, tuple[float, float]]:
    at = {"i0": (4, 1.16), "i1": (6, 0.94), "i2": (8, 0.97), "i3": (10, 0.47)}
    for p, c in enumerate(CHORUS):
        at[f"call{p}"] = (c - 1, 2.0)
        at |= {f"a{p}.0": (c, 2.44), f"a{p}.1": (c + 3, 2.0), f"a{p}.2": (c + 4, 2.46)}
        if p == 2:
            at["aside"] = (83, 1.41)
        late = 0.66 if p == 2 else 0          # the third time the singer hangs back on the second line
        at |= {f"b{p}.0": (c + 8, 0.0), f"b{p}.1": (c + 9, 2.0 + late), f"b{p}.2": (c + 11, 0.07),
               f"b{p}.3": (c + 12, 0.0), f"b{p}.4": (c + 13, 2.0 + late), f"b{p}.5": (c + 15, 0.06)}
        if p == 0:
            at |= {f"v1.{k}": (28 + k, b) for k, b in enumerate(
                (0.38, 0.46, 0.43, 0.40, 0.36, 0.52, 0.33, 0.38, 0.53, 0.57, 0.54, 0.54, 0.53, 0.55, 0.46, 0.56))}
        if p == 1:
            at |= {f"v2.{k}": (n, b) for k, (n, b) in enumerate((
                (60, 0.65), (61, 0.56), (62, 0.42), (63, 0.48), (64, 0.50), (65, 0.56), (66, 0.55), (67, 0.59), (68, 0.50),
                (69, 0.54), (70, 0.49), (71, 0.57), (72, 0.74), (73, 0.58), (74, 0.38)))}
    return at


AT = _positions()
ROLES = tuple(AT)
ANSWERED = {"v2.4": 2.56}                     # this line comes in on a drop: its picture waits for the strong word on this beat

# Words of the page that may join their picture: {role: (sha256 of the lowered word, first 12)}. Not spelt out here.
KEYWORDS: dict[str, str] = {
    "i1": "55f444d50e5a",
    "b0.1": "814e6bcc4167",
    "b0.3": "82a3537ff0db",
    "v1.1": "6a581ee90118",
    "a1.0": "a57cf9eaf908",
    "a1.2": "e8b22d83b417",
    "v2.5": "8babd4397cfc",
    "v2.1": "55ea09e5715d",
    "v2.12": "aa33996d60e8",
    "b2.1": "686f746a95b6",
    "b2.4": "814e6bcc4167",
}


def _print(word: str) -> str:
    return hashlib.sha256(word.lower().encode()).hexdigest()[:12]


def lyrics_source() -> str:
    return LYRICS_FILE.read_text(encoding="utf-8") if LYRICS_FILE.is_file() else ""


def page_words(lyrics: str | None = None) -> dict[str, str]:
    """{role: its word} for the KEYWORDS the page really has on that line."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics)
    lines = [line for _, group in sections for line in group]
    if len(lines) == len(ROLES) + 1:            # the page's own first line, artist and title
        lines = lines[1:]
    out = {}
    for role, line in zip(ROLES, lines):
        for word in re.findall(r"[A-Za-z]+", line.text):
            if _print(word) == KEYWORDS.get(role):
                out[role] = word.upper()
    return out


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    said = page_words(lyrics)
    return "\n".join(f"  {role:6} {n:3d}:{b:4.2f}  {bar(n, b):7.2f}  {said.get(role, '') if words else 'word' if role in said else ''}"
                     for role, (n, b) in AT.items())


# --- pictures of this song's own (strokes in a box of -100..100, y up; roles 0 main, 1 accent, 2 white) -----------------

_arc, _all = icons.arc, icons.arrange


def _ringed(x: float, y: float, r: float, tilt: float = 18, n: int = 12, reach: float = 1.75) -> list:
    """A planet with a ring: the ring passes in front below and is hidden behind above."""
    return [(0, _arc(x, y, r, r, 90, 450, n))] + _all([(2, _arc(0, 0, r * reach, r * 0.42, 158, 382, 8))], turn=tilt, dx=x, dy=y)


def ring_planet(k: int = 0) -> list:
    """The pink one by herself: 0 leaning one way, 1 the other, with a small star each time."""
    x = (66, -66)[k % 2]
    return _ringed(0, 0, 54, (18, -18)[k % 2], 14) + [(1, [[x - 12, 78], [x + 12, 78]]), (1, [[x, 66], [x, 90]])]


def _shut_eyes(x: float, y: float, r: float, lean: float) -> list:
    """Two closed, happy eyes and a small smile, set towards the side `lean`."""
    x += lean * r
    return [(2, _arc(x - r * 0.3, y + r * 0.12, r * 0.18, r * 0.16, 200, 340, 2)),
            (2, _arc(x + r * 0.3, y + r * 0.12, r * 0.18, r * 0.16, 200, 340, 2)), (2, _arc(x, y - r * 0.24, r * 0.2, r * 0.16, 200, 340, 2))]


def kissing_planets(k: int = 0) -> list:
    """The two of them: 0 far apart, 1 nearer, 2 nearer still, 3 close enough to have faces, 4 touching, rays from where they meet."""
    k %= 5
    if k < 3:
        d, turn = ((138, 24), (112, -20), (88, 10))[k]
        r0, r1 = 30, 21
        pair = _ringed(-d * 0.46, 0, r0) + [(1, _arc(d * 0.54, 0, r1, r1, 90, 450, 10)),
                                            (1, _arc(d * 0.54 - 6, 5, 6, 6, 90, 450, 4))]
        return _all(pair, turn=turn)
    r0, r1 = 44, 33
    d = (88, r0 + r1)[k - 3]
    x0, x1 = -d * 0.46, d * 0.54
    pair = _ringed(x0, 0, r0, -34, reach=1.42) + [(1, _arc(x1, 0, r1, r1, 90, 450, 12))]
    pair += _shut_eyes(x0, 0, r0, 0.28) + _shut_eyes(x1, 0, r1, -0.24)
    if k == 4:
        mid = x0 + r0
        pair += [(2, [[mid + 26 * math.sin(a), 44 + 10 * math.cos(a)], [mid + 60 * math.sin(a), 44 + 50 * math.cos(a)]])
                 for a in (-0.7, 0.0, 0.7)]
    return pair


def lipstick(k: int = 0) -> list:
    """A lipstick: 0 in its case, 1 wound up, with a glint."""
    up = (0, 26)[k % 2]
    out = [(1, [[-26, -90], [26, -90], [26, -16], [-26, -16], [-26, -90]]), (2, [[-19, -16], [-19, 6], [19, 6], [19, -16]]),
           (0, [[-14, 6], [-14, 34 + up], [14, 60 + up], [14, 6]])]
    return out + ([(2, [[44, 66], [70, 66]]), (2, [[57, 53], [57, 79]])] if k % 2 else [])


def lollipop(k: int = 0) -> list:
    """A lollipop: a disc with a swirl on a stick; 1 the swirl a third of a turn on."""
    swirl = [[(6 + 6.2 * i) * math.cos(math.radians(120 * (k % 2) + 62 * i)), 30 + (6 + 6.2 * i) * math.sin(math.radians(120 * (k % 2) + 62 * i))]
             for i in range(8)]
    return [(0, _arc(0, 30, 60, 60, 90, 450, 14)), (2, swirl), (1, [[0, -30], [0, -98]])]


def corn(k: int = 0) -> list:
    """A cob of corn in its husk; 1 leaning, kernels the other way."""
    rows = [(0, [[-17, y], [17, y + (8 if k % 2 else -8)]]) for y in (-8, 20, 48)]
    cob = [(0, [[-24, -50], [-28, 20], [-16, 70], [0, 92], [16, 70], [28, 20], [24, -50]])] + rows
    husk = [(1, [[0, -96], [-44, -48], [-52, 14], [-20, -40], [0, -60], [20, -40], [52, 14], [44, -48], [0, -96]])]
    return _all(cob + husk, turn=(-12, 14)[k % 2])


def scissors(k: int = 0) -> list:
    """Scissors: 0 open, 1 shut."""
    a = (26, 8)[k % 2]
    out = []
    for s, role in ((1, 0), (-1, 1)):
        blade = [(role, [[0, -10], [0, 94]]), (role, [[0, -10], [0, -38]]), (role, _arc(0, -62, 21, 25, 90, 450, 8))]
        out += _all(blade, turn=s * a)
    return out


def tooth(k: int = 0) -> list:
    """A back tooth, smiling; 1 with a glint."""
    out = [(0, [[-34, -84], [-20, -30], [0, -18], [20, -30], [34, -84], [54, -20], [66, 40], [44, 76], [0, 62], [-44, 76], [-66, 40],
                [-54, -20], [-34, -84]]), (1, _arc(0, 20, 22, 14, 200, 340, 3)), (1, [[-20, 38], [-20, 30]]), (1, [[20, 38], [20, 30]])]
    return out + ([(2, [[62, 84], [92, 84]]), (2, [[77, 69], [77, 99]])] if k % 2 else [])


def signature(k: int = 0) -> list:
    """A pen signing its name in loops: one loop further on each step, and underlined on the last."""
    n = (10, 17, 24, 24)[k % 4]
    line = [[-90 + 5.4 * i + 13 * math.sin(math.tau * i / 6), -22 + 24 * math.cos(math.tau * i / 6)] for i in range(n + 1)]
    x, y = line[-1]
    pen = [(1, [[x, y], [x + 8, y + 22], [x + 48, y + 88], [x + 64, y + 78], [x + 24, y + 12], [x, y]])]
    return _all([(0, line)] + pen + ([(2, [[-92, -62], [40, -62]])] if k % 4 == 3 else []), dx=-10)


def cookie(k: int = 0) -> list:
    """A cookie with chips; 1 a bite out of it."""
    chips = [(1, _arc(x, y, 8, 8, 90, 450, 4)) for x, y in ((-34, 26), (-8, -40), (-42, -22), (8, 8), (34, -26))]
    if k % 2 == 0:
        return [(0, _arc(0, 0, 78, 78, 90, 450, 16)), *chips]
    return [(0, _arc(0, 0, 78, 78, 80, 372, 13) + [[52, 8], [48, 30], [28, 36], [24, 58], [13.5, 76.8]]), *chips]


def kiss_booth(k: int = 0) -> list:
    """A fairground booth with a striped awning and a heart on its counter; 1 the heart has floated up."""
    awning = [[-84, 44], [-68, 88], [68, 88], [84, 44], [62, 32], [42, 44], [21, 32], [0, 44], [-21, 32], [-42, 44], [-62, 32], [-84, 44]]
    heart = _all([(1, icons.heart(0)[0][1][::2])], scale=0.2, dy=(-6, 12)[k % 2])
    return [(0, awning), (0, [[-68, 34], [-68, -90], [68, -90], [68, 34]]), (0, [[-68, -32], [68, -32]]), *heart]


def cupcake(k: int = 0) -> list:
    """A cupcake with a cherry; 1 with a candle lit."""
    out = [(1, [[-50, -14], [-36, -88], [36, -88], [50, -14]]), (1, [[-14, -18], [-10, -86]]), (1, [[14, -18], [10, -86]]),
           (0, [[-60, -14], [-66, 8], [-46, 20], [-46, 38], [-24, 46], [0, 72], [24, 46], [46, 38], [46, 20], [66, 8], [60, -14], [-60, -14]])]
    return out + ([(2, [[0, 72], [0, 92]]), (2, [[0, 94], [-6, 102], [0, 114], [6, 102], [0, 94]])] if k % 2 else [(2, _arc(0, 82, 10, 10, 270, 630, 6))])


def goblet(k: int = 0) -> list:
    """A golden cup; 1 shining."""
    out = [(0, [[-52, 74], [-46, 24], [-22, -4], [-8, -14], [-8, -58], [-36, -80], [36, -80], [8, -58], [8, -14], [22, -4], [46, 24], [52, 74], [-52, 74]]),
           (1, [[-40, 42], [40, 42]])]
    rays = [(2, [[x, 86], [x * 1.45, 106]]) for x in (-44, 0, 44)]
    return out + (rays if k % 2 else [])


icons.add({
    "ring_planet": icons.Icon(ring_planet, 2, {11: 60}, "a planet with a ring, leaning one way, then the other"),
    "kissing_planets": icons.Icon(kissing_planets, 5, {11: 50}, "two small planets drift together until they touch"),
    "lipstick": icons.Icon(lipstick, 2, {8: 150}, "a lipstick, wound up on the second step"),
    "lollipop": icons.Icon(lollipop, 2, {11: 70}, "a lollipop, its swirl turning"),
    "corn": icons.Icon(corn, 2, {11: 90}, "a cob of corn, rocking"),
    "scissors": icons.Icon(scissors, 2, {11: 60}, "scissors open, then shut"),
    "tooth": icons.Icon(tooth, 2, {11: 70}, "a tooth, then its glint"),
    "signature": icons.Icon(signature, 4, {11: 50}, "a pen signs in loops, a loop further each step"),
    "cookie": icons.Icon(cookie, 2, {11: 70}, "a cookie, then a bite out of it"),
    "kiss_booth": icons.Icon(kiss_booth, 2, {11: 60}, "a fairground booth, its heart floating up"),
    "cupcake": icons.Icon(cupcake, 2, {11: 60}, "a cupcake with a cherry, then a candle"),
    "goblet": icons.Icon(goblet, 2, {8: 150}, "a golden cup, then shining"),
}, {"ring_planet": (2, {"space", "calm"}), "kissing_planets": (3, {"space", "love"}), "lipstick": (2, {"fashion"}),
    "lollipop": (2, {"food", "sweet"}), "corn": (2, {"food", "funny"}), "scissors": (2, {"thing"}), "tooth": (2, {"funny"}),
    "signature": (2, {"writing"}), "cookie": (2, {"food", "sweet"}), "kiss_booth": (2, {"love", "party"}),
    "cupcake": (3, {"food", "party", "sweet"}), "goblet": (2, {"gold", "thing"})})

P = icons.icon


def word(text: str, scheme: str, budget: int, height: float = 150, width: float = 290, y: float = 0, font: str = "Futural") -> list:
    return m.lettering(text, font, scheme, height, y=y, budget=budget, width=width)


def two_dots(gap: float, r: float = 30) -> list:
    """The call: two tiny circles and the gap between them. Nothing else on the wall."""
    x = gap / 2 + r
    parts = [(0, _arc(-x, 0, r, r, 0, 360, 8)), (1, _arc(x - 0.2 * r, 0, r * 0.8, r * 0.8, 180, 540, 7))]
    return icons.render(parts, (PINK, AQUA), 100)


def planet_hit(k: int, colors: tuple) -> list:
    """What a chorus lands on: long beams from the middle and the pair in front of them, as near as they have got.
    About 40 points, so there is room for the dark that leads it."""
    r0, r1, d = ((66, 46, 250), (76, 54, 180), (92, 70, 162))[k]
    x0, x1 = -d * 0.46, d * 0.54
    pair = icons.render([(0, _arc(x0, 0, r0, r0, 0, 360, 8)), (1, _arc(x1, 0, r1, r1, 180, 540, 8))],
                        (PINK, AQUA) if k < 2 else ("red", "cyan"), 100)
    beams = []
    for i in range(10):                       # longest up and down, where the pair is not in the way
        a = math.radians(18 + 36 * i)
        near = 1 / math.hypot(math.cos(a) / 236, math.sin(a) / 118)
        beams += m.segs([((near * math.cos(a), near * math.sin(a)), (328 * math.cos(a), 328 * math.sin(a)))], colors[i % len(colors)])
    return beams + pair


def posts(color: str) -> list:
    """Two uprights: the frame round a small picture, so that light fills the room as well."""
    return m.segs([((-318, -300), (-318, 300)), ((318, 300), (318, -300))], color)


def rails(color: str) -> list:
    return m.segs([((-300, 314), (300, 314)), ((300, -314), (-300, -314))], color)


def corners(color: str) -> list:
    """Four short beams pointing in from the corners."""
    return m.segs([((s * 326, t * 326), (s * 224, t * 224)) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], color)


# --- the score --------------------------------------------------------------------------------------------------------

GAP = 0.425                                   # seconds between a cue landing and the next one starting to go out (0.3 + slack)


class Score(m.Score):
    """One frame per picture, whole on its moment. Whatever there is no time to send is noted in `missed` (a test keeps it empty)."""

    def __init__(self, said: dict[str, str]) -> None:
        super().__init__(G, bar, 0.72)
        self.said, self.missed = said, []

    def room(self, at: float) -> int:
        before = [c.at for c in self.cues if c.at < at - 1e-6]
        writes = int((at - max(before) - GAP) / m.WRITE_SECONDS) if before else 40
        return max(0, min(152, (writes * m.WRITE_BYTES - m.FRAME_BYTES) // m.POINT_BYTES))

    def pic(self, n: float, beat: float, what: str, points: list, motion: dict, role: str | None = None, names: tuple = (),
            text: str | None = None, extra: list = (), least: float = 0.72) -> show.Cue | None:
        """Points whole on bar n + beat. `extra` (a frame of beams) goes on only if there is room."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < least * len(points):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        if extra and len(points) + len(extra) <= room:
            points = list(extra) + points
        if DRUMS[0] <= n < DRUMS[1] and set(motion) == {11}:       # the wave runs faster while the band plays
            motion = {11: min(215, motion[11] + (85 if text else 95))}
        return self.picture(what, [(at, points)], motion, text=text, role=role, names=names)

    def tell(self, role: str, what: str, name: str, k: int, colors: tuple, motion: dict, size: float = 220, extra: list = (),
             scheme: str = "champagne", each: bool = False, **how) -> show.Cue | None:
        """The picture of a line on that line's onset; with its word under it if the page has one."""
        n, beat = AT[role]
        said = self.said.get(role)
        if said:
            pic = P(name, k, colors, size * 0.62, y=112, each=each, **how)
            room = self.room(bar(n, beat))
            letters = word(said, scheme, 10 ** 6, 130, 285, y=-150)
            if len(pic) + m.cost(said, "Futural") * 1.05 <= room:
                return self.pic(n, beat, f"{what}, a word under it", pic + m.shape_fit(letters, room - len(pic)), {11: 50}, role,
                                (name,), text="(page)")
        return self.pic(n, beat, what, P(name, k, colors, size, each=each, **how), motion, role, (name,), extra=extra)

    def look_at(self, n: float, beat: float, look: str, colors: tuple, what: str, role: str | None = None) -> None:
        """One of the library's drawn looks, landing on bar n + beat."""
        for cue in library.LIBRARY[look].cues(bar(n, beat), grid=G, beats=4, colors=colors):
            cue.label, cue.id = what, look
            self._add(cue, text=None, role=role, names=(look,) if role else (), **({"lands": [(cue.at, 0, "whole")]} if role else {}))

    def lit(self, n: float, label: str, specs: list, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat; a list too long to send in time keeps every other step."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 3:
                self.missed.append(f"{where(at)}: {label} (no time for the list)")
                return None
            specs = specs[::2]

    def rise(self, n: float, beat: float, label: str, lit, beats: float) -> None:
        scenes = G.riser(lit, beats, 0.3, 0.1)
        self._add(show.program(bar(n, beat), label, scenes), scenes=scenes)

    def land(self, n: int, label: str, points: list, motion: dict) -> None:
        """The hit on a chorus's downbeat, straight after the call: the frame is dark first and whole on the beat."""
        cue = self.slam(n, label, points, motion)
        cue.lands, cue.names, cue.role = [(bar(n), len(cue.points) - 1, "whole")], ("planets",), None


def _call(s: Score, p: int) -> None:
    """The question before a chorus: the two circles, tiny, with the gap they have got to."""
    n, beat = AT[f"call{p}"]
    s.pic(n, beat, f"The call: two tiny circles, {('a long way', 'a little way', 'a breath')[p]} apart", two_dots(GAPS[p]), {11: 24},
          f"call{p}", ("two circles",))


def _title(s: Score, p: int, n: int, beat: float = 0) -> None:
    """The title, a word more each chorus."""
    if p == 0:
        s.pic(n, beat, "Title: 'KISS' in white and pink", word("KISS", "white", 40, 250, 270), {11: 70}, text="KISS", extra=rails(PINK))
    elif p == 1:
        s.pic(n, beat, "Title: 'KISS ME' in aqua and white", word("KISS ME", "aqua", 70, 200, 312), {11: 90}, text="KISS ME", extra=rails(PINK))
    else:
        s.pic(n, beat, "Title: 'KISS / ME MORE', a colour a letter", m.stacked(["KISS", "ME MORE"], "Futural", "rainbow", 118, scale=0.98),
              {11: 60}, role="aside", text="KISS ME MORE")


# --- the song -----------------------------------------------------------------------------------------------------------

def _guitar(s: Score) -> None:
    s.dark(-1.0, "dark")
    s.look_at(0, 0, "reel:single_beam", (AQUA,), "Guitar: ONE aqua beam, bending")
    s.look_at(0, 2, "haze:light_sheet_sweep", (AQUA, "white"), "Guitar: sheets of light roll up the room")
    s.lit(1, "Guitar: a ring in orbit", [spec(m.RING, "arcs", color=CYAN, size=60, hmove=140, vmove=220)], 4)
    s.look(2, BUILTINS[0][2], label="Built-in: a comet crosses", hold=2 * BAR)


def _first_voice(s: Score) -> None:
    c = (PINK, AQUA, "white")
    s.tell("i0", "First voice, line 1: the two planets, far apart", "kissing_planets", 0, c, {8: 145}, 290)
    s.pic(5, 1.07, "First voice, line 1: a heart in a ring of posts", P("heart", 1, (PINK, "white"), 210), {8: 145}, "i0", ("heart",), extra=posts(AQUA))
    s.tell("i1", "First voice, line 2: two speech bubbles", "bubble", 1, (PINK, AQUA), {11: 50}, 240)
    s.pic(6, 2.94, "First voice, line 2: the moon", P("moon", 0, ("white", AQUA), 240), {8: 140}, "i1", ("moon",))
    s.pic(7, 1.0, "First voice: three birds, off home", P("birds", 0, (AQUA, "white"), 260), {9: 140, 11: 40}, names=("birds",))
    s.look_at(7, 2.5, "haze:rolling_swell", (AQUA, PINK), "First voice: a swell of aqua light")
    s.tell("i2", "First voice, line 3: the two of them, arms round each other", "embrace", 0, (PINK, AQUA), {11: 60}, 260, extra=posts("white"))
    s.pic(8, 3.51, "First voice, line 3: closer, a heart over them", P("embrace", 1, (PINK, AQUA), 270), {11: 80}, "i2", ("embrace",), extra=posts("white"))
    s.pic(9, 2.0, "First voice, line 3: the planets, nearer", P("kissing_planets", 1, c, 290), {8: 150}, "i2", ("kissing_planets",))
    s.tell("i3", "First voice, line 4: a cartoon pair of lips", "lips", 0, (PINK, "white"), {11: 90}, 290, extra=rails(AQUA))
    s.rise(10, 2.5, "Riser: rings close in, faster and faster", lambda i: spec(m.RING, "arcs", color=(CYAN, VIOLET)[i % 2], size=max(0, 150 - 25 * i), zoom=200), 2.0)
    s.dark(bar(11, 0.6), "the band stops: dark")


# Per pass of the chorus's first half: colours, then the pictures (what, icon, step, motion) for: line 1, line 1b, the two
# exclamations, the bracketed answer, line 2, line 2b.
LOOKS = (
    ((PINK, "white"), (
        ("a bicycle, no hands", "bicycle", 1, {8: 145}), ("dice, thrown", "dice", 1, {6: 160}), ("an exclamation mark", "exclaim", 1, {8: 200}),
        ("the scales, tipping", "scales", 1, {8: 155}), ("two people, arms round each other", "embrace", 1, {8: 150}),
        ("a mirror ball", "mirror_ball", 0, {6: 175}), ("sparkles", "sparkles", 0, {6: 180}))),
    ((AQUA, "white"), (
        ("a balloon, let go", "balloon", 1, {11: 90}), ("two empty hands", "hands", 0, {11: 160}), ("a comic-book burst", "shock", 1, {6: 185}),
        ("an atom", "atom", 1, {8: 175}), ("a heart in two hands", "heart_in_hands", 1, {11: 90}),
        ("a couple, twirling", "couple", 1, {8: 180}), ("sparkles, the other way", "sparkles", 1, {6: 210}))),
    (SIX, (
        ("three friends, waving", "people", 1, {11: 90}), ("a paper plane", "paper_plane", 1, {9: 180, 11: 60}), ("a comic-book burst", "shock", 1, {6: 190}),
        ("the stars join up into a heart", "constellation", 1, {8: 170}), ("THE KISS, close: the two planets touching, eyes shut", "kissing_planets", 4, {11: 60}),
        ("the mirror ball in every colour", "mirror_ball", 1, {6: 190}), ("sparkles in every colour", "sparkles", 1, {6: 215}))),
)


def _chorus(s: Score, p: int) -> None:
    c, (colors, pics) = CHORUS[p], LOOKS[p]
    peak, name = p == 2, f"Chorus {p + 1}"
    a, b = ((VIOLET, WHITE), (CYAN, WHITE), (VIOLET, CYAN))[p]
    side = (AQUA, PINK, "yellow")[p]
    _call(s, p)
    s.land(c, f"{name.upper()}: {('the planets and ten beams', 'nearer: the planets and ten beams', 'THEY TOUCH: a rainbow star behind them')[p]}",
           planet_hit(p, (colors, colors, SIX)[p]), {6: (205, 215, 225)[p]})

    def pic(i: int, role: str | None, n: float, beat: float, size: float, extra: list = ()) -> None:
        what, icon, k, motion = pics[i]
        if role and AT[role] == (n, beat):
            s.tell(role, f"{name}: {what}", icon, k, colors, motion, size, extra, ("dusk", "aqua", "rainbow")[p], each=peak)
        else:
            s.pic(n, beat, f"{name}: {what}", P(icon, k, colors, size, each=peak), motion, role, (icon,), extra=extra)

    pic(0, f"a{p}.0", c, 2.44, 250, posts(side))
    if peak:
        s.lit(c + 1, f"{name}: rings rushing out in every colour", m.rainbow(m.tunnel, 0), 4, beat=1)
    else:
        s.lit(c + 1, f"{name}: {('petals opening on the eighths', 'the camera iris and the swirl')[p]}", ((m.bloom, m.iris)[p])(a, b, p), 4, beat=1)
    pic(1, f"a{p}.0", c + 1, 2.94, 250)
    s.look_at(c + 2, 1.0, ("haze:fan_swing", "haze:searchlights", "reel:rainbow_star")[p], (colors[0], side), f"{name}: {('a fan swings', 'searchlights', 'a rainbow star')[p]}")
    pic(2, f"a{p}.0", c + 2, 2.46, 270)
    sweep = s.haze_drop == c
    s.look_at(c + 3, 0, "haze:beam_vortex" if sweep else "haze:scissor_planes", (side, "white"), f"{name}: {'a vortex of beams sweeps the room' if sweep else 'two planes cross'}")
    pic(3, f"a{p}.1", c + 3, 2.0, 260, posts(side))
    s.lit(c + 4, f"{name}: {('a fan thrown side to side', 'steps running sideways', 'the woven lattice in every colour')[p]}",
          m.rainbow(m.weave, 1) if peak else (m.fan_scan, m.ladder)[p](a, b, 1), 4, beat=0)
    pic(4, f"a{p}.2", c + 4, 2.46, (260, 260, 330)[p], posts(side) if not peak else [])
    if peak:
        s.look_at(c + 5, 0.5, "reel:curtain_rainbow", SIX, f"{name}: a curtain in every colour")
    else:
        s.look_at(c + 5, 0.5, ("reel:rails", "geo:nested_hexagons")[p], (side, "white"), f"{name}: {('two rails climb', 'hexagons, one in another')[p]}")
    pic(5, f"a{p}.2", c + 5, 2.52, 260, corners(side))
    pic(6, f"a{p}.2", c + 6, 2.44, 290)
    if peak:
        _title(s, 2, *AT["aside"])
    else:
        _title(s, p, c + 7, 0.6 * p)


def _signed(s: Score) -> None:
    """Bars 20-27. What the pen signs is the A-Knot; 'the same again' is a second one."""
    c = (PINK, "white")
    s.pic(20, 0, "Line 1: the A-Knot signs itself, one line", brand.knot("white", size=440, budget=60), {8: 150}, "b0.0", ("knot",), extra=rails(PINK))
    s.look_at(20, 3.0, "logo:knot_pair", (AQUA, PINK), "Line 1: the same again: two marks, side by side", "b0.0")
    s.tell("b0.1", "Line 2: a pair of cherries", "cherry", 0, (PINK, AQUA, "white"), {11: 110}, 260, extra=corners(AQUA))
    s.lit(22, "Line 2: sheets rippling, pink", m.liquid(VIOLET, 1), 4, beat=0)
    s.pic(22, 1.92, "Line 2: a note, singing", P("note", 0, (PINK, "white"), 240), {11: 150}, "b0.1", ("note",), extra=posts(AQUA))
    s.tell("b0.2", "Line 3: an arrow through a heart", "heart_arrow", 1, c, {8: 160}, 270, extra=corners(AQUA))
    s.pic(23, 2.08, "Line 3: birds, singing back", P("birds", 1, (AQUA, "white"), 290), {9: 175, 11: 60}, "b0.2", ("birds",), extra=posts(PINK))
    s.tell("b0.3", "Line 4: a pen signing in loops", "signature", 1, (PINK, AQUA, "white"), {11: 40}, 270)
    s.pic(24, 2.97, "Line 4: the same again, underlined", P("signature", 3, (AQUA, PINK, "white"), 285), {11: 50}, "b0.3", ("signature",))
    s.look_at(25, 0, "geo:star_8_3", (AQUA, PINK), "Line 5: an eight-pointed star tumbles")
    s.tell("b0.4", "Line 5: a cupcake", "cupcake", 0, (PINK, AQUA, "white"), {8: 165}, 250, extra=corners(AQUA))
    s.lit(26, "Line 5: beams on the off-beat, a pinwheel", m.pinwheel(VIOLET, WHITE, 1), 4, beat=0)
    s.pic(26, 1.92, "Line 5: a singer, arms wide", P("singer", 1, c, 230), {11: 110}, "b0.4", ("singer",))
    s.tell("b0.5", "Line 6: the ringed planet, leaning in", "ring_planet", 0, (PINK, AQUA, "white"), {11: 80}, 280)
    s.pic(27, 2.08, "Line 6: leaning the other way", P("ring_planet", 1, (PINK, AQUA, "white"), 300), {11: 120}, "b0.5", ("ring_planet",))


def _verse1(s: Score) -> None:
    """Bars 28-43, one rapped line to a bar. Pink and aqua. The line's thing on the line, then its answer or a bar of beams."""
    pa, ap, w = (PINK, AQUA, "white"), (AQUA, PINK, "white"), ("white", PINK, AQUA)
    t = lambda k, what, icon, step, colors, motion, size=240, extra=(): s.tell(
        f"v1.{k}", f"Verse 1, line {k + 1}: {what}", icon, step, colors, motion, size, extra, ("dusk", "aqua")[k % 2])

    def then(k: int, beat: float, what: str, icon: str, step: int, colors: tuple, motion: dict, size: float = 250, extra=()) -> None:
        s.pic(28 + k, beat, f"Verse 1, line {k + 1}: {what}", P(icon, step, colors, size), motion, f"v1.{k}", (icon,), extra=extra)

    t(0, "two rings, linked", "rings", 0, pa, {8: 150}, 250, posts("white"))
    s.lit(28, "Verse 1: circles in orbit, pink and aqua", m.orbit(VIOLET, CYAN, 0), 2, beat=2.5)
    t(1, "a cob of corn", "corn", 0, ("yellow", PINK), {11: 90}, 260)
    then(1, 2.54, "the corn rocks the other way", "corn", 1, ("yellow", AQUA), {11: 150}, 270)
    t(2, "a lollipop", "lollipop", 0, pa, {11: 90}, 260)
    then(2, 2.92, "its swirl turns", "lollipop", 1, ap, {6: 160}, 280)
    t(3, "a speech bubble", "bubble", 0, ap, {11: 70}, 250)
    then(3, 2.94, "a question mark, turning like a coin", "question", 0, pa, {8: 170}, 270, posts(AQUA))
    t(4, "two planets, nearer", "kissing_planets", 2, pa, {11: 80}, 290)
    then(4, 2.93, "scissors, snip", "scissors", 0, ("white", PINK), {11: 60}, 260)
    t(5, "a light bulb, thinking", "lightbulb", 0, w, {11: 60}, 240)
    then(5, 2.97, "it lights", "lightbulb", 1, ("yellow", "white"), {8: 165}, 260)
    t(6, "one finger up: just the one", "fingers", 0, pa, {11: 140}, 240, posts(AQUA))
    then(6, 2.88, "everybody looking", "eyes", 1, ap, {11: 110}, 300)
    t(7, "a burst of confetti", "confetti", 0, w, {11: 130}, 260)
    s.lit(35, "Verse 1: star after star after star", m.star_chase(VIOLET, WHITE, 0)[:8], 2, beat=2.5)
    t(8, "a door, shut", "door", 0, ap, {11: 40}, 250, posts(PINK))
    then(8, 2.08, "the door opens, light through it", "door", 1, ap, {11: 60}, 260, m.radial(8, ("yellow",), 320, 250))
    t(9, "a pen, signing", "signature", 2, ("white", PINK, AQUA), {11: 40}, 280)
    then(9, 2.76, "a tooth, and its glint", "tooth", 1, ("white", PINK, AQUA), {8: 155}, 250)
    t(10, "a cookie", "cookie", 0, ("yellow", PINK), {6: 145}, 250)
    then(10, 3.16, "a fairground booth with a heart on the counter", "kiss_booth", 0, ap, {8: 150}, 260)
    t(11, "something warm from the baker's", "pastry", 1, ("yellow", "white"), {11: 80}, 260)
    s.lit(39, "Verse 1: a scissor of beams opens and shuts", m.scissor(CYAN, VIOLET, 0), 2, beat=2.5)
    t(12, "a dinner plate, knife and fork", "dinner_plate", 0, ("white", AQUA), {11: 50}, 270)
    then(12, 3.32, "a cupcake with a candle in it", "cupcake", 1, (PINK, AQUA, "yellow"), {8: 170}, 230)
    t(13, "the Eiffel Tower", "eiffel_tower", 0, (AQUA, "white"), {8: 150}, 270, posts(PINK))
    then(13, 3.36, "two fingers up", "fingers", 1, pa, {8: 175}, 260)
    t(14, "a shooting star", "shooting_star", 1, ("white", AQUA), {9: 170, 11: 60}, 270)
    s.rise(42, 2.5, "Riser: the star and the pinwheel, faster and faster", lambda i: spec((m.STAR8, m.PINWHEEL)[i % 2], color=(VIOLET, CYAN)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230), 2.0)
    t(15, "a lipstick, wound up", "lipstick", 1, pa, {8: 160}, 250)


def _haze(s: Score) -> None:
    """Bars 52-59: the second half of chorus 2, acted by beams. One signs, another copies it, the room ripples, a harp sings."""
    h = lambda role, look, colors, what: s.look_at(*AT[role], look, colors, f"Haze: {what}", role)
    h("b1.0", "haze:beam_sweep", (AQUA, "white"), "beams sign across the room")
    s.look_at(52, 1.5, "haze:harp_sweep", (PINK, "white"), "Haze: a second hand joins in")
    s.look_at(52, 3.0, "haze:three_planes", (AQUA, PINK), "Haze: planes copy one another")
    s.look_at(53, 0.5, "haze:portal", (PINK, AQUA), "Haze: a door of light turns")
    h("b1.1", "haze:liquid_sky", (PINK, AQUA), "a liquid sky")
    s.look_at(54, 0, "haze:breathing_cone", (AQUA, PINK), "Haze: a cone, breathing")
    s.look_at(54, 1.92, "haze:laser_harp", (PINK, AQUA), "Haze: a harp of beams sings", "b1.1")
    h("b1.2", "haze:searchlights", (AQUA, "white"), "searchlights, reaching")
    s.look_at(55, 2.08, "haze:triangle_corridor", (PINK, "white"), "Haze: a corridor of triangles", "b1.2")
    h("b1.3", "haze:light_sheet_sweep", (PINK, AQUA), "sheets sign it again, upwards")
    s.look_at(56, 2.0, "haze:double_helix", (PINK, AQUA), "Haze: two strands, doing the same")
    s.look_at(57, 0, "haze:ceiling_and_floor", (AQUA, "white"), "Haze: a ceiling and a floor of light")
    h("b1.4", "haze:rolling_swell", (PINK, AQUA), "a swell rolls through")
    first, last, look = BUILTINS[1]
    s.look(first, look, label="Built-in: down a tunnel of hexagons", hold=(last - first) * BAR)
    for cue in s.cues[-1:]:
        cue.role, cue.names, cue.lands = "b1.5", (look,), [(cue.at, 0, "held")]


def _verse2(s: Score) -> None:
    """Bars 60-75, the second voice. The night side: violet, blue and white; gold when the grail and the money come."""
    pb, bw, gold = (PINK, "blue", "white"), ("blue", "white", PINK), ("yellow", "white", PINK)
    t = lambda k, what, icon, step, colors, motion, size=240, extra=(): s.tell(
        f"v2.{k}", f"Verse 2, line {k + 1}: {what}", icon, step, colors, motion, size, extra, ("royal", "champagne")[k in (6, 10, 12, 14)])

    def then(k: int, n: int, beat: float, what: str, icon: str, step: int, colors: tuple, motion: dict, size: float = 250, extra=()) -> None:
        s.pic(n, beat, f"Verse 2, line {k + 1}: {what}", P(icon, step, colors, size), motion, f"v2.{k}", (icon,), extra=extra)

    t(0, "a coin, spinning", "coin", 0, gold, {8: 200}, 240)
    s.look_at(60, 2.5, "haze:gateway", ("blue", PINK), "Verse 2: a blue gateway, turning")
    t(1, "two hands, pushing", "hands", 0, bw, {11: 180}, 290)
    then(1, 61, 2.57, "a dial, its needle up", "speedometer", 1, (PINK, "white"), {11: 130}, 280)
    t(2, "three friends", "people", 0, bw, {11: 60}, 260)
    then(2, 62, 2.61, "a compass, no idea", "compass", 1, pb, {6: 170}, 270)
    t(3, "footprints, leaving", "footsteps", 0, ("white", "blue"), {9: 150}, 240)
    s.dark(bar(64) - 1.14, "blackout before bar 64")
    s.lit(64, "THE BASS IS BACK: a white star opens, then blue and violet", [
        spec(m.STAR12, color=WHITE, rotate=226), spec(m.WEDGES, color=BLUE, rotate=238), spec(m.PETALS, "arcs", color=VIOLET, rotate=214)], 1.5)
    s.pic(64, ANSWERED["v2.4"], "Verse 2, line 5: somebody in a cage", P("cage", 0, ("white", "blue"), 250), {8: 145}, "v2.4", ("cage",))
    t(5, "lungs, holding it", "lungs", 1, pb, {11: 60}, 260, posts("blue"))
    then(5, 65, 2.06, "and out", "lungs", 0, ("blue", PINK), {11: 130}, 210, posts(PINK))
    t(6, "a cookie, bitten", "cookie", 1, gold, {11: 70}, 250)
    then(6, 66, 2.46, "a golden cup, shining", "goblet", 1, gold, {8: 150}, 260)
    t(7, "a padlock", "padlock", 0, bw, {11: 50}, 240, posts(PINK))
    then(7, 67, 2.42, "a key, and it turns", "key", 1, gold, {8: 160}, 270)
    t(8, "a magnifying glass, looking about", "magnifier", 0, pb, {9: 140}, 230)
    s.lit(68, "Verse 2: searching: rails and boxes, blue and violet", m.rails(BLUE, VIOLET, 1), 2, beat=2.5)
    t(9, "half a moon", "moon", 1, ("white", "blue"), {11: 60}, 260)
    then(9, 69, 3.11, "a mask, not smiling", "mask", 1, pb, {8: 150}, 250)
    t(10, "a handbag, swinging", "handbag", 1, (PINK, "white"), {11: 120}, 240, posts("blue"))
    then(10, 70, 2.53, "bars of gold", "gold_bar", 1, gold, {11: 80}, 270)
    t(11, "a game controller", "gamepad", 1, bw, {11: 60}, 270)
    then(11, 71, 2.67, "a metronome, swinging", "metronome", 0, pb, {11: 160}, 250, posts("blue"))
    t(12, "banknotes", "cash", 0, gold, {11: 110}, 270)
    then(12, 72, 2.84, "the echo: more banknotes", "cash", 1, ("yellow", PINK), {8: 160}, 290)
    t(13, "a theatre mask, smiling", "mask", 0, pb, {11: 60}, 250)
    then(13, 73, 2.64, "the echo: a heart", "heart", 1, (PINK, "white"), {11: 120}, 250, posts("blue"))
    t(14, "a castle in the air", "fairy_castle", 0, ("white", PINK, "yellow"), {11: 60}, 260)
    s.rise(74, 2.6, "Riser: rings fly in on the planets, faster and faster", lambda i: spec((m.RING, m.STAR_RING)[i % 2], "arcs", color=(VIOLET, WHITE)[i % 2],
           size=max(0, 140 - 28 * i), rotate=200, zoom=220), 1.6)
    s.pic(75, 0.5, "Verse 2, line 15: a present, its lid coming off", P("gift_box", 1, (PINK, "white"), 230), {11: 90}, "v2.14", ("gift_box",))


def _settled(s: Score) -> None:
    """Bars 84-91: after the kiss. The first half's pictures come home in pink, aqua and gold, in pairs."""
    pa, gold = (PINK, AQUA, "white"), ("yellow", "white", PINK)
    s.pic(84, 0, "Line 1: the stars come out, one a letter", P("constellation", 0, ("yellow", "white"), 290), {6: 140}, "b2.0", ("constellation",))
    s.look_at(84, 3.1, "logo:knot_halo", ("white", "yellow"), "Line 1: the A-Knot in its halo", "b2.0")
    s.tell("b2.1", "Line 2: a lollipop, gold", "lollipop", 1, gold, {6: 150}, 270)
    s.look_at(86, 0.75, "geo:rose_3", (PINK, AQUA), "Line 2: a rose in one line, rippling")
    s.pic(86, 1.92, "Line 2: a note, gold", P("note", 1, gold, 260), {11: 150}, "b2.1", ("note",))
    s.tell("b2.2", "Line 3: two hands, a heart rising out of them", "heart_in_hands", 1, (PINK, "yellow"), {11: 70}, 280)
    s.pic(87, 2.08, "Line 3: birds, in a pair of posts", P("birds", 0, ("yellow", AQUA), 300), {9: 140, 11: 60}, "b2.2", ("birds",), extra=posts(PINK))
    s.look_at(88, 0, "logo:knot_hexagon", ("white", PINK), "Line 4: the A-Knot in a hexagon, turning", "b2.3")
    s.pic(88, 3.06, "Line 4: a pen, signing under it all", P("signature", 3, (PINK, "yellow", AQUA), 290), {11: 50}, "b2.3", ("signature",))
    s.tell("b2.4", "Line 5: cherries, gold", "cherry", 1, ("yellow", AQUA, "white"), {11: 120}, 270)
    s.look_at(90, 2.0, "geo:torus_3_7", (PINK, AQUA), "Line 5: a wreath, wound round and round")
    s.tell("b2.5", "Line 6: a blown kiss: a pair of lips and a small heart", "lips", 1, (PINK, "yellow"), {11: 80}, 290)
    s.pic(91, 2.08, "Line 6: the planets, close enough for faces", P("kissing_planets", 3, pa, 310), {11: 70}, "b2.5", ("kissing_planets",))


def _credits(s: Score) -> None:
    """Bars 92-96: the guitar again, and the thanks. Then the two planets, touching, over the title; dark."""
    s.pic(92, 0.8, "Credit: 'DOJA CAT', a planet over it", P("ring_planet", 0, (PINK, "white", "white"), 78, y=190) + word("DOJA CAT", "dusk", 90, 170, 305, y=-60),
          {11: 60}, text="DOJA CAT")
    s.pic(93, 2.4, "Credit: 'SZA', a small moon over it", P("moon", 1, (AQUA, "white"), 80, y=205) + word("SZA", "aqua", 60, 230, 270, y=-60), {11: 70}, text="SZA")
    s.pic(95, 0, "The title under the two planets, touching", P("kissing_planets", 4, (PINK, AQUA, "white"), 150, y=130) +
          word("KISS ME MORE", "aqua", 86, 110, 318, y=-150), {11: 40}, names=("kissing_planets",), text="KISS ME MORE")
    s.dark(bar(96, 0.6), "end")


SCORE = (_guitar, _first_voice, lambda s: _chorus(s, 0), _signed, _verse1, lambda s: _chorus(s, 1), _haze, _verse2, lambda s: _chorus(s, 2),
         _settled, _credits)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded."""
    s = Score(page_words(lyrics))
    s.haze_drop = random.Random(BPM).choice(CHORUS)          # one drop in three gets a haze sweep between its pictures
    for section in SCORE:
        section(s)
    return s


def steady(cues: list[show.Cue]) -> None:
    """No size pulse (cnf 5) anywhere: a frame here seldom lives a bar and a half, and would be caught as a dot. A frame left
    with no motion gets a gentle warp."""
    for cue in cues:
        if cue.kind == show.FRAME and cue.cnf and (cue.cnf[5] or not any(cue.cnf)):
            cue.cnf = list(cue.cnf)
            cue.cnf[5] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 60


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(sorted(score(lyrics).cues, key=lambda c: c.at))
    steady(built)
    return show.build(built)


if __name__ == "__main__":
    import sys
    pasted = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(pasted))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
