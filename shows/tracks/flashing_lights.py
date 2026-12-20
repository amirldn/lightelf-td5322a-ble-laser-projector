"""Flashing Lights, Kanye West and Dwele. A night drive seen through a camera lens.

The local MP3's kick flux fits 90.487 BPM, half the automatic analysis tempo.
The first full kick is at 21.513 s. The two-bar string cycle and the drum return
at 148.828 s put both on the same downbeat phase, with bar zero at 0.297 s.

 0–7   Blue-white lights sweep across an empty road. Sample accents snap the
       haze into the converging lines of an aperture.
 8–15  The beat opens the shutter. Cyan lanes converge into a built-in tunnel,
       then a camera and its first A-Knot viewfinder appear.
16–31  Gold and violet. A shooting star, car, apartment and coast pass through
       the driver's window. The mirror, phone and camera flashes cut the trip short.
32–39  Cold cyan. The refrain becomes a contact print: double silhouettes,
       viewfinder brackets, a flash and the negative of the previous image.
40–55  White and violet. Two people separate into reflection and memory.
       The second verse crosses from a storm and a cabin window into a gallery.
56–63  The drums restart. The aperture doubles and the A-Knot returns as a target.
64–71  The refrain changes perspective. A prismatic shutter fills the room for
       four bars; afterimages fall back to cyan and white.
72–79  A built-in wire cube becomes an empty gallery, crossed by beams and
       two last exposures.
80–89  The strings return to the empty road. A closing shutter, artist and title.

Phrase anchors follow attacks on a centre-channel harmonic map with a
grid-aligned backing estimate removed. The first two choruses share an edit,
24 bars apart (per-bar residual spectral correlation 0.61–0.67). Individual
verse boundaries under the dense backing are estimates; the drum entries,
opening calls and repeated chorus phase are much clearer. Futural capitals
and thin right-angle crop marks connect the typography to the viewfinder.
"""

from __future__ import annotations

import copy
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import parse_lyrics

TITLE = "Flashing Lights"
ARTIST = "Kanye West, Dwele"
AUDIO = "music/flashing-lights.mp3"
DURATION = 237.936
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music/flashing-lights-lyrics.txt"
BPM = 90.487
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = .297
GRID = motion.Grid(BPM)
MIN_SLACK = .104
BLACKOUT_LEAD = 1.14
DROPS = (8, 56, 64)
PEAK, PRISM_END = 64, 68
CREDITS = 83.15
BUILTINS = (
    (12, 14, "prog:animation_a:46"),
    (72, 74, "prog:animation_b:12"),
)
SECTIONS = (
    (0, "Passing headlamps"), (8, "First exposure"), (12, "Road tunnel"),
    (14, "Viewfinder"), (16, "Night drive"), (32, "Contact print"),
    (40, "Memory gallery"), (56, "Double exposure"), (64, "Prism"),
    (68, "Afterimage"), (72, "Wire gallery"), (74, "Last exposure"),
    (80, "Empty road"), (CREDITS, "Credits"),
)
FONT = "Futural"
PRISM = ("red", "yellow", "green", "cyan", "blue", "purple")


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def where(seconds: float) -> str:
    n = max(0., (seconds - BAR0 + 1e-7) / BAR)
    section = next(name for start, name in reversed(SECTIONS) if n >= start)
    return f"{section} | bar {math.floor(n)}:{1 + 4 * (n % 1):.2f}"


def lyrics_source() -> str:
    return LYRICS_FILE.read_text(encoding="utf-8") if LYRICS_FILE.is_file() else ""


def _arc(r, x=0, y=0, corners=10):
    return [(x + r * math.cos(math.tau * i / corners),
             y + r * math.sin(math.tau * i / corners)) for i in range(corners + 1)]


def _aperture(step):
    radius = (26, 39, 54, 62, 33)[step]
    rim = _arc(92, corners=8)
    pupil = _arc(radius, corners=6)
    return [(0, rim), (1, pupil), *((i % 2, [point, rim[(i + 2) % 8], rim[(i + 3) % 8]])
                                  for i, point in enumerate(pupil[:-1]))]


def _camera(step):
    case = [(-96, -54), (-96, 39), (-56, 39), (-43, 58), (17, 58), (32, 39),
            (94, 39), (94, -54), (-96, -54)]
    confirm = [(56, 27), (82, 27), (82, 9), (56, 9), (56, 27)]
    center = -11
    lens = [(1, _arc(35, center, -7)), (1, _arc(17 + 4 * step, center, -7, 8))]
    flare = [(1, [(101, 38), (119, 55)]), (1, [(103, 14), (123, 16)])] if step == 2 else []
    return [(0, case), (0, confirm), *lens, *flare]


