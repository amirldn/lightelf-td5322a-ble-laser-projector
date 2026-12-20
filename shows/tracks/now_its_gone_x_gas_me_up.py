"""Now It's Gone × Gas Me Up, the tagged Forsberg mashup.

The 212.248 s playback file fits 137.998 BPM at 0.067 s. Low-band onset
rises sit within 5 ms of 13.980, 55.720 and 125.286 s. The first two
voice-band echoes recur about 6.9 s apart. The bass fades at 209.19 s.

0–7   An empty violet gauge, a white trace on each voice entrance and
      a needle that starts to shake as the percussion gathers.
8–23  First pressure. Amber fans kick the needle over. A native cube
      suggests a flywheel coming up to speed.
24–31 Venting. Long sheets open from the gauge; the wall stays empty.
32–63 Red and amber pressure pulses. The dial grows a second inner scale.
64–71 White/violet vapour and voice attacks before the largest lift.
72–95 The pressure empties in a single prism sweep; repeated bass sends
      the needle into overshoot. Lightning is the electrical discharge.
96–end Cyan and white cool the dial. The last needle return mirrors the
       opening. Mashup and source credits follow the bass fade.
"""

from __future__ import annotations

import math
import random

from lightelf import show

from .. import icons, library, motion

TITLE = "Now It's Gone x Gas Me Up (Forsberg Mashup)"
ARTIST = "Forsberg, Skepta"
AUDIO = "music/now-its-gone-x-gas-me-up.mp3"
DURATION = 212.248
BPM, BAR0 = 137.998, 0.067
GRID = motion.Grid(BPM)
BAR = 4 * GRID.beat
END, CREDITS = 211.91, 117
DARK_LEAD, SEED = 1.18, 3
FONT = "Futural"
MOTIF = "pressure_dial"
PEAK = 72
DROPS = (8, 32, PEAK)
IMPACTS = (
    (8, motion.FAN5, "lines", "Drop · The valve opens"),
    (32, motion.SAW_RING, "arcs", "Drop · Overpressure"),
    (PEAK, motion.STAR_RING, "arcs", "Peak · The pressure flashes through the spectrum"),
)
BUILTINS = (
    (16, 19, "prog:animation_b:11", "Native · The flywheel accelerates"),
    (81, 84, "prog:animation_a:15", "Native · Electrical discharge"),
)
HAZE = (24, 32)
HAZE_LOOKS = ("White exhaust", "Cooling tubes", "Two cross jets", "Intake fan",
              "Parallel vents", "Open curtain", "Scoured chamber", "Last vent")
HAZE_PATTERNS = ("curtain", "rails", "scissor", "fan_scan", "ladder", "weave", "tunnel", "gate_rush")
ACCENTS = ((0.828, "Voice attack · Needle wakes"), (3.437, "Voice attack · White gauge tick"),
           (7.686, "Voice return · Opposite gauge tick"),
           (113.627, "Voice attack · White exhaust check"),
           (117.679, "Voice attack · One narrow bore"))
