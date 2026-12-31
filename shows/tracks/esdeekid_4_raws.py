"""4 Raws by EsDeeKid: a masked figure in a strip-lit underpass, and the light tubes that fail round him.

The song is not in the repo, nor are its words (music/esdeekid-4-raws-lyrics.txt, read at runtime if it is there).

THE GRID, measured on this file (146.667 s decoded). 144.0 BPM from 0.007 s, so bar n starts at 0.007 + 1.6667 n
and the file is exactly 88 bars. An onset comb over the low band peaks at 90, which is the loop's own dotted kick
pattern and not the tempo; tools.beatgrid's 143.993 is right, because on it every event of the two-bar loop falls on a
sixteenth: kicks on beat 1, the "and" of 2 and beat 4 of the first bar and on beat 2 of the second, the snare on beat
3 of EVERY bar (so it feels like 72, half-time). The low kick is at half its peak 11 ms after the bar line at all three
drops (bars 8, 58, 80). Sections are whole bars, and the hook comes round every 24:

    bars  0-7    a pad and no drums at all (30-90 Hz energy under 0.5, against about 3000 later)
    bars  8-15   DROP: the 808 and the drums enter on the bar line; nobody raps until an aside on bar 15, beat 4
    bars 16-23   the hook, eight lines, a line a bar (bar 23 swaps the loop for a kick fill)
    bars 24-39   verse one: seven lines, then eight
    bars 40-47   the hook again, with an extra clap layer
    bars 48-55   verse two (the clap stays; bar 55 has the same fill as bar 23)
    bars 56-57   the drums and the 808 drop out: the voice alone
    bars 58-63   DROP: everything back; the verse finishes over it
    bars 64-71   the hook, third time
    bars 72-78   verse one's first seven lines again
    bar  79      the drums drop out under the last line
    bars 80-87   DROP: the bare loop, no voice, to the end of the file

THE VOICE. The instrumental loop is known from bars 8-14 and 80-86, so subtracting it leaves the rap. The hook's
rhyme falls on beat 1 of the bar AFTER its line begins (on all three passes); the verses rhyme late
in the bar, 2.7 beats in. A picture for each half of a line therefore lands on beats 3 and 1 in the hook, and at 0.7
and 2.7 beats in the verses. The web .lrc sits about 0.2 s ahead of the voice and is a guide only: page lines 10
and 22 are a second early in it (the reprise of line 10 disagrees with its first pass), and line 17 a second late (it
leaves that line 0.3 s). Bars 31-34 are rapped without a gap, so line 17's own start is the least certain here.

WHAT IT LOOKS LIKE
  * Stark white, and red for whatever is wrong. No other colour until the peak.
  * The motif is a fluorescent tube, standing either side of every picture. The tubes start straight; as the song
    goes on they kink further out of true (`wear`). Tubes hit at every drop: a white row at 8, a full
    spectrum at bar 58 (white light overloading and splitting into its colours: the one rainbow, bars 58-61), and
    red and white for the title at 80.
  * The lead is the masked figure: far down the underpass at bar 9, nearer at 14, eyes shut and then open on the
    aside, only his eyes when the drums cut out, face to face at 70, under one lamp for the
    last line, and walking away from it at the end.
  * The hook is one story told three ways, a line at a time: four in a car, round the streets, the chase and the way
    out, the manager's tactics, one tube swapped for another (beams), one face becoming another, cut and heartbeat,
    the net and the weight. Verse lines that go near drink, drugs or violence get the tubes, the logo or a neutral
    reading of a word, and nothing of the line itself.
  * Haze leads bars 0-7: one tube, a sheet, scissoring planes, searchlights, a floor and ceiling, a corridor, a
    gateway, a ladder; then the current rises into the drop.

FLICKER. A failing tube invites a strobe, and docs/show-craft.md rules one out (photosensitivity: cuts no faster than
0.2 s and never full-frame on/off). So the tubes fail one or two at a time while others stay lit, no list has a dark
step or a step under 0.2 s, no list changes colour more than 2.5 times a second, and the rise into the first
drop adds tubes instead of flashing. Darkness is only ever one held blackout before a drop.

CREDITS: the tubes for a bar, the title with four of them at bar 81, the artist for two bars at 84, a last logo, the figure leaving.
"""

from __future__ import annotations

import hashlib
import itertools
import random
import re
from pathlib import Path

from lightelf import show
from .. import icons, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import OWN, RED, WHITE, spec

TITLE, ARTIST = "4 Raws", "EsDeeKid"
AUDIO = "music/esdeekid-4-raws.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "esdeekid-4-raws-lyrics.txt"
DURATION, BPM, BAR0 = 146.667, 144.0, 0.007
G = motion.Grid(BPM)
BEAT, BAR = G.beat, 4 * G.beat
SECTIONS = [(-1, "the underpass"), (8, "the tubes strike"), (16, "hook one"), (24, "verse one"), (32, "verse one: the crowd"),
            (40, "hook two"), (48, "verse two"), (56, "the voice alone"), (58, "OVERLOAD"), (62, "verse two: the end"),
            (64, "hook three"), (72, "verse one again"), (79, "the last line"), (80, "title"), (84, "credits")]
