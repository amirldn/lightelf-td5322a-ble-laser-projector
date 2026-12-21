"""All-night laser set list (21:30 -> 05:00): dry run, simulation, rehearsal and the real night.

  .venv/bin/python -u -m tools.night                          # dry run: timeline CSV, energy strip, phase sheets
  .venv/bin/python -u -m tools.night --simulate --speed 60    # watch the night at 60x on a fake laser (keys work)
  .venv/bin/python -u -m tools.night --simulate --speed 10 --at 23:50     # just the run-in to midnight
  .venv/bin/python -u -m tools.night --send --address <id> --at 23:50     # REHEARSAL on the laser: now = 23:50
  .venv/bin/python -u -m tools.night --send --address <id> --rehearse 600 # rehearsal: midnight = now + 600 s
  .venv/bin/python -u -m tools.night --send --address <id>    # THE NIGHT: plan's EVENT_MIDNIGHT, real clock

Follow the music (song shows play while Spotify on this Mac plays their track; the countdown still wins):
  .venv/bin/python -u -m tools.night --send --address <id> --spotify            # the night, following Spotify
  .venv/bin/python -u -m tools.night --simulate --speed 1 --spotify --at 22:30  # fake laser, real Spotify: try it
  .venv/bin/python -u -m tools.night --simulate --speed 1 --play run --at 22:30 # fake laser AND fake Spotify
  --audio-latency 0.2 if the sound reaches the room later than Spotify's position (Bluetooth speakers).

Operator keys while running (type, then Enter):
  n next · h hold · b go big · m TEXT message · p pause (dark) · r resume · ! panic (power off)
  e 1-5|auto energy · f haze|shapes|logo|auto focus · s SCENE play a scene · sig on|off signage
  music on|off follow Spotify · lat SECONDS audio latency
Inside a lock window (the countdown) only ! and r are accepted.

The phone console (tools/console.py): add --console to see and steer all of this from Safari on your phone,
and to ask Claude for changes. The night prints the address to open.

--plan picks the plan module (default shows.night; tests.stub_plan is a stand-in).
Nothing here touches Bluetooth unless --send is given.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import datetime as dt
import fcntl
import importlib
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

from lightelf import live, sheet, show
from shows import settings

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "previews" / "night"
LOG_DIR = ROOT / "logs"


def load_plan(module_name: str):
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as error:
        if module_name != "shows.night" or error.name != "shows.night":
            raise
        print("shows/night.py does not exist yet: using the STUB plan (tests.stub_plan).\n")
        module = importlib.import_module("tests.stub_plan")
    plan_class = getattr(module, "NightPlan", None) or getattr(module, "StubPlan")
    return module, plan_class


def offset_of(hhmm: str) -> float:
    """'23:50' -> -600; '01:30' -> 5400 (times before noon count as after midnight)."""
    hours, minutes = (int(x) for x in hhmm.split(":"))
    seconds = hours * 3600 + minutes * 60
    return seconds - 86400 if hours >= 12 else seconds


# --- dry-run outputs --------------------------------------------------------------

def write_csv(timeline: list[live.Sent], midnight_epoch: float, path: Path) -> None:
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["clock", "T", "source", "phase", "kind", "key", "label", "motion", "energy",
                    "points", "bytes", "tx_s", "hold_s", "late_s"])
        for s in timeline:
            c = s.cue
            w.writerow([dt.datetime.fromtimestamp(midnight_epoch + s.t).strftime("%H:%M:%S"), show.when(s.t),
                        s.source, s.phase, c.kind, c.key, c.label, c.motion, c.energy or "",
                        "" if c.points is None else len(c.points), c.nbytes, f"{c.seconds:.2f}",
                        "" if c.hard else f"{c.hold:.1f}", f"{s.late:+.2f}" if c.hard else ""])


def energy_strip(timeline: list[live.Sent], plan, locks, start: float, end: float, midnight_epoch: float,
                 path: Path) -> None:
    """Energy (1-5) over the night, phase bands, hard cues as ticks, lock windows in red."""
    from PIL import Image, ImageDraw, ImageFont

    width, height, left, top, plot_h = 2400, 420, 60, 40, 280
    img = Image.new("RGB", (width, height), (10, 10, 16))
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default(size=13)
    span = end - start

    def x(t):
        return left + (t - start) / span * (width - left - 20)

    def y(e):
        return top + plot_h - (e / 5) * plot_h

    band_colours = [(30, 30, 46), (24, 36, 30)]
    t, n, last = start, 0, None
    while t < end:  # phase bands, sampled every minute
        phase = plan.phase_at(t)
        name = getattr(phase, "name", "-") if phase else "-"
        if name != last:
            d.text((x(t) + 4, top + plot_h + 8 + (n % 2) * 16), name, fill=(200, 200, 210), font=font)
            last, n = name, n + 1
        d.rectangle([x(t), top, x(t + 60), top + plot_h], fill=band_colours[n % 2])
        t += 60
    for a, b in locks:
        d.rectangle([x(a), top, max(x(b), x(a) + 2), top + plot_h], fill=(110, 20, 30))
    for e in range(1, 6):
        d.line([left, y(e), width - 20, y(e)], fill=(50, 50, 64))
        d.text((20, y(e) - 7), str(e), fill=(150, 150, 160), font=font)
    hour = start - start % 3600 + 3600
    while hour < end:
        d.line([x(hour), top + plot_h, x(hour), top + plot_h + 4], fill=(150, 150, 160))
        label = dt.datetime.fromtimestamp(midnight_epoch + hour).strftime("%H:%M")
        d.text((x(hour) - 16, top + plot_h + 44), label, fill=(150, 150, 160), font=font)
        hour += 3600
    points = [(x(s.t), y(s.cue.energy)) for s in timeline if s.source == "soft" and s.cue.energy]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        d.line([x1, y1, x2, y1], fill=(255, 200, 60), width=2)
        d.line([x2, y1, x2, y2], fill=(140, 110, 40), width=1)
    for s in timeline:
        if s.source == "hard":
            d.line([x(s.t), top, x(s.t), top + 10], fill=(80, 220, 255), width=1)
        elif s.source == "override":
            d.line([x(s.t), top, x(s.t), top + plot_h], fill=(255, 80, 255), width=1)
    d.text((left, 10), "energy of soft cues (yellow) · hard cues (cyan ticks) · lock windows (red)",
           fill=(220, 220, 230), font=font)
    img.save(path)


def phase_sheets(timeline: list[live.Sent], out_dir: Path, per_sheet: int = 48) -> list[Path]:
    """One contact sheet per phase: each distinct look once, in first-appearance order."""
    by_phase: dict[str, list[live.Sent]] = {}
    for s in timeline:
        seen = by_phase.setdefault(s.phase or "no-phase", [])
        if all(x.cue.key != s.cue.key for x in seen) and len(seen) < per_sheet:
            seen.append(s)
    paths = []
    for phase, items in by_phase.items():
        captions = [f"{show.when(s.t)} {s.source[0].upper()} {s.cue.label}" for s in items]
        paths.append(sheet.contact_sheet([s.cue for s in items], out_dir / f"phase-{sheet.slug(phase)}.png",
                                         captions=captions))
    return paths


# --- modes ------------------------------------------------------------------------

def dry_run(args, module, plan_class) -> None:
    midnight_epoch = module.EVENT_MIDNIGHT.timestamp()
    plan = plan_class()
    start = offset_of(args.at) if args.at else plan_start(plan)
    clock = live.VirtualClock(start, midnight_epoch)
    link = live.SimLink(clock, connect_seconds=0.0)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    log_lines: list[str] = []
    runner = live.LiveRunner(plan, clock, link, log=log_lines.append, draw_mode_switch=args.draw_mode_switch)
    timeline = asyncio.run(runner.run())

    (OUT_DIR / "night-log.txt").write_text("\n".join(log_lines) + "\n")
    write_csv(timeline, midnight_epoch, OUT_DIR / "timeline.csv")
    energy_strip(timeline, plan, runner.locks, start, runner.end, midnight_epoch, OUT_DIR / "energy-strip.png")
    sheets = [] if args.no_previews else phase_sheets(timeline, OUT_DIR)

    hard = [s for s in timeline if s.source == "hard"]
    soft = [s for s in timeline if s.source == "soft"]
    yields = sum("yields to the next hard" in line for line in log_lines)
    late = max((abs(s.late) for s in hard), default=0.0)
    print(f"Night {dt.datetime.fromtimestamp(midnight_epoch + start):%a %H:%M} -> "
          f"{dt.datetime.fromtimestamp(midnight_epoch + runner.end):%a %H:%M}: "
          f"{len(timeline)} cues sent ({len(hard)} hard of {len(runner.hard)}, {len(soft)} soft), "
          f"{len(set(s.cue.key for s in soft))} distinct soft looks, {yields} soft yields, "
          f"worst hard-cue timing {late:.3f} s, lock windows {[(show.when(a), show.when(b)) for a, b in runner.locks]}.")
    skipped = [line for line in log_lines if "SKIPPED" in line or "WARNING:" in line or "!!!!!" in line]
    for line in skipped[:20]:
        print("  " + line)
    print(f"Timeline: {OUT_DIR / 'timeline.csv'}\nLog:      {OUT_DIR / 'night-log.txt'}\n"
          f"Energy:   {OUT_DIR / 'energy-strip.png'}")
    for path in sheets:
        print(f"Sheet:    {path}")


def plan_start(plan) -> float:
    hard = plan.hard_cues()
    return min(c.at for c in hard) - 60 if hard else -6 * 3600


def start_operator_thread(loop: asyncio.AbstractEventLoop, runner: live.LiveRunner) -> None:
    def read():
        for line in sys.stdin:
            loop.call_soon_threadsafe(runner.submit, line)

    threading.Thread(target=read, daemon=True).start()


async def simulate(args, module, plan_class) -> None:
    resume = take_resume()
    midnight_epoch = module.EVENT_MIDNIGHT.timestamp()
    plan = plan_class()
    start = resume["t"] if resume else offset_of(args.at) if args.at else plan_start(plan)
    clock = live.VirtualClock(start, midnight_epoch, speed=args.speed)
    link = live.SimLink(clock, connect_seconds=1.0)
    runner = live.LiveRunner(plan, clock, link, log=lambda m: print(m, flush=True),
                             draw_mode_switch=args.draw_mode_switch, music=music_layer(args, clock, print, module))
    print(f"SIMULATION at {args.speed:g}x from {args.at or 'the start'}: fake laser, nothing is sent.")
    start_operator_thread(asyncio.get_running_loop(), runner)
    start_govee(args, runner, real=args.govee == "on")
    start_console(args, runner, print, resume)
    await runner.run()


async def perform(args, module, plan_class) -> None:
    from tools.countdown import check_clock

    resume = take_resume()
    if resume:
        midnight_epoch = resume["midnight_epoch"]   # restarted by the console: the same night, the same midnight
    elif args.rehearse is not None:
        midnight_epoch = time.time() + args.rehearse
    elif args.at:
        midnight_epoch = time.time() - offset_of(args.at)
    else:
        midnight_epoch = module.EVENT_MIDNIGHT.timestamp()
    mode = "REHEARSAL" if (args.rehearse is not None or args.at) else "THE NIGHT"
    LOG_DIR.mkdir(exist_ok=True)
    log_path = LOG_DIR / f"night-{dt.datetime.now():%Y%m%d-%H%M%S}.log"
    log_file = log_path.open("a", buffering=1)

    def log(message: str) -> None:
        print(message, flush=True)
        log_file.write(message + "\n")

    preroll = args.countdown_only and args.at and args.rehearse is None and not resume
    if not preroll:
        log(f"{mode}: midnight = {dt.datetime.fromtimestamp(midnight_epoch):%Y-%m-%d %H:%M:%S}; log {log_path}")
    CRASH["log"] = log
    CRASH["snapshot"] = lambda: {"midnight_epoch": midnight_epoch, "t": time.time() - midnight_epoch,
                                 "settings": (resume or {}).get("settings", {})}
    keep_awake()
    if mode == "THE NIGHT" and not resume:   # a relaunch (maybe mid-countdown) doesn't wait on a time server
        check_clock(log)

    async def pre_lock_check():
        if mode == "THE NIGHT":
            await asyncio.to_thread(check_clock, log)

    clock = show.ShowClock(midnight_epoch)
    plan = plan_class()
    songs_at = None if args.countdown_only else songs_wait(plan, clock.now())
    runner = live.LiveRunner(plan, clock, live.BleLink(args.address), log=log,
                             draw_mode_switch=args.draw_mode_switch, pre_lock_check=pre_lock_check,
                             music=music_layer(args, clock, log, module, later=songs_at is not None))
    songs_task = None
    if songs_at is not None and runner.music is not None:
        log(f"music: starting in the countdown, so the song shows are built after it, at {show.when(songs_at)}")
        songs_task = asyncio.create_task(songs_after_countdown(runner, songs_at, args, log))
    if args.countdown_only:
        if preroll:
            # The library takes several seconds to build. Allow another five seconds for
            # BLE unlock and the first frame. Never shift a real deadline or a resumed run.
            midnight_epoch = time.time() - offset_of(args.at) + 5.0
            clock.midnight_epoch = midnight_epoch
            clock.resync()
            log(f"REHEARSAL: midnight = {dt.datetime.fromtimestamp(midnight_epoch):%Y-%m-%d %H:%M:%S}; "
                f"log {log_path} (5 s to connect before {args.at})")
        runner.end = module.COUNTDOWN_END  # finish via the normal power-off path
        log(f"Rehearsal will switch off the projector at {show.when(runner.end)}.")
    runner.panicked = bool((resume or {}).get("panicked"))   # a relaunch after a crash keeps the laser off
    start_operator_thread(asyncio.get_running_loop(), runner)
    start_govee(args, runner, real=args.govee != "off")
    console = start_console(args, runner, log, resume)
    CRASH["snapshot"] = lambda: {"midnight_epoch": midnight_epoch, "t": clock.now(), "panicked": runner.panicked,
                                 "settings": dict(console.settings) if console else (resume or {}).get("settings", {})}
    power = asyncio.get_running_loop().create_task(watch_power(log))
    audio = None
    source = countdown_source(args)
    if source != "off":
        from lightelf.nye_audio import PLAYLIST, handover
        audio = asyncio.create_task(handover(clock, source, lambda: runner.music.latency, log, playlist=PLAYLIST,
                                             saved_volume=LOG_DIR / "nye-volume"))
    elif mode == "THE NIGHT" and settings.NYE_AUDIO != "off" and args.nye_audio != "off":
        log("!!!!! NO COUNTDOWN MUSIC AND NO SONG SHOWS: --spotify is missing. Stop this and use Start-NYE.command.")
    try:
        await runner.run()
        # A normal rehearsal powers the laser off before the ten-second gap ends.
        # Let the one-shot audio task finish without extending the projector run.
        if args.countdown_only and audio is not None and not audio.done() and not runner.panicked:
            log("Rehearsal visuals finished. Waiting for the Spotify handover.")
            await audio
    finally:
        power.cancel()
        if songs_task is not None:
            songs_task.cancel()
        if audio is not None:
            audio.cancel()
            await asyncio.gather(audio, return_exceptions=True)
        await runner.link.close()


CRASH: dict = {"started": time.monotonic()}   # perform() keeps here what a relaunch after a crash needs
CRASHES_ENV = "LASER_NIGHT_CRASHES"
CRASH_QUIET = 600.0     # running this long before a crash: count it as the first in a row again
CRASH_NEAR_MIDNIGHT = (-660.0, 270.0)   # crashing here: never wait longer than the first time


def claim_the_laser():
    """One live runner at a time: two would fight over the projector and play the countdown music twice. The claim
    ends with this process, however it ends (a restart in place included), so it can never be left behind."""
    try:
        LOG_DIR.mkdir(exist_ok=True)
        handle = (LOG_DIR / "night.lock").open("a")
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        raise SystemExit("The laser is already being run from another window. Use that one, or stop it there first.")
    except OSError as error:                       # a precaution that can't be taken must not stop the night
        print(f"WARNING: could not check for a second copy ({error}).")
        return None
    return handle


def songs_wait(plan, now: float) -> float | None:
    """Building every song show takes several seconds. Starting in the countdown (after a crash, say), when they can't
    play anyway, leave them until its last look has landed. None: build them first, as usual."""
    window = next((w for w in plan.lock_windows() if w[0] - 30 <= now < w[1]), None)
    if window is None:
        return None
    return max([c.at for c in plan.hard_cues() if c.at < window[1]], default=window[1]) + 1


async def songs_after_countdown(runner: live.LiveRunner, at: float, args, log) -> None:
    await runner.clock.sleep_until(at)
    try:
        library = await asyncio.to_thread(song_library, args, log)
    except Exception as error:
        log(f"WARNING: could not build the song shows ({error!r}). The night's fill plays instead.")
        return
    runner.music.find_show = library.find
    runner.music.next_poll = runner.clock.now()
    runner.submit("")                    # wake the loop: a song may be playing already


def relaunch_after_crash(error: BaseException) -> None:
    """The night must not stay dead: log what happened, wait a moment (longer after each crash in a row, at most
    30 s) and start again in this same process (so macOS's Bluetooth permission and caffeinate hold), where it
    was: the same midnight, the operator's settings, panic still on if it was. It picks up at the right cue."""
    import traceback

    log = CRASH.get("log", print)
    for line in traceback.format_exception(error):
        for part in line.rstrip().splitlines():
            log(part)
    restarts = 1 if time.monotonic() - CRASH["started"] > CRASH_QUIET else int(os.environ.get(CRASHES_ENV, "0")) + 1
    state = CRASH["snapshot"]() if "snapshot" in CRASH else None
    near = state is not None and CRASH_NEAR_MIDNIGHT[0] <= state["t"] <= CRASH_NEAR_MIDNIGHT[1]
    delay = 2 if near else min(2 ** restarts, 30)
    log(f"!!!!! THE NIGHT CRASHED ({error!r}). Starting it again in {delay} s where it was (crash {restarts} in a row).")
    time.sleep(delay)
    os.environ[CRASHES_ENV] = str(restarts)
    if state:
        os.environ[RESUME_ENV] = json.dumps(state)
    sys.stdout.flush()
    os.execv(sys.executable, [sys.executable, "-u", "-m", "tools.night", *sys.argv[1:]])


def start_govee(args, runner: live.LiveRunner, real: bool) -> None:
    """The room's Govee lights (GOVEE_LIGHTS in shows/settings_local.py): `govee off|on` from the terminal or the
    phone, and off just before the countdown's lock window, on again just after it. A simulation only says what it
    would do, unless --govee on."""
    lights = getattr(settings, "GOVEE_LIGHTS", None)
    if not lights:
        return
    if args.govee == "off" or (args.govee is None and not settings.GOVEE_AUTO):
        runner.log("govee    disabled, room lights stay under app control")
        return

    from lightelf import govee
    runner.govee = govee.GoveeSwitch(runner.log, count=len(lights), dry=not real)
    countdown = next((w for w in runner.locks if w[0] <= 0 <= w[1]), None)
    if countdown is not None:
        runner.govee.around(countdown)
        task = asyncio.get_running_loop().create_task(runner.govee.schedule(runner.clock))
        runner.govee.schedule_task = task          # keep a reference: the loop holds tasks only weakly
    mode = "real lights" if real else "simulated, no light is touched"
    when = (f", off at {show.when(runner.govee.off_at)} and on at {show.when(runner.govee.on_at)}"
            if countdown is not None else "")
    runner.log(f"govee    {len(lights)} Govee lights ({mode}){when}")


RESUME_ENV = "LASER_NIGHT_RESUME"


def take_resume() -> dict | None:
    """After the console's Apply changes: where the night was (its midnight, its show time) and the operator settings."""
    raw = os.environ.pop(RESUME_ENV, None)
    return json.loads(raw) if raw else None


def start_console(args, runner: live.LiveRunner, log, resume: dict | None) -> None:
    """--console: the phone console on a thread (tools/console.py). It can restart this night in place to apply code
    changes: the same process (so macOS's Bluetooth permission holds), the same midnight, the same settings."""
    if args.console is None:
        return None
    from tools import console

    loop = asyncio.get_running_loop()
    settings = (resume or {}).get("settings", {})
    runner.restore_settings(settings.values())   # the operator's settings, put back after a restart

    async def restart(current: dict) -> None:
        state = {"midnight_epoch": runner.clock.midnight_epoch, "t": runner.clock.now(), "panicked": runner.panicked,
                 "settings": current}
        log("console  restarting in place to apply changes (the laser keeps its current look for a few seconds)")
        await runner.link.close()
        os.environ[RESUME_ENV] = json.dumps(state)
        sys.stdout.flush()
        os.execv(sys.executable, [sys.executable, "-u", "-m", "tools.night", *sys.argv[1:]])

    phone = console.Console(runner, loop, port=args.console, log=log, restart=restart, plan=args.plan,
                            settings=settings)
    phone.start()
    return phone


def song_library(args, log):
    from shows import songs

    # Spotify may report Mix-out lengths even when its saved crossfade setting is stale.
    library = songs.Library(log=log, mix=args.spotify)
    log(f"music: {len(library.shows)} song show(s) ready: {', '.join(s.title for s in library.shows.values())}")
    return library


def music_layer(args, clock, log, module=None, *, later=False):
    """--spotify: follow the Spotify app on this Mac. --play NAME: a fake Spotify that plays that song show from
    10 s after the start (simulations only). Neither: no music layer.
    later: don't build the song shows now, and don't follow Spotify until songs_after_countdown has."""
    if not (args.spotify or args.play):
        return None
    from lightelf import music, spotify

    if later and not args.play:
        layer = music.MusicLayer(spotify.SpotifyApp(now=clock.now), lambda state: None, latency=args.audio_latency,
                                 log=log)
        layer.next_poll = float("inf")
        return layer
    library = song_library(args, log)
    song_start = getattr(module, "SONG_SHOWS_START", float("-inf"))
    if args.play:
        song = library.modules[args.play]
        start = max(clock.now() + 10, song_start)
        player = spotify.FakePlayer(clock, [(start, "play", f"fake-{args.play}", song.TITLE, song.ARTIST,
                                             song.DURATION, 0.0)])
    else:
        if (warning := spotify.crossfade_warning()):
            log("NOTE: " + warning)
        player = spotify.SpotifyApp(now=clock.now)
    layer = music.MusicLayer(player, library.find, latency=args.audio_latency, log=log)
    layer.next_poll = max(layer.next_poll, song_start)
    return layer


def keep_awake() -> None:
    """caffeinate for as long as this process lives: no display, idle, disk or system sleep."""
    try:
        subprocess.Popen(["caffeinate", "-dims", "-w", str(os.getpid())])
        print("caffeinate: the Mac will stay awake while this runs (keep it on AC power, lid open).")
    except OSError as error:
        print(f"WARNING: could not start caffeinate ({error}); turn off sleep in System Settings.")


def on_battery() -> bool | None:
    try:
        out = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True, timeout=5).stdout
    except Exception:
        return None
    return "AC Power" not in out


