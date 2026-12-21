"""International Man • Champion, BAKEY and Jamakabi.

A jet crosses the runway. Its departure board writes the long word above
the short one on each of eight vocal calls. The first and second lists of
places turn into two runs of waving flags, with a jet banking between legs.
Keep the place of origin, the London clock and the reunion on the ground.
The airport PA is a separate voice. Only the credits revisit the title.

The recorded hook repeats every four bars within each passage. Waveform
matches put the final vowel at 1.83, 8.99, 59.14, 66.30, 102.13, 109.30,
116.46 and 123.62 s. The frame finishes on that vowel, having written the
long word across its own syllables. Flag times inside the LRC lines are
estimates from the accented syllables, not word-level transcript data.
"""

import math

from lightelf import art, show
from .. import icons, motion as m
from ._leftfield import Chart

TITLE = 'International Man'
ARTIST = 'Champion, BAKEY, Jamakabi'
AUDIO = "music/international-man.mp3"
DURATION = 143.333878
BPM = 134
BAR0 = 0.018
BAR = 240 / BPM
PEAK = 64
MOTIF = "airliner"

# Section, two inks and the ordered Program phrases for its free bars.
ACTS = (
    (0, "Departure board", "cyan white", (m.twin, m.orbit, m.weave)),
    (8, "Boarding", "blue white", (m.ladder, m.rails, m.cross_click)),
    (16, "Takeoff", "yellow cyan", (m.fan_scan, m.gate_rush, m.star_chase, m.sweep)),
    (24, "Roots", "red green", (m.bloom, m.iris, m.scissor)),
    (32, "Connection", "cyan blue", (m.orbit, m.twin, m.gate_rush)),
    (40, "Island roll call", "green white", (m.rails, m.fan_scan, m.sweep, m.curtain)),
    (48, "Arrivals", "purple yellow", (m.cross_click, m.lattice, m.star_chase)),
    (56, "One family", "white cyan", (m.twin, m.orbit, m.iris)),
    (64, "Touchdown", "yellow red", (m.star_chase, m.pinwheel, m.fan_scan, m.gate_rush, m.tunnel)),
    (72, "Local time", "white blue", (m.sweep, m.twin)),
)
SECTIONS = tuple((n, label) for n, label, *_ in ACTS)

# Bar, correction to the measured low transient (seconds), opening silhouette, response.
HITS = (
    (16, 0, m.STAR12, m.fan_scan),
    (40, 0, m.WEDGES, m.rails),
    (64, 0, m.STAR12, m.gate_rush),
)
DROPS = tuple(n for n, *_ in HITS)

# Each entry gives the time the flag has been fully drawn. India and
# Somalia share one card, drawn in order. The second run opens with a
# runway sweep. The first demonym there could mean either of two islands.
ROLL_CALL = (
    (29.46, 'BD'), (30.49, 'IN+SO'),
    (33.05, 'ENG'), (33.71, 'MW'), (34.35, 'GR'), (34.99, 'SN'),
    (35.98, 'GH'), (36.65, 'NE'), (37.37, 'CA'), (38.09, 'CN'),
    (39.07, 'US'), (39.72, 'JP'), (40.27, 'LC'),
    (43.76, 'JM'), (45.19, 'CU'), (46.66, 'ENG'),
    (73.69, 'TT'), (75.02, 'AG'), (75.78, 'BB'),
    (76.52, 'SR'), (77.19, 'PR'), (78.57, 'GD'),
    (79.13, 'SD'), (79.86, 'KE'), (80.44, 'GY'),
    (81.69, 'MM'), (82.43, 'RW'), (83.74, 'ET'), (85.05, 'MG'),
    (86.76, 'WLS'), (88.43, 'SCT'), (89.70, 'IE'),
    (90.38, 'SE'), (91.06, 'RU'), (91.66, 'AT'), (92.55, 'NZ'),
    (93.79, 'BG'), (95.66, 'TH'), (96.53, 'DE'), (97.29, 'PL'),
)

