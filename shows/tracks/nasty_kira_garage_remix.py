"""A barber's razor becomes a chrome switchblade in Kira's UK garage edit.

The low-frequency flux favors 131.998 over the 115.5 and 181.5 alternatives.
Using 1.658 s as bar zero puts the roll-off at bar 7 and the kick returns at
11, 47 and 71. Hats open at 16 and thin again at 31. The voice-band attack
at 6.757 s is the first title accent.

* 0–10: a closed blade, rotating blue in its steel housing. The hinge tightens
  with the bass cut at 7, leaving white slivers in the dark.
* 11–32: the first snap opens in red against white. Sawtooth beams cross the
  room as the knife spins. The full-size native cube is its steel billet.
* 33–40: eight bars of haze at the repeated beat, with the long blade's
  horizontal and vertical cuts moving through the space.
* 41–46: return to a narrow blue edge for the bass cut.
* 47–66: one rainbow on the second release, followed by violet chrome,
  a folded blade reflection and its native lightning quick cut.
* 67–78: blue edges disappear, then red cuts return at 71. The handle folds
  shut over the Skepta and Kira credits.
"""
from __future__ import annotations

import math

from lightelf import show
from .. import icons, motion


TITLE = "Skepta Nasty (Kira Garage Remix)"
ARTIST = "kiranoah / kira"
AUDIO = "music/nasty-kira-garage-remix.mp3"
DURATION = 144.748
BPM = 131.998
GRID = motion.Grid(BPM)
BAR0 = 1.658
BAR = GRID.beat * 4
DROPS = (11, 47, 71)
PEAK = 47
BLACKOUT_LEAD = 1.13
HAZE = (33, 41)
BUILTINS = ((22, 25, "prog:animation_b:12"), (57, 60, "prog:animation_a:15"))
CREDITS = 75
SECTIONS = (
    (0, "Steel handle"), (7, "Hinge tightens"), (11, "Drop · Snap open"),
    (22, "Native · Steel billet"), (25, "Drop · Crosscuts"), (33, "Haze · Long cuts"),
    (41, "Cold edge"), (47, "Peak · Prism edge"), (57, "Native · Lightning cut"),
    (60, "Drop · Switchback"), (67, "Fold"), (71, "Drop · Last cut"), (75, "Credits"),
)
TITLE_ONSET = 6.757

# The second pattern is the short reflection cut into the offbeats.
PHRASES = (
    (0, ("blue", "white"), (motion.BLUE, motion.WHITE),
     (motion.scissor, motion.orbit, motion.rails, motion.weave)),
    (7, ("blue", "white"), (motion.BLUE, motion.WHITE),
     (motion.ladder, motion.scissor, motion.iris, motion.sweep)),
    (11, ("red", "white"), (motion.RED, motion.WHITE),
     (motion.scissor, motion.lattice, motion.cross_click, motion.gate_rush, motion.ladder, motion.star_chase)),
    (25, ("red", "white"), (motion.RED, motion.WHITE),
     (motion.rails, motion.weave, motion.lattice, motion.star_chase)),
    (33, ("blue", "white"), (motion.BLUE, motion.WHITE),
     (motion.sweep, motion.curtain, motion.rails, motion.scissor,
      motion.fan_scan, motion.weave, motion.gate_rush, motion.tunnel)),
    (41, ("blue", "white"), (motion.BLUE, motion.WHITE),
     (motion.iris, motion.scissor, motion.ladder, motion.cross_click, motion.fan_scan, motion.weave)),
    (47, ("purple", "white"), (motion.VIOLET, motion.WHITE),
     (motion.lattice, motion.scissor, motion.gate_rush, motion.star_chase,
      motion.cross_click, motion.fan_scan, motion.ladder, motion.weave)),
    (67, ("blue", "white"), (motion.BLUE, motion.WHITE),
     (motion.iris, motion.scissor, motion.ladder, motion.gate_rush)),
    (71, ("red", "white"), (motion.RED, motion.WHITE),
     (motion.cross_click, motion.lattice, motion.scissor, motion.rails)),
)


def bar(n, beat=0):
    return BAR0 + BAR * n + GRID.beat * beat


def where(seconds):
    n = round((seconds - BAR0) / BAR, 8)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _blade(step):
    angle = (0.15, 1.02, 2.03, 2.76)[step]
    pivot = (39, -13)
    def turn(x, y):
        return (pivot[0] + x * math.cos(angle) - y * math.sin(angle),
                pivot[1] + x * math.sin(angle) + y * math.cos(angle))

    parts = [
        (0, [(-85, -31), (-92, -21), (-90, -7), (-75, 1), (49, 0),
             (59, -14), (47, -30), (-85, -31)]),
        (1, [(-74, -23), (-50, -23), (-53, -7), (-77, -7)]),
        (1, [turn(x, y) for x, y in [(0, 0), (-115, -5), (-111, 1),
                                    (-90, 13), (-52, 19), (0, 12), (0, 0)]]),
        (0, [turn(x, y) for x, y in [(-99, 3), (-80, 8), (-51, 12), (-8, 6)]]),
        (1, [(34, -18), (34, -9), (43, -9), (43, -18), (34, -18)]),
    ]
    xs = [x for _, path in parts for x, _ in path]
    center = (min(xs) + max(xs)) / 2
    return [(ink, [((x - center) * .83, y * .83) for x, y in path]) for ink, path in parts]


