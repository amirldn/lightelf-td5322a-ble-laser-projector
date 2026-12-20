"""Not Like Us — Kendrick Lamar. A lowrider at dusk, in chrome and neon.

The 274.192 s single, at 101 BPM from 0.011 s (tools.beatgrid agrees with the
analysis). The bass returns at bars 3, 13, 31, 69 and 91. Subtracting the
median four-bar backing spectrum exposes the vocal pickups. The two four-bar
hooks match almost exactly, down to the half-bar of space before each call.
Inside a dense verse, syllables are approximate to a quarter beat.

   0–2   A glint on a wheel, a whisper and the first turn of the ignition.
   3–16  Verse one in tail-light red and chrome. The rim becomes a basketball,
         then a lowrider. The front suspension kicks up on the bass return.
  17–24  Headlights in haze only. A sheet splits into lanes and the lanes weave.
  25–30  Two clipped five-hit figures, a keyboard, then the strings hang.
  31–34  Gold hook. The title on a licence plate, the car hops and lands.
  35–68  Verse two in violet and aqua. From the bay into the city, past a court,
         through a tunnel and up to the decks. A tally doubles on the count.
  69–72  Hotter hook. Reverse the car and the plate trim, change the suspension.
  73–90  Verse three. Cool steel, a locomotive and its connecting rod, rails
         becoming party lights. Answer the ad-libs with glints of white.
  91–110 Bass back under a hum, then the dance. The wheel gains curved spokes
         at each return, finally spinning in a single rainbow passage (95–102).
         Back to white and red for the last two-step. Park under the palms.
 111–115 Artist then title over the instrumental tail. Dark when the beat cuts.

A forward-slanted single-line face, bent chrome spokes and paired road stripes
carry the look. Only selected, neutral tokens from the local page may appear.
The rest of the rap gets pictures and rhythm. Labels never contain private text.
"""

from __future__ import annotations

import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import show
from .. import brand, icons, motion
from ..lyrics import Slot, parse_lyrics

TITLE, ARTIST = "Not Like Us", "Kendrick Lamar"
AUDIO = "music/not-like-us.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "not-like-us-lyrics.txt"
DURATION, BPM, BAR0 = 274.192, 101.0, 0.011
G = motion.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(0, "ignition"), (3, "verse one"), (13, "hydraulics"), (17, "headlights in haze"),
            (25, "syncopation"), (31, "first hook"), (35, "verse two"), (47, "downtown"),
            (59, "the count"), (69, "second hook"), (73, "railway"), (81, "the answers"),
            (91, "the hum"), (95, "rainbow dance"), (103, "two-step"), (111, "credits")]
DROPS = (3, 13, 31, 69, 91, 95)
PEAK, PEAK_END = 95, 103
BLACKOUT = 0.97  # includes the 0.556 s switch to Program mode and the command gap
BUILTINS = {45: "prog:animation_b:1", 99: "prog:animation_b:8"}
RED = ("white", "red", "yellow")
DUSK = ("yellow", "purple", "white")
BAY = ("cyan", "purple", "white")
STEEL = ("white", "blue", "cyan")
SPECTRUM = icons.PALETTE


def bar(n, beat=0):
    return BAR0 + BAR * n + BEAT * beat


def where(t):
    n = (t - BAR0) / BAR
    name = next((name for first, name in reversed(SECTIONS) if first <= n + 1e-6), "intro")
    return f"bar {n:.2f}  {name}"


# One row per non-comment line including the opening aside. Offsets in beats,
# snapped to the nearest quarter beat on the residual vocal envelope.
PHRASES = (
    (0, (1.5,)), (2, (2,)), (3, (.5, 0, 0, 0, 0, .25, 0, .25)),
    (12, (.75, .75, 0, 0, 0, 0, .25, .5, .25, .25, .25, .5, 0, 0, 0, .5, 0)),
    (31, (2, 2)), (35, (.5, .25, .25, .25, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                            0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
    (69, (2, 2)), (73, (1,) + (0,) * 17),
    (91, (3.75, 2.5, .5, .5) + (0,) * 12 + (-.5, -.5, 0, 0)),
)


def lyrics_source():
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics=None):
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    rows = []
    for first, beats in PHRASES:
        stride = 2 if first in (31, 69) else 1
        for i, offset in enumerate(beats):
            row = len(rows)
            text = lines[row] if row < len(lines) else None
            rows.append(Slot(first + i * stride + offset / 4, 4 * stride, "line", ("song", 0),
                             text=text, yours=bool(text), role=f"line {row + 1}"))
    return rows, ([f"Expected {len(rows)} lines, found {len(lines)}"] if lines and len(lines) != len(rows) else [])


def slot_report(lyrics=None, words=False):
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f}s   {where(bar(s.bar))}   {len(s.text or '')} letters"
                      for s in rows] + notes)