HOOKS = (1.90, 9.06, 59.21, 66.37, 102.20, 109.37, 116.53, 123.69)


def _bar_at(at):
    return (at - BAR0) / BAR


PICTURES = (
    (0, 'departure', 0),
    (3, 'suitcase', 1),
    (3.85, 'departure', 1),
    (8.25, 'suitcase', 2),
    (31.55, 'globe', 1),
    (35.8, 'handshake', 1),
    (72, 'airliner', 0),
) + tuple((_bar_at(t), 'flag', i) for i, (t, _) in enumerate(ROLL_CALL))

TITLES = tuple((_bar_at(t), TITLE.upper(), 'board', i) for i, t in enumerate(HOOKS))

# Seconds, accompanying drawing, pose and fingerprint of a word on the optional local page.
VOCALS = (
    (2.94, 'airliner', 0, '55063421957cf809'),
    (9.99, 'airliner', 1, '55063421957cf809'),
    (17.9, 'airliner', 2, '1ec41cc697cde02e'),
    (19.77, 'wristwatch', 1, '5888675d99b95617'),
    (22.46, 'airliner', 3, '58e0fb1f23046269'),
    (48.7, 'clock_tower', 3, 'c5a0d0ad7a5b0635'),
    (51.11, 'flame', 1, 'f27f17e3f0632792'),
    (60.35, 'airliner', 1, '55063421957cf809'),
    (62.48, 'pin', 1, '10d4ae679adf6e1f'),
    (67.41, 'airliner', 2, '55063421957cf809'),
    (99.66, 'parent_and_child', 2, '0c0a9c87f940fd25'),
    (103.22, 'airliner', 2, '55063421957cf809'),
    (105.4, 'pin', 2, '10d4ae679adf6e1f'),
    (106.81, 'handshake', 2, 'c95773ad30f3c059'),
    (110.39, 'airliner', 3, '55063421957cf809'),
    (117.55, 'airliner', 3, '55063421957cf809'),
    (119.61, 'pin', 3, '10d4ae679adf6e1f'),
    (121.04, 'crowd', 2, 'c95773ad30f3c059'),
    (124.76, 'airliner', 2, '55063421957cf809'),
    (126.76, 'pin', 1, '10d4ae679adf6e1f'),
    (131.36, 'airliner', 1, '1ec41cc697cde02e'),
    (134.1, 'wristwatch', 1, '5888675d99b95617'),
)
KNOTS = (
    (2.4, 'badge'),
    (54.95, 'viewfinder'),
    (23.1, 'halo'),
    (71.4, 'diamond'),
)
BUILTINS = (
    (6.1, 'a1'),
    (29.2, 'a39'),
)
LOOKS = (
    (9, 'haze:searchlights'),
    (11.8, 'geo:horizon_grid'),
    (13.5, 'geo:gem'),
    (18, 'haze:gateway'),
    (23.55, 'haze:ladder_climb'),
    (45.25, 'haze:scissor_planes'),
    (47.95, 'haze:beam_sweep'),
    (53, 'geo:trefoil'),
)
CREDITS = (
    (76, 'CHAMPION'),
    (77, 'BAKEY'),
    (78, 'JAMAKABI'),
    (79, 'INTERNATIONAL MAN'),
)

# Travel flags use ISO 3166-1 codes, with ENG/SCT/WLS for the home nations.
# The beam draws contours and hatches. No beam is black. Gold doubles for
# saffron/orange, cyan for pale blue. Large charges get the available detail.
# Bangladesh: Government Flag Rules, rule 3. Trinidad and Tobago: Ministry
# of Foreign and CARICOM Affairs, The National Flag. Reverse neither flag.
R, G, B, Y, C, W, DARK = 'red', 'green', 'blue', 'yellow', 'cyan', 'white', None


