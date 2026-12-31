"""Side Effect, Raghd: a chemistry set of moods, and a small glass flask who likes what it does to her.

    .venv/bin/python -m shows.tracks.side_effect             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.side_effect --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.side_effect --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.side_effect --sheet out.png    every frame of the show, drawn straight from the cues

WHAT WAS MEASURED, on this file (music/side-effect.mp3, 126.855 s decoded, the row's own length)
  Tempo    155.00 BPM. Combs over the clap and the hats both peak at 77.50, its half; the kick's own comb says 116.25, because the kick plays
           a dotted figure. Folded over the bar, every edge stays in one place from bar 8 to bar 71, so it is one tempo throughout.
  Bar one  0.010 s: the clap's edge is 9-10 ms after the grid in all four sections with drums, so bar n starts at 0.010 + 1.5484 n. Bars are
           short here (a bar and a half of most songs' beats): a sung line is about one bar in the verses, two in the hook.
  Drums    One bar, looped from 8 to 71: kicks on beats 0, 1.5 and 2.5, claps on 1 and 3, open hats on every half beat between. That is
           KICKS, CLAPS and HATS, and the lists here change on those hits.
  Sections Bass and drums enter on bar 8 (a gap of a tenth of a second just before it) and stop on bar 72, each to the tick. The hats lift at 16, 40
           and 48; the kick loses its weight in 38-39. The three hooks (16, 40, 48) are the same recording: 0.92-0.95 alike, at no offset.
  Intro    The same four bars of soft chords twice, a filter opening the whole way. Notes on 0:2.9, 1:0, 1:1, 1:2, 1:3, 2:1.2, 2:2, 2:3, 3:0, 3:1.9.
  End      Bar 72 is empty but for the last breath of the voice. From 73 the chords come back alone, with a clap in a big room on beat 2 of 73,
           74, 75, 77, 78 and 79. The last sound is at 80:2.5.
  Voice    Drums and chords taken away by nearest-neighbour filtering, then attacks read against the .lrc. In the hook the title's first word is
           on beat 1.0-1.1 of bars 16, 18, 22 (and 40, 42, 46, 48, 50, 54); in the last part on 61:1.1 and 69:1.1. The .lrc is up to half a second
           off in hooks two and three. Good to a quarter of a beat in the hooks, to about half a beat inside a verse line.

  bars     what is heard                      what is seen
  0-7      chords, a filter opening           HAZE ONLY. A burner is lit: one beam, then more with every note, until it roars. RISER
  8-15     verse 1                            DROP. White glass and green: the flask gets dressed, looks in the mirror, gets post, puts her shades on
  16-23    hook 1                             DROP. Green: the warning label dances; six atoms close a ring; something shines inside her; a haze fan
  24-39    verse 2                            Violet takes over: sugar, a full diary, night and day, a harbour, a brain, a crown; a grub, a cocoon, a moth;
                                              the odd one out, a snake in a new skin (built-in), ice, the last drop, two faces
  40-47    hook 2                             DROP. Green and violet: she starts to bubble. RISER
  48-55    hook 3, the loudest bars           PEAK, THE ONLY RAINBOW. She boils over and takes off; the molecule dances. RISER
  56-71    the chant                          DROP. All three colours: she struts, is on an old wall, steps into the spotlight, has a birthday, is
                                              seen when she was very small; a crystal (built-in)
  72       a breath                           dark
  73-80    chords alone, a clap in a hall     DROP, small. Violet and white: a flash on each clap, the credits, the flask asleep

THE LEAD is the flask: a conical one with a face. How full she is, is how sure she is of herself: a puddle in verse 1, foaming over at the peak.
THE MOTIF is the molecule: a ring of six at hook 1, two rings at hook 2, and at the peak it has a head, arms and legs, and dances.
A TITLE THAT KEEPS COMING BACK: `the_title(k)`: a warning label, printed a new way each time. It always stands in two lines.
COLOUR: white is glass, green is the potion, violet is what it does. Never more than those three but for PEAK to CALM.
TYPE: Futural, narrow and tall like the print on a label. Its frames only ever bend: a word that turns reads backwards.
WORDS: the page is optional, read at runtime; WORDS lets a few plain words through by digest. Pictures and times are the same without it.
The refrain's rude word is never printed or hinted at. Nothing here is a medicine: it is all glassware. No size pulse anywhere.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene

from .. import icons, motion as m
from ..lyrics import Slot

TITLE = "Side Effect"
ARTIST = "Raghd"
AUDIO = "music/side-effect.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "side-effect-lyrics.txt"
DURATION = 126.855

BPM = 155.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.010
END = 81                                      # the last sound has gone by this bar line
GAP = 0.406                                   # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.8                                # at least this long in the dark before a drop: two beats
G = m.Grid(BPM)

SECTIONS = ((0, "burner: haze"), (8, "verse 1: glass"), (16, "hook 1"), (24, "verse 2: the change"), (40, "hook 2"), (48, "hook 3: RAINBOW"), (56, "the chant"), (72, "a breath"), (73, "cooling down"))
DROPS = (8, 16, 40, 48, 56, 73)
PEAK, CALM = 48, 56                           # the rainbow starts on one of these bar lines and is over by the other
_seeded = random.Random("side-effect")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {(35, 1.6): "prog:animation_a:41", (64, 0.9): "prog:animation_b:11"}      # a snake, new skin / a green crystal
HALL_CLAPS = ((73, 2), (74, 2), (75, 2), (77, 2), (78, 2), (79, 2))
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

GLASS, BREW, CHANGE = ("white", "green", "purple"), ("green", "white", "purple"), ("purple", "white", "green")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  hook 2' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((7, 2.5), (8, 2.9), (9, 2.5), (9, 3.8), (10, 3.1), (11, 3.1), (12, 2.9), (13, 2.6), (14, 3.1),
          (15, 3.0), (17, 3.2), (19, 3.1), (21, 3.5),
          (24, 0.8), (24, 1.4), (24, 3.5), (25, 3.1), (26, 3.1), (27, 3.5), (28, 3.9), (29, 3.1), (30, 3.1), (32, 0.3), (33, 1.0), (34, 0.3), (35, 0.6),
          (36, 0.3), (37, 0.3), (38, 0.0), (39, 0.9),
          (39, 3.0), (41, 3.2), (43, 3.1), (45, 3.5),
          (47, 3.1), (49, 3.2), (51, 3.1), (53, 3.5),
          (56, 3.1), (57, 3.5), (58, 3.3), (59, 3.1), (60, 3.1), (62, 1.2), (64, 1.1), (65, 2.7), (66, 3.1), (67, 2.0), (68, 3.5), (70, 3.1))
TITLE_BEAT = 1.1                              # the title's first word, in every bar where it is sung

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {7: (-1, "d14a58bae804"), 14: (-1, "cc767fb1c6ef")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    lines = [t for t in (row.strip() for row in (lyrics_source() if lyrics is None else lyrics).splitlines()) if t and not t.startswith("[")]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words themselves are never printed: `words` only says which places use one."""
    table, notes = slots(lyrics)
    used = set(WORDS) if words else set()
    rows = [f"  {s.role:8} {int(s.bar // 1):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if i in used else ''}" for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the glass, 1 what is in it, 2 a third colour -----------

_arc, _all = icons.arc, icons.arrange


def _o(x: float, y: float, r: float, n: int = 6, a: float = 90) -> list:
    return _arc(x, y, r, r, a, a + 360, n)


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _star(x: float, y: float, r: float, inner: float = 0.45, turn: float = 90) -> list:
    return [[x + (r if i % 2 == 0 else r * inner) * math.cos(math.radians(turn + 36 * i)), y + (r if i % 2 == 0 else r * inner) * math.sin(math.radians(turn + 36 * i))] for i in range(11)]


def _twinkle(x: float, y: float, r: float = 13) -> list:
    return [(2, [[x, y - r], [x, y + r]]), (2, [[x - r, y], [x + r, y]])]


def _crown(x: float, y: float, w: float = 26, h: float = 26) -> list:
    return [[x - w, y], [x - w - 4, y + h], [x - w / 2, y + h * 0.45], [x, y + h * 1.15], [x + w / 2, y + h * 0.45], [x + w + 4, y + h], [x + w, y], [x - w, y]]


ARMS = {"down": ((36, -20), (56, -36)), "hips": ((34, -14), (64, -16), (47, -38)), "up": ((26, 4), (56, 22), (60, 52)), "out": ((32, -8), (74, 2))}


def _flask(eyes: str = "dot", mouth: str = "smile", level: float = -46, arms: tuple = (), step: int = 0, legs: bool = True) -> list:
    """The lead: a conical flask with a face. level: how high the potion stands (-50 to 34, or 60 in the neck)."""
    out = [(0, [[-12, 84], [-12, 34], [-54, -50], [-46, -62], [46, -62], [54, -50], [12, 34], [12, 84]]), (0, [[-21, 86], [21, 86]])]
    w = (12 if level > 34 else 12 + (34 - level) / 2) - 2
    out.append((1, [[-w, level], [-w / 3, level + 5], [w / 3, level - 5], [w, level]]))
    for s in (-1, 1):
        x = s * 15
        out.append((0, {"dot": [[x, -8], [x, -18]], "wide": _o(x, -12, 8, 5), "shut": _arc(x, -10, 8, 6, 200, 340, 2), "up": [[x + 3, -2], [x + 3, -12]], "flat": [[x - 7, -12], [x + 7, -12]],
                        "wink": [[x, -8], [x, -18]] if s < 0 else [[x - 8, -12], [x + 8, -12]]}[eyes]))
    out.append((2, {"smile": _arc(0, -24, 15, 12, 200, 340, 4), "grin": _arc(0, -26, 18, 14, 180, 360, 4) + [[-18, -26]], "flat": [[-9, -34], [9, -34]], "sad": _arc(0, -42, 14, 10, 30, 150, 3), "o": _o(0, -34, 6, 5)}[mouth]))
    if legs:
        a, b = ((0, 0), (10, -4), (-4, 10))[step % 3]
        out += [(0, [[-18, -62], [-20 - a, -88 + abs(a) / 2], [-34 - a, -88 + abs(a) / 2]]), (0, [[18, -62], [20 + b, -88 + abs(b) / 2], [34 + b, -88 + abs(b) / 2]])]
    for s, how in zip((-1, 1), arms):
        out.append((0, [[s * x, y] for x, y in ARMS[how]]))
    return out


def _baggy(k: int = 0) -> list:
    """The flask in trousers three sizes too big, holding them up; the legs swing."""
    k %= 2
    d = (8, -8)[k]
    top = _all(_flask("wink", "smile", 4, ("hips", "hips"), 0, False), scale=0.86, dy=22)
    trousers = [(1, [[-50, -18], [50, -18], [70 + d, -96], [16 + d, -96], [2, -48], [-16 + d, -96], [-70 + d, -96], [-50, -18]]), (2, [[-46, -28], [46, -28]]), (2, [[-6, -28], [-12, -46]]), (2, [[6, -28], [14, -44]])]
    return [p for i, p in enumerate(top) if i != 2] + trousers


def _trainers(k: int = 0) -> list:
    """A wide grin over a shoe, the same stripes on both; then the shine on both."""
    k %= 2
    out = [(2, [[-66, 74], [66, 74], [50, 38], [20, 22], [-20, 22], [-50, 38], [-66, 74]]), (0, [[-58, 52], [58, 52]]), *[(0, [[x, 74], [x * 0.8, 26 + abs(x) * 0.2]]) for x in (-32, 0, 32)],
           (0, [[-74, -58], [-70, -22], [-76, 4], [-58, -2], [-34, 8], [-20, -8], [18, -26], [62, -32], [84, -44], [86, -58], [-74, -58]]), (1, [[-78, -58], [-76, -74], [82, -74], [92, -58]]),
           *[(1, [[x, -8 - (x + 20) * 0.45 + 8], [x - 8, -24 - (x + 20) * 0.3]]) for x in (-14, 2, 18)], (1, [[-58, -46], [-38, -30], [-20, -46]])]
    for x, y in (((84, 86), (-92, 14)) if k else ((-86, 88), (92, 6))):
        out += _twinkle(x, y)
    return out


def _pondering(k: int = 0) -> list:
    """The flask looking up at a cloud of thought: a question in it, then two."""
    k %= 2
    cloud = [[2, 50], [-6, 70], [12, 90], [36, 84], [56, 98], [82, 88], [96, 68], [84, 46], [60, 40], [34, 44], [2, 50]]
    ask = [[36, 74], [42, 82], [54, 80], [54, 70], [46, 64], [46, 58]]
    return _all(_flask("up", "flat", -46, ("down", "down"), k), scale=0.74, dx=-46, dy=-24) + [(2, cloud), (1, ask), (1, [[46, 53], [46, 50]]), (2, _o(-8, 38, 6, 5)), (2, _o(-20, 22, 4, 4))] + ([(1, _ray(48, 68, d, 58, 72)) for d in (330, 20)] if k else [])


def _vanity(k: int = 0) -> list:
    """The flask at a standing mirror, and the flask in it, who looks better."""
    k %= 2
    out = [(2, _arc(44, 14, 46, 70, 0, 360, 8)), (2, [[44, -56], [44, -84]]), (2, [[16, -92], [44, -84], [72, -92]])]
    out += _all([p for i, p in enumerate(_flask("dot", "o", -46, ("up",), 0, k == 0)) if i != 1], scale=0.56, dx=-62, dy=-38)
    other = _flask(("dot", "wink")[k], "smile", 20, (), 0, False)
    return out + _all(other, scale=0.5, dx=44, dy=4) + ([(1, _crown(44, 50, 12, 14))] if k else [])


def _scales(k: int = 0) -> list:
    """Two flasks on a balance: 0 still swinging, 1 dead level."""
    d = (16, 0)[k % 2]
    out = [(2, [[0, 78], [0, -84]]), (2, [[-34, -92], [0, -84], [34, -92]]), (2, [[-66, 60 - d], [0, 66], [66, 60 + d]]), (2, _o(0, 84, 7, 5))]
    for s in (-1, 1):
        y = 60 + s * d
        out += [(2, [[s * 66 - 28, y - 86], [s * 66, y], [s * 66 + 28, y - 86], [s * 66 - 28, y - 86]])]
        out += _all([p for i, p in enumerate(_flask("dot", "smile", -46, (), 0, False)) if i != 1], scale=0.36, dx=s * 66, dy=y - 62)
    return out


def _fan_post(k: int = 0) -> list:
    """An opened envelope, a letter with a star on it sliding out; then right out, hearts with it."""
    y = (0, 22)[k % 2]
    heart = lambda x, h, s: [[x, h - 9 * s], [x - 10 * s, h + 2 * s], [x - 5 * s, h + 9 * s], [x, h + 4 * s], [x + 5 * s, h + 9 * s], [x + 10 * s, h + 2 * s], [x, h - 9 * s]]      # noqa: E731
    out = [(0, [[-82, 0], [-82, -84], [82, -84], [82, 0], [0, -48], [-82, 0]]), (0, [[-82, -84], [-24, -34]]), (0, [[82, -84], [24, -34]]), (2, [[-58, -14], [-58, 58 + y], [58, 58 + y], [58, -14]]),
           (1, _star(0, 26 + y, 24)), (2, [[-42, -2 + y / 2], [42, -2 + y / 2]])]
    return out + ([(1, heart(-84, 58, 1.3)), (1, heart(84, 70, 1.3))] if k % 2 else [(1, heart(82, 44, 1.2))])


def _cool(k: int = 0) -> list:
    """The flask in dark glasses, hands on hips, feeling well; the other foot, and a shine, on the second step."""
    k %= 2
    out = [p for i, p in enumerate(_flask("dot", "smile", 12, ("hips", "hips"), 1 + k)) if i not in (3, 4)]
    out += [(2, [[-32, -2], [32, -2]])] + [(2, [[s * 28, -2], [s * 25, -17], [s * 10, -19], [s * 4, -2]]) for s in (-1, 1)]
    return out + _twinkle((-70, 72)[k], 50) + [(1, _o(x, y, 5, 5)) for x, y in ((-4, 100), (10, 114))]


def _lens(k: int = 0) -> list:
    """A magnifying glass over a scatter of specks, looking for the one with a smile; and there it is."""
    x, y = ((-14, 8), (10, 14))[k % 2]
    out = [(0, _arc(x, y, 52, 52, 0, 360, 14)), (0, [[x + 36, y - 38], [x + 78, y - 82], [x + 88, y - 72], [x + 44, y - 28]]), *[(1, _o(a, b, 5, 4)) for a, b in ((-86, 70), (-90, -40), (84, 78), (-40, -86), (6, 92))]]
    if k % 2:
        return out + [(2, _o(x, y, 24, 9)), (2, [[x - 8, y + 9], [x - 8, y + 2]]), (2, [[x + 8, y + 9], [x + 8, y + 2]]), (2, _arc(x, y - 3, 11, 8, 200, 340, 3))]
    return out + [(1, _o(x - 14, y + 12, 9, 6)), (1, _o(x + 20, y - 16, 9, 6)), (2, _arc(x, y, 40, 40, 110, 160, 3))]


def _within(k: int = 0) -> list:
    """What was in her all along: a star inside the flask, small; then filling her, shining through the glass."""
    k %= 2
    out = [(0, [[-12, 84], [-12, 34], [-62, -64], [-52, -78], [52, -78], [62, -64], [12, 34], [12, 84]]), (0, [[-21, 86], [21, 86]]), (1, _star(0, -34, (22, 38)[k]))]
    return out + ([(1, _ray(0, -30, d, 74, 100)) for d in (8, 40, 140, 172)] + [(2, [[-10, -28], [-10, -36]]), (2, [[10, -28], [10, -36]]), (2, _arc(0, -40, 11, 8, 200, 340, 3))] if k
                  else [(2, _ray(0, -34, d, 30, 42)) for d in (0, 60, 120, 180)])


def _sugar(k: int = 0) -> list:
    """Three sugar lumps in a pile, the top one with a face; then she winks and it sparkles."""
    k %= 2

    def lump(x, y, s):
        return [(0, [[x - 30 * s, y + 12 * s], [x, y + 26 * s], [x + 30 * s, y + 12 * s], [x + 30 * s, y - 22 * s], [x, y - 38 * s], [x - 30 * s, y - 22 * s], [x - 30 * s, y + 12 * s], [x, y - 2 * s], [x + 30 * s, y + 12 * s]]), (0, [[x, y - 2 * s], [x, y - 38 * s]])]
    out = lump(-46, -38, 1.4) + lump(46, -38, 1.4)
    top = [(0, _rect(36, 32, 0, 50)), (2, [[-14, 60], [-14, 50]]), (2, [[14, 60], [14, 50]] if not k else [[6, 55], [22, 55]]), (2, _arc(0, 42, 14, 10, 200, 340, 4))]
    return out + top + _twinkle((-76, 78)[k], 60, 15) + [p for x, y in (((82, 26),) if not k else ((-80, 30),)) for p in _twinkle(x, y, 9)]


def _diary(k: int = 0) -> list:
    """A diary page with every day crossed off; then a star on the one day left."""
    k %= 2
    out = [(0, _rect(72, 72, 0, -10)), (0, [[-72, 34], [72, 34]]), *[(2, [[x, 50], [x, 80]]) for x in (-36, 36)]]
    cells = [(x, y) for y in (10, -26, -60) for x in (-44, 0, 44)]
    for i, (x, y) in enumerate(cells):
        if i == 4:
            out.append((1, _star(x, y, (15, 24)[k])))
        else:
            out += [(2, [[x - 10, y - 9], [x + 10, y + 9]])] + ([(2, [[x - 10, y + 9], [x + 10, y - 9]])] if i % 2 == k else [])
    return out


def _nightday(k: int = 0) -> list:
    """One round face: half of it a rough night, half an easy day; it turns over on the second step."""
    s = (1, -1)[k % 2]
    out = [(0, _arc(0, 0, 52, 52, 90, 270, 8)), (1, _arc(0, 0, 52, 52, -90, 90, 8)), (0, [[0, 66], [-10, 30], [8, 6], [-8, -24], [0, -66]]), (0, [[-34, 14], [-16, 10]]), (1, _arc(24, 10, 9, 8, 180, 0, 3)),
           (0, _arc(-24, -30, 11, 7, 30, 150, 2)), (1, _arc(22, -18, 14, 12, 200, 340, 3)), *[(1, _ray(0, 0, d, 66, 92)) for d in (-60, -30, 0, 30, 60)], *[(2, _star(x, y, 13)) for x, y in ((-82, 54), (-88, -36))]]
    return [(r, [[s * p[0], p[1]] for p in st]) for r, st in out]


def _harbour(k: int = 0) -> list:
    """Four tall gabled houses along a harbour, and a sailing boat going by."""
    k %= 2
    out = []
    for i, (x, h, kind) in enumerate(((-72, 34, 0), (-26, 52, 1), (20, 28, 0), (66, 46, 1))):
        roof = [[x - 21, h], [x, h + 32], [x + 21, h]] if kind else [[x - 21, h], [x - 12, h + 12], [x - 12, h + 22], [x + 12, h + 22], [x + 12, h + 12], [x + 21, h]]
        out += [((0, 2)[i % 2], [[x - 21, -38], *roof, [x + 21, -38]])] + [(1, [[x - 7, y], [x + 7, y]]) for y in (h - 14, h - 40)]
    b = (-44, 34)[k]
    out += [(0, [[-98, -38], [98, -38]]), (1, [[b - 26, -64], [b - 16, -80], [b + 18, -80], [b + 28, -64], [b - 26, -64], [b, -64], [b, -14], [b + 24, -56], [b, -56]])]
    return out + [(2, [[-96 + 32 * i, -94 + (7 if (i + k) % 2 else -3)] for i in range(7)])]


def _brain(k: int = 0) -> list:
    """A brain, and a pair of tweezers pulling one thread out of it."""
    k %= 2
    out = [(0, [[-60, -34], [-78, -14], [-74, 14], [-56, 36], [-26, 48], [8, 46], [36, 32], [50, 8], [44, -18], [20, -30], [12, -52], [-6, -50], [-8, -36], [-34, -44], [-60, -34]]),
           (2, [[-54, 6], [-36, 18], [-26, 2], [-10, 12]]), (2, [[-46, -18], [-28, -12], [-14, -24], [4, -14]]), (2, [[0, 34], [10, 18], [26, 14]])]
    x, y = ((40, 42), (62, 66))[k]
    out += [(0, [[x, y], [x + 18, y + 6], [x + 48, y + 40], [x + 8, y + 18], [x, y]])]
    return out + [(1, [[8, 28], [16, 40], [(28, 34)[k], 34], [x, y]]), (1, _o(x - 2, y - 2, 6, 5))] + ([(1, _ray(x, y, d, 14, 26)) for d in (180, 230, 280)] if k else [])


def _crowned(k: int = 0) -> list:
    """The flask in a crown, mouth shut, saying nothing: her speech bubble is blank, and then it is a full stop."""
    k %= 2
    me = _all(_flask("shut", "flat", 20, ("hips", "hips"), 0) + [(1, _crown(0, 92, 22, 24))], scale=0.78, dx=-30, dy=-20)
    bubble = [(2, [[34, 30], [30, 78], [92, 78], [96, 34], [58, 30], [36, 10], [44, 30], [34, 30]])]
    return me + bubble + ([(1, _o(62, 54, 6, 6))] if k else [(1, [[50, 54], [76, 54]])])


def _horseshoe(k: int = 0) -> list:
    """A magnet that has hold of a star and will not let go, whatever pulls."""
    k %= 2
    out = [(0, [[-46, 6], [-46, 46], *_arc(0, 46, 46, 46, 180, 0, 7)[1:-1], [46, 46], [46, 6], [20, 6], [20, 44], *_arc(0, 44, 20, 20, 0, 180, 4)[1:-1], [-20, 44], [-20, 6], [-46, 6]]), (2, [[-46, 24], [-20, 24]]), (2, [[20, 24], [46, 24]]),
           (1, _star(0, (-34, -28)[k], 30))]
    out += [(2, [[s * 60, 0], [s * 70, -14], [s * 58, -24], [s * 68, -38]]) for s in (-1, 1)]
    return out + ([(1, _ray(0, -34, d, 42, 62)) for d in (215, 250, 290, 325)] if k else [(1, [[s * 14, -70], [s * 14, -92]]) for s in (-1, 1)])


def _moth(k: int = 0) -> list:
    """The change: 0 a grub on a leaf, 1 a cocoon on a twig, eyes shut, 2 a moth with the flask for a body, 3 its wings up."""
    k %= 4
    if k == 0:
        out = [(1, [[-98, -44], [-40, -66], [40, -62], [98, -30], [40, -36], [-30, -42], [-98, -44]]), (1, [[-98, -44], [40, -50]])]
        out += [(0, _arc(x, y, 22, 22, 0, 360, 8)) for x, y in ((-58, -12), (-26, 2), (8, -4), (44, 18))]
        return out + [(2, [[38, 24], [38, 16]]), (2, [[52, 24], [52, 16]]), (2, _arc(45, 12, 9, 7, 200, 340, 3)), (2, [[38, 40], [30, 60]]), (2, [[52, 38], [62, 58]])]
    if k == 1:
        return [(1, [[-92, 78], [-20, 86], [92, 72]]), (1, [[-54, 82], [-70, 60], [-84, 62]]), (0, [[0, 84], [0, 62], [-24, 40], [-34, 0], [-24, -48], [0, -80], [24, -48], [34, 0], [24, 40], [0, 62]]),
                (2, [[-28, 30], [28, 18]]), (2, [[-34, -6], [33, -16]]), (2, [[-28, -36], [24, -48]]), (0, [[-17, 6], [-7, 6]]), (0, [[7, 6], [17, 6]])]
    up = (0, 14)[k - 2]
    out = _all(_flask("dot", "smile", 20, (), 0, False), scale=0.62, dy=-8)
    for s in (-1, 1):
        out += [(2, [[s * 10, 16], [s * 34, 66 + up], [s * 78, 82 + up], [s * 96, 50 + up], [s * 74, 12], [s * 22, -4]]), (2, [[s * 24, -20], [s * 70, -16], [s * 80, -54 + up], [s * 46, -72 + up], [s * 32, -42]]),
                (1, _o(s * 68, 50 + up, 11, 6)), (0, [[s * 5, 46], [s * 18, 74], [s * 28, 76]])]
    return out


def _odd(k: int = 0) -> list:
    """Three plain beakers in a row on the shelf, and one flask among them, dancing."""
    k %= 2
    out = [(2, [[-100, -50], [100, -50]])]
    for x in (-80, -34, 80):
        out += [(2, [[x - 20, 14], [x - 16, 6], [x - 16, -48], [x + 16, -48], [x + 16, 6], [x + 20, 14]]), (2, [[x - 16, -18], [x + 16, -18]])]
    return out + _all(_flask("dot", "grin", 24, ("up", "hips")[::(1, -1)[k]], 1 + k), scale=0.72, turn=(12, -12)[k], dx=24, dy=(20, 28)[k])


def _iced(k: int = 0) -> list:
    """The flask in a block of ice, not bothered; then a crack in it."""
    k %= 2
    out = [(2, [[-66, 56], [-66, -86], [44, -86], [44, 56], [-66, 56], [-40, 86], [72, 86], [44, 56]]), (2, [[72, 86], [72, -58], [44, -86]])]
    out += _all(_flask("flat", "flat", -20, (), 0, False), scale=0.72, dx=-11, dy=-22)
    return out + ([(1, [[-66, 30], [-46, 18], [-52, 0], [-36, -10]]), (1, [[44, -40], [28, -48], [32, -66]])] if k else [(1, [[-56, 40], [-56, 14]]), (1, [[-46, 44], [-46, 30]]), (1, [[58, -20], [58, -46]])])


def _drained(k: int = 0) -> list:
    """The flask tipped right over, one drop left; then the drop falls."""
    k %= 2
    out = _all([p for i, p in enumerate(_flask("shut", "sad", -46, (), 0, False)) if i != 2], scale=0.86, turn=122, dx=-14, dy=24)
    y = (-46, -70)[k]
    drop = [[-86, y + 22], [-96, y], [-86, y - 11], [-76, y], [-86, y + 22]]
    return out + [(1, drop), (2, _arc(-66, -92, 34, 6, 0, 360, 8))] + [(2, [[34, 84], [48, 96]]), (2, [[56, 62], [74, 68]])] + ([(1, _ray(-86, -86, d, 18, 34)) for d in (30, 90, 150)] if k else [])


def _twofaced(k: int = 0) -> list:
    """One flask, a line down the middle: half of her smiling, half not; and then the other way about."""
    s = (1, -1)[k % 2]
    half = [[12, 84], [12, 34], [62, -64], [52, -78], [0, -78]]
    out = [(1, [[s * x, y] for x, y in half]), (2, [[-s * x, y] for x, y in half]), (0, [[0, 92], [-6, 60], [6, 26], [-6, -6], [6, -40], [0, -78]]), (1, [[0, 86], [s * 22, 86]]), (2, [[0, 86], [-s * 22, 86]])]
    out += [(1, _arc(s * 24, -18, 10, 9, 180, 0, 4)), (1, [[s * 6, -54], [s * 18, -52], [s * 32, -38]]), (2, [[-s * 32, -10], [-s * 14, -20]]), (2, [[-s * 24, -22], [-s * 24, -30]]), (2, [[-s * 6, -48], [-s * 18, -50], [-s * 30, -62]])]
    return out + [(1, _ray(0, -20, d if s > 0 else 180 - d, 74, 94)) for d in (0, 28)] + [(2, [[-s * 78, 34], [-s * 66, 14], [-s * 82, 10], [-s * 70, -12]])]


def _foaming(k: int = 0) -> list:
    """The reaction: 0 bubbles, 1 foam over the top and down both sides, 2 the flask taking off on it."""
    k %= 3
    if k == 0:
        return _all(_flask("wide", "o", 30, ("out", "out"), 1), dy=-10, scale=0.92) + [(1, _o(x, y, r, 6)) for x, y, r in ((-4, 86, 8), (-20, 104, 9))] + [(1, _o(16, 100, 6, 4)), (1, _o(6, 12, 5, 4))]
    if k == 1:
        me = _all(_flask("dot", "grin", 60, ("up", "up"), 2), dy=-18, scale=0.86)
        return me + [(1, [[-14, 56], [-40, 46], [-46, 66], [-36, 82], [-22, 84], [-14, 100], [8, 102], [18, 88], [36, 86], [46, 66], [40, 46], [14, 56]])] + [(2, _o(x, y, r, 5)) for x, y, r in ((-70, 88, 8), (68, 94, 10))]
    me = _all(_flask("shut", "grin", 60, ("up", "up"), 0, False), dy=26, scale=0.8)
    return me + [(1, [[-34, -28], [-46, -58], [-26, -50], [-18, -84], [0, -56], [18, -84], [26, -50], [46, -58], [34, -28]]), (1, [[-10, -32], [0, -50], [10, -32]])] + [(2, [[x, y], [x, y - 26]]) for x, y in ((-76, 20), (76, 28))] + \
        [(1, [[-10, 96], [-34, 88], [-36, 104], [-18, 118], [2, 112], [20, 118], [36, 104], [34, 88], [10, 96]])]


def _molecule(k: int = 0) -> list:
    """The motif: 0 one atom, 1 a ring of six, 2 two rings, 3 it has a head and limbs and dances, 4 the other way."""
    k %= 5
    hexa = lambda x, y, r: [[x + r * math.cos(math.radians(30 + 60 * i)), y + r * math.sin(math.radians(30 + 60 * i))] for i in range(7)]      # noqa: E731
    if k == 0:
        return [(1, _o(0, 0, 15, 8)), *[(2, [[p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)] for p in _arc(0, 0, 90, 30, 0, 360, 13)]) for t in (0.5, 2.64)], (0, _o(66, 62, 8, 5)), (0, _o(-66, 62, 8, 5))]
    if k == 1:
        ring = hexa(0, 0, 50)
        return [(0, ring), (2, _arc(0, 0, 28, 28, 0, 360, 9))] + [(0, [[p[0] * 1.1, p[1] * 1.1], [p[0] * 1.42, p[1] * 1.42]]) for p in ring[:6]] + [(1, _o(p[0] * 1.66, p[1] * 1.66, 12, 5)) for p in ring[:6]]
    if k == 2:
        d = 36 * math.cos(math.radians(30))
        out = [(0, hexa(-d, 0, 36)), (0, hexa(d, 0, 36)), (2, _o(-d, 0, 19, 6)), (2, _o(d, 0, 19, 6))]
        for x, y, a, b in ((-2 * d, 18, -84, 34), (-2 * d, -18, -84, -34), (2 * d, 18, 84, 34), (2 * d, -18, 84, -34), (-d, 36, -d, 64), (d, -36, d, -64)):
            out += [(0, [[x, y], [a, b]]), (1, _o(a * 1.08, b * 1.16, 9, 4))]
        return out
    s = (1, -1)[k - 3]
    head = [(0, hexa(0, 52, 32)), (2, [[-10, 60], [-10, 50]]), (2, [[10, 60], [10, 50]]), (2, _arc(0, 46, 12, 9, 200, 340, 3))]
    limbs = [[[0, 20], [0, -20]], [[0, 10], [s * 36, 16], [s * 56, 52]], [[0, 10], [-s * 34, -4], [-s * 64, 12]], [[0, -20], [s * 26, -46], [s * 14, -78]], [[0, -20], [-s * 32, -40], [-s * 62, -56]]]
    return head + [(0, st) for st in limbs] + [(1, _o(st[-1][0] * 1.1, st[-1][1] * 1.13, 11, 5)) for st in limbs[1:]]


