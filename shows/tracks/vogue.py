"""VOGUE by Don Toliver (featuring Tame Impala and FKA twigs): a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/vogue.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/vogue-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 129.003 BPM, the first downbeat at 0.020 s, so bar n starts at 0.020 + 1.8604 n seconds. Measured on the
track: it is four-on-the-floor disco-house, not hip-hop, so the analyser's tempo is right this time. Averaged over
every bar with drums, the kick lands on all four beats (16th positions 0, 4, 8 and 12 of the bar), the open hat on
every off-beat (2, 6, 10, 14) and the clap is a little heavier on beats 2 and 4. Bar one is placed by the bass: it
drops out for exactly one bar before each big entry and comes back on the bar line at bars 9, 33, 55, 63 and 93
(and the hats go for the whole bridge, bars 48-62, and again at 87-92).

THE SONG, as whole bars (a dance record with a rapper on it; the page has no section headers):

    bars  0-4    intro: chopped, stuttering voices over a pad, no drums
    bars  5-7    the chop on beats 2 and 4 of each bar, the bass in
    bar   8      the bass out: the chopped question sung through, alone
    bars  9-16   THE HOOK (drums in): five sung lines, the longing one (will you ring me)
    bars 17-24   the rapped verse: a line a bar
    bars 25-32   the pre-hook: the beat stops on beat 3 of bars 25, 27 and 29 and a line comes out of each stop;
                 bar 31 falls silent, bar 32 shouts the boost and leaves beat 4 empty
    bars 33-47   DROP 2: the asks for time and for a dance, then four lines that end on the same phrase (another go)
    bars 48-62   THE BRIDGE (FKA twigs): no hats, long chords, six lines a two-bar phrase each; the bass out at 54
    bars 63-70   the hook again
    bars 71-78   the hook's second half, fuller, the dance asked for again
    bars 79-86   the dream: four lines, two bars each, the band at full stretch
    bars 87-92   breakdown: the bridge's words come back over no hats; the last line asks the hook's question
    bars 93-99   THE LAST DROP (the peak), then the song stops at 188 s

THE STORY the pictures tell: will they ring? A TELEPHONE is the lead object. In the intro it sits silent and a
question mark turns beside it; on every chop it buzzes; the hook rings it; in the verse it rings all day; it is left
off the hook as the second hook breaks off; and on the last line, the question asked one last time, it is PICKED
UP, with a heart (`the_phone`: never the same way twice). The ending answers the intro.

THE MOTIF: A MIRROR BALL (the dance the song keeps asking for). Small, white and slow in the intro; violet and cyan
with twelve rays when the hook comes in; red and white with sixteen rays, spinning hard, on drop 2; seen double in
blue and violet in the bridge; green and gold with twenty-four rays for the second hook's big half; the WHOLE
RAINBOW with thirty rays, out of a strobe riser and a blackout, at the peak; and over the title at the end.

THE REPEATED PHRASE: eight lines end on the same ask for another go. `again(k)` gives it eight treatments: one
finger up and the line's last word; the circling repeat arrows; the word seen double; a finger in fire with rays;
the arrows round a heart; the word riding the arrows; fingers in green; the arrows in gold, doubled.

Every other line gets the thing it names, whole on its first word: a map pin that lands, sunglasses for the shade,
a dizzy face, a heart, a spiral, a compass, a stopwatch for time, a runner for the hurry, a dancer and a figure
voguing for the dance, a rocket for the boost, two hands meeting, an arrow down, an eye that opens, a crescent
moon for the dream, the sun for tomorrow, a heart that cracks for the regret. Lines that swear get a picture or a
beam hit and no words (a hashed blocklist guards any word the show would pick).

COLOUR, a plan per section: cyan and white (the late night, waiting) for the intro; violet and cyan for the hook;
gold and white for the verse; gold and red for the pre-hook; red, violet and white for drop 2; violet with blue,
cyan and white glints for the bridge; green and white for the second hook, green and gold for its big half; red
and gold for the dream; white alone for the breakdown; THE WHOLE RAINBOW only from bar 93 (PEAK).

CREDITS: DON TOLIVER, then TAME IMPALA and FKA TWIGS, inside the last drop with beams between them, then the title
under the mirror ball, and dark as the song stops.

Where the words go was measured on the song: the lines' onsets from the harmonic part of the centred (mid minus
side) signal in the voice band, as energy and spectral flux per sixteenth on the grid. The intro chops, the
pre-hook's stops and the bridge are clear (to about a quarter of a beat); in the drops synths share the band, so a
line is anchored on the first clear onset of its phrase and is good to about half a beat.
`.venv/bin/python -m shows.tracks.vogue --slots --no-words` prints where each line lands without printing it.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, illustrate as il, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, MAGENTA, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "VOGUE (feat. Tame Impala & FKA Twigs)"
ARTIST = "Don Toliver, Tame Impala, FKA twigs"
CREDITS = ("DON TOLIVER", "TAME IMPALA", "FKA TWIGS")
AUDIO = "music/vogue.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "vogue-lyrics.txt"
DURATION = 187.907

BPM = 129.003
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.020                     # the first downbeat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (5, "intro: the chop"), (8, "intro: the question"), (9, "THE HOOK"), (17, "the verse"),
    (25, "pre-hook: the stops"), (33, "DROP 2"), (39, "drop 2: another go"), (48, "the bridge"), (55, "the bridge: bass back"),
    (63, "the hook again"), (71, "the hook: big half"), (79, "the dream"), (87, "breakdown"), (93, "THE LAST DROP: RAINBOW"),
    (95, "credits")]
DROPS = (9, 33, 63, 71, 93)                  # bars whose downbeat lands out of a blackout cue
PHONE_ANSWER_BEAT = 3                        # the first kick with room for a Program after the phone reveal
PEAK = 93                                    # the rainbow waits for this bar
BLACKOUT = 0.72                              # seconds of dark before a drop: about a beat and a half
SHORT_BLACKOUT = 0.4
WORD = "VOGUE"                               # the title, as it goes on the wall
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word, not spelt out here)
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3",
           "823299e0", "f8d1e574", "b52b0735"}
DULL = {"THE", "AND", "YOU", "YOUR", "WITH", "THAT", "THIS", "HAVE", "BEEN", "WANNA", "ABOUT", "EVER", "WHAT", "WHERE",
        "THINK", "THOUGHT", "SAID", "JUST", "CAN", "WOULD", "WOULDNT", "SOMEWHERE", "WHATEVER", "PLEASE", "HOPE", "KNOW"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
ONSETS = {
    "intro": [(1, 0.5, 6.0), (3, 2.0, 5.0), (5, 1.0, 8.0), (7, 1.0, 4.0), (8, 0.0, 4.0)],
    "hook": [(9, 0.0, 6.0), (11, 0.0, 6.0), (13, 0.0, 5.0), (15, 0.0, 4.0), (16, 0.0, 4.0)],
    "verse": [(n, 0.0, 4.0) for n in range(17, 25)],
    "pre": [(25, 3.5, 6.0), (27, 3.5, 6.0), (29, 3.5, 9.0)],
    "drop": [(33, 0.0, 6.0), (35, 0.0, 6.0), (37, 0.0, 4.0), (39, 0.0, 6.0), (41, 0.0, 6.0), (43, 0.0, 6.0), (45, 0.0, 7.0)],
    "bridge": [(n, 0.0, 7.0) for n in (49, 51, 53, 55, 57, 59)],
    "hook2": [(63, 0.0, 6.0), (65, 0.0, 6.0), (67, 0.0, 5.0), (69, 0.0, 4.0), (70, 0.0, 3.0),
              (71, 0.0, 6.0), (73, 0.0, 6.0), (75, 0.0, 6.0), (77, 0.0, 6.0)],
    "dream": [(79, 0.0, 7.0), (81, 0.0, 6.0), (83, 0.0, 6.0), (85, 0.0, 7.0)],
    "end": [(87, 2.5, 5.0), (88, 3.0, 6.0), (90, 2.0, 3.0), (91, 0.0, 6.0)],
}
# The asides (bracketed on the page), in its order: (bar, beat, the show's name for it)
ASIDES = [(25, 0.0, "aside verse"), (31, 3.0, "aside pre"), (34, 2.0, "aside drop 0"), (36, 2.0, "aside drop 1"),
          (44, 2.0, "aside drop 5"), (47, 0.0, "aside drop 6"), (78, 2.0, "aside hook2"), (82, 2.0, "aside dream")]
NAMES = {"intro": "intro", "hook": "hook", "verse": "verse", "pre": "pre", "drop": "drop", "bridge": "bridge",
         "hook2": "hook2", "dream": "dream", "end": "end"}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 2' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the order of the lyrics page (no section headers: its sung lines are dealt out in
    order to these line slots, its bracketed asides to the ad-lib slots)."""
    S, part = Slot, ("song", 0)
    out = [S(n + b / 4, d, "line", part, role=f"{NAMES[key]} {i}") for key, rows in ONSETS.items() for i, (n, b, d) in enumerate(rows)]
    out += [S(n + b / 4, 1, "adlib", part, role=role) for n, b, role in ASIDES]
    return sorted(out, key=lambda s: (s.kind == "adlib", s.bar))


