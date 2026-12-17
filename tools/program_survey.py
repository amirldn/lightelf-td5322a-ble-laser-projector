"""Program-mode survey, watched by the webcam (tools/webcam.py --record).

  1  animation groups: Animation A #2 (winged lion) then B #0, 6 s each - animated or still?
     The B scene is sent while Program mode is already running: does a scene list hot-swap?
  2  colour channel: arcs #0 (circle) at colour 0..240, 3 s each
  3  motion channels on lines #34 (star), 4 s each: baseline, flow, size, zoom, rotate, flips, moves, wave, draw
  4  a 3-scene playlist (triangle, heart, "Happy New Year"), 3 s each: order and looping
  5  family title card check: Line effect 25 -> Program scene -> Line effect 25

Prints the wall-clock start so webcam frames can be matched to cues.
  .venv/bin/python -u -m tools.program_survey --send --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf import native, show
from lightelf.program import Scene, enter_command, scenes_command
from shows.nye_countdown import words
from tools.countdown import perform

LEAD, LABEL = 50.0, 2.0

MOTIONS = [("baseline", {}), ("flow 150", {"flow": 150}), ("size 60", {"size": 60}), ("size 200", {"size": 200}),
           ("zoom 150", {"zoom": 150}), ("rotate 100", {"rotate": 100}), ("rotate 200", {"rotate": 200}),
           ("h-flip 150", {"hflip": 150}), ("v-flip 150", {"vflip": 150}), ("h-move 150", {"hmove": 150}),
           ("v-move 150", {"vmove": 150}), ("wave 150", {"wave": 150}), ("draw 150", {"draw": 150})]


def raw(at, label, commands):
    return show.Cue(at, show.BUILTIN, label, motion="raw", commands=commands)


def cues() -> list[show.Cue]:
    out, t = [], LEAD

    def label(n):
        nonlocal t
        out.append(show.frame(t, f"label {n}", words(str(n), "white", 200)))
        t += LABEL

    def program(name, scenes, hold, enter=False):
        nonlocal t
        cmds = [scenes_command(scenes)] + ([enter_command()] if enter else [])
        out.append(raw(t, name, cmds))
        t += hold

    label(1)
    program("1a Animation A #2 (winged lion)", [Scene("animation_a", 2, 25)], 6, enter=True)
    program("1b Animation B #0 (hot-swap)", [Scene("animation_b", 0, 25)], 6)
    label(2)
    for n, c in enumerate(range(0, 241, 40)):
        program(f"2 circle colour {c}", [Scene("arcs", 0, 25, {"color": c})], 3, enter=(n == 0))
    label(3)
    for n, (name, ch) in enumerate(MOTIONS):
        program(f"3 star {name}", [Scene("lines", 34, 25, ch)], 4, enter=(n == 0))
    label(4)
    program("4 playlist: triangle, heart, Happy New Year (3 s each)",
            [Scene("lines", 26, 3), Scene("arcs", 39, 3), Scene("christmas", 76, 3)], 12, enter=True)
    label(5)
    out.append(raw(t, "5a Line effect 25", native.effect_commands("line", 25))); t += 6
    program("5b Program: Happy New Year", [Scene("christmas", 76, 25)], 5, enter=True)
    out.append(raw(t, "5c Line effect 25 again", native.effect_commands("line", 25))); t += 6
    out.append(show.blackout(t, "end: dark"))
    return show.build(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    built = cues()
    start = time.time()
    print(f"clock start epoch {start:.2f}")
    for c in built:
        print(f"{c.at:7.1f}s  {c.label}")
    if args.send:
        asyncio.run(perform(built, show.ShowClock(start), args.address, connect_lead=45.0))
        print("Survey done.")


if __name__ == "__main__":
    main()