def _fresco(k: int = 0) -> list:
    """An old wall with the flask cut into it, sun above, river below: she was always there."""
    k %= 2
    out = [(2, [[-92, -90], [-86, 74], [-60, 90], [-14, 82], [30, 92], [88, 80], [92, -26], [84, -90], [-92, -90]]), (2, [[88, 40], [66, 26], [72, 8], [56, -4]])]
    out += _all(_flask("dot", "flat", 14, ("up", "out")[::(1, -1)[k]], 1) + [(1, _crown(0, 90, 20, 22))], scale=0.6, dx=-6, dy=-6)
    return out + [(1, _o(-58, 54, 12, 6)), *[(1, _ray(-58, 54, d, 17, 27)) for d in (200, 330)], (0, [[-72 + 24 * i, -74 + (7 if i % 2 else -5)] for i in range(7)])]


def _spotlit(k: int = 0) -> list:
    """A spotlight: 0 a shape nobody can make out, a question over it, 1 the flask, arms up."""
    k %= 2
    cone = [(0, [[-16, 98], [16, 98]]), (0, [[-14, 92], [-70, -78]]), (0, [[14, 92], [70, -78]]), (0, _arc(0, -80, 72, 14, 0, 360, 10))]
    if k:
        return cone + _all(_flask("wink", "grin", 24, ("up", "up"), 1), scale=0.76, dy=-14) + _twinkle(-84, 40) + _twinkle(84, 40)
    return cone + [(2, [[-8, 14], [-8, -18], [-38, -66], [38, -66], [8, -18], [8, 14], [-8, 14]]), (1, [[-13, 44], [-6, 58], [9, 56], [11, 42], [0, 34], [0, 26]])]