# One-based page row, token index, digest. Fail closed on edits and absent pages.
VOCALS = {
    73.5: (64, 3, "336074805fc8"), 75.75: (66, -1, "3e2b8f7655a2"),
    76.75: (67, -1, "6ca5cab77e70"),
    105: (96, 1, "3e64cc41cf8e"), 106: (97, 1, "3e64cc41cf8e"),
    107.25: (98, 3, "cde48537ca2c"), 108: (99, 2, "14493f5f5470"),
    109: (100, 1, "3e64cc41cf8e"), 110: (101, 1, "3e64cc41cf8e"),
}


def token(rows, n):
    line, pos, expected = VOCALS[n]
    words = re.findall("[a-z0-9]+", (rows[line - 1].text or "").lower())
    if -len(words) <= pos < len(words):
        candidate = words[pos]
        if hashlib.sha256(candidate.encode()).hexdigest()[:12] == expected:
            return candidate.upper()
    return None


def lowrider(k=0):
    """The tyres stay on the asphalt while the suspension rocks the body."""
    lift = (0, 26, 11, -4)[k % 4]
    body = [[-96, -16], [-96, 10], [-49, 14], [-25, 38], [24, 38], [48, 12],
            [93, 6], [97, -16], [76, -16], [69, -6], [48, -6], [41, -16],
            [-40, -16], [-47, -6], [-68, -6], [-75, -16], [-96, -16]]
    glass = [[-48, 14], [48, 12], [6, 13], [4, 38]]
    out = [(i, [[x, y + lift * (x + 100) / 200] for x, y in path])
           for i, path in [(0, body), (1, glass), (1, [[-90, 1], [90, -1]])]]
    out += [(0, [[x, -12], [x, -7 + lift * (x + 100) / 200]]) for x in (-58, 58)]
    return out + [(1, icons.arc(x, -25, 14, 14, 0, 360, 8)) for x in (-58, 58)]


def locomotive(k=0):
    """A smokestack, a cabin and a connecting rod circling on three wheels."""
    body = [[-85, -22], [-85, 60], [-95, 60], [-95, 71], [-24, 71], [-24, 60],
            [-33, 60], [-33, 19], [30, 19], [26, 55], [18, 66], [64, 66], [54, 55],
            [50, 19], [74, 19], [74, -18], [95, -39], [72, -39], [72, -22], [-85, -22]]
    angle = math.pi * k / 2
    dx, y = 8 * math.cos(angle), -43 + 8 * math.sin(angle)
    return ([(0, body), (1, [[-72, 17], [-72, 47], [-46, 47], [-46, 17], [-72, 17]])]
            + [(0, icons.arc(x, -43, 18, 18, 0, 360, 6)) for x in (-60, -6, 48)]
            + [(1, [[-60 + dx, y], [48 + dx, y]])])


def basketball(k=0):
    return icons.arrange([(0, icons.arc(0, 0, 92, 92, 0, 360, 16)),
                          (1, [[-92, 0], [92, 0]]), (1, [[0, -92], [0, 92]]),
                          *[(1, [[s * x, y] for x, y in [(55, -73), (36, -35), (30, 0), (36, 35), (55, 73)]])
                            for s in (-1, 1)]], turn=k * 24)


MINE = {
    "lowrider": icons.Icon(lowrider, 4, {11: 95}, "a coupé lifting on hydraulic suspension"),
    "steam_locomotive": icons.Icon(locomotive, 4, {11: 72}, "a steam engine working its connecting rod"),
    "basketball": icons.Icon(basketball, 3, {6: 160}, "a basketball spinning in the air"),
}
icons.add(MINE, {"lowrider": (4, {"car", "party"}), "steam_locomotive": (3, {"travel"}),
                 "basketball": (3, {"sport"})})