class _Cloth:
    """One flag in hoist-to-fly, top-to-bottom coordinates from 0 to 1."""
    def __init__(self, ratio):
        self.ratio = ratio
        self.lines = []

    def line(self, color, *xy):
        if color:
            self.lines.append((color, xy))

    def box(self, color, left=0, top=0, right=1, bottom=1):
        self.line(color, (left, top), (right, top), (right, bottom), (left, bottom), (left, top))

    def disc(self, color, x, y, radius, sides=12):
        self.line(color, *((x+radius*math.sin(i*math.tau/sides),
                            y-radius*self.ratio*math.cos(i*math.tau/sides)) for i in range(sides+1)))

    def star(self, color, x, y, radius, tips=5):
        self.line(color, *((x+radius*math.sin(i*math.pi/tips)*(.41 if i%2 else 1),
                            y-radius*self.ratio*math.cos(i*math.pi/tips)*(.41 if i%2 else 1))
                           for i in range(2*tips+1)))

    def bands(self, colors, vertical=False, edges=()):
        cuts = edges or tuple(i/len(colors) for i in range(len(colors)+1))
        for color, left, right in zip(colors, cuts, cuts[1:]):
            if vertical:
                self.box(color, left+.008, 0, right-.008, 1)
            else:
                self.box(color, 0, left+.014, 1, right-.014)

    def points(self, width=616, y=0):
        pts = []
        for color, line in self.lines:
            path = [(round((u-.5)*width), round(y+(.5-v)*width/self.ratio)) for u, v in line]
            pts.extend(art.to_points([path], art.COLORS[color], steps=2))
        return pts


