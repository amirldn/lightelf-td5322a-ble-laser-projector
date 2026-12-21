"""Anymore • YAZ • The last bus.

158 BPM, first downbeat 0.008 s. Kick-template matches place the two sustained
bass entrances at 48.616 and 121.527. The second chorus starts twelve seconds
before the second of those, in almost empty air. Keep that space.

 0–7   Headlights in the rain. The whole room becomes the street before we
       see it. A pair of beams meets, passes and comes back the other way.
 8–23  A passenger with a red scarf thinks of going back. A word lives in
       the cloud. A crack spreads from the glass to a ticket for two.
24–31  The camera follows the pavement to a shelter and two outstretched hands.
32–47  A bus fills the wall. Its windows are a destination board, a frame
       around a missing person, then a mirror. The thought returns overhead.
48–63  We pass a house with one lit window. Around and around the same block,
       back to the same question. Even the route curls up inside her head.
64–71  Reverse angle on the street. The amber passenger is only a reflection.
72–79  Instead of a second bus, just the empty bench and the outline of a
       window. The abandoned ticket tears in two as the bass winds back up.
80–87  Headlights burst into colour. The cloud returns, the scarf comes loose,
       and the destination board turns into an arrow pointing out of town.
88–98  Daylight. The figure leaves the shelter, dances and walks off. Credits.

Blue glass and rain, white for the traveller, gold for the absent passenger,
red for the scarf. Four colours together only once the final bass comes in.
The consonants and vowel ridges in the centre channel place the four cloud
words about 0.6 s into their lines. The second pair repeats 60.76 s apart.
"""

from __future__ import annotations

import math
import re
import unicodedata
from pathlib import Path

from lightelf import art, show
from .. import icons, illustrate as il, motion as m

TITLE, ARTIST = "Anymore", "YAZ"
CREDITS = (ARTIST, TITLE.upper())
AUDIO = "music/anymore.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "anymore-lyrics.txt"
DURATION = 150.379728
BPM, BAR0 = 158, .008
BEAT, BAR = 60 / BPM, 240 / BPM
G = m.Grid(BPM)
SECTIONS = [
    (0, "Headlights in rain"), (8, "The red scarf"), (16, "Cracked glass"),
    (24, "Two at the shelter"), (32, "The bus goes by"), (40, "In the mirror"),
    (48, "One light upstairs"), (56, "Around the block"), (64, "Reverse angle"),
    (72, "The empty seat"), (80, "The last bus"), (88, "On foot"), (95, "Credits"),
]
PEAK = 80
# Seconds, first two beats of the impact, answering two beats.
IMPACTS = {
    8: (12.160, "FAN5 SIDES RAILS FAN5 WEDGES X", "twin"),
    16: (24.315, "SHARDS X DIAMOND HOURGLASS BLADES SHARDS", "scissor"),
    32: (48.616, "WEDGES BOX RAILS SHARDS FAN5 STAR8 RAILS", "gate_rush"),
    80: (121.527, "STAR12 PINWHEEL SHARDS STAR8 WEDGES FAN5 STAR12", "star_chase"),
}
DROPS = tuple(IMPACTS)
# Seconds of the sung word -> private page line, first token (zero-based), count.
# Only tokens actually drawn are requested. The words themselves stay off cue labels.
VOCALS = {
    14.24: (0, 2, 1), 18.08: (1, 4, 2), 20.32: (2, 2, 1),
    21.74: (2, 5, 1), 27.52: (4, 4, 2), 30.37: (5, 1, 1), 33.45: (6, 2, 3),
    37.78: (7, 4, 1), 42.02: (8, 3, 2), 44.02: (9, 4, 1),
    50.82: (11, 0, 1), 54.16: (12, 1, 2), 56.96: (12, 6, 1),
    63.82: (14, 2, 1), 66.46: (15, 1, 2), 69.17: (16, 0, 1),
    75.42: (17, 5, 1), 77.47: (18, 5, 1), 79.91: (19, 0, 1), 84.33: (20, 7, 1),
    85.88: (21, 2, 1), 89.12: (22, 8, 1), 92.66: (23, 5, 1), 94.52: (24, 3, 1),
    98.54: (25, 4, 1), 102.78: (26, 3, 2), 104.78: (27, 4, 1),
    109.37: (28, 2, 2), 111.58: (29, 0, 1), 115.00: (30, 1, 2), 117.72: (30, 6, 1),
    124.58: (32, 2, 1), 127.22: (33, 1, 2), 129.93: (34, 0, 1),
}
CLOUDS = (14.24, 20.32, 63.82, 124.58)


