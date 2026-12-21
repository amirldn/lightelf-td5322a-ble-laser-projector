"""A match head splits into two wings. The spark becomes a swarm, then a single light."""

from ._melodic import Score

TITLE = 'Firefly'
ARTIST = 'Mura Masa, NAO'
AUDIO = "music/firefly.mp3"
DURATION = 228.493333
BPM, BAR0 = 110, 1.147
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 64
CREDITS = ('MURA MASA', 'NAO', 'FIREFLY')

EMBLEM = [
    (0, [(-9, 8), (-23, 59), (-60, 87), (-92, 77), (-96, 46), (-74, 24), (-9, 8)]),
    (1, [(9, 8), (23, 59), (60, 87), (92, 77), (96, 46), (74, 24), (9, 8)]),
    (2, [(-11, 0), (-59, 9), (-72, -14), (-64, -32), (-32, -28), (-11, 0)]),
    (0, [(11, 0), (59, 9), (72, -14), (64, -32), (32, -28), (11, 0)]),
    (1, [(-10, 23), (-9, -38), (0, -57), (9, -38), (10, 23), (-10, 23)]),
    (2, [(-10, 23), (-29, 49)]),
    (0, [(10, 23), (29, 49)]),
    (1, [(-15, -60), (-24, -74)]),
    (2, [(0, -64), (0, -88)]),
    (0, [(15, -60), (24, -74)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Unlit wick", "blue white purple",
        "candle ~ladder_climb sparkle * @gradient moon leaf sunset",
        "sweep bloom orbit twin"),
    8: ("Afterglow", "yellow purple red",
        "flame torch ~harp_sweep @badge * ~beam_sweep shooting_star wings",
        "fan_scan weave ladder bloom"),
    16: ("Static", "cyan yellow blue",
        "bolt * ~laser_harp @viewfinder ~light_sheet_sweep sparkles",
        "+scissor +rails iris +gate_rush"),
    24: ("Pair of wings", "yellow white green",
        "* wings * ~ceiling_and_floor @echo sparkles ~portal *",
        "+pinwheel +bloom star_chase +orbit iris +fan_scan weave +ladder"),
    32: ("Flashes in code", "green cyan yellow",
        "* sparkle @target * ~laser_harp ~scissor_planes confetti wings",
        "+star_chase +orbit bloom +twin"),
    40: ("In the leaves", "blue green cyan",
        "leaf * ~liquid_sky moon @diamond leaf sparkle *",
        "bloom sweep twin orbit"),
    48: ("Negative gravity", "purple white blue",
        "constellation @hexagon balloon * wings ~breathing_cone leaf moon",
        "iris ladder weave +orbit"),
    56: ("Charge", "yellow blue white",
        "* ~searchlights bolt ~laser_harp @halo ~double_helix",
        "+lattice scissor +pinwheel"),
    64: ("The whole swarm", "yellow white green cyan",
        "* ~sunburst_breathe wings * ~helix_storm @rainbow confetti *",
        "+star_strobe +star_chase +pinwheel bloom +orbit iris +lattice sweep"),
    72: ("Signal comes back", "yellow cyan green",
        "sparkles * wings @diamond ~beam_vortex sparkles * ~scanning_wall",
        "+orbit +star_chase bloom +iris"),
    80: ("Counting stars", "blue white cyan",
        "constellation ~liquid_sky * @pair moon ~corkscrew sparkle *",
        "iris weave orbit +bloom"),
    96: ("One light", "yellow blue white",
        "* leaf candle @gradient moon",
        "bloom twin"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    24: (53.510, "STAR12 PETALS STAR4 PINWHEEL STAR7 BLOOM", "bloom"),
    64: (140.780, "PETALS STAR12 FOUR_RINGS PINWHEEL SHARDS STAR_RING SUN STAR12", "star_chase"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    22.55: (0, 3, 1), 28.26: (1, 0, 1), 36.44: (2, 7, 1), 39.17: (3, 2, 1),
    44.05: (4, 4, 1),
    58.55: (7, 3, 1), 62.19: (8, 5, 1), 66.98: (9, 3, 1), 69.81: (10, 2, 1),
    74.23: (11, 2, 1), 80.12: (12, 5, 1), 83.45: (12, 7, 1), 87.37: (13, 2, 1),
    106.83: (14, 0, 1), 114.07: (15, 4, 1), 121.00: (17, 1, 1), 126.45: (18, 2, 1),
    131.29: (19, 4, 1),
    145.71: (22, 3, 1), 149.38: (23, 5, 1), 154.08: (24, 3, 1), 157.14: (25, 2, 1),
    161.57: (26, 2, 1), 167.31: (27, 5, 1), 170.65: (27, 7, 1), 174.63: (28, 2, 1),
}

_score = Score("firefly", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
