"""Delilah (pull me out of this), Fred again..: a laser show written to the song, bar by bar.

The song itself is NOT in the repo (buy it; put the MP3 at music/delilah.mp3, which git ignores). What is here
is the show, written against a beat grid measured from the track: 134.0 BPM, the first downbeat at 1.554 s,
so bar n starts at 1.554 + 1.7911 n seconds. The grid lands within ~10 ms of the kick at every drop.

Arc (bars): intro 0-18 (one white sheet that slowly multiplies), drop 1 at 19, a one-bar gap at 26, the first
breakdown at 35 (liquid sky), drop 2 at 43 (violet joins), a four-bar riser at 55, drop 3 at 59, the long
quiet breakdown at 67 (the A-Knot, then the title), the build at 89 (beams multiply), the tension at 99 (the
ring closes), THE drop at 107 (the first time the whole rainbow is used), a two-bar break at 121, the last
push at 123 (warm colours), and an outro at 131 that closes the fan back to the single white sheet it began
with. Colour is held back on purpose: blue and white until drop 2, violet then, the rainbow only at bar 107.

How it stays on the beat: each look is a Program-mode list that the projector steps by its own clock, one
scene per beat (0.4 s, 0.5 s, ...: the firmware counts in tenths, and 0.4+0.5+0.4+0.5 = 1.8 s is within 9 ms
of a bar) or per eighth (0.2, 0.2, 0.2, 0.3). A new list lands on a downbeat every few bars, which also
re-syncs it. A drop is set up by a blackout three beats before it: a Program cue takes ~1.25 s to send.
"""

from __future__ import annotations

from lightelf import art, show
from lightelf.program import Scene

from . import brand
from .choreo import BLUE, GREEN, OWN, RED, VIOLET, WHITE
from .nye_countdown import words

TITLE = "Delilah (pull me out of this)"
ARTIST = "Fred again.."
AUDIO = "music/delilah.mp3"
DURATION = 250.7

BPM = 133.996
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.211 + 3 * BEAT          # the first downbeat (the grid's beat 3)

YELLOW, CYAN, MAGENTA, CYCLE = 112, 144, 176, 208
RAINBOW = (RED, YELLOW, GREEN, CYAN, BLUE, VIOLET, MAGENTA, WHITE)

# graphics (see shows/choreo.py): lines group
LINE, VLINE, Y3, CROSS, X, FAN5, TRIANGLE, SQUARE, OCTAGON, STAR8, STAR12 = 17, 16, 21, 22, 23, 25, 26, 28, 30, 39, 38
RING = 0          # arcs group

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (19, "drop 1"), (26, "gap"), (27, "drop 1"), (35, "breakdown"), (43, "drop 2"),
    (55, "riser"), (59, "drop 3"), (67, "the long breakdown"), (89, "build"), (99, "tension"),
    (107, "THE drop"), (121, "break"), (123, "last push"), (131, "outro")]


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 2' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- beat-locked Program lists ----------------------------------------------------------

QUARTER = (0.4, 0.5)                 # two beats = 0.9 s (true 0.8955)
EIGHTH = (0.2, 0.2, 0.2, 0.3)        # four eighths = 0.9 s


def locked(make, count: int, unit=QUARTER) -> list[Scene]:
    """`count` steps, step i = make(i) -> (group, picture, channels), each lasting one beat (or eighth).
    Rotated so step 0 is what plays first (a list starts at its second scene)."""
    steps = []
    for i in range(count):
        group, picture, channels = make(i)
        steps.append(Scene(group, picture, unit[i % len(unit)], channels))
    return steps[-1:] + steps[:-1]


def hold(group: str, picture: int, **channels) -> list[Scene]:
    """One look, held until the next cue (no stepping)."""
    return [Scene(group, picture, 25.5, channels)]


# --- the looks ------------------------------------------------------------------------

def sheet_turn(color=WHITE, speed=140) -> list[Scene]:
    return hold("lines", LINE, color=color, rotate=speed)


def beams_turn(picture: int, color=BLUE, speed=150) -> list[Scene]:
    return hold("lines", picture, color=color, rotate=speed)


def cross_on_beats(a=BLUE, b=WHITE, n=16) -> list[Scene]:
    """A cross that clicks round a sixteenth of a turn every beat, flashing between two colours (8 steps make a
    quarter turn, which a cross can't tell from none, so 8 or 16 loop seamlessly)."""
    return locked(lambda i: ("lines", CROSS, {"rotate": 64 - 4 * i, "color": (a, b)[i % 2]}), n)


