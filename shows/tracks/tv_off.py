"""tv off • Kendrick Lamar. Pirate broadcast in two transmissions.

The 220.69 s master has kicks peaking ~20 ms past the 2.06 s, 100 BPM
grid. The new bass attack at 124.95 s and its copy 57.03 s later give
101 BPM over 24 bars. Bar 50 absorbs the extra space in the changeover.
Vocal anchors use centre-spectrum vowel attacks and repetitions. The
two sustained calls and repeated refrains are clearer than the verse.

 0–10  Cold phosphor. A car comes into focus. The black glass lights up
       with station captions and then runs out of signal.
11–27  Violet transmission. A front door and cash give way to a
       second set of captions, then the title.
28–35  The antenna scans the room, eight bars of intersecting sheets.
36–45  Red interference. A lunar cutaway precedes the last cold refrain.
46–50  Retune. Lightning in the set, a shrinking raster and darkness.
51–58  Gold flash, then a name traced inside a crown of rays.
       Switch between the face of the television and its caption.
59–74  Gold to red. A crown, flag and lock, fish, a footrace, then the
       picture tube collapses again.
75–82  One prismatic blast. Reverse polarity on the name and captions.
83–90  Ghost channel, station ID, artist, title and power cut.

Thin Futural station lettering alternates with heavier Roman channel IDs.
"""
from __future__ import annotations

import copy
import hashlib
from pathlib import Path

from lightelf import art, show

from .. import icons, motion as m
from ..lyrics import parse_lyrics

TITLE = "tv off"
ARTIST = "Kendrick Lamar"
AUDIO = "music/tv-off.mp3"
DURATION = 220.69
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music/tv-off-lyrics.txt"
BPM, BAR0, BAR = 100, 2.06, 2.4
SWITCH, PEAK, CREDITS = 51, 75, 88
SECOND = 124.95
SECTIONS = ((0, "Tuning"), (3, "Cold signal"), (11, "Transmission"),
            (19, "Second signal"), (28, "Antenna"), (36, "Interference"),
            (43, "Last signal"), (46, "Retune"), (51, "Gold broadcast"),
            (59, "Royal channel"), (67, "Footrace"), (75, "Prism"),
            (83, "Ghost channel"), (88, "Credits"))
BUILTINS = {46: "prog:animation_a:15", 63: "prog:animation_a:21"}
DROPS = (3, 19, 43, SWITCH, PEAK)


def bar(n, beat=0):
    pos = n + beat / 4
    if pos >= SWITCH:
        return SECOND + (pos - SWITCH) * 240 / 101
    if pos > 50:
        return bar(50) + (pos - 50) * (SECOND - bar(50))
    return BAR0 + pos * BAR


def where(seconds):
    n = max(i for i in range(92) if i == 0 or bar(i) <= seconds)
    return f"{next(s for b, s in reversed(SECTIONS) if b <= n)} | bar {n}"


def lyrics_source():
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


# (bar, seconds into bar, private line, first token, exclusive stop).
# Keep the entire page fingerprinted so edits never shift a selection.
CAPTIONS = (
    (3, 1.86, 2, -2, None), (4, 2.04, 3, -1, None),
    (6, 2.04, 5, -1, None), (8, 2.02, 7, -2, None),
    (12, 2.00, 11, -1, None), (17, 2.12, 16, -2, -1),
    (19, 1.86, 18, -2, None), (21, 2.04, 20, -1, None),
    (23, 2.02, 22, -2, None), (27, 1.15, 26, -2, None),
    (43, 1.86, 42, -2, None), (41, 1.34, 40, -1, None),
    (51, 1.41, 50, 0, 1), (53, 2.03, 51, -2, None),
    (55, .59, 53, 3, 5), (57, 1.78, 55, 7, 9),
    (59, .39, 57, 3, 4), (62, 1.37, 60, 0, 1),
    (75, 1.41, 73, 0, 1), (79, 1.78, 76, 7, 9),
    (81, .59, 78, 3, 5), (83, .11, 80, 2, 3),
)


def _words(lyrics):
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics)
    lines = [line.text for _, group in sections for line in group]
    if hashlib.sha256("\n".join(lines).encode()).hexdigest() != (
            "52c2cae2b156c9b96854de6b7bc85844f919bafc2c505096113937a3342d52d9"):
        return {}
    return {n: " ".join(lines[i].split()[a:b]).strip(".,!?").upper()
            for n, _, i, a, b in CAPTIONS}


