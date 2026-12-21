"""Letter Blue by Sammy Virji, Joy Anonymous and Wet: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/letter-blue.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/letter-blue-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 135.997 BPM, the first downbeat at 0.057 s, so bar n starts at 0.057 + 1.76475 n seconds. Measured with
tools.beatgrid (the kicks), which agrees with the analyser here (it is a 4/4 garage-house track, not a half-time
one): the bass comes in exactly on the bar line at bar 16 (28.29 s) and bar 72 (127.12 s), the hats double on bar
24 and bar 80, the bass goes out on bar 63 and bar 104, and the beat-grid's per-bar energy turns on whole bars
everywhere. Wet's voice is pitched up. The repeated title in the break
was checked by listening to cropped phrases and their repeats on the one-bar loop.

THE SECTIONS, in whole bars:

    bars  0-7    intro: a chopped two-bar riff over pads, no words yet
    bars  8-11   the first sung line, a long hummed phrase over the riff
    bars 12-15   the second line, then three short chops, one a bar; a noise riser on 15
    bars 16-23   drop 1: bass and kick, a vocal chop on beat 4 of every other bar
    bars 24-39   drop 1, hats doubled: the same chop; it thins on 38-39
    bars 40-63   the break: sub bass and the exposed vocal, then a loop
    bars 64-67   the bass goes: a stab a bar
    bars 68-71   the build: rising, a gap on 71 and a noise sweep into the drop
    bars 72-79   drop 2
    bars 80-87   drop 2, hats doubled: THE PEAK
    bars 88-91   the chops alone over the bass, two a bar
    bars 92-94   the drop once more, then out
    bars 95-103  outro: the last sung line, the voice fading; silence from 104

THE STORY. A letter arrives, a heart breaks, and the letter flies back.

  * THE MOTIF is the letter, a new picture (`envelope`): shut in the intro, its flap opening, the letter sliding
    out, the letter written, and at the end sealed with a heart. It comes back at every big moment, bigger each
    time: alone and turning in the intro; inside a 16-beam star when drop 1 hits; the written letter inside a
    30-beam star, blue and violet, when the hats double; red and white for drop 2; in every colour inside a rainbow
    star at the peak; and sealed with a heart and sent off as a paper plane at the end (the intro answered: a letter
    came, a letter goes back).
  * The returns open from darkness with whole shapes on the kicks. Two beats of folds give way to a chase,
    then the envelope five beats in. The last sealed letter leaves time for one spinning star at bar 92.
  * Paper planes are the chops: every vocal chop in the drops gets one (one, then two, then a flock), so the
    letter is in the air all through the drops.
  * The pictures follow that story. In the break the title comes into focus beside the eye and the sun.
  * THE TITLE (own words: LETTER, BLUE) has seven standalone treatments, never the same way (`the_title`): LETTER handwritten
    as the letter is opened; BLUE in rays; BLUE seen double; BLUE under a falling tear in the break; BLUE with the
    tear splashing in the build; BLUE in every colour at the peak; and LETTER BLUE at the end.

COLOUR: blue and white for the intro (ink and paper); cyan into drop 1; blue and violet when the hats double; violet
for the break's first lines, red for the grief, gold for sunrise; white and cyan for the build; red, white and
blue for drop 2; the whole rainbow only from bar 80 (PEAK); blue and white again for the outro.

CREDITS: SAMMY VIRJI, JOY ANONYMOUS, WET, a card each, then LETTER BLUE under the sealed letter, then dark.

`.venv/bin/python -m shows.tracks.letter_blue --slots --no-words` prints where each line lands without its words.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Letter Blue"
ARTIST = "Sammy Virji, Joy Anonymous, Wet"
CREDITS = ("SAMMY VIRJI", "JOY ANONYMOUS", "WET")
AUDIO = "music/letter-blue.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "letter-blue-lyrics.txt"
DURATION = 190.61

BPM = 135.997
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.057
G = motion.Grid(BPM)

SECTIONS = [
    (-1, "intro"), (8, "intro: the first line"), (12, "intro: hurry"), (16, "drop 1"), (24, "drop 1: hats"),
    (38, "drop 1 thins"), (40, "the break: the letter"), (48, "the break: grief"), (56, "the break: sunrise"),
    (64, "the bass goes"), (68, "the build"), (72, "drop 2"), (80, "THE PEAK: RAINBOW"), (88, "the chops alone"),
    (92, "the drop once more"), (95, "outro: the letter goes back"), (97, "credits"), (102, "the title")]
DROPS = (16, 24, 72, 80, 92)                 # downbeats that land out of the dark (a blackout followed by a native graphic)
PEAK = 80                                    # the rainbow waits for this bar
BLACKOUT = 1.06
SHORT_BLACKOUT = 0.96  # the seventh chop leaves room for one fast spinning star
WORDS = ("LETTER", "BLUE")                   # the title's words: ours to show
OWN_WORDS = WORDS + ("LETTER BLUE",)         # plus CREDITS
SIZE = 5
SHORT_LIVED = 1.5 * BAR

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word, first 8 hex digits)
BLOCKED = {"f58e6a50", "254e5bf2", "c79ceee6", "58e059bc", "7eac63f9", "5b83a5f9"}

# Picture slots for optional custom pages (bar, beat, duration in beats). The title hook is scored separately.
ONSETS = {
    "intro": [(7, 3.75, 10.0), (11, 3.75, 6.0)],
    "break": [(41, 2.25, 6.0), (43, 1.5, 5.0), (45, 1.75, 6.0), (48, 2.0, 5.0), (50, 2.5, 6.0), (53, 1.25, 5.0),
              (55, 0.25, 4.0), (56, 0.5, 4.0), (57, 3.25, 4.0), (59, 0.25, 5.0), (61, 2.5, 5.0)],
    "outro": [(95, 0.5, 6.0)],
}
CHOPS = {                                    # the producers' vocal chops (no words): (bar, beat)
    "hurry": [(13, 0.5), (14, 0.5)],
    "drop": [(n, 3.0) for n in (17, 21, 25, 29, 33, 37, 73, 77, 81, 85)],
    "stab": [(n, 0.0) for n in (64, 65, 66, 67)],
    "alone": [(88, 0.75), (88, 2.75), (89, 0.75), (89, 2.75), (90, 0.75), (90, 2.75), (91, 0.75)],
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases ---------------------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line, in the order of the lyrics page (which has no section headers: its lines are dealt out in
    order). The page is the whole blues the song samples; the song sings only its first lines, so the rest of the
    page has no phrase (assign notes them)."""
    part = ("song", 0)
    return [Slot(n + b / 4, d, "line", part, role=f"{name} {i}") for name in ("intro", "break", "outro")
            for i, (n, b, d) in enumerate(ONSETS[name])]


