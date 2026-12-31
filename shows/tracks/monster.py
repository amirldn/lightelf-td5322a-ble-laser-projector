"""Monster, Nines: there is something under the bed, and it gets bigger every time the bass comes back.

    .venv/bin/python -m shows.tracks.monster            the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.monster --slots    where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.monster --missed   looks there was no room for (should be none)

WHAT WAS MEASURED, on this file (music/monster.mp3, 164.454 s decoded; the playlist row says 164.454)
  Tempo    83.00 BPM. The kick fitter alone says 110.67, which is four thirds of it: the bass plays dotted figures. The bass, snare and
           hat onsets each put 83.0 (or 166) first on their own, the song repeats itself best at a lag of 2.90 s, which is one bar, and
           the snare is on beats 2 and 4. Folding the hats over all bars puts the bar line at 0.147 s: bar n is at 0.147 + 2.8916 n.
  Entry    The first drum is at 11.713 s, bar 4 to the millisecond. Before it there is a tag and next to nothing else.
  Holes    In bars 12, 20, 36 and 44 the drums are out and the bass stops after a beat and a half; it slides back in from beat 4 and
           the whole beat lands on 13, 21, 37 and 45. In bars 27 and 51 the drums are out and the bass stops half way.
  Voice    Read off spectrograms, syllable by syllable, against the beat. The line timings that came with the page are in the right
           order and mostly up to a beat EARLY (they often mark the breath before the line), so ONSETS holds the measured ones.
  The gap  The hook is four lines, sung twice. The third ends on the title word, on beat 4. The fourth is the same line, and stops
           just before it: from beat 4 of bars 23, 27, 47 and 51 nobody sings. The beat waits for a word that never comes.

  bars     what is heard                         what is seen
  0-3      a tag, near silence                   bats; a bed at night; under it, two eyes of different sizes. They blink. They come closer
  4-11     verse 1, light bass                   DROP: the bedroom comes alive. A dust bunny, a watch that sways, a plug with a face, a
                                                 mirror with the wrong person in it. A claw comes over the edge
  12-19    a hole, then the heavy bass           footprints; DROP: IT LOOKS OVER THE BED. Claw marks down the wall, a clapperboard that bites
  20-27    a hole, HOOK 1                        an arm that will not stop growing; DROP: IT STANDS UP
  28-35    verse 2, light bass again             HAZE ONLY: somebody has found a torch. Twice it catches the eyes
  36-43    a hole, then the heavy bass           a claw; DROP: ITS SHADOW FILLS THE WALL. A star, a ghost at the wheel, a crooked house
  44-51    a hole, HOOK 2                        a tongue; DROP, THE PEAK AND THE ONLY RAINBOW: the monsters' ball
  51-55    the beat once more, no voice          the lamp goes on: it was knee high all along. It dances, it goes to bed, the eye shuts

THE MOTIF is the pair of odd eyes, big on the left and small on the right. Whatever wears them is the monster. `stage` on a cue says how
much of it can be seen: 1 the eyes, 2 over the bed, 3 on its feet, 4 the shadow, 5 only a face as big as the wall, 0 as it really is.
THE JOKE is the gap. Where the voice leaves the title word out, the room goes dark and the wall answers with the thing itself (`GAPS`):
on its feet; only the eyes; the face; and the last time the light comes on.
IT GROWS: each time the hook's first line comes round another part of it does: an arm, its legs, its tongue, its neck.
THE TITLE is written where it is sung, with one of the eyes for its O, and never set the same way twice.
MOVEMENT is what the picture would do: cars and planes go past, snores rise, the little ones turn round, the monster shakes, words only sway.
COLOUR: violet is the night and the room, green is the monster and nothing else is, white is light. Gold is for what glitters. All six
only from bar 45 to the end of bar 50.
WORDS: the page is optional and is read at runtime. WORDS names four places by digest; a picture is there with or without them.
Nothing here is gory: no blood, no weapons, and the lines about those get beams or an animal.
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

# --- the song ---------------------------------------------------------------------------------------------------------

TITLE = "Monster"
ARTIST = "Nines"
AUDIO = "music/monster.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "monster-lyrics.txt"
DURATION = 164.454
BPM = 83.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.147
G = m.Grid(BPM)

SECTIONS = [(-1, "under the bed"), (4, "verse 1: the bedroom"), (12, "verse 1: footprints"), (13, "verse 1: over the bed"), (20, "hook 1"), (28, "verse 2: the torch, in haze"),
            (36, "verse 2: the claw"), (37, "verse 2: the shadow"), (44, "hook 2"), (45, "hook 2: the monsters' ball, RAINBOW"), (51, "the lamp"), (52, "as it really is"), (54, "bedtime")]
DROPS = (4, 13, 21, 37, 45)                  # the bars the beat comes in or comes back on
GAPS = (23, 27, 47, 51)                      # the bars whose last beat the voice leaves empty
GAP_BEAT = 3.0                               # where the missing word would have been
PEAK, PEAK_END = 45, 51                      # the only bars the rainbow is allowed in
BLACKOUT = 0.98                              # seconds of dark before a drop: what a list needs after it, and a tenth
HAZE_BARS = (28, 36)
HAZE_DROPS = tuple(n for r in [random.Random("monster")] for n in DROPS if r.random() < 1 / 3)
BUILTINS = {0: "prog:animation_a:38", 42: "prog:animation_a:34"}       # bats; a big cat prowling
SWAY_FROM = ((0, 50), (4, 110), (13, 150), (20, 120), (21, 150), (36, 110), (37, 160), (45, 190), (51, 60))     # least warp (cnf 11) of a picture, from a bar on


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for first, s in reversed(SECTIONS) if b >= first - 1e-6), 'under the bed')}"


# (bar, beat) at which each line of the page starts, counting beats from 0
HOOK = ((0, .82), (1, .85), (2, .85), (3, .8), (4, .82), (5, .85), (6, .85), (7, .8))
ONSETS = [(0, 1.7), (4, .35), (4, 3.3), (6, .85), (7, 1.1), (7, 3.7), (8, 2.35), (8, 3.5), (10, 1.1), (11, 1.1), (12, .9), (13, .4), (14, .05), (15, .7), (16, .55), (17, .45), (17, 3.7), (19, .7),
          *[(20 + n, b) for n, b in HOOK],
          (27, 3.35), (28, 3.65), (29, 3.65), (30, 2.0), (32, 1.1), (33, 1.05), (34, .7), (35, 1.05), (36, .85), (37, .65), (37, 2.85), (38, .7), (38, 3.75), (40, 1.1), (41, .2), (42, .95), (43, .7),
          *[(44 + n, b) for n, b in HOOK]]

# The only words of the page that may be shown: (its line, its place in the line, sha-256). Anything else fails closed.
WORDS = {"a": (18, 3, "73834addcec7"), "c": (6, -1, "0967115f2813"), "d": (40, -1, "30de4f96dcff"), "e": (43, 3, "73834addcec7")}
WORD = TITLE.upper()
OWN_WORDS = (WORD, "NINES")


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """One slot for each line of the page, at the beat it is rapped on. The page has no section headers: its first line is its
    title, and the rest are dealt out in order (a line that is only an aside counts)."""
    rows = [Slot(n + b / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, b) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if lines and lines[0].casefold() == f"{ARTIST} - {TITLE}".casefold():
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


# --- pictures of this song's own (strokes in a box of -100..100, y up). Roles: 0 the monster, 1 the room, 2 light ---------

_arc, _all = icons.arc, icons.arrange


def odd_eyes(x: float = 0, y: float = 0, r: float = 24, look: float = 0, shut: bool = False, down: float = 0) -> list:
    """THE MOTIF: a big eye on the left and a small one on the right. look: -1 left to 1 right. shut: two curved lids."""
    out = []
    for dx, dy, s, n in ((-1.15, 0, 1, 8), (1.1, -.12, .66, 6)):
        cx, cy, q = x + dx * r, y + dy * r, s * r
        if shut:
            out.append((2, _arc(cx, cy + q * .3, q, q * .6, 200, 340, 3)))
        else:
            out += [(2, _arc(cx, cy, q, q, 90, 450, n)), (0, _arc(cx + look * q * .42, cy - down * q * .4, q * .4, q * .48, 90, 450, 4 if n == 8 else 3))]
    return out


BODY = [[-58, -92], [-66, -30], [-60, 18], [-46, 48], [-66, 92], [-20, 66], [20, 66], [66, 92], [46, 48], [60, 18], [66, -30], [58, -92], [30, -76], [0, -92], [-30, -76], [-58, -92]]


def _fangs(w: float, y: float, drop: float) -> list:
    """A grin: a straight lip and four teeth under it."""
    return [[-w, y], [-.7 * w, y - drop], [-.4 * w, y - .1 * drop], [-.12 * w, y - drop], [.12 * w, y - drop], [.4 * w, y - .1 * drop], [.7 * w, y - drop], [w, y], [-w, y]]


def _claw_arm(side: int, up: bool) -> list:
    arm = [[60, 6], [88, 30], [82, 58], [90, 48], [96, 64], [100, 44]] if up else [[62, -6], [86, -34], [78, -58], [87, -52], [92, -66], [98, -46]]
    return [(0, [[side * px, py] for px, py in arm])]


def fur_monster(k: int = 0) -> list:
    """The whole monster: 0 arms down, 1 arms up and roaring, 2 and 3 dancing, an arm up each side."""
    k %= 4
    arms = _claw_arm(-1, k in (1, 2)) + _claw_arm(1, k in (1, 3))
    out = [(0, BODY), *arms, *odd_eyes(0, 28, 21, (0, 0, -.8, .8)[k]), (2, _fangs(36, -16, 18 if k != 1 else 34))]
    return [(role, [[px + (0, 0, -.16, .16)[k] * py, py] for px, py in s]) for role, s in out]


def mini_monster(k: int = 0) -> list:
    """The monster in thirty points, for a pose a beat: 0 and 1 an arm up each side, 2 a crouch, 3 a jump."""
    k %= 4
    body = [[-46, -84], [-54, 14], [-60, 84], [-16, 56], [22, 56], [60, 84], [54, 14], [46, -84], [-46, -84]]
    up = {0: (1, -1), 1: (-1, 1), 2: (-1, -1), 3: (1, 1)}[k]
    parts = [(0, body), (2, _arc(-20, 20, 17, 17, 90, 450, 5)), (2, _arc(22, 18, 11, 11, 90, 450, 4)), (2, [[-26, -22], [0, -36], [28, -20]]),
             *[(0, [[s * 54, 4], [s * 94, 4 + 48 * u]]) for s, u in zip((-1, 1), up)]]
    return _all(parts, dy=(0, 0, -12, 14)[k], sx=1.0) if k != 2 else [(r, [[x * 1.05, y * .76 - 20] for x, y in s]) for r, s in parts]


def under_the_bed(k: int = 0) -> list:
    """A bed from the side: 0 nothing under it, 1 two odd eyes, 2 they look round, 3 they blink, 4 a claw comes out."""
    k %= 5
    bed = [(1, [[-98, -84], [-98, 74]]), (1, [[98, -84], [98, 48]]), (1, [[-98, 4], [98, 4]]), (1, [[-94, 30], [-80, 46], [-52, 46], [-42, 30]]), (1, [[-98, 30], [-42, 30], [-20, 50], [40, 46], [98, 32]])]
    eyes = [] if k == 0 else odd_eyes(2 if k < 4 else -28, -42, 23, (0, 0, .9, 0, .9)[k], shut=k == 3)
    claw = [(0, [[44, -84], [50, -58], [72, -52], [76, -78], [82, -54], [92, -60], [94, -82]])] if k == 4 else []
    return bed + eyes + claw


def over_the_bed(k: int = 0) -> list:
    """It looks over the edge of the bed: 0 eyes and paws, 1 it has seen you, 2 it ducks."""
    k %= 3
    h = (0, 14, -34)[k]
    head = [[-54, -30], [-58, 6 + h], [-46, 40 + h], [-66, 84 + h], [-20, 58 + h], [20, 58 + h], [66, 84 + h], [46, 40 + h], [58, 6 + h], [54, -30]]
    paw = lambda x: (0, [[x - 16, -30], [x - 14, -14], [x, -8], [x + 14, -14], [x + 16, -30]])
    nails = [(2, [[x + d, -30], [x + d, -46]]) for x in (-78, 78) for d in (-9, 0, 9)]
    return [(1, [[-100, -30], [100, -30]]), (1, [[-100, -62], [100, -62]]), (0, head), paw(-78), paw(78), *nails, *odd_eyes(0, 16 + h, 22, (0, 0, .8)[k], down=(1, 0, 0)[k])]


def big_claw(k: int = 0) -> list:
    """A paw reaching down from above: 0 open, 1 closing."""
    c = (0, 1)[k % 2]
    out = [(0, [[-34, 100], [-40, 30], [-66, 4], [-62, -26], [62, -26], [66, 4], [40, 30], [34, 100]])]
    for i, x in enumerate((-46, -2, 42)):
        tip = (x - 14 + 28 * i / 2) * (1.25, .5)[c]
        out.append((2, [[x - 13, -26], [x - 9 + (tip - x) * .4, -62], [tip, -98 + 10 * c], [x + 9 + (tip - x) * .4, -60], [x + 13, -26]]))
    return out + [(0, [[-20, 34], [-12, 14]]), (0, [[14, 36], [18, 16]])]


def claw_marks(k: int = 0) -> list:
    """Three slashes down the wall; on the second step three more across them."""
    slash = lambda x: [[x + 22, 96], [x - 2, 20], [x - 26, -96], [x + 14, 10], [x + 22, 96]]
    one = [(0, slash(x)) for x in (-58, 0, 58)]
    return one if k % 2 == 0 else [(1, [[x + 20, 90], [x - 20, -90]]) for x in (-58, 0, 58)] + _all(one, turn=80, scale=.95)


def dust_bunny(k: int = 0) -> list:
    """A ball of dust with ears and the odd eyes: 0 sitting, 1 hopping."""
    spikes = [[(88 if i % 2 else 64) * .78 * math.cos(math.radians(90 + 360 * i / 18)), -28 + (88 if i % 2 else 64) * .7 * math.sin(math.radians(90 + 360 * i / 18))] for i in range(19)]
    ears = [(1, [[s * 14, 20], [s * (30 + 12 * (k % 2)), 92], [s * 44, 84], [s * 36, 16]]) for s in (-1, 1)]
    return _all([(1, spikes), *ears, *odd_eyes(0, -22, 18, (.6, -.6)[k % 2])], dy=(-4, 8)[k % 2])


def plug_face(k: int = 0) -> list:
    """An electric plug on its cable, with a face: 0 out, 1 sparking."""
    out = [(1, [[-46, 20], [46, 20], [46, -24], [20, -54], [-20, -54], [-46, -24], [-46, 20]]), (2, [[-24, 20], [-24, 62], [-12, 62], [-12, 20]]), (2, [[12, 20], [12, 62], [24, 62], [24, 20]]),
           (1, [[0, -54], [0, -72], [22, -84], [50, -72], [66, -90], [98, -84]]), *odd_eyes(0, -6, 13, (.6, 0)[k % 2])]
    return out + ([(2, [[x, 72], [x + d, 82], [x - d, 88], [x, 100]]) for x, d in ((-18, 9), (18, -9))] if k % 2 else [])


def wrong_mirror(k: int = 0) -> list:
    """A hand mirror, and the face in it is not yours: 0 it looks, 1 it grins."""
    return [(1, _arc(0, 24, 58, 72, 90, 450, 14)), (1, [[-10, -48], [-12, -98], [12, -98], [10, -48]]), (0, [[-40, 52], [-46, 84], [-18, 66], [18, 66], [46, 84], [40, 52]]), *odd_eyes(0, 34, 18, (.6, 0)[k % 2]),
            (2, [[-28, -2], [0, -10], [28, -2]] if k % 2 == 0 else _fangs(32, 2, 18))]


def star_face(k: int = 0) -> list:
    """A star with the odd eyes: 0 upright, 1 bigger, a tenth of a turn on."""
    out, turn = ((96, 0), (100, 20))[k % 2]
    pts = [[(out if i % 2 == 0 else out * .46) * math.cos(math.radians(90 + turn + 36 * i)), (out if i % 2 == 0 else out * .46) * math.sin(math.radians(90 + turn + 36 * i))] for i in range(11)]
    return [(1, pts), (2, _arc(-16, 6, 13, 13, 90, 450, 5)), (2, _arc(16, 4, 8, 8, 90, 450, 4)), (2, [[-16, -20], [0, -26], [18, -16]])]


def paw_prints(k: int = 0) -> list:
    """Clawed footprints going off into the distance, a few more on each step."""
    out = []
    for i in range((3, 4, 5)[k % 3]):
        s, x, y = .40 * .8 ** i, (-1) ** i * (52 - 9 * i), -72 + 42 * i - 2 * i * i
        out += _all([(0, [[-52, -60], [-60, 10], [0, 34], [60, 10], [52, -60], [0, -74], [-52, -60]]), *[(2, [[d, 44], [d * 1.25, 88]]) for d in (-50, 0, 50)]], scale=s, dx=x, dy=y)
    return out


def snapping_clapper(k: int = 0) -> list:
    """A film clapperboard with teeth: 0 wide open, 1 it bites."""
    jaw = [(1, [[-84, 22], [-84, 44], [84, 44], [84, 22]]), (2, [[-84, 22], [-63, 4], [-42, 22], [-21, 4], [0, 22], [21, 4], [42, 22], [63, 4], [84, 22]])]
    jaw = _all(_all(jaw, dx=84, dy=-22), turn=(23, 0)[k % 2], dx=-84, dy=(26, 22)[k % 2])
    return [(1, [[-84, 12], [84, 12], [84, -88], [-84, -88], [-84, 12]]), *jaw, *odd_eyes(0, -36, 22, (0, .7)[k % 2])]


def boxed_eyes(k: int = 0) -> list:
    """A parcel: 0 taped shut, 1 something lifts the lid from inside."""
    box = [(1, [[-66, 14], [66, 14], [66, -86], [-66, -86], [-66, 14]]), (1, [[0, 14] if k % 2 == 0 else [0, -30], [0, -86]])]
    if k % 2 == 0:
        return box + [(1, [[-74, 14], [-74, 38], [74, 38], [74, 14], [-74, 14]]), (2, [[0, 38], [-28, 62], [-40, 44], [0, 38], [40, 44], [28, 62], [0, 38]])]
    lid = _all([(1, [[-74, 0], [-74, 22], [74, 22], [74, 0], [-74, 0]])], turn=13, dy=62)
    return box + lid + odd_eyes(0, 28, 15, .4) + [(0, [[-60, 14], [-54, 2], [-46, 14], [-40, 2], [-34, 14]]), (0, [[36, 14], [42, 2], [48, 14], [54, 2], [60, 14]])]


def reaching_arm(k: int = 0) -> list:
    """An arm out of the dark, further out on each step, a coin just out of reach. It starts at the shoulder, so it grows as it arrives."""
    r = (-60, -28, 4)[k % 3]
    n = 3 + k % 3
    top = [[-100 + (r + 100) * i / n, 14 + 8 * math.sin(i * 1.7)] for i in range(n + 1)]
    low = [[x, y - 30] for x, y in reversed(top)]
    palm = [[r, 38], [r + 32, 44], [r + 32, -52], [r, -46]]
    claws = [(2, [[r + 32, y + 12], [r + 66, y], [r + 32, y - 12]]) for y in (30, -4, -38)]
    return [(0, top + palm + low), *claws, (2, _arc(r + 84, -4, 11, 17, 90, 450, 6))]


def long_legs(k: int = 0) -> list:
    """The monster on legs that grow, a step at a time."""
    leg = (20, 74, 124)[k % 3]
    y = -98 + leg
    body = [[-40, y], [-46, y + 40], [-52, y + 72], [-14, y + 56], [18, y + 56], [52, y + 72], [46, y + 40], [40, y], [-40, y]]
    out = [(0, body), (2, _arc(-16, y + 34, 13, 13, 90, 450, 5)), (2, _arc(18, y + 32, 9, 9, 90, 450, 4)), *[(0, [[s * 24, y], [s * 24, -98], [s * 44, -98]]) for s in (-1, 1)], (2, [[-14, y + 11], [20, y + 13]])]
    return out


def long_neck(k: int = 0) -> list:
    """Its neck grows out of the bottom of the wall: a head on one bend, on two, on three."""
    n = (2, 3, 5)[k % 3]
    y = -100 + 32 * n
    side = [[-14 + (16 if i % 2 else -16), -100 + 32 * i] for i in range(n)]
    head = [[-34, y], [-52, y + 40], [-16, y + 26], [18, y + 26], [52, y + 40], [34, y], [22, y - 14]]
    return [(0, side + head + [[px + 30, py] for px, py in reversed(side)]), (2, _arc(-14, y + 6, 12, 12, 90, 450, 5)), (2, _arc(16, y + 4, 8, 8, 90, 450, 4))]


def long_tongue(k: int = 0) -> list:
    """It puts its tongue out: short, down to its chin, down to the floor."""
    n = (2, 3, 5)[k % 3]
    left = [[-17 + (8 if i % 2 else -4), 26 - 24 * i] for i in range(n + 1)]
    x, y = left[-1]
    tongue = left + [[x + 14, y - 13], [x + 32, y]] + [[px + 32, py] for px, py in reversed(left[:-1])]
    head = [[-56, 6], [-60, 50], [-72, 98], [-22, 78], [22, 78], [72, 98], [60, 50], [56, 6]]
    return [(0, head), (2, [[-44, 26], [46, 26]]), (1, tongue), (2, _arc(-22, 54, 15, 15, 90, 450, 5)), (2, _arc(24, 52, 10, 10, 90, 450, 4))]


def bed_lifter(k: int = 0) -> list:
    """The monster with the bed over its head: 0 up it goes, 1 one-handed."""
    y = (56, 66)[k % 2]
    bed = _all([(1, [[-96, -22], [-96, 26]]), (1, [[96, -22], [96, 18]]), (1, [[-96, -6], [96, -6]]), (1, [[-96, 10], [96, 10]])], dy=y, turn=(0, 9)[k % 2])
    body = [[-48, -98], [-52, -30], [-40, 6], [-46, 34], [-14, 18], [14, 18], [46, 34], [40, 6], [52, -30], [48, -98], [-48, -98]]
    arms = [(0, [[-50, -28], [-84, -6], [-72, y - 8]]), (0, [[50, -28], [84, -6], [72, y - 8]] if k % 2 == 0 else [[50, -28], [82, -46], [54, -62]])]
    return bed + [(0, body), *arms, *odd_eyes(0, -14, 14, down=-1), (2, [[-20, -48], [0, -40], [22, -48]])]


def half_and_half(k: int = 0) -> list:
    """Half a man in half a hat and half the monster, split down the middle: 0 then 1 it is winning."""
    c = (0, -26)[k % 2]
    right = [[c, 62], [20, 64], [66, 92], [46, 46], [60, 16], [66, -30], [58, -92], [30, -76], [c, -92]]
    man = [(1, [[c - 56, 66], [c, 66]]), (1, [[c - 34, 66], [c - 34, 99], [c, 99]]), (1, _arc(c, 40, 36, 32, 128, 270, 4)), (1, [[c, 6], [c - 50, -2], [c - 62, -48]]), (1, [[c - 34, -22], [c - 34, -92], [c, -92]]),
           (2, [[c - 23, 46], [c - 9, 46]]), (2, [[c - 18, 22], [c, 20]])]
    return [(0, right), *man, (0, [[62, 4], [90, 30], [84, 56], [92, 46], [98, 62], [100, 42]]), (2, _arc(c + 30, 30, 18, 18, 90, 450, 7)), (0, _arc(c + 32, 30, 7, 8, 90, 450, 4)),
            (2, [[c, -14], [c + 12, -32], [c + 20, -16], [c + 32, -32], [c + 44, -12], [c, -14]])]


def crooked_house(k: int = 0) -> list:
    """A tall crooked house: 0 dark, but the windows are odd eyes, 1 they have turned to look."""
    return [(1, [[-62, -88], [-54, 8], [-74, 6], [-22, 64], [-18, 98], [-4, 78], [30, 42], [56, 50], [44, 6], [58, -88], [-62, -88]]), (1, [[-96, -88], [98, -88]]), (1, [[-14, -88], [-14, -52], [0, -42], [14, -52], [14, -88]]),
            *odd_eyes(0, 4, 18, (0, .8)[k % 2]), (2, _arc(74, 74, 18, 18, 60, 300, 6)), (2, [[83, 90], [72, 78], [83, 58]])]


def ghost_driver(k: int = 0) -> list:
    """A long car with a ghost at the wheel: 0 driving, 1 it waves."""
    car = [(1, [[-98, -52], [-96, -18], [-60, -10], [98, -10], [100, -52], [-98, -52]]), (1, _arc(-58, -56, 18, 18, 90, 450, 8)), (1, _arc(62, -56, 18, 18, 90, 450, 8)), (1, [[-62, -10], [-44, 26]])]
    ghost = [(2, [[-22, -10], [-24, 48], [-8, 74], [16, 74], [32, 48], [38, -10]]), (0, _arc(-6, 42, 9, 11, 90, 450, 5)), (0, _arc(16, 42, 6, 7, 90, 450, 4)), (2, [[36, 24], [58, 50 if k % 2 else 10], [70, 62 if k % 2 else 4]])]
    return car + ghost


def tower_climber(k: int = 0) -> list:
    """One tall block with a small monster on its roof: 0 holding on, 1 an arm in the air."""
    windows = [(1, [[x - 7, y - 6], [x - 7, y + 6], [x + 7, y + 6], [x + 7, y - 6], [x - 7, y - 6]]) for x, y in ((-18, -4), (18, -30), (-18, -56), (18, -76))]
    return [(1, [[-40, -98], [-40, 16], [40, 16], [40, -98], [-40, -98]]), *windows, *_all(mini_monster((2, 0)[k % 2]), scale=.44, dy=(50, 54)[k % 2])]


def lamp_and_shadow(k: int = 0) -> list:
    """The lamp is on: a very small monster, and the very large shadow it throws. 0 caught, 1 it waves."""
    small = _all(mini_monster((2, 0)[k % 2]), scale=.36, dx=-28, dy=-60)
    lamp = [(2, [[-94, -90], [-94, -30], [-100, -30], [-94, 0], [-78, 0], [-70, -30], [-94, -30]])]
    shadow = [(1, [[48 + .56 * px, 6 + .98 * py] for px, py in BODY])]
    return shadow + lamp + [(2, [[-76, -38], [-62, -46]])] + small


def tucked_in(k: int = 0) -> list:
    """The monster in the bed, asleep: 0 breathing in, 1 breathing out, one more letter of snore."""
    d = (0, 7)[k % 2]
    bed = [(1, [[-98, -84], [-98, 60]]), (1, [[98, -84], [98, 20]]), (1, [[-98, -40], [98, -40]]), (1, [[-98, -8], [-86, 6], [-34, 6], [-26, -8]]), (1, [[-28, -10], [-10, 14 + d], [40, 18 + d], [98, -6], [98, -40]])]
    head = [(0, [[-84, 4], [-88, 28], [-96, 54], [-70, 42], [-54, 42], [-28, 54], [-36, 28], [-40, 4]]), (2, _arc(-72, 22, 9, 6, 200, 340, 3)), (2, _arc(-50, 20, 6, 4, 200, 340, 3))]
    z = lambda x, y, s: (2, [[x - s, y + s], [x + s, y + s], [x - s, y - s], [x + s, y - s]])
    return bed + head + [z(-16, 62, 7), z(8, 78, 10)] + ([z(40, 90, 13)] if k % 2 else [])


MINE = {
    "fur_monster": icons.Icon(fur_monster, 4, {11: 170}, "a horned monster with odd eyes: arms down, roaring, dancing"),
    "mini_monster": icons.Icon(mini_monster, 4, {11: 150}, "a small monster, a pose a beat"),
    "under_the_bed": icons.Icon(under_the_bed, 5, {11: 50}, "a bed; odd eyes open under it, look round, blink; a claw"),
    "over_the_bed": icons.Icon(over_the_bed, 3, {11: 140}, "a monster looks over the edge of the bed, then ducks"),
    "big_claw": icons.Icon(big_claw, 2, {11: 130}, "a paw reaches down and closes"),
    "claw_marks": icons.Icon(claw_marks, 2, {11: 120}, "three claw marks, then three across them"),
    "dust_bunny": icons.Icon(dust_bunny, 2, {11: 150}, "a dust bunny with odd eyes, hopping"),
    "plug_face": icons.Icon(plug_face, 2, {11: 110}, "an electric plug with a face, then sparking"),
    "wrong_mirror": icons.Icon(wrong_mirror, 2, {11: 90}, "a hand mirror with a monster in it"),
    "star_face": icons.Icon(star_face, 2, {6: 150}, "a star with odd eyes, turning"),
    "paw_prints": icons.Icon(paw_prints, 3, {11: 60}, "clawed footprints going away"),
    "snapping_clapper": icons.Icon(snapping_clapper, 2, {11: 120}, "a film clapperboard with teeth, open then shut"),
    "boxed_eyes": icons.Icon(boxed_eyes, 2, {11: 120}, "a parcel, then something lifts the lid"),
    "reaching_arm": icons.Icon(reaching_arm, 3, {11: 90}, "an arm that grows, after a coin"),
    "long_legs": icons.Icon(long_legs, 3, {11: 120}, "a monster on legs that grow"),
    "long_neck": icons.Icon(long_neck, 3, {11: 120}, "a monster's neck grows"),
    "long_tongue": icons.Icon(long_tongue, 3, {11: 120}, "a monster puts its tongue out, longer each time"),
    "bed_lifter": icons.Icon(bed_lifter, 2, {11: 150}, "a monster lifts the bed over its head"),
    "half_and_half": icons.Icon(half_and_half, 2, {11: 120}, "half a man, half a monster"),
    "crooked_house": icons.Icon(crooked_house, 2, {11: 90}, "a crooked house whose windows look round"),
    "ghost_driver": icons.Icon(ghost_driver, 2, {11: 150}, "a ghost driving a long car"),
    "tower_climber": icons.Icon(tower_climber, 2, {11: 120}, "a small monster on top of a tower block"),
    "lamp_and_shadow": icons.Icon(lamp_and_shadow, 2, {11: 40}, "a very small monster and its very large shadow"),
    "tucked_in": icons.Icon(tucked_in, 2, {11: 50}, "a monster asleep in bed"),
}
_SPOOKY = {"playful", "story"}
icons.add(MINE, {name: ({"fur_monster": 4, "mini_monster": 4, "under_the_bed": 1, "tucked_in": 1, "paw_prints": 2, "bed_lifter": 4}.get(name, 3), set(_SPOOKY)) for name in MINE})


# --- frames too big or too special for the kit ------------------------------------------------------------------------

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
NIGHT = ("green", "purple", "white")         # the monster, the room, the light: the colours of nearly everything
GLOW = ("green", "yellow", "white")          # where something glitters


def put(parts: list, colors: tuple, x: float = 0, y: float = 0, size: float = 100, turn: float = 0, **how) -> list[list[int]]:
    return icons.render(parts, colors, size, x, y, turn, **how)


def P(name: str, k: int = 0, colors: tuple = NIGHT, size: float = 280, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """A picture. One of the shared kit's is drawn in (main, accent) = the room and the light."""
    if name not in MINE and colors in (NIGHT, GLOW):
        colors = (colors[1], "white")
    return icons.icon(name, k, colors, size, x, y, **how)


