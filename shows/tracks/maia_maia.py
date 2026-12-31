"""Maia Maia by Nia Archives and CLIPZ: a laser show scored to the song, bar by bar.

The song is NOT in the repo (shows/audio.py finds it as music/maia-maia.mp3) and neither is its lyrics page. What is here is the show.

THE GRID. 170.0 BPM, bar 0 at 0.137 s, so bar n starts at 0.137 + 1.411765 n seconds. The kick fitter first said 113.33 BPM, which is
two thirds of it (it counted dotted beats); fitted between 168 and 172, the kicks give 170.006 and the high band 170.003. Attacks averaged over
sixteen bars at a time rise 4.5 to 7 ms after a grid laid from 0.131 s, on the bar line and on both snares, in all three drum sections alike:
hence 0.137. The song is 128 bars, every change on a multiple of eight. The sub bass (under 60 Hz) sits 26 dB under its full level through
bar 30 and is all there from bars 32 and 80 (45.31 and 113.08 s); it leaves again at bar 112.

    bars   0-15   the hand drum on every beat, held chords, no voice
    bars  16-31   the chant, turns 1 and 2; noise rises from bar 28 and the drums drop out under it at 30
    bars  32-47   DROP 1, turns 3 and 4 over the break. Break one: snares on beat 2 and on the "and" of beat 3
    bars  48-63   the voice gone; chopped stabs and break two: the snare on beat 3, a half-time backbeat
    bars  64-79   the hats and breaks out, the bass still in: turn 5, then turn 6 with the riser again
    bars  80-95   DROP 2: break one and bass, no chant, whistles falling at bar 82
    bars  96-111  break two and the stabs again, the same audio as bars 48-63 for most of it (r 0.94-0.99 in bars 98-108)
    bars 112-127  drums and bass gone: turns 7 and 8, the last chord held from 125.5 and faded out by 127.5

THE CHANT is ONE eight-bar recording, sung eight times: bars 16, 24, 32, 40, 64, 72, 112 and 120. Compared bar by bar in the voice's band
each turn matches the clearest one (112) at r 0.74 to 0.98, except under the risers (bars 29-31, 77-79) and at the ends of turns 4 and 8,
where a chord is held instead of the last phrase. It is four phrases of two bars, each starting at the bar line of an even bar, give or take
half a beat (the voice slides into its notes, so no finer than that). The pictures land on those bar lines: `PHRASES`.

THE PAGE does not fit the recording: it has twelve different lines and no repeats, and this voice sings the same eight bars every time.
Nothing here can say which of its lines is sung when, so none of its words go on the wall. Its three verses are used only as a story, in
order (a night and a pulse; an echo and a dance of shadows; climbing, a fire, home), a picture a phrase. The one thing written is the
title, eight times, and the credits. The show is the same with and without the page.

WHAT IT IS: a rainforest that is also a breakbeat. The lead is a TOUCAN, always white with a gold bill. It wakes to a drum somewhere in the
trees, follows it, finds that the drum is a tree, flies with it, and goes home to another toucan. THE MOTIF is a TREE RING: a cut trunk that is
also a drum skin and a record. It starts as one ring and has one more each time it comes back, until the wood splits, and at the peak it
turns in every colour.

  * 0-15: haze and nothing else for ten bars, light coming down through leaves; then the moon, a fern uncurling, one ring, the title grown on
    vines, the toucan asleep.
  * 16-31: it wakes, looks, calls. Two rings with a heart in them: the pulse is in the wood. Vines grow a length a phrase; the log drum.
  * 32-47: the break as tree rings. The list `rings` has a step an eighth: rings push out on the shuffles and the wood splits, white, on the two
    snares, exactly where break one has them. Between the lists: take-off, a fire, home, frame drum, a dancer, a frog.
  * 48-63: `split` moves the white crack to beat 3, where break two has it. The stabs are a tree frog; the projector's own SNAKE goes by.
  * 64-79: dark forest, mostly green: long beams, echoes, a dancer seen through a leaf, the projector's own LEAVES; then climbing, the tallest tree.
  * 80-95: gold and white. No voice, so the bird flies; it stoops as the whistles fall. The projector's own PARROT goes by.
  * 96-111: THE PEAK, the only rainbow: carnival.
  * 112-127: the lit nest, two toucans, the credits, bill to bill, the title, one ring, dark.

COLOUR: leaf green, gold for orange, white. A little red in the fires; never more than three at once before bar 96.
ITS OWN: long flat leaves, rings and hanging lines instead of stars and lattices; the drums drawn as wood, on the hits of the actual breaks.
Lettering is cut for this song from straight strokes: the title's letters are leaves (A), a trunk (I) and a pair of hills (M).
"""

from __future__ import annotations

import math
import random
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion as m

TITLE = "Maia Maia"
ARTIST = "Nia Archives, CLIPZ"
CREDITS = ("NIA ARCHIVES", "CLIPZ")
AUDIO = "music/maia-maia.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "maia-maia-lyrics.txt"
DURATION = 181.499

BPM = 170.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.137
END = 128
G = m.Grid(BPM)
GAP = 0.41                                    # from one cue landing to the next one's send: the 0.3 s the projector needs, a tenth in hand
BLACKOUT = 0.8                                # at least this long in the dark before a drop

SECTIONS = ((0, "light through the leaves"), (10, "the forest at night"), (16, "the chant: it wakes"), (24, "the chant: vines"), (30, "riser"),
            (32, "DROP 1: the break is a tree"), (40, "drop 1: the clearing"), (48, "the stabs: the frog"), (64, "dark forest"), (72, "climbing"),
            (78, "riser"), (80, "DROP 2: flight"), (96, "THE PEAK: carnival"), (112, "home"), (116, "credits"), (124, "the last ring"))
DROPS = (32, 48, 80, 96)                      # each a list, whole on the downbeat, out of the dark
PEAK = 96
TURNS = (16, 24, 32, 40, 64, 72, 112, 120)    # the eight-bar chant, each time it is sung
PHRASES = tuple(t + 2 * i for t in TURNS for i in range(4))
SNARES = ((1.0, 2.5), (2.0,))                 # beats after the bar line: break one (bars 32-47, 80-95), break two (48-63, 96-111)
_seeded = random.Random("maia-maia")
HAZE_DROPS = tuple(n for n in DROPS if _seeded.random() < 1 / 3)
BUILTINS = {54: "prog:animation_a:41", 68: "prog:animation_a:27", 90: "prog:animation_a:5"}      # a snake, leaves, a parrot: two bars each
WORD = TITLE.upper()

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")
LEAF, BIRD, WOOD, FIRE, MOON = ("green", "white"), ("white", "yellow"), ("yellow", "white"), ("red", "yellow"), ("green", "cyan")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  drop 1' for a time in the song."""
    b = (t - BAR0) / BAR
    return f"bar {b:5.1f}  {next((name for first, name in reversed(SECTIONS) if b >= first - 1e-6), SECTIONS[0][1])}"


def lyrics_source() -> str:
    """The pasted page, if it is there. The show does not depend on it: see THE PAGE above."""
    return LYRICS_FILE.read_text(encoding="utf-8") if LYRICS_FILE.is_file() else ""


# --- this song's pictures, in a box of -100..100: role 0 the main colour, role 1 the accent ---------------------------------------

_arc, _all = icons.arc, icons.arrange


def _r(points) -> list:
    return [[round(x, 1), round(y, 1)] for x, y in points]


