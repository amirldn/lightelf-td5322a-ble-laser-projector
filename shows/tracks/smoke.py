"""Smoke by MPH and Eloise Keeble: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/smoke.mp3, which git ignores), and neither are its words (a
pasted lyrics page at music/smoke-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 132.000 BPM, bar 0 at 0.023 s, so bar n starts at 0.023 + 1.818182 n seconds. The analyser's tempo is
right: the kick-fitted grid (tools.beatgrid) agrees (131.999, first beat 0.023 s), and two thirds of it (88) is
wrong: the drop's low band autocorrelates at 0.18 on a 132 beat against 0.01 on an 88 beat. It is a swung garage
groove: folded over the beat, the hats sit two fifths of the way through every beat, and the low end lands on the
beat and on its last sixteenth. The bar line is the analyser's: the bass comes in on it at both drops (measured
58.175 and 116.352 s against bars 32 and 64 at 58.205 and 116.387: the onsets read 30 ms early, under a frame). The
bass goes at bar 88 (160.0 s); the song fades out by 178 s.

THE SONG, as whole bars (a UK garage track: one eight-line sung hook, chants of the crowd, a chopped word):

    bars   0-7    INTRO: pads; the hook sung filtered, a line a bar (page lines 1-7)
    bars   8-23   THE BEAT: kick and bass in at 8; the hook twice through, a line a bar (page lines 8-23)
    bars  24-31   BUILD: the beat filtered, no voice; one shout of the hook's first line at bar 31 (page line 24)
    bars  32-46   DROP 1: the full beat; the chant every bar from 33 to 40 (page lines 25-32)
    bars  47-55   DROP 1 goes on: the single word (page line 33), then the hook once more (page lines 34-41)
    bars  56-63   BREAKDOWN: pads pulsing, no voice; the gap at the end of 63
    bars  64-87   DROP 2, THE PEAK: the chopped word (page lines 42-47, 65-71), the chant every bar 72-87 (48-63)
    bars  88-97   OUTRO: the bass gone; the hook sung filtered again (page lines 64-67; 68-72 under the credits)

How the hook was placed: the voice was found with a pitch tracker (librosa pyin) on the centre of the stereo mix
(the bins where left and right agree, 200-4000 Hz) and on spectrograms per bar. Each pair of hook lines is two bars:
the odd line is a pickup from beat 2 of an odd bar that lands its last word on the next downbeat, the even line
starts about beat 1 of that bar, on one note (measured in bars 1-9, 16-21 and 88-95; the chroma of bars 3.5-7.5 recurs
every two bars from 1.5 to 21.5, from 47.5 to 55.5 and from 81.5 to 93.5). The chants in the drops and the chopped
word were placed from the analyser's vocal onsets (a chop on beat 0-0.25 of every bar 33-41, at 65.1, 66.3, 67.1,
69.1, 70.3 and 71.1) and the pitch track's chant notes over 72-87. Those are good to about a quarter beat; the hook
lines in bars 10-23 and 47-55, where the beat masks the voice, to about half a beat, and which page line the edit
sings in the dense drops is a reading, not a certainty. `.venv/bin/python -m shows.tracks.smoke --slots --no-words`
prints where each line lands without printing it.

THE STORY. The page is a crew taking over a dance: a sound system so loud the room catches fire, jolts everyone on
the floor, fills the place with smoke and melts it, and nobody can go back. The show tells it as A FIRE IN THE CLUB,
from a single wisp of smoke to a room ablaze and back to a smoke ring drifting away: the lead is THE SMOKE (a new
picture, `smoke_plume`: a wisp, a plume, a billowing cloud, a smoke ring) and the crowd under it (`crowd`, a new
picture: heads and shoulders, then hands up, then a bolt over them). Every hook line gets the thing it names, and
changes each time round: the loud body is a speaker, a wall of speakers, a dancer; the burning is a flame kindled,
a tall flame, a bonfire, a chilli on fire, a torch blazing and, at the end, a candle; the shock is a storm cloud, a
crowd under a bolt, the word itself, a burst; the heavy breakdown is a ton weight hanging, then slammed through
the floor (`ton_weight`, new); the melting is an ice cube dripping, half gone, a puddle (`melting`, new) and a
thermometer boiling over; no turning back is a no-U-turn sign, then the arrow straight ahead (`no_u_turn`, new),
and a record whose arrow runs round backwards.

  * Intro (0-7), white and violet, a wisp in the dark: THE MOTIF first, a wisp of smoke rising off an ember; a
    speaker's first ring, a flame kindled, a storm cloud's bolt, a plume, the weight hanging, an ice cube
    dripping, the no-U-turn sign; the A-Knot in a viewfinder; beams drifting like smoke.
  * The beat (8-15), violet and red: THE MOTIF, a plume in violet rays as the kick comes in; the word on the loud
    body; a tall flame, the crowd under a bolt, a wall of speakers, the weight slammed down, a thermometer
    boiling over, a record turning; rails, a rose, pinwheels, a spiral breathing.
  * The hook again (16-23), red and gold, burning: the hook's last word on a bed of flames; a dancer, a bonfire,
    the word SHOCK between two bolts, a plume, the word HEAVY over a cracked floor, the ice half melted, the arrow
    only straight ahead; fans, a cinquefoil, a ladder, the knot in a hexagon.
  * Build (24-31), cyan and white, the charge: THE MOTIF billowing; a kaleidoscope; the projector's own DANCER
    WITH SPARKS for two bars; the title SMOKE on a bed of flames; the riser; the shout before the drop gets its
    word in gold rays.
  * Drop 1 (32-46), gold and red, the room on fire: THE MOTIF billowing round the A-Knot drawing itself in, sixteen
    beams; the eight chants, a picture each bar (hands, a flame licking out, the crowd's hands up, arms up, smoke,
    a dancer, a torch, a bonfire) with a different beam list on every half bar; the projector's own LIGHTNING for
    two bars; a haze sweep when this drop draws one; the knot in a target; a firework; speakers pumping.
  * Drop 1 goes on (47-55), white, cyan and red, the hook once more: the single word LOUD between red sheets; a
    speaker throwing three rings, a chilli on fire, a burst, a plume, the weight slammed, the word MELT dripping, a
    record rewinding, a last wisp; a spirograph; the beams taken away.
  * Breakdown (56-63) is THE HAZE SECTION, blue and white, smoke in the room: beams in the air and no picture (a
    breathing cone, a corkscrew, searchlights, a beam vortex, a sheet of light sweeping), with beam lists between
    them; the riser.
  * Drop 2 (64-87) is THE PEAK and THE RAINBOW: the smoke billowing in every colour in thirty beams; the chopped
    word gets the way out (the word on rainbow flames, arrows punching out, a doorway full of light, the word on a
    green exit sign, a door flung open, a rocket); the knot in a diamond; then sixteen chants, a picture a bar in
    every colour (the crowd, hands, a dance floor, a mirror ball, the knot in every colour, arms up, speakers,
    sparkles, the chant's word in rainbow rays, a flame, a dancer jumping, a bolt, confetti, a nodding head, a
    wall of sound, the crowd under the bolt to finish) and a beam list in every colour on every half bar.
  * Outro (88-97), white, violet and gold, answering the intro: THE MOTIF at the end, a smoke ring floating off the
    word; the A-Knot drawing itself in beside a wisp; the speaker quiet again, the fire burnt down to a candle,
    the storm passing with the sun behind it; the credits.
  * THE MOTIF, THE SMOKE: a wisp off an ember, small, a violet floor of light (bar 0); a plume in twelve violet rays
    (8); a billowing cloud between cyan sheets (24); the cloud round the knot drawing itself in, sixteen gold and
    red beams (32); the cloud in every colour in thirty rainbow beams (64); a smoke ring floating off the word,
    violet (88).
  * The hook's word comes back five times and never looks the same (`out_look`): white on a bed of gold flames,
    gold in a ring of red rays, white on rainbow flames, green on an exit sign, white under a smoke ring. LOUD
    twice (`loud_look`): beside rings of sound, and between red sheets.

WHAT MAKES IT ITS OWN (next to the other songs in shows/tracks/): the palette is EMBERS AND SMOKE (violet smoke, red
and gold fire, a cyan charge, a blue room full of haze); the words are plain FUTURAL capitals ON A BED OF FLAMES
(`on_flames`: a row of flame tongues under the word, never across it), the credits in TIMES ROMAN; the signature
effect family is SMOKE AND FIRE IN THE AIR: cones, corkscrews, vortices, searchlights, a helix storm and sheets of
light in the haze, a kaleidoscope, a firework, fans that build, a spiral breathing, cross to star; geometry the
recent songs did not use (a lissajous, a rose of five, a cinquefoil, a spirograph of eight and three, an atom,
moire, a lissajous knot); the projector's own dancer with sparks and lightning.

COLOUR, a plan per section: white and violet (intro); violet and red (the beat); red and gold (the hook again);
cyan and white (the build); gold and red (drop 1); white, cyan and red (the hook in the drop); blue and white (the
haze); THE WHOLE RAINBOW only from bar 64 (PEAK); white, violet and gold (the outro, credits).

CREDITS: MPH (gold, Times Roman, a rule of light under it) from bar 92 beat 0.75, then ELOISE KEEBLE (two lines, white)
at bar 94, then the title SMOKE (white over gold) at bar 96; dark at bar 97.5, as the song fades.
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
    from shows.tracks import smoke as _song
    _song.main(sys.argv[1:])
    raise SystemExit

TITLE = "Smoke"
ARTIST = "MPH, Eloise Keeble"
CREDITS = ("MPH", "ELOISE KEEBLE")
CREDIT_TITLE = "SMOKE"
AUDIO = "music/smoke.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "smoke-lyrics.txt"
DURATION = 178.097

BPM = 132.0
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.023                     # bar 0: the bass comes in on it at both drops (bars 32 and 64)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (0, "INTRO: a wisp of smoke"), (8, "THE BEAT: the plume rises"), (16, "THE HOOK AGAIN: burning"),
    (24, "BUILD: the charge"), (32, "DROP 1: the room on fire"), (47, "DROP 1: LOUD, the hook"),
    (56, "BREAKDOWN: smoke in the haze"), (64, "THE PEAK: RAINBOW, the way out"), (72, "THE PEAK: RAINBOW, the chant"),
    (88, "outro: the smoke clears, credits")]
DROPS = (32, 64)                               # the hits, each out of the dark
RISERS = (32, 64)                              # the drops a riser climbs into
PEAK = 64                                      # the rainbow waits for this bar
MOTIF = (0, 8, 24, 32, 64, 88)                 # where THE SMOKE comes back
HAZE_BARS = (56, 64)                           # the haze section: beams in the air, no picture
BUILTINS = ((26, 28), (41, 43))                # the projector's own animations (bars): not judged by video
BLACKOUT = 0.72
SHORT_BLACKOUT = 0.25
WORD_FONT = "Futural"                          # the words: plain capitals on a bed of flames
CREDIT_FONT = "Times Roman"                    # the credits
TITLE_WORDS = ("SMOKE",)                       # the title's own word (the only word up without the lyrics page)
OWN_WORDS = TITLE_WORDS + (CREDIT_TITLE,)      # plus CREDITS
SIZE = 5                                       # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                        # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((8, 56, 205), (64, 92, 225))         # where still pictures turn like a coin, and how fast
HAZE_SWEEPS = {n: random.Random(f"smoke:{n}").random() < 1 / 3 for n in DROPS}   # 1 in 3 a drop
WARP_FLOOR = 160                               # the least sway a frame has anywhere else
WORD_SWAY = 200                                # how hard a word sways where pictures turn
CREDIT_MOTION = {11: 215}                      # the credits sway (no pulse: each lives two bars)

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here).
BLOCKED = {"964d72e7", "316928e0", "bbf4cf5c", "5b83a5f9", "7f55a0ed", "99754106", "2fdaed48", "8561b0da", "fd3c5173",
           "4229d691", "30403192", "e3558552", "8d70e0d1", "06e9b41f", "9271d6ee", "3d3817de", "acc6f277", "3c3662bc", "1223b8c3"}


def _hook(first: int, bar0: int, n: int, odd_first: bool = True) -> list[tuple]:
    """n hook lines from page line `first`, a line a bar from bar0: the pickup lines from beat 2 (2.75 beats sung),
    the lines after them from beat 0.75 (5.25 beats)."""
    rows = []
    for k in range(n):
        pickup = (k % 2 == 0) == odd_first
        rows.append((bar0 + k, 2.0 if pickup else 0.75, 2.75 if pickup else 5.25, first + k))
    return rows


# Where the voice is, measured on the song: (bar, beat, beats sung, line of the page (0-based)).
ONSETS = {
    "a": _hook(0, 1, 23),                                                          # the intro and the beat: the hook
    "c": [(31, 0.0, 3.0, 23)] + [(33 + k, 0.0, 3.0, 24 + k) for k in range(8)],    # the shout; drop 1's chant
    "d": [(47, 0.0, 2.0, 32)] + _hook(33, 47, 8),                                  # the word; the hook in drop 1
    "e": [(65, 0.25, 4.0, 41), (66, 1.25, 3.0, 42), (67, 0.25, 7.0, 43),           # the peak: the chopped word
          (69, 0.25, 4.0, 44), (70, 1.25, 3.0, 45), (71, 0.25, 3.0, 46)],
    "f": [(72 + k, 0.0, 4.0, 47 + k) for k in range(16)],                          # the peak: the chant
    "g": [(88, 0.0, 6.0, 63)] + _hook(64, 89, 3),                                  # the outro: the hook, filtered
}
PAGE_LINES = 72                                # the page's lines, the bracketed ones too
CREDITED = tuple(range(67, 72))                # the outro's last lines: the credits take those bars
UNSUNG = tuple(k for k in range(PAGE_LINES) if k not in {row[3] for rows in ONSETS.values() for row in rows})
WORD_AT = {"a8": -1, "a15": -1, "a18": 1, "a20": 2, "c0": -1, "d0": 0, "d6": 2, "e0": 0, "e3": 0, "f8": 0, "g0": 0}
OUT_SPOTS = ("a15", "c0", "e0", "e3", "g0")    # the hook's last word, in order: a different look each time
LOUD_SPOTS = ("a8", "d0")


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 33.2  DROP 1: the room on fire' for a time in the song."""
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
    """The pasted lyrics page at music/smoke-lyrics.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def page_lines(lyrics: str) -> list[str]:
    """The page's lines in order, a bracketed line (an ad-lib sung on its own) by its bracketed words."""
    sections, _ = parse_lyrics(lyrics, tags={})
    return [line.text or " ".join(line.asides) for _, part in sections for line in part if line.text or line.asides]


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The line slots with their words, and notes about anything that had no slot. The page has no section
    headers; its lines are dealt by their place on the page (PAGE). The outro's last lines (CREDITED) are sung
    under the credits and get no slot.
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


