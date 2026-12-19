"""Long Goodbye by MPH and Nathan Nicholson: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/long-goodbye.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/long-goodbye-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 135.0 BPM, the first downbeat at 0.912 s, so bar n starts at 0.912 + 1.7778 n seconds and the song is
exactly 120 bars (it ends at 214.2 s). Measured on the track: the kick drum, folded on the beat across both drops
(bars 40-71 and 88-119), rises on the same phase in both to within a millisecond at 135.00 BPM (134.98 or 135.02
drift by 15 ms over the song), its attack half-way up 16 ms before the playlist analysis's grid (0.928 s), which
is moved back by that much. The bass comes in exactly on the bar lines of bars 40 and 88, out of a bar of
nothing but hats and the voice, and stops dead on bar 72.

THE SECTIONS (whole bars; the song is UK garage: a sung song in two halves, each a verse, a long held goodbye, a
pre-drop chant on its last word, then the drop):

    bars  0-15   the verse, over piano and plucks: a line every two bars, each from beat 1.8 of an odd bar
    bars 16-31   the held goodbye: a pad and the line held for four bars, twice; then the chant on its last
                 word (bars 26-31), and the bass drops out for bars 30-31
    bars 32-39   the build: hats and a rising filter; the last word sung again at 36 and into the drop at 39
    bars 40-71   DROP 1: the second verse chopped over the beat (a line at beat 3.3 of bars 44, 46, 52, 54...)
    bars 72-87   the breakdown: the held goodbye again (the same chords as bars 16-31), the chant, the run-up
    bars 88-119  DROP 2, the last; the voice comes back once, at bar 103, on the line the whole song is called
    (bars 104-111 are the PEAK the show saves its rainbow for), then four bars to the end, still loud

WHAT THE SHOW SCORES: a night running out. The lead object is a BATTERY: the verse sings of leaving at the top
while the energy drains away, so the battery is the song's story from start to end. It is introduced full in the verse,
drains through the held goodbye and the chant (a cell lost each time the last word is hammered), is empty and
blinking red into each drop, and every drop lands on it FULL in a star of beams (the motif, escalating: green and
white at bar 40; gold at bar 56; charging with its bolt, cyan, white and gold at bar 88; every colour at the peak,
bar 104, on the line the song is named for). At the end it runs down one last time, the sun has set, a hand waves,
and the credits roll. Around it, the verse's own pictures, whole on their words: an hourglass for waiting, an
instant photo for the moments kept, a waving hand for every farewell, a rocket for leaving at the top, a clock
counting down, the sun going down over the water, and a heart that cracks as things go bad.

THE RETURNING LINE: the title is sung again and again; its last word goes up a different way every time
(`the_goodbye`, eight treatments, each used once): beside a waving hand; under the setting sun; stretched long;
under birds flying off (green, in drop 1); under an empty battery (gold); seen double and fading, and under the
first stars (the breakdown, violet); and in every colour, rays bursting round it, at the peak. The chant's hammered last word gets `the_bad`: stamped,
doubled, cracked.

COLOUR PLAN (no frame or list has more than three colours before PEAK, a test holds it): the verse blue and
white (night); the held goodbye violet and white; the build white with red creeping in; drop 1 green and white
(full power), then gold from bar 56; the breakdown violet, red at the chant; drop 2 cyan, white and gold; the
rainbow only from bar 104 to 111; the end gold and white.

THE CREDITS: MPH, then NATHAN NICHOLSON, then the title, each up for two bars over the last eight, after the
battery has run down and the hand has waved: the end answers the opening hourglass.

Where the words go was measured on the song, as well as a mix this dense allows: the verse's line onsets from
the harmonic voice band and pitch tracking (to about a quarter of a beat), the held lines and the chant from the
same with the breakdown compared against bars 16-31 (it repeats their chords), and the chopped second verse in
drop 1 from what the voice band of drop 1 has over drop 2 (which has no voice): good to about half a beat. The
page's lines are dealt out in order (it has no section headers). `ONSETS` holds every one;
`.venv/bin/python -m shows.tracks.long_goodbye --slots --no-words` prints where each line lands without printing it.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Long Goodbye"
ARTIST = "MPH, Nathan Nicholson"
CREDITS = ("MPH", "NATHAN NICHOLSON")
AUDIO = "music/long-goodbye.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "long-goodbye-lyrics.txt"
DURATION = 214.2

BPM = 135.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.912                     # the first downbeat (the playlist analysis said 0.928: the kick's attack is 16 ms earlier)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (1, "verse"), (16, "the held goodbye"), (26, "the chant"), (32, "build"), (40, "DROP 1"),
    (56, "drop 1: gold"), (72, "breakdown"), (82, "the chant again"), (88, "DROP 2"), (104, "PEAK"),
    (112, "the battery runs down"), (114, "credits")]
DROPS = (40, 56, 88, 104)                    # bars whose downbeat lands out of the dark
PEAK = 104                                   # the rainbow waits for this bar
BLACKOUT = 0.72
SHORT_BLACKOUT = 0.36
WORD = "GOODBYE"                             # the title's last word: our own, for when there is no lyrics page
OWN_WORDS = (WORD, "LONG GOODBYE", "2027")   # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR
BLOCKED: set[str] = set()                    # md5[:8] of lowered words that never go on the wall (none in this song)

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
ONSETS = {
    "verse": [(1, 1.78, 7), (3, 1.99, 7), (5, 1.69, 7), (7, 1.79, 7), (9, 1.79, 7), (11, 1.79, 7), (13, 1.93, 7), (15, 2.03, 8)],
    "held": [(26, 0.0, 6), (28, 0.0, 5), (29, 1.25, 9)],
    "build": [(36, 2.82, 5), (39, 1.56, 2.3)],
    "drop": [(44, 3.32, 6), (46, 3.31, 8), (52, 3.29, 6), (54, 3.34, 8), (61, 3.29, 6), (63, 1.79, 8)],
    "breakdown": [(71, 3.39, 12), (79, 3.0, 9), (82, 0.0, 6), (84, 0.0, 5), (85, 3.0, 6), (87, 1.6, 2.3)],
    "last": [(103, 2.18, 9.5)],
}
CONTINUE = {"verse 1": 3.29, "verse 2": 3.29, "verse 5": 3.29}   # a second phrase inside the line (beats into its first bar)


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line, in the order of the lyrics page (which has no section headers: its lines are dealt out in
    order). Roles are the show's names for them: 'verse 3' is the fourth line of the first verse."""
    part = ("song", 0)
    return [Slot(n + beat / 4, beats, "line", part, role=f"{key} {i}")
            for key, lines in ONSETS.items() for i, (n, beat, beats) in enumerate(lines)]


