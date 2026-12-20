"""Raindance, Dave and Tems. A rain pool becomes a storm and clears into the last reflection.

The local kick fit gives 107 BPM, beat phase 0.166 s. The bass returns at 54.56 and
144.28 s, both on the same four-beat phase. Count back for the opening downbeat at
0.727 s. The voice-band rise at 17.83 s precedes bar 8; the groove thickens at bar 16,
falls away by bar 40, rebuilds at bar 48, and drains at bar 95.

    0–7    Thin blue-white rain sheets over a dark pool, followed by cross-room fans.
    8–23   First pickup and verse. Conversation, hearts, a car and brake lights;
           warmer white and violet appear as the two people draw closer.
    24–39  First return. The first splash spreads into blue-cyan rings. Paired steps
           and heart echoes replace the lone drop; the projector supplies lightning.
    40–55  The exposed voice and the second verse. Warm light through the shower;
           rings, a wedding carriage, the table and the trip.
    56–63  The water darkens again. Sheets compress to a riser and a breath.
    64–71  Second return. The entire pool catches a prism for this one phrase.
    72–79  The response moves from the pool to the dance floor in cyan and violet.
           A full-size built-in dancer crosses the last two bars of the phrase.
    80–94  The finger, watch, house, and look across the room become the last dance.
           Amber reflections recede to a single drop above one ring.
    95–97  Dave, Tems, and the title; lamp-dark before the end of the file.

The rain pool is drawn at different stages, from falling drop to impact, crossing
rings, and the small reflection that closes the story. Slanted side rain and ellipse
ripples keep the geometry distinct from the rest of the set. Motion opens from
alternating sheets to spinning cones, splashes, and a prismatic downbeat. Keywords
use tall Roman Duplex lettering with a plain-face fallback and space reserved below them.

The voice table uses harmonic-band attacks from the local mix. The return
repeats exactly forty bars later, and its per-bar harmonic spectra correlate
0.73–0.89. Accrual by bar covers rapped syllables obscured by the backing. The pickup times are sound-based; the denser line-to-onset matches remain
estimates. The page stays local; only selected single tokens matching the known
recording's runtime fingerprints can reach a frame.
"""

from __future__ import annotations

import copy
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, library, motion
from ..lyrics import parse_lyrics

TITLE = "Raindance"
ARTIST = "Dave, Tems"
AUDIO = "music/raindance.mp3"
DURATION = 219.744
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music/raindance-lyrics.txt"
BPM = 107.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.7269
GRID = motion.Grid(BPM)
DROPS = (24, 64)
PEAK, PRISM_END = 64, 72
BUILTINS = ((32, 34, "prog:animation_a:15"), (78, 80, "prog:animation_b:8"))
SECTIONS = (
    (0, "Rain sheets"), (8, "First verse"), (16, "First groove"),
    (24, "First return"), (32, "Lightning"), (34, "First response"),
    (40, "Second verse"), (48, "Groove returns"), (56, "Second build"),
    (64, "Prism return"), (72, "Second response"), (78, "Dancer"),
    (80, "Last dance"), (92, "Clearing"), (95, "Credits"),
)
FONT = "Roman Duplex"
GOAL_SLACK = 0.103
WIRE_POINT_LIMIT = 152


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * BEAT


def where(seconds: float) -> str:
    number = (seconds - BAR0 + 1e-7) / BAR
    name = next((name for first, name in reversed(SECTIONS) if number >= first), "Rain sheets")
    return f"{name} | bar {max(0, math.floor(number))}:{1 + (number % 1) * 4:.2f}"


def lyrics_source() -> str:
    return LYRICS_FILE.read_text(encoding="utf-8") if LYRICS_FILE.is_file() else ""


def rain_pool(stage: int) -> list:
    """Cross-section of a drop and a pool, with widening rings at the impact."""
    if stage == 0:
        y = 39
        ring_widths = (26,)
    elif stage == 1:
        y = 2
        ring_widths = (22, 49)
    elif stage == 2:
        y = -15
        ring_widths = (25, 52, 86)
    elif stage == 3:
        y = 14
        ring_widths = (35, 62, 97)
    else:
        y = 52
        ring_widths = (43,)
    drop = ((0, y + 45), (-19, y + 9), (-18, y - 2), (-11, y - 11),
            (0, y - 14), (11, y - 11), (18, y - 2), (19, y + 9), (0, y + 45))
    rings = [(i % 2, [(width * math.cos(t * math.tau / 12),
                       -40 + width * .25 * math.sin(t * math.tau / 12)) for t in range(13)])
             for i, width in enumerate(ring_widths)]
    splash = [(1, [(-31, -9), (-47, 14)]), (1, [(31, -9), (47, 14)])] if stage in (2, 3) else []
    return [(0, drop), *rings, *splash]


