"""fumble by Sudley, piri & tommy.

The bass clusters every 1.395 seconds, with the first drum hit in this
phase at 1.05. The automatic grid is early. The first eight bars with drums
are only the wind-up, and the second release skips forward after a short cut.
A turquoise glass slips out of an open hand, hits a violet floor and splinters.
The verse assembles its pieces backwards before the last fall in colour.
The two hook passages use their own local line times.
"""

from .. import icons, motion as m
from . import _club

TITLE = 'fumble'
ARTIST = 'Sudley, piri & tommy'
AUDIO = "music/fumble.mp3"
DURATION = 174.069773
BPM, BAR0 = 172, 1.052
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def falling_glass(k):
    """A tumbling glass empties and chips on the floor."""
    y = 52 - k * 32
    return [(0, [(-42,y+34),(33,y+28),(10,y-35),(-39,y-29),(-42,y+34)]),
            (1, [(-35,y+12),(19,y+7)]), (1, [(42,62-k*9),(54,44-k*13)]),
            (1, [(65,32-k*14),(82,18-k*16)]), (0,[(-80,-87),(78,-87)])]


MOTIF = "falling_glass"
icons.add({MOTIF: icons.Icon(falling_glass, 4, {11: 50}, falling_glass.__doc__)})

ACTS = (
    (0, "Balanced", ("blue", "cyan"), (m.weave, m.rails, m.iris)),
    (8, "A crack appears", ("cyan", "white"), (m.orbit, m.bloom, m.curtain)),
    (16, "Fingers loosen", ("purple", "cyan"), (m.ladder, m.scissor, m.twin)),
    (24, "First slip", ("cyan", "yellow"), (m.fan_scan, m.gate_rush, m.rails)),
    (32, "The fall", ("purple", "white"), (m.scissor, m.lattice, m.star_chase)),
    (48, "In the pieces", ("blue", "white"), (m.tunnel, m.iris, m.curtain)),
    (64, "Second impact", ("red", "cyan"), (m.cross_click, m.star_strobe, m.ladder)),
    (72, "Reflected face", ("purple", "blue"), (m.twin, m.orbit, m.bloom)),
    (84, "Reassemble", ("yellow", "white"), (m.rails, m.scissor, m.iris)),
    (90, "Last fall", ("red", "white"), (m.gate_rush, m.fan_scan, m.star_chase)),
    (106, "Pieces scatter", ("cyan", "blue"), (m.orbit, m.curtain, m.ladder)),
    (121, "Credits", ("blue", "white"), (m.twin, m.iris)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    24: ("lines", m.VEE, m.fan_scan, "Tilt"),
    32: ("lines", m.SHARDS, m.scissor, "Shatter"),
    64: ("lines", m.STAR8, m.cross_click, "Fragments meet"),
    84: ("lines", m.DIAMOND, m.iris, "Glass reforms"),
    90: ("arcs", m.SAW_RING, m.star_chase, "Floor gives way"),
}
DROPS = tuple(HITS)
PEAK = 90

# First bar, spacing in bars, successive drawings.
STORY = (
    (2, 1, "falling_glass falling_glass falling_glass falling_glass"),
    (16, 1, "hand touch hand"),
    (25, 1, "falling_glass falling_glass falling_glass falling_glass"),
    (44, 1, "sparkle sparkles spiral"),
    (65, 1, "falling_glass falling_glass falling_glass falling_glass"),
    (92, 1, "falling_glass falling_glass falling_glass falling_glass"),
    (108, 1, "heart heart heart heart"),
)
CARDS = (
    (1, "FUMBLE"),
    (121, "SUDLEY"),
    (123, "PIRI & TOMMY"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (0.41, "question", 2),
    (5.59, "eye", None),
    (11.43, "heart", 1),
    (14.12, "hand", None),
    (17.28, "dizzy", 1),
    (22.22, "person", 2),
    (24.83, "question", 2),
    (27.64, "birds", 2),
    (33.14, "falling_glass", 2),
    (35.89, "people", 2),
    (39.09, "unravel", 1),
    (43.49, "ecg", -1),
    (47.26, "hand", 0),
    (50.06, "falling_glass", 2),
    (55.83, "falling_glass", 2),
    (58.24, "touch", 0),
    (61.34, "falling_glass", 2),
    (66.62, "heart", -1),
    (69.58, "hand", 2),
    (72.28, "falling_glass", 2),
    (75.2, "birds", 1),
    (78.24, "bolt", 1),
    (80.6, "touch", 2),
    (83.47, "spiral", 2),
    (86.06, "birds", 1),
    (101.27, "sparkles", 1),
    (104.17, "question", None),
    (106.53, "eye", None),
    (108.2, "heart", -1),
    (111.43, "hand", None),
    (113.7, "calm", 0),
    (115.42, "bubble", -1),
    (116.83, "fingers", 2),
    (117.94, "eye", 2),
    (119.64, "bolt", -1),
    (120.71, "question", None),
    (122.56, "eyes", 2),
    (123.88, "ecg", -1),
    (128.36, "falling_glass", 0),
    (130.89, "falling_glass", 2),
    (136.47, "falling_glass", 2),
    (139.15, "touch", 0),
    (142.18, "falling_glass", 2),
    (147.65, "heart", -1),
    (150.52, "hands", 2),
    (152.92, "falling_glass", 2),
    (155.68, "birds", 1),
    (159.27, "shock", 1),
    (161.44, "touch", 2),
    (164.36, "spiral", 2),
    (167.35, "birds", 1),
)


BREAKS = (26, 33, 36, 50, 66, 85, 92, 96)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics), BREAKS)
