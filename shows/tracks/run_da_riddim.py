"""RUN DA RIDDIM, MPH / NOTION / 33 Below, Here, Forever edition (179.09 s).

The analyser chose 122.495 BPM, but the kick fit is 140.00 at 0.030 s. The low end
returns at bars 16, 33, 42 and 64. The bare-sample attacks at 3.422, 6.854 and
10.281 s recur about two bars apart. The quieter middle has distinct attacks
at 85.707, 89.135 and 92.063 s. Cue arrivals on those attacks use the audio
times directly. The vocal rhythm drives the cuts and never supplies display text.

0–7   White and cyan side-light. A lone chevron acquires a delayed second stroke.
8–15  Cyan and violet wordmarks pick up the vocal textures. The double stroke
      fills the wall, contracts to one lane and leaves a beat of darkness.
16–39 Gold and violet lanes kick open. A cube turns as the phrase widens.
      The later clipped bass returns run the strokes in opposite directions.
40–47 A two-bar brake, white/gold restart, then lightning at the drum fill.
48–55 Eight bars of mint and blue haze, widening from a single sheet to a fan.
56–63 Blue and white lines accelerate while isolated sounds interrupt the beat.
      Darkness holds through the final pickup.
64–71 All colours burst on the kick, then draw into four staggered chevrons.
      The second half of the peak returns to magenta and cyan.
72–95 The long bass run separates the arrows into rolling double lanes. The
      colours cool from magenta/cyan to blue/white over three bass phrases.
96–end Fold the motif back to a single cyan stroke. Stack the three artist
       credits, then the title. Short final blackout.

The motif comes from the gap between the straight kick and swung response:
parallel arrows repeat with unequal spacing. Short title accents use Roman
Duplex capitals. The full title and artist names use a simpler monoline.
"""

from __future__ import annotations

from lightelf import show

from .. import brand, icons, library, motion
from ..motion import BLUE, CYAN, GOLD, GREEN, MAGENTA, RED, VIOLET, WHITE

