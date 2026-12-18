"""Fit the shows to your wall: put a test pattern up, adjust it, save it to calibration.json.

  .venv/bin/python -u -m tools.calibrate --address <id>                      # the pattern with the saved calibration
  .venv/bin/python -u -m tools.calibrate --address <id> --size 60            # try a size, see it
  .venv/bin/python -u -m tools.calibrate --address <id> --size 60 --keystone-v 0.1 --save
  .venv/bin/python -u -m tools.calibrate --address <id> --interactive        # adjust by typing, live

The pattern: a green box around the area the shows use, a smaller box half its size, a white cross in the
centre and an arrow pointing up. Make the green box fit your wall and its corners square:
  size        the projector's display size, 10-100 (shrinks everything, built-in graphics too; stays sharp)
  x, y        move the picture (drawing units: the show area is -340..340)
  rotate      degrees anticlockwise
  keystone-v  > 0 narrows the top (a projector tilted up draws its top wider); < 0 narrows the bottom
  keystone-h  > 0 narrows the right; < 0 narrows the left
  floor       nothing of our drawings below this height (projector units, -400 bottom .. 400 top); shown as a
              red line. Also ceiling, left-edge, right-edge. 'floor off' removes it.
  builtins N  cap the projector's built-in graphics (Program size channel: 0 full, larger = smaller); shows a
              big built-in graphic at that size so you can see where it reaches. 'builtins off' removes it.
Aim the projector as square-on as you can first: x, y, rotate and keystone only straighten our own drawings, not
the projector's built-in graphics. Saved values apply to every show and tool from then on.
"""

from __future__ import annotations

import argparse
import asyncio
import dataclasses
import sys

from lightelf import calibration
from lightelf.client import LaserClient, known_device
from lightelf.protocol import draw_points_command, parse_device_state, power_command

AREA = 340
RED, GREEN, WHITE, CYAN = 1, 2, 7, 5


def box(r: float, color: int, per_side: int = 8) -> list[list[int]]:
    corners = [(-r, -r), (r, -r), (r, r), (-r, r), (-r, -r)]
    points = [[-r, -r, 0, 0]]
    for (x0, y0), (x1, y1) in zip(corners, corners[1:]):
        points += [[x0 + (x1 - x0) * k / per_side, y0 + (y1 - y0) * k / per_side, color, 0] for k in range(1, per_side + 1)]
    return points


def pattern() -> list[list[int]]:
    cross = [[-50, 0, 0, 0], [0, 0, WHITE, 0], [50, 0, WHITE, 0], [0, -50, 0, 0], [0, 0, WHITE, 0], [0, 50, WHITE, 0]]
    arrow = [[0, 200, 0, 0], [0, 290, CYAN, 0], [-30, 255, CYAN, 0], [0, 290, 0, 0], [30, 255, CYAN, 0]]
    return box(AREA, GREEN) + box(AREA / 2, GREEN, 4) + cross + arrow


def crop_lines(room: calibration.Calibration) -> list[list[int]]:
    """A red line along each crop edge that is set (drawn on the wall as is: it marks where drawing stops)."""
    left, bottom, right, top = room.window()
    lines = []
    for value, a, b in ((room.crop_bottom, (left, bottom + 2), (right, bottom + 2)), (room.crop_top, (left, top - 2), (right, top - 2)),
                        (room.crop_left, (left + 2, bottom), (left + 2, top)), (room.crop_right, (right - 2, bottom), (right - 2, top))):
        if value is not None:
            lines += [[round(a[0]), round(a[1]), 0, 0]] + [[round(a[0] + (b[0] - a[0]) * k / 8), round(a[1] + (b[1] - a[1]) * k / 8), RED, 0]
                                                        for k in range(1, 9)]
    return lines


async def show_builtin(laser: LaserClient, room: calibration.Calibration) -> None:
    """One of the projector's largest built-in graphics at the room's built-in cap, to see how far they reach."""
    from lightelf.program import Scene, enter_command, scenes_command
    scene = Scene("lines", 40, seconds=25, channels=room.scene_channels({"color": 80}))
    await laser.send(scenes_command([scene]))
    await laser.send(enter_command())
    print(f"  built-in graphic at size channel {scene.channels.get('size', 0)} (type any other change to go back)")


