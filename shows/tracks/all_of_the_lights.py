"""All Of The Lights • One window

The 142.004 BPM kick fit starts at .020, two pulses before bar zero.
The first bass surge, guitar return and choir hit at 27.91, 190.16
and 257.76. The five nouns in each relay are exactly two pulses apart.

Pickup   A single apartment lights up. Brass draws shafts across the city.
 8–31    White into gold. Headlamps, comet and the skyline from a moving car.
32–47    Red. Follow the stairs up to the window. The door shuts.
48–63    Police bar to streetlight in five cuts, then the city in blue.
64–79    Two figures separated by glass. A smaller hand reaches back.
80–95    Five new lamps, seen from inside the apartment this time.
96–127   Echoing violet shafts. A card refused and a clock spinning out.
128–151  A lone note. Gold fills the window and the brass lifts the roof.
152–167  One prism explosion. The two voices trade a call across the glass.
168–176  The window shrinks into the skyline. Artist, title and darkness.
"""
import hashlib
from math import cos, sin, pi
from pathlib import Path

from lightelf import show
from .. import icons, motion as m

TITLE = "All Of The Lights"
ARTIST = "Kanye West"
AUDIO = "music/all-of-the-lights.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / AUDIO.replace(".mp3", "-captions.txt")
DURATION = 299.613333
BPM = 142.004
BAR = 240 / BPM
BAR0 = .020 + BAR / 2
PEAK = 152
DROPS = (16, 48, 80, 112, PEAK)
SECTIONS = ((0, "Brass"), (8, "Window"), (16, "Night drive"), (32, "Stairs"),
            (48, "Street"), (64, "Glass"), (80, "Reflections"), (96, "Echo"),
            (112, "Clock"), (128, "Piano"), (136, "Horns"), (144, "Rooftop"),
            (152, "Prism"), (168, "Daybreak"))
BUILTINS = {21: "prog:animation_a:23", 122: "prog:animation_a:46"}
LOGOS = {25.25: "diamond", 42: "viewfinder", 68.25: "pair", 119: "target", 140: "halo", 169: "hexagon"}


def bar(n, beat=0):
    return BAR0 + (n + beat / 4) * BAR


def where(seconds):
    n = max(0, int((seconds - BAR0) / BAR))
    return f"{next(name for start, name in reversed(SECTIONS) if n >= start)} | bar {n}"


def _star(x, y, r, spokes=5):
    return [(x + r * (1 if i % 2 == 0 else .4) * sin(i*pi/spokes),
             y + r * (1 if i % 2 == 0 else .4) * cos(i*pi/spokes))
            for i in range(spokes*2+1)]


def _box(x, y, w, h):
    return [(x-w, y-h), (x-w, y+h), (x+w, y+h), (x+w, y-h), (x-w, y-h)]


