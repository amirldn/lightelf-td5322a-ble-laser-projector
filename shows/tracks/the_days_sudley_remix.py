"""The Days, Sudley's drum and bass remix of Chrystal.

In the local 141.263 s edit the high transients fit 176.750 BPM and
0.077 s phase. Beats 48.960 through 52.9 s begin with four-on-floor
kicks which double before cutting out. The break arrives about 54.39 s
at bar 40, with drum and bass returns at 76.117, 103.274 and 119.568 s.

0–15    Blue before dawn. A thin page first catches enough light to see
        the sunrise on its corner. The vocal makes the edge turn white.
16–23   Haze takes over: low blue sheets and white horizon slits.
24–39   Gold sun crosses the page. A full-size calendar turns, and the
        diagonal light counts down through the double-time roll.
40–55   Dawn opens with green and gold breakbeat fans. Every few bars
        a new leaf of the calendar appears in a different direction.
56–71   Afternoon. Cyan passes through the shadows; the native sunburst
        goes full scale before the next long pause.
76–87   The biggest turn. Colour crosses the full width once, then the
        sun sits lower in orange and red.
88–end  The final breakbeat puts the day in reverse. Violet evening
        folds into the first blue page. Chrystal and Sudley close it.
"""

from __future__ import annotations

import math
import random

from lightelf import show

from .. import icons, library, motion

TITLE = "The Days (Sudley Remix)"
ARTIST = "Chrystal, Sudley"
AUDIO = "music/the-days-sudley-remix.mp3"
DURATION = 141.263
BPM, BAR0 = 176.750, 0.077
GRID = motion.Grid(BPM)
BAR = 4 * GRID.beat
END, CREDITS = 140.96, 99
DARK_LEAD, SEED = 1.18, 31
FONT = "Times Roman"
MOTIF = "sun_calendar"
PEAK = 76
DROPS = (36, 40, 56, PEAK, 88)
IMPACTS = (
    (36, motion.ARCH, "arcs", "Entry · The first sunrise pulse"),
    (40, motion.STAR12, "lines", "Drop · Breakbeat sunrise"),
    (56, motion.TREFOIL, "lines", "Drop · Daylight crosses the field"),
    (PEAK, motion.SUN, "arcs", "Peak · The sky turns"),
    (88, motion.WAVY_RING, "arcs", "Drop · Evening breaks"),
)
BUILTINS = (
    (29, 32, "prog:animation_a:12", "Native · Calendar flips"),
    (61, 64, "prog:animation_a:39", "Native · Full afternoon sun"),
)
HAZE = (16, 24)
HAZE_LOOKS = ("Horizon in blue", "White at dawn", "Two narrow slits", "Horizon tilted",
              "Cloud bands widen", "Light crosses the ceiling", "An open gap", "First light overhead")
HAZE_PATTERNS = ("sweep", "rails", "scissor", "twin", "weave", "curtain", "ladder", "fan_scan")
ACCENTS = ((9.921, "Voice attack · First light"), (10.693, "Voice answer · Page tips"),
           (13.050, "Voice accent · Second light"), (17.984, "Voice accent · White corner"),
           (34.787, "Voice attack · Dawn opening"), (37.837, "Voice answer · Calendar quickens"))
