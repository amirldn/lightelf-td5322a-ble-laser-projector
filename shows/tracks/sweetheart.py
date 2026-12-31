"""Sweetheart by Pop Smoke (featuring Fivio Foreign): one queen of hearts who wakes up inside her own card.

The song is NOT in the repo, and neither are its words (a pasted page at music/sweetheart-lyrics.txt, ignored by git).

The grid, measured on this file (156.376 s): 141.0 BPM from -0.020 s, so bar n starts at n * 1.7021 - 0.020. The
kick, snare and hats of bars 8, 48 and 80 all sit 20-30 ms before a grid counted from zero, with no drift over
the 72 bars between them. The bass proves bar one: it enters at 13.60 s (bar 8), leaves at bar 24, is back at 28,
leaves at 40, is back at 48, leaves at 64, is back at 68 and stops for good at 88. It is a drill beat, felt in half
time: the snare falls on beat 2 of one bar and beat 3 of the next (counting from 0), and in the last bar of every
four the 808 walks: hits on beats .5, 1, 2, 2.5, 3 and 3.5.

    bars  0-7    the sample alone, a stutter in bar 4, a sung line in bar 5, a noise swell in the last beat of 7
    bars  8-15   hook 1. A chopped voice says the title once a bar: its first half on beat 1, its second on beat 2
    bars 16-23   verse 1, drums and bass; the rhyme lands between beats 1 and 2 of the bar
    bars 24-27   the bass drops out under the same verse
    bars 28-39   bass back, verse 1 runs on; bars 36-37 are nearly empty, with the title word in the gap
    bars 40-47   drums and bass out: the voice over the sample, every line answered by its own echo
    bars 48-55   hook 2
    bars 56-63   verse 2 (Fivio Foreign); 64-67 the bass is out again; 68-71 it is back
    bars 72-79   hook 3
    bars 80-87   the beat with nobody on it
    bars 88-91   the sample alone, winding down (its tape stops at beat 2.5 of bar 91)

The story. She is one character, and everything in the show is made out of her card:

  * Asleep (0-7). A thin red sheet is the card seen edge-on. It turns: its back is the A-Knot. The stutter flicks
    her pip on and off; when the sung line starts the card has turned over and she is on it, eyes shut.
  * She wakes (hook 1). The title is sung twice as slowly as the drums play, so the hook has a heartbeat of its own:
    the pip is small on the first half of the word and big on the second. She opens her eyes, looks about, winks, and
    there are two of her.
  * Verse 1 is her answering the rapper, one prop a line: her face fills the wall, the card slides off, it hangs on
    a far wall, it breaks up like a bad signal, a kiss, a cut stone, a win, a broken heart, a card torn down the middle, a
    chess queen making her move, an eye with a heart for a pupil, two crowned cards with the rappers' initials,
    four of hearts. For one line she is what a court card is: one queen, two
    ends, a halo on the one and horns on the other. Then the card grows legs and runs, and drives a small fleet.
  * The echo (40-47) is haze only: no picture at all. A sheet for the call, another for the echo.
  * Hook 2: the fan. The one card has become five. The A-Knot is the pip of a heart.
  * Verse 2: she is out of the card and moving about: she sweeps up, winged hearts, a hand that says stop, a walk, three
    crowned cards, earrings, a swim, her flamingo (a queen of hearts keeps one), a jester's cap, a skyline for a
    crown, a small coupe with hearts for wheels.
  * Hook 3 is the peak and the only rainbow (72-79): the fan closes into a whole wheel of cards.
  * The deck dances (80-87): seven cards, the A-Knot in a diamond, her horse; then the thanks.
  * Asleep again (88-91): the first picture once more, the sheet edge-on, the title, dark.

The motif is the count of cards: one, two, five, seven round the peak's wheel of nine.

Colour: pink and white asleep, red and white awake, pink for what she feels, red for what the drums do. Never more
than three colours before bar 72 or after bar 79. Lettering is Times Italic, the lettering of a playing card;
words with a picture over them, and the second credit, have too few points for its serifs and are in Futural.

What makes it different from the other Pop Smoke show here (Dior, a shop window on a runway, all display type and
strobes): a face. There are no chips, tables or hands of cards being played.

Lines about guns, drugs and sex get a beam, a burst or her reaction to them, and no words. The few words that do go
on the wall are picked by line and position from the page at runtime, and only if it is the page they were picked
from; without it the pictures are simply bigger.

Credits: POP SMOKE at bar 85, FT. FIVIO FOREIGN at bar 87, the title at bar 90.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m
from ..lyrics import parse_lyrics

TITLE, ARTIST = "Sweetheart (feat. Fivio Foreign)", "Pop Smoke, Fivio Foreign"
CREDITS = ("POP SMOKE", "FT. FIVIO FOREIGN")
AUDIO = "music/sweetheart.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "sweetheart-lyrics.txt"
DURATION, BPM, BAR0 = 156.376, 141.0, -0.020
G = m.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(0, "asleep"), (8, "hook 1: she wakes"), (16, "verse 1"), (24, "verse 1: no bass"), (28, "verse 1: bass back"),
            (40, "the echo: haze"), (48, "hook 2: the fan"), (56, "verse 2"), (64, "verse 2: no bass"),
            (68, "verse 2: bass back"), (72, "hook 3: THE WHEEL"), (80, "the deck dances"), (84, "credits"), (88, "asleep again")]
DROPS = (8, 28, 48, 72)          # bars the bass comes back on, out of a blackout
PEAK, PEAK_END = 72, 80          # the only bars with a rainbow
HAZE_BARS = (40, 48)             # beams only
BLACKOUT = 1.12                  # a Program list needs this long after a blackout: two and a half beats
BUILTINS = {66: "prog:animation_a:3", 82: "prog:animation_a:7"}      # her flamingo; her horse
WORD = "SWEETHEART"
FACE = "Times Italic"

# the drops with a haze look between their pictures: one in three, by the song's own seed
HAZE_DROPS = tuple(n for n, r in ((n, random.Random(f"sweetheart {n}").random()) for n in DROPS) if r < 1 / 3)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((name for first, name in reversed(SECTIONS) if b >= first - 1e-6), 'asleep')}"


# --- the voice --------------------------------------------------------------------------------------------------
# (bar, beat) of the word in a line that its picture belongs to, by line of the page (counted from 0, its opening tag
# included). Read off spectrograms of this file, in which the sung vowels are clear even over the drums: good to
# about an eighth of a beat where the bass is out, a quarter where it is in. The web's line times agree, a touch early.
ONSETS = {
    "hook 1 wakes": (9, 1.0), "hook 1 question": (10, 2.8), "hook 1 answer": (12, 0.0), "hook 1 beat": (12, 2.0),
    "hook 1 wild": (15, 0.0), "hook 1 none": (15, 1.5),
    "line 6": (16, 1.4), "line 7a": (17, 3.5), "line 7b": (18, 1.2), "line 8": (19, 1.0), "line 9a": (19, 3.5), "line 9b": (20, 1.5),
    "line 10": (21, 1.9), "line 12a": (22, 3.5), "line 12b": (23, 1.1), "line 13": (24, 1.8), "line 14": (25, 3.6), "line 15": (26, 3.7),
    "line 16": (28, 2.8), "line 17a": (29, 0.8), "line 17b": (29, 2.7), "line 18": (30, 3.4),
    "line 20a": (32, 0.7), "line 20b": (32, 2.8), "line 22": (34, 2.8), "line 23a": (35, 0.8), "line 23b": (35, 2.7), "line 24": (37, 1.0),
    "line 25": (38, 1.4), "line 26": (39, 1.4),
    "hook 2 wakes": (49, 1.0), "hook 2 question": (50, 2.8), "hook 2 answer": (52, 0.0), "hook 2 beat": (52, 2.0),
    "hook 2 knot": (54, 2.0), "hook 2 wild": (55, 0.0), "hook 2 none": (55, 1.5),
    "line 38": (57, 0.0), "line 39": (58, 0.9), "line 40": (58, 3.9), "line 41": (60, 0.9), "line 42": (61, 1.8), "line 43": (62, 1.8),
    "line 44": (63, 0.3), "line 45": (64, 2.0), "line 46": (65, 1.8), "line 49": (69, 1.0), "line 50": (70, 0.2), "line 51": (70, 3.7),
    "hook 3 wakes": (73, 1.0), "hook 3 question": (74, 2.8), "hook 3 answer": (76, 0.0), "hook 3 beat": (76, 2.0),
    "hook 3 knot": (78, 2.0), "hook 3 wild": (79, 0.0), "hook 3 none": (79, 1.5),
}
# role: (line of the page, first word, stop). Used only when the page is, line for line, the one they were chosen on.
WORDS = {"line 8": (8, -1, None), "line 16": (16, 2, 4), "line 25": (25, -2, None), "line 38": (38, -1, None), "line 41": (41, -2, None),
         "line 45": (45, -1, None), "line 46": (46, -1, None), "line 49": (49, -1, None), "line 50": (50, 2, 4)}
PAGE = "3da3f0befe59d941c96a4ebf6827e2c487ba921556b0bb0496f4bc4157fe59c9"


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def page_lines(lyrics: str | None = None) -> list[str]:
    groups, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return [line.text or "" for _, group in groups for line in group]


def page_hash(lines: list[str]) -> str:
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()


def selected(lyrics: str | None = None) -> dict[str, str]:
    """The words of the page that go on the wall, by role; empty if the page is missing or is not the one we know."""
    lines = page_lines(lyrics)
    if page_hash(lines) != PAGE:
        return {}
    return {role: re.sub(r"[^A-Z ]", "", " ".join(lines[i].split()[a:b]).upper()) for role, (i, a, b) in WORDS.items()}


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    chosen = selected(lyrics)
    return "\n".join(f"{role:16} {n:3d}:{beat:.2f} {bar(n, beat):7.2f}s  {'word' if role in chosen else 'picture'}"
                     for role, (n, beat) in ONSETS.items())


# --- her: drawn like shows/icons.py, [(role, stroke)] in a box of -100..100. Role 0 her hair and crown, 1 her face ------------

_arc, _all = icons.arc, icons.arrange
CROWN = [[-52, 42], [-64, 90], [-32, 64], [0, 100], [32, 64], [64, 90], [52, 42], [-52, 42]]
SKYLINE = [[-60, 42], [-60, 74], [-44, 74], [-44, 104], [-28, 104], [-28, 60], [-14, 60], [-14, 102], [-5, 112], [0, 146], [5, 112], [14, 102],
           [14, 68], [26, 68], [26, 118], [44, 100], [44, 60], [60, 60], [60, 42], [-60, 42]]
CAP = [[-52, 42], [-66, 74], [-98, 54], [-84, 98], [-40, 96], [0, 74], [40, 96], [84, 98], [98, 54], [66, 74], [52, 42], [-52, 42]]
HORNS = [[-48, 42], [-74, 66], [-66, 104], [-52, 74], [-24, 52], [24, 52], [52, 74], [66, 104], [74, 66], [48, 42], [-48, 42]]
PIP = [[0, 38], [-28, 74], [-70, 78], [-92, 38], [-70, -10], [0, -84], [70, -10], [92, 38], [70, 78], [28, 74], [0, 38]]     # a heart, 11 points


def pip(x: float = 0, y: float = 0, r: float = 30, role: int = 0, turn: float = 0) -> list:
    return _all([(role, PIP)], scale=r / 100, dx=x, dy=y, turn=turn)


def _eye(x: float, look: float, state: str) -> list:
    if state == "shut":
        return [(1, [[x - 14, 16], [x, 8], [x + 14, 16]])]
    if state == "half":
        return [(1, [[x - 14, 14], [x + 14, 14], [x, 4], [x - 14, 14]])]
    if state == "glasses":
        return [(1, [[x - 18, 24], [x + 18, 24], [x + 13, 0], [x - 13, 0], [x - 18, 24]])]
    return [(1, [[x - 15, 13], [x, 23], [x + 15, 13], [x, 5], [x - 15, 13]]), (1, [[x + look, 21], [x + look, 7]])]


def queen(eyes: str = "open", look: float = 0, hat: list = CROWN, collar: bool = True, mouth: str = "lips") -> list:
    """Her portrait: crown, bobbed hair that flicks out, eyes, heart-shaped lips, a ruff."""
    face = [[-42, 42], [-42, 4], [-26, -28], [0, -42], [26, -28], [42, 4], [42, 42]]
    hair = [[52, 42], [72, 6], [62, -38], [86, -56], [44, -56], [32, -22]]
    left, right = {"wink": ("open", "shut")}.get(eyes, (eyes, eyes))
    out = [(0, hat), (0, [[-x, y] for x, y in hair]), (1, face), (0, hair[::-1])]
    out += _eye(-21, look, left) + _eye(21, look, right)
    out += [(0, [[0, -14], [-6, -9], [-14, -14], [0, -29], [14, -14], [6, -9], [0, -14]] if mouth == "lips" else
             [[0, -13], [-7, -18], [0, -25], [7, -18], [0, -13]])]
    return out + ([(1, [[-80, -98], [-40, -66], [0, -92], [40, -66], [80, -98]])] if collar else [])


def card(w: float = 70, h: float = 98, role: int = 1) -> list:
    return [(role, [[-w, -h], [-w, h], [w, h], [w, -h], [-w, -h]])]


def court(eyes: str = "open", look: float = 0, hat: list = CROWN) -> list:
    """Her card: the portrait inside its edge, her pip in two corners."""
    return card(74, 99) + _all(queen(eyes, look, hat, mouth="small"), scale=0.62, dy=-2) + pip(-56, 80, 11) + pip(56, -80, 11, turn=180)


def back() -> list:
    """The back of a card: a lozenge inside a border, her pip in the middle."""
    return card(70, 98) + [(0, [[-58, 0], [0, 86], [58, 0], [0, -86], [-58, 0]])] + pip(0, 0, 26)


def fan(n: int, spread: float = 24, size: float = 1.0, w: float = 24) -> list:
    """n cards held at the bottom, a pip on each; the middle one stands proud."""
    out = []
    for i in range(n):
        lean = -(i - (n - 1) / 2) * spread
        one = [(1, [[-w, 40], [-w, 112], [w, 112], [w, 40], [-w, 40]])] + pip(0, 86, w * 0.6)
        out += _all(_all(one, turn=lean), dy=-66, scale=size)
    return out


def wheel(n: int = 9) -> list:
    """The whole deck in a ring, every card a pip, a heart in the hub."""
    out = []
    for i in range(n):
        one = card(17, 26, 1) + [(0, [[0, 7], [-6, 13], [-11, 6], [0, -13], [11, 6], [6, 13], [0, 7]])]
        out += _all(_all(one, dy=72), turn=360 * i / n)
    return out + pip(0, 0, 30)


def walker(k: int = 0) -> list:
    """The card on legs, a crown on top: 0 and 1 two strides, 2 arms up, 3 a kick."""
    body = [(1, [[-30, -34], [-30, 48], [30, 48], [30, -34], [-30, -34]]), (0, [[-24, 52], [-30, 86], [-12, 68], [0, 90], [12, 68], [30, 86], [24, 52]])]
    legs = (([[-14, -34], [-30, -64], [-56, -92]], [[14, -34], [38, -58], [34, -96], [50, -96]]),
            ([[-14, -34], [-4, -66], [-30, -96]], [[14, -34], [16, -66], [6, -96], [22, -96]]),
            ([[-14, -34], [-34, -60], [-22, -94]], [[14, -34], [34, -60], [22, -94]]),
            ([[-14, -34], [-14, -96], [-30, -96]], [[14, -34], [52, -46], [88, -28]]))[k % 4]
    arms = (([[-30, 14], [-58, -8], [-46, -32]], [[30, 14], [56, 0], [76, 20]]), ([[-30, 14], [-52, 0], [-70, 18]], [[30, 14], [54, -12], [42, -32]]),
            ([[-30, 14], [-60, 40], [-54, 82]], [[30, 14], [60, 40], [54, 82]]), ([[-30, 14], [-62, 30], [-84, 8]], [[30, 14], [60, 36], [82, 62]]))[k % 4]
    return body + pip(0, 8, 17) + [(0, p) for p in (*legs, *arms)]


def torn(k: int = 0) -> list:
    """Her card torn down the middle, the halves falling apart."""
    rip = [[0, 98], [-14, 60], [12, 26], [-12, -10], [14, -48], [0, -98]]
    gap = 14 + 14 * (k % 2)
    left = [(1, [*rip, [-70, -98], [-70, 98], [0, 98]]), (0, [[-10, 48], [-34, 62], [-52, 36], [-36, 2], [-14, -20]]), (0, [[-46, -52], [-24, -42]])]
    right = [(1, [*rip, [70, -98], [70, 98], [0, 98]]), (0, [[12, 38], [32, 62], [52, 36], [34, 0], [-2, -28]]), (0, [[46, -52], [26, -42]])]
    return _all(left, dx=-gap, turn=9 + 5 * (k % 2)) + _all(right, dx=gap, turn=-9 - 5 * (k % 2))


def two_ended(k: int = 0) -> list:
    """What a court card is: one queen, two ends. A halo on the upper head, horns on the lower one."""
    halo = [(1, _arc(0, 116, 34, 9, 0, 360, 8))]
    haloed = _all(queen("shut", collar=False, mouth="small") + halo, scale=0.42, dy=36)
    horned = _all(_all(queen("open", hat=HORNS, collar=False, mouth="small"), scale=0.42, dy=42), turn=180)
    return card(66, 99) + (haloed if k == 0 else haloed + horned)


def royal(letter: str) -> list:
    """A court card with a crown and a rapper's initial, set in the face of a playing card."""
    from lightelf import hershey
    glyph = hershey.render_text(letter, "Times Roman" if letter == "I" else "Futural", height=74, y=-34)
    return card(56, 98) + [(0, [[-36, 30], [-42, 72], [-20, 52], [0, 78], [20, 52], [42, 72], [36, 30], [-36, 30]])] + [
        (0, [[p[0], p[1]] for p in s]) for s in glyph]


