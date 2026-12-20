"""A gas gauge drives a club booth in the Mikasara mashup, from dim dial to redline.

The cached 93.307 BPM fit loses the repeating bass. Kick-onset pairs at 34.385
and 37.815 s are eight beats apart at 139.958 BPM. The second full entry at
89.300 is 32 bars later. Early low-end pickups lead the full bass by a beat.

* Bars 0–9: green needle and white dashes over the keyboard, then eight room
  sweeps in haze under the filtered introduction.
* 10–19: beat subdivisions turn the dial in yellow. The needle twitches up
  as the high band fills; red lights on the last pre-drop bar.
* 20–43: full bass tears the needle through the center. Amber and green
  fan out with the bass while the native sunburst opens behind the dial.
* 44–51: sparse bass lets the piano and voice lead. The dial sticks at
  its top register; pressure ripples along the vertical lines.
* 52–79: one prism ignition at the returning bass, then green and white
  spokes and a full-native volumetric cube. The gauge loses pressure as
  the low end thins at 74, leaving the names on a dim green scale.
"""
from __future__ import annotations

import math

from lightelf import show
from .. import icons, motion


TITLE = 'SKEPTA Gas me up X Gypsy woman'
ARTIST = 'Mikasara'
AUDIO = "music/gas-me-up-x-gypsy-woman.mp3"
DURATION = 144.242
BPM = 139.958
BAR0 = 0.107
GRID = motion.Grid(BPM)
BAR = GRID.beat * 4
BLACKOUT_LEAD = 1.13
PEAK = 52
DROPS = (20, 52)
HAZE = (2, 10)
BUILTINS = ((28, 31, 'prog:animation_a:39'), (60, 63, 'prog:animation_b:11'))
CREDITS = 77
FONT = 'Futural'
SECTIONS = (
    (0, 'Pilot light'),
    (2, 'Haze · Warm exhaust'),
    (10, 'Thumb on the dial'),
    (20, 'Drop · Green ignition'),
    (28, 'Native · Sunburst'),
    (31, 'Drop · Climbing the dial'),
    (44, 'Pressure falls'),
    (52, 'Peak · Prism ignition'),
    (60, 'Native · Valve cube'),
    (63, 'Drop · Full pressure'),
    (74, 'Cooling lines'),
    (77, 'Credits'),
)

# These figures answer the same motif differently after each change in the track.
PHRASES = (
    (0, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.fan_scan, motion.iris, motion.rails, motion.curtain)),
    (10, ('yellow', 'green'),
     (motion.GOLD, motion.GREEN), (motion.ladder, motion.bloom, motion.rails, motion.lattice, motion.orbit, motion.fan_scan)),
    (20, ('yellow', 'green'),
     (motion.GOLD, motion.GREEN), (motion.star_chase, motion.cross_click, motion.bloom, motion.fan_scan, motion.curtain, motion.lattice, motion.iris)),
    (32, ('green', 'yellow'),
     (motion.GREEN, motion.GOLD), (motion.iris, motion.gate_rush, motion.lattice, motion.pinwheel, motion.cross_click, motion.ladder)),
    (44, ('red', 'yellow'),
     (motion.RED, motion.GOLD), (motion.fan_scan, motion.rails, motion.gate_rush, motion.lattice, motion.curtain, motion.ladder, motion.iris, motion.scissor)),
    (52, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.burst, motion.fan_scan, motion.lattice, motion.gate_rush, motion.bloom, motion.cross_click)),
    (63, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.pinwheel, motion.iris, motion.rails, motion.star_chase, motion.ladder, motion.curtain)),
    (74, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.curtain, motion.scissor, motion.fan_scan, motion.gate_rush)),
)
HAZE_BEAMS = (motion.curtain, motion.sweep, motion.rails, motion.fan_scan, motion.scissor, motion.weave, motion.gate_rush, motion.tunnel)
PICTURES = (
    (0, 0, 'Needle at rest'),
    (12, 1, 'The gauge warms'),
    (21, 2, 'First redline'),
    (24, 1, 'Pressure wavers'),
    (35, 2, 'Needle kicks'),
    (46, 1, 'Pressure dips'),
    (53, 3, 'Ignition hits the stop'),
    (58, 2, 'Valve dial'),
    (69, 3, 'Scale reaches its limit'),
    (76, 1, 'Pressure drains'),
)
WORDS = (
    (11, 'GAS', 'Filtered voice accents', 'white'),
    (23, 'UP', 'Needle jumps', 'ice'),
    (40, 'PRESSURE', 'Bass burst', 'white'),
    (47, 'GYPSY', 'Piano break', 'white'),
    (65, 'GAS ME UP', 'Pressure returns', 'white'),
    (75, 'PRESSURE', 'Cooling off', 'white'),
)
KNOTS = {14: 'target', 26: 'badge', 42: 'pair', 55: 'hexagon', 71: 'halo'}
CREDIT_CARDS = ((77, 'SKEPTA', 'Original artist'), (79, 'CRYSTAL|WATERS', 'Original artist'), (81, 'MIKASARA', 'Mashup'))


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds):
    n = round((seconds - BAR0) / BAR, 8)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _gauge(step):
    dial = [(87 * math.cos(i * math.pi / 12), 87 * math.sin(i * math.pi / 12)) for i in range(25)]
    ticks = []
    for i in range(8):
        angle = math.pi * (.15 + .24 * i)
        ticks.append((1, [(r * math.cos(angle), r * math.sin(angle)) for r in (65, 76)]))
    angle = (3.8, 2.8, 1.45, .44)[step]
    needle = [(-5, -10), (64 * math.cos(angle), 60 * math.sin(angle)), (5, -10)]
    return [(0, dial), *ticks, (1, needle), (0, [(-27, -41), (25, -41)])]


