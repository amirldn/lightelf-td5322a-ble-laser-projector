"""The party laser, dark until 21:30 and running until 05:00. See docs/night-design.md.

Layers
  * curation   shows/night_picks.json: energy 1-5 + tags + gates per built-in effect; every look of our own
               comes from the shared library (shows/library.py), picked by kind, tags and energy
  * hard cues  anchors at exact times (welcome, hours-to-go, minutes-to-go, the countdown, 2027, goodbye)
  * soft cues  generated live, one at a time, by next_soft(). The night is built from authored SCENES
               (shows/scenes.py: haze, geometry, A-Knot, party-name type, safari, fireworks), with one or two
               single looks from the picks between them as interludes. Inside each phase the energy runs in
               15-minute waves: build to a crest, land a "moment" on the quarter hour (:00 the A-Knot, :15/:45
               the name or the mark, :30 a haze showcase), drop back to calm. Every phase change is a dark beat,
               a logo sting and the new phase's quietest scene. See docs/show-craft.md.
  * stings     among the interludes, short looks from the library tagged `sting` (STINGS below): a pictogram
               that steps through its animation, a beam pattern or a reel sequence on the 120 BPM pulse.
  * signage    every now and then, in the trough between two moments (SIGNS below): wayfinding to the
               "draw yourself" board, mostly before midnight, and to the take-home chips, mostly after
               (shows/signage.py). Soft, so it can never displace a hard cue or enter the countdown's lock.
Deterministic for a given SEED, so a dry run equals the night until the first live override.
"""

from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from lightelf import art, show
from lightelf.program import Scene
from lightelf.show import Cue, blackout, builtin, frame, program
from shows import beams, brand, choreo, library, nye_countdown, settings, signage
from shows.scenes import SCENES, SceneDef
from shows.nye_countdown import fine_words, split_name, words

EVENT_MIDNIGHT = datetime(2027, 1, 1, 0, 0)   # local; never inferred
HAZE = True                                    # haze machine confirmed: beam looks + outdoor effects on
HAZE_WEIGHT = 2                                # haze-tagged picks are this many times likelier with haze on
SEED = 2027
STINGS = True                                  # short library looks (icons, beam patterns, reel sequences) in the fill
STING_WEIGHT = 0.5                             # how likely a sting is next to a full-length look of the same energy
STING_SECONDS = {"icon": 4.0, "beam": 8.0, "reel": 16.0}   # icon: per step (three at most); the others: in all
FILL_KINDS = ("seq", "haze", "geo")            # library kinds that fill the gaps between scenes at full length
PICKS_FILE = Path(__file__).with_name("night_picks.json")
H = 3600.0


def clock(hhmm: str) -> float:
    """'23:30' -> seconds relative to EVENT_MIDNIGHT (evening hours are negative)."""
    h, m, *s = (int(x) for x in hhmm.split(":"))
    seconds = h * H + m * 60 + (s[0] if s else 0)
    return seconds - 24 * H if h >= 12 else seconds


LASER_START = clock("21:30")
SONG_SHOWS_START = clock("22:30")


# --- phases -----------------------------------------------------------------------

@dataclass
class Phase:
    name: str
    start: float
    end: float
    energy: tuple[int, int]
    hold: tuple[float, float]
    tags: set | None = None          # effect must have one of these (None = any)
    exclude: set = field(default_factory=set)
    sound: float = 0.0               # chance a sound-OK built-in runs sound-reactive
    jump: float = 0.0                # chance a high-energy built-in uses colour jump
    speed: int = 60
    size: int = 60
    palette: str = "ice"             # brand / gradient palette for this stretch
    moments: int | None = 15         # minutes between brand/haze moments
    families: tuple = ("line",)   # built-in families allowed (Line only: see BANNED_FAMILIES)
    kinds: tuple = ("beam", "geometry", "knot", "type", "safari", "fire")   # scene kinds this phase plays


