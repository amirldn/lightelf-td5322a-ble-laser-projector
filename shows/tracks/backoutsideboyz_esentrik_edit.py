"""BackOutsideBoyz, Drake / esentrik edit, local 189.342 s edition.

The kicks fit 142 BPM on the fast grid and 71 on the strong half-time
pulse. The bass sections enter with a recognisable vocal/top-end pickup.
The first full kick follows those cached markers by two beats: 13.572,
47.375, 67.657, 99.770, 121.742 and 140.330 s. Set bar zero to 0.052 s
so the phrase cuts line up with the kick. The title hits exposed attacks
at 3.855, 10.612 and 95.121 s.

A red navigation pin opens into white road markings. The first bass pass
runs on red/white lane reflectors, switching to amber at the middle turn.
Two cyan hazard signs announce the clipped, interrupted bass figures.
One prismatic crossing marks the fourth full kick. Later turns reduce
to headlights and gold verge lights. The late drum fade leaves eight
bars of headlight sweeps in haze before the last exit sign and credits.
"""

from __future__ import annotations

from lightelf import show

from .. import brand, icons, motion
from ..motion import BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE

TITLE = "backoutsideboyz (esentrik edit)"
ARTIST = "esentrik², Drake"
AUDIO = "music/backoutsideboyz-esentrik-edit.mp3"
DURATION = 189.342
BPM, BAR0 = 142.001, .052
PEAK = 59
CREDITS = ["DRAKE", "ESENTRIK"]
CREDITS_BAR = 109

IMPACTS = (
    (8, 13.572, "First road opens", motion.X, (RED, WHITE)),
    (28, 47.375, "Amber intersection", motion.BARS, (GOLD, WHITE)),
    (40, 67.657, "Blue side street", motion.VEE, (CYAN, BLUE)),
    (59, 99.770, "Prism intersection", motion.SHARDS, (WHITE, MAGENTA)),
    (72, 121.742, "White flyover", motion.STAR8, (WHITE, CYAN)),
    (83, 140.330, "Final amber lane", motion.RAILS, (GOLD, VIOLET)),
)
NATIVE = (
    (17, "prog:animation_b:1", 2, "red"),
    (76, "prog:animation_a:23", 3, "white"),
)
PHRASES = (
    (0, 8, "Streetlights wake", (RED, WHITE), (motion.rails, motion.ladder, motion.sweep, motion.scissor), "pump"),
    (8, 20, "White reflectors on red lanes", (RED, WHITE), (motion.lattice, motion.ladder, motion.weave, motion.cross_click), "twist"),
    (20, 28, "Signal flicker", (GOLD, RED), (motion.rails, motion.curtain, motion.scissor, motion.sweep), "flip"),
    (28, 38, "Amber on the crossing", (GOLD, WHITE), (motion.pinwheel, motion.gate_rush, motion.lattice, motion.rails), "twist"),
    (38, 40, "Traffic stops at blue", (BLUE, WHITE), (motion.weave, motion.scissor), "flip"),
    (40, 55, "Blue side streets", (CYAN, BLUE), (motion.cross_click, motion.ladder, motion.tunnel, motion.lattice), "flip"),
    (55, 59, "All lanes held", (BLUE, WHITE), (motion.curtain, motion.scissor), "pump"),
    (59, 70, "Prism across the junction", (MAGENTA, CYAN), (motion.star_strobe, motion.gate_rush, motion.rails, motion.scissor), "twist"),
    (70, 72, "Clip the centre lane", (WHITE, CYAN), (motion.sweep, motion.ladder), "flip"),
    (72, 81, "White flyover", (WHITE, CYAN), (motion.tunnel, motion.star_chase, motion.pinwheel, motion.ladder), "twist"),
    (81, 83, "Last traffic light", (GOLD, WHITE), (motion.weave, motion.rails), "flip"),
    (83, 96, "Gold through the last turn", (GOLD, VIOLET), (motion.gate_rush, motion.rails, motion.lattice, motion.cross_click), "flip"),
    (96, 104, "Headlights through haze", (GOLD, WHITE), (motion.sweep, motion.fan_scan, motion.curtain, motion.rails), "pump"),
    (104, 109, "Parked under one lamp", (WHITE, RED), (motion.scissor, motion.rails, motion.ladder, motion.sweep), "twist"),
)
LOGOS = {
    12: ("knot_viewfinder", "A-Knot bracketed by red lanes", brand.knot_viewfinder("white", "red"), {11: 105}),
    24: ("knot_target", "A-Knot in a signal lens", brand.knot_target("white", ("yellow", "red")), {8: 188, 11: 71}),
    49: ("knot_diamond", "A-Knot on a blue hazard sign", brand.knot_framed(4, "white", "cyan"), {8: 170, 11: 107}),
    64: ("knot_pair", "Two passing A-Knots on the flyover", brand.knot_pair(("cyan", "purple")), {9: 164}),
    93: ("knot_echo", "A-Knot caught in the rear-view mirror", brand.knot_echo("yellow", "white"), {11: 100}),
}
MOTIFS = {
    4: ("pin", "Red navigation pin in first light", 0, ("red", "white"), 278, {11: 112}),
    22: ("bolt", "Amber hazard flashes", 0, ("yellow", "red"), 268, {8: 185, 11: 72}),
    48: ("pin", "Blue pin viewed from the side", 1, ("cyan", "blue"), 280, {8: 175, 11: 86}),
    62: ("pin", "Pin stretches to the next crossing", 0, ("purple", "cyan"), 290, {8: 188, 11: 120}),
    105: ("arrow", "Exit turns away", 0, ("white", "red"), 256, {11: 94}),
}
LANDINGS = (
    (2, 3.855, "Title entrance on the first exposed pickup", "BACK", "Futural", "alarm", 174, {11: 77}),
    (6, 10.612, "Title's answer before the first kick", "OUTSIDE", "Roman Duplex", "white", 142, {11: 60}),
    (21, 36.037, "Amber wordmark on the exposed next sample", "BOYZ", "Futural", "gold", 171, {11: 86}),
    (56, 95.121, "Title across the blue pickup", "OUTSIDE", "Futural", "aqua", 150, {11: 64}),
    (107, 180.965, "Last sample closes the title", "BOYZ", "Roman Duplex", "champagne", 156, {11: 52}),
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
        if n == PEAK + 1:
            specs = specs[:12]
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
                s.riser(n - (.09375 if n == 7 else .125), "Last bar contracts into the pickup", lambda i: motion.spec(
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
