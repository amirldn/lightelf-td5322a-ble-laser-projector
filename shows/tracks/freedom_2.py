"""Freedom 2. Cold railings, a crown and a bright pair of wings.
The first verse taps on the bars. The hook opens the door twice, once
after each bass release, with a white flare when the last lock breaks."""

from .. import motion as m
from ._leftfield import Chart

TITLE = 'Freedom 2'
ARTIST = 'Kwengface, Joy Orbison, Overmono'
AUDIO = "music/freedom-2.mp3"
DURATION = 206.931338
BPM = 140
BAR0 = 0.205
BAR = 240 / BPM
PEAK = 80
MOTIF = "wings"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Locked", "blue white", (m.rails, m.lattice, m.cross_click)),
    (6, "Through the fence", "blue cyan", (m.scissor, m.ladder, m.curtain, m.fan_scan)),
    (16, "Footwork", "yellow white", (m.ladder, m.cross_click, m.rails, m.pinwheel)),
    (32, "First release", "red yellow", (m.star_chase, m.scissor, m.tunnel, m.gate_rush)),
    (40, "Flight", "cyan yellow", (m.bloom, m.orbit, m.fan_scan)),
    (48, "Phone call", "green white", (m.cross_click, m.lattice, m.iris, m.scissor)),
    (56, "Reprise", "red white", (m.ladder, m.rails, m.gate_rush)),
    (64, "Cell", "blue purple", (m.twin, m.lattice, m.curtain)),
    (72, "Changing", "white purple", (m.sweep, m.weave, m.gate_rush)),
    (80, "Breakout", "yellow cyan", (m.star_chase, m.pinwheel, m.rails, m.bloom, m.tunnel)),
    (88, "On the move", "white yellow", (m.ladder, m.scissor, m.cross_click, m.twin)),
    (96, "Feathers", "cyan white", (m.iris, m.fan_scan, m.orbit, m.sweep)),
    (104, "Second call", "green yellow", (m.weave, m.lattice, m.cross_click)),
    (112, "Free air", "white blue", (m.bloom, m.sweep, m.twin)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (16, 0, m.BARS, m.ladder),
    (32, 0, m.STAR8, m.gate_rush),
    (80, 0, m.STAR12, m.star_chase),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (0, 'iron_gate', 0),
    (1, 'iron_gate', 1),
    (2, 'padlock', 0),
    (4, 'wings', 0),
    (24, 'head_nod', 1),
    (28, 'mask', 2),
    (39, 'door', 2),
    (64, 'cage', 0),
    (65, 'cage', 2),
    (68, 'padlock', 1),
    (70, 'key', 1),
    (92, 'handshake', 1),
    (94, 'key', 2),
    (114, 'wings', 3),
)

# Seconds, accompanying drawing, pose and fingerprint of a word on the optional local page.
VOCALS = (
    (29.42, 'footsteps', 1, '78e75a25d80993a5'),
    (31.23, 'rain_pool', 1, '498f2648fe2e54f6'),
    (35.04, 'wings', 1, 'f6f3918986164de5'),
    (39.55, 'hand', 1, '04dedf8afeb8a417'),
    (44.93, 'crown', 1, '5abbe57460d3823b'),
    (51.4, 'gold_bar', 1, '18b1cb9d01d1298f'),
    (60.13, 'shooting_star', 1, '8b39ed188dbfe8dc'),
    (62.22, 'face_profile', 1, '215db504e513fdef'),
    (64.6, 'wristwatch', 1, 'ec97ec907e3fa333'),
    (70.36, 'wings', 1, 'ecdee7b6d1547319'),
    (72.58, 'airliner', 1, 'f6f3918986164de5'),
    (76.63, 'gamepad', 0, 'd76354d845789844'),
    (78.81, 'theatre_marquee', 1, '2c8ad082460ff265'),
    (81.86, 'footsteps', 1, '78e75a25d80993a5'),
    (85.4, 'smartphone', 1, '77877a6e15b4b85d'),
    (90.46, 'hands', 1, 'bb329f752d5953db'),
    (92.09, 'footsteps', 2, '9319d315c89a5df3'),
    (95.28, 'question', 2, '30e8a5e111cffb44'),
    (104.35, 'hands', 2, 'bb329f752d5953db'),
    (105.62, 'footsteps', 3, '9319d315c89a5df3'),
    (125.72, 'loose_knot', 1, '02c6b7ff31702751'),
    (130.76, 'palm', 1, '633c26ccc5b4eb6e'),
    (131.97, 'note', 1, '08d5f92ca9e9cecc'),
    (140.54, 'footsteps', 2, '78e75a25d80993a5'),
    (144.98, 'house', 2, '36e65c39f83b8df9'),
    (149.38, 'fingers', 2, '9d8b58ca2ffee771'),
    (154.14, 'hand', 2, '53c7e3bfe50d2301'),
    (166.36, 'wings', 3, 'ecdee7b6d1547319'),
    (168.54, 'airliner', 2, 'f6f3918986164de5'),
    (172.74, 'gamepad', 2, 'd76354d845789844'),
    (174.64, 'theatre_marquee', 2, '2c8ad082460ff265'),
    (177.79, 'footsteps', 3, '78e75a25d80993a5'),
    (181.71, 'smartphone', 3, '77877a6e15b4b85d'),
    (186.4, 'hands', 3, 'bb329f752d5953db'),
    (187.98, 'footsteps', 1, '9319d315c89a5df3'),
    (191.29, 'question', 1, '30e8a5e111cffb44'),
)
TITLES = (
    (5, 'FREEDOM 2', 'cage', 1),
    (71, 'FREEDOM 2', 'key', 2),
)
KNOTS = (
    (3, 'badge'),
    (22, 'target'),
    (67, 'hexagon'),
    (91, 'viewfinder'),
    (115, 'halo'),
)
BUILTINS = (
    (85, 'a10'),
    (112, 'a6'),
)
LOOKS = (
    (6, 'haze:scanning_wall'),
    (8, 'haze:ladder_climb'),
    (10, 'haze:scissor_planes'),
    (12, 'haze:ceiling_and_floor'),
    (33, 'haze:searchlights'),
    (56, 'geo:nested_hexagons'),
    (66, 'geo:nested_squares'),
    (69, 'haze:light_sheet_sweep'),
    (83, 'geo:star_9_4'),
    (93, 'geo:spirograph_8_3'),
    (104, 'haze:beam_sweep'),
)
CREDITS = (
    (116, 'KWENGFACE'),
    (117.1, 'JOY ORBISON'),
    (118.2, 'OVERMONO'),
    (119.4, 'FREEDOM 2'),
)

_chart = Chart("freedom-2", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Futural", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