PHASES = [
    Phase("sundowner", LASER_START, clock("22:00"), (1, 2), (60, 100), palette="ice", moments=None),
    Phase("into_the_wild", clock("22:00"), SONG_SHOWS_START, (2, 3), (40, 60), palette="ice", moments=None),
    Phase("build", SONG_SHOWS_START, clock("23:00"), (2, 3), (25, 40), sound=0.1, speed=55, size=60,
          palette="ice"),
    Phase("peak", clock("23:00"), clock("23:50"), (3, 5), (20, 30), exclude={"reserved", "festive"},
          sound=0.6, jump=0.3, speed=80, size=75, palette="neon", kinds=("beam", "geometry", "knot", "type")),
    # 23:50-00:04:23 belongs to the countdown (hard, locked): The Gathering, the count, the celebration
    Phase("new_year", clock("00:00"), clock("01:30"), (3, 5), (20, 30), sound=0.7, jump=0.4, speed=80, size=75,
          palette="neon", kinds=("beam", "geometry", "knot", "type", "fire")),
    Phase("deep_night", clock("01:30"), clock("03:30"), (2, 4), (20, 35), sound=0.7, jump=0.3, speed=70, size=70,
          palette="royal", kinds=("beam", "geometry", "knot", "safari")),
    Phase("sunrise", clock("03:30"), clock("04:58"), (1, 2), (60, 100), {"calm", "safari", "animal", "beam", "haze"},
          speed=40, size=55, palette="sunset", moments=30),
]
# Returned by phase_at() inside the countdown's lock window, so logs and contact sheets say "countdown".
# next_soft() never generates anything for it: the countdown's own hard cues own that stretch.
COUNTDOWN = Phase("countdown", 0, 0, (5, 5), (0, 0), moments=None)
# Operator controls (tools/console.py, or the e/f/s/sig keys). An energy override pins the set list to one level
# (1-5) in every phase; a focus narrows what plays: its scene kinds, and the fill looks carrying any of its tags.
# A focus plays no signage and no moments of other kinds ("just haze" means just haze).
FOCUS = {
    "haze": (("beam",), {"haze"}),
    "shapes": (("geometry",), {"geometry"}),
    "logo": (("knot", "type"), {"brand", "knot", "party"}),
}
OVERRIDE_HOLD = {1: (60, 100), 2: (40, 60), 3: (25, 40), 4: (20, 30), 5: (15, 25)}   # seconds a look stays, by energy
MIN_LOOK_SECONDS = 15   # don't start a soft look that an anchor would cut off sooner than this
INTERLUDES = (1, 2)     # single looks between two scenes (alternates)
# Changing built-in family makes the projector flash that family's title card ("线条 Line",
# "动画 Animation", ...); it cannot be masked (darkness, double-send and blank frames all tested
# 2026-12-17). Our own frames never change family. So the night stays in one family per block.
FAMILY_BLOCK_SECONDS = 45 * 60
# Program mode (lightelf.program) shows built-in graphics with no title card and never changes the remembered
# family. Drawn and Program looks open the night. The first later Line look can show its title card if the
# projector last used another family. The animation/outdoor picks live on as their
# Program-mode equivalents in shows/program_picks.json.
BANNED_FAMILIES = {"christmas", "animation", "outdoor"}
PROGRAM_FILE = Path(__file__).with_name("program_picks.json")


# --- signage ----------------------------------------------------------------------
# Most slots sit between quarter-hour moments. The board leads the first hour, then chips
# take over nearer closing. Signs wait for the current scene and stay outside the countdown.
SIGNS = [
    ("21:37", "draw_still"), ("21:52", "draw_portrait"), ("22:07", "draw_still"),
    ("22:37", "chip_door"), ("22:52", "draw_trail"), ("23:37", "draw_beam"),
    ("00:22", "chip_flip"), ("01:07", "chip_door"), ("01:22", "draw_frame"),
    ("01:37", "chip_exit"), ("02:07", "chip_forgot"), ("02:22", "draw_gallery"), ("02:37", "chip_door"),
    ("03:07", "draw_ask"), ("03:37", "chip_exit"), ("04:07", "chip_flip"), ("04:22", "chip_forgot"),
    ("04:37", "chip_last_call"), ("04:47", "chip_exit"), ("04:54", "chip_last_call"),
]
SIGN_LATE_SECONDS = 8 * 60   # a slot that could not play within this long (an anchor, a late start) is dropped
SPINNER_TIMES = ("22:22", "23:22", "00:37", "01:52", "02:52", "03:22", "03:52")


def sign_slots() -> list[tuple[float, str]]:
    if not settings.SIGNAGE:
        return []
    slots = [(clock(hhmm), name) for hhmm, name in SIGNS]
    if signage.chip_names():
        slots.extend((clock(hhmm), "chip_spinner") for hhmm in SPINNER_TIMES)
    return sorted(slots)