def lyrics_source() -> str:
    """The pasted lyrics page at music/vogue-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':14} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:14} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int | None = None) -> str | None:
    """Word n of a line (clean, or None); n=None: its longest word of three letters or more that is not a dull one."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w)]
    if any(clean(w) is None for w in words):
        return None                                    # a line that swears keeps all its words off the wall
    if n is not None:
        return clean(words[n]) if words and -len(words) <= n < len(words) else None
    picks = [c for c in map(clean, words) if c and len(c) >= 3 and c not in DULL]
    return max(picks, key=len) if picks else None


# --- this song's pictures, registered in the shared kit (drawn like shows/icons.py: [(role, stroke)] in ±100) --------

_arc, _all = icons.arc, icons.arrange


def telephone(k: int = 0) -> list:
    """A desk telephone: 0 quiet on its cradle; 1 ringing (the handset jumps, ring marks either side); 2 ringing
    harder, the handset higher and tipped the other way; 3 off the hook (the handset hangs beside it on its cord);
    4 picked up (the handset lifted clear, its cord in a curl)."""
    k %= 5
    body = [[-74, -84], [74, -84], [58, -18], [-58, -18], [-74, -84]]
    dial = _arc(0, -50, 20, 20, 90, 450, 8)
    handset = [[-84, 0], [-84, 22], [-56, 34], [56, 34], [84, 22], [84, 0], [60, 0], [52, 16], [-52, 16], [-60, 0], [-84, 0]]
    out = [(0, body), (1, dial)]
    if k == 0:
        return out + [(0, handset)]
    if k in (1, 2):
        lift, tip = ((20, 7), (34, -9))[k - 1]
        marks = [(1, [[-96, 40 + 14 * j], [-112 - 6 * j, 52 + 18 * j]]) for j in range(k)]
        marks += [(1, [[96, 40 + 14 * j], [112 + 6 * j, 52 + 18 * j]]) for j in range(k)]
        return out + _all([(0, handset)], turn=tip, dy=lift) + marks
    if k == 3:
        hang = _all([(0, handset)], turn=90, scale=0.8, dx=112, dy=-52)
        return out + hang + [(1, [[60, -30], [72, -12], [82, -30], [94, -14]])]
    up = _all([(0, handset)], turn=-24, scale=0.9, dx=-6, dy=72)
    return out + up + [(1, [[44, -20], [54, 0], [40, 14], [52, 34], [40, 48]])]


def mirror_ball(k: int = 0) -> list:
    """A mirror ball on its string: facets marked by two rings of latitude and three of longitude that turn a step
    each time (it spins when the steps alternate); step 2 throws a glint off its shoulder."""
    k %= 3
    r, cy = 74, -10
    out = [(1, [[0, cy + r], [0, 100]]), (0, _arc(0, cy, r, r, 90, 450, 16))]
    for dy in (-30, 30):
        rx = math.sqrt(r * r - dy * dy)
        out.append((1, _arc(0, cy + dy, rx, 9, 180, 360, 6)))
    for i in range(3):
        a = math.radians(25 + 50 * i + 25 * (k % 2))
        out.append((1, _arc(0, cy, r * abs(math.cos(a)) * (1 if math.cos(a) >= 0 else -1), r, 270, 450, 6)))
    if k == 2:
        out += [(1, [[-64, 52], [-40, 52]]), (1, [[-52, 40], [-52, 64]])]
    return out


def _vogue_pose(head, neck, hip, le, lh, re, rh, lk, lf, rk, rf, back=None) -> dict:
    return {"head": head, "neck": neck, "hip": hip, "le": le, "lh": lh, "re": re, "rh": rh, "lk": lk, "lf": lf,
            "rk": rk, "rf": rf, "back": back or ((hip[0] + neck[0]) / 2, (hip[1] + neck[1]) / 2)}


VOGUE_POSES = (
    # hands framing the face, a hip thrown out
    _vogue_pose((0, 70), (0, 52), (8, -10), (-40, 58), (-22, 92), (38, 60), (24, 96), (-6, -52), (-20, -96), (26, -50), (18, -96)),
    # arms up in a diamond over the head, legs crossed
    _vogue_pose((0, 66), (0, 48), (0, -12), (-46, 78), (-6, 104), (46, 78), (6, 104), (6, -54), (18, -96), (-6, -54), (-18, -96)),
    # a hand on the hip, the other arm straight out to the side
    _vogue_pose((-4, 70), (0, 52), (0, -10), (-34, 10), (-12, -8), (50, 58), (94, 62), (-20, -52), (-38, -96), (16, -52), (22, -96)),
    # the dip: leaning right back, one arm flung over, one knee up
    _vogue_pose((-58, 36), (-40, 28), (8, -30), (-66, 54), (-92, 70), (-10, 50), (14, 84), (40, -50), (62, -92), (-4, -62), (-12, -96),
                back=(-16, -6)),
)


def voguer(k: int = 0) -> list:
    """A figure voguing, a new pose each step: hands framing the face; arms up in a diamond; a hand on the hip and
    an arm thrown out; the dip."""
    return il.figure(VOGUE_POSES[k % 4])


def moon(k: int = 0) -> list:
    """A crescent moon with two stars; the stars swap sizes (they twinkle when the steps alternate)."""
    crescent = _arc(0, 0, 70, 70, 40, 320, 12) + _arc(36, 0, 48.3, 48.3, 291.4, 68.6, 8)
    star = lambda x, y, s: [(1, [[x - s, y], [x + s, y]]), (1, [[x, y - s], [x, y + s]])]
    big, small = (16, 8) if k % 2 == 0 else (8, 16)
    return [(0, crescent)] + star(74, 62, big) + star(84, -58, small)


