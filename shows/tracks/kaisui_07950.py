"""07950. A rotary dial becomes a city switchboard. Half a number, a wait,
a cross-connection. The landline and mobile finally ring together. Rising
noise precedes both connections by a third of a second. Wait for the kick."""

from .. import motion as m
from ._leftfield import Chart

TITLE = '07950'
ARTIST = 'Kaisui, Pj Statham'
AUDIO = "music/kaisui-07950.mp3"
DURATION = 236.564898
BPM = 138
BAR0 = 0.01
BAR = 240 / BPM
PEAK = 96
MOTIF = "telephone"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Trunk line", "cyan green", (m.rails, m.gate_rush, m.curtain, m.ladder)),
    (8, "Signal", "green yellow", (m.cross_click, m.orbit, m.pinwheel)),
    (16, "Dialling", "white blue", (m.orbit, m.iris, m.twin)),
    (24, "Ringing out", "cyan blue", (m.bloom, m.sweep, m.lattice)),
    (32, "First connection", "green white", (m.pinwheel, m.ladder, m.fan_scan, m.twin, m.scissor)),
    (48, "Switchboard", "purple white", (m.star_chase, m.lattice, m.weave, m.rails, m.gate_rush)),
    (64, "Crossed wires", "yellow red", (m.cross_click, m.orbit, m.scissor, m.pinwheel)),
    (78, "Busy tone", "red white", (m.twin, m.ladder)),
    (88, "Redial", "blue cyan", (m.iris, m.sweep, m.gate_rush)),
    (96, "Both lines open", "green cyan", (m.star_chase, m.pinwheel, m.tunnel, m.scissor, m.bloom)),
    (112, "Conversation", "purple yellow", (m.twin, m.orbit, m.weave, m.curtain)),
    (128, "Hang up", "cyan white", (m.ladder, m.rails)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (8, 0, m.FAN5, m.cross_click),
    (32, 0, m.STAR8, m.pinwheel),
    (48, 0, m.BARS, m.lattice),
    (96, -0.01, m.STAR12, m.star_chase),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (9, 'telephone', 0),
    (10, 'telephone', 2),
    (12, 'ear', 1),
    (16, 'fingers', 0),
    (22, 'telephone', 1),
    (24, 'wristwatch', 0),
    (25, 'wristwatch', 2),
    (29, 'telephone', 3),
    (34, 'ear', 1),
    (38, 'smartphone', 1),
    (42, 'bubble', 1),
    (45, 'telephone', 2),
    (50, 'headphones', 2),
    (52, 'staggered_chevrons', 1),
    (55, 'telephone', 1),
    (59, 'tunnel', 3),
    (62, 'smartphone', 3),
    (64, 'crossroads', 1),
    (68, 'loose_knot', 0),
    (69, 'loose_knot', 2),
    (72, 'unravel', 1),
    (74, 'telephone', 3),
    (78, 'exclaim', 1),
    (80, 'hourglass', 0),
    (81, 'hourglass', 2),
    (84, 'wall_clock', 2),
    (87, 'hand', 1),
    (93, 'telephone', 2),
    (98, 'telephone', 3),
    (101, 'smartphone', 2),
    (106, 'headphones', 3),
    (109, 'handshake', 2),
    (112, 'lips', 2),
    (114, 'ear', 1),
    (117, 'lips', 1),
    (121, 'ear', 2),
    (124, 'telephone', 2),
    (129, 'hand', 2),
    (131, 'telephone', 0),
)
VOCALS = ()
TITLES = (
    (14, '07950', 'telephone', 1),
    (17, '0', 'fingers', 1),
    (18, '07', 'fingers', 2),
    (19, '079', 'fingers', 3),
    (20, '0795', 'fingers', 4),
    (21, '07950', 'fingers', 5),
    (36, '07950', 'smartphone', 3),
    (58, '07950', 'telephone', 3),
    (76, '07950', 'exclaim', 1),
    (88, '07', 'smartphone', 1),
    (90, '950', 'smartphone', 2),
    (92, '07950', 'telephone', 1),
    (103, '07950', 'telephone', 2),
    (126, '07950', 'telephone', 3),
)
KNOTS = (
    (11, 'target'),
    (26, 'halo'),
    (41, 'pair'),
    (60, 'echo'),
    (66, 'hexagon'),
    (83, 'roundel'),
    (116, 'badge'),
    (128, 'echo'),
)
BUILTINS = (
    (39, 'b1'),
    (56, 'b11'),
    (70, 'a41'),
    (118, 'a50'),
)
LOOKS = (
    (0, 'haze:gateway'),
    (2, 'haze:ladder_climb'),
    (4, 'haze:ceiling_and_floor'),
    (5.5, 'haze:beam_sweep'),
    (13, 'geo:target'),
    (15, 'geo:spiral'),
    (23, 'geo:infinity'),
    (27, 'geo:spiral_melt'),
    (35, 'haze:corkscrew'),
    (44, 'geo:atom'),
    (51, 'haze:harp_sweep'),
    (54, 'geo:nested_squares'),
    (61, 'geo:moire'),
    (65, 'haze:double_helix'),
    (73, 'geo:lissajous_knot'),
    (79, 'geo:waves_flow'),
    (82, 'geo:spiral_melt'),
    (86, 'geo:target_cool'),
    (91, 'haze:beam_vortex'),
    (100, 'geo:star_9_4'),
    (104, 'haze:portal'),
    (110, 'haze:helix_storm'),
    (115, 'geo:lissajous_5_4'),
    (123, 'geo:infinity_flip'),
    (127, 'haze:liquid_sky'),
    (130, 'geo:waves_flow'),
)
CREDITS = (
    (132, 'KAISUI'),
    (133.33, 'PJ STATHAM'),
    (134.66, '07950'),
)

_chart = Chart("kaisui-07950", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Futural", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
