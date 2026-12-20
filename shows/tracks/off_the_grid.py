"""Off The Grid • a folding city drawn in light.

Local kick fit 138.003 BPM, first beat .144 s. Bass arrives on 8, 24 and
161. High-band attacks settle into a syncopated 0/1/2.5 beat pattern
from the switch. Cross-correlating the vocal band maps bar 8 to 41.23,
48.23 and 113.20, bar 10 to 179.62, and 171 to 174.99. Allow for pickups:
the two middle refrains are ~71.97 bars apart. Solo verse accents are
approximate, following syllable density and gaps in the vocal band.

0–7     Cyan survey lines sweep the haze, closing into a fence.
8–23    The first refrain prints a square tile, then opens a seam in it.
24–40   Acid green. The tile splits into a road under the first guest.
41–48   The second refrain turns the halves over as the drums switch.
49–112  White on violet, a cage opens into streets, buildings and a climb.
113–128 Amber. The refrain comes back through a collapsing tunnel.
129–144 A broadcast pulse, a masked face under a slanted headline.
145–160 Bass drains away. Thin blue planes become a pitch and a ball.
161–176 Full spectrum for four bars as the city tears apart, then hot red.
177–189 A final voice alone, reassemble the tile and leave its centre open.
190–end Artist, guests and title. A black wall closes the record.

The private page supplies the capitals. Their register moves above or
below the drawing on successive returns. No lettering crosses a rail.
"""
import copy
import hashlib
import math
from pathlib import Path
import re

from lightelf import show
from .. import icons, motion
from ..lyrics import parse_lyrics

TITLE = "Off The Grid"
ARTIST = "Kanye West"
AUDIO = "music/off-the-grid.mp3"
DURATION = 339.25
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music/off-the-grid-lyrics.txt"
BPM, BAR0 = 138.003, .144
BEAT = 60 / BPM
BAR = 4 * BEAT
GRID = motion.Grid(BPM)
DROPS = (8, 24, 45, 49, 113, 129, 161)
PEAK = 161
BLACK = 1.06
BUILTINS = {67: "prog:animation_b:11", 89: "prog:animation_b:1"}
SECTIONS = ((0, "Survey"), (8, "First tile"), (24, "Green highway"),
            (41, "Hinges"), (45, "Switch"), (49, "Open streets"),
            (67, "Cube"), (69, "Night city"), (89, "Construction"),
            (91, "Ascent"), (113, "Tunnel"), (126, "Signal loss"),
            (129, "Transmission"), (145, "Blue pitch"), (161, "Spectrum"),
            (165, "Afterburn"), (177, "Reassembly"), (190, "Credits"))


def bar(n, beat=0):
    return BAR0 + BAR * n + BEAT * beat


def where(seconds):
    n = max(0, math.floor((seconds - BAR0) / BAR + 1e-7))
    return f"{next(name for first, name in reversed(SECTIONS) if n >= first)} | bar {n}"


def _hinge(k):
    # Two halves of one wire mesh fold up, separate and turn edge-on.
    gap, width, rise = ((0, 90, 0), (12, 75, 14), (26, 54, 32),
                        (48, 16, 55), (36, 60, -28))[k]
    strokes = []
    for side in (-1, 1):
        def project(u, v):
            return (side * (gap + u * width), 65 * v + side * rise * (1 - u))
        for u in (0, .5, 1):
            strokes.append((int(u == 0), [project(u, -1), project(u, 1)]))
        for v in (-1, -.33, .33, 1):
            strokes.append((int(abs(v) == 1), [project(0, v), project(1, v)]))
    return strokes


MESH = "hinged_lattice"
icons.add({MESH: icons.Icon(_hinge, 5, {11: 40}, "a wire lattice folding along a central seam")},
          {MESH: (4, {"geometry", "city"})})

# Page line, first token (zero-based), length and digest of the reviewed selection.
PICKS = {
    3: (3, 1, "e7404b86c92a5439"),
    4: (2, 2, "f2ed79101596b23b"),
    6: (5, 1, "782093932cfdbe50"),
    8: (2, 1, "8dcdbfd3cdc611d8"),
    13: (1, 2, "c457344ba2f81c3c"),
    14: (1, 3, "adceaacc55aa3fd5"),
    16: (1, 3, "adceaacc55aa3fd5"),
    17: (4, 1, "e7404b86c92a5439"),
    26: (1, 3, "adceaacc55aa3fd5"),
    27: (2, 2, "f2ed79101596b23b"),
    33: (3, 1, "e7404b86c92a5439"),
    34: (9, 1, "8230b7aaf0594a57"),
    36: (0, 2, "086ec0b7fd985adf"),
    94: (3, 1, "e7404b86c92a5439"),
    95: (2, 2, "f2ed79101596b23b"),
    97: (4, 1, "5a40e1fc58b13a05"),
    101: (1, 2, "81f8289de1d12d73"),
    104: (2, 3, "adceaacc55aa3fd5"),
    106: (3, 1, "de900745e3c4ec62"),
    108: (0, 2, "092cd9e93d4dfbe5"),
    131: (2, 1, "b422dda9e2a71a80"),
    147: (1, 3, "adceaacc55aa3fd5"),
    148: (2, 2, "f2ed79101596b23b"),
    157: (3, 1, "782093932cfdbe50"),
}