ACCENT_SHAPES = ((motion.LINE, "lines"), (motion.ARCH, "arcs"), (motion.RAILS, "lines"))
RISE_LABEL = "Page edges flicker into the cut"
SECTIONS = (
    (0, "Blue before dawn"), (8, "First light"), (16, "Haze · Along the horizon"),
    (24, "Gold edges"), (29, "Native · Calendar"), (32, "Sunrise roll"),
    (36, "Four-on-floor climb"), (40, "Drop · Breakbeat sunrise"), (48, "Drop · Late morning"),
    (56, "Drop · Afternoon burn"), (61, "Native · Sunburst"), (64, "Drop · Warm shadow"),
    (72, "Sky clears"), (PEAK, "Peak · The sky turns"), (88, "Drop · Evening breaks"),
    (96, "Last blue page"), (CREDITS, "Credits"),
)
ACTS = (
    (0, ("blue", "white"), (motion.BLUE, motion.WHITE), ("rails", "twin", "ladder", "sweep")),
    (8, ("white", "blue"), (motion.WHITE, motion.BLUE), ("fan_scan", "cross_click", "twin", "orbit")),
    (16, ("blue", "white"), (motion.BLUE, motion.WHITE), ("sweep", "rails")),
    (24, ("yellow", "white"), (motion.GOLD, motion.WHITE), ("orbit", "scissor", "gate_rush", "fan_scan", "iris")),
    (40, ("yellow", "green"), (motion.GOLD, motion.GREEN), ("fan_scan", "star_chase", "iris", "pinwheel", "weave")),
    (56, ("cyan", "yellow"), (motion.CYAN, motion.GOLD), ("tunnel", "lattice", "scissor", "fan_scan", "star_chase")),
    (72, ("white", "yellow"), (motion.WHITE, motion.GOLD), ("sweep", "gate_rush", "rails", "weave")),
    (76, ("yellow", "red"), (motion.GOLD, motion.RED), ("iris", "orbit", "pinwheel", "lattice", "gate_rush")),
    (88, ("purple", "blue"), (motion.VIOLET, motion.BLUE), ("scissor", "weave", "ladder", "iris", "twin")),
    (96, ("blue", "white"), (motion.BLUE, motion.WHITE), ("rails", "sweep", "twin", "ladder")),
)
PICTURES = (
    (4, 0, 222, -8, "The first blue page"),
    (11, 1, 260, 3, "The edge catches dawn"),
    (24, 1, 279, -9, "A gold sun rises through the calendar"),
    (41, 2, 308, 7, "Breakbeat turns to morning"),
    (49, 3, 291, -10, "The page falls in the sun"),
    (57, 2, 298, 9, "Afternoon sun crosses the paper"),
    (67, 3, 285, 4, "Two pages sweep into late afternoon"),
    (77, 3, 326, -7, "The day turns at its widest"),
    (84, 2, 291, 10, "Orange light moves toward evening"),
    (89, 1, 275, -4, "The sun drops behind the line"),
    (97, 0, 231, -8, "First blue page returns"),
)
KNOTS = ((15, "badge"), (33, "roundel"), (44, "hexagon"), (65, "halo"), (80, "target"), (94, "echo"))
WORDS = (
    (27, "THE DAYS", "Title · Date in amber"),
    (99, "CHRYSTAL", "Credits · Original artist"), (101.0, "SUDLEY", "Credits · Remix"),
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds: float) -> str:
    n = (seconds - BAR0) / BAR
    return next((name for start, name in reversed(SECTIONS) if start <= n), SECTIONS[0][1])


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{at:7.3f}s  {label}" for at, label in ACCENTS)


def _calendar(step):
    """A clipped calendar leaf holds four positions of the rising and setting sun."""
    lean = (0, 9, 16, 25)[step]
    horizon = [(x, -37 + lean * x / 115) for x in range(-53, 54, 53)]
    page = [(-76, -79), (46, -79), (77, -50 + lean), (76, 68), (-76, 68), (-76, -79)]
    x, y = ((-35, -31), (-19, -12), (9, 21), (31, -2))[step]
    phases = (math.pi, math.tau, math.tau, math.tau)
    sun = [(x + 19 * math.cos(a * phases[step] / 10), y + 19 * math.sin(a * phases[step] / 10))
           for a in range(11)]
    strokes = [(0, page), (1, [(46, -79), (46, -51 + lean), (77, -50 + lean)]),
               (1, [(-76, 47), (76, 47)]), (0, horizon), (1, sun)]
    strokes.extend((0, [(k, 55), (k, 81)]) for k in (-44, 0, 44))
    if step >= 2:
        strokes.extend((1, [(x + r * math.cos(theta), y + r * math.sin(theta)) for r in (24, 33)])
                       for theta in (0.3, 1.0, 1.7, 2.4, 3.1))
    return strokes


icons.add({MOTIF: icons.Icon(_calendar, 4, {8: 169, 11: 49}, "a calendar page turns through four sun positions")},
          {MOTIF: (3, {"geometry", "time"})})


def _act(n):
    return next(act for act in reversed(ACTS) if n >= act[0])


def _list(at, label, specs, beats):
    scenes = GRID.fit(specs, beats)
    cue = show.program(at, label, scenes)
    cue.scenes = scenes
    return cue


def _motif(n, step, size, turn, label):
    _, colors, _, _ = _act(n)
    points = icons.icon(MOTIF, step, colors, size=size, turn=turn)
    return show.frame(bar(n), label, points, {8: 149 + step * 13, 11: 62})


def _text(n, text, label):
    _, colors, _, _ = _act(n)
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, "white", 104)
    else:
        points = motion.lettering(text, FONT, "white", height=170, width=298, budget=99)
    if not label.startswith("Credits"):
        points += motion.segs([((-249, -126), (-111, -126)), ((111, -126), (249, -126))], colors[0])
    cue = show.frame(bar(n), label, points, {11: 22 if label.startswith("Credits") else 53})
    cue.text = text
    return cue


def _impact(n, shape, group, label):
    _, _, (a, b), _ = _act(n)
    specs = [
        motion.spec(shape, group, color=a, rotate=230, zoom=201),
        motion.spec(motion.SHARDS, color=b, rotate=211, hmove=217),
        motion.spec(shape, group, color=b, rotate=180, zoom=211),
        motion.spec(motion.CROSS, color=a, rotate=226, vmove=202),
    ]
    if int(n) == PEAK:
        specs = [motion.spec(shape, group, color=color, rotate=207 + i * 5,
                             size=11 * (i % 3), zoom=200, hmove=208 + 3 * i)
                 if i % 2 == 0 else pulse
                 for i, (color, pulse) in enumerate(zip(motion.RAINBOW, motion.burst(k=PEAK % 8)))]
        # Keep the three-flash outline and the colour cuts in a single beat-locked list.
        specs[1::2] = [(g, p, {**ch, "color": motion.RAINBOW[i]})
                       for i, (g, p, ch) in zip(range(1, 8, 2), specs[1::2])]
    return _list(bar(n), label, specs, 4)