def slot_report(lyrics=None, words=False):
    return f"{len(_words(lyrics))}/{len(CAPTIONS)} private captions enabled"


def _raster(k):
    h = (71, 40, 12, 2)[k % 4]
    outline = [(-98, -h), (98, -h), (98, h), (-98, h), (-98, -h)]
    scan = [(1, [(-86, y * h), (86, y * h)]) for y in (-.6, 0, .6)]
    return [(0, outline), *scan] if h > 2 else [(1, [(-60, 0), (60, 0)])]


icons.add({"raster_collapse": icons.Icon(_raster, 4, {11: 120}, "a scan shrinking to a horizontal line")},
          {"raster_collapse": (4, {"screen", "lines"})})


def _colors(n):
    if n < 11 or 19 <= n < 36:
        return ("cyan", "white"), (m.CYAN, m.WHITE)
    if n < 19 or 46 <= n < 51 or n >= 83:
        return ("purple", "white"), (m.VIOLET, m.WHITE)
    if 51 <= n < 67 or 75 <= n < 83:
        return ("yellow", "white"), (m.GOLD, m.WHITE)
    return ("red", "white"), (m.RED, m.WHITE)


def _caption(n, text, style):
    # Broken corners leave a clear central band, even during the trace.
    main, other = _colors(n)[0]
    if n in (51, 75):
        rays = [[[x, s * 127], [x * 1.35, s * (306 - abs(x) * .25)]]
                for s in (-1, 1) for x in range(-240, 241, 80)]
        rim = art.to_points(rays, m.C["white" if n == 51 else "yellow"], steps=2)
        return m.lettering(text, "Futural", "gold" if n == 51 else "white",
                           162, width=310, budget=93) + rim
    font = "Roman Duplex" if n in (8, 23, 57, 79) else "Futural"
    tint = {"yellow": "gold", "purple": "violet"}.get(main, main)
    ink = m.lettering(text, font, tint if style % 2 or n in (19, 43) else "white",
                      128 + 25 * (style % 3), width=299, budget=88)
    accent = m.C[other if style % 2 else main]
    if n in (3, 8, 27, 43, 57, 81):
        return ink + m.sheets((-214, 214), other if style % 2 else main)
    corners = [[(sx * 304, sy * 110), (sx * 304, sy * 198), (sx * (172 + 42 * (style % 3)), sy * 198)]
               for sx in (-1, 1) for sy in (-1, 1)]
    if n in (21, 79):
        return ink + art.to_points(
            [[(x, y), (x, y * 1.38)] for x in (-220, -110, 0, 110, 220) for y in (-176, 176)],
            accent, steps=2)
    return ink + art.to_points(corners, accent, steps=2)


def _picture(n, phase, name):
    colors = _colors(n)[0]
    points = icons.icon(name, phase % icons.ICONS[name].steps, colors, size=232)
    points += m.rays_round(6 + 2 * (n % 3), colors[1], inner=251, outer=325)
    return m.hard_fit(points, 126)


PICTURES = (
    (1, 1.85, "car_front"), (5, 1.85, "people"), (10, 1.71, "note"),
    (13, 1.42, "door"), (16, .66, "cash"), (20, 1.80, "people"),
    (25, 1.39, "eyes"), (26, 1.75, "note"), (37, 1.68, "cash"),
    (40, 1.67, "eyes"), (42, .76, "moon"), (44, 1.96, "people"),
    (48, .10, "television"), (54, 1.02, "speedometer"),
    (56, .61, "television"), (58, .67, "television"),
    (60, .91, "crown"), (61, 1.19, "flag"), (66, .84, "cash"),
    (70, 1.25, "runner"), (72, 1.19, "eyes"), (78, .92, "race_car"),
    (80, 1.18, "television"), (82, .65, "television"),
    (84, 1.24, "ghost"), (86, 1.84, "laugh"),
)
LOGOS = {9: "viewfinder", 14: "target", 38: "pair", 65: "hexagon", 87: "halo"}
HAZE = (m.curtain, m.scissor, m.fan_scan, m.twin, m.weave, m.sweep, m.rails, m.lattice)
SIGNAL = (m.cross_click, m.star_chase, m.gate_rush, m.star_strobe, m.tunnel,
          m.bloom, m.pinwheel, m.iris, m.ladder, m.orbit)


