"""Play the projector's Program-mode graphics (no family title cards).

  .venv/bin/python -u -m tools.program --address <id> animation_a:34
  .venv/bin/python -u -m tools.program --address <id> arcs:19 --rotate 200 --flow 140
  .venv/bin/python -u -m tools.program --address <id> --seconds 5 animation_a:2 animation_b:11 lines:38

Graphics are GROUP:N or GROUP:A-B. Groups: lines (0-51), arcs (0-51), bright_dots (0-25), dots (0-25),
christmas (some of 0-77), animation_a (0-50, animated), animation_b (0-13, animated).
Motion options (0-255; 0 = off) apply to every graphic: around 140 is slow, 250 is fast.
With several graphics, each plays for --seconds; the last keeps running.
"""

from __future__ import annotations

import argparse
import asyncio

from lightelf.client import LaserClient
from lightelf.program import GROUP_COUNTS, Scene, addressable, enter_command, scenes_command
from lightelf.protocol import power_command

MOTIONS = ("color", "flow", "size", "zoom", "rotate", "hflip", "vflip", "hmove", "vmove", "wave", "draw")


def parse_graphics(specs: list[str]) -> list[tuple[str, int]]:
    out = []
    for spec in specs:
        group, _, num = spec.partition(":")
        if group not in GROUP_COUNTS or not num:
            raise SystemExit(f"bad graphic {spec!r}: use GROUP:N, groups {', '.join(GROUP_COUNTS)}")
        lo, _, hi = num.partition("-")
        for picture in range(int(lo), int(hi or lo) + 1):
            if not addressable(group, picture):
                raise SystemExit(f"{group}:{picture} can't be selected on this firmware")
            out.append((group, picture))
    return out


async def main(args) -> None:
    graphics = parse_graphics(args.graphics)
    channels = {m: getattr(args, m) for m in MOTIONS if getattr(args, m) is not None}
    async with LaserClient(args.address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{args.address} is not the laser (profile={laser.profile_name})")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
        await laser.send(power_command(True, cmd_new_type=False))
        for n, (group, picture) in enumerate(graphics, 1):
            print(f"[{n}/{len(graphics)}] {group} {picture}", flush=True)
            # A one-scene list hot-swaps the output; entering Program mode after it is harmless if already in it.
            await laser.send(scenes_command([Scene(group, picture, 25, channels)]))
            if n == 1:
                await laser.send(enter_command())
            if n < len(graphics):
                await asyncio.sleep(args.seconds)
    print("Done; the last graphic keeps running.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--address", required=True)
    p.add_argument("graphics", nargs="+")
    p.add_argument("--seconds", type=float, default=6.0)
    for m in MOTIONS:
        p.add_argument(f"--{m}", type=int, metavar="0-255")
    asyncio.run(main(p.parse_args()))
