"""Lite music shows: a whole show for a song from its analysis and the look library, with no hand scoring.

The bespoke shows (shows/run.py, shows/delilah.py) are written bar by bar round a story. This is the tier below,
for a playlist: `tools.analyze_song` measures the song (grid, sections, drops, risers, vocal phrases) and `cues`
here turns that into a show by rule, every look drawn from shows/library.py:

  intro, break, outro   one calm look every two bars (a beam, a haze sheet, a slow figure), in the palette's
                        cool pair; the mark and the party name once each, where the song is quiet
  build                 a look a bar, climbing: one beam, two, a fan, a lattice; then it thins out
  into a drop           an accelerating strobe (the riser), about 0.75 s of dark, and a dense drawn look whole on
                        the downbeat
  drop                  a new configuration every bar or half bar; every 8-bar phrase a new colour pair and a
                        word or picture moment; the last bar of a phrase strobes into the next
  the biggest drop      the only place the whole rainbow is allowed
  words                 with a lyrics page (music/<slug>-lyrics.txt, read at run time, never in the repo): the key
                        word of each sung line lands on a vocal onset, in a new entrance, font and colour each
                        time, and a pictogram first where the word has one (KEYWORD_ICONS). Without: the title.
                        A page with a time on every line (LRC, as tools.find_lyrics brings) is followed to the time.
  the end               the artists and the title, two bars each, then dark

A lite song is an entry in shows/lite_songs.json (see `Song`): slug, title, artist, and optional overrides
(palette, seed, drops, sung, keywords). `tools.lite` analyses, builds, validates and renders one.

    from shows import lite
    show_cues = lite.cues(analysis, lyrics=page_text, seed=3, palette="jungle", title="Run!", artist="MPH")
    lite.validate(show_cues, analysis)          # [] when every rule above holds
"""

from __future__ import annotations

import bisect
import itertools
import json
import math
import random
import re
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

from lightelf import art, show

from . import library, motion
from .lyrics import parse_lyrics, timed_lines

ROOT = Path(__file__).resolve().parent.parent
SONGS_FILE = Path(__file__).with_name("lite_songs.json")     # the public examples
MY_SONGS_FILE = ROOT / "music" / "lite_songs.json"            # your own songs: private, like the MP3s beside it
ANALYSIS_DIR = ROOT / "music" / "analysis"
ANALYSIS_VERSION = 3                    # tools.analyze_song.VERSION (not imported: that module needs numpy)

BLACKOUT = 0.75                         # seconds of dark before a drop
FIT = show.COMMAND_GAP_SECONDS + show.MIN_SLACK_SECONDS + 0.012      # from one cue landing to the next one's send
PHRASE = 8                              # bars
CREDIT_BARS = 2                         # each credit stays up this long (a full line takes over a second to arrive)
RAINBOW = ("red", "yellow", "green", "cyan", "blue", "purple")

# name -> the calm pair, the drop pairs (one per phrase, in turn), text schemes (motion.SCHEMES), brand palette
PALETTES = {
    "ice": {"calm": ("cyan", "blue"), "drops": (("cyan", "white"), ("cyan", "blue"), ("white", "purple"), ("purple", "cyan")),
            "text": ("ice", "frost", "aqua", "white", "royal", "cyan"), "brand": "ice"},
    "ember": {"calm": ("purple", "red"), "drops": (("red", "white"), ("yellow", "red"), ("white", "red"), ("purple", "yellow")),
              "text": ("fire", "alarm", "dusk", "champagne", "sunset", "red"), "brand": "sunset"},
    "jungle": {"calm": ("green", "cyan"), "drops": (("green", "white"), ("cyan", "green"), ("white", "green"), ("yellow", "green")),
               "text": ("mint", "toxic", "lime", "white", "aqua", "green"), "brand": "jungle"},
    "violet": {"calm": ("purple", "blue"), "drops": (("purple", "white"), ("purple", "blue"), ("white", "cyan"), ("red", "purple")),
               "text": ("royal", "dusk", "neon", "frost", "violet", "white"), "brand": "royal"},
    "gold": {"calm": ("yellow", "blue"), "drops": (("yellow", "white"), ("white", "blue"), ("yellow", "red"), ("cyan", "yellow")),
             "text": ("champagne", "gold", "frost", "fire", "white", "aqua"), "brand": "gold"},
}

# --- words -----------------------------------------------------------------------------------------------------------

# A sung word -> the pictogram that draws it (shows/icons.py, by its library name). Ordinary words only: grow it
# as songs need it. Draw the feeling, not a substance.
_ICON_WORDS = {
    "heart": "heart hearts love loved lover lovers loving lovin adore darling crush",
    "skull": "dead die died dying death kill killed killer killing ghost grave poison danger",
    "eye": "eye see seen look watch stare vision sight",
    "eyes": "eyes seeing looking lookin watching watchin staring blind",
    "dizzy": "dizzy woozy faded wasted hazy blurry blur",
    "spiral": "spin spinning spinnin spiral round around twist twisted circles circle swirl turning",
    "hand": "hand wave waving holding grab",
    "hands": "hands clap clapping applause",
    "fingers": "count counting numbers",
    "flag": "finish win winner winning won race racing champion",
    "ecg": "pulse heartbeat alive life living",
    "runner": "run runs running runnin ran runner chase chasing chased escape fast faster hurry rush sprint",
    "stopwatch": "time clock minute minutes seconds hour hours waiting late midnight tonight",
    "room": "room walls wall house home inside",
    "person": "man boy girl woman somebody someone alone lonely",
    "people": "people friends friend crowd everybody everyone gang crew family",
    "stranger": "stranger strangers nobody anybody anyone",
    "question": "why question wonder wondering",
    "exclaim": "hey stop listen warning",
    "pin": "place town city street streets london",
    "compass": "lost direction north south",
    "lungs": "breathe breathing breath air",
    "wave": "ocean sea water waves river swim swimming drown drowning tide rain",
    "bolt": "lightning thunder storm electric power energy shock shocked",
    "rocket": "fly flying high higher space rocket sky moon stars planet",
    "sparkle": "star shine shining diamond diamonds gold golden money cash rich glitter bright",
    "sparkles": "magic sparkle sparks lights light glow glowing dream dreams dreaming",
    "scribble": "mess messy mad chaos wild trouble confused crazy insane",
    "arrow": "forward away leave leaving gone",
    "slump": "tired sad cry crying sleep sleeping falling fall fell",
    "trapped": "stuck trapped caged prison locked",
    "cage": "cage",
    "rope": "pull pulling rope tie tied",
    "rescue": "save saved saving rescue help",
    "touch": "reach reaching touching",
    "bubble": "talk talking talkin call calling called phone speak words text",
    "speaker": "music sound sounds bass loud louder speaker speakers radio play playing tune volume",
    "metronome": "rhythm tempo tick",
    "note": "sing singing song songs melody note",
    "dancer": "dance dancing dancin dancer move moving movin jump jumping bounce groove skank shake",
    "couple": "together kiss kissing hug",
    "laugh": "laugh laughing smile smiling happy fun joy",
    "calm": "calm easy slow slowly peace quiet",
    "sun": "sun sunshine summer day days morning sunrise warm fire flame flames burn burning hot heat",
    "birds": "bird birds free freedom wings",
    "door": "door open outside exit",
    "tunnel": "tunnel deep deeper",
    "dancefloor": "floor dancefloor club party rave",
    "shock": "wow boom bang",
}
KEYWORD_ICONS = {word: f"icon:{name}" for name, words_ in _ICON_WORDS.items() for word in words_.split()}

# Everyday words that only hint at a picture: used when a line has no word from the map above, so that most
# sung lines still get a picture (a show led by pictures reads faster than one led by text).
_HINT_WORDS = {
    "question": "what where who how why maybe know wonder",
    "eyes": "saw looked watched double blur blurred blurry",
    "dizzy": "head dizzy",
    "door": "close closing closed open",
    "ecg": "chest pulse",
    "exclaim": "now never no",
    "arrow": "go going gone away out",
    "tally": "bit little more again",
    "slump": "down low",
    "hand": "hold held touch feel feeling take give",
    "bubble": "say said says tell told word",
    "person": "me myself you",
    "couple": "we us two",
    "stopwatch": "wait second times day days",
    "pin": "here there",
    "compass": "way find",
    "sparkle": "light lights",
    "heart": "baby want need",
    "spiral": "head mind",
    "lungs": "alive",
}
HINT_ICONS = {word: f"icon:{name}" for name, words_ in _HINT_WORDS.items() for word in words_.split()}
NUMBERS = frozenset("one two three four five six seven eight nine ten uno dos tres cuatro cinco un deux trois quatre "
                    "1 2 3 4 5 6 7 8 9 10".split())

