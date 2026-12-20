"""Quiet reprises for the night. Each aerial replaces one whole wall cue.

The tide parts for the title. A disc becomes a seal. Two prints drift into
register. Pleats open to reveal the lettering. A flower unfolds around the
mark. Finally a loose thread ties itself into the knot after a dark beat.
"""

from __future__ import annotations

import math

from lightelf import art
from shows import beams, brand, geometry, settings
from shows.brand import MOTIONS, PALETTES, Step, dark
from shows.nye_countdown import fine_words, pts, split_name, words


def _title():
    return settings.PARTY_NAME


def _backdrop(letters, *shapes):
    """Spend spare points on scenery so splicing frames never thins letter strokes."""
    scenery = art.combine(*shapes, budget=art.DRAW_POINT_BUDGET - len(letters))
    return art.combine(scenery, letters)


def _card(a, b):
    # The marquee has a 1.5 s blackout to transmit this card.
    top, bottom = split_name(_title())
    if not bottom:
        return words(top, a, 145, budget=128)
    return art.combine(fine_words(top, a, 124, "Futural", 68, y=95),
                       fine_words(bottom, b, 124, "Futural", 60, y=-115))


def _look(label, points, motion, hold):
    return Step(label, points, MOTIONS[motion], hold)


def title_tide(palette="ice", *, haze: bool = True):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    banks = geometry.waves(2, (a, b), cycles=1, amp=35)
    return [
        _look("Tide rolling in", geometry.waves(colors=(b, a, b), cycles=1), "ticker", 10),
        (_look("Aerial swell", beams.wave_sheet(a, cycles=1), "rise", 9) if haze else
         _look("Tide splits", banks, "wave", 9)),
        _look("Party title between waves", _backdrop(words(_title(), "white", 110), banks), "wave", 11),
        _look("Title fills the space", _card(a, b), "wave", 10),
    ]


def knot_orbit(palette="ice", *, haze: bool = True):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [
        _look("Record unwinds", geometry.spiral(palette=palette), "coin_slow", 9),
        (brand.seq("cone_breath", 10) if haze else
         _look("Orbits cross", geometry.atom((a, b, a)), "zoom", 10)),
        _look("A-Knot at the centre", brand.knot_target("white", (b, a)), "coin_slow", 11),
        _look("Party seal", brand.knot_roundel(_title(), a, "white"), "wave", 10),
    ]


def knot_registration(palette="ice", *, haze: bool = True):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    stagger = art.combine(art.shift(brand.knot(a, 345, budget=74), dx=-105, dy=100),
                          art.shift(brand.knot(b, 345, budget=74), dx=105, dy=-100))
    return [
        _look("Twin prints", brand.knot_pair((a, b)), "ticker", 9),
        _look("Prints cross diagonally", stagger, "coin_slow", 8),
        _look("Almost aligned", brand.knot_echo(b, a), "wave", 7),
        _look("One A-Knot", brand.knot_gradient(palette, axis=0), "coin_slow", 12),
    ]


def title_pleats(palette="ice", *, haze: bool = True):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    folds = [[[x, side * (195 if i % 2 else 290)] for i, x in enumerate(range(-300, 301, 75))]
             for side in (-1, 1)]
    border = pts(folds, b)
    return [
        _look("Curtain", geometry.moire((a, b)), "wave", 9),
        (_look("Aerial corridor", beams.portal((b, a, b)), "coin_slow", 8) if haze else
         _look("Folded diamonds", geometry.nested(colors=(b, a)), "coin_slow", 8)),
        _look("Pleats part", art.combine(border, words(_title(), a, 115)), "wave", 9),
        _look("Pleats close around the mark", art.combine(border, brand.knot(a, 335)), "flip", 9),
    ]


def knot_bloom(palette="ice", *, haze: bool = True):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]

    def blossom(depth, color):
        def radius(t):
            return 325 - depth * (1 + math.cos(8 * t))

        edge = geometry.curve(lambda t: radius(t) * math.cos(t), lambda t: radius(t) * math.sin(t), 64)
        return art.combine(brand.knot(color, 280, budget=90), pts([edge], b))

    return [
        _look("Bud", blossom(10, a), "wave", 10),
        _look("Eight petals unfold", blossom(60, "white"), "coin_slow", 11),
        _look("Light between the petals", brand.knot_halo(a, b, rays=8), "wave", 9),
        _look("Petals drift away", geometry.rose(4, palette=palette), "wave", 10),
    ]


def title_thread(palette="ice", *, haze: bool = True):
    a, b = PALETTES[palette][0], PALETTES[palette][-1]
    return [
        _look("Loose thread", geometry.infinity(color=b), "wave", 9),
        _look("Thread loops over itself", geometry.torus_knot(2, 3, palette=palette), "coin_slow", 8),
        dark(1.5),
        _look("Thread ties into the A-Knot", brand.knot_gradient(palette), "wave", 8),
        _look("Party title", _card("white", a), "wave", 11),
    ]


SET_PIECES = {
    "title_tide": (title_tide, 1, "type", {"brand", "type", "party", "calm"}),
    "knot_orbit": (knot_orbit, 2, "knot", {"brand", "knot", "party"}),
    "knot_registration": (knot_registration, 3, "knot", {"brand", "knot"}),
    "title_pleats": (title_pleats, 3, "type", {"brand", "type", "party"}),
    "knot_bloom": (knot_bloom, 1, "knot", {"brand", "knot", "calm"}),
    "title_thread": (title_thread, 2, "type", {"brand", "type", "party"}),
}
