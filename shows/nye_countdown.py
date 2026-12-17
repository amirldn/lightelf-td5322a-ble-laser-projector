"""NYE 2026 -> 2027 safari countdown: the cue list.

Times are seconds relative to midnight (negative = before). Every cue is ONE
frame or ONE built-in effect; all motion comes from the projector itself.
Arc (see docs/countdown-design.md):
  Act I   T-3:00  Into the wild           party-name title, 2026, A-Knot wave, warm, slow, animals
  Act II  T-2:00  The clock wakes up      cool, geometric, clocks, tension
  Act III T-1:00  The mark                A-Knot reveal, energy climbs, 2026 melts
  Count   T-0:10  Ten digits, ten looks   10..4 all different, 3-2-1 lock still
  Zero    T+0:00  Release                 burst, HAPPY NEW YEAR, 2027, fireworks
  Party   T+0:44  Party on the plains     balloons, hats, party name, A-Knot viewfinder, sound-reactive animals
  False   T+2:04  "The end"               blackout + end card...
  Finale  T+2:17  ...then the real finale, ending on a sound-reactive party look
"""

from __future__ import annotations

import math
import sys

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


def _cues() -> list[Cue]:
    from shows import brand  # brand imports this module; import at call time
    return [
        # FAMILY: every built-in here is from the projector's LINE family. Changing family makes the
        # projector flash that family's title card ("线条 Line", "动画 Animation", "Merry Christmas")
        # and it cannot be masked (tested 2026-12-17), so the night enters LINE during the 23:50 gather
        # and the countdown never changes family. Animals, clocks, HAPPY NEW YEAR are our own frames.

        # ---- Act I: goodbye 2026 (warm, slow, one thing at a time) ----
        blackout(-180, "Lights down"),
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

        # ---- Act III: the mark (logo reveal, energy climbs) ----
        frame(-60, "A-Knot traces in from the dark", logo(LOGO_MARK, "white")),
        frame(-52, "A-Knot coin flip (purple)", logo(LOGO_MARK, "purple"), "coin"),
        frame(-44, "A-Knot signature flip (cyan)", logo(LOGO_SIGNATURE, "cyan"), {7: 190}),
        builtin(-37, "Fan of rays (colour jump)", "line", 2, color="jump", speed=85),
        frame(-30, "30 in a ring (zoom pulse)",
              words("30", "yellow", 200, budget=60) + pts([art.circle(270, segments=30)], "red"), "zoom"),
        builtin(-24, "Rings accelerate", "line", 25, color="white", speed=100),
        frame(-18, "2026 melts (warp)", words("2026", "red", 230), {11: 200}),
        blackout(-13, "Blackout: 3 s of anticipation"),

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

        # ---- Zero: release ----
        builtin(0, "BOOM: asterisk burst", "line", 48, color="jump", size=85, speed=90),
        frame(3, "HAPPY NEW YEAR (multi-colour)", happy_new_year(), {8: 170}),
        frame(10, "2027 gold coin flip", words("2027", "yellow", 250, font="Roman Duplex"), {8: 200}),
        builtin(17, "Firework flowers", "line", 14, color="jump", size=75, speed=80),
        frame(24, "Peony burst (zoom pulse)", burst(("red", "yellow", "cyan"), ring="white"), "zoom"),
        builtin(30, "Rockets rising", "line", 15, color="jump", size=70),
        frame(37, "Double burst tumble", burst(("purple", "green"), rays=20, inner=80, outer=300), {7: 150, 8: 210}),
        frame(44, "A-Knot gold coin flip", logo(LOGO_MARK, "yellow"), {8: 200}),

        # ---- Party ----
        builtin(52, "Party hats", "line", 22, color="jump"),
        builtin(60, "Row of stars", "line", 37, color="jump"),
        frame(68, "Willow burst (release)", willow(), {10: 140}),
        builtin(76, "Scattered sparkle dots (breather)", "line", 7),
        frame(82, f"{PARTY_NAME} (slow coin)", party_name_after(), {8: 150}),
        frame(90, "A-Knot viewfinder, zoom pulse", brand.knot_viewfinder("white", "purple"), {7: 170, 8: 170}),
        builtin(98, "Propeller, sound-reactive", "line", 49, color="jump", sound=True),
        builtin(106, "Fan of beams, sound-reactive", "line", 45, sound=True),
        builtin(114, "Seven-point star", "line", 46, color="jump", speed=80),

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
        builtin(176, "Sparkles, sound-reactive (runs on)", "line", 42, color="jump", sound=True),
    ]
