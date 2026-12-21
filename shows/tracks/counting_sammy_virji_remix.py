"""Counting (Sammy Virji Remix) by Hamdi and Sammy Virji.

The local cut opens on one. Each four-bar call starts with four quarter
notes. Some calls splice two more pairs into the space before the next one.
The drawing introduces the count, the digit fills the wall on fast beats,
then the picture returns with four. The second drop is instrumental, so
the spectrum burst and the beam solos have the wall to themselves.
"""

from lightelf import show

from .. import icons, motion as m
from . import _club

TITLE = 'Counting (Sammy Virji Remix)'
ARTIST = 'Hamdi, Sammy Virji'
AUDIO = "music/counting-sammy-virji-remix.mp3"
DURATION = 214.961633
BPM, BAR0 = 134, 0.019
GRID = m.Grid(BPM)
BAR = 4 * GRID.beat


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * GRID.beat


# Six points take 96 ms. With the command gap and slack that's 446 ms
# of a 448 ms beat. Keep the entire LCD glyph, including blank moves.
DIGITS = {
    1: [[(-28, 32), (0, 60), (0, -60)], [(-28, -60), (28, -60)]],
    2: [[(-36, 60), (36, 60), (36, 0), (-36, 0), (-36, -60), (36, -60)]],
    3: [[(-36, 60), (36, 60), (36, -60), (-36, -60)], [(-26, 0), (36, 0)]],
    4: [[(-36, 60), (-36, -6), (42, -6)], [(25, 60), (25, -60)]],
}


def _digit(value, scale=1, y=0):
    return [(1, [(a * scale, y + b * scale) for a, b in path]) for path in DIGITS[value]]


def _box(x, y, w, h):
    return [(x-w, y-h), (x-w, y+h), (x+w, y+h), (x+w, y-h), (x-w, y-h)]


def calculator(k):
    """One bright key and its matching single digit."""
    parts = [(0, _box(0, 0, 78, 99)), (0, _box(0, 51, 62, 38))]
    for i, key in enumerate("789456123"):
        down = int(key) == k + 1
        parts.append((1 if down else 0, _box((i % 3 - 1) * 44, -9 - i // 3 * 34,
                                            18 if down else 11, 13 if down else 8)))
    return parts + _digit(k + 1, .5, 51)


def beat_abacus(k):
    """Slide one more bead left on each count."""
    parts = [(0, _box(0, 0, 98, 47)), (0, [(-98, 0), (98, 0)])]
    for i in range(4):
        moved = i <= k
        x = i * 22 + (-84 if moved else 18)
        parts.append((int(moved), [(x-9, 0), (x, 24), (x+9, 0), (x, -24), (x-9, 0)]))
    return parts


def _die(k):
    spots = ((0, 0),) if k == 0 else ((-44, 44), (44, -44))
    if k == 2:
        spots += ((0, 0),)
    if k == 3:
        spots += ((44, 44), (-44, -44))
    return [(0, _box(0, 0, 86, 86))] + [(1, _box(x, y, 10, 10)) for x, y in spots]


def _steps(k):
    path = [(-88, -88)]
    for i in range(k + 1):
        path.extend([(-88 + 44*i, -44 + 44*i), (-44 + 44*i, -44 + 44*i)])
    return [(0, path), (1, [path[-1], (path[-1][0], -88), path[0]])]


def _candles(k):
    cake = [(0, _box(0, -44, 90, 38)), (0, [(-90, -34), (90, -34)])]
    for i in range(k + 1):
        x = (i - k/2) * 42
        cake.extend([(0, _box(x, 16, 8, 22)),
                     (1, [(x, 44), (x-10, 58), (x+3, 82), (x+10, 58), (x, 44)])])
    return cake


MOTIF = "counting_calculator"
icons.add({
    MOTIF: icons.Icon(calculator, 4, {11: 20}, calculator.__doc__),
    "beat_abacus": icons.Icon(beat_abacus, 4, {11: 50}, beat_abacus.__doc__),
})
PICTURES = {MOTIF: calculator, "abacus": beat_abacus, "fingers": icons.fingers,
            "tally": icons.tally, "die": _die, "steps": _steps, "candles": _candles}

ACTS = (
    (0, "First call", ("green", "white"), (m.rails, m.cross_click, m.ladder)),
    (8, "Two wires", ("cyan", "green"), (m.twin, m.scissor, m.curtain)),
    (16, "Gold echoes", ("yellow", "white"), (m.sweep, m.ladder, m.gate_rush)),
    (24, "Tally", ("yellow", "green"), (m.ladder, m.cross_click, m.star_chase, m.scissor)),
    (40, "Overflow", ("purple", "yellow"), (m.iris, m.orbit, m.pinwheel, m.fan_scan)),
    (56, "Reset", ("blue", "cyan"), (m.rails, m.weave, m.twin)),
    (64, "Green echoes", ("green", "yellow"), (m.ladder, m.tunnel, m.gate_rush)),
    (72, "Counters fly", ("red", "yellow"), (m.star_chase, m.lattice, m.gate_rush, m.fan_scan)),
    (88, "Double time", ("cyan", "green"), (m.weave, m.ladder, m.iris)),
    (96, "Last total", ("yellow", "purple"), (m.scissor, m.orbit, m.pinwheel)),
    (112, "Tail", ("blue", "white"), (m.rails, m.twin)),
)

