"""I Wonder, Kanye West: a child at a bedroom window, a telescope, and five loose stars that will not say what they are.

    .venv/bin/python -m shows.tracks.i_wonder             the cue list (--ours: without the lyrics page)
    .venv/bin/python -m shows.tracks.i_wonder --slots     where each line lands (lengths only, never the words)
    .venv/bin/python -m shows.tracks.i_wonder --missed    looks there was no room for (should be none)
    .venv/bin/python -m shows.tracks.i_wonder --sheet out.png [first bar] [last bar]    every frame, drawn from the cues

WHAT WAS MEASURED, on this file (243.440 s decoded; the playlist row says 243.440)
  Tempo    A line through 110 snare attacks (5-10 kHz) from bar 13 to bar 94 fits 95.687 BPM with 0.4 ms of scatter, so it never
           drifts. Bar n starts at 0.048 + 2.5082 n. The stock beat tracker had the right tempo but every beat an eighth of a second early.
  Bar one  The snare is on beats 2 and 4. The bass and drums enter together at 35.16 s, a beat after one lone snare, and that is bar 14 to
           the hundredth; they come back at 95.36 s, bar 38. The sung hook starts on beat 2.5 of the same bar of every four.
  Holes    No drums or bass in bars 0-13, 36-37 and 60-61. The loop is replaced by strings in bars 62-69. So the music falls into
           bars 14, 38, 62 and 70, and at bar 78 everybody leaves but the drums, a synth bass and one chord, until the last kick on bar 95.
  Voice    The sampled singer keeps a four-bar clock all song: the title's long vowel starts on beat 3.5 of bars 1, 5, 9, 13 ... 77,
           even under the rapping. The rapped lines are onsets of what is left when the four-bar loop's own floor is taken away.
           The synced page runs within 0.2 s of them.

  bars     what is heard                          what is seen
  0-13     piano and the sampled voice            THE WINDOW. Deep blue. A child sets a telescope up; five loose stars turn in the eyepiece;
                                                  each time the title comes round two more of them are joined up, always wrongly
  14-29    verse 1: one slow line every 4 bars    DROP. Each line as a constellation. A child against a height chart; woken by a thought;
                                                  a tick drawn in stars; a pair of scales. Between lines the sky itself: star trails,
                                                  a lens pulling focus, an orrery
  30-37    the hook over drums; then none         the star chart, the globe, and a stair up to a cloud. RISER on the swell
  38-53    verse 2: a quarrel, a drive home       DROP. White and gold, red for the temper only: a tangle, a boomerang, a box of tissues, a
                                                  falling star, a moon not yet full, the road, a lit house, arms, smoke, a question in five stars
  54-61    the hook; then no drums                all five stars join up at last, and it is an M, which means nothing to anyone. The child
                                                  tries looking at it standing on their head
  62-69    strings, no loop: verse 3              DROP. Gold. Cogs, a crystal ball, an open palm, and the skyline with the artist's name in
                                                  lights over it; seven o'clock; an eye in the clouds; a hot telephone; a star
  70-77    the loop back, everything at once      PEAK, THE ONLY RAINBOW. The child turns the telescope the right way up (these instruments
                                                  show the world upside down): the M goes over and is a W, the first letter of the word
                                                  they have been wondering. Rings, a winged heart, a crown, a family
  78-85    drums and one chord, nobody singing    DROP into HAZE: eight bars of beams and no pictures. The telescope sweeps the room
  86-89    the same                               the other constellations wake: a lion, a whale (built-in animations)
  90-95    the same, then the last kick           the A-Knot, the artist, the title with its W in stars, the window again; dark

THE LEAD is the child; THE MOTIF is the five stars (`JOINS`), always the same five in the same places, one more line each time, an M at bar
57 and a W from bar 71 on. A WORD THAT KEEPS COMING BACK: `the_sky(how)` answers the sung title 14 times: loose stars, guesses, and the
title itself in Times Roman, never the same way twice.
THE LOOK: every picture is drawn as a star atlas would, thin lines with a star planted on its corners (`astral`), so
even the shared pictograms belong to this sky. The lists (LISTS) are things a telescope sees, written for this song.
COLOUR: deep blue, white and gold. Red only for the quarrel and the hot telephone. All six colours in bars 70-77 and nowhere else.
NOT FAMOUS (the same artist's crowns, cameras and dancehall): no faces, no crowds, no comic-book bursts, no strobing party; one window, one room.
WORDS: the page is optional and read at runtime. WORDS names a few plain words by digest. Lines that swear or flirt get a picture only.
No frame uses the size pulse, and nothing with letters on it ever turns over.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion as m
from ..lyrics import Slot, parse_lyrics

TITLE = "I Wonder"
ARTIST = "Kanye West"
AUDIO = "music/i-wonder.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "i-wonder-lyrics.txt"
DURATION = 243.440

BPM = 95.687
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.048                                 # the first downbeat
END = 97
G = m.Grid(BPM)
SUNG = 3.5                                   # the beat on which the title's long vowel starts, every fourth bar
GAP = 0.406                                  # from one cue landing to the next one's send: the 0.3 s the projector needs, and a tenth in hand
BLACKOUT = 0.95                              # at least this long in the dark before a drop

SECTIONS = ((0, "intro: the window"), (14, "verse 1: under the sky"), (22, "verse 1: ticks and crosses"), (30, "hook: the star chart"),
            (36, "the drums stop: the stair"), (38, "verse 2: the quarrel"), (46, "verse 2: the drive home"), (54, "hook: an M?"),
            (60, "the drums stop: upside down"), (62, "verse 3: names in lights"), (70, "PEAK: it was a W"), (78, "haze: the sweep"),
            (86, "the others wake"), (90, "credits"))
DROPS = (14, 38, 62, 70, 78)
PEAK, PEAK_END = 70, 78                      # every colour, and only here
HAZE = (78, 86)                              # beams and nothing else
_seeded = random.Random(TITLE)
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)            # drops with a haze sweep between the pictures (bar 78 is all haze anyway)
BUILTINS = {86: "prog:animation_a:2", 88: "prog:animation_a:32"}            # a winged lion, a whale: two bars each
WORD = TITLE.upper()
CREDIT = ARTIST.upper()
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")

# (the lines, the stars planted on them, the detail)
DEEP, ICE, SILVER, LAMP, TEMPER, DAWN = (("blue", "white", "yellow"), ("cyan", "white", "blue"), ("white", "yellow", "blue"),
                                          ("yellow", "white", "blue"), ("white", "red", "yellow"), ("yellow", "white", "yellow"))


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 57.9  hook: an M?' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((s for n, s in reversed(SECTIONS) if b >= n - 1e-6), SECTIONS[0][1])}"


# --- the voice: (bar, beat) at which each line of the page starts, measured on the song ------------------------------------------

ONSETS = ((0, 0.04), (1, 2.6), (3, 2.5), (5, 2.53), (7, 2.49), (9, 2.53), (11, 2.5), (13, 3.0),
          (14, 0.51), (17, 2.5), (18, 0.13), (21, 2.5), (22, 0.0), (25, 2.5), (26, 0.09),
          (29, 2.5), (31, 2.49), (33, 2.49), (35, 2.48), (37, 2.56),
          (38, 0.35), (41, 2.5), (42, 0.46), (45, 2.5), (46, 0.38), (47, 0.22), (48, 0.89), (49, 0.06),
          (50, 0.86), (50, 3.38), (51, 3.93), (52, 3.96),
          (53, 2.55), (55, 2.49), (57, 2.48), (59, 2.49), (61, 3.02),
          (62, 1.51), (63, 1.02), (64, 2.39), (65, 2.1), (66, 0.94), (67, 0.11), (68, 0.95), (69, 0.92),
          (70, 0.26), (70, 3.06), (71, 3.88), (73, 1.06), (74, 0.18), (75, 0.4), (76, 0.08), (77, 0.07))

# The only words that may leave the page: line -> (which word of it, the start of its sha-256). Anything else stays there.
WORDS = {8: (-1, "63bd7065ef1e"), 10: (-1, "176473d73133"), 12: (-1, "8810ad581e59"), 26: (6, "091e60675261"),
         44: (-1, "6d7cbfe8a1ce"), 52: (-1, "1f6f699c7589")}


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """Every line's place in the song with its words, if the page has the right number of lines; and what was wrong if not."""
    table = [Slot(n + beat / 4, 4, "line", ("song", 0), role=f"line {i}") for i, (n, beat) in enumerate(ONSETS)]
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if not lines:
        return table, []
    if len(lines) == len(ONSETS) + 1:           # the page opens with "Artist - Title"
        lines = lines[1:]
    if len(lines) != len(ONSETS):
        return table, [f"the page has {len(lines)} lines, the song {len(ONSETS)}: pictures only"]
    for slot, text in zip(table, lines):
        slot.text, slot.yours = text or None, True
    return table, []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    """Which bar, beat and time each line is sung at. The words are never printed: `words` only marks the lines that lend one."""
    table, notes = slots(lyrics)
    rows = [f"  {s.role:8} {int(s.bar):4d}:{s.bar % 1 * 4:4.2f}  {bar(s.bar):6.2f} s  {len(s.text or ''):3d} letters{'  *' if words and i in WORDS else ''}"
            for i, s in enumerate(table)]
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- pictures of this song's own (strokes in a box of -100..100, y up): role 0 the thing, 1 its detail ------------------------------

