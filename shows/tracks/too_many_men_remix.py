"""A gate counts people through a club entrance. The queue eventually spills
into the room and the gate spins free.

The actual entrances at 29.720 and 74.035 s are exactly 24 measures apart
at 130.005 BPM, whose 1.846 s period also repeats the spoken pattern in
bars 0–7. The 97.503 candidate catches the three-over-four bass emphasis.
The low end yields after its final 131.265 s entrance accent.

* 0–6: three figures, green indicators and a stiff white title card.
* 7–14: overhead ticket lanes in beam-only haze as hats advance.
  The ticket lanes close into a full-bar riser at 15.
* 16–31: orange entry lamps follow the shuffling bass. A native dancer takes
  over after the turnstile crosses the frame.
* 32–39: paired red/white lanes narrow while the bass drains.
* 40–55: a single rainbow release and then the green native dancer.
* 56–73: the lines grow angular as the remix switches emphasis back to the
  first bass figure. Cool green and white lamps thin as the room empties.
* 74–end: placards credit the original artist and both remixers.
"""
from __future__ import annotations

from lightelf import show
from .. import icons, motion


TITLE = 'Skepta - Too Many Men (MXTT HXLL & MAX90000 remix)'
ARTIST = 'User 🦍'
AUDIO = "music/too-many-men-remix.mp3"
DURATION = 148.097
BPM = 130.005
BAR0 = 0.193
GRID = motion.Grid(BPM)
BAR = GRID.beat * 4
BLACKOUT_LEAD = 1.13
PEAK = 40
DROPS = (16, 40)
HAZE = (7, 15)
BUILTINS = ((22, 25, 'prog:animation_b:2'), (47, 50, 'prog:animation_b:3'))
CREDITS = 74
FONT = 'Roman Duplex'
VOICE_BAR = 3.368
SECTIONS = (
    (0, 'Count at the door'),
    (7, 'Haze · Ticket lanes'),
    (16, 'Drop · Entry opens'),
    (22, 'Native · Dancer'),
    (25, 'Drop · Queue inside'),
    (32, 'Lines narrow'),
    (40, 'Peak · Gate spins'),
    (47, 'Native · Green dancer'),
    (50, 'Drop · Crowd release'),
    (56, 'Drop · Gate crossing'),
    (64, 'Door lights fade'),
    (74, 'Credits'),
)

# These figures answer the same motif differently after each change in the track.
PHRASES = (
    (0, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.rails, motion.fan_scan, motion.ladder, motion.scissor, motion.orbit, motion.cross_click)),
    (8, ('yellow', 'white'),
     (motion.GOLD, motion.WHITE), (motion.curtain, motion.weave, motion.sweep, motion.rails)),
    (16, ('yellow', 'red'),
     (motion.GOLD, motion.RED), (motion.gate_rush, motion.ladder, motion.scissor, motion.cross_click, motion.lattice, motion.pinwheel)),
    (25, ('yellow', 'red'),
     (motion.GOLD, motion.RED), (motion.fan_scan, motion.lattice, motion.star_strobe, motion.ladder, motion.gate_rush, motion.weave)),
    (32, ('red', 'white'),
     (motion.RED, motion.WHITE), (motion.weave, motion.scissor, motion.ladder, motion.rails, motion.tunnel, motion.iris)),
    (40, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.cross_click, motion.fan_scan, motion.pinwheel, motion.lattice, motion.gate_rush)),
    (50, ('green', 'yellow'),
     (motion.GREEN, motion.GOLD), (motion.star_chase, motion.rails, motion.gate_rush, motion.weave, motion.lattice)),
    (56, ('yellow', 'red'),
     (motion.GOLD, motion.RED), (motion.gate_rush, motion.star_strobe, motion.cross_click, motion.ladder, motion.scissor, motion.pinwheel)),
    (64, ('green', 'white'),
     (motion.GREEN, motion.WHITE), (motion.curtain, motion.scissor, motion.rails, motion.lattice, motion.gate_rush, motion.fan_scan)),
)
HAZE_BEAMS = (motion.rails, motion.curtain, motion.fan_scan, motion.weave, motion.sweep, motion.scissor, motion.tunnel, motion.gate_rush)
PICTURES = (
    (2, 0, 'Single entry'),
    (5, 1, 'Two at the gate'),
    (17, 2, 'Three figures through'),
    (21, 3, 'Open turnstile'),
    (26, 2, 'Queue floods the room'),
    (34, 1, 'One lane closes'),
    (41, 3, 'Gate swings free'),
    (53, 3, 'Fast turnstile'),
    (59, 2, 'The crowd doubles back'),
    (65, 1, 'One lane opens'),
    (71, 0, 'Last person leaves'),
)
WORDS = (
    (VOICE_BAR, 'TOO MANY', 'First repeated voice', 'white'),
    (18, 'MEN', 'Bass arrival', 'white'),
    (29, 'FULL', 'Floor fills', 'white'),
    (36, 'MAKE ROOM', 'Lane narrows', 'white'),
    (42, 'TOO MANY', 'Gate release', 'white'),
)
KNOTS = {6: 'diamond', 20: 'target', 30: 'pair', 44: 'badge', 57: 'hexagon', 69: 'halo'}
CREDIT_CARDS = ((74, 'SKEPTA', 'Original artist'), (76, 'MXTT HXLL', 'Remix'), (78, 'MAX90000', 'Remix'))


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds):
    n = round((seconds - BAR0) / BAR, 8)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _turnstile(step):
    bars = [(0, [(-92, -70), (-92, 69), (-65, 69), (-65, -70)]),
            (0, [(64, -70), (64, 69), (92, 69), (92, -70)]),
            (1, [(-66, -10), (-8, 14), (66, 11 - 14 * step)]),
            (0, [(-13, -67), (-13, 7), (13, 7), (13, -67)])]
    for i in range(min(3, step + 1)):
        x = (0, -41, 42)[i]
        y = 54 - 25 * (i > 0)
        bars.extend([(1, [(x - 9, y), (x, y + 10), (x + 9, y), (x, y - 9), (x - 9, y)]),
                     (1, [(x - 14, y - 19), (x, y - 12), (x + 14, y - 19), (x + 14, y - 30)])])
    return bars


