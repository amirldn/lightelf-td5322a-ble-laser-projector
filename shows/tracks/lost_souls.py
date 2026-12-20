"""Lost Souls, esentrik, local 152.046 s edition.

The drum subdivisions lock at 180 BPM, with the heavy kick register
and harmonic phrase at 90. The first and final strong transients are
10.716 and 122.717 s, 47 ms ahead of the cached markers. The middle
fills at 41.424 and 116.094 s keep their own displaced answers.

A solitary orbit becomes a search formation. Moon-white and violet
start as a small compass. The first full kick widens into a prism
search ring. Blue turning bodies circle through the clipped fills,
then open to eight bars of sheets and fans when the high end softens.
The second exposed voice has an answering title before the ring
returns in white and blue. A single compass point and artist credit
finish the search. The lettering moves gently against the fast beams.
"""

from __future__ import annotations

from lightelf import show

from .. import brand, icons, motion
from ..motion import BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE

TITLE = "lost souls"
ARTIST = "esentrik"
AUDIO = "music/lost-souls.mp3"
DURATION = 152.046
BPM, BAR0 = 180.0, .05
PEAK = 8
CREDITS = ["ESENTRIK"]
CREDITS_BAR = 110

IMPACTS = (
    (8, 10.716, "First orbit breaks into light", motion.STAR12, (WHITE, CYAN)),
    (92, 122.717, "Second orbit opens white", motion.STAR8, (WHITE, BLUE)),
)
NATIVE = (
    (18, "prog:animation_a:37", 3, "white"),
    (46, "prog:animation_b:13", 3, "blue"),
)
PHRASES = (
    (0, 8, "A compass in moonlight", (VIOLET, WHITE), (motion.iris, motion.fan_scan, motion.orbit, motion.ladder), "twist"),
    (8, 16, "First orbit passes the skylight", (CYAN, VIOLET), (motion.iris, motion.star_chase, motion.gate_rush, motion.lattice), "twist"),
    (16, 24, "Blue search crosses a white trail", (BLUE, WHITE), (motion.tunnel, motion.pinwheel, motion.lattice, motion.fan_scan), "flip"),
    (24, 31, "Violet course correction", (VIOLET, BLUE), (motion.orbit, motion.iris, motion.cross_click, motion.sweep), "twist"),
    (31, 39, "Searchlight restarts", (WHITE, VIOLET), (motion.iris, motion.star_strobe, motion.fan_scan, motion.star_chase), "pump"),
    (39, 56, "Overhead orbit", (CYAN, BLUE), (motion.tunnel, motion.lattice, motion.iris, motion.pinwheel), "twist"),
    (56, 72, "The search covers both sides", (VIOLET, CYAN), (motion.gate_rush, motion.weave, motion.orbit, motion.cross_click), "flip"),
    (72, 80, "Sparse fan sweep in haze", (BLUE, WHITE), (motion.sweep, motion.curtain, motion.fan_scan, motion.rails), "pump"),
    (80, 88, "Mirrored orbit returns", (CYAN, WHITE), (motion.ladder, motion.tunnel, motion.lattice, motion.iris), "twist"),
    (88, 92, "Voice alone inside the ring", (BLUE, WHITE), (motion.rails, motion.iris, motion.sweep), "pump"),
    (92, 100, "Second orbit in white and blue", (WHITE, BLUE), (motion.star_strobe, motion.iris, motion.tunnel, motion.cross_click), "flip"),
    (100, 108, "Orbit climbs out of sight", (VIOLET, WHITE), (motion.pinwheel, motion.star_chase, motion.gate_rush, motion.lattice), "twist"),
    (108, 110, "The compass stops searching", (VIOLET, WHITE), (motion.rails, motion.scissor), "pump"),
)
LOGOS = {
    13: ("knot_target", "A-Knot sighted through blue rings", brand.knot_target("white", ("blue", "cyan")), {8: 183, 11: 92}),
    27: ("knot_pair", "A-Knot in two opposing orbits", brand.knot_pair(("purple", "blue")), {9: 152}),
    51: ("knot_halo", "A-Knot behind the orbital rays", brand.knot_halo("white", "cyan", 9), {6: 164}),
    82: ("knot_hexagon", "A-Knot comes into the search grid", brand.knot_framed(6, "white", "cyan"), {8: 183, 11: 85}),
    97: ("knot_echo", "A-Knot's last orbital echo", brand.knot_echo("blue", "white"), {11: 121}),
}
MOTIFS = {
    3: ("compass", "One compass point sweeps outward", 0, ("purple", "white"), 270, {11: 100}),
    23: ("birds", "White search figure leaves a double trail", 1, ("white", "blue"), 278, {8: 170, 11: 71}),
    42: ("compass", "Compass swings toward the second plane", 1, ("cyan", "blue"), 286, {8: 189, 11: 105}),
    67: ("birds", "Echoes cross in opposite colours", 2, ("purple", "cyan"), 287, {9: 154, 11: 87}),
    109: ("compass", "The compass has one point again", 2, ("white", "purple"), 248, {11: 91}),
}
LANDINGS = (
    (6, 8.014, "Exposed opening title attack", "LOST", "Roman Duplex", "white", 165, {11: 60}),
    (31, 41.424, "Second word on the displaced fill", "SOULS", "Futural", "aqua", 159, {11: 75}),
    (87, 116.094, "White same-beat answer on the clipped fill", "LOST", "Futural", "white", 176, {11: 89}),
    (90, 120.767, "Bare closing voice releases the title", "SOULS", "Roman Duplex", "frost", 146, {11: 64}),
)

