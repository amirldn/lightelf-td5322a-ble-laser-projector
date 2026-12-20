"""A printing press comes to life under the bass.

Local Take Care (Deluxe) explicit edition, 235.987 s. The analyser's 151.996
BPM result measures double-time. The kick fit gives 76.002 BPM; bass attacks around 63.20,
138.97 and 189.49 s select the 0.025 s downbeat phase.

Bars 0–4  | Blue registration beams turn into the outline of a front page.
Bars 4–12 | Ice-white print. Reflections, a toast and a fall interrupt the copy.
Bars 12–20 | White ink and copper edges. The press warms up as the verse turns.
Bars 20–28 | First edition. A flash opens to a single unfolded newspaper.
Bars 28–32 | Copies stack in the delivery lane. Neon sides catch the pictures.
Bars 32–44 | Night desk in purple and blue. Clock, empty room, screen and money.
Bars 44–52 | Second edition. The spread pans across the wall in white and cyan.
Bars 52–56 | Full-scale lightning, then mint and white ticks over the receding bass.
Bars 56–60 | A flipping calendar and a copper climb out of the drum break.
Bars 60–64 | Final edition. The only rainbow hit releases three fanned pages.
Bars 64–72 | Blue and then white beams sweep empty print lanes through the haze.
Bars 72–end | Fold the paper back to the starting outline. Artist, then title.

Vocal landmarks are phrase estimates from the local onset envelope and meter.
They carry no claim of phoneme alignment. The five runtime text placements
mark repeated hook phrases plus the echoed clock phrase.
"""

from hashlib import sha256
from math import floor
from pathlib import Path
import random
import re

from lightelf import show

from .. import icons, motion
from ..lyrics import parse_lyrics

TITLE = "Headlines"
ARTIST = "Drake"
AUDIO = "music/headlines.mp3"
LYRICS = Path(__file__).resolve().parents[2] / "music" / "headlines-lyrics.txt"
DURATION = 235.987
BPM = 76.002
BAR0 = .025
BAR = 240 / BPM
GRID = motion.Grid(BPM)
BLACKOUT = .72
DROPS = (20, 44, 60)
PEAK = DROPS[-1]
SECTIONS = [(0, "registration"), (4, "first verse"), (12, "warm press"),
            (20, "first edition"), (28, "delivery lane"), (32, "night desk"),
            (44, "second edition"), (52, "builtin lightning"), (54, "echo desk"),
            (56, "builtin calendar"), (58, "press reset"), (60, "final edition"),
            (64, "empty print lanes"), (72, "fold"), (72.85, "credits")]
BUILTINS = {52: "prog:animation_a:15", 56: "prog:animation_a:12"}
LOGOS = {2.5: "logo:knot_viewfinder", 10.7: "logo:knot_echo",
         30.5: "logo:knot_diamond", 50.9: "logo:knot_pair"}
HAZE = ("haze:harp_sweep", "haze:three_planes", "haze:rolling_swell",
        "haze:triangle_corridor", "haze:portal", "haze:gateway",
        "haze:corkscrew", "haze:laser_harp")
PRESS = ("seq:blade", "seq:square_dance", "seq:crackle", "seq:seconds_ring",
         "seq:octagon_gate", "seq:cross_to_star", "seq:firework", "seq:pulse_grid")
PALETTES = {0: ("blue", "cyan"), 4: ("white", "cyan"),
            12: ("white", "red"), 20: ("white", "yellow"),
            28: ("purple", "cyan"), 32: ("purple", "white"),
            44: ("white", "cyan"), 52: ("green", "white"),
            58: ("red", "yellow"), 60: ("white", "purple"),
            64: ("cyan", "blue"), 68: ("white", "cyan")}

PAPER = "headlines_front_page"