def _lamps(i, second):
    # One continuous outline per fixture, then the light it casts.
    if i == 0:
        if second:
            return [(0, [(-85,-48),(-58,-48),(-46,19),(-32,33),(32,33),(46,19),(58,-48),(85,-48)]),
                    (1, [(-45,0),(-94,30)]), (1, [(45,0),(94,30)]),
                    (2, [(-32,49),(-65,86)]), (2, [(32,49),(65,86)]), (2, [(0,48),(0,97)])]
        return [(0, [(-96,-55),(-66,-22),(66,-22),(96,-55)]),
                (1, _box(-34,0,30,18)), (2, _box(34,0,30,18)),
                (1, [(-86,48),(-37,28),(-55,80)]), (2, [(55,80),(37,28),(86,48)])]
    if i == 1:
        torch = [(-98,-14),(-39,-14),(-20,-30),(-8,-30),(-8,30),(-20,30),(-39,14),(-98,14),(-98,-14)]
        return [(0, torch), (1, [(-84,14),(-84,23),(-66,23),(-66,14)]),
                (1, [(94,60),(0,22),(0,-22),(94,-60)]),
                (1, [(8,0),(75,0)])] + ([(0,_star(73,0,24,4))] if second else [])
    if i == 2:
        if second:
            return [(0, [(-83,95),(-60,65),(-47,80),(-68,98)]),
                    (0, [(83,95),(60,65),(47,80),(68,98)]),
                    (1, [(-61,58),(77,-78),(39,-78),(-45,72)]),
                    (2, [(61,58),(-77,-78),(-39,-78),(45,72)])]
        return [(0, [(-35,94),(-35,64),(35,64),(35,94)]),
                (0, _box(0,54,21,27)), (1, [(-84,-70),(-16,23),(16,23),(84,-70)]),
                (1, [(84*cos(t*pi/6),-70+14*sin(t*pi/6)) for t in range(13)])]
    if i == 3:
        if second:
            return [(0,_star(0,0,95,8)), (1,[(9,48),(-24,-5),(0,-5),(-12,-52),(26,8),(2,8),(9,48)])]
        return [(0,_box(0,0,58,25)), (1,[(-46,0),(-28,12),(0,-12),(28,12),(46,0)])] + [
            (1,[(x,34*s),(2*x,90*s)]) for s in (-1,1) for x in (-40,0,40)]
    if second:
        return [(0, [(-30,-95),(0,-95),(0,42),(-32,75),(-65,75),(-81,58),(-45,58)]),
                (0, [(0,42),(32,75),(65,75),(81,58),(45,58)]),
                (1, [(-96,-42),(-66,49),(-25,-42)]), (1, [(96,-42),(66,49),(25,-42)])]
    return [(0, [(-84,-94),(-58,-94),(-58,45),(-42,70),(32,70),(56,52),(8,52),(18,68)]),
            (1, [(0,-90),(21,43),(42,43),(94,-90)]), (1,[(6,-92),(99,-92)])]


def _fixture(i, second):
    colors = (("white","red","blue"), ("cyan","white"), ("white","yellow","cyan"),
              ("purple","white"), ("cyan","yellow"))[i]
    return icons.render(_lamps(i, second), colors, 301, turn=(142 if second else 26) if i == 1 else 0)


