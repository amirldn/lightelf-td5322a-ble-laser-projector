"""atomic by Aziya: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/atomic.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/atomic-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 151.997 BPM, the first downbeat at 0.874 s, so bar n starts at 0.874 + 1.5790 n seconds. Measured on the
track: the kick-fitted grid (tools.beatgrid) puts its first beat at 0.085 s, and the kick and sub bass come in
exactly on its beats 18, 114, 242 and 370 (to within a frame), all two beats after its own bar lines, so bar one
is that grid's third beat: 0.874. On this grid the clap sits on beats 2 and 4 and the kick doubles on beat 3 of
every bar with drums. The analysis agrees (152.0, 0.874), and so does the tempo end to end: the last drop is
where 152.0 BPM puts it. It is not double time: the singing moves a line every two bars of this grid.

THE SONG, as whole bars (a fast pop song: four drops, each a chorus or the beat coming in):

    bars   0-3    intro: a pad and a swell, no drums
    bars   4-11   DROP 1: the beat comes in, nobody singing yet (the show is only beams in the haze here)
    bars  12-19   verse 1: four lines, the bass down (a line every two bars, each a pickup on beat 3 of an
                  odd bar that lands on the next bar line)
    bars  20-27   the pre-chorus: four lines; the bass drops out at 26 and the hook is pulled in
    bars  28-43   DROP 2: the chorus (four lines, the first lands on the drop), then the four lines of the
                  post-chorus over the same beat
    bars  44-59   verse 2: eight lines over a thin beat that builds from 53; the bass is out from 58
    bars  60-75   DROP 3: the chorus and the post-chorus again (an aside after its last line)
    bars  76-91   the breakdown: the pre-chorus and the post-chorus, nearly a cappella over a pad, building
                  from 85; the bass is out from 90
    bars  92-106  THE LAST DROP (the peak): the chorus and the post-chorus once more; the song stops dead
                  at 169.2 s, under the last line

THE STORY the pictures tell. A love song in the language of a church and a physics lab: creation, a touch,
heaven, fear, prayer, an altar and a bride, and the title's atom. So:
  * THE MOTIF is the atom. In the intro a point of light becomes a nucleus with one orbit, then two (made: the
    song's first line is about creation). Drop 1 is pure light: when the beat comes in there is no picture at
    all for eight bars, only beams in the haze (a sunburst, sheets, a vortex, a fan, a harp, scissoring planes).
    On every chorus drop the atom comes back bigger: three orbits, red and gold, on the first; three orbits
    throwing out electrons, seen double (splitting) in radioactive green on the second; the whole rainbow, out
    of a strobe riser and a blackout, at the peak. At the end its orbits close round a heart (the answer to the
    intro: what it was made of), and the title sits under it.
  * The title word: each chorus opens on it, and it never looks the same twice (`the_word`): red in a gold
    orbit of its own; glowing green in a ring of white rays; white inside twelve rainbow rays at the peak; under
    the atom in gold to close; a colour a letter in a burst of twenty rainbow beams on the last line.
  * The chorus scored literally: a figure with its arms up in a ring of rays (praise), two hands pressed in
    prayer, two hands that reach and touch with a spark, all spinning (no word on them: in a drop a word would
    have to hold still to be read). Each pass in its section's colours, bigger.
  * The post-chorus comes round four times and tells a small story each time (`fall`): a couple, a tangle (they
    forget), a mirror ball (the bliss), and a heart that cracks (it means nothing); then the couple twirls, the
    tangle spins as a dizzy face, sparkles, the heart falls in two and a burst for the aside; in the breakdown
    the couple turns slowly in blue, a spiral, sparkles, the heart beating faintly; at the end the credit, the
    atom closing round the heart, and the title.
  * Verse 1: a figure is drawn and then three (all of us); two hands meet; an eye opens in sparkles; a
    question mark (not understanding). Pre-chorus: an hourglass running (time running out); a theatre mask that turns from a smile
    to a frown (pretending); a dizzy face (the fear); the moon and its stars (the night). Verse 2: a heart that
    beats, a candle (the ceremony), two wedding rings, a clock at a minute to twelve (midnight) with markers
    ticking round; then a spiral, a figure curled up alone, a face in shock (scared), and lips (the kiss).
  * Between and under the pictures: beams, always moving, building by section; risers and blackouts into the
    drops; the riser into the peak is the longest.

ITS OWN LOOK, what sets it apart from the other songs: the lettering is Times Roman, a serif no other show uses,
always in one solid colour (a colour a letter only in the plain font, at the peak); the signature is the ORBIT:
pictures sit in rings of rays, the title in an orbit of its own, and the projector's own animations, the
A-Knot and the library's sequences come in as the big moments of each drop:
  * the A-Knot in five forms, never the same twice: in a hexagon (drop 2), radiating rays and tumbling in a
    diamond (drop 3), in every colour (the peak), and the plain mark over the artist's name in the credits;
  * the projector's own animations, full size, as the breakdown's big moments: a dancer throwing sparks as
    they fall in love, then lightning;
  * line looks from the library rather than the usual beam lists: a fan building into a star (intro), haze
    sunburst, scissor sheets, vortex, fan, harp and planes (drop 1), a tunnel flight and a cross opening into a star
    (verse 1), hyperspace, a star exploding, electrons crackling, rings rushing out, a supernova (the choruses),
    an infinity sign (forget everything), ticking clock markers and a twisting polygon tunnel (verse 2), a
    galaxy and a breathing spiral (the breakdown);
  * HAZE: drop 1 is the haze section; each later drop gets a haze sweep between its pictures on a 1-in-3 draw
    seeded by song and bar (`hazy`): this time drop 3.

COLOUR, a plan per section: cyan and white for the spark (intro, drop 1); violet and white for verse 1 (heaven);
blue and violet for the pre-chorus, red creeping in; red and gold for drop 2 (the heat of it); white and gold for
the altar half of verse 2, red and violet for its fear half; green, cyan and white for drop 3 (the glow of it);
blue and violet for the breakdown (tonight); THE WHOLE RAINBOW only from bar 92 (PEAK).

CREDITS: AZIYA, under the A-Knot, on the first line of the last post-chorus, two bars; then the atom closing round the heart; then
the title under the atom, two bars, and in its rainbow burst on the last line as the song stops.

Where the words go was measured on the song: the verse-1 lines from a spectrogram of the centre channel with the
repeating backing taken out (REPET-SIM): each line starts on beat 3 (and a bit) of an odd bar and is held across
the next bar line, so it is good to about an eighth there; the rest of the song follows the same two-bar phrase
(the analysis' vocal onsets agree to about half a beat), with verse 2's longer lines starting half a beat
earlier. `.venv/bin/python -m shows.tracks.atomic --slots --no-words` prints where each line lands without
printing it.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from dataclasses import replace
from pathlib import Path

from lightelf import art, show

from .. import icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, MAGENTA, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "atomic"
ARTIST = "Aziya"
CREDITS = ("AZIYA",)
AUDIO = "music/atomic.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "atomic-lyrics.txt"
DURATION = 169.19

BPM = 151.997
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.874                     # the first downbeat (the kick grid's first beat, 0.085 s, is two beats before it)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (4, "DROP 1: the beat comes in"), (12, "verse 1"), (20, "pre-chorus"), (26, "the bass drops out"),
    (28, "DROP 2: chorus"), (36, "post-chorus"), (44, "verse 2: the altar"), (52, "verse 2: the fear"),
    (60, "DROP 3: chorus"), (68, "post-chorus"), (76, "breakdown"), (84, "breakdown: post-chorus"),
    (92, "THE LAST DROP: RAINBOW"), (100, "post-chorus: credits")]
DROPS = (4, 28, 60, 92)                      # bars whose downbeat lands out of a blackout
PEAK = 92                                    # the rainbow waits for this bar
BLACKOUT = 0.72
HAZE_ODDS = 1 / 3                            # each drop after the first gets a haze sweep between its pictures on this chance


def hazy(drop: int) -> bool:
    """Whether drop `drop` (its bar) gets a haze sweep: a 1-in-3 draw, the same every build (seeded by song and bar)."""
    return random.Random(f"{TITLE}:{drop}").random() < HAZE_ODDS

WORD = TITLE.upper()
OWN_WORDS = (WORD,)                          # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: not spelt out here). One word
# of verse 2 is about wanting to be dead: that line gets a picture, never its word.
BLOCKED = {"b2c9df8c", "29db7a5c", "4229d691", "5b83a5f9", "964d72e7"}

# Where the voice is: the page's stanzas in its order, (prefix, first index, the odd bar its first line starts in).
# A line starts on beat ONSET[prefix] of its bar (counting from 0) and is sung for about five beats; one line
# every two bars. Verse 1's first two lines start a little earlier.
STANZAS = [("a", 0, 11), ("b", 0, 19), ("c", 0, 27), ("d", 0, 35), ("e", 0, 43), ("e", 4, 51), ("c", 4, 59), ("d", 4, 67),
           ("b", 4, 75), ("d", 8, 83), ("c", 8, 91), ("d", 12, 99)]
ONSET = {"a": 2.75, "b": 2.75, "c": 2.75, "d": 2.75, "e": 2.25}
EARLY = {"a0": 2.6, "a1": 2.6, "e0": 3.0}
SUNG = 5.0                                    # beats a line is sung for
ASIDES = [(74, 3.0, "again")]                 # the aside after the second post-chorus' last line


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  verse 2' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the order of the lyrics page (no section headers: its sung lines are dealt out in order
    to these line slots, its bracketed aside to the ad-lib slot)."""
    S, part, out = Slot, ("song", 0), []
    for prefix, first, n in STANZAS:
        for i in range(4):
            role = f"{prefix}{first + i}"
            out.append(S(n + 2 * i + EARLY.get(role, ONSET[prefix]) / 4, SUNG, "line", part, role=role))
    return out + [S(n + b / 4, 1, "adlib", part, role=role) for n, b, role in ASIDES]