# Line => (fractional bar of emphasis, drawing).
ACCENTS = {
    3: (8.65, MESH), 4: (9.48, "parent_and_child"), 6: (11.55, "house"),
    8: (13.29, "smoke_plume"), 13: (18.32, "praying"), 14: (20.12, MESH),
    16: (22.62, MESH), 17: (24.75, MESH), 26: (41.08, MESH),
    27: (42.42, "parent_and_child"),
    33: (47.98, MESH), 34: (49.86, "padlock"), 36: (51.05, "dinner_plate"),
    94: (113.65, MESH), 95: (114.56, "parent_and_child"), 97: (116.6, "suitcase"),
    101: (120.47, "airliner"), 104: (124.15, MESH), 106: (129.64, "smartphone"),
    108: (131.06, "mask"), 131: (157.33, "football"),
    147: (177.75, MESH), 148: (178.92, "parent_and_child"), 157: (188.16, "house"),
}
PICTURES = {
    14.4: "wings", 16.4: "scribble",
    26: "skeleton", 28: "gem", 30: "cash", 32: "shirt", 34: "road", 36: "lowrider",
    39: "smoke_plume", 45.75: "airliner", 46.8: "flame",
    52.3: "praying", 55: "speaker", 57: "snowflake",
    59: "champagne", 61: "heart", 62: "thinking_head", 63: "race_car",
    65: "temple", 70: "gem", 71: "house", 73: "eye", 75: "shield",
    78: "face_profile", 80: "wristwatch", 83: "handshake", 85: "praying",
    87: "crossroads", 91: "cloud_house", 93: "footsteps", 94: "runner",
    95: "marcher", 97: "heart", 99: "poof", 101: "gem", 103: "stairway",
    105: "microphone", 107: "bolt", 109: "sprout", 111: "compass",
    117.5: "airliner", 122: "repeat",
    125.15: MESH, 127: "ecg", 133: "loose_knot",
    136: "polaroid", 138: "wave", 139: "mountain_climber", 141: "pin",
    143: "repeat", 145: "bolt", 146: "rain_pool", 149: "handbag",
    151: "wings", 153: "envelope", 155: "telephone", 158.35: "football",
    159.15: "football", 161.75: MESH, 163: MESH, 166: "footsteps", 167: "ear",
    168: "rescue", 170: "speedometer", 172: "road", 174: "race_car",
    176: "repeat", 180.75: "house", 182: "praying",
    184: "wings", 186: "open_book", 189: MESH,
}
LOGOS = {12.45: "knot_viewfinder", 38: "knot_echo", 54: "knot_target",
         82: "knot_hexagon", 100: "knot_pair", 123: "knot_diamond",
         148: "knot_halo", 164: "knot_rainbow", 187: "knot_roundel"}


def lyrics_source():
    return LYRICS_FILE.read_text(encoding="utf-8") if LYRICS_FILE.is_file() else ""


def _words(lyrics):
    groups, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics)
    lines = [line.text for _, group in groups for line in group if line.text]
    result = {}
    for i, (start, count, approved) in PICKS.items():
        if i <= len(lines):
            tokens = re.findall("[A-Z0-9]+", lines[i - 1].upper())
            phrase = " ".join(tokens[start:start + count])
            if hashlib.sha256(phrase.encode()).hexdigest()[:16] == approved:
                result[i] = phrase
    return result


def slot_report(lyrics=None, words=False):
    selected = _words(lyrics)
    return "\n".join(f"L{i} {bar(n):.2f}s {name} " +
                     (selected.get(i, "") if words else "type" if i in selected else "")
                     for i, (n, name) in ACCENTS.items())


PALETTES = ((0, "cyan", "blue"), (8, "cyan", "white"), (24, "green", "yellow"),
            (41, "green", "cyan"), (49, "purple", "white"), (69, "purple", "cyan"),
            (91, "white", "green"), (113, "yellow", "red"), (129, "red", "white"),
            (145, "blue", "cyan"), (161, "red", "yellow"), (177, "cyan", "white"))
REG = dict(blue=motion.BLUE, cyan=motion.CYAN, green=motion.GREEN, yellow=motion.GOLD,
           red=motion.RED, purple=motion.VIOLET, white=motion.WHITE)


def palette(n):
    return next((a, b) for start, a, b in reversed(PALETTES) if n >= start)


