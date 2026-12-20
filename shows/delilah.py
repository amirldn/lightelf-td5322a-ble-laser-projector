"""Delilah (pull me out of this), Fred again.. & Delilah Montagu: a laser show scored to the song, bar by bar.

The song itself is NOT in the repo (buy it; put the MP3 at music/delilah.mp3, which git ignores), and neither are
its words (a pasted lyrics page at music/delilah-lyrics.txt, also ignored: see shows/lyrics.py). What is here is the
show, written against a beat grid measured from the track: 134.0 BPM, the first downbeat at 1.554 s, so bar n
starts at 1.554 + 1.7911 n seconds. The grid lands within ~10 ms of the kick at every drop.

This is the third version, and it is led by pictures (the second, led by text, is the tag show-delilah-v2).

  * One world, one character. A line figure (shows/illustrate.py) lives the song: curled up in a cage on a bad
    night; a rope and then a hand come down and it is pulled out of a hole, a step higher every time the hook or
    the refrain comes round; a jagged line settles into a slow swell as it is calmed; the music takes it (a heart
    opens into a speaker and bursts into a sun); two beams reach across the wall and become two hands that touch;
    speech bubbles answer each other; a box turns into a door and the door into open sky; and at the last drop it
    dances, first alone, then as a couple, then the camera pulls back to a whole dance floor. Each act has its
    colours: red and violet for the cage, blue and cyan for the rescue, violet and magenta when the music
    arrives, gold for touch and talk, the whole rainbow only at THE drop (bar 107).
  * Pictures on the words. Every sung line gets its picture WHOLE on the wall as the line starts, and the thing
    its key word names as that word is sung (`python -m shows.delilah --pictures` lists every one and how near
    its word it lands). The words themselves shrink to a key word inside the picture (riding the wave, bent over
    the speaker, in a speech bubble), read from the lyrics file at run time; the title hook is written out, a
    different way each time, because it is the title.
  * Moves, not stickers: metamorphoses in keyframes with matched points under a firmware spin (tangle, rope,
    hand; heart, speaker, sun; box, door, sun), camera moves (an orbit round the cage, a flight down a tunnel, the
    pull back to the floor), a crouch before the jump, and a word that bursts into sparks.
  * The beams are the reel's (shows/motion.py): nothing holds still, a new configuration every half bar to a bar
    in the drops, risers that accelerate into black and the first stroke or fan on the downbeat. The
    hook before a drop lands as it is sung (its first words as the singer starts, the last on its word) and the
    blackout there is the short one.

Where the voice is was measured on the song (the harmonic part, 350-2500 Hz, per eighth of a beat, and the
formant bands for the bridge), not guessed from its structure: see ONSETS. The refrain is one line a bar starting
0.15 of a beat after the bar line; its key word is taken to start on beat 2 (a consonant burst at 1.75 and a
vowel from 2.0: good to about a quarter of a beat). The bridge's two short lines alternate every two bars from
bar 69, at beat 1.375, their last word at 2.25. The lines over the riser (bars 55-58) and the asides are the
least sure.
"""

from __future__ import annotations

from pathlib import Path

from lightelf import art, show

from . import brand, icons, motion, settings
from . import illustrate as il
from .lyrics import Slot, assign, parse_lyrics
from .motion import (BLUE, CYAN, GOLD, MAGENTA, OWN, RAINBOW, RED, VIOLET, WHITE, WIRE, busy, spec)

TITLE = "Delilah (pull me out of this)"
ARTIST = "Fred again.."
CREDITS = ("FRED AGAIN..", "DELILAH MONTAGU")     # the producer and the voice: the outro thanks them
AUDIO = "music/delilah.mp3"
LYRICS_FILE = Path(__file__).resolve().parent.parent / "music" / "delilah-lyrics.txt"
DURATION = 250.7

BPM = 133.996
BEAT = 60 / BPM
BAR = 4 * BEAT
BAR0 = 0.211 + 3 * BEAT          # the first downbeat (the grid's beat 3)
G = motion.Grid(BPM)

SECTIONS = [  # (first bar, name), for the video caption and the notes
    (-1, "intro: the cage"), (19, "drop 1: pulled out"), (35, "refrain: calm"), (43, "drop 2: the music"), (55, "riser"),
    (59, "drop 3"), (67, "the breath"), (69, "touch, talk"), (89, "the floor"), (92, "refrain: the way out"),
    (99, "tension"), (107, "THE drop"), (121, "break"), (123, "last push"), (131, "outro")]
DROPS = (19, 27, 43, 107, 123)              # bars whose downbeat lands out of a blackout cue
HOOKED = (19, 43, 107)                      # the drops the hook is sung into
BLACKOUT = 1.05                             # room to load a fan sweep in the dark
HOOK_BLACKOUT = 0.54                        # before a drop the hook is sung into: its last word lands two beats
                                            # before the drop and is held, so it keeps the wall until the last moment

HOOK = "PULL ME OUT OF THIS"
OWN_WORDS = ("DELILAH", "PULL", "ME", "OUT", "OF", "THIS", "NYE", "2027")   # plus the party name and CREDITS

# Where the voice is, measured on the song: (bar, beat).
ON, KEY = 0.15, 2.0                         # the refrain: the line starts, and its key word (beats into its bar)
SAID, LAST = 1.375, 2.25                    # the bridge's short lines: the line starts, and its last word
ONSETS = {
    "intro": [(-1, 1.0), (-1, 3.1), (0, 2.0)],            # three lines; the first ends on its key word about (-1, 2.2)
    "hooks": {2: 0.1, 18: 0.0, 26: 0.0, 42: 0.25, 50: 0.25, 106: 0.0, 122: 0.0},     # bar: the beat the hook starts on
    "asides": {"hey": (3, 2.5), "laugh 0": (4, 1.0), "woo": (41, 3.25), "gasp 0": (58, 2.0), "gasp 1": (70, 1.625),
               "knew": (72, 2.5), "danced": (74, 1.5), "laugh 1": (77, 3.0), "play": (105, 2.75)},
    "music": [(55, 0.0), (55, 1.25), (55, 2.5)],          # the key word of the riser's first line, three times
    "faster": [(56, 0.1), (56, 2.0)],                     # its second line, and that line's last word
    "touch": (69, 73, 77, 81, 85),                        # bars: the bridge's first line (at SAID, its last word at LAST)
    "talk": (71, 75, 79, 83),                             # bars: its second line
}
HOOK_LAST = 1.75                            # the hook's last word, beats after the bar line (a quarter beat ahead of it)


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
    """Every vocal phrase in the song, in order, each with a role the score finds it by. The hooks have the
    title's words; the rest wait for the lyrics file (only key words of theirs are ever shown)."""
    S = Slot
    at = lambda place: place[0] + place[1] / 4
    hook = lambda n: n + ONSETS["hooks"][n] / 4
    aside = lambda name, section: S(at(ONSETS["asides"][name]), 2, "adlib", section, role=name)
    return [
        *[S(at(p), 3, "line", ("intro", 0), role=f"intro {k}") for k, p in enumerate(ONSETS["intro"])],
        S(hook(2), 3, "hook", ("intro", 0), HOOK, role="hook 1"), aside("hey", ("intro", 0)), aside("laugh 0", ("intro", 0)),
        S(hook(18), 3, "hook", ("pre-drop", 0), HOOK, role="hook 2"),
        S(hook(26), 3, "hook", ("drop", 0), HOOK, role="hook 3"),
        *[S(35 + k + ON / 4, 2.7, "line", ("refrain", 0), role=f"refrain {k}") for k in range(7)],
        aside("woo", ("drop", 1)),
        S(hook(42), 3, "hook", ("pre-drop", 1), HOOK, role="hook 4"),
        S(hook(50), 3, "hook", ("drop", 1), HOOK, role="hook 5"),
        S(at(ONSETS["music"][0]), 3.5, "line", ("drop", 1), role="music"), S(at(ONSETS["faster"][0]), 3, "line", ("drop", 1), role="faster"),
        aside("gasp 0", ("drop", 1)),
        # the bridge's two lines alternate every two bars for longer than a lyrics page writes out: nine times
        *[S(n + SAID / 4, 1.5, "line", ("bridge", 0), role=f"touch {k}") for k, n in enumerate(ONSETS["touch"])],
        *[S(n + SAID / 4, 1.5, "line", ("bridge", 0), role=f"talk {k}") for k, n in enumerate(ONSETS["talk"])],
        *[aside(name, ("bridge", 0)) for name in ("gasp 1", "knew", "danced", "laugh 1")],
        *[S(92 + k + ON / 4, 2.7, "line", ("refrain", 1), role=f"again {k}") for k in range(7)],
        *[S(99 + k + ON / 4, 2.7, "line", ("pre-drop", 2), role=f"rise {k}") for k in range(7)],
        aside("play", ("pre-drop", 2)),
        S(hook(106), 3, "hook", ("pre-drop", 2), HOOK, role="hook 8"),
    ]


