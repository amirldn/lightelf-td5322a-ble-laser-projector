"""Trampoline • piri, t.o

Keep the kick grid for the two hits at 48.58 and 122.87 seconds. Count pairs of
bars as one 84 BPM measure. A thought rebounds between two people, tangles,
then unravels. The first jump opens into amber, the second into a spectrum.
The refrain releases one balloon at a time before the jumper touches down.

The local 41-line page describes a different song with this title. Use the
title and short picture captions. Place them by ear against the MP3 with a
click every 357 ms, slowing and trimming around individual consonants.
The title is sung, sampled through a filter, then spoken over the outro.
"""

from __future__ import annotations

import math

from lightelf import art, show

from .. import brand, icons, motion
from .. import illustrate as il
from ..motion import BLUE, CYAN, GOLD, RED, VIOLET, WHITE, spec

TITLE = "trampoline"
ARTIST = "piri, t.o"
CREDITS = ("PIRI", "T.O")
AUDIO = "music/trampoline.mp3"
DURATION = 169.64

BPM = 168.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.0094                    # the first downbeat: half a beat before the kick grid's first beat
G = motion.Grid(BPM)

FELT_BPM = BPM / 2
SECTIONS = [
    (-1, "intro"), (2, "verse 1: echoes"), (18, "thoughts"), (26, "the climb"),
    (34, "DROP 1: amber"), (50, "the breath"), (54, "verse 2: circles"),
    (70, "two hearts"), (78, "the break"), (86, "THE PEAK: RAINBOW"),
    (102, "release"), (112, "credits"),
]
DROPS = (34, 86)
PEAK, AFTER, END = 86, 102, 118
TITLE_WORD = TITLE.upper()
PLAIN = "Futural"
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1: amber' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all, _move = icons._arc, icons._all, icons._move


def _bed(sag: float = 0) -> list:
    """A trampoline seen from the front and a little above: its frame (an ellipse) and two legs; the bed sagging
    by `sag` in the middle when someone lands on it."""
    rim = _arc(0, -64, 78, 16, 180, 540, 10)
    out = [(0, rim), (0, [[-66, -72], [-60, -100]]), (0, [[66, -72], [60, -100]])]
    if sag:
        out.append((1, [[-62, -64], [-30, -64 - sag * 0.7], [0, -64 - sag], [30, -64 - sag * 0.7], [62, -64]]))
    return out


def trampoline(k: int = 0) -> list:
    """A figure on a trampoline: 0 crouched on the bed as it gives (the bounce, or a landing); 1 sprung up into the
    air, arms high; 2 flipping over at the top, upside down, an arc of the turn; 3 floating, arms and legs out."""
    k %= 4
    if k == 0:
        return _bed(14) + il.place(il.figure("crouch", head=14), 0.5, dy=-14)
    if k == 1:
        return (_bed() + il.place(il.figure("jump", head=14), 0.52, dy=22)
                + [(1, [[-8, -40], [-8, -52]]), (1, [[8, -40], [8, -52]])])
    if k == 2:
        body = [(r, _move(s, turn=180)) for r, s in il.place(il.figure("jump", head=14), 0.5, dy=-40)]
        return _bed() + _all(body, dy=28) + [(1, _arc(0, 50, 70, 46, 125, 235, 4))]
    return _bed() + il.place(il.figure("free", head=14), 0.5, dy=46)


def burning_tree(k: int = 0) -> list:
    """A tree on fire: 0 flames licking up out of its crown; 1 the flames tall, burning leaves falling from it."""
    k %= 2
    trunk = [(0, [[-10, -100], [-8, -4]]), (0, [[10, -100], [8, -4]]), (0, [[0, -40], [-26, -14]])]
    crown = [(0, [[-40, -4], [-62, 8], [-66, 28], [-50, 46], [-26, 50], [-10, 60], [10, 60], [26, 50], [50, 46],
                  [66, 28], [62, 8], [40, -4], [-40, -4]])]
    flames = []
    for x, base, h in (((-38, 46, 22), (0, 60, 26), (38, 46, 20)), ((-38, 46, 42), (0, 60, 40), (38, 46, 38)))[k]:
        flames.append((1, [[x - 13, base], [x - 9, base + h * 0.55], [x + 2, base + h], [x + 6, base + h * 0.4],
                           [x + 13, base]]))
    out = trunk + crown + flames
    if k:
        out += [(1, _move([[0, 8], [7, 0], [0, -8], [-7, 0], [0, 8]], dx=x, dy=y, turn=t))
                for x, y, t in ((-74, -40, 30), (70, -64, -20))]
    return out


