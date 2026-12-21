"""Deeper (Rudimental Remix) by Disclosure and Leon Thomas: a laser show scored to the song, bar by bar.

The recording and checked highlights are private files in music/ (deeper-rudimental-remix.mp3
and deeper-rudimental-remix-captions.txt). The original storyboard below used a different song's lyrics.
Its scene names and phrase slots describe the artwork, not a verified transcript. Only the checked
highlights supply default lyric words. A pin names the slot bar, and its word may appear later in that slot.

THE GRID. 164.99 BPM, the first downbeat at 0.085 s, so bar n starts at 0.085 + 1.45463 n seconds. The playlist
analysis read the track at 110 BPM: that is the remix's dotted-quarter kick (a two-step drum and bass beat puts its
kicks 1.5 beats apart), not its tempo. Measured on the track: the onset autocorrelation peaks hardest at 1.451 s (one
bar of four beats at 165) and at 0.546 and 0.906 s (1.5 and 2.5 beats: the kick pattern); a comb over both drops gives
164.99 BPM; the beat phase is the same 0.085 s in every 15-second window from start to end; the snare is loudest on
beat 2; and the sub bass comes in exactly on the bar lines of bars 40, 88 and 100 of this grid.

THE SONG, as whole bars (a drum and bass remix that keeps only the first verse and the pre-chorus as sung lines; the
rest of the vocal is chopped up):

    bars   0-7    intro: pads and a few far-off vocal chops
    bars   8-15   verse 1: six lines, the hats come in (8-11 and 12-15 are the same melody)
    bars  16-23   the pre-chorus: four long lines, one every two bars, each from beat 3
    bars  24-35   the build: a sub hit at 24, pads, the synths climbing
    bars  36-39   the riser: hats and noise climbing into a gap
    bars  40-55   DROP 1: the sub bass on three bars of every four; a vocal chop at 44, 48 and 52; a stuttered vocal
                  fill across bar 55
    bars  56-71   drop 1 goes on, heavier: the chops answer each other; the fill again across bar 71
    bars  72-87   the breakdown: no drums, no bass, pads; the synths climb again from 80
    bars  88-95   THE CRASH: a huge sub hit with no drums at 88, then the riser 91-95
    bars  96-99   a breath; a sub hit at 98; the gap
    bars 100-119  DROP 2, the peak: the drop 1 loop, then from 112 the densest part of the song; fills at 111 and 119
    bars 120-127  the outro: the sub on every other bar, the hats gone; it ends at 187.7 s

THE STORY the pictures tell: a sleeper (the BED, a lead character) falls asleep, sinks deeper into a dream, is woken by
a crash and wakes to the sunrise.
  * Intro: night. The sleeper in bed, Zs rising (SNOOZE), the motif far off; the A-Knot rises out of the night.
  * Verse 1, scored literally: a figure bumping up against a low roof; air bubbles rising for drowning, and the word;
    a compass spinning, a question mark and a map pin for not knowing where; an eye opening beside a door wide open
    for waking to find them leaving; a heart that cracks and falls in two; one finger up and the word for the one.
  * The pre-chorus: heaven, a CLOUD with light falling from it and a pair of WINGS with a halo, and the word; a
    stopwatch for how long it took; a bolt and the bed shaking for the crash, and the word; the Zs drifting off,
    and the word.
  * The build sinks: an ANCHOR dropping, bubbles, the title word going down a staircase, the A-Knot at the end of a
    tunnel of rings.
  * Drop 1 is the deep: bubbles, the anchor, eyes in the dark; and peekaboo on the chops and fills (someone
    PEEKs over a ledge, looks the other way, hides). Drop 1 goes on into the dream: a SURFER riding a curling wave
    (where the line is about a wave), a heart, a stranger with a question mark for a head (strangers met while
    asleep), the A-Knot radiating rays; and on the fill about swimming down, a SWIMMER diving under the surface and
    turning as they sink, bubbles rising to the light.
  * The breakdown is the deep, then the haze: the projector's own whale swims by, then TEN BARS (74-83) with no
    picture at all, only long lines in the haze (a sheet of light swelling like water, sheets sweeping,
    searchlights, fans, scissoring planes, a harp, a helix, a portal, a vortex) until the motif comes back.
  * The crash wakes the sleeper: the bed with the sleeper sat up, the A-Knot tumbling in a diamond, the peek, an eye
    wide open.
  * Drop 2 is the rainbow: everything comes back up from the deep in every colour (the A-Knot too), the
    projector's own dancer throwing sparks, ending in a crowd on a dance floor and the sleeper, arms up, in the
    sunrise (which answers the night of the intro).
  * The motif: THE SPIRAL (going deeper). Small and blue far off in the intro; big and violet in the build; inside
    thirty white and cyan beams on drop 1; seen double, violet and red, when drop 1 turns; red and white in a ring
    of rays on the crash; in every colour inside thirty beams at the peak.
  * The title word (our own word) comes back five times and never the same way (`the_word`), always one clean
    copy in Futural with the points it needs to read: going down a staircase; under the surface; between the
    surface and the sea floor; violet over a red waterline; white in a ring of rays in every colour; then the
    title under the sunrise at the end.

WHAT SETS IT APART: the colour of water (cyan, blue and white turning to violet) rather than the gold of the warmer
songs; one sans font (Futural) for every word but the closing title; and its signature family is DEPTH, things
sinking and rushing away from you (the anchor, tunnels falling into the distance, rings collapsing, an iris
closing, the spiral motif), with a breakdown given over to beams in the haze. It borrows from the shared library:
five A-Knot looks (gradient, target, halo, diamond, rainbow), two of the projector's own animations (the whale, the
dancer), ten seq: lists and ten haze: looks. A drop gets a haze sweep between its pictures one time in three, by a
seeded roll (`haze_drops`).

COLOUR, a plan per section: violet and blue for the night (intro); cyan, blue and white for the water of verse 1;
gold and white for heaven (the pre-chorus), violet when it drifts off; blue to violet to white down the build; cyan,
blue and white for the deep (drop 1), violet, red and white when it turns into the dream; violet and blue for the
breakdown; red and white for the crash; THE WHOLE RAINBOW only from bar 100 (PEAK); gold and white for the morning
and the credits.

CREDITS: DISCLOSURE, LEON THOMAS, RUDIMENTAL, two bars each over the outro, then the title under the rising sun.

Where the words go was measured on the song: the verse and the pre-chorus are clear over the pads, so their onsets
come from the voiced frames (pyin) and the onsets of the centre channel's harmonic part in the voice band, good to
about a sixteenth; bars 8-11 and 12-15 matched each other (0.92), so the second half of the verse sits where the
first did. The chops in the drops were placed by where the voiced frames come back every four bars (good to about a
beat); no line of the page is put on them. `.venv/bin/python -m shows.tracks.deeper_rudimental_remix --slots
--no-words` prints where each line lands without printing it.
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import icons, motion
from ..lyrics import Slot, matches_page, pin_captions, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Deeper - Rudimental Remix"
ARTIST = "Disclosure, Leon Thomas, Rudimental"
CREDITS = ("DISCLOSURE", "LEON THOMAS", "RUDIMENTAL")
AUDIO = "music/deeper-rudimental-remix.mp3"
# Reject the previously misidentified song even when supplied as an explicit page.
WRONG_PAGE = "2ec83dcd3223dcbbb8bed286234754662463dad8f4a777bf3fa7a81f787a462a"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "deeper-rudimental-remix-captions.txt"
DURATION = 187.736

BPM = 164.99
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.085                     # the first downbeat (the playlist analysis said 1.387 at 110 BPM: the kick, not the bar)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: night"), (8, "verse 1"), (16, "pre-chorus"), (24, "the build"), (36, "the riser"), (40, "DROP 1: the deep"),
    (56, "drop 1: the dream"), (72, "breakdown"), (88, "THE CRASH"), (96, "the breath"), (100, "DROP 2: RAINBOW"),
    (112, "drop 2: the climax"), (120, "outro: credits"), (126, "the title")]
DROPS = (40, 88, 100)                        # bars whose downbeat lands out of a blackout cue
PEAK = 100                                   # the rainbow waits for this bar
FILLS = (55, 111, 119)                       # the stuttered vocal fills: a strobe each
SWIM = 71                                    # the fill that sings of swimming down into the deep: a diver instead
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 0.72
WORD = TITLE.split()[0].upper()              # the title word
OWN_WORDS = (WORD,)                          # plus CREDITS
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((40, 72), (88, 96), (100, 120))    # bars where every still picture turns like a coin (see `steady`)
COIN = 150                                   # that turn: about a turn every three and a half seconds
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_POINTS = 72                             # what the title word needs to read in Futural (it costs 64 unthinned)
WORD_SWAY = 150                              # how hard a word sways in the drops
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.7           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 110                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here):
# the page's later lines talk about medicine in a way a party wall should not.
BLOCKED = {"1195ce56", "d9e5d212", "9117f789"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each line, in the order of the lyrics page.
ONSETS = {
    "verse": [(8, 1.25, 2.5), (8, 3.75, 2.75), (10, 1.1, 4.5), (12, 1.25, 2.5), (12, 3.75, 2.75), (14, 1.1, 4.5)],
    "pre": [(16, 2.0, 6.0), (18, 2.0, 3.5), (20, 0.6, 3.5), (22, 2.0, 3.5)],
}


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  DROP 1: the deep' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro: night")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

def _slots() -> list[Slot]:
    """Every sung line of the remix, in the order of the lyrics page (it has no section headers: its lines are dealt
    out in order; the remix sings only the first verse and the pre-chorus, so the page's later lines have no
    phrase and stay off the wall)."""
    S, part = Slot, ("song", 0)
    line = lambda n, beat, beats, role: S(n + beat / 4, beats, "line", part, role=role)
    out = [line(n, b, d, f"v{i}") for i, (n, b, d) in enumerate(ONSETS["verse"])]
    out += [line(n, b, d, f"p{i}") for i, (n, b, d) in enumerate(ONSETS["pre"])]
    return out


def lyrics_source() -> str:
    """The bar-pinned caption file at music/deeper-rudimental-remix-captions.txt if it is there, else nothing."""
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = _slots()
    sections, pinned = parse_lyrics(lyrics or "", tags={})
    if lyrics is None or pinned:
        return out, pin_captions(out, lyrics_source() if lyrics is None else lyrics)
    if matches_page(lyrics, WRONG_PAGE):
        return out, ["Ignored lyrics from a different recording"]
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
    unplaced = [n for n in notes if "no vocal phrase left" in n]
    notes = [n for n in notes if "no vocal phrase left" not in n]
    if unplaced:
        notes.append(f"{len(unplaced)} later line(s) of the page are not sung as lines in this remix (not shown)")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


def clean(word: str | None) -> str | None:
    """A word fit for the wall: capitals, no punctuation; None if there is none or it is one of the BLOCKED."""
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


def bed(k: int = 0) -> list:
    """A bed from the side: 0 someone asleep under the blanket, 1 sat bolt upright (woken), 2 empty, blanket thrown back."""
    frame = [[-94, -78], [-94, 44], [-94, -30], [94, -30], [94, -78]]
    foot = [[94, -30], [94, 6]]
    pillow = _arc(-66, -16, 22, 12, 0, 180, 5)
    if k % 3 == 0:
        return [(0, frame), (0, foot), (1, pillow), (1, _arc(-62, 14, 16, 16, 90, 450, 8)),
                (1, [[-44, -30], [-40, -2], [-8, 14], [32, 8], [64, 16], [88, 4], [92, -30]])]
    if k % 3 == 1:
        return [(0, frame), (0, foot), (1, pillow), (1, _arc(-46, 76, 16, 16, 90, 450, 8)),
                (1, [[-48, 58], [-42, -24]]), (1, [[-46, 36], [-8, 22], [8, 34]]),
                (1, [[-42, -24], [10, -12], [58, -10], [92, -22]])]
    return [(0, frame), (0, foot), (1, pillow), (1, [[-10, -30], [10, -6], [56, -2], [92, -24]])]


def snooze(k: int = 0) -> list:
    """Sleep: one Z, then two, then three, each higher and bigger than the last."""
    z = lambda x, y, s: [[x - s, y + s], [x + s, y + s], [x - s, y - s], [x + s, y - s]]
    zs = [(-52, -54, 20), (0, 0, 28), (56, 62, 36)]
    return [(i % 2, z(*zs[i])) for i in range(k % 3 + 1)]


def cloud(k: int = 0) -> list:
    """A cloud: 0 on its own, 1 with light falling from under it (from heaven)."""
    puff = (_arc(-58, -14, 32, 32, 270, 120, 6) + _arc(-4, 18, 44, 44, 170, 20, 7) + _arc(56, -6, 36, 36, 120, -90, 7)
            + [[-58, -46]])
    out = [(0, puff)]
    if k % 2:
        out += [(1, [[x, -56], [x * 1.3, -100]]) for x in (-52, -18, 18, 52)]
    return out


def anchor(k: int = 0) -> list:
    """An anchor: 0 upright, sinking; 1 swung over on its chain, a little further down."""
    arms = [[62 * math.cos(math.radians(a)), -30 + 62 * math.sin(math.radians(a))] for a in range(200, 341, 20)]
    out = [(1, _arc(0, 74, 14, 14, 270, 630, 8)), (0, [[0, 60], [0, -92]]), (0, [[-42, 38], [42, 38]]),
           (0, [[-76, -34]] + arms + [[76, -34]])]
    return _all(out, turn=(0, -24)[k % 2], dy=(0, -10)[k % 2])


def air_bubbles(k: int = 0) -> list:
    """Bubbles of air rising: each step they are a little higher (and the ones at the top come round at the bottom)."""
    out = []
    for i, (x, y, r) in enumerate(((-46, -62, 16), (8, -24, 11), (48, -78, 19), (-14, 36, 13), (40, 62, 9))):
        y = (y + 100 + 34 * (k % 3)) % 190 - 95
        out.append((i % 2, _arc(x, y, r, r, 90, 450, 7)))
    return out


def wings(k: int = 0) -> list:
    """A pair of wings under a halo: 0 raised, 1 beating down."""
    outline = [[-6, 10], [-22, 42], [-50, 70], [-84, 84], [-100, 78], [-98, 46], [-88, 14], [-72, -18], [-60, -2], [-50, -16],
               [-38, 0], [-28, -8], [-6, 10]]
    feathers = [[[-88, 58], [-60, 40], [-30, 24]], [[-84, 28], [-62, 16], [-40, 10]]]
    lift = (0, 26)[k % 2]
    one = _all([(0, outline)] + [(0, f) for f in feathers], turn=lift)
    pair = one + [(0, [[-x, y] for x, y in stroke]) for _, stroke in one] + [(1, _arc(0, 82, 26, 8, 0, 360, 8))]
    return _all(pair, scale=0.8)


def peek(k: int = 0) -> list:
    """Peekaboo: someone peeking over a ledge; 0 looking one way, 1 the other way, 2 ducked down: only the
    fingers on the ledge."""
    ledge = (1, [[-96, -20], [96, -20]])
    if k % 3 == 2:
        return [ledge] + [(0, _arc(x, -20, 9, 12, 180, 0, 4)) for x in (-44, -24, 24, 44)]
    look = (-6, 6)[k % 2]
    eye = lambda x: [(0, _arc(x, 14, 11, 9, 90, 450, 6)), (1, [[x + look, 10], [x + look, 18]])]
    return [ledge, (0, _arc(0, -20, 46, 50, 0, 180, 9))] + eye(-18) + eye(18)


def surfer(k: int = 0) -> list:
    """A surfer riding a wave that curls over: 0 up on the face, arms out; 1 carving down low, crouched."""
    swell = [[-100, -80], [-60, -72], [-24, -52], [6, -22], [30, 12], [46, 46], [52, 74], [46, 94], [30, 100], [16, 92], [14, 78],
             [24, 70]]
    sea = [[-100, -96], [-60, -90], [-20, -96], [20, -90], [60, -96], [100, -90]]
    if k % 2 == 0:
        board, feet, hip, neck, head, arms = [[-40, -52], [12, -12]], ((-30, -44), (0, -22)), (-20, -4), (-30, 26), (-36, 40), \
            [[-66, 22], [-30, 24], [4, 40]]
    else:
        board, feet, hip, neck, head, arms = [[-84, -82], [-30, -66]], ((-74, -78), (-44, -70)), (-54, -54), (-62, -32), (-64, -18), \
            [[-90, -30], [-62, -34], [-34, -22]]
    return [(1, swell), (1, sea), (0, board), (0, [list(feet[0]), list(hip), list(feet[1])]), (0, [list(hip), list(neck)]), (0, arms),
            (0, _arc(head[0], head[1], 10, 10, 90, 450, 6))]


def swimmer(k: int = 0) -> list:
    """A swimmer diving into deep water: 0 just under the rippling surface, head first, hands together; 1 deep
    down, a trail of bubbles rising from them towards the light of the surface far above."""
    if k % 2 == 0:
        surface = [[-100, 84], [-70, 94], [-40, 84], [-10, 94], [20, 84], [50, 94], [80, 84], [100, 90]]
        return [(1, surface), (0, [[-40, -60], [-14, -20]]), (0, _arc(-8, -12, 9, 9, 90, 450, 6)), (0, [[0, -4], [26, 40]]),
                (0, [[30, 72], [26, 40], [48, 64]]), (1, _arc(40, 82, 6, 6, 90, 450, 5))]
    out = [(0, [[-96, -76], [-66, -52]]), (0, _arc(-58, -44, 9, 9, 90, 450, 6)), (0, [[-50, -36], [-8, -6]]), (0, [[-4, 26], [-8, -6], [24, 2]])]
    out += [(1, _arc(x, y, r, r, 90, 450, 5)) for x, y, r in ((-36, -14, 5), (-26, 18, 7), (-36, 50, 5), (-22, 80, 8))]
    return out + [(1, [[-100, 108], [-56, 108]]), (1, [[36, 112], [100, 112]])]


PICTURES = {
    "bed": icons.Icon(bed, 3, {11: 50}, "a bed: someone asleep under the blanket, sat bolt upright, then the bed empty"),
    "snooze": icons.Icon(snooze, 3, {10: 140, 11: 40}, "sleep: one Z, two, three, rising and growing; drift it up the wall"),
    "cloud": icons.Icon(cloud, 2, {9: 140, 11: 40}, "a cloud, then light falling from under it; drift it across"),
    "anchor": icons.Icon(anchor, 2, {10: 140, 11: 40}, "an anchor sinking, then swung over on its chain; drop it down the wall"),
    "air_bubbles": icons.Icon(air_bubbles, 3, {11: 60}, "bubbles of air rising, a little higher each step: under water"),
    "wings": icons.Icon(wings, 2, {11: 60}, "a pair of wings under a halo, raised then beating down"),
    "peek": icons.Icon(peek, 3, {11: 60}, "peekaboo: eyes peeking over a ledge, looking one way, the other, then ducked down"),
    "surfer": icons.Icon(surfer, 2, {11: 150}, "a surfer riding a curling wave: up on the crest, then carving down the face"),
    "swimmer": icons.Icon(swimmer, 2, {6: 140}, "a swimmer diving into deep water, then deep down in a trail of bubbles; turn it slowly"),
}
icons.add(PICTURES, {"bed": (1, {"story", "calm", "night"}), "snooze": (1, {"calm", "night"}), "cloud": (1, {"weather", "calm"}),
                     "anchor": (2, {"water", "story"}), "air_bubbles": (2, {"water", "calm"}), "wings": (2, {"love", "story"}),
                     "peek": (2, {"playful", "story"}), "surfer": (3, {"water", "sport", "story"}),
                     "swimmer": (2, {"water", "story"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def haze_drops(slug: str = "deeper-rudimental-remix") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()

# The breakdown's ten bars of haze (74-83): (look, what it does, its colours), the dream drifting, then waking.
HAZE_SECTION = (
    ("haze:light_sheet_sweep", "a sheet of light sweeping down through the room", ("purple", "blue")),
    ("haze:searchlights", "searchlights swinging through the dark", ("blue", "white")),
    ("haze:fan_swing", "a fan of beams swinging", ("purple", "blue")),
    ("haze:scissor_planes", "two planes of light scissoring", ("blue", "purple", "white")),
    ("haze:beam_sweep", "a curtain of beams sweeping across", ("blue", "purple")),
    ("haze:double_helix", "a double helix of beams sweeping across", ("blue", "purple", "white")),
    ("haze:harp_sweep", "a harp of beams sweeping fast", ("purple", "blue", "white")),
    ("haze:portal", "a portal of beams breathing", ("purple", "blue", "white")),
    ("haze:triangle_corridor", "a corridor of light swinging", ("blue", "purple", "white")),
    ("haze:beam_vortex", "a vortex of beams, faster, waking", ("white", "purple")),
)


def tint(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """A library look in this song's colours: its colours, in the order they first appear, become `colors`."""
    seen: list[int] = []
    for p in points:
        if p[2] and p[2] not in seen:
            seen.append(p[2])
    swap = {c: art.COLORS[colors[i % len(colors)]] for i, c in enumerate(seen)}
    return [[p[0], p[1], swap.get(p[2], 0), *p[3:]] for p in points]


