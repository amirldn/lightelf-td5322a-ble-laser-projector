"""Compare streamed animation with the projector's own motion.

Two 8-second phases with the Claude spark:
  A  streamed rotation at the client's safe byte-rate cap (~1.5 fps)
  B  firmware spin (one frame; the projector spins it by itself)

Results 2026-12-17 (TD5322A, type 0 v4):
  20 B unacked @ 30 ms  -> 1.5 fps (appearance not separately confirmed)
  20 B acked            -> 0.8 fps, outline drawn well, occasional flashes reported
  182 B acked (~2 KB/s) -> 5.1 fps, CORRUPTED frames + galvo noise (overran the
                           projector's internal serial link; removed from this test)
  firmware spin         -> smooth

  .venv/bin/python -u -m tools.speed_test --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import math
import time

from lightelf import art
from lightelf.client import LaserClient
from lightelf.protocol import draw_points_command, power_command

PHASE_SECONDS = 8.0


def rotated(strokes, degrees):
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return [[[x * c - y * s, x * s + y * c] for x, y in stroke] for stroke in strokes]


def spark_frame(degrees: float, cnf_values=None) -> str:
    points = art.to_points(rotated(art.spark(radius=230), degrees), art.COLORS["red"], steps=4)
    return draw_points_command(points, cnf_values=cnf_values, cmd_new_type=False)


async def main(address: str) -> None:
    async with LaserClient(address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{address} is not the laser (profile={laser.profile_name})")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
        print(f"Unlocked: type={reply.device_type} v{reply.version}")
        await laser.send(power_command(True, cmd_new_type=False))

        print("\nPhase A: streamed rotation at the safe rate ...", flush=True)
        frames, angle, start = 0, 0.0, time.monotonic()
        while time.monotonic() - start < PHASE_SECONDS:
            await laser.send(spark_frame(angle))
            frames += 1
            angle = (angle + 6) % 360
        elapsed = time.monotonic() - start
        print(f"  {frames} frames in {elapsed:.1f}s = {frames / elapsed:.1f} fps")
        await asyncio.sleep(2)

        print("\nPhase B: firmware spin for 8s ...", flush=True)
        cnf = [0] * 13
        cnf[8] = 190  # vertical-axis spin, medium speed
        await laser.send(spark_frame(0, cnf))
        await asyncio.sleep(PHASE_SECONDS)
        await laser.send(spark_frame(0))
        print("\nDone.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--address", required=True)
    asyncio.run(main(parser.parse_args().address))