def sunglasses(k: int = 0) -> list:
    """A pair of sunglasses: 0 plain, 1 with a glint across each lens and a sparkle at the corner."""
    lens = [[-94, 22], [-14, 22], [-20, -22], [-42, -34], [-80, -30], [-94, 22]]
    out = [(0, lens), (0, [[-x, y] for x, y in lens]), (0, [[-14, 16], [0, 24], [14, 16]]),
           (0, [[-94, 22], [-100, 34]]), (0, [[94, 22], [100, 34]])]
    if k % 2:
        out += [(1, [[-70, 6], [-46, -16]]), (1, [[30, 6], [54, -16]]), (1, [[78, 50], [98, 50]]), (1, [[88, 40], [88, 60]])]
    return out


def repeat(k: int = 0) -> list:
    """Two arrows chasing each other round a circle (again, once more): a quarter turn on each step."""
    def head(a: float) -> list:
        x, y = 70 * math.cos(math.radians(a)), 70 * math.sin(math.radians(a))
        tx, ty = -math.sin(math.radians(a)), math.cos(math.radians(a))          # the way the arc runs (anticlockwise)
        nx, ny = math.cos(math.radians(a)), math.sin(math.radians(a))
        return [[x - 24 * tx + 14 * nx, y - 24 * ty + 14 * ny], [x, y], [x - 24 * tx - 14 * nx, y - 24 * ty - 14 * ny]]
    parts = [(0, _arc(0, 0, 70, 70, 20, 160, 8)), (1, head(160)), (0, _arc(0, 0, 70, 70, 200, 340, 8)), (1, head(340))]
    return _all(parts, turn=-45 * (k % 4))


PICTURES = {
    "telephone": icons.Icon(telephone, 5, {11: 60}, "a desk phone: quiet, ringing, ringing harder, off the hook, picked up"),
    "mirror_ball": icons.Icon(mirror_ball, 3, {6: 150}, "a mirror ball on its string whose facets turn a step each time; glints; spins"),
    "voguer": icons.Icon(voguer, 4, {11: 60}, "a figure voguing: hands framing the face, arms in a diamond, hand on hip, the dip"),
    "moon": icons.Icon(moon, 2, {11: 50}, "a crescent moon with two stars that twinkle"),
    "sunglasses": icons.Icon(sunglasses, 2, {11: 60}, "sunglasses, then a glint across the lenses"),
    "repeat": icons.Icon(repeat, 4, {6: 160}, "two arrows chasing each other round a circle (again); spins"),
}
icons.add(PICTURES, {"telephone": (2, {"story", "love", "tech"}), "mirror_ball": (4, {"party", "dance"}),
                     "voguer": (4, {"party", "dance", "story"}), "moon": (1, {"calm", "dream", "night"}),
                     "sunglasses": (3, {"party", "cool"}), "repeat": (3, {"party", "time"})})

SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture from the shared kit (this song's are registered there too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def sheet(path: str, tile: int = 230) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, tile, 6, list(PICTURES))


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(text: str, room: int, colors=("yellow", "red"), gap: float = 22, height: float = 180) -> list[list[int]]:
    """A word seen double: a sharp copy and a rougher ghost of it in another colour, out of register."""
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=285 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 2.2, back=motion.hard_fit(front, room - len(front)))