icons.add({"pressure_gauge": icons.Icon(_gauge, 4, {8: 147}, "a sweeping pressure gauge")},
          {"pressure_gauge": (3, {"circle", "machine"})})


def _phrase(n):
    return next(row for row in reversed(PHRASES) if n >= row[0])


def _lettering(score, n, text, label, scheme, ink):
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, scheme, 104)
    else:
        points = motion.lettering(text, FONT, scheme, height=155, budget=94, width=318)
    points += motion.segs([((-298, -133), (-228, -133)), ((228, -133), (298, -133))], ink)
    score.frame(n, label, points, {11: 38}, text=text)


def _figure(score, n, phase, label, colors):
    points = icons.icon('pressure_gauge', phase, colors, 273)
    points += motion.segs([((-305, -216), (-228, -216)), ((228, -216), (305, -216))], colors[0])
    score.frame(n, label, points, {8: 147, 11: 45})


def _beams(score, n, start, a, b, patterns):
    k = (n - start) % len(patterns)
    step = ((n - start) // 3) % 3
    pattern = patterns[k]
    if HAZE[0] <= n < HAZE[1]:
        pattern = HAZE_BEAMS[n - HAZE[0]]
        score.beams(n, f"Haze · {pattern.__name__.replace('_', ' ')}", pattern(a, b, step)[:12])
    elif n + 1 in DROPS:
        flashes = pattern(a, b, step)[:4]
        score.beams(n, 'Riser · Pressure climbs', motion.strobe(flashes))
    else:
        if pattern is motion.burst:
            specs = motion.burst((a, b))[:8]
        else:
            lead = pattern(a, b, step)
            spikes = motion.fan_scan(b, a, step)
            specs = [*lead[:6], *spikes[2:8]]
        score.beams(n, pattern.__name__.replace("_", " ").capitalize(), specs)


def _impact(score, n, a, b):
    score.dark(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}")
    if n == PEAK:
        score.beams(n, 'Impact · Prism ignition', motion.burst()[:8])
    else:
        score.beams(n, "Impact · Needle jumps", motion.also(motion.fan_scan(a, b, 0)[:6], hmove=232, zoom=220))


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
        _lettering(score, n, text, f"Credits · {label}", "white", 'green')
    score.dark(DURATION - .25, "End")
    return show.build(show.chain(score.cues))


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{bar(n):7.3f}s  {where(bar(n))} · {label}" for n, _, label, _ in WORDS)
