"""Pink Hotel Lobby, Migos × PinkPantheress, THUGGED OUT! local 145.414 s cut.

The 128 BPM grid follows the repeated kick figures. 64 BPM tracks
their strong half-time grouping, but loses the garage subdivisions.
The cached markers put the strong kicks half a beat late; 7.581,
52.587, 112.582 and 127.570 s pin the corrected phase and turnarounds.
The three exposed openings put PINK, a sweep and HOTEL LOBBY at 0.672,
2.566 and 4.422 s; a later title answers a sample entrance at 15.437 s.

A magenta door frame grows into a hotel corridor, illuminated white
from beyond. Stair lights move in gold between the first two phrases,
and then the floor opens into a prism at the bass-heavy middle turn.
Cyan offsets separate the sampled voices. The later eight-bar corridor
travels in the air through strips of haze. Magenta comes back for the
final door, which closes in white before all three artist credits.
"""

from __future__ import annotations

from lightelf import show

from .. import brand, icons, motion
from ..motion import BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE

TITLE = "pink hotel lobby - migos x pinkpantheress"
ARTIST = "THUGGED OUT!, Migos, PinkPantheress"
AUDIO = "music/pink-hotel-lobby.mp3"
DURATION = 145.414
BPM, BAR0 = 127.999, .085
PEAK = 28
CREDITS = ["MIGOS", "PINKPANTHERESS", "THUGGED OUT!"]
CREDITS_BAR = 73.5

IMPACTS = (
    (4, 7.581, "Doors open on the bass", motion.BARS, (MAGENTA, WHITE)),
    (28, 52.587, "Prism lights every floor", motion.SHARDS, (WHITE, MAGENTA)),
    (60, 112.582, "Corridor opens in gold", motion.RAILS, (GOLD, WHITE)),
    (68, 127.570, "Final magenta exit", motion.X, (MAGENTA, WHITE)),
)
NATIVE = (
    (15, "prog:animation_b:1", 2, "purple"),
    (39, "prog:animation_a:46", 3, "blue"),
)
PHRASES = (
    (0, 4, "Check-in lettering", (MAGENTA, WHITE), (motion.rails, motion.curtain, motion.ladder), "twist"),
    (4, 12, "Magenta door frames", (WHITE, MAGENTA), (motion.gate_rush, motion.star_chase, motion.lattice, motion.pinwheel), "twist"),
    (12, 20, "Stair lights stagger in gold", (GOLD, MAGENTA), (motion.ladder, motion.rails, motion.weave, motion.cross_click), "flip"),
    (20, 28, "Lamps brighten towards the centre", (WHITE, VIOLET), (motion.gate_rush, motion.star_chase, motion.scissor, motion.iris), "twist"),
    (28, 36, "Prism across the mezzanine", (MAGENTA, CYAN), (motion.star_strobe, motion.gate_rush, motion.iris, motion.lattice), "flip"),
    (36, 44, "Reflected corridor in blue", (CYAN, BLUE), (motion.rails, motion.tunnel, motion.cross_click, motion.weave), "twist"),
    (44, 52, "Two voices and two staircases", (VIOLET, CYAN), (motion.ladder, motion.curtain, motion.lattice, motion.scissor), "flip"),
    (52, 60, "Overhead corridor in haze", (MAGENTA, WHITE), (motion.curtain, motion.sweep, motion.rails, motion.fan_scan), "pump"),
    (60, 68, "Gold corridor rush", (GOLD, WHITE), (motion.gate_rush, motion.pinwheel, motion.rails, motion.ladder), "twist"),
    (68, 74, "The magenta exit recedes", (MAGENTA, WHITE), (motion.scissor, motion.rails, motion.weave, motion.lattice), "twist"),
)
LOGOS = {
    7: ("knot_viewfinder", "A-Knot in a magenta lintel", brand.knot_viewfinder("white", "purple"), {11: 100}),
    18: ("knot_badge", "A-Knot on a gold room key", brand.knot_badge("gold"), {8: 180, 11: 73}),
    32: ("knot_diamond", "A-Knot reflected in a corridor chandelier", brand.knot_framed(4, "white", "cyan"), {8: 172, 11: 94}),
    48: ("knot_pair", "Two A-Knots cross on opposite floors", brand.knot_pair(("purple", "cyan")), {9: 155}),
    71: ("knot_halo", "A-Knot above the departing doorway", brand.knot_halo("white", "purple", 9), {6: 157, 11: 64}),
}
MOTIFS = {
    6: ("door", "The entrance swings open", 0, ("purple", "white"), 277, {8: 177, 11: 95}),
    23: ("room", "View from a higher floor", 1, ("white", "purple"), 279, {8: 157, 11: 102}),
    38: ("door", "The corridor door hangs blue in reflection", 1, ("cyan", "blue"), 289, {8: 188, 11: 82}),
    64: ("room", "Gold light enters the room from the corridor", 2, ("yellow", "white"), 285, {8: 178, 11: 99}),
    73: ("door", "The door closes in white", 2, ("white", "purple"), 253, {11: 90}),
}
LANDINGS = (
    (0, .672, "First word on the exposed voice", "PINK", "Roman Duplex", "dusk", 183, {11: 70}),
    (2, 4.422, "Joined title before the doors open", "HOTEL LOBBY", "Futural", "white", 136, {9: 142, 11: 60}),
    (8, 15.437, "The first joined sample announces the lobby", "LOBBY", "Futural", "aqua", 174, {11: 91}),
    (44, 82.582, "A returning kick puts the room name in gold", "PINK HOTEL", "Futural", "champagne", 115, {11: 70}),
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
    attacks = [(at, label) for _, at, label, *_ in LANDINGS]
    attacks.append((2.566, "Stair sweep on the next exposed attack"))
    return "\n".join(f"{at:07.3f}  {label}" for at, label in sorted(attacks))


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
            if n == 1:
                side_light = G.hold(motion.spec(motion.RAILS, color=WHITE, rotate=228, hmove=226))
                s._add(show.program(1.645, "White lintel turns over", side_light), scenes=side_light)
                scenes = G.fit(motion.lattice(WHITE, MAGENTA, 2), 3)
                s._add(show.program(2.566, "Stair sweep on the next exposed attack", scenes),
                       scenes=scenes, sample=2.566)
            elif n in impacts:
                s.impact(n, *impacts[n])
                if n == 4:
                    s.beams(n, "Door frames strike both walls", motion.pinwheel(WHITE, MAGENTA), beats=2, beat=2)
            elif n in lifts:
                s.riser(n - .0625, "Last bar contracts into the pickup", lambda i: motion.spec(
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
    for at, credit in zip((bar(CREDITS_BAR), 140.30, 142.86), CREDITS):
        points = motion.lettering(credit, "Futural", "white", width=315, height=159, budget=140)
        s.picture(at, f"Artist credit · {credit}", points, {11: 31}, text=credit)
    s.dark(DURATION - .20, "End dark")
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    return show.build(show.chain(score(lyrics).cues))
