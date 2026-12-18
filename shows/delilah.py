"""Delilah (pull me out of this), Fred again..: a laser show scored to the song, bar by bar.

The song itself is NOT in the repo (buy it; put the MP3 at music/delilah.mp3, which git ignores). What is here
is the show, written against a beat grid measured from the track: 134.0 BPM, the first downbeat at 1.554 s,
so bar n starts at 1.554 + 1.7911 n seconds. The grid lands within ~10 ms of the kick at every drop.

How it moves (the rules come from watching a studio beam show frame by frame; shows/motion.py is the kit):

  * Nothing holds still. Every bar is its own Program list (shows/motion.py patterns): sixteenths, or an on/off
    chase at a third of a beat, stepped by the projector's own clock, every step also spinning, scanning or
    pulsing. In the drops a new list lands every bar or half bar, and no pattern comes round twice the same
    way (each takes a variation number and its colours from the section).
  * It builds by addition (one beam, two, four, a fan, a lattice) and takes away before a drop. Risers are
    strobes that accelerate. Every drop is: words, 0.72 s of black, then the densest look on the downbeat (a
    drawn star or lattice in true colour, small enough to arrive inside the blackout).
  * Colour is held back: blue, cyan and white; violet creeps in; magenta and red for drops 2 and 3; a gold flash
    closes a phrase; the whole rainbow waits for THE drop at bar 107.
  * The Wall Show (bars 72-88): the A-Knot stays put, white and upright, and beams are added round it one
    element at a time while captions change underneath.

Words. The vocal phrases were found from the audio's structure (mid-band harmonic energy per sixteenth and
bar-to-bar similarity), not from the words: `_slots` lists them, with the section of the song each belongs to.
The show itself only ever writes the title words, the artists' names and our own words (the party name, NYE,
2027). Every text moment gets a different entrance, font and colour scheme (motion.STYLES, motion.Looks), and
a line that repeats builds: bigger, faster and more colourful each time.

Your own lines. Put them in shows/settings_local.py as DELILAH_LYRICS = '''...''', or save them as
music/delilah-lyrics.txt (both private: git ignores them). Paste a lyrics page as it comes:

    [Intro: Singer]             a header names the section: Intro, Pre-Drop, Drop, Refrain, Bridge
    a line                      its lines fill that section's vocal phrases, in order
    another line (an aside)     words in brackets are an ad-lib: shown small, or skipped if there is no room
    bar 94: a pinned line       a line pinned to the phrase at bar 94, whatever the headers say

Without headers the lines simply fill the phrases in order. Page furniture (a title line ending in "Lyrics",
"Contributors", "Embed" and the like) is ignored. Long lines are split into word groups that land on the beat.
`.venv/bin/python -m shows.delilah --slots` prints which bar and time each line landed on.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from lightelf import art, show

from . import brand, motion, settings
from .motion import (BLUE, CYAN, GOLD, MAGENTA, OWN, RAINBOW, RED, VIOLET, WHITE, Look, busy, spec)
from .nye_countdown import year_rainbow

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
    (-1, "intro"), (19, "drop 1"), (35, "refrain"), (43, "drop 2"), (55, "riser"), (59, "drop 3"),
    (67, "the breath"), (72, "the wall show"), (89, "build"), (99, "tension"), (107, "THE drop"), (121, "break"),
    (123, "last push"), (131, "outro")]
DROPS = (19, 27, 43, 59, 107, 123)          # bars whose downbeat lands out of a blackout
BLACKOUT = 0.72                             # seconds of dark before a drop (the reel: 0.70-0.74)
HOOK_BLACKOUT = 0.36                        # before a drop the hook is sung into: "this" lands two beats before
                                            # the drop and is held, so it keeps the wall until the last moment

HOOK = "PULL ME OUT OF THIS"
OWN_WORDS = ("DELILAH", "PULL", "ME", "OUT", "OF", "THIS", "NYE", "2027")   # plus the party name and CREDITS


def bar(n: float, beat: float = 0) -> float:
    """Seconds into the song of bar n (+ beats)."""
    return BAR0 + n * BAR + beat * BEAT


def where(t: float) -> str:
    """'bar 43.2  drop 2' for a time in the song."""
    b = (t - BAR0) / BAR
    name = next((s for first, s in reversed(SECTIONS) if b >= first), "intro")
    return f"bar {b:5.1f}  {name}"


# --- the vocal phrases: where words go ------------------------------------------------------------------

@dataclass
class Slot:
    """One vocal phrase, `beats` long from `bar`. kind: 'line' (the whole wall), 'hook' (where the title phrase
    is sung), 'caption' (a line under the A-Knot in the wall show) or 'adlib' (an aside, small). `text` is what
    it says: ours until a line of yours takes it, None = no words (beams play instead)."""
    bar: float
    beats: float
    kind: str
    section: tuple            # (the lyric section it belongs to, which occurrence): ("refrain", 0)
    text: str | None = None
    look: Look | None = None
    yours: bool = False
    half: bool = False        # its word groups land on the half bars (else it is one frame)
    rest: bool = False        # a repeat that is left to the beams (every other one, where the song is building)


def _slots() -> list[Slot]:
    """Every vocal phrase in the song, in order, with our own words in the ones we fill by default."""
    S = Slot
    refrain1 = {35: "DELILAH", 37: settings.PARTY_NAME, 39: "NYE", 41: "2027"}
    refrain2 = {92: "PULL", 94: "ME OUT", 96: "OF", 98: "THIS"}
    pre3 = {99: "NYE", 102: "2027", 105: "DELILAH"}
    return [
        S(-0.75, 3, "line", ("intro", 0)), S(0, 4, "line", ("intro", 0)), S(1, 4, "line", ("intro", 0)),
        S(2, 6, "hook", ("intro", 0), HOOK), S(3, 2, "adlib", ("intro", 0)),
        S(18, 4, "hook", ("pre-drop", 0), HOOK),
        S(26, 2, "hook", ("drop", 0), HOOK),
        *[S(b, 4, "line", ("refrain", 0), refrain1.get(b)) for b in range(35, 42)],
        S(42, 2, "hook", ("pre-drop", 1), HOOK),
        S(50, 3, "hook", ("drop", 1), "DELILAH"), S(55, 4, "line", ("drop", 1)), S(56, 4, "line", ("drop", 1)),
        S(70, 4, "line", ("bridge", 0), "DELILAH"), S(71, 4, "line", ("bridge", 0), "DELILAH"),
        S(73, 4, "adlib", ("bridge", 0)),
        S(74, 4, "caption", ("bridge", 0), "PULL ME OUT"), S(75, 4, "caption", ("bridge", 0), "OF THIS"),
        S(77, 4, "adlib", ("bridge", 0)),
        S(78, 4, "caption", ("bridge", 0), "NYE"), S(79, 4, "caption", ("bridge", 0), "2027"),
        S(81, 4, "adlib", ("bridge", 0)),
        *[S(b, 4, "line", ("refrain", 1), refrain2.get(b)) for b in range(92, 99)],
        *[S(b, 4, "line", ("pre-drop", 2), pre3.get(b)) for b in range(99, 106)],
        S(106, 2, "hook", ("pre-drop", 2), HOOK),
    ]


TAGS = {"intro": "intro", "predrop": "pre-drop", "prechorus": "pre-drop", "build": "pre-drop", "drop": "drop",
        "chorus": "drop", "refrain": "refrain", "verse": "refrain", "hook": "refrain", "bridge": "bridge"}
FURNITURE = re.compile(r"(?i)^(\d+\s+contributors?.*|translations?|you might also like|\d*embed|see .* live.*)$")


@dataclass
class Line:
    text: str                 # the sung words ("" if the line was only an aside)
    asides: list[str]         # the bracketed ad-libs on it


def parse_lyrics(text: str) -> tuple[list[tuple[str | None, list[Line]]], dict[float, str]]:
    """A pasted lyrics page -> ([(section tag or None, its lines)], {bar: pinned line}). Section headers
    ([Refrain: Singer]) become tags, (bracketed) words become asides, and the page's furniture is dropped: a
    first line ending in "Lyrics", "N Contributors", "Translations", "You might also like", "Embed" (also when
    it is glued to the end of the last line), blank lines and # comments."""
    sections: list[tuple[str | None, list[Line]]] = [(None, [])]
    pinned: dict[float, str] = {}
    first = True
    for raw in (text or "").splitlines():
        line = re.sub(r"\d*Embed$", "", raw.strip()).strip()
        if not line or line.startswith("#") or FURNITURE.match(line):
            continue
        if first and line.lower().endswith(" lyrics"):
            first = False
            continue
        first = False
        pin = re.match(r"(?i)bar\s+(\d+(?:\.\d+)?)\s*:\s*(.+)", line)
        if pin:
            pinned[float(pin.group(1))] = pin.group(2).strip()
            continue
        header = re.match(r"^\[([^\]:]+)(?::[^\]]*)?\]$", line)
        if header:
            tag = re.sub(r"[^a-z]", "", header.group(1).lower())
            sections.append((TAGS.get(tag, tag), []))
            continue
        asides = [a.strip() for a in re.findall(r"\(([^)]*)\)", line) if a.strip()]
        sung = re.sub(r"\s+", " ", re.sub(r"\([^)]*\)", " ", line)).strip()
        sections[-1][1].append(Line(sung, asides))
    return [s for s in sections if s[1]], pinned


