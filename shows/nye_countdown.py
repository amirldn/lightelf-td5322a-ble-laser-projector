"""NYE 2026 -> 2027 countdown and celebration: the cue list.

Times are seconds relative to midnight (negative = before). Every cue is ONE frame, ONE built-in effect or ONE
Program scene list; all motion comes from the projector itself. Design notes: docs/countdown-design.md; the
principles behind it: docs/show-craft.md.

  The Gathering  T-10:00  one line, one ring, one colour at a time (haze); the wild watches; the name; 5:00
  Act I    T-3:00  Goodbye 2026            lights down, party title, gold 2026, A-Knot at sunset, warm and slow
  Act II   T-2:00  The clock wakes up      cool, geometric, clocks, lightning, six seconds of dark
  Act III  T-1:00  The mark                A-Knot reveal, 2026 melts, the ring closes
  Hype     T-0:20  ARE / YOU / READY?      one word a second, then all of it shouting, dark
  Count    T-0:10  Ten digits, ten looks   10..4 all different, 3-2-1 stop moving and grow
  Zero     T+0:00  Release                 burst, the ring blooms outwards, HAPPY NEW YEAR, gold 2027
  Volleys  T+0:20  Gold, cool, white       firework shells, the mark in gold, the name one word per beat
  False    T+2:04  "The end"               dark, end card, dark...
  Finale   T+2:17  ...surprise starburst, spiral build, HAPPY NEW YEAR, the rainbow 2027 wave, the mark
  Credits  T+3:11  "This laser show was brought to you by" the Claude spark (pops in, spins, bows); the A-Knot closes
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

from lightelf import art
from lightelf.program import Scene
from lightelf.show import Cue, blackout, builtin, frame, program
from shows import settings
from shows.settings import LOGO_MARK, LOGO_SIGNATURE, PARTY_NAME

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
        return art.svg_points(str(path), C[color], size=size, y=y, budget=budget)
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
    return pts([stroke], color, steps=2, budget=budget)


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


def clock_face():
    """A clock at 11:59 (hour hand up, minute hand one tick short of 12)."""
    minute = math.radians(90 + 6)  # 59 minutes = 6 degrees anticlockwise of 12
    hands = [[0, 115], [0, 0], [175 * math.cos(minute), 175 * math.sin(minute)]]
    return art.combine(
        pts([art.circle(230, segments=36)], "white"),
        pts(art.rays(12, 195, 230), "cyan"),
        pts([hands], "yellow"),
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
    """A forked lightning bolt (replaces the Animation-family lightning; see FAMILY note in cues())."""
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
    return two_line_name("white", "yellow", 160, 85)


def party_name_after():
    """After midnight the year has moved on, so no '2026' (it also would not fit in 160 points)."""
    return two_line_name("cyan", "purple", 130, 130, top_y=85)


def end_card():
    return art.combine(logo(LOGO_MARK, "white", size=300, y=95, budget=90),
                       words("2027", "white", 90, y=-170))


# --- the show ------------------------------------------------------------------

# Every built-in in the countdown comes from this family: a family change flashes a title card
# ("线条 Line" / "动画 Animation" / "Merry Christmas") that cannot be masked. shows/night.py enters it
# during the 23:50 gather so the countdown never changes family.
FAMILY = "line"


def cues() -> list[Cue]:
    out = _cues()
    wrong = [c.label for c in out if c.effect and c.effect[0] != FAMILY]
    if wrong:
        raise ValueError(f"countdown built-ins must all be {FAMILY!r} (title-card flash): {wrong}")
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
CLAUDE_ART_DIR = Path(__file__).resolve().parent.parent / "logos" / "claude"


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
    """The real Claude lettering on its own (outline, traced from the press-kit wordmark), kept near 100 points so
    it sits solid on the wall (the 150-point lockup flickered on camera); the serif lockup if the file is missing."""
    path = _claude_svg("claude-wordmark.svg")
    if path is None:
        return claude_lockup()
    from dataclasses import replace
    from lightelf import svg
    drawing = svg.read_svg(str(path))
    letters = replace(drawing, segments=tuple(s for s in drawing.segments
                                             if min(px for px, _ in s.points) > drawing.view_box[2] * 0.2))
    segments = svg.prepare_laser_segments(svg.transform_segments(letters, size=670, y=0),
                                          color_map={c: C["white"] for c in range(1, 8)})
    fitted = svg.fit_segments_to_point_budget(segments, max_points=105, steps_per_segment=2, initial_tolerance=1.0)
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
    """ARE / YOU / READY? one word a second, then all of it, shaking. A DJ's build before the drop."""
    return [
        blackout(start, "Dark: a breath before the question"),
        frame(start + 1.5, "ARE", words("ARE", "white", 230, budget=40)),
        frame(start + 2.5, "YOU", words("YOU", "cyan", 260, budget=40)),
        frame(start + 3.5, "READY?", words("READY?", "yellow", 300, budget=60)),
        frame(start + 5, "ARE YOU READY?! (shaking, louder)", two_lines("ARE YOU", "READY?!", "white", "red", 150, 190, budget=110),
              {11: 230}),   # a fast warp shakes the words but keeps them readable (a zoom mirrors text half the time)
        blackout(start + 8, "Blackout: two seconds of anticipation"),
    ]