def four(k: int = 0) -> list:
    """The four of hearts, falling: each step tips it the other way."""
    tilt = (14, -16)[k % 2]
    return _all(card(62, 90) + pip(-30, 48, 20) + pip(30, 48, 20) + pip(-30, -48, 20, turn=180) + pip(30, -48, 20, turn=180), turn=tilt)


def static(k: int = 0) -> list:
    """Her card on a bad signal: five bands of it, each knocked sideways."""
    out, shove = [], ((-26, 18, -10, 30, -20), (22, -30, 16, -12, 28))[k % 2]
    for i, dx in enumerate(shove):
        top, low = 98 - 39 * i, 98 - 39 * (i + 1) + 6
        out += [(1, [[-70 + dx, top], [-70 + dx, low]]), (1, [[70 + dx, low], [70 + dx, top]])]
        w0, w1 = ((36, 62), (66, 58), (52, 36), (32, 16), (12, 0))[i]
        out += [(0, [[-w0 + dx, top - 6], [-w1 + dx, low]]), (0, [[w1 + dx, low], [w0 + dx, top - 6]])]
    return out


def heart_eye(k: int = 0) -> list:
    """One eye, lashes up, a heart for a pupil; it widens on the second step."""
    lid = (46, 60)[k % 2]
    top = [[-96 + 32 * i, lid * math.sin(math.pi * i / 6)] for i in range(7)]
    lash = [(0, [[x, lid * s + 6], [x * 1.22, lid * s + 34]]) for x, s in ((-58, 0.82), (0, 1.0), (58, 0.82))]
    return [(1, top + [[x, -0.8 * y] for x, y in reversed(top[:-1])])] + pip(0, 2, 30 + 6 * (k % 2)) + lash