def ball(k: int, colors: tuple, size: float, rays: int = 0, ray_colors=("white",), inner: float = 0, each: bool = False) -> list[list[int]]:
    """The motif: the mirror ball, and round it `rays` beams thrown off it, the colours taking turns."""
    out = P("mirror_ball", k, colors, size, each=each)
    if rays:
        out += motion.radial(rays, ray_colors, 335, inner or size * 1.15, turn=7)
    return out


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
HOT = ((9, 25), (33, 48), (63, 87), (93, 95))  # the parts with drums at full stretch: bars [first, last)
WARP = 110                                   # the least warp a picture that only warps gets
MARGIN = 4                                   # points of a frame's room left spare: a little slack on every send


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing here is timed by blanked waits inside a frame. A frame is thinned to the room the wire
    has since the cue before; one with no room at all is left out and noted in `missed`."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.turns = 0

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int | None = None) -> str | None:
        """A word from the line sung at `role` (see key_word), or None (no page, or a line that stays off the wall)."""
        return key_word(self.said(role), n)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = self.room(at) - MARGIN
        if motion_ and set(motion_) <= {11}:
            motion_ = {11: max(WARP, motion_.get(11, 0))}      # a picture that only warps warps hard enough to be seen moving
            if text is None and any(a <= n < b for a, b in HOT):  # and in a hot part it drifts across or up and down too
                self.turns += 1
                motion_ = {**motion_, **({9: 140}, {10: 140})[self.turns % 2]}
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not. In a hot
        part every other step of a long list goes dark: the beams flicker on the beat as well as move."""
        if any(a <= n < b for a, b in HOT) and len(specs) >= 6 and motion.OFF not in specs:
            specs = motion.strobe(specs, 2)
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

    def slam(self, n: float, label: str, points, motion_=None, dark: float | None = None, beat: float = 0) -> show.Cue:
        """motion.Score.slam (one frame, dark first, whole on bar n + beat), keeping MARGIN points of the room spare."""
        at = bar(n, beat)
        room = self.room(at) - MARGIN
        points = motion.hard_fit(points, room)
        most = (room - len(points)) / WIRE
        dark = min(self.blackout, most) if dark is None else min(dark, most)
        return self.paced(label, [(at - len(points) / WIRE, points)], motion_, dark)

    def hit(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT, **tags) -> show.Cue:
        """The look on a downbeat that the music drops into: a blackout cue and then the frame where there is time
        for both, else one frame that is dark first (a dark lead before a single shape is fine on the projector)."""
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

    def strike(self, n: int, label: str, specs: list[tuple], role: str | None = None) -> None:
        """Open with a mirror burst, then let the drawings answer it."""
        self.dark(bar(n, -2.4), f"blackout before bar {n}")
        if cue := self.lit(n, label, specs, 2):
            cue.role = role


def the_phone(s: Score, n: float, beat: float, k: int, role: str | None, colors: tuple, size: float = 230) -> None:
    """The lead object, a different way each time the song asks whether they will ring."""
    how = [
        (lambda: P("telephone", 0, colors, size, x=-60) + P("question", 0, ("white",), 120, x=190, y=40), {11: 40},
         "the telephone, silent, a question mark beside it", ("telephone", "question")),
        (lambda: P("telephone", 1, colors, size), {11: 120}, "the telephone rings, its handset jumping", ("telephone",)),
        (lambda: P("telephone", 2, colors, size), {11: 170}, "it rings harder", ("telephone",)),
        (lambda: P("telephone", 1, colors, size * 0.62, x=-190, y=60) + P("telephone", 2, colors[::-1], size * 0.62, x=190, y=-60),
         {11: 150}, "two telephones ringing at once", ("telephone", "telephone")),
        (lambda: P("telephone", 3, colors, size), {11: 90}, "the telephone left off the hook, the handset hanging", ("telephone",)),
        (lambda: P("telephone", 2, colors, size) + motion.rays_round(8, colors[1], 250, 330), {11: 150},
         "the telephone ringing in a ring of rays", ("telephone",)),
        (lambda: P("telephone", 4, colors, size * 0.9, x=-70) + P("heart", 1, ("red",), 110, x=210, y=60), {11: 50},
         "PICKED UP at last: the handset lifted, a heart beside it", ("telephone", "heart")),
    ]
    build, motion_, what, names = how[k]
    s.pic(n, beat, f"The telephone: {what}", build(), motion_, role=role, names=names)


def again(s: Score, n: float, beat: float, k: int, role: str, hue: tuple, scheme: str) -> None:
    """The ask for another go that ends eight lines: never the same way twice. The line's last word comes from the
    page at run time (none without one)."""
    said = s.key(role, -1)
    room = s.room(bar(n, beat))
    k %= 8
    if k == 0:
        pts, mo, what, names = P("fingers", 0, hue, 120, y=170) + (word(said, scheme, min(70, room - 30), 150, 280, y=-110) if said else []), {11: 60}, \
            "one finger up over its last word", ("fingers",)
    elif k == 1:
        pts, mo, what, names = P("repeat", 0, hue, 240), {6: 170}, "the repeat arrows, chasing round", ("repeat",)
    elif k == 2 and said:
        pts, mo, what, names = seen_double(said, min(130, room), hue, 18, 170), {11: 60}, "its last word seen double", ("double vision",)
    elif k == 2:
        pts, mo, what, names = icons.double_vision(P("fingers", 0, ("white",), 210), 20, hue), {11: 60}, "a finger seen double", ("fingers",)
    elif k == 3:
        pts, mo, what, names = P("fingers", 0, hue, 220) + motion.rays_round(8, hue[1], 250, 330), {11: 110}, "a finger up in a ring of rays", ("fingers",)
    elif k == 4:
        pts, mo, what, names = P("repeat", 1, hue, 260) + P("heart", 0, ("red",), 80), {6: 150}, "the arrows chasing round a heart", ("repeat", "heart")
    elif k == 5 and said:
        pts, mo, what, names = P("repeat", 2, hue, 110, y=170) + word(said, scheme, min(66, room - 34), 150, 280, y=-110), {11: 90}, \
            "the arrows over its last word", ("repeat",)
    elif k == 5:
        pts, mo, what, names = P("repeat", 2, hue, 250), {6: 200}, "the arrows, spinning hard", ("repeat",)
    elif k == 6:
        pts, mo, what, names = P("fingers", 0, hue, 150, x=-150) + P("fingers", 0, hue[::-1], 150, x=150), {11: 140}, "two fingers up, side by side", ("fingers", "fingers")
    else:
        pts, mo, what, names = icons.double_vision(P("repeat", 3, ("white",), 230), 18, hue), {6: 180}, "the arrows doubled", ("repeat",)
    s.pic(n, beat, f"Another go ({k + 1} of 8): {what}", pts, mo, role=role, names=names, text=said if "word" in what else None)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-8: the chops over a pad. Cyan and white. A beam turning; the telephone, silent, a question mark beside
    it; two beams crossing; the mirror ball, small and white, then a glint off it; on every chop (beats 2 and 4,
    bars 5-6) the phone buzzes; a heart for the question; the question's last word under a couple."""
    m = motion
    ice = ("cyan", "white")
    s.dark(-1.2, "dark")
    s.beams(0, "Intro: ONE cyan beam, then two, turning and scanning", busy(m.twin(CYAN, WHITE, 1), "twist")[:8], 4)
    the_phone(s, 1, 0.5, 0, "intro 0", ice)
    s.lit(2, "Intro: a fan thrown side to side, cyan and white, flickering", m.strobe(busy(m.fan_scan(CYAN, WHITE, 0))[:8], 3), 4)
    s.pic(3, 2.0, "Intro, line 2: a question mark, turning like a coin", P("question", 0, ice, 230), {8: 160}, role="intro 1", names=("question",))
    s.pic(4, 0.0, "Intro: the MIRROR BALL, small and white, turning", ball(0, ("white", "cyan"), 120), {6: 140}, names=("mirror ball",))
    s.pic(4, 2.5, "Intro: the mirror ball catches the light: a glint", ball(2, ("white", "cyan"), 140), {6: 150}, names=("mirror ball",))
    for i, (n, beat) in enumerate(((5, 1.0), (5, 3.0), (6, 1.0), (6, 3.0))):
        s.pic(n, beat, f"Intro, the chop: the telephone buzzes ({i + 1} of 4)", P("telephone", 1 + i % 2, (ice, ice[::-1])[i % 2], 200 + 12 * i),
              {11: 110 + 20 * i}, role="intro 2", names=("telephone",))
    s.pic(7, 1.0, "Intro, line 4: a heart, beating", P("heart", 1, ("cyan", "white"), 230), {11: 40}, role="intro 3", names=("heart",))
    last = s.key("intro 4", -1)
    if last:
        s.pic(8, 0.0, "Intro, line 5: its last word under two figures, hand in hand (Futural, cyan)",
              P("couple", 0, ice, 95, y=185) + word(last, "cyan", 70, 180, 280, y=-110), {11: 60}, role="intro 4", names=("couple",), text=last)
    else:
        s.pic(8, 0.0, "Intro, line 5: two figures, hand in hand, turning like a coin", P("couple", 0, ice, 240), {8: 150}, role="intro 4", names=("couple",))


def _hook(s: Score) -> None:
    """Bars 9-16: the hook, the drums in. A violet and cyan mirror burst on the downbeat, the phone ringing and
    the mirror ball spinning twelve rays. A moon for the dream and the sun for tomorrow; a heart that cracks;
    a couple; the phone again, harder."""
    m = motion
    v = ("purple", "cyan")
    s.strike(9, "THE HOOK: a white mirror star breaks into violet rings",
             [spec(m.STAR_RING, "arcs", color=WHITE, zoom=225), *m.tunnel(VIOLET, CYAN, 1)[:3]], "hook 0")
    the_phone(s, 9, 2.5, 1, "hook 0", v)
    s.pic(9, 5, "THE HOOK: the MIRROR BALL, violet and cyan, twelve beams thrown off it, spinning",
          ball(1, v, 130, 12, ("purple", "cyan")), {6: 200}, names=("mirror ball",), least=0.45)
    s.pic(11, 0.0, "Hook, line 2: a crescent moon (the dream)", P("moon", 0, v, 230), {11: 50}, role="hook 1", names=("moon",))
    said = s.key("hook 1")
    if said:
        s.pic(11, 2.5, "Hook, line 2: the sun coming up over its longest word (Futural, dusk)", P("sun", 0, ("yellow", "red"), 85, y=190) +
              word(said, "dusk", 52, 150, 300, y=-110), {11: 70}, role="hook 1", names=("sun",), text=said)
    else:
        s.pic(11, 2.5, "Hook, line 2: the sun coming up, turning", P("sun", 0, ("yellow", "red"), 240), {6: 140}, role="hook 1", names=("sun",))
    s.lit(12, "Hook: petals opening and closing, violet and cyan", busy(m.bloom(VIOLET, CYAN, 0), "twist")[:8], 3, beat=1)
    s.pic(13, 0.0, "Hook, line 3: a heart", P("heart", 0, ("purple", "white"), 220), {11: 40}, role="hook 2", names=("heart",))
    s.pic(13, 2.0, "Hook, line 3: the heart cracks", P("heart", 2, ("purple", "white"), 250), {11: 90}, role="hook 2", names=("cracked heart",))
    s.lit(14, "Hook: rings rushing out, cyan and violet", busy(m.tunnel(CYAN, VIOLET, 0), "twist")[:8], 3.5, beat=0.5)
    s.pic(15, 0.0, "Hook, line 4: two people, hand in hand, turning like a coin", P("couple", 0, v, 250), {8: 160}, role="hook 3", names=("couple",))
    s.pic(15, 2.0, "Hook, line 4: they twirl", P("couple", 1, ("cyan", "purple"), 260), {8: 175}, role="hook 3", names=("couple",))
    the_phone(s, 16, 0.0, 2, "hook 4", ("cyan", "purple"))
    s.lit(16, "Hook: gates rush past, violet and white", busy(m.gate_rush(VIOLET, WHITE, 0), "twist")[:8], 1.5, beat=2.5)