def lyrics_source() -> str:
    """Your lines: settings.DELILAH_LYRICS, else music/delilah-lyrics.txt if it is there, else nothing."""
    if settings.DELILAH_LYRICS.strip():
        return settings.DELILAH_LYRICS
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out = sorted(_slots(), key=lambda s: s.bar)
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics)
    return out, assign(out, sections, pinned, HOOK)


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar, beat and time each phrase is sung at. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'phrase':10} {'bar:beat':>9}  {'time':>6}  {'section':11} {'kind':6} {'whose':5}  " + ("words" if words else "letters")]
    for s in table:
        n, beat = int(s.bar // 1), (s.bar % 1) * 4
        t = bar(s.bar)
        rows.append(f"  {s.role:10} {n:5d}:{beat:4.2f}  {int(t // 60)}:{t % 60:04.1f}  {s.section[0] + ' ' + str(s.section[1] + 1):11} {s.kind:6} "
                    f"{'yours' if s.yours else 'ours' if s.text else '-':5}  {(s.text if words else len(s.text)) if s.text else '(pictures only)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- drawing: the kit's pictures, and words that are part of them -------------------------------------------------

P, F = icons.icon, icons.pose
SIX = ("red", "yellow", "green", "cyan", "blue", "purple")


def key_word(text: str | None, n: int = -1, least: int = 1) -> str | None:
    """Word n of a line (the last by default) without its punctuation, in capitals, or None (also when the line
    has fewer than `least` words: then it is not the line this place was scored for)."""
    words = [w.strip(",.?!'\"") for w in (text or "").split()]
    return words[n].upper() if len(words) >= max(least, n + 1 if n >= 0 else 1) and words[n].strip(",.?!'\"") else None


def word(text: str, scheme: str, budget: int, height: float = 170, width: float = 300, x: float = 0, y: float = 0,
         font: str = "Futural") -> list[list[int]]:
    """One word, big, with whatever points there is room for."""
    return art.shift(motion.lettering(text, font, scheme, height, budget=max(8, budget), width=width), dx=x, dy=y)


def knot(budget: int = 60, size: int = 300, y: int = 40):
    """The A-Knot, white and upright (the brand's rule)."""
    return brand.knot("white", size=size, y=y, budget=budget)


def gold_end(specs: list[tuple]) -> list[tuple]:
    """Close a phrase: the last step of the bar is a gold starburst."""
    return specs[:-1] + [spec(motion.STAR12, color=GOLD, size=0)]


# --- the score --------------------------------------------------------------------------------------------------

class Score(motion.Score):
    """The cue list being written (motion.Score), plus this song's moves: pictures placed by bar and beat with
    the phrase they belong to, and beams squeezed in after them."""

    def __init__(self, table: list[Slot]) -> None:
        super().__init__(G, bar, BLACKOUT)
        self.slots = {s.role: s for s in table}

    def said(self, role: str) -> str | None:
        """The user's own line for a phrase (None without the lyrics file, or for our own words)."""
        slot = self.slots.get(role)
        return slot.text if slot is not None and slot.yours else None

    def pic(self, label: str, parts: list[tuple], motion_=None, role=None, names=(), text: str | None = None) -> show.Cue:
        """A picture frame: parts = [(bar, beat, points)] or [(bar, beat, points, "write")], each WHOLE as its
        moment arrives (motion.Score.picture). role: the vocal phrase it is for, or one per part; names: what
        each part shows. A first part too big for the time since the cue before is thinned to fit."""
        timed = [(bar(n, beat), points, *how) for n, beat, points, *how in parts]
        room = self.room(timed[0][0])
        if len(timed[0][1]) > room:
            timed[0] = (timed[0][0], motion.hard_fit(timed[0][1], room), *timed[0][2:])
        roles = tuple(role) if isinstance(role, (list, tuple)) else (role,) * len(parts)
        return self.picture(label, timed, motion_, text=text, role=roles[0], roles=roles, names=tuple(names))

    def first_stroke(self, n: int, label: str, beams, motion_) -> None:
        """Leave the hook or gasp in place. Start the first diameter or post on the kick."""
        if n in HOOKED:
            self.dark(bar(n) - HOOK_BLACKOUT, f"blackout before bar {n}")
            points = beams
        else:
            # After the gasp there is only room to blank inside the frame.
            points = motion.rest(round(0.32 * WIRE), beams) + beams
        cue = show.encode(show.frame(bar(n), label, points, motion_))
        # The first line is visible at point two. The remaining lines draw after the kick.
        cue.at += cue.seconds * (len(beams) - 2) / len(points)
        self._add(cue, text=None)

    def fan_hit(self, n: int, label: str, specs) -> None:
        self.dark(bar(n) - BLACKOUT, f"blackout before bar {n}")
        self.beams(n, label, specs[:6], 3)

    def after(self, n: int, label: str, specs: list[tuple]) -> None:
        """The bar after a drawn look at bar n: its pattern lands a beat early (a Program list needs three
        beats after a frame), its last beat first as a pickup, so its accents still fall on bar n + 1's beats."""
        # Allow the spokes and posts to finish drawing before sending the chase.
        steps = 8 if n == 59 else 12 if n in HOOKED else 16
        self.beams(n, label, motion.pickup(specs)[:steps], 5, beat=3)

    def bar_of(self, n: int, label: str, first, second, motions, then: str | None = None, specs: list[tuple] | None = None,
               names=(), role=None, text: str | None = None, stage: tuple | None = ("blue", "white")) -> None:
        """A bar of pictures inside a drop: one on the downbeat, the next (its other step, or another picture)
        on the half bar, each with its own motion; then the beams come back on beat 1 of the next bar with the
        last three beats of their pattern. stage: the colours of four columns of light either side of the picture,
        and the whole frame turns about its upright axis: the figure on a turntable, the columns sweeping the room
        (a small picture that only pulses is a hole in a drop). None leaves the picture as it is."""
        a, _, b = label.partition(" / ")
        m1, m2 = motions if isinstance(motions, tuple) else (motions, motions)
        if stage:
            columns = lambda k: motion.posts((-375, 375), stage[k % 2]) + motion.posts((-290, 290), stage[(k + 1) % 2])
            first, second = columns(0) + first, columns(1) + second
            m1, m2 = {8: 205, **m1}, {8: 225, **m2}
        self.pic(a, [(n, 0, first)], m1, role=role, names=names[:1])
        self.pic(a.split(": ")[0] + ": " + b, [(n, 2, second)], m2, role=role, names=names[-1:], text=text)
        if specs:
            self.fill(n + 1, then, specs[len(specs) // 4:], 3, beat=1)

    def squeeze(self, n: int, beat: float, until: float, label: str, lit, start: float = 0.2, end: float = 0.1) -> show.Cue | None:
        """An accelerating strobe as soon after a drawn frame as a short list can be sent: from the first quarter
        beat at or after bar n + beat that the wire allows, until `until` (beats after bar n)."""
        last = self.last(bar(n, beat) + 1e-3)
        while beat <= until - 1:
            scenes = G.riser(lit, until - beat, start, end)[:8]
            cue = show.program(bar(n, beat), label, scenes)
            if last is None or cue.at - show.cue_seconds(cue.commands) - last.at >= motion.SEND_GAP:
                return self._add(cue, scenes=scenes)
            beat += 0.25
        return None

    def hook(self, n: int, k: int, picture: list[list[int]], names: tuple, first: tuple, second: tuple, motions=({5: 110}, {5: 110}),
             beat: float | None = None, most: int = 150, before: tuple | None = None) -> None:
        """The title hook sung in bar n: as the singer starts, the picture with the first words beside it; on
        its last word (HOOK_LAST) the rest, big. first / second: (font, scheme) of the two word groups.
        before: (bar, beat, points, role, name) of an aside just ahead of the hook, drawn first in the same frame."""
        beat = ONSETS["hooks"][n] if beat is None else beat
        room = min(most, self.room(bar(n, beat))) - len(picture)
        a = motion.stacked(["PULL", "ME OUT"], first[0], first[1], max(42, room), scale=0.62)
        a = art.shift(a, dx=150, dy=0)
        lead = [before[:3]] if before else []
        self.pic(f"Hook {k}: {names[0]}, and 'PULL ME OUT' beside it as it is sung ({first[0]}, {first[1]})",
                 lead + [(n, beat, art.shift(picture, dx=-150) + a)], motions[0], role=[b[3] for b in [before] if b] + [f"hook {k}"],
                 names=[b[4] for b in [before] if b] + list(names), text="PULL ME OUT")
        at = bar(n, HOOK_LAST)
        b = motion.block("OF THIS", second[0], second[1], min(110, self.room(at)))
        self._add(show.frame(at, f"Hook {k}: 'OF THIS' hits on its word ({second[0]}, {second[1]})", b, motions[1]), text="OF THIS", role=f"hook {k}")


# --- act 1: the cage (bars -1 to 18) ------------------------------------------------------------------------------

def _intro(s: Score) -> None:
    """The voice alone, then the beams build by addition. The figure arrives, something is wrong, and it is
    in a cage that the camera goes round; the hook lets a rope down."""
    m = motion
    (a, b, c) = ONSETS["intro"]
    s.dark(-1.0, "dark")
    s.pic("Intro, lines 1 and 2: the figure; a map pin drops on it (it is here); a tangle beside its head",
          [(*a, F("stand", ("white", "cyan"), 200, x=-90, y=-60)), (-1, 2.2, P("pin", 0, ("red", "white"), 105, x=-90, y=235)),
           (*b, P("scribble", 0, ("purple",), 120, x=170, y=120))], {11: 60, 5: 110},
          role=("intro 0", "intro 0", "intro 1"), names=("the figure", "pin", "scribble"))
    s.pic("Intro, line 3: the figure curled up in a cage; the camera starts round it", [(*c, P("cage", 0, ("white", "purple"), 265))],
          {11: 24, 5: 110}, role="intro 2", names=("cage",))
    s.pic("Intro: the camera goes on round the cage", [(1, 0.5, P("cage", 1, ("white", "purple"), 265))], {11: 24, 5: 110},
          role="intro 2", names=("cage",))
    look = F("look_up", ("white", "cyan"), 150, x=0, y=-150, head=18)
    s.hook(2, 1, P("rope", 1, ("cyan", "white"), 170, y=160) + look, ("a rope let down to the figure, which looks up",),
           ("Futural", "frost"), ("Futural", "ice"), ({11: 50, 5: 110}, {5: 110}))
    s.pic("Aside: the figure waves", [(*ONSETS["asides"]["hey"], F("wave", ("white", "cyan"), 230))], {11: 50, 5: 110}, role="hey", names=("the figure",))
    s.pic("Aside: a laughing face, shaking", [(*ONSETS["asides"]["laugh 0"], P("laugh", 0, ("white", "cyan"), 230))], {11: 60, 5: 215},
          role="laugh 0", names=("laugh",))
    s.fill(5, "Intro: ONE white sheet, turning and scanning", m.beam(WHITE, 0))
    s.beams(6, "Intro: it doubles: an X opening to a cross, spinning", m.twin(BLUE, WHITE, 0))
    s.beams(7, "Intro: four beams clicking round, pumping", busy(m.cross_click(BLUE, WHITE, 0)))
    s.bar_of(8, "Intro: the cage again, from further round / the far side: the camera has gone right round it",
             P("cage", 2, ("white", "purple"), 270), P("cage", 3, ("white", "red"), 270), ({11: 30, 5: 110}, {11: 40, 5: 110}),
             "Intro: a fan thrown side to side, scanning", m.fan_scan(BLUE, CYAN, 0), ("cage",), stage=None)
    s.beams(10, "Intro: a curtain of beams scans across", m.curtain(BLUE, WHITE, 0))
    s.beams(11, "Intro: the lattice flickers, on/off at a third of a beat", m.lattice(BLUE, WHITE, 0))
    s.bar_of(12, "Intro: the walls step in round the figure / tighter still, red",
             P("trapped", 1, ("white", "purple"), 290), P("trapped", 2, ("white", "red"), 300), ({5: 70}, {5: 70, 11: 60}),
             "Intro: a ceiling and a floor, closing", busy(m.rails(VIOLET, BLUE, 0), "twist"), ("trapped",), stage=None)
    s.beams(14, "Intro: the scissor, violet and blue", busy(m.scissor(VIOLET, BLUE, 0)))
    star = lambda i: spec(m.STAR8, color=(WHITE, BLUE)[i % 2], rotate=(64 - 5 * i) % 65)
    s.riser(15, "Riser: the star strobes, the cuts tightening", star, 4, 0.3, 0.2)
    s.riser(16, "Riser: faster, into the hook", star, 6, 0.2, 0.1)
    reach = F("reach", ("white", "cyan"), 165, x=-10, y=-150)
    s.hook(18, 2, P("rope", 2, ("cyan", "white"), 200, x=15, y=130) + reach, ("the rope at full length, the figure reaching for it",),
           ("Futural", "white"), ("Futural", "cyan"))


# --- act 2: pulled out (bars 19 to 34) ----------------------------------------------------------------------------

def _drop1(s: Score) -> None:
    m = motion
    cw = ("white", "cyan")
    s.first_stroke(19, "DROP 1: a spinning eight-beam star", m.radial(8, ("white", "cyan")), {6: 215})
    s.after(19, "Drop 1: the star strobes at a third of a beat", m.star_strobe(WHITE, BLUE, 0))
    s.beams(21, "Drop 1: the lattice chase", m.lattice(BLUE, WHITE, 0))
    s.bar_of(22, "Drop 1: pulled out: head and arms out of the hole, on the rope / up to the waist",
             P("rescue", 0, cw, 300), P("rescue", 1, cw, 300), ({5: 215}, {5: 215, 11: 40}),
             "Drop 1: one bar of violet", m.star_strobe(VIOLET, WHITE, 1), ("rescue",), stage=("blue", "cyan"))
    s.beams(24, "Drop 1: rings rush outwards, twice a beat", busy(m.tunnel(BLUE, WHITE, 0), "twist"))
    s.beams(25, "Drop 1: the woven lattice, a gold flash to close the phrase", gold_end(busy(m.weave(BLUE, WHITE, 1))))
    out = word("OUT", "ice", 34, 150, 150, x=205, y=-20)
    s.pic("Hook 3: clear of the hole, kicking, 'OUT' beside it, turning like a coin (Futural, ice)", [(26, 0, P("rescue", 2, cw, 280, x=-110) + out)],
          {8: 200}, role="hook 3", names=("rescue",), text="OUT")
    s.fan_hit(27, "DROP 1 again: a blue and cyan fan swings across the floor", m.fan_scan(BLUE, CYAN, 0))
    s.after(27, "Drop 1: lattice, a new cut", m.lattice(BLUE, WHITE, 2))
    s.beams(29, "Drop 1: curtains of beams scanning", busy(m.curtain(BLUE, WHITE, 0), "flip"))
    s.bar_of(30, "Drop 1: high above the hole on the rope / free: arms thrown wide, rays round it",
             P("rescue", 3, cw, 300), F("free", cw, 215, y=-30) + [p for p in m.rays_round(8, "cyan", 250, 320) if p[1] > -60],
             ({5: 215}, {5: 215, 6: 0}), "Drop 1: four stars on the sixteenths", m.star_chase(WHITE, BLUE, 0), ("rescue", "the figure"), stage=("blue", "cyan"))
    s.beams(32, "Drop 1: octagons rush at you", busy(m.gate_rush(BLUE, WHITE, 0), "twist"))
    s.halves(33, "Drop 1: the wide fan / lattice", busy(m.fan_scan(BLUE, CYAN, 2)), m.lattice(BLUE, WHITE, 1))
    s.beams(34, "Drop 1: ceiling and floor, a gold flash", gold_end(busy(m.rails(BLUE, WHITE, 1))))


# --- act 3: calm (bars 35 to 42) and again on the way out (92 to 105): a line a bar ----------------------------------

def _settle(s: Score, role: str, k: int, c: tuple) -> tuple:
    """The picture on the key word of the refrain's line, pass k of seven (0 the most shaken, 6 at rest):
    (what, points, motion, names, text). The jagged line settles; a heartbeat slows; lungs fill; the key word (the
    line's fifth, from the lyrics file) rides the swell where there is one."""
    said = key_word(s.said(role), 4, least=6)
    room = lambda: s.room(bar(s.slots[role].bar, KEY - ON))
    if k == 0:
        return "a jagged line, shaking: a racing pulse", P("calm", 0, c, 290), {11: 200, 5: 110}, ("calm",), None
    if k == 1:
        return "a pair of lungs, breathing out", P("lungs", 0, c, 235), {5: 110}, ("lungs",), None
    if k in (2, 5):
        step, size = (1, 150) if k == 2 else (2, 190)
        line = P("calm", step, c[:1], 300, y=-150 if said else 0)
        if said:
            top = il.ride(word(said, ("aqua", "ice")[k == 5], room() - len(line), size, 290, y=110), 26, 300)
            return "the line is a swell now, and the line's key word rides it", line + top, {11: 110, 5: 110}, ("calm", "its key word"), said
        return "the line is a swell now, rolling", P("calm", step, c, 300, steps=3), {11: 150, 5: 110}, ("calm",), None
    if k == 3:
        return ("a heart, beating, one slow beat on the monitor under it", P("heart", 0, ("red", "white"), 150, y=120) + P("ecg", 0, c[:1], 280, y=-190),
                {5: 110}, ("heart", "ecg"), None)
    if k == 4:
        return "the lungs full, a gentle swell under them", P("lungs", 1, c, 170, y=110) + P("calm", 2, c[1:], 290, y=-220), {5: 110, 11: 40}, ("lungs", "calm"), None
    return "at rest: the line almost flat, a heart whole above it", P("heart", 1, ("red", "white"), 150, y=110) + P("calm", 3, c, 300, y=-210), {5: 110}, ("heart", "calm"), None


def _line(s: Score, role: str, n: int, head: str, first: tuple, second=None) -> None:
    """One sung line of the refrain in bar n: a picture whole as the line starts (ON) and another whole on its
    key word (KEY). first: (what, points, motion, names); second: a function giving the same plus a text, asked
    for once the first is placed (so it knows how many points it has room for)."""
    what, points, motion_, names, *_ = first
    s.pic(f"{head}: {what}", [(n, ON, points)], motion_, role=role, names=names)
    if second:
        what, points, motion_, names, text = second()
        s.pic(f"{head}, on its key word: {what}", [(n, KEY, points)], motion_, role=role, names=names, text=text)


def _refrain(s: Score) -> None:
    """Bars 35-41: the bass is gone and the refrain comes round seven times, a line a bar. Who calms: a rope
    and a hand, and the figure rises a step each time. What calm is: the jagged line settling, on the key word."""
    hues = (("red", "purple"), ("purple", "blue"), ("blue", "cyan"), ("cyan", "white"), ("cyan", "blue"), ("white", "cyan"), ("white", "green"))
    who = [
        lambda c: ("the figure curled up on the floor, a tangle over its head", P("slump", 0, ("white", "red"), 200, x=-40, y=-110)
                   + P("scribble", 1, ("red",), 110, x=110, y=190), {11: 150}, ("slump", "scribble")),
        lambda c: ("a hand reaches down to it; it looks up", P("unravel", 4, ("cyan",), 150, x=60, y=170)
                   + P("slump", 1, ("white", "cyan"), 150, x=-50, y=-170), {11: 40, 5: 110}, ("hand", "slump")),
        lambda c: ("a rope comes down; the figure stands and reaches for it", P("rope", 1, c[::-1], 170, x=40, y=160)
                   + F("reach", ("white", "cyan"), 160, x=10, y=-160), {11: 50, 5: 110}, ("rope", "the figure")),
        lambda c: ("on the rope: head and arms out of the hole", P("rescue", 0, ("white", "cyan"), 300), {5: 110}, ("rescue",)),
        lambda c: ("a step higher: out to the waist", P("rescue", 1, ("white", "cyan"), 300), {5: 110, 11: 30}, ("rescue",)),
        lambda c: ("higher: clear of the rim, kicking", P("rescue", 2, ("white", "cyan"), 300), {5: 110, 11: 50}, ("rescue",)),
        lambda c: ("out: high above the hole", P("rescue", 3, ("white", "green"), 300), {5: 110}, ("rescue",)),
    ]
    for k in range(7):
        role = f"refrain {k}"
        _line(s, role, 35 + k, f"Refrain, time {k + 1}", who[k](hues[k]), lambda role=role, k=k: _settle(s, role, k, hues[k]))
    # the aside before the hook, and the hook, in one frame: sparkles on the whoop, then the first words
    woo = P("sparkles", 0, ("white", "cyan"), 110, x=-260, y=170)[:12]
    line = icons.render([(0, [[0, 100], [0, -70]]), (1, [[-8, -70], [8, -86], [-8, -100]])], ("cyan", "white"), 170, x=-215, y=-10)   # the rope, in five points
    words = line + art.shift(motion.stacked(["PULL", "ME OUT"], "Futural", "ice", 53 - len(line), scale=0.7), dx=70, dy=-20)
    s.pic("Hook 4: sparkles on the whoop, then the rope and 'PULL ME OUT' as it is sung (Futural, ice)",
          [(*ONSETS["asides"]["woo"], woo), (42, ONSETS["hooks"][42], words)], {5: 110}, role=("woo", "hook 4"), names=("sparkles", "rope"), text="PULL ME OUT")
    b = motion.block("OF THIS", "Times Italic", "champagne", min(110, s.room(bar(42, HOOK_LAST))))
    s._add(show.frame(bar(42, HOOK_LAST), "Hook 4: 'OF THIS' grows out of a point on its word (Times Italic, champagne)", b, {5: 30}),
           text="OF THIS", role="hook 4")


# --- act 4: the music (bars 43 to 66) -----------------------------------------------------------------------------

def _drop2(s: Score) -> None:
    m = motion
    vp = ("purple", "white")
    s.first_stroke(43, "DROP 2: violet joins: a violet, red and blue star", m.radial(8, ("purple", "red", "purple", "blue")), {6: 150})
    s.after(43, "Drop 2: the scissor opens and closes", busy(m.scissor(VIOLET, BLUE, 0)))
    s.beams(45, "Drop 2: octagons rushing at you", busy(m.gate_rush(BLUE, VIOLET, 0), "twist"))
    # the metamorphosis: a heart opens into a speaker's cone, which bursts into a sun; a spin and a pump hide the swaps
    turn = lambda k: {6: 140 + 12 * k, 5: 215}
    for k, (n, beat, what) in enumerate(((46, 0, "a heart, spinning"), (46, 2, "the heart rounding out"), (47, 0, "it is the cone of a speaker"),
                                         (47, 2, "the cone throwing spikes"))):
        s.pic(f"Drop 2, the music arrives: {what}", [(n, beat, P("heart_to_sun", k, ("red", "white") if k < 2 else ("purple", "white"), 285))], turn(k),
              names=("heart to speaker",))
    s.pic("Drop 2: and the spikes are a sun, bursting", [(48, 0, P("heart_to_sun", 4, ("yellow", "purple"), 300))], {6: 200, 5: 215}, names=("sun",))
    s.pic("Drop 2: the sun throws its rays", [(48, 2, P("sun", 0, ("yellow", "purple"), 300))], {6: 215, 5: 240}, names=("sun",))
    s.fill(49, "Drop 2: lattice chase, a gold flash", gold_end(m.lattice(VIOLET, WHITE, 1))[3:], 3, beat=1)
    hand = P("unravel", 4, ("white",), 150, x=0, y=170)
    s.hook(50, 5, hand + F("reach", ("purple", "white"), 150, x=-30, y=-170), ("a hand from above, the figure reaching to it",),
           ("Times Roman", "dusk"), ("Roman Duplex", "dusk"), ({11: 40, 5: 110}, {6: 150}))
    s.fill(51, "Drop 2: the star strobes (the peak)", m.star_strobe(WHITE, VIOLET, 1), 3, beat=1)
    s.halves(52, "Drop 2: pinwheels / rings falling inwards", busy(m.pinwheel(VIOLET, WHITE, 1)), busy(m.tunnel(MAGENTA, WHITE, 1), "twist"))
    s.bar_of(53, "Drop 2: a speaker throwing rings of sound, notes beside it / the figure starts to move",
             P("speaker", 3, vp, 230, x=-90) + P("note", 0, ("white",), 100, x=230, y=130), F("dance1", ("white", "purple"), 240),
             ({5: 215}, {5: 215, 11: 40}), "Drop 2: the star strobes, a gold flash", gold_end(m.star_strobe(VIOLET, WHITE, 2)), ("speaker", "dancer"), stage=("purple", "blue"))


def _riser(s: Score) -> None:
    """Bars 55-58: the bass drops out and the voice says what is happening to the music. A speaker that throws a
    ring of sound each time the word comes; a metronome; the line's last word, flying; a gasp; black."""
    m = motion
    a, b, c = ONSETS["music"]
    first, last = key_word(s.said("music"), 0, least=3), key_word(s.said("faster"), -1, least=3)
    box = P("speaker", 0, ("purple", "white"), 200, x=-150, y=-40)
    ring = lambda r: icons.render([(1, icons.arc(-20, 0, r, r, -40, 40, 3))], ("purple", "white"), 200, x=-150, y=-40)
    top = il.bend(word(first, "dusk", 44, 110, 250), 260, y=215) if first else P("note", 0, ("white",), 90, x=170, y=200)
    s.pic("Riser, line 1: a speaker, " + ("the line's key word bent over it" if first else "notes over it") + ", and a ring of sound each time the word comes again",
          [(*a, box + top), (*b, ring(40) + ring(68))], {5: 215}, role="music", names=("speaker", "sound"), text=first)
    s.pic("Riser, line 1, the third time: the speaker alone, bigger, two rings of sound",
          [(*c, icons.render([(0, icons.speaker(0)[0][1]), (1, icons.arc(-20, 0, 60, 60, -40, 40, 2)), (1, icons.arc(-20, 0, 95, 95, -40, 40, 2))],
                             ("purple", "white"), 260))], {5: 240, 11: 40}, role="music", names=("speaker",))
    s.pic("Riser, line 2: a metronome, pumping", [(*ONSETS["faster"][0], P("metronome", 0, ("white", "red"), 250))], {5: 230, 11: 40},
          role="faster", names=("metronome",))
    at = bar(*ONSETS["faster"][1])
    watch = P("stopwatch", 1, ("red", "white"), 120, x=-220, y=20)
    quick = word(last, "fire", min(60, s.room(at)) - len(watch), 150, 215, x=105) if last else P("metronome", 2, ("white", "red"), 230, x=90)
    s.pic("Riser, line 2, on its last word: " + ("the word, flying in and out beside a stopwatch" if last else "the metronome swinging wider, a stopwatch beside it"),
          [(*ONSETS["faster"][1], watch + quick)], {5: 240, 11: 60}, role="faster", names=("stopwatch", "its last word" if last else "metronome"), text=last)
    ring_ = lambda i: spec(m.RING, "arcs", color=(VIOLET, WHITE)[i % 2], size=(0, 60, 120, 180)[i % 4], rotate=200)
    star = lambda i: spec(m.STAR12, color=(WHITE, MAGENTA)[i % 2], rotate=(64 - 7 * i) % 65)
    s.riser(57, "Riser: rings collapsing, on and off, the cuts tightening", ring_, 3, 0.3, 0.2, beat=1)
    s.riser(58, "Riser: a sixteenth strobe", star, 2, 0.1, 0.1)
    s.pic("Aside: a gasp: a burst with an exclamation mark, punching out", [(*ONSETS["asides"]["gasp 0"], P("shock", 0, ("yellow", "red"), 260))], {5: 30},
          role="gasp 0", names=("shock",))


def _drop3(s: Score) -> None:
    m = motion
    rw = ("red", "white")
    s.first_stroke(59, "DROP 3: red and magenta curtains of beams", art.combine(
        m.posts((-320, -240, -160, 160, 240, 320), "red"), m.posts((-80, 0, 80), "purple")), {8: 215})
    s.after(59, "Drop 3: red curtains scanning", busy(m.curtain(RED, WHITE, 1), "flip"))
    s.beams(61, "Drop 3: pinwheels flat out", busy(m.pinwheel(MAGENTA, WHITE, 0)))
    s.bar_of(62, "Drop 3: the music has it: the figure dancing, an arm up / the other arm, the other hip",
             F("dance1", rw, 250) + P("note", 1, ("purple",), 80, x=-230, y=160), F("dance2", rw, 250) + P("note", 0, ("purple",), 80, x=230, y=160),
             ({5: 215}, {5: 215, 11: 50}), "Drop 3: steps and zigzags running sideways", busy(m.ladder(RED, WHITE, 0)), ("dancer",), stage=("red", "purple"))
    s.beams(64, "Drop 3: the woven lattice in magenta", busy(m.weave(MAGENTA, WHITE, 1), "twist"))
    s.bar_of(65, "Drop 3: the speaker flat out / a metronome that cannot keep up",
             P("speaker", 3, ("red", "white"), 260, x=-40), P("metronome", 3, ("white", "red"), 250), ({5: 240}, {5: 240, 11: 90}),
             "Drop 3: taking away: star, cross, V, one sheet", busy(m.take_away(RED, WHITE), "twist"), ("speaker", "metronome"), stage=("purple", "red"))


# --- act 5: touch, talk (bars 67 to 91) ---------------------------------------------------------------------------

def _bridge(s: Score) -> None:
    """The beat is gone. Two beams reach in from the edges of the wall and become two hands whose fingers meet
    (the first line); speech bubbles answer each other (the second). The lines alternate every two bars; each
    time they come back the picture has moved on: nearer, then touching, then two people, then dancing. Between
    them the asides get theirs (a gasp, dancers, a laughing face) and thin beams breathe. White for the figure,
    gold for the one who came."""
    m = motion
    wg, gold = ("white", "yellow"), ("yellow", "white")
    t = lambda k, beat: (ONSETS["touch"][k], beat)
    k_ = lambda k, beat: (ONSETS["talk"][k], beat)
    aside = lambda name: ONSETS["asides"][name]
    touch_word, talk_word = key_word(s.said("touch 0"), 0, least=2), key_word(s.said("talk 0"), 0, least=3)
    spark = lambda size=70, y=150: P("sparkle", 0, ("yellow",), size, y=y)
    s.dark(bar(67), "silence")
    s.pic("The breath: one thin beam reaches in from each edge of the wall", [(68, 0, P("touch", 0, wg, 300))], {11: 30, 5: 110}, names=("two beams",))
    # 69: line 1
    s.pic("Touch, time 1: the beams are becoming hands, reaching; a spark on the line's last word",
          [(*t(0, SAID), P("touch", 1, wg, 300)), (*t(0, LAST), spark(46, 110))], {11: 36, 5: 110}, role="touch 0", names=("hands", "sparkle"))
    s.pic("Aside: a gasp, punching out of a point", [(*aside("gasp 1"), P("shock", 0, gold, 210))], {5: 30}, role="gasp 1", names=("shock",))
    s.pic("Talk, time 1: a speech bubble; a second one answers on the line's last word",
          [(*k_(0, SAID), icons.render(icons.arrange(icons.bubble(0), scale=0.62, dx=-46, dy=40), wg, 300)),
           (*k_(0, LAST), icons.render(icons.arrange(icons.bubble(0)[:1], scale=0.62, dx=44, dy=-40, sx=-1), gold, 300))], {5: 110, 11: 30},
          role="talk 0", names=("bubble", "bubble"))
    s.pic("Aside: a dancer, mid-step, small", [(*aside("knew"), F("dance1", gold, 170, x=0, y=-40))], {11: 50, 5: 110}, role="knew", names=("dancer",))
    s.pic("Touch, time 2: two hands, a finger's width apart; the spark jumps on the last word",
          [(*t(1, SAID), P("touch", 2, wg, 300)), (*t(1, LAST), spark(60, 150))], {11: 30, 5: 110}, role="touch 1", names=("hands", "sparkle"))
    s.pic("Aside: two people, hands thrown high: a twirl", [(*aside("danced"), P("couple", 1, wg, 240))], {8: 160}, role="danced", names=("couple",))
    people = F("stand", ("white", "cyan"), 130, x=-170, y=-150) + F("stand", ("yellow", "white"), 130, x=170, y=-150, accent=True)
    s.pic("Talk, time 2: two people, and what they say over their heads: bubble, then answer",
          [(*k_(1, SAID), people + icons.render(icons.arrange(icons.bubble(0), scale=0.5, dx=-34, dy=58), wg, 300)),
           (*k_(1, LAST), icons.render(icons.arrange(icons.bubble(0)[:1], scale=0.5, dx=36, dy=40, sx=-1), gold, 300))], {5: 110},
          role="talk 1", names=("people talking", "bubble"))
    s.look(76, "haze:laser_harp", beat=2, colors=("yellow",), label="Bridge: a harp of thin gold beams, rippling")
    s.pic("Touch, time 3: the fingers meet, a spark over them", [(*t(2, SAID), P("touch", 3, wg, 300))], {5: 110, 11: 20}, role="touch 2", names=("hands touching",))
    s.pic("Aside: a laughing face, head back", [(*aside("laugh 1"), P("laugh", 0, gold, 220))], {11: 60, 5: 215}, role="laugh 1", names=("laugh",))
    s.pic("Aside: it laughs harder, sparkles beside it", [(78, 1, P("laugh", 1, gold, 200) + P("sparkles", 0, ("white",), 110, x=-225, y=170))],
          {11: 90, 5: 215}, role="laugh 1", names=("laugh",))
    one = icons.render(icons.arrange(icons.bubble(0)[:1], scale=1.25, dy=10), wg, 300)
    inside = word(talk_word, "champagne", 46, 120, 210, y=45) if talk_word else icons.render(icons.arrange(icons.bubble(0)[1:], scale=1.25, dy=10), gold, 300)
    s.pic("Talk, time 3: one big speech bubble, " + ("the line's first word in it" if talk_word else "three dots in it"), [(*k_(2, SAID), one + inside)],
          {5: 110, 11: 30}, role="talk 2", names=("bubble", ), text=talk_word)
    s.pic("Bridge: the A-Knot, breathing", [(80, 1, knot(70, 380, 0))], {5: 110}, names=("A-Knot",))
    under = word(touch_word, "gold", 44, 110, 230, y=-215) if touch_word else spark(60, -200)
    s.pic("Touch, again: the hands meet, bigger, " + ("the line's first word under them" if touch_word else "a second spark under them"),
          [(ONSETS["touch"][3], SAID, P("touch", 3, gold, 320, y=40) + under)], {5: 110, 11: 36}, role="touch 3", names=("hands touching",), text=touch_word)
    s.look(82, "haze:searchlights", beat=1.5, colors=("yellow", "white"), label="Bridge: two searchlights swinging")
    s.pic("Talk, again: both bubbles full, the answer bigger", [(ONSETS["talk"][3], SAID, P("bubble", 2, wg, 290))], {5: 110, 11: 40}, role="talk 3",
          names=("bubble",))
    s.look(84, "haze:liquid_sky", beat=2, colors=("cyan",), label="Bridge: liquid sky, rippling")
    s.pic("Touch, the last time: hand in hand: two people", [(ONSETS["touch"][4], SAID, P("couple", 0, wg, 270))], {11: 40, 5: 110}, role="touch 4",
          names=("couple",))
    s.pic("Bridge: they turn each other: a twirl, turning like a coin", [(86, 1.625, P("couple", 1, wg, 270))], {8: 170}, names=("couple",))
    s.pic("Bridge: music: notes, tipping", [(87, 0.75, P("note", 0, gold, 150, x=-150, y=40) + P("note", 1, ("white",), 150, x=160, y=-20))], {11: 110, 5: 215},
          names=("note",))
    s.fill(88, "Bridge: one beam, scanning", busy(m.beam(WHITE, 2) * 4, "flip")[:8], 3, beat=0)
    # 89-91, the floor: a close dancer; the camera pulls back; three of them on a floor in perspective
    s.pic("The floor: a dancer, close up, winding up (a crouch)", [(89, 0, F("crouch", wg, 300))], {5: 215}, names=("dancer",))
    s.pic("The floor: the jump", [(89, 2, P("dancer", 3, wg, 280))], {5: 215, 11: 40}, names=("dancer",))
    s.pic("The floor: the camera pulls back: three people dancing on a floor", [(90, 0.5, P("dancefloor", 0, wg, 330, y=60))], {11: 40, 5: 215}, names=("dancefloor",))
    s.pic("The floor: they change places", [(90, 2.5, P("dancefloor", 1, ("white", "cyan"), 330, y=60))], {11: 40, 5: 215}, names=("dancefloor",))
    s.fill(91, "Build: four, clicking round", busy(m.cross_click(BLUE, WHITE, 0))[4:], 2.5, beat=1.5)


def _way_out(s: Score) -> None:
    """Bars 92-98: the refrain again, with the bass under it. Who calms is a person now (two figures); and a
    box turns into a doorway, the door opens, and there is light in it. On the key word the line is already a
    swell (the settling starts further on than the first time)."""
    hues = (("cyan", "white"), ("cyan", "blue"), ("white", "cyan"), ("green", "white"), ("green", "cyan"), ("white", "green"), ("yellow", "white"))
    two = lambda a, b, c: F(a, ("white", "cyan"), 150, x=-80, y=-40) + F(b, c, 150, x=80, y=-40, accent=True, mirror=True)
    who = [
        ("two people, side by side: one holds out a hand", two("stand", "offer", ("yellow", "white")), {11: 40, 5: 215}, ("couple",)),
        ("hand in hand", P("couple", 0, ("white", "yellow"), 260), {5: 215, 11: 30}, ("couple",)),
        ("a box, the figure small inside it", P("way_out", 0, ("purple", "white"), 280) + F("stand", ("white", "cyan"), 110, y=-120), {5: 215, 11: 30}, ("box", "the figure")),
        ("the box is narrowing: it is turning into a doorway", P("way_out", 1, ("blue", "white"), 290), {5: 215, 11: 40}, ("box to door",)),
        ("a door, shut, the figure in front of it", P("door", 0, ("cyan", "white"), 250, x=70) + F("stand", ("white", "cyan"), 120, x=-170, y=-125), {5: 215}, ("door", "the figure")),
        ("the door comes ajar", P("door", 1, ("cyan", "white"), 270, x=40) + F("reach", ("white", "cyan"), 120, x=-180, y=-130), {5: 215, 11: 30}, ("door", "the figure")),
        ("the door wide open, light pouring through", P("door", 2, ("white", "yellow"), 290), {5: 215, 11: 50}, ("door",)),
    ]
    for k in range(7):
        role = f"again {k}"
        _line(s, role, 92 + k, f"Refrain again, time {k + 1}", who[k], lambda role=role, k=k: _settle(s, role, (2, 3, 4, 5, 4, 5, 6)[k], hues[k]))


def _tension(s: Score) -> None:
    """Bars 99-105: the percussion drops out and the line keeps coming. The camera flies down a tunnel towards
    the light; the doorway rounds into the sun; birds; the figure winds up for the jump. Every line gets its
    picture as it starts; in every other bar the second half is an accelerating strobe instead of a second
    picture, the flashes tightening bar by bar into the hook."""
    m = motion
    hot = (("cyan", "white"), ("cyan", "white"), ("green", "white"), ("green", "yellow"), ("yellow", "white"), ("yellow", "red"), ("white", "yellow"))
    star = lambda k: lambda i: spec((m.STAR12, m.STAR8, m.WEDGES)[k % 3], color=(WHITE, CYAN, GOLD)[(i + k) % 3], rotate=(64 - 7 * i) % 65, zoom=230)
    fly = lambda k, c, size=300: P("tunnel", k, c, size)
    said = key_word(s.said("rise 2"), 4, least=6)
    lines = [
        ("down a tunnel towards the light: the camera starts to fly", fly(0, hot[0]), {5: 30}, ("tunnel",)),
        ("further down the tunnel", fly(1, hot[1]), {5: 30, 11: 30}, ("tunnel",)),
        ("further: the frames rush past", fly(2, hot[2]) + F("free", ("white",), 60, y=-10, simple=True), {5: 30, 6: 140}, ("tunnel",)),
        ("the doorway is rounding into the sun", P("way_out", 3, hot[3], 300), {5: 110, 6: 150}, ("door to sun",)),
        ("the sun, turning, and three birds in an open sky", P("sun", 0, ("yellow", "white"), 150, x=-150, y=130) + P("birds", 0, ("white", "cyan"), 170, x=120, y=-60),
         {11: 60, 5: 110}, ("sun", "birds")),
        ("the figure under the sun, winding up: a crouch", P("sun", 1, ("yellow", "red"), 120, y=215) + F("crouch", ("white", "yellow"), 200, y=-120), {5: 215}, ("sun", "the figure")),
        ("lower still, rays all round it", F("crouch", ("white", "yellow"), 210, y=-100) + [p for p in m.rays_round(10, "yellow", 255, 325) if p[1] > -40],
         {5: 240, 11: 40}, ("the figure",)),
    ]
    second = {
        0: ("the tunnel, a frame nearer", fly(1, hot[0], 320), {5: 30, 6: 136}, ("tunnel",), None),
        2: (("the line's key word, flying out of the tunnel's end" if said else "the far end of the tunnel, flying at you"),
            (word(said, "neon", 56, 190, 300) if said else fly(3, hot[2], 320)), {5: 30}, ("its key word" if said else "tunnel",), said),
        4: ("the sun bigger, the birds' wings down", P("sun", 1, ("yellow", "white"), 190, x=-120, y=110) + P("birds", 1, ("white", "cyan"), 170, x=130, y=-80),
            {6: 140, 5: 215}, ("sun", "birds"), None),
    }
    for k in range(7):
        role, n = f"rise {k}", 99 + k
        _line(s, role, n, f"Tension, time {k + 1}", lines[k], (lambda k=k: second[k]) if k in second else None)
        if k not in second and k < 6:
            s.squeeze(n, 1.5, 4 + ON - 0.1, f"Tension: the star strobes, {('tightening', 'tighter', 'a sixteenth strobe', 'flat out')[k // 2]}",
                      star(k), (0.3, 0.2, 0.2, 0.1)[k // 2], (0.2, 0.2, 0.1, 0.1)[k // 2])
    # the hook's first frame is kept small, so the strobe before it plays until the last moment
    s.hook(106, 8, F("crouch", ("white", "yellow"), 170, y=-20), ("the figure, wound up to jump",), ("Futural", "frost"), ("Futural", "gold"), most=64,
           before=(*ONSETS["asides"]["play"], P("sparkle", 0, ("yellow",), 80, x=-150, y=210), "play", "sparkle"))


# --- act 6: dancing (bars 107 to 130) -----------------------------------------------------------------------------

def _the_drop(s: Score) -> None:
    m, r = motion, motion.rainbow
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    RF = lambda pose, size, **how: F(pose, SIX, size, each=True, **how)
    s.first_stroke(107, "THE DROP: the whole rainbow at last: a twelve-beam star", m.radial(12, SIX + ("white", "cyan")), {6: 225})
    s.after(107, "The drop: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8])
    s.beams(109, "The drop: the rainbow star strobes", r(m.star_strobe, 0))
    s.bar_of(110, "The drop: the jump, in every colour / it lands dancing",
             R("dancer", 3, 290), RF("dance1", 270), ({5: 240}, {5: 215, 11: 60}), "The drop: the lattice chase in every colour", r(m.lattice, 1), ("dancer",), stage=("green", "purple"))
    s.beams(112, "The drop: rainbow rings rushing out", busy(r(m.tunnel, 0), "twist"))
    s.halves(113, "The drop: pinwheels / the fan, every beam its own colour", busy(r(m.pinwheel, 0)), busy(r(m.fan_scan, 0), "twist"))
    s.bar_of(114, "The drop: two of them, hand in hand / a twirl, turning like a coin",
             R("couple", 0, 280), R("couple", 1, 280), ({5: 215, 11: 40}, {8: 190}), "The drop: colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 5)), ("couple",), stage=("yellow", "cyan"))
    s.beams(116, "The drop: the woven lattice, rainbow", r(m.weave, 1))
    s.halves(117, "The drop: four stars on the sixteenths / polygons rush at you", r(m.star_chase, 0), busy(r(m.gate_rush, 0), "twist"))
    year = motion.lettering("2027", "Futural", "rainbow", 190, y=120, budget=50)
    s.pic("The drop: the camera pulls back: a whole floor of dancers", [(118, 0, motion.posts((-380, 380), "red") + R("dancefloor", 0, 330, y=60))], {11: 40, 5: 215, 8: 205}, names=("dancefloor",))
    s.pic("The drop: 2027, every digit its own colour, two dancers under it", [(118, 2, year + RF("dance1", 110, x=-150, y=-180, simple=True) + RF("dance2", 110, x=150, y=-180, simple=True))],
          {11: 60, 5: 215}, names=("dancers",), text="2027")
    s.fill(119, "The drop: colour cuts again, another order", m.burst(RAINBOW, 2)[4:], 3, beat=1)
    s.beams(120, "The drop: taking away: star, cross, V, one sheet", busy(m.take_away(OWN, WHITE), "twist"))
    # break: the bass leaves for two bars; the A-Knot, then the hook in every colour
    s.pic("Break: the A-Knot inside a burst of rainbow rays", [(121, 0, art.combine(knot(64, 330, 0), m.radial(12, SIX, 320, 240)))], {5: 110}, names=("A-Knot",))
    two = RF("dance2", 100, x=-250, y=-250, simple=True) + RF("dance1", 100, x=250, y=-250, simple=True)
    s.pic("Hook 9 (stacked, a colour a word), a dancer either side under it", [(122, 0, art.shift(motion.block(HOOK, "Futural", "rainbow", 96), dy=60) + two)],
          {11: 80}, role="hook 9", names=("dancers",), text=HOOK)


def _last_push(s: Score) -> None:
    m, r = motion, motion.rainbow
    R = lambda name, k, size, **how: P(name, k, SIX, size, each=True, **how)
    s.fan_hit(123, "LAST PUSH: gold and red wedges open into a star", m.fan_scan(GOLD, RED, 2))
    s.after(123, "Last push: the lattice chase, red and gold", m.lattice(RED, GOLD, 0))
    s.beams(125, "Last push: gold curtains", busy(m.curtain(GOLD, WHITE, 1), "flip"))
    s.bar_of(126, "Last push: free: arms wide under the sun / birds across an open sky",
             P("sun", 0, ("yellow", "red"), 120, y=215) + F("free", ("white", "yellow"), 200, y=-120), P("sun", 1, ("yellow", "red"), 150, x=-140, y=120)
             + P("birds", 1, ("white", "yellow"), 190, x=110, y=-60), ({5: 215}, {6: 140, 5: 215}), "Last push: the fan in every colour", busy(r(m.fan_scan, 1), "twist"),
             ("sun", "birds"), stage=("yellow", "red"))
    s.beams(128, "Last push: rings, gold and red", busy(m.tunnel(GOLD, RED, 2), "twist"))
    s.bar_of(129, "Last push: the dancers, every colour / the jump", R("dancefloor", 2, 330, y=60), R("dancer", 3, 290), ({11: 40, 5: 240}, {5: 240}),
             "Last push: the last colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 6)), ("dancefloor", "dancer"), stage=("red", "yellow"))
    # outro: it takes itself apart; the two walk off; then the thanks
    s.beams(131, "Outro: eight beams clicking round", busy(m.cross_click(BLUE, WHITE, 1)))
    s.pic("Outro: the two of them, hand in hand; one waves", [(132, 0, F("wave", ("white", "cyan"), 170, x=95, y=-30, mirror=True) + F("offer", ("yellow", "white"), 170, x=-95, y=-30, accent=True))],
          {11: 40, 5: 110}, names=("couple",))
    s.pic("Outro: the A-Knot, breathing", [(133, 0, knot(90, 420, 0))], {5: 110}, names=("A-Knot",))
    # Each credit holds two bars: a full line takes about 1.25 s to arrive and trace in, so one bar left it
    # readable for barely half a second. These go to the artists, so they must read.
    s.words(134, "Credit", CREDITS[0], motion.Look("wave", "Futural", "frost"), 8)
    s.words(136, "Credit", CREDITS[1], motion.Look("wave", "Futural", "aqua"), 8)
    last = motion.lettering("DELILAH", "Times Italic", "frost", 150, budget=70)
    s.frame(138, "The last word: 'DELILAH' writes itself in, rippling (Times Italic, frost)", last, {5: 110, 11: 45}, text="DELILAH")
    s.pic("The last word bursts into sparks", [(138, 2, il.scatter(last, 44, 1.2, 9))], {6: 140, 5: 30}, names=("sparks",))
    s.dark(DURATION - 0.5, "end")


def picture_report(lyrics: str | None = None) -> str:
    """Every sung line and what is drawn on which of its words: the pictures, when each should be on the wall
    (the measured onset of its word) and how far from that it lands. No words are printed."""
    rows_ = [f"  {'phrase':10} {'bar:beat':>8}  {'lands':>7}  what"]
    for cue in cues(lyrics):
        lands, roles = getattr(cue, "lands", []), getattr(cue, "roles", ())
        for (onset, k, how), role, name in zip(lands, roles, list(getattr(cue, "names", ())) + [""] * 9):
            if not role:
                continue
            b = (onset - BAR0) / BAR
            out = cue.at - (len(cue.points) - 1 - k) / WIRE
            rows_.append(f"  {role:10} {int(b // 1):4d}:{(b % 1) * 4:4.2f}  {out - onset:+.3f}s  {name or 'words'} ({'whole on' if how == 'whole' else 'starts on'} the word)")
    return "\n".join(rows_)


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: your pasted lines ("" = none); None reads lyrics_source()."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in (_intro, _drop1, _refrain, _drop2, _riser, _drop3, _bridge, _way_out, _tension, _the_drop, _last_push):
        section(s)
    return show.build(show.chain(sorted(s.cues, key=lambda c: c.at)))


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