def _picture(n, name, line=0, phrase=None):
    colors = palette(n)
    step = (line or int(n * 3)) % icons.ICONS[name].steps
    if name == MESH:
        step = ({3: 0, 14: 1, 16: 2, 17: 3, 26: 4, 33: 2, 94: 3, 104: 4, 147: 1}[line]
                if line else {125.15: 3, 161.75: 2, 163: 4, 189: 0}[n])
    if phrase:
        flip = -1 if 41 <= n < 113 or n >= 177 else 1
        font = "Futural"
        ink = "gold" if line in (108, 131) else ("cyan" if flip < 0 else "white")
        letters = motion.lettering(phrase, font, ink, 166, y=-125 * flip, width=300, budget=90)
        if line == 108:
            for point in letters:
                point[0] += round(.32 * (point[1] + 125 * flip))
        drawing = icons.icon(name, step, colors, 119, y=137 * flip)
        points = letters + motion.hard_fit(drawing, 46)
        move = {11: 86}
    else:
        rainbow = PEAK <= n < PEAK + 4
        if rainbow:
            colors = tuple(REG)
        drawing = icons.icon(name, step, colors, 202, turn=(n % 3 - 1) * 9, each=rainbow)
        points = motion.hard_fit(drawing, 64) + motion.radial(12, colors, 320, 245, 7 * n)
        move = {11: 174, 6: 188}
    cue = show.frame(bar(n), f"Panel {line or n} · {name}", points, move)
    cue.keyword = bool(phrase)
    cue.line = line
    return cue


def _beams(n, beats, impact=False):
    a, b = (REG[c] for c in palette(n))
    k = int(4 * n) % 3
    if impact:
        steps = [motion.spec(pic, color=(motion.RAINBOW[i] if n == PEAK else (a, b)[i % 2]),
                             rotate=210, zoom=215)
                 for i, pic in enumerate((motion.SHARDS, motion.BOX, motion.X, motion.BARS, motion.DIAMOND))]
        label = "Impact"
    else:
        bank = (motion.sweep, motion.curtain, motion.fan_scan, motion.scissor, motion.rails,
                motion.twin, motion.weave, motion.lattice)
        if 49 <= n < 113:
            bank = (motion.cross_click, motion.gate_rush, motion.ladder, motion.tunnel,
                    motion.lattice, motion.fan_scan, motion.rails)
        elif 113 <= n < 145 or 161 <= n < 177:
            bank = (motion.star_strobe, motion.tunnel, motion.pinwheel, motion.weave,
                    motion.gate_rush, motion.star_chase, motion.iris)
        pattern = bank[(int(n) + (3 if n % 1 else 0)) % len(bank)]
        label = pattern.__name__
        steps = motion.busy(pattern(a, b, k), ("flip", "twist", "pump")[k])
        if PEAK <= n < PEAK + 4:
            steps = motion.rainbow(pattern, k)
        elif 8 <= n < 177:
            steps = [motion.OFF if j % 4 == 3 else s for j, s in enumerate(steps)]
    return show.program(0 if n == 0 else bar(n), f"{label} · {n}", GRID.fit(steps[:min(14, round(beats * 4))], beats))


def _fixed(lyrics):
    from .. import library
    selected = _words(lyrics)
    events = [_picture(n, name, i, selected.get(i)) for i, (n, name) in ACCENTS.items()]
    events.extend(_picture(n, name) for n, name in PICTURES.items())
    for n, name in LOGOS.items():
        cue = library.LIBRARY["logo:" + name].cues(bar(n), colors=palette(n))[0]
        cue.cnf[5], cue.cnf[11] = 0, 159
        events.append(cue)
    for n, name in BUILTINS.items():
        events.extend(library.LIBRARY[name].cues(bar(n), hold=2 * BAR))
    for n in DROPS:
        events.extend((show.blackout(bar(n) - BLACK, "Cut"), _beams(n, 2, True)))
    for n, text in zip((190, 191.2, 192.45, 193.6), (ARTIST, "Playboi Carti", "Fivio Foreign", TITLE)):
        points = motion.lettering(text.upper(), "Futural", "white", 164, width=302, budget=135)
        events.append(show.frame(bar(n), "Credit · " + text, points, {11: 34}))
    events.append(show.blackout(DURATION - .15, "End"))
    return sorted(events, key=lambda c: c.at)


def _fits(*events):
    try:
        built = show.build(show.chain([copy.copy(c) for c in events]))
    except show.ShowError:
        return False
    return all(c.slack is None or c.slack >= .1 for c in built)


def cues(lyrics=None):
    fixed = _fixed(lyrics)
    result = [_beams(0, 4)]
    for cue in fixed:
        previous = result[-1]
        if not _fits(previous, cue):
            raise show.ShowError(f"{previous.label} -> {cue.label} does not fit")
        for idx in range(max(1, math.floor((previous.at - BAR0) / BEAT) + 1),
                         math.ceil((cue.at - BAR0) / BEAT)):
            n = idx / 4
            if n >= 190 or (n < 8 and idx % 4) or previous.kind == show.BLACKOUT:
                continue
            if any(start <= n < start + 2 for start in BUILTINS):
                continue
            if getattr(previous, "keyword", False) and bar(n) - previous.at < 1.18:
                continue
            fill = _beams(n, max(1, min(4 if n < 8 else 2, (cue.at - bar(n)) / BEAT)))
            if _fits(result[-1], fill, cue):
                result.append(fill)
        result.append(cue)
    return show.build(show.chain(result))
