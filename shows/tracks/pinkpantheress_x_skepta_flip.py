"""Bouleon's flip plays on a pink cassette whose two spools take turns.

165 BPM puts the first hard kick at 34.98 s. Another downbeat arrives at
81.52 s, with a low pickup at 81.17. The final kick returns at 162.98 s.
The half-time pulse also fits a snare or kick alone, but the changes at 16,
24, 56, 96 and 112 sit on the faster two-bar phrasing.

* 0–15: pink lead spool, blue answer; the first attacks write PINK.
* 16–23: blue edge rails tilt and lip-sync with the drum pickup.
* 24–47: bright pink spool throws a crossed tape loop on white; its native
  dancer with sparks appears during the run.
* 48–55: tape slack retreats into blue; a steel cue closes the splice.
* 56–95: a violet and cyan reversal, with the native comet drawing the
  tape out into both halves of the beat.
* 96–103: eight haze-only rewind bars. 104–111 restore a violet top line.
* 112–126: the prism splice joins the two colours, then pink and steel-blue
  alternate at breakbeat speed. The cassette drops into the outro case for
  the PinkPantheress, Skepta and Bouleon credits.
"""
from __future__ import annotations

import math

from lightelf import show
from .. import icons, motion


TITLE = 'Pinkpantheress X Skepta (BouleonMC Flip)'
ARTIST = 'Bouleon'
AUDIO = "music/pinkpantheress-x-skepta-flip.mp3"
DURATION = 193.137
BPM = 164.997
BAR0 = 0.067
GRID = motion.Grid(BPM)
BAR = GRID.beat * 4
BLACKOUT_LEAD = 1.13
PEAK = 112
DROPS = (24, 56, 112)
HAZE = (96, 104)
BUILTINS = ((34, 37, 'prog:animation_b:8'), (84, 87, 'prog:animation_a:23'))
CREDITS = 127
FONT = 'Futural'
SECTIONS = (
    (0, 'Pink lead spool'),
    (16, 'Tape gathers'),
    (24, 'Drop · First splice'),
    (34, 'Native · Dancer with sparks'),
    (37, 'Drop · Crossed loop'),
    (48, 'Slack tape'),
    (56, 'Drop · Reversal'),
    (84, 'Native · Comet'),
    (87, 'Drop · Tape runs over'),
    (96, 'Haze · Rewind'),
    (104, 'Fast forward'),
    (112, 'Peak · Prism splice'),
    (127, 'Credits'),
)

# These figures answer the same motif differently after each change in the track.
PHRASES = (
    (0, ('purple', 'white'),
     (motion.MAGENTA, motion.WHITE), (motion.orbit, motion.iris, motion.rails, motion.cross_click, motion.tunnel, motion.weave)),
    (16, ('blue', 'white'),
     (motion.BLUE, motion.WHITE), (motion.gate_rush, motion.cross_click, motion.ladder, motion.star_chase)),
    (24, ('purple', 'white'),
     (motion.MAGENTA, motion.WHITE), (motion.cross_click, motion.lattice, motion.star_strobe, motion.rails, motion.pinwheel, motion.gate_rush, motion.orbit)),
    (48, ('blue', 'purple'),
     (motion.BLUE, motion.VIOLET), (motion.weave, motion.rails, motion.iris, motion.ladder, motion.cross_click)),
    (56, ('cyan', 'purple'),
     (motion.CYAN, motion.VIOLET), (motion.star_chase, motion.tunnel, motion.pinwheel, motion.cross_click, motion.lattice, motion.scissor, motion.gate_rush)),
    (72, ('purple', 'cyan'),
     (motion.VIOLET, motion.CYAN), (motion.iris, motion.star_strobe, motion.bloom, motion.lattice, motion.rails, motion.weave)),
    (96, ('blue', 'white'),
     (motion.BLUE, motion.WHITE), (motion.sweep, motion.scissor, motion.fan_scan, motion.rails)),
    (104, ('purple', 'white'),
     (motion.VIOLET, motion.WHITE), (motion.ladder, motion.cross_click, motion.iris, motion.gate_rush)),
    (112, ('purple', 'white'),
     (motion.MAGENTA, motion.WHITE), (motion.lattice, motion.cross_click, motion.pinwheel, motion.star_strobe, motion.gate_rush, motion.rails)),
)
HAZE_BEAMS = (motion.scissor, motion.curtain, motion.weave, motion.rails, motion.sweep, motion.fan_scan, motion.tunnel, motion.gate_rush)
PICTURES = (
    (2, 0, 'Cassette in its case'),
    (11, 1, 'Lead spool lifts'),
    (19, 2, 'Tape loop gathers'),
    (25, 3, 'Spools snap into motion'),
    (31, 1, 'Pink lead spool'),
    (43, 2, 'Blue answer spool'),
    (50, 0, 'Tape falls slack'),
    (57, 3, 'Crossed tape reversal'),
    (65, 1, 'Loop catches'),
    (77, 2, 'Cyan spool takes over'),
    (89, 3, 'Tape flies out'),
    (106, 0, 'Spools settle'),
    (114, 3, 'Splice passed both spools'),
    (124, 0, 'Cassette back in the case'),
)
WORDS = (
    (4, 'PINK', 'First voice pickup', 'white'),
    (14, 'FLIP', 'Verse pickup', 'white'),
    (28, 'PINK', 'First splice', 'white'),
    (60, 'FLIP', 'Reverse splice', 'white'),
    (93, 'REWIND', 'Tape runs back', 'white'),
    (118, 'PINK', 'Final splice', 'white'),
)
KNOTS = {8: 'viewfinder', 21: 'diamond', 39: 'pair', 69: 'badge', 91: 'hexagon', 121: 'halo'}
CREDIT_CARDS = ((127, 'PINK|PANTHERESS', 'Original artist'), (128.6, 'SKEPTA', 'Original artist'), (130.2, 'BOULEON', 'Flip'))


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds):
    n = round((seconds - BAR0) / BAR, 8)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _cassette(step):
    strokes = [(0, [(-96, -49), (-96, 52), (96, 52), (96, -49), (-96, -49)]),
               (1, [(-64, -39), (-51, -18), (52, -18), (65, -39), (-64, -39)])]
    radius = (20, 27, 19, 25)[step]
    for side in (-1, 1):
        x = side * 48
        r = radius if side == -1 else 46 - radius
        rim = [(x + r * math.cos(i * math.pi / 5), 18 + r * math.sin(i * math.pi / 5))
               for i in range(11)]
        angle = step * .68 * side
        strokes.extend([(1, rim), (0, [(x - r * math.cos(angle), 18 - r * math.sin(angle)),
                                       (x + r * math.cos(angle), 18 + r * math.sin(angle))])])
    loop = [(48, -9), (29, -16 - step * 12), (-22, -15 - step * 13), (-46, -9)]
    return [*strokes, (1, loop)]