DROPS = (8, 58, 80)
PEAK, PEAK_END = 58, 62
HOOKS = (16, 40, 64)
BLACKOUT = 1.06                  # a short list after a blackout needs 0.62 s of wire, a 0.3 s gap and 0.1 s of slack
FASTEST = 0.2                    # seconds: no step of any list is shorter (docs/show-craft.md, principle 16)
BUILTINS = {10: "prog:animation_a:19", 82: "prog:animation_a:46"}      # a bat; a hexagon tunnel
SPECTRUM = icons.PALETTE
W, R, WR, RW = ("white",), ("red",), ("white", "red"), ("red", "white")

# (bar, beat) at which each line of the page starts, measured on the voice with the loop taken out (a quarter beat)
LINES = ([(15, 3.0)] + [(16 + k, b) for k, b in enumerate((1.4, 1.4, 1.0, 1.4, 1.0, 1.4, 1.0, 1.3))]
         + [(24, 1.4), (25, 3.3), (26, 3.3), (27, 3.3), (28, 3.3), (29, 3.3), (30, 3.3)]
         + [(31, 3.3), (32, 1.0), (33, 0.0), (34, 2.4), (35, 3.3), (36, 3.3), (37, 3.3), (38, 3.3)]
         + [(40 + k, b) for k, b in enumerate((1.4, 1.4, 1.0, 1.4, 1.0, 1.4, 1.0, 1.3))]
         + [(48, 1.2), (48, 3.3), (49, 3.3), (50, 3.3), (51, 3.3), (52, 3.3), (53, 3.3), (54, 3.3), (55, 3.0), (56, 3.5),
            (57, 3.4), (58, 3.3), (59, 3.3), (60, 3.3), (61, 3.3), (62, 3.3)]
         + [(64 + k, b) for k, b in enumerate((1.4, 1.4, 1.0, 1.4, 1.0, 1.4, 1.0, 1.3))]
         + [(72, 1.4), (73, 3.3), (74, 3.3), (75, 3.3), (76, 3.3), (77, 3.3), (78, 3.3)])


def bar(n, beat=0):
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t):
    n = (t - BAR0) / BAR
    return f"bar {n:5.1f}  {next((s for first, s in reversed(SECTIONS) if n >= first - 1e-6), 'the underpass')}"


# --- the page: only a few chosen neutral words may appear, matched by digest --------------------------------------

def lyrics_source():
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics=None):
    """A slot per line of the page, in order, and a note if the page has another number of lines."""
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    text = [line.text or " ".join(line.asides) for _, group in sections for line in group]
    if text and ARTIST.lower() in text[0].lower() and TITLE.lower() in text[0].lower():      # the page's own "Artist - Title" line
        text = text[1:]
    rows = [Slot(n + b / 4, 3, "line", ("song", 0), text=text[i] if i < len(text) else None, yours=i < len(text), role=f"line {i}")
            for i, (n, b) in enumerate(LINES)]
    return rows, [f"expected {len(rows)} lines, found {len(text)}"] if text and len(text) != len(rows) else []


def slot_report(lyrics=None, words=False):
    rows, notes = slots(lyrics)
    return "\n".join([f"{s.role:8} {bar(s.bar):7.2f}s   {where(bar(s.bar))}   {len(s.text or '')} letters" for s in rows] + notes)


# line -> (which word, its sha256 digest). A changed page, or none, simply shows the picture alone.
VOCAL = {12: (-1, "92c9bac8559e"), 26: (-1, "5800f4e966aa"), 30: (-1, "48271388865e"), 33: (4, "9e861941ad8b"),
         55: (-1, "e0cf52185d52")}


def token(rows, line):
    """The chosen word of a line, in capitals, if the page still has exactly that word there."""
    pos, digest = VOCAL[line]
    words = re.findall("[a-z0-9]+", re.sub(r"\(.*?\)", "", (rows[line].text or "").lower()))
    if -len(words) <= pos < len(words) and hashlib.sha256(words[pos].encode()).hexdigest()[:12] == digest:
        return words[pos].upper()
    return None


# --- pictures of this song's own: [(role, stroke)] in a box of -100..100 ---------------------------------------------

_arc, _all = icons.arc, icons.arrange


def _line(*xy):
    return [[xy[i], xy[i + 1]] for i in range(0, len(xy), 2)]


def _hood(k=0):
    """The masked face: a hood, a mask, a slit. 0 eyes shut, 1 open, 2 looking aside, 3 glaring."""
    k %= 4
    out = [(0, _line(-84, -98, -88, -10, -64, 58, 0, 98, 64, 58, 88, -10, 84, -98)), (0, _arc(0, -8, 56, 72, 90, 450, 10)),
           (1, _line(-44, 34, 44, 34, 48, 4, -48, 4, -44, 34))]
    for s in (-1, 1):
        if k == 0:
            out.append((1, _line(s * 34, 17, s * 12, 17)))
        elif k == 3:
            out.append((1, _line(s * 38, 28, s * 10, 12, s * 34, 10, s * 38, 28)))
        else:
            x = s * 22 + (10 if k == 2 else 0)
            out.append((1, _line(x - 9, 19, x, 29, x + 9, 19, x, 9, x - 9, 19)))
    return out