def flag(code):
    """Compact silhouettes, with more detail for the longer holds."""
    ratio = {
        'BD': 5/3, 'TT': 5/3, 'CA': 2, 'US': 1.9, 'LC': 2, 'JM': 2,
        'CU': 2, 'ENG': 5/3, 'SCT': 5/3, 'WLS': 5/3, 'IE': 2,
        'NE': 7/6, 'SD': 2, 'SE': 8/5, 'NZ': 2, 'BG': 5/3, 'DE': 5/3,
        'PL': 8/5, 'GD': 5/3, 'RW': 3/2, 'ET': 2, 'MM': 3/2,
    }.get(code, 3/2)
    f = _Cloth(ratio)
    if code == 'BD':
        # 10 x 6 field. The red disc is shifted half a unit toward the hoist.
        f.box(G)
        for radius in (.2, .135):
            f.disc(R, .45, .5, radius, 12)
        for y in (.1, .9):
            f.line(G, (0, y), (1, y))
        for y in (.5,):
            f.line(G, (0, y), (.22, y))
            f.line(G, (.68, y), (1, y))
    elif code == 'TT':
        # A black bend (negative space) edged in white. The paired red
        # triangles stop at the outer edges of the fimbriation.
        for side in (False, True):
            def path(color, *coords):
                f.line(color, *((1-x, 1-y) if side else (x, y) for x, y in coords))
            path(R, (.18, 0), (1, 0), (1, .82), (.18, 0))
            path(W, (.16, 0), (1, .84))
            path(W, (.095, 0), (.16, 0), (1, .84), (1, .905), (.095, 0))
            for i in range(1, 8):
                path(R, (.18+i*.1, 0), (1, .82-i*.1))
    elif code == 'IN':
        f.bands((Y, W, G))
        f.disc(B, .5, .5, .093, 10)
        f.line(B, (.41, .5), (.59, .5))
        f.line(B, (.5, .36), (.5, .64))
    elif code == 'SO':
        f.box(C)
        f.star(W, .5, .5, .17)
    elif code == 'ENG':
        f.box(W)
        f.box(R, 0, .4, 1, .6)
        f.box(R, .44, 0, .56, 1)
    elif code == 'MW':
        f.bands((DARK, R, G))
        f.line(W, (0, .33), (0, 0), (1, 0), (1, .33))
        f.line(R, *((.5+.125*math.cos(a*math.pi/8), .3-.18*math.sin(a*math.pi/8)) for a in range(9)))
        for x in (.39, .5, .61):
            f.line(R, (x, .10 if x != .5 else .07), (x, .05 if x != .5 else .02))
    elif code == 'GR':
        f.box(B)
        for i in range(1, 9):
            f.line(W if i%2 else B, (10/27 if i<5 else 0, i/9), (1, i/9))
        f.line(W, (5/27, 0), (5/27, 5/9))
        f.line(W, (0, 2.5/9), (10/27, 2.5/9))
    elif code == 'SN':
        f.bands((G, Y, R), vertical=True)
        f.star(G, .5, .5, .13)
    elif code == 'GH':
        f.bands((R, Y, G))
        # Five-point negative star outlined by the gold stripe.
        f.star(Y, .5, .5, .103)
    elif code == 'NE':
        f.bands((Y, W, G))
        f.disc(Y, .5, .5, .123, 10)
    elif code == 'CA':
        f.bands((R, W, R), vertical=True, edges=(0, .25, .75, 1))
        f.line(R, (.5,.91), (.5,.77), (.37,.81), (.39,.73), (.28,.55), (.34,.53),
               (.32,.42), (.42,.52), (.39,.26), (.46,.3), (.5,.11), (.54,.3),
               (.61,.26), (.58,.52), (.68,.42), (.66,.53), (.72,.55), (.61,.73),
               (.63,.81), (.5,.77))
    elif code == 'CN':
        f.box(R)
        f.star(Y, 1/6, .25, .10)
        for x, y in ((.33,.10), (.4,.2), (.4,.35), (.33,.45)):
            f.line(Y, (x-.018,y), (x,y-.027), (x+.018,y), (x,y+.027), (x-.018,y))
    elif code == 'US':
        f.box(R)
        for i in range(1, 13):
            f.line(W if i%2 else R, (.4 if i<7 else 0, i/13), (1, i/13))
        f.box(B, 0, 0, .4, 7/13)
        for x in (.085, .2, .315):
            f.star(W, x, .27, .048)
    elif code == 'JP':
        f.box(W)
        f.disc(R, .5, .5, .2)
        f.disc(R, .5, .5, .115, 8)
    elif code == 'LC':
        f.box(C)
        f.line(W, (.34,.86), (.5,.1), (.66,.86), (.34,.86))
        f.line(Y, (.34,.86), (.5,.51), (.66,.86), (.34,.86))
    elif code == 'JM':
        for y in (0, 1):
            f.line(G, (.1,y), (.9,y), (.5,.41 if not y else .59), (.1,y))
        f.line(Y, (0,0), (1,1))
        f.line(Y, (0,1), (1,0))
        for x in (0, 1):
            f.line(Y, (x,.01), (x,.99))
    elif code in ('CU', 'PR'):
        stripe, triangle = (B, R) if code == 'CU' else (R, B)
        f.box(stripe)
        for i in range(1, 5):
            f.line(W if i%2 else stripe, (min(i, 5-i)*.3464/ratio,i/5), (1,i/5))
        f.line(triangle, (0,0), (.866/ratio,.5), (0,1), (0,0))
        f.star(W, .289/ratio, .5, .125/ratio)
    elif code == 'AG':
        f.line(R, (0,0), (0,1), (1,1), (1,0), (.5,1), (0,0))
        f.line(W, (0,0), (1,0))
        f.line(B, (.20,.40), (.80,.40), (.70,.60), (.30,.60), (.20,.40))
        f.line(W, (.30,.60), (.5,1), (.70,.60))
        f.line(Y, (.28,.4), (.36,.3), (.34,.14), (.45,.23), (.5,.04),
               (.55,.23), (.66,.14), (.64,.3), (.72,.4))
    elif code == 'BB':
        f.bands((B,Y,B), vertical=True)
        f.line(W, (.5,.8), (.5,.22), (.46,.35), (.54,.35), (.5,.22))
        f.line(W, (.4,.28), (.41,.55), (.5,.58), (.59,.55), (.6,.28))
    elif code == 'SR':
        f.bands((G,W,R,W,G), edges=(0,.20,.30,.70,.80,1))
        f.star(Y,.5,.5,.116)
    elif code == 'GD':
        f.box(R)
        f.box(R, .075, .1, .925, .9)
        for y in (.1,.9):
            f.line(Y, (.075,y), (.925,y), (.5,.5), (.075,y))
        for x in (.075,.925):
            f.line(G, (x,.1), (x,.9), (.5,.5), (x,.1))
        f.disc(R, .5, .5, .108)
        f.star(Y, .5, .5, .088)
        for x in (.31,.5,.69):
            for y in (.05,.95):
                f.star(Y, x, y, .025)
    elif code == 'SD':
        f.box(W)
        f.box(R,0,0,1,.33)
        f.line(W, (.22,.67), (1,.67))
        f.line(G, (0,0), (.33,.5), (0,1), (0,0))
    elif code == 'KE':
        f.box(W)
        f.box(G,0,.70,1,1)
        f.box(R,0,.34,1,.66)
        f.line(W, (.38,.09), (.62,.91))
        f.line(W, (.62,.09), (.38,.91))
        f.line(R, (.5,.08), (.41,.5), (.5,.92), (.59,.5), (.5,.08))
    elif code == 'GY':
        f.box(G)
        f.line(W, (0,0), (1,.5), (0,1))
        f.line(Y, (0,.04), (.93,.5), (0,.96))
        f.line(R, (0,0), (.5,.5), (0,1), (0,0))
    elif code == 'MM':
        f.bands((Y,G,R))
        f.star(W,.5,.5,.242)
    elif code == 'RW':
        f.bands((C,Y,G), edges=(0,.5,.75,1))
        f.star(Y, .82, .25, .111, 8)
    elif code == 'ET':
        f.bands((G,Y,R))
        f.disc(B,.5,.5,.167)
        f.star(Y,.5,.5,.124)
    elif code == 'MG':
        f.box(W,0,0,1/3,1)
        f.box(R,1/3,0,1,.5)
        f.box(G,1/3,.5,1,1)
    elif code == 'WLS':
        f.box(W,0,0,1,.5)
        f.box(G,0,.5,1,1)
        # Dragon facing the hoist. The arched wing connects to a curled tail.
        f.line(R,(.12,.24),(.21,.17),(.17,.09),(.3,.16),(.36,.13),(.3,.27),
               (.34,.41),(.44,.49),(.4,.25),(.53,.09),(.75,.16),(.63,.21),
               (.69,.32),(.57,.3),(.58,.43),(.49,.4),(.57,.52),(.72,.58),
               (.83,.44),(.8,.3),(.74,.38),(.76,.22),(.89,.31),(.88,.56),
               (.75,.7),(.65,.67),(.69,.83),(.57,.86),(.6,.78),(.55,.67),
               (.39,.65),(.38,.8),(.25,.85),(.31,.73),(.3,.57),(.24,.54),
               (.2,.65),(.15,.47),(.26,.43),(.24,.32),(.16,.33),(.12,.24))
    elif code == 'SCT':
        f.box(B)
        for side in (0, 1):
            v = 1 - side
            f.line(W, (0,.09+.82*side), (.91,v))
            f.line(W, (.09,side), (1,.09+.82*v))
    elif code == 'SE':
        f.box(B)
        f.box(Y,0,.4,1,.6)
        f.box(Y,5/16,0,7/16,1)
    elif code == 'NZ':
        f.box(B)
        f.line(W, (0,0), (.5,.5))
        f.line(W, (0,.5), (.5,0))
        f.line(R, (.25,0), (.25,.5))
        f.line(R, (0,.25), (.5,.25))
        for x,y in ((.74,.2),(.63,.4),(.83,.35),(.74,.79)):
            f.star(R,x,y,.04)
    elif code == 'TH':
        f.bands((R,W,B,W,R), edges=(0,1/6,2/6,4/6,5/6,1))
    elif code == 'DE':
        f.box(W)
        f.box(R,0,1/3,1,2/3)
        f.box(Y,0,2/3,1,1)
    else:
        f.bands({'IE': (G,W,Y), 'RU': (W,B,R), 'AT': (R,W,R),
                 'BG': (W,G,R), 'PL': (W,R)}[code], vertical=code=='IE')
    return f