def page(step):
    """A folded corner, masthead, inset photograph and two columns of copy."""
    fold = 34 if step % 2 else 23
    return [
        (0, [[-77, -92], [-77, 92], [80-fold, 92], [80, 92-fold], [80, -92], [-77, -92]]),
        (1, [[80-fold, 92], [80-fold, 92-fold], [80, 92-fold]]),
        (1, [[-54, 60], [30, 60]]),
        (0, [[-54, 41], [57, 41], [57, -12], [-54, -12], [-54, 41]]),
        (1, [[-45, -6], [-20, 19], [-4, 2], [17, 23], [48, -5]]),
        (1, [[-54, -35], [-7, -35]]), (1, [[-54, -59], [-7, -59]]),
        (1, [[11, -35], [56, -35]]), (1, [[11, -59], [56, -59]]),
    ]


icons.add({PAPER: icons.Icon(page, 2, {6: 158}, "a newspaper with a turning corner")},
          {PAPER: (3, {"media", "story", "paper"})})


def bar(n, beat=0):
    return BAR0 + BAR * (n + beat / 4)


def where(t):
    n = floor((t - BAR0) / BAR + 1e-7)
    section = next((label for first, label in reversed(SECTIONS) if t >= bar(first)), SECTIONS[0][1])
    return f"bar {n} / {section}"


# Landmark seconds from the local edition. The corresponding page number is
# derived from order. A picture or built-in holds across adjacent responses.
PHRASES = (
    (12.19, "sparkles"), (14.362, "mirror_ball"), (15.999, "scales"),
    (17.543, "champagne"), (19.075, "air_bubbles"), (22.221, "way_out"),
    (24.996, "wristwatch"), (28.386, "slump"), (32.287, "rescue"),
    (35.225, "magnifier"), (37.76, "shirt"), (40.821, "warning"),
    (44.38, "shadow"), (47.48, "hand"), (50.63, "rope"),
    (53.812, "cash"), (57.562, "handshake"), (60.11, PAPER),
    (64.412, PAPER), (67.384, "polaroid"), (70.586, PAPER), (73.747, "eyes"),
    (76.61, "stairway"), (78.12, "bolt"), (79.076, "crossroads"),
    (82.55, "megaphone"), (85.82, PAPER),
    (88.57, "cash"), (91.765, "room"), (94.79, "wall_clock"),
    (97.133, "hand_mirror"), (100.38, "eyes"), (101.96, "alarm_clock"),
    (104.107, "check"), (105.523, "question"), (107.474, "scales"),
    (110.46, "ear"), (114.107, "television"), (117.121, "crossroads"),
    (120.349, "coin"), (123.495, "crown"), (126.541, "warning"),
    (129.95, "microphone"), (133.43, "record"),
    (140.202, PAPER), (143.372, "polaroid"), (146.378, PAPER), (149.537, "eyes"),
    (151.22, "stairway"), (153.217, "bolt"), (154.865, "crossroads"),
    (157.71, "megaphone"), (159.184, PAPER),
    (164.25, "lightning"), (170.82, "thinking_head"), (171.7, "wall_clock"),
    (174.7, "wristwatch"), (179.55, "clock"),
    (191.31, PAPER), (194.72, "polaroid"), (197.9, PAPER),
)
# Alternate treatments keep repeats tied to the same visual family.
PICTURE_ALIASES = {"shadow": "person", "check": "flag"}
BUILTIN_PHRASES = {54: 52, 58: 56}
WORD_CLIPS = {
    20: (1, "cd1bb3012bcfaa0c50e9"), 21: (1, "cd1bb3012bcfaa0c50e9"),
    46: (1, "cd1bb3012bcfaa0c50e9"), 47: (1, "cd1bb3012bcfaa0c50e9"),
    57: (0, "336074805fc853987abe"),
}


def lyrics_source():
    return LYRICS.read_text(encoding="utf-8") if LYRICS.is_file() else ""


def captions(source):
    sections, _ = parse_lyrics(source)
    rows = [line.text for _, lines in sections for line in lines]
    if len(rows) != len(PHRASES):
        return {}
    result = {}
    for index, (position, signature) in WORD_CLIPS.items():
        words = re.findall(r"[A-Za-z]+", rows[index - 1])
        if position < len(words):
            word = words[position].lower()
            if sha256(word.encode()).hexdigest()[:20] == signature:
                result[index] = word.upper()
    return result


