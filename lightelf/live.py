"""All-night live runner: hard cues land exactly, soft cues fill the gaps, the operator steers.

Contract: docs/night-design.md. The plan (shows/night.py) supplies prebuilt-able hard
cues, lock windows, and soft cues one at a time; this module owns timing and the link.

The one invariant: a soft or operator cue is sent only if it finishes (plus the
0.3 s gap and a margin) before the next hard cue must start, and never inside or
across the start of a lock window. Hard cues are never moved; one that can no
longer land within show.LATE_TOLERANCE_SECONDS is skipped.

Music (optional, lightelf/music.py): while Spotify plays a song that has a show, that song's cues take the
soft layer's place, on the song's own clock. The set list's own hard cues give way to a playing song; lock windows
(the countdown) and the hard cues inside them still win. The fill resumes when the song ends or stays paused.

Clocks and links are swappable so the same runner drives the real night
(ShowClock + BleLink) and offline simulation (VirtualClock + SimLink).
"""

from __future__ import annotations

import asyncio
import traceback
import datetime as dt
import math
import statistics
from collections import deque
from dataclasses import dataclass, field

from . import show
from .client import COMMAND_GAP_SECONDS
from .program import enter_command
from .protocol import power_command, query_command
from .show import BUILTIN, Cue

DEFAULT_SOFT_HOLD = 20.0     # plan forgot cue.hold
DEFAULT_HARD_HOLD = 10.0     # soft fill resumes this long after a hard cue (unless cue.hold says otherwise)
DEFAULT_MESSAGE_HOLD = 15.0
IDLE_RETRY = 15.0            # plan returned None: ask again after this
MAX_CUE_SECONDS = 2.0        # longest single cue on the wire (160-pt frame + draw-mode switch ~1.9 s)
RESYNC_EVERY = 60.0
JUMP_WARN = 0.5
_MODE, _POWER = enter_command()[:8], power_command(True, cmd_new_type=False)[:8]
HEARTBEAT_EVERY = 60.0       # after this long without traffic
HEARTBEAT_CLEAR = 3.0        # never this close to a hard cue
HEARTBEAT_TIMEOUT = 4.0
SEND_SLACK = 5.0             # past a command's own send time, a write is stuck: the link is treated as lost
PRELOCK_CHECK = 60.0         # clock check + resync this long before a lock window
PRELOCK_HEARTBEAT = 30.0     # link check this long before a lock window
GO_BIG_SECONDS = 300.0
PLAN_ERROR_LIMIT = 5         # identical plan errors in a row before soft fill rests
PLAN_REST = 300.0            # ...for this long, then tries again ('n' or 'r' wakes it at once)
HEARTBEAT_RETRY = 10.0       # one unanswered heartbeat: ask again this soon (two in a row: reconnect)
CLOSING = 180.0              # the night's last minutes (thank you, end card, dark) beat a song too
STEP_ERROR_PAUSE = 1.0       # an unexpected error in the loop: log it, wait this long, carry on
GOVEE_CLEAR = 300.0          # no hand-switched Govee run this close to a lock window (the countdown)
OPEN_TIMEOUT = 35.0          # longest one connection attempt may take (connect + unlock + settings)
QUICK_CONNECT_TIMEOUT = 6.0  # with a hard cue near: give up sooner and try again (real reconnects took 2-4 s)
QUICK_STATUS_TIMEOUT = 4.0
RECONNECT_STATUS_TIMEOUT = 9.0  # after a drop, try a fresh connection if the first status query goes unanswered
LOCK_CHECK_EVERY = 60.0      # inside a lock window: ask the projector if it is alive this often, in quiet gaps only
POWER_OFF_PATIENCE = 120.0   # at the end of the night: keep trying this long to switch the laser off
LINK_RETRY_MAX = 10.0        # backoff cap between reconnect attempts
LINK_LOUD_EVERY = 5          # shout every N identical link failures
MUSIC_POLL_CLEAR = 0.6       # no player read this close to a hard cue

PLAN_KEYS = {"e": "set_energy", "f": "set_focus", "s": "play_scene", "sig": "set_signage"}
HELP = ("keys: n next · h hold · b go big · m TEXT message · p pause (dark) · r resume · ! panic (power off) · "
        "e 1-5|auto energy · f haze|shapes|logo|auto focus · s SCENE play · sig on|off · music on|off · lat SECONDS · "
    "govee off|on|status")


@dataclass
class SoftContext:
    seconds_until_next_hard: float   # until the next hard send (or lock window); inf if none
    energy_bias: int                 # +1 for 5 min after "go big"
    recent: list[str]                # cue keys already shown, most recent last
    seconds_since_last_hard: float = math.inf   # small => a hard cue just interrupted (drop a stale set piece?)


@dataclass
class Sent:
    t: float          # show time the cue landed (s rel. midnight)
    cue: Cue
    source: str       # hard | soft | override | catch-up
    late: float       # landed minus intended (hard cues); 0 for soft
    phase: str


# --- clocks ----------------------------------------------------------------------

