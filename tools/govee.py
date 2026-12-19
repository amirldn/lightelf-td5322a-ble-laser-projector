"""Switch the party room's Govee lights off and back on over Bluetooth (the night runs this; so can you).

  .venv/bin/python -u -m tools.govee status    # read every light, change nothing
  .venv/bin/python -u -m tools.govee off       # record each light's state, then switch them off (music box first)
  .venv/bin/python -u -m tools.govee on        # switch back on what was lit (music box last: 2-3 min to re-sync)
  .venv/bin/python -u -m tools.govee scan      # re-learn the lights' Bluetooth ids (if one was re-paired)

Which lights: GOVEE_LIGHTS (Bluetooth name -> label) and GOVEE_MUSIC_BOX in shows/settings_local.py. Run it from a
Terminal tab: macOS gives Bluetooth to the terminal app.
"""
from __future__ import annotations

import argparse
import asyncio
import sys

from lightelf import govee
from shows import settings


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", choices=["status", "off", "on", "scan"])
    args = p.parse_args()
    lights: dict[str, str] = dict(getattr(settings, "GOVEE_LIGHTS", {}) or {})
    box = getattr(settings, "GOVEE_MUSIC_BOX", None)
    box_lights = tuple(getattr(settings, "GOVEE_MUSIC_BOX_LIGHTS", ()) or ())
    if not lights:
        sys.exit("No Govee lights: set GOVEE_LIGHTS in shows/settings_local.py")

    def log(line: str) -> None:
        print(line, flush=True)

    if args.action == "scan":
        found = asyncio.run(govee.scan(list(lights)))
        for name, label in lights.items():
            log(f"{label}: {'found' if name in found else 'NOT heard'}")
        log(f"done: {len(found)} of {len(lights)} heard")
        return
    work = {"status": lambda: govee.status(lights, box, log),
            "off": lambda: govee.switch_off(lights, box, log, box_lights),
            "on": lambda: govee.switch_on(lights, box, log)}[args.action]
    asyncio.run(work())


if __name__ == "__main__":
    main()
