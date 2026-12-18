"""NYE 2026 -> 2027 countdown and celebration: the cue list.

Times are seconds relative to midnight (negative = before). Every cue is ONE frame, ONE built-in effect or ONE
Program scene list; all motion comes from the projector itself. Design notes: docs/countdown-design.md; the
principles behind it: docs/show-craft.md; the beam vocabulary: shows/reel.py.

Two rules run through all of it. The pulse: from T-5:00 the beam looks are Program lists stepped by the projector
on a 120 BPM pulse (a beat is 0.5 s, a countdown second is two beats, a bar is 2 s), and a new list lands every
8 s. Restraint: until midnight there is nothing but blue, cyan, white and violet. The first other colour of the
block arrives one second after midnight.

  The Gathering  T-10:00  one line, one ring, eyes in the dark, the name: slow, for a hazed room
  The pulse      T-5:00   one beam turns on the beat and multiplies: 2, 3, 5, 8, 16, a lattice, a tunnel
  Act I    T-3:00  Goodbye 2026            lights down, party title, 2026, the A-Knot, a curtain of beams
  Act II   T-2:00  The clock wakes up      gates and tunnels on the eighths, the clock, lightning, six seconds of dark
  Act III  T-1:00  The mark                A-Knot reveal, then beams frame it; 2026 melts; the ring closes
  Hype     T-0:20  ARE / YOU / READY?      one word a second between sheets of light, then all of it shouting, dark
  Count    T-0:10  Ten digits, one gate    10..4 in a gate of beams that fills and trembles; 3-2-1 alone, still, growing
  Zero     T+0:00  Black, then the star    half a second of dark, a white radial star ON midnight, then colour
  Colour   T+0:20  The lattice, in colour  shells, then the beat-locked looks again in every colour
  Wall     T+0:52  The Wall Show           hard blackout, a star from one point, the A-Knot framed by beams, the name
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
from lightelf.show import Cue, blackout, builtin, chain, frame, program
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
    return two_line_name("white", "cyan", 160, 85)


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
    """The show, in order. A Program list that follows another is sent without its mode switch (show.chain), so
    the beat-locked lists can follow each other closely and each starts the moment it lands."""
    out = chain(_cues())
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
        blackout(start + 8, "Blackout: two seconds of anticipation"),
    ]


def _count() -> list[Cue]:
    """10..4: every digit stands in a gate of beams rising from the bottom corners. The gate gains a beam every
    two seconds and trembles a little harder every second (one motion, rising). 3-2-1: the beams are gone and
    nothing moves; the digit just grows. Then half a second of black, and midnight is a white star."""
    from shows import reel
    out = []
    for i, n in enumerate(range(10, 3, -1)):
        beams = 1 + i // 2
        tremor = (0, 60, 90, 120, 150, 185, 220)[i]
        points = art.combine(digit(str(n), ("white", "cyan")[i % 2], height=220 if n == 10 else 300),
                             reel.gate(beams, "purple" if n == 4 else "blue"), budget=DIGIT_BUDGET + 16)
        out.append(frame(-n, f"{n} in a gate of {2 * beams} beams" + (", still" if not tremor else f", trembling ({tremor})"),
                         points, {11: tremor} if tremor else None))
    return out + [
        frame(-3, "3 alone, still", digit("3", "cyan", font="Roman Duplex", height=200)),
        frame(-2, "2 still, bigger", digit("2", "white", font="Roman Duplex", height=280)),
        frame(-1, "1 still, huge", digit("1", "white", font="Roman Duplex", height=340)),
        blackout(-0.54, "BLACK: half a second with nothing on the wall"),
        frame(0, "MIDNIGHT: a white star from one point (8 beams)", reel.star(8)),
        frame(1, "The first colour of the night: a 16-beam star in every colour, turning",
              reel.star(16, ("red", "yellow", "green", "cyan", "blue", "purple", "white", "yellow")), {6: 150}),
    ]


def _credits(start: float) -> list[Cue]:
    """The sign-off, played like film credits: two title cards, a drum-roll of dark, then the spark pops in,
    spins, bounces, shows its name (framed by beams, like the mark before it), takes a bow and wishes the room a
    happy new year. About 26 s."""
    from shows import reel
    return [
        blackout(start, "Credits: dark"),
        frame(start + 2, "this laser show...", fine_words("this laser show", "white", 125, "Times Italic", 158)),
        frame(start + 5, "...was brought to you by", script_lines("was brought", "to you by", "cyan")),
        blackout(start + 8, "Drum roll: dark"),
        frame(start + 9.5, "A spark appears", spark(60)),
        frame(start + 10.2, "...grows", spark(140)),
        frame(start + 11.6, "The Claude spark, spinning in", official_spark(260), {8: 235}),
        frame(start + 13.6, "The spark bounces (zoom pulse)", official_spark(230), {7: 185, 8: 185}),
        frame(start + 16.6, "...and its name: Claude, in beams from both corners",
              art.combine(claude_wordmark(), reel.corner_beams(2, "blue", radius=215, spread=14))),
        frame(start + 18.6, "The spark takes a bow", spark_pose("bow")),
        frame(start + 20.3, "...and up", spark_pose()),
        frame(start + 22.2, "Happy New Year, from Claude (gentle wave)", happy_new_year_card(), {11: 110}),
    ]


def marker(text: str):
    """A minutes-to-go marker: thin numerals over a short rule. Quiet on purpose."""
    return art.combine(words(text, "white", 120, y=35), pts([[[-210, -75], [210, -75]]], "cyan", steps=4))


def _gathering() -> list[Cue]:
    """T-10:00 -> T-3:00. A slow build for a hazed room, in five short movements separated by darkness.
    One shape and one colour at a time (docs/show-craft.md B10, C13), and only cool colours. Nothing keeps time
    until T-5:00; then one beam starts turning on the beat and multiplies."""
    from shows import beams, brand, choreo, reel, safari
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
        # ---- iii. the wild is watching (moonlit: cyan and white) ----
        frame(-423, "Eyes open in the dark", safari.eyes(safari.ONE_PAIR, ("cyan",)), safari.MOTIONS["blink"]),
        frame(-411, "More eyes", safari.eyes(safari.THREE_PAIRS, ("white", "cyan", "white")), safari.MOTIONS["blink"]),
        blackout(-398, "dark"),
        frame(-396, "Very close", safari.eyes(safari.CLOSE_UP, ("cyan",), pupil="purple"), safari.MOTIONS["blink"]),
        blackout(-386, "dark"),
        frame(-384, "A flock crosses the wall", safari.flock(lead="cyan"), safari.MOTIONS["wingbeat"]),
        seq(-370, "A whirlwind wanders past", "dust_devil"),
        blackout(-356, "dark"),
        # ---- iv. the name (white) ----
        frame(-353, f"{PARTY_NAME} round a ring", brand.name_ring("white", "cyan")),
        frame(-344, "The ring of words turns over", brand.name_ring("cyan", "white"), {8: 138}),
        program(-330, "A spiral draws itself", Scene("arcs", 19, 25, {"color": 32, "draw": 150, "rotate": 140})),
        blackout(-304, "dark"),
        # ---- v. five minutes: the pulse. One beam turns on the beat and multiplies into a lattice ----
        frame(-300, "5:00", marker("5:00")),
        program(-292, "The clock gives the pulse: twelve markers, a tick a second",
                _tint(choreo.scenes("seconds_ring"), choreo.WHITE)),
        program(-276, "ONE beam, turning a notch on every beat (120 BPM from here)", reel.one_beam()),
        *[program(-260 + reel.PHRASE * i, f"The beam multiplies: {label}", scenes)
          for i, (label, scenes) in enumerate(reel.multiply()[1:])],
        program(-220, "The lattice: a curtain woven on the eighths", reel.weave()),
        frame(-212, "The lattice: two fans crossing from the corners, scissoring", reel.lattice_frame(), {7: 150}),
        frame(-203, "...denser, white through the blue, faster", reel.lattice_frame(6, ("blue", "white", "blue")), {7: 185}),
        program(-194, "Tunnel flight: two rings a beat", reel.tunnel()),
        seq(-188, "The tunnel collapses", "tunnel_fall"),
    ]


def _tint(scenes: list[Scene], color: int) -> list[Scene]:
    """A scene list in one Program colour (for graphics that would otherwise come in their own rainbow)."""
    return [Scene(s.group, s.picture, s.seconds, {**s.channels, "color": color}) for s in scenes]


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


def _wall(start: float, step: float = 4.0, looks=slice(None)) -> list[Cue]:
    """The Wall Show: the A-Knot stays in the middle and a new framing of beams lands every two bars."""
    from shows import reel
    return [frame(start + step * i, f"Wall show: {s.label.lower()}", s.points, s.motion)
            for i, s in enumerate(reel.wall_show()[looks])]


def _cues() -> list[Cue]:
    from shows import brand, choreo, reel  # brand imports this module; import at call time
    seq = lambda at, label, name: program(at, label, choreo.scenes(name))
    mark = lambda: brand.knot("white", size=reel.MARK_SIZE)
    rainbow = ("red", "yellow", "green", "cyan", "blue", "purple")
    return _gathering() + [
        # FAMILY: every built-in here is from the projector's LINE family. Changing family makes the
        # projector flash that family's title card ("线条 Line", "动画 Animation", "Merry Christmas")
        # and it cannot be masked (tested 2026-12-17). The night primes LINE at 17:58 and Program scenes
        # never change it, so the countdown never changes family.

        # ---- Act I: goodbye 2026 (pictures after beams; still only cool colours) ----
        blackout(-184, "Lights down: six seconds of dark"),
        frame(-178, f"{PARTY_NAME} title (traces in)", party_title()),
        frame(-170, "2026, slow coin flip (it melts at T-0:38)", words("2026", "white", 250, font="Roman Duplex"), "coin"),
        frame(-162, "A-Knot in ice colours, slow wave", brand.knot_gradient("ice"), {11: 120}),
        frame(-154, "GOODBYE marquee", brand.gradient(words("GOODBYE", "white", 150), "ice"), {9: 150}),
        frame(-146, "A curtain of beams, only just alive", reel.curtain(("blue",)), {11: 70}),
        program(-138, "Finger beams breathing on the beat, every fourth beat white", reel.curtain_chase()),
        frame(-130, "A wavy violet ring, turning slowly", reel.wavy_ring("purple", radius=285), {6: 140}),

        # ---- Act II: the clock wakes up (the pulse doubles: eighths) ----
        frame(-120, "2:00 to go (coin flip)", words("2:00", "cyan", 260), "coin"),
        program(-112, "Octagon gates rushing at you on the eighths", reel.gate_rush()),
        program(-104, "Tunnel flight: two rings a beat", reel.tunnel()),
        frame(-96, "Clock at 11:59 (slow spin)", clock_face(), {8: 150}),
        frame(-88, "TIME FLIES (ice ticker)", brand.gradient(words("TIME FLIES", "white", 150), "ice"), {9: 160}),
        program(-78, "The pulse, hammering: an eight-beam star punches on every beat", reel.star_pump()),
        program(-72, "Lightning crack (animated, Program A15)", Scene("animation_a", 15, 25, {"color": choreo.WHITE})),
        blackout(-66, "Breath: 6 s of dark"),

        # ---- Act III: the mark. It traces in alone, steps back, and beams find it (wall show, part one) ----
        frame(-60, "A-Knot traces in from the dark", logo(LOGO_MARK, "white")),
        *_wall(-54, looks=slice(0, 2)),
        *_wall(-46, looks=slice(3, 5)),
        frame(-38, "2026 melts (warp)", words("2026", "purple", 230), {11: 200}),
        frame(-30, "30 in a ring (zoom pulse)",
              words("30", "white", 200, budget=60) + pts([art.circle(270, segments=30)], "blue"), "zoom"),
        seq(-26, "The ring closes, faster and faster (iris)", "iris"),
        *_hype(-20),

        # ---- The count, the half-second of black, the star on midnight, the first colour ----
        *_count(),

        # ---- Release ----
        frame(3, "HAPPY NEW YEAR (multi-colour, a slow wave: readable from the first second)", happy_new_year(), {11: 90}),
        program(8, "Supernova: a starburst on every bar, rainbow rings blooming on the beats", reel.supernova()),
        frame(14, "2027 gold coin flip", words("2027", "yellow", 250, font="Roman Duplex"), {8: 200}),

        # ---- The lattice, in colour: the looks of the last five minutes again, on the same pulse ----
        seq(20, "Shells: gold, then red (launch, burst, sparkle)", "volley_gold"),
        program(28, "The cross clicks round, a new colour on every beat", reel.rainbow_cross()),
        program(36, "The fan thrown over on every beat, every beam its own colour", reel.rainbow_fan()),
        program(44, "Stars taking turns on the eighths, every colour", reel.rainbow_star_chase()),

        # ---- The Wall Show: blackout, a star from one point, then the mark framed by beams ----
        blackout(52, "HARD BLACKOUT: two seconds"),
        program(54, "A white star explodes from one point, then clicks round on the beat", reel.star_burst()),
        frame(58, "Wall show: the A-Knot, alone", mark()),
        *_wall(62),
        *_name_beats(86),
        frame(98, "Wall show: the mark in a curtain of every colour", reel.framed(mark(), reel.curtain(rainbow, 11, gap=190)),
              {11: 60}),
        program(104, "Finger beams in every colour, breathing on the beat", reel.rainbow_curtain()),
        program(110, "...then blue, every fourth beat violet", reel.curtain_chase((choreo.BLUE, choreo.BLUE, choreo.BLUE, choreo.VIOLET))),
        seq(116, "The white finish: starbursts popping", "crackle"),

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
