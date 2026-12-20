"""Dior · Pop Smoke. A midnight runway through a succession of shop windows.

The first clean kick is 13.52 s into the 216.387 s edition. Bass attacks at
40.56, 79.44, 108.17, 147.04 and 175.77 fit 142 BPM from sample zero.
Mid-band spectra of bars 16–38 recur 48 bars later, including the short
vowel attacks a beat into the bar. The last 24 bars are largely instrumental.

  0–7    Ice-blue runway drawn in haze, rails crossing into spotlights.
  8–23   Flashbulbs reveal an empty display plinth. Violet dance calls.
 24–39   Gold window, first a bag, then a jewel. A storm hits the glass.
 40–63   Red back room. Money, a phone call answered by a clock, film,
         and a house leading back to the runway.
 64–86   White type reverses to coloured ink. The display gains facets.
 87–103  The shop becomes a club, then a storm wipes the window clean.
104–119  One spectral flash. The entire window glitters, models take turns.
120–127  Back to the empty plinth, then artist and title.

Futural labels and Roman Duplex initials sit between raised awning edges.
"""
from __future__ import annotations

import copy
import hashlib
from pathlib import Path

from lightelf import art, show

from .. import icons, motion as m
from ..lyrics import parse_lyrics

TITLE, ARTIST = "Dior", "Pop Smoke"
AUDIO, DURATION = "music/dior.mp3", 216.387
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music/dior-lyrics.txt"
BPM, BAR0, BAR = 142, 0.0, 240 / 142
PEAK = 104
DROPS = (8, 24, 47, 64, 87, PEAK)
SECTIONS = ((0, "Runway"), (8, "Flashbulbs"), (16, "Violet"),
            (24, "Window"), (40, "Back room"), (47, "Phone booth"),
            (60, "Doorway"), (64, "Reversal"), (72, "Facets"),
            (80, "After hours"), (87, "Club"), (100, "Storm"),
            (104, "Spectrum"), (120, "Closing"), (125, "Credits"))
BUILTINS = {92: "prog:animation_b:8", 100: "prog:animation_a:15",
            112: "prog:animation_b:3"}


def bar(n, beat=0):
    return BAR0 + (n + beat / 4) * BAR


def where(seconds):
    n = int(seconds / BAR + 1e-6)
    return f"{next((s for b, s in reversed(SECTIONS) if b <= n), 'Runway')} | bar {n}"


def lyrics_source():
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


# Bar, beat, parsed line, first token, exclusive stop.
CAPTIONS = (
    (9, 1, 4, 0, 1), (14, 0, 7, 0, 2),
    (16, 1, 8, -1, None), (17, 1, 9, -1, None),
    (18, 1, 10, -1, None), (19, 1, 11, -1, None),
    (22, .25, 14, 2, 5), (25, 1, 17, 0, 2),
    (27, 1, 18, -1, None), (30, 1, 20, -2, None),
    (35, 1, 24, -1, None), (38, 1, 26, -1, None),
    (41, 2, 29, -1, None), (42, 2, 30, -3, None),
    (52, 0, 39, -1, None), (53, 0, 40, -2, None),
    (57, .25, 44, 3, 4),
    (65, 1.12, 52, -1, None), (66, 1, 53, -1, None),
    (67, 1, 54, -1, None), (70, .25, 57, 2, 5),
    (75, 1, 61, -1, None), (78, 1, 63, -2, None),
    (83, 1, 67, -1, None), (85, 3, 69, 2, 3),
)


def selected(lyrics=None):
    groups, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics)
    lines = [line.text for _, group in groups for line in group]
    if hashlib.sha256("\n".join(lines).encode()).hexdigest() != (
            "ae2103d117645daebefd29d594d3fc91e5bd889c708f8af219d8447e8e98a3da"):
        return {}
    return {n: " ".join(lines[i].split()[a:b]).strip(".,!?").upper()
            for n, _, i, a, b in CAPTIONS}


