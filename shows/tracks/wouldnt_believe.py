"""Wouldn't Believe by BAKEY.

The kick returns at bars 32 and 72, then the low end vanishes for
six bars before a final isolated two-bar echo on 102. The early bass on
47 and 63 is a pickup across an ongoing phrase. The blue iris becomes
an impossible violet triangle, each rotation trading which edge lies
in front. Yellow refraction and a single spectrum break the illusion.
No verified vocal page. Eyelids, questions and hands answer the sampled
midrange rhythm, including its syncopated two-part calls.
"""

from .. import icons, motion as m
from . import _club

TITLE = "Wouldn't Believe"
ARTIST = 'BAKEY'
AUDIO = "music/wouldnt-believe.mp3"
DURATION = 198.4
BPM, BAR0 = 132, 0.024
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def trick_prism(k):
    """Three facets chase one another around a triangular aperture."""
    x = (-27, -8, 8, 27)[k]
    return [(0, [(0,90),(93,-68),(-93,-68),(0,90)]),
            (1, [(x,27),(x+24,-23),(x-24,-23),(x,27)]),
            (1, [(x,27),(48,9)]), (1, [(x+24,-23),(-12,-68)]),
            (1, [(x-24,-23),(-43,17)])]


MOTIF = "trick_prism"
icons.add({MOTIF: icons.Icon(trick_prism, 4, {11: 50}, trick_prism.__doc__)})

ACTS = (
    (0, "An eye opens", ("blue", "cyan"), (m.iris, m.orbit, m.weave)),
    (8, "Double take", ("cyan", "white"), (m.twin, m.sweep, m.scissor)),
    (16, "Behind glass", ("purple", "blue"), (m.tunnel, m.iris, m.curtain)),
    (24, "Angles close", ("purple", "white"), (m.gate_rush, m.ladder, m.scissor)),
    (32, "Impossible corners", ("purple", "yellow"), (m.lattice, m.fan_scan, m.cross_click, m.orbit)),
    (48, "Refracted", ("yellow", "cyan"), (m.weave, m.pinwheel, m.rails)),
    (64, "Blind spot", ("blue", "white"), (m.iris, m.tunnel, m.scissor)),
    (72, "Prism opens", ("yellow", "white"), (m.star_chase, m.gate_rush, m.fan_scan, m.iris)),
    (88, "Ghost image", ("purple", "red"), (m.scissor, m.curtain, m.cross_click)),
    (96, "Eye closes", ("blue", "cyan"), (m.twin, m.weave, m.iris)),
    (102, "Last glint", ("white", "blue"), (m.orbit, m.rails)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    32: ("lines", m.TRIANGLE, m.scissor, "Refraction"),
    72: ("lines", m.SHARDS, m.star_chase, "White light splits"),
    102: ("arcs", m.IRIS, m.orbit, "Afterimage"),
}
DROPS = tuple(HITS)
PEAK = 72

# First bar, spacing in bars, successive drawings.
STORY = (
    (1, 1, "eye eye eye eye"),
    (12, 1, "trick_prism trick_prism trick_prism trick_prism"),
    (19, 2, "eyes eyes eyes eyes"),
    (26, 1, "trick_prism trick_prism trick_prism trick_prism"),
    (34, 1, "trick_prism trick_prism trick_prism trick_prism"),
    (42, 2, "spiral spiral spiral"),
    (49, 1, "trick_prism trick_prism trick_prism trick_prism"),
    (56, 1, "eyes eyes eyes eyes"),
    (67, 1, "trick_prism trick_prism trick_prism"),
    (74, 1, "trick_prism trick_prism trick_prism trick_prism"),
    (83, 2, "eye eye eye eye"),
    (93, 1, "trick_prism trick_prism trick_prism trick_prism"),
    (98, 1, "calm calm"),
)
CARDS = (
    (0, "WOULDN'T"),
    (2, "BELIEVE"),
    (105, "BAKEY"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (3.413, "eye", None),
    (5.457, "eyes", None),
    (7.177, "question", None),
    (10.586, "eye", None),
    (12.745, "hand", None),
    (14.629, "eyes", None),
    (17.859, "question", None),
    (20.074, "eye", None),
    (21.908, "hand", None),
    (24.904, "eyes", None),
    (26.831, "question", None),
    (31.405, "eye", None),
    (32.403, "hand", None),
    (34.818, "eyes", None),
    (37.651, "trick_prism", None),
    (38.708, "trick_prism", None),
    (41.854, "question", None),
    (50.817, "hand", None),
    (60.047, "trick_prism", None),
    (61.475, "eyes", None),
    (63.692, "question", None),
    (65.097, "hand", None),
    (67.326, "trick_prism", None),
    (68.743, "eyes", None),
    (71.041, "question", None),
    (74.594, "hand", None),
    (76.011, "trick_prism", None),
    (78.24, "eyes", None),
    (84.207, "eye", None),
    (91.359, "eyes", None),
    (102.098, "eye", None),
    (105.584, "eyes", None),
    (115.055, "hand", None),
    (118.422, "question", None),
    (133.197, "trick_prism", None),
    (136.394, "eyes", None),
    (140.237, "trick_prism", None),
    (143.256, "eyes", None),
    (146.265, "question", None),
    (149.22, "hand", None),
    (158.917, "trick_prism", None),
    (162.843, "eyes", None),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics), breaks=(74,))