def _bill(open_: float = 0) -> list:
    """The big bill, its tip to the right: one curved horn, or two halves with a gap to call through."""
    if not open_:
        return [(1, [[14, 64], [44, 74], [78, 64], [98, 36], [96, 14], [78, 32], [46, 38], [16, 36]]), (1, [[16, 50], [52, 56], [90, 34]])]
    return [(1, [[14, 64], [42, 84], [76, 84], [100, 62], [70, 66], [16, 50]]), (1, [[16, 46], [48, 38], [78, 12], [44, 16], [14, 34]])]


def _toucan(k: int = 0) -> list:
    """The lead: a toucan on a branch. 0 looking, 1 calling, 2 leaning back to call, 3 asleep with its bill tucked down."""
    body = [[14, 64], [0, 80], [-26, 78], [-42, 54], [-48, 10], [-58, -34], [-80, -92], [-58, -96], [-36, -52], [-4, -44], [18, -16], [22, 14], [14, 36]]
    branch = (0, [[-96, -56], [-10, -50], [96, -62]])
    eye = (1, _arc(-4, 58, 8, 8, 90, 450, 4))
    if k == 3:
        return [(0, body), (1, [[14, 60], [40, 40], [44, 6], [30, -12], [24, 14], [14, 36]]), (1, [[-14, 58], [-2, 54]]), branch]
    bird = [(0, body), *_bill(k), eye]
    if k == 2:
        bird = _all(bird, turn=18, dx=-6, dy=2)
    return bird + [branch]


def _flight(k: int = 0) -> list:
    """The toucan in the air, bill first: both wings up, both wings down, gliding on them."""
    body = [[30, 16], [8, 20], [-36, 10], [-98, 18], [-92, -12], [-36, -14], [8, -14], [30, -4]]
    bill = [[30, 16], [60, 28], [90, 14], [100, -12], [78, -2], [30, -4]]
    near, far = (([[-34, 9], [-74, 58], [-66, 96], [-28, 70], [4, 20]], [[-10, 16], [-20, 62], [6, 94], [26, 60], [14, 20]]),
                 ([[-34, -13], [-72, -56], [-62, -94], [-24, -68], [4, -14]], [[-8, -14], [-14, -58], [12, -88], [28, -54], [16, -12]]),
                 ([[-34, 9], [-86, 40], [-82, 64], [-24, 46], [4, 20]], [[-34, -13], [-64, -44], [-40, -58], [-4, -34], [6, -14]]))[k % 3]
    return [(0, body), (1, bill), (0, near), (0, far), (1, _arc(18, 7, 5, 5, 90, 450, 4))]


def _pair(k: int = 0) -> list:
    """Two toucans on one branch: 0 apart, 1 bill to bill."""
    near = (0, 10)[k % 2]
    one = [(0, [[14, 64], [0, 80], [-26, 78], [-42, 54], [-48, 10], [-78, -80], [-54, -84], [-34, -44], [2, -40], [20, -8], [14, 36], [14, 64]]),
           (1, [[14, 64], [44, 74], [78, 64], [98, 36], [78, 32], [46, 38], [14, 36]])]
    left = _all(one, scale=0.52, dx=-54 + near, dy=(0, 6)[k % 2], turn=(0, 8)[k % 2])
    right = [(role, [[-x, y] for x, y in s]) for role, s in left]
    heart = [(1, [[0, 62], [-16, 80], [-8, 92], [0, 84], [8, 92], [16, 80], [0, 62]])] if k % 2 else []
    return left + right + [(0, [[-98, -26], [0, -30], [98, -26]])] + heart


def _tree_ring(k: int = 0) -> list:
    """THE MOTIF: a cut trunk. One ring at first, a ring more each step, all a little off centre; from the third the wood splits."""
    n = min(k, 4) + 1
    def ring(r: float, i: int, points: int) -> list:
        return _r([(-7 * (4 - i) / 4 + r * (1 + 0.055 * math.sin(3 * t + i)) * math.cos(t), 5 * (4 - i) / 4 + r * (1 + 0.05 * math.sin(2 * t + 2 * i)) * math.sin(t))
                   for t in (2 * math.pi * j / points for j in range(points + 1))])
    radii = (24, 42, 60, 77, 94)
    out = [(int(i % 2 == 1), ring(radii[i], i, (10 if n == 1 else 6, 8, 9, 10, 12)[i])) for i in range(n)]
    return out + ([(1, [[6, 2], [40, 16], [58, 12], [96, 30]])] if k >= 4 else [])


def _log_drum(k: int = 0) -> list:
    """A drum hewn from the trunk, its head the cut face: 0 still, 1 struck, 2 struck harder."""
    top, low = _arc(0, 34, 62, 22, 0, 360, 12), _arc(0, -74, 46, 16, 180, 360, 6)
    out = [(0, top), (0, [[-62, 34], [-46, -74]]), (0, [[62, 34], [46, -74]]), (0, low), (1, _arc(0, 34, 26, 9, 0, 360, 6)),
           (1, [[-58, 6], [-34, -76], [-14, 12], [8, -88], [26, 12], [42, -78], [58, 6]])]
    if k:
        out += [(1, _r([(math.cos(math.radians(a)) * 34, 56 + math.sin(math.radians(a)) * 10), (math.cos(math.radians(a)) * (56 + 14 * k), 60 + math.sin(math.radians(a)) * (24 + 10 * k))]))
                for a in ((50, 130) if k == 1 else (25, 65, 115, 155))]
    return out


def _split_leaf(k: int = 0) -> list:
    """One big leaf with slots cut towards its rib: 0 hanging, 1 turned up to the light, 2 with two holes of light in it."""
    half = [[0, -96], [34, -74], [54, -50], [16, -34], [68, -38], [82, -8], [20, 0], [84, 8], [80, 42], [22, 32], [70, 60], [40, 84], [10, 78], [0, 60]]
    leaf = [(0, half), (0, [[-x, y] for x, y in half]), (1, [[0, 100], [0, -74]])]
    if k % 3 == 2:
        leaf += [(1, _arc(-34, 60, 7, 9, 0, 360, 4)), (1, _arc(34, -18, 7, 9, 0, 360, 4))]
    return _all(leaf, turn=(-16, 20, 0)[k % 3])


def _liana(k: int = 0) -> list:
    """Vines hanging from the canopy, longer each step; the last one has a flower on its end."""
    drop = (0.34, 0.58, 0.8, 1.0)[k % 4]
    def vine(x: float, reach: float, phase: float) -> list:
        n = max(3, round(9 * reach * drop))
        return _r([(x + 13 * math.sin(phase + 5.2 * j / 9), 98 - 196 * j / 9) for j in range(n + 1)])
    vines = [vine(-66, 0.8, 0), vine(0, 1.0, 1.4), vine(66, 0.9, 3)]
    out = [(0, v) for v in vines]
    for v, side in zip(vines, (-1, 1, 1)):
        for j in range(1, len(v) - 1, 3):
            x, y = v[j]
            out.append((1, [[x, y], [x + 24 * side, y + 14], [x + 30 * side, y - 8], [x, y]]))
    return out + ([(1, _arc(vines[1][-1][0], -88, 12, 12, 0, 360, 5))] if k % 4 == 3 else [])


