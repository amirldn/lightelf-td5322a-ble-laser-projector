"""A buoy measures two tides in Macca's mashup. It starts small and distant,
gets swallowed by the first prism wave and returns in the second swell.

132.001 gives the strongest kick flux compared with 88.002 or 99.003.
The intro's repeating lower pulse drops out during bar 15 (28.57 s).
The bass entry begins its phrase at 57.661 s and returns at 159.478 s.
The second run's low hit is delayed within the bar, as in the first run.

* 0–15: dark blue water; white catches at the buoy beginning with the
  opening beat and the voice rise at 11.184 s.
* 16–23: eight haze-only bars, broad water sheets changing on the
  exposed drum pattern. 24–30: compress the waves before release.
* 31–62: one prism crest and cobalt wash. A native leaping fish breaks
  the surface after the first phrase, then the buoy is carried out.
* 63–86: slack tide, amber glint, native whale in the quieter middle.
  A storm build climbs onto the new repeating bass.
* 87–112: swept-blue crests with white splashes. The buoy reappears
  below a quieter final wave, followed by Dave, Skepta and Macca.
"""
from __future__ import annotations

from lightelf import show
from .. import icons, motion


TITLE = 'Something In The Water x Dave & Skepta (Macca Mashup)'
ARTIST = 'Macca'
AUDIO = "music/something-in-the-water-mashup.mp3"
DURATION = 215.4
BPM = 132.001
BAR0 = 1.298
GRID = motion.Grid(BPM)
BAR = GRID.beat * 4
BLACKOUT_LEAD = 1.13
PEAK = 31
DROPS = (31, 87)
HAZE = (16, 24)
BUILTINS = ((43, 46, 'prog:animation_a:21'), (72, 76, 'prog:animation_a:32'))
CREDITS = 113
FONT = 'Times Italic'
FIRST_VOICE = 11.184
VOICE_BAR = (FIRST_VOICE - BAR0) / BAR
SECTIONS = (
    (0, 'Night water'),
    (8, 'White buoy'),
    (16, 'Haze · Long waves'),
    (24, 'Wave compresses'),
    (31, 'Peak · Prism tide'),
    (43, 'Native · Leaping fish'),
    (46, 'Drop · Offshore crest'),
    (63, 'Slack tide'),
    (72, 'Native · Whale'),
    (76, 'Last ripples'),
    (79, 'Storm builds'),
    (87, 'Drop · Second tide'),
    (103, 'Drop · Moving offshore'),
    (113, 'Credits'),
)

# These figures answer the same motif differently after each change in the track.
PHRASES = (
    (0, ('blue', 'white'),
     (motion.BLUE, motion.WHITE), (motion.tunnel, motion.orbit, motion.curtain, motion.rails, motion.fan_scan, motion.weave)),
    (8, ('cyan', 'white'),
     (motion.CYAN, motion.WHITE), (motion.iris, motion.lattice, motion.fan_scan, motion.pinwheel, motion.tunnel, motion.gate_rush)),
    (16, ('blue', 'cyan'),
     (motion.BLUE, motion.CYAN), (motion.sweep, motion.rails, motion.fan_scan, motion.curtain)),
    (24, ('blue', 'white'),
     (motion.BLUE, motion.WHITE), (motion.iris, motion.scissor, motion.tunnel, motion.gate_rush, motion.weave, motion.ladder, motion.fan_scan)),
    (31, ('blue', 'cyan'),
     (motion.BLUE, motion.CYAN), (motion.tunnel, motion.bloom, motion.iris, motion.gate_rush, motion.curtain, motion.star_chase, motion.scissor, motion.pinwheel)),
    (46, ('cyan', 'white'),
     (motion.CYAN, motion.WHITE), (motion.bloom, motion.tunnel, motion.cross_click, motion.weave, motion.iris, motion.pinwheel, motion.star_chase)),
    (63, ('yellow', 'blue'),
     (motion.GOLD, motion.BLUE), (motion.orbit, motion.rails, motion.fan_scan, motion.lattice, motion.curtain, motion.gate_rush, motion.tunnel)),
    (79, ('blue', 'white'),
     (motion.BLUE, motion.WHITE), (motion.scissor, motion.ladder, motion.tunnel, motion.weave, motion.fan_scan, motion.iris)),
    (87, ('cyan', 'blue'),
     (motion.CYAN, motion.BLUE), (motion.bloom, motion.iris, motion.tunnel, motion.cross_click, motion.pinwheel, motion.star_chase, motion.gate_rush)),
    (103, ('blue', 'white'),
     (motion.BLUE, motion.WHITE), (motion.curtain, motion.rails, motion.tunnel, motion.fan_scan, motion.lattice, motion.weave)),
)
HAZE_BEAMS = (motion.sweep, motion.curtain, motion.weave, motion.rails, motion.fan_scan, motion.tunnel, motion.scissor, motion.gate_rush)
PICTURES = (
    (3, 0, 'Buoy on flat water'),
    (9, 1, 'First upright buoy'),
    (13, 2, 'Water tilts the buoy'),
    (26, 1, 'Buoy catches the swell'),
    (32, 3, 'Buoy in the first wave'),
    (38, 2, 'Crest overturns'),
    (48, 3, 'Buoy beyond the break'),
    (54, 1, 'Buoy in cobalt light'),
    (61, 2, 'Last breakwater'),
    (65, 0, 'Buoy stands at slack tide'),
    (70, 1, 'Small amber swell'),
    (78, 0, 'Still ahead of the storm'),
    (84, 2, 'Buoy leans before the tide'),
    (88, 3, 'White buoy out of the crest'),
    (95, 2, 'Buoy rolls'),
    (105, 1, 'Water retreats'),
    (111, 0, 'Back on flat water'),
)
WORDS = (
    (VOICE_BAR, 'WATER', 'First clear voice accent', 'white'),
    (12, 'TIDE', 'Intro swell', 'white'),
    (28, 'WATER', 'Gathering wave', 'white'),
    (35, 'SURGE', 'First release', 'white'),
    (50, 'WATER', 'Offshore crest', 'white'),
    (67, 'TIDE', 'Slack tide', 'white'),
    (81, 'WATER', 'Second rise', 'white'),
    (108, 'WATER', 'Quiet returning wave', 'white'),
)
KNOTS = {11: 'halo', 29: 'diamond', 41: 'viewfinder', 58: 'roundel', 69: 'badge', 93: 'pair', 109: 'target'}
CREDIT_CARDS = ((113, 'DAVE &|SKEPTA', 'Original artists'), (115, 'MACCA', 'Mashup'))


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