def lyrics_source() -> str:
    """The pasted lyrics page at music/atomic-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':10} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:10} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def _orbit(tilt: float, rx: float = 96, ry: float = 32, n: int = 10) -> list:
    """One electron orbit: an ellipse tipped `tilt` degrees."""
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return [[rx * math.cos(2 * math.pi * i / n) * c - ry * math.sin(2 * math.pi * i / n) * s,
             rx * math.cos(2 * math.pi * i / n) * s + ry * math.sin(2 * math.pi * i / n) * c] for i in range(n + 1)]


def _electron(tilt: float, phase: float, rx: float = 96, ry: float = 32) -> list:
    """A small diamond riding an orbit at `phase` (degrees round it)."""
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    x0, y0 = rx * math.cos(math.radians(phase)), ry * math.sin(math.radians(phase))
    x, y = x0 * c - y0 * s, x0 * s + y0 * c
    return [[x, y + 9], [x + 9, y], [x, y - 9], [x - 9, y], [x, y + 9]]


def atom(k: int = 0) -> list:
    """The atom, built up a step at a time: 0 a nucleus and one orbit; 1 two orbits; 2 three (the symbol); 3 three
    orbits with an electron on each, flung on; 4 the orbits closed round a heart for a nucleus."""
    k %= 5
    tilts = ((0,), (30, -30), (0, 60, -60), (0, 60, -60), (0, 60, -60))[k]
    out = [(0, _orbit(t, n=12 if k < 3 else 10)) for t in tilts]
    if k == 4:
        heart = icons.heart(0)[0][1]
        out.append((1, [[x * 0.3, y * 0.3] for x, y in heart][::2] + [[heart[-1][0] * 0.3, heart[-1][1] * 0.3]]))
    else:
        out.append((1, _arc(0, 0, 13 + 3 * min(k, 2), 13 + 3 * min(k, 2), 90, 450, 6)))
    if k == 3:
        out += [(1, _electron(t, p)) for t, p in zip(tilts, (20, 140, 260))]
    elif k < 3:
        out.append((1, _electron(tilts[0], 40 + 70 * k)))
    return out


def rings(k: int = 0) -> list:
    """Two wedding rings linked: 0 side by side; 1 with a stone that glints on the front one."""
    out = [(0, _arc(-30, -10, 52, 52, 90, 450, 12)), (1, _arc(32, 10, 52, 52, 90, 450, 12))]
    if k % 2:
        out += [(0, [[-30, 42], [-44, 56], [-30, 72], [-16, 56], [-30, 42]]),
                (1, [[-30, 80], [-30, 96]]), (1, [[-52, 70], [-62, 78]]), (1, [[-8, 70], [2, 78]])]
    return out


def lips(k: int = 0) -> list:
    """A kiss: 0 lips; 1 the lips puckered, with a small heart floating up from them."""
    w = (96, 70)[k % 2]
    upper = [[-w, 0], [-w * 0.55, w * 0.32], [-w * 0.2, w * 0.36], [0, w * 0.22], [w * 0.2, w * 0.36], [w * 0.55, w * 0.32], [w, 0]]
    lower = [[w, 0], [w * 0.5, -w * 0.38], [0, -w * 0.46], [-w * 0.5, -w * 0.38], [-w, 0]]
    out = [(0, upper + lower[1:]), (1, [[-w * 0.8, 0], [w * 0.8, 0]])]
    if k % 2:
        out.append((1, [[x * 0.22 + 52, y * 0.22 + 72] for x, y in icons.heart(0)[0][1][::2]]))
    return out


def mask(k: int = 0) -> list:
    """A theatre mask: 0 smiling; 1 the same face frowning (the pretence slips)."""
    face = _arc(0, 4, 74, 92, 90, 450, 14)
    smile = 1 if k % 2 == 0 else -1
    eye = lambda x: _arc(x, 26, 18, 9, 0, 360, 6)
    mouth = _arc(0, -30 + 18 * (smile < 0), 36, 18, (200, 20)[smile < 0], (340, 160)[smile < 0], 5)
    return [(0, face), (1, eye(-28)), (1, eye(34)), (1, mouth)]


def praying(k: int = 0) -> list:
    """Two hands pressed together in prayer, fingers up: 0 the hands; 1 with light going up off the fingertips."""
    hands = [[-6, -52], [-32, -40], [-40, -6], [-30, 34], [-14, 74], [0, 94], [14, 74], [30, 34], [40, -6], [32, -40], [6, -52]]
    out = [(0, hands), (0, [[-48, -96], [-48, -52], [48, -52], [48, -96]]), (1, [[0, 90], [0, -48]]),
           (1, [[-36, -18], [-16, 0], [-12, 22]]), (1, [[36, -18], [16, 0], [12, 22]])]
    if k % 2:
        out += [(1, [[x * 0.3, 102 - 6 * abs(x) / 100], [x * 0.6, 122 - 14 * abs(x) / 100]]) for x in (-90, 0, 90)]
    return out


PICTURES = {
    "atom": icons.Icon(atom, 5, {6: 150}, "an atom built up a step at a time: one orbit, two, three, electrons flung on, "
                                          "then the orbits round a heart; spins"),
    "rings": icons.Icon(rings, 2, {8: 160}, "two wedding rings linked, then a stone that glints; turns like a coin"),
    "lips": icons.Icon(lips, 2, {11: 70}, "lips, then puckered with a little heart floating up"),
    "mask": icons.Icon(mask, 2, {8: 150}, "a theatre mask smiling, then frowning; turns like a coin"),
    "praying": icons.Icon(praying, 2, {11: 60, 5: 110}, "two hands pressed together in prayer, then light going up off them"),
}
icons.add(PICTURES, {"atom": (4, {"science", "party", "hype"}), "rings": (2, {"love", "wedding", "story"}),
                     "lips": (2, {"love", "story"}), "mask": (2, {"story", "theatre"}), "praying": (2, {"faith", "story", "calm"})})

# Pictures other songs drew (registered when the library loads every song) and what stands in if one is missing.
BORROWED = {"hourglass": "stopwatch", "candle": "sparkle", "moon": "sun", "mirror_ball": "sparkles", "wall_clock": "stopwatch"}
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        name = BORROWED[name]
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour, a colour a stroke (the peak only)."""
    return P(name, k, SIX, size, each=True, **how)


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def ring_round(color: str, rx: float = 330, ry: float = 120, tilt: float = 0, n: int = 16) -> list[list[int]]:
    """An orbit drawn round whatever is in the middle (the title word in orbit)."""
    pts = _orbit(tilt, rx, ry, n)
    c = art.COLORS[color]
    return [[round(pts[0][0]), round(pts[0][1]), 0, 0]] + [[round(x), round(y), c, 0] for x, y in pts[1:]]


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 13                                   # points: a tenth of a second spare on every frame's send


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
             motion_: dict | None = None, **how) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat for `beats`: a Program list (a seq:,
        reel: or prog: look) only if it can be sent in time, a drawn frame (logo:, haze:, geo:) through `pic`, so
        it is thinned to the room like any picture. The cue carries the look's id as `look`."""
        from .. import library
        step = next(st for st in library.get(look_id).steps(grid=G, beats=beats, **how) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, step.points, motion_ or step.motion, role=role)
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
            cue = self._add(cue, scenes=scenes)
        if cue is not None:
            cue.look = look_id
        return cue

    def run(self, n: float, label: str, specs, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat: `specs` a beam pattern (motion's), or (look id, colours) for a library look."""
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
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:                                       # dark lead inside the frame, keeping a tenth of a second spare
            points = motion.hard_fit(points, self.room(at) - 5)
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (self.room(at) - 5 - len(points)) / motion.WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def line(self, role: str, first: tuple, second: tuple | None, beams: tuple | None, after: float = 3.0) -> None:
        """One sung line, two bars: `first` (what, points, motion, names[, text]) whole on its onset; `second` the
        same, `after` beats later (the picture's next step, or it with the line's word, which needs the room
        three beats give); then `beams` (label, specs) 2.8 beats after the last frame (a list needs that long
        after a frame) until the next line."""
        n, b = self.on(role)
        self.pic(n, b, first[0], first[1], first[2], role=role, names=first[3], text=first[4] if len(first) > 4 else None)
        start = b + 2.8
        if second:
            self.pic(n, b + after, second[0], second[1], second[2], role=role, names=second[3],
                     text=second[4] if len(second) > 4 else None)
            start = b + after + 2.8
        if beams:
            nb, bb = n + int(start // 4), round(start % 4, 1)
            span = round(8 - (start - b), 1)
            if span >= 1.2:
                self.run(nb, beams[0], beams[1], span, beat=bb)


    def dense(self, role: str, first: tuple, beams: tuple, more: tuple | None = None) -> None:
        """One sung line in a drop: ONE frame whole on its onset (the picture, with the line's word under it when
        there is one), then beams until the next line: `beams` (label, specs) 2.8 beats on, and `more` chained
        after it on the half (the next line's frame then has room for a picture only)."""
        n, b = self.on(role)
        self.pic(n, b, first[0], first[1], first[2], role=role, names=first[3], text=first[4] if len(first) > 4 else None)
        start = b + 2.8
        nb, bb = n + int(start // 4), round(start % 4, 1)
        self.run(nb, beams[0], beams[1], 2.6 if more else 5.2, beat=bb)
        if more:
            start += 2.6
            self.run(n + int(start // 4), more[0], more[1], 2.6, beat=round(start % 4, 1))


def haze(look_id: str, colors: tuple) -> tuple[list, dict]:
    """A haze look from the shared library as (points, motion): long lines and few points, made to be seen in the
    haze rather than as a picture on the wall."""
    from .. import library
    step = next(st for st in library.get(look_id).steps(grid=G, colors=colors) if st.points)
    return step.points, step.motion


def knot(colors: tuple = ("white",)) -> list:
    """The A-Knot mark itself (logo:knot), as points."""
    from .. import library
    return next(st for st in library.get("logo:knot").steps(grid=G, colors=colors) if st.points).points


def halo(points: list, color: str, count: int = 8) -> list[list[int]]:
    """A picture in a ring of short rays (a quiet moment still moves: the ring turns and warps with it)."""
    return points + motion.rays_round(count, color, 255, 335)


SLIDE = ({11: 60}, {11: 80}, {11: 50}, {11: 100})


def slide(k: int) -> dict:
    """The motion for a picture with a word under it: a warp, a different gear each time. Never a scroll: the
    frame wraps round the wall and cuts the word in two in the middle of being read."""
    return dict(SLIDE[k % len(SLIDE)])


def with_word(picture: list, said: str | None, scheme: str, budget: int = 64, height: float = 140) -> list[list[int]]:
    """A picture with a word of the line under it (or the picture alone, bigger, when there is no word)."""
    if not said:
        return picture
    return art.shift(picture, scale=0.5, dy=165) + word(said, scheme, budget, height, 300, y=-140)


TITLE_FONT = "Times Roman"                   # this song's lettering: a serif no other show uses, always one colour


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title word, a different way each time, and always clean enough to read: (points, motion, how). The
    serif is only ever one colour; a colour a letter is the plain font, and only at the peak."""
    if k == 0:
        ring = ring_round("yellow", 300, 105, 12, 16)
        return word(WORD, "red", max(40, min(90, room - len(ring))), 150, 290, font=TITLE_FONT) + ring, {11: 60}, \
            "in red, in a gold orbit of its own (Times Roman)"
    if k == 1:
        rays = motion.rays_round(12, "white", 255, 335)
        return word(WORD, "green", max(40, min(90, room - len(rays))), 160, 300, font=TITLE_FONT) + rays, {11: 70}, \
            "glowing green in a ring of white rays (Times Roman)"
    if k == 2:
        burst = motion.radial(12, SIX, 335, 270)
        return word(WORD, "white", max(40, min(95, room - len(burst))), 170, 300, font=TITLE_FONT) + burst, {11: 130}, \
            "in white inside twelve rainbow rays (Times Roman)"
    if k == 3:
        return P("atom", 2, ("yellow", "white"), 95, y=200) + word(WORD, "gold", min(100, room - 45), 160, 310, y=-110, font=TITLE_FONT), \
            {11: 230}, "under the atom, in gold (Times Roman)"
    burst = motion.radial(12, SIX, 330, 250)
    return motion.lettering(WORD, "Futural", "rainbow", 170, budget=max(40, min(120, room - len(burst))), width=280) + burst, \
        {11: 225}, "a colour a letter in a burst of twelve rainbow beams (Futural)"


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-3: a pad and a swell. A point of light becomes a nucleus with one orbit, cyan and white, inside a
    slowly turning ring of beams; the riser; dark; then the beat."""
    m = motion
    s.dark(-0.8, "dark")
    s.beams(0, "Intro: two sheets of light, cyan and white, turning slowly", busy(m.twin(CYAN, WHITE, 0), "twist")[:8], 2)
    s.pic(0, 2.0, "Intro: a spark: the nucleus and its first orbit, spinning", P("atom", 0, ("cyan", "white"), 170), {6: 150}, names=("atom",))
    s.run(1, "Intro: beams multiplying into a spinning star round the spark", ("seq:fan_build", ("cyan", "white")), 2.0, beat=1)
    s.pic(1, 3.0, "Intro: the atom grows a second orbit", P("atom", 1, ("white", "cyan"), 200), {6: 170, 11: 40}, names=("atom",))
    s.rise(2, "Riser: the spark strobes faster and faster, cyan and white", lambda i: spec(m.STAR8, color=(CYAN, WHITE)[i % 2],
           rotate=(64 - 6 * i) % 65, zoom=220), 4.0, 0.3, 0.1, beat=2.0)


def _drop1(s: Score) -> None:
    """Bars 4-11: the beat comes in, nobody singing, and THE SHOW IS ONLY LIGHT IN THE HAZE: no picture for eight
    bars. Few points, long lines: a sunburst of beams on the downbeat, a scissor of sheets, a vortex, a fan
    swinging, one sheet turning, the harp, two planes scissoring; cyan, blue and white; thinned out into the verse."""
    m = motion
    pts, _ = haze("haze:sunburst_breathe", ("cyan", "white"))
    s.hit(4, "DROP 1: the beat comes in as light: a sunburst of beams in the haze, wheeling (haze:sunburst_breathe)", pts, {6: 225},
          look="haze:sunburst_breathe")
    s.run(4, "Drop 1, in the haze: an X of sheets opening and closing, cyan and blue", ("reel:scissor", ("cyan", "blue")), 2.4, beat=3)
    s.lit(5, "Drop 1, in the haze: the scissor of sheets, flipping faster", busy(m.scissor(CYAN, BLUE, 1), "flip")[:8], 2.6, beat=1.4)
    s.look(6, 0, "haze:beam_vortex", "Drop 1, in the haze: a vortex of beams, wheeling fast", motion_={6: 235}, colors=("cyan", "blue"))
    s.lit(6, "Drop 1, in the haze: one sheet of light, pumping, white", busy(m.beam(WHITE, 1))[:8], 3.0, beat=3)
    s.look(7, 2, "haze:fan_swing", "Drop 1, in the haze: a fan of beams sweeping round, cyan and white", motion_={6: 215}, colors=("cyan", "white"))
    s.lit(8, "Drop 1, in the haze: the lattice chase, cyan and white", m.lattice(CYAN, WHITE, 0)[:8], 3.0, beat=1)
    s.look(9, 0, "haze:harp_sweep", "Drop 1, in the haze: a laser harp sweeping fast, blue and white", colors=("blue", "white"))
    s.lit(9, "Drop 1, in the haze: curtains of beams scanning, cyan and blue", busy(m.curtain(CYAN, BLUE, 0), "flip")[:8], 2.0, beat=3)
    s.look(10, 1, "haze:scissor_planes", "Drop 1, in the haze: two planes of light scissoring and wheeling, cyan and white",
           motion_={6: 220, 7: 170}, colors=("cyan", "white"))
    s.lit(11, "Drop 1 thins: the star, a cross, a V, one sheet", m.take_away(CYAN, WHITE), 2.4)


def _verse1(s: Score) -> None:
    """Bars 12-19: verse 1, the bass down. Violet and white. A figure drawn, then three; two hands that meet with a
    spark; an eye opening, then sparkles round it; a question mark turning."""
    m = motion
    vw, wv = ("purple", "white"), ("white", "purple")
    s.line("a0", ("Verse 1, line 1: a figure, alone, turning in a ring of rays", halo(P("person", 0, vw, 210), "white"), {8: 165}, ("person",)),
           ("Verse 1, line 1: all of us: three figures, waving, turning like a coin", P("people", 1, wv, 260), {8: 170}, ("people",)),
           ("Verse 1: one violet sheet, pumping", busy(m.beam(VIOLET, 1))[:6]))
    last = s.key("a1")
    s.line("a1", ("Verse 1, line 2: two hands reach for each other in a ring of rays", halo(P("touch", 1, vw, 220), "purple"), {11: 130}, ("touch",)),
           ("Verse 1, line 2: they touch, with a spark", P("touch", 3, ("white", "yellow"), 270), {11: 110}, ("touch",)) if not last else
           ("Verse 1, line 2: they touch, and the line's last word (Script, dusk)", P("touch", 3, ("purple", "white"), 150, y=170) +
            word(last, "dusk", 64, 150, 280, y=-120, font="Script"), slide(1), ("touch",), last),
           ("Verse 1: petals opening and closing, violet", m.bloom(VIOLET, WHITE, 0)))
    s.line("a2", ("Verse 1, line 3: an eye opens in a ring of rays", halo(P("eye", 0, wv, 220), "purple", 10), {6: 120, 11: 60}, ("eye",)),
           ("Verse 1, line 3: sparkles round it, turning", P("sparkles", 0, ("white", "purple"), 280), {6: 160}, ("sparkles",)),
           ("Verse 1: rings rushing past, a flight down a tunnel, violet", ("seq:tunnel_run", ("purple", "white"))))
    s.line("a3", ("Verse 1, line 4: a question mark in a ring of rays, turning like a coin", halo(P("question", 0, vw, 220), "white"), {8: 180}, ("question",)),
           ("Verse 1, line 4: and tipping the other way, spinning", P("question", 1, ("white", "blue"), 260), {6: 200}, ("question",)),
           ("Verse 1: a cross opening into a star as it turns, violet and blue", ("seq:cross_to_star", ("purple", "blue"))))


def _prechorus(s: Score, first: str, pass_: int) -> None:
    """The pre-chorus: an hourglass running; a theatre mask that smiles, then frowns; a dizzy face; the moon and
    its stars. Blue and violet, red creeping in (pass 0); in the breakdown (pass 1) the same, slower, in blue."""
    m = motion
    k = int(first[1:])
    hue = (("blue", "purple"), ("blue", "white"))[pass_]
    roles = [f"b{k + i}" for i in range(4)]
    beams = ((("Pre-chorus: a sweep of beams, blue, flickering", m.strobe(busy(m.sweep(BLUE, VIOLET, 0)), 3)[:9]),
              ("Pre-chorus: rails sliding past, violet, flickering", m.strobe(busy(m.rails(VIOLET, BLUE, 0)))[:8]),
              ("Pre-chorus: the scissor, violet and red, flickering", m.strobe(busy(m.scissor(VIOLET, RED, 0), "flip"), 3)[:9]),
              None),
             (("Breakdown: a galaxy drawing itself, spinning up, shrinking away", ("seq:galaxy", ("blue", "white"))),
              ("Breakdown: two beams orbiting, blue and white", m.orbit(BLUE, WHITE, 0)),
              ("Breakdown: a spiral breathing in and out, violet", ("seq:spiral_breath", ("purple", "blue"))),
              ("Breakdown: petals opening and closing, blue", m.bloom(BLUE, WHITE, 1))))[pass_]
    end = s.key(roles[0])
    s.line(roles[0], ("Pre-chorus, line 1: an hourglass, its sand running, in a ring of rays", halo(P("hourglass", 1 + pass_, hue, 220), hue[1]), {8: 175}, ("hourglass",)),
           ("Pre-chorus, line 1: the hourglass nearly run out" if not end else "Pre-chorus, line 1: the line's last word under the hourglass (Futural, frost)",
            P("hourglass", 3, ("white", hue[0]), 260) if not end else P("hourglass", 3, ("white", hue[0]), 110, y=180) + word(end, "frost", 56, 140, 240, y=-120),
            slide(3) if end else {8: 170}, ("hourglass",), *(() if not end else (end,))), beams[0])
    s.line(roles[1], ("Pre-chorus, line 2: a theatre mask, smiling, in a ring of rays, turning like a coin", halo(P("mask", 0, hue, 220), hue[1]), {8: 180}, ("mask",)),
           ("Pre-chorus, line 2: the mask turns to a frown", P("mask", 1, (("red", "purple"), ("purple", "white"))[pass_], 260), {8: 175}, ("mask",)),
           beams[1])
    s.line(roles[2], ("Pre-chorus, line 3: a dizzy face, its eyes turning, in a ring of rays", halo(P("dizzy", pass_, hue, 220), hue[1], 10), {6: 185}, ("dizzy",)),
           ("Pre-chorus, line 3: the fear: a burst, punching out", P("shock", pass_, (("red", "purple"), ("white", "blue"))[pass_], 260), {6: 170}, ("shock",)),
           beams[2])
    tonight = s.key(roles[3])
    second = (("Pre-chorus, line 4: the moon, and its last word (Script, night)", P("moon", 1, ("white", "blue"), 110, y=180) +
               word(tonight, ("dusk", "royal")[pass_], 70, 150, 300, y=-110, font="Script"), slide(2), ("moon",), tonight) if tonight else
              ("Pre-chorus, line 4: the stars twinkle", P("moon", 1, ("white", "blue"), 270), {11: 60}, ("moon",)))
    if pass_ == 0:              # the bass drops out under it: the riser into drop 2 follows
        s.line(roles[3], ("Pre-chorus, line 4: the moon and two stars in a ring of rays", halo(P("moon", 0, hue, 230), hue[1]), {6: 140, 11: 60}, ("moon",)), None, None)
        _riser(s, 26, (RED, GOLD, WHITE), "red, gold and white", 4.0, 2.0, k=2)
    else:
        s.line(roles[3], ("Pre-chorus, line 4: the moon and two stars in a ring of rays", halo(P("moon", 0, hue, 230), hue[1]), {6: 140, 11: 60}, ("moon",)), second, None)     # the post-chorus' first frame (a word) needs the room


def _riser(s: Score, n: int, colours: tuple, named: str, beats: float = 4.4, beat: float = 2.0, k: int = 0) -> None:
    """A riser into the drop on bar n + 2: strobes accelerating from beat `beat` of bar n."""
    m = motion
    shape = (m.STAR12, m.STAR8, m.STAR5)[k % 3]
    s.rise(n, f"Riser: the star strobes faster and faster, {named}",
           lambda i: spec(shape, color=colours[i % len(colours)], rotate=(64 - 7 * i) % 65, zoom=230), beats, 0.3, 0.1, beat=beat)


def _chorus(s: Score, first: str, pass_: int) -> None:
    """The chorus: the drop lands on its first line. THE ATOM (bigger each time) and then the title word; a figure
    with its arms up in rays; hands in prayer; two hands that reach and touch."""
    m, r = motion, motion.rainbow
    k = int(first[1:])
    roles = [f"c{k + i}" for i in range(4)]
    n0 = s.on(roles[0])[0] + 1                                         # the drop's bar
    if pass_ == 0:
        hue, A, B = ("red", "yellow"), RED, GOLD
        s.hit(n0, "DROP 2: THE ATOM, three orbits, red and gold, inside twenty beams, spinning",
              P("atom", 2, hue, 170) + m.radial(20, hue, 330, 215), {6: 210}, role=roles[0], names=("atom",))
    elif pass_ == 1:
        hue, A, B = ("green", "white"), GREEN, CYAN
        s.hit(n0, "DROP 3: THE ATOM throwing out electrons, green and white, seen double: splitting",
              icons.double_vision(P("atom", 3, ("white",), 170), 30, ("green", "white"), rise=10, back=P("atom", 2, ("white",), 170)[::2]) +
              m.radial(10, ("green", "cyan"), 335, 245),
              {6: 220}, role=roles[0], names=("atom",))
    else:
        hue, A, B = ("yellow", "red"), RED, GOLD
        s.hit(n0, "THE RAINBOW AT LAST: THE ATOM in every colour inside thirty beams, spinning flat out",
              R("atom", 3, 170) + m.radial(30, SIX, 335, 225), {6: 230}, role=roles[0], names=("atom",))
    pts, mo, how = the_word(pass_, s.room(bar(n0, 2.5)) - 5)
    s.pic(n0, 2.5, f"Chorus, line 1: '{WORD}' {how}", pts, mo, role=roles[0], names=(), text=WORD)
    paint = (lambda name, k_, size: P(name, k_, hue, size)) if pass_ < 2 else (lambda name, k_, size: R(name, k_, size))
    ring = lambda count=8: m.rays_round(count, hue[1] if pass_ < 2 else "cyan", 255, 335)
    s.dense(roles[1], ("Chorus, line 2: praise: a figure with both arms up in a ring of rays, spinning",
                       paint("person", 2, 210) + ring(10), {6: 205}, ("person",)),
            (("Chorus: the A-Knot in a hexagon, turning, red and gold", "Chorus: the A-Knot radiating rays, green and white",
              "Chorus: the A-Knot in every colour, turning")[pass_],
             (("logo:knot_hexagon", ("red", "yellow"), {6: 210}), ("logo:knot_halo", ("green", "white"), {6: 200, 8: 180}),
              ("logo:knot_rainbow", SIX, {6: 215}))[pass_]))
    # lines 3 and 4 are pictures that spin, no word: in a drop the word would have to hold still to be read
    strobe = busy(m.star_strobe(A, B, 1)) if pass_ < 2 else busy(r(m.star_strobe, 1))
    s.dense(roles[2], ("Chorus, line 3: two hands pressed together in prayer, light going up off them, in rays, spinning",
                       paint("praying", 1, 230) + ring(), {6: 205}, ("praying",)),
            (("Chorus: a starburst rushing at you, hyperspace, red and gold", "Chorus: white starbursts popping, electrons, green",
              "Chorus: a supernova, starburst then rings, every colour")[pass_],
             (("seq:warp", ("red", "yellow")), ("seq:crackle", ("green", "white")), ("seq:supernova", SIX))[pass_]),
            ("Chorus: the star strobes", m.strobe(strobe)[:8]))
    s.dense(roles[3], ("Chorus, line 4: two hands touch with a spark, in rays, spinning", paint("touch", 3, 240) + ring(), {6: 215}, ("touch",)),
            (("Chorus: a star exploding from a point, red and gold", "Chorus: rings rushing outwards, green and cyan",
              "Chorus: starbursts and rainbow rings on the pulse")[pass_],
             (("reel:star_burst", ("red", "yellow")), ("reel:tunnel", ("green", "cyan")), ("reel:supernova", SIX))[pass_]))   # the post-chorus' first frame (a word) needs the room after it


def fall(s: Score, first: str, pass_: int) -> None:
    """The post-chorus, four times, a different small story each time: they fall in love, forget, the bliss, and
    it means nothing."""
    m, r = motion, motion.rainbow
    k = int(first[1:])
    roles = [f"d{k + i}" for i in range(4)]
    hue = (("red", "yellow"), ("green", "white"), ("blue", "purple"), ("yellow", "red"))[pass_]
    A, B = ((RED, GOLD), (GREEN, CYAN), (BLUE, VIOLET), (RED, GOLD))[pass_]
    paint = (lambda name, k_, size, **how: P(name, k_, hue, size, **how)) if pass_ < 3 else (lambda name, k_, size, **how: R(name, k_, size, **how))
    word_scheme = ("fire", "lime", "royal", "rainbow")[pass_]
    quiet = pass_ == 2
    beams = ((busy(m.lattice(A, B, 0), "twist"), busy(m.gate_rush(A, B, 0)), busy(m.curtain(A, B, 1), "flip"), busy(m.scissor(A, B, 1))),
             (busy(m.lattice(A, WHITE, 1), "twist"), busy(m.gate_rush(A, WHITE, 1), "twist"), busy(m.curtain(A, B, 0), "flip"), busy(m.star_chase(A, WHITE, 0))),
             (m.orbit(A, WHITE, 1), m.liquid(B, 1), m.iris(A, WHITE, 1), m.weave(A, B, 1)),
             (busy(r(m.fan_scan, 0)), busy(r(m.gate_rush, 1), "twist"), busy(r(m.tunnel, 0), "twist"), busy(r(m.star_chase, 1))))[pass_]
    if pass_ < 2:
        _fall_dense(s, roles, pass_, hue, paint, word_scheme, beams, A, B)
        return
    if pass_ == 2:
        _fall_quiet(s, roles, hue, paint, word_scheme, beams, A, B)
        return
    if pass_ == 3:
        # the last time: the credit takes the first line, with a small heart
        n, b = s.on(roles[0])
        credit = motion.lettering(CREDITS[0], "Futural", "rainbow", 190, budget=80, width=300)
        s.pic(n, b, f"Credit: '{CREDITS[0]}', a colour a letter, under the A-Knot in white (Futural, rainbow; logo:knot)",
              art.shift(knot(), scale=0.4, dy=215) + art.shift(credit, dy=-50), {11: 235}, role=roles[0], names=("knot",), text=CREDITS[0], least=0.6)
    else:
        love = s.key(roles[0])
        s.line(roles[0], ("Post-chorus, line 1: two people, hand in hand, turning like a coin", paint("couple", 0, 240), {8: 140 if quiet else 165}, ("couple",)),
               ("Post-chorus, line 1: they twirl" if not love else "Post-chorus, line 1: the couple, and the line's last word",
                paint("couple", 1, 260) if not love else art.shift(paint("couple", 1, 130), dy=170) + word(love, word_scheme, 56, 150, 260, y=-130),
                {11: 80}, ("couple",), *(() if not love else (love,))), ("Post-chorus: beams", beams[0]))
    forget = s.key(roles[1])
    s.line(roles[1], ("Post-chorus, line 2: " + ("a tangle, tumbling", "a dizzy face, spinning", "a spiral, turning slowly", "the atom closes round a heart")[pass_],
                      (paint("scribble", 0, 250), P("dizzy", 2, hue, 250), paint("spiral", 0, 260), R("atom", 4, 250))[pass_],
                      ({7: 160, 8: 150}, {6: 190}, {6: 140}, {6: 215})[pass_], (("scribble",), ("dizzy",), ("spiral",), ("atom",))[pass_]),
           ("Post-chorus, line 2: " + ("a new tangle", "the face tips", "the spiral spins faster", "the heart in the atom beats")[pass_]
            + (" and the line's last word" if forget and pass_ < 3 else ""),
            (art.shift(paint(("scribble", "dizzy", "spiral", "atom")[pass_], (1, 3, 2, 4)[pass_], 120), dy=175) + word(forget, word_scheme, 64, 130, 310, y=-120))
            if forget and pass_ < 3 else (paint("scribble", 1, 270), P("dizzy", 3, hue, 270), paint("spiral", 2, 280), R("atom", 4, 285))[pass_],
            ({11: 120}, {11: 120}, {11: 120}, {6: 230})[pass_], (("scribble",), ("dizzy",), ("spiral",), ("atom",))[pass_], *((forget,) if forget and pass_ < 3 else ())),
           ("Post-chorus: beams", beams[1]) if pass_ < 3 else None)     # the title that follows needs the room
    if pass_ == 3:
        # the title under the atom, two bars, then on the last line in its burst; then dark as the song stops
        n, b = s.on(roles[2])
        pts, mo, how = the_word(3, s.room(bar(n, b)) - 5)
        s.pic(n, b, f"The title: '{WORD}' {how}", pts, mo, role=roles[2], names=("atom",), text=WORD)
        n, b = s.on(roles[3], 0.5)          # half a beat into the last line, so the title before it reads for two bars
        pts, mo, how = the_word(4, s.room(bar(n, b)) - 5)
        s.pic(n, b, f"The title again on the last line: '{WORD}' {how}", pts, mo, role=roles[3], names=("rays",), text=WORD)
        s.dark(DURATION - 0.25, "end")
        return
    bliss = s.key(roles[2])
    s.line(roles[2], ("Post-chorus, line 3: " + ("a mirror ball, its facets turning", "sparkles, spinning", "sparkles, turning slowly")[pass_],
                      (paint("mirror_ball", 0, 250), paint("sparkles", 0, 270), paint("sparkles", 1, 260))[pass_], ({11: 90}, {6: 200}, {6: 130})[pass_],
                      (("mirror ball",), ("sparkles",), ("sparkles",))[pass_]),
           ("Post-chorus, line 3: " + ("the ball glints", "they swap", "they swap")[pass_] + (" over the line's last word" if bliss else ""),
            (art.shift((paint("mirror_ball", 1, 120), paint("sparkles", 1, 120), paint("sparkles", 0, 120))[pass_], dy=175) +
             word(bliss, word_scheme, 60, 150, 280, y=-120)) if bliss else
            (paint("mirror_ball", 2, 270), paint("sparkles", 1, 290), paint("sparkles", 0, 280))[pass_],
            ({6: 160}, {6: 220}, {6: 150})[pass_], (("mirror ball",), ("sparkles",), ("sparkles",))[pass_], *((bliss,) if bliss else ())),
           ("Post-chorus: beams", beams[2]))
    first_ = ("Post-chorus, line 4: " + ("a heart, cracked down the middle", "the heart falls in two", "a heart, beating faintly")[pass_],
              paint("heart", (2, 3, 1)[pass_], 240), {11: (90, 160, 40)[pass_]}, ("heart",))
    if pass_ == 0:
        s.line(roles[3], first_, ("Post-chorus, line 4: the heart falls in two", paint("heart", 3, 260), {11: 150}, ("heart",)),
               ("Drop 2 thins: the star, a cross, a V, one sheet", m.take_away(A, B)))
    elif pass_ == 1:            # then the aside: a burst on it
        s.line(roles[3], first_, None, None)
        s.pic(*s.on("again"), "Post-chorus, the aside: a burst, punching out", paint("shock", 1, 280), {6: 190}, role="again", names=("shock",))
    else:                       # the riser into the peak follows: the longest, every colour still held back
        s.line(roles[3], first_, None, None)
        _riser(s, 90, (WHITE, RED, GOLD), "white, red and gold", 4.0, 2.0, k=0)


def _fall_dense(s: Score, roles: list, pass_: int, hue: tuple, paint, scheme: str, beams: tuple, A: int, B: int) -> None:
    """The post-chorus in drops 2 and 3: a frame a line (the picture, and the line's word under it), beams between."""
    m = motion
    love, forget, bliss = s.key(roles[0]), s.key(roles[1]), s.key(roles[2])
    if pass_ == 0:              # drop 2 keeps the middle word only: the frames round it spin
        love = bliss = None
    s.dense(roles[0], ("Post-chorus, line 1: two people, " + ("hand in hand", "twirling")[pass_] + (", the line's last word under them" if love else ", turning like a coin"),
                       with_word(paint("couple", pass_, 250), love, scheme), slide(pass_ + 2) if love else {6: 205}, ("couple",), *((love,) if love else ())),
            ("Post-chorus: beams", beams[0]))
    s.dense(roles[1], ("Post-chorus, line 2: " + ("a tangle, tumbling", "a dizzy face, spinning")[pass_] + (", the line's last word under it" if forget else ""),
                       with_word((paint("scribble", 1, 250), P("dizzy", 2, hue, 250))[pass_], forget, scheme, 70),
                       (slide(pass_ + 3) if forget else ({7: 170, 8: 160}, {6: 210})[pass_]), (("scribble",), ("dizzy",))[pass_], *((forget,) if forget else ())),
            ("Post-chorus: everything, forever: an infinity sign flipping, red and gold", ("geo:infinity_flip", ("red", "yellow"), {7: 200, 8: 190})) if pass_ == 0 else
            ("Post-chorus: the A-Knot in a diamond, tumbling, green and white", ("logo:knot_diamond", ("green", "white"), {6: 205, 8: 205})))
    s.dense(roles[2], ("Post-chorus, line 3: " + ("a mirror ball, its facets turning", "sparkles, spinning")[pass_] + (", the line's last word under it" if bliss else ""),
                       with_word((paint("mirror_ball", 1, 250), paint("sparkles", 0, 270))[pass_], bliss, scheme),
                       (slide(pass_) if bliss else ({6: 210}, {6: 215})[pass_]), (("mirror ball",), ("sparkles",))[pass_], *((bliss,) if bliss else ())),
            *((("Post-chorus, in the haze: a fan of beams swinging through the room, " + ("red and gold", "green and white")[pass_],
                ("haze:fan_swing", (("red", "yellow"), ("green", "white"))[pass_], {6: 215})),) if hazy(DROPS[1 + pass_]) else
              (("Post-chorus: beams", beams[2]), ("Post-chorus: the star strobes, faster", m.strobe(busy(m.star_strobe(A, B, pass_)))[:8]))))
    if pass_ == 0:
        s.dense(roles[3], ("Post-chorus, line 4: a heart, cracked down the middle, in a ring of rays", paint("heart", 2, 220) + m.rays_round(8, hue[1], 255, 335),
                           {11: 150}, ("heart",)),
                ("Post-chorus: beams", beams[3]), ("Drop 2 thins: the star, a cross, a V, one sheet", m.take_away(A, B)))
    else:                       # the heart falls in two; then the aside: a burst on it
        s.line(roles[3], ("Post-chorus, line 4: the heart falls in two, spinning apart", paint("heart", 3, 240), {6: 200}, ("heart",)), None, None)
        s.pic(*s.on("again"), "Post-chorus, the aside: a burst, punching out", paint("shock", 1, 280), {6: 190}, role="again", names=("shock",))


def _fall_quiet(s: Score, roles: list, hue: tuple, paint, scheme: str, beams: tuple, A: int, B: int) -> None:
    """The post-chorus in the breakdown, nearly a cappella: a slow couple, a spiral, sparkles, a heart beating faintly;
    a frame a line, the line's word under it, and slow beams between that still move."""
    m = motion
    love, forget, bliss = s.key(roles[0]), s.key(roles[1]), s.key(roles[2])
    s.dense(roles[0], ("Post-chorus, line 1: two people, hand in hand, turning slowly" + (", the line's last word under them" if love else ", in a ring of rays"),
                       with_word(paint("couple", 0, 250), love, scheme) if love else halo(paint("couple", 0, 220), "blue"), slide(1) if love else {8: 150},
                       ("couple",), *((love,) if love else ())),
            ("Breakdown, the big moment: the projector's own dancer, throwing sparks", ("prog:animation_b:8", ("blue", "white"))))
    s.dense(roles[1], ("Post-chorus, line 2: a spiral, turning" + (", the line's last word under it" if forget else ", in a ring of rays"),
                       with_word(paint("spiral", 1, 250), forget, scheme, 70) if forget else halo(paint("spiral", 1, 220), "purple"), slide(0) if forget else {6: 170},
                       ("spiral",), *((forget,) if forget else ())),
            ("Breakdown, the big moment: the projector's own lightning, full size", ("prog:animation_a:15", ("white", "blue"))))
    s.dense(roles[2], ("Post-chorus, line 3: sparkles, turning" + (", the line's last word under them" if bliss else ""),
                       with_word(paint("sparkles", 1, 260), bliss, scheme), slide(3) if bliss else {6: 170}, ("sparkles",), *((bliss,) if bliss else ())),
            ("Breakdown: rings opening out, blue", beams[2]), ("Breakdown: the woven lattice, blue and violet, flickering", m.strobe(busy(beams[3]))[:8]))
    s.line(roles[3], ("Post-chorus, line 4: a heart, beating faintly, in a ring of rays", halo(paint("heart", 1, 220), "white", 10), {6: 175}, ("heart",)),
           None, None)
    _riser(s, 90, (WHITE, RED, GOLD), "white, red and gold", 4.0, 2.0, k=0)


def _verse2(s: Score) -> None:
    """Bars 44-59: verse 2 over a thin beat. White and gold for the altar: a heart that beats, a candle, two wedding
    rings, a clock at a minute to twelve. Red and violet for the fear: a spiral, a figure curled up alone, a
    burst, and lips. Then the riser into drop 3."""
    m = motion
    wg, gw = ("white", "yellow"), ("yellow", "white")
    rv, vr = ("red", "purple"), ("purple", "red")
    s.line("e0", ("Verse 2, line 1: a heart in a ring of rays", halo(P("heart", 0, wg, 210), "yellow"), {6: 120, 11: 40}, ("heart",)),
           ("Verse 2, line 1: the heart beats, bigger", P("heart", 1, gw, 260), {7: 160}, ("heart",)),
           None)          # the next line comes three quarters of a beat sooner: no room for a list
    s.line("e1", ("Verse 2, line 2: a candle, its flame leaning, in a ring of rays", halo(P("candle", 0, wg, 220), "yellow"), {8: 170}, ("candle",)),
           ("Verse 2, line 2: the flame leans the other way, the candle turning", P("candle", 1, gw, 260), {8: 175}, ("candle",)),
           ("Verse 2: two beams orbiting, gold and white, flickering", m.strobe(busy(m.orbit(GOLD, WHITE, 0)))[:8]))
    bride = s.key("e2")
    s.line("e2", ("Verse 2, line 3: two wedding rings in a ring of rays, turning like a coin", halo(P("rings", 0, wg, 210), "yellow"), {8: 180}, ("rings",)),
           ("Verse 2, line 3: the stone glints" if not bride else "Verse 2, line 3: the rings over the line's last word (Script, champagne)",
            P("rings", 1, gw, 260) if not bride else P("rings", 1, gw, 110, y=180) + word(bride, "champagne", 70, 150, 290, y=-110, font="Script"),
            slide(0) if bride else {11: 60}, ("rings",), *(() if not bride else (bride,))),
           ("Verse 2: petals opening and closing, gold", busy(m.bloom(GOLD, WHITE, 0))[:8]))
    s.line("e3", ("Verse 2, line 4: a clock, the hand jumping round, in a ring of rays", halo(P("wall_clock", 2, wg, 220), "white", 12), {7: 170}, ("clock",)),
           ("Verse 2, line 4: a minute to twelve, the clock spinning", P("wall_clock", 3, ("yellow", "red"), 260), {6: 190}, ("clock",)),
           ("Verse 2: twelve markers ticking round, a clock face, gold", ("seq:seconds_ring", ("yellow", "red"))))
    s.line("e4", ("Verse 2, line 5: a spiral, turning, in a ring of rays", halo(P("spiral", 0, rv, 230), "purple"), {6: 190}, ("spiral",)),
           ("Verse 2, line 5: round and round: the spiral spins faster", P("spiral", 1, vr, 270), {6: 200}, ("spiral",)),
           ("Verse 2: a twisting polygon tunnel, red and violet", ("seq:octagon_gate", ("red", "purple"))))
    s.line("e5", ("Verse 2, line 6: a figure curled up alone in a ring of rays", halo(P("slump", 0, rv, 220), "purple"), {8: 175}, ("slump",)),
           ("Verse 2, line 6: the head lifts, turning like a coin", P("slump", 1, vr, 250), {8: 170}, ("slump",)),
           ("Verse 2: rails sliding past, red and violet, flickering", m.strobe(busy(m.rails(RED, VIOLET, 0)))[:8]))
    s.line("e6", ("Verse 2, line 7: scared: a face in shock, in a ring of rays, turning like a coin", halo(P("shock", 0, rv, 200), "red"), {8: 185}, ("shock",)),
           ("Verse 2, line 7: the fright bursts out of it, bigger", P("shock", 1, ("red", "white"), 270), {6: 180}, ("shock",)),
           ("Verse 2: the scissor, red and violet, flickering", m.strobe(busy(m.scissor(RED, VIOLET, 0), "flip"), 3)[:9]))
    s.line("e7", ("Verse 2, line 8: lips, a little heart floating up off them", P("lips", 1, ("red", "purple"), 260), {8: 165}, ("lips",)),
           None, None)
    _riser(s, 58, (GREEN, WHITE), "green and white", 4.6, 1.5, k=1)


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame replaced within a bar and a half (it is caught mid-pulse on the
    real laser, as a dot); if that leaves it still, it gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


ROTATE, H_SPIN, V_SPIN = 6, 7, 8


def turning(built: list[show.Cue]) -> None:
    """Every picture that flips like a coin (or tumbles) also turns, clockwise: a flip alone is a slow, even
    change on the wall, a flip that turns keeps changing (the orbit, again). Words are left still to be read."""
    for cue in built:
        if cue.kind == show.FRAME and cue.cnf and not getattr(cue, "text", None) \
                and not cue.cnf[ROTATE] and (cue.cnf[H_SPIN] >= 128 or cue.cnf[V_SPIN] >= 128):
            cue.cnf = list(cue.cnf)
            cue.cnf[ROTATE] = 185


SCORE = (_intro, _drop1, _verse1, lambda s: _prechorus(s, "b0", 0), lambda s: _chorus(s, "c0", 0), lambda s: fall(s, "d0", 0),
         _verse2, lambda s: _chorus(s, "c4", 1), lambda s: fall(s, "d4", 1), lambda s: _prechorus(s, "b4", 1), lambda s: fall(s, "d8", 2),
         lambda s: _chorus(s, "c8", 2), lambda s: fall(s, "d12", 3))


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    _kit()
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    turning(built)
    return show.build(built)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--slots" in sys.argv:
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
