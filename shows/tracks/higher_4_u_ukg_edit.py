"""Higher 4 U, Zwavvy's UKG edit of Tems.

The local 314.446 s version runs at 129.999 BPM, with the recurring
top-end pulse around 0.40 s modulo a beat. Bar lines are 44.710,
137.018 and 192.403 s at the three returns. The garage low end actually
enters a half-beat later, at 44.94, 137.25 and 192.63 s. The drop hits
wait for that pickup. The rests at 72–73 and 88–95 are audible in the
low end. The last signal sits around 311.36 s.

0–23    A white survey balloon just off the ground. Cyan sight lines
        catch the voice attacks, then trace the tether as the mix fills.
24–71   The first travelling bass pulls the balloon through blue cloud.
        A full-size comet takes the motion above the weather.
74–87   The strongest bass opens the whole spectrum. The balloon's
        basket drops on the swung hit, then the ascent steepens.
88–95   An eight-bar white and cyan haze cloudbank with no wall imagery.
96–103  The air clears just before the bass gives the balloon a lift.
104–139 Amber and purple updraft, with an eagle passing above the canopy.
140–end The tether tugs in alternating directions, then the balloon
        settles cold blue and returns to one white line under the credits.
"""

from __future__ import annotations

import math
import random

from lightelf import show

from .. import icons, library, motion

TITLE = "Higher 4 U (Tems UKG Edit)"
ARTIST = "Tems, Zwavvy"
AUDIO = "music/higher-4-u-ukg-edit.mp3"
DURATION = 314.446
BPM, BAR0 = 129.999, 0.402
GRID = motion.Grid(BPM)
BAR = 4 * GRID.beat
END, CREDITS = 312.80, 164
DARK_LEAD, SEED = 1.18, 22
FONT = "Roman Duplex"
MOTIF = "survey_balloon"
PEAK = 74
DROPS = (24, PEAK, 104)
IMPACTS = (
    (24.125, motion.ARCHES, "arcs", "Drop · First ascent"),
    (74.125, motion.FLOWER, "arcs", "Peak · The canopy opens above cloud"),
    (104.125, motion.STAR12, "lines", "Drop · Crosswind"),
)
BUILTINS = (
    (40, 43, "prog:animation_a:23", "Native · Comet crosses the cloudline"),
    (112, 115, "prog:animation_a:20", "Native · The eagle clears the canopy"),
)
HAZE = (88, 96)
HAZE_LOOKS = ("Low cloud edge", "Two curtains overlap", "A slit opens", "Wind pushes the opening",
              "Vertical sheets", "Wide triangular window", "Ice-blue cloud", "Cloud rolls away")
HAZE_PATTERNS = ("curtain", "weave", "rails", "fan_scan", "ladder", "gate_rush", "scissor", "sweep")
ACCENTS = ((1.985, "Voice attack · First sight line"), (6.056, "Voice attack · The line goes taut"),
           (10.094, "Voice attack · Balloon pulls out of frame"),
           (15.453, "Voice attack · Survey light rises"), (22.671, "Voice attack · Basket lifts"),
           (35.701, "Voice attack · Crosswind at the tether"), (132.389, "Voice attack · Descent brake"),
           (177.888, "Voice attack · Above the cloudline"),
           (182.973, "Voice attack · Last white cloud"), (190.346, "Voice pickup · Amber wind"))