def _departure(k):
    """The jet framed by a receding centre line, then climbing over the horizon."""
    runway = m.segs([((-310, -282),(-48, -58)), ((310, -282),(48, -58)),
                     ((0, -69),(0, -95)), ((0, -135),(0, -195)),
                     ((0, -225),(0, -310))], 'cyan')
    jet = icons.icon('airliner', k, ('white','cyan'), 254, y=118, turn=7+11*k)
    return runway + jet


def _board(k):
    """Laser writing order is important. First line takes 89 points, last 20."""
    top, bottom = (('white', 'cyan'), ('cyan', 'white'), ('white', 'gold'), ('gold', 'white'),
                   ('white', 'cyan'), ('cyan', 'gold'), ('white', 'rainbow'), ('rainbow', 'white'))[k]
    large = m.lettering('INTERNATIONAL', 'Futural', top, 100, y=101, width=336, budget=89)
    short = m.lettering('MAN', 'Futural', bottom, 154, y=-81, width=250, budget=20)
    return large + short


class _Flight(Chart):
    def picture(self, at, name, pose, caption="", label="Picture"):
        if name == 'airliner' and caption:
            # A compact silhouette lets the preceding title linger while
            # still landing the plane on the following syllable.
            jet = [(-264,119),(-276,198),(-248,198),(-205,151),(-72,151),
                   (-127,259),(-89,259),(10,151),(174,151),(247,114),
                   (203,93),(23,93),(-87,14),(-114,14),(-62,93),(-238,93),(-264,119)]
            points = art.to_points([jet], art.COLORS[self.palette(at)[0]], steps=2)
            points += m.lettering(caption, "Futural", "white", 124, y=-139, width=296, budget=45)
            cue = show.frame(at, label + " · jet", points, {11: 27+pose*6})
        elif name == 'flag':
            codes = ROLL_CALL[pose][1].split('+')
            if len(codes) == 1:
                points = flag(codes[0]).points()
            else:
                points = flag(codes[0]).points(416, 163) + flag(codes[1]).points(416, -163)
            cue = show.frame(at, 'Flag • ' + ' / '.join(codes), points, {11: 36 + 6*(pose%4)})
            cue.flags = tuple(codes)
        elif name == 'board':
            cue = show.frame(at, 'Departure board • ' + str(pose+1), _board(pose), {11: 11+pose*2})
            cue.text = caption
        elif name == 'departure':
            cue = show.frame(at, 'Jet over the runway', _departure(pose), {11: 35+pose*14})
        else:
            return super().picture(at, name, pose, caption, label)
        cue.names, cue.keyword = (name,), bool(caption)
        return cue


_chart = _Flight("international-man", BPM, BAR0, DURATION, ACTS, HITS, PEAK, "Futural", MOTIF)
bar, where = _chart.bar, _chart.where


def cues(lyrics=None):
    # Bank between the first pair of flags and the next crossing.
    bank = m.busy(m.fan_scan(m.CYAN, m.GOLD, 3), "twist")[:8]
    climb = m.busy(m.scissor(m.GREEN, m.WHITE, 1), "flip")[:8]
    flare = m.burst(m.RAINBOW, 2)[:4]
    beacon = m.strobe(m.star_chase(m.WHITE, m.GOLD, 2)[:4])
    replies = ((17.625, "Takeoff · bank left", bank, 2),
               (40.5, "Island crossing · wings level", climb, 2),
               (64.32, "Touchdown · wing lights", flare, 1),
               (_bar_at(118.54), "Touchdown · runway beacons", beacon, 2))
    return _chart.build(lyrics, PICTURES, VOCALS, TITLES, KNOTS, BUILTINS, LOOKS, CREDITS, replies)


def slot_report(lyrics=None, words=False):
    return "\n".join(f"{c.at:7.2f}  {c.label}" for c in cues(lyrics))
