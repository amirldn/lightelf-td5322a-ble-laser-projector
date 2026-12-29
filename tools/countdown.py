"""NYE midnight countdown laser show: timeline, previews, rehearsal and the real thing.

  .venv/bin/python -u -m tools.countdown                         # dry run: timeline + previews/countdown/
  .venv/bin/python -u -m tools.countdown --simulate --rehearse 20 --from -15 --until 5
                                                                 # real-time run against a fake laser (no Bluetooth)
  .venv/bin/python -u -m tools.countdown --send --address <id> --rehearse 200
                                                                 # practice: midnight = now + 200 s
  .venv/bin/python -u -m tools.countdown --send --address <id> --rehearse 25 --from -15 --until 12
                                                                 # practice just the count + release
  .venv/bin/python -u -m tools.countdown --send --address <id>   # THE SHOW: lands on the next local 00:00:00

Without --rehearse, midnight is the next local 00:00:00 from the Mac's clock (checked
against time.apple.com when possible). The connection opens --connect-lead seconds
before the first cue and stays open for the whole show; if it drops, the tool
reconnects and carries on from the next cue that can still land on time.
"""

from __future__ import annotations

import argparse
import asyncio
import datetime as dt
import re
import subprocess
import time
from pathlib import Path

from lightelf import art, sheet, show
from lightelf.client import COMMAND_GAP_SECONDS, DEFAULT_WRITE_DELAY
from shows import nye_countdown

ROOT = Path(__file__).resolve().parent.parent
PREVIEW_DIR = ROOT / "previews" / "countdown"


# --- timeline + previews --------------------------------------------------------

def print_timeline(cues: list[show.Cue], midnight: float) -> None:
    print(f"{'cue':>3}  {'lands':>9}  {'clock':>12}  {'kind':8} {'pts':>4} {'bytes':>5} {'tx s':>5} "
          f"{'send at':>9} {'slack':>6}  label  [motion]")
    for n, cue in enumerate(cues, 1):
        clock = dt.datetime.fromtimestamp(midnight + cue.at).strftime("%H:%M:%S.%f")[:-4]
        pts = "" if cue.points is None else len(cue.points)
        slack = "" if cue.slack is None else f"{cue.slack:.2f}"
        print(f"{n:3}  {show.when(cue.at):>9}  {clock:>12}  {cue.kind:8} {pts:>4} {cue.nbytes:5} "
              f"{cue.seconds:5.2f} {show.when(cue.send_start):>9} {slack:>6}  {cue.label}  [{cue.motion}]")
    tight = min((c for c in cues if c.slack is not None), key=lambda c: c.slack)
    frames = [c for c in cues if c.points]
    print(f"\n{len(cues)} cues, {show.when(cues[0].send_start)} to {show.when(cues[-1].at)} "
          f"({cues[-1].at - cues[0].send_start:.0f} s). Tightest slack {tight.slack:.2f} s before "
          f"{show.when(tight.at)} {tight.label!r}. Largest frame {max((len(c.points) for c in frames), default=0)} points, "
          f"max |coord| {max((art.frame_bounds(c.points) for c in frames), default=0)}.")


def write_previews(cues: list[show.Cue]) -> Path:
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    for old in PREVIEW_DIR.glob("*.png"):
        old.unlink()
    return sheet.contact_sheet(cues, PREVIEW_DIR / "contact-sheet.png", frames_dir=PREVIEW_DIR)


# --- clock ----------------------------------------------------------------------

def next_local_midnight() -> float:
    tomorrow = dt.date.today() + dt.timedelta(days=1)
    return dt.datetime.combine(tomorrow, dt.time(0, 0, 0)).timestamp()


def check_clock(say=print) -> None:
    """Report the Mac's offset from time.apple.com (no root needed; nothing is changed). say: where to report it
    (the night passes its log, so the result reaches the log file and the phone)."""
    try:
        out = subprocess.run(["sntp", "-t", "3", "time.apple.com"], capture_output=True, text=True, timeout=10).stdout
        offset = float(re.search(r"([+-]\d+\.\d+) \+/-", out).group(1))
    except Exception:
        say("WARNING: could not check the clock against time.apple.com; trusting the Mac's clock. "
            "Make sure 'Set time automatically' is on in System Settings > General > Date & Time.")
        return
    flag = "OK" if abs(offset) < 0.1 else "WARNING: Mac clock is off; midnight will be off by this much"
    say(f"clock    offset vs time.apple.com: {offset:+.3f} s  ({flag})")