def rim(spokes, colors, knot=False):
    """Each hooked spoke curves into a pinstripe. Leave a hub for the mark."""
    parts = [(0, icons.arc(0, 0, r, r, 0, 360, 24)) for r in ((98,) if spokes == 12 else (98, 87))]
    for i in range(spokes):
        blade = [[37 if knot else 18, 0], [65, 12], [81, -31]]
        parts += icons.arrange([(1 + i % (len(colors) - 1), blade)], turn=i * 360 / spokes)
    if not knot:
        parts += [(0, icons.arc(0, 0, 18, 18, 0, 360, 10))]
    return icons.render(parts, colors, 323) + (brand.knot("white", size=190, budget=42) if knot else [])


def stripes(colors, y=245, k=0):
    """Pinstripes sweep up at one end, like the chrome trim."""
    sign = (-1) ** k
    return icons.render([(i % 2, [[-316 * sign, v], [215 * sign, v], [310 * sign, v + 38]])
                         for i, v in enumerate((y, y + 32))], colors, size=100)


def letters(text, color, budget, y=0, height=165):
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    pts = motion.lettering(text, scheme=scheme, budget=budget, width=290, height=height, y=y)
    return [[x + round(.18 * (v - y)), v, *rest] for x, v, *rest in pts]


def haze_drops():
    rng = random.Random("not-like-us")
    return tuple(n for n in DROPS if rng.random() < 1/3)


HAZE_DROPS = haze_drops()
HAZE = ("light_sheet_sweep", "scanning_wall", "fan_swing", "ceiling_and_floor",
        "ladder_climb", "beam_sweep", "searchlights", "beam_vortex")


class Score(motion.Score):
    def __init__(self, rows):
        super().__init__(G, bar, BLACKOUT)
        self.rows = rows
        self.missed = []

    def pic(self, n, label, points, move=None, text=None):
        if len(points) > self.room(bar(n) - .05):
            self.missed.append((n, label, len(points)))
            return
        return self.frame(n, label, points, move or {8: 168, 11: 68}, text=text)

    def scene(self, n, icon, colors, k=0, move=None, mirror=False):
        pts = icons.icon(icon, k, colors, 272, mirror=mirror)
        pts += stripes(colors[::-1], -312, k) + stripes(colors, 254, k + 1)
        return self.pic(n, f"{icon} / pose {k}", pts, move)

    def line(self, n, name, colors, beats=2, k=0):
        from .. import library
        step = library.get(name).steps(grid=G, beats=beats, colors=colors, k=k)[0]
        if step.scenes:
            cue = self._add(show.program(bar(n), name, step.scenes), scenes=step.scenes)
        else:
            move = {i: v for i, v in step.motion.items() if i != 5}
            if not any(move.get(i, 0) >= 128 for i in range(6, 11)):
                move[6] = 155
            cue = self.pic(n, name, motion.hard_fit(step.points, self.room(bar(n) - .05))
                           if name.startswith("logo:") else step.points, move)
        if cue:
            cue.look = name

    def hit(self, n, spokes, colors, delay=.5, knot=False):
        # Drawn frames trace as they arrive. The first light has to be a
        # single Program graphic, followed by the rim on the next accent.
        pulse = motion.spec(motion.DASH_RING, "arcs", color=motion.WHITE, rotate=225, zoom=208)
        self.riser(n - 1, "rev the engine", lambda i: pulse, beats=2.25)
        self.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
        wheel = motion.spec(motion.IRIS if n in (3, 31, 91) else motion.SAW_RING, "arcs",
                            color=motion.OWN if n == PEAK else motion.WHITE,
                            flow=200 if n == PEAK else 0, zoom=185, rotate=176 + 4 * spokes)
        self.beams(n, "ignition flash", [wheel])
        points = rim(spokes, colors, knot)
        cue = self.pic(n + delay, f"chrome / {spokes} spokes", points, {6: 152 + 4 * spokes})
        if cue:
            cue.spokes = spokes

    def detail(self, n, name, colors, k=0, mirror=False):
        word = token(self.rows, n)
        pts = icons.icon(name, k, colors, 157 if word else 260, y=133 if word else 0, mirror=mirror)
        if word:
            pts += letters(word, colors[-1], self.room(bar(n) - .05) - len(pts), -156, 122)
        else:
            pts += stripes(colors, -310, k)
        return self.pic(n, f"vocal detail / {name}", pts, {11: 95} if word else None, word)


