"""Is this Mac ready for the night? Start-NYE.command runs this first. It only looks: it changes nothing, plays
nothing and doesn't touch the projector.

  .venv/bin/python -m tools.preflight      # exit code 0: all good, 1: something to look at
"""

from __future__ import annotations

import json
import re
import subprocess
from types import SimpleNamespace

QUIET = 25      # below this volume (0-100) something was probably turned down and forgotten


def _run(*command) -> str:
    return subprocess.run(command, capture_output=True, text=True, timeout=15, check=True).stdout


def bluetooth():
    import CoreBluetooth as bt
    from shows import settings

    if not settings.LASER_ADDRESS:
        return "LASER_ADDRESS is not set in shows/settings_local.py", None
    if bt.CBManager.authorization() in (bt.CBManagerAuthorizationDenied, bt.CBManagerAuthorizationRestricted):
        return "This terminal may not use Bluetooth: System Settings > Privacy & Security > Bluetooth", None
    return None, "Bluetooth allowed"


def power():
    from tools.night import on_battery

    return ("The Mac is on battery. Plug the charger in", None) if on_battery() else (None, "On mains power")


def output_problem(devices: list[dict]) -> tuple[str | None, str | None]:
    """The default sound output, from system_profiler's list. The timing is set for the wired amp."""
    device = next((d for d in devices if d.get("coreaudio_default_audio_output_device") == "spaudio_yes"), None)
    if device is None:
        return "No sound output found", None
    name, transport = device.get("_name", "?"), device.get("coreaudio_device_transport", "")
    if "Speakers" in name and transport.endswith("builtin"):
        return f"Sound goes to the {name}, not the amp. Plug the amp in", None
    if "bluetooth" in transport or "airplay" in transport:
        return f"Sound goes to {name} wirelessly, which is late. The timing is set for the wired amp", None
    if transport.endswith("virtual"):
        return f"Sound goes to {name}, which is not a real speaker", None
    return None, f"Sound goes to {name}"


def output():
    return output_problem(json.loads(_run("system_profiler", "SPAudioDataType", "-json"))["SPAudioDataType"][0]["_items"])


def volume_problem(text: str) -> tuple[str | None, str | None]:
    """From AppleScript's `get volume settings`."""
    if "output muted:true" in text:
        return "The Mac is muted", None
    level = re.search(r"output volume:(\d+)", text)
    if level is None:            # some outputs have no volume of their own: the amp sets it
        return None, "Volume is set on the output itself"
    if int(level[1]) < QUIET:
        return f"The Mac's volume is only {level[1]}%", None
    return None, f"Mac volume {level[1]}%"


def volume():
    return volume_problem(_run("osascript", "-e", "get volume settings"))


def spotify():
    from lightelf.spotify import SpotifyApp

    app = SpotifyApp()
    state = app.read()           # on a new terminal macOS asks here whether it may control Spotify, not at 22:30
    if state.status == "not running":
        return "Spotify is not open on this Mac", None
    if state.status.startswith("error"):
        return f"Spotify can't be read ({state.status})", None
    level = int(_run("osascript", "-e", 'tell application "Spotify" to return sound volume'))
    if level < QUIET:            # the MP3 follows it
        return f"Spotify's own volume is only {level}%, and the countdown music will match it", None
    return None, f"Spotify {state.status}, volume {level}%"


def countdown_music():
    from lightelf.nye_audio import firefly_context, load_local
    from tools.night import countdown_source

    args = SimpleNamespace(send=True, spotify=True, plan="shows.night", simulate=False, play=None, nye_audio=None,
                           rehearse=None, at=None)
    if countdown_source(args) == "off":
        return "The countdown music is switched off (NYE_AUDIO in shows/settings_local.py)", None
    length = load_local().duration()
    firefly_context()
    return None, f"Eagle Rock ready ({length:.0f} s), Firefly after it"


CHECKS = (bluetooth, power, output, volume, spotify, countdown_music)


def main(checks=CHECKS) -> int:
    problems = 0
    for check in checks:
        try:
            problem, fine = check()
        except Exception as error:      # a check that can't run is something to look at, never a crash
            problem, fine = f"Could not check {check.__name__.replace('_', ' ')} ({error})", None
        problems += problem is not None
        print(f"  !!  {problem}" if problem else f"  ok  {fine}", flush=True)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
