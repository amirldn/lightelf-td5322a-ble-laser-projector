"""Brazil by MPH: a laser show scored to the song, bar by bar.

The song is NOT in the repo (put the MP3 at music/brazil.mp3, which git ignores), and neither are its words (a pasted
lyrics page at music/brazil-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the show.

THE GRID. 139.989 BPM, the first downbeat at 1.496 s, so bar n starts at 1.496 + 1.71442 n seconds. The playlist
analysis got this one right, and the track agrees: the kick grid (tools.beatgrid) puts the first beat at 0.210 s and the
tempo at 139.989; the drop's sub boom lands on beat 111 of that grid (47.79 s), and from there the bass "boom" repeats
on every bar line and on the sixteenth after beat 3 (a baile funk 3-3-2), so the bar starts three beats after the first
beat: 0.210 + 3 x 0.4286 = 1.496. Each drop comes in exactly on bars 27, 35, 43, 71, 79 and 87 of this grid, after a
bar with no kick at all (26, 34, 42, 70, 78, 86).

THE SONG, as whole bars (tech house built on a baile funk vocal loop: one chanted line, a count, a twelve-fold shout):

    bars   0-6    intro: a far-off pad, almost silence
    bars   7-14   the chant: the vocal loop, one line a bar (the page's first six lines, then the loop twice more)
    bars  15-22   the build: hats and a synth, no line of the page
    bars  23-25   the shout: twelve shouts, one a beat, over a snare roll
    bar   26      the count: four counted words, one a beat, no kick
    bars  27-33   DROP 1: the boom on every bar line and the sixteenth after 3; a vocal chop every other bar
    bar   34      a gap: the chant once, no kick (the page's next line)
    bars  35-41   drop 1 again, the hats up
    bar   42      a gap: the chant once (the next line)
    bars  43-49   drop 1, the turn: the boom moves (a beat later on bars 43-49)
    bar   50      a gap: the chant once (no line of the page)
    bars  51-58   the break: a lighter groove, the call on the odd bars and its answer on the even ones from beat
                  3.5 (the page's eight lines of call and answer)
    bars  59-66   the second build
    bars  67-69   the shout again; bar 70 the count again
    bars  71-77   DROP 2, the same loop, harder; bar 78 a gap (the next line)
    bars  79-85   drop 2 goes on: the peak; bar 86 a gap (the next line)
    bars  87-93   drop 2, the last time round; bar 94 a gap (the last line)
    bars  95-103  the outro: the pad again, fading; the song ends at 178.4 s

THE STORY the pictures tell: a trip to Brazil, arriving by night and leaving at sunset.
  * Intro: the projector's own world map, then a jet flying in over the night sea under the moon; the motif far off;
    the A-Knot drawing itself in like a landing light.
  * The chant (the party starts), scored literally: the sugarloaf mountain and its cable car (we've arrived), the
    MC's megaphone for the shouted vowel, palms, the sound system, dancers, parrots; the line's word for "go" on the
    beat it is sung, each time with something going (an arrow, a runner, a jet, a race car, a rocket); then the
    A-Knot in a camera viewfinder: the holiday snap.
  * The build is the city at night from the hills: EIGHT BARS (15-22) with no picture at all, only long lines in the
    haze (one beam swinging, a wall of light scanning, a cone breathing, a harp, a ladder climbing, a gateway, a
    helix, three planes of light) climbing to the shout.
  * The shout is the MC's megaphone and a flash of light on every shout; the count is the numbers one at a time.
  * Drop 1 is carnival: dancers in feathered headdresses, the drums, masks, a toucan, the A-Knot printed twice in
    the colours of the costumes, the projector's own parrot flying through the jungle. The gap bars
    give the word for "take it" with a hand held out, never the same way twice.
  * The break is the beach: sun on the sea, palms, sunglasses, a surfer, birds; the answer's word for "go" with a
    picture of something going; the A-Knot radiating like the sun.
  * The second build is the match: a football on the centre spot, the A-Knot as a badge, the ball kicked, the motif
    big and spinning.
  * Drop 2 is the flag: the A-Knot inside the motif as its globe, then the projector's own dancer; from bar 79 THE
    RAINBOW: the motif in every colour, the toucan, two A-Knots scrolling, fireworks over the sugarloaf.
  * The outro answers the intro: the sun sets behind the sugarloaf, the jet climbs away, then the credits.
  * The motif: THE DIAMOND AND GLOBE (the shape of Brazil's flag, our own drawing: `flag_diamond`). Small and blue
    and empty far off in the intro; green and gold with its globe in sixteen beams on drop 1; big, spinning, with
    its band of stars, in rays on the second build; gold round the A-Knot (the globe) in green beams on drop 2;
    in every colour inside thirty beams at the peak.
  * The line's word for "go" comes back nine times and never the same way, the word for "take it" five times (both
    dressed by `dressed`, from GO_LOOKS and TAKE_LOOKS): one clean copy in Times Italic, one colour, with a
    different picture beside it each time.

WHAT SETS IT APART: the colours of the flag (green and gold, with a blue globe) instead of the cool water of Deeper
or the gold of Famous; Times Italic, slanted like a dancer leaning in, for every word (no other show uses it for
its words); and its signature family is CARNIVAL SWING: feathers fanning open, things swinging side to side like
hips (coin turns, fans, scissoring planes), fireworks and volleys of beams over a bay. It borrows from the shared
library: eight A-Knot forms (the mark drawing itself in, plain, viewfinder, echo, halo, badge, inside the motif,
the pair), three of the projector's own animations (the world map, a parrot in flight, the green dancer), seq: lists
nobody has leaned on yet (fan build, square dance, cross to star, gold and cool volleys, liquid sky, pulse grid,
fireworks), geo: figures (a lissajous, a moire, a rose, a nine-point star), reel: lists (one beam, stars doubling,
the rainbow fan) and seven haze: looks. A drop gets a haze sweep between its pictures one time in three, by a seeded roll (`haze_drops`).

COLOUR, a plan per section: blue and white for the night (intro); green and gold for the arrival (the chant); blue,
cyan and white for the city at night (the haze); gold and white for the shouts and the count; green, gold and white
for carnival (drop 1), gold, red and white when it heats up, green, cyan and white in the jungle; cyan and gold for
the beach; green and white for the match; green, gold and blue for the flag (drop 2); THE WHOLE RAINBOW only from bar
79 (PEAK); red and gold for the sunset; gold and white for the credits.

CREDITS: MPH, two bars, then the title, two and a half bars, over the fading pad.

Where the words go was measured on the song: the chant is a one-bar loop whose voice-band onsets (the harmonic part,
350-2500 Hz, per sixteenth) sit on beat 1, beats 2 and 2.5, beat 3.5 and the sixteenth after 4, the same in every
bar from 7 to 14; the shouts are an even pulse on every beat of bars 23-25 and 67-69; the counted words are the
four steps on the beats of bars 26 and 70; the gap bars carry the same loop as the chant; in the break the call
starts on beat 1 of the odd bars and the answer from beat 3.5 of the even ones. The page has no section headers:
its lines are dealt out in order, one per phrase. `.venv/bin/python -m shows.tracks.brazil --slots --no-words`
prints where each line lands without printing it.
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import random
import re
from pathlib import Path

from lightelf import art, show

from .. import brand, icons, motion
from ..lyrics import Slot, assign, parse_lyrics
from ..motion import (BLUE, CYAN, GOLD, GREEN, RAINBOW, RED, WHITE, WIRE, busy, spec)

TITLE = "Brazil"
ARTIST = "MPH"
CREDITS = ("MPH",)
AUDIO = "music/brazil.mp3"
LYRICS_FILE = Path(__file__).resolve().parents[2] / "music" / "brazil-lyrics.txt"
DURATION = 178.377

BPM = 139.989
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 1.496                     # the first downbeat (three beats after the first kick-grid beat at 0.210 s)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: night flight"), (7, "the chant: arrival"), (15, "the build: the city in the haze"), (23, "the shout"),
    (26, "the count"), (27, "DROP 1: carnival"), (34, "gap"), (35, "drop 1: the heat"), (42, "gap"),
    (43, "drop 1: the jungle"), (50, "gap"), (51, "the break: the beach"), (59, "build 2: the match"),
    (67, "the shout"), (70, "the count"), (71, "DROP 2: the flag"), (78, "gap"), (79, "DROP 2: RAINBOW"),
    (86, "gap"), (87, "drop 2: fireworks"), (94, "gap"), (95, "outro: sunset"), (98, "credits")]
DROPS = (27, 35, 43, 71, 79, 87)             # bars the music drops into, each after a bar with no kick
COUNTS = (26, 70)                            # the counted bars (the drop after each is 27 and 71)
GAPS = (34, 42, 78, 86, 94)                  # the gap bars that carry a line of the page
PEAK = 79                                    # the rainbow waits for this bar
HAZE_BARS = (15, 23)                         # the build given over to beams in the haze: no picture
HAZE_ODDS = 1 / 3                            # the chance that a drop gets a haze sweep between its pictures
BLACKOUT = 0.72
DROP_DARK = 0.32                             # the dark at the head of a drop's first frame (no room for a blackout cue)
WORD = TITLE.upper()                         # the title, our own word
OWN_WORDS = (WORD, "1", "2", "3")            # plus CREDITS
FONT = "Times Italic"                        # every word of the page, slanted like a dancer leaning in
SIZE = 5                                     # the frame channel of the size pulse
SHORT_LIVED = 1.5 * BAR                      # a frame replaced sooner than this gets no size pulse (see `steady`)
LIVELY = ((7, 15), (27, 59), (71, 98))       # bars where every still picture turns like a coin (see `steady`)
COIN = 150                                   # that turn
WARP_FLOOR = 140                             # the least sway a frame has anywhere else
WORD_SWAY = 150                              # how hard a word sways in the drops
CREDIT_MOTION = {5: 110, 11: 220}            # the credits breathe (they live two bars) and sway
CREDIT_FANS, CREDIT_REACH = 5, 0.7           # the fans of beams round each credit: lines a side, reach
CREDIT_BUDGET = 112                          # points for a credit's lettering

# Words that never go on the wall, whatever page is pasted (md5 of the lowered word: they are not spelt out here):
# the chant ends on an insult.
BLOCKED = {"d34bf12d"}

# Where the voice is, measured on the song: (bar, beat, beats sung) of each phrase, in the order of the lyrics page.
ONSETS = {
    "chant": [(n, 0.0, 4.0) for n in range(7, 13)],                  # the chant, a line a bar
    "shout": [(23, 0.0, 12.0)],                                      # twelve shouts, a beat each
    "count": [(26, 0.0, 4.0)],                                       # four counted words
    "gap": [(34, 0.0, 4.0), (42, 0.0, 4.0)],                         # the chant once, in drop 1's gaps
    "break": [(n, 0.0, 3.5) if i % 2 == 0 else (n, 2.5, 1.5) for i, n in enumerate(range(51, 59))],   # call, answer
    "shout2": [(67, 0.0, 12.0)],
    "count2": [(70, 0.0, 4.0)],
    "gap2": [(78, 0.0, 4.0), (86, 0.0, 4.0), (94, 0.0, 4.0)],        # the chant once, in drop 2's gaps
}
COUNT_BEATS = (0.0, 1.0, 2.0)                # the counted words shown (the fourth beat is the dark before the drop)
GO, TAKE = -2, 1                             # which word of a line is its "go" (second to last) and its "take it"


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 1: the jungle' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), SECTIONS[0][1])
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

ROLES = {"chant": "c", "shout": "o", "count": "n", "gap": "g", "break": "b", "shout2": "o", "count2": "n", "gap2": "g"}


def _slots() -> list[Slot]:
    """Every sung phrase, in the order of the lyrics page (which has no section headers: its lines are dealt out in
    order). Roles: c0-c5 the chant, o0/o1 the shouts, n0/n1 the counts, g0-g4 the gap bars, b0-b7 the break's call
    (even) and answer (odd)."""
    out, seen = [], {}
    for part, phrases in ONSETS.items():
        letter = ROLES[part]
        for n, beat, beats in phrases:
            k = seen.get(letter, 0)
            seen[letter] = k + 1
            out.append(Slot(n + beat / 4, beats, "line", ("song", 0), role=f"{letter}{k}"))
    return out


def lyrics_source() -> str:
    """The pasted lyrics page at music/brazil-lyrics.txt if it is there, else nothing."""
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
    """A word fit for the wall: capitals, no punctuation, two letters or more; None if there is none or it is one
    of the BLOCKED."""
    w = re.sub(r"[^A-Za-z0-9]", "", word or "")
    if len(w) < 2 or hashlib.md5(w.lower().encode()).hexdigest()[:8] in BLOCKED:
        return None
    return w.upper()


def key_word(text: str | None, n: int = -1) -> str | None:
    """Word n of a line (the last by default), clean, or None."""
    words = [w for w in re.split(r"[\s,\-\u2014]+", text or "") if re.sub(r"[^A-Za-z0-9]", "", w)]
    return clean(words[n]) if words and -len(words) <= n < len(words) else None


# --- pictures of this song's own, registered in the shared kit (shows/icons.py) for every show ------------------

_arc, _all = icons.arc, icons.arrange


def flag_diamond(k: int = 0) -> list:
    """A diamond laid on its side round a globe: 0 the diamond alone, 1 with the globe in it, 2 with a band of
    stars curving across the globe (the shape of a flag with a sky in it)."""
    out = [(0, [[-98, 0], [0, 64], [98, 0], [0, -64], [-98, 0]])]
    if k % 3 >= 1:
        out.append((1, _arc(0, 0, 40, 40, 90, 450, 12)))
    if k % 3 == 2:
        out.append((0, _arc(14, -70, 84, 76, 118, 62, 6)))
        out += [(0, [[x, y], [x + 1, y + 1]]) for x, y in ((-18, -24), (4, -28), (20, -16))]
    return out


def sugarloaf(k: int = 0) -> list:
    """A sugarloaf mountain over a bay, a little hill beside it and a cable car on the wire between their tops:
    0 the car leaving the little hill, 1 nearly at the summit."""
    t = (0.25, 0.75)[k % 2]
    x, y = -58 + 118 * t, -2 + 80 * t
    return [(1, [[-100, -64], [100, -64]]),
            (0, [[-100, -64], [-82, -24], [-60, -4], [-38, -10], [-22, -36], [-12, -64]]),
            (0, [[-6, -64], [16, -16], [32, 34], [46, 66], [60, 78], [76, 68], [86, 34], [94, -18], [100, -64]]),
            (1, [[-60, -2], [60, 78]]),
            (1, [[x, y], [x, y - 10], [x - 9, y - 10], [x - 9, y - 22], [x + 9, y - 22], [x + 9, y - 10], [x, y - 10]])]


def toucan(k: int = 0) -> list:
    """A toucan on a branch, its great beak out in front: 0 beak shut, 1 beak open, calling."""
    tip = 0 if k % 2 == 0 else 12
    body = [[-6, 44], [-30, 24], [-40, -8], [-34, -40], [-16, -58], [4, -50], [16, -20], [18, 14], [10, 36]]
    head = _arc(0, 46, 20, 20, 0, 360, 10)
    upper = [[18, 56], [52, 68 + tip], [86, 62 + tip], [100, 42 + tip]]
    lower = [[100, 42 + tip], [70, 30], [18, 36]] if k % 2 == 0 else [[96, 10], [64, 18], [18, 36]]
    return [(1, [[-100, -70], [100, -60]]), (0, body), (0, head), (1, upper), (1, lower),
            (0, [[-24, -50], [-48, -96]]), (0, [[-4, -56], [-2, -68]]), (1, _arc(4, 50, 4, 4, 0, 360, 5))]


def football(k: int = 0) -> list:
    """A football: 0 at rest, 1 the panels turned a fifth (it spins), 2 kicked: smaller, flying, with speed lines."""
    spin = 36 * (k % 3)
    r, x = (80, 0) if k % 3 < 2 else (56, 34)
    rim = lambda i, f: [x + f * r * math.cos(math.radians(90 + spin + 72 * i)), f * r * math.sin(math.radians(90 + spin + 72 * i))]
    pent = [rim(i, 0.38) for i in range(6)]
    out = [(0, _arc(x, 0, r, r, 0, 360, 16)), (1, pent)] + [(1, [pent[i], rim(i, 1.0)]) for i in range(5)]
    if k % 3 == 2:
        out += [(1, [[-30, y], [-96, y]]) for y in (-30, 0, 30)]
    return out


def samba_dancer(k: int = 0) -> list:
    """A carnival dancer in a tall headdress of feathers: 0 both arms up, 1 the hips swung out, one hand on a hip
    and the feathers tipped with them."""
    lean = (0, 14)[k % 2]
    fan = [(0, [[0, 54], [64 * math.cos(math.radians(a + lean)), 54 + 54 * math.sin(math.radians(a + lean))]]) for a in range(30, 151, 20)]
    head = (0, _arc(0, 40, 12, 12, 0, 360, 8))
    if k % 2 == 0:
        body = [(1, [[0, 28], [2, -22]]), (1, [[-46, 74], [-26, 36], [0, 24], [26, 36], [46, 74]]),
                (1, [[-22, -96], [-6, -50], [2, -22], [12, -54], [24, -96]]), (0, [[-28, -46], [-14, -20], [14, -20], [28, -46]])]
    else:
        body = [(1, [[0, 28], [16, -22]]), (1, [[-50, 70], [-26, 34], [0, 24], [20, 10], [28, -10], [16, -22]]),
                (1, [[-14, -96], [4, -52], [16, -22], [34, -56], [44, -96]]), (0, [[-6, -38], [6, -14], [30, -4], [46, -26]])]
    return [(role, [[x + lean * 0.2, y] for x, y in s]) for role, s in fan + [head]] + body


PICTURES = {
    "flag_diamond": icons.Icon(flag_diamond, 3, {6: 160}, "a diamond on its side, then a globe inside it, then a band of stars across the globe; spin it"),
    "sugarloaf": icons.Icon(sugarloaf, 2, {11: 60}, "a sugarloaf mountain over a bay, a cable car climbing the wire to its top"),
    "toucan": icons.Icon(toucan, 2, {8: 150}, "a toucan on a branch, beak shut, then open and calling; turn it like a coin"),
    "football": icons.Icon(football, 3, {6: 170}, "a football spinning (the panels turn a fifth a step), then kicked, flying with speed lines"),
    "samba_dancer": icons.Icon(samba_dancer, 2, {11: 150}, "a carnival dancer in a headdress of feathers: arms up, then hips swung out"),
}
icons.add(PICTURES, {"flag_diamond": (3, {"geometry", "party", "travel"}), "sugarloaf": (1, {"travel", "calm", "story"}),
                     "toucan": (2, {"animal", "story"}), "football": (3, {"sport", "party"}),
                     "samba_dancer": (4, {"party", "dance", "story"})})
MINE = tuple(PICTURES)
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def haze_drops(slug: str = "brazil") -> tuple[int, ...]:
    """The drops that get a haze sweep between their pictures: each one by a reproducible roll of the dice
    (random.Random seeded with the song and the drop's bar), one chance in three."""
    return tuple(n for n in DROPS if random.Random(f"{slug}:{n}").random() < HAZE_ODDS)


HAZE_DROPS = haze_drops()
SWEEPS = {27: ("haze:fan_swing", ("green", "yellow")), 35: ("haze:scissor_planes", ("yellow", "red", "white")),
          43: ("haze:liquid_sky", ("green", "cyan")), 71: ("haze:light_sheet_sweep", ("green", "yellow", "blue")),
          79: ("haze:beam_sweep", SIX[:3]), 87: ("haze:searchlights", SIX[3:])}

# The build's eight bars of haze (15-22): (look, what it does, its colours): the city at night from the hills.
HAZE_SECTION = (
    ("reel:one_beam", "one beam swinging over the city", None),
    ("haze:scanning_wall", "a wall of light scanning down the room", ("blue", "white")),
    ("haze:breathing_cone", "a cone of light breathing", ("cyan", "blue")),
    ("haze:laser_harp", "a harp of beams", ("blue", "cyan", "white")),
    ("haze:ladder_climb", "a ladder of beams climbing", ("cyan", "white")),
    ("haze:gateway", "a gateway of light swinging open", ("blue", "white")),
    ("haze:double_helix", "a double helix of beams sweeping across", ("blue", "cyan", "white")),
    ("haze:three_planes", "three planes of light turning, faster", ("white", "cyan", "blue")),
)


def tint(points: list[list[int]], colors: tuple) -> list[list[int]]:
    """A library look in this song's colours: its colours, in the order they first appear, become `colors`."""
    seen: list[int] = []
    for p in points:
        if p[2] and p[2] not in seen:
            seen.append(p[2])
    swap = {c: art.COLORS[colors[i % len(colors)]] for i, c in enumerate(seen)}
    return [[p[0], p[1], swap.get(p[2], 0), *p[3:]] for p in points]


def P(name: str, k: int = 0, colors: tuple = ("green", "yellow"), size: float = 200, x: float = 0, y: float = 0, **how) -> list[list[int]]:
    """Step k of a picture as points (this song's own are in the shared kit too)."""
    return icons.icon(name, k, colors, size, x, y, **how)


def R(name: str, k: int, size: float, **how) -> list[list[int]]:
    """A picture with every stroke in the next colour of the rainbow (only from the PEAK)."""
    return P(name, k, SIX, size, each=True, **how)


def sheet(path: str) -> str:
    """A contact sheet of this song's own pictures, every step, with its point count."""
    return icons.sheet(path, names=list(MINE))


def word(text: str, color: str, budget: int, height: float = 190, width: float = 300, x: float = 0, y: float = 0,
         font: str = FONT) -> list[list[int]]:
    """One word, big, in one colour (a laser colour or a scheme), with whatever points there is room for."""
    scheme = {"yellow": "gold", "purple": "violet"}.get(color, color)
    return art.shift(motion.lettering(text, font, scheme, height, budget=budget, width=width), dx=x, dy=y)


def digit(n: int, color: str, height: float = 260) -> list[list[int]]:
    """A counted number, big and cheap (Futural: it is sent in about a tenth of a second)."""
    return motion.lettering(str(n), "Futural", {"yellow": "gold", "purple": "violet"}.get(color, color), height, budget=12, width=120)


# --- the score --------------------------------------------------------------------------------------------------

SEND_GAP = motion.SEND_GAP
SLACK = 0.05                     # a frame is fitted to land this much early: at least a tenth of a second to spare


class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves. Every picture is ONE frame, whole on its
    moment (`pic`): nothing here is timed by blanked waits inside a frame, which the projector does not show on
    cue. A frame is thinned to the room the wire has since the cue before; one with no room at all is left out
    and noted in `missed`."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}
        self.missed: list[str] = []
        self.go = self.take = 0              # how many times the words for "go" and "take it" have been up

    def said(self, role: str) -> str | None:
        return self.slots[role].text

    def key(self, role: str, n: int) -> str | None:
        """Word n of the line sung at `role`, clean, or None (no lyrics page, or a word that stays off the wall)."""
        return key_word(self.said(role), n)

    def pic(self, n: float, beat: float, what: str, points, motion_, role: str | None = None, names: tuple = (),
            text: str | None = None, least: float = 0.7) -> show.Cue | None:
        """A picture (or a word) whole on bar n + beat, as one frame."""
        at = bar(n, beat)
        room = self.room(at - SLACK)
        if len(points) > room:
            if room < max(6, least * len(points)):
                self.missed.append(f"{where(at)}: {what} ({len(points)} points, room for {room})")
                return None
            points = art.fit_point_budget(points, room)
        return self.picture(what, [(at, points)], motion_, text=text, role=role, names=names)

    def look(self, n: float, beat: float, look_id: str, what: str, beats: float = 4.0, colors: tuple | None = None) -> show.Cue | None:
        """A look from the shared library (shows/library.py) on bar n + beat for `beats`: a Program list (seq:,
        prog:, reel: lists) only if it can be sent in time, a drawn frame (logo:, geo:, haze:) through `pic`, so it
        is thinned to the room like any picture, and recoloured into `colors` if given (`tint`). The cue carries the
        look's id as `look` (its own motion is left alone by `steady`)."""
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

    def after(self, n: float, label: str, specs, beats: float = 5, beat: float = 3) -> show.Cue | None:
        """Beams under the end of a picture bar: from beat 4 of bar n (a list needs three beats after a frame)."""
        return self.lit(n, label, specs, beats, beat=beat)

    def between(self, n: float, label: str, specs, label2: str | None = None, specs2=None, then: float = 1.5,
                sweep: tuple | None = None) -> None:
        """The five beats between two pictures two bars apart (on bars n and n + 2): one list from beat 4 of bar n,
        and the configuration changing again on beat `then` of bar n + 1 (the second pattern, or the first one
        mirrored and turned round). then=1.5 leaves the next picture two and a half beats to arrive; a richer one
        needs more (then=1: three beats). sweep: (haze look id, colours) to put a haze sweep, a drawn frame of a
        few long lines, in place of the second list (the drops that `haze_drops` picks)."""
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

    def hit(self, n: int, label: str, points, motion_, names: tuple = ()) -> show.Cue:
        """The downbeat a drop lands on, straight after a gap bar or a count: there is no time for a blackout cue,
        so the frame is dark first (up to DROP_DARK, a dark lead before a single shape is fine on the projector)
        and whole exactly on the downbeat. A look too big for the room it has is noted in `missed`."""
        room = self.room(bar(n))
        if room < 0.8 * len(points):
            self.missed.append(f"{where(bar(n))}: {label} ({len(points)} points, room for {room})")
        cue = self.slam(n, label, points, motion_, dark=DROP_DARK)
        cue.lands, cue.names = [(bar(n), len(cue.points) - 1, "whole")], names
        return cue

    def count(self, n: int, role: str, colors: tuple) -> None:
        """The count of bar n: each counted number its own small frame, complete as its word is heard (COUNT_BEATS,
        measured), placed back from the last one so each lands on its word or a little before it, never after
        (a number takes 0.13 s to send and the projector wants 0.35 s between commands, closer than the beats).
        The fourth word is the dark at the head of the drop's frame."""
        frames = [digit(i + 1, colors[i]) for i in range(len(COUNT_BEATS))]
        motions = [{11: 40}] * len(frames)        # a gentle wave, not the size pulse: they live half a second
        lands = [bar(n, b) for b in COUNT_BEATS]
        send = [show.build([show.frame(10.0, "", f, m)])[0].seconds for f, m in zip(frames, motions)]
        gap = show.COMMAND_GAP_SECONDS + show.MIN_SLACK_SECONDS + 0.01
        for i in range(len(frames) - 2, -1, -1):
            lands[i] = min(lands[i], lands[i + 1] - send[i + 1] - gap)
        for i, (at, points, motion_) in enumerate(zip(lands, frames, motions)):
            self._add(show.frame(at, f"The count: {i + 1} ({colors[i]})", points, motion_), text=str(i + 1), role=role,
                      names=("count",), lands=[(at, len(points) - 1, "whole")])

    def say(self, n: float, beat: float, role: str, index: int, what: str, treat, fallback) -> show.Cue | None:
        """Word `index` of the line sung at `role`, dressed by `treat(word, room)` -> (points, motion, how, names); or,
        with no lyrics page (or a word that stays off the wall), the `fallback`: (label, points, motion, names)."""
        said = self.key(role, index)
        dressed_ = treat(said, self.room(bar(n, beat) - SLACK)) if said else None
        if dressed_:
            points, motion_, how, names = dressed_
            return self.pic(n, beat, f"{what}: the line's word ({FONT}) {how}", points, motion_, role=role, text=said, names=names)
        label, points, motion_, names = fallback
        return self.pic(n, beat, label, points, motion_, role=role, names=names)


GO_LOOKS = (  # the word for "go", up to ten times, never the same: (colour, picture, its step, colours, size, x, y, word y, motion, how)
    ("yellow", "arrow", 0, ("green",), 70, 0, 190, -40, {11: 160}, "gold, an arrow flying over it"),
    ("green", "runner", 1, ("yellow", "white"), 80, 0, 180, -50, {11: 120}, "green, a runner going over it"),
    ("white", "airliner", 0, ("green",), 80, 0, 190, -40, {11: 170}, "white, a jet going over it"),
    ("yellow", "race_car", 1, ("green", "white"), 70, 0, -190, 40, {11: 150}, "gold, a race car flat out under it"),
    ("green", "rocket", 0, ("yellow", "white"), 80, -230, 0, 0, {11: 160}, "green, a rocket beside it"),
    ("white", "birds", 1, ("green", "yellow"), 70, 0, 190, -40, {11: 100}, "white, the birds taking off over it"),
    ("cyan", "wave", 1, ("cyan", "white"), 70, 0, -200, 40, {11: 150}, "cyan, a surfer's wave rolling under it"),
    ("yellow", "surfer", 1, ("cyan", "white"), 80, 0, 180, -60, {11: 130}, "gold, a surfer going over it"),
    ("cyan", "football", 2, ("yellow", "white"), 70, 0, 190, -40, {11: 170}, "cyan, a football kicked over it"),
    ("yellow", "sun", 0, ("yellow", "white"), 70, 0, 190, -50, {11: 140}, "gold, the sun over it"),
)
TAKE_LOOKS = (  # the word for "take it", five times: the hand held out, never the same way
    ("yellow", "hand", 0, ("white", "yellow"), 80, 0, 190, -60, {11: 150}, "gold under a hand held out"),
    ("red", "hand_drum", 1, ("yellow", "red"), 80, 0, 190, -70, {11: 160}, "red under a hand striking a drum"),
    ("cyan", "hand", 1, ("green", "cyan"), 80, 0, 190, -60, {11: 170}, "cyan under a hand thrown up"),
    ("white", "megaphone", 1, ("green", "blue"), 80, 0, 190, -60, {11: 150}, "white under the megaphone, shouting"),
    ("rainbow", "hands", 0, SIX, 80, 0, 190, -60, {11: 200}, "every colour under two hands thrown up"),
)


def dressed(looks: tuple, k: int):
    """Treatment k of a recurring word: a function (word, room) -> (points, motion, how, names). The word is one
    clean copy in the show's font in one colour (a rainbow only where the PEAK allows it, one colour a letter
    being a no in a serif font: it goes white with rainbow rays instead), with its picture beside it."""
    colour, name, step, colours, size, x, y, wy, motion_, how = looks[k % len(looks)]

    def treat(said: str, room: int):
        need = motion.cost(said, FONT)
        pic = P(name, step, colours, size, x=x, y=y, each=colour == "rainbow")
        if room - len(pic) < need:
            return None                       # no room for both: the picture goes up alone (the `fallback`)
        letters = word(said, "white" if colour == "rainbow" else colour, min(room - len(pic), 110), 190, 300, y=wy)
        spare = room - len(letters) - len(pic)
        rays = motion.rays_round(6, "red", 300, 335) if colour == "rainbow" and spare >= 12 else []
        return letters + pic + rays, motion_, how, (name,)
    return treat


# --- the song ---------------------------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """Bars 0-6: night, blue and white. The projector's own world map; a jet flying in over the night sea under the
    moon; one beam swinging; the motif far off, small, blue and empty; the A-Knot drawing itself in."""
    s.dark(0.2, "dark")
    s.look(0, 0, "prog:animation_a:1", "Intro: the world, turning (the projector's own world map)", 12)
    s.pic(3, 0, "Intro: a jet flying in over the night sea, under the moon",
          P("airliner", 0, ("white", "blue"), 130, x=-60, y=40) + P("moon", 0, ("blue", "white"), 70, x=200, y=210) + motion.sheets((-250,), "blue"),
          {9: 150, 11: 60}, names=("airliner", "moon"))
    s.look(3, 3, "geo:lissajous_3_2", "Intro: a lissajous figure weaving, blue and white", 3, colors=("blue", "white"))
    s.pic(4, 2, "Intro: THE MOTIF far off: a small blue diamond, empty, turning in a ring of white rays",
          P("flag_diamond", 0, ("blue",), 110) + motion.rays_round(8, "white", 220, 320), {6: 140, 11: 60}, names=("flag_diamond",))
    s.pic(5, 2, "Intro: the A-Knot drawing itself in, like a landing light", brand.knot_partial(0.5, "white"), {11: 60}, names=("knot",))
    s.look(6, 1, "logo:knot", "Intro: the A-Knot, whole, turning like a coin", 3)


def _chant(s: Score) -> None:
    """Bars 7-14: the chant, green and gold (arrival). Every line gets a picture on its first shout and the word for
    "go" on the beat it is sung (beat 3 and a half), each time with something going beside it."""
    first = (  # the picture on each line's first shout
        ("Chant, line 1: the sugarloaf and its cable car: we've arrived", P("sugarloaf", 0, ("green", "yellow"), 250), {11: 70}, ("sugarloaf",)),
        ("Chant, line 2: the MC's megaphone, shouting", P("megaphone", 1, ("yellow", "green"), 220), {11: 160}, ("megaphone",)),
        ("Chant, line 3: a palm, swaying", P("palm", 0, ("green", "yellow"), 240), {11: 150}, ("palm",)),
        ("Chant, line 4: the sound system, throwing rings", P("speaker", 3, ("yellow", "green"), 220), {11: 150}, ("speaker",)),
        ("Chant, line 5: a dancer jumping", P("dancer", 3, ("green", "yellow"), 240), {11: 160}, ("dancer",)),
        ("Chant, line 6: parrots flying in", P("birds", 0, ("green", "yellow"), 240), {11: 140}, ("birds",)),
    )
    for i, (n, beat, _) in enumerate(ONSETS["chant"]):
        what, points, motion_, names = first[i]
        s.pic(n, beat, what, points, motion_, role=f"c{i}", names=names)
        if i < 5:
            colour, name, step, colours, size, *_ = GO_LOOKS[s.go % len(GO_LOOKS)]
            s.say(n, 2.5, f"c{i}", GO, f"Chant, line {i + 1}", dressed(GO_LOOKS, s.go),
                  (f"Chant, line {i + 1}: {GO_LOOKS[s.go][-1].split(', ', 1)[1].replace(' it', ' the wall')}",
                   P(name, step, colours, size * 2.6), {11: 150}, (name,)))
            s.go += 1
    s.look(13, 0, "logo:knot_viewfinder", "Chant: the A-Knot in a viewfinder: the holiday snap", colors=("white", "green"))
    s.after(13, "Chant: a fan building, green and gold", "seq:fan_build", 5)


def _haze(s: Score) -> None:
    """Bars 15-22: the build, the city at night from the hills: blue, cyan and white. No picture for eight bars:
    long lines in the air, one look a bar, slow to medium, climbing to the shout."""
    for n, (look_id, what, hue) in enumerate(HAZE_SECTION, start=HAZE_BARS[0]):
        s.look(n, 0, look_id, f"Build, in the haze: {what}", 4, colors=hue)


def _shout(s: Score, n: int, role: str) -> None:
    """Bars n to n + 2: twelve shouts, one a beat, gold and white: the MC's megaphone throwing its sound on the first;
    then a flash of beams on every shout, one more beam each time; then a riser, faster and faster; then the count
    (bar n + 3) and the drop."""
    s.pic(n, 0, "The shout: the megaphone throwing its sound, gold rays round it",
          P("megaphone", 1, ("yellow", "white"), 200) + motion.rays_round(10, "white", 250, 330), {11: 160}, role=role, names=("megaphone",))
    stars = (motion.STAR4, motion.STAR5, motion.STAR7, motion.STAR8, motion.STAR12)
    flashes = [x for i in range(5) for x in (spec(stars[i], color=(GOLD, WHITE)[i % 2], rotate=200, zoom=200), motion.OFF)]
    s.lit(n, "The shout: a flash on every shout, one more beam each time, gold and white", flashes, 5, beat=3)
    s.rise(n + 2, "Riser: the star strobing, faster and faster, gold and white",
           lambda i: spec(motion.STAR12, color=(GOLD, WHITE)[i % 2], rotate=(64 - 6 * i) % 65, zoom=225), 4, 0.25, 0.1)


def _drop1(s: Score) -> None:
    """Bars 26-50: the count, then drop 1, carnival: green, gold and white to 33; gold, red and white (the heat) to
    41; green, cyan and white (the jungle) to 49; the gap bars between give the word for "take it"."""
    m = motion
    s.count(26, "n0", ("green", "yellow", "blue"))
    s.hit(27, "DROP 1: sixteen beams, green, gold and white, spinning", m.radial(16, ("green", "yellow", "white")), {6: 220})
    s.pic(27, 2.5, "Drop 1: THE MOTIF, green and gold, its globe in it, in twenty beams",
          P("flag_diamond", 1, ("yellow", "green"), 200) + m.radial(20, ("green", "white"), 335, 250), {6: 200}, names=("flag_diamond",))
    s.lit(28, "Drop 1: the square dance, green and gold", "seq:square_dance", 2.5, beat=1.5)
    s.pic(29, 0, "Drop 1: a carnival dancer in a headdress of feathers, arms up", P("samba_dancer", 0, ("yellow", "green"), 280),
          {11: 150}, names=("samba_dancer",))
    s.between(29, "Drop 1: fans thrown side to side, green and gold", busy(m.fan_scan(GREEN, GOLD, 2), "twist")[:12],
              sweep=SWEEPS[27] if 27 in HAZE_DROPS else None)
    s.pic(31, 0, "Drop 1: the drums: a hand striking, in a ring of rays", P("hand_drum", 1, ("white", "yellow"), 220) + m.rays_round(10, "green", 260, 335),
          {11: 150}, names=("hand_drum",))
    s.between(31, "Drop 1: pinwheels, green and white", busy(m.pinwheel(GREEN, WHITE, 1))[:12], "Drop 1: a cross turning into a star", "seq:cross_to_star")
    s.lit(33, "Drop 1: the star strobing into the gap, gold and white", m.strobe(m.star_strobe(GOLD, WHITE, 1))[:12], 4)
    _gap(s, 34, "g0")

    # 35-41: the heat: gold, red, white
    s.hit(35, "Drop 1 again: sixteen beams, gold, red and white", m.radial(16, ("yellow", "red", "white")), {6: 225})
    s.pic(35, 2.5, "Drop 1: a carnival mask, laughing, turning like a coin", P("mask", 0, ("yellow", "red"), 230), {8: 170}, names=("mask",))
    s.lit(36, "Drop 1: volleys of gold beams", "seq:volley_gold", 2.5, beat=1.5)
    s.pic(37, 0, "Drop 1: the dancer, hips swung out, red and gold", P("samba_dancer", 1, ("red", "yellow"), 280), {11: 180}, names=("samba_dancer",))
    s.between(37, "Drop 1: the scissor, gold and red", busy(m.scissor(GOLD, RED, 1), "twist")[:12], "Drop 1: orbits, gold and red", busy(m.orbit(GOLD, RED, 1), "twist")[:12], then=1.0)
    s.look(39, 0, "logo:knot_echo", "Drop 1: the A-Knot printed twice, gold and red", colors=("red", "yellow"))
    s.between(39, "Drop 1: rings rushing out, red and gold", busy(m.tunnel(RED, GOLD, 1), "twist")[:12],
              sweep=SWEEPS[35] if 35 in HAZE_DROPS else None)
    s.lit(41, "Drop 1: four stars chasing into the gap, gold and red", busy(m.star_chase(GOLD, RED, 1))[:12], 4)
    _gap(s, 42, "g1")

    # 43-49: the jungle: green, cyan, white
    s.hit(43, "Drop 1, the turn: sixteen beams, green, cyan and white", m.radial(16, ("green", "cyan", "white")), {6: 215})
    s.pic(43, 2.5, "Drop 1: a toucan on its branch, turning", P("toucan", 0, ("green", "cyan"), 260), {8: 160}, names=("toucan",))
    s.lit(44, "Drop 1: the lattice chase, green and cyan", busy(m.lattice(GREEN, CYAN, 1))[:10], 2.5, beat=1.5)
    s.look(45, 0, "prog:animation_a:10", "Drop 1: a parrot flying through the jungle (the projector's own)", 8)
    s.pic(47, 0, "Drop 1: the toucan calls, beak open", P("toucan", 1, ("white", "green"), 270), {7: 160}, names=("toucan",))
    s.between(47, "Drop 1: the weave, green and white", busy(m.weave(GREEN, WHITE, 1), "flip")[:12], then=1.0,
              sweep=SWEEPS[43] if 43 in HAZE_DROPS else None)
    s.lit(49, "Drop 1: the star strobing into the gap, green and white", m.strobe(m.star_strobe(GREEN, WHITE, 0))[:12], 4)


def _gap(s: Score, n: int, role: str) -> None:
    """A gap bar: the music drops out and the chant comes once: the word for "take it" (the line's second word)
    with a hand held out, on its first shout; the dark at the head of the next drop's frame."""
    k = s.take
    _, name, step, colours, size, *_ = TAKE_LOOKS[k]
    s.say(n, 0, role, TAKE, f"Gap, the chant", dressed(TAKE_LOOKS, k),
          (f"Gap, the chant: {TAKE_LOOKS[k][-1].split(' under ', 1)[1]}", P(name, step, colours if k < 4 or n >= PEAK else colours[:3], 250),
           {11: 160}, (name,)))
    s.take += 1


def _break(s: Score) -> None:
    """Bars 50-58: the beach, cyan and gold. The gap at 50 brings the sun up over the sea; then the call (odd bars)
    gets a picture of the beach, the answer (even bars, from beat 3.5) the word for "go" with something going."""
    m = motion
    s.look(50, 0, "logo:knot_halo", "The gap: the A-Knot comes up like the sun, radiating gold", colors=("white", "yellow"))
    calls = (
        ("Break, the call: a palm on the beach, the sun behind it", P("palm", 1, ("green", "yellow"), 230) + P("sun", 0, ("yellow",), 70, x=190, y=170),
         {11: 150}, ("palm", "sun")),
        ("Break, the call: sunglasses, a glint across them", P("sunglasses", 1, ("cyan", "white"), 230), {11: 150}, ("sunglasses",)),
        ("Break, the call: the palm swaying the other way", P("palm", 0, ("yellow", "cyan"), 240), {11: 170}, ("palm",)),
        ("Break, the call: birds over the sea", P("birds", 1, ("cyan", "yellow"), 240), {11: 140}, ("birds",)),
    )
    beams = (("Break: a lissajous of light, cyan and gold", "seq:liquid_sky"),
             ("Break: a moire of light flipping, cyan and white", "geo:moire_flip"),
             ("Break: the pulse grid", "seq:pulse_grid"),
             ("Break: a rose of light tumbling, gold and cyan", "geo:rose_5"))
    for i, (n, beat, _) in enumerate(ONSETS["break"]):
        if i % 2 == 0:
            what, points, motion_, names = calls[i // 2]
            s.pic(n, beat, what, points, motion_, role=f"b{i}", names=names)
            what, look = beams[i // 2]
            if look.startswith("geo:"):
                s.look(n, 3, look, what, 3.5, colors=("cyan", "yellow"))
            else:
                s.after(n, what, look, 3.5)
        else:
            _, name, step, colours, size, *_ = GO_LOOKS[s.go % len(GO_LOOKS)]
            s.say(n, beat, f"b{i}", GO, "Break, the answer", dressed(GO_LOOKS, s.go),
                  (f"Break, the answer: {GO_LOOKS[s.go][-1].split(', ', 1)[1].replace(' it', ' the wall')}",
                   P(name, step, colours, size * 2.6), {11: 150}, (name,)))
            s.go += 1


def _build2(s: Score) -> None:
    """Bars 59-69: the match, green and white, building by addition: a football on the centre spot, the A-Knot as
    a badge, the ball kicked, the motif big and spinning with its band of stars; then the shout and its riser."""
    m = motion
    s.lit(59, "Build 2: the fan building, green and white", "seq:fan_build", 6.5, beat=1.5)
    s.pic(61, 0, "Build 2: the football on the centre spot, spinning, under a pitch line",
          P("football", 0, ("white", "green"), 200) + m.sheets((-290,), "green"), {6: 160}, names=("football",))
    s.after(61, "Build 2: steps and zigzags running, green and white", m.ladder(GREEN, WHITE, 1)[:8], 3)
    s.look(62, 2, "logo:knot_badge", "Build 2: the A-Knot as a club badge, turning", colors=("green", "white"))
    s.lit(63, "Build 2: gates rushing past, green and white", busy(m.gate_rush(GREEN, WHITE, 1))[:12], 3, beat=1)
    s.pic(64, 0, "Build 2: the ball kicked, flying", P("football", 2, ("white", "green"), 250), {11: 160}, names=("football",))
    s.after(64, "Build 2: a spirograph of light, green", m.spiral(GREEN, 1)[:8], 3)
    s.pic(65, 2, "Build 2: THE MOTIF, big, spinning, its band of stars across the globe, in rays",
          P("flag_diamond", 2, ("green", "white"), 260) + m.rays_round(12, "white", 280, 335), {6: 210}, names=("flag_diamond",))
    s.lit(66, "Build 2: the star strobing, green and white", m.strobe(m.star_strobe(GREEN, WHITE, 1))[:12], 3, beat=1)
    _shout(s, 67, "o1")


def knot_in_diamond() -> list[list[int]]:
    """The motif with the A-Knot for its globe: a gold diamond round the mark in blue, in a ring of green beams."""
    return (P("flag_diamond", 0, ("yellow",), 230) + brand.knot("blue", size=170, budget=44) +
            motion.radial(12, ("green",), 335, 255))


def _drop2(s: Score) -> None:
    """Bars 70-94: the count, then drop 2: the flag (green, gold, blue) to 77; THE RAINBOW from 79: the motif in
    every colour, the toucan, the A-Knots, fireworks over the sugarloaf; the last gap at 94."""
    m, r = motion, motion.rainbow
    s.count(70, "n1", ("green", "yellow", "blue"))
    s.hit(71, "DROP 2: sixteen beams, green, gold and blue, spinning", m.radial(16, ("green", "yellow", "blue")), {6: 225})
    s.pic(71, 2.5, "Drop 2: THE MOTIF, the A-Knot for its globe: a gold diamond round the mark in blue, in green beams",
          knot_in_diamond(), {6: 180}, names=("flag_diamond", "knot"))
    s.lit(72, "Drop 2: stars doubling, green and gold", "reel:star_double", 2.5, beat=1.5)
    s.pic(73, 0, "Drop 2: carnival dancers in feathers, side by side",
          P("samba_dancer", 0, ("yellow", "green"), 220, x=-150) + P("samba_dancer", 1, ("blue", "green"), 220, x=150),
          {11: 180}, names=("samba_dancer",))
    s.between(73, "Drop 2: the cross clicking round, green and blue", busy(m.cross_click(GREEN, BLUE, 1))[:12],
              "Drop 2: fans thrown side to side, gold and blue", m.fan_scan(GOLD, BLUE, 1)[:8],
              sweep=SWEEPS[71] if 71 in HAZE_DROPS else None)
    s.look(75, 0, "prog:animation_b:3", "Drop 2: the dancer in green (the projector's own)", 8)
    s.lit(77, "Drop 2: four stars chasing into the gap, gold and green", busy(m.star_chase(GOLD, GREEN, 0), "twist")[:12], 4)
    _gap(s, 78, "g2")

    # 79-93: the rainbow
    s.hit(79, "DROP 2, THE RAINBOW AT LAST: sixteen beams in every colour", m.radial(16, SIX), {6: 230})
    s.pic(79, 2.5, "Rainbow: THE MOTIF in every colour, in twenty beams", R("flag_diamond", 2, 200) + m.radial(20, SIX, 335, 250),
          {6: 220}, names=("flag_diamond",))
    s.lit(80, "Rainbow: the lattice in every colour", busy(r(m.lattice, 0))[:12], 2.5, beat=1.5)
    s.pic(81, 0, "Rainbow: the toucan in every colour, calling", R("toucan", 1, 280), {8: 170}, names=("toucan",))
    s.between(81, "Rainbow: the rainbow fan", "reel:rainbow_fan", "Rainbow: curtains of beams in every colour",
              busy(r(m.curtain, 1), "flip")[:12], then=1.0, sweep=SWEEPS[79] if 79 in HAZE_DROPS else None)
    s.look(83, 0, "logo:knot_pair", "Rainbow: two A-Knots scrolling past, every colour", colors=("red", "yellow", "green", "cyan"))
    s.between(83, "Rainbow: pinwheels in every colour", busy(r(m.pinwheel, 1))[:12], "Rainbow: colour cuts", m.burst(RAINBOW, 1)[:8])
    s.lit(85, "Rainbow: starbursts strobing into the gap", m.strobe(m.burst(RAINBOW, 2))[:12], 4)
    _gap(s, 86, "g3")
    s.hit(87, "Drop 2, the last time round: sixteen beams in every colour", m.radial(16, SIX[::-1]), {6: 235})
    s.pic(87, 2.5, "Rainbow: the dancer in every colour, hips swung", R("samba_dancer", 1, 280), {11: 200}, names=("samba_dancer",))
    s.lit(88, "Rainbow: fireworks", "seq:firework", 2.5, beat=1.5)
    s.pic(89, 0, "Rainbow: fireworks over the sugarloaf", R("sugarloaf", 1, 220, y=-60) + R("sparkles", 0, 90, y=220),
          {11: 160}, names=("sugarloaf", "sparkles"))
    s.between(89, "Rainbow: rings rushing out in every colour", busy(r(m.tunnel, 1), "twist")[:12], "Rainbow: volleys",
              "seq:volley_cool", then=1.0, sweep=SWEEPS[87] if 87 in HAZE_DROPS else None)
    s.look(91, 0, "geo:star_9_4", "Rainbow: a nine-point star tumbling", 4, colors=("red", "yellow", "green", "blue"))
    s.after(91, "Rainbow: the star chase in every colour", busy(r(m.star_chase, 0))[:12], 5)
    s.lit(93, "Rainbow: the star strobing in every colour, into the last gap", m.strobe(r(m.star_strobe, 1))[:12], 4)
    _gap(s, 94, "g4")


def credit_fans(colors: tuple) -> list[list[int]]:
    """The beams round a credit: fans from the two bottom corners crossing under the name, swaying with it."""
    return motion.corner_fans(CREDIT_FANS, colors, CREDIT_REACH, bottom=True)


def _outro(s: Score) -> None:
    """Bars 95-102: the outro answers the intro: the sun sets behind the sugarloaf, red and gold; the jet climbs
    away; then the credits, gold and white, each two bars in fans of beams; dark before the pad runs out."""
    m = motion
    s.pic(95, 0, "Outro: the sun setting behind the sugarloaf", P("sugarloaf", 1, ("red", "yellow"), 230, y=-50) +
          P("sunset", 1, ("yellow", "red"), 110, x=120, y=170), {11: 90}, names=("sugarloaf", "sunset"))
    s.after(95, "Outro: petals of light opening, red and gold", busy(m.bloom(RED, GOLD, 1))[:12], 3)
    s.pic(96, 2, "Outro: the jet climbing away over the sea, the first stars out",
          P("airliner", 1, ("white", "yellow"), 140, x=-40, y=60) + P("sunset", 3, ("red", "yellow"), 100, x=170, y=-170),
          {9: 140, 11: 60}, names=("airliner", "sunset"))
    s.pic(98, 0, f"Credit: '{CREDITS[0]}', gold and white, in fans of beams ({FONT})",
          word(CREDITS[0], "yellow", CREDIT_BUDGET, 140, 330, y=225) + credit_fans(("yellow", "white")),
          CREDIT_MOTION, text=CREDITS[0], least=0.5)
    s.pic(100, 0, f"The title: '{WORD}', white over a gold horizon, in fans of beams ({FONT})",
          word(WORD, "white", CREDIT_BUDGET, 120, 330, y=210) + credit_fans(("yellow", "red")),
          CREDIT_MOTION, text=WORD, least=0.5)
    s.dark(bar(102, 2), "end")


def steady(built: list[show.Cue]) -> None:
    """Two passes over the built frames.

    1. Take the size pulse (cnf 5) off every frame that is replaced within a bar and a half: on the real laser a
       short-lived frame is caught mid-pulse, as a dot.
    2. Nothing sits still. A picture that does not already spin, turn or scroll is kept moving: in the drops it
       turns like a coin (sideways and over the top in turn); elsewhere it sways (a warp of at least WARP_FLOOR).
       Words never turn (they must stay readable): they sway harder in the drops instead."""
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


SCORE = (_intro, _chant, _haze, lambda s: _shout(s, 23, "o0"), _drop1, _break, _build2, _drop2, _outro)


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
        print(sheet(arg or "previews/brazil-icons.png"))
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
