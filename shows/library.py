"""The look library: every reusable laser look in the repo, in ONE registry, so every show draws from the same kit.

The looks themselves stay where they were written (shows/icons.py, motion.py, beams.py, geometry.py, reel.py,
brand.py, safari.py, choreo.py, nye_countdown.py, scenes.py); this module only wraps them. Each is an `Entry` with a
stable id, a kind, an energy (1 still .. 5 peak), tags, and one way to build it whatever it is made of:

    from shows import library
    heart = library.get("icon:heart")
    heart.cues(at=12.0, colors=("red", "white"))          # timed show cues (frames or Program lists), ready to send
    library.find(kind="beam", tags={"haze"}, energy=(3, 5))
    library.pick(7, kind="icon", tags={"party"}, avoid=recent_ids)          # seeded: the same 7 picks the same look

Kinds (the id's prefix):

    icon    pictograms with steps and a firmware motion (shows/icons.py)
    beam    beam patterns: Program lists fitted to a tempo (shows/motion.py PATTERNS, take_away)
    text    text entrances: the same words, a different arrival (shows/motion.py STYLES, spell)
    fx      wrappers that change another look: double vision, busy, strobe, rainbow, riser, gradient
    haze    drawn haze looks: sheets, fans, cones (shows/beams.py LOOKS)
    geo     drawn geometry (shows/geometry.py LOOKS)
    reel    the beam-show vocabulary on a 120 BPM pulse, and its drawn beam frames (shows/reel.py)
    seq     keyframed Program sequences the projector loops by itself (shows/choreo.py)
    logo    the mark, the wordmark and the party name (shows/brand.py; your own artwork via shows/settings.py)
            (the cherry family, shows/cherry.py, sits under geo / haze / reel / beam / scene as `cherry_*`)
    safari  eyes, birds, tracks, sun, grass, rain, fireflies (shows/safari.py)
    nye     the countdown's graphics: clock, fireworks, the year (shows/nye_countdown.py)
    scene   authored multi-step pieces with their own arc (shows/scenes.py: everything the night plays)
    prog    curated single Program-mode graphics (shows/program_picks.json)

What every entry accepts (anything it has no use for is ignored):

    grid     a motion.Grid (tempo). Beat-locked kinds (beam, icon, text, fx) fit themselves to it; default 120 BPM.
    beats    how long it has, in beats of the grid.
    colors   colour names. Drawn frames are recoloured in order of appearance; Program lists take the first two
             as main and accent (white, red, purple, blue, green, yellow, cyan, magenta, own, cycle); text takes a
             motion.SCHEMES name or a tuple; icons take (main, accent).
    text     the words, for entries tagged needs-text (every one has a neutral sample of its own).
    k        a variation number: the same look, not the same again.
    palette  a brand.PALETTES name, for logo looks and scenes.
    hold     (cues only) seconds the whole entry lasts; its steps keep their proportions.

Tags come from where the look was written (calm, peak, haze, beam, geometry, festive, reserved, safari, brand...)
plus what the registry can see for itself: frame / program, multi-step, beat-locked, needs-text, colour-able, the
motion (still, spin, coin, flip, tumble, zoom, pulse, grow, scroll, warp, draw-on, step, strobe, scan, colour-chase)
and `vendor` (built on the projector's own figurative graphics). `sting` marks the short looks the all-night set
drops between its scenes (shows/night.py).

`python -m tools.library list | show ID | gallery` browses it; docs/LIBRARY.md is the generated catalogue.
"""

from __future__ import annotations

import inspect
import json
import random
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Callable

from lightelf import art, show
from lightelf.program import Scene
from shows import beams, brand, cherry, choreo, geometry, icons, motion, nye_countdown, reel, safari, scenes
from shows.brand import Step

DEFAULT_GRID = motion.Grid(120)          # the reel's pulse: a beat is half a second, every step a whole tenth
PROGRAM_COLORS = {"white": motion.WHITE, "red": motion.RED, "purple": motion.VIOLET, "violet": motion.VIOLET,
                  "blue": motion.BLUE, "green": motion.GREEN, "own": motion.OWN, "yellow": motion.GOLD,
                  "gold": motion.GOLD, "cyan": motion.CYAN, "magenta": motion.MAGENTA, "cycle": motion.CYCLE}
GEOMETRIC_GROUPS = {"lines", "arcs", "dots", "bright_dots"}      # plain shapes; the other groups are figurative art
KINDS = ("icon", "beam", "text", "fx", "haze", "geo", "reel", "seq", "logo", "safari", "nye", "scene", "prog")
PROGRAM_FILE = Path(__file__).with_name("program_picks.json")


@dataclass(frozen=True)
class Ask:
    """What the caller wants of a look (see the module docstring). `opts` carries anything kind-specific
    (an icon's size, a pattern's wrap, the look an fx is applied to)."""
    grid: motion.Grid = DEFAULT_GRID
    beats: float | None = None
    colors: tuple | str | None = None
    text: str | None = None
    k: int = 0
    palette: str = "ice"
    opts: dict = field(default_factory=dict)

    def seconds(self, natural: float) -> float:
        """How long a single look holds: the beats asked for, else its natural length."""
        return self.beats * self.grid.beat if self.beats else natural