def slot_report(lyrics=None, words=False):
    """Phrase and picture index for private review without quoting the lyrics."""
    accent = captions(lyrics_source() if lyrics is None else lyrics) if words else {}
    return "\n".join(f"{at:7.3f}  phrase {index:02d}  {icon}"
                     + (f"  {accent[index]}" if index in accent else "")
                     for index, (at, icon) in enumerate(PHRASES, 1))


def palette(at):
    return next(colors for n, colors in reversed(PALETTES.items()) if at >= bar(n) - 1e-7)


def press_layout(edition, colors):
    if not edition:
        return icons.icon(PAPER, 0, colors, 248)
    row = icons.icon(PAPER, edition, colors, (0, 298, 233, 205)[edition])
    if edition >= 2:
        row += icons.render([(1, [[-64, -70], [-94, -62], [-94, 49], [-75, 58]])],
                            colors, size=285)
    if edition == 3:
        row += icons.render([(1, [[64, -70], [100, -60], [100, 57], [77, 66]])],
                            colors, size=294)
    return row


def rules(colors, k):
    """Margin lines leave the subject and the caption baseline clear."""
    return icons.render([(0, [[-319, 296], [-140 + (k % 4) * 55, 296]]),
                         (1, [[132 - (k % 4) * 49, -287], [319, -287]])], colors, size=100)


class Score(motion.Score):
    def __init__(self, words):
        super().__init__(GRID, bar, BLACKOUT)
        self.words = words
        self.missed = []

    def pic(self, at, label, points, move, phrase=None, text=None):
        before = self.last(at)
        reserve = .49 if before and show.is_program(before) else .12
        room = min(156, self.room(at - reserve))
        if room < 20:
            self.missed.append(label)
            return
        points = motion.hard_fit(points, room)
        return self.picture(label, [(at, points)], move, text=text, phrase=phrase)

    def vocal(self, index, at, icon):
        colors = palette(at)
        word = self.words.get(index)
        if word:
            # A high illustration with an open caption lane underneath.
            y = -143 if index % 2 else -155
            lettering = motion.lettering(word, scheme="white", height=122, y=y, width=253, budget=44)
            image = icons.icon(icon, index, colors, 135, y=102, mirror=index % 3 == 0)
            points = lettering + image
        elif index in (19, 45, 59):
            edition = (19, 45, 59).index(index) + 1
            points = press_layout(edition, colors)
        else:
            points = icons.icon(icon, index, colors, 222 if index % 3 else 260,
                                mirror=index % 2 == 0) + rules(colors, index)
        move = {11: 32} if word else {8: 185 + 11 * (index % 4), 11: 58}
        self.pic(at, f"vocal phrase {index:02d} / {icon}", points, move, index, word)

    def still(self, n, name):
        from .. import library

        for cue in library.get(name).cues(bar(n), hold=2 * BAR):
            self._add(cue, look=name)

    def hit(self, n, edition):
        accent = (motion.DASH_RING, motion.IRIS, motion.SAW_RING)[edition - 1]
        lead = motion.spec(motion.DASH_RING, "arcs", color=motion.WHITE, zoom=178, rotate=180)
        self.riser(n - .60, "press acceleration", lambda _: lead, beats=1.50)
        blackout_bar = n - BLACKOUT / BAR
        blackout = self.beams(blackout_bar, f"blackout before bar {n}", [motion.OFF])
        blackout.dark_drop = n
        flash = motion.spec(accent, "arcs", color=motion.OWN if n == PEAK else motion.WHITE,
                            flow=217 if n == PEAK else 0, zoom=206, rotate=201)
        cue = self.beams(n, "press flash", [flash])
        cue.drop = n

    def haze(self, n, look):
        from .. import library

        step = library.get(look).steps(colors=palette(bar(n)), k=n)[0]
        move = {i: value for i, value in step.motion.items() if i != 5}
        move[6] = 150 + 6 * (n % 4)
        cue = self.pic(bar(n), look, step.points, move)
        if cue:
            cue.look = look

    def line(self, at, look, k, end, fast=False):
        from .. import library

        duration = end - at
        step = library.get(look).steps(grid=GRID, beats=duration / GRID.beat, colors=palette(at), k=k)[0]
        # Restore the launch scene before refitting the Program list to this gap.
        ordered = step.scenes[1:] + step.scenes[:1]
        specs = [(scene.group, scene.picture, scene.channels) for scene in ordered][:8]
        if fast:
            specs = motion.busy(specs, "twist")
            specs = [
                (group, picture, {**channels, "rotate": 199, "zoom": 190})
                if i % 4 == 0 and group in ("lines", "arcs") else (group, picture, channels)
                for i, (group, picture, channels) in enumerate(specs)
            ]
            specs = motion.strobe(specs, 2)
        cue = self.fill((at - BAR0) / BAR, look, specs[:12 if fast else 8], duration / GRID.beat)
        if cue is not None:
            cue.look = look
        return cue


