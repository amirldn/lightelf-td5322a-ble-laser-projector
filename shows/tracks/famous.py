"""Famous by Kanye West (featuring Rihanna): a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/famous.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/famous-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

The grid was measured on the track, not taken from the playlist analysis (which read it in double time, 174 BPM,
with bar one a sixteenth late): 87.0 BPM, the first downbeat at 0.028 s, so bar n starts at 0.028 + 2.7586 n
seconds. On that grid the snare sits on beats 2 and 4 of every bar with drums, the kick and bass come in exactly
on the bar line at bars 6, 14 and 28, and the song's sections are whole bars:

    bars  0-5    intro: the sung hook, alone over the organ
    bars  6-9    the beat comes in: drums, bass and a siren, no verse yet
    bars 10-21   verse 1: three quatrains (the first with the bass out); the title word is held on beat 2
                 of the last two bars of each
    bars 22-27   the sung hook again, the drums gone
    bars 28-39   verse 2: four rapped lines, then the chant (a short line on the downbeat, a whoop on beat 2)
    bars 40-57   the beat switch: a six-bar dancehall loop, three times, with the hype man over it
    bars 58-63   the loop once more, thinning
    bars 64-70   the outro: the sampled voice alone

Hip-hop is not dance music, so there are no risers into drops here. What the show scores instead:

  * Pictures on the words. Every sung or rapped line gets the thing it names (a map pin, a camera and its flash,
    a crown, a shopping bag, balloons, a car on a swell, a house, a jet, the sun), whole on the wall as its word
    starts, one frame per picture. Lines that swear or go for a named person get a picture or a beam hit and no
    words at all (the camera flash, a question mark, a comic-book burst).
  * The title word. Each quatrain ends on it, held for a beat: it hits six times and never the same way twice
    (in rays; under a star; a star struck out; a crowd of strangers for the rhyme that means the opposite; seen
    double; in fire under a crown).
  * The sung hook is a small story told in pictures, three times: a figure alone, a heart that cracks and falls
    in two, birds for the word about freedom; in the middle of the song a heart that beats, a family, a sunrise, a
    couple, birds; at the end the same in gold.
  * The chant is call and response: the picture on the downbeat, a sparkle on every whoop.
  * The crown follows a gold star, the balloons a fan of green light. Three turns of the dancehall loop open
    on a sawtooth ring, then a white star and finally a white bloom that bursts into colour. Keep the opening
    word inside its sung beat by switching to compact capitals. The last turn echoes it in the original double line.
  * The beat switch is the party: the loop's own word, a speaker, lighters held up when the hype man
    asks for them, a dancer who moves on every beat, question marks for his three questions, a stopwatch when he
    says time is up, an arrow one way and then the other, a crowd with its hands up. Red, gold and green first (the sample is
    Jamaican), then white strobes, and the whole rainbow only for the third time round (bar 52) and after.
  * Colour: violet for the sung hook, gold for fame, cyan to gold to red through verse 1, green for verse 2.

Credits: KANYE WEST over the last turn of the loop, FT. RIHANNA after it, and the title under a star at the end.

Where the words go was measured on the song: line onsets from spectrograms of the harmonic part (the sung hook
and the sparse first quatrain are clear; under the drums a line is good to about a quarter of a beat), the held
title word from the same, the hype man's lines by subtracting one turn of the loop from another (good to about
half a bar). `ONSETS` and `_slots` hold every one; `.venv/bin/python -m shows.tracks.famous --slots --no-words`
prints where each line lands without printing the line.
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
from ..nye_countdown import year_rainbow

TITLE = "Famous"
ARTIST = "Kanye West"
CREDITS = ("KANYE WEST", "FT. RIHANNA")
AUDIO = "music/famous.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "famous-lyrics.txt"
DURATION = 196.04

BPM = 87.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.028                     # the first downbeat (the playlist analysis said 0.224 at 174 BPM: a sixteenth late)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (6, "the beat comes in"), (10, "verse 1"), (14, "verse 1: drums"), (18, "verse 1: last quatrain"),
    (22, "the sung hook"), (28, "verse 2"), (32, "the chant"), (39, "the break"), (40, "beat switch"),
    (46, "beat switch: strobes"), (52, "beat switch: RAINBOW"), (58, "the loop thins: credits"), (64, "outro"),
    (69, "the title")]
DROPS = (14, 28, 40, 46, 52)                 # bars whose downbeat lands out of a blackout cue
SLAMS = (6,)                                 # bars whose own frame is dark first (no room for a blackout cue)
PEAK = 52                                    # the rainbow waits for this bar
LOOPS = (40, 46, 52, 58)                     # the six-bar loop of the beat switch, each time it comes round
BLACKOUT = 0.72                              # seconds of dark before a drop: about one beat of this song
SHORT_BLACKOUT = 0.936  # split the remaining wire slack equally after the comic burst on bar 45, beat 2
WORD = TITLE.upper()                         # the title word, which every quatrain ends on
OWN_WORDS = (WORD, "2027", "$")              # plus CREDITS
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here)
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
HELD = 1.0                                   # the beat of the bar on which the title word is held (beat 2, counting from 1)
ONSETS = {
    "intro": [(0, 1.35, 3.5), (1, 1.2, 2.7), (2, 0.1, 3.3), (3, 1.0, 2.9), (4, 0.3, 3.5), (5, 1.4, 2.3), (5, 3.85, 0.5)],
    "quatrain": [(0, 0.0, 3.5), (1, 0.0, 3.4), (1, 3.6, 2.4), (3, 0.0, 2.0)],       # bars after the quatrain's first
    "hook": [(21, 2.2, 3.0), (22, 1.6, 3.0), (23, 1.6, 2.3), (24, 0.0, 4.0), (25, 1.0, 3.0)],
    "verse 2": [(28, 1.0, 3.0), (29, 0.2, 3.8), (30, 0.6, 3.4), (31, 0.4, 3.6)],
    "chant": [(32, 0.0, 1.0), (33, 0.0, 1.0), (34, 0.0, 2.3), (34, 2.5, 1.5), (35, 0.0, 1.0), (36, 0.0, 1.0), (37, 0.0, 1.0),
              (38, 0.0, 1.0)],
    "break": [(39, 0.3, 3.0)],
    "loop": [(0, 0.1, 1.0), (0, 3.1, 2.0), (1, 3.2, 1.0), (2, 3.0, 2.0), (3, 3.0, 2.0), (4, 3.2, 1.0), (5, 2.0, 1.0)],   # bars after the loop's first
    "outro": [(64, 1.5, 2.5), (65, 0.2, 3.8), (66, 1.4, 1.6), (67, 1.0, 3.0), (68, 0.3, 3.1)],
}
# The asides (bracketed on the page), in its order: (bar, beat, the show's name for it)
ASIDES = [(5, 3.6, "aside intro"),
          (12, 2.6, "shout 0"), (16, 2.6, "shout 1"), (17, 3.3, "aside verse"), (20, 2.6, "shout 2"),
          (26, 0.3, "aside hook 0"), (27, 0.5, "aside hook 1"),
          *[(n, 1.0, f"whoop {i}") for i, n in enumerate((32, 33, 35, 36, 37, 38))],
          (39, 3.0, "aside break"),
          (43, 2.0, "hype 0"), (45, 2.0, "hype 1"),
          (47, 2.0, "hype 2"), (49, 0.0, "hype 3"), (51, 0.0, "hype 4"),
          (52, 2.0, "hype 5"), (53, 2.0, "hype 6"), (56, 0.5, "hype 7"), (56, 1.5, "hype 8"), (57, 2.3, "hype 9"),
          (59, 3.0, "hype 10")]


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  beat switch' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the song, in the order of the lyrics page (which has no section headers: its lines
    are dealt out in order, sung lines to these line slots and bracketed asides to the ad-lib slots)."""
    S, part = Slot, ("song", 0)
    line = lambda n, beat, beats, role: S(n + beat / 4, beats, "line", part, role=role)
    out = [line(n, b, d, f"intro {i}") for i, (n, b, d) in enumerate(ONSETS["intro"])]
    out += [line(10 + 4 * q + n, b, d, f"verse {4 * q + i}") for q in range(3) for i, (n, b, d) in enumerate(ONSETS["quatrain"])]
    out += [line(n, b, d, f"hook {i}") for i, (n, b, d) in enumerate(ONSETS["hook"])]
    out += [line(n, b, d, f"rap {i}") for i, (n, b, d) in enumerate(ONSETS["verse 2"])]
    out += [line(n, b, d, f"chant {i}") for i, (n, b, d) in enumerate(ONSETS["chant"])]
    out += [line(n, b, d, "break") for n, b, d in ONSETS["break"]]
    out += [line(first + n, b, d, f"loop {g}.{i}") for g, first in enumerate(LOOPS) for i, (n, b, d) in enumerate(ONSETS["loop"])]
    out += [line(n, b, d, f"outro {i}") for i, (n, b, d) in enumerate(ONSETS["outro"])]
    out += [S(n + b / 4, 1, "adlib", part, role=role) for n, b, role in ASIDES]
    return sorted(out, key=lambda s: (s.kind == "adlib", s.bar))


