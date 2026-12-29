"""Cue-list show engine: one custom frame or one built-in effect per cue, landed on a beat.

The projector must never be streamed to (back-to-back frames desync it into
colour flashes and galvo noise). So a show is a sparse list of cues; each cue
is sent once and then left alone while the projector animates it by itself
(built-in effects, or the draw command's cnf motion block).

Timing model, mirroring LaserClient.send():
  * every command goes out as 20-byte writes, DEFAULT_WRITE_DELAY apart;
  * consecutive commands are at least COMMAND_GAP_SECONDS apart;
  * a frame draws while it arrives, so a cue "lands" when its last write is out.
Each cue is scheduled to START sending early enough that it lands at its time
offset `at` (seconds relative to midnight; negative = before). build() refuses a
cue list in which any cue would still be sending (plus the gap) when the next
must start.

Live (all-night) use adds hard/soft cues: hard cues are prebuilt with build();
soft cues are encoded one at a time with encode() and may only be sent when
fits_before() says they finish (plus gap and margin) before the next hard cue.
"""

from __future__ import annotations

import asyncio
import math
import time
from dataclasses import dataclass, field

from . import art, calibration, native
from .client import COMMAND_GAP_SECONDS, DEFAULT_WRITE_DELAY, WRITE_CHUNK_SIZE
from .protocol import draw_points_command, mode_command, parse_draw_block

# Per-write cost on top of the pacing sleep (the unacked write call itself plus
# asyncio timer overshoot). A conservative estimate; play() reports real lateness.
WRITE_OVERHEAD_SECONDS = 0.002
# Extra breathing room required between cues beyond the client's own 0.3 s gap.
MIN_SLACK_SECONDS = 0.05
# A soft (live) cue must finish this much earlier than the gap before a hard cue.
SOFT_MARGIN_SECONDS = 0.5
# A cue that would land later than this is skipped rather than sent off-beat.
LATE_TOLERANCE_SECONDS = 0.5

FRAME, BUILTIN, BLACKOUT = "frame", "builtin", "blackout"


class ShowError(ValueError):
    pass