def slot_report(lyrics=None, words=False):
    return f"{len(selected(lyrics))}/{len(CAPTIONS)} private captions enabled"


def _window(k):
    # The plinth acquires a handle, then a gem clasp and cut-glass highlights.
    paths = [(0, [(-96, -88), (-76, -72), (76, -72), (96, -88), (-96, -88)])]
    if k:
        paths += [(0, [(-63, -71), (-52, 31), (52, 31), (63, -71), (-63, -71)]),
                  (1, [(-28, 31), (-26, 64), (-16, 78), (16, 78), (26, 64), (28, 31)])]
    if k >= 2:
        paths += [(1, [(-52, 31), (0, -13), (52, 31)]),
                  (1, [(0, -3), (12, -15), (0, -27), (-12, -15), (0, -3)])]
    if k >= 3:
        paths += [(0, [(s * 96, -64), (s * 96, 94), (s * 40, 94)]) for s in (-1, 1)]
    if k >= 4:
        paths += [(1, [(s * 60, 70), (s * 72, 74), (s * 76, 88), (s * 80, 74),
                       (s * 91, 70), (s * 80, 66), (s * 76, 52), (s * 72, 66), (s * 60, 70)])
                  for s in (-1, 1)]
    return paths


icons.add({"couture_window": icons.Icon(_window, 5, {11: 101}, "a handbag on a shop plinth")},
          {"couture_window": (5, {"fashion", "bag"})})


def palette(n):
    if n < 8 or 64 <= n < 72 or 100 <= n < 104 or n >= 120:
        return "cyan", m.CYAN
    if n < 24 or 80 <= n < 100:
        return "purple", m.VIOLET
    if 40 <= n < 64:
        return "red", m.RED
    return "yellow", m.GOLD