ACCENT_SHAPES = ((motion.ARCH, "arcs"), (motion.LINE, "lines"), (motion.Y3, "lines"))
RISE_LABEL = "Tether pulls tight"
SECTIONS = (
    (0, "White air"), (16, "Lift-off"), (24, "Drop · Cross cloud"),
    (40, "Native · Comet"), (43, "Drop · Airflow"), (56, "Drop · Blue updraft"),
    (72, "Loss of lift"), (74, "Peak · Above cloud"), (88, "Haze · Cloudbank"),
    (96, "Cloud break"), (104, "Drop · Warm crosswind"), (112, "Native · Eagle"),
    (115, "Drop · Amber travel"), (128, "Violet arrival"), (140, "Tether pulls"),
    (152, "Descending"), (CREDITS, "Credits"),
)
ACTS = (
    (0, ("white", "cyan"), (motion.WHITE, motion.CYAN), ("fan_scan", "ladder", "sweep", "twin")),
    (16, ("cyan", "blue"), (motion.CYAN, motion.BLUE), ("gate_rush", "scissor", "tunnel", "fan_scan")),
    (24, ("blue", "white"), (motion.BLUE, motion.WHITE), ("iris", "orbit", "pinwheel", "curtain", "weave")),
    (56, ("blue", "cyan"), (motion.BLUE, motion.CYAN), ("tunnel", "gate_rush", "iris", "star_chase", "scissor")),
    (72, ("white", "cyan"), (motion.WHITE, motion.CYAN), ("rails", "weave")),
    (74, ("white", "purple"), (motion.WHITE, motion.VIOLET), ("gate_rush", "star_chase", "pinwheel", "iris")),
    (88, ("cyan", "white"), (motion.CYAN, motion.WHITE), ("curtain", "scissor")),
    (96, ("white", "yellow"), (motion.WHITE, motion.GOLD), ("ladder", "rails", "twin", "fan_scan")),
    (104, ("yellow", "purple"), (motion.GOLD, motion.VIOLET), ("fan_scan", "star_chase", "tunnel", "scissor", "gate_rush")),
    (128, ("purple", "white"), (motion.VIOLET, motion.WHITE), ("weave", "iris", "orbit", "lattice", "pinwheel")),
    (140, ("blue", "white"), (motion.BLUE, motion.WHITE), ("twin", "cross_click", "ladder", "rails", "scissor")),
    (152, ("white", "cyan"), (motion.WHITE, motion.CYAN), ("orbit", "rails", "curtain", "twin", "sweep")),
)
PICTURES = (
    (4, 0, 223, -8, "The survey balloon on one white line"),
    (14, 1, 252, 8, "The tether sweeps into the voice"),
    (20, 1, 275, -9, "The basket clears the ground"),
    (25, 2, 295, 11, "Inflated canopy at the first return"),
    (34, 2, 282, -15, "Canopy rocks in blue cloud"),
    (52, 3, 284, 6, "Basket rides the bass offbeats"),
    (65, 2, 313, -11, "Steeper blue ascent"),
    (75, 3, 326, 8, "The tether falls free above cloud"),
    (83, 3, 309, -9, "Basket swings across the open sky"),
    (105, 2, 296, 9, "Amber air lifts the canopy"),
    (122, 3, 317, -10, "Violet ribs in the crosswind"),
    (136, 2, 288, 14, "Canopy rolls over toward the horizon"),
    (146, 1, 260, -10, "The tether catches"),
    (160, 0, 225, -8, "One white line descends"),
)
KNOTS = ((9, "halo"), (31, "hexagon"), (59, "pair"), (80, "diamond"),
         (108, "badge"), (153, "viewfinder"))
WORDS = (
    (18, "HIGHER", "Title · The lift-off bank"), (45, "4 U", "Title · Above the first cloud"),
    (150, "HIGHER", "Title · Last suspended note"),
    (164, "TEMS", "Credits · Original artist"), (165.65, "ZWAVVY", "Credits · UKG edit"),
    (167.1, "HIGHER|4 U", "Credits · Title"),
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds: float) -> str:
    n = (seconds - BAR0) / BAR
    return next((name for start, name in reversed(SECTIONS) if start <= n), SECTIONS[0][1])


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{at:7.3f}s  {label}" for at, label in ACCENTS)


def _balloon(step):
    """Canopy ribs inflate as the basket and line drift below the envelope."""
    width = (47, 61, 75, 82)[step]
    lean = (-10, 13, -7, 24)[step]
    stations = [width * math.cos(math.radians(n)) for n in range(180, -1, -30)]
    canopy = [(x, 27 + 53 * math.sqrt(max(0, 1 - (x / width) ** 2))) for x in stations]
    canopy.extend(((width * .54, -6), (19, -24), (-19, -24), (-width * .54, -6), canopy[0]))
    rib = [(0, 80), (-width * .24, 65), (-width * .31, 27), (-17, -15), (0, -24)]
    basket = [(lean - 18, -43), (lean + 18, -43), (lean + 12, -62), (lean - 12, -62), (lean - 18, -43)]
    return [(0, canopy), (1, rib), (1, [(-x, y) for x, y in rib]),
            (0, [(-14, -24), basket[0]]), (0, [(14, -24), basket[1]]),
            (1, basket), (0, [(lean, -62), (lean / 2, -78), (lean - 16, -93)])]


icons.add({MOTIF: icons.Icon(_balloon, 4, {9: 170, 11: 49}, "survey balloon fills and its tether changes direction")},
          {MOTIF: (3, {"transport", "geometry"})})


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
    return show.frame(bar(n), label, points, {9: 149 + step * 13, 11: 48, 8: 132 + step * 6})


def _text(n, text, label):
    _, colors, _, _ = _act(n)
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, "white", 104)
    else:
        points = motion.lettering(text, FONT, "white", height=170, width=298, budget=99)
    if not label.startswith("Credits"):
        points += motion.segs([((-232, -150), (-91, -119)), ((91, -119), (232, -150))], colors[0])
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
    shapes = (motion.FAN5, motion.Y3, motion.RAILS, motion.LINE)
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