def _shaker(k: int = 0) -> list:
    """A woven basket shaker with its handle, thrown one way, then the other, the seeds rattling inside."""
    basket = [(0, [[-18, 26], [-50, -20], [-56, -72], [56, -72], [50, -20], [18, 26], [-18, 26]]), (0, _arc(0, 30, 34, 56, 0, 180, 8)),
              (1, [[-50, -20], [50, -20]]), (1, [[-54, -46], [54, -46]]), (1, [[-34, -46], [-17, -20], [0, -46], [17, -20], [34, -46]])]
    swing = [(1, _arc(0, 0, 94, 94, *((196, 236), (304, 344))[k % 2], 3))]
    return _all(basket, turn=(-24, 24)[k % 2]) + swing


def _pandeiro(k: int = 0) -> list:
    """A frame drum with jingles in its rim: 0 tipped back, 1 struck, the jingles jumping."""
    out = [(0, _arc(0, 0, 76, 76, 90, 450, 14)), (0, _arc(0, 0, 54, 54, 90, 450, 10))]
    for a in (30, 90, 150, 210, 270, 330):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        r = (65, 84)[k % 2]
        out.append((1, _r([(r * c - 14 * s, r * s + 14 * c), (r * c + 14 * s, r * s - 14 * c)])))
    return out + ([(1, [[-26, -14], [0, 22], [26, -14], [-26, -14]])] if k % 2 else [])


def _fiddlehead(k: int = 0) -> list:
    """A fern opening: a tight curl, half out, then a whole frond."""
    if k % 3 == 2:
        out = [(0, [[-30, -98], [-12, -30], [4, 30], [40, 84]])]
        for x, y, w in ((-20, -60, 46), (-10, -24, 58), (0, 14, 50), (18, 50, 34)):
            out += [(1, [[x - w, y + 30], [x, y], [x + w, y + 4]])]
        return out
    turns, r0 = ((2.1, 56), (1.2, 66))[k % 3]
    n = round(turns * 9)
    curl = [(r0 * (1 - 0.82 * j / n) * math.cos(math.radians(180) - 2 * math.pi * turns * j / n), 34 + r0 * (1 - 0.82 * j / n) * math.sin(math.radians(180) - 2 * math.pi * turns * j / n)) for j in range(n + 1)]
    out = [(0, _r([(-28, -98), (-44, -40), *curl]))]
    return out + [(1, [[-32, -80], [-62, -62]]), (1, [[-38, -58], [-8, -48]]), *([(1, [[-46, -30], [-80, -10]]), (1, [[-50, 0], [-14, -20]])] if k % 3 else [])]


def _frog(k: int = 0) -> list:
    """A tree frog from the front, all eyes and toes: 0 crouched, 1 its mouth open to sing, 2 leaping."""
    eyes = [(1, _arc(x, 46, 20, 20, 90, 450, 8)) for x in (-38, 38)] + [(1, [[x, 58], [x, 34]]) for x in (-38, 38)]
    head = (0, [[-20, 44], [20, 44], [58, 36], [70, 4], [40, -22], [-40, -22], [-70, 4], [-58, 36]])
    if k % 3 == 2:
        legs = [(0, [[s * 44, -20], [s * 30, -56], [s * 62, -72], [s * 44, -98], [s * 74, -96]]) for s in (-1, 1)] + [(0, [[s * 66, 6], [s * 96, 34], [s * 98, 62]]) for s in (-1, 1)]
        return eyes + [head, (1, _arc(0, 12, 34, 14, 200, 340, 4))] + legs
    legs = [(0, [[s * 58, -12], [s * 92, -34], [s * 60, -64], [s * 96, -72]]) for s in (-1, 1)] + [(0, [[s * 24, -24], [s * 28, -68], [s * 10, -78]]) for s in (-1, 1)]
    return eyes + [head] + legs + ([(1, _arc(0, 12, 40, 12, 200, 340, 4))] if k % 3 == 0 else [(1, _arc(0, 4, 26, 15, 0, 360, 8)), (1, [[-82, 24], [-98, 34]]), (1, [[82, 24], [98, 34]])])


def _butterfly(k: int = 0) -> list:
    """A forest butterfly, wings open, then half shut."""
    w = (1.0, 0.45)[k % 2]
    wing = [[4, 10], [40, 70], [86, 78], [92, 40], [50, 4], [76, -28], [58, -70], [22, -56], [4, -10]]
    out = [(0, [[s * x * (w if x > 4 else 1), y] for x, y in wing]) for s in (-1, 1)]
    out += [(1, _r([(s * w * (62 + 12 * math.cos(t)), 50 + 12 * math.sin(t)) for t in (math.pi * j / 2 for j in range(5))])) for s in (-1, 1)]
    return out + [(1, [[0, 28], [0, -44]]), (1, [[-18, 62], [0, 28], [18, 62]])]


def _forest_moon(k: int = 0) -> list:
    """The moon through a gap in the leaves: 0 half hidden, 1 clear, with two leaves blown aside."""
    d = (0, 26)[k % 2]
    moon = [(1, _arc(0, 14, 58, 58, 90, 450, 14))]
    leaf = lambda s, y: (0, [[s * (100), y - 24], [s * (62 + d), y - 14], [s * (22 + d), y + 14], [s * (60 + d), y + 26], [s * (100), y + 12]])
    return moon + [leaf(-1, -34), leaf(1, -48), leaf(1, 60), leaf(-1, 72)] + ([(1, [[-14, 34], [4, 26]]), (1, [[-22, -2], [12, -10]])] if k % 2 else [])


def _big_tree(k: int = 0) -> list:
    """The tall one: buttress roots, a straight trunk, a flat crown; on the second step a doorway of light in the trunk."""
    crown = [[-20, 30], [-70, 30], [-96, 50], [-72, 72], [-40, 72], [-18, 94], [22, 92], [42, 72], [78, 70], [96, 48], [70, 30], [20, 30]]
    out = [(0, crown), (0, [[-14, 30], [-14, -40], [-34, -72], [-78, -96]]), (0, [[14, 30], [14, -40], [34, -72], [78, -96]]), (0, [[-6, -52], [-18, -96]]), (0, [[6, -52], [20, -96]])]
    if k % 2:
        out = _all(out, dx=0) + [(1, [[-6, -40], [-6, -10], [0, 0], [6, -10], [6, -40]]), (1, [[-50, 50], [-26, 44]]), (1, [[24, 56], [52, 48]])]
    return out


def _nest_lights(k: int = 0) -> list:
    """Home: a nest of twigs on a branch, a light in it; then the light bigger, with rays."""
    nest = [(0, _arc(0, -20, 72, 42, 184, 356, 8)), (0, [[-98, 4], [-64, -20], [-30, -12], [0, -22], [32, -12], [64, -20], [96, 2]]),
            (0, [[-86, -26], [-40, -36], [-52, -52], [0, -40], [50, -54], [40, -34], [88, -30]]),
            (0, [[-100, -74], [-30, -62], [40, -66], [100, -56]]), (0, [[-74, -70], [-92, -96], [-62, -88], [-74, -70]]), (0, [[70, -62], [92, -88], [58, -84], [70, -62]])]
    if k % 2 == 0:
        return nest + [(1, _arc(0, -14, 24, 28, 0, 180, 6))]
    rays = [(1, _r([(50 * math.cos(math.radians(a)), 2 + 50 * math.sin(math.radians(a))), (90 * math.cos(math.radians(a)), 2 + 90 * math.sin(math.radians(a)))])) for a in (30, 60, 90, 120, 150)]
    return nest + [(1, _arc(0, -14, 34, 42, 0, 180, 7))] + rays