SECTIONS = tuple((n, label) for n, label, *_ in ACTS)
DROPS = (24, 40, 71.9375)
PEAK = DROPS[-1]
CARDS = ((2, "COUNTING"), (82, "HAMDI"), (85, "SAMMY VIRJI"))

# Four-bar starts transcribed from the MP3. No call between bars 72 and 87.
CALLS = (
    (0, "tally"), (4, MOTIF), (8, "fingers"), (12, "abacus"),
    (16, MOTIF), (20, "die"), (24, "fingers"), (28, "steps"),
    (32, "abacus"), (36, "candles"), (40, "die"), (44, MOTIF),
    (48, "steps"), (52, "tally"), (56, "candles"), (60, "fingers"),
    (64, "abacus"), (68, MOTIF), (88, "die"), (92, "tally"),
    (96, "candles"), (100, "steps"), (104, "fingers"), (108, "abacus"),
    (112, MOTIF), (116, "fingers"),
)
PAIRS = {16, 24, 32, 64, 88, 96, 112}
# Only the clipped end of "four" survives the filter in these breaks.
CLIPS = {40, 48, 104}


def _marks():
    for n, picture in CALLS:
        for beat in range(4):
            yield bar(n, beat), picture, beat + 1
        if n in PAIRS:
            for beat in (10, 14):
                yield bar(n, beat), picture, 3
                yield bar(n, beat + 1), picture, 4
        if n in CLIPS:
            yield bar(n, 11.5), picture, 4


VOICE = tuple(_marks())


def where(seconds):
    return _club.caption(SECTIONS, bar, seconds)


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{at:7.2f}  {name:20} {value}" for at, name, value in VOICE)


def _illustration(name, value, colors):
    parts = PICTURES[name](value - 1)
    if name == MOTIF:
        return icons.render(parts, colors, size=314)
    return (icons.render(parts, colors, size=186, x=-144)
            + icons.render(_digit(value), colors, size=270, x=202))


def _counts(s):
    previous = -10
    for i, (at, name, value) in enumerate(VOICE, 1):
        colors = next(colors for n, _, colors, _ in reversed(ACTS) if bar(n) <= at)
        colors = (colors[0], "white")
        detailed = at - previous > GRID.beat * 1.5 and not (name == "tally" and value == 1)
        if detailed:
            points = _illustration(name, value, colors)
        else:
            points = icons.render(_digit(value), (colors[value % 2],), size=368 + 34 * value)
        role = f"Voice {i}"
        cue = show.frame(at, f"{role} · {name if detailed else 'LCD'} · {value}", points)
        s._add(cue, role=role, text=str(value), names=(name,) if detailed else ())
        previous = at

    # Resolve the rapid four into a still of the same quantity, then release
    # to beams. The short echo pairs run straight into the next call.
    for n, name in CALLS:
        colors = next(colors for start, _, colors, _ in reversed(ACTS) if start <= n)
        cue = s.frame(n, f"{name} · four", _illustration(name, 4, (colors[0], "white")),
                      beat=5, text="4")
        cue.names = (name,)
        cue.role = "resolve"


def cues(lyrics=None):
    s = _club.Stage(GRID, bar)
    _counts(s)
    for n in DROPS:
        s.dark(bar(n) - 1, "Breath before drop")
    attack = [m.spec(m.STAR12, "lines", color=(m.RED, m.WHITE)[i % 2], size=size, rotate=spin)
              for i, (size, spin) in enumerate(((0, 227), (28, 180), (0, 212), (55, 245)))]
    s.beams(PEAK, "Display bursts", m.also(attack, flow=235), 2)
    s.beams(PEAK, "Spectrum", m.also(m.star_chase(m.WHITE, m.RED, 2)[:6], flow=212), 2, beat=2)
    for n, text in CARDS:
        s.frame(n, "Bill · " + text, m.lettering(text, scheme="mint", height=160), {11: 30}, text=text)
    s.dark(DURATION - 0.25, "House dark")
    for cue in s.cues:
        show.encode(cue)

    for n in range(120):
        start, label, colors, patterns = next(a for a in reversed(ACTS) if a[0] <= n)
        j = n - start
        pattern = patterns[j % len(patterns)]
        a, b = map(_club.COLORS.get, colors if j % 2 == 0 else colors[::-1])
        specs = pattern(a, b, j // len(patterns) % 3)[:12]
        if 73 < n <= 75:
            specs = m.also(specs, flow=235)
        if not s.beams_at(bar(n), f"{label} · {pattern.__name__}", specs, 4):
            s.beams_at(bar(n), f"{label} · pickup", specs[:4], 2)
    return show.build(show.chain(s.cues))
