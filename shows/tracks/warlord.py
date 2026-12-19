"""Warlord by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/warlord.mp3, which git ignores), and neither are its words (a pasted
lyrics page at music/warlord-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 134.999 BPM, bar 0 at 1.791 s, so bar n starts at 1.791 + 1.777791 n seconds. Checked, not trusted (songs
read at 135 have been hip-hop at 90): the kick is four to the floor, one every 0.444 s through every drop, and the
onset strength's self-similarity is 0.33-0.42 at one beat of 135 against 0.23-0.36 at one beat of 90 (a 90 song
would peak there). The analyser's bar 0 (0.013 s) is a sung pickup bar: the bass and the kick come in a bar later,
at 1.79, 44.46, 80.01 and 136.90 s, which are bars 0, 24, 44 and 76 here; the kick's two-bar pattern starts on the
even bars, so bar 0 is a downbeat of the phrase. The song stops dead at bar 108 (193.8 s), still at full tilt.

THE SONG, as whole bars (an MPH bass tune round a sampled two-line chant; the page is the chant written out, and
the vocal's own repeats pin where each line falls: in the drops the first line of the pair starts a quarter beat
into an even bar and the second line half a beat into the odd bar after it, both measured on the bare chant at
bars 20-23 and 74-75, where the drums drop out):

    bar  -1        THE PICKUP: the chant's second line alone before anything (page line 1)
    bars  0-7      INTRO: the beat and the bass straight in, no voice
    bars  8-15     THE BREAK: the bass out, pads, the chant far off (in brackets on the page: no slots)
    bars 16-19     BUILD 1: the pads climbing
    bars 20-23     THE CALL: drums out, the chant bare (lines 2-5); the last line is sung into the dark
    bars 24-39     DROP 1: the chant over the drop, a line a bar (lines 6-21)
    bars 40-43     THE GAP: the bass out, the short chant four times (lines 22-25)
    bars 44-59     DROP 2 (lines 26-41)
    bars 60-67     THE MIST: the bass out again, the chant far off (no slots): THE HAZE SECTION
    bars 68-71     BUILD 2: the sub back in under a climbing synth
    bars 72-75     THE CALL again (lines 42-45)
    bars 76-91     DROP 3 with the chant (lines 46-61): THE PEAK
    bars 92-99     DROP 3 rolls on without a voice: the party
    bars 100-107   the drop's last eight bars: THE CREDITS; dark as the song stops

THE STORY. The chant is a crew that swears it is no warlord and takes no shots, rolling up to the cemetery at
night and breaking it open. So the show is a party crew marching on the cemetery in peace and waking the dead, who
get up and dance. The lead is THE HEADSTONE (a new picture, `headstone`), which is also THE MOTIF: whole, then
cracked, then burst open with a bony hand coming out, then whole again at the end. The crew's side is told in
peace signs, a helmet struck out, a crosshair struck out and a shield; the cemetery's side in iron gates flung open,
hands out of the soil, spirits, skulls, bats and a dancing skeleton.

  * The pickup (-1), green: the cemetery's iron gates, shut.
  * The intro (0-7), green and white: the crew marching in with a drum as the beat comes in; nested spearheads; THE
    MOTIF first, whole and small in long green rays; the A-Knot in a viewfinder; a stampede; beams between.
  * The break (8-15), blue, white and violet, moonlight: THE MOTIF under the moon; a spider's web; a candle; the
    projector's own BATS for two bars; a spirit drifting up; beams breathing.
  * Build 1 (16-19), gold and red, torches: torches lit and blazing; a star of eight; ladders of light climbing.
  * The call (20-23), gold and red: the title word on a headstone; the gates; a riser on the third line; the fourth
    is sung into the dark.
  * Drop 1 (24-39), green and white with gold: THE MOTIF cracked round the A-Knot drawing itself in, twenty beams;
    then a line a bar, in pairs: the first line of a pair is beams on the line or a picture of the crew, the second a
    picture of the cemetery waking: footsteps marching in; the gates flung open; a peace sign glowing; fingertips
    out of the soil; a HAZE SWEEP (this drop drew one); a spirit rising; the title word on a violet headstone; the
    skull's jaw dropping; bats flying out; the knot in a halo; the cemetery's own word on a green headstone; a
    crosshair struck out.
  * The gap (40-43), violet and white: fingertips out of the soil; the cemetery's word on a bone-white headstone; a
    riser on the third line; the fourth is sung into the dark.
  * Drop 2 (44-59), red and green, hotter: THE MOTIF tripled, three stones cracked, twenty-four beams; the hand up and
    waving; the gates off their hinges; a crown struck out; the skeleton dancing; a HAZE SWEEP; a spirit, arms up;
    the title word with red sparks; a sound system among the stones; bats beating their wings; the knot in a target
    nobody shoots at; the cemetery's word on a red headstone; a shield a bullet glances off.
  * The mist (60-67) is THE HAZE SECTION, cyan and blue: beams in the air and no picture (a harp, scissoring planes,
    three planes, searchlights, a sheet of light), fans and beams between.
  * Build 2 (68-71), gold and white: the projector's own GALLOPING HORSE for two bars (the crew rides in); a torus;
    ladders climbing.
  * The call again (72-75): the title word on a gold headstone between pillars of light; the gates flung open; a
    riser; dark.
  * Drop 3 (76-91) is THE RAINBOW: THE MOTIF burst open, a hand out of it, in every colour in thirty beams; the dead
    and the crew in every colour: the skeleton dancing, the hand waving, the title word in rays of every colour, the
    gates burst open, a square dancing, a spirit, the knot, the skull, fingertips out of the soil, the cemetery's
    word in sparks and rays of every colour, the crowd with its hands up, a dancer jumping.
  * The party (92-99): beams in every colour; the projector's own WINGED LION for two bars; then the end of the
    story: THE MOTIF whole again beside the A-Knot drawing itself in, gold (the dead back to bed).
  * The outro (100-107), green and white, answers the intro: the credit MPH, then the title WARLORD, each behind
    cemetery railings; dark as the song stops.
  * THE MOTIF, THE HEADSTONE: whole and small in green rays (bar 4); under the moon in blue (9); cracked round the
    knot drawing itself in, twenty green and white beams (24); three stones cracked, twenty-four red and green beams
    (44); burst open in every colour in thirty rainbow beams (76); whole again beside the knot, gold (98).
  * The two sung words that go on the wall (the title, and the place the crew is headed) never look the same twice
    (`engraved`): a headstone round them in a new colour each time, with rays, sparks, pillars or cracks round it.

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/, and MPH's Run, Let It Loose, On My Own, Pensacola,
Skin To Skin, Smoke, On Sum, Unconditional and Vanish): the palette is THE CEMETERY AT NIGHT (ghoul green and bone
white, moonlight blue, torch gold and red, a violet gap, a red and green second drop, a cyan mist); the words are
plain FUTURAL capitals CARVED ON A HEADSTONE (`engraved`: an arched stone outline round the word and a ground line
under it, never across it), the credits in TIMES ROMAN behind CEMETERY RAILINGS (a row of spear tips under the
name); the signature effect family is THE MARCH ON THE CEMETERY: things marching and rising (curtains of bars like
railings, ladders, fans swinging like lanterns, irises, bursts, spearheads), geometry the recent songs did not use
(nested triangles, a star of eight, a torus, a trefoil, nested squares), seq looks they did not use (a stampede,
the night hunt, a square dance, a pulse grid, a flock), haze looks the last two songs did not use (a harp, scissoring
planes, three planes, searchlights, a harp sweep), and the projector's own bats, horse and winged lion.

COLOUR, a plan per section: green and white (pickup, intro); blue, white and violet (the break); gold and red (build
1, the call); green, white and gold (drop 1); violet and white (the gap); red, green and white (drop 2); cyan and
blue (the mist); gold and white (build 2, the call again); THE WHOLE RAINBOW only from bar 76 (PEAK) to the end of
the party; gold (the end of the story); green and white (the credits).

CREDITS: MPH (bar 100), then the title WARLORD (bar 103), each about three seconds, in Times Roman behind railings;
beams between and after; dark at bar 107, beat 2.

Where the words go was measured on the song: the bare chant at bars 20-23 and 74-75 (drums out) gives the first line
a quarter beat into its bar and the second half a beat in, good to about an eighth of a beat; in the drops the same
sample is laid on the same grid (the voice band's repeats line up bar for bar), so those are good to about a
quarter beat. The gap's short lines start on the beat. `.venv/bin/python -m shows.tracks.warlord --slots --no-words`
prints where each line lands without its words.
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
    from shows.tracks import warlord as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Warlord"
ARTIST = "MPH"
CREDITS = ("MPH",)
CREDIT_TITLE = "WARLORD"
AUDIO = "music/warlord.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "warlord-lyrics.txt"
DURATION = 193.778

BPM = 134.999
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.791                     # bar 0: the bass and kick come in (the analyser's 0.013 is the sung pickup bar)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "PICKUP: the gates"), (0, "INTRO: the march"), (8, "THE BREAK: moonlight"), (16, "BUILD 1: torches"),
    (20, "THE CALL"), (24, "DROP 1: the march in"), (40, "THE GAP"), (44, "DROP 2: the dead wake"),
    (60, "THE MIST: beams in the haze"), (68, "BUILD 2: riding in"), (72, "THE CALL again"),
    (76, "THE PEAK: RAINBOW"), (92, "THE PARTY"), (100, "outro: credits")]
DROPS = (24, 44, 76)                           # the hits, each out of the dark after a riser
PEAK = 76                                      # the rainbow waits for this bar
MOTIF = (4, 9, 24, 44, 76, 98)                 # where THE HEADSTONE comes back
HAZE_BARS = (60, 68)                           # the haze section: beams in the air, no picture
BUILTINS = ((12, 14), (68, 70), (94, 96))      # the projector's own animations (bars): not judged by video
BLACKOUT = 0.72
SHORT_BLACKOUT = 0.25
WORD_FONT = "Futural"                          # the sung words: plain capitals, carved on a headstone
CREDIT_FONT = "Times Roman"                    # the credits and the title, behind railings
TITLE_WORDS = ("WARLORD",)                     # the title's own word (the only word up without the lyrics page)
OWN_WORDS = TITLE_WORDS + (CREDIT_TITLE,)      # plus CREDITS
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((-1, 8, 200), (8, 16, 150), (16, 24, 180), (24, 60, 225), (68, 100, 235))   # where still pictures turn
                                              # like a coin, how fast (all but the haze mist and the credits)
HAZE_SWEEPS = {n: random.Random(f"warlord:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop: 24 and 44 drew one
WARP_FLOOR = 160                               # the least sway a frame has anywhere else
WORD_SWAY = 200                                # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 215}                      # the credits sway (no pulse)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc",
           "1223b8c3", "83a1a1c1"}

# Where the voice is, measured on the song: (bar, beat, beats sung) from the part's first bar.
PICKUP = [(0, 1.0, 3.0)]                                                   # from bar -1
CALL = [(0, 0.25, 3.5), (1, 0.5, 3.5), (2, 0.25, 3.5), (3, 0.5, 3.5)]      # from 20 / 72
CHANT = [(k, 0.25 if k % 2 == 0 else 0.5, 3.5) for k in range(16)]         # from 24 / 44 / 76
GAP = [(k, 0.0, 4.0) for k in range(4)]                                    # from 40
PARTS = (("p", -1, PICKUP), ("c", 20, CALL), ("d", 24, CHANT), ("g", 40, GAP), ("e", 44, CHANT), ("q", 72, CALL),
         ("z", 76, CHANT))


def _onsets() -> dict:
    out, line = {}, 0
    for part, base, rows in PARTS:
        out[part] = [(base + n, beat, beats, line + k) for k, (n, beat, beats) in enumerate(rows)]
        line += len(rows)
    return out


ONSETS = _onsets()
PAGE_LINES = 61                                # the page's lines with words (the bracketed far-off chant has none)
DROPPED = {"c3": 24, "g3": 44, "q3": 76}       # lines sung into the dark before a hit: the dark is theirs
RISEN = ("c2", "g2", "q2")                     # lines whose beams are the riser, starting on the line
HIT_LINES = {"d0": 24, "e0": 44, "z0": 76}     # the drop's first line, a quarter beat after the hit: the hit is its picture
FIRST, SECOND = 2, -1                          # the word of each line of the pair that goes up: the title, the place


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the march in' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the voice: where words go ----------------------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line in time order."""
    return sorted((Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{part}{k}")
                   for part, rows in ONSETS.items() for k, (n, beat, beats, _) in enumerate(rows)), key=lambda s: s.bar)


