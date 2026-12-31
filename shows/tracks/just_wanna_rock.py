"""Just Wanna Rock · Lil Uzi Vert. Five kicks, five lights in the floor, and one stick dancer who has to hit them all.

Neither the song nor its words are in the repo (music/just-wanna-rock.mp3 and -lyrics.txt are private). What is here
is the show, and the numbers it was measured from.

THE GRID, measured on the 123.925 s file. A comb over every kick of both drops fits 150.00 BPM (coherence 0.998), so
a beat is 0.4 s, a sixteenth is exactly 0.1 s and a bar is exactly 1.6 s: the projector's own clock counts in tenths
and never drifts against this song. Bar n starts at 0.220 + 1.6 n (the low band reaches 40 % of its peak there on all
32 drop bars, to within 2 ms).

THE FIVE KICKS. Every drop bar has the same Jersey club figure, kicks at beats 0, 1, 2, 2.75 and 3.5 of the bar
(median attack within 4 ms of that on each). In time: 0.4, 0.4, 0.3, 0.3, 0.2 s. The third gap is where it trips.

THE INTRO IS THE SAME FIGURE SLOWED DOWN. Its kicks land at 0.22, 0.72, 1.22, 1.60, 1.97 s and repeat every 2.0 s: the
same five at 120 BPM, four long bars filling bars 0 to 5 exactly. So the dancer warms up in slow motion.

    bars  0-4    the figure at 4/5 speed, the chopped voice, the title line, then a cut to nothing
    bars  5-12   pads alone; one shout at bar 10 beat 3, another at bar 12 beat 1
    bars 13-17   a held tone and noise; a spoken tag at bar 16; a whoop on the downbeat of 17
    bars 18-20   the same short line three times, a bar apart, thinning to nothing at the end of 20
    bars 21-36   DROP 1: bass and the five kicks (first kick 33.82 s). Two eights: the rap comes in from the second bar
    bars 37-44   pads again, kicks gone; one line at bar 40 beat 2; the two shouts at bars 42 and 44
    bars 45-52   the held tone, tag, whoop and three lines again
    bars 53-60   DROP 2 (85.02 s): a stab of voice on all four beats over the five kicks
    bars 61-68   the voice drops out, claps on beats 2.5, 3 and 3.5 (97.82 s): the biggest room
    bars 69-75   pads alone, faded out by 121 s

THE STORY. The lead is one figure, and the stage is THE FIVE: five lights in the floor, spaced as the kicks are spaced
in time (0, 1, 2, 2.75, 3.5), so the floor is a picture of the rhythm. He stands on the light whose kick he is hitting.

  * Intro: slow motion, alone, white. The five lights come on one after another.
  * Pads, bars 5-15: eleven bars of beams in haze and no picture. The shouts are answered by one star of light, held.
  * Bars 16-20: a microphone, a leap held in the air, then three refusals, arms crossed overhead, each redder.
  * Drop 1: ONE dancer. In the second eight (the verse line that brings somebody in) there are TWO.
  * Pads again: the projector's own dancer, the mark, and him floating. The second leap is for two.
  * Drop 2: THREE. Then everybody freezes on one word in the dark, and at bar 61 it is FIVE, one colour each, one for
    every kick: the only rainbow (bars 61-68). They drop on the claps.
  * Outro: he is alone on the floor again, credits, and the lights go out.

LOCKED TO THE KICKS. A Program list in a drop is always five steps of 0.4, 0.4, 0.3, 0.3 and 0.2 s (`kicks`), so every
beam pattern cuts on the real kicks, whichever kick it comes in on. `LIMBS` is the dancer himself in beams: a leg-stand,
arms up, a star jump, a T, a lean. The drawn poses land on kicks too, two a bar at most: Bluetooth cannot carry more.
  - A drawing shows 0.20-0.27 s after its last byte (docs/FINDINGS.md section 3), so drawn frames land DRAWN_EARLY ahead.
    Half that lag, so the wall and the preview are each within a tenth of a second of the beat.
  - A list starts when the list itself lands, so lists are sent without the mode switch (the same section): with it the
    first kick of a drop would show about 0.4 s early. Only the very first list carries the switch.

NO STROBE. The one-line idea for this song asked for hard strobes. docs/show-craft.md (Safety) rules them out: no cut under
0.2 s and never full-frame on and off. So the punch comes from FREEZE FRAMES: a shape cut hard to another shape on
the kick, nothing under 0.2 s, no dark steps inside any list, at most two colour changes a bar, and builds that tighten by
halving their steps down to 0.2 s. A test holds all of that.

COLOUR. White is him, acid green is the floor and the kicks, red is refusal and the shouts. Nothing else before bar 61.
LETTERING. Futural capitals. The title's last word is danced on three times, never the same way.
CREDITS. Artist, then title, over the pads at the end.

Line timings came from a web .lrc, checked against attacks in the 700-5000 Hz band: ONSETS has what was measured. One
neutral word comes from the private page at run time if it matches (WORDS); without it the picture takes the room.
"""