def lyrics_source() -> str:
    """The pasted lyrics page at music/long-goodbye-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':12} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in table:
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:12} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# Pasted pages carry look-alike letters from other alphabets (a Cyrillic e inside a Latin word): read them as Latin
HOMOGLYPHS = str.maketrans("аеорсухіјкмтнвАЕОРСУХІЈКМТНВ", "aeopcyxijkmthbAEOPCYXIJKMTHB")


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", (word or "").translate(HOMOGLYPHS))
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w.translate(HOMOGLYPHS))]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


def hammered(text: str | None) -> str | None:
    """The word a line repeats most (the chant's hammered word), else its last word; clean, or None."""
    words = [w for w in (clean(w) for w in (text or "").split()) if w]
    if not words:
        return None
    best = max(words, key=lambda w: (words.count(w), words[::-1].index(w) == 0))
    return best if words.count(best) > 1 else key_word(text)


def long_word(text: str | None) -> str | None:
    """The longest word of a line (the one most likely to carry it), clean, or None."""
    words = sorted((re.sub(r"[^A-Za-z0-9]", "", w.translate(HOMOGLYPHS)) for w in (text or "").split()), key=len, reverse=True)
    return clean(words[0]) if words and len(words[0]) >= 4 else None


# --- pictures of this song's own, for every show (shows/icons.py form; registered in the shared kit) --------------

_arc, _all = icons.arc, icons.arrange


def _rect(x0: float, y0: float, x1: float, y1: float) -> list:
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]


def battery(k: int = 0) -> list:
    """A battery lying on its side: 0 full (four cells), 1 three, 2 two, 3 one (low), 4 empty, 5 charging (a bolt
    inside the empty case)."""
    out = [(0, _rect(-92, -46, 78, 46)), (0, [[78, -18], [96, -18], [96, 18], [78, 18]])]
    cells = (4, 3, 2, 1, 0, 0)[k % 6]
    for i in range(cells):
        x = -78 + 38 * i
        out.append((1, [[x, -32], [x, 32], [x + 26, 32], [x + 26, -32], [x, -32]]))
    if k % 6 == 5:
        out.append((1, [[12, 38], [-22, -2], [6, -2], [-10, -38], [26, 6], [-2, 6], [12, 38]]))
    return out


def hourglass(k: int = 0) -> list:
    """An hourglass: 0 the sand all in the top, 1 running (a stream, a pile growing), 2 nearly all through,
    3 run out: all of it at the bottom."""
    glass = [[-62, 92], [62, 92], [8, 6], [8, -6], [62, -92], [-62, -92], [-8, -6], [-8, 6], [-62, 92]]
    caps = [(0, [[-80, 100], [80, 100]]), (0, [[-80, -100], [80, -100]])]
    top = (0.9, 0.55, 0.2, 0.0)[k % 4]
    out = [(0, glass)] + caps
    if top:
        h = 82 * top
        w = 8 + 54 * top
        out.append((1, [[-w, 8 + h], [w, 8 + h], [0, 10], [-w, 8 + h]]))
    if k % 4 in (1, 2):
        out.append((1, [[0, 6], [0, -84 + 60 * (k % 4) / 2]]))
    pile = (0.0, 0.4, 0.75, 1.0)[k % 4]
    if pile:
        out.append((1, [[-56 * pile - 4, -88], [0, -88 + 70 * pile], [56 * pile + 4, -88]]))
    return out


def wall_clock(k: int = 0) -> list:
    """A clock face with four quarter marks; the minute hand a quarter further round each step, the hour hand
    creeping: time running out (step 3 is a minute to twelve)."""
    face = _arc(0, 0, 96, 96, 90, 450, 16)
    marks = [(1, [[0, 96], [0, 76]]), (1, [[96, 0], [78, 0]]), (1, [[0, -96], [0, -78]]), (1, [[-96, 0], [-78, 0]])]
    minute = math.radians(90 - (180, 270, 0, 354)[k % 4])
    hour = math.radians(90 - (330, 337, 345, 359)[k % 4])
    hands = [[70 * math.cos(minute), 70 * math.sin(minute)], [0, 0], [44 * math.cos(hour), 44 * math.sin(hour)]]
    return [(0, face)] + marks + [(1, hands)]


def polaroid(k: int = 0) -> list:
    """An instant photo, a moment kept: 0 blank (still developing), 1 developed (a sun over two hills), 2 three
    of them fanned out, 3 one falling away, turned."""
    def one(developed: bool) -> list:
        out = [(0, _rect(-78, -96, 78, 96)), (0, _rect(-64, -40, 64, 82))]
        if developed:
            out += [(1, [[-64, -24], [-28, 22], [4, -8], [30, 30], [64, -10]]), (1, _arc(-20, 56, 14, 14, 0, 360, 6))]
        return out
    if k % 4 == 0:
        return one(False)
    if k % 4 == 1:
        return one(True)
    if k % 4 == 2:
        return (_all(one(False), scale=0.5, dx=-46, dy=-4, turn=16) + _all(one(True), scale=0.52, dx=46, dy=-4, turn=-14)
                + _all(one(True), scale=0.56, dy=10))
    return _all(one(True), scale=0.66, dx=12, dy=-12, turn=-38)


def _star4(cx: float, cy: float, r: float) -> list:
    """A four-pointed twinkle, one stroke."""
    return [[cx + (r if i % 2 == 0 else r * 0.28) * math.cos(math.radians(90 * i / 2)),
             cy + (r if i % 2 == 0 else r * 0.28) * math.sin(math.radians(90 * i / 2))] for i in range(9)]


def sunset(k: int = 0) -> list:
    """The sun going down over a horizon: 0 above it with its rays, 1 halfway down, 2 a sliver, 3 gone (two
    stars come out)."""
    horizon = [(1, [[-100, -30], [100, -30]])]
    sink = (30, -30, -60, -90)[k % 4]
    r = 40
    out = list(horizon)
    if k % 4 < 3:
        a0 = -90 if sink - r >= -30 else math.degrees(math.asin(max(-1, min(1, (-30 - sink) / r))))
        out.append((0, _arc(0, sink, r, r, a0, 180 - a0, 10)))
        if k % 4 == 0:
            out += [(0, [[r * 1.3 * math.cos(math.radians(a)), sink + r * 1.3 * math.sin(math.radians(a))],
                         [r * 1.6 * math.cos(math.radians(a)), sink + r * 1.6 * math.sin(math.radians(a))]]) for a in (30, 90, 150)]
    else:
        out += [(0, _star4(-50, 46, 20)), (0, _star4(46, 70, 14))]
    out.append((1, [[-70, -56], [70, -56]]))           # the sun's reflection on the water
    return out


