"""Risky Roadz (ArchiTek's Running Edit) · BBK / ArchiTek.

The tagged MP3 runs 140.618 s, with its last sound at about 137.21 s.
Bass flux fits 140.003 BPM with a 60 ms beat phase. The sparse pickup
starts in bar 7 and the clear kick at 13.764 s confirms the next bar line.
The bass envelope correlates at .971 over eight bars and .402 over four.
The loop stays intact through the vocal changes, right up to the cut.

  0–7    A single headlight finds the shoulder. Parallel beams spread into
         an amber/cyan carriageway as the drum pickup comes forward.
  8–23   White lane paint lands with the first full kick. A roadside sign
         carries the title, then the outer lanes swing into violet.
 24–39   Repeated bass phrases open into a flyover. Its chevrons fork at
         each turnaround, and the second pass banks the other way.
 40–55   Cooler streetlights and a hexagonal underpass. The road runs
         forward through the constant rhythm while the midrange changes.
 56–69   Red and white approach lights open into one spectral crossover
         on the strong bass return in bar 62. Then the road narrows.
 70–82   The shoulders recede to the original gold line. BBK, ArchiTek
         and the title resolve as separate signs over the instrumental tail.

Squared-off Futural lettering and upward road perspective. The title is
set on the first drum phrase, independent of the voice.
"""

from lightelf import art, show

from .. import icons, motion as m


TITLE = "BBK -  Risky Roadz (ArchiTek's Running Edit)"
ARTIST = "ArchiTek"
AUDIO = "music/risky-roadz-running-edit.mp3"
DURATION = 140.618

BPM, BAR0 = 140.003, .060
BEAT = 60 / BPM
BAR = 4 * BEAT
GRID = m.Grid(BPM)

DROPS = (8, 62)
PEAK = 62
SECTIONS = (
    (0, "Headlights"),
    (8, "First drum phrase"),
    (16, "Lane split"),
    (24, "Flyover"),
    (32, "Opposite carriageway"),
    (40, "Underpass"),
    (48, "Streetlights"),
    (56, "Approach lights"),
    (62, "Spectral crossover"),
    (70, "Receding road"),
    (76.5, "Credits"),
)
BUILTINS = {
    28: "prog:animation_b:12",
    44: "prog:animation_a:46",
}
LOGOS = {
    13: "knot_viewfinder",
    34: "knot_diamond",
    51: "knot_hexagon",
    73: "knot_halo",
}
HAZE = (
    m.sweep, m.twin, m.scissor, m.rails, m.fan_scan, m.weave, m.curtain, m.lattice,
)
ROUTES = (
    m.rails, m.gate_rush, m.ladder, m.scissor,
    m.tunnel, m.orbit, m.iris, m.cross_click,
)


def bar(n, beat=0):
    return BAR0 + (4 * n + beat) * BEAT


def where(seconds):
    n = (seconds - BAR0) / BAR
    name = next((name for first, name in reversed(SECTIONS) if n >= first - 1e-6),
                "Headlights")
    return f"{name} | bar {int(n + 1e-6)}"


def slot_report(lyrics=None, words=False):
    return "No lyric slots. The title sign lands on the first drum phrase."


def _road(k):
    """Lane edges and painted dashes, then split chevrons and a flyover."""
    bend = (0, -17, 18, 0)[k]
    road = [
        (0, [(side * 96, -85), (bend + side * 54, -19), (bend + side * 23, 56)])
        for side in (-1, 1)
    ]
    road.extend((1, [(bend * scale, low), (bend * (scale + .16), high)])
                for scale, low, high in ((0, -77, -49), (.38, -29, -7), (.72, 9, 25), (.92, 38, 49)))
    if k >= 1:
        road.extend((1, [(bend + side * 36, 47), (bend + side * 60, 77),
                         (bend + side * 84, 47)]) for side in (-1, 1))
    if k == 3:
        road.extend((0, [(side * 28, 64), (side * 65, 93), (side * 96, 64)])
                    for side in (-1, 1))
    return road


icons.add(
    {"road_interchange": icons.Icon(_road, 4, {11: 76}, "a road splitting under flyover chevrons")},
    {"road_interchange": (4, {"road", "geometry", "haze"})},
)


def _palette(n):
    if n < 8 or n >= 70:
        return "yellow", m.GOLD, m.CYAN
    if n < 24:
        return "cyan", m.CYAN, m.VIOLET
    if n < 40:
        return "purple", m.VIOLET, m.WHITE
    if n < 56:
        return "blue", m.BLUE, m.CYAN
    return "red", m.RED, m.WHITE


def _program(at, label, steps, beats=4):
    return show.program(at, label, GRID.fit(steps, beats))