from __future__ import annotations

import hashlib
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, illustrate as il, library, motion as m
from ..lyrics import Slot, parse_lyrics
from ..motion import GREEN, RED, WHITE, spec

TITLE, ARTIST = "Just Wanna Rock", "Lil Uzi Vert"
AUDIO = "music/just-wanna-rock.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "just-wanna-rock-lyrics.txt"
DURATION = 123.925
BPM, BAR0 = 150.0, 0.220
BEAT, BAR = 0.4, 1.6
G = m.Grid(BPM)

KICKS = (0, 1, 2, 2.75, 3.5)                 # the beats of a bar that have a kick
GAPS = (0.4, 0.4, 0.3, 0.3, 0.2)             # seconds from each kick to the next
SECTIONS = [(0, "slow motion"), (5, "haze"), (13, "haze: the build"), (16, "the tag"), (18, "three refusals"),
            (21, "drop 1: ONE"), (29, "drop 1: TWO"), (37, "pads: floating"), (45, "the build again"),
            (48, "the tag again"), (50, "three refusals, two of them"), (53, "drop 2: THREE"), (61, "FIVE: RAINBOW"),
            (69, "alone again"), (70, "credits")]
DROPS = (21, 53, 61)
PEAK, PEAK_END = 61, 69
DARK = 0.80                                  # seconds of dark before a drop: two beats
END = 75.2
HAZE_BARS = (5, 16)                          # beams only
BUILTINS = {37.25: ("prog:animation_b:8", 2.25), 45.25: ("prog:animation_a:46", 1.75)}       # bar: (look, bars)
GAP = show.COMMAND_GAP_SECONDS + 0.1         # after a cue lands: the command gap and a tenth of a second to spare
DRAWN_EARLY = 0.1                            # see LOCKED TO THE KICKS
RAINBOW = ("red", "yellow", "green", "cyan", "purple")
HAZE_DROPS = tuple(n for r in [random.Random("just-wanna-rock")] for n in DROPS if r.random() < 1 / 3)     # a seeded roll: the
#                                              drops that get a sheet of haze between their pictures (it picks the first)

# Row of the page (its header is row 0): (bar, beat) at which the line starts, by its attack in this file. Rows 7, 23, 24
# and 37-44 are asides. Under the kicks good to about a quarter of a beat.
ONSETS = {1: (0, 1.15), 2: (2, .65), 3: (3, 1.7), 4: (10, 3), 5: (12, 1), 6: (16, 0), 7: (17, 0), 8: (18, 0), 9: (19, 0),
          10: (20, 0), 11: (21, 3.9), 12: (24, 2.9), 13: (26, 2.9), 14: (28, 2.6), 15: (30, .35), 16: (31, 0), 17: (32, 0),
          18: (33, 2), 19: (34, 1.5), 20: (35, 1.9), 21: (40, 2), 22: (42, 3), 23: (44, 1), 24: (48, 0), 25: (49, 0),
          26: (50, 0), 27: (51, 0), 28: (52, 0), **{29 + i: (53 + i, 0) for i in range(8)},
          **{37 + i: (61 + i, 1.8) for i in range(8)}}
ASIDES = {6, 24, *range(37, 45)}
ROWS = 45
# The row whose last word goes on the wall with its picture: digest of the word. A page that differs shows the picture alone.
WORDS = {16: "8368ec5f1a15"}


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def slow(n: int, beat: float = 0) -> float:
    """Seconds of beat `beat` of slow bar n: the intro runs at 120 BPM."""
    return BAR0 + 2.0 * n + 0.5 * beat


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    return f"bar {b:5.2f}  " + next((name for first, name in reversed(SECTIONS) if b >= first - 1e-6), SECTIONS[0][1])


# --- the page ------------------------------------------------------------------------------------------------------

def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    groups, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in groups for line in group]
    fits = len(lines) == ROWS
    out = [Slot(n + b / 4, 4, "adlib" if row in ASIDES else "line", ("song", 0), text=lines[row] if fits else None, yours=fits,
                role=f"row {row}") for row, (n, b) in ONSETS.items()]
    return out, [f"expected {ROWS} rows, found {len(lines)}: pictures only"] if lines and not fits else []


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    table, notes = slots(lyrics)
    return "\n".join([f"{s.role:7} {bar(s.bar):7.2f}s  {where(bar(s.bar))}  {len(s.text or '')} letters" for s in table] + notes)


def token(table: list[Slot], row: int) -> str | None:
    """The last word of a row if it is the one this show was drawn for, else None."""
    text = next((s.text for s in table if s.role == f"row {row}"), None) or ""
    found = re.findall("[a-z0-9]+", text.lower())
    good = found and hashlib.sha256(found[-1].encode()).hexdigest()[:12] == WORDS[row]
    return found[-1].upper() if good else None


