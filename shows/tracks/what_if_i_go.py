"""Two folded planes cross a violet map and fly off the page together."""

from ._melodic import Score

TITLE = 'What If I Go?'
ARTIST = 'Mura Masa, Bonzai'
AUDIO = "music/what-if-i-go.mp3"
DURATION = 195.466667
BPM, BAR0 = 100, 0.023
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 56
CREDITS = ('MURA MASA', 'BONZAI', 'WHAT IF/I GO?')

EMBLEM = [
    (0, [(-95, 6), (38, 65), (-13, -6), (-95, 6)]),
    (1, [(-13, -6), (-2, -43), (38, 65)]),
    (2, [(-2, -43), (-32, -6)]),
    (0, [(-34, -38), (94, 16), (44, -56), (-34, -38)]),
    (1, [(44, -56), (53, -90), (94, 16), (31, -48)]),
    (2, [(-92, -19), (-56, -25)]),
    (0, [(-80, -49), (-47, -55)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Packing", "blue white cyan",
        "suitcase pin * ~light_sheet_sweep",
        "twin sweep"),
    4: ("Takeoff", "cyan yellow white",
        "* ~gateway paper_plane @echo",
        "+rails +fan_scan scissor iris"),
    8: ("Leaving a trail", "blue green cyan",
        "footsteps * pin compass @gradient ~scanning_wall road *",
        "ladder sweep gate_rush twin"),
    16: ("Lucky draw", "yellow green blue",
        "clover dice gem * @badge ~searchlights",
        "orbit +pinwheel gate_rush"),
    24: ("Crosswind", "white cyan yellow",
        "* ~scissor_planes paper_plane * @diamond ~beam_sweep airliner wings",
        "+scissor +sweep +rails iris +gate_rush +lattice fan_scan +pinwheel"),
    32: ("Heat lightning", "red purple blue",
        "bolt ~light_sheet_sweep arrow hand_mirror * heart.2 @viewfinder storm_cloud",
        "+star_strobe twin scissor +ladder"),
    40: ("Violet ink", "purple cyan blue",
        "envelope face_profile * ~liquid_sky @pair globe paper_plane ~harp_sweep",
        "weave sweep orbit curtain"),
    48: ("Fold the map", "yellow purple white",
        "dice gem * crossroads @target wings",
        "+rails +gate_rush iris"),
    56: ("Both planes climb", "white yellow purple cyan",
        "* ~gateway paper_plane * ~searchlights @rainbow ~helix_storm wings",
        "+fan_scan +gate_rush +star_chase sweep +pinwheel +scissor ladder +lattice"),
    64: ("Circling back", "cyan purple white",
        "globe * pin @halo ~portal globe * home_switch",
        "orbit sweep +rails twin"),
    72: ("Postmark", "blue white cyan",
        "envelope * @gradient paper_plane moon",
        "weave orbit bloom"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    4: (9.620, "WEDGES TRIANGLE RAILS DIAMOND X FAN5", "fan_scan"),
    24: (57.620, "SHARDS TRIANGLE STAR8 WEDGES BLADES STAR12", "scissor"),
    56: (134.420, "SHARDS FAN5 PINWHEEL TRIANGLE STAR12 WEDGES STAR_RING BLADES", "pinwheel"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    18.49: (0, 0, 1), 21.07: (1, 2, 2), 28.88: (4, 2, 1),
    31.12: (5, 2, 1), 38.45: (8, 0, 1), 41.17: (9, 3, 1),
    43.71: (10, 1, 1), 47.19: (12, 1, 1), 54.29: (15, 2, 2),
    61.81: (17, 0, 1), 66.61: (18, 0, 1), 71.09: (19, 0, 1), 77.65: (21, 2, 1),
    81.39: (22, 4, 1), 85.06: (24, 0, 1), 87.45: (25, 0, 1), 90.59: (26, 5, 1),
    97.46: (29, 2, 2), 107.08: (31, 6, 1), 110.49: (32, 3, 1),
    114.93: (33, 0, 1), 119.28: (35, 1, 1), 123.86: (37, 1, 1),
    131.01: (40, 2, 2), 138.70: (42, 0, 1), 142.96: (43, 0, 1), 147.70: (44, 0, 1),
    153.19: (45, 0, 1), 155.42: (46, 2, 2), 162.62: (49, 0, 1),
    169.64: (52, 2, 2),
}

_score = Score("what-if-i-go", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