def _coupe(step):
    silhouette = [(-103, -32), (-106, -11), (-96, 13), (-64, 26),
                  (-38, 50), (39, 50), (67, 24), (98, 12), (105, -27), (-103, -32)]
    windshield = [(-52, 25), (-34, 43), (33, 43), (57, 24), (-52, 25)]
    headlamps = [(1, [(sign * 95, 5), (sign * (70 + step * 4), 7)]) for sign in (-1, 1)]
    return [(0, silhouette), (0, windshield), *headlamps,
            (0, [(-92, -31), (-92, -45), (-65, -45), (-65, -32)]),
            (0, [(65, -31), (65, -45), (92, -45), (92, -31)])]


def _portrait(step):
    frame = [(-65, -83), (-65, 83), (65, 83), (65, -83), (-65, -83)]
    face = [(-21, -3), (-27, 16), (-21, 38), (-10, 48), (9, 47), (24, 31),
            (26, 12), (17, -6), (32, -21), (40, -48), (-38, -48), (-29, -24), (-21, -3)]
    gallery = [(1, [(-96, -65), (-96, 58), (-76, 41)]),
               (1, [(96, -65), (96, 58), (76, 41)])] if step == 1 else []
    return [(0, frame), (1, face), *gallery]


def _cabin(step):
    window = [(34 * math.cos(math.tau * i / 12), 59 * math.sin(math.tau * i / 12))
              for i in range(13)]
    window = [(x + 36, y + 10) for x, y in window]
    seat = [(-78, -68), (-55, -51), (-71, 35), (-56, 41), (-31, -36),
            (-15, -36), (-2, -48), (-29, -58), (-29, -68)]
    wing = [(10, -7), (28, -7 + step * 3), (58, 17), (63, 16), (47, -7), (64, -11)]
    return [(0, seat), (0, window), (1, wing)]


LOCAL_ART = {
    "exposure_iris": icons.Icon(_aperture, 5, {11: 42}, "a six-blade optical shutter"),
    "exposure_camera": icons.Icon(_camera, 3, {11: 42}, "a camera with a lens and a side flash"),
    "exposure_coupe": icons.Icon(_coupe, 3, {11: 42}, "a low car with its lamps on"),
    "exposure_portrait": icons.Icon(_portrait, 2, {11: 42}, "a framed figure in a gallery"),
    "exposure_cabin": icons.Icon(_cabin, 3, {11: 42}, "a seat beside an aircraft window"),
}
icons.add(LOCAL_ART)

# Zero-based beats. The two initial sample accents are rendered as a beam
# shutter, and the rapid first exposure in two choruses has an internal iris.
INTRO = (
    (6, -.03, "beam shutter"), (7, -.02, "beam shutter"),
    (8, 1.63, "exposure_iris"), (10, 1.00, "exposure_camera"),
)
VERSE_ONE = (
    (16, .55, "sparkle"), (17, .39, "exposure_coupe"), (18, .65, "room"),
    (19, .61, "handbag"), (20, .72, "exclaim"), (21, .63, "pin"),
    (22, .30, "wave"), (23, .21, "open_book"), (24, 1.46, "birds"),
    (25, .28, "sun"), (26, .35, "dancer"), (27, .35, "smartphone"),
    (28, .42, "bubble"), (29, .42, "exposure_camera"), (30, 1.21, "eyes"),
    (31, .32, "cage"),
)
CHORUS_OFFSETS = ((0, .57), (1, .59), (2, .51), (2, 3.07), (3, 1.02), (3, 3.02))
VERSE_TWO = (
    (40, 1.86, "heart"), (41, .21, "bubble"), (42, .16, "slump"),
    (43, .14, "thinking_head"), (44, 1.42, "alarm_clock"), (45, .07, "eye"),
    (46, 1.68, "hourglass"), (47, .67, "trapped"), (48, .68, "bolt"),
    (49, 1.42, "couple"), (50, 1.33, "airliner"), (51, .21, "exposure_cabin"),
    (52, .58, "hand_mirror"), (53, .18, "exposure_portrait"), (54, .39, "exposure_portrait"),
    (55, .39, "door"),
)


