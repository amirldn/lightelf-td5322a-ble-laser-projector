"""A letter is sealed, opened and sent back with a lipstick mark."""

from ._melodic import Score

TITLE = 'Mr Valentine'
ARTIST = 'YAZ'
AUDIO = "music/mr-valentine.mp3"
DURATION = 157.875011
BPM, BAR0 = 160, 0.025
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 88
CREDITS = ('YAZ', 'MR/VALENTINE')

EMBLEM = [
    (0, [(-94, 55), (94, 55), (94, -58), (-94, -58), (-94, 55)]),
    (1, [(-94, 55), (0, -12), (94, 55)]),
    (2, [(-94, -58), (-25, 6)]),
    (0, [(94, -58), (25, 6)]),
    (1, [(-32, 4), (-36, 16), (-27, 28), (-14, 28), (0, 17), (14, 28), (27, 28), (36, 16), (32, 4), (0, -29), (-32, 4)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Dear stranger", "purple red white",
        "envelope * heart.0 ~rolling_swell @badge telephone",
        "bloom twin iris"),
    8: ("Crimson seal", "red white purple",
        "* ~portal lips * @diamond heart_arrow ~ladder_climb envelope",
        "+bloom +star_chase iris +pinwheel orbit"),
    16: ("Search party", "cyan purple blue",
        "magnifier * stranger eyes ~searchlights @viewfinder heart.1 question",
        "iris +sweep twin orbit"),
    24: ("Royal flush", "yellow purple white",
        "dice * crown ~fan_swing @gradient gift_box lips heart_in_hands",
        "+pinwheel fan_scan bloom +star_strobe"),
    32: ("Secret signs", "purple cyan white",
        "eyes * question ~laser_harp @pair envelope * constellation",
        "orbit scissor +weave iris"),
    40: ("Return address", "blue red white",
        "envelope * pin @echo lips ~breathing_cone",
        "twin +rails bloom"),
    48: ("Letter opener", "white red purple",
        "* ~scissor_planes * moon @hexagon ~scanning_wall eyes heart.2",
        "+scissor +lattice gate_rush +orbit pinwheel iris"),
    56: ("Two answers", "purple blue cyan",
        "telephone * question heart.0 ~liquid_sky @target heart.2 lips",
        "+weave bloom +twin sweep"),
    64: ("Double stakes", "red purple yellow",
        "dice crown * ~searchlights @halo heart_arrow * lips",
        "+fan_scan +gate_rush iris bloom"),
    72: ("Constellation", "blue white cyan",
        "eyes ~portal * constellation @badge question ~corkscrew envelope",
        "orbit iris +scissor weave"),
    80: ("Signed twice", "purple red white",
        "lips * @echo heart.0 envelope ~breathing_cone",
        "bloom +rails twin"),
    88: ("Seal explodes", "red white yellow purple",
        "* ~sunburst_breathe lips * @rainbow heart_in_hands ~beam_vortex confetti",
        "+star_chase +pinwheel +bloom iris +lattice gate_rush bloom +scissor"),
    96: ("Postscript", "red white blue",
        "* envelope @gradient lips",
        "bloom orbit"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    8: (12.025, "BLOOM PETALS DIAMOND STAR4 RING FLOWER", "bloom"),
    48: (72.025, "SHARDS X DIAMOND PINWHEEL STAR8 PETALS", "scissor"),
    88: (132.025, "BLOOM STAR12 PETALS STAR_RING DIAMOND SUN STAR7 PINWHEEL", "star_chase"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    17.75: (4, 3, 1), 22.47: (7, 3, 1),
    24.14: (8, 2, 1), 29.84: (10, 5, 1), 33.98: (13, 3, 2), 38.28: (15, 2, 1),
    43.95: (17, 2, 1), 53.46: (21, 5, 1),
    59.72: (24, 3, 1), 65.90: (28, 3, 1),
    77.76: (34, 1, 2), 80.98: (35, 7, 2), 87.86: (38, 6, 1),
    98.22: (43, 2, 1), 102.00: (44, 6, 1), 105.59: (46, 0, 1), 113.34: (49, 5, 1),
    118.32: (51, 5, 1), 120.11: (52, 3, 1), 125.86: (56, 3, 1),
    127.63: (57, 4, 1), 137.90: (64, 3, 1), 142.58: (67, 3, 1),
    150.06: (68, 4, 1),
}

_score = Score("mr-valentine", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