class VirtualClock:
    """Simulated show time. speed=None runs instantly; speed=N runs N x real time.

    script: [(t, "operator line")] delivered when the runner waits past t.
    jumps:  [(t, seconds)] wall-clock jumps (e.g. the Mac slept) that become visible
            at the first resync() at or after t, like ShowClock would see them.
    """

    def __init__(self, start: float, midnight_epoch: float = 0.0, *, speed: float | None = None,
                 script=(), jumps=()) -> None:
        self.t = start
        self.midnight_epoch = midnight_epoch
        self.speed = speed
        self.script = sorted(script, key=lambda item: item[0])
        self.jumps = sorted(jumps)

    def now(self) -> float:
        return self.t

    async def sleep(self, seconds: float) -> None:
        if seconds <= 0:
            return
        if self.speed:
            await asyncio.sleep(seconds / self.speed)
        self.t += seconds

    async def wait_until(self, t: float, commands: asyncio.Queue | None = None):
        if commands is not None and not commands.empty():
            return commands.get_nowait()
        if self.script and self.script[0][0] <= t:
            when, line = self.script.pop(0)
            await self.sleep(when - self.t)
            return line
        if t <= self.t:
            return None
        if self.speed and commands is not None:
            loop = asyncio.get_running_loop()
            started = loop.time()
            try:
                line = await asyncio.wait_for(commands.get(), timeout=(t - self.t) / self.speed)
            except asyncio.TimeoutError:
                self.t = t
                return None
            self.t += (loop.time() - started) * self.speed
            return line
        await self.sleep(t - self.t)
        return None

    def resync(self) -> float:
        jump = 0.0
        while self.jumps and self.jumps[0][0] <= self.t:
            jump += self.jumps.pop(0)[1]
        self.t += jump
        return jump


# --- links -------------------------------------------------------------------------

class SimLink:
    """Fake projector link with LaserClient's exact pacing, on any clock.

    drops: show times at which the link dies (the next send raises).
    fail_connects: how many connection attempts fail before one succeeds.
    deaf: (start, end) windows in which the link looks fine but nothing arrives: writes are accepted and lost
    (writes without response never fail by themselves), status queries go unanswered. A hung or out-of-range
    projector before macOS notices.
    """

    def __init__(self, clock, *, connect_seconds: float = 4.0, drops=(), fail_connects: int = 0, deaf=()) -> None:
        self.clock = clock
        self.connect_seconds = connect_seconds
        self.drops = sorted(drops)
        self.fail_connects = fail_connects
        self.deaf = list(deaf)
        self.connected = False
        self.opens = 0
        self.sent: list[tuple[float, float, str]] = []   # (start, end, hex) of every command that arrived
        self.lost: list[tuple[float, float, str]] = []   # ...and of every command sent into a deaf link
        self._last_end = -math.inf

    async def open(self, power_on: bool = True, quick: bool = False) -> None:
        await self.clock.sleep(self.connect_seconds)
        if self.fail_connects > 0:
            self.fail_connects -= 1
            raise ConnectionError("simulated: projector not found")
        self.connected = True
        self.opens += 1
        await self.send(power_command(power_on, cmd_new_type=False))

    async def close(self) -> None:
        self.connected = False

    async def send(self, hex_command: str) -> None:
        if self.drops and self.drops[0] <= self.clock.now():
            self.drops.pop(0)
            self.connected = False
            raise ConnectionError("simulated link drop")
        if not self.connected:
            raise ConnectionError("not connected")
        wait = self._last_end + COMMAND_GAP_SECONDS - self.clock.now()
        if wait > 0:
            await self.clock.sleep(wait)
        start = self.clock.now()
        await self.clock.sleep(show.command_seconds(hex_command))
        self._last_end = self.clock.now()
        (self.lost if self._deaf(start) else self.sent).append((start, self._last_end, hex_command))

    def _deaf(self, t: float) -> bool:
        return any(a <= t < b for a, b in self.deaf)

    async def heartbeat(self) -> None:
        await self.send(query_command([0, 0, 0, 0]))
        if self._deaf(self.clock.now()):
            await self.clock.sleep(HEARTBEAT_TIMEOUT)
            raise TimeoutError("simulated: no reply")
        await self.clock.sleep(0.1)  # reply


async def _quietly(awaitable) -> None:
    try:
        await asyncio.wait_for(awaitable, 10.0)
    except Exception:
        pass


async def apply_size(client) -> None:
    """Set the projector's display size to the room's calibration (calibration.json), if it says one and the
    projector isn't already there. Every other setting is written back exactly as the projector reported it."""
    from . import calibration
    from .protocol import parse_device_state

    room = calibration.load()
    if room.size is None:
        return
    _, raw = await client.query()
    settings = parse_device_state(raw).settings
    if settings is not None and settings.display_size != room.size:
        await client.send(calibration.settings_with(settings, display_size=max(10, min(100, int(room.size)))))


