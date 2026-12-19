"""Let It Loose by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/let-it-loose.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/let-it-loose-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 137.991 BPM, the first downbeat at 0.229 s, so bar n starts at 0.229 + 1.73924 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts its first beat at 0.229 s, with a downbeat score of 5.1 on that beat
against 0.0, 0.4 and 1.3 for the other three; the bass comes in exactly on the bar line of bar 24 (41.97 s) after
twenty-three bars with almost none, dips for exactly one bar at bars 39 and 87 (the bar before a drop), stops dead on
bar 56 (97.6 s) and bar 96 (167.2 s), and is back on bars 40, 76 and 88: every one a multiple of four bars from bar 0.
It is not double or half time: a house kick on every beat, the hi-hats on the off-beats. The analysis agrees (137.991,
0.229).

THE SONG, as whole bars: a house edit built on a sung sample of an old rock-and-soul record (the Rolling Stones' song
of the same name). Its vocal is one sung passage of five phrases, used twice note for note (the voice band of bars
15-23 against bars 63-71 correlates 0.88-0.98 bar for bar), and its last phrase, the hook, chopped out and dropped back
in at the end of every eight bars of the drops (its chroma matches the hook at 0.60-0.63; nothing else in the song
comes near):

    bars   0-7   intro: pads, no beat
    bars   8-15  the beat starts without its bass; the voice comes in on the last beat of bar 15
    bars  15-23  THE SUNG PASSAGE: five phrases (the stranger, the face, the night, the tears, the hook), hats in
    bars  24-39  DROP 1: the bass in; the hook dropped back in at bar 31; bar 39 no bass, a vocal swell
    bars  40-55  DROP 2: the hook again at bar 47; bars 48-55 no voice at all
    bars  56-63  BREAKDOWN: the bass gone, the beat thin: THE HAZE SECTION (from bar 55, beat 3)
    bars  63-71  the sung passage again, over the thin beat
    bars  72-75  the bass climbs back under the hook's chop, no hats: the build into drop 3
    bars  76-87  DROP 3: the hook at bar 79; bar 87 no bass, the swell again
    bars  88-95  DROP 4, THE PEAK: the hook a last time at bar 95
    bars  96-111 outro: no bass, a slow synth swell to the end; the song stops at 195.4 s

THE STORY the pictures tell: a night that has been held in too tight, and lets go.
  * THE MOTIF is A KNOT (a rope knot, `loose_knot`, and the A-Knot is a knot too): pulled tight in the intro, it comes
    looser on every drop: loosening, the A-Knot under it, in twelve beams, blue and white (drop 1); a loose open loop
    with the A-Knot inside it, in sixteen gold and red beams (drop 2); untied and flying free, in twenty red, gold and
    white beams (drop 3); untied in every colour, in twenty-four beams (the peak). Between drops it loosens a step on
    the hook of each sung passage, and at the end it lies untied on the floor under the sunrise: the answer to the
    tight knot under the moon at the start.
  * The sung passage is scored literally, and the second time the story has moved on: the stranger (friends waving
    at him; then three strangers, the friends gone); the face (a face turning away; then a figure walking out of a
    door); the night (confetti falling under the moon; then rain falling from a storm cloud); the tears (a tear hidden
    behind sunglasses; then the tear falling and splashing); the hook (the title word, see below).
  * THE TITLE WORD, LOOSE, comes back six times and never looks the same twice (`the_word`): white on a slack rope;
    blue in a ring of white rays; gold between the rope's two loose ends; red, its letters set loose across the wall;
    white over a balloon let go; a colour a letter in a rainbow burst at the peak. Then the whole title in the
    credits.
  * The drops are the night out letting go: a popper bursting, a pint raised and tipped, confetti, a balloon let go,
    birds flying, the projector's own bats (drop 1, the night), its galloping horse (drop 3, let loose) and, in the
    outro, its dove (flown free).
  * Bars 55-63 are THE HAZE SECTION: eight and a half bars with no picture and no word, only beams in the air, cyan
    and blue: one beam sweeping the room, a ceiling and a floor, scissoring planes, a corridor of triangles, a double
    helix, a swinging fan, a rolling swell, a vortex, a storm of helices, a portal.

ITS OWN LOOK, what sets it apart from the other songs: the palette is THE BLUES (midnight blue and violet, the amber of
a bar's last lamp, whisky gold and red, then white for the release: blue is the home colour, the other colours visit);
the lettering is Cursive, a hand-written note, always one colour and always sitting on a slack rope (plain Futural
where the wire has no room for it, and for the credits); the signature effect family is KNOTS AND LOOSE ENDS: torus
knots and trefoils of light (`geo:trefoil`, `geo:torus_3_7`, `geo:infinity_flip`), beam lists that whip like a
rope's free end (`whip`), and bundles of beams knotted at the floor and splaying loose (`untie`).
  * the A-Knot in many forms, never the same look twice: drawing itself in (intro); in a gradient (intro); under the
    loosening knot (drop 1); in a badge (drop 1); inside the loose loop (drop 2); in a target (drop 2); on the wall
    framed (the build into drop 3); in a diamond (drop 3); in every colour (the peak); echoing (the outro); the plain
    mark at the very end;
  * the projector's own animations, full size: its bats (drop 1), its galloping horse (drop 3), its dove (outro);
  * line looks from the library that the last songs did not lean on (see the labels: knots, crackle, a pulse grid, a
    vortex, a corridor of triangles, a rolling swell, ...).
  * HAZE: the breakdown is the haze section; each drop gets a haze sweep between its pictures on a 1-in-3 draw seeded
    by the song and the drop's bar (`hazy`): this time drop 3.

COLOUR, a plan per section: cyan and violet (the intro: the night); gold and cyan (the beat starts: a lamp in the
dark); violet and gold (the sung passage); blue and white (drop 1: the first letting go); gold and red (drop 2: whisky
and neon); cyan and blue (the haze); violet and red (the passage again: the tears); red and white (the build); red,
gold and white (drop 3); THE WHOLE RAINBOW only from bar 88 (PEAK); gold and white for the dawn and the credits.

CREDITS: MPH, then the title, LET IT LOOSE, for two bars each over the dawn; the plain A-Knot; dark before the song
stops.

Where the words go was measured on the song: the harmonic part of the mix, band-passed to the voice (350-2500 Hz),
less a share of the sides, per quarter beat on the grid, and the sung notes with a pitch tracker. The phrases are
placed on their first clear onset (good to about a quarter of a beat). The lyrics page is the whole record; this edit
sings only its chorus block, so the lines are taken by their place on the page (PAGE): which line is which phrase is
the uncertain part (the edit's phrases were matched to the page's chorus by their order and length, not by ear), and
the user's review notes settle it. `.venv/bin/python -m shows.tracks.let_it_loose --slots --no-words` prints where each
line lands without its words.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from dataclasses import replace
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, RED, VIOLET, WHITE, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import let_it_loose as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Let It Loose"
ARTIST = "MPH"
CREDITS = ("MPH",)
CREDIT_TITLE = "LET IT LOOSE"
AUDIO = "music/let-it-loose.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "let-it-loose-lyrics.txt"
DURATION = 195.376

BPM = 137.991
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.229                    # the first downbeat: the kick grid's first beat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: the night, the knot pulled tight"), (8, "the beat starts: a lamp in the dark"),
    (15.875, "the sung passage: the stranger, the face, the night, the tears"), (24, "DROP 1: the knot loosening"),
    (40, "DROP 2: whisky and neon, the loose loop"), (55.5, "breakdown: THE HAZE SECTION"),
    (63.875, "the sung passage again: the tears"), (72, "the build: red and white"), (76, "DROP 3: untied, let loose"),
    (88, "THE PEAK: RAINBOW, flying free"), (96, "outro: the dawn, the rope on the floor"), (103.5, "credits")]
DROPS = (24, 40, 76, 88)                     # bars whose downbeat lands out of the dark
PEAK = 88                                    # the rainbow waits for this bar
BLACKOUT = 0.72
HAZE_ODDS = 1 / 3                            # each drop gets a haze sweep between its pictures on this chance
HAZE_BARS = (55.5, 63.875)                   # the haze section: beams in the haze, no picture, no word
C_BARS = (15, 63)                            # the sung passage, each pass (from the bar before its first word)
PROGS = ((28, 0.0), (81, 0.0), (98, 2.0))    # where the projector's own animations play (two bars each)


def hazy(drop: int) -> bool:
    """Whether drop `drop` (its bar) gets a haze sweep: a 1-in-3 draw, the same every build (seeded by song and bar)."""
    return random.Random(f"{TITLE}:{drop}").random() < HAZE_ODDS


WORD = TITLE.split()[-1].upper()              # the title word: the hook, every time it comes round
OWN_WORDS = (WORD, CREDIT_TITLE)              # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word, first 8 hex: not spelt out here).
# The house guard against swearing and slurs.
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc",
           "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)) of each phrase.
C_ROWS = ((0, 3.5, 4.0, 16), (2, 1.0, 6.0, 17), (4, 1.75, 4.0, 18), (6, 2.75, 6.0, 19), (8, 1.25, 2.5, 20))  # from C_BARS
ONSETS = {
    **{f"c{p}": [(n + dn, b, s, k) for dn, b, s, k in C_ROWS] for p, n in enumerate(C_BARS)},
    "s": [(n, 1.25, 2.5, 20) for n in (31, 47, 79, 95)],                       # the hook, chopped into the drops
}
UNDER = ("the hook's low chop every two bars of the drops is scored as beams",
         "the vocal swells in bars 39 and 87 are scored as the risers into drops 2 and 4")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 2: whisky and neon, the loose loop' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung phrase the show scores, in time order."""
    out = [Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}.{k}")
           for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)]
    return sorted(out, key=lambda s: s.bar)


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}.{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/let-it-loose-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about the page. The page has no section headers and is the whole
    record; its lines are dealt by their place on the page (PAGE), the second pass and the chopped hooks sharing the
    lines of the first, and the lines this edit does not sing are noted (as one note). lyrics: the pasted text
    ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    rest = [k for k in range(len(lines)) if k not in set(PAGE.values())]
    notes = [f"{len(rest)} line(s) of the page are not scored as lines here (not shown)"] if rest else []
    return out, notes + list(UNDER)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':8} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in table:
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:8} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   {PAGE[s.role] + 1:4d}  "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def _hash(word: str) -> str:
    return hashlib.md5(word.lower().encode()).hexdigest()[:8]


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or _hash(w) in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default; a hyphenated word counts as two), clean, or None."""
    words = [w for w in re.split(r"[\s\-]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons.arc


def _boxed(parts: list) -> list:
    """A drawing centred and scaled into the kit's box (-100..100 both ways), as every shared picture is."""
    xs = [x for _, st in parts for x, _ in st]
    ys = [y for _, st in parts for _, y in st]
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    scale = min(1.0, 98 / max(max(xs) - cx, max(ys) - cy))
    return [(r, [[round((x - cx) * scale, 1), round((y - cy) * scale, 1)] for x, y in st]) for r, st in parts]