@dataclass(eq=False)
class Entry:
    id: str
    kind: str
    note: str                      # how it animates, in a line
    energy: int                    # 1 (still, sparse) .. 5 (peak)
    base: frozenset                # the tags it was given (where it was written, and by kind)
    source: str                    # where the look itself lives, e.g. "shows.icons.heart"
    build: Callable[[Ask], list[Step]] = field(repr=False)
    sample: str | None = None      # neutral sample words, for entries that need text

    @property
    def name(self) -> str:
        return self.id.partition(":")[2]

    def steps(self, *, grid: motion.Grid | None = None, beats: float | None = None, colors=None, text: str | None = None,
              k: int = 0, palette: str = "ice", **opts) -> list[Step]:
        """The look as Steps (shows/brand.py: a drawn frame with its motion, or a Program list, and a hold)."""
        return self.build(Ask(grid or DEFAULT_GRID, beats, colors, text or self.sample, k, palette, opts))

    def cues(self, at: float = 0.0, *, hold: float | None = None, label: str | None = None, **how) -> list[show.Cue]:
        """The look as show cues, the first landing at `at` and each next one a step's hold later. hold: seconds
        for the whole entry. Every cue carries the entry's id and energy, `look` (the id again) and, for a
        Program list, `scenes`. `how`: grid, beats, colors, text, k, palette (see the module docstring).
        The list always passes show.build: a step whose frame cannot be sent inside the hold before it lands as
        soon as it can instead (beat-locked kinds are never moved: there, show.build tells you it does not fit)."""
        steps = self.steps(**how)
        total = sum(s.hold for s in steps)
        scale = hold / total if hold and total else 1.0
        out, t = [], at
        for step in steps:
            seconds, text = step.hold * scale, f"{label or self.id}: {step.label}"
            if step.scenes is not None:
                cue = show.program(t, text, step.scenes, hold=seconds, id=self.id, energy=self.energy)
                cue.scenes = step.scenes
            elif step.points is None:
                cue = show.blackout(t, f"{label or self.id}: dark beat", hold=seconds, id="blackout:beat")
            else:
                cue = show.frame(t, text, step.points, step.motion, hold=seconds, id=self.id, energy=self.energy)
            if out and "beat-locked" not in self.base:
                cue.at = max(t, out[-1].at + show.COMMAND_GAP_SECONDS + 2 * show.MIN_SLACK_SECONDS + show.encode(cue).seconds)
            cue.look = self.id
            out.append(cue)
            t = cue.at + seconds
        return out

    # -- what the registry can see for itself (built once, on first use) ------------------------------------

    @cached_property
    def _default(self) -> list[Step]:
        return self.steps()

    @cached_property
    def points(self) -> int | None:
        """Points in its largest drawn frame (None: all Program lists)."""
        counts = [len(s.points) for s in self._default if s.points]
        return max(counts) if counts else None

    @cached_property
    def step_count(self) -> int:
        """Lit steps: frames and Program lists it sends (dark beats not counted)."""
        return sum(1 for s in self._default if s.points or s.scenes)

    @cached_property
    def seconds(self) -> float:
        return sum(s.hold for s in self._default)

    @cached_property
    def groups(self) -> frozenset:
        """Program groups it uses."""
        return frozenset(sc.group for s in self._default for sc in s.scenes or ())

    @cached_property
    def tags(self) -> frozenset:
        seen = set(self.base)
        frames = [s for s in self._default if s.points]
        lists = [s for s in self._default if s.scenes]
        seen |= {"frame"} if frames else set()
        seen |= {"program"} if lists else set()
        if self.step_count > 1:
            seen.add("multi-step")
        for s in frames:
            seen |= frame_motion(s.motion)
        for s in lists:
            seen |= program_motion(s.scenes)
        if self.groups - GEOMETRIC_GROUPS:
            seen.add("vendor")
        return frozenset(seen)

    @cached_property
    def animates(self) -> str:
        """How it moves, read off what it sends: the firmware motion of its frames, the channels of its lists."""
        return ", ".join(sorted(self.tags & MOTION_TAGS)) or "still"


MOTION_TAGS = frozenset({"still", "spin", "tilt", "coin", "flip", "tumble", "zoom", "pulse", "grow", "shrink", "scroll",
                         "warp", "draw-on", "step", "strobe", "scan", "colour-chase"})


def frame_motion(cnf: dict | None) -> set:
    """Motion tags of a drawn frame's cnf block ({index: value})."""
    if not cnf or not any(cnf.values()):
        return {"still"}
    out = set()
    if cnf.get(5):
        out.add("zoom" if cnf[5] >= 128 else "grow" if cnf[5] < 50 else "shrink" if cnf[5] < 90 else "pulse")
    if cnf.get(6):
        out.add("spin" if cnf[6] >= 128 else "tilt")
    if cnf.get(7) and cnf.get(8):
        out.add("zoom" if cnf[7] == cnf[8] else "tumble")
    elif cnf.get(7):
        out.add("flip")
    elif cnf.get(8):
        out.add("coin")
    if cnf.get(9) or cnf.get(10):
        out.add("scroll")
    if cnf.get(11):
        out.add("warp")
    if cnf.get(12):
        out.add("draw-on")
    return out


def program_motion(scenes_: list[Scene]) -> set:
    """Motion tags of a Program list: stepping, and the continuous channels (128+) riding on its steps."""
    out = {"step"} if len(scenes_) > 1 else set()
    lit = [s for s in scenes_ if s.group != "dots"]
    if len(lit) < len(scenes_) and len(scenes_) > 1 and min(s.seconds for s in scenes_) <= 0.3:
        out.add("strobe")
    names = {"rotate": "spin", "zoom": "zoom", "hmove": "scan", "vmove": "scan", "wave": "warp", "draw": "draw-on",
             "flow": "colour-chase", "hflip": "flip", "vflip": "flip"}
    for s in lit:
        out |= {tag for ch, tag in names.items() if s.channels.get(ch, 0) >= 128}
    return out or {"still"}


def recolor(points: list[list[int]], colors) -> list[list[int]]:
    """A drawn frame in other colours: its own colours, in order of appearance, become `colors` in turn."""
    if not colors:
        return points
    colors = (colors,) if isinstance(colors, str) else colors
    order: list[int] = []
    for p in points:
        if p[2] and p[2] not in order:
            order.append(p[2])
    table = {c: art.COLORS[colors[i % len(colors)]] for i, c in enumerate(order)}
    return [[p[0], p[1], table[p[2]] if p[2] else 0, *p[3:]] for p in points]


def program_colors(colors) -> tuple:
    """Colour names (or Program colour numbers) as Program colour numbers."""
    colors = (colors,) if isinstance(colors, (str, int)) else colors
    return tuple(c if isinstance(c, int) else PROGRAM_COLORS[c] for c in colors)


