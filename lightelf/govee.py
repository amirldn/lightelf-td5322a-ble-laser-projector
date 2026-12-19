"""Govee lights over Bluetooth: switch the room's lights off before the countdown and back on after it.

Govee lights speak 20-byte packets on service ...1910: byte 0 is 0xAA to ask, 0x33 to set, and the last byte is the
XOR of the other 19. Only power (0x01) is ever set here: a light keeps its mode, colour and brightness across a power
cycle, so "on" brings back whatever the Govee app (your party shortcut) had it doing. Before switching off, each
light's power, brightness and mode are recorded (logs/govee-state.json), so "on" wakes only the lights that were lit
and the log can show whether each came back as it was.

The music sync box (H1162) holds its lights over Bluetooth while it is on: they obey only it, and the Mac can't
reach them. So "off" switches the box first and then the rest (its lights are free by then); "on" wakes the lights
first and the box last (it takes 2-3 minutes to pick its lights back up).

The night never talks to the lights itself: GoveeSwitch runs `python -m tools.govee off|on` as a child process, so
a light that hangs can't hold up the laser, and the countdown's lock window stays clear of it (see schedule()).
"""
from __future__ import annotations

import asyncio
import json
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = ROOT / "logs" / "govee-state.json"
DEVICES_FILE = ROOT / "logs" / "govee-devices.json"   # Bluetooth name -> CoreBluetooth id, so the night needn't scan

SERVICE = "00010203-0405-0607-0809-0a0b0c0d1910"
WRITE = "00010203-0405-0607-0809-0a0b0c0d2b11"
NOTIFY = "00010203-0405-0607-0809-0a0b0c0d2b10"
POWER, BRIGHTNESS, MODE = 0x01, 0x04, 0x05

PARALLEL = 4                 # lights connected at once
CONNECT_TIMEOUT = 15.0
REPLY_TIMEOUT = 1.5
BOX_ATTEMPTS = 3
BOX_RELEASE_SECONDS = 4.0    # after the box goes off, before its lights are reachable
MERGE_WITHIN_SECONDS = 6 * 3600   # an unanswered "off" older than this is forgotten, not merged
SCAN_SECONDS = 12.0
OFF_BEFORE_LOCK = 240.0      # the night switches Govee off this long before the countdown's lock window...
ON_AFTER_LOCK = 30.0         # ...and back on this long after it ends
LIGHT_TIMEOUT = 25.0         # one attempt at one light, connect to done (bleak's discovery has no limit of its own)
RUN_TIMEOUT = 150.0          # a whole off / on run; then it is stopped, so it is always over before the countdown
ON_RETRY_AFTER = 60.0        # the countdown's "on" missed lights: try once more this much later


def packet(*data: int) -> bytes:
    """A 20-byte Govee packet: the data, zero-padded, then the XOR of the 19 bytes."""
    if len(data) > 19:
        raise ValueError("a Govee packet holds at most 19 data bytes")
    body = bytes(data) + bytes(19 - len(data))
    check = 0
    for b in body:
        check ^= b
    return body + bytes([check])


@dataclass
class Reading:
    power: int | None = None        # 1 on, 0 off
    brightness: int | None = None   # 0-100 (the music box doesn't say)
    mode: str | None = None         # the mode reply's bytes, hex (e.g. "04690800": scene 0x0869)


class Light:
    """One connected Govee light (async context manager)."""

    def __init__(self, device, name: str) -> None:
        from bleak import BleakClient
        self.name = name
        # Only Govee's own service: the H600D bulbs also carry one that macOS refuses to let apps inspect.
        self.client = BleakClient(device, timeout=CONNECT_TIMEOUT, services=[SERVICE])
        self._replies: dict[int, bytes] = {}
        self._got = asyncio.Event()

    async def __aenter__(self) -> "Light":
        await self.client.connect()
        await self.client.start_notify(NOTIFY, self._on_notify)
        return self

    async def __aexit__(self, *exc) -> None:
        try:   # Govee lights can take minutes to confirm a disconnect: don't wait for it
            await asyncio.wait_for(self.client.disconnect(), 3)
        except Exception:
            pass

    def _on_notify(self, _sender, data: bytearray) -> None:
        if len(data) >= 2 and data[0] == 0xAA:
            self._replies[data[1]] = bytes(data)
            self._got.set()

    async def ask(self, code: int) -> bytes | None:
        self._replies.pop(code, None)
        deadline = asyncio.get_running_loop().time() + REPLY_TIMEOUT
        await self.client.write_gatt_char(WRITE, packet(0xAA, code), response=False)
        while code not in self._replies:
            left = deadline - asyncio.get_running_loop().time()
            if left <= 0:
                return None
            self._got.clear()
            try:
                await asyncio.wait_for(self._got.wait(), left)
            except asyncio.TimeoutError:
                return None
        return self._replies[code]

    async def read(self) -> Reading:
        power, bright, mode = await self.ask(POWER), await self.ask(BRIGHTNESS), await self.ask(MODE)
        return Reading(power=power[2] if power else None, brightness=bright[2] if bright else None,
                       mode=mode[2:8].hex() if mode else None)

    async def set_power(self, on: bool) -> bool:
        """Switch on/off and read it back: True once the light says it's in that state."""
        await self.client.write_gatt_char(WRITE, packet(0x33, POWER, 1 if on else 0), response=False)
        await asyncio.sleep(0.3)
        reply = await self.ask(POWER)
        return reply is not None and reply[2] == (1 if on else 0)