icons.add({"rain_pool": icons.Icon(rain_pool, 5, {11: 155}, "a drop lands, sends out overlapping ripples, then clears")},
          {"rain_pool": (3, {"water", "rain", "weather"})})

ICE = ("blue", "white")
SHOWER = ("purple", "cyan")
POOL = ("cyan", "blue")
WARM = ("yellow", "white")
AFTER = ("cyan", "purple")
SUN = ("yellow", "cyan")

# Beats are zero-based. Each line has one scenic anchor. Geometric echoes fill
# the gaps and the repeated vocal figures change phase with each return.
VERSE_ONE = (
    (7, 2.50, "dancefloor"), (8, 2.46, "bubble"), (9, 2.50, "heart"),
    (10, 2.47, "couple"), (11, 2.25, "hands"), (12, 2.75, "handbag"),
    (13, 2.50, "gift_box"), (14, 2.50, "laugh"), (15, 2.50, "hand_mirror"),
    (16, 2.46, "car_front"), (17, 2.50, "footsteps"), (18, 2.50, "heart_arrow"),
    (19, 2.50, "smartphone"), (20, 2.50, "open_book"),
    (21, 2.15, "jacket"), (22, 2.50, "praying"),
)
REFRAIN_ONE = (
    (24, 1.90, "heart_in_hands"), (25, 1.87, "heart"),
    (26, .86, "touch"), (27, 2.00, "ear"),
    (29, .66, "pin"), (31, .60, "embrace"),
)
RESPONSE_ONE = (
    (34, 0., "heart"), (35, 0., "heart_arrow"), (36, .40, "couple"),
    (37, 0., "heart_in_hands"), (38, 0., "heart_to_sun"), (39, .55, "rain_pool"),
)
VERSE_TWO = (
    (40, 1.75, "dancer"), (41, 1.75, "mask"), (42, 1.50, "boxing_ring"),
    (43, 1.96, "hand"), (44, 2.56, "moon"), (45, 2.2, "arrow"),
    (46, 1.86, "alarm_clock"), (47, 1.75, "embrace"), (48, 1.75, "rain_pool"),
    (49, 1.22, "microphone"), (50, 1.62, "gem"), (51, 1.15, "thinking_head"),
    (52, 2.36, "jigsaw_heart"), (53, 2.17, "carriage"), (54, .25, "open_book"),
    (55, .41, "hand_mirror"), (56, 0., "pin"), (57, 1.15, "airliner"),
    (58, 1.68, "candle"), (59, 2.25, "suitcase"), (60, 2.40, "champagne"),
    (61, 1.90, "dinner_plate"), (62, 2.56, "people"),
)
# The two choruses share the same vocal edit. Use the same audio-relative
# offsets so one pass cannot drift away from the other, with a new image at each.
REFRAIN_TWO = tuple((n + 40, beat, icon) for (n, beat, _), icon in zip(
    REFRAIN_ONE, ("heart_in_hands", "heart_to_sun", "handshake", "speaker", "compass", "couple")
))
RESPONSE_TWO = (
    (72, 3.0, "heart"), (73, 1.68, "hourglass"), (74, .85, "heart_arrow"),
    (74, 3.0, "clock_tower"), (75, 2.10, "touch"), (76, .95, "watch_ripple"),
    (77, .52, "heart_in_hands"), (77, 2.2, "rain_pool"),
)
FINAL_DANCE = (
    (80, 0., "dancer"), (81, .10, "gem"), (82, .25, "hand"),
    (83, .10, "coin"), (84, 0., "dancer"), (85, .10, "watch_ripple"),
    (86, 0., "house"), (87, .12, "couple"), (88, .30, "dancer"),
    (89, .10, "eyes"), (90, .12, "dancer"), (91, .10, "eye"),
    (92, 0., "dancer"), (92, 2.70, "eyes"), (93, 1.10, "dancer"), (94, 0., "eye"),
)
PHRASES = VERSE_ONE + REFRAIN_ONE + RESPONSE_ONE + VERSE_TWO + REFRAIN_TWO + RESPONSE_TWO + FINAL_DANCE


