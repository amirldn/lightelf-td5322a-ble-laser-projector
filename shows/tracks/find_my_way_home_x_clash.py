"""LC's two tracks cross in a rail map, where a house shape doubles as a switch
point. Amber marks the return route, cyan lights the tunnels, white is home.

139.999 BPM carries the two-bar loop in the opening mid band. The 93.337
and 105 fits lose that loop. The bass starts climbing in bar 15 and confirms
the first full bar at 27.962 s. After the breakdown beginning at bar 64,
a pickup leads the main low return at 137.677 s.

* 0–15: outline of a house, then track crossings and a small moving signal.
* 16–63: full amber/cyan rails, a native tunnel, then several turns through
  the same junction in tighter and wider beam pairs.
* 64–79: rails and moving overhead wires in eight bars of haze. The
  outline returns in cyan with short platform slats on the vocal pickup.
* 80–125: rainbow switch point, a native world map, then tunnel green and
  cold white over the late bass change. The map returns at different angles.
* 126 onward: the rails pull in past the windows until the house closes.
  LC and the two titles stay at the station while the beat fades.
"""
from __future__ import annotations

from lightelf import show
from .. import icons, motion


TITLE = 'Find My Way Home X Clash'
ARTIST = 'LC'
AUDIO = "music/find-my-way-home-x-clash.mp3"
DURATION = 250.02
BPM = 139.999
BAR0 = 0.533
GRID = motion.Grid(BPM)
BAR = GRID.beat * 4
BLACKOUT_LEAD = 1.13
PEAK = 80
DROPS = (16, 80)
HAZE = (65, 73)
BUILTINS = ((33, 36, 'prog:animation_a:46'), (103, 106, 'prog:animation_a:1'))
CREDITS = 141
FONT = 'Times Roman'
SECTIONS = (
    (0, 'Home signal'),
    (8, 'Set of points'),
    (16, 'Drop · Amber crossing'),
    (33, 'Native · Rail tunnel'),
    (36, 'Drop · Through the junction'),
    (52, 'Drop · Switched tracks'),
    (64, 'Trackside'),
    (65, 'Haze · Overhead wires'),
    (73, 'Platform approach'),
    (80, 'Peak · Prism junction'),
    (96, 'Drop · Green return route'),
    (103, 'Native · Route map'),
    (106, 'Drop · Map comes alive'),
    (122, 'Drop · Cold rails'),
    (135, 'Station approach'),
    (141, 'Credits'),
)

# These figures answer the same motif differently after each change in the track.
PHRASES = (
    (0, ('cyan', 'white'),
     (motion.CYAN, motion.WHITE), (motion.rails, motion.ladder, motion.iris, motion.weave, motion.fan_scan, motion.cross_click)),
    (8, ('yellow', 'cyan'),
     (motion.GOLD, motion.CYAN), (motion.fan_scan, motion.weave, motion.rails, motion.scissor, motion.ladder, motion.gate_rush)),
    (16, ('yellow', 'cyan'),
     (motion.GOLD, motion.CYAN), (motion.rails, motion.lattice, motion.tunnel, motion.weave, motion.gate_rush, motion.cross_click, motion.ladder, motion.fan_scan)),
    (36, ('cyan', 'yellow'),
     (motion.CYAN, motion.GOLD), (motion.curtain, motion.star_chase, motion.gate_rush, motion.weave, motion.cross_click, motion.tunnel, motion.ladder)),
    (52, ('yellow', 'white'),
     (motion.GOLD, motion.WHITE), (motion.scissor, motion.ladder, motion.weave, motion.lattice, motion.fan_scan, motion.gate_rush)),
    (64, ('blue', 'cyan'),
     (motion.BLUE, motion.CYAN), (motion.rails, motion.fan_scan, motion.curtain, motion.gate_rush)),
    (73, ('cyan', 'white'),
     (motion.CYAN, motion.WHITE), (motion.ladder, motion.iris, motion.gate_rush, motion.cross_click, motion.weave, motion.rails)),
    (80, ('cyan', 'white'),
     (motion.CYAN, motion.WHITE), (motion.lattice, motion.rails, motion.star_chase, motion.ladder, motion.tunnel, motion.weave, motion.fan_scan)),
    (96, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.cross_click, motion.gate_rush, motion.scissor, motion.ladder, motion.fan_scan, motion.tunnel)),
    (106, ('green', 'cyan'),
     (motion.GREEN, motion.CYAN), (motion.weave, motion.rails, motion.lattice, motion.fan_scan, motion.star_chase, motion.cross_click)),
    (122, ('cyan', 'white'),
     (motion.CYAN, motion.WHITE), (motion.tunnel, motion.ladder, motion.gate_rush, motion.lattice, motion.iris, motion.rails)),
    (135, ('yellow', 'white'),
     (motion.GOLD, motion.WHITE), (motion.scissor, motion.rails, motion.ladder, motion.fan_scan)),
)
HAZE_BEAMS = (motion.rails, motion.weave, motion.sweep, motion.fan_scan, motion.curtain, motion.tunnel, motion.gate_rush, motion.scissor)
PICTURES = (
    (2, 0, 'Home from the platform'),
    (10, 1, 'Turn to the switch'),
    (17, 2, 'Amber switch opens'),
    (24, 3, 'Junction turns over'),
    (29, 1, 'Through the first home signal'),
    (40, 2, 'Cut across the junction'),
    (47, 3, 'Arrival rails'),
    (57, 2, 'The other track crosses'),
    (63, 0, 'Station watch'),
    (74, 1, 'Back to the junction'),
    (81, 3, 'Full-width link'),
    (87, 2, 'Outbound rail switches'),
    (97, 1, 'Arrival lamp'),
    (111, 3, 'Map route comes to life'),
    (119, 2, 'Rail crossing from above'),
    (129, 1, 'Turn toward the windows'),
    (139, 0, 'Home at last'),
)
WORDS = (
    (5, 'HOME', 'Opening loop', 'white'),
    (14, 'FIND MY WAY', 'First rise', 'white'),
    (21, 'CLASH', 'Bass counterpoint', 'white'),
    (43, 'HOME', 'Approach signal', 'white'),
    (60, 'CLASH', 'Last crossing', 'white'),
    (77, 'HOME', 'A signal returns', 'white'),
    (84, 'FIND MY WAY', 'Prism junction', 'white'),
    (108, 'CLASH', 'Through the map', 'white'),
    (123, 'HOME', 'Return line', 'white'),
)
KNOTS = {12: 'viewfinder', 27: 'hexagon', 46: 'diamond', 61: 'target', 83: 'halo', 100: 'roundel', 124: 'pair', 136: 'badge'}
CREDIT_CARDS = ((141, 'LC', 'Mashup'), (143, 'FIND MY WAY|HOME X CLASH', 'Edit title'))


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds):
    n = round((seconds - BAR0) / BAR, 8)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _home_switch(step):
    shift = (0, 15, 29, 43)[step]
    house = [(-62, -59), (-62, 24), (0, 79), (62, 24), (62, -59), (-62, -59)]
    doorway = [(-16, -59), (-16, -18), (16, -18), (16, -59)]
    rails = [
        [(-95, -82), (-36, -33 + shift), (5, 9), (80, 68 - shift)],
        [(-78, -87), (-26, -37 + shift), (16, 4), (96, 58 - shift)],
    ]
    sleepers = [[(-76 + 15*i, -70 + 12*i), (-60 + 15*i, -77 + 12*i)] for i in range(4)]
    return [(0, house), (0, doorway), *((1, rail) for rail in rails),
            *((0, sleeper) for sleeper in sleepers),
            (1, [(-31, 11), (-15, 11), (-15, 27), (-31, 27), (-31, 11)])]