def boulevard(k, colors, parked=False):
    """The lowrider under two palms, its road markings slipping past."""
    horizon = icons.render([(0, [[-320, -60], [320, -60]]),
                            (1, [[-220, -60], [-320, -315]]), (1, [[220, -60], [320, -315]])],
                           colors, 100)
    fronds = []
    for side in (-1, 1):
        trunk = [[-251, -60], [-260, 55], [-246, 186]]
        fronds.append((0, [[side * x, y] for x, y in trunk]))
        for dx, dy in ((-82, 18), (-60, 86), (26, 100), (84, 31), (75, -36)):
            fronds.append((1, [[side * -246, 186], [side * (-246 + .65 * dx), 214 + .6 * dy],
                               [side * (-246 + dx), 186 + dy]]))
    return (horizon + icons.render(fronds, colors[1:], 100)
            + icons.icon("lowrider", k, colors, 206, y=23, mirror=parked)
            + icons.render([(0, icons.arc(0, 151 if parked else 201, 65, 65, 0, 360, 12))], colors[1:], 100))


def ignition(s):
    s.pic(.375, "whisper", icons.icon("eyes", 1, RED, 295))
    s.pic(1, "first glint / hub", rim(3, RED), {6: 144})
    s.line(1.5, "beam:iris", RED)
    s.hit(3, 5, RED)
    s.scene(4, "basketball", RED, 0, {6: 164})
    s.scene(4.5, "basketball", RED[::-1], 1, {6: 208})
    s.line(5, "beam:weave", RED, 4)
    s.scene(6, "lowrider", RED, 0, {11: 96})
    s.scene(6.5, "lowrider", RED, 1, {11: 100})
    s.pic(7.25, "pull back / boulevard", boulevard(2, RED), {8: 142})
    s.line(8, "haze:searchlights" if 3 in HAZE_DROPS else "beam:twin", RED, 4)
    s.line(9, "logo:knot_badge", RED)
    s.line(9.5, "beam:pinwheel", RED)
    s.scene(10, "basketball", RED, 2, {6: 177, 8: 154})
    s.line(10.5, "beam:orbit", RED)
    s.line(11, "geo:moire", RED, 4)
    s.hit(13, 7, RED)
    s.scene(14, "lowrider", RED[::-1], 1, {8: 145})
    s.line(14.5, "beam:scissor", RED)
    s.line(15, "logo:knot_diamond", RED)
    s.line(15.5, "beam:iris", RED, k=2)
    s.scene(16, "sparkles", RED, 1, {6: 173})
    s.line(16.5, "reel:corner_beams", RED)
    for i, name in enumerate(HAZE):
        s.line(17 + i, f"haze:{name}", STEEL if i % 2 else STEEL[::-1])
        s.line(17.5 + i, ("beam:weave", "beam:twin", "beam:fan_scan", "beam:rails",
                          "beam:ladder", "beam:scissor", "beam:cross_click", "beam:tunnel")[i], STEEL, k=i % 3)
    for i in range(2):
        # Five half-beat accents, then a spinning disc replying for the last three eighths.
        flashes = [motion.spec(motion.BARS, color=(motion.WHITE, motion.RED)[(j + i) % 2],
                               size=48 - j * 12, rotate=(64 - 9 * j) % 65, hmove=206) for j in range(5)]
        s.beams(25 + i, "five strikes", flashes, beats=2.5)
        s.line(25.625 + i, "beam:iris", RED[::-1], 1.5, i)
    s.line(27, "beam:pinwheel", DUSK, 4, 1)
    keys = [[(-310 + i * 62, -160), (-310 + i * 62, 160)] for i in range(11)]
    sharps = [(0, [[x - 12, 160], [x - 12, -10], [x + 12, -10], [x + 12, 160]])
              for x in (-248, -186, -62, 0, 62, 186, 248)]
    keybed = motion.segs(keys, "white") + motion.sheets((-160, 160), "yellow")
    s.pic(28, "keyboard", keybed + icons.render(sharps, DUSK, 100), {8: 167})
    s.scene(28.5, "note", DUSK, 0)
    s.line(29, "geo:waves_flow", DUSK, 4)