def _riser(n):
    _, _, (a, b), _ = _act(n - 2)
    shapes = (motion.ARCHES, motion.FAN5, motion.BARS, motion.LINE)
    at = bar(n - 2)
    beats = (bar(n) - DARK_LEAD - at) / GRID.beat
    scenes = GRID.riser(lambda i: motion.spec(shapes[min(i, 3)], color=(a, b)[i % 2],
                                              rotate=230 - i * 13, zoom=194), beats)
    cue = show.program(at, "Riser · " + RISE_LABEL, scenes)
    cue.scenes = scenes
    return cue


def _fixed():
    cues = [cue for n, shape, group, label in IMPACTS
            for cue in (_riser(n), show.blackout(bar(n) - DARK_LEAD, "Dark before bass return"),
                        _impact(n, shape, group, label))]
    cues.extend(_motif(*entry) for entry in PICTURES)
    cues.extend(_text(*entry) for entry in WORDS)
    for n, suffix in KNOTS:
        look = f"logo:knot_{suffix}"
        cue = library.get(look).cues(bar(n), colors=_act(n)[1])[0]
        cue.cnf[5] = 0
        cue.cnf[11] = 57
        cue.look = look
        cues.append(cue)
    for start, stop, look, label in BUILTINS:
        cues.extend(library.get(look).cues(bar(start), hold=(stop - start) * BAR, label=label))
    for i, (at, label) in enumerate(ACCENTS):
        n = max(0, int((at - BAR0) / BAR))
        _, _, (a, b), _ = _act(n)
        shape, group = ACCENT_SHAPES[i % len(ACCENT_SHAPES)]
        specs = [motion.spec(shape, group, color=a, rotate=227, zoom=199),
                 motion.spec(shape, group, color=b, rotate=176, hmove=211)]
        cues.append(_list(at, label, specs, 2))
    cues.append(show.blackout(END, "End"))
    return sorted(cues, key=lambda cue: cue.at)


def _fits(previous, cue):
    if previous is None:
        return True
    commands = cue.commands
    if show.is_program(cue) and show.is_program(previous):
        commands = commands[:1]
    duration = show.cue_seconds(commands) if commands else show.encode(cue).seconds
    return cue.at - previous.at - duration - show.COMMAND_GAP_SECONDS >= 0.10


def _beam(n, at, span, haze_drops):
    act, _, (a, b), patterns = _act(n)
    haze_start, haze_stop = HAZE
    if haze_start <= n < haze_stop or n in haze_drops:
        look = HAZE_LOOKS[(n - haze_start) % len(HAZE_LOOKS)]
        pattern = motion.PATTERNS[HAZE_PATTERNS[(n - haze_start) % len(HAZE_PATTERNS)]]
        lead = pattern(a, b, (n - haze_start) % 3)
        tail = motion.rails(b, a, n % 3)
        specs = [step for pair in zip(lead[:6], tail[:6]) for step in pair]
        cue = _list(at, "Haze · " + look, specs, min(4, max(2, span / GRID.beat)))
        cue.look = f"beam:{pattern.__name__}"
        return cue
    offset = n - act
    name = patterns[offset % len(patterns)]
    lead = motion.PATTERNS[name](a, b, (offset + offset // 4) % 3)
    echo_name = patterns[(offset + 2) % len(patterns)]
    echo = motion.PATTERNS[echo_name](b, a, (offset + 1) % 3)
    if offset % 4 == 3:
        echo = motion.busy(echo, "twist")
    specs = [step for pair in zip(lead[:6], echo[:6]) for step in pair]
    cue = _list(at, f"{where(at)} · {name.replace('_', ' ')}", specs, min(4, max(2, span / GRID.beat)))
    cue.look = f"beam:{name}"
    return cue


def cues(lyrics=None):
    rng = random.Random(SEED)
    haze_drops = {n + 3 for n in DROPS if rng.random() < 1 / 3}
    starts = [(max(0.0, bar(n)), n) for n in range(CREDITS)
              if all(n != drop - 1 for drop in DROPS)
              and all(not start <= n < stop for start, stop, *_ in BUILTINS)]
    placed = []
    for cue in _fixed():
        for at, n in starts:
            if at >= cue.at - 1e-7:
                break
            previous = placed[-1] if placed else None
            if previous is not None and at <= previous.at + 1e-7:
                continue
            beam = _beam(n, at, cue.at - at, haze_drops)
            if _fits(previous, beam) and _fits(beam, cue):
                placed.append(beam)
        placed.append(cue)
    return show.build(show.chain(placed))