class BleLink:
    """The real projector, via LaserClient. Imported lazily: nothing touches Bluetooth until open()."""

    def __init__(self, address: str) -> None:
        self.address = address
        self.client = None
        self.direct_failures = 0   # direct (no-scan) connects that failed in a row
        self._opened_once = False
        self.sized = False         # the display size is set once a night, not on every reconnect
        self.on_drop = None        # called (on the event loop) when macOS reports the link lost

    async def open(self, power_on: bool = True, quick: bool = False) -> None:
        """Connect, unlock and switch the projector on (or off: power_on=False while panic is on, so a reconnect never
        lights a panicked laser, and a projector that power-cycled and booted lit goes dark again). One attempt
        never takes longer than OPEN_TIMEOUT; every failure is an ordinary exception, so the runner retries.
        quick: a hard cue is near, so stop waiting for this attempt early enough to make another."""
        async with asyncio.timeout(OPEN_TIMEOUT):
            await self._open(power_on, quick)

    async def _open(self, power_on: bool, quick: bool) -> None:
        from .client import LaserClient, known_device

        await self.close()
        # Connect straight to the projector macOS already knows (no scan, so music streaming to Bluetooth speakers
        # can't hide it); after two direct misses in a row, try one ordinary scan in case its id changed.
        device = await known_device(self.address) if self.direct_failures < 2 else None
        # The limit goes to the Bluetooth library, which then cancels the pending connection with macOS. Cutting it
        # off from out here would leave that connection half made.
        limit = {"timeout": QUICK_CONNECT_TIMEOUT} if quick else {}
        client = LaserClient(self.address, device=device, on_disconnect=lambda: self._lost(client), **limit)
        try:
            await client.__aenter__()
            if client.profile_name != "ff00":
                raise ConnectionError(f"{self.address} is not the laser (profile={client.profile_name})")
            if self._opened_once:
                async with asyncio.timeout(QUICK_STATUS_TIMEOUT if quick else RECONNECT_STATUS_TIMEOUT):
                    reply = await client.unlock()
            else:
                reply = await client.unlock()
            if reply.device_type != 0:
                raise ConnectionError(f"device_type={reply.device_type}: only type 0 supported")
            await client.send(power_command(power_on, cmd_new_type=False))
            if not self.sized:
                self.sized = True
                await _quietly(apply_size(client))   # a nicety: never a reason to fail the connection
            if not client.ble.is_connected:   # dropped while opening: _lost ignored it (not the current client yet)
                raise ConnectionError("Bluetooth link lost while connecting")
        except BaseException:
            self.direct_failures = self.direct_failures + 1 if device is not None else 0
            await _quietly(client.__aexit__(None, None, None))
            raise
        self.direct_failures = 0
        self._opened_once = True
        self.client = client

    def _lost(self, client) -> None:
        if client is self.client and self.on_drop is not None:
            self.on_drop()

    async def close(self) -> None:
        client, self.client = self.client, None   # forgotten first: its disconnect is not a drop
        if client is not None:
            await _quietly(client.__aexit__(None, None, None))

    async def send(self, hex_command: str) -> None:
        if self.client is None:
            raise ConnectionError("not connected")
        # A write that never completes (a stuck link) fails like any other, so the runner reconnects.
        async with asyncio.timeout(show.command_seconds(hex_command) + COMMAND_GAP_SECONDS + SEND_SLACK):
            await self.client.send(hex_command)

    async def heartbeat(self) -> None:
        if self.client is None:
            raise ConnectionError("not connected")
        await self.client.query()


# --- runner ------------------------------------------------------------------------