def _trefoil(s: float, n: int = 22, cut: float = 0.5) -> list:
    """An overhand knot: the trefoil curve opened at the bottom, so its two ends hang free."""
    out = []
    for i in range(n + 1):
        t = cut + (2 * math.pi - 2 * cut) * i / n - math.pi / 2
        out.append([s * (math.sin(t) + 2 * math.sin(2 * t)), s * (math.cos(t) - 2 * math.cos(2 * t))])
    return out


def loose_knot(k: int = 0) -> list:
    """A rope knot coming loose: 0 pulled tight, the rope taut either side (tension marks); 1 loosening, the ends
    sagging; 2 a loose open loop, the ends slack; 3 untied, the rope flying free in a wave, its end whipping."""
    k %= 4
    if k == 0:
        core = _trefoil(17, 26, 0.45)
        a, b = core[0], core[-1]
        rope = [[-100, a[1] - 4], [a[0] - 20, a[1] - 2], *core, [b[0] + 20, b[1] - 2], [100, b[1] - 4]]
        return _boxed([(0, rope), (1, [[-80, a[1] + 14], [-80, a[1] - 14]]), (1, [[80, b[1] + 14], [80, b[1] - 14]]),
                       (1, [[-66, a[1] + 10], [-66, a[1] - 10]]), (1, [[66, b[1] + 10], [66, b[1] - 10]])])
    if k == 1:
        core = _trefoil(26, 26, 0.55)
        a, b = core[0], core[-1]
        return _boxed([(0, [[a[0] - 70, a[1] - 40], [a[0] - 40, a[1] - 30], *core, [b[0] + 40, b[1] - 30], [b[0] + 70, b[1] - 40]])])
    if k == 2:
        loop = _arc(0, 20, 60, 56, 250, -70, 16)
        return _boxed([(0, [[-96, -80], [-60, -70], [-30, -50], *loop, [34, -54], [70, -78], [98, -70]]),
                       (1, [[-40, -40], [-20, -36]])])
    wave = [[-100 + 200 * i / 16, 30 * math.sin(math.pi * 3 * i / 16) + 8 * i / 16] for i in range(17)]
    return _boxed([(0, wave), (1, _arc(100, 0, 22, 34, 120, 60, 3)), (1, _arc(100, 0, 40, 58, 125, 55, 3)),
                   (1, [[-108, 20], [-124, 30]]), (1, [[-108, -6], [-126, -12]])])


_BITS = [(-70, 60, 30), (-20, 80, -20), (30, 70, 60), (70, 40, 10), (-50, 10, 70), (10, 20, -40), (60, -10, 30), (-80, -30, -10)]


def _piece(x: float, y: float, a: float, s: float = 12) -> list:
    c, d = s * math.cos(math.radians(a)), s * math.sin(math.radians(a))
    return [[x - c, y - d], [x + c, y + d]]


def _square(x: float, y: float, s: float, a: float) -> list:
    """A little square of confetti, turned by `a` degrees."""
    return [[x + s * math.cos(math.radians(a + 45 + 90 * j)), y + s * math.sin(math.radians(a + 45 + 90 * j))] for j in range(5)]


