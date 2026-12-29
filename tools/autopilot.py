"""Leave it running: every song Spotify plays gets something on the wall.

  .venv/bin/python -u -m tools.autopilot --simulate                    # try it: fake laser, real Spotify and microphone
  .venv/bin/python -u -m tools.autopilot --send --address <id>         # the real thing (address from tools.probe)
  .venv/bin/python -u -m tools.autopilot --simulate --pretend music/run.mp3    # no Spotify, no microphone: as if this
                                                                       # file were playing (you won't hear it)

For each song, the best it has:

  1  its hand-made show (shows/tracks/), in time with Spotify
  2  an automatic show (shows/lite.py), if its MP3 is in music/. Drop one in while this runs: the show is made in the
     background in well under a minute, and joins in part way through if that song is already playing. Its lyrics
     are looked up on lrclib.net (--no-lyrics: don't); your own page, music/<same name>-lyrics.txt, always wins
  3  live looks (shows/livefill.py) that follow the beat, the loudness and the drops the Mac's microphone hears, with
     the song's own words and pictures as they are sung if lrclib.net has a time for each line (no MP3 needed)

A show finds its song by the title and artist in the MP3's own tags. With none, name the file "Artist - Title.mp3".
No songs are downloaded and no sound is recorded. Looking up lyrics sends the title, artist and length of
each song that has no show or lyrics page. macOS asks once each whether the terminal may control Spotify, use
the microphone and use Bluetooth.

Operator keys (type, then Enter):
  ! laser off · r resume · p dark · n next look · h hold · b burst · m TEXT message · e 1-5|auto energy
  f haze|shapes|auto · lat SECONDS sound delay · music on|off song shows
Ctrl-C stops and switches the laser off.
"""

from __future__ import annotations

import argparse
import asyncio
import dataclasses
import datetime as dt
import signal
import statistics
import sys
import time
from pathlib import Path

from lightelf import calibration, ears, live, music, overhead, show, spotify
from lightelf.protocol import power_command
from shows import lite, livefill, settings, songs
from shows.lyrics import timed_lines
from tools import find_lyrics, keybar, night
from tools.playlist import audio_length

ROOT = Path(__file__).resolve().parent.parent
MUSIC = ROOT / "music"
LOOK_EVERY = 2.0          # seconds between looks at the folder; a file must be the same twice (it may still be copying)
MAKE_TIMEOUT = 240.0
KEYS = ("! LASER OFF   r resume   p dark   n next   h hold   b burst   (then Return)",
        "e 1-5|auto energy   f haze|shapes|auto   m TEXT message   lat 0.08 sound delay   music on|off",
        "Drop an MP3 in music/ and it gets a show.   Ctrl-C stops and switches the laser off")
BAR = keybar.KeyBar(keys=KEYS)


def identify(path: Path, heard=()) -> tuple[str, str]:
    """(title, artist) of a song file. Spotify's own names, if it has played this song (so the show is sure to match);
    else the file's tags; else an "Artist - Title" file name."""
    title, artist = songs.read_audio_tags(str(path))
    length = audio_length(path)
    stem = path.stem.replace("_", " ")
    name = songs._key(stem.replace("-", " "))
    for state in heard:
        key = songs.title_key(state.title)
        if (key and length and abs(length - state.duration) <= songs.LENGTH_TOLERANCE
                and (key == songs.title_key(title) or key in name)):
            return state.title, state.artist
    if not (title and artist) and " - " in stem:
        first, _, second = stem.partition(" - ")
        artist, title = artist or first.strip(), title or second.strip()
    return title or stem.replace("-", " ").title(), artist


class Follower:
    """The player, remembering where in its song it is: lightelf.music only keeps that for songs with a show."""

    def __init__(self, player) -> None:
        self.player, self.blocking = player, getattr(player, "blocking", False)
        self.track, self.starts = "", []            # the song, and the last few answers to "when did it start?"

    def read(self):
        state = self.player.read()
        if state.has_track and state.playing:
            start = state.sampled - state.position
            same = state.track_id == self.track and self.starts and abs(start - statistics.median(self.starts)) <= music.SEEK_JUMP
            self.track, self.starts = state.track_id, [*(self.starts[-4:] if same else []), start]
        elif not state.status.startswith("error"):
            self.starts = []
        return state

    def start(self, track: str) -> float | None:
        starts = self.starts
        return statistics.median(starts) if starts and track == self.track else None