def carriage(step):
    body = [(-56, -24), (-46, 13), (-35, 35), (35, 35), (46, 13),
            (56, -24), (-56, -24)]
    wheels = [(1, [(x + 13 * math.cos(t * math.tau / 10), -31 + 13 * math.sin(t * math.tau / 10))
                   for t in range(11)]) for x in (-32, 32)]
    return [(0, body), (1, [(-33, 10), (30, 10), (30, 27), (-33, 27), (-33, 10)]),
            (0, [(53, -17), (82, -14 + 5 * (step % 2))]), *wheels]


def watch_ripple(step):
    return icons.ICONS["wristwatch"].draw(step) + [
        (1, [(-91, -37), (-77, -21), (-71, 0), (-77, 21), (-91, 37)]),
        (1, [(91, -37), (77, -21), (71, 0), (77, 21), (91, 37)]),
    ]


icons.add({
    "carriage": icons.Icon(carriage, 2, {11: 175}, "a coach riding on two wheels"),
    "watch_ripple": icons.Icon(watch_ripple, 2, {11: 175}, "a wristwatch with vibration lines"),
}, {"carriage": (2, {"transport", "wedding"}), "watch_ripple": (2, {"time", "watch"})})

# Selected page tokens, matched by one-way fingerprints. The rest are pictures.
KEYWORDS = {
    1: "1d0fea39ec33ff75",
    3: "3cb968a982080be1",
    6: "801321025a0d9165",
    10: "876797249822df52",
    13: "45569da57f4b7bf4",
    17: "1c48f6310f1c849b",
    22: "fb609bdcdece3f06",
    27: "686f746a95b6f836",
    29: "ee0e4f309c9a4731",
    33: "310ff200149b44a3",
    37: "528159b45697166b",
    39: "16b974583155fdcb",
    42: "fd62862b6dc213be",
    48: "34a389d790fc2bdd",
    49: "32c4feed996880bc",
    50: "dda209044ad44962",
    53: "3cb968a982080be1",
    57: "fb609bdcdece3f06",
    59: "2bf61a3bc850596a",
    64: "6497e4b3d7bed169",
    67: "400b181c87849386",
    71: "e3c04dfa6e1192a9",
    72: "d6e21286621a8586",
    75: "d8fe183f5b8e7324",
    78: "5fce9515359f4d35",
    81: "5eb67f9f8409b9c3",
}


def _fingerprint(word: str) -> str:
    return hashlib.sha256(word.lower().encode()).hexdigest()[:16]


def _words(lyrics: str | None) -> dict[int, str]:
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics)
    lines = [line for _, group in sections for line in group if line.text]
    selected = {}
    for number, fingerprint in KEYWORDS.items():
        if number > len(lines):
            continue
        tokens = re.findall(r"[A-Za-z]{3,12}", lines[number - 1].text)
        word = next((t for t in tokens if _fingerprint(t) == fingerprint), None)
        if word:
            selected[number] = word
    return selected


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    selected = _words(lyrics)
    rows = []
    for number, (n, beat, picture) in enumerate(PHRASES, 1):
        detail = selected.get(number, "") if words else ("keyword" if number in selected else "")
        rows.append(f"L{number:02d} {bar(n, beat):7.3f}s {picture:16} {detail}".rstrip())
    return "\n".join(rows)


def _weather(colors, k: int, count: int = 8) -> list[list[int]]:
    """Slanted rain kept beyond the edge of the picture or lettering."""
    strokes = []
    for i in range(count):
        side = -1 if i % 2 == 0 else 1
        x = side * (216 + (i * 29 + k * 7) % 71)
        y = (i * 101 + k * 37) % 469 - 205
        strokes.extend(art.to_points([[(x - 20, y - 49), (x + 15, y + 52)]],
                                     art.COLORS[colors[i % len(colors)]], steps=2))
    return strokes


def _voice_frame(number, phrase, word) -> show.Cue:
    n, beat, name = phrase
    colors = ICE if n < 16 else SHOWER if n < 24 else POOL if n < 40 else WARM if n < 56 else SHOWER
    if PEAK <= n < PRISM_END:
        colors = ("red", "yellow", "green", "cyan", "blue", "purple")
    elif n >= PRISM_END:
        colors = AFTER if n < 88 else SUN
    stage = number % icons.ICONS[name].steps
    if name == "rain_pool":
        stage = 2 if n < 64 else 3
    color = ("cyan", "white") if len(colors) > 2 else colors
    if word:
        caption = motion.lettering(word, FONT, "white", 145, y=-115, budget=48, width=187)
        pic = icons.icon(name, stage, color, 99, y=117, turn=(stage - 1) * 5)
        points = caption + motion.hard_fit(pic, 24) + _weather(colors, number, 6)
        move = {11: 138}
    else:
        pic = icons.icon(name, stage, color, 204, turn=(-1 if number % 2 else 1) * 9)
        points = motion.hard_fit(pic, 68) + _weather(colors, number, 9)
        move = {6: 183 + number % 5 * 9, 11: 190}
    cue = show.frame(bar(n, beat), f"Vocal L{number:02d} · {name.replace('_', ' ')}", points, move)
    cue.role = f"L{number:02d}"
    cue.picture = name
    cue.keyword = bool(word)
    return cue