def eyes_alone(size: float = 100, look: float = 0, colors: tuple = NIGHT, shut: bool = False) -> list[list[int]]:
    return put(odd_eyes(0, 0, size, look, shut), colors, steps=2)


def giant_face(colors: tuple, each: bool = False) -> list[list[int]]:
    """Nothing but a face, as big as the wall: horns, the eyes, a mouth full of teeth."""
    teeth = [[-300, -70], [-225, -165], [-150, -80], [-75, -180], [0, -84], [75, -180], [150, -80], [225, -165], [300, -70]]
    jaw = [[300, -70], [240, -270], [150, -210], [70, -318], [0, -230], [-70, -318], [-150, -210], [-240, -270], [-300, -70]]
    horns = [[[-320, 120], [-310, 325], [-190, 235]], [[190, 235], [310, 325], [320, 120]]]
    return put([*odd_eyes(0, 95, 112), (2, teeth), (0, jaw), *[(0, h) for h in horns]], colors, each=each)


TITLE_ROWS = (            # each row: the letters, half its width, the heights of its foot and its head
    [("MONSTER", 318, -130, 130)],
    [("MON", 300, 20, 290), ("STER", 300, -290, -30)],
    [("MONSTER", 318, -140, 140)],
    [("MONSTER", 300, -110, 110)],
    [("MONSTER", 318, -120, 120)],
    [("MONSTER", 318, -120, 120)])
