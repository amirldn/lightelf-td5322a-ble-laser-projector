"""Keyframed Program-mode sequences: the projector loops them by itself.

A Program scene list (up to 20 scenes, each 0.1-25.5 s) is sent once and then stepped and looped by the
projector's own clock. Nothing more crosses Bluetooth, so this is real on-device animation at up to 10 keyframes
a second with none of the glitches that streaming frames causes (see docs/FINDINGS.md).

Webcam-verified keyframe channels (survey 3): rotate 0-64 (a fixed half turn: 0 upside down, 32 a quarter,
64 upright), colour, the graphic itself, and size (0 full size; 0-64 shrinks only to ~60%; up to ~220 shrinks
much further but bends asymmetric shapes, so the big range is used only on round/symmetric graphics).
Stacked continuous motions (values 128-255) can ride on top of any keyframe.

Each SEQUENCE is (builder, energy 1-5, tags, note). A list starts playing at its second scene, which doesn't
matter for loops.
"""

from __future__ import annotations

from lightelf.program import MAX_SCENES, Scene

RED, VIOLET, BLUE, GREEN, OWN = 16, 32, 48, 64, 80
RAINBOW = (16, 32, 48, 64, 112, 144, 176, 208)


def locked(make, count: int, unit: tuple) -> list[Scene]:
    """A beat-locked list: `count` steps, step i = make(i) -> (group, picture, channels), lasting unit[i % len(unit)]
    seconds (tenths only: the firmware's clock). Rotated so step 0 is what plays first (a list starts at its
    second scene). shows/delilah.py locks these to a song, shows/reel.py to a 120 BPM pulse."""
    steps = []
    for i in range(count):
        group, picture, channels = make(i)
        steps.append(Scene(group, picture, unit[i % len(unit)], channels))
    return steps[-1:] + steps[:-1]


def hold(group: str, picture: int, **channels) -> list[Scene]:
    """One look, held until the next cue (no stepping)."""
    return [Scene(group, picture, 25.5, channels)]


def heartbeat() -> list[Scene]:
    """A red heart that beats lub-dub at ~70 bpm."""
    heart = lambda size, s: Scene("arcs", 39, s, {"color": RED, "size": size})
    return [heart(0, 0.12), heart(60, 0.1), heart(10, 0.12), heart(90, 0.5)]


def ripple() -> list[Scene]:
    """Rings bloom outwards from the centre, a new colour each ring."""
    sizes = range(200, -1, -25)
    return [Scene("arcs", 0, 0.1, {"size": s, "color": RAINBOW[i % 8]}) for i, s in enumerate(sizes)]


def warp() -> list[Scene]:
    """An 8-ray starburst rushing towards you, turning a little each step: a hyperspace jump."""
    return [Scene("lines", 39, 0.1, {"size": 200 - 25 * i, "rotate": 64 - 4 * i, "color": OWN}) for i in range(9)]


def tick_tock() -> list[Scene]:
    """A star that ticks round like a clock hand, once a second, with a small kick on each tick."""
    out = []
    for i in range(8):
        angle = 64 - 8 * i
        out += [Scene("lines", 37, 0.1, {"rotate": angle, "size": 10, "color": OWN}),
                Scene("lines", 37, 0.9, {"rotate": angle, "size": 0, "color": OWN})]
    return out


def kaleidoscope() -> list[Scene]:
    """Three flowers taking turns, each at a new angle and colour: a stepping mandala."""
    flowers = (44, 45, 46)
    return [Scene("arcs", flowers[i % 3], 0.2, {"rotate": (i * 13) % 65, "color": RAINBOW[i % 8]})
            for i in range(15)]


def polygon_morph() -> list[Scene]:
    """Triangle, diamond, pentagon, octagon, circle and back: shapes growing extra sides."""
    shapes = [("lines", 26), ("lines", 28), ("lines", 29), ("lines", 30), ("arcs", 0)]
    seq = shapes + shapes[-2:0:-1]
    return [Scene(g, p, 0.3, {"color": RAINBOW[i % 8]}) for i, (g, p) in enumerate(seq)]


