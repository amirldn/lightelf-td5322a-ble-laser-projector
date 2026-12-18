"""Program-mode survey 3 (webcam-watched): fixed positions/angles, on-device keyframes, stacked motions.

A. Do channel values 0-127 set a fixed position/angle/scale? (triangle, 5 values per channel)
B. Can the projector play a fast scene list by itself as keyframed animation? (0.1-0.2 s scenes)
C. What do stacked motions look like?
All changes are hot-swaps (Program mode entered once). Prints the clock start epoch.
  .venv/bin/python -u -m tools.program_survey3 --send --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf import show
from lightelf.program import Scene, enter_command, scenes_command
from tools.countdown import perform
from tools.program_survey import raw

LEAD = 50.0
TRI = ("lines", 26)
STATIC = ("rotate", "hflip", "vflip", "hmove", "vmove", "zoom", "size")
STACKS = [
    ("spin + pulse + flow", ("arcs", 46), {"rotate": 200, "zoom": 150, "flow": 150}),
    ("tumble + coin (3D)", ("lines", 38), {"hflip": 140, "vflip": 170}),
    ("drift h slow + v fast", ("arcs", 0), {"hmove": 140, "vmove": 220}),
    ("draw-on + spin", ("arcs", 19), {"draw": 150, "rotate": 140}),
    ("wave + spin", ("lines", 38), {"wave": 140, "rotate": 200}),
    ("drift + spin + flow", ("animation_a", 23), {"hmove": 150, "rotate": 140, "flow": 150}),
]


def cues() -> list[show.Cue]:
    out, t = [], LEAD

    def play(name, scenes, hold, enter=False):
        nonlocal t
        out.append(raw(t, name, [scenes_command(scenes)] + ([enter_command()] if enter else [])))
        t += hold

    play("A start: triangle plain", [Scene(*TRI, 25)], 2, enter=True)
    for ch in STATIC:                                               # A: fixed values
        for v in (0, 32, 64, 96, 127):
            play(f"A {ch} {v}", [Scene(*TRI, 25, {ch: v})], 1.5)
    # B: keyframes the projector plays itself (lists loop; a list starts at its 2nd scene)
    play("B1 hmove steps 0..127 x10 @0.2s", [Scene(*TRI, 0.2, {"hmove": round(i * 127 / 9)}) for i in range(10)], 6)
    play("B2 rotate steps 0..127 x16 @0.1s", [Scene(*TRI, 0.1, {"rotate": round(i * 127 / 15)}) for i in range(16)], 6)
    play("B3 size ripple x12 @0.1s", [Scene("arcs", 0, 0.1, {"size": s}) for s in range(220, -1, -20)], 6)
    play("B4 colour chase x8 @0.15s", [Scene("lines", 38, 0.15, {"color": c}) for c in (16, 32, 48, 64, 112, 144, 176, 208)], 6)
    for name, (g, p), ch in STACKS:                                 # C: stacked motions
        play(f"C {name}", [Scene(g, p, 25, ch)], 5)
    out.append(show.blackout(t, "end: dark"))
    return show.build(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    built = cues()
    start = time.time()
    print(f"clock start epoch {start:.2f}; {len(built)} cues, ends at {built[-1].at:.1f}s")
    for c in built:
        print(f"  {c.at:7.2f}  {c.label}")
    if args.send:
        asyncio.run(perform(built, show.ShowClock(start), args.address, connect_lead=45.0))
        print("Survey 3 done.")


if __name__ == "__main__":
    main()