def _verse(s: Score) -> None:
    """Bars 17-24: the rapped verse, a line a bar. Gold and white. A picture on each line's first word, and on its
    second half either the picture's next step or beams: a dizzy face; a map pin that lands; sunglasses (a line
    that swears: no words); a comic-book burst (another: no words); the phone ringing, then two at once; a heart;
    a spiral; a compass, lost."""
    m = motion
    g = ("yellow", "white")
    s.pic(17, 0, "Verse, line 1: a dizzy face, spinning", P("dizzy", 0, g, 230), {6: 160}, role="verse 0", names=("dizzy",))
    s.lit(17, "Verse: a rotor blade on the sixteenths, gold", busy(m.sweep(GOLD, WHITE, 0), "twist")[:8], 1.5, beat=2.5)
    s.pic(18, 0, "Verse, line 2: a map pin comes down", P("pin", 1, g, 230), {11: 60}, role="verse 1", names=("pin",))
    s.pic(18, 2, "Verse, line 2: it lands", P("pin", 0, ("white", "yellow"), 250), {11: 90}, role="verse 1", names=("pin",))
    s.pic(19, 0, "Verse, line 3: sunglasses (no words)", P("sunglasses", 0, g, 230), {11: 60}, role="verse 2", names=("sunglasses",))
    s.pic(19, 2, "Verse, line 3: a glint off the lenses", P("sunglasses", 1, ("white", "yellow"), 250), {11: 120}, role="verse 2", names=("sunglasses",))
    s.pic(20, 0, "Verse, line 4: a comic-book burst (no words)", P("shock", 1, ("yellow", "red"), 270), {6: 170}, role="verse 3", names=("shock",))
    s.lit(20, "Verse: a cross clicking round, gold and white", busy(m.cross_click(GOLD, WHITE, 0))[:8], 1.5, beat=2.5)
    the_phone(s, 21, 0, 1, "verse 4", g, 220)
    the_phone(s, 21, 2, 3, "verse 4", ("white", "yellow"), 220)
    s.pic(22, 0, "Verse, line 6: a heart, beating", P("heart", 1, ("red", "yellow"), 240), {11: 40}, role="verse 5", names=("heart",))
    s.lit(22, "Verse: curtains of beams scanning, gold", busy(m.curtain(GOLD, WHITE, 0), "flip")[:8], 1.5, beat=2.5)
    s.pic(23, 0, "Verse, line 7: a spiral, spinning fast", P("spiral", 0, g, 240), {6: 200}, role="verse 6", names=("spiral",))
    s.lit(23, "Verse: pinwheels, gold and white", busy(m.pinwheel(GOLD, WHITE, 0), "twist")[:8], 1.5, beat=2.5)
    s.pic(24, 0, "Verse, line 8: a compass, its needle swinging: lost", P("compass", 0, g, 240), {6: 170}, role="verse 7", names=("compass",))
    s.pic(24, 2, "Verse, line 8: the needle swings round", P("compass", 2, ("white", "yellow"), 250), {6: 190}, role="verse 7", names=("compass",))


def _pre(s: Score) -> None:
    """Bars 25-32: the pre-hook. Gold and red. The beat stops on beat 3 of bars 25, 27 and 29: each line's picture
    comes out of the dark of the stop (a stopwatch; a runner; a dancer) and moves on its second half; bar 31 is
    silent but for a gold beam strobing faster and faster; a heart on the aside; the boost a rocket; dark on the
    empty last beat before the drop."""
    m = motion
    gr = ("yellow", "red")
    the_phone(s, 25, 0, 1, "aside verse", ("red", "yellow"), 200)

    def stop(n: int, label: str, points, motion_, role: str, names: tuple) -> None:
        """A line's picture out of the dark of a stop: one frame, dark first, whole on beat 3.5 (motion.Score.slam)."""
        cue = s.slam(n, label, points, motion_, beat=3.5)
        cue.role, cue.names, cue.lands = role, names, [(bar(n, 3.5), len(cue.points) - 1, "whole")]

    stop(25, "Pre-hook, line 1: a stopwatch, out of the dark of the stop", P("stopwatch", 0, gr, 230), {11: 40}, "pre 0", ("stopwatch",))
    s.pic(26, 1.5, "Pre-hook, line 1: its hand jumps round", P("stopwatch", 1, gr, 250), {11: 60}, role="pre 0", names=("stopwatch",))
    s.lit(27, "Pre-hook: steps and zigzags running, gold and red", busy(m.ladder(GOLD, RED, 0))[:8], 2)
    stop(27, "Pre-hook, line 2: a runner, out of the dark of the stop", P("runner", 0, gr, 240), {9: 170}, "pre 1", ("runner",))
    s.pic(28, 1.5, "Pre-hook, line 2: the runner's other stride", P("runner", 1, ("red", "yellow"), 240), {9: 190}, role="pre 1", names=("runner",))
    s.lit(29, "Pre-hook: gates rush past, gold and red", busy(m.gate_rush(GOLD, RED, 1), "twist")[:8], 2)
    stop(29, "Pre-hook, line 3: a dancer throws an arm up, out of the dark of the stop", P("dancer", 0, gr, 240), {11: 60}, "pre 2", ("dancer",))
    s.pic(30, 2.0, "Pre-hook, line 3: the jump", P("dancer", 3, ("white", "red"), 270), {11: 150}, role="pre 2", names=("dancer",))
    s.rise(31, "The silent bar: one gold beam strobing faster and faster", lambda i: spec(m.LINE, color=(GOLD, RED)[i % 2], rotate=150), 2.5, 0.3, 0.1, beat=0.5)
    s.pic(31, 3.0, "Pre-hook, the aside: a heart, beating hard", P("heart", 1, ("red", "white"), 250), {11: 90}, role="aside pre", names=("heart",))
    s.pic(32, 0.5, "Pre-hook, the shout: a rocket, its flame flaring, tumbling", P("rocket", 1, ("white", "red"), 260), {7: 160, 8: 230},
          role="aside pre", names=("rocket",))