class Words:
    """Looks up the words of songs that have no show, once each, away from the loop that runs the laser. They are kept
    in memory only."""

    def __init__(self, plan, log=print, wake=lambda: None, find=find_lyrics.find) -> None:
        self.plan, self.log, self.wake, self.find = plan, log, wake, find
        self.known: dict[str, list] = {}
        self.tasks: dict[str, asyncio.Task] = {}

    def song(self, state) -> None:
        """This song plays now, with no show (plan.new_song has been told)."""
        if state.track_id in self.known:
            self.plan.words = self.known[state.track_id]
        elif state.track_id not in self.tasks:
            self.tasks[state.track_id] = asyncio.get_running_loop().create_task(self._look(state))

    def _make(self, state) -> tuple[list, str]:
        text, how = self.find(state.title, state.artist, state.duration)
        if how != "timed":
            return [], {"words": "lyrics found, but with no times for this version, so its words can't be shown in time",
                        "instrumental": "listed as instrumental: no words"}.get(how, "no lyrics found online")
        words = self.plan.sung(timed_lines(text))
        return words, f"lyrics found: {len(words)} pictures and words, as they are sung"

    async def _look(self, state) -> None:
        try:
            words, said = await asyncio.to_thread(self._make, state)
            self.known[state.track_id] = words
        except Exception as error:                     # no internet: try again the next time it plays
            words, said = [], f"could not look for lyrics ({type(error).__name__})"
        finally:
            self.tasks.pop(state.track_id, None)
        self.log(f"lyrics   {state.title}: {said}")
        if words and self.plan.track == state.track_id:
            self.plan.words = words
            self.wake()


