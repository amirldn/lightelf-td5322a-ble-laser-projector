"""Bet You Didn't Need. A gold coin rolls from the scale to a broken
heart. Every throw costs another chip. The return is a three-throw stop
time figure on beat three, each with its own crash and air gap."""

from .. import motion as m
from ._leftfield import Chart

TITLE = "Bet You Didn't Need"
ARTIST = 'Daniel Allan, ARLO, fkblnde'
AUDIO = "music/bet-you-didnt-need.mp3"
DURATION = 174.518526
BPM = 135
BAR0 = 0
BAR = 240 / BPM
PEAK = 74.5
MOTIF = "dice"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Buy in", "yellow white", (m.twin, m.orbit, m.iris)),
    (8, "The table", "green cyan", (m.sweep, m.curtain, m.rails, m.fan_scan)),
    (16, "Weigh the odds", "yellow green", (m.cross_click, m.orbit, m.pinwheel)),
    (24, "First throw", "red yellow", (m.lattice, m.ladder, m.star_chase, m.gate_rush)),
    (32, "Hot streak", "yellow purple", (m.pinwheel, m.bloom, m.cross_click)),
    (40, "Losing chips", "green red", (m.weave, m.scissor, m.ladder)),
    (48, "Last hand", "red white", (m.cross_click, m.gate_rush, m.twin)),
    (56, "Nothing left", "blue purple", (m.sweep, m.twin, m.iris)),
    (64, "Out of time", "yellow blue", (m.lattice, m.rails, m.orbit)),
    (72, "One", "blue white", (m.ladder, m.iris)),
    (73, "Two", "purple yellow", (m.scissor, m.twin)),
    (74, "All in", "green yellow", (m.star_chase, m.pinwheel, m.tunnel, m.fan_scan, m.scissor)),
    (83, "Jackpot", "yellow white", (m.bloom, m.orbit, m.rails)),
    (91, "Cash out", "red yellow", (m.iris, m.cross_click, m.twin)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (24.5, -0.005, m.STAR8, m.lattice),
    (40, 0, m.WEDGES, m.scissor),
    (48.5, 0, m.X, m.cross_click),
    (72.5, 0, m.DIAMOND, m.iris),
    (73.5, 0, m.STAR8, m.twin),
    (74.5, 0, m.STAR12, m.star_chase),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (0, 'coin', 0),
    (1, 'coin', 1),
    (3, 'hand', 0),
    (4, 'dice', 1),
    (6, 'scales', 0),
    (16, 'scales', 1),
    (17, 'scales', 2),
    (19, 'gold_bar', 1),
    (21, 'dice', 2),
    (26, 'dice', 1),
    (28, 'coin', 2),
    (32, 'clover', 0),
    (35, 'dice', 2),
    (37, 'cash', 2),
    (42, 'flame', 1),
    (45, 'coin', 1),
    (46, 'coin', 0),
    (50, 'hand', 2),
    (53, 'heart', 0),
    (56, 'jigsaw_heart', 1),
    (57, 'jigsaw_heart', 2),
    (60, 'teardrop', 1),
    (62, 'heart_in_hands', 1),
    (64, 'hourglass', 0),
    (67, 'hourglass', 2),
    (69, 'dice', 0),
    (76, 'dice', 3),
    (79, 'clover', 1),
    (82, 'cash', 2),
    (86, 'coin', 3),
    (88, 'heart', 3),
    (91, 'handshake', 1),
    (93, 'coin', 0),
)
VOCALS = ()
TITLES = (
    (2, 'BET', 'coin', 0),
    (5, 'YOU', 'dice', 1),
    (18, 'DIDNT', 'scales', 2),
    (20, 'NEED', 'heart', 1),
    (30, 'BET', 'dice', 3),
    (43, 'BET', 'coin', 1),
    (51, 'YOU', 'scales', 2),
    (59, 'DIDNT', 'jigsaw_heart', 2),
    (61, 'NEED', 'heart', 3),
    (70, 'BET', 'dice', 3),
    (80, 'BET', 'dice', 2),
    (89, 'NEED', 'heart', 2),
)
KNOTS = (
    (7, 'badge'),
    (22, 'viewfinder'),
    (31, 'target'),
    (44, 'diamond'),
    (54, 'pair'),
    (65, 'halo'),
    (81, 'hexagon'),
    (90, 'roundel'),
)
BUILTINS = (
    (33, 'b11'),
    (84, 'b10'),
)
LOOKS = (
    (8, 'haze:light_sheet_sweep'),
    (10, 'haze:beam_sweep'),
    (12, 'haze:fan_swing'),
    (14, 'haze:ceiling_and_floor'),
    (27, 'geo:nested_squares'),
    (29, 'geo:cube'),
    (36, 'geo:spirograph_7_2'),
    (41, 'geo:star_9_4'),
    (52, 'haze:beam_vortex'),
    (55, 'geo:spiral_melt'),
    (58, 'geo:infinity'),
    (63, 'geo:infinity_flip'),
    (66, 'haze:breathing_cone'),
    (68, 'geo:target_cool'),
    (77, 'geo:star_8_3'),
    (83, 'geo:gem'),
    (87, 'geo:rose_5'),
    (92, 'geo:atom'),
)
CREDITS = (
    (94, 'DANIEL ALLAN'),
    (95, 'ARLO'),
    (96, 'FKBLNDE'),
    (97, 'BET YOU DIDNT NEED'),
)

_chart = Chart("bet-you-didnt-need", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Times Roman", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