def lyrics_source() -> str:
    """The pasted lyrics page at music/famous-lyrics.txt if it is there, else nothing."""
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
    rows = [f"  {'phrase':10} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:10} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in (text or "").split() if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own (drawn like shows/icons.py: [(role, stroke)] in a box of -100..100) ---------------

_arc, _all = icons.arc, icons.arrange


def _star(k: int = 0) -> list:
    """A five-pointed star: 0 upright, 1 bigger and a tenth of a turn on (it twinkles when they alternate)."""
    out, turn = ((92, 0), (100, 36))[k % 2]
    pts = [[(out if i % 2 == 0 else out * 0.4) * math.cos(math.radians(90 + turn + 36 * i)),
            (out if i % 2 == 0 else out * 0.4) * math.sin(math.radians(90 + turn + 36 * i))] for i in range(11)]
    return [(0, pts)]


def _struck(k: int = 0) -> list:
    """The star struck out: not famous."""
    return _all(_star(0), scale=0.8) + [(1, [[-92, -70], [92, 70]])] + ([(1, [[-92, 70], [92, -70]])] if k % 2 else [])


def _camera(k: int = 0) -> list:
    """A camera, face on: 0 waiting, 1 its flash going off (rays from the corner)."""
    body = [[-88, -52], [88, -52], [88, 36], [34, 36], [20, 60], [-20, 60], [-34, 36], [-88, 36], [-88, -52]]
    out = [(0, body), (1, _arc(0, -8, 30, 30, 90, 450, 8))]
    if k % 2:
        out += [(1, [[62 + 22 * math.cos(math.radians(a)), 62 + 22 * math.sin(math.radians(a))],
                     [62 + 56 * math.cos(math.radians(a)), 62 + 56 * math.sin(math.radians(a))]]) for a in (0, 60, 120, 180)]
    return out


def _crown(k: int = 0) -> list:
    """A crown: 0 plain, 1 with its band."""
    out = [(0, [[-80, -56], [-94, 44], [-46, -6], [0, 70], [46, -6], [94, 44], [80, -56], [-80, -56]])]
    return out + ([(1, [[-70, -30], [70, -30]])] if k % 2 else [])


def _lighters(k: int = 0) -> list:
    """Three lighters held up; the flames lean one way, then the other."""
    lean = (-10, 10)[k % 2]
    one = [(0, [[-13, -96], [-13, -22], [13, -22], [13, -96]]),
           (1, [[0, -16], [-19, 6], [-13, 34], [lean, 72], [13, 34], [19, 6], [0, -16]])]
    return [p for x, y, s in ((-66, -10, 0.9), (0, 22, 1.05), (66, -10, 0.9)) for p in _all(one, scale=s, dx=x, dy=y)]


def _jet(k: int = 0) -> list:
    """A jet seen from above, nose pointing right: 0 level, 1 climbing."""
    plan = [[100, 0], [34, 12], [-8, 82], [-28, 82], [-8, 12], [-66, 10], [-86, 40], [-98, 40], [-90, 0], [-98, -40], [-86, -40],
            [-66, -10], [-8, -12], [-28, -82], [-8, -82], [34, -12], [100, 0]]
    return _all([(0, plan)], turn=(8, 38)[k % 2])


def _car(k: int = 0) -> list:
    """A car from the side: 0 and 1 are the same car a little further on (bounce it on a warp)."""
    body = [[-96, -34], [-96, 2], [-58, 10], [-30, 46], [34, 46], [60, 10], [96, 0], [96, -34], [-96, -34]]
    wheel = lambda x: _arc(x, -38, 19, 19, 90, 450, 6)
    return _all([(0, body), (1, wheel(-52)), (1, wheel(52))], dx=(-6, 6)[k % 2], dy=(0, 5)[k % 2])


def _house(k: int = 0) -> list:
    """A house: 0 shut, 1 with its door open and a 'sold' stake of light beside it."""
    walls = [[-66, -84], [-66, 6], [-96, 6], [0, 92], [96, 6], [66, 6], [66, -84], [-66, -84]]
    door = [[-16, -84], [-16, -26], [16, -26], [16, -84]]
    return [(0, walls), (1, door)] + ([(1, [[40, -40], [40, -8], [58, -8], [58, -40], [40, -40]])] if k % 2 else [])


def _balloons(k: int = 0) -> list:
    """Two balloons on their strings, floating: higher on each step."""
    lift = (0, 16, 30)[k % 3]
    one = lambda x, y, r: [(0, _arc(x, y, r, r * 1.2, 270, 630, 8)), (1, [[x, y - r * 1.2], [x + 8, y - r * 1.2 - 34], [x - 6, y - r * 1.2 - 70]])]
    return _all(one(-36, 20, 34) + one(40, 44, 30), dy=lift - 12)


def _forever(k: int = 0) -> list:
    """The sign for forever (a figure of eight on its side): never; the second step is rounder."""
    fat = (1.25, 1.5)[k % 2]
    return [(0, [[98 * math.cos(t) / (1 + math.sin(t) ** 2), 98 * fat * math.sin(t) * math.cos(t) / (1 + math.sin(t) ** 2)]
                 for t in (2 * math.pi * i / 20 for i in range(21))])]


def _cross_face(k: int = 0) -> list:
    """A cross face: brows down, mouth turned down; the second step scowls harder."""
    d = (0, 8)[k % 2]
    return [(0, _arc(0, 0, 94, 94, 90, 450, 12)), (1, [[-56, 44 + d], [-16, 22]]), (1, [[56, 44 + d], [16, 22]]),
            (1, _arc(0, -62 - d, 36, 24, 20, 160, 4))]


def _bag(k: int = 0) -> list:
    """A shopping bag: 0 on its own, 1 swinging."""
    bag = [(0, [[-58, -88], [-68, 30], [68, 30], [58, -88], [-58, -88]]), (1, _arc(0, 30, 30, 50, 180, 0, 5))]
    return _all(bag, turn=(0, 12)[k % 2])


def _shirt(k: int = 0) -> list:
    """A T-shirt: 0 plain, 1 pressed (a crease down the front)."""
    tee = [[-34, 82], [-92, 46], [-72, 8], [-46, 26], [-46, -86], [46, -86], [46, 26], [72, 8], [92, 46], [34, 82], [0, 62], [-34, 82]]
    return [(0, tee)] + ([(1, [[0, 40], [0, -70]])] if k % 2 else [])


def _crowd(k: int = 0) -> list:
    """Three people, arms raised; the middle one jumps on the second step."""
    up = icons.person(2)
    return [p for i, (x, s) in enumerate(((-64, 0.62), (0, 0.78), (64, 0.62)))
            for p in _all(up, scale=s, dx=x, dy=(14 if i == 1 else -6) * (1 if k % 2 else -1))]


MINE = {"star": _star, "struck": _struck, "camera": _camera, "crown": _crown, "lighters": _lighters, "jet": _jet, "car": _car,
        "house": _house, "balloons": _balloons, "forever": _forever, "cross": _cross_face, "bag": _bag, "shirt": _shirt,
        "crowd": _crowd}
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points: one of this song's own (MINE) or one of the kit's (shows/icons.py)."""
    if name in MINE:
        return icons.render(MINE[name](k), colors, size, x, y, **how)
    return icons.icon(name, k, colors, size, x, y, **how)


def sheet(path: str, tile: int = 230, cols: int = 7) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    from PIL import Image, ImageDraw, ImageFont
    tiles = [(name, k) for name in MINE for k in range(2)]
    cap, rows = 20, -(-len(tiles) // cols)
    img = Image.new("RGB", (cols * tile, rows * (tile + cap)), (0, 0, 0))
    d, font, s = ImageDraw.Draw(img), ImageFont.load_default(size=12), tile / 800
    for n, (name, k) in enumerate(tiles):
        ox, oy = n % cols * tile, n // cols * (tile + cap)
        points = P(name, k, ("white", "cyan"), 280)
        for a, b in zip(points, points[1:]):
            if b[2]:
                d.line([ox + (a[0] + 400) * s, oy + (400 - a[1]) * s, ox + (b[0] + 400) * s, oy + (400 - b[1]) * s],
                       fill=art.PREVIEW_RGB[b[2]], width=2)
        d.text((ox + 6, oy + tile + 2), f"{name} {k}  ({len(points)} pts)", fill=(230, 230, 230), font=font)
    img.save(path)
    return path


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(text: str, room: int, colors=("yellow", "red"), gap: float = 24, height: float = 180) -> list[list[int]]:
    """A word seen double: a sharp copy and a rougher ghost of it in another colour, out of register."""
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=285 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 2.2, back=motion.hard_fit(front, room - len(front)))


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing here is timed by blanked waits inside a frame, which the projector does not show on
    cue. A frame is thinned to the room the wire has since the cue before; one with no room at all is left out
    and noted in `missed`."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = -1) -> str | None:
        """Word n of the line sung at `role`, clean, or None (no lyrics page, or a word that stays off the wall)."""
        return key_word(self.said(role), n)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = self.room(at)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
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

    def strike(self, n: int, label: str, steps, beats: float, dark: float = 1.14) -> None:
        """Stage a complete graphic in the dark, then open on the drum rather than tracing the picture early."""
        self.dark(bar(n) - dark, f"blackout before bar {n}")
        self.beams(n, label, steps, beats)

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


def knot(budget: int = 60, size: int = 300, y: int = 40):
    """The A-Knot, white and upright (the brand's rule)."""
    return brand.knot("white", size=size, y=y, budget=budget)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title word, a different way each of the times a quatrain ends on it: (points, motion, how, pictures)."""
    if k == 0:
        rays = motion.rays_round(6, "yellow", 262, motion.E, 0.85)
        return word(WORD, "gold", max(40, min(72, room) - len(rays)), 190) + rays, {11: 60}, "in gold, rays bursting round it", ()
    if k == 1:
        return (P("star", 1, ("yellow", "white"), 120, y=175) + word(WORD, "champagne", min(72, room - 12), 130, 300, y=-150),
                {11: 90}, "under a star", ("star",))
    if k == 4:
        return seen_double(WORD, min(132, room), ("yellow", "red"), 18, 170), {11: 50}, "seen double, gold and red out of register", ("double vision",)
    return (P("crown", 1, ("yellow", "red"), 95, y=205) + word(WORD, "fire", min(74, room - 14), 170, 310, y=-110) +
            motion.sheets((-300,), "red"), {11: 110}, "in fire under a crown", ("crown",))


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-5: the sung hook over the organ. One violet sheet; a figure alone; a heart that cracks, then falls in
    two; birds on the word about freedom; the hook's last word under a heart; sparkles; and a speaker that
    throws a ring of sound a beat until the drums come in."""
    m = motion
    s.dark(-1.0, "dark")
    s.beams(0, "Intro: ONE violet sheet of light, turning slowly", m.beam(VIOLET, 0))
    at = lambda i, beats=0.0: (ONSETS["intro"][i][0], ONSETS["intro"][i][1] + beats)
    s.pic(*at(0), "Intro, line 1: a figure, alone, turning on the spot", P("person", 0, ("purple", "white"), 230), {8: 150},
          role="intro 0", names=("person",))
    s.pic(0, 3.3, "Intro, line 1: the figure lifts an arm and drifts off", P("person", 1, ("purple", "white"), 250), {9: 140, 11: 60},
          role="intro 0", names=("person",))
    s.pic(*at(1, 1.0), "Intro, line 2: a heart with a crack down it", P("heart", 2, ("purple", "white"), 230), {11: 70},
          role="intro 1", names=("cracked heart",))
    s.pic(*at(2, 0.2), "Intro, line 3: the heart falls in two", P("heart", 3, ("purple", "white"), 230), {11: 110},
          role="intro 2", names=("broken heart",))
    s.pic(*at(2, 2.7), "Intro, line 3: three birds get away, drifting across", P("birds", 0, ("white", "cyan"), 250), {9: 140, 11: 60},
          role="intro 2", names=("birds",))
    s.pic(*at(3), "Intro, line 4: a small heart, whole again", P("heart", 0, ("red", "white"), 150), {11: 40}, role="intro 3", names=("heart",))
    last = s.key("intro 3")
    n, beat = at(3, 2.0)
    if last:
        s.pic(n, beat, "Intro, line 4: its last word under the heart (Futural, champagne)",
              P("heart", 1, ("red",), 95, y=190) + word(last, "champagne", 70, 170, 290, y=-120), {11: 60}, role="intro 3",
              names=("heart",), text=last)
    else:
        s.pic(n, beat, "Intro, line 4: the heart bigger, in a ring of gold rays", P("heart", 1, ("red",), 190) + m.rays_round(8, "yellow", 250, 320),
              {11: 60}, role="intro 3", names=("heart",))
    s.pic(*at(4), "Intro: sparkles, turning", P("sparkles", 0, ("white", "yellow"), 260), {6: 140}, role="intro 4", names=("sparkles",))
    s.pic(*at(4, 2.0), "Intro: the sparkles swap, turning the other way", P("sparkles", 1, ("yellow", "white"), 280), {6: 150, 11: 40},
          role="intro 4", names=("sparkles",))
    s.pic(*at(5), "Intro, line 6: a loudspeaker throws its first ring", P("speaker", 1, ("white", "yellow"), 230), {11: 60},
          role="intro 5", names=("speaker",))
    s.pic(5, 2.4, "Intro, line 6: three rings: here it comes", P("speaker", 3, ("yellow", "white"), 260), {11: 140}, role="intro 5",
          names=("speaker",))


def _beat_in(s: Score) -> None:
    """Bars 6-9: drums, bass and a siren, and nobody rapping yet. Gold and white: flashbulbs."""
    m = motion
    s.hit(6, "THE BEAT COMES IN: a thirty-beam star, gold and white, spinning", m.radial(30, ("yellow", "white", "yellow", "white", "red")),
          {6: 215})
    s.lit(6, "The beat comes in: the lattice chase, gold and white", m.lattice(GOLD, WHITE, 0)[:6], 2, beat=2)
    s.frame(7, "The beat comes in: the A-Knot inside a burst of gold rays", art.combine(knot(60, 330, 0), m.radial(12, ("yellow", "white"), 320, 240)),
            {11: 40, 5: 110})
    s.lit(7, "The beat comes in: a cross clicking round, gold and white", busy(m.cross_click(WHITE, GOLD, 1))[:8], 2, beat=2)
    s.pic(8, 0, "The beat comes in: a camera", P("camera", 0, ("white", "yellow"), 240), {11: 60}, names=("camera",))
    s.pic(8, 1, "The beat comes in: its flash goes off on the snare", P("camera", 1, ("white", "yellow"), 250), {11: 170}, names=("camera flash",))
    s.pic(8, 2, "The beat comes in: a star is born, spinning", P("star", 0, ("yellow",), 260), {6: 200}, names=("star",))
    s.pic(8, 3, "The beat comes in: the star bigger, on the snare", P("star", 1, ("white",), 300), {6: 230}, names=("star",))
    s.lit(9, "The beat comes in: the star strobes at a third of a beat", m.star_strobe(WHITE, GOLD, 1)[:8], 2.6, beat=0.7)


def _quatrain(s: Score, q: int) -> None:
    """One quatrain of verse 1 (bars 10-13, 14-17, 18-21). Two rapped lines, a picture or two each; then the two
    bars that end on the title word, held on beat 2: a question mark for the line's first word where there is
    time, the word (or a picture of it), and a comic-book burst for the shout that answers."""
    m = motion
    first = 10 + 4 * q
    hue = (("cyan", "white"), ("yellow", "white"), ("red", "yellow"))[q]
    role = lambda i: f"verse {4 * q + i}"
    name = lambda i: f"Verse 1, line {4 * q + i + 1}"
    if q == 0:      # the bass is out: pictures only, cool colours
        s.pic(first, 0, f"{name(0)}: a map pin, turning", P("pin", 0, hue, 240), {8: 160}, role=role(0), names=("pin",))
        s.pic(first, 2.5, f"{name(0)}: three friends, waving", P("people", 1, hue, 250), {11: 60}, role=role(0), names=("people",))
        s.pic(first + 1, 0.3, f"{name(1)}: a camera", P("camera", 0, hue, 240), {11: 40}, role=role(1), names=("camera",))
        s.pic(first + 1, 2.2, f"{name(1)}: the flash goes off", P("camera", 1, ("white", "yellow"), 255), {11: 190}, role=role(1),
              names=("camera flash",))
        s.pic(first + 1, 3.6, f"{name(2)}: a question mark, turning like a coin", P("question", 0, ("white", "cyan"), 230), {8: 170},
              role=role(2), names=("question",))
    elif q == 1:    # the drums are back: gold
        s.strike(first, "The drums come back: a star catches the flash and turns gold",
                 [spec(m.STAR_RING, "arcs", color=WHITE, rotate=210), spec(m.STAR5, color=GOLD, rotate=226),
                  spec(m.WEDGES, color=WHITE, rotate=232), spec(m.STAR12, color=GOLD, rotate=248)], .6)
        s.pic(first, 1.2, f"THE DRUMS COME BACK: {name(0)}: a crown in a ring of rays, turning", P("crown", 1, ("yellow", "white"), 150) +
              m.radial(14, ("white", "yellow"), 325, 215), {8: 175}, role=role(0), names=("crown",))
        s.lit(first, "Verse 1: gates rush past, gold", busy(m.gate_rush(GOLD, WHITE, 0), "twist")[:8], 1.5, beat=3)
        s.pic(first + 1, 0.5, f"{name(1)}: a hand, waving", P("hand", 1, hue, 240), {11: 200}, role=role(1), names=("hand",))
        s.lit(first + 1, "Verse 1: a rotor blade on the sixteenths", m.sweep(GOLD, WHITE, 0)[:6], 1.5, beat=2.5)
    else:           # hotter: red and gold
        s.pic(first, 0.3, f"{name(0)}: a shopping bag, swinging round", P("bag", 0, hue, 230), {8: 165}, role=role(0), names=("bag",))
        s.lit(first, "Verse 1: steps and zigzags running, red and gold", m.ladder(RED, GOLD, 0)[:8], 2, beat=2)
        s.pic(first + 1, 0.3, f"{name(1)}: a man beside a T-shirt", P("person", 0, hue, 150, x=-170) + P("shirt", 0, ("yellow", "red"), 150, x=120),
              {11: 60}, role=role(1), names=("person", "shirt"))
        s.pic(first + 1, 2.5, f"{name(1)}: the shirt, pressed, sparkles round it", P("shirt", 1, ("white", "yellow"), 170) +
              P("sparkle", 0, ("yellow",), 60, x=-235, y=150) + P("sparkle", 1, ("yellow",), 60, x=235, y=-120), {11: 110}, role=role(1),
              names=("shirt", "sparkles"))

    # the third line: the title word, held on beat 2 of the quatrain's third bar; then the shout
    at = bar(first + 2, HELD)
    if q == 1:
        s.pic(first + 2, 0, f"{name(2)}: a cross face", P("cross", 0, ("red", "yellow"), 240), {11: 150}, role=role(2), names=("cross face",))
        s.pic(first + 2, HELD, f"{name(2)}: a star struck out, on the held word", P("struck", 0, ("yellow", "red"), 250), {11: 90},
              role=role(2), names=("struck-out star",))
    else:
        points, motion_, how, names = the_word((0, None, 4)[q], s.room(at))
        s.pic(first + 2, HELD, f"{name(2)}: '{WORD}' as it is held, {how} (Futural)", points, motion_, role=role(2), names=names, text=WORD)
    s.pic(first + 2, 3.0, f"{name(2)}: the shout that answers: a comic-book burst", P("shock", q % 2, (("red", "yellow"), ("yellow", "white"), ("red", "white"))[q],
          (250, 260, 290)[q]), {6: (140, 150, 170)[q]}, role=f"shout {q}", names=("shock",))

    # the fourth line: held on beat 2 again
    at = bar(first + 3, HELD + 0.1)
    if q == 1:      # the rhyme that means the opposite: nobody knows their name
        s.pic(first + 3, HELD, f"{name(3)}: three strangers with question marks for heads", P("stranger", 2, ("yellow", "white"), 260), {11: 60},
              role=role(3), names=("strangers",))
        s.pic(first + 3, 3.3, "Verse 1: an aside: speech bubbles", P("bubble", 1, ("white", "yellow"), 240), {11: 40}, role="aside verse", names=("bubbles",))
    else:
        points, motion_, how, names = the_word((1, None, 5)[q], s.room(at))
        s.pic(first + 3, HELD + 0.1, f"{name(3)}: '{WORD}' again, {how} (Futural)", points, motion_, role=role(3), names=names, text=WORD)


def _hook(s: Score) -> None:
    """Bars 22-27: the sung hook, the drums gone. Violet. Its last word; a heart that beats (two frames: small,
    big); a family; a sunrise; a couple; birds and the word about freedom; then the aside that wakes the rapper: an
    eye half shut, open, and a pair of eyes wide."""
    m = motion
    v = ("purple", "white")
    at = lambda i, beats=0.0: (ONSETS["hook"][i][0], ONSETS["hook"][i][1] + beats)
    last = s.key("hook 0")
    if last:
        s.pic(22, 0, "Hook, line 1: its last word as it is held (Futural, violet to red)", word(last, "dusk", 80, 210), {11: 70},
              role="hook 0", text=last, names=())
    else:
        s.pic(22, 0, "Hook, line 1: a violet heart", P("heart", 0, v, 230), {11: 70}, role="hook 0", names=("heart",))
    s.pic(*at(1), "Hook, line 2: a heart", P("heart", 0, ("red", "white"), 200), {11: 40}, role="hook 1", names=("heart",))
    s.pic(*at(1, 1.0), "Hook, line 2: the heart bigger: it beats", P("heart", 1, ("red", "white"), 260), {11: 40}, role="hook 1", names=("heart beat",))
    s.pic(23, 0.5, "Hook, line 2: family: three people, waving", P("people", 0, v, 250), {11: 60}, role="hook 1", names=("people",))
    s.pic(*at(2), "Hook, line 3: a sunrise, turning", P("sun", 0, ("yellow", "red"), 230), {6: 140}, role="hook 2", names=("sun",))
    s.pic(*at(2, 1.3), "Hook, line 3: its rays lengthen", P("sun", 1, ("yellow", "white"), 260), {6: 150}, role="hook 2", names=("sun",))
    s.pic(*at(3), "Hook, line 4: two people, hand in hand, turning like a coin", P("couple", 0, v, 250), {8: 160}, role="hook 3", names=("couple",))
    s.pic(24, 1.5, "Hook, line 4: they let go: a twirl", P("couple", 1, ("purple", "cyan"), 260), {8: 175}, role="hook 3", names=("couple",))
    away = s.key("hook 3")
    if away:
        s.pic(24, 3.3, "Hook, line 4: birds over its last word (Futural, frost)", P("birds", 1, ("white", "cyan"), 150, y=160) +
              word(away, "frost", 60, 170, 280, y=-130), {11: 80}, role="hook 3", names=("birds",), text=away)
    else:
        s.pic(24, 3.3, "Hook, line 4: three birds get away", P("birds", 1, ("white", "cyan"), 270), {9: 140, 11: 60}, role="hook 3", names=("birds",))
    s.lit(25, "Hook: petals opening and closing, violet", m.bloom(VIOLET, WHITE, 0), 2.5, beat=1.5)
    last = s.key("hook 4")
    if last:
        s.pic(25, 3.4, "Hook, line 5: its last word, handwritten, under a heart (Script, champagne)", P("heart", 0, ("purple",), 85, y=200) +
              word(last, "champagne", 96, 190, 300, y=-90, font="Script"), {11: 60}, role="hook 4", names=("heart",), text=last)
    else:
        s.pic(25, 3.4, "Hook, line 5: a heart, whole", P("heart", 1, v, 250), {11: 60}, role="hook 4", names=("heart",))
    s.pic(26, 0.3, "Hook, the aside: an eye, half shut", P("eye", 3, ("white", "cyan"), 250), {11: 150}, role="aside hook 0", names=("eye",))
    s.pic(26, 2.3, "Hook, the aside: the eye opens", P("eye", 0, ("white", "cyan"), 270), {11: 60}, role="aside hook 0", names=("eye",))
    s.pic(27, 0.5, "Hook, the aside: a pair of eyes, wide", P("eyes", 0, ("white", "green"), 290), {11: 110}, role="aside hook 1", names=("eyes",))
    s.pic(27, 1.6, "Hook, the aside: the eyes look about", P("eyes", 1, ("green", "white"), 300), {11: 170}, role="aside hook 1", names=("eyes",))


def _verse2(s: Score) -> None:
    """Bars 28-31: four rapped lines over the drums. Green. Balloons floating up and the line's last word; a car
    driving across, then riding a swell; a house, sold; the car again with a dollar sign."""
    m = motion
    g = ("green", "white")
    s.strike(28, "Verse 2: a white windmill opens into the green fans",
             [spec(m.WEDGES, color=WHITE, rotate=196), spec(m.FAN5, color=GREEN, rotate=43),
              spec(m.X, color=CYAN, rotate=203), spec(m.FAN5, color=WHITE, rotate=21)], .7)
    s.pic(28, 1, "VERSE 2: fans from both corners cross, green and white, tumbling", m.corner_fans(4, ("green", "white", "cyan")), {7: 190})
    s.pic(28, 2.0, "Verse 2, line 1: two balloons, floating up the wall", P("balloons", 0, g, 240), {10: 150}, role="rap 0", names=("balloons",))
    last = s.key("rap 0")
    if last:
        s.pic(28, 3.4, "Verse 2, line 1: its last word, riding a wave (Futural, lime)", word(last, "lime", 66, 180), {11: 150}, role="rap 0",
              text=last, names=())
    else:
        s.pic(28, 3.4, "Verse 2, line 1: the balloons higher", P("balloons", 2, ("yellow", "green"), 260), {10: 165}, role="rap 0", names=("balloons",))
    s.pic(29, 0.5, "Verse 2, line 2: a car, driving across", P("car", 0, g, 200), {9: 150}, role="rap 1", names=("car",))
    s.pic(29, 2.0, "Verse 2, line 2: the car riding a swell", P("car", 1, ("white", "green"), 130, y=120) + P("wave", 0, ("cyan",), 300, y=-150),
          {11: 160}, role="rap 1", names=("car", "wave"))
    s.lit(30, "Verse 2: a swell rolling: one rippling sheet", m.liquid(CYAN, 1), 1, beat=-0.3)
    s.pic(30, 0.9, "Verse 2, line 3: a house, turning", P("house", 0, g, 230), {8: 150}, role="rap 2", names=("house",))
    s.pic(30, 2.6, "Verse 2, line 3: the house, sold", P("house", 1, ("white", "yellow"), 250), {11: 60}, role="rap 2", names=("house",))
    s.pic(31, 0.6, "Verse 2, line 4: the car and a dollar sign", P("car", 0, g, 140, x=-150, y=-10) + word("$", "gold", 24, 230, 120, x=205),
          {11: 100}, role="rap 3", names=("car", "dollar"), text="$")
    s.lit(31, "Verse 2: curtains of beams scanning, green", busy(m.curtain(GREEN, WHITE, 0), "flip")[:8], 1.6, beat=2.4)


def _chant(s: Score) -> None:
    """Bars 32-39: the chant. A short line on the downbeat and a whoop on beat 2, six times: the picture on the
    line, a sparkle on every whoop, the line's word after. A heart and its heartbeat; the sign for
    forever; a jet, then the jet climbing (the two rapped lines); the sun in a pair of eyes; a bar where
    the drums stop; notes from a speaker; two hands; forever again, in fire. Green to gold to red. Then the
    sung line alone, and a beat of dark."""
    m = motion
    at = lambda i: ONSETS["chant"][i][:2]
    flashes = (("sparkle", 0, "a sparkle"), ("star", 0, "a star"), None, ("sparkles", 0, "three sparkles"), ("star", 1, "a star, bigger"),
               ("sparkles", 1, "the sparkles, swapped"))

    def whoop(n: int, k: int, c=("white", "yellow")) -> None:
        """Beat 2 of a chant bar: the whoop that answers the line, a small bright thing spinning (another each time)."""
        name, step, what = flashes[k]
        s.pic(n, 1.0, f"The chant: the whoop: {what}, spinning", P(name, step, c, (230, 260)[k % 2]), {6: (190, 215)[k % 2]},
              role=f"whoop {k}", names=(name,))

    def after(n: int, role: str, what: str, picture, motion_, names: tuple, i: int = -1, scheme: str = "gold") -> None:
        """Beat 3.5 of a chant bar: the line's word beside its picture if there is a page, else the picture's next step."""
        said = s.key(role, i)
        if said:
            s.pic(n, 2.5, f"The chant: {what}, and the line's word (Futural, {scheme})", art.shift(picture, scale=0.6, dy=150) +
                  word(said, scheme, 60, 160, 290, y=-150), motion_, role=role, names=names, text=said)
        else:
            s.pic(n, 2.5, f"The chant: {what}", picture, motion_, role=role, names=names)

    s.pic(*at(0), "The chant, line 1: a heart, gold", P("heart", 1, ("yellow", "white"), 250), {11: 40}, role="chant 0", names=("heart",))
    whoop(32, 0)
    after(32, "chant 0", "a heartbeat on the monitor", P("ecg", 1, ("green",), 300, steps=3), {11: 40}, ("ecg",), scheme="lime")
    s.pic(*at(1), "The chant, line 2: the sign for forever, turning", P("forever", 0, ("yellow", "white"), 290), {6: 150}, role="chant 1",
          names=("forever",))
    whoop(33, 1)
    after(33, "chant 1", "forever, rounder", P("forever", 1, ("white", "yellow"), 300), {11: 110}, ("forever",), i=1, scheme="champagne")
    s.pic(34, 0.3, "The chant, line 3: a jet, flying across", P("jet", 0, ("white", "cyan"), 210), {9: 175}, role="chant 2", names=("jet",))
    said = s.key("chant 3")
    if said:
        s.pic(34, 2.5, "The chant, line 4: the jet climbs over the line's last word (Futural, aqua)", P("jet", 1, ("yellow", "white"), 130, y=150) +
              word(said, "aqua", 50, 170, 250, y=-150), {11: 70}, role="chant 3", names=("jet",), text=said)
    else:
        s.pic(34, 2.5, "The chant, line 4: the jet climbs, up the wall", P("jet", 1, ("yellow", "white"), 230), {10: 160}, role="chant 3", names=("jet",))
    s.pic(*at(4), "The chant, line 5: the sun, spinning", P("sun", 1, ("yellow", "red"), 280), {6: 160}, role="chant 4", names=("sun",))
    s.pic(35, 1.0, "The chant: the whoop: a pair of eyes, narrowed against it", P("eyes", 3, ("white", "yellow"), 290), {11: 120}, role="whoop 2",
          names=("eyes",), least=0.8)
    s.dark(bar(35, 2.0), "the drums stop for a bar: dark")
    s.pic(*at(5), "The chant, line 6: the drums are back: notes from a loudspeaker", P("speaker", 3, ("yellow", "white"), 190, x=-130) +
          P("note", 0, ("red", "yellow"), 130, x=190, y=40), {11: 120}, role="chant 5", names=("speaker", "note"))
    whoop(36, 3, ("yellow", "red"))
    after(36, "chant 5", "a note, tipping", P("note", 1, ("yellow", "red"), 260), {11: 130}, ("note",), scheme="fire")
    s.pic(*at(6), "The chant, line 7: two hands, pushing", P("hands", 0, ("red", "yellow"), 290), {11: 200}, role="chant 6", names=("hands",))
    whoop(37, 4, ("red", "yellow"))
    s.lit(37, "The chant: the scissor opens and closes, red and gold", m.scissor(RED, GOLD, 0)[:6], 1.4, beat=2.6)
    s.pic(*at(7), "The chant, line 8: forever again, in fire, turning like a coin", P("forever", 1, ("red", "yellow"), 310), {8: 175}, role="chant 7",
          names=("forever",))
    whoop(38, 5, ("yellow", "white"))
    said = s.key("chant 7", 1)
    if said:
        rays = m.rays_round(6, "red", 262, m.E, 0.85)
        s.pic(38, 2.5, "The chant, line 8: its word, rays bursting round it (Futural, fire)", word(said, "fire", 56, 190) + rays, {11: 90},
              role="chant 7", text=said, names=())
    else:
        s.pic(38, 2.5, "The chant, line 8: a heart in a ring of rays", P("heart", 1, ("red", "yellow"), 180) + m.rays_round(8, "yellow", 250, 320),
              {11: 90}, role="chant 7", names=("heart",))
    # bar 39: the sung line alone
    last = s.key("break")
    if last:
        s.pic(39, 0.5, "The break: the sung line's last word, small, under a heart (Futural, violet to red)", P("heart", 0, ("purple", "white"), 100, y=185) +
              word(last, "dusk", 60, 160, 280, y=-120), {11: 60}, role="break", names=("heart",), text=last)
    else:
        s.pic(39, 0.5, "The break: a violet heart", P("heart", 0, ("purple", "white"), 230), {11: 60}, role="break", names=("heart",))


def _loop_word(s: Score, g: int) -> str | None:
    """The word the dancehall loop opens on, read from the page (first word of the loop's first line)."""
    return s.key(f"loop {g}.0", 0)


def _switch(s: Score) -> None:
    """Bars 40-57: the beat switch, the six-bar loop three times. Each time: a hit on the downbeat out of the
    dark, beams, pictures for what the hype man shouts, a riser, dark."""
    m, r = motion, motion.rainbow
    rasta = ("red", "yellow", "green")

    # --- first time (40-45): red, gold and green; lighters -------------------------------------------------------
    s.strike(40, "Beat switch: the speaker cone kicks out in gold, red and green",
             [spec(m.SAW_RING, "arcs", color=GOLD, rotate=220), spec(m.IRIS, "arcs", color=RED, rotate=230),
              spec(m.STAR12, color=GREEN, rotate=239), spec(m.RING, "arcs", color=GOLD, wave=208)], .6)
    said = _loop_word(s, 0)
    if said:
        hit = motion.lettering(said, "Futural", "rainbow", 230, budget=36, width=275)
        hit = [[p[0], p[1], {1: 1, 4: 4, 2: 2, 5: 1, 3: 4, 6: 2}.get(p[2], p[2]), p[3]] for p in hit]      # red, gold, green only
        s.pic(40, 1.1, "THE BEAT SWITCH: the loop's own word, a letter each in red, gold and green, on the snare (Futural)",
              hit, {11: 110}, text=said, role="loop 0.0", names=())
    else:
        s.pic(40, 1.1, "THE BEAT SWITCH: a thirty-beam star in red, gold and green, spinning", m.radial(30, rasta), {6: 215}, role="loop 0.0",
              names=("star",))
    s.lit(40, "Beat switch: the lattice chase, red and gold", m.lattice(RED, GOLD, 0)[:6], 1.2, beat=2.8)
    s.halves(41, "Beat switch: rings rushing out, green / the star strobes, gold and red", m.tunnel(GREEN, GOLD, 0), m.star_strobe(GOLD, RED, 0))
    s.pic(42, 0, "Beat switch: a loudspeaker, two rings", P("speaker", 2, ("red", "yellow"), 250), {11: 90}, names=("speaker",))
    s.pic(42, 1, "Beat switch: three rings, on the snare", P("speaker", 3, ("yellow", "green"), 280), {11: 170}, names=("speaker",))
    s.lit(42, "Beat switch: a fan thrown side to side, green and gold", m.fan_scan(GREEN, GOLD, 1)[:4], 1.3, beat=2.7)
    s.beams(43, "Beat switch: a cross clicking round, red and gold", busy(m.cross_click(RED, GOLD, 0))[:12], 3, beat=0)
    s.pic(43, 3.0, "Beat switch: the hype man asks for lighters: three, held up", P("lighters", 0, ("white", "yellow"), 260), {11: 110},
          role="hype 0", names=("lighters",))
    s.pic(44, 0, "Beat switch: the flames lean", P("lighters", 1, ("green", "yellow"), 280), {11: 150}, role="hype 0", names=("lighters",))
    s.pic(44, 1, "Beat switch: and back, red", P("lighters", 0, ("red", "yellow"), 290), {11: 190}, role="hype 0", names=("lighters",))
    s.lit(44, "Beat switch: curtains of beams scanning, red and gold", busy(m.curtain(RED, GOLD, 0), "flip")[:8], 2, beat=2.6)
    s.lit(45, "Beat switch: pinwheels, gold and green", m.pinwheel(GOLD, GREEN, 0), 2, beat=0)
    s.pic(45, 2.0, "Beat switch: the hype man again: a comic-book burst", P("shock", 1, ("red", "yellow"), 280), {6: 170}, role="hype 1", names=("shock",))

    # --- second time (46-51): white strobes; a dancer on every beat; three questions ------------------------------
    # The shout is locked at 45 + 2. Only one spinning scene fits after it with a real blackout.
    s.strike(46, "Second turn: one white flash expands into thirty beams",
             [spec(m.STAR12, color=WHITE, rotate=236)], 1, dark=SHORT_BLACKOUT)
    s.pic(46, 1.1, "THE LOOP AGAIN: a thirty-beam star, white, gold and red, spinning flat out", m.radial(30, ("white", "yellow", "white", "red")), {6: 230})
    s.lit(46, "Beat switch: the star strobes at a third of a beat, white", m.star_strobe(WHITE, GOLD, 1)[:6], 1.2, beat=2.8)
    s.halves(47, "Beat switch: four stars on the sixteenths / the scissor, white and red", m.star_chase(WHITE, GOLD, 0), m.scissor(WHITE, RED, 1))
    for k, what in enumerate(("an arm thrown up", "the other arm", "a crouch", "the jump")):
        s.pic(48, k, f"Beat switch: a dancer, a move a beat: {what}", P("dancer", k, (("white", "yellow"), ("yellow", "white"), ("red", "yellow"),
              ("white", "red"))[k], (250, 250, 230, 290)[k], y=(0, 0, -30, 30)[k]), {11: (40, 60, 40, 150)[k]}, names=("dancer",))
    mark = lambda k, x, c, size: P("question", k, c, size, x=x)
    s.pic(49, 0.0, "Beat switch: the hype man's question: a question mark", mark(0, -210, ("yellow", "white"), 170), {11: 60}, role="hype 3",
          names=("question",))
    s.pic(49, 1.3, "Beat switch: he asks again: two", mark(0, -210, ("yellow", "white"), 170) + mark(1, 0, ("white", "red"), 230), {11: 90},
          role="hype 3", names=("question", "question"))
    s.pic(49, 2.6, "Beat switch: and again: three", mark(0, -210, ("yellow", "white"), 170) + mark(1, 0, ("white", "red"), 230) +
          mark(3, 210, ("red", "yellow"), 170), {11: 130}, role="hype 3", names=("question", "question", "question"))
    s.lit(50, "Beat switch: gates rush past, white and gold", busy(m.gate_rush(WHITE, GOLD, 1), "twist")[:8], 2, beat=0.5)
    s.pic(50, 2.6, "Beat switch: nothing stops it: a runner, running across", P("runner", 0, ("white", "yellow"), 240), {9: 170}, role="hype 4",
          names=("runner",))
    s.pic(50, 3.6, "Beat switch: the runner's other stride", P("runner", 1, ("yellow", "white"), 240), {9: 190}, role="hype 4", names=("runner",))
    s.rise(51, "Riser: the star strobes faster and faster, every colour held back", lambda i: spec(m.STAR12, color=(WHITE, GOLD, RED)[i % 3],
           rotate=(64 - 7 * i) % 65, zoom=230), 1.3, 0.25, 0.1, beat=1.2)

    # --- third time (52-57): the whole rainbow at last -------------------------------------------------------------
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    said = _loop_word(s, 2)
    s.strike(52, "The rainbow at last: the star flowers into a wheel of colour",
             [spec(m.PETALS, "arcs", color=WHITE, rotate=238), spec(m.PINWHEEL, color=RED, rotate=245),
              spec(m.STAR_RING, "arcs", color=GOLD, rotate=224), spec(m.WEDGES, color=GREEN, rotate=214),
              spec(m.SWIRL, "arcs", color=CYAN, rotate=244), spec(m.SUN, "arcs", color=BLUE, rotate=212),
              spec(m.STAR12, color=VIOLET, rotate=250), spec(m.PETALS, "arcs", color=WHITE, flow=222, rotate=255)], 1.2)
    if said:
        s.pic(52, 2.0, "Rainbow: the loop's word, a colour a letter, riding a wave (Roman Duplex, rainbow)",
              motion.lettering(said, "Roman Duplex", "rainbow", 250, budget=80, width=300), {11: 160}, text=said, role="loop 2.0", names=())
    else:
        s.lit(52, "Rainbow: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8], 2, beat=2)
    s.pic(53, 0, "Rainbow: the thirty-beam star in every colour, spinning", m.radial(30, SIX), {6: 225})
    s.beams(53, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 0), "twist")[:8], 2, beat=2)
    for k in range(4):
        s.pic(54, k, f"Rainbow: out of time: a stopwatch, its hand a quarter round on every beat ({k + 1} of 4)", R("stopwatch", k, 250 + 14 * k),
              {11: 60 + 40 * k}, role="hype 6", names=("stopwatch",))
    s.lit(55, "Rainbow: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 1)[:8], 3, beat=1)
    s.pic(56, 0.5, "Rainbow: a whoop: sparkles, spinning", R("sparkles", 0, 280), {6: 190}, role="hype 7", names=("sparkles",))
    s.pic(56, 1.5, "Rainbow: another: they swap", R("sparkles", 1, 300), {6: 220}, role="hype 8", names=("sparkles",))
    s.lit(56, "Rainbow: the woven lattice in every colour", r(m.weave, 1)[:6], 1.5, beat=3.2)
    s.pic(57, 2.3, "Rainbow: an arrow pointing one way", P("arrow", 0, ("red", "yellow"), 250, mirror=True, x=-60), {9: 100, 11: 60}, role="hype 9",
          names=("arrow left",))
    s.pic(57, 3.2, "Rainbow: and one pointing the other way", P("arrow", 1, ("cyan", "green"), 250, x=60), {9: 30, 11: 60}, role="hype 9", names=("arrow right",))


def _credits(s: Score) -> None:
    """Bars 58-63: the loop a fourth time, thinning. Fans in every colour; the year; a crowd with its hands up;
    then the thanks: KANYE WEST for two bars, FT. RIHANNA until the sampled voice comes in."""
    m, r = motion, motion.rainbow
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    s.hit(58, "THE LOOP ONCE MORE: fans from all four corners, every beam its own colour, tumbling",
          art.combine(m.corner_fans(2, SIX[:2]), m.corner_fans(1, SIX[3:4], 0.5, bottom=False)), {7: 200})
    s.lit(58, "Credits: pinwheels in every colour", r(m.pinwheel, 0), 2, beat=2)
    s.pic(59, 0, "2027, every digit its own colour, riding a wave", art.fit_point_budget(year_rainbow("2027"), 84), {11: 150}, text="2027", names=())
    s.lit(59, "Credits: colour cuts", m.burst(RAINBOW, 2)[:6], 1.5, beat=2.2)
    s.pic(60, 0, "Credits: a crowd with its hands up, every one a colour", R("crowd", 0, 280), {11: 60}, role="hype 10", names=("crowd",))
    s.pic(60, 1.3, "Credits: the crowd jumps", R("crowd", 1, 300), {11: 140}, role="hype 10", names=("crowd",))
    first, second = CREDITS[0].split()
    credit = (motion.lettering(first, "Roman Duplex", "rainbow", 125, y=98, budget=82, width=300) +
              motion.lettering(second, "Roman Duplex", "rainbow", 125, y=-98, budget=66, width=250, shift=len(first)))
    s.pic(61, 0, f"Credit: '{CREDITS[0]}', a colour a letter, riding a wave (Roman Duplex, rainbow)", credit, {11: 120, 5: 110},
          text=CREDITS[0], names=(), least=0.5)
    s.pic(63, 0, f"Credit: '{CREDITS[1]}', rippling (Futural, violet to red)", motion.stacked(["FT.", "RIHANNA"], "Futural", "dusk", 110), {11: 150, 5: 110},
          text=CREDITS[1], names=())


def _outro(s: Score) -> None:
    """Bars 64-70: the sampled voice, nearly alone. The hook's pictures once more, in gold and white: a heart
    and the line's last word, the heart beating, a family, the sun, a couple, birds and the word about freedom;
    then the title under a star, and dark."""
    m = motion
    gold = ("yellow", "white")
    at = lambda i, beats=0.0: (ONSETS["outro"][i][0], ONSETS["outro"][i][1] + beats)
    last = s.key("outro 0")
    if last:
        s.pic(*at(0, 1.0), "Outro, line 1: its last word under a heart (Futural, champagne)", P("heart", 0, gold, 95, y=190) +
              word(last, "champagne", 60, 170, 290, y=-120), {11: 50}, role="outro 0", names=("heart",), text=last)
    else:
        s.pic(*at(0), "Outro, line 1: a gold heart", P("heart", 0, gold, 230), {11: 50}, role="outro 0", names=("heart",))
    s.pic(*at(1), "Outro, line 2: the heart, beating", P("heart", 0, ("red", "yellow"), 200), {11: 40}, role="outro 1", names=("heart",))
    s.pic(*at(1, 1.3), "Outro, line 2: bigger", P("heart", 1, ("red", "yellow"), 270), {11: 40}, role="outro 1", names=("heart beat",))
    s.pic(*at(1, 2.6), "Outro, line 2: family: three people, waving", P("people", 2, gold, 250), {11: 60}, role="outro 1", names=("people",))
    s.pic(*at(2), "Outro, line 3: the sun, turning slowly", P("sun", 0, gold, 250), {6: 135}, role="outro 2", names=("sun",))
    s.pic(*at(3), "Outro, line 4: two people, hand in hand, turning like a coin", P("couple", 0, gold, 250), {8: 150}, role="outro 3", names=("couple",))
    away = s.key("outro 3")
    if away:
        s.pic(67, 3.0, "Outro, line 4: birds over its last word (Futural, champagne)", P("birds", 0, ("white", "yellow"), 150, y=160) +
              word(away, "champagne", 60, 170, 280, y=-130), {11: 70}, role="outro 3", names=("birds",), text=away)
    else:
        s.pic(67, 3.0, "Outro, line 4: three birds get away", P("birds", 0, ("white", "yellow"), 270), {9: 140, 11: 60}, role="outro 3", names=("birds",))
    s.pic(*at(4, 0.2), "Outro, line 5: a heart, whole, gold", P("heart", 1, gold, 240), {11: 50}, role="outro 4", names=("heart",))
    s.frame(69, f"The title: '{WORD}' under a star, in gold (Roman Duplex, champagne)", P("star", 0, ("yellow", "white"), 105, y=200) +
            word(WORD, "champagne", 120, 170, 310, y=-110, font="Roman Duplex"), {11: 60, 5: 110}, beat=0.3, text=WORD)
    s.dark(bar(70, 2.6), "end")


def steady(built: list[show.Cue]) -> None:
    """Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
    short-lived frame is caught mid-pulse, as a dot. If that leaves it still, it gets a gentle warp."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[11] = 40


SCORE = (_intro, _beat_in, lambda s: _quatrain(s, 0), lambda s: _quatrain(s, 1), lambda s: _quatrain(s, 2), _hook, _verse2, _chant,
         _switch, _credits, _outro)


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
    rows_ = [f"  {'line':10} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:10} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    if "--sheet" in sys.argv:
        print(sheet(arg or "previews/famous-icons.png"))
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
