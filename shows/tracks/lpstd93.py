"""A suburban train window becomes a skyline. The drum entrance and the low synth take separate turns."""

from ._melodic import Score

TITLE = 'Le Paradis se trouve dans le 93 (LPSTD93)'
ARTIST = 'Theodora, Jeez Suave'
AUDIO = "music/lpstd93.mp3"
DURATION = 108.330726
BPM, BAR0 = 162, 0.018
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 58
CREDITS = ('THEODORA', 'JEEZ/SUAVE', 'LPSTD93')

EMBLEM = [
    (0, [(-95, -70), (-95, 10), (-68, 10), (-68, 45), (-44, 45), (-44, -21), (-19, -21), (-19, 75), (12, 75), (12, 5), (38, 5), (38, 40), (70, 40), (70, -3), (94, -3), (94, -70), (-95, -70)]),
    (1, [(-5, 75), (-5, 97)]),
    (2, [(-78, -13), (-78, -47)]),
    (0, [(-6, 44), (-6, 17)]),
    (1, [(52, 24), (52, 5)]),
    (2, [(-95, -86), (94, -86)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Train window", "blue purple cyan",
        "* ~light_sheet_sweep * eiffel_tower @gradient wristwatch",
        "rails sweep gate_rush"),
    8: ("Platform drums", "cyan white green",
        "* ~scanning_wall @viewfinder @hexagon * ~laser_harp * footsteps",
        "+rails +lattice +scissor twin sweep"),
    16: ("Outer ring", "green cyan blue",
        "* stranger ~tunnel house @badge road_interchange * cash",
        "gate_rush +weave rails +twin"),
    24: ("Street market", "yellow red cyan",
        "* ~ladder_climb @halo scales @echo lungs * ~harp_sweep",
        "+ladder +rails gate_rush +lattice twin"),
    32: ("Glass towers", "blue cyan white",
        "* cash ~searchlights @target eiffel_tower * road ~portal",
        "weave twin +gate_rush"),
    40: ("Below ground", "purple blue white",
        "* ~corkscrew open_book * @hexagon turbine ~tunnel *",
        "+gate_rush +tunnel weave +pinwheel"),
    48: ("Street level", "yellow cyan green",
        "* ~scanning_wall cash @diamond * house ~light_sheet_sweep megaphone",
        "+rails +scissor twin +lattice gate_rush"),
    56: ("Tunnel mouth", "blue cyan white",
        "* ~ladder_climb",
        "iris sweep"),
    58: ("City lights", "yellow white red cyan",
        "* ~helix_storm * @rainbow ~gateway eiffel_tower",
        "+star_chase +rails gate_rush +pinwheel +lattice scissor"),
    64: ("Night service", "blue white purple",
        "* ~breathing_cone",
        "bloom iris"),
    66: ("Last station", "purple cyan white",
        "@echo ~tunnel road",
        "+tunnel +rails"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    8: (11.870, "RAILS ZIGZAG BOX FAN5 SIDES STAIRS", "rails"),
    24: (35.615, "WEDGES STAIRS X BOX DIAMOND STAR8", "ladder"),
    40: (59.290, "SAW_RING BOX OCTAGON DIAMOND RING STAR_RING", "gate_rush"),
    48: (71.135, "SHARDS RAILS STAR4 BOX WEDGES SIDES", "scissor"),
    58: (85.955, "WEDGES RAILS SUN STAR12 PINWHEEL STAR_RING BOX SHARDS", "star_chase"),
    66: (97.805, "STAR_RING OCTAGON SWIRL RING STAR7 DIAMOND", "tunnel"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    0.32: (0, 0, 1), 4.11: (0, 5, 1), 8.42: (1, 2, 1),
    21.55: (4, 6, 2), 27.98: (7, 4, 1),
    30.54: (9, 0, 1),
    41.63: (14, 6, 1), 43.01: (15, 2, 1), 48.15: (17, 0, 2),
    53.47: (19, 6, 1), 62.96: (23, 3, 1),
    73.67: (27, 6, 1), 77.08: (29, 6, 1), 82.62: (32, 5, 1),
}

# A last moving glint between the voice and the cut to black.
ACCENTS = ((10.015, 'rails', 'cyan', 1.75), (84.105, 'iris', 'blue', 1.75))

_score = Score("lpstd93", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK, ACCENTS)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