class LiveRunner:
    def __init__(self, plan, clock, link, *, log=print, end: float | None = None,
                 draw_mode_switch: bool = False, pre_lock_check=None, music=None, govee=None) -> None:
        self.plan = plan
        self.govee = govee                            # lightelf.govee.GoveeSwitch or None: the room's Govee lights
        self.music = music                            # lightelf.music.MusicLayer or None
        self._music_active = False
        self.music_on = True                          # operator: follow Spotify (off: the set list plays over songs)
        self.clock = clock
        self.link = link
        self.power_on_at = getattr(plan, "power_on_at", -math.inf)
        self.waiting_for_power = False
        self.draw_mode_switch = draw_mode_switch
        self.pre_lock_check = pre_lock_check          # async callable (real clock check) or None
        self.hard = show.build([c for c in plan.hard_cues()], draw_mode_switch=draw_mode_switch,
                               assume_builtin_before=True)
        for cue in self.hard:
            cue.hard = True
        self.locks = sorted(plan.lock_windows())
        if end is None:
            if not self.hard:
                raise ValueError("no hard cues: pass end=")
            end = self.hard[-1].at + max(self.hard[-1].hold, 60.0)
        self.end = end
        self.commands: asyncio.Queue = asyncio.Queue()
        self.deferred: list[str] = []                 # settings to put back once outside a lock window
        self._log = log
        self.log_lines: deque[str] = deque(maxlen=300)   # for the console
        self._replies: list[str] | None = None           # collecting the reply lines of an operator command

        self.timeline: list[Sent] = []
        self.hi = 0                      # index of the next hard cue
        self.landed: set[int] = set()    # id() of hard cues that landed
        self.link_up = False
        self.held = False
        self.panicked = False
        self.panic_delivery: str | None = None  # intent is separate from an OFF write; never proof of a dark wall
        self.soft_enabled = True
        self.soft_rest_until = -math.inf
        self.soft_due = -math.inf
        self.bias_until = -math.inf
        self.recent: list[str] = []
        self.last_kind = BUILTIN
        self.program_entered = False     # on this connection
        self.last_traffic = -math.inf
        self.last_hard_at = -math.inf
        self.next_resync = -math.inf
        self.next_heartbeat = math.inf
        self.next_lock_check = -math.inf
        self._plan_error = ("", 0)
        self._link_error = ("", 0)
        self.opens = 0                   # successful connections (after the first: the projector may have rebooted)
        self.heartbeat_missed = 0
        self.suspect = False             # the link went deaf (heartbeats unanswered) and isn't proven well yet
        if hasattr(link, "on_drop"):
            link.on_drop = self._dropped
        self._prelock: list[tuple[float, str]] = []

    # -- public ------------------------------------------------------------------

    def restore_settings(self, lines) -> None:
        """The operator's settings after a restart: applied at once, or after the lock window if it starts in one
        (where commands are refused)."""
        self.deferred.extend(lines)

    def submit(self, line) -> None:
        """Queue an operator line (thread-safe via loop.call_soon_threadsafe(runner.submit, line)). It may also be
        (line, concurrent.futures.Future): the future gets the reply lines the command logged (the phone console)."""
        self.commands.put_nowait(line)

    async def run(self) -> list[Sent]:
        now = self.clock.now()
        self.hi = next((i for i, c in enumerate(self.hard)
                        if c.at - now > c.seconds - show.LATE_TOLERANCE_SECONDS), len(self.hard))
        for start, _ in self.locks:
            self._prelock += [(start - PRELOCK_CHECK, "check"), (start - PRELOCK_HEARTBEAT, "heartbeat")]
        self._prelock = sorted(item for item in self._prelock if item[0] > now)
        self.log(f"start: {len(self.hard) - self.hi} hard cues ahead, {len(self.locks)} lock window(s), "
                 f"end {show.when(self.end)}. {HELP}")
        await self._connect()
        while self.clock.now() < self.end:
            try:
                await self._step(self.clock.now())
            except Exception as error:   # a bug in one look or one command must never end the night
                self.log(f"!!!!! night error, carrying on: {error!r} "
                         f"({traceback.extract_tb(error.__traceback__)[-1].name})")
                self.soft_due = max(self.soft_due, self.clock.now() + STEP_ERROR_PAUSE)
                await self.clock.sleep(STEP_ERROR_PAUSE)
        await self._power_off()
        return self.timeline

    async def _power_off(self) -> None:
        """The night is over: the laser must not stay lit in an empty room because Bluetooth was down just then."""
        if self.link_up and self.panicked:
            self.log("end of the night (the laser is already off: panic)")
            return
        give_up = self.clock.now() + POWER_OFF_PATIENCE
        while True:
            try:
                if self.link_up:
                    await self.link.send(power_command(False, cmd_new_type=False))
                else:
                    await self.link.open(power_on=False)      # connecting switches it off
                self.log("end of the night: laser powered off")
                return
            except Exception as error:
                self._link_failed(error)
            if self.clock.now() >= give_up:
                self.log("!!!!! end of the night: the laser may STILL BE ON. Switch it off at the wall.")
                return
            await self.clock.sleep(2.0)

    async def _step(self, now: float) -> None:
        """One pass of the night: the most urgent thing that is due, or a wait until something is."""
        if self.deferred and self._lock_at(now) is None:
            for line in self.deferred:
                self.commands.put_nowait(line)
            self.deferred.clear()
        nh = self._next_hard()
        if not self.link_up:
            await self._connect()
            return
        if self.waiting_for_power and now >= self.power_on_at and not self.panicked:
            if await self._send([power_command(True, cmd_new_type=False), *show.standalone(show.blackout(now))]):
                self.waiting_for_power = False
                self.log("scheduled opening: power ON and blackout sent")
            return
        if nh is not None and now >= nh.send_start - 1e-6:
            if self._song_owns(nh):
                self.hi += 1
                self.log(f"hard     {nh.label}: skipped, a song is playing (only the countdown beats a song)")
                return
            await self._play_hard(nh)
            return
        lock = self._lock_at(now)
        if self._prelock and now >= self._prelock[0][0]:
            await self._run_prelock(self._prelock.pop(0)[1])
            return
        if (lock is not None and now >= self.next_lock_check
                and self._clear_of_hard(now, HEARTBEAT_CLEAR + HEARTBEAT_TIMEOUT)):
            # Commands get no reply, so a hung projector looks well. Two unanswered questions: reconnect.
            await self._heartbeat()
            self.next_lock_check = self.clock.now() + (0.0 if self.heartbeat_missed else LOCK_CHECK_EVERY)
            return
        if lock is None and now >= self.next_resync:
            self._resync()
            return
        if self.music is not None and lock is None:
            if now >= self.music.next_poll:
                if self._clear_of_hard(now, MUSIC_POLL_CLEAR) or (nh is not None and self._song_owns(nh)):
                    await self._poll_music(now)
                else:  # never just before a hard cue
                    self.music.next_poll = (nh.at if nh else now) + 0.1
                return
            if self._music_active and not self.held and not self.panicked and now >= self.music.due() - 1e-6:
                await self._play_song()
                return
        if lock is None and self._soft_active() and now >= self.soft_due:
            await self._play_soft()
            return
        if lock is None and now >= self.next_heartbeat:
            if self._clear_of_hard(now, HEARTBEAT_CLEAR + HEARTBEAT_TIMEOUT):
                await self._heartbeat()
            else:  # too close to a hard cue / lock: try again just after it
                self.next_heartbeat = min(nh.at if nh else math.inf, self._next_lock_start(now)) + HEARTBEAT_CLEAR
            return
        line = await self.clock.wait_until(self._wake(now, nh, lock), self.commands)
        if line:
            await self._command(line)

    # -- scheduling helpers -----------------------------------------------------

    def _next_hard(self) -> Cue | None:
        return self.hard[self.hi] if self.hi < len(self.hard) else None

    def _lock_at(self, t: float):
        return next((w for w in self.locks if w[0] <= t < w[1]), None)

    def _next_lock_start(self, t: float) -> float:
        return next((w[0] for w in self.locks if w[0] > t), math.inf)

    def _room(self, now: float) -> float:
        nh = self._next_hard()
        return min(nh.send_start if nh else math.inf, self._next_lock_start(now)) - now

    def _fits(self, cue: Cue, now: float) -> bool:
        """The invariant, for soft and operator cues."""
        if now < self.power_on_at or self._lock_at(now) is not None:
            return False
        if not show.fits_before(cue, now, self._next_hard()):
            return False
        return now + cue.seconds + COMMAND_GAP_SECONDS + show.SOFT_MARGIN_SECONDS <= self._next_lock_start(now)

    def _ready(self, now: float) -> float:
        """When the link can start the next command: the projector needs a gap after the previous one (e.g. the
        power command a reconnect just sent)."""
        return max(now, self.last_traffic + COMMAND_GAP_SECONDS)

    def _song_owns(self, cue: Cue) -> bool:
        """A playing song outranks the set list's own hard cues; only those inside a lock window (the countdown)
        and the night's closing (thank you, end card, dark) still win."""
        return (self._music_active and self.music.playing and cue.at < self.end - CLOSING
                and not any(start <= cue.at < end for start, end in self.locks))

    def _clear_of_hard(self, now: float, seconds: float) -> bool:
        nh = self._next_hard()
        return (nh is None or nh.send_start - now > seconds) and self._next_lock_start(now) - now > seconds

    def _soft_active(self) -> bool:
        if not self.soft_enabled and self.clock.now() >= self.soft_rest_until:
            self.soft_enabled, self._plan_error = True, ("", 0)   # rested: try the plan again
        return (self.clock.now() >= self.power_on_at and not self.waiting_for_power
                and self.soft_enabled and not self.held and not self.panicked and not self._music_active)

    def _wake(self, now: float, nh: Cue | None, lock) -> float:
        times = [self.end]
        if self.waiting_for_power and now < self.power_on_at:
            times.append(self.power_on_at)
        if nh is not None:
            times.append(nh.send_start)
        if self._prelock:
            times.append(self._prelock[0][0])
        if lock is not None:
            times.append(lock[1])
        else:
            times += [self.next_resync, self.next_heartbeat]
            if self._soft_active():
                times.append(self.soft_due)
            if self.music is not None:
                times.append(self.music.next_poll)
                if self._music_active and not self.held and not self.panicked:
                    times.append(self.music.due())
        wake = min(times)
        return wake if wake > now else now + 0.05

    # -- sending ----------------------------------------------------------------

    async def _send(self, commands: list[str]) -> bool:
        try:
            for command in commands:
                await self.link.send(command)
        except Exception as error:
            self._link_failed(error)
            return False
        for command in commands:
            if command[:8] in (_MODE, _POWER):      # a built-in or a power switch leaves Program mode
                self.program_entered = command == enter_command()
        self.last_traffic = self.clock.now()
        self.next_heartbeat = self.last_traffic + HEARTBEAT_EVERY
        return True

    def _record(self, cue: Cue, source: str, late: float = 0.0) -> None:
        now = self.clock.now()
        self.timeline.append(Sent(now, cue, source, late, self._phase_name(now)))
        self.last_kind = cue.kind
        self.recent.append(cue.key)
        del self.recent[:-50]
        if self.music is not None and not source.startswith("song"):
            hold = (cue.hold or DEFAULT_HARD_HOLD) if source in ("hard", "override") else None
            self.music.interrupted(now, hold)
        if source == "hard":
            extra = f" late {late:+.2f}s"
        elif source.startswith("song"):
            extra = f" {late:+.2f}s"
        elif source == "catch-up":
            extra = f" (re-sent: it was due {late:.1f}s ago and should be on the wall now)"
        else:
            extra = f" hold {cue.hold:.0f}s"
        self.log(f"{source:8} {cue.label} [{cue.motion}]{extra}")

    async def _play_hard(self, cue: Cue) -> None:
        self.hi += 1
        if self.panicked:
            self.log(f"hard     {cue.label}: suppressed (panic is on; 'r' to resume)")
            return
        start = self._ready(self.clock.now())
        if start + cue.seconds > cue.at + show.LATE_TOLERANCE_SECONDS:
            self.log(f"hard     {cue.label}: SKIPPED, would land {start + cue.seconds - cue.at:+.2f}s late")
            return
        if await self._send(cue.commands):
            self.landed.add(id(cue))
            self.last_hard_at = cue.at
            self._record(cue, "hard", self.clock.now() - cue.at)
            self.soft_due = max(self.soft_due, cue.at + (cue.hold or DEFAULT_HARD_HOLD))
            if show.is_program(cue) and not self.program_entered:
                await self._enter_program()

    async def _enter_program(self) -> None:
        """After the first list on a connection: the projector may not be in Program mode yet, and then it shows
        nothing of a list sent alone. Skipped if it would push the next cue back."""
        nh = self._next_hard()
        lands = self._ready(self.clock.now()) + show.cue_seconds([enter_command()])
        if nh is None or lands + COMMAND_GAP_SECONDS <= nh.send_start:
            await self._send([enter_command()])

    async def _catch_up(self, resend: bool = False) -> None:
        """After a reconnect or resume: put back the most recent hard look if it was missed (resend: even if it had
        landed, since the projector may have rebooted)."""
        if self.panicked or self.waiting_for_power or self.clock.now() < self.power_on_at:
            return
        now = self.clock.now()
        while (nh := self._next_hard()) is not None and self._ready(now) + nh.seconds > nh.at + show.LATE_TOLERANCE_SECONDS:
            self.hi += 1
            self.log(f"hard     {nh.label}: missed while the link was down")
        if self.hi == 0:
            return
        cue = self.hard[self.hi - 1]
        still_relevant = self._lock_at(now) is not None or now < cue.at + (cue.hold or DEFAULT_HARD_HOLD)
        if (id(cue) in self.landed and not resend) or not still_relevant:
            return
        if show.fits_before(cue, now, self._next_hard()):
            if await self._send(show.standalone(cue)):
                self.landed.add(id(cue))
                self._record(cue, "catch-up", self.clock.now() - cue.at)
                self.soft_due = max(self.soft_due, cue.at + (cue.hold or DEFAULT_HARD_HOLD))  # its hold, as on time

    async def _play_soft(self) -> None:
        self._resync()
        now = self.clock.now()
        nh = self._next_hard()
        if (nh is not None and now >= nh.send_start) or self._lock_at(now) is not None:
            return  # the resync moved us onto a hard cue / into a lock; the loop handles it
        if self._room(now) < MAX_CUE_SECONDS + COMMAND_GAP_SECONDS + show.SOFT_MARGIN_SECONDS:
            self.soft_due = now + self._room(now)  # nothing can fit: don't make the plan waste a cue
            return
        bias = 1 if now < self.bias_until else 0
        ctx = SoftContext(self._room(now), bias, list(self.recent[-20:]), now - self.last_hard_at)
        try:
            cue = self.plan.next_soft(now, ctx)
            if cue is not None:
                cue.at = now
                show.split_slot_one(cue)
                show.encode(cue, draw_mode_switch=self.draw_mode_switch, after_builtin=self.last_kind == BUILTIN)
                cue.at = now + cue.seconds
                cue.send_start = now
        except Exception as error:
            self._plan_failed(error)
            self.soft_due = now + (IDLE_RETRY if self.soft_enabled else PLAN_REST)
            return
        self._plan_error = ("", 0)
        if cue is None:
            self.soft_due = now + IDLE_RETRY
            return
        if not self._fits(cue, now):
            self.log(f"soft     {cue.label}: yields to the next hard cue / lock ({self._room(now):.1f}s left)")
            self.soft_due = now + self._room(now)
            return
        if await self._send(cue.commands):
            self._record(cue, "soft")
            self.soft_due = self.clock.now() + (cue.hold or DEFAULT_SOFT_HOLD)

    async def _poll_music(self, now: float) -> None:
        try:
            await self.music.poll(now)
        except Exception as error:
            self.log(f"music    could not read the player: {error}")
        was, self._music_active = self._music_active, self.music.active and self.music_on
        if was and not self._music_active:
            self.soft_due = self.clock.now()     # the song is over (or paused too long): the fill comes back

    async def _play_song(self) -> None:
        now = self.clock.now()
        item = self.music.take(now)
        if item is None:
            return
        cue, commands, lands, catch_up = item
        seconds = show.cue_seconds(commands)
        if self._ready(now) + seconds > lands + show.LATE_TOLERANCE_SECONDS:
            self.log(f"song     {cue.label}: skipped, would land {self._ready(now) + seconds - lands:+.2f}s late")
            self.music.skipped()
            return
        nh = self._next_hard()
        if nh is not None and self._song_owns(nh):
            nh = None              # it will be skipped: only the lock (the countdown) bounds the song
        room = min(nh.send_start if nh else math.inf, self._next_lock_start(now)) - now
        if seconds + COMMAND_GAP_SECONDS + show.SOFT_MARGIN_SECONDS > room:
            self.log(f"song     {cue.label}: yields to the next hard cue / lock ({room:.1f}s left)")
            self.music.skipped()
            return
        if await self._send(commands):
            self.music.sent()
            self._record(cue, "song catch-up" if catch_up else "song", self.clock.now() - lands)

    async def _send_override(self, cue: Cue, hold: float) -> bool:
        now = self.clock.now()
        if self.panicked:
            self.log(f"override {cue.label}: REFUSED, panic is on ('r' to resume)")
            return False
        cue.at = now
        show.encode(cue, draw_mode_switch=self.draw_mode_switch, after_builtin=self.last_kind == BUILTIN)
        if not self._fits(cue, now):
            self.log(f"override {cue.label}: REFUSED, a hard cue starts in {self._room(now):.1f}s")
            return False
        if await self._send(cue.commands):
            self._record(cue, "override")
            self.soft_due = self.clock.now() + hold
            return True
        return False

    # -- link -----------------------------------------------------------------------

    async def _connect(self) -> None:
        attempt = 0
        while self.clock.now() < self.end:
            try:
                standby = self.clock.now() < self.power_on_at
                # Near a hard cue, two short attempts then a full one, in case the projector is slow to answer.
                quick = attempt % 3 != 2 and not self._clear_of_hard(self.clock.now(), 30.0)
                await self.link.open(power_on=not self.panicked and not standby, quick=quick)
            except Exception as error:
                self._link_failed(error)
                delay = min(2.0 ** attempt, LINK_RETRY_MAX)
                if not self._clear_of_hard(self.clock.now(), 30.0):
                    delay = 0.5  # a hard cue is near: retry fast
                attempt += 1
                line = await self.clock.wait_until(self.clock.now() + delay, self.commands)
                if line:
                    await self._command(line)
                continue
            self.link_up = True
            self._link_error = ("", 0)
            self.heartbeat_missed = 0
            self.last_traffic = self.clock.now()
            self.next_heartbeat = self.last_traffic + HEARTBEAT_EVERY
            self.opens += 1
            self.waiting_for_power = standby
            if self.panicked:
                self.panic_delivery = "sent"  # open(power_on=False) completed the OFF write
                self.log("link up (unlocked, kept OFF: panic is on, 'r' to resume)")
                return
            if standby:
                self.log("link up (unlocked, kept OFF until the scheduled opening)")
                return
            self.program_entered = False
            self.log("link up (unlocked, power on)")
            if self.opens == 1:
                await self._catch_up()
                return
            await self._restore()
            if self.suspect:     # it went deaf before: ask again soon, and put the look back once it answers
                self.next_heartbeat = self.clock.now() + HEARTBEAT_RETRY
            return

    async def _restore(self) -> None:
        """The projector may have rebooted into its own mode, or lost what was sent while the link was deaf: put the
        night's look back (the current hard look, or the song's, or a fresh fill look)."""
        self.last_kind = BUILTIN
        self.soft_due = min(self.soft_due, self.clock.now())
        if self.music is not None:
            self.music.dirty = True
            self.music.catch_up = self.music.i > 0
        await self._catch_up(resend=True)

    def _dropped(self) -> None:
        """macOS says the link is gone (called on the event loop): reconnect now, not at the next send."""
        if self.link_up:
            self._link_failed(ConnectionError("Bluetooth link lost"))
            self.commands.put_nowait("")   # wake the loop

    def _link_failed(self, error: Exception) -> None:
        self.link_up = False
        if self.panicked:
            self.panic_delivery = "failed"  # it may have rebooted lit; reconnect must send OFF again
        text = repr(error)
        same = self._link_error[1] + 1 if self._link_error[0] == text else 1
        self._link_error = (text, same)
        if same % LINK_LOUD_EVERY == 0:
            self.log(f"!!!!! LINK DOWN {same}x in a row: {text}. Still retrying - check the projector is on "
                     f"and nothing else (phone app) is connected to it.")
        else:
            self.log(f"link problem: {text}; reconnecting")

    async def _heartbeat(self) -> None:
        try:
            await asyncio.wait_for(self.link.heartbeat(), timeout=HEARTBEAT_TIMEOUT)
        except Exception as error:
            if isinstance(error, ConnectionError) or "not connected" in str(error).lower():
                self._link_failed(error)    # the link itself is gone: reconnect now
                return
            self.heartbeat_missed += 1
            if self.heartbeat_missed < 2:   # one lost reply is not a lost link: ask again soon
                self.log(f"link heartbeat: no reply ({error!r}); asking again in {HEARTBEAT_RETRY:.0f}s")
                self.next_heartbeat = self.clock.now() + HEARTBEAT_RETRY
                return
            self.suspect = True
            self._link_failed(error if str(error) else TimeoutError("heartbeat timed out"))
            return
        self.heartbeat_missed = 0
        self.last_traffic = self.clock.now()
        self.next_heartbeat = self.last_traffic + HEARTBEAT_EVERY
        if self.suspect:         # answering again after going deaf: what was sent meanwhile was lost
            self.suspect = False
            self.log("link answering again: putting the look back")
            await self._restore()

    # -- clock ------------------------------------------------------------------

    def _resync(self) -> None:
        jump = self.clock.resync()
        self.next_resync = self.clock.now() + RESYNC_EVERY
        if abs(jump) > JUMP_WARN:
            self.log(f"WARNING: clock jumped {jump:+.2f}s (the Mac slept or its clock was stepped); "
                     f"timings re-aligned to the wall clock")

    async def _run_prelock(self, kind: str) -> None:
        if kind == "check":
            if self.pre_lock_check is not None:
                try:
                    await self.pre_lock_check()
                except Exception as error:
                    self.log(f"pre-lock clock check failed: {error!r}")
            self._resync()
            self.log("pre-lock: clock resynced; no more resyncs until the lock window ends")
        elif self._clear_of_hard(self.clock.now(), HEARTBEAT_CLEAR + HEARTBEAT_TIMEOUT):
            await self._heartbeat()
            if self.link_up:
                self.log("pre-lock: link heartbeat OK")

    # -- plan errors --------------------------------------------------------------

    def _plan_failed(self, error: Exception) -> None:
        text = repr(error)
        same = self._plan_error[1] + 1 if self._plan_error[0] == text else 1
        self._plan_error = (text, same)
        self.log(f"plan error ({same}x): {text}; holding the current look")
        if same >= PLAN_ERROR_LIMIT:
            self.soft_enabled = False
            self.soft_rest_until = self.clock.now() + PLAN_REST
            self.log(f"!!!!! PLAN FAILED {same}x in a row: soft fill rests {PLAN_REST / 60:.0f} min, then tries "
                     f"again ('n' now). Hard cues (countdown, anchors) still run.")

    # -- operator -----------------------------------------------------------------

    async def _command(self, item) -> None:
        line, reply = (item, None) if isinstance(item, str) else item
        self._replies = []
        try:
            await self._run_command(line)
        except Exception as error:
            self.log(f"  failed: {error!r}")
        finally:
            replies, self._replies = self._replies, None
            if reply is not None and not reply.done():
                reply.set_result(replies)

    async def _run_command(self, line: str) -> None:
        line = line.strip()
        if not line:
            return
        key, _, arg = line.partition(" ")
        key = key.lower()
        now = self.clock.now()
        self.log(f"OPERATOR {line!r}")
        if self._lock_at(now) is not None and key not in ("!", "r"):
            self.log("  refused: lock window (only ! panic and r resume work now)")
            return
        if key == "!":
            self.panicked = True
            self.panic_delivery = "pending"
            if await self._send([power_command(False, cmd_new_type=False)]) and self.link_up:
                self.panic_delivery = "sent"
                self.log("  PANIC: laser powered off; hard cues suppressed until 'r'")
            else:
                self.panic_delivery = "failed"
                self.log("!!!!! PANIC NOT DELIVERED: the link is down. The laser may still be on: switch it off at "
                         "the wall. It is sent OFF as soon as the link is back.")
        elif key == "r":
            if self.panicked:
                self.panicked = False
                self.panic_delivery = None
                if now >= self.power_on_at and not self.waiting_for_power and await self._send(
                    [power_command(True, cmd_new_type=False)]
                ):
                    self.log("  power back on")
                await self._catch_up()
            self.held = False
            self.soft_due = now
            self.soft_rest_until = min(self.soft_rest_until, now)
            if self.music is not None and self.music.i > 0:
                self.music.catch_up = True
        elif key == "n":
            self.held = False
            self.soft_due = now
            self.soft_rest_until = min(self.soft_rest_until, now)
        elif key == "h":
            self.held = not self.held
            self.log(f"  hold {'ON: this look stays (hard cues still fire)' if self.held else 'off'}")
        elif key == "p":
            if await self._send_override(show.blackout(now, "pause (speeches)"), math.inf):
                self.held = True
                self.log("  paused: dark until 'r' (hard cues still fire)")
        elif key == "b":
            try:
                self.plan.inject("go_big", now)
            except Exception as error:
                self._plan_failed(error)
                return
            self.held = False
            self.bias_until = now + GO_BIG_SECONDS
            self.soft_due = now
        elif key == "m" and arg:
            try:
                cue = self.plan.message_cue(arg)
                await self._send_override(cue, cue.hold or DEFAULT_MESSAGE_HOLD)
            except Exception as error:
                self.log(f"  message refused: {error}")
        elif key in PLAN_KEYS:
            self._plan_control(key, arg.strip(), now)
        elif key == "music" and arg in ("on", "off") and self.music is not None:
            self.music_on = arg == "on"
            if self.music_on and self.music.active:
                self._music_active = True
                self.music.rejoin(now)
            elif not self.music_on and self._music_active:
                self._music_active = False
                self.soft_due = now
            self.log(f"  following Spotify {'ON' if self.music_on else 'OFF: the set list plays over songs'}")
        elif key == "govee" and self.govee is not None:
            if arg.strip().lower() != "status" and self._next_lock_start(now) - now < GOVEE_CLEAR:
                self.log("  refused: the countdown is too close (the lights would share its Bluetooth)")
                return
            self.govee.command(arg)
        elif key == "lat" and self.music is not None:
            try:
                self.music.set_latency(float(arg))
            except ValueError:
                self.log("  lat needs seconds, e.g. lat 0.46")
                return
            self.log(f"  audio latency {self.music.latency:.2f}s")
        else:
            self.log(f"  unknown. {HELP}")

    def _plan_control(self, key: str, arg: str, now: float) -> None:
        """e / f / s / sig: set-list controls the plan offers (shows/night.py); a plan without them refuses."""
        method = getattr(self.plan, PLAN_KEYS[key], None)
        if method is None:
            self.log("  refused: this plan has no such control")
            return
        try:
            if key == "e":
                method(None if arg in ("", "auto") else int(arg))
            elif key == "f":
                method(None if arg in ("", "auto") else arg)
            elif key == "sig":
                method(arg != "off")
            else:
                method(arg.rstrip("!"), now, force=arg.endswith("!"))
        except (ValueError, KeyError) as error:
            self.log(f"  refused: {error}")
            return
        if key != "sig":            # felt at once: the next look follows the new setting
            self.held = False
            self.soft_due = now
        if self._music_active and key != "sig":
            self.log("  ok, once the song show ends: it has the wall (switch off Follow Spotify to play it now)")
        else:
            self.log("  ok")

    # -- console --------------------------------------------------------------------

    def status(self) -> dict:
        """Everything the phone console shows, as plain data. Call it on the event loop's thread."""
        now = self.clock.now()
        last = self.timeline[-1] if self.timeline else None
        nh = self._next_hard()
        lock = self._lock_at(now)
        controls = getattr(self.plan, "controls", None)
        out = {
            "t": now, "wall": self.clock.midnight_epoch + now, "midnight": self.clock.midnight_epoch,
            "phase": self._phase_name(now), "link_up": self.link_up, "held": self.held, "panicked": self.panicked,
            "panic_delivery": (self.panic_delivery or "unknown") if self.panicked else None,
            "soft_enabled": self.soft_enabled, "end": self.end,
            "lock": {"until": lock[1]} if lock else None, "next_lock": (lambda nl: nl if math.isfinite(nl) else None)(self._next_lock_start(now)),
            "next_hard": {"label": nh.label, "at": nh.at} if nh else None,
            "go_big_until": self.bias_until if self.bias_until > now else None,
            "now": None if last is None else {
                "n": len(self.timeline), "label": last.cue.label, "source": last.source, "at": last.t,
                "kind": last.cue.kind, "key": last.cue.key, "energy": last.cue.energy, "motion": last.cue.motion},
            "recent": [{"at": s.t, "label": s.cue.label, "source": s.source} for s in self.timeline[-8:]][::-1],
            "controls": controls() if controls else None,
            "music": self._music_status(now),
            "govee": self.govee.status() if self.govee is not None else None,
        }
        return out

    def _music_status(self, now: float) -> dict | None:
        m = self.music
        if m is None:
            return None
        song, state = m.song, m.last
        out = {"on": self.music_on, "active": self._music_active, "playing": m.playing, "latency": m.latency,
               "track": None, "show": None}
        if state is not None and state.has_track and m.track_id:
            out["track"] = {"title": state.title, "artist": state.artist, "duration": state.duration}
        if song is not None:
            pos = now - m.anchor
            lates = [s.late for s in self.timeline[-40:] if s.source == "song"][-16:]
            upcoming = [c for c in song.cues[m.i:] if c.at > pos][:3]
            out["show"] = {
                "title": song.title, "position": pos, "where": song.where(pos) if song.where else None,
                "cues": len(song.cues), "done": m.i,
                "next": [{"label": c.label, "in": c.at - pos} for c in upcoming],
                "sync": {"median": statistics.median(lates), "worst": max(lates, key=abs), "n": len(lates)}
                        if lates else None}
        return out

    # -- logging ----------------------------------------------------------------

    def _phase_name(self, t: float) -> str:
        try:
            phase = self.plan.phase_at(t)
        except Exception:
            return "?"
        return getattr(phase, "name", "" if phase is None else str(phase))

    def log(self, message: str) -> None:
        t = self.clock.now()
        wall = dt.datetime.fromtimestamp(self.clock.midnight_epoch + t).strftime("%H:%M:%S")
        line = f"{wall} {show.when(t):>13}  {message}"
        self.log_lines.append(line)
        if self._replies is not None and not message.startswith("OPERATOR"):
            self._replies.append(message.strip())
        self._log(line)