def _slit(k=0):
    """Only the eyes, in the dark: the slit of the mask."""
    return [part for part in _all(_hood((1, 2, 3)[k % 3]), scale=2.0, dy=-38) if part[0] == 1]


def _figure(k=0):
    """The masked figure on foot: 0 facing, 1 mid-stride."""
    legs = ((-12, -98, -6, -20, 6, -20, 12, -98), (-34, -96, -2, -20, 4, -20, 26, -90))[k % 2]
    return [(0, _line(-12, 62, 0, 98, 12, 62, 30, 40, 24, -30, -24, -30, -30, 40, -12, 62)), (0, _line(*legs)), (1, _line(-9, 70, 9, 70))]


def _carful(k=0):
    """Four in a car, head on: 0 four heads behind the glass, 1 its lamps lit."""
    out = [(0, _line(-92, -50, -96, -4, -70, 10, -52, 62, 52, 62, 70, 10, 96, -4, 92, -50, -92, -50)), (0, _line(-70, 10, 70, 10))]
    out += [(1, _line(x - 9, 12, x - 8, 34, x, 44, x + 8, 34, x + 9, 12)) for x in (-42, -14, 14, 42)]
    return out + ([(1, _line(s * 88, -22, s * 58, -22, s * 40, -96)) for s in (-1, 1)] if k % 2 else [])


def _tactics(k=0):
    """A manager's board: the pitch, two noughts, a cross, and the move (1: the move finished)."""
    end = (30, 30) if k % 2 == 0 else (70, 48)
    return [(0, _line(-98, -66, -98, 66, 98, 66, 98, -66, -98, -66)), (0, _line(0, 66, 0, -66)), (0, _arc(-60, -26, 14, 14, 0, 360, 6)),
            (1, _line(48, -40, 72, -16)), (1, _line(48, -16, 72, -40)), (1, _line(-50, -10, -20, 34, *end)),
            (1, _line(end[0] - 18, end[1] + 14, *end, end[0] - 16, end[1] - 14))]


def _scalpel(k=0):
    """A fine blade, and the stitch it leaves (1: two more stitches)."""
    out = [(0, _line(98, 72, 14, 12, 4, 26, 86, 88, 98, 72)), (1, _line(14, 12, -30, -26, -8, 14, 4, 26)), (1, _line(-94, -62, 70, -62))]
    return out + [(0, _line(x - 8, -44, x + 8, -80)) for x in ((-60, 0) if k % 2 == 0 else (-70, -30, 10, 50))]


def _weighed(k=0):
    """A figure under a ton weight: 0 holding it up, 1 knees gone."""
    y = (0, -26)[k % 2]
    return [(0, _line(-74, 30 + y, -52, 92 + y, 52, 92 + y, 74, 30 + y, -74, 30 + y)), (1, _line(-40, 30 + y, -22, -8 + y, 22, -8 + y, 40, 30 + y)),
            (1, _arc(0, 11 + y, 13, 13, 90, 450, 6)), (1, _line(0, -8 + y, 0, -46 + y)),
            (1, _line(-26 - 8 * (k % 2), -98, -26 * (k % 2) - 12, -70, 0, -46 + y, 26 * (k % 2) + 12, -70, 26 + 8 * (k % 2), -98))]


def _boards(k=0):
    """A plank floor; one plank lifts and light comes up through the gap."""
    lift = (18, 46)[k % 2]
    out = [(0, _line(-98, y, 98, y)) for y in (-80, -48, -16)] + [(0, _line(-98, 16, -40, 16, 60, 16 + lift, 66, 4 + lift, -30, 2))]
    return out + [(1, _line(x, 6, x + d, 60 + 1.0 * lift)) for x, d in ((0, -26), (24, 0), (48, 26))]


def _peak(k=0):
    """A mountain with fire in its mouth: 0 smouldering, 1 erupting."""
    out = [(0, _line(-98, -80, -46, 10, -30, 0, -14, 34, 14, 34, 32, -6, 48, 6, 98, -80, -98, -80))]
    top = (62, 92)[k % 2]
    out += [(1, _line(-14, 34, -24, top - 6, -6, 50, 2, top, 10, 50, 24, top - 10, 14, 34)), (1, _line(4, 34, -8, 0, 10, -30, -4, -78))]
    return out


def _tally(k=0):
    """Two panels on posts: nil and four, then four and four."""
    four = lambda x: [(1, _line(x + 6, 40, x - 18, 2, x + 20, 2)), (1, _line(x + 8, 18, x + 8, -28))]
    left = four(-48) if k % 2 else [(1, _line(-64, 40, -32, 40, -32, -28, -64, -28, -64, 40))]
    return [(0, _line(-98, -52, -98, 64, 98, 64, 98, -52, -98, -52)), (0, _line(0, 64, 0, -52)), (0, _line(-60, -52, -60, -96)),
            (0, _line(60, -52, 60, -96))] + left + four(48)


