"""Draw an SVG (e.g. the A-Knot) on the laser, with optional projector-side motion.

  .venv/bin/python -u -m tools.logo                                   # preview only
  .venv/bin/python -u -m tools.logo --send --address <id> --color cyan --motion coin
  .venv/bin/python -u -m tools.logo --svg path/to/file.svg --send --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

from lightelf import calibration
from lightelf import art
from lightelf.client import LaserClient
from lightelf.protocol import draw_points_command, parse_draw_block, power_command
from shows import settings

DEFAULT_SVG = settings.LOGO_DIR / settings.LOGO_MARK   # see shows/settings.py
PREVIEW_DIR = Path(__file__).resolve().parent.parent / "previews"


async def send(address: str, command: str) -> None:
    async with LaserClient(address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{address} is not the laser (profile={laser.profile_name})")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
        await laser.send(power_command(True, cmd_new_type=False))
        await laser.send(command)
    print("Sent; it stays on the projector after disconnect.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--svg", type=Path, default=DEFAULT_SVG)
    p.add_argument("--color", default="cyan", choices=art.COLORS)
    p.add_argument("--motion", default="none", choices=art.MOTION)
    p.add_argument("--size", type=int, default=560, help="projector units, max ~680")
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    if not args.svg.is_file():
        p.error(f"{args.svg} not found: pass --svg, or set LOGO_DIR / LOGO_MARK in shows/settings_local.py")

    points = art.svg_points(str(args.svg), art.COLORS[args.color], size=args.size)
    command = draw_points_command(calibration.load().apply(points), cnf_values=art.motion_cnf(args.motion), cmd_new_type=False)
    assert parse_draw_block(command).point_count == len(points)
    PREVIEW_DIR.mkdir(exist_ok=True)
    preview = PREVIEW_DIR / f"{args.svg.stem}.png"
    art.preview_png(points, str(preview))
    print(f"{args.svg.name}: {len(points)} points, {len(command) // 2} bytes, motion={args.motion}; preview {preview}")
    if args.send:
        if not args.address:
            p.error("--send needs --address")
        asyncio.run(send(args.address, command))


if __name__ == "__main__":
    main()