def where(seconds):
    n = round((seconds - BAR0) / BAR, 8)
    if n < 0:
        return "Count-in"
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {int(n)}:{1 + 4 * (n % 1):.2f}"


def _buoy(step):
    offset = (-6, 6, 25, 40)[step]
    hull = [(-47, -19), (49, -19), (31, -36), (-29, -36), (-47, -19)]
    mast = [(-10, -19), (-17 + offset, 53), (12 + offset, 53), (10, -19), (-10, -19)]
    lamp = [(-20 + offset, 56), (-12 + offset, 75), (9 + offset, 75), (16 + offset, 56), (-20 + offset, 56)]
    waves = [
        [(-96, -46), (-62, -40), (-27, -51), (12, -43), (44, -51), (91, -44)],
        [(-85, -65), (-52, -59), (-20, -68), (15, -61), (53, -69), (82, -60)],
    ]
    return [(0, hull), (0, mast), (1, lamp), *((1, wave) for wave in waves),
            (1, [(7 + offset, 63), (34 + offset, 69), (53 + offset, 77)])]


icons.add({"tide_buoy": icons.Icon(_buoy, 4, {8: 143, 11: 62}, "a coast buoy leaning against two wavelets")},
          {"tide_buoy": (3, {"water", "transport"})})


def _phrase(n):
    return next(row for row in reversed(PHRASES) if n >= row[0])


def _lettering(score, n, text, label, scheme, ink):
    if "|" in text:
        points = motion.stacked(text.split("|"), FONT, scheme, 104)
    else:
        points = motion.lettering(text, FONT, scheme, height=155, budget=94, width=318)
    points += motion.segs([((-300, -144), (-172, -138)), ((172, -138), (300, -144))], ink)
    score.frame(n, label, points, {11: 38}, text=text)


def _figure(score, n, phase, label, colors):
    points = icons.icon('tide_buoy', phase, colors, 280)
    points += motion.segs([((-311, -221), (-254, -229)), ((254, -229), (311, -221))], colors[0])
    score.frame(n, label, points, {8: 143, 11: 62})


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
        score.beams(n, 'Riser · Wave steepens', motion.strobe(flashes))
    else:
        lead = pattern(a, b, step)
        crest = motion.tunnel(b, a, step)
        specs = [*lead[:5], *crest[1:6], *lead[-3:]]
        score.beams(n, pattern.__name__.replace("_", " ").capitalize(), specs)


def _impact(score, n, a, b):
    score.dark(bar(n) - BLACKOUT_LEAD, f"Blackout before {n}")
    if n == PEAK:
        score.beams(n, 'Impact · First prism crest', motion.burst()[:8])
    else:
        opening = motion.spec(motion.ARCHES, "arcs", color=b, wave=202, vmove=217)
        retreat = motion.also(motion.tunnel(a, b, 0)[1:6], zoom=232)
        score.beams(n, "Impact · Second tide", [opening, *retreat])


def cues(lyrics=None):
    from .. import library

    score = motion.Score(GRID, bar)
    score.beams(-BAR0 / BAR, "Count-in", motion.twin(motion.BLUE, motion.WHITE, 0))
    pictures = {n: (step, name) for n, step, name in PICTURES}
    words = {n: (word, name, scheme) for n, word, name, scheme in WORDS}
    native = {begin: (end, look) for begin, end, look in BUILTINS}
    entry_bars = [*range(5), VOICE_BAR, 6.25, *range(7, CREDITS)]
    for n in entry_bars:
        if any(begin < n < end for begin, end, _ in BUILTINS):
            continue
        start, colors, (a, b), patterns = _phrase(n)
        if n in DROPS:
            _impact(score, n, a, b)
        elif n == 91:
            score.beams(n, "Second crest crosses the room",
                        motion.also(motion.lattice(a, b, 1), zoom=224, vmove=221))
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
        _lettering(score, n, text, f"Credits · {label}", "white", 'blue')
    score.dark(DURATION - .25, "End")
    return show.build(show.chain(score.cues))


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{bar(n):7.3f}s  {where(bar(n))} · {label}" for n, _, label, _ in WORDS)