def score(lyrics=None):
    from .. import library

    s = Score(captions(lyrics_source() if lyrics is None else lyrics))
    for n, name in BUILTINS.items():
        s.still(n, name)
    s.beams(0, "registration scan", motion.beam(motion.BLUE, motion.CYAN)[:4], beats=1.6)
    s.pic(1.31, "registration sheet", press_layout(0, ("blue", "cyan")), {8: 148})
    for n, name in LOGOS.items():
        step = library.get(name).steps(colors=palette(bar(n)))[0]
        cue = s.pic(bar(n), name, step.points, {8: 154})
        if cue:
            cue.look = name
    for edition, n in enumerate(DROPS, 1):
        s.hit(n, edition)
    for index, (at, icon) in enumerate(PHRASES, 1):
        if index in BUILTIN_PHRASES:
            continue
        s.vocal(index, at, PICTURE_ALIASES.get(icon, icon))
    for n, name in enumerate(HAZE, 64):
        s.haze(n, name)
    s.pic(bar(72.24), "press folds away", press_layout(0, ("white", "cyan")), {8: 165})
    for n, label, name in ((72.85, "artist credit", ARTIST), (73.85, "title credit", TITLE)):
        s.pic(bar(n), label, motion.lettering(name.upper(), "Futural", "white", height=155, width=309,
                                            budget=120), {11: 18}, text=name)

    # Fit line lists in the space between illustrations and accent sends. A
    # built-in takes a two-bar slot, as it animates by itself on the projector.
    rng = random.Random("headlines")
    haze_drops = {n for n in DROPS if rng.random() < 1/3}
    accents = sorted(s.cues, key=lambda cue: cue.at)
    for k, (before, after) in enumerate(zip([None, *accents], accents)):
        if before and (hasattr(before, "dark_drop") or before.label == "artist credit"):
            continue
        start = before.at if before else 0
        if before and getattr(before, "look", None) in BUILTINS.values():
            start += before.hold
        end = show.encode(after, draw_mode_switch=True).send_start
        if end - start < 1.3:
            continue
        interval = 1.56 if end - start >= 2.9 else end - start
        if before and getattr(before, "look", None) in BUILTINS.values():
            at = start
        else:
            at = start + 1.13 if before else .05
        while at <= end - .43:
            n = max(0, int((at - BAR0) / BAR))
            fast = n < 64
            hazy = n >= 64 or any(drop <= n < drop + 2 for drop in haze_drops)
            if hazy:
                look = "seq:fan_build" if k % 2 else "seq:cone_breath"
            else:
                look = PRESS[(n + k) % len(PRESS)]
            s.line(at, look, n + k, min(at + interval, after.at), fast)
            at += interval
            k += 1
    return s


def cues(lyrics=None):
    result = score(lyrics)
    if result.missed:
        raise show.ShowError("Headlines cues did not fit: " + ", ".join(result.missed))
    return show.build(show.chain(result.cues))