UNRELATED_OPENING = "6414f9fd4362bfcc"


def lyrics_source() -> str:
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    out = _slots()
    page = lyrics_source() if lyrics is None else lyrics
    # The legacy local sheet belongs to another song. Recognise its opening
    # even after whitespace changes or a partial paste, without storing lyrics.
    opening = " ".join(page.lower().split()[:8])
    if hashlib.sha256(opening.encode()).hexdigest()[:16] == UNRELATED_OPENING:
        return out, ["Ignored an unrelated lyric sheet. Using the recorded title hook."]
    sections, pinned = parse_lyrics(page, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':10} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:10} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {note}" for note in notes])


def clean(word: str | None) -> str | None:
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None) -> str | None:
    """The word of a line to put up: a word of the title if the line sings one, else its longest clean word of four
    letters or more (the first of equals); None if it has none."""
    words = [clean(w) for w in (text or "").split()]
    words = [w for w in words if w]
    for w in words:
        if w in WORDS:
            return w
    long = [w for w in words if len(w) >= 4]
    return max(long, key=len) if long else None


# --- new pictures (shared: registered in shows/icons.py's ICONS for every show and the library) ---------------------

_arc, _all = icons.arc, icons.arrange


def envelope(k: int = 0) -> list:
    """A letter in its envelope: 0 shut; 1 the flap open; 2 the letter sliding out; 3 the letter out, written;
    4 shut again and sealed with a heart."""
    k %= 5
    if k in (0, 4):
        out = [(0, [[-92, -62], [92, -62], [92, 62], [-92, 62], [-92, -62]]), (1 if k == 0 else 0, [[-92, 62], [0, -8], [92, 62]])]
        if k == 4:
            out.append((1, _all([(1, icons._heart_outline(12))], scale=0.45, dy=-14)[0][1]))
        return out
    if k == 1:
        return [(0, [[-92, -62], [92, -62], [92, 62], [-92, 62], [-92, -62]]), (1, [[-92, 62], [0, 100], [92, 62]]),
                (1, [[-92, -62], [0, 14], [92, -62]])]
    if k == 2:
        return [(1, [[-66, -10], [-66, 92], [66, 92], [66, -10]]), (1, [[-44, 66], [44, 66]]), (1, [[-44, 42], [24, 42]]),
                (0, [[-92, -92], [92, -92], [92, 20], [-92, 20], [-92, -92]]), (0, [[-92, 20], [0, -38], [92, 20]])]
    lines = [(1, [[-48 + 12 * i, y + (6 if i % 2 else -4)] for i in range(9)]) for y in (56, 24, -8, -40)]
    return [(0, [[-70, -96], [70, -96], [70, 96], [-70, 96], [-70, -96]])] + lines[:3] + [(1, [[-10, -64], [40, -64]])]


def paper_plane(k: int = 0) -> list:
    """A paper plane, nose to the right: 0 level, 1 banking up with speed lines behind it."""
    dart = [(0, [[96, 8], [-84, 62], [-44, 4], [96, 8], [-84, -38], [-44, 4]]), (1, [[-44, 4], [-58, -22], [96, 8]])]
    if k % 2:
        return _all(dart, turn=16, dy=8) + [(1, [[-96, 30 + 22 * i], [-62, 30 + 22 * i]]) for i in range(-2, 1)]
    return dart


def teardrop(k: int = 0) -> list:
    """A tear: 0 a drop; 1 lower, smaller, splashing on a line."""
    drop = [[0, 90]] + _arc(0, -20, 52, 52, 60, -240, 10) + [[0, 90]]
    if k % 2 == 0:
        return [(0, drop)]
    return _all([(0, drop)], scale=0.62, dy=4) + [(1, [[-90, -78], [90, -78]]), (1, [[-34, -64], [-56, -38]]), (1, [[34, -64], [56, -38]])]


def suitcase(k: int = 0) -> list:
    """A suitcase: 0 standing; 1 picked up and swinging."""
    case = [(0, [[-88, -68], [88, -68], [88, 44], [-88, 44], [-88, -68]]), (1, [[-28, 44], [-28, 72], [28, 72], [28, 44]]),
            (1, [[-50, 44], [-50, -68]]), (1, [[50, -68], [50, 44]])]
    return _all(case, turn=12, dy=12) if k % 2 else case


