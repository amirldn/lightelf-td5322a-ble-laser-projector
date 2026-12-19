"""Switch the projector off (when no night is running; during the night use `!` or the console's red button).

  .venv/bin/python -u -m tools.off --address <id>

Run it from a Terminal tab (macOS gives Bluetooth to the terminal app). The projector ignores every command until
it is unlocked, so this unlocks first: a bare power-off is acknowledged by Bluetooth but leaves the wall lit.
"""
from __future__ import annotations

import argparse
import asyncio

from lightelf.client import LaserClient, known_device
from lightelf.protocol import power_command
from shows import settings


async def switch_off(address: str) -> None:
    device = await known_device(address)
    async with LaserClient(address, device=device) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{address} is not the laser (profile={laser.profile_name})")
        await laser.unlock()
        await laser.send(power_command(False, cmd_new_type=False))
        await asyncio.sleep(1)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--address", default=settings.LASER_ADDRESS, required=settings.LASER_ADDRESS is None,
                   help="laser address from tools.probe (default LASER_ADDRESS in settings)")
    asyncio.run(switch_off(p.parse_args().address))
    print("laser: switched off (check the wall)")


if __name__ == "__main__":
    main()
