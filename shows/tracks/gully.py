"""Gully by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/gully.mp3, which git ignores), and neither are its words (a pasted
lyrics page at music/gully-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 134.971 BPM, the first downbeat at 0.005 s, so bar n starts at 0.005 + 1.77816 n seconds. The analyser's
tempo is right this time (a UK bass record at 135, not double or half): the kick-fitted grid lands the strong onsets
of bars 52-115 within 15 ms of the grid from end to end (a median of 0 ms over bars 50-82, -12 ms over 83-117), and
every change in the song sits on a bar line that is a multiple of four beats from the first: the bass comes in at
bar 20 (beat 80), gets heavier at bar 36, drops at bar 52 (beat 208: the bass jumps from 0.42 to 1.0), the highs
leave at bar 68 and come back at 76, the bass drops out for bar 83 and lands again at 84, and the drop ends at 116.

THE SONG, as whole bars (a spoken-word intro over a UK bass groove, then a one-word chant over the drops):

    bars   0-3    pads fading in, nobody speaks
    bars   4-19   THE MONOLOGUE, part 1: a man talks to his friend about choices (lines 1-6 of the page)
    bars  20-35   THE MONOLOGUE, part 2: the bass comes in under him; he chooses life, full throttle, for ever
                  (lines 7-14)
    bars  36-47   the build: the bass heavier, nobody speaks (twelve bars)
    bars  48-51   sung: the word for "for ever" held over two bars, then the title called twice; the second call
                  falls in the gap before the drop
    bars  52-67   DROP 1: the title chanted, a call every four bars (52, 56, 60, 64)
    bars  68-75   the breakdown: the highs out, a line sung over the bass
    bars  76-83   the build back: the highs return, a riser over 80-82, the bass out for bar 83
    bars  84-99   DROP 2: the chant again, a call every four bars (84, 88, 92, 96)
    bars 100-115  the last sixteen bars, calls at 102, 106, 110, 114: THE PEAK
    bars 116-122  the outro: a wash of noise, then the beat comes back for the last line; the song ends at 218.2 s

THE STORY the pictures tell: a man at a crossroads who decides. The lead is THE TRAVELLER: a fork in the road with
two signs (the choice), a figure standing at it, then the road he picked running away to the sign for infinity.
  * Bars 0-3 are dark-blue haze: a sky of liquid light, rings of light in orbit, a gateway breathing, a rotor
    blade stepping round. No picture.
  * Monologue 1 (4-19), night blue and violet: a microphone (he speaks); an hourglass running (getting older); the
    CROSSROADS, two ways (a choice) and the line's word in his own hand; two dice tumbling (what he thought was
    fate); the crossroads again, one way lit, the word again, now underlined; an eye looking up and a sun rising
    (choosing to look on the bright side), the joyful word under the sun; the projector's own DANCER, large, for the
    line about dancing, then the word for dancing and a dance floor.
  * Monologue 2 (20-35), dawn violet and gold, then red: a seed and the word for life; a sprout, then the plant in
    flower (the way it is lived); the projector's own LIGHTNING for the line about power; a light bulb for his mindset; a racing car
    flat out and a speedometer needle hitting the red (full throttle, no brakes) with the word for fuel; then THE
    MOTIF is born: the sign for infinity drawing itself in, whole on the word for ever; a map pin (here) and the
    word; the crossroads a last time, the chosen road running away to infinity, in gold.
  * The build (37-47; bar 36 holds the monologue's last word) is THE HAZE SECTION: eleven bars of beams in the air
    and no picture, cyan and white: one sheet turning, searchlights, a fan, a laser harp, a scanning wall, a tunnel, a
    fan opening and closing, the A-Knot in arcs of light.
  * Sung (48-51), gold and white: THE MOTIF big, in long gold rays, on the held word; the title on the wall for the
    first time; a riser into the dark (the second call is left in that dark on purpose: the drop hits under it).
  * At bars 52, 84 and 100 a full graphic opens on the beat. The runner, dancer or curtain follows, then
    the infinity lands on the next bar. The traveller still answers the first call at bar 52, beat 1.75.
  * Drop 1 (52-67), full throttle: red and white (brake lights and headlights): the A-Knot draws itself in inside
    the infinity, in fourteen rays; the traveller running flat out on the first call, the title on the next two, the
    racing car on the last; the needle in the red, the knot in a gradient.
  * The breakdown (68-75), blue and cyan, beams in the air: the infinity doubled over the pin (here, for ever),
    turning like a coin; an iris and a swirl spinning; the projector's own COMET crossing the sky (for ever); a
    ripple and a serpent of light.
  * The build back (76-83), white and violet: the A-Knot in a halo; spirals; a riser; the take-away into the dark.
  * Drop 2 (84-99), green and violet: the infinity with arrows running round it, in eighteen rays; the traveller
    dancing; the title; a HAZE SWEEP between the pictures (this drop drew one: HAZE_SWEEPS); the A-Knot pair.
  * The peak (100-115) is THE RAINBOW: the infinity in every colour in a burst of twenty rays, out of a riser and a
    blackout; the title in every colour; the A-Knot echoing outwards in every colour; the crossroads with both roads
    lit, then the chosen road to infinity, every colour; the sun and the speedometer come back in every colour.
  * The outro (116-122), gold and white, answers the intro: the credits (MPH, then the title) in arcs of light, then
    the last line: the infinity drawing itself in beside the A-Knot drawing itself in, on the pin. Dark.
  * THE MOTIF: THE INFINITY (a new picture, `infinity`). Drawn in, small and white (bar 32); at the end of the
    chosen road, gold (35); big in gold rays (48); round the A-Knot in fourteen red and white rays (53); doubled
    over the pin, cyan (68); with arrows running round it in eighteen green and violet rays (85); in every colour in
    a burst of twenty rainbow rays (101); drawing itself in beside the knot at the very end (120).
  * The title word comes back seven times, never the same way (`the_word`).

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the monologue's words are HANDWRITTEN: the Script
face (his own hand) in one colour with an underline drawn under it like a signature (`hand`), and the title is the
plain face in block capitals; the palette walks night blue and violet to dawn gold, then red and white for full
throttle, cyan in the haze, green and violet for the second drop; the signature effect family is LOOPS THAT NEVER
END: lissajous figures, a lissajous knot, roses, a cinquefoil, nested hexagons, a melting spiral, moire, a serpent,
ripples (the geometry no recent song leaned on), and haze looks the recent songs did not use (a tunnel, a liquid
sky, a gateway, a laser harp, a scanning wall). Library looks are placed with `Score.lib`, which tags each cue with
its id (`look`). A haze sweep in a drop is a 1-in-3 draw per drop from a fixed seed (HAZE_SWEEPS): drop 2 drew one.

COLOUR, a plan per section: blue and violet (intro, monologue 1); violet and gold, then red and gold (monologue 2);
cyan and white (the haze build); gold and white (sung); red and white (drop 1); blue and cyan (the breakdown); white
and violet (the build back); green, violet and white (drop 2); THE WHOLE RAINBOW only from bar 100 (PEAK); gold and
white for the outro and the credits.

CREDITS: MPH, then the title, GULLY, each two bars in arcs of gold light; the infinity and the knot; dark before
the song stops.

Where the words go was measured on the song. The monologue is spoken over a looped groove, so the voice was pulled
out of the loop (librosa's nearest-neighbour filter, the repeating music taken away) and its energy read in the
voice band every 50 ms; each line starts after a breath (a gap of 0.2-1 s), and the lines were dealt to the gaps by
their word counts (about three words a second). The breaths before lines 2-6 and 10-14 are clear (good to a
sixteenth); lines 7-9 run together over the bass, so those three are good to about a beat. The sung lines and the
chant calls are clear steps in the same curve (good to a sixteenth). The page has the chant written out line by
line (32 lines of the title); it is dealt one line per four-bar call (twelve calls); the others are the same word
and are noted in the slot report. The first call is sung a sixteenth after the drop's downbeat: its picture is the
drop's hit, whole on the downbeat.
`.venv/bin/python -m shows.tracks.gully --slots --no-words` prints where each line lands without it.
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, library, motion
from ..lyrics import Slot, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, VIOLET, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import gully as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Gully"
ARTIST = "MPH"
CREDITS = ("MPH",)
CREDIT_TITLE = "GULLY"
AUDIO = "music/gully.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "gully-lyrics.txt"
DURATION = 218.228

BPM = 134.971
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.005                     # the first downbeat: the first beat of the kick-fitted grid
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: night haze"), (4, "MONOLOGUE 1: the crossroads"), (20, "MONOLOGUE 2: the bass comes in"),
    (36, "the build: beams in the haze"), (48, "sung: the infinity"), (52, "DROP 1: full throttle"),
    (68, "the breakdown: the comet"), (76, "the build back"), (84, "DROP 2"), (100, "THE PEAK: RAINBOW"),
    (116, "outro: credits")]
DROPS = (52, 84, 100)                        # bars the show drops into out of the dark (100 is the peak)
PEAK = 100                                   # the rainbow waits for this bar
MOTIF = (32, 35, 48, 53, 68, 85, 101, 120)   # where THE INFINITY comes back
HAZE_BARS = (37, 48)                         # the haze section: beams in the air, no picture
BUILTINS = ((18.9375, 21), (26.6875, 28.6875), (70, 72))   # the projector's own animations (bars): not judged by video
BLACKOUT = 1.26
PEAK_BLACKOUT = 1.15                          # the peak is not a drop in the music: a shorter dark
WORD = TITLE.upper()                         # the title word
OWN_WORDS = (WORD, CREDIT_TITLE)             # plus CREDITS
FONT = "Script"                              # the monologue's words: his own hand (`hand`)
BLOCK = "Futural"                            # the title: block capitals
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((4, 20, 175), (20, 36, 210), (48, 68, 205), (76, 116, 225))   # bars where every still picture turns like a coin, how fast
HAZE_SWEEPS = {n: random.Random(f"gully:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 185                             # the least sway a frame has anywhere else
WORD_SWAY = 215                              # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 230}                    # the credits sway (no pulse: each lives two bars, then the next)
CREDIT_BUDGET = 100                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

# Where the voice is, measured on the song: (bar, beat, beats spoken or sung, line of the page (0-based)).
ONSETS = {
    "m": [(4, 3.0, 3.0, 0), (6, 0.0, 13.5, 1), (9, 3.75, 11.0, 2), (12, 3.25, 8.0, 3), (15, 0.75, 14.5, 4),
          (18, 3.75, 16.75, 5), (23, 3.0, 4.0, 6), (24, 3.25, 6.5, 7), (26, 2.75, 6.75, 8), (28, 2.75, 7.5, 9),
          (31, 0.0, 5.0, 10), (32, 1.5, 6.0, 11), (34, 0.5, 4.5, 12), (35, 1.75, 3.25, 13)],
    "s": [(48, 1.0, 7.0, 14), (50, 0.0, 2.0, 15), (51, 2.5, 1.5, 16)],
    "d": [(52, 0.0, 1.5, 17), (52, 1.75, 2.0, 18), (56, 0.25, 2.0, 20), (60, 0.25, 2.0, 21), (64, 0.25, 2.0, 22)],
    "b": [(68, 0.0, 8.0, 19)],
    "e": [(84, 0.0, 2.0, 23), (88, 0.0, 2.0, 24), (92, 0.0, 2.0, 25), (96, 0.0, 2.0, 26), (102, 0.0, 2.0, 27),
          (106, 0.0, 2.0, 28), (110, 0.0, 2.0, 29), (114, 0.0, 2.0, 30)],
    "o": [(120, 1.25, 8.0, 52)],
}
IN_THE_DARK = ("s2",)                        # sung in the blackout before drop 1: left dark on purpose
PAGE_LINES = 53                              # the page's lines: the monologue, the sung lines, the chant, the last


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 53.2  DROP 1: full throttle' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice: where words go ----------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every spoken or sung phrase in time order."""
    return [Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
            for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)]


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/gully-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no slot. The page has no section
    headers; its lines are dealt by their place on the page (PAGE).
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    used = set(PAGE.values())
    notes = [f"line {k + 1} of the page: the chant again (the call's answers carry it, no slot of its own)"
             for k in range(len(lines)) if k not in used]
    notes += [f"phrase {r}: sung in the blackout before the drop (left dark on purpose)" for r in IN_THE_DARK]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':8} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:8} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   {PAGE[s.role] + 1:4d}  "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default; a hyphenated word counts as two), clean, or None."""
    words = [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def _lemniscate(a: float = 100, t0: float = 0, t1: float = 360, n: int = 20, dx: float = 0, dy: float = 0) -> list:
    """The figure of eight lying down (Bernoulli's lemniscate), half-width a, from angle t0 to t1."""
    out = []
    for i in range(n + 1):
        t = math.radians(t0 + (t1 - t0) * i / n)
        d = 1 + math.sin(t) ** 2
        out.append([round(dx + a * math.cos(t) / d), round(dy + a * 1.25 * math.sin(t) * math.cos(t) / d)])
    return out


def infinity(k: int = 0) -> list:
    """The sign for infinity, for ever: 0 the first loop drawn (it is drawing itself in); 1 whole; 2 doubled, one
    inside the other; 3 whole with three arrowheads running round it."""
    k %= 4
    if k == 0:
        return [(0, _lemniscate(100, -90, 90, 10)), (1, _lemniscate(100, 90, 130, 3))]
    if k == 1:
        return [(0, _lemniscate(100, 0, 360, 22))]
    if k == 2:
        return [(0, _lemniscate(100, 0, 360, 22)), (1, _lemniscate(62, 0, 360, 14))]
    out = [(0, _lemniscate(100, 0, 360, 22))]
    for deg in (30, 150, 270):          # a chevron pointing along the curve
        t = math.radians(deg)
        d = 1 + math.sin(t) ** 2
        x, y = 100 * math.cos(t) / d, 125 * math.sin(t) * math.cos(t) / d
        t2 = math.radians(deg + 6)
        d2 = 1 + math.sin(t2) ** 2
        ux, uy = 100 * math.cos(t2) / d2 - x, 125 * math.sin(t2) * math.cos(t2) / d2 - y
        L = math.hypot(ux, uy) or 1
        ux, uy = ux / L, uy / L
        out.append((1, [[round(x - 16 * ux + 12 * uy), round(y - 16 * uy - 12 * ux)], [round(x), round(y)],
                        [round(x - 16 * ux - 12 * uy), round(y - 16 * uy + 12 * ux)]]))
    return out


def crossroads(k: int = 0) -> list:
    """A road that forks in two, an arrow at the end of each way: 0 both ways open (a choice to make); 1 a figure
    standing at the fork, the right-hand way lit; 2 the right-hand way chosen, running away to the sign for
    infinity on the horizon."""
    k %= 3
    edges = [(0, [[-34, -100], [-30, -30], [-96, 56]]), (0, [[34, -100], [30, -30], [96, 56]]),
             (0, [[-56, 64], [0, -2], [56, 64]])]
    left_arrow = (1, [[-62, 92], [-92, 76], [-70, 54]])
    right_arrow = (1, [[62, 92], [92, 76], [70, 54]])
    if k == 0:
        return edges + [left_arrow, right_arrow, (1, [[0, -96], [0, -76]]), (1, [[0, -60], [0, -40]])]
    if k == 1:
        figure = [(0, _arc(0, -36, 7, 7, 0, 360, 6)), (0, [[0, -43], [0, -70], [-8, -96]]), (0, [[0, -70], [8, -96]]),
                  (0, [[-12, -52], [0, -50], [12, -52]])]
        return edges[:2] + [(1, [[8, 0], [62, 70]]), (1, [[30, -30], [96, 56]])] + figure + [right_arrow]
    return edges[:1] + [(1, [[34, -100], [30, -30], [96, 56]]), (1, [[0, -2], [56, 64]]), (0, [[-56, 64], [0, -2]])] + \
        [(1, _lemniscate(34, 0, 360, 12, dx=78, dy=86))]


def dice(k: int = 0) -> list:
    """Two dice, a big one and a small one: 0 at rest, five and two; 1 tumbling, turned, three and six (fate)."""
    def die(cx, cy, s, turn, pips):
        c, sn = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        P = lambda x, y: [round(cx + (x * c - y * sn) * s), round(cy + (x * sn + y * c) * s)]
        face = [P(-1, -1), P(1, -1), P(1, 1), P(-1, 1), P(-1, -1)]
        top = [P(-1, 1), P(-0.5, 1.5), P(1.5, 1.5), P(1, 1)]
        side = [P(1, -1), P(1.5, -0.5), P(1.5, 1.5)]
        dots = [(1, [P(x - 0.06, y), P(x + 0.06, y)]) for x, y in pips]
        return [(0, face), (0, top), (0, side)] + dots
    five = ((-0.5, -0.5), (0.5, -0.5), (0, 0), (-0.5, 0.5), (0.5, 0.5))
    two = ((-0.5, -0.5), (0.5, 0.5))
    three = ((-0.5, -0.5), (0, 0), (0.5, 0.5))
    six = ((-0.5, -0.6), (-0.5, 0), (-0.5, 0.6), (0.5, -0.6), (0.5, 0), (0.5, 0.6))
    if k % 2 == 0:
        return die(-34, -10, 44, 0, five) + die(60, -40, 26, 0, two)
    return die(-30, 0, 44, 28, three) + die(56, -46, 26, -35, six)


def sprout(k: int = 0) -> list:
    """Life growing: 0 a seed in the ground; 1 a shoot with two leaves; 2 a stem with leaves and a flower open."""
    ground = (0, [[-90, -70], [90, -70]])
    k %= 3
    if k == 0:
        return [ground, (1, _arc(0, -84, 16, 9, 0, 360, 8)), (1, [[0, -75], [6, -60]])]
    if k == 1:
        return [ground, (1, [[0, -70], [0, -10]]), (1, [[0, -24], [-26, -8], [-44, -20], [-20, -34], [0, -24]]),
                (1, [[0, -16], [30, 4], [48, -10], [22, -26], [0, -16]])]
    flower = [(0, _arc(math.cos(math.radians(a)) * 20, 70 + math.sin(math.radians(a)) * 20, 14, 14, a - 90, a + 270, 6))
              for a in (90, 162, 234, 306, 18)]
    return [ground, (1, [[0, -70], [0, 52]]), (1, [[0, -30], [-30, -12], [-52, -26], [-24, -42], [0, -30]]),
            (1, [[0, -6], [34, 12], [54, -4], [26, -22], [0, -6]])] + flower


def speedometer(k: int = 0) -> list:
    """A speedometer: the dial, its ticks and the red line; 0 the needle low; 1 half way; 2 hard into the red."""
    dial = [(0, _arc(0, -30, 100, 100, 180, 0, 14)), (0, [[-100, -30], [100, -30]])]
    ticks = [(0, [[round(84 * math.cos(math.radians(a))), round(-30 + 84 * math.sin(math.radians(a)))],
                  [round(100 * math.cos(math.radians(a))), round(-30 + 100 * math.sin(math.radians(a)))]]) for a in (150, 120, 90, 60)]
    red = [(1, _arc(0, -30, 90, 90, 32, 4, 4))]
    angle = (160, 90, 14)[k % 3]
    needle = [(1, [[0, -30], [round(80 * math.cos(math.radians(angle))), round(-30 + 80 * math.sin(math.radians(angle)))]]),
              (1, _arc(0, -30, 9, 9, 0, 360, 6))]
    return dial + ticks + red + needle


PICTURES = {
    "infinity": icons.Icon(infinity, 4, {11: 120}, "the sign for infinity: half drawn, whole, doubled, then arrows running round it"),
    "crossroads": icons.Icon(crossroads, 3, {11: 70}, "a road forking in two: both ways open, a figure at the fork, the chosen way to infinity"),
    "dice": icons.Icon(dice, 2, {7: 170, 8: 200}, "two dice at rest, then tumbling: chance, fate; tumble them on both axes"),
    "sprout": icons.Icon(sprout, 3, {11: 80}, "a seed in the ground, a shoot with two leaves, a flower open: life growing"),
    "speedometer": icons.Icon(speedometer, 3, {11: 90}, "a speedometer: the needle low, half way, hard into the red (full throttle)"),
}
icons.add(PICTURES, {"infinity": (2, {"story", "time", "calm", "love"}), "crossroads": (2, {"travel", "story", "choice"}),
                     "dice": (3, {"party", "story", "chance"}), "sprout": (1, {"nature", "story", "calm", "life"}),
                     "speedometer": (4, {"travel", "speed", "story"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def hand(text: str, color: str, budget: int, height: float = 150, width: float = 300, y: float = 0,
         line: str | None = None) -> list[list[int]]:
    """One word in his own hand: the Script face (the plain one if the room is too small for the script to read) in
    one colour, with an underline drawn under it like a signature, in `line` (else the word's colour)."""
    letters = motion.lettering(text, FONT, color, height, y=y, budget=max(8, budget - 3), width=width)
    xs = [p[0] for p in letters if p[2]] or [0]
    lo, hi = min(xs), max(xs)
    c = art.COLORS[line or ("yellow" if color == "gold" else "purple" if color == "violet" else color)]
    under = [[round(lo - 10), round(y - height * 0.62), 0, 0], [round((lo + hi) / 2), round(y - height * 0.72), c, 0],
             [round(hi + 24), round(y - height * 0.58), c, 0]]
    return letters + under


def hand_room(text: str, room: int) -> int:
    """Points for a handwritten word: all its script needs, or what there is room for."""
    return max(motion.floor_cost(text, BLOCK) + 6, min(motion.cost(text, FONT) + 3, room))


def readable(text: str | None, room: int) -> bool:
    return bool(text) and room >= motion.floor_cost(text, BLOCK) + 8


def block(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 320) -> list[list[int]]:
    """The title in block capitals (the plain face), one colour."""
    return motion.lettering(text, BLOCK, color, height, y=y, budget=budget, width=width)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 12                                   # points kept back from the room a frame has: about a tenth of a second
SPARE = 0.05                                 # seconds a beam list keeps in hand past the command gap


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

    def on(self, role: str, beats: float = 0.0) -> tuple[float, float]:
        """(bar, beat) of the line `role`'s onset, plus `beats`."""
        n, beat, _, _ = ONSETS[role[0]][int(role[1:])]
        return n, beat + beats

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = max(0, self.room(at) - SLACK)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time with a little to spare (too long a list is thinned to
        every other step), noted in `missed` if not."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + SPARE:
                return self._add(cue, scenes=scenes)
            if len(specs) <= 4:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            specs = specs[::2]

    def lib(self, n: float, beat: float, look_id: str, label: str, beats: float = 4, names: tuple = (), recolor: tuple = (),
            least: float = 0.7, role: str | None = None, **how) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat, as one cue: a drawn frame thinned to the
        room it has, or a Program list (the projector's own animations included) with its steps merged in pairs
        until it can be sent in time. recolor: Program colours to cycle through instead of the look's own (a
        built-in animation is tinted by the first). Noted in `missed` if it cannot be sent at all."""
        at = bar(n, beat)
        cue = library.get(look_id).cues(at, grid=G, beats=beats, label=label, **how)[0]
        tags = dict(names=names, look=look_id, role=role, lands=[])
        if cue.kind == "frame":
            room = max(0, self.room(at) - SLACK)
            if len(cue.points) > room:
                if room < max(6, least * len(cue.points)):
                    self.missed.append(f"{where(at)}: {label} ({len(cue.points)} points, room for {room})")
                    return None
                cue.points = art.fit_point_budget(cue.points, room)
            return self._add(cue, text=None, **tags)
        scenes = [dataclasses.replace(sc, channels={**sc.channels, "color": recolor[i % len(recolor)]}) if recolor else sc
                  for i, sc in enumerate(cue.scenes)]
        last = self.last(at)
        while True:
            made = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(made.commands[:1] if chained else made.commands) - last.at >= SEND_GAP:
                return self._add(made, scenes=scenes, **tags)
            if len(scenes) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            scenes = [dataclasses.replace(x, seconds=min(25.5, round(x.seconds + y.seconds, 1))) for x, y in zip(scenes[::2], scenes[1::2])] + \
                     (scenes[-1:] if len(scenes) % 2 else [])

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, shapes, palette, role=None) -> None:
        """Kick, then sprint. Keep the vocal pickup dark and the first call on the original grid."""
        self.dark(bar(n) - (PEAK_BLACKOUT if n == PEAK else BLACKOUT), f"blackout before bar {n}")
        steps = [spec(pic, group, color=palette[i % len(palette)], rotate=204 + i * 7)
                 for i, (pic, group) in enumerate(shapes)]
        scenes = G.fit(steps, 1.5)
        self._add(show.program(bar(n), label, scenes), scenes=scenes, role=role, names=("sprint",), lands=[])

    def say(self, n: float, beat: float, role: str, index: int, what: str, color: str, fallback, motion_=None,
            beside=None, beside_names: tuple = (), height: float = 150, line: str | None = None) -> show.Cue | None:
        """Word `index` of the line spoken at `role` in his own hand, one colour, underlined, with `beside` (a
        picture, points) above it if there is room for both; or, with no lyrics page (or a word that stays off the
        wall), the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        room = min(150, self.room(bar(n, beat)) - SLACK)
        more = beside or []
        script = lambda r: bool(said) and motion.readable(said, FONT, min(motion.cost(said, FONT), r - 3))
        if said and (not readable(said, room - len(more)) or (script(room) and not script(room - len(more)))):
            more, beside = [], None          # no room for the picture (or for it and his hand): the word alone
        if readable(said, room - len(more)):
            y = -110 if beside else 0
            points = hand(said, color, hand_room(said, room - len(more)), height * (0.8 if beside else 1), y=y, line=line) + more
            how = f" under {', '.join(beside_names)}" if beside else ""
            face = FONT if motion.readable(said, FONT, hand_room(said, room - len(more)) - 3) else BLOCK
            hand_ = "in his hand (Script" if face == FONT else "in block capitals (Futural"
            return self.pic(n, beat, f"{what}: the line's word {hand_}, {color}), underlined{how}", points,
                            motion_ or {11: 200}, role=role, text=said, names=beside_names if beside else ())
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title word, a different way each time it comes back: (points, motion, how, pictures). Always block
    capitals in one colour, whole, with only a few lines round it, so it reads."""
    m = motion
    room = min(room, 150)
    fit = lambda extra: max(motion.floor_cost(WORD, BLOCK) + 4, min(motion.cost(WORD, BLOCK), room - len(extra)))
    if k == 0:                                           # sung, the first time: white over a gold underline
        line, loop = m.sheets((-130,), "yellow"), P("infinity", 1, ("yellow",), 60, y=220)
        return block(WORD, "white", fit(line + loop), 160) + line + loop, {11: 160}, \
            "in white over a gold beam, the infinity small above it, the first time", ("infinity",)
    if k == 1:                                           # drop 1: red, speed lines behind it
        speed = [q for y in (-60, 0, 60) for q in [[-330, y, 0, 0], [-200, y, art.COLORS["white"], 0]]]
        return block(WORD, "red", fit(speed), 150, width=260) + speed, {9: 170, 11: 200}, "in red, speed lines streaming behind it", ()
    if k == 2:                                           # drop 1: white under the needle in the red
        dial = P("speedometer", 2, ("white", "red"), 70, y=190)
        return block(WORD, "white", fit(dial), 140, y=-60) + dial, {11: 200}, "in white under the needle hard in the red", ("speedometer",)
    if k == 3:                                           # drop 2: green between two violet sheets
        sheets = m.sheets((-200, 200), "purple")
        return block(WORD, "green", fit(sheets), 160) + sheets, {11: 220}, "in green between two violet sheets", ()
    if k == 4:                                           # drop 2: violet in a ring of green rays
        rays = m.rays_round(10, "green", 250, 335, 0.8)
        return block(WORD, "violet", fit(rays), 150) + rays, {11: 215}, "in violet in a ring of green rays", ()
    if k == 5:                                           # the peak: one colour, every colour round it
        burst = m.radial(12, SIX, 335, 250)
        return block(WORD, "gold", fit(burst), 150) + burst, {11: 240}, "in gold in twelve rays of every colour", ()
    fans = m.corner_fans(3, ("red", "green", "purple"), 0.45)            # the peak, the last call: under the infinity
    loop = R("infinity", 1, 70, y=210)
    return block(WORD, "white", fit(fans + loop), 140, y=-40) + loop + fans, {11: 230}, \
        "in white under a rainbow infinity, fans of beams in every colour", ("infinity",)


# --- the song ---------------------------------------------------------------------------------------------------

SPEED = lambda colors, x0=-330, x1=-200: [q for i, y in enumerate((-60, 0, 60)) for q in [[x0, y, 0, 0], [x1, y, art.COLORS[colors[i % len(colors)]], 0]]]


def _intro(s: Score) -> None:
    """Bars 0-3: pads fading in, nobody speaks: dark-blue haze, no picture."""
    m = motion
    s.lib(0, 0, "haze:liquid_sky", "Intro, haze: a sky of liquid light rippling overhead, blue", colors=("blue", "purple"))
    s.lit(1, "Intro: rings of light in orbit, drifting round the room, violet and blue", m.orbit(VIOLET, BLUE, 0), 4)
    s.lib(2, 0, "haze:gateway", "Intro, haze: a gateway of light breathing slowly, violet and blue", colors=("purple", "blue"))
    s.lit(3, "Intro: a rotor blade stepping round, blue and violet", m.sweep(BLUE, VIOLET, 1)[:8], 2.5, beat=0.25)


def _monologue1(s: Score) -> None:
    """Bars 4-19, night blue and violet: the microphone, the hourglass, THE CROSSROADS and the word for a choice,
    the dice, the crossroads again, an eye and a sun rising, the projector's dancer."""
    m = motion
    bw, bv = ("white", "blue"), ("purple", "blue")
    s.pic(*s.on("m0"), "Monologue, line 1: a microphone tipped to the speaker, rings of sound", P("microphone", 1, bw, 210), {11: 150},
          role="m0", names=("microphone",))
    s.lit(5, "Monologue: a spiral turning and drawing itself in, blue", m.spiral(BLUE, 0) + m.spiral(VIOLET, 1), 2.25, beat=1.75)
    s.pic(*s.on("m1"), "Monologue, line 2: an hourglass, the sand running (getting older)", P("hourglass", 0, bw, 210), {8: 150},
          role="m1", names=("hourglass",))
    s.lit(6, "Monologue: petals opening and closing, violet and blue", m.bloom(VIOLET, BLUE, 0), 3.5, beat=2.5)
    s.pic(7, 2.0, "Monologue, line 2: the hourglass half run", P("hourglass", 2, ("purple", "white"), 220), {8: 170}, role="m1",
          names=("hourglass",))
    s.lit(8, "Monologue: twin sheets scissoring, violet and white", m.twin(VIOLET, WHITE, 2)[:4], 3.5, beat=0.5)
    s.say(9, 0.0, "m1", -1, "Monologue, line 2", "violet",
          ("Monologue, line 2: THE CROSSROADS, two ways open", P("crossroads", 0, bw, 230), {11: 70}, ("crossroads",)), {11: 200},
          beside=P("crossroads", 0, bw, 80, y=190), beside_names=("crossroads",))
    s.pic(*s.on("m2"), "Monologue, line 3: two dice tumbling (fate)", P("dice", 1, bw, 210), {7: 170, 8: 200}, role="m2",
          names=("dice",))
    s.lit(10, "Monologue: a rotor blade stepping round, violet and blue", m.sweep(VIOLET, BLUE, 0)[:4], 2.75, beat=2.25)
    s.lib(11, 1.0, "geo:cinquefoil", "Monologue: a cinquefoil turning like a coin, blue", colors=("blue", "white"))
    s.pic(12, 0.0, "Monologue, line 3: the dice at rest, then tumbling again", P("dice", 0, bv, 220), {7: 200, 8: 170}, role="m2",
          names=("dice",))
    s.pic(*s.on("m3"), "Monologue, line 4: THE CROSSROADS, a figure at the fork, one way lit", P("crossroads", 1, ("white", "purple"), 230),
          {11: 80}, role="m3", names=("crossroads",))
    s.lit(13, "Monologue: rings breathing out, violet and white", m.bloom(VIOLET, WHITE, 1), 3.5, beat=2.0)
    s.say(14, 1.5, "m3", -1, "Monologue, line 4", "white",
          ("Monologue, line 4: the chosen way lit", P("crossroads", 2, ("white", "purple"), 240), {11: 80}, ("crossroads",)), {11: 210},
          line="purple", beside=P("crossroads", 1, ("white", "purple"), 80, y=190), beside_names=("crossroads",))
    s.pic(*s.on("m4"), "Monologue, line 5: an eye looking up (the bright side)", P("eye", 1, bw, 220), {11: 150}, role="m4", names=("eye",))
    s.lit(15, "Monologue: one sheet rippling, blue and violet", m.liquid(BLUE, 2) + m.liquid(VIOLET, 0), 3.25, beat=3.25)
    s.pic(16, 2.5, "Monologue, line 5: the sun rising over the horizon", P("sunset", 2, ("yellow", "white"), 230), {11: 90}, role="m4",
          names=("sunset",))
    s.lit(17, "Monologue: spirals turning, violet and blue", busy(m.spiral(VIOLET, 2), "twist") + busy(m.spiral(BLUE, 1), "twist"), 2.5, beat=1)
    s.say(18, 1.5, "m4", -1, "Monologue, line 5", "violet",
          ("Monologue, line 5: the sun up, turning", P("sun", 1, ("yellow", "white"), 230), {6: 140}, ("sun",)), {11: 210},
          line="yellow", beside=P("sun", 0, ("yellow", "white"), 70, y=200), beside_names=("sun",))
    s.lib(*s.on("m5"), "prog:animation_b:3", "Monologue, line 6: a dancer (the projector's own animation): the line about dancing",
          beats=9, recolor=(VIOLET,), names=("dancer",), role="m5")


def _monologue2(s: Score) -> None:
    """Bars 20-35, the bass in: dawn violet and gold, then red for full throttle, then gold and white for ever."""
    m = motion
    vg = ("purple", "yellow")
    s.lit(21, "Monologue: a fan thrown side to side, violet and gold", m.fan_scan(VIOLET, GOLD, 2)[:8], 3.25, beat=0)
    s.say(21, 3.25, "m5", 16, "Monologue, line 6", "gold",
          ("Monologue, line 6: a dancer jumping", P("dancer", 3, vg, 230), {11: 120}, ("dancer",)), {11: 210},
          line="purple", beside=P("dancer", 1, vg, 80, y=200), beside_names=("dancer",))
    s.pic(22, 3.0, "Monologue, line 6: a dance floor in perspective, three dancers", P("dancefloor", 0, vg, 240), {11: 90}, role="m5",
          names=("dancefloor",))
    s.say(*s.on("m6"), "m6", -1, "Monologue, line 7", "gold",
          ("Monologue, line 7: a seed in the ground", P("sprout", 0, ("white", "yellow"), 230), {11: 80}, ("sprout",)), {11: 210},
          line="purple", beside=P("sprout", 0, ("white", "yellow"), 80, y=200), beside_names=("sprout",))
    s.pic(*s.on("m7"), "Monologue, line 8: the shoot with two leaves (the way it is lived)", P("sprout", 1, ("white", "yellow"), 240), {11: 90},
          role="m7", names=("sprout",))
    s.pic(25, 3.0, "Monologue, line 8: the plant in flower (the life lived)", P("sprout", 2, ("white", "purple"), 250), {11: 90},
          role="m7", names=("sprout",))
    s.lib(*s.on("m8"), "prog:animation_a:15", "Monologue, line 9: lightning (the projector's own animation): the line about power",
          beats=8, recolor=(GOLD,), names=("lightning",), role="m8")
    s.pic(*s.on("m9"), "Monologue, line 10: a light bulb glowing (his mindset)", P("lightbulb", 1, ("yellow", "white"), 230), {11: 90},
          role="m9", names=("lightbulb",))
    s.lit(29, "Monologue: rings blooming, violet and gold", busy(m.bloom(VIOLET, GOLD, 0), "twist"), 2.75, beat=1.25)
    s.lib(30, 0, "geo:lissajous_knot", "Monologue: a lissajous knot swirling, violet and gold", colors=vg)
    s.pic(*s.on("m10"), "Monologue, line 11: a racing car flat out, speed lines", P("race_car", 1, ("red", "yellow"), 250), {9: 170, 11: 40},
          role="m10", names=("race_car",))
    s.say(31, 2.5, "m10", 1, "Monologue, line 11", "red",
          ("Monologue, line 11: the speedometer, the needle hard in the red", P("speedometer", 2, ("white", "red"), 240), {11: 120},
           ("speedometer",)), {11: 215}, line="yellow", beside=P("speedometer", 2, ("white", "red"), 70, y=200), beside_names=("speedometer",))
    s.pic(*s.on("m11"), "Monologue, line 12: THE MOTIF is born: the infinity drawing itself in, white", P("infinity", 0, ("white", "yellow"), 230),
          {11: 120}, role="m11", names=("infinity",))
    s.lit(33, "Monologue: a sheet sweeping the room, gold and white", m.sweep(GOLD, WHITE, 2)[:4], 2.75, beat=0)
    s.say(33, 2.75, "m11", -1, "Monologue, line 12", "white",
          ("Monologue, line 12: the infinity whole, gold", P("infinity", 1, ("yellow", "white"), 260), {11: 140}, ("infinity",)), {11: 215},
          line="yellow", beside=P("infinity", 1, ("white", "yellow"), 90, y=200), beside_names=("infinity",))
    s.pic(*s.on("m12"), "Monologue, line 13: a map pin dropping on its spot (here)", P("pin", 1, ("yellow", "white"), 220), {11: 90},
          role="m12", names=("pin",))
    s.say(34, 3.0, "m12", 1, "Monologue, line 13", "gold",
          ("Monologue, line 13: the pin under the infinity", P("pin", 0, ("yellow", "white"), 150, y=-60) + P("infinity", 1, ("white",), 70, y=180),
           {11: 120}, ("pin", "infinity")), {11: 215}, line="white", beside=P("pin", 0, ("yellow", "white"), 60, y=210), beside_names=("pin",))
    s.pic(*s.on("m13"), "Monologue, line 14: THE MOTIF: the crossroads, the chosen way running to infinity, gold",
          P("crossroads", 2, ("white", "yellow"), 250), {11: 90}, role="m13", names=("crossroads", "infinity"))
    s.say(36, 0.0, "m13", -1, "Monologue, line 14", "gold",
          ("Monologue, line 14: the infinity whole and doubled, gold", P("infinity", 2, ("yellow", "white"), 260), {11: 160}, ("infinity",)),
          {11: 220}, line="white")


def _haze(s: Score) -> None:
    """Bars 37-47: THE HAZE SECTION. Eleven bars, the bass heavier and nobody speaking: beams in the air and no
    picture, cyan and white, built up by addition: one sheet, searchlights, a fan, a harp, a scanning wall, a tunnel,
    a fan opening and closing; the A-Knot in arcs of light at the top of it."""
    m = motion
    cw = ("cyan", "white")
    s.lib(37, 0, "reel:one_beam", "Build, haze: one sheet of light turning a notch a beat, cyan", beats=8, colors=("cyan",))
    s.lib(39, 0, "haze:searchlights", "Build, haze: two searchlights swinging across the room, cyan and white", colors=cw)
    s.lit(40, "Build, haze: a fan thrown slowly side to side, cyan and white", m.fan_scan(CYAN, WHITE, 0)[:8], 4, beat=0)
    s.lib(41, 0, "haze:laser_harp", "Build, haze: a laser harp rippling, white and cyan", colors=("white", "cyan"))
    s.lit(42, "Build, haze: one sheet scanning, white", m.beam(WHITE, 0) + m.beam(CYAN, 1), 4, beat=0)
    s.lib(43, 0, "haze:scanning_wall", "Build, haze: a wall of light scanning across, cyan", colors=cw)
    s.lit(44, "Build, haze: twin sheets scissoring, cyan and white", m.twin(CYAN, WHITE, 1)[:8], 4, beat=0)
    s.lib(45, 0, "haze:tunnel", "Build, haze: a tunnel of light breathing round you, cyan and white", colors=cw)
    s.lit(46, "Build, haze: a fan opening and closing, white and cyan", busy(m.fan_scan(WHITE, CYAN, 1), "flip")[:8], 3, beat=0)
    s.lib(46, 3.0, "logo:wall_arcs", "Build: the A-Knot in arcs of light, cyan and white", colors=cw, names=("knot",))


def _sung(s: Score) -> None:
    """Bars 48-51, gold and white: THE MOTIF big in gold rays on the held word, the title for the first time, a
    riser into the dark (the second call falls in it)."""
    m = motion
    s.pic(*s.on("s0"), "Sung, line 15: THE MOTIF: the infinity big, gold, in twelve long rays", P("infinity", 1, ("yellow", "white"), 230) +
          m.rays_round(12, "yellow", 260, 335), {11: 140}, role="s0", names=("infinity",))
    s.lit(49, "Sung: rings blooming out, gold and white", busy(m.bloom(GOLD, WHITE, 1), "twist"), 4, beat=1)
    points, motion_, how, names = the_word(0, s.room(bar(*s.on("s1"))) - SLACK)
    s.pic(*s.on("s1"), f"Sung, line 16: '{WORD}' {how}", points, motion_, role="s1", names=names, text=WORD)
    s.rise(50, "Riser: twelve beams strobing faster and faster, gold and white", lambda i: spec(m.STAR12, color=(GOLD, WHITE)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 3.25, 0.3, 0.12, beat=2.5)


def _pair(s: Score, n: int, first, second, beams, beat: float = 0.0) -> None:
    """A picture bar and a beam bar (n, n+1): a frame on bar n + beat, a second frame two beats later, then a beam
    list from 2.75 beats after the second frame to the next picture bar. first/second: (label, points, motion,
    names, role) or a library look (look_id, label, how); beams: (label, specs)."""
    for at, what in ((beat, first), (beat + 2, second)):
        if what is None:
            continue
        if what[0].startswith(("geo:", "logo:", "haze:", "reel:")):
            look, label, how = what
            s.lib(n, at, look, label, **how)
        else:
            label, points, motion_, names, role = what
            s.pic(n, at, label, points, motion_, role=role, names=names)
    if beams:
        start = beat + 4.75 - 4 if second is not None else beat + 2.75 - 4
        s.lit(n + 1, beams[0], beams[1], 4 - start, beat=start)


def _drop1(s: Score) -> None:
    """Bars 52-67, full throttle, red and white: the knot drawing itself in inside the infinity in fourteen rays;
    the title on two calls, pictures on the others; a picture bar and a beam bar in turn."""
    m = motion
    rw, wr = ("red", "white"), ("white", "red")
    s.hit(52, "Drop 1: break the start tape, white into red",
          [(m.STAR12, "lines"), (m.WEDGES, "lines"), (m.CROSS, "lines"), (m.PINWHEEL, "lines")],
          (WHITE, RED), role="d0")
    s.pic(*s.on("d1"), "Drop 1, call 1: the traveller running flat out, speed lines", P("runner", 0, ("white", "red"), 200) + SPEED(("red", "white")),
          {9: 200, 11: 50}, role="d1", names=("runner",))
    s.pic(53, 0, "DROP 1: THE MOTIF: the A-Knot draws itself in inside the infinity, fourteen rays, red and white",
          art.fit_point_budget(brand.knot_partial(0.75, "white"), 28) + P("infinity", 1, ("red",), 300) +
          m.radial(14, ("red", "white"), 335, 295), {6: 215}, names=("knot", "infinity"))
    _pair(s, 54, ("Drop 1: the racing car flat out", P("race_car", 1, rw, 260), {9: 180, 11: 40}, ("race_car",), None),
          ("Drop 1: the speedometer, the needle swinging up", P("speedometer", 1, rw, 230), {11: 150}, ("speedometer",), None),
          ("Drop 1: twin sheets strobing, white and red", m.strobe(m.twin(WHITE, RED, 0)[:8])))
    points, motion_, how, names = the_word(1, s.room(bar(*s.on("d2"))) - SLACK)
    s.pic(*s.on("d2"), f"Drop 1, call 2: '{WORD}' {how}", points, motion_, role="d2", names=names, text=WORD)
    _pair(s, 56, None,
          ("Drop 1, call 2: the needle hard in the red, red rays", P("speedometer", 2, rw, 200) + m.rays_round(8, "red", 270, 335),
           {11: 200}, ("speedometer",), "d2"),
          ("Drop 1: spirals spinning, red and white", busy(m.spiral(RED, 1), "twist") + busy(m.spiral(WHITE, 2), "twist")), beat=0.25)
    _pair(s, 58, ("logo:knot_gradient", "Drop 1: the A-Knot in a gradient, red to white", dict(palette="fire", names=("knot",))),
          ("Drop 1: the traveller's other stride, speed lines", P("runner", 1, wr, 200) + SPEED(rw), {9: 200, 11: 50}, ("runner",), None),
          ("Drop 1: beams fanned and thrown over, red and white", busy(m.fan_scan(RED, WHITE, 1), "flip")[:8]))
    points, motion_, how, names = the_word(2, s.room(bar(*s.on("d3"))) - SLACK)
    s.pic(*s.on("d3"), f"Drop 1, call 3: '{WORD}' {how}", points, motion_, role="d3", names=names, text=WORD)
    _pair(s, 60, None, ("Drop 1, call 3: the infinity, arrows running round it", P("infinity", 3, rw, 230), {11: 150}, ("infinity",), "d3"),
          ("Drop 1: a rotor blade, white and red", m.strobe(m.sweep(WHITE, RED, 2)[:8])), beat=0.25)
    _pair(s, 62, ("geo:moire_flip", "Drop 1: moire flipping, red and white", dict(colors=rw)),
          ("Drop 1: the crossroads, the chosen way lit red", P("crossroads", 2, wr, 240), {11: 100}, ("crossroads", "infinity"), None),
          ("Drop 1: twelve beams chasing, red and white", m.star_chase(RED, WHITE, 0)[:8]))
    _pair(s, 64, ("Drop 1, call 4: the racing car in a ring of red rays", P("race_car", 0, rw, 210) + m.rays_round(10, "red", 270, 335),
                  {9: 200, 11: 40}, ("race_car",), "d4"),
          ("Drop 1, call 4: the traveller running, speed lines", P("runner", 1, rw, 210) + SPEED(("red", "white")), {9: 200, 11: 50},
           ("runner",), "d4"),
          ("Drop 1: rings blooming, white and red", busy(m.bloom(WHITE, RED, 0), "twist")), beat=0.25)
    _pair(s, 66, ("geo:rose_4", "Drop 1: a rose of four petals turning, red and white", dict(colors=rw)),
          ("Drop 1: the infinity whole, red, turning", P("infinity", 1, rw, 260), {6: 160}, ("infinity",), None),
          ("Drop 1: spirals melting into the breakdown, red and white", busy(m.spiral(RED, 0)) + busy(m.spiral(WHITE, 1))))


def _breakdown(s: Score) -> None:
    """Bars 68-75, the highs out: blue and cyan, beams in the air: the infinity doubled over the pin (here, for
    ever), the projector's own comet, a ripple, a serpent."""
    m = motion
    bc = ("cyan", "blue")
    s.pic(*s.on("b0"), "Breakdown, line 20: THE MOTIF doubled over the pin, cyan, in long thin rays", P("infinity", 2, bc, 200, y=90) +
          P("pin", 0, ("white", "cyan"), 90, y=-170) + m.rays_round(8, "blue", 290, 335), {7: 180, 11: 160}, role="b0", names=("infinity", "pin"))
    s.lit(69, "Breakdown: an iris and a swirl spinning and breathing, cyan and blue", m.iris(CYAN, BLUE, 1), 4, beat=0)
    s.lib(70, 0, "prog:animation_a:23", "Breakdown: a comet crossing the sky (the projector's own animation): for ever", beats=8,
          recolor=(CYAN,), names=("comet",))
    s.lib(72, 0, "seq:ripple", "Breakdown: rings rippling outwards, blue", beats=8, recolor=(BLUE, CYAN))
    s.lib(74, 0, "seq:serpent", "Breakdown: a serpent of light slithering, cyan", beats=4, recolor=(CYAN,))
    s.lib(75, 0, "haze:breathing_cone", "Breakdown, haze: a cone of light breathing, blue and cyan", colors=bc)


def _buildback(s: Score) -> None:
    """Bars 76-83, white and violet: the knot in a halo, spirals, the riser, the take-away into the dark."""
    m = motion
    wv = ("white", "purple")
    s.lib(76, 0, "logo:knot_halo", "Build back: the A-Knot in a halo, white and violet", colors=wv, names=("knot",))
    s.lit(77, "Build back: spirals turning, violet and white", m.spiral(VIOLET, 0) + m.spiral(WHITE, 1), 4)
    s.lib(78, 0, "geo:spiral", "Build back: a spiral turning like a coin, white and violet", colors=wv)
    s.lit(79, "Build back: a rotor blade, white and violet", busy(m.sweep(WHITE, VIOLET, 0), "twist")[:8], 4)
    s.lib(80, 0, "geo:lissajous_3_2", "Build back: a lissajous figure warping, violet and white", colors=("purple", "white"))
    s.lit(80, "Build back: the star strobing, violet and white", m.strobe(m.star_chase(VIOLET, WHITE, 0)[:8]), 1.5, beat=2.5)
    s.rise(81, "Riser: twelve beams strobing faster and faster, white and violet", lambda i: spec(m.STAR12, color=(WHITE, VIOLET)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 5.5, 0.3, 0.1, beat=0.5)
    s.lit(82, "Build back: taking it away: the star, a cross, a V, one sheet", m.take_away(VIOLET, WHITE), 2, beat=2)


def _drop2(s: Score) -> None:
    """Bars 84-99, green and violet: the infinity with arrows running round it in eighteen rays, the traveller
    dancing, the title on two calls, a haze sweep between the pictures, the A-Knot pair."""
    m = motion
    gv, vg = ("green", "purple"), ("purple", "green")
    s.hit(84, "Drop 2: spiral into a violet switchback",
          [(m.SWIRL, "arcs"), (m.SHARDS, "lines"), (m.IRIS, "arcs"), (m.BLADES, "lines")],
          (WHITE, VIOLET, GREEN), role="e0")
    s.pic(84, 1.5, "Drop 2: the traveller dancing, arms up", P("dancer", 0, gv, 230), {9: 200, 11: 60}, names=("dancer",))
    s.pic(85, 0, "DROP 2: THE MOTIF: the infinity, arrows running round it, eighteen rays, green and violet",
          P("infinity", 3, ("white", "green"), 260) + m.radial(18, ("green", "purple", "white"), 335, 275), {6: 220}, names=("infinity",))
    _pair(s, 86, ("geo:cinquefoil", "Drop 2: a cinquefoil turning like a coin, green and violet", dict(colors=gv)),
          ("Drop 2: the traveller dancing, the crouch", P("dancer", 2, gv, 230), {9: 220, 11: 60}, ("dancer",), None),
          ("Drop 2: spirals spinning, green and violet", busy(m.spiral(GREEN, 1), "twist") + busy(m.spiral(VIOLET, 0), "twist")))
    points, motion_, how, names = the_word(3, s.room(bar(*s.on("e1"))) - SLACK)
    s.pic(*s.on("e1"), f"Drop 2, call 2: '{WORD}' {how}", points, motion_, role="e1", names=names, text=WORD)
    _pair(s, 88, None, ("Drop 2, call 2: the traveller jumping", P("dancer", 3, gv, 230), {9: 220, 11: 60}, ("dancer",), "e1"),
          ("Drop 2: a rotor blade spinning, green and white", busy(m.sweep(GREEN, WHITE, 2), "twist")[:8]))
    _pair(s, 90, ("logo:knot_pair", "Drop 2: the A-Knot pair, green and violet", dict(colors=gv, names=("knot",))),
          ("Drop 2: the infinity doubled, turning", P("infinity", 2, vg, 250), {6: 170}, ("infinity",), None),
          ("Drop 2: twelve beams chasing, green and violet", m.star_chase(GREEN, VIOLET, 0)[:8]))
    sweep = "haze sweep: " if HAZE_SWEEPS[84] else ""
    _pair(s, 92, ("Drop 2, call 3: the traveller dancing in a ring of rays", P("dancer", 1, gv, 200) + m.rays_round(10, "purple", 270, 335),
                  {9: 220, 11: 60}, ("dancer",), "e2"),
          ("haze:beam_sweep" if HAZE_SWEEPS[84] else "geo:moire", f"Drop 2, {sweep}one long beam swept across the room, green",
           dict(colors=("green", "white"))),
          ("Drop 2: a fan thrown over, violet and green", busy(m.fan_scan(VIOLET, GREEN, 2), "flip")[:8]))
    _pair(s, 94, ("haze:light_sheet_sweep" if HAZE_SWEEPS[84] else "geo:target_cool",
                  f"Drop 2, {sweep}a sheet of light sweeping up and down the room, violet", dict(colors=vg)),
          ("Drop 2: the speedometer, the needle in the red, green and violet", P("speedometer", 2, gv, 240), {11: 180}, ("speedometer",), None),
          ("Drop 2: rings blooming, green and violet", busy(m.bloom(GREEN, VIOLET, 1), "twist")))
    points, motion_, how, names = the_word(4, s.room(bar(*s.on("e3"))) - SLACK)
    s.pic(*s.on("e3"), f"Drop 2, call 4: '{WORD}' {how}", points, motion_, role="e3", names=names, text=WORD)
    _pair(s, 96, None, ("Drop 2, call 4: the crossroads, the chosen way lit green", P("crossroads", 2, ("white", "green"), 240), {11: 120},
                        ("crossroads", "infinity"), "e3"),
          ("Drop 2: twelve beams chasing, violet and white", m.star_chase(VIOLET, WHITE, 1)[:8]))
    s.rise(98, "Riser: twelve beams strobing faster and faster, green and violet", lambda i: spec(m.STAR12, color=(GREEN, VIOLET)[i % 2],
           rotate=(64 - 7 * i) % 65, zoom=225), 6, 0.3, 0.1, beat=0.5)


def _peak(s: Score) -> None:
    """Bars 100-115: THE RAINBOW. The infinity in every colour in a burst of twenty rays, the title in every colour,
    the knot in the rainbow, the crossroads with both ways lit, the traveller dancing in every colour."""
    m = motion
    r = m.rainbow
    s.hit(100, "Peak: the colour wheel bursts open",
          [(m.PETALS, "arcs"), (m.STAR12, "lines"), (m.SAW_RING, "arcs"), (m.PINWHEEL, "lines"),
           (m.SWIRL, "arcs"), (m.SUN, "arcs")], (WHITE, RED, GOLD, GREEN, BLUE, VIOLET))
    s.lib(100, 1.5, "reel:curtain_rainbow", "Rainbow: a curtain of beams in every colour", colors=SIX)
    s.pic(101, 0, "THE PEAK: THE MOTIF: the infinity in every colour in a burst of twenty rays: THE RAINBOW AT LAST",
          R("infinity", 2, 250) + m.radial(20, SIX, 335, 270), {6: 235}, names=("infinity",))
    _pair(s, 102, ("Peak, call 1: the traveller dancing, every colour, in a wheel of beams", R("dancer", 1, 190) + m.radial(12, SIX, 335, 230),
                   {9: 220, 11: 60}, ("dancer",), "e4"),
          ("geo:spiral_melt", "Rainbow: a spiral melting, every colour", dict(colors=SIX, least=0.5)),
          ("Rainbow: twelve beams chasing, every colour", busy(r(m.star_chase, 0))[:8]))
    _pair(s, 104, ("geo:rose_5", "Rainbow: a rose of five petals, every colour", dict(colors=SIX)),
          ("Rainbow: the crossroads, both ways lit, every colour", R("crossroads", 0, 240), {11: 110}, ("crossroads",), None),
          ("Rainbow: twin sheets thrown over, every colour", busy(r(m.twin, 1), "flip")[:8]))
    points, motion_, how, names = the_word(5, s.room(bar(*s.on("e5"))) - SLACK)
    s.pic(*s.on("e5"), f"Peak, call 2: '{WORD}' {how}", points, motion_, role="e5", names=names, text=WORD)
    _pair(s, 106, None, ("Peak, call 2: the speedometer, the needle in the red, every colour", R("speedometer", 2, 240), {11: 200},
                         ("speedometer",), "e5"),
          ("Rainbow: a fan thrown side to side, every colour", busy(r(m.fan_scan, 1), "twist")[:8]))
    _pair(s, 108, ("logo:knot_echo", "Rainbow: the A-Knot echoing outwards in every colour", dict(colors=SIX, names=("knot",))),
          ("Rainbow: the traveller jumping, every colour, speed lines", R("dancer", 3, 210) + SPEED(SIX[::2]), {9: 230, 11: 60}, ("dancer",), None),
          ("Rainbow: rings blooming in every colour", busy(r(m.bloom, 0), "twist")))
    _pair(s, 110, ("Peak, call 3: the infinity, arrows running round it, every colour, in rays", R("infinity", 3, 230) +
                   m.rays_round(12, "white", 270, 335), {11: 180}, ("infinity",), "e6"),
          ("Peak, call 3: the sun, its rays turning, every colour", R("sun", 1, 230), {6: 180}, ("sun",), "e6"),
          ("Rainbow: the star strobing, every colour", m.strobe(r(m.star_chase, 1)[:8])))
    _pair(s, 112, ("geo:cinquefoil", "Rainbow: a cinquefoil turning, every colour", dict(colors=SIX)),
          ("Rainbow: the traveller dancing, arms up, every colour", R("dancer", 0, 230), {9: 230, 11: 60}, ("dancer",), None),
          ("Rainbow: spirals spinning, every colour", busy(m.also(m.spiral(m.OWN, 1), flow=220), "twist") + busy(m.also(m.spiral(m.OWN, 2), flow=250))))
    points, motion_, how, names = the_word(6, s.room(bar(*s.on("e7"))) - SLACK)
    s.pic(*s.on("e7"), f"Peak, call 4: '{WORD}' {how}", points, motion_, role="e7", names=names, text=WORD)
    _pair(s, 114, None, ("Peak, call 4: the crossroads, the chosen way to infinity, every colour", R("crossroads", 2, 240), {11: 160},
                         ("crossroads", "infinity"), "e7"),
          ("Rainbow: rotor blades into the end, every colour", busy(r(m.sweep, 2), "twist")[:8]))


def _outro(s: Score) -> None:
    """Bars 116-122, gold and white, answering the intro: the credits between beams of light, then the last line:
    the infinity drawing itself in beside the knot drawing itself in, over the pin; dark before the song stops."""
    m = motion
    gw = ("yellow", "white")
    s.pic(116, 0, f"Credit: '{CREDITS[0]}' in block capitals, gold, between two beams of white light ({BLOCK})",
          block(CREDITS[0], "gold", CREDIT_BUDGET, 190, y=20) + m.sheets((-230, 230), "white"), CREDIT_MOTION, names=(), text=CREDITS[0],
          least=0.5)
    s.pic(118, 0, f"The title: '{CREDIT_TITLE}' in block capitals, white over a gold beam ({BLOCK})",
          block(CREDIT_TITLE, "white", CREDIT_BUDGET, 180, y=20) + m.sheets((-200,), "yellow"), CREDIT_MOTION, text=CREDIT_TITLE, least=0.5)
    s.pic(*s.on("o0"), "Outro, the last line: THE MOTIF at the end: the infinity and the A-Knot both drawing themselves in, over the pin",
          P("infinity", 0, gw, 110, x=-150, y=20) + art.shift(art.fit_point_budget(brand.knot_partial(0.9, "white"), 50), dx=150, dy=20, scale=0.5) +
          P("pin", 0, gw, 50, y=-200), {12: 140, 11: 120}, role="o0", names=("infinity", "knot", "pin"))
    s.dark(bar(122, 1.5), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: where the song
       moves (LIVELY) it turns like a coin (sideways and over the top in turn); elsewhere it sways (a warp of at
       least WARP_FLOOR). Words never turn (they must stay readable): they sway harder instead."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == "frame" and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
    turn = 0
    for cue in built:
        if cue.kind != "frame":
            continue
        c = list(cue.cnf or [0] * 13)
        b = (cue.at - BAR0) / BAR
        coin = next((speed for first, last, speed in LIVELY if first <= b < last), 0)
        if not any(v >= 128 for v in c[6:11]):
            if coin and not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = coin
                turn += 1
            c[11] = max(c[11], WORD_SWAY if coin else WARP_FLOOR)
        cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _monologue1(s)
    _monologue2(s)
    _haze(s)
    _sung(s)
    _drop1(s)
    _breakdown(s)
    _buildback(s)
    _drop2(s)
    _peak(s)
    _outro(s)
    s.cues.sort(key=lambda c: c.at)
    return s


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: a pasted lyrics page ("" = none); None reads lyrics_source()."""
    built = show.chain(score(lyrics).cues)
    steady(built)
    return show.build(built)


def picture_report(lyrics: str | None = None) -> str:
    """Every picture that belongs to a line: when its word is sung and how far from that the picture is whole."""
    rows_ = [f"  {'line':8} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:8} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.gully [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/gully-icons.png"))
        return
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in argv else None)
    if "--pictures" in argv:
        print(picture_report(pasted))
    elif "--slots" in argv:
        print(slot_report(pasted, words="--no-words" not in argv))
    elif "--missed" in argv:
        print("\n".join(score(pasted).missed) or "nothing was left out")
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