def _drop2(s: Score) -> None:
    """Bars 33-47: drop 2. Red, violet and white. The mirror ball with sixteen rays, spinning hard; a stopwatch; a
    runner and an arrow for the hurry; a figure voguing on a runway of light, a pose every beat and a half; then
    the four lines that end on another go, each with its subject on its first word and the ask (`again`) on the
    next bar: a dancer crouched to jump; hands meeting; an arrow down; the figure dips; the boost a rocket again."""
    m = motion
    rv = ("red", "purple")
    RUNWAY = motion.sheets((-300, 300), "red")             # a floor and a ceiling of light: the runway
    s.strike(33, "DROP 2: white mirror facets snap into a red lattice",
             [spec(m.DIAMOND, color=WHITE, zoom=235), *m.lattice(RED, WHITE, 1)[:3]], "drop 0")
    s.pic(33, 2.0, "Drop 2, line 1: a stopwatch, spinning", P("stopwatch", 2, ("red", "white"), 240), {6: 180}, role="drop 0", names=("stopwatch",))
    s.pic(33, 5, "DROP 2: the MIRROR BALL, red and white, sixteen beams thrown off it, spinning hard",
          ball(0, ("white", "red"), 120, 16, ("red", "white")), {6: 230}, names=("mirror ball",), least=0.45)
    s.pic(35, 0.0, "Drop 2, line 2: a runner, flat out across", P("runner", 0, rv, 240) + RUNWAY, {9: 190}, role="drop 1", names=("runner",))
    s.pic(35, 2.0, "Drop 2, line 2: the other stride", P("runner", 1, ("white", "red"), 250) + RUNWAY, {9: 210}, role="drop 1", names=("runner",))
    s.lit(36, "Drop 2: four stars on the sixteenths, red and violet", busy(m.star_chase(RED, VIOLET, 1), "twist")[:8], 2, beat=0.5)
    s.pic(36, 2.5, "Drop 2, the aside: an arrow, jumping forward", P("arrow", 0, ("white", "red"), 250) + motion.sheets((-260, 260), "purple"),
          {10: 0, 11: 90}, role="aside drop 1", names=("arrow",))
    s.pic(37, 0.0, "Drop 2, line 3: a figure voguing: hands framing the face", P("voguer", 0, rv, 250) + RUNWAY, {11: 60}, role="drop 2", names=("voguer",))
    s.pic(37, 1.5, "Drop 2, line 3: arms up in a diamond", P("voguer", 1, ("purple", "red"), 250) + RUNWAY, {11: 80}, role="drop 2", names=("voguer",))
    s.pic(37, 3.0, "Drop 2, line 3: a hand on the hip, an arm out", P("voguer", 2, ("white", "red"), 250) + RUNWAY, {11: 100}, role="drop 2", names=("voguer",))
    s.lit(38, "Drop 2: curtains of beams scanning, red and violet", busy(m.curtain(RED, VIOLET, 0), "flip")[:8], 2.5, beat=1.5)
    s.pic(39, 0.0, "Drop 2, line 4: a dancer, crouched to jump", P("dancer", 2, rv, 240), {11: 110}, role="drop 3", names=("dancer",))
    s.pic(39, 2.0, "Drop 2, line 4: the jump", P("dancer", 3, ("white", "purple"), 270), {11: 150}, role="drop 3", names=("dancer",))
    again(s, 40, 0.0, 0, "drop 3", ("white", "red"), "red")
    s.lit(40, "Drop 2: a cross clicking round, red and white", busy(m.cross_click(RED, WHITE, 1))[:8], 1.5, beat=2.5)
    s.pic(41, 0.0, "Drop 2, line 5: two hands reach for each other", P("touch", 1, rv, 260), {11: 36}, role="drop 4", names=("touch",))
    s.pic(41, 2.0, "Drop 2, line 5: they meet, a spark", P("touch", 3, ("white", "red"), 270), {11: 60}, role="drop 4", names=("touch",))
    again(s, 42, 0.0, 1, "drop 4", ("red", "purple"), "red")
    s.lit(42, "Drop 2: the scissor opens and closes, red and white", busy(m.scissor(RED, WHITE, 1), "flip")[:8], 1.5, beat=2.5)
    s.pic(43, 0.0, "Drop 2, line 6: an arrow pointing down, a floor of light under it", P("arrow", 1, ("purple", "white"), 230, turn=-90, y=40) +
          motion.sheets((-290,), "red") + motion.rays_round(6, "purple", 250, 330), {10: 0, 11: 110}, role="drop 5", names=("arrow down",))
    again(s, 44, 0.0, 2, "drop 5", ("purple", "red"), "violet")
    s.pic(44, 2.5, "Drop 2, the aside: a heart, beating", P("heart", 1, ("red", "purple"), 240), {11: 60}, role="aside drop 5", names=("heart",))
    s.pic(45, 0.0, "Drop 2, line 7: the figure dips, all the way back", P("voguer", 3, ("white", "purple"), 260) + RUNWAY, {11: 90}, role="drop 6", names=("voguer",))
    s.lit(45, "Drop 2: the star strobes at a third of a beat, red and white", m.star_strobe(RED, WHITE, 1)[:8], 1.5, beat=2.5)
    again(s, 46, 0.0, 3, "drop 6", ("yellow", "red"), "fire")
    s.lit(46, "Drop 2: pinwheels, violet and red", busy(m.pinwheel(VIOLET, RED, 1), "twist")[:8], 1.5, beat=2.5)
    s.pic(47, 0.0, "Drop 2, the aside and its shout: a rocket, tumbling", P("rocket", 1, ("red", "white"), 270), {7: 160, 8: 230},
          role="aside drop 6", names=("rocket",))
    s.lit(47, "Drop 2: thinning out before the bridge, a step a beat", m.take_away(VIOLET, WHITE), 2, beat=2.5)


