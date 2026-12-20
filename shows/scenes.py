"""The night's scene library: every authored multi-step piece, in one registry.

A scene is a short run of Steps (drawn frames, Program sequences, dark beats) with its own small arc. The night
(shows/night.py) is built from scenes, with single looks only as interludes between them (docs/show-craft.md A1).

Kinds: beam (haze aerials), geometry, knot (the A-Knot), type (the party name), safari, fire (after midnight),
and sign (wayfinding, shows/signage.py: no phase lists that kind, so the night only plays it at its own times).
`after_midnight` scenes are held back until the countdown is over; `only` limits a scene to named phases.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import partial
from itertools import cycle
from typing import Callable

from shows import ambience, ambience_haze, ambience_knots, ambience_titles, beams, brand, cherry, geometry, safari, signage
from shows.brand import Step, dark, seq


@dataclass
class SceneDef:
    name: str
    build: Callable[[str], list[Step]]      # palette name -> steps
    energy: int                             # 1 (still, sparse) .. 5 (peak)
    kind: str
    tags: set = field(default_factory=set)
    after_midnight: bool = False
    only: tuple = ()                        # phase names; empty = any phase whose energy range fits
    without_haze: Callable[[str], list[Step]] | None = None

    def for_room(self, palette: str, *, haze: bool) -> list[Step]:
        """Use a wall variation when this scene has an optional aerial passage."""
        build = self.without_haze if not haze and self.without_haze is not None else self.build
        return build(palette)


def fireworks_show(palette="neon"):
    from shows import nye_countdown as n
    return [dark(1.5), seq("volley_gold", 8),
            Step("Peony burst, zoom pulse", n.burst(("red", "yellow", "cyan"), ring="white"), {7: 170, 8: 170}, 8),
            seq("volley_cool", 8), Step("Willow burst", n.willow(), {10: 140}, 8), seq("firework", 7), seq("crackle", 7)]


def year_one(palette="neon"):
    """2027, three ways: gold, with the mark, and the rainbow wave."""
    from shows import nye_countdown as n
    return [dark(1.5), Step("2027 in gold, coin", n.words("2027", "yellow", 250, font="Roman Duplex"), {8: 185}, 9),
            Step("The mark under 2027", brand.knot_roundel("2027", "white", "yellow"), {7: 170, 8: 170}, 10),
            Step("Rainbow 2027, chaos spin", n.year_rainbow("2027"), {7: 170, 8: 220, 11: 150}, 10)]


def last_orders(palette="ice"):
    """Before midnight only: the old year, turning."""
    from shows import nye_countdown as n
    return [Step("2026, slow coin", brand.gradient(n.words("2026", "white", 230), palette), {8: 140}, 12),
            Step("The mark under 2026", brand.knot_roundel("2026", "white", brand.PALETTES[palette][0]), None, 8),
            seq("tick_tock", 10)]


def _ambience_rotation():
    """Spread each pack across compatible phases so no one stretch gets every variation."""
    return {
        1: cycle((("sunrise",),)),
        2: cycle((("build",), ("build", "deep_night"), ("build", "sunrise"), ("deep_night", "sunrise"))),
        3: cycle((("build",), ("build", "peak"), ("peak", "new_year"),
                  ("new_year", "deep_night"), ("build", "deep_night"))),
    }


def _build() -> dict[str, SceneDef]:
    out: dict[str, SceneDef] = {}

    def add(name, build, energy, kind, tags=(), **kw):
        out[name] = SceneDef(name, build, energy, kind, set(tags), **kw)

    for name, (factory, energy, tags) in beams.SET_PIECES.items():
        add(name, (lambda palette, f=factory: f()), energy, "beam", tags)
    for name, (factory, energy, tags) in geometry.SET_PIECES.items():
        add(name, factory, energy, "geometry", tags)
    for name, (factory, energy, tags) in brand.SET_PIECES.items():
        if name == "logo_sting":
            continue                         # the phase-change transition, not a scene
        kind = "type" if tags & {"type", "party"} and "knot" not in tags else "knot"
        add(name, factory, energy, kind, tags, after_midnight="reserved" in tags)
    for name, (factory, energy, kind, tags) in ambience.SET_PIECES.items():
        add(name, factory, energy, kind, tags | {"ambience"}, without_haze=partial(factory, haze=False))
    for pack in (ambience_titles, ambience_knots, ambience_haze):
        rotation = _ambience_rotation()
        for name, (factory, energy, kind, tags) in pack.SET_PIECES.items():
            phases = tuple(phase for phase in next(rotation[energy]) if kind != "type" or phase != "deep_night")
            add(name, factory, energy, kind, tags | {"ambience"},
                only=phases, without_haze=partial(factory, haze=False))
    for name, (factory, energy, tags) in safari.SET_PIECES.items():
        only = ("sunrise",) if tags & {"dawn", "dusk"} else ()
        add(name, (lambda palette, f=factory: f()), energy, "safari", tags, only=only)
    # the cherry pair tying itself into the A-Knot, once or twice during the build (the night shares plays
    # evenly among the scenes that fit, so any wider and it would come round every half hour). The orchard and the
    # bomb stay library-only (scene:cherry_orchard, scene:cherry_bomb); their looks reach the night as fill and stings.
    factory, energy, tags = cherry.SET_PIECES["cherry_knot"]
    add("cherry_knot", (lambda palette: factory()), energy, "knot", tags | {"cherry", "festive"}, only=("build",))
    for name, (_, energy, family) in signage.SCENES.items():
        add(name, (lambda palette, n=name: signage.build(n, palette)), energy, "sign", {"signage", family})
    add("fireworks_show", fireworks_show, 5, "fire", {"festive"}, after_midnight=True)
    add("year_one", year_one, 4, "type", {"festive", "brand"}, after_midnight=True)
    add("last_orders", last_orders, 2, "type", {"time", "brand"}, only=("build",))
    return out


SCENES = _build()


def all_steps() -> list[tuple[str, Step]]:
    """Every step of every scene (ice palette), for validation and previews."""
    return [(name, step) for name, s in SCENES.items() for step in s.build("ice")]