# --- finding the lights -------------------------------------------------------------------------------------

def load_devices() -> dict[str, str]:
    try:
        return json.loads(DEVICES_FILE.read_text())
    except (OSError, ValueError):
        return {}


def save_devices(found: dict[str, str]) -> None:
    DEVICES_FILE.parent.mkdir(exist_ok=True)
    DEVICES_FILE.write_text(json.dumps({**load_devices(), **found}, indent=1, sort_keys=True))


async def scan(names: list[str], seconds: float = SCAN_SECONDS) -> dict[str, object]:
    """Listen for these lights by Bluetooth name (stops early once all are heard); returns name -> BLEDevice."""
    from bleak import BleakScanner
    want, found = set(names), {}
    done = asyncio.Event()

    def seen(device, adv) -> None:
        name = device.name or adv.local_name
        if name in want and name not in found:
            found[name] = device
            if len(found) == len(want):
                done.set()

    async with BleakScanner(detection_callback=seen):
        try:
            await asyncio.wait_for(done.wait(), seconds)
        except asyncio.TimeoutError:
            pass
    if found:
        save_devices({name: device.address for name, device in found.items()})
    return found


async def locate(names: list[str]) -> dict[str, object]:
    """The lights as macOS already knows them (no scan: scans hear little while music streams to Bluetooth
    speakers), scanning only for any it has never met."""
    from lightelf.client import known_device
    ids, found = load_devices(), {}
    for name in names:
        if name in ids:
            device = await known_device(ids[name])
            if device is not None:
                found[name] = device
    missing = [n for n in names if n not in found]
    if missing:
        found.update(await scan(missing))
    return found


# --- switching -----------------------------------------------------------------------------------------------

async def _each(names: list[str], devices: dict, work, log: Callable[[str], None], labels: dict[str, str],
                attempts: int = 2) -> dict:
    """Run work(light) on each named light, PARALLEL at a time, retrying; returns name -> result or error."""
    gate = asyncio.Semaphore(PARALLEL)
    results: dict[str, object] = {}

    async def one(name: str) -> None:
        label = labels.get(name, name)
        if name not in devices:
            results[name] = "not found"
            log(f"{label}: not found (out of range, or held by the music box)")
            return
        async with gate:
            async def attempt_once():
                async with Light(devices[name], name) as light:
                    return await work(light, label)

            for attempt in range(1, attempts + 1):
                try:
                    results[name] = await asyncio.wait_for(attempt_once(), LIGHT_TIMEOUT)
                    return
                except Exception as error:
                    results[name] = f"failed: {type(error).__name__}"
                    if attempt == attempts:
                        log(f"{label}: failed ({type(error).__name__}: {str(error)[:60]})")
    await asyncio.gather(*(one(n) for n in names))
    return results