def _bridge(s: Score) -> None:
    """Bars 48-62: the bridge (FKA twigs). Blue and violet; no hats, long chords, a line every two bars. Slow,
    moving beams under every line; an eye that watches and looks away; a heart that cracks and falls in two; the
    line's longest word, drifting; the mirror ball seen double when the bass comes back; the eye again; a
    heartbeat that goes flat; question marks; a riser into the hook."""
    m = motion
    bv = ("blue", "purple")
    s.lit(48, "Bridge: the woven lattice, blue and white, flipping", busy(m.weave(BLUE, WHITE, 1), "flip")[:8], 4, beat=0.5)
    s.pic(49, 0.0, "Bridge, line 1: an eye", P("eye", 0, bv, 250), {11: 150}, role="bridge 0", names=("eye",))
    s.lit(49, "Bridge: petals opening and closing, violet and cyan", busy(m.bloom(VIOLET, CYAN, 1), "twist")[:8], 4, beat=2.5)
    s.pic(50, 2.0, "Bridge, line 1: the eye looks away", P("eye", 1, ("purple", "blue"), 260), {11: 150}, role="bridge 0", names=("eye",))
    s.pic(51, 0.0, "Bridge, line 2: a heart, cracked", P("heart", 2, bv, 240), {11: 60}, role="bridge 1", names=("cracked heart",))
    s.lit(51, "Bridge: rings rushing out, cyan and violet", busy(m.tunnel(CYAN, VIOLET, 0), "twist")[:8], 4, beat=2.5)
    s.pic(52, 1.0, "Bridge, line 2: the heart falls in two", P("heart", 3, ("purple", "white"), 250), {11: 110}, role="bridge 1", names=("broken heart",))
    said = s.key("bridge 2")
    if said:
        s.pic(53, 0.0, "Bridge, line 3: its longest word, drifting (Futural, royal)", word(said, "royal", 100, 180), {11: 120}, role="bridge 2", text=said)
    else:
        s.pic(53, 0.0, "Bridge, line 3: an eye, half shut", P("eye", 3, bv, 250), {11: 120}, role="bridge 2", names=("eye",))
    s.lit(53, "Bridge: an orbit, violet and white", busy(m.orbit(VIOLET, WHITE, 0))[:8], 4, beat=2.5)
    s.hit(55, "THE BASS COMES BACK: the MIRROR BALL seen double, blue and violet, out of register",
          icons.double_vision(ball(1, ("white",), 115), 16, ("blue", "purple"), rise=10, back=motion.hard_fit(ball(1, ("white",), 115), 40)) +
          m.radial(8, ("blue",), 335, 190), {6: 140}, blackout=SHORT_BLACKOUT, role="bridge 3", names=("mirror ball", "double vision"))
    s.lit(55, "Bridge: the lattice chase, violet and white", busy(m.lattice(VIOLET, WHITE, 2))[:8], 2, beat=2.5)
    s.pic(56, 0.0, "Bridge, line 4: the eye again, violet, looking about", P("eye", 2, ("purple", "white"), 260), {11: 150}, role="bridge 3", names=("eye",))
    s.lit(56, "Bridge: a fan thrown side to side, cyan and violet", busy(m.fan_scan(CYAN, VIOLET, 1))[:8], 1.5, beat=2.5)
    s.pic(57, 0.0, "Bridge, line 5: a heartbeat on the monitor", P("ecg", 1, ("blue", "white"), 300, steps=3), {11: 40}, role="bridge 4", names=("ecg",))
    s.lit(57, "Bridge: the woven lattice, violet and white, flipping", busy(m.weave(VIOLET, WHITE, 0), "flip")[:8], 1.5, beat=2.5)
    s.pic(58, 0.0, "Bridge, line 5: the trace goes flat", P("ecg", 2, ("purple", "white"), 300, steps=3), {11: 60}, role="bridge 4", names=("ecg flat",))
    s.lit(58, "Bridge: curtains of beams, violet and cyan", busy(m.curtain(VIOLET, CYAN, 1), "flip")[:8], 2, beat=2.5)
    s.pic(59, 0.0, "Bridge, line 6: a question mark, turning like a coin", P("question", 1, bv, 240), {8: 160}, role="bridge 5", names=("question",))
    s.lit(59, "Bridge: four rings, white and violet, pumping", busy(m.iris(WHITE, VIOLET, 0))[:8], 2, beat=2.5)
    s.pic(60, 1.0, "Bridge: two question marks, tipping", P("question", 2, ("blue", "white"), 180, x=-140) + P("question", 3, ("purple", "white"), 180, x=140),
          {11: 120}, names=("question", "question"))
    s.lit(61, "Bridge: the star strobes, cyan and violet", m.star_strobe(CYAN, VIOLET, 0)[:8], 2)
    s.rise(62, "Riser: a green star strobing faster and faster", lambda i: spec(m.STAR12, color=(GREEN, WHITE)[i % 2], rotate=200, zoom=220),
           2.5, 0.3, 0.1, beat=0.5)


def _hook2(s: Score) -> None:
    """Bars 63-78: the hook again, green and white, then its big half in green and gold: the phone rings in rays out
    of the dark; a moon; the sun; a heart cracks and falls; three friends and the couple; the phone left off the
    hook as the line breaks off; then the mirror ball with twenty-four rays, two phones ringing at once, the figure
    voguing, the ask for another go twice."""
    m = motion
    gw = ("green", "white")
    gg = ("green", "yellow")
    s.hit(63, "THE HOOK AGAIN: the telephone ringing in a ring of green rays", P("telephone", 2, gw, 220) + m.rays_round(10, "green", 255, 335),
          {11: 150}, role="hook2 0", names=("telephone",))
    s.lit(63, "Hook bass answer: a white bell opens into green ripples",
          [spec(m.STAR8, color=WHITE, zoom=235), *m.tunnel(GREEN, WHITE, 1)[:3]], 2, beat=PHONE_ANSWER_BEAT)
    s.lit(64, "Hook again: rings rushing out, green", busy(m.tunnel(GREEN, WHITE, 0), "twist")[:8], 3, beat=1)
    s.pic(65, 0.0, "Hook again, line 2: the moon, its stars twinkling", P("moon", 1, gw, 240), {11: 60}, role="hook2 1", names=("moon",))
    s.pic(65, 2.0, "Hook again, line 2: the sun, rays lengthening", P("sun", 1, ("yellow", "green"), 250), {6: 150}, role="hook2 1", names=("sun",))
    s.lit(66, "Hook again: a fan thrown side to side, green and white", busy(m.fan_scan(GREEN, WHITE, 1))[:8], 3.5, beat=0.5)
    s.pic(67, 0.0, "Hook again, line 3: a heart, cracked", P("heart", 2, gw, 240), {11: 60}, role="hook2 2", names=("cracked heart",))
    s.pic(67, 2.0, "Hook again, line 3: it falls in two", P("heart", 3, ("white", "green"), 260), {11: 110}, role="hook2 2", names=("broken heart",))
    s.lit(68, "Hook again: the scissor, green and white", busy(m.scissor(GREEN, WHITE, 1), "flip")[:8], 3.5, beat=0.5)
    s.pic(69, 0.0, "Hook again, line 4: three friends, taking turns to wave", P("people", 0, gw, 250), {11: 40}, role="hook2 3", names=("people",))
    s.pic(69, 2.0, "Hook again, line 4: the couple twirls", P("couple", 1, ("green", "white"), 260), {8: 175}, role="hook2 3", names=("couple",))
    the_phone(s, 70, 0.0, 4, "hook2 4", gw)
    s.strike(71, "THE BIG HALF: a gold mirror flare opens into crossing green beams",
             [spec(m.SUN, "arcs", color=GOLD, zoom=235), *m.scissor(GREEN, GOLD, 1)[:3]], "hook2 5")
    the_phone(s, 71, 2.5, 3, "hook2 5", gg, 220)
    s.pic(71, 5, "THE BIG HALF: the MIRROR BALL, green and gold, twenty-four beams thrown off it, spinning",
          art.fit_point_budget(ball(1, gg, 125, 24, ("green", "yellow")), 80), {6: 215}, names=("mirror ball",), least=0.6)
    s.pic(73, 0.0, "Big half, line 7: a figure voguing: arms up in a diamond", P("voguer", 1, gg, 250), {11: 60}, role="hook2 6", names=("voguer",))
    s.pic(73, 1.5, "Big half, line 7: a hand on the hip", P("voguer", 2, ("yellow", "green"), 250), {11: 80}, role="hook2 6", names=("voguer",))
    s.pic(73, 3.0, "Big half, line 7: hands framing the face", P("voguer", 0, ("white", "green"), 260), {11: 100}, role="hook2 6", names=("voguer",))
    s.lit(74, "Big half: gates rush past, green and gold", busy(m.gate_rush(GREEN, GOLD, 0), "twist")[:8], 2.5, beat=1.5)
    again(s, 75, 0.0, 4, "hook2 7", ("green", "yellow"), "lime")
    s.lit(75, "Big half: curtains of beams, green and gold", busy(m.curtain(GREEN, GOLD, 1), "flip")[:8], 2, beat=2.5)
    s.lit(76, "Big half: pinwheels, green and gold", busy(m.pinwheel(GREEN, GOLD, 0), "twist")[:8], 3, beat=1)
    s.pic(77, 0.0, "Big half, line 9: two hands, reaching", P("hands", 0, gg, 270), {11: 200}, role="hook2 8", names=("hands",))
    again(s, 78, 0.0, 5, "hook2 8", ("yellow", "green"), "gold")
    s.pic(78, 1.5, "Big half, the aside: the telephone, ringing", P("telephone", 1, ("yellow", "white"), 230), {11: 150}, role="aside hook2",
          names=("telephone",))