async def show(laser: LaserClient, room: calibration.Calibration) -> None:
    if room.size is not None:
        _, raw = await laser.query()
        settings = parse_device_state(raw).settings
        if settings is not None and settings.display_size != room.size:
            await laser.send(calibration.settings_with(settings, display_size=max(10, min(100, int(room.size)))))
    drawn = room.apply([[round(x), round(y), c, f] for x, y, c, f in pattern()]) + crop_lines(room)
    await laser.send(draw_points_command(drawn, cmd_new_type=False))
    print("  " + ", ".join(f"{k}={v}" for k, v in dataclasses.asdict(room).items()))


FIELDS = {"size": "size", "x": "x", "y": "y", "rotate": "rotate", "scale": "scale",
          "kv": "keystone_v", "keystone-v": "keystone_v", "kh": "keystone_h", "keystone-h": "keystone_h",
          "builtins": "builtin_size", "floor": "crop_bottom", "ceiling": "crop_top", "left-edge": "crop_left", "right-edge": "crop_right"}


def adjust(room: calibration.Calibration, line: str) -> calibration.Calibration:
    """'size 60', 'x +20' (relative with a sign), 'kv 0.1', ... -> a new calibration."""
    name, _, value = line.strip().partition(" ")
    field = FIELDS.get(name)
    if field is None or not value:
        raise ValueError(f"say one of {', '.join(sorted(FIELDS))} and a number, e.g. 'size 60' or 'x +20'")
    current = getattr(room, field)
    if field == "builtin_size":
        return dataclasses.replace(room, builtin_size=None if value == "off" else max(0, min(255, int(float(value)))))
    if field.startswith("crop_"):
        if value == "off":
            return dataclasses.replace(room, **{field: None})
        if value[0] in "+-" and current is not None:
            return dataclasses.replace(room, **{field: round(current + float(value), 1)})
        return dataclasses.replace(room, **{field: float(value)})
    number = float(value)
    new = (current or 100) + number if value[0] in "+-" and field == "size" else \
          (current + number if value[0] in "+-" else number)
    return dataclasses.replace(room, **{field: int(new) if field == "size" else round(new, 3)})


async def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--address", required=True)
    for flag in ("size", "x", "y", "rotate", "scale", "keystone-v", "keystone-h", "floor", "ceiling", "left-edge", "right-edge", "builtins"):
        p.add_argument(f"--{flag}", type=float)
    p.add_argument("--save", action="store_true", help="write the result to calibration.json")
    p.add_argument("--reset", action="store_true", help="start from no calibration (size back to 100)")
    p.add_argument("--interactive", action="store_true", help="type adjustments, see each one on the wall")
    args = p.parse_args()

    room = calibration.Calibration(size=100) if args.reset else calibration.load()
    for flag, field in (("size", "size"), ("x", "x"), ("y", "y"), ("rotate", "rotate"), ("scale", "scale"),
                        ("keystone_v", "keystone_v"), ("keystone_h", "keystone_h"), ("floor", "crop_bottom"),
                        ("ceiling", "crop_top"), ("left_edge", "crop_left"), ("right_edge", "crop_right"),
                        ("builtins", "builtin_size")):
        value = getattr(args, flag)
        if value is not None:
            room = dataclasses.replace(room, **{field: int(value) if field == "size" else value})

    async with LaserClient(args.address, device=await known_device(args.address)) as laser:
        await laser.unlock()
        await laser.send(power_command(True, cmd_new_type=False))
        await show(laser, room)
        if args.interactive:
            print("Type e.g. 'size 60', 'floor -150', 'floor +20', 'x +20', 'y -10', 'rotate 2', 'kv 0.1'; 'save', 'q' to quit.")
            loop = asyncio.get_running_loop()
            while True:
                line = (await loop.run_in_executor(None, sys.stdin.readline)).strip()
                if line in ("q", "quit", ""):
                    break
                if line == "save":
                    room.save()
                    print(f"  saved to {calibration.PATH.name}")
                    continue
                try:
                    room = adjust(room, line)
                except ValueError as error:
                    print(f"  {error}")
                    continue
                if line.startswith("builtins"):
                    await show_builtin(laser, room)
                else:
                    await show(laser, room)
    if args.save:
        room.save()
        print(f"Saved to {calibration.PATH.name}: every show and tool uses it from now on.")


if __name__ == "__main__":
    asyncio.run(main())
