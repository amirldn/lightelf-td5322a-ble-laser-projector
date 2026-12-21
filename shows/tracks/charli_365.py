"""365. Acid green turns the calendar into a club stamp. Three rounds
of domestic scenes, phone and repeated gesture, then strip to a ticking
green clock. The extended instrumental after 155 s owns the only spectrum."""

from .. import motion as m
from ._leftfield import Chart

TITLE = '365'
ARTIST = 'Charli xcx'
AUDIO = "music/charli-365.mp3"
DURATION = 203.618299
BPM = 127.1
BAR0 = 0.175
BAR = 240 / BPM
PEAK = 82
MOTIF = "sun_calendar"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Stamp", "green white", (m.cross_click, m.iris)),
    (2, "Turnstiles", "green cyan", (m.lattice, m.fan_scan, m.weave, m.curtain)),
    (10, "Inside", "green white", (m.twin, m.cross_click, m.ladder, m.pinwheel)),
    (25, "Loop one", "green purple", (m.rails, m.gate_rush, m.orbit, m.star_chase)),
    (42, "Loop two", "yellow green", (m.scissor, m.twin, m.cross_click, m.fan_scan)),
    (58, "Last night", "white green", (m.iris, m.sweep, m.curtain)),
    (66, "Tick", "green blue", (m.ladder, m.twin, m.lattice, m.rails)),
    (74, "Wind up", "green white", (m.gate_rush, m.star_strobe, m.orbit)),
    (82, "All year", "green yellow", (m.star_chase, m.gate_rush, m.tunnel, m.star_strobe, m.pinwheel)),
    (90, "Overtime", "green cyan", (m.scissor, m.lattice, m.orbit, m.rails, m.star_strobe)),
    (99, "Morning", "white green", (m.sweep, m.twin, m.iris)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (2, 0, m.STAR8, m.fan_scan),
    (25, 0, m.WEDGES, m.rails),
    (42, 0, m.STAR12, m.cross_click),
    (82, -0.02, m.STAR12, m.gate_rush),
    (90, -0.02, m.PINWHEEL, m.scissor),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (17, 'hand', 1),
    (29, 'key', 2),
    (63, 'hand_mirror', 1),
    (65, 'hand', 3),
    (67, 'wall_clock', 0),
    (69, 'wall_clock', 1),
    (71, 'wall_clock', 2),
    (73, 'wall_clock', 3),
    (77, 'alarm_clock', 1),
    (79, 'alarm_clock', 2),
    (84, 'sun_calendar', 3),
    (87, 'dancer', 1),
    (92, 'dancefloor', 2),
    (96, 'sun_calendar', 2),
    (100, 'snooze', 1),
    (103, 'club_turnstile', 0),
)

# Seconds, accompanying drawing, pose and fingerprint of a word on the optional local page.
VOCALS = (
    (0.03, 'speaker', 1, 'eacf2d6268f85a23'),
    (20.14, 'dancefloor', 1, '57befefefd22cb67'),
    (21.96, 'house', 1, '3e83712a5c41abe1'),
    (23.05, 'sun_calendar', 1, '4e47eb5525df25f9'),
    (25.33, 'key', 1, '5ca24005b740717b'),
    (27.74, 'lion', 1, '3187959559981982'),
    (30.68, 'dancer', 1, '4e47eb5525df25f9'),
    (34.58, 'ponytail', 2, '3ba4bceecdd038ee'),
    (38.4, 'trampoline', 1, 'f8b3c726c4df49d1'),
    (40.25, 'telephone', 1, '83cf8b609de60036'),
    (42.67, 'crown', 1, '2871bff96f94bd45'),
    (50.25, 'repeat', 1, 'f920cc53a16501b7'),
    (52.21, 'club_turnstile', 2, '57befefefd22cb67'),
    (53.4, 'sun_calendar', 2, '4e47eb5525df25f9'),
    (60.66, 'dancer', 2, '4e47eb5525df25f9'),
    (65.35, 'thermometer', 1, '9c9c9149fd636b64'),
    (70.58, 'smartphone', 1, '83cf8b609de60036'),
    (74.88, 'record', 1, '9a0019c1917ae001'),
    (82.25, 'mirror_ball', 1, '57befefefd22cb67'),
    (83.69, 'sun_calendar', 3, '4e47eb5525df25f9'),
    (85.85, 'key', 3, '5ca24005b740717b'),
    (87.95, 'lion', 2, '3187959559981982'),
    (95.04, 'ponytail', 1, '3ba4bceecdd038ee'),
    (100.55, 'telephone', 3, '83cf8b609de60036'),
    (105.12, 'decks', 1, '9a0019c1917ae001'),
    (108.81, 'house', 3, '36e65c39f83b8df9'),
    (110.71, 'repeat', 3, 'f920cc53a16501b7'),
    (113.58, 'dancer', 3, '4e47eb5525df25f9'),
    (121.01, 'sun_calendar', 2, '4e47eb5525df25f9'),
    (125.85, 'repeat', 0, '1dd17190a2f26104'),
    (129.63, 'repeat', 1, '1dd17190a2f26104'),
    (133.38, 'repeat', 2, '1dd17190a2f26104'),
    (137.28, 'repeat', 3, '1dd17190a2f26104'),
    (139.14, 'speaker', 0, '1dd17190a2f26104'),
    (144.79, 'speaker', 2, '1dd17190a2f26104'),
)
TITLES = (
    (74.8, '3', 'sun_calendar', 1),
    (76, '6', 'sun_calendar', 2),
    (78, '5', 'sun_calendar', 3),
    (86, '365', 'sun_calendar', 2),
    (99, '365', 'sun_calendar', 0),
)
KNOTS = (
    (30, 'target'),
    (47, 'hexagon'),
    (54, 'diamond'),
    (62, 'pair'),
    (87.8, 'halo'),
    (98, 'viewfinder'),
)
BUILTINS = (
    (93, 'b8'),
    (101, 'a12'),
)
LOOKS = (
    (3, 'haze:scanning_wall'),
    (5, 'haze:scissor_planes'),
    (7, 'haze:laser_harp'),
    (9, 'haze:fan_swing'),
    (19, 'geo:target'),
    (51, 'geo:spiral_melt'),
    (56, 'geo:gem'),
    (61, 'geo:spiral'),
    (85, 'haze:beam_vortex'),
    (91, 'geo:horizon_grid_run'),
    (95, 'geo:moire_flip'),
    (97, 'geo:infinity_flip'),
)
CREDITS = (
    (104, 'CHARLI XCX'),
    (105.75, '365'),
)

_chart = Chart("charli-365", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Futural", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