def _chorus(first, pictures):
    return tuple((first + offset, beat, name)
                 for (offset, beat), name in zip(CHORUS_OFFSETS, pictures, strict=True))


PHRASES = (
    INTRO + VERSE_ONE
    + _chorus(32, ("person", "arrow", "eye", "exposure_iris", "eyes", "exposure_camera"))
    + VERSE_TWO
    + _chorus(56, ("program iris", "couple", "eye", "exposure_iris", "hand_mirror", "exposure_camera"))
    + _chorus(64, ("program iris", "people", "eye", "exposure_iris", "eyes", "exposure_camera"))
    + ((76, 2.11, "exposure_camera"), (78, 2.11, "exposure_iris"))
)

# Allowlist of reviewed individual tokens from the corresponding local lines.
# A modified or absent page can only remove an accent.
KEYWORDS = {
    5: "b2547aa06de503c7", 6: "1f58b1e965af6512", 11: "0f4168490e38b844",
    15: "00154761637ca746", 18: "992e08d834479c58", 24: "6fe6c35728c65f03",
    27: "01a0c66b545feefc", 30: "bbbf7a6412d6d3e8", 35: "199d84675f58cfa0",
    40: "4919063719e8c388", 46: "6fe6c35728c65f03", 52: "6fe6c35728c65f03",
    56: "6fe6c35728c65f03",
}


def _fingerprint(token):
    return hashlib.sha256(token.lower().encode()).hexdigest()[:16]


def _words(text):
    groups, _ = parse_lyrics(lyrics_source() if text is None else text)
    lines = [line.text for _, group in groups for line in group if line.text]
    return {number: token for number, fingerprint in KEYWORDS.items() if number <= len(lines)
            for token in re.findall(r"[A-Za-z]{3,12}", lines[number - 1])
            if _fingerprint(token) == fingerprint}


def slot_report(lyrics=None, words=False):
    selected = _words(lyrics)
    rows = []
    for i, (n, beat, name) in enumerate(PHRASES, 1):
        accent = selected.get(i, "") if words else "keyword" if i in selected else ""
        rows.append(f"L{i:02d} {bar(n, beat):7.3f}s {name} {accent}".rstrip())
    return "\n".join(rows)


def _colors(n):
    if n < 16:
        return ("blue", "white")
    if n < 32:
        return ("yellow", "purple")
    if n < 40:
        return ("cyan", "blue")
    if n < 56:
        return ("white", "purple")
    if n < PEAK:
        return ("cyan", "red")
    return ("cyan", "white") if n < 80 else ("blue", "white")


def _program_colors(n):
    registers = {"blue": motion.BLUE, "white": motion.WHITE, "yellow": motion.GOLD,
                 "purple": motion.VIOLET, "cyan": motion.CYAN, "red": motion.RED}
    return tuple(registers[color] for color in _colors(n))


def _brackets(colors, phase, width=253, height=178, cuts=2):
    # Viewfinder corners surround the subject. Parallel light trails move
    # along the margins, clear of the letter area below the subject.
    points = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        points += art.to_points([[(sx * (width - 46), sy * height),
                                  (sx * width, sy * height),
                                  (sx * width, sy * (height - 46))]],
                                art.COLORS[colors[i % len(colors)]], steps=2)
    for i in range(cuts):
        y = (83 * i + phase * 31) % 338 - 169
        side = -1 if i % 2 == 0 else 1
        points += art.to_points([[(side * 280, y), (side * 326, y + 49)]],
                                art.COLORS[colors[i % len(colors)]], steps=2)
    return points


def _vocal(number, phrase, word):
    n, beat, name = phrase
    colors = _colors(n)
    stage = number % icons.ICONS[name].steps
    scale = 230 if name == "exposure_iris" else 202
    if word:
        pic = icons.icon(name, stage, colors, 137, y=109)
        tint, shift, width = ("white", -116, 219) if n < 56 else (
            ("cyan", -100, 198) if n < PEAK else ("violet", -125, 234)
        )
        letters = motion.lettering(word, FONT, tint, 142, y=shift, budget=49, width=width)
        points = letters + motion.hard_fit(pic, 34) + _brackets(colors, number)
        move = {11: 148}
    else:
        pic = icons.icon(name, stage, colors, scale, turn=(-1 if number % 2 else 1) * 5)
        points = motion.hard_fit(pic, 67) + _brackets(PRISM if PEAK <= n < PRISM_END else colors, number, cuts=6)
        move = {6: 160 + 5 * (number % 6), 11: 189}
    cue = show.frame(bar(n, beat), f"Vocal L{number:02d} · {name.replace('_', ' ')}", points, move)
    return _tag(cue, number, name, bool(word))