STOPWORDS = frozenset("""a an the and or but if so of to in on at by for with from into onto up off over under as is are was
were be been being am do does did done have has had having i me my mine you your yours he him his she her hers it its we us
our they them their this that these those there here not no yes oh ooh ah yeah yea uh mm la na da im ive id ill youre youve
youll dont cant wont aint isnt its thats theres whats lets got get gets gonna gotta wanna just like really too very all
some any every each can could would should will shall may might must than then when while because cause til until again
ever never always only even still also back more most much many one""".split())


def _plain(word: str) -> str:
    return re.sub(r"[^a-z0-9]", "", word.lower())


def content_words(line: str) -> list[str]:
    """The words of a line worth showing, in order: not the little ones."""
    words_ = [w for w in (re.sub(r"[^A-Za-z0-9']", "", w) for w in line.split()) if w]
    kept = [w for w in words_ if _plain(w) not in STOPWORDS and len(_plain(w)) > 1]
    return kept or words_[-1:]


def is_count(line: str) -> bool:
    """A counted line (one, two, three...): mostly numbers."""
    words_ = [_plain(w) for w in line.split() if _plain(w)]
    return len(words_) >= 2 and sum(w in NUMBERS for w in words_) >= 0.6 * len(words_)


def key_word(line: str, repeat: int = 0, prefer=(), pictures=None) -> tuple[str, str | None]:
    """(the word to show, its pictogram's library id or None) for a sung line. A word with a pictogram wins, then a
    word the song's config prefers, then the last content word; a line with no pictured word falls back on the
    everyday hints (HINT_ICONS), looked for in all its words. A counted line is fingers going up, with no word
    (numbers are never put two to a frame: on the wall they arrive late and some never show). repeat: how many
    times this same line has come before: a repeated line shows its next word instead of the same one again.
    pictures: the song's own {word: icon name}."""
    if is_count(line):
        return "", "icon:fingers"
    own = {_plain(w): (i if ":" in i else f"icon:{i}") for w, i in (pictures or {}).items()}
    table = {**KEYWORD_ICONS, **own}

    def find(word: str, where: dict) -> str | None:
        """A word's picture, or its singular's (hearts, heart's)."""
        plain = _plain(word)
        return where.get(plain) or (where.get(plain[:-1]) if plain.endswith("s") else None)

    words_ = content_words(line)
    if not words_:
        return "", None
    prefer = {_plain(p) for p in prefer}
    pictured = [w for w in words_ if find(w, table)]
    wanted = [w for w in words_ if _plain(w) in prefer]
    order = pictured + [w for w in wanted if w not in pictured] + [w for w in reversed(words_) if w not in pictured and w not in wanted]
    word = order[repeat % len(order)]
    icon = find(word, table)
    if icon is None:                       # this word has none: a hint from anywhere in the line, else the line's own picture again
        hints = [h for h in (find(w, HINT_ICONS) for w in line.split()) if h] + [find(w, table) for w in pictured]
        icon = hints[repeat % len(hints)] if hints else None
    return word.upper(), icon


# --- what counts as a rainbow ---------------------------------------------------------------------------------------

def is_rainbow(cue: show.Cue) -> bool:
    """Whether a cue shows many colours at once or chases through them: a drawn frame in four or more colours, a
    Program list in the pictures' own colours, on the colour cycle, with the colour chase running, or stepping
    through four or more colours."""
    if cue.kind == show.FRAME:
        return len({p[2] for p in cue.points or [] if p[2]}) >= 4
    scenes = [s for s in getattr(cue, "scenes", None) or [] if s.group != "dots"]
    colours = {s.channels.get("color", motion.OWN) for s in scenes}
    return bool(scenes) and (bool(colours & {motion.OWN, motion.CYCLE}) or len(colours) >= 4
                             or any(s.channels.get("flow", 0) >= 128 for s in scenes))


def rainbow_span(analysis: dict) -> tuple[int, int]:
    """Bars [from, to) in which the rainbow is allowed: the biggest drop, and that same drop coming back after a
    bar's hole (not the next drop out of a build)."""
    drops = sorted(analysis["drops"], key=lambda d: d["bar"])
    biggest = next((d for d in drops if d.get("biggest")), None)
    if not biggest:
        return (0, 0)
    first = end = biggest["bar"]
    for s in analysis["sections"]:
        if s["label"] == "drop" and s["bar"] == end:
            again = next((d for d in drops if d["bar"] == s["bar"]), None)
            if s["bar"] > first and again is not None and again.get("main", True):
                break
            end = s["bar"] + s["bars"]
    return (first, end)


_POOLS: dict = {}


def pool(name: str) -> list[library.Entry]:
    """The library looks a lite show draws on for each job, worked out once: only looks that build, fit the wire
    and (asked for two colours) stay two colours, so the rainbow can be kept for the biggest drop."""
    if not _POOLS:
        grid = motion.Grid(130)
        skip = {"reserved", "festive", "safari", "vendor", "pulse-120", "signage", "sign", "time", "wrapper", "needs-text"}

        def plain(entry: library.Entry) -> bool:
            try:
                made = show.build(entry.cues(0.0, grid=grid, beats=4, colors=("blue", "white")))
            except (show.ShowError, ValueError, KeyError):
                return False
            return not any(is_rainbow(c) for c in made)

        def find(**query) -> list[library.Entry]:
            return [e for e in library.find(exclude=skip, **query) if plain(e)]

        dim = ("beam:take_away", "beam:spiral", "seq:liquid_sky", "reel:single_beam")      # next to nothing on the wall for seconds
        _POOLS["calm"] = [e for e in find(kind=("beam", "haze", "geo", "reel", "seq"), energy=(1, 3)) if e.id not in dim]
        _POOLS["beam"] = [e for e in find(kind="beam") if e.id not in ("beam:take_away", "beam:spiral")]
        _POOLS["hit"] = [e for e in find(kind=("haze", "geo", "reel", "nye"), tags={"frame"}, energy=(4, 5))
                         if (e.points or 999) <= 60 and "rainbow" not in e.id
                         and ink(e.cues(0.0, grid=grid, beats=4, colors=("cyan", "white"))[0].points) >= 1500]
        _POOLS["rainbow_hit"] = [library.get(i) for i in ("reel:rainbow_star", "reel:curtain_rainbow")]
        _POOLS["rainbow_frame"] = [library.get(i) for i in ("nye:peony", "nye:giant_burst", "logo:knot_rainbow")]
        _POOLS["text"] = [e for e in library.find(kind="text") if e.name not in ("words", "stack", "chase", "tilt", "spell", "whisper")
                          and not any(is_rainbow(c) for c in e.cues(0.0, grid=grid, beats=4, text="WORD", colors="ice", single=True))]
        _POOLS["party_icon"] = [e for e in library.find(kind="icon", tags={"party"}, exclude={"time"}, energy=(3, 5))
                                if all(sum(1 for p in c.points if p[2]) >= 16 for c in e.cues(0.0, grid=grid, beats=4, size=260))]
        _POOLS["logo"] = [e for e in library.find(kind="logo", tags={"knot"}, exclude={"reserved", "needs-text"}) if (e.points or 0) <= 115]
        _POOLS["party"] = [e for e in library.find(kind="logo", tags={"party"}) if (e.points or 999) <= 115] or [library.get("logo:initial_badge")]
    return _POOLS[name]


# --- what the projector itself cannot do (checked on the wall) -------------------------------------------------------

SIZE, WARP = 5, 11                      # frame motion channels: the size pulse / zoom, and the warp
SHORT_LIVED = 1.5                       # bars: a frame replaced sooner than this is short-lived


def waits(points: list) -> int:
    """How many blanked waits a frame has between its lit parts. A frame of parts timed by waits does not arrive
    on cue: while it comes in the projector loops what it has so far, waits included, so the early parts barely
    show. (A dark lead before one shape is fine, and so is a blank hop between strokes.)"""
    count = run = 0
    lit = False
    for p in points:
        if p[2] == 0:
            run += 1
        else:
            count += lit and run >= 12
            run, lit = 0, True
    return count