@dataclass(eq=False)  # identity semantics: two identical-looking cues are still two cues
class Cue:
    at: float                      # landing time, seconds relative to midnight
    kind: str                      # FRAME | BUILTIN | BLACKOUT
    label: str
    points: list[list[int]] | None = None
    cnf: list[int] | None = None
    motion: str = ""               # human-readable motion / effect description
    effect: tuple | None = None    # (family, index) for built-ins
    commands: list[str] = field(default_factory=list)
    send_start: float = 0.0        # filled in by build()/encode()
    slack: float | None = None     # spare time before this cue may start
    hard: bool = False             # live: immutable, lands exactly on `at`
    hold: float = 0.0              # live: seconds this look stays before the next soft cue
    id: str = ""                   # live: effect/piece id for variety tracking ("line:25", "frame:welcome")
    energy: int = 0                # live: 1..5 if the plan knows it (timeline / energy strip)
    drawn_beams: bool = False      # a built-in look redrawn as beams (lightelf/overhead.py)
    program_scenes: list | None = None     # Program lists: the scenes behind commands[0] (see split_slot_one)

    @property
    def nbytes(self) -> int:
        return sum(len(c) // 2 for c in self.commands)

    @property
    def seconds(self) -> float:
        return cue_seconds(self.commands)

    @property
    def key(self) -> str:
        """Id for variety tracking: explicit id, else the built-in effect, else the label."""
        if self.id:
            return self.id
        if self.effect:
            return f"{self.effect[0]}:{self.effect[1]}"
        return f"{self.kind}:{self.label}"


# --- cue constructors ---------------------------------------------------------

MOTION_NAMES = {4: "size", 5: "scale-fx", 6: "rotate", 7: "h-spin", 8: "v-spin",
                9: "scroll-x", 10: "scroll-y", 11: "warp", 12: "draw-on"}


def motion_values(motion: str | dict[int, int] | None) -> tuple[list[int] | None, str]:
    """Named art.MOTION preset or {cnf index: value} -> (13-int cnf block, description)."""
    if not motion:
        return None, "static"
    if isinstance(motion, str):
        return art.motion_cnf(motion), motion
    cnf = [0] * 13
    for index, value in motion.items():
        cnf[index] = value
    desc = " ".join(f"{MOTION_NAMES.get(i, i)}={v}" for i, v in sorted(motion.items()))
    return cnf, desc


def frame(at: float, label: str, points: list[list[int]], motion=None, **live) -> Cue:
    """live: optional hard=, hold=, id=, energy= (see Cue)."""
    cnf, desc = motion_values(motion)
    return Cue(at, FRAME, label, points=points, cnf=cnf, motion=desc, **live)


def builtin(at: float, label: str, family: str, index: int, *, color: str = "original",
            size: int = 60, speed: int = 70, sound: bool = False, **live) -> Cue:
    desc = f"{family} {index}, colour {color}, size {size}, speed {speed}" + (", sound" if sound else "")
    cue = Cue(at, BUILTIN, label, motion=desc, effect=(family, index), **live)
    cue.commands = native.effect_commands(family, index, color=color, size=size,
                                          speed=speed, sound_reactive=sound)
    return cue


# A list whose slot one is at least this long gets it split (see opens_on_time). Shorter ones are at most a step late.
SPLIT_SLOT_ONE_SECONDS = 0.5
SPLIT_SLACK_SECONDS = 0.07     # the split's extra write must leave this much spare time before the send


def opens_on_time(scenes: list) -> list:
    """The projector doesn't reset its step timer for a new list: slot one stays up until its own length has passed
    since the previous step began, and only then does slot two (where every list here opens) play. A 25.5 s hold in
    slot one can hide a whole look. Keep 0.1 s of it there and put the rest last: same order, same loop length."""
    import dataclasses
    from lightelf.program import MAX_SCENES
    if len(scenes) < 2 or scenes[0].seconds < SPLIT_SLOT_ONE_SECONDS or scenes[0] == scenes[1]:
        return scenes
    steps = scenes[1:]
    if len(scenes) == MAX_SCENES:
        if scenes[0].seconds < 4:
            return scenes
        steps = steps[:-1]          # full, and it ends in a long hold: start the hold one short step sooner
    return [dataclasses.replace(scenes[0], seconds=.1), *steps, dataclasses.replace(scenes[0], seconds=round(scenes[0].seconds - .1, 1))]


def split_slot_one(cue: Cue, prev: Cue | None = None) -> None:
    """Send `cue`'s list as opens_on_time() has it, if the extra step can still be sent after `prev`. Done once the
    show is laid out, so that no score has to drop or thin a look to make room for it."""
    from lightelf.program import scenes_command
    if not cue.program_scenes or not cue.commands or cue.commands[0] != scenes_command(cue.program_scenes):
        return
    scenes = opens_on_time(cue.program_scenes)
    commands = [scenes_command(scenes), *cue.commands[1:]]
    send_start = cue.at - cue_seconds(commands)
    if prev is None or send_start - prev.at - COMMAND_GAP_SECONDS >= SPLIT_SLACK_SECONDS:
        cue.program_scenes, cue.commands, cue.send_start = scenes, commands, send_start


def program(at: float, label: str, scene, **live) -> Cue:
    """A Program-mode graphic (lightelf.program.Scene), or a list of scenes that the projector steps and loops
    by itself (keyframed animation, see shows/choreo.py). Never changes the projector's remembered built-in
    family, so it never plays a title card. Enters Program mode each time (idempotent)."""
    from lightelf.program import enter_command, scenes_command
    import dataclasses
    scenes = scene if isinstance(scene, list) else [scene]
    scenes = [dataclasses.replace(sc, channels=_ROOM.scene_channels(sc.channels)) for sc in scenes]
    first = scenes[0]
    extra = " ".join(f"{k}={v}" for k, v in first.channels.items())
    if len(scenes) > 1:
        extra = f"seq x{len(scenes)} {extra}"
    cue = Cue(at, BUILTIN, label, motion=f"program {first.group} {first.picture} {extra}".strip(), **live)
    cue.commands = [scenes_command(scenes), enter_command()]
    cue.program_scenes = scenes
    return cue


def is_program(cue: Cue) -> bool:
    return cue.motion.startswith("program")


def chain(cues: list[Cue]) -> list[Cue]:
    """A Program list that follows another needs no mode switch: send the list alone, so the new look starts the
    moment it lands, on its beat (with the switch after it, the list could take effect ~0.5 s early). It is also
    ~0.5 s quicker to send, which is what lets beat-locked lists follow each other closely."""
    cues = sorted(cues, key=lambda q: q.at)
    for prev, cue in zip(cues, cues[1:]):
        if is_program(cue) and is_program(prev):
            cue.commands = cue.commands[:1]
    return cues


def standalone(cue: Cue) -> list[str]:
    """The commands that show `cue` whatever came before it: a chained Program list gets its mode switch back
    (for a show started part-way through, or a look re-sent after a reconnect)."""
    if is_program(cue) and len(cue.commands) == 1:
        from lightelf.program import enter_command
        return cue.commands + [enter_command()]
    return cue.commands


def blackout(at: float, label: str = "blackout", **live) -> Cue:
    """An empty frame (two blanked points): instant darkness, galvos parked at centre."""
    return Cue(at, BLACKOUT, label, points=[], motion="dark", **live)


# --- timing -------------------------------------------------------------------

def command_seconds(hex_command: str) -> float:
    writes = math.ceil(len(hex_command) // 2 / WRITE_CHUNK_SIZE)
    return writes * (DEFAULT_WRITE_DELAY + WRITE_OVERHEAD_SECONDS)


def cue_seconds(commands: list[str]) -> float:
    return sum(command_seconds(c) for c in commands) + COMMAND_GAP_SECONDS * max(0, len(commands) - 1)


def fits_before(cue: Cue, now: float, next_hard: Cue | None, margin: float = SOFT_MARGIN_SECONDS) -> bool:
    """True if `cue`, started now, is fully sent (plus gap and margin) before next_hard must start.

    `cue` must be encoded (encode()/build()) and next_hard built.
    """
    if next_hard is None:
        return True
    return now + cue.seconds + COMMAND_GAP_SECONDS + margin <= next_hard.send_start


# --- build + validate -----------------------------------------------------------

def _frame_problems(cue: Cue, sent: list | None = None) -> list[str]:
    """Checks a frame as authored (budget, bounds) and as sent (`sent`: after the room calibration)."""
    sent = cue.points if sent is None else sent
    problems = []
    if len(cue.points) > art.DRAW_POINT_BUDGET:
        problems.append(f"{len(cue.points)} points > {art.DRAW_POINT_BUDGET}")
    if art.frame_bounds(cue.points) > art.PROJECTOR_LIMIT:
        problems.append(f"coordinate {art.frame_bounds(cue.points)} outside ±{art.PROJECTOR_LIMIT}")
    if cue.cnf is not None and (len(cue.cnf) != 13 or not all(0 <= v <= 255 for v in cue.cnf)):
        problems.append(f"bad cnf block {cue.cnf}")
    state = parse_draw_block(cue.commands[-1])
    if state.point_count != max(2, len(sent)):  # empty frame = 2 blanked points
        problems.append(f"round-trip point count {state.point_count} != {len(sent)}")
    if list(state.config_values[:13]) != (cue.cnf or [0] * 13):
        problems.append("round-trip cnf block mismatch")
    return problems


_ROOM = calibration.load()     # where this room's wall is (calibration.json; identity when there is none)


def encode(cue: Cue, *, draw_mode_switch: bool = False, after_builtin: bool = True) -> Cue:
    """Encode one cue's commands and validate it (frames only). Raises ShowError.

    draw_mode_switch: fallback that sends the app's draw-mode command before a frame
    that follows a built-in (only needed if frames fail to replace a running built-in).
    """
    if cue.kind in (FRAME, BLACKOUT):
        cue.commands = []
        if draw_mode_switch and after_builtin:
            cue.commands.append(mode_command(mode="draw"))
        sent = _ROOM.apply(cue.points) if cue.points else cue.points
        cue.commands.append(draw_points_command(sent, cnf_values=cue.cnf, cmd_new_type=False))
        problems = _frame_problems(cue, sent)
        if problems:
            raise ShowError(f"{_when(cue.at)} {cue.label}: " + "; ".join(problems))
    elif not cue.commands:
        raise ShowError(f"{_when(cue.at)} {cue.label}: built-in cue has no commands")
    cue.send_start = cue.at - cue.seconds
    return cue


def build(cues: list[Cue], *, draw_mode_switch: bool = False, assume_builtin_before: bool = False) -> list[Cue]:
    """Encode every cue, validate frames, and schedule sends. Raises ShowError.

    assume_builtin_before: treat every frame as following a built-in (live mode,
    where soft cues of either kind may run in between hard cues).
    """
    cues = sorted(cues, key=lambda c: c.at)
    errors: list[str] = []
    previous_kind = BUILTIN  # unknown projector mode before the show
    for cue in cues:
        try:
            encode(cue, draw_mode_switch=draw_mode_switch,
                   after_builtin=assume_builtin_before or previous_kind == BUILTIN)
        except ShowError as error:
            errors.append(str(error))
            cue.send_start = cue.at - cue.seconds
        previous_kind = cue.kind

    for prev, cue in zip([None, *cues], cues):
        split_slot_one(cue, prev)
    for prev, cue in zip(cues, cues[1:]):
        earliest = prev.at + COMMAND_GAP_SECONDS
        cue.slack = cue.send_start - earliest
        if cue.slack < MIN_SLACK_SECONDS:
            errors.append(
                f"{_when(cue.at)} {cue.label!r} overlaps {_when(prev.at)} {prev.label!r}: it needs "
                f"{cue.seconds:.2f}s to send, so must start at {_when(cue.send_start)}, but the previous "
                f"cue lands at {_when(prev.at)} + {COMMAND_GAP_SECONDS}s gap "
                f"(slack {cue.slack:+.2f}s, need ≥{MIN_SLACK_SECONDS}s)")
    if errors:
        raise ShowError("show does not fit:\n  " + "\n  ".join(errors))
    return cues


def _when(seconds: float) -> str:
    sign = "-" if seconds < 0 else "+"
    m, s = divmod(abs(seconds), 60)
    h, m = divmod(int(m), 60)
    return f"T{sign}{h}:{m:02d}:{s:05.2f}" if h else f"T{sign}{m}:{s:05.2f}"


when = _when


# --- clock + playback -----------------------------------------------------------

class ShowClock:
    """Seconds relative to midnight, on the monotonic clock (immune to NTP steps mid-show).

    On macOS time.monotonic() is mach_absolute_time(): it stops while the Mac sleeps
    and is not NTP-disciplined, so long runs must resync() at safe moments.
    """

    def __init__(self, midnight_epoch: float) -> None:
        self.midnight_epoch = midnight_epoch
        self._mono_at_midnight: float | None = None
        self.resync()

    def resync(self) -> float:
        """Re-read the wall clock; returns how far show time jumped (0 on first call)."""
        before = self.now() if self._mono_at_midnight is not None else None
        self._mono_at_midnight = time.monotonic() + (self.midnight_epoch - time.time())
        return 0.0 if before is None else self.now() - before

    def now(self) -> float:
        return time.monotonic() - self._mono_at_midnight

    async def sleep(self, seconds: float) -> None:
        await asyncio.sleep(max(0.0, seconds))

    async def sleep_until(self, t: float) -> None:
        while (left := t - self.now()) > 0:
            await asyncio.sleep(min(left, 0.5))

    async def wait_until(self, t: float, commands: asyncio.Queue | None = None):
        """Sleep until show time t, returning early with an operator command if one arrives."""
        left = t - self.now()
        if commands is None:
            await self.sleep_until(t)
            return None
        if not commands.empty():
            return commands.get_nowait()
        if left <= 0:
            return None
        try:
            return await asyncio.wait_for(commands.get(), timeout=left)
        except asyncio.TimeoutError:
            return None


async def play(laser, cues: list[Cue], clock: ShowClock, log=print) -> None:
    """Send each cue so it lands on its beat. `laser` needs an async send(hex).

    Cues that can no longer land within LATE_TOLERANCE_SECONDS are skipped. If
    playback starts (or restarts after a reconnect) mid-show, the most recent
    past cue is re-sent first when there is time, so the wall shows the right look.
    """
    now = clock.now()
    first = next((i for i, c in enumerate(cues) if c.at - now > c.seconds - LATE_TOLERANCE_SECONDS), len(cues))
    upcoming = cues[first:]
    if 0 < first and upcoming:
        last_past = cues[first - 1]
        if upcoming[0].send_start - now > last_past.seconds + COMMAND_GAP_SECONDS + 0.2:
            log(f"catch-up: re-sending {last_past.label!r}")
            for command in standalone(last_past):
                await laser.send(command)
    for n, cue in enumerate(upcoming, 1):
        await clock.sleep_until(cue.send_start)
        if clock.now() + cue.seconds > cue.at + LATE_TOLERANCE_SECONDS:
            log(f"{_when(cue.at)}  SKIPPED (running late) {cue.label}")
            continue
        for command in cue.commands:
            await laser.send(command)
        late = clock.now() - cue.at
        log(f"{_when(cue.at)}  landed {late:+.2f}s  [{n}/{len(upcoming)}] {cue.label}")
