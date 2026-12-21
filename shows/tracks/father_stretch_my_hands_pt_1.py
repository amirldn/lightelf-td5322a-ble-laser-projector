"""Father Stretch My Hands Pt. 1 • Daybreak

The bass grid fits 113.01 BPM. New low end at 17.01 and the drum
entrances at 34.00 and 101.96 place the origin at 23 ms. The choir
floats over this clock. Vocal offsets follow the midband attacks and
the matching eight-bar repeats, with room for a trace after each hit.

 0–7   Blue shafts part into eight bars of light in the air.
 8–15  Violet choir. A fan clears the horizon, a parrot flies up,
       double chevrons enclose the producer ID and the room goes dark.
16–23  Gold. An arch rises over the lettering and unfolds into spokes.
24–31  Cyan. Birds break out of the arch and a crowd answers.
32–47  Red. A garment catches a splash. An ascent, a scribble,
       then the outline of a pair of eyes opening before the reprise.
48–55  Gold arch with longer rays, then an eagle takes the entire wall.
56–63  One prism strike. The arch closes into a disc. Artist, title, cut.

Single-stroke capitals sit in open space below the arch. No private
page means each of those cuts goes to a moving drawing instead.
"""
import hashlib
from math import cos, pi, sin
from pathlib import Path

from lightelf import art, show
from .. import icons, motion as m
from ..lyrics import parse_lyrics

ARTIST = "Kanye West"
TITLE = "Father Stretch My Hands Pt. 1"
AUDIO = "music/father-stretch-my-hands-pt-1.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / AUDIO.replace(".mp3", "-lyrics.txt")
DURATION = 135.92
BPM, BAR0 = 113.01, .023
BAR = 240 / BPM
PEAK = 56
DROPS = (16, 24, 48, PEAK)
SECTIONS = ((0, "Shafts"), (8, "Choir"), (16, "Dawn"), (24, "Flight"),
            (32, "Verse"), (48, "Daybreak"), (56, "Prism"), (61, "Credits"))
BUILTINS = {10: "prog:animation_a:10", 52: "prog:animation_a:6"}
LOGOS = {12: "diamond", 22: "halo", 37: "pair", 45: "target", 59: "hexagon"}


def bar(n, beat=0):
    return BAR0 + (n + beat / 4) * BAR


def where(seconds):
    n = max(0, int((seconds - BAR0) / BAR))
    return f"{next(name for start, name in reversed(SECTIONS) if start <= n)} | bar {n}"


# bar, seconds from downbeat, page line, token slice, alternate image
SLOTS = (
    (9, .99, 2, 3, 4, "bolt"),
    (14, 1.84, 4, 1, 3, "hands"),
    (16, 1.21, 5, 1, 2, "birds"),
    (18, 1.10, 6, 1, 2, "heart"),
    (21, .47, 7, 4, 5, "sun"),
    (24, 1.22, 9, 4, 5, "birds"),
    (26, 1.20, 10, 4, 5, "hands"),
    (29, 1.02, 11, 7, 8, "heart"),
    (30, 1.24, 12, 6, 7, "people"),
    (32, .97, 13, 5, 6, "person"),
    (35, 1.02, 16, 4, 5, "scribble"),
    (40, .92, 21, 4, 5, "person"),
    (43, .95, 24, 0, 1, "people"),
    (48, 1.33, 30, 1, 2, "sun"),
    (50, 1.10, 31, 1, 2, "heart"),
    (56, 1.24, 34, 4, 5, "birds"),
    (58, 1.17, 35, 4, 5, "hands"),
)


def _words(lyrics):
    if lyrics is None:
        lyrics = LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""
    lines = [line for _, group in parse_lyrics(lyrics)[0] for line in group]
    page = repr([(r.text, r.asides) for r in lines])
    if hashlib.sha256(page.encode()).hexdigest() != (
            "2ee90bdd683c19564ad1e1d5d7379a3490862aea525ff4e71eb42f088b4b6ebb"):
        return {}
    selected = {}
    for n, _, i, a, b, _ in SLOTS:
        line = lines[i].asides[0] if n == 14 else lines[i].text
        selected[n] = " ".join(line.split()[a:b]).strip(",.!?").upper()
    return selected