# --- the dancer ------------------------------------------------------------------------------------------------------

def _pose(head, neck, hip, left, right) -> dict:
    """left, right: (elbow, hand, knee, foot)."""
    (le, lh, lk, lf), (re_, rh, rk, rf) = left, right
    return dict(head=head, neck=neck, hip=hip, le=le, lh=lh, re=re_, rh=rh, lk=lk, lf=lf, rk=rk, rf=rf,
                back=((neck[0] + hip[0]) / 2, (neck[1] + hip[1]) / 2))


def _flip(p: dict) -> dict:
    f = {k: (-x, y) for k, (x, y) in p.items()}
    return {**f, "le": f["re"], "re": f["le"], "lh": f["rh"], "rh": f["lh"], "lk": f["rk"], "rk": f["lk"], "lf": f["rf"], "rf": f["lf"]}


ROCK = _pose((-28, 66), (-18, 46), (8, -16), ((-54, 58), (-46, 98), (-18, -54), (-36, -96)), ((16, 20), (50, 6), (40, -46), (42, -96)))
KICK = _pose((-16, 72), (-8, 52), (-4, -8), ((-42, 46), (-66, 16), (-10, -52), (-18, -96)), ((28, 54), (62, 74), (38, -14), (82, -30)))
POSES = {
    "set": _pose((0, 62), (0, 44), (0, -18), ((-38, 30), (-14, 4), (-36, -52), (-32, -96)), ((38, 30), (14, 4), (36, -52), (32, -96))),
    "rock": ROCK, "rock back": _flip(ROCK),
    "up": _pose((0, 62), (0, 42), (0, -22), ((-46, 50), (-44, 96), (-42, -50), (-34, -96)), ((46, 50), (44, 96), (42, -50), (34, -96))),
    "kick": KICK, "kick back": _flip(KICK),
    "low": _pose((0, 12), (0, -8), (0, -60), ((-38, -6), (-70, 14), (-54, -52), (-38, -96)), ((38, -6), (70, 14), (54, -52), (38, -96))),
    "leap": _pose((0, 80), (0, 60), (0, 4), ((-42, 70), (-88, 96), (-44, -14), (-88, -46)), ((42, 70), (88, 96), (44, -14), (88, -46))),
    "no": _pose((0, 48), (0, 28), (0, -24), ((-56, 46), (34, 100), (-28, -58), (-32, -96)), ((56, 46), (-34, 100), (28, -58), (32, -96))),
    "float": _pose((-40, 58), (-28, 44), (12, 0), ((-58, 66), (-94, 60), (46, -8), (84, 6)), ((2, 62), (24, 96), (40, -34), (74, -58))),
}
STEPS = ("set", "rock", "rock back", "up", "kick", "kick back", "low", "leap", "no", "float")
icons.add({"kick_dancer": icons.Icon(lambda k=0: il.figure(POSES[STEPS[k % len(STEPS)]], head=18), len(STEPS), {11: 70},
                                     "a club dancer: set, rocks both ways, arms up, kicks, drops low, leaps, refuses, floats")},
          {"kick_dancer": (5, {"party", "dance"})})


def him(pose: str, color: str = "white", size: float = 190, x: float = 0, y: float = -15, simple: bool = False) -> list[list[int]]:
    return icons.render(il.figure(POSES[pose], head=20 if simple else 18, simple=simple), (color, color), size, x, y)


def light_x(k: int) -> float:
    """Where the light of kick k is in the floor: the bar, laid out left to right."""
    return -270 + 540 * KICKS[k] / 3.5


def floor(lit=(), color: str = "green", rest: str | None = "white", y: float = -300) -> list[list[int]]:
    """THE FIVE. Lit lights stand tall in `color`; the others are short, in `rest` (None: they are not on yet)."""
    out = []
    for k in range(5):
        if k in lit or rest:
            out += m.segs([((light_x(k), y), (light_x(k), y + (95 if k in lit else 32)))], color if k in lit else rest)
    return out


def on(k: int, pose: str, color: str = "white", size: float = 190, light: str = "green") -> list[list[int]]:
    """Him, on the light of kick k."""
    return floor((k,), light) + him(pose, color, size, 0.55 * light_x(k), 45)


def crew(poses, colors, size: float = 150, y: float = -40, spread: float = 230) -> list[list[int]]:
    n = len(poses)
    reach = max(abs(x) for pose in poses for x, _ in POSES[pose].values()) * size / 100
    spread = min(spread, 338 - reach)
    return [p for i, (pose, c) in enumerate(zip(poses, colors))
            for p in him(pose, c, size, -spread + 2 * spread * i / (n - 1), y, simple=n > 2)]


