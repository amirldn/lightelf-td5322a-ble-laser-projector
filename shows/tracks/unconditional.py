"""Unconditional by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/unconditional.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/unconditional-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 140.000 BPM, bar 0 at 0.015 s, so bar n starts at 0.015 + 1.714286 n seconds. The analyser's tempo is
right and the kick-fitted grid agrees (tools.beatgrid --bpm 140: 139.998, first beat 0.015 s); tools.beatgrid's own
first guess, 70, is half of it: in the drops the kick lands on all four beats (the low band, folded over the bar,
peaks on every quarter) and the hats on every off-beat (the highs peak on the second, sixth, tenth and fourteenth
sixteenth), a four-to-the-floor bassline groove. The bar line is the analyser's: the sub bass comes in on it at drop
1 (bar 33, 56.59 s: nothing under 70 Hz through bar 32, full from the first eighth of 33), it stops dead at the end
of bar 56, and the phrases run in eights from bar 1 (crash fills on bars 40, 48, 56, 80, 88, 96, 104). Bar 0 is a
one-bar pickup of pads. The song does not fade: the beat runs to the last bar (the file ends at 180.0 s).

THE SONG, as whole bars (a UK bassline track built on one sung word, the title, and one short line of arrival):

    bars   0-8    INTRO: pads (bar 0), then the kick and the off-beat hats from bar 1; the title sung from bar 4
                  (beat 2.25); the arrival line on bar 8, a falling five-note phrase as the beat cuts
    bars   9-24   THE VOICE: no kick; pads and the title sung, a phrase every two bars from each odd bar
    bars  25-32   BUILD: the title chopped into stabs (three a phrase), a pulsing low note; the riser in 31-32;
                  the arrival line again on bar 32, alone, the same falling phrase
    bars  33-48   DROP 1: the full bassline; the title chopped into a two-bar riff (B flat, A, B flat; the last
                  syllable held on E flat through the even bar), eight times
    bars  49-56   DROP 1 goes on: a new chop; the arrival line on bars 52 and 56; the bass stops dead at 56's end
    bars  57-72   BREAKDOWN: pads, the title sung every two bars; hats back at 65, a filtered bass at 69, the
                  riser in 71-72 (the bass slides in from 72 beat 2)
    bars  73-88   DROP 2, THE PEAK: drop 1's riff again, eight times
    bars  89-104  THE PEAK goes on: drop 1's second chop, the arrival line on 92, 96, 100 and 104, to the end

How the voice was placed: a pitch tracker (librosa pyin) on the harmonic part of the mix (150-3000 Hz) and the
vocal band's energy per sixteenth (tools: librosa HPSS). The drop riff repeats exactly every two bars from 33 to 48
and from 73 to 88 (B flat on beat 0 of each odd bar, A on 1.25, the held E flat from beat 1.25 of the even bar); the
arrival line is the one phrase that falls by semitones (A, G sharp, G, F sharp, F over a bar) and it is found whole
on bars 8 and 32, and its opening notes on beat 0 of bars 52, 56, 92, 96, 100 and 104. In the sung sections (9-24,
57-72) the phrases start on the odd bars (the vocal band's energy is highest on their first beat); those are good to
about half a beat. The page is a loose transcription: 49 lines of the title and 8 of the arrival line. It is dealt
by kind (the n-th arrival line on the page to the n-th arrival phrase, the title lines in order to the title
phrases), and its count matches the phrases measured: 57. `.venv/bin/python -m shows.tracks.unconditional --slots
--no-words` prints where each line lands without printing it.

THE STORY. The song gives one thing over and over with nothing asked back, and arrives somewhere. The show tells it
as LOVE WITHOUT CONDITIONS, and its lead is THE LOCK (a new picture, `padlock`): a padlock shut (the conditions);
sprung open; turned into a heart, the love lock that couples hang on a bridge; and at the end the love lock itself
sprung open, the heart free. Love is given with open hands (`heart_in_hands`, new: two hands held out, empty; a
heart resting in them; lifted and glowing; flying free on two little wings). The title's phrases get love in
pictures, never the same twice: a heart beating, two people holding each other, a parent and child, two rings, a
house with a heart in its window, a couple twirling, a letter sealed with a heart, two jigsaw halves coming together,
hands joined, cupid's arrow. The arrival line gets what it names: a car coming head-on out of the night (`car_front`,
new: lamps lit, headlights spreading, full beam) and, as the DJ's word for a rewind, a record spun back.

  * Intro (0-8), white and red, a valentine in the dark: THE MOTIF first, a padlock shut, small; two sheets of
    light crossing like headlights; a rose of three petals; the A-Knot in a gradient, then headlight beams; the
    title on a heartbeat line on the first sung phrase; petals opening; one beam from the corner, then red rays;
    two open hands held out, empty; the car's lamps lit as the arrival line falls.
  * The voice (9-24), red and gold, then gold and white, the love story: a heart beating, two people holding each
    other, a parent and child, the padlock sprung open, the title between two hearts, two rings, a house with a
    heart in its window, a couple twirling; between them orbits, a lissajous, stars, a curtain, a spirograph, the
    knot as a badge, a lattice, a cone of light, and drawn beams (rays, corner fans, headlights) on beat 2 of
    every phrase.
  * Build (25-32), green and white, the charge: a heartbeat racing; the projector's own SPARKLE TRAIL for two
    bars; the title between white sheets; the riser; THE MOTIF, the lock become a heart; the car at full beam on
    the arrival line, then dark.
  * Drop 1 (33-48), red, white and gold, the heart given: THE MOTIF, the love lock with the A-Knot drawing itself in
    over it, sixteen beams; the title on a red heartbeat under gold fans; a heart beating big; two people cheek to
    cheek; the title under a white heart; hands thrown up; the crowd; two rings glinting; drawn beams on beat 2 of
    every phrase and a beam list or a look (a polygon tunnel twisting, shapes growing sides, a cross opening into
    a star, the knot radiating) on beat 1 of its second bar.
  * Drop 1 goes on (49-56), cyan, white and red, headlights and tail-lights: a heart in open hands; the knot in a
    pair; the arrival line's word over two headlight beams; a record spun back; a row of finger beams; the crowd under a
    bolt; the car at full beam; the beams taken away.
  * The haze (57-64) is THE HAZE SECTION, green and white, a held breath: beams in the air and no picture (a
    rippling sky, a harp sweeping, a ladder climbing, one beam from the corner, a tunnel), beam lists between them;
    each sung phrase lands a new haze look.
  * Breakdown (65-72), gold and green, love in bloom: the projector's own FLOWERS for two bars; THE MOTIF, the love
    lock glowing in green rays; the knot in the wall's corners; the title on a green heartbeat; cupid's arrow; the
    riser.
  * Drop 2 (73-96) is THE PEAK and THE RAINBOW: the love lock in every colour in thirty beams; the title under a
    heart of every colour; two people holding each other, a parent and child, the knot in every colour, the title
    on a rainbow heartbeat, two rings, the crowd's hands up; then the heart flying free of open hands, the house,
    the car at full beam, the record spun back, hands up, the car again, all in every colour, with drawn beams and
    rainbow lists between them every two or three beats.
  * Outro (97-104), white and red, answering the intro: THE MOTIF at the end, the love lock sprung open, the heart
    free (the intro's lock was shut); the A-Knot drawing itself in beside the heart flown free; the credits; dark
    as the song ends.
  * THE MOTIF, THE LOCK: shut, small, white over a red floor of light (bar 0); a heart-shaped love lock, green rays
    (31); the love lock with the knot drawing itself in over it, sixteen red and white beams (33); glowing in twelve
    green rays over a gold floor (67); in every colour in thirty beams (73); sprung open, white and red (97).
  * The title is on the wall seven times from the page and never looks the same (`title_look`): white on a red
    heartbeat line; gold between two red hearts; white on a red heartbeat under gold fans; red under a white heart;
    gold on a green heartbeat that beats twice; white under a heart of every colour; white on a heartbeat of every
    colour with rays rising under it. The build has it in green between white sheets (with no page too), the
    credits in white over a gold rule.

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/, and MPH's Run, Let It Loose, On My Own, Pensacola,
Skin To Skin and Smoke): the palette is A VALENTINE (red and white, gold, a green haze and a green bloom; no violet
and almost no blue); the words are plain FUTURAL capitals ON A HEARTBEAT (`on_pulse`: a heart monitor's trace of
light under the word, one blip, never across it), the artist's credit in TIMES ITALIC; the signature effect family
is HEARTBEATS AND HEADLIGHTS: two sheets crossing like headlights, beams pulsing in pairs, light coming at you
(tunnels, polygon gates, a starburst rushing at you), a harp of beams, a rippling sky; geometry no recent song used
(a rose of three and of four, a lissajous of five and four, a spirograph of seven and two, a lissajous knot, a
target, shapes growing sides, a cross opening into a star); the projector's own sparkle trail and flowers.

COLOUR, a plan per section: white and red (intro); red and gold, then gold and white (the voice); green and white
(the build); red, white and gold (drop 1); cyan, white and red (drop 1 goes on); green and white (the haze); gold
and green (the bloom); THE WHOLE RAINBOW only from bar 73 (PEAK); white and red (the outro), the credits in gold and
white.

CREDITS: MPH (gold, Times Italic, a rule of white light under it) at bar 100, again at 101 over a red heartbeat line,
then the title UNCONDITIONAL (white, the plain face, on a red heartbeat line) at bar 102 beat 2 (it is the dearest
frame to send, so the artist's second card stays whole while it draws in); dark at bar 104 beat 2.5, as the song
ends.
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
from ..motion import (BLUE, CYAN, GOLD, GREEN, RED, WHITE, WIRE, busy, spec)

if __name__ == "__main__":   # as a script: the library has already loaded this file as shows.tracks.*, so use that copy
    import sys               # (its pictures are registered once, by it)
    from shows.tracks import unconditional as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Unconditional"
ARTIST = "MPH"
CREDITS = ("MPH",)
CREDIT_TITLE = "UNCONDITIONAL"
AUDIO = "music/unconditional.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "unconditional-lyrics.txt"
DURATION = 180.0

BPM = 140.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.015                     # bar 0: the sub bass comes in on bar 33 of this grid
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (0, "INTRO: the lock"), (9, "THE VOICE: love, the story"), (25, "BUILD: the heart races"),
    (33, "DROP 1: the heart given"), (49, "DROP 1: headlights, the arrival"), (57, "THE HAZE: a held breath"),
    (65, "BREAKDOWN: love in bloom"), (73, "THE PEAK: RAINBOW, the heart flies free"), (89, "THE PEAK: RAINBOW, the arrival"),
    (97, "outro: the hands again, credits")]
DROPS = (33, 73)                               # the hits, each out of the dark
DROP_ANSWER_BEAT = 3                           # a measured kick after the lock has landed on the first word
RISERS = (33, 73)                              # the drops a riser climbs into
PEAK = 73                                      # the rainbow waits for this bar
MOTIF = (0, 31, 33, 67, 73, 97)                # where THE LOCK comes back
HAZE_BARS = (57, 65)                           # the haze section: beams in the air, no picture
BUILTINS = ((27, 29), (65, 67))                # the projector's own animations (bars): not judged by video
CREDIT_BAR = 99                                # the lines from here on are sung under the credits
BLACKOUT = 0.72
SHORT_BLACKOUT = 0.25
WORD_FONT = "Futural"                          # the words: plain capitals on a heartbeat
CREDIT_FONT = "Times Italic"                   # the artist's credit
TITLE_WORDS = ("UNCONDITIONAL",)               # the title's own word (the only word up without the lyrics page)
OWN_WORDS = TITLE_WORDS + (CREDIT_TITLE,)      # plus CREDITS
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((33, 57, 205), (73, 97, 225))        # where still pictures turn like a coin, and how fast
HAZE_SWEEPS = {n: random.Random(f"unconditional:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 160                               # the least sway a frame has anywhere else
WORD_SWAY = 200                                # how hard a word sways
CREDIT_MOTION = {11: 215}                      # the credits sway (no pulse: each lives two bars)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}

T, A = "title", "arrival"      # the two kinds of line: the title sung, and the arrival line


def _titles(first: int, n: int, beat: float = 0.0, beats: float = 7.0) -> list[tuple]:
    """n title phrases, one every two bars from bar `first` (an odd bar)."""
    return [(first + 2 * k, beat, beats, T) for k in range(n)]


# Where the voice is, measured on the song: (bar, beat, beats sung, kind of line).
ONSETS = {
    "a": [(4, 2.25, 6.0, T), (8, 0.0, 4.0, A)] + _titles(9, 8),               # the intro and the voice
    "b": _titles(25, 4),                                                      # the build: the title chopped
    "c": [(32, 0.0, 4.0, A)] + _titles(33, 8),                                # the shout; drop 1's riff
    "d": [(49, 0.5, 5.0, T), (51, 0.5, 5.0, T), (52, 0.0, 4.0, A),            # drop 1 goes on
          (53, 0.5, 5.0, T), (55, 0.5, 5.0, T), (56, 0.0, 4.0, A)],
    "e": _titles(57, 8),                                                      # the haze and the bloom
    "f": _titles(73, 8),                                                      # the peak: the riff
    "g": [(89, 0.5, 5.0, T), (91, 0.5, 5.0, T), (92, 0.0, 4.0, A), (93, 0.5, 5.0, T),   # the peak goes on
          (95, 0.5, 5.0, T), (96, 0.0, 4.0, A), (97, 0.5, 5.0, T)],
}
UNDER_CREDITS = [(99, 0.5, 5.0, T), (100, 0.0, 4.0, A), (101, 0.5, 5.0, T), (103, 0.5, 5.0, T), (104, 0.0, 4.0, A)]
PAGE_LINES = 57                                # the page's lines
ARRIVALS = (1, 20, 24, 27, 49, 51, 53, 55)     # the page's arrival lines (0-based); every other line is the title


def _deal() -> tuple[dict, tuple]:
    """Each role's page line: the n-th arrival phrase gets the n-th arrival line of the page, the title phrases the
    other lines in order. Also the page lines sung under the credits (no slot)."""
    rows = sorted([(n + beat / 4, f"{part}{k}", kind) for part, rr in ONSETS.items() for k, (n, beat, _, kind) in enumerate(rr)] +
                  [(n + beat / 4, None, kind) for n, beat, _, kind in UNDER_CREDITS])
    arrivals = iter(ARRIVALS)
    titles = iter(k for k in range(PAGE_LINES) if k not in ARRIVALS)
    page, under = {}, []
    for _, role, kind in rows:
        k = next(arrivals if kind == A else titles)
        if role:
            page[role] = k
        else:
            under.append(k)
    return page, tuple(under)


PAGE, CREDITED = _deal()
UNSUNG = CREDITED
WORD_AT = {"a0": 0, "a6": 0, "c2": 0, "c5": 0, "e6": 0, "f1": 0, "f5": 0, "d2": 0}
TITLE_SPOTS = ("a0", "a6", "c2", "c5", "e6", "f1", "f5")    # the title from the page, in order: a different look each time


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the heart given' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice: where words go ----------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line in time order (the ones under the credits have none)."""
    return sorted((Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
                   for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)), key=lambda s: s.bar)


