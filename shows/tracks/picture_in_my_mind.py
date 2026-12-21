"""A contact sheet passes between two photographers. The last chorus develops in negative."""

from ._melodic import Score

TITLE = 'Picture in My Mind'
ARTIST = 'PinkPantheress, Sam Gellaitry'
AUDIO = "music/picture-in-my-mind.mp3"
DURATION = 176.93093
BPM, BAR0 = 128.497, 0.003
BEAT, BAR = 60/BPM, 240/BPM
PEAK = 20
CREDITS = ('PINK/PANTHERESS', 'SAM/GELLAITRY', 'PICTURE/IN MY MIND')

EMBLEM = [
    (0, [(-89, 93), (74, 77), (89, -93), (-74, -77), (-89, 93)]),
    (1, [(-75, 80), (62, 66), (72, -31), (-66, -17), (-75, 80)]),
    (2, [(-66, -17), (-27, 38), (0, 10), (28, 36), (72, -31)]),
    (0, [(14, 49), (23, 56), (33, 54), (38, 46), (35, 37), (26, 34), (17, 39), (14, 49)]),
    (1, [(-46, -43), (49, -52)]),
]

# Bar, chapter, palette, picture strip and answering movements (see _melodic).
CHAPTERS = {
    0: ("Lens cap", "blue cyan white",
        "exposure_camera * exposure_iris @gradient",
        "iris orbit"),
    4: ("Double exposure", "cyan purple white",
        "face_profile * hand_mirror exposure_portrait @pair ~scanning_wall eyes *",
        "iris twin +weave sweep"),
    12: ("Focus pull", "blue white purple",
        "polaroid * ~laser_harp person @viewfinder ~breathing_cone ~portal exposure_iris",
        "gate_rush +iris orbit +scissor"),
    20: ("Shutter fires", "white cyan purple",
        "* ~beam_vortex exposure_camera * @target ~portal polaroid ~laser_harp",
        "+iris +star_chase +pinwheel gate_rush +tunnel orbit +scissor twin"),
    28: ("Contact sheet", "purple cyan blue",
        "* eyes @echo exposure_portrait * ~scanning_wall film_splice ~three_planes",
        "+gate_rush +rails weave twin"),
    36: ("Other side of the camera", "yellow cyan white",
        "* exposure_portrait swimmer ~liquid_sky @hexagon stranger * ~ladder_climb",
        "+orbit +weave iris +twin"),
    44: ("Walk past", "green cyan white",
        "footsteps * ~scissor_planes person @badge eyes stranger *",
        "twin +ladder gate_rush +rails"),
    52: ("Film runs out", "purple blue white",
        "film_splice * exposure_iris ~scanning_wall @gradient ~light_sheet_sweep",
        "+iris +scissor sweep"),
    58: ("Negative", "purple white red",
        "* exposure_camera ~portal polaroid @diamond * hand_mirror ~liquid_sky",
        "+iris +orbit twin +bloom"),
    66: ("Red light", "red purple yellow",
        "* film_splice @target person ~beam_sweep heart.1 * ~harp_sweep",
        "iris +rails weave +ladder"),
    74: ("Under water", "blue white cyan",
        "swimmer * ~liquid_sky ~breathing_cone @halo wings",
        "weave +orbit iris"),
    80: ("One last print", "white purple cyan yellow",
        "* ~beam_vortex exposure_portrait * @rainbow ~helix_storm heart.0 polaroid",
        "+bloom +iris +pinwheel gate_rush +star_chase sweep +orbit twin"),
    88: ("Fade to paper", "cyan white blue",
        "* polaroid @gradient film_splice",
        "iris orbit"),
}
SECTIONS = [(n, row[0]) for n, row in CHAPTERS.items()]

# Bar, measured attack in seconds, first two beats, second two beats.
IMPACTS = {
    20: (37.355, "IRIS SUN BOX STAR12 SWIRL SHARDS IRIS STAR_RING", "iris"),
    28: (52.295, "SHARDS BOX RAILS DIAMOND STAR4 BOX", "gate_rush"),
    36: (67.240, "STAR_RING FOUR_RINGS SWIRL RING IRIS PETALS", "orbit"),
    58: (108.330, "IRIS SWIRL RING STAR4 BOX IRIS", "tunnel"),
    80: (149.420, "STAR12 IRIS BLOOM BOX SUN SWIRL STAR_RING PINWHEEL", "star_chase"),
}
DROPS = tuple(IMPACTS)

# Vocal seconds -> private page line, first word (both zero-based), count.
VOCALS = {
    10.19: (1, 1, 1), 17.37: (4, 0, 1), 21.39: (5, 4, 1),
    24.14: (6, 5, 1), 32.39: (8, 9, 1),
    41.37: (11, 3, 1), 43.03: (11, 6, 1),
    49.20: (13, 7, 1), 56.45: (16, 3, 1), 58.03: (16, 6, 1),
    71.94: (20, 4, 2),
    87.94: (24, 10, 1), 91.92: (25, 11, 1), 94.98: (26, 5, 1),
    112.43: (31, 3, 1), 114.14: (31, 6, 1),
    122.38: (34, 4, 1), 128.88: (36, 6, 1), 135.52: (38, 5, 1),
    143.12: (40, 4, 2), 153.41: (43, 3, 1), 155.14: (43, 6, 1),
    161.64: (45, 5, 1), 165.77: (46, 7, 1),
}

_score = Score("picture-in-my-mind", DURATION, BPM, BAR0, CHAPTERS, IMPACTS, VOCALS, EMBLEM, CREDITS, PEAK)
LYRICS_FILE = _score.page
bar = _score.bar
where = _score.where
slot_report = _score.slot_report
cues = _score.cues
