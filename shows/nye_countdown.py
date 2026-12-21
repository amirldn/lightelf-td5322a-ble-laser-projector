"""NYE 2026 → 2027. Eagle Rock.

23:50  A ring starts to close, one step a minute. A waterline becomes a skyline. Turn the skyline into a sundial,
       a pendulum, then an hourglass. One minute marker per chapter.
23:55  The clock ticks at 120 BPM. Sheets multiply into a woven tunnel.
23:57  Goodbye 2026. The clock hand turns into the party seal as the DJ fades.
23:59  The ring closes at twenty-eight and drains away with the bass. Three still
       digits, a dark beat, then one white sunburst just before zero.
00:00  A spinning rainbow wheel on the kick. The ring bursts outwards into
       a vortex and flings its colours out into the first fireworks.
T+48s  Point out the real fireworks and let the wall go dark. Call everyone
       back in lowercase before the white sunburst on the drop.

All times are landing times relative to midnight. The score runs even if
Spotify is unavailable. Only the projector animates between transmissions.
"""

from __future__ import annotations

import dataclasses
import math
import sys
from pathlib import Path

from lightelf import art
from lightelf.program import Scene
from lightelf.show import Cue, blackout, chain, frame, is_program, program
from shows import eagle_rock as track, settings
from shows.settings import LOGO_MARK, PARTY_NAME

C = art.COLORS
DIGIT_BUDGET = 45  # <= ~0.4 s on the wire, so one digit per second always fits


# --- drawings ------------------------------------------------------------------

def pts(strokes, color: str, steps: int = 2, budget: int = art.DRAW_POINT_BUDGET):
    return art.to_points(strokes, C[color], steps=steps, budget=budget)


def words(msg: str, color: str, height: float, *, font: str = "Futural", y: float = 0,
          budget: int = art.DRAW_POINT_BUDGET):
    return pts(art.text(msg, height=height, y=y, font=font), color, budget=budget)


def logo(name: str, color: str, size: int = 560, y: int = 0, budget: int = art.DRAW_POINT_BUDGET):
    """An SVG from settings.LOGO_DIR as one frame; a placeholder knot if the file is missing."""
    path = settings.LOGO_DIR / name
    if path.is_file():
        return art.svg_points(str(path), C[color], size=size, y=y, steps=2 if budget <= 30 else 3, budget=budget)
    if name not in _MISSING:
        _MISSING.add(name)
        print(f"note: logo {path} not found; drawing a placeholder knot (see shows/settings.py)", file=sys.stderr)
    return placeholder_mark(color, size=size, y=y, budget=budget)


_MISSING: set[str] = set()


def placeholder_mark(color: str, size: int = 560, y: int = 0, budget: int = art.DRAW_POINT_BUDGET):
    """A trefoil knot in one continuous stroke, scaled like an SVG logo (largest side = size)."""
    ts = [2 * math.pi * i / 72 for i in range(73)]
    raw = [(math.sin(t) + 2 * math.sin(2 * t), math.cos(t) - 2 * math.cos(2 * t)) for t in ts]
    xs, ys = [p[0] for p in raw], [p[1] for p in raw]
    scale = size / max(max(xs) - min(xs), max(ys) - min(ys))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    stroke = [[(px - cx) * scale, (py - cy) * scale + y] for px, py in raw]
    # The generic mark must also fit short song slots scored for a simple SVG.
    return pts([stroke], color, steps=2, budget=min(budget, 32))


def split_name(name: str, first_line_words: int | None = None) -> tuple[str, str]:
    """Two title lines: the first N words, then the rest (default: as even as the words allow)."""
    w = name.split()
    if len(w) < 2:
        return name, ""
    n = first_line_words if first_line_words is not None else len(w) // 2
    n = min(max(n, 1), len(w) - 1)
    return " ".join(w[:n]), " ".join(w[n:])


def two_line_name(top: str, bottom: str, top_h: float, bottom_h: float, top_y: float = 95, bottom_y: float = -115,
                  name: str = PARTY_NAME):
    a, b = split_name(name, 1 if top_h > bottom_h else None)
    if not b:
        return words(a, top, top_h)
    return art.combine(words(a, top, top_h, y=top_y), words(b, bottom, bottom_h, y=bottom_y))