TITLE_WAYS = ("tall and as wide as the wall", "on two lines, filling it", "every letter another colour and jumping", "between two rows of teeth", "the eye open", "the eye shut")


def the_title(k: int, colors: tuple, room: int) -> tuple[list[list[int]], dict, str]:
    """The title word pulled out to the edges, one of the odd eyes for its O, another way each time: (points, motion, how)."""
    out, extra, i = [], [], 0
    for text, half, foot, head in TITLE_ROWS[k]:
        letters = m.glyph_strokes(text, "Futural", 200, 0, 300)
        xs, ys = zip(*[p for strokes in letters for s in strokes for p in s])
        fit = lambda p: [(p[0] - min(xs)) / (max(xs) - min(xs)) * 2 * half - half, (p[1] - min(ys)) / (max(ys) - min(ys)) * (head - foot) + foot]
        for strokes in letters:
            jump = (36, -36)[i % 2] if k == 2 else 0
            strokes = [[[x, y + jump] for x, y in map(fit, s)] for s in strokes]
            if text[0] == "M" and i == 1:
                ox, oy = zip(*[p for s in strokes for p in s])
                cx, cy, rx, ry = (min(ox) + max(ox)) / 2, (min(oy) + max(oy)) / 2, (max(ox) - min(ox)) / 2, (max(oy) - min(oy)) / 2
                lid = k == 5
                out += put([(0, _arc(cx, cy, rx, ry * .35, 185, 355, 4) if lid else _arc(cx, cy, rx, ry, 90, 450, 8))], ("white",))
                extra += [] if lid else put([(0, _arc(cx, cy, rx * .4, ry * .42, 90, 450, 4))], ("green",))
                top = cy + ry
                extra += put([(0, [[cx + s * rx * .85, top - ry * .3], [cx + s * rx * 1.05, top + 48], [cx + s * rx * .25, top + 6]]) for s in (-1, 1)], ("green",))
            else:
                out += art.to_points(strokes, art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    if k == 3:                                                       # in its jaws
        up = [[-320, 300], [-240, 180], [-160, 270], [-80, 180], [0, 270], [80, 180], [160, 270], [240, 180], [320, 300]]
        extra += put([(0, up), (1, [[x, -y] for x, y in up])], ("green", "white"))
    return m.shape_fit(out, max(30, room - len(extra))) + extra, {11: (120, 130, 125, 120, 60, 40)[k]}, TITLE_WAYS[k]


def horned_knot(budget: int) -> list[list[int]]:
    """The A-Knot, white and upright, with the monster's horns growing out of its sides."""
    knot = brand.knot("white", size=290, y=-50, budget=budget - 6)
    top, foot, half = max(p[1] for p in knot), min(p[1] for p in knot), max(abs(p[0]) for p in knot)
    side = lambda down: (half * down, top - (top - foot) * down)     # a point on the right side, so far down from the tip
    (ax, ay), (bx, by) = side(.3), side(.6)
    return knot + put([(0, [[s * ax, ay], [s * (half + 70), top + 60], [s * bx, by]]) for s in (-1, 1)], ("green",))


def torchlight(k: int = 0, colors=("white", "cyan")) -> list[list[int]]:
    """Somebody's torch: a cone of light from a bottom corner, and the ring where it hits the wall."""
    s = (-1, 1)[k % 2]
    return m.segs([((-s * 320, -320), (s * 60, 250)), ((-s * 320, -320), (s * 290, 40))], colors[0]) + put([(0, _arc(s * 176, 146, 128, 128, 90, 450, 8))], (colors[1],))


# --- this song's own beams (they take the same arguments as the kit's) ------------------------------------------------

def fur(a, b, k=0):
    """A ball of fur: saw-toothed and wavy rings shaking, bristling on the beat."""
    pics = (m.SAW_RING, m.WAVY_RING, m.SAW_RING, m.IRIS)
    return [m.spec(pics[(i // 2 + k) % 4], "arcs", color=(a, b)[i % 4 == 3], size=(0, 46)[i % 2], rotate=(215, 235)[i % 2], zoom=205, hmove=(0, 200)[k % 2]) for i in range(8)]


def looming(a, b, k=0):
    """A shadow that grows with the bass: one shape, bigger on every step, then again."""
    pic, group = ((m.OCTAGON, "lines"), (m.STAR8, "lines"), (m.SAW_RING, "arcs"), (m.WEDGES, "lines"))[k % 4]
    return [m.spec(pic, group, color=b if i == 7 else a, size=(200, 160, 110, 60, 150, 90, 40, 0)[i], rotate=(170, 215)[i // 4], zoom=(0, 210)[i % 2], vmove=(0, 205)[k % 2]) for i in range(8)]


def rake(a, b, k=0):
    """Claws raked across the wall: slanted beams thrown sideways, one way and back."""
    return [m.spec((m.BARS, m.DIAG, m.BARS, m.ZIGZAG)[(i + k) % 4], color=(a, b)[i % 4 == 0], rotate=((52, 48, 44, 40), (12, 16, 20, 24))[i // 4][i % 4], hmove=(235, 245)[i % 2], zoom=190) for i in range(8)]


def jaws(a, b, k=0):
    """Jaws: two rows of teeth snapping shut on the eighths."""
    return [m.spec((m.ZIGZAG, m.HOURGLASS, m.ZIGZAG, m.X)[i % 4], color=(a, b)[i % 2], size=(0, 90)[i % 2], hflip=(190, 0)[i % 2], rotate=(64, 32)[(i // 4 + k) % 2], vmove=(0, 220)[i % 2], zoom=(0, 215)[i % 2]) for i in range(8)]


def scurry(a, b, k=0):
    """Something runs along the skirting board."""
    return [m.spec((m.STAIRS, m.DASH, m.VEE, m.DASH)[(i + k) % 4], color=(a, b)[i % 2], size=(60, 100)[i % 2], hmove=(240, 250)[i % 2], vmove=(0, 200)[k % 2], rotate=(64, 56)[i % 2]) for i in range(8)]


OWN_BEAMS = {"fur": fur, "looming": looming, "rake": rake, "jaws": jaws, "scurry": scurry}


# --- the score --------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. A look with no room for it is left out and noted in `missed` (a test keeps that empty)."""

    def __init__(self, rows: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed = rows, []

    def room(self, at: float) -> int:
        return super().room(at - 0.06)                 # keep a tenth of a second of slack on every send

    def pic(self, n: float, beat: float, label: str, points: list, move: dict | None = None, row: int | None = None, text: str | None = None, least: float = 0.8, **tags) -> show.Cue | None:
        """A picture whole on bar n + beat, thinned to the room there is. row: the line of the page it belongs to."""
        at, move = bar(n, beat), dict(move or {11: 1})
        if text is None and set(move) == {11}:       # words sway only as far as they still read
            move[11] = max(move[11], next(w for first, w in reversed(SWAY_FROM) if n >= first))
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)} beat {beat}: {label} ({len(points)} points, room for {room})")
                return None
            points = m.shape_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, role=None if row is None else f"line {row}", row=row, **tags)

    def icon(self, n: float, beat: float, name: str, k: int = 0, row: int | None = None, note: str = "", size: float = 290, colors: tuple = NIGHT, move: dict | None = None, extra: list | None = None,
             stage: int | None = None, **how) -> show.Cue | None:
        return self.pic(n, beat, note or icons.ICONS[name].note, P(name, k, colors, size, **how) + (extra or []), move, row, look=f"icon:{name}", stage=stage)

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

    def beam(self, n: float, beat: float, name: str, a: str = "green", b: str = "white", k: int = 0, beats: float = 2, wrap: str | None = None, steps: int = 8) -> show.Cue | None:
        """A beam pattern (the kit's, or this song's OWN_BEAMS), its steps locked to `beats`."""
        from .. import library
        ca, cb = library.program_colors((a, b))
        if name in OWN_BEAMS:
            specs = OWN_BEAMS[name](ca, cb, k)
        else:
            fn = {**m.PATTERNS, "take_away": m.take_away}[name]
            specs = fn(k=k) if name == "burst" else fn(ca, k) if name in ("beam", "liquid", "spiral") else fn(ca, cb) if name == "take_away" else fn(ca, cb, k)
        if wrap in ("pump", "twist", "flip"):
            specs = m.busy(specs, wrap)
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
        points = m.hard_fit(step.points, self.room(bar(n, beat))) if name.startswith("logo:") else step.points
        kind = {"logo": "the A-Knot", "haze": "haze"}[name.split(":")[0]]
        return self.pic(n, beat, f"{kind}: {name.split(':')[1].replace('_', ' ')}", points, motion_, row, look=name)

    def hit(self, n: int, picture: int, group: str, color: int, label: str, **channels) -> None:
        """The dark, then one bright graphic exactly on the bar line (a list shows whole: a drawing would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"dark before bar {n}")
        self.specs(n, 0, label, [m.spec(picture, group, color=color, **channels)], look="hit")

    def title(self, n: int, k: int, colors: tuple, row: int) -> None:
        pts, move, how = the_title(k, colors, self.room(bar(n, GAP_BEAT + .05)))
        self.pic(n, GAP_BEAT + .05, f"THE TITLE as it is sung, {how}", pts, move, row, text=WORD, look=f"title {k}")

    def gap(self, n: int, label: str, points: list, move: dict, stage: int, row: int, dark: float = 1.7) -> None:
        """The word the voice leaves out: the room goes dark, and the wall answers."""
        self.dark(bar(n, dark), "the room goes dark, waiting for the word")
        self.pic(n, GAP_BEAT, f"INSTEAD OF THE WORD: {label}", points, move, row, look="gap", stage=stage)

    def worded(self, n: float, beat: float, key: str, label: str, picture, row: int, move: dict, **tags) -> None:
        """picture(small) -> points: whole size, or smaller with one of WORDS under it when the page has it."""
        said, pts = token(self.rows, key), picture(False)
        if said:
            small, word = picture(True), m.lettering(said, "Futural", "white", 130, y=-215, budget=70, width=300)
            over = len(small) + len(word) - self.room(bar(n, beat))
            if over > .12 * len(word):                 # a word thinned any more than this is only scratches
                self.missed.append(f"{where(bar(n))} beat {beat}: the word of line {row} ({over} points too many)")
                said = None
            else:
                pts, move = small + (m.shape_fit(word, len(word) - over) if over > 0 else word), {11: 90}
        self.pic(n, beat, label + (", with the line's word" if said else ""), pts, move, row, text=said, **tags)


def _bedroom(s: Score) -> None:
    """Bars 0-3: bats, a bed, nothing under it. Then something."""
    s.dark(-1.2, "dark")
    s.lib(0, 0, BUILTINS[0], ("purple", "white"), 4)
    s.icon(1, 2.2, "under_the_bed", 0, note="a bed at night, nothing under it")
    s.icon(2, .3, "under_the_bed", 1, note="THE EYES: two of them, not the same size, open under the bed", stage=1)
    s.icon(2, 2.0, "under_the_bed", 3, note="they blink", stage=1)
    s.icon(2, 3.4, "under_the_bed", 2, note="they look round", stage=1)
    s.pic(3, 1.2, "the eyes come closer", eyes_alone(118, .5), {11: 70}, look="eyes", stage=1)


def _verse_room(s: Score) -> None:
    """Bars 4-11: the things in the bedroom are not what they were. Violet, with green wherever the monster is."""
    v, w, g = "purple", "white", "green"
    s.hit(4, m.SAW_RING, "arcs", m.VIOLET, "DROP: a violet ball of fur, spinning, on the first drum", rotate=225, zoom=190)
    s.beam(4, 1.0, "fur", v, g, 0, 1.6)
    s.icon(4, 2.6, "dust_bunny", 0, 1, "a dust bunny, looking back at you", move={8: 165})
    s.icon(5, .9, "snooze", 2, 2, "somebody is snoring up there", 230, y=-90, move={11: 90, 10: 137})
    if 4 in HAZE_DROPS:
        s.lib(5, 2.3, "haze:triangle_corridor", (v, w), move={6: 160})
    else:
        s.beam(5, 2.5, "scurry", g, v, 0, 2)
    s.icon(6, 1.65, "wristwatch", 0, 3, "a watch, tipped one way", turn=18, move={8: 160})
    s.icon(6, 3.1, "wristwatch", 2, 3, "and tipped the other", turn=-18, move={8: 172})
    s.beam(7, .7, "rake", v, w, 0, 1.6)
    s.icon(7, 2.2, "plug_face", 1, 4, "a plug with the odd eyes, sparking", move={8: 150, 11: 170})
    s.icon(8, .2, "star_face", 0, 5, "a star, with the same eyes", colors=GLOW, move={6: 160})
    s.icon(8, 1.2, "star_face", 1, 5, "it turns to look", colors=GLOW, move={6: 215})
    s.worded(8, 3.2, "c", "a mirror, and the wrong face in it", lambda small: P("wrong_mirror", 1, size=215 if small else 300, y=100 if small else 0, steps=2 if small else 3), 6, {11: 90}, look="icon:wrong_mirror", stage=1)
    s.pic(9, 1.05, "two neat houses side by side, and something behind them", P("lit_house", 0, (v, w), 165, x=-165, y=-60) + P("lit_house", 1, (v, w), 165, x=165, y=-60) + put(odd_eyes(0, 200, 46, .3), NIGHT), {8: 140}, 7, look="icon:lit_house", stage=1)
    s.beam(9, 2.65, "gate_rush", v, w, 1, 1.6)
    s.lib(10, .25, "logo:knot_viewfinder", (w, g), move={8: 150})
    s.pic(10, 1.75, "a plane over the sea", P("airliner", 1, (w, v), 210, x=-130, y=110) + put([(0, [[-330, -190], [-270, -140], [-210, -190], [-150, -140], [-90, -190], [-30, -140], [30, -190], [90, -140]])], (v,)), {9: 138, 11: 60}, 8, look="icon:airliner")
    s.beam(10, 3.35, "ladder", v, g, 0, 2)
    s.pic(11, 1.65, "two faces, one smiling", P("mask", 0, (v, w), 190, x=-160) + P("mask", 1, (v, w), 190, x=160), {8: 145}, 9, look="icon:mask")
    s.icon(11, 3.35, "under_the_bed", 4, note="and a claw comes out from under the bed", stage=1)


def _verse_over(s: Score) -> None:
    """Bars 12-19: a hole; then it looks over the bed."""
    v, w, g = "purple", "white", "green"
    s.icon(12, 1.55, "paw_prints", 2, 10, "clawed footprints, going off into the dark", size=300)
    s.hit(13, m.WAVY_RING, "arcs", m.GREEN, "DROP: a green ring, bristling, as the beat falls back in", rotate=235, zoom=200)
    s.icon(13, 1.5, "over_the_bed", 1, note="IT LOOKS OVER THE BED", size=315, stage=2, move={11: 190})
    s.pic(13, 2.95, "a microphone in its claw", P("microphone", 1, (w, v), 200, y=70) + put([(0, [[-320, -300], [-90, -170], [-46, -120], [-20, -150], [10, -112], [30, -146], [62, -120], [60, -180], [-40, -250], [-200, -320]])], (g,)), {8: 170}, 11, look="icon:microphone")
    s.beam(14, .6, "looming", g, w, 0, 1.8)
    s.icon(14, 2.4, "claw_marks", 0, 12, "claw marks down the wall", size=310, move={11: 170})
    s.icon(14, 3.65, "claw_marks", 1, 12, "and three across", size=310, move={11: 200})
    s.icon(15, .95, "shield", 0, 13, "a shield goes up", move={8: 175})
    s.icon(15, 2.2, "heart_padlock", 1, 13, "and behind it a heart, locked", colors=("red", "white"), move={8: 175})
    s.beam(15, 3.8, "jaws", g, w, 0, 2)
    s.pic(16, 1.3, "the A-Knot, wearing the horns", horned_knot(min(72, s.room(bar(16, 1.3)))), {8: 160}, look="logo:horned")
    s.icon(16, 3.1, "boxed_eyes", 1, 14, "a parcel has landed, and something lifts the lid", stage=1, move={8: 150, 11: 180})
    s.icon(17, .55, "snapping_clapper", 0, 15, "a film clapperboard, wide open", move={11: 130})
    s.icon(17, 2.1, "snapping_clapper", 1, 15, "SNAP: it has teeth", size=310, move={8: 165, 11: 210})
    s.beam(17, 3.65, "pinwheel", v, g, 0, 2)
    s.icon(18, .7, "thumbs_up", 0, 16, "a thumb up, and it is green", colors=(g, w), move={11: 180})
    s.icon(18, 1.95, "handbag", 1, 16, "a very good bag", colors=GLOW, move={8: 180})
    s.icon(18, 3.15, "cash", 1, 16, "what it cost", colors=("yellow", w), move={6: 170})
    s.beam(19, .75, "rake", g, w, 1, 1.4)
    s.pic(19, 2.2, "a wide hat, and under it the eyes", P("ten_gallon", 0, (v, w), 260, y=70) + put(odd_eyes(0, -90, 66, 0), NIGHT), {8: 160}, 17, look="icon:ten_gallon", stage=1)
    s.beam(19, 3.75, "sweep", g, v, 0, 1.6)


def _longer(s: Score, n: int, key: str, name: str, note: str, row: int) -> None:
    """The hook's first line over the hole: one drawing that keeps growing as it arrives, while the line is sung."""
    s.worded(n, 1.95, key, note, lambda small: P(name, 2, size=(205 if name == "long_tongue" else 318) if small else 318, y=(110 if name == "long_tongue" else 60) if small else 0, steps=2 if small else 3), row, {11: 60}, look=f"icon:{name}")


def _hook_one(s: Score) -> None:
    """Bars 20-27: it grows an arm, stands up, brings its friends, grows legs, lifts the bed."""
    v, w, g = "purple", "white", "green"
    _longer(s, 20, "a", "reaching_arm", "an arm comes out of the dark, and keeps coming, after a coin", 18)
    s.hit(21, m.STAR12, "lines", m.GREEN, "DROP: twelve green spikes, spinning", rotate=220, zoom=190)
    s.pic(21, 2.1, "there are three of them, arms up", P("mini_monster", 3, size=200, y=40) + P("mini_monster", 0, ("purple", "green", "white"), 135, x=-215, y=-130) + P("mini_monster", 1, ("purple", "green", "white"), 135, x=215, y=-130), {8: 175, 11: 160}, 19, look="three")
    s.beam(21, 3.7, "fur", g, w, 0, 1.8)
    s.icon(22, 1.6, "tower_blocks", 1, 20, "the town at night, some windows lit", move={9: 138, 11: 60}, size=230, x=-100)
    s.title(22, 0, ("white", "purple"), 20)
    s.beam(23, .65, "looming", v, w, 1, 1)
    s.gap(23, "IT STANDS UP, arms in the air, roaring", P("fur_monster", 1, size=315), {11: 215}, 3, 21, dark=1.65)
    s.icon(24, 1.05, "long_legs", 0, 22, "the monster, on short legs", size=300)
    s.icon(24, 2.1, "long_legs", 1, 22, "on tall legs", size=300)
    s.icon(24, 3.15, "long_legs", 2, 22, "and taller still", size=300)
    s.beam(25, .65, "star_strobe", g, w, 1, 1.6)
    s.icon(25, 2.2, "bed_lifter", 0, 23, "it lifts the whole bed over its head", size=310, move={8: 170, 11: 120})
    s.beam(25, 3.8, "jaws", g, v, 1, 1.8)
    s.icon(26, 1.6, "half_and_half", 0, 24, "half a man, half the monster", size=310, move={8: 170})
    s.title(26, 1, ("green", "white", "purple"), 24)
    s.beam(27, .65, "take_away", v, w, 0, 2)
    s.gap(27, "only the eyes, in the dark", put(odd_eyes(0, 0, 105, 0), NIGHT), {11: 90}, 1, 25, dark=1.85)


def _torch(s: Score) -> None:
    """Bars 28-35: light in the air and no pictures. Somebody is looking under the bed with a torch; twice it finds the eyes."""
    w, c, v, g = "white", "cyan", "purple", "green"
    H = lambda n, beat, name, colors, move=None, row=None: s.lib(n, beat, f"haze:{name}", colors, move=move, row=row)
    s.pic(28, .2, "THE TORCH: a cone of light from the corner", torchlight(0), {9: 165}, 26, look="haze:torch", least=.6)
    s.beam(28, 1.75, "sweep", w, c, 0, 2)
    H(28, 3.1, "beam_sweep", (w, c), None, 26)
    s.beam(29, .65, "fan_scan", w, v, 0, 2)
    H(29, 2.0, "searchlights", (w, c), None, 27)
    s.beam(29, 3.55, "beam", w, w, 0, 2)
    H(30, 1.05, "light_sheet_sweep", (w, v), None, 28)
    s.beam(30, 2.6, "rails", v, w, 0, 2)
    H(31, .2, "scanning_wall", (w, c), None, 29)
    s.beam(31, 1.75, "curtain", w, v, 0, 2)
    s.pic(31, 3.55, "found: the eyes, caught in the beam", put(odd_eyes(0, 40, 82, 0), NIGHT) + m.segs([((0, -320), (-200, 40)), ((0, -320), (170, 40))], w), {11: 130}, 29, look="haze:eyes", stage=1)
    s.beam(32, 1.1, "scurry", g, w, 1, 2)
    H(32, 2.6, "fan_swing", (w, v), None, 30)
    s.beam(33, .2, "twin", w, c, 1, 2)
    s.pic(33, 2.05, "the torch from the other corner", torchlight(1), {9: 175}, 31, look="haze:torch 2")
    s.beam(33, 3.6, "scissor", w, v, 0, 2)
    H(34, 1.1, "scissor_planes", (w, c), None, 32)
    s.beam(34, 2.65, "weave", v, w, 0, 2)
    H(35, .2, "corkscrew", (w, v), None, 33)
    s.beam(35, 1.75, "star_strobe", w, v, 0, 1.6)
    s.pic(35, 3.5, "found again: closer, and it is looking at you", put(odd_eyes(0, 60, 112, 0, down=1), NIGHT) + m.segs([((0, -320), (-250, 40)), ((0, -320), (220, 40))], w), {11: 150}, 33, look="haze:eyes 2", stage=1)


def _verse_shadow(s: Score) -> None:
    """Bars 36-43: the claw, then the shadow of the whole thing on the wall, and what it does with its evening."""
    v, w, g = "purple", "white", "green"
    s.icon(36, 1.5, "big_claw", 0, 34, "a claw comes down from above", size=318)
    s.hit(37, m.WEDGES, "lines", m.VIOLET, "DROP: violet blades, spinning", rotate=228, zoom=195)
    s.pic(37, 1.5, "ITS SHADOW FILLS THE WALL, a small green pair of eyes in it", put([(1, BODY), *[(1, x) for _, x in _claw_arm(-1, True) + _claw_arm(1, True)]], NIGHT, size=330) + put(odd_eyes(0, 95, 62), NIGHT), {8: 150, 11: 215}, 35, look="shadow", stage=4)
    s.beam(37, 2.95, "looming", v, g, 3, 1.4, steps=4)
    s.icon(38, 0, "star_face", 1, 36, "a star is born, with those eyes", colors=GLOW, size=310, move={6: 200})
    s.icon(38, 1.4, "pot_of_gold", 1, 37, "a pot of gold, coins in the air", colors=("purple", "yellow"), size=300, move={8: 170})
    s.beam(38, 2.95, "tunnel", v, w, 0, 2)
    s.icon(39, 1.15, "constellation", 0, 38, "a ceiling full of stars", size=320, colors=(w, v), move={6: 150})
    s.pic(39, 2.85, "and a car under them", P("exposure_coupe", 0, (v, w), 230, x=-105, y=-110) + P("constellation", 0, (w, v), 180, x=-105, y=150)[:32], {9: 138, 11: 60}, 38, look="icon:exposure_coupe")
    s.lib(40, .7, "logo:knot_halo", (w, g), move={8: 165})
    if 37 in HAZE_DROPS:
        s.lib(40, 1.8, "haze:three_planes", (v, w))
    s.icon(40, 3.1, "ghost_driver", 1, 39, "a ghost at the wheel, waving", size=230, x=-105, move={9: 138, 11: 60})
    s.icon(41, .95, "tower_blocks", 0, 40, "blocks of flats", move={8: 160})
    s.worded(41, 3.0, "d", "a crooked house, and its windows are looking at you", lambda small: P("crooked_house", 1, size=215 if small else 310, y=105 if small else 0, steps=2 if small else 3), 40, {11: 170}, look="icon:crooked_house", stage=1)
    s.lib(42, .75, BUILTINS[42], (g, w), 4)
    s.icon(43, 3.05, "tower_climber", 1, 42, "a tower, and who is on top of it", size=315, move={11: 190})


def _hook_two(s: Score) -> None:
    """Bars 44-51, the peak: the monsters' ball, in every colour there is. Then the lamp goes on."""
    R = lambda name, k, size=310, **how: P(name, k, SIX, size, each=True, **how)
    _longer(s, 44, "e", "long_tongue", "it puts its tongue out, and it keeps on coming", 43)
    s.hit(45, m.PETALS, "arcs", m.OWN, "THE MONSTERS' BALL: every colour at once, on the bar line", rotate=238, zoom=220, flow=225)
    s.beam(45, 1.0, "pinwheel", "red", "green", 0, 1.6, "rainbow")
    s.pic(45, 2.6, "all of them, no two the same colour, arms up", [p for k, (x, y, z, body, face) in enumerate(((0, 60, 215, "red", "yellow"), (-205, -110, 165, "green", "purple"), (205, -110, 165, "cyan", "blue")))
                                                                       for p in put(mini_monster((3, 0, 1)[k]), (body, "white", face), x, y, z)], {8: 195, 11: 160}, 44, look="three rainbow")
    s.beam(46, .1, "fur", "red", "green", 0, 1.3, "rainbow")
    s.pic(46, 1.6, "half a man, half the monster, every line another colour", R("half_and_half", 1), {8: 205}, 45, look="icon:half_and_half")
    s.title(46, 2, SIX, 45)
    s.beam(47, .65, "burst", k=0, beats=1)
    s.gap(47, "A FACE AS BIG AS THE WALL, every tooth of it", giant_face(("green", "yellow", "white", "red", "purple", "cyan"), each=True), {8: 150, 11: 235}, 5, 46, dark=1.5)
    s.beam(48, .65, "star_chase", "red", "green", 0, 1.4, "rainbow")
    s.icon(48, 2.1, "long_neck", 1, 47, "its neck is growing", colors=("green", "yellow", "red"), size=318, move={10: 150, 11: 120})
    s.icon(48, 3.15, "long_neck", 2, 47, "and it has not finished", colors=("purple", "yellow", "cyan"), size=318, move={8: 170, 11: 120})
    s.beam(49, .75, "looming", "red", "green", 2, 1.4, "rainbow")
    s.lib(49, 2.1, "logo:knot_rainbow", SIX, move={8: 205}, row=48)
    s.beam(49, 3.65, "rake", "red", "green", 0, 1.7, "rainbow")
    s.pic(50, 1.35, "it dances", R("fur_monster", 2, 318), {8: 185, 11: 160}, 49, look="icon:fur_monster")
    s.title(50, 3, ("yellow", "red", "cyan", "blue", "purple"), 49)
    s.beam(51, .65, "take_away", "purple", "white", 0, 2)
    s.gap(51, "THE LAMP GOES ON. It is this big. That was its shadow", P("lamp_and_shadow", 0, size=318), {11: 50}, 0, 50, dark=1.5)


def _bedtime(s: Score) -> None:
    """Bars 52-55: the beat once more for the little one, the name, and off to bed."""
    v, w, g = "purple", "white", "green"
    for k, (beat, pose) in enumerate(((.05, 0), (1.1, 1), (2.15, 2), (3.2, 3))):
        s.icon(52, beat, "mini_monster", pose, note=("the little one dances: an arm up", "the other arm", "a crouch", "and a jump")[k], size=(230, 230, 230, 270)[k], move={11: (120, 120, 150, 190)[k]}, stage=0)
    s.pic(53, 1.1, "Credit: the artist (Futural), the eyes looking up at the name", m.lettering("NINES", "Futural", "white", 210, y=70, budget=60, width=310) + put(odd_eyes(0, -190, 56, 0, down=-1), NIGHT) + m.sheets((-300,), v), {11: 80}, text="NINES", look="credit")
    s.icon(54, 1.2, "tucked_in", 1, note="the monster in the bed, asleep", size=305, move={11: 60}, stage=0)
    for beat, k in ((3.1, 4), (5.0, 5)):
        pts, move, how = the_title(k, ("purple", "white"), 90)
        s.pic(54, beat, f"the title, {how}", pts, move, text=WORD, look=f"title {k}")
    s.dark(bar(55, 2.4), "end")


SCORE = (_bedroom, _verse_room, _verse_over, _hook_one, _torch, _verse_shadow, _hook_two, _bedtime)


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