def _cake(k: int = 0) -> list:
    """A birthday cake with a one and a nought for candles; then the flames lean."""
    d = (0, 7)[k % 2]
    out = [(0, [[-74, -6], [-74, -66], [74, -66], [74, -6], [-74, -6]]), (1, [[-74, -14], [-56, -30], [-38, -14], [-19, -30], [0, -14], [19, -30], [38, -14], [56, -30], [74, -14]]), (0, _arc(0, -74, 98, 14, 160, 380, 9)),
           (2, [[-38, 38], [-24, 52], [-24, 0]]), (2, _arc(24, 26, 19, 26, 90, 450, 10))]
    for x, y in ((-24, 60), (24, 60)):
        out.append((1, [[x, y], [x - 9, y + 12], [x + d, y + 34], [x + 9, y + 12], [x, y]]))
    return out + [(2, _ray(0, 40, a, 88, 106)) for a in ((10, 40, 140, 170) if k % 2 else (25, 155))]


def _inside(k: int = 0) -> list:
    """A big round flask, eyes shut and pleased, with a very small one inside her, crown and all; it kicks."""
    k %= 2
    out = [(0, _arc(0, -22, 68, 66, 100, 440, 14)), (0, [[-12, 43], [-12, 84]]), (0, [[12, 43], [12, 84]]), (0, [[-22, 86], [22, 86]]), (2, _arc(-16, 28, 7, 5, 200, 340, 2)), (2, _arc(16, 28, 7, 5, 200, 340, 2)), (2, _arc(0, 20, 9, 6, 200, 340, 3))]
    small = _flask("dot", "smile", 12, ("up", "up") if k else ("out", "out"), 1, False) + [(1, _crown(0, 90, 20, 22))]
    return out + _all([p for i, p in enumerate(small) if i not in (1, 2)], scale=0.44, dy=-46) + [(2, _arc(0, -22, 86, 86, a, a + 24, 2)) for a in ((-12, 168) if k else ())]