def _curl(x0: float, y0: float, rise: float, sway: float, n: int = 7, phase: float = 0.0, grow: float = 0.0,
          drift: float = 0.0) -> list:
    """A line of smoke rising from (x0, y0): it sways side to side `sway` wide (wider by `grow` as it climbs) and
    leans `drift` sideways by the top."""
    return [[x0 + drift * i / n + (sway + grow * i / n) * math.sin(phase + 2 * math.pi * i / n), y0 + rise * i / n] for i in range(n + 1)]


def smoke_plume(k: int = 0) -> list:
    """Smoke rising: 0 a wisp curling up off an ember; 1 a plume, two edges swaying apart as it climbs, a curl at
    its top; 2 a billowing cloud of round puffs over a narrow column; 3 a smoke ring floating up, a wisp under it."""
    k %= 4
    ember = (1, [[0, -96], [6, -90], [0, -84], [-6, -90], [0, -96]])
    if k == 0:
        return [ember, (0, _r(_curl(0, -84, 170, 12, 9, 0, 16))), (0, _r(_curl(10, -20, 100, 8, 5, 2.4, 10, 20)))]
    if k == 1:
        left = _curl(-6, -84, 150, 8, 7, 0, 10, -44)
        right = _curl(6, -84, 150, 8, 7, 0, 10, 44)
        top = _arc((left[-1][0] + right[-1][0]) / 2, left[-1][1], (right[-1][0] - left[-1][0]) / 2, 22, 0, 180, 6)
        return [ember, (0, _r(left)), (0, _r(right + top[1:]))]
    if k == 2:
        left = (0, _r(_curl(-10, -96, 72, 4, 4, 0, 4, -6)))
        right = (0, _r(_curl(10, -96, 72, 4, 4, 0, 4, 6)))
        cloud = []
        for i in range(25):
            t = 2 * math.pi * i / 24 - math.pi / 2
            r = 44 + 16 * abs(math.cos(2.5 * (t + math.pi / 2)))
            cloud.append([1.1 * r * math.cos(t), 32 + 0.92 * r * math.sin(t)])
        return [left, right, (0, _r(cloud))]
    ring = (0, _r(_arc(8, 52, 58, 26, 0, 360, 12)))
    hole = (1, _r(_arc(8, 54, 30, 10, 200, 340, 4)))
    tail = (0, _r(_curl(0, -96, 104, 8, 5, 0, 8)))
    return [ring, hole, tail]