# --- the pool -------------------------------------------------------------------

@dataclass
class Item:
    id: str                          # "line:25" (built-in), or a library id: "haze:fan_swing", "icon:heart"
    energy: int
    tags: set
    sound_ok: bool = True
    not_before: float | None = None
    note: str = ""

    @property
    def family(self) -> str | None:
        """Built-in family ("line", ...), or None for our own frames (which never change family)."""
        family = self.id.partition(":")[0]
        return family if family in ("line", "animation", "christmas", "outdoor") else None


def load_items() -> list[Item]:
    data = json.loads(PICKS_FILE.read_text())["effects"]
    items = []
    for key, e in data.items():
        family, _, index = key.partition(":")
        if family not in ("line", "animation", "christmas", "outdoor") or not index.isdigit():
            raise ValueError(f"{PICKS_FILE.name}: unknown effect id {key!r}")
        if not 1 <= e["energy"] <= 5:
            raise ValueError(f"{PICKS_FILE.name}: {key} energy must be 1-5")
        if family in BANNED_FAMILIES:
            continue
        items.append(Item(key, e["energy"], set(e["tags"]), e.get("sound_ok", True),
                          clock(e["not_before"]) if "not_before" in e else None, e.get("note", "")))
    for key, e in json.loads(PROGRAM_FILE.read_text())["looks"].items():
        items.append(Item(key, e["energy"], set(e["tags"]), False,
                          clock(e["not_before"]) if "not_before" in e else None, e["note"]))
    for kind in FILL_KINDS:                          # keyframed loops, haze looks, geometry: our own looks
        for entry in library.find(kind=kind):
            items.append(Item(entry.id, entry.energy, set(entry.base), False, note=entry.note))
    if STINGS:                                       # no flashing: an all-night fill is not a drop
        for entry in library.find(kind=tuple(STING_SECONDS), tags={"sting"}, exclude={"strobe"}):
            items.append(Item(entry.id, entry.energy, set(entry.base), False, note=entry.note))
    return items


# --- hard cues ------------------------------------------------------------------

def two_lines(top: str, bottom: str, c1: str, c2: str, h1: float = 150, h2: float = 110):
    return art.combine(words(top, c1, h1, y=80), words(bottom, c2, h2, y=-125))


def _anchor(hhmm: str, label: str, points, motion=None, hold: float = 25) -> Cue:
    return frame(clock(hhmm), label, points, motion, hard=True, hold=hold, id=f"anchor:{hhmm}")


def _ring(hhmm: str, closed: int) -> Cue:
    """The hour sting: the countdown's ring pulses and settles a notch further shut each hour (seeds the motif)."""
    return program(clock(hhmm), f"The ring closes a notch ({closed}/200)", choreo.ring_notch(closed), hard=True,
                   hold=16, id=f"anchor:ring:{hhmm}")