icons.add({"club_turnstile": icons.Icon(_turnstile, 4, {8: 149}, "three clubgoers at a rotating turnstile")},
          {"club_turnstile": (3, {"party", "people"})})


def _phrase(n):
    return next(row for row in reversed(PHRASES) if n >= row[0])


def _lettering(score, n, text, label, scheme, ink):
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, scheme, 104)
    else:
        points = motion.lettering(text, FONT, scheme, height=155, budget=94, width=318)
    points += motion.segs([((-291, -123), (-163, -123)), ((173, -123), (291, -123))], ink)
    score.frame(n, label, points, {11: 38}, text=text)


def _figure(score, n, phase, label, colors):
    points = icons.icon('club_turnstile', phase, colors, 288)
    points += motion.segs([((-309, -242), (-270, -242)), ((270, -242), (309, -242))], colors[0])
    score.frame(n, label, points, {8: 149, 11: 49})


def _beams(score, n, start, a, b, patterns):
    offset = int(n - start)
    k = offset % len(patterns)
    step = (offset // 3) % 3
    pattern = patterns[k]
    if HAZE[0] <= n < HAZE[1]:
        pattern = HAZE_BEAMS[n - HAZE[0]]
        score.beams(n, f"Haze · {pattern.__name__.replace('_', ' ')}", pattern(a, b, step)[:12])
    elif n + 1 in DROPS:
        flashes = pattern(a, b, step)[:4]
        score.beams(n, 'Riser · The last ticket', motion.strobe(flashes))
    else:
        lead = pattern(a, b, step)
        reply = motion.gate_rush(b, a, step)
        specs = [*lead[:4], *reply[2:6], *lead[-4:]]
        score.beams(n, pattern.__name__.replace("_", " ").capitalize(), specs)


def _impact(score, n, a, b):
    score.dark(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}")
    if n == PEAK:
        score.beams(n, 'Impact · Gate spins free', motion.burst()[:8])
    else:
        score.beams(n, "Impact · Turnstile opens", motion.also(motion.gate_rush(a, b, 0)[:6], zoom=232))


def cues(lyrics=None):
    from .. import library

    score = motion.Score(GRID, bar)

    pictures = {n: (step, name) for n, step, name in PICTURES}
    words = {n: (word, name, scheme) for n, word, name, scheme in WORDS}
    native = {begin: (end, look) for begin, end, look in BUILTINS}
    entry_bars = [0, 1, 2, VOICE_BAR, 4.25, *range(5, CREDITS)]
    for n in entry_bars:
        if any(begin < n < end for begin, end, _ in BUILTINS):
            continue
        start, colors, (a, b), patterns = _phrase(n)
        if n in DROPS:
            _impact(score, n, a, b)
        elif n in (45, 61):
            label = "Bodies in the room" if n == 45 else "The turnstile crosses again"
            score.beams(n, label, motion.also(motion.lattice(a, b, n % 3), zoom=225, hmove=224))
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
        _lettering(score, n, text, f"Credits · {label}", "white", 'red')
    score.dark(DURATION - .25, "End")
    return show.build(show.chain(score.cues))


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{bar(n):7.3f}s  {where(bar(n))} · {label}" for n, _, label, _ in WORDS)