def _program(at, label, specs, beats=4):
    scenes = GRID.fit(specs, beats)
    cue = show.program(at, label, scenes)
    cue.scenes = scenes
    return cue


def _pool(at, label, stage, colors, size, motion_bits, knot=False):
    r = icons.icon("rain_pool", stage, colors, size, each=len(colors) > 2)
    if knot:
        r = brand.knot("white", size=103, y=75, budget=32) + r
    cue = show.frame(at, label, r + _weather(colors, stage, 9), motion_bits)
    cue.picture = "rain_pool"
    return cue


def _logo(n, beat, kind, colors):
    cue = library.LIBRARY[f"logo:{kind}"].cues(bar(n, beat), colors=colors)[0]
    cue.cnf[5] = 0
    cue.cnf[11] = 175
    return cue


def _build_palette(n):
    if n < 8:
        return (motion.BLUE, motion.WHITE)
    if n < 16:
        return (motion.BLUE, motion.CYAN)
    if n < 24:
        return (motion.VIOLET, motion.CYAN)
    if n < 40:
        return (motion.CYAN, motion.BLUE)
    if n < 56:
        return (motion.GOLD, motion.WHITE)
    if n < 64:
        return (motion.VIOLET, motion.WHITE)
    if n < 72:
        return (motion.CYAN, motion.MAGENTA)
    if n < 88:
        return (motion.CYAN, motion.VIOLET)
    return (motion.GOLD, motion.CYAN)


def _beam(n, at, beats, variant=0):
    a, b = _build_palette(n)
    k = (n + variant) % 3
    if n < 8:
        pattern = (motion.sweep, motion.fan_scan, motion.scissor, motion.weave,
                   motion.ladder, motion.curtain, motion.fan_scan, motion.sweep)[n]
    elif n < 24:
        pattern = (motion.orbit, motion.ladder, motion.weave, motion.rails, motion.cross_click)[(n + variant) % 5]
    elif n < 40:
        pattern = (motion.tunnel, motion.gate_rush, motion.lattice, motion.sweep, motion.pinwheel)[(n + variant) % 5]
    elif n < 64:
        pattern = (motion.bloom, motion.cross_click, motion.rails, motion.fan_scan, motion.iris)[(n + variant) % 5]
    else:
        pattern = (motion.star_chase, motion.iris, motion.scissor, motion.tunnel, motion.gate_rush)[(n + variant) % 5]
    steps = motion.busy(pattern(a, b, k), ("twist", "flip", "pump")[k])
    if n in (24, 64):
        steps = motion.strobe(motion.burst(motion.RAINBOW if n == PEAK else (a, b), k), every=4)
    elif PEAK <= n < PRISM_END:
        steps = motion.rainbow(pattern, k)
    cap = max(4, min(16, round(beats * 3)))
    return _program(at, f"{pattern.__name__.replace('_', ' ').title()} · bar {n}", steps[:cap], beats)


def _fits(prev, cue, after=None):
    # Test the real encoded commands. Copies keep this independent of failed
    # trial fillers and of the final Program-chain optimization.
    span = [copy.copy(item) for item in (prev, cue, after) if item is not None]
    try:
        placed = show.build(show.chain(span))
    except show.ShowError:
        return False
    return all(c.slack is None or c.slack >= GOAL_SLACK for c in placed)


def _riser(n):
    a, b = _build_palette(n - 1)
    rise = GRID.riser(lambda i: motion.spec(motion.STAR12 if i % 2 else motion.WEDGES,
                                           color=(a, b)[i % 2], rotate=(61 - i * 7) % 65, zoom=236),
                      1.75, start=.24, end=.10)
    at = bar(n) - (1.83 if n == 24 else 3.815)
    cue = show.program(at, f"Riser into return {n}", rise)
    cue.scenes = rise
    return cue