TITLE = "Run da riddim"
ARTIST = "MPH, NOTION, 33 Below"
AUDIO = "music/run-da-riddim.mp3"
DURATION = 179.091
BPM, BAR0 = 140.0, 0.030
G = motion.Grid(BPM)
BAR = 4 * G.beat
PEAK = 64
DROPS = (16, 33, 42, PEAK)
RAINBOW_BARS = (64, 65, 66, 67)
BUILTINS = ((28, 30), (45, 47))
ANCHORS = (3.422, 6.854, 10.281, 25.287, 85.707, 89.135, 92.063)
SECTIONS = (
    (0, "First echoes"), (8, "Sample and pickup"), (16, "First bass"),
    (28, "Turning cube"), (30, "Broken bass"), (33, "Second bass"),
    (40, "Brake"), (42, "Bass reprise"), (45, "Lightning"),
    (47, "Release"), (48, "Haze interlude"), (56, "Rebuild"),
    (64, "Main drop"), (72, "Counterstep"), (80, "Chase"),
    (88, "Cool down"), (96, "Single lane"), (100, "Credits"),
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * G.beat


def where(seconds: float) -> str:
    return next((name for n, name in reversed(SECTIONS) if seconds >= bar(n)), SECTIONS[0][1])


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Report measured sample entrances for the song registry."""
    return "\n".join(f"{at:06.3f}  sample attack {i}" for i, at in enumerate(ANCHORS, 1))


def chevrons(k: int) -> list:
    """Open edges and staggered gaps keep the arrows distinct as the stack grows."""
    placements = (
        ((0, 42, 64),),
        ((-40, 32, 55), (30, 12, 44)),
        ((-52, 25, 52), (5, 12, 47), (52, 2, 39)),
        ((-60, 18, 56), (-18, 42, 65), (31, 12, 48), (67, 28, 37)),
    )
    stage = k % len(placements)
    arrows = [
        (i % 2, [(x - 26, y + wing), (x + 14, y), (x - 26, y - wing)])
        for i, (x, y, wing) in enumerate(placements[stage])
    ]
    if stage == 3:
        # The staggered inner cuts leave room between outlines as the stack moves.
        for i, (x, y, wing) in enumerate(placements[stage]):
            arrows.append((1 - i % 2, [(x - 22, y + wing // 2), (x - 9, y), (x - 22, y - wing // 2)]))
    return arrows


icons.add(
    {"staggered_chevrons": icons.Icon(chevrons, 4, {9: 211}, "one chevron into four unequal double-time lanes")},
    {"staggered_chevrons": (4, {"geometry", "transport", "rhythm"})},
)


class Score(motion.Score):
    def __init__(self) -> None:
        super().__init__(G, bar)
        self.missed: list[str] = []

    def lit(self, n, label, pattern, colors, *, beats=4, beat=0, drive=False, k=0):
        specs = pattern(*colors, k)
        if drive:
            specs = motion.busy(specs, "twist")
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(label)
        else:
            cue.look = f"beam:{pattern.__name__}"
        return cue

    def sample(self, at, label, spec):
        scenes = G.hold(spec)
        self._add(show.program(at, label, scenes), scenes=scenes, sample=at)

    def pic(self, at, label, points, cnf, **tags):
        if len(points) > self.room(at):
            self.missed.append(label)
            return
        self._add(show.frame(at, label, points, cnf), **tags)

    def rise(self, n, label, colors, beats=4):
        def blade(i):
            return motion.spec((motion.BARS, motion.X, motion.VEE, motion.LINE)[min(i, 3)],
                               color=colors[i % 2], rotate=64 - 3 * i, zoom=188)

        scenes = G.riser(blade, beats)
        self._add(show.program(bar(n), label, scenes), scenes=scenes)

    def hit(self, n, label, colors, rainbow=False):
        at = bar(n)
        # Two short scenes plus the mode switch need 0.588 s on the wire.
        self.dark(at - .99, "Dark before bass return")
        if rainbow:
            specs = [
                motion.spec(motion.SHARDS, color=WHITE, rotate=226),
                motion.spec(motion.VEE, color=RED, rotate=219, zoom=184),
            ]
        else:
            specs = motion.cross_click(*colors, n % 3)[:2]
        scenes = G.fit(specs, 2)
        self._add(show.program(at, label, scenes), scenes=scenes, bass_hit=n, rainbow=rainbow)


def title_points(text, scheme, height=188):
    return motion.lettering(text, "Roman Duplex", scheme, height=height, width=304, budget=112)


def motif(k, colors, *, size=288, turn=0, mirror=False, each=False):
    return icons.icon("staggered_chevrons", k, colors, size=size, turn=turn, mirror=mirror, each=each)


def run(s, start, stop, colors, patterns, label, *, drive=True):
    for n in range(start, stop):
        pattern = patterns[(n - start) % len(patterns)]
        s.lit(n, label, pattern, colors, drive=drive, k=n - start)


def _opening(s):
    cold = (CYAN, WHITE)
    s.lit(0, "Cyan lane in haze", motion.ladder, cold, drive=True)
    s.pic(bar(1), "One arrow reaches across", motif(0, ("cyan", "white")), {9: 196, 11: 54})
    s.sample(ANCHORS[0], "First sample tilts the lane", motion.spec(motion.VEE, color=WHITE, rotate=173, hmove=194))
    s.lit(3, "White response", motion.rails, cold, drive=True)
    s.sample(ANCHORS[1], "Second sample forks the lane", motion.spec(motion.FAN5, color=CYAN, rotate=187, hmove=204))
    s.pic(bar(5), "The delayed arrow appears", motif(1, ("cyan", "white"), turn=-11), {9: 202, 11: 69})
    s.sample(ANCHORS[2], "Third sample crosses both lanes", motion.spec(motion.SHARDS, color=CYAN, rotate=216, zoom=206))
    s.lit(7, "Cyan and violet slalom", motion.gate_rush, (CYAN, VIOLET), drive=True)
    s.pic(bar(8), "First title accent", title_points("RUN", "ice"), {11: 62}, text="RUN")
    s.lit(9, "Answering pressure wave", motion.iris, (VIOLET, CYAN), drive=True)
    s.pic(bar(10), "A-Knot in four brackets", brand.knot_viewfinder("white", "purple"), {11: 112}, look="logo:knot_viewfinder")
    s.lit(11, "Violet floor lights", motion.scissor, (VIOLET, CYAN), drive=True)
    s.pic(bar(12), "Second title accent", title_points("RIDDIM", "white", 148), {11: 78}, text="RIDDIM")
    s.lit(13, "Narrowing steps", motion.ladder, (VIOLET, WHITE), drive=True, k=2)
    s.rise(14, "First riser narrows to a single lane", (VIOLET, WHITE), beats=3)
    s.sample(ANCHORS[3], "Pickup sample on the last lane", motion.spec(motion.LINE, color=WHITE, rotate=150, vmove=180))


def _first_bass(s):
    heat = (GOLD, VIOLET)
    s.hit(16, "First bass: gold blades", heat)
    s.lit(16, "First bass: alternating lane cuts", motion.scissor, heat, beat=2, beats=2)
    s.pic(bar(17), "Opposite strokes at full width", motif(2, ("yellow", "purple"), turn=6), {8: 207, 11: 84})
    run(s, 18, 22, heat, (motion.pinwheel, motion.gate_rush, motion.ladder, motion.cross_click), "Gold drive")
    s.pic(bar(22), "A-Knot in double exposure", brand.knot_echo("yellow", "white"), {11: 114}, look="logo:knot_echo")
    run(s, 23, 28, (VIOLET, GOLD), (motion.scissor, motion.star_chase, motion.iris, motion.rails, motion.ladder), "Violet switchbacks")
    s.look(28, "prog:animation_b:12", beats=8, label="Turning cube opens the gate", colors=("blue",))
    run(s, 30, 32, (BLUE, GOLD), (motion.gate_rush, motion.weave), "Blue gate folds down")
    s.rise(32, "Clipped rhythm cuts up the first return", (BLUE, WHITE))
    s.hit(33, "Second bass: blue and gold fork", (BLUE, GOLD))
    s.lit(33, "Split pulse", motion.cross_click, (BLUE, GOLD), beat=2, beats=2, k=1)
    run(s, 34, 40, (BLUE, GOLD), (motion.tunnel, motion.cross_click, motion.star_chase, motion.scissor, motion.fan_scan, motion.ladder),
        "Blue and gold counterstep")
    s.lit(40, "Brake in the outer lane", motion.rails, (BLUE, WHITE), drive=True, k=2)
    s.rise(41, "Brake collapses to white", (BLUE, WHITE))
    s.hit(42, "Bass reprise: white and gold", (WHITE, GOLD))
    s.lit(42, "White rush answers the cut", motion.gate_rush, (WHITE, GOLD), beat=2, beats=2, k=1)
    s.lit(43, "Gold chase reaches its last gate", motion.star_chase, (WHITE, GOLD))
    s.pic(bar(44), "A-Knot inside the turn", brand.knot_framed(6, "white", "yellow"), {8: 179, 11: 82}, look="logo:knot_hexagon")
    s.look(45, "prog:animation_a:15", beats=8, label="Lightning on the drum fill", colors=("white",))
    s.lit(47, "White beams fall away", motion.rails, (WHITE, BLUE), drive=True)


def _haze_break(s):
    ice = (BLUE, GREEN)
    s.look(48, "haze:light_sheet_sweep", colors=("blue",))
    s.lit(49, "Haze sheets open on two axes", motion.rails, ice, drive=True, k=0)
    s.sample(ANCHORS[4], "Sample opens the first fan", motion.spec(motion.FAN5, color=GREEN, rotate=177, hmove=205))
    s.lit(51, "Offset haze fans", motion.fan_scan, ice, drive=True, k=1)
    s.sample(ANCHORS[5], "Sample pushes the sheet across", motion.spec(motion.BARS, color=BLUE, rotate=201, vmove=207))
    s.lit(53, "Two crossing haze planes", motion.scissor, ice, drive=True, k=2)
    s.sample(ANCHORS[6], "Triple attack spreads the fan", motion.spec(motion.FAN5, color=GREEN, rotate=211, vmove=220))
    s.lit(54, "Haze fan tips overhead", motion.fan_scan, ice, drive=True, k=2)
    s.look(55, "haze:three_planes", colors=("green", "blue"))
    run(s, 56, 62, (BLUE, WHITE), (motion.rails, motion.weave, motion.gate_rush, motion.star_chase, motion.scissor, motion.ladder),
        "Blue and white build")
    s.lit(62, "Filtered pickup crosses one white sheet", motion.ladder, (BLUE, WHITE), drive=True, k=1)
    s.rise(63, "Final accelerating pickup", (BLUE, WHITE), beats=2.25)


def _peak(s):
    s.hit(PEAK, "Main drop: full-wall Program strike", (WHITE, MAGENTA), rainbow=True)
    s.lit(64, "Prism blades chase the downbeat", motion.burst, (motion.RAINBOW,), beat=2, beats=2)
    s.pic(bar(65), "Four lanes fan out in rainbow",
          motif(3, ("yellow", "cyan", "red", "purple", "white", "green", "blue", "yellow"), each=True), {8: 182, 11: 105}, rainbow=True)
    s.lit(66, "Full-colour gate train", motion.burst, (motion.RAINBOW,), k=3)
    s.lit(67, "Last prism chase", motion.burst, (motion.RAINBOW,), k=5)
    acid = (MAGENTA, CYAN)
    run(s, 68, 72, acid, (motion.tunnel, motion.cross_click, motion.iris, motion.ladder), "Hot/cold bass alternation")
    run(s, 72, 75, acid, (motion.gate_rush, motion.star_chase, motion.weave), "Counterstep")
    s.pic(bar(75), "Title in the clear between bass phrases", title_points("RUN DA RIDDIM", "white", 124),
          {11: 54}, text="RUN DA RIDDIM")
    run(s, 76, 80, acid, (motion.scissor, motion.cross_click, motion.pinwheel, motion.ladder), "Magenta hinges")
    s.pic(bar(80), "A-Knot with a cyan crown of rays", brand.knot_halo("white", "cyan", rays=8),
          {11: 123}, look="logo:knot_halo")
    run(s, 81, 88, (CYAN, BLUE), (motion.rails, motion.tunnel, motion.star_chase, motion.weave,
                                  motion.gate_rush, motion.ladder, motion.cross_click), "Cyan chase")
    s.pic(bar(88), "Three arrows in a retreating reflection", motif(2, ("white", "blue"), mirror=True, turn=8),
          {9: 204, 11: 69})
    run(s, 89, 96, (BLUE, WHITE), (motion.scissor, motion.fan_scan, motion.tunnel, motion.rails,
                                   motion.gate_rush, motion.ladder, motion.cross_click), "Blue and white relay")


def _finish(s):
    s.lit(96, "Cyan chase drops to a side lane", motion.scissor, (CYAN, WHITE), drive=True)
    s.pic(bar(97), "One arrow again, receding", motif(0, ("cyan", "white"), size=240, mirror=True), {9: 190, 11: 82})
    s.lit(98, "Closing beams sweep apart", motion.ladder, (CYAN, WHITE), drive=True)
    s.lit(99, "The final white line widens", motion.rails, (WHITE, CYAN), drive=True)
    s.pic(bar(100), "Artist credits", motion.stacked(["MPH / NOTION", "33 BELOW"], "Futural", "white", budget=140),
          {11: 34}, text=ARTIST)
    s.pic(bar(102.5), "Closing title", motion.stacked(["RUN DA", "RIDDIM"], "Futural", "aqua", budget=136),
          {11: 35}, text=TITLE.upper())
    s.dark(DURATION - .39, "End dark")


def score(lyrics: str | None = None) -> Score:
    """Write the score from measured sound events and authored artwork."""
    s = Score()
    for section in (_opening, _first_bass, _haze_break, _peak, _finish):
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """Build the projector schedule through the shared song registry contract."""
    return show.build(show.chain(score(lyrics).cues))