def _drive(n):
    _, a, b = _palette(n)
    if n < len(HAZE):
        pattern = HAZE[n]
        steps = m.busy(pattern(a, b, n), "twist")[:8]
        return _program(bar(n), f"Headlights · {pattern.__name__}", steps)

    lap, turn = divmod(n - 8, 8)
    pattern = ROUTES[(turn + 2 * lap) % len(ROUTES)]
    strips = m.busy(pattern(a, b, lap + turn), ("twist", "flip", "pump")[lap % 3])
    # The road's downbeat is a narrow set of parallel strips. At the end of
    # the repeating bass phrase the strips open out to the white shoulder.
    lane = m.spec(m.RAILS, color=a, rotate=(56, 8)[lap % 2], vmove=192, zoom=174)
    chevron = m.spec(m.VEE, color=b, rotate=(64, 4)[lap % 2], vmove=219, zoom=153)
    shoulder = m.spec(m.SIDES, color=b, rotate=220, hmove=186)
    steps = ([lane, *strips, chevron, shoulder] * 2)[:12]
    steps[5] = chevron
    steps[-1] = m.OFF if turn in (3, 7) else shoulder
    return _program(bar(n), f"Carriageway · {pattern.__name__}", steps)


def _impact(n):
    _, a, b = _palette(n)
    if n == PEAK:
        colors = m.RAINBOW
        steps = [
            m.spec(shape, color=color, rotate=214, zoom=190, vmove=186)
            for shape, color in zip((m.RAILS, m.VEE, m.WEDGES, m.STAR8,
                                     m.SIDES, m.X, m.SHARDS, m.FAN5), colors, strict=True)
        ]
        return _program(bar(n), "Spectral crossover · downbeat", steps, 4)
    steps = [
        m.spec(m.RAILS, color=m.WHITE, rotate=246, zoom=137, vmove=207),
        m.spec(m.SIDES, color=b, rotate=207, hmove=195),
        m.spec(m.WEDGES, color=a, rotate=218, zoom=170),
    ]
    return _program(bar(n), "Lane opening · downbeat", steps, 2)


def _road_frame(at, label, k, size, color):
    points = icons.icon("road_interchange", k, (color, "white"), size=size)
    return show.frame(at, label, points, {11: 140})


def _sign(at, text, label, color="white"):
    points = m.lettering(text, "Futural", color, 146, y=19, width=318, budget=95)
    # Flat roadside paint sits under the lettering. Corner ticks stay outside it.
    points += art.to_points([[(-254, -104), (-254, -136), (254, -136), (254, -104)]],
                            m.C["yellow"], steps=2)
    return show.frame(at, label, points, {11: 35})


def cues(lyrics=None):
    """The local edit's sound-led score. The optional lyrics argument is unused."""
    from ..library import get

    road = {
        18: (1, 258), 25: (2, 272), 37: (3, 285), 47: (2, 270),
        59: (3, 291), 65: (3, 300), 75: (0, 205),
    }
    impact_frames = {
        8: _road_frame(bar(8) + .82, "Fresh lane paint", 0, 235, "cyan"),
        62: _road_frame(bar(63), "Full interchange", 3, 300, "red"),
    }
    cards = {
        10: _sign(bar(10), "RISKY ROADZ", "Roadside title", "cyan"),
        76.5: _sign(bar(76.5), "BBK", "Artist credit"),
        78: _sign(bar(78), "ARCHITEK", "Edit credit"),
        79.5: _sign(bar(79.5), "RISKY ROADZ", "Closing title", "gold"),
    }
    score = []
    for n in range(76):
        ink = _palette(n)[0]
        if n in DROPS:
            score.extend([show.blackout(bar(n) - 1.13, "Lights out"),
                          _impact(n), impact_frames[n]])
        elif n == 9:
            score.append(_program(bar(n, 1), "Shoulder sweep", m.sweep(m.CYAN, m.WHITE, 1)[:4], 2))
        elif n == 63:
            continue
        elif n in BUILTINS:
            score.extend(get(BUILTINS[n]).cues(bar(n), hold=2 * BAR))
        elif n - 1 in BUILTINS:
            continue
        elif n in LOGOS:
            logo = get(f"logo:{LOGOS[n]}").cues(bar(n), colors=(ink, "white"))[0]
            logo.cnf[5], logo.cnf[11] = 0, 128
            score.append(logo)
        elif n in road:
            k, size = road[n]
            score.append(_road_frame(bar(n), "Road perspective", k, size, ink))
        elif n in cards:
            score.append(cards[n])
        else:
            score.append(_drive(n))
    score.extend(cards[n] for n in (76.5, 78, 79.5))
    score.append(show.blackout(DURATION - .16, "Road closed"))
    return show.build(show.chain(score))