def firework() -> list[Scene]:
    """A launch spark, a ring bursting outwards, a starburst, then sparkle and fade: ~2.4 s per shell."""
    out = [Scene("arcs", 30, 0.5, {"color": 208})]                                 # launch spark
    out += [Scene("arcs", 0, 0.1, {"size": s, "color": 144}) for s in (200, 150, 100, 50, 0)]
    out += [Scene("lines", 39, 0.15, {"color": OWN}),
            Scene("arcs", 36, 0.3, {"color": OWN, "flow": 250}),
            Scene("arcs", 36, 0.25, {"color": OWN, "flow": 250, "size": 20}),
            Scene("bright_dots", 18, 0.4, {"color": OWN, "size": 10}),
            Scene("bright_dots", 18, 0.3, {"color": BLUE, "size": 40})]
    return out


def strobe_cuts() -> list[Scene]:
    """Hard cuts between 16 shapes on the eighth note at 120 bpm: a party-peak chase."""
    shapes = [("lines", 37), ("arcs", 0), ("lines", 26), ("arcs", 36), ("lines", 39), ("arcs", 46),
              ("lines", 44), ("arcs", 33), ("lines", 38), ("arcs", 19), ("lines", 45), ("arcs", 44),
              ("lines", 40), ("arcs", 31), ("lines", 33), ("arcs", 37)]
    return [Scene(g, p, 0.25, {"color": RAINBOW[(i * 3) % 8]}) for i, (g, p) in enumerate(shapes)]


def spiral_breath() -> list[Scene]:
    """A spinning spiral that slowly breathes in and out."""
    sizes = [0, 30, 60, 90, 120, 90, 60, 30]
    return [Scene("arcs", 19, 0.4, {"size": s, "rotate": 200}) for s in sizes]


# --- authored one-shots --------------------------------------------------------------

def one_shot(steps: list[Scene], rest: Scene) -> list[Scene]:
    """`steps` once, then `rest` (set its time to how long it should hold, up to 25.5 s) before the loop comes
    round again. A list starts at its SECOND scene, so the rest scene goes in slot 1."""
    return [rest] + steps


WHITE = 0
LINE, VLINE, BARS, Y3, CROSS, X, FAN5, TRIANGLE, OCTAGON, STAR8, STAR12 = 17, 16, 18, 21, 22, 23, 25, 26, 30, 39, 38
RING, SPIRAL, MARKERS = 0, 19, 43   # arcs


# --- haze: planes, tunnels, beams ---------------------------------------------------------

def _turn(picture: int, step_seconds: float, color: int, steps: int = 16, group: str = "lines") -> list[Scene]:
    """A line-symmetric graphic turned through a half turn in `steps` keyframes: it loops seamlessly."""
    return [Scene(group, picture, step_seconds, {"rotate": round(64 * i / steps), "color": color})
            for i in range(steps)]


def lighthouse() -> list[Scene]:
    """One white sheet of light turning slowly through the haze, a full sweep every 8 s."""
    return _turn(LINE, 0.5, WHITE)


def blade() -> list[Scene]:
    """The same sheet as a fast rotor blade (1.6 s a sweep), blue."""
    return _turn(LINE, 0.1, BLUE)