def two_lines(top: str, bottom: str, c1: str, c2: str, h1: float = 150, h2: float = 110, budget: int = 156):
    """Two centred lines of text sharing one frame's point budget (fewer points = sooner on the wall)."""
    return art.combine(words(top, c1, h1, y=95, budget=budget // 2), words(bottom, c2, h2, y=-110, budget=budget // 2))


def clock_face(ring: str = "blue", ticks: str = "cyan", hands: str = "white"):
    """A clock at 11:59 (hour hand up, minute hand one tick short of 12)."""
    minute = math.radians(90 + 6)  # 59 minutes = 6 degrees anticlockwise of 12
    hands_color, hands = hands, [[0, 115], [0, 0], [175 * math.cos(minute), 175 * math.sin(minute)]]
    return art.combine(
        pts([art.circle(230, segments=36)], ring),
        pts(art.rays(12, 195, 230), ticks),
        pts([hands], hands_color),
    )


def burst(colors: tuple[str, ...], rays: int = 16, inner: float = 50, outer: float = 260, ring: str | None = None):
    """Firework peony: rays in alternating colours, optional ring and sparkle dots."""
    parts = []
    all_rays = art.rays(rays, inner, outer)
    for i, color in enumerate(colors):
        parts.append(pts(all_rays[i::len(colors)], color))
    dots = [[[x, y], [x + 3, y + 3]] for x, y in (p[1] for p in art.rays(rays, 0, min(outer + 45, 330), rotate_deg=90 + 180 / rays))]
    parts.append(pts(dots, "white"))
    if ring:
        parts.append(pts([art.circle(inner + 25, segments=16)], ring))
    return art.combine(*parts)


def willow():
    """Willow burst: sparks fly out, then gravity bends them down (the 'release' shape)."""
    strokes = []
    for i in range(12):
        a = math.radians(90 + 30 * i)  # sparks launched all round the burst point
        vx, vy = 170 * math.cos(a), 170 * math.sin(a)
        strokes.append([[vx * t, 110 + vy * t - 110 * t * t] for t in (0.2, 0.45, 0.7, 0.95, 1.2)])
    return art.combine(pts(strokes[::2], "yellow"), pts(strokes[1::2], "white"),
                       pts([art.circle(22, cy=110, segments=8)], "red"))


def year_rainbow(year: str, height: float = 250):
    """Each digit of the year in its own colour (one frame, four colours)."""
    colors = ["red", "yellow", "green", "cyan"]
    full = art.text(year, height=height, font="Roman Duplex")
    # Hershey glyphs sit side by side, so a stroke's mean x tells which character it is.
    width = 2 * max(abs(x) for s in full for x, _ in s)
    parts = []
    for stroke in full:
        cx = sum(x for x, _ in stroke) / len(stroke)
        slot = min(len(year) - 1, int((cx + width / 2) / (width / len(year))))
        parts.append(pts([stroke], colors[slot % len(colors)]))
    return art.combine(*parts)


def digit(text: str, color: str, *, font: str = "Futural", height: float = 260, extra=None, extra_color=None):
    """A countdown digit (<= DIGIT_BUDGET points), optionally with an ornament."""
    parts = [pts(art.text(text, height=height, font=font), color)]
    if extra:
        parts.append(pts(extra, extra_color or color))
    return art.combine(*parts, budget=DIGIT_BUDGET)


def lightning(color: str = "white"):
    """A forked lightning bolt, drawn without entering a firmware effect family."""
    main = [[-40, 300], [35, 120], [-25, 95], [60, -100], [5, -120], [80, -310]]
    fork = [[35, 120], [130, 40]]
    fork2 = [[60, -100], [-60, -210]]
    return pts([main, fork, fork2], color, steps=6)


def happy_new_year(palette=("red", "yellow", "green", "cyan", "purple")):
    """HAPPY / NEW YEAR in two lines, each word its own colour (replaces the Christmas-family card)."""
    top = words("HAPPY", palette[0], 150, y=90)
    new = art.shift(words("NEW", palette[1], 90), dx=-175, dy=-110)
    year = art.shift(words("YEAR", palette[2], 90), dx=170, dy=-110)
    return art.combine(top, new, year)


def party_title():
    """Opening title: first word big, the rest small. Single-stroke font: Roman Duplex costs ~2x the points."""
    return two_line_name("white", "cyan", 160, 85)


def party_name_after():
    """After midnight the year has moved on, so no '2026' (it also would not fit in 160 points)."""
    return two_line_name("cyan", "purple", 130, 130, top_y=85)


def end_card():
    return art.combine(logo(LOGO_MARK, "white", size=300, y=95, budget=90),
                       words("2027", "white", 90, y=-170))


# --- the show ------------------------------------------------------------------

def cues() -> list[Cue]:
    """The show, in order. A Program list starts when it lands, even over a drawing. The mode switch after it only
    made the send longer, so the look came up 0.4-0.5 s early (filmed 2026-12-21). Send every list alone. The runner
    adds the switch to the first list after a connection. The host likes the encore as it is, so it keeps its timing."""
    out = chain(_cues())
    for cue in out:
        if is_program(cue) and not cue.label.startswith("Encore"):
            cue.commands = cue.commands[:1]
    wrong = [c.label for c in out if c.effect]
    if wrong:
        raise ValueError(f"countdown cannot use firmware family effects (title-card flash): {wrong}")
    return out


def spark(radius: float = 230, y: float = 0, squash: float = 1.0, lean: float = 0.0):
    """The Claude spark: a twelve-ray star, warm (red rays, yellow heart). squash/lean pose it for the bow."""
    points = pts(art.spark(radius), "red")
    out = []
    for px, py, color, *rest in points:
        if color and math.hypot(px, py) < radius * 0.45:
            color = C["yellow"]
        out.append([round(px + lean * py), round(py * squash + y), color, *rest])
    return out


def fine_words(msg: str, color: str, height: float, font: str, budget: int, y: float = 0):
    """Text simplified by shape (Douglas-Peucker, as for SVG logos) rather than by thinning every n-th point,
    so serif and script lettering keeps its curves inside the point budget."""
    from lightelf import svg
    segments = [[[round(x), round(py), C[color]] for x, py in stroke]
                for stroke in art.text(msg, height=height, y=y, font=font)]
    fitted = svg.fit_segments_to_point_budget(segments, max_points=budget, steps_per_segment=2, initial_tolerance=0.5)
    return svg.drawing_to_points(fitted, steps_per_segment=2)


def script_lines(top: str, bottom: str, color: str, height: float = 125, budget: int = 156):
    """Two lines of joined-up script, the budget shared by letter count."""
    share = round(budget * len(top) / (len(top) + len(bottom)))
    return art.combine(fine_words(top, color, height, "Script", share, y=80),
                       fine_words(bottom, color, height, "Script", budget - share, y=-100))


def mini_spark(radius: float, x: float = 0, y: float = 0, rays: int = 12):
    """A small Claude spark drawn as bare rays (two points each), alternating red and yellow."""
    strokes = art.rays(rays, radius * 0.25, radius, cx=x, cy=y)
    out = []
    for i, ray in enumerate(strokes):
        out += pts([ray], "red" if i % 2 else "yellow")
    return out


def claude_lockup(pose: str = "up"):
    """The spark beside a serif "Claude", like the wordmark; pose "bow" squashes and tips the spark forward."""
    height, radius = 102, 55
    word = fine_words("Claude", "white", height, "Times Roman", 118)
    xs = [q[0] for q in word]
    gap = radius * 0.5
    left = -(2 * radius + gap + max(xs) - min(xs)) / 2
    if pose == "bow":
        mark = art.shift(spark(radius, squash=0.55, lean=0.35), left + radius, -radius * 0.25)
    else:
        mark = art.shift(spark(radius), left + radius, height * 0.33)
    return art.combine(art.fit_point_budget(mark, 30), art.shift(word, left + 2 * radius + gap - min(xs), 0))


# Anthropic's official Claude artwork, if you have it: put the press-kit SVGs (anthropic.com/press-kit) in this
# gitignored folder as claude-spark.svg and claude-wordmark.svg. They are trademarks, so they are never committed;
# without them the credits fall back to the drawn spark and the serif lockup above.
PRIVATE_LOGOS = Path(__file__).resolve().parent.parent / "logos"
CLAUDE_ART_DIR = PRIVATE_LOGOS / "claude"


def _claude_svg(name: str):
    path = CLAUDE_ART_DIR / name
    return path if path.is_file() else None


def _warm(points: list[list[int]], radius: float, cx: float = 0, cy: float = 0):
    """Colour a spark like the clay original as near as the laser can: yellow heart, red tips."""
    return [[x, y, (C["yellow"] if math.hypot(x - cx, y - cy) < radius * 0.5 else C["red"]) if c else 0, *rest]
            for x, y, c, *rest in points]


def official_spark(radius: float = 230):
    """The press-kit Claude spark traced from its SVG outline; the drawn spark if the file is missing."""
    path = _claude_svg("claude-spark.svg")
    if path is None:
        return spark(radius)
    return _warm(art.svg_points(str(path), 7, size=round(radius * 2), budget=120), radius)


def claude_wordmark():
    """The real Claude lettering on its own (outline, traced from the press-kit wordmark), kept near 125 points so
    it sits solid on the wall (the 150-point lockup flickered on camera); the serif lockup if the file is missing."""
    path = _claude_svg("claude-wordmark.svg")
    if path is None:
        return claude_lockup()
    from dataclasses import replace
    from lightelf import svg
    drawing = svg.read_svg(str(path))
    # The supplied horizontal lockup includes the spark on the left. Reframe the
    # remaining paths too, or the empty spark slot makes the type small and off-centre.
    paths = tuple(s for s in drawing.segments if min(x for x, _ in s.points) > drawing.view_box[2] * .2)
    xs, ys = zip(*(point for s in paths for point in s.points))
    letters = replace(drawing, segments=paths, view_box=(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)))
    segments = svg.prepare_laser_segments(svg.transform_segments(letters, size=670, y=0),
                                          color_map={c: C["white"] for c in range(1, 8)})
    fitted = svg.fit_segments_to_point_budget(segments, max_points=130, steps_per_segment=2, initial_tolerance=1.0)
    return svg.drawing_to_points(fitted, steps_per_segment=2)


def spark_pose(pose: str = "up", radius: float = 150):
    """The official spark alone, upright or taking a bow (squashed and tipped forward), about 90 points."""
    path = _claude_svg("claude-spark.svg")
    mark = _warm(art.svg_points(str(path), 7, size=round(radius * 2), budget=92), radius) if path else spark(radius)
    if pose == "bow":
        mark = [[round(x + 0.4 * y), round(y * 0.5) - 40, c, *rest] for x, y, c, *rest in mark]
    return mark


def happy_new_year_card():
    """The sign-off: a small spark over "Happy New Year" in script."""
    return art.combine(mini_spark(48, y=150), fine_words("Happy New Year", "yellow", 125, "Script", 134, y=-40))


def _hype(start: float) -> list[Cue]:
    """ARE / YOU / READY? one word a second, each between more sheets of light (in haze: a floor and a ceiling
    closing on the word), then all of it, shaking. A DJ's build before the drop; no warm colour yet."""
    from shows import reel
    return [
        blackout(start, "Dark: a breath before the question"),
        frame(start + 1.5, "ARE (one sheet of light under and over it)",
              art.combine(words("ARE", "white", 230, budget=40), reel.rails(1, "blue", 215))),
        frame(start + 2.5, "YOU (two sheets)",
              art.combine(words("YOU", "cyan", 260, budget=40), reel.rails(2, "blue", 215))),
        frame(start + 3.5, "READY? (three sheets, closing in)",
              art.combine(words("READY?", "white", 300, budget=50), reel.rails(3, "blue", 150))),
        frame(start + 5, "ARE YOU READY?! (shaking, louder)",
              art.combine(two_lines("ARE YOU", "READY?!", "white", "cyan", 150, 190, budget=110), reel.rails(1, "purple", 300)),
              {11: 230}),   # a fast warp shakes the words but keeps them readable (a zoom mirrors text half the time)
        blackout(start + 8, "Blackout before the count"),
    ]


def _on_downbeat(at: float, label: str, steps: list[Scene]) -> Cue:
    """A new list plays as soon as it arrives, even over a drawing. The projector doesn't reset its step
    timer: slot one stays up until its own length has passed since the previous step began, then slot two plays. So
    never put a long hold in slot one: lead with one firmware tick of the opening look, and the list opens on it."""
    lead = [dataclasses.replace(steps[0], seconds=.1)] if len(steps) > 1 else []
    hit = program(at, label, lead + steps)
    # Time the list itself to the downbeat. A trailing mode switch starts it early.
    hit.commands = hit.commands[:1]
    return hit


def _ring(size: int, seconds: float, color: int) -> Scene:
    from shows import motion as m
    return Scene("arcs", m.RING, seconds, {"color": color, "size": size})


def _drain() -> Cue:
    """A cone narrows to one thread as the bass leaves the recording (it is gone by T-21.75)."""
    from shows import motion as m
    sizes = (0, 0, 6, 12, 20, 30, 42, 56, 72, 90, 110, 130, 150, 170, 188, 204, 216, 226)
    tenths = (3, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 255)
    return _on_downbeat(34.65 - track.DROP, "Haze · the light drains with the bass",
                        [_ring(s, n / 10, m.BLUE if s < 90 else m.WHITE) for s, n in zip(sizes, tenths)])


def _ring_bursts() -> Cue:
    """The ring that took ten minutes to close rushes outwards, then opens into the spiral."""
    from shows import motion as m
    return _on_downbeat(track.BAR, "The ring bursts open", [
        *[_ring(size, .1, color) for color in (m.RED, m.GREEN) for size in (190, 150, 110, 74, 40, 14)],
        Scene("arcs", m.SWIRL, 25.5, {"color": m.OWN, "rotate": 184})])


def _blade(at: float, label: str, color: int) -> Cue:
    """One sheet of light, turning slowly. In haze it is the whole room."""
    from shows import motion as m
    return _on_downbeat(at, label, [Scene("lines", m.LINE, 25.5, {"color": color, "rotate": 134})])


# A finished drawing goes dark, then shows whole this long after it lands (12 cards filmed twice, 0.20-0.27 s).
DRAWING_APPEARS = .2


def rainbow_star(reach: float = 320):
    """Twenty-four beams through the middle: twelve diameters, so it uploads in 0.26 s."""
    colors = ("red", "yellow", "green", "cyan", "blue", "purple")
    out = []
    for i in range(12):
        x, y = reach * math.cos(math.pi * i / 12), reach * math.sin(math.pi * i / 12)
        out += pts([[[-x, -y], [x, y]]], colors[i % 6], steps=2)
    return out


def _count() -> list[Cue]:
    """10..4: every digit stands in a gate of beams rising from the bottom corners. The gate gains a beam every
    two seconds and trembles a little harder every second (one motion, rising). 3-2-1: the beams are gone and
    nothing moves. A tiny white star grows out of the 1, cuts to black, and opens as 24 rainbow beams on the kick.
    Digits land early so that they appear on the second; 2 and 1 a little more, to leave the star its build."""
    from shows import motion as m, reel
    out = []
    for i, n in enumerate(range(10, 3, -1)):
        beams = 1 + i // 2
        tremor = (0, 60, 90, 120, 150, 185, 220)[i]
        points = art.combine(digit(str(n), ("white", "cyan")[i % 2], height=220 if n == 10 else 300),
                             reel.gate(beams, "purple" if n == 4 else "blue"), budget=DIGIT_BUDGET + 16)
        out.append(frame(-n - DRAWING_APPEARS, f"{n} in a gate of {2 * beams} beams" + (", still" if not tremor else f", trembling ({tremor})"),
                         points, {11: tremor} if tremor else None))

    # The star is a drawing, and the projector hides an upload while its own animation runs. So the white star
    # grows over the upload, the wall blinks black as the drawing lands, and all 24 beams appear at zero.
    grow = [Scene("lines", m.STAR8, .1, {"color": m.WHITE, "rotate": 225, "size": size})
            for size in (222, 210, 195, 178, 158)]
    grow.append(dataclasses.replace(grow[-1], seconds=25.5))
    return out + [
        frame(-3.25, "3 alone, still", digit("3", "cyan", font="Roman Duplex", height=200)),
        frame(-2.35, "2 still, bigger", digit("2", "white", font="Roman Duplex", height=280)),
        frame(-1.45, "1 still, huge", digit("1", "white", font="Roman Duplex", height=340)),
        _on_downbeat(-.84, "A tiny white star grows out of the 1", grow),
        frame(-DRAWING_APPEARS, "MIDNIGHT · 24 rainbow beams", rainbow_star(), {6: 225}),
    ]


def ring_arc(degrees: float, radius: float):
    """The countdown ring, drawn clockwise from the top. It stays open until 28."""
    return pts([art.circle(radius, segments=max(3, round(26 * degrees / 360)), start_deg=90, sweep_deg=-degrees)], "blue")


def minute_marker(minute: int):
    """The time inside the ring, one step nearer to closing every minute."""
    small = [[round(x * .8), round(y * .8), *rest] for x, y, *rest in marker(f"{minute}:00")]
    return art.combine(small, ring_arc(round(360 * (11 - minute) / 11.5), 325))


def marker(text: str):
    """A minutes-to-go marker: thin numerals over a short rule. Quiet on purpose."""
    # The three second-by-second readings must also leave time to see the previous one.
    digits = (fine_words(text, "white", 120, "Futural", 52, y=35) if text.startswith("0:")
              else words(text, "white", 120, y=35))
    return art.combine(digits, pts([[[-210, -75], [210, -75]]], "cyan", steps=4))


def _study(start, end, steps):
    """Fit a library study to one chapter, keeping its relative holds."""
    scale = (end - start) / sum(step.hold for step in steps)
    at = start
    for step in steps:
        if step.scenes:
            yield program(at, step.label, _tint(step.scenes, 48))
        elif step.points:
            yield frame(at, step.label, step.points, step.motion)
        else:
            yield blackout(at, step.label)
        at += step.hold * scale


def epilepsy_warning(start):
    """One blink below the same two lines of lettering in both rehearsal and full show."""
    from shows import icons

    text = art.combine(fine_words("EPILEPSY", "white", 110, "Futural", 62, y=154),
                       fine_words("WARNING", "cyan", 110, "Futural", 62))
    eyes = icons.icon("eyes", size=155, y=-165, colors=("white", "cyan"))
    lids = pts([[(x - 68, -165), (x - 35, -185), (x, -192), (x + 35, -185), (x + 68, -165)]
                for x in (-81, 81)], "white")
    return [frame(start + dt, "EPILEPSY WARNING", art.combine(text, pose))
            for dt, pose in ((0, eyes), (2.8, lids), (4.6, eyes))]


def _gathering() -> list[Cue]:
    from shows import ambience_haze, ambience_knots as knots, ambience_titles as titles
    from shows import brand, choreo, reel

    # The same contour grows from a horizon to a clock. Each new minute
    # opens with the time, even if guests only glance up occasionally.
    pendulum = knots.knot_pendulum()
    for step, hold in zip(pendulum, (6, 5, 4, 5)):
        step.hold = hold
    sweep = [
        brand.Step("Clock hand advances", art.combine(
            pts(art.rays(12, 235, 270), "cyan"),
            pts(art.rays(1, 0, 210, rotate_deg=angle), "white"),
            pts([art.circle(290, segments=36, start_deg=90, sweep_deg=angle - 90)], "blue")
        ), None, hold)
        for angle, hold in ((0, 7), (-90, 6), (-180, 4), (-270, 3))
    ]
    chapters = [
        ("estuary", titles.title_rooftops()),
        ("cathedral", titles.title_sundial()),
        ("pendulum", pendulum),
        ("nautilus", knots.knot_hourglass()),
        ("sundial", sweep),
    ]
    out = []
    for minute, (name, picture) in zip(range(10, 5, -1), chapters):
        at = -60 * minute
        air = ambience_haze.SET_PIECES["air_" + name][0]
        out.append(frame(at, f"{minute}:00", minute_marker(minute)))
        if minute == 10:
            out.extend(epilepsy_warning(at + 2.5))
        out.extend([
            *_study(at + (10 if minute == 10 else 5), at + 33, air("aqua")),
            *_study(at + 33, at + 53, picture),
            frame(at + 53, "A-Knot · minute seal", (
                brand.lockup, brand.knot_echo, brand.knot_viewfinder,
                brand.knot_target, brand.lockup)[10 - minute]()),
            blackout(at + 58, "Between minutes"),
        ])

    return out + [
        frame(-300, "5:00", minute_marker(5)),
        program(-294, "The clock starts ticking", _tint(choreo.scenes("seconds_ring"), choreo.WHITE)),
        program(-284, "One sheet turns on the beat", reel.one_beam()),
        *[program(-278 + reel.PHRASE * i, f"The beam multiplies: {label}", scenes)
          for i, (label, scenes) in enumerate(reel.multiply()[1:])],
        frame(-240, "4:00", minute_marker(4)),
        *_study(-236, -212, ambience_haze.SET_PIECES["air_loom"][0]()),
        program(-212, "The loom starts weaving", reel.weave()),
        frame(-204, "A-Knot · inside the lattice", brand.knot_framed(4), {7: 155}),
        frame(-200, "A-Knot · signature in ice", brand.lockup()),
        program(-196, "Through the gate", reel.gate_rush()),
        program(-188, "Tunnel flight", reel.tunnel()),

        frame(-180, "3:00", minute_marker(3)),
        frame(-176, "Clock over the rooftops", art.combine(
            art.shift(titles.title_rooftops()[0].points, dy=-172, scale=.65),
            art.shift(clock_face(), dy=143, scale=.63))),
        frame(-168, "2026 in ice", brand.year_lockup("2026", "ice"), {8: 155}),
        frame(-160, "GOODBYE marquee", brand.gradient(words("GOODBYE", "white", 150), "ice"), {9: 150}),
        *_ceiling(),
        program(-128, "The clock strikes", reel.star_pump()),
        frame(-124, "A-Knot · clock face", brand.knot_target()),

        frame(-120, "2:00", minute_marker(2)),
        *epilepsy_warning(-117.5),
        frame(-109, "Chip · A-Knot inside the clock", _chip_clock(), {6: 135}),
        frame(-106, "Clock at 11:59", clock_face()),
        program(-104, "Lightning", Scene("animation_a", 15, 25, {"color": choreo.WHITE})),
        *_wall(-101, step=3, looks=slice(0, 2)),
        program(-96, "The last sweep", _tint(choreo.scenes("tick_tock"), choreo.WHITE)),
        program(-92, "The dial closes", _tint(choreo.scenes("seconds_ring"), choreo.BLUE)),
        frame(-88, "A-Knot · party title", brand.lockup()),
        frame(-84, "2026!", words("2026!", "white", 230)),
        frame(-80.5, "not for long", year_aside()),
        blackout(-77, "The playlist fades"),
        *_invitation(),
        blackout(-63, "Pause before the last minute"),
        frame(-60, "1:00", minute_marker(1)),
        *[frame(-n, f"0:{n}", marker(f"0:{n}")) for n in (59, 58, 57)],
    ]


def _ceiling():
    """One flat sheet presses lower at shrinking intervals, lifts once, then drops further.
    The host confirmed this stays well above head height. Check it again if the projector moves."""
    at, out = -152.0, []
    for y, hold, color in ((310, 6, "blue"), (260, 5, "blue"), (210, 4, "blue"), (165, 3, "cyan"),
                           (310, 2.5, "blue"), (120, 3.5, "white")):
        out.append(frame(at, f"Haze · the ceiling at {y}", pts([[(-330, y), (330, y)]], color, steps=6)))
        at += hold
    return out


def _invitation():
    """Finish drawing the invitation as the room falls quiet. Leave the minute marker clear."""
    quiet = -track.DROP - track.QUIET_LEAD
    return [
        _message(quiet, ("GATHER", 70), ("ROUND.", 80)),
        _message(quiet + 3.8, ("NYE", 32), ("COUNTDOWN", 120)),
        _message(quiet + 7.6, ("SHOW", 60), ("INCOMING.", 96)),
    ]


def _tint(scenes: list[Scene], color: int) -> list[Scene]:
    """A scene list in one Program colour (for graphics that would otherwise come in their own rainbow)."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": color}) for s in scenes]


def _wall(start: float, step: float = 4.0, looks=slice(None)) -> list[Cue]:
    """The Wall Show: the A-Knot stays in the middle and a new framing of beams lands every two bars."""
    from shows import reel
    return [frame(start + step * i, f"Wall show: {s.label.lower()}", s.points, s.motion)
            for i, s in enumerate(reel.wall_show()[looks])]


def year_aside():
    """A quiet reply on an otherwise empty wall, after the year has cleared."""
    # Lean a single-stroke face so small counters stay open at projector resolution.
    aside = words("not for long", "cyan", 51)
    return [[round(x + .25 * y), y, c, k] for x, y, c, k in aside]


def _message(at, *lines, small=False):
    """Short, stationary cards. Preserve letter corners when fitting the whole phrase."""
    spacing = 115 if small else (154 if len(lines) == 3 else 178)
    parts = [fine_words(line, "cyan" if i == len(lines) - 1 else "white", 60 if small else 115, "Futural", budget,
                        y=spacing * ((len(lines) - 1) / 2 - i))
             for i, (line, budget) in enumerate(lines)]
    return frame(at, " ".join(line for line, _ in lines), art.combine(*parts))


def _chip_reminder():
    """Keep the words still. Echo the spinner's rim, palm crown and three gold corners."""
    rim = pts([art.circle(105, segments=12),
               [(-55, 34), (0, 22), (-28, 72)], [(28, 72), (0, 22), (55, 34)]], "green")
    mark = pts([[(-20, -14), (0, 16), (29, -26)],
                [(10, -56), (-52, -56), (-32, -26)],
                [(40, -39), (52, -56), (24, -56)]], "yellow")
    return [
        frame(225.99 - track.DROP, "MAKE SURE YOU'VE COLLECTED", art.combine(
            fine_words("MAKE SURE", "green", 93, "Futural", 55, y=185),
            fine_words("YOU'VE", "green", 120, "Futural", 39, y=2),
            fine_words("COLLECTED", "green", 89, "Futural", 66, y=-176))),
        frame(229.36 - track.DROP, "YOUR TRINKET CHIP", art.combine(
            fine_words("YOUR", "green", 80, "Futural", 34, y=260),
            fine_words("TRINKET", "green", 106, "Futural", 76, y=128),
            fine_words("CHIP", "green", 122, "Futural", 32, y=-21),
            art.shift(rim + mark, dy=-218))),
    ]


def _chatgpt_credit():
    """The app mark and its name on one card. Keep the SVG private like the press-kit spark."""
    path = PRIVATE_LOGOS / "chatgpt" / "blossom.svg"
    if not path.is_file():
        return words("& chatjippity", "white", 120)
    return art.combine(art.svg_points(str(path), C["white"], size=350, y=95, steps=2, budget=72),
                       fine_words("& chatjippity", "white", 84, "Futural", 86, y=-195))


def _credits() -> list[Cue]:
    # File seconds. Leave the stripped-back drums to the small print.
    d = track.DROP
    return [
        # The logo before this follows an Animation graphic, so it takes 0.75 s to appear after landing.
        # A frame sent during that change is lost. Leave it well clear.
        frame(237.13 - d, "THIS LASER SHOW WAS", two_lines("THIS LASER", "SHOW WAS", "white", "white")),
        frame(239.89 - d, "BROUGHT TO YOU BY", two_lines("BROUGHT", "TO YOU BY", "white", "white")),
        frame(242.65 - d, "Claude · SVG spark", official_spark(242)),
        frame(245.4 - d, "Claude", claude_wordmark()),
        frame(248.6 - d, "& chatjippity", _chatgpt_credit()),
        _message(252.5 - d, ("(strongly", 76), ("prompted", 76), small=True),
        _message(256.7 - d, ("& many tokens", 86), ("spent...)", 74), small=True),
    ]


def _dance_floor(jump=False):
    """A wide shot. Stagger two rows so hands stay clear of the other dancers."""
    from shows import icons

    back = ("free", "dance2", "wave", "dance1", "free")
    front = ("dance1", "twirl", "dance2", "dance1", "dance2")
    if jump:
        back = ("wave", "free", "dance1", "free", "dance2")
        front = ("twirl", "jump", "free", "jump", "dance1")
    dancers = []
    for i, pose in enumerate(back):
        color = ("purple", "cyan")[i % 2]
        dancers += icons.pose(pose, (color,), size=88, x=(i - 2) * 113,
                              y=124 + abs(i - 2) * 12, simple=True)
    for i, pose in enumerate(front):
        color = ("cyan", "yellow", "white", "purple", "yellow")[i]
        dancers += icons.pose(pose, (color, "white"), size=119, x=(i - 2) * 132,
                              y=-148 + abs(i - 2) * 18, mirror=i == 4)
    return dancers


def _laser_break():
    """Three rising Zs above a quiet two-line aside, all on one stationary frame."""
    sleep = [pts([[(x - r, y + r), (x + r, y + r), (x - r, y - r), (x + r, y - r)]], color)
             for x, y, r, color in ((-78, 66, 17, "blue"), (-12, 108, 25, "cyan"), (77, 167, 35, "white"))]
    return art.combine(*sleep,
                       fine_words("(okay lasers are", "white", 56, "Futural", 75, y=-42),
                       fine_words("taking a break)", "cyan", 56, "Futural", 73, y=-140))


def _snare(side, color):
    """A tilted drumhead, tension rods, raised stick and the stick hitting the skin."""
    rim = [[x, y * .31] for x, y in art.circle(200, segments=16, start_deg=0)]
    shell = [[x, y - 144] for x, y in rim[8:]]
    rods = [[(x, y), (x, y - 144)] for x, y in rim[8::2]]
    drum = pts([rim, shell, *rods], color)
    sticks = pts([[(side * 290, 214), (side * 70, 0)],
                  art.circle(10, cx=side * 70, segments=5),
                  [(-side * 292, 148), (-side * 34, 282)],
                  art.circle(10, cx=-side * 34, cy=282, segments=5)], "white")
    strike = pts([[(side * 70, 22), (side * 70, 112)], [(side * 47, 22), (0, 80)]], "yellow")
    return art.combine(drum, sticks, strike)


def _drum_roll():
    """The recorded snare accelerates off grid. Switch on the measured hits in firmware tenths."""
    from shows import motion as m
    # The first stroke lands at 200.51 in the file. Each rim opens out into a
    # larger, coloured drumhead. Keep moving through the roll without blanking.
    steps = [
        Scene("arcs", shape, ticks / 10, {"color": color, "rotate": speed, "size": size})
        for ticks, shape, color, speed, size in (
            (2, m.SAW_RING, m.CYAN, 192, 0), (2, m.RING, m.BLUE, 210, 64),
            (2, m.SAW_RING, m.VIOLET, 216, 0), (1, m.RING, m.CYAN, 220, 55),
            (2, m.IRIS, m.OWN, 224, 0), (1, m.SAW_RING, m.CYAN, 230, 32),
            (255, m.PETALS, m.OWN, 252, 0),
        )
    ]
    return _on_downbeat(200.51 - track.DROP, "Drum roll: expanding rims", steps)


def _gym():
    """A pair of cyan dumbbells on either side of the punchline."""
    weight = pts([[(-57, 0), (57, 0)]] +
                 [[(s * x, -h), (s * x, h)] for s in (-1, 1) for x, h in ((30, 54), (46, 36))], "cyan")
    return art.combine(fine_words("TIME TO", "white", 85, "Futural", 44, y=197),
                       fine_words("HIT THE", "white", 85, "Futural", 46, y=53),
                       fine_words("GYM", "yellow", 140, "Futural", 30, y=-150),
                       art.shift(weight, dx=-272, dy=-150), art.shift(weight, dx=272, dy=-150))


def _decks():
    """Two records, angled needles and a two-channel mixer under the DJ credit."""
    deck = words("DJING", "white", 132, y=170)
    deck += pts([[(-315, 24), (315, 24), (315, -222), (-315, -222), (-315, 24)]], "cyan")
    for side, color in ((-1, "cyan"), (1, "purple")):
        x = side * 183
        deck += pts([art.circle(91, cx=x, cy=-99, segments=20),
                     art.circle(25, cx=x, cy=-99, segments=8)], color)
        deck += pts([[(side * 281, -6), (side * 281, -67), (side * 237, -110)],
                     [(side * 56, 24), (side * 56, -222)],
                     [(side * 23, -18), (side * 23, -129)]], "white")
        y = -70 + side * 25
        deck += pts([[(side * 10, y), (side * 36, y)]], "yellow")
    return deck + pts([[(-32, -174), (32, -174)], [(9, -160), (9, -188)]], "yellow")


def _snake():
    """A coiled green snake with a yellow eye and a forked red tongue."""
    snake = pts([
        [(-38, 42), (-27, 65), (-8, 78), (20, 78), (39, 67), (49, 51),
         (46, 37), (30, 30), (0, 30), (-10, 19), (-6, 6), (22, -7),
         (38, -23), (38, -38), (25, -50), (-14, -51), (-37, -44),
         (-43, -34), (-33, -24), (-9, -22), (-31, -8), (-41, 12), (-38, 42)],
        [(-38, -30), (-59, -38), (-66, -53), (-49, -68), (-15, -75),
         (31, -73), (59, -63), (76, -43), (54, -50), (38, -42)],
    ], "green")
    snake += pts([art.circle(7, cx=15, cy=57, segments=5)], "yellow")
    return snake + pts([[(46, 40), (69, 34), (86, 42)], [(69, 34), (79, 19)]], "red")


def _frog():
    """A sitting green frog, face on, with yellow eyes and a red smile."""
    frog = pts([
        [(-40, -14), (-62, 4), (-64, 24), (-52, 40), (-52, 60), (-38, 72), (-20, 64), (-14, 48),
         (14, 48), (20, 64), (38, 72), (52, 60), (52, 40), (64, 24), (62, 4), (40, -14), (-40, -14)],
        [(-40, -14), (-68, -40), (-74, -68), (-32, -68), (-20, -46), (20, -46), (32, -68), (74, -68), (68, -40), (40, -14)],
    ], "green")
    frog += pts([art.circle(7, cx=x, cy=54, segments=4) for x in (-34, 34)], "yellow")
    return frog + pts([[(-36, 18), (-16, 6), (16, 6), (36, 18)]], "red")


# The stroke font has no emoji. A name in NYE_THANKS that ends in one of these gets the animal beside it.
_ANIMALS = {"🐍": _snake, "🐸": _frog}


def _prep_credit(at, first, second):
    first, second = first.strip(), second.strip()
    animals = [_ANIMALS.get(name[-1:]) for name in (first, second)]
    first, second = (name[:-1].rstrip() if animal else name for name, animal in zip((first, second), animals))
    if not any(animals):
        return _message(at, (first, 64), ("& " + second, 96))

    def line(text, color, height, budget, y, animal):
        name = fine_words(text, color, height, "Futural", budget, y=0 if animal else y)
        if not animal:
            return name
        # Reserve the right end of the line for the animal.
        scale = min(1, 238 / max(abs(p[0]) for p in name))
        return art.shift(name, dx=-94, dy=y, scale=scale) + art.shift(animal(), dx=240, dy=y)

    return frame(at, f"{first} & {second}", art.combine(
        line(first, "white", 100, 40, 105, animals[0]),
        line("& " + second, "cyan", 103, 50 if all(animals) else 76, -100 if not animals[1] else -110, animals[1])))


def _dj_credit(at, first, second):
    """Slanted cyan lettering over upright gold serifs, separated by a small white &."""
    top = fine_words(first, "cyan", 128, "Futural", 52)
    top = [[round(x + .25 * y), y, c, k] for x, y, c, k in top]
    scale = art.PROJECTOR_LIMIT / max(art.PROJECTOR_LIMIT, art.frame_bounds(top))
    top = art.shift(top, dy=150, scale=scale)
    amp = fine_words("&", "white", 62, "Futural", 18)
    bottom = fine_words(second, "yellow", 150, "Times Roman",
                        art.DRAW_POINT_BUDGET - len(top) - len(amp), y=-150)
    return frame(at, f"{first} & {second}", art.combine(top, amp, bottom))


def _thanks(prep, djs, guest, *, advance=0):
    from shows import icons

    d = track.DROP + advance
    heart = icons.icon("heart", 1, size=114, y=-155, colors=("red",))
    return [
        _message(272.45 - d, ("SPECIAL", 64), ("THANKS TO", 92)),
        _prep_credit(275.85 - d, *prep),
        _message(279.05 - d, ("FOR HELPING", 90), ("PREP", 66)),
        _dj_credit(282.45 - d, *djs),
        frame(285.75 - d, "DJING · twin decks", _decks()),
        frame(289.05 - d, f"AND {guest} · heart", art.combine(
            words("AND", "white", 68, y=230), fine_words(guest, "purple", 124, "Futural", 94, y=76), heart)),
    ]


def _safari_title():
    """Hand-lettered block capitals. The wide counters stay open on the wall."""
    glyphs = {
        "S": [[(88, 128), (0, 128), (0, 69), (65, 47), (65, 22),
               (0, 22), (0, 0), (88, 0), (88, 63), (23, 85), (23, 106),
               (88, 106), (88, 128)]],
        "A": [[(0, 0), (29, 128), (61, 128), (90, 0), (66, 0), (60, 27), (30, 27),
               (24, 0), (0, 0)], [(34, 50), (45, 97), (56, 50), (34, 50)]],
        "F": [[(0, 0), (0, 128), (84, 128), (84, 105), (24, 105), (24, 75),
               (68, 75), (68, 52), (24, 52), (24, 0), (0, 0)]],
        "R": [[(0, 0), (0, 128), (68, 128), (87, 109), (87, 69), (67, 51),
               (91, 0), (64, 0), (42, 48), (24, 48), (24, 0), (0, 0)],
              [(24, 70), (24, 105), (63, 105), (63, 70), (24, 70)]],
        "I": [[(0, 0), (0, 128), (25, 128), (25, 0), (0, 0)]],
    }
    return pts([[(x + dx, y - 64) for x, y in stroke]
                for dx, letter in zip((-313, -194, -74, 38, 160, 288), "SAFARI")
                for stroke in glyphs[letter]], "yellow")


def _safari_caption(text, color, y, scale):
    """Single-stroke capitals on a 4 × 6 grid so the entire credit fits one scan."""
    glyphs = {
        "C": [[(4, 6), (0, 6), (0, 0), (4, 0)]],
        "O": [[(0, 0), (0, 6), (4, 6), (4, 0), (0, 0)]],
        "S": [[(4, 6), (0, 6), (0, 3), (4, 3), (4, 0), (0, 0)]],
        "T": [[(0, 6), (4, 6)], [(2, 6), (2, 0)]],
        "U": [[(0, 6), (0, 0), (4, 0), (4, 6)]],
        "M": [[(0, 0), (0, 6), (2, 3), (4, 6), (4, 0)]],
        "E": [[(4, 6), (0, 6), (0, 0), (4, 0)], [(0, 3), (3, 3)]],
        "F": [[(4, 6), (0, 6), (0, 0)], [(0, 3), (3, 3)]],
        "R": [[(0, 0), (0, 6), (4, 6), (4, 3), (0, 3), (4, 0)]],
    }
    left = -(len(text) * 6 - 2) / 2
    return pts([[(scale * (left + 6 * i + x), y + scale * (dy - 3)) for x, dy in stroke]
                for i, letter in enumerate(text) if letter != " " for stroke in glyphs[letter]], color)


def _safari_thanks():
    from shows import icons, safari
    from shows.tracks import nancy_junglist

    d = track.DROP
    eyes = safari.eyes(((0, 206, 186),), ("green",), pupil="yellow")
    lion = icons.render(nancy_junglist.lion(1), ("yellow", "white"), size=220, y=65)
    return [
        frame(296.65 - d, "AND ALL OF YOU", art.combine(
            eyes, words("AND ALL", "white", 90, y=11), words("OF YOU", "yellow", 100, y=-160))),
        frame(300 - d, "FOR SAFARI COSTUME EFFORTS", art.combine(
            _safari_caption("FOR", "white", 160, 11), _safari_title(),
            _safari_caption("COSTUME EFFORTS", "green", -148, 7.25))),
        frame(303.36 - d, "Safari · lion and paw prints", art.combine(
            lion, pts(safari.paw(-229, -160, 103, 120), "green"),
            pts(safari.paw(229, -160, 103, 60), "green")), {11: 60}),
    ]


def _funding_credit(at, name):
    path = PRIVATE_LOGOS / "funder.svg"
    if not path.is_file():
        return frame(at, name, words(name, "white", 115))
    lettering = fine_words(name, "white", 112, "Futural", 72, y=-181)
    mark = art.svg_points(str(path), C["blue"], size=390, y=102, steps=2,
                          budget=art.DRAW_POINT_BUDGET - len(lettering))
    return frame(at, name, mark + lettering)


def _skyline():
    """Bring back the opening rooftops, now lit by two offset shells."""
    from shows import ambience_titles
    roofs = ambience_titles.title_rooftops()[0].points
    city = art.shift(roofs, dy=-182, scale=.65)
    left = art.shift(burst(("yellow", "red"), rays=10), dx=-133, dy=98, scale=.57)
    right = art.shift(burst(("cyan", "purple"), rays=8), dx=151, dy=185, scale=.42)
    return art.combine(city, left, right)


def _chip_clock():
    """The palm and A-Knot face sits inside twelve hour ticks, still in ice."""
    from shows import signage
    dial = [[x, y, C["cyan"] if c == C["green"] else c, *rest]
            for x, y, c, *rest in signage.chip_front()]
    return art.combine(art.shift(dial, scale=.78), pts(art.rays(12, 278, 320), "blue"))


def _canopy(depth, color="cyan"):
    """One long ceiling folds into two banks. Keep the centre seam white."""
    wings = [[(side * 318, 150 - depth), (side * 158, 150 + depth), (0, 150 - depth)]
             for side in (-1, 1)]
    return art.combine(pts(wings, color, steps=4), pts([[(-308, 150), (308, 150)]], "white", steps=4))


def _crosswind(width):
    """Two opposing fans share a horizon. Open the gap one bar at a time."""
    def bank(side, color):
        return pts([[(side * 315, -200), (-side * (305 - i * width), 245)] for i in range(4)], color)
    return art.combine(bank(-1, "cyan"), bank(1, "purple"))


def _song() -> list[Cue]:
    """Score in seconds from the first sample. Re-anchor each live entrance."""
    from shows import beams, brand, choreo, geometry, icons, knot_reveal, motion as m, reel, signage

    from shows.tracks import finsbury, gully, vogue

    grid = m.Grid(track.BPM)
    out = []

    def pic(t, label, points, motion=None):
        out.append(frame(t - track.DROP, label, points, motion))

    def run(start, label, patterns, a=m.BLUE, b=m.WHITE, *, bars=2, rainbow=False, first=0):
        # Spread 8 or 16 scene changes across two bars. Reset the firmware's
        # tenth-second clock on each phrase, including after a tempo change.
        for i, pattern in enumerate(patterns):
            k = (i + first) % 3
            specs = m.rainbow(pattern, k) if rainbow else pattern(a, b, k)
            if bars == 1 and len(specs) == 16:
                specs = specs[::2]  # 16 firmware tenths would overrun a 1.38 s bar
            at = start + i * bars * track.BAR - track.DROP
            out.append(program(at, f"{label} · {pattern.__name__}", grid.fit(specs, beats=bars * 4)))

    def shells(t, name):
        scenes = choreo.scenes(name)
        # Hardware starts a new list on scene two. Lead with the launch, never the burst.
        out.append(program(t - track.DROP, f"Fireworks · {name}", scenes[-1:] + scenes[:-1]))

    def shell(t, label, launch, burst):
        """One firework that opens inside a single bar: a short launch, then nearly a second of burst."""
        steps = [Scene("arcs", m.SPARK, .2, {"color": launch}), _ring(120, .1, launch), _ring(40, .1, launch),
                 Scene("lines", m.STAR8, .2, {"color": burst}),
                 Scene("arcs", m.SUN, .4, {"color": burst, "rotate": 173}),
                 Scene("arcs", m.SUN, 25.5, {"color": m.OWN, "rotate": 173, "size": 20})]
        out.append(_on_downbeat(t - track.DROP, f"Fireworks · {label}", steps))

    def native(t, label, group, picture, **channels):
        out.append(program(t - track.DROP, label, Scene(group, picture, 25, channels)))

    def year(t, palette="gold"):
        pic(t, f"A-Knot + 2027 ({palette})", brand.year_lockup("2027", palette))

    def rainbow_year(t, label, *, ripple=False):
        # Start large so the year stays readable at the bottom of the projector's pulse.
        badge = art.shift(brand.year_lockup("2027", "rainbow"), scale=1.25)
        pic(t, label, badge, {5: 110, 11: 50} if ripple else {5: 110})

    def festive_year(t, palette):
        # Pair the year and the shell in a single shot, leaving room for the audience.
        badge = art.shift(brand.year_lockup("2027", palette), scale=.81)
        sparks = [pts(art.rays(6, 18, 73, cx=x, cy=108), color)
                  for x, color in ((-240, "yellow"), (240, "cyan"))]
        pic(t, f"Fireworks · A-Knot + 2027 ({palette})", art.combine(badge, *sparks))

    def dial(k):
        return icons.render(gully.speedometer(k), ("white", "red"), size=285)


    def impact(t, label, points, motion):
        out.append(blackout(t - track.DROP - .98, "Intake of breath"))
        pic(t, label, points, motion)

    # Hold 0:57 through the first vocal, then join the chop one beat later.
    pic(2.82 + track.BAR / 4, "Vocal chop · first cut", brand.knot_partial(.36, "cyan"))
    pic(4.20, "Vocal chop · second cut", brand.knot_partial(.68, "cyan"))
    pic(6.96, "Vocal chop · full A-Knot", brand.knot_echo())
    pic(9.72, "A-Knot · on the record", brand.lockup())
    pic(12.48, "Vocal chop · replay", brand.knot_pair(), {11: 90})
    pic(14.56, "Home · heart in the window", icons.render(finsbury.house(1), ("cyan", "white"), size=260))
    pic(16.3, "Haze · high water", beams.sheet("blue", y=150), {11: 72})
    pic(18.42, "Haze · the ceiling splits", _canopy(54), {11: 82})
    pic(21.18, "Haze · wings unfold", _canopy(145, "blue"), {7: 142})
    pic(23.25, "Haze · the seam falls away", beams.scissor("cyan", "purple"), {8: 155})
    # Frame the hook with two quiet words. The title starts drawing
    # 1.28 s before the last letter of PARTY lands.
    pic(25.42, "the PLACE TO BE is", art.combine(
        fine_words("the", "cyan", 48, "Futural", 32, y=130),
        fine_words("PLACE TO BE", "white", 110, "Futural", 100),
        fine_words("is", "cyan", 48, "Futural", 22, y=-130)))
    pic(26.74, "RIGHT HERE", art.combine(
        fine_words("RIGHT", "white", 145, "Futural", 38, y=94),
        fine_words("HERE", "cyan", 155, "Futural", 34, y=-100)))
    pic(28.46, "A-Knot · answer", brand.lockup())
    for n in (30, 29, 28):
        pic(track.DROP - n, f"{n} in a ring", art.combine(
            fine_words(str(n), "white", 218, "Futural", 34),
            ring_arc({30: 336, 29: 350, 28: 360}[n], 270)))
    pic(track.DROP - 26.85, "A-Knot · focus", brand.knot_viewfinder())
    out.append(_drain())
    pic(37.9, "HELLO · exposed vocal", words("HELLO", "cyan", 200))
    out.extend(_hype(-20))
    out.extend(_count())

    # Keep the first rainbow moving between volleys before the still message.
    d = track.DROP
    # Re-anchor on each bar. The countdown ring bursts into a wide spiral,
    # which pulls tight, then throws the spokes back out before the greeting.
    out.append(_ring_bursts())
    out.append(program(2 * track.BAR, "Supernova · vortex", grid.fit([
        m.spec(p, "arcs", color=m.OWN, rotate=208, size=size)
        for p, size in zip((m.SWIRL, m.PETALS, m.SWIRL, m.IRIS), (0, 26, 0, 44))])))
    run(d + 3 * track.BAR, "Supernova", [m.pinwheel], rainbow=True, bars=1)
    pic(d + 4 * track.BAR, "HAPPY NEW YEAR", happy_new_year(), {11: 85})
    shell(d + 6 * track.BAR, "gold shell", m.GOLD, m.WHITE)
    if settings.NYE_SAFARI:
        shells(d + 7 * track.BAR, "crackle")
    rainbow_year(d + 8 * track.BAR, "Rainbow 2027 · A-Knot", ripple=True)
    shell(d + 10 * track.BAR, "green shell", m.GREEN, m.GOLD)
    out.append(_message(16, ("YOU MADE IT", 76), ("ANOTHER YEAR", 84)))
    pic(d + 19.6, "ALHUMDILLAH", words("ALHUMDILLAH", "yellow", 128))
    pic(81.98, "Fireworks · skyline", _skyline())
    if settings.NYE_SAFARI:
        shells(83.4, "crackle")
        festive_year(85.05, "gold")
    else:
        shells(83.82, "crackle")

    # A sung brake, then the needle jumps on the stretched vowel.
    captions = settings.NYE_CAPTIONS
    if captions.get("brake"):
        pic(86.18, "Vocal · brake", words(captions["brake"], "white", 154))
    pic(87.4, "Slow up · needle drops", dial(0))
    if captions.get("gear"):
        pic(88.52, "Vocal · first gear", words(captions["gear"], "yellow", 176))
    else:
        pic(88.84, "Speed · needle catches", dial(1))
    pic(90.58, "Speed · red line", dial(2))

    second, third, fourth, last = track.RETURNS
    impact(second, "Second drop · ignition", reel.star(24, ("yellow", "white", "red")), {6: 225})
    run(second + track.BAR, "Lift-off", [m.tunnel], m.RED, m.GOLD)
    pic(95.22, "NASA · launch", icons.icon("rocket", 1, colors=("cyan", "yellow"), size=250), {10: 165})
    pic(97.3, "Moon · crescent and stars", icons.render(vogue.moon(0), ("white", "yellow"), size=300))
    native(99.82, "Calendar countdown", "animation_a", 12, color=m.OWN)
    pic(102.25, "Dance floor · wide", _dance_floor())

    # File seconds. Give the real fireworks the wall until the call back.
    pic(103.90, "DANCE!", brand.gradient(words("DANCE!", "white", 198), "sunset"), {11: 54})
    pic(107.25, "(okay lasers are taking a break)", _laser_break())
    pic(110.74, "GO WATCH the FIREWORKS", art.combine(
        fine_words("GO WATCH", "white", 112, "Futural", 58, y=150),
        fine_words("the", "white", 56, "Futural", 26, y=15),
        fine_words("FIREWORKS", "cyan", 112, "Futural", 70, y=-130)))
    # A U-turn above the punchline, with a big arrowhead pointing back.
    turn = [(68, 112), (68, 189), (60, 215), (39, 237), (12, 245),
            (-12, 245), (-39, 237), (-60, 215), (-68, 189), (-68, 122)]
    pic(113.65, "BEHIND YOU!", art.combine(
        pts([turn, [(-112, 166), (-68, 122), (-24, 166)]], "yellow"),
        fine_words("BEHIND", "white", 105, "Futural", 53, y=4),
        fine_words("YOU!", "cyan", 138, "Futural", 36, y=-168)))
    pic(116.98, "be back soon", fine_words("be back soon", "white", 46, "Futural", 90))
    out.append(blackout(116.98 - d + 2 * track.BAR, "Dark for the real fireworks"))
    # The lettering takes 0.80 s to draw. Start three seconds before the kick
    # and keep the finished words up until the sunburst takes over.
    pic(third - 2.2, "ok back here", art.combine(
        fine_words("ok", "yellow", 106, "Futural", 24, y=97),
        fine_words("back here", "white", 115, "Futural", 72, y=-70)))
    # One sustained white opening into colour. The final swirl can hold without
    # repeating the white accent if the link is late on the next bar.
    out.append(_on_downbeat(third - d, "Third drop: sunburst", [
        Scene("arcs", m.SUN, .4, {"color": m.WHITE, "rotate": 173}),
        Scene("arcs", m.SUN, .3, {"color": m.GOLD, "rotate": 173}),
        Scene("arcs", m.IRIS, .3, {"color": m.OWN, "rotate": 184}),
        Scene("arcs", m.SWIRL, 25.5, {"color": m.OWN, "rotate": 184}),
    ]))
    # The hazer refills the room during the blackout. Give the new air one plain sheet.
    out.append(_blade(third - d + track.BAR, "Violet sheet: the air has changed", m.VIOLET))
    run(third + 3 * track.BAR, "Violet machine", [m.bloom], m.VIOLET, m.BLUE, bars=1, first=2)
    pic(143.65, "ITS 2027,", art.combine(
        fine_words("ITS", "white", 92, "Futural", 33, y=162),
        fine_words("2027,", "cyan", 158, "Futural", 118, y=-61)))
    pic(147.1, "TIME TO HIT THE GYM", _gym())
    pic(150.4, "YEAH BOI", two_lines("YEAH", "BOI", "white", "yellow", 160, 170), {11: 65})
    native(153.8, "Eyes front: hexagon tunnel", "animation_a", 46, color=m.OWN)
    out.append(blackout(158.9 - d, "The room falls away"))
    pic(160.63, "CAN I GET A HOH YEAHH??", art.combine(
        fine_words("CAN I GET A", "white", 100, "Futural", 67, y=75),
        fine_words("HOH YEAHH??", "cyan", 100, "Futural", 89, y=-75)))
    pic(166.05, "MEOW", words("MEOW", "purple", 190), {11: 145})
    pic(168.2, "Haze · tunnel opens", beams.tunnel(("blue", "cyan", "white")), {7: 160, 8: 160})
    out.append(_blade(170.16 - d, "Haze · one blade under the bare vocal", m.BLUE))
    run(170.16 + 2 * track.BAR, "Heart races", [m.curtain], m.RED, m.WHITE, first=1)

    # Cut on the chopped vocal. Reserve the last bar for black and the projector's
    # progressive draw so the first complete 3D view lands on the live kick.
    angles = knot_reveal.poses()
    for bar, (name, points, motion) in enumerate(angles[:4], start=-5):
        pic(fourth + bar * track.BAR, f"A-Knot detail · {name}", points, motion)
    out.append(blackout(fourth - d - track.BAR, "A-Knot · breath before the reveal"))
    for bar, (name, points, motion) in enumerate(angles[4:]):
        pic(fourth + bar * track.BAR, f"A-Knot 3D · {name}", points, motion)
    run(fourth + 3 * track.BAR, "Aftershocks", [m.gate_rush, m.fan_scan], rainbow=True)
    shell(190.85, "blue shell", m.BLUE, m.WHITE)
    shell(192.24, "red shell", m.RED, m.GOLD)
    shells(193.62, "crackle")
    rainbow_year(194.95, "A-Knot + 2027 (rainbow)")
    pic(196.7, "Fireworks · two shells over the rooftops", _skyline(), {11: 60})
    pic(197.75, "Drums · left strike", _snare(-1, "cyan"))
    pic(198.78, "Drums · right strike", _snare(1, "purple"))
    pic(199.79, "Drums · left rebound", _snare(-1, "yellow"), {5: 110})
    out.append(_drum_roll())
    # The shout starts at 202.33.
    pic(202.33 - DRAWING_APPEARS, "WOOOO", fine_words("WOOOO", "yellow", 174, "Futural", 48), {11: 145})
    pic(205.85, "Dance floor · jump", _dance_floor(jump=True))
    pic(207.55, "Haze · spinning sheet", beams.sheet("cyan", vertical=True), {6: 145})
    # Crossed beams become rings, then a single moving needle ahead of the dial.
    run(205.85 + 2 * track.BAR, "Crosswinds", [m.bloom, m.orbit, m.tunnel, m.sweep],
        m.BLUE, m.RED, bars=1)

    # Answer the repeated sample with motion, leaving the word in the verse.
    native(214.53, "Velocity: spinning cube", "animation_b", 11, color=m.OWN)
    native(217.29, "Velocity: hexagon tunnel", "animation_a", 46, color=m.OWN)
    native(220.05, "Velocity: spiral", "arcs", m.SWIRL, color=m.OWN, rotate=214)
    pic(221.53, "Chip · palm crown and A-Knot", signage.chip_front())
    pic(222.91, "Chip · gold flip", signage.chip_front("yellow"), {8: 185})
    pic(224.29, "Chip · 2027 reverse", signage.chip_back())
    out.extend(_chip_reminder())
    native(231.93, "Fireworks · comet", "animation_a", 23, flow=170)
    pic(233.95, "False finale · A-Knot + 2027", end_card())
    out.extend(_credits())
    impact(last, "Encore · gold pinwheel", geometry.star_polygon(12, 5, color="yellow"), {6: 245})
    thanks = settings.NYE_THANKS
    funder = thanks[3] if thanks and len(thanks) == 4 else None
    encore = [m.pinwheel, m.gate_rush, m.fan_scan, m.iris]
    if funder and settings.NYE_SAFARI:
        encore = encore[:2]
    run(last + track.BAR, "Encore", encore,
        rainbow=True, bars=1 if thanks else 2)
    if thanks:
        # Make room for the introduction and a longer name hold before the fixed closing cues.
        advance = (6.30 if settings.NYE_SAFARI else 2.75) if funder else 0
        if not funder:
            shells(268.7, "volley_gold")
            year(270.1, "gold")
        out.extend(_thanks(*thanks[:3], advance=advance))
        if funder:
            out.append(_message(292.05 - advance - d, ("BIG", 40), ("THANKS TO", 92)))
            out.append(_funding_credit(295.4 - advance - d, funder))
            out.append(_message(299.75 - advance - d, ("FOR FUNDING", 86), ("DA PARTY", 74)))
        else:
            pic(292, "Fireworks · heart burst", art.combine(
                icons.icon("heart", 1, size=132, colors=("red",)),
                burst(("yellow", "white"), inner=150, outer=270)), {11: 55})
            pic(293.55, "HAPPY NEW YEAR reprise", happy_new_year(("purple", "cyan", "yellow")), {11: 125})
    else:
        shells(274.1, "volley_cool")
        year(276.4, "gold")
        shells(278.7, "volley_gold")
        pic(281.25, "Fireworks · golden trails", willow(), {7: 145})
        shells(283.3, "crackle")
        pic(285.4, "HAPPY NEW YEAR reprise", happy_new_year(("purple", "cyan", "yellow")), {11: 125})
        shells(289.1, "volley_gold")

    if settings.NYE_SAFARI:
        out.extend(_safari_thanks())
    else:
        # Include transmission time for the fallback knot, which has more points.
        skyline, crackle = (300, 301.1) if funder else ((295.85, 297.25) if thanks else (293.4, 296.38))
        pic(skyline, "Fireworks · skyline reprise", _skyline(), {11: 65})
        shells(crackle, "crackle")
        sunset, finale, harp, sheet = ((302.52, 303.76, 304.47, 305.0) if funder
                                       else (298.7, 301.63, 303.3, 304.9))
        year(sunset, "sunset")
        shells(finale, "firework")
        pic(harp, "Haze · gold harp", beams.harp("yellow", 7), {9: 150})
        pic(sheet, "Haze · closing sheet", beams.sheet("cyan", vertical=True), {6: 145})
    pic(306.75, PARTY_NAME, brand.lockup("white", "yellow"))
    return out


def _cues() -> list[Cue]:
    return _gathering() + _song() + [
        # Reserve the bowl of the R in HERE even on the densest three-line card.
        _message(250.85, ("THANKS FOR", 54), ("CELEBRATING", 75), ("HERE", 31)),
        blackout(track.DURATION - track.DROP, "End of the recording · dark for the playlist"),
    ]
