"""An unread message in a bottle. The tide pulls the heart under and brings it back open."""

from ._melodic import Score

TITLE = 'e-motions'
ARTIST = 'Mura Masa, Erika de Casier'
AUDIO = "music/e-motions.mp3"
DURATION = 168.723741
BPM, BAR0 = 128, 0.109
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 56
CREDITS = ('MURA MASA', 'ERIKA DE/CASIER', 'E-MOTIONS')

EMBLEM = [
    (0, [(-95, -4), (-40, 56), (-7, 21), (-12, 13), (21, 46), (13, 54), (40, 81), (54, 68), (26, 40), (21, 46)]),
    (1, [(-7, 21), (5, 34), (35, 7), (35, -18), (-14, -72), (-95, -4)]),
    (2, [(-50, -9), (-55, 0), (-51, 10), (-39, 11), (-32, 5), (-22, 11), (-12, 5), (-14, -6), (-32, -25), (-50, -9)]),
    (0, [(-94, -68), (-70, -56), (-50, -68), (-28, -56), (-6, -68), (17, -56), (40, -68), (63, -56), (91, -68)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Typing", "cyan white blue",
        "smartphone envelope * ~rolling_swell @gradient wave air_bubbles *",
        "orbit weave bloom sweep"),
    8: ("Across the water", "blue cyan purple",
        "wave * swimmer rain_pool @viewfinder ~liquid_sky heart.0 *",
        "sweep +weave twin bloom"),
    16: ("Read receipt", "purple blue cyan",
        "* eye ~scanning_wall @echo heart.2 ~double_helix * ~breathing_cone",
        "+cross_click +rails iris scissor"),
    24: ("Bottle breaks", "white cyan purple",
        "* ~beam_vortex * heart.3 @diamond ~helix_storm air_bubbles ~scissor_planes",
        "+iris +pinwheel +orbit weave twin +lattice +tunnel scissor"),
    32: ("High tide", "cyan white blue",
        "* wave @target ~liquid_sky swimmer eye surfer ~harp_sweep",
        "+weave +tunnel iris +star_strobe sweep"),
    40: ("Eyes closed", "purple blue white",
        "eyes * heart.1 ~three_planes @badge eyes heart.2 wave",
        "bloom orbit sweep curtain"),
    48: ("Tidal pull", "blue purple cyan",
        "* ~rolling_swell envelope @hexagon ~laser_harp ~beam_sweep",
        "iris +weave fan_scan"),
    56: ("Flood of colour", "cyan purple white red",
        "* ~helix_storm @rainbow * ~sunburst_breathe heart.0 ~portal wings",
        "+bloom +iris +star_chase +pinwheel +orbit gate_rush scissor +tunnel"),
    64: ("Surface", "white cyan green",
        "wave * swimmer ~light_sheet_sweep @halo ~beam_vortex wings *",
        "+tunnel +weave orbit fan_scan +star_strobe"),
    72: ("Afloat", "cyan blue white",
        "wave ~liquid_sky * @pair heart.1 cloud * air_bubbles",
        "weave iris +tunnel bloom"),
    80: ("Sent", "blue purple cyan",
        "envelope smartphone * @gradient",
        "sweep orbit"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    16: (30.105, "WAVY_RING RING X PETALS FOUR_RINGS SWIRL", "weave"),
    24: (45.110, "SAW_RING SHARDS SPIRAL STAR_RING SWIRL BLOOM", "iris"),
    32: (60.110, "SWIRL WAVY_RING STAR7 FOUR_RINGS SWIRL X", "orbit"),
    56: (105.110, "SWIRL BLOOM STAR12 SUN PINWHEEL IRIS STAR_RING STAR8", "star_chase"),
    64: (120.110, "STAR_RING SWIRL SHARDS PETALS STAR7 RING", "pinwheel"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    4.21: (1, 0, 1), 11.43: (3, 0, 1), 16.95: (4, 3, 1), 21.12: (5, 4, 1),
    24.38: (6, 3, 1), 33.10: (8, 8, 1), 40.42: (10, 8, 1),
    48.58: (13, 0, 1), 51.56: (13, 5, 1),
    62.27: (16, 5, 1), 65.42: (17, 7, 2), 69.48: (18, 5, 1), 75.63: (20, 2, 1),
    79.04: (21, 1, 1), 82.86: (22, 2, 1), 93.16: (24, 8, 1),
    108.50: (29, 0, 1), 111.44: (29, 5, 1),
    122.27: (32, 5, 1), 125.63: (33, 7, 2),
    140.68: (37, 7, 2), 157.02: (42, 0, 1),
}

_score = Score("e-motions", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