def _impact(n):
    # A whole splash on the beat followed by two widening ripples before the vocal.
    color = motion.OWN if n == PEAK else motion.CYAN
    ripple = motion.OWN if n == PEAK else motion.BLUE
    specs = [motion.spec(motion.STAR12 if n == PEAK else motion.STAR8, color=color, rotate=225, zoom=212),
             motion.spec(motion.RING, "arcs", color=ripple, size=56, zoom=216),
             motion.spec(motion.RING, "arcs", color=color, size=6, zoom=235)]
    return _program(bar(n), f"Return {n} · splash to widening rings", specs, beats=.9)


def _credit(at, name, first_color, second_color):
    points = motion.lettering(name, FONT, first_color, 185, y=-30, budget=104)
    rings = [(0, [(r * math.cos(i * math.tau / 16), -172 + r * .17 * math.sin(i * math.tau / 16))
                  for i in range(17)]) for r in (67, 128)]
    points += icons.render(rings, (second_color,), size=100)
    points = motion.hard_fit(points, 100)
    return show.frame(at, f"Credit · {name}", points, {11: 70})


def _fixed(lyrics):
    selected = _words(lyrics)
    events = [_voice_frame(i, phrase, selected.get(i)) for i, phrase in enumerate(PHRASES, 1)]
    events.extend((
        _logo(15, .85, "knot_viewfinder", ICE),
        _pool(bar(28, 1.5), "The first splash sends out two rings", 1, POOL, 226, {6: 202, 11: 196}),
        _logo(30, .1, "knot_target", POOL),
        _logo(58, 3.90, "knot_echo", WARM),
        _logo(83, 2.00, "knot_hexagon", AFTER),
        _pool(bar(70, 1.5), "Rainbow pool · crossing waves", 3,
              ("red", "yellow", "green", "cyan", "blue", "purple"), 268, {6: 219, 11: 209}),
        _pool(bar(72, .25), "The prism drains into the pool", 3, AFTER, 251, {6: 190, 11: 195}, knot=True),
        _pool(bar(94, 2.9), "One last drop and its reflection", 4, SUN, 246, {11: 170}),
        _credit(bar(95, 1.55), "DAVE", "white", "yellow"),
        _credit(bar(96, .05), "TEMS", "gold", "cyan"),
        _credit(bar(97, -.55), TITLE.upper(), "white", "cyan"),
        show.blackout(DURATION - .18, "End"),
    ))
    rng = random.Random(107)
    for n in DROPS:
        events.extend((_riser(n), show.blackout(bar(n) - 1.06, f"Blackout before return {n}"),
                       _impact(n)))
        if rng.random() < 1 / 3:
            a, b = _build_palette(n)
            events.append(_program(bar(n + 3, 0), "Cross-room rain sheets", motion.fan_scan(a, b, 2), 4))
    for start, stop, name in BUILTINS:
        events.extend(library.LIBRARY[name].cues(bar(start), hold=(stop - start) * BAR))
    return sorted(events, key=lambda cue: cue.at)


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """Build the chart and fit intervening beam lists without moving the anchors."""
    fixed = _fixed(lyrics)
    for i, cue in enumerate(fixed):
        if cue.kind != show.FRAME:
            continue
        prior = fixed[i - 1].at if i else 0
        budget = min(WIRE_POINT_LIMIT, GRID.budget((cue.at - prior - .12) / BEAT))
        if budget < 24:
            raise show.ShowError(f"{cue.label} has only {budget} available points")
        cue.points = motion.hard_fit(cue.points, budget)
    placed = []
    for cue in fixed:
        # Fill on the meter between fixed moments. A cue following a picture
        # needs more wire time than a chained list following another list.
        low = placed[-1].at if placed else -1
        for index in range(max(0, math.ceil((low - BAR0) / BEAT)), math.ceil((cue.at - BAR0) / BEAT)):
            n, beat = divmod(index, 4)
            if n >= 95 or any(first <= n < last for first, last, _ in BUILTINS):
                continue
            if any(bar(drop) - 3.7 <= bar(n, beat) < bar(drop) for drop in DROPS):
                continue
            if n < 8 and beat != 0:
                continue
            at = bar(n, beat)
            if at == low or at >= cue.at or (placed and at - placed[-1].at < 1.0):
                continue
            beats = min(4.0, (cue.at - at) / BEAT)
            effect = _beam(n, at, beats, beat)
            if _fits(placed[-1] if placed else None, effect, cue):
                placed.append(effect)
        placed.append(cue)
    return show.build(show.chain(placed))
