"""Minimal direct-BLE client for LightElf type-0 projectors (macOS/bleak).

Mirrors the write behaviour of aderusha/lightelf_laser's bluetooth_client.py:
20-byte unacknowledged writes paced 30 ms apart, notifications on both the
notify and write characteristics, and the E0 query/challenge before commands.
"""

from __future__ import annotations

import asyncio
import sys
import random
import time

from bleak import BleakClient

from .protocol import (
    UUID_PROFILES,
    QueryReply,
    chunk_hex,
    parse_query_reply,
    query_command,
    reply_complete,
)

# Writes are always 20 bytes. The official Light Elf app (v2.0.4, utils/bluCtrl.js
# + App.vue getDeviceFeatures) uses 20-byte writes for every non-"cmdNewType"
# projector (ours: type 0 v4) and only uses 180-byte writes on newer firmware.
# Our one 182-byte test corrupted frames (stray white lines, galvo noise).
WRITE_CHUNK_SIZE = 20
# Gap after each 20-byte write. The app uses 10 ms (Android) / 2 ms (iOS) for
# this firmware; lightelf_laser uses 30 ms. Keep 30 ms until tools.ceiling_test
# shows a shorter gap draws cleanly on this projector.
DEFAULT_WRITE_DELAY = 0.030
MIN_WRITE_DELAY = 0.005  # below this macOS (no write flow control) may silently drop data
# Quiet time required between commands. Streaming frames back to back (even at
# 30 ms/write) desynced the projector's parser on 2026-12-17: every later frame,
# labels included, drew as colour flashes with galvo noise. Spaced single frames
# have always drawn cleanly. The official app also sends one command at a time.
COMMAND_GAP_SECONDS = 0.3
SETTLE_AFTER_CONNECT_SECONDS = 0.5  # the first query right after connect often goes unanswered


class LaserError(RuntimeError):
    pass


async def known_device(address: str):
    """The projector as macOS already knows it, WITHOUT scanning (None if it can't).

    Connecting by address normally starts with a scan, and while the Mac streams music to Bluetooth speakers its
    scans hear almost nothing: the projector can stay invisible for as long as the music plays. CoreBluetooth can
    hand back a peripheral it has met before by its id (retrievePeripheralsWithIdentifiers), and connecting to that
    needs no discovery scan: the system connects the moment it hears the projector."""
    if sys.platform != "darwin":
        return None
    try:
        from Foundation import NSUUID
        from bleak.backends.corebluetooth.CentralManagerDelegate import CentralManagerDelegate
        from bleak.backends.device import BLEDevice

        manager = CentralManagerDelegate()
        await manager.wait_until_ready()
        found = manager.central_manager.retrievePeripheralsWithIdentifiers_(
            [NSUUID.alloc().initWithUUIDString_(address)])
    except Exception:
        return None
    if not found:
        return None
    peripheral = found[0]
    return BLEDevice(address, peripheral.name(), (peripheral, manager))


class LaserClient:
    def __init__(self, address: str, timeout: float = 20.0, write_delay: float = DEFAULT_WRITE_DELAY,
                 device=None, on_disconnect=None) -> None:
        """device: a BLEDevice to connect to directly (see known_device); otherwise bleak scans for address.
        on_disconnect(): called when macOS reports the link lost (writes without response never fail by themselves)."""
        self.address = address
        self.ble = BleakClient(device or address, timeout=timeout,
                               disconnected_callback=(lambda _ble: on_disconnect()) if on_disconnect else None)
        self.write_delay = write_delay
        self._last_send_end = 0.0
        self.profile: dict[str, str] | None = None
        self.profile_name: str | None = None
        self._chunks: list[bytes] = []
        self._done = asyncio.Event()

    async def __aenter__(self) -> "LaserClient":
        await self.ble.connect()
        available = {s.uuid.lower() for s in self.ble.services}
        for name, profile in UUID_PROFILES.items():
            if profile["service"].lower() in available:
                self.profile_name, self.profile = name, profile
                break
        if self.profile is None:
            return self  # caller decides; no writes possible
        for uuid in {self.profile["notify"], self.profile["write"]}:
            try:
                await self.ble.start_notify(uuid, self._on_notify)
            except Exception:
                if uuid == self.profile["notify"]:
                    raise
        await asyncio.sleep(SETTLE_AFTER_CONNECT_SECONDS)
        return self

    async def __aexit__(self, *exc) -> None:
        await self.ble.disconnect()

    def _on_notify(self, _sender, data: bytearray) -> None:
        self._chunks.append(bytes(data))
        if reply_complete(b"".join(self._chunks).hex()):
            self._done.set()

    async def send(self, hex_command: str) -> None:
        """Send a command as paced 20-byte unacked writes (as the official app does).

        Pacing is mandatory: macOS gives unacked writes no flow control (it
        accepts them instantly and drops/queues the excess). Commands are also
        spaced by COMMAND_GAP_SECONDS so the projector never receives frames
        back to back.
        """
        if self.profile is None:
            raise LaserError("device has no LightElf service")
        wait = self._last_send_end + COMMAND_GAP_SECONDS - time.monotonic()
        if wait > 0:
            await asyncio.sleep(wait)
        delay = max(self.write_delay, MIN_WRITE_DELAY)
        for chunk in chunk_hex(hex_command, WRITE_CHUNK_SIZE):
            await self.ble.write_gatt_char(self.profile["write"], chunk, response=False)
            await asyncio.sleep(delay)
        self._last_send_end = time.monotonic()

    async def query(self, attempts: int = 3) -> tuple[QueryReply, str]:
        random_bytes = [random.randrange(256) for _ in range(4)]
        for attempt in range(1, attempts + 1):
            self._chunks.clear()
            self._done.clear()
            await self.send(query_command(random_bytes))
            try:
                await asyncio.wait_for(self._done.wait(), timeout=8.0)
                break
            except TimeoutError:
                if attempt == attempts:
                    raise LaserError("no reply to status query")
        raw = b"".join(self._chunks).hex().upper()
        return parse_query_reply(raw, random_bytes), raw

    async def unlock(self) -> QueryReply:
        """Query + verify challenge; required before any command."""
        reply, _ = await self.query()
        if not reply.challenge_ok:
            raise LaserError(f"challenge failed (token {reply.challenge_token})")
        return reply
