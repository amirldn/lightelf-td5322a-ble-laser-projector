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
}


def scenes(name: str) -> list[Scene]:
    out = SEQUENCES[name][0]()
    if not 1 <= len(out) <= MAX_SCENES:
        raise ValueError(f"{name}: {len(out)} scenes (1-{MAX_SCENES})")
    return out


def loop_seconds(name: str) -> float:
    return sum(s.seconds for s in scenes(name))