ACCENT_SHAPES = ((motion.VEE, "lines"), (motion.BARS, "lines"), (motion.LINE, "lines"))
RISE_LABEL = "Valves close one by one"
SECTIONS = (
    (0, "Cold gauge"), (8, "Drop · First pressure"), (16, "Native · Flywheel"),
    (19, "Drop · First pressure"), (24, "Haze · Exhaust"), (32, "Drop · Overspeed"),
    (48, "Drop · Red line"), (64, "Pressure escapes"), (PEAK, "Peak · Pressure flash"),
    (81, "Native · Discharge"), (84, "Drop · Overrun"), (96, "Cyan coolant"),
    (112, "Return to zero"), (CREDITS, "Credits"),
)
ACTS = (
    (0, ("purple", "white"), (motion.VIOLET, motion.WHITE), ("cross_click", "orbit", "sweep", "rails")),
    (8, ("yellow", "purple"), (motion.GOLD, motion.VIOLET), ("fan_scan", "iris", "gate_rush", "pinwheel")),
    (24, ("white", "blue"), (motion.WHITE, motion.BLUE), ("curtain", "rails")),
    (32, ("red", "yellow"), (motion.RED, motion.GOLD), ("lattice", "star_chase", "scissor", "fan_scan", "tunnel")),
    (48, ("yellow", "red"), (motion.GOLD, motion.RED), ("iris", "pinwheel", "gate_rush", "cross_click")),
    (64, ("purple", "white"), (motion.VIOLET, motion.WHITE), ("rails", "twin", "sweep", "weave")),
    (72, ("red", "white"), (motion.RED, motion.WHITE), ("scissor", "star_chase", "iris", "fan_scan", "gate_rush")),
    (96, ("cyan", "white"), (motion.CYAN, motion.WHITE), ("ladder", "orbit", "weave", "rails", "curtain")),
)
PICTURES = (
    (3, 0, 226, 0, "The empty pressure dial"), (9, 1, 266, -6, "Gauge at first pressure"),
    (20, 1, 290, 10, "Drive shakes the needle"), (33, 2, 313, 0, "Gauge with two scales"),
    (44, 3, 291, -14, "The needle crosses its stop"), (57, 2, 292, 11, "Alternating red pressure"),
    (73, 3, 323, 5, "The needle reaches full throw"), (86, 2, 290, 14, "Pressure falls in pulses"),
    (103, 1, 260, -4, "The needle settles"), (115, 0, 226, 0, "Gauge returns to zero"),
)
KNOTS = ((12, "target"), (36, "diamond"), (60, "echo"), (78, "halo"), (106, "badge"))
WORDS = (
    (14, "GAS ME UP", "Title · Amber pressure line"),
    (68.5, "GONE", "Title · Pressure drops away"),
    (117, "FORSBERG", "Credits · Mashup"),
    (118.45, "SKEPTA", "Credits · Gas Me Up"),
    (119.85, "NOW IT'S GONE", "Credits · Title"),
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds: float) -> str:
    n = (seconds - BAR0) / BAR
    return next((name for start, name in reversed(SECTIONS) if start <= n), SECTIONS[0][1])


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{at:7.3f}s  {label}" for at, label in ACCENTS)


def _dial(step):
    """Pressure needle sweeps across a graduated arc into the second scale."""
    def at(radius, angle):
        return radius * math.sin(math.radians(angle)), radius * math.cos(math.radians(angle))

    angles = range(-120, 121, 15)
    needle = (-104, -36, 46, 108)[step]
    parts = [(0, [at(88, angle) for angle in angles]),
             (1, [at(11, needle + 180), at(68, needle)]),
             (0, [(-18, -55), (18, -55), (18, -65), (-18, -65), (-18, -55)])]
    parts += [(i % 2, [at(70 if i % 2 == 0 else 77, angle), at(84, angle)])
              for i, angle in enumerate(angles[::2])]
    if step >= 2:
        parts += [(1, [at(96, angle) for angle in range(47, 111, 9)])]
    return parts


icons.add({MOTIF: icons.Icon(_dial, 4, {9: 154, 11: 53}, "pressure gauge with graduated scale and sweeping needle")},
          {MOTIF: (4, {"geometry", "transport"})})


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
    return show.frame(bar(n), label, points, {9: 157 + step * 11, 11: 61})


def _text(n, text, label):
    _, colors, _, _ = _act(n)
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, "white", 104)
    else:
        points = motion.lettering(text, FONT, "white", height=170, width=298, budget=99)
    if not label.startswith("Credits"):
        points += motion.segs([((-278, -139), (-91, -139)), ((91, -139), (278, -139))], colors[0])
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
    shapes = (motion.FAN5, motion.BARS, motion.VEE, motion.LINE)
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