def candle(k: int = 0) -> list:
    """A candle burning: the flame leans one way, then the other."""
    lean = (-14, 14)[k % 2]
    return [(0, [[-22, -96], [-22, 26], [22, 26], [22, -96]]), (1, [[0, 26], [0, 38]]),
            (1, [[0, 38], [-16, 56], [lean, 96], [16, 56], [0, 38]])]


NEW = {
    "envelope": icons.Icon(envelope, 5, {8: 150}, "a letter: shut, the flap open, sliding out, written, sealed with a heart"),
    "paper_plane": icons.Icon(paper_plane, 2, {9: 160, 11: 40}, "a paper plane gliding across; banks up with speed lines"),
    "teardrop": icons.Icon(teardrop, 2, {10: 140, 11: 40}, "a tear, then the tear falling and splashing"),
    "suitcase": icons.Icon(suitcase, 2, {11: 60}, "a suitcase standing, then picked up and swinging"),
    "candle": icons.Icon(candle, 2, {11: 50}, "a candle whose flame leans one way and the other; flickers on a warp"),
}
icons.add(NEW, {"envelope": (2, {"story", "love"}), "paper_plane": (3, {"party", "playful"}), "teardrop": (1, {"calm", "dark"}),
                "suitcase": (2, {"story", "place"}), "candle": (1, {"calm", "dark", "festive"})})

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture in every colour (only from the peak): a stroke each, and a picture of few strokes changes colour
    along its lines too."""
    points = P(name, k, SIX, size, each=True, **how)
    if len({p[2] for p in points if p[2]}) >= 4:
        return points
    return [[p[0], p[1], art.COLORS[SIX[i // 2 % 6]] if p[2] else 0, *p[3:]] for i, p in enumerate(points)]


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def flock(n: int, colors, size: float = 110, each: bool = False) -> list[list[int]]:
    """n paper planes in a loose V, flying right."""
    spots = ((0, 0), (-150, 110), (-150, -110), (-290, 210), (-290, -210))[:n]
    lead = 60 * (n - 1)
    return [p for i, (x, y) in enumerate(spots) for p in P("paper_plane", i % 2, colors, size, x=x + lead, y=y, each=each)]


def seen_double(text: str, room: int, colors=("blue", "cyan"), gap: float = 24, height: float = 190) -> list[list[int]]:
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=285 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 2.2, back=motion.hard_fit(front, room - len(front)))


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP


class Score(motion.Score):
    """motion.Score plus Famous's four moves (pic, lit, rise, hit): every picture ONE frame, whole on its moment,
    thinned to the room the wire has; anything with no room is noted in `missed` (a test keeps it empty)."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []

    def key(self, role: str) -> str | None:
        return key_word(self.slots[role].text)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int) -> None:
        """Open from darkness with a folded shape, then unfurl the envelope after the chase."""
        m = motion
        looks = {
            16: ("Blue folds", (m.STAR_RING, "arcs"), (WHITE, BLUE, CYAN, WHITE)),
            24: ("Double hats: blades", (m.WEDGES,), (WHITE, VIOLET, BLUE, WHITE)),
            72: ("Red return: break the seal", (m.SAW_RING, "arcs"), (WHITE, RED, BLUE, RED)),
            80: ("Rainbow: burst open", (m.PETALS, "arcs"), (WHITE, CYAN, RED, GOLD, m.GREEN)),
            92: ("Last chop: spinning star", (m.STAR12,), (WHITE,)),
        }
        label, first, colors = looks[n]
        self.dark(bar(n) - (SHORT_BLACKOUT if n == 92 else BLACKOUT), f"Blackout before bar {n}")
        shapes = [first, (m.DIAMOND,), (m.WEDGES,), (m.PINWHEEL,), (m.SUN, "arcs")]
        steps = [spec(*shape, color=hue, rotate=210 + 10 * i) for i, (shape, hue) in enumerate(zip(shapes, colors))]
        self.beams(n, label, steps, 2)


def motif(k: int, room: int = 160) -> tuple[list[list[int]], dict, str]:
    """The letter inside its star, a size up each time it comes back: (points, motion, how)."""
    if k == 0:
        return (P("envelope", 0, ("white", "cyan"), 120) + motion.radial(16, ("blue", "white"), 330, 175), {6: 200},
                "the shut letter inside a sixteen-beam star, blue and white, turning")
    if k == 1:
        return (P("envelope", 3, ("white", "purple"), 120) + motion.radial(30, ("blue", "purple", "white"), 335, 165), {6: 215},
                "the written letter inside a thirty-beam star, blue, violet and white, spinning")
    if k == 2:
        return (P("envelope", 3, ("white", "red"), 125) + motion.radial(30, ("red", "white", "blue"), 335, 165), {6: 225},
                "the written letter inside a thirty-beam star, red, white and blue, spinning hard")
    if k == 3:
        return (R("envelope", 3, 125) + motion.radial(30, SIX, 335, 165), {6: 230},
                "the letter in every colour inside a rainbow star, spinning flat out")
    return motion.radial(30, SIX), {6: 225}, "a thirty-beam star in every colour"


