"""Last screening.

Kicks fit 188.106 half-beats/min. The loop repeats at 102.06 s (40 bars),
199.03 (78) and 341.9 (134). Phase from the first bass attack at 14.2
and the returns around 109, 313 and 341. Dense verse pickups are estimates.

 0–4     empty purple cinema. The canopy lights up one tier at a time.
 5–16    first gold flash, billing in plain single-stroke caps, then a dancer.
17–40    guest verse, cyan dressing room through red arithmetic and a stalled reel.
41–60    rewind into the spiritual turn, palms and a second, colder billing.
61–84    night drive. Eight bars of uninterrupted aerial light on the freeway.
85–113   traffic panic in red, a wreck, then the marquee fills with gold.
114–128  triptych in lights, stuttering shutter and a flying cash register.
129–141  the sample floats away. One spectrum premiere at 133, final calls,
         then the empty sign returns under a single star. Both performers and the title close.

The same notched silhouette frames the projected mark and the stage lamps.
"""

import hashlib
import re
from pathlib import Path

from lightelf import show
from .. import brand, icons, motion
from ..lyrics import parse_lyrics

SLUG = Path(__file__).stem.replace("_", "-")
TITLE = SLUG.title().replace("-", " ").removesuffix("La") + "LA"
ARTIST = "Kanye West, Kendrick Lamar"
AUDIO = f"music/{SLUG}.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / f"music/{SLUG}-lyrics.txt"
DURATION, BPM, BAR0 = 374.413, 94.053, 1.53
G = motion.Grid(BPM)
BAR = 4 * G.beat
DROPS = (5, 42, 122, 133)
PEAK = 133
SECTIONS = [
    (0, "foyer"),
    (5, "first lights"),
    (14, "builtin dancer"),
    (16, "guest entrance"),
    (29, "press pit"),
    (42, "second reel"),
    (50, "builtin palms"),
    (52, "second billing"),
    (61, "night drive"),
    (69, "freeway haze"),
    (77, "broadcast"),
    (85, "traffic"),
    (101, "collision"),
    (114, "triptych"),
    (122, "windfall"),
    (129, "sample"),
    (133, "premiere"),
    (139, "closing"),
    (142, "credits"),
]
BUILTINS = {14: "prog:animation_b:8", 50: "prog:animation_a:35"}
LOGOS = {
    3: "knot_viewfinder",
    24: "knot_echo",
    53: "knot_pair",
    84: "knot_target",
    113: "knot_diamond",
    141: "knot_halo",
}


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * G.beat


def where(seconds):
    n = (seconds - BAR0) / BAR
    section = next((v for k, v in reversed(SECTIONS) if n + 1e-6 >= k), "foyer")
    return f"bar {n:.2f} | {section}"


def lyrics_source():
    return LYRICS_FILE.read_text() if LYRICS_FILE.exists() else ""


# Bar, parsed row, token slice and digest of the entire approved row.
BILLING = {
    9.25: (6, 0, 2, "bb327b018ec1c1fe"),
    10: (7, 0, 2, "9e1a299b2e9e5aa7"),
    11.25: (8, 2, 3, "bb327b018ec1c1fe"),
    12: (9, 0, 1, "9e1a299b2e9e5aa7"),
    17.375: (14, 5, 7, "362bdd616716f561"),
    29: (26, 0, 1, "2c37e3eff906ec94"),
    36.375: (34, -3, None, "9e6356676b65c035"),
    43.25: (41, 4, 6, "032011853e621f71"),
    57: (55, 0, 1, "677a74519865ffb9"),
    58: (56, 0, 2, "bb327b018ec1c1fe"),
    59: (57, 0, 1, "d02934a901d5a7a4"),
    61: (58, 0, 2, "3acf79999fef7551"),
    86: (85, 2, 3, "448a71d07f99d911"),
    91.375: (90, -1, None, "a38a6bb49d110021"),
    100.375: (99, -3, -1, "6720f15ace029c29"),
    108.25: (107, 3, 4, "879af445893c9d6f"),
    109: (108, 0, 1, "60f791070a358572"),
    115.25: (114, 3, 4, "e3610a909e70256e"),
    116.25: (115, 3, 4, "34786e302d2c99b4"),
    117.25: (116, 3, 4, "95a78fb563a14db8"),
    120: (119, 0, 1, "3bf78e192a3ee3f8"),
    125: (124, 0, 2, "a52c8012d4a73e7c"),
    135: (132, 0, 2, "bb327b018ec1c1fe"),
    136: (133, 0, 2, "9e1a299b2e9e5aa7"),
    137.25: (134, 2, 3, "bb327b018ec1c1fe"),
    138: (135, 0, 1, "9e1a299b2e9e5aa7"),
}


