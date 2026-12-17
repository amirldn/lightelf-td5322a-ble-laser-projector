"""One short on-laser check (~2.5 min after connecting): dimming, title-card flashes, new motions.

Each part starts with its number on the wall.

  1   cyan A-Knot at the current output (baseline)
  2   same A-Knot after the dim setting (R/G/B at LEVEL %) - is 2 dimmer than 1?
      (the dim setting then stays on for the rest of the test and afterwards)
  3-6 built-in switches: rings -> hexagon tunnel -> seven-point star, 4 s each
      3 and 5 switch the current way (stop-picture command first)
      4 and 6 switch the way the official app does (no stop-picture command)
      -> note any number where a "Line"/"Animation" title card flashes
  7   A-Knot, 2D rotation        (cnf6 = 160)
  8   A-Knot, scale pulse        (cnf5 = 150)
  9   A-Knot, auto draw-on       (cnf12 = 140)
  10  A-Knot, grow then shrink   (cnf12 = 200)
      -> for 7-10 say what it actually did (or "nothing")

  .venv/bin/python -u -m tools.quick_test --send --address <id>
"""

from __future__ import annotations

import argparse
import asyncio
import time

from lightelf import native, show
from shows.nye_countdown import logo, words
from shows.settings import LOGO_MARK
from tools.brightness import level_command
from tools.countdown import perform

LEVEL = 40
LABEL, LEAD = 2.0, 50.0


def settings_cue(at: float, label: str, command: str) -> show.Cue:
    return show.Cue(at, show.BUILTIN, label, motion="settings", commands=[command])


def cues() -> list[show.Cue]:
    knot = logo(LOGO_MARK, "cyan")
    out, t = [], LEAD

    def label(n):
        nonlocal t
        out.append(show.frame(t, f"#{n}", words(str(n), "white", 200)))
        t += LABEL

    label(1)
    out.append(show.frame(t, "#1 A-Knot, current output", knot)); t += 5
    label(2)
    out.append(settings_cue(t, f"#2 dim to {LEVEL} %", level_command(LEVEL))); t += 1
    out.append(show.frame(t, "#2 A-Knot after dimming", knot)); t += 5
    for n in (3, 4, 5, 6):
        clear = n % 2 == 1
        label(n)
        for family, index in (("line", 25), ("animation", 45), ("line", 46)):
            cue = show.builtin(t, f"#{n} {family} {index} ({'with' if clear else 'no'} stop-picture)", family, index)
            cue.commands = native.effect_commands(family, index, size=60, speed=60, clear_playback=clear)
            out.append(cue); t += 4
    for n, motion, what in ((7, {6: 160}, "2D rotation"), (8, {5: 150}, "scale pulse"),
                            (9, {12: 140}, "auto draw-on"), (10, {12: 200}, "grow then shrink")):
        label(n)
        out.append(show.frame(t, f"#{n} A-Knot, {what}", knot, motion)); t += 7
    out.append(show.blackout(t, "end: dark"))
    return show.build(out)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--send", action="store_true")
    p.add_argument("--address")
    args = p.parse_args()
    built = cues()
    print(f"{len(built)} cues, {(built[-1].at - LEAD) / 60:.1f} min after connecting")
    if not args.send:
        for c in built:
            print(f"{c.at - LEAD:6.1f}s  {c.label}")
        return
    if not args.address:
        p.error("--send needs --address")
    asyncio.run(perform(built, show.ShowClock(time.time()), args.address, connect_lead=45.0))
    print(f"Quick test done. Output stays at {LEVEL} % (undo: python -m tools.brightness --address <id> --reset).")


if __name__ == "__main__":
    main()