icons.add({"home_switch": icons.Icon(_home_switch, 4, {8: 151}, "a little house crossed by switching rails")},
          {"home_switch": (3, {"architecture", "transport"})})


def _phrase(n):
    return next(row for row in reversed(PHRASES) if n >= row[0])


def _lettering(score, n, text, label, scheme, ink):
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, scheme, 104)
    else:
        points = motion.lettering(text, FONT, scheme, height=155, budget=94, width=318)
    points += motion.segs([((-306, -132), (-200, -132)), ((200, -132), (306, -132))], ink)
    score.frame(n, label, points, {11: 38}, text=text)


def _figure(score, n, phase, label, colors):
    points = icons.icon('home_switch', phase, colors, 279)
    points += motion.segs([((-301, -263), (-230, -263)), ((230, -263), (301, -263))], colors[0])
    score.frame(n, label, points, {8: 151, 11: 46})


def _beams(score, n, start, a, b, patterns):
    k = (n - start) % len(patterns)
    step = ((n - start) // 3) % 3
    pattern = patterns[k]
    if HAZE[0] <= n < HAZE[1]:
        pattern = HAZE_BEAMS[n - HAZE[0]]
        score.beams(n, f"Haze · {pattern.__name__.replace('_', ' ')}", pattern(a, b, step)[:12])
    elif n + 1 in DROPS:
        flashes = pattern(a, b, step)[:4]
        score.beams(n, 'Riser · Points switch', motion.strobe(flashes))
    else:
        lead = pattern(a, b, step)
        tail = motion.rails(b, a, (step + 1) % 3)
        if n >= 16 and not 64 <= n < 80:
            specs = [*lead[:4], *tail[:4], *lead[-4:]]
        else:
            specs = [*lead[:6], *motion.fan_scan(b, a, step)[2:6]]
        score.beams(n, pattern.__name__.replace("_", " ").capitalize(), specs)


def _impact(score, n, a, b):
    score.dark(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}")
    if n == PEAK:
        score.beams(n, 'Impact · Prism junction', motion.burst()[:8])
    else:
        score.beams(n, "Impact · Switch opens", motion.also(motion.gate_rush(a, b, 0)[:6], zoom=221))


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
        elif n == 64:
            score.beams(n, "Trackside · Signal wires",
                        motion.also(motion.weave(motion.CYAN, motion.WHITE, 1), hmove=219, vmove=201))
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
        _lettering(score, n, text, f"Credits · {label}", "white", 'cyan')
    score.dark(DURATION - .25, "End")
    return show.build(show.chain(score.cues))


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{bar(n):7.3f}s  {where(bar(n))} · {label}" for n, _, label, _ in WORDS)