def rainbow_rays(count: int = 8, inner: float = 250, outer: float = 335) -> list[list[int]]:
    """Short rays round the middle, a colour each, all six in turn."""
    out = []
    for i in range(count):
        a = 2 * math.pi * (i + 0.5) / count
        out += motion.segs([((inner * math.cos(a), inner * math.sin(a)), (outer * math.cos(a), outer * math.sin(a)))], SIX[i % 6])
    return out


def P(name: str, k: int = 0, colors: tuple = ("white", "cyan"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def word(text: str, scheme: str, budget: int, height: float = 200, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def seen_double(text: str, room: int, colors=("cyan", "blue"), gap: float = 22, height: float = 180) -> list[list[int]]:
    """A word seen double: a sharp copy and a rougher ghost of it in another colour, out of register."""
    front = motion.lettering(text, "Futural", "white", height, budget=round(room * 0.56), width=285 - gap)
    return icons.double_vision(front, gap, colors, rise=gap * 2.2, back=motion.hard_fit(front, room - len(front)))


def sloped(points: list[list[int]], slope: float) -> list[list[int]]:
    """A frame sheared so its right-hand end sits lower: a word going down a staircase."""
    return [[p[0], round(p[1] - slope * p[0]), p[2], p[3]] for p in points]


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
        return key_word(self.said(role), 0 if self.slots[role].kind == "caption" else n)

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

    def look(self, n: float, beat: float, look_id: str, what: str, beats: float = 4.0, colors: tuple | None = None) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat for `beats`: a Program list (seq:,
        prog:) only if it can be sent in time, a drawn frame (logo:, geo:) through `pic`, so it is thinned to the
        room like any picture, and recoloured into `colors` if given (`tint`). The cue carries the look's id as
        `look` (its own motion is left alone by `steady`)."""
        from .. import library  # imported here: the library imports every song, this one too
        step = next(st for st in library.LIBRARY[look_id].steps(grid=G, beats=beats) if st.points or st.scenes)
        label, at = f"{what} ({look_id})", bar(n, beat)
        if step.scenes is None:
            cue = self.pic(n, beat, label, tint(step.points, colors) if colors else step.points, step.motion)
        else:
            scenes, last = step.scenes, self.last(at)
            chained = last is not None and show.is_program(last)
            while True:      # too long a list to send in time keeps every other keyframe, each held twice as long
                cue = show.program(at, label, scenes)
                if last is None or at - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at >= SEND_GAP:
                    break
                if len(scenes) <= 4:
                    self.missed.append(f"{where(at)}: {label} (no time to send the list)")
                    return None
                scenes = [dataclasses.replace(sc, seconds=min(25.5, 2 * sc.seconds)) for sc in scenes[::2]]
            cue = self._add(cue, scenes=scenes)
        if cue is not None:
            cue.look = look_id
        return cue

    def lit(self, n: float, label: str, specs, beats: float = 4, beat: float = 0) -> show.Cue | None:
        """Beams on bar n + beat if they can be sent in time (motion.Score.fill), noted in `missed` if not. specs:
        a beam pattern (motion's), or the id of a library look (a seq: or prog: list)."""
        if isinstance(specs, str):
            return self.look(n, beat, specs, label, beats)
        cue = self.fill(n, label, specs, beats, beat)
        if cue is None:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the list)")
        return cue

    def after(self, n: float, label: str, specs: list[tuple], beats: float = 5) -> show.Cue | None:
        """Beams under the end of a picture bar: from beat 4 of bar n (a list needs three beats after a frame) until
        the next picture, `beats` later."""
        return self.lit(n, label, specs, beats, beat=3)

    def between(self, n: float, label: str, specs, label2: str | None = None, specs2=None, then: float = 1.5,
                sweep: tuple | None = None) -> None:
        """The five beats between two pictures two bars apart (on bars n and n + 2): one list from beat 4 of bar n,
        and the configuration changing again on beat `then` of bar n + 1 (the second pattern, or the first one
        mirrored and turned round). then=1.5 leaves the next picture two and a half beats to arrive; a word or a
        logo needs more points, so before one of those the change comes a beat earlier (then=1: three beats).
        sweep: (haze look id, colours) to put a haze sweep, a drawn frame of a few long lines, in place of the
        second list (the drops that `haze_drops` picks)."""
        self.lit(n, label, specs, 1 + then, beat=3)
        if sweep:
            self.look(n + 1, then, sweep[0], "A haze sweep between the pictures", 4 - then, colors=sweep[1])
            return
        if specs2 is None:
            half = len(specs) // 2
            label2, specs2 = f"{label}, mirrored", motion.also(specs[half:] + specs[:half], vflip=150)
        self.lit(n + 1, label2, specs2, 4 - then, beat=then)

    def rise(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0) -> show.Cue | None:
        """An accelerating strobe, if there is time to send it after the cue before."""
        scenes = G.riser(lit, beats, start, end)
        cue, last = show.program(bar(n, beat), label, scenes), self.last(bar(n, beat))
        chained = last is not None and show.is_program(last)
        if last is not None and bar(n, beat) - show.cue_seconds(cue.commands[:1] if chained else cue.commands) - last.at < SEND_GAP:
            self.missed.append(f"{where(bar(n, beat))}: {label} (no time to send the riser)")
            return None
        return self._add(cue, scenes=scenes)

    def hit(self, n: int, label: str, attack: list[tuple], points, motion_) -> None:
        """Strike in Program mode, then finish the spiral picture on the third beat."""
        self.dark(bar(n, -3), f"blackout before bar {n}")
        self.lit(n, f"Drop {n}: beam impact", attack, 2)
        self.pic(n, 2, label, points, motion_, names=("spiral",), least=0.5)

    def say(self, n: float, beat: float, role: str, index: int, what: str, scheme: str, fallback, motion_=None,
            beside=None, font: str = "Futural", height: float = 190, beside_names: tuple = ()) -> show.Cue | None:
        """Word `index` of the line sung at `role`, big, with `beside` (points) above it if there is room; or, with
        no lyrics page (or a word that stays off the wall), the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        room = self.room(bar(n, beat))
        extra = beside or []
        if said and room - len(extra) >= max(24, motion.floor_cost(said, font)):
            points = word(said, scheme, room - len(extra), height, 300, y=-90 if extra else 0, font=font) + extra
            return self.pic(n, beat, f"{what}: the line's word ({font}, {scheme})" + (f" under {', '.join(beside_names)}" if extra else ""),
                            points, motion_ or {11: 80}, role=role, text=said, names=beside_names if extra else ())
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


def the_word(k: int, room: int) -> tuple[list[list[int]], dict, str, tuple]:
    """The title word, a different way each time it comes back: (points, motion, how, pictures). It always reads:
    one copy, in Futural, with the points it needs (WORD_POINTS) before any decoration gets the rest."""
    m = motion
    budget = min(room, WORD_POINTS)
    spare = room - budget
    if k == 0:
        return (sloped(word(WORD, "royal", min(room, 96), 170, 320), 0.42) + m.sheets((-300,), "blue"), {11: 70},
                "going down a staircase, violet and blue, over a floor of light", ())
    if k == 1:
        return (word(WORD, "aqua", budget, 190, 320, y=-20) + (m.sheets((150,), "blue") if spare >= 3 else []), {11: 60},
                "under the surface, cyan and white", ())
    if k == 2:
        return (word(WORD, "white", budget, 200, 320) + (m.sheets((-200, 200), "cyan") if spare >= 6 else []), {11: 90},
                "between the surface and the sea floor, white in cyan", ())
    if k == 3:
        return (word(WORD, "violet", budget, 200, 320, y=20) + (m.sheets((-150,), "red") if spare >= 3 else []), {11: 120},
                "violet over a red waterline", ())
    if k == 4:
        rays = rainbow_rays(8) if spare >= 24 else []
        return (word(WORD, "white", budget, 190, 300) + rays, {11: 110}, "white in a ring of rays in every colour", ())
    return (P("sun", 0, ("yellow", "red"), 95, y=200) + m.sheets((110,), "red") +
            word(WORD, "champagne", min(room, 140) - 30, 170, 310, y=-110, font="Roman Duplex"),
            {11: 220, 5: 110}, "under the sun rising over the horizon (Roman Duplex, champagne)", ("sun",))


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-7: night, violet and blue. A bar of slow beams, then a bar with a picture: the sleeper in bed; Zs
    rising; the motif far off, small and blue; the bed under three Zs."""
    m = motion
    n2 = ("blue", "purple")
    s.dark(-1.0, "dark")
    s.beams(0, "Intro: ONE violet beam, turning slowly", m.beam(VIOLET, 0))
    s.pic(1, 0, "Intro: a sleeper in bed, breathing, under a sheet of light", P("bed", 0, n2, 220) + m.sheets((-290,), "blue"), {11: 50},
          names=("bed",))
    s.after(1, "Intro: rings of blue falling slowly inwards", m.tunnel(BLUE, VIOLET, 0))
    s.pic(3, 0, "Intro: two Zs rise off the sleeper, drifting up", P("snooze", 1, ("purple", "white"), 220), {10: 140, 11: 40}, names=("snooze",))
    s.after(3, "Intro: a galaxy draws itself and spins up", "seq:galaxy")
    s.pic(5, 0, "Intro: THE MOTIF far off: a small blue spiral, turning, in a ring of violet rays",
          P("spiral", 0, ("blue",), 120) + m.rays_round(8, "purple", 220, 320), {6: 140}, names=("spiral",))
    s.after(5, "Intro: two beams scissoring, blue and violet", m.twin(BLUE, VIOLET, 0))
    s.look(7, 0, "logo:knot_gradient", "Intro: the A-Knot rises out of the night, a slow wave through it")
    s.after(7, "Intro: a fan of beams sweeping, blue and violet", m.fan_scan(BLUE, VIOLET, 0), 2.25)


def m_ceiling() -> list[list[int]]:
    """A figure, arms up, reaching a beam of light across the top of the wall, a spark where its hands touch it."""
    return motion.sheets((262,), "white") + P("person", 2, ("cyan", "white"), 170, y=70) + P("sparkle", 0, ("white",), 45, y=252)


def _verse(s: Score) -> None:
    """Bars 8-15: verse 1, cyan, blue and white (water). Every line gets the thing it names, whole as it starts."""
    w = ("cyan", "white")
    at = lambda i, beats=0.0: (ONSETS["verse"][i][0], ONSETS["verse"][i][1] + beats)
    s.pic(*at(0), "Verse, line 1: a figure, arms up, bumping a low roof (a spark)", m_ceiling(), {11: 90}, role="v0",
          names=("person", "sparkle"))
    s.pic(*at(1), "Verse, line 2: bubbles of air rising", P("air_bubbles", 0, w, 240), {11: 60}, role="v1", names=("air_bubbles",))
    s.say(9, 2.75, "v1", 1, "Verse, line 2", "aqua", ("Verse, line 2: the bubbles higher", P("air_bubbles", 1, ("white", "cyan"), 260),
          {11: 80}, ("air_bubbles",)), {11: 150}, height=170)
    s.pic(*at(2), "Verse, line 3: a compass, its needle spinning: lost", P("compass", 0, w, 230), {6: 170}, role="v2", names=("compass",))
    s.pic(11, 0.25, "Verse, line 3: a question mark, turning like a coin", P("question", 0, ("white", "blue"), 230), {8: 170}, role="v2",
          names=("question",))
    s.pic(11, 2.75, "Verse, line 3: a map pin lifts off its spot", P("pin", 1, ("blue", "white"), 220), {11: 60}, role="v2", names=("pin",))
    s.pic(*at(3), "Verse, line 4: an eye opens beside a door wide open", P("eye", 0, w, 120, x=-150) + P("door", 2, ("blue", "white"), 150, x=160),
          {11: 60}, role="v3", names=("eye", "door"))
    s.pic(*at(4), "Verse, line 5: a heart with a crack down it", P("heart", 2, ("cyan", "white"), 230), {11: 70}, role="v4", names=("cracked heart",))
    s.pic(13, 2.25, "Verse, line 5: the heart falls in two", P("heart", 3, ("blue", "white"), 240), {11: 110}, role="v4", names=("broken heart",))
    s.say(*at(5), "v5", 5, "Verse, line 6", "frost", ("Verse, line 6: one finger up", P("fingers", 0, w, 240), {11: 60}, ("fingers",)), {11: 60},
          P("fingers", 0, ("white",), 90, y=190), height=170, beside_names=("fingers",))
    s.lit(15, "Verse: petals opening, gold creeping in", motion.bloom(GOLD, WHITE, 0), 5)


def _pre(s: Score) -> None:
    """Bars 16-23: the pre-chorus, gold and white (heaven), violet as it drifts off."""
    g = ("yellow", "white")
    at = lambda i, beats=0.0: (ONSETS["pre"][i][0], ONSETS["pre"][i][1] + beats)
    s.pic(*at(0), "Pre-chorus, line 1: a cloud with light falling from it", P("cloud", 1, g, 240), {9: 140, 11: 40}, role="p0", names=("cloud",))
    s.say(17, 2.0, "p0", -2, "Pre-chorus, line 1", "champagne", ("Pre-chorus, line 1: wings under a halo, beating",
          P("wings", 1, g, 250), {11: 60}, ("wings",)), {11: 60}, P("wings", 0, g, 100, y=190), height=170, beside_names=("wings",))
    s.pic(*at(1), "Pre-chorus, line 2: a stopwatch", P("stopwatch", 0, g, 230), {11: 60}, role="p1", names=("stopwatch",))
    s.say(19, 0.75, "p1", -1, "Pre-chorus, line 2", "gold", ("Pre-chorus, line 2: the stopwatch's hand half way round",
          P("stopwatch", 2, ("white", "yellow"), 250), {11: 60}, ("stopwatch",)), {11: 90}, P("stopwatch", 2, ("white", "yellow"), 80, y=200),
          height=170, beside_names=("stopwatch",))
    s.pic(*at(2), "Pre-chorus, line 3: a bolt, flickering: the crash", P("bolt", 0, ("yellow", "white"), 240), {7: 160, 8: 230}, role="p2",
          names=("bolt",))
    s.pic(20, 2.5, "Pre-chorus, line 3: the bed, shaking", P("bed", 0, ("white", "yellow"), 230), {11: 200}, role="p2", names=("bed",))
    s.say(21, 2.0, "p2", 2, "Pre-chorus, line 3", "fire", ("Pre-chorus, line 3: a comic-book burst", P("shock", 0, ("yellow", "red"), 260),
          {6: 150}, ("shock",)), {11: 200}, height=180)
    s.pic(*at(3), "Pre-chorus, line 4: Zs drifting off, up the wall", P("snooze", 1, ("purple", "white"), 230), {10: 140, 11: 40}, role="p3",
          names=("snooze",))
    s.say(23, 1.5, "p3", 2, "Pre-chorus, line 4", "royal", ("Pre-chorus, line 4: three Zs, drifting",
          P("snooze", 2, ("purple", "blue"), 260), {10: 160, 11: 40}, ("snooze",)), {9: 140, 11: 60}, font="Script", height=190)


def _build(s: Score) -> None:
    """Bars 24-39: the sleeper sinks. A sub hit drops an anchor; beams build by addition (one sheet, two beams,
    rings rushing past, gates, a lattice), blue to violet to white; bubbles; the title word goes down a staircase;
    the motif comes back big; a tunnel flown down; then the riser, faster and faster, into the dark."""
    m = motion
    s.pic(24, 0, "Build: an anchor drops, sinking down the wall", P("anchor", 0, ("blue", "white"), 220), {10: 140, 11: 40}, names=("anchor",))
    s.after(24, "Build: a fan of blue beams sweeping down", m.fan_scan(BLUE, VIOLET, 1))
    s.pic(26, 0, "Build: bubbles of air rising, blue", P("air_bubbles", 2, ("blue", "cyan"), 250), {11: 60}, names=("air_bubbles",))
    s.after(26, "Build: a scissor of blue and violet beams", m.scissor(BLUE, VIOLET, 1))
    points, motion_, how, names = the_word(0, s.room(bar(28)))
    s.pic(28, 0, f"Build: '{WORD}' {how} (Futural)", points, motion_, names=names, text=WORD)
    s.after(28, "Build: rings collapsing into the distance", "seq:tunnel_fall")
    s.pic(30, 0, "Build: the anchor, swung over, further down", P("anchor", 1, ("purple", "blue"), 200), {10: 160, 11: 60}, names=("anchor",))
    s.after(30, "Build: gates rushing past, violet and blue", busy(m.gate_rush(VIOLET, BLUE, 0))[:12])
    s.pic(32, 0, "Build: THE MOTIF again, bigger: a violet spiral, spinning", P("spiral", 2, ("purple", "white"), 270), {6: 200},
          names=("spiral",))
    s.after(32, "Build: a spiral breathing in and out", "seq:spiral_breath")
    s.look(34, 0, "logo:knot_target", "Build: the A-Knot at the end of a tunnel of rings")
    s.pic(35, 0, "Build: further down the tunnel", P("tunnel", 2, ("purple", "white"), 280), {11: 60}, names=("tunnel",))
    s.rise(36, "Riser: a star strobing, faster and faster, violet and white", lambda i: spec(m.STAR12, color=(VIOLET, WHITE)[i % 2],
           rotate=(64 - 6 * i) % 65, zoom=220), 8, 0.3, 0.14)
    s.rise(38, "Riser: flat out, white and cyan", lambda i: spec(m.STAR8, color=(WHITE, CYAN)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230),
           5.2, 0.14, 0.1)


def _drop1(s: Score) -> None:
    """Bars 40-71: drop 1. A bar of beams, then a bar with a picture, all the way: the deep (cyan, blue, white) to 55,
    then the dream (violet, red, white). The chops get the peekaboo pictures and the title word; the fills at
    55 and 71 are strobes."""
    m = motion
    deep = ("cyan", "white")
    s.hit(40, "DROP 1: THE MOTIF inside twenty-four beams, white, cyan and blue, spinning",
          [spec(m.STAR12, color=WHITE, zoom=230), *m.tunnel(CYAN, BLUE, 1)[:3]],
          m.radial(24, ("white", "cyan", "white", "blue")) + P("spiral", 3, ("cyan",), 110), {6: 215})
    s.lit(41, "Drop 1: the star strobes, white and cyan", m.star_strobe(WHITE, CYAN, 0)[:8], 2.5, beat=1.5)
    s.pic(42, 0, "Drop 1: bubbles rushing up, white and cyan", P("air_bubbles", 1, ("white", "cyan"), 280), {11: 110}, names=("air_bubbles",))
    s.between(42, "Drop 1: gates rushing past, cyan and blue", busy(m.gate_rush(CYAN, BLUE, 1), "twist")[:12], then=1.0,
              sweep=("haze:harp_sweep", ("cyan", "white", "blue")) if 40 in HAZE_DROPS else None)
    points, motion_, how, names = the_word(1, s.room(bar(44)))
    s.pic(44, 0, f"Drop 1, the chop: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.between(44, "Drop 1: curtains of beams scanning, blue and white", busy(m.curtain(BLUE, WHITE, 0), "flip")[:12])
    s.pic(46, 0, "Drop 1: the anchor in a ring of white rays", P("anchor", 0, deep, 170) + m.rays_round(10, "white", 240, 330), {10: 150, 11: 60},
          names=("anchor",))
    s.between(46, "Drop 1: rings rushing out, cyan and white", busy(m.tunnel(CYAN, WHITE, 1))[:12], "Drop 1: a rotor blade on the sixteenths, cyan", m.sweep(CYAN, WHITE, 1)[:8])
    s.pic(48, 0, "Drop 1, the chop: eyes in the dark, looking about", P("eyes", 0, deep, 270), {11: 110}, names=("eyes",))
    s.between(48, "Drop 1: a twisting polygon tunnel", "seq:octagon_gate", "Drop 1: four stars chasing, white and cyan",
              busy(m.star_chase(WHITE, CYAN, 0))[:12])
    s.pic(50, 0, "Drop 1, peekaboo: someone peeks over a ledge", P("peek", 0, deep, 260), {11: 60}, names=("peek",))
    s.between(50, "Drop 1: the scissor, blue and cyan", busy(m.scissor(BLUE, CYAN, 0), "twist")[:12], then=1.0)
    points, motion_, how, names = the_word(2, s.room(bar(52)))
    s.pic(52, 0, f"Drop 1, the chop: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.between(52, "Drop 1: the woven lattice, cyan and white", m.weave(CYAN, WHITE, 0)[:8], "Drop 1: a fan thrown side to side, blue and white", m.fan_scan(BLUE, WHITE, 1)[:8])
    s.pic(54, 0, "Drop 1, peekaboo: the peeker looks the other way", P("peek", 1, ("white", "cyan"), 270), {11: 110}, names=("peek",))
    s.lit(55, "Drop 1, the fill: the star strobing at a third of a beat, white", m.strobe(m.star_strobe(WHITE, CYAN, 1))[:12], 4)

    # 56-71: the dream: violet, red, white
    s.pic(56, 0, "Drop 1 turns: THE MOTIF seen double, violet and red, spinning",
          icons.double_vision(P("spiral", 1, ("purple",), 230), 22, ("purple", "red"), rise=30) + m.rays_round(8, "white", 280, 335), {6: 200},
          names=("spiral",))
    s.between(56, "Drop 1: pinwheels, violet and red", busy(m.pinwheel(VIOLET, RED, 0))[:12])
    surf = s.pic(58, 0, "Drop 1: a surfer up on the face of a curling wave, arms out", P("surfer", 0, ("white", "purple"), 300),
                 {11: 220}, names=("surfer",))
    carve = s.pic(58, 2, "Drop 1: the surfer carves down the wave", P("surfer", 1, ("white", "red"), 300), {11: 220}, names=("surfer",))
    for cue in (surf, carve):
        if cue:
            cue.keep = True                      # it rides the wave's own sway, it doesn't turn like a coin
    s.lit(59, "Drop 1: rails of beams sliding like swells, violet and white", busy(m.rails(VIOLET, WHITE, 1), "flip")[:12], 3, beat=1)
    points, motion_, how, names = the_word(3, s.room(bar(60)))
    s.pic(60, 0, f"Drop 1, the chop: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.between(60, "Drop 1: steps and zigzags running, violet and white", m.ladder(VIOLET, WHITE, 0)[:8], "Drop 1: the iris opening, white and red", m.iris(WHITE, RED, 0)[:8])
    s.pic(62, 0, "Drop 1, peekaboo: ducked down, only the fingers on the ledge", P("peek", 2, ("red", "white"), 260), {11: 150},
          names=("peek",))
    s.between(62, "Drop 1: orbits, violet and red", busy(m.orbit(VIOLET, RED, 0), "twist")[:12], then=1.0)
    s.look(64, 0, "logo:knot_halo", "Drop 1: the A-Knot radiating rays")
    s.between(64, "Drop 1: rails sliding, red and white", busy(m.rails(RED, WHITE, 0), "flip")[:12])
    s.pic(66, 0, "Drop 1: a heart beating, red", P("heart", 1, ("red", "white"), 260), {11: 60}, names=("heart",))
    s.between(66, "Drop 1: a fan thrown side to side, violet and red", m.fan_scan(VIOLET, RED, 0)[:8], "Drop 1: the star strobes, red and white", m.star_strobe(RED, WHITE, 0)[:8])
    s.pic(68, 0, "Drop 1: a stranger met while asleep: someone with a question mark for a head", P("stranger", 1, ("purple", "white"), 260),
          {11: 60}, names=("stranger",))
    s.between(68, "Drop 1: gates rushing past, violet and white", busy(m.gate_rush(VIOLET, WHITE, 1), "twist")[:12])
    s.pic(70, 0, "Drop 1: three strangers now", P("stranger", 2, ("red", "white"), 290), {11: 110}, names=("stranger",))
    dive = s.pic(SWIM, 0, "Drop 1, the fill: a swimmer dives head first under the surface", P("swimmer", 0, ("white", "cyan"), 300),
                 {11: 180}, names=("swimmer",))
    if dive:
        dive.keep = True
    s.pic(SWIM, 2.5, "Drop 1, the fill: deep down, turning slowly, a trail of bubbles rising to the light", P("swimmer", 1, ("white", "cyan"), 310),
          {6: 140, 11: 60}, names=("swimmer",))


def _breakdown(s: Score) -> None:
    """Bars 72-87: the dream. No drums, so slower beams and a picture every other bar, violet and blue: the sleeper
    in bed again, the Zs, a cloud and birds drifting, strangers, a couple meeting; the motif growing as the synths
    climb; an eye closing, into the dark."""
    m = motion
    d = ("purple", "blue")
    s.look(72, 1.5, "prog:animation_a:32", "Breakdown: down in the deep, a whale swims by (the projector's own)", 4)
    s.look(73, 1.5, "haze:rolling_swell", "Breakdown, into the haze: a swell rolling across", 2.5, colors=("blue", "purple"))
    # 74-83: the haze. No picture for ten bars: long lines in the air, one look a bar, slow to medium.
    for n, (look_id, what, hue) in enumerate(HAZE_SECTION, start=74):
        s.look(n, 0, look_id, f"Breakdown, in the haze: {what}", 4, colors=hue)
    s.pic(84, 0, "Breakdown: THE MOTIF growing: a spiral, violet and white, spinning faster", P("spiral", 3, ("white", "purple"), 270), {6: 215},
          names=("spiral",))
    s.after(84, "Breakdown: gates rushing past, violet and white", busy(m.gate_rush(VIOLET, WHITE, 0))[:12])
    s.pic(86, 0, "Breakdown: an eye, half shut", P("eye", 3, ("white", "purple"), 260), {11: 150}, names=("eye",))


def _crash(s: Score) -> None:
    """Bars 88-99: the crash, red and white. The motif in a ring of rays on the sub hit; the sleeper sat bolt upright;
    where are you; the peek; a riser; a breath with an eye wide open; a second riser into the dark."""
    m = motion
    rw = ("red", "white")
    s.hit(88, "THE CRASH: THE MOTIF, red and white, in a ring of rays",
          [spec(m.WEDGES, color=WHITE, rotate=32, zoom=230), *m.scissor(RED, WHITE, 1)[:3]],
          P("spiral", 2, ("red",), 200) + m.rays_round(12, "white", 250, 335), {6: 220})
    if 88 in HAZE_DROPS:
        s.look(89, 1.5, "haze:beam_sweep", "A haze sweep between the pictures", 2.5, colors=("red", "white"))
    else:
        s.lit(89, "The crash: the star strobes, red and white", m.star_strobe(RED, WHITE, 1)[:8], 2.5, beat=1.5)
    s.pic(90, 0, "The crash: the sleeper, sat bolt upright in bed", P("bed", 1, rw, 240) + P("shock", 1, ("red",), 60, x=-190, y=170),
          {11: 150}, names=("bed", "shock"))
    s.between(90, "The crash: white starbursts popping", "seq:crackle", "The crash: the lattice chase, red and white",
              busy(m.lattice(RED, WHITE, 1))[:12], then=1.0)
    s.look(92, 0, "logo:knot_diamond", "The crash: the A-Knot in a diamond, tumbling")
    s.between(92, "The crash: a cross clicking round, red and white", busy(m.cross_click(RED, WHITE, 1))[:12])
    s.pic(94, 0, "The crash, peekaboo: the peeker again", P("peek", 0, rw, 270), {11: 110}, names=("peek",))
    s.rise(95, "Riser: red and white, faster and faster", lambda i: spec(m.STAR12, color=(RED, WHITE)[i % 2], rotate=(64 - 7 * i) % 65, zoom=230),
           4, 0.25, 0.1)
    s.pic(96, 0, "The breath: an eye, wide open: awake", P("eye", 0, ("white", "red"), 280), {11: 110}, names=("eye",))
    s.rise(97, "Riser: the star strobes, red and white", lambda i: spec(m.STAR8, color=(WHITE, RED)[i % 2],
           rotate=(64 - 6 * i) % 65, zoom=220), 4, 0.3, 0.15)
    s.rise(98, "Riser: twelve beams strobing, white and red, faster, into the dark", lambda i: spec(m.STAR12, color=(RED, WHITE)[i % 2],
           rotate=(64 - 8 * i) % 65, zoom=235), 5, 0.15, 0.1)


def _drop2(s: Score) -> None:
    """Bars 100-119: drop 2, the peak, in every colour. Everything comes back up from the deep: bubbles, the anchor
    swinging, wings, people, a heart; the fill at 111 and 119 a rainbow strobe; from 112 a picture on every chop and
    two looks a bar between; the sleeper, arms up, in the sunrise at the end."""
    m, r = motion, motion.rainbow
    s.hit(100, "DROP 2, THE RAINBOW AT LAST: THE MOTIF in every colour inside twenty-four beams",
          [spec(m.SUN, "arcs", color=WHITE, zoom=235), *m.burst(RAINBOW, 1)[:3]],
          m.radial(24, SIX) + R("spiral", 3, 110), {6: 230})
    s.lit(101, "Rainbow: a supernova, then rings blooming", m.burst(RAINBOW, 3)[:6], 3, beat=1)
    points, motion_, how, names = the_word(4, s.room(bar(102)))
    s.pic(102, 0, f"Rainbow: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.between(102, "Rainbow: curtains of beams in every colour", busy(r(m.curtain, 0), "flip")[:12])
    s.pic(104, 0, "Rainbow: bubbles racing up, every one a colour", R("air_bubbles", 2, 290), {11: 110}, names=("air_bubbles",))
    s.between(104, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1), "twist")[:12], "Rainbow: colour cuts", m.burst(RAINBOW, 1)[:8],
              sweep=("haze:three_planes", SIX[:4]) if 100 in HAZE_DROPS else None)
    s.pic(106, 0, "Rainbow: the anchor swings up from the deep", R("anchor", 1, 250), {10: 120, 11: 60}, names=("anchor",))
    s.between(106, "Rainbow: rings blooming outwards in every colour", "seq:ripple", "Rainbow: gates rushing past in every colour",
              busy(r(m.gate_rush, 0), "twist")[:12], then=1.0)
    s.look(108, 0, "logo:knot_rainbow", "Rainbow: the A-Knot in every colour, turning")
    s.between(108, "Rainbow: the woven lattice in every colour", r(m.weave, 1)[:8], "Rainbow: the scissor in every colour", r(m.scissor, 0)[:8])
    s.look(110, 0, "prog:animation_b:8", "Rainbow: a dancer throwing sparks (the projector's own)", 2)
    s.lit(110, "Rainbow: colour cuts", m.burst(RAINBOW, 2)[:8], 2, beat=2)
    s.lit(111, "Rainbow, the fill: starbursts strobing", m.strobe(m.burst(RAINBOW, 2))[:12], 4)
    # 112-119: the climax
    s.pic(112, 0, "Climax: friends, waving, every one a colour", R("people", 1, 290), {11: 110}, names=("people",))
    s.between(112, "Climax: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12], "Climax: four stars chasing in every colour", r(m.star_chase, 0)[:8])
    s.pic(114, 0, "Climax: peekaboo is over: found, eyes wide", R("eyes", 2, 290), {11: 150}, names=("eyes",))
    s.between(114, "Climax: the cross clicking round in every colour", busy(r(m.cross_click, 1))[:12], "Climax: hyperspace",
              "seq:warp")
    s.pic(116, 0, "Climax: dancers on a floor", R("dancefloor", 1, 300), {11: 60}, names=("dancefloor",))
    s.between(116, "Climax: rings rushing out in every colour, flat out", busy(r(m.tunnel, 0))[:12], "Climax: the star strobes in every colour", r(m.star_strobe, 1)[:8])
    s.pic(118, 0, "Climax, the end of the story: the sleeper, awake, arms up in the sunrise",
          P("sun", 1, ("yellow", "red"), 120, y=170) + motion.sheets((40,), "red") + P("person", 2, ("white", "yellow"), 150, y=-140),
          {11: 60}, names=("sun", "person"))
    s.lit(119, "Climax, the fill: starbursts strobing, a colour a flash", m.strobe(m.burst(RAINBOW, 4))[:12], 4)


def credit_fans(colors: tuple, top: bool = False) -> list[list[int]]:
    """The beams round a credit: fans from the two corners crossing under (or over) the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=not top)


def _credits(s: Score) -> None:
    """Bars 120-127: the outro, the morning: gold and white. The artists, two bars each, breathing and swaying in
    fans of beams from the corners, then the title under the rising sun; dark as the last sub fades."""
    m = motion
    s.pic(120, 0, f"Credit: '{CREDITS[0]}', gold and white, in fans of beams (Futural, champagne)",
          m.lettering(CREDITS[0], "Futural", "champagne", 110, y=200, budget=CREDIT_BUDGET, width=330) + credit_fans(("yellow", "white")),
          CREDIT_MOTION, text=CREDITS[0], names=(), least=0.5)
    s.pic(122, 0, f"Credit: '{CREDITS[1]}', sunset, in fans of beams (Futural)",
          m.lettering(CREDITS[1], "Futural", "sunset", 100, y=200, budget=CREDIT_BUDGET, width=330) + credit_fans(("yellow", "red")),
          CREDIT_MOTION, text=CREDITS[1], names=(), least=0.5)
    s.pic(124, 0, f"Credit: '{CREDITS[2]}', gold to red, in fans of beams (Futural, fire)",
          m.lettering(CREDITS[2], "Futural", "fire", 120, y=200, budget=CREDIT_BUDGET, width=330) + credit_fans(("red", "yellow")),
          CREDIT_MOTION, text=CREDITS[2], names=(), least=0.5)
    points, motion_, how, names = the_word(5, s.room(bar(126)))
    s.pic(126, 0, f"The title: '{WORD}' {how}", points, motion_, names=names, text=WORD)
    s.dark(bar(128, 2), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: in the drops it
       turns like a coin (sideways and over the top in turn) so the wall never stops between beam lists; elsewhere
       it sways (a warp of at least WARP_FLOOR). Words never turn (they must stay readable): they sway harder in
       the drops instead."""
    for cue, nxt in zip(built, built[1:]):
        if cue.kind == show.FRAME and cue.cnf and cue.cnf[SIZE] and nxt.at - cue.at < SHORT_LIVED:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
    turn = 0
    for cue in built:
        if cue.kind != show.FRAME or getattr(cue, "look", None) or getattr(cue, "keep", False):
            continue
        c = list(cue.cnf or [0] * 13)
        lively = any(first <= (cue.at - BAR0) / BAR < last for first, last in LIVELY)
        if not any(v >= 128 for v in c[6:11]):
            if lively and not getattr(cue, "text", None):
                c[(8, 7)[turn % 2]] = COIN
                turn += 1
            c[11] = max(c[11], WORD_SWAY if lively else WARP_FLOOR)
        cue.cnf = c


SCORE = (_intro, _verse, _pre, _build, _drop1, _breakdown, _crash, _drop2, _credits)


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
        print(sheet(arg or "previews/deeper-icons.png"))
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