def ice_cube(k: int = 0) -> list:
    """An ice cube in three-quarter view with a glint: 0 whole; 1 frozen hard, cracked down a face, frost at its
    foot."""
    k %= 2
    s = 62
    hexagon = [[0, s], [s * 0.87, s * 0.5], [s * 0.87, -s * 0.5], [0, -s], [-s * 0.87, -s * 0.5], [-s * 0.87, s * 0.5], [0, s]]
    inner = [[-s * 0.87, s * 0.5], [0, 0], [s * 0.87, s * 0.5]]
    out = [(0, _move(hexagon, dy=-10)), (0, _move(inner, dy=-10)), (0, [[0, -10], [0, -72]]),
           (1, [[-34, 26], [-20, 34]]), (1, [[-34, 8], [-38, 16]])]
    if k:
        out += [(1, [[18, 6], [30, -14], [24, -30], [40, -50]]), (1, [[-80, -88], [-40, -92], [0, -86], [40, -92], [80, -88]])]
    return out


def gold_bar(k: int = 0) -> list:
    """A bar of gold in perspective, its top face and its front: 0 one bar with a glint; 1 a stack of three,
    glinting."""
    k %= 2

    def ingot(dx: float, dy: float, w: float = 1.0) -> list:
        top = [[-46 * w, 14], [46 * w, 14], [34 * w, 34], [-34 * w, 34], [-46 * w, 14]]
        front = [[-46 * w, 14], [-56 * w, -20], [56 * w, -20], [46 * w, 14]]
        return [(0, _move(top, dx=dx, dy=dy)), (0, _move(front, dx=dx, dy=dy))]

    glint = lambda x, y, r: [(1, [[x - r, y], [x + r, y]]), (1, [[x, y - r], [x, y + r]])]
    if k == 0:
        return ingot(0, -10, 1.4) + glint(46, 60, 16)
    return ingot(-46, -56, 0.82) + ingot(46, -56, 0.82) + ingot(0, -2, 0.82) + glint(56, 52, 14) + glint(-62, 2, 10)


PICTURES = {
    "trampoline": icons.Icon(trampoline, 4, {11: 120}, "a figure on a trampoline: crouched as the bed gives, sprung up, flipping over at the top, floating; a sway"),
    "burning_tree": icons.Icon(burning_tree, 2, {11: 140}, "a tree with flames licking out of its crown, then tall flames and burning leaves falling; a warp"),
    "ice_cube": icons.Icon(ice_cube, 2, {6: 140, 11: 40}, "an ice cube with a glint, then cracked with frost at its foot; turn it slowly"),
    "gold_bar": icons.Icon(gold_bar, 2, {8: 160}, "a bar of gold glinting, then a stack of three; turn it like a coin"),
}
icons.add(PICTURES, {"trampoline": (3, {"party", "jump", "dream", "play", "story"}),
                     "burning_tree": (3, {"fire", "nature", "story"}),
                     "ice_cube": (2, {"cold", "drink", "story"}),
                     "gold_bar": (2, {"money", "gold", "luxury"})})
MINE = tuple(PICTURES)


def _kit() -> None:
    """Load the shared library, which imports every finished song so the pictures they drew are in the kit."""
    from .. import library  # noqa: F401  (imported here: the library imports this module too)