def _sword(k=0):
    """A sword: 0 in its scabbard, 1 drawn and raised, a glint on the tip."""
    hilt = [(1, _line(-24, 0, 24, 0)), (1, _line(0, 0, 0, -30))]
    blade = [(0, _line(-8, 0, -8, 104, 0, 124, 8, 104, 8, 0))]
    if k % 2 == 0:
        return _all(blade + hilt + [(0, _line(-15, 14, -15, 112, 0, 134, 15, 112, 15, 14, -15, 14))], scale=0.8, turn=205, dx=-20, dy=40)
    return _all(blade + hilt, scale=1.0, turn=-28, dx=-28, dy=-52) + [(1, _line(44, 92, 74, 92)), (1, _line(59, 76, 59, 100))]


def _dog(k=0):
    """A stray, side on: 0 standing, 1 head up, barking."""
    up = (0, 14)[k % 2]
    return [(0, _line(-98, 50, -72, 12, 24, 16, 40, 38 + up, 58, 42 + up, 66, 30 + up, 94, 22 + up, 90, 6 + up, 58, 2 + up, 42, -16, 38, -66,
                      24, -66, 20, -20, -44, -20, -50, -66, -64, -66, -72, 12)), (1, _line(44, 38 + up, 30, 10 + up, 48, 14 + up, 54, 38 + up)),
            *([(1, _line(104, 24 + a, 122, 30 + 2 * a)) for a in (-10, 8)] if k % 2 else [])]


def _rat(k=0):
    """A rat, side on: 0 low, 1 up on its hind legs."""
    body = [(0, _line(92, -30, 60, 2, 44, 6, 10, 34, -40, 28, -66, -10, -60, -40, 60, -40, 92, -30)), (0, _arc(44, 16, 14, 14, -20, 200, 4)),
            (1, _line(-60, -36, -88, -46, -76, -66, -100, -78)), (1, _line(66, -14, 72, -14)), (1, _line(-30, -40, -22, -56)), (1, _line(36, -40, 44, -56))]
    return body if k % 2 == 0 else _all(body, turn=38, dy=-4, scale=0.95)


def _whiskers(k=0):
    """A fish with whiskers: 0 as itself, 1 with a mask held in front."""
    out = [(0, _line(-98, 34, -60, 2, -98, -34)), (0, _line(-60, 2, -20, 38, 40, 34, 78, 0, 40, -30, -20, -34, -60, 2)),
           (1, _line(74, 8, 98, 30)), (1, _line(74, -8, 98, -32))]
    return out + ([(1, _line(30, 26, 62, 22, 62, -4, 30, -2, 30, 26)), (1, _line(44, 26, 40, 60))] if k % 2 else [(1, _line(46, 10, 54, 18, 58, 8, 46, 10))])


def _quid(k=0):
    """A pound coin: 0 flat on, 1 in the air."""
    pound = _line(34, 34, 14, 50, -8, 42, -12, 20, -12, -44, 36, -44)
    return [(0, _arc(0, 0, 94, 94, 90, 450, 14)), (1, pound), (1, _line(-32, 2, 18, 2))] + ([(0, _line(-60, -98, 60, -98))] if k % 2 else [])


MINE = {"hood": _hood, "slit": _slit, "figure": _figure, "carful": _carful, "tactics": _tactics, "scalpel": _scalpel, "weighed": _weighed,
        "boards": _boards, "peak": _peak, "tally": _tally, "sword": _sword, "dog": _dog, "rat": _rat, "whiskers": _whiskers,
        "quid": _quid}


def P(name, k=0, colors=WR, size=250, x=0, y=0, **how):
    if name in MINE:
        return icons.render(MINE[name](k), colors, size, x, y, **how)
    return icons.icon(name, k, colors, size, x, y, **how)


# --- the light tubes ------------------------------------------------------------------------------------------------

def wear(n):
    """How far gone the tubes are at bar n: 0 when they strike, 1 by the last verse."""
    return max(0.0, min(1.0, (n - 8) / 64))


def tube(x, color, bend=0.0, k=0, reach=318):
    """One tube, floor to ceiling, kinked out of true by `bend` (0-1)."""
    if bend < 0.12:
        return motion.segs([((x, -reach), (x, reach))], color)
    s = -1 if x > 0 else 1            # kinks go inwards, so nothing leaves the wall
    pts = [[x, -reach], [x + s * 52 * bend, (-150, -60, -210)[k % 3]], [x + s * 6, (30, 120, -40)[k % 3]], [x + s * 40 * bend, (170, 230, 110)[k % 3]], [x, reach]]
    return icons.render([(0, pts)], (color,), 100)


def flank(n, colors, room, k=0):
    """The pair of tubes either side of a picture (and an inner pair when there are points for it)."""
    out = []
    for x, c in ((-318, colors[0]), (318, colors[0]), (-280, colors[-1]), (280, colors[-1])):
        one = tube(x, c, wear(n), k + (x > 0))
        if len(out) + len(one) > room:
            one = motion.segs([((x, -318), (x, 318))], c)
        if len(out) + len(one) > room:
            break
        out += one
    return out