def opening(haze: bool) -> list[Cue]:
    """Warning, first light, and a welcome that hands back to the quiet rotation."""
    warning = nye_countdown.epilepsy_warning(clock("21:30:03"))
    for i, cue in enumerate(warning):
        cue.hard = True
        cue.id = f"opening:warning:{i}"
        cue.hold = 6 if i == len(warning) - 1 else 2
    def title(at: str, *lines: str, color: str = "cyan", picture=None) -> Cue:
        budget = art.DRAW_POINT_BUDGET - len(picture or [])
        centres = (95, -105) if len(lines) == 2 else (0,)
        if picture:
            centres = (-110,) if len(lines) == 1 else (-70, -205)
        height = 150 if not picture else 110
        counts = [len(words(line, "white", height, budget=1000)) for line in lines]
        letters = [fine_words(line, color if i == len(lines) - 1 else "white", height, "Futural",
                              budget * count // sum(counts), y=y)
                   for i, (line, y, count) in enumerate(zip(lines, centres, counts))]
        return _anchor(at, "Welcome: " + " ".join(lines), art.combine(picture or [], *letters), hold=4.5)

    first, second = split_name(settings.PARTY_NAME, first_line_words=1)
    party = ("AT " + first, second) if second else ("AT " + first,)
    cues = [
        *warning,
        blackout(clock("21:30:15"), "Wake-up: dark beat", hard=True, hold=2, id="opening:dark"),
        _anchor("21:30:18", "Wake-up: one blue line",
                beams.sheet("blue", half=260) if haze else brand.knot_partial(0.3, "blue"), hold=5),
        _anchor("21:30:25", "Wake-up: the light opens",
                beams.cone("cyan", radius=190) if haze else brand.knot_partial(0.65, "cyan"), {5: 100}, 5),
        title("21:30:33", "YOU HAVE FOUND", "YOURSELF"),
        title("21:30:40", *party),
        title("21:30:47", str(EVENT_MIDNIGHT.year - 1)),
        title("21:30:53", "THANK YOU", "FOR JOINING", color="yellow"),
        blackout(clock("21:30:59"), "Welcome: dark before the A-Knot", hard=True, hold=2, id="opening:logo-dark"),
        _anchor("21:31:02", "Welcome: A-Knot reveal", brand.knot("cyan", size=510), hold=6),
        title("21:31:09", "< THAT WAS", "MY LOGO"),
        title("21:31:15", "IF YOU WERE", "WONDERING"),
        title("21:31:21", "ENJOY THE PARTY"),
        title("21:31:27", "HAVE FUN", color="yellow"),
        title("21:31:33", "DRINK RESPONSIBLY", color="white"),
    ]
    if settings.NYE_PARROT_GUEST:
        from shows.opening_parrot import parrot

        bird = parrot()
        cues.extend([
            title("21:31:39", f"TELL {settings.NYE_PARROT_GUEST.upper()}", picture=bird),
            title("21:31:45", settings.NYE_PARROT_MESSAGE[0], color="yellow", picture=bird),
            title("21:31:51", settings.NYE_PARROT_MESSAGE[1], color="yellow", picture=bird),
        ])
    return cues + [
        title("21:31:57", "PROPER LASER"),
        title("21:32:03", "SHOWS TO COME"),
        title("21:32:09", "NYE COUNTDOWN", color="yellow"),
        title("21:32:15", "IN STORE FOR YOU", color="yellow"),
        _anchor("21:32:22", "Welcome: small A-Knot", brand.knot("cyan", size=195), hold=10),
    ]


def anchors(haze: bool = HAZE) -> list[Cue]:
    return [
        *opening(haze),
        _anchor("22:00", "2 HOURS TO GO", two_lines("2 HOURS", "TO GO", "cyan", "white"), hold=22),
        _ring("22:00:22", 100),
        _anchor("23:00", "1 HOUR TO GO", two_lines("1 HOUR", "TO GO", "purple", "white"), {7: 170, 8: 170}, 22),
        _ring("23:00:22", 150),
        _anchor("23:30", "30 MIN TO GO", two_lines("30 MIN", "TO GO", "red", "white"), "coin", 25),
        # 10:00 and 5:00 to go are part of the countdown itself (The Gathering, shows/nye_countdown.py)
        _anchor("01:00", "2027 lockup", brand.year_lockup("2027", "neon"), {8: 200}, 25),
        _anchor("04:58", "THANK YOU", two_lines("THANK", "YOU", "yellow", "white", 160, 160), hold=45),
        _anchor("04:58:45", "End card: A-Knot + 2027", nye_countdown.end_card(), hold=75),
        blackout(clock("05:00"), "Good night: dark", hard=True, id="anchor:end"),
    ]


COUNTDOWN_END = clock("00:04:23")  # visuals end during the quiet interval before Firefly


def countdown() -> list[Cue]:
    cues = sorted(nye_countdown.cues(), key=lambda c: c.at)
    for cue, nxt in zip(cues, cues[1:] + [None]):
        cue.hard = True
        cue.id = cue.id or f"countdown:{cue.label}"
        cue.hold = (nxt.at if nxt else COUNTDOWN_END) - cue.at
    return cues


# --- the plan ---------------------------------------------------------------------

class NightPlan:
    power_on_at = LASER_START

    def __init__(self, seed: int = SEED, haze: bool = HAZE) -> None:
        self.rng = random.Random(seed)
        self.chip_seed = seed
        self.haze = haze
        self.items = [i for i in load_items() if haze or "haze" not in i.tags]
        self.program_looks = json.loads(PROGRAM_FILE.read_text())["looks"]
        self.queue: list[Cue] = []
        self.recent: list[str] = []
        self.level: int | None = None
        self.high_streak = 0
        self.phase_name: str | None = None
        self.family: str | None = None          # the projector's current built-in family, if known
        self.family_until = -float("inf")
        self.family_switches: list[tuple[float, str]] = []
        self.next_moment = -float("inf")
        self.moment_count = 0
        self.fill_since_piece = 0
        self.interlude = 0
        self.quiet_look = 0
        self.scene_plays = {name: 0 for name in SCENES}
        self.last_kind: str | None = None
        self.signs = sign_slots()
        self.energy_override: int | None = None
        self.focus: str | None = None
        self.signage = True
        built = show.build(countdown())
        self._lock = (built[0].send_start - 15, COUNTDOWN_END)

    # -- interface --------------------------------------------------------------------

    def hard_cues(self) -> list[Cue]:
        return anchors(self.haze) + countdown()

    def lock_windows(self) -> list[tuple[float, float]]:
        return [self._lock]

    def phase_at(self, t: float) -> Phase | None:
        if self._lock[0] <= t < self._lock[1]:
            return COUNTDOWN
        return next((p for p in PHASES if p.start <= t < p.end), None)

    def next_soft(self, t: float, ctx) -> Cue | None:
        phase = self.phase_at(t)
        if phase is None or phase is COUNTDOWN:
            return None
        room = ctx.seconds_until_next_hard
        if room < MIN_LOOK_SECONDS:
            return None   # an anchor is about to cut in: keep the current look rather than flash a new one
        if phase.name != self.phase_name:
            self._enter(phase, t)
        elif not self.queue and t >= self.family_until and len(phase.families) > 1:
            self._choose_family(phase, t, change=True)   # block over: one title card, then a new family
        if not self.queue and self._sign_due(t) and self.signage and self.focus is None:
            self._queue_sign(phase, t, room)
        if not self.queue and t < SONG_SHOWS_START and self.focus is None and self.energy_override is None:
            return self._quiet_fill()
        if not self.queue:
            if phase.moments and t >= self.next_moment and room > 60:
                self._moment(phase, t)
            elif self.fill_since_piece >= INTERLUDES[self.interlude % 2] and room > 75:
                self._queue_scene(phase, t)
        if self.queue:
            cue = self.queue.pop(0)
        else:
            cue = self._fill(phase, t, ctx)
            self.fill_since_piece += 1
        if cue is not None:
            self.recent.append(cue.id)
        return cue

    def inject(self, piece: str, t: float) -> None:
        phase = self.phase_at(t)
        if phase is None or phase is COUNTDOWN:
            phase = PHASES[-1]
        name = "blade_storm" if self.haze else "knot_overdrive"
        self.queue = self._steps(SCENES[name].build(phase.palette), "go big", 5) + self.queue
        self.level = phase.energy[1]

    def message_cue(self, text: str) -> Cue:
        text = text.upper().strip()
        words_ = text.split()
        if len(text) > 12 and len(words_) > 1:
            half = (len(words_) + 1) // 2
            points = two_lines(" ".join(words_[:half]), " ".join(words_[half:]), "white", "cyan", 130, 130)
        else:
            points = words(text, "white", 160)
        return frame(0, f"message: {text}", points, {8: 150}, hold=20, id="frame:message")

    # -- operator controls ---------------------------------------------------------------

    def set_energy(self, level: int | None) -> None:
        """Pin the set list to one energy level (1-5), or None to ride each phase's own waves again."""
        if level is not None and not 1 <= level <= 5:
            raise ValueError("energy is 1-5 or auto")
        self.energy_override, self.queue = level, []

    def set_focus(self, focus: str | None) -> None:
        """Narrow what plays to one focus in FOCUS (e.g. "haze": beams in the haze only), or None for everything."""
        if focus is not None and focus not in FOCUS:
            raise ValueError(f"focus is auto or one of {', '.join(FOCUS)}")
        self.focus, self.queue = focus, []

    def set_signage(self, on: bool) -> None:
        self.signage = on

    def play_scene(self, name: str, t: float, force: bool = False) -> None:
        """Play one scene next, ahead of anything queued. Scenes saved for after midnight need force before it."""
        scene = SCENES.get(name)
        if scene is None:
            raise ValueError(f"no scene called {name!r}")
        if scene.after_midnight and t < self._lock[1] and not force:
            raise ValueError(f"{name} is saved for after midnight")
        phase = self.phase_at(t)
        if phase is None or phase is COUNTDOWN:
            phase = PHASES[-1]
        steps = self._sign_steps(name, phase, t) if scene.kind == "sign" else scene.for_room(phase.palette, haze=self.haze)
        self.scene_plays[name] += 1
        self.queue = self._steps(steps, name.replace("_", " "), scene.energy, name)

    def controls(self) -> dict:
        """The operator settings now in force, for the console."""
        return {"energy": self.energy_override, "focus": self.focus, "signage": self.signage,
                "level": self.level, "focuses": list(FOCUS)}

    def scene_menu(self) -> list[dict]:
        return [{"name": s.name, "kind": s.kind, "energy": s.energy, "after_midnight": s.after_midnight}
                for s in SCENES.values()]

    def _range(self, phase: Phase) -> tuple[int, int]:
        o = self.energy_override
        return (o, o) if o else phase.energy

    def _hold(self, phase: Phase) -> tuple[float, float]:
        return OVERRIDE_HOLD[self.energy_override] if self.energy_override else phase.hold

    # -- generation ------------------------------------------------------------------

    def _enter(self, phase: Phase, t: float) -> None:
        """Phase change: dark beat -> logo sting -> the phase's opening piece."""
        first = self.phase_name is None
        self.phase_name = phase.name
        self.level = phase.energy[0]
        self.high_streak = 0
        self.queue = []
        if t < SONG_SHOWS_START:
            return
        if phase.name == "new_year":
            self.family = nye_countdown.FAMILY   # the countdown left the projector in this family
        self._choose_family(phase, t)
        if phase.moments:
            minutes = phase.moments
            mark = (int((t - clock("00:00")) // (minutes * 60)) + 1) * minutes * 60
            self.next_moment = mark
        if not first and phase.name != "build":
            self.queue += self._steps(brand.logo_sting(phase.palette), "transition")
        if phase.name == "new_year":   # the countdown has just ended: open the new year with the fireworks scene
            self._queue_scene(phase, t, name="fireworks_show")
        else:
            self._queue_scene(phase, t, energy=phase.energy[0])

    def _quiet_fill(self) -> Cue:
        """Cycle through long, sparse looks between the early signs."""
        index = self.quiet_look % 4
        self.quiet_look += 1
        if index == 0 or not self.haze and index == 2:
            label, points, motion = "Small A-Knot", brand.knot("cyan", size=195), None
        elif index == 1:
            label = "Slow blue sheet" if self.haze else "Small blue ring"
            points = beams.sheet("blue", half=265) if self.haze else beams.cone("blue", radius=95)
            motion = {11: 10} if self.haze else None
        elif index == 2:
            label, points, motion = "Quiet cyan cone", beams.cone("cyan", radius=185), {5: 100}
        else:
            label, points, motion = "Small A-Knot, gentle wave", brand.knot("white", size=215), {11: 10}
        return frame(0, label, points, motion, hold=55, id=f"quiet:{index}", energy=1)

    def target(self, phase: Phase, t: float) -> float:
        """The energy wave: lo -> hi across each stretch between two moments, then back to lo."""
        lo, hi = self._range(phase)
        period = (phase.moments or 15) * 60
        return lo + (hi - lo) * ((t - phase.start) % period) / period

    def _moment(self, phase: Phase, t: float) -> None:
        """The wave's crest, on the quarter hour: :00 the A-Knot, :15/:45 the name or the mark, :30 a haze showcase."""
        minute = int(round((self.next_moment % H) / 60)) % 60
        self.next_moment += phase.moments * 60
        hi = self._range(phase)[1]
        if minute == 0:
            kinds = ("knot",)
        elif minute == 30 and self.haze:
            kinds = ("beam",)
        else:
            kinds = ("type", "knot")[self.moment_count % 2:][:1]
        self.moment_count += 1
        self._queue_scene(phase, t, kinds=kinds, energy=hi, why=f"moment :{minute:02d}")

    def _sign_due(self, t: float) -> bool:
        while self.signs and t - self.signs[0][0] > SIGN_LATE_SECONDS:
            self.signs.pop(0)
        return bool(self.signs) and t >= self.signs[0][0]

    def _sign_steps(self, name: str, phase: Phase, t: float) -> list[brand.Step]:
        if name != "chip_spinner":
            return signage.build(name, phase.palette, t)
        # A deferred sign must offer the same guests on retry, without advancing the fill RNG.
        names = signage.chip_names()
        size = signage.CHIPS_PER_ROUND
        rounds = max(1, (len(names) + size - 1) // size)
        cycle, index = divmod(self.scene_plays[name], rounds)
        random.Random(f"chips:{self.chip_seed}:{cycle}").shuffle(names)
        return signage.chip_spinner(signage.Ctx(phase.palette, t), names[index * size:(index + 1) * size])

    def _queue_sign(self, phase: Phase, t: float, room: float) -> None:
        """Signage between two scenes: it keeps its own colours, and leaves the energy wave where it was."""
        _, name = self.signs[0]
        steps = self._sign_steps(name, phase, t)
        energy = min(phase.energy[1], signage.SCENES[name][1])
        cues = self._steps(steps, f"signage {name}", energy, name)
        # Six detailed name frames can take longer to send than the average signage step.
        if room <= sum(show.encode(cue).seconds + cue.hold for cue in cues) + 5:
            return
        self.signs.pop(0)
        self.scene_plays[name] += 1
        self.queue += cues

    def _queue_scene(self, phase: Phase, t: float, *, kinds: tuple | None = None, energy: float | None = None,
                     name: str | None = None, why: str | None = None) -> None:
        """Queue one authored scene: the least-played one that fits the phase, nearest the energy wanted,
        and of a different kind from the last (beams lead, then a picture, then beams again)."""
        self.fill_since_piece = 0
        self.interlude += 1
        scene = SCENES[name] if name else self._pick_scene(phase, t, kinds, energy)
        if scene is None:
            return
        self.scene_plays[scene.name] += 1
        self.last_kind = scene.kind
        self.level = scene.energy
        self.queue += self._steps(scene.for_room(phase.palette, haze=self.haze), why or scene.name.replace("_", " "), scene.energy,
                                  scene.name)

    def _pick_scene(self, phase: Phase, t: float, kinds: tuple | None, energy: float | None) -> SceneDef | None:
        lo, hi = self._range(phase)
        want = self.target(phase, t) if energy is None else (hi if self.energy_override else energy)
        after = t >= self._lock[1]
        allowed = FOCUS[self.focus][0] if self.focus else phase.kinds
        kinds = tuple(k for k in (kinds or allowed) if k in allowed)
        if self.focus and not kinds:          # a moment of another kind: the focus plays its own instead
            kinds = allowed

        def fits(scene: SceneDef, any_energy: bool = False) -> bool:
            return ((any_energy or lo <= scene.energy <= hi) and scene.kind in kinds
                    and (after or not scene.after_midnight)
                    and (not scene.only or phase.name in scene.only) and (self.haze or scene.kind != "beam"))

        pool = [s for s in SCENES.values() if fits(s)] or [s for s in SCENES.values() if fits(s, True)]
        if not pool:
            return None
        least = min(self.scene_plays[s.name] for s in pool)
        weights = [(1 / (0.4 + abs(s.energy - want)) ** 2)             # nearest the energy wanted
                   * 0.2 ** (self.scene_plays[s.name] - least)           # least played first
                   * (0.25 if s.kind == self.last_kind else 1.0)         # alternate what leads
                   for s in pool]
        return self.rng.choices(pool, weights)[0]

    def _choose_family(self, phase: Phase, t: float, change: bool = False) -> None:
        """Keep the current family while allowed (no title card); otherwise switch once, for a block."""
        def usable(family):
            return sum(1 for i in self._eligible(phase, t, family=family) if i.family) >= 6
        if not change and self.family in phase.families and usable(self.family):
            if t >= self.family_until:
                self.family_until = t + FAMILY_BLOCK_SECONDS
            return
        options = [f for f in phase.families if f != self.family and usable(f)] or \
                  [f for f in phase.families if usable(f)] or list(phase.families)
        new = self.rng.choice(options) if change else options[0]
        if new != self.family:
            self.family_switches.append((t, new))
        self.family, self.family_until = new, t + FAMILY_BLOCK_SECONDS

    def _eligible(self, phase: Phase, t: float, family: str | None = "current") -> list[Item]:
        family = self.family if family == "current" else family
        out = []
        for item in self.items:
            if item.family is not None and family is not None and item.family != family:
                continue
            if self.focus is not None:
                if not item.tags & FOCUS[self.focus][1]:
                    continue
            elif phase.tags is not None and self.energy_override is None and not (item.tags & phase.tags):
                continue
            if item.tags & phase.exclude:
                continue
            if item.not_before is not None and t < item.not_before:
                continue
            if "reserved" in item.tags and t < self._lock[1]:
                continue   # the countdown's own looks (bursts, shells, the closing ring) stay new until midnight
            out.append(item)
        return out

    def _fill(self, phase: Phase, t: float, ctx) -> Cue | None:
        lo, hi = self._range(phase)
        hi = min(5, hi + ctx.energy_bias)
        if self.high_streak >= 4 and self.energy_override is None:   # forced breather after a run of high cues
            self.level, self.high_streak = lo, 0
        else:                                         # ride the wave, with a little wobble
            self.level = max(lo, min(hi, round(self.target(phase, t)) + self.rng.choice((-1, 0, 0, 1))))
        pool = self._eligible(phase, t)
        if not pool:
            return None
        recent = set(ctx.recent[-12:]) | set(self.recent[-12:])
        fresh = [i for i in pool if i.id not in recent] or pool
        weights = [3 if i.energy == self.level else 1 if abs(i.energy - self.level) == 1 else 0 for i in fresh]
        if not any(weights):
            weights = [1] * len(fresh)
        if self.haze:  # with haze in the room, beam-friendly looks are the stars of the night
            weights = [w * HAZE_WEIGHT if "haze" in i.tags else w for w, i in zip(weights, fresh)]
        weights = [w * STING_WEIGHT if "sting" in i.tags else w for w, i in zip(weights, fresh)]
        item = self.rng.choices(fresh, weights)[0]
        self.high_streak = self.high_streak + 1 if item.energy >= 4 else 0
        hold = self.rng.uniform(*self._hold(phase)) * (0.8 if item.energy >= 4 else 1.0)
        return self._item_cue(item, phase, t, hold)

    def _item_cue(self, item: Item, phase: Phase, t: float, hold: float) -> Cue:
        kind = item.id.partition(":")[0]
        if "sting" in item.tags:
            return self._sting(item, phase)
        if kind in FILL_KINDS:
            cue = library.get(item.id).cues(0, hold=hold)[0]
            look = cue.label.partition(": ")[2]
            cue.label = f"{phase.name}: haze {look}" if kind == "haze" else f"{phase.name}: {look}"
            return cue
        if item.id.startswith("prog:"):
            e = self.program_looks[item.id]
            scene = Scene(e["group"], e["picture"], 25, e.get("channels", {}))
            return program(0, f"{phase.name}: {item.note}", scene, hold=hold, id=item.id, energy=item.energy)
        family, index = item.id.split(":")
        jump = item.energy >= 3 and self.rng.random() < phase.jump
        sound = item.sound_ok and self.rng.random() < phase.sound
        return builtin(0, f"{phase.name}: {item.note or item.id}", family, int(index),
                       color="jump" if jump else "original", size=phase.size, speed=phase.speed,
                       sound=sound, hold=hold, id=item.id, energy=item.energy)

    def _sting(self, item: Item, phase: Phase) -> Cue:
        """A short look from the library between two longer ones: a pictogram stepping through its animation in
        the phase's colours (its later steps are queued behind the first), or beams on the 120 BPM pulse."""
        entry, kind = library.get(item.id), item.id.partition(":")[0]
        if kind == "icon":
            steps = min(3, entry.step_count)
            cues = entry.cues(0, hold=STING_SECONDS[kind] * steps, beats=2 * steps, label=f"{phase.name}: sting",
                              colors=(brand.PALETTES[phase.palette][0], "white"), size=260)
        else:
            cues = entry.cues(0, hold=STING_SECONDS[kind], label=f"{phase.name}: sting", k=self.rng.randrange(3))
        self.queue += cues[1:]
        return cues[0]

    def _steps(self, steps: list[brand.Step], why: str, energy: int = 0, scene: str = "") -> list[Cue]:
        cues = []
        for n, step in enumerate(steps, 1):
            label = f"{why} {n}/{len(steps)}: {step.label}"
            key = f"scene:{scene}:{n}" if scene else "frame:" + step.label.lower().replace(" ", "_")[:40]
            if step.scenes is not None:
                cues.append(program(0, label, step.scenes, hold=step.hold, id=key, energy=energy))
            elif step.points is None:
                cues.append(blackout(0, f"{why}: dark beat", hold=step.hold, id="blackout:beat"))
            else:
                cues.append(frame(0, label, step.points, step.motion, hold=step.hold, id=key, energy=energy))
        return cues