LINES = tuple(s.role for s in _slots())
PAGE = {f"{part}{k}": row[3] for part, rows in ONSETS.items() for k, row in enumerate(rows)}


def lyrics_source() -> str:
    """The pasted lyrics page at music/warlord-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The line slots with their words, and notes about anything that had no slot. The page has no section
    headers; its lines with words are dealt by their place on the page (PAGE); lines wholly in brackets (the chant
    far off, under the breaks) have no words and no slot.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, _ = parse_lyrics(lyrics_source() if lyrics is None else lyrics, tags={})
    lines = [line.text for _, part in sections for line in part if line.text]
    for s in out:
        k = PAGE[s.role]
        if k < len(lines):
            s.text, s.yours = lines[k], True
    used = set(PAGE.values())
    notes = [f"line {k + 1} of the page: no slot" for k in range(len(lines)) if k not in used]
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each line is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'line':6} {'bar:beat':>9}  {'time':>6}  {'sung for':>8}  {'page':>4}  {'whose':5}  " + ("words" if words else "letters")]
    for s in sorted(table, key=lambda s: s.bar):
        n, beat = math.floor(s.bar), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:6} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.beats:4.1f} bt   {PAGE[s.role] + 1:4d}  "
                    f"{'yours' if s.yours else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if not w or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def words_of(text: str | None) -> list[str]:
    """The sung words of a line: an echo in brackets after it is left out."""
    return [w for w in re.split(r"[\s\-\u2014]+", re.sub(r"\(.*?\)", " ", text or "")) if re.sub(r"[^A-Za-z0-9]", "", w)]


def key_word(text: str | None, n: int = 0) -> str | None:
    """Word n of a line (the first by default), clean, or None. A word with an apostrophe is passed over (it
    would read wrong without it)."""
    words = words_of(text)
    if not words or not -len(words) <= n < len(words) or "'" in words[n] or "\u2019" in words[n]:
        return None
    return clean(words[n])


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc = icons.arc


def _r(stroke) -> list:
    return [[round(x), round(y)] for x, y in stroke]


def _turned(stroke, cx: float, cy: float, deg: float, dx: float = 0, dy: float = 0) -> list:
    """A stroke turned `deg` degrees about (cx, cy), then moved."""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return _r([[cx + (x - cx) * c - (y - cy) * s + dx, cy + (x - cx) * s + (y - cy) * c + dy] for x, y in stroke])


def _stone(w: float = 48, top: float = 30, foot: float = -64) -> list:
    """A headstone's outline: straight sides, a round top."""
    return _r([[-w, foot]] + _arc(0, top, w, w, 180, 0, 6) + [[w, foot]])