def _same(a: str | None, b: str | None) -> bool:
    key = lambda t: re.sub(r"[^a-z0-9]", "", (t or "").lower())
    return key(a) == key(b) != ""


def lyrics_source() -> str:
    """Your lines: settings.DELILAH_LYRICS, else music/delilah-lyrics.txt if it is there, else nothing."""
    if settings.DELILAH_LYRICS.strip():
        return settings.DELILAH_LYRICS
    return LYRICS_FILE.read_text() if LYRICS_FILE.is_file() else ""


def slots(lyrics: str | None = None) -> tuple[list[Slot], list[str]]:
    """The phrase slots with their words and looks, and notes about anything that had no room.
    lyrics: the pasted text ("" = none); None reads lyrics_source()."""
    out, notes = _slots(), []
    sections, pinned = parse_lyrics(lyrics_source() if lyrics is None else lyrics)

    def give(slot: Slot, text: str) -> None:
        slot.text, slot.yours = text, True

    def fill(pool: list[Slot], lines: list[Line], name: str) -> None:
        """Lines into a pool of slots in order: the title phrase to the pool's hook slots, asides to its ad-lib
        slots, everything else to its line and caption slots (a pool with only a hook slot gives it away)."""
        free = {k: [s for s in pool if not s.yours and s.kind in kinds]
                for k, kinds in (("hook", ("hook",)), ("line", ("line", "caption")), ("adlib", ("adlib",)))}
        for n, line in enumerate(lines, 1):
            if line.text:
                kind = "hook" if _same(line.text, HOOK) and free["hook"] else "line"
                if not free[kind]:
                    kind = "hook" if free["hook"] and not _same(line.text, HOOK) and not free["line"] else None
                if kind and free[kind]:
                    give(free[kind].pop(0), line.text)
                else:
                    notes.append(f"{name}, line {n}: no vocal phrase left for it (not shown)")
            for aside in line.asides:
                if free["adlib"]:
                    give(free["adlib"].pop(0), aside)
                else:
                    notes.append(f"{name}, line {n}: no room for its ad-lib (skipped)")

    seen: dict[str, int] = {}
    for tag, lines in sections:
        if tag is None:
            continue
        nth = seen.get(tag, 0)
        seen[tag] = nth + 1
        pool = [s for s in out if s.section == (tag, nth)]
        if pool:
            fill(pool, lines, f"{tag} {nth + 1}")
        else:
            notes.append(f"{tag} {nth + 1}: the song has no such section here ({len(lines)} line(s) not shown)")
    loose = [line for tag, lines in sections if tag is None for line in lines]
    if loose:
        fill(out, loose, "unsectioned")
    for at, line in pinned.items():
        slot = min(out, key=lambda s: abs(s.bar - at))
        if slot.bar != at:
            notes.append(f"bar {at:g} has no vocal phrase: its line went to the nearest one, bar {slot.bar:g}")
        give(slot, line)

    for slot in out:
        if slot.kind == "adlib" and slot.text and len(slot.text) > 14:
            notes.append(f"bar {slot.bar:g}: the ad-lib is too long to read at that size (skipped)")
            slot.text, slot.yours = None, False

    # looks: every moment a different one; a run of the same line builds
    looks = motion.Looks()
    captions = motion.Looks(styles=("write",), fonts=("Times Roman", "Futural", "Times Italic", "Futural"),
                            schemes=("cyan", "ice", "aqua", "royal", "frost"))
    for slot in out:
        if slot.kind == "adlib":
            slot.look = Look("whisper", "Times Italic", "blue")
        elif slot.kind == "caption":
            slot.look = captions.next()
        elif slot.kind == "line":
            slot.look = looks.next()
    said = [s for s in out if s.text and s.kind == "line"]
    i = 0
    while i < len(said):
        j = i
        while j + 1 < len(said) and _same(said[j + 1].text, said[i].text) and said[j + 1].section == said[i].section:
            j += 1
        run = said[i:j + 1]
        if len(run) >= 4:      # a long run: every other repeat is left to the beams (two of three into a drop,
            every = 3 if run[0].section[0] == "pre-drop" else 2          # where the strobes have to accelerate)
            for r, slot in enumerate(run):
                slot.rest = (len(run) - 1 - r) % every != 0
            run = [slot for slot in run if not slot.rest]
        for r, slot in enumerate(run if j > i else []):
            slot.look = motion.building(slot.look, r, len(run))
        i = j + 1

    # word groups on the half bars only where the next phrase still has time to be sent (worked out backwards)
    filled = [s for s in out if s.text and not s.rest]
    need = [0] * len(filled)           # the points each one's first frame needs
    for k in range(len(filled) - 1, -1, -1):
        s, nxt = filled[k], filled[k + 1] if k + 1 < len(filled) else None
        gap = (nxt.bar - s.bar) * 4 if nxt else 99
        two = motion.groups(s.text, 2, "Futural", G.budget(2))
        s.half = (s.kind == "line" and s.beats >= 4 and len(two) == 2 and gap <= 4 and nxt.kind in ("line", "hook")
                  and all(motion.readable(g, "Futural", G.budget(2)) for g in two) and G.budget(gap - 2) >= need[k + 1])
        need[k] = round(motion.floor_cost(two[0] if s.half else s.text, "Futural") * 1.1)
        if not s.half and need[k] > 150:
            notes.append(f"bar {s.bar:g}: the line is too long for one frame; its end is cut")
    return out, notes