def _credits(start: float) -> list[Cue]:
    """The sign-off, played like film credits: two title cards, a drum-roll of dark, then the spark pops in,
    spins, bounces, shows its name, takes a bow and wishes the room a happy new year. About 26 s."""
    return [
        blackout(start, "Credits: dark"),
        frame(start + 2, "this laser show...", fine_words("this laser show", "white", 125, "Times Italic", 158)),
        frame(start + 5, "...was brought to you by", script_lines("was brought", "to you by", "cyan")),
        blackout(start + 8, "Drum roll: dark"),
        frame(start + 9.5, "A spark appears", spark(60)),
        frame(start + 10.2, "...grows", spark(140)),
        frame(start + 11.6, "The Claude spark, spinning in", official_spark(260), {8: 235}),
        frame(start + 13.6, "The spark bounces (zoom pulse)", official_spark(230), {7: 185, 8: 185}),
        frame(start + 16.6, "...and its name: Claude", claude_wordmark()),
        frame(start + 18.6, "The spark takes a bow", spark_pose("bow")),
        frame(start + 20.3, "...and up", spark_pose()),
        frame(start + 22.2, "Happy New Year, from Claude (gentle wave)", happy_new_year_card(), {11: 110}),
    ]


def marker(text: str):
    """A minutes-to-go marker: thin numerals over a short rule. Quiet on purpose."""
    return art.combine(words(text, "white", 120, y=35), pts([[[-210, -75], [210, -75]]], "cyan", steps=4))


def _gathering() -> list[Cue]:
    """T-10:00 -> T-3:00. A slow build for a hazed room, in five short movements separated by darkness.
    One shape and one colour at a time (docs/show-craft.md B10, C13); nothing spins until the last two minutes."""
    from shows import beams, brand, choreo, safari
    line = beams.sheet("blue", y=40)
    seq = lambda at, label, name: program(at, label, choreo.scenes(name))
    return [
        # ---- i. the line (blue) ----
        blackout(-600, "The Gathering: the room goes dark"),
        frame(-597, "10:00", marker("10:00")),
        blackout(-588, "dark"),
        frame(-585, "One line of light, still (a sheet in the haze)", line),
        frame(-565, "The line begins to swell", line, {11: 70}),
        frame(-545, "The sheet rises and falls", line, {10: 132}),
        seq(-523, "Liquid sky: the sheet swells like water", "liquid_sky"),
        blackout(-503, "dark"),
        # ---- ii. the ring (cyan): it will close before midnight and burst open at zero ----
        frame(-500, "The ring: one circle, still (a cone in the haze)", beams.cone("cyan")),
        seq(-486, "The ring breathes", "cone_breath"),
        frame(-464, "Three rings: a tunnel, breathing", beams.tunnel(), {7: 140, 8: 140}),
        program(-444, "The ring orbits (3D crescents)", Scene("arcs", 0, 25, {"color": 48, "hmove": 140, "vmove": 220})),
        blackout(-426, "dark"),
        # ---- iii. the wild is watching (green, yellow) ----
        frame(-423, "Eyes open in the dark", safari.eyes(safari.ONE_PAIR, ("green",)), safari.MOTIONS["blink"]),
        frame(-411, "More eyes", safari.eyes(safari.THREE_PAIRS, ("yellow", "green", "yellow")), safari.MOTIONS["blink"]),
        blackout(-398, "dark"),
        frame(-396, "Very close", safari.eyes(safari.CLOSE_UP, ("yellow",), pupil="red"), safari.MOTIONS["blink"]),
        blackout(-386, "dark"),
        frame(-384, "A flock crosses the wall", safari.flock(), safari.MOTIONS["wingbeat"]),
        seq(-370, "A whirlwind wanders past", "dust_devil"),
        blackout(-356, "dark"),
        # ---- iv. the name (white) ----
        frame(-353, f"{PARTY_NAME} round a ring", brand.name_ring("white", "cyan")),
        frame(-344, "The ring of words turns over", brand.name_ring("cyan", "white"), {8: 138}),
        program(-330, "A spiral draws itself", Scene("arcs", 19, 25, {"color": 32, "draw": 150, "rotate": 140})),
        blackout(-304, "dark"),
        # ---- v. five minutes: time starts to move (white, blue; the first rotation of the night's last hour) ----
        frame(-300, "5:00", marker("5:00")),
        seq(-292, "Twelve markers tick round, one a second", "seconds_ring"),
        seq(-270, "Lighthouse: one white sheet turning", "lighthouse"),
        seq(-246, "The sheet rocks like a metronome", "metronome"),
        frame(-232, "A fan of beams, swinging slowly", beams.fan("cyan"), {8: 150}),
        seq(-216, "Finger beams, colour chase", "finger_beams"),
        seq(-204, "The sheet becomes a rotor blade", "blade"),
        seq(-194, "Tunnel flight", "tunnel_run"),
        seq(-187, "The tunnel collapses", "tunnel_fall"),
    ]


