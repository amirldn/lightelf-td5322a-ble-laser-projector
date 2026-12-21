"""dazzled. A tear catches a white flash. The mirror acquires a second face
and splits into facets, then resolves into a sun. The low end climbs back
in two stages at 34–35 and 58–60. Save full spectrum for the second crest."""

from .. import motion as m
from ._leftfield import Chart

TITLE = 'dazzled'
ARTIST = 'Yazida, ASHSOCOZY'
AUDIO = "music/dazzled.mp3"
DURATION = 136.170204
BPM = 141
BAR0 = 0
BAR = 240 / BPM
PEAK = 60
MOTIF = "hand_mirror"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Water in the eye", "blue white", (m.iris, m.twin, m.sweep)),
    (8, "Flashbulb", "yellow purple", (m.star_chase, m.pinwheel, m.cross_click)),
    (16, "Afterimage", "purple blue", (m.weave, m.curtain, m.orbit)),
    (26, "Inside the glass", "cyan white", (m.scissor, m.fan_scan, m.weave, m.sweep)),
    (35, "Two faces", "red purple", (m.twin, m.lattice, m.cross_click, m.iris)),
    (40, "Fracture", "white blue", (m.star_strobe, m.scissor, m.rails)),
    (46, "Returning image", "purple cyan", (m.tunnel, m.orbit, m.iris, m.bloom)),
    (54, "Small room", "blue white", (m.gate_rush, m.lattice)),
    (60, "Refraction", "yellow white", (m.pinwheel, m.star_chase, m.bloom, m.curtain, m.scissor)),
    (68, "Blink", "purple white", (m.iris, m.twin)),
    (72, "Daylight", "cyan yellow", (m.fan_scan, m.bloom, m.sweep)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (8, -0.02, m.STAR8, m.iris),
    (35, -0.015, m.DIAMOND, m.twin),
    (40, -0.02, m.SHARDS, m.scissor),
    (46, -0.02, m.STAR12, m.orbit),
    (60, -0.02, m.STAR12, m.bloom),
    (72, -0.02, m.STAR8, m.fan_scan),
)
DROPS = tuple(n for n, *_ in HITS)

PICTURES = (
    (0, 'eye', 0),
    (2, 'eye', 2),
    (17, 'hand_mirror', 1),
    (21, 'record', 1),
    (25, 'hand_mirror', 3),
    (36, 'melting', 1),
    (43, 'jigsaw_heart', 2),
    (52, 'house', 0),
    (57, 'hand_mirror', 1),
    (62.4, 'gem', 2),
    (73, 'eye', 2),
    (75.4, 'sun', 3),
)

# Seconds, accompanying drawing, pose and fingerprint of a word on the optional local page.
VOCALS = (
    (9.32, 'teardrop', 1, 'c9180d0339e7858e'),
    (18.62, 'wall_clock', 1, '5888675d99b95617'),
    (20.87, 'mask', 1, '6128adfb09b3b546'),
    (23.17, 'pressure_gauge', 1, '4f08106ed6655a79'),
    (26.34, 'air_bubbles', 1, '7ed62da858e13cb3'),
    (32.62, 'ear', 1, 'b4d43da68c5ae727'),
    (40.85, 'note', 1, 'cfc48a68a8f88ffc'),
    (62.62, 'mask', 0, '5e53e7433a802948'),
    (64.4, 'way_out', 1, '42b4cd60e1d90d6a'),
    (70.9, 'ton_weight', 1, 'eadbd7912c1b0625'),
    (80.95, 'air_bubbles', 2, '7ed62da858e13cb3'),
    (86.7, 'ear', 2, 'b4d43da68c5ae727'),
    (91.07, 'door', 1, '39d82e239f2ffaf7'),
    (95.99, 'hand_mirror', 0, '87a1c114d08e2b54'),
    (105.03, 'door', 2, '39d82e239f2ffaf7'),
    (111.55, 'palm_sunset', 1, '67db1704d4ae53d0'),
    (113.5, 'shock', 1, '8a912a0687048b9a'),
)
TITLES = (
    (3, 'DAZZLED', 'hand_mirror', 0),
    (49, 'DAZZLED', 'gem', 1),
    (61, 'DAZZLED', 'hand_mirror', 3),
)
KNOTS = (
    (9, 'diamond'),
    (18, 'halo'),
    (42.5, 'pair'),
    (55, 'roundel'),
    (74, 'echo'),
)
BUILTINS = (
    (21.75, 'a0'),
    (68.4, 'b10'),
)
LOOKS = (
    (1, 'geo:gem'),
    (10, 'geo:star_7_3'),
    (20, 'geo:infinity_flip'),
    (26, 'haze:light_sheet_sweep'),
    (28, 'haze:scissor_planes'),
    (30, 'haze:breathing_cone'),
    (31, 'haze:laser_harp'),
    (41, 'geo:nested_triangles'),
    (67.35, 'geo:gem'),
)
CREDITS = (
    (76, 'YAZIDA'),
    (77.25, 'ASHSOCOZY'),
    (78.5, 'DAZZLED'),
)

_chart = Chart("dazzled", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Times Italic", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    # Follow the tiny facet with a fast, full-room glint before the next vocal.
    prism = m.burst(m.RAINBOW, 2)[:8] + m.rainbow(m.star_chase, 3)[:4]
    rays = m.busy(m.star_chase(m.CYAN, m.GOLD, 1), "pump")[:8]
    replies = ((63.25, "Prism · split the white beam", prism, 3),
               (74.75, "Daylight · open the iris", rays, 2))
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS, replies)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