def confetti(k: int = 0) -> list:
    """Confetti: 0 a party popper bursting, the pieces and two streamers flying out of it; 1 squares of confetti
    tumbling down, a streamer curling through them; 2 settled on the floor."""
    k %= 3
    if k == 0:
        out = [(0, [[-90, -90], [-30, -50], [-60, -30], [-90, -90]])] + [(1, _piece(10 + x * 0.7, 10 + y * 0.9, a)) for x, y, a in _BITS]
        return _boxed(out + [(0, [[-40, -30], [-30, 10], [-10, 20], [0, 50], [20, 60]]), (0, [[-30, -46], [10, -40], [30, -20], [60, -24]])])
    if k == 1:
        out = [(i % 2, _square(x, y - 10, 9, a + 25 * i)) for i, (x, y, a) in enumerate(_BITS)]
        coil = [[-6 + 16 * math.cos(1.6 * i), 96 - 14 * i + 8 * math.sin(1.6 * i)] for i in range(11)]
        return _boxed(out + [(0, coil)])
    out = [(0, [[-100, -90], [100, -90]])] + [(i % 2, _piece(x, -78 + (i % 3) * 6, a // 4)) for i, (x, _, a) in enumerate(_BITS)]
    return _boxed(out + [(0, [[-40, 60], [-50, 40]]), (1, [[20, 30], [26, 10]])])


def _balloon(cx: float, cy: float, s: float = 1.0) -> tuple:
    body = _arc(cx, cy, 34 * s, 44 * s, -90, 270, 14)
    tie = [[cx - 6 * s, cy - 50 * s], [cx, cy - 44 * s], [cx + 6 * s, cy - 50 * s], [cx - 6 * s, cy - 50 * s]]
    return body, tie


def balloon(k: int = 0) -> list:
    """A balloon: 0 on its string, tied down; 1 let go, rising, the string loose under it; 2 three balloons floating
    up, far off."""
    k %= 3
    if k == 0:
        body, tie = _balloon(0, 40)
        return _boxed([(0, body), (1, tie), (1, [[0, -10], [0, -100]]), (0, [[-20, -100], [20, -100]])])
    if k == 1:
        body, tie = _balloon(10, 56)
        return _boxed([(0, body), (1, tie), (1, [[10, 6], [0, -16], [14, -40], [-2, -62], [8, -84]]),
                       (1, [[-50, 30], [-50, 60]]), (1, [[64, 20], [64, 50]])])
    out = []
    for cx, cy, s in ((-60, 10, 0.7), (0, 50, 0.9), (60, 0, 0.6)):
        body, _ = _balloon(cx, cy, s)
        out += [(0, body), (1, [[cx, cy - 50 * s], [cx + 6, cy - 80 * s], [cx - 4, cy - 110 * s]])]
    return _boxed(out)


PICTURES = {
    "loose_knot": icons.Icon(loose_knot, 4, {11: 90}, "a rope knot coming loose: pulled tight, loosening, a loose open "
                                                      "loop, untied and flying free; sways on a warp"),
    "confetti": icons.Icon(confetti, 3, {11: 70}, "a party popper bursting, confetti falling with streamers, then "
                                                  "settled on the floor; drifts on a warp"),
    "balloon": icons.Icon(balloon, 3, {11: 60}, "a balloon tied on its string, let go and rising, then three balloons "
                                                "floating away"),
}
icons.add(PICTURES, {"loose_knot": (3, {"story", "freedom", "rope", "party"}), "confetti": (3, {"party", "celebration"}),
                     "balloon": (2, {"party", "freedom", "celebration"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"sunglasses": "eye", "sunset": "sun", "moon": "sparkles", "pint": "sparkle", "cocktail": "sparkle",
            "storm_cloud": "cloud", "teardrop": "wave"}


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        name = BORROWED[name]
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (the peak only)."""
    return P(name, k, SIX, size, each=True, **how)


def knot(colors: tuple = ("white",), scale: float = 0.3, dx: float = 0, dy: float = 0, most: int = 40) -> list[list[int]]:
    """The A-Knot mark itself (logo:knot), placed and thinned to `most` points."""
    from .. import library
    pts = next(st for st in library.get("logo:knot").steps(grid=G, colors=colors) if st.points).points
    return motion.shape_fit(art.shift(pts, dx=dx, dy=dy, scale=scale), most)


def knotted(k: int, colors: tuple, size: float, mark: str = "white", each: bool = False) -> list[list[int]]:
    """THE MOTIF: the rope knot, step k, with the A-Knot with it: under it while it is tight or loosening, inside its
    loop once it is loose, above the rope once it is untied."""
    rope = R("loose_knot", k, size) if each else P("loose_knot", k, colors, size)
    where_ = [(0.0, -0.55), (0.0, -0.62), (0.0, 0.14), (0.0, 0.52)][k % 4]
    return rope + knot((mark,), 0.16 * size / 100, where_[0] * size, where_[1] * size)


FONT = "Cursive"                              # this song's hand where it fits: a note written by hand; one colour


def word(text: str, scheme: str, budget: int, height: float = 190, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, with whatever points there is room for (a word too heavy for its room in the hand falls back
    to the plain one: `motion.lettering` checks it stays readable)."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def hand(text: str, budget: int) -> str:
    """Which hand a word gets at this budget (for its label)."""
    return FONT if motion.readable(text, FONT, budget) else "Futural"


def rope_line(color: str, y: float = -175, sag: float = 26, width: float = 300) -> list[list[int]]:
    """A slack rope across the wall: what every word of this song sits on."""
    line = [[-width + 2 * width * i / 4, y - sag * math.sin(math.pi * i / 4) + 8 * (i % 2)] for i in range(5)]
    return art.to_points([line], art.COLORS[color], steps=2)


# --- the signature: KNOTS AND LOOSE ENDS --------------------------------------------------------------------------

def whip(shape: int, a: int, b: int, k: int = 0) -> list[tuple]:
    """LOOSE ENDS: beams that whip like a rope's free end: the shape swings across the room and ripples harder
    every step, the colours swapping on the eighths, a size kick on the off-beat (8 steps: a bar of eighths)."""
    sway = (205, 215, 195, 225)[k % 4]
    return [spec(shape, color=(a, b)[i % 2], hmove=sway, wave=min(250, 150 + 14 * i), rotate=(170, 60, 180, 50)[(i + k) % 4],
                 size=(0, 60)[i % 2]) for i in range(8)]


def untie(count: int, colors: tuple, spread: float = 300) -> tuple:
    """UNTIED: a bundle of beams knotted at the floor and splaying loose up the wall, each with a kink where it came
    free; flickers on a warp: ("points", points, motion)."""
    pts = []
    for i in range(count):
        x = -spread + 2 * spread * i / max(1, count - 1)
        kink = (1 if i % 2 else -1) * 34
        line = [[0, -330], [0.3 * x + kink, -160], [x, 330]]
        pts += art.to_points([line], art.COLORS[colors[i % len(colors)]], steps=2)
    return "points", pts + P("loose_knot", 0, (colors[0], colors[-1]), 34, y=-300), {11: 160, 9: 150}


def halo(points: list, color: str, count: int = 8) -> list[list[int]]:
    """A picture in a ring of short rays (a quiet moment still moves: the ring turns and warps with it)."""
    return points + motion.rays_round(count, color, 255, 335)


def beams_round(points: list, colors: tuple, count: int = 12, inner: float = 255) -> list[list[int]]:
    """A picture inside a ring of long beams."""
    return points + motion.radial(count, colors, 335, inner)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 13                                   # points: a tenth of a second spare on every frame's send
DARK_LEAD = 0.36                             # a drop's dark lead when there is no room for a blackout cue


class Score(motion.Score):
    """The cue list being written (motion.Score), plus Famous's four moves: every picture is ONE frame, whole on its
    moment (`pic`), thinned to the room the wire has since the cue before; beams (`lit`) and risers (`rise`) only
    if they can be sent in time; a drop's downbeat (`hit`) out of a blackout cue, or a frame dark first when there
    is no room for one. Anything left out for want of time is noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        return key_word(self.said(role), n)

    def on(self, role: str, beats: float = 0.0) -> tuple[int, float]:
        """(bar, beat) of a phrase's measured onset, plus `beats`."""
        b = self.slots[role].bar
        n = math.floor(b + 1e-9)
        return n, (b - n) * 4 + beats

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        at = bar(n, beat)
        room = max(0, self.room(at) - SLACK)      # a tenth of a second of slack on every send
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = motion.shape_fit(points, room)       # drops the points that matter least, so letters stay letters
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def look(self, n: float, beat: float, look_id: str, what: str, beats: float = 4.0, role: str | None = None,
             motion_: dict | None = None, names: tuple = (), **how) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat for `beats`: a Program list (a seq:,
        reel: or prog: look) only if it can be sent in time, a drawn frame (logo:, haze:, geo:) through `pic`, so
        it is thinned to the room like any picture. The cue carries the look's id as `look`."""
        from .. import library
        step = next(st for st in library.get(look_id).steps(grid=G, beats=beats, **how) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, step.points, motion_ or step.motion, role=role, names=names)
        else:
            scenes, last = step.scenes, self.last(at)
            while True:            # too long to send in time: every other step, each held twice as long (as `fill`)
                cue = show.program(at, label, scenes)
                chained = last is not None and show.is_program(last)
                if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP:
                    break
                if len(scenes) <= 4:
                    self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                    return None
                scenes = [replace(a, seconds=min(25.5, round(a.seconds + (b.seconds if b else 0), 1)))
                          for a, b in zip(scenes[::2], scenes[1::2] + [None])]
            cue = self._add(cue, scenes=scenes, role=role, names=names, lands=[])
        if cue is not None:
            cue.look = look_id
        return cue

    def run(self, n: float, label: str, specs, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat: `specs` a beam pattern (motion's), ("points", points, motion) for drawn beams, or
        (look id, colours[, motion]) for a library look."""
        if isinstance(specs, tuple) and specs[0] == "points":
            return self.pic(n, beat, label, specs[1], specs[2])
        if isinstance(specs, tuple) and isinstance(specs[0], str):
            return self.look(n, beat, specs[0], label, beats, motion_=specs[2] if len(specs) > 2 else None, colors=specs[1])
        return self.lit(n, label, specs, beats, beat)

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        """The downbeat of a drop: a blackout cue then the frame when there is time for both; otherwise the frame
        thinned so that it keeps a dark lead of at least DARK_LEAD seconds."""
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:
            room = self.room(at) - 5
            points = motion.hard_fit(points, min(len(points), room - int(DARK_LEAD * motion.WIRE) - 1))
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (room - len(points)) / motion.WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def say(self, n: float, beat: float, role: str, index: int, what: str, scheme: str, fallback: tuple, motion_: dict,
            above: list | None = None, above_names: tuple = ()) -> show.Cue | None:
        """Word `index` of the line sung at `role`, big, in this song's hand and ONE colour, sitting on a slack rope,
        with a small picture `above` it if there is room; or, with no lyrics page (or a word that stays off the
        wall), the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        room = min(150, self.room(bar(n, beat)) - SLACK)
        rope = rope_line(("white", "yellow", "cyan", "purple")[len(said or "") % 4] if scheme != "white" else "blue")
        more = (above or []) + rope
        if said and (not motion.readable(said, "Futural", room - len(more)) or
                     (motion.readable(said, FONT, room - len(rope)) and not motion.readable(said, FONT, room - len(more)))):
            more, above = rope, None          # the word in its own hand comes first, then the picture over it
        if said and motion.readable(said, "Futural", room - len(more)):
            budget = room - len(more)
            pts = word(said, scheme, budget, 160 if above else 180, y=-30 if above else 20) + more
            how = (f" under {', '.join(above_names)}" if above else "")
            return self.pic(n, beat, f"{what}: the line's word in {scheme} {hand(said, budget)} on a slack rope{how}", pts,
                            {**motion_, 11: max(motion_.get(11, 0), 120)}, role=role, text=said, names=above_names if above else ())
        label, points, mo, names = fallback
        return self.pic(n, beat, label, points, mo, role=role, names=names)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """LOOSE, a different way each time, always one colour a word (a colour a letter only at the peak, in the plain
    hand): (points, motion, how, pictures)."""
    room = min(room, 150)
    if k == 0:
        rope = rope_line("blue", -150)
        budget = max(36, room - len(rope))
        return word(WORD, "white", budget, 200, y=40) + rope, {11: 150}, f"in white {hand(WORD, budget)} on a slack rope", ()
    if k == 1:
        rays = motion.rays_round(10, "white", 250, 335)
        budget = max(36, room - len(rays))
        return word(WORD, "blue", budget, 190, width=230) + rays, {11: 140, 6: 0}, f"in blue {hand(WORD, budget)} in a ring of white rays", ()
    if k == 2:
        ends = P("loose_knot", 3, ("red", "yellow"), 70, x=-250, y=-170) + P("loose_knot", 3, ("red", "yellow"), 70, x=250, y=-170, mirror=True)
        budget = max(36, room - len(ends))
        return word(WORD, "gold", budget, 200, y=50) + ends, {11: 160}, \
            f"in gold {hand(WORD, budget)} between the rope's two loose ends", ("loose_knot",)
    if k == 3:
        each = max(10, min(24, room // len(WORD)))
        pts = []
        for i, ch in enumerate(WORD):
            pts += art.shift(motion.lettering(ch, "Futural", "red", 150, budget=each, width=60),
                             dx=-260 + 130 * i, dy=(-70, 60, -20, 90, -90)[i % 5])
        return pts, {11: 170}, "in red, its letters set loose across the wall, each at its own height (Futural)", ()
    if k == 4:
        bal = P("balloon", 1, ("white", "cyan"), 90, y=-200)
        budget = max(36, room - len(bal))
        return word(WORD, "white", budget, 180, y=90) + bal, {11: 130}, f"in white {hand(WORD, budget)} over a balloon let go", ("balloon",)
    burst = motion.radial(12, SIX, 335, 285, turn=15)
    return motion.lettering(WORD, "Futural", "rainbow", 170, budget=max(30, min(64, room - len(burst))), width=220) + burst, \
        {6: 0, 11: 210}, "a colour a letter in a burst of twelve rainbow beams (Futural)", ()


def _riser(s: Score, n: int, colours: tuple, named: str, beats: float = 4.0, beat: float = 2.0, k: int = 0) -> None:
    """A riser into the drop: the knot pulled tight one last time, a star strobing faster and faster."""
    shape = (motion.STAR12, motion.STAR8, motion.STAR7)[k % 3]
    s.rise(n, f"Riser: the rope pulled tight, the star strobing faster and faster, {named}",
           lambda i: spec(shape, color=colours[i % len(colours)], rotate=(64 - 7 * i) % 65, zoom=230, hmove=200), beats, 0.3, 0.1, beat=beat)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-15: the night, cyan and violet: one beam in the dark, the moon, the A-Knot drawing itself in, a trefoil
    knot of light, THE KNOT pulled tight, a rope of light whipping, the A-Knot in a gradient. Bars 8-15, the beat
    without its bass: gold and cyan, a lamp in the dark: a torus knot, fingers of light, the knot's bundle of beams
    untied, a volley, the last drink at the bar."""
    night, lamp = ("cyan", "purple"), ("yellow", "cyan")
    m = motion
    s.dark(-1.4, "dark")
    s.look(0, 0, "reel:single_beam", "Intro: one beam from the corner in the dark, swaying, cyan", 6, colors=night)
    s.pic(1, 2.0, "Intro: the moon and its stars over the night, in a ring of violet rays", halo(P("moon", 1, ("white", "cyan"), 170), "purple", 10),
          {11: 60, 6: 190}, names=("moon",))
    s.pic(2, 2.0, "Intro: the A-Knot draws itself in, cyan (brand.knot_partial)", brand.knot_partial(0.6, "cyan"), {6: 190, 11: 90},
          names=("knot",))
    s.look(3, 2.0, "geo:trefoil", "Intro, KNOTS: a trefoil knot of light turning, violet", 4, colors=night, motion_={8: 205, 11: 120})
    s.pic(4, 2.0, "Intro: THE KNOT pulled tight, the rope taut, in a ring of blue rays", halo(P("loose_knot", 0, ("white", "cyan"), 200), "purple", 10),
          {11: 110, 6: 195}, names=("loose_knot",))
    s.lit(5, "Intro, LOOSE ENDS: a rope of light whipping, blue and violet", whip(motion.VLINE, CYAN, VIOLET, 0), 6, beat=2.0)
    s.look(7, 0.0, "logo:knot_gradient", "Intro: the A-Knot in a gradient, cyan and violet", 4, colors=night, names=("knot",),
           motion_={8: 200, 11: 140})
    s.lit(8, "The beat, LOOSE ENDS: a sheet of light whipping, gold and cyan", whip(motion.LINE, GOLD, CYAN, 1), 4)
    s.look(9, 0.0, "geo:torus_3_7", "The beat, KNOTS: a torus knot of light turning, gold", 4, colors=lamp)
    s.look(10, 0.0, "seq:octagon_gate", "The beat: an octagon gate opening, blue and gold", 4, colors=("blue", "yellow"))
    s.run(11, "The beat, UNTIED: a bundle of beams knotted at the floor, splaying loose, gold and blue", untie(7, lamp), 4)
    s.look(12, 0.0, "seq:volley_cool", "The beat: a volley of beams, blue and cyan", 4, colors=("blue", "cyan"))
    s.pic(13, 0.0, "The beat: the last drink at the bar, in a ring of gold rays", halo(P("cocktail", 0, ("white", "yellow"), 200), "yellow", 10),
          {11: 90, 6: 170}, names=("cocktail",))
    s.lit(14, "The beat, LOOSE ENDS: two diagonals whipping, gold and blue", whip(motion.DIAG, GOLD, BLUE, 2), 4)
    s.look(15, 0.0, "seq:cross_to_star", "The beat: a cross opening into a star, gold", 3.5, colors=lamp)


def _sung(s: Score, p: int) -> None:
    """The sung passage, pass p (from bar n+0 beat 3.5 to bar n+8): the stranger, the face, the night, the tears,
    then the hook. Pass 0 (violet and gold) runs into drop 1; pass 1 (violet and red) the story moved on, into the
    build."""
    m = motion
    n = C_BARS[p]
    hue = (("purple", "yellow"), ("purple", "red"))[p]
    A, B = ((VIOLET, GOLD), (VIOLET, RED))[p]
    named = ("violet and gold", "violet and red")[p]
    r = f"c{p}."
    # the stranger
    first = [("friends waving at a stranger", P("people", 1, hue, 110, x=-190, y=-40) + P("stranger", 1, ("white", hue[1]), 200, x=90),
              ("people", "stranger")),
             ("three strangers, the friends gone, in a ring of red rays", halo(P("stranger", 2, ("white", "red"), 200), "red", 10), ("stranger",))][p]
    s.pic(*s.on(r + "0"), f"Pass {p + 1}, the stranger: {first[0]}", first[1], {11: 110, 6: 195}, role=r + "0", names=first[2])
    s.say(n + 1, 3.0, r + "0", (-1, 2)[p], f"Pass {p + 1}, the stranger's line", ("gold", "red")[p],
          (f"Pass {p + 1}, the stranger: a figure with a question for a head, nearer", P("stranger", 1, hue, 220), {11: 90}, ("stranger",)),
          {11: 150}, above=P(("stranger", "people")[p], (0, 2)[p], ("white",), 60, y=230), above_names=(("stranger",), ("people",))[p])
    # the face
    face = [("a face frowning, turning away like a coin", P("mask", 1, ("white", hue[1]), 220), ("mask",), {8: 190, 11: 110}),
            ("a figure walking out of a door, the door ajar", P("door", 1, ("white", "red"), 200, x=70) + P("person", 0, ("white", "purple"), 120, x=-160),
             ("door", "person"), {11: 110, 6: 195})][p]
    s.pic(*s.on(r + "1"), f"Pass {p + 1}, the face: {face[0]}", face[1], face[3], role=r + "1", names=face[2])
    s.say(n + 3, 0.5, r + "1", (1, 3)[p], f"Pass {p + 1}, the face's line", ("white", "violet")[p],
          (f"Pass {p + 1}, the face: the mask smiling then gone, in a ring of rays", halo(P("mask", 0, hue, 200), hue[1], 10), {11: 90}, ("mask",)),
          {11: 150}, above=P(("mask", "door")[p], (1, 0)[p], ("white",), 60, y=230), above_names=(("mask",), ("door",))[p])
    s.run(n + 3, *[(f"Pass 1, KNOTS: an infinity knot of light flipping, {named}", ("geo:infinity_flip", hue)),
                   (f"Pass 2: a moire of light shimmering, {named}", ("geo:moire", hue, {11: 150, 8: 160}))][p], 3.25, beat=2.5)
    # the night
    night = [("confetti falling under the moon", P("moon", 0, ("white", "yellow"), 90, x=170, y=170) + P("confetti", 1, hue, 190, y=-30),
              ("moon", "confetti")),
             ("rain falling from a storm cloud, in a ring of violet rays", halo(P("storm_cloud", 0, ("white", "purple"), 200), "purple", 10),
              ("storm_cloud",))][p]
    s.pic(*s.on(r + "2"), f"Pass {p + 1}, the night: {night[0]}", night[1], {11: 110, 6: 195} if p else {11: 120, 10: 170}, role=r + "2", names=night[2])
    s.say(n + 5, 1.25, r + "2", (-1, 4)[p], f"Pass {p + 1}, the night's line", ("gold", "white")[p],
          (f"Pass {p + 1}, the night: the moon and its stars twinkling", halo(P("moon", 1, hue, 190), hue[1], 8), {6: 170, 11: 90}, ("moon",)),
          {11: 150}, above=P(("moon", "cloud")[p], (0, 1)[p], ("white",), 60, y=230), above_names=(("moon",), ("cloud",))[p])
    s.run(n + 5, *[(f"Pass 1, LOOSE ENDS: a star whipping, {named}", whip(m.STAR5, A, B, 1)),
                   (f"Pass 2, LOOSE ENDS: seven beams whipping, {named}", whip(m.STAR7, RED, VIOLET, 2))][p], 2.0, beat=3.7)
    # the tears
    tears = [("a tear hidden behind sunglasses", P("sunglasses", 0, ("white", "yellow"), 190, y=40) + P("teardrop", 0, ("cyan", "white"), 60, x=-70, y=-110),
              ("sunglasses", "teardrop"), {11: 110, 6: 195}),
             ("the tear falling and splashing, in a ring of red rays", halo(P("teardrop", 1, ("cyan", "white"), 200), "red", 10), ("teardrop",),
              {10: 170, 11: 110})][p]
    s.pic(*s.on(r + "3"), f"Pass {p + 1}, the tears: {tears[0]}", tears[1], tears[3], role=r + "3", names=tears[2])
    s.say(n + 7, 2.0, r + "3", (2, -1)[p], f"Pass {p + 1}, the tears' line", ("cyan", "red")[p],
          (f"Pass {p + 1}, the tears: a tear falling", P("teardrop", 1, ("cyan", "white"), 200), {10: 140, 11: 60}, ("teardrop",)),
          {11: 150}, above=P(("teardrop", "sunglasses")[p], (0, 1)[p], ("cyan",), 60, y=230), above_names=(("teardrop",), ("sunglasses",))[p])
    # the hook: the title word, a beat ahead of the voice (the drop or the build follows at once)
    hook = s.on(r + "4", -1.0)
    pts, mo, how, names = the_word((0, 3)[p], s.room(bar(*hook)) - SLACK)
    s.pic(*hook, f"Pass {p + 1}, the hook: '{WORD}' {how}", pts, mo, role=r + "4", names=names, text=WORD)


def _drop1(s: Score) -> None:
    """Bars 24-39: DROP 1, blue and white, the first letting go. THE KNOT loosening, the A-Knot under it, in twelve
    beams; a popper bursting; the projector's own bats; the A-Knot in a badge; the hook (LOOSE in a ring of rays);
    confetti; the riser into drop 2."""
    m = motion
    bw = ("blue", "white")
    s.hit(24, "DROP 1: THE KNOT LOOSENING, the A-Knot under it, in twelve beams, blue and white",
          knotted(1, bw, 210, "white") + m.radial(12, bw, 335, 255), {6: 170, 11: 60}, names=("loose_knot", "knot"))
    s.lit(24, "Drop 1, LOOSE ENDS: twelve beams whipping, blue and white", whip(m.STAR12, BLUE, WHITE, 0), 3.0, beat=2.5)
    s.look(25, 1.5, "reel:gate_rush", "Drop 1: gates of light rushing past, blue", 2.5, colors=bw)
    s.pic(26, 0.0, "Drop 1: a party popper bursting, in twelve rays", halo(P("confetti", 0, ("white", "cyan"), 200), "blue", 12),
          {11: 70, 6: 175}, names=("confetti",))
    s.look(26, 2.5, "seq:crackle", "Drop 1: beams crackling, blue and white", 3.0, colors=bw)
    s.lit(27, "Drop 1, LOOSE ENDS: a diagonal whipping, white and blue", whip(m.DIAG, WHITE, BLUE, 2), 2.5, beat=1.5)
    s.look(*PROGS[0], "prog:animation_a:38", "Drop 1, the night lets go: the projector's own bats, full size", 8, names=("bats",), colors=bw)
    s.look(30, 0.0, "logo:knot_badge", "Drop 1: the A-Knot in a badge, blue and white, spinning", 2.5, colors=bw, names=("knot",),
           motion_={6: 200, 11: 90})
    s.lit(30, "Drop 1, LOOSE ENDS: a fan whipping, blue and white", whip(m.FAN5, BLUE, WHITE, 3), 2.75, beat=2.5)
    pts, mo, how, names = the_word(1, s.room(bar(*s.on("s.0"))) - SLACK)
    s.pic(*s.on("s.0"), f"Drop 1, the hook: '{WORD}' {how}", pts, mo, role="s.0", names=names, text=WORD)
    s.lit(32, "Drop 1: an iris of beams opening and closing, blue and white, twisting", m.busy(m.iris(WHITE, BLUE, 1), "twist"), 4)
    s.look(33, 0.0, "geo:rose_3", "Drop 1: a three-petal rose of light turning, blue", 2.5, colors=bw, motion_={6: 185, 11: 90})
    s.lit(33, "Drop 1: a star doubling and pumping, blue and white", m.busy(m.star_chase(BLUE, WHITE, 1)), 3.0, beat=2.5)
    s.look(34, 1.5, "reel:weave", "Drop 1: beams weaving, blue and white", 2.5, colors=bw)
    s.run(35, "Drop 1, UNTIED: nine beams knotted at the floor, splaying loose, blue and white", untie(9, bw), 2.5)
    s.look(35, 2.5, "reel:curtain_chase", "Drop 1: a curtain of beams chasing, blue", 2.5, colors=bw)
    s.pic(36, 1.0, "Drop 1: confetti falling, in twelve beams", beams_round(P("confetti", 1, ("white", "cyan"), 180), bw, 12),
          {11: 80, 6: 170}, names=("confetti",))
    s.lit(36, "Drop 1, LOOSE ENDS: a cross whipping, blue and white", whip(m.CROSS, WHITE, BLUE, 1), 2.5, beat=3.5)
    s.look(37, 2.0, "geo:waves_storm", "Drop 1: waves of light in a storm, blue", 2.5, colors=bw, motion_={11: 190, 9: 150})
    _riser(s, 38, (BLUE, WHITE, GOLD), "blue, white and gold", 4.0, 2.0, k=0)


def _drop2(s: Score) -> None:
    """Bars 40-55: DROP 2, gold and red, whisky and neon. THE KNOT a loose loop, the A-Knot inside it, in sixteen
    beams; a pint raised and tipped; the A-Knot in a target; the hook (LOOSE between the rope's loose ends); then
    eight bars with no voice: confetti, a balloon let go, a target, the beams taken away into the haze."""
    m = motion
    gr = ("yellow", "red")
    s.hit(40, "DROP 2: THE KNOT A LOOSE LOOP, the A-Knot inside it, in sixteen beams, gold and red",
          knotted(2, gr, 220, "white") + m.radial(16, gr, 335, 260), {6: 175, 11: 60}, names=("loose_knot", "knot"))
    s.lit(40, "Drop 2, LOOSE ENDS: eight beams whipping, gold and red", whip(m.STAR8, GOLD, RED, 1), 3.0, beat=2.5)
    s.look(41, 1.5, "seq:warp", "Drop 2: beams warping, gold and red", 2.5, colors=gr)
    s.pic(42, 0.0, "Drop 2: a pint raised and tipped, the foam slopping over, in a ring of red rays",
          halo(P("pint", 1, ("yellow", "white"), 210), "red", 12), {11: 90, 6: 175}, names=("pint",))
    s.look(42, 2.5, "seq:blade_duel", "Drop 2: two blades of light duelling, gold and red", 3.0, colors=gr)
    s.lit(43, "Drop 2: a star chase, red and gold, pumping", m.busy(m.star_chase(RED, GOLD, 0)), 3.5, beat=0.5)
    s.look(44, 0.0, "logo:knot_target", "Drop 2: the A-Knot in a target, gold and red", 2.5, colors=gr, names=("knot",))
    s.lit(44, "Drop 2, LOOSE ENDS: a pentagon whipping, red and gold", whip(m.PENTAGON, RED, GOLD, 2), 3.0, beat=2.5)
    s.look(45, 1.5, "reel:star_burst", "Drop 2: a star bursting, gold", 2.5, colors=gr)
    s.run(46, "Drop 2, UNTIED: eleven beams knotted at the floor, splaying loose, gold and red", untie(11, gr), 2.5)
    s.lit(46, "Drop 2: beams weaving, gold and red, twisting", m.busy(m.weave(GOLD, RED, 1), "twist"), 2.75, beat=2.5)
    pts, mo, how, names = the_word(2, s.room(bar(*s.on("s.1"))) - SLACK)
    s.pic(*s.on("s.1"), f"Drop 2, the hook: '{WORD}' {how}", pts, mo, role="s.1", names=names, text=WORD)
    s.look(48, 0.0, "seq:blade", "Drop 2: a blade of light cutting round, gold and red", 4, colors=gr)
    s.pic(49, 0.0, "Drop 2: confetti falling, in sixteen beams", beams_round(P("confetti", 1, gr, 170), gr, 16), {11: 80, 6: 175},
          names=("confetti",))
    s.lit(49, "Drop 2, LOOSE ENDS: twelve beams whipping, red and gold", whip(m.STAR12, RED, GOLD, 3), 3.0, beat=2.5)
    s.look(50, 1.5, "seq:galaxy", "Drop 2: a galaxy turning, gold", 2.5, colors=gr)
    s.pic(51, 0.0, "Drop 2: a balloon let go, rising, in a ring of gold rays", halo(P("balloon", 1, ("red", "yellow"), 210), "yellow", 12),
          {11: 60, 6: 170}, names=("balloon",))
    s.lit(51, "Drop 2: a lattice flipping, gold and red", m.busy(m.lattice(GOLD, RED, 1), "flip"), 3.0, beat=2.5)
    s.look(52, 1.5, "seq:tick_tock", "Drop 2: a beam ticking like a clock, red and gold", 2.5, colors=gr)
    s.look(53, 0.0, "geo:target", "Drop 2: a target of light flipping, gold", 2.5, colors=gr)
    s.lit(53, "Drop 2, LOOSE ENDS: a fan whipping, gold and red", whip(m.FAN5, GOLD, RED, 0), 3.0, beat=2.5)
    s.lit(54, "Drop 2 thins: the star, a cross, a V, one sheet, gold", m.take_away(GOLD, WHITE), 4.5, beat=1.5)


def _haze(s: Score) -> None:
    """Bars 55-63: THE HAZE SECTION. The bass gone, a thin beat: the night air, cyan and blue; no picture and no word,
    only beams in the haze, a new one every half bar or so, slow sweeps, long lines, few points."""
    ice, blu = ("cyan", "white"), ("cyan", "blue")
    m = motion
    s.look(55, 2.0, "reel:one_beam", "Breakdown, in the haze: one beam sweeping across the room, white", 4, colors=("white", "cyan"))
    s.look(56, 2.0, "haze:ceiling_and_floor", "Breakdown, in the haze: a ceiling and a floor of light, cyan", 2.5, colors=ice,
           motion_={10: 170, 11: 120})
    s.look(57, 0.5, "haze:scissor_planes", "Breakdown, in the haze: two planes of light scissoring, blue", 2.5, colors=blu)
    s.look(57, 3.0, "reel:scissor", "Breakdown, in the haze: beams scissoring, cyan and white", 3.0, colors=ice)
    s.look(58, 2.0, "haze:triangle_corridor", "Breakdown, in the haze: a corridor of triangles, cyan", 2.5, colors=ice)
    s.look(59, 0.5, "haze:double_helix", "Breakdown, in the haze: a double helix turning, blue", 2.5, colors=blu)
    s.look(59, 3.0, "haze:fan_swing", "Breakdown, in the haze: a fan swinging open and shut, cyan", 2.5, colors=ice)
    s.look(60, 1.5, "haze:rolling_swell", "Breakdown, in the haze: a sheet rolling like a swell, cyan", 2.5, colors=blu, motion_={9: 170, 11: 150})
    s.look(61, 0.0, "haze:beam_vortex", "Breakdown, in the haze: a vortex of beams, cyan", 2.5, colors=ice, motion_={6: 200, 8: 190})
    s.lit(61, "Breakdown, in the haze: a fan thrown slowly side to side, blue and cyan", m.fan_scan(BLUE, CYAN, 1), 3.0, beat=2.5)
    s.look(62, 1.5, "haze:helix_storm", "Breakdown, in the haze: a storm of helices, blue", 2.5, colors=blu)
    s.look(63, 0.0, "haze:portal", "Breakdown, in the haze: a portal of light opening, cyan", 3.5, colors=ice)


def _build(s: Score) -> None:
    """Bars 72-75: the bass climbs back under the hook's chop: red and white. The A-Knot on the wall, framed; a rope
    whipping; the bundle untied; the riser into drop 3."""
    rw = ("red", "white")
    s.look(72, 0.0, "logo:wall_outline", "Build: the A-Knot on the wall, framed, red and white", 2.5, colors=rw, names=("knot",))
    s.lit(72, "Build, LOOSE ENDS: a rope of light whipping, red and white", whip(motion.VLINE, RED, WHITE, 2), 2.5, beat=2.5)
    s.run(73, "Build, UNTIED: seven beams knotted at the floor, splaying loose, red and white", untie(7, rw, 260), 3.0, beat=1.0)
    _riser(s, 74, (RED, WHITE), "red and white", 6.0, 0.0, k=1)


def _drop3(s: Score) -> None:
    """Bars 76-87: DROP 3, red, gold and white, let loose. THE KNOT untied and flying free, the A-Knot over it, in
    twenty beams; birds flying; the hook (LOOSE over a balloon let go); the drop's haze draw; the projector's own
    galloping horse; the A-Knot in a diamond; the riser into the peak."""
    m = motion
    rgw = ("red", "yellow", "white")
    s.hit(76, "DROP 3: THE KNOT UNTIED, flying free, the A-Knot over it, in twenty beams, red, gold and white",
          knotted(3, ("red", "yellow"), 210, "white") + m.radial(20, rgw, 335, 270), {6: 180, 11: 60}, names=("loose_knot", "knot"))
    s.lit(76, "Drop 3, LOOSE ENDS: seven beams whipping, red and gold", whip(m.STAR7, RED, GOLD, 0), 3.0, beat=2.5)
    s.look(77, 1.5, "seq:tunnel_run", "Drop 3: running down a tunnel of light, red and white", 2.5, colors=("red", "white"))
    s.pic(78, 0.0, "Drop 3: birds flying free, in a ring of gold rays", halo(P("birds", 1, ("white", "yellow"), 220), "yellow", 12),
          {11: 60, 6: 170}, names=("birds",))
    s.lit(78, "Drop 3: gates rushing, red and white, pumping", m.busy(m.gate_rush(RED, WHITE, 1)), 2.75, beat=2.5)
    pts, mo, how, names = the_word(4, s.room(bar(*s.on("s.2"))) - SLACK)
    s.pic(*s.on("s.2"), f"Drop 3, the hook: '{WORD}' {how}", pts, mo, role="s.2", names=names, text=WORD)
    if hazy(76):
        s.look(80, 0.0, "haze:light_sheet_sweep", "Drop 3, in the haze: one sheet of light sweeping up the room, white (the drop's haze draw)",
               4, colors=("white", "red"), motion_={10: 200})
    else:
        s.look(80, 0.0, "geo:spirograph_7_2", "Drop 3: a spirograph of light turning, red", 4, colors=("red", "white"))
    s.look(*PROGS[1], "prog:animation_a:7", "Drop 3, let loose: the projector's own galloping horse, full size", 8, names=("horse",),
           colors=("red", "yellow"))
    s.look(83, 0.0, "logo:knot_diamond", "Drop 3: the A-Knot in a diamond, red and gold", 2.5, colors=("red", "yellow"), names=("knot",))
    s.lit(83, "Drop 3, LOOSE ENDS: a pentagon whipping, white and red", whip(m.PENTAGON, WHITE, RED, 1), 3.0, beat=2.5)
    s.look(84, 1.5, "reel:star_double", "Drop 3: a star doubling on the off-beat, red and gold", 2.5, colors=("red", "yellow"))
    s.run(85, "Drop 3, UNTIED: thirteen beams knotted at the floor, splaying loose, red, gold and white", untie(13, rgw), 2.5)
    s.lit(85, "Drop 3: orbits of light, red and gold, twisting", m.busy(m.orbit(RED, GOLD, 1), "twist"), 2.0, beat=2.5)
    _riser(s, 86, (RED, GOLD, WHITE), "red, gold and white", 4.0, 2.0, k=2)


def _peak(s: Score) -> None:
    """Bars 88-95: THE RAINBOW AT LAST. THE KNOT untied in every colour, the A-Knot over it, in twenty-four beams;
    balloons floating away; the A-Knot in every colour; confetti; the hook a last time (a colour a letter)."""
    m = motion
    s.hit(88, "THE RAINBOW AT LAST: THE KNOT UNTIED in every colour, the A-Knot over it, in twenty-four beams",
          knotted(3, SIX, 200, "white", each=True) + m.radial(24, SIX, 335, 270), {6: 200, 11: 60}, names=("loose_knot", "knot"))
    s.lit(88, "Peak: the star strobing and pumping, every colour", m.busy(m.rainbow(m.star_strobe, 1)), 3.0, beat=2.5)
    s.lit(89, "Peak: the fan thrown over on the beat, every colour, twisting", m.busy(m.rainbow(m.fan_scan, 0), "twist"), 2.5, beat=1.5)
    s.pic(90, 0.0, "Peak: three balloons floating away in every colour, in a burst of beams", R("balloon", 2, 180) + m.radial(12, SIX, 335, 270),
          {11: 80, 6: 205}, names=("balloon",))
    s.lit(90, "Peak: stars chasing in every colour, twisting", m.busy(m.rainbow(m.star_chase, 0), "twist"), 3.0, beat=2.5)
    s.lit(91, "Peak: a pinwheel spinning, every colour, twisting", m.busy(m.rainbow(m.pinwheel, 1), "twist"), 2.5, beat=1.5)
    s.look(92, 0.0, "logo:knot_rainbow", "Peak: the A-Knot in every colour, spinning", 2.5, colors=SIX, names=("knot",), motion_={6: 205, 11: 90})
    s.lit(92, "Peak, LOOSE ENDS: twelve beams whipping in every colour, the colour chase running", m.rainbow(lambda a, b, k: whip(m.STAR12, a, b, k), 1),
          3.0, beat=2.5)
    s.lit(93, "Peak: rails rushing past, every colour, twisting", m.busy(m.rainbow(m.rails, 0), "twist"), 2.5, beat=1.5)
    s.pic(94, 0.0, "Peak: confetti in every colour, falling, in a burst of beams", R("confetti", 1, 180) + m.radial(12, SIX, 335, 270),
          {11: 90, 6: 205}, names=("confetti",))
    s.lit(94, "Peak, LOOSE ENDS: eight beams whipping in every colour, the colour chase running", m.rainbow(lambda a, b, k: whip(m.STAR8, a, b, k), 2),
          2.75, beat=2.5)
    pts, mo, how, names = the_word(5, s.room(bar(*s.on("s.3"))) - SLACK)
    s.pic(*s.on("s.3"), f"Peak, the hook a last time: '{WORD}' {how}", pts, mo, role="s.3", names=names, text=WORD)


def _end(s: Score) -> None:
    """Bars 96-111: the dawn, gold and white. The rope lies untied on the floor under the sun coming up (the answer to
    the intro's tight knot under the moon); a rope of light whipping slowly; the projector's own dove; the A-Knot
    echoing; an infinity knot; the credits: MPH, then the title; the plain A-Knot; dark before the song stops."""
    gw = ("yellow", "white")
    m = motion
    s.lit(96, "Peak thins: the star, a cross, a V, one sheet, gold", m.take_away(GOLD, WHITE), 3.0, beat=0.0)
    s.pic(96, 3.0, "THE DAWN: the rope lies untied on the floor under the sun coming up, the answer to the intro's knot",
          P("sunset", 0, gw, 150, y=90) + P("loose_knot", 3, ("white", "yellow"), 130, y=-200), {11: 90, 10: 140},
          names=("sunset", "loose_knot"))
    s.lit(97, "Dawn, LOOSE ENDS: a rope of light whipping slowly, gold and white", whip(motion.VLINE, GOLD, WHITE, 3), 4.5, beat=2.0)
    s.look(*PROGS[2], "prog:animation_a:37", "Dawn, flown free: the projector's own dove, full size", 8, names=("dove",), colors=gw)
    s.look(100, 2.0, "logo:knot_echo", "Dawn: the A-Knot echoing, gold and white", 4, colors=gw, names=("knot",))
    s.look(101, 2.5, "geo:infinity", "Dawn, KNOTS: an infinity knot of light breathing, gold", 4, colors=gw, motion_={11: 120, 7: 150})
    s.look(102, 2.5, "haze:sunburst_breathe", "Dawn, in the haze: a sunburst breathing, gold", 4, colors=gw)
    credit = motion.lettering(CREDITS[0], "Futural", "gold", 190, budget=90, width=330)
    s.pic(103, 2.5, f"Credit: '{CREDITS[0]}' on a slack rope (Futural)", art.shift(credit, dy=50) + rope_line("white", -170),
          {11: 110}, text=CREDITS[0], names=(), least=0.6)
    s.lit(105, "The end: a fan thrown slowly side to side, gold and white", motion.fan_scan(GOLD, WHITE, 1), 4.0, beat=2.5)
    top, low = CREDIT_TITLE.rsplit(" ", 1)               # two lines, so the title reads as big as the artist
    title = (motion.lettering(top, "Futural", "champagne", 150, budget=56, width=300, y=135)
             + motion.lettering(low, "Futural", "champagne", 150, budget=56, width=300, y=-45))
    s.pic(106, 2.5, f"The title: '{CREDIT_TITLE}' on two lines over the untied rope (Futural, champagne)",
          title + P("loose_knot", 3, gw, 70, y=-200), {11: 110}, text=CREDIT_TITLE, names=("loose_knot",), least=0.6)
    s.lit(108, "The end, LOOSE ENDS: one sheet whipping slowly, gold", whip(motion.LINE, GOLD, WHITE, 0), 4.0, beat=2.5)
    s.look(109, 2.5, "logo:knot", "The end: the A-Knot, white", 4, colors=("white",), names=("knot",), motion_={11: 60, 5: 100})
    s.look(110, 2.5, "seq:spiral_breath", "The end: a spiral breathing, gold and white", 3.5, colors=gw)
    s.dark(DURATION - 0.75, "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame replaced within a bar and a half (it is caught mid-pulse on the
    real laser, as a dot); a frame that would be left still gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
    for cue in built:
        if cue.kind == show.FRAME:
            c = list(cue.cnf or [0] * 13)
            if not (c[SIZE] or c[11] or any(v >= 128 for v in c[6:11])):
                c[11] = 60
            cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    _kit()
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _sung(s, 0)
    _drop1(s)
    _drop2(s)
    _haze(s)
    _sung(s, 1)
    _build(s)
    _drop3(s)
    _peak(s)
    _end(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def main(argv: list[str]) -> None:
    """python -m shows.tracks.let_it_loose [page] [--sheet|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/let-it-loose-icons.png"))
        return
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in argv else None)
    if "--slots" in argv:
        print(slot_report(pasted, words="--no-words" not in argv))
    elif "--missed" in argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
