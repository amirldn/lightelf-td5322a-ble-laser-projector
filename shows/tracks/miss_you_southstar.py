"""Miss You by southstar.

The hard four-on-floor kick begins 105 ms into bars 32, 80 and 96
relative to a zero origin. The first two cut through a drumless refrain.
A blue paper plane leaves a broken trail, crossing from left to right twice.
A red cut on the angry lines. The answering plane turns violet on the return
and dissolves into a single spectrum over the last bass reset.
"""

from .. import icons, motion as m
from . import _club

TITLE = 'Miss You'
ARTIST = 'southstar'
AUDIO = "music/miss-you-southstar.mp3"
DURATION = 206.039365
BPM, BAR0 = 145, 0.105
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def paper_flight(k):
    """Folded letter flies through the frame leaving a dashed contrail."""
    x = -30 + k * 25
    return [(0, [(x-48,18),(x+52,52),(x-7,-42),(x-18,-5),(x-48,18)]),
            (1, [(x-18,-5),(x+52,52),(x-15,-24),(x-7,-42)]),
            (1, [(x-58,4),(x-72,4)]), (1, [(x-81,4),(x-92,4)])]


MOTIF = "paper_flight"
icons.add({MOTIF: icons.Icon(paper_flight, 4, {11: 50}, paper_flight.__doc__)})

ACTS = (
    (0, "Folded letter", ("blue", "white"), (m.rails, m.twin, m.sweep)),
    (8, "First departure", ("cyan", "blue"), (m.weave, m.curtain, m.iris)),
    (24, "Refusal", ("red", "white"), (m.scissor, m.cross_click, m.sweep)),
    (32, "A letter in flight", ("cyan", "purple"), (m.fan_scan, m.lattice, m.gate_rush)),
    (48, "Orbit", ("purple", "white"), (m.orbit, m.ladder, m.star_chase)),
    (56, "Return to sender", ("blue", "cyan"), (m.twin, m.iris, m.sweep)),
    (72, "Torn edges", ("red", "purple"), (m.scissor, m.curtain, m.rails)),
    (80, "Across town", ("purple", "cyan"), (m.pinwheel, m.fan_scan, m.gate_rush)),
    (96, "In pieces", ("yellow", "white"), (m.star_chase, m.iris, m.bloom)),
    (112, "Last post", ("blue", "white"), (m.twin, m.curtain, m.rails)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    32: ("lines", m.WEDGES, m.fan_scan, "Takeoff"),
    80: ("lines", m.STAR8, m.pinwheel, "Second flight"),
    96: ("arcs", m.STAR_RING, m.iris, "Letter unfolds"),
}
DROPS = tuple(HITS)
PEAK = 96

# First bar, spacing in bars, successive drawings.
STORY = (
    (2, 1, "paper_flight paper_flight paper_flight paper_flight"),
    (34, 1, "paper_flight paper_flight paper_flight paper_flight"),
    (50, 1, "birds birds birds"),
    (57, 1, "paper_flight paper_flight paper_flight paper_flight"),
    (82, 1, "paper_flight paper_flight paper_flight paper_flight"),
    (99, 1, "sparkles sparkle birds"),
    (107, 1, "paper_flight paper_flight paper_flight paper_flight"),
)
CARDS = (
    (0, "MISS YOU"),
    (115, "SOUTHSTAR"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (13.64, "paper_flight", 1),
    (17.03, "person", 1),
    (20.37, "compass", 3),
    (23.38, "slump", 1),
    (26.8, "shock", 2),
    (29.94, "question", 7),
    (33.4, "hand", 4),
    (35.87, "stranger", 1),
    (37.26, "people", 3),
    (40.17, "calm", 1),
    (42.47, "eye", 4),
    (44.03, "paper_flight", 2),
    (47.1, "fingers", 0),
    (48.93, "bolt", 2),
    (50.9, "heart", -1),
    (53.72, "calm", 1),
    (55.63, "eyes", 4),
    (57.54, "paper_flight", 2),
    (61.64, "spiral", -1),
    (63.21, "eye", 1),
    (66.76, "calm", 1),
    (69.18, "eye", 4),
    (70.96, "paper_flight", 2),
    (73.69, "fingers", 0),
    (75.57, "bolt", 2),
    (77.45, "heart", -1),
    (93.38, "paper_flight", 1),
    (96.34, "person", 1),
    (99.82, "pin", 3),
    (102.82, "slump", 1),
    (106.48, "shock", 2),
    (109.47, "question", 7),
    (113.04, "hands", 4),
    (115.36, "stranger", 1),
    (116.85, "people", 3),
    (119.84, "calm", 1),
    (121.9, "eyes", 4),
    (123.96, "paper_flight", 2),
    (126.61, "tally", 0),
    (128.37, "bolt", 2),
    (129.64, "heart", -1),
    (133.28, "calm", 1),
    (135.11, "eye", 4),
    (136.84, "paper_flight", 2),
    (141.02, "spiral", -1),
    (142.41, "eyes", 1),
    (146.36, "calm", 1),
    (148.36, "eyes", 4),
    (150.25, "paper_flight", 2),
    (152.72, "tally", 0),
    (155.07, "bolt", 2),
    (156.82, "heart", -1),
)


CUTS = (
    (73, 0, m.scissor),
    (74, 1, m.curtain),
    (75, 2, m.rails),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics), cuts=CUTS)
