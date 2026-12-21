"""BLUH BLUH BLUH. A three-part interruption: mouth, speech balloon, horn.
Repeat the triplet against four, first dry, then with an answering speaker.
The two half-bar-early fills at 50.76 and 95.07 lead the second halves."""

from .. import motion as m
from ._leftfield import Chart

TITLE = 'BLUH BLUH BLUH'
ARTIST = '_BY.ALEXANDER'
AUDIO = "music/bluh-bluh-bluh.mp3"
DURATION = 140.307687
BPM = 130
BAR0 = 0
BAR = 240 / BPM
PEAK = 44
MOTIF = "lips"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Speaking in threes", "yellow white", (m.cross_click, m.twin, m.ladder)),
    (8, "Room tone", "cyan green", (m.curtain, m.sweep, m.fan_scan, m.scissor)),
    (16, "Open mic", "yellow red", (m.weave, m.iris)),
    (20, "Interruption", "red white", (m.pinwheel, m.gate_rush, m.star_strobe, m.fan_scan)),
    (27, "Echo box", "purple cyan", (m.lattice, m.rails, m.cross_click, m.tunnel)),
    (36, "Tape damage", "blue purple", (m.iris, m.scissor, m.curtain)),
    (44, "Feedback", "yellow purple", (m.star_chase, m.weave, m.orbit, m.pinwheel, m.fan_scan)),
    (51, "Overdub", "red cyan", (m.tunnel, m.rails, m.sweep, m.twin)),
    (60, "Playback", "blue green", (m.lattice, m.fan_scan, m.ladder)),
    (68, "Punchline", "yellow red", (m.star_strobe, m.cross_click, m.orbit)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (20, -0.01, m.STAR8, m.pinwheel),
    (27.5, -0.01, m.BOX, m.lattice),
    (44, -0.005, m.STAR12, m.star_chase),
    (51.5, -0.01, m.WEDGES, m.tunnel),
    (68, -0.01, m.SHARDS, m.cross_click),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (0, 'microphone', 0),
    (4, 'lips', 0),
    (5, 'lips', 2),
    (7, 'ear', 0),
    (16, 'singer', 0),
    (17, 'microphone', 1),
    (22, 'head_nod', 1),
    (24, 'speaker', 1),
    (29, 'ear', 2),
    (31, 'lips', 1),
    (32, 'bubble', 3),
    (33, 'megaphone', 2),
    (36, 'flip_cassette', 0),
    (37, 'flip_cassette', 2),
    (40, 'unravel', 1),
    (41, 'lips', 3),
    (46, 'sound_system', 2),
    (49, 'speaker', 2),
    (54, 'lips', 1),
    (55, 'lips', 2),
    (56, 'lips', 3),
    (60, 'record', 1),
    (64, 'headphones', 2),
    (65, 'ear', 1),
    (72, 'laugh', 2),
)
VOCALS = ()
TITLES = (
    (1, 'BLUH', 'lips', 1),
    (2, 'BLUH', 'bubble', 2),
    (3, 'BLUH', 'megaphone', 3),
    (21, 'BLUH', 'lips', 0),
    (23, 'BLUH', 'bubble', 1),
    (25, 'BLUH', 'megaphone', 2),
    (39, 'BLUH', 'lips', 1),
    (45, 'BLUH', 'lips', 3),
    (47, 'BLUH', 'bubble', 2),
    (48, 'BLUH', 'megaphone', 1),
    (69, 'BLUH', 'lips', 3),
    (70, 'BLUH', 'bubble', 2),
    (71, 'BLUH', 'megaphone', 1),
)
KNOTS = (
    (6, 'roundel'),
    (30, 'echo'),
    (38, 'viewfinder'),
    (53.3, 'pair'),
    (63, 'badge'),
    (73, 'target'),
)
BUILTINS = (
    (34, 'b2'),
    (61, 'b8'),
)
LOOKS = (
    (8, 'haze:harp_sweep'),
    (10, 'haze:three_planes'),
    (12, 'haze:rolling_swell'),
    (14, 'haze:beam_vortex'),
    (28.5, 'geo:waves_storm'),
    (52.5, 'geo:moire_flip'),
    (57, 'geo:spirograph_5_2'),
    (59, 'geo:spiral'),
    (58, 'geo:lissajous_3_2'),
)
CREDITS = (
    (74, 'BY.ALEXANDER'),
    (75, 'BLUH BLUH BLUH'),
)

_chart = Chart("bluh-bluh-bluh", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Roman Duplex", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
