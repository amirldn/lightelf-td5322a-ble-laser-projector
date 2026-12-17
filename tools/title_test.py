"""Hiding the family title card ("Line", "Animation", "Merry Christmas").

Findings so far (on the wall, 2026-12-17):
  * the card shows when the projector changes built-in FAMILY (line -> animation ...), with or
    without the stop-picture command; switches inside one family and our own frames never show it;
  * hiding it behind 2 s of laser-off did NOT work ("Animation" still showed when output came back).
  * sending the effect twice while dark did NOT work either: the card plays once the light is back.
This round: dark -> enter the family -> immediately replace it with our own blank frame (so the
card never gets drawn) -> light back on (still blank) -> select the effect again, hoping the
projector now treats it as a same-family switch (which never shows the card).
The projector is in the LINE family when this starts (end of the previous round).

  1  -> animation 45 (tunnel)   family change line -> animation
  2  -> line 25 (rings)         family change animation -> line

  .venv/bin/python -u -m tools.title_test --send --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf import native, show
from lightelf.protocol import power_command
from shows.nye_countdown import words
from tools.countdown import perform

LABEL, LEAD = 2.0, 50.0
OFF, ON = power_command(False, cmd_new_type=False), power_command(True, cmd_new_type=False)


def raw(at: float, label: str, commands: list[str]) -> show.Cue:
    return show.Cue(at, show.BUILTIN, label, motion="raw", commands=commands)


def cues() -> list[show.Cue]:
    out, t = [], LEAD

    def label(n):
        nonlocal t
        out.append(show.frame(t, f"#{n}", words(str(n), "white", 200)))
        t += LABEL

    for n, family, index, name in ((1, "animation", 45, "tunnel"), (2, "line", 25, "rings")):
        label(n)
        effect = native.effect_commands(family, index, size=60, speed=60)
        out.append(raw(t, f"#{n} output off", [OFF])); t += 1.0
        out.append(raw(t, f"#{n} enter {family} (dark)", effect)); t += 0.9
        out.append(show.blackout(t, f"#{n} blank frame over the card")); t += 0.6
        out.append(raw(t, f"#{n} output on (blank)", [ON])); t += 1.2
        out.append(raw(t, f"#{n} {family} {index} {name} again", effect)); t += 5
    out.append(show.blackout(t, "end: dark"))
    return show.build(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    built = cues()
    for c in built:
        print(f"{c.at - LEAD:6.1f}s  {c.label}")
    if not args.send:
        return
    if not args.address:
        p.error("--send needs --address")
    asyncio.run(perform(built, show.ShowClock(time.time()), args.address, connect_lead=45.0))
    print("Title test done; the projector is dark.")


if __name__ == "__main__":
    main()