_arc, _all = icons.arc, icons.arrange


def _rect(w: float, h: float, x: float = 0, y: float = 0) -> list:
    return [[x - w, y - h], [x - w, y + h], [x + w, y + h], [x + w, y - h], [x - w, y - h]]


def _ray(x: float, y: float, deg: float, a: float, b: float) -> list:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[x + a * c, y + a * s], [x + b * c, y + b * s]]


def _plus(x: float, y: float, r: float) -> list:
    return [[[x - r, y], [x + r, y]], [[x, y - r], [x, y + r]]]


def _stargazer(k: int = 0) -> list:
    """A child and a telescope on its tripod: 0 looking up, 1 bent to the eyepiece, 2 the tube swung higher, 3 arms thrown up."""
    k %= 4
    turn, eye = (38, 38, 58, 58)[k], (22, 6)
    tube = [[-34, -9], [-34, 9], [18, 9], [18, 14], [84, 14], [84, -14], [18, -14], [18, -9], [-34, -9]]
    out = [(1, s) for _, s in _all([(1, tube)], turn=turn, dx=eye[0] + 12, dy=eye[1] + 6)]
    out += [(1, [[-2, -96], [34, 4], [70, -96]]), (1, [[34, 4], [34, -96]])]
    head, neck, hip = (((-62, 28), (-62, 10), (-62, -40)), ((-34, 0), (-46, -12), (-68, -48)), ((-26, -26), (-38, -36), (-64, -56)), ((-66, 30), (-66, 12), (-66, -40)))[k]
    hands = ([[-84, -16], [-62, 2], [-38, -14]], [[-46, -16], [-26, -26], [-6, -14]], [[-40, -38], [-20, -40], [0, -28]], [[-92, 62], [-66, 6], [-40, 62]])[k]
    return out + [(0, _arc(*head, 16, 16, 90, 450, 7)), (0, [list(neck), list(hip)]), (0, [[hip[0] - 16, -96], list(hip), [hip[0] + 16, -96]]), (0, hands)]


def _window(k: int = 0) -> list:
    """A bedroom window: 0 a new moon in it, 1 the moon a pane further on, 2 five stars, joined, 3 the curtains nearly drawn."""
    k %= 4
    out = [(0, [[-62, -76], [-62, 40], [-44, 76], [0, 92], [44, 76], [62, 40], [62, -76]]), (0, [[-80, -76], [80, -76], [80, -90], [-80, -90], [-80, -76]]),
           (0, [[0, 92], [0, -76]]), (0, [[-62, 8], [62, 8]])]
    if k == 2:
        w = [[x * 0.46, y * 0.36 + 34] for x, y in W_STARS]
        return out + [(1, w)] + [(1, s) for x, y in w for s in _plus(x, y, 6)]
    if k == 3:
        return out + [(1, [[s * 62, 40], [s * 30, 10], [s * 16, -72]]) for s in (-1, 1)]
    x, y = ((-30, 44), (30, 46))[k]
    return out + [(1, _arc(x, y, 17, 17, 60, 300, 7) + _arc(x + 8, y, 11, 15, 290, 70, 5))]


def _headstand(k: int = 0) -> list:
    """The child standing on their head to see it the right way up: legs together, then kicking."""
    legs = ([[-10, 88], [0, 14], [12, 88]], [[-44, 72], [0, 14], [40, 80]])[k % 2]
    return [(0, _arc(0, -66, 20, 20, 90, 450, 8)), (0, [[0, -46], [0, 14]]), (0, legs), (0, [[-44, -92], [-30, -52], [0, -38], [30, -52], [44, -92]]), (1, [[-90, -94], [90, -94]])]


def _height_chart(k: int = 0) -> list:
    """Somebody measured against a wall: a small child, half grown, grown up. The marks they have passed stay."""
    k %= 3
    tall = (0.42, 0.68, 0.98)[k]
    out = [(1, [[-44, -96], [-44, 96]]), *[(1, [[-44, y], [-44 + (24 if i % 2 else 14), y]]) for i, y in enumerate((-60, -28, 4, 36, 68))]]
    return out + _all(icons.ICONS["person"].draw((0, 1, 2)[k]), scale=tall, dx=34, dy=-96 + 96 * tall)


def _star_tick(k: int = 0) -> list:
    """A marked paper: 0 a tick, 1 the tick in a ring, 2 a cross."""
    if k % 3 == 2:
        return [(0, [[-70, -70], [70, 70]]), (0, [[-70, 70], [70, -70]])]
    out = [(0, [[-70, 0], [-22, -58], [82, 72]])]
    return out + ([(1, _arc(0, 0, 98, 98, 60, 380, 14))] if k % 3 else [(1, s) for s in _plus(82, 72, 22)])


def _tissue_box(k: int = 0) -> list:
    """A box of tissues: one waiting, then pulled out."""
    out = [(0, [[-84, -80], [-84, -18], [50, -18], [50, -80], [-84, -80]]), (0, [[-84, -18], [-46, 14], [86, 14], [86, -46], [50, -80]]), (0, [[50, -18], [86, 14]])]
    if k % 2:
        return out + [(1, [[-26, 2], [-44, 44], [-20, 60], [-26, 92], [8, 70], [44, 90], [38, 50], [54, 36], [28, 2]])]
    return out + [(1, [[-26, 0], [-34, 28], [-8, 22], [8, 46], [20, 20], [40, 26], [28, 0]])]


def _phases(k: int = 0) -> list:
    """The moon on its way to full: a sliver and a half, then the half fatter. It has not happened yet."""
    k %= 3
    edge = (-34, 6, 44)[k]
    out = [(0, _arc(0, 0, 84, 84, 90, -90, 10) + _arc(0, 0, -edge or 1, 84, -90, 90, 8)[1:])]
    return out + [(1, _arc(0, 0, 84, 84, a, a + 26, 2)) for a in (104, 152, 206)]