def the_title(k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """The title's words, a different way each time they come back: (points, motion, how)."""
    if k == 0:
        return word("LETTER", "blue", min(room, 110), 190, 310, font="Script"), {11: 60}, "'LETTER' handwritten, blue (Script)"
    if k == 1:
        rays = motion.rays_round(8, "purple", 250, motion.E, 0.85)
        return word("BLUE", "blue", min(room, 120) - len(rays), 200) + rays, {11: 70}, "'BLUE' in blue, violet rays bursting round it (Futural)"
    if k == 2:
        return seen_double("BLUE", min(room, 130), ("blue", "cyan")), {11: 50}, "'BLUE' seen double, blue and cyan out of register"
    if k == 3:
        return (P("teardrop", 0, ("cyan",), 70, y=210) + word("BLUE", "royal", min(room, 110) - 14, 170, 300, y=-90, font="Roman Duplex"),
                {11: 60}, "'BLUE' under a falling tear (Roman Duplex, violet and blue)")
    if k == 4:
        return (P("teardrop", 1, ("cyan", "white"), 90, y=-210) + word("BLUE", "frost", min(room, 110) - 20, 180, 300, y=80),
                {11: 90}, "'BLUE' with the tear splashing under it (Futural, frost)")
    if k == 5:
        rays = motion.rays_round(10, "yellow", 250, motion.E, 0.85)
        return (motion.lettering("BLUE", "Roman Duplex", "rainbow", 220, budget=min(room, 130) - len(rays), width=300) + rays,
                {11: 120}, "'BLUE' in every colour, gold rays round it (Roman Duplex, rainbow)")
    return (P("envelope", 4, ("white", "red"), 70, y=230) + motion.stacked(["LETTER", "BLUE"], "Roman Duplex", "frost", min(room, 140) - 20),
            {11: 60}, "'LETTER BLUE' under the sealed letter (Roman Duplex, frost)")


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-15: blue and white. The letter turns, opens, a paper plane crosses; LETTER handwritten; the first line
    slides the letter out and shows it written; the second is a stopwatch and a heart that cracks; the chops run."""
    m = motion
    bw = ("white", "blue")
    s.dark(bar(-1), "dark")
    s.lit(0, "Intro: ONE blue sheet of light, turning and scanning", m.beam(BLUE, 0))
    s.pic(1, 0, "Intro: a letter, shut, turning like a coin", P("envelope", 0, bw, 190), {8: 150}, names=("envelope",))
    s.lit(2, "Intro: a rippling sheet, blue, like ink", m.liquid(BLUE, 1))
    s.pic(3, 0, "Intro: its flap lifts", P("envelope", 1, bw, 200), {11: 60, 8: 140}, names=("envelope",))
    s.lit(4, "Intro: an X opening to a cross, blue and white", m.twin(BLUE, WHITE, 0))
    s.pic(5, 0, "Intro: a paper plane glides across", P("paper_plane", 0, bw, 170), {9: 160, 11: 40}, names=("paper_plane",))
    points, motion_, how = the_title(0, s.room(bar(6)))
    s.pic(6, 0, f"Intro: the title, {how}", points, motion_, text="LETTER")
    s.lit(7, "Intro: petals opening, blue and white", m.bloom(BLUE, WHITE, 0), 3.75)

    at = lambda i, beats=0.0: (ONSETS["intro"][i][0], ONSETS["intro"][i][1] + beats)
    s.pic(*at(0), "Intro, line 1: the letter slides out of its envelope", P("envelope", 2, ("white", "cyan"), 210), {11: 50},
          role="intro 0", names=("envelope",))
    s.pic(8, 2, "Intro, line 1: the letter, written, rocking", P("envelope", 3, ("white", "cyan"), 220), {11: 90}, role="intro 0",
          names=("envelope",))
    s.lit(9, "Intro: a slow spiral, blue", m.spiral(BLUE, 0), 3, beat=1)
    said = s.key("intro 0")
    if said:
        s.pic(10, 0, "Intro, line 1: its word under the letter (Roman Duplex, aqua)", P("envelope", 3, ("white",), 70, y=210) +
              word(said, "aqua", 96, 150, 300, y=-90, font="Roman Duplex"), {11: 60}, role="intro 0", names=("envelope",), text=said)
    else:
        s.pic(10, 0, "Intro, line 1: the letter between two sheets of light", P("envelope", 3, ("white", "cyan"), 170) +
              m.sheets((-290, 290), "blue"), {11: 60}, role="intro 0", names=("envelope",))
    s.lit(10, "Intro: rings orbiting, blue and white", m.orbit(BLUE, WHITE, 0), 3.75, beat=3)
    s.pic(*at(1), "Intro, line 2: hurry: a stopwatch", P("stopwatch", 0, ("white", "cyan"), 200), {11: 40}, role="intro 1",
          names=("stopwatch",))
    s.pic(12, 2, "Intro, line 2: a heart with a crack down it", P("heart", 2, ("blue", "white"), 220), {11: 70}, role="intro 1",
          names=("cracked heart",))
    hurry = CHOPS["hurry"]
    s.pic(*hurry[0], "Intro, a chop: a runner, one stride", P("runner", 0, ("cyan", "white"), 200, x=-120), {11: 60}, names=("runner",))
    s.pic(13, 2.5, "Intro: the heart falls in two", P("heart", 3, ("blue", "white"), 220), {11: 110}, names=("broken heart",))
    s.pic(*hurry[1], "Intro, a chop: the runner's other stride, further on", P("runner", 1, ("cyan", "white"), 210, x=120), {11: 80},
          names=("runner",))
    s.rise(15, "Riser: the star strobes faster and faster, blue and white",
           lambda i: spec(m.STAR8, color=(BLUE, WHITE)[i % 2], rotate=(64 - 5 * i) % 65, zoom=220), 3.3, 0.3, 0.1)


def _unit(s: Score, n: int, head, after: tuple, chop: tuple, second: tuple, close: tuple | None) -> None:
    """Four bars. On a hit, play the folded shape then beams before the letter on beat five. Otherwise beams
    from beat 4, a paper plane on the chop (beat 4 of the second bar), a picture on beat 3 of the third bar, beams
    again from beat 2 of the fourth. Each is (label, points/specs, motion/beats, names...)."""
    kind, label, points, motion_, *extra = head
    if kind == "hit":
        s.hit(n)
        s.lit(n, after[0], after[1], 3, beat=2)
        s.pic(n + 1, 1, label, points, motion_, names=("envelope",))
    else:
        s.pic(n, 0, label, points, motion_, names=extra[0] if extra else (), text=extra[1] if len(extra) > 1 else None)
        s.lit(n, after[0], after[1], 4, beat=3)
    s.pic(n + 1, 3, chop[0], chop[1], chop[2], names=chop[3])
    s.pic(n + 2, 2, second[0], second[1], second[2], names=second[3], text=second[4] if len(second) > 4 else None)
    if close:
        if close[0] == "rise":
            s.rise(n + 3, close[1], close[2], close[3], 0.3, 0.1, beat=0.5 if n + 4 in DROPS else 1)
        else:
            s.lit(n + 3, close[0], close[1], 3, beat=1)


def _drop1(s: Score) -> None:
    """Bars 16-39: cyan and blue, then blue and violet when the hats double. The letter in its star on the hits, a
    paper plane on every chop (one, then two, then three), hurry (a runner, a stopwatch), BLUE in rays, BLUE seen
    double, the heart beating and cracking; the drop thins out into the break."""
    m = motion
    cb, bv = ("cyan", "white"), ("purple", "white")
    pts, mo, how = motif(0)
    _unit(s, 16, ("hit", f"DROP 1: {how}", pts, mo),
          ("Drop 1: the lattice chase, blue and white", m.lattice(BLUE, WHITE, 0)),
          ("Drop 1, the chop: a paper plane darts across", P("paper_plane", 0, cb, 170), {9: 180, 11: 40}, ("paper_plane",)),
          ("Drop 1: the letter flips open, turning like a coin", P("envelope", 1, ("cyan", "white"), 220), {8: 180}, ("envelope",)),
          ("Drop 1: four beams clicking round, pumping", busy(m.cross_click(BLUE, CYAN, 0))[:8]))
    _unit(s, 20, ("pic", "Drop 1: hurry: a runner, mid-stride, crossing", P("runner", 0, cb, 220, x=-100), {9: 170, 11: 60}, ("runner",)),
          ("Drop 1: a rotor blade on the sixteenths, blue and cyan", m.sweep(BLUE, CYAN, 0)),
          ("Drop 1, the chop: the plane banks up", P("paper_plane", 1, ("white", "cyan"), 180), {10: 170, 11: 40}, ("paper_plane",)),
          ("Drop 1: a stopwatch, its hand flying round", P("stopwatch", 2, ("cyan", "white"), 230), {6: 210}, ("stopwatch",)),
          ("rise", "Riser: rings on and off, tightening", lambda i: spec(m.OCTAGON, color=(BLUE, WHITE)[i % 2],
                                                                        size=(0, 60, 120, 180)[i % 4], rotate=(64 - 6 * i) % 65), 2.4))
    pts, mo, how = motif(1)
    _unit(s, 24, ("hit", f"DROP 1, THE HATS DOUBLE: {how}", pts, mo),
          ("Drop 1: the woven lattice, blue and violet", busy(m.lattice(BLUE, VIOLET, 1), "twist")[:12]),
          ("Drop 1, the chop: two paper planes", flock(2, bv, 100), {9: 190, 11: 40}, ("paper_plane",)),
          *[(f"Drop 1: the title, {h}", p, mo2, (), "BLUE") for p, mo2, h in [the_title(1, s.room(bar(26, 2)))]],
          ("Drop 1: curtains of beams scanning, blue and violet", busy(m.curtain(BLUE, VIOLET, 0), "flip")[:8]))
    _unit(s, 28, ("pic", "Drop 1: letters everywhere: three envelopes, turning", P("envelope", 0, bv, 90, x=-200, y=120) +
                  P("envelope", 1, ("white", "blue"), 90, x=200, y=120) + P("envelope", 4, ("purple", "white"), 100, y=-140), {6: 160}, ("envelope",)),
          ("Drop 1: the star strobes at a third of a beat", m.star_strobe(WHITE, VIOLET, 1)),
          ("Drop 1, the chop: a heart, beating", P("heart", 1, ("purple", "white"), 230), {11: 40}, ("heart",)),
          ("Drop 1: the heart cracks", P("heart", 2, ("purple", "white"), 240), {11: 110}, ("cracked heart",)),
          ("Drop 1: steps and zigzags running", m.ladder(VIOLET, BLUE, 0)))
    _unit(s, 32, ("pic", "Drop 1: fans from both corners cross, blue and violet, tumbling", m.corner_fans(4, ("blue", "purple", "white")),
                  {7: 190}, ()),
          ("Drop 1: the scissor opens and closes", busy(m.scissor(VIOLET, BLUE, 0))[:8]),
          ("Drop 1, the chop: a flock of three paper planes", flock(3, ("white", "purple"), 90), {9: 200, 11: 40}, ("paper_plane",)),
          *[(f"Drop 1: the title, {h}", p, mo2, ("double vision",), "BLUE") for p, mo2, h in [the_title(2, s.room(bar(34, 2)))]],
          ("Drop 1: pinwheels, blue and white", m.pinwheel(BLUE, WHITE, 0)))
    s.pic(36, 0, "Drop 1: the letter, shut, between ceiling and floor", P("envelope", 0, ("white", "purple"), 190) + m.sheets((-300, 300), "blue"),
          {11: 70, 8: 150}, names=("envelope",))
    s.lit(36, "Drop 1: rings rushing out, violet", m.tunnel(VIOLET, BLUE, 0), 4, beat=3)
    s.pic(37, 3, "Drop 1, the chop: one paper plane, far off", P("paper_plane", 0, ("white", "purple"), 130), {9: 150}, names=("paper_plane",))
    s.lit(38, "Taking away: the star, a cross, a V, one sheet", busy(m.take_away(VIOLET, BLUE), "twist")[:6], 6, beat=2)


def _line(s: Score, role: str, first: tuple, second: tuple | None = None, fill: tuple | None = None, after: float = 2.0) -> None:
    """A sung line of the break: `first` (what, points, motion, names) whole on its onset; `second` `after` beats
    later (a word if it has a sixth item, the text); beams `fill` (label, specs) three beats after that, on the half
    beat."""
    i = int(role.split()[1])
    n, b, _ = ONSETS["break"][i]
    # The first word of the title starts at 97.23 s and again four bars later.
    if role in {"break 6", "break 9"}:
        points = art.shift(first[1], scale=0.46, dy=145) + word(WORDS[0], "white", 60, 135, y=-110)
        s.pic(n, b, "The break: title above the beat", points, {11: 60}, role=role, names=first[3], text=WORDS[0])
    else:
        s.pic(n, b, first[0], first[1], first[2], role=role, names=first[3])
    if second:
        s.pic(n, b + after, second[0], second[1], second[2], role=role, names=second[3], text=second[4] if len(second) > 4 else None)
    if fill:
        start = math.ceil((b + after + 3) * 2) / 2
        s.lit(n, fill[0], fill[1], fill[2] if len(fill) > 2 else 4, beat=start)


def _said(s: Score, role: str, picture, scheme: str, font: str, what: str, motion_: dict, names: tuple):
    """The line's own word beside a small picture if there is a page (and a word fit for the wall), else the picture."""
    said = s.key(role)
    if said:
        return (f"{what}, and the line's word ({font}, {scheme})", art.shift(picture, scale=0.45, dy=175) +
                word(said, scheme, 64, 150, 300, y=-110, font=font), motion_, names, said)
    return (what, picture, motion_, names)


def _break(s: Score) -> None:
    """Bars 40-63: the exposed vocal. Violet, then red, then gold. The letter read; the stopwatch and the heart in two;
    the suitcase picked up; a candle; a pair of eyes looking down, then shut; the heart whole; the sun rising; a figure walking off and birds. BLUE under a falling tear between the lines."""
    m = motion
    v, r, g = ("purple", "white"), ("red", "purple"), ("yellow", "white")
    s.pic(40, 0, "The break: the letter, written, rocking on a warp", P("envelope", 3, v, 230), {11: 60}, names=("envelope",))
    s.lit(40, "The break: one rippling sheet, violet", m.liquid(VIOLET, 0), 3.25, beat=3)
    _line(s, "break 0", ("Break, line 1: the letter again, written", P("envelope", 3, ("white", "purple"), 210), {11: 90}, ("envelope",)),
          ("Break, line 1: how does it read? a question mark, turning like a coin", P("question", 0, v, 220), {8: 170}, ("question",)),
          ("The break: petals opening and closing, violet", m.bloom(VIOLET, BLUE, 1), 3))
    _line(s, "break 1", ("Break, line 2: hurry: the stopwatch, its hand round", P("stopwatch", 1, v, 200), {11: 40}, ("stopwatch",)),
          ("Break, line 2: the heart falls in two", P("heart", 3, ("red", "purple"), 220), {11: 110}, ("broken heart",)),
          ("The break: rings orbiting, violet", m.orbit(VIOLET, BLUE, 1), 4))
    _line(s, "break 2", ("Break, line 3: a suitcase, grabbed", P("suitcase", 0, v, 200), {11: 60}, ("suitcase",)),
          ("Break, line 3: the suitcase swinging, carried away", P("suitcase", 1, ("white", "purple"), 190, x=-60), {9: 150, 11: 60}, ("suitcase",)),
          ("The break: a slow spiral, violet", m.spiral(VIOLET, 1), 2.5))
    s.pic(47, 2, "The break: a figure walking, the road ahead", P("person", 0, ("white", "purple"), 200), {9: 140, 11: 40}, names=("person",))
    _line(s, "break 3", ("Break, line 4: a candle, burning", P("candle", 0, r, 250), {11: 50}, ("candle",)),
          _said(s, "break 3", P("candle", 1, r, 220), "dusk", "Times Italic", "Break, line 4: the flame leans", {11: 60}, ("candle",)),
          ("The break: a rippling sheet, red", m.liquid(RED, 2), 3), after=2.5)
    _line(s, "break 4", ("Break, line 5: the suitcase again, swinging, red", P("suitcase", 1, r, 210), {11: 70}, ("suitcase",)),
          ("Break, line 5: running for the road", P("runner", 0, r, 200), {9: 160, 11: 50}, ("runner",)))
    s.pic(52, 0, "The break: a tear falls", P("teardrop", 1, ("cyan", "white"), 210), {10: 140, 11: 40}, names=("teardrop",))
    s.lit(52, "The break: petals, red and violet", m.bloom(RED, VIOLET, 0), 2.25, beat=3)
    _line(s, "break 5", ("Break, line 6: the candle again, its flame low", P("candle", 1, ("red", "yellow"), 240), {11: 40}, ("candle",)),
          ("Break, line 6: the heart, cracked", P("heart", 2, ("red", "white"), 210), {11: 80}, ("cracked heart",)))
    pts, mo, how = the_title(3, s.room(bar(54, 2)))
    s.pic(54, 2, f"The break: the title, {how}", pts, mo, names=("teardrop",), text="BLUE")
    _line(s, "break 6", ("Break, line 7: a pair of eyes, looking down", P("eyes", 0, ("white", "red"), 240), {11: 110}, ("eyes",)),
          _said(s, "break 6", P("eye", 3, ("white", "red"), 230), "alarm", "Futural", "Break, line 7: one eye, half shut", {11: 140}, ("eye",)))
    _line(s, "break 7", ("Break, line 8: a heart, whole again, beating", P("heart", 1, ("yellow", "red"), 220), {11: 40}, ("heart",)),
          ("Break, line 8: sunrise: the sun rises, turning", P("sun", 0, g, 230), {6: 140}, ("sun",)))
    _line(s, "break 8", ("Break, line 9: an eye, looking", P("eye", 0, g, 230), {11: 120}, ("eye",)),
          ("Break, line 9: a figure, waving", P("person", 1, ("yellow", "white"), 220), {11: 60}, ("person",)))
    _line(s, "break 9", ("Break, line 10: the sun, its rays long, spinning", P("sun", 1, ("yellow", "red"), 260), {6: 170}, ("sun",)),
          _said(s, "break 9", P("sun", 0, g, 230), "champagne", "Roman Duplex", "Break, line 10: the sun, slower", {6: 120, 11: 40}, ("sun",)),
          ("The break: rings opening like an iris, gold", m.iris(GOLD, WHITE, 0), 4), after=2.5)
    _line(s, "break 10", ("Break, line 11: a figure walks away", P("person", 0, ("white", "yellow"), 210, x=60), {9: 150, 11: 40}, ("person",)),
          ("Break, line 11: birds lift off", P("birds", 0, ("white", "yellow"), 240), {11: 60, 10: 140}, ("birds",)),
          ("The break ends: one sheet of light, gold, turning", m.beam(GOLD, 2), 3.5))


def _build(s: Score) -> None:
    """Bars 64-71: the bass goes, a stab a bar (white and cyan): a tear forming, falling, BLUE splashing, the letter;
    then the build: strobes tightening, a gap, a sweep, dark."""
    m = motion
    ci = ("cyan", "white")
    stab = CHOPS["stab"]
    s.pic(*stab[0], "The bass goes, a stab: a tear forming", P("teardrop", 0, ci, 200), {10: 140, 11: 40}, names=("teardrop",))
    s.pic(64, 2, "The tear rolls down", P("teardrop", 0, ("white", "cyan"), 220, y=-60), {11: 70}, names=("teardrop",))
    s.pic(*stab[1], "A stab: the tear falls and splashes", P("teardrop", 1, ci, 230), {11: 60}, names=("teardrop",))
    pts, mo, how = the_title(4, s.room(bar(66)))
    s.pic(*stab[2], f"A stab: the title, {how}", pts, mo, names=("teardrop",), text="BLUE")
    s.pic(*stab[3], "A stab: the letter, shut, turning like a coin", P("envelope", 0, ci, 210), {8: 170}, names=("envelope",))
    s.rise(68, "The build: rings strobing, a step bigger every flash", lambda i: spec(m.RING, "arcs", color=(CYAN, WHITE)[i % 2],
           size=(0, 60, 120, 180)[i % 4], rotate=200), 4, 0.3, 0.2)
    s.rise(69, "The build: gates on and off", lambda i: spec(m.OCTAGON, color=(WHITE, CYAN)[i % 2], size=(0, 60, 120, 180)[i % 4],
           rotate=(64 - 6 * i) % 65), 4, 0.25, 0.15)
    s.rise(70, "The build: the star strobes, red creeping in", lambda i: spec(m.STAR12, color=(WHITE, CYAN, RED)[i % 3],
           rotate=(64 - 7 * i) % 65, zoom=230), 4, 0.2, 0.1)
    s.rise(71, "The build: the sweep: faster still", lambda i: spec(m.STAR8, color=(RED, WHITE)[i % 2], rotate=(64 - 7 * i) % 65,
           zoom=230), 2.3, 0.12, 0.1)


def _drop2(s: Score) -> None:
    """Bars 72-94: red, white and blue; then THE PEAK at bar 80: the letter in every colour, the rainbow; the chops
    alone (a picture on every chop); the drop once more; out."""
    m, rb = motion, motion.rainbow
    rw = ("red", "white")
    pts, mo, how = motif(2)
    _unit(s, 72, ("hit", f"DROP 2: {how}", pts, mo),
          ("Drop 2: the lattice chase, red and white", busy(m.lattice(RED, WHITE, 0))[:12]),
          ("Drop 2, the chop: hurry: a runner", P("runner", 0, rw, 220), {9: 190, 11: 60}, ("runner",)),
          ("Drop 2: the stopwatch, its hand flying round", P("stopwatch", 3, ("white", "red"), 240), {6: 220}, ("stopwatch",)),
          ("Drop 2: the star strobes, red and blue", m.star_strobe(RED, BLUE, 0)))
    _unit(s, 76, ("pic", "Drop 2: fans from both corners, red, white and blue, tumbling", m.corner_fans(4, ("red", "white", "blue")), {7: 200}, ()),
          ("Drop 2: curtains of beams scanning, red and blue", busy(m.curtain(RED, BLUE, 1), "flip")[:8]),
          ("Drop 2, the chop: a flock of paper planes, red", flock(3, rw, 95), {9: 200, 11: 40}, ("paper_plane",)),
          ("Drop 2: the letter flips open", P("envelope", 1, ("white", "red"), 230), {8: 190}, ("envelope",)),
          ("rise", "Riser: the star strobes faster and faster, every colour held back",
           lambda i: spec(m.STAR12, color=(RED, WHITE, BLUE)[i % 3], rotate=(64 - 7 * i) % 65, zoom=230), 2.4))
    pts, mo, how = motif(3)
    _unit(s, PEAK, ("hit", f"THE PEAK, THE RAINBOW AT LAST: {how}", pts, mo),
          ("The peak: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8]),
          ("The peak, the chop: a flock of paper planes, every one a colour", flock(4, SIX, 80, each=True), {9: 210, 11: 40}, ("paper_plane",)),
          ("The peak: the heart whole again, every colour, beating", R("heart", 1, 250), {11: 60}, ("heart",)),
          ("The peak: rainbow curtains", busy(rb(m.curtain, 0), "flip")[:8]))
    _unit(s, 84, ("pic", *(lambda p, mo2, h: (f"The peak: the title, {h}", p, mo2, (), "BLUE"))(*the_title(5, 150))),
          ("The peak: rainbow rings rushing out", busy(rb(m.tunnel, 0), "twist")[:8]),
          ("The peak, the chop: the letter sealed with a heart, every colour", R("envelope", 4, 220), {8: 200}, ("envelope",)),
          ("The peak: sparkles in every colour, swapping", R("sparkles", 0, 280), {6: 190}, ("sparkles",)),
          ("rise", "Riser: the rainbow star, faster and faster", lambda i: spec(m.STAR8, color=OWN, flow=240, rotate=(64 - 7 * i) % 65,
                                                                               zoom=230), 2.4))
    alone = (("paper_plane", 0, "a paper plane", {9: 200}), ("envelope", 1, "a letter, open", {8: 200}),
             ("paper_plane", 1, "the plane, banking", {10: 200}), ("heart", 1, "a heart", {11: 60}),
             ("envelope", 3, "the letter, written", {7: 180}), ("sparkle", 0, "a sparkle", {6: 220}),
             ("envelope", 4, "the letter, sealed", {8: 220}))
    for k, ((n, b), (name, step, what, mo2)) in enumerate(zip(CHOPS["alone"], alone)):
        s.pic(n, b, f"The chops alone ({k + 1} of 7): {what}, every colour", R(name, step, (220, 250)[k % 2], x=(-90, 90)[k % 2]), mo2,
              names=(name,))
    pts, mo, how = motif(4)
    s.hit(92)
    s.pic(92, 2, f"THE DROP ONCE MORE: {how}", pts, mo)
    s.lit(92, "The drop: pinwheels in every colour", busy(rb(m.pinwheel, 0)), 2, beat=5)
    s.pic(93, 3, "The drop: a paper plane in every colour, flying off", R("paper_plane", 1, 230), {9: 210, 11: 40}, names=("paper_plane",))
    s.lit(94, "Taking away: the star, a cross, a V, one sheet, blue", busy(m.take_away(BLUE, WHITE), "twist")[:6], 2.5, beat=2)


def _outro(s: Score) -> None:
    """Bars 95-104: blue and white again, the intro answered: the letter written back, sealed with a heart and sent
    off as a paper plane; the credits; LETTER BLUE under the sealed letter; dark."""
    bw = ("white", "blue")
    n, b, _ = ONSETS["outro"][0]
    s.pic(n, b, "Outro, the last line: the letter, written back", P("envelope", 3, bw, 220), {11: 60}, role="outro 0", names=("envelope",))
    s.pic(96, 0.5, "Outro, the last line: shut and sealed with a heart, turning like a coin", P("envelope", 4, ("blue", "red"), 220),
          {8: 150}, role="outro 0", names=("envelope",))
    s.pic(97, 0, "Outro: sent: a paper plane, flying off", P("paper_plane", 1, bw, 180), {9: 170, 11: 40}, names=("paper_plane",))
    s.pic(98, 0, f"Credit: '{CREDITS[0]}', rippling (Roman Duplex, frost)", motion.stacked(["SAMMY", "VIRJI"], "Roman Duplex", "frost", 140),
          {11: 70}, text=CREDITS[0], least=0.5)
    s.pic(99, 2, f"Credit: '{CREDITS[1]}', rippling (Futural, ice)", motion.stacked(["JOY", "ANONYMOUS"], "Futural", "ice", 140),
          {11: 70}, text=CREDITS[1], least=0.5)
    s.pic(101, 0, f"Credit: '{CREDITS[2]}', big, under a falling tear (Roman Duplex, aqua)", P("teardrop", 0, ("cyan",), 70, y=210) +
          word("WET", "aqua", 110, 220, 300, y=-60, font="Roman Duplex"), {11: 60}, text=CREDITS[2], least=0.5)
    pts, mo, how = the_title(6, 150)
    s.pic(102, 2, f"The title: {how}", pts, mo, text="LETTER BLUE", names=("envelope",), least=0.5)
    s.dark(bar(104, 2), "end")


def steady(built: list[show.Cue]) -> None:
    """No size pulse on a frame replaced within a bar and a half (caught mid-pulse on the laser, as a dot)."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


SCORE = (_intro, _drop1, _break, _build, _drop2, _outro)


def score(lyrics: str | None = None) -> Score:
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    rows_ = [f"  {'line':10} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for onset, k, _ in getattr(cue, "lands", []):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:10} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {', '.join(cue.names) or 'its word'}")
    return "\n".join(rows_)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(icons.sheet(arg or "previews/letter-blue-icons.png", names=list(NEW)))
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