def ink(points: list | None) -> float:
    """How much line a frame draws (the lit path's length): a dot or a short stroke is next to nothing in a drop."""
    return sum(math.dist(a[:2], b[:2]) for a, b in zip(points, points[1:]) if b[2]) if points else 0.0


def steady(cues_: list[show.Cue], bar_seconds: float) -> None:
    """Take the size pulse off every frame that is replaced within SHORT_LIVED bars: caught mid-pulse it shows as
    a dot. It gets a gentle warp instead, unless it already moves some other way."""
    for cue, nxt in zip(cues_, cues_[1:] + [None]):
        if cue.kind != show.FRAME or not cue.cnf or not cue.cnf[SIZE]:
            continue
        if nxt is not None and nxt.at - cue.at < SHORT_LIVED * bar_seconds:
            cue.cnf = list(cue.cnf)
            cue.cnf[SIZE] = 0
            if not any(cue.cnf):
                cue.cnf[WARP] = 40
            cue.motion = "steady (short-lived: no size pulse)"


# --- the timeline: only what can be sent in time gets in -------------------------------------------------------------

class Timeline:
    """Cues in time order. `fits` says whether more cues can join without any two overlapping on the wire (the
    0.3 s command gap, each cue's own send time, the mode switch a Program list needs after a drawn frame)."""

    def __init__(self) -> None:
        self.cues: list[show.Cue] = []
        self.times: list[float] = []

    @staticmethod
    def seconds(cue: show.Cue, prev: show.Cue | None) -> float:
        if cue.kind != show.BUILTIN:
            if not cue.commands:
                show.encode(cue)
            return cue.seconds
        chained = prev is not None and show.is_program(prev) and show.is_program(cue)
        return show.cue_seconds(cue.commands[:1] if chained else cue.commands)

    def _ok(self, prev: show.Cue | None, cue: show.Cue) -> bool:
        return prev is None or cue.at - self.seconds(cue, prev) - prev.at >= FIT

    def fits(self, new: list[show.Cue]) -> bool:
        merged = self.cues
        for cue in new:
            i = bisect.bisect_right([c.at for c in merged], cue.at)
            if i and abs(merged[i - 1].at - cue.at) < 1e-6:
                return False
            merged = merged[:i] + [cue] + merged[i:]
        fresh = {id(c) for c in new}
        for i, cue in enumerate(merged):
            if id(cue) in fresh or (i and id(merged[i - 1]) in fresh):
                if not self._ok(merged[i - 1] if i else None, cue):
                    return False
        return True

    def add(self, new: list[show.Cue]) -> None:
        for cue in new:
            i = bisect.bisect_right(self.times, cue.at)
            self.cues.insert(i, cue)
            self.times.insert(i, cue.at)

    def before(self, at: float) -> show.Cue | None:
        i = bisect.bisect_left(self.times, at - 1e-6)
        return self.cues[i - 1] if i else None

    def after(self, at: float) -> show.Cue | None:
        i = bisect.bisect_right(self.times, at + 1e-6)
        return self.cues[i] if i < len(self.cues) else None


# --- the composer ----------------------------------------------------------------------------------------------------

@dataclass
class Word:
    """A word moment: where a sung line's key word lands. `source` names the line by section and index (never
    its text): ("pre-drop 1", 3)."""
    at: float
    text: str
    icon: str | None
    source: tuple
    snapped: bool = False          # on a measured vocal onset (else on the grid)
    placed: bool = False