def hook(s, start, second=False):
    colors = ("red", "yellow", "white") if second else DUSK
    s.hit(start, 12 if second else 9, colors, delay=2)
    for i in range(2):
        n = start + i * 2
        # Each pair of bars has three calls, on the second half, first half,
        # second half. The plate, the car, then a reply from the wheels.
        variant = 2 * second + i
        pts = stripes(colors, -245 if i else 190, variant)
        pts += letters(TITLE.upper(), colors[(variant + 1) % 3], 81, 55 if i else -55)
        s.pic(n + .5, f"plate / pass {variant + 1}", pts, {11: 75 + 12 * variant}, TITLE.upper())
        s.scene(n + 1, "lowrider", colors, (1, 3, 2, 0)[variant], {8: 169 + 3 * variant, 11: 91}, mirror=second)
        s.line(n + 1.5, ("beam:pinwheel", "beam:tunnel", "beam:scissor", "beam:gate_rush")[variant],
               colors[::-1], k=variant % 3)


def bay(s):
    s.scene(35, "wave", BAY, 0, {6: 156, 11: 134})
    s.scene(35.5, "wave", BAY[::-1], 1, {6: 182})
    s.line(36, "geo:nested_hexagons", BAY, 4)
    s.scene(37, "basketball", BAY, 2, {6: 177})
    s.line(37.5, "beam:cross_click", BAY)
    s.line(38, "beam:weave", BAY, 4, 1)
    s.scene(39, "people", BAY, 1)
    s.line(39.5, "beam:fan_scan", BAY)
    s.line(40, "logo:knot_viewfinder", BAY)
    s.line(40.5, "beam:iris", BAY, k=1)
    s.line(41, "haze:tunnel", BAY)
    s.line(41.5, "beam:tunnel", BAY, k=2)
    s.pic(42.25, "palm-lined coast", boulevard(1, BAY), {8: 145, 11: 66})
    s.scene(43, "basketball", BAY[::-1], 1, {6: 197, 8: 158})
    s.line(43.5, "beam:orbit", BAY)
    s.scene(44, "dancer", BAY, 2)
    s.scene(44.5, "dancer", BAY, 3)
    s.line(45, BUILTINS[45], BAY, 8)

    # City blocks become rows of light. Cut between road, decks and crowd.
    for i, (figure, k, reply) in enumerate((
        ("pin", 1, "gate_rush"), ("note", 0, "bloom"), ("lowrider", 1, "rails"),
        ("hands", 1, "fan_scan"), ("compass", 2, "iris"), ("sparkle", 1, "pinwheel"),
        ("basketball", 2, "orbit"), ("lowrider", 2, "tunnel"), ("wave", 3, "scissor"),
        ("compass", 4, "ladder"), ("dancer", 3, "weave"), ("eye", 0, "iris"),
    )):
        n = 47 + i
        s.scene(n, figure, BAY[::-1] if i % 2 else BAY, k, {8: 153 + (i % 3) * 14, 11: 85})
        s.line(n + .5, "beam:" + reply, BAY, k=i % 3)
    s.line(59, "logo:knot_hexagon", BAY)
    s.line(59.5, "beam:gate_rush", BAY)
    s.scene(60, "speaker", BAY, 3)
    s.line(60.5, "beam:weave", BAY, k=1)
    s.line(61, "beam:ladder", BAY, 4)
    # The sung count is quicker than a command per number. Group the marks.
    for i, count in enumerate((1, 3, 5, 10)):
        pts = icons.icon("tally", min(count - 1, 4), BAY, 192, -154 if i == 3 else 0)
        if i == 3:
            pts += icons.icon("tally", 4, BAY[::-1], 192, 154)
        s.pic(62 + (0, .25, .5, .8)[i], "tally / group " + str(i + 1), pts, {11: 115})
    s.line(63.25, "beam:pinwheel", BAY, 3)
    s.line(64, "logo:knot_pair", BAY, 4)
    s.line(65, "geo:rose_4", BAY, 4)
    s.pic(66, "downtown / suspension", boulevard(3, BAY), {8: 167})
    s.line(66.5, "beam:curtain", BAY)
    s.line(67, "haze:triangle_corridor", BAY, 4)