async def switch_off(lights: dict[str, str], box: str | None, log: Callable[[str], None],
                     box_lights: tuple[str, ...] = ()) -> dict:
    """Record each light's state, then switch it off: the box first, then the rest. Returns the snapshot.
    box_lights: the lights the box drives. Switching the box off switches them off too, so each is recorded as the
    box was (on), or "on" would leave them dark."""
    snapshot: dict[str, dict] = {}
    box_was_on = False

    async def off(light: Light, label: str):
        nonlocal box_was_on
        before = await light.read()
        # the first reading is the truth: a retry after a dropped link reads the light this run already switched off
        snapshot.setdefault(light.name, asdict(before))
        if light.name == box:
            box_was_on = snapshot[box].get("power") == 1
        if snapshot[light.name].get("power") == 1 and before.power == 0 and light.name not in box_lights:
            log(f"{label}: off")
            return "off"
        if before.power == 0 and light.name in box_lights and box_was_on:
            snapshot[light.name]["power"] = 1
            log(f"{label}: off (went off with the music box)")
            return "already off"
        if before.power == 0:
            log(f"{label}: already off")
            return "already off"
        ok = await light.set_power(False)
        log(f"{label}: {'off' if ok else 'off sent (no confirmation)'}")
        return "off" if ok else "unconfirmed"

    names = list(lights)
    first = [box] if box in lights else []
    rest = [n for n in names if n not in first]
    devices = await locate(names)
    results = {}
    if first:   # on its own: the box is slow to accept a connection while others are connecting
        results.update(await _each(first, devices, off, log, lights, attempts=BOX_ATTEMPTS))
        await asyncio.sleep(BOX_RELEASE_SECONDS)
        devices.update(await locate([n for n in rest if n not in devices]))
    results.update(await _each(rest, devices, off, log, lights))
    previous = _load_state()
    if previous and not previous.get("resumed") and time.time() - previous.get("at", 0) < MERGE_WITHIN_SECONDS:
        # Switched off twice the same night without an "on" between: a light the first run switched off now reads
        # as off. Keep the first run's record for it, or "on" would leave it dark. An older record is forgotten:
        # by now those lights were off by choice (a test's "off" left unanswered must not wake them on NYE).
        for name, was in previous["lights"].items():
            if (snapshot.get(name) or {}).get("power") != 1:
                snapshot[name] = was
    _save_state({"at": time.time(), "resumed": False, "lights": snapshot})
    _summary("off", results, lights, log)
    return snapshot


async def switch_on(lights: dict[str, str], box: str | None, log: Callable[[str], None]) -> dict:
    """Switch back on what was lit before the last switch_off (everything if there's no record): the lights first,
    the music box last. Returns name -> result."""
    state = _load_state()
    if state and time.time() - state.get("at", 0) >= MERGE_WITHIN_SECONDS:
        state = None             # a record that old is not tonight's: everything goes on
    snapshot = state["lights"] if state else None
    names = [n for n in lights if snapshot is None or (snapshot.get(n) or {}).get("power") == 1]
    skipped = [lights[n] for n in lights if n not in names]
    if skipped:
        log(f"left off (they were off before): {', '.join(skipped)}")

    async def on(light: Light, label: str):
        ok = await light.set_power(True)
        after = await light.read() if ok else Reading()
        was = (snapshot or {}).get(light.name) or {}
        note = "" if not was or after.mode == was.get("mode") else f" (mode now {after.mode}, was {was.get('mode')})"
        log(f"{label}: {'on' if ok else 'on sent (no confirmation)'}{note}")
        return "on" if ok else "unconfirmed"

    last = [box] if box in names else []
    rest = [n for n in names if n not in last]
    devices = await locate(names)
    results = await _each(rest, devices, on, log, lights)
    if last:
        results.update(await _each(last, devices, on, log, lights, attempts=BOX_ATTEMPTS))
        log("the music box takes 2-3 minutes to pick its lights back up")
    _summary("on", results, {n: lights[n] for n in names}, log)
    if state:
        _save_state({**state, "resumed": True})
    return results


async def status(lights: dict[str, str], box: str | None, log: Callable[[str], None]) -> dict:
    """Read every light (changes nothing)."""
    async def read(light: Light, label: str):
        r = await light.read()
        state = {1: "on", 0: "off"}.get(r.power, "?")
        log(f"{label}: {state}, brightness {r.brightness if r.brightness is not None else '-'}, mode {r.mode}")
        return asdict(r)
    names = list(lights)
    devices = await locate(names)
    first = [n for n in names if n == box]
    results = await _each(first, devices, read, log, lights, attempts=BOX_ATTEMPTS) if first else {}
    results.update(await _each([n for n in names if n not in first], devices, read, log, lights))
    return results


def _load_state() -> dict | None:
    try:
        state = json.loads(STATE_FILE.read_text())
        return state if isinstance(state.get("lights"), dict) else None
    except (OSError, ValueError, AttributeError):
        return None


def _unanswered_off() -> bool:
    state = _load_state()
    return bool(state) and not state.get("resumed") and time.time() - state.get("at", 0) < MERGE_WITHIN_SECONDS


def _save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=1))


def _summary(action: str, results: dict, lights: dict[str, str], log) -> None:
    good = {"off", "on", "already off"}
    bad = [lights.get(n, n) for n, r in results.items() if r not in good]
    log(f"done: {action} {len(results) - len(bad)} of {len(results)}"
        + (f"; not reached: {', '.join(bad)}" if bad else ""))


# --- the night's side -----------------------------------------------------------------------------------------

def _stop(proc) -> None:
    """Kill a child run if it is still going (it may have just ended on its own)."""
    if proc is not None and proc.returncode is None:
        try:
            proc.kill()
        except ProcessLookupError:
            pass


