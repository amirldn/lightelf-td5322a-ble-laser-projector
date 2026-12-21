"""I Don't Care by Chimpo, Salo.

The sub arrives on bar 32 at 170 bpm. A 48-bar form is audible
in the matching drum envelopes at 32 and 80 and the nearly identical
sixteen-bar refrains at 64, 112 and 160. The last two clean stops and
restarts are 128 and 176. Blue fingers hold a knot. On each refrain
a gold path forks, its arrows separating until the hands let go.
A red siren breaks the argument. One full-colour escape at the last restart.
The lyric page has no timestamps. Verse lines and their echoes are divided
over the corresponding phrase blocks, so their placement is approximate.
"""

from .. import icons, motion as m
from . import _club

TITLE = "I Don't Care"
ARTIST = 'Chimpo, Salo'
AUDIO = "music/i-dont-care.mp3"
DURATION = 299.294127
BPM, BAR0 = 170, 0.007
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def path_fork(k):
    """The branches of a road sign bend out, then point opposite ways."""
    spread = 27 + 18*k
    out = [(0, [(0,-88),(0,0)])]
    for d in (-1, 1):
        out += [(int(d > 0), [(0,0),(spread*d,70),((spread-21)*d,64)]),
                (int(d > 0), [(spread*d,70),((spread+4)*d,48)])]
    return out


MOTIF = "path_fork"
icons.add({MOTIF: icons.Icon(path_fork, 4, {11: 50}, path_fork.__doc__)})

ACTS = (
    (0, "Loose thread", ("blue", "cyan"), (m.twin, m.sweep, m.weave)),
    (16, "Tangled", ("purple", "white"), (m.iris, m.curtain, m.ladder)),
    (24, "Tightening", ("cyan", "white"), (m.scissor, m.rails, m.tunnel)),
    (32, "Call", ("cyan", "blue"), (m.gate_rush, m.scissor, m.cross_click, m.ladder)),
    (48, "Echo", ("purple", "cyan"), (m.weave, m.orbit, m.fan_scan)),
    (64, "Two paths", ("yellow", "white"), (m.fan_scan, m.lattice, m.iris)),
    (80, "Refusal", ("purple", "red"), (m.pinwheel, m.rails, m.curtain)),
    (96, "Pull back", ("red", "blue"), (m.gate_rush, m.scissor, m.twin)),
    (112, "Fork again", ("yellow", "red"), (m.cross_click, m.orbit, m.iris)),
    (128, "Alarm", ("red", "white"), (m.star_strobe, m.ladder, m.gate_rush)),
    (144, "Unwind", ("purple", "red"), (m.scissor, m.lattice, m.star_chase)),
    (160, "Last question", ("yellow", "white"), (m.fan_scan, m.iris, m.bloom)),
    (176, "Escape", ("white", "cyan"), (m.gate_rush, m.star_chase, m.orbit, m.ladder)),
    (192, "Open road", ("cyan", "blue"), (m.rails, m.weave, m.twin)),
    (204, "Credits", ("blue", "white"), (m.twin, m.curtain)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    32: ("lines", m.X, m.scissor, "Knot closes"),
    128: ("lines", m.BLADES, m.gate_rush, "Cut the cord"),
    176: ("lines", m.Y3, m.fan_scan, "Road opens"),
}
DROPS = tuple(HITS)
PEAK = 176

# First bar, spacing in bars, successive drawings.
STORY = (
    (2, 1, "rope rope rope rope"),
    (10, 1, "hand hands touch hand"),
    (18, 2, "path_fork path_fork path_fork path_fork"),
    (26, 1, "rope rope rope"),
    (34, 2, "hand hands touch"),
    (42, 2, "path_fork path_fork path_fork path_fork"),
    (53, 2, "person stranger question"),
    (65, 1, "path_fork path_fork path_fork path_fork"),
    (74, 1, "path_fork path_fork path_fork path_fork"),
    (83, 2, "rope rope rope rope"),
    (95, 2, "hand hands touch"),
    (102, 1, "path_fork path_fork path_fork path_fork"),
    (113, 1, "path_fork path_fork path_fork path_fork"),
    (120, 1, "ecg ecg ecg"),
    (130, 1, "bolt shock exclaim"),
    (137, 1, "unravel unravel unravel unravel"),
    (146, 2, "dizzy spiral dizzy spiral"),
    (154, 1, "hand hands touch"),
    (161, 1, "path_fork path_fork path_fork path_fork"),
    (170, 1, "path_fork path_fork path_fork path_fork"),
    (178, 1, "path_fork path_fork path_fork path_fork"),
    (184, 2, "runner runner runner runner"),
    (194, 2, "birds birds birds birds"),
)
CARDS = (
    (0, "I DON'T CARE"),
    (205, "CHIMPO"),
    (207, "SALO"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (45.183, "hand", 1),
    (48.007, "person", 2),
    (50.831, "hands", 2),
    (56.478, "hand", 1),
    (59.301, "rope", 2),
    (62.125, "trapped", 2),
    (67.772, "question", 1),
    (70.595, "path_fork", 2),
    (73.419, "pin", 2),
    (79.066, "eye", 1),
    (81.889, "hand", -1),
    (90.36, "question", -1),
    (96.007, "spiral", -1),
    (101.654, "bolt", -1),
    (107.301, "path_fork", -1),
    (112.948, "hand", 1),
    (115.772, "bubble", 2),
    (118.595, "hands", 2),
    (124.242, "question", 1),
    (127.066, "rope", -1),
    (129.889, "trapped", -1),
    (135.536, "touch", 1),
    (138.36, "rope", 2),
    (141.183, "hands", 2),
    (146.831, "question", 1),
    (149.654, "birds", -1),
    (158.125, "question", -1),
    (163.772, "spiral", -1),
    (169.419, "bolt", -1),
    (175.066, "path_fork", -1),
    (225.889, "question", -1),
    (231.536, "spiral", -1),
    (237.183, "bolt", -1),
    (242.831, "path_fork", -1),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics))
