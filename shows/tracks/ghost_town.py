"""Ghost Town is set in a house that won't stay closed.

Low-band onset fit gives 83.394 BPM, half the automated tempo. The bar phase
at 1.197 s puts the guitar bed and the bass entrances at 12.71, 35.73 and
81.78 s on one grid. Refrain matches recur after 24 bars, and the closing
backing cycles every eight. The phrase rows use mix onsets and repetition;
the saturated guitar in the coda makes several attack estimates approximate.

Bars 0–3: a distant sampled voice, a gold gable, and a crown picked out of
the dark. Bars 4–11: the next singer is carried by blue and gold sheets in
the room. The bass at 12 cracks the roof; a blue rotating cube carries the
first refrain at 20 as the singer tries to reach outside it. At 28 the
foreground changes to amber and red, with small, concrete drawings on the
quickly articulated verse. At 44 the returning refrain opens the gable in
white and violet. At 52 the new singer sets the roof adrift. By 66 the
eagle flies at full size, and at 74 the drums and guitar drive the split
roof into a full-wall fan, the sole rainbow. Violet fades back to gold
as one gable comes to rest. The four performers and the title close it.

Open outline drawings leave room for the moving margins, and an italic
single word can sit underneath a small picture without crossing its strokes.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

from lightelf import show
from .. import icons, motion
from ..lyrics import Slot, assign, parse_lyrics

TITLE = "Ghost Town"
ARTIST = "Kanye West"
CREDITS = ("KANYE WEST", "070 SHAKE", "KID CUDI", "PARTYNEXTDOOR")
AUDIO = "music/ghost-town.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "ghost-town-lyrics.txt"
DURATION = 271.387
BPM = 83.394
BAR0 = 1.197
G = motion.Grid(BPM)
BAR = 4 * G.beat
PEAK = 74
HAZE_BARS = (4, 12)
SECTIONS = [
    (0, "Sampled opening"),
    (4, "First vocal · haze"),
    (12, "Bass entrance"),
    (20, "First refrain"),
    (28, "Kanye verse"),
    (44, "Refrain returns"),
    (52, "070 Shake enters"),
    (58, "Closing refrain"),
    (74, "Guitar and drum crest"),
    (82, "House comes to rest"),
]

ROOF = "ghost_town_open_gable"
GUITAR = "ghost_town_offset_guitar"
CROWN = "ghost_town_celestial_crown"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def bar(n: float, beat: float = 0) -> float:
    return BAR0 + n * BAR + beat * G.beat


def where(seconds: float) -> str:
    n, beat = divmod((seconds - BAR0) / G.beat, 4)
    section = next((name for start, name in reversed(SECTIONS) if start <= n), SECTIONS[0][1])
    return f"{section} · bar {int(n)} beat {beat + 1:.1f}"


def _gable(k: int) -> list:
    """Closed house, cleft roof, roof in flight, then one resting outline."""
    if k == 0:
        return [(0, [(-92, 0), (0, 76), (92, 0), (62, 0), (62, -62), (-62, -62), (-62, 0), (-92, 0)]),
                (1, [(-13, -62), (-13, -19), (13, -19), (13, -62)])]
    if k == 4:
        return [(0, [(-92, -46), (0, 32), (92, -46)]), (1, [(-75, -62), (75, -62)])]
    reach, rise = (17, 37, 64)[k - 1], (4, 28, 53)[k - 1]
    parts = []
    for side in (-1, 1):
        parts.extend([
            (0, [(side * x, y) for x, y in [
                (reach * .47, 53), (48 + reach * .22, 12), (100, -24 + rise),
                (81, -41 + rise), (55, -40), (22 + reach * .28, 1)]]),
            (1, [(side * x, y) for x, y in [(47 + reach * .2, -9), (88, -34 + rise)]])
        ])
    return parts


def _offset_guitar(k: int) -> list:
    angle = -18 + 12 * (k % 3)
    body = [(-10, 8), (-40, 8), (-63, -15), (-59, -52), (-32, -74), (3, -72),
            (24, -45), (24, -20), (14, -9), (20, 7), (9, 13)]
    neck = [(-10, -38), (-4, 68), (-11, 87), (8, 94), (16, 73), (8, -38)]
    return [(i % 2, icons._move(stroke, turn=angle)) for i, stroke in enumerate(
        [body, neck, [(-18, -39), (17, -39)], [(-17, -27), (18, -27)],
         [(8, 79), (20, 82)], [(-7, 78), (-19, 79)]])]


def _celestial_crown(k: int) -> list:
    return [(0, [(-80, -18), (-90, 27), (-43, 3), (0, 50), (43, 3), (90, 27),
                 (80, -18), (-80, -18)]),
            (1, [(-60, -34), (60, -34)]),
            (1, [(-11, 72 + 4 * k), (0, 89 + 4 * k), (11, 72 + 4 * k),
                 (0, 60 + 4 * k), (-11, 72 + 4 * k)])]


ICONS = {
    ROOF: icons.Icon(_gable, 5, {8: 167}, "the gable splits into two wings"),
    GUITAR: icons.Icon(_offset_guitar, 3, {11: 170}, "the neck tilts with the strum"),
    CROWN: icons.Icon(_celestial_crown, 3, {8: 150}, "the star lifts above the crown"),
}
icons.add(ICONS, {
    ROOF: (3, {"house", "flight", "morph"}),
    GUITAR: (4, {"instrument", "music"}),
    CROWN: (2, {"crown", "star"}),
})

# Phrase starts from the recorded mix, in page order. Rows with no icon
# belong to the haze run or one of the two projector animations.
PHRASE_GROUPS = (
    ((3.54, ROOF), (6.84, CROWN)),
    ((13.44, None), (16.28, None), (19.18, None), (22.06, None),
     (24.92, None), (27.80, None), (30.67, None), (33.56, None),
     (37.58, ROOF), (42.20, "sun"), (47.95, "hourglass"), (52.27, "spiral")),
    ((59.47, None), (65.66, "heart"), (71.34, "touch"), (76.67, "road")),
    ((82.49, "bolt"), (85.08, "padlock"), (88.24, "dice"), (91.12, "bubble"),
     (93.98, "envelope"), (96.85, "rope"), (99.74, "mask"), (102.61, "record"),
     (105.53, "sparkles"), (108.37, "cocktail"), (111.26, "hourglass"), (114.86, "tally"),
     (117.79, "thinking_head"), (120.98, "atom"), (123.02, "question"), (125.64, CROWN)),
    ((128.52, ROOF), (134.72, "heart_in_hands"), (140.40, "rescue"), (145.73, "birds")),
    ((150.82, "parent_and_child"), (155.14, "loose_knot"), (160.53, "open_book"), (164.48, "door")),
    ((169.53, ROOF), (176.97, "paper_plane"), (184.30, "hand"),
     (192.55, None), (199.74, "balloon"), (207.33, "hands"),
     (215.57, ROOF), (222.99, "paper_plane"), (230.34, "sparkle"),
     (238.50, ROOF), (245.82, "people"), (253.36, "hand"), (261.52, ROOF)),
)
PHRASES = tuple(row for group in PHRASE_GROUPS for row in group)
# The approved single words are matched by digest against their own input
# line. A changed, missing, or reordered source simply leaves pictures.
WORD_KEYS = {
    1: "0dcfafab5f8035e7",
    20: "0ae467cc10e077a1",
    25: "63f75c890b05405e",
    28: "b1b886ce5f5750a0",
    31: "336074805fc85398",
    38: "ddc9e669194254ce",
    42: "ad95d5fa651ba86d",
    45: "ad95d5fa651ba86d",
    48: "ad95d5fa651ba86d",
    51: "ad95d5fa651ba86d",
    54: "ad95d5fa651ba86d",
}
FONTS = ("Times Italic", "Futural")
PALETTES = (
    ("yellow", "white"), ("cyan", "blue", "yellow"), ("blue", "white", "yellow"),
    ("purple", "blue", "white"), ("red", "yellow", "white"), ("purple", "white", "cyan"),
    ("cyan", "white"), ("cyan", "purple", "white"), SIX, ("yellow", "purple", "white"),
)
PROGRAM_COLORS = {
    "red": motion.RED, "yellow": motion.GOLD, "green": motion.GREEN,
    "cyan": motion.CYAN, "blue": motion.BLUE, "purple": motion.VIOLET, "white": motion.WHITE,
}
PROGRAMS = (
    ("beam", "rails", "fan_scan"),
    ("beam", "scissor", "fan_scan", "rails", "sweep", "weave", "curtain", "twin"),
    ("rails", "curtain", "cross_click"),
    ("weave", "scissor", "tunnel"),
    ("gate_rush", "ladder", "lattice", "pinwheel"),
    ("orbit", "iris", "scissor"),
    ("bloom", "rails", "liquid"),
    ("fan_scan", "tunnel", "iris", "cross_click"),
    ("star_chase", "star_strobe", "pinwheel", "lattice"),
    ("sweep", "rails", "iris", "curtain"),
)
LOGOS = {
    bar(2.55): "logo:knot_viewfinder",
    bar(23): "logo:knot_echo",
    bar(36.9): "logo:knot_badge",
    bar(64.48): "logo:knot_halo",
    bar(89.2): "logo:knot_diamond",
}
ANIMATIONS = {
    59.47: ("prog:animation_b:12", 65.66),
    192.55: ("prog:animation_a:6", 199.74),
}
ACCENTS = {12: "cross_click", 74: "star_strobe"}
BUILDS = {bar(10, 2.75): "scissor", bar(73, 1): "cross_click"}
HELD_WORDS = {172.41: 42, 218.42: 48, 241.58: 51}
CREDIT_TIMES = (263.4, 265.85, 268.5)
CREDIT_CARDS = ((CREDITS[0], CREDITS[1]), (CREDITS[2], CREDITS[3]), (TITLE.upper(),))
WIRE_SLACK = .1


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    table = [Slot((t - BAR0) / BAR, 2, "line", (None, 0), role=f"phrase {i + 1}")
             for i, (t, _) in enumerate(PHRASES)]
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line for _, section in sections for line in section]
    notes = assign(table, [(None, lines)], pinned)
    return table, notes


def slot_report(lyrics: str | None = None, words: bool = False) -> str:
    table, notes = slots(lyrics)
    rows = [f"{bar(slot.bar):6.2f} {slot.role:9} {where(bar(slot.bar))}"
            + (f" · {selected_word(i, slot.text) or ''}" if words else "")
            for i, slot in enumerate(table)]
    return "\n".join(rows + notes)


def selected_word(index: int, line: str | None) -> str | None:
    match = WORD_KEYS.get(index)
    return next((token for token in re.findall(r"\b[a-z]{3,11}\b", (line or "").lower())
                 if hashlib.sha256(token.encode()).hexdigest()[:16] == match), None)


def _section(at: float) -> int:
    return max(i for i, (n, _) in enumerate(SECTIONS) if i == 0 or bar(n) <= at + .01)


def _roof(at: float, k: int, palette: tuple, size: int) -> list:
    crown = icons.icon(ROOF, k, palette, size=size, each=len(palette) > 3)
    if k < 2 or k == 4:
        return crown
    rays = 8 if at < bar(PEAK) else 12
    return crown + motion.rays_round(rays, palette[-1], inner=258, outer=328)


class Score(motion.Score):
    def __init__(self, lyrics: str | None) -> None:
        super().__init__(G, bar)
        self.slots, self.notes = slots(lyrics)
        self.missed = []

    def pic(self, at, label, points, movement, *, text=None, **tags):
        room = self.room(at - WIRE_SLACK)
        points = motion.hard_fit(points, room) if room >= 16 else []
        if not points:
            self.missed.append(label)
            return
        self.picture(label, [(at, points)], movement, text=text, **tags)

    def list_at(self, at, label, scenes, *, optional=False, **tags):
        prev = self.last(at)
        cue = show.program(at, label, scenes)
        commands = cue.commands[:1] if prev is not None and show.is_program(prev) else cue.commands
        if prev is not None and at - show.cue_seconds(commands) - prev.at < motion.SEND_GAP + WIRE_SLACK:
            if not optional:
                self.missed.append(label)
            return
        self._add(cue, scenes=scenes, **tags)

    def beams_at(self, at, name, *, role=None, accent=False, optional=False, quick=False):
        section = _section(at)
        colors = PALETTES[section]
        k = int(max(0, round((at - BAR0) / G.beat))) % 8
        palette = motion.RAINBOW if section == 8 else tuple(PROGRAM_COLORS[c] for c in colors)
        primary, secondary = palette[k % len(palette)], palette[(k + 1) % len(palette)]
        if name == "beam":
            pattern = motion.beam(primary, k)
        elif name == "liquid":
            pattern = motion.liquid(primary, k)
        else:
            pattern = motion.PATTERNS[name](primary, secondary, k)
        # Between swells alternate cuts across the whole room, using one
        # quarter note as the sustained beam and the others for moving lines.
        if len(pattern) < 7:
            support = motion.rails(secondary, primary, k + 1) if section in (1, 9) else motion.scissor(secondary, primary, k + 1)
            pattern = [step for pair in zip(pattern * 8, support * 8) for step in pair][:8]
        pattern = motion.busy(pattern[:7], ("twist", "pump", "flip")[k % 3])
        if section == 8:
            pattern = motion.rainbow(lambda *_: pattern, k)
        if accent:
            pattern = motion.strobe(pattern[:8], every=3)
        counts = (8, 4) if optional or accent else (14, 8, 4)
        for count in counts:
            scenes = G.fit(pattern[:count], 2 if accent or quick else 4)
            size = len(self.cues)
            self.list_at(at, f"{'Accent' if accent else 'Beams'} · {name}", scenes,
                         optional=True, role=role, line_look=name, accent=accent)
            if len(self.cues) != size:
                return
        if not optional:
            self.missed.append(f"{where(at)} · {name}")

    def look_at(self, at, look):
        from ..library import get
        item = get(look)
        beats = (ANIMATIONS[at][1] - at) / G.beat if at in ANIMATIONS else 4
        step = item.steps(grid=G, beats=beats)[0]
        if step.scenes is not None:
            self.list_at(at, look, step.scenes, look=look, builtin=True)
        else:
            points = [[x, y, motion.C["yellow" if color == motion.C["white"] else "white"] if color else 0, *rest]
                      for x, y, color, *rest in step.points]
            self.pic(at, look, points, {8: 176, 11: 132}, look=look)

    def sung(self, i, name):
        at = PHRASES[i][0]
        role = self.slots[i].role
        section = _section(at)
        palette = PALETTES[section]
        if at in ANIMATIONS:
            self.look_at(at, ANIMATIONS[at][0])
            self.cues[-1].role = role
            return
        if name is None:
            effect = PROGRAMS[section][i % len(PROGRAMS[section])]
            self.beams_at(at, effect, role=role)
            return
        word = None if i in HELD_WORDS.values() else selected_word(i, self.slots[i].text)
        room = self.room(at - WIRE_SLACK)
        font = FONTS[i % len(FONTS)]
        if word and not motion.readable(word, font, min(70, room - 30)):
            word = None
        phase = (0 if at < bar(12) else 1 if at < bar(52) else 2 if at < bar(PEAK)
                 else 3 if at < bar(82) else 4)
        size = 240 if word is None else 118
        y = 0 if word is None else 104
        if name == ROOF:
            points = _roof(at, phase, palette, min(310, size + 26))
        else:
            points = icons.icon(name, i % icons.ICONS[name].steps, palette, size=size, y=y,
                                mirror=i % 4 == 3, each=section == 8)
        if word:
            ink = motion.lettering(word, font, "white", 112, y=-136, width=235, budget=min(70, room - 30))
            points = motion.hard_fit(points, room - len(ink)) + ink
        if word:
            points += motion.sheets((-264, 286), palette[-1])
        elif name != ROOF or phase < 2:
            points += motion.rays_round(5 if section < 6 else 8, palette[-1], inner=165, outer=320)
        if word:
            how = {11: 196}
        elif name == ROOF:
            how = {8: 142, 11: 182}
        else:
            how = ({11: 228}, {8: 148, 11: 190}, {6: 133, 11: 165})[i % 3]
        if section == 8 and not word:
            how = {6: 159, 11: 195}
        self.pic(at, f"Vocal picture {i + 1}", points, how, text=word, role=role, names=(name,))

    def held(self, at, index):
        word = selected_word(index, self.slots[index].text)
        palette = PALETTES[_section(at)]
        variant = list(HELD_WORDS).index(at)
        k, y = ((2, 139), (3, 103), (4, -155))[variant]
        points = icons.icon(ROOF, k, palette, size=(133, 152, 175)[variant], y=y,
                            each=len(palette) > 3)
        word_y = (-57, -100, 56)[variant]
        if word:
            points += motion.lettering(word, FONTS[variant % 2], ("cyan", "white", "gold")[variant],
                                       (150, 180, 145)[variant], y=word_y, width=246, budget=58)
        else:
            points += icons.icon("wings", k % icons.ICONS["wings"].steps, palette, size=125, y=word_y)
        if variant == 0:
            points += motion.sheets((-251,), "cyan")
        elif variant == 1:
            points += motion.rays_round(10, "purple", inner=272, outer=324)
        else:
            points += motion.sheets((-250,), "purple")
        self.pic(at, "Held phrase · open gable", points, {11: 152}, text=word, names=(ROOF,))

    def credit(self, at, names):
        points = motion.stacked(list(names), "Futural", "champagne", budget=126, scale=.93)
        self.pic(at, "Artist credits" if len(names) > 1 else "Title credit", points, {11: 36}, credit=True)


def score(lyrics: str | None = None) -> Score:
    scored = Score(lyrics)
    timeline = {at: ("vocal", i, icon) for i, (at, icon) in enumerate(PHRASES)}
    timeline.update({at: ("look", look) for at, look in LOGOS.items()})
    timeline.update({at: ("held", index) for at, index in HELD_WORDS.items()})
    timeline.update({at: ("credit", names) for at, names in zip(CREDIT_TIMES, CREDIT_CARDS)})
    timeline.update({at: ("riser", pattern) for at, pattern in BUILDS.items()})
    timeline[0] = ("beams", "beam")
    timeline[bar(HAZE_BARS[0])] = ("beams", "scissor")
    timeline[bar(12) - 1.12] = ("dark", "Bass pickup")
    timeline[bar(74) - 1.12] = ("dark", "Crest pickup")
    timeline[270.85] = ("dark", "End")
    for n, pattern in ACCENTS.items():
        timeline[bar(n)] = ("accent", pattern)
    for n, k, size in ((28.0, 1, 238), (44.65, 2, 263), (52.7, 2, 269),
                       (75.05, 3, 316), (82.8, 4, 278)):
        timeline[bar(n)] = ("gable", k, size)

    timeline[bar(77.45)] = ("guitar",)

    for at, (kind, *args) in sorted(timeline.items()):
        prior = scored.cues[-1] if scored.cues else None
        if prior and not getattr(prior, "builtin", False) and not getattr(prior, "credit", False):
            # Use half beats between the composed phrases. Keep enough room
            # for the next drawing to arrive, and let built-in animations run.
            section = _section(prior.at + 1.2)
            quick = section in (2, 4, 7, 8)
            every = G.beat * (2 if quick else 3)
            reserve = 1.22 if quick else 1.6
            if at - prior.at >= (2.64 if quick else 3.85):
                snap = 16 if quick else 8
                moment = bar(round((prior.at + 1.36 - BAR0) / BAR * snap) / snap)
                while moment <= at - reserve:
                    family = PROGRAMS[_section(moment)]
                    name = family[int(round((moment - BAR0) / G.beat)) % len(family)]
                    scored.beams_at(moment, name, optional=True, quick=quick)
                    moment += every
        if kind == "vocal":
            scored.sung(*args)
        elif kind == "look":
            scored.look_at(at, *args)
        elif kind == "held":
            scored.held(at, *args)
        elif kind == "credit":
            scored.credit(at, *args)
        elif kind == "dark":
            scored.dark(at, *args)
        elif kind == "riser":
            a, b = (PROGRAM_COLORS[c] for c in PALETTES[_section(at)][:2])
            specs = motion.PATTERNS[args[0]](a, b, 0)
            scenes = G.fit(motion.strobe(motion.busy(specs), every=3), 2)
            scored.list_at(at, f"Roof seam · {args[0]}", scenes)
        elif kind == "guitar":
            palette = PALETTES[_section(at)]
            points = icons.icon(GUITAR, 2, palette, size=280, each=True)
            points += motion.rays_round(11, "cyan", inner=237, outer=323)
            scored.pic(at, "Guitar crest · offset guitar", points, {6: 150, 11: 196}, names=(GUITAR,))
        elif kind == "gable":
            k, size = args
            palette = PALETTES[_section(at)]
            scored.pic(at, "Gable opens" if k < 4 else "Gable rests",
                       _roof(at, k, palette, size), {8: 189, 11: 161}, names=(ROOF,))
        else:
            scored.beams_at(at, args[0], accent=kind == "accent")
    return scored


def cues(lyrics: str | None = None) -> list[show.Cue]:
    return show.build(show.chain(score(lyrics).cues))


def picture_report(lyrics: str | None = None) -> str:
    return "\n".join(f"{cue.at:6.2f} {cue.role} · {cue.label}"
                     for cue in cues(lyrics) if getattr(cue, "role", None))