def _asleep(k: int = 0) -> list:
    """The flask sitting asleep, nearly level, one atom turning over her head."""
    k %= 2
    me = _all(_flask("shut", "smile", -30, ("down", "down"), 0, False), scale=0.9, dy=-26, turn=8)
    y = (62, 70)[k]
    return me + [(1, _o(58, y, 6, 5)), *[(1, _all([(1, _arc(0, 0, 34, 11, 0, 360, 8))], turn=t, dx=58, dy=y)[0][1]) for t in (35, -35)], (2, [[-78, 30], [-60, 30], [-78, 12], [-60, 12]]), (2, [[-66, 66], [-42, 66], [-66, 42], [-42, 42]])]


def _strut(k: int = 0) -> list:
    """The flask on the catwalk in her crown, one foot and then the other."""
    k %= 2
    me = _flask("wink", "grin", 28, ("hips", "up")[::(1, -1)[k]], 1 + k) + [(1, _crown(0, 90, 22, 26))]
    return _all(me, scale=0.86, turn=(7, -7)[k], dy=-2) + [(2, [[-52, -78], [-94, -98]]), (2, [[52, -78], [94, -98]])] + _twinkle((-80, 80)[k], 62)


MINE = {"baggy_flask": (_baggy, 2, {8: 183}, "a flask in trousers three sizes too big", 3, {"fashion", "playful"}),
        "grin_trainers": (_trainers, 2, {11: 210}, "a grin and a shoe that match", 3, {"fashion"}),
        "pondering_flask": (_pondering, 2, {11: 200}, "a flask wondering", 2, {"story"}),
        "vanity_flask": (_vanity, 2, {8: 178}, "a flask and its better half in a mirror", 2, {"story", "fashion"}),
        "level_flasks": (_scales, 2, {11: 210}, "two flasks on a balance, level", 2, {"story"}),
        "fan_post": (_fan_post, 2, {8: 183}, "a letter with a star on it, out of its envelope", 3, {"love", "story"}),
        "cool_flask": (_cool, 2, {8: 188}, "a flask in dark glasses", 3, {"playful"}),
        "speck_lens": (_lens, 2, {11: 210}, "a magnifying glass finding a smile", 2, {"story"}),
        "star_in_flask": (_within, 2, {8: 193}, "a star inside a flask, then filling it", 4, {"story"}),
        "sugar_lumps": (_sugar, 2, {8: 183}, "sugar lumps, one with a face", 3, {"food", "playful"}),
        "full_diary": (_diary, 2, {8: 183}, "a diary page with one day left", 2, {"time"}),
        "night_day_face": (_nightday, 2, {8: 183}, "a face, half night and half day", 2, {"weather", "face"}),
        "harbour_gables": (_harbour, 2, {11: 200}, "gabled houses along a harbour", 2, {"travel"}),
        "tweezed_brain": (_brain, 2, {11: 220}, "tweezers pulling a thread out of a brain", 3, {"story"}),
        "crowned_flask": (_crowned, 2, {11: 190}, "a crowned flask with nothing to say", 3, {"story"}),
        "holding_magnet": (_horseshoe, 2, {8: 188}, "a magnet that will not let go of a star", 3, {"story"}),
        "flask_moth": (_moth, 4, {11: 210}, "a grub, a cocoon, a moth with a flask for a body", 3, {"animal", "story"}),
        "odd_flask_out": (_odd, 2, {11: 220}, "three beakers and a dancing flask", 3, {"playful", "dance"}),
        "iced_flask": (_iced, 2, {8: 178}, "a flask in a block of ice", 2, {"weather"}),
        "last_drop_flask": (_drained, 2, {11: 200}, "a flask tipped over, its last drop", 2, {"story"}),
        "two_face_flask": (_twofaced, 2, {8: 188}, "a flask with two faces", 3, {"face"}),
        "foaming_flask": (_foaming, 3, {8: 190}, "a flask bubbling, foaming over, taking off", 5, {"party"}),
        "mood_molecule": (_molecule, 5, {8: 195}, "an atom, a ring, two rings, a molecule that dances", 4, {"geometry", "dance"}),
        "flask_fresco": (_fresco, 2, {11: 190}, "a flask on a very old wall", 2, {"story"}),
        "spotlit_flask": (_spotlit, 2, {11: 210}, "a spotlight, a shape, and who it was", 4, {"party"}),
        "tenth_cake": (_cake, 2, {11: 210}, "a birthday cake with a one and a nought", 3, {"party", "food"}),
        "flask_in_flask": (_inside, 2, {11: 190}, "a very small flask inside a big one", 2, {"story"}),
        "dozing_flask": (_asleep, 2, {11: 110}, "a flask asleep, an atom over its head", 1, {"calm"}),
        "strutting_flask": (_strut, 2, {8: 193}, "a flask on the catwalk", 4, {"fashion", "dance"})}