def headstone(k: int = 0) -> list:
    """A headstone on its mound: 0 whole, two lines carved on it; 1 cracked from the top; 2 burst in two halves
    leaning apart, a bony hand reaching up out of the grave between them."""
    k %= 3
    mound = (1, [[-94, -76], [-56, -64], [0, -60], [56, -64], [94, -76]])
    if k < 2:
        out = [(0, _stone()), mound, (1, [[-26, 8], [26, 8]]), (1, [[-20, -14], [20, -14]])]
        if k == 1:
            out[2] = (1, [[4, 78], [-8, 56], [8, 36], [-6, 14], [6, -8], [-4, -30]])
        return out
    stone = _stone()
    left = _turned([p for p in stone if p[0] <= 0] + [[0, -64]], -48, -64, 16, dx=-14)
    right = _turned([[0, -64]] + [p for p in stone if p[0] >= 0], 48, -64, -16, dx=14)
    hand = [(1, [[-6, -60], [-6, 4]]), (1, [[6, -60], [6, 4]]),
            (1, [[-30, 50], [-14, 8], [-4, 70], [0, 8], [8, 74], [10, 8], [22, 62], [16, 4], [34, 30]])]
    return [(0, left), (0, right), mound] + hand


def iron_gate(k: int = 0) -> list:
    """A cemetery's iron gates between two posts, spear tips along the top: 0 shut; 1 flung open inwards (the leaves
    narrow, seen edge on); 2 burst off their hinges, the leaves flying apart, light coming through."""
    k %= 3

    def leaf(side: int, squeeze: float, lean: float, lift: float) -> list:
        xs = [side * x for x in (70, 46, 22)]
        bars, tips = [], []
        for i, x in enumerate(xs):
            x2 = side * 72 + (x - side * 72) * squeeze
            bars += [[x2, -80 + lift], [x2, 44 + lift + lean * i]] if i % 2 == 0 else [[x2, 44 + lift + lean * i], [x2, -80 + lift]]
            tips += [[x2 - 6, 44 + lift + lean * i], [x2, 58 + lift + lean * i], [x2 + 6, 44 + lift + lean * i]]
        return [(0, _r(bars)), (1, _r(tips))]
    posts = [(0, [[-86, -90], [-86, 70]]), (0, [[86, -90], [86, 70]])]
    if k == 0:
        return posts + leaf(-1, 1.0, 0, 0) + leaf(1, 1.0, 0, 0) + [(1, _r(_arc(0, 64, 86, 30, 180, 0, 4)))]
    if k == 1:
        return posts + leaf(-1, 0.35, 6, 0) + leaf(1, 0.35, 6, 0) + [(1, [[-30, -70], [-10, 30]]), (1, [[30, -70], [10, 30]])]
    fly = lambda side: [(r, _turned(s, side * 50, 0, side * -22, dx=side * 4, dy=6)) for r, s in leaf(side, 0.7, 0, 0)]
    return fly(-1) + fly(1) + [(1, [[0, -20], [0, 90]]), (1, [[-16, -40], [-40, -90]]), (1, [[16, -40], [40, -90]])]


def peace_sign(k: int = 0) -> list:
    """The peace sign: 0 the ring and its three spokes; 1 glowing, eight short rays round it."""
    k %= 2
    out = [(0, _r(_arc(0, 0, 78, 78, 90, 450, 12))), (0, [[0, 78], [0, -78]]), (1, [[-55, -55], [0, 0], [55, -55]])]
    if k:
        out += [(1, _r([[90 * math.cos(math.radians(22.5 + 45 * i)), 90 * math.sin(math.radians(22.5 + 45 * i))],
                        [100 * math.cos(math.radians(22.5 + 45 * i)), 100 * math.sin(math.radians(22.5 + 45 * i))]])) for i in range(8)]
    return out


def crosshair(k: int = 0) -> list:
    """A sight's crosshair: 0 the ring, four ticks and the centre; 1 struck through (no shots)."""
    k %= 2
    out = [(0, _r(_arc(0, 0, 66, 66, 0, 360, 12)))] + [(0, _r([[40 * math.cos(a), 40 * math.sin(a)], [92 * math.cos(a), 92 * math.sin(a)]]))
                                                       for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2)]
    out += [(1, [[-8, 0], [8, 0]]), (1, [[0, -8], [0, 8]])]
    return out + [(1, [[-84, 84], [84, -84]])] if k else out


def grave_hand(k: int = 0) -> list:
    """A bony hand out of the soil: 0 the fingertips breaking through, the ground cracking; 1 the whole hand up to
    the wrist, fingers spread, waving, clods of earth flying."""
    k %= 2
    ground = (1, [[-96, -64], [-60, -58], [-30, -66], [0, -60], [30, -66], [60, -58], [96, -64]])
    if k == 0:
        tips = [(0, [[x, -62], [x + 2, -40], [x + 8, -28]]) for x in (-30, -12, 6, 24)]
        cracks = [(1, [[-60, -70], [-48, -82], [-56, -94]]), (1, [[50, -70], [62, -84], [54, -96]])]
        return [ground] + tips + cracks
    arm = [(0, [[-8, -60], [-8, -4]]), (0, [[8, -60], [8, -4]])]
    fingers = (0, [[-34, 20], [-16, -2], [-26, 58], [-6, 0], [-4, 78], [4, 0], [16, 74], [14, -2], [32, 50], [18, -6], [-16, -4]])
    clods = [(1, [[-52, -30], [-46, -20]]), (1, [[50, -24], [58, -16]]), (1, [[-40, 6], [-36, 14]])]
    return [ground] + arm + [fingers] + clods


