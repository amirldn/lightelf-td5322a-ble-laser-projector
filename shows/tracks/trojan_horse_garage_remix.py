"""Trojan Horse, Quill Garage Remix: a wooden horse comes to life in a loading bay.

The local 251.076 s edit matches the prodbyquill upload. Its kick fit is 138.000 BPM
(first beat 0.279 s modulo the beat). The low end establishes the bar phase:
1.583 s + n bars, first returns at 15, 51, 70, 95 and 105. Bar 126 has bass on beat
four, a pickup into the last run on 127. The 92 BPM fit is a 3:2 alias.

* 0-14: in amber and white, a closed gate, a turning cartwheel and a horse's
  head cut from boards. Four opening voice accents light the joinery.
* 15-35: the first bass return pushes the gate wide in bronze and red. The horse
  starts rolling, then the full-size native gallop carries it out of the bay.
* 36-43: dedicated haze, a passage of long parallel beams around the moving cart.
  44-50: the gate narrows in cold white as the bass recedes.
* 51-62: peak. A single prism exposure cracks the gate into a rainbow, then bright
  white and cyan catch the horse fully assembled ahead of the rolling bass.
* 63-69: pulls back into an ice-blue threshold; 70-86: the horse crosses a
  tunnel (second full-size native animation), now under cyan and violet.
* 87-104: the stride breaks into red and white pairs, then 95 picks it up again.
  The room lifts at 105, full-width cyan rails and pulses from the wheels.
* 119-126: the cart rolls out of view, leaving its wheel tracks; on 127 the
  rhythm comes back underneath angled amber shutters.
* 138 to end: gate closes, artist and remix credits, then the title in a white
  stamped face. Vocal accents are measured attacks used as cues without text.
"""

from __future__ import annotations

import math
import random

from lightelf import show

from .. import icons, motion


TITLE = "Trojan Horse - Dave & Central Cee (Quill Garage Remix)"
ARTIST = "prodbyquill"
AUDIO = "music/trojan-horse-garage-remix.mp3"
DURATION = 251.076
BPM = 138.0
BAR0 = 1.58335
BEAT = 60 / BPM
BAR = 4 * BEAT
GRID = motion.Grid(BPM)
PEAK = 51
DROPS = (15, PEAK, 70, 95, 105, 127)
BLACKOUT_LEAD = 1.14
HAZE = (36, 44)
CREDITS = 139
BUILTINS = (
    (25, 28, "prog:animation_a:7"),
    (76, 79, "prog:animation_a:46"),
)
SECTIONS = (
    (0, "The locked bay"), (8, "Timber and iron"), (15, "Drop · The gate opens"),
    (25, "Native · Gallop"), (28, "Drop · The wheels turn"), (36, "Haze · Under the bridge"),
    (44, "Drawbridge"), (51, "Peak · Prism gate"), (63, "Cold threshold"), (70, "Drop · Full stride"),
    (76, "Native · Hexagon tunnel"), (79, "Drop · Through the tunnel"), (87, "Broken stride"),
    (95, "Drop · Red rails"), (103, "Last lock"), (105, "Drop · Cross the yard"),
    (119, "Wheel tracks"), (127, "Drop · The last run"), (138, "Gate closes"), (CREDITS, "Credits"),
)
# Attacks isolated in the voice band during quieter passages. Keep their measured seconds.
ACCENTS = (
    (2.635, "Latch click"), (8.336, "First join"), (9.518, "Second join"), (13.967, "Wood grain"),
    (85.605, "Hinge I"), (87.551, "Hinge II"),
    (119.815, "Threshold echo"), (210.932, "Wheel track I"),
    (217.234, "Wheel track II"), (217.888, "Wheel track III"),
)
FONT = "Futural"
PRISM = ("red", "yellow", "green", "cyan", "blue", "purple", "white")
SCENES = (
    (motion.rails, motion.ladder, motion.weave, motion.fan_scan),
    (motion.gate_rush, motion.pinwheel, motion.scissor, motion.tunnel),
    (motion.curtain, motion.weave, motion.fan_scan, motion.ladder),
    (motion.scissor, motion.star_chase, motion.gate_rush, motion.iris),
    (motion.tunnel, motion.rails, motion.orbit, motion.lattice),
    (motion.cross_click, motion.pinwheel, motion.weave, motion.star_chase),
    (motion.lattice, motion.gate_rush, motion.scissor, motion.curtain),
    (motion.ladder, motion.weave, motion.fan_scan, motion.rails),
    (motion.pinwheel, motion.scissor, motion.gate_rush, motion.cross_click),
)
PALETTES = (
    (0, ("yellow", "white"), (motion.GOLD, motion.WHITE)),
    (15, ("yellow", "red"), (motion.GOLD, motion.RED)),
    (36, ("cyan", "white"), (motion.CYAN, motion.WHITE)),
    (63, ("blue", "white"), (motion.BLUE, motion.WHITE)),
    (70, ("cyan", "purple"), (motion.CYAN, motion.VIOLET)),
    (87, ("red", "white"), (motion.RED, motion.WHITE)),
    (105, ("cyan", "white"), (motion.CYAN, motion.WHITE)),
    (119, ("yellow", "white"), (motion.GOLD, motion.WHITE)),
)
HAZE_ORDER = (
    "Curtain splits", "Diagonal sheets", "Side-to-side scan", "Ceiling and floor",
    "Thin spokes", "Crossed planes", "Repeating gateway", "Receding cone",
)


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def _bar(at: float) -> float:
    return (at - BAR0) / BAR