icons.add({"chrome_blade": icons.Icon(_blade, 4, {8: 153, 11: 42}, "a folding chrome blade")},
          {"chrome_blade": (4, {"chrome", "geometry"})})


def _phrase(n):
    return next(row for row in reversed(PHRASES) if n >= row[0])


def _text(score, at, label, word, ink):
    points = motion.lettering(word, "Roman Duplex", "white", height=162, budget=106, width=310)
    points += motion.segs([((-268, -127), (-165, -127)), ((155, -127), (275, -127))], ink)
    cue = show.frame(at, label, points, {11: 38})
    cue.text = word
    score.cues.append(cue)


def _cuts(n):
    start, _, (a, b), choices = _phrase(n)
    index = n - start
    lead = choices[index % len(choices)]
    step = (index // 2) % 3
    specs = lead(a, b, step)
    if HAZE[0] <= n < HAZE[1]:
        return f"Haze · {lead.__name__.replace('_', ' ')}", specs
    if n in (10, 46, 70):
        return "Riser · Folded edge", motion.strobe(motion.scissor(a, b, step)[:6])
    answer = motion.scissor(b, a, (step + 1) % 3)
    merged = [piece for pair in zip((specs * 4)[:6], (answer * 3)[:6]) for piece in pair]
    return lead.__name__.replace("_", " ").capitalize(), merged


def cues(lyrics=None):
    from .. import library

    score = motion.Score(GRID, bar)
    score.beams(-BAR0 / BAR, "Edge in the dark", motion.scissor(motion.BLUE, motion.WHITE, 0))
    pictures = {
        1: (0, "Silver handle", 235), 5: (1, "Blade tests the hinge", 250),
        12: (3, "Blade snaps wide", 278), 18: (2, "Crosscut reflection", 265),
        27: (3, "Long bevel", 295), 42: (1, "Blade folds in", 252),
        48: (3, "White blade after the prism", 287), 52: (2, "Beveled reflection", 275),
        62: (3, "Last full blade", 286), 69: (1, "Fold to the handle", 246),
    }
    knots = {8: "badge", 21: "diamond", 30: "pair", 55: "hexagon", 65: "halo"}
    words = {15: ("NASTY", "Red bevel"), 29: ("EDGE", "A blade crosses"), 50: ("NASTY", "Prism afterimage"),
             63: ("CHROME", "Steel glint"), 72: ("NASTY", "Final title hit")}
    native = {start: (end, look) for start, end, look in BUILTINS}
    for n in range(CREDITS):
        if any(start < n < end for start, end, _ in BUILTINS) or n in (2, 3):
            continue
        _, colors, (a, b), _ = _phrase(n)
        if n in DROPS:
            score.dark(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}")
            specs = motion.burst()[:8] if n == PEAK else motion.also(motion.scissor(a, b, n % 3), zoom=219)
            score.beams(n, "Impact · Prism edge" if n == PEAK else "Impact · Edge snaps open", specs)
        elif n == 73:
            score.beams(n, "Last red edge · Crossed beams",
                        motion.also(motion.lattice(a, b, 1), zoom=222, hmove=227))
        elif n in native:
            end, look = native[n]
            score.cues += library.get(look).cues(bar(n), hold=(end - n) * BAR)
        elif n in pictures:
            step, label, size = pictures[n]
            points = icons.icon("chrome_blade", step, colors, size)
            points += motion.segs([((-302, -239), (-174, -239)), ((174, -239), (302, -239))], colors[0])
            score.frame(n, label, points, {8: 149, 9: 139, 11: 42})
        elif n in knots:
            cue = library.get(f"logo:knot_{knots[n]}").cues(bar(n), colors=colors)[0]
            cue.cnf[5] = 0
            cue.cnf[11] = 48
            score.cues.append(cue)
        elif n in words:
            word, label = words[n]
            _text(score, bar(n), f"Title accent · {label}", word, colors[0])
        else:
            label, specs = _cuts(n)
            score.beams(n, label, specs)
    _text(score, TITLE_ONSET, "Title accent · First voice attack", "NASTY", "blue")
    _text(score, bar(75), "Credits · Original artist", "SKEPTA", "red")
    _text(score, bar(76.4), "Credits · Garage remix", "KIRA", "blue")
    score.dark(DURATION - .35, "End")
    return show.build(show.chain(sorted(score.cues, key=lambda cue: cue.at)))


def slot_report(lyrics=None, words=True):
    return f"{TITLE_ONSET:.3f}s  {where(TITLE_ONSET)} · First voice attack"