def winged(k: int = 0) -> list:
    """A heart with wings, up and then down."""
    up = (1, -0.5)[k % 2]
    wing = [[30, 14], [62, 40 * up + 14], [98, 52 * up + 10], [84, 16 * up + 6], [68, 4], [30, -6]]
    return pip(0, 0, 36) + [(1, wing), (1, [[-x, y] for x, y in wing])]


def brush(k: int = 0) -> list:
    """A long brush; it leans the other way on the second step."""
    one = [(1, [[0, 98], [0, -28]]), (0, [[-14, -28], [14, -28], [36, -92], [-36, -92], [-14, -28]]), (0, [[-10, -48], [-16, -92]]), (0, [[10, -48], [16, -92]])]
    return _all(one, turn=(24, -24)[k % 2])


def coupe(k: int = 0) -> list:
    """A coupe with hearts for wheels, a quarter turn further round on each step."""
    body = [[-98, -30], [-94, 2], [-52, 12], [-22, 46], [30, 46], [58, 12], [94, 4], [98, -30], [-98, -30]]
    door = [[2, 40], [2, -26]]
    return [(1, body), (1, [[-34, 14], [44, 14]]), (1, door)] + pip(-54, -36, 21, turn=90 * k) + pip(54, -36, 21, turn=90 * k)


