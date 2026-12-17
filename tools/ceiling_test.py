"""Find the fastest clean streaming rate: a ramp you watch and stop.

Streams a rotating Claude spark in 20-byte writes (as the official app does),
shortening the gap between writes every 8 seconds:
  30 ms (current default) -> 20 -> 15 -> 10 (Android app) -> 7 -> 5 ms
Each step is announced on the wall ("STEP 3" in white, sent at the safe 30 ms
rate) before its red spinning spark. Note the first step number that shows torn
shapes, stray lines, or rattling motors (or press Ctrl-C there).

  .venv/bin/python -u -m tools.ceiling_test --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf import art
from lightelf.client import DEFAULT_WRITE_DELAY, LaserClient
from lightelf.protocol import draw_points_command, power_command
from tools.speed_test import spark_frame

STEPS_MS = (30, 20, 15, 10, 7, 5)
STEP_SECONDS = 8.0
LABEL_SECONDS = 3.0
READY_SECONDS = 5.0


async def show_label(laser: LaserClient, text: str, seconds: float) -> None:
    """Draw a white label at the safe default rate so the label itself is clean."""
    laser.write_delay = DEFAULT_WRITE_DELAY
    points = art.to_points(art.text(text, height=160), art.COLORS["white"], steps=2)
    await laser.send(draw_points_command(points, cmd_new_type=False))
    await asyncio.sleep(seconds)


async def main(address: str) -> None:
    async with LaserClient(address) as laser:
        if laser.profile_name != "ff00":
            raise SystemExit(f"{address} is not the laser (profile={laser.profile_name})")
        reply = await laser.unlock()
        if reply.device_type != 0:
            raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
        await laser.send(power_command(True, cmd_new_type=False))
        frame_bytes = len(spark_frame(0)) // 2
        angle = 0.0
        print("READY on the wall ...", flush=True)
        await show_label(laser, "READY", READY_SECONDS)
        try:
            for step, ms in enumerate(STEPS_MS, 1):
                await show_label(laser, f"STEP {step}", LABEL_SECONDS)
                laser.write_delay = ms / 1000
                print(f"\nStep {step}/{len(STEPS_MS)}: {ms} ms gap "
                      f"(~{20 / (ms / 1000) / 1024:.1f} KB/s nominal)  <- watch now", flush=True)
                frames, start = 0, time.monotonic()
                while time.monotonic() - start < STEP_SECONDS:
                    await laser.send(spark_frame(angle))
                    frames += 1
                    angle = (angle + 6) % 360
                elapsed = time.monotonic() - start
                print(f"  {frames / elapsed:.1f} fps, {frames * frame_bytes / elapsed / 1024:.2f} KB/s actual")
        finally:
            await show_label(laser, "DONE", 0)  # settle on a cleanly-sent frame
    print("\nRamp complete. Which was the first step that looked wrong (if any)?")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--address", required=True)
    asyncio.run(main(parser.parse_args().address))