def bar(n, beat=0):
    return BAR0 + n * BAR + beat * BEAT


def where(t):
    n = (t - BAR0) / BAR
    label = next((label for first, label in reversed(SECTIONS) if n >= first - 1e-6), SECTIONS[0][1])
    return f"bar {n:5.1f}  {label}"


def _words(lyrics):
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    lines = [line.split() for line in lyrics.splitlines()
             if line.strip() and not line.lstrip().startswith(("#", "["))]
    for t, (i, start, count) in VOCALS.items():
        raw = " ".join(lines[i][start:start+count]) if i < len(lines) else ""
        plain = unicodedata.normalize("NFKD", raw).encode("ascii", "ignore").decode()
        yield t, re.sub("[^A-Z0-9 ]", "", plain.upper()).strip()


def slot_report(lyrics=None, words=True):
    return "\n".join(f"{t:7.2f}  {where(t)}  {text if words else len(text)}" for t, text in _words(lyrics))


# The camera draws in wall units, with the origin at the centre and positive y up.
def ink(color, *strokes):
    return art.to_points(strokes, art.COLORS[color], steps=2)


def oval(x, y, w, h, n=12):
    return [(x + w*math.cos(j*math.tau/n), y + h*math.sin(j*math.tau/n)) for j in range(n+1)]


def pic(name, size, x=0, y=0, k=0, colors=("white", "cyan"), mirror=False):
    return icons.icon(name, k, colors, size, x=x, y=y, mirror=mirror)


def actor(pose, x, y, size, memory=False, mirror=False):
    """The scarf follows the actor's neck, even when she folds down to the floor."""
    skeleton = il.POSES[pose] if isinstance(pose, str) else pose
    color = "yellow" if memory else "white"
    person = icons.render(il.figure(skeleton, simple=size < 110), (color,), size, x, y, mirror=mirror)
    if memory:
        return person
    nx, ny = skeleton["neck"]
    scarf = [(nx+9, ny+3), (nx-10, ny+1), (nx-32, ny+10), (nx-61, ny+1),
             (nx-50, ny-5), (nx-61, ny-11), (nx-32, ny), (nx-12, ny-5), (nx+9, ny+3)]
    return person + icons.render([(0, scarf)], ("red",), size, x, y, mirror=mirror)


def shelter(pair=False, empty=False, reverse=False):
    """A shelter with a slatted bench, a route post and a conspicuously spare seat."""
    glass = ink("cyan", [(-265,-214),(-265,147),(195,147),(195,-214)],
                [(-300,147),(-251,204),(160,204),(219,147),(-300,147)],
                [(-293,-214),(315,-214)], [(-234,106),(-206,129)], [(-232,66),(-174,119)],
                [(-174,-165),(-174,-89),(117,-89),(117,-165)], [(-202,-139),(146,-139)],
                [(269,-213),(269,68)], oval(269,115,43,43,9))
    if not empty:
        glass += actor("offer" if pair else "stand", -93, -30, 178)
    if pair:
        glass += actor("offer", 116, -30, 178, True, True)
    return [[-x,y,c,d] for x,y,c,d in glass] if reverse else glass


def bus(stage):
    """Tail lights, approaching windscreen, or a close-up of the sliding doors."""
    w = (116, 231, 304)[stage]
    points = ink("cyan", [(-w,-166),(-w,132),(-w+33,177),(w-33,177),(w,132),(w,-166),(-w,-166)],
                 [(-w,89),(w,89)], [(-w,-68),(w,-68)], [(0,89),(0,-68)])
    for sign in (-1,1):
        x = sign*(w-47)
        points += ink("yellow", oval(x,-113,24,16,8))
        points += ink("white", [(x-25,-167),(x-25,-207),(x+25,-207),(x+25,-167)])
    return points


