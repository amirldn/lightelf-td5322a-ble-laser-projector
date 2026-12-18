"""Draw the Claude spark, then "hello from claude", on the laser.

Previews are always written to previews/. Nothing is sent unless --send is given.

  .venv/bin/python -u -m tools.draw                        # previews only
  .venv/bin/python -u -m tools.draw --send --address <id>  # draw on the laser
"""

from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path

from lightelf import calibration
from lightelf import art
from lightelf.client import LaserClient
from lightelf.protocol import draw_points_command, power_command

PREVIEW_DIR = Path(__file__).resolve().parent.parent / "previews"


def build_frames(message: str, spark_color: str, text_color: str) -> list[tuple[str, list[list[int]]]]:
    return [
        ("spark", art.to_points(art.spark(radius=230), art.COLORS[spark_color], steps=4)),
        ("text", art.to_points(art.text(message, height=110), art.COLORS[text_color], steps=2)),
    ]


async def send(address: str, frames, hold: float) -> None:
    async with LaserClient(address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{address} is not the laser (profile={laser.profile_name}); refusing to send")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: this tool only knows type 0; refusing to send")
        print(f"Unlocked: device_type={reply.device_type} version={reply.version}")
        await laser.send(power_command(True, cmd_new_type=False))
        for i, (name, points) in enumerate(frames):
            command = draw_points_command(calibration.load().apply(points), cmd_new_type=False)
            print(f"Drawing {name}: {len(points)} points, {len(command) // 2} bytes")
            await laser.send(command)
            if i < len(frames) - 1:
                await asyncio.sleep(hold)
    print("Done. The last frame stays on the projector after disconnect.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--message", default="hello from claude")
    parser.add_argument("--spark-color", default="red", choices=art.COLORS)
    parser.add_argument("--text-color", default="yellow", choices=art.COLORS)
    parser.add_argument("--hold", type=float, default=6.0, help="seconds to show the spark before the text")
    parser.add_argument("--send", action="store_true", help="actually draw on the laser")
    parser.add_argument("--address", help="laser address from tools.probe (required with --send)")
    args = parser.parse_args()

    frames = build_frames(args.message, args.spark_color, args.text_color)
    PREVIEW_DIR.mkdir(exist_ok=True)
    for name, points in frames:
        path = PREVIEW_DIR / f"{name}.png"
        art.preview_png(points, str(path))
        print(f"Preview {path}  ({len(points)} points)")

    if args.send:
        if not args.address:
            parser.error("--send needs --address (the TD5322A address from tools.probe)")
        asyncio.run(send(args.address, frames, args.hold))
    return 0


if __name__ == "__main__":
    sys.exit(main())
