"""Glue × Say It Right, Switch Disco's edit of Bicep and Nelly Furtado.

The local waveform repeats its kick figure after 3.75 s and the break
after 7.50 s. Kicks at +0, +1.172, +1.875 and +3.047 s from 16.515 s
fit the 128 BPM grid. The 160 BPM fit splits a four-bar turn into five.
The file starts partway through bar 0. Returns at 16.515, 46.515, 76.515,
91.515, 106.515, 136.515, and 151.515 s establish the phrase start.

0–8    A film leader appears with a torn diagonal. Blue and white
       projector sheets make the voice entrances visible.
9–24   Cold-blue strips interlock and turn into a blue double reel.
25–48  Magenta and amber reproduce the same splice in opposing directions.
49–64  The joined strip pulls tight. White flashes qualify the drum edits.
65–72  The wall empties into eight bars of travelling studio haze.
73–80  Peak. The splice burns all the way through, then a double reel
       turns into a full-scale swirling streak.
81–end The cobalt print threads back into its first silhouette. The
        titles and the original artists follow the final kick phrase.
"""

from __future__ import annotations

import random

from lightelf import show

from .. import icons, library, motion

TITLE = "Glue x Say It Right (Switch Disco Edit)"
ARTIST = "Bicep, Nelly Furtado, Switch Disco"
AUDIO = "music/glue-x-say-it-right.mp3"
DURATION = 181.467
BPM, BAR0 = 128.0, -0.360
GRID = motion.Grid(BPM)
BAR = 4 * GRID.beat
END, CREDITS = 180.92, 90
DARK_LEAD, SEED = 1.18, 19
FONT = "Times Italic"
MOTIF = "film_splice"
PEAK = 73
DROPS = (9, 25, 41, 49, 57, PEAK, 81)
IMPACTS = (
    (9, motion.SHARDS, "lines", "Drop · Blue splice"),
    (25, motion.HOURGLASS, "lines", "Drop · Both reels catch"),
    (41, motion.DASH_RING, "arcs", "Drop · Amber reel skips"),
    (49, motion.WEDGES, "lines", "Drop · White tape shutter"),
    (57, motion.FOUR_RINGS, "arcs", "Drop · The print holds"),
    (PEAK, motion.ARCHES, "arcs", "Peak · Film burn"),
    (81, motion.PINWHEEL, "lines", "Drop · Cobalt rewind"),
)
BUILTINS = (
    (18, 21, "prog:animation_a:50", "Native · Undulating reel"),
    (77, 79, "prog:animation_b:13", "Native · Overexposed spool"),
)
HAZE = (65, 73)
HAZE_LOOKS = ("Two fields overlap", "Projector beam crosses frame", "Spool sends a fan",
              "Offset fields", "Thin white scanner", "Film gate recedes", "Last white sheet", "Cut to the splice")
HAZE_PATTERNS = ("weave", "sweep", "fan_scan", "scissor", "rails", "tunnel", "curtain", "gate_rush")
ACCENTS = ((5.039, "Vocal accent · Film edge catches"), (7.328, "Vocal accent · The join lifts"),
           (9.671, "Vocal accent · Two sprockets"), (10.609, "Vocal accent · The reels answer"),
           (165.384, "Vocal outro · Step back to the leader"))