PICTURES = {
    "battery": icons.Icon(battery, 6, {11: 40, 5: 110}, "full, three cells, two, one (low), empty, then charging with a bolt"),
    "hourglass": icons.Icon(hourglass, 4, {8: 150}, "the sand runs from the top to the bottom until it has run out; turns like a coin"),
    "wall_clock": icons.Icon(wall_clock, 4, {11: 60, 5: 110}, "the minute hand jumps a quarter round each step, to a minute to twelve"),
    "polaroid": icons.Icon(polaroid, 4, {11: 60, 5: 110}, "an instant photo develops, then three fan out, then one falls away"),
    "sunset": icons.Icon(sunset, 4, {11: 90, 5: 110}, "the sun sinks below the horizon a step at a time, then two stars come out"),
}
icons.add(PICTURES, {"battery": (3, {"time", "party", "story"}), "hourglass": (2, {"time", "story"}),
                     "wall_clock": (3, {"time", "count", "party"}), "polaroid": (2, {"love", "story"}),
                     "sunset": (2, {"calm", "story", "place"})})


SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (any icon of the shared kit, this song's included)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(text: str, room: int, colors=("purple", "blue"), gap: float = 22, height: float = 170) -> list[list[int]]:
    """A word seen double: a sharp copy and a rougher ghost of it in another colour, out of register."""
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=285 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 0.6, back=motion.hard_fit(front, room - len(front)))


def knot(budget: int = 60, size: int = 300, y: int = 40):
    """The A-Knot, white and upright (the brand's rule)."""
    return brand.knot("white", size=size, y=y, budget=budget)


def gold_end(specs: list[tuple]) -> list[tuple]:
    """Close a phrase: the last step of the bar is a gold starburst."""
    return specs[:-1] + [spec(motion.STAR12, color=GOLD, size=0)]


def the_goodbye(k: int, room: int, said: str | None) -> tuple[list[list[int]], dict, str, tuple]:
    """The line the song is named for, a different way each time it comes round: (points, motion, how, pictures).
    said: its last word from the page (None: no page, so a picture alone)."""
    k %= 8
    if not said:
        alone = ((P("hand", 1, ("white", "cyan"), 250), {11: 200}, "a hand waving", ("hand",)),
                 (P("sunset", 1, ("purple", "white"), 280), {11: 90}, "the sun half down", ("sunset",)),
                 (P("hand", 2, ("cyan", "white"), 260), {11: 220}, "a hand waving the other way", ("hand",)),
                 (P("birds", 1, ("purple", "white"), 270), {11: 60}, "birds flying off", ("birds",)),
                 (P("battery", 4, ("red", "white"), 260), {11: 120}, "an empty battery, blinking", ("battery",)),
                 (P("sun", 1, SIX, 260, each=True), {6: 200}, "a sun in every colour, spinning", ("sun",)),
                 (P("birds", 0, ("green", "white"), 270), {11: 60}, "birds flying off, green", ("birds",)),
                 (P("sunset", 3, ("white", "purple"), 290), {11: 80}, "the sun gone, two stars out", ("sunset",)))[k]
        return alone
    if k == 0:
        hand = P("hand", 1, ("cyan", "white"), 110, x=-262)
        return hand + word(said, "aqua", max(40, min(88, room) - len(hand)), 150, 290, x=80), {11: 150}, "beside a waving hand", ("hand",)
    if k == 1:
        sun = P("sunset", 1, ("purple", "white"), 110, y=165)
        return sun + word(said, "dusk", max(40, min(92, room) - len(sun)), 140, 320, y=-110), {11: 80}, "under the setting sun", ("sunset",)
    if k == 2:
        return word(said, "ice", min(96, room), 110, 335), {11: 150}, "stretched long, swimming", ()
    if k == 3:
        return seen_double(said, min(128, room), ("purple", "blue")), {11: 60}, "seen double, violet and blue, fading", ("double vision",)
    if k == 4:
        cell = P("battery", 4, ("red", "white"), 85, y=190)
        return cell + word(said, "fire", max(40, min(92, room) - len(cell)), 150, 320, y=-90), {11: 100}, "under an empty battery", ("battery",)
    if k == 6:
        birds = P("birds", 1, ("white", "green"), 110, y=180)
        return birds + word(said, "lime", max(40, min(92, room) - len(birds)), 150, 320, y=-90), {11: 90}, "under birds flying off", ("birds",)
    if k == 7:
        stars = P("sunset", 3, ("white", "purple"), 120, y=150)
        return stars + word(said, "royal", max(40, min(92, room) - len(stars)), 150, 320, y=-100), {11: 70}, "under the first stars", ("sunset",)
    rays = motion.rays_round(8, "yellow", 262, motion.E, 0.85)
    letters = motion.lettering(said, "Roman Duplex", "rainbow", 180, budget=max(40, min(110, room) - len(rays)), width=320)
    return letters + rays, {11: 110}, "a colour a letter, rays bursting round it", ("rays",)