def slot_report(lyrics: str | None = None, words: bool = True) -> str:
    """Which bar and time each phrase slot plays and how it is dressed. words=False prints lengths, not text."""
    table, notes = slots(lyrics)
    rows = [f"  {'bar':>5}  {'time':>6}  {'section':10} {'kind':7} {'whose':5}  {'style':10} {'font':12} {'colours':8} {'size':>4}  "
            + ("words" if words else "letters")]
    for s in table:
        t = bar(s.bar)
        look = s.look or Look("-", "-", "-")
        style = "(authored)" if s.kind == "hook" else look.style + ("/2" if s.half else "")
        rows.append(f"  {s.bar:5g}  {int(t // 60)}:{t % 60:04.1f}  {s.section[0] + ' ' + str(s.section[1] + 1):10} {s.kind:7} "
                    f"{'yours' if s.yours else 'ours' if s.text else '-':5}  {'(beams)' if s.rest else style:10} {look.font:12} {look.scheme:8} "
                    f"{look.scale:4.2f}  {(s.text if words else len(s.text)) if s.text else '(beams)'}")
    return "\n".join(rows + [f"  note: {n}" for n in notes])


# --- the score --------------------------------------------------------------------------------------------------

class Score:
    """The cue list being written. Every method takes a bar (and a beat) and adds what lands there."""

    def __init__(self, table: list[Slot]) -> None:
        self.cues: list[show.Cue] = []
        self.slots = {s.bar: s for s in table}

    def _add(self, cue: show.Cue, **tags) -> show.Cue:
        for k, v in tags.items():
            setattr(cue, k, v)
        self.cues.append(cue)
        return cue

    def lead(self, at: float) -> float:
        """Beats since the cue before time `at` (how long there is to send a frame that lands then)."""
        before = [c.at for c in self.cues if c.at < at - 1e-6]
        return min(4.0, (at - max(before)) / BEAT) if before else 4.0

    def beams(self, n: float, label: str, specs: list[tuple], beats: float = 4, beat: float = 0) -> show.Cue:
        """A pattern (motion.py) as a Program list locked to `beats`, landing on bar n + beat."""
        scenes = G.fit(specs, beats) if len(specs) > 1 else G.hold(specs[0])
        return self._add(show.program(bar(n, beat), label, scenes), scenes=scenes)

    def halves(self, n: float, label: str, first: list[tuple], second: list[tuple]) -> None:
        """Two patterns in one bar: the configuration changes on the half bar."""
        a, _, b = label.partition(" / ")
        head = a.split(": ")[0] + ": " if ": " in a else ""
        self.beams(n, a, first[:len(first) // 2] if len(first) > 4 else first, 2)
        self.beams(n, head + (b or a), second[:len(second) // 2] if len(second) > 4 else second, 2, beat=2)

    def riser(self, n: float, label: str, lit, beats: float = 4, start: float = 0.3, end: float = 0.1, beat: float = 0,
              between=None):
        scenes = G.riser(lit, beats, start, end, between)
        return self._add(show.program(bar(n, beat), label, scenes), scenes=scenes)

    def frame(self, n: float, label: str, points, motion_=None, beat: float = 0, text: str | None = None) -> show.Cue:
        return self._add(show.frame(bar(n, beat), label, points, motion_), text=text)

    def words(self, n: float, label: str, text: str, look: Look, beats: float, beat: float = 0, single: bool = True,
              private: bool = False) -> None:
        """A text moment: `text` dressed as `look` (see motion.STYLES), its frames landing on the beat.
        private: keep the words out of the cue's label (your own lines are yours)."""
        quote = "" if private else f" '{text}'"
        lead = self.lead(bar(n, beat))
        if motion.cost(text, "Futural") <= G.budget(3):     # short enough for 114 points: sent in a second, so
            lead = min(lead, 3)                             # it stands whole for longer before the next arrives
        for step in motion.text_steps(text, look, G, beats, lead, single):
            self.frame(n, f"{label}:{quote} {step.note} ({look.font}, {look.scheme})", step.points, step.motion,
                       beat + step.beat, text=text)

    def say(self, n: float, label: str = "Words") -> bool:
        """The vocal phrase at bar n, if it has words: True if it wrote something (else the caller plays beams)."""
        slot = self.slots[n]
        if not slot.text or slot.rest:
            return False
        whose = " (yours)" if slot.yours else ""
        self.words(int(n // 1), f"{label}{whose}, {slot.section[0]} {slot.section[1] + 1}", slot.text, slot.look, slot.beats,
                   (n % 1) * 4, single=not slot.half, private=slot.yours)
        return True

    def dark(self, at: float, label: str) -> show.Cue:
        return self._add(show.blackout(at, label))

    def drop(self, n: int, label: str, points, motion_, blackout: float = BLACKOUT) -> None:
        """`blackout` seconds of dark, then a drawn look that finishes arriving exactly on the downbeat."""
        cue = show.encode(show.frame(bar(n), label, points, motion_))
        self.dark(bar(n) - cue.seconds - blackout, f"blackout before bar {n}")
        self._add(cue, text=None)

    def hook_into(self, n: int, first: Look, second: Look, label: str, lead_in: bool = True) -> None:
        """The phrase sung into the drop at bar n (the title hook, unless you gave that slot another line).
        The singer starts "pull me out of" on the downbeat of the bar before the drop and lands "this" on its
        third beat (measured on the song, and flagged in review when it ran half a bar early). With room
        (lead_in) the first half lands on that downbeat and the punchline on beat 3; otherwise the whole phrase
        is one frame on the downbeat. Then a short blackout (HOOK_BLACKOUT: pass it to the drop)."""
        slot = self.slots[n - 1]
        text = slot.text or HOOK
        private = slot.yours and not _same(text, HOOK)
        parts = ["PULL ME OUT", "OF THIS"] if _same(text, HOOK) else motion.groups(text, 2, "Futural", G.budget(2))
        if lead_in and len(parts) == 2:
            self.words(n - 1, label, parts[0], first, 2, private=private)
            # 0.1 s ahead of beat 3: it writes itself in as it arrives, and the 0.3 s command gap needs the room
            self.words(n - 1, label, parts[1], second, 2, beat=1.75, private=private)
        else:
            self.words(n - 1, label, text, second, 2, private=private)


def _after(s: Score, n: int, label: str, specs: list[tuple]) -> None:
    """The bar after a drawn look at bar n: its pattern lands a beat early (a Program list needs three beats
    after a frame), its last beat first as a pickup, so its accents still fall on bar n + 1's beats."""
    s.beams(n, label, motion.pickup(specs)[:16], 5, beat=3)


def gold_end(specs: list[tuple]) -> list[tuple]:
    """Close a phrase: the last step of the bar is a gold starburst."""
    return specs[:-1] + [spec(motion.STAR12, color=GOLD, size=0)]


def knot(budget: int = 60, size: int = 300, y: int = 40):
    """The A-Knot, white and upright (the brand's rule), small enough to leave room for beams round it."""
    return brand.knot("white", size=size, y=y, budget=budget)


def _intro(s: Score) -> None:
    m = motion
    s.dark(-1.0, "dark")
    s.say(-0.75)
    if not s.say(0):
        s.beams(0, "Intro: ONE white sheet, turning and scanning", m.beam(WHITE, 0))
    if not s.say(1):
        s.beams(1, "Intro: the sheet tips over and scans the other way", m.beam(WHITE, 1))
    hook, aside = s.slots[2], s.slots[3]
    s.words(2, "Hook 1 (a word group on every half bar)", hook.text, Look("words" if " " in hook.text else "spell", "Futural", "frost"),
            4 if aside.text else 6, single=False, private=hook.yours and not _same(hook.text, HOOK))
    s.say(3, "Ad-lib")
    s.beams(4, "Intro: it doubles: an X opening to a cross, spinning", m.twin(BLUE, WHITE, 0))
    s.beams(5, "Intro: a rotor blade on the sixteenths", m.sweep(BLUE, WHITE, 0))
    s.beams(6, "Intro: four beams clicking round, pumping", busy(m.cross_click(BLUE, WHITE, 0)))
    s.beams(7, "Intro: a fan thrown side to side, scanning", m.fan_scan(BLUE, CYAN, 0))
    s.beams(8, "Intro: the fan widens", busy(m.fan_scan(BLUE, CYAN, 1), "twist"))
    s.beams(9, "Intro: a curtain of beams scans across", m.curtain(BLUE, WHITE, 0))
    s.beams(10, "Intro: the curtain woven into a lattice", busy(m.weave(BLUE, WHITE, 0)))
    s.beams(11, "Intro: the lattice flickers, on/off at a third of a beat", m.lattice(BLUE, WHITE, 0))
    s.beams(12, "Intro: violet creeps into the lattice", m.lattice(BLUE, VIOLET, 1))
    s.beams(13, "Intro: a ceiling and a floor, scanning", busy(m.rails(BLUE, WHITE, 0), "twist"))
    s.beams(14, "Intro: the scissor, violet and blue", busy(m.scissor(VIOLET, BLUE, 0)))
    star = lambda i: spec(m.STAR8, color=(WHITE, BLUE)[i % 2], rotate=(64 - 5 * i) % 65)
    s.riser(15, "Riser: the star strobes, the cuts tightening", star, 4, 0.3, 0.2)
    s.riser(16, "Riser: faster, into the hook", star, 6, 0.2, 0.1)
    s.hook_into(19, Look("write", "Futural", "white"), Look("hit", "Futural", "cyan"), "Hook 2")


def _drop1(s: Score) -> None:
    m = motion
    s.drop(19, "DROP 1: a sixteen-beam star, spinning and pumping", m.radial(16, ("white", "cyan")), {6: 215, 5: 110}, blackout=HOOK_BLACKOUT)
    _after(s, 19, "Drop 1: the star strobes at a third of a beat", m.star_strobe(WHITE, BLUE, 0))
    s.beams(21, "Drop 1: the lattice chase", m.lattice(BLUE, WHITE, 0))
    s.halves(22, "Drop 1: four beams click round / the fan scans", busy(m.cross_click(BLUE, WHITE, 0)),
             busy(m.fan_scan(BLUE, CYAN, 0), "twist"))
    s.beams(23, "Drop 1: one bar of violet", m.star_strobe(VIOLET, WHITE, 1))
    s.beams(24, "Drop 1: rings rush outwards, twice a beat", busy(m.tunnel(BLUE, WHITE, 0), "twist"))
    s.beams(25, "Drop 1: the woven lattice, a gold flash to close the phrase", gold_end(busy(m.weave(BLUE, WHITE, 1))))
    hook = s.slots[26]
    s.frame(26, f"Hook 3{' (yours)' if hook.yours else ''} (stacked, turning like a coin)",
            motion.block(hook.text, "Futural", "royal", 80), {8: 200}, text=hook.text)
    s.drop(27, "DROP 1 again: fans from both corners cross, tumbling", m.corner_fans(4, ("blue", "cyan", "white")), {7: 190})
    _after(s, 27, "Drop 1: lattice, a new cut", m.lattice(BLUE, WHITE, 2))
    s.beams(29, "Drop 1: curtains of beams scanning", busy(m.curtain(BLUE, WHITE, 0), "flip"))
    s.halves(30, "Drop 1: pinwheels / the scissor", busy(m.pinwheel(BLUE, WHITE, 0)), busy(m.scissor(BLUE, WHITE, 1)))
    s.beams(31, "Drop 1: four stars on the sixteenths", m.star_chase(WHITE, BLUE, 0))
    s.beams(32, "Drop 1: octagons rush at you", busy(m.gate_rush(BLUE, WHITE, 0), "twist"))
    s.halves(33, "Drop 1: the wide fan / lattice", busy(m.fan_scan(BLUE, CYAN, 2)), m.lattice(BLUE, WHITE, 1))
    s.beams(34, "Drop 1: ceiling and floor, a gold flash", gold_end(busy(m.rails(BLUE, WHITE, 1))))


def _refrain(s: Score) -> None:
    """Bars 35-42: the bass is gone and the refrain comes round seven times. Words on every phrase that has
    them; beams (liquid, quiet, but never still) on the others."""
    m = motion
    fills = {35: ("Refrain: liquid sky, rippling", m.liquid(BLUE, 0)),
             36: ("Refrain: beams in orbit", busy(m.orbit(BLUE, CYAN, 0), "twist")),
             37: ("Refrain: a sine wave slithers", m.liquid(CYAN, 1)),
             38: ("Refrain: petals turning", busy(m.bloom(BLUE, WHITE, 0))),
             39: ("Refrain: arches rippling", m.liquid(BLUE, 2)),
             40: ("Refrain: the iris, breathing, violet in it", m.iris(VIOLET, BLUE, 1)),
             41: ("Refrain: rings in orbit", busy(m.orbit(CYAN, WHITE, 1)))}
    words_before = False
    for n in range(35, 42):
        if s.say(n):
            words_before = True
        elif words_before:
            s.beams(n - 1, fills[n][0], motion.pickup(fills[n][1])[:16], 5, beat=3)
            words_before = False
        else:
            s.beams(n, *fills[n])
    s.hook_into(43, Look("tumble", "Futural", "ice"), Look("grow", "Times Italic", "champagne"), "Hook 4",
                lead_in=not s.slots[41].text or s.slots[41].rest)


def _drop2(s: Score) -> None:
    m = motion
    s.drop(43, "DROP 2: violet joins: a magenta and violet star", m.radial(16, ("purple", "red", "purple", "blue")), {6: 150, 5: 110}, blackout=HOOK_BLACKOUT)
    _after(s, 43, "Drop 2: the scissor opens and closes", busy(m.scissor(VIOLET, BLUE, 0)))
    s.beams(45, "Drop 2: octagons rushing at you", busy(m.gate_rush(BLUE, VIOLET, 0), "twist"))
    s.halves(46, "Drop 2: rings rush out / the scissor again", busy(m.tunnel(VIOLET, WHITE, 0), "twist"),
             busy(m.scissor(VIOLET, BLUE, 1)))
    s.beams(47, "Drop 2: the iris and the swirl, spinning", busy(m.iris(VIOLET, WHITE, 0)))
    s.beams(48, "Drop 2: squares rush at you, magenta creeping in", busy(m.gate_rush(VIOLET, MAGENTA, 1), "twist"))
    s.beams(49, "Drop 2: lattice chase, a gold flash", gold_end(m.lattice(VIOLET, WHITE, 1)))
    hook = s.slots[50]
    s.words(50, f"Hook 5{' (yours)' if hook.yours else ''} (spinning flat on the wall)", hook.text,
            Look("spin", "Times Roman", "dusk"), 3, private=hook.yours and not _same(hook.text, HOOK))
    _after(s, 50, "Drop 2: the star strobes (the peak)", m.star_strobe(WHITE, VIOLET, 1))
    s.halves(52, "Drop 2: pinwheels / rings falling inwards", busy(m.pinwheel(VIOLET, WHITE, 1)),
             busy(m.tunnel(MAGENTA, WHITE, 1), "twist"))
    s.beams(53, "Drop 2: the scissor in magenta", busy(m.scissor(MAGENTA, VIOLET, 2), "flip"))
    s.beams(54, "Drop 2: the star strobes, a gold flash", gold_end(m.star_strobe(VIOLET, WHITE, 2)))
    # riser: the bass drops out; rings collapse as a strobe that keeps tightening
    ring = lambda i: spec(m.RING, "arcs", color=(VIOLET, WHITE)[i % 2], size=(0, 60, 120, 180)[i % 4], rotate=200)
    star = lambda i: spec(m.STAR12, color=WHITE, rotate=(64 - 7 * i) % 65)
    if not s.say(55):
        s.riser(55, "Riser: rings collapsing, on and off", ring, 4, 0.3, 0.2)
    if s.say(56):
        s.riser(56, "Riser: a sixteenth strobe", star, 3, 0.1, 0.1, beat=3)
    else:
        s.riser(56, "Riser: the cuts tighten", ring, 4, 0.2, 0.1)
        s.riser(57, "Riser: a sixteenth strobe", star, 2, 0.1, 0.1)
    s.words(57, "Into drop 3", "NYE", Look("wave", "Futural", "royal"), 2, beat=2)
    s.words(58, "Into drop 3", "2027", Look("zoom", "Roman Duplex", "red"), 2)


def _drop3(s: Score) -> None:
    m = motion
    s.drop(59, "DROP 3: red and magenta curtains of beams", art.combine(
        m.posts((-320, -240, -160, 160, 240, 320), "red"), m.posts((-80, 0, 80), "purple")), {8: 215})
    _after(s, 59, "Drop 3: red curtains scanning", busy(m.curtain(RED, WHITE, 1), "flip"))
    s.beams(61, "Drop 3: pinwheels flat out", busy(m.pinwheel(MAGENTA, WHITE, 0)))
    s.halves(62, "Drop 3: ceiling and floor / magenta curtains", busy(m.rails(RED, WHITE, 2)),
             busy(m.curtain(MAGENTA, WHITE, 2), "twist"))
    s.beams(63, "Drop 3: steps and zigzags running sideways", busy(m.ladder(RED, WHITE, 0)))
    s.beams(64, "Drop 3: the woven lattice in magenta", busy(m.weave(MAGENTA, WHITE, 1), "twist"))
    s.halves(65, "Drop 3: pinwheels / the star strobes", busy(m.pinwheel(RED, WHITE, 1)), m.star_strobe(RED, WHITE, 0))
    s.beams(66, "Drop 3: taking away: star, cross, V, one sheet", busy(m.take_away(RED, WHITE), "twist"))


def _wall_show(s: Score) -> None:
    """The breath, then the Wall Show: the A-Knot stays put and beams join it one element at a time."""
    m = motion
    s.dark(bar(67), "silence")
    one = [((-320, -320), (40, 60))]
    s.frame(67, "The breath: one thin violet beam, turning slowly", m.segs(one, "purple"), {8: 150}, beat=3)
    s.frame(69, "The breath: a second beam answers", art.combine(m.segs(one, "purple"), m.segs([((320, -320), (-40, 60))], "blue")),
            {8: 165})
    for n, label, look in ((70, "handwritten", Look("write", "Script", "white")), (71, "turning over", Look("coin", "Cursive", "royal"))):
        slot = s.slots[n]
        if slot.text:
            s.words(n, f"Bridge{' (yours)' if slot.yours else ''}, {label}", slot.text, look, 4, private=slot.yours)

    def wall(n: float, label: str, beams, motion_, beat: float = 0, budget: int = 50):
        """The knot first (so it is redrawn first and never seems to leave), its beams, and the caption or
        ad-lib if one is due on this bar."""
        slot = s.slots.get(n) if beat == 0 else None
        parts, text = [knot(budget), *beams], None
        if slot is not None and slot.text:
            text, small = slot.text, slot.kind == "adlib"
            parts.append(motion.lettering(text, slot.look.font, slot.look.scheme, 46 if small else 60, y=288, budget=56,
                                          width=200 if small else 290))
            label += f"; {'ad-lib' if small else 'caption'}{' (yours)' if slot.yours else ''} ({slot.look.font}, {slot.look.scheme})"
        points = motion.hard_fit(art.combine(*parts), G.budget(s.lead(bar(n, beat))))
        s.frame(n, f"Wall show: {label}", points, motion_, beat, text=text)

    shimmer, breathe, sway = {5: 110, 11: 45}, {5: 110}, {5: 205}        # it all breathes on the half bar; never a turn
    fan = lambda per, reach, colors=("blue", "cyan"): m.corner_fans(per, colors, reach)
    ring = lambda segments=20: art.to_points([art.circle(196, cy=40, segments=segments)], m.C["cyan"], steps=2)
    cross = [((-320, 320), (-200, 215)), ((320, 320), (200, 215)), ((-320, -200), (-215, -120)), ((320, -200), (215, -120))]
    wall(72, "the A-Knot, alone", [], shimmer, budget=80)
    wall(73, "one beam beside it", [m.posts((-300,), "purple")], shimmer)
    wall(74, "a beam from the left corner", [m.posts((-300,), "purple"), m.segs([((-320, -320), (-150, -90))], "blue")], sway)
    wall(75, "and one from the right", [m.posts((-300, 300), "purple"), fan(1, 0.3, ("blue",))], breathe)
    wall(76, "fans rise from both corners", [fan(2, 0.3)], shimmer)
    if not s.slots[77].text:
        wall(76, "the fans reach further", [fan(2, 0.42, ("cyan", "blue"))], breathe, beat=2, budget=36)
    wall(77, "three a side, posts at the edges", [fan(3, 0.33), m.posts((-320, 320), "white")], sway)
    wall(78, "a ring builds round the mark", [ring()], breathe)
    wall(79, "the ring between posts", [ring(16), m.posts((-320, 320), "blue")], shimmer)
    wall(80, "everything falls away: the mark, breathing", [], breathe, budget=80)
    wall(81, "posts scan in from the edges", [m.posts((-320, 320), "blue")], shimmer)
    wall(82, "closer", [m.posts((-250, 250), "cyan"), m.posts((-320, 320), "blue")], sway, budget=40)
    wall(82, "an X behind them", [m.segs(cross, "blue"), m.posts((-250, 250), "cyan")], shimmer, beat=2, budget=40)
    wall(83, "the X behind curtains of beams", [m.segs(cross, "blue"), m.posts((-320, -280, 280, 320), "white")], breathe, budget=40)
    for i, x in enumerate((190, 250, 300)):     # curtains sweep outwards, a step every half bar
        wall(84 + i // 2, "curtains sweep " + ("out", "further", "wide")[i],
             [m.posts((-x, -x + 22, x - 22, x), ("purple", "blue")[i % 2])], shimmer, beat=2 * (i % 2), budget=40)
    wall(86, "the ring comes back with an ice edge", [brand.gradient(ring(20), "ice", 0)], sway, budget=36)
    wall(86, "fans join the ring", [brand.gradient(ring(14), "ice", 0), fan(1, 0.26)], shimmer, beat=2, budget=36)
    wall(87, "more fans", [brand.gradient(ring(12), "ice", 0), fan(2, 0.28)], breathe, budget=36)
    wall(88, "ring, fans and posts: the whole frame", [ring(18), fan(3, 0.3, ("blue", "purple")), m.posts((-320, 320), "white")],
         sway, budget=40)


def _build(s: Score) -> None:
    """Bars 89-106, the most kinetic stretch before THE drop. The beams multiply (one, two, four, a fan, a
    lattice, stars), then the percussion drops out and everything becomes a strobe that keeps accelerating.
    The refrain is sung over all of it: its words take every other bar, bigger and faster each time, and the
    strobes fill the bars between (landing a beat early, as a pickup, since they follow a drawn frame)."""
    m = motion
    ring = lambda k: lambda i: spec(m.RING, "arcs", color=(WHITE, BLUE)[(i + k) % 2], size=max(0, 200 - 28 * (i + k) % 220),
                                   rotate=180, hmove=205, vmove=215)
    star = lambda k: lambda i: spec((m.STAR12, m.STAR8, m.WEDGES)[k % 3], color=(WHITE, CYAN, VIOLET)[(i + k) % 3],
                                   rotate=(64 - 7 * i) % 65, zoom=230, hmove=(0, 215)[k % 2])
    echo = lambda i: spec(m.STAR4, color=(BLUE, VIOLET)[i % 2], size=120, rotate=235, zoom=220)
    bars = lambda k: lambda i: spec(m.BARS, color=(WHITE, BLUE)[i % 2], rotate=(64, 32)[(i + k) % 2], hmove=230, zoom=215)
    s.beams(89, "Build: one beam, scanning", busy(m.beam(WHITE, 2) * 4, "flip"))
    s.beams(90, "Build: two: the X spins", busy(m.twin(BLUE, WHITE, 1) * 2))
    s.beams(91, "Build: four, clicking round", busy(m.cross_click(BLUE, WHITE, 0)))
    fills = {92: ("Build: a rotor blade on the sixteenths", m.sweep(BLUE, WHITE, 1)),
             93: ("Build: a fan, scanning", busy(m.fan_scan(BLUE, CYAN, 1))),
             94: ("Build: curtains", busy(m.curtain(BLUE, WHITE, 2), "flip")),
             95: ("Build: the lattice chase", m.lattice(BLUE, WHITE, 0)),
             96: ("Build: the lattice, violet in it", m.lattice(BLUE, VIOLET, 2)),
             97: ("Build: four stars on the sixteenths", m.star_chase(WHITE, BLUE, 1)),
             98: ("Build: the star, strobing", m.star_strobe(WHITE, VIOLET, 1)),
             # tension: the percussion drops out; (what strobes, the gap between flashes at its start and end)
             99: ("Tension: rings on and off", ring(0), 0.3, 0.2),
             100: ("Tension: the rings close in", ring(2), 0.2, 0.2),
             101: ("Tension: curtains strobe, tighter", bars(0), 0.2, 0.2),
             102: ("Tension: the star strobes, tighter", star(0), 0.2, 0.1),
             103: ("Tension: tighter still", star(1), 0.2, 0.1),
             104: ("Tension: a sixteenth strobe", bars(1), 0.1, 0.1),
             105: ("Tension: flat out", star(2), 0.1, 0.1)}
    lead_in = not (s.slots[105].text and not s.slots[105].rest)
    words_before = False
    for n in range(92, 106):
        if s.say(n):
            words_before = True
            continue
        at, beat = (n - 1, 3) if words_before else (n, 0)       # after words: a beat early, five beats long
        beats = (5 if words_before else 4) - (2 if n == 105 and lead_in else 0)
        label, lit, *gaps = fills[n]
        if gaps:        # until the last two bars the gaps between flashes are a second, smaller look, not dark
            s.riser(at, label, lit, beats, *gaps, beat=beat, between=echo if n < 104 else None)
        else:
            s.beams(at, label, (motion.pickup(lit) if words_before else lit)[:16], beats, beat=beat)
        words_before = False
    s.hook_into(107, Look("roll", "Futural", "frost"), Look("hit", "Futural", "gold"), "Hook 8 (the big one)", lead_in=lead_in)


def _the_drop(s: Score) -> None:
    m, r = motion, motion.rainbow
    six = ("red", "yellow", "green", "cyan", "blue", "purple")
    s.drop(107, "THE DROP: the whole rainbow at last: a sixteen-beam star", m.radial(16, six + ("white", "cyan")), {6: 225, 5: 110}, blackout=HOOK_BLACKOUT)
    _after(s, 107, "The drop: starbursts and rings, a colour an eighth", m.burst(RAINBOW, 0)[:8])
    s.beams(109, "The drop: the rainbow star strobes", r(m.star_strobe, 0))
    s.halves(110, "The drop: rainbow curtains / colour cuts", busy(r(m.curtain, 0), "flip"), m.burst(RAINBOW, 3))
    s.beams(111, "The drop: the lattice chase in every colour", r(m.lattice, 1))
    s.beams(112, "The drop: rainbow rings rushing out", busy(r(m.tunnel, 0), "twist"))
    s.halves(113, "The drop: pinwheels / the fan, every beam its own colour", busy(r(m.pinwheel, 0)), busy(r(m.fan_scan, 0), "twist"))
    s.beams(114, "The drop: colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 5)))
    s.frame(115, "The drop: 2027, every digit its own colour, riding a wave", art.fit_point_budget(year_rainbow("2027"), 110),
            {11: 150}, text="2027")
    _after(s, 115, "The drop: the woven lattice, rainbow", r(m.weave, 1))
    s.beams(117, "The drop: four stars on the sixteenths, rainbow", r(m.star_chase, 0))
    s.halves(118, "The drop: polygons rush at you / the scissor", busy(r(m.gate_rush, 0), "twist"), busy(r(m.scissor, 1)))
    s.beams(119, "The drop: colour cuts again, another order", m.burst(RAINBOW, 2))
    s.beams(120, "The drop: taking away: star, cross, V, one sheet", busy(m.take_away(OWN, WHITE), "twist"))
    # break: the bass leaves for two bars; the A-Knot, then the hook in every colour
    s.frame(121, "Break: the A-Knot inside a burst of rainbow rays", art.combine(knot(64, 330, 0), m.radial(12, six, 320, 240)), {5: 110})
    s.frame(122, "Hook 9 (stacked, a colour a word)", motion.block(HOOK, "Futural", "rainbow", 100), {11: 80}, text=HOOK)


def _last_push(s: Score) -> None:
    m, r = motion, motion.rainbow
    s.drop(123, "LAST PUSH: gold and red fans from every corner", art.combine(
        m.corner_fans(3, ("yellow", "red")), m.corner_fans(2, ("red", "yellow"), 0.5, bottom=False)), {7: 200})
    _after(s, 123, "Last push: the lattice chase, red and gold", m.lattice(RED, GOLD, 0))
    s.beams(125, "Last push: gold curtains", busy(m.curtain(GOLD, WHITE, 1), "flip"))
    s.halves(126, "Last push: the gold star strobes / red pinwheels", m.star_strobe(GOLD, RED, 0), busy(m.pinwheel(RED, GOLD, 0)))
    s.beams(127, "Last push: the fan in every colour", busy(r(m.fan_scan, 1), "twist"))
    s.beams(128, "Last push: rings, gold and red", busy(m.tunnel(GOLD, RED, 2), "twist"))
    s.halves(129, "Last push: colour cuts / rainbow stars", m.burst(RAINBOW, 4), r(m.star_chase, 1))
    s.beams(130, "Last push: the last colour cuts, a gold flash", gold_end(m.burst(RAINBOW, 6)))
    # outro: it takes itself apart, back to the one sheet it began with; then the thanks
    s.beams(131, "Outro: eight beams clicking round", busy(m.cross_click(BLUE, WHITE, 1)))
    s.beams(132, "Outro: a fan, scanning", m.fan_scan(BLUE, CYAN, 0))
    s.frame(133, "Outro: the A-Knot, breathing", knot(90, 420, 0), {5: 110})
    # Each credit holds two bars: a full line takes about 1.25 s to arrive and trace in, so one bar left it
    # readable for barely half a second. These go to the artists, so they must read.
    s.words(134, "Credit", CREDITS[0], Look("wave", "Futural", "frost"), 8)
    s.words(136, "Credit", CREDITS[1], Look("wave", "Futural", "aqua"), 8)
    s.words(138, "The last word", "DELILAH", Look("write", "Times Italic", "frost"), 2)
    s.dark(DURATION - 0.5, "end")


def cues(lyrics: str | None = None) -> list[show.Cue]:
    """The whole show. lyrics: your pasted lines ("" = none); None reads lyrics_source()."""
    table, _ = slots(lyrics)
    s = Score(table)
    for section in (_intro, _drop1, _refrain, _drop2, _drop3, _wall_show, _build, _the_drop, _last_push):
        section(s)
    return show.build(show.chain(s.cues))


if __name__ == "__main__":
    import sys
    arg = next((a for a in sys.argv[1:] if not a.startswith("--")), None)
    pasted = Path(arg).read_text() if arg else ("" if "--ours" in sys.argv else None)
    if "--slots" in sys.argv:
        print("Vocal phrases (a header in your lyrics picks the section; its lines fill that section in order):")
        print(slot_report(pasted, words="--no-words" not in sys.argv))
    else:
        for cue in cues(pasted):
            print(f"{cue.at:7.2f}  {where(cue.at)}  {cue.seconds:.2f}s slack {cue.slack if cue.slack is not None else 0:+.2f}  {cue.label}")
