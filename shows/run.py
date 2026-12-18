"""Run! by MPH, featuring Chris Lorenzo & EV: a laser show scored to the song, bar by bar.

The song is NOT in the repo (buy it; put the MP3 at music/run.mp3, which git ignores), and neither are its words
(a pasted lyrics page at music/run-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show,
written against a beat grid measured from the track: 135.0 BPM, the first downbeat at 0.296 s, so bar n starts at
0.296 + 1.7778 n seconds. The kicks on beats 1 and 3 sit within 6 ms of that grid from the first drop to the last.

The song is two-step garage: fast, swung and punchy, with a panicking voice. So this show is not the Delilah one
in new colours. What is its own:

  * The words are the lead. The verse comes at a line a bar, and every line WRITES ITSELF IN AS IT IS SUNG: one
    frame per line, its first point out a tenth of a beat before the measured vocal onset, the rest following at
    the wire's own pace (125 points a second), so the last word arrives as it is sung. Each of the four verse
    lines has a motion of its own that fits what it says (it swims, it turns, it shakes, it beats like a pulse),
    and each time a line comes round it is hotter: frost and mint, then lime and gold, then fire and red, inside
    a frame of beams that tightens.
  * The count. Before each drop the voice counts in, off the beat. The numbers slam in one at a time ON the
    counted syllables, inside a single frame (motion.paced: blanked points are time), and the title word hits as
    it is shouted. Then the frame of the drop itself opens with a moment of dark and finishes on the downbeat.
  * Running. The beam patterns between the words run: strides scanning sideways, gates rushing past, ladders,
    rails; `double` is two of everything drifting apart (the song's double vision), `closing` is walls stepping
    inwards (its room closing in), which the bridge's box of beams does line by line and the second build does
    for seven bars.
  * Colour: green and white (go!), red for the alarm, a gold flash to close a phrase, violet for the bridge. The
    whole rainbow waits for the last drop at bar 76.

The credits (the last six bars, over the stripped-back riff): MPH, then CHRIS LORENZO & EV, then the title.

Where the words go was measured on the song, not guessed from its structure: the sparse parts from spectrograms
and the harmonic energy in the voice band, the counts and the two short lines in the drop from what stands out
against the riff. `ONSETS` below holds every one, as bar and beat. `.venv/bin/python -m shows.run --slots
--no-words` prints where each line lands without printing the line.
"""

from __future__ import annotations

from pathlib import Path

from lightelf import art, show

from . import brand, motion
from .lyrics import Slot, assign, parse_lyrics
from .motion import (BLUE, CYAN, GOLD, GREEN, MAGENTA, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, Look, busy, spec)
from .nye_countdown import year_rainbow

TITLE = "Run!"
ARTIST = "MPH"
CREDITS = ("MPH", "CHRIS LORENZO & EV")           # the producer, then the featured artists: the outro thanks them
AUDIO = "music/run.mp3"
LYRICS_FILE = Path(__file__).resolve().parent.parent / "music" / "run-lyrics.txt"
DURATION = 193.8

BPM = 135.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.296                     # the first downbeat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (8, "verse"), (16, "build"), (23, "the count"), (24, "drop 1"), (32, "drop 1: double"),
    (40, "drop 1: the turn"), (48, "drop 1: alarm"), (56, "bridge"), (64, "closing in"), (71, "the count"),
    (72, "breathe"), (76, "THE drop"), (84, "the drop: weave"), (92, "the drop: fans"), (100, "credits")]
DROPS = (40, 48, 92, 100)                    # bars whose downbeat lands out of a blackout cue
SLAMS = (24, 76)                             # bars the count runs into: the dark is the head of the drop's own frame
BLACKOUT = 0.72                              # seconds of dark before a drop (the reel: 0.70-0.74)
SHORT_BLACKOUT = 0.36                        # where a big frame has to arrive in the dark
SHOUT = "RUN!"                               # the title word, shouted into each drop
OWN_WORDS = ("RUN", "2027", "1", "2", "3", "4")    # plus CREDITS