def _cogs(k: int = 0) -> list:
    """Two cogs in mesh, a tooth on at the second step."""
    def cog(x, y, r, teeth, turn):
        return [[x + (r if i % 4 in (0, 1) else r * 0.76) * math.cos(math.radians(turn + 90 / teeth * i)),
                 y + (r if i % 4 in (0, 1) else r * 0.76) * math.sin(math.radians(turn + 90 / teeth * i))] for i in range(4 * teeth + 1)]
    t = 22 * (k % 2)
    return [(0, cog(-32, -20, 62, 7, t)), (1, cog(54, 46, 42, 5, 14 - t * 1.4)), (0, _arc(-32, -20, 14, 14, 0, 360, 6)), (1, _arc(54, 46, 9, 9, 0, 360, 5))]


def _palm(k: int = 0) -> list:
    """An open palm with its lines: 0 the long one, 1 all of them."""
    out = [*icons.ICONS["hand"].draw(0), (1, [[-26, -14], [-8, -28], [-6, -54], [-14, -80]])]
    return out + ([(1, [[34, -16], [10, -10], [-12, 4]]), (1, [[-28, -10], [6, -30], [32, -34]])] if k % 2 else [])


ROOFS = [[-100, -60], [-100, 0], [-78, 0], [-78, 34], [-58, 34], [-58, -8], [-40, -8], [-40, 56], [-30, 56], [-30, 92], [-26, 92], [-26, 56], [-14, 56], [-14, 10],
         [6, 10], [6, 40], [16, 52], [26, 40], [26, -4], [46, -4], [46, 66], [54, 66], [54, 88], [58, 88], [58, 66], [68, 66], [68, 18], [100, 18], [100, -60]]


def _city(k: int = 0) -> list:
    """A lakeside skyline at night: 0 dark, 1 its windows lit and the water under it."""
    out = [(0, ROOFS)]
    return out + ([(1, _rect(4, 5, x, y)) for x, y in ((-89, -20), (-68, 10), (-28, 24), (17, 14), (57, 38), (57, 6), (84, -8))] +
                  [(1, [[-90, -76], [-30, -76]]), (1, [[-6, -84], [70, -84]])] if k % 2 else [(1, [[-100, -72], [100, -72]])])


def _watching(k: int = 0) -> list:
    """An eye in the clouds: 0 open, 1 looking down, light falling out of it."""
    cloud = _all(icons.ICONS["cloud"].draw(0), scale=1.0, dy=24)
    eye = _all(icons.ICONS["eye"].draw(0), scale=0.46, dy=22)
    return cloud + [(1, s) for _, s in eye] + ([(1, [[x, -34], [x * 1.7, -96]]) for x in (-44, -15, 15, 44)] if k % 2 else [])


# The five stars. A telescope of this kind shows the world upside down, so for 69 bars they are W_STARS turned round.
W_STARS = ((-92, 42), (-47, -46), (1, 18), (47, -48), (93, 45))
SEEN = tuple((-x, -y) for x, y in W_STARS)
ALL = ((0, 1, 2, 3, 4),)
JOINS = {"none": (), "two": ((1, 3),), "tent": ((1, 2, 3, 1),), "kite": ((0, 1, 3, 0), (3, 4)), "letter": ((0, 1, 3, 4, 0), (1, 2, 3)),
         "bow": ((0, 1, 2, 0), (2, 3, 4, 2)), "all": ALL}


def _five(k: int = 0) -> list:
    """Five stars: 0 loose, 1 joined the wrong way (an envelope), 2 an M, 3 the right way up: a W."""
    stars, joins = (W_STARS, ALL) if k % 4 == 3 else (SEEN, (JOINS["none"], JOINS["letter"], ALL)[k % 4])
    return [(1, [list(stars[i]) for i in run]) for run in joins] + [(0, s) for x, y in stars for s in _plus(x, y, 13)]


MINE = {"stargazer": icons.Icon(_stargazer, 4, {11: 60}, "a child and a telescope: looking up, at the eyepiece, swung higher, arms up"),
        "bedroom_window": icons.Icon(_window, 4, {11: 50}, "a bedroom window at night: the moon, the moon later, five stars, curtains"),
        "headstand": icons.Icon(_headstand, 2, {11: 150}, "a child standing on their head, then kicking"),
        "height_chart": icons.Icon(_height_chart, 3, {11: 90}, "a child against a height chart, half grown, grown up"),
        "star_tick": icons.Icon(_star_tick, 3, {8: 160}, "a tick, the tick in a ring, a cross"),
        "tissue_box": icons.Icon(_tissue_box, 2, {11: 120}, "a box of tissues, then one pulled out"),
        "moon_filling": icons.Icon(_phases, 3, {11: 80}, "the moon filling up: a sliver, a half, nearly full"),
        "meshed_cogs": icons.Icon(_cogs, 2, {11: 110}, "two cogs in mesh, a tooth further on"),
        "palm_lines": icons.Icon(_palm, 2, {11: 110}, "an open palm and its lines"),
        "lake_skyline": icons.Icon(_city, 2, {11: 70}, "a lakeside skyline: dark, then lit"),
        "watching_cloud": icons.Icon(_watching, 2, {11: 100}, "an eye in a cloud, then light falling out of it"),
        "five_stars": icons.Icon(_five, 4, {8: 150}, "five stars: loose, joined wrongly, an M, a W")}
icons.add(MINE, {name: (energy, {"night", *tags}) for name, energy, tags in (
    ("stargazer", 2, ("people", "story")), ("bedroom_window", 1, ("calm", "place")), ("headstand", 3, ("people", "playful")), ("height_chart", 2, ("people", "time")),
    ("star_tick", 3, ("stars",)), ("tissue_box", 2, ("story",)), ("moon_filling", 1, ("calm", "space")), ("meshed_cogs", 3, ("time",)), ("palm_lines", 2, ("story",)),
    ("lake_skyline", 2, ("place",)), ("watching_cloud", 2, ("story",)), ("five_stars", 3, ("stars", "space")))})


# --- the star atlas: any pictogram drawn as a constellation --------------------------------------------------------------------------