def _pair(palette: str) -> tuple[str, str, str]:
    """A brand palette as (first, last, middle-or-last): the two ends lead."""
    a, b, c = (brand.PALETTES[palette] * 3)[:3]
    return a, brand.PALETTES[palette][-1], c


# --- the registry ----------------------------------------------------------------------------------------------

LIBRARY: dict[str, Entry] = {}


def _add(id_: str, note: str, energy: int, tags, source: str, build, sample: str | None = None) -> None:
    kind = id_.partition(":")[0]
    if id_ in LIBRARY or kind not in KINDS or not 1 <= energy <= 5:
        raise ValueError(f"library: bad or duplicate entry {id_!r}")
    tags = set(tags) | ({"needs-text"} if sample else set())
    LIBRARY[id_] = Entry(id_, kind, note, energy, frozenset(tags), source, build, sample)


def _frame(label: str, make: Callable[[Ask], list], cnf, natural: float) -> Callable[[Ask], list[Step]]:
    """A one-frame look: make(ask) -> points, recoloured if colours were asked for."""
    return lambda ask: [Step(label, recolor(make(ask), ask.colors), cnf, ask.seconds(natural))]


def _list(label: str, make: Callable[[Ask], list[Scene]], natural: float) -> Callable[[Ask], list[Step]]:
    return lambda ask: [Step(label, None, None, ask.seconds(natural), make(ask))]


def _with_colors(builder, ask: Ask):
    """Call a Program-list builder with the colours asked for, as far as it takes any."""
    if not ask.colors:
        return builder()
    params = [p for p in inspect.signature(builder).parameters.values() if p.default is not p.empty]
    colors = program_colors(ask.colors)
    if params and params[0].name == "colors":
        return builder(colors=colors)
    names = [p.name for p in params if p.name in ("color", "hit", "a", "b")]
    return builder(**dict(zip(names, colors)))


# -- icons ---------------------------------------------------------------------------------------------------------

ICON_FACTS = {  # name -> (energy, tags). `party`: fits a party with no song behind it (the night's stings)
    "heart": (3, {"love", "party"}), "skull": (3, {"dark"}), "eye": (2, {"dark"}), "eyes": (2, {"dark"}),
    "dizzy": (4, {"playful"}), "spiral": (4, {"party", "geometry"}), "hand": (4, {"people", "party"}),
    "hands": (4, {"people", "party"}), "fingers": (3, {"count"}), "tally": (3, {"count"}), "flag": (3, {"race"}),
    "ecg": (3, {"love"}), "runner": (4, {"people", "race"}), "stopwatch": (3, {"time", "race", "party"}),
    "room": (2, {"dark"}), "person": (2, {"people", "party"}), "people": (3, {"people", "party"}),
    "stranger": (2, {"people", "dark"}), "question": (3, {"playful"}), "exclaim": (4, {"playful"}),
    "pin": (2, {"place"}), "compass": (3, {"place"}), "lungs": (1, {"calm"}), "wave": (2, {"calm"}),
    "bolt": (5, {"peak", "party"}), "rocket": (5, {"peak", "party", "festive"}), "sparkle": (3, {"festive", "party"}),
    "sparkles": (3, {"festive", "party"}), "scribble": (4, {"playful"}), "arrow": (3, {"place"}),
    # the line figure and its world (shows/illustrate.py): a story in pictures
    "slump": (1, {"people", "dark", "story"}), "trapped": (2, {"people", "dark", "story"}),
    "cage": (2, {"people", "dark", "story", "3d"}), "rope": (2, {"story"}), "rescue": (4, {"people", "story"}),
    "unravel": (3, {"story", "morph"}), "touch": (2, {"people", "love", "story"}), "bubble": (2, {"people", "playful"}),
    "speaker": (4, {"music", "party"}), "metronome": (4, {"music", "time"}), "note": (3, {"music", "party"}),
    "dancer": (5, {"people", "music", "party", "peak"}), "couple": (4, {"people", "love", "party"}),
    "laugh": (4, {"playful", "party"}), "calm": (1, {"calm", "morph"}), "sun": (3, {"festive", "party"}),
    "birds": (2, {"calm", "festive"}), "shock": (5, {"playful", "peak"}), "door": (2, {"story", "place"}),
    "heart_to_sun": (4, {"love", "music", "morph"}), "way_out": (3, {"story", "morph"}),
    "tunnel": (4, {"geometry", "3d", "party"}), "dancefloor": (5, {"people", "music", "party", "peak", "3d"}),
    # the cherry family's pictograms (shows/cherry.py has the rest): calm, in their own colours
    "cherry": (2, {"cherry", "calm", "festive", "party"}), "cherry_heart": (2, {"cherry", "calm", "festive", "love", "party"}),
}


