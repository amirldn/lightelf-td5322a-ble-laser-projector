"""Too Much, Sampha, Lewp & Jamezy bootleg, local 317.704 s edition.

The edit clocks exactly 175 BPM, with its compound phrase heard at 87.5.
Six kick returns identify the half-beat correction to the cached grid.
The cuts at 30.250 and 74.136 s recur 153.600 s later. At 123.530 and
277.130 s the same kick opens another phrase 23 ms after the corrected grid.

A piano string becomes a struck wire. Red and soft gold wires cross in
the early piano, then the keyboard opens to white/gold drum and bass.
The first exposed vocal gets clean Roman titles. Lower keys answer in
blue after the first drum phrase. An overhead eight-bar stretch of
separated wires leads into the second drop. The second half mirrors the
edit's duplicated song structure, with violet and cyan answering the
original warm colours and a single prism on the strongest return. The
last break folds the wire back into white lines before two credit rows.
"""

from __future__ import annotations

from lightelf import show

from .. import brand, icons, motion
from ..motion import BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE

TITLE = "Too Much (Lewp & Jamezy Bootleg)"
ARTIST = "Sampha, Lewp & Jamezy"
AUDIO = "music/too-much-bootleg.mp3"
DURATION = 317.704
BPM, BAR0 = 175.0, 1.450
PEAK = 165
CREDITS = ["SAMPHA", "LEWP & JAMEZY"]
CREDITS_BAR = 228