class Maker:
    """Watches music/ and gives each new MP3 a show, one at a time, in a process of its own (a busy one in here would
    hold up the laser)."""

    def __init__(self, library: songs.Library, *, folder: Path = MUSIC, heard=(), log=print, ready=lambda name: None,
                 lyrics: bool = True) -> None:
        self.lyrics = lyrics
        self.library, self.folder, self.heard, self.log, self.ready = library, folder, heard, log, ready
        self.seen: dict[str, tuple] = {}       # file name -> what it looked like last time
        self.done: dict[str, tuple] = {}       # ...and when it was dealt with (made, had one already, or failed)
        self.pages: dict[str, tuple | None] = {}
        self.process: asyncio.subprocess.Process | None = None

    @staticmethod
    def _stamp(path: Path) -> tuple | None:
        try:
            stat = path.stat()
        except OSError:
            return None
        return stat.st_size, stat.st_mtime_ns

    def covered(self) -> set[str]:
        """The files that shows here already play."""
        return {Path(audio).name for m in self.library.modules.values() if (audio := getattr(m, "AUDIO", None))}

    def new_files(self) -> list[Path]:
        """MP3s with no show that have finished arriving. The song playing now goes first."""
        covered, found = self.covered(), []
        for path in sorted(self.folder.glob("*.mp3")):
            stamp = self._stamp(path)
            settled = stamp is not None and stamp[0] > 0 and self.seen.get(path.name) == stamp
            self.seen[path.name] = stamp
            if settled and path.name not in covered and self.done.get(path.name) != stamp:
                found.append(path)
        now = songs.title_key(self.heard[-1].title) if self.heard else ""
        return sorted(found, key=lambda p: not (now and now in songs._key(p.stem)))

    def new_pages(self) -> list[str]:
        """Automatic shows whose lyrics page has appeared or changed."""
        changed = []
        for name, module in self.library.modules.items():
            if isinstance(module, lite.LiteSong):
                stamp = self._stamp(module.LYRICS_FILE)
                if name in self.pages and self.pages[name] != stamp:
                    changed.append(name)
                self.pages[name] = stamp
        return changed

    async def run(self) -> None:
        while True:
            try:
                for path in (await asyncio.to_thread(self.new_files))[:1]:      # one, then look again
                    await self.make(path)
                for name in self.new_pages():
                    self.log(f"maker    {name}: its lyrics changed, so its show is built again (from its next play)")
                    await self.load(name)
            except Exception as error:                 # making shows must never stop the ones that play
                self.log(f"maker    carrying on after an error: {error!r}")
            await asyncio.sleep(LOOK_EVERY)

    async def make(self, path: Path) -> bool:
        self.done[path.name] = self._stamp(path)
        title, artist = await asyncio.to_thread(identify, path, list(self.heard))
        length = await asyncio.to_thread(audio_length, path)
        if (have := self.library._matches(title, artist, duration=length)):
            # a second show for the same recording would leave both unable to play
            self.log(f"maker    {path.name}: {title} has a show already ({have[0]})")
            return False
        if path.stem in songs.BESPOKE:
            self.log(f"maker    {path.name}: a hand-made show is called that already, so give this file another name")
            return False
        self.log(f"maker    {path.name}: making a show for {title}{' by ' + artist if artist else ''} ...")
        started = time.monotonic()
        given = ["--title", title] + (["--artist", artist] if artist else [])
        given += [] if self.lyrics else ["--no-lyrics"]
        self.process = await asyncio.create_subprocess_exec(
            "nice", "-n", "15", sys.executable, "-m", "tools.lite", "--new", *given, "--", path.stem, cwd=ROOT,
            stdin=asyncio.subprocess.DEVNULL, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
        try:
            out, _ = await asyncio.wait_for(self.process.communicate(), MAKE_TIMEOUT)
            code = self.process.returncode
        except asyncio.TimeoutError:
            out, code = b"it took too long", -1
        finally:
            self.stop()
        if code:
            last = [line for line in out.decode(errors="replace").splitlines() if line.strip()][-3:]
            self.log(f"maker    {path.name}: NO SHOW, live looks play instead ({' / '.join(s.strip() for s in last)[:300]})")
            return False
        if (about := next((line for line in out.decode(errors="replace").splitlines()
                           if line.startswith(f"{path.stem}: ") and ("lyrics" in line or "instrumental" in line)), "")):
            self.log(f"maker    {about}")
        if not await self.load(path.stem):
            return False
        self.log(f"maker    {title}: show ready ({time.monotonic() - started:.0f} s)")
        if not artist:
            self.log(f"maker    !!!!! {path.name} doesn't say who it is by, so Spotify's song can't be matched to it. Give its "
                     f"artist in music/lite_songs.json, then start this again.")
        self.ready(path.stem)
        return True

    async def load(self, name: str) -> bool:
        try:
            entry = lite.entries()[name]
            songs.LITE[name] = entry
            songs.SONGS.setdefault(name, "shows.lite")
            await asyncio.to_thread(self.library.add, name, songs.load(name))
        except Exception as error:
            self.log(f"maker    {name}: its show does not build, so live looks play instead ({error})")
            return False
        self.pages[name] = self._stamp(self.library.modules[name].LYRICS_FILE)
        return True

    def stop(self) -> None:
        if self.process is not None and self.process.returncode is None:
            try:
                self.process.kill()
            except ProcessLookupError:
                pass


def pretend_player(clock, path: Path) -> spotify.FakePlayer:
    title, artist = identify(path)
    return spotify.FakePlayer(clock, [(clock.now(), "play", f"pretend-{path.stem}", title, artist, audio_length(path) or 0.0, 0.0)])


async def perform(args) -> live.LiveRunner:
    log_file = None
    if args.send:
        night.LOG_DIR.mkdir(exist_ok=True)
        log_file = (night.LOG_DIR / f"autopilot-{dt.datetime.now():%Y%m%d-%H%M%S}.log").open("a", buffering=1)

    def log(message: str) -> None:
        try:
            BAR.print(message)
        except OSError:                                        # the window is gone: still switch the laser off
            pass
        if log_file:
            log_file.write(message + "\n")

    loop = asyncio.get_running_loop()
    library = songs.Library(log=log, mix=True)
    log(f"music    {len(library.shows)} song shows ready")
    clock = show.ShowClock(time.time())                        # show time 0 is now
    link = live.BleLink(args.address) if args.send else live.SimLink(clock, connect_seconds=0.5)
    heard_songs: list[spotify.PlayerState] = []
    listener = None
    room, raised = calibration.load(), {}
    plan = livefill.LivePlan(lambda: listener.heard if listener else ears.Heard(), seed=args.seed, overhead_only=room.crop_bottom is not None)

    def find(state):
        heard_songs.append(state)
        del heard_songs[:-50]
        found = library.find(state)
        if found is None:
            plan.new_song(state.track_id, state.title)
            if words:
                words.song(state)
            return None
        if raised.get(found.name, (None,))[0] is not found:                           # above the room's cut-off, if it has one
            raised[found.name] = found, dataclasses.replace(found, cues=overhead.enrich(found.cues, library.modules[found.name].BPM, room))
        return raised[found.name][1]

    player = Follower(pretend_player(clock, args.pretend) if args.pretend else spotify.SpotifyApp(now=clock.now))
    layer = music.MusicLayer(player, find, latency=args.audio_latency, log=log)
    runner = live.LiveRunner(plan, clock, link, log=log, end=args.hours * 3600, music=layer)

    def wake() -> None:
        runner.soft_due = min(runner.soft_due, clock.now())
        runner.submit("")

    words = None if args.no_lyrics else Words(plan, log=log, wake=wake)
    plan.song_start = lambda: None if (start := player.start(plan.track)) is None else start + layer.latency

    def event(name: str) -> None:                              # called from the listening thread
        def act():
            if runner._soft_active():
                log(f"heard    {({'drop': 'a drop', 'music': 'music', 'silence': 'silence'})[name]}")
            if name == "drop":
                plan.dropped()
            if name != "silence":
                wake()
        loop.call_soon_threadsafe(act)

    def made(name: str) -> None:
        layer.look_again()
        runner.submit("")

    if not args.no_mic:
        listener = ears.Ears(args.pretend, now=clock.now, on_event=event, log=lambda m: loop.call_soon_threadsafe(log, m),
                             delay=args.mic_delay)
        listener.start()
    maker = Maker(library, heard=heard_songs, log=log, ready=made, lyrics=not args.no_lyrics)
    making = asyncio.create_task(maker.run())
    if not args.pretend:
        night.start_operator_thread(loop, runner)
    if args.send:
        night.keep_awake()
    runner.library, runner.listener = library, listener
    stopping, task = [], asyncio.current_task()

    def stop() -> None:                                        # once: a second Ctrl-C must not cut off the power-off
        if not stopping:
            stopping.append(True)
            task.cancel()

    for name in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):    # Ctrl-C, a kill, the Terminal window closed
        loop.add_signal_handler(name, stop)
    try:
        await runner.run()
    finally:
        making.cancel()
        maker.stop()
        if listener:
            listener.stop()
        try:                                                   # stopped by hand: never leave the laser lit
            if runner.link_up and clock.now() < runner.end:
                await asyncio.wait_for(link.send(power_command(False, cmd_new_type=False)), 5)
                log("stopped: laser powered off")
        except Exception as error:
            log(f"!!!!! THE LASER MAY STILL BE ON ({error!r}). Switch it off at the wall.")
        await link.close()
        if log_file:
            log_file.close()
    return runner


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = p.add_mutually_exclusive_group(required=True)
    what.add_argument("--simulate", action="store_true", help="a fake laser: prints what it would show")
    what.add_argument("--send", action="store_true", help="really connect and perform")
    p.add_argument("--address", default=settings.LASER_ADDRESS, help="laser address from tools.probe (needed with --send)")
    p.add_argument("--audio-latency", type=float, default=0.0, metavar="SECONDS",
                   help="how much later the sound reaches the room than Spotify's position (Bluetooth speakers: about 0.2)")
    p.add_argument("--mic-delay", type=float, metavar="SECONDS",
                   help=f"how late the microphone's sound arrives (default {ears.MIC_DELAY}); raise it if live looks land late")
    p.add_argument("--no-lyrics", action="store_true", help="don't look up lyrics online")
    p.add_argument("--no-mic", action="store_true", help="don't listen: songs with no show get calm looks at a steady pace")
    p.add_argument("--pretend", type=Path, metavar="MP3", help="with --simulate: as if Spotify were playing this file")
    p.add_argument("--hours", type=float, default=12.0, help="switch off by itself after this long (default 12)")
    p.add_argument("--seed", type=int, default=0, help="another seed, other live looks")
    args = p.parse_args()
    if args.pretend and args.send:
        p.error("--pretend goes with --simulate")
    if args.pretend and not args.pretend.is_file():
        p.error(f"there is no {args.pretend}")
    if args.send and not args.address:
        p.error("--send needs --address (or LASER_ADDRESS in shows/settings_local.py)")
    claim = night.claim_the_laser() if args.send else None     # held until the process ends
    try:
        asyncio.run(perform(args))
    except (KeyboardInterrupt, asyncio.CancelledError):
        pass
    finally:
        BAR.close()
        del claim


if __name__ == "__main__":
    main()