# Where the voice is, measured on the song: (bar, beat) of each onset.
COUNT = (-0.55, 0.55, 1.6)                   # the count of three, in beats from the downbeat of bars 23 and 71
COUNT4 = (-0.55, 0.6, 1.55, 2.5)             # the count of four, from bars 31 and 83
SHOUT_AT = {23: 2.4, 71: 2.4, 75: 2.5}       # the shouted title word (bar: beat)
ONSETS = {
    "verse": [(7 + k, 3.0) for k in range(8)],             # a line a bar, each starting a beat before the bar line
    "build": [(15 + k, 3.0) for k in range(7)],
    "drop": [(32, 0.0), (33, 3.0), (36, 0.0), (37, 3.0)],  # a shout on the downbeat, a short line into the next bar
    "bridge": [(57, 0.65), (58, 1.2), (59, 1.15), (60, 0.55), (61, 0.9), (62, 1.0)],
    "calm": [(72, 3.9), (74, 2.95)],
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the song, in order. Only the shouted title word has words of ours; the rest wait
    for the lyrics file (without it the beams play there instead, and the counts are just numbers)."""
    def at(key, i):
        n, beat = ONSETS[key][i]
        return n + beat / 4

    S = Slot
    return [
        *[S(at("verse", k), 3, "line", ("verse", 0), role=f"verse {k}") for k in range(8)],
        *[S(at("build", k), 3, "line", ("build", 0), role=f"build {k}") for k in range(7)],
        S(23 + COUNT[0] / 4, 2.4, "line", ("build", 0), role="count 0"),
        S(23 + SHOUT_AT[23] / 4, 1, "adlib", ("build", 0), "RUN", role="shout 0"),
        S(31 + COUNT4[0] / 4, 3.3, "line", ("drop", 0), role="count4 0"),
        S(at("drop", 0), 1, "line", ("drop", 0), role="shout-line 0"), S(at("drop", 1), 1.3, "line", ("drop", 0), role="short 0"),
        S(at("drop", 2), 1, "line", ("drop", 0), role="shout-line 1"), S(at("drop", 3), 1.3, "line", ("drop", 0), role="short 1"),
        *[S(at("bridge", k), beats, "line", ("bridge", 0), role=f"bridge {k}")
          for k, beats in enumerate((3.3, 2.8, 2.8, 3.4, 3.1, 3.9))],
        S(71 + COUNT[0] / 4, 2.4, "line", ("build", 1), role="count 1"),
        S(71 + SHOUT_AT[71] / 4, 1, "adlib", ("build", 1), "RUN", role="shout 1"),
        S(at("calm", 0), 1.4, "line", ("build", 1), role="calm 0"), S(at("calm", 1), 2.05, "line", ("build", 1), role="calm 1"),
        S(83 + COUNT4[0] / 4, 3.3, "line", ("drop", 1), role="count4 1"),
    ]


def lyrics_source() -> str:
    """The pasted lyrics page at music/run-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at, and what the show does there. words=False prints
    lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':13} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in table:
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:13} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else 'ours' if s.text else '-':5}  "
                    f"{(s.text if words else len(s.text)) if s.text else '(beams)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- beam patterns of this song's own (the kit's take the same arguments) ---------------------------------------

def runner(a=GREEN, b=WHITE, k=0):
    """Running: strides (a slash, a V, steps, a zigzag) scanning sideways flat out, a new stride every eighth."""
    pics = (motion.DIAG, motion.VEE, motion.STAIRS, motion.ZIGZAG, motion.DASH, motion.VEE, motion.DIAG, motion.ZIGZAG)
    return [spec(pics[(i + k) % 8], color=(a, b)[i % 2], hmove=(235, 248)[k % 2], rotate=(64, 56, 64, 8)[i % 4],
                 size=(0, 24)[i % 2]) for i in range(8)]


