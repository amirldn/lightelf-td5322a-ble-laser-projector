"""Program mode (mode 7): does it skip the family title cards? Plus a brightness A/B.

Program mode plays up to 20 stored "scenes" on the projector. Each scene is 13 DMX-style values
in the app's order - [0] shape, [1] graphic group, [2] colour, [3] colour flow, [4] size, [5] zoom,
[6] rotate, [7] h-flip, [8] v-flip, [9] h-move, [10] v-move, [11] wave, [12] draw-on - plus play
time x10. Groups are 25 apart (app convertPicIdxTo255, non-ILDA firmware): lines 0, arcs 25,
bright dots 50, dots 75, Christmas 100, Animation A 125, Animation B 150; shape = 5 x picture index
(10 x for the two dot groups). Colour 80 is the app's default.

On the wall:
  1  A-Knot at the current setting (R/G/B colour levels 40 %)
  2  same A-Knot after resetting to full output        -> was 2 brighter than 1?
  3  Program mode, 4 scenes x 4 s, looping for 20 s:
       lines #3 -> Animation A #2 -> arcs #5 -> Animation B #0
     -> any title card ("Line", "Animation", "Program"...) when it starts or between scenes?
     -> roughly what did each scene show?
The 40 % colour level is re-applied at the end (harmless if it has no effect).

  .venv/bin/python -u -m tools.program_test --send --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf import show
from lightelf.protocol import mode_command, pis_list_command
from shows.nye_countdown import logo, words
from shows.settings import LOGO_MARK
from tools.brightness import level_command, reset_command
from tools.countdown import perform

LEAD, LABEL = 50.0, 2.0
GROUP = {"lines": 0, "arcs": 25, "bright dots": 50, "dots": 75, "christmas": 100, "animation A": 125, "animation B": 150}
SCENE_SECONDS = 4.0


def scene(group: str, picture: int, seconds: float = SCENE_SECONDS) -> list[int]:
    step = 10 if group in ("bright dots", "dots") else 5
    values = [step * picture, GROUP[group], 80] + [0] * 10
    return values + [round(10 * seconds)]


SCENES = [("lines", 3), ("animation A", 2), ("arcs", 5), ("animation B", 0)]


def raw(at: float, label: str, commands: list[str]) -> show.Cue:
    return show.Cue(at, show.BUILTIN, label, motion="raw", commands=commands)


def cues() -> list[show.Cue]:
    knot = logo(LOGO_MARK, "cyan")
    out, t = [], LEAD

    def label(n):
        nonlocal t
        out.append(show.frame(t, f"#{n}", words(str(n), "white", 200)))
        t += LABEL

    label(1)
    out.append(show.frame(t, "#1 A-Knot at 40 % colour level", knot)); t += 5
    label(2)
    out.append(raw(t, "#2 reset to full output", [reset_command()])); t += 1
    out.append(show.frame(t, "#2 A-Knot at full output", knot)); t += 5
    label(3)
    program = pis_list_command([scene(g, i) for g, i in SCENES], cmd_new_type=False)
    out.append(raw(t, "#3 store 4 program scenes", [program])); t += 1.2
    out.append(raw(t, "#3 enter Program mode", [mode_command(mode="program")])); t += 20
    out.append(show.blackout(t, "end: dark")); t += 1
    out.append(raw(t, "re-apply 40 % colour level", [level_command(40)]))
    return show.build(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    built = cues()
    for c in built:
        print(f"{c.at - LEAD:6.1f}s  {c.label}  {c.commands[-1][:60] if c.kind != show.FRAME else ''}")
    if not args.send:
        return
    if not args.address:
        p.error("--send needs --address")
    asyncio.run(perform(built, show.ShowClock(time.time()), args.address, connect_lead=45.0))
    print("Program test done.")


if __name__ == "__main__":
    main()