icons.add({name: icons.Icon(draw, steps, motion, note) for name, (draw, steps, motion, note, _, _) in MINE.items()}, {name: (energy, tags) for name, (*_, energy, tags) in MINE.items()})


# --- the label: the title in two lines, never the same way twice -------------------------------------------------------------------------

def print_(text: str, colors: tuple, height: float, width: float, x: float = 0, y: float = 0) -> list[list[int]]:
    """One line of print, stretched to `width` either side of x, its letters taking the colours in turn."""
    glyphs = m.glyph_strokes(text, "Futural", height, 0, 10 ** 6)
    xs = [p[0] for g in glyphs for s in g for p in s]
    k, mid = 2 * width / (max(xs) - min(xs)), (max(xs) + min(xs)) / 2
    out, i = [], 0
    for g in glyphs:
        if g:
            out += art.to_points([[[(p[0] - mid) * k + x, p[1] + y] for p in s] for s in g], art.COLORS[colors[i % len(colors)]], steps=2)
            i += 1
    return out


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points(strokes, art.COLORS[color], steps=2)


def _label(top: tuple, low: tuple, room: int, extra: list[list[int]] = (), size: tuple = (170, 190, 170, 300), ys: tuple = (125, -110), x: float = 0) -> list[list[int]]:
    """SIDE over EFFECT, thinned to what `extra` leaves. size: the two heights' and widths' (height, width, height, width)."""
    words = print_("SIDE", top, size[0], size[1], x, ys[0]) + print_("EFFECT", low, size[2], size[3], x, ys[1])
    return m.hard_fit(words, room - len(extra)) + list(extra)


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way each time it is printed: (points, motion, how)."""
    k %= 8
    if k == 0:          # a warning label, one corner peeling
        return _label(("green",), ("white",), room, _lines([[[-334, 250], [-334, -250], [334, -250], [334, 170], [250, 250], [-334, 250]]], "purple"), (150, 170, 150, 286), (115, -115)), {11: 125}, "on a warning label"
    if k == 1:          # squares of the periodic table
        cells = [("Si", -112, 130), ("De", 112, 130), ("Ef", -220, -110), ("Fe", 0, -110), ("Ct", 220, -110)]
        boxes = _lines([_rect(98, 106, x, y) for _, x, y in cells], "purple")
        tiles = [p for i, (t, x, y) in enumerate(cells) for p in print_(t, (("green", "white")[i % 2],), 120, 58, x, y)]
        return m.hard_fit(tiles, room - len(boxes)) + boxes, {11: 115}, "as five squares of the periodic table"
    if k == 2:          # a hazard diamond
        return _label(("white",), ("green",), room, _lines([[[0, 336], [-336, 0], [0, -336], [336, 0], [0, 336]]], "purple"), (120, 120, 110, 196), (90, -70)), {11: 130}, "in a hazard diamond"
    if k == 3:          # six test tubes in a rack
        tubes = _lines([[[x - 42, -96], [x - 42, -200], [x, -240], [x + 42, -200], [x + 42, -96]] for x in (-270, -162, -54, 54, 162, 270)], "white")
        low = [p for x, c in zip((-270, -162, -54, 54, 162, 270), "EFFECT") for p in print_(c, ("green",), 150, 30, x, -70)]
        return m.hard_fit(print_("SIDE", ("purple",), 170, 200, 0, 180) + low, room - len(tubes)) + tubes, {11: 120}, "a letter standing in each test tube"
    if k == 4:          # the peak: as big as it goes, a colour a letter
        return _label(SIX, SIX[::-1], room, (), (250, 300, 230, 328), (155, -160)), {11: 120}, "wall to wall, a colour a letter"
    if k == 5:          # an equation
        arrow = _lines([[[-120, 0], [120, 0]], [[86, 30], [120, 0], [86, -30]]], "purple")
        return _label(("white",), ("green",), room, arrow, (180, 220, 180, 316), (180, -180)), {11: 125}, "as a reaction, an arrow from one to the other"
    if k == 6:          # a swing tag
        tag = _lines([[[-334, -220], [-334, 110], [-230, 220], [230, 220], [334, 110], [334, -220], [-334, -220]], _o(0, 190, 16, 6), [[0, 206], [40, 280], [10, 334]]], "white")
        return _label(("purple",), ("green",), room, tag, (120, 150, 140, 280), (75, -110)), {11: 130}, "on a swing tag"
    curl = _lines([[[-300, -290], [-200, -262], [-100, -290], [0, -262], [100, -290], [200, -262], [300, -290]]], "purple")
    return _label(("white",), ("purple",), room, curl, (170, 190, 170, 300), (165, -90)), {11: 110}, "once more, over a level line"


# --- the lists: the projector plays the drum part itself ---------------------------------------------------------------------------------

KICKS, CLAPS, HATS = (0, 1.5, 2.5), (1, 3), (0.5, 3.5)                              # beats into the bar


def struck(onsets: tuple, specs: list[tuple], beats: float) -> list[Scene]:
    """A list whose steps change on given beats (the drum part), each boundary on the tenth nearest its true time, step 0 first."""
    edges = [round(10 * b * BEAT) for b in (*onsets, beats)]
    scenes = [Scene(g, p, max(1, b - a) / 10, dict(ch)) for (g, p, ch), a, b in zip(specs, edges, edges[1:])]
    return scenes[-1:] + scenes[:-1]


def groove(kick, clap, beat: float, beats: float, full: bool = False) -> list[Scene]:
    """The drum part from this beat of a bar: `kick(i)` on every kick, `clap(i)` on every clap; a hat takes the look before it and shrinks it.
    full: a step on beat 2 as well, the one half beat the drums leave open (for the peak)."""
    hits = sorted((q * 4 + b - beat, kind) for q in range(3) for kind, on in (("k", KICKS + (2,) * full), ("c", CLAPS), ("h", HATS)) for b in on)
    hits = [(b, kind) for b, kind in hits if -0.05 < b < beats - 0.05]
    if hits[0][0] > 0.05:
        hits.insert(0, (0, "k"))
    specs = []
    for i, (_, kind) in enumerate(hits):
        if kind == "h" and specs:
            g, p, ch = specs[-1]
            specs.append((g, p, {**ch, "size": min(200, ch.get("size", 0) + 70), "vflip": 170}))
        else:
            specs.append(clap(i) if kind == "c" else kick(i))
    return struck(tuple(max(0, b) for b, _ in hits), specs, beats)


def bubbling(a, b, k):
    """Bubbles coming up: rings of every size, rising; the clap bursts one."""
    return (lambda i: m.spec((m.FOUR_RINGS, m.RING, m.DASH_RING)[(i + k) % 3], "arcs", color=a, size=(120, 0, 60, 160)[i % 4], vmove=(244, 232)[i % 2], hmove=(0, 214)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=247, zoom=205)


def shaken(a, b, k):
    """The flask shaken: an hourglass thrown from side to side."""
    return (lambda i: m.spec((m.HOURGLASS, m.X, m.HOURGLASS, m.VEE)[(i + k) % 4], color=(a, b)[i % 3 == 2], rotate=(50, 14, 58, 6)[i % 4], hmove=(246, 230)[i % 2])), lambda i: m.spec(m.CROSS, color=b, rotate=249, zoom=200)


def bonding(a, b, k):
    """Atoms making bonds: polygons turning, a side more on every kick."""
    return (lambda i: m.spec((m.TRIANGLE, m.DIAMOND, m.OCTAGON)[(i + k) % 3], color=(a, b)[i % 2], rotate=(236, 168)[i % 2], size=(0, 60, 20)[i % 3], hmove=(224, 0)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=246, vmove=214)


def stirring(a, b, k):
    """A stirring rod going round: spirals and swirls; the clap is a splash."""
    return (lambda i: m.spec((m.SPIRAL, m.SWIRL, m.IRIS)[(i + k) % 3], "arcs", color=a, rotate=(249, 172)[i % 2], zoom=(185, 0)[i % 2], vmove=(0, 222)[i % 2])), lambda i: m.spec(m.SUN, "arcs", color=b, rotate=243)


def spilling(a, b, k):
    """The potion going over the edge: sheets of light washing up and down."""
    return (lambda i: m.spec(*((m.RAILS, "lines"), (m.ARCHES, "arcs"), (m.SINE, "arcs"))[(i + k) % 3], color=a, vmove=(247, 238)[i % 2], wave=(0, 185)[i % 2], rotate=(64, 58)[i % 2])), lambda i: m.spec(m.X, color=b, rotate=248, zoom=200)


def sparking(a, b, k):
    """Sparks off a bad mix: shards and wedges."""
    return (lambda i: m.spec((m.SHARDS, m.WEDGES, m.STAR7)[(i + k) % 3], color=a, rotate=(244, 160)[i % 2], hmove=(0, 226)[i % 2], zoom=190)), lambda i: m.spec(m.FAN5, color=b, rotate=248, vmove=218)


def litmus(a, b, k):
    """A strip dipped and changing colour: bars that swap colours on every hit."""
    return (lambda i: m.spec((m.BARS, m.SIDES, m.RAILS)[(i + k) % 3], color=(a, b)[i % 2], hmove=(243, 226)[i % 2], size=(0, 80)[i % 2], rotate=(64, 40)[i % 2])), lambda i: m.spec(m.STAR12, color=(b, a)[i % 2], rotate=245)


def spinning(a, b, k):
    """The centrifuge: blades, flat out."""
    return (lambda i: m.spec((m.TREFOIL, m.BLADES, m.WEDGES)[(i + k) % 3], color=(a, b)[i % 3 == 1], rotate=(251, 171)[i % 2], hmove=(216, 0)[i % 2])), lambda i: m.spec(m.SAW_RING, "arcs", color=b, rotate=250, zoom=205)


def crystals(a, b, k):
    """Crystals growing: boxes and diamonds out of nothing."""
    return (lambda i: m.spec((m.BOX, m.DIAMOND, m.BOX, m.TRIANGLE)[(i + k) % 4], color=a, size=(150, 90, 40, 0)[i % 4], rotate=(20, 236, 48, 164)[i % 4], vflip=(0, 190)[i % 2])), lambda i: m.spec(m.STAR8, color=b, rotate=249)


def pouring(a, b, k):
    """Poured from one side and then the other: fans of light."""
    return (lambda i: m.spec((m.FAN5, m.Y3, m.VEE)[(i + k) % 3], color=(a, b)[i % 2], rotate=(48, 16, 232)[i % 3], hmove=(238, 222)[i % 2], zoom=195)), lambda i: m.spec(m.HOURGLASS, color=b, rotate=248)


def blossoming(a, b, k):
    """What the potion does: petals opening, spinning."""
    return (lambda i: m.spec((m.BLOOM, m.PETALS, m.FLOWER)[(i + k) % 3], "arcs", color=(a, b)[i % 3 == 2], rotate=(243, 165)[i % 2], size=(30, 0)[i % 2], hmove=(0, 220)[i % 2])), lambda i: m.spec(m.STAR12, color=b, rotate=240)


LISTS = {f.__name__: f for f in (bubbling, shaken, bonding, stirring, spilling, sparking, litmus, spinning, crystals, pouring, blossoming)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

def _guarded(points: list[list[int]], frame: str, color: str) -> list[list[int]]:
    """Beams round a picture, so that a drop never shrinks to a small drawing in the middle of the wall."""
    if frame == "posts":
        return points + m.posts((-330, 330), color)
    if frame == "rays":
        return points + m.rays_round(8, color, 276, 335)
    if frame == "corners":
        return points + m.segs([((s * 335, t * 335), (s * 215, t * 215)) for s in (-1, 1) for t in (-1, 1)], color)
    return points


class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.lines, self.missed, self.rainbow = table, [], False

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = re.findall(r"[A-Za-z0-9']+", self.lines[i].text or "")
        word = re.sub(r"[^A-Z0-9]", "", words[n].upper()) if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.75):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, size: float = 300, motion_: dict | None = None,
             frame: str = "", word: bool = False):
        """A picture on its line; with `word`, the word WORDS allows from that line stands under it when the page is there."""
        said = self.said(line) if word else None
        motion_ = dict(motion_ or icons.ICONS[name].motion)
        how = {"each": True} if self.rainbow else {}
        if said:
            top = icons.icon(name, k, colors, size * 0.66, 0, 108, **how)
            low = m.hard_fit(print_(said, (colors[1],), 120, min(300, 56 * len(said)), 0, -235), max(12, self.room(bar(n, beat)) - len(top)))
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 125}, line, f"icon:{name}", said, least=0.7)
        else:
            self.pic(n, beat, what, _guarded(icons.icon(name, k, colors, size * (0.86 if frame == "rays" else 1), **how), frame, colors[1]), motion_, line, f"icon:{name}")

    def play(self, n: float, beat: float, scenes: list[Scene], what: str, look: str):
        """A Program list, if it can be sent in time."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        cue = show.program(at, what, scenes)
        seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
        if last is not None and at - seconds - last.at < GAP:
            self.missed.append(f"{where(at)}: {what} (no time to send the list)")
            return
        self._add(cue, scenes=scenes, look=look)

    def beams(self, n: float, beat: float, name: str, a: int, b: int, beats: float = 4, k: int = 0, what: str | None = None):
        """One of LISTS, on the drums."""
        kick, clap = LISTS[name](a, b, k)
        scenes = groove(kick, clap, beat, beats, self.rainbow)
        if self.rainbow:
            scenes = _coloured(scenes, k)
        self.play(n, beat, scenes, what or LISTS[name].__doc__.split(":")[0].strip().rstrip("."), f"list:{name}")

    def builtin(self, n: float, beat: float, beats: float):
        """One of the projector's own animations."""
        from ..library import get
        look = BUILTINS[n, beat]
        for cue in get(look).cues(bar(n, beat), hold=beats * BEAT):
            self._add(cue, look=look)

    def haze(self, n: float, beat: float, name: str, colors: tuple, what: str, line: int | None = None, **how):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), grid=G, beats=4, colors=colors, **how)[0]
        motion_ = {i: v for i, v in enumerate(cue.cnf or []) if v and i > 5 and i != 12} or {8: 150}
        self.pic(n, beat, what, cue.points, motion_, line, f"haze:{name}")

    def burner(self, n: float, beat: float, count: int, spread: float, colors: tuple, what: str):
        """The burner: `count` beams out of one point on the floor, `spread` degrees from edge to edge."""
        beams = [[(0, -334), (lambda a: (max(-334, min(334, 668 * math.tan(a))), 334))(math.radians(spread * (i / (count - 1) - 0.5) if count > 1 else 0))] for i in range(count)]
        points = [p for i, b in enumerate(beams) for p in m.segs([b], colors[i % len(colors)])]
        self.pic(n, beat, f"Haze: {what}", points, {8: 150} if count > 1 else {6: 140}, None, "haze:burner")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def title(self, k: int, n: float, beat: float = TITLE_BEAT, line: int | None = None):
        """The title as it is sung, printed its k-th way."""
        points, motion_, how = the_title(k, min(140, self.room(bar(n, beat))))
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, line, f"title:{k}", TITLE.upper())

    def rise(self, n: int, lit, what: str):
        """An accelerating strobe through the first half of bar n; its last step is two beats of dark, up to the next bar line. All one list, so
        that the drop can follow it on the beat: a blackout cue of its own would have to come three beats early."""
        flashes = [m.OFF if i % 2 else lit(i // 2) for i in range(6)]
        self.play(n, 0.1, struck((0, .5, .77, 1.03, 1.29, 1.55), flashes, 3.9 + 2), what, "riser")

    def drop(self, n: int, specs: list[tuple], what: str, beats: float = 4, hits: tuple = (0, .5, 1, 1.5, 2.5, 3), dark: float | None = None):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early), its steps on the drums.
        dark: when the light goes, if not as late as it can. After a riser it is dark already."""
        scenes = struck(hits, specs, beats)
        cue = show.program(bar(n), what, scenes)
        if getattr(self.last(bar(n)), "look", "") != "riser":
            self.dark(min(dark or 1e9, bar(n) - max(BLACKOUT, cue.seconds + m.SEND_GAP + 0.13)), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _coloured(scenes: list[Scene], k: int = 0) -> list[Scene]:
    """Every step its own colour."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": m.RAINBOW[(2 * i + k) % 7]}) for i, s in enumerate(scenes)]