def bank(colors, xs=(-240, -80, 80, 240), bend=0.0, reach=318):
    """A bank of tubes across the wall."""
    return [p for i, x in enumerate(xs) for p in tube(x, colors[i % len(colors)], bend, i, reach)]


def underpass(lit, near=0.0, colors=WR, k=0, eyes=True):
    """The underpass in perspective: walls running to a far mouth, `lit` tubes on the ceiling, the figure `near` (0-1)."""
    mouth = _line(-74, -52, -74, 58, 74, 58, 74, -52, -74, -52)
    walls = [_line(sx * 74, y0, sx * 326, y1) for sx in (-1, 1) for y0, y1 in ((58, 268), (-52, -268))]
    parts = [(0, mouth)] + [(0, w) for w in walls]
    for i in range(lit):
        a, b = (0.12, 0.42) if i // 2 == 0 else (0.56, 1.0)
        s = -1 if i % 2 else 1
        at = lambda t: [s * (30 + 130 * t), 58 + 210 * t]
        parts.append((1, [at(a), at(b)]))
    size = 44 + 190 * near
    return icons.render(parts, colors, 100) + P("figure", k, W, size, y=-52 + size - 200 * near)


def failing(a=WHITE, b=RED, k=0):
    """Tubes failing a pair at a time, never all: the row, its ends, the row tipped, the middle one. Colour holds a beat."""
    row = ((motion.BARS, 0), (motion.SIDES, 0), (motion.BARS, 150), (motion.VLINE, 0), (motion.BARS, 0), (motion.SIDES, 150), (motion.RAILS, 0), (motion.BARS, 170))
    return [spec(p, color=(a, a, b, a)[(i // 2 + k) % 4], wave=w, hmove=(208, 0)[k % 2], vmove=(0, 205)[k % 2], rotate=(64, 64, 58, 64)[(i + k) % 4])
            for i, (p, w) in enumerate(row[k % 4:] + row[:k % 4])]


def surge(a=WHITE, b=RED):
    """The current rising: one tube, two, a row, the row in red and buckling, and never a dark step."""
    return [spec(motion.VLINE, color=a, hmove=150), spec(motion.SIDES, color=a, hmove=170), spec(motion.BARS, color=a, hmove=190, wave=140),
            spec(motion.BARS, color=b, hmove=210, wave=180)]


def paced_steps(specs, beats):
    """As many of the steps as fit in `beats` with none under FASTEST, dark steps taken out first."""
    specs = [s for s in specs if s is not motion.OFF]
    while len(specs) > 1 and min(sc.seconds for sc in G.fit(specs, beats)) < FASTEST - 1e-9:
        specs = specs[:-1]
    return specs


def haze_drops():
    """Which drops also get a haze sweep: about one in three, by the song's own seed."""
    rng = random.Random("esdeekid-4-raws")
    return tuple(n for n in DROPS if rng.random() < 1 / 3)


HAZE_DROPS = haze_drops()
SPIN = ({8: 172, 11: 60}, {11: 165}, {8: 180, 11: 40}, {11: 150, 8: 156}, {11: 195}, {8: 164, 11: 110})


# --- the score --------------------------------------------------------------------------------------------------------

class Score(motion.Score):
    def __init__(self, rows):
        super().__init__(G, bar, BLACKOUT)
        self.rows, self.missed, self.turn = rows, [], 0

    def spare(self, n):
        return self.room(bar(n) - 0.05)

    def pic(self, n, beat, name, k=0, colors=WR, line=None, move=None, size=250, tubes=True, **how):
        """One picture, whole on bar n + beat, the tubes either side of it as far as the wire allows."""
        at = n + beat / 4
        points = P(name, k, colors, size, **how)
        room = self.spare(at)
        if len(points) > room * 1.15:
            self.missed.append((n, beat, name, len(points), room))
            return None
        points = motion.hard_fit(points, room)
        if tubes:
            points += flank(n, colors[::-1] if self.turn % 2 else colors, room - len(points), self.turn)      # last, so the picture is whole first
        self.turn += 1
        return self.put(at, f"{name} / {k}", points, move or SPIN[self.turn % len(SPIN)], line)

    def put(self, at, label, points, move, line=None, text=None, look=None):
        """Any frame of ours on bar `at` (a fraction is beats), noted in `missed` if it cannot be sent in time."""
        if len(points) > self.spare(at):
            self.missed.append((at, label, len(points), self.spare(at)))
            return None
        lines = () if line is None else line if isinstance(line, tuple) else (line,)
        return self._add(show.frame(bar(at), label, points, move), text=text, lines=lines, look=look or label)

    def word(self, n, beat, line, name, k, scheme, colors=WR):
        """The line's chosen word under a small picture of it, or the picture alone and large without a page."""
        said = token(self.rows, line)
        if not said:
            return self.pic(n, beat, name, k, colors, line, move={11: 130})
        at = n + beat / 4
        art = P(name, k, colors, 118, y=185)
        word = motion.lettering(said, "Futural", scheme, 150, y=-95, budget=min(118, self.spare(at) - len(art) - 4), width=300)
        points = art + word
        points += flank(n, colors, min(4, self.spare(at) - len(points)), k) if len(points) + 4 <= self.spare(at) else []
        return self.put(at, f"{name} / {k} over the line's word", points, {11: 55}, line, said)

    def list(self, n, beat, name, specs, beats, line=None, look=None):
        """Beams on the projector's own clock, stepped no faster than FASTEST."""
        lines = () if line is None else line if isinstance(line, tuple) else (line,)
        cue = self.beams(n, name, paced_steps(specs, beats), beats, beat)
        cue.lines, cue.look = lines, look or name

    def beam(self, n, beat, name, beats=2.0, colors=(WHITE, RED), k=0, line=None):
        self.list(n, beat, f"beam:{name}", motion.PATTERNS[name](*colors, k), beats, line)

    def look(self, n, beat, name, colors=WR, line=None, move=None, each=False):
        """A drawn look of the shared library (haze, logo), moving. each: every stroke in the next colour."""
        from .. import library
        step = library.get(name).steps(grid=G, beats=4, colors=colors)[0]
        at = n + beat / 4
        points = motion.hard_fit(step.points, self.spare(at))
        if each:
            starts = itertools.accumulate(p[2] == 0 for p in points)
            points = [[x, y, c and motion.C[colors[k % len(colors)]], f] for (x, y, c, f), k in zip(points, starts)]
        return self.put(at, name, points, move or {i: v for i, v in step.motion.items() if i != 5}, line, look=name)

    def builtin(self, n, color, beats=8):
        name = BUILTINS[n]
        _, group, picture = name.split(":")
        cue = self.beams(n, name, [spec(int(picture), group, color=color)], beats)
        cue.lines, cue.look = (), name

    def strike(self, n, colors, wheel, steps=6):
        """A drop: one held blackout, then tubes at full on the downbeat, from a list (a drawn frame would trace in early)."""
        self.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
        self.list(n, 0, f"the tubes strike / bar {n}", wheel, steps / 2)


# --- the song -------------------------------------------------------------------------------------------------------------

def _underpass(s):
    """Bars 0-7: haze only. One tube, then what its light can do in the smoke. White, and one red thing at bar 4."""
    s.put(0.25, "one tube, turning", motion.segs([((0, -320), (0, 320))], "white"), {8: 150, 9: 140}, look="one tube")
    s.look(1, 0, "haze:light_sheet_sweep", W)
    s.look(2, 0, "haze:scissor_planes", W)
    s.look(3, 0, "haze:searchlights", W)
    s.look(3, 2, "haze:beam_sweep", W)
    s.look(4, 0, "haze:ceiling_and_floor", WR, move={11: 110, 7: 150})
    s.look(4, 2, "haze:triangle_corridor", WR)
    s.look(5, 0, "haze:gateway", WR)
    s.look(5, 2, "haze:fan_swing", W)
    s.look(6, 0, "haze:ladder_climb", WR)
    s.list(6, 2.8, "the current rises", surge(), 2.8)


def _strike(s):
    """Bars 8-15: the drums, and nobody rapping. Four tubes; the figure far off, then nearer; a bat; the logo; the eyes."""
    s.strike(8, WR, [spec(motion.BARS, color=WHITE, hmove=205), spec(motion.BARS, color=WHITE, wave=170, hmove=205),
                     spec(motion.SIDES, color=RED, hmove=215), spec(motion.BARS, color=WHITE, rotate=226)], 5)
    s.put(8.7, "the underpass / the figure far off", underpass(4, 0.0), {8: 142, 11: 90})
    s.beam(9, 1.6, "fan_scan", 2.4)
    s.builtin(10, WHITE)
    s.beam(12, 0, "gate_rush", 2)
    s.beam(12, 2, "scissor", 2, (WHITE, WHITE))
    s.look(13, 1, "logo:knot_viewfinder", WR, move={8: 150, 11: 40})
    s.list(14, 0, "tubes failing", failing(), 3)
    s.put(14.8, "the underpass / nearer", underpass(3, 0.3, k=1), {8: 144, 11: 100})
    s.pic(15, 1.2, "hood", 0, WR, move={11: 90})
    s.pic(15, 3.1, "hood", 1, WR, 0, move={11: 150})


# The hook, a line at a time: (beat 3 of the line's bar, beat 1 of the next). Three passes; colours heat up.
HOOK = (
    ((("fingers", 3), ("car_front", 0)), (("carful", 0), ("car_front", 1)), (("carful", 1), ("exposure_coupe", 0))),
    ((("steering_wheel", 0), ("tower_blocks", 0)), (("steering_wheel", 1), ("road_interchange", 3)), None),
    ((("siren", 0), ("way_out", 4)), (None, ("runner", 0)), (("siren", 1), ("footsteps", 1))),
    ((("football", 0), ("tactics", 0)), (("stopwatch", 1), ("football", 2)), (("tactics", 1), ("winners_cup", 1))),
    (None, None, None),
    ((("mask", 0), ("mask", 1)), (("person", 0), ("stranger", 1)), (("mask", 1), ("hood", 3))),
    ((("scissors", 0), ("ecg", 1)), (None, ("scalpel", 1)), (("scissors", 1), ("scalpel", 0))),
    ((("globe", 0), ("ton_weight", 1)), (("spider_web", 0), ("weighed", 0)), (None, ("weighed", 1))),
)


def _hook(s, g):
    """Eight lines. A line with no entry is played by the tubes; a rhyme with no first picture gets the room for its word."""
    first, base = HOOKS[g], (1, 24, 48)[g]
    warm = (WR, RW, RW)[g]
    words = {(1, 2): 26, (1, 6): 30, (2, 7): 55}
    for i, passes in enumerate(HOOK):
        n, line, now = first + i, base + i, passes[g]
        if now is None:
            pattern = {4: failing(k=g), 1: motion.cross_click(RED, RED, 1)}[i]
            s.list(n, 2.8, f"the tubes answer / pass {g + 1}", pattern, 3, line, look="tubes failing" if i == 4 else "beam:cross_click")
            continue
        a, b = now
        c = warm if i % 2 == 0 else warm[::-1]
        if a:
            s.pic(n, 2.0, *a, c, line)
        if (g, i) in words:
            s.word(n + 1, 0.0, words[g, i], *b, ("white", "red", "alarm")[g], c)
        else:
            s.pic(n + 1, 0.0, *b, c[::-1], line)


# Verse one's first seven lines, which come round twice: (0.7 beats into the bar, 2.7 beats in), each time
SEVEN = (
    ((None, ("greek_helmet", 1)), (None, ("horned_throne", 1))),
    ((("boards", 0), ("boards", 1)), (("boards", 1), ("padlock", 1))),
    ((("car_front", 2), ("door", 2)), (("race_car", 1), ("shock", 1))),
    ((("hood", 2), ("peak", 0)), (("eye", 0), ("peak", 1))),
    ((None, ("tally", 0)), (("signature", 3), ("tally", 1))),
    ((("sword", 0), ("sword", 1)), (("sword", 1), ("greek_helmet", 0))),
    ((("dizzy", 0), ("fingers", 3)), (("dizzy", 1), ("fingers", 3))),
)


def _seven(s, first, base, g):
    for i, passes in enumerate(SEVEN):
        n, (a, b) = first + i, passes[g]
        c = (WR, RW)[(i + g) % 2]
        # the page's line 9 fills two bars; each line after it rhymes a bar later
        line = base + max(0, i - 1)
        if a:
            s.pic(n, 0.7, *a, c, line)
        if (g, i) == (0, 4):
            s.word(n, 2.7, 12, *b, "white", c)
        else:
            s.pic(n, 2.7, *b, c[::-1], line)


def _verse1(s):
    """Bars 24-39. After the seven: two tubes and the title, then a car, a crowd that wants his face, a jacket off the
    globe, the logo where the line is not for the wall, two sizes of trouble, a burst."""
    _seven(s, 24, 9, 0)
    s.put(31.175, "one tube warms up", bank(W, (-240,), 0.3) + bank(R, (240,), 0.6), {11: 170}, 15)
    s.put(31.69, "the title between two tubes", motion.lettering(TITLE.upper(), "Futural", "white", 150, budget=s.spare(31.69) - 4, width=280)
          + motion.segs([((x, -318), (x, 318)) for x in (-316, 316)], "red"), {11: 60}, 15, TITLE.upper())
    s.pic(32, 0.9, "exposure_coupe", 0, WR, 16, {9: 140, 11: 60})
    s.pic(32, 2.7, "eye", 0, RW, 17, {11: 170})
    s.pic(33, 0.7, "crowd", 0, WR, 18, {11: 140})
    s.beam(33, 3.4, "weave", 4, line=18)
    s.pic(34, 2.7, "crowd", 1, RW, 19, {11: 170})
    s.put(35.175, "three masks alike", [p for x, y in ((-215, 130), (0, -20), (215, 130)) for p in P("slit", 0, W, 100, x=x, y=y)], {11: 175}, 19)
    s.pic(35, 2.7, "hood", 3, RW, 19, {8: 160, 11: 70})
    s.pic(36, 0.7, "jacket", 1, WR, 20, {8: 172})
    s.pic(36, 2.7, "globe", 0, RW, 20, {8: 176})
    s.look(37, 2.0, "logo:knot_diamond", WR, 21, {11: 120})
    s.pic(38, 0.7, "person", 0, WR, 22, {8: 178}, size=120, y=-120)
    s.put(38.675, "a small one and a big one", P("person", 1, W, 110, x=-150, y=-130) + P("person", 2, R, 270, x=90), {8: 158, 11: 80}, 22)
    s.pic(39, 0.7, "shock", 1, RW, 23, {8: 170, 11: 110})
    s.beam(39, 3.4, "pinwheel", 4, line=23)


def _verse2(s):
    """Bars 48-57. Towers and an alley; empty pockets, then it all comes back; the logo over the line that is not for the
    wall; a stray and a rat; school, then running; a pound in the air; a fish in a mask. Then no drums: a book, and his eyes."""
    s.pic(48, 2.7, "hood", 2, RW, 32, {11: 150})
    s.word(49, 2.7, 33, "tower_blocks", 0, "white", RW)
    s.pic(50, 0.7, "turned_pockets", 1, WR, 34, {11: 160})
    s.pic(50, 2.7, "boomerang", 2, RW, 34, {8: 186})
    s.look(51, 1.6, "logo:knot_hexagon", WR, 35, {11: 110})
    s.pic(52, 0.7, "dog", 1, WR, 36, {11: 170})
    s.pic(52, 2.7, "rat", 0, RW, 36, {11: 185})
    s.pic(53, 0.7, "mortarboard", 1, WR, 37, {8: 176})
    s.pic(53, 2.7, "runner", 1, RW, 37, {8: 174, 11: 90})
    s.pic(54, 0.7, "quid", 1, WR, 38, {7: 190})
    s.pic(54, 2.7, "cash", 1, RW, 38, {11: 180})
    s.pic(55, 0.7, "whiskers", 0, WR, 39, {11: 180})
    s.pic(55, 2.7, "whiskers", 1, RW, 39, {8: 178, 11: 70})
    s.pic(56, 0.5, "open_book", 1, W, 40, {11: 90}, tubes=False)
    s.pic(56, 2.2, "slit", 1, R, 40, {11: 60}, tubes=False)
    s.pic(57, 0.25, "steering_wheel", 1, W, 41, {6: 200}, tubes=False)


def _overload(s):
    """Bars 58-63. White light overloads into its spectrum: the only rainbow (58-61). Then guitar and gem, and a puppet on strings."""
    hot = lambda p, g="lines", **ch: spec(p, g, color=OWN, flow=205, **ch)
    s.strike(58, SPECTRUM, [hot(motion.STAR12, rotate=232, zoom=205), hot(motion.BARS, wave=190, hmove=225), hot(motion.STAR8, rotate=240, zoom=215)], 4)
    s.put(58.7, "the overload / eighteen tubes in every colour", motion.radial(36, SPECTRUM), {6: 218}, 42)
    s.look(59, 1.4, "haze:fan_swing", SPECTRUM, 43, {8: 192}, each=True)      # the seed's pick for a haze sweep (HAZE_DROPS)
    s.put(59.94, "a pound in every colour", P("quid", 0, SPECTRUM, 255, each=True) + motion.radial(8, SPECTRUM, inner=275, outer=325), {11: 185}, 43)
    s.list(60, 2.6, "beam:tunnel", motion.rainbow(motion.tunnel, 1), 2, 44)
    s.look(61, 1.6, "logo:knot_rainbow", SPECTRUM, 45, {8: 150, 11: 90})
    s.pic(62, 0.2, "flame", 3, RW, 45, {11: 200})
    s.pic(62, 2.5, "spanish_guitar", 1, WR, 46, {8: 178, 11: 60})
    s.pic(63, 0.7, "gem", 1, WR, 46, {8: 184})
    s.pic(63, 2.7, "marionette", 1, RW, 47, {11: 170})


def _verse3(s):
    """Bars 72-79: the seven again, hotter. The last line is the voice alone: one lamp over him, then he says it in the dark."""
    _seven(s, 72, 56, 1)
    s.put(79.06, "one lamp / the figure facing", motion.segs([((-60, 300), (60, 300))], "red") + P("figure", 0, W, 230, y=-50), {11: 90}, 62)


def _title(s):
    """Bars 80-87: the bare loop. The title and its four tubes, the tunnel in red, the artist, the logo, the last tube."""
    s.strike(80, RW, [spec(motion.BARS, color=RED, hmove=225, wave=150), spec(motion.STAR8, color=WHITE, rotate=226, zoom=200),
                      spec(motion.BARS, color=WHITE, hmove=232, wave=190), spec(motion.X, color=RED, rotate=236, zoom=205)], 8)
    s.put(81, "the title, four tubes round it", motion.lettering(TITLE.upper(), "Futural", "white", 170, budget=60, width=300)
          + motion.segs([((-318, y), (318, y)) for y in (-260, -200, 200, 260)], "red"), {11: 140}, text=TITLE.upper())
    s.builtin(82, RED)
    s.put(84, "credit", motion.lettering(ARTIST.upper(), "Futural", "white", 150, budget=84, width=290)
          + motion.segs([((-318, y), (318, y)) for y in (-180, 180)], "red"), {11: 50}, text=ARTIST.upper())
    s.look(86, 0, "logo:knot_echo", WR, move={11: 120})
    s.put(86.95, "the last tube / the figure walking away", motion.segs([((-60, 300), (60, 300))], "white") + P("figure", 1, RW, 220, y=-60), {8: 145})
    s.dark(bar(87, 3.4), "end")


SCORE = (_underpass, _strike, lambda s: _hook(s, 0), _verse1, lambda s: _hook(s, 1), _verse2, _overload, lambda s: _hook(s, 2), _verse3, _title)


def score(lyrics=None):
    from .. import library  # noqa: F401  (loads every song's registered icons; it also imports this module)
    s = Score(slots(lyrics)[0])
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics=None):
    s = score(lyrics)
    if s.missed:
        raise show.ShowError("no time to send: " + "; ".join(map(str, s.missed)))
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    for cue in cues():
        print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack or 0:+.2f}  {cue.label}")
