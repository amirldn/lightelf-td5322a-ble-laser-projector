"""Safari pieces that MOVE: eyes that blink in the dark, birds crossing, tracks appearing, a sun that rises.

No static line-art scenes (they read as clip art). Every look here is either
  * a tiny drawn frame whose whole point is the projector's motion on it (a flip that reads as a blink,
    a scroll that carries a flock across the wall, a warp that is heat shimmer or wind), or
  * a short run of frames a second or two apart (tracks appearing one print at a time, a sun climbing), or
  * the projector's own animated creatures (Program mode) with stacked motion, in authored order
    (shows/choreo.py: stampede, flock, night_hunt, waterhole, dust_devil, serpent).
SET_PIECES are the scenes the night plays; each has an arc and uses the dark.
"""

from __future__ import annotations

import math
import random

from lightelf import art
from shows.brand import Step, gradient, prog, seq
from shows.nye_countdown import pts

MOTIONS = {
    "still": None,
    "blink": {7: 138},             # a flip about the horizontal axis: the eyes close to a line and open again
    "blink_quick": {7: 175},
    "cross": {9: 150},             # drift sideways across the wall (wraps round)
    "cross_fast": {9: 205},
    "wingbeat": {9: 150, 11: 60},  # crossing with a gentle wave: the wings work
    "shimmer": {11: 75},           # heat haze
    "wind": {11: 110},
    "fall": {10: 215},             # rain
    "drizzle": {10: 170},
    "hover": {8: 140, 11: 60},
}


def _s(label, points, motion="still", hold=10.0) -> Step:
    return Step(label, points, MOTIONS[motion], hold)


def dark(hold=2.0) -> Step:
    return Step("dark beat", None, None, hold)


# --- eyes ---------------------------------------------------------------------------------

def eye(cx: float, cy: float, width: float, color: str, pupil: str = "white", slit: bool = True):
    """One almond eye: two lid arcs in a single closed stroke, plus a pupil."""
    a, h = width / 2, width * 0.3
    lid = lambda sign: [[cx + a * (i / 4 - 1), cy + sign * h * (1 - (i / 4 - 1) ** 2)] for i in range(9)]
    outline = lid(1) + lid(-1)[::-1][1:]
    mark = [[cx, cy - h * 0.85], [cx, cy + h * 0.85]] if slit else art.circle(h * 0.5, cx=cx, cy=cy, segments=6)
    return art.combine(pts([outline], color), pts([mark], pupil))


def eyes(pairs=((0, 0, 150),), colors=("green",), pupil="white", slit=True):
    """Pairs of eyes: (centre x, centre y, eye width) each. Keep them on y = 0: the blink is a flip about the
    horizontal axis through the middle of the frame, so eyes on that line close and open in place."""
    parts = []
    for (cx, cy, w), color in zip(pairs, colors * len(pairs)):
        gap = w * 0.68
        parts += [eye(cx - gap, cy, w, color, pupil, slit), eye(cx + gap, cy, w, color, pupil, slit)]
    return art.combine(*parts)


# --- birds ---------------------------------------------------------------------------------

def bird(cx: float, cy: float, span: float):
    """A bird a long way off: two shallow wing strokes meeting at the body."""
    return [[cx - span / 2, cy + span * 0.10], [cx - span * 0.22, cy + span * 0.26], [cx, cy],
            [cx + span * 0.22, cy + span * 0.26], [cx + span / 2, cy + span * 0.10]]