def crowd(k: int = 0) -> list:
    """A crowd seen from the back: 0 three heads and their shoulders; 1 their hands up; 2 hands up and a bolt of
    lightning over them (the whole floor jolted)."""
    k %= 3
    heads = (-62, 0, 62)
    line = [[-98, -100], [-98, -54]]
    for x in heads:
        line += [[x - 26, -50]] + _arc(x, -18, 18, 20, 230, -50, 5)[1:] + [[x + 26, -50]]
    line += [[98, -54], [98, -100]]
    out = [(0, _r(line))]
    if k >= 1:
        for x in heads:
            out += [(1, [[x - 22, -52], [x - 36, 30]]), (1, [[x + 22, -52], [x + 36, 30]])]
    if k == 2:
        out.append((1, [[-12, 98], [10, 64], [-6, 62], [14, 36]]))
    return out


def ton_weight(k: int = 0) -> list:
    """A heavy weight, a cartoon's ton: 0 hanging from its rope; 1 slammed down, the floor cracked under it and
    impact marks either side."""
    k %= 2
    dy = 20 if k == 0 else -46
    body = (0, _r([[-56, -40 + dy], [56, -40 + dy], [36, 30 + dy], [-36, 30 + dy], [-56, -40 + dy]]))
    handle = (0, _r(_arc(0, 30 + dy, 16, 16, 0, 180, 5)))
    band = (1, _r([[-48, -18 + dy], [48, -18 + dy]]))
    if k == 0:
        return [body, handle, band, (1, [[0, 66], [0, 100]])]
    floor = (1, [[-100, -86], [-20, -86], [-8, -100], [4, -86], [100, -86]])
    marks = [(1, [[-70, -40], [-92, -28]]), (1, [[-70, -60], [-96, -60]]), (1, [[70, -40], [92, -28]]), (1, [[70, -60], [96, -60]])]
    return [body, handle, band, floor] + marks


def melting(k: int = 0) -> list:
    """Something melting in the heat: 0 an ice cube, two drips running off it; 1 half gone, its top sagging and the
    drips longer, a puddle forming; 2 only a puddle left, a last drop falling into it."""
    k %= 3
    if k == 0:
        cube = (0, [[-50, -50], [50, -50], [50, 40], [-50, 40], [-50, -50]])
        top = (0, [[-50, 40], [-24, 66], [76, 66], [50, 40]])
        side = (0, [[76, 66], [76, -24], [50, -50]])
        drips = (1, [[-30, -50], [-30, -70]]), (1, [[20, -50], [20, -80]])
        return [cube, top, side, *drips]
    if k == 1:
        lump = (0, _r([[-50, -60], [-52, 0]] + _arc(-20, 0, 32, 26, 180, 90, 3)[1:] + _arc(30, 6, 30, 14, 140, 20, 3)[1:] + [[56, -4], [50, -60]]))
        drips = (1, [[-34, -60], [-34, -88]]), (1, [[12, -60], [12, -96]]), (1, [[40, -60], [40, -76]])
        puddle = (1, _r(_arc(0, -66, 78, 12, 180, 360, 6)))
        return [lump, puddle, *drips]
    puddle = (0, _r(_arc(0, -70, 92, 22, 0, 360, 12)))
    drop = (1, _r([[0, 70], [12, 40]] + _arc(0, 34, 12, 12, 30, -210, 5)[1:] + [[0, 70]]))
    splash = (1, [[-30, -44], [-40, -30]]), (1, [[30, -44], [40, -30]])
    return [puddle, drop, *splash]


def no_u_turn(k: int = 0) -> list:
    """A road sign: 0 no U-turn, the turning arrow struck through; 1 the only way left, an arrow straight ahead."""
    k %= 2
    ring = (0, _r(_arc(0, 0, 92, 92, 90, 450, 14)))
    if k == 0:
        u = (1, _r([[30, -56], [30, 14]] + _arc(0, 14, 30, 30, 0, 180, 5)[1:] + [[-30, -20], [-46, -4], [-30, -40], [-14, -4], [-30, -20]]))
        return [ring, u, (0, [[-64, -64], [64, 64]])]
    return [ring, (1, [[0, -64], [0, 50], [-30, 20], [0, 64], [30, 20], [0, 50]])]


PICTURES = {
    "smoke_plume": icons.Icon(smoke_plume, 4, {11: 150},
                              "smoke rising: a wisp off an ember, a plume, a billowing cloud, a smoke ring floating up; a slow sway"),
    "crowd": icons.Icon(crowd, 3, {11: 120}, "a crowd from the back: heads and shoulders, then hands up, then a bolt over them; a warp"),
    "ton_weight": icons.Icon(ton_weight, 2, {11: 140}, "a heavy ton weight hanging on its rope, then slammed down cracking the floor"),
    "melting": icons.Icon(melting, 3, {11: 150}, "an ice cube melting: dripping, half gone, then only a puddle; a warm warp"),
    "no_u_turn": icons.Icon(no_u_turn, 2, {8: 150}, "the no-U-turn road sign, then the arrow straight ahead (no going back); turn it like a coin"),
}
icons.add(PICTURES, {"smoke_plume": (2, {"fire", "smoke", "night", "party"}), "crowd": (3, {"party", "people", "dance"}),
                     "ton_weight": (3, {"heavy", "bass", "drop"}), "melting": (2, {"heat", "summer", "time"}),
                     "no_u_turn": (2, {"sign", "road", "travel", "choice"})})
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


# --- the lettering: words on a bed of flames ---------------------------------------------------------------------

def C(name: str) -> int:
    return art.COLORS[{"gold": "yellow", "violet": "purple"}.get(name, name)]