def where(seconds: float) -> str:
    n = round(_bar(seconds), 9)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _palette(n):
    return next((drawn, program) for start, drawn, program in reversed(PALETTES) if n >= start)


def _rim(x, y, radius, phase=0, n=8):
    return [(x + radius * math.cos((i + phase) * math.tau / n),
             y + radius * math.sin((i + phase) * math.tau / n)) for i in range(n + 1)]


def _timber_horse(step):
    stride = (-11, -4, 10, 4)[step]
    head = [(3, 27), (24, 54), (30, 81), (42, 68), (57, 77), (61, 60),
            (86, 41), (90, 30), (76, 24), (56, 31), (47, 9)]
    body = [head[-1], (37, -12), (9, -19), (-44, -16), (-61, 0), (-48, 23),
            (-16, 20), head[0], *head[1:]]
    floor = [(-75, -64), (69, -64), (74, -51), (-72, -51), (-75, -64)]
    legs = [[(31, -15), (38 + stride, -33), (32 + stride, -51)],
            [(-44, -16), (-52 - stride, -31), (-47 - stride, -51)]]
    return [(0, body), (0, floor), (1, [(-58, 0), (-77, -5), (-89, -31)]),
            (1, [(57, 54), (66, 48)]), (1, [(11, 21), (30, 40), (34, 57)]),
            *((0, leg) for leg in legs),
            *((1, _rim(x, -66, 13, step / 2)) for x in (-49, 44)),
            (1, [(-43, 6), (24, 4)]), (1, [(-31, -3), (16, -4)])]


def _bay_gate(step):
    swing = (0, 18, 34, 52)[step]
    parts = []
    for side in (-1, 1):
        hinge = 91 * side
        rail = (5 + swing) * side
        parts += [(0, [(hinge, -71), (hinge, 68), (rail, 51 + swing / 3),
                       (rail, -63 + swing / 3), (hinge, -71)]),
                  (1, [(hinge, -54), (rail, 34 + swing / 3)]),
                  (1, [(hinge, 19), (rail, 10 + swing / 3)]),
                  (0, [(hinge, 68), (hinge, 83), (81 * side, 83), (81 * side, 65)])]
    return parts


def _cartwheel(step):
    phase = step * math.pi / 12
    spokes = [[(0, 0), (83 * math.cos(phase + i * math.pi / 3),
                        83 * math.sin(phase + i * math.pi / 3))] for i in range(6)]
    return [(0, _rim(0, 0, 89, step / 3, 12)), (1, _rim(0, 0, 20)),
            *((1, stroke) for stroke in spokes)]


icons.add(
    {"timber_horse": icons.Icon(_timber_horse, 4, {9: 155, 11: 30}, "a timber horse on a rolling cart"),
     "bay_gate": icons.Icon(_bay_gate, 4, {8: 139, 11: 25}, "two diagonal timber gates swing open"),
     "cartwheel": icons.Icon(_cartwheel, 4, {6: 177}, "six wooden spokes in a turning rim")},
    {"timber_horse": (3, {"animal", "transport"}), "bay_gate": (3, {"architecture"}),
     "cartwheel": (4, {"transport", "geometry"})},
)


def _picture(at, name, step, label, size, *, prism=False):
    colors = PRISM if prism else _palette(max(0, _bar(at)))[0]
    points = icons.icon(name, step, colors, size, each=prism)
    if name == "timber_horse":
        points += motion.segs([((-302, -238), (-202, -238)), ((176, -238), (302, -238)),
                               ((-272, -257), (251, -257))], colors[-1])
    if prism:
        points += motion.radial(14, colors, 326, 294, turn=12)
    settings = {"timber_horse": {9: 169, 11: 54}, "bay_gate": {8: 150, 11: 30},
                "cartwheel": {6: 191}}[name]
    return show.frame(at, label, points, settings)


