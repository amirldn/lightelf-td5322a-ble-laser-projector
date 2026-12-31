"""On BS, Drake and 21 Savage: one long hand of cards at a green table, and nobody is telling the truth.

    .venv/bin/python -m shows.tracks.on_bs            the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.on_bs --slots    where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.on_bs --missed   looks there was no room for (should be none)

WHAT WAS MEASURED, on this file (music/on-bs.mp3, 261.544 s decoded; the playlist row says 261.543)
  Tempo    A comb over the bass fits 158.0 BPM (158.108 on its own, 158.004 on the snare), but that is double time: the snare falls on
           every fourth beat of it, on beats 2 and 4 of a 79 BPM bar, and each rapped line is one such bar. So 79, the first bar line at
           0.017 s: bar n is at 0.017 + 3.038 n. The kick is a four-bar loop (steps 1, 4 and 7 of 16, then the off-beats).
  Holes    The bass is out for the last beat of bar 19 and the last half of bar 31, for all of 40-43 and all of 55. It comes back on 20,
           32, 44 and 56, always on the bar line: the drops. After bar 63 there are no drums at all, only somebody talking.
  Voice    The loop was taken off by comparing bars of the same phase, and what is left gives the onsets. Verse lines start on beat 4 of
           the bar before and rhyme on beat 3. The hook is a call every two beats: a pickup at 1.45 and 3.45, the weight on the third beat
           and on the bar line (seen in the spectrogram of bars 33, 34 and 57), and a quiet answer on the snare. The line timings that
           came with the page were up to a beat early in bars 20-31, two beats early in the first hook and up to a beat late in the
           speech, so ONSETS holds the measured ones. In the speech (64-85) which phrase is which line is good to about a beat.

  bars     what is heard                              what is seen
  0-3      the loop alone                             a sheet of green light over the felt; the deck riffled; one card, face down; the title
  4-11     verse 1, a line a bar                      every line is dealt as a card with its picture on it; the hand grows card by card
  12-19    verse 1, harder; the bass stops            red cards; a door shut, a gavel
  20-31    verse 1, the travelling half               DROP: a pair turned up. Gold: a guitar, a jewel, a fruit machine, a palm lifted
  32-39    HOOK 1: fourteen calls, answered           DROP: three of a kind. THE BLUFF: he raises on every call, chips climbing; then the
                                                      cards go down, and it is a seven and a two. The house of cards falls
  40-43    no bass, one voice                         only white: a chip worth 20 broken into tens, the ten into fives
  44-54    verse 2, the other player                  DROP: four of a kind, from the blue deck. Colder: an hourglass, a chess move, bills in the air
  55       no drums                                   a ghost, then the riser
  56-63    HOOK 2                                     PEAK, THE ONLY RAINBOW. THE CALL: a royal flush, a card a colour; jackpot; the whole deck
                                                      opens into a wheel; the table is swept
  64-74    a man talking, no drums                    HAZE ONLY, after a clock: the lamp, smoke, a front row, a window, bars of light,
                                                      then the lights of a city switched on one at a time
  75-83    he talks about driving                     the tower in lights; a red light; a fast car and a slow one; the names; the road
  83-85    his last word on who he is                 a bird of prey (the projector's own), the title on the last card, turned face down, dark

THE MOTIF is the hand: one card face down, a pair, three, four, the royal flush, the whole deck. It grows by a card at each drop.
THE STORY is the joke in the title. In the first hook the hand is worth nothing and he bets on it anyway. In the second it is the best there is.
THE HOOK'S WORD is never written: its place is taken by the title's two letters, never set the same way twice (`the_call`).
COLOUR: green felt first; red as the talk gets louder; gold while he is winning; white alone for the bare bars; the blue deck for the
second player; all six only in bars 56-63; then street-lamp gold. MOVEMENT: a card turns over (cnf 8), things on the table sway (cnf 11).
WORDS: the page is optional and is read at runtime. WORDS names seven places by digest; a picture is there with or without them.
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

# --- pictures of this song's own (strokes in a box of -100..100, y up) -------------------------------------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


SUITS = {
    "heart": [[0, -100], [-90, 12], [-72, 74], [-32, 82], [0, 46], [32, 82], [72, 74], [90, 12], [0, -100]],
    "diamond": [[0, -100], [-70, 0], [0, 100], [70, 0], [0, -100]],
    "spade": [[0, 100], [-86, -8], [-66, -56], [-12, -40], [-32, -100], [32, -100], [12, -40], [66, -56], [86, -8], [0, 100]],
    "club": [[-28, -100], [-8, -34], [-58, -62], [-98, -20], [-64, 20], [-20, 10], [-50, 58], [0, 100], [50, 58], [20, 10], [64, 20], [98, -20], [58, -62], [8, -34], [28, -100], [-28, -100]],
}
RED_SUITS = ("heart", "diamond")
RANKS = {
    "A": [[[-56, -100], [0, 100], [56, -100]], [[-34, -24], [34, -24]]],
    "K": [[[-46, 100], [-46, -100]], [[48, 100], [-46, -6], [52, -100]]],
    "Q": [[[0, -92], [-50, -46], [-50, 52], [0, 98], [50, 52], [50, -46], [0, -92]], [[12, -46], [62, -104]]],
    "J": [[[36, 100], [36, -56], [4, -98], [-34, -88], [-48, -46]]],
    "10": [[[-66, 100], [-66, -100]], [[24, -98], [-22, -50], [-22, 50], [24, 98], [70, 50], [70, -50], [24, -98]]],
    "7": [[[-50, 100], [50, 100], [-14, -100]]],
    "2": [[[-48, 52], [-22, 98], [24, 98], [48, 56], [-50, -100], [52, -100]]],
    "B": [[[-46, -100], [-46, 100], [18, 100], [44, 74], [44, 30], [14, 4], [-46, 4]], [[14, 4], [52, -26], [52, -70], [20, -100], [-46, -100]]],
    "S": [[[50, 66], [18, 100], [-22, 100], [-50, 70], [-46, 30], [46, -26], [52, -66], [22, -100], [-20, -100], [-52, -66]]],
    "$": [[[48, 56], [12, 78], [-28, 74], [-46, 44], [-36, 14], [36, -14], [48, -44], [26, -74], [-14, -78], [-48, -56]], [[0, 104], [0, -104]]],
    "20": [[[-92, 56], [-70, 96], [-34, 96], [-14, 56], [-92, -96], [-10, -96]], [[56, -98], [18, -50], [18, 50], [56, 98], [94, 50], [94, -50], [56, -98]]],
    "5": [[[44, 98], [-36, 98], [-44, 16], [10, 28], [48, -8], [46, -60], [10, -98], [-30, -94], [-52, -64]]],
}


def _pip(suit: str, size: float, x: float = 0, y: float = 0, role: int = 1, turn: float = 0) -> list:
    return _all([(role, SUITS[suit])], scale=size / 100, dx=x, dy=y, turn=turn)


def _rank(rank: str, size: float, x: float = 0, y: float = 0, role: int = 1) -> list:
    return _all([(role, s) for s in RANKS[rank]], scale=size / 100, dx=x, dy=y)


def dealt_card(k: int = 0) -> list:
    """A playing card: 0 face down, 1 a corner lifted for a look, 2 the ace of hearts, 3 of spades, 4 of diamonds, 5 of clubs."""
    k %= 6
    if k == 0:
        return [(0, _rect(64, 96)), (1, _rect(50, 82)), (1, [[-50, -82], [50, 82]]), (1, [[-50, 82], [50, -82]]), (1, [[-50, 0], [0, 82], [50, 0], [0, -82], [-50, 0]])]
    if k == 1:
        return [(0, [[-64, 96], [64, 96], [64, -34], [2, -96], [-64, -96], [-64, 96]]), (0, [[64, -34], [-2, -22], [2, -96]]), (1, [[-50, -82], [50, 82]]), (1, [[-50, 82], [30, -44]]),
                *_pip("heart", 11, 24, -46, 2)]
    suit = ("heart", "spade", "diamond", "club")[k - 2]
    return [(0, _rect(64, 96)), *_pip(suit, 38), *_rank("A", 13, -48, 74, 1), *_rank("A", 13, 48, -74, 1)]


def court_card(k: int = 0) -> list:
    """The queen of hearts: 0 looking one way, 1 the other."""
    s = (1, -1)[k % 2]
    queen = [(2, _arc(0, 14, 21, 26, 90, 450, 8)), (1, [[-26, 40], [-32, 74], [-14, 54], [0, 80], [14, 54], [32, 74], [26, 40], [-26, 40]]), (2, [[-21, 26], [-36, -4], [-28, -26]]), (2, [[21, 26], [36, -4], [28, -26]]),
             (2, [[-48, -70], [-34, -34], [0, -20], [34, -34], [48, -70]]), (2, [[s * 4, 18], [s * 14, 18]]), (2, [[s * 2, 0], [s * 12, 2]])]
    return [(0, _rect(66, 98)), *queen, *_pip("heart", 14, 0, -56, 1)]


def poker_chip(k: int = 0) -> list:
    """A chip, face on: its edge marks a notch round on the second step, and on edge, spinning, on the third."""
    k %= 3
    if k == 2:
        return [(0, _arc(0, 0, 34, 94, 90, 450, 14)), (0, _arc(16, 0, 34, 94, 90, -90, 8)), (1, _arc(0, 0, 21, 62, 90, 450, 10)), (1, [[-60, -96], [70, -96]])]
    marks = [(1, [[r * math.cos(a), r * math.sin(a)] for r in (94, 70)]) for i in range(8) for a in [math.radians(45 * i + (0, 22)[k])]]
    return [(0, _arc(0, 0, 94, 94, 90, 450, 16)), (0, _arc(0, 0, 66, 66, 90, 450, 12)), *marks]


def chip_stack(k: int = 0) -> list:
    """Chips piling up: one more on each step, never quite straight."""
    out = []
    for i in range(k % 5 + 1):
        x, y = (0, 7, -5, 8, -3)[i], -76 + 36 * i
        out += [(i % 2, _rect(74, 15, x, y)), (2, [[x - 28, y - 15], [x - 28, y + 15]]), (2, [[x + 28, y - 15], [x + 28, y + 15]])]
    return out


def card_house(k: int = 0) -> list:
    """A house of cards: 0 two storeys, 1 three, 2 it leans, 3 down."""
    k %= 4
    if k == 3:
        flat = [((-62, -78), 4), ((-6, -80), -8), ((58, -76), 6), ((-34, -58), 24), ((30, -52), -28), ((2, -26), 62)]
        return [(i % 2, _all([(0, _rect(34, 5))], dx=x, dy=y, turn=t)[0][1]) for i, ((x, y), t) in enumerate(flat)] + [(2, [[-98, -92], [98, -92]])]
    floors, lean = (2, 3, 3)[k], (0, 0, 14)[k]
    out, h = [], 58
    for f in range(floors):
        n, y = floors - f, -88 + f * (h + 4)
        x0 = -30 * n + lean * f
        out.append((f % 2, [[x0 + 30 * j + (lean * .7 if j % 2 else 0), y + (h if j % 2 else 0)] for j in range(2 * n + 1)]))
        if n > 1:
            out.append((2, [[x0 + 18, y + h + 2], [x0 + 60 * n - 18 + lean, y + h + 2]]))
    return out + [(2, [[-98, -92], [98, -92]])]


def poker_face(k: int = 0) -> list:
    """The player: dark glasses under a dealer's shade, mouth in a straight line. 1 a bead of sweat, 2 the grin."""
    k %= 3
    mouth = ([[-26, -44], [26, -44]], [[-26, -44], [-8, -40], [10, -46], [26, -42]], [[-38, -30], [-22, -54], [22, -54], [38, -30]])[k]
    out = [(0, _arc(0, 0, 68, 88, 155, 385, 10)), (1, [[-88, 30], [-70, 52], [0, 62], [70, 52], [88, 30], [0, 42], [-88, 30]]), (0, _arc(0, 50, 64, 46, 170, 10, 5)),
           (2, [[-54, 18], [-8, 18], [-14, -10], [-46, -10], [-54, 18]]), (2, [[54, 18], [8, 18], [14, -10], [46, -10], [54, 18]]), (2, [[-8, 14], [8, 14]]), (0, mouth)]
    return out + ([(1, [[82, 14], [73, -8], [82, -18], [91, -8], [82, 14]])] if k == 1 else [(1, [[-30, -42], [30, -42]])] if k == 2 else [])