def fan_jump(a=CYAN, b=BLUE) -> list[Scene]:
    """A five-beam fan that jumps between two angles on every beat."""
    return locked(lambda i: ("lines", FAN5, {"rotate": (0, 32)[i % 2], "color": (a, b)[i // 2 % 2]}), 16)


def rings_out(a=BLUE, b=WHITE) -> list[Scene]:
    """Rings rushing outwards, one an eighth: a tunnel at 2x the beat. Every fourth ring white."""
    sizes = (200, 130, 60, 0)
    return locked(lambda i: ("arcs", RING, {"size": sizes[i % 4], "color": b if i % 4 == 3 else a}), 16, EIGHTH)


def star_pump(color=WHITE, accent=BLUE) -> list[Scene]:
    """An eight-ray star that punches full size on the beat and shrinks on the off-beat."""
    return locked(lambda i: ("lines", STAR8, {"size": (0, 70)[i % 2], "rotate": 64 - 2 * (i // 2),
                                              "color": (color, accent)[i % 2]}), 16, EIGHTH)


def liquid(color=BLUE, wave=135) -> list[Scene]:
    return hold("lines", LINE, color=color, wave=wave)


def scissor_beats(a=VIOLET, b=BLUE, n=16) -> list[Scene]:
    """The X opens and closes on the beat while it turns."""
    return locked(lambda i: ("lines", (X, CROSS)[i % 2], {"rotate": 64 - 4 * i, "color": (a, b)[i % 2]}), n)


def octagon_rush(a=BLUE, b=VIOLET) -> list[Scene]:
    """Octagons rushing at you, one an eighth, twisting."""
    sizes = (200, 130, 60, 0)
    return locked(lambda i: ("lines", OCTAGON, {"size": sizes[i % 4], "rotate": 64 - 2 * i,
                                                "color": (a, b)[i // 4 % 2]}), 16, EIGHTH)


def star_chase(colors=(WHITE, VIOLET)) -> list[Scene]:
    stars = (33, 34, 37, 38)
    return locked(lambda i: ("lines", stars[i % 4], {"rotate": 64 - (i * 5) % 65, "color": colors[i % len(colors)]}),
                  16, EIGHTH)


def riser(color=VIOLET) -> list[Scene]:
    """Rings collapsing into the distance, faster and faster (a riser does not need to be on the grid)."""
    out = [Scene("arcs", RING, sec, {"size": s, "color": color}) for sec in (0.3, 0.2, 0.1) for s in (0, 70, 140, 210)]
    return out[-1:] + out[:-1]


def warp_beats(a=BLUE, b=WHITE, n=16) -> list[Scene]:
    """A starburst rushing at you on every beat."""
    return locked(lambda i: ("lines", STAR8, {"size": (200, 0)[i % 2], "rotate": 64 - 2 * i, "color": (a, b)[i // 2 % 2]}),
                  n, EIGHTH)


def iris_close(step_unit=QUARTER, color=WHITE) -> list[Scene]:
    """The ring tightening a notch each step, then snapping open again."""
    sizes = (0, 40, 80, 120, 150, 175, 195, 210)
    return locked(lambda i: ("arcs", RING, {"size": sizes[i % 8], "color": color}), 16, step_unit)


def supernova_beats(n=16) -> list[Scene]:
    """THE drop: a starburst on each downbeat, rainbow rings blooming out between."""
    def make(i):
        if i % 4 == 0:
            return "lines", STAR12, {"color": WHITE, "rotate": 64 - 4 * (i // 4)}
        return "arcs", RING, {"size": (150, 80, 0)[i % 4 - 1], "color": RAINBOW[i % 8]}
    return locked(make, n)


def rainbow_star_chase() -> list[Scene]:
    stars = (33, 34, 37, 38)
    return locked(lambda i: ("lines", stars[i % 4], {"rotate": 64 - (i * 5) % 65, "color": RAINBOW[i % 8]}), 16, EIGHTH)


def rainbow_cuts() -> list[Scene]:
    shapes = [("lines", STAR8), ("arcs", RING), ("lines", TRIANGLE), ("arcs", 36), ("lines", CROSS), ("arcs", 46),
              ("lines", FAN5), ("arcs", 44)]
    return locked(lambda i: (*shapes[i % 8], {"color": RAINBOW[(i * 3) % 8]}), 16, EIGHTH)


def fan_colour_cycle() -> list[Scene]:
    return locked(lambda i: ("lines", FAN5, {"rotate": (0, 32)[i % 2], "color": CYCLE}), 16)


# --- the show ------------------------------------------------------------------------

def cues() -> list[show.Cue]:
    p = show.program
    c: list[show.Cue] = []
    add = c.append

    def drop(at_bar: int, label: str, look, *args):
        """Blackout on the last bar's second beat (three beats of held breath), then the look lands on the downbeat.
        Three beats, not two: a Program cue needs ~1.25 s (its list, the 0.3 s gap, then the mode switch)."""
        add(show.blackout(bar(at_bar, -3), f"held breath before {label}"))
        add(p(bar(at_bar), label, look(*args)))

    # intro: one white sheet in the dark, slowly multiplying as the highs come in
    add(show.blackout(0.0, "dark"))
    add(p(bar(0), "Intro: one white sheet turning slowly", sheet_turn(WHITE, 135)))
    add(p(bar(7), "Intro: it splits in three, blue", beams_turn(Y3, BLUE, 140)))
    add(p(bar(11), "Intro: five beams", beams_turn(FAN5, BLUE, 150)))
    add(p(bar(15), "Intro: the star wakes up, flashing on the beat", cross_on_beats(BLUE, WHITE)))
    add(show.blackout(bar(17), "the music drops away"))

    # drop 1: blue and white only, a new look every four bars
    drop(19, "DROP 1: the cross clicks round on every beat", cross_on_beats, BLUE, WHITE)
    add(p(bar(23), "Drop 1: the fan jumps on every beat", fan_jump(CYAN, BLUE)))
    add(show.blackout(bar(26), "one-bar gap"))
    add(p(bar(27), "Drop 1: rings rushing outwards on the eighths", rings_out(BLUE, WHITE)))
    add(p(bar(31), "Drop 1: the star pumps with the kick", star_pump(WHITE, BLUE)))

    # breakdown: bass gone, liquid sky
    add(p(bar(35), "Breakdown: liquid sky", liquid(BLUE, 135)))
    add(p(bar(39), "Breakdown: the sky swells", liquid(CYAN, 160)))

    # drop 2: violet joins
    drop(43, "DROP 2: the scissor opens and closes on the beat", scissor_beats, VIOLET, BLUE)
    add(p(bar(47), "Drop 2: octagons rushing at you", octagon_rush(BLUE, VIOLET)))
    add(p(bar(51), "Drop 2: the star chase (the peak)", star_chase((WHITE, VIOLET))))
    add(p(bar(55), "Riser: rings falling away, faster", riser(VIOLET)))
    drop(59, "DROP 3: a starburst on every beat", warp_beats, BLUE, WHITE)
    add(p(bar(63), "Drop 3: the fan jumps", fan_jump(WHITE, VIOLET)))

    # the long breakdown: the room goes quiet; the A-Knot, then the title
    add(show.blackout(bar(67), "silence"))
    add(p(bar(68), "Breakdown: a deep-blue sheet, barely moving", liquid(BLUE, 130)))
    add(show.frame(bar(72), "Breakdown: the A-Knot turning like a coin", brand.knot("white", size=520), "coin"))
    add(show.frame(bar(80), "Breakdown: PULL ME OUT", words("PULL ME OUT", "white", 120, budget=120), "warp"))
    add(show.frame(bar(84), "Breakdown: OF THIS", words("OF THIS", "cyan", 140, budget=110), "warp"))

    # the build: beams multiply and spin faster every two bars
    for i, (picture, speed, color) in enumerate([(VLINE, 150, WHITE), (Y3, 165, BLUE), (FAN5, 180, BLUE),
                                                 (STAR8, 200, WHITE), (STAR12, 225, WHITE)]):
        add(p(bar(89 + 2 * i), f"Build: {('one beam', 'three beams', 'five beams', 'eight beams', 'twelve beams')[i]}, spinning faster",
              beams_turn(picture, color, speed)))
    # the tension: the ring closes, faster and faster
    add(p(bar(99), "Tension: the ring tightens on the beat", iris_close(QUARTER)))
    add(p(bar(103), "Tension: now on the eighths", iris_close(EIGHTH)))
    add(p(bar(105), "Tension: snapping shut", iris_close((0.1,), WHITE)))

    # THE drop: the rainbow, for the first time
    drop(107, "THE DROP: starbursts and rainbow rings", supernova_beats)
    add(p(bar(111), "The drop: rainbow star chase", rainbow_star_chase()))
    add(p(bar(115), "The drop: rainbow cuts on the eighths", rainbow_cuts()))
    add(p(bar(119), "The drop: the fan in every colour", fan_colour_cycle()))
    add(show.blackout(bar(121), "break"))
    add(show.frame(bar(122), "Break: the A-Knot in every colour", brand.knot_rainbow(), "zoom"))

    # the last push: warm colours
    add(p(bar(123), "Last push: the cross in red and gold", cross_on_beats(RED, YELLOW)))
    add(p(bar(127), "Last push: the fan, magenta and cyan", fan_jump(MAGENTA, CYAN)))

    # outro: the fan closes back to the single white sheet it began with
    add(p(bar(131), "Outro: eight beams", beams_turn(STAR8, BLUE, 160)))
    add(p(bar(133), "Outro: five", beams_turn(FAN5, BLUE, 150)))
    add(p(bar(135), "Outro: three", beams_turn(Y3, BLUE, 140)))
    add(p(bar(137), "Outro: one white sheet, as it began", sheet_turn(WHITE, 135)))
    add(show.blackout(DURATION - 0.6, "end"))
    return show.build(_chain(c))


def _chain(cues: list[show.Cue]) -> list[show.Cue]:
    """A Program list that follows another needs no mode switch: send the list alone, so the new look starts the
    moment it lands, on the downbeat (with the switch after it, the list could take effect ~0.5 s early)."""
    cues = sorted(cues, key=lambda q: q.at)
    for prev, cue in zip(cues, cues[1:]):
        if cue.motion.startswith("program") and prev.motion.startswith("program"):
            cue.commands = cue.commands[:1]
    return cues


if __name__ == "__main__":
    for cue in cues():
        print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