def _program(at, n, beat=0, flash=False):
    a, b = _colors(n)[1]
    k = (n * 4 + beat) % 6
    if flash:
        steps = m.burst(m.RAINBOW if n == PEAK else (a, b), k)[:7]
        label = f"Signal burst {n}"
    else:
        haze = 28 <= n < 36
        pattern = HAZE[(n - 28 + beat) % 8] if haze else SIGNAL[(n + 3 * beat) % len(SIGNAL)]
        steps = m.busy(pattern(a, b, k), ("flip", "twist", "pump")[k % 3])
        steps = (steps * 8)[:8]
        if not haze:
            steps[1] = m.spec(m.RAILS, color=b, rotate=216, zoom=222)
            steps[3] = m.OFF
            steps[5] = m.spec(m.FAN5, color=b, rotate=248, vmove=198)
            steps[6] = m.spec(m.BOX, color=b, rotate=190, zoom=217)
        label = f"{'Antenna' if haze else 'Signal'} · {pattern.__name__}"
    scenes = m.Grid(101 if n >= SWITCH else BPM).fit(steps, 2)
    cue = show.program(at, label, scenes)
    cue.scenes = scenes
    cue.flash = flash
    return cue


def _fixed(lyrics):
    from ..library import get

    selected = _words(lyrics)
    fixed = []
    for n in DROPS:
        fixed.extend([show.blackout(bar(n) - 1.15, f"Cut {n}"), _program(bar(n), n, flash=True)])
    for i, (n, offset, line, _, _) in enumerate(CAPTIONS):
        word = selected.get(n)
        points = _caption(n, word, i) if word else _picture(n, i, "television" if n >= 51 else "speaker")
        cue = show.frame(bar(n) + offset, f"Channel {line + 1:02d}", points, {11: 102})
        cue.text = word
        cue.line_index = line
        fixed.append(cue)
    for i, (n, offset, name) in enumerate(PICTURES):
        points = _picture(n, i, name)
        fixed.append(show.frame(bar(n) + offset, f"Cutaway · {name}", points, {11: 183, 8: 162}))
    for start in (49.54, 73.36):
        for phase in range(4):
            fixed.append(show.frame(bar(start) + phase * .70, f"Raster {phase}",
                                    icons.icon("raster_collapse", phase, _colors(start)[0], 310, steps=2),
                                    {11: 161, 8: 166}))
    for n, look in BUILTINS.items():
        fixed.extend(get(look).cues(bar(n), hold=bar(n + 2) - bar(n)))
    for n, style in LOGOS.items():
        cue = get(f"logo:knot_{style}").cues(bar(n) + .94, colors=_colors(n)[0])[0]
        cue.cnf[5], cue.cnf[11] = 0, 158
        fixed.append(cue)
    for n, text in ((88, ARTIST), (89.15, TITLE)):
        fixed.append(show.frame(bar(n), "Station credits",
                                m.lettering(text.upper(), "Futural", "white", 158, width=313), {11: 44}))
    fixed.append(show.blackout(DURATION - .16, "Power cut"))
    return sorted(fixed, key=lambda c: c.at)


def _fits(*cues):
    try:
        built = show.build(show.chain([copy.copy(c) for c in cues]))
    except show.ShowError:
        return False
    return all(c.slack is None or c.slack >= .105 for c in built)


def cues(lyrics=None):
    fixed = _fixed(lyrics)
    placed = [_program(0, 0, 1)]
    # Try quarter-note inserts only if both adjacent sends still have headroom.
    beats = [(bar(n, b), n, b) for n in range(CREDITS) for b in range(4)
             if not any(start <= n < start + 2 for start in BUILTINS)]
    for cue in fixed:
        if placed[-1].kind != show.BLACKOUT and not getattr(placed[-1], "flash", False):
            for at, n, beat in beats:
                if placed[-1].at + .58 < at < cue.at - .58:
                    fill = _program(at, n, beat)
                    if _fits(placed[-1], fill, cue):
                        placed.append(fill)
        placed.append(cue)
    return show.build(show.chain(placed))