async def watch_power(log, every: float = 300.0) -> None:
    """Say when the Mac is on battery (at the start, then whenever that changes): on battery caffeinate can't stop
    system sleep, and a sleeping Mac stops the night."""
    was = False
    while True:
        now = await asyncio.to_thread(on_battery)
        if now and not was:
            log("!!!!! POWER: the Mac is on battery. Plug it in: on battery it can still go to sleep.")
        elif was and now is False:
            log("power    back on mains power")
        was = bool(now)
        await asyncio.sleep(every)


def countdown_source(args):
    """The local party setting applies only to the real NYE run, never a test or other plan."""
    if not (args.send and args.spotify and args.plan == "shows.night") or args.simulate or args.play:
        return "off"
    if args.nye_audio is not None:
        return args.nye_audio
    if args.rehearse is not None or args.at:
        return "off"
    return settings.NYE_AUDIO if settings.NYE_AUDIO in ("spotify", "local") else "off"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--plan", default="shows.night", help="plan module (default shows.night)")
    p.add_argument("--at", metavar="HH:MM", help="start at this time of the night (simulate) / pretend now is HH:MM (send)")
    p.add_argument("--rehearse", type=float, metavar="SECONDS", help="with --send: midnight = now + SECONDS")
    p.add_argument("--simulate", action="store_true", help="run against a fake laser in (scaled) real time")
    p.add_argument("--speed", type=float, default=60.0, help="simulation speed-up (default 60x)")
    p.add_argument("--send", action="store_true", help="really connect and perform")
    p.add_argument("--address", default=settings.LASER_ADDRESS,
                   help="laser address from tools.probe (needed with --send; default LASER_ADDRESS in settings)")
    p.add_argument("--draw-mode-switch", action="store_true",
                   help="send draw-mode before frames (only if frames fail to replace a running built-in)")
    p.add_argument("--no-previews", action="store_true", help="dry run: skip the phase contact sheets")
    p.add_argument("--spotify", action="store_true", help="follow the Spotify app on this Mac: song shows play")
    p.add_argument("--countdown-only", action="store_true",
                   help="live NYE rehearsal only: switch off the laser when the countdown lock ends")
    p.add_argument("--nye-audio", choices=("off", "spotify", "local"),
                   help="with --send --spotify, fade into Eagle Rock at the countdown. Rehearsals default to off")
    p.add_argument("--play", metavar="SONG", help="simulate only: a fake Spotify plays this song show")
    p.add_argument("--audio-latency", type=float, default=0.0, metavar="SECONDS",
                   help="how much later the sound reaches the room than Spotify's position (default 0)")
    p.add_argument("--govee", choices=["on", "off"],
                   help="on controls real lights, off leaves them to the app. Defaults to GOVEE_AUTO "
                        "in settings, with simulated switches under --simulate unless explicitly on")
    p.add_argument("--console", type=int, nargs="?", const=8027, metavar="PORT",
                   help="serve the phone console (tools/console.py) on this port (default 8027)")
    args = p.parse_args()
    if args.countdown_only and (not args.send or args.plan != "shows.night" or
                                (args.rehearse is None and not args.at)):
        p.error("--countdown-only needs --send with --at or --rehearse on shows.night")
    if args.nye_audio in ("spotify", "local") and countdown_source(args) == "off":
        p.error("--nye-audio needs the real shows.night runner with --send --spotify and no --play or --simulate")
    module, plan_class = load_plan(args.plan)

    try:
        if args.send:
            if not args.address:
                p.error("--send needs --address (or LASER_ADDRESS in shows/settings_local.py)")
            claim = claim_the_laser()          # held (by this name) until the process ends
            asyncio.run(perform(args, module, plan_class))
        elif args.simulate:
            asyncio.run(simulate(args, module, plan_class))
        else:
            dry_run(args, module, plan_class)
    except show.ShowError as error:
        raise SystemExit(str(error))
    except Exception as error:
        if not args.send:
            raise
        relaunch_after_crash(error)
    except KeyboardInterrupt:
        print("\nStopped. The current look stays on the projector.")


if __name__ == "__main__":
    main()