LINES = tuple(s.role for s in _slots())
KIND = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/unconditional-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def page_lines(lyrics: str) -> list[str]:
    """The page's lines in order, a bracketed line (an ad-lib sung on its own) by its bracketed words."""
    sections, _ = parse_lyrics(lyrics, tags={})
    return [line.text or " ".join(line.asides) for _, part in sections for line in part if line.text or line.asides]


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The line slots with their words, and notes about anything that had no slot. The page has no section
    headers; its lines are dealt by kind and place (PAGE). The last lines (CREDITED) are sung under the credits.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    lines = page_lines(lyrics_source() if lyrics is None else lyrics)
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    used = set(PAGE.values())
    notes = [f"line {k + 1} of the page: " + ("sung under the credits, no slot" if k in CREDITED else "no slot")
             for k in range(len(lines)) if k not in used]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'line':6} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'kind':7}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = math.floor(s.bar), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:6} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   {PAGE[s.role] + 1:4d}  "
                    f"{KIND[s.role]:7}  {'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def words_of(text: str | None) -> list[str]:
    return [w for w in re.split(r"[\s\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]


def key_word(text: str | None, n: int = 0) -> str | None:
    """Word n of a line, clean, or None. A word with an apostrophe is passed over (it would read wrong without it)."""
    words = words_of(text)
    if not words or not -len(words) <= n < len(words) or "'" in words[n] or "\u2019" in words[n]:
        return None
    return clean(words[n])


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons.arc


def _r(stroke) -> list:
    return [[round(x), round(y)] for x, y in stroke]


def _heart(cx: float, cy: float, size: float) -> list:
    """The kit's heart outline (shows/icons.py), `size` its half-height, centred on (cx, cy)."""
    (_, outline), = icons.ICONS["heart"].draw(1)
    return _r([[cx + x * size / 90, cy + y * size / 90] for x, y in outline])


def _hand_cup(side: int) -> list:
    """One hand held out from the side, palm up (side -1 the left hand, 1 the right): the forearm coming in from
    the edge, the palm and the fingers reaching to the middle, the thumb raised at the back of the palm."""
    outline = [[-100, -72], [-60, -58], [-22, -46], [-6, -38], [-6, -30], [-30, -30], [-48, -32], [-54, -14], [-48, 0],
               [-58, 0], [-68, -22], [-80, -34], [-100, -46]]
    finger = [[-34, -36], [-14, -40]]
    return [(0, _r([[-side * x, y] for x, y in outline])), (0, _r([[-side * x, y] for x, y in finger]))]


def heart_in_hands(k: int = 0) -> list:
    """Love given with open hands: 0 two cupped hands held out, empty; 1 a heart resting in them; 2 the heart
    lifted above them, glowing; 3 the heart flying free, high, on two little wings, the hands still open."""
    k %= 4
    hands = _hand_cup(-1) + _hand_cup(1)
    if k == 0:
        return hands + [(1, [[0, -10], [0, 4]])]
    if k == 1:
        return hands + [(1, _heart(0, 4, 32))]
    if k == 2:
        glow = [(1, [[-58, 34], [-82, 44]]), (1, [[58, 34], [82, 44]]), (1, [[0, 84], [0, 100]])]
        return hands + [(1, _heart(0, 38, 40))] + glow
    wing = [[-26, 64], [-46, 84], [-72, 92], [-88, 86], [-76, 78], [-82, 70], [-64, 66], [-66, 58], [-32, 52]]
    return hands + [(1, _heart(0, 60, 34)), (1, _r(wing)), (1, _r([[-x, y] for x, y in wing]))]


def car_front(k: int = 0) -> list:
    """A car coming at you, head-on out of the night: 0 its lamps lit; 1 the headlights spreading towards you; 2
    full beam, the lamps flaring."""
    k %= 3
    body = (0, [[-96, -40], [-96, 0], [-80, 30], [-50, 34], [-38, 70], [38, 70], [50, 34], [80, 30], [96, 0], [96, -40], [-96, -40]])
    wheels = [(0, [[-84, -40], [-84, -62], [-56, -62], [-56, -40]]), (0, [[84, -40], [84, -62], [56, -62], [56, -40]])]
    lamps = [(1, _r(_arc(x, -12, 15, 12, 0, 360, 6))) for x in (-64, 64)]
    grille = (0, [[-30, -22], [30, -22]])
    out = [body] + wheels + lamps + [grille]
    if k == 1:
        out += [(1, [[-70, -26], [-98, -96]]), (1, [[-58, -26], [-30, -96]]), (1, [[70, -26], [98, -96]]), (1, [[58, -26], [30, -96]])]
    if k == 2:
        out = [body] + wheels + lamps
        out += [(1, [[-74, -20], [-100, -100]]), (1, [[-54, -22], [-14, -100]]), (1, [[74, -20], [100, -100]]), (1, [[54, -22], [14, -100]]),
                (1, [[-30, -12], [-44, -12]]), (1, [[30, -12], [44, -12]])]
    return out


def padlock(k: int = 0) -> list:
    """A padlock: 0 locked; 1 unlocked, its shackle sprung up and open (no conditions); 2 a heart-shaped love lock,
    locked for good; 3 the love lock sprung open, the heart free."""
    k %= 4
    if k >= 2:
        body = (0, _heart(0, -30, 70))
        if k == 2:
            shackle = (1, _r([[-28, 22]] + _arc(0, 50, 28, 32, 180, 0, 5) + [[28, 22]]))
        else:
            shackle = (1, _r([[28, 22], [28, 66]] + _arc(0, 66, 28, 30, 0, 180, 5) + [[-28, 52]]))
        return [body, shackle, (1, _r(_arc(0, -22, 9, 9, 0, 360, 5))), (1, [[0, -30], [0, -50]])]
    body = (0, [[-56, -90], [56, -90], [56, 4], [-56, 4], [-56, -90]])
    keyhole = [(1, _r(_arc(0, -32, 10, 10, 0, 360, 5))), (1, [[0, -42], [0, -66]])]
    if k == 0:
        shackle = (0, _r([[-34, 4]] + _arc(0, 44, 34, 40, 180, 0, 6) + [[34, 4]]))
    else:
        shackle = (0, _r([[34, 4], [34, 60]] + _arc(0, 60, 34, 38, 0, 180, 6) + [[-34, 40]]))
    return [body, shackle] + keyhole


PICTURES = {
    "heart_in_hands": icons.Icon(heart_in_hands, 4, {11: 150},
                                 "two open hands held out: empty, a heart resting in them, the heart lifted glowing, flying free; a gentle sway"),
    "car_front": icons.Icon(car_front, 3, {11: 120}, "a car head-on out of the night: lamps lit, headlights spreading, full beam; a warp"),
    "padlock": icons.Icon(padlock, 4, {8: 150}, "a padlock: locked, sprung open, a heart-shaped love lock, the love lock sprung open; turn it like a coin"),
}
icons.add(PICTURES, {"heart_in_hands": (2, {"love", "heart", "people", "gift"}), "car_front": (3, {"car", "road", "night", "travel"}),
                     "padlock": (2, {"love", "lock", "choice", "free"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "red"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


# --- the lettering: words on a heartbeat ------------------------------------------------------------------------

def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


SCHEME = {"yellow": "gold", "purple": "violet"}          # a colour's name as a lettering scheme (one colour)
WORD_WIDTH = 318                                       # the title fills the wall's width: its letters are ±32 tall
LOW = -40                                              # nothing that dresses a word comes nearer its middle than this


def lettered(text: str, color: str, budget: int, height: float = 130, y: float = 0, width: float = WORD_WIDTH,
             font: str = WORD_FONT) -> list[list[int]]:
    """Plain capitals in one colour."""
    return motion.lettering(text, font, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def fit(text: str, room: int, extra: list, font: str = WORD_FONT, most: int = 124) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under its reading floor)."""
    return max(motion.floor_cost(text, font) + 6, min(motion.cost(text, font) + 4, most, room - len(extra)))


def extent(text: str, height: float = 130, width: float = WORD_WIDTH, y: float = 0) -> tuple[float, float, float]:
    """(half-width, bottom, top) of the word's letters."""
    letters = [p for p in lettered(text, "white", motion.cost(text, WORD_FONT) + 4, height, y=y, width=width) if p[2]]
    return max(abs(p[0]) for p in letters), min(p[1] for p in letters), max(p[1] for p in letters)


def trace(color: str | tuple, half: float, y: float, blips: int = 1) -> list[list[int]]:
    """A heart monitor's trace of light from -half to +half at height y: flat, then `blips` beats (a small bump, a
    sharp spike down and up), flat again. Every segment can take the next colour of a tuple."""
    colors = color if isinstance(color, tuple) else (color,)
    path = [[-half, y]]
    xs = [0] if blips == 1 else [-60, 60]
    for x in xs:
        path += [[x - 46, y], [x - 34, y + 10], [x - 24, y], [x - 12, y], [x - 4, y + 34], [x + 6, y - 48], [x + 14, y], [x + 34, y]]
    path += [[half, y]]
    out = [[round(path[0][0]), round(path[0][1]), 0, 0]]
    for i, (x, yy) in enumerate(path[1:]):
        out.append([round(x), round(yy), C(colors[i % len(colors)]), 0])
    return out


def box_of(letters: list[list[int]]) -> tuple[int, int, int, int]:
    """(left, right, bottom, top) of the lit points of a word: what nothing else in its frame may cross."""
    lit = [p for p in letters if p[2]]
    return min(p[0] for p in lit), max(p[0] for p in lit), min(p[1] for p in lit), max(p[1] for p in lit)


def dressed(letters: list[list[int]], extra: list[list[int]]) -> tuple[list[list[int]], tuple]:
    """A word and what dresses it, as one frame, with the box its letters fill."""
    return letters + extra, box_of(letters)


def on_pulse(text: str, color: str, line: str | tuple, room: int, extra: list | None = None, blips: int = 1,
             y: float = 30) -> tuple[list[list[int]], tuple]:
    """THE LETTERING: a word in plain capitals, one colour, on a heart monitor's trace of light that runs under it
    (one blip, or two), `extra` round it; nothing crosses the letters. Returns (points, the letters' box)."""
    half, bottom, _ = extent(text, y=y)
    around = trace(line, half, bottom - 64, blips) + (extra or [])
    return dressed(lettered(text, color, fit(text, room, around), y=y), around)


def fans_above(color: str, n: int = 3, low: float = 110) -> list[list[int]]:
    """Beams from both top corners fanning down towards the word, every one stopping above it."""
    out = []
    for i in range(n):
        x = 40 + 220 * i / max(1, n - 1)
        for sx in (-1, 1):
            out += [[sx * 330, 330, 0, 0], [round(sx * x), round(low), C(color), 0]]
    return out


def rays_below(colors: tuple, n: int = 6, high: float = -120) -> list[list[int]]:
    """Beams rising from the floor towards the word, every one stopping under it."""
    out = []
    for i in range(n):
        x = -300 + 600 * i / max(1, n - 1)
        out += [[round(x * 0.4), -330, 0, 0], [round(x), round(high), C(colors[i % len(colors)]), 0]]
    return out


def heart_over(colors: tuple, y: float = 190, size: float = 110, each: bool = False) -> list[list[int]]:
    """A big heart over the word, its point stopping above the letters."""
    return icons.icon("heart", 1, colors, size, 0, y, each=each)


def hearts_beside(color: str, half: float, y: float = 30) -> list[list[int]]:
    """A small heart either side of the word, outside its letters."""
    out = []
    for side in (-1, 1):
        pts = _heart(side * min(318, half + 28), y, 20)
        out += [[pts[0][0], pts[0][1], 0, 0]] + [[x, yy, C(color), 0] for x, yy in pts]
    return out


def italic(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 300) -> list[list[int]]:
    """Times Italic capitals, one colour (the artist's credit)."""
    return motion.lettering(text, CREDIT_FONT, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def rules(color: str, y: float = -150, half: float = 220) -> list[list[int]]:
    """A rule of light under (or over) a word."""
    return [[-half, round(y), 0, 0], [half, round(y), C(color), 0]]


def title_look(k: int, word: str, room: int) -> tuple[tuple, dict, str]:
    """The title from the page, a different way each time: ((points, letters' box), motion, how)."""
    room = min(room, 158)
    if k == 0:                                            # the intro: white on a red heartbeat
        return on_pulse(word, "white", "red", room), {11: 190}, "in white on a red heartbeat line"
    if k == 1:                                            # the voice: gold between two red hearts
        half, _, _ = extent(word, y=0, width=WORD_WIDTH - 50)
        extra = hearts_beside("red", half, 0)
        return dressed(lettered(word, "yellow", fit(word, room, extra), y=0, width=WORD_WIDTH - 50), extra), {11: 200}, \
            "in gold between two red hearts"
    if k == 2:                                            # drop 1: white on a red heartbeat under gold fans
        return on_pulse(word, "white", "red", room, fans_above("yellow")), {11: 210}, "in white on a red heartbeat line under gold fans"
    if k == 3:                                            # drop 1: red under a white heart
        extra = heart_over(("white", "white"), 175, 100)
        return dressed(lettered(word, "red", fit(word, room, extra), y=-40), extra), {11: 210}, "in red under a white heart"
    if k == 4:                                            # the bloom: gold on a green heartbeat that beats twice
        return on_pulse(word, "yellow", "green", room, blips=2), {11: 200}, "in gold on a green heartbeat line beating twice"
    if k == 5:                                            # the peak: white under a heart of every colour
        extra = heart_over(SIX, 175, 100, each=True)
        return dressed(lettered(word, "white", fit(word, room, extra), y=-40), extra), {11: 215}, "in white under a heart of every colour"
    extra = rays_below(SIX)                               # the peak: white on a rainbow heartbeat, rays rising
    return on_pulse(word, "white", SIX, room, extra, y=60), {11: 215}, "in white on a heartbeat line of every colour, rays rising under it"


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 14                                   # points kept back from the room a frame has: about a tenth of a second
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
        self.titles = 0

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int = 0) -> str | None:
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

    def line(self, role: str, what: str, points, motion_, names: tuple = (), text: str | None = None, beats: float = 0.0,
             least: float = 0.7) -> show.Cue | None:
        """A picture on the line sung at `role`, whole on its onset (plus `beats`)."""
        return self.pic(*self.on(role, beats), f"{line_name(role)}: {what}", points, motion_, role=role, names=names, text=text, least=least)

    def lit(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0, role: str | None = None) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time with a little to spare (too long a list is thinned to
        every other step), noted in `missed` if not."""
        at, last = bar(n, beat), self.last(bar(n, beat))
        while True:
            scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
            cue = show.program(at, label, scenes)
            chained = last is not None and show.is_program(last)
            if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP + SPARE:
                return self._add(cue, scenes=scenes, role=role)
            if len(specs) <= 2:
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
            if last is None or at - show.cue_seconds(made.commands[:1] if chained else made.commands) - last.at >= SEND_GAP + SPARE:
                return self._add(made, scenes=scenes, **tags)
            if len(scenes) <= 2:
                self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                return None
            scenes = [dataclasses.replace(x, seconds=min(25.5, round(x.seconds + y.seconds, 1))) for x, y in zip(scenes[::2], scenes[1::2])] + \
                     (scenes[-1:] if len(scenes) % 2 else [])

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0,
             **tags) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP + SPARE:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes, **tags)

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
            room = self.room(at) - SLACK
            points = motion.hard_fit(points, min(len(points), room - round(SHORT_BLACKOUT * WIRE)))
            cue = self.slam(n, label, points, motion_, dark=min(blackout, (room - len(points)) / WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def word_line(self, role: str, what: str, look, fallback, beats: float = 0.0, names: tuple = ()) -> show.Cue | None:
        """The line's word (WORD_AT) drawn by `look(word, room) -> (points, motion, how)`; or, with no word (no lyrics
        page, a blocked word, too little room for it to read), the `fallback` picture: (label, points, motion, names)."""
        said = self.key(role, WORD_AT[role])
        at = bar(*self.on(role, beats))
        room = self.room(at) - SLACK
        if not said or room < motion.floor_cost(said, WORD_FONT) + 24:
            label, points, motion_, names = fallback
            return self.line(role, label, points, motion_, names=names, beats=beats)
        (points, box), motion_, how = look(said, room)
        cue = self.line(role, f"its word {how} ({WORD_FONT}) {what}".rstrip(), points, motion_, text=said, beats=beats, names=names)
        if cue is not None:
            cue.box = box
        return cue

    def title_word(self, role: str, fallback) -> show.Cue | None:
        """The title sung, its word its next way (`title_look`)."""
        k = self.titles
        self.titles += 1
        return self.word_line(role, "", lambda w, room: title_look(k, w, room), fallback)

    def own_title(self, n: float, beat: float, what: str, color: str, sheet_color: str, role: str | None = None) -> show.Cue | None:
        """The title's word between two sheets of light, whole on bar n + beat (it is the show's own word)."""
        word = TITLE_WORDS[0]
        extra = motion.sheets((-170, 170), sheet_color)
        room = self.room(bar(n, beat)) - SLACK
        points, box = dressed(lettered(word, color, fit(word, room, extra)), extra)
        cue = self.pic(n, beat, f"{what}: the title's word in {color} between {sheet_color} sheets of light", points, {11: 200},
                       text=word, role=role)
        if cue is not None:
            cue.box = box
        return cue


def line_name(role: str) -> str:
    """'Drop 1, line 25' for a role: the part of the song and the line's number on the page."""
    part = {"a": "The voice", "b": "Build", "c": "Drop 1", "d": "Drop 1, the arrival", "e": "Breakdown", "f": "The peak",
            "g": "The peak, the arrival"}[role[0]]
    return f"{part}, line {PAGE[role] + 1}"


def drawn_knot(fraction: float, budget: int, scale: float = 1.0, dx: float = 0, dy: float = 0, color: str = "white"):
    """The A-Knot drawing itself in (the first `fraction` of its line)."""
    return art.shift(art.fit_point_budget(brand.knot_partial(fraction, color), budget), dx=dx, dy=dy, scale=scale)


# --- beams: heartbeats and headlights ----------------------------------------------------------------------------

def flashes(a: int, b: int):
    """A riser's flash: eight beams in pairs (a heartbeat), the colour swapping, a notch round each time."""
    return lambda i: spec(motion.STAR8, color=(a, b)[i % 2], rotate=(64 - 5 * i) % 65, zoom=225)


def headlights(a: int, b: int, k: int = 0) -> list[tuple]:
    """Two sheets crossing like headlights, opening to a cross and back, doubled on every step (a heartbeat)."""
    return busy(motion.twin(a, b, k), "twist")


def beam_frame(s: Score, n: float, beat: float, what: str, kind: str, colors: tuple, k: int = 0) -> show.Cue | None:
    """Beams between the pictures of a drop, drawn as a small frame (a list cannot always be sent between two
    pictures two beats apart): `kind` is a library look id, or 'radial', 'fans', 'rays', 'cross' or 'lights'
    drawn here, each with a firmware motion of its own."""
    m = motion
    if ":" in kind:
        return s.lib(n, beat, kind, what, colors=colors[:2])
    points, motion_ = {
        "radial": (lambda: (m.radial(16, colors, 335, 0, 11 * k), {6: 205})),
        "fans": (lambda: (m.corner_fans(3, colors, 0.4, bottom=k % 2 == 0), {7: 180})),
        "rays": (lambda: (m.rays_round(12, colors[0], 120, 335) if len(colors) < 3 else m.radial(12, colors, 335, 120), {6: 220})),
        "cross": (lambda: (m.radial(8, colors, 335, 0, 22.5) + m.sheets((-300, 300), colors[-1]), {8: 200})),
        "lights": (lambda: (m.segs([((-330, -300), (60, 120)), ((-330, -260), (120, 60)), ((330, -300), (-60, 120)), ((330, -260), (-120, 60))],
                                   colors[0]) + m.sheets((-310,), colors[-1]), {7: 190})),
    }[kind]()
    return s.pic(n, beat, what, points, motion_)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-8, white and red: THE MOTIF first (the open hands, empty); headlights crossing; a rose; the knot in
    a gradient; the title on a heartbeat; petals; one beam; a locked padlock; the car's lamps lit."""
    m = motion
    wr, rw = ("white", "red"), ("red", "white")
    s.pic(0, 0, "Intro: THE MOTIF is first drawn: a padlock, locked (the conditions), small, a red floor of light",
          P("padlock", 0, wr, 130) + m.sheets((-300,), "red"), {8: 150}, names=("padlock",))
    s.lit(1, "Intro: two sheets crossing like headlights, white and red", headlights(WHITE, RED), 4)
    s.lib(2, 0, "geo:rose_3", "Intro: a rose of three petals of light, white and red", colors=wr)
    s.lib(3, 0, "logo:knot_gradient", "Intro: the A-Knot in a gradient, white and red", colors=wr, names=("knot",))
    beam_frame(s, 3, 2, "Intro: headlight beams crossing the room, white and red", "lights", wr)
    s.title_word("a0", ("a heart beating small on a heart monitor's trace", P("heart", 0, rw, 120, y=60) + trace("white", 300, -120),
                        {11: 190}, ("heart",)))
    s.lit(5, "Intro: petals opening and closing, red and white", busy(m.bloom(RED, WHITE, 0)), 4, beat=2.25)
    s.lib(6, 0, "reel:single_beam", "Intro: one beam from the corner to the middle of the wall, white", colors=("white", "red"))
    beam_frame(s, 6, 2, "Intro: twelve red rays spinning", "rays", ("red",))
    s.pic(7, 0, "Intro: two open hands held out, empty: what is given, red rays", P("heart_in_hands", 0, wr, 180) +
          m.rays_round(8, "red", 270, 335), {11: 170}, names=("heart_in_hands",))
    s.line("a1", "a car head-on out of the night, its lamps lit, a white floor of light", P("car_front", 0, wr, 170) + m.sheets((-300,), "white"),
           {11: 160}, names=("car_front",))


VOICE_BEAMS = {"rays": "rays spinning round the wall", "fans": "beams fanning up from the floor's corners",
               "lights": "headlight beams crossing the room"}
NAMES = {"red": "red", "yellow": "gold", "white": "white", "green": "green"}


def _voice(s: Score) -> None:
    """Bars 9-24, red and gold, then gold and white: the love story, a picture a phrase and beams between."""
    m = motion
    rg, gr, gw, wg = ("red", "yellow"), ("yellow", "red"), ("yellow", "white"), ("white", "yellow")
    s.line("a2", "a heart beating, gold rays", P("heart", 1, rg, 170) + m.rays_round(8, "yellow", 260, 335), {5: 110, 11: 120}, names=("heart",))
    s.lit(10, "The voice: dots of light in orbit, red and gold", busy(m.orbit(RED, GOLD, 0)), 3, beat=1)
    s.line("a3", "two people holding each other close, a gold sheet", P("embrace", 0, rg, 190) + m.sheets((-300,), "yellow"), {11: 160},
           names=("embrace",))
    s.lib(12, 1, "geo:lissajous_5_4", "The voice: a lissajous of five and four turning, red and gold", colors=rg)
    s.line("a4", "a parent and child hand in hand, red rays", P("parent_and_child", 0, gr, 190) + m.rays_round(6, "red", 280, 335), {11: 160},
           names=("parent_and_child",))
    s.lit(14, "The voice: four stars taking turns, gold and red", m.star_chase(GOLD, RED, 0)[:8], 3, beat=1)
    s.line("a5", "the padlock sprung open: no conditions, gold rays", P("padlock", 1, gr, 180) + m.rays_round(8, "yellow", 270, 335),
           {8: 160}, names=("padlock",))
    s.lib(16, 1, "logo:knot_badge", "The voice: the A-Knot as an enamel badge, gold and white", colors=gw, names=("knot",))
    s.title_word("a6", ("the heart resting in the open hands, gold rays", P("heart_in_hands", 1, gw, 180) + m.rays_round(8, "red", 270, 335),
                        {11: 170}, ("heart_in_hands",)))
    s.lit(18, "The voice: a curtain of beams breathing, gold and white", m.curtain(GOLD, WHITE, 0), 3, beat=1)
    s.line("a7", "two wedding rings linked, gold sheets", P("rings", 0, wg, 180) + m.sheets((-300, 300), "yellow"), {8: 160}, names=("rings",))
    s.lib(20, 1, "geo:spirograph_7_2", "The voice: a spirograph of seven and two tumbling, gold and white", colors=gw)
    s.line("a8", "a house with a heart in its window, gold rays", P("house", 1, wg, 180) + m.rays_round(8, "yellow", 270, 335), {11: 160},
           names=("house",))
    s.lit(22, "The voice: a lattice of beams flickering, white and gold", m.lattice(WHITE, GOLD, 0), 3, beat=1)
    s.line("a9", "a couple twirling, hand in hand, white fans", P("couple", 1, gw, 190) + m.corner_fans(2, ("white",), 0.3), {8: 160},
           names=("couple",))
    s.lib(24, 1, "seq:cone_breath", "The voice: a cone of light breathing, green", recolor=(GREEN,))
    for i, n in enumerate(range(9, 25, 2)):               # beams on beat 2 of each phrase's first bar (1.5 before a long look)
        colors = (rg, gr, rg, gr, gw, wg, gw, wg)[i]
        kind = ("rays", "fans", "lights", "rays", "fans", "lights", "rays", "fans")[i]
        beam_frame(s, n, 1.5 if n in (11, 19) else 2, f"The voice: {VOICE_BEAMS[kind]}, {NAMES[colors[0]]} and {NAMES[colors[1]]}", kind, colors, i)


def _build(s: Score) -> None:
    """Bars 25-32, green and white, the charge: a heartbeat racing; the sparkle trail; the title; THE MOTIF lifted;
    the riser; the car at full beam."""
    m = motion
    gw, wgr = ("green", "white"), ("white", "green")
    s.line("b0", "a heartbeat racing across a monitor, green sheets", P("ecg", 1, wgr, 220) + m.sheets((-300, 300), "green"), {11: 170},
           names=("ecg",))
    s.lit(26, "Build: rings of light rushing out at you, green and white", m.tunnel(GREEN, WHITE, 0), 4)
    s.lib(27, 0, "prog:animation_a:0", "Build: a trail of sparkles (the projector's own animation)", beats=8, recolor=(GREEN,),
          names=("sparkles",), role="b1")
    s.own_title(29, 0, "Build", "green", "white", role="b2")
    beam_frame(s, 29, 2, "Build: headlight beams crossing the room, green and white", "lights", gw)
    s.rise(30, "Riser: eight beams in pairs flashing faster and faster, green and white", flashes(GREEN, WHITE), 3.0, 0.3, 0.08, beat=1.0)
    s.line("b3", "THE MOTIF: the lock becomes a heart: a heart-shaped love lock, green rays",
           P("padlock", 2, wgr, 180) + m.rays_round(10, "green", 250, 335), {8: 170}, names=("padlock",))
    s.line("c0", "the car at full beam, the lamps flaring, white floor", P("car_front", 2, ("white", "white"), 190) + m.sheets((-300,), "green"),
           {11: 200}, names=("car_front",))


DROP_BEAMS = ("rays", "lights", "cross", "fans", "radial", "lights", "rays", "fans")   # beat 2 of each phrase's first bar
DROP1_BETWEEN = (    # beat 1 of each phrase's second bar: a beam list, or a look from the library
    ("four stars taking turns, red and white", lambda: motion.star_chase(RED, WHITE, 1)[:8]),
    ("a polygon tunnel twisting at you, red and white", "seq:octagon_gate"),
    ("two sheets crossing like headlights, red and gold", lambda: headlights(RED, GOLD, 1)),
    ("shapes growing extra sides, gold and red", "seq:polygon_morph"),
    ("a curtain of beams breathing, white and red", lambda: motion.curtain(WHITE, RED, 1)),
    ("a cross opening into a star as it turns, red and white", "seq:cross_to_star"),
    ("rings of light rushing at you, red and gold", lambda: motion.tunnel(RED, GOLD, 1)),
    ("the A-Knot radiating short rays, gold and red", "logo:knot_halo"),
)


PROGRAM_COLOURS = {"red": RED, "white": WHITE, "yellow": GOLD, "green": GREEN, "cyan": CYAN}


def between(s: Score, n: float, beat: float, head: str, what: str, how, colors: tuple, names: tuple = ()) -> None:
    """What runs between two pictures of a drop: a beam list (`how` makes the specs), or a library look by id."""
    if callable(how):
        s.lit(n, f"{head}: {what}", how(), 3, beat=beat)
    elif how.startswith("seq:") and all(c in PROGRAM_COLOURS for c in colors):      # tinted to the section's two colours
        s.lib(n, beat, how, f"{head}: {what}", recolor=tuple(PROGRAM_COLOURS[c] for c in colors), names=names)
    else:
        s.lib(n, beat, how, f"{head}: {what}", colors=colors, names=("knot",) if how.startswith("logo:") else names)


def _drop1(s: Score) -> None:
    """Bars 33-48, red, white and gold, the heart given: THE MOTIF round the knot drawing itself in; a picture or
    the title on every phrase (beat 0 of the odd bar), drawn beams on its beat 2, a beam list or a library look on
    beat 1 of the even bar: a change every two or three beats."""
    m = motion
    rw, wr, wg, gr = ("red", "white"), ("white", "red"), ("white", "yellow"), ("yellow", "red")
    s.hit(33, "DROP 1: THE MOTIF: the love lock, the A-Knot drawing itself in over it, sixteen beams, red and white",
          drawn_knot(0.6, 30, 0.3, dy=150) + P("padlock", 2, wr, 170, y=-30) + m.radial(16, rw, 335, 250), {6: 200},
          names=("padlock", "knot"), role="c1")
    for i, n in enumerate(range(33, 49, 2)):
        role = f"c{i + 1}"
        if role == "c2":
            s.title_word(role, ("the heart resting in the open hands, gold fans", P("heart_in_hands", 1, wr, 190) + m.corner_fans(1, ("yellow",), 0.3),
                                {11: 200}, ("heart_in_hands",)))
        elif role == "c3":
            s.line(role, "a heart beating big, twelve white beams", P("heart", 1, rw, 170) + m.radial(12, ("white",), 335, 260), {11: 200},
                   names=("heart",))
        elif role == "c4":
            s.line(role, "two people cheek to cheek, a little heart rising, gold sheets", P("embrace", 1, wr, 190) + m.sheets((-300, 300), "yellow"),
                   {11: 200}, names=("embrace",))
        elif role == "c5":
            s.title_word(role, ("a letter sealed with a heart, red rays", P("envelope", 4, wg, 180) + m.rays_round(8, "red", 270, 335), {11: 200},
                                ("envelope",)))
        elif role == "c6":
            s.line(role, "two hands thrown up, red rays", P("hands", 0, wg, 180) + m.rays_round(6, "red", 280, 335), {11: 200}, names=("hands",))
        elif role == "c7":
            s.line(role, "the crowd's hands up, gold fans", P("crowd", 1, wr, 190) + m.corner_fans(1, ("yellow",), 0.3), {11: 200}, names=("crowd",))
        elif role == "c8":
            s.line(role, "two rings, the stone glinting, red sheets", P("rings", 1, wg, 180) + m.sheets((-300, 300), "red"), {8: 200},
                   names=("rings",))
        kind = DROP_BEAMS[i]
        colors = (rw, gr)[i % 2]
        if i == 0:
            s.lit(n, "Drop 1 bass answer: white cross opens into red beams",
                  [spec(m.CROSS, color=WHITE, zoom=228), *m.scissor(RED, WHITE, 1)[:3]], 2, beat=DROP_ANSWER_BEAT)
        else:
            beam_frame(s, n, 2.0, f"Drop 1: {BEAM_NAMES[kind]}, {' and '.join(colors).replace('yellow', 'gold')}", kind, colors, i)
        what, how = DROP1_BETWEEN[i]
        between(s, n + 1, 1.0, "Drop 1", what, how, (gr, rw)[i % 2])


BEAM_NAMES = {"rays": "twelve rays spinning", "lights": "headlight beams crossing the room", "cross": "beams crossing",
              "fans": "fans from the corners", "radial": "sixteen beams spinning"}


def _arrival(s: Score) -> None:
    """Bars 49-56, cyan, white and red, headlights and tail-lights: the love lock; the knot in a pair; the arrival
    line's word over headlight beams; a record spun back; the crowd under a bolt; the car at full beam."""
    m = motion
    cw, wc, wr = ("cyan", "white"), ("white", "cyan"), ("white", "red")
    s.line("d0", "a heart resting in two open hands, red rays", P("heart_in_hands", 1, wc, 190) + m.rays_round(8, "red", 270, 335), {11: 200},
           names=("heart_in_hands",))
    beam_frame(s, 49, 2.5, "Drop 1: headlight beams crossing the room, cyan and red", "lights", ("cyan", "red"))
    s.lib(50, 1.5, "geo:rose_4", "Drop 1: a rose of four petals turning, cyan and white", colors=cw)
    s.lib(51, 0.5, "logo:knot_pair", "Drop 1, the arrival: two A-Knots scrolling past like a band, cyan and white", colors=cw,
          names=("knot",), role="d1")
    s.word_line("d2", "", lambda w, room: arrival_word(w, room),
                ("the car coming at you, headlights spreading, red sheet", P("car_front", 1, wc, 190) + m.sheets((-300,), "red"), {11: 200},
                 ("car_front",)))
    beam_frame(s, 52, 2.0, "Drop 1: twelve rays spinning, cyan", "rays", ("cyan",))
    s.line("d3", "a record spun back: the DJ's rewind, an arrow running round it backwards, cyan rays", P("record", 3, wr, 180) +
           m.rays_round(8, "cyan", 270, 335), {6: 170}, names=("record",))
    beam_frame(s, 53, 2.5, "Drop 1: fans from the corners, cyan and red", "fans", ("cyan", "red"))
    s.lib(54, 1.5, "seq:finger_beams", "Drop 1: a row of finger beams, a colour chase, cyan and white", recolor=(CYAN, WHITE))
    s.line("d4", "the crowd under a bolt of lightning, cyan fans", P("crowd", 2, wc, 190) + m.corner_fans(2, ("cyan",), 0.32), {11: 200},
           names=("crowd",))
    s.line("d5", "the car at full beam, the lamps flaring, red tail-light sheets", P("car_front", 2, wc, 190) + m.sheets((-300, 300), "red"),
           {11: 200}, names=("car_front",))
    s.lit(56, "Drop 1: the beams thinning out, cyan and white", m.take_away(CYAN, WHITE), 1.5, beat=2.5)


def arrival_word(word: str, room: int) -> tuple[tuple, dict, str]:
    """The arrival line's word in white over two headlight beams coming up from the floor."""
    half, bottom, _ = extent(word, y=40)
    beams = art.to_points([[[-330, -330], [-60, bottom - 40]], [[330, -330], [60, bottom - 40]]], C("cyan"), steps=2)
    return dressed(lettered(word, "white", fit(word, min(room, 158), beams), y=40), beams), {11: 200}, "in white over two cyan headlight beams"


def _haze(s: Score) -> None:
    """Bars 57-64, THE HAZE SECTION, green and white, a held breath: beams in the air and no picture; each sung
    phrase lands a new haze look, beam lists between."""
    m = motion
    gw, wg = ("green", "white"), ("white", "green")
    s.lib(57, 0, "haze:liquid_sky", "The haze: a sky of light rippling overhead, green", colors=("green", "white"), role="e0")
    s.lit(58, "The haze: ONE sheet of light turning and scanning, white", m.beam(WHITE, 0), 4)
    s.lib(59, 0, "haze:harp_sweep", "The haze: a harp of beams sweeping, green and white", colors=gw, role="e1")
    s.lit(60, "The haze: two sheets crossing slowly like headlights, green and white", m.twin(GREEN, WHITE, 1), 4)
    s.lib(61, 0, "haze:ladder_climb", "The haze: a ladder of sheets climbing, white and green", colors=wg, role="e2")
    s.lit(62, "The haze: a sheet rippling like water, green", m.liquid(GREEN, 1), 4)
    s.lib(63, 0, "reel:single_beam", "The haze: one beam from the corner to the middle of the wall, green", colors=gw, role="e3")
    s.lib(64, 0, "haze:tunnel", "The haze: a tunnel of light breathing, white and green", colors=wg)


def _bloom(s: Score) -> None:
    """Bars 65-72, gold and green, love in bloom: the projector's own flowers; THE MOTIF glowing; the knot in the
    corners; the title on a green heartbeat; cupid's arrow; the riser."""
    m = motion
    gg, ggw = ("yellow", "green"), ("white", "yellow")
    s.lib(65, 0, "prog:animation_a:42", "Breakdown: flowers opening (the projector's own animation)", beats=8, recolor=(GOLD,),
          names=("flowers",), role="e4")
    s.line("e5", "THE MOTIF: the love lock glowing, twelve green rays over a gold floor of light",
           P("padlock", 2, ggw, 190) + m.rays_round(12, "green", 240, 335) + m.sheets((-310,), "yellow"), {8: 170},
           names=("padlock",))
    beam_frame(s, 67, 2, "Breakdown: fans from the corners, gold and green", "fans", gg)
    s.lib(68, 1, "logo:wall_corners", "Breakdown: the A-Knot framed by beams in the wall's corners, gold and green", colors=gg, names=("knot",))
    s.title_word("e6", ("two jigsaw halves of a heart coming together, green rays", P("jigsaw_heart", 1, gg, 180) +
                        m.rays_round(8, "green", 270, 335), {11: 170}, ("jigsaw_heart",)))
    s.lit(70, "Breakdown: petals opening and closing, gold and green", busy(m.bloom(GOLD, GREEN, 1)), 4)
    s.line("e7", "cupid's arrow flying at a heart, green sheets", P("heart_arrow", 0, ggw, 180) + m.sheets((-300, 300), "green"), {11: 180},
           names=("heart_arrow",))
    s.rise(71, "Riser: eight beams in pairs flashing faster and faster, gold and white", flashes(GOLD, WHITE), 5.0, 0.3, 0.08, beat=3.0)


PEAK_BETWEEN = (
    ("an iris of beams spinning, every colour", lambda: busy(motion.rainbow(motion.iris, 0))[:8]),
    ("a lissajous knot of light swirling, red and cyan", "geo:lissajous_knot"),
    ("starbursts and rings in every colour", lambda: motion.burst(motion.RAINBOW, 0)[:8]),
    ("a firework: launch, burst, sparkle, fade, yellow and blue", "seq:firework"),
    ("a pinwheel spinning, every colour", lambda: busy(motion.rainbow(motion.pinwheel, 1), "twist")[:8]),
    ("rings of a target, green and violet", "geo:target"),
    ("stars taking turns, every colour", lambda: motion.rainbow(motion.star_chase, 0)[:8]),
    ("a starburst rushing at you, cyan and red", "seq:warp"),
)
PAIRS = (("red", "cyan"), ("yellow", "blue"), ("green", "purple"), ("cyan", "red"))


def _peak(s: Score) -> None:
    """Bars 73-88: THE RAINBOW. The heart flying free in thirty beams; a picture or the title on every phrase in
    every colour; drawn beams on beat 2 and a rainbow list or a library look on beat 1 of the even bar."""
    m = motion
    s.hit(73, "THE PEAK: THE MOTIF: the love lock in every colour, a burst of thirty beams: THE RAINBOW AT LAST",
          R("padlock", 2, 200) + m.radial(30, SIX, 335, 250), {6: 230}, names=("padlock",), role="f0")
    pictures = {
        "f2": ("two people holding each other, every colour, twelve beams", R("embrace", 0, 190) + m.radial(12, SIX, 335, 260), ("embrace",)),
        "f3": ("a parent and child, grown, a torch held high, every colour, fans", R("parent_and_child", 2, 190) + m.corner_fans(1, SIX[::2], 0.3),
               ("parent_and_child",)),
        "f6": ("two rings glinting, every colour, sheets", R("rings", 1, 180) + m.sheets((-300, 300), "red"), ("rings",)),
        "f7": ("the crowd's hands up, every colour, sixteen beams", R("crowd", 1, 190) + m.radial(16, SIX, 335, 270), ("crowd",)),
    }
    for i, n in enumerate(range(73, 89, 2)):
        role = f"f{i}"
        if role == "f1":
            s.title_word(role, ("a heart beating, every colour, ten beams", R("heart", 1, 170) + m.radial(10, SIX, 335, 260), {11: 215}, ("heart",)))
        elif role == "f4":
            s.lib(n, 0, "logo:knot_rainbow", f"{line_name(role)}: the A-Knot in every colour, turning", names=("knot",), role=role)
        elif role == "f5":
            s.title_word(role, ("hands joined in prayer, light going up, every colour", R("praying", 1, 180) + m.rays_round(8, "cyan", 270, 335),
                                {11: 215}, ("praying",)))
        elif role != "f0":
            label, points, names = pictures[role]
            s.line(role, label, points, {11: 215}, names=names)
        kind = DROP_BEAMS[(i + 3) % len(DROP_BEAMS)]
        colors = ("yellow", "cyan") if kind == "lights" else SIX
        if i == 0:
            s.lit(n, "Rainbow bass answer: a white sun opens into coloured rings",
                  [spec(m.SUN, "arcs", color=WHITE, zoom=236), *m.burst(m.RAINBOW, 2)[:3]], 2, beat=DROP_ANSWER_BEAT)
        else:
            beam_frame(s, n, 2.0, f"Rainbow: {BEAM_NAMES[kind]}, every colour", kind, colors, i)
        what, how = PEAK_BETWEEN[i]
        between(s, n + 1, 1.0, "Rainbow", what, how, PAIRS[i // 2 % len(PAIRS)])


def _peak2(s: Score) -> None:
    """Bars 89-96, still the rainbow: the arrival, in every colour."""
    m = motion
    s.line("g0", "the heart flying free of two open hands, every colour, twelve beams", R("heart_in_hands", 3, 190) +
           m.radial(12, SIX, 335, 260), {11: 225}, names=("heart_in_hands",))
    beam_frame(s, 89, 2.5, "Rainbow: sixteen beams spinning, every colour", "radial", SIX, 3)
    s.lit(90, "Rainbow: rings rushing at you, every colour", busy(motion.rainbow(motion.tunnel, 2))[:8], 4, beat=1.5)
    s.line("g1", "a house with a heart in its window, every colour, fans", R("house", 1, 180) + m.corner_fans(1, SIX[1::2], 0.3), {11: 225},
           names=("house",))
    s.line("g2", "the car at full beam, every colour, sixteen beams", R("car_front", 2, 190) + m.radial(16, SIX, 335, 270), {11: 225},
           names=("car_front",))
    beam_frame(s, 92, 2.0, "Rainbow: twelve rays spinning, every colour", "rays", SIX)
    s.line("g3", "a record spun back, the DJ's rewind, every colour", R("record", 3, 180) + m.rays_round(8, "yellow", 270, 335), {6: 200},
           names=("record",))
    beam_frame(s, 93, 2.5, "Rainbow: beams crossing, every colour", "cross", SIX)
    s.lib(94, 1.5, "seq:strobe_cuts", "Rainbow: sixteen shapes cut on the beat, every colour", beats=3)
    s.line("g4", "two hands thrown up, every colour, fans", R("hands", 1, 180) + m.corner_fans(1, SIX[::2], 0.3), {11: 225}, names=("hands",))
    s.line("g5", "the car coming at you, headlights spreading, every colour, sheets", R("car_front", 1, 190) + m.sheets((-300, 300), "cyan"),
           {11: 225}, names=("car_front",))
    beam_frame(s, 96, 2.0, "Rainbow: beams from the corners, every colour", "fans", SIX, 1)


def _outro(s: Score) -> None:
    """Bars 97-104, white and red, answering the intro: THE MOTIF at the end, the heart flown free above the open
    hands; the A-Knot drawing itself in beside a heart; the credits; dark as the song ends."""
    m = motion
    wr = ("white", "red")
    s.line("g6", "THE MOTIF at the end: the love lock sprung open, the heart free, red sheets", P("padlock", 3, wr, 190) +
           m.sheets((-300, 300), "red"), {8: 160}, names=("padlock",))
    s.pic(98, 2.0, "Outro: the A-Knot drawing itself in beside the heart flown free of two open hands, white and red",
          drawn_knot(0.9, 60, 0.8, dx=-140) + P("heart_in_hands", 3, wr, 120, x=180), {11: 160}, names=("knot", "heart_in_hands"))
    s.lit(99, "Outro: two sheets crossing like headlights, white and red", headlights(WHITE, RED, 0), 3, beat=1.0)
    artist = italic(CREDITS[0], "yellow", 110, 190, width=300)
    s.pic(100, 0, f"the credit: '{CREDITS[0]}' in {CREDIT_FONT}, gold, a rule of white light under it",
          artist + rules("white", -160, 240), CREDIT_MOTION, text=CREDITS[0], least=0.5)
    s.pic(101, 0, f"the credit again: '{CREDITS[0]}', gold, the rule now a red heartbeat",
          artist + trace("red", 240, -160), CREDIT_MOTION, text=CREDITS[0], least=0.5)
    word = CREDIT_TITLE
    title = lettered(word, "white", motion.cost(word, WORD_FONT) + 4, y=20)
    # the title (the dearest frame to send) lands on beat 2 so the artist's second card stays whole a bar and more
    # while it draws in, then holds to the end on a red heartbeat
    if s.pic(102, 2.0, f"the title: '{word}' in {WORD_FONT}, white on a red heartbeat line", title + trace("red", 300, -70),
             CREDIT_MOTION, text=word, least=0.5) is not None:
        s.cues[-1].box = box_of(title)
    s.dark(bar(104, 2.5), "end")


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
            c[11] = max(c[11], WORD_SWAY if coin or getattr(cue, "text", None) else WARP_FLOOR)
        cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    _intro(s)
    _voice(s)
    _build(s)
    _drop1(s)
    _arrival(s)
    _haze(s)
    _bloom(s)
    _peak(s)
    _peak2(s)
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
    rows_ = [f"  {'line':6} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        if not getattr(cue, "role", None):
            continue
        for (onset, k, _), name in zip(getattr(cue, "lands", []), [", ".join(getattr(cue, "names", ())) or "its word"]):
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {cue.role:6} {math.floor(b):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name}")
    return "\n".join(rows_)


def main(argv: list[str]) -> None:
    """python -m shows.tracks.unconditional [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/unconditional-icons.png"))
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