def caption(n, word):
    color = palette(n)[0]
    style = (27, 35, 75, 83).index(n) if n in (27, 35, 75, 83) else (n + n // 48) % 4
    font = "Roman Duplex" if style in (1, 2) and len(word) <= 5 else "Futural"
    ink = {"yellow": "gold", "purple": "violet"}.get(color, color)
    pts = m.lettering(word, font, ink if style % 2 else "white", 154 + 12 * style,
                      width=310, budget=95)
    trim = "white" if style % 2 else color
    if style < 2:
        return pts + m.sheets((-188 - style * 42, 188 + style * 42), trim)
    return pts + art.to_points([[(s * 215, t * 160), (s * 300, t * 211),
                                 (s * (45 if style == 3 else 215), t * 266)]
                                for s in (-1, 1) for t in (-1, 1)], m.C[trim], steps=2)


PICTURES = {
    12: "eyes", 20: "hands",
    28: "handbag", 29: "storm_cloud", 31: "speaker",
    36: "handbag", 37: "rain_pool",
    40: "footsteps", 44: "smartphone", 45: "cash",
    48: "smoke_plume", 50: "padlock", 51: "smartphone",
    54: "wristwatch", 56: "exposure_camera", 58: "theatre_marquee",
    62: "house", 69: "hands",
    71: "dancer", 76: "handbag", 77: "storm_cloud",
    81: "gem", 84: "handbag",
    89: "mirror_ball", 95: "crowd", 98: "decks",
    107: "voguer", 110: "gem", 115: "ballerina", 118: "sparkles", 122: "footsteps",
}
LOGOS = {11: "viewfinder", 33: "diamond", 55: "hexagon", 73: "pair",
         91: "halo", 109: "target", 123: "roundel"}
HAZE = (m.rails, m.sweep, m.twin, m.curtain, m.fan_scan, m.lattice, m.weave, m.scissor)
CUTS = (m.ladder, m.orbit, m.star_chase, m.cross_click, m.tunnel, m.iris,
        m.gate_rush, m.bloom, m.pinwheel, m.star_strobe)


def program(n, beat=0, hit=False):
    a, b = palette(n)[1], m.WHITE
    k = (n + beat) % 6
    if hit:
        steps = m.burst(m.RAINBOW if n == PEAK else (a, b), k)[:7]
        label = "Flashbulbs"
    else:
        pattern = HAZE[n] if n < 8 else CUTS[(n + beat * 3) % len(CUTS)]
        steps = (m.busy(pattern(a, b, k), ("flip", "pump", "twist")[k % 3]) * 3)[:8]
        if n >= 8:
            steps[1] = m.spec(m.DIAMOND, color=b, rotate=242, zoom=200)
            steps[3] = m.OFF
            steps[5] = m.spec(m.RAILS, color=a, rotate=211, vmove=202)
            steps[7] = m.spec(m.SHARDS, color=b, rotate=220, zoom=183)
        label = f"Runway · {pattern.__name__}"
    scenes = m.Grid(BPM).fit(steps, 2)
    cue = show.program(bar(n, beat), label, scenes)
    cue.scenes = scenes
    return cue


def fixed(lyrics):
    from ..library import get

    words = selected(lyrics)
    cues = []
    for n, k in zip((*DROPS, 120), (0, 1, 2, 3, 3, 4, 0), strict=True):
        if n in DROPS:
            cues.extend([show.blackout(bar(n) - 1.14), program(n, hit=True)])
        pts = icons.icon("couture_window", k, (palette(n)[0], "white"), 231 + k * 19)
        cues.append(show.frame(bar(n) + .90, f"Display {k}", pts, {11: 125}))
    for n, beat, line, _, _ in CAPTIONS:
        word = words.get(n)
        pts = caption(n, word) if word else icons.icon("gem", n % 3, (palette(n)[0], "white"), 260)
        cue = show.frame(bar(n, beat), f"Label {line + 1:02d}", pts, {11: 64})
        cue.line_index, cue.text = line, word
        cues.append(cue)
    for n, name in PICTURES.items():
        tint = palette(n)[0]
        colors = (tint, "white") if n < 64 else ("white", tint)
        pts = icons.icon(name, n % icons.ICONS[name].steps, colors, size=212, mirror=n >= 64)
        pts += m.rays_round(6 + n % 5, colors[1], inner=258, outer=328)
        cues.append(show.frame(bar(n, 1), f"Detail · {name}", m.hard_fit(pts, 112), {11: 159, 8: 164}))
    for n, style in LOGOS.items():
        cue = get(f"logo:knot_{style}").cues(bar(n, 1), colors=(palette(n)[0], "white"))[0]
        cue.cnf[5], cue.cnf[11] = 0, 150
        cues.append(cue)
    for n, look in BUILTINS.items():
        cues.extend(get(look).cues(bar(n), hold=2 * BAR))
    for n, text in ((125, ARTIST), (126.5, TITLE)):
        cues.append(show.frame(bar(n), "Credits", m.lettering(text.upper(), "Futural", "white", 184), {11: 42}))
    cues.append(show.blackout(DURATION - .12))
    return sorted(cues, key=lambda c: c.at)


def _fits(*cues):
    try:
        built = show.build(show.chain([copy.copy(c) for c in cues]))
    except show.ShowError:
        return False
    return all(c.slack is None or c.slack >= .105 for c in built)


def cues(lyrics=None):
    placed = [program(0)]
    for cue in fixed(lyrics):
        last = placed[-1]
        if last.kind != show.BLACKOUT and last.label != "Flashbulbs":
            first = last.at + (2 * BAR if last.id in BUILTINS.values() else 1 if last.kind == show.FRAME else .75)
            for i in range(round(first / BAR * 4), 125 * 4):
                n, beat = divmod(i, 4)
                at = bar(n, beat)
                if at > cue.at - .65:
                    break
                if at >= first - .001 and at >= placed[-1].at + .75:
                    fill = program(n, beat)
                    if _fits(placed[-1], fill, cue):
                        placed.append(fill)
        placed.append(cue)
    return show.build(show.chain(placed))
