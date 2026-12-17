"""Laser output level via the projector's per-colour (R/G/B) settings.

This firmware (type 0, v4, cmd_new_type off) has no brightness field; the app hides its
brightness slider for it. The settings block does carry R/G/B levels (0-255), which the app
only honours when cfg == 255 ("colour balance" mode). Whether this unit dims with them is what
tools/quick_test.py checks. Settings are persistent, so every write keeps the unit's other
values (DMX address, display size, XY orientation, light mode) exactly as read from it.

  .venv/bin/python -u -m tools.brightness --address <id> --level 40     # ~40 % output
  .venv/bin/python -u -m tools.brightness --address <id> --reset        # back to factory full
"""

from __future__ import annotations

import argparse
import asyncio

from lightelf.protocol import SettingsState, settings_command

# Read from this unit by tools.probe on 2026-12-17 (used when building cue lists offline).
UNIT_SETTINGS = dict(dmx_address=1, channel=0, display_size=100, xy=6, light=3, power=0)


def level_command(percent: int, base: dict | None = None) -> str:
    """Settings write that scales R, G and B to `percent` (1-100) of full."""
    if not 1 <= percent <= 100:
        raise ValueError("level must be 1-100 %")
    value = round(255 * percent / 100)
    return settings_command(**(base or UNIT_SETTINGS), red=value, green=value, blue=value, cfg=255,
                            cmd_new_type=False)


def reset_command(base: dict | None = None) -> str:
    """The unit's original state: cfg 0 = colour levels ignored (full output)."""
    return settings_command(**(base or UNIT_SETTINGS), cfg=0, cmd_new_type=False)


def base_from(settings: SettingsState) -> dict:
    return dict(dmx_address=settings.dmx_address, channel=settings.channel, display_size=settings.display_size,
                xy=settings.xy, light=settings.light, power=settings.power)


async def apply(address: str, level: int | None) -> None:
    from lightelf.client import LaserClient
    async with LaserClient(address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{address} is not the laser")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit("only device type 0 is supported")
        base = base_from(reply.settings) if reply.settings else None
        print("current settings:", reply.settings)
        command = reset_command(base) if level is None else level_command(level, base)
        await laser.send(command)
        print("sent", "reset (full output)" if level is None else f"level {level} %", command)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--address", required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--level", type=int, help="1-100 %%")
    g.add_argument("--reset", action="store_true")
    args = p.parse_args()
    asyncio.run(apply(args.address, None if args.reset else args.level))


if __name__ == "__main__":
    main()