G = motion.Grid(BPM)
BAR = 4 * G.beat
DROPS = tuple(n for n, *_ in IMPACTS)
BUILTINS = tuple((n, n + bars) for n, _, bars, _ in NATIVE)
SECTIONS = tuple((start, label) for start, _, label, _, _, _ in PHRASES) + ((CREDITS_BAR, "Credits"),)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * G.beat


def where(seconds: float) -> str:
    return next((label for n, label in reversed(SECTIONS) if bar(n) <= seconds), SECTIONS[0][1])


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    return "\n".join(f"{at:07.3f}  {label}" for _, at, label, *_ in LANDINGS)


class Score(motion.Score):
    def __init__(self) -> None:
        super().__init__(G, bar)
        self.missed: list[str] = []

    def picture(self, at, label, points, channels, **tags):
        room = self.room(at - .06)
        if room < 30:
            self.missed.append(label)
            return
        points = motion.hard_fit(points, room) if len(points) > room else points
        self._add(show.frame(at, label, points, channels), **tags)

    def phrase_bar(self, n, label, colors, pattern, variation, texture):
        specs = pattern(*colors, variation)
        if texture:
            specs = motion.busy(specs, texture)
        if len(specs) > 14:
            specs = specs[:14]
        cue = self.fill(n, f"{label} · {pattern.__name__.replace('_', ' ')}", specs)
        if cue is None:
            self.missed.append(f"{n} {label}")
        else:
            cue.look = f"beam:{pattern.__name__}"

    def impact(self, n, at, label, graphic, colors):
        self.dark(at - .99, "Dark before " + label)
        # Program mode opens on this single moving graphic. The denser list follows on the beat.
        scenes = G.hold(motion.spec(graphic, color=colors[0], rotate=226, zoom=189))
        self._add(show.program(at, label, scenes), scenes=scenes, bass_hit=n)
        if n == PEAK:
            specs = motion.burst(motion.RAINBOW, n % 8 + 1)[::2][:6]
            specs = [(group, picture, {**channels, "color": motion.RAINBOW[i]})
                     for i, (group, picture, channels) in enumerate(specs)]
            cue = self.beams(n, "Prism opens on the second half", specs, beats=2, beat=2)
            cue.rainbow = True


def score(lyrics: str | None = None) -> Score:
    s = Score()
    text_hits = {n: entry for n, *entry in LANDINGS}
    impacts = {n: entry for n, *entry in IMPACTS}
    text_holds = {n + 1 for n, at, *_ in LANDINGS if bar(n + 1) - at < 1.15}
    native_starts = {n: entry for n, *entry in NATIVE}
    native_holds = {n for start, stop in BUILTINS for n in range(start + 1, stop)}
    lifts = {7: (6.875, (VIOLET, WHITE)), 89: (89, (BLUE, WHITE))}

    for start, stop, label, colors, patterns, texture in PHRASES:
        for n in range(start, stop):
            if n in native_holds or n in text_holds:
                continue
            if n in impacts:
                s.impact(n, *impacts[n])
            elif n in lifts:
                lift_bar, ink = lifts[n]
                s.riser(lift_bar, "Last bar contracts into the pickup", lambda i: motion.spec(
                    (motion.CROSS, motion.VEE, motion.LINE)[min(i, 2)],
                    color=ink[i % 2], rotate=64 - 3 * i, hmove=188), beats=2.25)
            elif n in native_starts:
                look_id, bars, color = native_starts[n]
                s.look(n, look_id, beats=bars * 4, colors=(color,))
            elif n in LOGOS:
                look_id, name, points, channels = LOGOS[n]
                s.picture(bar(n), name, points, channels, look=f"logo:{look_id}")
            elif n in MOTIFS:
                icon, name, step, ink, size, channels = MOTIFS[n]
                s.picture(bar(n), name, icons.icon(icon, step, ink, size=size), channels, look=f"icon:{icon}")
            elif n in text_hits:
                at, name, message, font, scheme, height, channels = text_hits[n]
                points = motion.lettering(message, font, scheme, height=height, width=308, budget=88)
                s.picture(at, name, points, channels, sample=at, text=message)
            else:
                offset = n - start
                s.phrase_bar(n, label, colors, patterns[offset % len(patterns)], offset % 4, texture)
    points = motion.stacked(CREDITS, "Futural", "white", budget=140)
    s.picture(bar(CREDITS_BAR), "Artist credits", points, {11: 34}, text=ARTIST)
    s.dark(DURATION - .20, "End dark")
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    return show.build(show.chain(score(lyrics).cues))