def one_each(poses, size: float = 135, lights: bool = False, turn: int = 0) -> list[list[int]]:
    """Five dancers, each on the light of his own kick and in its colour."""
    out = []
    wide = min(0.9, (338 - max(abs(x) for pose in poses for x, _ in POSES[pose].values()) * size / 100) / 270)
    for k, pose in enumerate(poses):
        c = RAINBOW[(k + turn) % 5]
        out += him(pose, c, size, light_x(k) * wide, -70, simple=True)
        out += m.segs([((light_x(k) * wide, -300), (light_x(k) * wide, -235))], c) if lights else []
    return out


def dice(pose: str, size: float = 135, turn: int = 0) -> list[list[int]]:
    """Five dancers set out like the five on a die: the whole wall."""
    return [p for i, (x, y) in enumerate(((-205, 165), (205, 165), (0, 0), (-205, -165), (205, -165)))
            for p in him(pose, RAINBOW[(i + turn) % 5], size, x, y, simple=True)]


def word(text: str, scheme: str, budget: int, height: float = 170, width: float = 300, y: float = 0) -> list[list[int]]:
    return m.lettering(text, "Futural", scheme, height, y=y, budget=budget, width=width)


def brackets(color: str = "white", e: float = 300, arm: float = 80) -> list[list[int]]:
    """A camera's viewfinder: this is a freeze frame."""
    return art.to_points([[[sx * e, sy * (e - arm)], [sx * e, sy * e], [sx * (e - arm), sy * e]] for sx in (-1, 1) for sy in (-1, 1)],
                         art.COLORS[color], steps=2)


# --- lists that cut on the kicks ---------------------------------------------------------------------------------------

LIMBS = (spec(m.Y3, rotate=64), spec(m.Y3, rotate=0), spec(m.X), spec(m.CROSS, rotate=64), spec(m.X, rotate=52))


SWAY = {"hmove": 215, "zoom": 215}            # what a beam does between two kicks, unless its pattern says otherwise
GROOVE = {11: 255}                           # a wave through the body: he dances
TURN = {8: 175, 11: 160}                     # the same on a turntable: only without the five lights, which would turn too


def five(pattern, k: int = 0) -> list[tuple]:
    """Five shapes out of one of the kit's patterns."""
    steps = pattern(GREEN, WHITE, k)
    return [steps[i % len(steps)] for i in ((0, 2, 4, 5, 7) if len(steps) >= 8 else range(5))]


def sized(shapes, sizes=(0, 90, 40, 120, 0)) -> list[tuple]:
    """Shapes that rush at you: biggest on the first kick and the last."""
    return [(g, p, {**ch, "size": s}) for (g, p, ch), s in zip(shapes, sizes)]


def on_kicks(shapes, a: int = GREEN, b: int = WHITE, first: int = 0, **channels):
    """A list of five steps as long as the gaps between the kicks, coming in on kick `first`. Colour a for the three
    even kicks, b for the two that trip: two colour changes a bar, no more. The last step sits in slot one, because a
    list starts at its second scene."""
    from lightelf.program import Scene
    out = []
    for i in range(5):
        k = (first + i) % 5
        group, picture, ch = shapes[k]
        out.append(Scene(group, picture, GAPS[k], {**SWAY, **ch, "color": a if k < 3 else b, **channels}))
    return out[-1:] + out[:-1]


def cuts(shapes, seconds: float):
    """A list of equal steps, whole tenths."""
    from lightelf.program import Scene
    out = [Scene(g, p, seconds, dict(ch)) for g, p, ch in shapes]
    return out[-1:] + out[:-1]