def railway(s):
    s.detail(73.5, "stopwatch", STEEL)
    s.line(74, "beam:weave", STEEL, 4)
    s.scene(75, "steam_locomotive", STEEL, 0, {11: 90})
    s.detail(75.75, "steam_locomotive", STEEL, 1)
    s.scene(76.25, "stopwatch", STEEL, 1)
    s.detail(76.75, "sparkles", STEEL)
    s.line(77.25, "beam:rails", STEEL, 3, 1)
    s.scene(78, "arrow", STEEL, 0)
    s.scene(78.5, "arrow", STEEL[::-1], 1)
    s.scene(79, "pin", STEEL)
    s.line(79.5, "beam:ladder", STEEL)
    s.line(80.25, "logo:knot_roundel", STEEL, 4)
    for i, name in enumerate(("speaker", "note", "pin", "compass", "arrow", "speaker", "pin", "lowrider")):
        s.scene(81 + i, name, STEEL if i % 2 else STEEL[::-1], i % 2)
        s.line(81.5 + i, ("beam:fan_scan", "beam:scissor", "beam:cross_click", "beam:iris")[i % 4],
               STEEL, k=i % 3)
    s.line(89, "geo:waves_flow", STEEL, 4)


def dance(s):
    s.hit(91, 14, RED, delay=.75)
    s.line(92.25, "beam:orbit", RED)
    s.scene(92.75, "note", RED, 1)
    s.line(93.25, "beam:fan_scan", RED, 3, 1)
    s.hit(PEAK, 18, SPECTRUM, delay=.75, knot=True)
    s.beams(96.25, "rainbow sprint", motion.burst()[:9], beats=3)
    for n in (97, 98, 101, 102):
        if n == 101:
            s.line(99, BUILTINS[99], SPECTRUM, 8)
        k = (n - 97) % 4
        pts = icons.icon("dancefloor", k + (n > 100), SPECTRUM, 265, each=True)
        pts += motion.radial(14, SPECTRUM, inner=263, turn=n * 7)
        s.pic(n, "street dance / pose", pts, {8: 171 + k * 9, 11: 106})
        s.line(n + .5, "beam:gate_rush" if n < 100 else "beam:fan_scan", SPECTRUM, k=k)
    s.line(103.125, "logo:wall_arcs", RED, 4)
    s.scene(104, "speaker", RED, 3)
    s.line(104.5, "beam:weave", RED)
    for n in (105, 106, 109, 110):
        if n == 109:
            s.detail(107.25, "people", RED, 0)
            s.detail(108, "hands", RED, 1)
            s.line(108.5, "beam:twin", RED)
        k = (n % 2) + 2 * (n >= 109)
        colors = RED if n < 109 else DUSK
        s.detail(n, "dancer", colors, k, mirror=n % 2 == 0)
        s.scene(n + .5, "arrow", colors[::-1], k % 2, {8: 150, 11: 107}, mirror=n % 2 == 1)
    s.pic(111.25, "parked at sunset", boulevard(0, DUSK, parked=True), {11: 108})
    names = ARTIST.upper().split()
    credit = letters(names[0], "white", 93, 95, 127) + letters(names[1], "yellow", 51, -92, 125)
    s.pic(112, "artist", credit + stripes(DUSK, -298), {11: 45}, ARTIST.upper())
    s.pic(113.5, "final plate", letters(TITLE.upper(), "white", 123) + stripes(RED, 205)
          + stripes(RED[::-1], -264, 1), {11: 50}, TITLE.upper())
    s.dark(bar(115), "end")


def score(lyrics=None):
    s = Score(slots(lyrics)[0])
    ignition(s)
    hook(s, 31)
    bay(s)
    hook(s, 69, True)
    railway(s)
    dance(s)
    s.cues.sort(key=lambda cue: cue.at)
    return s


def cues(lyrics=None):
    s = score(lyrics)
    if s.missed:
        raise show.ShowError(f"Insufficient send time for {s.missed}")
    return show.build(show.chain(s.cues))