W, V, MG = m.WHITE, m.VIOLET, m.GREEN
NOTES = (2.05, 3.0, 5.15, 6.05, 7.05, 8.0, 8.4)                                     # the chords, in beats from bar 1 (and again from bar 5)


def _burner(s: Score) -> None:
    """Bars 0-7: haze only. The filter opens, and a burner with it: a beam more on every note."""
    s.dark(0.05, "dark")
    s.burner(0, 2.9, 1, 0, ("purple",), "the burner is lit: one thin beam")
    flame = ((m.LINE, 60, 0), (m.VEE, 90, 0), (m.X, 60, 214), (m.Y3, 40, 0), (m.CROSS, 20, 220), (m.FAN5, 0, 0), (m.WEDGES, 0, 222))
    s.play(1, 2.05, struck(tuple(b - 2.05 for b in NOTES), [m.spec(p, color=(V, W)[i % 3 == 2], size=z, rotate=(140, 212, 150, 206)[i % 4], hmove=h) for i, (p, z, h) in enumerate(flame)], 7.85),
           "Haze: a beam more for every note", "haze:notes")
    s.burner(3, 1.9, 3, 26, ("purple", "white"), "three beams, a narrow flame")
    s.haze(4, 0, "light_sheet_sweep", ("purple",), "Haze: a sheet of light goes up the room")
    s.burner(4, 2.9, 7, 78, ("purple", "green"), "seven beams, and the flame goes green")
    roar = [m.spec((m.X, m.Y3, m.CROSS, m.FAN5, m.STAR8)[i], color=(V, MG)[i % 2], rotate=(210, 150, 222, 160, 230)[i], hmove=(0, 214)[i % 2]) for i in range(5)]
    fast = [m.OFF if i % 2 else m.spec((m.STAR8, m.WEDGES, m.STAR12)[i // 2 % 3], color=(MG, W, V)[i // 2 % 3], rotate=(238, 214)[i // 2 % 2], zoom=205) for i in range(8)]
    s.play(5, 3.0, struck((*(b - 3.0 for b in NOTES[1:5]), 4.9, 5.4, 5.65, 5.9, 6.15, 6.4, 6.65, 6.9), roar[1:] + fast, 11), "RISER: the burner roars, faster and faster", "riser")


def _glass(s: Score) -> None:
    """Bars 8-15: verse 1. White glass and a little green; a thing for every line."""
    s.drop(8, [m.spec(m.STAR12, color=W, rotate=242), m.spec(m.HOURGLASS, color=MG, rotate=218), m.spec(m.STAR8, color=W, rotate=246), m.spec(m.HOURGLASS, color=MG, rotate=238, zoom=200), m.spec(m.WEDGES, color=W, rotate=232),
               m.spec(m.STAR12, color=MG, rotate=248)], "DROP: the drums come in, glass everywhere", 3)
    s.icon(8, 2.7, "baggy_flask", 0, GLASS, "The flask, in trousers three sizes too big", 0)
    s.icon(9, 1.5, "grin_trainers", 0, GLASS, "A grin and a shoe that match", 1, 300)
    s.icon(10, 0.1, "pondering_flask", 0, GLASS, "She wonders", 2, 300)
    s.icon(11, 0.0, "vanity_flask", 1, GLASS, "In the mirror she looks better", 4, 310)
    s.icon(12, 0.8, "level_flasks", 1, GLASS, "Two flasks on a balance, dead level", 5, 310)
    s.icon(13, 0.7, "fan_post", 1, GLASS, "Post, with a star on it", 6, 300)
    s.icon(14, 0.1, "cool_flask", 0, GLASS, "Dark glasses on", 7, 290, word=True)
    s.icon(14, 3.2, "speck_lens", 1, GLASS, "A magnifying glass finds the one that smiles", 8, 300)


def _hook_one(s: Score) -> None:
    """Bars 16-23: hook 1. Green; the label, the ring of six, the star inside, and this drop's haze fan."""
    s.drop(16, [m.spec(m.STAR12, color=MG, rotate=246), m.spec(m.RING, "arcs", color=W, size=70, rotate=214), m.spec(m.SUN, "arcs", color=MG, rotate=236), m.spec(m.WEDGES, color=W, rotate=248, zoom=205), m.spec(m.OCTAGON, color=MG, rotate=240),
                m.spec(m.STAR8, color=W, rotate=249)], "DROP: the first reaction", 3.2)
    s.title(0, 16, 3.1, 9)
    s.beams(17, 2, "bubbling", MG, W, 3)
    s.icon(18, TITLE_BEAT, "mood_molecule", 1, BREW, "Six atoms close a ring", 10, 300, {6: 175})
    s.haze(19, 0.4, "fan_swing", ("green", "white"), "Haze: a fan of beams swings through the room", 10)
    s.icon(20, 1.0, "star_in_flask", 1, BREW, "What was in her all along", 11, 290, {8: 192}, "corners")
    s.beams(21, 0, "stirring", MG, W)
    s.title(1, 22, TITLE_BEAT, 12)
    s.logo(23, 1.5, "knot_hexagon", ("white", "green"), {8: 175})


def _change(s: Score) -> None:
    """Bars 24-39: verse 2. Violet comes in and takes over; the grub, the cocoon and the moth."""
    s.icon(24, 2.5, "sugar_lumps", 0, ("white", "green", "purple"), "Sugar lumps, one with a face", 14, 290, word=True)
    s.icon(25, 1.6, "full_diary", 1, ("white", "green", "purple"), "A diary with one day left in it", 15, 300)
    s.icon(26, 1.0, "night_day_face", 0, ("purple", "green", "white"), "Half a rough night, half an easy day", 16, 310)
    s.icon(27, 0.7, "harbour_gables", 0, ("white", "green", "purple"), "Tall houses along a harbour", 17, 320)
    s.icon(28, 1.5, "tweezed_brain", 1, ("purple", "green", "white"), "Tweezers at a brain", 18, 300)
    s.icon(29, 1.1, "crowned_flask", 0, ("white", "green", "purple"), "A crown on, and nothing to add", 19, 310)
    s.icon(30, 1.1, "holding_magnet", 1, ("purple", "green", "white"), "A magnet that will not let go", 20, 300)
    s.icon(31, 1.0, "flask_moth", 0, ("white", "green", "purple"), "A grub on a leaf", 21, 310)
    s.icon(32, 1.0, "flask_moth", 1, ("purple", "green", "white"), "A cocoon", 22, 300, {8: 178})
    s.beams(33, 0, "litmus", V, MG, 3.4)
    s.icon(33, 3.4, "flask_moth", 2, ("white", "green", "purple"), "And out she comes, with wings", 23, 320, {8: 182}, "corners")
    s.icon(34, 2.7, "odd_flask_out", 0, ("white", "green", "purple"), "Three plain beakers, and her", 24, 320)
    s.builtin(35, 1.6, 5.6)
    s.icon(36, 3.2, "iced_flask", 0, ("white", "green", "purple"), "Ice, and not bothered", 26, 300)
    s.icon(37, 2.5, "last_drop_flask", 0, ("white", "green", "purple"), "The last drop", 27, 310)
    s.icon(38, 1.5, "two_face_flask", 0, ("white", "green", "purple"), "Two faces", 28, 300)


def _hook_two(s: Score) -> None:
    """Bars 40-47: hook 2. Green and violet; she starts to bubble."""
    s.drop(40, [m.spec(m.WEDGES, color=V, rotate=246), m.spec(m.STAR8, color=MG, rotate=216), m.spec(m.SAW_RING, "arcs", color=V, rotate=240), m.spec(m.STAR12, color=MG, rotate=249, zoom=205), m.spec(m.TREFOIL, color=V, rotate=236),
                m.spec(m.SUN, "arcs", color=MG, rotate=248)], "DROP: the change has worked", 3.2)
    s.title(2, 40, 3.1, 30)
    s.beams(41, 2, "sparking", V, MG, 3)
    s.icon(42, TITLE_BEAT, "foaming_flask", 0, ("white", "green", "purple"), "She starts to bubble", 31, 300, {8: 205}, "corners")
    s.beams(43, 0, "shaken", MG, V)
    s.icon(44, 1.0, "mood_molecule", 2, ("purple", "green", "white"), "Two rings now", 32, 310, {8: 216}, "corners")
    s.logo(45, 0.6, "knot_diamond", ("purple", "white"), {8: 210})
    s.title(3, 46, TITLE_BEAT, 33)
    s.rise(47, lambda i: m.spec((m.VLINE, m.SIDES, m.STAR12)[min(2, i)], color=(MG, V, W)[i % 3], rotate=(64, 40, 214)[min(2, i)], zoom=215, vmove=228), "RISER: up the neck of the flask")


def _boil(s: Score) -> None:
    """Bars 48-55: the peak and the only rainbow: she boils over, and the molecule dances."""
    s.rainbow = True
    c = m.RAINBOW
    s.drop(48, [m.spec(m.STAR12, color=c[0], rotate=247), m.spec(m.PETALS, "arcs", color=c[1], rotate=234), m.spec(m.WEDGES, color=c[2], rotate=214, zoom=205), m.spec(m.SUN, "arcs", color=c[3], rotate=249), m.spec(m.SHARDS, color=c[4], rotate=238),
                m.spec(m.STAR12, color=c[5], rotate=251)], "DROP: over the top, every colour at once", 3.2)
    s.title(4, 48, 3.1, 34)
    s.beams(49, 2, "blossoming", W, W, 3, 1)
    s.icon(50, TITLE_BEAT, "mood_molecule", 3, SIX, "The molecule gets up and dances", 35, 310, {8: 220}, "corners")
    s.beams(51, 0, "spinning", W, W, 3, 0)
    s.logo(51, 3.1, "knot_rainbow", SIX[:2], {8: 226})
    s.beams(52, 2, "bubbling", W, W, 3, 1)
    s.icon(53, 1.0, "foaming_flask", 2, SIX, "She foams over, and takes off", 36, 320, {8: 220}, "corners")
    s.beams(54, 0, "sparking", W, W, 4, 2)
    s.rise(55, lambda i: m.spec((m.STAR8, m.WEDGES, m.STAR12)[i % 3], color=c[(2 * i) % 7], rotate=(238, 214)[i % 2], zoom=215), "RISER: sparks in every colour")


def _chant(s: Score) -> None:
    """Bars 56-71: the chant. She struts, was always there, steps into the light, is ten, is very small."""
    s.rainbow = False
    s.drop(56, [m.spec(m.STAR12, color=W, rotate=246), m.spec(m.X, color=V, rotate=240), m.spec(m.OCTAGON, color=MG, rotate=232, zoom=205), m.spec(m.STAR8, color=W, rotate=248), m.spec(m.HOURGLASS, color=V, rotate=246),
                m.spec(m.WEDGES, color=MG, rotate=250)], "DROP: white, violet and green")
    s.icon(57, 1.1, "strutting_flask", 0, ("white", "green", "purple"), "Down the catwalk in a crown", 38, 300, {8: 185}, "corners")
    s.beams(58, 0, "pouring", MG, W)
    s.icon(59, 1.1, "flask_fresco", 0, ("white", "green", "purple"), "Cut into an old wall: she was there", 40, 310, {11: 205})
    s.beams(60, 0, "bonding", V, W)
    s.title(5, 61, TITLE_BEAT, 42)
    s.beams(62, 0.2, "spilling", MG, V, 2.5)
    s.icon(62, 2.8, "spotlit_flask", 0, ("white", "green", "purple"), "A spotlight on somebody", 43, 310)
    s.icon(63, 1.8, "spotlit_flask", 1, ("white", "green", "purple"), "It is her", 43, 320, {11: 190})
    s.builtin(64, 0.9, 7.4)
    s.icon(66, 0.4, "tenth_cake", 0, ("white", "green", "purple"), "A cake with a one and a nought on it", 45, 300, {11: 225})
    s.beams(66, 3.3, "crystals", MG, V)
    s.icon(68, 0.2, "flask_in_flask", 1, ("white", "green", "purple"), "Before that: a very small flask in a big one", 47, 310, {11: 200})
    s.title(6, 69, TITLE_BEAT, 48)
    s.beams(70, 0.1, "shaken", V, W, 4, 1)
    s.logo(71, 1.1, "knot_viewfinder", ("white", "green"), {8: 185})


def _cooling(s: Score) -> None:
    """Bars 73-80: the chords alone, a clap in a big hall; a flash on each clap, the credits, asleep."""
    ring = lambda i: m.spec((m.RING, m.WAVY_RING)[i % 2], "arcs", color=V, size=(150, 60)[i % 2], rotate=150, hmove=(0, 150)[i % 2])      # noqa: E731
    flash = [m.spec(m.STAR12, color=W, rotate=246), m.spec(m.STAR8, color=V, rotate=226, size=60), m.spec(m.X, color=V, rotate=180, size=120)]
    s.drop(73, [ring(0), ring(1), *flash], "DROP: a chord on its own, and the first clap in the hall", 6, (0, 1, 2, 2.5, 3.5), bar(72, 0.1))
    s.pic(74, 2, f"Credit: {ARTIST.upper()}, on a square of the table", print_(ARTIST.upper(), ("white",), 190, 270) + _lines([_rect(334, 190)], "purple"), {11: 115}, None, "credit", ARTIST.upper())
    s.play(75, 2, struck((0, .5, 1.5, 3), [*flash, ring(1)], 4.2), "The clap again: a flash, and it fades", "list:hall_clap")
    s.title(7, 76, 2.2)
    s.play(77, 2, struck((0, .5, 1.5, 3), [m.spec(m.SUN, "arcs", color=W, rotate=244), m.spec(m.STAR8, color=V, rotate=222, size=70), m.spec(m.CROSS, color=V, rotate=176, size=130), ring(0)], 4), "The clap: a smaller flash", "list:hall_clap")
    s.logo(78, 2, "knot_halo", ("white", "purple"), {8: 160})
    s.icon(79, 2, "dozing_flask", 0, ("white", "green", "purple"), "The flask asleep, one atom over her head", None, 300, {11: 120})
    s.dark(bar(END), "dark after the last sound")


PARTS = (_burner, _glass, _hook_one, _change, _hook_two, _boil, _chant, _cooling)


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    s = Score(slots(lyrics)[0])
    for part in PARTS:
        part(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 200, cols: int = 8) -> str:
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