# --- playback -------------------------------------------------------------------

class FakeLaser:
    """Mimics LaserClient.send() pacing exactly, without Bluetooth."""

    def __init__(self) -> None:
        self._last_send_end = 0.0

    async def send(self, hex_command: str) -> None:
        wait = self._last_send_end + COMMAND_GAP_SECONDS - time.monotonic()
        if wait > 0:
            await asyncio.sleep(wait)
        for _ in range(-(-len(hex_command) // 2 // 20)):
            await asyncio.sleep(DEFAULT_WRITE_DELAY)
        self._last_send_end = time.monotonic()


async def perform(cues: list[show.Cue], clock: show.ShowClock, address: str | None, connect_lead: float) -> None:
    connect_at = cues[0].send_start - connect_lead
    if clock.now() < connect_at:
        print(f"Waiting; connecting at {show.when(connect_at)} ({connect_at - clock.now():.0f} s from now). Ctrl-C to abort.")
        await clock.sleep_until(connect_at)
    clock.resync()  # last wall-clock read; from here on only the monotonic clock is used
    if address is None:
        print("SIMULATION: fake laser, nothing is sent.")
        await show.play(FakeLaser(), cues, clock)
        return

    from lightelf import overhead
    from lightelf.client import LaserClient
    from lightelf.protocol import power_command

    while clock.now() < cues[-1].at:
        try:
            async with LaserClient(address) as laser:
                if laser.profile_name != "ff00":
                    raise SystemExit(f"{address} is not the laser (profile={laser.profile_name})")
                reply = await laser.unlock()
                if reply.device_type != 0:
                    raise SystemExit(f"device_type={reply.device_type}: only type 0 supported")
                await laser.send(power_command(True, cmd_new_type=False))
                print(f"Connected and unlocked at {show.when(clock.now())}.", flush=True)
                await show.play(overhead.Guarded(laser), cues, clock)
                return
        except Exception as error:  # a dropped link must not end the show
            print(f"{show.when(clock.now())}  connection problem: {error!r}; reconnecting...", flush=True)
            await asyncio.sleep(1.0)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--rehearse", type=float, metavar="SECONDS", help="midnight = now + SECONDS (practice)")
    p.add_argument("--from", dest="start", type=float, help="only cues landing at/after this T offset (e.g. -15)")
    p.add_argument("--until", type=float, help="only cues landing at/before this T offset")
    p.add_argument("--simulate", action="store_true", help="run in real time against a fake laser (no Bluetooth)")
    p.add_argument("--send", action="store_true", help="really connect and perform")
    p.add_argument("--address", help="laser address from tools.probe (needed with --send)")
    p.add_argument("--connect-lead", type=float, default=45.0, help="connect this many seconds before the first cue")
    p.add_argument("--draw-mode-switch", action="store_true",
                   help="send a draw-mode command before frames that follow a built-in effect "
                        "(only if frames fail to replace a running built-in)")
    p.add_argument("--no-previews", action="store_true")
    args = p.parse_args()

    selected = [c for c in nye_countdown.cues()
                if (args.start is None or c.at >= args.start) and (args.until is None or c.at <= args.until)]
    if selected:   # a part-show may open on a chained Program list: give it its mode switch back
        selected[0].commands = show.standalone(selected[0])
    try:
        cues = show.build(selected, draw_mode_switch=args.draw_mode_switch)
    except show.ShowError as error:
        raise SystemExit(str(error))

    if args.rehearse is not None:
        midnight = time.time() + args.rehearse
        print(f"REHEARSAL: midnight = {dt.datetime.fromtimestamp(midnight):%H:%M:%S} (now + {args.rehearse:g} s)\n")
    else:
        midnight = next_local_midnight()
        print(f"Midnight = {dt.datetime.fromtimestamp(midnight):%Y-%m-%d %H:%M:%S} local\n")
    print_timeline(cues, midnight)
    if not args.no_previews:
        print(f"Previews + contact sheet: {write_previews(cues)}")

    if not (args.send or args.simulate):
        print("\nDry run only. Add --simulate (fake laser) or --send --address <id> to perform.")
        return
    if args.send and not args.address:
        p.error("--send needs --address")
    if args.rehearse is None:
        check_clock()
    clock = show.ShowClock(midnight)
    try:
        asyncio.run(perform(cues, clock, args.address if args.send else None, args.connect_lead))
    except KeyboardInterrupt:
        print("\nStopped. The current look stays on the projector.")
        return
    print("Show complete; the last look keeps running.")


if __name__ == "__main__":
    main()
