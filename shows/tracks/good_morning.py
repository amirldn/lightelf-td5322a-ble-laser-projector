"""A broken alarm broadcasts sunrise. Offbeat bass pickups precede the brighter refrains."""

from dataclasses import replace

from lightelf import show
from lightelf.program import Scene
from .. import motion as m
from ._melodic import ARCS, COLORS, Score

TITLE = 'Good Morning'
ARTIST = 'SHY FX, Kojey Radical, Nile Rodgers'
AUDIO = "music/good-morning.mp3"
DURATION = 173.793107
BPM, BAR0 = 174, 0.615
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 99
CREDITS = ('SHY FX', 'KOJEY/RADICAL', 'NILE/RODGERS', 'GOOD/MORNING')

EMBLEM = [
    (0, [(-95, -27), (95, -27)]),
    (1, [(-62, -26), (-56, -5), (-39, 15), (-15, 25), (15, 25), (39, 15), (56, -5), (62, -26)]),
    (2, [(0, 42), (0, 86)]),
    (0, [(-35, 35), (-60, 67)]),
    (1, [(35, 35), (60, 67)]),
    (2, [(-64, 12), (-89, 26)]),
    (0, [(64, 12), (89, 26)]),
    (1, [(-78, -43), (78, -43)]),
    (2, [(-52, -61), (52, -61)]),
    (0, [(-22, -81), (22, -81)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Before dawn", "blue purple white",
        "snooze moon bed * ~rolling_swell @gradient cloud alarm_clock",
        "sweep twin iris"),
    11: ("Snooze button", "yellow blue white",
        "* ~beam_sweep alarm_clock bolt @badge ~fan_swing * sun",
        "+cross_click +ladder iris +fan_scan sweep +rails orbit +scissor"),
    19: ("Out of bed", "cyan white blue",
        "* dancer ~ladder_climb @echo hands * ~scanning_wall footsteps",
        "+rails +fan_scan twin +lattice"),
    27: ("Deep breath", "blue cyan white",
        "lungs *",
        "bloom iris"),
    29: ("Throw the cap", "yellow purple cyan",
        "* mortarboard ~searchlights * hands @viewfinder dancer microphone",
        "+pinwheel +sweep iris +weave fan_scan"),
    43: ("Sun over rooftops", "white yellow red",
        "* ~sunburst_breathe sun @halo * birds heart.0 ~ceiling_and_floor",
        "+star_chase +iris +fan_scan twin +bloom"),
    51: ("Hands lock", "yellow red white",
        "* ~laser_harp embrace hand lips @pair * heart.1",
        "+scissor +twin curtain +ladder"),
    59: ("Curtains shut", "blue purple white",
        "* ~scanning_wall",
        "iris sweep"),
    61: ("Morning papers", "cyan yellow white",
        "* ~scissor_planes @target microphone footsteps * dinner_plate pastry",
        "+rails +scissor sweep +fan_scan twin"),
    69: ("Breakfast", "yellow cyan white",
        "pastry * sun crown ~searchlights @hexagon",
        "orbit +rails bloom"),
    77: ("Daybreak again", "white yellow purple",
        "* ~sunburst_breathe @diamond sun birds * ~light_sheet_sweep embrace",
        "+iris +star_chase bloom +lattice fan_scan +twin"),
    91: ("Everything stops", "blue purple cyan",
        "moon * alarm_clock @target ~breathing_cone hands",
        "orbit sweep ladder"),
    99: ("No more sleep", "white yellow red cyan",
        "* ~beam_vortex sun * ~helix_storm dancer ~sunburst_breathe @rainbow",
        "+star_chase +pinwheel +fan_scan +iris +lattice twin +rails bloom"),
    115: ("Golden hour", "yellow white red",
        "* ~sunburst_breathe sun @halo * birds",
        "+bloom +iris sweep"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    11: (16.650, "FAN5 RAILS HOURGLASS ZIGZAG CROSS STAR8", "ladder"),
    19: (26.835, "WEDGES PINWHEEL STAR4 RAILS X STAR8", "fan_scan"),
    29: (41.475, "SHARDS BOX DIAMOND PINWHEEL WEDGES STAR5", "pinwheel"),
    43: (60.105, "SUN FAN5 RING STAR12 IRIS SUN", "iris"),
    51: (70.980, "STAR8 X HOURGLASS SHARDS X RAILS", "scissor"),
    61: (85.615, "WEDGES ZIGZAG STAR4 BLADES PINWHEEL STAR7", "rails"),
    77: (106.305, "STAR_RING SUN PINWHEEL FAN5 PETALS SUN", "star_chase"),
    99: (138.025, "SUN STAR12 WEDGES SHARDS SUN IRIS PINWHEEL STAR_RING", "pinwheel"),
    115: (159.255, "STAR12 PETALS SUN SWIRL BLOOM STAR_RING", "bloom"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    21.70: (0, 2, 1), 28.69: (1, 5, 1), 45.35: (4, 4, 1),
    49.88: (6, 0, 1), 52.55: (7, 1, 1), 55.76: (8, 4, 1),
    64.24: (12, 3, 2), 66.88: (13, 2, 1), 73.93: (15, 0, 1), 78.56: (16, 5, 1),
    82.58: (18, 4, 2), 94.98: (25, 2, 1),
    99.85: (27, 4, 1), 108.36: (30, 3, 2), 111.30: (31, 2, 1), 116.33: (32, 2, 1),
    121.51: (34, 2, 1), 127.17: (36, 4, 2), 131.60: (37, 2, 1),
    148.78: (39, 4, 2), 151.82: (40, 3, 2), 154.35: (41, 4, 2),
}

# A last moving glint between the voice and the cut to black.
ACCENTS = ((57.856, 'fan_scan', 'yellow', 3), (83.936, 'scissor', 'cyan', 1.5))

# The isolated low note and the return of the drum loop are separate events.
# The loop matches the opening drum at 16.65, repeated 88 bars later.
SUB_PICKUP = 137.180
# Each pair of kicks is separated by 1.5 beats, then 2.5 to the next pair.
BREAK = (
    (138.885, "STAR12 FAN5 PINWHEEL STAR8 WEDGES"),
    (139.405, "SHARDS RAILS LINE"),
    (140.265, "SUN SAW_RING IRIS PINWHEEL STAR7"),
    (140.785, "STAR_RING SWIRL CROSS"),
    (141.645, "WEDGES FAN5 BLADES IRIS STAR8"),
    (142.165, "SUN STAR12 STAR7"),
    (143.025, "STAR12 SUN STAR_RING STAR7 STAR12"),
    (143.545, "PINWHEEL IRIS SUN"),
)


class _Morning(Score):
    def _hits(self, s):
        other_hits = {n: row for n, row in self.impacts.items() if n != self.peak}
        Score._hits(replace(self, impacts=other_hits), s)

        # A small blue horizon for the sub, then the rotating dark step for
        # half a second. Keeping Program mode lets the next list land exactly
        # on the kick without a mode change or an early frame tracing in.
        s.dark(SUB_PICKUP - 1.19, "cut to black")
        pulse = [Scene("lines", m.LINE, .1, dict(color=m.CYAN, size=74, rotate=64)),
                 Scene("lines", m.VEE, .2, dict(color=m.BLUE, size=125, rotate=166)),
                 Scene(*m.OFF[:2], .6, m.OFF[2])]
        pulse = pulse[-1:] + pulse[:-1]
        s._add(show.program(SUB_PICKUP, "sub / blue horizon", pulse), scenes=pulse, role="sub")

        at, opening, _ = self.impacts[self.peak]
        colors = [COLORS[c] for c in self.chapter(self.peak)[1].split()]
        for k, (time, shapes) in enumerate(((at, opening), *BREAK)):
            steps = [m.spec(getattr(m, shape), "arcs" if shape in ARCS else "lines",
                            color=colors[j % len(colors)], rotate=235 if (k+j) % 2 else 182)
                     for j, shape in enumerate(shapes.split())]
            scenes = s.grid.fit(steps, 1.5 if k % 2 else 2.5)
            role = "impact" if not k else "answer"
            s._add(show.program(time, "sunrise / " + role, scenes), scenes=scenes, role=role)


_score = _Morning("good-morning", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK, ACCENTS)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
