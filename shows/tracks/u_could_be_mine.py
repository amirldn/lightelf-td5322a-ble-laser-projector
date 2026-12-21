"""U Could Be Mine. A radio courtship. Two people search adjacent bands,
drift apart and snap into unison. The hook at 76.38 repeats exactly 80 s
later. Without timed text the words are phrase estimates within those bars,
including the parallel title refrain. The second hook opens into a dance."""

from .. import motion as m
from ._leftfield import Chart

TITLE = 'U Could Be Mine'
ARTIST = 'Douvelle19, Catching Cairo'
AUDIO = "music/u-could-be-mine.mp3"
DURATION = 215.431837
BPM = 132
BAR0 = 0.015
BAR = 240 / BPM
PEAK = 86
MOTIF = "heart"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Between stations", "blue cyan", (m.sweep, m.weave, m.twin, m.curtain)),
    (10, "A voice", "purple white", (m.orbit, m.twin, m.iris)),
    (18, "Turning the dial", "red purple", (m.cross_click, m.pinwheel, m.sweep, m.star_chase)),
    (26, "Chase", "yellow cyan", (m.gate_rush, m.ladder, m.rails)),
    (34, "Searching", "purple blue", (m.weave, m.iris, m.bloom)),
    (42, "On the air", "red white", (m.twin, m.fan_scan, m.star_chase, m.pinwheel, m.orbit)),
    (50, "Transmission", "cyan purple", (m.tunnel, m.weave, m.bloom)),
    (58, "Dead zone", "blue white", (m.sweep, m.curtain)),
    (62, "New signal", "cyan yellow", (m.fan_scan, m.lattice, m.orbit, m.iris)),
    (70, "Moving again", "red yellow", (m.scissor, m.ladder, m.rails)),
    (78, "Harmonics", "blue purple", (m.gate_rush, m.iris, m.weave)),
    (86, "Unison", "red white", (m.star_chase, m.bloom, m.orbit, m.pinwheel, m.fan_scan)),
    (94, "Partners", "purple yellow", (m.twin, m.scissor, m.weave, m.sweep)),
    (102, "Two to one", "cyan white", (m.bloom, m.curtain, m.orbit)),
    (110, "Sign off", "blue cyan", (m.iris, m.twin)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (18, 0, m.STAR8, m.cross_click),
    (42, 0, m.STAR12, m.twin),
    (62, 0, m.FAN5, m.fan_scan),
    (86, 0, m.STAR12, m.bloom),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (0, 'headphones', 0),
    (1, 'ear', 0),
    (12, 'lips', 1),
    (13, 'head_nod', 1),
    (21, 'heart', 0),
    (23, 'hand', 1),
    (30, 'heart_arrow', 2),
    (33, 'crosshair', 1),
    (36, 'thinking_head', 0),
    (43, 'heart', 1),
    (47, 'heart', 2),
    (51, 'headphones', 2),
    (54, 'heart', 3),
    (58, 'battery', 0),
    (59, 'battery', 2),
    (64, 'runner', 1),
    (65, 'runner', 2),
    (67, 'stopwatch', 2),
    (74, 'dice', 2),
    (77, 'crosshair', 2),
    (87.75, 'heart', 3),
    (91, 'touch', 1),
    (95, 'couple', 1),
    (99, 'couple', 2),
    (104, 'embrace', 2),
    (106, 'heart_in_hands', 1),
    (110, 'headphones', 1),
    (112, 'ear', 0),
    (113, 'heart', 0),
)

# Seconds, accompanying drawing, pose and fingerprint of a word on the optional local page.
VOCALS = (
    (18.3, 'ear', 1, '3e612530f0546184'),
    (21.22, 'face_profile', 1, '215db504e513fdef'),
    (28.44, 'wristwatch', 1, '4f618185f2ea5253'),
    (34.2, 'dancer', 1, 'fa865b0f430f4527'),
    (37.31, 'record', 1, 'ac6f9081e01a007d'),
    (46.8, 'dice', 1, 'f56bf468a4e106f1'),
    (50.17, 'thermometer', 2, '9c9c9149fd636b64'),
    (56.46, 'crosshair', 1, '3dc0db889344edf0'),
    (67.03, 'heart', 1, 'e5558063d447a246'),
    (68.26, 'ecg', 1, 'c77d231aa6d343b0'),
    (71.98, 'heart', 2, 'e5558063d447a246'),
    (80.7, 'embrace', 1, 'e5558063d447a246'),
    (88.01, 'heart_arrow', 1, 'e5558063d447a246'),
    (95.26, 'couple', 0, 'e5558063d447a246'),
    (102.53, 'heart', 2, 'e5558063d447a246'),
    (125.69, 'stopwatch', 2, '5888675d99b95617'),
    (136.41, 'crosshair', 2, '3dc0db889344edf0'),
    (147.03, 'heart', 3, 'e5558063d447a246'),
    (148.26, 'ecg', 2, 'c77d231aa6d343b0'),
    (151.98, 'couple', 2, 'e5558063d447a246'),
    (160.7, 'embrace', 2, 'e5558063d447a246'),
    (168.01, 'heart_arrow', 2, 'e5558063d447a246'),
    (175.26, 'heart_in_hands', 3, 'e5558063d447a246'),
    (182.53, 'heart', 3, 'e5558063d447a246'),
)
TITLES = (
    (32, 'U COULD', 'headphones', 2),
    (76, 'U COULD', 'headphones', 3),
    (108, 'BE MINE', 'couple', 2),
)
KNOTS = (
    (24, 'pair'),
    (35, 'halo'),
    (53, 'hexagon'),
    (66, 'target'),
    (73, 'viewfinder'),
    (93, 'diamond'),
)
BUILTINS = (
    (49, 'a26'),
    (71, 'a42'),
    (97, 'b3'),
)
LOOKS = (
    (2, 'haze:liquid_sky'),
    (4, 'haze:rolling_swell'),
    (6, 'haze:double_helix'),
    (8, 'haze:light_sheet_sweep'),
    (22, 'geo:waves_flow'),
    (34, 'geo:infinity'),
    (55, 'geo:trefoil'),
    (63, 'geo:atom'),
    (68, 'geo:lissajous_knot'),
    (78, 'haze:helix_storm'),
    (87, 'haze:portal'),
    (90, 'geo:infinity_flip'),
    (94, 'geo:rose_5'),
    (103, 'geo:cinquefoil'),
    (107, 'haze:sunburst_breathe'),
    (109, 'geo:spiral_melt'),
)
CREDITS = (
    (114, 'DOUVELLE19'),
    (115.4, 'CATCHING CAIRO'),
    (117, 'U COULD BE MINE'),
)

_chart = Chart("u-could-be-mine", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Script", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    # Fast alternating bars between the two vocal pictures, like a tuning dial.
    scan = m.busy(m.pinwheel(m.RED, m.WHITE, 3), "flip")[:8]
    replies = ((19.5, "Radio · sweep back", scan, 2),)
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS, replies)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