def _dream(s: Score) -> None:
    """Bars 79-86: the dream, red and gold, the band at full stretch: the moon over the line's longest word; a heart
    that falls in two; sparkles on the aside; the ask for another go twice more; the couple dancing; beams on the
    half bars between."""
    m = motion
    rg = ("red", "yellow")
    said = s.key("dream 0")
    if said:
        s.pic(79, 0.0, "Dream, line 1: the moon over its longest word (Futural, fire)", P("moon", 0, rg, 85, y=190) +
              word(said, "fire", 48, 150, 300, y=-110), {11: 90}, role="dream 0", names=("moon",), text=said)
    else:
        s.pic(79, 0.0, "Dream, line 1: the moon, red and gold", P("moon", 0, rg, 250), {11: 90}, role="dream 0", names=("moon",))
    s.lit(79, "Dream: rings rushing out, red and gold", busy(m.tunnel(RED, GOLD, 1), "twist")[:8], 2, beat=2.5)
    s.lit(80, "Dream: the lattice, gold and red", busy(m.lattice(GOLD, RED, 0))[:8], 3, beat=1)
    s.pic(81, 0.0, "Dream, line 2: a heart, cracking", P("heart", 2, rg, 240), {11: 60}, role="dream 1", names=("cracked heart",))
    s.pic(81, 2.0, "Dream, line 2: it falls in two", P("heart", 3, ("yellow", "red"), 260), {11: 120}, role="dream 1", names=("broken heart",))
    s.lit(82, "Dream: four stars on the sixteenths, red and gold", m.star_chase(RED, GOLD, 1)[:8], 2, beat=0.5)
    s.pic(82, 2.5, "Dream, the aside: three sparkles", P("sparkles", 0, ("yellow", "white"), 260), {6: 190}, role="aside dream", names=("sparkles",))
    again(s, 83, 0.0, 6, "dream 2", ("red", "yellow"), "fire")
    s.lit(83, "Dream: curtains of beams scanning, red and gold", busy(m.curtain(RED, GOLD, 0), "flip")[:8], 2, beat=2.5)
    s.lit(84, "Dream: the scissor, gold and red", busy(m.scissor(GOLD, RED, 0))[:8], 3, beat=1)
    s.pic(85, 0.0, "Dream, line 4: two people, hand in hand", P("couple", 0, rg, 250), {8: 170}, role="dream 3", names=("couple",))
    s.pic(85, 2.0, "Dream, line 4: they twirl", P("couple", 1, ("yellow", "red"), 260), {8: 190}, role="dream 3", names=("couple",))
    again(s, 86, 0.0, 7, "dream 3", ("yellow", "red"), "gold")
    s.lit(86, "Dream: the star strobes, red and gold", m.star_strobe(RED, GOLD, 1)[:8], 2, beat=2.5)


def _end(s: Score) -> None:
    """Bars 87-92: breakdown, white alone, no hats: one beam; an eye that opens; the eye narrows; two beams; a
    question mark; then the last line asks the hook's question once more and the telephone is PICKED UP, with a
    heart (the story's answer); a white riser; dark."""
    m = motion
    w = ("white", "cyan")
    s.lit(87, "Breakdown: one white beam, then two, turning and scanning", busy(m.twin(WHITE, WHITE, 0), "twist")[:8], 2, beat=0.5)
    s.pic(87, 2.5, "Breakdown, line 1: an eye opens", P("eye", 0, ("white",), 260), {11: 150}, role="end 0", names=("eye",))
    s.lit(88, "Breakdown: a white star strobing", m.strobe(busy(m.star_strobe(WHITE, WHITE, 0))[:8]), 1.5, beat=1)
    s.pic(88, 3.0, "Breakdown, line 2: the eye narrows", P("eye", 3, w, 270), {11: 110}, role="end 1", names=("eye",))
    s.lit(89, "Breakdown: two white beams crossing, strobing", m.strobe(busy(m.twin(WHITE, WHITE, 1), "flip")[:8]), 4, beat=2)
    s.pic(90, 2.0, "Breakdown, line 3: a question mark", P("question", 0, w, 240), {8: 170}, role="end 2", names=("question",))
    the_phone(s, 91, 0.0, 6, "end 3", ("white", "cyan"))
    s.rise(91, "Riser: the star strobes faster and faster, white", lambda i: spec(m.STAR12, color=WHITE, rotate=(64 - 7 * i) % 65, zoom=230),
           3.0, 0.3, 0.1, beat=2.6)


def _peak(s: Score) -> None:
    """Bars 93-99: THE LAST DROP, a pinwheel strike from darkness, followed by the mirror ball in every colour;
    rainbow beams; the credits, pulsing and rippling, each held a bar and a half so the pulse
    reads, with rainbow beams between them; and the title under the mirror ball as the song stops."""
    m, r = motion, motion.rainbow
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    s.strike(93, "THE RAINBOW AT LAST: a white pinwheel bursts into rainbow facets",
             [spec(m.PINWHEEL, color=WHITE, zoom=230), *m.burst(RAINBOW, 3)[:3]])
    s.pic(93, 2.4, "THE RAINBOW AT LAST: the MIRROR BALL in every colour, thirty beams thrown off it, spinning",
          art.fit_point_budget(R("mirror_ball", 1, 115) + m.radial(30, SIX, 335, 150, turn=7), 72),
          {6: 230}, names=("mirror ball",), least=0.6)
    s.lit(94, "Rainbow: a curtain of colours sweeps across", r(m.curtain, 0)[:1], 2, beat=0.5)
    s.pic(95, 0.0, f"Credit: '{CREDITS[0]}', a colour a letter, riding a wave (Roman Duplex, rainbow)",
          motion.stacked(["DON", "TOLIVER"], "Roman Duplex", "rainbow", 120) + m.rays_round(8, "yellow", 300, 338), {11: 150, 10: 135}, text=CREDITS[0], names=())
    s.lit(96, "Rainbow: rings rushing out in every colour", m.strobe(busy(r(m.tunnel, 1), "twist")[:12]), 2, beat=2.5)
    s.pic(97, 1.5, f"Credit: '{CREDITS[1]}' and '{CREDITS[2]}', stacked, rippling (Futural, rainbow)",
          motion.stacked(["TAME IMPALA", "FKA TWIGS"], "Futural", "rainbow", 126) + m.rays_round(8, "cyan", 300, 338), {11: 160, 10: 135}, text=" / ".join(CREDITS[1:]), names=())
    s.lit(98, "Rainbow: the woven lattice in every colour", m.strobe(busy(r(m.weave, 1), "flip")[:10]), 2, beat=1)
    s.pic(99, 0.0, f"The title: '{WORD}' under the MIRROR BALL, in every colour (Roman Duplex, rainbow)",
          R("mirror_ball", 2, 75, y=210) + word(WORD, "rainbow", 84, 170, 310, y=-90, font="Roman Duplex"), {11: 150, 5: 110}, text=WORD, names=("mirror ball",))
    s.dark(bar(100, 3.2), "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
    short-lived frame is caught mid-pulse, as a dot. If that leaves it still, it gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


SCORE = (_intro, _hook, _verse, _pre, _drop2, _bridge, _hook2, _dream, _end, _peak)


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in SCORE:
        section(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':14} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:14} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(sheet(arg or "previews/vogue-icons.png"))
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
