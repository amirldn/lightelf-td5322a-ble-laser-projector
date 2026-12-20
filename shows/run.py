"""Run! by MPH, featuring Chris Lorenzo & EV: a laser show scored to the song, bar by bar.

The song is NOT in the repo (buy it; put the MP3 at music/run.mp3, which git ignores), and neither are its words
(a pasted lyrics page at music/run-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show,
written against a beat grid measured from the track: 135.0 BPM, the first downbeat at 0.296 s, so bar n starts at
0.296 + 1.7778 n seconds. The returning low hit leads bars 24, 48, 76, 92 and 100 by half a beat. At the
turn on bar 40 the upper riff lands first, then the bass answers a beat and a half later.

The song is two-step garage: fast, swung and punchy, with a panicking voice. So this show is not the Delilah one
in new colours. What is its own:

  * Pictures lead, on the words. Every sung line gets the thing it names, drawn as a single-stroke pictogram
    (shows/icons.py) that is WHOLE on the wall as the word that names it starts, and its key word beside or after
    it where there is room. The verse comes at a line a bar and gets two looks a line, each with a motion of its
    own: an eye swimming out of focus and then seen double (two colours, out of register), a dizzy face and a
    spiral spinning, a trembling hand and the chequered flag, a heart that beats, traces a heartbeat, breaks in two
    with a skull between the halves (the time the line ends on its question) and after that pounds. Each time a
    line comes round it gets other pictures and hotter colours: cyan, green, gold, red. The bridge asks its
    questions in pictures too (a room whose walls step in a syllable at a time, friends, a map pin, strangers
    who multiply, question marks, a rocket among sparkles); the drops throw in a bar of runners, a skull, a
    heart, the flag between the beam looks. `python -m shows.run --pictures` lists every one and how near its
    word it lands.
  * The count. Before each drop the voice counts in, off the beat. The numbers slam in one at a time ON the
    counted syllables, each in its own frame, and the title word hits as it is shouted. After a moment of dark
    the first crossed rays light up on the bass pickup. All thirty rays are in place on the downbeat.
  * Running. The beam patterns between the words run: strides scanning sideways, gates rushing past, ladders,
    rails; `double` is two of everything drifting apart (the song's double vision), `closing` is walls stepping
    inwards (its room closing in), which the bridge's box of beams does line by line and the second build does
    for seven bars.
  * Colour: green and white (go!), red for the alarm, a gold flash to close a phrase, violet for the bridge. The
    whole rainbow waits for the last drop at bar 76.

The credits (the last six bars, over the stripped-back riff): MPH, then CHRIS LORENZO & EV, then the title.

Where the words go was measured on the song, not guessed from its structure: the sparse parts from spectrograms
and the harmonic energy in the voice band, the counts and the two short lines in the drop from what stands out
against the riff. `ONSETS` below holds every one, as bar and beat. `.venv/bin/python -m shows.run --slots
--no-words` prints where each line lands without printing the line. The words inside a line that get a picture
(`WORDS`, and the verse's HEAD/SECOND/HALF/KEY/LAST) were read off spectrograms of the sparse passes, to about a
quarter of a beat: less sure than the line onsets, and the same positions are assumed where the build is noisy.
"""

from __future__ import annotations

from pathlib import Path

from lightelf import art, show

from . import brand, icons, motion
from .lyrics import Slot, assign, parse_lyrics
from .motion import (BLUE, CYAN, GOLD, GREEN, MAGENTA, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, Look, busy, spec)
from .nye_countdown import year_rainbow

TITLE = "Run!"
ARTIST = "MPH"
CREDITS = ("MPH", "CHRIS LORENZO & EV")           # the producer, then the featured artists: the outro thanks them
AUDIO = "music/run.mp3"
LYRICS_FILE = Path(__file__).resolve().parent.parent / "music" / "run-lyrics.txt"
DURATION = 193.8

BPM = 135.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.296                     # the first downbeat
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro"), (8, "verse"), (16, "build"), (23, "the count"), (24, "drop 1"), (32, "drop 1: double"),
    (40, "drop 1: the turn"), (48, "drop 1: alarm"), (56, "bridge"), (64, "closing in"), (71, "the count"),
    (72, "breathe"), (76, "THE drop"), (84, "the drop: weave"), (92, "the drop: fans"), (100, "credits")]
DROPS = (40, 48, 92, 100)                    # bars whose downbeat lands out of a blackout cue
SLAMS = (24, 76)                             # bars the count runs into: the dark is the head of the drop's own frame
BLACKOUT = 0.72                              # seconds of dark before a drop (the reel: 0.70-0.74)
TURN_DARK = 1.10                             # including time to switch from a blackout to a Program list
SHOUT = "RUN!"                               # the title word, shouted into each drop
OWN_WORDS = ("RUN", "2027", "1", "2", "3", "4")    # plus CREDITS

# Where the voice is, measured on the song: (bar, beat) of each onset.
COUNT = (-0.55, 0.55, 1.6)                   # the count of three, in beats from the downbeat of bars 23 and 71
COUNT4 = (-0.55, 0.6, 1.55, 2.5)             # the count of four, from bars 31 and 83
SHOUT_AT = {23: 2.4, 71: 2.4, 75: 2.5}       # the shouted title word (bar: beat)
ONSETS = {
    "verse": [(7 + k, 3.0) for k in range(8)],             # a line a bar, each starting a beat before the bar line
    "build": [(15 + k, 3.0) for k in range(7)],
    "drop": [(32, 0.0), (33, 3.0), (36, 0.0), (37, 3.0)],  # a shout on the downbeat, a short line into the next bar
    "bridge": [(57, 0.65), (58, 1.2), (59, 1.15), (60, 0.55), (61, 0.9), (62, 1.0)],
    "calm": [(72, 3.9), (74, 2.95)],
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every vocal phrase in the song, in order. Only the shouted title word has words of ours; the rest wait
    for the lyrics file (without it the beams play there instead, and the counts are just numbers)."""
    def at(key, i):
        n, beat = ONSETS[key][i]
        return n + beat / 4

    S = Slot
    return [
        *[S(at("verse", k), 3, "line", ("verse", 0), role=f"verse {k}") for k in range(8)],
        *[S(at("build", k), 3, "line", ("build", 0), role=f"build {k}") for k in range(7)],
        S(23 + COUNT[0] / 4, 2.4, "line", ("build", 0), role="count 0"),
        S(23 + SHOUT_AT[23] / 4, 1, "adlib", ("build", 0), "RUN", role="shout 0"),
        S(31 + COUNT4[0] / 4, 3.3, "line", ("drop", 0), role="count4 0"),
        S(at("drop", 0), 1, "line", ("drop", 0), role="shout-line 0"), S(at("drop", 1), 1.3, "line", ("drop", 0), role="short 0"),
        S(at("drop", 2), 1, "line", ("drop", 0), role="shout-line 1"), S(at("drop", 3), 1.3, "line", ("drop", 0), role="short 1"),
        *[S(at("bridge", k), beats, "line", ("bridge", 0), role=f"bridge {k}")
          for k, beats in enumerate((3.3, 2.8, 2.8, 3.4, 3.1, 3.9))],
        S(71 + COUNT[0] / 4, 2.4, "line", ("build", 1), role="count 1"),
        S(71 + SHOUT_AT[71] / 4, 1, "adlib", ("build", 1), "RUN", role="shout 1"),
        S(at("calm", 0), 1.4, "line", ("build", 1), role="calm 0"), S(at("calm", 1), 2.05, "line", ("build", 1), role="calm 1"),
        S(83 + COUNT4[0] / 4, 3.3, "line", ("drop", 1), role="count4 1"),
    ]


def lyrics_source() -> str:
    """The pasted lyrics page at music/run-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    return out, assign(out, sections, pinned)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at, and what the show does there. words=False prints
    lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':13} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'whose':5}  " + ("words" if words else "letters")]
    for s in table:
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:13} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   "
                    f"{'yours' if s.yours else 'ours' if s.text else '-':5}  "
                    f"{(s.text if words else len(s.text)) if s.text else '(beams)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- beam patterns of this song's own (the kit's take the same arguments) ---------------------------------------

