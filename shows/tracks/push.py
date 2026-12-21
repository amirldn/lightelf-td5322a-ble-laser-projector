"""Push by Skrillex, Hamdi, Taichu, Contra, OFFAIAH.

Kicks start 24 ms beyond a zero-origin grid at 18, 42, 62, 82 and 98.
The first cuts around 26, 50 and 90 snap back at the same phase. Short
asides are timed separately. The title command becomes a sliding piston.
Blue arrows retract and red plates advance, alternating on the short calls.
A wall of green dancers displaces the piston during the bilingual middle.
The return throws a spectrum through the gates once. Credit cards are split
between the opening commands and the release tail.
"""

from .. import icons, motion as m
from . import _club

TITLE = 'Push'
ARTIST = 'Skrillex, Hamdi, Taichu, Contra, OFFAIAH'
AUDIO = "music/push.mp3"
DURATION = 185.286531
BPM, BAR0 = 140, 0.024
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def club_piston(k):
    """A pleated bellows drives a wide piston towards a fixed stop."""
    x = (-30, 10, 36, 64)[k]
    return [(0, [(-86,-51),(-86,51)]),
            (1, [(-86+(x+86)*i/8,31*(-1)**i) for i in range(9)]),
            (0, [(x,-64),(x,64),(x+12,64),(x+12,-64),(x,-64)]),
            (1, [(92,-76),(92,76)])]


MOTIF = "club_piston"
icons.add({MOTIF: icons.Icon(club_piston, 4, {11: 50}, club_piston.__doc__)})