class Score(m.Score):
    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, DARK)
        self.table, self.missed = table, []

    def _free(self, at: float) -> float:
        """Seconds of wire there are for a cue that lands at `at`."""
        last = self.last(at)
        return at - (last.at if last else -9) - GAP

    def draw(self, at: float, label: str, points, motion_, **tags) -> show.Cue | None:
        """One drawing, on the music at `at` seconds. If it cannot be sent whole it is left out and noted."""
        cue = show.encode(show.frame(at - DRAWN_EARLY, label, points, motion_))
        if cue.seconds > self._free(cue.at) + 1e-6:
            self.missed.append(f"{where(at)}: {label} ({len(points)} points, {cue.seconds:.2f} s, room {self._free(cue.at):.2f} s)")
            return None
        return self._add(cue, **{"text": None, "beat_at": at, **tags})

    def pic(self, n: float, beat: float, label: str, points, motion_, **tags):
        return self.draw(bar(n, beat), label, points, motion_, **tags)

    def budget(self, n: float, beat: float) -> int:
        """Points a drawing on bar n + beat may have."""
        writes = int((self._free(bar(n, beat) - DRAWN_EARLY) + 1e-6) / m.WRITE_SECONDS)
        return max(0, min(art.DRAW_POINT_BUDGET, (writes * m.WRITE_BYTES - m.FRAME_BYTES) // m.POINT_BYTES))

    def list(self, n: float, beat: float, label: str, scenes, switch: bool = False, **tags):
        """A Program list, exactly on bar n + beat, sent alone."""
        cue = show.program(bar(n, beat), label, scenes)
        if not switch:
            cue.commands = cue.commands[:1]
        if cue.seconds > self._free(cue.at) + 1e-6:
            self.missed.append(f"{where(cue.at)}: {label} ({cue.seconds:.2f} s, room {self._free(cue.at):.2f} s)")
            return None
        return self._add(cue, **{"scenes": scenes, "beat_at": cue.at, **tags})

    def kicks(self, n: int, label: str, shapes, a: int = GREEN, b: int = WHITE, first: int = 0, **channels):
        return self.list(n, KICKS[first], f"{label}, on the five kicks", on_kicks(shapes, a, b, first, **channels), locked=first)

    def lib(self, n: float, beat: float, look: str, label: str, colors=("green", "white"), motion_=None, **how):
        step = library.get(look).steps(colors=colors, **how)[0]
        if step.scenes:                                                 # the projector's own graphics take a colour too
            for scene in step.scenes:
                scene.channels["color"] = library.program_colors(colors)[0]
            return self.list(n, beat, label, step.scenes, look=look)
        move = {i: v for i, v in (motion_ or step.motion).items() if i != 5} or {11: 90}
        return self.pic(n, beat, label, step.points, move, look=look)


# --- the song ------------------------------------------------------------------------------------------------------------

def _slow_motion(s: Score) -> None:
    """Bars 0-4. The figure at 120 BPM; a light comes on with each new pose."""
    s.draw(slow(0, 1), "Slow motion: one dancer, still, on the first light", floor((0,), rest=None) + him("set", x=0), {11: 40}, row=1)
    s.draw(slow(0, 3), "Slow motion: he rocks one way, two lights", floor((0, 1), rest=None) + him("rock"), {11: 60}, row=1)
    s.draw(slow(1, 1), "Slow motion: and back, three lights", floor((0, 1, 2), rest=None) + him("rock back"), {11: 60}, row=1)
    s.pic(2, 2, "Slow motion: the title's last word, and him on top of it", him("up", size=105, y=165) + word("ROCK", "white", 80, y=-110),
          {11: 70}, row=2, text="ROCK")
    s.pic(3, 1.7, "Slow motion: a wave right through him, four lights", floor((0, 1, 2, 3), rest=None) + him("up"), {11: 200}, row=3)
    s.draw(slow(3, 1), "Slow motion: he drops, all five lights are on", floor(range(5)) + him("low"), {11: 110}, row=3)


def _haze(s: Score) -> None:
    """Bars 5-15: beams in the air and no picture. Then beams by addition: one, two, three, five."""
    s.list(5, 0, "Haze: one white sheet, turning", G.hold(m.beam(WHITE, 0)[0]), switch=True, look="beam:beam")
    s.lib(6, 2, "haze:searchlights", "Haze: searchlights cross the room", ("white", "green"))
    s.lib(7, 2.5, "haze:ladder_climb", "Haze: rungs of light climbing", ("green", "white"))
    s.lib(9, 0, "haze:fan_swing", "Haze: a green fan swings over", ("green", "white"))
    s.list(10, 3, "Haze: the shout: one red star of beams, held", G.hold(spec(m.STAR8, color=RED, rotate=134)), row=4)
    s.lib(11, 2.5, "haze:scissor_planes", "Haze: two planes open and close like scissors", ("white", "red"))
    s.list(12, 1, "Haze: the shout again: a wheel of red beams", G.hold(spec(m.WEDGES, color=RED, rotate=138, zoom=140)), row=5)
    turn = lambda pic, c, i: spec(pic, color=c, rotate=(64 - 8 * i) % 65, hmove=150)
    s.list(13, 0, "Build: ONE beam, a step every two beats", cuts([turn(m.LINE, WHITE, i) for i in range(4)], .8))
    s.list(14, 0, "Build: TWO beams, a step a beat", cuts([turn(m.X, (WHITE, WHITE, GREEN, GREEN)[i], i) for i in range(4)], .4))
    s.list(15, 0, "Build: THREE, then FIVE, on the half beat", cuts([turn((m.Y3, m.FAN5)[i // 4], (WHITE, GREEN)[i // 4], i)
                                                                   for i in range(8)], .2))


def _tag(s: Score, n: int, who: int) -> None:
    """The spoken tag and the whoop: a microphone, then a leap held in the air."""
    s.pic(n, 0, "The tag: a microphone", icons.icon("microphone", 0, ("white", "green"), 230), {11: 60}, row=6 if who == 1 else 24)
    s.pic(n, 2, "The tag: it is live", icons.icon("microphone", 1, ("green", "white"), 250), {11: 100}, row=6 if who == 1 else 24)
    leap = him("leap", size=230, y=0) if who == 1 else crew(("leap", "leap"), ("white", "green"), 165, 0, 160)
    s.pic(n + 1, 0, f"FREEZE FRAME: the whoop: {('one dancer', 'two dancers')[who - 1]} held in the air", leap, {8: 136, 11: 40}, row=7 if who == 1 else 25)
    s.list(n + 1, 1.5, "The iris opens", G.fit([spec(m.IRIS, "arcs", color=GREEN, rotate=150, zoom=150),
                                              spec(m.SWIRL, "arcs", color=WHITE, rotate=160, zoom=150)], 2.5))


def _refusals(s: Score, n: int, who: int) -> None:
    """The same short line three times: arms crossed overhead, each time redder, nearer; a big X for the stutter between."""
    rows = (8, 9, 10) if who == 1 else (26, 27, 28)
    looks = (("white", "white"), ("red", "white"), ("red", "red"))
    for i in range(3):
        a, b = looks[i]
        points = him("no", a, 180 + 45 * i, y=-10) if who == 1 else crew(("no", "no"), (a, b), 150 + 14 * i, -10, 150)
        s.pic(n + i, 0, f"Refusal {i + 1} of 3: arms crossed", points, {11: (120, 170, 230)[i]}, row=rows[i])
        if who == 2 and i < 2:
            s.pic(n + i, 2, "The stutter: they drop, arms wide", crew(("low", "low"), (b, a), 170, -10, 150), {11: 200}, row=rows[i])
        elif i < 2:
            s.list(n + i, 2, "The stutter: an X on every beat", cuts([spec(m.X, color=(WHITE, RED)[i], size=(60, 0)[j], rotate=64, zoom=140)
                                                                    for j in range(2)], .4))


def _hit(s: Score, n: float, beat: float, label: str, scenes, **tags) -> None:
    s.dark(bar(n, beat) - DARK, f"dark before bar {round(n + beat / 4)}")
    s.list(n, beat, label, scenes, drop=True, **tags)


def _one(s: Score) -> None:
    """Bars 21-28. One dancer."""
    _hit(s, 21, 0, "DROP 1: the dancer as beams: stand, arms up, star, T, lean, on the five kicks", on_kicks(LIMBS, WHITE, GREEN), locked=0)
    s.pic(22, 0, "One: kick 1, he rocks", on(0, "rock", size=240), GROOVE, row=11, dance=0)
    s.pic(22, 2.75, "One: tower blocks", icons.icon("tower_blocks", 0, ("white", "green"), 290), {11: 200}, row=11)
    s.kicks(23, "One: gates rush past", sized(five(m.gate_rush, 1)), GREEN, WHITE)
    s.pic(24, 0, "One: the title's last word in the viewfinder", word("ROCK", "green", 60, 190) + brackets("white"), {11: 200}, row=11, text="ROCK")
    s.kicks(24, "One: the ladder runs", five(m.ladder), WHITE, GREEN, first=2)
    for (n, b, k, pose) in ((25, 0, 0, "rock"), (25, 2, 2, "rock back"), (26, 0, 0, "kick"), (26, 2, 2, "kick back")):
        s.pic(n, b, f"One: kick {k + 1}, he goes: {pose}", on(k, pose, size=240), GROOVE, row=12, dance=k)
    s.pic(27, 0, "One: the title's last word under him, the floor lit", floor(range(5)) + word("ROCK", "white", 32, 200, 300, 10),
          {11: 200}, row=13, text="ROCK")
    s.pic(27, 2, "One: the wave goes right through him", on(2, "up", size=240), GROOVE, row=13, dance=2)
    if 21 in HAZE_DROPS:
        s.lib(28, 0, "haze:gateway", "One: a doorway of light: somebody is coming in", ("green", "white"))
    else:
        s.kicks(28, "One: the weave", five(m.weave), GREEN, WHITE)


def _two(s: Score) -> None:
    """Bars 28-36. Somebody joins him."""
    s.pic(28, 2.75, "TWO: a second dancer steps in, red", floor((3,)) + crew(("set", "rock"), ("white", "red"), 215, 25, 130), GROOVE, row=14, dance=3)
    s.pic(29, 1, "TWO: they rock together", floor((1,)) + crew(("rock", "rock back"), ("white", "red"), 215, 25, 140), GROOVE, row=14, dance=1)
    s.pic(30, .35, "TWO: one hit", icons.icon("shock", 1, ("red", "white"), 300), {8: 170}, row=15)
    s.pic(30, 2.4, "TWO: a knot slips undone", icons.icon("loose_knot", 2, ("white", "white"), 270), {11: 230}, row=15)
    s.kicks(31, "TWO: scissor beams", five(m.scissor), WHITE, RED)
    said = token(s.table, 16)
    trace = icons.icon("ecg", 1, ("green", "green"), 250, y=(110 if said else 0))
    s.pic(31, 2.75, "TWO: a pulse nobody can stop",
          trace + (word(said, "white", s.budget(31, 2.75) - len(trace), 140, 280, -130) if said else []), {11: 150}, row=16, text=said)
    s.pic(32, 1, "TWO: he stands on a stack of notes", icons.icon("cash", 0, ("green", "white"), 150, y=-215) + him("up", size=165, y=35),
          {11: 220}, row=17)
    s.pic(32, 3, "TWO: too big for the frame", him("up", size=325, y=0), TURN, row=17)
    s.kicks(33, "TWO: a cross clicks round", five(m.cross_click), WHITE, RED, first=1)
    s.pic(33, 3, "TWO: an arrow each way, and him between them", icons.icon("arrow", 0, ("green", "green"), 110, 225, 60)
          + icons.icon("arrow", 0, ("red", "red"), 110, -225, 60, mirror=True) + him("up", size=215), GROOVE, row=18)
    s.pic(34, 2.35, "TWO: which door", icons.icon("choice_doors", 1, ("white", "green"), 280), {8: 150}, row=19)
    s.kicks(35, "TWO: curtains of beams", five(m.curtain), GREEN, WHITE)
    s.pic(35, 2.5, "TWO: they go up", floor((2,)) + crew(("leap", "leap"), ("white", "red"), 160, 60, 160), GROOVE, row=20)
    for b, k, what in ((0, 0, "one"), (1.5, 2, "three")):
        s.pic(36, b, f"TWO: the count: {what}", word("13"[k // 2], "white", 14, 270, 200), {11: 40}, row=20, text="13"[k // 2])
    s.pic(36, 3, "TWO: the count: five, an open hand", icons.icon("hand", 0, ("green", "white"), 300), GROOVE, row=20)


def _floating(s: Score) -> None:
    """Bars 37-44. The kicks are gone."""
    s.lib(37, 1, "prog:animation_b:8", "Pads: the projector's own dancer, throwing sparks", ("white",))
    s.lib(39, 2, "logo:knot_halo", "Pads: the mark, a halo of short rays", palette="jungle")
    s.pic(40, 2.5, "Pads: he floats", him("float", size=220, y=0) + icons.icon("sparkles", 0, ("green", "green"), 90, 200, 190), {11: 90, 8: 134}, row=21)
    s.lib(41, 2, "haze:light_sheet_sweep", "Pads: a sheet of light passes under him", ("green", "white"))
    s.pic(42, 3, "FREEZE FRAME: the shout: caught mid-leap", him("leap", "red", 215, y=0) + brackets("white"), {11: 60}, row=22)
    s.lib(43, 2.5, "logo:knot_viewfinder", "Pads: the mark in the viewfinder", palette="mono")
    s.pic(44, 1, "FREEZE FRAME: the shout again: he kicks", him("kick", "white", 215, y=0) + brackets("red"), {11: 90}, row=23)
    s.lib(45, 1, "prog:animation_a:46", "Build: the projector's own hexagon tunnel", ("green",))
    s.list(47, 0, "Build: petals of beams, a step a beat", cuts([spec(p, color=c, rotate=r, hmove=150) for p, c, r in
           ((m.STAR4, WHITE, 64), (m.STAR4, WHITE, 48), (m.FAN5, GREEN, 32), (m.FAN5, GREEN, 16))], .4))


STABS = (spec(m.STAR4), spec(m.DIAMOND), spec(m.STAR8), spec(m.HOURGLASS), spec(m.STAR5))


def _three(s: Score) -> None:
    """Bars 53-60. A stab of voice on every beat; three dancers; then everybody stops."""
    trio = ("white", "green", "red")
    _hit(s, 53, 0, "DROP 2: stars and diamonds, on the five kicks", on_kicks(STABS, WHITE, GREEN, zoom=170), locked=0, row=29)
    s.pic(54, 0, "THREE: arms up", crew(("rock", "up", "rock back"), trio, 190), GROOVE, row=30, dance=0)
    s.pic(54, 2.75, "THREE: they drop", floor((3,)) + crew(("low", "low", "low"), trio, 165), GROOVE, row=30, dance=3)
    s.kicks(55, "THREE: the dancer as beams, in red", LIMBS, WHITE, RED, hmove=205)
    s.kicks(55, "THREE: pinwheels", five(m.pinwheel), RED, WHITE, first=3)
    s.pic(56, 1, "THREE: the speaker, three rings", icons.icon("speaker", 3, ("white", "green"), 280), {11: 170}, row=32)
    s.kicks(56, "THREE: rings rush out", sized(five(m.tunnel)), GREEN, WHITE, first=3)
    s.lib(57, 2, "logo:knot_diamond", "THREE: the mark in a diamond, tumbling", palette="jungle")
    s.pic(58, 1, "THREE: kick, kick, kick", crew(("kick", "kick", "kick"), trio, 185), GROOVE, row=34, dance=1)
    s.kicks(58, "THREE: a ceiling and a floor", five(m.rails), GREEN, WHITE, first=3)
    s.pic(59, 1, "THREE: and back", crew(("kick back", "kick back", "kick back"), trio, 185), GROOVE, row=35, dance=1)
    s.kicks(59, "THREE: the swirl", five(m.iris), RED, WHITE, first=4)


def _five(s: Score) -> None:
    """Bars 61-68. The last shout lights a dark room with one white star, held; on the downbeat it becomes the
    rainbow, five colours on five kicks. Then five dancers, one for each kick."""
    from lightelf.program import Scene
    hues = (RED, m.GOLD, GREEN, m.CYAN, m.VIOLET)
    chase = lambda shapes, first=0, **ch: [Scene(g, p, sec, {**SWAY, **c, **ch, "color": hues[k]}) for k, (g, p, c), sec in
                                           ((k, shapes[k], GAPS[k]) for k in ((first + i - 1) % 5 for i in range(5)))]
    wheel = chase([spec(m.STAR12), spec(m.WEDGES), spec(m.STAR8), spec(m.PINWHEEL), spec(m.STAR7)], zoom=160)
    held = Scene("lines", m.STAR8, .4, {"color": WHITE, "rotate": 64})
    _hit(s, 60, 3, "EVERYBODY FREEZES: one white star, held; then the rainbow on the five kicks", [wheel[0], held, *wheel[1:]], row=36)
    s.pic(62, 0, "FIVE dancers, each on the light of his own kick", one_each(("rock", "up", "up", "up", "rock back"), 150, lights=True),
          GROOVE, row=38, dance=0)
    s.pic(62, 2.5, "FIVE: down, on the clap", one_each(("low",) * 5, 150), GROOVE, row=38)
    s.list(63, 0, "FIVE: gates in every colour, on the five kicks", chase(sized(five(m.gate_rush, 0))), locked=0)
    s.lib(63, 3.5, "logo:knot_rainbow", "FIVE: the mark in every colour", None)
    s.list(64, 2, "FIVE: a cross clicks round, on the five kicks", chase(five(m.cross_click, 1), 2), locked=2)
    s.pic(65, 1, "FIVE: like the five on a die, arms up", dice("up"), TURN, row=41, dance=1)
    s.pic(65, 3.5, "FIVE: they all drop, colours swapped", dice("low", turn=1), {8: 215, 11: 120}, row=41, dance=4)
    s.list(66, 2, "FIVE: fans thrown side to side, on the five kicks", chase(five(m.fan_scan), 2), locked=2)
    s.pic(67, 1, "FIVE: kick line", one_each(("kick",) * 5, 150, turn=2), TURN, row=43, dance=1)
    s.list(67, 3.5, "FIVE: pinwheels, on the five kicks", chase(five(m.pinwheel, 1), 4), locked=4)
    s.pic(68, 2.5, "FIVE: everybody in the air", dice("leap", 125, turn=3), TURN, row=44)


def _alone(s: Score) -> None:
    """Bars 69-75. The first picture again, then the credits, then the floor goes dark."""
    s.pic(69, 1.75, "Alone again, on five lights", floor(range(5)) + him("set"), {11: 40})
    first, last = ARTIST.upper().rsplit(" ", 1)
    s.pic(70, 2, "Credit: the artist", m.stacked([first, last], "Futural", "white", 110, scale=1.1), {11: 45}, text=ARTIST.upper())
    a, b = TITLE.upper().rsplit(" ", 1)
    s.pic(72, 1.5, "Credit: the title", word(a, "white", 78, 105, 300, 125) + word(b, "green", 60, 185, 290, -95), {11: 45}, text=TITLE.upper())
    s.pic(74, 1, "One light left, and him", floor((0,), rest=None) + him("set"), {11: 40})
    s.dark(bar(END), "end")


def score(lyrics: str | None = None) -> Score:
    s = Score(slots(lyrics)[0])
    _slow_motion(s)
    _haze(s)
    _tag(s, 16, 1)
    _refusals(s, 18, 1)
    _one(s)
    _two(s)
    _floating(s)
    _tag(s, 48, 2)
    _refusals(s, 50, 2)
    _three(s)
    _five(s)
    _alone(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no room for:\n  " + "\n  ".join(s.missed))
    return show.build(s.cues)


if __name__ == "__main__":
    for c in cues():
        print(f"{c.at:7.2f}  {where(getattr(c, 'beat_at', c.at)):42} {len(c.points or []):4d} pts  slack {c.slack or 0:5.2f}  {c.label}")
