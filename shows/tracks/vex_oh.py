"""A phone goes silent on the dance floor. Dominoes fall through the club and rewind."""

from ._melodic import Score

TITLE = 'Vex Oh'
ARTIST = 'KAYTRANADA, Eight9FLY, GoldLink, Ari PenSmith'
AUDIO = "music/vex-oh.mp3"
DURATION = 162.146667
BPM, BAR0 = 112.5, 0
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 64
CREDITS = ('KAYTRANADA', 'EIGHT9FLY', 'GOLDLINK', 'ARI/PENSMITH', 'VEX OH')

EMBLEM = [
    (0, [(-97, 22), (-60, 36), (-24, -57), (-61, -71), (-97, 22)]),
    (1, [(-80, 21), (-76, 24), (-72, 20), (-76, 16), (-80, 21)]),
    (2, [(-79, -23), (-43, -10)]),
    (0, [(-60, -41), (-56, -37), (-52, -41), (-56, -45), (-60, -41)]),
    (1, [(-27, 56), (16, 50), (5, -57), (-37, -51), (-27, 56)]),
    (2, [(-30, 3), (11, -3)]),
    (0, [(-12, 28), (-8, 32), (-4, 28), (-8, 24), (-12, 28)]),
    (1, [(27, -48), (54, 44), (92, 32), (65, -60), (27, -48)]),
    (2, [(40, -5), (78, -16)]),
    (0, [(63, 16), (67, 20), (71, 16), (67, 12), (63, 16)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Three missed calls", "green yellow white",
        "smartphone * telephone @gradient",
        "twin ladder"),
    4: ("On silent", "yellow green red",
        "* ~ladder_climb @viewfinder dancefloor",
        "+rails +weave twin sweep"),
    8: ("Across the floor", "green cyan yellow",
        "eyes * cocktail ~rolling_swell @badge smartphone * ~scanning_wall",
        "orbit twin +ladder scissor"),
    16: ("Last round", "red purple yellow",
        "cocktail * ~fan_swing dancer @pair lips runner *",
        "+sweep +twin iris +gate_rush"),
    24: ("First tile", "purple green white",
        "* question ~scissor_planes dice @echo repeat * ~harp_sweep",
        "ladder +rails scissor +sweep"),
    32: ("Domino chorus", "white green yellow",
        "* ~ladder_climb * dancefloor @hexagon ~three_planes mirror_ball *",
        "+ladder +pinwheel +twin scissor +gate_rush fan_scan +rails iris"),
    40: ("Back room", "purple red cyan",
        "dancefloor * dancer ~laser_harp @target sound_system * microphone",
        "+fan_scan twin +weave scissor"),
    48: ("Moon trades places", "cyan yellow purple",
        "moon sun * ~portal @diamond shirt smartphone dancefloor",
        "orbit +pinwheel ladder +rails"),
    56: ("Last tile", "blue green yellow",
        "* @echo ~scanning_wall hand @halo ~scissor_planes",
        "weave twin +ladder"),
    64: ("Reverse the fall", "green yellow white red",
        "* ~helix_storm * @rainbow ~gateway dancefloor mirror_ball *",
        "+star_chase +pinwheel +ladder scissor +lattice gate_rush +rails twin"),
    72: ("Dial tone", "purple blue white",
        "telephone * ~rolling_swell",
        "orbit sweep"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    4: (8.535, "FAN5 RAILS STAIRS SIDES FAN5 CROSS", "rails"),
    16: (34.135, "WEDGES DIAMOND RAILS BOX STAIRS STAR8", "sweep"),
    32: (68.270, "SHARDS BOX PINWHEEL STAIRS WEDGES STAR7", "ladder"),
    40: (85.335, "STAR8 X HOURGLASS RAILS ZIGZAG DIAMOND", "fan_scan"),
    64: (136.535, "PINWHEEL WEDGES STAR12 RAILS SHARDS SUN BOX STAR_RING", "star_chase"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    0.40: (0, 0, 3), 12.28: (4, 0, 3),
    20.04: (7, 4, 1),
    39.00: (16, 4, 1),
    55.79: (24, 2, 1), 60.08: (25, 2, 1), 64.72: (27, 3, 1),
    70.77: (29, 1, 2), 78.66: (33, 1, 2),
    89.58: (38, 0, 1), 94.06: (40, 1, 2),
    101.53: (43, 7, 1),
    113.02: (49, 0, 2), 117.04: (50, 11, 1), 128.59: (55, 2, 1),
    133.13: (57, 3, 1), 138.71: (59, 1, 2),
    146.74: (63, 1, 2),
}

_score = Score("vex-oh", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