def pavement(reverse=False):
    points = ink("blue", [(-328,-259),(-33,56),(40,56),(328,-259)],
                 [(-149,56),(149,56)], [(-297,-263),(-57,54)], [(297,-263),(57,54)])
    points += ink("white", [(0,30),(0,13)], [(0,-11),(0,-54)], [(0,-105),(0,-216)])
    points += actor("stand", 200 if reverse else -200, 18, 121, mirror=reverse)
    return points


def ticket(split=False):
    outline = [(-294,-112),(-294,-34),(-267,-24),(-257,0),(-267,24),(-294,34),(-294,112)]
    edge = [(-10,112),(-21,70),(-4,33),(-28,-11),(-10,-55),(-12,-112)]
    points = []
    for sign, color in ((1, "cyan"), (-1, "yellow")):
        half = [(x*sign,y) for x,y in outline + edge + [outline[0]]]
        points += ink(color, half)
        points += actor("wave", -139*sign, 0, 91, sign < 0, sign < 0)
    if split:
        for p in points:
            sign = 1 if p[0] < 0 else -1
            p[0] -= 30*sign
            p[1] += 97*sign
    return points


def cloud(k):
    """Scalloped outline with two separate, progressively smaller thought beads."""
    puffs = [(-260,-16),(-304,0),(-326,34),(-321,79),(-294,109),
             (-309,152),(-299,199),(-266,223),(-221,222),(-199,266),(-155,281),
             (-112,278),(-82,253),(-43,291),(7,299),(61,282),(83,249),(132,276),
             (185,264),(219,225),(264,226),(303,201),(315,157),(301,119),
             (326,80),(323,37),(293,2),(250,-10),(220,-47),(174,-59),(120,-42),
             (64,-69),(4,-62),(-38,-40),(-88,-63),(-155,-60),(-191,-31),(-227,-37),(-260,-16)]
    side = 1 if k % 2 else -1
    color = ("cyan", "purple", "cyan", "yellow")[k]
    return ink(color, puffs, oval(side*84,-114,26,20,7), oval(side*124,-148,13,11,6))


def _letter(text, y, width, budget, scheme="white", height=140):
    return m.lettering(text, "Futural", scheme, height, y=y, width=width, budget=budget)


def _thought(k, word, room):
    # Protect each glyph, especially the round counters, before adding the character.
    border = cloud(k)
    wordmark = (_letter(word, 113, 252, min(76, room-len(border) - (22 if room >= 125 else 0)), height=146) if word
                else pic("heart", 102, y=113, k=(0, 2, 3, 1)[k], colors=("white",)))
    actor_below = actor(("stand", "reach", "slump", "free")[k], 193 if k % 2 else -172,
                        -229, 89, mirror=k % 2 == 1)
    if len(border) + len(actor_below) + len(wordmark) <= room:
        border = actor_below + border
    return border, wordmark