ACTS = (
    (0, "At rest", ("blue", "white"), (m.rails, m.twin, m.scissor)),
    (8, "Compression", ("red", "blue"), (m.cross_click, m.gate_rush, m.ladder)),
    (18, "First thrust", ("red", "white"), (m.gate_rush, m.scissor, m.fan_scan)),
    (26, "Retraction", ("blue", "cyan"), (m.tunnel, m.rails, m.curtain)),
    (34, "Floor answers", ("green", "yellow"), (m.weave, m.orbit, m.lattice)),
    (42, "Hard stop", ("red", "white"), (m.star_strobe, m.ladder, m.gate_rush)),
    (50, "Wall of dancers", ("yellow", "red"), (m.fan_scan, m.pinwheel, m.scissor)),
    (58, "Call across the room", ("purple", "blue"), (m.twin, m.curtain, m.rails)),
    (62, "Floor takes over", ("green", "yellow"), (m.orbit, m.fan_scan, m.iris)),
    (74, "Pump builds", ("blue", "white"), (m.scissor, m.ladder, m.gate_rush)),
    (82, "Blowout", ("white", "red"), (m.cross_click, m.star_chase, m.fan_scan)),
    (90, "Return stroke", ("blue", "white"), (m.tunnel, m.rails, m.scissor)),
    (98, "Extra pressure", ("red", "cyan"), (m.pinwheel, m.lattice, m.gate_rush)),
    (106, "Tail", ("cyan", "white"), (m.twin, m.rails)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
HITS = {
    18: ("lines", m.WEDGES, m.gate_rush, "Ram"),
    26: ("lines", m.BLADES, m.scissor, "Reverse"),
    42: ("lines", m.STAR8, m.fan_scan, "Thrust"),
    50: ("lines", m.FAN5, m.ladder, "Sideways"),
    62: ("arcs", m.SWIRL, m.orbit, "Dance break"),
    82: ("lines", m.BLADES, m.star_chase, "Cylinder bursts"),
    90: ("lines", m.SHARDS, m.tunnel, "Pull back"),
    98: ("arcs", m.STAR_RING, m.pinwheel, "Release"),
}
DROPS = tuple(HITS)
PEAK = 82

# First bar, spacing in bars, successive drawings.
STORY = (
    (2, 1, "club_piston club_piston club_piston club_piston"),
    (20, 1, "club_piston club_piston club_piston club_piston"),
    (52, 1, "dancer dancer dancer"),
    (63, 1, "dancefloor dancefloor dancefloor"),
    (84, 1, "club_piston club_piston club_piston club_piston"),
)
CARDS = (
    (0, "PUSH"),
    (5, "SKRILLEX"),
    (9, "HAMDI"),
    (13, "TAICHU"),
    (104, "CONTRA"),
    (106, "OFFAIAH"),
)

# Time in the cut, drawing, optional word index in the corresponding private line.
VOICE = (
    (0.04, "club_piston", 0),
    (1.05, "hand", 0),
    (3.11, "club_piston", 2),
    (4.78, "arrow", 2),
    (6.55, "club_piston", 2),
    (8.69, "hand", 0),
    (9.94, "runner", None),
    (11.49, "arrow", 2),
    (13.52, "club_piston", 2),
    (15.37, "hands", 0),
    (16.75, "runner", None),
    (18.56, "rope", 2),
    (20.33, "club_piston", 2),
    (22.46, "hand", 0),
    (23.74, "runner", None),
    (25.53, "arrow", 2),
    (27.34, "club_piston", 2),
    (29.1, "hands", 0),
    (30.4, "club_piston", 2),
    (32.21, "arrow", None),
    (33.82, "club_piston", None),
    (35.73, "hand", 0),
    (37.29, "club_piston", 2),
    (39.08, "rope", None),
    (40.67, "club_piston", None),
    (42.45, "hands", 0),
    (44.3, "club_piston", 2),
    (45.94, "arrow", None),
    (47.44, "club_piston", None),
    (49.36, "hand", 0),
    (51.19, "club_piston", 2),
    (52.78, "rope", None),
    (54.51, "club_piston", None),
    (57.5, "runner", 2),
    (59.07, "dancer", 2),
    (62.25, "dancer", 4),
    (64.69, "runner", 2),
    (66.7, "rope", 2),
    (68.53, "club_piston", 2),
    (71.7, "club_piston", 2),
    (73.36, "arrow", 2),
    (74.99, "club_piston", 2),
    (78.58, "hand", 2),
    (80.39, "rope", 2),
    (81.95, "hands", 2),
    (85.3, "club_piston", 2),
    (85.81, "runner", 2),
    (87.3, "dancer", 1),
    (89.02, "dancer", None),
    (90.33, "dancefloor", None),
    (92.2, "club_piston", 2),
    (92.84, "runner", 2),
    (94.15, "dancer", 1),
    (95.7, "dancer", None),
    (97.32, "dancefloor", None),
    (99.63, "shock", 2),
    (102.86, "speaker", 1),
    (104.42, "hand", 0),
    (105.56, "runner", 2),
    (106.9, "dancer", 2),
    (110.4, "dancer", 4),
    (113.86, "dancefloor", 2),
    (117.29, "dancefloor", 4),
    (121.4, "rope", 2),
    (123.25, "club_piston", 2),
    (126.65, "club_piston", 2),
    (128.15, "arrow", 2),
    (130.04, "club_piston", 2),
    (133.44, "hands", 2),
    (134.99, "rope", 2),
    (137.14, "hand", 2),
    (138.71, "bubble", 0),
    (140.47, "club_piston", 2),
    (140.72, "runner", 2),
    (142.12, "dancer", 1),
    (143.65, "dancer", None),
    (145.07, "dancefloor", None),
    (147.17, "club_piston", 2),
    (147.8, "runner", 2),
    (149.08, "dancer", 1),
    (150.42, "dancer", None),
    (151.93, "dancefloor", None),
    (154.18, "club_piston", 2),
    (155.69, "arrow", None),
    (157.21, "club_piston", None),
    (159.1, "hands", 0),
    (160.96, "club_piston", 2),
    (162.53, "rope", None),
    (164.17, "club_piston", None),
    (166.72, "hand", 0),
    (167.46, "club_piston", 2),
    (169.25, "arrow", None),
    (171.18, "club_piston", None),
    (172.97, "hands", 0),
    (174.76, "club_piston", 2),
    (176.17, "rope", None),
    (177.96, "club_piston", None),
    (179.82, "hand", 0),
)


BREAKS = (19, 21, 27, 30, 43, 45, 51, 54, 63, 65, 83, 84, 87, 91, 95, 99, 102)


CUTS = (
    (8, 1.875, m.gate_rush),
    (10, 1.5, m.rails),
    (14, 1.75, m.scissor),
    (16, 2.25, m.cross_click),
)


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return _club.report(AUDIO, VOICE, lyrics, words)


def cues(lyrics=None):
    return _club.perform(GRID, bar, DURATION - 0.25, CARDS, ACTS, HITS, PEAK, STORY, VOICE,
                         _club.words(AUDIO, lyrics), BREAKS, CUTS)