def _icon(name: str) -> Callable[[Ask], list[Step]]:
    def build(ask: Ask) -> list[Step]:
        info, every = icons.ICONS[name], ask.opts.get("every", 2)          # a step every half bar
        n = info.steps if not ask.beats else max(1, min(info.steps, int(ask.beats // every)))
        look = {key: ask.opts[key] for key in ("size", "x", "y", "turn", "mirror", "each", "steps") if key in ask.opts}
        colors = icons.OWN_COLORS.get(name) or ((ask.colors,) if isinstance(ask.colors, str) else ask.colors) or ("white", "cyan")
        last = (ask.beats - every * (n - 1)) if ask.beats else every
        return [Step(f"{name} {i + 1}/{n}", icons.icon(name, (ask.k + i) % info.steps, colors, **look), info.motion,
                     (last if i == n - 1 else every) * ask.grid.beat) for i in range(n)]
    return build


def _load_song_pictures() -> None:
    """Import every finished song show (shows/tracks/*.py, not the _draft_ ones), so the pictures each one drew and
    registered with icons.add() join the library: every song adds to what the next show and the night can use."""
    import importlib
    for module in sorted((Path(__file__).parent / "tracks").glob("[a-z]*.py")):
        try:
            importlib.import_module(f"shows.tracks.{module.stem}")
        except Exception as broken:        # a song that doesn't import must not take the whole library down
            print(f"library: skipped the pictures of shows/tracks/{module.name} ({broken})")


_load_song_pictures()
for _name, _info in icons.ICONS.items():
    _energy, _tags = ICON_FACTS.get(_name) or icons.FACTS.get(_name, (3, set()))
    _add(f"icon:{_name}", _info.note, _energy, _tags | {"picture", "beat-locked"} |
         (set() if _name in icons.OWN_COLORS else {"colour-able"}) |
         ({"sting"} if "party" in _tags else set()), f"shows.icons.{_info.draw.__name__}", _icon(_name))


# -- beam patterns (Program lists fitted to the tempo) ---------------------------------------------------------------

BEAM_FACTS = {  # name -> (energy, tags)
    "beam": (1, {"calm"}), "twin": (2, set()), "sweep": (3, set()), "fan_scan": (3, set()), "lattice": (4, {"peak"}),
    "weave": (4, {"peak"}), "curtain": (3, set()), "tunnel": (4, set()), "star_strobe": (5, {"peak"}),
    "scissor": (3, set()), "pinwheel": (4, set()), "rails": (3, set()), "gate_rush": (4, {"geometry"}),
    "star_chase": (4, {"peak"}), "iris": (3, set()), "ladder": (3, set()), "orbit": (2, set()), "cross_click": (3, set()),
    "bloom": (1, {"calm"}), "liquid": (1, {"calm"}), "spiral": (2, {"calm"}), "burst": (5, {"peak", "festive", "reserved"}),
    "take_away": (2, set()),
}
WRAPS = {"busy": lambda specs, ask: motion.busy(specs, ask.opts.get("how", "pump")),
         "strobe": lambda specs, ask: motion.strobe(specs, ask.opts.get("every", 2))}


def beam_specs(name: str, ask: Ask) -> list[tuple]:
    """A beam pattern's steps for what was asked: colours, variation, and a wrap (busy, strobe, rainbow)."""
    pattern = motion.take_away if name == "take_away" else motion.PATTERNS[name]
    wrap, params, how = ask.opts.get("wrap"), inspect.signature(pattern).parameters, {}
    if "k" in params:
        how["k"] = ask.k
    if wrap == "rainbow":                       # the pictures' own colours, the colour chase running
        how.update({p: motion.OWN for p in ("a", "b") if p in params})
        return motion.also(motion.tint(pattern(**how), motion.OWN), flow=(200, 250)[ask.k % 2])
    if ask.colors:
        colors = program_colors(ask.colors)
        if "colors" in params:
            how["colors"] = colors
        else:
            how.update(zip([p for p in ("a", "b") if p in params], colors))
    specs = pattern(**how)
    return WRAPS[wrap](specs, ask) if wrap else specs


def _fitted(specs: list[tuple], ask: Ask, beats: float) -> list[Scene]:
    return ask.grid.fit(specs, beats) if len(specs) > 1 else ask.grid.hold(specs[0])


def _beam(name: str, **fixed) -> Callable[[Ask], list[Step]]:
    def build(ask: Ask) -> list[Step]:
        ask = Ask(ask.grid, ask.beats, ask.colors, ask.text, ask.k, ask.palette, {**fixed, **ask.opts})
        beats = ask.beats or 4
        label = name.replace("_", " ") + (f", {ask.opts['wrap']}" if ask.opts.get("wrap") else "")
        return [Step(label, None, None, beats * ask.grid.beat, _fitted(beam_specs(name, ask), ask, beats))]
    return build


for _name, (_energy, _tags) in BEAM_FACTS.items():
    _fn = motion.take_away if _name == "take_away" else motion.PATTERNS[_name]
    _add(f"beam:{_name}", _fn.__doc__.strip().split("\n")[0].rstrip("."), _energy,
         _tags | {"beam", "haze", "beat-locked", "colour-able", "sting"}, f"shows.motion.{_name}", _beam(_name))


# -- text entrances --------------------------------------------------------------------------------------------------

TEXT_FACTS = {  # style -> (energy, sample words)
    "write": (2, "LASER"), "words": (4, "HELLO LASER SHOW 2027"), "stack": (3, "HELLO LASER 2027"), "coin": (3, "LASER"),
    "wave": (3, "LASER"), "roll": (3, "LASER"), "grow": (3, "2027"), "tilt": (4, "LASER"), "chase": (4, "HELLO"),
    "spin": (4, "2027"), "tumble": (5, "LASER"), "zoom": (4, "HELLO"), "beams": (3, "LASER"), "hit": (5, "HELLO"),
    "echo": (2, "LASER"), "pulse": (2, "2027"), "whisper": (1, "hello"), "spell": (3, "LASER"),
}


def _scheme(colors) -> str:
    """A text colour scheme by name, or made from a tuple of colour names (and kept under their joined name)."""
    if not colors:
        return "ice"
    if isinstance(colors, str) and colors in motion.SCHEMES:
        return colors
    colors = (colors,) if isinstance(colors, str) else tuple(colors)
    known = next((name for name, value in motion.SCHEMES.items() if value == colors), None)
    if known is None:
        known = "+".join(colors)
        motion.SCHEMES[known] = colors
    return known


def _text(style: str) -> Callable[[Ask], list[Step]]:
    def build(ask: Ask) -> list[Step]:
        beats = ask.beats or 8
        look = motion.Look(style, ask.opts.get("font", "Futural"), _scheme(ask.colors), ask.opts.get("scale", 1.0),
                           ask.opts.get("drive", 0.0))
        made = motion.text_steps(ask.text, look, ask.grid, beats, ask.opts.get("lead", 4), ask.opts.get("single", False))
        ends = [s.beat for s in made[1:]] + [max(beats, made[-1].beat + 2)]
        return [Step(s.note, s.points, s.motion, (end - s.beat) * ask.grid.beat) for s, end in zip(made, ends)]
    return build


for _name, (_energy, _sample) in TEXT_FACTS.items():
    _note = motion.STYLES[_name].note if _name in motion.STYLES else "spelled out on the beat, then the whole word breathes"
    _add(f"text:{_name}", _note, _energy, {"type", "beat-locked", "colour-able"}, f"shows.motion.STYLES[{_name!r}]",
         _text(_name), sample=_sample)


# -- wrappers: a look made from another look -------------------------------------------------------------------------

def _double_vision(ask: Ask) -> list[Step]:
    base = get(ask.opts.get("on", "icon:eyes"))
    how = {key: value for key, value in ask.opts.items() if key not in ("on", "gap", "rise")}
    out = []
    for step in base.steps(grid=ask.grid, beats=ask.beats, text=ask.text, k=ask.k, palette=ask.palette, **how):
        if step.points:
            sharp = motion.hard_fit(step.points, art.DRAW_POINT_BUDGET // 2)
            points = icons.double_vision(sharp, ask.opts.get("gap", 22), ask.colors or ("cyan", "red"), ask.opts.get("rise", 8))
            step = Step(f"{step.label}, seen double", points, step.motion, step.hold)
        out.append(step)
    return out


def _gradient(ask: Ask) -> list[Step]:
    base = get(ask.opts.get("on", "geo:spiral"))
    how = {key: value for key, value in ask.opts.items() if key not in ("on", "axis")}
    return [Step(f"{s.label}, {ask.palette} gradient", brand.gradient(s.points, ask.palette, ask.opts.get("axis", 0)), s.motion, s.hold)
            if s.points else s for s in base.steps(grid=ask.grid, beats=ask.beats, text=ask.text, k=ask.k, **how)]


def _riser(ask: Ask) -> list[Step]:
    name = ask.opts.get("on", "beam:star_chase").partition(":")[2]
    lit = [s for s in beam_specs(name, Ask(ask.grid, None, ask.colors, None, ask.k)) if s is not motion.OFF]
    beats = ask.beats or 8
    scenes_ = ask.grid.riser(lambda i: lit[i % len(lit)], beats, ask.opts.get("start", 0.3), ask.opts.get("end", 0.1))
    return [Step(f"riser on {name.replace('_', ' ')}", None, None, beats * ask.grid.beat, scenes_)]


_add("fx:double_vision", "any frame printed twice in two colours, out of register (on=: the look it is applied to)", 3,
     {"picture", "colour-able", "beat-locked", "wrapper"}, "shows.icons.double_vision", _double_vision)
_add("fx:gradient", "any drawn frame recoloured in bands along x or y (palette=, axis=, on=)", 2,
     {"colour-able", "wrapper"}, "shows.brand.gradient", _gradient)
_add("fx:busy", "twice the cuts: every lit step followed by itself changed a little (on=, how= pump | twist | flip)", 4,
     {"beam", "haze", "beat-locked", "colour-able", "wrapper"}, "shows.motion.busy",
     lambda ask: _beam(ask.opts.get("on", "beam:fan_scan").partition(":")[2], wrap="busy")(ask))
_add("fx:strobe", "any beam pattern as an on/off chase: every other step goes dark (on=, every=)", 5,
     {"beam", "haze", "beat-locked", "colour-able", "wrapper", "peak"}, "shows.motion.strobe",
     lambda ask: _beam(ask.opts.get("on", "beam:cross_click").partition(":")[2], wrap="strobe")(ask))
_add("fx:rainbow", "any beam pattern in the pictures' own colours with the colour chase running (on=)", 5,
     {"beam", "haze", "beat-locked", "wrapper", "festive", "reserved"}, "shows.motion.rainbow",
     lambda ask: _beam(ask.opts.get("on", "beam:curtain").partition(":")[2], wrap="rainbow")(ask))
_add("fx:riser", "an accelerating strobe for a build: cuts tightening from 0.3 s to 0.1 s, ending dark (on=)", 5,
     {"beam", "haze", "beat-locked", "colour-able", "wrapper", "peak"}, "shows.motion.Grid.riser", _riser)


# -- drawn haze looks, drawn geometry -------------------------------------------------------------------------------

for _name, (_factory, _energy, _motion) in beams.LOOKS.items():
    _add(f"haze:{_name}", f"{_name.replace('_', ' ')} ({_motion.replace('_', ' ')})", _energy,
         {"beam", "haze", "colour-able"}, f"shows.beams.LOOKS[{_name!r}]",
         _frame(_name.replace("_", " "), lambda ask, f=_factory: f(), beams.MOTIONS[_motion], 12.0))

for _name, (_factory, _energy, _motion, _tags) in geometry.LOOKS.items():
    _add(f"geo:{_name}", f"{_name.replace('_', ' ')} ({_motion.replace('_', ' ')})", _energy,
         {"geometry", "colour-able"} | set(_tags), f"shows.geometry.LOOKS[{_name!r}]",
         _frame(_name.replace("_", " "), lambda ask, f=_factory: f(), geometry.MOTIONS[_motion], 12.0))


# -- the reel: pulse-locked Program lists and drawn beam frames -------------------------------------------------------

for _name, (_builder, _energy, _tags, _note) in reel.SEQUENCES.items():
    _add(f"reel:{_name}", _note + " (120 BPM pulse)", _energy, set(_tags) | {"colour-able", "pulse-120", "sting"},
         f"shows.reel.{_name}", _list(_note, lambda ask, b=_builder: _with_colors(b, ask), reel.PHRASE))

for _name, (_factory, _energy, _motion) in reel.LOOKS.items():
    _add(f"reel:{_name}", f"drawn beams: {_name.replace('_', ' ')}", _energy, {"beam", "haze", "colour-able"},
         f"shows.reel.LOOKS[{_name!r}]", _frame(_name.replace("_", " "), lambda ask, f=_factory: f(), _motion, 8.0))

REEL_FRAMES = {  # drawn beams the wall show frames the mark with: name -> (factory, energy, motion, note)
    "single_beam": (reel.single_beam, 1, {11: 60}, "one beam from the corner to the middle of the wall"),
    "corner_beams": (reel.corner_beams, 2, {7: 150}, "beams rising from both bottom corners"),
    "cross_curtain": (reel.cross_curtain, 3, {8: 150}, "an X from the corners behind two curtains of beams"),
    "ring_and_posts": (reel.ring_and_posts, 2, {7: 150, 8: 150}, "a ring between posts: a cone inside a curtain"),
    "rails": (lambda: reel.rails(2), 2, {10: 140}, "sheets above and below: a ceiling and a floor"),
}
for _name, (_factory, _energy, _motion, _note) in REEL_FRAMES.items():
    _add(f"reel:{_name}", "drawn beams: " + _note, _energy, {"beam", "haze", "colour-able"}, f"shows.reel.{_name}",
         _frame(_name.replace("_", " "), lambda ask, f=_factory: f(), _motion, 8.0))


# -- keyframed Program sequences ----------------------------------------------------------------------------------------

for _name, (_builder, _energy, _tags, _note) in choreo.SEQUENCES.items():
    _add(f"seq:{_name}", _note, _energy, set(_tags), f"shows.choreo.{_name}",
         _list(_note, lambda ask, n=_name: choreo.scenes(n), 12.0))


# -- the mark, the wordmark, the party name ---------------------------------------------------------------------------
# Drawn from shows/settings.py: your own logo and party name if you have set them, the placeholder knot and the
# generic name otherwise. (So a preview made on your machine shows YOUR artwork: tools.library gallery renders
# the public one from a clean checkout.)

LOGO_LOOKS = {  # name -> (make(ask), motion, energy, tags, note, sample text)
    "knot": (lambda q: brand.knot(_pair(q.palette)[0] if q.palette != "ice" else "white"), "coin", 2, {"knot"}, "the mark, turning like a coin", None),
    "knot_gradient": (lambda q: brand.knot_gradient(q.palette), "warp", 2, {"knot", "calm"}, "the mark in a gradient, a slow wave through it", None),
    "knot_echo": (lambda q: brand.knot_echo(_pair(q.palette)[0], "white"), "zoom", 4, {"knot"}, "offset print: the mark twice, a little apart, on a zoom pulse", None),
    "knot_badge": (lambda q: brand.knot_badge(q.palette), "coin", 3, {"knot"}, "the mark in a ring, like an enamel pin, turning", None),
    "knot_viewfinder": (lambda q: brand.knot_viewfinder("white", _pair(q.palette)[0]), "zoom", 3, {"knot"}, "the mark in four corner brackets, on a zoom pulse", None),
    "knot_pair": (lambda q: brand.knot_pair(_pair(q.palette)[:2]), "ticker", 3, {"knot"}, "two marks scrolling past like a logo band", None),
    "knot_halo": (lambda q: brand.knot_halo("white", _pair(q.palette)[0]), "zoom", 3, {"knot"}, "the mark radiating short rays, pulsing", None),
    "knot_hexagon": (lambda q: brand.knot_framed(6, "white", _pair(q.palette)[0]), "coin", 3, {"knot"}, "the mark in a hexagon, turning", None),
    "knot_diamond": (lambda q: brand.knot_framed(4, *_pair(q.palette)[:2]), "tumble", 4, {"knot", "peak"}, "the mark in a diamond, tumbling", None),
    "knot_target": (lambda q: brand.knot_target("white", _pair(q.palette)[1::-1]), "zoom", 3, {"knot", "haze"}, "the mark at the end of a tunnel of rings", None),
    "knot_rainbow": (lambda q: brand.knot_rainbow(), "coin_mid", 5, {"knot", "reserved", "festive"}, "the mark in every colour, turning", None),
    "knot_roundel": (lambda q: brand.knot_roundel(q.text, "white", _pair(q.palette)[0]), "zoom", 3, {"knot"}, "the mark with a short word arched over it", "2027"),
    "wordmark": (lambda q: brand.wordmark(_pair(q.palette)[0]), "wave", 2, {"type", "calm"}, "the wordmark, a slow wave through it", None),
    "lockup": (lambda q: brand.lockup("white", _pair(q.palette)[0]), "wave", 2, {"knot", "type"}, "the mark over the wordmark: the full signature", None),
    "year_lockup": (lambda q: brand.year_lockup(q.text, q.palette), "coin_fast", 3, {"knot", "time"}, "the mark over a year, turning", "2027"),
    "party_lockup": (lambda q: brand.party_lockup(), "coin", 2, {"party", "type"}, "the party name in two lines, turning like a coin", None),
    "party_stack": (lambda q: brand.party_stack((_pair(q.palette)[0], "white", _pair(q.palette)[2])), "flip", 3, {"party", "type"}, "the party name stacked, big editorial type, flipping", None),
    "party_ticker": (lambda q: brand.party_ticker(_pair(q.palette)[0]), "ticker", 3, {"party", "type"}, "the party name as a ticker", None),
    "name_ring": (lambda q: brand.name_ring("white", _pair(q.palette)[0]), "coin_slow", 2, {"party", "type"}, "the party name round a ring, like a record label", None),
    "name_crawl": (lambda q: brand.name_crawl(), "wave", 2, {"party", "type"}, "the party name as a title crawl, rippling", None),
    "name_echo": (lambda q: brand.name_echo(q.palette), "flip", 3, {"party", "type"}, "the full party title in three bands of colour", None),
    "initial_badge": (lambda q: brand.initial_badge("white", _pair(q.palette)[0]), "zoom", 3, {"party", "type"}, "the party's initial in a hexagon", None),
    "ring_text": (lambda q: brand.ring_text(q.text, "white", fill=0.9), "coin_slow", 2, {"type"}, "any words bent round a ring", "HELLO 2027"),
}
for _name, (_make, _motion, _energy, _tags, _note, _sample) in LOGO_LOOKS.items():
    _add(f"logo:{_name}", _note, _energy, set(_tags) | {"brand", "colour-able"}, f"shows.brand.{_name}",
         _frame(_note, _make, brand.MOTIONS[_motion], 10.0), sample=_sample)

WALL_SHOW = ("wall_beam", "wall_corners", "wall_outline", "wall_cross", "wall_ring", "wall_arcs")


def _wall(index: int) -> Callable[[Ask], list[Step]]:
    def build(ask: Ask) -> list[Step]:
        step = reel.wall_show()[index]
        return [Step(step.label, recolor(step.points, ask.colors), step.motion or {5: 110}, ask.seconds(step.hold))]
    return build


for _index, _name in enumerate(WALL_SHOW):
    _add(f"logo:{_name}", "the wall show: the mark framed by beams, breathing", 3, {"brand", "knot", "beam", "colour-able"},
         "shows.reel.wall_show", _wall(_index))


# -- safari ----------------------------------------------------------------------------------------------------------

def _tracks(ask: Ask) -> list[Step]:
    return [Step(f"tracks: print {n}", recolor(safari.tracks(n), ask.colors), None, 1.3 if n < 5 else 4.0) for n in range(1, 6)]


def _sun(ask: Ask) -> list[Step]:
    palette = ask.palette if ask.palette in ("sunset", "neon") else "sunset"
    climb = [Step(f"the sun climbs ({int(h * 100)}%)", safari.sun(h, palette), None, 2.4) for h in (-0.45, -0.1, 0.3, 0.7)]
    return climb + [Step("the risen sun shimmers", safari.sun(1.0, palette), safari.MOTIONS["shimmer"], 12.0)]


SAFARI_LOOKS = {  # name -> (make(), motion, energy, tags, note)
    "eyes": (lambda: safari.eyes(safari.ONE_PAIR, ("green",)), "blink", 1, {"calm", "dark", "animal"}, "a pair of eyes that blink"),
    "eyes_many": (lambda: safari.eyes(safari.THREE_PAIRS, ("yellow", "green", "yellow")), "blink", 1, {"calm", "dark", "animal"}, "three pairs of eyes, blinking"),
    "eyes_close": (lambda: safari.eyes(safari.CLOSE_UP, ("yellow",), pupil="red"), "blink", 2, {"dark", "animal"}, "one pair, very close"),
    "flock": (safari.flock, "wingbeat", 2, {"animal", "calm"}, "a flock crossing the wall, wings working"),
    "scattered_birds": (safari.scattered_birds, "cross", 2, {"animal", "calm"}, "scattered birds drifting across"),
    "grass": (safari.grass, "wind", 2, {"calm"}, "wind in the tall grass"),
    "rain": (safari.rain, "fall", 3, {"haze"}, "rain falling"),
    "fireflies": (safari.fireflies, "hover", 1, {"calm", "haze", "dark"}, "fireflies hovering"),
}
for _name, (_make, _motion, _energy, _tags, _note) in SAFARI_LOOKS.items():
    _add(f"safari:{_name}", _note, _energy, set(_tags) | {"safari", "colour-able"}, f"shows.safari.{_name.split('_')[0]}",
         _frame(_note, lambda ask, f=_make: f(), safari.MOTIONS[_motion], 12.0))
_add("safari:tracks", "paw prints appearing one at a time", 2, {"safari", "animal", "dark", "colour-able"}, "shows.safari.tracks", _tracks)
_add("safari:sun", "the sun climbing over the horizon, then shimmering", 2, {"safari", "calm", "dawn"}, "shows.safari.sun", _sun)


# -- cherries ----------------------------------------------------------------------------------------------------------
# Red fruit on green stalks, and the mark they hang from (shows/cherry.py). They keep their own colours. The
# one-frame looks go under the kinds the all-night set fills from (geo, haze) and the short authored arcs under
# the kinds it plays whole as stings (reel, beam), so the night picks them up like any other look.

def _arc_of(make: Callable[[], list[Step]]) -> Callable[[Ask], list[Step]]:
    """An authored run of Steps, stretched to the beats asked for (its steps keep their proportions)."""
    def build(ask: Ask) -> list[Step]:
        steps = make()
        scale = ask.seconds(total := sum(s.hold for s in steps)) / total
        return [Step(s.label, s.points, s.motion, s.hold * scale, s.scenes) for s in steps]
    return build


for _name, (_make, _kind, _energy, _motion, _tags, _note) in cherry.LOOKS.items():
    _add(f"{_kind}:cherry_{_name}", _note, _energy, set(_tags) | cherry.TAGS | ({"geometry"} if _kind == "geo" else set()),
         f"shows.cherry.LOOKS[{_name!r}]",
         lambda ask, n=_name: [cherry.look(n, ask.seconds(12.0))])
for _name, (_make, _kind, _energy, _tags, _note) in cherry.ARCS.items():
    _add(f"{_kind}:cherry_{_name}", _note, _energy, set(_tags) | cherry.TAGS | {"sting"}, f"shows.cherry.{_name}", _arc_of(_make))
for _name, (_make, _energy, _tags) in cherry.SET_PIECES.items():
    if _name in scenes.SCENES:
        continue                             # a night scene too: wrapped with the other scenes below
    _add(f"scene:{_name}", _make.__doc__.strip().split("\n")[0].rstrip("."), _energy, set(_tags) | cherry.TAGS,
         f"shows.cherry.{_make.__name__}", _arc_of(_make))


# -- the countdown's graphics ------------------------------------------------------------------------------------------

def _two_lines(ask: Ask) -> list:
    top, _, bottom = ask.text.partition("|")
    if not bottom:
        words_ = ask.text.split()
        top, bottom = " ".join(words_[:(len(words_) + 1) // 2]), " ".join(words_[(len(words_) + 1) // 2:])
    a, b = (tuple(ask.colors) * 2)[:2] if ask.colors and not isinstance(ask.colors, str) else ("yellow", "white")
    return nye_countdown.two_lines(top, bottom, a, b) if bottom else nye_countdown.words(top, a, 160)


NYE_LOOKS = {  # name -> (make(ask), motion, energy, tags, note, sample)
    "clock_face": (lambda q: nye_countdown.clock_face(), {8: 150}, 2, {"time"}, "a clock at 11:59, turning slowly", None),
    "digit": (lambda q: nye_countdown.digit(q.text, "white", extra=[art.circle(300, segments=20)], extra_color="blue"), {8: 140}, 3, {"time"},
              "a countdown digit in a ring (45 points: on the wall in under half a second)", "10"),
    "two_lines": (_two_lines, {8: 160}, 2, {"type", "time"}, "two centred lines sharing one frame (TOP|BOTTOM), turning", "3 HOURS|TO GO"),
    "peony": (lambda q: nye_countdown.burst(("red", "yellow", "cyan"), ring="white"), {7: 170, 8: 170}, 5, {"festive", "reserved", "firework"},
              "a firework peony on a zoom pulse", None),
    "giant_burst": (lambda q: nye_countdown.burst(("white", "red", "yellow", "cyan"), rays=24, inner=40, outer=290), {7: 220, 8: 220}, 5,
                    {"festive", "reserved", "firework", "peak"}, "the finale burst, fast zoom", None),
    "willow": (lambda q: nye_countdown.willow(), {10: 140}, 4, {"festive", "reserved", "firework"}, "a willow burst: sparks bent down by gravity, falling", None),
    "lightning": (lambda q: nye_countdown.lightning(), {5: 30}, 5, {"peak"}, "a forked lightning bolt punching out of a point", None),
    "year_rainbow": (lambda q: nye_countdown.year_rainbow(q.text), {7: 170, 8: 220, 11: 150}, 5, {"festive", "reserved", "type", "time"},
                     "the year, a colour a digit, on a chaos spin", "2027"),
    "happy_new_year": (lambda q: nye_countdown.happy_new_year(), {11: 110}, 4, {"festive", "reserved", "type"}, "HAPPY NEW YEAR, a colour a word, rippling", None),
}
for _name, (_make, _motion, _energy, _tags, _note, _sample) in NYE_LOOKS.items():
    _add(f"nye:{_name}", _note, _energy, set(_tags) | {"colour-able"},
         f"shows.nye_countdown.{'burst' if _name in ('peony', 'giant_burst') else _name}",
         _frame(_note, _make, _motion, 10.0), sample=_sample)


# -- scenes: authored pieces with their own arc -------------------------------------------------------------------------

def _scene_note(name: str, definition) -> str:
    doc = (getattr(definition.build, "__doc__", None) or "").strip().split("\n")[0].rstrip(".")
    return doc or f"{name.replace('_', ' ')}: a {definition.kind} scene"


for _name, _def in scenes.SCENES.items():
    _add(f"scene:{_name}", _scene_note(_name, _def), _def.energy,
         set(_def.tags) | {_def.kind} | ({"reserved"} if _def.after_midnight else set()), f"shows.scenes.SCENES[{_name!r}]",
         lambda ask, d=_def: d.build(ask.palette))
_add("scene:logo_sting", "the phase change: a dark beat, the mark traces in, then turns in the phase's colours", 3,
     {"brand", "knot"}, "shows.brand.logo_sting", lambda ask: brand.logo_sting(ask.palette))


# -- curated single Program graphics --------------------------------------------------------------------------------------

for _id, _e in json.loads(PROGRAM_FILE.read_text())["looks"].items():
    _add(_id, _e["note"], _e["energy"], set(_e["tags"]), "shows/program_picks.json",
         _list(_e["note"], lambda ask, e=_e: [Scene(e["group"], e["picture"], 25, e.get("channels", {}))], 20.0))


# --- lookups -------------------------------------------------------------------------------------------------------

def get(id_: str) -> Entry:
    try:
        return LIBRARY[id_]
    except KeyError:
        near = [i for i in LIBRARY if i.partition(":")[2] == id_.rpartition(":")[2] or i.startswith(id_)]
        raise KeyError(f"no library look {id_!r}" + (f" (did you mean {', '.join(near[:6])}?)" if near else "")) from None


def find(kind=None, tags=(), any_of=(), exclude=(), energy=None) -> list[Entry]:
    """Entries of a kind (one, or several), carrying ALL of `tags`, at least one of `any_of`, none of `exclude`,
    with an energy (a number, or a (low, high) range). In registry order."""
    kinds = {kind} if isinstance(kind, str) else set(kind or ())
    lo, hi = (energy, energy) if isinstance(energy, int) else energy or (1, 5)
    tags, any_of, exclude = set(tags), set(any_of), set(exclude)
    return [e for e in LIBRARY.values()
            if (not kinds or e.kind in kinds) and lo <= e.energy <= hi and tags <= e.tags
            and (not any_of or any_of & e.tags) and not exclude & e.tags]


def pick(seed=None, *, avoid=(), near: float | None = None, **query) -> Entry:
    """One entry matching `query` (as `find`), chosen by a seed (or a random.Random of yours): the same seed
    picks the same look. avoid: ids not to repeat while there are others. near: prefer this energy."""
    pool = find(**query)
    if not pool:
        raise LookupError(f"no library look matches {query}")
    fresh = [e for e in pool if e.id not in set(avoid)] or pool
    rng = seed if isinstance(seed, random.Random) else random.Random(seed)
    weights = [1 / (0.5 + abs(e.energy - near)) ** 2 for e in fresh] if near is not None else None
    return rng.choices(fresh, weights)[0]


def ids(shared_only: bool = False) -> list[str]:
    """Every look's id. shared_only: leave out the pictures a song show drew (shows/tracks/*): those come and go
    with their song's file, so the snapshot of ids that shows rely on (tests/library_ids.txt) holds only the rest."""
    if not shared_only:
        return list(LIBRARY)
    from_song = {f"icon:{n}" for n, i in icons.ICONS.items() if getattr(i.draw, "__module__", "").startswith("shows.tracks.")}
    return [i for i in LIBRARY if i not in from_song]


def counts() -> dict[str, int]:
    return {kind: sum(1 for e in LIBRARY.values() if e.kind == kind) for kind in KINDS}