def _tag(cue, number, name, word=False, landing=None):
    cue.role = number
    cue.picture = name
    cue.keyword = word
    cue.vocal_at = cue.at if landing is None else landing
    return cue


def _list(at, label, scenes, **kwargs):
    cue = show.program(at, label, scenes, **kwargs)
    cue.scenes = scenes
    return cue


OPENING = (motion.sweep, motion.rails, motion.scissor, motion.ladder,
           motion.curtain, motion.fan_scan)
DRIVE = (motion.gate_rush, motion.ladder, motion.rails, motion.weave,
         motion.cross_click, motion.star_chase)
GALLERY = (motion.iris, motion.orbit, motion.bloom, motion.lattice,
           motion.pinwheel, motion.scissor)
AFTERIMAGE = (motion.twin, motion.iris, motion.ladder, motion.sweep,
              motion.weave, motion.rails)


def _beam(at, beats, n, beat):
    a, b = _program_colors(n)
    palette = OPENING if n < 8 else DRIVE if n < 32 else GALLERY if n < 72 else AFTERIMAGE
    k = (n + beat) % 3
    pattern = palette[(n + beat // 2) % len(palette)]
    if PEAK <= n < PRISM_END:
        steps = motion.rainbow(pattern, k)
    else:
        steps = motion.busy(pattern(a, b, k), ("twist", "flip", "pump")[k])
    # Mid-list dark steps are brief cuts. The opening six bars keep a
    # continuous beam as the strings spread out.
    if 8 <= n < 80 and not PEAK <= n < PRISM_END:
        steps = [motion.OFF if i % 4 == 3 else step for i, step in enumerate(steps)]
    steps = steps[:max(3, min(14, round(beats * 4)))]
    label = f"{pattern.__name__.replace('_', ' ').title()} · bar {n}"
    return _list(at, label, GRID.fit(steps, beats))


def _shutter_sample(number, phrase):
    n, beat, name = phrase
    steps = [motion.spec(motion.WEDGES, size=(20 + 13 * i) % 65, rotate=(i * 11) % 64,
                         color=(motion.WHITE, motion.BLUE)[i % 2]) for i in range(12)]
    return _tag(_list(bar(n, beat), f"Vocal L{number:02d} · converging beams", GRID.fit(steps)),
                number, name)


def _impact(n):
    a, b = _program_colors(n)
    # The first slot plays second on this projector. The flash therefore
    # comes first, with the smaller iris taking over at the vocal attack.
    colors = motion.RAINBOW if n == PEAK else (a, b)
    specs = [motion.spec(motion.STAR12, color=colors[i % len(colors)], rotate=220, zoom=200)
             if i == 0 else
             motion.spec(motion.IRIS, "arcs", color=colors[i % len(colors)], rotate=180 + i * 7,
                         size=20 + (i * 13) % 46, zoom=208)
             for i in range(7)]
    scenes = GRID.fit(specs, 7 * .2 / BEAT)
    scenes[1].seconds = .4
    return _list(bar(n), f"Downbeat {n} · shutter opens", scenes)


def _rise(n):
    at = bar(n - 1, 1.0)
    a, b = _program_colors(n - 1)
    span = (bar(n) - BLACKOUT_LEAD - at) / BEAT
    scenes = GRID.riser(lambda i: motion.spec(motion.WEDGES if i % 2 else motion.STAR8,
                                               color=(a, b)[i % 2], rotate=51 + i * 6,
                                               size=50 - 8 * i),
                        span, start=.27, end=.10)
    return _list(at, f"Shutter winds into {n}", scenes)


def _logo(n, beat, look):
    cue = look.cues(bar(n, beat), colors=_colors(n))[0]
    cue.cnf[5] = 0
    cue.cnf[11] = 152
    return cue


def _closing(n, beat, phase):
    colors = _colors(n)
    points = icons.icon("exposure_iris", phase, colors, 238, turn=phase * 16)
    if phase == 4:
        points += brand.knot("white", size=63, y=2, budget=28)
    points += _brackets(colors, phase, cuts=6)
    return show.frame(bar(n, beat), "Aperture closes", points, {6: 172, 11: 184})


def _lens_exposure(n, beat, phase, size):
    colors = PRISM if n == PEAK else _colors(n)
    lens = icons.icon("exposure_iris", phase, colors, size, each=True)
    rays = motion.radial(10, colors, 329, 265)
    points = motion.hard_fit(lens, 67) + motion.hard_fit(rays, 46)
    return show.frame(bar(n, beat), "The expanded shutter", points, {6: 225, 11: 196})


def _credit(n, name):
    points = motion.lettering(name.upper(), FONT, "white", 196, budget=104, width=303)
    return show.frame(bar(n), f"Credit · {name}", points + _brackets(("blue",), 0, cuts=0),
                      {11: 30})


def _fixed(lyrics):
    from .. import library  # It discovers track-local icons while importing.

    words = _words(lyrics)
    impacts = {n: _impact(n) for n in DROPS}
    events = list(impacts.values())
    for i, phrase in enumerate(PHRASES, 1):
        n, beat, name = phrase
        if name == "program iris":
            _tag(impacts[n], i, name, landing=bar(n) + .4)
        elif name == "beam shutter":
            events.append(_shutter_sample(i, phrase))
        else:
            events.append(_vocal(i, phrase, words.get(i)))
    events.extend((
        _logo(14, 2.0, library.LIBRARY["logo:knot_viewfinder"]),
        _logo(36, 1.0, library.LIBRARY["logo:knot_echo"]),
        _logo(60, 1.0, library.LIBRARY["logo:knot_target"]),
        _logo(81, 2.0, library.LIBRARY["logo:knot_diamond"]),
        _lens_exposure(56, 2.25, 2, 232), _lens_exposure(64, 2.25, 3, 264),
        _closing(82, .2, 2), _closing(82, 2.3, 4),
        _credit(CREDITS, "Kanye West"), _credit(85.20, "Dwele"), _credit(87.25, TITLE),
        show.blackout(DURATION - .45, "End"),
    ))
    rng = random.Random(2)
    for drop in DROPS:
        if drop == 64:
            events.append(_rise(drop))
        events.append(show.blackout(bar(drop) - BLACKOUT_LEAD, f"Shutter shut before {drop}"))
        if rng.random() < 1 / 3:
            a, b = _program_colors(drop)
            steps = motion.busy(motion.sweep(a, b, 2), "flip")
            events.append(_list(bar(drop + 4, .85), "Cross-room searchlights", GRID.fit(steps[:9], 3)))
    for start, stop, name in BUILTINS:
        events.extend(library.LIBRARY[name].cues(bar(start), hold=(stop - start) * BAR))
    return sorted(events, key=lambda cue: cue.at)


def _fits(*cues):
    try:
        built = show.build(show.chain([copy.copy(cue) for cue in cues]))
    except show.ShowError:
        return False
    return all(cue.slack is None or cue.slack >= MIN_SLACK for cue in built)


def cues(lyrics=None):
    """Build the whole chart. Fit beam lists in the space between fixed cues."""
    fixed = _fixed(lyrics)
    missed = []
    for previous, cue in zip(fixed, fixed[1:]):
        if cue.kind == show.FRAME and not _fits(previous, cue):
            room = GRID.budget((cue.at - previous.at - MIN_SLACK) / BEAT)
            cue.points = motion.hard_fit(cue.points, room)
        if not _fits(previous, cue):
            missed.append(cue.label)
    if missed:
        raise show.ShowError("Fixed cues do not fit: " + ", ".join(missed))

    placed = [_beam(0., 4, 0, 0)]
    for cue in fixed:
        first = max(1, math.floor((placed[-1].at - BAR0) / BEAT) + 1)
        last = math.ceil((cue.at - BAR0) / BEAT)
        for idx in range(first, last):
            n, beat = divmod(idx, 4)
            at = bar(n, beat)
            if at >= bar(CREDITS) or any(start <= n < stop for start, stop, _ in BUILTINS):
                continue
            if any(bar(drop) - BLACKOUT_LEAD <= at < bar(drop) for drop in DROPS):
                continue
            if n < 8 and beat != 0:
                continue
            target = min(cue.at, at + (4 if n < 8 else 2) * BEAT)
            fill = _beam(at, (target - at) / BEAT, n, beat)
            if _fits(placed[-1], fill, cue):
                placed.append(fill)
        placed.append(cue)
    return show.build(show.chain(placed))