def _corners(parts: list, count: int) -> list[tuple]:
    """`count` corners of the drawing's main strokes, spread as far apart as they will go: where its stars sit."""
    at = [tuple(p) for role, stroke in parts if role == 0 for p in stroke] or [tuple(p) for _, stroke in parts for p in stroke]
    out = [max(at, key=lambda p: (p[1], p[0]))]
    while len(out) < min(count, len(set(at))):
        out.append(max(at, key=lambda p: min((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for q in out)))
    return out


def astral(name: str, k: int, colors: tuple, size: float = 270, x: float = 0, y: float = 0, stars: int = 4, each: bool = False, **how) -> list[list[int]]:
    """A pictogram as a star atlas draws it: thin lines, and a star on the corners that make its shape."""
    line, star, detail = colors[0], colors[1], colors[-1]
    parts = icons.ICONS[name].draw(k)
    out = icons.render(parts, SIX if each else (line, detail), size, x, y, each=each, **how)
    dots = [(0, s) for px, py in _corners(parts, stars) for s in _plus(px, py, 9)]
    return out + icons.render(dots, (star,), size, x, y, **how)


def five(join: str, size: float, line: str, star: str, upright: bool = False, y: float = 0, each: bool = False, r: float = 13) -> list[list[int]]:
    """The five stars with one of JOINS drawn between them; `upright` is the way they really are."""
    at = W_STARS if upright else SEEN
    out = icons.render([(0, [list(at[i]) for i in run]) for run in JOINS[join]], (line,), size, 0, y)
    for i, (px, py) in enumerate(at):
        out += icons.render([(0, s) for s in _plus(px, py, r)], (SIX[i] if each else star,), size, 0, y)
    return out


def five_point(size: float, color: str, y: float = 0) -> list[list[int]]:
    """An ordinary five-pointed star, drawn in one line."""
    at = [[(98, 40)[i % 2] * math.cos(math.radians(90 + 36 * i)), (98, 40)[i % 2] * math.sin(math.radians(90 + 36 * i))] for i in range(11)]
    return icons.render([(0, at)], (color,), size, 0, y)


def eyepiece(color: str = "blue", r: float = 326, n: int = 16) -> list[list[int]]:
    """The round edge of what the telescope sees."""
    return art.to_points([_arc(0, 0, r, r, 90, 450, n)], art.COLORS[color], steps=2)


# --- the type: Times Roman, and the ways the title is answered -----------------------------------------------------------------------

def serif(text: str, colors: tuple, height: float, width: float, budget: int, y: float = 0, stars: bool = False) -> list[list[int]]:
    """Words in Times Roman, thinned so that each letter keeps its shape. `stars`: the W is the constellation."""
    out, i = [], 0
    glyphs = m.glyph_strokes(text, "Times Roman", height, 0, width)
    w = []
    for ch, glyph in zip(text, glyphs):
        if ch == " ":
            continue
        color = colors[i % len(colors)]
        i += 1
        if ch == "W" and stars:
            xs, ys = [p[0] for s in glyph for p in s], [p[1] for s in glyph for p in s]
            mx, my, hx, hy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2
            at = [[mx + px / 93 * hx * 0.96, my + py / 48 * hy] for px, py in W_STARS]
            w = art.to_points([at], art.COLORS["white"], steps=2) + art.to_points([s for px, py in at for s in _plus(px, py, 15)], art.COLORS["yellow"], steps=2)
        else:
            out += art.to_points(glyph, art.COLORS[color], steps=2, budget=10 ** 6)
    return art.shift(m.hard_fit(out, budget - len(w)) + w, dy=y)


def two_lines(colors: tuple, budget: int, stars: bool = False, top: float = 150, low: float = 200, y: float = 0) -> list[list[int]]:
    """The title as it would sit on a page: the I on its own, the long word under it."""
    first, second = WORD.split()
    i = serif(first, colors[-1:], top, 100, 12, 150 + y)
    return i + serif(second, colors, low, 318, budget - len(i), -85 + y, stars)


SKY = {1: "loose", 5: "two", 9: "tent", 17: "under", 21: "kite", 25: "ringed", 29: "letter", 33: "wide", 41: "bow", 45: "rays", 53: "asked", 57: "M", 65: "roofs", 73: "rainbow"}


def the_sky(how: str, room: int) -> tuple[list[list[int]], dict, str, str | None]:
    """What answers the sung title: (points, motion, a note, the text if it is one)."""
    turning = {"loose": ("none", 138, "blue", "white", "THE FIVE STARS, loose, turning in the eyepiece"),
               "two": ("two", 142, "blue", "white", "THE FIVE STARS: two of them joined. A line?"),
               "tent": ("tent", 146, "blue", "white", "THE FIVE STARS: three joined. A tent?"),
               "kite": ("kite", 160, "white", "yellow", "THE FIVE STARS: a kite?"),
               "letter": ("letter", 170, "white", "yellow", "THE FIVE STARS: a letter?"),
               "bow": ("bow", 180, "yellow", "white", "THE FIVE STARS: a bow tie?")}
    if how in turning:
        join, spin, line, star, note = turning[how]
        return five(join, 245, line, star) + eyepiece("blue"), {6: spin}, note, None
    if how == "M":
        return five("all", 330, "yellow", "white", r=15) + m.sheets((-250, 250), "blue"), {8: 165}, "THE FIVE STARS, all joined at last: an M?", None
    if how == "roofs":
        return five("all", 170, "white", "yellow", y=170) + icons.icon("lake_skyline", 0, ("yellow", "blue"), 230, 0, -110), {8: 165}, "The M again, over the rooftops: much the same shape", None
    if how == "under":
        return serif(WORD, ("white",), 150, 325, room - 20, -90) + five("none", 120, "blue", "yellow", y=170), {11: 110}, "THE TITLE, under five loose stars", WORD
    if how == "ringed":
        ring = art.to_points([_arc(0, 0, 330, 96, 148, 392, 12)], art.COLORS["blue"], steps=2)
        ring = [[round(p[0] * .97 - p[1] * .2), round(p[0] * .2 + p[1] * .97), p[2], p[3]] for p in ring]
        return serif(WORD, ("yellow",), 150, 290, room - 14, 110) + art.shift(ring, scale=.92, dy=-70), {11: 125}, "THE TITLE, a planet's ring under it", WORD
    if how == "wide":
        return two_lines(("white", "yellow"), room), {11: 130}, "THE TITLE, on two lines, white and gold", WORD
    if how == "rays":
        rays = m.segs([((s * 60, 150 + dy * .3), (s * 320, 150 + dy)) for s in (-1, 1) for dy in (-60, 40, 140)], "blue")
        return two_lines(("yellow",), room - len(rays)) + rays, {11: 128}, "THE TITLE in gold, light thrown from its I", WORD
    if how == "asked":
        dots = [[-60, 20], [-30, 90], [40, 84], [44, 20], [0, -30]]
        q = icons.render([(0, dots), *[(1, s) for px, py in [*dots, [0, -84]] for s in _plus(px, py, 13)]], ("blue", "yellow"), 112, 0, 205)
        return serif(WORD, ("white",), 150, 325, room - len(q), -100) + q, {11: 118}, "THE TITLE, and a question in stars over it", WORD
    if how == "rainbow":
        return two_lines(SIX, room, True), {11: 130}, "THE TITLE in every colour, its W the constellation", WORD
    raise KeyError(how)


# --- the lists: what a telescope sees, on the projector's own clock -------------------------------------------------------------------
# c: the colours, taken in turn (two or three; six at the peak). k: another way round.

ARCS4, ARCS3, SECTOR, MOONS8, THREE, FOUR, BINARY, SOLAR, TWO_CRESCENTS, CORNERS, HALO = 13, 12, 17, 35, 8, 9, 4, 10, 47, 32, 38


def star_trails(c, k=0):
    """Star trails: broken arcs wheeling round the pole, ring outside ring"""
    pics = (ARCS4, m.DASH_RING, ARCS3, ARCS4)
    return [m.spec(pics[(i + k) % 4], "arcs", color=c[i % len(c)], size=(0, 70, 130, 40)[i % 4], rotate=(216, 236, 222, 244)[i % 4], hmove=(0, 180)[k % 2], zoom=(0, 200)[i % 2]) for i in range(8)]


def pull_focus(c, k=0):
    """Pulling focus: a blur of rings closes down to one star, sharp"""
    seq = ((m.RING, "arcs", 0), (m.DASH_RING, "arcs", 60), (m.RING, "arcs", 110), (m.STAR4, "lines", 90), (m.STAR4, "lines", 0), (m.STAR8, "lines", 0))
    seq = seq[::-1] if k % 2 else seq
    return [m.spec(p, g, color=c[i % len(c)], size=z, rotate=(196, 212)[i % 2], zoom=(170, 0)[i % 2]) for i, (p, g, z) in enumerate(seq)]


def twinkle(c, k=0):
    """Twinkling: points of four, eight and twelve, each out before the next"""
    stars = (m.STAR4, m.STAR12, m.STAR8, m.STAR4, m.STAR7, m.STAR8)
    return [m.OFF if i % 4 == 3 else m.spec(stars[(i + k) % 6], color=c[i % len(c)], rotate=(64 - 7 * i) % 65, size=(0, 50, 0, 90)[i % 4], zoom=224, hmove=(0, 200)[k % 2]) for i in range(12)]


def meteors(c, k=0):
    """Meteors: strokes across the dark, one after another"""
    return [m.spec((m.DIAG, m.LINE, m.VEE, m.DIAG)[(i + k) % 4], color=c[i % len(c)], hmove=(238, 222)[i % 2], vmove=(205, 0, 225)[i % 3], rotate=(64, 52, 20, 44)[i % 4], size=(0, 40)[i % 2]) for i in range(8)]


def orrery(c, k=0):
    """An orrery: a sun and its planets, going round"""
    pics = ((m.SUN, 90), (THREE, 0), (MOONS8, 0), (FOUR, 30), (BINARY, 0), (MOONS8, 60))
    return [m.spec(p, "arcs", color=c[i % len(c)], size=z, rotate=(222, 240, 214, 232)[(i + k) % 4], hmove=(0, 195)[k % 2], vmove=(150, 0)[k % 2]) for i, (p, z) in enumerate(pics)]


def finder(c, k=0):
    """The finder: four corners and a cross hunting for the star"""
    seq = ((CORNERS, 0, 0), (m.CROSS, 40, 200), (CORNERS, 70, 215), (20, 0, 0), (CORNERS, 120, 0), (m.STAR4, 0, 0), (m.STAR8, 0, 210), (m.STAR4, 60, 0))
    return [m.spec(p, color=c[i % len(c)], size=z, rotate=(64, 200, 56, 215, 48, 230, 236, 240)[i], hmove=h, vmove=(0, 205)[(i + k) % 2]) for i, (p, z, h) in enumerate(seq)]


def pulsar(c, k=0):
    """A pulsar: a blade of light flung round, a ring on every beat"""
    return [m.spec(m.RING, "arcs", color=c[-1], size=(130, 0)[i % 8 == 4], zoom=200) if i % 4 == 0 else
            m.spec((m.LINE, m.X)[k % 2], color=c[i % len(c)], rotate=(64 - 11 * i) % 65, vmove=(0, 200)[i % 2]) for i in range(8)]


def nebula(c, k=0):
    """A nebula: petals and coils opening through one another"""
    pics = (m.PETALS, m.SWIRL, m.FLOWER, m.SPIRAL, m.BLOOM, m.SWIRL)
    return [m.spec(pics[(i + k) % 6], "arcs", color=c[i % len(c)], rotate=(188, 214, 168, 226)[i % 4], zoom=(170, 0)[i % 2], size=(0, 30)[i % 2]) for i in range(6)]


def dome(c, k=0):
    """The dome: its roof turns, the shutters open"""
    seq = ((SECTOR, "arcs", 0), (m.ARCHES, "arcs", 0), (m.RAILS, "lines", 90), (m.RAILS, "lines", 30), (m.SIDES, "lines", 0), (m.FAN5, "lines", 0), (m.WEDGES, "lines", 0), (m.STAR12, "lines", 0))
    return [m.spec(p, g, color=c[i % len(c)], size=z, rotate=(64, 40, 32, 32, 200, 186, 208, 228)[i], vmove=(0, 190)[(i + k) % 2]) for i, (p, g, z) in enumerate(seq)]


def eclipse(c, k=0):
    """An eclipse: two crescents pass, a corona behind them"""
    seq = ((TWO_CRESCENTS, 0), (m.RING, 40), (m.SUN, 0), (TWO_CRESCENTS, 40), (m.SAW_RING, 0), (m.SUN, 40))
    return [m.spec(p, "arcs", color=c[(i + k) % len(c)], size=z, rotate=(210, 180, 226, 236, 200, 244)[i], zoom=(0, 190)[i % 2]) for i, (p, z) in enumerate(seq)]


def comet_run(c, k=0):
    """Comets: coils with their tails out, crossing"""
    return [m.spec((20, m.SPIRAL, 22, m.SWIRL)[(i + k) % 4], "arcs", color=c[i % len(c)], hmove=(226, 208)[i % 2], vmove=(0, 214)[i % 2], rotate=(64, 236, 200, 244)[i % 4], size=(30, 0)[i % 2]) for i in range(8)]


LISTS = {f.__name__: f for f in (star_trails, pull_focus, twinkle, meteors, orrery, finder, pulsar, nebula, dome, eclipse, comet_run)}
PROGRAM = {"white": m.WHITE, "yellow": m.GOLD, "blue": m.BLUE, "cyan": m.CYAN, "red": m.RED, "green": m.GREEN, "purple": m.VIOLET}


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, 0.75)
        self.lines, self.missed = table, []

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def said(self, i: int | None) -> str | None:
        """The word WORDS allows from line i, or None (no page, or another page)."""
        if i not in WORDS:
            return None
        n, digest = WORDS[i]
        words = [re.sub(r"[^A-Za-z0-9]", "", w) for w in (self.lines[i].text or "").split()]
        word = words[n].upper() if -len(words) <= n < len(words) else ""
        return word if word and hashlib.sha256(word.lower().encode()).hexdigest()[:12] == digest else None

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, line: int | None = None, look: str = "", text: str | None = None, least: float = 0.72):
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

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, line: int | None = None, motion_: dict | None = None, size: float = 285,
             word: bool = False, **how):
        """A picture on its line, drawn as a constellation; with `word`, the word WORDS allows from that line stands under it."""
        said = self.said(line) if word else None
        if said:
            top = astral(name, k, colors, size * 0.62, 0, 130, 3, **how)
            low = serif(said, (colors[1],), 150, min(310, 66 * len(said)), max(12, self.room(bar(n, beat)) - len(top)), -185)
            if len(low) < 0.62 * m.cost(said, "Times Roman"):
                self.missed.append(f"{where(bar(n, beat))}: no room for the word of line {line} to stay legible")
            self.pic(n, beat, f"{what}, and its word", top + low, {11: 120}, line, f"icon:{name}", said, least=0.6)
        else:
            self.pic(n, beat, what, astral(name, k, colors, size, **how), dict(motion_ or icons.ICONS[name].motion), line, f"icon:{name}")

    def sky(self, n: int):
        """The title is sung: the stars, or the title, answer."""
        points, motion_, note, text = the_sky(SKY[n], min(158, self.room(bar(n, SUNG))))
        self.pic(n, SUNG, note, points, motion_, min((i for i, o in enumerate(ONSETS) if o[0] == n), key=lambda i: abs(ONSETS[i][1] - 2.5), default=None), f"sky:{SKY[n]}", text)

    def beams(self, n: float, beat: float, name: str, colors: tuple, beats: float = 2, k: int = 0):
        """One of LISTS, if it can be sent in time; too long a list loses its end, not its rhythm."""
        specs = LISTS[name](tuple(PROGRAM[c] for c in colors), k)
        at, last, what = bar(n, beat), self.last(bar(n, beat)), LISTS[name].__doc__
        while True:
            scenes = G.fit(specs, beats)
            cue = show.program(at, what, scenes)
            if at - show.cue_seconds(cue.commands[:1] if show.is_program(last) else cue.commands) - last.at >= GAP:
                self._add(cue, scenes=scenes, look=f"list:{name}")
                return
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
                return
            specs = specs[:-1]

    def haze(self, n: float, beat: float, name: str, colors: tuple, motion_: dict | None = None):
        """A sheet, fan or cone of beams from the library: few points, for the air."""
        from ..library import get
        cue = get(f"haze:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"Haze: {name.replace('_', ' ')}", cue.points, motion_ or {i: v for i, v in enumerate(cue.cnf or []) if v}, look=f"haze:{name}")

    def air(self, n: float, beat: float, what: str, lines: list, color: str, motion_: dict, more: list = ()):
        """A few long beams of this song's own."""
        self.pic(n, beat, what, m.segs(lines, color) + list(more), motion_, look="air")

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.8)

    def builtin(self, n: int):
        """One of the projector's own animations, two bars long."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=2 * BAR):
            self._add(cue, look=BUILTINS[n])

    def rise(self, n: float, beat: float, beats: float, lit, what: str):
        """An accelerating strobe, ending dark."""
        scenes = G.riser(lit, beats, 0.3, 0.1)
        self._add(show.program(bar(n, beat), what, scenes), scenes=scenes, look="riser")

    def drop(self, n: int, steps: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        scenes = G.fit(steps, beats)
        cue = show.program(bar(n), what, scenes)
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + GAP), f"dark before bar {n}")
        self._add(cue, scenes=scenes, look="drop")


def _burst(a: int, b: int, c: int) -> list[tuple]:
    """First light: the whole sky at once, then its rings going out from the middle."""
    return [m.spec(m.STAR12, color=a, rotate=232), m.spec(m.SUN, "arcs", color=b, rotate=214, zoom=200), m.spec(m.WEDGES, color=a, rotate=240),
            m.spec(m.RING, "arcs", color=c, size=60), m.spec(m.STAR_RING, "arcs", color=b, rotate=226), m.spec(m.STAR12, color=a, rotate=246, zoom=200)]


def _intro(s: Score) -> None:
    """Bars 0-13: the window, the telescope, five loose stars. Deep blue and white."""
    s.dark(-1.0, "dark")
    s.icon(0, 0.3, "bedroom_window", 0, DEEP, "A bedroom window, a new moon in it", 0, {11: 60}, 300)
    s.icon(0, 3.2, "stargazer", 0, ("white", "white", "blue"), "A child, and a telescope on its tripod", 0, {11: 70}, 300)
    s.icon(1, 1.2, "stargazer", 1, ("white", "white", "blue"), "They bend to the eyepiece", 0, {11: 60}, 300)
    s.sky(1)
    s.beams(2, 2, "pull_focus", ("blue", "white"), 4)
    s.icon(3, 2.5, "open_book", 1, DEEP, "A star atlas, open", 2, {11: 110}, 300)
    s.icon(4, 1.5, "magnifier", 0, ICE, "A magnifying glass over it", 2, {11: 140}, 260)
    s.beams(4, 3.6, "star_trails", ("blue", "white"), 4)
    s.sky(5)
    s.haze(6, 2, "light_sheet_sweep", ("blue",))
    s.icon(7, 2.5, "question", 0, ("white", "white", "yellow"), "A question mark, drawn in stars", 4, {8: 150}, 300)
    s.icon(8, 1.5, "thinking_head", 1, DEEP, "Somebody thinking, a coil in their head", 4, {11: 110}, 290)
    s.beams(8, 3.7, "star_trails", ("blue", "blue", "white"), 4, 1)
    s.sky(9)
    s.haze(10, 2, "searchlights", ("blue", "white"))
    s.icon(11, 2.5, "tucked_in", 1, DEEP, "Asleep under the window", 6, {11: 80}, 290)
    s.icon(12, 1.6, "cloud_house", 2, ICE, "In their head: a house on a cloud", 6, {11: 90}, 290)
    s.icon(13, 0.5, "stargazer", 2, ("white", "yellow", "blue"), "Up again, the tube swung higher", 6, {11: 80}, 310)


def _verse_one(s: Score) -> None:
    """Bars 14-29: a line every four bars, and the sky between them."""
    W, B, Y = m.WHITE, m.BLUE, m.GOLD
    s.drop(14, _burst(W, B, Y), 2.6, "DROP: first light. The whole sky at once")
    s.icon(14, 2.7, "height_chart", 0, SILVER, "A child against a height chart", 8, {8: 175})
    s.icon(15, 0.4, "height_chart", 1, SILVER, "Half grown", 8, {8: 185})
    s.icon(15, 2.1, "height_chart", 2, SILVER, "Grown up, still at it", 8, {8: 195})
    s.icon(16, 0.3, "hourglass", 2, LAMP, "An hourglass", 8, {8: 175}, 300, word=True)
    s.beams(16, 2.05, "eclipse", ("white", "blue", "yellow"), 1.95)
    s.beams(17, 0, "comet_run", ("white", "blue"), 2.4)
    s.sky(17)
    s.icon(18, 1.9, "bed", 1, ICE, "Sat bolt upright in bed", 10, {8: 170})
    s.icon(19, 0.0, "eye", 0, SILVER, "An eye, wide open", 10, {11: 150}, 300, word=True)
    s.beams(19, 2.1, "star_trails", ("white", "blue", "yellow"), 2)
    s.beams(20, 0, "meteors", ("white", "blue"), 2)
    s.logo(20, 2, "knot_viewfinder", ("white", "blue"), {8: 175})
    s.beams(21, 0, "finder", ("blue", "white"), 2.4)
    s.sky(21)
    s.icon(22, 1.4, "star_tick", 0, LAMP, "A tick, drawn in stars", 12, {8: 170}, 300)
    s.icon(22, 3.2, "star_tick", 1, SILVER, "Ringed: full marks", 12, {8: 190}, 300)
    s.icon(23, 1.5, "star_tick", 2, SILVER, "A cross, which never happens to them", 12, {6: 190}, 280, word=True)
    s.beams(23, 3.3, "pulsar", ("yellow", "white", "blue"), 3)
    s.beams(24, 2, "orrery", ("yellow", "white", "blue"), 2)
    s.beams(25, 0, "pull_focus", ("white", "yellow"), 2.4)
    s.sky(25)
    s.icon(26, 1.9, "scales", 0, SILVER, "A pair of scales, level", 14, {11: 120}, 300)
    s.icon(26, 3.5, "scales", 1, LAMP, "They tip", 14, {8: 160}, 300)
    s.icon(27, 1.2, "thumbs_up", 1, LAMP, "A thumb up: fair enough", 14, {11: 170}, 290)
    s.beams(27, 3.0, "dome", ("white", "blue", "yellow"), 3)
    s.logo(28, 2.2, "knot_badge", ("white", "yellow"), {8: 180})
    s.beams(29, 0.2, "comet_run", ("blue", "white"), 2.4)
    s.sky(29)


def _hook_two(s: Score) -> None:
    """Bars 30-37: the hook over drums, then without them. The chart, the globe, the stair."""
    s.beams(30, 1.6, "orrery", ("white", "blue", "yellow"), 2, 1)
    s.beams(31, 0, "star_trails", ("white", "blue"), 2, 1)
    s.icon(31, 2.5, "open_book", 3, SILVER, "The atlas again: something comes off the page", 16, {11: 130}, 310)
    s.icon(32, 0.5, "round_the_world", 0, ICE, "The whole world, turning", 16, {8: 165}, 290)
    s.beams(32, 2.2, "nebula", ("white", "blue", "yellow"), 2)
    s.beams(33, 0, "finder", ("white", "yellow"), 2.4, 1)
    s.sky(33)
    s.beams(34, 1.6, "eclipse", ("yellow", "white", "blue"), 2, 1)
    s.beams(35, 0, "meteors", ("white", "yellow"), 2, 1)
    s.icon(35, 2.5, "stairway", 0, ICE, "A stair, up to a cloud", 18, {11: 100}, 310)
    s.icon(36, 0.3, "stairway", 1, ("white", "yellow", "blue"), "The drums stop: the child is on it", 18, {11: 70}, 310)
    s.icon(36, 2.0, "stairway", 2, ("white", "yellow", "blue"), "At the top, reaching", 18, {11: 90}, 315)
    s.rise(37, 0, 2.3, lambda i: m.spec((m.STAR4, m.RING, m.STAR8)[i % 3], ("lines", "arcs", "lines")[i % 3], color=(m.WHITE, m.BLUE, m.GOLD)[i % 3],
                                        size=max(0, 150 - 40 * i), rotate=(200, 230)[i % 2]), "RISER: a star coming nearer on the swell")


def _verse_two(s: Score) -> None:
    """Bars 38-53: a quarrel, then the drive home. White and gold; red while tempers last."""
    W, B, Y, R = m.WHITE, m.BLUE, m.GOLD, m.RED
    s.drop(38, _burst(Y, W, R), 2.2, "DROP: white and gold, and a little red")
    s.icon(38, 2.3, "scribble", 0, ("red", "white", "red"), "Nerves: a tangle", 20, {6: 210}, 300)
    s.icon(39, 0, "mood_face", 0, TEMPER, "A cross face", 20, {11: 190}, 290)
    s.beams(39, 1.8, "pulsar", ("red", "white", "yellow"), 2.2, 1)
    s.haze(40, 0.4, "scissor_planes", ("yellow", "white"))
    s.beams(40, 2.2, "comet_run", ("white", "yellow"), 1.8, 1)
    s.beams(41, 0, "twinkle", ("yellow", "white"), 2.4, 1)
    s.sky(41)
    s.icon(42, 1.6, "boomerang", 0, TEMPER, "A boomerang, thrown", 22, {6: 200}, 310)
    s.icon(42, 3.2, "boomerang", 1, TEMPER, "It turns", 22, {8: 180}, 310)
    s.icon(43, 0.8, "boomerang", 2, ("yellow", "white", "red"), "And comes back to whoever threw it", 22, {6: 225}, 310)
    s.beams(43, 2.6, "dome", ("yellow", "white", "red"), 3.4, 1)
    s.logo(44, 2, "knot_diamond", ("white", "yellow"), {7: 150, 8: 205})
    s.beams(45, 0, "orrery", ("yellow", "white"), 2.4)
    s.sky(45)
    s.icon(46, 1.6, "thinking_head", 1, SILVER, "Trying to remember what it was about", 24, {8: 170}, 300)
    s.icon(46, 3.1, "question", 1, LAMP, "No idea", 24, {8: 190}, 300)
    s.icon(47, 0.7, "tissue_box", 0, SILVER, "A box of tissues", 25, {11: 140}, 290)
    s.icon(47, 2.3, "tissue_box", 1, SILVER, "One is pulled out", 25, {8: 180}, 300)
    s.icon(48, 0.3, "teardrop", 1, ICE, "A tear, landing", 25, {11: 170}, 280)
    s.icon(48, 2.4, "shooting_star", 4, LAMP, "A shooting star", 26, {8: 170}, 310, word=True)
    s.icon(49, 0.6, "moon_filling", 0, ("white", "yellow", "blue"), "The moon, not full yet", 27, {11: 120}, 290)
    s.icon(49, 2.0, "moon_filling", 2, ("white", "yellow", "blue"), "But on its way", 27, {8: 165}, 300)
    s.icon(49, 3.6, "compass", 1, LAMP, "Something inside that knows the way", 27, {6: 190}, 290)
    s.icon(50, 1.4, "car_front", 2, SILVER, "Headlamps coming on", 28, {8: 170}, 310)
    s.icon(50, 3.2, "road", 0, ("white", "yellow", "yellow"), "The road", 29, {8: 175}, 310)
    s.icon(51, 0.7, "lit_house", 1, LAMP, "Home, a light left on", 29, {11: 120}, 300)
    s.icon(51, 2.5, "embrace", 1, LAMP, "Arms", 29, {8: 160}, 300)
    s.icon(52, 0.3, "smoke_plume", 3, ("white", "yellow", "blue"), "Smoke, and a ring of it", 30, {11: 210}, 300)
    s.icon(52, 1.9, "loudhailer", 1, TEMPER, "Shouting", 30, {8: 185}, 300)
    s.beams(52, 3.6, "nebula", ("white", "blue"), 1.6, 1)
    s.icon(53, 1.0, "open_book", 1, SILVER, "The atlas, once more", 31, {8: 170}, 300)
    s.sky(53)


def _hook_three(s: Score) -> None:
    """Bars 54-61: the five stars join up, wrongly for the last time."""
    s.beams(54, 1.6, "star_trails", ("yellow", "white", "blue"), 2, 1)
    s.beams(55, 0, "twinkle", ("yellow", "white", "blue"), 2)
    s.icon(55, 2.5, "magnifier", 0, SILVER, "Closer, with the glass", 33, {8: 185}, 290)
    s.icon(56, 0.4, "eye", 1, SILVER, "An eye, following", 33, {11: 170}, 300)
    s.beams(56, 2.1, "pull_focus", ("white", "yellow", "blue"), 2, 1)
    s.beams(57, 0, "finder", ("yellow", "white", "blue"), 2.4)
    s.sky(57)
    s.beams(58, 1.6, "comet_run", ("yellow", "white"), 2.4)
    s.haze(59, 0.6, "fan_swing", ("blue", "white"))
    s.icon(59, 2.5, "stargazer", 0, ("white", "yellow", "blue"), "The child, baffled", 35, {11: 100}, 310)
    s.icon(60, 0.4, "headstand", 0, ("white", "yellow", "blue"), "The drums stop: what if you stand on your head?", 35, {11: 80}, 300)
    s.icon(60, 2.0, "headstand", 1, ("white", "yellow", "blue"), "Legs kicking", 35, {11: 130}, 300)
    s.pic(61, 0.2, "Upside down, in the eyepiece, the M", five("all", 240, "yellow", "white") + eyepiece("blue"), {11: 100}, 35, "sky:M again")


def _verse_three(s: Score) -> None:
    """Bars 62-69: strings, gold, and a name in lights."""
    W, B, Y = m.WHITE, m.BLUE, m.GOLD
    s.drop(62, [m.spec(m.IRIS, "arcs", color=Y, rotate=206), m.spec(m.SAW_RING, "arcs", color=W, rotate=222), m.spec(m.SUN, "arcs", color=Y, rotate=236, zoom=190),
                m.spec(m.SAW_RING, "arcs", color=B, rotate=208, size=60)], 1.6, "DROP: strings. Everything starts to turn")
    s.icon(62, 1.7, "meshed_cogs", 0, LAMP, "Cogs in mesh: back to work", 37, {6: 165}, 300)
    s.icon(62, 3.4, "meshed_cogs", 1, LAMP, "A tooth on", 37, {6: 195}, 300)
    s.icon(63, 1.3, "crystal_ball", 1, SILVER, "A crystal ball, a star in it", 38, {8: 185}, 290)
    s.icon(63, 3.0, "palm_lines", 1, LAMP, "An open palm, and its lines", 38, {8: 180}, 310)
    s.beams(64, 0.7, "nebula", ("yellow", "white", "blue"), 1.9)
    s.icon(64, 2.6, "lake_skyline", 1, ("yellow", "white", "white"), "A skyline, its windows lit", 39, {8: 170}, 315)
    low = icons.render([(0, [[-100, -30], [-60, -30], [-60, 10], [-30, 10], [-30, 60], [-10, 60], [-10, -10], [30, -10], [30, 40], [60, 40], [60, -30], [100, -30]])], ("yellow",), 260, 0, -120)
    s.pic(65, 1.6, f"Credit: {CREDIT} in lights over the roofs", serif(CREDIT, ("white",), 130, 330, 158 - len(low), 130) + low, {11: 105}, 39, "credit", CREDIT)
    s.sky(65)
    s.icon(66, 1.5, "alarm_clock", 1, LAMP, "Seven o'clock", 41, {11: 215}, 300)
    s.icon(66, 3.2, "television", 2, SILVER, "The television on", 41, {8: 175}, 290)
    s.icon(67, 0.8, "watching_cloud", 0, ICE, "An eye in the clouds", 42, {8: 160}, 310)
    s.beams(67, 2.6, "pulsar", ("red", "white", "yellow"), 1.8)
    s.icon(68, 0.4, "telephone", 2, SILVER, "A telephone rings, and rings", 42, {8: 205}, 300)
    s.pic(68, 1.8, "The telephone, too hot to hold", astral("telephone", 0, ("white", "yellow", "yellow"), 190, 0, -140, 2) + icons.icon("flame", 3, ("red", "yellow"), 150, 0, 170), {11: 200}, 43, "icon:telephone")
    s.icon(68, 3.4, "flame", 1, ("red", "yellow", "yellow"), "Only the flame", 43, {8: 200}, 310)
    said = s.said(44)
    star = five_point(150 if said else 250, "yellow", 130 if said else 0)
    if said:
        s.pic(69, 1.2, "A star, and its word", star + serif(said, ("white",), 170, 310, max(20, s.room(bar(69, 1.2)) - len(star)), -170), {11: 125}, 44, "star", said)
    else:
        s.pic(69, 1.2, "A star, light all round it", star + m.rays_round(10, "white", 262, 335), {6: 190}, 44, "star")


def _peak(s: Score) -> None:
    """Bars 70-77: every colour. The telescope is turned the right way up, and the M is a W."""
    R = ("red", "yellow", "green", "cyan", "blue", "purple")
    s.drop(70, [m.spec(p, g, color=c, rotate=r, zoom=z) for p, g, c, r, z in
                ((m.STAR12, "lines", m.WHITE, 238, 0), (m.PETALS, "arcs", m.OWN, 226, 190), (m.WEDGES, "lines", m.RED, 244, 0), (m.STAR_RING, "arcs", m.GOLD, 214, 0),
                 (m.SUN, "arcs", m.GREEN, 236, 200), (m.STAR12, "lines", m.OWN, 250, 0))], 1.5, "PEAK: every colour at once")
    s.pic(70, 1.7, "THE FIVE STARS: the M. Then a hand on the tube, and it starts to go over", five("all", 300, "white", "yellow", each=True, r=16), {6: 205}, 45, "sky:turning")
    s.pic(71, 0.2, "THE RIGHT WAY UP: it was a W all along", five("all", 300, "white", "yellow", upright=True, each=True, r=16) + m.rays_round(12, "white", 295, 338), {8: 180}, 46, "sky:turning")
    s.icon(71, 2.0, "rings", 1, LAMP, "Two rings", 46, {8: 190}, 300, each=True)
    s.beams(71, 3.75, "comet_run", R, 1.6, 1)
    s.icon(72, 1.5, "winged_heart", 0, LAMP, "A heart with wings", 47, {8: 175}, 310, each=True)
    s.icon(72, 2.9, "winged_heart", 1, LAMP, "It flaps", 47, {8: 195}, 320, each=True)
    s.beams(73, 0.7, "nebula", R, 2, 1)
    s.sky(73)
    s.icon(74, 1.9, "crown", 1, LAMP, "A crown, and nobody else's", 49, {8: 200}, 300, each=True)
    s.beams(74, 3.65, "eclipse", R, 2.1)
    s.icon(75, 1.7, "parent_and_child", 2, LAMP, "A family", 50, {8: 200}, 300, each=True)
    s.logo(75, 3.4, "knot_rainbow", SIX, {8: 210})
    s.beams(76, 1.2, "dome", R, 1.8, 1)
    s.beams(76, 3, "comet_run", R, 2)
    word = s.said(52)
    top = five("all", 170 if word else 310, "white", "yellow", upright=True, y=150 if word else 0, each=True)
    if word:
        s.pic(77, 1.3, "The W, and the word it was for", top + serif(word, SIX, 160, 320, max(20, s.room(bar(77, 1.3)) - len(top)), -140), {11: 125}, 52, "sky:W", word, least=.6)
    else:
        s.pic(77, 1.3, "The W, wide as the wall", top + m.radial(10, SIX, 330, 220), {8: 175}, 52, "sky:W")


def _sweep(s: Score) -> None:
    """Bars 78-85: nobody sings. The telescope sweeps the room: beams and nothing else."""
    W, B, Y = m.WHITE, m.BLUE, m.GOLD
    s.drop(78, _burst(W, B, Y), 2, "DROP: only the drums are left, and only beams")
    s.beams(78, 2, "pulsar", ("white", "blue"), 2)
    s.haze(79, 0, "beam_sweep", ("blue", "white"))
    s.haze(79, 2, "fan_swing", ("white", "blue"), {8: 200})
    s.beams(80, 0, "meteors", ("white", "blue"), 2)
    s.haze(80, 2, "three_planes", ("yellow", "white", "blue"))
    s.haze(81, 0, "double_helix", ("blue", "white"))
    s.beams(81, 2, "star_trails", ("white", "blue"), 2)
    s.haze(82, 0, "scissor_planes", ("white", "yellow"))
    s.air(82, 2, "Haze: the telescope's own beam, swinging round the room", [((-60, -330), (-20, 330)), ((60, -330), (20, 330)), ((-330, 0), (330, 0))], "white", {6: 200})
    s.haze(83, 0, "sunburst_breathe", ("yellow", "white"), {6: 190})
    s.beams(83, 2, "dome", ("yellow", "white", "blue"), 2)
    s.haze(84, 0, "gateway", ("blue", "white"), {8: 195})
    s.haze(84, 2, "helix_storm", ("white", "blue"))
    s.beams(85, 0, "pulsar", ("yellow", "white", "blue"), 2, 1)
    s.haze(85, 2, "searchlights", ("yellow", "white"), {8: 205})


def _outro(s: Score) -> None:
    """Bars 86-96: the other constellations, the thanks, the title, the window."""
    s.builtin(86)
    s.builtin(88)
    s.beams(90, 0, "orrery", ("yellow", "white", "blue"), 2)
    s.logo(90, 2, "knot_halo", ("white", "yellow"), {8: 160})
    s.pic(91, 1.0, f"Credit: {CREDIT}, white and gold", serif("KANYE", ("white", "yellow"), 150, 310, 76, 110) + serif("WEST", ("white", "yellow"), 150, 260, 76, -120), {11: 120}, None, "credit", CREDIT)
    s.pic(92, 3.0, "THE TITLE, and its W is the constellation", two_lines(("yellow",), 156, True), {11: 110}, None, "title", WORD)
    s.icon(94, 1.0, "bedroom_window", 2, ("blue", "white", "yellow"), "The window again, and the W in it", None, {11: 60}, 310)
    s.icon(95, 0.0, "bedroom_window", 3, ("blue", "white", "white"), "The last kick: the curtains", None, {11: 50}, 310)
    s.dark(bar(96, 0.4), "lights out")


SCORE = (_intro, _verse_one, _hook_two, _verse_two, _hook_three, _verse_three, _peak, _sweep, _outro)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    from .. import library                  # noqa: F401  (loading it registers the pictures other songs drew; not at the top: it loads this file)
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, lyrics: str | None = None, first: float = 0, last: float = END, tile: int = 200, cols: int = 9) -> str:
    """Every frame of the show from bar `first` to `last`, straight from the cues (the lists are only named)."""
    from PIL import Image, ImageDraw
    todo = [c for c in cues(lyrics) if bar(first) - 1.1 <= c.at < bar(last)]
    img = Image.new("RGB", (cols * tile, -(-len(todo) // cols) * (tile + 26)))
    d, k = ImageDraw.Draw(img), tile / 720
    for i, c in enumerate(todo):
        ox, oy = i % cols * tile, i // cols * (tile + 26)
        for a, b in zip(c.points or [], (c.points or [])[1:]):
            if b[2]:
                d.line([ox + (a[0] + 360) * k, oy + (360 - a[1]) * k, ox + (b[0] + 360) * k, oy + (360 - b[1]) * k], fill=art.PREVIEW_RGB[b[2]], width=2)
        t = (c.at - BAR0) / BEAT
        d.rectangle([ox, oy, ox + tile - 1, oy + tile + 25], outline=(50, 50, 60))
        d.text((ox + 3, oy + tile), f"{int(t // 4)}:{t % 4:.1f} {len(c.points or [])}p {c.motion[:22]}\n{c.label[:34]}", fill=(210, 210, 210), spacing=1)
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    pasted = "" if "--ours" in sys.argv else None
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--slots" in sys.argv:
        print(slot_report(pasted, words=True))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(args[0], pasted, *map(float, args[1:3])))
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
