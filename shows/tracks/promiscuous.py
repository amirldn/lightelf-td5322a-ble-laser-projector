"""Promiscuous - Nelly Furtado, Timbaland. One rally, two players, and a net that comes down.

The file: 242.293 s decoded, the same as the row.

Grid, measured on this file. 114.301 BPM; bar n starts at 0.040 + 2.0997 n seconds.
  - The kick is on sixteenths 0, 3, 6 and 12 of every bar (beats 1, 1.75, 2.5 and 4). Against this grid the kicks sit within
    6 ms in every 16-bar block from bar 1 to bar 112: no drift. At 114.31 they are 17 ms out by bar 81.
  - The bar line: the bass is up on beats 1 and 2, nearly gone on beat 3, back on beat 4. That shape changes for the fuller chorus
    loop, and back, exactly on beat 1 of bars 17, 33, 49, 65, 81 and 97, sixteen bars apart. The last hit of the song is bar 113, beat 1.
  - The kick is left out on beat 1 of bars 45, 78 and 107. Those are the song's three held breaths, and the show takes them.

    bars      time      what plays                                  the match
    0         0:00.0    two people talking, no drums                a question from the left, a no from the right
    1-16      0:02.1    beat; verse 1                               first set. The net stands nearly as high as the players
    17-32     0:35.7    DROP. fuller bass, chorus                   call from the right, answer from the left, beams between
    33-48     1:09.3    verse 2                                     second set, a lower net
    49-64     1:42.9    DROP. chorus                                the same rally, other shots, faster beams
    65-80     2:16.5    verse 3                                     faces, line calls, a gift. The net is knee high
    81-88     2:50.1    DROP. chorus                                the net is down: both colours in one picture, meeting in white
    89-96     3:06.9    DROP AND PEAK. chorus, second half          the white light splits: the only rainbow
    97-105    3:23.7    the synth line, alone over the beat         haze only: the floodlights over an empty court
    106-107   3:42.6    the drums drop out and come back            one ball, dropped, bouncing
    108-113   3:46.8    beat, then one last hit                     credits, and the first score again

Who is who. The left half of the wall is her, magenta (the projector's purple); the right half is him, cyan. The voice was told apart by
pitch in the verses: his lines sit at 104-118 Hz, hers at 217-275 Hz, and every hand-over in the verses follows that. (Bar 35 and
the short exchange in bar 73 are unclear on pitch.) In the choruses the bass hides the pitch, so the calls go by who is addressed.
A picture always stands on the side of whoever is singing. The ball, white, is over it, then over the net, then over the other side.

What escalates is the net coming down (NET), and with it the distance: two halves, then one court, then one picture. The score is
called as in tennis, where nothing is called love: level after each chorus, and at the end the score it began with.
The verses that push their luck get a line call from the umpire and nothing else.

Colour: magenta left, cyan right, white for the ball, the net and wherever the two meet. Red and blue once each, for a flower and a
stone, because the line names the colours. Every colour only in bars 89-96.
Lettering: Futural, sheared forward like a scoreboard in motion. Credits in bars 108 (two bars), 110 (two bars) and 112.

Where the pictures sit. Verse lines start between beat 1 and beat 2 of a bar (counting from 0) and are a bar long; a chorus phrase starts
just before beat 3 of every bar. The kicks are on beats 0, 1.5 and 3, and the pictures go there. Line starts were checked against the
voice left over when the two-bar loop is subtracted. Words inside a line are estimates, good to about half a beat.

Words from the page: only the few in PAGE_WORDS, matched by fingerprint. Without the page those moments have a picture.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "Promiscuous"
ARTIST = "Nelly Furtado, Timbaland"
AUDIO = "music/promiscuous.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "promiscuous-lyrics.txt"
DURATION = 242.293
BPM = 114.301
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.040
G = m.Grid(BPM)

SECTIONS = [(0, "the coin toss"), (1, "first set"), (17, "chorus 1"), (33, "second set"), (49, "chorus 2"), (65, "third set"),
            (81, "chorus 3: no net"), (89, "chorus 3: RAINBOW"), (97, "floodlights"), (106, "one ball"), (108, "credits")]
DROPS = (17, 49, 81, 89)
PEAK, PEAK_END = 89, 97
HAZE = (97, 106)                             # nothing but beams in these bars
BLACKOUT = 1.03                              # what a three-step list needs after a blackout, and a tenth of a second
NET = ((0, 0.95), (17, 0.78), (33, 0.62), (49, 0.46), (65, 0.28), (81, 0.0))      # how high the net stands, from a bar on
# Drops that get haze sheets among their shots, drawn by lot; the score is written to this and the test holds it there.
HAZE_DROPS = tuple(n for r in [random.Random("promiscuous")] for n in DROPS if r.random() < 1 / 3)
BUILTINS = {50.375: "prog:animation_a:1", 104: "prog:animation_a:23"}              # a world map; a comet: two bars each

HER, HIM = "her", "him"
SIDE = {HER: -1, HIM: 1}
HUES = {HER: ("purple", "white"), HIM: ("cyan", "white")}
BOTH = ("white", "purple", "cyan")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
OWN_WORDS = ("LOVE ALL", "NET", "15 ALL", "30 ALL", "OUT", "DEUCE", "FAULT", "PROMISCUOUS", "NELLY FURTADO", "TIMBALAND")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- pictures of this song's own (strokes in a box of -100..100, y up) -------------------------------------------

_arc, _all = icons.arc, icons.arrange


def tennis_racket(k: int = 0) -> list:
    """A racket: 0 held up, 1 swung through, 2 overhead for a smash, 3 laid down."""
    head = [(0, _arc(0, 42, 42, 54, 270, 630, 12)), (0, [[0, -12], [0, -96]]), (1, [[-14, 92], [-14, -8]]), (1, [[14, -8], [14, 92]]),
            (1, [[-40, 56], [40, 56]]), (1, [[40, 26], [-40, 26]])]
    return _all(head, turn=(-14, 52, -58, 90)[k % 4])


def court_ball(k: int = 0) -> list:
    """A tennis ball with its two seams, turning a third at a time."""
    seam = lambda s: [[s * x, y] for x, y in ((62, 70), (34, 36), (26, 0), (34, -36), (62, -70))]
    return _all([(0, _arc(0, 0, 94, 94, 0, 360, 14)), (1, seam(1)), (1, seam(-1))], turn=30 * k)


def card_fan(k: int = 0) -> list:
    """Three playing cards: 0 fanned in the hand, 1 laid down in a row."""
    card = [[-26, -42], [-26, 42], [26, 42], [26, -42], [-26, -42]]
    pip = [[0, 20], [14, 0], [0, -20], [-14, 0], [0, 20]]
    if k % 2:
        return [p for x, y in ((-64, -8), (0, 10), (64, -8)) for p in _all([(0, card)], dx=x, dy=y)] + _all([(1, pip)], dy=10)
    return [p for a in (26, 0, -26) for p in _all([(0, card)] + ([(1, pip)] if a == 0 else []), scale=1.15, turn=a, dx=-1.7 * a, dy=8 - abs(a) * 0.5)]


def cut_rose(k: int = 0) -> list:
    """A rose on its stem: 0 a bud, 1 open."""
    r = (30, 40)[k % 2]
    swirl = [[r * (1 - i / 13) * math.cos(0.95 * i), 48 + r * (1 - i / 13) * math.sin(0.95 * i)] for i in range(12)]
    return [(0, swirl), (0, [[-r, 52], [-r * 0.7, 22], [0, 6], [r * 0.7, 22], [r, 52]]), (1, [[0, 6], [4, -40], [-2, -98]]),
            (1, [[3, -36], [34, -22], [44, -2], [18, -12], [3, -36]])]


def ringed_planet(k: int = 0) -> list:
    """A planet and its ring; the ring tips the other way on the second step."""
    return _all([(0, _arc(0, 0, 54, 54, 0, 360, 12)), (1, _arc(0, 0, 98, 24, 148, 392, 12))], turn=(18, -18)[k % 2])


def winners_cup(k: int = 0) -> list:
    """A cup with two handles; it is lifted, shining, on the second step."""
    cup = [(0, [[-46, 78], [46, 78], [42, 30], [20, 0], [8, -10], [8, -44], [36, -58], [36, -78], [-36, -78], [-36, -58], [-8, -44], [-8, -10],
                [-20, 0], [-42, 30], [-46, 78]]), (1, [[46, 64], [78, 60], [72, 24], [40, 20]]), (1, [[-46, 64], [-78, 60], [-72, 24], [-40, 20]])]
    return cup + ([(1, [[x, 86], [x * 1.4, 99]]) for x in (-40, 0, 40)] if k % 2 else [])


def _face(eyes: list, mouth: list) -> list:
    return [(0, _arc(0, 0, 92, 92, 0, 360, 14))] + [(1, s) for s in eyes + [mouth]]


def winking_face(k: int = 0) -> list:
    """A face that winks: 0 one eye shut, 1 the other."""
    s = (1, -1)[k % 2]
    return _face([[[-40 * s, 40], [-34 * s, 16]], [[20 * s, 28], [36 * s, 36], [54 * s, 26]]], [[-44 * s, -26], [-14 * s, -48], [24 * s, -44], [52 * s, -16]])


def mood_face(k: int = 0) -> list:
    """A face that comes round: 0 cross, 1 not sure, 2 a smile, 3 a laugh."""
    k %= 4
    brows = [[[-56, 46], [-18, 26]], [[56, 46], [18, 26]]] if k == 0 else [[[-50, 34], [-22, 34]], [[50, 34], [22, 34]]] if k == 1 else \
        [[[-54, 22], [-36, 40], [-18, 22]], [[54, 22], [36, 40], [18, 22]]]
    mouth = ([[-44, -52], [-20, -32], [20, -32], [44, -52]], [[-40, -36], [40, -28]], [[-50, -16], [-24, -44], [24, -44], [50, -16]],
             [[-54, -8], [-34, -50], [0, -64], [34, -50], [54, -8], [-54, -8]])[k]
    return _face(brows, mouth)


def halo_face(k: int = 0) -> list:
    """Butter would not melt: a smile under a halo, which slips on the second step."""
    return _all(mood_face(2), scale=0.76, dy=-22) + _all([(1, _arc(0, 0, 44, 13, 0, 360, 8))], turn=(0, -24)[k % 2], dx=(0, 26)[k % 2], dy=(80, 68)[k % 2])


def hush_face(k: int = 0) -> list:
    """A finger to the lips: the mouth shows either side of it, the fist is under the chin. It taps on the second step."""
    tip = (6, 14)[k % 2]
    return [(0, _arc(0, 18, 80, 80, -62, 242, 13)), (1, [[-42, 48], [-22, 48]]), (1, [[22, 48], [42, 48]]), (1, [[-40, -14], [-16, -14]]), (1, [[16, -14], [40, -14]]),
            (1, [[-9, -58], [-9, tip - 8], [0, tip], [9, tip - 8], [9, -58], [34, -62], [30, -104], [-28, -104], [-28, -62], [-9, -58]])]


def pedal_bin(k: int = 0) -> list:
    """A bin: 0 shut, 1 its lid thrown up and something going in."""
    tub = [(0, [[-46, 34], [-36, -92], [36, -92], [46, 34], [-46, 34]]), (1, [[-14, 16], [-11, -74]]), (1, [[14, -74], [14, 16]])]
    lid = [[-54, 42], [54, 42], [40, 60], [-40, 60], [-54, 42]]
    return tub + (_all([(0, lid)], turn=38, dx=-34, dy=22) + [(1, _arc(34, 72, 14, 14, 0, 360, 5))] if k % 2 else [(0, lid)])


def thumbs_up(k: int = 0) -> list:
    """A thumb up; it tips on the second step."""
    fist = [[-34, -62], [-34, 6], [-4, 34], [2, 88], [22, 92], [32, 68], [24, 26], [72, 26], [82, 8], [74, -44], [58, -66], [-34, -62]]
    return _all([(0, fist), (1, [[-44, 12], [-84, 12], [-84, -70], [-44, -70], [-44, 12]]), (1, [[40, 2], [76, 2]]), (1, [[74, -24], [40, -24]])],
                turn=(0, 16)[k % 2])


def two_as_one(k: int = 0) -> list:
    """A heart in two halves, one to each player: 0 apart, 1 joined."""
    gap = (22, 0)[k % 2]
    half = [[0, 44], [22, 76], [56, 78], [80, 48], [70, 4], [34, -46], [0, -84]]
    return [(1, [[-x - gap, y] for x, y in half]), (2, [[x + gap, y] for x, y in reversed(half)])]


MINE = {
    "tennis_racket": icons.Icon(tennis_racket, 4, {11: 90}, "a racket: up, swung, overhead, laid down"),
    "court_ball": icons.Icon(court_ball, 3, {6: 170}, "a tennis ball turning"),
    "card_fan": icons.Icon(card_fan, 2, {11: 80}, "three cards in the hand, then on the table"),
    "cut_rose": icons.Icon(cut_rose, 2, {11: 70}, "a rose, in bud and open"),
    "ringed_planet": icons.Icon(ringed_planet, 2, {11: 90}, "a planet, its ring tipping"),
    "winners_cup": icons.Icon(winners_cup, 2, {8: 160}, "a cup, then lifted and shining"),
    "winking_face": icons.Icon(winking_face, 2, {11: 70}, "a wink, one eye and then the other"),
    "mood_face": icons.Icon(mood_face, 4, {11: 70}, "a cross face that comes round to a laugh"),
    "halo_face": icons.Icon(halo_face, 2, {11: 60}, "a smile under a halo that slips"),
    "hush_face": icons.Icon(hush_face, 2, {11: 50}, "a finger to the lips"),
    "pedal_bin": icons.Icon(pedal_bin, 2, {11: 70}, "a bin, its lid thrown up"),
    "thumbs_up": icons.Icon(thumbs_up, 2, {11: 70}, "a thumb up, tipping"),
    "two_as_one": icons.Icon(two_as_one, 2, {11: 70}, "two half hearts that join"),
}
icons.add(MINE, {"tennis_racket": (3, {"sport"}), "court_ball": (3, {"sport"}), "card_fan": (2, {"playful"}), "cut_rose": (2, {"love"}),
                 "ringed_planet": (3, {"space"}), "winners_cup": (3, {"sport", "party"}), "winking_face": (2, {"playful"}),
                 "mood_face": (2, {"playful"}), "halo_face": (2, {"playful"}), "hush_face": (1, {"playful"}), "pedal_bin": (2, {"playful"}),
                 "thumbs_up": (2, {"playful", "party"}), "two_as_one": (3, {"love"})})


# --- the lines, and the few words that may come off the page -------------------------------------------------------

# Where each line of the page starts, as (bar, beat), in the page's order.
_CHORUS = ((0, 2.7), (2, 2.8), (4, 2.8), (6, 2.7), (8, 2.7), (10, 2.8), (12, 2.4), (14, 2.7))
LINES = ((0, 0.1), (0, 1.9), (0, 3.5),
         (1, 3.1), (2, 1.35), (3, 2.0), (4, 1.15), (5, 1.3), (6, 1.0), (7, 1.2), (8, 1.7), (9, 1.2), (10, 1.2), (11, 1.2), (12, 1.15), (13, 2.3),
         (14, 1.4), (15, 1.0), (16, 1.15),
         *((17 + n, b) for n, b in _CHORUS),
         (33, 1.15), (34, 1.2), (35, 0.6), (36, 1.7), (37, 1.3), (38, 1.2), (39, 1.85), (40, 1.8), (41, 1.0), (42, 1.0), (43, 1.15), (44, 1.3),
         (44, 3.2), (45, 1.2), (46, 1.2), (47, 1.15), (48, 1.0),
         *((49 + n, b) for n, b in _CHORUS),
         (65, 1.2), (66, 1.3), (67, 1.0), (68, 1.1), (69, 1.1), (70, 1.7), (71, 1.4), (72, 1.4), (73, 1.7), (73, 3.3), (74, 1.2), (75, 1.2),
         (76, 1.0), (77, 1.3), (78, 1.7), (79, 1.0), (80, 1.0),
         *((81 + n, b) for n, b in ((0, 2.5), (2, 2.8), (4, 2.6), (6, 2.1), (8, 2.75), (10, 2.8), (12, 2.8), (14, 2.2))))

# line of the page (from 0) -> (which word of it, its fingerprint). A page that differs shows none of them.
PAGE_WORDS: dict[int, tuple[int, str]] = {
    4: (-1, "389ec5f1112d"), 8: (-1, "99a7026172d4"), 10: (-1, "176473d73133"), 21: (-1, "cd1bb3012bcf"),
    25: (-1, "251fecd592e5"), 28: (-1, "17550e2bb9ff"), 29: (5, "1c48f6310f1c"), 31: (-1, "cb5815fe5c3c"),
    42: (8, "81df63580cc9"), 67: (4, "c5c4bad89ee4"), 72: (-1, "716ecabb45ac"),
}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot per line of the page, at the place it is sung. A page with another number of lines is not used."""
    rows = [Slot(n + b / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, b) in enumerate(LINES)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    texts = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if texts and " - " in texts[0] and TITLE.lower() in texts[0].lower():          # the page's own heading, not a line
        texts = texts[1:]
    if texts and len(texts) != len(rows):
        return rows, [f"{len(texts)} lines on the page, {len(rows)} in the song: the page is not used"]
    for slot, text in zip(rows, texts):
        slot.text, slot.yours = text, True
    return rows, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def page_words(rows: list[Slot]) -> dict[int, str]:
    """The words of PAGE_WORDS that are on this page, by line."""
    out = {}
    for i, (k, print_) in PAGE_WORDS.items():
        found = re.findall(r"[a-z]+", (rows[i].text or "").lower().replace("'", ""))
        if -len(found) <= k < len(found) and hashlib.sha256(found[k].encode()).hexdigest()[:12] == print_:
            out[i] = found[k].upper()
    return out


# --- the court --------------------------------------------------------------------------------------------------------

def net_height(n: float) -> float:
    return next(h for first, h in reversed(NET) if n >= first)


def net(n: float) -> list:
    """The net from the end of the court: a post and its tape, as high as it stands at bar n. Nothing once it is down."""
    h = net_height(n)
    if not h:
        return []
    top = round(-322 + 500 * h)
    return m.segs([((0, -322), (0, top))], "white")


def ball(x: float, y: float, r: float = 20, color: str = "white") -> list:
    return icons.render([(0, _arc(0, 0, 100, 100, 0, 360, 6))], (color,), r, x, y)


def P(name: str, k: int = 0, colors: tuple = BOTH, size: float = 200, x: float = 0, y: float = 0, **how) -> list:
    return icons.icon(name, k, colors, size, x, y, **how)


def slanted(text: str, scheme: str, budget: int, height: float = 130, y: float = 0, width: float = 300, x: float = 0) -> list:
    """Futural sheared forward: the lettering of the whole show."""
    lean = 0.2
    pts = m.lettering(text, "Futural", scheme, height, budget=budget, width=width - lean * height / 2)
    return [[round(p[0] + lean * p[1] + x), round(p[1] + y), *p[2:]] for p in pts]


def crossed(k: int = 0, colors: tuple = BOTH, size: float = 190, **how) -> list:
    """Both rackets, crossed over the middle: hers and his."""
    a, b = (colors[1], colors[0]), (colors[2 % len(colors)], colors[0])
    turn = (44, 62)[k % 2]
    return P("tennis_racket", 0, a, size, -60, 0, turn=turn, **how) + P("tennis_racket", 0, b, size, 60, 0, turn=28 - turn, **how)


TALL = {"tennis_racket": 172, "person": 205, "torch": 205, "door": 180, "cut_rose": 175, "stopwatch": 165, "question": 180, "boomerang": 175,
        "caped_hero": 150, "rescue": 185, "fingers": 175, "marionette": 175, "warning": 165, "hourglass": 160, "shooting_star": 185, "hand": 165,
        "rocket": 175, "pin": 170, "lightbulb": 170}          # half-heights of the narrow ones; the rest are 148
SWAY = ((0, 90), (1, 165), (17, 170), (33, 185), (49, 190), (65, 195), (81, 175), (89, 200), (97, 0))      # the least a picture ripples, from a bar on
SPUN = {"tennis_racket": 150, "key": 142, "gem": 140, "ringed_planet": 140, "hourglass": 145,
        "dice": 150, "boomerang": 160, "cartwheel": 140}      # turned head over heels, which keeps them on their own side
NO_PULSE = lambda move: {i: v for i, v in move.items() if i != 5}


class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.words_ = page_words(rows)
        self.missed: list[str] = []

    def room(self, at: float) -> int:
        return super().room(at - 0.045)                # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict | None = None, text: str | None = None, least: float = 0.75,
            **tags) -> show.Cue | None:
        """One picture, whole on bar n + beat, thinned to the room the wire has."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], NO_PULSE(move or {11: 90}), text=text, **tags)

    def play(self, n: float, beat: float, who: str, name: str, k: int = 0, line: int | None = None, note: str = "", toss: int = 0,
             colors: tuple | None = None, size: float | None = None, move: dict | None = None, y: float = -20, word: bool = False, **how) -> show.Cue | None:
        """A picture on its singer's half, the net, and the ball over it (toss 0), over the net (1) or gone across (2).
        word: the page's word for this line stands there instead, if it is on the page."""
        s, colors, size = SIDE[who], colors or HUES[who], size or TALL.get(name, 148)
        x = 176 * s
        up = {0: (46 * s, 232), 1: (0, 282), 2: (-120 * s, 214)}[toss]
        room = self.room(bar(n, beat))
        said = self.words_.get(line) if word else None
        tags = {"who": who, "role": f"line {line}" if line is not None else None}
        if said:
            letters = slanted(said, HUES[who][0] if who == HIM else "violet", max(20, room - 9), 112, 10, 148, x)
            extra = m.segs([((x - 130, -92), (x + 130, -92))], "white") + net(n)
            return self.pic(n, beat, f"{who}, line {line}: its word", letters + extra, {11: 95}, text=said, **tags)
        info = icons.ICONS[name]
        moving = NO_PULSE(move or info.motion)
        if any(i in moving for i in (6, 8, 9)) or not any(moving.values()):       # these would carry it over the net
            moving = {11: 100}
        if 11 in moving:
            moving = {**moving, 11: max(moving[11], next(v for first, v in reversed(SWAY) if n >= first))}
        spin = SPUN.get(name, 0) if k or name != "tennis_racket" else 0
        if spin:
            moving, y = {7: spin}, 0
        alone = spin or 10 in moving                                 # these would turn or roll the net and the ball with the picture
        pts = P(name, k, colors, size, x, y, **how)
        for part in () if alone else (net(n), ball(*up)):
            if len(pts) + len(part) <= room:
                pts = pts + part
        label = f"{who}, " + (f"line {line}: " if line is not None else "") + (note or info.note)
        return self.pic(n, beat, label, pts, moving, look=f"icon:{name}", **tags)

    def shot(self, n: float, beat: float, who: str, k: int = 0) -> show.Cue | None:
        """The ball struck: three beams from the hitter's edge that open over the other half."""
        s = SIDE[who]
        ends = ((270, 60, -150), (300, 130, -60), (190, 0, -220))[k % 3]
        pts = m.segs([((322 * s, -90), (-322 * s, y)) for y in ends], HUES[who][0])
        return self.pic(n, beat, f"{who}: the shot goes across", pts, {7: 165}, look="shot", who=who)

    def call(self, n: float, beat: float, text: str, scheme: str = "white", who: str | None = None, boxed: bool = True, **how) -> show.Cue | None:
        """The umpire: a score across the court, or a line call over one half."""
        room = self.room(bar(n, beat))
        x, width = (176 * SIDE[who], 135) if who else (0, 270)
        pts = slanted(text, scheme, room - 14, how.get("height", 170), how.get("y", 0), width, x)
        reach = [min(p[0] for p in pts) - 24, max(p[0] for p in pts) + 24]
        half = how.get("height", 170) * 0.5 + 34
        frame = m.segs([((reach[0], -half), (reach[1], -half)), ((reach[1], half), (reach[0], half))], "white") if boxed else []
        return self.pic(n, beat, f"the umpire calls {text}", pts + frame, how.get("move", {11: 70}), text=text, look="call")

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 1.5, wrap: str | None = None, steps: int = 8):
        """A beam pattern from the shared kit, its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        fn = m.PATTERNS[name]
        specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "strobe":
            specs = m.strobe(specs)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        return self.specs(n, beat, f"beams, {'every colour' if wrap == 'rainbow' or name == 'burst' else f'{a} and {b}'}: {name}", specs[:steps], beats,
                          look=f"beam:{name}")

    def volley(self, n: float, beat: float, who: str, beats: float = 2, k: int = 0):
        """The ball over the net and back as beams: sheets leaning from the hitter's side, upright and white over the net, then leaning
        the other way in the other's colour. (32 stands a sheet upright; 12 either side of it is a third of the way down.)"""
        from .. import library
        a, w, b = library.program_colors((HUES[who][0], "white", HUES[HIM if who == HER else HER][0]))
        lean = 13 * SIDE[who]
        pic = (m.RAILS, m.BARS, m.LINE)[k % 3]
        over = (lean, lean // 2, 0, -lean // 2, -lean, 0, lean, -lean)
        specs = [m.spec(pic, color=(a, a, w, b, b, w, a, b)[i], rotate=32 + r, hmove=(205, 215)[i % 2], zoom=(0, 180)[i % 2]) for i, r in enumerate(over)]
        return self.specs(n, beat, f"{who}: a volley, thrown across and back", specs, beats, look="volley")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None):
        at, last = bar(n, beat), self.last(bar(n, beat))
        scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
        cue = show.program(at, label, scenes)
        chained = last is not None and show.is_program(last)
        need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.1
        if last is not None and at - need < last.at:
            self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
            return None
        return self._add(cue, scenes=scenes, look=look)

    def lib(self, n: float, beat: float, name: str, colors: tuple, beats: float = 2, move: dict | None = None):
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        entry = library.get(name)
        step = entry.steps(grid=G, beats=beats, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, entry.note, [], look=name, raw=step.scenes)
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        what = "the A-Knot, " if name.startswith("logo:") else ""
        return self.pic(n, beat, what + name.split(":")[1].replace("_", " "), points, move or NO_PULSE(step.motion or {}) or {8: 150}, look=name)

    def hit(self, n: int, specs: list, label: str) -> None:
        """The dark, then a flash exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, specs, 1.5, look="hit")

    def rise(self, n: int, beat: float, label: str) -> None:
        """The rally speeds up: her beam, his beam, her beam, quicker and quicker until the dark."""
        beats = 4 - BLACKOUT / BEAT - beat
        hers = lambda i: m.spec(m.RAILS, color=m.VIOLET, rotate=(20, 24, 16)[i % 3], hmove=205, zoom=(0, 190)[i % 2])
        his = lambda i: m.spec(m.RAILS, color=m.CYAN, rotate=(44, 40, 48)[i % 3], hmove=205, zoom=(190, 0)[i % 2])
        self.specs(n, beat, label, [], raw=G.riser(hers, beats, 0.25, 0.1, between=his), look="riser")


# --- the match ----------------------------------------------------------------------------------------------------------

def _toss(s: Score) -> None:
    """Bar 0: two people talking over nothing. A question from the left, a shake of the head from the right, a wink from the left."""
    s.dark(-1.0, "dark")
    s.play(0, 0.5, HER, "question", 0, 0, "a question mark")
    s.pic(0, 2.1, "him, line 1: no", icons.render([(0, [[-60, -70], [60, 70]]), (0, [[-60, 70], [60, -70]])], ("cyan",), 120, 176, -20) + net(0), {11: 120},
          who=HIM, role="line 1", look="icon:cross")
    s.play(0, 3.6, HER, "winking_face", 0, 2, toss=1)
    court = m.segs([((-150, 20), (150, 20))], "white") + m.segs([((-150, 20), (-320, -270))], "purple") + m.segs([((150, 20), (320, -270))], "cyan") + \
        m.segs([((-320, -270), (320, -270)), ((-226, -110), (226, -110)), ((0, 20), (0, -110))], "white")
    s.pic(1, 1.5, "the beat is in: the court, her line and his, and the umpire calls LOVE ALL", court + slanted("LOVE ALL", "white", 46, 150, 170, 280),
          {11: 60}, text="LOVE ALL", look="call")


def _first_set(s: Score) -> None:
    """Bars 1-16. The net is high: a picture never crosses it, only the ball and the beams do."""
    s.play(1, 3.2, HIM, "hand", 1, 3, "a wave hello", y=-30)
    s.play(2, 1.6, HIM, "heart", 0, 4, "a heart")
    s.play(2, 4.0, HIM, "dizzy", 0, 4, "a dizzy face", word=True, toss=1)
    s.play(3, 2.2, HIM, "gem", 0, 5, "a cut stone")
    s.play(3, 3.9, HIM, "shock", 0, 5, "a comic-book gulp", toss=1)
    s.play(4, 1.8, HIM, "bubble", 0, 6, "a speech bubble with nothing to say")
    s.volley(5, 0, HIM)
    s.play(5, 2.0, HER, "magnifier", 0, 7, "a magnifying glass")
    s.play(5, 3.6, HER, "heart_in_hands", 1, 7, "a heart held in two hands", toss=1)
    s.play(6, 1.5, HER, "torch", 0, 8, "a torch")
    s.play(6, 3.1, HER, "sun", 0, 8, "broad daylight", word=True, toss=1)
    s.volley(7, 1.35, HER, 1.75, 1)
    s.play(7, 3.3, HIM, "card_fan", 0, 9, "three cards held close", toss=1)
    s.play(8, 1.8, HIM, "magnifier", 1, 10, "the glass has found something")
    s.play(8, 3.8, HIM, "moon", 0, 10, "the moon", word=True, toss=1)
    s.volley(9, 2.0, HIM, 1.5, 2)
    s.play(9, 3.5, HER, "hand", 0, 11, "a hand held up: stop")
    bulge = icons.render([(0, [[0, -100], [0, -30], [-26, 10], [-30, 40], [-20, 66], [0, 90]])], ("white",), 175, 0, -160)
    s.pic(10, 1.1, "the umpire calls NET: his ball has caught the tape", bulge + ball(-18, -92, 22) + slanted("NET", "violet", 24, 120, 40, 120, -180),
          {11: 150}, text="NET", look="call")
    s.play(10, 2.7, HER, "scales", 0, 12, "a pair of scales", move={11: 120})
    s.volley(11, 0.9, HER, 1.6, 0)
    s.play(11, 2.5, HIM, "tennis_racket", 0, 13, "his racket, up for it")
    s.play(11, 4.1, HIM, "dice", 0, 13, "one throw of the dice", toss=1, size=125)
    s.play(12, 1.75, HIM, "warning", 0, 14, "a warning sign")
    s.play(12, 3.6, HIM, "rings", 0, 14, "two rings", toss=1)
    s.beam(13, 1.75, "rails", C, W, 0)
    s.play(13, 3.3, HIM, "fingers", 0, 15, "one finger: the first")
    s.play(14, 1.7, HIM, "eyes", 0, 16, "a pair of eyes, curious")
    s.play(14, 3.4, HIM, "halo_face", 0, 16, toss=1)
    s.shot(15, 0.4, HIM)
    s.play(15, 2.0, HER, "globe", 0, 17, "a world", word=False)
    s.rise(16, 0.15, "line 18: the rally speeds up, side to side")


# A chorus phrase starts just before beat 3 of each bar and gets its picture there; what stands between is on beat 1.5.
# Per bar from the first: (what goes between, the picture). Between: (method, arguments).
C, V, W = "cyan", "purple", "white"
CHORUS_1 = (
    (("feet",), (HIM, "tennis_racket", 0, 19, "his serve", {})),
    (("beam", "fan_scan", C, W, 0), (HIM, "compass", 0, 19, "a compass", {})),
    (("lib", "haze:fan_swing", (C, W)), (HIM, "person", 0, 20, "one person, on their own", {})),
    (("lib", "logo:knot_echo", (C, W)), (HIM, "heart_arrow", 0, 20, "a heart and an arrow", {})),
    (("volley", HIM, 0), (HER, "tennis_racket", 1, 21, "her return", {})),
    (("beam", "cross_click", V, W, 0), (HER, "lightbulb", 1, 21, "a light goes on", {"word": True})),
    (("lib", "reel:corner_beams", (V, W)), (HER, "heart_in_hands", 1, 22, "a heart, offered", {"size": 146})),
    (("beam", "scissor", V, W, 1), (HER, "stopwatch", 0, 22, "a stopwatch", {})),
    (("title", 0), None),
    (("beam", "iris", C, V, 0), (HER, "winking_face", 1, 23, "", {})),
    (("lib", "haze:scissor_planes", (C, V)), (HIM, "thinking_head", 2, 24, "a head with one thing in it", {})),
    (("beam", "gate_rush", C, W, 1), (HIM, "battery", 0, 24, "a battery, full", {"size": 125})),
    (("score", "15 ALL"), (HER, "tennis_racket", 2, 25, "her smash", {})),
    (("beam", "star_strobe", V, W, 0), (HER, "crosshair", 0, 25, "cross hairs", {"word": True})),
    (("lib", "logo:knot_viewfinder", (V, W)), (HER, "dice", 1, 26, "the dice, rolling", {"size": 125})),
    (("beam", "rails", V, C, 0), (HER, "flag", 0, 26, "a flag, ready to drop", {})),
)
CHORUS_2 = (
    (("rackets",), (HIM, "tennis_racket", 1, 44, "his serve, swung harder", {})),
    (("builtin", 50.375), None),
    None,
    (("beam", "weave", C, W, 1), (HIM, "shooting_star", 0, 45, "a wish", {})),
    (("title", 1), None),
    (("beam", "orbit", V, W, 0), (HER, "open_book", 1, 46, "an open book", {})),
    (("lib", "geo:star_7_3", (V, W)), (HER, "envelope", 2, 47, "a letter, opened", {})),
    (("beam", "tunnel", V, C, 0), (HER, "hourglass", 0, 47, "an hourglass", {})),
    (("lib", "logo:knot_pair", (V, C)), (HIM, "tennis_racket", 2, 48, "his smash", {})),
    (("beam", "star_chase", C, V, 1), (HER, "boomerang", 0, 48, "a boomerang", {})),
    (("lib", "geo:nested_triangles", (C, V)), (HIM, "magnifier", 0, 49, "a magnifying glass", {})),
    (("beam", "pinwheel", C, W, 0), (HIM, "hamburger", 0, 49, "just what was needed: a burger", {"size": 125})),
    (("score", "30 ALL"), (HER, "tennis_racket", 1, 50, "her return, on the run", {})),
    (("beam", "sweep", V, W, 0), (HER, "dartboard", 1, 50, "a dartboard", {"size": 125})),
    (("lib", "logo:knot_gradient", (V, C)), (HER, "cartwheel", 0, 51, "a wheel, rolling", {"size": 125})),
    (("beam", "lattice", V, C, 0), (HER, "alarm_clock", 0, 51, "an alarm clock", {"size": 125})),
)


def _title(s: Score, n: int, k: int) -> None:
    """The title on the word itself, a different way each time: broken over the net; hers, chased by the ball; in every colour."""
    if k == 0:
        pts = slanted("PROMIS", "violet", 52, 100, 60, 150, -170) + slanted("CUOUS", "cyan", 42, 100, -60, 140, 172) + net(n)
        s.pic(n, 3.0, "the title, broken over the net: half hers, half his", pts, {11: 70}, text=TITLE.upper(), look="title", role="line 23")
    else:
        pts = slanted("PROMIS", "violet", 48, 130, 120, 230, -50) + slanted("CUOUS", "white", 38, 130, -90, 200, 60) + ball(270, 190, 34)
        s.pic(n, 3.0, "the title, hers this time, the ball coming off the end of it", pts, {11: 100}, text=TITLE.upper(), look="title", role="line 46")


def _chorus(s: Score, first: int, rows: tuple) -> None:
    for i, row in enumerate(rows):
        if row is None:
            continue
        n, (between, picture) = first + i, row
        kind, *a = between
        if kind == "beam":
            s.beam(n, 1.5, *a, wrap=(None, "twist", "pump", "flip")[i % 4] if first > 17 else None)
        elif kind == "lib":
            s.lib(n, 1.5, a[0], a[1])
        elif kind == "volley":
            s.volley(n, 1.5, a[0], 1.5, a[1])
        elif kind == "score":
            s.call(n, 1.5, a[0])
        elif kind == "feet":
            s.pic(n, 1.5, "line 18: footsteps, a walk now", P("footsteps", 0, ("purple", "cyan"), 190), {10: 150}, look="icon:footsteps", role="line 18")
        elif kind == "rackets":
            s.pic(n, 1.5, "both rackets up", P("tennis_racket", 0, HUES[HER], 130, -170) + P("tennis_racket", 0, HUES[HIM], 130, 170, mirror=True), {11: 130},
                  look="icon:tennis_racket")
        elif kind == "builtin":
            s.lib(n, 1.5, BUILTINS[a[0]], (C,))
        elif kind == "title":
            s.shot(n, 0.5, (HIM, HER)[a[0]], a[0])
            _title(s, n, a[0])
        if picture:
            who, name, k, line, note, how = picture
            s.play(n, 3.0, who, name, k, line, note, toss=i % 3, **how)


def _second_set(s: Score) -> None:
    """Bars 33-48. More of the wall is in play; the beat holds its breath once, on bar 45, and so does the show."""
    s.play(33, 1.5, HER, "cut_rose", 1, 27, "a red rose", colors=("red", "white"), size=150)
    s.play(33, 3.6, HER, "gem", 1, 27, "a blue stone", colors=("blue", "white"), toss=1)
    s.play(34, 1.8, HER, "greek_helmet", 0, 28, "a knight's helmet, empty")
    s.play(34, 4.3, HER, "winking_face", 0, 28, word=True, toss=2)
    s.play(35, 2.2, HIM, "thinking_head", 0, 29, "a head", size=130)
    s.play(35, 3.9, HIM, "thinking_head", 1, 29, "the head, going round and round", word=True, toss=1)
    s.play(36, 2.0, HIM, "pin", 0, 30, "a map pin")
    s.play(36, 3.5, HIM, "door", 1, 30, "a door, ajar", toss=1)
    s.volley(37, 1.7, HIM, 1.6, 1)
    s.play(37, 3.3, HER, "rocket", 0, 31, "a rocket, rising", move={10: 160})
    s.play(37, 5.0, HER, "ringed_planet", 0, 31, "a planet with a ring", word=True, toss=1)
    s.play(38, 2.7, HER, "stairway", 0, 32, "a flight of stairs", size=130)
    s.volley(39, 0.9, HER, 1.5, 2)
    s.play(39, 2.4, HIM, "telephone", 0, 33, "a telephone")
    s.play(39, 4.0, HIM, "crown", 0, 33, "a crown", toss=1)
    s.play(40, 1.9, HIM, "gamepad", 0, 34, "a game controller")
    s.play(40, 3.5, HIM, "card_fan", 1, 34, "the cards, on the table", toss=1)
    s.volley(41, 1.7, HIM, 1.5, 0)
    s.play(41, 3.2, HER, "caped_hero", 0, 35, "a caped hero")
    s.play(42, 1.6, HER, "person", 0, 36, "one person, on their own")
    s.play(42, 3.4, HER, "rescue", 1, 36, "a rope let down", toss=1)
    s.play(43, 1.5, HER, "megaphone", 1, 37, "a megaphone", mirror=True)
    s.beam(43, 3.75, "ladder", V, W, 1, 1.75)
    s.play(44, 1.5, HIM, "handshake", 1, 38, "a handshake")
    s.play(44, 3.3, HER, "people", 1, 39, "and everybody else", toss=2)
    # Bar 45: no kick on the bar line. One frame that is dark first, and then the finger on the lips.
    hush = P("hush_face", 0, HUES[HIM], 150, 176, -10)
    s.paced("him, line 40: dark, then a finger to the lips", [(bar(45, 1.4) - len(hush) / m.WIRE, hush)], {11: 50}, dark=0.36)
    s.cues[-1].look, s.cues[-1].who, s.cues[-1].role = "icon:hush_face", HIM, "line 40"
    s.play(45, 3.4, HIM, "padlock", 0, 40, "a padlock", toss=1)
    s.play(46, 1.4, HIM, "shield", 0, 41, "a shield, up")
    s.play(46, 3.0, HIM, "shield", 0, 41, "the shield, let down", y=-170, size=110, turn=-50, toss=0)
    s.play(46, 4.6, HIM, "mask", 0, 41, "a mask", size=125, toss=1)
    s.play(47, 2.1, HIM, "key", 0, 42, "a key")
    s.play(47, 3.7, HIM, "road", 0, 42, "a road", word=True, toss=2)
    s.play(48, 1.0, HER, "question", 2, 43, "her question, left hanging", size=165)


def _third_set(s: Score) -> None:
    """Bars 65-80. Four bars of the same retort, a face coming round; then line calls, a gift, and the bin."""
    for i, who in enumerate((HIM, HER, HIM, HER)):
        s.play(65 + i, 1.55, who, "mood_face", i, 52 + i, ("a cross face", "a face, not sure", "a smile", "a laugh")[i], toss=0, size=145)
        s.volley(65 + i, 3.75, who, 1.75, i)
    s.play(69, 1.5, HIM, "hand", 0, 56, "a hand held up")
    s.play(69, 3.1, HIM, "peace_sign", 0, 56, "a peace sign", toss=1, move={11: 120})
    s.play(70, 1.8, HIM, "sunglasses", 0, 57, "a pair of sunglasses")
    s.play(70, 3.7, HIM, "shirt", 0, 57, "a T-shirt", toss=1)
    chalk = m.segs([((-40, -230), (-215, 60)), ((-215, 60), (-60, 60))], "white")
    s.pic(71, 1.6, "her, line 58: the ball lands the wrong side of the chalk", chalk + ball(-276, 96, 34, "purple") + net(71), {11: 130}, who=HER, role="line 58",
          look="court")
    s.call(71, 3.2, "OUT", "violet", HER, height=130, move={11: 120})
    s.play(72, 1.5, HER, "tennis_racket", 2, 59, "her racket, not having it")
    s.call(72, 3.2, "DEUCE", boxed=False)
    s.play(73, 1.8, HIM, "tennis_racket", 1, 60, "his racket: go on, then")
    s.play(73, 3.6, HIM, "winking_face", 0, 61, toss=1)
    s.call(74, 1.7, "FAULT", "cyan", HIM, height=110, move={11: 120})
    s.play(74, 3.3, HIM, "bubble", 1, 62, "two speech bubbles", toss=1)
    s.volley(75, 1.5, HIM, 1.5, 1)
    s.play(75, 3.1, HER, "thinking_head", 1, 63, "a head, going round and round", size=130)
    s.play(76, 1.7, HER, "marionette", 0, 64, "a puppet on its strings")
    s.beam(76, 3.85, "curtain", V, W, 1, 1.5, wrap="flip")                 # the strings
    s.play(77, 1.4, HIM, "thumbs_up", 0, 65, "a thumb up")
    s.pic(77, 3.3, "him, line 65: two thumbs up", P("thumbs_up", 1, HUES[HIM], 80, 95, 10) + P("thumbs_up", 1, HUES[HIM], 80, 255, 10, mirror=True), {11: 110},
          who=HIM, role="line 65", look="icon:thumbs_up")
    s.play(78, 1.8, HIM, "gift_box", 0, 66, "a present")
    s.play(78, 3.6, HIM, "gift_box", 1, 66, "the present, opened", toss=1)
    s.play(79, 1.4, HER, "magnifier", 1, 67, "a magnifying glass on it", word=True)
    s.play(79, 2.9, HER, "pedal_bin", 1, 67, "a bin, its lid up", toss=1)
    s.rise(80, 1.05, "line 68: the quickest exchange of the match")


def _no_net(s: Score) -> None:
    """Bars 81-88. The net is gone and both play in the middle: every picture has both colours in it and may turn right over."""
    turn = {8: 172}
    s.hit(81, [m.spec(m.STAR12, color=m.WHITE, rotate=228, zoom=205), m.spec(m.STAR12, color=m.VIOLET, rotate=236, zoom=215),
               m.spec(m.STAR12, color=m.CYAN, rotate=244, zoom=225)], "DROP: THE NET IS DOWN. A white star, then hers, then his")
    s.pic(81, 1.5, "line 68: the winner's cup, in the middle of the court", P("winners_cup", 1, BOTH, 230), {8: 176}, look="icon:winners_cup", role="line 68")
    s.pic(81, 3.0, "both, line 69: the rackets crossed", crossed(0), {8: 160}, look="icon:tennis_racket", role="line 69")
    s.beam(82, 1.5, "weave", W, V, 1, wrap="twist")
    s.pic(82, 3.0, "line 69: a globe, turning", P("globe", 0, ("white", "cyan"), 220), {8: 165}, look="icon:globe", role="line 69")
    s.lib(83, 1.5, "haze:triangle_corridor", (V, C), move={6: 185})
    s.pic(83, 3.0, "line 70: not alone: one of each, side by side", P("person", 1, ("purple", "white"), 210, -80) + P("person", 1, ("cyan", "white"), 210, 80, mirror=True),
          {11: 150}, look="icon:person", role="line 70")
    s.beam(84, 1.5, "pinwheel", V, C, 1)
    s.pic(84, 3.0, "line 70: two halves of a heart, apart", P("two_as_one", 0, BOTH, 235), {11: 120}, look="icon:two_as_one", role="line 70")
    s.lib(85, 1.5, "logo:knot_halo", ("white", "cyan"), move={8: 165})
    s.pic(85, 3.0, "line 71: the rackets cross the other way", crossed(1), {8: 178}, look="icon:tennis_racket", role="line 71")
    s.beam(86, 1.5, "star_strobe", W, C, 1)
    s.pic(86, 3.0, "line 71: a telephone, ringing", P("telephone", 2, ("white", "purple"), 200), {11: 190}, look="icon:telephone", role="line 71")
    s.beam(87, 1.5, "tunnel", C, V, 1, wrap="twist")
    s.pic(87, 3.0, "line 72: a dizzy face, spinning", P("dizzy", 0, ("white", "purple"), 210), {6: 205}, look="icon:dizzy", role="line 72")
    said = s.words_.get(72)
    if said:
        s.pic(88, 0.9, "line 72: its last word, held", slanted(said, "white", 40, 200, 0, 290), {11: 90}, text=said, role="line 72")
    else:
        s.pic(88, 0.9, "line 72: an hourglass", P("hourglass", 2, ("white", "cyan"), 220), turn, look="icon:hourglass", role="line 72")


def _rainbow(s: Score) -> None:
    """Bars 89-96. The word before was a wait, so the show waits; then the white light goes through the prism."""
    R = lambda name, k=0, size=230, **how: P(name, k, SIX, size, each=True, **how)
    s.hit(89, [m.spec(m.STAR12, color=m.WHITE, rotate=236, zoom=215), m.spec(m.PETALS, "arcs", color=m.OWN, flow=225, rotate=240, zoom=200),
               m.spec(m.STAR12, color=m.OWN, flow=250, rotate=250, zoom=230)], "DROP AND PEAK: white light, split into every colour")
    s.beam(89, 1.5, "burst", W, W, 0, 1.5, steps=9)
    s.pic(89, 3.0, "RAINBOW, line 73: a star of beams", m.radial(20, SIX), {6: 222}, look="reel:rainbow_star", role="line 73")
    # the whole title, bar 90, while the phrase is still up
    word = m.stacked(["PROMIS", "CUOUS"], "Futural", "white", 96)
    lit = m.lettering("PROMIS", "Futural", "rainbow", 150, y=95, budget=50, width=290) + m.lettering("CUOUS", "Futural", "rainbow", 150, y=-105, budget=46, width=270, shift=3)
    s.pic(90, 1.5, "RAINBOW: the title, a colour a letter", [[round(p[0] + 0.15 * p[1]), *p[1:]] for p in (lit or word)], {11: 90}, text=TITLE.upper(), look="title",
          least=0.6)
    s.pic(90, 3.0, "RAINBOW, line 73: a wink", R("winking_face", 0, 220), {8: 170}, look="icon:winking_face", role="line 73")
    s.beam(91, 1.5, "iris", W, W, 0, wrap="rainbow")
    s.pic(91, 3.0, "RAINBOW, line 74: a light goes on", R("lightbulb", 0, 230), {8: 175}, look="icon:lightbulb", role="line 74")
    s.lib(92, 1.5, "logo:knot_rainbow", SIX, move={8: 170})
    s.pic(92, 3.0, "RAINBOW, line 74: a heart held in two hands", R("heart_in_hands", 1, 230), {11: 160}, look="icon:heart_in_hands", role="line 74")
    s.beam(93, 1.5, "lattice", W, W, 1, wrap="rainbow", steps=9)
    s.pic(93, 3.0, "RAINBOW, line 75: the rackets, crossed", crossed(0, SIX, each=True), {6: 200}, look="icon:tennis_racket", role="line 75")
    s.beam(94, 1.5, "star_chase", W, W, 0, wrap="rainbow", steps=10)
    s.pic(94, 3.0, "RAINBOW, line 75: two rings, linked", R("rings", 0, 250), {8: 160}, look="icon:rings", role="line 75")
    s.beam(95, 1.5, "tunnel", W, W, 0, wrap="rainbow")
    s.pic(95, 3.0, "RAINBOW, line 76: a handshake where the net was", R("handshake", 1, 250), {11: 170}, look="icon:handshake", role="line 76")
    s.beam(96, 1.5, "pinwheel", W, W, 0, wrap="rainbow")
    s.pic(96, 3.0, "line 76: the two halves of the heart, joined", P("two_as_one", 1, BOTH, 240), {8: 160}, look="icon:two_as_one", role="line 76")


# (haze look on the bar line, its colours, its motion, the beams that follow on beat 2.25)
FLOODLIGHTS = (
    (98, "haze:light_sheet_sweep", (V, W), {10: 165}, ("beam", V, W, 0)),
    (99, "haze:three_planes", (C, W), {6: 150, 11: 60}, ("twin", C, V, 0)),
    (100, "haze:searchlights", (V, C), {8: 160}, ("fan_scan", V, C, 2)),
    (101, "haze:laser_harp", (C, V), {8: 158}, ("curtain", C, W, 1)),
    (102, "haze:double_helix", (V, C), {9: 160, 11: 80}, ("sweep", V, C, 2)),
    (103, "haze:corkscrew", (C, V), {8: 175}, ("scissor", V, C, 2)),
)


def _floodlights(s: Score) -> None:
    """Bars 97-105: nine bars of nothing but light in the air, hers and his in turn, then together. The last two are the projector's own
    comet: a ball hit clean out of the ground."""
    s.beam(97, 1.5, "liquid", V, W, 0, 2.5)
    for n, name, colors, move, (then, a, b, k) in FLOODLIGHTS:
        s.lib(n, 0, name, colors, move=move)
        s.beam(n, 2.25, then, a, b, k, 1.75, steps=10)
    s.lib(104, 0, BUILTINS[104], (W,))


def _one_ball(s: Score) -> None:
    """Bars 106-107: the drums fall away. The ball drops, hits the floor as the bass comes back, and goes up again."""
    s.pic(106, 0.5, "the ball comes back down", P("court_ball", 0, ("white", "cyan"), 80, 0, 235), {11: 160}, look="icon:court_ball")
    s.pic(106, 2.0, "the ball, falling", P("court_ball", 1, ("white", "purple"), 105, 0, 40), {11: 160}, look="icon:court_ball")
    floor = m.segs([((-300, -262), (300, -262)), ((-90, -240), (-230, -120)), ((90, -240), (230, -120))], "white")
    s.pic(107, 1.0, "the bass is back: the ball hits the floor", P("court_ball", 2, ("white", "purple", "cyan"), 115, 0, -140) + floor, {11: 170},
          look="icon:court_ball")


def _credits(s: Score) -> None:
    """Bars 108-113: her name in her colour, his in his, the title in both, and on the last hit of the song the score it began with."""
    hers = slanted("NELLY", "violet", 46, 120, 100, 270) + slanted("FURTADO", "white", 64, 120, -90, 300)
    s.pic(108, 0, "credit: NELLY FURTADO", hers, {11: 125}, text="NELLY FURTADO", look="credit")
    s.pic(110, 0, "credit: TIMBALAND", slanted("TIMBALAND", "cyan", 100, 150, 0, 312) + m.sheets((-190, 190), "white"), {11: 125}, text="TIMBALAND", look="credit")
    s.pic(112, 0, "the title: half hers, half his, and no net", slanted("PROMIS", "violet", 56, 130, 85, 240, -30) + slanted("CUOUS", "cyan", 46, 130, -85, 210, 40),
          {11: 125}, text=TITLE.upper(), look="title")
    love = slanted("L", "violet", 6, 150, 95, 40, -190) + P("two_as_one", 1, BOTH, 78, -70, 95) + slanted("VE", "cyan", 14, 150, 95, 90, 100)
    s.slam(113, "the last hit: the score at the start and at the end, LOVE ALL, a heart for its O", love + slanted("ALL", "white", 24, 150, -110, 150, 0),
           {11: 110}, dark=0.4)
    s.cues[-1].text, s.cues[-1].look = "LOVE ALL", "call"
    s.dark(bar(114, 1), "end")


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (`missed` lists anything there was no time to send)."""
    from .. import library                                                  # noqa: F401  (loads every song's pictures)
    s = Score(slots(lyrics)[0])
    _toss(s)
    _first_set(s)
    s.hit(17, [m.spec(m.STAR8, color=m.WHITE, rotate=215, zoom=200), m.spec(m.RING, "arcs", color=m.VIOLET, zoom=215, size=40),
               m.spec(m.RING, "arcs", color=m.CYAN, zoom=225)], "DROP: the ball struck: a white star, a ring from her, a ring from him")
    _chorus(s, 17, CHORUS_1)
    _second_set(s)
    s.hit(49, [m.spec(m.SAW_RING, "arcs", color=m.WHITE, rotate=230, zoom=200), m.spec(m.STAR5, color=m.CYAN, rotate=236, zoom=210),
               m.spec(m.STAR7, color=m.VIOLET, rotate=244, zoom=220)], "DROP: struck harder: a white saw, his star, her star")
    _chorus(s, 49, CHORUS_2)
    _third_set(s)
    _no_net(s)
    _rainbow(s)
    _floodlights(s)
    _one_ball(s)
    _credits(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


if __name__ == "__main__":
    import sys
    page = "" if "--ours" in sys.argv else None
    if "--slots" in sys.argv:
        print(slot_report(page))
    elif "--missed" in sys.argv:
        print("\n".join(score(page).missed) or "nothing was left out")
    else:
        for cue in cues(page):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
