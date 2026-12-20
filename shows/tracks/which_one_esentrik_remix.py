"""Which One, esentrik's remix of Drake and Central Cee.

The tagged 178.046 s source follows 120.001 BPM with phase 0.062 s.
The start and length of the drum breaks confirm the downbeat at
16.062, 48.061 and 128.061 s. The bass rest at bars 23 and 63 is
roughly a bar. Isolated attacks in the opening and outro recur four
bars apart beneath the voices.

0–7   Split screens in white and lime. Two doors tilt at opposite
      angles as the voice alternates direction.
8–23  The left door answers in lime, the right in white. A turning
      cube fills one doorway while the bass pushes from the other.
24–47 The larger drop brings two red and violet doors to their
      widest angle. Each successive cut takes the facing side.
48–55 Eight bars of haze: opposing planes travel between the doors.
56–63 The right door snaps shut before the main return.
64–78 The two doors flash through the spectrum, then recede into
      a native hexagonal corridor. Amber and green rejoin the sides.
79–end The fork returns to a single question, then the credit roll.
"""

from __future__ import annotations

import random

from lightelf import show

from .. import icons, library, motion

TITLE = "Which One (esentrik Remix)"
ARTIST = "Drake, Central Cee, esentrik"
AUDIO = "music/which-one-esentrik-remix.mp3"
DURATION = 178.046
BPM, BAR0 = 120.001, 0.062
GRID = motion.Grid(BPM)
BAR = 4 * GRID.beat
END, CREDITS = 177.70, 83
DARK_LEAD, SEED = 1.18, 10
FONT = "Futural"
MOTIF = "choice_doors"
PEAK = 64
DROPS = (8, 24, PEAK)
IMPACTS = (
    (8, motion.SIDES, "lines", "Drop · Left or right"),
    (24, motion.VEE, "lines", "Drop · Both doors thrown wide"),
    (PEAK, motion.DIAMOND, "lines", "Peak · The two sides exchange light"),
)
BUILTINS = (
    (15, 18, "prog:animation_b:11", "Native · Cube balances in the left room"),
    (69, 72, "prog:animation_a:46", "Native · Corridor behind the right door"),
)
HAZE = (48, 56)
HAZE_LOOKS = ("Two door planes", "Left plane pushes across", "Perpendicular openings",
              "Right-hand sweep", "Sides cross", "Ceiling trace", "The planes lose an edge", "Single corridor")
HAZE_PATTERNS = ("scissor", "weave", "fan_scan", "sweep", "cross_click", "curtain", "rails", "tunnel")
ACCENTS = ((0.836, "Voice attack · Left screen"), (1.591, "Voice answer · Right screen"),
           (4.865, "Voice accent · The pair lean in"), (8.812, "Voice return · Left screen"),
           (9.601, "Voice answer · Right screen"), (161.599, "Voice outro · Opposite swing"))
ACCENT_SHAPES = ((motion.SIDES, "lines"), (motion.RAILS, "lines"), (motion.Y3, "lines"))
RISE_LABEL = "Two doors snap shut"
SECTIONS = (
    (0, "Two screens"), (8, "Drop · Split rooms"), (15, "Native · Left room"),
    (18, "Drop · The right answers"), (24, "Drop · Both doors open"), (40, "Red and violet replies"),
    (48, "Haze · Between rooms"), (56, "Closing right"), (PEAK, "Peak · Light between the doors"),
    (69, "Native · Right corridor"), (72, "Drop · The paths join"),
    (79, "Voice outro"), (CREDITS, "Credits"),
)
ACTS = (
    (0, ("green", "white"), (motion.GREEN, motion.WHITE), ("rails", "fan_scan", "cross_click", "twin")),
    (8, ("white", "green"), (motion.WHITE, motion.GREEN), ("gate_rush", "scissor", "iris", "ladder")),
    (24, ("red", "purple"), (motion.RED, motion.VIOLET), ("cross_click", "weave", "pinwheel", "lattice", "tunnel")),
    (40, ("purple", "red"), (motion.VIOLET, motion.RED), ("iris", "scissor", "star_chase", "gate_rush")),
    (48, ("purple", "white"), (motion.VIOLET, motion.WHITE), ("scissor", "sweep")),
    (56, ("white", "red"), (motion.WHITE, motion.RED), ("rails", "scissor", "weave", "gate_rush")),
    (64, ("yellow", "green"), (motion.GOLD, motion.GREEN), ("fan_scan", "gate_rush", "lattice", "pinwheel", "tunnel")),
    (79, ("green", "white"), (motion.GREEN, motion.WHITE), ("twin", "ladder", "scissor", "rails")),
)
PICTURES = (
    (3, 0, 226, 0, "Two doors crack open"), (9, 1, 268, 5, "Left-hand door answers"),
    (13, 2, 289, -7, "The right door trades places"),
    (25, 3, 320, 4, "Both doors wide on the second return"),
    (32, 2, 293, -12, "The right door sets the angle"), (44, 1, 283, 10, "The left door leans out"),
    (59, 0, 270, 4, "Two narrow bands before the blackout"),
    (65, 3, 323, -5, "Two doors meet at the spectral seam"),
    (74, 3, 297, 7, "Joined rooms settle into amber"), (82, 0, 226, 0, "The two doors come back to rest"),
)
KNOTS = ((11, "pair"), (29, "diamond"), (46, "viewfinder"), (66, "hexagon"), (77, "target"))
WORDS = (
    (19, "WHICH", "Title · The right answers"), (37, "ONE", "Title · The two sides trade places"),
    (83, "DRAKE", "Credits · Original artist"), (84.5, "CENTRAL CEE", "Credits · Featured artist"),
    (86, "ESENTRIK", "Credits · Remix"),
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds: float) -> str:
    n = (seconds - BAR0) / BAR
    return next((name for start, name in reversed(SECTIONS) if start <= n), SECTIONS[0][1])


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{at:7.3f}s  {label}" for at, label in ACCENTS)


def _doors(step):
    """The geometry swaps dominance between left and right, then both open."""
    swings = ((17, 17), (47, 17), (20, 52), (55, 55))[step]
    out = []
    for side, swing in zip((-1, 1), swings):
        hinge = side * 78
        edge = side * (78 - swing)
        top, base = 69 + swing // 5, -67 + swing // 6
        out.extend(((0 if side == -1 else 1, [(hinge, -65), (hinge, 69), (edge, top),
                                             (edge, base), (hinge, -65)]),
                    (1, [(edge + side * 7, -5), (edge + side * 13, -4)]),
                    (0, [(hinge, -65), (edge, base - 11), (side * 8, base - 11)])))
    if step == 3:
        out.append((1, [(-9, 15), (0, 32), (9, 15), (0, -3), (-9, 15)]))
    return out


icons.add({MOTIF: icons.Icon(_doors, 4, {8: 166, 11: 57}, "a left and right door trade the lead before both swing wide")},
          {MOTIF: (4, {"geometry", "architecture"})})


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
    return show.frame(bar(n), label, points, {8: 147 + step * 15, 11: 66})


def _text(n, text, label):
    _, colors, _, _ = _act(n)
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, "white", 104)
    else:
        points = motion.lettering(text, FONT, "white", height=170, width=298, budget=99)
    if not label.startswith("Credits"):
        points += motion.segs([((-284, -100), (-260, -126)), ((-260, -126), (-205, -126)), ((205, 126), (260, 126)), ((260, 126), (284, 100))], colors[0])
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
    shapes = (motion.SIDES, motion.VEE, motion.X, motion.LINE)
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