def slot_report(lyrics=None, words=False):
    return f"{len(_words(lyrics))}/{len(SLOTS)} private cues"


def _garment(k):
    half = [(0, 66), (15, 71), (23, 86), (58, 76), (98, 40), (73, 8),
            (49, 25), (49, -86), (0, -86)]
    splash = [(12, 9), (18, 32), (25, 13), (41, 17), (32, 0), (37, -15),
              (21, -9), (6, -18), (9, -2), (-4, 6), (12, 9)]
    return [(0, half + [(-x, y) for x, y in half[-2::-1]])] + ([(1, splash)] if k else [])


icons.add({"splashed_tee": icons.Icon(_garment, 2, {11: 80}, "a splash on a short sleeve top")},
          {"splashed_tee": (3, {"clothing", "street"})})


def _palette(n):
    if n < 8:
        return "blue", m.BLUE
    if n < 16:
        return "purple", m.VIOLET
    if 24 <= n < 32 or n > PEAK:
        return "cyan", m.CYAN
    if 32 <= n < 48:
        return "red", m.RED
    return "yellow", m.GOLD


def _arch(k, color):
    def arc(r, count):
        return [(r * cos(pi * i / count), 69 + r * sin(pi * i / count))
                for i in range(count + 1)]
    rays = list(zip(arc(145, k), arc(182 + 6 * k, k)))
    return art.to_points([arc(119, 14), *rays], m.C[color], steps=2)


def _type(n, text):
    hue = _palette(n)[0]
    ink = {"purple": "violet", "yellow": "gold"}.get(hue, hue)
    if n in (16, 21, 48):
        k = {16: 5, 21: 7, 48: 11}[n]
        return (m.lettering(text, "Futural", "white" if n == 16 else ink,
                            149, -112, width=302, budget=75)
                + _arch(k, hue if n == 16 else "white"))
    if n == 14:
        name = m.stacked(text.split(), "Futural", "white", budget=87, scale=.78)
        sides = [[(s*x, y) for x, y in ((258, 182), (321, 0), (258, -182))]
                 for s in (-1, 1)]
        return name + art.to_points(sides, m.C[hue], steps=2)
    if n in (24, 26, 56, 58):
        trim = [[(s*x, t*y) for x, y in ((35, 129), (149, 162), (285, 205 + n % 5 * 23))]
                for s in (-1, 1) for t in (-1, 1)]
    elif n == 35:
        trim = [[(x, s*y) for x, y in ((-284, 161), (-87, 161), (0, 256),
                                        (65, 161), (284, 161))] for s in (-1, 1)]
    else:
        trim = [[(-275, s*(129 + n % 4 * 21)), (275, s*(129 + n % 4 * 21))] for s in (-1, 1)]
    font = "Roman Duplex" if n in (9, 40) else "Futural"
    white = n in (24, 29, 35, 43, 50, 58)
    return (m.lettering(text, font, "white" if white else ink, 166, width=305, budget=89)
            + art.to_points(trim, m.C[hue if white else "white"], steps=2))


def _image(n, name, phase):
    hue = _palette(n)[0]
    pts = icons.icon(name, phase % icons.ICONS[name].steps, ("white", hue), 222)
    return m.hard_fit(pts + m.rays_round(6 + n % 9, hue, inner=253, outer=324), 122)


PICTURES = {
    13: "hands", 17: "sun", 23: "hands",
    25: "birds", 31: "people",
    34: "splashed_tee", 36: "rocket", 38: "person", 41: "scribble",
    46: "eyes", 49: "sun", 54: "hands",
    60: "sun",
}
SHAFTS = (m.sweep, m.twin, m.rails, m.ladder, m.weave, m.scissor, m.fan_scan, m.curtain)
LIGHT = (m.star_chase, m.bloom, m.orbit, m.iris, m.pinwheel, m.gate_rush, m.cross_click, m.tunnel)


