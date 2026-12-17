"""Read-only probe for a LightElf-family BLE laser projector.

Scans for the projector, connects, lists its GATT services, and sends only the
E0 status query (the same handshake the Light Elf app uses on connect). It sends
no power, mode or draw commands, so the galvos and laser output are untouched.

Usage:
  .venv/bin/python -u -m tools.probe              # list nearby devices, connect to nothing
  .venv/bin/python -u -m tools.probe --diff       # on/off scan to identify the projector
  .venv/bin/python -u -m tools.probe --address X  # connect to X and send the status query
"""

from __future__ import annotations

import argparse
import asyncio
import json
import random
import sys
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from bleak import BleakClient, BleakScanner

from lightelf.protocol import (
    UUID_PROFILES,
    chunk_hex,
    parse_device_state,
    parse_query_reply,
    query_command,
    reply_complete,
    resolve_device_features,
)

KNOWN_SERVICES = {p["service"].lower(): name for name, p in UUID_PROFILES.items()}
WRITE_CHUNK_SIZE = 20
WRITE_DELAY_SECONDS = 0.03
RESULTS_DIR = Path(__file__).resolve().parent.parent / "probe-results"


async def scan(seconds: float) -> dict:
    """Return {address: (device, adv)} for everything heard. Never connects.

    FFE0 is a generic serial-over-BLE service shared by many unrelated gadgets
    (e.g. a MOZA wheel base), so a service match alone does not identify the laser.
    """
    print(f"Scanning for {seconds:.0f}s (Light Elf app must be disconnected)...")
    return await BleakScanner.discover(timeout=seconds, return_adv=True)


def describe(device, adv) -> str:
    uuids = [u.lower() for u in adv.service_uuids]
    profile = next((KNOWN_SERVICES[u] for u in uuids if u in KNOWN_SERVICES), None)
    short = ",".join(u[4:8] for u in uuids) or "-"
    mfr = ",".join(f"0x{k:04X}" for k in adv.manufacturer_data) or "-"
    flag = f"[{profile}]" if profile else "     "
    return (f"  {flag:7} {device.address}  rssi={adv.rssi:4}  name={adv.local_name!r}  "
            f"services={short}  mfr={mfr}")


def print_devices(found: dict, limit: int = 40) -> None:
    rows = sorted(found.values(), key=lambda r: r[1].rssi, reverse=True)
    for device, adv in rows[:limit]:
        print(describe(device, adv))
    print(f"  ({len(rows)} devices; [ff00]/[ffe0] = advertises a LightElf-style service)")


async def diff_scan(seconds: float) -> None:
    on = await scan(seconds)
    print_devices(on)
    input("\nNow switch the PROJECTOR OFF (leave everything else as is), wait 5s, press Enter...")
    off = await scan(seconds)
    gone = {a: on[a] for a in on.keys() - off.keys()}
    print("\nDevices that disappeared when the projector was switched off:")
    if gone:
        print_devices(gone)
        print("\nProbe the right one with:  .venv/bin/python -u -m tools.probe --address <address>")
    else:
        print("  none - the projector may not be advertising (is the phone app still connected?)")


async def probe(address: str) -> dict:
    result: dict = {"address": address, "time": datetime.now().isoformat()}
    async with BleakClient(address, timeout=20.0) as client:
        print(f"Connected to {address}")
        services = []
        for service in client.services:
            services.append({
                "uuid": service.uuid,
                "characteristics": [
                    {"uuid": c.uuid, "properties": sorted(c.properties)} for c in service.characteristics
                ],
            })
        result["gatt"] = services
        for s in services:
            print(f"  service {s['uuid']}")
            for c in s["characteristics"]:
                print(f"    char {c['uuid']}  {','.join(c['properties'])}")

        available = {s["uuid"].lower() for s in services}
        profile_name = next((n for n, p in UUID_PROFILES.items() if p["service"].lower() in available), None)
        result["profile"] = profile_name
        if profile_name is None:
            print("No known LightElf service on this device; stopping before any write.")
            return result
        profile = UUID_PROFILES[profile_name]

        chunks: list[bytes] = []
        done = asyncio.Event()

        def on_notify(_sender, data: bytearray) -> None:
            chunks.append(bytes(data))
            if reply_complete(b"".join(chunks).hex()):
                done.set()

        notify_uuids = {profile["notify"], profile["write"]}
        for uuid in notify_uuids:
            try:
                await client.start_notify(uuid, on_notify)
            except Exception as err:  # write char may not support notify
                if uuid == profile["notify"]:
                    raise
                print(f"  (no notify on {uuid}: {type(err).__name__})")
        await asyncio.sleep(0.2)

        random_bytes = [random.randrange(256) for _ in range(4)]
        command = query_command(random_bytes)
        print(f"Sending status query {command}")
        for attempt in range(1, 4):
            chunks.clear()
            done.clear()
            for chunk in chunk_hex(command, WRITE_CHUNK_SIZE):
                await client.write_gatt_char(profile["write"], chunk, response=False)
                await asyncio.sleep(WRITE_DELAY_SECONDS)
            try:
                await asyncio.wait_for(done.wait(), timeout=8.0)
                break
            except TimeoutError:
                print(f"  no complete reply (attempt {attempt})")
        raw = b"".join(chunks).hex().upper()
        result["reply_hex"] = raw
        result["reply_chunk_lengths"] = [len(c) for c in chunks]
        if not raw:
            print("No reply received.")
            return result

        query = parse_query_reply(raw, random_bytes)
        features = resolve_device_features(query.device_type, query.version)
        state = parse_device_state(raw, query=query, cmd_new_type=features.cmd_new_type, xy_cnf=features.xy_cnf)
        result["query"] = asdict(query)
        result["features"] = asdict(features)
        result["state"] = _state_dict(state)
        print(f"\nChallenge OK: {query.challenge_ok}  (token {query.challenge_token})")
        print(f"Output on: {query.device_on}")
        print(f"device_type={query.device_type}  version={query.version} (0x{query.version:02X})  "
              f"ota={query.ota_version}  device_number={query.device_number}  user_number={query.user_number}")
        print("Features: " + ", ".join(f"{k}={v}" for k, v in asdict(features).items()))
        print("Parsed blocks: " + ", ".join(k for k, v in result["state"].items() if v))
    return result


def _state_dict(state) -> dict:
    out = {}
    for name in ("power", "mode", "settings", "xy_config", "pis", "draw"):
        value = getattr(state, name)
        out[name] = asdict(value) if value is not None else None
    return out


async def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan-seconds", type=float, default=12.0)
    parser.add_argument("--diff", action="store_true",
                        help="scan with projector on, then off, and show what disappeared")
    parser.add_argument("--address", help="connect to this device and send the status query")
    args = parser.parse_args()

    if args.address is None:
        if args.diff:
            await diff_scan(args.scan_seconds)
        else:
            print_devices(await scan(args.scan_seconds))
            print("\nListing only. Identify the laser with --diff, then connect with --address.")
        return 0
    result = await probe(args.address)

    RESULTS_DIR.mkdir(exist_ok=True)
    out = RESULTS_DIR / f"probe-{datetime.now():%Y%m%d-%H%M%S}.json"
    out.write_text(json.dumps(result, indent=2, default=str))
    print(f"\nSaved {out}")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