def _name_beats(start: float, step: float = 1.5) -> list[Cue]:
    """The party name one word per beat, then whole with a slow coin flip."""
    from shows import brand
    names = brand.name_words()
    if not 2 <= len(names) <= 5:
        return [frame(start, f"{PARTY_NAME} (slow coin)", party_name_after(), {8: 150})]
    colors = ("cyan", "yellow", "purple", "white", "red")
    beats = [frame(start + step * i, f"Kinetic type: word {i + 1} of the party name", brand.big_word(w, colors[i]))
             for i, w in enumerate(names)]
    return beats + [frame(start + step * len(names) + 0.3, f"{PARTY_NAME} (slow coin)", party_name_after(), {8: 150})]


def _cues() -> list[Cue]:
    from shows import brand, choreo  # brand imports this module; import at call time
    seq = lambda at, label, name: program(at, label, choreo.scenes(name))
    return _gathering() + [
        # FAMILY: every built-in here is from the projector's LINE family. Changing family makes the
        # projector flash that family's title card ("线条 Line", "动画 Animation", "Merry Christmas")
        # and it cannot be masked (tested 2026-12-17). The night primes LINE at 17:58 and Program scenes
        # never change it, so the countdown never changes family.

        # ---- Act I: goodbye 2026 (warm, slow, one thing at a time) ----
        blackout(-182, "Lights down: five seconds of dark"),
        frame(-177, f"{PARTY_NAME} title (traces in)", party_title()),
        frame(-169, "2026 gold coin flip (pays off when it melts at T-0:18)",
              words("2026", "yellow", 250, font="Roman Duplex"), "coin"),
        frame(-160, "A-Knot in sunset colours, slow wave", brand.knot_gradient("sunset"), {11: 120}),
        builtin(-151, "Rainbow arc, slow", "line", 21, speed=40),
        frame(-142, "GOODBYE marquee", brand.gradient(words("GOODBYE", "white", 150), "sunset"), {9: 150}),
        builtin(-134, "Sine wave, slow", "line", 34, speed=45),
        builtin(-127, "Wavy ring", "line", 40, speed=50),

        # ---- Act II: the clock wakes up (cool colours, geometry, tension) ----
        frame(-120, "2:00 to go (coin flip)", words("2:00", "cyan", 260), "coin"),
        builtin(-112, "Octagon tunnel", "line", 6, color="blue"),
        frame(-102, "Clock at 11:59 (slow spin)", clock_face(), {8: 150}),
        frame(-87, "TIME FLIES (ice ticker)", brand.gradient(words("TIME FLIES", "white", 150), "ice"), {9: 160}),
        program(-73, "Lightning crack (animated, Program A15)", Scene("animation_a", 15, 25)),
        blackout(-66, "Breath: 6 s of dark"),

        # ---- Act III: the mark (logo reveal, energy climbs, the ring closes) ----
        frame(-60, "A-Knot traces in from the dark", logo(LOGO_MARK, "white")),
        frame(-52, "A-Knot coin flip (purple)", logo(LOGO_MARK, "purple"), "coin"),
        frame(-44, "A-Knot signature flip (cyan)", logo(LOGO_SIGNATURE, "cyan"), {7: 190}),
        frame(-37, "2026 melts (warp)", words("2026", "red", 230), {11: 200}),
        frame(-30, "30 in a ring (zoom pulse)",
              words("30", "yellow", 200, budget=60) + pts([art.circle(270, segments=30)], "red"), "zoom"),
        seq(-25.5, "The ring closes, faster and faster (iris)", "iris"),
        *_hype(-20),

        # ---- The count: 10..4 each a different look, 3-2-1 lock still and grow ----
        frame(-10, "10 white, ring, slow coin",
              digit("10", "white", height=220, extra=[art.circle(300, segments=20)], extra_color="blue"), {8: 160}),
        frame(-9, "9 cyan script, fast coin", digit("9", "cyan", font="Script", height=320), {8: 220}),
        frame(-8, "8 green, horizontal flip", digit("8", "green", height=320), {7: 200}),
        frame(-7, "7 yellow serif, zoom pulse", digit("7", "yellow", font="Times Roman", height=320), {7: 190, 8: 190}),
        frame(-6, "6 purple, barrel warp", digit("6", "purple", height=320), {11: 220}),
        frame(-5, "5 red duplex, tumble", digit("5", "red", font="Roman Duplex", height=300), {7: 160, 8: 230}),
        frame(-4, "4 blue in a diamond, scroll",
              digit("4", "blue", height=240, extra=[art.polygon(250, 4)], extra_color="cyan"), {9: 180}),
        frame(-3, "3 white, still", digit("3", "white", font="Roman Duplex", height=200)),
        frame(-2, "2 yellow, still, bigger", digit("2", "yellow", font="Roman Duplex", height=280)),
        frame(-1, "1 red, still, huge (freeze)", digit("1", "red", font="Roman Duplex", height=340)),

        # ---- Zero: release. The ring that closed now blooms outwards ----
        builtin(0, "BOOM: asterisk burst", "line", 48, color="jump", size=85, speed=90),
        seq(3, "Supernova: starburst, then rings blooming outwards", "supernova"),
        frame(6.5, "HAPPY NEW YEAR (multi-colour)", happy_new_year(), {8: 170}),
        frame(13, "2027 gold coin flip", words("2027", "yellow", 250, font="Roman Duplex"), {8: 200}),

        # ---- Volley one: gold ----
        seq(20, "Shells: gold, then red (launch, burst, sparkle)", "volley_gold"),
        frame(27, "Peony burst (zoom pulse)", burst(("red", "yellow", "cyan"), ring="white"), "zoom"),
        builtin(33, "Rockets rising", "line", 15, color="jump", size=70),
        frame(39, "Double burst tumble", burst(("purple", "green"), rays=20, inner=80, outer=300), {7: 150, 8: 210}),
        frame(45, "A-Knot in gold with a halo, coin flip", brand.knot_halo("yellow", "white"), {8: 200}),

        # ---- Volley two: cool, then a breather and the name ----
        seq(52, "Shells: blue, then violet", "volley_cool"),
        builtin(59, "Row of stars", "line", 37, color="jump"),
        frame(66, "Willow burst (release)", willow(), {10: 140}),
        builtin(74, "Scattered sparkle dots (breather)", "line", 7),
        *_name_beats(80),
        frame(95, "A-Knot viewfinder, zoom pulse", brand.knot_viewfinder("white", "purple"), {7: 170, 8: 170}),
        builtin(103, "Propeller", "line", 49, color="jump", speed=80),
        builtin(110, "Fan of beams", "line", 45, speed=80),
        seq(117, "The white finish: starbursts popping", "crackle"),

        # ---- False finale: it looks like the end... ----
        blackout(124, "False finale: dark"),
        frame(127, "End card: A-Knot + 2027", end_card()),
        blackout(135, "...dark again"),

        # ---- ...then the real finale ----
        builtin(137, "SURPRISE: starburst", "line", 19, color="jump", size=90, speed=100),
        frame(142, "Giant burst, fast zoom", burst(("white", "red", "yellow", "cyan"), rays=24, inner=40, outer=290),
              {7: 230, 8: 230}),
        builtin(148, "Spinning pinwheel, fast", "line", 18, color="jump", size=85, speed=100),
        program(154, "Lightning callback (animated, colours cycling)", Scene("animation_a", 15, 25, {"flow": 250})),
        frame(160, "HAPPY NEW YEAR (multi-colour wave)", happy_new_year(("purple", "cyan", "yellow")), {11: 150}),
        frame(168, "Rainbow 2027 chaos spin", year_rainbow("2027"), {7: 170, 8: 220, 11: 150}),
        frame(181, "The mark in every colour, over 2027 (coin flip)", brand.year_lockup("2027", "rainbow"), {8: 185}),

        # ---- Credits: a cheeky sign-off, then the last word goes back to the host's mark ----
        *_credits(191),
        frame(220, "Last look: the A-Knot in every colour, slow coin", brand.knot_rainbow(), {8: 150}),
        builtin(232, "Sparkles (runs on; not sound-reactive, so a quiet room never goes dark)", "line", 42, color="jump"),
    ]