def gavel(k: int = 0) -> list:
    """A judge's gavel: raised, then down on its block."""
    hammer = [(0, _rect(38, 20)), (1, [[-26, 20], [-26, -20]]), (1, [[26, 20], [26, -20]]), (0, [[-5, -20], [-5, -118], [5, -118], [5, -20]])]
    block = [(0, _rect(46, 9, -34, -76)), (1, [[-94, -90], [26, -90]])]
    if k % 2:
        return block + _all(hammer, turn=82, dx=-34, dy=-24, scale=.9) + [(2, [[x, -58], [x * 1.0 + d, -38]]) for x, d in ((-92, -8), (24, 8))] + [(2, [[-98, -70], [-88, -66]])]
    return block + _all(hammer, turn=38, dx=-30, dy=48, scale=.9)


def fruit_machine(k: int = 0) -> list:
    """A fruit machine: 0 its reels at odds, 1 three sevens and the lever down."""
    k %= 2
    reel = (lambda i, x: _rank("7", 19, x, 12, 1)) if k else (lambda i, x: _pip(("heart", "diamond", "spade")[i], 18, x, 12, 1))
    out = [(0, [[-74, -92], [-74, 52], [-50, 84], [38, 84], [62, 52], [62, -92], [-74, -92]]), (2, _rect(60, 30, -6, 12))]
    out += [(2, [[x, -18], [x, 42]]) for x in (-26, 14)] + [p for i, x in enumerate((-46, -6, 34)) for p in reel(i, x)]
    y = (62, -26)[k]
    return out + [(0, [[62, 4], [80, 4], [86, y]]), (1, _arc(86, y + (9 if not k else -9), 9, 9, 90, 450, 6)), (0, _rect(34, 10, -6, -62))]


def tree_lift(k: int = 0) -> list:
    """Somebody picks up a whole palm tree: 0 to the chest, 1 over his head, one-handed for a moment."""
    y = (6, 62)[k % 2]
    tree = [(1, [[-86, y - 6], [-30, y], [30, y + 2], [64, y + 10]]), (2, [[64, y + 10], [78, y + 34], [70, y + 50]]), (2, [[64, y + 10], [96, y + 22], [100, y + 6]]), (2, [[64, y + 10], [94, y - 6], [92, y - 24]]),
            (2, [[64, y + 10], [72, y - 14], [62, y - 28]]), (1, [[-98, y + 8], [-86, y - 6], [-98, y - 4], [-86, y - 6], [-96, y - 18]])]
    arms = [[-22, y - 2], [-34, y - 26 if k % 2 else y - 14], [0, 14], [34, y - 24 if k % 2 else y - 14], [22, y]]
    return tree + [(0, _arc(0, 34, 11, 13, 90, 450, 6)), (0, arms), (0, [[0, 22], [0, -34]]), (0, [[-34, -92], [-26, -58], [0, -34], [26, -58], [34, -92]])]


def market_line(k: int = 0) -> list:
    """A graph on its axes: 0 falling, 1 climbing back out."""
    line = [[-78, 64], [-48, 24], [-26, 44], [6, -18], [26, 6], [72, -58]]
    if k % 2:
        line = [[-x, y] for x, y in reversed(line)]
    (x, y), s = line[-1], (1, -1)[k % 2]
    return [(0, [[-92, 88], [-92, -88], [94, -88]]), (1, line), (1, [[x - 26, y + 6 * s], [x, y], [x - 2, y + 28 * s]]), *[(2, [[-98, q], [-86, q]]) for q in (44, 0, -44)]]