def flock(count: int = 7, color: str = "white", lead: str | None = "yellow"):
    """A V of birds heading right; scrolled sideways it crosses the wall and comes round again."""
    strokes = [bird(190, 30, 150)]
    for i in range(1, (count + 1) // 2 + (count + 1) % 2):
        for sign in (1, -1):
            if len(strokes) < count:
                strokes.append(bird(190 - 120 * i, 30 + sign * 88 * i, 132 - 10 * i))
    return art.combine(pts(strokes[:1], lead or color), pts(strokes[1:], color))


def scattered_birds(seed: int = 3, count: int = 6, color: str = "cyan"):
    rng = random.Random(seed)
    return pts([bird(rng.uniform(-250, 250), rng.uniform(-200, 220), rng.uniform(70, 130)) for _ in range(count)], color)


# --- tracks ---------------------------------------------------------------------------------

def paw(cx: float, cy: float, size: float, heading_deg: float):
    """One paw print pointing along `heading_deg`: a pad and four toes."""
    ca, sa = math.cos(math.radians(heading_deg - 90)), math.sin(math.radians(heading_deg - 90))
    place = lambda x, y: [cx + (x * ca - y * sa) * size, cy + (x * sa + y * ca) * size]
    pad = [place(x, y) for x, y in ((-0.5, -0.1), (0, 0.15), (0.5, -0.1), (0.42, -0.62), (0, -0.45), (-0.42, -0.62), (-0.5, -0.1))]
    toes = [[place(tx, ty), place(tx * 1.12, ty + 0.3)] for tx, ty in ((-0.75, 0.2), (-0.27, 0.55), (0.27, 0.55), (0.75, 0.2))]
    return [pad] + toes


def tracks(prints: int, color: str = "yellow", newest: str = "white"):
    """A cat walking up the wall, bottom-left to top-right: the first `prints` paw prints (1-5)."""
    heading = 50
    along = (math.cos(math.radians(heading)), math.sin(math.radians(heading)))
    side = (-along[1], along[0])
    parts = []
    for i in range(prints):
        d, off = -300 + 150 * i, (62 if i % 2 else -62)
        strokes = paw(d * along[0] + off * side[0], d * along[1] + off * side[1], 78, heading)
        parts.append(pts(strokes, newest if i == prints - 1 else color))
    return art.combine(*parts)


# --- land and sky -----------------------------------------------------------------------------

def sun(height: float = 0.0, palette: str = "sunset", stripes: int = 4, radius: float = 190, horizon: float = -150):
    """A striped sun on the horizon line. `height` 0 = centre on the horizon (half up), 1 = fully risen.
    Only the part above the horizon is drawn. Stripes are chords, so in haze the sun is a stack of sheets."""
    cy = horizon + height * radius * 1.25
    full = [[radius * math.cos(math.radians(d)), cy + radius * math.sin(math.radians(d))] for d in range(0, 360, 12)]
    up = [p[1] >= horizon for p in full]
    if all(up):
        arc = full + full[:1]
    else:   # one stroke: start where the outline comes up through the horizon, stop where it goes back under
        start = next(i for i in range(len(full)) if up[i] and not up[i - 1])
        arc = []
        for k in range(len(full)):
            if not up[(start + k) % len(full)]:
                break
            arc.append(full[(start + k) % len(full)])
    chords = []
    for i in range(stripes):
        y = cy - radius * (0.12 + 0.2 * i)
        if y < horizon + 12 or abs(y - cy) >= radius:
            continue
        half = math.sqrt(radius ** 2 - (y - cy) ** 2)
        chords.append([[-half, y], [half, y]])
    body = gradient(pts([arc] + chords, "yellow", steps=2), palette, 1)
    return art.combine(body, pts([[[-330, horizon], [330, horizon]]], "red", steps=4))


def grass(blades: int = 9, color: str = "green", tip: str = "yellow"):
    """Tall grass: curved blades from the bottom edge. With the warp motion the wind goes through it."""
    rng = random.Random(11)
    strokes = []
    for i in range(blades):
        x = -260 + 520 * i / (blades - 1)
        lean, top = rng.uniform(-70, 70), rng.uniform(40, 230)
        strokes.append([[x, -320], [x + lean * 0.25, -320 + (top + 320) * 0.5], [x + lean, top]])
    return gradient(pts(strokes, color, steps=3), "jungle", 1) if tip else pts(strokes, color, steps=3)


def rain(drops: int = 14, color: str = "blue"):
    """Short slanting dashes; scrolled down fast, it rains."""
    rng = random.Random(5)
    strokes = []
    for _ in range(drops):
        x, y, length = rng.uniform(-300, 280), rng.uniform(-280, 300), rng.uniform(35, 70)
        strokes.append([[x, y], [x + length * 0.25, y - length]])
    return pts(strokes, color, steps=2)


def fireflies(count: int = 9, seed: int = 2, colors=("yellow", "green")):
    """A few slow points of light (each is its own beam in haze). Always sent with motion."""
    rng = random.Random(seed)
    parts = []
    for i in range(count):
        x, y = rng.uniform(-290, 290), rng.uniform(-260, 290)
        parts.append(pts([[[x, y], [x + 3, y + 2]]], colors[i % len(colors)]))
    return art.combine(*parts)


# --- scenes -----------------------------------------------------------------------------------

ONE_PAIR = ((140, 0, 130),)
THREE_PAIRS = ((-232, 0, 62), (-20, 0, 100), (228, 0, 70))
CLOSE_UP = ((0, 0, 270),)


def eyes_in_the_dark():
    return [dark(3), _s("Eyes open in the dark", eyes(ONE_PAIR, ("green",)), "blink", 11),
            _s("More eyes", eyes(THREE_PAIRS, ("yellow", "green", "yellow")), "blink", 13), dark(1.5),
            _s("Very close", eyes(CLOSE_UP, ("yellow",), pupil="red"), "blink", 10), dark(2)]


def night_tracks():
    steps = [dark(2)]
    steps += [_s(f"Tracks: print {n}", tracks(n), "still", 1.3 if n < 5 else 4) for n in range(1, 6)]
    return steps + [dark(1.5), _s("It is watching", eyes(CLOSE_UP, ("green",)), "blink", 9),
                    prog("The big cat steps out", "animation_a", 34, 14), dark(1.5)]


def great_migration():
    return [_s("A flock crosses the wall", flock(), "wingbeat", 16), seq("flock", 26),
            _s("Scattered birds, drifting", scattered_birds(), "cross", 12), seq("stampede", 21),
            seq("dust_devil", 12)]


def savanna_sunrise():
    climb = [_s(f"The sun climbs ({int(h * 100)}%)", sun(h), "still", 2.4) for h in (-0.45, -0.1, 0.3, 0.7)]
    return [dark(2), Step("Horizon: one line of light", pts([[[-330, -150], [330, -150]]], "red", steps=4), None, 7),
            *climb, _s("The risen sun shimmers", sun(1.0), "shimmer", 16),
            _s("A flock leaves", flock(5, "yellow", "white"), "wingbeat", 12), seq("waterhole", 18)]


def savanna_sunset():
    sink = [_s(f"The sun sinks ({int(h * 100)}%)", sun(h, "neon"), "still", 2.4) for h in (0.6, 0.2, -0.2, -0.5)]
    return [_s("Low sun, heat shimmer", sun(1.0, "neon"), "shimmer", 16), *sink,
            Step("Last light on the horizon", pts([[[-330, -150], [330, -150]]], "purple", steps=4), {11: 75}, 8),
            dark(2), _s("Eyes open in the dark", eyes(ONE_PAIR, ("green",)), "blink", 10)]


def tall_grass():
    return [_s("Wind in the tall grass", grass(), "wind", 16), seq("serpent", 13),
            _s("Something in the grass", eyes(((-120, 0, 110),), ("yellow",)), "blink", 9), dark(1.5),
            prog("Bird of prey swooping", "animation_a", 20, 12, hmove=150)]


def storm_on_the_plain():
    return [seq("dust_devil", 12), prog("Lightning", "animation_a", 15, 3), dark(1),
            _s("Rain", rain(), "fall", 14), prog("Lightning again", "animation_a", 15, 2.5, flow=250),
            _s("Rain, easing", rain(8, "cyan"), "drizzle", 8), dark(2),
            _s("Fireflies come out", fireflies(), "hover", 14)]


def fireflies_at_dusk():
    return [dark(2), _s("Fireflies", fireflies(6, 4), "hover", 14), _s("More fireflies", fireflies(11, 2), "hover", 14),
            _s("Eyes among them", eyes(ONE_PAIR, ("green",)), "blink", 9)]


def creature_feature():
    return [prog("Flamingo", "animation_a", 3, 12), prog("Parrot in flight", "animation_a", 10, 10, hmove=160),
            prog("Kangaroo bounding across", "animation_a", 33, 9, hmove=205), dark(1.2),
            prog("Winged lion", "animation_a", 2, 12), prog("Eagle", "animation_a", 6, 10, vflip=140)]


SET_PIECES = {  # name -> (factory, energy 1-5, tags)
    "eyes_in_the_dark": (eyes_in_the_dark, 1, {"safari", "calm", "dark"}),
    "night_tracks": (night_tracks, 2, {"safari", "animal", "dark"}),
    "great_migration": (great_migration, 3, {"safari", "animal"}),
    "savanna_sunrise": (savanna_sunrise, 2, {"safari", "calm", "dawn"}),
    "savanna_sunset": (savanna_sunset, 1, {"safari", "calm", "dusk"}),
    "tall_grass": (tall_grass, 2, {"safari", "animal", "calm"}),
    "storm_on_the_plain": (storm_on_the_plain, 3, {"safari", "haze"}),
    "fireflies_at_dusk": (fireflies_at_dusk, 1, {"safari", "calm", "haze", "dark"}),
    "creature_feature": (creature_feature, 3, {"safari", "animal"}),
}


def all_looks() -> list[tuple[str, list, dict | None]]:
    """Every drawn look, for previews and validation."""
    out = []
    for name, (factory, _, _) in SET_PIECES.items():
        for step in factory():
            if step.points is not None:
                out.append((f"{name}: {step.label}", step.points, step.motion))
    return out
