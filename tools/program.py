"""Play the projector's Program-mode graphics (no family title cards).

  .venv/bin/python -u -m tools.program --address <id> animation_a:34
  .venv/bin/python -u -m tools.program --address <id> arcs:19 --rotate 200 --flow 140
  .venv/bin/python -u -m tools.program --address <id> --seconds 5 animation_a:2 animation_b:11 lines:38

Graphics are GROUP:N or GROUP:A-B. Groups: lines (0-51), arcs (0-51), bright_dots (0-25), dots (0-25),
christmas (some of 0-77), animation_a (0-50, animated), animation_b (0-13, animated).
Motion options (0-255; 0 = off) apply to every graphic: around 140 is slow, 250 is fast.
Also accepts seq:NAME (a keyframed sequence from shows/choreo.py, looped by the projector itself) and
prog:... (a saved look from shows/program_picks.json), e.g. seq:heartbeat seq:warp prog:arcs:0:orbit.
With several graphics, each plays for --seconds; the last keeps running.
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf.client import LaserClient
from lightelf.program import GROUP_COUNTS, Scene, addressable, enter_command, scenes_command
from lightelf.protocol import power_command

MOTIONS = ("color", "flow", "size", "zoom", "rotate", "hflip", "vflip", "hmove", "vmove", "wave", "draw")


def parse_graphics(specs: list[str], channels: dict) -> list[tuple[str, list[Scene]]]:
    """Each spec -> (label, scene list)."""
    import json
    from pathlib import Path
    from shows import choreo
    looks = json.loads((Path(__file__).parents[1] / "shows" / "program_picks.json").read_text())["looks"]
    out = []
    for spec in specs:
        if spec.startswith("seq:"):
            if spec[4:] not in choreo.SEQUENCES:
                raise SystemExit(f"unknown sequence {spec!r}: {', '.join(choreo.SEQUENCES)}")
            out.append((spec, choreo.scenes(spec[4:])))
            continue
        if spec.startswith("prog:"):
            if spec not in looks:
                raise SystemExit(f"unknown look {spec!r} (see shows/program_picks.json)")
            e = looks[spec]
            out.append((spec, [Scene(e["group"], e["picture"], 25, {**e.get("channels", {}), **channels})]))
            continue
        group, _, num = spec.partition(":")
        if group not in GROUP_COUNTS or not num:
            raise SystemExit(f"bad graphic {spec!r}: use GROUP:N, groups {', '.join(GROUP_COUNTS)}")
        lo, _, hi = num.partition("-")
        for picture in range(int(lo), int(hi or lo) + 1):
            if not addressable(group, picture):
                raise SystemExit(f"{group}:{picture} can't be selected on this firmware")
            out.append((f"{group} {picture}", [Scene(group, picture, 25, channels)]))
    return out


async def main(args) -> None:
    channels = {m: getattr(args, m) for m in MOTIONS if getattr(args, m) is not None}
    graphics = parse_graphics(args.graphics, channels)
    async with LaserClient(args.address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{args.address} is not the laser (profile={laser.profile_name})")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
        await laser.send(power_command(True, cmd_new_type=False))
        for n, (label, scenes) in enumerate(graphics, 1):
            print(f"[{n}/{len(graphics)}] {label}  (at {time.time():.2f})", flush=True)
            # A new scene list hot-swaps the output; the projector then steps and loops it by itself.
            await laser.send(scenes_command(scenes))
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