def _light(n, beat=0):
    color = _palette(n)[1]
    if n in DROPS and beat == 0:
        steps = m.burst(m.RAINBOW if n == PEAK else (color, m.WHITE), n % 7)[:7]
        label = f"Flare {n}"
    else:
        look = SHAFTS[n] if n < 8 else LIGHT[(n + 3 * beat + n // 8) % 8]
        steps = m.busy(look(color, m.WHITE, n % 5 + beat), ("flip", "pump", "twist")[n % 3])[:8]
        if n >= 8:
            steps[1::4] = [m.spec(m.FAN5, color=color, rotate=192, zoom=210),
                           m.spec(m.STAR12, color=m.WHITE, rotate=223, hmove=188)]
            steps[3] = m.OFF
        label = f"Light {n}.{beat} · {look.__name__}"
    scenes = m.Grid(BPM).fit(steps, 2)
    cue = show.program(bar(n, beat), label, scenes)
    cue.scenes = scenes
    return cue


def cues(lyrics=None):
    from ..library import get

    selected = _words(lyrics)
    score = []
    slots = {s[0]: s[1:] for s in SLOTS}
    for n in range(61):
        if n in DROPS:
            score.extend((show.blackout(bar(n) - 1.14), _light(n)))
        if n in slots:
            delay, line, _, _, alternate = slots[n]
            word = selected.get(n)
            pts = _type(n, word) if word else _image(n, alternate, n)
            cue = show.frame(bar(n) + delay, f"Panel {line:02}", pts, {11: 125})
            cue.text = word
            cue.line_index = line
            score.append(cue)
        elif n in PICTURES:
            name = PICTURES[n]
            score.append(show.frame(bar(n) + (.32 if n == 23 else .93), f"Drawing {n}", _image(n, name, n + 1),
                                    {11: 100} if n == 34 else {11: 156, 8: 213}))
        elif n in LOGOS:
            cue = get("logo:knot_" + LOGOS[n]).cues(bar(n) + 1.02, colors=(_palette(n)[0], "white"))[0]
            cue.cnf[5], cue.cnf[11] = 0, 161
            score.append(cue)
        elif n in BUILTINS:
            score.extend(get(BUILTINS[n]).cues(bar(n), hold=2 * BAR))
        elif n - 1 not in BUILTINS and n + 1 not in DROPS:
            if n in (19, 27):
                score.append(_light(n, 1))
            elif n in (33, 44, 51, 57):
                score.extend((_light(n, 1), _light(n, 3)))
            else:
                score.extend((_light(n), _light(n, 2)))
    title = TITLE.upper().split()
    lines = [" ".join(title[i:i+2]) for i in range(0, len(title), 2)]
    score.append(show.frame(bar(61.24), "Credits", m.lettering(ARTIST.upper()), {11: 35}))
    score.append(show.frame(bar(62.42), "Credits",
                            m.stacked(lines, "Futural", "white", budget=158, scale=.97), {11: 35}))
    score.append(show.blackout(DURATION - .16))
    # Slot half-bar flourishes into the spare transmission time between
    # drawings. Leave every word whole for at least a second.
    placed = []
    for cue in show.build(show.chain(score)):
        if placed and placed[-1].kind == show.FRAME and cue.at < bar(61):
            prev = placed[-1]
            for tick in range(int((prev.at - BAR0) * 4 / BAR) + 2, 244):
                n, beat = divmod(tick, 4)
                if bar(n, beat) > cue.send_start - .415:
                    break
                if bar(n, beat) - prev.at < 1.11:
                    continue
                fill = show.encode(_light(n, beat))
                if fill.at - prev.at >= fill.seconds + .415 and cue.at - fill.at >= cue.seconds + .415:
                    placed.append(fill)
                    break
        placed.append(cue)
    return show.build(show.chain(placed))