icons.add({"flip_cassette": icons.Icon(_cassette, 4, {8: 143, 11: 40}, "a twin-spool cassette with loose tape")},
          {"flip_cassette": (3, {"music", "machine"})})


def _phrase(n):
    return next(row for row in reversed(PHRASES) if n >= row[0])


def _lettering(score, n, text, label, scheme, ink):
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, scheme, 104)
    else:
        points = motion.lettering(text, FONT, scheme, height=155, budget=94, width=318)
    points += motion.segs([((-274, 122), (-188, 122)), ((188, -122), (274, -122))], ink)
    score.frame(n, label, points, {11: 38}, text=text)


def _figure(score, n, phase, label, colors):
    points = icons.icon('flip_cassette', phase, colors, 275)
    points += motion.segs([((-296, 195), (-205, 195)), ((205, 195), (296, 195))], colors[1])
    score.frame(n, label, points, {8: 145, 11: 52})


def _beams(score, n, start, a, b, patterns):
    k = (n - start) % len(patterns)
    step = ((n - start) // 3) % 3
    pattern = patterns[k]
    if HAZE[0] <= n < HAZE[1]:
        pattern = HAZE_BEAMS[n - HAZE[0]]
        score.beams(n, f"Haze · {pattern.__name__.replace('_', ' ')}", pattern(a, b, step)[:12])
    elif n + 1 in DROPS:
        flashes = pattern(a, b, step)[:4]
        score.beams(n - .25, "Riser · Tape pulls taut", motion.strobe(flashes), beats=5)
    else:
        lead = pattern(a, b, step)
        response = motion.cross_click(b, a, (step + 1) % 3)
        specs = [step for pair in zip((lead * 4)[:6], response[:6]) for step in pair]
        score.beams(n, pattern.__name__.replace("_", " ").capitalize(), specs)


def _impact(score, n, a, b):
    score.dark(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}")
    if n == PEAK:
        score.beams(n, 'Impact · Prism splice', motion.burst()[:8])
    else:
        score.beams(n, "Impact · Tape splices", motion.also(motion.cross_click(a, b, n % 3)[:6], zoom=220))


def cues(lyrics=None):
    from .. import library

    score = motion.Score(GRID, bar)

    pictures = {n: (step, name) for n, step, name in PICTURES}
    words = {n: (word, name, scheme) for n, word, name, scheme in WORDS}
    native = {begin: (end, look) for begin, end, look in BUILTINS}
    for n in range(CREDITS):
        if any(begin < n < end for begin, end, _ in BUILTINS):
            continue
        start, colors, (a, b), patterns = _phrase(n)
        if n in DROPS:
            _impact(score, n, a, b)
        elif n in native:
            end, look = native[n]
            score.cues.extend(library.get(look).cues(bar(n), hold=(end - n) * BAR))
        elif n in pictures:
            phase, label = pictures[n]
            _figure(score, n, phase, label, colors)
        elif n in words:
            word, label, scheme = words[n]
            _lettering(score, n, word, f"Title accent · {label}", scheme, colors[0])
        elif n in KNOTS:
            knot = library.get(f"logo:knot_{KNOTS[n]}").cues(bar(n), colors=colors)[0]
            knot.cnf[5] = 0
            knot.cnf[11] = 45
            score.cues.append(knot)
        else:
            _beams(score, n, start, a, b, patterns)
    for n, text, label in CREDIT_CARDS:
        _lettering(score, n, text, f"Credits · {label}", "white", 'purple')
    score.dark(DURATION - .25, "End")
    return show.build(show.chain(score.cues))


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{bar(n):7.3f}s  {where(bar(n))} · {label}" for n, _, label, _ in WORDS)