IMPACTS = (
    (21, 30.250, "First full kick", motion.X, (GOLD, WHITE)),
    (53, 74.136, "White wire snaps taut", motion.SHARDS, (WHITE, GOLD)),
    (89, 123.530, "Bass clears the mute", motion.FAN5, (CYAN, BLUE)),
    (133, 183.850, "First kick returns violet", motion.X, (VIOLET, WHITE)),
    (165, 227.736, "Full spectrum return", motion.SHARDS, (WHITE, MAGENTA)),
    (201, 277.130, "Final wire strike", motion.FAN5, (CYAN, WHITE)),
)
NATIVE = (
    (9, "prog:animation_a:26", 3, "white"),
    (103, "prog:animation_b:1", 3, "blue"),
)
PHRASES = (
    (0, 4, "Bare piano strings", (RED, WHITE), (motion.weave, motion.rails, motion.scissor), "pump"),
    (4, 13, "Damper held down", (GOLD, RED), (motion.curtain, motion.fan_scan, motion.ladder), "twist"),
    (13, 21, "First voice and answer", (WHITE, GOLD), (motion.scissor, motion.ladder, motion.sweep, motion.weave), "pump"),
    (21, 36, "Gold hammer run", (GOLD, WHITE), (motion.star_chase, motion.lattice, motion.weave, motion.pinwheel), "twist"),
    (36, 44, "Unstruck wires in haze", (BLUE, WHITE), (motion.rails, motion.sweep, motion.curtain, motion.fan_scan), "pump"),
    (44, 53, "Voice rebuilds the chord", (CYAN, WHITE), (motion.scissor, motion.rails, motion.gate_rush, motion.lattice), "flip"),
    (53, 68, "White keys at full weight", (WHITE, GOLD), (motion.star_strobe, motion.ladder, motion.gate_rush, motion.iris), "twist"),
    (68, 85, "White and red cross rhythm", (RED, WHITE), (motion.lattice, motion.pinwheel, motion.cross_click, motion.weave), "flip"),
    (85, 89, "Muted strings", (BLUE, CYAN), (motion.sweep, motion.curtain, motion.rails), "pump"),
    (89, 103, "Cyan chord rush", (CYAN, BLUE), (motion.gate_rush, motion.weave, motion.lattice, motion.tunnel), "flip"),
    (103, 117, "Blue keywork", (BLUE, WHITE), (motion.ladder, motion.star_chase, motion.iris, motion.cross_click), "twist"),
    (117, 125, "Piano reenters in violet", (VIOLET, WHITE), (motion.rails, motion.weave, motion.fan_scan), "pump"),
    (125, 133, "Voice reflected", (VIOLET, CYAN), (motion.iris, motion.curtain, motion.scissor, motion.ladder), "twist"),
    (133, 149, "Violet hammer run", (VIOLET, WHITE), (motion.gate_rush, motion.ladder, motion.iris, motion.lattice), "flip"),
    (149, 157, "Haze strings open overhead", (CYAN, BLUE), (motion.sweep, motion.fan_scan, motion.scissor, motion.rails), "twist"),
    (157, 165, "The pressure climbs", (VIOLET, WHITE), (motion.cross_click, motion.weave, motion.pinwheel, motion.gate_rush), "flip"),
    (165, 180, "Prism into ultraviolet", (VIOLET, CYAN), (motion.star_strobe, motion.iris, motion.pinwheel, motion.weave), "twist"),
    (180, 197, "Overtones in blue", (CYAN, BLUE), (motion.lattice, motion.fan_scan, motion.tunnel, motion.star_chase), "pump"),
    (197, 201, "Wires damped again", (BLUE, WHITE), (motion.sweep, motion.rails, motion.weave), "twist"),
    (201, 212, "Final cyan strike", (CYAN, WHITE), (motion.gate_rush, motion.iris, motion.cross_click, motion.ladder), "flip"),
    (212, 224, "Descending arpeggio", (BLUE, WHITE), (motion.weave, motion.lattice, motion.pinwheel, motion.star_chase), "twist"),
    (224, 228, "One wire left", (BLUE, WHITE), (motion.rails, motion.scissor, motion.sweep), "pump"),
)
LOGOS = {
    30: ("knot_pair", "Two notes in the A-Knot", brand.knot_pair(("yellow", "white")), {9: 157}),
    65: ("knot_viewfinder", "A-Knot between white piano keys", brand.knot_viewfinder("white", "yellow"), {11: 92}),
    143: ("knot_diamond", "Violet A-Knot in a struck diamond", brand.knot_framed(4, "white", "purple"), {8: 180, 11: 95}),
    183: ("knot_halo", "Wire harmonics around the A-Knot", brand.knot_halo("white", "cyan", 8), {6: 160}),
    223: ("knot_echo", "A-Knot in the final overtone", brand.knot_echo("blue", "white"), {11: 98}),
}
MOTIFS = {
    6: ("note", "One piano note, warm", 0, ("yellow", "red"), 282, {11: 100}),
    58: ("ecg", "The struck wire stretches flat", 1, ("white", "yellow"), 288, {9: 187, 11: 82}),
    121: ("note", "The piano note comes back inverted", 1, ("purple", "white"), 290, {8: 184}),
    175: ("ecg", "The resonating wire forks in cyan", 2, ("cyan", "purple"), 292, {8: 195, 11: 90}),
    226: ("note", "One note remains", 0, ("blue", "white"), 246, {11: 74}),
}
LANDINGS = (
    (13, 19.598, "Piano phrase title on the exposed entrance", "TOO", "Roman Duplex", "champagne", 162, {11: 58}),
    (17, 25.021, "Answer on the second exposed attack", "MUCH", "Futural", "gold", 154, {11: 88}),
    (45, 64.022, "Title held through the resetting chord", "TOO MUCH", "Futural", "aqua", 130, {11: 63}),
    (125, 173.198, "Reflection of the opening title", "TOO", "Futural", "violet", 180, {11: 88}),
    (129, 178.622, "Higher answer on the repeated attack", "MUCH", "Roman Duplex", "aqua", 148, {11: 50}),
    (157, 217.622, "Second piano title, violet and red", "TOO MUCH", "Futural", "dusk", 137, {11: 64}),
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
    piano_attack = G.hold(motion.spec(motion.LINE, color=WHITE, rotate=195, vmove=184))
    s._add(show.program(.56, "First piano string in white", piano_attack), scenes=piano_attack)
    text_hits = {n: entry for n, *entry in LANDINGS}
    impacts = {n: entry for n, *entry in IMPACTS}
    text_holds = {n + 1 for n, at, *_ in LANDINGS if bar(n + 1) - at < 1.15}
    native_starts = {n: entry for n, *entry in NATIVE}
    native_holds = {n for start, stop in BUILTINS for n in range(start + 1, stop)}
    lifts = {n - 1: colors for n, _, _, _, colors in IMPACTS}

    for start, stop, label, colors, patterns, texture in PHRASES:
        for n in range(start, stop):
            if n in native_holds:
                continue
            if n in text_holds:
                if n in (14, 18, 126, 130):
                    s.beams(n, "Piano wires answer the title", [
                        motion.spec(motion.LINE, color=colors[0], rotate=223, vmove=214),
                        motion.spec(motion.RAILS, color=colors[1], rotate=235, zoom=223),
                    ])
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