def double(a=WHITE, b=GREEN, k=0):
    """Double vision: two of everything (twin posts, twin sheets), drifting apart and together on the eighths
    while the pair turns."""
    pics = ((motion.SIDES, motion.RAILS), (motion.RAILS, motion.SIDES), (motion.SIDES, motion.X))[k % 3]
    return [spec(pics[i // 4 % 2], color=(a, b)[i % 2], size=(0, 44, 88, 44)[i % 4], zoom=175, rotate=(64, 60, 64, 4)[i % 4],
                 hmove=(0, 200, 0)[k % 3], vmove=(205, 0, 0)[k % 3]) for i in range(8)]


def closing(a=VIOLET, b=WHITE, k=0, n=8):
    """The room closing in: walls (a box, twin posts, an octagon, a ceiling and floor) stepping inwards across
    the bar, the last step the accent; then it starts again from the edges."""
    pic = (motion.BOX, motion.SIDES, motion.OCTAGON, motion.RAILS)[k % 4]
    return [spec(pic, size=round(190 * i / (n - 1)), color=b if i == n - 1 else a, rotate=(64 - (k % 2) * 3 * i) % 65,
                 vmove=(0, 150)[k % 2], zoom=(150, 0)[k % 2]) for i in range(n)]


def gold_end(specs: list[tuple]) -> list[tuple]:
    """Close a phrase: the last step of the bar is a gold starburst."""
    return specs[:-1] + [spec(motion.STAR12, color=GOLD, size=0)]


# --- lettering of this song's own ---------------------------------------------------------------------------------

def rows(text: str) -> list[str]:
    """A line as the rows it is set in: split where the page has commas (the singer's own phrasing)."""
    return [p.strip() for p in text.split(",") if p.strip()]


def set_line(text: str, scheme: str, budget: int, font: str = "Futural", scale: float = 1.0) -> list[list[int]]:
    """A sung line in reading order (so it can write itself in): its rows stacked, or one balanced block."""
    parts = rows(text)
    if 2 <= len(parts) <= 3:
        return motion.stacked(parts, font, scheme, budget, scale=scale)
    return motion.block(" ".join(parts), font, scheme, budget, scale=scale)


def walls(half: float, color: str, sides: bool = True, lids: bool = False) -> list[list[int]]:
    """Beams round the words: posts either side, a ceiling and floor, or (both) a box that can close in."""
    if sides and lids:
        return art.to_points([[[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]]], motion.C[color], steps=2)
    return (motion.posts((-half, half), color) if sides else []) + (motion.sheets((-half, half), color) if lids else [])


def twice(text: str, front: str, back: str, budget: int, dx: int = 16, dy: int = -16, scale: float = 0.9) -> list[list[int]]:
    """The same words printed twice, a little apart: seeing double. The copy behind goes out first."""
    a = motion.lettering(text, "Futural", back, 130 * scale, budget=budget // 2, width=310 * scale)
    b = motion.lettering(text, "Futural", front, 130 * scale, budget=budget - len(a), width=310 * scale)
    return art.shift(a, dx=dx, dy=dy) + art.shift(b, dx=-dx, dy=-dy)


def digit(n: int, x: float, color: str, height: float = 250, y: float = 0, budget: int = 14) -> list[list[int]]:
    return art.shift(motion.lettering(str(n), "Futural", color, height, budget=budget, width=90), dx=x, dy=y)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = 0.36                 # seconds from one cue landing to the next one starting to send
WIRE_HEAD = 0.075               # seconds a frame is on the wire before its first point shows (its header, and rounding)


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves: beams that give way when a drawn
    frame was just sent, words that land with whatever points there is room for, and the count."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def last(self, at: float) -> show.Cue | None:
        before = [c for c in self.cues if c.at < at - 1e-6]
        return max(before, key=lambda c: c.at) if before else None

    def fill(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat, if they can be sent in time after the cue before (a list that follows a drawn
        frame needs the mode switch too). Too long a list is thinned to every other step; if even four steps
        cannot make it, the look before simply stays."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            seconds = show.cue_seconds(cue.commands[:1] if chained else cue.commands)
            if last is None or at - seconds - last.at >= SEND_GAP:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 4:
                return None
            specs = specs[::2]

    def hit(self, at: float, label: str, text: str, look: Look, motion_=None, rays: str | None = "yellow", most: int = 70,
            private: bool = False) -> show.Cue:
        """A word that is complete at `at` seconds, with whatever points the wire has room for since the cue
        before: big, and with rays bursting round it if they fit."""
        room = min(most, self.room(at))
        burst = motion.rays_round(6, rays, 262, motion.E, 0.85) if rays else []
        if room - len(burst) < motion.floor_cost(text, "Futural") * 1.3:
            burst = []
        font = look.font if motion.readable(text, look.font, room - len(burst)) else "Futural"
        word = motion.block(text, font, look.scheme, max(8, room - len(burst)), scale=(0.86 if burst else 1.0) * look.scale)
        quote = "" if private else f" '{text}'"
        return self._add(show.frame(at, f"{label}:{quote} ({font}, {look.scheme})", word + burst, motion_ or {5: 110}), text=text)

    def line(self, role: str, label: str, scheme: str, motion_: dict, budget: int = 144, font: str = "Futural",
             scale: float = 1.0, before: list | None = None, after: list | None = None, lead: float = 0.1) -> bool:
        """The sung line in slot `role`, writing itself in from its vocal onset. before/after: beams drawn in the
        same frame, ahead of the words or once they are done. False if the slot has no words."""
        slot = self.slots[role]
        if not slot.text:
            return False
        extra = len(before or []) + len(after or [])
        if not motion.readable(slot.text, font, budget - extra):
            font = "Futural"
        points = (before or []) + set_line(slot.text, scheme, budget - extra, font, scale) + (after or [])
        self.sing(bar(slot.bar), f"{label} (your line, written in as it is sung; {font}, {scheme})", points, motion_, lead,
                  text=slot.text)
        return True

    def count(self, n: int, digits: int, label: str, colors, shout: tuple[str, Look] | None = None, shout_at: float = 2.2) -> None:
        """The count into bar n + 1: a number on every counted syllable (COUNT / COUNT4, measured), in two paced
        frames (one cannot span them all: 160 points is 1.3 s). shout: the word shouted after a count of three,
        complete at `shout_at` beats, just before it is heard."""
        beats = COUNT4 if digits == 4 else COUNT
        xs = (-246, -82, 82, 246) if digits == 4 else (-200, 0, 200)
        y, h = (0, 200) if digits == 4 else (150, 190)
        d = [digit(i + 1, xs[i], colors[i % len(colors)], h, y, budget=10) for i in range(digits)]
        done = lambda beat, points: bar(n, beat) - len(points) / WIRE        # complete as the syllable starts
        first = self.paced(f"{label}: 1, then 2, each on its syllable", [(done(beats[0], d[0]), d[0]), (done(beats[1], d[1]), d[1])],
                           {5: 110}, text="1 2")
        third = max(done(beats[2], d[2]), first.at + SEND_GAP + WIRE_HEAD)   # the second frame cannot start sooner
        if digits == 4:
            self.paced(f"{label}: 3, then 4", [(third, d[2]), (done(beats[3], d[3]), d[3])], {5: 110, 11: 50}, text="3 4")
            return
        text, look = shout
        word = art.shift(motion.lettering(text, look.font, look.scheme, 210, budget=26, width=300), dy=-90)
        named = f"'{text}'" if text == SHOUT else "the page's word"          # a word from the lyrics page stays out of labels
        self.paced(f"{label}: 3, and {named} as it is shouted ({look.font}, {look.scheme})",
                   [(third, d[2]), (done(shout_at, word), word)], {5: 110, 11: 60}, text=f"3 {text}")


def _after(s: Score, n: int, label: str, specs: list[tuple]) -> None:
    """The bar after a drawn look at bar n: its pattern lands a beat early (a Program list needs three beats
    after a frame), its last beat first as a pickup, so its accents still fall on bar n + 1's beats."""
    s.beams(n, label, motion.pickup(specs)[:16], 5, beat=3)


def knot(budget: int = 60, size: int = 300, y: int = 40):
    """The A-Knot, white and upright (the brand's rule)."""
    return brand.knot("white", size=size, y=y, budget=budget)


def _shout_word(s: Score, role: str) -> str:
    """The shouted word: the lyrics' own aside if the page has one, else the title's."""
    said = (s.said(role) or "RUN").upper().rstrip("!")
    return said + "!"


def _intro(s: Score) -> None:
    """Bars 0-7: plucks only. One sheet of light, then two, then it starts to run."""
    m = motion
    s.dark(-1.0, "dark")
    s.beams(0, "Intro: ONE white sheet, turning and scanning", m.beam(WHITE, 0))
    s.beams(1, "Intro: it turns green and tips over", m.beam(GREEN, 1))
    s.beams(2, "Intro: two: an X opening to a cross, spinning", m.twin(GREEN, WHITE, 0))
    s.beams(3, "Intro: double vision: twin posts drift apart and together", double(WHITE, GREEN, 0))
    s.beams(4, "Intro: a rotor blade on the sixteenths", m.sweep(GREEN, WHITE, 0))
    s.beams(5, "Intro: four beams clicking round, pumping", busy(m.cross_click(GREEN, WHITE, 0)))
    s.beams(6, "Intro: it starts to run: strides scanning sideways", busy(runner(GREEN, WHITE, 0), "twist"))
    s.beams(7, "Intro: a fan thrown side to side", m.fan_scan(GREEN, CYAN, 0))


# how each of the four verse lines moves (it swims, it turns, it shakes, it beats), by how often it has come round
LINE_MOTION = (
    lambda p: {11: 70 + 28 * p, 5: 110},
    lambda p: {6: 136 + 9 * p, 11: 30},
    lambda p: {11: min(210, 150 + 20 * p), 9: 0},
    lambda p: {5: 110, 11: 36 * (p > 1)},
)
PASS_SCHEMES = (("frost", "aqua", "toxic", "white"), ("mint", "toxic", "cyan", "lime"),
                ("lime", "champagne", "gold", "fire"), ("fire", "sunset", "alarm", "red"))


def _verse(s: Score) -> None:
    """Bars 8-22: the verse twice (8-15), then twice more as the build (16-22) while the noise rises. A line a
    bar, written in as it is sung; without the lyrics file the beams build by addition instead."""
    m = motion
    star = lambda k: lambda i: spec((m.STAR12, m.STAR8, m.WEDGES)[k % 3], color=(WHITE, GREEN, GOLD)[(i + k) % 3],
                                   rotate=(64 - 7 * i) % 65, zoom=230, hmove=(0, 215)[k % 2])
    fills = [("Verse: strides running sideways", busy(runner(GREEN, WHITE, 1))),
             ("Verse: double vision, twin sheets", double(WHITE, GREEN, 1)),
             ("Verse: steps and zigzags running", busy(m.ladder(GREEN, WHITE, 0))),
             ("Verse: a rotor blade on the sixteenths", m.sweep(GREEN, WHITE, 1)),
             ("Verse: eight beams clicking round", busy(m.cross_click(GREEN, WHITE, 1))),
             ("Verse: a fan, scanning", busy(m.fan_scan(GREEN, CYAN, 1), "twist")),
             ("Verse: curtains of beams scanning", busy(m.curtain(GREEN, WHITE, 0), "flip")),
             ("Verse: the curtain woven into a lattice", busy(m.weave(GREEN, WHITE, 0))),
             ("Build: the lattice flickers at a third of a beat", m.lattice(GREEN, WHITE, 0)),
             ("Build: gates rushing past", busy(m.gate_rush(GREEN, WHITE, 0), "twist")),
             ("Build: four stars on the sixteenths", m.star_chase(WHITE, GREEN, 1)),
             ("Build: the star strobes, the cuts tightening", star(0), 0.3, 0.2),
             ("Build: tighter", star(1), 0.2, 0.2),
             ("Build: tighter still", star(2), 0.2, 0.1),
             ("Build: flat out", star(0), 0.1, 0.1)]
    for k in range(15):
        role = f"verse {k}" if k < 8 else f"build {k - 8}"
        i, p = k % 4, k // 4
        half = 335 - 5 * (k - 8) if k >= 8 else 330              # in the build the frame of beams tightens
        frame = [None, walls(330, "green", lids=False), walls(half, "yellow", sides=False, lids=True), walls(half, "red", lids=True)][p]
        long = len(rows(s.said(role) or "")) > 2                  # the line the count cuts short: all the points go on words
        if s.line(role, f"{'Verse' if k < 8 else 'Build'}, line {i + 1} (time {p + 1})", PASS_SCHEMES[p][i], LINE_MOTION[i](p),
                  budget=158 if long else 144, scale=(0.86, 0.94, 1.0, 1.0)[p] * (0.9 if p >= 2 and not long else 1.0),
                  after=None if long else frame):
            continue
        label, lit, *gaps = fills[k]
        if gaps:
            cue = show.program(bar(8 + k), label, G.riser(lit, 4, *gaps))
            last = s.last(bar(8 + k))
            if last is None or show.is_program(last) or bar(8 + k) - cue.seconds - last.at >= SEND_GAP:
                s.riser(8 + k, label, lit, 4, *gaps)
        else:
            s.fill(8 + k, label, lit)


def _drop_frame(s: Score, n: int, label: str, points, motion_) -> None:
    """The look on a drop's downbeat: a blackout cue and then the frame where there is time for both, else
    one frame that is dark first."""
    cue = show.encode(show.frame(bar(n), label, points, motion_))
    last = s.last(bar(n))
    if last is None or bar(n) - cue.seconds - BLACKOUT - 0.07 - last.at >= SEND_GAP + 0.6:
        s.drop(n, label, points, motion_)
    else:
        s.slam(n, label, points, motion_)


def _drop1(s: Score) -> None:
    m = motion
    star = lambda i: spec(m.STAR8, color=(WHITE, GREEN)[i % 2], rotate=(64 - 5 * i) % 65, zoom=220)
    s.count(23, 3, "The count", ("white", "green", "gold"),
            (_shout_word(s, "shout 0"), Look("hit", "Futural", "alarm")))
    s.slam(24, "DROP 1: a thirty-beam star, green and white, spinning and pumping", m.radial(30, ("green", "white", "green", "cyan")),
           {6: 215, 5: 110})
    _after(s, 24, "Drop 1: the lattice chase", m.lattice(GREEN, WHITE, 0))
    s.beams(26, "Drop 1: gates rushing past", busy(m.gate_rush(GREEN, WHITE, 0), "twist"))
    s.halves(27, "Drop 1: strides running sideways / double vision", busy(runner(GREEN, WHITE, 0)), busy(double(WHITE, GREEN, 0)))
    s.beams(28, "Drop 1: the star strobes at a third of a beat", m.star_strobe(WHITE, GREEN, 1))
    s.beams(29, "Drop 1: steps and zigzags running, a gold flash to close the phrase", gold_end(busy(m.ladder(GREEN, WHITE, 0))))
    s.riser(30, "Riser: the star strobes, the cuts tightening into the count", star, 4, 0.3, 0.1)
    s.count(31, 4, "The count of four", ("white", "green", "gold", "red"))

    # bars 32-39: a shout on the downbeat, the short line a bar and three beats later; twice
    word, short = s.said("shout-line 0"), s.said("short 0")
    if word:
        s.hit(bar(32, 0.5), "Drop 1 (your line), bursting out of rays", word.upper(), Look("hit", "Script", "gold"), private=True)
        s.fill(33, "Drop 1: double vision, twin posts", double(WHITE, GREEN, 1))
    else:
        s.slam(32, "Drop 1 again: a star, red and white", m.radial(18, ("red", "white")), {6: 200, 5: 110})
        _after(s, 32, "Drop 1: double vision, twin posts", double(WHITE, GREEN, 1))
    if short:
        s._add(show.frame(bar(33, 3.0), "Drop 1 (your line): between twin posts, breathing",
                          motion.lettering(short, "Futural", "toxic", 150, budget=96, width=290) + walls(326, "green"),
                          {5: 110, 11: 40}), text=short)
        s.fill(34, "Drop 1: curtains of beams scanning", busy(m.curtain(GREEN, WHITE, 0), "flip")[:8], 2, beat=2)
    else:
        s.fill(34, "Drop 1: curtains of beams scanning", busy(m.curtain(GREEN, WHITE, 0), "flip"))
    s.fill(35, "Drop 1: pinwheels flat out", busy(m.pinwheel(GREEN, WHITE, 0)))
    word, short = s.said("shout-line 1"), s.said("short 1")
    if word:
        s.hit(bar(36), "Drop 1 (your line), handwritten, rippling", word, Look("hit", "Cursive", "alarm"), {5: 110, 11: 60}, rays=None,
              most=96, private=True)
        s.fill(36, "Drop 1: the star strobes", m.star_strobe(WHITE, GREEN, 0)[:6], 1.5, beat=2.5)
    else:
        s.fill(36, "Drop 1: the star strobes", m.star_strobe(WHITE, GREEN, 0))
    if short:
        s._add(show.frame(bar(37, 3.0), "Drop 1 (your line): printed twice, one above the other, flipping",
                          twice(short, "gold", "red", 124, dx=0, dy=-70, scale=0.9), {7: 150, 11: 30}), text=short)
    else:
        s.fill(37, "Drop 1: four stars on the sixteenths", m.star_chase(WHITE, GREEN, 0))
    rise = lambda i: spec(m.STAR12, color=(WHITE, GREEN, RED)[i % 3], rotate=(64 - 7 * i) % 65, zoom=230)
    if short:
        s.riser(38, "Riser: the star strobes faster and faster", rise, 4, 0.3, 0.1, beat=2)
    else:
        s.riser(38, "Riser: rings collapsing, on and off", lambda i: spec(m.RING, "arcs", color=(GREEN, WHITE)[i % 2],
                                                                           size=(0, 60, 120, 180)[i % 4], rotate=200), 4, 0.3, 0.2)
        s.riser(39, "Riser: the star strobes faster and faster", rise, 2.2, 0.2, 0.1)

    # bars 40-47: the turn (the hats drop out for a bar, then it is all back)
    s.drop(40, "DROP 1, the turn: fans from both corners cross, tumbling", m.corner_fans(4, ("green", "white", "cyan")), {7: 190})
    _after(s, 40, "Drop 1: the scissor opens and closes", busy(m.scissor(GREEN, WHITE, 0)))
    s.beams(42, "Drop 1: the woven lattice", busy(m.weave(GREEN, WHITE, 1), "twist"))
    s.halves(43, "Drop 1: rings rush outwards / the walls close in", busy(m.tunnel(GREEN, WHITE, 0), "twist"), closing(WHITE, GREEN, 0))
    s.beams(44, "Drop 1: four stars on the sixteenths", m.star_chase(WHITE, GREEN, 1))
    s.beams(45, "Drop 1: ceiling and floor, a gold flash", gold_end(busy(m.rails(GREEN, WHITE, 1))))
    s.riser(46, "Riser: gates on and off, red creeping in", lambda i: spec(m.OCTAGON, color=(GREEN, RED)[i % 2],
                                                                         size=(0, 60, 120, 180)[i % 4], rotate=(64 - 6 * i) % 65), 4, 0.3, 0.2)
    s.riser(47, "Riser: a red star, faster", lambda i: spec(m.STAR12, color=(RED, WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230),
            2.2, 0.2, 0.1)

    # bars 48-55: alarm (red), then the riff strips back: the A-Knot, the year
    s.drop(48, "DROP 1, alarm: red and white curtains of beams", art.combine(
        m.posts((-320, -240, -160, 160, 240, 320), "red"), m.posts((-80, 0, 80), "white")), {8: 215})
    _after(s, 48, "Drop 1: red curtains scanning", busy(m.curtain(RED, WHITE, 1), "flip"))
    s.frame(50, "The riff strips back: the A-Knot inside a burst of green rays",
            art.combine(knot(60, 330, 0), m.radial(12, ("green", "white"), 320, 240)), {5: 110})
    _after(s, 50, "Drop 1: the lattice chase, red and gold", m.lattice(RED, GOLD, 0))
    s.words(52, "The year", "2027", Look("zoom", "Roman Duplex", "fire"), 3)
    _after(s, 52, "Drop 1: the gold star strobes", m.star_strobe(GOLD, RED, 0))
    s.riser(54, "Riser: red curtains strobe", lambda i: spec(m.BARS, color=(RED, WHITE)[i % 2], rotate=(64, 32)[i % 2], hmove=230,
                                                           zoom=215), 4, 0.3, 0.2)
    s.beams(55, "Taking away: the star, a cross, a V, one sheet", busy(m.take_away(RED, WHITE), "twist")[:6], 3)


def _bridge(s: Score) -> None:
    """Bars 56-63: the beat is gone. One thin beam; then six lines, each inside a box of beams that is smaller
    than the last (the room closes in), going from violet to red; the sixth line throws the walls off."""
    m = motion
    one = [((-320, -320), (40, 60))]
    s.dark(bar(55, 2.9), "silence")
    s.frame(56, "The bridge: one thin violet beam, turning slowly", m.segs(one, "purple"), {8: 150})
    look = (("royal", "purple"), ("ice", "purple"), ("violet", "blue"), ("dusk", "purple"), ("neon", "red"), ("alarm", "red"))
    fonts = ("Futural", "Futural", "Roman Duplex", "Futural", "Futural", "Futural")
    fills = (closing(VIOLET, WHITE, 0), busy(m.orbit(VIOLET, BLUE, 0), "twist"), closing(BLUE, VIOLET, 1), busy(m.bloom(VIOLET, WHITE, 0)),
             closing(VIOLET, MAGENTA, 2), closing(RED, WHITE, 3))
    if not any(s.said(f"bridge {k}") for k in range(6)):
        s.frame(56, "The bridge: a second beam answers", art.combine(m.segs(one, "purple"), m.segs([((320, -320), (-40, 60))], "blue")),
                {8: 165}, beat=1.25)
    for k in range(6):
        half = 335 - 16 * k
        scheme, wall = look[k]
        last = k == 5                                # the last line shrugs the walls off: no box, full size
        if not s.line(f"bridge {k}", "Bridge, line 6: the walls are gone" if last else f"Bridge, line {k + 1}: the box of beams is smaller",
                      scheme, {5: 110, 11: 20 + 16 * k}, budget=(138, 126, 106, 144, 110, 156)[k], font=fonts[k],
                      scale=1.0 if last else half / 335, before=None if last else walls(half, wall, lids=True)):
            s.fill(57 + k, "Bridge: " + ("the walls step inwards", "beams in orbit", "twin posts closing", "petals turning",
                                         "an octagon closing", "ceiling and floor closing")[k], fills[k])


def _closing_in(s: Score) -> None:
    """Bars 63-71: seven bars of rising noise and no voice. The walls close in, faster and faster; then the
    count, the shout, and (a fake drop) nothing: black."""
    m = motion
    _after(s, 63, "Closing in: the walls step inwards, twice a bar", busy(closing(VIOLET, WHITE, 0, 4) * 2, "twist"))
    s.beams(65, "Closing in: the iris, spinning and breathing", busy(m.iris(VIOLET, BLUE, 0)))
    s.beams(66, "Closing in: twin posts closing, tipping", busy(closing(BLUE, WHITE, 1), "flip"))
    s.beams(67, "Closing in: rings falling inwards", busy(m.tunnel(VIOLET, WHITE, 1), "twist"))
    wall = lambda k: lambda i: spec((m.BOX, m.OCTAGON, m.DIAMOND)[k % 3], color=(WHITE, VIOLET, RED)[(i + k) % 3],
                                   size=min(200, 30 * ((i + k) % 7)), rotate=(64 - 5 * i) % 65, zoom=225)
    echo = lambda i: spec(m.SIDES, color=(BLUE, VIOLET)[i % 2], size=110, rotate=235, zoom=220)
    s.riser(68, "Closing in: the box strobes, a step smaller every flash", wall(0), 4, 0.3, 0.2, between=echo)
    s.riser(69, "Closing in: tighter", wall(1), 4, 0.2, 0.1, between=echo)
    s.riser(70, "Closing in: flat out, red in it", wall(2), 3.3, 0.1, 0.1)
    s.count(71, 3, "The count", ("white", "violet", "red"), (_shout_word(s, "shout 1"), Look("hit", "Futural", "fire")))
    s.dark(s.last(bar(72)).at + SEND_GAP + 0.07, "the fake drop: nothing")


def _breathe(s: Score) -> None:
    """Bars 72-75: plucks, and two calm lines. One thin beam; handwriting; the A-Knot; then the shout."""
    m = motion
    s.frame(72, "Breathe: one thin green beam on the first pluck, turning slowly", m.segs([((-320, -320), (40, 60))], "green"), {8: 150},
            beat=0.4)
    wrote = s.line("calm 0", "Breathe: handwriting", "white", {11: 40, 5: 110}, budget=140, font="Script", lead=0.5)
    if not wrote:
        s.frame(73, "Breathe: a second beam answers", art.combine(m.segs([((-320, -320), (40, 60))], "green"),
                                                                 m.segs([((320, -320), (-40, 60))], "white")), {8: 165})
    s.frame(74, "Breathe: the A-Knot, breathing", knot(50, 400, 0), {5: 110})
    s.line("calm 1", "Breathe: rippling", "mint", {11: 70, 5: 110}, budget=74, font="Times Italic")
    s.hit(bar(75, 2.3), "The shout", SHOUT, Look("hit", "Futural", "gold"), {5: 110, 11: 50})


def _the_drop(s: Score) -> None:
    """Bars 76-99: the last drop, and the whole rainbow at last."""
    m, r = motion, motion.rainbow
    six = ("red", "yellow", "green", "cyan", "blue", "purple")
    s.slam(76, "THE DROP: the whole rainbow at last: a thirty-beam star", m.radial(30, six), {6: 225, 5: 110})
    _after(s, 76, "The drop: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8])
    s.beams(78, "The drop: the rainbow star strobes", r(m.star_strobe, 0))
    s.halves(79, "The drop: rainbow curtains / colour cuts", busy(r(m.curtain, 0), "flip"), m.burst(RAINBOW, 3))
    s.beams(80, "The drop: strides running in every colour", busy(r(runner, 0), "twist"))
    s.beams(81, "The drop: rainbow rings rushing out, a gold flash", gold_end(busy(r(m.tunnel, 0), "twist")))
    s.riser(82, "Riser: the rainbow star strobes into the count", lambda i: spec(m.STAR12, color=OWN, flow=230, rotate=(64 - 7 * i) % 65,
                                                                               zoom=230), 4, 0.3, 0.1)
    s.count(83, 4, "The count of four, a colour a number", ("red", "gold", "green", "cyan"))
    s.slam(84, "The drop again: a rainbow star", m.radial(18, six), {6: 225, 5: 110})
    _after(s, 84, "The drop: the woven lattice, rainbow", r(m.weave, 1))
    s.beams(86, "The drop: four stars on the sixteenths, rainbow", r(m.star_chase, 0))
    s.halves(87, "The drop: gates rush past / the scissor", busy(r(m.gate_rush, 0), "twist"), busy(r(m.scissor, 1)))
    s.hit(bar(88), "The title", SHOUT, Look("hit", "Roman Duplex", "rainbow"), {5: 110, 11: 60}, most=60)
    _after(s, 88, "The drop: colour cuts", m.burst(RAINBOW, 2))
    s.riser(90, "Riser: rainbow gates on and off", lambda i: spec(m.OCTAGON, color=OWN, flow=220, size=(0, 60, 120, 180)[i % 4],
                                                                rotate=(64 - 6 * i) % 65), 4, 0.3, 0.2)
    s.riser(91, "Riser: faster", lambda i: spec(m.STAR8, color=OWN, flow=250, rotate=(64 - 7 * i) % 65, zoom=230), 2.2, 0.2, 0.1)
    s.drop(92, "THE DROP, fans: every beam its own colour, from all four corners", art.combine(
        m.corner_fans(3, six[:3]), m.corner_fans(3, six[3:], 0.5, bottom=False)), {7: 200})
    _after(s, 92, "The drop: pinwheels in every colour", busy(r(m.pinwheel, 0)))
    s.beams(94, "The drop: the fan, every beam its own colour", busy(r(m.fan_scan, 1), "twist"))
    s.halves(95, "The drop: colour cuts / double vision in rainbow", m.burst(RAINBOW, 4), busy(r(double, 0)))
    s.beams(96, "The drop: rainbow curtains", busy(r(m.curtain, 1), "flip"))
    s.beams(97, "The drop: colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 6)))
    s.riser(98, "Riser: the rainbow lattice, on and off", lambda i: spec((m.X, m.CROSS, m.HOURGLASS)[i % 3], color=OWN, flow=230,
                                                                       rotate=(64 - 5 * i) % 65, zoom=220), 4, 0.3, 0.2)
    s.riser(99, "Riser: faster", lambda i: spec(m.STAR12, color=OWN, flow=250, rotate=(64 - 7 * i) % 65, zoom=230), 1.6, 0.2, 0.1)


def _credits(s: Score) -> None:
    """Bars 100-107: the year, then the thanks over the stripped-back riff. Each credit holds about two bars
    (a full line takes 1.25 s to arrive and trace in): they go to the artists, so they must read."""
    m, r = motion, motion.rainbow
    s.drop(100, "2027, every digit its own colour, riding a wave", art.fit_point_budget(year_rainbow("2027"), 84), {11: 150},
           blackout=SHORT_BLACKOUT)
    _after(s, 100, "The drop: the lattice chase in every colour", r(m.lattice, 1))
    s.hit(bar(102), "Credit", CREDITS[0], Look("hit", "Roman Duplex", "toxic"), {5: 110}, rays="green", most=80)
    s.frame(103, f"Credit: '{CREDITS[0]}' again, a colour a letter, riding a wave (Roman Duplex, rainbow)",
            motion.lettering(CREDITS[0], "Roman Duplex", "rainbow", 230, budget=70), {11: 150, 5: 200}, text=CREDITS[0])
    s.frame(104, f"Credit: '{CREDITS[1]}', rippling (Futural, frost)",
            motion.stacked(["CHRIS LORENZO", "& EV"], "Futural", "frost", 150), {11: 60, 5: 110}, beat=1, text=CREDITS[1])
    s.hit(bar(106), "The title", SHOUT, Look("hit", "Roman Duplex", "gold"), {5: 110}, rays="red", most=76)
    s.frame(107, "The title once more, every letter its own colour, turning like a coin (Times Roman, rainbow)",
            motion.lettering(SHOUT, "Times Roman", "rainbow", 230, budget=84), {8: 190}, text=SHOUT)
    s.dark(bar(108), "end")


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in (_intro, _verse, _drop1, _bridge, _closing_in, _breathe, _the_drop, _credits):
        section(s)
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--slots" in sys.argv:
        print("Vocal phrases (measured on the song; a header in the lyrics page picks the section, its lines fill it in order):")
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
