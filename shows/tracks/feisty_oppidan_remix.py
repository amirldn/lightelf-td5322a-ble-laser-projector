"""..FEISTY (Oppidan remix) by Oppidan, Fred again.., BIA.

A runway shot at 115 bpm. The low end returns on 12, 20 and 36, then
comes in three quarters of a beat before 60. The floor restarts on 68, one bar
earlier than the automatic marker. The cyan viewfinder opens onto a gold
runway. A snapped shutter cuts to violet poses. The long vocal break winds
the film back, and the white flash at the return spills into colour.
Untimed lyric page. Opening calls follow the measured midband accents,
later phrases are estimates on the refrain grid.
"""

from .. import icons, motion as m
from . import _club

TITLE = '..FEISTY (Oppidan remix)'
ARTIST = 'Oppidan, Fred again.., BIA'
AUDIO = "music/feisty-oppidan-remix.mp3"
DURATION = 161.739116
BPM, BAR0 = 115, 0.003
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def fashion_camera(k):
    """A viewfinder zooms in and the flash extends above the lens."""
    r = 16 + 7*k
    return [(0, [(-88,48),(-52,48),(-42,65),(-12,65),(0,48),(88,48),(88,-60),(-88,-60),(-88,48)]),
            (1, [(r,-5),(r*.7,r*.7-5),(0,r-5),(-r*.7,r*.7-5),(-r,-5),(-r*.7,-r*.7-5),
                 (0,-r-5),(r*.7,-r*.7-5),(r,-5)]),
            (1, [(48,56),(32-k*6,74+k*5)]), (1, [(63,56),(74+k*6,72+k*7)])]


MOTIF = "fashion_camera"
icons.add({MOTIF: icons.Icon(fashion_camera, 4, {11: 50}, fashion_camera.__doc__)})

ACTS = (
    (0, "Focus", ("cyan", "white"), (m.iris, m.twin, m.weave)),
    (4, "Runway", ("yellow", "white"), (m.fan_scan, m.rails, m.ladder)),
    (12, "Poses", ("purple", "cyan"), (m.cross_click, m.scissor, m.iris)),
    (20, "Walk", ("yellow", "red"), (m.lattice, m.gate_rush, m.pinwheel)),
    (28, "Stills", ("white", "red"), (m.star_strobe, m.iris, m.scissor)),
    (36, "Lights chase", ("purple", "white"), (m.fan_scan, m.tunnel, m.orbit)),
    (44, "Rewind", ("blue", "purple"), (m.curtain, m.twin, m.weave)),
    (52, "The camera turns", ("cyan", "white"), (m.rails, m.sweep, m.ladder)),
    (60, "Flash", ("white", "red"), (m.star_chase, m.pinwheel, m.fan_scan)),
    (68, "Exit", ("yellow", "purple"), (m.orbit, m.gate_rush, m.bloom)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    12: ("lines", m.STAR8, m.iris, "First flash"),
    20: ("lines", m.DIAMOND, m.ladder, "Catwalk"),
    36: ("arcs", m.IRIS, m.cross_click, "Shutter"),
    59.8125: ("arcs", m.BLOOM, m.star_strobe, "Flashbulbs"),
    68: ("lines", m.WEDGES, m.fan_scan, "Exit lights"),
}
DROPS = tuple(HITS)
PEAK = 59.8125

# First bar, spacing in bars, successive drawings.
STORY = (
    (5, 1, "fashion_camera fashion_camera fashion_camera fashion_camera"),
    (16, 1, "dancer dancer person"),
    (31, 1, "fashion_camera fashion_camera fashion_camera fashion_camera"),
    (45, 1, "eye eye eyes eyes"),
    (61, 2, "fashion_camera fashion_camera fashion_camera fashion_camera"),
)
CARDS = (
    (0, "FEISTY"),
    (72, "OPPIDAN"),
    (74, "FRED AGAIN.."),
    (76, "BIA"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (0.43, "bubble", 0),
    (1.331, "bubble", 1),
    (2.375, "fashion_camera", 1),
    (4.462, "sparkle", 2),
    (6.549, "sparkles", 1),
    (7.853, "bolt", 1),
    (9.706, "stopwatch", 1),
    (11.784, "person", 1),
    (13.897, "shock", 2),
    (15.975, "fashion_camera", 2),
    (18.026, "eye", 2),
    (20.113, "fashion_camera", 0),
    (22.2, "eyes", 2),
    (24.287, "fashion_camera", 0),
    (25.143, "dizzy", 0),
    (27.23, "hand", 1),
    (29.317, "dancer", 0),
    (31.404, "hands", 1),
    (33.491, "dizzy", 0),
    (35.578, "hand", 1),
    (37.665, "dancer", 0),
    (39.752, "hands", 1),
    (41.839, "fashion_camera", 1),
    (43.926, "sparkle", 2),
    (46.013, "sparkles", 1),
    (48.1, "bolt", 1),
    (50.187, "stopwatch", 1),
    (52.274, "person", 1),
    (54.361, "shock", 2),
    (56.448, "sun", None),
    (58.535, "fashion_camera", 2),
    (60.622, "fashion_camera", 2),
    (62.709, "fashion_camera", 2),
    (64.796, "fashion_camera", 2),
    (66.883, "exclaim", None),
    (68.97, "dizzy", 0),
    (71.057, "hand", 1),
    (73.143, "dancer", 0),
    (75.23, "hands", 1),
    (77.317, "dizzy", 0),
    (79.404, "hand", 1),
    (81.491, "dancer", 0),
    (83.578, "hands", 1),
    (85.665, "dizzy", 0),
    (87.752, "hand", 1),
    (89.839, "dancer", 0),
    (91.926, "hands", 1),
    (94.013, "dizzy", 0),
    (96.1, "hand", 1),
    (98, "eye", 0),
    (99.71, "eyes", 0),
    (102.16, "bolt", None),
    (104.95, "person", 0),
    (107, "bubble", 0),
    (109, "sparkle", 0),
    (111, "shock", -1),
    (113.2, "shock", 4),
    (115.1, "skull", 4),
    (117.2, "skull", 3),
    (119.4, "question", 0),
    (121.5, "question", 0),
    (122.7, "bubble", 0),
    (124.9, "question", 0),
)


BREAKS = (13, 16, 22, 26, 37, 42, 62, 64, 69)


CUTS = (
    (28, 2.125, m.star_strobe),
    (29, 2.125, m.iris),
    (30, 2.125, m.cross_click),
    (31, 2.125, m.star_strobe),
    (32, 2.125, m.iris),
    (33, 2.125, m.scissor),
    (34, 2.125, m.cross_click),
    (61, 2.125, m.star_strobe),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics), BREAKS, CUTS)