MINE = {"canopy_toucan": icons.Icon(_toucan, 4, {8: 160}, "a toucan on a branch: looking, calling, calling louder, asleep"),
        "toucan_flight": icons.Icon(_flight, 3, {11: 170}, "a toucan flying bill first: wings up, wings down, gliding"),
        "toucan_pair": icons.Icon(_pair, 2, {11: 110}, "two toucans on one branch, then bill to bill under a heart"),
        "tree_ring": icons.Icon(_tree_ring, 5, {6: 170}, "a cut trunk growing a ring a step, split at last; it is also a drum skin and a record"),
        "log_drum": icons.Icon(_log_drum, 3, {8: 160}, "a drum hewn from a trunk: still, struck, struck harder"),
        "split_leaf": icons.Icon(_split_leaf, 3, {8: 165}, "one big slotted leaf: hanging, turned up, with holes of light"),
        "hanging_vines": icons.Icon(_liana, 4, {11: 160}, "three vines growing down the wall, longer each step, a flower at the last"),
        "samba_shaker": icons.Icon(_shaker, 2, {11: 170}, "a woven samba shaker thrown one way, then the other"),
        "jingle_drum": icons.Icon(_pandeiro, 2, {6: 190}, "a frame drum with jingles, then struck"),
        "fern_curl": icons.Icon(_fiddlehead, 3, {11: 130}, "a fern unrolling: a curl, half out, a frond"),
        "tree_frog": icons.Icon(_frog, 3, {11: 150}, "a tree frog: crouched, singing, leaping"),
        "forest_butterfly": icons.Icon(_butterfly, 2, {8: 190}, "a butterfly, wings open, then half shut"),
        "forest_moon": icons.Icon(_forest_moon, 2, {11: 100}, "the moon through a gap in the leaves, then clear"),
        "buttress_tree": icons.Icon(_big_tree, 2, {8: 150}, "a tall rainforest tree, then with a door of light in its trunk"),
        "lit_nest": icons.Icon(_nest_lights, 2, {11: 90}, "a nest with a light in it, then shining: home")}
icons.add(MINE, {name: (energy, {"safari", *tags}) for name, energy, tags in (
    ("canopy_toucan", 3, ("animal",)), ("toucan_flight", 4, ("animal",)), ("toucan_pair", 2, ("animal", "love")), ("tree_ring", 4, ("spin", "music")),
    ("log_drum", 4, ("music",)), ("split_leaf", 2, ()), ("hanging_vines", 2, ("calm",)), ("samba_shaker", 4, ("music", "party")), ("jingle_drum", 4, ("music", "party")),
    ("fern_curl", 1, ("calm",)), ("tree_frog", 3, ("animal", "playful")), ("forest_butterfly", 2, ("animal",)), ("forest_moon", 1, ("calm",)),
    ("buttress_tree", 2, ()), ("lit_nest", 1, ("calm", "story")))})


# --- the title: letters cut from straight strokes ------------------------------------------------------------------------------------

def _maia(sway: float = 0) -> list:
    """One MAIA in a box 200 wide and 100 high: hills, a leaf, a trunk, a leaf. Role 0 the letters, role 1 the ribs."""
    leaf = lambda x: [(0, [[x - 25, -50], [x - 17, 4], [x, 50], [x + 17, 4], [x + 25, -50]]), (1, [[x - 18, -8], [x + 18, -8]])]
    return [(0, [[-98, -50], [-92, 50], [-67, -14], [-42, 50], [-36, -50]]), *leaf(0), (0, [[42, 50], [42, -50]]), *leaf(75)]


def maia(colors: tuple, width: float, height: float, x: float = 0, y: float = 0, each: bool = False) -> list[list[int]]:
    """The word once, `width` and `height` in projector units, centred on (x, y)."""
    parts = [(role, [[px * width / 200, py * height / 100] for px, py in s]) for role, s in _maia()]
    return icons.render(parts, colors, 100, x, y, each=each)


def _lines(strokes: list, color: str) -> list[list[int]]:
    return art.to_points([[list(p) for p in s] for s in strokes], art.COLORS[color], steps=2)


def the_title(k: int) -> tuple[list[list[int]], dict, str]:
    """The title, another way every time. Only ever bent (cnf 11): a word that turns over reads backwards."""
    if k == 0:
        hang = _lines([[[x, 330], [x, 178]] for x in (-190, 0, 126)], "green") + _lines([[[x, 330], [x, -36]] for x in (-300, 300)], "green")
        return maia(LEAF, 540, 190, 0, 80) + maia(LEAF, 540, 190, 0, -150) + hang, {11: 115}, "hanging from the canopy on vines"
    if k == 1:
        return maia(WOOD, 600, 210, 0, 128) + maia(("white", "yellow"), 600, 210, 0, -128) + m.sheets((0,), "red"), {11: 130}, "cut in gold and white, one above the other"
    if k == 2:
        ring = [p for r in (330, 296) for p in _lines([_arc(0, 0, r, r, 90, 450, 14)], "green")]
        return ring + maia(("white", "yellow"), 440, 190), {11: 110}, "once, inside the tree ring"
    if k == 3:
        return maia(("green", "green"), 380, 170, -130, 190) + maia(LEAF, 380, 170, 130, -20) + _lines([[[-320, -220], [-150, -190], [60, -230], [320, -200]]], "green"), {11: 90}, "coming through the undergrowth, a step at a time"
    if k == 4:
        ridge = _lines([[[-325, -250], [-210, -205], [-90, -262], [40, -200], [170, -258], [325, -215]]], "red")
        return maia(("yellow", "white"), 620, 330, 0, 30) + ridge, {11: 140}, "once, as tall as the wall, gold over a red ridge"
    if k == 5:
        return maia(SIX, 610, 220, 0, 135, each=True) + maia(SIX[::-1], 610, 220, 0, -135, each=True), {11: 125}, "in every colour"
    if k == 6:
        return maia(SIX[2:] + SIX[:2], 560, 300, each=True) + m.sheets((-240, 240), "yellow"), {11: 125}, "once more in every colour, between two sheets"
    return icons.icon("toucan_pair", 1, BIRD, 120, 0, 215) + maia(LEAF, 500, 150, 0, 10) + maia(LEAF, 500, 150, 0, -180), {11: 110}, "under two toucans"


# --- the beam lists: steps of one bar or half a bar, for Grid.fit ----------------------------------------------------------------------

W, V, Y, R, C = m.WHITE, m.GREEN, m.GOLD, m.RED, m.CYAN
_a = lambda picture, **ch: m.spec(picture, "arcs", **ch)          # noqa: E731
_l = m.spec


def rings(a, b, k=0):
    """The break as a tree: a ring pushed out on every eighth, the wood splitting on break one's two snares."""
    crack = ((m.WEDGES, m.STAR12), (m.STAR8, m.WEDGES), (m.STAR12, m.STAR8))[k % 3]
    size = lambda s: _a((m.RING, m.WAVY_RING, m.DASH_RING)[k % 3], color=a, size=s, rotate=205, zoom=170, hmove=(0, 200, 0)[k % 3])
    return [size(80), size(20), _l(crack[0], color=b, rotate=236), size(95), size(30), _l(crack[1], color=b, rotate=246), size(60), _a(m.SAW_RING, color=a, rotate=225)]