PICTURES = {
    "headstone": icons.Icon(headstone, 3, {8: 150},
                            "a headstone on its mound: whole; cracked from the top; burst in two with a bony hand reaching out"),
    "iron_gate": icons.Icon(iron_gate, 3, {11: 120},
                            "a cemetery's iron gates with spear tips: shut; flung open; burst off their hinges, light through"),
    "peace_sign": icons.Icon(peace_sign, 2, {6: 140},
                             "the peace sign, then glowing with eight short rays; it turns slowly"),
    "crosshair": icons.Icon(crosshair, 2, {11: 90},
                            "a sight's crosshair, then struck through (no shots); a warp"),
    "grave_hand": icons.Icon(grave_hand, 2, {11: 150},
                             "fingertips breaking out of the soil, then the whole bony hand up and waving, clods flying"),
}
icons.add(PICTURES, {"headstone": (2, {"night", "spooky", "rest", "story"}), "iron_gate": (2, {"night", "door", "spooky", "entry"}),
                     "peace_sign": (2, {"peace", "party", "love", "sign"}), "crosshair": (2, {"aim", "target", "sign"}),
                     "grave_hand": (3, {"spooky", "rise", "hand", "party"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def P(name: str, k: int = 0, colors: tuple = ("white", "green"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


# --- the lettering and what goes round it ----------------------------------------------------------------------

SCHEME = {"purple": "violet", "yellow": "gold"}     # a frame colour's name as a lettering scheme (motion.SCHEMES)


def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


def pts(strokes: list, color: str) -> list[list[int]]:
    return art.to_points([_r(s) for s in strokes], C(color), steps=2)


def stone_round(color: str, w: float = 290, top: float = 70, rise: float = 120, foot: float = -120, ground: str | None = None) -> list[list[int]]:
    """A headstone's outline round a word (sides at ±w, an arch rising `rise` over `top`), and a ground line under
    it: the word sits inside, nothing crosses it."""
    out = pts([[[-w, foot]] + _arc(0, top, w, rise, 180, 0, 8) + [[w, foot]]], color)
    if ground:
        out += pts([[[-320, foot - 14], [-w - 20, foot - 6], [0, foot - 2], [w + 20, foot - 6], [320, foot - 14]]], ground)
    return out


def railing(color: str, y: float = -150, half: float = 260, n: int = 8) -> list[list[int]]:
    """A row of cemetery railings' spear tips under a name: one stroke, a rail with tips along it."""
    stroke = []
    for i in range(n + 1):
        x = -half + 2 * half * i / n
        stroke += [[x - 12, y], [x, y + 22], [x + 12, y]]
    return pts([stroke], color)


def sparkles_round(count: int, color: str, rx: float = 310, ry: float = 240, turn: float = 20, r: float = 14) -> list[list[int]]:
    """Little four-pointed sparks on an ellipse round the middle, far enough out that a word inside is never crossed."""
    out = []
    for i in range(count):
        a = math.radians(turn + 360 * i / count)
        x, y = rx * math.cos(a), ry * math.sin(a)
        out += pts([[[x - r, y], [x, y + r], [x + r, y], [x, y - r], [x - r, y]]], color)
    return out


def plain(text: str, color: str, budget: int, height: float = 120, y: float = -20, width: float = 230) -> list[list[int]]:
    """A word in plain Futural capitals, one colour, at most 230 either side of the middle (inside the stone)."""
    return motion.lettering(text, WORD_FONT, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def fit(text: str, room: int, extra: list, most: int = 110) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under its reading floor)."""
    return max(motion.floor_cost(text, WORD_FONT) + 6, min(motion.cost(text, WORD_FONT) + 4, most, room - len(extra)))


def engraved(word: str, k: int, room: int) -> tuple[list[list[int]], dict, str]:
    """A sung word carved on a headstone, a different way each time it comes back (k: its turn so far, over both
    words): (points, motion, how). The word in one colour, the stone round it, things round the stone, never across."""
    m = motion
    room = min(room, 158)
    looks = [  # (word colour, stone colour, ground colour, what goes round it, how)
        ("yellow", "red", "yellow", [], "in gold on a red headstone, a gold ground line"),
        ("white", "purple", "purple", [], "in white on a violet headstone"),
        ("white", "green", "white", m.rays_round(8, "green", 305, 335), "in white on a green headstone, green rays round it"),
        ("green", "white", None, [], "in green on a bone-white headstone"),
        ("red", "white", "green", sparkles_round(4, "red", 310, 250, 45), "in red on a white headstone, red sparks round it"),
        ("white", "red", None, m.rays_round(8, "green", 305, 335), "in white on a red headstone, green rays round it"),
        ("white", "yellow", None, m.posts((-330, 330), "white"), "in white on a gold headstone between two pillars of light"),
        ("white", "red", "yellow", m.radial(12, SIX, 335, 295), "in white on a red headstone in twelve rays of every colour"),
        ("white", "green", "purple", sparkles_round(6, "cyan", 310, 250, 30) + m.rays_round(6, "yellow", 300, 335),
         "in white on a green headstone, sparks and rays of every colour round it"),
    ]
    color, stone, ground, extra, how = looks[k % len(looks)]
    extra = stone_round(stone, ground=ground) + extra
    budget = fit(word, room, extra)
    motion_ = {11: 200} if k % 2 == 0 else {11: 215}
    return plain(word, color, budget) + extra, motion_, how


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
        self.carved = 0                              # words carved so far (`engraved` picks the next look)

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

    def beams_on(self, role: str, what: str, specs: list[tuple], beats: float = 2.0) -> show.Cue | None:
        """Beams starting on the line sung at `role` (the line's moment is a change of beams, not a picture)."""
        return self.lit(*self.on(role)[:1], f"{line_name(role)}: beams on the line: {what}", specs, beats,
                        beat=self.on(role)[1], role=role)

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

    def hit(self, n: int, label: str, points, motion_, dark_from: float | None = None, **tags) -> show.Cue:
        """The look on a downbeat that the music drops into: a blackout cue and then the frame where there is time
        for both (from `dark_from` seconds if given, else BLACKOUT before the frame starts to arrive), else one frame
        that is dark first (a dark lead before a single shape is fine on the projector)."""
        at = bar(n)
        cue = show.encode(show.frame(at, label, points, motion_))
        last = self.last(at)
        start = at - cue.seconds - BLACKOUT if dark_from is None else min(dark_from, at - cue.seconds - BLACKOUT)
        if last is None or start - 0.07 - last.at >= SEND_GAP + 0.3:
            self.dark(start, f"blackout before bar {n}")
            self._add(cue, text=None)
        else:
            room = self.room(at) - SLACK
            points = motion.hard_fit(points, min(len(points), room - round(SHORT_BLACKOUT * WIRE)))
            cue = self.slam(n, label, points, motion_, dark=min(BLACKOUT, (room - len(points)) / WIRE))
        for k, v in {"lands": [(at, len(cue.points) - 1, "whole")], "names": (), **tags}.items():
            setattr(cue, k, v)
        return cue

    def word_line(self, role: str, what: str, fallback, beats: float = 0.0) -> show.Cue | None:
        """The line's word carved on a headstone (`engraved`, its next look), whole on the line's onset: the title on
        the first line of the pair (the title is ours, so it goes up with or without the page), the place on the
        second. With no word (no page, a blocked word, too little room to read) the `fallback` picture:
        (label, points, motion, names)."""
        first = int(role[1:]) % 2 == 0 if role[0] in "cdezq" else False
        said = self.key(role, FIRST if first else (3 if role[0] == "g" else SECOND))
        if first and not said and not self.said(role):
            said = CREDIT_TITLE                      # no page: the title still goes up on the title's line
        at = bar(*self.on(role, beats))
        room = self.room(at) - SLACK
        if not said or room < motion.floor_cost(said, WORD_FONT) + 40:
            label, points, motion_, names = fallback
            return self.line(role, label, points, motion_, names=names, beats=beats)
        points, motion_, how = engraved(said, self.carved, room)
        self.carved += 1
        return self.line(role, f"its word {how}", points, motion_, text=said, beats=beats)

    def credit(self, n: float, beat: float, text: str, color: str, under: str, budget: int = 120) -> show.Cue | None:
        """A name (or the title) in Times Roman, one colour, cemetery railings under it."""
        face = CREDIT_FONT if motion.readable(text, CREDIT_FONT, budget) else "Futural"
        what = f"the credit: '{text}' in {face}, {color}, {under} railings under it"
        points = motion.lettering(text, face, SCHEME.get(color, color), 150 if len(text) < 5 else 120, y=10, budget=budget,
                                  width=300) + railing(under)
        return self.pic(n, beat, what, points, CREDIT_MOTION, text=text, least=0.5)


def line_name(role: str) -> str:
    """'Drop 1, line 16' for a role: the part of the song and the line's number on the page."""
    part = {"p": "Pickup", "c": "The call", "d": "Drop 1", "g": "The gap", "e": "Drop 2", "q": "The call again",
            "z": "The peak"}[role[0]]
    return f"{part}, line {PAGE[role] + 1}"


def rainbow_knot(budget: int = 70, size: int = 420, y: int = 30) -> list[list[int]]:
    """The A-Knot, upright, each of its strokes in the next colour of the rainbow (only from the PEAK)."""
    out, stroke = [], -1
    for x, y_, c, *rest in brand.knot("white", size=size, y=y, budget=budget):
        if c and (not out or not out[-1][2]):
            stroke += 1
        out.append([x, y_, C(SIX[stroke % 6]) if c else 0, *rest])
    return out


def drawn_knot(fraction: float, budget: int, scale: float = 1.0, dx: float = 0, dy: float = 0, color: str = "white"):
    """The A-Knot drawing itself in (the first `fraction` of its line)."""
    return art.shift(art.fit_point_budget(brand.knot_partial(fraction, color), budget), dx=dx, dy=dy, scale=scale)


def struck(color: str, r: float = 150) -> list[list[int]]:
    """A ring and a slash over a picture: not this."""
    return pts([_arc(0, 0, r, r, 135, 495, 10), [[-r * 0.7, r * 0.7], [r * 0.7, -r * 0.7]]], color)


# --- beams: the march --------------------------------------------------------------------------------------------

def bars_march(a: int, b: int, k: int = 0) -> list[tuple]:
    """A curtain of bars like railings, scanning across on the eighths: the march going past."""
    return busy(motion.curtain(a, b, k), "scan")[:8]


def lanterns(a: int, b: int, k: int = 0) -> list[tuple]:
    """Fans swinging like lanterns carried in the dark."""
    return busy(motion.fan_scan(a, b, k), "twist")[:8]


def climb(a: int, b: int, k: int = 0) -> list[tuple]:
    """Ladders of light climbing."""
    return busy(motion.ladder(a, b, k))[:8]


def open_up(a: int, b: int, k: int = 0) -> list[tuple]:
    """An iris opening and closing: the ground opening."""
    return busy(motion.iris(a, b, k), "pump")[:8]


def bloom_up(a: int, b: int, k: int = 0) -> list[tuple]:
    """Beams blooming out of the middle."""
    return busy(motion.bloom(a, b, k), "twist")[:8]


def twins(a: int, b: int, k: int = 0) -> list[tuple]:
    """Two beams crossing and parting."""
    return busy(motion.twin(a, b, k), "scan")[:8]


def orbiting(a: int, b: int, k: int = 0) -> list[tuple]:
    """Beams orbiting the middle."""
    return busy(motion.orbit(a, b, k), "pump")[:8]


def star_flash(a: int, b: int, k: int = 0) -> list[tuple]:
    """A star strobing on the eighths."""
    return motion.star_strobe(a, b, k)[:8]


def flashes(a: int, b: int):
    """The riser's look: twelve beams flashing, a notch round each time."""
    return lambda i: spec(motion.STAR12, color=(a, b)[i % 2], rotate=(64 - 7 * i) % 65, zoom=225)


# --- the song ---------------------------------------------------------------------------------------------------

def _pickup_and_intro(s: Score) -> None:
    """Bar -1 and bars 0-7, green and white: the gates; the crew marching in with a drum; spearheads; THE MOTIF
    first, whole, small, in green rays; the knot in a viewfinder; a stampede; beams between."""
    m = motion
    gw, wg = ("green", "white"), ("white", "green")
    s.line("p0", "the cemetery's iron gates, shut, in the dark", P("iron_gate", 0, gw, 170), {11: 120}, names=("iron_gate",))
    s.pic(0, 0.0, "Intro: the beat comes in: a drummer marching in, sticks up, green rays round", P("marcher", 0, wg, 200)
          + m.rays_round(10, "green", 280, 335), {11: 140}, names=("marcher",))
    s.lit(0, "Intro: a curtain of bars marching past, green and white", bars_march(GREEN, WHITE, 0), 1.5, beat=2.5)
    s.lit(1, "Intro: fans swinging like lanterns, white and green", lanterns(WHITE, GREEN, 0), 1.5)
    s.lit(1, "Intro: two beams crossing and parting, green and white", twins(GREEN, WHITE, 0), 2.5, beat=1.5)
    s.lib(2, 0.0, "geo:nested_triangles", "Intro: nested spearheads turning, green and white", colors=gw, beats=4)
    s.lit(2, "Intro: an iris opening, white and green", open_up(WHITE, GREEN, 0), 1.5, beat=2.5)
    s.lit(3, "Intro: a curtain of bars marching past, white and green", bars_march(WHITE, GREEN, 1), 1.5)
    s.lit(3, "Intro: a star strobing, green and white", star_flash(GREEN, WHITE, 0), 2.5, beat=1.5)
    s.pic(4, 0.0, "THE MOTIF is first drawn: the headstone, whole and small, in long green rays",
          P("headstone", 0, wg, 150) + m.rays_round(12, "green", 230, 335), {11: 120}, names=("headstone",))
    s.lit(4, "Intro: beams blooming out of the middle, green and white", bloom_up(GREEN, WHITE, 0), 1.5, beat=2.5)
    s.lit(5, "Intro: fans swinging like lanterns, green and white", lanterns(GREEN, WHITE, 1), 1.5)
    s.lit(5, "Intro: beams orbiting, white and green", orbiting(WHITE, GREEN, 1), 2.5, beat=1.5)
    s.lib(6, 0.0, "logo:knot_viewfinder", "Intro: the A-Knot in a viewfinder, white and green", colors=wg, names=("knot",), least=0.5)
    s.lit(6, "Intro: ladders of light climbing, green and white", climb(GREEN, WHITE, 2), 1.5, beat=2.5)
    s.lib(7, 0.0, "seq:stampede", "Intro: a stampede thundering past (the crew coming)", beats=4, recolor=(GREEN, WHITE))


def _break(s: Score) -> None:
    """Bars 8-15, blue, white and violet, moonlight: THE MOTIF under the moon; a spider's web; a candle; the
    projector's own bats; a spirit drifting up; beams breathing."""
    m = motion
    bw, wb, vb = ("blue", "white"), ("white", "blue"), ("purple", "blue")
    s.lit(8, "The break: beams orbiting slowly, blue and white", orbiting(BLUE, WHITE, 0), 4)
    s.pic(9, 0.0, "THE MOTIF under the moon: the headstone in blue, a crescent moon and stars over it",
          P("headstone", 0, wb, 150, y=-40) + P("moon", 0, ("white", "blue"), 70, x=190, y=190) + m.sheets((-300,), "blue"),
          {11: 120}, names=("headstone", "moon"))
    s.lit(9, "The break: a curtain of bars drifting, blue and violet", bars_march(BLUE, VIOLET, 2), 4, beat=2.5)
    s.pic(10, 2.0, "The break: a spider's web, a spider dropping on its thread", P("spider_web", 1, wb, 200) + m.rays_round(8, "purple", 280, 335),
          {11: 90}, names=("spider_web",))
    s.lib(11, 1.0, "geo:trefoil", "The break: a trefoil warping, violet and blue", colors=vb, beats=4)
    s.lib(12, 0.0, "prog:animation_a:38", "The break: bats flying out of the cemetery (the projector's own animation)", beats=8,
          recolor=(VIOLET,), names=("bats",))
    s.pic(14, 0.0, "The break: a candle flickering by a grave", P("candle", 1, ("white", "yellow"), 190) + m.sheets((-300, 300), "blue"),
          {11: 60}, names=("candle",))
    s.pic(15, 0.0, "The break: a spirit drifting up the wall", P("spirit", 1, wb, 190) + m.rays_round(8, "blue", 280, 335),
          {10: 140, 11: 60}, names=("spirit",))
    s.lit(15, "The break: an iris opening, violet and white", open_up(VIOLET, WHITE, 1), 1.5, beat=2.5)


def _build1(s: Score) -> None:
    """Bars 16-19, gold and red, torches: torches lit and blazing; a star of eight; ladders climbing."""
    m = motion
    s.lit(16, "Build 1: ladders of light climbing, gold and red", climb(GOLD, RED, 0), 4)
    s.pic(17, 0.0, "Build 1: a torch lit and held up", P("torch", 1, ("white", "yellow"), 200) + m.sheets((-300,), "red"), {8: 150},
          names=("torch",))
    s.lit(17, "Build 1: fans swinging like lanterns, red and gold", lanterns(RED, GOLD, 0), 2, beat=2.5)
    s.lib(18, 0.0, "geo:star_8_3", "Build 1: a star of eight zooming, gold and red", colors=("yellow", "red"), beats=4)
    s.pic(19, 0.0, "Build 1: the torch blazing, sparks flying", P("torch", 3, ("white", "red"), 200) + m.rays_round(8, "yellow", 280, 335),
          {8: 170}, names=("torch",))


def _call(s: Score, base: int, tag: str, gold: tuple[str, str], beams: tuple[int, int], again: bool) -> None:
    """The call (bars base..base+3): the title word on a headstone; the gates; the riser starts on the third line;
    the fourth is sung into the dark before the hit."""
    m = motion
    a, b = gold
    pa, pb = beams
    s.word_line(f"{tag}0", "", ("a helmet struck out (no warlord)", P("greek_helmet", 0, (b, a), 170) + struck(a), {11: 100},
                                ("greek_helmet",)))
    s.line(f"{tag}1", "the cemetery's iron gates, shut" if not again else "the iron gates flung open, light through",
           P("iron_gate", 0 if not again else 1, (b, a), 190) + (m.sheets((-300,), a) if not again else m.posts((-330, 330), a)),
           {11: 120}, names=("iron_gate",))
    s.rise(*s.on(f"{tag}2")[:1], f"{line_name(tag + '2')}: the riser starts on the line: twelve beams flashing faster and faster, {a} and {b}",
           flashes(pa, pb), 4.0, 0.3, 0.1, beat=s.on(f"{tag}2")[1], role=f"{tag}2")


def _chant_drop(s: Score, base: int, tag: str, which: int) -> None:
    """A drop on the chant (bars base..base+15): a line a bar. Eight pairs: the first line of a pair is either beams
    on the line or a picture of the crew; the second line is always a picture of the cemetery waking.
    which: 0 drop 1 (green, white, gold), 1 drop 2 (red, green, white)."""
    m = motion
    r = tag
    if which == 0:
        a, b, c, pa, pb, pc = "green", "white", "yellow", GREEN, WHITE, GOLD
        s.hit(base, "DROP 1: THE MOTIF: the headstone cracked, the A-Knot drawing itself in on it, twenty beams, green and white",
              drawn_knot(0.6, 30, 0.34, dy=-20) + P("headstone", 1, ("white", "green"), 230) + m.radial(20, ("green", "white"), 335, 215),
              {6: 200}, dark_from=bar(*s.on("c3")) - 0.05, names=("headstone", "knot"), role=f"{r}0")
    else:
        a, b, c, pa, pb, pc = "red", "green", "white", RED, GREEN, WHITE
        s.hit(base, "DROP 2: THE MOTIF tripled: three headstones cracked, twenty-four beams, red, green and white",
              P("headstone", 1, ("white", "red"), 200) + P("headstone", 1, ("green", "white"), 90, x=-235, y=-110)
              + P("headstone", 1, ("green", "white"), 90, x=235, y=-110) + m.radial(24, ("red", "green"), 335, 215),
              {6: 215}, dark_from=bar(*s.on("g3")) - 0.05, names=("headstone",), role=f"{r}0")
    n = base
    # pair 0: the hit, then beams, the second line's picture, beams
    s.lit(n, f"Drop: beams blooming, {a} and {b}", bloom_up(pa, pb, which), 2, beat=2.5)
    s.line(f"{r}1", "footsteps marching in" if which == 0 else "the bony hand up out of the soil, waving",
           P("footsteps", 2, (b, a), 180) + m.rays_round(8, a, 280, 335) if which == 0 else P("grave_hand", 1, (b, a), 190) + m.rays_round(8, a, 280, 335),
           {9: 150} if which == 0 else {11: 150}, names=("footsteps",) if which == 0 else ("grave_hand",))
    s.lit(n + 1, f"Drop: a curtain of bars marching, {b} and {a}", bars_march(pb, pa, which), 2, beat=3.0)
    # pair 1: beams on the first line, more beams, the second line's picture
    s.beams_on(f"{r}2", f"a star strobing, {a} and {c}", star_flash(pa, pc, which), 2)
    s.lit(n + 2, f"Drop: fans swinging, {c} and {a}", lanterns(pc, pa, which), 2.25, beat=2.25)
    s.line(f"{r}3", "the iron gates flung open" if which == 0 else "the iron gates burst off their hinges",
           P("iron_gate", 1 + which, (b, a), 190) + m.sheets((-300,), c), {11: 140}, names=("iron_gate",))
    # pair 2: a picture of the crew, a picture of the cemetery, beams
    s.line(f"{r}4", "a peace sign, glowing (no warlord here)" if which == 0 else "a crown struck out (no warlord here)",
           (P("peace_sign", 1, (b, a), 180) + m.rays_round(10, c, 280, 335)) if which == 0 else (P("crown", 1, (c, a), 150) + struck(b, 170)),
           {6: 140} if which == 0 else {11: 120}, names=("peace_sign",) if which == 0 else ("crown",))
    s.line(f"{r}5", "fingertips breaking out of the soil" if which == 0 else "the skeleton up and dancing",
           P("grave_hand", 0, (b, a), 190) + m.sheets((-300,), a) if which == 0 else P("skeleton", 1, (b, a), 200) + m.sheets((-300, 300), a),
           {11: 150} if which == 0 else {8: 180}, names=("grave_hand",) if which == 0 else ("skeleton",))
    s.lit(n + 5, f"Drop: an iris opening, {a} and {b}", open_up(pa, pb, which + 1), 3, beat=3.0)
    # pair 3: beams on the first line (a haze sweep in the drops that drew one), the second line's picture
    s.beams_on(f"{r}6", f"two beams crossing, {b} and {a}", twins(pb, pa, which + 1), 2)
    if HAZE_SWEEPS[base]:
        s.lib(n + 6, 2.25, "haze:beam_sweep", f"Drop, haze sweep: one beam swept across the room, {b} and {a}", colors=(b, a), beats=2)
    else:
        s.lit(n + 6, f"Drop: ladders climbing, {a} and {b}", climb(pa, pb, which), 2.25, beat=2.25)
    s.line(f"{r}7", "a spirit rising, arms out" if which == 0 else "a spirit rising, arms up",
           P("spirit", 1 + which, (b, a), 190) + m.rays_round(8, c, 280, 335), {10: 140, 11: 60}, names=("spirit",))
    # pair 4: the title word, a picture of the cemetery, beams
    s.word_line(f"{r}8", "", ("a helmet struck out (no warlord)", P("greek_helmet", which, (b, a), 170) + struck(c), {11: 100},
                              ("greek_helmet",)))
    s.line(f"{r}9", "the skull, its jaw dropping" if which == 0 else "a sound system set up among the stones",
           P("skull", 1, (b, a), 180) + m.rays_round(8, a, 280, 335) if which == 0 else P("sound_system", 2, (b, a), 200) + m.sheets((-300,), c),
           {11: 40} if which == 0 else {11: 120}, names=("skull",) if which == 0 else ("sound_system",))
    s.lit(n + 9, f"Drop: beams orbiting, {c} and {a}", orbiting(pc, pa, which), 3, beat=3.0)
    # pair 5: beams on the first line, the second line's picture
    s.beams_on(f"{r}10", f"a curtain of bars marching, {a} and {c}", bars_march(pa, pc, which + 2), 2)
    s.lit(n + 10, f"Drop: beams blooming, {b} and {a}", bloom_up(pb, pa, which + 1), 2.25, beat=2.25)
    s.line(f"{r}11", "bats flying out" if which == 0 else "bats beating their wings",
           P("bat_flight", which, (b, a), 190) + m.sheets((-300, 300), a), {11: 80}, names=("bat_flight",))
    # pair 6: a picture of the crew (the knot), the place's word, beams
    if which == 0:
        s.lib(*s.on(f"{r}12"), "logo:knot_halo", f"{line_name(r + '12')}: the A-Knot in a halo of peace, green and white",
              colors=("green", "white"), names=("knot",), least=0.5, role=f"{r}12")
    else:
        s.lib(*s.on(f"{r}12"), "logo:knot_target", f"{line_name(r + '12')}: the A-Knot in a target nobody shoots at, red and green",
              colors=("red", "green"), names=("knot",), least=0.5, role=f"{r}12")
    s.word_line(f"{r}13", "", ("the headstone cracked", P("headstone", 1, (b, a), 180) + m.rays_round(8, c, 280, 335), {8: 150},
                               ("headstone",)))
    s.lit(n + 13, f"Drop: a star strobing, {b} and {a}", star_flash(pb, pa, which + 1), 3, beat=3.0)
    # pair 7: beams on the first line, the last picture before the gap or the mist
    s.beams_on(f"{r}14", f"fans swinging, {a} and {b}", lanterns(pa, pb, which + 2), 2)
    s.lit(n + 14, f"Drop: an iris opening, {c} and {a}", open_up(pc, pa, which), 2.25, beat=2.25)
    s.line(f"{r}15", "a crosshair struck through (no shots taken)" if which == 0 else "a shield a bullet glances off",
           P("crosshair", 1, (b, a), 180) if which == 0 else P("shield", 1, (b, a), 190), {11: 90} if which == 0 else {8: 170},
           names=("crosshair",) if which == 0 else ("shield",))


def _gap(s: Score) -> None:
    """Bars 40-43, violet and white: a hand out of the soil; the place's word on a violet headstone; the riser starts
    on the third line; the fourth is sung into the dark before drop 2."""
    m = motion
    s.line("g0", "fingertips breaking out of the soil, in violet rays", P("grave_hand", 0, ("white", "purple"), 190) + m.rays_round(10, "purple", 280, 335),
           {11: 150}, names=("grave_hand",))
    s.word_line("g1", "", ("the bony hand up, waving", P("grave_hand", 1, ("white", "purple"), 190), {11: 150}, ("grave_hand",)))
    s.rise(*s.on("g2")[:1], f"{line_name('g2')}: the riser starts on the line: twelve beams flashing faster and faster, violet and white",
           flashes(VIOLET, WHITE), 4.0, 0.3, 0.1, beat=s.on("g2")[1], role="g2")


def _mist(s: Score) -> None:
    """Bars 60-67, THE HAZE SECTION, cyan and blue: beams in the air and no picture: a harp, scissoring planes,
    three planes, searchlights, a harp sweep; fans and beams between."""
    cb, bc = ("cyan", "blue"), ("blue", "cyan")
    s.lib(60, 0.0, "haze:laser_harp", "The mist: a harp of beams rippling in the haze, cyan and blue", colors=cb, beats=6)
    s.lit(61, "The mist: fans swinging slowly, blue and cyan", lanterns(BLUE, CYAN, 3), 4, beat=2.0)
    s.lib(62, 2.0, "haze:scissor_planes", "The mist: two planes of light scissoring, blue and cyan", colors=bc, beats=6)
    s.lit(64, "The mist: two beams crossing and parting, cyan and white", twins(CYAN, WHITE, 3), 4, beat=0.0)
    s.lib(65, 0.0, "haze:three_planes", "The mist: three planes of light swinging, cyan and blue", colors=cb, beats=6)
    s.lib(66, 2.0, "haze:searchlights", "The mist: searchlights sweeping the cemetery, white and cyan", colors=("white", "cyan"), beats=4)
    s.lit(67, "The mist: a curtain of bars scanning, blue and cyan", bars_march(BLUE, CYAN, 3), 3, beat=1.0)


def _build2(s: Score) -> None:
    """Bars 68-71, gold and white: the projector's own galloping horse (the crew rides in); a torus; ladders."""
    s.lib(68, 0.0, "prog:animation_a:7", "Build 2: a horse galloping in (the projector's own animation)", beats=8, recolor=(GOLD,),
          names=("horse",))
    s.lib(70, 0.0, "geo:torus_3_7", "Build 2: a torus tumbling, gold and white", colors=("yellow", "white"), beats=4)
    s.lit(70, "Build 2: ladders of light climbing, white and gold", climb(WHITE, GOLD, 1), 2, beat=2.5)
    s.lit(71, "Build 2: a star strobing, gold and white", star_flash(GOLD, WHITE, 2), 1.5, beat=0.5)


def _peak(s: Score) -> None:
    """Bars 76-91: THE RAINBOW. THE MOTIF burst open; then a line a bar, the crew and the dead in every colour."""
    m, rb = motion, motion.rainbow
    s.hit(76, "THE PEAK: THE MOTIF: the headstone burst open, a hand reaching out, in every colour in thirty beams: THE RAINBOW AT LAST",
          R("headstone", 2, 230) + m.radial(30, SIX, 335, 215), {6: 230}, dark_from=bar(*s.on("q3")) - 0.05, names=("headstone",), role="z0")
    s.lit(76, "Rainbow: starbursts and rings, a colour an eighth", m.burst(m.RAINBOW, 0)[:8], 2, beat=2.5)
    s.line("z1", "the skeleton dancing in every colour", R("skeleton", 1, 200) + m.radial(8, SIX, 335, 280), {8: 190}, names=("skeleton",))
    s.lit(77, "Rainbow: a curtain of bars in every colour", busy(rb(m.curtain, 1), "scan")[:8], 2, beat=3.0)
    s.beams_on("z2", "fans swinging in every colour", busy(rb(m.fan_scan, 0), "twist")[:8], 2)
    s.lit(78, "Rainbow: a star strobing in every colour", rb(m.star_strobe, 1)[:8], 2.25, beat=2.25)
    s.line("z3", "the bony hand waving in every colour", R("grave_hand", 1, 190) + m.corner_fans(2, SIX, 0.35), {11: 150},
           names=("grave_hand",))
    s.word_line("z4", "", ("the peace sign in every colour", R("peace_sign", 1, 180), {6: 150}, ("peace_sign",)))
    s.line("z5", "the iron gates burst open in every colour", R("iron_gate", 2, 190) + m.rays_round(8, "cyan", 280, 335), {11: 140},
           names=("iron_gate",))
    s.lit(81, "Rainbow: an iris in every colour", busy(rb(m.iris, 0), "pump")[:8], 3, beat=3.0)
    s.beams_on("z6", "beams blooming in every colour", busy(rb(m.bloom, 1), "twist")[:8], 2)
    s.lib(82, 2.25, "seq:square_dance", "Rainbow: a square dancing in quarter beats", beats=2.25, recolor=(RED, GOLD, GREEN, CYAN, VIOLET))
    s.line("z7", "a spirit in every colour, arms up", R("spirit", 2, 190) + m.radial(8, SIX, 335, 280), {10: 140, 11: 60}, names=("spirit",))
    s.lib(*s.on("z8"), "logo:knot_rainbow", f"{line_name('z8')}: the A-Knot in every colour", names=("knot",), least=0.5, role="z8")
    s.line("z9", "the skull in every colour, its jaw dropping", R("skull", 1, 180) + m.rays_round(8, "yellow", 280, 335), {11: 40},
           names=("skull",))
    s.line("z10", "the bony hand out of the soil in every colour", R("grave_hand", 0, 190) + m.radial(8, SIX, 335, 280), {11: 150},
           names=("grave_hand",))
    s.word_line("z11", "", ("the headstone burst in every colour", R("headstone", 2, 180), {8: 160}, ("headstone",)))
    s.lit(87, "Rainbow: beams orbiting in every colour", busy(rb(m.orbit, 1), "pump")[:8], 3, beat=3.0)
    s.beams_on("z12", "ladders climbing in every colour", busy(rb(m.ladder, 0))[:8], 2)
    s.lib(88, 2.25, "seq:pulse_grid", "Rainbow: dots of light multiplying", beats=2.25, recolor=(GREEN, CYAN, VIOLET, RED))
    s.line("z13", "the crowd, hands up, in every colour", R("crowd", 1, 200) + m.corner_fans(2, SIX, 0.35), {11: 120}, names=("crowd",))
    s.beams_on("z14", "two beams crossing in every colour", busy(rb(m.twin, 1), "scan")[:8], 2)
    s.lit(90, "Rainbow: a curtain of bars in every colour", busy(rb(m.curtain, 2), "scan")[:8], 2.25, beat=2.25)
    s.line("z15", "a dancer jumping in every colour", R("dancer", 3, 190) + m.sheets((-300, 300), "yellow"), {11: 120}, names=("dancer",))


def _party(s: Score) -> None:
    """Bars 92-99: the drop rolls on without a voice, in every colour; the projector's own winged lion; then the end
    of the story: THE MOTIF whole again beside the knot drawing itself in, gold."""
    m, rb = motion, motion.rainbow
    s.lit(92, "The party: fans in every colour", busy(rb(m.fan_scan, 2), "twist")[:8], 2, beat=0.0)
    s.lit(92, "The party: an iris in every colour, strobing", m.strobe(busy(rb(m.iris, 1), "pump")[:8], 2), 2, beat=2.0)
    s.lib(93, 0.0, "geo:nested_squares", "The party: nested squares zooming, red, gold and green", colors=SIX[:3], beats=4)
    s.lit(93, "The party: beams blooming in every colour", busy(rb(m.bloom, 2), "twist")[:8], 2, beat=2.5)
    s.lib(94, 0.0, "prog:animation_a:2", "The party: a winged lion (the projector's own animation)", beats=8, recolor=(GOLD,), names=("lion",))
    s.lit(96, "The party: a star strobing in every colour", rb(m.star_strobe, 0)[:8], 2, beat=0.0)
    s.lib(96, 2.0, "seq:flock", "The party: a flock wheeling overhead", beats=4, recolor=(CYAN, VIOLET, GOLD))
    s.lit(97, "The party: a curtain of bars, gold and white", bars_march(GOLD, WHITE, 1), 2.5, beat=1.5)
    s.pic(98, 0.0, "The end of the story: THE MOTIF whole again beside the A-Knot drawing itself in, gold and white",
          P("headstone", 0, ("yellow", "white"), 160, x=-150) + drawn_knot(0.9, 60, 0.8, dx=150, color="yellow"), {12: 140, 11: 120},
          names=("headstone", "knot"))
    s.lit(99, "The end: fans swinging slowly, gold and white", lanterns(GOLD, WHITE, 0), 3, beat=0.5)


def _outro(s: Score) -> None:
    """Bars 100-107, green and white: the credit MPH, then the title, each behind railings; beams between; dark as
    the song stops."""
    s.credit(100, 0, CREDITS[0], "green", "white")
    s.lit(101, "The credits: a curtain of bars marching past, green and white", bars_march(GREEN, WHITE, 2), 4, beat=2.0)
    s.credit(103, 0, CREDIT_TITLE, "white", "green", budget=140)
    s.lit(105, "The credits: fans swinging like lanterns, green and white", lanterns(GREEN, WHITE, 3), 4, beat=0.0)
    s.lit(106, "The credits: beams orbiting, white and green, the last", orbiting(WHITE, GREEN, 2), 4, beat=0.0)
    s.dark(bar(107, 2.0), "end")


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
            if coin and not getattr(cue, "text", None) and not getattr(cue, "look", "").startswith("haze:"):
                c[(8, 7)[turn % 2]] = coin
                turn += 1
            c[11] = max(c[11], WORD_SWAY if coin or getattr(cue, "text", None) else WARP_FLOOR)
        cue.cnf = c


def score(lyrics: str | None = None) -> Score:
    """The show as it was written, before it is encoded (its `missed` lists anything there was no time to send)."""
    table, _ = slots(lyrics)
    s = Score(table)
    _pickup_and_intro(s)
    _break(s)
    _build1(s)
    _call(s, 20, "c", ("yellow", "red"), (GOLD, RED), False)
    _chant_drop(s, 24, "d", 0)
    _gap(s)
    _chant_drop(s, 44, "e", 1)
    _mist(s)
    _build2(s)
    _call(s, 72, "q", ("yellow", "white"), (GOLD, WHITE), True)
    _peak(s)
    _party(s)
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
    """python -m shows.tracks.warlord [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/warlord-icons.png"))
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