class GoveeSwitch:
    """The night's handle on the room lights: `govee off|on|status` from the terminal or the phone console runs
    tools.govee as a child process and streams its lines into the night's log; schedule() switches them off
    before the countdown and back on after it."""

    def __init__(self, log: Callable[[str], None], *, count: int = 0, dry: bool = False,
                 python: str = sys.executable) -> None:
        self._log = log
        self.count = count
        self.dry = dry              # a simulation: say what would happen, touch no lights
        self.python = python
        self.state = "idle"         # idle | switching off | off | switching on | on | reading | failed
        self.detail = ""            # the latest line from tools.govee
        self.off_at: float | None = None
        self.on_at: float | None = None
        self.run_timeout = RUN_TIMEOUT
        self._task: asyncio.Task | None = None

    @property
    def busy(self) -> bool:
        return self._task is not None and not self._task.done()

    def command(self, arg: str) -> None:
        """The runner's `govee` key: off | on | status."""
        action = arg.strip().lower()
        if action not in ("off", "on", "status"):
            self._log("  govee off | govee on | govee status")
            return
        if self.busy:
            self._log(f"  refused: Govee is still {self.state} (about 30 s)")
            return
        self._log(f"  ok: Govee lights {action}" + ("" if action == "status" else " (about 30 s)"))
        self._task = asyncio.get_running_loop().create_task(self._run(action))

    async def _run(self, action: str) -> None:
        self.state = {"off": "switching off", "on": "switching on", "status": "reading"}[action]
        if self.dry:
            await asyncio.sleep(2)
            self.detail = f"simulated: {self.count} lights {action} (no light was touched)"
            self._log(f"govee    {self.detail}")
            self.state = {"off": "off", "on": "on", "status": "idle"}[action]
            return
        proc = None

        async def follow():
            async for raw in proc.stdout:
                line = raw.decode(errors="replace").rstrip()
                if line:
                    self.detail = line
                    self._log(f"govee    {line}")
            return await proc.wait()

        try:
            proc = await asyncio.create_subprocess_exec(
                self.python, "-u", "-m", "tools.govee", action, cwd=str(ROOT),
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
            code = await asyncio.wait_for(follow(), self.run_timeout)
        except TimeoutError:
            _stop(proc)
            await proc.wait()       # reap it: nothing of it outlives the run
            code, self.detail = -1, f"stopped: still going after {self.run_timeout:.0f}s (a light stopped answering)"
            self._log(f"govee    {self.detail}")
        except asyncio.CancelledError:      # the night is stopping (or crashed): the child mustn't carry on alone
            _stop(proc)
            raise
        except Exception as error:
            code, self.detail = -1, f"{type(error).__name__}: {error}"
            self._log(f"govee    failed to start: {self.detail}")
        if code != 0:
            self.state = "failed"
        else:
            self.state = {"off": "off", "on": "on", "status": "idle"}[action]

    def around(self, lock: tuple[float, float]) -> None:
        """Plan the countdown: off OFF_BEFORE_LOCK before its lock window, on ON_AFTER_LOCK after it."""
        self.off_at, self.on_at = lock[0] - OFF_BEFORE_LOCK, lock[1] + ON_AFTER_LOCK

    async def schedule(self, clock) -> None:
        """Run the plan from around(). Polls the show clock with real sleeps (a simulated clock's own sleep() would
        move its time on)."""
        if not self.dry and self.on_at <= clock.now() < self.on_at + 3600 and _unanswered_off():
            # started again (a crash, Apply changes) after the countdown's "on" time while the lights were off
            self._log("govee    countdown: the lights were still off after a restart, switching them on")
            self.command("on")
        for at, action in ((self.off_at, "off"), (self.on_at, "on")):
            if clock.now() >= at:
                continue
            while clock.now() < at:
                await asyncio.sleep(0.5)
            self._log(f"govee    countdown: switching the room's Govee lights {action}")
            while self.busy:          # a manual run still going: let it finish
                await asyncio.sleep(0.5)
            self.command(action)
            if action == "on" and self._task is not None:
                await self._task
                if self.state == "failed" or "not reached" in self.detail:
                    self._log(f"govee    some lights didn't come on: trying once more in {ON_RETRY_AFTER:.0f}s")
                    await asyncio.sleep(ON_RETRY_AFTER)
                    while self.busy:
                        await asyncio.sleep(0.5)
                    self.command("on")

    def status(self) -> dict:
        return {"state": self.state, "detail": self.detail, "busy": self.busy, "count": self.count,
                "dry": self.dry, "off_at": self.off_at, "on_at": self.on_at}