def swim(k: int = 0) -> list:
    """Her head and shoulders coming up out of the water, dripping."""
    swell = lambda y, s: [[-100 + 25 * i, y + 9 * s * math.sin(i * math.pi / 2)] for i in range(9)]
    drops = [(1, [[x, y + 10], [x - 5, y - 4], [x + 5, y - 4], [x, y + 10]]) for x, y in ((-74, 18), (76, 30))]
    return _all(queen("shut", collar=False), scale=0.72, dy=30) + [(1, swell(-14, 1)), (1, swell(-44, -1))] + drops


def lips(k: int = 0) -> list:
    """Her lips; on the second step a heart leaves them."""
    mouth = [[-92, 0], [-46, 34], [-14, 40], [0, 26], [14, 40], [46, 34], [92, 0], [44, -36], [0, -46], [-44, -36], [-92, 0]]
    out = [(0, mouth), (1, [[-92, 0], [-20, 6], [0, -2], [20, 6], [92, 0]])]
    return _all(out, scale=0.8, dy=-24) + pip(62, 66, 26) if k % 2 else out


def jewel(k: int = 0) -> list:
    """A cut stone, and a glint that jumps from one side to the other."""
    s = (1, -1)[k % 2]
    return [(0, [[-60, 60], [60, 60], [98, 16], [0, -92], [-98, 16], [-60, 60]]), (1, [[-98, 16], [-40, 16], [0, 60], [40, 16], [98, 16]]),
            (1, [[-40, 16], [0, -92], [40, 16], [-40, 16]]), (1, [[s * 84, 96], [s * 84, 60]]), (1, [[s * 66, 78], [s * 102, 78]])]


def chess(k: int = 0) -> list:
    """A chess queen, and the square she stands on (the next square on the second step)."""
    x = (-34, 34)[k % 2]
    lady = [[-34, -66], [-18, -34], [-14, 22], [-30, 30], [-44, 82], [-18, 52], [0, 92], [18, 52], [44, 82], [30, 30], [14, 22], [18, -34], [34, -66], [-34, -66]]
    return [(0, [[px + x, py] for px, py in lady]), (1, [[-98, -66], [-70, -96], [98, -96], [70, -66], [-98, -66]]), (1, [[-14, -66], [14, -96]])]


def arrowed(k: int = 0) -> list:
    """An arrow through a heart, further through on the second step."""
    x = (0, 22)[k % 2]
    return pip(0, 0, 82) + [(1, [[-98 + x, -44], [-52 + x, -23]]), (1, [[44 + x, 20], [96 + x, 44], [72 + x, 48]]), (1, [[96 + x, 44], [82 + x, 22]]),
                            (1, [[-98 + x, -44], [-104 + x, -62]]), (1, [[-86 + x, -39], [-92 + x, -57]])]


MINE = {
    "hearts_queen": icons.Icon(lambda k: queen(*(("shut", 0), ("open", 0), ("wink", 0), ("open", 7))[k % 4]), 4, {11: 70},
                               "the queen of hearts: asleep, awake, a wink, a look to the side"),
    "living_card": icons.Icon(lambda k: back() if k % 2 else court("shut"), 2, {8: 150},
                              "her card, asleep on it; then its back. It turns over like a card"),
    "card_walker": icons.Icon(walker, 4, {11: 90}, "a playing card with a crown and legs: two strides, arms up, a kick"),
    "winged_heart": icons.Icon(winged, 2, {11: 90, 8: 150}, "a heart whose wings beat"),
    "heart_coupe": icons.Icon(coupe, 4, {11: 90}, "a small coupe on heart-shaped wheels that turn"),
    "torn_card": icons.Icon(torn, 2, {11: 90}, "a heart card torn down the middle, the halves falling apart"),
}
icons.add(MINE, {"hearts_queen": (3, {"love", "queen"}), "living_card": (3, {"love", "queen"}), "card_walker": (4, {"party", "queen"}),
                 "winged_heart": (3, {"love"}), "heart_coupe": (3, {"car", "love"}), "torn_card": (3, {"love"})})

R, P = ("red", "white"), ("purple", "white")
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
draw = icons.render


def words(text: str, scheme: str, budget: int, height: float = 120, y: float = 0, width: float = 300) -> list[list[int]]:
    """Playing-card lettering (Times Italic), or the plain face if there is no room for its serifs."""
    return m.lettering(text, FACE, scheme, height, y=y, budget=budget, width=width)


# --- beams of this song's own ---------------------------------------------------------------------------------------

HEART = 39                       # the projector's own heart, in its arcs group


def heartbeat(a=m.RED, b=m.WHITE, k=0):
    """One bar of the hook on the eighths: the pip small on the first half of the title (beat 1), big on the second
    (beat 2), rays on the drums between."""
    rays = (m.STAR8, m.STAR12, m.WEDGES)[k % 3]
    big = lambda c, z: m.spec(HEART, "arcs", color=c, zoom=z)
    small = lambda c, s: m.spec(HEART, "arcs", color=c, size=s, zoom=150)
    return [m.spec(rays, color=b, rotate=242, zoom=210), m.spec(rays, color=a, rotate=246), small(a, 120), small(b, 80), big(a, 215),
            m.spec(rays, color=b, rotate=248, zoom=215), big(b, 225), m.spec(rays, color=a, rotate=240)]