def the_bad(k: int, room: int, said: str | None) -> tuple[list[list[int]], dict, str, tuple]:
    """The word the chant hammers, a different way each time: (points, motion, how, pictures)."""
    k %= 4
    if not said:
        return ((P("heart", 2, ("red", "white"), 240), {11: 160}, "a heart cracking", ("cracked heart",)),
                (P("heart", 3, ("red", "white"), 250), {11: 190}, "the heart falls in two", ("broken heart",)),
                (P("shock", 1, ("red", "yellow"), 260), {5: 30}, "a comic-book burst", ("shock",)),
                (P("skull", 1, ("white", "red"), 240), {11: 60}, "a skull, its jaw dropping", ("skull",)))[k]
    if k == 0:
        return word(said, "fire", min(70, room), 230, 300), {11: 200}, "stamped big in red, shaking", ()
    if k == 1:
        return seen_double(said, min(110, room), ("red", "white"), 30, 210), {11: 120}, "seen double, red and white", ("double vision",)
    if k == 2:
        crack = P("heart", 2, ("red", "white"), 95, y=190)
        return crack + word(said, "fire", max(30, min(80, room) - len(crack)), 170, 280, y=-90), {11: 170}, "under a cracked heart", ("cracked heart",)
    burst = P("shock", 1, ("red", "yellow"), 120, x=-210)
    return burst + word(said, "alarm", max(30, min(80, room) - len(burst)), 190, 250, x=90), {11: 200}, "beside a comic-book burst", ("shock",)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 12                       # points held back from every picture: a tenth of a second of slack on its send


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing is timed by blanked waits inside a frame. A frame is thinned to the room the wire has
    since the cue before; one with no room at all, and beams or a riser with no time to send, are left out and
    noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.bads = 0

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        return key_word(self.said(role), n)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = self.room(at) - SLACK
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = motion.hard_fit(points, room) if text else art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not."""
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        """The look on a downbeat the music drops into: a blackout cue and then the frame where there is time for
        both, else one frame that is dark first (a dark lead before a single shape is fine on the projector)."""
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        if last is None or at - cue.seconds - blackout - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(at - cue.seconds - blackout, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:
            cue = self.slam(n, label, points, motion_)
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def goodbye(self, n: float, beat: float, label: str, role: str | None, k: int, own: bool = True) -> show.Cue | None:
        """The returning line's last word, treatment k of `the_goodbye` (each used once). own=False: the word of
        that line brought back later, so the frame is not the line's own (it carries no role)."""
        said = self.key(role) if role else None
        points, motion_, how, names = the_goodbye(k, self.room(bar(n, beat)) - SLACK, said)
        what = f"{label}: its last word, {how}" if said else f"{label}: {how}"
        return self.pic(n, beat, what, points, motion_, role=role if own else None, names=names, text=said)

    def bad(self, n: float, beat: float, label: str, role: str) -> show.Cue | None:
        """The chant's hammered word (the one its line repeats), the next way round (see `the_bad`)."""
        k, self.bads = self.bads, self.bads + 1
        said = hammered(self.said(role))
        points, motion_, how, names = the_bad(k, self.room(bar(n, beat)) - SLACK, said)
        what = f"{label}: its hammered word, {how}" if said else f"{label}: {how}"
        return self.pic(n, beat, what, points, motion_, role=role, names=names, text=said)

    def motif(self, n: int, label: str, step: int, colors: tuple, rays: tuple, count: int, spin: int, each: bool = False,
              blackout: float = BLACKOUT, **tags) -> show.Cue:
        """THE MOTIF: the battery whole in a star of beams, on a drop's downbeat out of the dark."""
        cell = P("battery", step, colors, 150, each=each)
        star = motion.radial(count, rays, 330, 215)
        return self.hit(n, label, star + cell, {6: spin}, blackout, names=("battery", "star"), **tags)

    def after(self, n: float, label: str, specs: list[tuple]) -> show.Cue | None:
        """The bar after a drawn look at bar n: its pattern lands on beat 3 (a Program list needs about three beats
        after a frame), its last beat first as a pickup, so its accents still fall on bar n + 1's beats."""
        return self.lit(n, label, motion.pickup(specs)[:16], 5, beat=3)

    def picture_bar(self, n: int, label: str, first, second, motion_, then: str, specs: list[tuple], names=()) -> None:
        """A bar of pictures inside a drop: one on the downbeat, the next on the half bar; then the beams come back
        on beat 1 of the next bar with the last three beats of their pattern."""
        a, _, b = label.partition(" / ")
        m1, m2 = motion_ if isinstance(motion_, tuple) else (motion_, motion_)
        self.pic(n, 0, a, first, m1, names=names[:1])
        self.pic(n, 2, a.split(": ")[0] + ": " + b, second, m2, names=names[-1:])
        self.lit(n + 1, then, specs[len(specs) // 4:], 3, beat=1)


def _line(s: Score, key: str, i: int) -> tuple[float, float, str]:
    """(bar, beat, role) of line i of a part of ONSETS."""
    n, beat, _ = ONSETS[key][i]
    return n, beat, f"{key} {i}"


# --- the song ---------------------------------------------------------------------------------------------------

def _verse(s: Score) -> None:
    """Bars 0-15: the verse, a line every two bars, blue and white. The waiting hourglass and a heart with a crack;
    an instant photo that develops; a waving hand and the first farewell; a rocket taking off, and the
    battery (the show's lead) full, then a cell gone; a clock counting down and the hourglass running slow; the
    hand again; the sun starting to go down. Beams between the lines: one white sheet, two, a fan."""
    m = motion
    bw, wb = ("blue", "white"), ("white", "cyan")
    s.lit(0, "Intro: ONE white sheet of light, turning and scanning", m.beam(WHITE, 0), 5.7)
    n, b, r = _line(s, "verse", 0)
    s.pic(n, b, "Verse, line 1: an hourglass, the sand all in the top, turning like a coin", P("hourglass", 0, wb, 240), {8: 150},
          role=r, names=("hourglass",))
    s.pic(n + 1, 0.5, "Verse, line 1: a heart with a crack down it", P("heart", 2, bw, 230), {11: 70}, role=r, names=("cracked heart",))
    s.lit(n + 1, "Verse: two sheets, an X opening to a cross", m.twin(BLUE, WHITE, 0), 2.9, beat=3.1)
    n, b, r = _line(s, "verse", 1)
    s.pic(n, b, "Verse, line 2: an instant photo, still blank", P("polaroid", 0, wb, 240), {11: 60}, role=r, names=("polaroid",))
    s.pic(n + 1, 0.3, "Verse, line 2: the photo develops: a sun over two hills", P("polaroid", 1, wb, 250), {11: 60}, role=r,
          names=("polaroid",))
    said = long_word(s.said(r))
    if said:
        s.pic(n + 1, 2.6, "Verse, line 2: the photo, small, over the line's longest word (Futural, ice)",
              P("polaroid", 1, wb, 95, y=180) + word(said, "aqua", 66, 140, 300, y=-100), {11: 60}, role=r, names=("polaroid",), text=said)
    else:
        s.pic(n + 1, 2.6, "Verse, line 2: three photos fanned out", P("polaroid", 2, wb, 250), {11: 60}, role=r, names=("polaroid",))
    n, b, r = _line(s, "verse", 2)
    s.pic(n, b, "Verse, line 3: a hand, waving", P("hand", 1, wb, 240), {11: 200}, role=r, names=("hand",))
    s.pic(n, CONTINUE[r], "Verse, line 3: the hand waves the other way", P("hand", 2, bw, 230), {11: 220}, role=r, names=("hand",))
    s.goodbye(n + 1, 1.8, "Verse, line 3", r, 0)
    n, b, r = _line(s, "verse", 3)
    s.pic(n, b, "Verse, line 4: a rocket going up, tumbling", P("rocket", 1, ("white", "blue"), 230), {7: 160, 8: 230, 11: 60}, role=r,
          names=("rocket",))
    s.pic(n + 1, 0.3, "Verse, line 4: the battery, full", P("battery", 0, wb, 240), {11: 40}, role=r, names=("battery",))
    s.pic(n + 1, 2.3, "Verse, line 4: a cell goes out", P("battery", 1, bw, 245), {11: 60}, role=r, names=("battery",))
    n, b, r = _line(s, "verse", 4)
    s.pic(n, b, "Verse, line 5: a clock, a quarter to", P("wall_clock", 0, wb, 240), {11: 60}, role=r, names=("wall_clock",))
    s.pic(n + 1, 0.3, "Verse, line 5: the minute hand jumps on", P("wall_clock", 1, wb, 250), {11: 90}, role=r, names=("wall_clock",))
    s.pic(n + 1, 2.3, "Verse, line 5: the hourglass, running slow", P("hourglass", 1, bw, 250), {8: 140}, role=r, names=("hourglass",))
    n, b, r = _line(s, "verse", 5)
    s.pic(n, b, "Verse, line 6: the hand waves again", P("hand", 1, bw, 250), {11: 210}, role=r, names=("hand",))
    s.pic(n, CONTINUE[r], "Verse, line 6: and the other way", P("hand", 2, wb, 240), {11: 230}, role=r, names=("hand",))
    s.goodbye(n + 1, 1.8, "Verse, line 6", r, 1)
    n, b, r = _line(s, "verse", 6)
    s.pic(n, b, "Verse, line 7: the sun, low over the water", P("sunset", 0, ("yellow", "blue"), 260), {11: 90}, role=r, names=("sunset",))
    s.pic(n + 1, 0.4, "Verse, line 7: the sun touches the horizon", P("sunset", 1, ("yellow", "blue"), 270), {11: 90}, role=r, names=("sunset",))
    s.lit(n + 1, "Verse: a fan thrown side to side, blue", m.fan_scan(BLUE, CYAN, 0)[:8], 2.6, beat=3.1)
    n, b, r = _line(s, "verse", 7)
    s.goodbye(n, b, "Verse, line 8 (held four bars)", r, 2)


def _held(s: Score) -> None:
    """Bars 16-31: the line held for four bars over a violet pad, twice; then the chant hammers the last word and
    the bass drops out. The sun goes down, birds leave, photos fan out and fall away, the hourglass runs out, the
    heart cracks, the battery loses its cells."""
    m = motion
    vw, wv = ("purple", "white"), ("white", "purple")
    s.pic(16, 1.0, "Held: the sun half down, violet", P("sunset", 1, vw, 290), {11: 90}, names=("sunset",))
    s.lit(17, "Held: petals opening and closing, violet", m.bloom(VIOLET, WHITE, 0), 4)
    s.lit(18, "Held: a spiral turning, drawing itself in", m.spiral(VIOLET, 0), 4)
    s.pic(19, 0, "Held: a sliver of sun left", P("sunset", 2, vw, 300), {11: 110}, names=("sunset",))
    s.pic(19, 2.5, "Held: birds flying off", P("birds", 0, wv, 260), {11: 60}, names=("birds",))
    s.lit(20, "Held: curtains of beams scanning, violet", busy(m.curtain(VIOLET, WHITE, 0), "flip")[:12], 4, beat=1)
    s.lit(21, "Held: four beams clicking round, violet", m.cross_click(VIOLET, WHITE, 1), 4, beat=1)
    s.pic(22, 1.0, "Held: three photos fanned out", P("polaroid", 2, wv, 270), {11: 60}, names=("polaroid",))
    s.pic(23, 0, "Held: one photo falls away", P("polaroid", 3, vw, 260), {11: 120}, names=("polaroid",))
    s.goodbye(23, 3.04, "Held again", None, k=2)        # the held echo: not a page line, so the picture alone
    s.lit(24, "Held: a rotor blade on the sixteenths, violet", m.sweep(VIOLET, WHITE, 0), 4, beat=2.2)
    s.lit(25, "Held: the lattice chase, violet", m.lattice(VIOLET, WHITE, 1), 4, beat=2)
    n, b, r = _line(s, "held", 0)
    s.pic(n, b, "Chant, line 1: the hourglass nearly run through", P("hourglass", 2, wv, 250), {8: 160}, role=r, names=("hourglass",))
    s.pic(n, 2.5, "Chant, line 1: the heart cracks", P("heart", 2, ("red", "white"), 240), {11: 110}, role=r, names=("cracked heart",))
    s.lit(n + 1, "Chant: rings falling inwards, violet and red", m.tunnel(VIOLET, RED, 0)[:8], 2.9, beat=1.1)
    n, b, r = _line(s, "held", 1)
    s.pic(n, b, "Chant, line 2: the photos fanned out once more", P("polaroid", 2, vw, 260), {11: 60}, role=r, names=("polaroid",))
    s.pic(n, 2.5, "Chant, line 2: one falls away", P("polaroid", 3, wv, 250), {11: 140}, role=r, names=("polaroid",))
    n, b, r = _line(s, "held", 2)
    s.pic(n, b, "Chant, line 3: the battery down to two cells", P("battery", 2, ("red", "white"), 240), {11: 90}, role=r, names=("battery",))
    s.bad(n, 3.0, "Chant, line 3", r)
    s.pic(30, 1.0, "Chant, line 3: the battery down to one cell, red (the bass drops out)", P("battery", 3, ("red", "white"), 260), {11: 130}, role=r,
          names=("battery",))
    s.bad(30, 3.5, "Chant, line 3 again", r)
    s.pic(31, 2.0, "Chant: the hourglass has run out", P("hourglass", 3, ("white", "red"), 250), {8: 180}, names=("hourglass",))


def _build(s: Score) -> None:
    """Bars 32-39: the build. Beams by addition, white with red creeping in: one sheet, two, a fan, a lattice;
    the chant's word again at 36 over a blinking empty battery; a riser; and the word sung into the drop."""
    m = motion
    s.lit(32, "Build: one sheet, red creeping in", m.beam(WHITE, 1), 4, beat=0.5)
    s.lit(33, "Build: two sheets, white and red", m.twin(WHITE, RED, 1), 4)
    s.lit(34, "Build: a fan thrown side to side, white and red", m.fan_scan(WHITE, RED, 1), 4)
    s.lit(35, "Build: the lattice chase, white and red", busy(m.lattice(WHITE, RED, 0), "twist"), 4)
    n, b, r = _line(s, "build", 0)
    s.pic(n, b, "Build, line 1: the battery, empty, blinking red", P("battery", 4, ("red", "white"), 260), {11: 150}, role=r, names=("battery",))
    s.bad(n + 1, 1.0, "Build, line 1", r)
    star = lambda i: spec(m.STAR8, color=(WHITE, RED)[i % 2], rotate=(64 - 5 * i) % 65, zoom=220)
    s.rise(38, "Riser: the star strobes, white and red, the cuts tightening", star, 5.4, 0.3, 0.1)


def _drop1(s: Score) -> None:
    """Bars 40-71: DROP 1. The battery full in a star of green and white beams; the second verse chopped over the
    beat, its pictures back in the drop's colours; then gold from bar 56. Beams change every bar or half bar."""
    m = motion
    gw, wg = ("green", "white"), ("white", "green")
    s.motif(40, "DROP 1, on the word sung into it: THE BATTERY, FULL, in a star of green and white beams, spinning", 0, gw, ("green", "white"), 24, 215,
            role="build 1")
    s.after(40, "Drop 1: the lattice chase, green and white", m.lattice(GREEN, WHITE, 0))
    s.picture_bar(42, "Drop 1: a rocket, tumbling / sparkles, all round it", P("rocket", 1, gw, 230), P("sparkles", 0, wg, 270),
                  ({7: 160, 8: 230}, {6: 180}), "Drop 1: gates rushing past, green", busy(m.gate_rush(GREEN, WHITE, 0), "twist"), ("rocket", "sparkles"))
    s.lit(44, "Drop 1: four beams clicking round, pumping", busy(m.cross_click(GREEN, WHITE, 0))[:12], 3.3)
    n, b, r = _line(s, "drop", 0)
    s.pic(n, b, "Drop 1, verse 2 line 1: the hourglass, green", P("hourglass", 0, gw, 250), {8: 170}, role=r, names=("hourglass",))
    s.pic(n + 1, 2.0, "Drop 1, verse 2 line 1: the heart cracks", P("heart", 2, ("green", "white"), 250), {11: 120}, role=r, names=("cracked heart",))
    s.lit(46, "Drop 1: pinwheels flat out", busy(m.pinwheel(GREEN, WHITE, 0))[:12], 2.6, beat=0.7)
    n, b, r = _line(s, "drop", 1)
    s.pic(n, b, "Drop 1, verse 2 line 2: three photos fanned out", P("polaroid", 2, gw, 260), {11: 80}, role=r, names=("polaroid",))
    s.pic(n + 1, 1.5, "Drop 1, verse 2 line 2: the photo, developed", P("polaroid", 1, wg, 260), {11: 120}, role=r, names=("polaroid",))
    s.lit(n + 2, "Drop 1: strides running sideways", busy(m.ladder(GREEN, WHITE, 1))[:8], 1.9, beat=0.1)
    s.lit(n + 2, "Drop 1: rails, a gold flash", gold_end(m.rails(GREEN, WHITE, 0)), 2, beat=2)
    s.halves(49, "Drop 1: the star strobes at a third of a beat / curtains, flipping", m.star_strobe(WHITE, GREEN, 1), busy(m.curtain(GREEN, WHITE, 1), "flip"))
    s.picture_bar(50, "Drop 1: a dancer, an arm up / the dancer jumps", P("dancer", 0, gw, 250), P("dancer", 3, wg, 280),
                  ({11: 60}, {11: 150}), "Drop 1: curtains scanning, green", busy(m.curtain(GREEN, WHITE, 0), "flip"), ("dancer",))
    s.lit(52, "Drop 1: the star strobes, green and white", m.star_strobe(GREEN, WHITE, 0)[:12], 3.3)
    n, b, r = _line(s, "drop", 2)
    s.pic(n, b, "Drop 1, verse 2 line 3: a hand waving", P("hand", 1, gw, 250), {11: 210}, role=r, names=("hand",))
    s.goodbye(n + 1, 1.8, "Drop 1, verse 2 line 3", r, 6)
    s.lit(54, "Drop 1: rings rushing out, green", busy(m.tunnel(GREEN, WHITE, 1), "twist")[:12], 2.8, beat=0.5)
    n, b, r = _line(s, "drop", 3)
    s.pic(n, b, "Drop 1, verse 2 line 4: the rocket going up", P("rocket", 0, ("yellow", "green"), 230), {7: 160, 8: 230}, role=r, names=("rocket",))
    # 56-71: gold
    gy = ("yellow", "white")
    s.motif(56, "DROP 1, GOLD: the battery full again, in a star of gold, white and red", 0, gy, ("yellow", "white", "yellow", "red"), 24, 225,
            blackout=0.5)
    s.after(56, "Drop 1 gold: the star strobes at a third of a beat", m.star_strobe(GOLD, WHITE, 0))
    s.lit(57, "Drop 1 gold: the scissor, gold and red", m.scissor(GOLD, RED, 1)[:8], 2, beat=2)
    s.picture_bar(58, "Drop 1 gold: the clock, a quarter to / the minute hand jumps on", P("wall_clock", 0, gy, 250), P("wall_clock", 1, ("white", "yellow"), 260),
                  ({11: 60}, {11: 120}), "Drop 1 gold: the woven lattice", m.weave(GOLD, WHITE, 0), ("wall_clock",))
    s.halves(60, "Drop 1 gold: curtains of beams scanning / rings rushing out", busy(m.curtain(GOLD, RED, 0), "flip"), m.tunnel(GOLD, WHITE, 0))
    s.lit(61, "Drop 1 gold: four stars on the sixteenths", m.star_chase(WHITE, GOLD, 0)[:8], 3, beat=0)
    n, b, r = _line(s, "drop", 4)
    s.pic(n, b, "Drop 1, verse 2 line 5: the clock, ten to", P("wall_clock", 2, gy, 260), {11: 90}, role=r, names=("wall_clock",))
    s.pic(n + 1, 0.9, "Drop 1, verse 2 line 5: the hourglass, running", P("hourglass", 1, ("white", "yellow"), 260), {8: 180}, role=r, names=("hourglass",))
    n, b, r = _line(s, "drop", 5)
    s.pic(n, b, "Drop 1, verse 2 line 6: two hands, waving", P("hands", 0, gy, 290), {11: 200}, role=r, names=("hands",))
    s.goodbye(n + 1, 0.9, "Drop 1, verse 2 line 6", r, 4)
    s.frame(65, "Drop 1 gold: the A-Knot in a burst of gold rays", art.combine(knot(60, 330, 0), m.radial(12, ("yellow", "white"), 320, 240)), {11: 40},
            beat=0.6)
    s.lit(66, "Drop 1 gold: pinwheels, gold and white", busy(m.pinwheel(GOLD, WHITE, 1))[:8], 2, beat=0)
    s.lit(66, "Drop 1 gold: the scissor opens and closes, gold and red", m.scissor(GOLD, RED, 0)[:8], 2, beat=2)
    s.picture_bar(67, "Drop 1 gold: a dancer, arms up / the jump", P("dancer", 1, gy, 260), P("dancer", 3, ("white", "red"), 290),
                  ({11: 60}, {11: 160}), "Drop 1 gold: steps and zigzags running", busy(m.ladder(GOLD, WHITE, 0)), ("dancer",))
    s.halves(69, "Drop 1 gold: four stars on the sixteenths / rings rushing out, a gold flash", m.star_chase(WHITE, GOLD, 1), gold_end(busy(m.tunnel(GOLD, WHITE, 1), "twist")))
    s.lit(70, "Drop 1: taking away: the star, a cross, a V, one sheet", busy(m.take_away(GOLD, WHITE), "twist")[:8], 4)
    s.lit(71, "Drop 1: one sheet, slowing", m.beam(GOLD, 1), 3.2)


def _breakdown(s: Score) -> None:
    """Bars 72-87: the held goodbye again, violet; the sun goes down for good, two people turn away, the last
    photo, the hourglass runs out; then the chant in red, the battery empty, and the run-up into drop 2."""
    m = motion
    vw, wv = ("purple", "white"), ("white", "purple")
    n, b, r = _line(s, "breakdown", 0)
    s.goodbye(n, b, "Breakdown, line 1 (held four bars)", r, 3)
    s.lit(73, "Breakdown: petals opening and closing, violet", m.bloom(VIOLET, WHITE, 1), 4, beat=0)
    s.pic(74, 0.5, "Breakdown: the sun, a sliver", P("sunset", 2, vw, 300), {11: 110}, names=("sunset",))
    s.pic(75, 0.5, "Breakdown: the sun gone, two stars out", P("sunset", 3, wv, 300), {11: 80}, names=("sunset",))
    s.lit(76, "Breakdown: a spiral turning, violet", m.spiral(VIOLET, 1), 4, beat=0)
    s.pic(77, 0.5, "Breakdown: two people, hand in hand, turning like a coin", P("couple", 0, vw, 260), {8: 150}, names=("couple",))
    s.pic(78, 0.5, "Breakdown: they let go", P("couple", 1, wv, 270), {8: 170}, names=("couple",))
    n, b, r = _line(s, "breakdown", 1)
    s.goodbye(n, b, "Breakdown, line 2", r, 7)
    s.lit(80, "Breakdown: a fan thrown side to side, violet", m.fan_scan(VIOLET, BLUE, 1)[:8], 4, beat=2)
    s.lit(81, "Breakdown: the lattice chase, violet", m.lattice(VIOLET, WHITE, 0), 4, beat=1.5)
    n, b, r = _line(s, "breakdown", 2)
    s.pic(n, b + 0.3, "Breakdown, line 3: the hourglass has run out", P("hourglass", 3, vw, 260), {8: 170}, role=r, names=("hourglass",))
    s.pic(n, 2.5, "Breakdown, line 3: the heart cracks, red", P("heart", 2, ("red", "white"), 250), {11: 140}, role=r, names=("cracked heart",))
    s.lit(n + 1, "Breakdown: rings falling inwards, violet and red", m.tunnel(VIOLET, RED, 1)[:8], 2.9, beat=1.1)
    n, b, r = _line(s, "breakdown", 3)
    s.pic(n, b, "Breakdown, line 4: the last photo, seen double", icons.double_vision(P("polaroid", 1, ("white",), 230), 22, ("purple", "red"), 10),
          {11: 90}, role=r, names=("polaroid", "double vision"))
    s.pic(n, 2.3, "Breakdown, line 4: it falls away", P("polaroid", 3, ("red", "white"), 260), {11: 160}, role=r, names=("polaroid",))
    n, b, r = _line(s, "breakdown", 4)
    s.bad(n, b, "Breakdown, line 5", r)
    s.pic(n + 1, 0.5, "Breakdown, line 5: the battery, one cell, red", P("battery", 3, ("red", "white"), 260), {11: 160}, role=r, names=("battery",))
    s.rise(87, "Riser: the empty battery's red, strobing faster and faster", lambda i: spec(m.STAR8, color=(RED, WHITE)[i % 2],
           rotate=(64 - 6 * i) % 65, zoom=225), 2.4, 0.2, 0.1)


def _drop2(s: Score) -> None:
    """Bars 88-103: DROP 2, the last. The battery charging, its bolt in it, in a thirty-beam star of cyan, white and
    gold; everything hotter and faster than drop 1, the clock running to twelve; a riser and the dark before the
    peak."""
    m = motion
    cw, wc, gc = ("cyan", "white"), ("white", "cyan"), ("yellow", "cyan")
    s.motif(88, "DROP 2, on the word sung into it: THE BATTERY CHARGING, its bolt in it, a thirty-beam star of cyan, white and gold", 5, cw,
            ("cyan", "white", "yellow", "white"), 30, 230, role="breakdown 5")
    s.after(88, "Drop 2: the lattice chase, cyan and gold", m.lattice(CYAN, GOLD, 0))
    s.lit(89, "Drop 2: four stars on the sixteenths, cyan and white", m.star_chase(CYAN, WHITE, 1)[:8], 2, beat=2)
    s.picture_bar(90, "Drop 2: the battery full / a rocket, tumbling", P("battery", 0, gc, 250), P("rocket", 1, cw, 250),
                  ({11: 60}, {7: 170, 8: 240}), "Drop 2: gates rushing past, cyan and gold", busy(m.gate_rush(CYAN, GOLD, 1), "twist"), ("battery", "rocket"))
    s.halves(92, "Drop 2: curtains scanning, cyan and white / the scissor, cyan and gold", busy(m.curtain(CYAN, WHITE, 1), "flip"), m.scissor(CYAN, GOLD, 1))
    s.halves(93, "Drop 2: four stars on the sixteenths / the star strobes, gold and cyan", m.star_chase(CYAN, WHITE, 0), m.star_strobe(GOLD, CYAN, 0))
    s.picture_bar(94, "Drop 2: the clock, five to / a minute to twelve", P("wall_clock", 2, gc, 260), P("wall_clock", 3, wc, 280),
                  ({11: 90}, {11: 170}), "Drop 2: pinwheels flat out, cyan and gold", busy(m.pinwheel(CYAN, GOLD, 1)), ("wall_clock",))
    s.pic(96, 0, f"Drop 2: '{WORD}', a colour a letter in white, cyan and blue, riding a wave (Roman Duplex, frost)",
          word(WORD, "frost", 92, 170, 330, font="Roman Duplex"), {11: 150}, text=WORD)
    s.lit(96, "Drop 2: the woven lattice, cyan and white", m.weave(CYAN, WHITE, 1)[:8], 1.6, beat=2.4)
    s.halves(97, "Drop 2: steps and zigzags running / a gold flash", busy(m.ladder(CYAN, WHITE, 1)), gold_end(m.lattice(CYAN, GOLD, 1)))
    s.picture_bar(98, "Drop 2: a dancer, arms up / the jump", P("dancer", 1, cw, 260), P("dancer", 3, gc, 290),
                  ({11: 60}, {11: 170}), "Drop 2: rings rushing out, cyan", busy(m.tunnel(CYAN, WHITE, 0), "twist"), ("dancer",))
    s.pic(100, 0, "2027, in gold, riding a wave", word("2027", "gold", 60, 220, 300), {11: 150}, text="2027", names=())
    s.after(100, "Drop 2: the star strobes at a third of a beat, gold and white", m.star_strobe(GOLD, WHITE, 1))
    s.rise(102, "Riser: the star strobes, cyan, white and gold", lambda i: spec(m.STAR8, color=(CYAN, WHITE, GOLD)[i % 3], rotate=(64 - 5 * i) % 65,
           zoom=225), 4, 0.3, 0.2)
    s.rise(103, "Riser: faster, into the dark", lambda i: spec(m.STAR12, color=(WHITE, GOLD)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230), 2.2, 0.2, 0.1)


def _peak(s: Score) -> None:
    """Bars 104-111: THE PEAK, on the line the song is named for: the battery full in every colour in a thirty-beam
    rainbow star; the rainbow at last, beams and pictures; the goodbye in every colour."""
    m, r = motion, motion.rainbow
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    n, b, role = _line(s, "last", 0)
    s.motif(104, "THE PEAK: THE BATTERY FULL IN EVERY COLOUR, in a thirty-beam rainbow star", 0, SIX, SIX, 30, 235, each=True, role=role)
    s.after(104, "Peak: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8])
    s.lit(105, "Peak: rainbow curtains scanning", busy(r(m.curtain, 0), "flip")[:8], 2, beat=2)
    s.picture_bar(106, "Peak: a rocket in every colour / sparkles in every colour", R("rocket", 1, 240), R("sparkles", 0, 290),
                  ({7: 170, 8: 240}, {6: 200}), "Peak: rainbow rings rushing out", busy(r(m.tunnel, 0), "twist"), ("rocket", "sparkles"))
    s.goodbye(108, 0, "Peak: the line the song is named for, once more", "last 0", k=5, own=False)
    s.lit(108, "Peak: the woven lattice in every colour", r(m.weave, 1)[:6], 1.5, beat=2.5)
    s.halves(109, "Peak: pinwheels in every colour / curtains in every colour", busy(r(m.pinwheel, 0)), busy(r(m.curtain, 1), "flip"))
    s.picture_bar(110, "Peak: a dancer in every colour, arms up / the jump", R("dancer", 1, 260), R("dancer", 3, 290),
                  ({11: 60}, {11: 170}), "Peak: colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 3)), ("dancer",))


def _end(s: Score) -> None:
    """Bars 112-119: the end answers the start. The battery runs down one last time, cell by cell, in gold; empty;
    a hand waves; then the thanks, two bars each: MPH, NATHAN NICHOLSON, and the title, and dark as the song ends."""
    gy, wy = ("yellow", "white"), ("white", "yellow")
    s.pic(112, 0, "The end: the battery, two cells, gold", P("battery", 2, gy, 260), {11: 60}, names=("battery",))
    s.pic(112, 2.5, "The end: empty, the sun gone, two stars", P("battery", 4, ("red", "white"), 130, y=150) + P("sunset", 3, wy, 150, y=-120),
          {11: 60}, names=("battery", "sunset"))
    s.pic(113, 1.0, "The end: a hand waves goodbye", P("hand", 1, wy, 260), {11: 210}, names=("hand",))
    credit = motion.lettering(CREDITS[0], "Roman Duplex", "champagne", 230, budget=80, width=300)
    s.pic(114, 0, f"Credit: '{CREDITS[0]}', riding a wave (Roman Duplex, champagne)", credit, {11: 120}, text=CREDITS[0], names=(), least=0.5)
    s.pic(116, 1, f"Credit: '{CREDITS[1]}', rippling (Futural, gold)", motion.stacked(["NATHAN", "NICHOLSON"], "Futural", "gold", 140),
          {11: 120}, text=CREDITS[1], names=(), least=0.5)
    title = motion.stacked(["LONG", "GOODBYE"], "Roman Duplex", "champagne", 150)
    s.pic(118, 2, "The title: 'LONG GOODBYE', turning like a coin (Roman Duplex, champagne)", title, {8: 150}, text="LONG GOODBYE", names=(), least=0.5)
    s.dark(bar(119, 3.65), "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
    short-lived frame is caught mid-pulse, as a dot. If that leaves it still, it gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


SCORE = (_verse, _held, _build, _drop1, _breakdown, _drop2, _peak, _end)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':12} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:12} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(icons.sheet(arg or "previews/long-goodbye-icons.png", names=list(PICTURES)))
        raise SystemExit
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--pictures" in sys.argv:
        print(picture_report(pasted))
    elif "--slots" in sys.argv:
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    elif "--missed" in sys.argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