def selected(lyrics=None):
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    rows = [line.text or "" for _, group in sections for line in group]
    result = {}
    for n, (i, start, stop, digest) in BILLING.items():
        if i < len(rows) and hashlib.sha256(rows[i].encode()).hexdigest()[:16] == digest:
            result[n] = " ".join(re.findall("[A-Z0-9]+", rows[i].upper())[start:stop])
    return result


def slot_report(lyrics=None, words=False):
    hits = selected(lyrics)
    return "\n".join(f"{bar(n):7.2f}s {where(bar(n))} | {'type' if n in hits else 'art'}" for n in BILLING)


def marquee(k):
    """Stepped Art Deco canopy and alternating banks of footlights."""
    h = 40 + 10 * (k % 4)
    top = [
        (-97, h - 20),
        (-61, h - 20),
        (-61, h - 10),
        (-36, h - 10),
        (-36, h),
        (36, h),
        (36, h - 10),
        (61, h - 10),
        (61, h - 20),
        (97, h - 20),
    ]
    parts = [(0, top + [(x, -y) for x, y in reversed(top)] + [top[0]])]
    for side in (-1, 1):
        for x in range(-80, 81, 32):
            y = side * (h - 31 + 10 * (abs(x) <= 60) + 10 * (abs(x) <= 36))
            parts.append((1 + ((x // 32 + k) % 2), [(x - 4, y), (x + 4, y)]))
    return parts


icons.add(
    {"theatre_marquee": icons.Icon(marquee, 4, {11: 75}, "stepped cinema sign with chasing bulbs")},
    {"theatre_marquee": (3, {"city", "party"})},
)

VIOLET = ("purple", "cyan", "white")
AMBER = ("yellow", "red", "white")
ICE = ("cyan", "blue", "white")
STOP = ("red", "purple", "white")
PALETTES = [
    (0, VIOLET),
    (5, AMBER),
    (17, ICE),
    (29, STOP),
    (42, AMBER),
    (52, VIOLET),
    (61, ICE),
    (77, VIOLET),
    (85, STOP),
    (101, ICE),
    (108, STOP),
    (111, AMBER),
    (119, STOP),
    (122, AMBER),
    (129, VIOLET),
    (133, icons.PALETTE),
    (135, AMBER),
    (139, VIOLET),
]
HAZE = (
    "liquid_sky",
    "scissor_planes",
    "laser_harp",
    "harp_sweep",
    "three_planes",
    "gateway",
    "triangle_corridor",
    "corkscrew",
)
LINES = {
    2: "geo:rose_4",
    8: "geo:star_7_3",
    27: "geo:infinity_flip",
    38: "geo:spiral_melt",
    60: "geo:horizon_grid_run",
    96: "geo:moire_flip",
    105: "geo:trefoil",
    112: "geo:gem",
    130: "haze:rolling_swell",
    134: "haze:helix_storm",
}
# Consecutive bars, with a dash for an interlude or a projector animation.
STORY = {
    0: "theatre_marquee note - - - - suitcase shooting_star -",
    9: "palm lips crowd hands theatre_marquee - - dancer",
    17: "sunglasses bed heart car_front couple hand_mirror rope - pin dinner_plate digital_clock cocktail",
    29: "smoke_plume microphone exposure_camera shield heart airliner handbag scales flame crown repeat dizzy -",
    42: "- open_book praying temple hands people champagne coin - - crowd - microphone smartphone eyes ghost",
    58: "moon hands - road speedometer wristwatch baseball suitcase cash speaker crown",
    77: "parent_and_child heart_in_hands people pin television record decks -",
    85: "road eyes smartphone thinking_head note steering_wheel warning parent_and_child shield crosshair question car_front",
    97: "handshake megaphone cloud arrow race_car dice microphone open_book - car_front wristwatch bolt shock jacket",
    111: "people - - gem record television house door turbine bolt - - arrow bed cash gold_bar heart padlock",
    129: "heart - record - - - palm_sunset heart_in_hands mirror_ball praying shooting_star theatre_marquee -",
}


def lettering(word, color, budget, y, height):
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    return motion.lettering(word, scheme=scheme, height=height, y=y, width=305, budget=budget)


class Score(motion.Score):
    def __init__(self, lyrics):
        super().__init__(G, bar, 0.98)
        self.words = selected(lyrics)
        self.missed = []

    def art(self, n, label, pts, move, text=None):
        room = self.room(bar(n) - 0.06)
        if len(pts) > room:
            self.missed.append((n, label, len(pts), room))
        return self.frame(n, label, pts, move, text=text)

    def look(self, n, name, colors, beats=4):
        from .. import library

        step = library.get(name).steps(grid=G, beats=beats, colors=colors, k=int(n) % 3)[0]
        if step.scenes:
            cue = self._add(show.program(bar(n), name, step.scenes), scenes=step.scenes)
        else:
            move = {i: v for i, v in step.motion.items() if i != 5}
            move.setdefault(8, 158)
            cue = self.art(n, name, step.points, move)
        cue.look = name

    def chase(self, n, colors, beats=2):
        k = int(n * 2)
        pattern = (
            motion.fan_scan,
            motion.iris,
            motion.gate_rush,
            motion.weave,
            motion.star_chase,
            motion.curtain,
            motion.pinwheel,
            motion.rails,
            motion.ladder,
            motion.orbit,
            motion.scissor,
        )[k % 11]
        tint = {"purple": motion.VIOLET, "yellow": motion.GOLD, "red": motion.RED, "cyan": motion.CYAN}[colors[0]]
        specs = pattern(tint, motion.WHITE, k % 3)
        self.beams(n, "shutters / " + pattern.__name__, (specs * 3)[:10], beats)

    def sign(self, n, level, colors):
        pts = icons.icon("theatre_marquee", level, colors, 323)
        pts += brand.knot("white", 112 + level * 31, budget=40)
        pts += motion.radial(7 + level * 5, colors, inner=260, outer=332, turn=11 * level)
        self.art(n, f"canopy / tier {level}", pts, {8: 150 + level * 9, 11: 88})

    def feature(self, n, name, colors):
        k = int(n) % 4
        word = self.words.get(n)
        if word:
            # Separate vertical bands leave open air between type and drawing.
            pts = icons.icon(name, k, colors, 122, y=166, mirror=k == 1)
            pts = motion.hard_fit(pts, min(44, self.room(bar(n) - 0.06) - 52))
            ink = "white" if k % 2 or n >= 136 else colors[0]
            pts += lettering(word, ink, self.room(bar(n) - 0.06) - len(pts), -125, 160)
            self.art(n, "billing / illustration", pts, {11: 43}, word)
        else:
            pts = icons.icon(name, k, colors, 252, mirror=k == 1)
            pts += motion.radial(8 + k * 2, colors, inner=275, outer=332, turn=13 * k)
            label = "billing / illustration" if n in BILLING else "reel / " + name
            self.art(n, label, motion.hard_fit(pts, self.room(bar(n) - 0.06)), {8: 166 + 9 * k, 11: 95})


def score(lyrics=None):
    s = Score(lyrics)
    pictures = {start + i: name.lower() for start, row in STORY.items() for i, name in enumerate(row.split())}
    pickups = {int(n): n for n in BILLING}
    for n in range(142):
        colors = next(c for start, c in reversed(PALETTES) if start <= n)
        if n + 1 in DROPS:
            flash = motion.spec(motion.STAR5, color=motion.WHITE, rotate=210, zoom=180)
            s.riser(n, "shutter accelerates", lambda i: flash, beats=2.4)
            s.dark(bar(n + 1) - s.blackout, "curtain")
        elif n in DROPS:
            level = DROPS.index(n)
            s.beams(
                n,
                "house lights",
                [motion.spec(motion.STAR8, color=motion.WHITE, rotate=176 + level * 20, zoom=211)],
            )
            s.sign(n + 0.65, level, colors)
        elif n in BUILTINS:
            s.look(n, BUILTINS[n], colors, 8)
        elif n - 1 in BUILTINS:
            continue
        elif n in LOGOS:
            s.look(n, "logo:" + LOGOS[n], colors)
            if n not in (3, 141):
                s.chase(n + 0.5, colors)
        elif 69 <= n < 77:
            s.look(n, "haze:" + HAZE[n - 69], colors)
            s.chase(n + 0.5, colors)
        elif n in LINES:
            s.look(n, LINES[n], colors)
            if n not in (2, 112):
                s.chase(n + 0.5, colors)
        else:
            t = pickups.get(n, n)
            s.feature(t, pictures[n], colors)
            if t == n and n + 1 not in LOGOS and n + 1 not in LINES and n + 2 not in DROPS:
                s.chase(n + 0.5, colors)
    for n, title in zip((142, 143, 144), [*ARTIST.upper().split(", "), TITLE.upper()]):
        if n == 144:
            pts = lettering(title[:7], "yellow", 64, 110, 138) + lettering(title[8:], "white", 96, -104, 133)
        else:
            pts = lettering(title, "white", 142, 0, 176) + motion.sheets((-196, 196), "purple")
        s.art(n, "credits", pts, {11: 41}, title)
    s.dark(DURATION - 0.25, "end")
    return s


def cues(lyrics=None):
    s = score(lyrics)
    if s.missed:
        raise show.ShowError(str(s.missed))
    return show.build(show.chain(s.cues))