def flying_bills(k: int = 0) -> list:
    """Banknotes thrown up: they tumble to new places on the next step."""
    spots = (((-60, 58), 24), ((22, 70), -16), ((70, 4), 40), ((-30, -8), -30), ((30, -62), 14)) if not k % 2 else (((-68, 14), -34), ((-10, 74), 18), ((62, 50), -20), ((14, -14), 32), ((-34, -66), -12))
    return [p for i, ((x, y), t) in enumerate(spots) for p in _all([(i % 2, _rect(32, 17)), (2, _arc(0, 0, 9, 10, 90, 450, 4))], dx=x, dy=y, turn=t)]


def stop_light(k: int = 0) -> list:
    """A traffic light: 0 red, burning, 1 green."""
    on = (0, 2)[k % 2]
    out = [(0, _rect(36, 88))] + [(1 if i == on else 0, _arc(0, 56 - 56 * i, 20, 20, 90, 450, 8)) for i in range(3)]
    y = 56 - 56 * on
    return out + [(1, _arc(0, y, 10, 10, 90, 450, 6))] + [(1, [[s * 48, y + d], [s * 92, y + 2.2 * d]]) for s in (-1, 1) for d in (-14, 0, 14)]


def price_tag(k: int = 0) -> list:
    """A price tag on its string: 0 marked, 1 struck through."""
    tag = _all([(0, [[-50, 62], [-22, 92], [22, 92], [50, 62], [50, -84], [-50, -84], [-50, 62]]), (0, _arc(0, 66, 9, 9, 90, 450, 6)), *_rank("$", 40, 0, -10, 1)], turn=-14, scale=.88)
    return tag + ([(2, [[-86, -62], [86, 62]]), (2, [[-86, 62], [86, -62]])] if k % 2 else [(2, [[14, 58], [40, 84], [26, 98]])])


MINE = {
    "dealt_card": icons.Icon(dealt_card, 6, {8: 160}, "a card, face down, peeked at, then an ace of each suit"),
    "court_card": icons.Icon(court_card, 2, {8: 150}, "the queen of hearts, turning her head"),
    "poker_chip": icons.Icon(poker_chip, 3, {6: 170}, "a chip, turning, then spinning on its edge"),
    "chip_stack": icons.Icon(chip_stack, 5, {11: 90}, "a pile of chips, one more each step"),
    "card_house": icons.Icon(card_house, 4, {11: 80}, "a house of cards goes up, leans and falls"),
    "poker_face": icons.Icon(poker_face, 3, {11: 60}, "a player in dark glasses: nothing, a bead of sweat, a grin"),
    "gavel": icons.Icon(gavel, 2, {11: 70}, "a gavel, raised and struck"),
    "fruit_machine": icons.Icon(fruit_machine, 2, {11: 100}, "a fruit machine, then three sevens"),
    "tree_lift": icons.Icon(tree_lift, 2, {11: 70}, "a palm tree lifted overhead"),
    "market_line": icons.Icon(market_line, 2, {11: 60}, "a graph falling, then climbing"),
    "flying_bills": icons.Icon(flying_bills, 2, {11: 110}, "banknotes in the air"),
    "stop_light": icons.Icon(stop_light, 2, {11: 60}, "a traffic light, red then green"),
    "price_tag": icons.Icon(price_tag, 2, {11: 90}, "a price tag, then struck through"),
}
icons.add(MINE, {"dealt_card": (3, {"playful"}), "court_card": (3, {"playful", "people"}), "poker_chip": (3, {"playful", "party"}), "chip_stack": (3, {"playful", "party"}),
                 "card_house": (3, {"playful", "story"}), "poker_face": (3, {"playful", "people"}), "gavel": (3, {"story"}), "fruit_machine": (4, {"playful", "party"}),
                 "tree_lift": (3, {"playful", "people"}), "market_line": (2, {"story"}), "flying_bills": (4, {"playful", "party"}), "stop_light": (3, {"travel"}),
                 "price_tag": (2, {"playful"})})


# --- the song's grid ----------------------------------------------------------------------------------------------

TITLE = "On BS"
ARTIST = "Drake, 21 Savage"
AUDIO = "music/on-bs.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "on-bs-lyrics.txt"
DURATION = 261.544
BPM = 79.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.017
G = m.Grid(BPM)

SECTIONS = [(0, "the table"), (4, "verse 1: green cards"), (12, "verse 1: red cards"), (20, "verse 1: winning"), (32, "hook 1: the bluff"), (40, "breaking a chip"),
            (44, "verse 2: the blue deck"), (55, "the ghost"), (56, "hook 2: the call, RAINBOW"), (64, "the city, in haze"), (74.6, "the drive"), (79, "the names"), (81.5, "the road"),
            (84.6, "the title")]
DROPS = (20, 32, 44, 56)                     # the bars the bass comes back on
PEAK, PEAK_END = 56, 64                      # the only bars the rainbow is allowed in
BLACKOUT = 0.98                              # seconds of dark before a drop: what a list needs after it, and a tenth
HAZE_DROPS = tuple(n for r in [random.Random("on-bs")] for n in DROPS if r.random() < 1 / 3)
HAZE_BARS = (65, 74)                         # beams only
BUILTINS = {81: "prog:animation_a:46", 83: "prog:animation_a:20"}      # a hexagon tunnel; a bird of prey
# The least a picture sways (cnf 11), from a bar on: how loud the table is.
SWAY_FROM = ((0, 60), (4, 115), (12, 150), (20, 140), (32, 160), (40, 60), (44, 140), (56, 190), (64, 110))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'intro')}"


# --- the voice: where each line of the page starts, as (bar, beat) ------------------------------------------------

ONSETS = [(2, 3.5), (3, 3.0), (4, 3.05), (5, 3.05), (6, 2.8), (7, 2.95), (8, 2.6), (9, 3.1), (10, 2.9), (12, 1.45), (12, 3.0), (13, 3.45), (14, 2.65), (15, 3.35),
          (16, 1.0), (16, 2.75), (17, 3.0), (18, 3.0), (20, .5), (20, 3.85), (21, 3.0), (22, 3.1), (23, 2.95), (24, 2.85), (25, 2.9), (26, 3.0), (27, 3.0), (28, 3.0), (29, 2.9), (30, 2.95),
          *[(n, 1.45) for n in range(32, 40)], (39, 3.45), (42, .5), (43, 1.0),
          (44, .75), (45, 1.05), (46, 1.0), (47, 1.0), (48, 1.05), (49, .95), (50, .6), (51, .5), (52, .45), (53, .75), (54, .45), (55, .65),
          *[(n, 1.45) for n in range(56, 64)],
          (64, .2), (65, .95), (66, 1.55), (67, 2.4), (68, 1.5), (69, 1.3), (70, 1.2), (71, 1.8), (72, .15), (73, 2.2), (74, 2.85), (75, 1.45), (76, 1.0), (77, 1.8), (78, 2.15), (79, 1.4),
          (81, 1.6), (82, 2.2), (83, 3.05), (84, 3.1), (85, .95)]

# The only words of the page that may be shown: (its line, its place in the line, sha-256). Anything else fails closed.
WORDS = {"a": (9, -1, "91562eb1c667"), "b": (12, -1, "c3eefb58d7c4"), "c": (15, -1, "5873102fa095"), "d": (17, -1, "4194b692f578"), "e": (22, 4, "65ea0d9bd9de"), "f": (22, -1, "0cc593dd74de"),
         "g": (61, 6, "35af25f5a5fd")}
OWN_WORDS = ("ON BS", "DRAKE", "21 SAVAGE", "BS", "ALL IN")


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot for each line of the page, at the beat it is rapped on. The page has no section headers: its first line is
    its title, and the rest are dealt out in order."""
    rows = [Slot(n + b / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, b) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and lines[0].casefold() == f"{CREDITS[0]} - {TITLE}".casefold():
        lines = lines[1:]
    for slot, text in zip(rows, lines):
        slot.text, slot.yours = text, bool(text)
    return rows, [f"expected {len(rows)} lines, found {len(lines)}"] if lines and len(lines) != len(rows) else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Where each line lands. Only the length of a line is printed: never its words."""
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:9} {bar(s.bar):7.2f} s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in rows] + notes)


