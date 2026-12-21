"""WANTED. A red scanner finds a face and puts it on a poster. The chase cuts
between headlights and bars before the target disappears into a flock. The
pickup to bar 30 is a real second attack half a beat ahead of the main kick."""

from .. import motion as m
from ._leftfield import Chart

TITLE = 'WANTED'
ARTIST = 'JeV'
AUDIO = "music/wanted.mp3"
DURATION = 118.587846
BPM = 170
BAR0 = 0
BAR = 240 / BPM
PEAK = 52
MOTIF = "crosshair"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Police sweep", "red blue", (m.sweep, m.fan_scan, m.scissor, m.curtain)),
    (8, "The poster", "white red", (m.cross_click, m.iris, m.twin)),
    (12, "Headlights", "red yellow", (m.rails, m.gate_rush, m.cross_click, m.star_chase)),
    (24, "Roadblock", "blue white", (m.lattice, m.ladder, m.scissor)),
    (30, "Escape lane", "yellow green", (m.fan_scan, m.pinwheel, m.rails, m.star_strobe, m.scissor)),
    (43, "Lock on", "red white", (m.sweep, m.orbit, m.iris)),
    (52, "Off the radar", "cyan white", (m.gate_rush, m.star_chase, m.fan_scan, m.pinwheel, m.tunnel)),
    (60, "Back streets", "purple red", (m.lattice, m.cross_click, m.rails)),
    (66, "Blind corner", "blue red", (m.weave, m.twin)),
    (68, "Open sky", "cyan yellow", (m.bloom, m.iris, m.orbit, m.star_chase, m.fan_scan)),
    (80, "Missing", "white blue", (m.twin, m.sweep)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (12, 0, m.WEDGES, m.rails),
    (30, -0.175, m.X, m.fan_scan),
    (52, -0.006, m.STAR12, m.gate_rush),
    (68, -0.01, m.STAR8, m.bloom),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (8, 'face_profile', 0),
    (13, 'car_front', 0),
    (14, 'car_front', 2),
    (17, 'road', 0),
    (19, 'race_car', 1),
    (21, 'crosshair', 1),
    (24, 'warning', 1),
    (25, 'iron_gate', 0),
    (26, 'iron_gate', 2),
    (33, 'steering_wheel', 2),
    (36, 'race_car', 3),
    (39, 'road_interchange', 1),
    (43, 'eye', 0),
    (44, 'eye', 2),
    (46, 'crosshair', 2),
    (49, 'padlock', 0),
    (54, 'crosshair', 3),
    (57, 'poof', 1),
    (61, 'footsteps', 0),
    (63, 'staggered_chevrons', 2),
    (65, 'car_front', 3),
    (71, 'wings', 1),
    (75, 'birds', 1),
    (79, 'crosshair', 0),
)
VOCALS = ()
TITLES = (
    (9, 'WANTED', 'crosshair', 0),
    (22, 'WANTED', 'headlines_front_page', 1),
    (48, 'WANTED', 'face_profile', 3),
    (59, 'WANTED', 'crosshair', 2),
    (77, 'WANTED', 'poof', 1),
)
KNOTS = (
    (16, 'badge'),
    (35, 'target'),
    (45, 'viewfinder'),
    (64, 'hexagon'),
    (76, 'echo'),
)
BUILTINS = (
    (40, 'a34'),
    (72, 'a6'),
)
LOOKS = (
    (0, 'haze:searchlights'),
    (2, 'haze:scanning_wall'),
    (4, 'haze:fan_swing'),
    (6, 'haze:scissor_planes'),
    (15, 'geo:horizon_grid_run'),
    (18, 'haze:gateway'),
    (27, 'geo:nested_squares'),
    (32, 'haze:beam_sweep'),
    (38, 'geo:target'),
    (47, 'geo:target_cool'),
    (56, 'geo:star_8_3'),
    (62, 'haze:triangle_corridor'),
    (70, 'haze:sunburst_breathe'),
    (78, 'geo:spiral_melt'),
)
CREDITS = (
    (81, 'JEV'),
    (82.5, 'WANTED'),
)

_chart = Chart("wanted", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Futural", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
