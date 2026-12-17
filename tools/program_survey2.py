"""Program-mode survey 2 (webcam-watched): colour values, motion speeds, swap rate, animation galleries.

All scene changes are hot-swaps (Program mode entered once). Prints the clock start epoch.
  .venv/bin/python -u -m tools.program_survey2 --send --address <id>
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
SPEEDS = [(ch, v) for ch in ("rotate", "zoom", "flow", "wave", "draw", "hmove", "vmove") for v in (140, 250)]


def cues() -> list[show.Cue]:
    out, t = [], LEAD

    def scene(name, sc, hold, enter=False):
        nonlocal t
        out.append(raw(t, name, [scenes_command([sc])] + ([enter_command()] if enter else [])))
        t += hold

    for n, c in enumerate(range(0, 256, 16)):                      # A: colour, triangle
        scene(f"A colour {c}", Scene("lines", 26, 25, {"color": c}), 1.5, enter=(n == 0))
    for ch, v in SPEEDS:                                           # B: motion speeds, star
        scene(f"B {ch} {v}", Scene("lines", 34, 25, {ch: v}), 3)
    for n in range(8):                                             # C: swap every 0.5 s
        scene(f"C swap {n}", Scene("lines" if n % 2 else "arcs", 26 if n % 2 else 39, 25), 0.5)
    for i in range(14):                                            # D: Animation B gallery
        scene(f"D animation_b {i}", Scene("animation_b", i, 25), 2)
    for i in range(51):                                            # E: Animation A gallery
        scene(f"E animation_a {i}", Scene("animation_a", i, 25), 1.6)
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
    if args.send:
        asyncio.run(perform(built, show.ShowClock(start), args.address, connect_lead=45.0))
        print("Survey 2 done.")


if __name__ == "__main__":
    main()