class _Story(m.Score):
    """Score in performance order. Each planned beat has to fit, including the two words in a cloud's tail."""

    def __init__(self, lyrics):
        super().__init__(G, bar)
        self.words = dict(_words(lyrics))

    def room_for(self, t):
        return self.grid.budget((t-self.cues[-1].at-.055) / BEAT, cap=158) if self.cues else 158

    def draw(self, t, label, points, motion=None, role="picture"):
        room = self.room_for(t)
        if len(points) > room:
            raise ValueError(f"{label} at {t:.3f} needs {len(points)} points, has {room}")
        return self.picture(label, [(t, points)], motion, role=role)

    def word(self, t, label, scene, *, y=158, width=267, scheme="white", height=126, motion=None, cap=94):
        """Trace the prop first, then the letters inside its frame. No page leaves a picture."""
        word = self.words[t]
        room = self.room_for(t)
        budget = min(cap, room-len(scene))
        if budget < 35:
            raise ValueError(f"{label} at {t:.3f} has only {budget} points left for lettering")
        letters = _letter(word, y, width, budget, scheme, height) if word else []
        cue = self.draw(t, label, scene + letters, motion, role="voice" if word else "picture")
        cue.text, cue.caption_start = word or None, len(scene)
        return cue

    def think(self, k):
        t = CLOUDS[k]
        word = self.words[t]
        scene, text = _thought(k, word, self.room_for(t))
        cue = self.draw(t, "cloud above the passenger", scene + text, role="voice" if word else "picture")
        cue.text, cue.caption_start, cue.cloud = word or None, len(scene), k

    def run(self, t, label, steps, beats=4, role="movement"):
        scenes = G.fit(steps, beats)
        return self._add(show.program(t, label, scenes), role=role, scenes=scenes)

    def look(self, t, key):
        from .. import library
        cue = library.get(key).cues(t, grid=G, colors=("cyan", "white", "blue"))[0]
        if cue.points:
            cue.points = m.hard_fit(cue.points, min(118, self.room_for(t)))
        return self._add(cue, role="look")

    def impact(self, n, palette):
        t, opening, answer = IMPACTS[n]
        self.dark(t - 1.175, "headlights out")
        steps = [m.spec(getattr(m, name), color=palette[k % len(palette)], rotate=234 if k%2 else 190)
                 for k, name in enumerate(opening.split())]
        self.run(t, "headlights / impact", steps, 2, "impact")
        reply = getattr(m, answer)(palette[1], palette[0], n//8 % 4)
        self.run(t+2*BEAT, "afterimage / " + answer, reply[:7], 2, "answer")

    def rise(self, t, end, colors):
        frames = m.take_away(*colors)
        scenes = G.riser(lambda i: frames[i % 4], (end-t)/BEAT)
        self._add(show.program(t, "the lamps close in", scenes), scenes=scenes, role="build")


def _headlights(s):
    """Two lanes of haze. The verge opens out, then narrows to a single crossing."""
    s.look(.06, "haze:light_sheet_sweep")
    s.run(bar(1), "lane markers", m.rails(m.BLUE, m.CYAN, 2))
    s.run(bar(1, 2), "oncoming traffic", m.twin(m.CYAN, m.BLUE), 2)
    s.look(bar(2), "haze:scissor_planes")
    s.run(bar(3), "passing in opposite directions", m.sweep(m.BLUE, m.CYAN)[:8], 2)
    s.run(bar(3, 2), "rear view", m.busy(m.fan_scan(m.CYAN, m.BLUE)[:4], "twist"), 2)
    s.look(bar(4), "haze:ceiling_and_floor")
    s.run(bar(5), "beams through the rain", m.curtain(m.BLUE, m.WHITE)[:8], 2)
    s.run(bar(5, 2), "windscreen wipers", m.scissor(m.CYAN, m.WHITE)[:7], 2)
    s.rise(bar(6, 1), IMPACTS[8][0]-1.175, (m.CYAN, m.BLUE))
    s.impact(8, (m.CYAN, m.WHITE, m.BLUE))


def _window(s):
    s.think(0)
    s.run(15.56, "rewind the lane", m.rails(m.CYAN, m.BLUE, 3)[:7], 2)
    s.draw(16.52, "a bend in the road", pic("no_u_turn", 256, colors=("cyan", "red")), {11: 18})
    turn = ink("red", [(296,86),(296,-110),(238,-175),(-227,-175)],
               [(-130,-79),(-230,-175),(-130,-262)])
    s.word(18.08, "reverse arrow", turn, y=117, scheme="aqua", height=163)
    s.draw(18.84, "looking in the rear-view mirror", pic("eyes", 226, k=2), {11: 46})
    s.think(1)
    fissure = pic("heart", 139, y=-117, k=2, colors=("red", "white"))
    s.word(21.74, "a split starts in the glass", fissure, scheme="alarm", y=125, cap=46)
    s.draw(22.54, "down the window", ink("cyan", [(-292,244),(292,244),(292,-244),(-292,-244),(-292,244)])
           + ink("white", [(-68,244),(29,119),(-14,65),(64,-82),(0,-114),(94,-244)],
                 [(-14,65),(-178,20),(-215,-81)], [(64,-82),(142,-33),(228,-49)]), {11: 60})
    s.impact(16, (m.WHITE, m.RED, m.CYAN))
    s.draw(26.14, "two fares", ticket(), {11: 40})
    s.word(27.52, "unused half", ink("cyan", [(-290,-224),(290,-224),(290,-38),(-290,-38),(-290,-224)])
           + actor("stand", -138, -129, 91) + ink("yellow", [(93,-177),(185,-177)]))
    s.look(28.94, "logo:knot_viewfinder")
    s.word(30.37, "opening the letter", pic("envelope", 161, y=-86, k=2, colors=("purple", "cyan")))
    s.draw(31.37, "an unfinished page", pic("open_book", 235, k=2), {11: 70})
    s.draw(32.20, "fingertips", pic("touch", 271, k=2, colors=("white", "yellow")), {11: 20})
    s.word(33.45, "a hand opens", pic("hand", 126, y=-115, k=1), height=112)
    s.draw(34.74, "paper takes flight", pic("paper_plane", 222, k=1), {9: 173})
    s.run(35.80, "slanting rain", m.curtain(m.BLUE, m.CYAN)[:4], 1.75)
    s.run(36.465, "vanishing point", m.gate_rush(m.CYAN, m.BLUE)[:6], 2)


def _street(s, returning):
    """Repeat the walk, swapping near and far sides, then change who is still there."""
    shift = 60.76 if returning else 0
    s.word(98.54 if returning else 37.78, "kerb and scarf", art.shift(pavement(returning), dy=-75, scale=.90), y=201)
    s.draw(39.02+shift, "crossing", pavement(returning), {11: 18})
    s.draw(40.32+shift, "another minute", pic("wristwatch", 228, k=2 if returning else 0)
           + pic("rain_pool", 88, x=190, y=-207, k=2), {11: 37})
    s.word(102.78 if returning else 42.02, "stop sign", art.shift(shelter(empty=True, reverse=returning), dy=-116, scale=.78),
           scheme="aqua", y=175)
    s.draw(42.88+shift, "one set of footprints", pic("footsteps", 242, k=3 if returning else 0,
           mirror=returning), {10: 163})
    figures = actor("offer", -103, -88, 178) + actor("offer", 103, -88, 178, True, True)
    s.word(104.78 if returning else 44.02, "two hands under the awning", figures, scheme="champagne")
    s.draw(45.31+shift, "reflected in glass", shelter(pair=True, reverse=returning), {11: 32})
    if returning:
        s.draw(106.98, "reflection walks through her", actor("wave", 40, 0, 242, True, True)
               + actor("stand", 4, 0, 242), {11: 120})
        s.run(108.10, "the last headlight recedes", m.take_away(m.BLUE, m.CYAN), 3)
    else:
        s.draw(46.33, "oncoming bus", bus(1), {11: 26})
        s.draw(46.96, "lights full on", ink("white", oval(-183,0,91,91,8), oval(183,0,91,91,8)))


def _destination(s, k, t):
    """The same destination, seen on a bus, in a torn ticket, a window and the road ahead."""
    if k == 0:
        s.word(t, "destination over the windscreen", bus(2), y=132, width=248, height=70)
    elif k == 1:
        s.word(t, "ride across town", art.shift(ticket(True), dy=-110, scale=.83),
               y=176, scheme="champagne")
    elif k == 2:
        s.word(t, "reflection on the pane", pic("rain_pool", 146, y=-139, k=4),
               y=159, scheme="aqua", motion={11: 34})
    elif k == 3:
        s.word(t, "the last route", ink("blue", [(-301,80),(-301,260),(301,260),(301,80),(-301,80)],
               [(0,80),(0,-285)]) + pic("arrow", 117, y=-87), y=169, height=108)
    elif k == 4:
        s.word(t, "shutter half closed", ink("purple", *[[(-319,y),(319,y)] for y in (-229,-170,-111,111,170,229)]),
               y=0, scheme="royal", height=180)
    else:
        s.word(t, "out of town", ink("yellow", [(-308,172),(175,172),(175,269),(327,0),(175,-269),
               (175,-172),(-308,-172),(-308,172)]), y=0, scheme="rainbow", height=145, width=253)


def _first_bus(s):
    s.impact(32, (m.WHITE, m.CYAN, m.BLUE))
    _destination(s, 0, 50.82)
    s.run(52.03, "door rails slide apart", m.ladder(m.BLUE, m.CYAN)[:6], 2)
    s.draw(52.88, "the seat opposite", shelter(empty=True))
    s.word(54.16, "one seat missing", actor("stand", -136, -85, 163)
           + ink("cyan", [(30,-219),(30,-88),(237,-88),(237,-219)]), y=151, scheme="frost")
    s.run(55.49, "reflections race past", m.weave(m.CYAN, m.WHITE)[:7], 3)
    _destination(s, 1, 56.96)
    s.look(58.39, "logo:knot_echo")
    s.run(59.59, "rain on the roof", m.curtain(m.BLUE, m.CYAN)[:5], 2)
    s.draw(60.64, "fold down", actor("slump", 70, -32, 281) + pic("scribble", 131, y=171), {11: 50})
    s.draw(61.72, "look up", actor("look_up", 49, -33, 265) + pic("cloud", 125, y=194))
    s.think(2)
    s.run(65.00, "ripples", m.orbit(m.CYAN, m.WHITE, 2), 2)
    s.word(66.46, "pulse drops out", pic("heart", 132, y=-99, k=3, colors=("red", "white")),
           scheme="alarm")
    s.run(67.98, "a skipped beat", m.strobe(m.pinwheel(m.RED, m.WHITE)), 2)
    _destination(s, 2, 69.17)
    s.draw(70.68, "the ticket turns", ticket(), {6: 155})
    s.run(71.81, "beyond the glass", m.gate_rush(m.VIOLET, m.CYAN)[:5], 3)
    s.run(72.920, "the next corner", m.busy(m.sweep(m.RED, m.VIOLET)[:6], "twist"), 4)


def _block(s):
    """A single lit window in the street, then its yellow square becomes a route map."""
    s.draw(73.94, "street seen from the window", pic("house", 132, -153, k=1, colors=("blue", "white"))
           + pic("house", 112, 161, colors=("blue", "white")), {9: 163})
    wall = ink("cyan", [(-256,-271),(-256,-32),(0,96),(256,-32),(256,-271),(-256,-271)],
               [(-106,-271),(-106,-118),(-35,-118),(-35,-271)])
    light = ink("yellow", [(84,-141),(84,-61),(164,-61),(164,-141),(84,-141)],
                [(124,-61),(124,-141)], [(84,-101),(164,-101)])
    s.word(75.42, "one light upstairs", wall + light, y=205, scheme="champagne")
    s.draw(76.50, "window fills the wall", ink("yellow", [(-298,-265),(-298,267),(298,267),(298,-265),
           (-298,-265)], [(0,267),(0,-265)], [(-298,0),(298,0)]) + actor("wave", 132, 1, 181, True))
    s.word(77.47, "through the glass", pic("eye", 141, y=-119), scheme="aqua")
    s.look(78.84, "logo:knot_badge")
    s.word(79.91, "unanswered question", pic("question", 135, y=-119, colors=("yellow", "white")))
    s.draw(81.35, "facing the wrong way", pic("face_profile", 246, mirror=True), {11: 28})
    s.draw(82.68, "inside her head", pic("thinking_head", 252, k=1), {11: 30})
    s.word(84.33, "turn the corner", pic("thinking_head", 152, y=-85, k=3),
           scheme="aqua", motion={11: 12})
    s.word(85.88, "the block folds round", pic("repeat", 159, y=-103, colors=("cyan", "blue")),
           scheme="white", height=154)
    s.run(86.98, "around the block", m.orbit(m.CYAN, m.BLUE), 2)
    s.draw(87.80, "another pair of hands", pic("hands", 218, k=1, colors=("white", "yellow")))
    s.word(89.12, "a question between them", actor("offer", -159, -85, 109)
           + pic("question", 75, y=-64, colors=("cyan",)) + actor("offer", 159, -85, 109, True, True),
           scheme="champagne")
    s.run(90.59, "one turn", m.busy(m.iris(m.VIOLET, m.CYAN), "twist"), 2)
    s.run(91.35, "two turns", m.orbit(m.CYAN, m.VIOLET, 1), 2)
    s.word(92.66, "back to the start", ink("purple", oval(0,0,314,197,18),
           [(229,135),(167,213),(274,202)]), y=0, width=230, height=150)
    s.word(94.52, "the light goes out", pic("lightbulb", 128, y=-108, k=1, colors=("blue", "white")))
    s.draw(95.50, "the wire snaps", ink("red", [(-296,60),(-86,60),(-37,7),(7,55)],
           [(34,-37),(75,-7),(119,-58),(296,-58)]), {11: 90})
    s.run(96.56, "rain coming back", m.scissor(m.BLUE, m.CYAN)[:4], 1.75)
    s.run(97.225, "reverse the street", m.gate_rush(m.WHITE, m.BLUE, 1)[:6], 2)


def _empty(s):
    """No kick on the return of the refrain. Give the empty bench the whole width of the stage."""
    bench = ink("blue", [(-313,-65),(313,-65),(313,-108),(-313,-108),(-313,-65)],
                [(-257,-108),(-257,-238)], [(257,-108),(257,-238)], [(-315,-238),(315,-238)])
    s.word(109.37, "the place beside her", bench, y=103, height=153)
    s.draw(110.39, "an abandoned scarf", bench + ink("red", [(-172,-66),(-114,-36),(-54,-64),(-44,-183),
           (2,-156),(-27,-57),(-101,-9),(-172,-66)]), {11: 28})
    _destination(s, 3, 111.58)
    s.look(113.14, "logo:knot_target")
    s.word(115.00, "only one shadow", actor("stand", 0, -94, 174)
           + ink("blue", [(-23,-265),(31,-265),(222,-135),(182,-135),(-23,-265)]), scheme="aqua")
    s.draw(116.28, "the ticket floats up", ticket(), {8: 166})
    _destination(s, 4, 117.72)
    s.draw(118.86, "torn at the fold", ticket(True), {11: 60})
    s.run(119.86, "the glass begins to shake", m.twin(m.CYAN, m.WHITE), 2)


def _last_bus(s):
    s.impact(80, (m.WHITE, m.RED, m.CYAN, m.GOLD))
    s.run(123.025, "passing all the windows", m.busy(m.rails(m.GOLD, m.CYAN)[:4], "twist"), 2)
    s.think(3)
    s.run(125.82, "the cloud bursts", m.busy(m.bloom(m.GOLD, m.WHITE), "flip"), 2)
    s.word(127.22, "hands open", actor("free", 0, -91, 161)
           + pic("heart", 62, x=181, y=-28, k=1, colors=("yellow",)), scheme="champagne")
    s.run(128.44, "turn and leave", m.pinwheel(m.RED, m.WHITE), 2)
    _destination(s, 5, 129.93)
    s.look(131.42, "logo:knot_rainbow")
    s.run(132.92, "chasing the sun", m.busy(m.star_chase(m.GOLD, m.WHITE)[:4], "twist"), 2)


def _walk(s):
    """The building lines turn into a pavement. Leave the dancer room to finish a turn."""
    s.look(bar(88), "prog:animation_b:1")
    s.draw(bar(90), "the shelter behind her", art.shift(shelter(empty=True), dx=-137, scale=.52)
           + actor("wave", 157, -3, 208, mirror=True), {11: 20})
    s.draw(bar(91), "first step", actor("jump", 0, -14, 246)
           + pic("sun", 73, x=217, y=195, colors=("yellow",)), {11: 32})
    s.look(bar(92), "prog:animation_b:8")
    s.draw(bar(94), "scarf becomes a horizon", ink("red", [(-314,-64),(-195,-28),(-102,-61),
           (0,-36),(98,-65),(173,-49),(308,-70)]) + pic("sun", 129, y=94, colors=("yellow",))
           + actor("free", -196, -117, 132), {11: 38})
    for n, text, scheme in ((95, CREDITS[0], "champagne"), (97, CREDITS[1], "aqua")):
        title = _letter(text, 0, 292, 121, scheme, 182)
        cue = s.draw(bar(n), "credits", title + m.sheets((-199, 199), "red"), {11: 11}, "credit")
        cue.text = text
    s.dark(DURATION-.54, "last light")


def score(lyrics=None):
    s = _Story(lyrics)
    _headlights(s)
    _window(s)
    _street(s, False)
    _first_bus(s)
    _block(s)
    _street(s, True)
    _empty(s)
    _last_bus(s)
    _walk(s)
    return s


def cues(lyrics=None):
    return show.build(show.chain(score(lyrics).cues))