def split(a, b, k=0):
    """Break two as a tree: rings for two beats, the wood splitting on beat three, then chips flying."""
    crack = (m.STAR12, m.STAR8, m.WEDGES)[k % 3]
    ring = (m.WAVY_RING, m.RING, m.SAW_RING)[k % 3]
    return [_a(ring, color=a, size=100, rotate=210), _a(ring, color=a, size=60, rotate=220), _a(ring, color=a, size=20, rotate=230), _a(m.IRIS, color=a, rotate=240),
            _l(crack, color=b, rotate=248), _l(m.SHARDS, color=a, rotate=232, zoom=200), _l(m.BLADES, color=b, rotate=214, zoom=200), _l(m.SHARDS, color=a, rotate=244)]


def canopy(a, b, k=0):
    """Fans of light coming down through leaves, swinging from side to side."""
    angles = ((0, 10, 54, 6), (8, 0, 58, 48), (56, 4, 12, 0))[k % 3]
    return [_l((m.FAN5, m.WEDGES)[i % 2], color=(a, b)[i // 2 % 2], rotate=angles[i % 4], hmove=(205, 215)[i % 2], vmove=(0, 200)[k % 2]) for i in range(8)]


def lianas(a, b, k=0):
    """Hanging lines that ripple and swing."""
    return [_l((m.BARS, m.ZIGZAG)[i % 2], color=(a, a, b, a)[i % 4], rotate=(64, 32)[i % 2], wave=(190, 160)[i % 2], hmove=(210, 220)[(i + k) % 2]) for i in range(8)]


def shake(a, b, k=0):
    """A shaker in sixteenths: a short row of beams flicked left and right."""
    return [_l((m.BARS, m.ZIGZAG, m.STAIRS, m.ZIGZAG)[(i + k) % 4], color=b if i % 4 == 0 else a, rotate=(56, 8)[i % 2], size=(0, 60)[i % 2], hmove=(225, 235)[i % 2]) for i in range(12)]


def blossom(a, b, k=0):
    """Flowers opening and spinning, a new one every beat."""
    order = (m.BLOOM, m.FLOWER, m.PETALS, m.SWIRL)
    return [_a(order[(i + k) % 4], color=(a, b)[i % 2], rotate=(215, 240)[i % 2], zoom=(190, 205)[i % 2], size=(40, 0)[i % 2]) for i in range(6)]


def bill(a, b, k=0):
    """The big bill, snapping open and shut on the eighths."""
    return [_l((m.VEE, m.LINE, m.HOURGLASS, m.LINE)[(i + k) % 4], color=(a, b)[i // 2 % 2], rotate=(32, 32, 28, 36)[i % 4], zoom=(200, 0)[i % 2], hmove=215, vmove=(0, 205)[i // 4 % 2]) for i in range(8)]


def feathers(a, b, k=0):
    """Blades and pinwheels: feathers thrown round by the wing beats."""
    order = (m.BLADES, m.PINWHEEL, m.TREFOIL, m.BLADES)
    return [_l(order[(i + k) % 4], color=(a, b)[i % 2], rotate=(236, 212)[i % 2], zoom=205, size=(0, 40)[i // 2 % 2]) for i in range(8)]


def stoop(a, b, k=0):
    """Something falling out of the sky with a whistle: a ring shrinking away, a V coming down, again."""
    fall = [_a(m.SPIRAL, color=a, size=s, rotate=240, vmove=205) for s in (0, 60, 120, 180)]
    return fall + [_l(m.VEE, color=b, size=s, rotate=64, vmove=225) for s in (0, 50, 100)] + [m.OFF]


def roots(a, b, k=0):
    """Roots gripping: three-armed stars and crosses that jump a notch and pump."""
    order = (m.Y3, m.CROSS, m.Y3, m.X)
    return [_l(order[(i + k) % 4], color=(a, b)[i % 2], rotate=(64 - 9 * i) % 65, zoom=210, hmove=(0, 200)[i // 2 % 2], vmove=(200, 0)[i // 2 % 2]) for i in range(8)]


def undergrowth(a, b, k=0):
    """Crossing stems pushed aside, dark between them."""
    return [m.OFF if i % 3 == 2 else _l((m.X, m.HOURGLASS, m.DIAMOND)[(i + k) % 3], color=b if i % 6 == 0 else a, rotate=(8 * i) % 65, zoom=205, hmove=(210, 0)[i % 2], vmove=(0, 210)[i % 2]) for i in range(9)]


def river(a, b, k=0):
    """Water at the foot of the trees: arches and a rippling sheet, sliding."""
    return [(_l(m.LINE, color=b, rotate=32, wave=210, vmove=200) if i % 3 == 2 else _a((m.ARCHES, m.SINE)[(i + k) % 2], color=a, rotate=64, wave=190, hmove=215, zoom=170)) for i in range(6)]


LISTS = {f.__name__: f for f in (rings, split, canopy, lianas, shake, blossom, bill, feathers, stoop, roots, undergrowth, river)}


# --- the score ----------------------------------------------------------------------------------------------------------------------

class Score(m.Score):
    """The cue list being written. Everything is whole on its moment or noted in `missed`; nothing is timed by waits inside a frame."""

    def __init__(self) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.missed: list[str] = []
        self.rainbow = False

    def room(self, at: float) -> int:
        """As the kit's, but keeping a full tenth of a second in hand on every send."""
        return super().room(at - (GAP - m.CUE_GAP))

    def pic(self, n: float, beat: float, what: str, points, motion_: dict, look: str = "", text: str | None = None, least: float = 0.75):
        """One frame, whole on bar n + beat, thinned to the room since the cue before."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(8, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = m.hard_fit(points, room)
        reach = art.frame_bounds(points)
        if reach > 338:
            points = art.shift(points, scale=336 / reach)
        return self._add(show.frame(at, what, points, motion_), text=text, look=look)

    def icon(self, n: float, beat: float, name: str, k: int, colors: tuple, what: str, size: float = 290, motion_: dict | None = None, plus: list | None = None, least: float = 0.75, **how):
        """A picture on its phrase. In the rainbow every stroke takes its own colour."""
        points = icons.icon(name, k, SIX if self.rainbow else colors, size, each=self.rainbow, **how)
        return self.pic(n, beat, what, points + (plus or []), dict(motion_ or icons.ICONS[name].motion), f"icon:{name}", least=least)

    def run(self, n: float, beat: float, name: str, what: str, specs: list[tuple], beats: float):
        """A list, if it can be sent in time."""
        at, last, specs = bar(n, beat), self.last(bar(n, beat)), specs[:14]
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, what, scenes)
            seconds = show.cue_seconds(cue.commands[:1] if last is not None and show.is_program(last) else cue.commands)
            if last is None or at - seconds - last.at >= GAP:
                return self._add(cue, scenes=scenes, look=f"list:{name}")
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {what} (no time to send the list)")
                return None
            specs = specs[:-1]                  # the end of the pattern goes, not its rhythm

    def beams(self, n: float, beat: float, name: str, a: int = V, b: int = W, k: int = 0, beats: float = 4):
        """One of LISTS. One that starts inside a bar is turned round, so its steps still fall on the drums they were written for."""
        steps = LISTS[name](a, b, k)
        if name in ("rings", "split"):
            shift = round(beat * 2) % 8
            steps = steps[shift:] + steps[:shift]
        if self.rainbow:
            steps = [x if x is m.OFF else (x[0], x[1], {**x[2], "color": m.RAINBOW[(i + k) % 7]}) for i, x in enumerate(steps)]
        return self.run(n, beat, name, LISTS[name].__doc__.split(":")[0].split(",")[0].strip().rstrip("."), steps, beats * len(steps) / len(LISTS[name](a, b, k)))

    def haze(self, n: float, beat: float, name: str, colors: tuple):
        """A sheet, fan or tunnel of beams from the library: few points, for the air."""
        for cue in self.look(n, f"haze:{name}", beat, 4, colors=colors):
            cue.look = f"haze:{name}"

    def logo(self, n: float, beat: float, name: str, colors: tuple, motion_: dict):
        """One of the library's A-Knot looks."""
        from ..library import get
        cue = get(f"logo:{name}").cues(bar(n, beat), colors=colors)[0]
        self.pic(n, beat, f"The A-Knot: {name.replace('knot_', '')}", cue.points, motion_, look=f"logo:{name}", least=0.7)

    def builtin(self, n: float):
        """One of the projector's own animations, two bars long."""
        from ..library import get
        for cue in get(BUILTINS[n]).cues(bar(n), hold=2 * BAR):
            self._add(cue, look=BUILTINS[n])

    def title(self, n: float, k: int, beat: float = 0):
        points, motion_, how = the_title(k)
        self.pic(n, beat, f"THE TITLE, {how}", points, motion_, f"title:{k}", WORD)

    def rise(self, n: float, beat: float, beats: float, lit, between, what: str):
        """An accelerating chase between two looks, cut off by the dark before the drop."""
        scenes = G.riser(lit, beats, 0.3, 0.1, between)
        self._add(show.program(bar(n, beat), what, scenes), scenes=scenes, look="riser")

    def drop(self, n: int, steps: list[tuple], beats: float, what: str):
        """Dark, then a list whole on the downbeat (a drawing would trace itself in early)."""
        cue = show.program(bar(n), what, G.fit(steps, beats))
        self.dark(bar(n) - max(BLACKOUT, cue.seconds + GAP + 0.01), f"dark before bar {n}")
        self._add(cue, scenes=G.fit(steps, beats), look="drop")


def _knot_in_ring(k: int, colors: tuple, size: float = 280) -> list[list[int]]:
    """The motif with the A-Knot at its heart: the outer rings only, the mark where the first ones were."""
    outer = icons.ICONS["tree_ring"].draw(4)[5 - k:5]
    return icons.render(outer, colors, 340) + brand.knot("white", size=size, y=0, budget=60)


def _intro(s: Score) -> None:
    """Bars 0-15. Haze for ten bars, then the forest at night. Each look is up two bars, on the chords' changes."""
    s.dark(-1.0, "dark")
    s.haze(0, 1, "light_sheet_sweep", ("green",))
    s.haze(2, 0, "searchlights", ("green", "white"))
    s.haze(3, 2, "fan_swing", ("green",))
    s.haze(5, 0, "breathing_cone", ("green", "white"))
    s.beams(6, 2, "canopy", V, V, 0, 8)
    s.haze(8, 0, "laser_harp", ("green", "white"))
    s.haze(9, 0, "three_planes", ("green", "white"))
    s.icon(10, 0, "forest_moon", 0, ("green", "white"), "The moon behind leaves", 300, {11: 150})
    s.icon(11, 0, "forest_moon", 1, ("green", "white"), "The leaves blow aside", 300, {11: 195})
    s.icon(12, 0, "fern_curl", 0, LEAF, "A fern, tight shut", 290, {8: 150})
    s.icon(12, 3, "fern_curl", 1, LEAF, "It uncurls", 290, {8: 160})
    s.icon(13, 1.5, "tree_ring", 0, WOOD, "THE MOTIF: one ring", 620, {6: 205, 11: 120})
    s.title(14, 0)
    s.icon(15, 1, "canopy_toucan", 3, BIRD, "A toucan, asleep", 290, {11: 140})


def _wakes(s: Score) -> None:
    """Bars 16-31, turns 1 and 2: the bird hears a drum. A picture on every phrase, and its next step a bar later."""
    s.icon(16, 0, "canopy_toucan", 0, BIRD, "It wakes and looks round", 300, {8: 155})
    s.beams(17, 0, "canopy", V, W, 1)
    s.icon(18, 0, "canopy_toucan", 1, BIRD, "It calls into the dark", 300, {11: 130})
    echo = [p for r, c in ((150, "yellow"), (230, "white")) for p in _lines([_arc(-40, 60, r, r, -35, 45, 6)], c)]
    s.icon(18, 3, "canopy_toucan", 2, BIRD, "Its call goes out in rings", 250, {11: 170}, echo, x=-90)
    s.beams(19, 2, "river", V, W, 0)
    s.icon(20, 0.9, "tree_ring", 1, WOOD, "THE MOTIF: two rings, and a pulse in the wood", 480, {11: 190}, icons.icon("heart", 0, ("red",), 70, 0, -4))
    s.icon(21, 0, "tree_ring", 1, WOOD, "The pulse, bigger", 560, {6: 185}, icons.icon("heart", 1, ("red",), 110, 0, -4))
    s.icon(22, 0, "footsteps", 0, ("yellow", "white"), "Footsteps on the forest floor", 290, {11: 150})
    s.icon(22, 2.6, "footsteps", 1, ("white", "yellow"), "And the other foot", 290, {11: 170})
    s.icon(23, 1.3, "forest_butterfly", 0, ("green", "yellow"), "A butterfly goes up", 290, {8: 205})
    # turn 2: the vines, the drum
    s.icon(24, 0, "canopy_toucan", 1, BIRD, "It calls again, the other way", 300, {11: 160}, mirror=True)
    s.icon(24, 3, "split_leaf", 2, LEAF, "Light through a leaf", 300, {8: 190})
    s.beams(25, 2, "lianas", V, W, 0)
    s.icon(26, 0.7, "hanging_vines", 1, LEAF, "Vines come down the wall", 300, {11: 160})
    s.icon(27, 0, "hanging_vines", 3, LEAF, "All the way down, with a flower", 300, {11: 200})
    s.icon(28, 0, "log_drum", 0, WOOD, "Here is the drum: it is a tree", 290, {8: 165})
    s.icon(29, 0, "log_drum", 2, WOOD, "Somebody is playing it", 300, {8: 205})
    s.rise(30, 0, 5, lambda i: _a((m.RING, m.WAVY_RING, m.SAW_RING)[i % 3], color=(V, Y, W)[i % 3], rotate=(215, 235)[i % 2], size=(90, 60, 30, 0)[min(3, i)]),
           lambda i: _l((m.FAN5, m.WEDGES, m.STAR8)[i % 3], color=(V, V, W)[i % 3], rotate=(228, 246)[i % 2], size=(60, 30, 0)[min(2, i)]),
           "RISER: a ring, a crack, a bigger ring, faster and faster")


def _tree_break(s: Score) -> None:
    """Bars 32-47, turns 3 and 4: break one is the tree. A picture on every phrase, the drums' own lists between. A list cannot follow a
    drawing in under 3.2 beats, nor another list in under 1.8; they start on an eighth, so their steps stay on the drums."""
    s.drop(32, [_a(m.SAW_RING, color=V, rotate=226), _a(m.RING, color=Y, size=30, rotate=210), _l(m.STAR12, color=W, rotate=240), _a(m.WAVY_RING, color=V, rotate=232, zoom=190),
                _a(m.RING, color=Y, size=90, rotate=210), _l(m.WEDGES, color=W, rotate=248), _a(m.IRIS, color=V, rotate=240), _a(m.SAW_RING, color=Y, rotate=226)], 4,
           "DROP: the trunk splits on the snares")
    s.icon(33, 0, "tree_ring", 2, WOOD, "THE MOTIF: three rings, rays round them", 380, {6: 220}, m.radial(10, ("green",), 330, 262))
    s.icon(34, 0, "toucan_flight", 0, BIRD, "It takes off: wings up", 325, {11: 200})
    s.icon(34, 2.2, "toucan_flight", 1, BIRD, "Wings down", 325, {11: 215})
    s.beams(35, 1.5, "rings", V, W, 0)
    s.icon(36, 0, "bonfire", 1, FIRE, "A fire in a clearing", 300, {8: 190})
    s.beams(36, 3.5, "feathers", Y, R, 0)
    s.beams(37, 1.5, "rings", Y, W, 1)
    s.title(38, 1)
    s.beams(38, 3.5, "bill", Y, W, 0)
    s.beams(39, 1.5, "rings", V, Y, 2)
    # turn 4
    s.icon(40, 0, "jingle_drum", 0, WOOD, "A frame drum, tipped back", 330, {6: 215})
    s.icon(40, 2.25, "jingle_drum", 1, WOOD, "Struck: the jingles jump", 330, {6: 240})
    s.beams(41, 1.5, "shake", V, W, 0)
    s.icon(42, 0, "samba_dancer", 0, ("yellow", "green"), "A dancer in feathers, arms up", 310, {8: 190}, least=0.7)
    s.beams(42, 3.5, "rings", V, W, 1)
    s.beams(43, 1.5, "roots", V, Y, 0)
    s.icon(44, 0, "samba_shaker", 0, WOOD, "A shaker, one way", 310, {11: 200})
    s.icon(44, 2.2, "samba_shaker", 1, WOOD, "And the other", 310, {11: 215})
    s.beams(45, 1.5, "rings", Y, W, 2)
    s.pic(46, 0.75, "The A-Knot at the heart of the tree", _knot_in_ring(2, WOOD), {8: 185}, "logo:tree_ring", least=0.6)


def _stabs(s: Score) -> None:
    """Bars 48-63: no voice, break two, chopped stabs in bars 50-51, 54-55, 58-59 and 62-63. A frog, a snake, the drum."""
    s.drop(48, [_a(m.IRIS, color=V, rotate=236), _a(m.WAVY_RING, color=V, size=60, rotate=212), _a(m.SAW_RING, color=Y, rotate=226), _a(m.RING, color=V, size=30, rotate=212),
                _l(m.STAR12, color=W, rotate=248), _l(m.SHARDS, color=Y, rotate=234, zoom=200), _l(m.BLADES, color=W, rotate=216), _l(m.SHARDS, color=Y, rotate=246)], 4,
           "DROP: the other break; the wood splits on beat three")
    s.icon(49, 0, "tree_ring", 3, WOOD, "THE MOTIF: four rings", 350, {6: 225})
    s.icon(50, 0, "tree_frog", 0, LEAF, "The stabs: a tree frog", 310, {11: 190})
    s.icon(50, 2.75, "tree_frog", 1, LEAF, "It sings", 320, {11: 210})
    s.icon(51, 1.5, "tree_frog", 2, ("green", "yellow"), "It jumps", 330, {11: 215})
    s.beams(52, 1, "split", Y, W, 1)
    s.beams(53, 0, "lianas", V, Y, 0)
    s.builtin(54)
    s.beams(56, 0, "split", V, Y, 2)
    s.title(57, 2)
    s.icon(58, 0, "toucan_flight", 0, BIRD, "The chirps: the bird again, wings up", 325, {11: 210})
    s.icon(58, 2.2, "toucan_flight", 1, BIRD, "Wings down", 325, {11: 200})
    s.beams(59, 1.5, "split", V, W, 1)
    s.logo(60, 0.5, "knot_hexagon", ("green", "white"), {8: 200})
    s.beams(61, 0, "shake", Y, W, 1)
    s.beams(61, 2, "split", V, W, 0)
    s.icon(62, 0.5, "log_drum", 1, WOOD, "The drum, struck", 310, {8: 205})
    s.beams(63, 0, "undergrowth", V, V, 1)


def _dark_forest(s: Score) -> None:
    """Bars 64-71, turn 5: hats and breaks gone, the bass and the voice alone. Green, long beams, few lines."""
    s.haze(64, 0, "triangle_corridor", ("green",))
    s.title(65, 3)
    s.icon(66, 0, "canopy_toucan", 2, BIRD, "It calls; only the echo comes back", 250, {11: 150}, [p for r in (170, 240, 310) for p in _lines([_arc(-60, 40, r, r, -30, 50, 5)], "green")], x=-100)
    s.beams(67, 0, "river", V, C, 1)
    s.builtin(68)
    s.beams(70, 0, "lianas", V, W, 1)
    leaf = icons.icon("split_leaf", 1, ("green", "green"), 335)
    s.pic(71, 0, "A dancer's shadow in a leaf", leaf + icons.icon("samba_dancer", 0, ("white", "white"), 150, 0, -10), {8: 165}, "icon:samba_dancer", least=0.7)


def _climb(s: Score) -> None:
    """Bars 72-79, turn 6: up. Vines, the tallest tree, the light at the top; then the riser again."""
    s.icon(72, 0, "hanging_vines", 2, LEAF, "Up the vines", 310, {11: 185})
    s.icon(72, 3, "canopy_toucan", 0, BIRD, "The bird, going up beside them", 300, {8: 175}, mirror=True)
    s.haze(73, 2.4, "ladder_climb", ("green", "yellow"))
    s.icon(74, 0.3, "buttress_tree", 0, LEAF, "The tallest tree", 320, {8: 160})
    s.icon(75, 0, "buttress_tree", 1, ("green", "yellow"), "A door of light in its trunk", 330, {8: 190})
    s.icon(76, 0, "bonfire", 2, FIRE, "The fire, far below", 260, {11: 190})
    s.icon(76, 3, "sun", 1, ("yellow", "white"), "Light at the top", 310, {6: 200})
    s.rise(78, 0, 5, lambda i: _l((m.FAN5, m.WEDGES, m.STAR8)[i % 3], color=(Y, W, V)[i % 3], rotate=(60 - 9 * i) % 65, zoom=215, size=(50, 25, 0)[min(2, i)]),
           lambda i: _a((m.SUN, m.SAW_RING, m.IRIS)[i % 3], color=(V, Y, W)[i % 3], rotate=(240, 220)[i % 2], size=(90, 45, 0)[min(2, i)]),
           "RISER: up through the leaves, a flash a branch")


def _flight_over(s: Score) -> None:
    """Bars 80-95: break one, bass, no voice. The bird above the forest: gold and white."""
    s.drop(80, [_l(m.STAR12, color=Y, rotate=234), _a(m.SUN, color=W, rotate=222), _l(m.WEDGES, color=W, rotate=246), _a(m.SAW_RING, color=Y, rotate=230),
                _l(m.BLADES, color=V, rotate=226, zoom=200), _l(m.STAR8, color=W, rotate=250), _a(m.SUN, color=Y, rotate=238), _a(m.SAW_RING, color=W, rotate=224)], 4,
           "DROP: out over the canopy into the sun")
    s.icon(81, 0, "tree_ring", 4, WOOD, "THE MOTIF: five rings, and the wood splits", 345, {6: 230})
    s.beams(82, 0, "stoop", W, Y, 0)
    s.icon(82, 3, "toucan_flight", 2, BIRD, "The whistles fall: it stoops", 330, {11: 215}, turn=-38)
    s.beams(83, 2.5, "stoop", Y, W, 0)
    s.icon(84, 1, "toucan_flight", 0, BIRD, "And up again", 330, {8: 195}, turn=24)
    s.title(85, 4)
    s.beams(85, 3.5, "feathers", Y, W, 1)
    s.beams(86, 1.5, "rings", Y, W, 0)
    if 80 in HAZE_DROPS:
        s.haze(87, 0, "sunburst_breathe", ("yellow", "white"))
        s.beams(87, 3.5, "rings", V, W, 2)
    else:
        s.beams(87, 0, "roots", Y, V, 1)
    s.beams(88, 1.5, "bill", Y, W, 0)
    s.icon(89, 0, "canopy_toucan", 1, BIRD, "The bird, calling from the top", 320, {8: 200})
    s.builtin(90)
    s.beams(92, 0, "rings", Y, V, 1)
    s.logo(93, 0, "knot_halo", ("white", "yellow"), {8: 200})
    s.beams(93, 3.5, "roots", Y, W, 1)


def _carnival(s: Score) -> None:
    """Bars 96-111: THE PEAK. Break two and the stabs once more, in every colour there is."""
    s.rainbow = True
    six = m.RAINBOW
    s.drop(96, [_a(m.PETALS, color=six[0], rotate=240), _a(m.SAW_RING, color=six[1], rotate=226), _a(m.WAVY_RING, color=six[2], rotate=234), _a(m.IRIS, color=six[3], rotate=244),
                _l(m.STAR12, color=W, rotate=250), _l(m.SHARDS, color=six[5], rotate=236, zoom=200), _l(m.BLADES, color=six[6], rotate=216, zoom=200), _a(m.PETALS, color=six[4], rotate=246)], 4,
           "DROP: THE PEAK: the whole forest flowers")
    s.icon(97, 0, "tree_ring", 4, SIX, "THE MOTIF: five rings, every one a colour", 345, {6: 240})
    s.icon(98, 0, "tree_frog", 1, SIX, "The stabs: the frog in carnival colours", 330, {8: 195})
    s.icon(98, 2.75, "tree_frog", 2, SIX, "It jumps", 330, {8: 210})
    s.beams(99, 2, "blossom", V, W, 1)
    s.beams(100, 0, "split", V, W, 1)
    s.title(101, 5)
    s.beams(101, 3.5, "feathers", V, W, 2)
    s.icon(102, 2, "samba_dancer", 0, SIX, "The dancer, every feather a colour", 325, {8: 210}, least=0.7)
    s.icon(103, 0.6, "samba_dancer", 1, SIX, "And round", 325, {8: 220}, least=0.7)
    s.beams(104, 0, "stoop", V, W, 0)
    s.beams(104, 2, "split", V, W, 2)
    s.beams(105, 0, "roots", V, W, 0)
    s.icon(106, 0, "toucan_flight", 0, SIX, "The chirps: the bird, in every colour", 330, {11: 215})
    s.icon(106, 2.2, "toucan_flight", 1, SIX, "Wings down", 330, {11: 200})
    s.beams(107, 1.5, "split", V, W, 1)
    s.title(108, 6)
    s.beams(108, 3.5, "shake", V, W, 0)
    s.logo(109, 2, "knot_rainbow", SIX[:2], {8: 215})
    s.beams(110, 1.5, "split", V, W, 0)
    s.beams(111, 0, "blossom", V, W, 2)
    s.rainbow = False


def _home(s: Score) -> None:
    """Bars 112-127, turns 7 and 8: drums gone. Home, the credits, the pair, one ring, dark."""
    s.icon(112, 0, "lit_nest", 0, ("green", "yellow"), "Home: a light in the nest", 310, {11: 160})
    s.icon(113, 0, "lit_nest", 1, ("green", "yellow"), "It shines", 320, {11: 190})
    s.icon(114, 0, "toucan_pair", 0, BIRD, "There is another toucan", 330, {11: 150})
    s.beams(115, 0, "canopy", V, W, 0, 8)
    leaves = icons.icon("leaf", 0, ("green", "white"), 80, -235, -215) + icons.icon("leaf", 1, ("green", "white"), 80, 235, -215)
    name = m.stacked(CREDITS[0].split(), "Futural", "champagne", 100)
    s.pic(116, 0, f"Credit: {CREDITS[0]}, white and gold", name, {11: 115}, "credit", CREDITS[0])
    s.pic(118, 0, f"Credit: {CREDITS[1]}, over two leaves", m.lettering(CREDITS[1], "Futural", "toxic", 210, y=40, budget=70, width=300) + leaves, {11: 115}, "credit", CREDITS[1])
    s.icon(120, 0, "forest_moon", 1, ("green", "white"), "The moon again", 300, {11: 180})
    s.pic(121, 0, "The A-Knot in the tree's outer rings", _knot_in_ring(2, LEAF), {8: 160}, "logo:last_ring")
    s.icon(122, 0, "toucan_pair", 1, BIRD, "Bill to bill", 330, {11: 160})
    s.beams(123, 0, "canopy", V, V, 0, 8)
    s.title(124, 7)
    s.icon(126, 0, "tree_ring", 0, WOOD, "THE MOTIF: one ring", 620, {6: 175, 11: 120})
    s.dark(bar(127, 1.5), "dark as the chord dies")


def score(lyrics: str | None = None) -> Score:
    """The show as written, before it is encoded; `missed` lists anything there was no time to send."""
    from .. import library  # noqa: F401  (loads the pictures the other songs have added)
    s = Score()
    for section in (_intro, _wakes, _tree_break, _stabs, _dark_forest, _climb, _flight_over, _carnival, _home):
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics is taken for the sake of the tools that pass it: no page changes this show (see THE PAGE)."""
    return show.build(show.chain(score(lyrics).cues))


def sheet(path: str, every: list[show.Cue], tile: int = 190, cols: int = 9) -> str:
    """Every frame of the show in order, drawn straight from the cues."""
    from PIL import Image, ImageDraw
    frames = [c for c in every if c.kind == show.FRAME]
    img = Image.new("RGB", (cols * tile, -(-len(frames) // cols) * (tile + 14)))
    d = ImageDraw.Draw(img)
    for n, cue in enumerate(frames):
        ox, oy = n % cols * tile, n // cols * (tile + 14)
        at = lambda p: (ox + (p[0] + 350) * tile / 700, oy + (350 - p[1]) * tile / 700)
        for a, b in zip(cue.points, cue.points[1:]):
            if b[2]:
                d.line([at(a), at(b)], fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 3, oy + tile), f"{(cue.at - BAR0) / BAR:.1f} {len(cue.points)}p {cue.label[:24]}", fill=(200, 200, 200))
    img.save(path)
    return path


if __name__ == "__main__":
    import sys
    if "--missed" in sys.argv:
        print("\n".join(score().missed) or "nothing was left out")
    elif "--sheet" in sys.argv:
        print(sheet(sys.argv[sys.argv.index("--sheet") + 1], cues()))
    else:
        for cue in cues():
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