def runner(a=GREEN, b=WHITE, k=0):
    """Running: strides (a slash, a V, steps, a zigzag) scanning sideways flat out, a new stride every eighth."""
    pics = (motion.DIAG, motion.VEE, motion.STAIRS, motion.ZIGZAG, motion.DASH, motion.VEE, motion.DIAG, motion.ZIGZAG)
    return [spec(pics[(i + k) % 8], color=(a, b)[i % 2], hmove=(235, 248)[k % 2], rotate=(64, 56, 64, 8)[i % 4],
                 size=(0, 24)[i % 2]) for i in range(8)]


def double(a=WHITE, b=GREEN, k=0):
    """Double vision: two of everything (twin posts, twin sheets), drifting apart and together on the eighths
    while the pair turns."""
    pics = ((motion.SIDES, motion.RAILS), (motion.RAILS, motion.SIDES), (motion.SIDES, motion.X))[k % 3]
    return [spec(pics[i // 4 % 2], color=(a, b)[i % 2], size=(0, 44, 88, 44)[i % 4], zoom=175, rotate=(64, 60, 64, 4)[i % 4],
                 hmove=(0, 200, 0)[k % 3], vmove=(205, 0, 0)[k % 3]) for i in range(8)]


def closing(a=VIOLET, b=WHITE, k=0, n=8):
    """The room closing in: walls (a box, twin posts, an octagon, a ceiling and floor) stepping inwards across
    the bar, the last step the accent; then it starts again from the edges."""
    pic = (motion.BOX, motion.SIDES, motion.OCTAGON, motion.RAILS)[k % 4]
    return [spec(pic, size=round(190 * i / (n - 1)), color=b if i == n - 1 else a, rotate=(64 - (k % 2) * 3 * i) % 65,
                 vmove=(0, 150)[k % 2], zoom=(150, 0)[k % 2]) for i in range(n)]


def gold_end(specs: list[tuple]) -> list[tuple]:
    """Close a phrase: the last step of the bar is a gold starburst."""
    return specs[:-1] + [spec(motion.STAR12, color=GOLD, size=0)]


# --- lettering of this song's own ---------------------------------------------------------------------------------

def twice(text: str, front: str, back: str, budget: int, dx: int = 16, dy: int = -16, scale: float = 0.9) -> list[list[int]]:
    """The same words printed twice, a little apart: seeing double. The copy behind goes out first."""
    a = motion.lettering(text, "Futural", back, 130 * scale, budget=budget // 2, width=310 * scale)
    b = motion.lettering(text, "Futural", front, 130 * scale, budget=budget - len(a), width=310 * scale)
    return art.shift(a, dx=dx, dy=dy) + art.shift(b, dx=-dx, dy=-dy)


def digit(n: int, x: float, color: str, height: float = 250, y: float = 0, budget: int = 14) -> list[list[int]]:
    return art.shift(motion.lettering(str(n), "Futural", color, height, budget=budget, width=90), dx=x, dy=y)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP, WIRE_HEAD = motion.SEND_GAP, motion.WIRE_HEAD


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves: words that land with whatever points
    there is room for, and the count. (Pictures on the words are motion.Score.picture; beams that give way when
    a drawn frame was just sent are motion.Score.fill.)"""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def hit(self, at: float, label: str, text: str, look: Look, motion_=None, rays: str | None = "yellow", most: int = 70,
            private: bool = False) -> show.Cue:
        """A word that is complete at `at` seconds, with whatever points the wire has room for since the cue
        before: big, and with rays bursting round it if they fit."""
        room = min(most, self.room(at))
        burst = motion.rays_round(6, rays, 262, motion.E, 0.85) if rays else []
        if room - len(burst) < motion.floor_cost(text, "Futural") * 1.3:
            burst = []
        font = look.font if motion.readable(text, look.font, room - len(burst)) else "Futural"
        word = motion.block(text, font, look.scheme, max(8, room - len(burst)), scale=(0.86 if burst else 1.0) * look.scale)
        quote = "" if private else f" '{text}'"
        return self._add(show.frame(at, f"{label}:{quote} ({font}, {look.scheme})", word + burst, motion_ or {5: 110}), text=text)

    def count(self, n: int, digits: int, label: str, colors, shout: tuple[str, Look] | None = None, shout_at: float | None = None,
              pre: tuple[float, list] | None = None, hands: bool = False) -> None:
        """The count into bar n + 1: every counted number its own small frame, complete as its syllable is heard
        (COUNT / COUNT4, measured). One frame per number, not one frame paced with blanked points: on the real
        laser a frame that is still arriving loops everything received so far, waits included, so numbers drawn
        that way showed late, together, or not at all (webcam, 2026-12-18). A number takes 0.13 s to send and
        the projector wants 0.35 s between commands, and the syllables can be closer than that, so the numbers
        are placed back from the last one: each lands on its syllable or a little before it, never after.
        shout: the word shouted after a count of three, sharing the 3's frame (`shout_at` beats is when it is
        heard; SHOUT_AT, measured, by default). pre: (seconds, points) of a picture that comes up with the 1, in its frame.
        hands: count on a hand instead of digits, one more finger up on each number (the open hand is four)."""
        beats = COUNT4 if digits == 4 else COUNT
        xs = (-246, -82, 82, 246) if digits == 4 else (-200, 0, 200)
        y, h = (0, 200) if digits == 4 else (150, 190)
        if hands:
            laser = {"gold": "yellow", "violet": "purple", "fire": "red"}   # scheme names -> the projector's own
            frames = [P("fingers", i, (laser.get(colors[i % len(colors)], colors[i % len(colors)]),) * 2, 210 if digits == 4 else 170, y=(0 if digits == 4 else 160))
                      for i in range(digits)]
        else:
            frames = [digit(i + 1, xs[i], colors[i % len(colors)], h, y, budget=10) for i in range(digits)]
        lands = [bar(n, b) for b in beats[:digits]]
        whats = [f"{i + 1} finger{'s' if i else ''} up" if hands else str(i + 1) for i in range(digits)]
        if pre:
            frames[0], whats[0] = pre[1] + frames[0], "1, with the picture"
        # a gentle wave, not the size pulse (cnf 5): a frame up for half a second is caught mid-pulse, sometimes as
        # a dot (webcam, 2026-12-18); the wave moves it and keeps it full size
        motions = [{11: 40}] * digits
        if shout:
            # the voice puts the 3 and the shout ~0.27 s apart, closer than two frames can land: they share
            # one, landing between them (the 3 a touch late, the word a touch early)
            text, look = shout
            # 26 points is the least that keeps every letter whole; under a hand it sits a little lower
            word = art.shift(motion.lettering(text, look.font, look.scheme, 210, budget=26, width=300), dy=-160 if hands else -90)
            named = f"'{text}'" if text == SHOUT else "the page's word"   # a word from the lyrics page stays out of labels
            frames[-1] = frames[-1] + word
            lands[-1] += 0.5 * (bar(n, SHOUT_AT[n] if shout_at is None else shout_at) - lands[-1])
            whats[-1] = f"{'3 fingers' if hands else '3'} and {named} as it is shouted ({look.font}, {look.scheme})"
            motions[-1] = {11: 60}
        send = [show.build([show.frame(10.0, "", f, m)])[0].seconds for f, m in zip(frames, motions)]
        room = show.COMMAND_GAP_SECONDS + show.MIN_SLACK_SECONDS + 0.01
        for i in range(digits - 2, -1, -1):          # back from the last: room to send the next one after this
            lands[i] = min(lands[i], lands[i + 1] - send[i + 1] - room)
        for at, points, what, motion_, i in zip(lands, frames, whats, motions, range(digits)):
            self._add(show.frame(at, f"{label}: {what}", points, motion_),
                      text=f"3 {shout[0]}" if shout and i == digits - 1 else str(i + 1))


def _after(s: Score, n: int, label: str, specs: list[tuple]) -> None:
    """The bar after a drawn look at bar n: its pattern lands a beat early (a Program list needs three beats
    after a frame), its last beat first as a pickup, so its accents still fall on bar n + 1's beats."""
    s.beams(n, label, motion.pickup(specs)[:16], 5, beat=3)


def knot(budget: int = 60, size: int = 300, y: int = 40):
    """The A-Knot, white and upright (the brand's rule)."""
    return brand.knot("white", size=size, y=y, budget=budget)


def _shout_word(s: Score, role: str) -> str:
    """The shouted word: the lyrics' own aside if the page has one, else the title's."""
    said = (s.said(role) or "RUN").upper().rstrip("!")
    return said + "!"


def _intro(s: Score) -> None:
    """Bars 0-7: plucks only. One sheet of light, then two, then it starts to run."""
    m = motion
    s.dark(-1.0, "dark")
    s.beams(0, "Intro: ONE white sheet, turning and scanning", m.beam(WHITE, 0))
    s.beams(1, "Intro: it turns green and tips over", m.beam(GREEN, 1))
    s.beams(2, "Intro: two: an X opening to a cross, spinning", m.twin(GREEN, WHITE, 0))
    s.beams(3, "Intro: double vision: twin posts drift apart and together", double(WHITE, GREEN, 0))
    s.beams(4, "Intro: a rotor blade on the sixteenths", m.sweep(GREEN, WHITE, 0))
    s.beams(5, "Intro: four beams clicking round, pumping", busy(m.cross_click(GREEN, WHITE, 0)))
    s.picture("Intro: it starts to run: a runner, mid-stride", [(bar(6), P("runner", 0, ("green", "white"), 250))], {11: 90, 5: 215}, names=("runner",))
    s.beams(7, "Intro: a fan thrown side to side", m.fan_scan(GREEN, CYAN, 0))


# --- the pictures: which words get one, and when they are sung -------------------------------------------------------
# The show is led by pictures: every sung line gets the thing it names (shows/icons.py), whole on the wall as the
# word that names it starts, and its key word beside or after it where there is room. Which picture goes with which
# line is decided here by section and line number; the words themselves stay in the lyrics file.

# A verse line has the same rhythm every time (two words, a breath, then the rest). Beats after the line's onset:
HEAD, SECOND, HALF, KEY, LAST = 0.0, 0.5, 2.0, 2.5, 2.75    # word 1, word 2, the second half, its last word, a later last word
# (bar, beat) of the words that get a picture in the bridge and the two calm lines (read off spectrograms)
WORDS = {
    "bridge 0": ((57, 1.0), (57, 2.0), (57, 2.5), (57, 3.0)),
    "bridge 1": ((58, 1.2), (58, 2.5)),
    "bridge 2": ((59, 1.15),),
    "bridge 3": ((60, 0.55), (60, 2.0)),
    "bridge 4": ((61, 0.9), (61, 1.7), (61, 2.5)),
    "bridge 5": ((62, 1.75), (62, 3.0)),
    "calm 0": ((73, 0.5),),
    "calm 1": ((74, 2.95),),
}
HUES = (("cyan", "white"), ("green", "white"), ("yellow", "green"), ("red", "yellow"))     # each time round is hotter
P = icons.icon


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default) without its punctuation, or None."""
    words = [w.strip(",.?!") for w in (text or "").split()]
    return words[n] if words else None


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0) -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, "Futural", scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(text: str, room: int, colors=("cyan", "red"), gap: float = 24, height: float = 180) -> list[list[int]]:
    """A word seen double: a sharp copy and a rougher ghost of it in another colour, out of register."""
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=285 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 0.4, back=motion.hard_fit(front, room - len(front)))


def apart(points: list[list[int]], by: float) -> list[list[int]]:
    """The left and right halves of a picture pushed `by` further apart (a broken heart making room)."""
    return [[p[0] + (by if p[0] > 0 else -by), p[1], p[2], p[3]] for p in points]


def _vision(put, room, p, c, first, last) -> None:
    """Verse line 1: sight going. An eye; then it is seen double."""
    if p == 0:
        put(HEAD, "an eye, swimming out of focus", P("eye", 0, c, 250), {11: 150, 5: 110}, names=("eye",))
        put(KEY, "two pairs of eyes, out of register: double vision", icons.double_vision(P("eyes", 0, c, 255), 26, ("cyan", "red"), 10),
            {11: 60, 5: 110}, names=("eyes", "double vision"))
    elif p == 1:
        lid = P("eye", 3, c, 175, y=165)
        if last:      # one frame: the doubled word needs all the points a bar has, so the eye goes out ahead of it in the same frame
            put.parts("a narrowed eye, blurred; then under it the line's last word seen double, two colours out of register",
                      [(HEAD, lid), (KEY, art.shift(seen_double(last, 136, ("green", "red"), 22, 170), dy=-150))], {11: 110, 5: 110}, text=last,
                      names=("eye", "double vision"))
        else:
            put(HEAD, "a narrowed eye, blurred on a hard warp", P("eye", 3, c, 250), {11: 190}, names=("eye",))
            put(KEY, "a pair of eyes seen double", icons.double_vision(P("eyes", 3, c, 255), 22, ("green", "red"), 8), {11: 50, 5: 110},
                names=("eyes", "double vision"))
    elif p == 2:
        put(SECOND, "a pair of eyes looking about", P("eyes", 1, c, 275), {11: 110, 5: 110}, names=("eyes",))
        put(KEY, "one eye seen double, tumbling", icons.double_vision(P("eye", 2, c, 235), 36, ("yellow", "red"), 14), {7: 150, 11: 40},
            names=("eye", "double vision"))
    else:
        put(HEAD, "an eye seen double, wide apart, swimming", icons.double_vision(P("eye", 0, c, 235), 46, ("red", "yellow")), {11: 170, 5: 110},
            names=("eye", "double vision"))
        put(KEY, "two pairs of eyes, wide apart, riding a wave", icons.double_vision(P("eyes", 2, c, 240), 40, ("yellow", "red"), 16),
            {11: 150, 5: 200}, names=("eyes", "double vision"))


def _spinning(put, room, p, c, first, last) -> None:
    """Verse line 2: the head going round. A dizzy face, a spiral; then the mess."""
    tangle = lambda k, size=250, y=0: P("scribble", k, c, size, y=y)
    if p == 0:
        put(SECOND, "a dizzy face, spinning", P("dizzy", 0, c, 250), {6: 150}, names=("dizzy",))
        if last:
            put(KEY, "its last word, shaken on a hard warp", word(last, "aqua", min(58, room(KEY))), {11: 170, 5: 110}, text=last)
        else:
            put(KEY, "a tangle, tumbling", tangle(0), {7: 150, 8: 205}, names=("scribble",))
    elif p == 1:
        put(HEAD, "a spiral, spinning and pumping", P("spiral", 0, c, 260), {6: 200, 5: 110}, names=("spiral",))
        if last:
            n = min(86, room(KEY)) - icons.cost("dizzy")
            put(KEY, "the dizzy face over its last word", P("dizzy", 2, c, 165, y=95) + word(last, "toxic", n, 120, 270, y=-200), {11: 70, 5: 110},
                text=last, names=("dizzy",))
        else:
            put(KEY, "the dizzy face, tipping over", P("dizzy", 2, c, 250), {6: 136, 11: 40}, names=("dizzy",))
    elif p == 2:
        put(HEAD, "a spiral a quarter turn on, spinning faster", P("spiral", 1, c, 270), {6: 230, 5: 110}, names=("spiral",))
        if last:
            n = min(86, room(KEY)) - icons.cost("scribble")
            put(KEY, "a tangle over its last word", tangle(1, 160, 100) + word(last, "lime", n, 120, 270, y=-200), {11: 120, 5: 110}, text=last,
                names=("scribble",))
        else:
            put(KEY, "a tangle, tumbling", tangle(1), {7: 150, 8: 205}, names=("scribble",))
    else:
        put(SECOND, "the dizzy face, spinning flat out", P("dizzy", 1, c, 260), {6: 215}, names=("dizzy",))
        put(KEY, "a tangle and an exclamation mark, tumbling on both axes", tangle(2, 200) + P("exclaim", 1, ("yellow", "red"), 150, x=265),
            {7: 160, 8: 230}, names=("scribble", "exclaim"))


def _racing(put, room, p, c, first, last) -> None:
    """Verse line 3: hands that shake; a mind that races (the chequered flag)."""
    if p == 0:
        put(HEAD, "a hand, shaking", P("hand", 1, c, 235), {11: 200}, names=("hand",))
        put(KEY, "a chequered flag, waving", P("flag", 0, ("white", "green"), 255, x=20), {11: 140}, names=("flag",))
    elif p == 1:
        put(SECOND, "two hands, trembling", P("hands", 0, c, 290), {11: 200}, names=("hands",))
        put(KEY, "a stopwatch beside the chequered flag", P("stopwatch", 1, c, 150, x=-170, y=10) + P("flag", 1, ("white", "green"), 165, x=175),
            {11: 90, 5: 110}, names=("stopwatch", "flag"))
    elif p == 2:
        put(HEAD, "a hand thrown the other way, shaking harder", P("hand", 2, c, 245), {11: 225}, names=("hand",))
        put(KEY, "a runner making for the chequered flag", P("runner", 0, c, 170, x=-175) + P("flag", 0, ("white", "yellow"), 175, x=175),
            {11: 120, 5: 110}, names=("runner", "flag"))
    else:
        put(SECOND, "two hands, shaking flat out", P("hands", 1, c, 300), {11: 235}, names=("hands",))
        put(KEY, "the chequered flag in fire colours, the stopwatch running out", P("flag", 1, ("yellow", "red"), 185, x=-150)
            + P("stopwatch", 3, c, 140, x=185, y=10), {11: 170, 5: 110}, names=("flag", "stopwatch"))


def _heart(put, room, p, c, first, last) -> None:
    """Verse line 4: the heart. It beats; the time the line ends on its question it breaks and a skull comes up
    between the halves; after that it pounds."""
    red = ("red", "white")
    trace = lambda k, y, size=300: P("ecg", k, ("green",) if p == 0 else ("yellow",), size, y=y, steps=3)
    if p == 0:
        put(HEAD, "a heart, beating", P("heart", 0, red, 235), {5: 110}, names=("heart",))
        put(HALF, "the heart bigger, a heartbeat tracing itself across under it", P("heart", 1, red, 160, y=140) + trace(0, -230, 220), {5: 110, 11: 30},
            names=("heart", "ecg"))
    elif p == 1:
        put(HEAD, "a heart, beating", P("heart", 1, red, 240), {5: 110}, names=("heart",))
        halves = apart(P("heart", 3, red, 160, y=10), 150)
        put.parts("the heart breaks in two, and a skull comes up between the halves", [(HALF, halves), (LAST, P("skull", 0, ("white", "red"), 170))],
                  {5: 110, 11: 30}, names=("broken heart", "skull"))
    else:
        put(HEAD, "a heart, pounding", P("heart", 1, ("red", "yellow"), 270), {5: 215}, names=("heart",))
        burst = [p for p in motion.rays_round(8, "yellow", 250, 325) if p[1] > 0]
        put(HALF, "the heart bursting out of rays, two beats on the monitor", P("heart", 1, red, 125, y=150) + burst + trace(1, -150, 200),
            {5: 110, 11: 40}, names=("heart", "ecg"))


LINES = (_vision, _spinning, _racing, _heart)


def _verse(s: Score) -> None:
    """Bars 8-22: the verse twice (8-15), then twice more as the build (16-22) while the noise rises. A line a
    bar, two looks a line: the picture of what it names, whole as the word starts, then a second picture or its
    key word on the second half. Each time a line comes round it gets other pictures and hotter colours."""
    for k in range(15):
        role = f"verse {k}" if k < 8 else f"build {k - 8}"
        i, p = k % 4, k // 4
        name = f"{'Verse' if k < 8 else 'Build'}, line {i + 1} (time {p + 1})"
        t = lambda beats, role=role: bar(s.slots[role].bar, beats)

        def put(beats, what, points, motion_, text=None, names=(), role=role, name=name, t=t):
            s.picture(f"{name}: {what}", [(t(beats), points)], motion_, text=text, role=role, names=names)

        def parts(what, timed, motion_, text=None, names=(), role=role, name=name, t=t):
            s.picture(f"{name}: {what}", [(t(beats), points) for beats, points in timed], motion_, text=text, role=role, names=names)

        put.parts = parts
        said = s.said(role)
        LINES[i](put, lambda beats, t=t: s.room(t(beats)), p, HUES[p], key_word(said, 0), key_word(said))


def _drop_frame(s: Score, n: int, label: str, points, motion_) -> None:
    """The look on a drop's downbeat: a blackout cue and then the frame where there is time for both, else
    one frame that is dark first."""
    cue = show.encode(show.frame(bar(n), label, points, motion_))
    last = s.last(bar(n))
    if last is None or bar(n) - cue.seconds - BLACKOUT - 0.07 - last.at >= SEND_GAP + 0.6:
        s.drop(n, label, points, motion_)
    else:
        s.slam(n, label, points, motion_)


def _picture_bar(s: Score, n: int, label: str, first, second, motion_, then: str, specs: list[tuple], names=()) -> None:
    """A bar of pictures inside a drop: one on the downbeat, the next (its other step, or another picture) on
    the half bar, each with its own motion; then the beams come back on beat 1 of the next bar (a Program list
    needs three beats after a frame) with the last three beats of their pattern."""
    a, _, b = label.partition(" / ")
    m1, m2 = motion_ if isinstance(motion_, tuple) else (motion_, motion_)
    s.picture(a, [(bar(n), first)], m1, names=names[:1])
    s.picture(a.split(": ")[0] + ": " + b, [(bar(n, 2), second)], m2, names=names[-1:])
    s.beams(n + 1, then, specs[len(specs) // 4:], 3, beat=1)


def _counted_star(s: Score, n: int, label: str, colors: tuple, spin: int) -> None:
    """Spread the first four diameters across the wall while the rest of the star is still arriving."""
    rays = motion.radial(30, colors)
    order = (0, 7, 4, 11, 2, 9, 6, 13, 1, 8, 5, 12, 3, 10, 14)
    star = [point for i in order for point in rays[2 * i:2 * i + 2]]
    s.slam(n, label, star, {6: spin, 5: 110})


def _turn(s: Score, n: int, label: str, steps: list[tuple]) -> None:
    """Bar 40 opens on the riff. The other turns catch the kick an eighth early."""
    beat = 0 if n == 40 else -.5
    s.dark(bar(n, beat) - TURN_DARK, f"blackout before bar {n}")
    s.beams(n, label, steps, 2, beat=beat)


def _drop1(s: Score) -> None:
    m = motion
    star = lambda i: spec(m.STAR8, color=(WHITE, GREEN)[i % 2], rotate=(64 - 5 * i) % 65, zoom=220)
    gw = ("green", "white")
    s.count(23, 3, "The count, under a pounding heart", ("white", "green", "gold"),
            (_shout_word(s, "shout 0"), Look("hit", "Futural", "alarm")), pre=(bar(22, 3.0), P("heart", 1, ("red",), 95, y=-135)))
    _counted_star(s, 24, "DROP 1: a thirty-beam star, green and white, spinning and pumping",
                  ("white", "green", "cyan", "green"), 215)
    s.beams(24, "Drop 1: the star breaks into running strides", busy(runner(GREEN, WHITE, 0))[:6], 2, beat=2.5)
    s.beams(25, "Drop 1: the lattice chase", m.lattice(GREEN, WHITE, 0), 3.5, beat=.5)
    _picture_bar(s, 26, "Drop 1: a runner, mid-stride / the runner's other stride, further on", P("runner", 0, gw, 230, x=-130),
                 P("runner", 1, gw, 230, x=120), {11: 90, 5: 215}, "Drop 1: strides running sideways", busy(runner(GREEN, WHITE, 0)), ("runner",))
    s.beams(28, "Drop 1: the star strobes at a third of a beat", m.star_strobe(WHITE, GREEN, 1))
    s.beams(29, "Drop 1: steps and zigzags running, a gold flash to close the phrase", gold_end(busy(m.ladder(GREEN, WHITE, 0))))
    s.riser(30, "Riser: the star strobes, the cuts tightening into the count", star, 4, 0.3, 0.1)
    s.count(31, 4, "The count of four", ("white", "green", "gold", "red"))

    # bars 32-39: a shout on the downbeat, the short line a bar and three beats later; twice
    shout, short = s.said("shout-line 0"), s.said("short 0")
    if shout:
        s.hit(bar(32, 0.5), "Drop 1 (your line), bursting out of rays", shout.upper(), Look("hit", "Script", "gold"), private=True)
        s.fill(33, "Drop 1: double vision, twin posts", double(WHITE, GREEN, 1))
    else:
        s.slam(32, "Drop 1 again: a star, red and white", m.radial(18, ("red", "white")), {6: 200, 5: 110})
        _after(s, 32, "Drop 1: double vision, twin posts", double(WHITE, GREEN, 1))
    if short:
        at, last = bar(33, 3.0), key_word(short)
        s.picture("Drop 1 (your line): its last word seen double, wide apart", [(at, seen_double(last, min(120, s.room(at)), ("cyan", "red"), 30, 200))],
                  {11: 50, 5: 110}, text=last, role="short 0", names=("double vision",))
        s.picture("Drop 1: an eye seen double, the two sliding together", [(bar(34, 1.0), icons.double_vision(P("eye", 0, gw, 240), 14, ("cyan", "red"), 6))],
                  {11: 110, 5: 110}, role="short 0", names=("eye", "double vision"))
    else:
        s.fill(34, "Drop 1: curtains of beams scanning", busy(m.curtain(GREEN, WHITE, 0), "flip"))
    s.fill(35, "Drop 1: pinwheels flat out", busy(m.pinwheel(GREEN, WHITE, 0)))
    shout, short = s.said("shout-line 1"), s.said("short 1")
    if shout:
        s.hit(bar(36), "Drop 1 (your line), handwritten, rippling", shout, Look("hit", "Cursive", "alarm"), {5: 110, 11: 60}, rays=None,
              most=96, private=True)
        s.fill(36, "Drop 1: the star strobes", m.star_strobe(WHITE, GREEN, 0)[:6], 1.5, beat=2.5)
    else:
        s.fill(36, "Drop 1: the star strobes", m.star_strobe(WHITE, GREEN, 0))
    if short:
        s._add(show.frame(bar(37, 3.0), "Drop 1 (your line): printed twice, one above the other, flipping",
                          twice(short, "gold", "red", 124, dx=0, dy=-70, scale=0.9), {7: 150, 11: 30}), text=short, role="short 1")
    else:
        s.fill(37, "Drop 1: four stars on the sixteenths", m.star_chase(WHITE, GREEN, 0))
    rise = lambda i: spec(m.STAR12, color=(WHITE, GREEN, RED)[i % 3], rotate=(64 - 7 * i) % 65, zoom=230)
    if short:
        s.riser(38, "Riser: the star strobes faster and faster", rise, 4, 0.3, 0.1, beat=2)
    else:
        s.riser(38, "Riser: rings collapsing, on and off", lambda i: spec(m.RING, "arcs", color=(GREEN, WHITE)[i % 2],
                                                                           size=(0, 60, 120, 180)[i % 4], rotate=200), 4, 0.3, 0.2)
        s.riser(39, "Riser: the star strobes faster and faster", rise, 2.2, 0.2, 0.1)

    # bars 40-47: the turn (the hats drop out for a bar, then it is all back)
    # Nine tenths. Step eight reopens on the delayed kick, after a dark step.
    _turn(s, 40, "The turn: blades split, then the bass opens the fan",
          m.scissor(WHITE, GREEN, 0)[:6] + [m.OFF, spec(m.STAR12, color=WHITE, zoom=228), spec(m.FAN5, color=CYAN)])
    s.frame(40, "DROP 1, the turn: fans from both corners cross, tumbling", m.corner_fans(4, ("green", "white", "cyan")), {7: 190}, beat=2.5)
    s.beams(41, "Drop 1: the scissor opens and closes", busy(m.scissor(GREEN, WHITE, 0))[:6], 3, beat=1)
    _picture_bar(s, 42, "Drop 1: a skull / the skull's jaw drops", P("skull", 0, ("white", "green"), 250), P("skull", 1, ("white", "green"), 250),
                 ({11: 60, 5: 215}, {11: 120, 5: 215}), "Drop 1: the walls close in", closing(WHITE, GREEN, 0), ("skull",))
    _picture_bar(s, 44, "Drop 1: a heart / the heart bigger: it beats on the half bar", P("heart", 0, ("red",), 230), P("heart", 1, ("red",), 290),
                 ({5: 215}, {5: 240, 11: 40}), "Drop 1: ceiling and floor, a gold flash", gold_end(busy(m.rails(GREEN, WHITE, 1))), ("heart",))
    s.riser(46, "Riser: gates on and off, red creeping in", lambda i: spec(m.OCTAGON, color=(GREEN, RED)[i % 2],
                                                                         size=(0, 60, 120, 180)[i % 4], rotate=(64 - 6 * i) % 65), 4, 0.3, 0.2)
    s.riser(47, "Riser: a red star, faster", lambda i: spec(m.STAR12, color=(RED, WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230),
            2.2, 0.2, 0.1)

    # bars 48-55: alarm (red), then the riff strips back: the A-Knot, the year
    _turn(s, 48, "Alarm: red bars snap into white rails",
          m.curtain(WHITE, RED, 0)[:4] + m.rails(RED, WHITE, 1)[:4])
    s.frame(48, "DROP 1, alarm: red and white curtains of beams", art.combine(
        m.posts((-320, -240, -160, 160, 240, 320), "red"), m.posts((-80, 0, 80), "white")), {8: 215}, beat=2.5)
    s.beams(49, "Drop 1: red curtains scanning", busy(m.curtain(RED, WHITE, 1), "flip")[:6], 3, beat=1)
    s.frame(50, "The riff strips back: the A-Knot inside a burst of green rays",
            art.combine(knot(60, 330, 0), m.radial(12, ("green", "white"), 320, 240)), {5: 110})
    _after(s, 50, "Drop 1: the lattice chase, red and gold", m.lattice(RED, GOLD, 0))
    s.words(52, "The year", "2027", Look("zoom", "Roman Duplex", "fire"), 3)
    _after(s, 52, "Drop 1: the gold star strobes", m.star_strobe(GOLD, RED, 0))
    s.riser(54, "Riser: red curtains strobe", lambda i: spec(m.BARS, color=(RED, WHITE)[i % 2], rotate=(64, 32)[i % 2], hmove=230,
                                                           zoom=215), 4, 0.3, 0.2)
    s.beams(55, "Taking away: the star, a cross, a V, one sheet", busy(m.take_away(RED, WHITE), "twist")[:6], 3)


def _bridge(s: Score) -> None:
    """Bars 56-63: the beat is gone. One thin beam; then six lines, each as the picture of what it asks, every
    part of it landing on its own word: a room whose walls step in, friends and a question mark, a map pin,
    strangers who multiply, question marks, and at the end a rocket tumbling among sparkles. Violet, then
    red, then gold."""
    m = motion
    w = lambda role, i: bar(*WORDS[role][i])
    s.dark(bar(55, 2.9), "silence")
    s.frame(56, "The bridge: one thin violet beam, turning slowly", m.segs([((-320, -320), (40, 60))], "purple"), {8: 150})
    box = lambda half, color: art.to_points([[[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]]], motion.C[color], steps=2)
    s.picture("Bridge, line 1: a room, and its walls step inwards on the next three syllables",
              [(w("bridge 0", 0), P("room", 0, ("purple", "blue"), 300)), (w("bridge 0", 1), box(96, "purple")),
               (w("bridge 0", 2), box(68, "red")), (w("bridge 0", 3), box(40, "white"))], {5: 110, 11: 20}, role="bridge 0", names=("room", "a wall steps in", "a wall steps in", "a wall steps in"))
    s.picture("Bridge, line 2: a question mark, then three friends waving under it",
              [(w("bridge 1", 0), P("question", 0, ("blue", "white"), 120, y=205)), (w("bridge 1", 1), P("people", 0, ("purple", "cyan"), 215, y=-110))],
              {5: 110, 11: 40}, role="bridge 1", names=("question", "people"))
    said = s.said("bridge 2")
    spot = P("pin", 0, ("red", "white"), 150, y=160)
    if said:
        line = art.shift(motion.block(said, "Futural", "ice", min(92, 150 - len(spot)), scale=0.74), dy=-170)
        s.picture("Bridge, line 3: a map pin, and the line written in under it as it is sung", [(w("bridge 2", 0), spot), (w("bridge 2", 0), line, "write")],
                  {5: 110, 11: 36}, text=said, role="bridge 2", names=("pin", "the line"))
    else:
        s.picture("Bridge, line 3: a map pin, then a compass that will not settle", [(w("bridge 2", 0), spot), (bar(59, 2.5), P("compass", 1, ("blue", "red"), 170, y=-150))],
                  {5: 110, 11: 36}, role="bridge 2", names=("pin", "compass"))
    one = lambda k, x, size, y=0: P("stranger", k, ("purple", "red"), size, x=x, y=y)
    s.picture("Bridge, line 4: a stranger with a question mark for a head, then two more either side",
              [(w("bridge 3", 0), one(1, 0, 250)), (w("bridge 3", 1), one(1, -215, 170, -40) + one(1, 215, 170, -40))], {5: 110, 11: 60},
              role="bridge 3", names=("stranger", "strangers"))
    mark = lambda k, x, size: P("question", k, ("red", "purple"), size, x=x)
    s.picture("Bridge, line 5: three question marks, one after another, turning",
              [(w("bridge 4", 0), mark(1, -200, 170)), (w("bridge 4", 1), mark(0, 0, 250)), (w("bridge 4", 2), mark(3, 200, 170))], {6: 140, 5: 110},
              role="bridge 4", names=("question", "question", "question"))
    s.picture("Bridge, line 6: a rocket and a lightning bolt spinning wildly, then sparkles all round them",
              [(w("bridge 5", 0), P("rocket", 1, ("yellow", "red"), 200, x=-40) + P("bolt", 0, ("red",), 150, x=220, y=30)),
               (w("bridge 5", 1), P("sparkles", 0, ("white", "yellow"), 150, x=-215, y=150) + P("sparkle", 0, ("yellow",), 80, x=150, y=-220))],
              {6: 150, 5: 110, 11: 50}, role="bridge 5", names=("rocket", "sparkles"))


def _closing_in(s: Score) -> None:
    """Bars 63-71: seven bars of rising noise and no voice. The walls close in, faster and faster (a room that
    shrinks, then the beams do it); then the count, the shout, and (a fake drop) nothing: black."""
    m = motion
    _after(s, 63, "Closing in: the walls step inwards, twice a bar", busy(closing(VIOLET, WHITE, 0, 4) * 2, "twist"))
    _picture_bar(s, 65, "Closing in: the room, shrinking / the room nearly shut, shrinking", P("room", 0, ("purple", "white"), 310),
                 P("room", 2, ("red", "white"), 310), {5: 70}, "Closing in: twin posts closing, tipping", busy(closing(BLUE, WHITE, 1), "flip"), ("room",))
    s.beams(67, "Closing in: rings falling inwards", busy(m.tunnel(VIOLET, WHITE, 1), "twist"))
    wall = lambda k: lambda i: spec((m.BOX, m.OCTAGON, m.DIAMOND)[k % 3], color=(WHITE, VIOLET, RED)[(i + k) % 3],
                                   size=min(200, 30 * ((i + k) % 7)), rotate=(64 - 5 * i) % 65, zoom=225)
    echo = lambda i: spec(m.SIDES, color=(BLUE, VIOLET)[i % 2], size=110, rotate=235, zoom=220)
    s.riser(68, "Closing in: the box strobes, a step smaller every flash", wall(0), 4, 0.3, 0.2, between=echo)
    s.riser(69, "Closing in: tighter", wall(1), 4, 0.2, 0.1, between=echo)
    s.riser(70, "Closing in: flat out, red in it", wall(2), 3.3, 0.1, 0.1)
    s.count(71, 3, "The count, on a hand", ("white", "violet", "red"), (_shout_word(s, "shout 1"), Look("hit", "Futural", "fire")),
            hands=True)
    s.dark(s.last(bar(72)).at + SEND_GAP + 0.07, "the fake drop: nothing")


def _breathe(s: Score) -> None:
    """Bars 72-75: plucks, and two calm lines. One thin beam; lungs full on the word, and the word under them; the
    A-Knot; a swell that rolls in as the second line is sung; then the shout."""
    m = motion
    s.frame(72, "Breathe: one thin green beam on the first pluck, turning slowly", m.segs([((-320, -320), (40, 60))], "green"), {8: 150},
            beat=0.4)
    at, last = bar(*WORDS["calm 0"][0]), key_word(s.said("calm 0"))
    if last:
        air = P("lungs", 1, ("white", "cyan"), 150, y=120)
        hand = art.shift(motion.lettering(last, "Futural", "frost", 120, budget=72, width=250), dy=-190)
        s.picture("Breathe: a pair of lungs, full on the word, which is written in under them as it is sung", [(at, air), (at, hand, "write")],
                  {5: 110}, text=last, role="calm 0", names=("lungs", "its last word"))
    else:
        s.picture("Breathe: a pair of lungs, breathing", [(at, P("lungs", 1, ("white", "cyan"), 250))], {5: 110}, role="calm 0", names=("lungs",))
    s.frame(74, "Breathe: the A-Knot, breathing", knot(50, 400, 0), {5: 110})
    s.picture("Breathe: a swell rolling in as the line is sung", [(bar(*WORDS["calm 1"][0]), P("wave", 0, ("green", "cyan"), 300, steps=4), "write")],
              {11: 150, 5: 110}, role="calm 1", names=("wave",))
    s.hit(bar(75, 2.3), "The shout", SHOUT, Look("hit", "Futural", "gold"), {5: 110, 11: 50})


def _the_drop(s: Score) -> None:
    """Bars 76-99: the last drop, and the whole rainbow at last (the pictures too: a colour a stroke)."""
    m, r = motion, motion.rainbow
    six = ("red", "yellow", "green", "cyan", "blue", "purple")
    R = lambda name, k, size, **where: P(name, k, six, size, each=True, **where)
    _counted_star(s, 76, "THE DROP: the whole rainbow at last: a thirty-beam star", six, 225)
    s.beams(76, "The drop: rainbow starbursts and rings", m.burst(RAINBOW, 0)[:6], 2, beat=2.5)
    s.beams(77, "The drop: racing through the rings", busy(r(m.tunnel, 1), "twist")[:12], 3.5, beat=.5)
    _picture_bar(s, 78, "The drop: a runner in every colour / the runner's other stride, further on", R("runner", 0, 240, x=-130), R("runner", 1, 240, x=120),
                 {11: 90, 5: 215}, "The drop: rainbow curtains", busy(r(m.curtain, 0), "flip"), ("runner",))
    s.beams(80, "The drop: strides running in every colour", busy(r(runner, 0), "twist"))
    s.beams(81, "The drop: rainbow rings rushing out, a gold flash", gold_end(busy(r(m.tunnel, 0), "twist")))
    s.riser(82, "Riser: the rainbow star strobes into the count", lambda i: spec(m.STAR12, color=OWN, flow=230, rotate=(64 - 7 * i) % 65,
                                                                               zoom=230), 4, 0.3, 0.1)
    s.count(83, 4, "The count of four, a colour a number", ("red", "gold", "green", "cyan"))
    s.slam(84, "The drop again: a rainbow star", m.radial(18, six), {6: 225, 5: 110})
    _after(s, 84, "The drop: the woven lattice, rainbow", r(m.weave, 1))
    _picture_bar(s, 86, "The drop: the chequered flag in every colour, waving / sparkles, twinkling", R("flag", 0, 260, x=20), R("sparkles", 0, 280),
                 ({11: 190, 5: 215}, {6: 200, 5: 215}), "The drop: gates rush past", busy(r(m.gate_rush, 0), "twist"), ("flag", "sparkles"))
    at = bar(88)
    title = art.shift(motion.lettering(SHOUT, "Futural", "rainbow", 170, budget=max(20, min(70, s.room(at)) - icons.cost("runner")), width=205), dx=105)
    s.picture(f"The title: '{SHOUT}', a runner ahead of it (Futural, rainbow)", [(at, R("runner", 0, 170, x=-225) + title)], {5: 110, 11: 60},
              text=SHOUT, names=("runner",))
    _after(s, 88, "The drop: colour cuts", m.burst(RAINBOW, 2))
    s.riser(90, "Riser: rainbow gates on and off", lambda i: spec(m.OCTAGON, color=OWN, flow=220, size=(0, 60, 120, 180)[i % 4],
                                                                rotate=(64 - 6 * i) % 65), 4, 0.3, 0.2)
    s.riser(91, "Riser: faster", lambda i: spec(m.STAR8, color=OWN, flow=250, rotate=(64 - 7 * i) % 65, zoom=230), 2.2, 0.2, 0.1)
    _turn(s, 92, "Rainbow: blades to a sweeping fan", r(m.pinwheel, 0) + r(m.fan_scan, 2)[:4])
    s.frame(92, "THE DROP, fans: every beam its own colour, from all four corners", art.combine(
        m.corner_fans(3, six[:3]), m.corner_fans(3, six[3:], 0.5, bottom=False)), {7: 200}, beat=2.5)
    s.beams(93, "The drop: pinwheels in every colour", busy(r(m.pinwheel, 0))[:6], 3, beat=1)
    _picture_bar(s, 94, "The drop: a skull in every colour / a heart, pounding", R("skull", 1, 250), R("heart", 1, 280),
                 ({11: 80, 5: 215}, {5: 240, 11: 40}), "The drop: double vision in rainbow", busy(r(double, 0)), ("skull", "heart"))
    s.beams(96, "The drop: rainbow curtains", busy(r(m.curtain, 1), "flip"))
    s.beams(97, "The drop: colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 6)))
    s.riser(98, "Riser: the rainbow lattice, on and off", lambda i: spec((m.X, m.CROSS, m.HOURGLASS)[i % 3], color=OWN, flow=230,
                                                                       rotate=(64 - 5 * i) % 65, zoom=220), 4, 0.3, 0.2)
    s.riser(99, "Riser: faster", lambda i: spec(m.STAR12, color=OWN, flow=250, rotate=(64 - 7 * i) % 65, zoom=230), 1.6, 0.2, 0.1)


def _credits(s: Score) -> None:
    """Bars 100-107: the year, then the thanks over the stripped-back riff. Each credit holds about two bars
    (a full line takes 1.25 s to arrive and trace in): they go to the artists, so they must read. Last, the
    title between a runner and the chequered flag."""
    m, r = motion, motion.rainbow
    six = ("red", "yellow", "green", "cyan", "blue", "purple")
    _turn(s, 100, "Final burst: the finish line opens", m.burst(RAINBOW, 0)[:8])
    s.beams(100, "The drop: the lattice chase in every colour", r(m.lattice, 1)[:5], 1.5, beat=1.5)
    s.frame(101, "2027, every digit its own colour, riding a wave", art.fit_point_budget(year_rainbow("2027"), 84), {11: 150})
    s.hit(bar(102), "Credit", CREDITS[0], Look("hit", "Roman Duplex", "toxic"), {5: 110}, rays="green", most=80)
    s.frame(103, f"Credit: '{CREDITS[0]}' again, a colour a letter, riding a wave (Roman Duplex, rainbow)",
            motion.lettering(CREDITS[0], "Roman Duplex", "rainbow", 230, budget=70), {11: 150, 5: 200}, text=CREDITS[0])
    s.frame(104, f"Credit: '{CREDITS[1]}', rippling (Futural, frost)",
            motion.stacked(["CHRIS LORENZO", "& EV"], "Futural", "frost", 150), {11: 60, 5: 110}, beat=1, text=CREDITS[1])
    s.hit(bar(106), "The title", SHOUT, Look("hit", "Roman Duplex", "gold"), {5: 110}, rays="red", most=76)
    finish = (P("runner", 1, six, 115, x=-262, each=True) + motion.lettering(SHOUT, "Times Roman", "rainbow", 150, budget=70, width=150)
              + P("flag", 0, ("white", "yellow"), 110, x=265))
    s.picture("The title once more, between a runner and the chequered flag, a colour a letter, turning like a coin (Times Roman, rainbow)",
              [(bar(107), finish)], {8: 190}, text=SHOUT, names=("runner", "flag"))
    s.dark(bar(108), "end")


def picture_report(lyrics: str | None = None) -> str:
    """Every sung line and what is drawn on which of its words: the pictures, when each should be on the wall
    (the measured onset of its word) and how far from that it lands. No words are printed."""
    rows_ = [f"  {'line':10} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        for (onset, k, how), name in zip(getattr(cue, "lands", []), list(getattr(cue, "names", ())) + [""] * 9):
            if not getattr(cue, "role", None):
                continue
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:10} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name or 'its key word'} ({'whole on' if how == 'whole' else 'starts on'} the word)")
    return "\n".join(rows_)


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in (_intro, _verse, _drop1, _bridge, _closing_in, _breathe, _the_drop, _credits):
        section(s)
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--pictures" in sys.argv:
        print("Pictures on the words (the onset is the measured start of the word; 'lands' is how far from it the picture is):")
        print(picture_report(pasted))
    elif "--slots" in sys.argv:
        print("Vocal phrases (measured on the song; a header in the lyrics page picks the section, its lines fill it in order):")
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
