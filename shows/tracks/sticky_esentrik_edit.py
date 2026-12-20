"""Sticky, Drake / esentrik edit, local 178.332 s edition.

140 BPM is the four-count grid; 70 gives the competing kick pulse.
The clear first low strike is at 13.764 s. Later clipped fills make
three near-identical returns at 53.621, 94.761 and 135.906 s. The
drums release just after the next fill at 149.646 s. Isolated vocal
attack times give the title and original typography their landings.

Two crossing hinges pull apart and snap back. Neon green and white
start as a narrow adhesive seam, then flip on the first exposed kick.
The long drum run alternates stretched diagonals and panel closures.
Violet and gold enter at the three fill patterns and then the longest
stretch gets the sole prism. For eight bars the panels disappear and
only their motion survives as lime aerial fans. The seam folds inward
in white before the artist credits.
"""

from __future__ import annotations

from lightelf import show

from .. import brand, icons, motion
from ..motion import BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE

TITLE = "sticky (esentrik edit)"
ARTIST = "esentrik, Drake"
AUDIO = "music/sticky-esentrik-edit.mp3"
DURATION = 178.332
BPM, BAR0 = 139.995, .475
PEAK = 79
CREDITS = ["DRAKE", "ESENTRIK"]
CREDITS_BAR = 101

IMPACTS = (
    (8, 13.764, "The first seam snaps", motion.X, (GREEN, WHITE)),
    (79, 135.906, "Prism on the last clipped fill", motion.SHARDS, (WHITE, MAGENTA)),
)
NATIVE = (
    (26, "prog:animation_b:11", 3, "green"),
    (63, "prog:animation_a:15", 2, "white"),
)
PHRASES = (
    (0, 8, "Thin lime seam", (GREEN, WHITE), (motion.ladder, motion.scissor, motion.sweep, motion.cross_click), "twist"),
    (8, 20, "Green hinges under tension", (GREEN, WHITE), (motion.scissor, motion.gate_rush, motion.lattice, motion.weave), "flip"),
    (20, 31, "Lime panels turn on the beat", (GREEN, GOLD), (motion.rails, motion.ladder, motion.pinwheel, motion.curtain), "twist"),
    (31, 44, "Violet snap and stretch", (VIOLET, GREEN), (motion.cross_click, motion.iris, motion.scissor, motion.star_chase), "flip"),
    (44, 55, "Panels buckle in gold", (GOLD, WHITE), (motion.weave, motion.sweep, motion.gate_rush, motion.lattice), "pump"),
    (55, 68, "Indigo hinge opens opposite", (BLUE, VIOLET), (motion.rails, motion.tunnel, motion.ladder, motion.pinwheel), "twist"),
    (68, 79, "Violet sticky strips", (MAGENTA, VIOLET), (motion.curtain, motion.scissor, motion.star_strobe, motion.weave), "flip"),
    (79, 88, "Prism snaps back to lime", (GREEN, CYAN), (motion.lattice, motion.gate_rush, motion.star_chase, motion.ladder), "twist"),
    (88, 96, "Floating lime strips in haze", (GREEN, CYAN), (motion.sweep, motion.fan_scan, motion.rails, motion.curtain), "pump"),
    (96, 101, "The adhesive seam closes", (GREEN, WHITE), (motion.scissor, motion.ladder, motion.weave, motion.fan_scan), "twist"),
)
LOGOS = {
    6: ("knot_gradient", "A-Knot dyed across the seam", brand.knot_gradient("jungle"), {11: 118}),
    22: ("knot_hexagon", "A-Knot folded into a lime panel", brand.knot_framed(6, "white", "green"), {8: 188, 11: 93}),
    47: ("knot_echo", "A-Knot pulls into a tacky second print", brand.knot_echo("yellow", "white"), {11: 117}),
    71: ("knot_pair", "Opposed A-Knots slide on the seam", brand.knot_pair(("purple", "green")), {9: 167}),
    97: ("knot_viewfinder", "A-Knot between the last four corners", brand.knot_viewfinder("white", "green"), {11: 96}),
}
MOTIFS = {
    2: ("unravel", "First strips peel apart", 0, ("green", "white"), 282, {11: 116}),
    15: ("unravel", "Two longer strips under tension", 2, ("green", "white"), 290, {8: 162, 11: 90}),
    32: ("bolt", "Fill answers with a violet snap", 1, ("purple", "green"), 285, {8: 188, 11: 80}),
    56: ("unravel", "Indigo seam opens into a loop", 3, ("blue", "purple"), 290, {8: 200, 11: 103}),
    81: ("bolt", "Lime hinge closes after the prism", 0, ("green", "cyan"), 286, {6: 169, 11: 86}),
}
LANDINGS = (
    (0, .819, "Title stamps on the first voice attack", "STICKY", "Futural", "lime", 159, {11: 67}),
    (4, 7.676, "Seam tightens on the returned attack", "GRIP", "Roman Duplex", "green", 161, {11: 103}),
    (31, 53.621, "Short rebound reads inside the first fill", "STICKY", "Roman Duplex", "royal", 148, {11: 62}),
    (55, 94.761, "Clipped fill hits a clean white stamp", "SNAP", "Futural", "white", 185, {11: 70}),
    (100, 172.254, "Quiet title answers the opening", "STICKY", "Futural", "mint", 143, {11: 65}),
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
    lifts = {n - 1: colors for n, _, _, _, colors in IMPACTS}

    for start, stop, label, colors, patterns, texture in PHRASES:
        for n in range(start, stop):
            if n in native_holds or n in text_holds:
                continue
            if n in impacts:
                s.impact(n, *impacts[n])
            elif n in lifts:
                s.riser(n - .25, "Last bar contracts into the pickup", lambda i: motion.spec(
                    (motion.CROSS, motion.VEE, motion.LINE)[min(i, 2)],
                    color=lifts[n][i % 2], rotate=64 - 3 * i, hmove=188), beats=2.25)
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
