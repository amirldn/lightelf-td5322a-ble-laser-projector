"""WILDFIRE by Fuzion, Zeli.

The kick reappears at bars 28, 40 and 66 after clean cuts. The half-bar
responses come from the ticking high end. A match bends into a flame, splits
and lashes sideways. Blue at night, green air, gold ignition, white-hot red,
then a spectrum once over the second front. Timed calls become sparks,
the eye searching for a way out and the arc of the rising sun.
"""

from .. import icons, motion as m
from . import _club

TITLE = 'WILDFIRE'
ARTIST = 'Fuzion, Zeli'
AUDIO = "music/wildfire.mp3"
DURATION = 177.111111
BPM, BAR0 = 135, 0.0
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def wind_flame(k):
    """A leaning flame lifts off the ground, its core bending the other way."""
    wind = (-38, -14, 12, 42)[k]
    return [(0, [(0,-86), (-53,-64), (-68,-21), (-39,38), (-30,0), (wind,96),
                 (42,24), (53,48), (64,-34), (34,-73), (0,-86)]),
            (1, [(-18,-67), (-32,-39), (-wind/2,14), (26,-42), (10,-66)])]


MOTIF = "wind_flame"
icons.add({MOTIF: icons.Icon(wind_flame, 4, {11: 50}, wind_flame.__doc__)})

ACTS = (
    (0, "Match in the dark", ("blue", "cyan"), (m.sweep, m.twin, m.iris)),
    (8, "Air catches", ("green", "white"), (m.rails, m.curtain, m.weave)),
    (16, "Dry tinder", ("yellow", "red"), (m.ladder, m.fan_scan, m.scissor)),
    (28, "First front", ("red", "yellow"), (m.pinwheel, m.star_chase, m.gate_rush)),
    (40, "Sun through smoke", ("yellow", "white"), (m.iris, m.orbit, m.fan_scan)),
    (56, "The wind changes", ("purple", "blue"), (m.curtain, m.sweep, m.weave)),
    (66, "Firestorm", ("red", "white"), (m.star_strobe, m.scissor, m.ladder, m.pinwheel)),
    (80, "Embers climb", ("yellow", "purple"), (m.bloom, m.orbit, m.iris)),
    (90, "Dawn", ("blue", "cyan"), (m.twin, m.rails)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    28: ("lines", m.BLADES, m.pinwheel, "Flame takes"),
    40: ("arcs", m.SUN, m.bloom, "Dawn through ash"),
    66: ("arcs", m.SUN, m.fan_scan, "Wind shift"),
}
DROPS = tuple(HITS)
PEAK = 66

# First bar, spacing in bars, successive drawings.
STORY = (
    (1, 1, "wind_flame wind_flame wind_flame wind_flame"),
    (11, 1, "speaker speaker wave"),
    (22, 1, "wind_flame wind_flame wind_flame wind_flame"),
    (29, 1, "wind_flame wind_flame wind_flame wind_flame"),
    (44, 1, "sun sun birds"),
    (60, 1, "wind_flame wind_flame wind_flame wind_flame"),
    (68, 1, "wind_flame wind_flame wind_flame wind_flame"),
    (84, 1, "sparkles sparkle sun"),
)
CARDS = (
    (0, "WILDFIRE"),
    (94, "FUZION"),
    (96, "ZELI"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (6.58, "speaker", 0),
    (20.12, "wave", 1),
    (28.42, "eye", 2),
    (33.37, "dizzy", 2),
    (39.47, "spiral", 5),
    (47.34, "bubble", -1),
    (53.06, "wind_flame", 5),
    (60.62, "question", 6),
    (70.27, "stopwatch", 3),
    (73.49, "eye", 3),
    (84.06, "sun", 2),
    (87.66, "compass", 4),
    (98.43, "eyes", 2),
    (101.94, "question", 3),
    (110.1, "bolt", 5),
    (118.58, "bubble", -1),
    (123.34, "wind_flame", 6),
    (131.9, "question", -1),
    (140.24, "stopwatch", 4),
    (145.58, "eyes", 3),
    (155.12, "sun", 2),
    (158.96, "birds", 4),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics))