def _word(n, text, mode, label=None):
    drawn, _ = _palette(n)
    if mode == "stamp":
        points = motion.stacked(text.split("|"), FONT, "white", 100)
        points += motion.segs([((-270, -197), (270, -197)), ((-270, 197), (270, 197))], drawn[0])
        settings = {11: 32}
    elif mode == "slats":
        points = motion.lettering(text, FONT, "white", height=184, budget=83, width=231)
        points += motion.segs([((-268, -143), (-253, 143)), ((268, 143), (253, -143)),
                               ((-297, -96), (-285, 96)), ((297, 96), (285, -96))], drawn[0])
        settings = {11: 44, 8: 129}
    elif mode == "track":
        points = motion.lettering(text, FONT, "white", height=174, budget=83, width=300)
        points += motion.segs([((-295, -113), (-103, -113)), ((103, -113), (295, -113)),
                               ((-245, 110), (-133, 110)), ((133, 110), (245, 110))], drawn[0])
        settings = {11: 32, 9: 136}
    else:
        points = motion.lettering(text, FONT, "white", height=169, budget=105, width=319)
        settings = {11: 18}
    cue = show.frame(bar(n), label or f"Title accent · {text.replace('|', ' ')}", points, settings)
    cue.text = text
    return cue


def _program(at, label, specs, beats=4):
    scenes = GRID.fit(specs, beats)
    cue = show.program(at, label, scenes)
    cue.scenes = scenes
    return cue


def _impact(n):
    _, (a, b) = _palette(n)
    opener = {15: motion.STAR12, 70: motion.WEDGES, 95: motion.X,
              105: motion.SHARDS, 127: motion.FAN5}.get(n, motion.STAR8)
    specs = [
        motion.spec(opener, color=b, rotate=231, zoom=203),
        motion.spec(motion.BARS, color=a, rotate=64, hmove=215),
        motion.spec(motion.X, color=b, rotate=224, zoom=215),
        motion.spec(motion.WEDGES, color=a, rotate=243, vmove=220),
    ]
    if n == PEAK:
        specs = motion.burst(motion.RAINBOW)[:8]
    return _program(bar(n), f"Impact · {'Prism opens' if n == PEAK else 'Gate opens'}", specs)