def _drawing(name, k, hue, mini):
    size, y = (130, 143) if mini else (284, 0)
    if name == "car":
        half = [(0,68),(46,68),(68,26),(94,8),(94,-43),(80,-43),(80,-59),(54,-59),(54,-42),(0,-42)]
        parts = [(0, half + [(-x,v) for x,v in half[-2::-1]]), (0,[(-66,26),(66,26)])]
        for s in (-1,1):
            parts += [(1,[(s*x,v) for x,v in ((32,4),(83,9),(76,-13),(40,-12),(32,4))]),
                      (1,[(s*100,-85),(s*65,-18),(s*30,-85)])]
    elif name == "comet":
        parts = [(0,_star(47,33,56))] + [(1,[(-100,v-57),(-8,v)]) for v in (-31,-4,23)]
    elif name == "city":
        parts = [(0,[(-100,-72),(-100,-4),(-73,-4),(-73,41),(-43,41),(-43,-26),(-19,-26),
                     (-19,65),(-6,65),(0,99),(6,65),(19,65),(19,9),(53,9),(53,48),(81,48),(81,-26),(100,-26),(100,-72)]),
                 (1,[(-99,-78),(99,-78)])]
        parts += [(1,_box(x,v,6,6)) for x,v in [(-58,18),(0,41),(0,10),(67,26),(67,-5),(36,-17)][:k%6+1]]
    elif name == "pane":
        parts = [(0,_box(0,0,81,86)), (0,[(-96,-92),(96,-92)]),
                 (0,[(0,-85),(0,85)]), (0,[(-80,0),(80,0)]),
                 (1,_star((-1)**k*40,43,31,4))]
    elif name == "glass":
        parts = [(0,_box(0,0,96,81)), (0,[(0,-81),(0,81)])]
        for side, height in ((-1,1),(1,.64)):
            def place(stroke):
                return [(side*x, (v+78)*height-78) for x,v in stroke]
            parts += [(1,place([(48+17*cos(i*pi/5),34+17*sin(i*pi/5)) for i in range(11)])),
                      (0,place([(48,17),(48,-33),(24,-78)])), (0,place([(48,-33),(72,-78)])),
                      (1,place([(76,-21),(48,1),(6,19)]))]
    elif name == "steps":
        parts = [(0,[(-100+32*((i+1)//2),-94+31*(i//2)) for i in range(13)]),
                 (1,[(-99,-56),(41,93)]), (1,[(55,92),(55,55),(94,55),(94,92),(55,92)])]
    elif name == "card":
        parts = [(0,_box(0,0,98,67)),(0,[(-97,32),(97,32)]),(0,_box(-60,-13,16,12)),
                 (1,[(-61,-94),(61,94)]),(1,[(-61,94),(61,-94)])]
    else:
        phase = {"touch": 2 if mini else 3, "ecg": 1}.get(name, k % icons.ICONS[name].steps)
        return icons.icon(name, phase, ("white", hue), size, y=y)
    return icons.render(parts, ("white", hue), size, y=y)


# Vocal attacks in file seconds, including pickups that precede a kick.
SLOTS = (
    (17.53, "sun"), (24.52, "heart"), (30.51, "car"), (32.63, "comet"),
    (38.41, "pin"), (46.52, "hands"), (54.10, "ecg"),
    (56.35, "question"), (59.68, "birds"), (64.93, "cage"), (66.37, "stopwatch"),
    (69.92, "pane"), (74.98, "steps"), (76.48, "exclaim"), (78.32, "stranger"),
    (89.63, "runner"), (92.13, "bolt"), (98.65, "sparkles"), (106.26, "eye"),
    (112.02, "glass"), (114.38, "heart"), (120.59, "door"), (123.75, "scribble"),
    (127.44, "wave"), (130.58, "people"), (132.33, "hands"),
    (144.11, "ecg"), (147.45, "city"), (152.74, "comet"), (159.75, "touch"),
    (164.26, "hand"), (170.61, "arrow"), (174.50, "person"),
    (191.38, "people"), (193.02, "card"), (196.44, "dizzy"), (199.79, "spiral"),
    (203.32, "stopwatch"), (210.08, "metronome"), (222.73, "arrow"), (230.38, "note"),
    (247.42, "pane"), (255.07, "eyes"),
    (261.93, "speaker"), (270.09, "note"), (275.42, "bubble"), (283.53, "sparkles"),
)
PICTURES = {
    0: "pane", 10.35: "city", 19.49: "eye", 22.89: "pane", 40.50: "city",
    45.03: "arrow", 49.01: "comet", 52.31: "pin", 57.81: "slump", 61.18: "ecg",
    62.63: "heart", 67.84: "cage", 73.22: "runner", 79.62: "door",
    101.95: "pane", 110.33: "cage", 117.23: "people", 118.46: "pin",
    125.35: "slump", 129.10: "card", 133.97: "trapped", 155.97: "city",
    166.98: "birds", 216.91: "note", 219.88: "pane", 226.59: "note",
    232.59: "city", 241.71: "pane", 250.95: "sun", 259.51: "people",
    265.45: "touch", 272.18: "heart_to_sun", 278.96: "birds", 285.07: "pane",
    290.44: "city",
}
# The title itself is always available.
TITLES = (11.83, 14.18, 20.96, 34.10, 41.78, 87.94, 95.30, 108.95, 141.42,
          142.82, 149.45, 162.89, 244.04)


def _words(lyrics):
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    if hashlib.sha256(lyrics.strip().encode()).hexdigest() != "96ae645e41ed97c11858e2b3ba7f55c0296a547ea8418cf28db393400d4bb50d":
        return []
    return lyrics.strip().splitlines()


def slot_report(lyrics=None, words=False):
    return f"{len(_words(lyrics))}/{len(SLOTS)} private captions"


def _palette(n):
    if n < 8 or 48 <= n < 64:
        return "blue", m.BLUE
    if 32 <= n < 48 or 112 <= n < 128:
        return "red", m.RED
    if 64 <= n < 80 or 128 <= n < 136 or n > PEAK:
        return "cyan", m.CYAN
    if 80 <= n < 112:
        return "purple", m.VIOLET
    return "yellow", m.GOLD


def _panel(at, name, k, word=None):
    hue = _palette((at-BAR0)/BAR)[0]
    drawing = _drawing(name, k, hue, bool(word))
    if word:
        ink = {"purple":"violet", "yellow":"gold"}.get(hue, hue)
        points = m.lettering(word, "Futural", ink if k % 3 == 1 else "white",
                             165, -120, width=307, budget=57) + drawing
    else:
        points = drawing
    cue = show.frame(at, f"Window {k}", m.hard_fit(points, 132), {11: 102 if word else 156})
    cue.text = word
    return cue


SHAFTS = (m.twin, m.sweep, m.ladder, m.fan_scan, m.curtain, m.weave, m.rails, m.scissor)
CHASE = (m.star_chase, m.orbit, m.tunnel, m.bloom, m.pinwheel, m.cross_click, m.gate_rush, m.iris)


def _beam(tick):
    n, beat = divmod(tick, 4)
    _, color = _palette(n)
    if beat == 0 and n in DROPS:
        # White explosive leading edge on the actual kick. The list starts at slot two.
        petals = (m.STAR4, m.STAR5, m.STAR8, m.STAR7, m.STAR12)[DROPS.index(n)]
        steps = m.burst(m.RAINBOW if n == PEAK else (color, m.WHITE), DROPS.index(n))[:8]
        steps[0] = m.spec(petals, color=m.WHITE, zoom=212, rotate=237)
        label = f"Ignition {n}"
    else:
        bank = SHAFTS if n < 6 or 96 <= n < 112 or 136 <= n < 144 else CHASE
        look = bank[(n + 2*beat + n//8) % 8]
        steps = m.busy(look(color, m.WHITE, tick % 7), ("pump","flip","twist")[n % 3])[:8]
        label = f"Brass {tick} · {look.__name__}"
    scenes = m.Grid(BPM).fit(steps, 2)
    cue = show.program(bar(n,beat), label, scenes)
    cue.scenes = scenes
    return cue


def cues(lyrics=None):
    from ..library import get

    words = _words(lyrics)
    score = []
    for i, (at, name) in enumerate(SLOTS):
        cue = _panel(at, name, i, words[i] if words else None)
        cue.line_index = i
        score.append(cue)
    for k, (at, name) in enumerate(PICTURES.items()):
        score.append(_panel(at, name, 50+k))
    for k, at in enumerate(TITLES):
        motif = ("comet", "pane", "sun", "city", "sparkles", "car", "eyes", "bolt",
                 "steps", "sparkle", "eye", "spiral", "birds")[k]
        score.append(_panel(at, motif, 100+k, TITLE.split()[-1].upper()))
    for n in DROPS:
        score.extend((show.blackout(bar(n)-1.14), _beam(4*n)))
    for second, n in enumerate((48,80)):
        for i in range(5):
            score.append(show.frame(bar(n,2+2*i), f"Lamp {second}.{i}", _fixture(i,second),
                                    {11: (154,105,130,210,81)[i]}))
    for n, look in LOGOS.items():
        cue = get("logo:knot_"+look).cues(bar(n), colors=(_palette(n)[0],"white"))[0]
        cue.cnf[5], cue.cnf[11] = 0, 149
        score.append(cue)
    for n, look in BUILTINS.items():
        score.extend(get(look).cues(bar(n), hold=2*BAR))
    score.extend([show.frame(bar(173), "Artist", m.lettering(ARTIST.upper()), {11:45}),
                  show.frame(bar(174.5), "Title", m.stacked(["ALL OF", "THE LIGHTS"], "Futural", "white"), {11:40}),
                  show.blackout(DURATION-.20)])
    # Fill open half-bars. Respect the complete image and both sides of a transmission.
    result = []
    for cue in show.build(show.chain(score)):
        if result:
            prev = result[-1]
            earliest = prev.at + (2*BAR if prev.id in BUILTINS.values() else
                                  1.12 if prev.kind == show.FRAME else BAR/2)
            start = round((prev.at-BAR0)*4/BAR)
            for tick in range(start+1, 172*4):
                at = bar(0,tick)
                if at > cue.send_start - .41 or prev.kind == show.BLACKOUT:
                    break
                if at < earliest - .001:
                    continue
                fill = show.encode(show.chain([result[-1], _beam(tick)])[1])
                if fill.send_start >= result[-1].at + .41:
                    result.append(fill)
                    earliest = at + BAR/2
        result.append(cue)
    return show.build(show.chain(result))