def tongues(color: str, half: float, y: float = -100, tall: float = 46, n: int = 7, colors: tuple | None = None) -> list[list[int]]:
    """A row of flame tongues under a word (each a sharp peak and back), drawn below the letters, never across."""
    out = []
    step = 2 * half / n
    for i in range(n):
        x = -half + i * step
        c = C(colors[i % len(colors)]) if colors else C(color)
        h = tall * (0.7 + 0.3 * ((i * 5) % 3) / 2)
        out += [[round(x), round(y), 0, 0], [round(x + step * 0.35), round(y - tall * 0.2), c, 0],
                [round(x + step * 0.5), round(y + h - tall), c, 0], [round(x + step * 0.65), round(y - tall * 0.2), c, 0],
                [round(x + step), round(y), c, 0]]
    return [[p[0], p[1] - round(tall * 0.6), p[2], p[3]] for p in out]


SCHEME = {"yellow": "gold", "purple": "violet"}          # a colour's name as a lettering scheme (one colour)


def lettered(text: str, color: str, budget: int, height: float = 120, y: float = 0, width: float = 300, font: str = WORD_FONT) -> list[list[int]]:
    """Plain capitals in one colour."""
    return motion.lettering(text, font, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def fit(text: str, room: int, extra: list, font: str = WORD_FONT, most: int = 120) -> int:
    """Points for a word: all it needs, or what there is room for beside `extra` (never under its reading floor)."""
    return max(motion.floor_cost(text, font) + 6, min(motion.cost(text, font) + 4, most, room - len(extra)))


def reach(text: str, height: float = 120, width: float = 300) -> float:
    """How far the word's letters reach either side of the middle."""
    letters = lettered(text, "white", motion.cost(text, WORD_FONT) + 4, height, width=width)
    return max(abs(p[0]) for p in letters if p[2])


def on_flames(text: str, color: str, flame: str, room: int, extra: list | None = None, colors: tuple | None = None,
              height: float = 120, y: float = 20) -> list[list[int]]:
    """A word on a bed of flames: plain capitals in one colour, a row of flame tongues under them (as wide as the
    word), `extra` round it."""
    half = reach(text, height) + 10
    around = tongues(flame, half, y=y - height * 0.62, colors=colors) + (extra or [])
    return lettered(text, color, fit(text, room, around), height, y=y) + around


def rings_beside(color: str, half: float, n: int = 2) -> list[list[int]]:
    """Rings of sound either side of a word, ( ( WORD ) ), outside its letters."""
    out = []
    for side in (-1, 1):
        for i in range(n):
            r = 50 + 26 * i
            pts = _arc(side * (half - 20), 0, r, r * 1.2, -40 if side > 0 else 140, 40 if side > 0 else 220, 3)
            pts = [[round(side * (half + 14 + 22 * i) + (x - side * (half - 20)) * 0.5), round(y)] for x, y in pts]
            out += [[pts[0][0], pts[0][1], 0, 0]] + [[x, y, C(color), 0] for x, y in pts]
    return out


def roman(text: str, color: str, budget: int, height: float = 150, y: float = 0, width: float = 300) -> list[list[int]]:
    """Times Roman capitals, one colour (the credits)."""
    return motion.lettering(text, CREDIT_FONT, SCHEME.get(color, color), height, y=y, budget=budget, width=width)


def rules(color: str, y: float = -150, half: float = 220) -> list[list[int]]:
    """A rule of light under (or over) a word."""
    return [[-half, round(y), 0, 0], [half, round(y), C(color), 0]]


def out_look(k: int, word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """The hook's last word, a different way each time: (points, motion, how)."""
    m = motion
    room = min(room, 158)
    if k == 0:                                            # the hook again: white on gold flames
        return on_flames(word, "white", "yellow", room), {11: 190}, "in white on a bed of gold flames"
    if k == 1:                                            # the shout before drop 1: gold, red rays round it
        extra = m.rays_round(10, "red", 250, 335)
        return lettered(word, "yellow", fit(word, room, extra), 130) + extra, {11: 210}, "in gold in a ring of red rays"
    if k == 2:                                            # the peak: white on rainbow flames
        return on_flames(word, "white", "red", room, colors=SIX), {11: 215}, "in white on a bed of rainbow flames"
    if k == 3:                                            # the peak: green on an exit sign
        half = reach(word, 120) + 30
        box = art.to_points([_r([[-half, -95], [half, -95], [half, 95], [-half, 95], [-half, -95]])], C("white"), steps=2)
        arrow = art.to_points([[[half + 30, 0], [half + 110, 0], [half + 80, 30]], [[half + 110, 0], [half + 80, -30]]], C("green"), steps=2)
        extra = box + arrow
        return lettered(word, "green", fit(word, room, extra), 120) + extra, {11: 205}, "in green on a white exit sign, an arrow out"
    ring = P("smoke_plume", 3, ("purple", "white"), 90, y=200)  # the outro: a smoke ring floating off it
    return lettered(word, "white", fit(word, room, ring), 120, y=-40) + ring, {11: 180}, "in white, a violet smoke ring floating off it"


def loud_look(k: int, word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """LOUD, a different way each time."""
    room = min(room, 158)
    if k == 0:                                            # the beat: white, violet rings of sound either side
        extra = rings_beside("purple", reach(word, 120))
        return lettered(word, "white", fit(word, room, extra), 120) + extra, {11: 195}, "in white between violet rings of sound"
    extra = motion.sheets((-240, 240), "red")             # drop 1: white between red sheets
    return lettered(word, "white", fit(word, room, extra), 140) + extra, {11: 210}, "in white between red sheets of light"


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
        self.outs = 0
        self.louds = 0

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
        points, motion_, how = look(said, room)
        return self.line(role, f"its word {how} ({WORD_FONT}) {what}".rstrip(), points, motion_, text=said, beats=beats, names=names)

    def out_word(self, role: str, fallback) -> show.Cue | None:
        """The hook's last word, its next way (`out_look`); the last time, under THE MOTIF's smoke ring."""
        k = self.outs
        self.outs += 1
        return self.word_line(role, "", lambda w, room: out_look(k, w, room), fallback, names=("smoke_plume",) if k == 4 else ())

    def loud_word(self, role: str, fallback) -> show.Cue | None:
        k = self.louds
        self.louds += 1
        return self.word_line(role, "", lambda w, room: loud_look(k, w, room), fallback)

    def title(self, n: float, beat: float, what: str, color: str, flame: str) -> show.Cue | None:
        """The title's word on a bed of flames, whole on bar n + beat."""
        word = TITLE_WORDS[0]
        room = self.room(bar(n, beat)) - SLACK
        return self.pic(n, beat, f"{what}: the title's word in {color} on a bed of {flame} flames", on_flames(word, color, flame, room, height=140),
                        {11: 200}, text=word)


def line_name(role: str) -> str:
    """'Drop 1, line 25' for a role: the part of the song and the line's number on the page."""
    part = {"a": "The hook", "c": "Drop 1", "d": "Drop 1, the hook", "e": "The peak", "f": "The peak, the chant", "g": "Outro"}[role[0]]
    return f"{part}, line {PAGE[role] + 1}"


def drawn_knot(fraction: float, budget: int, scale: float = 1.0, dx: float = 0, dy: float = 0, color: str = "white"):
    """The A-Knot drawing itself in (the first `fraction` of its line)."""
    return art.shift(art.fit_point_budget(brand.knot_partial(fraction, color), budget), dx=dx, dy=dy, scale=scale)


# --- beams: smoke and fire ---------------------------------------------------------------------------------------

def flashes(a: int, b: int):
    """A riser's flash: twelve beams, the colour swapping, a notch round each time."""
    return lambda i: spec(motion.STAR12, color=(a, b)[i % 2], rotate=(64 - 7 * i) % 65, zoom=225)


def smoke_drift(a: int, b: int, k: int = 0) -> list[tuple]:
    """Smoke drifting: two slow liquid sheets, the colours trading places."""
    return motion.liquid(a, k) + motion.liquid(b, k + 2)


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-7, white and violet: THE MOTIF first (a wisp off an ember); the hook's first seven lines, filtered:
    a speaker's first ring, a flame kindled, a storm cloud's bolt, a plume, the weight hanging, an ice cube
    dripping, the no-U-turn sign; the A-Knot in a viewfinder; smoke drifting."""
    m = motion
    wv, vw = ("white", "purple"), ("purple", "white")
    s.pic(0, 0, "Intro: THE MOTIF is first drawn: a wisp of smoke curling up off an ember, small, a violet floor of light",
          P("smoke_plume", 0, wv, 150) + m.sheets((-300,), "purple"), {11: 190}, names=("smoke_plume",))
    s.lit(1, "Intro: smoke drifting, two sheets of light rippling, violet and white", smoke_drift(VIOLET, WHITE), 2)
    s.line("a0", "a speaker throwing its first ring of sound, a violet sheet over it", P("speaker", 1, wv, 190) + m.sheets((300,), "purple"),
           {11: 190}, names=("speaker",))
    s.line("a1", "a flame kindled, in violet rays", P("flame", 0, vw, 190) + m.rays_round(8, "purple", 270, 335), {11: 190}, names=("flame",))
    s.lib(2, 3.25, "geo:lissajous_3_2", "Intro: a lissajous of light curling like smoke, white and violet", colors=wv)
    s.line("a2", "a storm cloud, a bolt of lightning through the rain", P("storm_cloud", 1, wv, 200), {11: 190}, names=("storm_cloud",))
    s.line("a3", "smoke rising in a plume, a violet floor of light", P("smoke_plume", 1, vw, 180) + m.sheets((-300,), "white"),
           {11: 190}, names=("smoke_plume",))
    s.lib(4, 3.25, "logo:knot_viewfinder", "Intro: the A-Knot in a viewfinder, white and violet", colors=wv, names=("knot",))
    s.line("a4", "a ton weight hanging on its rope", P("ton_weight", 0, wv, 190), {11: 190}, names=("ton_weight",))
    s.line("a5", "an ice cube dripping, in violet rays", P("melting", 0, wv, 180) + m.rays_round(8, "purple", 270, 335), {11: 190},
           names=("melting",))
    s.lit(6, "Intro: beams weaving like smoke, violet and white", busy(m.weave(VIOLET, WHITE, 0), "twist")[:8], 2.75, beat=3.25)
    s.line("a6", "the no-U-turn sign, white sheets", P("no_u_turn", 0, wv, 190) + m.sheets((-300, 300), "purple"), {8: 190},
           names=("no_u_turn",))


def _beat(s: Score) -> None:
    """Bars 8-15, violet and red: THE MOTIF, a plume in violet rays as the kick comes in; LOUD; a tall flame, the
    crowd under a bolt, a wall of speakers, the weight slammed down, a thermometer boiling over, a record turning."""
    m = motion
    vr, rv, wr = ("purple", "red"), ("red", "purple"), ("white", "red")
    s.line("a7", "THE MOTIF: a plume of smoke rising, in twelve long violet rays", P("smoke_plume", 1, ("white", "purple"), 180) +
           m.rays_round(12, "purple", 240, 335), {11: 160}, names=("smoke_plume",))
    s.lit(8, "The beat: rails of light, violet and red", busy(m.rails(VIOLET, RED, 1), "twist")[:8], 2.75, beat=3.25)
    s.loud_word("a8", ("a speaker throwing two rings", P("speaker", 2, wr, 200) + m.sheets((-300,), "purple"), {11: 160}, ("speaker",)))
    s.line("a9", "a tall flame licking out, red sheets", P("flame", 1, rv, 200) + m.sheets((-300, 300), "red"), {11: 160}, names=("flame",))
    s.lib(10, 3.25, "geo:rose_5", "The beat: a rose of five petals of light, violet and red", colors=vr)
    s.line("a10", "the crowd, hands up, a bolt over them", P("crowd", 2, ("white", "purple"), 200), {11: 160}, names=("crowd",))
    s.line("a11", "a wall of speakers, a red floor of light", P("sound_system", 2, wr, 190) + m.sheets((-300,), "red"), {11: 160},
           names=("sound_system",))
    s.lit(12, "The beat: a pinwheel of beams, red and violet", busy(m.pinwheel(RED, VIOLET, 1))[:8], 2.75, beat=3.25)
    s.line("a12", "the ton weight slammed down, the floor cracked", P("ton_weight", 1, wr, 200) + m.rays_round(6, "purple", 280, 335),
           {11: 160}, names=("ton_weight",))
    s.line("a13", "a thermometer boiling over, violet sheets", P("thermometer", 3, wr, 200) + m.sheets((-300, 300), "purple"),
           {11: 160}, names=("thermometer",))
    s.lib(14, 3.25, "seq:spiral_breath", "The beat: a spiral breathing, violet and red", beats=2.75, recolor=(VIOLET, RED))
    s.line("a14", "a record turning, red rays", P("record", 2, ("white", "purple"), 190) + m.rays_round(8, "red", 270, 335), {6: 150},
           names=("record",))


def _hook2(s: Score) -> None:
    """Bars 16-23, red and gold, burning: the hook's word on flames; a dancer, a bonfire, SHOCK, a plume, HEAVY, the
    ice half melted, the arrow only straight ahead; the knot in a hexagon."""
    m = motion
    rg, gr, wg = ("red", "yellow"), ("yellow", "red"), ("white", "yellow")
    s.out_word("a15", ("smoke rising off an ember, gold rays", P("smoke_plume", 0, wg, 190) + m.rays_round(8, "yellow", 270, 335), {11: 160},
                       ("smoke_plume",)))
    s.lit(16, "The hook: fans scanning, red and gold", busy(m.fan_scan(RED, GOLD, 0))[:8], 2.75, beat=3.25)
    s.line("a16", "a dancer, both arms up, gold fans", P("dancer", 0, wg, 200) + m.corner_fans(2, ("red",), 0.3), {11: 170}, names=("dancer",))
    s.line("a17", "a bonfire on crossed logs, tall and leaning", P("bonfire", 1, rg, 200) + m.sheets((-300,), "yellow"), {11: 170},
           names=("bonfire",))
    s.lib(18, 3.25, "geo:cinquefoil", "The hook: a cinquefoil knot of light turning, red and gold", colors=rg, least=0.65)
    s.word_line("a18", "between two gold bolts", lambda w, room: shock_word(w, room),
                ("a burst with an exclamation mark", P("shock", 1, wg, 200) + m.rays_round(8, "red", 270, 335), {11: 170}, ("shock",)))
    s.line("a19", "a plume of smoke, gold, red sheets", P("smoke_plume", 1, wg, 190) + m.sheets((-300, 300), "red"), {11: 170},
           names=("smoke_plume",))
    s.lit(20, "The hook: a ladder of beams climbing, gold and red", busy(m.ladder(GOLD, RED, 1))[:8], 2.75, beat=3.25)
    s.word_line("a20", "over a cracked floor", lambda w, room: heavy_word(w, room),
                ("the ton weight slammed down again, red rays", P("ton_weight", 1, gr, 200) + m.rays_round(6, "red", 280, 335), {11: 170},
                 ("ton_weight",)))
    s.line("a21", "the ice half melted, the drips running, gold rays", P("melting", 1, wg, 190) + m.rays_round(8, "yellow", 270, 335),
           {11: 170}, names=("melting",))
    s.lib(22, 3.25, "logo:knot_hexagon", "The hook: the A-Knot in a hexagon, red and gold", colors=rg, names=("knot",))
    s.line("a22", "the only way left: the arrow straight ahead, red sheets", P("no_u_turn", 1, wg, 190) + m.sheets((-300, 300), "red"),
           {8: 170}, names=("no_u_turn",))


def shock_word(word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """SHOCK in white, a gold bolt either side of it."""
    half = reach(word, 120)
    extra = P("bolt", 0, ("yellow", "yellow"), 70, x=-(half + 60)) + P("bolt", 0, ("yellow", "yellow"), 70, x=half + 60, mirror=True)
    return lettered(word, "white", fit(word, min(room, 158), extra), 120) + extra, {11: 200}, "in white between two gold bolts"


def heavy_word(word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """HEAVY in gold over a cracked floor of red light."""
    floor = art.to_points([[[-320, -130], [-40, -130], [-20, -160], [0, -130], [320, -130]]], C("red"), steps=2)
    return lettered(word, "yellow", fit(word, min(room, 158), floor), 140) + floor, {11: 200}, "in gold over a cracked red floor"


def melt_word(word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """MELT in white, gold drips running down from under it."""
    half = reach(word, 120)
    drips = art.to_points([[[x, -95], [x, -95 - d]] for x, d in zip((-half + 20, -half / 3, half / 3, half - 20), (60, 110, 80, 130))],
                          C("yellow"), steps=2)
    return lettered(word, "white", fit(word, min(room, 158), drips), 120, y=10) + drips, {11: 200}, "in white, gold drips running off it"


def ayy_word(word: str, room: int) -> tuple[list[list[int]], dict, str]:
    """The chant's word in white in a ring of rainbow rays."""
    rays = motion.radial(12, SIX, 335, 250)
    return lettered(word, "white", fit(word, min(room, 158), rays), 130) + rays, {11: 215}, "in white in a ring of rainbow rays"


def _build(s: Score) -> None:
    """Bars 24-31, cyan and white, the charge: THE MOTIF billowing; a kaleidoscope, a spirograph; the projector's
    own dancer with sparks; the title on flames; the riser; the shout's word in gold rays."""
    m = motion
    cw, wc = ("cyan", "white"), ("white", "cyan")
    s.pic(24, 0, "Build: THE MOTIF billowing: a cloud of smoke over its column, between cyan sheets", P("smoke_plume", 2, wc, 200) +
          m.sheets((-300, 300), "cyan"), {11: 150}, names=("smoke_plume",))
    s.lib(24, 2.5, "seq:kaleidoscope", "Build: a kaleidoscope turning, cyan and white", beats=3.5, recolor=(CYAN, WHITE))
    s.lib(25, 1.5, "geo:spirograph_8_3", "Build: a spirograph of eight and three turning, cyan and white", colors=cw)
    s.lib(26, 0, "prog:animation_b:8", "Build: a dancer throwing sparks (the projector's own animation)", beats=8, recolor=(CYAN,),
          names=("dancer",))
    s.title(28, 0, "Build", "white", "cyan")
    s.lit(29, "Build: beams climbing a ladder, cyan and white", busy(m.ladder(CYAN, WHITE, 0))[:6], 2.5, beat=0.5)
    s.rise(29, "Riser: twelve beams flashing faster and faster, cyan and white", flashes(CYAN, WHITE), 5.0, 0.3, 0.1, beat=3.0)
    s.out_word("c0", ("smoke billowing in gold rays", P("smoke_plume", 2, ("yellow", "red"), 190) + m.rays_round(10, "red", 250, 335),
                      {11: 180}, ("smoke_plume",)))


def beam_frame(s: Score, n: float, beat: float, what: str, kind: str, colors: tuple, k: int = 0) -> show.Cue | None:
    """Beams on the half bar of a drop, drawn as a small frame (a list cannot be sent between two pictures a bar
    apart at this tempo): `kind` is a library look id, or 'radial', 'fans', 'rays' or 'cross' drawn here, each
    with a firmware motion of its own."""
    m = motion
    if ":" in kind:
        return s.lib(n, beat, kind, what, colors=colors[:2])
    points, motion_ = {
        "radial": (lambda: (m.radial(16, colors, 335, 0, 11 * k), {6: 205})),
        "fans": (lambda: (m.corner_fans(3, colors, 0.4, bottom=k % 2 == 0), {7: 180})),
        "rays": (lambda: (m.rays_round(12, colors[0], 120, 335) if len(colors) < 3 else m.radial(12, colors, 335, 120), {6: 220})),
        "cross": (lambda: (m.radial(8, colors, 335, 0, 22.5) + m.sheets((-300, 300), colors[-1]), {8: 200})),
    }[kind]()
    return s.pic(n, beat, what, points, motion_)


DROP1_BEAMS = (("sixteen beams spinning", "radial"), ("fans swinging in the haze", "haze:fan_swing"),
               ("a dense lattice of beams flipping", "reel:lattice_dense"), ("a vortex of beams", "haze:beam_vortex"),
               ("fans from the corners", "fans"), ("moire rings shimmering", "geo:moire"),
               ("a ceiling and a floor of light", "haze:ceiling_and_floor"), ("beams from the corners", "reel:corner_beams"))


def _drop1(s: Score) -> None:
    """Bars 32-46, gold and red, the room on fire: THE MOTIF round the knot drawing itself in; the eight chants, a
    picture a bar and beams on the half bar; the projector's own lightning; the knot in a target; a firework."""
    m = motion
    gr, rg, wg = ("yellow", "red"), ("red", "yellow"), ("white", "yellow")
    s.hit(32, "DROP 1: THE MOTIF: smoke billowing round the A-Knot drawing itself in, sixteen beams, gold and red",
          drawn_knot(0.6, 30, 0.42, dx=-10, dy=40) + P("smoke_plume", 2, ("white", "yellow"), 230) + m.radial(16, ("yellow", "red"), 335, 250),
          {6: 200}, names=("smoke_plume", "knot"))
    chant = [("two hands thrown up, red rays", P("hands", 0, wg, 180) + m.rays_round(6, "red", 280, 335), {11: 200}, ("hands",)),
             ("a flame licking out, gold fans", P("flame", 1, rg, 190) + m.corner_fans(1, ("yellow",), 0.3), {11: 200}, ("flame",)),
             ("the crowd's hands up, a red sheet", P("crowd", 1, wg, 190) + m.sheets((-300,), "red"), {11: 200}, ("crowd",)),
             ("a figure, both arms up, red rays", P("person", 2, wg, 180) + m.rays_round(6, "red", 280, 335), {11: 200}, ("person",)),
             ("smoke pouring up, red fans", P("smoke_plume", 1, gr, 190) + m.corner_fans(1, ("red",), 0.3), {11: 200}, ("smoke_plume",)),
             ("a dancer crouching, gold rays", P("dancer", 1, rg, 190) + m.rays_round(6, "yellow", 280, 335), {11: 200}, ("dancer",)),
             ("a torch blazing with sparks, a red sheet", P("torch", 3, gr, 190) + m.sheets((-300,), "red"), {11: 200}, ("torch",)),
             ("a bonfire throwing sparks, gold rays", P("bonfire", 2, rg, 190) + m.rays_round(6, "yellow", 280, 335), {11: 200}, ("bonfire",))]
    beam_frame(s, 32, 2.0, "Drop 1: twelve rays spinning out of the hit, gold", "rays", ("yellow",))
    for k, (what, points, motion_, names) in enumerate(chant):
        s.line(f"c{k + 1}", what, points, motion_, names=names)
        if k < 7:
            name, kind = DROP1_BEAMS[k + 1]
            a, b = (gr, rg)[k % 2]
            beam_frame(s, 33 + k, 2.0, f"Drop 1: {name}, {'gold and red' if k % 2 == 0 else 'red and gold'}", kind, (a, b), k)
    s.lib(41, 0, "prog:animation_a:15", "Drop 1: lightning (the projector's own animation)", beats=8, recolor=(WHITE,), names=("lightning",))
    s.lib(43, 0, "haze:beam_sweep" if HAZE_SWEEPS[32] else "haze:helix_storm",
          "Drop 1, haze sweep: one beam swept across the room, gold and red" if HAZE_SWEEPS[32] else "Drop 1: a storm of helixes in the haze, gold and red",
          colors=gr)
    s.lit(43, "Drop 1: gates rushing, red and gold", busy(m.gate_rush(RED, GOLD, 1))[:8], 3.5, beat=2.5)
    s.lib(44, 2.0, "logo:knot_target", "Drop 1: the A-Knot in a target, gold and red", colors=gr, names=("knot",))
    s.lib(45, 1.0, "seq:fan_build", "Drop 1: fans building, gold and red", beats=3, recolor=(GOLD, RED))
    s.pic(46, 0, "Drop 1: speakers pumping, sound going out both sides, beams crossing", P("sound_system", 1, wg, 190) +
          m.radial(8, ("red", "yellow"), 335, 0, 22.5), {6: 200}, names=("sound_system",))


def _drop1b(s: Score) -> None:
    """Bars 47-55, white, cyan and red: LOUD between red sheets; the hook once more (a speaker throwing three rings,
    a chilli on fire, a burst, a plume, the weight slammed, MELT dripping, a record rewinding, a last wisp); a
    spirograph; the beams taken away."""
    m = motion
    wc, cw, wr = ("white", "cyan"), ("cyan", "white"), ("white", "red")
    s.loud_word("d0", ("a megaphone, its sound going out", P("megaphone", 1, wr, 190) + m.sheets((-300, 300), "red"), {11: 200}, ("megaphone",)))
    s.line("d1", "a speaker throwing three rings of sound", P("speaker", 3, wc, 180), {11: 200}, names=("speaker",))
    s.line("d2", "a chilli on fire, cyan sheets", P("chili", 2, wr, 190) + m.sheets((-300, 300), "cyan"), {11: 190}, names=("chili",))
    s.lit(48, "Drop 1: scissors of beams, cyan and red", busy(m.scissor(CYAN, RED, 1), "twist")[:8], 2.75, beat=3.25)
    s.line("d3", "a burst with an exclamation mark, cyan fans", P("shock", 1, wc, 190) + m.corner_fans(2, ("cyan",), 0.32), {11: 200},
           names=("shock",))
    s.line("d4", "smoke pouring up, red rays", P("smoke_plume", 1, wc, 190) + m.rays_round(8, "red", 270, 335), {11: 190},
           names=("smoke_plume",))
    s.lib(50, 3.25, "geo:atom", "Drop 1: an atom of light, its orbits turning, cyan and red", colors=("cyan", "red"))
    s.line("d5", "the ton weight slammed down, cyan sheets", P("ton_weight", 1, wc, 200) + m.sheets((-300, 300), "cyan"), {11: 200},
           names=("ton_weight",))
    s.word_line("d6", "", melt_word, ("the ice cube melting to a puddle, red rays", P("melting", 2, wc, 190) +
                                       m.rays_round(8, "red", 270, 335), {11: 190}, ("melting",)))
    s.lit(52, "Drop 1: beams clicking across, red and cyan", busy(m.cross_click(RED, CYAN, 1))[:8], 2.75, beat=3.25)
    s.line("d7", "a record, an arrow running round it backwards, cyan rays", P("record", 3, wr, 190) + m.rays_round(8, "cyan", 270, 335),
           {6: 160}, names=("record",))
    s.line("d8", "a last wisp of smoke, eight cyan beams", P("smoke_plume", 0, wr, 190) + m.radial(8, ("cyan",), 335, 260), {11: 170},
           names=("smoke_plume",))
    s.lit(54, "Drop 1: the beams thinning out into the breakdown, cyan and white", m.take_away(CYAN, WHITE), 4.75, beat=3.25)


def _haze(s: Score) -> None:
    """Bars 56-63, THE HAZE SECTION, blue and white, smoke in the room: beams in the air and no picture; haze looks
    and beam lists taking turns; the riser."""
    m = motion
    bw, wb = ("blue", "white"), ("white", "blue")
    s.lib(56, 0, "haze:breathing_cone", "The haze: a cone of light breathing in the smoke, blue and white", colors=bw)
    s.lit(56, "The haze: beams sweeping slowly, white and blue", busy(m.sweep(WHITE, BLUE, 0))[:6], 3.5, beat=2.5)
    s.lib(57, 2.0, "haze:beam_vortex", "The haze: a vortex of beams, white and blue", colors=wb)
    s.lit(58, "The haze: a fan scanning, blue and white", busy(m.fan_scan(BLUE, WHITE, 1))[:8], 3.5, beat=0.5)
    s.lib(59, 0, "haze:searchlights", "The haze: searchlights crossing the room, blue and white", colors=bw)
    s.lit(59, "The haze: smoke drifting, sheets of light rippling, blue and white", busy(smoke_drift(BLUE, WHITE, 1))[:8], 2.5, beat=2.5)
    s.lib(60, 1.0, "haze:corkscrew", "The haze: a corkscrew of beams turning, white and blue", colors=wb)
    s.lit(60, "The haze: ONE beam swinging slowly through the smoke, white", m.beam(WHITE, 1), 2.75, beat=3.25)
    s.lib(61, 2.0, "haze:light_sheet_sweep", "The haze: a sheet of light sweeping the room, blue", colors=("blue",))
    s.rise(62, "Riser: twelve beams flashing faster and faster, blue and white", flashes(BLUE, WHITE), 4.0, 0.3, 0.1, beat=1.0)


PEAK_BEAMS = (("sixteen beams spinning", "radial"), ("a vortex of beams", "haze:beam_vortex"), ("fans from the corners", "fans"),
              ("a dense lattice flipping", "reel:lattice_dense"), ("nested hexagons warping", "geo:nested_hexagons"),
              ("rays spinning", "rays"), ("a ceiling and a floor of light", "haze:ceiling_and_floor"), None,
              ("fans swinging", "haze:fan_swing"), ("beams crossing", "cross"), ("moire rings", "geo:moire"),
              ("beams from the corners", "reel:corner_beams"), ("searchlights", "haze:searchlights"), ("fans from the top", "fans"),
              ("sixteen beams spinning the other way", "radial"))


def _peak(s: Score) -> None:
    """Bars 64-87: THE RAINBOW. The smoke in every colour in thirty beams; the way out on the chopped word; the knot
    in a diamond; sixteen chants, a picture a bar in every colour and beams on the half bar."""
    m, r = motion, motion.rainbow
    s.hit(64, "THE PEAK: THE MOTIF: smoke billowing in every colour in a burst of thirty beams: THE RAINBOW AT LAST",
          R("smoke_plume", 2, 230) + m.radial(30, SIX, 335, 245), {6: 230}, names=("smoke_plume",))
    s.out_word("e0", ("the doorway out, full of light, every colour", R("way_out", 2, 200) + m.radial(8, SIX, 335, 260), {11: 215}, ("way_out",)))
    s.lit(65, "Rainbow: an iris of beams opening, every colour", busy(r(m.iris, 0))[:8], 2.5, beat=2.75)
    s.line("e1", "an arrow punching out, every colour, fans", R("arrow", 1, 190) + m.corner_fans(2, SIX[::2], 0.32), {11: 215}, names=("arrow",))
    s.line("e2", "a doorway full of light, every colour, twelve beams", R("way_out", 2, 200) + m.radial(12, SIX, 335, 255), {11: 215},
           names=("way_out",))
    s.lib(68, 0, "logo:knot_diamond", "Rainbow: the A-Knot in a diamond, tumbling, red and cyan", colors=("red", "cyan"), names=("knot",))
    s.out_word("e3", ("an arrow out, every colour, sheets", R("arrow", 0, 190) + m.sheets((-300, 300), "green"), {11: 215}, ("arrow",)))
    s.lit(69, "Rainbow: a pinwheel in every colour", busy(r(m.pinwheel, 0), "twist")[:8], 2.5, beat=2.75)
    s.line("e4", "a door flung wide open, light pouring out, every colour", R("door", 2, 200) + m.rays_round(10, "yellow", 260, 335), {11: 215},
           names=("door",))
    s.line("e5", "a rocket flaring off, every colour, sixteen beams", R("rocket", 0, 190) + m.radial(16, SIX, 335, 260), {11: 225},
           names=("rocket",))
    beam_frame(s, 71, 2.0, "Rainbow: beams from the corners in every colour", "fans", SIX, 1)
    chant = [("the crowd's hands up, every colour, ten beams", R("crowd", 1, 190) + m.radial(10, SIX, 335, 270), ("crowd",)),
             ("two hands up, every colour, fans", R("hands", 1, 180) + m.corner_fans(1, SIX[1::2], 0.3), ("hands",)),
             ("dancers on the floor, every colour", R("dancefloor", 2, 200), ("dancefloor",)),
             ("a mirror ball spinning, every colour", R("mirror_ball", 1, 190), ("mirror_ball",)),
             None,                                                   # the knot in every colour (a library look)
             ("a figure with both arms up, every colour, rays", R("person", 2, 190) + m.rays_round(6, "cyan", 280, 335), ("person",)),
             ("a speaker throwing three rings, every colour", R("speaker", 3, 180), ("speaker",)),
             ("sparkles swapping sizes, every colour, twelve beams", R("sparkles", 1, 170) + m.radial(12, SIX, 335, 270), ("sparkles",)),
             "word",                                                 # the chant's word in rainbow rays
             ("a flame with sparks, every colour, sheets", R("flame", 3, 190) + m.sheets((-300, 300), "red"), ("flame",)),
             ("a dancer jumping, every colour, fans", R("dancer", 3, 190) + m.corner_fans(1, SIX[::2], 0.3), ("dancer",)),
             ("a bolt of lightning, every colour, twelve beams", R("bolt", 1, 190) + m.radial(12, SIX, 335, 260), ("bolt",)),
             ("a party popper bursting, every colour", R("confetti", 0, 190) + m.rays_round(6, "purple", 280, 335), ("confetti",)),
             ("a head nodding to the beat, every colour", R("head_nod", 2, 190) + m.sheets((-300,), "cyan"), ("head_nod",)),
             ("the wall of sound, every colour, fans", R("sound_system", 2, 180) + m.corner_fans(1, SIX[1::2], 0.3), ("sound_system",)),
             ("THE CROWD UNDER THE BOLT, every colour, six beams", R("crowd", 2, 200) + m.radial(6, SIX, 335, 270), ("crowd",))]
    pairs = (("red", "cyan"), ("yellow", "blue"), ("green", "purple"), ("cyan", "red"), ("purple", "yellow"), ("blue", "green"))
    for k, what in enumerate(chant):
        role, n = f"f{k}", 72 + k
        if what is None:
            s.lib(n, 0, "logo:knot_rainbow", f"{line_name(role)}: the A-Knot in every colour, turning", names=("knot",), role=role)
        elif what == "word":
            s.word_line(role, "", ayy_word, ("the crowd's hands up, every colour, twelve beams", R("crowd", 1, 190) +
                                             m.radial(12, SIX, 335, 260), {11: 215}, ("crowd",)))
        else:
            label, points, names = what
            s.line(role, label, points, {11: 215}, names=names)
        if k in (7, 15):
            continue
        if k == 6:
            s.lib(n, 2.0, "haze:beam_sweep" if HAZE_SWEEPS[64] else "haze:laser_harp",
                  "Rainbow, haze sweep: one beam swept across the room, white and cyan" if HAZE_SWEEPS[64] else "Rainbow: a harp of beams in the haze, white and cyan",
                  colors=("white", "cyan"))
            continue
        name, kind = PEAK_BEAMS[k]
        colors = SIX if kind in ("radial", "fans", "cross") else pairs[k % len(pairs)]
        beam_frame(s, n, 2.0, f"Rainbow: {name}, {'every colour' if colors is SIX else ' and '.join(colors)}", kind, colors, k)


def _outro(s: Score) -> None:
    """Bars 88-97, white, violet and gold, answering the intro: THE MOTIF at the end, a smoke ring floating off the
    word; the knot drawing itself in beside a wisp; the speaker quiet, a candle, the storm passing; the credits."""
    m = motion
    wv, gw, wg = ("white", "purple"), ("yellow", "white"), ("white", "yellow")
    s.out_word("g0", ("THE MOTIF at the end: a smoke ring floating up, violet sheets", P("smoke_plume", 3, wv, 200) + m.sheets((-300, 300), "purple"),
                      {11: 150}, ("smoke_plume",)))
    s.pic(88, 3.0, "Outro: the A-Knot drawing itself in beside a wisp of smoke, white and violet",
          drawn_knot(0.9, 60, 0.8, dx=-120) + P("smoke_plume", 0, wv, 130, x=170), {11: 150}, names=("knot", "smoke_plume"))
    s.line("g1", "the speaker quiet again, one ring, gold sheets", P("speaker", 1, gw, 190) + m.sheets((-300, 300), "yellow"), {11: 140},
           names=("speaker",))
    s.line("g2", "the fire burnt down to a candle, violet rays", P("candle", 1, wg, 190) + m.rays_round(8, "purple", 270, 335), {11: 140},
           names=("candle",))
    s.lit(90, "Outro: smoke drifting away, gold and white", smoke_drift(GOLD, WHITE, 0), 2.75, beat=3.25)
    s.line("g3", "the storm passing, the sun out behind the cloud, gold", P("storm_cloud", 2, wg, 200) + m.sheets((-300,), "purple"),
           {11: 140}, names=("storm_cloud",))
    s.pic(92, 0.75, f"the credit: '{CREDITS[0]}' in {CREDIT_FONT}, gold, a rule of white light under it",
          roman(CREDITS[0], "yellow", 110, 190, width=300) + rules("white", -160, 240), CREDIT_MOTION, text=CREDITS[0], least=0.5)
    first, last = CREDITS[1].split()
    s.pic(94, 0, f"the credit: '{CREDITS[1]}' in {CREDIT_FONT}, white, on two lines, a violet rule under them",
          roman(first, "white", 70, 110, y=90, width=300) + roman(last, "white", 70, 110, y=-60, width=300) + rules("purple", -170, 200),
          CREDIT_MOTION, text=CREDITS[1], least=0.5)
    s.pic(96, 0, f"the title: '{CREDIT_TITLE}' in {CREDIT_FONT}, white over gold",
          roman(CREDIT_TITLE, "white", 110, 150, width=320) + rules("yellow", -130, 220), CREDIT_MOTION, text=CREDIT_TITLE, least=0.5)
    s.dark(bar(97, 2.0), "end")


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
    _beat(s)
    _hook2(s)
    _build(s)
    _drop1(s)
    _drop1b(s)
    _haze(s)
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
    """python -m shows.tracks.smoke [page] [--sheet|--pictures|--slots|--missed|--ours]"""
    arg = next((a for a in argv if not a.startswith("--")), None)
    if "--sheet" in argv:
        print(sheet(arg or "previews/smoke-icons.png"))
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
