"""Play the projector's built-in effects from the Mac.

  .venv/bin/python -u -m tools.effects --address <id> christmas:8
  .venv/bin/python -u -m tools.effects --address <id> --seconds 6 animation:41 line:1 outdoor:44
  .venv/bin/python -u -m tools.effects --address <id> --seconds 4 christmas:1-10

Effects are FAMILY:N or FAMILY:A-B (families: line, animation, christmas, outdoor;
N is 1..50). With several effects, each plays for --seconds; the last keeps running.
"""

from __future__ import annotations

import argparse
import asyncio

from lightelf.client import LaserClient
from lightelf.native import COLORS, FAMILIES, effect_commands
from lightelf.protocol import power_command


def parse_effects(specs: list[str]) -> list[tuple[str, int]]:
    out = []
    for spec in specs:
        family, _, num = spec.partition(":")
        if family not in FAMILIES or not num:
            raise SystemExit(f"bad effect {spec!r}: use FAMILY:N, families {', '.join(FAMILIES)}")
        lo, _, hi = num.partition("-")
        out += [(family, i) for i in range(int(lo), int(hi or lo) + 1)]
    return out


async def main(args) -> None:
    effects = parse_effects(args.effects)
    async with LaserClient(args.address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{args.address} is not the laser (profile={laser.profile_name})")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
        await laser.send(power_command(True, cmd_new_type=False))
        for n, (family, index) in enumerate(effects, 1):
            print(f"[{n}/{len(effects)}] {family} {index}", flush=True)
            for command in effect_commands(family, index, color=args.color, size=args.size,
                                           speed=args.speed, sound_reactive=args.music):
                await laser.send(command)
            if n < len(effects):
                await asyncio.sleep(args.seconds)
    print("Done; the last effect keeps running.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--address", required=True)
    p.add_argument("effects", nargs="+")
    p.add_argument("--seconds", type=float, default=6.0)
    p.add_argument("--color", default="original", choices=COLORS)
    p.add_argument("--size", type=int, default=50)
    p.add_argument("--speed", type=int, default=70)
    p.add_argument("--music", action="store_true", help="sound-reactive (onboard mic)")
    asyncio.run(main(p.parse_args()))
