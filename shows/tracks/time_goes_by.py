"""An hourglass loses sand, then the hands turn backwards and the sand flies up."""

from ._melodic import Score

TITLE = 'Time Goes By'
ARTIST = 'Take Van'
AUDIO = "music/time-goes-by.mp3"
DURATION = 121.379342
BPM, BAR0 = 174, 0.011
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 64
CREDITS = ('TAKE VAN', 'TIME/GOES BY')

EMBLEM = [
    (0, [(-68, 86), (68, 86), (65, 64), (8, 0), (65, -65), (68, -86), (-68, -86), (-65, -65), (-8, 0), (-65, 64), (-68, 86)]),
    (1, [(-44, 55), (45, 55), (0, 6), (-44, 55)]),
    (2, [(0, 0), (0, -30), (-40, -69), (42, -69), (0, -30)]),
    (0, [(-95, 5), (-80, 5)]),
    (1, [(80, 5), (95, 5)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("The first grain", "blue white cyan",
        "wall_clock.0 wristwatch hourglass.0 * ~ladder_climb @gradient",
        "cross_click ladder"),
    8: ("Escapement", "cyan blue white",
        "* stopwatch @badge hourglass.1 * ~laser_harp wristwatch runner",
        "+rails +cross_click sweep +ladder iris +weave twin +fan_scan"),
    24: ("Minute hand stalls", "purple cyan white",
        "digital_clock watch_ripple ~scanning_wall @viewfinder hourglass.2 *",
        "orbit curtain +scissor sweep"),
    32: ("Glass breaks", "white cyan purple",
        "* ~scissor_planes @echo * hourglass.3 ~tunnel watch_ripple ~ceiling_and_floor",
        "+scissor +gate_rush orbit +tunnel fan_scan +ladder +star_strobe sweep"),
    48: ("Zero gravity", "blue purple cyan",
        "air_bubbles ~liquid_sky hourglass.3 ~breathing_cone @hexagon * moon infinity",
        "sweep orbit iris twin"),
    56: ("Rewind", "purple white blue",
        "hourglass.2 hourglass.1 * hourglass.0 @target ~corkscrew",
        "ladder +orbit rails"),
    64: ("Fall upwards", "cyan white yellow purple",
        "* ~helix_storm @rainbow * ~sunburst_breathe hourglass.0 ~beam_vortex @diamond",
        "+star_chase +pinwheel tunnel +iris +lattice orbit +rails cross_click"),
    80: ("A new dial", "cyan white blue",
        "wall_clock.1 * wristwatch @halo",
        "iris sweep"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    8: (11.040, "HOURGLASS X HOURGLASS DASH_RING STAR4 CROSS", "cross_click"),
    32: (44.144, "SHARDS HOURGLASS STAR8 PINWHEEL X SHARDS", "gate_rush"),
    64: (88.280, "HOURGLASS SAW_RING STAR12 SWIRL STAR_RING SHARDS", "star_chase"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    16.95: (2, 4, 1),
    21.85: (4, 2, 1), 30.39: (7, 2, 1),
    33.55: (8, 3, 2), 39.31: (10, 4, 1),
    47.14: (13, 5, 1), 52.45: (15, 4, 1), 54.89: (16, 0, 3),
    62.87: (19, 4, 1), 66.77: (20, 2, 1),
    78.01: (24, 4, 1),
    83.30: (26, 4, 1), 91.45: (29, 5, 1),
    96.97: (31, 4, 1), 99.07: (32, 0, 3),
    107.90: (35, 4, 1), 110.80: (36, 2, 1),
}

_score = Score("time-goes-by", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