def _passage(at, span, haze_drops):
    n = max(0, math.floor(_bar(at) + 1e-8))
    _, (a, b) = _palette(n)
    zone = sum(start <= n for start in (15, 36, 44, 63, 87, 105, 119, 127))
    left, right, alternate, accent = SCENES[zone]
    choice = (left, right, alternate, accent)[(n + (n // 4)) % 4]
    name = choice.__name__.replace("_", " ").capitalize()
    if HAZE[0] <= n < HAZE[1]:
        choice = (motion.curtain, motion.scissor, motion.sweep, motion.rails,
                  motion.fan_scan, motion.weave, motion.gate_rush, motion.tunnel)[n - HAZE[0]]
        name = f"Haze · {HAZE_ORDER[n - HAZE[0]]}"
    elif n in haze_drops:
        choice, name = motion.sweep, "Haze · Sweeping cross-room sheets"
    elif any(n == drop - 1 for drop in DROPS):
        specs = [motion.spec(shape, color=(a, b)[i % 2], size=12 + 24 * i,
                             rotate=(64 - i * 8) % 65, hmove=205)
                 for i, shape in enumerate((motion.BARS, motion.RAILS, motion.SIDES, motion.LINE))]
        return _program(at, "Riser · Gate slats draw together", specs, span / BEAT)
    k = (n + n // 4) % 3
    base = choice(a, b, k)
    if HAZE[0] <= n < HAZE[1]:
        specs = base
    else:
        # The second half borrows the silhouette of another shape, like the
        # offbeat echo of a moving shutter. The first sweep is always the look named.
        reply = accent(a, b, (k + 1) % 3)
        specs = [spec for lead, echo in zip(base[:8], (reply * 2)[:8])
                 for spec in (lead, echo)]
    return _program(at, name, specs[:16], max(2, min(4, span / BEAT)))


def _fits(previous, cue):
    if previous is None:
        return True
    commands = cue.commands
    if show.is_program(cue) and show.is_program(previous):
        commands = commands[:1]
    duration = show.cue_seconds(commands) if commands else show.encode(cue).seconds
    return cue.at - previous.at - duration - show.COMMAND_GAP_SECONDS >= 0.10


def _fixed():
    from .. import library

    events = []
    for n in DROPS:
        events.extend((show.blackout(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}"), _impact(n)))
    for start, stop, look in BUILTINS:
        events += library.LIBRARY[look].cues(bar(start), hold=(stop - start) * BAR)
    pictures = (
        (2, "bay_gate", 0, "Timber gate closed", 230),
        (6, "cartwheel", 0, "Watch the wheel", 240),
        (11, "timber_horse", 0, "Timber silhouette", 228),
        (16, "bay_gate", 2, "The gate swings", 294),
        (21, "timber_horse", 1, "First rolling stride", 256),
        (31, "cartwheel", 1, "Rolling axle", 294),
        (45, "bay_gate", 1, "Crossed braces close", 256),
        (52, "bay_gate", 3, "Prism gate", 305),
        (57, "timber_horse", 2, "Horse at full stride", 301),
        (64, "cartwheel", 2, "Cold axle", 275),
        (73, "timber_horse", 3, "The cart moves through", 278),
        (83, "bay_gate", 3, "Tunnel mouth", 325),
        (89, "cartwheel", 3, "Split rhythm wheel", 295),
        (98, "timber_horse", 1, "Red silhouette in stride", 287),
        (107, "bay_gate", 3, "Outer gates", 315),
        (114, "timber_horse", 2, "Across the yard", 297),
        (117, "cartwheel", 3, "Wheel still turning", 271),
        (123, "cartwheel", 0, "Wheel disappears around a corner", 212),
        (131, "timber_horse", 0, "Last silhouette", 252),
        (135, "bay_gate", 2, "Gate swings back", 262),
        (138, "bay_gate", 0, "The loading bay is shut", 220),
    )
    events.extend(_picture(bar(n), name, step, label, size, prism=n == PEAK + 1)
                  for n, name, step, label, size in pictures)
    words = (
        (3, "TROJAN|HORSE", "stamp"),
        (17, "OPEN", "track"), (34, "HORSE", "track"), (54, "TROJAN|HORSE", "stamp"),
        (72, "STRIDE", "track"), (81, "TROJAN", "slats"), (96, "HORSE", "slats"),
        (106, "OPEN", "stamp"), (127.85, "TROJAN", "slats"),
    )
    events.extend(_word(n, text, mode) for n, text, mode in words)
    for n, suffix in ((10, "badge"), (30, "hexagon"), (61, "pair"), (101, "diamond"), (134, "halo")):
        cue = library.LIBRARY[f"logo:knot_{suffix}"].cues(bar(n), colors=_palette(n)[0])[0]
        cue.cnf[5] = 0
        cue.cnf[11] = 42
        events.append(cue)
    events += [_word(139, "DAVE &|CENTRAL CEE", "stamp", "Credits · Original artists"),
               _word(140.25, "QUILL", "credit", "Credits · Remix"),
               _word(141.2, "TROJAN|HORSE", "stamp", "Credits · Title"),
               show.blackout(DURATION - 0.3, "End")]
    for i, (at, label) in enumerate(ACCENTS):
        _, (a, b) = _palette(_bar(at))
        scenes = [motion.spec(motion.BARS, color=a, rotate=(64 - i * 9) % 65, hmove=218),
                  motion.spec(motion.X, color=b, rotate=223, zoom=195)]
        cue = _program(at, f"Voice accent · {label}", scenes, 2)
        events.append(cue)
    return sorted(events, key=lambda c: c.at)


def slot_report(lyrics=None, words=True):
    """Private voice timing only. The chart intentionally accepts no lyrics."""
    return "\n".join(f"{at:7.3f}s  {where(at)}" for at, _ in ACCENTS)


def cues(lyrics=None):
    """Build the same timed score for the default and explicit no-lyrics paths."""
    fixed = _fixed()
    roll = random.Random(7)
    haze_drops = {n + 2 for n in DROPS if roll.random() < 1 / 3}
    starts = [0.0, *(bar(n) for n in range(CREDITS))]
    placed = []
    for cue in fixed:
        for at in starts:
            previous = placed[-1] if placed else None
            if at >= cue.at - 1e-7:
                break
            if previous and at <= previous.at + 1e-7:
                continue
            if any(bar(n) <= at < bar(stop) for n, stop, _ in BUILTINS):
                continue
            if any(bar(n) - BLACKOUT_LEAD - 1e-7 <= at < bar(n) for n in DROPS):
                continue
            candidate = _passage(at, cue.at - at, haze_drops)
            if _fits(previous, candidate) and _fits(candidate, cue):
                placed.append(candidate)
        placed.append(cue)
    return show.build(show.chain(placed))