def turning(a=m.RED, b=m.WHITE, k=0):
    """Cards thrown across the room: the square turns over and lands at another angle on every eighth."""
    return [m.spec((m.BOX, m.DIAMOND)[(i // 2 + k) % 2] if i % 4 != 3 else m.SIDES, color=(a, b)[i % 2], vflip=(200, 0)[i % 2], hflip=(0, 190)[i % 2],
                   rotate=(64 - 9 * i) % 65, hmove=(0, 210)[(i + k) % 2], size=(0, 40)[i % 2]) for i in range(8)]


def suits(a=m.RED, b=m.WHITE, k=0):
    """Hearts and diamonds changing places, turning over."""
    return [m.spec(HEART, "arcs", color=a, vflip=205, size=30 * (i % 3)) if (i + k) % 2 == 0 else
            m.spec(m.DIAMOND, color=b, hflip=215, rotate=200, size=20 * (i % 3)) for i in range(8)]


def walk(a=m.RED, b=m.WHITE, k=0):
    """The 808's walk in the fourth bar, on the eighths: rest, hit, hit, rest, then four in a row, a beam wider on
    each hit, so a fan opens as the bass runs."""
    opens = (m.LINE, m.X, m.Y3, m.FAN5, m.STAR8, m.STAR12)
    hits = iter(opens)
    return [m.OFF if i in (0, 3) else m.spec(next(hits), color=(a, b)[i % 2], rotate=(158, 226, 168, 232)[i % 4], zoom=(0, 210)[i % 2],
                                             hmove=(0, 200)[k % 2]) for i in range(8)]


# --- the score ---------------------------------------------------------------------------------------------------

class Score(m.Score):
    def __init__(self, chosen: dict[str, str]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.words_, self.missed = chosen, []

    def pic(self, where_, label: str, points, motion_, text: str | None = None) -> show.Cue | None:
        """One picture whole on its moment: where_ is a role of ONSETS or (bar, beat). No room for it: noted."""
        role = where_ if isinstance(where_, str) else None
        at = bar(*(ONSETS[role] if role else where_))
        room = self.room(at - 0.05)
        reach = max(max(abs(p[0]), abs(p[1])) for p in points)
        if reach > 338:
            points = art.shift(points, scale=337 / reach)
        if len(points) > room:
            self.missed.append(f"{where(at)}: {label} ({len(points)} points, room for {room})")
            return None
        return self._add(show.frame(at, label, points, motion_), text=text, role=role)

    def caption(self, role: str, label: str, picture, small, motion_, scheme: str = "white", height: float = 105) -> show.Cue | None:
        """A picture with the page's word for it underneath, or the picture alone and bigger. picture(size, y) draws it."""
        word = self.words_.get(role)
        if not word:
            return self.pic(role, label, picture(270, 0), motion_)
        top = picture(*small)
        room = self.room(bar(*ONSETS[role]) - 0.05) - len(top)
        return self.pic(role, label, top + words(word, scheme, room, height, y=-228), {11: 110}, text=word)

    def lit(self, n: float, beat: float, label: str, specs: list[tuple], beats: float = 4) -> show.Cue | None:
        """Beams on bar n + beat, thinned only if the wire needs it; noted if there is no time at all."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= show.COMMAND_GAP_SECONDS + 0.105:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            specs, beats = specs[:len(specs) - 1], beats * (len(specs) - 1) / len(specs)

    def from_library(self, n: float, beat: float, id_: str, colors, motion_: dict | None = None, hold: float | None = None) -> show.Cue:
        """One look of the shared library, on the beat, without a size pulse."""
        from .. import library
        cue = library.get(id_).cues(bar(n, beat), colors=colors, hold=hold, grid=G)[0]
        if cue.kind == show.FRAME:
            cue = show.frame(cue.at, id_, m.hard_fit(cue.points, self.room(cue.at - 0.05)),
                             motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v and i != 5} or {8: 160})
        cue.look = id_
        return self._add(cue)

    def strike(self, n: int, label: str, specs: list[tuple], beats: float) -> None:
        """A drop: dark, then a Program list, whose first light is exactly on the downbeat (a drawn frame would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
        self.beams(n, label, specs, beats)


def _asleep(s: Score) -> None:
    s.lit(0, 1.5, "Asleep: one red sheet, the card seen edge-on, turning", m.beam(m.RED, 0))
    s.lit(1, 2, "Asleep: it tips: pink", m.beam(m.VIOLET, 1))
    knot = brand.knot("white", size=300, budget=58)
    s.pic((2, 2), "Asleep: the back of the card is the A-Knot, turning over", draw(card(76, 104), P, 310) + knot, {8: 146}).look = "logo:card_back"
    s.lit(3, 1, "Asleep: the card itself, turning over", [m.spec(m.BOX, color=m.VIOLET, vflip=165, rotate=64), m.spec(m.BOX, color=m.WHITE, vflip=165, size=40)], 4)
    flick = [m.spec(HEART, "arcs", color=(m.RED, m.WHITE)[i // 2 % 2], size=(150, 120, 90, 60, 30, 0, 0, 0)[i], zoom=180) if i % 2 == 0 else m.OFF
             for i in range(8)]
    s.lit(4, 1.5, "Asleep: the stutter flicks her pip on and off, bigger each time", flick, 2.67)
    s.pic((5, 1), "Asleep: the card has turned over: the queen of hearts, eyes shut", draw(court("shut"), P, 320), {11: 60})
    s.lit(6, 0.5, "Asleep: a slow pink sheet, rippling", m.liquid(m.VIOLET, 0))
    s.lit(6, 2.5, "Asleep: her pip, breathing", [m.spec(HEART, "arcs", color=m.RED, zoom=150)])
    s.lit(7, 0, "Asleep: breathing faster", [m.spec(HEART, "arcs", color=(m.RED, m.WHITE)[i % 2], size=(70, 0)[i % 2], zoom=190) for i in range(6)], 1.4)


def _hook1(s: Score) -> None:
    s.strike(8, "HOOK 1: a heart bursts open, red and white, and beats on the title", heartbeat(m.RED, m.WHITE, 0), 4)
    s.pic("hook 1 wakes", "Hook 1: she opens her eyes, in a ring of rays", draw(queen("open"), R, 215) + m.rays_round(10, "red", 275, 334), {8: 160})
    s.lit(10, 0, "Hook 1: cards thrown, red and white", turning(m.RED, m.WHITE, 0)[:6], 2.5)
    s.pic("hook 1 question", "Hook 1: she looks sideways at the question", draw(queen("open", 8), R, 215, x=-90) + icons.icon("question", 1, ("white", "red"), 170, x=235, y=40), {8: 152, 11: 90})
    s.lit(11, 1.5, "Hook 1: the 808 walks: the fan opens", walk(m.RED, m.WHITE, 0)[3:], 2.5)
    s.pic("hook 1 answer", "Hook 1: she winks", draw(queen("wink"), R, 300), {8: 156})
    s.pic("hook 1 beat", "Hook 1: her pip, rays round it, on the second half of the title", draw(pip(0, 0, 80), R, 220) + m.rays_round(10, "white", 235, 330), {6: 210})
    s.lit(13, 1, "Hook 1: the woven lattice, red and white", m.weave(m.RED, m.WHITE, 0), 2)
    s.lit(13, 3, "Hook 1: scissors", m.scissor(m.WHITE, m.RED, 0)[:6], 3)
    s.pic((14, 2), "Hook 1: there are two of her cards, turning over", draw(_two_of_her(), R, 215, x=-165, turn=8) + draw(_two_of_her(), ("white", "red"), 215, x=165, turn=-8), {8: 165})
    s.pic("hook 1 wild", "Hook 1: a burst: she is wide awake", icons.icon("shock", 1, R, 320), {6: 215})
    s.pic("hook 1 none", "Hook 1: no answer: a question mark", icons.icon("question", 1, R, 320), {8: 180})


def _verse1(s: Score) -> None:
    s.pic("line 6", "Verse 1, line 6: a heart bursts into flying cards", _burst_of_cards(), {6: 205})
    s.lit(17, 0, "Verse 1: the echo of it: rings", m.iris(m.WHITE, m.RED, 0)[:6], 3)
    s.pic("line 7a", "Verse 1, line 7: her face, as big as the wall", draw(queen("open"), R, 328), {11: 90})
    s.pic("line 7b", "Verse 1, line 7: the card slides off", draw(card(60, 86) + pip(0, 0, 40) + [(0, [[-96, 40], [-150, 40]]), (0, [[-96, 0], [-170, 0]]), (0, [[-96, -40], [-150, -40]])], R, 200, x=-160), {9: 150})
    s.caption("line 8", "Verse 1, line 8: her card on the far wall", lambda z, y: icons.icon("room", 0, P, z, y=y) + draw(card(20, 28) + pip(0, 0, 14), ("red", "red"), z, y=y),
              (205, 70), {8: 160, 11: 40}, "red")
    s.pic("line 9a", "Verse 1, line 9: the card on a bad signal, in bands", draw(static(0), R, 300), {8: 235, 11: 200})
    s.pic("line 9b", "Verse 1, line 9: a kiss blown", draw(lips(1), ("red", "purple"), 310), {11: 120})
    s.lit(21, 0, "Verse 1: gates rush past, red", m.gate_rush(m.RED, m.WHITE, 0)[:4], 1.8)
    s.pic("line 10", "Verse 1, line 10: a cut stone, turning", draw(jewel(0), ("white", "red"), 310), {8: 185})
    s.lit(22, 0.5, "Verse 1: a lattice chase", m.lattice(m.RED, m.WHITE, 0)[:5], 2.5)
    s.pic("line 12a", "Verse 1, line 12: a win: her card, crowned, in rays", draw(card(44, 62) + pip(0, 0, 30), R, 220, y=-50) + draw([(0, CROWN)], R, 150, y=60) +
          m.rays_round(10, "white", 270, 334), {11: 120})
    s.pic("line 12b", "Verse 1, line 12: a loss: a broken heart", m.hard_fit(icons.icon("heart", 3, R, 270), 26), {11: 150})
    s.pic("line 13", "Verse 1, line 13: her card torn down the middle", draw(torn(0), P, 270), {11: 100})
    s.lit(25, 0.5, "Verse 1, no bass: one pink sheet", m.beam(m.VIOLET, 2))
    s.pic("line 14", "Verse 1, line 14: the crown topples", draw(_all([(0, CROWN)] + [(1, [[-50, 52], [50, 52]])], dy=-70, scale=1.0), P, 300, turn=-18), {7: 155})
    s.pic("line 15", "Verse 1, line 15: a chess queen makes her move", draw(chess(1), P, 260, x=-90), {9: 145})

    s.strike(28, "THE BASS COMES BACK: diamonds and hearts turn over, pink", suits(m.VIOLET, m.WHITE, 0)[:7], 3)
    s.caption("line 16", "Verse 1, line 16: an eye with a heart for a pupil", lambda z, y: draw(heart_eye(1), P, z * 1.15, y=y), (230, 85), {11: 130}, "white", 100)
    first, second = (n.split()[0][0] for n in ARTIST.split(", "))
    s.pic("line 17a", "Verse 1, line 17: a court card with his initial", draw(royal(second), P, 290), {8: 185})
    s.pic("line 17b", "Verse 1, line 17: and one with the other's", draw(royal(first), R, 290), {8: 200})
    s.lit(30, 1.3, "Verse 1: scissors, pink", m.scissor(m.VIOLET, m.WHITE, 1)[:4], 2)
    s.pic("line 18", "Verse 1, line 18: the four of hearts, thrown in, spinning", draw(four(0), R, 280), {6: 215})
    s.lit(31, 2, "Verse 1: the 808 walks", walk(m.VIOLET, m.WHITE, 1)[4:], 2)
    s.pic("line 20a", "Verse 1, line 20: the upper end of her card: a halo", draw(two_ended(0), P, 320), {8: 150})
    s.pic("line 20b", "Verse 1, line 20: horns", draw(queen("open", hat=HORNS, collar=False, mouth="small"), ("red", "white"), 290, y=-30), {8: 165})
    s.pic((33, 2.2), "Verse 1: she is both: one card, two ends, turning end over end", draw(two_ended(1), P, 325), {6: 172})
    s.pic("line 22", "Verse 1, line 22: a tangle, and a heart in it", icons.icon("scribble", 1, R, 300) + draw(pip(0, 0, 40), ("purple", "white"), 200), {7: 150, 8: 180})
    s.pic("line 23a", "Verse 1, line 23: the card has grown legs: it runs", draw(walker(0), R, 270, x=-215), {9: 160})
    s.pic("line 23b", "Verse 1, line 23: and nobody catches it", draw(walker(1), R, 270, x=-205), {9: 170})
    s.lit(36, 1.0, "Verse 1: nearly nothing: one white sheet", m.beam(m.WHITE, 0))
    s.pic("line 24", "Verse 1, line 24: the title, said on its own (Times Italic, white)", title(0, 153), {11: 60}, text=WORD)
    three = lambda z, y: [p for x, dy, c, q in ((-0.72, 0.42, R, 0), (0.72, 0.42, R, 1), (0, -0.5, ("purple", "white"), 2))
                          for p in draw([a for i, a in enumerate(coupe(q)) if i not in (1, 2)], c, z * 0.62, x=x * z, y=y + dy * z)]
    s.caption("line 25", "Verse 1, line 25: her fleet, on heart-shaped wheels", three, (215, 78), {11: 160}, "red", 90)
    s.pic("line 26", "Verse 1, line 26: she puts her glasses on", draw(queen("glasses") + [(1, [[-3, 20], [3, 20]])], P, 310), {8: 150})


def _two_of_her() -> list:
    return card(70, 98) + _all(queen("open", collar=False, mouth="small"), scale=0.72, dy=-22)


def _burst_of_cards() -> list[list[int]]:
    parts = pip(0, 0, 34)
    for i in range(7):
        parts += _all(_all(card(13, 19), dy=70, turn=25 * (-1) ** i), turn=360 * i / 7) + _all([(0, [[0, 44], [0, 34]])], turn=360 * (i + .5) / 7)
    return draw(parts, R, 325)


def title(k: int, budget: int) -> list[list[int]]:
    """The title, another way each time it is written: 0 alone, white over red; 1 last, small and whole, under her pip."""
    top, low = WORD[:5], WORD[5:]
    if k == 0:
        return words(top, "white", 73, 165, y=105, width=290) + words(low, "red", 80, 165, y=-105, width=290)
    return draw(pip(0, 0, 60), R, 100, y=215) + words(WORD, "white", budget - 11, 130, y=-10, width=325)


def _echo(s: Score) -> None:
    """Beams only. The call and then its echo: another sheet, another side of the room."""
    look = s.from_library
    look(40, 0, "haze:light_sheet_sweep", ("purple", "white"))
    look(40, 2.9, "haze:scissor_planes", ("red", "white"))
    look(41, 1.7, "haze:fan_swing", ("white", "red"))
    look(41, 3.8, "haze:harp_sweep", ("purple", "white"))
    look(42, 1.9, "haze:breathing_cone", ("red", "purple"), {8: 150})
    look(43, 0, "haze:beam_sweep", ("white", "red"))
    look(43, 2.0, "haze:three_planes", ("purple", "white"))
    s.lit(44, 0.5, "The echo: everybody stops: ONE red beam", m.beam(m.RED, 0))
    look(44, 3.4, "haze:searchlights", ("white", "red"))
    look(45, 1.0, "haze:gateway", ("purple", "white"), {8: 165})
    look(45, 2.8, "haze:double_helix", ("red", "white"))
    look(46, 0.6, "haze:rolling_swell", ("purple", "white"))
    look(46, 2.4, "haze:ladder_climb", ("white", "red"))
    look(47, 0, "haze:sunburst_breathe", ("red", "white"), {6: 170})


def _hook2(s: Score) -> None:
    s.strike(48, "HOOK 2: the heart again, pink and red, twice the rays", heartbeat(m.VIOLET, m.RED, 1), 4)
    s.pic("hook 2 wakes", "Hook 2: five of her cards open in a fan", draw(fan(5, 27, 1.35), R, 235, y=-70), {8: 168})
    s.lit(50, 0, "Hook 2: hearts and diamonds change places", suits(m.RED, m.WHITE, 1)[:6], 2.5)
    s.pic("hook 2 question", "Hook 2: two speech bubbles, a heart in the answer", icons.icon("bubble", 2, P, 290) + draw(pip(0, 0, 40), ("red", "red"), 150, x=128, y=-75), {8: 152, 11: 90})
    s.lit(51, 1.5, "Hook 2: the 808 walks", walk(m.VIOLET, m.RED, 1)[3:], 2.5)
    s.pic("hook 2 answer", "Hook 2: she blows a kiss", draw(queen("wink", mouth="small"), P, 260, x=-60) + draw(pip(0, 0, 60), ("red", "red"), 90, x=235, y=-60), {8: 156})
    s.pic("hook 2 beat", "Hook 2: an arrow through her heart", draw(arrowed(1), R, 290), {8: 195})
    s.from_library(53, 1, "haze:corkscrew", ("red", "white"), {6: 200})      # the haze sweep HAZE_DROPS asks for
    s.lit(53, 3.5, "Hook 2: pinwheels, pink", m.pinwheel(m.VIOLET, m.WHITE, 0)[:6], 2.5)
    s.pic("hook 2 knot", "Hook 2: the A-Knot is the pip of a big red heart", draw(pip(0, 0, 100), ("red", "red"), 330) + brand.knot("white", size=230, y=10, budget=50), {8: 200}).look = "logo:heart_knot"
    s.pic("hook 2 wild", "Hook 2: her card kicks up its heels", draw(walker(3), R, 300), {8: 205})
    s.pic("hook 2 none", "Hook 2: no answer: the question mark leans the other way", icons.icon("question", 2, P, 320), {8: 200})


def _verse2(s: Score) -> None:
    s.lit(56, 0, "Verse 2: stars chase, white and red", m.star_chase(m.WHITE, m.RED, 0)[:4], 2)
    s.caption("line 38", "Verse 2, line 38: she sweeps up", lambda z, y: draw(brush(0), R, z, y=y) + draw(walker(1), ("red", "purple"), z * 0.72, x=-150, y=y - 20), (190, 75), {9: 150, 11: 60}, "white")
    s.lit(57, 2.5, "Verse 2: the sweep of it: a fan thrown side to side", m.fan_scan(m.RED, m.WHITE, 0)[:4], 2.4)
    s.pic("line 39", "Verse 2, line 39: she throws her arms up", draw(walker(2), R, 300), {11: 140, 8: 165})
    s.pic("line 40", "Verse 2, line 40: winged hearts go by", draw(winged(0), R, 150, x=-255, y=130) + draw(winged(1), P, 190, x=30, y=20) + draw(winged(0), R, 130, x=-200, y=-170), {9: 150})
    s.lit(59, 2.4, "Verse 2: petals, red and white", m.bloom(m.RED, m.WHITE, 0)[:4], 2)
    s.caption("line 41", "Verse 2, line 41: a hand that says stop, her pip in its palm", lambda z, y: icons.icon("hand", 0, P, z, y=y) + draw(pip(0, 0, 30), ("red", "red"), z * 0.75, y=y - 0.2 * z), (180, 85), {11: 60}, "red", 90)
    s.pic("line 42", "Verse 2, line 42: her eyes half shut", draw(queen("half"), P, 320), {8: 148})
    s.pic("line 43", "Verse 2, line 43: she goes for a walk, stride after stride", draw(walker(0), ("purple", "white"), 150, x=-262) + draw(walker(1), R, 175, x=-100) + draw(walker(0), ("red", "white"), 150, x=62), {9: 149})
    s.pic("line 44", "Verse 2, line 44: three crowned cards", [p for x, z, c in ((-228, 170, P), (228, 170, P), (0, 215, R)) for p in draw(
        card(52, 90) + _all([(0, [[-52, 0], [-60, 46], [-26, 20], [0, 56], [26, 20], [60, 46], [52, 0], [-52, 0]])], scale=0.62, dy=0), c, z, x=x)], {8: 165})
    s.lit(63, 2.8, "Verse 2: hearts and diamonds, gone quiet", suits(m.WHITE, m.RED, 0)[:4], 3)
    s.caption("line 45", "Verse 2, line 45: she has earrings on", lambda z, y: draw(queen("shut") + [(1, [[x, -56], [x - 12, -72], [x, -92], [x + 12, -72], [x, -56]]) for x in (-86, 86)], P, z, y=y)
              , (200, 95), {11: 80}, "red", 90)
    s.caption("line 46", "Verse 2, line 46: she comes up out of the water", lambda z, y: draw(swim(0), P, z * 1.15, y=y), (215, 70), {11: 150}, "white", 90)
    s.from_library(66, 0.1, BUILTINS[66], None, hold=2 * BAR)
    s.lit(68, 0, "THE BASS BACK UNDER HER: scissors open, red and white", m.busy(m.scissor(m.RED, m.WHITE, 1))[:8], 2)
    s.lit(68, 2, "Verse 2: the star strobes", m.star_strobe(m.WHITE, m.RED, 1)[:8], 2.6)
    s.caption("line 49", "Verse 2, line 49: a jester's cap on her", lambda z, y: draw(queen("open", 7, hat=CAP) + [(1, [[x, y_ + 9], [x - 8, y_], [x, y_ - 9], [x + 8, y_], [x, y_ + 9]]) for x, y_ in ((-99, 46), (99, 46))], R, z, y=y), (215, 70), {11: 170}, "red", 95)
    s.caption("line 50", "Verse 2, line 50: a skyline for a crown", lambda z, y: draw(queen("open", hat=SKYLINE), P, z * 0.98, y=y - 15), (205, 85), {11: 60}, "white", 78)
    s.pic("line 51", "Verse 2, line 51: she drives a coupe with hearts for wheels", draw(coupe(1), R, 325, y=-60) + draw(_all([(0, CROWN)], scale=0.42, dx=10, dy=34), ("purple",), 325, y=-60) +
          m.sheets((-250,), "white") + m.segs([((-330, -160), (-260, -160)), ((-330, 60), (-230, 60))], "red"), {11: 230})


def _peak(s: Score) -> None:
    rb, each = m.rainbow, {"each": True}
    s.strike(72, "HOOK 3: the heart in every colour, and the only rainbow of the show", rb(heartbeat, 1), 4)
    s.pic("hook 3 wakes", "THE WHEEL: nine of her cards in a ring, in every colour, spinning", _wheel_of_colour(), {6: 205})
    s.lit(74, 0, "Hook 3: cards thrown in every colour", rb(turning, 1)[:6], 2.5)
    s.pic("hook 3 question", "Hook 3: five cards in five colours, a heart on each", _fan_of_colour(5), {8: 185})
    s.lit(75, 1.5, "Hook 3: the 808 walks, rainbow", rb(walk, 1)[3:], 2.5)
    s.pic("hook 3 answer", "Hook 3: she winks, in every colour", draw(queen("wink"), SIX, 325, **each), {8: 158})
    s.pic("hook 3 beat", "Hook 3: her pip in a ring of coloured rays, spinning", draw(pip(0, 0, 80), ("red",), 220) + m.radial(12, SIX, 332, 235), {6: 225})
    s.lit(77, 1, "Hook 3: starbursts and rings, a colour an eighth", m.burst(m.RAINBOW, 0)[:8], 2.5)
    s.lit(77, 3.5, "Hook 3: rainbow gates", rb(m.gate_rush, 0)[:6], 2.5)
    s.from_library(*ONSETS["hook 3 knot"], "logo:knot_rainbow", None, {8: 185}).role = "hook 3 knot"
    s.pic("hook 3 wild", "Hook 3: a burst in every colour", icons.icon("shock", 1, SIX, 325, each=True), {6: 230})
    s.pic("hook 3 none", "Hook 3: no answer, and no matter", icons.icon("question", 0, ("yellow", "cyan"), 325), {8: 210})


def _wheel_of_colour() -> list[list[int]]:
    out, n = [], 9
    for i, part in enumerate(wheel(n)):
        out += draw([part], (SIX[i // 2 % 6],) * 2 if i < 2 * n else ("red",), 330)
    return out


def _fan_of_colour(n: int) -> list[list[int]]:
    out = []
    for i, part in enumerate(fan(n, 27, 1.35)):
        out += draw([part], (SIX[i // 2 % 6],) * 2, 235, y=-70)
    return out


def _deck_dances(s: Score) -> None:
    s.lit(80, 0, "The deck dances: the heartbeat, red and white again", heartbeat(m.RED, m.WHITE, 2)[:5], 2.5)
    s.pic((80, 3.5), "The deck dances: seven cards in a fan", draw(fan(7, 25, 1.35, 17), R, 235, y=-60), {8: 175})
    s.from_library(81, 2, "logo:knot_diamond", ("red", "white"), {8: 190})
    s.from_library(82, 0.3, BUILTINS[82], None, hold=1.92 * BAR)
    s.lit(84, 0, "The deck dances: cards thrown, pink and white", turning(m.VIOLET, m.WHITE, 1), 4)


def _credits(s: Score) -> None:
    first = words("POP", "white", 60, 165, y=105) + words("SMOKE", "red", 90, 165, y=-105)
    s.pic((85, 0.6), "Credit: POP SMOKE (Times Italic, white over red)", first, {11: 60}, text=CREDITS[0])
    s.lit(86, 1, "Credits: the lattice, pink", m.weave(m.VIOLET, m.WHITE, 1)[:6], 2)
    s.pic((87, 1), "Credit: FT. FIVIO FOREIGN (Futural, pink and white)", m.lettering("FT. FIVIO", "Futural", "violet", 135, y=95, budget=60, width=300) +
          m.lettering("FOREIGN", "Futural", "white", 135, y=-95, budget=60, width=300), {11: 60}, text=CREDITS[1])


def _asleep_again(s: Score) -> None:
    s.pic((89, 0), "Asleep again: the card, her eyes shut", draw(court("shut"), P, 320), {8: 140})
    s.lit(89, 2.5, "Asleep again: the card edge-on: one red sheet", m.beam(m.RED, 0))
    s.pic((90, 2.9), "The title under her pip (Times Italic, white)", title(1, 156), {11: 50}, text=WORD)
    s.dark(bar(91, 3), "end")


SCORE = (_asleep, _hook1, _verse1, _echo, _hook2, _verse2, _peak, _deck_dances, _credits, _asleep_again)


def score(lyrics: str | None = None) -> Score:
    s = Score(selected(lyrics))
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