def token(rows: list[Slot], key: str) -> str | None:
    """One of WORDS in capitals, if the page has exactly that word in that place."""
    line, place, digest = WORDS[key]
    words = re.findall("[a-z0-9]+", (rows[line].text or "").lower())
    if -len(words) <= place < len(words) and hashlib.sha256(words[place].encode()).hexdigest()[:12] == digest:
        return words[place].upper()
    return None


CREDITS = ("DRAKE", "21 SAVAGE")

# --- cards, hands and this song's own beams -------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
FELT = ("green", "white", "red")             # (the card, what is on it, the suit)
LOUD = ("red", "white", "green")
GOLD = ("yellow", "white", "green")
BARE = ("white", "white", "red")
BLUE_DECK = ("cyan", "white", "red")
STREET = ("yellow", "white", "cyan")
LEAN = (-7, 5, -4, 8, -9, 4)                 # degrees: no two cards are thrown down alike
SUIT_ORDER = ("spade", "heart", "club", "diamond")


def put(parts: list, colors: tuple, x: float = 0, y: float = 0, size: float = 100, turn: float = 0) -> list[list[int]]:
    return icons.render(parts, colors, size, x, y, turn)


def P(name: str, k: int, colors: tuple, size: float = 250, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    return icons.icon(name, k, colors, size, x, y, **how)


def rim(color: str = "green", y: float = -238) -> list[list[int]]:
    """The near edge of the table."""
    return put([(0, _arc(0, y, 325, 80, 180, 360, 8))], (color,))


def hand(cards: list[tuple], colors: list[str], ink: str = "white", red: str = "red", step: float = 15, reach: float = 318, big: bool = True) -> list[list[int]]:
    """A hand of cards held up and fanned: cards = [(rank, suit)], the last one on top and whole, the rest showing their
    left edge and their corner. colors: one a card. reach: how far from the centre it may go: it is as big as that allows."""
    n, w, h, parts = len(cards), 88, 134, []
    pivot = -1.7 * h
    strip = math.radians(step) * (h - pivot) * .98
    for i, (rank, suit) in enumerate(cards):
        turn = step * ((n - 1) / 2 - i)
        ink_ = red if suit in RED_SUITS else ink
        c = (colors[i % len(colors)], ink_)
        top = i == n - 1
        edge = _rect(w, h) if top else [[-w + strip * .45, -h], [-w, -h], [-w, h], [-w + strip, h]]
        part = [(0, edge), *_rank(rank, 21, -w + 27, h - 32), *_pip(suit, 15, -w + 27, h - 78)]
        if top and big:
            part += _pip(suit, 40, 14, -10)
        parts.append((_all(_all(part, dy=-pivot), turn=turn), c))
    xs, ys = zip(*[p for part, _ in parts for _, stroke in part for p in stroke])
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    f = 100 * reach / max(max(xs) - mx, max(ys) - my)
    return [q for part, c in parts for q in put(_all(part, dx=-mx, dy=-my), c, size=f)]


def royal(colors=SIX) -> list[list[int]]:
    return hand([("10", "heart"), ("J", "heart"), ("Q", "heart"), ("K", "heart"), ("A", "heart")], list(colors), "white", "white", 15.5, 326)


def deck_wheel(n: int = 12, colors=SIX) -> list[list[int]]:
    """The whole deck opened into a wheel, a colour a card, a chip at the hub."""
    out = []
    for i in range(n):
        out += put(_all([(0, _rect(38, 98, 0, 218))], turn=360 * i / n), (colors[i % len(colors)],))
    return out + put([(0, _arc(0, 0, 62, 62, 90, 450, 10))], ("white",))


def ace(card: str = "green", mark: str = "white", budget: int = 60) -> list[list[int]]:
    """THE ACE of this deck: the A-Knot."""
    return brand.knot(mark, size=250, budget=budget) + put([(0, _rect(196, 288)), *_pip("diamond", 26, -160, 246), *_pip("diamond", 26, 160, -246)], (card, card))


def value_chip(rank: str, size: float, x: float = 0, y: float = 0, colors=("white", "white"), notches: int = 8) -> list[list[int]]:
    """A chip with its value on it."""
    marks = [(0, [[r * math.cos(a), r * math.sin(a)] for r in (98, 76)]) for i in range(notches) for a in [2 * math.pi * i / notches]]
    return put([(0, _arc(0, 0, 98, 98, 90, 450, 12)), *marks, *_rank(rank, 44)], colors, x, y, size)


def riffle(a, b, k=0):
    """The deck riffled: a card snapping round a notch at a time."""
    d = (4, -4, 6)[k % 3]
    return [m.spec(m.BOX, color=b if i % 4 == 0 else a, rotate=(32 - 3.5 * d + d * i) // 1 % 65, size=(0, 34)[i % 2], hmove=(205, 0, 0)[k % 3], vmove=(0, 0, 205)[k % 3]) for i in range(8)]


def answer(a, b, k=0):
    """Call and answer: a card slapped down on the beat, a chip spun on the snare."""
    card = (m.BOX, m.DIAMOND, m.BOX)[k % 3]
    chip = (m.RING, m.DASH_RING, m.SAW_RING)[k % 3]
    return [m.spec(card, color=a, rotate=(32, 64, 28)[k % 3], zoom=195), m.spec(card, color=a, size=44, rotate=(37, 58, 36)[k % 3]), m.spec(m.X, color=a, rotate=180), m.OFF,
            m.spec(chip, "arcs", color=b, vflip=200, zoom=180), m.spec(chip, "arcs", color=b, size=60, vflip=220), m.spec(m.FOUR_RINGS, "arcs", color=b, rotate=200), m.OFF]


def spinning_chips(a, b, k=0):
    """Chips spun on the table: rings turning over fast, one after another."""
    pics = (m.RING, m.DASH_RING, m.RING, m.SAW_RING)
    return [m.spec(pics[(i + k) % 4], "arcs", color=(a, b)[i % 2], size=(0, 70, 30, 110)[i % 4], vflip=(210, 180)[i % 2], hflip=(0, 190)[(i // 2 + k) % 2], rotate=170) for i in range(8)]


def diamonds(a, b, k=0):
    """Diamonds rushing up out of the table."""
    return [m.spec(m.DIAMOND, color=(a, b)[i // 4 % 2], size=(200, 130, 60, 0)[i % 4], rotate=(64, 48)[(i + k) % 2], zoom=190, vmove=(0, 205)[k % 2]) for i in range(8)]


def lamp(a, b, k=0):
    """The lamp over the table, swung by its cord."""
    swing = (32, 38, 44, 38, 32, 26, 20, 26)
    return [m.spec((m.VEE, m.Y3)[k % 2], color=a if i % 4 else b, rotate=swing[i]) for i in range(8)]


def switched_on(a, b, k=0):
    """Street lights coming on: one beam, two, a row, the whole street."""
    order = (m.VLINE, m.SIDES, m.BARS, m.FAN5)
    return [m.spec(order[i // 2], color=b if i % 2 == 0 else a, hmove=(0, 150)[i % 2], zoom=(0, 150)[k % 2]) for i in range(8)]


OWN_BEAMS = {"riffle": riffle, "answer": answer, "spinning_chips": spinning_chips, "diamonds": diamonds, "lamp": lamp, "switched_on": switched_on}


# --- the score --------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed, self.dealt, self.held = rows, [], 0, 0

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict, row: int | None = None, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is. row: the line of the page it belongs to."""
        at = bar(n, beat)
        if 0 < move.get(11, 0) and text is None:      # words sway only as far as they still read
            move = {**move, 11: max(move[11], next(w for first, w in reversed(SWAY_FROM) if n >= first))}
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, role=None if row is None else f"line {row}", row=row, **tags)

    def new_hand(self) -> None:
        """The cards are gathered in: the next one dealt is the first of a hand."""
        self.held = 0

    def card(self, n: float, beat: float, name: str, k: int, colors: tuple, row: int | None = None, note: str = "", word: str | None = None, move: dict | None = None, size: float = 142,
             **how) -> show.Cue | None:
        """The line's picture on a card, thrown down at an angle of its own over the cards already in the hand (up to three edges
        of them show). word: a key of WORDS, set under the picture when the page has it."""
        edge, ink, pip = colors
        room = min(self.room(bar(n, beat)), 118)
        lean, suit = LEAN[self.dealt % len(LEAN)], SUIT_ORDER[self.dealt % 4]
        under, self.dealt, self.held = min(self.held, 3), self.dealt + 1, self.held % 4 + 1
        w, h = 186, 262
        said = token(self.rows, word) if word else None
        inks = (ink, pip, edge) if name in MINE else (ink, pip)
        if said:
            pts = P(name, k, inks, 100, y=88, **how)
            pts += m.lettering(said, "Futural", "white", 115, y=-118, width=w - 42, budget=max(30, min(78, room - len(pts) - 12)))
        else:
            pts = P(name, k, inks, size, **how)
        note = note or icons.ICONS[name].note
        parts = [(0, _rect(w, h))]
        pips = _pip(suit, 24, -w + 36, h - 40) + _pip(suit, 24, w - 36, -h + 40, turn=180)
        if len(pts) + len(put(parts + pips, (edge, pip))) <= room:
            parts = parts + pips
        frame = put(parts, (edge, pip))
        for i in range(under):                          # the edges of the cards it lies on
            d = 24 * (i + 1)
            strip = put([(0, [[-w - d, -h + d], [-w - d, h + d * .55], [w - d, h + d * .55]])], (edge,))
            if len(pts) + len(frame) + len(strip) <= room:
                frame += strip
        whole = [[round(q) for q in xy] + p[2:] for p in pts + frame for xy in [_turned(p[0], p[1], 0 if said else lean)]]
        reach = max(max(abs(p[0]), abs(p[1])) for p in whole)
        if reach > 332:
            whole = art.shift(whole, scale=332 / reach)
        turned = move or ({11: 105} if said else {8: 150 + 6 * (self.dealt % 5)} if self.dealt % 2 else {11: 90, 8: 156})
        return self.pic(n, beat, f"dealt: {note}" + (", with the line's word" if said else ""), whole, turned, row, said, look=f"icon:{name}", card=True)

    def loose(self, n: float, beat: float, name: str, k: int, colors: tuple, row: int | None = None, note: str = "", size: float = 262, move: dict | None = None, y: float = 18,
              table: bool = True, **how) -> show.Cue | None:
        """The same line's second picture, off its card and big, standing on the table."""
        edge, ink, pip = colors
        pts = P(name, k, (ink, pip, edge) if name in MINE else (ink, pip), size, y=y if table else 0, **how)
        room = min(self.room(bar(n, beat)), art.DRAW_POINT_BUDGET)
        if table and len(pts) + 12 <= room:
            pts = pts + rim(edge)
        return self.pic(n, beat, note or icons.ICONS[name].note, pts, move or {11: 80}, row, look=f"icon:{name}")

    def specs(self, n: float, beat: float, label: str, specs: list, beats: float = 2, look: str = "", raw: list | None = None) -> show.Cue | None:
        """A Program list on bar n + beat. One that is too long to send in time keeps its first six steps, or four."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = raw or (G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0]))
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            need = show.cue_seconds(cue.commands[:1] if chained else cue.commands) + show.COMMAND_GAP_SECONDS + 0.105
            if last is None or at - need >= last.at - 1e-6:
                return self._add(cue, scenes=scenes, look=look)
            if raw or len(specs) <= 4:
                self.missed.append(f"{where(at)} beat {beat}: {label} (needs {need / BEAT:.2f} beats, has {(at - last.at) / BEAT:.2f})")
                return None
            specs = specs[:len(specs) - 2]

    def beam(self, n: float, beat: float, name: str, a: str, b: str, k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern (the kit's, or this song's OWN_BEAMS), its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        if name in OWN_BEAMS:
            specs = OWN_BEAMS[name](ca, cb, k)
        else:
            fn, k = m.PATTERNS[name], k % 4
            specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
        elif wrap == "strobe":
            specs = m.strobe(specs)
        elif wrap == "rainbow":
            specs = m.also(m.tint(specs, m.OWN), flow=(200, 250)[k % 2])
        return self.specs(n, beat, f"beams in every colour: {name}" if wrap == "rainbow" or name == "burst" else f"{a} and {b} beams: {name}", specs[:steps], beats, look=f"beam:{name}")

    def lib(self, n: float, beat: float, name: str, colors: tuple, beats: float = 4, move: dict | None = None, row: int | None = None) -> show.Cue | None:
        """A look from the shared library: a drawn one thinned to the room there is, or a built-in graphic."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors)[0]
        if step.scenes:
            return self.specs(n, beat, library.get(name).note, [], look=name, raw=step.scenes)
        motion_ = move or {i: v for i, v in (step.motion or {}).items() if i != 5} or {8: 150}
        note = {"logo": "the A-Knot", "haze": "haze", "geo": "lines", "reel": "beams"}[name.split(":")[0]]
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        return self.pic(n, beat, f"{note}: {name.split(':')[1].replace('_', ' ')}", points, motion_, row, look=name)

    def hit(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The dark, then one bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="hit")

    def riser(self, n: float, beat: float, label: str, color: int, beats: float) -> None:
        """An accelerating strobe: a card, dark, a card, dark, tightening into the hole before a drop."""
        scenes = G.riser(lambda i: m.spec(m.BOX, color=color, rotate=(20 + 6 * i) % 65, size=max(0, 90 - 22 * i)), beats, .3, .1)
        self.specs(n, beat, label, [], look="riser", raw=scenes)

    def motif(self, n: float, beat: float, count: int, label: str, points: list, move: dict) -> None:
        self.pic(n, beat, f"THE HAND, {label}", points, move, look="motif", motif=count)


def _turned(x: float, y: float, degrees: float) -> tuple[float, float]:
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return x * c - y * s, x * s + y * c


def _intro(s: Score) -> None:
    """Bars 0-3: the table is laid. A sheet of green light, the lamp, the deck riffled, one card face down, the title."""
    s.dark(-1.2, "dark")
    s.beam(0, 0, "liquid", "green", "white", 0)
    s.beam(0, 2, "lamp", "green", "white", 0, 4)
    s.beam(1, 0, "riffle", "green", "white", 0, 2)
    s.motif(1, 2, 1, "one card, face down, turning in the lamp light", P("dealt_card", 0, ("white", "green"), 262) + rim("green"), {8: 150})
    s.pic(2, .2, "the title on a card (Futural)", m.lettering("ON", "Futural", "white", 150, y=110, budget=40) + m.lettering("BS", "Futural", "red", 150, y=-90, budget=50) + put([(0, _rect(196, 290))], ("green",)),
          {11: 60}, text="ON BS", look="title")
    s.loose(2, 3.4, "dealt_card", 1, FELT, 0, "a corner lifted: a look at what he has", 240, {11: 90})
    s.loose(3, 1.3, "poker_face", 0, FELT, 0, "the player: dark glasses, not a flicker", 262, {11: 60})


def _verse_green(s: Score) -> None:
    """Bars 4-11. A line a bar, a card a line."""
    c = FELT
    s.card(3, 3.0, "scissors", 0, c, 1, "scissors")
    s.loose(4, .9, "thread_shears", 1, c, 1, "the thread cut", 262, {8: 150})
    s.card(4, 3.05, "tower_blocks", 0, c, 2, "tower blocks")
    s.loose(5, .9, "car_front", 1, c, 2, "a car parked outside them, lamps on", 240, {8: 138})
    s.card(5, 3.05, "court_card", 0, c, 3, "the queen of hearts", size=150)
    s.beam(6, .6, "riffle", "green", "white", 1)
    s.beam(6, 1.6, "cross_click", "white", "red", 0, 2)
    s.card(6, 2.95, "lightbulb", 0, c, 4, "a light bulb, off")
    s.loose(7, .9, "lightbulb", 1, c, 4, "it comes on", 262, {8: 150})
    s.new_hand()
    s.card(7, 2.95, "court_ball", 0, c, 5, "a ball, seen from the good seats")
    s.beam(8, .5, "ladder", "green", "white", 0)
    s.beam(8, 1.4, "fan_scan", "green", "white", 1, 2)
    s.card(8, 2.85, "pressure_gauge", 1, c, 6, "a gauge, rising")
    s.loose(9, .8, "pressure_gauge", 3, c, 6, "its needle in the red", 285, {6: 140}, table=False)
    s.card(9, 3.1, "road", 0, c, 7, "a street")
    s.loose(10, .9, "open_book", 0, c, 7, "a book, shut", 262, {8: 145})
    s.card(10, 2.9, "signature", 0, c, 8, "a pen starts writing")
    s.loose(11, .8, "signature", 3, c, 8, "and signs it off", 262)
    s.pic(11, 2.7, "THE ACE of this deck: the A-Knot", ace("green"), {8: 150}, look="logo:ace")


def _verse_red(s: Score) -> None:
    """Bars 12-19: the cards turn red, the bass stops for a beat."""
    c = LOUD
    s.new_hand()
    s.card(12, .9, "stopwatch", 1, c, 9, "a stopwatch", "a")
    s.card(12, 3.0, "theatre_marquee", 1, c, 10, "a theatre front, its lamps lit")
    s.loose(13, .8, "door", 1, c, 10, "the way out", 262, {8: 160})
    s.beam(13, 2.3, "pinwheel", "red", "white", 0, 2)
    s.loose(13, 3.7, "dartboard", 1, c, 11, "a dart in the board", 262, {6: 160}, table=False)
    s.loose(14, 1.2, "dartboard", 2, c, 11, "and one in the middle", 280, {6: 215}, table=False)
    s.card(14, 2.95, "door", 2, c, 12, "a door, wide open")
    s.card(15, .9, "padlock", 0, c, 12, "a padlock: it is shut after all", "b")
    s.card(15, 3.2, "question", 0, c, 13, "nobody knows", move={8: 165})
    s.card(16, .9, "market_line", 0, c, 14, "a graph, falling")
    s.card(16, 2.75, "ten_gallon", 0, c, 15, "a wide hat", "c")
    s.loose(17, .5, "market_line", 1, c, 15, "the graph again, climbing", 250, {8: 145})
    s.beam(17, 2.0, "gate_rush", "red", "white", 1, 2)
    s.card(17, 3.4, "headphones", 0, c, 16, "headphones")
    s.loose(18, 1.0, "people", 1, c, 16, "friends, waving", 262, {8: 155})
    s.card(18, 2.9, "scales", 0, c, 17, "a pair of scales")
    s.card(19, .8, "gavel", 1, c, 17, "the gavel comes down", "d")


def _verse_gold(s: Score) -> None:
    """Bars 20-31: he is winning. Gold, and a picture to every boast."""
    c, y, w = GOLD, "yellow", "white"
    s.hit(20, m.DIAMOND, "lines", m.GOLD, "DROP: a gold diamond, spinning, as the bass comes back", rotate=170, zoom=165)
    s.motif(20, 1.6, 2, "a pair", hand([("A", "spade"), ("K", "heart")], ["yellow", "yellow"], step=17, reach=290), {8: 158})
    s.card(20, 3.85, "spanish_guitar", 0, c, 19, "a guitar")
    if 20 in HAZE_DROPS:
        s.lib(21, 1.4, "haze:fan_swing", (y, w))
    else:
        s.beam(21, 1.4, "spinning_chips", y, w, 0)
    s.new_hand()
    s.card(21, 3.0, "gem", 0, c, 20, "a cut stone")
    s.loose(22, .8, "gem", 1, c, 20, "it flashes, over water", 200, {8: 150}, y=70)
    s.card(22, 3.0, "airliner", 0, c, 21, "a jet")
    s.loose(23, .8, "globe", 1, c, 21, "the world, a pin in it", 262, {8: 160}, table=False)
    s.card(23, 2.85, "fruit_machine", 0, c, 22, "a fruit machine, spinning", "e")
    s.card(24, .9, "palm_sunset", 0, c, 22, "an island, the sun going down", "f")
    s.card(24, 2.95, "fashion_camera", 1, c, 23, "a camera at the end of a runway")
    s.beam(25, .5, "diamonds", y, w, 1)
    s.card(25, 2.9, "singer", 1, c, 24, "somebody singing")
    s.loose(26, .9, "crown", 1, c, 24, "a crown, tipped", 255)
    s.card(26, 3.0, "runner", 0, c, 25, "somebody running the wrong way", mirror=True)
    s.beam(27, .5, "ladder", y, "green", 1)
    s.beam(27, 1.4, "sweep", w, y, 1, 2)
    s.card(27, 3.0, "tree_lift", 0, c, 26, "he gets his arms round a palm tree", size=150)
    s.loose(28, .9, "tree_lift", 1, c, 26, "and over his head with it", 262)
    s.card(28, 3.0, "exposure_camera", 2, c, 27, "a camera, flashing")
    s.loose(29, .8, "poker_face", 0, c, 27, "the player lets nobody see his face", 262)
    s.card(29, 2.9, "record", 1, c, 28, "a record")
    s.lib(30, .9, "logo:knot_badge", (w, y), move={8: 160})
    s.card(30, 2.95, "telephone", 0, c, 29, "a telephone")
    s.loose(31, .5, "telephone", 2, c, 29, "it will not stop ringing", 262, {11: 150}, table=False)


def the_call(k: int, colors: tuple, size: float = 1.0) -> tuple[list[list[int]], dict, str]:
    """The title's two letters for the word on the hook's call, set another way each time: (points, motion, how)."""
    a, b, c = colors
    letters = [(0, x) for x in RANKS["B"]], [(1, x) for x in RANKS["S"]]
    pair = lambda h, gap, y=0: put(_all(letters[0], scale=h / 100, dx=-gap, dy=y) + _all(letters[1], scale=h / 100, dx=gap, dy=y), (a, b))
    k %= 6
    if k == 0:
        return pair(118, 88) + put([(0, _rect(200, 285))], (c,)), {11: 90}, "on one card"
    if k == 1:
        return pair(92, 150) + put([(0, _all([(0, _rect(118, 190))], dx=x, turn=t)[0][1]) for x, t in ((-152, 5), (152, -5))], (c,)), {11: 110}, "a letter to a card"
    if k == 2:
        return pair(104, 78) + put([(0, _arc(0, 0, 300, 300, 90, 450, 20)), *[(0, [[r * math.cos(t), r * math.sin(t)] for r in (300, 240)]) for i in range(8) for t in [math.pi * (i + .5) / 4]]], (c,)), {11: 80}, "on a chip"
    if k == 3:
        return pair(150, 120) + m.rays_round(8, c, 262, 330), {11: 170}, "with rays bursting round it"
    if k == 4:
        return icons.double_vision(pair(150, 116), 14, (a, c), 8), {11: 60}, "seen double"
    return pair(120, 92) + put([(0, _all([(0, SUITS["diamond"])], scale=3.25)[0][1]), (0, _all([(0, SUITS["diamond"])], scale=2.85)[0][1])], (c,)), {11: 100}, "in a diamond"


def _say(s: Score, n: float, beat: float, k: int, colors: tuple, row: int) -> None:
    pts, move, how = the_call(k, colors)
    s.pic(n, beat, f"the call, {how}", pts, move, row, text="BS", look=f"call {k}")


def _hook_bluff(s: Score) -> None:
    """Bars 32-39: the bluff. A call on every third beat and bar line, answered on the snare; the chips climb on nothing at all."""
    r, w, g = "red", "white", "green"
    s.riser(31, 2.0, "riser: cards flicked faster and faster", m.WHITE, .7)
    s.hit(32, m.BOX, "lines", m.RED, "DROP: a card as big as the wall, spinning", rotate=205, zoom=190)
    s.motif(32, 1.93, 3, "three of a kind, held close", hand([("A", "spade"), ("A", "heart"), ("A", "club")], [r, r, r], step=17, reach=300), {8: 164})
    s.beam(33, 0, "answer", r, w, 0, 2)
    _say(s, 33, 1.93, 0, (w, w, r), 31)
    s.beam(34, 0, "spinning_chips", w, r, 1)
    s.loose(34, 1.93, "chip_stack", 1, (r, w, g), 32, "two chips in", 262, {8: 150})
    s.pic(34, 3.0, "answered: a third", P("chip_stack", 2, (w, g, r), 262, y=18), {8: 165}, 32, look="icon:chip_stack")
    if 32 in HAZE_DROPS:
        s.lib(35, .1, "haze:scissor_planes", (r, w), move={7: 210})
    else:
        s.beam(35, .5, "lattice", r, w, 0, 1.4)
    _say(s, 35, 1.93, 3, (r, w, g), 33)
    for i, (beat, k, note) in enumerate(((-.07, 2, "an ace on the call"), (1, 3, "another, on the snare"), (1.93, 4, "and another"), (3, 5, "and another"))):
        s.pic(36, beat, f"dealt on the beat: {note}", put(dealt_card(k)[:2], (("red", "white")[i % 2], ("white", "red")[i % 2]), 0, 0, 290, LEAN[i]), {8: 190}, 33 + i // 2, look=f"icon:dealt_card {k}")
    s.beam(37, .5, "star_strobe", r, w, 1, 1.4)
    s.pic(37, 1.93, "raised again: the A-Knot on a chip", brand.knot("white", size=300, budget=44) + put([(0, _arc(0, 0, 316, 316, 90, 450, 14)), *[(1, [[q * math.cos(t), q * math.sin(t)] for q in (316, 252)])
          for i in range(6) for t in [math.pi * i / 3]]], (r, g)), {8: 178}, 35, look="logo:chip")
    s.beam(37, 3.45, "gate_rush", w, r, 1, 1.4)
    s.beam(38, .55, "scissor", r, w, 1, 1.4)
    s.pic(38, 1.93, "everything he has: ALL IN (Futural)", m.lettering("ALL IN", "Futural", "white", 190, budget=60, width=300) + m.sheets((-240, 240), r) + m.sheets((-285, 285), g), {11: 170}, 36, "ALL IN", look="all in")
    s.pic(39, -.07, "the player: a bead of sweat", P("poker_face", 1, (w, g, r), 280), {11: 110}, 36, look="icon:poker_face")
    s.pic(39, 1.6, "the cards go down: a seven and a two. It was a bluff", hand([("7", "club"), ("2", "diamond")], [r, r], step=17, reach=290), {11: 90}, 37, look="the bluff")
    s.pic(39, 3.3, "his house of cards comes down", P("card_house", 3, (w, r, g), 290, y=40), {11: 170}, 38, look="icon:card_house")


def _bare(s: Score) -> None:
    """Bars 40-43: no bass, one voice. White only: a chip broken into smaller and smaller ones."""
    w = ("white", "white")
    s.pic(40, 1.0, "a chip worth twenty", value_chip("20", 285), {8: 145}, 38, look="chip 20")
    s.beam(40, 2.6, "beam", "white", "white", 0)
    s.pic(41, .4, "broken: two tens", value_chip("10", 150, -165, 0) + value_chip("10", 150, 165, 0), {11: 60}, 38, look="chip 10")
    s.beam(41, 2.2, "twin", "white", "white", 0)
    s.pic(42, .5, "one ten left", value_chip("10", 285), {8: 150}, 39, look="chip ten")
    s.pic(42, 2.3, "broken again: two fives", value_chip("5", 150, -165, 0) + value_chip("5", 150, 165, 0), {11: 70}, 39, look="chip 5")
    s.pic(43, 1.0, "a finger to the lips", P("hush_face", 0, ("white", "red"), 270), {11: 60}, 40, look="icon:hush_face")


def _verse_blue(s: Score) -> None:
    """Bars 44-55: the other player, from the blue deck. The voice waits a beat into the bar, so the beams have the bar line."""
    c, a, w = BLUE_DECK, "cyan", "white"
    s.hit(44, m.STAR4, "lines", m.CYAN, "DROP: a cold star, spinning, as the bass comes back", rotate=215, zoom=180)
    s.motif(44, 1.6, 4, "four of a kind", hand([("K", "spade"), ("K", "heart"), ("K", "club"), ("K", "diamond")], [a] * 4, step=16, big=False), {8: 152})
    s.new_hand()
    s.card(44, 3.4, "parent_and_child", 0, c, 41, "a mother and her child")
    s.card(45, 1.3, "hourglass", 0, c, 42, "an hourglass, just turned")
    s.loose(45, 3.0, "hourglass", 3, c, 42, "run out", 270, {8: 150})
    s.card(46, .8, "hand", 0, c, 43, "a hand: wait")
    s.loose(46, 2.4, "ecg", 1, c, 43, "a pulse, starting", 300, {11: 90}, table=False)
    if 44 in HAZE_DROPS:
        s.lib(47, 0, "haze:corkscrew", (a, w))
    else:
        s.beam(47, 0, "tunnel", a, w, 0)
    s.card(47, 1.5, "question", 1, c, 44, "a question", move={8: 170})
    s.beam(47, 3.0, "riffle", a, w, 2)
    s.beam(48, 0, "weave", a, w, 1)
    s.card(48, 1.4, "padlock", 0, c, 45, "a padlock on it")
    s.loose(48, 3.0, "warning", 1, c, 45, "a warning sign", 262, {11: 150})
    s.card(49, .9, "chess_move", 0, c, 46, "a move on a chessboard")
    s.loose(49, 2.6, "gold_bar", 1, c, 46, "bars in a bank", 262, {8: 150})
    s.beam(50, .1, "orbit", a, w, 1)
    s.card(50, 1.5, "boxing_ring", 0, c, 47, "a ring, ropes tight")
    s.lib(50, 3.1, "logo:knot_hexagon", (w, a), move={8: 160})
    s.loose(51, .7, "flying_bills", 0, c, 48, "banknotes in the air", 290, {11: 120}, table=False)
    s.loose(51, 2.1, "flying_bills", 1, c, 48, "they come down somewhere else", 300, {11: 150}, table=False)
    s.beam(51, 3.7, "curtain", a, w, 0)
    s.card(52, 1.1, "portrait_bust", 0, c, 49, "a gentleman in a bow tie")
    s.loose(52, 2.8, "gift_box", 1, c, 49, "a present, opened", 262)
    s.new_hand()
    s.card(53, .8, "pot_of_gold", 1, c, 50, "money to throw away")
    s.beam(53, 2.4, "spinning_chips", w, a, 2)
    s.beam(53, 3.4, "star_strobe", w, a, 1)
    s.card(54, .8, "price_tag", 1, c, 51, "a price tag, struck through")
    s.loose(54, 2.3, "hamburger", 1, c, 51, "and what it was on", 255)
    s.loose(55, .1, "ghost", 1, c, 52, "a ghost", 270, {11: 130}, table=False)
    s.riser(55, 1.6, "riser: cards flicked faster and faster, white", m.WHITE, 1.1)


def _hook_call(s: Score) -> None:
    """Bars 56-63, the peak: the call. Now he has it: a royal flush, and every colour there is."""
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    s.hit(56, m.PETALS, "arcs", m.OWN, "THE CALL: every colour at once, on the bar line", rotate=225, zoom=190, flow=220)
    s.motif(56, 1.93, 5, "a royal flush, a card a colour", royal(), {11: 60, 8: 136})
    s.beam(57, 0, "burst", "white", "white", 0, 2)
    s.pic(57, 1.93, "the call, a letter to a card, every line its own colour", _coloured_call(), {11: 190}, 54, "BS", look="call rainbow")
    s.beam(57, 3.45, "star_chase", "red", "green", 0, 2, "rainbow")
    s.beam(58, .4, "answer", "red", "green", 0, 2, "rainbow")
    s.pic(58, 1.93, "jackpot: three sevens", R("fruit_machine", 1, 310), {11: 190}, 55, look="icon:fruit_machine")
    for i, (beat, suit, color) in enumerate(((-.07, "heart", "red"), (1, "spade", "cyan"), (1.93, "diamond", "yellow"), (3, "club", "green"))):
        s.pic(59, beat, f"a suit a beat: {suit}", put([(0, SUITS[suit])], (color,), 0, 0, 300) + (put([(0, SUITS[suit])], ("white",), 0, 0, 200) if suit != "club" else []), {8: 215}, 55 + i // 2, look=f"suit {suit}")
    s.beam(60, .5, "spinning_chips", "red", "yellow", 0, 1.4, "rainbow")
    s.lib(60, 1.93, "logo:knot_rainbow", SIX, move={8: 200}, row=57)
    s.beam(60, 3.45, "tunnel", "red", "yellow", 0, 2, "rainbow")
    s.beam(61, .4, "riffle", "red", "yellow", 1, 2, "rainbow")
    s.pic(61, 1.93, "the player, at last: the grin", R("poker_face", 2, 300), {8: 158, 11: 170}, 58, look="icon:poker_face")
    s.beam(61, 3.45, "pinwheel", "red", "yellow", 0, 2, "rainbow")
    s.beam(62, .4, "lattice", "red", "yellow", 1, 2, "rainbow")
    s.motif(62, 1.93, 12, "the whole deck, opened into a wheel", deck_wheel(), {6: 230})
    s.beam(63, 0, "burst", "white", "white", 3, 2)
    s.pic(63, 1.93, "the pot is his: notes and chips in the air", R("flying_bills", 0, 325) + put([(0, _arc(x, y, 34, 34, 90, 450, 8)) for x, y in ((-270, -200), (250, 230))], ("yellow",)), {6: 200, 11: 120}, 60, look="icon:flying_bills")


def _coloured_call() -> list[list[int]]:
    """The two letters, each with a card, a chip's rim round the pair: six colours."""
    left = _all([(i, x) for i, x in enumerate(RANKS["B"])], scale=1.05, dx=-150)
    right = _all([(2, x) for x in RANKS["S"]], scale=1.05, dx=150)
    cards = [(3 + i, _all([(0, _rect(120, 200))], dx=x, turn=t)[0][1]) for i, (x, t) in enumerate(((-152, 5), (152, -5)))]
    return put(left + right + cards, ("white", "yellow", "white", "red", "cyan")) + m.sheets((-305,), "green") + m.sheets((305,), "purple")


def _city(s: Score) -> None:
    """Bars 64-74: a man talking over nothing. After the clock it is light in the air and no pictures: each phrase gets its beams."""
    y, w, c = "yellow", "white", "cyan"
    s.dark(bar(63, 3.2), "the table is swept: dark")
    s.card(64, 1.1, "wall_clock", 2, BARE, 61, "a clock, both hands up", "g")
    s.beam(64, 3.0, "lamp", w, y, 0, 4)
    H = lambda n, beat, name, colors, move=None, row=None: s.lib(n, beat, f"haze:{name}", colors, move=move, row=row)
    H(65, 1.0, "beam_sweep", (w, c), None, 62)
    s.beam(65, 3.2, "liquid", c, w, 0)
    H(66, 1.5, "liquid_sky", (w, c), None, 63)
    s.beam(66, 3.2, "liquid", w, c, 1)
    H(67, .8, "rolling_swell", (c, w))
    H(67, 2.4, "ladder_climb", (w, y), None, 64)
    s.beam(68, .1, "bloom", w, c, 0, 2)
    H(68, 1.6, "gateway", (w, c), None, 65)
    H(68, 3.4, "scanning_wall", (c, w))
    s.beam(69, 1.2, "rails", w, c, 0, 2)
    s.beam(69, 3.2, "curtain", w, y, 0, 3)
    H(70, 1.2, "searchlights", (w, y), None, 67)
    H(70, 2.8, "scissor_planes", (y, w))
    s.beam(71, .4, "sweep", y, w, 0, 4)
    H(71, 2.0, "fan_swing", (w, y), None, 68)
    s.beam(72, .1, "twin", y, w, 1)
    H(72, 1.8, "three_planes", (c, w))
    s.beam(73, 0, "beam", y, w, 2)
    s.beam(73, 2.2, "switched_on", w, y, 0, 6)
    H(74, 1.0, "sunburst_breathe", (y, w), {6: 150})


def _drive(s: Score) -> None:
    """Bars 74.7-85: the tower, the traffic light, the two cars, the names, the road, the bird, the last card."""
    c, y, w = STREET, "yellow", "white"
    s.loose(74, 2.85, "eiffel_tower", 0, c, 71, "the tower", 300, {8: 145}, table=False)
    s.pic(75, 1.2, "the tower in lights, a beam from its top", P("eiffel_tower", 1, (y, w), 285, y=-20) + m.segs([((0, 262), (330, 330)), ((0, 262), (-330, 330)), ((0, 262), (330, 190)), ((0, 262), (-330, 190))], "cyan"), {11: 80}, 72, look="icon:eiffel_tower")
    s.beam(75, 3.0, "switched_on", y, w, 1, 4)
    s.beam(76, .4, "sweep", y, w, 2, 4)
    s.pic(76, 3.2, "a traffic light, red", P("stop_light", 0, (w, "red"), 285), {11: 60}, 73, look="icon:stop_light")
    s.loose(77, 1.8, "race_car", 1, c, 74, "a very fast car", 270, {11: 190})
    s.loose(77, 3.4, "speedometer", 2, c, 74, "its needle hard over", 280, {11: 150}, table=False)
    s.pic(78, 1.0, "the light, green", P("stop_light", 1, (w, "green"), 285), {11: 60}, 74, look="icon:stop_light")
    s.loose(78, 2.6, "carriage", 0, c, 75, "a very small car", 230, {11: 175})
    # the names: a card each
    s.pic(79, .6, "Credit: the first name, on a card (Futural)", m.lettering("DRAKE", "Futural", "white", 170, budget=72, width=270) + put([(0, _rect(310, 190)), *_pip("heart", 26, -268, 142), *_pip("heart", 26, 268, -142, turn=180)], ("green", "red")),
          {11: 90}, text="DRAKE", look="credit")
    s.beam(79, 3.0, "riffle", "green", "white", 1)
    s.pic(80, 1.0, "Credit: the second name (Futural), under an ace and a king, which make twenty-one", art.shift(hand([("A", "spade"), ("K", "heart")], ["green", "green"], step=20, reach=135), dy=180) +
          m.lettering("21", "Futural", "white", 105, y=-75, budget=30) + m.lettering("SAVAGE", "Futural", "white", 105, y=-232, budget=64, width=290), {11: 90}, text="21 SAVAGE", look="credit")
    s.beam(80, 3.6, "diamonds", "green", "white", 0)
    s.lib(81, 1.6, BUILTINS[81], (w, c), 4, row=77)
    s.loose(82, 2.4, "road", 0, c, 78, "one road", 285, {11: 60}, table=False)
    s.loose(83, .8, "steering_wheel", 1, c, 78, "nobody else's hands on the wheel", 280, {6: 150}, table=False)
    s.lib(83, 3.05, BUILTINS[83], (w, c), 4, row=79)
    s.pic(84, 3.1, "the title on the last card (Futural)", m.lettering("ON", "Futural", "white", 140, y=100, budget=34) + m.lettering("BS", "Futural", "red", 140, y=-85, budget=44) + put([(0, _rect(196, 290)), *_pip("heart", 24, -158, 248),
          *_pip("heart", 24, 158, -248, turn=180)], ("green", "red")), {11: 80}, 80, "ON BS", look="title")
    s.pic(85, 1.6, "and the card is turned face down again", P("dealt_card", 0, ("white", "green"), 262), {8: 165}, 81, look="icon:dealt_card face down")
    s.dark(bar(85, 3.6), "end")


SCORE = (_intro, _verse_green, _verse_red, _verse_gold, _hook_bluff, _bare, _verse_blue, _hook_call, _city, _drive)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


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