class Composer:
    def __init__(self, analysis: dict, lyrics: str | None, seed, palette: str | None, title: str, artist: str,
                 credits: tuple | None, keywords=(), sung=None, brand: bool = True, pictures=None) -> None:
        self.a = analysis
        self.grid = motion.Grid(analysis["bpm"])
        self.beat = self.grid.beat
        self.bar_seconds = 4 * self.beat
        self.rng = random.Random(f"{analysis.get('slug', '')}:{seed}")
        self.palette_name = palette or self.rng.choice(sorted(PALETTES))
        self.palette = PALETTES[self.palette_name]
        self.title = title
        self.credits = tuple(c.upper() for c in (credits or [p.strip() for p in artist.split(",") if p.strip()]))
        self.keywords = tuple(keywords)
        self.pictures = dict(pictures or {})
        self.sung = [tuple(r) for r in sung] if sung else None
        self.brand = brand
        self.lyrics = lyrics or ""
        self.tl = Timeline()
        self.recent: deque = deque(maxlen=5)
        self.recent_text: deque = deque(maxlen=4)
        self.blocked: list[tuple[float, float, str]] = []
        self.picks = 0
        self.icon_uses: dict[str, int] = {}
        self.hooks: dict[int, Word] = {}
        self.recent_pictures: deque = deque(maxlen=3)
        self.words: list[Word] = []
        self.notes: list[str] = []
        self.sections = [dict(s) for s in analysis["sections"]]
        self.drops = sorted(analysis["drops"], key=lambda d: d["bar"])
        self.main = [d for d in self.drops if d.get("main", True)]
        self.biggest = next((d for d in self.drops if d.get("biggest")), None)
        self.rainbow_span = self._rainbow_span()
        loud = analysis["per_bar"]["loud"]
        self.last_bar = max([i + 1 for i, v in enumerate(loud) if v > 0.08] or [analysis["bars"]])
        self.end = analysis["duration"] - 0.5
        self.last_bar = min(self.last_bar, int((self.end - analysis["bar0"]) / self.bar_seconds))
        self.credit_items = [*self.credits, card_title(title)] if title else list(self.credits)
        self.credits_from = max(0, self.last_bar - CREDIT_BARS * len(self.credit_items))

    # -- time ---------------------------------------------------------------------------------------------------

    def bar(self, n: float, beat: float = 0) -> float:
        return self.a["bar0"] + n * self.bar_seconds + beat * self.beat

    def bar_at(self, t: float) -> float:
        return (t - self.a["bar0"]) / self.bar_seconds

    def section_at(self, n: float) -> dict:
        return next((s for s in self.sections if s["bar"] <= n < s["bar"] + s["bars"]), self.sections[-1])

    def _rainbow_span(self) -> tuple[float, float]:
        return rainbow_span(self.a)

    def in_rainbow(self, n: float) -> bool:
        return self.rainbow_span[0] <= n < self.rainbow_span[1] and n < self.credits_from

    def hold(self, at: float, beats: float) -> None:
        """Keep the fill off the wall for `beats` after `at`: something there has to be read."""
        self.blocked.append((at - 0.05, at + beats * self.beat, "hold"))

    def is_blocked(self, t: float, kinds=("drop", "credits")) -> bool:
        return any(a - 1e-6 <= t < b - 1e-6 for a, b, kind in self.blocked if kind in kinds)

    # -- placing ------------------------------------------------------------------------------------------------

    def colors(self, n: float) -> tuple:
        """The colour pair in force at bar n: the calm pair outside the drops, a pair per phrase inside them."""
        s = self.section_at(n)
        if s["label"] != "drop":
            return self.palette["calm"] if s["label"] != "build" else (self.palette["calm"][0], "white")
        phrase = self.drop_index(s) + int((n - s["bar"]) // PHRASE)
        return self.palette["drops"][phrase % len(self.palette["drops"])]

    def drop_index(self, section: dict) -> int:
        return sum(1 for s in self.sections if s["label"] == "drop" and s["bar"] < section["bar"])

    def make(self, look_id: str, at: float, beats: float, role: str, label: str | None = None, **how) -> list[show.Cue]:
        entry = library.get(look_id)
        made = entry.cues(at, grid=self.grid, beats=beats, label=label, **how)
        base = how.get("on", look_id)
        for cue in made:
            cue.role, cue.base, cue.bar = role, base if role != "riser" else f"riser:{base}", round(self.bar_at(cue.at), 3)
            cue.section = self.section_at(self.bar_at(at) + 1e-6)["label"]
            if cue.kind == show.FRAME and entry.kind == "text":
                cue.text = how.get("text")
        return made

    def put(self, made: list[show.Cue]) -> bool:
        """Add cues if every one can be sent in time (all or nothing)."""
        if not made or not self.tl.fits(made):
            return False
        if any(is_rainbow(c) and not self.in_rainbow(self.bar_at(c.at) + 1e-6) for c in made):   # (95.9999 is bar 96)
            return False                                          # every colour at once is kept for the biggest drop
        self.picks += 1
        for cue in made:
            cue.pick = self.picks
        self.tl.add(made)
        self.recent.append(made[0].base)
        return True

    def place(self, look_id: str, n: float, beat: float = 0, beats: float = 4, role: str = "fill", **how) -> bool:
        return self.put(self.make(look_id, self.bar(n, beat), beats, role, **how))

    def choose(self, entries: list[library.Entry], near: float | None = None, lo: int = 1, hi: int = 5,
               recent=None) -> library.Entry:
        """One of `entries` within an energy range, by the show's seed, not one used just now."""
        recent = self.recent if recent is None else recent
        fit = [e for e in entries if lo <= e.energy <= hi] or entries
        last = {recent[-1], recent[-1].removeprefix("riser:")} if recent and recent[-1] else set()
        fresh = ([e for e in fit if e.id not in recent and f"riser:{e.id}" not in recent]
                 or [e for e in fit if e.id not in last] or fit)          # all used lately: at least not the last one
        weights = [1 / (0.5 + abs(e.energy - near)) ** 2 for e in fresh] if near is not None else None
        return self.rng.choices(fresh, weights)[0]

    def dark(self, at: float, label: str, role: str = "blackout") -> show.Cue:
        cue = show.blackout(at, label, id="blackout:beat")
        cue.role, cue.base, cue.bar, cue.section, cue.pick = role, "blackout", round(self.bar_at(at), 3), "", 0
        show.encode(cue)
        self.tl.add([cue])
        return cue

    # -- the fixed points: drops, credits ---------------------------------------------------------------------------

    def score_drops(self) -> None:
        for d in self.drops:
            n, t = d["bar"], self.bar(d["bar"])
            if n >= self.credits_from or n < 1:
                continue
            rainbow = self.in_rainbow(n)
            pair = RAINBOW if rainbow else self.colors(n)
            entry = self.choose(pool("rainbow_hit" if rainbow else "hit"), near=5)
            hit = self.make(entry.id, t, 4, "drop", label=f"DROP (bar {n})", colors=None if rainbow else pair)[:1]
            show.encode(hit[0])
            before = self.section_at(n - 1)
            quiet = n - before["bar"] if before["label"] != "drop" else 1          # bars of run-up there are
            bars = max(1, min(d.get("riser", 2) if d.get("main", True) else 1, quiet - 1 if quiet > 2 else quiet, n))
            dark_at = t - hit[0].seconds - BLACKOUT
            self.blocked.append((self.bar(n - bars), t, "drop"))
            lit = [e for e in pool("beam") if e.energy >= 3]
            for k in range(bars // 2 if bars >= 2 else 1):            # a riser is two bars (one, for a drop coming back)
                span = 2 if bars >= 2 else 1
                first = n - bars + k * span
                last = first + span == n
                on = self.choose(lit, near=4)
                riser = self.make("fx:riser", self.bar(first), 4 * span, "riser", on=on.id,
                                  colors=("white", pair[0]) if not rainbow else ("white", "cyan"),
                                  start=0.3 if last else 0.5, end=0.1 if last else 0.3)
                # the riser's last flashes give way to the blackout: at fast tempos (drum and bass) they would
                # land too close to it to send both
                room = show.COMMAND_GAP_SECONDS + show.MIN_SLACK_SECONDS + 0.1
                self.put([c for c in riser if c.at <= dark_at - room])
            self.dark(dark_at, f"blackout before the drop at bar {n}")
            self.put(hit)

    def score_credits(self) -> None:
        """The artists, then the title: two bars each, plain and readable, then dark."""
        first = self.credits_from
        self.blocked.append((self.bar(first) - 1.6, self.a["duration"], "credits"))
        schemes = self.palette["text"]
        for i, text in enumerate(self.credit_items):
            n = first + CREDIT_BARS * i
            is_title = i == len(self.credit_items) - 1 and bool(self.title)
            if len(text) > 12 and " " in text:
                words_ = text.split()
                cut = min(range(1, len(words_)), key=lambda k: abs(len(" ".join(words_[:k])) - len(" ".join(words_[k:]))))
                made = self.make("nye:two_lines", self.bar(n), 4 * CREDIT_BARS, "credit", label="Credit" if not is_title else "The title",
                                 text=" ".join(words_[:cut]) + "|" + " ".join(words_[cut:]), colors=self.palette["drops"][0][::-1])
                for cue in made:                                  # a credit is read, not watched: no turning
                    cue.cnf = [0] * 13
                    cue.cnf[WARP] = 40
                    cue.motion = "steady"
            else:
                style = "text:hit" if is_title else ("text:wave", "text:write", "text:pulse")[i % 3]
                made = self.make(style, self.bar(n), 4 * CREDIT_BARS, "credit", label="Credit" if not is_title else "The title",
                                 text=text, colors=schemes[i % len(schemes)], font="Futural", single=True, lead=3)
            for cue in made:
                cue.text, cue.credit = text, text
            if not self.put(made[:1]):
                self.notes.append(f"credit {i + 1} did not fit at bar {n}")
        self.dark(self.end, "end", role="end")

    # -- words --------------------------------------------------------------------------------------------------------

    def _onsets(self, first: float, last: float, clear_only: bool = True) -> list[float]:
        """Measured vocal onsets (seconds) in bars [first, last), at least two beats apart (the stronger kept)."""
        out: list[tuple[float, float]] = []
        for v in self.a["vocals"]:
            n = v["bar"] + v["beat"] / 4
            if not first <= n < last or (clear_only and not v.get("clear", True)):
                continue
            if self.sung is not None and not any(a <= n < b for a, b in self.sung):
                continue
            if out and v["t"] - out[-1][0] < 2 * self.beat:
                if v["strength"] > out[-1][1]:
                    out[-1] = (v["t"], v["strength"])
                continue
            out.append((v["t"], v["strength"]))
        return [t for t, _ in out]

    def _extent(self, first: float, last: float) -> list[tuple[float, float]]:
        """Where in bars [first, last) the singing is: the config's `sung` ranges, else from the first measured
        onset to a bar past the last."""
        if self.sung is not None:
            return [(max(a, first), min(b, last)) for a, b in self.sung if min(b, last) - max(a, first) >= 1]
        onsets = self._onsets(first, last)
        if not onsets:
            return [(first, last)] if last - first >= 2 else []
        return [(self.bar_at(onsets[0]), min(last, self.bar_at(onsets[-1]) + 1))]

    def _pitch(self, at_bar: float) -> float:
        """The closest two word moments may be, in bars: a line a bar (a picture and its word)."""
        return 1.0

    def _spread(self, lines: list[tuple[str, tuple]], first: float, last: float) -> None:
        """Lay sung lines out over the singing in bars [first, last). Where enough onsets were measured the
        lines follow them (the i-th line to the onset as far through the list as it is through the lines, so
        they bunch where the singing does); otherwise they are spaced evenly and each snapped to an onset near
        it. Never closer than `_pitch`; too many lines for the room: every n-th."""
        pieces = self._extent(first, last)
        room = sum(b - a for a, b in pieces)
        if not lines or room < 1:
            return
        onsets = [t for a, b in pieces for t in self._onsets(a, b)]
        chosen: list[tuple[float, bool]] = []
        if len(onsets) >= 0.8 * len(lines):
            count = min(len(lines), len(onsets))
            for i in range(count):
                at = onsets[round(i * (len(onsets) - 1) / max(1, count - 1))]
                if not chosen or at - chosen[-1][0] >= self._pitch(self.bar_at(at)) * self.bar_seconds - 0.3 * self.beat:
                    chosen.append((at, True))
        else:
            count = min(len(lines), max(1, int(room / self._pitch(pieces[0][0]))))
            pitch = room / count
            used: set[float] = set()
            for i in range(count):
                along, at_bar = i * pitch, pieces[0][0]
                for a, b in pieces:                              # the i-th step along the pieces, laid end to end
                    if along <= b - a + 1e-9:
                        at_bar = a + along
                        break
                    along -= b - a
                target = self.bar(at_bar)
                after = chosen[-1][0] + 2 * self.beat if chosen else -math.inf
                near = [t for t in onsets if t not in used and abs(t - target) <= 0.45 * pitch * self.bar_seconds and t > after]
                if near:
                    at = min(near, key=lambda t: abs(t - target))
                    used.add(at)
                    chosen.append((at, True))
                elif self.bar(round(at_bar * 2) / 2) > after:
                    chosen.append((self.bar(round(at_bar * 2) / 2), False))     # no onset near: the half bar
        picked = [lines[round(i * (len(lines) - 1) / max(1, len(chosen) - 1))] for i in range(len(chosen))] if len(chosen) < len(lines) else lines
        seen: dict[str, int] = {}
        for (at, snapped), (text, source) in zip(chosen, picked):
            key = _plain(text)
            word, icon = key_word(text, seen.get(key, 0), self.keywords, self.pictures)
            seen[key] = seen.get(key, 0) + 1
            if word or icon:
                self.words.append(Word(at, word, icon, source, snapped=snapped))

    def plan_words(self) -> dict[int, list[tuple[str, str | None, tuple]]]:
        """Read the lyrics page and decide where each line's word goes. Lines under a [Drop] / [Chorus] header
        go to that drop's word moments (returned: {drop bar: [(word, icon, source)]}); the lines before it are
        spread over the singing that leads into the drop. With fewer drop sections on the page than drops in
        the song, each group goes to the drop whose run-up has room for it."""
        sections, _ = parse_lyrics(self.lyrics)
        groups: list[dict] = []
        cur = {"pre": [], "drop": []}
        counts: dict[str, int] = {}
        for tag, lines in sections:
            name = tag or "lines"
            counts[name] = counts.get(name, 0) + 1
            items = [(line.text, (f"{name} {counts[name]}", i + 1)) for i, line in enumerate(lines) if line.text]
            if tag == "drop":
                cur["drop"] += items
            else:
                if cur["drop"]:
                    groups.append(cur)
                    cur = {"pre": [], "drop": []}
                cur["pre"] += items
        if cur["pre"] or cur["drop"]:
            groups.append(cur)
        drop_words: dict[int, list] = {}
        if not groups:
            return drop_words
        ends = [s["bar"] + s["bars"] for s in self.sections if s["label"] == "drop"]
        spans = []                                            # the run-up to each main drop, then what follows the last
        for d in self.main:
            spans.append((max([e for e in ends if e <= d["bar"]] or [0]), d["bar"], d))
        spans.append((max(ends or [0]), self.credits_from, None))
        spans = [(a, min(b, self.credits_from), d) for a, b, d in spans]

        def sung_in(span: tuple) -> int:
            return len(self._onsets(span[0], span[1])) if span[1] > span[0] else 0

        def cost(js: tuple) -> float:
            """How badly the page's groups sit on these run-ups: lines against measured onsets, plus the singing
            left with no lines at all."""
            total = sum(sung_in(spans[j]) for j in range(len(spans)) if j not in js)
            for group, j in zip(groups, js):
                if spans[j][2] is None and group["drop"]:
                    return 1e6
                total += abs(len(group["pre"]) - sung_in(spans[j]))
            return total

        if len(groups) > len(spans):                          # more groups than places: one song-long group
            groups = [{"pre": [x for g in groups for x in g["pre"] + g["drop"]], "drop": []}]
            match = (max(range(len(spans)), key=lambda j: spans[j][1] - spans[j][0]),)
        else:
            match = min(itertools.combinations(range(len(spans)), len(groups)), key=cost)
        for group, j in zip(groups, match):
            a, b, d = spans[j]
            self._spread(group["pre"], a, b)
            if d is not None and group["drop"]:
                seen: dict[str, int] = {}
                for text, source in group["drop"]:
                    key = _plain(text)
                    word, icon = key_word(text, seen.get(key, 0), self.keywords, self.pictures)
                    seen[key] = seen.get(key, 0) + 1
                    if word or icon:
                        drop_words.setdefault(d["bar"], []).append((word, icon, source))
        return drop_words

    def plan_timed(self, lines: list[tuple[float, str]]) -> None:
        """A page that says when each line is sung: its word lands then, on the nearest half beat. Lines closer than
        a bar are thinned out, and in a drop there is one every other bar at most (the beams are the show there)."""
        seen: dict[str, int] = {}
        last = -math.inf
        hits = {d["bar"] for d in self.a["drops"]} | {s["bar"] for s in self.sections if s["label"] == "drop"}
        for i, (t, text) in enumerate(lines):
            half = self.beat / 2
            at = self.bar(0) + round((t - self.bar(0)) / half) * half
            n = self.bar_at(at)
            if at < 0.6 or n >= self.credits_from - 1:
                continue
            if any(-1 < n - bar < 1 for bar in hits):                # the drop itself owns its downbeat
                continue
            if at - last < (2 if self.section_at(n)["label"] == "drop" else 1) * self.bar_seconds - 0.3 * self.beat:
                continue
            key = _plain(text)
            word, icon = key_word(text, seen.get(key, 0), self.keywords, self.pictures)
            seen[key] = seen.get(key, 0) + 1
            if word and self.words and self.words[-1].icon == icon:     # never one picture twice running
                icon = None
            if word or icon:
                self.words.append(Word(at, word, icon, ("timed", i + 1), snapped=True))
                last = at

    def text_look(self, n: float, short: bool) -> tuple[str, dict]:
        """A text entrance for bar n: by the section's energy, never the one just used; font and colours rotate."""
        section = self.section_at(n)
        lo, hi = {"drop": (4, 5), "build": (3, 4)}.get(section["label"], (2, 3))
        entry = self.choose(pool("text"), lo=lo, hi=hi, recent=self.recent_text)
        self.recent_text.append(entry.id)
        i = len(self.recent_text) + self.picks
        font = motion.FONTS[(i * 5 + 1) % len(motion.FONTS)] if short else "Futural"
        scheme = "rainbow" if self.in_rainbow(n) else self.palette["text"][i % len(self.palette["text"])]
        return entry.id, {"font": font, "colors": scheme, "single": True}

    def word_moment(self, at: float, text: str, icon: str | None, role: str = "word", source: tuple | None = None,
                    big: bool = False) -> bool:
        """A picture on the word (if it has one) and the word itself: the picture lands on `at`, the word a half
        bar later; a word with no picture lands on `at`; a picture with no word gets its second step instead.
        Labels name the line, never the word."""
        if self.is_blocked(at) or at < 0.6:
            return False
        n = self.bar_at(at)
        where = f"{source[0]}, line {source[1]}" if source else "the title" if text else "a party picture"
        done = False
        if icon and big and text and min(ink(c.points) for c in self.make(icon, at, 2, "picture", size=260, k=self.icon_uses.get(icon, 0))) < 700:
            icon = None                                           # too slight for a drop: the word alone
        if icon:
            uses = self.icon_uses.get(icon, 0)                    # a picture that comes back comes back different:
            pair = self.palette["drops"][uses % len(self.palette["drops"])]      # its next step, the next colours
            colors = RAINBOW[::2] if self.in_rainbow(n) else (pair[0] if pair[0] != "blue" else "cyan", pair[1])
            made = self.make(icon, at, 2 if text else 4, "picture", label=f"Picture on the word ({where})" if text else "Picture",
                             colors=colors, size=260 if big else 220, k=uses)
            for cue in made:
                cue.source, cue.word_at = source, at
            done = self.put(made) or self.put(made[:1])
            if done:
                self.icon_uses[icon] = uses + 1
                self.hold(at, 3.5)
            at += 2 * self.beat
        prev = self.tl.before(at)
        lead = (at - prev.at) / self.beat if prev else 4.0
        if not text or self.is_blocked(at) or lead < 1.7:
            return done
        for _ in range(3):                                        # an entrance that cannot be sent here: try another
            look, how = self.text_look(n, len(text) <= 8)
            made = self.make(look, at, 4, role, label=f"Word ({where})", text=text, lead=min(lead, 2.3 if len(text) <= 7 else 3.0), **how)
            for cue in made:
                cue.source, cue.word_at = source, at
            if self.put(made):
                self.hold(at, 3.5)
                return True
        return done

    def score_words(self) -> dict[int, list]:
        if timed := timed_lines(self.lyrics):
            self.plan_timed(timed)
        drop_words = self.plan_words() if self.lyrics.strip() and not timed else {}
        for word in sorted(self.words, key=lambda w: w.at):
            zone = next(((a, b) for a, b, kind in self.blocked if kind == "drop" and a - 1e-6 <= word.at < b), None)
            if zone:                       # sung into the drop, under the riser and the dark: it lands after the hit
                self.hooks[round(self.bar_at(zone[1]))] = word
            else:
                word.placed = self.word_moment(word.at, word.text, word.icon, source=word.source)
        return drop_words

    # -- the mark and the party name ----------------------------------------------------------------------------------

    def score_brand(self) -> None:
        """The mark once and the party name once: two bars each in the quiet parts, where nothing is sung; in a
        song with no quiet room left, one bar in the middle of a drop's phrase instead."""
        calm = [s for s in self.sections if s["label"] in ("break", "intro", "outro") and s["bars"] >= 6]
        wanted = [("logo", "logo"), ("party", "party")]
        spots = []
        for s in sorted(calm, key=lambda s: (s["label"] != "break", s["bar"])):
            spots += [(s["bar"] + 2 + 4 * k, 2) for k in range((s["bars"] - 4) // 4)]
        drops = [s for s in self.sections if s["label"] == "drop" and s["bars"] >= PHRASE]
        spots += [(s["bar"] + 5, 1) for s in drops[1:] + drops[:1]]
        used: set[int] = set()
        for n, bars in spots:
            if not wanted:
                break
            section = self.section_at(n)["bar"]
            if section in used or n + bars > self.credits_from or self.is_blocked(self.bar(n)) \
                    or self.is_blocked(self.bar(n + bars) - 0.01):
                continue
            nxt = self.tl.after(self.bar(n) - 1e-6)
            if nxt is not None and nxt.at < self.bar(n + bars):    # a word is sung here: leave it the wall
                continue
            name, role = wanted[0]
            entry = self.choose(pool(name))
            if self.put(self.make(entry.id, self.bar(n), 4 * bars, role, label="The mark" if role == "logo" else "The party name",
                                  palette=self.palette["brand"])[:1]):
                self.hold(self.bar(n), 4 * bars - 0.5)
                wanted.pop(0)
                used.add(section)

    # -- the fill: something moving everywhere else -------------------------------------------------------------------

    def free(self, n: float, beat: float = 0) -> bool:
        return not self.is_blocked(self.bar(n, beat), ("drop", "credits", "hold")) and self.bar(n, beat) < self.bar(self.credits_from) - 1.6

    def beams(self, n: float, beat: float, lo: int, hi: int, near: float, wrap: str | None = None, role: str = "fill",
              beats: float = 4) -> bool:
        """A beam pattern on bar n + beat (tried there and on the next two beats, for when a frame is in the way)."""
        entry = self.choose(pool("beam"), near=near, lo=lo, hi=hi)
        rainbow = self.in_rainbow(n)
        how: dict = {"k": self.picks % 4}
        if rainbow:
            look, how = ("beam:burst", how) if entry.energy >= 5 and "beam:burst" not in self.recent else ("fx:rainbow", {**how, "on": entry.id})
        elif wrap:
            look, how = f"fx:{wrap}", {**how, "on": entry.id, "colors": self.colors(n), "how": ("pump", "twist", "flip")[self.picks % 3]}
        else:
            look, how = entry.id, {**how, "colors": self.colors(n)}
        for shift in (0, 1, 2):
            if beat + shift < 4 and self.free(n, beat + shift) and self.place(look, n, beat + shift, beats, role, **how):
                return True
        return False

    def fill_calm(self, s: dict) -> None:
        """A calm look every two bars (tried on every bar where the last did not get in, say round a word)."""
        e, last = s["energy"], -math.inf
        for k, n in enumerate(range(s["bar"], s["bar"] + s["bars"])):
            if n - last < 2 or not self.free(n):
                continue
            late = n + 2 >= s["bar"] + s["bars"] and s["bars"] > 4            # the last look of a quiet part leans forward
            entry = self.choose(pool("calm"), near=e + (1 if late else 0), lo=1, hi=min(3, e + 1))
            for beat in (0, 1, 2):
                if self.place(entry.id, n, beat, 8, "fill", colors=self.colors(n) if k % 3 else self.colors(n)[::-1], k=k % 4):
                    last = n
                    break

    def fill_build(self, s: dict) -> None:
        """A look a bar, climbing from one beam to a lattice (addition), busier in the second half; the bar before
        the riser thins out again."""
        first, bars = s["bar"], s["bars"]
        riser_from = min([self.bar_at(a) for a, b, kind in self.blocked if kind == "drop" and first <= self.bar_at(a) + 1e-6 <= first + bars]
                         or [first + bars])
        for i, n in enumerate(range(first, first + bars)):
            if not self.free(n):
                continue
            share = i / max(1, bars - 1)
            if abs(n + 1 - riser_from) < 1e-6 and bars > 3:
                self.place("beam:take_away", n, 0, 4, "fill", colors=self.colors(n))
                continue
            near = 1.5 + 2.5 * share
            self.beams(n, 0, math.floor(near), min(4, math.ceil(near)), near, wrap="busy" if share > 0.55 and i % 2 else None)

    def fill_drop(self, s: dict, queue: list) -> None:
        """Bar by bar through a drop, a phrase at a time: bar 0 has the hit (or a peak pattern), then patterns
        every bar or half bar, a word or picture moment in the fifth bar, a strobe to end the phrase."""
        first, bars = s["bar"], s["bars"]
        for i, n in enumerate(range(first, first + bars)):
            step = i % PHRASE
            closing = n + 1 == first + bars or step == PHRASE - 1
            if not self.free(n):
                continue
            if step == 0:
                if not any(abs(c.at - self.bar(n)) < 1e-6 for c in self.tl.cues):
                    if self.in_rainbow(n) and i:                            # a new phrase of the biggest drop: fireworks
                        entry = self.choose([e for e in pool("rainbow_frame") if self.brand or e.kind != "logo"])
                        if self.put(self.make(entry.id, self.bar(n), 4, "fill", palette=self.palette["brand"])[:1]):
                            continue
                    self.beams(n, 0, 5, 5, 5)
            elif i == 1 and first in self.hooks:
                hook = self.hooks[first]
                hook.placed = self.word_moment(self.bar(n), hook.text, hook.icon, source=hook.source, big=True)
                if not hook.placed:
                    self.beams(n, 0, 4, 5, 4.5)
            elif step == 4 and queue and self.free(n, 2):
                text, icon, source = queue.pop(0)
                if not self.word_moment(self.bar(n), text, icon, source=source, big=True):
                    self.beams(n, 0, 4, 5, 4.5)
            elif closing:
                self.beams(n, 0, 3, 5, 4, wrap="strobe")
            elif step == 2 and self.free(n, 2) and self.picture_bar(n):
                pass
            elif step in (2, 6):
                self.beams(n, 0, 4, 5, 4.5)
                if self.free(n, 2):
                    self.beams(n, 2, 3, 5, 4)
            else:
                self.beams(n, 0, 4, 5, 4.5, wrap="busy" if step % 2 else None)

    def picture_bar(self, n: int) -> bool:
        """A bar of pictures in a drop: one of the pictures the song's own lines were given (the verse's heart
        comes back in the drop), else a party picture; two steps, a half bar each."""
        mine = [i for i in self.icon_uses if i != "icon:fingers"]
        pick = [library.get(i) for i in mine] if mine else pool("party_icon")
        fresh = [e for e in pick if e.id not in self.recent_pictures] or pick
        self.rng.shuffle(fresh)
        for entry in fresh:                 # a drop wants a picture with some light in it: not a flat line or a dot
            made = self.make(entry.id, self.bar(n), 4, "picture", k=self.icon_uses.get(entry.id, 0), size=260)
            if all(c.points and sum(1 for p in c.points if p[2]) >= 16 for c in made):
                self.recent_pictures.append(entry.id)
                return self.word_moment(self.bar(n), "", entry.id, big=True)
        return False

    def score_fill(self, drop_words: dict[int, list]) -> None:
        title_words = [w.upper() for w in content_words(self.title.split(" (")[0])] if self.title else []
        icons = pool("party_icon")
        turn = 0
        for s in self.sections:
            if s["label"] == "drop":
                d = max([x for x in self.main if x["bar"] <= s["bar"]], key=lambda x: x["bar"], default=None)
                sung = list(drop_words.get(d["bar"], [])) if d and d["bar"] == s["bar"] else []
                queue: list = []
                for _ in range(s["bars"] // PHRASE + 1):          # the title, a sung line, a party picture, in turn
                    if title_words and turn % 3 == 0:
                        word = title_words[(turn // 3) % len(title_words)]
                        queue.append((word, KEYWORD_ICONS.get(_plain(word)), None))
                    elif sung and turn % 3 == 1:
                        queue.append(sung.pop(0))
                    else:
                        queue.append(("", self.choose(icons, recent=[q[1] for q in queue[-2:]]).id, None))
                    turn += 1
                self.fill_drop(s, queue)
            elif s["label"] == "build":
                self.fill_build(s)
            else:
                self.fill_calm(s)

    def title_moments(self) -> None:
        """With no lyrics page: the title's words where a hook would be, at the top of the intro and of each build."""
        if not self.title:
            return
        words_ = content_words(self.title.split(" (")[0])
        text = " ".join(w.upper() for w in words_)[:14]
        icon = next((KEYWORD_ICONS[_plain(w)] for w in words_ if _plain(w) in KEYWORD_ICONS), None)
        for s in self.sections:
            if s["label"] in ("intro", "build", "break") and s["bars"] >= 4:
                n = s["bar"] + (2 if s["label"] != "build" else 0)
                self.word_moment(self.bar(n), text, icon if s["label"] == "build" else None, role="title")

    def build(self) -> list[show.Cue]:
        self.score_credits()
        self.score_drops()
        drop_words = self.score_words()
        if not self.lyrics.strip():
            self.title_moments()
        if self.brand:
            self.score_brand()
        self.score_fill(drop_words)
        cues_ = sorted((c for c in self.tl.cues if c.at <= self.end + 1e-6), key=lambda c: c.at)
        steady(cues_, self.bar_seconds)
        return show.build(show.chain(cues_))

    def word_moment_report(self, words: bool = False) -> str:
        rows = ["  line                      bar:beat   on        picture        word"]
        for w in sorted(self.words, key=lambda w: w.at):
            n = self.bar_at(w.at)
            rows.append(f"  {w.source[0] + ', line ' + str(w.source[1]):24s} {int(n // 1):4d}:{(n % 1) * 4:4.2f}   "
                        f"{'an onset' if w.snapped else 'the grid'}  {(w.icon or '-'):14s} "
                        f"{(w.text if words else '(' + str(len(w.text)) + ' letters)')}{'' if w.placed else '   [no room]'}")
        return "\n".join(rows)


def cues(analysis: dict, lyrics: str | None = None, *, seed=0, palette: str | None = None, title: str = "", artist: str = "",
         credits: tuple | None = None, keywords=(), sung=None, brand: bool = True, pictures=None) -> list[show.Cue]:
    """A whole show for an analysed song (tools.analyze_song), built (show.build) and in song seconds.
    lyrics: a pasted lyrics page (None or "" = none: the title's words instead). seed: the same seed gives the
    same show; another gives the same structure in other looks. palette: a PALETTES name (None: by the seed).
    credits: what the outro thanks, in order (default: the artist, split at commas); the title follows.
    keywords: words to prefer as a line's key word. sung: [(first bar, end bar)] where the singing is, when the
    measured onsets are not enough. brand: the mark and the party name now and then. pictures: the song's own
    {word: icon name}, on top of KEYWORD_ICONS."""
    return Composer(analysis, lyrics, seed, palette, title, artist, credits, keywords, sung, brand, pictures).build()


# --- validation --------------------------------------------------------------------------------------------------------

def validate(built: list[show.Cue], analysis: dict, credits: tuple = ()) -> list[str]:
    """What is wrong with a lite show, as sentences ([] = nothing): it must send in time, stay inside the point
    budget, keep the rainbow for the biggest drop, go dark before every drop and land on its downbeat, never
    show the same look twice running, keep moving through the drops, thank the artists and end dark."""
    problems: list[str] = []
    bar_s, bar0 = 240 / analysis["bpm"], analysis["bar0"]
    at_bar = lambda t: (t - bar0) / bar_s
    try:
        show.build(list(built))
    except show.ShowError as error:
        problems.append(str(error))
    problems += [f"{c.at:.2f}s {c.label}: {len(c.points)} points" for c in built if c.points and len(c.points) > art.DRAW_POINT_BUDGET]
    for c, nxt in zip(built, built[1:]):
        if c.kind == show.FRAME and c.points and waits(c.points):
            problems.append(f"{c.at:.2f}s {c.label}: parts timed by waits inside one frame (they do not arrive on cue)")
        if c.kind == show.FRAME and c.cnf and c.cnf[SIZE] and nxt.at - c.at < SHORT_LIVED * bar_s:
            problems.append(f"{c.at:.2f}s {c.label}: a size pulse on a frame up for {nxt.at - c.at:.1f} s")
    drops = sorted(analysis["drops"], key=lambda d: d["bar"])
    credit_cues = [c for c in built if getattr(c, "role", "") == "credit"]
    credits_at = min((c.at for c in credit_cues), default=math.inf)
    first, end = rainbow_span(analysis)
    for c in built:
        if is_rainbow(c) and not (first - 1e-6 <= at_bar(c.at) < end and c.at < credits_at):
            problems.append(f"{c.at:.2f}s (bar {at_bar(c.at):.1f}) {c.label}: a rainbow outside the biggest drop")
    for d in drops:
        t = bar0 + d["bar"] * bar_s
        if t >= credits_at - 1e-6 or d["bar"] < 1:
            continue
        hit = next((c for c in built if abs(c.at - t) < 0.02 and c.kind != show.BLACKOUT), None)
        if hit is None:
            problems.append(f"the drop at bar {d['bar']} has no look landing on its downbeat")
            continue
        dark = [c for c in built if c.kind == show.BLACKOUT and t - 2.0 < c.at < t]
        between = [c for c in built if dark and dark[-1].at < c.at < t - 0.02]
        length = hit.send_start - dark[-1].at if dark else 0
        if not dark or between or not 0.6 <= length <= 0.95:
            problems.append(f"the drop at bar {d['bar']}: {length:.2f} s of dark before it (0.6-0.95 wanted)")
    lit = [c for c in built if c.kind != show.BLACKOUT]
    for a, b in zip(lit, lit[1:]):
        if getattr(a, "pick", 0) != getattr(b, "pick", 1) and getattr(a, "base", a.key) == getattr(b, "base", b.key) \
                and getattr(a, "role", "") not in ("credit",):
            problems.append(f"{b.at:.2f}s: {getattr(b, 'base', b.key)} twice running")
    for s in analysis["sections"]:
        if s["label"] != "drop":
            continue
        a, b = bar0 + s["bar"] * bar_s, min(bar0 + (s["bar"] + s["bars"]) * bar_s, credits_at)
        times = [a] + [c.at for c in built if a <= c.at < b] + [b]
        gap = max((y - x for x, y in zip(times, times[1:])), default=0)
        if gap > 2.05 * bar_s:
            problems.append(f"the drop at bar {s['bar']}: {gap:.1f} s with no change")
    for text in credits:
        mine = [c for c in credit_cues if getattr(c, "credit", "") == text.upper()]
        if not mine:
            problems.append(f"no credit for {text}")
            continue
        nxt = min((c.at for c in built if c.at > mine[0].at), default=mine[0].at)
        if nxt - mine[0].at < CREDIT_BARS * bar_s - 0.05:
            problems.append(f"the credit for {text} is up for only {nxt - mine[0].at:.1f} s")
    if not built or built[-1].kind != show.BLACKOUT:
        problems.append("the show does not end dark")
    return problems


# --- songs: the config and the module-like object the tools expect ----------------------------------------------------

@dataclass
class Song:
    """One lite song (an entry of shows/lite_songs.json). Only slug, title and artist are needed.
    audio / lyrics / analysis default to music/<slug>.mp3, music/<slug>-lyrics.txt and music/analysis/<audio's
    name>.json. drops: bars to treat as the drops instead of the measured ones. sung: [[first bar, end bar]]
    where the singing is. spotify: the track id, so the show plays when the track does."""
    slug: str
    title: str
    artist: str
    credits: list | None = None
    audio: str | None = None
    lyrics: str | None = None
    palette: str | None = None
    seed: int = 0
    drops: list | None = None
    sung: list | None = None
    keywords: list = field(default_factory=list)
    pictures: dict = field(default_factory=dict)      # this song's own {word: icon name}, on top of KEYWORD_ICONS
    spotify: str | None = None
    bpm: float | None = None          # passed to the analysis when its tempo guess is wrong
    shift: int = 0                    # ... and when bar one is a beat out
    card: str | None = None           # the title as the wall shows it, when the file's title reads badly there

    def __post_init__(self) -> None:
        self.audio = self.audio or f"music/{self.slug}.mp3"
        self.lyrics = self.lyrics or f"music/{Path(self.audio).stem}-lyrics.txt"

    @property
    def analysis_file(self) -> Path:
        return ANALYSIS_DIR / f"{Path(self.audio).stem}.json"


def card_title(title: str) -> str:
    """The title as the closing card spells it: no "(feat. ...)" or "[remix]", and a long mashup title ("A x B")
    keeps its first song only (the credits name the rest), so it fits one frame."""
    short = re.sub(r"\s*[\(\[].*?[\)\]]", "", title).strip() or title
    if len(short) > 22:
        short = re.split(r"\s+[xX]\s+|\s+-\s+", short)[0]
    return " ".join(short.split()).upper()


def registry() -> dict[str, Song]:
    """Every lite song (shows/lite_songs.json and the private music/lite_songs.json), by slug."""
    return {slug: Song(slug, **entry) for slug, entry in entries().items()}


def entries() -> dict:
    """The song list: the public examples (shows/lite_songs.json) and your own (music/lite_songs.json, private)."""
    out = {}
    for path in (SONGS_FILE, MY_SONGS_FILE):
        if path.is_file():
            out.update(json.loads(path.read_text()))
    return out


def synthetic(bpm: float, bar0: float, parts: list[tuple[str, int]], vocals=(), slug: str = "synthetic",
                       tail: float = 0.0) -> dict:
    """An analysis made by hand, for tests and for a song whose structure you would rather dictate: parts =
    [(label, bars)] in order (intro, build, drop, break, outro); vocals = [(bar, beat, beats)]. The energies are
    what such a song would measure: quiet intro, climbing build, loud drop."""
    levels = {"intro": 0.3, "build": 0.5, "drop": 1.0, "break": 0.35, "outro": 0.3}
    energy, sections, drops, at = [], [], [], 0
    for label, bars in parts:
        sections.append({"bar": at, "bars": bars, "label": label, "level": levels[label],
                         "energy": {"drop": 5, "build": 3}.get(label, 2)})
        if label == "drop":
            drops.append({"bar": at, "rise": 0.5, "level": levels[label] - 0.001 * len(drops), "riser": 2, "gap": True,
                          "main": not sections[-2:-1] or sections[-2]["label"] != "drop",
                          "t": round(bar0 + at * 240 / bpm, 3)})
        energy += [levels[label] + (0.02 * i if label == "build" else 0) for i in range(bars)]
        at += bars
    if drops:
        top = max(d["level"] for d in drops)
        biggest = [d for d in drops if d["level"] >= 0.97 * top][-1]
        for d in drops:
            d["biggest"] = d is biggest
    beat = 60 / bpm
    sung = [{"t": round(bar0 + (b * 4 + bt) * beat, 3), "bar": b, "beat": bt, "beats": n, "strength": 0.5,
             "clear": next((s["label"] for s in sections if s["bar"] <= b < s["bar"] + s["bars"]), "") != "drop"}
            for b, bt, n in vocals]
    return {"version": ANALYSIS_VERSION, "slug": slug, "duration": round(bar0 + at * 4 * beat + tail, 3), "bpm": bpm, "bar0": bar0, "bars": at,
            "sections": sections, "drops": drops, "vocals": sung,
            "per_bar": {k: [round(e, 3) for e in energy] for k in ("energy", "bass", "loud", "high", "busy")}, "notes": {}}


def with_drops(analysis: dict, bars: list[int]) -> dict:
    """The same analysis with the drops a config dictates instead of the measured ones."""
    kept = {d["bar"]: d for d in analysis["drops"]}
    drops = [dict(kept.get(b, {"bar": b, "rise": 0.5, "level": 1.0, "riser": 2, "gap": True, "main": True}), main=True) for b in sorted(bars)]
    top = max(d["level"] for d in drops)
    for d in drops:
        d["t"] = round(analysis["bar0"] + d["bar"] * 240 / analysis["bpm"], 3)
        d["biggest"] = d is [x for x in drops if x["level"] >= 0.97 * top][-1]
    sections, at = [], 0
    edges = sorted({0, analysis["bars"], *bars, *(s["bar"] for s in analysis["sections"])})
    for a, b in zip(edges, edges[1:]):
        old = next(s for s in analysis["sections"] if s["bar"] <= a < s["bar"] + s["bars"])
        label = old["label"] if old["label"] != "drop" or any(x <= a for x in bars) else "build"
        if a in bars:
            label = "drop"
        sections.append({**old, "bar": a, "bars": b - a, "label": label, "energy": 5 if label == "drop" else min(old["energy"], 3)})
    return {**analysis, "drops": drops, "sections": sections}


class LiteSong:
    """A lite song as the tools see a song module: TITLE, ARTIST, AUDIO, DURATION, BPM, BAR0, BAR, SECTIONS,
    cues(lyrics=None), where(seconds), slot_report(lyrics, words)."""

    def __init__(self, config: Song, analysis: dict | None = None) -> None:
        self.config = config
        if analysis is None:
            if not config.analysis_file.is_file():
                raise FileNotFoundError(f"{config.slug}: no analysis at {config.analysis_file} "
                                        f"(run: python -m tools.lite {config.slug})")
            analysis = json.loads(config.analysis_file.read_text())
            if analysis.get("version") != ANALYSIS_VERSION:
                raise FileNotFoundError(f"{config.slug}: its analysis is from an older version (run: python -m tools.lite {config.slug})")
        if config.drops:
            analysis = with_drops(analysis, config.drops)
        self.analysis = analysis
        self.TITLE, self.ARTIST, self.AUDIO = config.title, config.artist, config.audio
        self.CREDITS = tuple(c.upper() for c in (config.credits or [p.strip() for p in config.artist.split(",") if p.strip()]))
        self.DURATION, self.BPM, self.BAR0 = analysis["duration"], analysis["bpm"], analysis["bar0"]
        self.BEAT = 60 / self.BPM
        self.BAR = 4 * self.BEAT
        self.LYRICS_FILE = ROOT / config.lyrics
        names, seen = [], 0
        for s in analysis["sections"]:
            if s["label"] == "drop":
                seen += 1
                big = any(d.get("biggest") and d["bar"] == s["bar"] for d in analysis["drops"])
                names.append((s["bar"], "THE drop" if big else f"drop {seen}"))
            else:
                names.append((s["bar"], s["label"]))
        credits_from = self.composer("").credits_from
        self.SECTIONS = [(-1, "intro")] + [x for x in names if x[0] < credits_from] + [(credits_from, "credits")]

    def lyrics_source(self) -> str:
        return self.LYRICS_FILE.read_text() if self.LYRICS_FILE.is_file() else ""

    def composer(self, lyrics: str | None = None) -> Composer:
        c = self.config
        return Composer(self.analysis, self.lyrics_source() if lyrics is None else lyrics, c.seed, c.palette, c.card or c.title, c.artist,
                        tuple(c.credits) if c.credits else None, c.keywords, c.sung, pictures=c.pictures)

    def cues(self, lyrics: str | None = None) -> list[show.Cue]:
        """The whole show. lyrics: a pasted lyrics page ("" = none); None reads the song's private lyrics file."""
        return self.composer(lyrics).build()

    def where(self, t: float) -> str:
        b = (t - self.BAR0) / self.BAR
        name = next((s for first, s in reversed(self.SECTIONS) if b >= first), "intro")
        return f"bar {b:5.1f}  {name}"

    def slot_report(self, lyrics: str | None = None, words: bool = True) -> str:
        composer = self.composer(lyrics)
        composer.build()
        return composer.word_moment_report(words)

    def validate(self, built: list[show.Cue] | None = None) -> list[str]:
        title = (self.TITLE.split(" (")[0],) if self.TITLE else ()
        return validate(self.cues() if built is None else built, self.analysis, self.CREDITS + title)


def song(slug: str) -> LiteSong:
    songs_ = registry()
    if slug not in songs_:
        raise KeyError(f"no lite song {slug!r} in {SONGS_FILE.name}")
    return LiteSong(songs_[slug])