ACCENT_SHAPES = ((motion.BARS, "lines"), (motion.DASH_RING, "arcs"), (motion.SIDES, "lines"))
RISE_LABEL = "Shutter flicker"
SECTIONS = (
    (0, "Film leader"), (9, "Drop · First splice"), (18, "Native · Blue reel"),
    (21, "Drop · Interlock"), (25, "Drop · Double exposure"), (41, "Drop · Amber skip"),
    (49, "Drop · White shutter"), (57, "Drop · Spool under tension"),
    (65, "Haze · Projection booth"), (PEAK, "Peak · Film burn"),
    (77, "Native · Overexposure"), (79, "Blue pause"), (81, "Drop · Rewind"),
    (88, "Vocal leader"), (CREDITS, "Credits"),
)
ACTS = (
    (0, ("blue", "white"), (motion.BLUE, motion.WHITE), ("rails", "twin", "sweep", "fan_scan")),
    (9, ("cyan", "blue"), (motion.CYAN, motion.BLUE), ("weave", "orbit", "tunnel", "ladder", "rails")),
    (25, ("purple", "yellow"), (motion.MAGENTA, motion.GOLD), ("iris", "pinwheel", "scissor", "lattice", "orbit")),
    (41, ("yellow", "white"), (motion.GOLD, motion.WHITE), ("star_chase", "gate_rush", "iris", "fan_scan")),
    (49, ("purple", "white"), (motion.VIOLET, motion.WHITE), ("pinwheel", "cross_click", "tunnel", "star_chase")),
    (65, ("white", "blue"), (motion.WHITE, motion.BLUE), ("scissor", "sweep")),
    (73, ("yellow", "purple"), (motion.GOLD, motion.VIOLET), ("gate_rush", "pinwheel", "iris", "cross_click")),
    (81, ("blue", "cyan"), (motion.BLUE, motion.CYAN), ("ladder", "orbit", "rails", "weave", "twin")),
)
PICTURES = (
    (1, 0, 213, -12, "Blank leader with a torn edge"),
    (10, 1, 270, -5, "Two strips first meet"), (15, 2, 288, 8, "Sprockets lock"),
    (26, 2, 299, -13, "Warm double exposure"), (33, 3, 275, 6, "The seam runs backward"),
    (42, 3, 282, -7, "Amber strip tightens"), (50, 1, 270, 9, "White print folds back"),
    (58, 2, 303, 0, "The joined strip holds"), (74, 3, 320, -10, "The seam survives the burn"),
    (82, 2, 281, 10, "Film threads backward"), (89, 0, 231, -12, "The blank leader comes back"),
)
KNOTS = ((12, "viewfinder"), (22, "pair"), (36, "echo"), (60, "badge"), (85, "hexagon"))
WORDS = (
    (13, "GLUE", "Title · First seam"), (28, "SAY IT RIGHT", "Title · Second exposure"),
    (90.5, "BICEP", "Credits · Glue"), (92, "NELLY FURTADO", "Credits · Say It Right"),
    (94, "SWITCH DISCO", "Credits · Mashup"),
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds: float) -> str:
    n = (seconds - BAR0) / BAR
    return next((name for start, name in reversed(SECTIONS) if start <= n), SECTIONS[0][1])


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{at:7.3f}s  {label}" for at, label in ACCENTS)


def _strip(step):
    """The diagonal seam joins two strips with a row of sprocket holes."""
    skew = (11, 24, 35, 19)[step]
    splice = (-32, -9, 0, 19)[step]
    out = []
    for side in (-1, 1):
        x0, x1 = sorted((side * 75, side * 18 + splice))
        y0, y1 = -53 + side * skew, 53 + side * skew
        out.append((0, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]))
        x = 63 * side
        for y in range(y0 + 9, y1 - 8, 20):
            out.append((1, [(x, y), (x + 7, y), (x + 7, y + 7), (x, y + 7), (x, y)]))
    if step >= 1:
        out.append((1, [(-28, -36), (1 + splice, 1), (30, 36)]))
    if step >= 2:
        out.append((1, [(-24, -28), (5 + splice, 10), (34, 43)]))
    return out


icons.add({MOTIF: icons.Icon(_strip, 4, {8: 174, 11: 47}, "two perforated film strips and a shifting diagonal splice")},
          {MOTIF: (3, {"geometry", "music"})})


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
    return show.frame(bar(n), label, points, {8: 154 + step * 12, 11: 65})


def _text(n, text, label):
    _, colors, _, _ = _act(n)
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, "white", 104)
    else:
        points = motion.lettering(text, FONT, "white", height=170, width=298, budget=99)
    if not label.startswith("Credits"):
        points += motion.segs([((-270, 139), (-114, 139)), ((113, -139), (270, -139))], colors[0])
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
    if n == PEAK:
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
    shapes = (motion.RAILS, motion.X, motion.BARS, motion.LINE)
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
        if suffix == "pair":
            cue.cnf[9] = 192
            cue.cnf[11] = 93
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
    if n == 21:
        first = motion.fan_scan(motion.WHITE, motion.CYAN, 1)
        answer = motion.star_chase(motion.CYAN, motion.WHITE, 2)
        specs = [step for pair in zip(first[:6], answer[:6]) for step in pair]
        cue = _list(at, "Interlock · White sprockets catch on the return", specs, 4)
        cue.look = "beam:fan_scan"
        return cue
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