def blade_duel() -> list[Scene]:
    """A cross of two sheets turning, changing colour every quarter turn."""
    return [Scene("lines", CROSS, 0.15, {"rotate": 64 - 4 * i, "color": (VIOLET, BLUE)[i // 4 % 2]})
            for i in range(16)]


def metronome() -> list[Scene]:
    """A vertical sheet rocking left and right about its middle, with a dwell at each end."""
    angles = [0, 4, 8, 12, 14, 12, 8, 4, 0, 60, 56, 52, 50, 52, 56, 60]
    return [Scene("lines", VLINE, 0.25 if a in (14, 50) else 0.12, {"rotate": a, "color": GREEN}) for a in angles]


def tunnel_run() -> list[Scene]:
    """Flying down a tunnel: blue rings rush outwards past you, every fourth one white."""
    return [Scene("arcs", RING, 0.1, {"size": s, "color": WHITE if i % 4 == 3 else BLUE})
            for i, s in enumerate(range(210, -1, -30))]


def tunnel_fall() -> list[Scene]:
    """The reverse: rings collapse into the distance."""
    return [Scene("arcs", RING, 0.1, {"size": s, "color": VIOLET}) for s in range(0, 211, 30)]


def cone_breath() -> list[Scene]:
    """A cone of light breathing slowly (one colour, ~5 s a breath)."""
    sizes = [0, 10, 25, 40, 55, 64, 55, 40, 25, 10]
    return [Scene("arcs", RING, 0.5, {"size": s, "color": BLUE}) for s in sizes]


def octagon_gate() -> list[Scene]:
    """An octagon tunnel that twists as it rushes at you."""
    return [Scene("lines", OCTAGON, 0.1, {"size": 200 - 20 * i, "rotate": 64 - 2 * i, "color": (BLUE, VIOLET)[i % 2]})
            for i in range(11)]


def fan_build() -> list[Scene]:
    """Beams multiply: one, three, five, eight, twelve, then the full star spins."""
    grow = [(VLINE, 0.6), (Y3, 0.6), (FAN5, 0.6), (STAR8, 0.6), (STAR12, 0.6)]
    return [Scene("lines", p, s, {"color": GREEN}) for p, s in grow] + \
           [Scene("lines", STAR8, 4.0, {"color": GREEN, "rotate": 200})]


def finger_beams() -> list[Scene]:
    """A row of finger beams, the colour stepping along a slow chase."""
    return [Scene("lines", BARS, 0.4, {"color": c}) for c in (BLUE, VIOLET, BLUE, WHITE, VIOLET, BLUE, GREEN, WHITE)]


def liquid_sky() -> list[Scene]:
    """A sheet overhead: still, then a slow swell, a heavier swell, and still again."""
    line = lambda seconds, **ch: Scene("lines", LINE, seconds, {"color": BLUE, **ch})
    return [line(5), line(8, wave=135), line(6, wave=160), line(6, wave=135)]


def cross_to_star() -> list[Scene]:
    """A cross opens into a star and closes again while it turns."""
    shapes = [CROSS, STAR8, STAR12, STAR8]
    return [Scene("lines", shapes[i % 4], 0.3, {"rotate": 64 - 4 * i, "color": (VIOLET, WHITE)[i % 2]})
            for i in range(16)]


# --- the ring: the countdown's own shape ---------------------------------------------------

def iris() -> list[Scene]:
    """The ring closes, again and again, faster each time, and stays shut: about 5 s, then a tiny ring
    (never a pinpoint: a parked dot is the one thing a beam show must not do)."""
    ring = lambda size, seconds: Scene("arcs", RING, seconds, {"size": size, "color": WHITE})
    passes = [(0.5, (0, 70, 140, 210)), (0.34, (0, 70, 140, 210)), (0.22, (0, 70, 140, 210)),
              (0.12, (0, 70, 140, 210)), (0.1, (0, 105, 210))]
    return one_shot([ring(size, seconds) for seconds, sizes in passes for size in sizes], ring(205, 8))


def supernova() -> list[Scene]:
    """Midnight's release: a starburst rushes out, then rings bloom outwards in every colour, on a loop."""
    star = [Scene("lines", STAR8, 0.1, {"size": s, "color": OWN}) for s in (140, 70, 0)]
    rings = [Scene("arcs", RING, 0.1, {"size": s, "color": RAINBOW[i % 8]}) for i, s in enumerate(range(200, -1, -25))]
    return star + rings


def seconds_ring() -> list[Scene]:
    """Twelve markers that tick round one place a second, with a small kick on each tick: a clock with no hands."""
    out = []
    for i in range(6):
        angle = round(64 - 64 * i / 6)
        out += [Scene("arcs", MARKERS, 0.1, {"rotate": angle, "size": 12}), Scene("arcs", MARKERS, 0.9, {"rotate": angle})]
    return out


def ring_notch(closed: int) -> list[Scene]:
    """The hour sting: the ring pulses twice, then settles `closed` (0-200) of the way shut."""
    ring = lambda size, seconds: Scene("arcs", RING, seconds, {"size": size, "color": WHITE})
    return one_shot([ring(0, 0.6), ring(closed + 30, 0.15), ring(0, 0.5), ring(closed + 30, 0.15), ring(0, 0.5)]
                    + [ring(round(closed * i / 6), 0.25) for i in range(1, 7)], ring(closed, 20))


# --- fireworks (after midnight only) ---------------------------------------------------------

def shell(color: int, sparkle: int = OWN) -> list[Scene]:
    """One shell: a spark climbs, a ring bursts outwards, a star hangs and sparkles out (2.3 s)."""
    return [Scene("arcs", 30, 0.45, {"color": color}),
            *[Scene("arcs", RING, 0.1, {"size": s, "color": color}) for s in (200, 140, 80, 20)],
            Scene("lines", STAR8, 0.15, {"color": sparkle}),
            Scene("arcs", 36, 0.35, {"color": color}),
            Scene("arcs", 36, 0.3, {"color": color, "size": 25}),
            Scene("bright_dots", 18, 0.35, {"color": color, "size": 12})]


def volley_gold() -> list[Scene]:
    """Two shells, one after the other: white-gold then red."""
    return shell(144) + shell(RED)


def volley_cool() -> list[Scene]:
    """Two shells: blue, then violet."""
    return shell(BLUE, WHITE) + shell(VIOLET, WHITE)


def crackle() -> list[Scene]:
    """The white finish: starbursts of three sizes popping in turn."""
    pops = [(STAR12, 120), (STAR8, 40), (STAR12, 0), (STAR8, 150), (STAR12, 60), (STAR8, 0), (STAR12, 100), (STAR8, 20)]
    return [Scene("lines", p, 0.2, {"size": s, "color": WHITE, "rotate": (i * 9) % 65}) for i, (p, s) in enumerate(pops)]


# --- geometry ------------------------------------------------------------------------------

def galaxy() -> list[Scene]:
    """A spiral that draws itself, spins up, shrinks away and returns."""
    return [Scene("arcs", SPIRAL, 6, {"draw": 150, "rotate": 140, "color": VIOLET}),
            Scene("arcs", SPIRAL, 4, {"rotate": 190, "color": VIOLET}),
            Scene("arcs", SPIRAL, 3, {"rotate": 240, "color": WHITE}),
            *[Scene("arcs", SPIRAL, 0.15, {"rotate": 240, "size": s, "color": WHITE}) for s in (40, 80, 120, 160, 200)],
            *[Scene("arcs", SPIRAL, 0.15, {"rotate": 240, "size": s, "color": VIOLET}) for s in (160, 120, 80, 40)]]


def star_morph() -> list[Scene]:
    """Four, five, seven and twelve-point stars taking turns, each a notch round from the last."""
    stars = [33, 34, 37, 38, 37, 34]
    return [Scene("lines", stars[i % 6], 0.35, {"rotate": 64 - (i * 5) % 65, "color": RAINBOW[(i // 2) % 8]})
            for i in range(12)]


def flower_clock() -> list[Scene]:
    """Petals opening: a ring becomes a wavy ring, a flower, a full bloom, and closes again."""
    seq = [(RING, 0.5), (37, 0.4), (45, 0.4), (44, 0.4), (46, 1.2), (44, 0.4), (45, 0.4), (37, 0.4)]
    return [Scene("arcs", p, s, {"color": OWN, "rotate": 64 - 3 * i}) for i, (p, s) in enumerate(seq)]


def pulse_grid() -> list[Scene]:
    """Four circles, six, eight: dots of light multiplying, then a hard reset."""
    seq = [(3, 0.4), (9, 0.4), (6, 0.4), (7, 0.4), (35, 0.6), (38, 0.4)]
    return [Scene("arcs", p, s, {"color": (BLUE, WHITE)[i % 2]}) for i, (p, s) in enumerate(seq)]


def square_dance() -> list[Scene]:
    """A square turning in quarter-beats while it steps down and up in size."""
    sizes = [0, 20, 40, 60, 40, 20]
    return [Scene("lines", 28, 0.2, {"rotate": 64 - (i * 4) % 65, "size": sizes[i % 6], "color": (GREEN, BLUE)[i // 6 % 2]})
            for i in range(18)]


# --- safari: the animated creatures, moving -----------------------------------------------------

def stampede() -> list[Scene]:
    """The herd runs past: horse, kangaroo and ram, each galloping across the wall, faster as it goes."""
    herd = [(7, 4.0), (33, 3.5), (40, 3.5), (7, 3.0), (33, 3.0), (7, 2.5)]
    return [Scene("animation_a", p, s, {"hmove": 215}) for p, s in herd]


def flock() -> list[Scene]:
    """Birds overhead: a parrot crosses, a dove, the eagle turns, the raptor swoops, bats scatter."""
    return [Scene("animation_a", 10, 6, {"hmove": 165}),
            Scene("animation_a", 37, 5, {"hmove": 170}),
            Scene("animation_a", 6, 5, {"vflip": 140}),
            Scene("animation_a", 20, 6, {"hmove": 150}),
            Scene("animation_a", 38, 5, {"hmove": 190})]


def night_hunt() -> list[Scene]:
    """After dark: bats, a lizard on the wall, the snake, then the big cat steps out and the lightning cracks."""
    return [Scene("animation_a", 38, 5, {"color": VIOLET, "hmove": 150}),
            Scene("animation_a", 22, 5, {"color": GREEN}),
            Scene("animation_a", 41, 5, {"color": GREEN, "wave": 135}),
            Scene("animation_a", 34, 7, {"color": WHITE}),
            Scene("animation_a", 15, 1.2, {"color": WHITE})]


def waterhole() -> list[Scene]:
    """Dawn at the water: flamingo, the grazer, a fish leaping, ripples spreading."""
    ripples = [Scene("arcs", RING, 0.25, {"size": s, "color": BLUE}) for s in (200, 150, 100, 50, 0)]
    return [Scene("animation_a", 3, 6), Scene("animation_b", 9, 6), Scene("animation_a", 21, 4), *ripples, *ripples]


def dust_devil() -> list[Scene]:
    """A whirlwind wandering across the plain."""
    return [Scene("arcs", 41, 8, {"rotate": 220, "hmove": 140, "color": WHITE}),
            Scene("arcs", 41, 6, {"rotate": 250, "hmove": 170, "color": WHITE, "wave": 135})]


def serpent() -> list[Scene]:
    """A sine wave that slithers: it drifts sideways and its body ripples."""
    return [Scene("arcs", 26, 8, {"color": GREEN, "hmove": 150, "wave": 140}),
            Scene("arcs", 26, 6, {"color": GREEN, "hmove": 190, "wave": 170})]



SEQUENCES = {
    "heartbeat": (heartbeat, 2, {"calm", "party"}, "red heart beating lub-dub"),
    "ripple": (ripple, 3, {"geometry", "haze", "calm"}, "rainbow rings blooming outwards"),
    "warp": (warp, 5, {"peak", "geometry", "haze"}, "starburst rushing at you (hyperspace)"),
    "tick_tock": (tick_tock, 2, {"time", "festive"}, "star ticking round like a clock hand"),
    "kaleidoscope": (kaleidoscope, 3, {"geometry", "party"}, "flowers stepping round as a mandala"),
    "polygon_morph": (polygon_morph, 3, {"geometry"}, "shapes growing extra sides"),
    "firework": (firework, 4, {"festive", "peak"}, "launch, burst, sparkle, fade"),
    "strobe_cuts": (strobe_cuts, 5, {"peak", "party"}, "16 shapes cut on the beat"),
    "spiral_breath": (spiral_breath, 2, {"calm", "geometry", "haze"}, "spinning spiral breathing in and out"),
    # haze
    "lighthouse": (lighthouse, 1, {"calm", "haze", "beam"}, "one white sheet turning slowly"),
    "blade": (blade, 4, {"haze", "beam", "peak"}, "a blue sheet spinning like a rotor"),
    "blade_duel": (blade_duel, 4, {"haze", "beam", "geometry"}, "a cross of two sheets turning"),
    "metronome": (metronome, 2, {"haze", "beam", "time"}, "a sheet rocking left and right"),
    "tunnel_run": (tunnel_run, 5, {"haze", "beam", "peak"}, "rings rushing past (tunnel flight)"),
    "tunnel_fall": (tunnel_fall, 4, {"haze", "beam"}, "rings collapsing into the distance"),
    "cone_breath": (cone_breath, 1, {"calm", "haze", "beam"}, "a cone of light breathing"),
    "octagon_gate": (octagon_gate, 5, {"haze", "geometry", "peak"}, "twisting polygon tunnel"),
    "fan_build": (fan_build, 3, {"haze", "beam"}, "beams multiply into a spinning star"),
    "finger_beams": (finger_beams, 3, {"haze", "beam"}, "row of finger beams, colour chase"),
    "liquid_sky": (liquid_sky, 1, {"calm", "haze", "beam"}, "a sheet overhead swelling like water"),
    "cross_to_star": (cross_to_star, 3, {"haze", "geometry"}, "cross opening into a star as it turns"),
    # the ring (the countdown uses these; kept out of the fill)
    "iris": (iris, 4, {"reserved"}, "ring closing faster and faster"),
    "supernova": (supernova, 5, {"reserved", "festive"}, "starburst then rings blooming"),
    "seconds_ring": (seconds_ring, 2, {"time", "geometry"}, "twelve markers ticking round"),
    # fireworks
    "volley_gold": (volley_gold, 4, {"festive", "reserved"}, "two shells, gold then red"),
    "volley_cool": (volley_cool, 4, {"festive", "reserved"}, "two shells, blue then violet"),
    "crackle": (crackle, 5, {"festive", "reserved"}, "white starbursts popping"),
    # geometry
    "galaxy": (galaxy, 2, {"calm", "geometry", "haze"}, "spiral draws itself, spins up, shrinks away"),
    "star_morph": (star_morph, 3, {"geometry", "party"}, "stars taking turns"),
    "flower_clock": (flower_clock, 2, {"calm", "geometry"}, "petals opening and closing"),
    "pulse_grid": (pulse_grid, 3, {"geometry", "haze"}, "dots of light multiplying"),
    "square_dance": (square_dance, 4, {"geometry", "haze", "party"}, "a square turning in quarter-beats"),
    # safari
    "stampede": (stampede, 4, {"safari", "animal"}, "the herd gallops past"),
    "flock": (flock, 2, {"safari", "animal", "calm"}, "birds wheeling overhead"),
    "night_hunt": (night_hunt, 3, {"safari", "animal"}, "bats, lizard, snake, the big cat, lightning"),
    "waterhole": (waterhole, 2, {"safari", "animal", "calm"}, "flamingo, grazer, leaping fish, ripples"),
    "dust_devil": (dust_devil, 2, {"safari", "haze", "calm"}, "a whirlwind wandering the plain"),
    "serpent": (serpent, 2, {"safari", "calm"}, "a sine wave that slithers"),
}


def scenes(name: str) -> list[Scene]:
    out = SEQUENCES[name][0]()
    if not 1 <= len(out) <= MAX_SCENES:
        raise ValueError(f"{name}: {len(out)} scenes (1-{MAX_SCENES})")
    return out


def loop_seconds(name: str) -> float:
    return sum(s.seconds for s in scenes(name))
