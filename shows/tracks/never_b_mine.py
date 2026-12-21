"""Never B Mine by Wilkinson, Kioto Bug.

The low attacks at 32, 50, 64, 112 and 130 align at 174, four beats to the bar.
The slower 130.5 reading splits the two-bar calls into bars and a half.
A pair of blue padlock halves almost close around the heart. Time winds forward,
the shackle slips, then the key turns back. Red for the claim, violet for the
doubt, a single spectrum on the second release. Voice positions follow the
timed lines in this edit. The second bridge falls into a nearly silent tail.
"""

from .. import icons, motion as m
from . import _club

TITLE = 'Never B Mine'
ARTIST = 'Wilkinson, Kioto Bug'
AUDIO = "music/never-b-mine.mp3"
DURATION = 209.65517
BPM, BAR0 = 174, 0.006
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def split_lock(k):
    """Two leaves of a padlock part, taking the shackle with them."""
    gap = (4, 18, 36, 54)[k]
    return [(0, [(side * (gap + x), y) for x, y in ((0, 20), (44, 20), (44, -67), (0, -67), (0, 20))])
            for side in (-1, 1)] + [
        (1, [(-32-gap, 20), (-32-gap, 62), (-18-gap, 80), (18-gap, 80), (32-gap, 62), (32-gap, 38+k*7)])]


MOTIF = "split_lock"
icons.add({MOTIF: icons.Icon(split_lock, 4, {11: 50}, split_lock.__doc__)})

ACTS = (
    (0, "Loose shackle", ("blue", "cyan"), (m.twin, m.iris, m.weave)),
    (16, "The key turns", ("purple", "white"), (m.rails, m.orbit, m.scissor)),
    (32, "Claim", ("red", "yellow"), (m.cross_click, m.lattice, m.pinwheel, m.star_chase)),
    (46, "Empty clasp", ("blue", "white"), (m.curtain, m.iris)),
    (50, "Open chain", ("cyan", "purple"), (m.orbit, m.weave, m.ladder)),
    (64, "Second claim", ("red", "white"), (m.scissor, m.gate_rush, m.fan_scan)),
    (80, "A pair divided", ("blue", "purple"), (m.twin, m.weave, m.iris, m.orbit)),
    (96, "Turn back", ("purple", "red"), (m.curtain, m.ladder, m.scissor)),
    (112, "Claim in colour", ("red", "white"), (m.gate_rush, m.star_chase, m.rails)),
    (130, "Last release", ("yellow", "cyan"), (m.orbit, m.bloom, m.iris)),
    (144, "Credits", ("blue", "white"), (m.sweep, m.twin)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    32: ("lines", m.DIAMOND, m.scissor, "Lock snaps shut"),
    50: ("arcs", m.FOUR_RINGS, m.orbit, "Shackle breaks"),
    64: ("lines", m.HOURGLASS, m.lattice, "Time reverses"),
    112: ("arcs", m.STAR_RING, m.star_chase, "Key through the heart"),
    130: ("lines", m.SHARDS, m.fan_scan, "Pieces fall"),
}
DROPS = tuple(HITS)
PEAK = 112

# First bar, spacing in bars, successive drawings.
STORY = (
    (2, 1, "split_lock split_lock split_lock split_lock"),
    (9, 1, "couple heart heart heart"),
    (34, 1, "split_lock split_lock split_lock split_lock"),
    (55, 1, "hand touch couple"),
    (81, 2, "heart heart heart heart"),
    (114, 1, "split_lock split_lock split_lock split_lock"),
    (136, 1, "birds birds birds"),
)
CARDS = (
    (0, "NEVER B MINE"),
    (145, "WILKINSON"),
    (147, "KIOTO BUG"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (22.14, "split_lock", 2),
    (24.81, "stopwatch", -1),
    (27.66, "heart", 3),
    (30.32, "couple", 5),
    (33.27, "split_lock", 4),
    (36.03, "split_lock", 2),
    (38.78, "split_lock", 4),
    (42.71, "heart", 0),
    (48.34, "split_lock", 2),
    (55.22, "heart", 0),
    (59.41, "couple", 4),
    (66.26, "split_lock", 4),
    (69.06, "stopwatch", -1),
    (71.75, "ecg", 3),
    (74.51, "heart", 5),
    (77.37, "split_lock", 2),
    (80.12, "split_lock", 4),
    (82.99, "split_lock", 2),
    (87.04, "birds", 0),
    (92.42, "heart", 2),
    (99.37, "split_lock", 0),
    (103.69, "heart", 4),
    (111.2, "stopwatch", 1),
    (114.01, "couple", 1),
    (116.62, "hand", 0),
    (122.42, "spiral", 2),
    (124.91, "laugh", 2),
    (127.8, "heart", 3),
    (132.47, "split_lock", 4),
    (135.16, "stopwatch", -1),
    (137.94, "heart", 3),
    (140.72, "touch", 5),
    (143.58, "split_lock", 2),
    (146.32, "split_lock", 4),
    (149.12, "split_lock", 2),
    (153.15, "heart", 0),
    (158.65, "split_lock", 2),
    (165.61, "heart", 0),
    (169.75, "couple", 4),
    (176.69, "split_lock", 2),
    (179.33, "stopwatch", -1),
    (182.16, "heart", 3),
    (184.85, "couple", 5),
    (187.79, "split_lock", 4),
    (190.53, "split_lock", 2),
    (193.26, "split_lock", 4),
    (197.37, "birds", 0),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics))