BORROWED = {"ear": "speaker", "lightbulb": "sparkle", "boomerang": "arrow",
            "thinking_head": "person", "dice": "question", "repeat": "spiral",
            "balloon": "sparkle", "jigsaw_heart": "heart", "wings": "birds"}


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit as points (a borrowed one falls back if its song is gone)."""
    if name not in icons.ICONS:
        _kit()
    if name not in icons.ICONS:
        name = BORROWED.get(name, "sparkle")
        k = k % icons.ICONS[name].steps
    return icons.icon(name, k, colors, size, x, y, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def bed(colours: tuple, top: float = -235) -> list[list[int]]:
    """A trampoline of light across the floor under a word: a bed sagging between two frame posts, and from each
    post a pair of beams springing up along the side walls. Every point is below `top` or out beyond x = 290,
    so the beams stay well below the baseline of the raised title."""
    a, b = colours[0], colours[-1]
    out = motion.segs([((-300, top - 50), (-150, top - 80)), ((-150, top - 80), (0, top - 92)), ((0, top - 92), (150, top - 80)),
                       ((150, top - 80), (300, top - 50))], a)
    for sx in (-1, 1):
        out += motion.segs([((sx * 300, top - 50), (sx * 300, -335))], a)
        out += motion.segs([((sx * 300, top - 50), (sx * 335, top + 120)), ((sx * 300, top - 50), (sx * 292, top + 220))], b)
    return out


def springs(rays: int, colours: tuple, y0: float = -195, spread: float = 62) -> list[list[int]]:
    """THE MOTIF's light: `rays` beams springing up from the trampoline's two ends (half each side), fanning out
    and up to the wall's edge, away from the figure in the middle; the colours take turns."""
    out, half = [], max(1, rays // 2)
    for i in range(half):
        a = math.radians(90 + 12 + spread * (i + 0.5) / half)          # from just off upright out towards the side
        dx, dy = math.cos(a), math.sin(a)
        for sx in (-1, 1):
            x0 = sx * 215
            t = min((335 - abs(x0)) / max(abs(dx), 1e-6), (335 - y0) / dy)
            out += motion.segs([((x0, y0), (x0 + sx * abs(dx) * t, y0 + dy * t))],
                               colours[(2 * i + (sx < 0)) % len(colours)])
    return out


def the_jump(k: int, rays: int, colours: tuple, size: float = 270, knot: bool = False, sun: bool = False) -> list[list[int]]:
    """THE MOTIF: the jumper on the trampoline (step k: crouched, sprung, flipping, floating) with `rays` beams
    springing up from its frame's ends; the A-Knot for a sun over it, or the sun itself, when it has earned it."""
    each = colours == SIX
    figure = P("trampoline", k, colours if not each else ("white", "yellow"), size, y=-30)
    out = figure + springs(rays, colours)
    if knot:
        mark = brand.knot("white", size=120, budget=34)
        out += art.shift(mark, dy=255 - (max(p[1] for p in mark) + min(p[1] for p in mark)) / 2)
    if sun:
        out += P("sun", 1, ("yellow", "white"), 62, y=262)
    return out


NIGHT = ("cyan", "blue")
EMBER = ("yellow", "red")
ICE = ("white", "cyan")
DUSK = ("purple", "yellow")
DAWN = ("yellow", "white")


def score(lyrics: str | None = None) -> motion.Score:
    """One continuous movement per cue. Keep the renderer’s optional page
    argument for compatibility, but never assign an unverified page by index."""
    s = motion.Score(G, bar)

    def frame(n, name, points, sway=80, text=None):
        return s.picture(name, [(bar(n), points)], {11: sway}, text=text, names=(name,))

    def picture(n, name, k, colours, caption=None):
        if caption:
            points = P(name, k, colours, 142, y=135)
            letters = motion.lettering(caption, PLAIN, "white", 120, budget=90, width=280)
            points += art.shift(letters, dy=-122)
            frame(n, name, points, 48, caption)
        else:
            frame(n, name, P(name, k, colours, 250, each=colours == SIX))

    def title(n, colour, beams):
        letters = motion.lettering(TITLE_WORD, PLAIN, colour, 125, budget=120, width=325)
        frame(n, "title", art.shift(letters, dy=45) + bed(beams), 44, TITLE_WORD)

    def beam(n, name, shape, colour, group="arcs", speed=135):
        # One held scene avoids both internal cuts and the second-slot start.
        scenes = G.hold(spec(shape, group, color=colour, rotate=speed))
        s._add(show.program(bar(n), name, scenes), scenes=scenes)

    # Listening, then an idea sent out and returned.
    frame(0, "trampoline", the_jump(0, 4, NIGHT, 250))
    picture(2.3, "ear", 1, NIGHT)
    title(3.96, "white", NIGHT)
    picture(6.72, "lightbulb", 1, NIGHT, "IDEAS")
    picture(8.35, "boomerang", 0, NIGHT)
    beam(10, "echo", motion.FOUR_RINGS, CYAN)
    picture(12, "boomerang", 2, ICE)
    picture(14.95, "thinking_head", 0, ICE, "HEAD")
    beam(17, "halo", motion.STAR_RING, BLUE)
    picture(18.86, "thinking_head", 1, DUSK, "THOUGHTS")
    picture(21, "scribble", 0, DUSK)
    beam(23, "a widening orbit", motion.SPIRAL, VIOLET)
    picture(25, "question", 0, DUSK)
    picture(26.84, "dice", 1, DUSK)
    beam(29, "narrowing fan", motion.FAN5, VIOLET, "lines")
    picture(30.75, "eye", 3, ("white", "purple"))
    picture(32.6, "balloon", 0, ("white", "purple"))

    # Each drop opens on the kick and holds its star for four felt beats.
    beam(34, "spring", motion.STAR8, GOLD, "lines", 141)
    frame(36, "trampoline", the_jump(1, 8, EMBER), 96)
    beam(38, "petals", motion.PETALS, RED, speed=140)
    picture(40.6, "balloon", 1, EMBER)
    frame(42, "trampoline", the_jump(2, 12, EMBER), 96)
    beam(44, "sun wheel", motion.SUN, GOLD, speed=140)
    frame(46, "knot", brand.knot("red", size=440, budget=100))
    picture(48.6, "balloon", 2, EMBER)
    title(51.12, "cyan", NIGHT)

    # The same motion becomes a cycle, then a spiral and a broken heart.
    picture(54, "trampoline", 1, NIGHT)
    picture(55.95, "repeat", 0, ICE)
    beam(58, "highs and lows", motion.SINE, CYAN)
    picture(59.92, "spiral", 2, ICE)
    picture(62, "stopwatch", 0, ICE)
    beam(64, "clockwork", motion.DASH_RING, BLUE)
    picture(66, "couple", 0, ICE)
    picture(67.95, "question", 1, ICE)
    picture(70, "thinking_head", 2, DUSK)
    picture(72.75, "ear", 1, DUSK)
    picture(74.6, "heart", 2, DUSK)
    picture(76.5, "jigsaw_heart", 1, DUSK)
    picture(78.6, "thinking_head", 1, ICE)
    picture(80.6, "repeat", 2, ICE, "REPEAT")
    picture(81.98, "heart", 1, ICE, "LOVE")
    picture(84.6, "balloon", 0, ICE)

    beam(86, "full bloom", motion.BLOOM, motion.OWN, speed=142)
    frame(88, "trampoline", the_jump(3, 20, SIX, 260, knot=True), 98)
    picture(90, "wings", 0, SIX)
    picture(92.6, "balloon", 1, SIX)
    beam(94, "constellation", motion.STAR12, motion.OWN, "lines", 141)
    picture(96, "wings", 1, SIX)
    beam(98, "orbit", motion.FOUR_RINGS, motion.OWN, speed=140)
    picture(100, "balloon", 2, SIX)

    # The release comes just after beat one of the odd bars. The final
    # whispered title comes later than the first sung one relative to the kick.
    for n, k in ((103.1, 0), (105.1, 1), (107.1, 2)):
        picture(n, "balloon", k, DAWN, "GO")
    frame(110, "trampoline", the_jump(0, 24, DAWN, 260, sun=True))
    for n, name, colour in ((112, CREDITS[0], "gold"), (114, CREDITS[1], "white")):
        letters = motion.lettering(name, PLAIN, colour, 170, budget=120, width=325)
        frame(n, "credit", art.shift(letters, dy=100) + motion.corner_fans(5, DAWN, 0.4, bottom=True), 52, name)
    title(116.13, "gold", DAWN)
    s.dark(bar(END), "end")
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    return show.build(show.chain(score(lyrics).cues))


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Report caption landings for the video tool."""
    return "\n".join(["Fixed captions from the recording. External lyric pages are ignored."] +
                     [f"{c.at:7.3f}  {c.text if words else c.label}" for c in cues() if getattr(c, "text", None)])
